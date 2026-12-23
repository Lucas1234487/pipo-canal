# trilha e efeitos do video inteiro, em secoes, com os instrumentos e o tema de seis notas de trilha.py
# python3 trilha_filme.py -> /tmp/l3/fundo_filme.npy (float32, estereo, 48 kHz)
import numpy as np, trilha as TR, filme as F
from trilha import *
from filme import s,f,w,A,B,CARTAO,FIM,T
SR=48000; rng=np.random.default_rng(7); TR.rng=rng
TEMA=TR.TEMA
def risco(v=1.): 
    n=int(.34*SR); t=np.linspace(0,1,n); x=filt(filt(rng.normal(0,1,n),5200),900,'high')*np.sin(np.pi*t**.7)*(1+.5*np.sin(2*np.pi*38*t)); return pan(x*.26*v,.5)
def martelo(v=1.): t=np.arange(int(.5*SR))/SR; return pan((np.sin(2*np.pi*170*t)*np.exp(-t*26)+.6*np.sin(2*np.pi*430*t)*np.exp(-t*45)+filt(rng.normal(0,1,len(t)),3000)*np.exp(-t*90))*.55*v,.5)
def tique(v=1.,agudo=0): t=np.arange(int(.05*SR))/SR; return pan(np.sin(2*np.pi*(2300 if agudo else 1750)*t)*np.exp(-t*120)*.10*v,.55)
def pagina(v=1.): return papel(.55,1.2*v,.5,500,6000)
WALK=dict(re=[38,45,41,45,43,46,45,37],sol=[43,50,46,50,45,49,45,40],fa=[41,48,45,48,43,46,45,37])
MEL=[69,None,68,69,None,65,62,None,64,None,65,67,None,64,61,None]
def passeio(M,a,b,p=.42,v=1.,modo='re',mel=0,marca=True,sobe=0,ini=0):   # baixo em pizzicato que caminha, resposta torta em cravo ou marimba
    t=a; k=ini; L=WALK[modo]
    while t<b-.12:
        u=(t-a)/max(.1,b-a); M.mus(pizz(L[k%8]+(sobe if u>.5 else 0),.7,(.62+.12*(k%4==0))*v,.44),t)
        if marca and k%2: M.mus(marimba(L[k%8]+24,.20*v,.6,.3),t+p*.5)
        if mel and MEL[(k)%16]: (M.mus(cravo(MEL[k%16]+(12 if mel==2 else 0),.6,.42*v,.6),t+p*.03) if mel<3 else M.mus(marimba(MEL[k%16]+12,.42*v,.62),t))
        t+=p; k+=1
    return k
def ponto(M,t,v=1.): M.mus(cravo(61,1.6,.7*v,.45),t); M.mus(cravo(57,1.6,.45*v,.55),t+.04)      # pergunta: a sensivel fica no ar
def bate(M,t,v=1.): M.mus(bumbo(.9*v),t); [M.mus(cravo(m,1.8,.75*v,.3+.12*i),t+.012*i) for i,m in enumerate((38,50,57,62,69))]
def drone(M,a,b,ms=(38,45,50),v=1.,trem=0): M.mus(arco(list(ms),b-a+.8,v,1.6,1.2,trem,1100),a)
def fecha_plano(M,t): M.fx(risco(1.1),t); M.mus(cravo(50,1.2,.8,.4),t+.30); M.mus(cravo(45,1.4,.8,.4),t+.62); M.mus(cravo(38,2.2,.9,.4),t+.94)
def c0(M,o):
    for i,m in enumerate(TEMA): M.mus(cravo(m,1.8,.95,.35+.05*i),.10+i*.42); M.mus(marimba(m+12,.4,.6),.10+i*.42)
    M.mus(arco([38,45],4.2,1.0,1.2,1.2,0,1000),0); [M.fx(papel(.16,.9,rng.random()),t) for t in(.35,.7,1.05,1.5,2.1,2.6,3.1)]
    a=A(1)-o; e=A(2)-o; passeio(M,a,e,.38,.9,'re',3,True,5); n=int((e-a)/.19); [M.fx(papel(.07,.55,.45,2000),a+i*.19) for i in range(n)]; drone(M,a+3.5,e,(50,57,62),.8)
    M.cala(s(2)-o-.35,s(2)-o,.2,.05); M.mus(cravo(38,2.4,.8),s(2)-o); M.fx(papel(1.0,1.3,.4,700,6000),s(3)-o+.35); M.mus(cravo(62,2.4,.5),f(3)-o+.1); M.mus(cravo(61,2.4,.4),f(3)-o+.5)
    passeio(M,A(4)-o,A(5)-o,.42,.85,'re',1); [ (M.fx(papel(.2,1.2),t-o),M.fx(bloco(.7),t-o+.16),M.mus(cravo(m,1.0,.8),t-o+.16)) for t,m in((s(5),69),(w(5,'o',1),68),(w(5,'a'),64))]
    passeio(M,A(6)-o,f(6)-o,.42,.8,'fa',0,ini=3); M.cala(f(6)-o+.05,s(7)-o,.15,.05); ponto(M,f(7)-o+.05)
    a=A(8)-o; [M.mus(cravo(m,.9,.6,.4+.02*i),a+.1+i*.40) for i,m in enumerate((62,69,65,69,64,69,62,69,61,69,64,69))]; passeio(M,A(9)-o,f(9)-o,.42,.8,'re',3); [M.fx(bolinha(.35,rng.random()),A(9)-o+.3+i*.9) for i in range(5)]
def c1(M,o):
    passeio(M,B(1)-o,A(11)-o,.42,.9,'re',0); [M.fx(bolinha(.8,.25+.1*i),A(10)-o+.1+.3+i*.55+.37) for i in range(6)]; [M.mus(marimba(TEMA[i]+12,.55),A(10)-o+.1+.70+i*.55) for i in range(6)]
    a=A(11)-o; e=A(12)-o; [M.fx(tique(1.,i%2),a+i*.5) for i in range(int((e-a)/.5))]; [M.fx(papel(.10,.6,.4,2500),a+.25+i*.5) for i in range(int((e-a)/.5))]; drone(M,a,e,(38,45,53),.9); [M.mus(cravo(m,1.4,.5),a+1+i*1.5) for i,m in enumerate((62,61,60,59,58))]
    x=[w(12,k) for k in('um','dois','três','quatro','cinco','seis')]; passeio(M,A(12)-o,x[0]-o-.2,.42,.8,'fa',0); [(M.mus(cravo(m,1.2,.95,.3+.06*i),t-o),M.mus(marimba(m+12,.5),t-o),M.fx(bloco(.5),t-o)) for i,(t,m) in enumerate(zip(x,(62,64,65,67,69,71)))]
    M.cala(f(12)-o+.45,s(14)-o-.05,.15,.05); [M.fx(bloco(.45,rng.random()),A(14)-o+.5+i*.14) for i in range(8)]; passeio(M,A(14)-o,f(15)-o,.42,.85,'sol',3); [M.fx(bolinha(.4,.3+.2*i),s(15)-o+1.2+i*1.7) for i in range(3)]; M.cala(f(15)-o+.1,s(16)-o,.15,.05); ponto(M,f(16)-o+.05)
    passeio(M,A(17)-o,A(19)-o,.40,.9,'re',1); g=w(17,'compara',1)-o; [M.fx(papel(.12,.8,rng.random()),g+i*.1) for i in range(17)]; drone(M,A(19)-o,A(20)-o,(38,45),.8); M.mus(cravo(62,2,.7),s(19)-o); M.mus(cravo(61,2.4,.6),w(19,'tão')-o)
    passeio(M,A(20)-o,f(21)-o,.42,.9,'fa',3); a=A(20)-o; [M.fx(bloco(.5),a+.4+(w(20,'saem')+1.0-A(20)-.4)*(.1+i*.13)) for i in range(6)]; M.mus(cravo(68,1.6,.8),w(21,'trinta')-o); M.mus(cravo(69,1.8,.8),w(21,'trinta',1)-o)
    passeio(M,A(22)-o,f(22)-o,.36,.9,'sol',1); [(M.fx(bloco(.6),w(22,'sete')-o+i*.36),M.fx(moeda(.6),w(22,'sete',2)-o+i*.12)) for i in range(7)]; M.cala(f(22)-o+.15,s(23)-o,.2,.05); fecha_plano(M,w(23,'riscado')-o)
    a=A(24)-o; drone(M,a,f(24)-o+.3,(38,44,50),1.1,7); [M.mus(marimba(m,.4,.6,1.0),a+.6+i*1.25) for i,m in enumerate((74,73,68,69,61))]
def c2a(M,o): drone(M,B(2)-o,s(26)-o-.4,(37,38,45),1.2,8); [M.fx(bolinha(.30+.03*i,rng.random()),w(25,'noite')-o+i*.13) for i in range(12)]; [M.fx(tique(.7),B(2)-o+i*.6) for i in range(5)]
def c2c(M,o):
    passeio(M,A(37)-o,A(38)-o,.40,.95,'re',1); passeio(M,A(38)-o,w(38,'dias')-o-.1,.42,.85,'fa',3); [M.mus(cravo(m,1.0,.55),w(38,'nove')-o+i*.42) for i,m in enumerate(TEMA)]
    a=w(38,'dias')-o; [M.fx(papel(.08,.6,rng.random(),2200),a+i*.045) for i in range(54)]; passeio(M,a,w(38,'perderam')-o-.1,.36,.95,'sol',1); M.cala(w(38,'perderam')-o-.10,w(38,'perderam')-o,.1,.03); [M.mus(marimba(m,.7,.5,1.),w(38,'perderam')-o+i*.16) for i,m in enumerate((69,65,62,58,57,50))]
    a=w(39,'viraram')-o; passeio(M,A(39)-o,A(40)-o,.42,.8,'re',0); [M.fx(moeda(.5,rng.random()),a+rng.random()*3.4) for _ in range(70)]; drone(M,A(40)-o,f(40)-o,(38,45,53),.9); [M.mus(cravo(m,1.8,.5),A(40)-o+.3+i*.95) for i,m in enumerate((69,68,65,64,62,61))]
    passeio(M,A(41)-o,f(41)-o,.40,.9,'fa',3); a=w(41,'quem')-o; [M.fx(bloco(.35,.2+.02*i),a+.25+i*.055) for i in range(31)]; passeio(M,A(42)-o,f(42)-o,.42,.75,'re',0); M.cala(f(42)-o+.1,s(43)-o,.2,.05); fecha_plano(M,w(43,'riscado')-o)
    a=A(44)-o; [M.fx(tique(1.2,i%2),a+i*.6) for i in range(12)]; M.mus(pizz(38,.9,.6),a+1.2); M.mus(pizz(37,.9,.6),a+3.6); M.mus(pizz(38,.9,.5),a+6.0)
def c3a(M,o):
    a=B(3)-o; [M.fx(tique(1.1,i%2),a+i*.6) for i in range(int((A(46)-o-a)/.6))]; passeio(M,a+.6,A(46)-o,.60,.75,'re',3)
    N=F.NUM; drone(M,A(46)-o,N[5]-o+.6,(38,45,46),1.1,8); [(M.fx(bolinha(1.,.25+.1*i),t-o),M.mus(cravo(TEMA[i],1.6,.95,.35+.05*i),t-o+.03)) for i,t in enumerate(N)]; M.mus(cravo(74,1.8,.6),f(46)-o+.1)
    passeio(M,A(47)-o,f(47)-o,.42,.85,'sol',0); a=w(47,'são')-o; [(M.fx(bloco(.6),a+i*.2),M.mus(marimba(TEMA[i]+12,.5),a+i*.2)) for i in range(6)]
    a=A(48)-o; e=s(49)-o; t=a
    while t<e-.55: u=(t-a)/(e-a); M.fx(bolinha(.32+.4*u,rng.random()),t); t+=.15-.06*u
    drone(M,a,e-.9,(37,38,49),1.5,11); M.cala(e-.62,e-.02,.12,.01); M.mus(bumbo(1.1),e); M.mus(arco([26,38,50,53,57],4,1.7,.02,2.6,0,2200),e); [(M.mus(cravo(m,1.8,1.,.3+.08*i),e+.02*i)) for i,m in enumerate((38,50,57,62,65,69))]; [M.mus(cravo(TEMA[(i*5)%6]+12,.8,.6),w(49,'os')-o+i*.11) for i in range(6)]
    passeio(M,A(50)-o,f(51)-o,.40,.9,'re',1); [M.fx(bloco(.35,.3+.1*(i%3)),A(51)-o+.3+i*.33) for i in range(5)]; M.cala(f(51)-o+.1,s(52)-o,.15,.05); ponto(M,f(52)-o+.05); passeio(M,A(53)-o,f(53)-o,.42,.85,'fa',0); a=w(53,'só')-o; [M.fx(papel(.05,.45,rng.random(),2500),a+i*.07) for i in range(int((A(54)-o-a)/.07))]
def c3c(M,o):
    passeio(M,A(59)-o,f(59)-o,.36,.95,'sol',3); a=A(59)-o; [M.fx(papel(.05,.45,rng.random(),2500),a+i*.07) for i in range(int((w(59,'o')-o-a)/.07))]; M.mus(marimba(74,.9),w(59,'repetição')-o); M.cala(f(59)-o+.2,s(60)-o,.15,.05); [M.mus(cravo(m,1.8,.75),s(60)-o+.1+i*1.0) for i,m in enumerate((62,65,61,50))]
    a=A(61)-o; drone(M,a,f(61)-o,(38,45,50),1.2); x=w(61,'novecentos')-o; [M.mus(marimba(50+i*2,.35,.2+.05*i),x-.2+i*.10) for i in range(15)]; x=w(61,'trezentos')-o; [M.mus(marimba(62+i*2,.4),x-.3+i*.12) for i in range(5)]; [M.fx(tique(.8),a+i*.6) for i in range(15)]
    M.cala(f(61)-o+.2,s(62)-o,.2,.05); fecha_plano(M,w(62,'riscado')-o); a=A(63)-o; [M.mus(pizz(m,1.0,.8),a+.1+i*1.15) for i,m in enumerate((50,49,48,47,46))]; x=w(63,'parar')-o; [M.fx(bolinha(.3,rng.random()),x+i*.4) for i in range(4)]; M.cala(f(63)-o+.02,s(64)-o-.05,.1,.02)
    e=s(64)-o; M.fx(martelo(.45),e-.02); M.fx(pagina(1.2),e+.1); M.mus(cravo(50,2.4,.7),e+.1); M.fx(risco(.6),e+1.1); [M.mus(cravo(m,1.6,.6,.6),f(64)-o+.2+i*.22) for i,m in enumerate((62,69,74))]
def minueto(M,a,b,p=.40,v=1.,j=0):
    ac=[(38,[62,65,69]),(43,[62,67,70]),(45,[61,64,67]),(38,[62,65,69]),(46,[62,65,70]),(43,[62,67,70]),(45,[61,64,69]),(38,[62,65,69])]; mel=[[74,None,77,76,74,None],[79,None,77,76,74,None],[73,None,74,76,73,69],[74,None,None,69,None,None],[77,None,74,70,None,74],[70,None,74,79,77,74],[76,None,74,73,71,73],[74,None,69,62,None,None]]; t=a
    while t+3*p<b:
        ba,ch=ac[j%8]; M.mus(cravo(ba,1.6,.8*v,.35),t); M.mus(pizz(ba,.9,.5*v,.45),t); [M.mus(cravo(ch[i]-12,.6,.36*v,.42),t+i*p) for i in(1,2)]; [M.mus(cravo(m,.9,(.78 if i==0 else .55)*v,.62),t+i*p/2) for i,m in enumerate(mel[j%8]) if m]; t+=3*p; j+=1
    return j
def c4a(M,o):
    j=minueto(M,B(4)-o+.1,f(65)-o+.2,.40,1.); TT=dict(F.TT) if 0 else F.TT; a=A(66)-o; minueto(M,a+.1,f(67)-o,.44,.75,j); q=lambda v:float(np.interp(v,[x[1] for x in F.TT],[x[0] for x in F.TT]))-o
    M.fx(papel(.3,1.2),q(.45)); [M.fx(moeda(.45,rng.random()),q(1.0+i*.035)) for i in range(0,48,2)]; M.fx(papel(.2,1.2),q(3.65)); M.fx(papel(.25,1.),q(5.25)); M.fx(moeda(.9),q(5.4)); M.fx(papel(.2,1.),q(6.25)); [M.fx(moeda(.5,rng.random()),q(7.4+i*.02)) for i in range(60)]
    M.cala(f(67)-o+.3,s(68)-o,.15,.05); ponto(M,f(68)-o+.05); M.mus(cravo(64,1.4,.5),f(68)-o+.55)
def c4c(M,o):
    a=A(75)-o; drone(M,a,f(75)-o,(38,45,53),1.3); [M.mus(cravo(m,1.8,.8,.4),a+.1+i*.9) for i,m in enumerate((50,53,49,50,45))]; M.cala(f(75)-o+.05,s(76)-o-.36,.15,.01); M.fx(martelo(1.2),s(76)-o-.35+.10); M.mus(cravo(74,1.,.8),s(76)-o+.9); minueto(M,s(76)-o+.95,f(76)-o+.3,.32,.9)
    a=A(77)-o; k=0
    for i,m in enumerate((62,65,69,74,69,65,61,64,69,73,69,64,60,65,69,72)): t=a+.1+i*.36; t<w(77,'o',1)-o-.1 and M.mus(cravo(m,1.5,.55,.5),t); t<w(77,'o',1)-o and M.fx(papel(.09,.6,.4,2600),t+.1)
    x=w(77,'o',1)-o; M.fx(martelo(.4),w(77,'fechado')-o+.35); drone(M,x,f(77)-o+.4,(38,45,50),1.,0); [M.mus(cravo(m,2.4,.55),w(77,'próxima')-o+i*.75) for i,m in enumerate((62,61,60,59,57))]
def c4d(M,o):
    passeio(M,A(78)-o,f(78)-o+.3,.34,1.,'fa',3); [M.fx(moeda(.6),w(78,'vinte')-o+i*.09) for i in range(14)]; M.cala(f(78)-o+.3,s(79)-o,.12,.03); [M.fx(bloco(.5),f(79)-o+.1+i*.17) for i in range(4)]
    a=A(80)-o; e=w(80,'e')-o; t=a; k=0
    while t<e: M.fx(bloco(.5 if k%4 else .8),t); (k%2) and M.fx(papel(.09,1.,.6,2200),t+.05); M.mus(pizz((38,38,45,38,41,41,45,43)[k%8],.4,.8),t); (k%4==2) and M.mus(marimba((74,77,76,73)[k//4%4],.4),t); t+=.19*2 if 0 else .20; k+=1
    passeio(M,e,A(81)-o,.27,1.,'sol',3)
    a=A(81)-o; M.mus(pizz(38,1.,.9),a+.1); x=w(81,'compraram')-o; [M.fx(papel(.09,.8,rng.random()),a+.1+i*.055*(w(81,'milhões')-A(81))/3.2) for i in range(55)]; y=w(81,'ficou')-o; z=w(82,'um')-o
    M.mus(arco([37,38,44],f(81)-o+.95-x,1.7,3.0,.2,10,1300),x); M.mus(arco([61,62],f(81)-o+.95-y,.8,2.6,.2,12,2600),y); t=y
    while t<f(81)-o+.7: u=(t-y)/(f(81)-o+.7-y); M.mus(pizz(38,.4,.5+.3*u),t); t+=.60-.28*u
    M.cala(f(81)-o+1.0,s(82)-o,.15,.02); M.mus(cravo(50,1.2,.8),s(82)-o); M.mus(bumbo(1.),z+.1); [M.mus(cravo(m,1.8,.95,.3+.1*i),z+.1+.015*i) for i,m in enumerate((38,50,57,62,66,69))]; [M.fx(moeda(.5,rng.random()),z+.3+rng.random()*1.6) for _ in range(36)]; [M.mus(cravo(TEMA[i]+12,.8,.6),z+.45+i*.14) for i in range(6)]
    a=A(83)-o; passeio(M,a,w(83,'deu')-o,.42,.8,'re',0); [M.fx(moeda(.5,.2+.03*i),w(83,'vinte')-o-.3+.3+i*.13) for i in range(20)]; [M.mus(marimba(m,.8,.5,1.),w(83,'quatrocentos')-o+i*.34) for i,m in enumerate((69,65,62,57,50))]
    a=A(84)-o; passeio(M,a,w(84,'o')-o-.1,.42,.8,'re',3); M.fx(pagina(),a+.05); M.fx(risco(.6),w(84,'o')-o); drone(M,w(84,'o')-o,f(85)-o+.4,(38,45,50),1.); M.cala(f(84)-o+.35,s(85)-o,.2,.05); ponto(M,f(85)-o+.08); M.mus(marimba(73,.6,.6,1.),f(85)-o+.8)
def c5a(M,o):
    passeio(M,B(5)-o,A(87)-o,.40,.95,'re',1); [M.fx(papel(.14,.8,rng.random()),B(5)-o+t) for t in(.4,.9,1.5,2.2)]; passeio(M,A(87)-o,f(87)-o,.40,.9,'fa',0); [M.fx(moeda(.5,.2+.02*i),w(87,'cada')-o+i*.05) for i in range(28)]; M.mus(cravo(62,1.4,.8),w(87,'menos')-o); M.mus(cravo(61,1.8,.8),w(87,'menos')-o+.6)
    passeio(M,A(88)-o,f(88)-o,.36,.95,'sol',3); [[M.fx(bloco(.45,rng.random()),w(88,p)-o+i*.05) for i in range(9)] or M.mus(cravo(m,1.2,.8),w(88,p)-o) for p,m in(('quarenta',69),('dezessete',65),('quase',64),('resto',62))]
    M.cala(f(88)-o+.25,s(89)-o,.2,.05); drone(M,A(89)-o,f(89)-o+.2,(38,45,50),.9,7); ponto(M,f(89)-o+.05); M.cala(s(90)-o-.35,s(90)-o,.15,.02); M.fx(risco(1.1),A(90)-o+.5); bate(M,f(90)-o+.05,.9); M.mus(arco([26,38,45],3.0,1.2,.05,2.4,0,900),f(90)-o+.05)
i0,lc,pf,vp=26,69,54,91
def r_fil(a,d): return TR.filipinas(d,dict(bolas=[s(i0+k)-a for k in range(6)],olhe=s(i0+6)-a,tabuada=s(i0+7)-a+.02,chance=s(i0+8)-a,um=w(i0+8,'um')-a,foram=s(i0+9)-a,foram_fim=f(i0+9)-a,q433=s(i0+10)-a))
def r_vol(a,d): return TR.voltaire(d,dict(jantar=s(lc+1)-a,nome=s(lc+2)-a,simples=s(lc+3)-a+.2,picar=w(lc+3,'picar')-a,rep=[w(lc+3,'repetir',k)-.05-a for k in range(3)],grupo=s(lc+4)-a,denovo=s(lc+5)-a,pipo=d-.02))
def r_ani(a,d): return TR.aniversario(d,dict(perg=s(pf+1)-a,perg_fim=f(pf+1)-a,metade=s(pf+2)-a,fios=s(pf+3)+.3-a,um=s(pf+4)-a))
def r_fim(a,d): return TR.fim(d,dict(puxa=w(92,'puxa')-a,naoe=s(93)-a,mesa=s(94)-a,perg=s(95)-a,perg_fim=f(95)-a))
def nova(fn): 
    def g(a,d): M=TR.Mesa(d); fn(M,a); return M
    return g
K=[c[0]+.0 for c in CARTAO]
SEC=[('abertura',0,K[0],nova(c0),-24),('cap2',B(1),K[1],nova(c1),-24.5),('cap3a',B(2),s(26)-.55,nova(c2a),-25),('filipinas',s(26)-.55,A(37),r_fil,-24),('cap3c',A(37),K[2],nova(c2c),-24.5),('cap4a',B(3),A(54),nova(c3a),-24),('festa',A(54),A(59),r_ani,-25),('cap4c',A(59),K[3],nova(c3c),-24.5),
 ('paris',B(4),A(69),nova(c4a),-25),('voltaire',A(69),A(75)-.02,r_vol,-25),('tribunal',A(75),A(78),nova(c4c),-25),('virginia',A(78),K[4],nova(c4d),-24),('cap6',B(5),A(92)-.35,nova(c5a),-24.5),('fim',A(92)-.35,FIM,r_fim,-26)]
def main():
    N=int(FIM*SR)+1; G=np.zeros((N,2),np.float32)
    for nome,a,b,fn,alvo in SEC:
        cauda=1.2 if nome not in('voltaire','cap3a') else .15; M=fn(a,b-a+cauda); m,x=M.fecha(); g=10**((alvo-20*np.log10(np.sqrt((m**2).mean())))/20); y=(m*g+x*1.15)
        n=len(y); fd=np.ones(n); k=int(cauda*SR); fd[-k:]=np.linspace(1,0,k)**2; fd[:480]=np.linspace(0,1,480); y*=fd[:,None]; i=int(a*SR); e=min(N,i+n); G[i:e]+=y[:e-i].astype(np.float32); print(nome,round(a,1),round(b-a,1),'ganho',round(20*np.log10(g),1),'fx dB',round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1),flush=True)
    for (a,b),n in zip(CARTAO,range(1,6)):   # virgula entre capitulos: a folha entra, tres notas do tema
        M=TR.Mesa(2.6); M.fx(papel(.5,1.5,.5,500,6000),.0); M.fx(bloco(.6),.34)
        for i,m in enumerate(TEMA[:3] if n%2 else (69,68,61)): M.mus(cravo(m,1.5,.85,.4+.08*i),.36+i*.30); M.mus(marimba(m+12,.35),.36+i*.30)
        m,x=M.fecha(); y=(m*.75+x*.8)*np.clip((2.6-np.arange(len(m))/SR)/.8,0,1)[:,None]; i=int(a*SR); e=min(N,i+len(y)); G[i:e]+=y[:e-i].astype(np.float32)
    np.save('/tmp/l3/fundo_filme.npy',G); print('ok',N/SR,float(np.abs(G).max()))
if __name__=='__main__': main()
