# Trilha original por codigo: relogio grave no corpo, percussao nas tres cenas, silencio antes de cada virada. python3 som.py -> /tmp/ld30/fundo.wav
import json,os,sys,subprocess,wave,ast,re
import numpy as np
from scipy.signal import oaconvolve,butter,sosfilt
from scipy.ndimage import uniform_filter1d as media
SR=48000; WD=os.path.dirname(os.path.abspath(__file__)); B='/tmp/ld30'; REPO=os.path.dirname(os.path.dirname(WD)); sys.argv=['x']; sys.path.insert(0,WD)
import render as V
from roteiro_fonte import CENAS
n=int(V.TOTAL*SR); L=V.L; rng=np.random.default_rng(12)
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
def lista(arq,nome): return ast.literal_eval(re.search(nome+r' = (\[.*\])',open(f'{WD}/anim/{arq}.py').read()).group(1))
T0={k:V.bounds[a] for k,(a,b) in CENAS.items()}; T1={k:V.bounds[b+1] for k,(a,b) in CENAS.items()}
HIT=dict(calendarios=[(h[0],h[3]) for h in lista('calendarios','HITS')],samoa=lista('samoa','GOLPES'),datas=lista('datas','GOLPES')); MUDO=dict(calendarios=(24.95,26.04),samoa=(25.2,26.23),datas=(22.45,23.5))
est=lambda x,p=.5:np.dstack([x*np.sqrt(1-p)*1.4,x*np.sqrt(p)*1.4])[0]
def bumbo(v=1.): t=np.arange(int(.4*SR))/SR; return est(np.tanh(3.5*np.sin(2*np.pi*(46*t+7*(1-np.exp(-t*30)))))*np.exp(-t*8)*.34*v)
def palma(v=1.): t=np.arange(int(.3*SR))/SR; return est(filt(filt(rng.normal(0,1,len(t)),900,'high'),6500)*(np.exp(-t*17)+.7*np.exp(-np.abs(t-.014)*400))*.16*v)
def baixo(m,d,v=1.,corte=520): t=np.arange(int(d*SR))/SR; f=nota(m); x=sum(((f*k*t+k)%1)-.5 for k in(1,1.006,.5)); return est(filt(np.tanh(x*1.6),corte)*np.exp(-t*1.4)*np.minimum(1,(d-t)*60)*np.minimum(1,t*300)*.2*v)
def metal(m,d,v=1.,corte=2600): t=np.arange(int(d*SR))/SR; f=nota(m); x=sum(((f*k*t+i*.3)%1)-.5 for i,k in enumerate((1,1.007,1.498,2))); return est(filt(np.tanh(x*1.4),corte)*np.exp(-t*4.5)*np.minimum(1,t*200)*.12*v,.6)
def boom(f): t=np.arange(int(2.4*SR))/SR; x=np.sin(2*np.pi*np.cumsum(30+90*np.exp(-t*7))/SR)*np.exp(-t*2)+filt(rng.normal(0,1,len(t)),700)*np.exp(-t*6)*1.5+rng.normal(0,1,len(t))*np.exp(-t*28)*.4; return est(np.tanh(x*1.6)*.30*f)
rp=np.random.default_rng(77)   # sorteio proprio: o resto da trilha nao muda
def papel(v=1.):   # folha: chiado curto e batida leve
    t=np.arange(int(.26*SR))/SR; x=filt(filt(rp.normal(0,1,len(t)),1400,'high'),7500)*(np.exp(-t*30)*.5+np.exp(-((t-.05)/.03)**2)*.35)+np.sin(2*np.pi*165*t)*np.exp(-t*45)*.35; return est(x*np.minimum(1,t*600)*np.minimum(1,(.26-t)*60)*.20*v,.5)
def sobe(d): t=np.arange(int(d*SR))/SR; u=t/d; return est((filt(rng.normal(0,1,len(t)),1600,'high')*u**2.6*.4+np.sin(2*np.pi*np.cumsum(70*2**(u*3.3))/SR)*u**2*.5)*np.minimum(1,(d-t)*150)*.22)
def tique(m,v=1.,p=.5): t=np.arange(int(.12*SR))/SR; f=nota(m); return est((np.sin(2*np.pi*f*t)*np.exp(-t*60)+.6*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*90))*np.minimum(1,t*2500)*.075*v,p)
def ult(i): return L[i]['start']+L[i]['dur']
# ---- cenas
for k,t0 in T0.items():
    d=T1[k]-t0; q0,q1=MUDO[k]; na=lambda t:q0-.02<=t<q1
    if k=='calendarios':
        bt=.5; R=[38,38,41,36]
        for i in range(int(d/bt*4)):
            t=i*bt/4; s=i%16; c=i//16; g=R[c%4]; forte=t>q1 or 15.2<t<q0 or t<2.9
            if na(t) or t>37.5 and s%8: continue
            if s in((0,6,8,14) if forte else (0,8)): soma(MUS,bumbo(),t0+t)
            if s in(4,12): soma(MUS,palma(1. if forte else .6),t0+t)
            if s in((0,3,6,10,14) if forte else (0,6,10)): soma(MUS,baixo(g-(0 if s else 0),bt*.75,1.),t0+t)
            if s in((0,3,6,11) if forte else (0,6)): soma(MUS,metal(g+24+{0:0,3:3,6:7,11:5}[s],.3,.8 if forte else .45),t0+t)
            if s%2==0: soma(MUS,tique(98 if s%4 else 93,.5,.3+.4*(s%4>0)),t0+t)
    elif k=='samoa':   # tambores do mar, sem canto nem referencia religiosa
        bt=.75; R=[33,33,36,31]
        for i in range(int(d/bt*2)):
            t=i*bt/2; s=i%8; g=R[i//8%4]
            if na(t): continue
            fim=t>30.6
            if s in(0,3,6) and not fim: soma(MUS,tambor(.55 if s else .9),t0+t)
            if s in(0,5): soma(MUS,baixo(g,bt*1.6,.9,380),t0+t)
            if s==0: soma(MUS,cordas([g+12,g+19,g+24,g+27 if not fim else g+28],bt*4+2.4,.8),t0+t-.3,.8)
            if not fim: soma(MUS,tique(69 if s%2 else 74,.45,.3 if s%2 else .7),t0+t)
        soma(FX,ruido(d,120,900,.13),t0,.035)
    else:
        bt=.6; R=[34,38,41,36]; ar=[0,7,12,15,19,15,12,7]
        for i in range(int(d/bt*4)):
            t=i*bt/4; s=i%16; g=R[i//16%4]; f=.45+.55*min(1,t/20)
            if na(t): continue
            soma(MUS,metal(g+24+ar[i%8],.22,.42*f,1500+2200*f),t0+t)
            if s in(0,8): soma(MUS,bumbo(.9*f),t0+t)
            if s in(0,6,12): soma(MUS,baixo(g,bt*1.3,.9),t0+t)
            if s==0: soma(MUS,cordas([g+12,g+19,g+24,g+31],bt*4+2.6,1.),t0+t-.3,.7)
    for h,f in HIT[k]: soma(FX,boom(min(1.3,f)*(.8 if f<.6 else 1)),t0+h-.01,0. if k=='calendarios' else 1.)   # os da briga saem com ganho 0: mantem o sorteio e a trilha igual
    if k=='calendarios':   # folhas de papel no lugar dos golpes da briga antiga
        [soma(FX,papel(v),t0+h) for h,v in [(.02,1.)]+[(11.71+j*.24,.7) for j in range(7)]+[(15.98+j*.13,.55) for j in range(12)]+[(20.73+j*.13,.55) for j in range(12)]+[(26.33,1.2),(30.95,.8)]]
    soma(FX,sobe(2.4),t0+q0-2.4); soma(FX,sobe(.8),t0+q1-.8,.0)
    for z in(.18,.36,.72): soma(FX,tique(45,1.6),t0+q0+z)   # so o relogio no escuro
# ---- corpo do longo: relogio grave, cordas e piano; cada capitulo com sua harmonia
cap=[(T1['calendarios'],V.CARDS[0][0])]+[(b,(V.CARDS[i+1][0] if i+1<len(V.CARDS) else V.TOTAL)) for i,(a,b,c) in enumerate(V.CARDS)]
PR=[[[38,57,62,65],[34,58,62,65]],[[41,57,60,64],[38,57,60,65],[34,58,62,65],[36,55,60,64]],[[33,57,60,64],[29,53,57,60],[31,55,58,62],[28,52,56,59]],[[38,57,62,65],[33,57,61,64],[34,58,62,65],[31,55,58,62]],[[36,55,58,63],[34,53,58,62],[32,56,60,63],[31,55,59,62]],[[34,58,62,65],[41,60,65,69],[36,55,60,64],[38,57,62,65]],[[34,58,62,65],[36,55,60,64],[33,57,60,64],[38,57,62,66]]]
MEL=[[74,72],[72,76,77,79],[76,72,69,71],[74,69,70,67],[75,74,72,71],[74,77,79,81],[74,76,72,78]]
for c,(a,b) in enumerate(cap):
    if c==4: a=T1['samoa']
    if c==5: a=T1['datas']
    d=b-a
    if d<4: continue
    k=max(2,round(d/6.4)); q=d/k
    for j in range(k):
        ch=PR[c][j%len(PR[c])]; ch=PR[6][3] if c==6 and j>=k-2 else ch; soma(MUS,cordas(ch,q+3.2,.7+.5*j/k),a+j*q-.4,.95)
        if j%2==0: soma(MUS,piano(MEL[c][j//2%len(MEL[c])],.8),a+j*q+.9); soma(MUS,piano(ch[2],.5),a+j*q+q*.55)
        if c in(3,5) or c==2 and j>=k//2: [soma(MUS,baixo(ch[0]+(0 if ch[0]>33 else 12),.42,.5,300),a+j*q+z*q/8) for z in range(8)]
    for z in range(int(d)):
        if c!=6 or z<d*.55: soma(MUS,tique(81 if z%2 else 76,.55,.35 if z%2 else .65),a+z)
for a,b,c in V.CARDS: soma(FX,tambor(.9),a+.05)
soma(FX,tambor(1.),V.TIT[0]); soma(MUS,cordas([26,38,50,57,62,66,69],8.5,1.1),V.TOTAL-9,.9)
tp=carrega(REPO+'/assets/som/pipo_tum_pim.wav'); tp=tp/np.abs(tp).max(); soma(FX,tp,V.SHOTS[-1][0]/30+.15,.16)
for f0,f1,key,o,i in V.SHOTS:   # ambientes ligados a imagem
    a,d=f0/30,(f1-f0)/30
    if key in('v148100','v248158','v71122','v24216','v138588','v275633','v248156','v78539','v13773','v191093','v348904','v42481','v13772','v141426','v199001','v42894'): soma(FX,ruido(d+.8,120,1500,.14),a-.3,.032)
    if key in('v284566','v192357','v144931','v232408','v28975'): soma(FX,ruido(d+.8,160,700),a-.3,.022)
    if key in('v31451','v326677','v32895','v134017'):
        for h in range(int(d*1.4)): tt=np.arange(int(1.4*SR))/SR; soma(FX,filt(rng.normal(0,1,(len(tt),2)),400+rng.random()*500)*np.exp(-tt*(4+3*rng.random()))[:,None]*np.minimum(1,tt/.003)[:,None],a+rng.random()*d,.12+.12*rng.random())
# reverberacao
t=np.arange(int(3.6*SR))/SR; ir=filt(rng.normal(0,1,(len(t),2)),3200)*np.exp(-t*1.9)[:,None]; ir/=np.sqrt((ir**2).sum(0))
ir=ir.astype(np.float32)
def rev(x,w):
    for k in(0,1): x[:,k]+=w*oaconvolve(x[:,k],ir[:,k])[:len(x)]
    return x
MUS=rev(MUS,.32); FX=rev(FX,.18)
g=np.ones(n,np.float32); TT=(np.arange(n)/SR).astype(np.float32)
def cala(a,b,alvo=.0,r=.5):
    global g; k=np.clip((TT-a)/r,0,1)*np.clip((b-TT)/(r*1.2),0,1); g=np.minimum(g,1-(1-alvo)*k)
cala(ult(24)-.1,L[25]['start']+1.5,.05); cala(ult(37)-.2,L[38]['start']+.4,.08); cala(ult(71)-.2,L[72]['start'],.12,1.)
gf=np.ones(n,np.float32)
for k,t0 in T0.items(): a,b=[int((t0+x)*SR) for x in MUDO[k]]; g[a:b]=0; gf[a:b]=.55
g=media(g,700); gf=media(gf,700); MUS*=g[:,None]; FX*=gf[:,None]
act=np.zeros(n,np.float32)
for l in L: act[int((l['start']-.08)*SR):int((l['start']+l['dur']+.1)*SR)]=1
act=media(media(act,int(.22*SR)),int(.22*SR)); m=lambda x:float(np.sqrt((x[np.abs(x).max(1)>.001].astype(float)**2).mean())); print('rms',m(MUS),m(FX))
nas=np.zeros(n,np.float32); [nas.__setitem__(slice(int(T0[k]*SR),int(T1[k]*SR)),1) for k in T0]; nas=media(nas,SR//4)
MUS*=.075/m(MUS); MUS*=((1-(.52+.22*nas)*act)*(1-.2*nas))[:,None]; MUS+=FX*(1-(.55+.17*nas)*act)[:,None]*.8; MUS=np.tanh(MUS*1.1)/1.1; MUS*=np.clip((V.TOTAL-TT)/1.6,0,1)[:,None]
w=wave.open(B+'/fundo.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
for i in range(0,n,SR*30): w.writeframes((np.clip(MUS[i:i+SR*30],-1,1)*32767).astype(np.int16).tobytes())
w.close(); print('OK',V.TOTAL,float(np.abs(MUS).max()))
