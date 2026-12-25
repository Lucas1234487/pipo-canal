# som do short do cutucador: narrador + trilha por codigo (orgao, cravo) + efeitos sintetizados. -14 LUFS, forte no 1o segundo
import os,json,subprocess
import numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); B='/tmp/r30'; SR=48000; D=29.45; n=round(D*SR); rng=np.random.default_rng(30); nota=lambda m:440*2**((m-69)/12)
exec('\n'.join(open(REPO+'/fila/2027-01-01_LA/som.py').read().split('\n')[9:46])); POC,POC2,TOC,ATC=3.22,6.74,19.34,22.86; MUS=np.zeros((n,2)); FX=np.zeros((n,2)); TM=json.load(open(B+'/timing.json')); m_=lambda x,t,g=1.:soma(MUS,x,t,g); f_=lambda x,t,g=1.:soma(FX,x,t,g)
def susto(t,v=1.): [m_(metal(k,1.1,1.5*v)*np.exp(-T(1.1)*2.6)[:,None],t) for k in(45,51,54,60,66)]; m_(tambor(1.7*v,48,4),t); f_(porta(1.*v),t); m_(sino(86,1.2*v,1.4)+sino(87,1.1*v,1.4),t)
def batidas(L,v=.55): [m_(tambor(v*g,46,9),t+d) for t in L for d,g in((0,1.),(.19,.75))]
def relogio(a,b,v=.3,p=.5): [f_(toc(88 if k%2 else 84,v),a+k*p) for k in range(int((b-a)/p))]
def glide(f0,f1,d,v): t=T(d); return est(np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(t/d))/SR)*np.minimum(1,t*80)*np.minimum(1,(d-t)*30)*v)
def sanfona(ms,d,v=1.):
    t=T(d); o=np.zeros(len(t))
    for m in ms: f=nota(m); o+=sum((((f*k*t+i*.37)%1)-.5) for i,k in enumerate((1,1.007,.994)))
    return est(filt(filt(o,220,'high'),2600)*(1+.14*np.sin(2*np.pi*5.6*t))*np.minimum(1,t*40)*np.minimum(1,(d-t)*22)*.030*v,.4)
def pifano(m,d,v=1.): t=T(d); f=nota(m)*(1+.004*np.sin(2*np.pi*5.4*t)*np.minimum(1,t*4)); p=2*np.pi*np.cumsum(f)/SR; return est((np.sin(p)+.28*np.sin(2*p)+.1*np.sin(3*p)+filt(R(d),2500,'high')*.05)*np.minimum(1,t*45)*np.minimum(1,(d-t)*28)*.085*v,.6)
def triang(v,ab): t=T(.5 if ab else .09); return est(sum(np.sin(2*np.pi*f*t+k)*a for k,(f,a) in enumerate(((5230,1),(7410,.7),(9120,.5),(6180,.6))))*np.exp(-t*(7 if ab else 55))*.022*v,.7)
def orgao(ms,d,v=1.,at=.03,rel=.5):
    t=T(d); o=np.zeros((len(t),2))
    for m in ms:
        for h,a in((.5,.5),(1,1),(2,.7),(3,.35),(4,.4),(6,.18),(8,.16)): f=nota(m)*h; o+=est(np.sin(2*np.pi*f*t+rng.random()*6+.6*np.sin(2*np.pi*5.8*t)*.25)*a,.35+.3*rng.random())
    return o*(np.minimum(1,t/at)*np.minimum(1,(d-t)/rel))[:,None]*.030*v
def ronco(d,v=1.): t=T(d); u=t/d; f=62+16*np.sin(np.pi*u); x=((np.cumsum(f)/SR)%1-.5)*.5+filt(R(d),420)*2.2; e=np.sin(np.pi*u)**1.4*(.55+.45*np.sin(2*np.pi*23*t)); return est(filt(x*e,900)*.62*v,.4)
def assobio(d,v=1.): return glide(900,620,d,.055*v)
def cravo(m,v=1.,d=.9): return corda(m,.62*v,1.3,d,.45)+corda(m+12,.26*v,1.4,d,.6)
def poc(v=1.): t=T(.30); return est((np.sin(2*np.pi*np.cumsum(620*np.exp(-t*7)+190)/SR)*np.exp(-t*17)+filt(R(.30),2600)*np.exp(-t*60)*.8)*.75*v)
# 1. orgao e ronco no instante 0; quase silencio; pancada
m_(orgao((38,50,57,62,66,69),1.35,2.6,.004,.35),0); m_(tambor(1.8,48,4),0); f_(ronco(.95,1.5),.02); f_(ronco(.85,.55),1.32); f_(assobio(.5,.6),2.18); [f_(toc(48,.42),t) for t in(1.44,2.04,2.64)]; f_(vento(.18,.35,300,2400,.8),1.44); f_(vento(.18,.35,300,2400,.8),2.03); f_(vento(.16,.35,300,2400,.8),2.63); f_(vento(.14,1.3,500,6000,.9),3.09)
f_(poc(1.7),POC); m_(orgao((44,51,56,60,63),.55,2.7,.004,.3),POC); m_(tambor(1.6,60,7),POC); f_(cacos(.5),POC+.03); f_(sino(91,.6,.8),POC+.05); f_(vento(.14,1.2,500,6000,.9),6.61); f_(poc(1.5),POC2); m_(tambor(1.3,64,8),POC2)
b=.30; HA=[(50,57,62,65),(45,57,61,64),(46,58,62,65),(41,57,60,65),(43,55,58,62),(45,57,61,64)]; ME=[74,77,76,74,73,76,74,69,70,74,72,70,69,72,70,69,67,70,69,67,69,73,76,73]
def marcha(t0,t1,v=1.,mel=1):
    i=0
    while t0+i*b<t1:
        t=t0+i*b; h=HA[(i//4)%6]; k=i%4
        if k==0: m_(baixo(h[0]-0,b*1.7,1.05*v),t); m_(tambor(.75*v,72,9),t)
        if k==2: m_(baixo(h[0]+7,b*1.4,.8*v),t)
        if k%2: [m_(cravo(x,.52*v),t) for x in h[1:]]
        if mel: m_(cravo(ME[i%24]+0,.95*v),t); (i%4==3 and m_(cravo(ME[i%24]+2,.6*v,.4),t+b/2))
        if k==2: m_(aro(.7*v,.4),t)
        i+=1
marcha(3.9,7.35,.8)
# 2. a vaga
f_(vento(.25,1.,300,4000,.7),7.36); f_(toc(46,1.5),7.62); f_(papel(1.3),7.62); marcha(7.55,15.5,1.); f_(sino(88,.8),9.98); [f_(sino(95+k%3*4,.62,.5),11.60+k*.085) for k in range(8)]; f_(toc(60,1.),11.60); [f_(poc(.55),13.02+k*.45) for k in range(5)]; [f_(ronco(.4,.35),12.7+k*.45) for k in range(2)]
# 3. as duas pontas
f_(vento(.4,1.2,300,4500,.5),15.55); m_(pedal((38,45,53),7.8,1.2,700),15.6); [m_(tambor(.34+.02*k,90,16),16.6+k*.09) for k in range(8)]; f_(sino(86,.9),17.66); f_(ronco(.8,.7),17.95); f_(glide(500,900,.28,.10),18.86); f_(vento(.15,1.4,500,6000,.9),TOC-.13); f_(poc(1.9),TOC); m_(tambor(1.7,58,6),TOC); m_(orgao((44,51,56,60,63),.5,2.0,.004,.3),TOC); f_(cacos(.5),TOC+.03)
f_(vento(.55,1.2,300,4500,.5),19.93); f_(sino(90,.8),20.55); [f_(est(filt(filt(R(.09),2500,'high'),9000)*np.hanning(len(T(.09)))*.35),20.95+k*.105) for k in range(17)]; [m_(corda(79+k%3,.42,.9,.25),20.95+k*.105) for k in range(17)]; f_(glide(420,980,.42,.12),22.40)
def atchim(v=1.): t=T(.62); return est(filt(filt(R(.62),700,'high'),7000)*np.exp(-t*7)*np.minimum(1,t*300)*1.0*v+np.sin(2*np.pi*np.cumsum(330*np.exp(-t*3)+120)/SR)*np.exp(-t*9)*.35*v)
f_(atchim(1.2),ATC); m_(tambor(1.5,60,7),ATC); m_(orgao((43,50,55,58,62),.5,1.9,.004,.35),ATC)
# 4. quem cutuca o cutucador
m_(pedal((38,45,50),6.0,.8,520),23.4); [m_(sino(k,.55,1.5),23.6+i*.36) for i,k in enumerate((74,69,65,69,74,69,65,62))]; [f_(ronco(1.0,.75),t) for t in(23.5,25.0)]; f_(ronco(.9,.5),27.35); f_(assobio(.5,.5),28.3); f_(glide(600,1200,.16,.10),26.80); f_(toc(74,.7),26.98); [f_(toc(48,.42),t) for t in(27.58,28.18,28.82)]; f_(vento(.16,1.0,500,6000,.95),29.29)
# mistura
ler=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float); TT=ler(REPO+'/assets/som/pipo_tum_pim.wav'); V=np.zeros(n)
def nivel(y): y=sosfilt(butter(2,75,'high',fs=SR,output='sos'),y); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; return np.tanh(y*1.5)/1.5*1.05
for k,v in TM.items():
    y=np.load(f'{B}/l_{k}.npy').astype(float)
    y=nivel(y)*(1.3 if k=='v1' else 1.); a=int(v['ini']*SR); V[a:a+len(y)]+=y[:n-a]
en=np.convolve(np.abs(V),np.ones(7200)/7200,'same'); du=np.clip(en/.03,0,1)[:,None]; med=lambda x:filt(filt(x,500,'high'),4500); du1=du.copy(); du1[:int(.9*SR)]*=.92
m=(MUS-med(MUS)*du1*.65)*(1-.55*du1)*.60+(FX-med(FX)*du1*.4)*(1-.50*du1)*.80; X=np.column_stack([V,V])*1.5+m; X[:len(TT)]+=TT*.30; k=int(.02*SR); X[-k:]*=np.linspace(1,0,k)[:,None]
env=np.ones(n); i=np.arange(n)/SR; env*=np.interp(i,[0,1.25,1.5,3.1,3.2,3.9,4.4,D],[1.55,1.4,1.,1.,1.45,1.3,1.,1.]); X*=env[:,None]
def lufs(x): r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(r.rsplit('I:',1)[1].split('LUFS')[0])
g=0.
for _ in range(5):
    y=np.tanh(X*10**(g/20)/.85)*.85; y=y*min(1,.80/np.abs(y).max()); L=lufs(y); g+=(-14-L)
    if abs(L+14)<.15: break
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={-14-L:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample={SR}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)[:n]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',B+'/som.wav'],input=y.tobytes(),check=True); db=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
bl=int(.4*SR); o=[20*np.log10(np.sqrt(((V[i:i+bl]*1.5)**2).mean())/(np.sqrt((m[i:i+bl]**2).mean())+1e-9)) for i in range(0,n-bl,bl) if np.sqrt((V[i:i+bl]**2).mean())>.03]
print('voz do comeco sobre o fundo',round(float(20*np.log10(np.sqrt(((V[int(.12*SR):int(1.21*SR)]*1.5)**2).mean())/np.sqrt((m[int(.12*SR):int(1.21*SR)]**2).mean()))),1),'dB | LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2),'| dB: 0-1',db(0,1),'1-2',db(1,2),'2-3',db(2,3),'3-4',db(3,4),'4-7',db(4,7),'vaga',db(8,15),'| voz acima do fundo: mediana',round(float(np.median(o)),1),'pior 10%',round(float(np.percentile(o,10)),1))
