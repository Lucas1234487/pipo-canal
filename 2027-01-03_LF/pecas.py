# objetos e bichos do longo das vagas
from cap1 import *
_tx={}
def tt(tx,z,q=(255,255,255),b=12,slab=False,qb=INK):   # texto com contorno, guardado
    k=(tx,z,q,b,slab,qb)
    if k not in _tx: _tx[k]=letra(tx,fonte(SLAB,z) if slab else mont(900,z),q,b,qb)
    return _tx[k]
_tg={}; _SL=os.environ.get('SEM_LEG'); LUGAR={'INGLATERRA, ANOS 1100','INGLATERRA, SÉCULO 18','LATIM','DIZEM'}      # no corte em pe estas etiquetas do alto ficam cortadas: some
def tg(tx,q=(214,60,66),z=48,qt=(255,255,255)):
    if _SL and tx in LUGAR: return np.zeros((8,8,4),np.uint8)
    k=(tx,q,z,qt)
    if k not in _tg: _tg[k]=tag(tx,q,z,qt)
    return _tg[k]
_ba={}
def bl(LI,z=46,q=(255,255,255),qt=INK,rabo=1):
    k=(tuple(LI),z,q,qt,rabo)
    if k not in _ba: _ba[k]=balao(LI,z,q,qt,rabo)
    return _ba[k]
def pop(im,l,x,y,t,t0,e=1.,g=0.,f=14,k=8): return cola(im,l,x,y,e*mola(t,t0,f,k),g) if t>t0 else im
def bate_(im,l,x,y,t,t0,e=1.,g=-10): return cola(im,l,x,y,e*(1+1.2*max(0,1-(t-t0)/.10)),g) if t>=t0 else im      # carimbo que cai
_cb={}
def cb(tx,q=(214,40,50),z=110):
    if (tx,q,z) not in _cb: _cb[tx,q,z]=carimbo(tx,q,z)
    return _cb[tx,q,z]
def xis(im,x,y,t,t0,e=1.): return cola(im,XIS,x,y,e*mola(t,t0,18,9),0) if t>=t0 else im
def certo(im,x,y,t,t0,e=1.): return cola(im,CHK,x,y,e*mola(t,t0,16,8),0) if t>=t0 else im
def raios(q1,q2,x=960,y=540): return luzes(x,y,q1,q2)
_ray={}
def fundo(q,cl=.55,x=960,y=540):
    k=(q,cl,x,y)
    if k not in _ray: _ray[k]=luzes(x,y,mc(q,(255,255,255),cl),q)
    return _ray[k].copy()
def cao(c,t,q=(214,150,84),corre=1.,assusta=0.,bico=0):   # vira-lata de lado, olhando para a direita. origem = barriga
    f=t*17*corre; tubo(c,[(-104,-40),(-150,-96-10*math.sin(t*14)),(-128,-140-14*math.sin(t*14))],22,q,9)
    for k,(x,s) in enumerate(((-74,1),(-46,-1),(70,1),(98,-1))): a=38*math.sin(f+(0 if s>0 else math.pi)+(k>1)*.9)*(corre>0); tubo(c,[(x,30),(x+a*.5,78),(x+a,122-10*abs(math.sin(f))*(corre>0))],26,mc(q,INK,.12 if s<0 else 0),9)
    forma(c,[(-120,-46),(-40,-66),(70,-70),(120,-34),(118,30),(60,52),(-60,50),(-122,28)],q,10,.16,lambda c:(cor(c,mc(q,(255,246,226),.55)),c.new_path(),c.arc(0,72,64,0,7),c.fill()))
    c.save(); c.translate(134,-86); c.rotate(-.06+.05*math.sin(t*9)); forma(c,[(-62,-40),(-20,-70),(36,-62),(62,-30),(116,-14),(120,16),(60,34),(-10,40),(-60,14)],q,10,.17,lambda c:(cor(c,mc(q,(255,246,226),.6)),c.new_path(),c.arc(92,20,48,0,7),c.fill())); elip(c,116,-10,15,12,INK,0); olho(c,16,-26,20,24,.5,-.1 if not assusta else -.5,8); forma(c,[(-48,-52),(-84,-46),(-104,18),(-78,46),(-46,6)] if not assusta else [(-40,-58),(-70,-110),(-96,-150),(-84,-80),(-58,-30)],mc(q,INK,.28),9,.17)
    if assusta: forma(c,[(52,22),(96,18),(88,46),(62,48)],(120,20,48),7,.14)
    elif bico: ret(c,46,20,70,18,8,(250,244,226),7); [elip(c,x,y,13,13,(250,244,226),7) for x in(44,118) for y in(20,38)]
    else: tubo(c,[(80,24),(88,50+6*math.sin(t*20))],20,(244,110,130),7)
    c.restore(); risco(c,[(94,-30),(118,2)],20,INK); risco(c,[(94,-30),(118,2)],10,(214,60,70))
def preguica(c,t,oc=0.):   # bicho-preguica pendurado (vara passa em y=0)
    q=(168,132,100); q2=(120,90,70); b=.06*math.sin(t*1.4); c.save(); c.rotate(b)
    for s in(-1,1): tubo(c,[(s*150,6),(s*120,110),(s*70,190)],52,q,10); [tubo(c,[(s*150-22+k*20,20),(s*150-20+k*20,-24)],11,(240,232,210),6) for k in range(3)]
    forma(c,[(-120,150),(0,120),(120,150),(140,260),(80,340),(-80,340),(-140,260)],q,11,.17,lambda c:(cor(c,q2),c.new_path(),c.arc(120,330,120,0,7),c.fill())); forma(c,[(-104,170),(0,130),(104,170),(116,250),(60,318),(-60,318),(-116,250)],(236,214,180),10,.17)
    for s in(-1,1): forma(c,[(s*24,208),(s*70,196),(s*104,226),(s*92,252),(s*40,244)],q2,0,.17); (risco(c,[(s*78,224),(s*54,236),(s*34,226)],9) if oc<.5 else olho(c,s*56,226,24,26,0,-.3,10))
    forma(c,[(-26,250),(26,250),(16,276),(-16,276)],INK,0,.16); risco(c,[(-34,284),(0,300),(34,284)],8) if oc<.5 else elip(c,0,294,14,17,(120,20,48),7); c.restore()
def fantasma(c,t,q=(240,246,255)):   # fantasminha simpatico
    P=[(-120,240+14*math.sin(t*4)),(-130,40),(-92,-90),(0,-140),(92,-90),(130,40),(120,240+14*math.sin(t*4+1)),(70,200+14*math.sin(t*4+2)),(24,244+14*math.sin(t*4+3)),(-24,200+14*math.sin(t*4+4)),(-70,240+14*math.sin(t*4+5))]; forma(c,P,q,11,.15,lambda c:(cor(c,(190,206,240)),c.rectangle(58,-160,120,460),c.fill())); [elip(c,s*40,-30,17,24,INK,0) for s in(-1,1)]; [elip(c,s*40-5,-38,6,7,BR,0) for s in(-1,1)]; [elip(c,s*70,6,18,12,(250,170,180),0) for s in(-1,1)]; risco(c,[(-24,12),(0,26),(24,12)],8)
def lapide(c,L=('R.I.P.',),q=(150,150,176)): forma(c,[(-150,300),(-150,-60),(-110,-160),(0,-206),(110,-160),(150,-60),(150,300)],q,12,.10,lambda c:(cor(c,mc(q,INK,.2)),c.rectangle(84,-240,120,600),c.fill())); [risco(c,[(-96,y),(-60,y+30),(-80,y+56)],6,mc(q,INK,.35)) for y in(150,)]; forma(c,[(-210,310),(-150,270),(0,286),(150,270),(210,310)],(74,120,84),10,.14)
def ampulheta(c,u=.5,e=1.,q=(170,112,70)):   # u = quanto ja caiu
    c.save(); c.scale(e,e); [ret(c,-86,y,172,26,8,q,9) for y in(-150,124)]; [risco(c,[(x,-126),(x,126)],14,INK) for x in(-74,74)]; [risco(c,[(x,-126),(x,126)],6,q) for x in(-74,74)]
    P=[(-60,-122),(60,-122),(52,-56),(9,0),(52,56),(60,122),(-60,122),(-52,56),(-9,0),(-52,-56)]; forma(c,P,(224,240,250),9,.10,lambda c:(cor(c,(244,190,90)),c.rectangle(-70,-122+100*u,140,122-100*u),c.fill(),cor(c,(224,240,250)),c.rectangle(-70,-2,140,140),c.fill(),forma(c,[(-70,130),(-60,122-70*u),(0,112-96*u),(60,122-70*u),(70,130)],(244,190,90),0,.14),risco(c,[(0,-4),(0,110)],5,(244,190,90)) if u<1 else None)); c.restore()
def veludo(c,aberta=0.,q=(196,40,70)):   # a cadeira do rei, com o penico dentro
    ret(c,-190,-360,380,420,30,q,13); [elip(c,x,y,10,10,OURO,5) for x in(-120,-40,40,120) for y in(-300,-210,-120)]; [risco(c,[(x,y),(x+40,y+45),(x,y+90)],5,mc(q,INK,.25)) for x in(-120,-40,40) for y in(-300,-210)]; ret(c,-214,-380,428,34,14,(150,96,56),10); [elip(c,s*200,-384,26,26,OURO,9) for s in(-1,1)]
    for s in(-1,1): ret(c,s*230-34,-90,68,40,14,q,10); ret(c,s*230-20,-54,40,290,6,(150,96,56),10)
    ret(c,-214,40,428,200,10,(150,96,56),12); ret(c,-190,20,380,44,14,q,10); elip(c,0,42,96,18,(60,30,50),8)
    if aberta>0: c.save(); c.new_path(); c.arc(0,146,92*aberta,0,7); c.clip(); cor(c,(60,34,52)); c.paint(); penico(c,0,150,.9); c.restore(); c.new_path(); c.arc(0,146,92*aberta,0,7); cor(c,INK); c.set_line_width(12); c.stroke()
    for k in range(9): risco(c,[(-196+k*49,240),(-196+k*49,268)],9,OURO)
def penico(c,x,y,e): c.save(); c.translate(x,y); c.scale(e,e); tubo(c,[(64,-10),(104,-4),(92,38),(58,36)],15,(240,240,250),7); forma(c,[(-78,-26),(78,-26),(64,44),(0,58),(-64,44)],(240,240,250),9,.15,lambda c:(cor(c,(196,200,226)),c.rectangle(26,-40,80,120),c.fill())); ret(c,-88,-40,176,24,12,(240,240,250),9); [flor(c,-24+k*36,10,9,(90,130,210),(250,214,120)) for k in(0,1)]; c.restore()
def jarra(c,q=(214,222,240)): tubo(c,[(56,-50),(108,-40),(96,40),(52,52)],20,q,9); forma(c,[(-40,-110),(46,-110),(38,-60),(76,20),(54,92),(-54,92),(-76,20),(-38,-60)],q,10,.16,lambda c:(cor(c,mc(q,INK,.2)),c.rectangle(22,-120,80,240),c.fill())); forma(c,[(-44,-112),(-72,-128),(46,-112)],q,8,.1)
def toalha(c,q=(250,244,236)): forma(c,[(-90,-14),(90,-14),(84,150),(-84,150)],q,9,.05,lambda c:[(cor(c,(214,60,84)),c.rectangle(-100,y,220,12),c.fill()) for y in(104,126)])
def livro(c,ab=1.,q=(130,70,54)):   # livro aberto grande, paginas em x -430..430
    ret(c,-460,-290,920,600,24,q,13); [ (ret(c,min(s*10,s*432),-268,422,556,10,PAPEL,8),[risco(c,[(s*432-s*10*k,-262),(s*432-s*10*k,282)],3,(206,190,150)) for k in(1,2,3)]) for s in(-1,1)]; risco(c,[(0,-272),(0,292)],12,(190,170,130)); risco(c,[(0,-272),(0,292)],4)
def bau(c,ab=1.,ouro=1.):
    if ab>0: forma(c,[(-196,-60),(-196,-60-150*ab),(-120,-60-206*ab),(120,-60-206*ab),(196,-60-150*ab),(196,-60)],(150,92,56),12,.10); [ret(c,x,-60-190*ab,30,190*ab,0,(200,160,70),7) for x in(-120,90)]
    if ouro>0: [elip(c,-150+k*38,-62-(18+34*math.sin(k*1.3)**2)*ouro,30,30,OURO,8) for k in range(9)]; [elip(c,-120+k*48,-92-(20+26*math.sin(k*2.1)**2)*ouro,28,28,OURO,8) for k in range(6)]
    ret(c,-206,-64,412,220,14,(166,104,64),12); [ret(c,x,-64,30,220,0,(200,160,70),8) for x in(-130,100)]; ret(c,-34,-40,68,72,10,(200,160,70),9); elip(c,0,-12,10,10,INK,0); risco(c,[(0,-12),(0,14)],9)
def cerveja(c,e=1.,t=0.): c.save(); c.scale(e,e); tubo(c,[(62,-50),(116,-40),(108,40),(60,50)],22,(150,96,56),9); ret(c,-66,-80,132,170,12,(170,112,66),10); [risco(c,[(x,-70),(x,84)],5,(120,76,50)) for x in(-30,10,42)]; [ret(c,-72,y,144,18,4,(200,170,90),6) for y in(-50,56)]; [elip(c,x,-86+4*math.sin(t*5+x),30,24,(255,252,240),8) for x in(-44,0,44)]; [elip(c,x,-84+4*math.sin(t*5+x),25,19,(255,252,240),0) for x in(-44,0,44)]; c.restore()
def tesoura(c,ab=.3): [(c.save(),c.rotate(s*ab),forma(c,[(-10,20),(-14,-150),(0,-176),(14,-150),(10,20)],(196,206,226),9,.05),c.restore(),c.save(),c.rotate(s*ab),elip(c,s*20,66,34,44,None,20),elip(c,s*20,66,34,44,None,9,0),c.new_path(),c.save(),c.translate(s*20,66),c.scale(34,44),c.arc(0,0,1,0,7),c.restore(),cor(c,(214,60,70)),c.set_line_width(11),c.stroke(),c.restore()) for s in(-1,1)]; elip(c,0,4,10,10,INK,0)
def navalha(c): c.save(); c.rotate(-.5); ret(c,-14,0,28,170,12,(120,70,56),9); forma(c,[(-14,6),(-22,-150),(10,-166),(34,-150),(30,4)],(206,216,234),9,.05); elip(c,0,10,8,8,OURO,5); c.restore()
def cortador(c): ret(c,-30,-20,60,170,18,(196,206,226),10); forma(c,[(-34,-20),(-24,-84),(24,-84),(34,-20)],(214,222,238),9,.12); c.save(); c.translate(0,-20); c.rotate(.24); ret(c,-20,-20,40,170,14,(170,180,206),9); c.restore()
def astronauta(c,t,olhar=(0,0),boca='sorriso'):
    q=(240,244,252); q2=(196,204,226); [ (tubo(c,[(s*56,300),(s*62,480)],92,q,11),ret(c,s*62-54,470,108,64,18,q2,10)) for s in(-1,1)]; ret(c,-150,-10,300,330,46,q,12); ret(c,-70,90,140,110,12,q2,9); [elip(c,x,126,12,12,w,6) for x,w in((-36,(214,60,66)),(0,OURO),(36,(70,160,210)))]; ret(c,-46,152,92,26,6,(60,70,110),6)
    [(tubo(c,[(s*146,50),(s*220,150),(s*190,240)],78,q,11),elip(c,s*186,262,40,36,q2,9)) for s in(-1,1)]; elip(c,0,-130,158,150,q,12); elip(c,0,-126,120,110,(150,200,236),10); c.save(); c.translate(0,-8); c.scale(.66,.66); [olho(c,s*52,-190,39,44,*olhar,13) for s in(-1,1)]; boca_(c,boca,-96,t); c.restore(); risco(c,[(-84,-170),(-56,-206)],13,(255,255,255,.85))
def terra_(c,r): elip(c,0,0,r,r,(66,140,214),12); c.save(); c.new_path(); c.arc(0,0,r-6,0,7); c.clip(); [forma(c,[(x*r,y*r) for x,y in P],(92,184,104),0,.17) for P in(((-.7,-.6),(-.1,-.8),(.1,-.4),(-.3,-.1),(-.6,-.2)),((.2,-.1),(.7,-.3),(.9,.2),(.5,.6),(.2,.3)),((-.6,.3),(-.2,.2),(-.1,.7),(-.5,.9)))]; c.restore()
def robo(c,t,q=(150,170,210)): risco(c,[(0,-300),(0,-346)],10,INK); elip(c,0,-352,16,16,(214,70,80),7); ret(c,-110,-300,220,190,36,q,11); ret(c,-84,-270,168,110,20,(40,44,76),8); [elip(c,s*36,-216+4*math.sin(t*3),16,20,(120,240,220),0) for s in(-1,1)]; ret(c,-26,-112,52,40,4,mc(q,INK,.25),8); ret(c,-120,-76,240,230,30,q,11); [tubo(c,[(s*122,-30),(s*180,60),(s*150,130)],34,mc(q,INK,.18),9) for s in(-1,1)]; elip(c,0,190,110,40,mc(q,INK,.3),10); elip(c,0,40,30,30,(250,214,90),8)
def coracao(c,e=1.,q=(236,70,96)): forma(c,[(0,44*e),(-52*e,-6*e),(-44*e,-44*e),(-16*e,-44*e),(0,-22*e),(16*e,-44*e),(44*e,-44*e),(52*e,-6*e)],q,8,.16)
def pao(c,e=1.): c.save(); c.scale(e,e); forma(c,[(-150,60),(-160,-10),(-90,-70),(90,-70),(160,-10),(150,60),(0,76)],(214,146,78),11,.16,lambda c:(cor(c,(176,108,56)),c.new_path(),c.arc(0,120,150,0,7),c.fill() if 0 else None)); [risco(c,[(x-24,-34),(x+20,16)],13,(246,206,140)) for x in(-76,0,76)]; c.restore()
def balanca(c,g=0.): tubo(c,[(0,230),(0,-150)],26,(190,150,70),10); ret(c,-110,220,220,36,12,(190,150,70),10); c.save(); c.translate(0,-150); c.rotate(g); tubo(c,[(-300,0),(300,0)],20,(190,150,70),9,.0); elip(c,0,0,24,24,OURO,9); c.restore(); return [(-300*math.cos(g),-150-300*math.sin(g)),(300*math.cos(g),-150+300*math.sin(g))]
def prato(c,x,y): [risco(c,[(x,y),(x+s*90,y+150)],6) for s in(-1,1)]; forma(c,[(x-110,y+150),(x+110,y+150),(x+66,y+190),(x-66,y+190)],(214,176,90),9,.14)
def nuvem_briga(c,t,r=1.): [elip(c,x*r,y*r,s*r*(1+.06*math.sin(t*17+k)),s*r*(1+.06*math.sin(t*19+k)),INK,20) for k,(x,y,s) in enumerate(NB_)]; [elip(c,x*r,y*r,s*r*(1+.06*math.sin(t*17+k)),s*r*(1+.06*math.sin(t*19+k)),(232,222,214),0) for k,(x,y,s) in enumerate(NB_)]; [risco(c,[(x*r+s*.5*r*math.cos(a),y*r+s*.5*r*math.sin(a)) for a in np.linspace(3.6,5.2,5)],9,(196,184,184)) for x,y,s in NB_]
NB_=[(-250,40,130),(-130,-90,140),(40,-130,150),(200,-60,140),(270,70,120),(120,140,140),(-60,150,140),(-190,130,120),(0,10,190)]
def selo(c,x,y,r,q=(196,40,56)): forma(c,[(x+math.cos(i*math.pi/8)*(r if i%2 else r*.84),y+math.sin(i*math.pi/8)*(r if i%2 else r*.84)) for i in range(16)],q,8,.1); elip(c,x,y,r*.55,r*.55,mc(q,INK,.2),0)
def folha_doc(w,h,q=PAPEL,sem=2,rolo=0):
    s,c=papel(w,h,q,sem); return s,c
