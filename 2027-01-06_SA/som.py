# som do short do pe no chao: narrador + choro por codigo (cavaquinho, pandeiro, flauta) + efeitos sintetizados. -14 LUFS, forte no 1o segundo
import os,json,subprocess
import numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); B='/tmp/r06'; SR=48000; D=29.2; n=round(D*SR); rng=np.random.default_rng(6); nota=lambda m:440*2**((m-69)/12)
exec('\n'.join(open(REPO+'/fila/2027-01-01_LA/som.py').read().split('\n')[9:46])); BAM2=1.88; MUS=np.zeros((n,2)); FX=np.zeros((n,2)); TM=json.load(open(B+'/timing.json')); m_=lambda x,t,g=1.:soma(MUS,x,t,g); f_=lambda x,t,g=1.:soma(FX,x,t,g)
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
def bate(v=1.): t=T(1.1); return est((sum(a*np.sin(2*np.pi*f*t+k)*np.exp(-t*q) for k,(f,a,q) in enumerate(((212,1,7),(347,.8,9),(529,.7,11),(811,.5,14),(1290,.35,18))))*.20+filt(R(1.1),2200)*np.exp(-t*34)*.8)*v)
def range_(d,v=1.): t=T(d); f=330+190*np.sin(2*np.pi*1.7*t)+60*np.sign(np.sin(2*np.pi*27*t)); x=((np.cumsum(f)/SR)%1-.5); return est(filt(filt(x,500,'high'),3200)*np.sin(np.pi*t/d)**.7*.20*v)
def dum(v=1.): return tambor(1.25*v,84,11)
def tek(v=1.): t=T(.12); return est((filt(R(.12),2400,'high')*np.exp(-t*60)*.5+np.sin(2*np.pi*780*t)*np.exp(-t*60)*.45)*.42*v,.6)
AC=[(48,(64,67,72)),(45,(61,67,69)),(50,(62,65,69)),(43,(62,65,71))]; FLA=[76,79,84,83,81,79,76,72, 73,76,79,81,79,76,73,69, 74,77,81,84,81,77,74,72, 71,74,77,79,77,74,71,67]
def choro(t0,t1,v=1.,mel=1,s=.128):
    i=0
    while t0+i*s<t1:
        t=t0+i*s; k=i%16; b,ac=AC[(i//16)%4]
        if k in(0,8): m_(baixo((b if k==0 else b+7)-0,s*6,1.*v),t); m_(dum(.62*v),t)
        if k==12: m_(baixo(b+4,s*3,.7*v),t)
        m_(tek((.85 if k in(2,6,10,14) else .34)*v),t)
        if k in(0,3,6,8,11,14): [m_(corda(n_,.52*v,.55,.35),t+.006*j) for j,n_ in enumerate(ac)]
        if mel and i%2==0: m_(pifano(FLA[(i//2)%32]+(0 if (i//64)%2==0 else 0),s*1.8,.62*v),t)
        i+=1
def espirro(t,v=1.,m=0): f_(glide(420*2**(m/12),760*2**(m/12),.09,.10*v),t); x=T(.16); f_(est(filt(R(.16),1500,'high')*np.exp(-x*22)*.42*v+np.sin(2*np.pi*(900*np.exp(-x*12)+240)*x*2**(m/12))*np.exp(-x*20)*.14*v),t+.09)
def risinho(t,v=1.): [f_(glide(760+60*(k%2),520,.07,.075*v),t+k*.10) for k in range(4)]
def grilo(a,b,v=1.):
    t=a
    while t<b: [f_(est(np.sin(2*np.pi*4300*T(.04))*np.hanning(len(T(.04)))*.030*v,.8),t+k*.055) for k in range(3)]; t+=.52
# 1. a mae chega
f_(porta(1.9),0); f_(bate(1.5),0); f_(tapa_(1.2)[:int(.8*SR)],0); m_(dum(1.8),0); [m_(metal(k,1.,1.25)*np.exp(-T(1.)*2.4)[:,None],0) for k in(43,49,55,58,61)]; [m_(corda(k,1.1,.9,.5),.30+i*.18) for i,k in enumerate((55,58,61,55,58,61,67))]; [m_(dum(.8),.36+i*.36) for i in range(4)]; f_(glide(300,1250,.40,.10),1.14); m_(tek(1.),1.14); m_(tek(1.1),1.34)
f_(vento(.32,1.5,500,7000,.95),1.56); f_(tapa_(1.3)[:int(.7*SR)],BAM2); f_(poc(1.7),BAM2); m_(dum(1.7),BAM2); m_(sino(86,.8,.9)+sino(93,.5,.9),BAM2); f_(glide(1500,300,.3,.05),BAM2+.03)
[f_(toc(60 if k%2 else 55,.24),2.36+k*.34) for k in range(5)]; m_(pedal((38,45,50),2.2,.42,420),2.1); f_(poc(1.4),2.84); risinho(2.98,1.); f_(poc(.9),3.66); f_(glide(380,720,.16,.09),3.72); f_(poc(.7),3.80)
# 2. so que...
f_(vento(.22,1.1,300,5000,.8),4.16); [m_(metal(k,.42,1.3),4.32) for k in(60,64,67,72)]; m_(dum(1.6),4.32); choro(4.36,6.30,.80); [f_(sino(k,1.,1.3),5.32+i*.07) for i,k in enumerate((84,88,91,96))]; f_(tapa_(.8)[:int(.4*SR)],5.32)
f_(rasgo(.34,1.5),6.34); m_(dum(1.3),6.38); [m_(metal(k,.30 if i<2 else .5,1.1),6.42+i*.24) for i,k in enumerate((58,57,55))]
# 3. os dois grupos
f_(vento(.25,1.,300,4500,.6),7.08); choro(7.20,12.5,.60,0); [f_(poc(.9),7.24+k*.12) for k in range(3)]; [f_(sino(98+k*2,.32,.5),7.5+k*.31) for k in range(8)]; [f_(toc(84+(k%2)*4,.30),7.6+k*.06) for k in range(38)]; f_(est(filt(R(.5),1800)*np.exp(-T(.5)*7)*.9),7.24); f_(toc(72,.8),7.76); f_(tapa_(.7)[:int(.4*SR)],9.25); f_(vento(.34,1.2,250,4000,.7),10.0); m_(dum(1.1),10.32); f_(tapa_(.7)[:int(.4*SR)],11.41); f_(assobio(.7,.9),10.7); f_(assobio(.7,.7),11.75)
# 4. quem reclamou de resfriado
f_(vento(.22,1.,300,4500,.6),12.46); [f_(toc(70+(k*5)%16,.24),12.6+k*.022) for k in range(40)]; m_(pedal((38,45,52),3.7,.9,520),12.6); [espirro(13.80+k*.125,.95,(k*3)%7) for k in range(13)]; [espirro(13.95+k*.30,.7,-5) for k in range(5)]; [m_(corda(60+k,.8,.6,.5),13.80+k*.125) for k in range(13)]; [m_(metal(k,.7,1.2),15.52) for k in(55,59,62)]; m_(dum(1.6),15.52)
# 5. o nariz
f_(vento(.2,.9,300,4500,.6),16.33); [ (m_(dum(.95*(1-.10*k)),16.5+k*.30+.012*k*k),m_(dum(.6*(1-.10*k)),16.62+k*.30+.012*k*k)) for k in range(8)]; f_(vento(2.6,.75,300,2200,.55),16.9); f_(glide(620,170,1.5,.055),17.36); [f_(toc(88,.26),17.5+k*.055) for k in range(34)]; m_(pedal((36,43,51),3.6,.8,420),16.5); [f_(poc(.8),19.08+k*.42) for k in range(2)]; f_(glide(260,420,.2,.07),19.12)
m_(dum(1.8),20.15); [m_(metal(k,.55,1.3),20.15) for k in(60,64,67,70)]; [f_(poc(1.1),20.15+k*.07) for k in range(6)]; risinho(20.35,1.3); choro(20.28,20.98,1.,1)
# 6. empate
f_(vento(.2,.9,300,4500,.6),20.90); [m_(corda(n_,.9,.6,.5),21.05+k*.19) for k,n_ in enumerate((45,52,48,51,45,52,48,51,45,50))]; [f_(toc(66,.35),21.14+k*.38) for k in range(6)]; risinho(21.5,.9); risinho(22.6,.8); f_(toc(72,.7),22.26); f_(range_(.32,.8),23.42); f_(bate(1.2),23.78); m_(dum(1.3),23.78); f_(toc(80,.6),23.95); m_(dum(1.7),24.44); [f_(sino(k,1.1,1.4),24.44+i*.10) for i,k in enumerate((88,88,95))]; [m_(metal(k,.62,1.2),24.46) for k in(55,60,64,67)]; [f_(glide(2300+260*(k%2),2350+260*(k%2),.05,.05),24.50+k*.05) for k in range(9)]
# 7. ela vem vindo
f_(vento(.2,.8,300,4500,.6),25.18); grilo(25.35,29.0,1.); m_(pedal((36,43),3.8,.65,340),25.3); [f_(sino(k,.6,.9),26.44+i*.05) for i,k in enumerate((91,95,98))]
for k,(t,v) in enumerate(((27.25,.7),(27.72,1.),(28.16,1.35),(28.56,1.7),(28.90,2.1))): m_(dum(v),t); f_(toc(42,.8*v),t); m_(metal(38+k,.34,.55*v),t)
f_(est(filt(R(1.7),2600)*np.linspace(0,1,int(1.7*SR))**2*.16),27.5)
# mistura
ler=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float); TT=ler(REPO+'/assets/som/pipo_tum_pim.wav'); V=np.zeros(n)
def nivel(y): y=sosfilt(butter(2,75,'high',fs=SR,output='sos'),y); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; return np.tanh(y*1.5)/1.5*1.05
for k,v in TM.items():
    y=np.load(f'{B}/l_{k}.npy').astype(float)
    y=nivel(y)*{'v1':1.36,'n2':1.30,'n3':1.12,'n6':1.06}.get(k,1.); a=int(v['ini']*SR); V[a:a+len(y)]+=y[:n-a]
en=np.convolve(np.abs(V),np.ones(7200)/7200,'same'); du=np.clip(en/.03,0,1)[:,None]; med=lambda x:filt(filt(x,500,'high'),4500); du1=du.copy(); du1[:int(.9*SR)]*=.92
m=(MUS-med(MUS)*du1*.65)*(1-.55*du1)*.60+(FX-med(FX)*du1*.4)*(1-.50*du1)*.80; X=np.column_stack([V,V])*1.5+m; X[:len(TT)]+=TT*.30; k=int(.02*SR); X[-k:]*=np.linspace(1,0,k)[:,None]
env=np.ones(n); i=np.arange(n)/SR; env*=np.interp(i,[0,1.54,1.84,1.86,2.05,2.5,4.2,4.34,6.3,D],[1.55,1.4,1.05,1.45,1.10,.90,.88,1.12,1.02,1.]); X*=env[:,None]
def lufs(x): r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(r.rsplit('I:',1)[1].split('LUFS')[0])
g=0.
for _ in range(5):
    y=np.tanh(X*10**(g/20)/.85)*.85; y=y*min(1,.80/np.abs(y).max()); L=lufs(y); g+=(-14-L)
    if abs(L+14)<.15: break
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={-14-L:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample={SR}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)[:n]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',B+'/som.wav'],input=y.tobytes(),check=True); db=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
bl=int(.4*SR); o=[20*np.log10(np.sqrt(((V[i:i+bl]*1.5)**2).mean())/(np.sqrt((m[i:i+bl]**2).mean())+1e-9)) for i in range(0,n-bl,bl) if np.sqrt((V[i:i+bl]**2).mean())>.03]
print('voz do comeco sobre o fundo',round(float(20*np.log10(np.sqrt(((V[int(.12*SR):int(1.60*SR)]*1.5)**2).mean())/np.sqrt((m[int(.12*SR):int(1.60*SR)]**2).mean()))),1),'dB | LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2),'| dB: 0-1',db(0,1),'1-2',db(1,2),'2-3',db(2,3),'3-4',db(3,4),'4-7',db(4,7),'meio',db(8,15),'| voz acima do fundo: mediana',round(float(np.median(o)),1),'pior 10%',round(float(np.percentile(o,10)),1))
print('voz sobre o fundo, por fala: '+' | '.join(f"{k} {20*np.log10(np.sqrt(((V[int(v['ini']*SR):int((v['ini']+v['dur'])*SR)]*1.5)**2).mean())/np.sqrt((m[int(v['ini']*SR):int((v['ini']+v['dur'])*SR)]**2).mean())):.1f}" for k,v in TM.items()))
