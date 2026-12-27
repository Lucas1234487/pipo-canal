# som do short da primeira greve: narrador + alaude, tambor de mao e flauta em escala oriental + efeitos sintetizados
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,os.path.dirname(P0)+'/2027-01-09_SA'); from som_comum import CAB,CAU
B='/tmp/r11'; D=50.55; SEM=11; ENV=([0,.95,1.15,2.15,2.22,2.26,2.9,3.1,5.3,18.4,18.7,19.7,20.0,44.4,44.56,45.3,45.8,49.5,49.58,50.2,D],[1.50,1.2,.90,.86,1.0,1.42,1.10,.98,1.0,1.0,.94,.94,1.0,1.0,1.18,1.08,.98,1.0,1.15,1.05,1.])
GAN={'v1':1.55,'n2':1.30,'n3':1.22,'n4':1.10,'n5':1.15,'n8':1.25,'n9':1.15,'n10':1.10,'n12':1.18,'n13':1.35}
exec(CAB)
E8=60/108/2; RIFF=[62,66,67,69, 70,69,67,66, 67,66,63,62, 63,66,63,62]; RIF2=[74,72,70,69, 70,69,67,66, 69,67,66,63, 66,63,62,62]
def oriente(t0,t1,v=1.,mel=1,fl=0,bx=1,rit=1):   # maqsum: DUM tek . tek DUM . tek .
    i=0
    while t0+i*E8<t1:
        t=t0+i*E8; k=i%8
        if rit:
            if k in(0,4): m_(dum((1.15 if k==0 else .85)*v),t)
            if k in(1,3,6): m_(tek((.9 if k!=3 else .7)*v),t)
            if k in(5,7): m_(tek(.34*v),t); m_(tek(.28*v),t+E8/2)
        if bx and k in(0,4): m_(baixo((38,38,43,38)[(i//4)%4],E8*2.6,.95*v),t)
        if mel: m_(corda((RIFF if (i//16)%2==0 else RIF2)[i%16],.95*v,.45,.9),t); (k in(3,7) and m_(corda((RIFF if (i//16)%2==0 else RIF2)[i%16],.5*v,.45,.6),t+E8/2))
        if fl and i%2==0: m_(pifano((RIFF if (i//16)%2==0 else RIF2)[i%16]+12,E8*1.9,.80*v),t)
        i+=1
def fanfarra(t,v=1.): [[m_(metal(k,d,.62*v),t+a) for k in ks] for a,d,ks in((0,.12,(62,66,69)),(.13,.12,(62,66,69)),(.26,.66,(62,69,74,78)))]; m_(dum(1.6*v),t); m_(dum(1.3*v),t+.26)
def funga(t,v=1.,d=.17): x=T(d); f_(est(filt(filt(R(d),700,'high'),2600)*np.sin(np.pi*np.minimum(1,x/d))**.6*(x/d)**.7*1.1*v),t)
def vira(t,v=.9): f_(vento(.2,v,300,4500,.6),t-.12)
def tampa(t,v=1.): [f_(sino(k,.62*v,1.3),t) for k in(81,88,93)]; f_(toc(86,.9*v),t)
def carimba(t,v=1.): f_(bate(1.5*v),t+.08); m_(dum(1.7*v),t+.08); f_(tapa_(1.0*v)[:int(.22*SR)],t+.08)
def chama(t,v=1.,d=.55): x=T(d); f_(est(filt(filt(R(d),180,'high'),1500)*(np.minimum(1,x*26)*np.exp(-x*5.5))*1.3*v),t)
def crepita(a,b,v=1.): [f_(est(filt(R(.02),1800,'high')*np.exp(-T(.02)*260)*rng.uniform(.10,.34)*v,rng.random()),t) for t in np.sort(rng.uniform(a,b,int((b-a)*26)))]
# 1. a bandeja
f_(porta(1.5),0); f_(tapa_(.9)[:int(.4*SR)],0); [m_(metal(k,.6,1.)*np.exp(-T(.6)*3.4)[:,None],0) for k in(50,54,57,62)]; tampa(.02,.7); oriente(.10,2.1,.62,1,0); carimba(.52,1.05); chama(.95,.55,.3); chama(1.5,.5,.3)
f_(vento(.22,1.1,400,6000,.8),2.04); tampa(2.24,1.25); m_(dum(1.8),2.24); [f_(sino(k,.45,.8),2.30+i*.05) for i,k in enumerate((86,90,93,98))]; oriente(2.52,5.24,.66,1,1); f_(vento(.9,.55,200,2200,.6),3.0); f_(poc(1.),4.46)
# 2. a tumba
vira(5.34); m_(pedal((38,45,50),3.0,.8,420),5.36); [f_(toc(83+int(rng.integers(0,5)),.62),t) for t in np.arange(5.46,6.36,.331)]; f_(poc(1.),6.40); f_(bate(1.4),7.05); m_(dum(1.9),7.05); [m_(metal(k,.8,.95)*np.exp(-T(.8)*2.6)[:,None],7.05) for k in(38,44,50,51)]; [m_(dum(.9),t) for t in(7.45,7.85)]; f_(poc(.9),7.52)
# 3. a mesa
vira(8.40); [m_(corda(k,.8,.4,1.2),8.5+i*.28) for i,k in enumerate((62,66,69))]; f_(poc(1.3),9.10); [f_(sino(k,.5,.9),9.16+i*.06) for i,k in enumerate((81,86,90))]; f_(vento(.3,1.1,300,4500,.3),9.94); f_(poc(1.),10.02); [m_(corda(k,.95,.35,1.3),10.10+i*.36) for i,k in enumerate((67,66,63,62))]; f_(ronco(.62,1.35),11.18)
# 4. largaram, passaram, sentaram
vira(11.94); [(f_(bate(g*.95),t),m_(dum(g*1.2),t),f_(toc(p,.7*g),t+.01)) for t,g,p in((12.20,1.15,60),(12.46,.8,72),(12.72,.7,78),(13.00,1.15,58))]; [f_(toc(p,.3),t) for t,p in((12.42,62),(12.66,74),(12.90,80),(13.22,60))]
vira(13.72); oriente(13.72,14.70,.66,1,1); [m_(tambor(.55,54,9),13.74+k*E8*2) for k in range(4)]; vira(14.74); [(f_(bate(.8),g+.2),m_(dum(1.15),g+.2)) for g in(14.80,14.96,15.12,15.28,15.44)]; m_(corda(50,1.1,.4,1.6),15.70)
# 5. voltem
vira(16.40); m_(pedal((38,44,50),1.9,.75,420),16.42); m_(tambor(1.1,50,6),16.60); [m_(metal(k,.32,.75),17.27) for k in(50,54,57)]; f_(poc(1.1),17.26); m_(dum(1.5),17.28); [m_(tek(.6),17.55+k*.14) for k in range(5)]
f_(vento(1.25,.62,250,1500,.45),18.50); grilo(18.66,19.75,.55); f_(poc(1.1),19.04); [f_(toc(70,.22),18.5+k*.628+.31) for k in range(2)]
# 6. contado
vira(19.86); oriente(19.98,22.62,.52,1,0); [f_(toc(66+int(i*.42),.52),20.55+(i+1)/55*1.95) for i in range(0,55,2)]; f_(sino(90,.9,1.1),22.52); m_(dum(1.2),22.52); f_(rasgo(.07,.8),22.72); f_(rasgo(.06,.6),22.82)
# 7. nao colou
f_(vento(.32,1.2,300,5000,.85),22.94); f_(tapa_(1.3)[:int(.30*SR)],23.26); f_(bate(1.6),23.26); m_(dum(1.9),23.26); [m_(metal(k,.42,.9)*np.exp(-T(.42)*5)[:,None],23.27) for k in(50,51,56)]; f_(glide(700,240,.32,.06),23.52)
vira(23.92); oriente(23.92,26.18,.58,1,1); [m_(tambor(.42,56,10),23.94+k*E8) for k in range(8)]; carimba(25.38,.8); vira(26.26); [(f_(bate(.6),g+.2),m_(dum(.85),g+.2)) for g in(26.36,26.52,26.68)]; carimba(26.98,.9); fanfarra(27.10,.62)
# 8. faltava
vira(27.76); [m_(corda(k,.85,.4,1.),27.86+i*.30) for i,k in enumerate((62,66))]; [f_(poc(.9),28.50+i*.07) for i in(0,1)]; f_(sino(86,.7,1.),28.92); f_(sino(93,.7,1.2),29.00); carimba(29.52,.95); [m_(metal(k,d,.42)*np.minimum(1,1.25+.25*np.sin(2*np.pi*5.5*T(d)))[:,None],t) for k,d,t in((57,.26,29.66),(56,.26,29.96),(55,.50,30.24))]
# 9. a policia
vira(30.78); m_(pedal((38,39,45),2.1,.95,420),30.80); f_(bate(1.5),31.05); m_(dum(1.9),31.05); [m_(tambor(1.05,46,7),t) for t in(31.05,31.38,31.70,32.02)]; f_(vento(.7,.9,250,5000,.9),32.12); oriente(32.86,35.3,.86,1,1); [f_(sino(k,.5,.8),32.90+i*.05) for i,k in enumerate((81,86,90))]; f_(poc(1.),34.40); f_(est(filt(np.sign(np.sin(2*np.pi*np.cumsum(410+30*np.sign(np.sin(2*np.pi*17*T(.42)))))/SR)*np.sin(np.pi*T(.42)/.42),1800)*.10),35.02)
# 10. a cerveja
vira(35.40); oriente(35.52,37.62,.50,1,0); f_(poc(1.),35.86); f_(poc(.9),36.02); f_(vento(.18,.8,500,6000,.8),36.52); [f_(sino(k,.7,1.1),36.92+i*.06) for i,k in enumerate((86,90,93,98))]; vira(37.72); f_(glide(1500,420,.20,.05),37.98); f_(toc(76,1.2),38.18); f_(toc(83,.8),38.20); m_(dum(1.2),38.18); f_(toc(76,.5),38.42)
f_(vento(.5,.6,250,2600,.6),38.52); [m_(corda(k,.95,.35,1.2),39.02+i*.16) for i,k in enumerate((63,62))]; [funga(39.44+k*.10,.8-.1*k,.12) for k in range(4)]
# 11. tochas
vira(39.98); grilo(40.02,40.62,.5); m_(pedal((38,45,51),2.9,1.0,420),40.0); [(chama(40.62+i*.16,1.1),m_(tambor(.95,48,7),40.66+i*.16)) for i in range(4)]; crepita(40.9,42.7,1.); [m_(tambor(1.05,46,7),t) for t in(41.55,41.95,42.35)]
# 12. o salario
vira(42.76); m_(pedal((45,52,57),1.9,.8,600),42.78); [m_(tek(.16+.42*(k/22)**1.5),43.10+k*.066) for k in range(22)]; f_(vento(1.2,.7,250,6000,.95),43.40); f_(bate(1.5),44.52); m_(dum(1.8),44.52); f_(tapa_(.9)[:int(.16*SR)],44.52); fanfarra(45.02,.80); [(f_(bate(.35),44.70+i*.05)) for i in range(5)]; [f_(sino(k,.36,.9),44.70+i*.07) for i,k in enumerate((86,90,93,98,86,93,102,90))]
# 13. o papiro
vira(45.58); m_(pedal((50,57,62),2.5,.9,900),45.60); [f_(sino(k,.55,1.6),t) for k,t in((74,45.7),(81,46.14),(78,46.42))]; [m_(corda(k,.75,.35,1.6),46.0+i*.42) for i,k in enumerate((62,63,66,69))]
# 14. e a sua empresa
vira(47.92); oriente(48.0,49.36,.55,1,0); [m_(tek(.3+.6*k/6),49.12+k*.066) for k in range(6)]; tampa(49.56,1.2); m_(dum(1.6),49.56); [f_(sino(k,.5,.8),49.62+i*.05) for i,k in enumerate((86,90,93,98))]; f_(risinho(49.86,.9),0) if 0 else None; f_(vento(.18,.8,400,5000,.7),50.22); tampa(50.40,.9)
exec(CAU)
