# voz do short de terror, duas aberturas e o mesmo corpo. python3 voz.py -> /tmp/cuba3/timing_A.json e timing_B.json e l*.npy
import sys,os,json,asyncio,hashlib,subprocess,time
import numpy as np
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path[:0]=[REPO+'/kit']; import tts,pronuncia
B='/tmp/cuba3'; SR=48000; A='pt-BR-AntonioNeural'
#      id     voz rate    pitch    antes  texto (antes = silencio antes da fala)
ABRE_A=[('a0',A,'+4%','-9Hz',.10,'E se um país sumisse do mapa?'),
 ('a1',A,'+2%','-9Hz',.75,'Um clarão... e Cuba não existe mais.'),
 ('a2',A,'+6%','-5Hz',.95,'Calma. Isso não aconteceu. Mas o medo tem motivo.')]
ABRE_B=[('a0',A,'+2%','-9Hz',.10,'Tem alguém no corredor...'),
 ('a1',A,'+5%','-8Hz',.60,'Nesta madrugada, ele bateu na porta de Cuba.'),
 ('a2',A,'+5%','-6Hz',.75,'Só que... quem tem medo de quem?')]
CORPO=[('b1',A,'+10%','-6Hz',.55,'Alerta um. A ilha fica a cento e quarenta e cinco quilômetros dos Estados Unidos.'),
 ('b2',A,'+11%','-6Hz',.34,'Alerta dois. Os americanos dizem que ela escondia drones de ataque. Pelo ar... e pelo mar.'),
 ('b3',A,'+9%','-6Hz',.34,'Alerta três. Cinquenta mil soldados em prontidão.'),
 ('b4',A,'+9%','-7Hz',.34,'E Trump já avisou: se Cuba reagir, o próximo ataque vai ser muito pior.'),
 ('b5',A,'+10%','-5Hz',.40,'Cuba nega tudo. Trump mostrou fotos dos drones... que a imprensa ainda não conseguiu confirmar.'),
 ('b6',A,'+9%','-7Hz',.36,'Mas em sessenta e dois, foi nessa ilha que o mundo ficou a um passo da guerra nuclear.'),
 ('b7',A,'+3%','-6Hz',.45,'Blefe... ou perigo?')]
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
    b1A=None
    for v,ab in(('A',ABRE_A),('B',ABRE_B)):
        t=0; L={}
        for i,vz,r,p,ant,tx in ab+CORPO:
            y,ws=fala(tx,vz,r,p,.5); t+=ant
            if i=='b1': b1A=t if v=='A' else b1A; t=t if v=='A' else b1A-2.6      # corpo da B = corpo da A 78 quadros antes
            np.save(f'{B}/{v}_l_{i}.npy',y.astype(np.float32)); L[i]=dict(ini=round(t,3),dur=round(len(y)/SR,3),texto=tx,palavras=[[w,round(t+a,3),round(d,3)] for w,a,d in ws]); t+=len(y)/SR; print(v,i,L[i]['ini'],round(t,2),tx[:44])
        json.dump(L,open(f'{B}/timing_{v}.json','w'),ensure_ascii=False,indent=1); print('fim das falas',v,round(t,2))
