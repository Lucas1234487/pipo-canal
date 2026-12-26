# som do short do caroco de melancia: narrador + choro por codigo + efeitos sintetizados
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,P0); from som_comum import CAB,CAU
B='/tmp/r09'; D=25.6; SEM=9; BAM2=2.30; ENV=([0,1.30,2.24,2.26,2.55,3.0,3.8,3.92,6.9,D],[1.55,1.05,.95,1.5,1.2,.95,.90,1.1,1.0,1.]); GAN={'v1':1.62,'n2':1.26,'n3':1.12,'n7':1.22}
exec(CAB)
# 1. quintal
f_(tapa_(1.7)[:int(.8*SR)],0); f_(bate(1.3),0); m_(dum(1.8),0); [m_(metal(k,1.,1.2)*np.exp(-T(1.)*2.6)[:,None],0) for k in(48,55,60,63)]; choro(.02,1.30,.58,0); f_(poc(.8),1.36)
f_(ronco(.85,1.5),1.40); [m_(tek(.35+.05*k),1.46+k*.09) for k in range(9)]; f_(glide(180,900,.80,.10),1.46)
f_(poc(2.0),BAM2); f_(tapa_(1.2)[:int(.6*SR)],BAM2); m_(dum(1.8),BAM2); f_(papel(1.2),BAM2+.02); f_(cacos(.35),BAM2+.03); [m_(metal(k,.6,1.2),BAM2) for k in(60,64,67)]; [f_(sino(k,.7,1.1),BAM2+.05+i*.05) for i,k in enumerate((84,88,91,96))]; [f_(papel(.4),2.6+k*.2) for k in range(3)]; [f_(glide(2300,2900,.07,.07),2.95+k*.13) for k in range(5)]; choro(2.56,3.80,.55,0)
# 2. raio-x
f_(vento(.2,1.,300,4500,.7),3.78); f_(est(((np.cumsum(120+0*T(.30))/SR)%1-.5)*.24*np.exp(-T(.30)*6)),T_0:=3.90); f_(toc(90,.9),3.90); m_(dum(1.5),3.90); m_(pedal((36,43,48),3.0,.95,460),3.9); [f_(est(np.sin(2*np.pi*1320*T(.09))*np.hanning(len(T(.09)))*.10),4.10+k*.62) for k in range(5)]
f_(glide(260,980,.16,.13),4.80); f_(poc(1.5),4.86); [f_(sino(k,.9,1.2),4.90+i*.06) for i,k in enumerate((79,83,86))]; [m_(metal(k,.5,1.3),5.62) for k in(51,54,57)]; m_(dum(1.3),5.62)
# 3. tosse
f_(vento(.2,.9,300,4500,.6),6.88); [ (f_(est(filt(R(.13),1700)*np.exp(-T(.13)*26)*1.5),t),f_(est(filt(R(.10),900)*np.exp(-T(.10)*30)*1.5),t+.13)) for t in(7.06,7.44,7.84,8.22)]; [m_(corda(k,.85,.6,.5),7.04+i*.20) for i,k in enumerate((50,57,53,57,49,57,53,57,50,57,53,57,48,55,51,55))]; f_(vento(.2,.9,300,4500,.6),8.44); f_(poc(.9),8.6); [m_(metal(k,.42,1.2),9.50) for k in(50,53,56)]
# 4. broto e latas
f_(vento(.2,1.,300,4500,.6),10.38); [m_(metal(k,.42,1.2),10.52) for k in(60,64,67,72)]; m_(dum(1.3),10.52); choro(10.56,15.2,.72,1); f_(toc(74,.8),11.0); f_(glide(420,1500,.42,.10),11.78); f_(poc(1.1),12.2); [f_(sino(k,1.,1.3),12.44+i*.07) for i,k in enumerate((84,88,91,96))]
for k in range(17): f_(toc(58+int(rng.integers(0,16)),1.),14.10+k*.055); f_(sino(74+int(rng.integers(0,10)),.30,.4),14.10+k*.055); (k%4==0 and f_(bate(.45),14.12+k*.055))
# 5. barriga
f_(vento(.25,1.,200,2500,.6),15.32); m_(pedal((34,41,46),3.8,1.,380),15.4); [f_(poc(.45+.3*rng.random()),15.5+k*.23) for k in range(15)]; f_(ronco(.7,.9),16.0); f_(est(filt(R(1.2),5200,'high')*np.exp(-T(1.2)*2.6)*.30),17.42); f_(toc(70,.8),17.44); f_(toc(44,1.4),18.06); f_(glide(500,90,.5,.09),18.08); [f_(toc(84,.4),18.40+k*.1) for k in range(5)]
# 6. saida
f_(vento(.2,.9,300,4500,.6),19.04); f_(glide(300,1900,1.7,.045),19.2); choro(19.16,20.95,.5,1); [f_(poc(.7),19.3+k*.24) for k in range(7)]; f_(porta(1.5),21.02); f_(bate(1.),21.02); [f_(toc(72,.5),21.2+k*.12) for k in range(3)]
x_=T(1.25); f_(est(filt(filt(R(1.25),260,'high'),1500)*np.minimum(1,x_*9)*np.exp(-np.maximum(0,x_-.35)*2.6)*.72),21.72); f_(glide(700,140,1.0,.03),21.8); f_(poc(1.2),22.72)
# 7. vai explicar pra ela
f_(vento(.2,.8,300,4500,.6),22.88); choro(23.0,24.55,.62,0); [m_(metal(k,.36,1.1),24.62+i*.22) for i,k in enumerate((58,57,55))]; f_(est(filt(R(.4),2600)*np.linspace(0,1,int(.4*SR))**2*.16),25.18)
exec(CAU)
