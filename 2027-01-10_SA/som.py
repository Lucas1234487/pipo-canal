# som do short do farejador de cafe: narrador + marcha (caixa, bumbo, pifano, metais) + fungadas e efeitos sintetizados
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,os.path.dirname(P0)+'/2027-01-09_SA'); from som_comum import CAB,CAU
B='/tmp/r10'; D=25.5; SEM=10; BAM2=1.95; ENV=([0,.95,1.15,1.86,1.93,1.96,2.5,4.0,4.1,7.8,D],[1.50,1.2,.88,.84,1.0,1.45,1.05,.95,1.10,1.0,1.]); GAN={'v1':1.5,'n2':1.40,'n3':1.22,'n4':1.12,'n8':1.2}
exec(CAB)
def funga(t,v=1.,d=.17): x=T(d); f_(est(filt(filt(R(d),700,'high'),2600)*np.sin(np.pi*np.minimum(1,x/d))**.6*(x/d)**.7*1.1*v),t)
def fungas(t,n_=2,v=1.,p=.21): [funga(t+k*p,v*(1+.15*k)) for k in range(n_)]
S4=.3415; PIF=[79,79,81,83, 84,83,81,79, 76,79,84,83, 81,79,77,74]
def marcha(t0,t1,v=1.,mel=1,met=0):
    i=0
    while t0+i*S4<t1:
        t=t0+i*S4; b,ac=((48,(60,64,67)),(43,(59,62,67)))[(i//4)%2]
        m_(dum((1.0 if i%2==0 else .55)*v),t); [m_(tek(g*v),t+d*S4) for d,g in((0,.8),(.5,.5),(.75,.42))]; (i%4==3 and [m_(tek(.42*v),t+S4*(.25+k/12)) for k in range(6)])
        if i%2==0: m_(baixo(b-12,S4*1.4,1.1*v),t)
        if mel: m_(pifano(PIF[i%16],S4*.95,.95*v),t); (i%4==1 and m_(pifano(PIF[i%16]+2,S4*.4,.7*v),t+S4*.5))
        if met and i%2==0: [m_(metal(k,.30,.26*v),t) for k in ac]
        i+=1
def fanfarra(t,v=1.): [[m_(metal(k,d,.62*v),t+a) for k in ks] for a,d,ks in((0,.12,(60,67,72)),(.13,.12,(60,67,72)),(.26,.62,(64,67,72,76)))]; m_(dum(1.6*v),t); m_(dum(1.3*v),t+.26)
def batida(t,v=1.): f_(porta(.95*v),t); f_(bate(1.0*v),t); m_(dum(1.1*v),t)
# 1. a porta
batida(0,1.5); f_(tapa_(.9)[:int(.4*SR)],0); [m_(metal(k,.7,1.)*np.exp(-T(.7)*3)[:,None],0) for k in(45,51,57)]; batida(.62,.8); fungas(1.30,3,.8,.19); f_(range_(.32,.55),1.60)
f_(vento(.2,1.2,400,6000,.8),1.80); f_(porta(1.5),BAM2); f_(bate(1.6),BAM2); m_(dum(2.),BAM2); [m_(metal(k,.5,1.2),BAM2) for k in(48,54,60,66)]; f_(tapa_(1.1)[:int(.5*SR)],BAM2); marcha(2.32,4.0,.50,1); f_(poc(1.1),2.80); fungas(3.86,1,.5)
# 2. quem mandou
f_(vento(.2,1.,300,4500,.7),3.96); m_(pedal((36,43,48),1.7,.85,420),4.06); relogio(4.3,5.6,.45,.22); f_(glide(180,760,.95,.06),4.83); m_(tambor(1.2,50,6),5.0); fanfarra(5.80,1.1); f_(sino(84,.8,1.2),5.98)
# 3. torrar e vender
f_(vento(.2,.9,300,4500,.6),6.22); f_(est(filt(R(1.9),3200,'high')*np.minimum(1,T(1.9)*4)*(.6+.4*np.sin(2*np.pi*9*T(1.9)))*.075),6.45); [f_(toc(70+int(rng.integers(0,14)),.42),6.9+k*.075) for k in range(19)]; choro(6.40,8.36,.55); f_(toc(74,.7),6.62)
f_(bate(1.6),8.46); m_(dum(2.),8.46); f_(tapa_(1.1)[:int(.25*SR)],8.46); [m_(metal(k,.26,.8),8.48) for k in(45,51)]; f_(vento(.2,.9,300,4500,.6),9.02); m_(orgao((48,55,60,64),2.0,.75,.05,.4),9.15); [m_(dum(1.),9.36+i*.11) for i in range(5)]; [f_(sino(k,.40,.7),9.92+i*.095) for i,k in enumerate((91,96,93,98,91,96,100,93,96,98,91,96,103))]; f_(poc(1.),10.12)
# 4. o exercito
f_(vento(.2,.9,300,4500,.6),11.10); marcha(11.24,13.66,.95,1,1); [m_(dum(1.3),t) for t in(12.30,12.62)]; f_(poc(1.),12.90); f_(vento(.24,1.,300,4000,.7),13.60); m_(pedal((38,45,50),1.1,.6,420),13.72); fungas(13.92,2,1.25,.26); fungas(14.52,2,1.1,.15)
# 5. multa
f_(vento(.2,.9,300,4500,.6),14.76); m_(pedal((36,42,48),1.1,.8,420),14.88); fungas(15.62,2,1.2,.16); f_(papel(1.),15.93); f_(bate(1.7),16.12); m_(dum(1.9),16.12); f_(tapa_(1.2)[:int(.3*SR)],16.12); [m_(metal(k,.40,1.),16.12) for k in(48,54,60)]; f_(vento(.2,.9,300,4500,.6),16.60); f_(sino(79,1.,1.5),16.80); marcha(16.95,18.78,.42,1); [f_(sino(k,.9,1.),17.96+i*.05) for i,k in enumerate((88,95,100))]; f_(toc(80,1.),17.96)
# 6. acabou
f_(vento(.2,.9,300,4500,.6),18.72); f_(glide(1500,260,.46,.07),18.82); [ (m_(metal(72,.5,1.*g)*np.exp(-T(.5)*7)[:,None],t),f_(sino(90,.6*g,.8),t)) for t,g in((19.29,1.),(19.55,.5),(19.68,.3))]; m_(dum(1.5),19.29); f_(vento(.2,.8,300,4500,.6),19.68); f_(papel(.9),19.80); f_(rasgo(.16,.9),20.14); f_(poc(1.),20.66); f_(vento(.34,.9,2600,300,.7),20.72); m_(dum(1.3),21.02); f_(papel(.8),21.02)
[m_(metal(k,d,.62)*np.minimum(1,(1.25+.25*np.sin(2*np.pi*5.5*T(d))))[:,None],t) for k,d,t in((58,.30,21.34),(57,.30,21.68),(56,.30,22.02),(55,.62,22.36))]; m_(baixo(43,.6,.9),22.36)
# 7. e o seu?
f_(vento(.2,.8,300,4500,.6),22.78); choro(22.96,24.60,.50); f_(glide(500,900,.3,.03),23.3); [batida(t,g) for t,g in((24.72,.95),(24.95,1.05),(25.18,1.2))]
exec(CAU)
