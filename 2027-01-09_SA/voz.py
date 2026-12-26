# voz do short do caroco (so o narrador), com cache. python3 voz.py -> /tmp/r09/timing.json e l*.npy
import sys,os,json,asyncio,hashlib,subprocess,time
import numpy as np
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path[:0]=[REPO+'/kit']; import tts,pronuncia
B='/tmp/r09'; SR=48000; A='pt-BR-AntonioNeural'
#      id     voz rate    pitch    antes  texto (antes = silencio antes da fala)
FALAS=[('v1',A,'+16%','-2Hz',.10,'Engoliu o caroço?!'),
 ('n2',A,'+16%','-2Hz',.22,'Toda mãe jura que nasce uma árvore na barriga.'),
 ('n3',A,'+13%','-2Hz',.24,'Só que uma ervilha brotou mesmo... no pulmão de um homem.'),
 ('n4',A,'+15%','-2Hz',.26,'Ele tossia fazia meses, e os médicos temiam coisa séria.'),
 ('n5',A,'+15%','-2Hz',.24,'Era só um brotinho. Tiraram, ele ficou bem, e os amigos mandaram ervilha em lata.'),
 ('n6',A,'+15%','-2Hz',.26,'Na barriga é bem mais difícil: tem ácido, e nada de luz.'),
 ('n7',A,'+14%','-2Hz',.24,'O caroço de melancia passa direto, e sai por onde tudo sai.'),
 ('n8',A,'+12%','-2Hz',.30,'Mas vai explicar isso pra ela...')]
def edge(t,v,r,p):
    k=f'{B}/voz/'+hashlib.md5((t+v+r+p).encode()).hexdigest()
    if not os.path.exists(k+'.json'):
        for n in range(8):
            try: ws=asyncio.run(tts._edge_um(B+'/voz','tmp',pronuncia.falada(t,'pt'),v,r,p)); break
            except Exception as e: print('espera',type(e).__name__,str(e)[:80],flush=True); time.sleep(4*(n+1))
        else: raise SystemExit('TTS falhou')
        os.replace(B+'/voz/ltmp.mp3',k+'.mp3'); json.dump(pronuncia.volta_palavras(ws,t),open(k+'.json','w'))
    return k,json.load(open(k+'.json'))
def fala(t,v,r,p,maxv=.34):
    k,ws=edge(t,v,r,p); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',k+'.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float); x=x[:int((ws[-1][1]+ws[-1][2]+.16)*SR)]
    e=np.sqrt(np.convolve(x**2,np.ones(960)/960,'same')); mudo=e<.006; C=[]; i=0; n=len(x)
    while i<n:
        if mudo[i]:
            j=i
            while j<n and mudo[j]: j+=240
            j=min(j,n); d=(j-i)/SR
            if i==0: C.append((0,max(0,j-int(.02*SR))))
            elif j<n and d>maxv: m=(i+j)//2; s=int((d-maxv)*SR/2); C.append((m-s,m+s))
            i=j
        else: i+=240
    o=[];q=0
    for a,b in C+[(n,n)]:
        s=x[q:a].copy(); f=min(240,len(s)//2)
        if f>2: s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
        o.append(s); q=b
    g=lambda t:t-sum(min(b/SR,max(t,a/SR))-a/SR for a,b in C); return np.concatenate(o),[[w,max(0,g(a)),g(a+d)-g(a)] for w,a,d in ws]
if __name__=='__main__':
    t=0; L={}
    for i,v,r,p,ant,tx in FALAS:
        y,ws=fala(tx,v,r,p); t+=ant; np.save(f'{B}/l_{i}.npy',y.astype(np.float32)); L[i]=dict(ini=round(t,3),dur=round(len(y)/SR,3),texto=tx,palavras=[[w,round(t+a,3),round(d,3)] for w,a,d in ws]); t+=len(y)/SR; print(i,L[i]['ini'],round(t,2),tx[:44])
    json.dump(L,open(B+'/timing.json','w'),ensure_ascii=False,indent=1); print('fim das falas',round(t,2))
