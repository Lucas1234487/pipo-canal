# som do short de terror: narrador + metais graves, coracao, cordas tremidas e efeitos sintetizados. python3 som.py A|B
import os,sys,shutil,json as _j; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,os.path.dirname(P0)+'/2027-01-09_SA'); from som_comum import CAB,CAU
VER=sys.argv[1]; R0='/tmp/cuba3'; B=f'{R0}/{VER}'; os.makedirs(B,exist_ok=True); shutil.copy(f'{R0}/timing_{VER}.json',B+'/timing.json'); [shutil.copy(f'{R0}/{VER}_l_{k}.npy',f'{B}/l_{k}.npy') for k in _j.load(open(B+'/timing.json'))]
DS=2.6 if VER=='B' else 0.; D=44.8-DS; SEM=66; b=lambda t:t-DS
ENV=([0,.8,1.1,3.15,3.20,3.42,3.6,5.40,5.46,6.0,6.2,b(10.60),b(10.66),b(11.3),b(30.02),b(30.08),b(30.7),b(30.9),b(40.32),b(40.38),b(41.1),b(42.28),b(42.34),D],[1.35,1.20,.98,.98,1.42,1.10,1.0,1.0,1.25,1.05,1.0,1.0,1.20,1.0,1.0,1.28,1.05,1.0,1.0,1.18,1.0,1.0,1.18,1.0]) if VER=='A' else ([0,.8,1.1,2.93,2.98,3.08,3.2,4.0,4.58,4.64,5.2,6.95,7.02,7.6,b(10.60),b(10.66),b(11.3),b(30.02),b(30.08),b(30.7),b(30.9),b(40.32),b(40.38),b(41.1),b(42.28),b(42.34),D],[1.35,1.20,1.0,1.0,1.35,1.10,1.0,1.0,1.0,1.38,1.10,1.0,1.25,1.05,1.0,1.20,1.0,1.0,1.28,1.05,1.0,1.0,1.18,1.0,1.0,1.18,1.0])
GAN={'a0':1.62,'a1':1.62,'a2':1.22,'b1':1.30,'b2':1.32,'b3':1.38,'b4':1.45,'b5':1.12,'b6':1.28,'b7':1.25}
exec(CAB)
_ini=open(os.path.dirname(P0)+'/2026-12-28_SC/som.py',encoding='utf-8').read().split('exec(CAB)\n')[1].split('# 0. o botao')[0]; exec(_ini)      # boom, vidro, carimba, vira, crepita, ferro, coral
def serra(ms,d,lp=900,v=1.,trem=0.,at=.03,rel=.3):
    t=T(d); o=np.zeros((len(t),2))
    for m in ms:
        for j,dt in enumerate((.994,1.,1.0065)): f=nota(m)*dt; o+=est((((f*t+j*.31+m*.17)%1)-.5)*1.,.25+.25*j)
    o=np.column_stack([filt(filt(o[:,k],lp),lp*1.6) for k in(0,1)]); e=np.minimum(1,t/at)*np.minimum(1,(d-t)/rel); e=e*(1-trem+trem*np.abs(np.sin(2*np.pi*7.2*t))) if trem else e
    return o*e[:,None]*.10*v/len(ms)**.5
def bram(t,v=1.,d=1.5,m=33): x=serra((m,m+7,m+12,m+13),d,620,3.4*v,0.,.02,.9); x=np.tanh(x*2.2)*.42; e=np.exp(-T(d)*1.5)[:,None]; m_(x*e,t); m_(dum(1.7*v),t); m_(tambor(1.5*v,41,4),t)
def coracao(L,v=1.): [m_(tambor(g*v,q,10),t) for t,g,q in L]
def tenso(ms,t,d,v=1.,lp=4200): y=serra(ms,d,lp,1.5*v,.55,d*.6,.10); m_(y*np.linspace(.25,1,len(y))[:,None],t)
def grave(t,d,v=1.,m=(28,29,35)): m_(serra(m,d,260,3.2*v,0.,min(.5,d*.3),min(.5,d*.3)),t)
def fogo(t,d,v=1.): x=T(d); f_(est(filt(R(d),700)*1.4*(.7+.3*np.sin(2*np.pi*7*x+np.sin(x*11)))*np.minimum(1,x*8)*np.minimum(1,(d-x)*5)*v,.5),t); crepita(t,t+d,.5*v)
def cai(t,d,f0,f1,v=1.): x=T(d); f_(est(np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(x/d)*(1+.012*np.sin(2*np.pi*22*x)))/SR)*(x/d)**.7*np.minimum(1,(d-x)*60)*.16*v,.5),t)
def enxame(t,d,v=1.):
    x=T(d); o=np.zeros((len(x),2))
    for k in range(9): f=rng.uniform(92,150)*(1+.35*(x/d)**2)*(1+.02*np.sin(2*np.pi*rng.uniform(3,8)*x+k)); o+=est((((np.cumsum(f)/SR+rng.random())%1)-.5)*(.7+.3*np.sin(2*np.pi*rng.uniform(16,30)*x)),.08+.1*k)
    f_(np.column_stack([filt(o[:,k],2300) for k in(0,1)])*((x/d)**1.2*np.minimum(1,(d-x)*14)*.17*v)[:,None],t)
def passo(t,v=1.): f_(est(filt(R(.16),900)*np.exp(-T(.16)*26)*1.5*v+filt(R(.16),2600,'high')*np.exp(-T(.16)*60)*.20*v,.5),t); m_(tambor(.45*v,62,13),t)
def clique(t,v=1.): f_(toc(96,.8*v),t); f_(toc(84,.6*v),t+.035)
def rosna(t,d,v=1.): x=T(d); f=46+14*np.sin(np.pi*x/d)+5*np.sin(2*np.pi*3.1*x); y=((np.cumsum(f)/SR)%1-.5)*(.5+.5*np.sin(2*np.pi*27*x))+filt(R(d),500)*1.6*(.4+.6*np.abs(np.sin(2*np.pi*13*x))); f_(est(filt(y,780)*np.sin(np.pi*np.minimum(1,x/d*1.15))**.8*.80*v,.5),t)
def ondas(t,d,v=1.): x=T(d); f_(est(filt(filt(R(d),180,'high'),1500)*(.45+.55*np.sin(2*np.pi*.42*x)**2)*np.minimum(1,x*4)*np.minimum(1,(d-x)*4)*.40*v,.5),t)
if VER=='A':
    # a sombra
    bram(0,1.25,1.7,33); f_(tapa_(1.2)[:int(.25*SR)],0); fogo(0,1.9,.55); m_(metal(66,.9,.7)*np.exp(-T(.9)*3)[:,None],.02); f_(sino(96,.5,1.2),.03); grave(.1,1.8,.55); tenso((69,70,76),.5,.95,.50); f_(vento(.8,.6,200,2600,.6),.62); m_(dum(1.6),1.42); ferro(1.42,.7,.8); f_(vento(.42,1.1,240,5200,.7),1.50)
    # o mapa evapora: o estouro cai na pausa entre "clarao" e "e Cuba"
    f_(vento(.20,.7,3000,600,.4),1.96); f_(poc(1.3),2.16); f_(sino(84,.4,.5),2.17); tenso((69,70,76),2.30,.84,.35); f_(vento(.40,.9,300,6000,.9),2.82); boom(3.20,1.7,1.5,2.2); f_(tapa_(1.6)[:int(.2*SR)],3.20); m_(tambor(1.9,38,7),3.20); [m_(metal(k,.5,.8)*np.exp(-T(.5)*7)[:,None],3.21) for k in(40,46,51)]; x=T(1.6); f_(est(np.sin(2*np.pi*3150*x)*np.exp(-x*1.6)*.020,.5),3.4)
    x=T(1.9); f_(est(filt(R(1.9),3800,'high')*np.minimum(1,x*3)*np.minimum(1,(1.9-x)*2)*.13,.5),3.34); crepita(3.4,5.3,.9); vidro(3.7,.45,7); grave(3.5,1.9,.45,(26,27,33)); f_(toc(70,.8),4.98); f_(toc(63,.8),5.10); bram(5.42,1.2,1.3,32); fogo(5.40,.66,.9); f_(sino(94,.4,.6),5.44)
    # volta
    f_(glide(260,2600,.74,.10),6.10); x=T(.78); f_(est(filt(R(.78),1400,'high')*(np.sin(2*np.pi*19*x)>0)*.24*(x/.78),.5),6.08); f_(poc(1.),6.92); f_(sino(79,.4,.6),6.94); carimba(7.52,.55); [m_(corda(k,.5,.4,.9),7.56) for k in(60,64,67)]
    f_(porta(1.),8.52); ferro(8.53,.8,1.1); grave(8.55,1.85,.9); coracao([(8.72,1.2,58),(8.96,.9,52),(9.38,1.4,58),(9.62,1.,52),(10.04,1.5,58),(10.28,1.1,52)],1.); [m_(metal(k,.8,.55)*np.exp(-T(.8)*3)[:,None],9.39) for k in(54,60,61)]; tenso((74,75,81),9.42,.95,.50)
else:
    # o corredor
    bram(0,.95,1.5,31); f_(range_(1.45,1.6),.10); grave(0,1.85,.8); [passo(t,1.7) for t in(.22,.74,1.26)]; m_(metal(66,.8,.5)*np.exp(-T(.8)*3)[:,None],.52); f_(sino(95,.4,1.),.53); f_(vento(1.7,.40,160,700,.5),.05); f_(porta(1.3),1.82); f_(bate(1.2),1.82)
    grave(1.95,1.3,.7); coracao([(2.05,1.1,58),(2.29,.8,52),(2.62,1.3,58)]); tenso((68,69,75),2.25,.70,.42)
    for g,v in((2.98,1.25),(4.64,1.1),(4.86,1.2),(5.06,1.5)): boom(g,.60*v,.55 if g<5 else 1.0,3.2); f_(bate(1.6*v),g); f_(porta(1.2*v),g); f_(tapa_(1.1*v)[:int(.2*SR)],g); m_(tambor(1.3*v,46,12),g); crepita(g+.03,g+.35,1.1)
    grave(3.2,1.4,.35); f_(porta(.6),5.24); coracao([(5.55,1.,58),(5.79,.7,52),(6.30,1.3,58),(6.54,.9,52)]); rosna(5.95,1.35,1.0); tenso((71,72,78),6.2,.80,.55); [m_(metal(k,1.,.75)*np.exp(-T(1.)*2.4)[:,None],7.0) for k in(45,51,54,60)]; m_(tambor(1.8,44,4),7.0); f_(sino(93,.5,1.),7.02)
# ======== corpo
AL=lambda t,m:(bram(b(t),1.05,1.5,m),ferro(b(t),.6,.7),f_(tapa_(.8)[:int(.2*SR)],b(t)),[f_(glide(520,760,.26,.030),b(t)+.10+k*.27) for k in range(3)])
AL(10.62,33); ondas(b(10.6),4.7,.8); grave(b(11.2),3.0,.55); [f_(tek(.5+.5*u),b(12.46)+u**.8*1.0) for u in np.linspace(0,1,19)]; f_(sino(81,.7,.5),b(13.46)); f_(sino(81,.6,.5),b(13.60)); [m_(metal(k,.9,.8)*np.exp(-T(.9)*2.6)[:,None],b(14.10)) for k in(44,50,53,59)]; m_(tambor(1.8,44,4),b(14.10)); rosna(b(14.12),1.25,1.05)
AL(15.56,31); grave(b(16.),3.6,.75,(27,34,35)); [f_(toc(int(88+(j*7)%9),.55),b(o)) for j,o in enumerate(np.sort(np.random.default_rng(5).uniform(18.22,19.16,22)))]; m_(dum(1.2),b(18.26)); m_(dum(1.2),b(18.70)); m_(dum(1.3),b(19.10)); f_(vento(1.2,.4,160,900,.6),b(16.9)); enxame(b(19.30),1.56,1.35); m_(tambor(1.5,46,5),b(19.66))
boom(b(20.80),.55,1.2,1.4); x=T(1.2); f_(est(filt(R(1.2),420)*1.5*np.minimum(1,x*8)*np.minimum(1,(1.2-x)*6),.5),b(20.78)); f_(sino(88,.75,1.1),b(20.98)); f_(sino(88,.6,1.1),b(21.48)); [f_(glide(240+60*k,520+90*k,.08,.05),b(21.1)+k*.11) for k in range(5)]
AL(22.06,33); [passo(b(21.95+k*.3846),1.35) for k in range(10)]; [m_(tek(.55 if k%4 else 1.),b(22.9)+k*.0962) for k in range(28)]; m_(dum(1.8),b(23.46)); [m_(metal(k,.8,.5)*np.exp(-T(.8)*3)[:,None],b(23.46)) for k in(45,52,57)]; grave(b(22.6),3.1,.6)
fogo(b(25.84),4.7,.42); bram(b(25.84),.75,1.4,30); grave(b(26.),4.3,.75); m_(metal(66,.9,.75)*np.exp(-T(.9)*3)[:,None],b(26.62)); m_(dum(1.6),b(26.62)); f_(poc(1.),b(27.36)); [f_(glide(700,520,.07,.05),b(27.6)+k*.13) for k in range(3)]; cai(b(28.50),.34,1700,900,.7); f_(bate(.9),b(28.86)); f_(poc(.8),b(28.88)); cai(b(29.26),.80,1500,300,1.5); boom(b(30.06),1.35,2.0,1.1); bram(b(30.06),1.2,1.1,29); f_(tapa_(1.3)[:int(.25*SR)],b(30.06))
f_(vento(.2,.7,400,3000,.5),b(30.64)); [f_(poc(.9),b(31.14+k*.185)) for k in range(4)]; [m_(corda(k,.8,.35,.7),b(30.80+i*.17)) for i,k in enumerate((45,52,44,51,45,52,44,51))]
for g in(32.56,32.94,33.48): f_(tapa_(.8)[:int(.16*SR)],b(g)); f_(bate(.55),b(g)); clique(b(g)+.05,.8); f_(vento(.14,.5,3000,900,.5),b(g)-.12)
[m_(corda(k,.75,.35,.5),b(32.3+i*.235)) for i,k in enumerate((45,51,52,51,45,51,56,51,45,51,52,51,57,51))]; carimba(b(35.68),1.0); m_(metal(45,.7,.6)*np.exp(-T(.7)*4)[:,None],b(35.68))
[f_(toc(98,.16),b(36.58)+k*.0555) for k in range(39)]; x=T(2.2); f_(est(filt(R(2.2),3000,'high')*.05,.5),b(36.56)); m_(tambor(1.8,46,5),b(37.02)); [m_(metal(k,1.,.5)*np.exp(-T(1.)*2)[:,None],b(37.02)) for k in(41,48,53)]; [ferro(b(37.32+a),.45,.6) for a in(0,.2,.4)]; grave(b(37.1),1.65,1.0,(26,33,38)); [m_(tambor(.9,58,10),b(37.4+k*.22)) for k in range(6)]
crepita(b(38.78),b(41.1),1.25); tenso((70,71,77,78),b(38.80),1.56,.75); grave(b(38.8),2.2,.7); [f_(toc(60+k%5,.35),b(39.0+k*.23)) for k in range(6)]; bram(b(40.36),1.1,1.0,31); boom(b(40.36),.7,1.4,1.4)
clique(b(41.18),1.); CX=(76,75,71,72,69,68,64,65); [f_(sino(k,.34,1.1),b(41.42)+i*.30) for i,k in enumerate(CX)]; bram(b(42.30),.85,1.1,33); x=T(.10); [f_(est(filt(R(.10),2000,'high')*np.sin(np.pi*x/.10)*.4,.5),b(t)) for t in(42.0,42.98)]; grave(b(42.9),1.5,.9); coracao([(b(43.16),1.4,58),(b(43.40),1.,52),(b(43.82),1.5,58),(b(44.06),1.1,52)]); clique(b(44.30),1.4); m_(tambor(1.6,40,4),b(44.32)); f_(sino(64,.3,.5),b(44.34))
exec(CAU)
