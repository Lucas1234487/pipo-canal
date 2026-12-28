# som do short de Cuba: narrador + tres cubano, clave, conga e pedal + explosoes e efeitos sintetizados
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,os.path.dirname(P0)+'/2027-01-09_SA'); from som_comum import CAB,CAU
B='/tmp/cuba'; D=60.55; SEM=59; ENV=([0,.95,1.06,1.12,1.5,1.72,1.9,2.9,3.2,3.9,5.2,5.27,5.7,6.6,8.2,46.70,46.76,48.4,48.55,49.4,56.4,57.4,59.6,D],[1.35,1.05,.95,1.35,1.05,1.50,1.15,.80,.72,.86,.95,1.40,1.40,1.05,1.0,1.0,.92,1.0,1.22,1.05,1.0,1.04,1.05,1.0])
GAN={'n0':1.45,'v1':1.55,'n2':1.45,'n3':1.50,'n5':1.15,'n6':1.25,'n7':1.15,'n10':1.10,'n11':1.20,'n12':1.15,'n13':1.22,'n14':1.05,'n15':1.20}
exec(CAB)
def boom(t,v=1.,d=2.4,k=1.): x=T(d); lo=filt(R(d),190)*5.2*np.exp(-x*2.0*k)+np.sin(2*np.pi*np.cumsum(62*np.exp(-x*1.4)+27)/SR)*np.exp(-x*1.8*k)*1.0; hi=filt(filt(R(d),420,'high'),3400)*np.exp(-x*6.5*k)*.75; f_(est((lo*.55+hi*.55)*np.minimum(1,x*700)*v,.5),t)
def vidro(t,v=1.,n=9): [f_(sino(int(rng.integers(92,106)),v*rng.uniform(.08,.24),.5),t+abs(rng.normal(0,.22))) for _ in range(n)]
def carimba(t,v=1.): f_(bate(1.5*v),t); m_(dum(1.6*v),t); f_(tapa_(1.0*v)[:int(.22*SR)],t)
def vira(t,v=.8): f_(vento(.2,v,300,4500,.6),t-.12)
def crepita(a,b,v=1.): [f_(est(filt(R(.02),1800,'high')*np.exp(-T(.02)*260)*rng.uniform(.10,.34)*v,rng.random()),t) for t in np.sort(rng.uniform(a,b,int((b-a)*24)))]
def ferro(t,v=1.,d=1.6): x=T(d); f_(est(sum(a*np.sin(2*np.pi*f*x+k)*np.exp(-x*q) for k,(f,a,q) in enumerate(((182,1,3.2),(311,.9,3.8),(476,.8,4.6),(743,.7,5.4),(1187,.55,6.8),(1933,.4,9))))*.17*v+filt(R(d),2600)*np.exp(-x*40)*.8*v,.6),t)
def panelas(a,b,v=1.,s=.209): [f_(sino(int(84+rng.integers(0,7)),v*rng.uniform(.20,.42),.16),t+rng.uniform(-.02,.02)) for t in np.arange(a,b,s)]; [f_(toc(int(78+rng.integers(0,8)),v*.5),t+.004) for t in np.arange(a,b,s)]
LAM,SOL,FA,MI=(57,60,64),(55,59,62),(53,57,60),(52,56,59); DO,FAM,SOM,LAMn=(60,64,67),(65,69,72),(67,71,74),(57,64,69)
def tres(AC,t0,t1,s=.15,v=1.,ac=8):
    i=0; P=(0,2,1,2,0,2,1,2)
    while t0+i*s<t1: a=AC[(i//ac)%len(AC)]; k=i%8; n_=a[P[k]]+(12 if k in(3,6) else 0); m_(corda(n_,.92*v*(1. if k in(0,3,6) else .66),.45,.8),t0+i*s); i+=1
def clave(t0,t1,s=.15,v=.7): [m_(est(np.sin(2*np.pi*2350*T(.09))*np.exp(-T(.09)*52)*.30*v,.6),t0+(j*16+k)*s) for j in range(int((t1-t0)/(16*s))+1) for k in(0,3,6,10,12) if t0+(j*16+k)*s<t1]
def conga(t0,t1,s=.15,v=.8):
    i=0
    while t0+i*s<t1:
        k=i%8; t=t0+i*s
        if k in(0,): m_(tambor(.55*v,96,12),t)
        if k in(3,): m_(tek(.8*v),t)
        if k in(6,7): m_(tambor(.75*v,74 if k==6 else 70,9),t)
        if k in(1,2,4,5): m_(tek(.26*v),t)
        i+=1
def baixo_(AC,t0,t1,s=.15,v=.9):
    i=0
    while t0+i*s<t1:
        k=i%8; a=AC[(i//8)%len(AC)][0]-12
        if k in(0,3,6): m_(baixo(a if k!=3 else a+7,s*2.6,v),t0+i*s)
        i+=1
def coral(ms,t,d,v=1.): m_(orgao(ms,d,v,min(1.2,d*.4),min(.8,d*.3)),t)
# 0. o botao
m_(pedal((33,40,45),1.3,1.25,320),0); f_(porta(1.1),0); [m_(metal(k,.9,.75)*np.exp(-T(.9)*2.4)[:,None],0) for k in(33,45,46)]; [m_(tambor(.75,44,8),t) for t in(.02,.20,.62,.80)]; f_(vento(.18,.9,300,5000,.5),.95); f_(toc(48,1.6),1.10); f_(bate(1.7),1.12); m_(dum(2.0),1.12); f_(toc(90,.9),1.14); f_(vento(.55,1.0,200,6000,.95),1.20)
# 1. a janela
boom(1.72,1.55,1.8,1.9); vidro(1.80,1.1,12); m_(pedal((33,34),1.6,.38,240),1.9); grilo(3.0,5.0,.45); [f_(sino(98,.10*math.exp(-i*.3) if 0 else .07,.3),2.5+i*.21) for i in range(5)]; m_(corda(45,.7,.4,1.6),3.62)
boom(5.26,1.6,1.0,1.5); vidro(5.28,1.2,10)
# 2. o dedo e os cacas
f_(vento(.26,1.2,300,3600,.3),5.36); boom(5.62,1.75,2.2,1.7); [m_(metal(k,1.0,.9)*np.exp(-T(1.0)*2.6)[:,None],5.62) for k in(33,39,45)]; f_(vento(1.25,.72,260,5200,.62),5.84); f_(vento(1.0,.5,300,6000,.5),6.22); crepita(6.2,8.0,.7); [f_(poc(.7),t) for t in(6.05,6.50,7.05)]; m_(pedal((33,40),2.0,.7,300),6.0)
# 3. o escuro
vira(8.08); m_(pedal((45,52,57),3.4,.75,520),8.10); [f_(toc(int(74-14*i/16),.34),8.75+1.95*i/16) for i in range(17)]; f_(glide(330,92,2.0,.040),8.75); m_(dum(1.3),10.83); [m_(corda(k,.7,.4,1.5),8.3+i*.62) for i,k in enumerate((64,60,57,52))]
# 4. a cadeira
vira(11.56); f_(poc(1.),11.72); [m_(tambor(.70,58,10),t) for t in(11.80,12.40,13.0)]; [m_(tek(.42),11.80+k*.15) for k in range(1,11)]; f_(vento(.3,1.0,300,4500,.3),13.26); f_(tapa_(1.2)[:int(.3*SR)],13.52); f_(bate(1.4),13.52); m_(dum(1.6),13.52); f_(vento(.55,.7,400,3000,.2),13.56); f_(glide(900,300,.35,.05),14.62); f_(bate(1.6),14.98); m_(dum(2.0),14.98); [m_(metal(k,.7,.8)*np.exp(-T(.7)*3)[:,None],14.99) for k in(45,51,52)]; [f_(toc(80+k%3,.42),15.12+k*.05) for k in range(12)]
# 5. a cedula
vira(15.90); tres((LAM,SOL,FA,MI),16.0,19.0,.16,.50); [carimba(t,g) for t,g in((17.32,.62),(17.58,.62),(17.84,.72))]; carimba(19.08,1.25); [m_(metal(k,.9,.95)*np.exp(-T(.9)*2.6)[:,None],19.09) for k in(38,44,45,51)]
# 6. a rua e a grade
vira(19.92); panelas(20.0,21.7,.85); conga(20.0,21.7,.15,.62); f_(poc(1.2),20.30); f_(vento(.28,1.0,500,3000,.5),21.62); ferro(21.90,1.7,2.0); f_(bate(1.6),21.90); m_(dum(1.9),21.90)
vira(22.28,.5); m_(pedal((38,45,50),2.6,.75,420),22.30); [f_(toc(70+int(i*.4),.36),22.42+1.66*(i/34)) for i in range(35)]; f_(sino(81,.8,1.4),24.10); m_(dum(1.1),24.10); f_(poc(.8),22.60)
# 7. as malas
vira(24.98); tres((LAM,FA),25.04,27.8,.172,.95); m_(baixo(45,1.2,.8),25.04); m_(baixo(41,1.2,.8),26.42); [f_(toc(52,.22),25.1+k*.349) for k in range(8)]; f_(vento(2.0,.42,200,1800,.4),25.0); f_(poc(.8),25.60)
# 8. o navio, a cancela e a luz
vira(27.92); [m_(metal(k,.9,.62),28.02) for k in(38,45)]; f_(vento(1.7,.35,200,900,.5),27.95); [m_(tek(.4),28.9+k*.14) for k in range(4)]; f_(vento(.2,.9,300,4000,.5),29.50); ferro(29.70,1.15,1.1); f_(bate(1.3),29.70); m_(dum(1.6),29.70); f_(poc(.7),29.78); [m_(metal(k,.5,.6),30.02) for k in(38,45)]
vira(30.74); m_(pedal((50,57,62),1.0,.5,900),30.76); [f_(toc(int(82-.5*i),.30),o) for i,o in enumerate(np.linspace(31.45,33.15,24))]; f_(glide(240,60,1.7,.05),31.45); [f_(toc(88 if k%2 else 84,.34),32.3+1.62*(k/22)**.85) for k in range(23)]; m_(dum(1.4),33.95); f_(poc(.8),33.02)
# 9. os megafones
vira(34.08); f_(glide(1500,2300,.16,.030),34.10); [m_(metal(k,.20,.62),t) for t in(34.20,34.44,34.70,34.94) for k in(50,54,57)]; f_(poc(1.2),35.30); m_(dum(1.4),35.36); [m_(metal(k,.20,.62),t) for t in(36.52,36.76,37.0) for k in(49,52,55)]; f_(glide(1300,1900,.14,.026),36.44); f_(poc(1.2),37.18); m_(dum(1.6),37.24); m_(pedal((33,39),3.8,.6,300),34.1)
# 10. miami e o papel
vira(38.04); SA=.136; MT=((60,64,67),(65,69,72),(67,71,74),(65,69,72)); tres(MT,38.10,40.36,SA,1.05); conga(38.10,40.36,SA,1.0); clave(38.10,40.36,SA,.9); baixo_(MT,38.10,40.36,SA,.95); panelas(38.2,40.3,.62,.272)
vira(40.44); [m_(tambor(.55,60,11),40.60+k*.52) for k in range(7)]; [m_(tek(.30),40.60+k*.13) for k in range(26)]; m_(pedal((43,50,55),3.4,.5,600),40.5); f_(poc(1.),41.0); f_(range_(.45,.22),42.52); carimba(44.18,1.0)
# 11. a bomba e as velas
vira(45.08); f_(poc(1.),45.16); f_(poc(.9),45.50); f_(est(filt(R(1.6),3200,'high')*.10*np.minimum(1,T(1.6)*8),.6),45.10); [f_(toc(92,.34),45.2+k*.205) for k in range(7)]
ESC_=(57,60,64,69,72,76,81,84,88,93); [f_(sino(ESC_[i%10]+12*(i//10),.26+.02*i,1.3),47.04+1.40*(i/15)**.72) for i in range(16)]; coral((45,52,57,60),47.0,2.0,.62); coral((57,64,69,72),47.6,1.5,.62); f_(vento(1.4,.55,200,3800,.92),47.1)
m_(tambor(1.7,48,4),48.52); m_(dum(1.8),48.52); coral((48,55,60,64,67,72),48.46,1.6,1.25); [m_(metal(k,1.0,.40)*np.exp(-T(1.0)*1.6)[:,None],48.52) for k in(48,55,60,64,67)]; [f_(sino(k,.55,1.8),48.54+i*.04) for i,k in enumerate((84,88,91,96))]
# 12. falar, escolher, ficar ou ir
SB=.143; CM=((60,64,67),(67,71,74),(69,72,76),(65,69,72)); vira(49.16,.5); [m_(tek(.3+.5*k/5),49.30+k*.10) for k in range(6)]; ferro(49.86,1.25,1.2); f_(bate(1.2),49.86); m_(dum(1.7),49.86); f_(vento(.5,.8,400,5000,.2),49.88); [f_(vento(.09,.4,500,3000,.5),49.95+k*.115) for k in range(3)]
tres(CM,49.90,53.66,SB,.74); conga(49.90,53.66,SB,.66); clave(49.90,53.66,SB,.55); baixo_(CM,49.90,53.66,SB,.70); vira(50.28,.5); f_(poc(.9),50.40); f_(toc(66,.8),51.10); f_(toc(74,.9),51.20); f_(sino(91,.6,1.),51.26); vira(51.64,.5); f_(poc(.9),51.78); f_(bate(.5),52.0); coral((60,64,67),50.0,3.6,.40)
# 13. o sol
m_(corda(60,.9,.4,2.2),53.80); [m_(corda(k,.72,.4,1.8),54.3+i*.52) for i,k in enumerate((64,67,72,76))]; coral((48,55,60,64),54.6,2.9,.62); f_(vento(2.2,.32,300,2600,.8),54.6)
def passaro(t,v=1.): [f_(glide(2900+240*k,3700-200*k,.07,.030*v),t+k*.10) for k in range(3)]
passaro(55.6,.9); passaro(56.5,1.); passaro(57.0,.7); [f_(sino(k,.34,1.6),56.65+i*.05) for i,k in enumerate((84,88,91))]
# 14. de que lado
vira(57.36,.5); PZ=(60,67,64,67,62,67,65,67,60,67,64,67,62,67,65,67); [m_(corda(k,.52,.8,.32),57.50+i*.15) for i,k in enumerate(PZ)]; [m_(dum(.6),57.50+k*.60) for k in range(4)]; f_(poc(1.2),58.28); f_(poc(1.3),58.94); f_(poc(.8),59.60); f_(vento(.22,.8,500,3600,.5),59.80); [m_(corda(k,.9,.4,1.2),59.96) for k in(48,60,64,67,72)]; f_(sino(96,.5,.6),60.0)
exec(CAU)
