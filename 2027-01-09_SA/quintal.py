# quintal, melancia, arvore que nasce na cabeca, raio-x, broto, barriga por dentro. Usa a mae e o menino de ../2027-01-06_SA
import os,sys; P2=os.path.dirname(os.path.abspath(__file__)); F2=os.path.dirname(P2); sys.path[:0]=[P2,F2+'/2027-01-06_SA']
from casa import *
VM,VC,CM_=(232,60,74),(52,140,84),(250,240,214)
def fatia(c,x,y,e,g=0.,mord=0):   # fatia de melancia, casca para baixo
    c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); P=lambda r:(c.new_path(),c.arc(0,0,r,0,math.pi),c.close_path())
    P(150); cor(c,INK); c.set_line_width(20); c.stroke(); P(150); cor(c,VC); c.fill(); P(134); cor(c,CM_); c.fill(); P(120); cor(c,VM); c.fill()
    [elip(c,a,b,7,11,INK,0,.2*k) for k,(a,b) in enumerate(((-70,34),(-24,54),(28,40),(74,30),(0,92),(-44,84),(50,82)))]
    if mord: [elip(c,a,b,34,34,(0,0,0),0) if 0 else (c.set_operator(cairo.OPERATOR_DEST_OUT),elip(c,a,b,34,34,(0,0,0),0),c.set_operator(cairo.OPERATOR_OVER)) for a,b in((-34,-8),(18,-14))]
    c.restore()
def melancia(c,x,y,e): c.save(); c.translate(x,y); c.scale(e,e); elip(c,0,0,190,150,VC,11); [risco(c,[(-150+k*60,-90+abs(k-2.5)*18),(-162+k*66,0),(-150+k*60,90-abs(k-2.5)*18)],16,(30,100,64)) for k in range(6)]; elip(c,0,-6,150,118,CM_,8); elip(c,0,-6,132,102,VM,0); [elip(c,math.cos(a)*r,-6+math.sin(a)*r*.75,7,11,INK,0,a) for a,r in((.4,80),(1.5,60),(2.6,84),(3.6,56),(4.6,78),(5.6,52),(0,20))]; c.restore()
def folha(c,x,y,g,e=1.,q=(92,186,90)): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); forma(c,[(0,0),(26,-22),(70,-24),(104,0),(70,24),(26,22)],q,8,.18); risco(c,[(6,0),(84,0)],5,(50,130,64)); c.restore()
def arvore(c,k,t):   # nasce da cabeca do menino; k 0..1+
    if k<.03: return
    B_=[([(0,-430),(6,-500),(-6,-590)],34),([(0,-520),(-110,-560),(-210,-600)],24),([(0,-530),(110,-570),(214,-590)],24),([(-180,-220),(-280,-250),(-350,-330)],24),([(180,-220),(270,-240),(330,-300)],24)]
    for P,l in B_: q=[(P[0][0]+(x-P[0][0])*min(1.06,k),P[0][1]+(y-P[0][1])*min(1.06,k)) for x,y in P]; tubo(c,q,l,(140,92,66),8)
    r=np.random.default_rng(3)
    for x,y in((-6,-600),(-210,-606),(214,-596),(-120,-590),(120,-590),(-350,-336),(330,-306)):
        for j in range(5): a=r.uniform(0,6.28); folha(c,x*min(1.04,k)+math.cos(a)*20,(-430+(y+430)*min(1.04,k)) if y<-430 else -220+(y+220)*min(1.04,k),a+.10*math.sin(t*5+j),.86*min(1.1,k),((92,186,90),(120,206,100),(70,160,80))[j%3])
    if k>.8: [(risco(c,[(x,y),(x,y+30)],7,(60,120,60)),elip(c,x,y+62+4*math.sin(t*4+x),42,36,VC,8),[risco(c,[(x+u,y+34),(x+u*1.3,y+62),(x+u,y+90)],6,(30,100,64)) for u in(-18,0,18)]) for x,y in((-196,-590),(200,-580))]
def passaro(c,x,y,t): c.save(); c.translate(x,y-6*abs(math.sin(t*8))); elip(c,0,0,34,30,(255,206,70),8); elip(c,-26,-26,24,22,(255,206,70),8); elip(c,-32,-30,5,6,INK,0); forma(c,[(-46,-26),(-68,-18),(-46,-12)],(240,130,50),6,.02); folha(c,6,-2,.4+.5*math.sin(t*14),.46,(240,170,40)); c.restore()
def guri(c,t,olhar=(.8,-.2),boca='medo',incha=0.,suor=1.,mao=True,explica=0.,R=(255,190,64)):
    if mao: tubo(c,[(-122,80),(-240,190),(-230,30)],74,R); tubo(c,[(-236,60),(-196,-40)],50,PN); 
    else: h=(-262,60-120*explica+16*math.sin(t*8)); tubo(c,[(-122,80),(-216,170),h],74,R); mao_punho(c,h[0]-6,h[1]-26,38,PN)
    forma(c,[(-78,0),(78,0),(156,44),(196,190+0),(206+20*incha,330),(196,560),(-196,560),(-206-20*incha,330),(-196,190),(-156,44)],R,10,.13,lambda c:(cor(c,mc(R,INK,.22)),c.rectangle(110,-20,240,700),c.fill(),ret(c,-230,210,460,30,0,(255,255,255),0),ret(c,-230,262,460,14,0,(255,255,255),0)))
    if incha>.05: elip(c,0,300,120+34*incha,104+30*incha,(255,204,96),8); [risco(c,[(-60+k*40,262+20*(k%2)),(-44+k*40,300),(-60+k*40,334)],7,(214,140,40)) for k in range(4)]
    if mao: tubo(c,[(122,80),(232,220),(120,320)],74,R); mao_punho(c,96,322,42,PN)
    else: h=(262,60-120*explica+16*math.sin(t*8+2)); tubo(c,[(122,80),(216,170),h],74,R); mao_punho(c,h[0]+6,h[1]-26,38,PN)
    tubo(c,[(0,20),(0,-52)],84,PN,10); risco(c,[(-72,4),(0,40),(72,4)],22,INK); risco(c,[(-72,4),(0,38),(72,4)],10,(255,255,255)); cabeca(c,t,olhar,17,boca,False,suor)
    if mao: fatia(c,-168,-66,.80,-.5,1); mao_punho(c,-190,-40,40,PN)
def mae_q(c,t,modo='aponta',boca='grita',olhar=(.85,.3),brava=1.):   # espelhada: olha para a esquerda; vestido verde
    c.save(); c.scale(-1,1); global_=None; mae(c,t,0.,boca,olhar,False,False,brava,0.,False,modo!='braco'); 
    if modo=='aponta': o=(236,150); tubo(c,[(112,76),(206,120),o],66,(236,88,140)); d=10*math.sin(t*16)*(t<1.4); tubo(c,[o,(338+d,214)],46,PM); mao_punho(c,346+d,218,36,PM); tubo(c,[(356+d,214),(412+d,236)],22,PM,8)
    else: tubo(c,[(112,76),(176,190),(0,236)],66,(236,88,140)); tubo(c,[(60,222),(-70,196)],46,PM); tubo(c,[(-112,76),(-176,196),(-10,206)],66,(236,88,140)); tubo(c,[(-60,204),(74,250)],46,PM); mao_punho(c,86,252,34,PM)
    c.restore()
def _quintal():
    s,c=S(); c.rectangle(0,0,W,1300); c.set_source(grad(0,300,0,1200,(0,(120,206,246)),(1,(226,246,250)))); c.fill(); elip(c,150,560,90,90,(255,236,130),0); elip(c,150,560,130,130,(255,240,160,.4),0)
    [([elip(c,x+a,y+b,r,r*.8,(255,255,255),0) for a,b,r in((-60,10,46),(0,-14,62),(64,8,48))]) for x,y in((560,520),(960,620))]; c.rectangle(0,900,W,420); cor(c,(244,196,150)); c.fill()
    for j in range(5):
        for k in range(8): ret(c,k*150-(75 if j%2 else 0),900+j*84,150,84,3,None,5)
    risco(c,[(0,900),(W,900)],14); risco(c,[(-10,700),(540,742),(W+10,690)],6,(90,90,120))
    for x,y,q in((90,706,(240,110,120)),(300,724,(110,160,240)),(900,712,(255,214,100))): forma(c,[(x-60,y),(x+60,y+4),(x+92,y+50),(x+58,y+66),(x+54,y+170),(x-54,y+168),(x-58,y+62),(x-92,y+44)],q,8,.05); [ret(c,x+u-7,y-16,14,30,3,(214,160,110),5) for u in(-46,46)]
    c.rectangle(0,1300,W,700); c.set_source(grad(0,1300,0,1920,(0,(140,204,104)),(1,(70,140,74)))); c.fill(); risco(c,[(0,1300),(W,1300)],12); return A(s)
QUI=_quintal()
def _mesa():
    s,c=S(); ret(c,-40,1462,1160,70,10,(250,250,250),12); ret(c,-40,1520,1160,460,0,(250,250,250),10); [(cor(c,(232,72,84,.42)),c.rectangle(k*120,1532,60,420),c.fill()) for k in range(9)]; [(cor(c,(232,72,84,.42)),c.rectangle(0,1532+k*120,W,60),c.fill()) for k in range(4)]; melancia(c,196,1404,.86); fatia(c,520,1452,.62,0); fatia(c,930,1448,.7,.1); [elip(c,x,y,8,12,INK,0,.6) for x,y in((640,1482),(700,1494),(420,1488),(780,1478))]; return A(s)
MESA=_mesa()
def broto(c,x,y,e,t,cara=True,ol=(0,0)):   # ervilha que brotou
    if e<.02: return
    c.save(); c.translate(x,y); c.scale(e,e); g=.10*math.sin(t*3); tubo(c,[(0,-40),(10+30*g,-110),(-4+60*g,-170)],16,(120,200,96),7); folha(c,-4+60*g,-172,-.5+g,.80); folha(c,-4+60*g,-172,-2.6+g,.80); [risco(c,[(u,46),(u*1.6+6*math.sin(t*4+u),86),(u*1.3,116)],8,(236,226,190)) for u in(-22,4,26)]; elip(c,0,0,60,56,(134,208,92),10); elip(c,-20,-24,16,9,(206,244,160),0,-.5)
    if cara: [olho(c,s*20,-4,15,17,*ol,7,0,6) for s in(-1,1)]; risco(c,[(-14,22),(0,30),(14,22)],7)
    c.restore()
def _raiox():
    s,c=S(); c.rectangle(0,0,W,H); cor(c,(20,28,58)); c.fill(); ret(c,70,250,940,1180,30,(12,20,44),16); ret(c,96,276,888,1128,20,rgrad(540,820,760,(0,(44,92,150)),(1,(14,34,76))),0)
    B_=(196,232,250); el=lambda *a,**k:elip(c,*a,**k); [tubo(c,[(540,430+k*74),(540,470+k*74)],54,B_,0) for k in range(12)]; tubo(c,[(540,470),(330,440),(190,500)],30,B_,0); tubo(c,[(540,470),(750,440),(890,500)],30,B_,0)
    for k in range(7):
        y=560+k*92; w=250+38*math.sin(k*.55)
        for s_ in(-1,1): risco(c,[(540+s_*24,y),(540+s_*w*.7,y-46),(540+s_*w*1.18,y+18),(540+s_*w*1.02,y+96),(540+s_*w*.42,y+122)],20,(196,232,250,.78))
    [forma(c,[(540+s_*60,600),(540+s_*150,560),(540+s_*262,760),(540+s_*280,1080),(540+s_*150,1130),(540+s_*66,1040)],(120,190,236,.30),0) for s_ in(-1,1)]; elip(c,540,350,110,90,(196,232,250,.55),0); return A(s)
RX=_raiox()
def velho(c,t,boca='tosse',feliz=0.,med=False,bracos=True):   # paciente de 75 anos (ou medico, com med)
    R=(120,170,220) if not med else (246,248,255); P=(244,198,164) if not med else (176,116,80)
    if bracos and not feliz: [(tubo(c,[(s*126,80),(s*214,240),(s*(196 if boca!='tosse' or s>0 else 90),400 if boca!='tosse' or s>0 else 150)],70,R),mao_punho(c,s*(196 if boca!='tosse' or s>0 else 80),420 if boca!='tosse' or s>0 else 120,40,P)) for s in(-1,1)]
    forma(c,[(-74,-4),(74,-4),(150,40),(186,190),(196,620),(-196,620),(-186,190),(-150,40)],R,10,.13,lambda c:(cor(c,mc(R,INK,.22)),c.rectangle(104,-20,240,800),c.fill(),*([elip(c,0,120+k*110,10,10,(255,255,255),5) for k in range(4)] if not med else [forma(c,[(-60,-20),(0,170),(60,-20)],(110,190,220),8,.05)])))
    tubo(c,[(0,20),(0,-44)],80,P,10); c.save(); c.translate((6*math.sin(t*52) if boca=='tosse' else 0),(8*abs(math.sin(t*13)) if boca=='tosse' else 0)); [elip(c,s*138,-176,26,36,P,10) for s in(-1,1)]; [elip(c,s*132,-232,42,54,(236,236,244) if not med else (40,30,44),9) for s in(-1,1)]
    forma(c,[(-124,-250),(-70,-322),(0,-336),(70,-322),(124,-250),(136,-160),(96,-52),(0,-14),(-96,-52),(-136,-160)],P,10,.17,lambda c:(cor(c,(240,104,110),.55),c.new_path(),c.arc(-84,-112,28,0,7),c.fill(),c.new_path(),c.arc(84,-112,28,0,7),c.fill()))
    if med: forma(c,[(-134,-222),(-110,-318),(0,-360),(110,-318),(134,-222),(70,-284),(-70,-284)],(40,30,44),9,.16); risco(c,[(-120,-268),(120,-268)],14,(150,150,170)); elip(c,0,-282,34,34,(230,240,250),8)
    fe=boca=='tosse'; [(olho(c,s*54,-184,36,40,0,.1,13,1 if fe else 0),risco(c,[(s*92,-242),(s*54,-256-(8 if feliz else 0)),(s*18,-240+(14 if fe else 0))],16,(236,236,244) if not med else (40,30,44))) for s in(-1,1)]; risco(c,[(-10,-146),(10,-122),(-8,-112)],9)
    if not med: forma(c,[(-70,-96),(0,-116),(70,-96),(56,-70),(0,-84),(-56,-70)],(236,236,244),8,.16)
    if boca=='tosse': elip(c,0,-54,24,20,(120,20,48),8)
    elif boca=='o': elip(c,0,-64,30,40,(120,20,48),9)
    else: forma(c,[(-40,-72),(0,-64),(40,-72),(24,-38),(-24,-38)],(255,255,255),8,.16)
    c.restore()
    if feliz: [(tubo(c,[(s*126,80),(s*246,170),(s*236,10)],70,R),mao_punho(c,s*232,-24,46,P)) for s in(-1,1)]
def lata(c,x,y,e,g=0.): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); ret(c,-62,-80,124,160,14,(206,214,228),10); ret(c,-62,-50,124,100,0,(76,170,96),8); [elip(c,u,v,15,15,(150,220,110),6) for u,v in((-24,-6),(8,-16),(26,12),(-8,18))]; elip(c,0,-80,62,16,(232,238,248),8); c.restore()

def _barriga():   # estomago por dentro
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(rgrad(540,820,1150,(0,(236,120,130)),(1,(120,34,66)))); c.fill(); [risco(c,[(-40,y),(260,y+70*math.sin(k)),(560,y-40),(860,y+60*math.cos(k)),(1120,y)],30,(196,76,96,.55)) for k,y in enumerate(range(180,1100,130))]
    [risco(c,[(x,-20),(x+40*sg,200),(x+10*sg,420)],90,(150,48,78)) for x,sg in((420,-1),(660,1))]; return A(s)
BARR=_barriga()
def acido(c,t):
    P=[(-40,1180)]+[(x,1180+20*math.sin(t*3+x*.012)) for x in range(0,1101,110)]+[(1130,1180),(1130,1980),(-40,1980)]; forma(c,P,grad(0,1180,0,1920,(0,(206,236,84)),(1,(120,180,40))),12,.12); [elip(c,(k*137+30*math.sin(t+k))%W,1930-((t*150+k*97)%700),10+k%4*6,10+k%4*6,(236,250,160),6) for k in range(16)]
def semente(c,x,y,e,t,boia=True,ol=(0,-.6),boca='medo'):
    c.save(); c.translate(x,y+10*math.sin(t*3+x)); c.rotate(.10*math.sin(t*2.4+x)); c.scale(e,e); forma(c,[(0,-120),(52,-50),(64,40),(0,96),(-64,40),(-52,-50)],(58,42,54),10,.2); elip(c,-24,-50,10,18,(130,110,130),0,.4); [olho(c,s*24,-8,20,24,*ol,9,0,7) for s in(-1,1)]
    if boca=='medo': risco(c,[(-22,44),(-8,34),(6,46),(22,36)],8,(255,255,255))
    else: risco(c,[(-20,36),(0,50),(20,36)],8,(255,255,255))
    if boia: elip(c,0,74,112,40,(255,255,255),10); [ (c.new_path(),c.save(),c.translate(0,74),c.scale(112,40),c.arc(0,0,1,k*1.257,k*1.257+.63),c.restore(),cor(c,(240,90,90)),c.set_line_width(26),c.stroke()) for k in range(5)]; elip(c,0,66,66,20,(206,236,84),8)
    c.restore()
def _porta_wc():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,H,(0,(150,214,226)),(1,(96,160,190)))); c.fill()
    for y in range(0,1500,120):
        for x in range(0,W,120): ret(c,x+4,y+4,112,112,6,(255,255,255,.20),0)
    c.rectangle(0,1500,W,420); cor(c,(226,214,206)); c.fill(); risco(c,[(0,1500),(W,1500)],12); ret(c,250,430,580,1080,10,(120,74,60),14); ret(c,284,466,512,1040,8,(214,146,100),9); ret(c,340,1010,400,420,8,None,8); elip(c,744,980,24,24,(255,206,80),8); return A(s)
WC=_porta_wc()
