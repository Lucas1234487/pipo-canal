# som do short da manga: vozes + trilha por codigo (suspense, detetive, baiao) + efeitos sintetizados. -14 LUFS, forte no 1o segundo
import os,json,subprocess
import numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); B='/tmp/r28'; SR=48000; D=36.95; n=round(D*SR); rng=np.random.default_rng(28); nota=lambda m:440*2**((m-69)/12)
exec('\n'.join(open(REPO+'/fila/2027-01-01_LA/som.py').read().split('\n')[9:46])); MUS=np.zeros((n,2)); FX=np.zeros((n,2)); TM=json.load(open(B+'/timing.json')); m_=lambda x,t,g=1.:soma(MUS,x,t,g); f_=lambda x,t,g=1.:soma(FX,x,t,g)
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
def disco(v=1.): t=T(.40); f=700+2600*np.abs(np.sin(2*np.pi*3.4*t))**1.5*np.exp(-t*2.2); return est((filt(filt(R(.40),500,'high'),5200)*np.sin(2*np.pi*np.cumsum(f)/SR)*1.1+np.sin(2*np.pi*np.cumsum(f*.5)/SR)*.22)*np.minimum(1,t*120)*np.minimum(1,(.40-t)*22)*.42*v)   # disco arranhando
# 1. suspense e tempo parado
susto(0); m_(pedal((38,45),3.7,1.3,420),0); batidas((1.72,2.3,2.86)); relogio(1.75,3.4,.34,.5); f_(plim(.55),1.66); f_(vento(.28,.55),1.90); f_(vento(.42,1.7,300,5200,.35),3.03); f_(disco(1.5),3.47); f_(aro(3.2),3.50); f_(toc(43,1.6),3.50); f_(glide(420,70,.22,.20),3.50)
relogio(3.98,7.3,.42,.5); m_(pedal((57,64,69),3.9,.9,1300),3.55); [m_(corda(k,.75,.35,1.2),3.98+i*.5) for i,k in enumerate((57,64,69,64,57,63,68))]
[f_(toc(80+k%2*3,.45),4.5+1.55/4*k) for k in range(1,5)]; f_(glide(480,1500,.42,.11),6.34); f_(toc(72,.8),6.87)
# 2. delegacia: baixo andando, estalos
b=.5455; f_(aro(2.4),7.42); f_(vento(.2,.8,800,7000,.2),7.42); L=[33,36,38,39,40,38,36,43,33,36,38,39,40,43]
for i,k in enumerate(L):
    t=7.44+i*b
    if t<14.5: m_(baixo(k+12,b*.9,1.25),t); (i%2 and m_(palma(1.25),t)); m_(aro(.5),t+b*.66); (i%4==2 and [m_(corda(x,.55,.6,.7),t+b*.66) for x in(60,64,67)])
f_(sino(88,1.1),8.62); f_(sino(93,.8),8.70); [f_(sino(76 if k%2 else 81,.7,.35),9.6+k*.125*2) for k in range(3)]; [f_(toc(66+k%2*5,.55),10.45+k*.286) for k in range(4)]; f_(porta(.8),11.50); m_(metal(51,.6,1.1),11.5); m_(metal(57,.6,.9),11.5); f_(tambor(1.4,70,9),12.45); f_(papel(1.4),12.45); f_(sino(84,.8),12.5); f_(sino(91,.8),12.6)
f_(vento(.5,.8,200,1500,.8),13.0); m_(metal(38,.42,1.3),13.55); m_(metal(38,1.0,1.3),14.0); m_(tambor(1.2,44,5),14.0); f_(vento(.55,1.2,200,3500,.92),14.45)
# 3. cordel: baiao (zabumba, triangulo, sanfona, pifano)
b=60/112; s=b/4; T3=14.98; T4=28.95; ML=[(74,2),(76,1),(78,1),(80,2),(81,2),(78,2),(76,1),(74,1),(72,2),(74,2),(69,2),(72,1),(74,1),(76,2),(78,2),(76,2),(74,1),(72,1),(74,4)]
i=0
while T3+i*s<31.5:
    t=T3+i*s; k=i%8; v=1 if t<T4 else .9
    if k in(0,3): m_(tambor(1.15 if k==0 else .95,60,8),t)
    if k in(2,6): m_(aro(.95,.4),t); m_(palma(.35),t)
    m_(triang(1.1 if k%4==2 else .7,k%4==2),t)
    if k in(2,6) and t<T4: m_(sanfona((62,66,69,72) if (i//16)%2==0 else (64,68,71,74),s*1.3,1.),t)
    if k==0: m_(baixo((38,38,40,33)[(i//16)%4],b*.8,1.),t); m_(baixo((45,45,47,40)[(i//16)%4],b*.5,.8),t+3*s)
    i+=1
t=T3+.02
while t<T4-1:
    for k,d in ML:
        if t<T4-1: m_(pifano(k,d*s*.95,.62),t)
        t+=d*s
f_(papel(1.4,.35),14.99)
for t in(18.62,20.0,24.6,28.42): f_(vento(.36,1.,500,5000,.5),t-.04); f_(papel(1.1,.3),t+.26)
f_(rasgo(.34,.45),27.16); f_(porta(.45),27.22); f_(tambor(1.5,66,9),27.86); f_(papel(1.4),27.86)
f_(vento(2.75,1.15,200,4200,.94),28.92); [f_(sino(69+k*5,.75,1.),28.95+2.7*u) for k,u in enumerate((.18,.36,.50,.63,.76,.88))]
# 4. canudo, pancada, dia seguinte
f_(aro(2.),31.65); relogio(31.7,32.7,.42,.5)
for k in range(9): t=T(.10); f_(est(filt(R(.10),900+140*k)*np.sin(np.pi*t/.10)*.34*(1+.5*np.sin(2*np.pi*31*t))),31.70+k*.105)
f_(vento(.36,1.7,300,5200,.8),32.74); f_(tapa_(1.55),33.04); f_(porta(1.),33.04); f_(cacos(1.1),33.08)
[m_(sino(k,.9,1.6),33.5+i*.27) for i,k in enumerate((76,72,79,72,76))]; [(f_(glide(170,330+30*k,.12,.62),33.80+k*.24),f_(glide(340,520+30*k,.07,.22),33.84+k*.24)) for k in range(4)]
f_(aro(2.6),34.62); f_(toc(90,.9),34.63); susto(34.66,.72); m_(pedal((38,45),2.4,1.3,420),34.6); batidas((35.0,36.86-.3),.5)
# mistura
ler=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float); TT=ler(REPO+'/assets/som/pipo_tum_pim.wav'); V=np.zeros(n)
def nivel(y): y=sosfilt(butter(2,75,'high',fs=SR,output='sos'),y); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; return np.tanh(y*1.5)/1.5*1.05
for k,v in TM.items():
    y=np.load(f'{B}/l_{k}.npy').astype(float)
    if k=='vo1': i=np.arange(len(y)); y=np.interp(i+SR*.00055*np.sin(2*np.pi*5.4*i/SR),i,y)   # voz de vo: tremor leve
    y=nivel(y)*(1.45 if k=='vo1' else 1.22 if k=='ne' else 1.); a=int(v['ini']*SR); V[a:a+len(y)]+=y[:n-a]
en=np.convolve(np.abs(V),np.ones(7200)/7200,'same'); du=np.clip(en/.03,0,1)[:,None]; med=lambda x:filt(filt(x,500,'high'),4500); du1=du.copy(); du1[:int(.9*SR)]*=.92
m=(MUS-med(MUS)*du1*.65)*(1-.55*du1)*.60+(FX-med(FX)*du1*.4)*(1-.50*du1)*.80; X=np.column_stack([V,V])*1.5+m; X[:len(TT)]+=TT*.30; k=int(.02*SR); X[-k:]*=np.linspace(1,0,k)[:,None]
env=np.ones(n); i=np.arange(n)/SR; env*=np.interp(i,[0,.9,1.5,3.4,3.6,D],[1.5,1.4,1.,1.,1.,1.]); X*=env[:,None]
def lufs(x): r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(r.rsplit('I:',1)[1].split('LUFS')[0])
g=0.
for _ in range(5):
    y=np.tanh(X*10**(g/20)/.85)*.85; y=y*min(1,.80/np.abs(y).max()); L=lufs(y); g+=(-14-L)
    if abs(L+14)<.15: break
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={-14-L:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample={SR}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)[:n]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',B+'/som.wav'],input=y.tobytes(),check=True); db=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
bl=int(.4*SR); o=[20*np.log10(np.sqrt(((V[i:i+bl]*1.5)**2).mean())/(np.sqrt((m[i:i+bl]**2).mean())+1e-9)) for i in range(0,n-bl,bl) if np.sqrt((V[i:i+bl]**2).mean())>.03]
print('voz da vo sobre o fundo',round(float(20*np.log10(np.sqrt(((V[int(.16*SR):int(1.68*SR)]*1.5)**2).mean())/np.sqrt((m[int(.16*SR):int(1.68*SR)]**2).mean()))),1),'dB | LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2),'| dB: 0-1',db(0,1),'1-2',db(1,2),'2-3',db(2,3),'3-4',db(3,4),'4-7',db(4,7),'cordel',db(16,28),'| voz acima do fundo: mediana',round(float(np.median(o)),1),'pior 10%',round(float(np.percentile(o,10)),1))
