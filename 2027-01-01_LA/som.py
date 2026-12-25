# Som dos 3 shorts: voz + trilha original por codigo + efeitos sintetizados. python3 som.py tapa|palavra|jano -> som_pt.wav, som_fb.wav, som_en.wav (-14 LUFS)
import sys,os,json,subprocess,asyncio,hashlib,time
import numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); B='/tmp/la01'; sys.path[:0]=[P0,REPO+'/kit']; q=sys.argv[1]; sys.argv=['x']
import curto as K,voz as VZ,tts
from roteiro_fonte import FIM as FALAS
SR=48000; D=round(K.CFG[q]['fim']*30)/30; n=round((D+3)*SR); W=f'{B}/{q}'; os.makedirs(W,exist_ok=True); rng=np.random.default_rng(dict(tapa=1,palavra=2,jano=3)[q])
MUS=np.zeros((n,2)); FX=np.zeros((n,2)); nota=lambda m:440*2**((m-69)/12)
def filt(x,f,t='low',o=2): return sosfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0)
def est(x,p=.5): return np.dstack([x*np.sqrt(1-p)*1.4,x*np.sqrt(p)*1.4])[0]
def soma(Dd,x,t,g=1.):
    s=int(t*SR)
    if s<0: x=x[-s:]; s=0
    e=min(n,s+len(x))
    if e>s: Dd[s:e]+=x[:e-s]*g
T=lambda d:np.arange(int(d*SR))/SR
R=lambda d:rng.normal(0,1,int(d*SR))
def tambor(v=1.,f=58,k=6): t=T(.9); return est((np.sin(2*np.pi*(f*t+6*(1-np.exp(-t*24))))*np.exp(-t*k)+filt(R(.9),900)*np.exp(-t*30)*.6)*.5*v)
def aro(v=1.,p=.6): t=T(.16); return est((filt(R(.16),1800,'high')*np.exp(-t*50)*.5+np.sin(2*np.pi*410*t)*np.exp(-t*45)*.5)*.22*v,p)
def palma(v=1.): t=T(.3); return est(filt(filt(R(.3),900,'high'),6500)*(np.exp(-t*17)+.7*np.exp(-np.abs(t-.014)*400))*.17*v)
def corda(m,v=1.,br=.5,d=1.6,p=.5):   # corda dedilhada (Karplus-Strong)
    f=nota(m); N=int(SR/f); b=filt(rng.uniform(-1,1,N*3),2500+6000*br)[N:2*N]; L=int(d*SR); y=np.empty(L); y[:N]=b/np.abs(b).max(); k=.996
    i=N
    while i<L: e=min(L,i+N); a=y[i-N:e-N]; y[i:e]=k*.5*(a+np.r_[y[i-N-1] if i>N else 0,a[:-1]]); i=e
    return est(y*np.minimum(1,(d-T(d))*8)*.28*v,p)
def baixo(m,d,v=1.): t=T(d); f=nota(m); return est((np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.minimum(1,t*120)*np.minimum(1,(d-t)*30)*np.exp(-t*1.2)*.3*v)
def pedal(ms,d,v=1.,corte=900):
    t=T(d); o=np.zeros((len(t),2))
    for m in ms:
        for c,p in((-6,.2),(0,.5),(7,.8)): f=nota(m)*2**(c/1200); o+=est(sum(np.sin(2*np.pi*f*h*t+rng.random()*6)/h**1.5 for h in range(1,7)),p)
    return filt(o,corte)*(np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8))[:,None]*.035*v
def metal(m,d,v=1.): t=T(d); f=nota(m); x=sum(((f*k*t+i*.3)%1)-.5 for i,k in enumerate((1,1.004,.997,2))); e=np.minimum(1,t*25)*np.minimum(1,(d-t)*12); return est(filt(np.tanh(x*1.3),500+2600*0+1500)*e*.13*v,.45)
def sino(m,v=1.,d=2.2): t=T(d); f=nota(m); return est(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,1,2.2),(2.0,.5,3),(3.01,.3,5),(5.4,.12,9)))*np.minimum(1,t*600)*.10*v,.55)
# efeitos
def tapa_(v=1.): t=T(2.2); x=filt(filt(R(2.2),700,'high'),4200,'low',3)*np.exp(-t*34)*1.5*np.minimum(1,t*700)+filt(R(2.2),350)*np.exp(-t*9)*1.6+np.sin(2*np.pi*np.cumsum(34+110*np.exp(-t*12))/SR)*np.exp(-t*3)*1.3; return est(np.tanh(x*1.5)*.62*v)
def cacos(v=1.):
    o=np.zeros((int(1.6*SR),2))
    for _ in range(34): s=.04+rng.random()**1.6*1.2; f=rng.uniform(1800,5200); t=T(.09); x=est((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.47*t))*np.exp(-t*70)*rng.uniform(.03,.10),rng.random()); i=int(s*SR); o[i:i+len(x)]+=x
    return o*v
def vento(d,v=1.,a=400,b=3000,pico=.75): t=T(d); u=t/d; e=np.where(u<pico,(u/pico)**2.5,((1-u)/(1-pico))**1.5); x=R(d); return est((filt(x,b)-filt(x,a))*e*.32*v)
def papel(v=1.,d=.3): t=T(d); return est(filt(filt(R(d),1500,'high'),8000)*(np.exp(-t*26)*.5+np.exp(-((t-.06)/.035)**2)*.5)*np.minimum(1,t*600)*np.minimum(1,(d-t)*50)*.26*v)
def rasgo(d=.55,v=1.): t=T(d); g=np.repeat(rng.random(int(d*SR/260)+1),260)[:len(t)]; return est(filt(filt(R(d),1100,'high'),9000)*(.25+g**2)*np.minimum(1,t*60)*np.minimum(1,(d-t)*20)*.34*v)
def toc(m=62,v=1.): t=T(.25); return est((np.sin(2*np.pi*nota(m)*t)*np.exp(-t*28)+filt(R(.25),2500)*np.exp(-t*70)*.5)*.34*v)
def plim(v=1.): return sino(91,.9*v)+0*sino(91)
def porta(v=1.): t=T(1.4); return est(np.tanh((filt(R(1.4),260)*np.exp(-t*7)*3+np.sin(2*np.pi*(52*t))*np.exp(-t*5))*1.4)*.5*v)
SIL=[]; F=0
if q=='tapa':   # tambor de moldura, lira em modo frigio, pedal grave
    b=60/104; esc=[50,51,54,55,57,58,60,62]; riff=[0,2,3,2,4,3,2,1]; r=.30
    for i in range(int(D/(b/2))+1):
        t=r+i*b/2; s=i%8
        if 22.1<t<22.75 or t>D-.2: continue
        cheio=t<6.5 or 12.7<t<16.6 or t>28.2; tenso=16.6<t<22.1
        if s in((0,3,6) if cheio else (0,)): soma(MUS,tambor(.9 if s==0 else .6),t)
        if cheio and s in(2,4,7): soma(MUS,aro(.8 if s==4 else .5),t)
        if not tenso or s%2==0: soma(MUS,corda(esc[riff[(i+i//8)%8]]+(12 if cheio and i%16>7 else 0),.55 if cheio else .4,.4,p=.35+.3*(i%2)),t)
        if s==0 and cheio: soma(MUS,baixo(38 if i//8%2==0 else 39,b*2,.8),t)
    for a,z,ms,v in((0,6.6,(38,45),.9),(6.8,12.8,(38,45,51),1.2),(12.8,22.15,(38,45,50),1.),(22.8,25.2,(38,45,54),1.1),(25.0,26.4,(38,50,54,57),1.5),(26.3,28.4,(37,38,44),2.2),(28.3,D,(38,45,50),1.)): soma(MUS,pedal(ms,z-a,v),a)
    for g,v in((.30,1.),(15.98,.8),(22.80,1.)): soma(FX,tapa_(v),g-.01); soma(FX,cacos(v),g+.02); soma(FX,vento(.35,.9),g-.30)
    soma(FX,vento(.5,.7),6.42); soma(FX,porta(1.),6.93); soma(FX,porta(.5),8.6)
    for t in(9.5,10.3,11.9,29.6,32.1): soma(FX,porta(.28),t)
    soma(FX,plim(.8),6.0); soma(FX,plim(1.2),24.55); soma(FX,plim(1.),35.2); soma(FX,toc(50,.8),14.95); soma(FX,toc(50,.6),20.7); SIL=[(22.14,22.76)]; soma(FX,vento(1.1,.8,60,500,.9),26.1)
elif q=='palavra':  # violao dedilhado em sol, palmas e baixo: domingo de manha
    b=60/112; AC=[(55,59,62,67),(50,57,62,66),(52,55,59,64),(48,55,60,64)]; EV=__import__('palavra').EVENTOS; S0,S1=EV['silencio']
    for i in range(int(D/(b/2))+1):
        t=.24+i*b/2; s=i%8; a=AC[i//8%4]
        if S0<=t<S1 or t>D-.2: continue
        calmo=8.4<t<13.6 or t>26.5; c=[0,2,1,3,2,1,3,2][s]
        soma(MUS,corda(a[c]+(12 if s in(3,6) else 0),.62,.75,1.2,.35+.1*c),t)
        if s in(0,5): soma(MUS,baixo(a[0]-12 if a[0]-12>=36 else a[0],b*1.4,.8),t)
        if not calmo:
            if s in(0,3,4): soma(MUS,tambor(.42,72,12),t)
            if s in(2,6): soma(MUS,palma(.7),t)
            if s%2: soma(MUS,aro(.28,.7),t)
    for t,k,v in EV['sons']:
        soma(FX,dict(rasgo=lambda:rasgo(v=v),papel=lambda:papel(v),toc=lambda:toc(57,v),vento=lambda:vento(.45,v),sobe=lambda:sum((np.pad(sino(74+2*j,.35*v,.7),((int(j*.09*SR),0),(0,0)))[:int(1.4*SR)] if 0 else np.vstack([np.zeros((int(j*.09*SR),2)),sino(74+[0,2,4,7,9,12][j],.4*v,.7),np.zeros((int((5-j)*.09*SR)+40,2))])[:int(1.15*SR)]) for j in range(6)),bate=lambda:tambor(1.3*v,60,7)+0)[k](),t)
    SIL=[(S0,S1-.02)]
else:   # marcha leve de metais, caixa e cordas: cartaz antigo
    b=60/100; AC=[(45,52,57,60),(41,48,57,60),(43,50,55,59),(40,47,56,59)]; EV=__import__('jano').EVENTOS; S0,S1=EV['silencio']
    for i in range(int(D/(b/2))+1):
        t=.20+i*b/2; s=i%8; a=AC[i//8%4]
        if S0<=t<S1 or t>D-.2: continue
        cheio=t<6.4 or 16.7<t<22 or t>S1
        if s in(0,4): soma(MUS,tambor(.75,50,6),t)
        if cheio and s in(2,6): soma(MUS,palma(.6),t); soma(MUS,aro(.7),t)
        if cheio and s in(3,7): soma(MUS,aro(.4,.3),t+b/4)
        if s in(0,3,4,6) and cheio: soma(MUS,metal(a[(s//2)%4]+0,b*.45,.8),t); soma(MUS,metal(a[(s//2+1)%4]+12,b*.4,.45),t)
        if s in(0,4): soma(MUS,baixo(a[0]-12+(7 if s==4 else 0),b*1.5,.9),t)
        soma(MUS,corda(a[[0,2,3,2,1,2,3,1][s]]+12,.38,.5,1.,.6),t)
    for a,z,ms in((0,S0,(45,52)),(S1,D,(45,52,57,61))): soma(MUS,pedal(ms,z-a,.8),a)
    for t,k,v in EV['sons']: soma(FX,dict(papel=lambda:papel(v),rasgo=lambda:rasgo(v=v),toc=lambda:toc(50,v),vento=lambda:vento(.45,v),plim=lambda:plim(v),bate=lambda:tapa_(.6*v),sino=lambda:sino(69,1.6*v,3.)+sino(57,1.2*v,3.))[k](),t)
    SIL=[(S0,S1-.02)]
def ler(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
if K.CFG[q]: # fecho: cama curta na cena final
    t0=D
    for i,m in enumerate((62,66,69,74) if q!='jano' else (57,61,64,69)): soma(MUS,corda(m,.6,.6,1.6),t0+.05+i*.14); soma(MUS,corda(m+12,.4,.7,1.4),t0+1.3+i*.12)
    soma(MUS,baixo(38 if q!='jano' else 33,1.4,.7),t0+.05); soma(FX,toc(74,.6),t0+2.12); soma(FX,papel(.6),t0+2.14)
env=np.ones(n)
for a,z in SIL: i,j=int(a*SR),int(z*SR); env[i:j]=0; env[max(0,i-960):i]=np.linspace(1,0,min(960,i))
if os.environ.get('SO_FUNDO'): i=int(D*SR); np.save(f'{W}/fundo.npy',np.stack([MUS[:i]*env[:i,None],FX[:i]*env[:i,None]]).astype(np.float32)); sys.exit()
TT=ler(REPO+'/assets/som/pipo_tum_pim.wav')
def nivel(y): y=sosfilt(butter(2,75,'high',fs=SR,output='sos'),y); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; return np.tanh(y*1.5)/1.5*1.05
LE=json.load(open(P0+'/roteiro_en.json'))
def ingles(txt,cabe):
    os.makedirs(B+'/cache_en',exist_ok=True); k=B+'/cache_en/'+hashlib.md5(txt.encode()).hexdigest()+'.mp3'
    if not os.path.exists(k):
        for t in range(6):
            try: asyncio.run(tts._edge_um(B+'/cache_en','tmp',txt,LE['voice'],LE['rate'],LE['pitch'])); break
            except Exception as e: print('espera',type(e).__name__); time.sleep(4*(t+1))
        os.replace(B+'/cache_en/ltmp.mp3',k)
    y=ler(k).mean(1); i=np.where(np.abs(y)>.01)[0]; y=y[max(0,i[0]-1000):i[-1]+4000]; r=len(y)/SR/cabe
    if r>1:
        assert r<1.42,(txt,r); y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f64le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={r:.4f}','-f','f64le','-'],input=y.tobytes(),capture_output=True).stdout,np.float64); print('en',round(r,2),txt[:40])
    return y
def lufs(x): r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(r.rsplit('I:',1)[1].split('LUFS')[0])
FL=K.falas(q)
def FAL(v,m):
    b=int(.4*SR); o=[]
    for i in range(0,int(D*SR)-b,b):
        x=np.sqrt((v[i:i+b]**2).mean())
        if x>.05: o.append(20*np.log10(x/(np.sqrt((m[i:i+b]**2).mean())+1e-9)))
    return round(float(np.median(o)),1),round(float(np.percentile(o,10)),1)
for nome in('pt','fb','en'):
    V=np.zeros(n)
    for j,(i,s,d,_) in enumerate(FL):
        prox=FL[j+1][1] if j+1<len(FL) else D
        y=ingles(LE['lines'][i],prox-s-.12) if nome=='en' else ler(f'{B}/work/aud/l{i}.wav').mean(1)
        y=nivel(y); a=int(s*SR); e=min(n,a+len(y)); V[a:e]+=y[:e-a]
    y=ingles(FALAS[2],2.7) if nome=='en' else VZ.fala(FALAS[nome=='fb'],.3)[0]; assert len(y)/SR<2.9,len(y)/SR; y=nivel(y); a=int((D+.08)*SR); V[a:a+len(y)]+=y[:n-a]
    en=np.convolve(np.abs(V),np.ones(7200)/7200,'same'); du=np.clip(en/.03,0,1)[:,None]; med=lambda x:filt(filt(x,500,'high'),4500)
    m=(MUS-med(MUS)*du*.65)*(1-.55*du)*.54*env[:,None]+(FX-med(FX)*du*.4)*(1-.50*du)*.80*env[:,None]
    X=np.column_stack([V,V])*1.5+m; X[:len(TT)]+=TT*.42; X[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]
    g=0.
    for _ in range(4):
        y=np.tanh(X*10**(g/20)*1.0/.85)*.85; y=y*min(1,.80/np.abs(y).max()); L=lufs(y); g+=(-14-L)
        if abs(L+14)<.15: break
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={-14-L:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample={SR}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)[:n]
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',f'{W}/som_{nome}.wav'],input=y.tobytes(),check=True); r=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9); print(nome,'LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2),'voz acima do fundo, so onde ha fala (mediana, pior 10%):',FAL(V*1.5,m))
