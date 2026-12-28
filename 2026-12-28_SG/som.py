# som do short do comentario: narrador (com o palavrao coberto por um apito) + pizzicato de teatrinho + efeitos de papel, corda, carimbo, velas e grade
import os,sys,shutil; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,os.path.dirname(P0)+'/2027-01-09_SA'); from som_comum import CAB,CAU
B='/tmp/cuba4'; D=47.4; SEM=73; ENV=([0,.9,1.1,1.26,1.34,1.9,6.9,7.0,7.5,17.4,17.52,18.0,22.0,22.12,22.6,33.6,34.0,37.9,38.0,38.6,41.2,42.0,43.0,46.4,D],[1.34,1.06,1.0,1.0,1.10,1.0,1.0,1.16,1.0,1.0,1.14,1.0,1.0,1.12,1.0,1.0,1.06,1.06,1.20,1.06,1.0,1.12,1.0,1.04,1.0])
GAN={'n0':1.50,'n1':1.35,'n2':1.35,'n3':1.35,'n4':1.35,'n5':1.30,'n6':1.25,'n7':1.12,'n8':1.18,'n9':1.35}
exec(CAB)
_ini=open(os.path.dirname(P0)+'/2026-12-28_SC/som.py',encoding='utf-8').read().split('exec(CAB)\n')[1].split('# 0. o botao')[0]; exec(_ini)      # boom, carimba, vira, ferro, coral, acordes
# o apito por cima da palavra
W5=TM['n0']['palavras'][5]; q0=f'{B}/l_n0_inteira.npy'; shutil.copy(f'{B}/l_n0.npy',q0) if not os.path.exists(q0) else None
y=np.load(q0).copy(); a,b=int((W5[1]-TM['n0']['ini']-.015)*SR),int((W5[1]-TM['n0']['ini']+W5[2]+.04)*SR); f=int(.012*SR); y[a-f:a]*=np.linspace(1,0,f); y[a:b]=0; y[b:b+f]*=np.linspace(0,1,f); np.save(f'{B}/l_n0.npy',y)
x=T(W5[2]+.02); f_(est((np.sin(2*np.pi*1000*x)+.15*np.sin(2*np.pi*2000*x))*np.minimum(1,x*200)*np.minimum(1,(x[-1]-x)*200)*.26),W5[1]-.005)
def teatro(AC,t0,t1,s=.118,v=1.,mel=None,baixo_v=.8):   # um-pa de caixinha: baixo, acorde seco, melodia curta
    i=0
    while t0+i*s<t1:
        k=i%8; a=AC[(i//8)%len(AC)]; t=t0+i*s
        if k in(0,4): m_(baixo(a[0]-12+(7 if k==4 else 0),s*2.4,baixo_v*v),t)
        if k in(2,6): [m_(corda(m,.40*v,.22,1.3),t+j*.004) for j,m in enumerate(a)]; m_(tek(.30*v),t)
        if mel is not None:
            m=mel[i%len(mel)]
            if m: m_(corda(m,.62*v,.30,1.7),t); f_(sino(m+12,.07*v,.3),t)
        i+=1
def corda_puxa(t,v=1.): f_(vento(.16,.5*v,300,1500,.6),t-.16); [f_(toc(70-k*3,.5*v),t-.12+k*.035) for k in range(4)]
def pano(t,v=1.): f_(vento(.46,1.1*v,260,3000,.7),t); m_(metal(60,.5,.18*v),t+.02)
def papel_(t,v=1.): x=T(.13); f_(est(filt(filt(R(.13),1200,'high'),7000)*np.exp(-x*30)*.42*v,rng.random()),t); f_(toc(74,.5*v),t)
def foto_(t): papel_(t,1.1); f_(tek(1.0),t+.02); f_(sino(98,.10,.2),t+.03)
def risca_fosforo(t): x=T(.34); f_(est(filt(R(.34),2200,'high')*(np.exp(-x*9)*.5+np.exp(-((x-.07)/.03)**2)*.9)*.55,.5),t); f_(vento(.5,.35,200,900,.5),t+.06)
def asas(t,n=6): [f_(vento(.10,.55,220,1200,.5),t+k*.12) for k in range(n)]
ME=(72,0,76,0,79,0,76,72, 74,0,77,0,81,0,77,0, 79,0,83,0,86,0,83,79, 84,0,79,0,76,0,72,0); MS=(69,0,0,68,0,0,69,0, 72,0,0,71,0,0,69,0, 68,0,0,71,0,0,76,0, 69,0,0,64,0,0,0,0); DOF=((60,64,67),(62,65,69),(55,59,62),(60,64,67)); LMI=((57,60,64),(57,60,64),(56,59,64),(57,60,64))
# 0. o comentario
f_(tapa_(1.1)[:int(.12*SR)],0); m_(dum(1.3),0); [m_(metal(k,.35,.45)*np.exp(-T(.35)*11)[:,None],0) for k in(57,64,69)]; papel_(.02,1.2); f_(vento(.26,.45,300,2600,.7),1.00); f_(poc(1.6),1.30); f_(tapa_(1.2)[:int(.18*SR)],1.30); f_(glide(900,300,.40,.05),1.42); m_(dum(1.0),1.93)
teatro(LMI,.12,1.24,.150,.40,MS,.45); teatro(LMI,1.32,6.0,.150,.62,MS,.60); f_(poc(.9),3.12); f_(glide(500,900,.12,.06),3.16); f_(range_(.34,.30),4.44)
# 1. a corda e a cortina
[m_(tek(.18+.62*(k/14)**1.3),6.12+k*.058) for k in range(15)]; corda_puxa(6.98,1.4); pano(6.98,1.1); m_(dum(1.6),7.02); [m_(metal(k,.8,.5)*np.exp(-T(.8)*2.4)[:,None],7.02) for k in(60,64,67,72)]
# 2. o mar, os drones, 145 km
teatro(DOF,7.10,13.20,.118,.82,ME); f_(vento(5.8,.20,160,700,.5),7.3); papel_(8.04,1.1); carimba(8.94,.62); [(papel_(t,.9),f_(poc(.7),t+.02)) for t in(9.37,9.55,9.73)]; x=T(3.2); f_(est(((np.cumsum(np.full(len(x),118.))/SR)%1-.5+((np.cumsum(np.full(len(x),124.))/SR)%1-.5))*.035*np.minimum(1,x*4)*np.minimum(1,(x[-1]-x)*3),.6),9.6)
[f_(vento(.34,.8,260,2600,.6),t) for t in(10.14,10.30)]; [f_(toc(80+k,.8),10.94+k*.105) for k in range(9)]; f_(poc(1.2),11.90); f_(sino(88,.3,.5),11.90); f_(poc(.8),12.52)
# 3. as fotos
corda_puxa(13.34); vira(13.34,.6); teatro(LMI,13.50,18.0,.150,.74,MS,.70); [foto_(t) for t in(13.76,14.40,15.04)]; f_(tapa_(.9)[:int(.12*SR)],15.26); f_(sino(100,.22,.35),15.27); [f_(sino(int(84+k%5*2),.09,.5),16.05+k*.17) for k in range(8)]; carimba(17.50,1.25)
f_(vento(.2,.5,300,2000,.5),18.10); [f_(toc(66,.9),18.24+k*.228) for k in range(5)]; papel_(18.54,1.); teatro(((57,60,64),(52,56,59)),18.12,19.10,.123,.70,None,.9)
# 4. a viagem e o processo
corda_puxa(19.24); vira(19.24,.8); papel_(19.36,1.2); papel_(19.44,1.); f_(poc(.8),19.76); teatro(((55,59,62),(60,64,67),(57,60,64),(55,59,62)),19.40,21.90,.118,.74,(74,0,79,0,83,0,79,0, 76,0,79,0,84,0,79,0)); f_(vento(1.7,1.0,180,1500,.4),20.45); x=T(1.6); f_(est(filt(R(1.6),500)*np.sin(np.pi*x/1.6)*1.3,.6),20.55); f_(poc(.7),21.34)
[(f_(bate(1.35*v),t),m_(dum(1.4*v),t),f_(toc(62,1.1*v),t)) for t,v in((22.11,1.),(22.46,.85))]; papel_(22.70,1.2); m_(pedal((45,52,57),2.0,.6,600),22.2); teatro(LMI,22.80,24.90,.150,.56,None,.8); f_(poc(1.1),24.24); f_(glide(420,640,.12,.05),24.30)
# 5. o medidor de opiniao
corda_puxa(24.80); pano(24.80,.8); pano(25.04,.7); teatro(DOF,25.20,28.60,.118,.74,ME); [f_(toc(76 if k%2 else 72,.42),25.36+k*.212) for k in range(7)]; f_(glide(240,900,.16,.12),26.78); f_(glide(900,520,.18,.06),26.95); carimba(26.90,.72); [(f_(poc(.8+.08*k),t),f_(sino(79+k*2,.12,.3),t)) for k,t in enumerate((27.66,27.76,27.86,27.96,28.06,28.16))]
# 6. a rua apaga
corda_puxa(28.86); pano(28.86,.8); teatro(((57,60,64),(53,57,60),(55,59,62),(52,56,59)),29.0,31.55,.150,.66,(69,0,0,72,0,0,76,0, 77,0,0,76,0,0,72,0)); carimba(30.68,.72); f_(glide(560,70,.95,.13),31.62); [f_(tek(.9),31.61+k*.045) for k in range(24)]; [f_(toc(int(84-k),.35),31.61+k*.045) for k in range(24)]; relogio(32.12,33.70,.55,.25); f_(poc(.8),32.62)
# 7. as velas
risca_fosforo(34.08); coral((45,52,57),34.2,1.9,.40); coral((45,52,57,60),35.9,2.0,.62); coral((41,48,53,57,60),37.7,2.0,.80); m_(pedal((33,45),5.2,.40,300),34.2); [m_(corda(k,.62,.9,.9),t) for k,t in((57,34.30),(60,34.86),(64,35.40),(69,35.92),(72,36.44),(76,36.96),(72,37.44))]; [f_(sino(int(88+(k*5)%12),.10,.8),t) for k,t in enumerate((34.24,35.42,35.58,35.82,35.94,36.12,36.24,36.46,36.54,36.62,36.72,36.80,36.88,36.96))]; crepita(34.4,41.0,.42)
f_(vento(.20,1.,500,160,.6),37.80); ferro(37.97,1.25,1.8); boom(37.97,.34,1.4,1.4); [f_(sino(int(76+k*3),.13,1.0),38.36+k*.10) for k in range(5)]
# 8. a bomba vira pomba
ferro(39.64,.45,.8); f_(vento(.40,.9,200,2200,.6),39.62); f_(vento(.36,.8,900,200,.5),39.90); m_(pedal((38,44,50),1.3,.62,380),39.98); m_(tambor(.8,50,8),40.02); m_(tambor(.8,50,8),40.60); f_(vento(.30,1.2,400,4200,.7),41.26); [f_(sino(k,.24,.9),41.34+i*.05) for i,k in enumerate((72,76,79,84,88,91,96))]; asas(41.62,7); [f_(glide(2900+240*k,3700-200*k,.07,.030),41.78+k*.11) for k in range(3)]
teatro(DOF,42.00,42.95,.118,.86,ME); m_(dum(1.5),42.0); [m_(metal(k,.8,.42)*np.exp(-T(.8)*2.2)[:,None],42.0) for k in(60,64,67,72,76)]; f_(poc(1.1),42.02); [papel_(42.0+k*.06,.5) for k in range(6)]
# 9. e voce?
corda_puxa(42.80); pano(42.80,.9); teatro(DOF,43.04,46.30,.118,.78,ME); [(f_(poc(1.),t),papel_(t,.9)) for t in(44.42,45.62)]; [m_(corda(k,.95,.8,1.2),46.44) for k in(48,60,64,67,72)]; m_(dum(1.3),46.44); f_(sino(84,.5,.8),46.46); f_(sino(91,.4,.9),46.60)
exec(CAU)

i0,i1=int(.12*SR),int(1.24*SR); print('voz antes do apito, sobre o fundo:',round(float(20*np.log10(np.sqrt(((V[i0:i1]*1.5)**2).mean())/np.sqrt((m[i0:i1]**2).mean()))),1),'dB')
