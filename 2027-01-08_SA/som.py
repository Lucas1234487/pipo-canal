# som do short do dentista sem dor: narrador + bandinha por codigo (tuba, trompete, caixa e bumbo) + efeitos sintetizados
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,os.path.dirname(P0)+'/2027-01-09_SA'); from som_comum import CAB,CAU
B='/tmp/r08'; D=24.9; SEM=8; BAM2=1.95; ENV=([0,1.28,1.45,1.86,1.93,1.96,2.5,4.2,4.3,7.8,D],[1.55,1.2,.85,.80,1.0,1.45,1.05,.95,1.12,1.0,1.]); GAN={'v1':1.55,'n2':1.42,'n3':1.22,'n4':1.36,'n6':1.22,'n8':1.2}
exec(CAB)
TR=[67,72,76,79, 77,76,74,72, 74,77,81,79, 76,74,72,67]
def banda(t0,t1,v=1.,s=.235,mel=1):
    i=0
    while t0+i*s<t1:
        t=t0+i*s; k=i%8; b,ac=((48,(64,67,72)),(43,(62,65,71)),(41,(60,65,69)),(48,(64,67,72)))[(i//4)%4]
        if i%2==0: m_(baixo(b-12 if k%4==0 else b-5,s*1.5,1.25*v),t); m_(dum(.95*v),t)
        else: [m_(metal(n_,.16,.20*v)*np.exp(-T(.16)*9)[:,None],t) for n_ in ac]; m_(tek(.95*v),t)
        if mel: m_(metal(TR[i%16],.20,.44*v),t); (i%4==3 and m_(metal(TR[i%16]+2,.10,.36*v),t+s/2))
        if i%4==2: m_(tek(.5*v),t+s/2); m_(tek(.5*v),t+s*.75)
        i+=1
def grito(t,d,v=1.): x=T(d); f=(720+120*np.minimum(1,x*7)+26*np.sin(2*np.pi*7*x))*(1-.22*(x/d)); p=np.cumsum(f)/SR; f_(est(filt(filt((p%1)-.5,620,'high'),3400)*np.minimum(1,x*40)*np.minimum(1,(d-x)*12)*.30*v),t)
# 1. palco
[m_(metal(k,.9,1.25)*np.exp(-T(.9)*2.6)[:,None],0) for k in(48,55,60,64,67)]; m_(dum(1.9),0); f_(bate(1.2),0); m_(tek(1.6),0); f_(tapa_(1.)[:int(.6*SR)],0); banda(.24,1.24,.55,.235,0); f_(range_(.5,.8),1.30); [m_(tek(.26+.05*k),1.34+k*.055) for k in range(11)]; f_(glide(240,980,.52,.07),1.40)
f_(vento(.2,1.2,400,6000,.8),1.80); f_(porta(1.),BAM2); m_(dum(2.),BAM2); [m_(metal(k,.42,1.3),BAM2) for k in(55,60,64,67,72)]; f_(poc(1.4),BAM2); grito(BAM2+.03,.42,.55); banda(2.20,4.2,.52); f_(est(filt(R(1.2),2200,'high')*np.sin(np.pi*T(1.2)/1.2)*.14),3.05); [f_(toc(80+int(rng.integers(0,8)),.35),3.1+k*.075) for k in range(14)]
# 2. o motivo
f_(vento(.2,1.,300,4500,.7),4.17); m_(dum(1.6),4.27); grito(4.29,.60,.60); f_(vento(.3,1.,300,4000,.7),4.58); m_(dum(1.6),4.84); m_(metal(41,.6,1.3),4.84); m_(metal(48,.5,1.2),5.10); banda(5.12,6.12,.72); f_(vento(.18,.9,300,4500,.6),6.06); [f_(sino(k,.7,1.1),6.19+i*.06) for i,k in enumerate((84,88,91,96))]; [m_(corda(k,.9,.8,.5),6.22+i*.117) for i,k in enumerate((60,64,67,72,67,64,72,76,72,67,72,76,79))]
# 3. bate o pe
f_(vento(.2,.9,300,4500,.6),7.73); m_(pedal((36,43,49),1.4,.8,420),7.83); f_(glide(200,900,.9,.05),7.95); [f_(toc(66+k*2,.45),8.02+k*.10) for k in range(9)]; grito(8.64,.54,.66); f_(vento(.26,1.2,200,3000,.7),9.26)
f_(bate(1.5),9.82); m_(dum(1.9),9.82); f_(porta(.8),9.82); f_(tapa_(1.)[:int(.3*SR)],9.82); [m_(tek(.8),9.90+k*.06) for k in range(5)]; banda(10.27,11.94,.74,.22); [m_(metal(k,.40,1.0),11.17) for k in(60,64,67,72,76)]; m_(dum(1.6),11.17)
# 4. colar e balde
f_(vento(.2,.9,300,4500,.6),11.86); [m_(corda(k,.95,.7,.5),12.0+i*.235) for i,k in enumerate((48,55,60,55,46,53,58,53,45,52,57,52,43,50,55,59))]; [f_(sino(k,.55,1.),12.50+i*.28) for i,k in enumerate((96,98,100,98,96))]; f_(toc(74,.8),13.45); f_(vento(.24,.8,300,3000,.5),14.70); f_(cacos(.8),15.58); f_(bate(1.1),15.58); m_(dum(1.3),15.58); [f_(toc(84+int(rng.integers(0,12)),.6),15.64+k*.05) for k in range(16)]
# 5. o nome
f_(vento(.2,.9,300,4500,.6),16.52); f_(papel(1.1),16.62); banda(16.72,18.8,.36,.235,0); f_(bate(1.5),18.99); m_(dum(1.6),18.99); f_(tapa_(1.)[:int(.16*SR)],18.99); [m_(metal(k,.18,.6),19.08+i*.16) for i,k in enumerate((57,56,55))]; f_(vento(.2,.9,300,4500,.6),20.2); f_(papel(.9),20.32); f_(toc(74,.7),20.8)
f_(rasgo(.20,.6),21.2); f_(rasgo(.18,.5),21.4); [(f_(bate(1.1),t),f_(toc(50,1.1),t)) for t in(21.62,22.04)]; f_(poc(1.1),22.42); [f_(sino(k,.6,.8),22.44+i*.05) for i,k in enumerate((84,88,91,96))]; f_(toc(76,.7),22.70); m_(dum(1.7),23.06); f_(bate(1.4),23.06); [m_(metal(k,.22,1.),23.06) for k in(60,64,67,72)]
# 6. proximo
f_(vento(.16,.9,300,4500,.6),23.18); banda(23.32,24.05,.55,.235,0); m_(dum(1.3),24.16); banda(24.32,24.82,.8); [m_(tek(.4+.08*k),24.55+k*.055) for k in range(6)]
exec(CAU)
