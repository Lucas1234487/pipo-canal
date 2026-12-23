# voz com cache por fala + respiro interno curto (fluidez). python3 voz.py [so N,N]; grava /tmp/l3/work/{aud,timing.json}
import sys,os,json,asyncio,hashlib,subprocess,time
import numpy as np, wave
sys.path.insert(0,'/home/claude/pipo-canal/kit'); import tts,pronuncia
B='/tmp/l3'; R=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/roteiro.json')); C=B+'/cache_voz'; os.makedirs(C,exist_ok=True); A=B+'/work/aud'; os.makedirs(A,exist_ok=True)
rate=tts.acelera(R['rate']); SR=48000; MAXV=.52   # respiro maximo entre frases da mesma fala
GUARDA={}
async def um(txt,vz,rt,pt,vo):
    import certifi
    if os.path.exists('/root/.ccr/ca-bundle.crt'): certifi.where=lambda:'/root/.ccr/ca-bundle.crt'
    import edge_tts
    ws=[]
    with open(C+'/ltmp.mp3','wb') as f:
        async for c in edge_tts.Communicate(txt,vz,rate=rt,pitch=pt,volume=vo,boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY') or None).stream():
            if c['type']=='audio': f.write(c['data'])
            elif c['type']=='WordBoundary': ws.append([c['text'],c['offset']/1e7,c['duration']/1e7])
    return ws
def edge(t,l=None,voz=None):
    rt,pt,vo=(l['rate'],l['pitch'],l['volume']) if l else (rate,R['pitch'],'+0%'); vz=voz or R['voz']; k=C+'/'+hashlib.md5((t+rt+pt+vo+vz).encode()).hexdigest()
    if not os.path.exists(k+'.json'):
        for n in range(9):
            try:
                ws=asyncio.run(um(pronuncia.falada(t,'pt'),vz,rt,pt,vo)); break
            except Exception as e: print('espera',type(e).__name__,flush=True); time.sleep(5*(n+1))
        else: raise SystemExit('TTS falhou')
        os.replace(C+'/ltmp.mp3',k+'.mp3'); json.dump(pronuncia.volta_palavras(ws,t),open(k+'.json','w'))
    return k,json.load(open(k+'.json'))
def fala(t,maxv,l=None,voz=None):
    k,ws=edge(t,l,voz); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',k+'.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
    x=x[:int((ws[-1][1]+ws[-1][2]+.14)*SR)]; e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); mudo=e<.006
    out=[];cortes=[];i=0;n=len(x);ini=0
    while i<n:
        if mudo[i]:
            j=i
            while j<n and mudo[j]: j+=240
            j=min(j,n); d=(j-i)/SR
            if i==0: ini=max(0,j-int(.03*SR)); cortes.append((0,ini))
            elif j<n and d>maxv: m=(i+j)//2; s=int((d-maxv)*SR/2); cortes.append((m-s,m+s))
            i=j
        else: i+=240
    p=0
    for a,b in cortes:
        s=x[p:a].copy(); f=min(240,len(s)//2)
        if f>2 and p: s[:f]*=np.linspace(0,1,f)
        if f>2: s[-f:]*=np.linspace(1,0,f)
        out.append(s); p=b
    s=x[p:].copy(); s[-1440:]*=np.linspace(1,0,1440); out.append(s); y=np.concatenate(out)
    q=lambda t:t-sum(min(b/SR,max(t,a/SR))-a/SR for a,b in cortes)
    return y,[[w,max(0,q(a)),q(a+d)-q(a)] for w,a,d in ws]
def grava(y,p):
    w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); w.close()
if __name__=='__main__':
    so=[int(v) for v in sys.argv[1].split(',')] if len(sys.argv)>1 else range(len(R['lines'])); t=R['lead']; L=[]
    for i in so:
        l=R['lines'][i]; y,ws=fala(l['text'],GUARDA.get(i,MAXV),l); grava(y,f'{A}/l{i}.wav'); d=len(y)/SR
        L.append(dict(i=i,text=l['text'],start=t,dur=d,words=[[w,t+a,b] for w,a,b in ws])); t+=d+l['pause']
    if len(sys.argv)>1: print([(x['i'],round(x['dur'],2)) for x in L])
    else:
        json.dump(dict(lines=L,total=t,aud=A,voz=R['voz'],lang='pt',tts='edge',tempos='edge'),open(B+'/work/timing.json','w'),ensure_ascii=False,indent=1); print('total',t)
