# som do short da escola: narrador + trilha por codigo (gongo, tambor de mao, lira) + efeitos sintetizados. -14 LUFS, forte no 1o segundo
import os,json,subprocess
import numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); B='/tmp/r29'; SR=48000; D=29.95; n=round(D*SR); rng=np.random.default_rng(29); nota=lambda m:440*2**((m-69)/12)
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
# 1. sala: gongo na chegada, vara na mesa
def varada(t,v=1.): f_(vento(.16,1.1*v,600,6000,.85),t-.15); f_(tapa_(1.05*v)[:int(.7*SR)],t); f_(aro(3.*v),t); m_(tambor(1.5*v,62,7),t)
[m_(sino(k,g,2.6),0) for k,g in((38,2.6),(45,1.7),(50,1.3),(57,.8))]; m_(tambor(1.9,50,4),0); [m_(metal(k,1.0,1.1)*np.exp(-T(1.0)*3)[:,None],0) for k in(38,45,51)]; f_(porta(.8),0)
m_(pedal((38,45,51),9.0,1.0,520),0.); f_(vento(.3,1.1,300,3500,.8),.74); m_(metal(38,.55,1.5),1.0); m_(metal(39,.55,1.2),1.0); m_(tambor(1.4,56,6),1.0)
for k in range(24):
    t=.5+k*.275
    if t<6.9: m_(aro(.45 if k%2 else .75,.35),t); (k%6==3 and m_(tambor(.55,74,11),t))
f_(glide(300,900,.30,.12),3.46); f_(glide(800,240,.16,.12),4.42); f_(papel(1.),5.1); f_(rasgo(.22,.6),6.35); [varada(s) for s in(2.96,4.58,6.33)]; [varada(7.25+.205*k,.72) for k in range(6)]; f_(cacos(.6),8.3)
# 2. tabuleta: lira devagar
f_(vento(.4,.9,200,3000,.5),8.95); m_(pedal((50,57,62),3.6,1.1,1300),9.0); [m_(corda(k,1.05,.5,2.0),9.05+i*.285) for i,k in enumerate((62,66,69,74,75,74,69,66,63,62,66,69))]; f_(toc(70,.9),9.92); f_(sino(86,.7),9.95); f_(sino(81,.7),11.02); f_(papel(.9),11.0)
# 3. mosaico: tambor de mao e lira em 6/8
s=.182; MEL=[74,0,75,74,0,70,69,0,66,67,0,69,70,0,69,67,0,66,63,0,66,62,0,0]
for i in range(int((22.0-12.5)/s)):
    t=12.5+i*s; k=i%6; q=MEL[i%24]
    if k==0: m_(tambor(1.15,70,8),t); m_(baixo((38,38,43,39)[(i//12)%4],.5,1.0),t)
    if k in(3,5): m_(aro(1.0,.4),t); m_(palma(.40),t)
    if k==2: m_(tambor(.6,96,12),t)
    if q: m_(corda(q,.95,.7,.9),t); (t>16.7 and m_(pifano(q+12,s*1.7,.42),t))
    m_(corda((50,57,62,57,62,66)[k],.42,.4,.6),t)
f_(sino(88,1.),13.52); f_(sino(93,.8),13.6); f_(toc(74,.9),14.7); f_(papel(1.),14.72); f_(vento(.3,.8,400,4000,.5),16.66); f_(glide(300,620,.3,.14),17.66); f_(toc(66,.8),17.95)
for k in range(7): f_(glide(420+70*k,560+80*k,.07,.13),18.56+k*.075)
f_(papel(1.5,.35),19.58); f_(sino(83,.7),19.62); f_(toc(60,1.),20.4); f_(sino(86,.8),20.5); [f_(sino(k,1.1-.1*i,1.8),21.40+i*.06) for i,k in enumerate((93,98,102,105))]
# 4. promessa da escola: batida de vitoria
[m_(metal(k,.42,1.5),22.13) for k in(50,57,62,66)]; m_(tambor(1.8,50,5),22.13); f_(vento(.34,1.,300,5000,.85),22.94); f_(toc(52,1.6),23.28); f_(aro(2.4),23.28)
for i in range(9): t=22.13+i*.272; m_(tambor(1.2,56,7),t) if i%2==0 else m_(palma(1.5),t); m_(aro(.6),t+.136)
[m_(metal(k,.24,1.1),23.30+i*.17) for i,k in enumerate((62,62,65,67,62,69,67))]; f_(sino(90,.9),23.32)
# 5. museu
f_(vento(.35,1.1,300,4000,.3),24.55); f_(tambor(1.6,60,8),24.74); f_(cacos(.35),24.76); m_(pedal((45,52,57),3.6,1.,900),24.6); [m_(metal(k,.26,1.0),25.1+i*.40) for i,k in enumerate((33,40,33,41,33,40,38))]; [(f_(aro(1.6),t),f_(vento(.12,.7,2500,9000,.2),t)) for t in(25.65,26.4,27.3)]
# 6. dia seguinte: corre, freia, e o gongo recomeca
f_(vento(.35,1.,300,4000,.4),27.98); m_(pedal((38,45,51),2.1,1.2,520),28.); [f_(toc(78 if k%2 else 72,.95),28.86+k*.075) for k in range(8)]; f_(glide(1500,700,.22,.10),29.44); f_(papel(1.1,.25),29.46); f_(vento(.42,.9,300,4500,.95),29.52)
# mistura
ler=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float); TT=ler(REPO+'/assets/som/pipo_tum_pim.wav'); V=np.zeros(n)
def nivel(y): y=sosfilt(butter(2,75,'high',fs=SR,output='sos'),y); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; return np.tanh(y*1.5)/1.5*1.05
for k,v in TM.items():
    y=np.load(f'{B}/l_{k}.npy').astype(float)
    y=nivel(y)*(1.5 if k=='v1' else 1.12 if k in('v2','v3','v4') else 1.); a=int(v['ini']*SR); V[a:a+len(y)]+=y[:n-a]
en=np.convolve(np.abs(V),np.ones(7200)/7200,'same'); du=np.clip(en/.03,0,1)[:,None]; med=lambda x:filt(filt(x,500,'high'),4500); du1=du.copy(); du1[:int(.9*SR)]*=.92
m=(MUS-med(MUS)*du1*.65)*(1-.55*du1)*.60+(FX-med(FX)*du1*.4)*(1-.50*du1)*.80; X=np.column_stack([V,V])*1.5+m; X[:len(TT)]+=TT*.30; k=int(.02*SR); X[-k:]*=np.linspace(1,0,k)[:,None]
env=np.ones(n); i=np.arange(n)/SR; env*=np.interp(i,[0,1.6,2.2,D],[1.75,1.35,1.,1.]); X*=env[:,None]
def lufs(x): r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(r.rsplit('I:',1)[1].split('LUFS')[0])
g=0.
for _ in range(5):
    y=np.tanh(X*10**(g/20)/.85)*.85; y=y*min(1,.80/np.abs(y).max()); L=lufs(y); g+=(-14-L)
    if abs(L+14)<.15: break
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={-14-L:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample={SR}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)[:n]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',B+'/som.wav'],input=y.tobytes(),check=True); db=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
bl=int(.4*SR); o=[20*np.log10(np.sqrt(((V[i:i+bl]*1.5)**2).mean())/(np.sqrt((m[i:i+bl]**2).mean())+1e-9)) for i in range(0,n-bl,bl) if np.sqrt((V[i:i+bl]**2).mean())>.03]
print('voz do comeco sobre o fundo',round(float(20*np.log10(np.sqrt(((V[int(.10*SR):int(1.65*SR)]*1.5)**2).mean())/np.sqrt((m[int(.10*SR):int(1.65*SR)]**2).mean()))),1),'dB | LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2),'| dB: 0-1',db(0,1),'1-2',db(1,2),'2-3',db(2,3),'3-4',db(3,4),'4-7',db(4,7),'mosaico',db(13,22),'| voz acima do fundo: mediana',round(float(np.median(o)),1),'pior 10%',round(float(np.percentile(o,10)),1))
