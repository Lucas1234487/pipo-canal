# pecas do short de Cuba: quarto no escuro, porto, mapa, cadeira, cedula, grade, malecon, navio, predio, tribunas, congresso, multidao
import os,sys,json; P2=os.path.dirname(os.path.abspath(__file__)); F2=os.path.dirname(P2)
sys.path[:0]=[P2,F2+'/2027-01-03_LF',F2+'/2027-01-11_SA',F2+'/2027-01-09_SA']
from gente import *
P2=os.path.dirname(os.path.abspath(__file__)); F2=os.path.dirname(P2)      # o import acima traz outro P2
AMA=(255,226,120); VERM_,AZUL_,VERDE_=(206,40,52),(38,70,150),(34,130,84); AZC,VEC=(0,48,140),(207,28,48); FOGO=(255,150,60); CERA=(255,196,112)
# ---------- luz
_yy,_xx=np.mgrid[0:480,0:270].astype(np.float32)*4+2
def _mapa(amb,L):
    m=np.empty((480,270,3),np.float32); m[:]=amb[::-1]
    for x,y,r,q,k in L:
        if k>.01: m+=np.exp(-((_xx-x)**2+(_yy-y)**2)/(2*r*r))[...,None]*(np.array(q[::-1],np.float32)*k)
    return cv2.resize(np.clip(m,0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_LINEAR)
def acende(im,amb,L=()): return cv2.multiply(im,_mapa(amb,L),scale=1/255.)
def soma(im,L): return cv2.add(im,_mapa((0,0,0),L)) if L else im
def treme_v(t): return 1+.10*math.sin(t*23)+.07*math.sin(t*37+1)      # chama viva
# ---------- texto e bandeiras
def esc_(c,tx,x,y,z,q=INK): c.select_font_face('Montserrat',0,1); c.set_font_size(z); e=c.text_extents(tx); cor(c,q); c.move_to(x-e.width/2-e.x_bearing,y-e.height/2-e.y_bearing); c.show_text(tx); c.new_path()
def balao(L,z=62,q=(255,255,255),qt=INK,rabo=1):
    P=[letra(l,mont(900,z),qt) for l in L]; w=max(p.shape[1] for p in P)+90; h=sum(int(z*1.2) for _ in P)+76; s,c=S(w+20,h+90); forma(c,[(w*.5+rabo*w*.12,h-10),(w*.5+rabo*w*.34,h-10),(w*.5+rabo*w*.36,h+70)],q,11,.02); ret(c,10,8,w,h,38,q,11); a=A(s)
    for i,p in enumerate(P): hh,ww=p.shape[:2]; y=46+int(i*z*1.2)+(int(z*1.2)-hh)//2; x=10+w//2-ww//2; a[y:y+hh,x:x+ww]=poe_l(a[y:y+hh,x:x+ww],p)
    return a
def est5(c,x,y,r,q,b=0): forma(c,[(x+math.sin(i*math.pi/5)*(r if i%2==0 else r*.40),y-math.cos(i*math.pi/5)*(r if i%2==0 else r*.40)) for i in range(10)],q,b,0)
def _o(x,w,t): return .05*w*math.sin(x/w*6-t*7)*(x/w)
def _fx(c,x0,x1,w,y0,y1,q,t,n=10): X=[mix(x0,x1,i/n) for i in range(n+1)]; c.new_path(); [c.line_to(x,y0+_o(x,w,t)) for x in X]; [c.line_to(x,y1+_o(x,w,t)) for x in X[::-1]]; c.close_path(); cor(c,q); c.fill()
def _borda(c,w,h,t,b): X=[w*i/10 for i in range(11)]; c.new_path(); [c.line_to(x,_o(x,w,t)) for x in X]; [c.line_to(x,h+_o(x,w,t)) for x in X[::-1]]; c.close_path(); cor(c,INK); c.set_line_width(b); c.stroke()
def b_cuba(c,x,y,w,h,t,b=9): c.save(); c.translate(x,y); [_fx(c,0,w,w,h*i/5,h*(i+1)/5+1,AZC if i%2==0 else BR,t) for i in range(5)]; c.new_path(); c.move_to(0,0); c.line_to(w*.44,h/2+_o(w*.44,w,t)); c.line_to(0,h); c.close_path(); cor(c,VEC); c.fill(); est5(c,w*.15,h/2,h*.17,BR); _borda(c,w,h,t,b); c.restore()
def b_eua(c,x,y,w,h,t,b=9):
    c.save(); c.translate(x,y); [_fx(c,0,w,w,h*i/9,h*(i+1)/9+1,VEC if i%2==0 else BR,t) for i in range(9)]; _fx(c,0,w*.44,w,0,h*5/9,(40,52,110),t)
    for i in range(4):
        for j in range(5): px=w*(.05+.085*j); est5(c,px,h*(.075+.135*i)+_o(px,w,t),h*.045,BR)
    _borda(c,w,h,t,b); c.restore()
def mastro(c,x,y,alt,f,w,h,t,esp=12): risco(c,[(x,y),(x,y-alt)],esp+12); risco(c,[(x,y),(x,y-alt)],esp,(196,200,214)); f(c,x+4,y-alt+6,w,h,t); elip(c,x,y-alt-6,13,13,OURO,7)
# ---------- vela, copo e gente
def vela(c,x,y,e,t,k=1.,alt=120):
    c.save(); c.translate(x,y); c.scale(e,e); ret(c,-24,-alt,48,alt,8,(248,236,214),8); forma(c,[(-22,-alt+4),(-8,-alt-8),(14,-alt-6),(22,-alt+6),(18,-alt+40),(6,-alt+20),(-12,-alt+34)],(255,250,236),0); risco(c,[(0,-alt-4),(2,-alt-20)],6)
    if k>.03: f=treme_v(t+x); w=6*math.sin(t*9+x); forma(c,[(-20*k,-alt-24),(-25*k,-alt-54*k),(w,-alt-(120*f)*k-8),(25*k,-alt-54*k),(20*k,-alt-24),(0,-alt-12)],(255,146,40),6,.14); forma(c,[(-10*k,-alt-26),(-12*k,-alt-48*k),(w*.6,-alt-(82*f)*k-6),(12*k,-alt-48*k),(10*k,-alt-26)],(255,238,160),0,.14)
    c.restore()
def agua(c,x,y,e,t,A_):   # copo com agua que treme
    c.save(); c.translate(x,y); c.scale(e,e); G=[(-50,-170),(50,-170),(40,0),(-40,0)]; pt=lambda:(c.new_path(),[c.line_to(*q) for q in G],c.close_path()); pt(); cor(c,INK); c.set_line_width(17); c.stroke(); pt(); cor(c,(206,232,246)); c.fill(); c.save(); pt(); c.clip(); X=np.linspace(-56,56,24); c.new_path(); [c.line_to(u,-108+A_*13*math.sin(u*.16+t*34)*math.cos(u*.05)) for u in X]; c.line_to(60,10); c.line_to(-60,10); c.close_path(); cor(c,(98,176,226)); c.fill(); c.restore(); risco(c,[(-34,-150),(-28,-20)],8,(255,255,255,.8))
    if A_>.12: [risco(c,[(s*(66+8*j),-150+30*j),(s*(80+8*j),-128+30*j)],7,(255,255,255,min(1,A_))) for s in(-1,1) for j in(0,1,2)]
    c.restore()
VOC=dict(pele=(192,136,100),cab='coque',cabq=(226,222,230),roupa=(92,120,156),gola='xale',golaq=(190,84,86),oculos=True,sobr=(196,190,204))
NET=dict(pele=(170,110,76),cab='curto',cabq=(44,32,36),roupa=(246,200,96),calca=(80,110,170),sapato=(170,110,76))
MULH=dict(pele=(158,102,72),cab='longo',cabq=(40,28,34),roupa=(236,238,244),calca=(62,84,140),sapato=(60,44,52))
HOMV=dict(pele=(214,156,120),cab='careca',cabq=(206,202,210),barba='bigode',barbaq=(206,202,210),chapeu='palha',roupa=(120,176,150),calca=(110,92,80))
MOCO=dict(pele=(130,84,58),cab='curto',cabq=(30,24,30),roupa=(226,96,72),calca=(56,66,110),barba='curta')
MOCA=dict(pele=(222,166,130),cab='tranca',cabq=(96,58,40),roupa=(130,96,176),calca=(70,70,96))
JOVE=dict(pele=(176,116,82),cab='curto',cabq=(50,36,34),chapeu='boina',chapq=(74,110,130),roupa=(240,190,80),calca=(60,60,84))
POVO=[MULH,HOMV,MOCO,MOCA,JOVE]
# ---------- 1. quarto
def _fora():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,440,0,960,(0,(22,28,76)),(.62,(72,56,118)),(1,(206,118,96)))); c.fill(); r=np.random.default_rng(3); [elip(c,r.uniform(60,680),r.uniform(450,700),2.6,2.6,(255,250,226),0) for _ in range(26)]
    for x,w,h in((110,70,90),(176,54,140),(226,84,70),(306,60,120),(362,92,84),(450,56,160),(502,90,96),(588,70,130)): c.rectangle(x,900-h,w,h+10); cor(c,(30,28,62)); c.fill(); [(c.rectangle(x+10+a*20,900-h+14+b*26,9,12),cor(c,(255,206,110)),c.fill()) for a in range(int(w/22)) for b in range(int(h/34)) if (a*3+b*5+x)%4==0]
    risco(c,[(330,900),(330,690),(470,690)],12,(30,28,62)); risco(c,[(330,740),(400,690)],8,(30,28,62)); risco(c,[(448,690),(448,760)],6,(30,28,62)); c.rectangle(0,900,W,300); c.set_source(grad(0,900,0,1040,(0,(92,60,100)),(1,(26,38,84)))); c.fill(); [risco(c,[(x,y),(x+60,y)],5,(236,150,110,.55)) for x,y in((180,930),(300,950),(430,924),(520,962),(240,986),(560,930))]; return A(s)[...,:3].copy()
def _parede1():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,300,0,1500,(0,(112,190,180)),(1,(84,156,156)))); c.fill()
    for P in([(770,470),(900,440),(1000,500),(980,600),(860,620),(780,560)],[(20,1080),(90,1040),(110,1160),(60,1230),(0,1200)],[(900,980),(1010,950),(1080,1030),(1060,1130),(950,1110)]): forma(c,P,(150,196,184),0,.2); [ (ret(c,min(x for x,_ in P)+22+a*64+(b%2)*30,min(y for _,y in P)+30+b*40,54,30,4,(190,150,126),5)) for a in(0,1) for b in(0,1)]
    for s_ in(-1,1):   # folhas da janela
        x0=360+s_*330; ret(c,x0-72,452,144,590,8,(206,96,70),11); [ret(c,x0-54,476+k*44,108,30,4,(236,128,92),5) for k in range(12)]
    ret(c,112,452,496,590,8,(236,214,176),12); c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.rectangle(142,482,436,530); c.fill(); c.restore(); cor(c,INK); c.set_line_width(10); c.rectangle(142,482,436,530); c.stroke(); ret(c,92,1030,536,34,6,(236,214,176),10)
    ret(c,772,690,190,230,8,(150,96,60),10); ret(c,792,710,150,190,4,(250,240,214),6); [ (elip(c,x,y,r,r*1.05,q,6),forma(c,[(x-r*1.5,900),(x-r*1.1,y+r*1.2),(x+r*1.1,y+r*1.2),(x+r*1.5,900)],w,6,.1)) for x,y,r,q,w in((836,790,24,(192,136,100),(92,120,156)),(900,782,25,(150,98,70),(90,140,110)))]; elip(c,868,836,19,19,(170,110,76),6); return A(s)
def _colcha():
    s,c=S(); P=[(-40,1420),(160,1372),(420,1396),(700,1376),(900,1400),(1120,1370),(1120,1960),(-40,1960)]; Q=((206,86,84),(244,196,96),(92,150,176),(240,232,214),(126,110,170))
    def pano(c): [(c.rectangle(-60+i*150+(j%2)*0,1340+j*150,150,150),cor(c,Q[(i*2+j*3)%5]),c.fill(),risco(c,[(-60+i*150,1340+j*150),(90+i*150,1340+j*150)],5,(60,40,60,.5)),risco(c,[(-60+i*150,1340+j*150),(-60+i*150,1490+j*150)],5,(60,40,60,.5))) for i in range(9) for j in range(5)]
    forma(c,P,(240,232,214),12,.16,pano); return A(s)
def _criado():
    s,c=S(); ret(c,846,1470,300,520,10,(140,92,66),12); ret(c,826,1440,330,46,10,(176,120,84),11); ret(c,890,1530,190,110,8,(160,106,76),9); elip(c,985,1585,13,13,OURO,7); elip(c,960,1442,70,15,(222,214,206),8); return A(s)
FORA,PAR1,COLCHA,CRIADO=_fora(),_parede1(),_colcha(),_criado()
# ---------- 2. porto
def _ceu():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1300,(0,(8,12,40)),(.5,(34,28,78)),(.82,(110,52,86)),(1,(236,120,70)))); c.fill(); r=np.random.default_rng(8); [elip(c,r.uniform(0,W),r.uniform(0,820),r.uniform(1.6,4),r.uniform(1.6,4),(255,250,230),0) for _ in range(90)]; return A(s)[...,:3].copy()
def _cidade():
    s,c=S(); q=(24,20,50)
    for x,w,h in((560,80,120),(632,60,190),(688,96,140),(780,70,230),(846,90,150),(930,70,200),(994,110,130)): c.rectangle(x,1230-h,w,h+20); cor(c,q); c.fill(); [(c.rectangle(x+12+a*22,1230-h+16+b*30,10,13),cor(c,(255,200,110)),c.fill()) for a in range(int(w/24)) for b in range(int(h/36)) if (a*5+b*3+x)%3==0]
    c.new_path(); c.arc(880,1090,58,math.pi,0); cor(c,q); c.fill(); c.rectangle(866,1000,28,40); c.fill()      # cupula
    forma(c,[(-20,1240),(-20,1096),(60,1070),(170,1080),(236,1120),(330,1140),(410,1240)],(46,36,62),11,.10); ret(c,92,800,74,290,8,(214,196,170),11); ret(c,78,770,102,40,6,(196,90,74),10); ret(c,96,706,66,66,6,(255,236,170),10); forma(c,[(84,710),(129,656),(174,710)],(196,90,74),10,.02); [ret(c,96,850+k*70,66,22,2,(196,90,74),0) for k in range(3)]; return A(s)   # farol
def _cais():
    s,c=S(); [(ret(c,x,1180-h,w,h+60,4,q,11),[ret(c,x+18+k*58,1180-h+44,36,40,3,(255,176,84),7) for k in range(int((w-20)/58))],forma(c,[(x-12,1186-h),(x+w/2,1136-h),(x+w+12,1186-h)],mc(q,INK,.3),10,.02)) for x,w,h,q in((330,240,110,(92,74,104)),(590,270,130,(110,82,100)),(880,240,100,(84,70,104)))]
    for x,e in((500,1.),(820,.86)): risco(c,[(x,1200),(x,760+(1-e)*200)],26); risco(c,[(x-120*e,770+(1-e)*200),(x+260*e,770+(1-e)*200)],26); risco(c,[(x,1200),(x,760+(1-e)*200)],13,(214,150,60)); risco(c,[(x-120*e,770+(1-e)*200),(x+260*e,770+(1-e)*200)],13,(214,150,60)); risco(c,[(x,690+(1-e)*200),(x+230*e,770+(1-e)*200)],7); risco(c,[(x+200*e,770+(1-e)*200),(x+200*e,930)],7)
    c.rectangle(-20,1232,1120,30); cor(c,(70,60,86)); c.fill(); risco(c,[(-20,1232),(1100,1232)],11); return A(s)
def _mar():
    s,c=S(); c.rectangle(0,1258,W,700); c.set_source(grad(0,1258,0,1920,(0,(150,74,80)),(.25,(60,46,96)),(1,(14,22,58)))); c.fill(); risco(c,[(0,1258),(W,1258)],11); r=np.random.default_rng(2)
    for _ in range(90): y=1280+r.uniform(0,1)**1.3*620; x=r.uniform(-40,W); e=.4+(y-1258)/500; risco(c,[(x,y),(x+70*e,y)],3.6*e,(255,176,110,.55) if y<1500 else (120,150,214,.38))
    return A(s)
CEU,CIDADE,CAIS,MAR=_ceu(),_cidade(),_cais(),_mar()
def caca(c,q=(54,62,92)):   # caca visto de baixo, bico para a esquerda
    P=[(-190,0),(-120,-14),(-70,-26),(-36,-40),(24,-138),(62,-136),(66,-44),(112,-42),(150,-86),(176,-84),(172,-30),(182,-14)]; forma(c,P+[(x,-y) for x,y in P[::-1]],q,9,.03); forma(c,[(-140,0),(-104,-10),(-74,0),(-104,10)],(150,196,226),5,.1); [elip(c,184,s*14,12,9,(255,180,80),5) for s in(-1,1)]; risco(c,[(-60,0),(150,0)],5,mc(q,INK,.4))
def fumo(c,x,y,t,n=9,e=1.,q0=(255,150,70),q1=(52,44,72)):
    for i in range(n): u=((t*.22+i/n)%1); r=(34+130*u)*e; elip(c,x+math.sin(u*5+i*2)*34*e+90*u*e,y-560*u*e,r,r*.9,mc(q0,q1,min(1,u*2.6))+((1-u)**.6,),0)
def explode(c,x,y,d,e=1.):
    if 0<=d<.9: k=1-math.exp(-d*9); a=max(0,1-d/.9); [elip(c,x+math.cos(g)*120*k*e,y+math.sin(g)*90*k*e,(120*k+20)*e*a**.3,(110*k+20)*e*a**.3,(255,120,40,a),0) for g in np.arange(7)*.9]; elip(c,x,y,170*k*e*a**.4,150*k*e*a**.4,(255,196,80,a),0); elip(c,x,y,100*k*e*a,90*k*e*a,(255,250,214,a),0); [risco(c,[(x+math.cos(g)*(150+260*k)*e,y+math.sin(g)*(130+220*k)*e),(x+math.cos(g)*(190+330*k)*e,y+math.sin(g)*(170+290*k)*e)],9*e,(255,214,120,a)) for g in np.arange(-3.1,.1,.31)]
# ---------- 3. mapa
MP=json.load(open(P2+'/mapa_caribe.json')); ESCM=80.
def prj(lo,la,cx=-79.4,cy=22.6): return 540+(lo-cx)*ESCM*.93,900-(la-cy)*ESCM
def _mapa3():
    s,c=S(1400,2300); c.translate(160,190); c.rectangle(-200,-200,1500,2400); c.set_source(rgrad(540,900,1300,(0,(20,36,84)),(1,(6,10,34)))); c.fill()
    for k in range(-3,16): cor(c,(120,150,220,.07)); c.set_line_width(3); c.move_to(-200,k*160); c.line_to(1300,k*160); c.move_to(k*160-200,-200); c.line_to(k*160-200,2200); c.stroke()
    for n,L in MP.items():
        for P in L:
            c.new_path(); [c.line_to(*prj(a,b)) for a,b in P]; c.close_path(); cub=n=='Cuba'; cor(c,(66,78,120) if cub else (42,52,92)); c.fill_preserve(); cor(c,(190,204,240) if cub else (96,110,160)); c.set_line_width(7 if cub else 3.4); c.stroke()
    return A(s)[...,:3].copy()
MAPA3=_mapa3()
from matplotlib.path import Path
def _luzes3():   # pontos de luz: (x,y,raio,brilho,cuba?)
    r=np.random.default_rng(12); O=[]; V={n:[Path(P) for P in L] for n,L in MP.items()}
    CID=[(-80.2,25.9,.5,60,'United States of America'),(-81.5,28.4,.7,50,'United States of America'),(-82.5,27.9,.45,40,'United States of America'),(-81.6,30.3,.5,34,'United States of America'),(-84.4,33.7,.9,56,'United States of America'),(-80,33,1.2,40,'United States of America'),(-86.5,31.5,1.6,50,'United States of America'),(-90,30.2,.9,34,'United States of America'),(-81.3,26.6,1.1,34,'United States of America'),(-86.9,21.1,.25,14,'Mexico'),(-89.6,20.9,.4,16,'Mexico'),(-76.8,18.05,.35,20,'Jamaica'),(-77.9,18.4,.2,10,'Jamaica'),(-72.35,18.55,.25,14,'Haiti'),(-69.95,18.5,.4,30,'Dominican Rep.'),(-70.7,19.45,.35,20,'Dominican Rep.'),(-77.35,25.05,.2,8,'Bahamas'),(-88,15.5,.5,16,'Honduras'),(-87.2,14.1,.4,14,'Honduras'),(-66.3,18.3,.4,26,'Puerto Rico'),(-90.5,14.6,.5,18,'Guatemala'),
      (-82.36,23.08,.26,34,'Cuba'),(-81.55,23.0,.25,10,'Cuba'),(-83.7,22.42,.3,7,'Cuba'),(-79.97,22.4,.35,13,'Cuba'),(-80.45,22.15,.2,7,'Cuba'),(-78.8,21.85,.3,7,'Cuba'),(-77.92,21.4,.3,12,'Cuba'),(-76.3,20.85,.35,13,'Cuba'),(-76.65,20.35,.3,8,'Cuba'),(-75.85,20.1,.28,15,'Cuba'),(-75.2,20.15,.2,7,'Cuba')]
    for lo,la,sg_,n,p in CID:
        k=0; tent=0
        while k<n and tent<4000:
            tent+=1; a,b=r.normal(lo,sg_),r.normal(la,sg_*.8)
            if any(q.contains_point((a,b)) for q in V[p]): O.append((*prj(a,b),r.uniform(2.2,5.4),r.uniform(.6,1.),p=='Cuba')); k+=1
    return O
LUZ3=_luzes3()
# ---------- 4. cadeira
def _salao():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(rgrad(540,900,1200,(0,(170,52,62)),(1,(66,18,44)))); c.fill()
    for k in range(-1,10): x=k*124; forma(c,[(x,-20),(x+124,-20),(x+112,1420),(x+12,1420)],grad(x,0,x+124,0,(0,(120,28,50)),(.5,(190,60,68)),(1,(110,24,46))),0,.02); risco(c,[(x,-20),(x+4,1420)],6,(70,14,36))
    c.rectangle(0,1400,W,600); c.set_source(grad(0,1400,0,1920,(0,(120,74,60)),(1,(66,38,44)))); c.fill(); risco(c,[(0,1400),(W,1400)],12); [risco(c,[(540+k*150,1400),(540+k*330,1930)],6,(74,42,44)) for k in range(-5,6)]; elip(c,540,1580,470,120,(176,44,56),12); elip(c,540,1574,410,96,(214,150,70),7); elip(c,540,1572,370,82,(150,36,50),6); return A(s)[...,:3].copy()
SALAO=_salao()
def trono(c):   # origem no meio do assento
    [ret(c,s*150-22,60,44,330,10,(196,140,60),11) for s in(-1,1)]; forma(c,[(-190,60),(-206,-300),(-150,-420),(0,-470),(150,-420),(206,-300),(190,60)],OURO,12,.12); forma(c,[(-146,40),(-158,-280),(-110,-370),(0,-404),(110,-370),(158,-280),(146,40)],(176,36,54),10,.12,lambda c:([elip(c,x,y,9,9,(236,170,60),5) for x in(-90,-30,30,90) for y in(-300,-210,-120,-30)],cor(c,(0,0,0,.16)),c.rectangle(60,-500,200,700),c.fill())); est5(c,0,-438,30,(255,244,190),8)
    [(tubo(c,[(s*206,-60),(s*232,-70),(s*236,90)],40,OURO,10),elip(c,s*222,-76,34,28,(255,222,120),10)) for s in(-1,1)]; ret(c,-212,40,424,92,26,(206,50,64),12); ret(c,-222,120,444,46,12,OURO,11); [ret(c,s*196-26,150,52,250,10,(222,166,70),11) for s in(-1,1)]; [elip(c,s*196,404,38,22,(222,166,70),10) for s in(-1,1)]
def quepe(c,q,q2,oliva=False):
    if oliva: forma(c,[(-150,20),(-146,-70),(-90,-104),(90,-104),(146,-70),(150,20)],q,11,.10); risco(c,[(-146,-66),(0,-44),(146,-66)],7,q2); forma(c,[(-166,14),(0,-10),(166,14),(210,52),(120,60),(-110,60),(-190,48)],q2,11,.12); est5(c,0,-32,26,VEC,8)
    else: forma(c,[(-130,16),(-190,-70),(-130,-140),(0,-164),(130,-140),(190,-70),(130,16)],q,11,.16); ret(c,-134,-22,268,46,8,(60,50,70),10); risco(c,[(-118,2),(118,2)],12,OURO); forma(c,[(-134,20),(0,34),(134,20),(150,56),(60,84),(-60,84),(-150,56)],(34,28,44),10,.14); elip(c,0,-72,40,44,OURO,9); elip(c,0,-72,20,24,(236,160,50),5)
def bota(c): forma(c,[(60,-520),(230,-540),(220,-120),(60,-110)],(104,116,70),12,.05); forma(c,[(50,-190),(230,-200),(226,-20),(210,60),(-150,64),(-176,10),(-120,-40),(20,-70)],(110,68,46),12,.12); ret(c,-172,52,392,34,10,(58,36,36),10); [risco(c,[(40,-160+k*34),(110,-150+k*34)],8,(240,214,170)) for k in range(3)]
def _cal(n):
    s,c=S(420,440); ret(c,14,34,392,392,18,(255,252,240),12); c.save(); ret(c,14,34,392,104,18,VERM_,12); c.restore(); [ret(c,x,8,24,64,10,(120,120,140),8) for x in(100,296)]; esc_(c,str(n),210,286,148,INK); esc_(c,'ANO',210,92,54,BR); return A(s)
CAL={n:_cal(n) for n in list(range(1959,2027,3))+[1959,2026]}; TRONO=camada(trono,540,1130,1.06); QUEP,OLIV=[(lambda s,c:(c.translate(230,190),quepe(c,*a),A(s))[-1])(*S(460,300)) for a in(((236,236,244),(60,50,70)),((112,124,74),(78,88,52),True))]
# ---------- 5. cedula
def _cedula(livre=False):
    s,c=S(880,1120); ret(c,20,20,840,1080,16,(252,248,234),14); ret(c,20,20,840,150,16,(40,60,120) if not livre else (30,120,90),12); esc_(c,'VOTE EM UM:',440,96,74,BR)
    for i in range(4):
        y=214+i*216; ret(c,60,y,120,120,14,BR,11); esc_(c,(('PARTIDO ÚNICO','OUTRO PARTIDO','MAIS UM','MAIS OUTRO') if not livre else ('LISTA AZUL','LISTA VERDE','LISTA ROXA','LISTA LARANJA'))[i],520,y+58,60 if i or livre else 64,INK if not (i==0 and not livre) else VERM_); risco(c,[(60,y+168),(820,y+168)],5,(206,200,190))
        if livre: elip(c,120,y+60,0.1,0.1,BR,0); ret(c,220,y+118,580,14,6,((60,110,200),(60,160,90),(140,90,190),(240,140,50))[i],0)
    if not livre: risco(c,[(82,272),(114,306),(172,206)],26,INK); risco(c,[(82,272),(114,306),(172,206)],14,VERM_)
    return A(s)
CED,CEDL=_cedula(),_cedula(True); PROI,DITA=carimbo('PROIBIDO',(206,34,44),112),carimbo('DITADURA',(214,24,38),196)
def lapis(c,g=0.,e=1.): c.save(); c.rotate(g); c.scale(e,e); ret(c,-22,-330,44,270,4,(255,196,60),10); ret(c,-22,-372,44,46,6,(240,120,140),9); forma(c,[(-22,-62),(22,-62),(0,0)],(244,214,170),9,.01); forma(c,[(-8,-22),(8,-22),(0,0)],INK,0,.01); c.restore()
# ---------- 6. rua, grade e parede da cela
def _rua():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,900,(0,(120,190,226)),(1,(255,226,176)))); c.fill()
    for i,(x,w,h,q) in enumerate(((-60,400,1010,(246,196,96)),(330,430,1130,(236,136,128)),(750,420,960,(124,196,190)))):
        ret(c,x,1420-h,w,h+20,4,q,12); ret(c,x-14,1400-h,w+28,40,6,mc(q,BR,.5),10)
        for j in(0,1):
            for k in(0,1):
                X,Y=x+w*(.29+.42*j),1420-h+190+k*290
                if k==0 or h>900: ret(c,X-52,Y-70,104,170,10,(96,66,70),10); [ret(c,X-46+a*48,Y-60,42,150,4,mc(q,INK,.35),6) for a in(0,1)]; ret(c,X-80,Y+92,160,20,4,mc(q,BR,.4),8); [risco(c,[(X-66+b*22,Y+44),(X-66+b*22,Y+92)],6) for b in range(7)]; risco(c,[(X-70,Y+44),(X+70,Y+44)],8)
        for j in(0,1): X=x+w*(.27+.46*j); c.new_path(); c.move_to(X-74,1430); c.line_to(X-74,1190); c.arc(X,1190,74,math.pi,0); c.line_to(X+74,1430); c.close_path(); pinta(c,(74,50,66),12)
    c.rectangle(0,1420,W,520); c.set_source(grad(0,1420,0,1920,(0,(206,190,176)),(1,(150,132,136)))); c.fill(); risco(c,[(0,1420),(W,1420)],13); [risco(c,[(540+k*170,1420),(540+k*360,1930)],5,(140,122,128)) for k in range(-4,5)]; [risco(c,[(0,y),(W,y)],5,(140,122,128)) for y in(1480,1570,1700)]; return A(s)[...,:3].copy()
RUA=_rua()
def _grade():
    s,c=S(); [ret(c,x-19,-60,38,2100,10,grad(x-19,0,x+19,0,(0,(120,130,160)),(.4,(206,214,232)),(1,(84,92,122))),11) for x in(70,226,382,540,698,854,1010)]; [ret(c,-40,y,1160,46,8,(110,120,150),11) for y in(330,1640)]; return A(s)
GRADE=_grade()
def _cela():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,H,(0,(74,78,104)),(1,(40,42,66)))); c.fill()
    for j in range(16):
        for i in range(-1,8): x=i*176+(j%2)*88; y=j*124; ret(c,x+5,y+5,166,114,12,((82,86,112),(74,78,106),(88,92,118))[(i*7+j*3)%3],6)
    return A(s)[...,:3].copy()
CELA=_cela()
def _riscos(n=272):   # marcas de contar, de 5 em 5
    s,c=S(); k=0
    for j in range(9):
        for i in range(8):
            x,y=70+i*122,250+j*92; r=np.random.default_rng(i*31+j); [risco(c,[(x+a*17+r.uniform(-3,3),y+r.uniform(-4,4)),(x+a*17+r.uniform(-3,3),y+60+r.uniform(-4,4))],7,(236,232,220)) for a in range(4)]; risco(c,[(x-12,y+48),(x+64,y+10)],7,(236,232,220)); k+=1
    return A(s)
RISC=_riscos()
def panela(c,x,y,g=0.,e=1.): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); ret(c,-62,-44,124,84,16,(176,184,204),10); elip(c,0,-44,64,18,(110,118,142),9); ret(c,58,-34,84,22,9,(70,60,74),8); risco(c,[(-44,-10),(-44,24)],9,(236,240,250)); c.restore()
def colher(c,x,y,g=0.,e=1.): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); ret(c,-9,-130,18,130,7,(196,146,96),8); elip(c,0,-150,28,38,(196,146,96),9); c.restore()
# ---------- 7. malecon
def _malecon():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,200,0,1240,(0,(54,60,122)),(.5,(214,116,120)),(1,(255,206,130)))); c.fill(); elip(c,760,1060,120,120,(255,240,190),0); c.rectangle(0,1090,W,220); c.set_source(grad(0,1090,0,1310,(0,(240,160,120)),(1,(70,92,150)))); c.fill(); [risco(c,[(x,y),(x+70,y)],6,(255,236,196,.7)) for x,y in((660,1112),(720,1140),(800,1128),(700,1176),(300,1150),(80,1190),(940,1170),(500,1210),(820,1220))]
    for x,w,h,q in((-20,150,420,(150,96,112)),(124,120,520,(176,110,104)),(238,140,360,(130,90,120))): ret(c,x,1140-h,w,h+100,4,q,11); [ret(c,x+20+a*46,1140-h+36+b*76,28,44,3,(60,44,72),6) for a in range(int(w/50)) for b in range(int(h/80))]
    ret(c,-30,1290,1140,90,6,(196,180,170),12); c.rectangle(0,1374,W,560); c.set_source(grad(0,1374,0,1920,(0,(170,150,150)),(1,(110,96,116)))); c.fill(); risco(c,[(0,1376),(W,1376)],11); return A(s)[...,:3].copy()
MALE=_malecon()
def mala(c,x,y,q=(160,96,60),e=1.,g=0.): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); risco(c,[(-26,-6),(-26,-34),(26,-34),(26,-6)],22); risco(c,[(-26,-6),(-26,-34),(26,-34),(26,-6)],9,mc(q,INK,.3)); ret(c,-74,-4,148,112,14,q,10); [ret(c,s*40-9,-4,18,112,2,mc(q,INK,.32),0) for s in(-1,1)]; c.restore()
def aviao(c): forma(c,[(-210,6),(-180,-26),(120,-30),(190,-96),(222,-92),(206,-10),(150,26),(-160,30)],BR,10,.10); forma(c,[(-40,6),(60,8),(130,110),(90,112)],(176,190,220),9,.05); [elip(c,-140+k*38,-6,9,9,(90,140,200),4) for k in range(7)]
# ---------- 8. navio e predio
def _marsol():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1080,(0,(74,150,206)),(1,(206,236,240)))); c.fill(); [[elip(c,x+dx,y+dy,r,r*.8,(255,255,255,.95),0) for dx,dy,r in((0,0,60),(60,-20,74),(130,4,56))] for x,y in((90,470),(700,380),(420,640))]; return A(s)[...,:3].copy()
MARS=_marsol()
def _ilha():
    s,c=S(); forma(c,[(700,1190),(760,1090),(880,1050),(1120,1030),(1120,1300),(700,1300)],(120,170,96),12,.12); [ (ret(c,x,y,w,h,4,q,9),[ret(c,x+12+a*32,y+18+b*42,18,24,2,(50,42,70),5) for a in range(int(w/36)) for b in range(int(h/46))]) for x,y,w,h,q in((800,930,84,150,(236,150,120)),(884,880,90,190,(246,206,120)),(976,950,120,130,(130,190,190)))]
    for x,h in((750,170),(1030,220)): tubo(c,[(x,1090),(x+12,1090-h*.5),(x+4,1090-h)],16,(150,104,70),8); [forma(c,[(x+4,1090-h),(x+4+math.cos(a)*60,1090-h+math.sin(a)*46-14),(x+4+math.cos(a)*118,1090-h+math.sin(a)*70+22),(x+4+math.cos(a)*54,1090-h+math.sin(a)*44+6)],(60,140,84),7,.12) for a in(-2.7,-2.0,-1.2,-.45,.2,2.9)]
    return A(s)
ILHA=_ilha()
def navio(c):
    ret(c,-330,-210,130,150,8,BR,11); ret(c,-346,-236,162,34,8,(214,70,66),10); [ret(c,-314+k*38,-190,26,30,4,(90,150,200),6) for k in range(3)]; ret(c,-300,-316,44,84,6,(60,60,84),10); [ret(c,-170+k*118,-128,96,72,20,(226,170,70),10) for k in range(4)]; risco(c,[(-190,-92),(300,-92)],10); forma(c,[(-380,-64),(390,-64),(330,90),(-330,90)],(178,48,56),12,.03,lambda c:(cor(c,(52,44,70)),c.rectangle(-500,-80,1000,66),c.fill())); esc_(c,'PETRÓLEO',0,40,70,BR)
def onda_mar(c,t):
    for j,(y,q) in enumerate(((1190,(52,116,176)),(1290,(38,92,156)),(1420,(28,72,134)))): X=np.linspace(-40,1120,18); c.new_path(); [c.line_to(x,y+16*math.sin(x*.012*(1+.2*j)+t*(2.2+.4*j)+j)) for x in X]; c.line_to(1120,1960); c.line_to(-40,1960); c.close_path(); cor(c,q); c.fill_preserve(); cor(c,INK); c.set_line_width(9 if j==0 else 5); c.stroke()
def cancela(c,g):   # origem no pivo, g=angulo (0 baixada, para a esquerda)
    ret(c,-46,-60,92,420,10,(90,96,124),12); c.save(); c.rotate(g); ret(c,-820,-34,860,68,10,BR,12); [(c.new_path(),c.move_to(-820+k*172,-28),c.line_to(-820+k*172+86,-28),c.line_to(-820+k*172+56,28),c.line_to(-820+k*172-30,28),c.close_path(),cor(c,VEC if k%2==0 else (40,52,110)),c.fill()) for k in range(5)]; c.restore(); elip(c,0,0,44,44,(200,206,222),11); est5(c,0,0,26,(40,52,110))
JX,JY=(210,430,650,870),tuple(600+k*142 for k in range(7))
def _predio():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,H,(0,(14,18,54)),(1,(40,36,84)))); c.fill(); r=np.random.default_rng(6); [elip(c,r.uniform(0,W),r.uniform(0,480),r.uniform(1.6,4),r.uniform(1.6,4),(255,250,226),0) for _ in range(60)]
    [(c.rectangle(x,y,w,1920),cor(c,(24,24,58)),c.fill()) for x,y,w in((-20,820,150),(960,760,160))]; ret(c,100,520,880,1500,6,(96,88,124),14); ret(c,80,492,920,48,8,(120,112,150),12)
    for x in JX:
        for y in JY: ret(c,x-62,y-52,124,104,6,(30,28,58),10); ret(c,x-74,y+50,148,16,4,(130,122,160),7)
    return A(s)[...,:3].copy()
PRED=_predio()
def relogio_(c,h,r=150): elip(c,0,0,r,r,(255,250,236),13); [risco(c,[(math.sin(a)*r*.78,-math.cos(a)*r*.78),(math.sin(a)*r*.88,-math.cos(a)*r*.88)],9) for a in np.arange(12)*math.pi/6]; a=h/12*math.tau; risco(c,[(0,0),(math.sin(a)*r*.5,-math.cos(a)*r*.5)],17); b=h*math.tau; risco(c,[(0,0),(math.sin(b)*r*.74,-math.cos(b)*r*.74)],11,VERM_); elip(c,0,0,13,13,INK,0)
# ---------- 9. tribunas
def tribuna(c,q,t): forma(c,[(-190,0),(190,0),(150,560),(-150,560)],q,12,.03,lambda c:(cor(c,mc(q,INK,.25)),c.rectangle(70,-10,200,700),c.fill())); ret(c,-214,-40,428,56,10,mc(q,BR,.25),12); [(tubo(c,[(x,-30),(x*.6,-120-14*k)],9,(80,84,110),5),elip(c,x*.6,-138-14*k,25,33,(52,54,80),9)) for k,x in enumerate((-90,-30,34,92))]
# ---------- 10. miami e washington
def _miami():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1400,(0,(48,24,96)),(.55,(196,60,140)),(1,(255,150,110)))); c.fill()
    for x,w,h,q in((-20,180,620,(66,38,120)),(170,150,460,(84,44,134)),(760,170,560,(76,40,126)),(930,190,700,(58,34,110))): ret(c,x,1360-h,w,h+20,4,q,10); [ret(c,x+22+a*48,1360-h+34+b*74,26,38,3,((255,220,130),(120,226,236),(60,40,100))[(a*2+b*3+x)%3],5) for a in range(int(w/52)) for b in range(int(h/80))]
    for x,h in((90,620),(990,560)): tubo(c,[(x,1420),(x+14,1420-h*.5),(x-4,1420-h)],24,(120,74,84),9); [forma(c,[(x,1420-h),(x+math.cos(a)*90,1420-h+math.sin(a)*60-24),(x+math.cos(a)*180,1420-h+math.sin(a)*96+30),(x+math.cos(a)*80,1420-h+math.sin(a)*60+6)],(44,150,120),9,.12) for a in(-2.75,-2.05,-1.2,-.4,.25,2.9)]
    c.rectangle(0,1400,W,560); c.set_source(grad(0,1400,0,1920,(0,(110,60,120)),(1,(50,30,80)))); c.fill(); risco(c,[(0,1400),(W,1400)],12); return A(s)[...,:3].copy()
def _wash():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1200,(0,(96,170,226)),(1,(226,242,250)))); c.fill(); M=(248,248,252); D=(206,212,228)
    ret(c,60,960,960,330,6,M,12); [ret(c,96+k*76,1000,34,260,4,D,7) for k in range(12)]; ret(c,40,930,1000,44,6,D,11); forma(c,[(300,934),(540,840),(780,934)],M,12,.01); ret(c,370,720,340,130,6,M,12); [ret(c,392+k*52,744,24,90,4,D,6) for k in range(6)]; c.new_path(); c.arc(540,724,168,math.pi,0); c.close_path(); pinta(c,M,13); [risco(c,[(540+x*.3,560),(540+x*.8,640),(540+x,718)],6,D) for x in(-130,-66,0,66,130)]; ret(c,506,480,68,84,6,M,11); forma(c,[(510,484),(540,430),(570,484)],D,9,.05); ret(c,-20,1280,1120,50,4,D,11); c.rectangle(0,1326,W,640); cor(c,(120,176,110)); c.fill(); risco(c,[(0,1326),(W,1326)],10); return A(s)[...,:3].copy()
MIAMI,WASH=_miami(),_wash()
def elefante(c,t,olhar=(.3,.6)):
    for s in(-1,1): forma(c,[(s*90,-120),(s*210,-190),(s*286,-90),(s*250,70),(s*130,90)],(150,160,190),12,.16); forma(c,[(s*120,-90),(s*200,-140),(s*246,-70),(s*216,34),(s*140,50)],(226,170,180),0,.16)
    forma(c,[(-130,-150),(0,-206),(130,-150),(146,0),(90,120),(-90,120),(-146,0)],(176,186,212),12,.16); tubo(c,[(0,40),(4,150),(-10+14*math.sin(t*3),240),(66+18*math.sin(t*3),270)],66,(176,186,212),11); [risco(c,[(-30,y),(30,y+4)],6,(140,150,180)) for y in(96,136,176)]; [forma(c,[(s*52,80),(s*88,86),(s*94,170),(s*66,150)],(255,250,236),9,.14) for s in(-1,1)]; [olho(c,s*62,-46,30,36,*olhar,13) for s in(-1,1)]; [risco(c,[(s*98,-108),(s*34,-96)],13) for s in(-1,1)]
def burro(c,t,olhar=(-.3,.6)):
    for s in(-1,1): forma(c,[(s*40,-170),(s*70,-330),(s*118,-350),(s*128,-250),(s*96,-140)],(126,116,134),12,.14); forma(c,[(s*62,-190),(s*84,-300),(s*106,-306),(s*106,-240),(s*88,-170)],(226,176,180),0,.14)
    forma(c,[(-112,-130),(0,-190),(112,-130),(116,10),(86,170),(0,210),(-86,170),(-116,10)],(150,140,160),12,.16); forma(c,[(-92,90),(0,56),(92,90),(100,180),(0,240),(-100,180)],(226,216,220),11,.17); [elip(c,s*34,136,12,17,INK,0) for s in(-1,1)]; risco(c,[(-46,192),(0,206),(46,192)],9); forma(c,[(-40,-170),(-20,-240),(20,-246),(44,-170),(20,-110),(-20,-110)],(70,58,84),9,.15); [olho(c,s*54,-30,29,36,*olhar,13) for s in(-1,1)]; [risco(c,[(s*92,-92),(s*28,-80)],13,(70,58,84)) for s in(-1,1)]
def _folha():
    s,c=S(760,620); ret(c,16,16,728,588,14,(255,252,240),13); esc_(c,'AUTORIZAÇÃO',380,96,74,(40,52,110)); esc_(c,'PARA ATACAR',380,176,58,(40,52,110)); [risco(c,[(80,240+k*44),(680 if k<2 else 520,240+k*44)],9,(206,202,196)) for k in range(3)]; risco(c,[(120,490),(640,490)],8); esc_(c,'Congresso',380,536,46,(120,116,130)); return A(s)
FOLHA=_folha(); FALT=carimbo('SEM ASSINATURA',(206,34,44),92)
# ---------- 11. multidao com velas
def _gentes():
    r=np.random.default_rng(21); s,c=S(); O=[]
    for j in range(9):
        y=1010+j*92+j*j*3.2; e=.34+.085*j; n=max(5,int(15-j*1.15))
        for i in range(n+1):
            x=(i+(.5 if j%2 else 0))*1080/n+r.uniform(-16,16); y_=y+r.uniform(-14,14); p=[(192,136,100),(130,84,58),(222,166,130),(158,102,72),(176,116,82)][int(r.integers(5))]; q=[(92,120,156),(206,86,84),(240,190,80),(120,176,150),(130,96,176),(236,238,244)][int(r.integers(6))]; h=[(44,32,36),(226,222,230),(96,58,40),(30,24,30)][int(r.integers(4))]
            forma(c,[(x-88*e,y_+210*e),(x-80*e,y_+40*e),(x-34*e,y_),(x+34*e,y_),(x+80*e,y_+40*e),(x+88*e,y_+210*e)],q,8*min(1,e+.3),.14); elip(c,x,y_-70*e,58*e,64*e,h,8*min(1,e+.3)); elip(c,x,y_-58*e,46*e,50*e,p,0); [elip(c,x+k*18*e,y_-64*e,6*e,8*e,INK,0) for k in(-1,1)]; risco(c,[(x-14*e,y_-36*e),(x,y_-31*e),(x+14*e,y_-36*e)],5*e)
            vx,vy=x+44*e,y_+66*e; ret(c,vx-9*e,vy-44*e,18*e,60*e,3*e,(250,240,220),5*e); elip(c,vx,vy+12*e,20*e,18*e,p,6*e); O.append((vx,vy-58*e,e))
    return A(s),O
GENTES,VELAS=_gentes()
def _noite():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1000,(0,(10,14,46)),(.7,(46,40,98)),(1,(120,72,110)))); c.fill(); r=np.random.default_rng(4); [elip(c,r.uniform(0,W),r.uniform(0,800),r.uniform(1.6,4.2),r.uniform(1.6,4.2),(255,250,226),0) for _ in range(100)]; return A(s)[...,:3].copy()
NOITE=_noite()
def bomba(c,t): elip(c,0,0,150,150,(44,44,66),13); elip(c,-50,-54,34,24,(150,156,190),0,-.6); ret(c,-40,-186,80,54,8,(70,72,98),11); tubo(c,[(0,-186),(20,-240),(80,-262)],12,(214,190,150),7); estrela(c,92,-268,34+8*math.sin(t*40),t*8)
# ---------- 12. ficar ou ir
def _campo():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1200,(0,(108,190,236)),(1,(255,240,196)))); c.fill(); elip(c,540,1010,190,190,(255,246,196),0); [forma(c,P,q,11,.16) for P,q in(([(-60,1240),(160,1100),(420,1190),(640,1090),(900,1180),(1140,1080),(1140,1500),(-60,1500)],(124,190,120)),([(-60,1380),(260,1300),(560,1350),(860,1290),(1140,1350),(1140,1980),(-60,1980)],(92,166,104)))]; forma(c,[(500,1330),(580,1330),(900,1960),(180,1960)],(240,214,166),11,.04); return A(s)[...,:3].copy()
CAMPO=_campo()
def placa_d(c): ret(c,-18,-60,36,560,6,(150,100,68),11); forma(c,[(-20,-260),(270,-260),(330,-200),(270,-140),(-20,-140)],(60,130,196),12,.02); esc_(c,'IR',130,-200,84,BR); forma(c,[(20,-120),(-290,-120),(-350,-60),(-290,0),(20,0)],(226,110,70),12,.02); esc_(c,'FICAR',-140,-60,80,BR)
