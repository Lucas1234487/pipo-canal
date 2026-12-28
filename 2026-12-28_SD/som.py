# som do short do laco: narrador + tres, conga, clave e baixo de salsa + laco girando, rolha, buzina, mar e tesoura
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,os.path.dirname(P0)+'/2027-01-09_SA'); from som_comum import CAB,CAU
B='/tmp/cuba2'; D=25.2; SEM=61; ENV=([0,.9,1.1,3.3,3.9,4.2,4.6,5.2,10.7,10.76,11.3,11.7,16.2,16.32,17.0,19.86,19.92,20.6,21.86,21.92,22.6,24.6,D],[1.40,1.10,.98,1.0,1.30,1.05,1.15,1.0,1.0,1.22,1.05,1.0,1.0,1.18,1.0,1.0,1.18,1.0,1.0,1.28,1.05,1.05,1.0])
GAN={'n0':1.55,'n1':1.55,'n2':1.30,'n3':1.45,'n4':1.05,'n5':1.12,'n6':1.10,'n7':1.22}
exec(CAB)
_ini=open(os.path.dirname(P0)+'/2026-12-28_SC/som.py',encoding='utf-8').read().split('exec(CAB)\n')[1].split('# 0. o botao')[0]; exec(_ini)      # boom, tres, conga, clave, ferro, coral
def respingo(t,v=1.): x=T(.16); f_(est(filt(filt(R(.16),900,'high'),5200)*np.exp(-x*26)*.30*v,rng.random()),t)
def multidao(a,b,v=1.):
    d=b-a; x=T(d); o=np.zeros((len(x),2))
    for k in range(5): f=rng.uniform(420,900); o+=est(filt(filt(R(d),f,'high'),f*2.4)*(1+.7*np.sin(2*np.pi*rng.uniform(2.2,6.5)*x+k))*.16*v,.15+.17*k)
    f_(o*(np.minimum(1,x*5)*np.minimum(1,(d-x)*4))[:,None],a)
def fom(t,d,v=1.): x=T(d); f_(est(filt(sum(np.sign(np.sin(2*np.pi*f*x))*a for f,a in((349,.5),(440,.45),(698,.12))),2400)*np.minimum(1,x*60)*np.minimum(1,(d-x)*40)*.17*v,.4),t)
def laco_(t,v=1.): f_(vento(.24,v,300,2600,.5),t)
# 1. a corrida
f_(tapa_(1.3)[:int(.3*SR)],0); m_(dum(1.9),0); [m_(metal(k,.7,.9)*np.exp(-T(.7)*3)[:,None],0) for k in(45,52,57)]; S1=.108
tres((LAM,LAM,SOL,FA),.12,3.86,S1,.56); conga(.12,3.86,S1,.52); baixo_((LAM,LAM,SOL,FA),.12,3.86,S1,.62); [laco_(t,.42) for t in np.arange(.05,3.3,.3927)]; [respingo(t,.40) for t in np.arange(.08,3.9,.2417)]
f_(vento(.46,1.3,250,4200,.8),3.40); f_(tapa_(1.3)[:int(.20*SR)],3.92); f_(bate(1.0),3.92); m_(dum(1.6),3.92); [m_(metal(k,.6,.55)*np.exp(-T(.6)*5)[:,None],3.93) for k in(45,51,54)]; f_(glide(900,1500,.12,.05),4.02); f_(range_(.3,.20),4.36); [respingo(4.0+i*.07,.8) for i in range(7)]
# 2. a festa
SA=.136; MT=((60,64,67),(65,69,72),(67,71,74),(65,69,72)); vira(4.60); m_(dum(1.7),4.62); tres(MT,4.62,10.12,SA,.78); conga(4.62,10.12,SA,.76); clave(4.62,10.12,SA,.70); baixo_(MT,4.62,10.12,SA,.82); multidao(4.60,7.6,.48); multidao(8.3,10.1,.28); panelas(5.0,7.5,.40,.272)
vira(7.56); [(f_(sino(86+k%2,.55,.22),t),f_(toc(80,1.0),t),f_(bate(.35),t)) for k,t in enumerate((7.60,7.80,8.00,8.20))]; f_(poc(1.),7.70)
vira(8.36); f_(poc(1.),8.48); [f_(vento(.16,.55,180,1100,.5),8.5+k*.2) for k in range(4)]; vira(9.30); f_(poc(1.),9.42); fom(9.44,.16,.7); fom(9.80,.32,.8)
vira(10.16); m_(pedal((57,64,69),.55,.7,900),10.18); [m_(tek(.2+.6*k/7),10.2+k*.066) for k in range(8)]; f_(poc(2.2),10.74); f_(bate(1.1),10.74); m_(dum(1.6),10.74); x=T(1.0); f_(est(filt(R(1.0),2600,'high')*np.exp(-x*3.2)*np.minimum(1,x*40)*.34,.6),10.76); multidao(11.0,11.75,.55); [f_(sino(k,.4,1.2),10.78+i*.05) for i,k in enumerate((84,88,91,96,100))]
# 3. o barco
f_(vento(2.9,.42,160,900,.5),11.50); f_(vento(1.3,.35,200,1200,.4),12.9); [m_(corda(k,.80,.4,1.7),11.72+i*.30) for i,k in enumerate((57,64,69,72,53,60,65,69))]; [f_(sino(96-i,.10,.5),11.66+i*.06) for i in range(9)]; coral((45,52,57,60),11.6,1.5,.42); coral((41,48,53,57),12.95,1.45,.42)
# 4. covarde
vira(14.30); m_(pedal((38,45,50),1.9,.8,400),14.32); [m_(tambor(.7,52,9),14.5+k*.44) for k in range(4)]; f_(glide(1400,2100,.14,.03),16.14); [m_(metal(k,.42,.85),16.30) for k in(45,49,52,57)]; m_(dum(1.8),16.32); f_(poc(1.),16.30)
# 5. a corda
vira(17.16,.5); m_(pedal((57,64,69),1.7,.6,900),17.18); [f_(sino(k,.24,1.0),17.24+i*.082) for i,k in enumerate((72,74,76,79,81,84,86,88,91,93))]; coral((57,60,64,69),18.04,1.0,.62); passaro=lambda t,v=1.: [f_(glide(2900+240*k,3700-200*k,.07,.030*v),t+k*.10) for k in range(3)]; passaro(18.30,1.); f_(poc(.9),18.12)
f_(vento(.85,1.0,3800,260,.3),19.02); f_(tapa_(1.4)[:int(.25*SR)],19.90); f_(bate(1.2),19.90); m_(dum(1.9),19.90); [m_(metal(k,.6,.7)*np.exp(-T(.6)*3)[:,None],19.91) for k in(45,51,54)]
# 6. solta
vira(20.72,.5); [m_(tek(.22+.7*(k/17)**1.4),20.80+k*.064) for k in range(17)]; m_(pedal((43,50,55),1.1,.7,700),20.76); f_(vento(.3,.8,300,3000,.7),20.76); f_(toc(92,1.2),21.84); f_(toc(98,1.1),21.90); ferro(21.91,1.1,1.0); m_(dum(1.8),21.92); [m_(metal(k,.8,.5)*np.exp(-T(.8)*2)[:,None],21.92) for k in(48,55,60,64,67)]
SB=.136; CM=((60,64,67),(67,71,74),(69,72,76),(65,69,72)); tres(CM,21.96,24.70,SB,.80); conga(21.96,24.70,SB,.78); clave(21.96,24.70,SB,.70); baixo_(CM,21.96,24.70,SB,.85); multidao(21.92,23.0,.60); f_(poc(1.2),22.62); f_(poc(.9),23.60); [m_(corda(k,1.0,.4,1.2),24.72) for k in(48,60,64,67,72)]; m_(dum(1.4),24.72); f_(sino(96,.5,.5),24.74)
exec(CAU)
