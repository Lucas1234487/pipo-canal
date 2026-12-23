# Trilha original por codigo (sem terceiros) + ambientes procedurais e do kit CC0. python3 som.py [en]
import json,os,sys,subprocess,wave
import numpy as np
from scipy.signal import oaconvolve,butter,sosfilt
from scipy.ndimage import uniform_filter1d as media   # memória baixa: float32 e convolução em blocos
SR=48000; WD=os.path.dirname(os.path.abspath(__file__)); B='/tmp/lf'; REPO=os.path.dirname(os.path.dirname(WD))
sys.argv,EN=[sys.argv[0],'x'],'en' in sys.argv; sys.path.insert(0,WD)
import render as V
n=int(V.TOTAL*SR); L=V.L; rng=np.random.default_rng(3)
def filt(x,f,t='low',o=2): return sosfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0)
def carrega(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(b,np.float32).reshape(-1,2).astype(float)
def nota(m): return 440*2**((m-69)/12)
def soma(D,x,t,g=1.):
    s=int(t*SR)
    if s<0: x=x[-s:]; s=0
    e=min(n,s+len(x))
    if e>s: D[s:e]+=x[:e-s]*g
def env(N,a,r):
    e=np.ones(N); A=min(int(a*SR),N//2); Rr=min(int(r*SR),N//2); e[:A]=np.sin(np.linspace(0,np.pi/2,A))**2; e[N-Rr:]=np.cos(np.linspace(0,np.pi/2,Rr))**2; return e
def cordas(ms,d,br=1.):      # naipe: 4 vozes desafinadas por nota, harmonicos suaves
    N=int(d*SR); t=np.arange(N)/SR; o=np.zeros((N,2))
    for m in ms:
        f=nota(m)
        for k in range(4):
            c=(rng.random()-.5)*9; pan=.5+(k-1.5)*.2; ph=2*np.pi*f*2**(c/1200)*t+.0035*f/6*np.sin(2*np.pi*(4.6+k*.21)*t+k)
            x=sum(np.sin(h*ph+rng.random()*6)*(h**-1.75)*np.exp(-(h-1)*(.42/br)) for h in range(1,8) if f*h<7000)
            x*=1+.13*np.sin(2*np.pi*(.09+.03*k)*t+rng.random()*6); o[:,0]+=x*np.sqrt(1-pan); o[:,1]+=x*np.sqrt(pan)
    return o*env(N,2.6,3.2)[:,None]*.045/np.sqrt(len(ms))
def piano(m,v=1.):
    d=5.5; t=np.arange(int(d*SR))/SR; f=nota(m); x=np.zeros_like(t)
    for h in range(1,9):
        fh=f*h*np.sqrt(1+.00035*h*h)
        if fh<9000: x+=np.sin(2*np.pi*fh*t)*(h**-1.5)*np.exp(-t*(.55+.32*h)*(f/260)**.4)
    x*=np.minimum(1,t/.006)*np.minimum(1,(d-t)/.3); p=.5+(m-66)/80; x=filt(x,2600)
    return np.dstack([x*np.sqrt(1-p),x*np.sqrt(p)])[0]*.16*v
def tambor(v=1.):
    t=np.arange(int(3*SR))/SR; x=np.sin(2*np.pi*(46*t+9*(1-np.exp(-t*16))))*np.exp(-t*2.3)+filt(rng.normal(0,1,len(t)),180)*np.exp(-t*9)*1.4
    return np.dstack([x,x])[0]*.5*v
def pizz(m,v=1.):
    t=np.arange(int(.9*SR))/SR; f=nota(m); x=sum(np.sin(2*np.pi*f*h*t)*h**-1.4*np.exp(-t*(6+3*h)) for h in range(1,7))*np.minimum(1,t/.004); return np.dstack([x,x])[0]*.12*v
def ruido(d,lo,hi,mov=.2):
    N=int(d*SR); x=rng.normal(0,1,(N,2)); x=filt(filt(x,hi),lo,'high'); t=np.arange(N)/SR
    k=.55+.3*np.sin(2*np.pi*mov*t+rng.random()*6)+.15*np.sin(2*np.pi*mov*2.7*t); x=x/(np.std(x)+1e-9)*k[:,None]; return x*env(N,min(1.2,d/3),min(1.4,d/3))[:,None]
def sino(m,d=6):
    t=np.arange(int(d*SR))/SR; f=nota(m); x=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((.5,.6,.5),(1,1,.7),(1.19,.6,.9),(1.5,.35,1.2),(2,.5,1.3),(2.74,.25,2),(3.76,.12,3)))*np.minimum(1,t/.004); return np.dstack([x,x])[0]*.09
MUS=np.zeros((n,2),np.float32); FX=np.zeros((n,2),np.float32)
cap0=[0]+[b for a,b,c in V.CARDS]+[V.TOTAL]; ini=[0]+[a for a,b,c in V.CARDS]
# acordes (midi) por capitulo; ~7,5 s cada
PR=[[[38,57,62,65],[34,58,62,65],[31,58,62,67],[33,57,61,64]],
    [[41,57,60,65],[40,55,60,67],[38,57,62,65],[34,58,62,65]],
    [[38,57,62,65],[36,55,60,64],[34,53,58,62],[33,52,57,61]],
    [[31,58,62,67],[38,57,62,65],[39,55,58,63],[38,54,57,62]],
    [[38,57,62,64],[41,57,60,65],[36,55,60,64],[31,55,58,62]],
    [[34,58,62,65],[41,57,60,65],[31,55,58,62],[38,57,62,65]],
    [[34,58,62,65],[36,55,60,64],[38,57,62,66]]]
MEL=[[74,72,69,65],[72,76,77,74],[69,67,65,64],[70,69,67,66],[74,77,76,70],[74,72,70,69],[74,76,78]]
def ult(i): return L[i]['start']+L[i]['dur']
for c in range(7):
    a,b=ini[c],(ini[c+1] if c<6 else V.TOTAL); d=b-a; k=max(3,round(d/7.5)); q=d/k; P=PR[c]
    for j in range(k):
        ch=P[j%len(P)]
        if c==6 and j>=k-2: ch=P[2]
        soma(MUS,cordas(ch,q+3.4,.75+.5*(j/k)),a+j*q-.6,.95)
        if c in(3,5,6) and j%2 or c==6 and j>=k-3: soma(MUS,cordas([ch[-1]+12],q+3,.55),a+j*q,.55)
        if j%2==0 or c in(0,6): soma(MUS,piano(MEL[c][j%len(MEL[c])],.9),a+j*q+1.1); soma(MUS,piano(ch[2]+ (12 if c==6 else 0),.55),a+j*q+q*.55)
        if c==2 and 1<=j<k-1:
            for h in range(int(q/.36)): soma(MUS,pizz(ch[0]+12+(0,7,12,7)[h%4],.5+.3*(h%4==0)),a+j*q+h*q/int(q/.36))
    if c: soma(FX,tambor(.8),a+.35)
tp=carrega(REPO+'/assets/som/pipo_tum_pim.wav'); tp=filt(tp/np.abs(tp).max(),5200)
for a in [a for a,b,c in V.CARDS]+[V.SHOTS[-1][0]/30]: soma(FX,tp,a+.18,.13)   # "tum, pim" da marca, baixo, junto com o eco
EA=next(s for s in V.SHOTS if s[2]=='ESTAMPA'); ea,eb=EA[0]/30,EA[1]/30   # estampa: a trilha some, um clique seco entra e outro sai
for a,q in((ea,1.),(eb,.6)):
    tt=np.arange(int(.12*SR))/SR; x=(filt(rng.normal(0,1,len(tt)),1500,'high')*np.exp(-tt*70)+np.sin(2*np.pi*140*tt)*np.exp(-tt*40))*.34*q; soma(FX,np.dstack([x,x])[0],a)
soma(FX,tambor(.9),V.TIT[0]+.1); soma(FX,tambor(.55),L[20]['start']-.1); soma(FX,tambor(.8),L[35]['start']+.3); soma(FX,tambor(.7),L[46]['start'])
soma(MUS,cordas([26,38,50,57,62,66,69],9.5,1.1),V.TOTAL-10,1.0)
# reverberacao
t=np.arange(int(3.6*SR))/SR; ir=filt(rng.normal(0,1,(len(t),2)),3200)*np.exp(-t*1.9)[:,None]; ir/=np.sqrt((ir**2).sum(0))
ir=ir.astype(np.float32)
def rev(x,w):
    for k in(0,1): x[:,k]+=w*oaconvolve(x[:,k],ir[:,k])[:len(x)]
    return x
MUS=rev(MUS,.55); 
# ambientes ligados ao plano
KIT=REPO+'/assets/sfx/'; fogo=carrega(KIT+'fire-crackling/fire-1.wav'); chuva=carrega(KIT+'rain-long-thunder/rain-thunder.ogg')
def rec(x,d,s=0):
    x=x[int(s*SR):]; x=np.tile(x,(int(d*SR)//len(x)+1,1))[:int(d*SR)]; x=x/(np.sqrt((x**2).mean())+1e-9); return x*env(len(x),.6,.8)[:,None]
VENTO={'v63281','v345020','v49443','v111367','v130979','v164360','v248632','v331030','v7096','v22555','v128424'}
for f0,f1,key,o,i in V.SHOTS:
    a,d=f0/30,(f1-f0)/30
    if key in VENTO: soma(FX,ruido(d+1,160,700),a-.4,.022 if key!='v345020' else .032)
    if key in('v71122','v361729'): soma(FX,ruido(d+1,120,1500,.13),a-.4,.034)
    if key in('v236711','v107189'): soma(FX,rec(fogo,d+.6),a-.2,.03 if key=='v236711' else .012)
    if key=='v11722': soma(FX,rec(chuva,d+1),a-.4,.035)
    if key in('v215347','v107336'):
        N=int(4*SR); tt=np.arange(N)/SR; soma(FX,filt(rng.normal(0,1,(N,2)),110)*((1-np.exp(-tt*5))*np.exp(-tt*1.2))[:,None],a+.3,.9)
    if key in('v202813','v270784'): soma(FX,sino(57),a+.5,.6)
    if key in('v134017','v145506','v326677','v3945','v49792'):
        for h in range(int(d*1.6)):
            tt=np.arange(int(1.6*SR))/SR; x=filt(rng.normal(0,1,(len(tt),2)),420+rng.random()*500)*np.exp(-tt*(4+3*rng.random()))[:,None]*np.minimum(1,tt/.003)[:,None]; soma(FX,x,a+rng.random()*d,.16+.16*rng.random())
    if key in('v3595','v144362'):
        for h in range(int(d)):
            tt=np.arange(int(.05*SR))/SR; x=np.sin(2*np.pi*(2300 if h%2 else 1900)*tt)*np.exp(-tt*130); soma(FX,np.dstack([x,x])[0],a+h,.055)
# sopro da vela
sp=[s for s in V.SHOTS if s[2]=='v175213'][0]; soma(FX,ruido(.9,300,1800,.9),sp[0]/30+1.5,.05)
FX=rev(FX,.25)
# silencios de proposito: a vela, 445 dias, os 10 dias, depois da meia-noite, ultima frase
g=np.ones(n,np.float32); TT=(np.arange(n)/SR).astype(np.float32)
def cala(a,b,alvo=.0,r=.9):
    global g; k=np.clip((TT-a)/r,0,1)*np.clip((b-TT)/(r*1.3),0,1); g=np.minimum(g,1-(1-alvo)*k)
cala(ult(1)-.6,L[2]['start']+.1,.0,.7); cala(ult(35)-.5,L[36]['start']+2.5,.05); cala(ult(36)-.2,L[37]['start']+.2,.08); cala(ult(45)-.2,L[47]['start'],.0,.8)
cala(ult(53)-.1,L[54]['start']+2.6,.12); cala(ult(56)-.1,L[57]['start']+3,.1); cala(ult(67)+.8,L[69]['start']+2.0,.0,1.3)
g[int(ea*SR):int(eb*SR)]=0; g=media(g,480); MUS*=g[:,None]; gf=np.ones(n,np.float32); a,b=ult(67)+1.4,L[68]['start']+6; gf[int(a*SR):int(b*SR)]=.12; gf=media(gf,SR//2); FX*=gf[:,None]
# voz
VOZ=np.zeros(n,np.float32); AD=B+('/en/aud_en' if EN else '/work/aud')
for i,l in enumerate(L):
    x=carrega(f'{AD}/l{i}.wav').mean(1); x=filt(x,75,'high'); x=x/(np.sqrt((x[np.abs(x)>.01]**2).mean())+1e-9)*.11; x=np.tanh(x*1.5)/1.5; s=int(l['start']*SR); e=min(n,s+len(x)); VOZ[s:e]+=x[:e-s]
# ducking
e=media(np.abs(VOZ),SR//5); act=np.clip(e/.02,0,1); act=media(media(act,int(.35*SR)),int(.35*SR)); duck=1-.56*act
q=np.abs(MUS).max(1)>.001; mr=float(np.sqrt((MUS[q].astype(float)**2).mean())); MUS*=.062/mr
MUS+=FX; MUS*=(duck*np.clip((V.TOTAL-TT)/1.6,0,1)*.8)[:,None]
w=wave.open(B+'/fundo.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
for i in range(0,n,SR*30): w.writeframes((np.clip(MUS[i:i+SR*30],-1,1)*32767).astype(np.int16).tobytes())
w.close(); print('OK',float(np.abs(MUS).max()))
