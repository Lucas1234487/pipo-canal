# som do short da reclamacao: narrador + trilha por codigo (alaude, darbuca) + efeitos sintetizados. -14 LUFS, forte no 1o segundo
import os,json,subprocess
import numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); B='/tmp/r31'; SR=48000; D=27.05; n=round(D*SR); rng=np.random.default_rng(31); nota=lambda m:440*2**((m-69)/12)
exec('\n'.join(open(REPO+'/fila/2027-01-01_LA/som.py').read().split('\n')[9:46])); BAM2=3.50; MUS=np.zeros((n,2)); FX=np.zeros((n,2)); TM=json.load(open(B+'/timing.json')); m_=lambda x,t,g=1.:soma(MUS,x,t,g); f_=lambda x,t,g=1.:soma(FX,x,t,g)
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
HI=[62,63,66,67,69,70,72,74]; FR=[0,2,3,2,1,0,1,2, 4,3,2,3,2,1,0,0, 4,5,4,3,2,3,4,4, 3,2,1,2,1,0,0,0]
def feira(t0,t1,v=1.,s=.145,mel=1):
    i=0
    while t0+i*s<t1:
        t=t0+i*s; k=i%16
        if k in(0,6,10): m_(dum(.95*v),t)
        if k in(2,4,7,8,12,14): m_(tek((1.0 if k in(4,12) else .6)*v),t)
        if k in(0,8): m_(baixo((38,38,39,36)[(i//16)%4],s*5,1.05*v),t)
        if mel and i%2==0: m_(corda(HI[FR[(i//2)%32]]+12*0,1.15*v,.75,.55),t); (i%8==6 and m_(corda(HI[FR[(i//2)%32]]+0,.7*v,.75,.3),t+s))
        i+=1
def assobia(t0,L,v=1.):
    t=t0
    for m,d in L: x=T(d); f=nota(m)*(1+.008*np.sin(2*np.pi*6*x)); f_(est(np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,x*40)*np.minimum(1,(d-x)*30)*.045*v,.62),t); t+=d
# 1. balcao
f_(bate(1.7),0); f_(tapa_(1.1)[:int(.8*SR)],0); m_(dum(1.6),0); m_(tek(1.4),0); [m_(metal(k,.8,1.0)*np.exp(-T(.8)*4)[:,None],0) for k in(38,45,51)]; f_(porta(.8),0); m_(dum(1.),.38); m_(tek(1.1),.60); m_(dum(.9),.82); m_(tek(1.),1.04); m_(tek(.8),1.20); m_(dum(1.),1.40); assobia(.55,((86,.16),(88,.16),(91,.3),(88,.16),(86,.3)),.8)
f_(range_(.26,.55),2.02); f_(range_(.26,.55),2.70); f_(est(filt(R(1.5),3500,'high')*np.linspace(0,1,int(1.5*SR))**2*.05),1.9); f_(toc(50,.35),2.96); f_(vento(.24,1.2,400,6000,.9),BAM2-.26)
f_(bate(1.4),BAM2); f_(tapa_(1.5)[:int(.9*SR)],BAM2); f_(porta(1.),BAM2); f_(cacos(1.0),BAM2+.03); m_(dum(1.8),BAM2); feira(3.94,7.1,.85); f_(toc(72,.8),4.5); assobia(4.6,((86,.2),(88,.2),(91,.36),(88,.2),(86,.2),(83,.36)),.6)
# 2. pediu e chegou
f_(vento(.25,1.,300,4500,.6),7.06); feira(7.16,11.55,1.); f_(toc(74,.8),7.76); [f_(sino(k,.8,1.2),8.95+i*.07) for i,k in enumerate((86,90,93))]; f_(papel(.8),9.0); [m_(metal(k,.30 if i<2 else .62,1.3),10.32+i*.27) for i,k in enumerate((57,56,51))]; f_(est(((np.cumsum(190+30*np.sin(2*np.pi*3*T(1.1)))/SR)%1-.5)*.05*np.sin(np.pi*T(1.1)/1.1)),10.4); f_(porta(.6),10.32)
# 3. mensageiro
f_(vento(.2,1.,300,4500,.6),11.56); m_(pedal((38,45),2.4,1.,520),11.6); f_(glide(300,520,.26,.10),12.12); f_(poc(1.6),12.42); f_(tapa_(.9)[:int(.5*SR)],12.42); f_(glide(1300,320,.62,.13),12.5); f_(tambor(1.5,62,8),13.40); f_(cacos(.5),13.42); [f_(glide(2100+300*(k%2),2600+300*(k%2),.07,.06),13.55+k*.13) for k in range(4)]
# 4. a pilha
m_(pedal((38,44,50),5.2,1.,560),14.06); [m_(tek(.30+.03*k),14.3+k*.12) for k in range(15)]; feira(14.2,16.1,.55,.145,0); f_(range_(.42,1.1),16.16); f_(porta(.8),16.52); f_(toc(72,.7),16.47); [m_(tek(.5),16.7+k*.08) for k in range(7)]
for k in range(46): f_(toc(44+int(rng.integers(0,14)),.75+.35*rng.random()),17.62+k*.036); (k%6==0 and f_(bate(.42),17.66+k*.036))
f_(est(filt(R(1.9),260)*np.sin(np.pi*T(1.9)/1.9)*1.6),17.5); f_(cacos(.9),18.4)
# 5. recorde
f_(vento(.25,1.,300,4500,.6),19.28); [m_(metal(k,.22,1.3),19.44+i*.2) for i,k in enumerate((62,62,62))]; [m_(metal(k,.8,1.2),20.04) for k in(62,66,69)]; m_(dum(1.6),20.04); feira(20.5,22.4,.8); [f_(sino(k,1.,1.3),20.76+i*.06) for i,k in enumerate((86,90,93,98))]; f_(sino(91,.9),21.56); [f_(toc(52-k,.6),21.63+k*.07) for k in range(4)]
# 6. a espera
m_(pedal((38,45),2.8,.7,420),22.5); f_(vento(1.4,.35,200,1500,.5),22.6); [f_(toc(86,.32),22.75+k*.5) for k in range(5)]; f_(aro(2.2),24.0); [f_(toc(90-k*3,.75),24.02+k*.075) for k in range(7)]; [f_(est(np.sin(2*np.pi*4300*T(.05))*np.hanning(len(T(.05)))*.05),24.7+k*.09) for k in range(5)]
# 7. hoje
f_(vento(.2,.9,300,4500,.6),25.30); f_(est(np.sin(2*np.pi*1760*T(.11))*.09),25.5); f_(est(np.sin(2*np.pi*1760*T(.11))*.09),25.72); f_(rasgo(.28,.8),26.08); f_(glide(320,900,.28,.13),26.2); f_(vento(.55,1.1,250,5000,.95),26.48); [m_(tek(.5+.12*k),26.5+k*.09) for k in range(6)]
# mistura
ler=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float); TT=ler(REPO+'/assets/som/pipo_tum_pim.wav'); V=np.zeros(n)
def nivel(y): y=sosfilt(butter(2,75,'high',fs=SR,output='sos'),y); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; return np.tanh(y*1.5)/1.5*1.05
for k,v in TM.items():
    y=np.load(f'{B}/l_{k}.npy').astype(float)
    y=nivel(y)*(1.3 if k=='v1' else 1.); a=int(v['ini']*SR); V[a:a+len(y)]+=y[:n-a]
en=np.convolve(np.abs(V),np.ones(7200)/7200,'same'); du=np.clip(en/.03,0,1)[:,None]; med=lambda x:filt(filt(x,500,'high'),4500); du1=du.copy(); du1[:int(.9*SR)]*=.92
m=(MUS-med(MUS)*du1*.65)*(1-.55*du1)*.60+(FX-med(FX)*du1*.4)*(1-.50*du1)*.80; X=np.column_stack([V,V])*1.5+m; X[:len(TT)]+=TT*.30; k=int(.02*SR); X[-k:]*=np.linspace(1,0,k)[:,None]
env=np.ones(n); i=np.arange(n)/SR; env*=np.interp(i,[0,1.75,1.95,3.3,3.46,4.1,4.6,D],[1.5,1.35,.85,.85,1.4,1.25,1.,1.]); X*=env[:,None]
def lufs(x): r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(r.rsplit('I:',1)[1].split('LUFS')[0])
g=0.
for _ in range(5):
    y=np.tanh(X*10**(g/20)/.85)*.85; y=y*min(1,.80/np.abs(y).max()); L=lufs(y); g+=(-14-L)
    if abs(L+14)<.15: break
y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={-14-L:.2f}dB,aresample=192000,alimiter=limit=0.80:level=0:attack=2:release=60,aresample={SR}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)[:n]
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',B+'/som.wav'],input=y.tobytes(),check=True); db=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-9),1)
bl=int(.4*SR); o=[20*np.log10(np.sqrt(((V[i:i+bl]*1.5)**2).mean())/(np.sqrt((m[i:i+bl]**2).mean())+1e-9)) for i in range(0,n-bl,bl) if np.sqrt((V[i:i+bl]**2).mean())>.03]
print('voz do comeco sobre o fundo',round(float(20*np.log10(np.sqrt(((V[int(.12*SR):int(1.79*SR)]*1.5)**2).mean())/np.sqrt((m[int(.12*SR):int(1.79*SR)]**2).mean()))),1),'dB | LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2),'| dB: 0-1',db(0,1),'1-2',db(1,2),'2-3',db(2,3),'3-4',db(3,4),'4-7',db(4,7),'meio',db(8,15),'| voz acima do fundo: mediana',round(float(np.median(o)),1),'pior 10%',round(float(np.percentile(o,10)),1))
