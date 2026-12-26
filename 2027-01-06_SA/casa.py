# corredor de casa a noite: mae de roupao, menino descalco, virus e piso. Reaproveita os tracos do short da manga
import os,sys; P1=os.path.dirname(os.path.abspath(__file__)); F1=os.path.dirname(P1); sys.path[:0]=[P1,F1+'/2026-12-28_SA']
from cenas import *
PM,CAB=(214,150,110),(74,36,50); PJ=(88,140,232); GELO=(178,230,246); VIRC=(120,206,92)
def cabeca(c,t,olhar=(0,0),pr=17,boca='medo',an=False,suor=0.,pisca=0,frio=0.):   # cabeca do neto (28/12), sem corpo
    c.save(); c.rotate(math.sin(t*1.9+1)*.012); [elip(c,s*170,-212,30,42,PN,10) for s in(-1,1)]; [elip(c,x,y,r,r,INK,20) for x,y,r in CB]
    forma(c,[(-152,-322),(-80,-384),(0,-396),(80,-384),(152,-322),(170,-214),(124,-92),(0,-42),(-124,-92),(-170,-214)],PN,10,.17,lambda c:(cor(c,(152,86,62)),c.new_path(),c.arc(172,-150,116,0,7),c.fill(),cor(c,(232,96,84),.45),c.new_path(),c.arc(-104,-140,32,0,7),c.fill(),c.new_path(),c.arc(104,-140,32,0,7),c.fill()))
    [elip(c,x,y,r,r,(48,30,52),0) for x,y,r in CB]
    for x,y,r in CB[:6]: c.new_path(); c.arc(x-4,y-4,r*.55,3.6,5.2); cor(c,(96,66,104)); c.set_line_width(9); c.stroke()
    for s in(-1,1): olho(c,s*68,-232,56,66,*olhar,pr,pisca); risco(c,[(s*126,-318-(8 if an else -10)),(s*78,-330+(8 if an else -12)),(s*28,-306+(18 if an else -44))],20,(48,30,52))
    risco(c,[(-4,-182),(14,-160),(-4,-152)],8)
    if boca=='medo': forma(c,[(-54,-108),(-20,-118),(20,-110),(54,-118),(48,-82),(16,-88),(-18,-78),(-50,-84)],(255,255,255),8); risco(c,[(-50,-97),(-18,-101),(18,-97),(50,-101)],5)
    elif boca=='grita': forma(c,[(-56,-124),(0,-130),(56,-124),(46,-68),(0,-54),(-46,-68)],(120,20,48),9,.14,lambda c:(cor(c,(255,255,255)),c.rectangle(-60,-140,120,30),c.fill(),cor(c,(244,96,110)),c.new_path(),c.arc(0,-48,34,0,7),c.fill()))
    elif boca=='sorriso': risco(c,[(-46,-108),(0,-86),(46,-108)],9)
    elif boca=='o': elip(c,0,-94,20,26,(120,20,48),8)
    if suor>0:
        for x,y,a in((-196,-330,0),(204,-344,.4),(-214,-250,.7)): u=(t*.9+a)%1; elip(c,x+(-14 if x<0 else 14)*u,y+60*u,11*suor,17*suor,(150,226,255),6)
    c.restore()
EST=[(-96,60),(20,110),(104,40),(-60,200),(90,190),(10,250),(-120,140),(60,300)]
def pe(c,x,y,g,t,e=1.,s=1):   # pe descalco de lado, dedos para s; (x,y)=tornozelo
    c.save(); c.translate(x,y); c.rotate(g); c.scale(e*s,e); forma(c,[(-34,-30),(30,-34),(44,14),(104,30),(134,52),(116,76),(20,82),(-46,74),(-52,30)],PN,10,.18,lambda c:(cor(c,(228,158,116)),c.rectangle(-80,58,260,60),c.fill()))
    for k in range(4): elip(c,(140-k*15),(46-k*5+5*math.sin(t*16+k*1.3)),13-k,12-k,PN,7)
    c.restore()
def menino(c,t,desce=0.,olhar=(-.8,.3),boca='medo',suor=1.,an=False,pr=17,treme=0.):
    y=desce*26; tubo(c,[(56,290),(72,440),(64,570)],80,PJ); pe(c,58,606,0,0,1.,1); tubo(c,[(-50,290),(-168,392),(-236,452+y)],80,PJ); tubo(c,[(-232,448+y),(-262,492+y)],46,PN); pe(c,-262,498+y,.10,t,1.18,-1)
    for s in(-1,1): h=(s*300,-40+14*math.sin(t*9+s)); tubo(c,[(s*116,72),(s*226,60),h],70,PJ); mao_punho(c,h[0]+s*22,h[1]-16,36,PN)
    forma(c,[(-74,0),(74,0),(150,42),(178,170),(166,330),(-166,330),(-178,170),(-150,42)],PJ,10,.12,lambda c:(cor(c,(58,98,184)),c.rectangle(92,-20,200,420),c.fill(),[elip(c,a,b,15,15,(255,226,120),0) for a,b in EST],[elip(c,a+7,b-4,13,13,PJ if a<92 else (58,98,184),0) for a,b in EST],risco(c,[(0,20),(2,330)],7,(40,70,140))))
    tubo(c,[(0,20),(0,-52)],84,PN,10); forma(c,[(-86,2),(-20,50),(0,30),(20,50),(86,2),(60,-22),(-60,-22)],(238,244,255),8,.1); c.save(); c.translate(treme,0); cabeca(c,t,olhar,pr,boca,an,suor); c.restore()
def mae(c,t,arma=0.,boca='serra',olhar=(.85,.25),chin=True,jaleco=False,brava=1.,treme=0.,braco=True,cintura=True):
    R=(236,88,140) if not jaleco else (246,248,255); R2=(178,48,108) if not jaleco else (196,206,232); o,m=(214-arma*10,-30+arma*16),(158+arma*70+treme,-232-arma*8+treme*.6)
    if not jaleco: [(tubo(c,[(u*82,660),(u*86,742)],44,PM),forma(c,[(u*86-46,742),(u*86+46,742),(u*86+66,784),(u*86-66,784)],(238,58,66),9,.14),tubo(c,[(u*86-34,752),(u*86,738),(u*86+34,752)],14,(255,208,64),6)) for u in(-1,1)]
    if cintura: tubo(c,[(-112,72),(-236,196),(-156,314)],66,R); tubo(c,[(-230,204),(-156,314)],46,PM); mao_punho(c,-148,316,38,PM)
    forma(c,[(-58,-8),(58,-8),(126,34),(166,180),(150,330),(196,480),(214,700),(-214,700),(-196,480),(-150,330),(-166,180),(-126,34)],R,10,.13,lambda c:(cor(c,R2),c.rectangle(88,-20,220,800),c.fill(),*([elip(c,a*1.02,b+40,17,17,(255,206,226),0) for a,b,k in FL] if not jaleco else [ret(c,30,140,86,96,10,None,7),risco(c,[(56,150),(56,96)],10,(60,120,230)),risco(c,[(84,150),(84,106)],10,(220,60,80))]),forma(c,[(-70,-20),(0,200),(70,-20),(40,-30),(-40,-30)],PM if not jaleco else (92,180,220),8,.05),risco(c,[(0,200),(4,720)],8,R2 if not jaleco else (150,160,196))))
    if not jaleco: tubo(c,[(-152,318),(0,336),(152,318)],34,(255,214,232),8); [tubo(c,[(10,340),(10+k*34,430)],24,(255,214,232),7) for k in(-1,1)]
    tubo(c,[(0,24),(0,-34)],78,PM,10); c.save(); c.translate(0,math.sin(t*2.1)*2); c.rotate(math.sin(t*1.7)*.012)
    for x,y,rx,ry in((0,-150,150,158),(6,-336,78,64),(-132,-96,40,66),(132,-96,40,66)): elip(c,x,y,rx,ry,CAB,11)
    [risco(c,[(-46+k*26,-350),(-20+k*22,-372),(20+k*16,-350)],6,(116,62,78)) for k in range(3)]; [elip(c,s*126,-118,24,33,PM,9) for s in(-1,1)]; [elip(c,s*130,-74,12,12,(255,214,90),6) for s in(-1,1)]
    forma(c,[(-122,-190),(-70,-240),(0,-250),(70,-240),(122,-190),(126,-108),(84,-20),(0,14),(-84,-20),(-126,-108)],PM,10,.17,lambda c:(cor(c,(186,116,88)),c.new_path(),c.arc(126,-96,92,0,7),c.fill(),cor(c,(240,104,110),.5),c.new_path(),c.arc(-84,-62,27,0,7),c.fill(),c.new_path(),c.arc(84,-62,27,0,7),c.fill()))
    forma(c,[(-134,-140),(-132,-226),(-64,-280),(30,-284),(116,-240),(136,-140),(112,-190),(56,-226),(6,-206),(-52,-226),(-108,-186)],CAB,9,.16); risco(c,[(-128,-232),(-40,-290),(60,-286),(130,-224)],22,INK); risco(c,[(-128,-232),(-40,-290),(60,-286),(130,-224)],13,(255,206,66))
    for s in(-1,1): olho(c,s*52,-126,38,42,*olhar,14); risco(c,[(s*102,-190-8*brava+(1-brava)*-6),(s*60,-186+4*brava-(1-brava)*22),(s*18,-164+12*brava-(1-brava)*34)],18,CAB)
    risco(c,[(-8,-88),(6,-72),(-6,-66)],7)
    if boca=='serra': ret(c,-44,-50,88,38,15,(255,255,255),8); [risco(c,[(u,-44),(u,-18)],5) for u in(-22,0,22)]; risco(c,[(-38,-31),(38,-31)],5)
    elif boca=='grita': forma(c,[(-48,-54),(0,-60),(48,-54),(40,-4),(0,8),(-40,-4)],(120,20,48),9,.14,lambda c:(cor(c,(255,255,255)),c.rectangle(-60,-68,120,24),c.fill(),cor(c,(244,96,110)),c.new_path(),c.arc(0,16,30,0,7),c.fill()))
    elif boca=='sorriso': forma(c,[(-46,-46),(0,-36),(46,-46),(30,-8),(0,0),(-30,-8)],(255,255,255),8,.16); risco(c,[(-34,-28),(0,-20),(34,-28)],5)
    elif boca=='reta': risco(c,[(-34,-30),(34,-34)],9)
    c.restore()
    if braco:
        tubo(c,[(108,72),(178,44),o],66,R)
        if chin: chinelo(c,m[0]+2,m[1]-78,.98,6+arma*34+treme)
        tubo(c,[o,m],46,PM); mao_punho(c,*m,40,PM)
def virus(c,x,y,r,t,olhar=(0,0),boca='ri',oc=False,q=VIRC):
    if r<2: return
    c.save(); c.translate(x,y); c.rotate(.12*math.sin(t*3)); c.scale(r/100,r/100)
    for k in range(11): a=k*math.tau/11+.1*math.sin(t*4+k); risco(c,[(math.cos(a)*80,math.sin(a)*80),(math.cos(a)*128,math.sin(a)*128)],26,INK); risco(c,[(math.cos(a)*80,math.sin(a)*80),(math.cos(a)*128,math.sin(a)*128)],12,(74,150,66)); elip(c,math.cos(a)*134,math.sin(a)*134,20,20,(236,96,128),8)
    elip(c,0,0,98,98,q,11); elip(c,26,34,16,12,(84,164,70),0); elip(c,-56,30,12,10,(84,164,70),0); elip(c,-34,-60,30,14,(196,244,160),0,-.5)
    if oc: ret(c,-76,-44,66,40,14,INK,0); ret(c,10,-44,66,40,14,INK,0); risco(c,[(-20,-30),(20,-30)],9); [risco(c,[(u,-36),(u+16,-20)],5,(255,255,255,.8)) for u in(-60,26)]
    else: [(olho(c,s*36,-22,28,32,*olhar,12,0,8),risco(c,[(s*66,-62),(s*18,-50)],10)) for s in(-1,1)]
    if boca=='ri': forma(c,[(-44,20),(0,32),(44,20),(26,58),(-26,58)],(110,20,48),8,.14); [ret(c,u,24,12,12,2,(255,255,255),0) for u in(-22,10)]
    elif boca=='o': elip(c,0,40,14,18,(110,20,48),7)
    c.restore()
def _corr():
    s,c=S(); c.rectangle(0,0,W,1140); c.set_source(grad(0,0,W,300,(0,(150,96,132)),(.45,(84,64,134)),(1,(48,38,92)))); c.fill()
    for k in range(0,W,72): cor(c,(255,255,255,.035)); c.rectangle(k,0,36,1090); c.fill()
    ret(c,-60,470,300,680,10,(255,206,128),14); ret(c,-60,470,262,680,8,grad(0,470,240,1100,(0,(255,232,170)),(1,(255,176,96))),0); risco(c,[(240,470),(240,1144)],26,(74,44,64)); risco(c,[(-20,462),(254,462)],26,(74,44,64))
    for x,y,w,h,q in((400,520,190,150,(255,214,120)),(880,500,150,190,(150,220,210))): ret(c,x,y,w,h,8,(60,40,60),10); ret(c,x+16,y+16,w-32,h-32,4,q,0)
    elip(c,495,600,34,38,PM,6); risco(c,[(470,572),(495,556),(520,572)],12,CAB); elip(c,955,590,30,34,PN,6); elip(c,955,560,38,20,(48,30,52),0); c.rectangle(0,1094,W,46); cor(c,(236,226,240)); c.fill(); risco(c,[(0,1094),(W,1094)],8); risco(c,[(0,1140),(W,1140)],10)
    c.rectangle(0,1144,W,800); c.set_source(grad(0,1144,0,1920,(0,(206,240,250)),(.5,(150,212,238)),(1,(86,150,204)))); c.fill()   # piso gelado
    for k in range(-9,10): risco(c,[(540+k*96,1144),(540+k*330,1930)],7,(94,150,196))
    for y in(1186,1246,1330,1448,1614,1846): risco(c,[(0,y),(W,y)],7,(94,150,196))
    r=np.random.default_rng(4)
    for _ in range(90): x,y=r.uniform(0,W),1150+r.uniform(0,1)**1.4*760; e=.5+(y-1150)/760; [risco(c,[(x-10*e*math.cos(a),y-5*e*math.sin(a)),(x+10*e*math.cos(a),y+5*e*math.sin(a))],2.6*e,(255,255,255,.85)) for a in(0,1.05,2.1)]
    [forma(c,[(x,y),(x+90,y-14),(x+150,y+4),(x+70,y+16)],(255,255,255,.42),0) for x,y in((300,1290),(560,1560),(90,1660),(420,1210),(720,1780))]
    elip(c,846,1496,236,70,(196,70,96),11); elip(c,846,1490,196,52,(244,150,120),7); elip(c,846,1486,150,36,(255,206,130),6); return A(s)   # tapete
CORR=_corr(); VIN=np.repeat((255*np.clip(1.06-.42*(((np.arange(W)[None]-540)/760)**2+((np.arange(H)[:,None]-1000)/1240)**2),.42,1)).astype(np.uint8)[...,None],3,2)
def camada(f,x,y,e,*a,**k): s,c=S(); c.translate(x,y); c.scale(max(e,.001),max(e,.001)); f(c,*a,**k); return A(s)
def estrela(c,x,y,r,g=0,q=(255,226,90)): forma(c,[(x+math.cos(g+i*math.pi/9)*(r if i%2==0 else r*.62),y+math.sin(g+i*math.pi/9)*(r if i%2==0 else r*.62)) for i in range(18)],q,11,.02); forma(c,[(x+math.cos(g+i*math.pi/9)*(r*.6 if i%2==0 else r*.36),y+math.sin(g+i*math.pi/9)*(r*.6 if i%2==0 else r*.36)) for i in range(18)],(255,255,240),0,.02)
def luzes(cx,cy,q0,q1,ang=0.,n=22):   # fundo de raios
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(rgrad(cx,cy,1300,(0,q0),(1,q1))); c.fill()
    for k in range(n): a=ang+k*math.tau/n; c.new_path(); c.move_to(cx,cy); c.line_to(cx+2200*math.cos(a),cy+2200*math.sin(a)); c.line_to(cx+2200*math.cos(a+math.pi/n),cy+2200*math.sin(a+math.pi/n)); cor(c,(255,255,255,.13)); c.fill()
    return A(s)[...,:3].copy()

# ---------- teste: gente com os pes no balde
PS=[((255,150,90),(222,168,132),(44,30,44)),((104,190,140),(126,80,58),(24,16,26)),((164,120,226),(244,198,164),(206,112,56))]
def balde(c,frio,t):
    q=(92,150,226) if frio else (240,150,80); tubo(c,[(-112,392),(-128,440),(-112,470)],10,(220,226,236),6); forma(c,[(-116,380),(116,380),(92,540),(-92,540)],q,10,.04,lambda c:(cor(c,mc(q,INK,.25)),c.rectangle(40,360,100,200),c.fill(),cor(c,(255,255,255,.35)),c.rectangle(-86,360,20,200),c.fill()))
    elip(c,0,382,112,26,(176,232,250) if frio else (150,84,52),9)
    if frio:
        for k,(x,y,g) in enumerate(((-70,376,.3),(66,380,-.4),(8,392,.7))): c.save(); c.translate(x,y+4*math.sin(t*3+k)); c.rotate(g); ret(c,-19,-17,38,34,7,(236,250,255),6); risco(c,[(-9,-8),(6,-8)],4,(160,214,240)); c.restore()
def pessoa(c,k,t,frio):
    R,P,HB=PS[k]; c.save(); c.translate(4.5*math.sin(t*74+k*2) if frio else 0,0); ret(c,-104,-10,208,300,18,(120,84,90),10); ret(c,-116,206,232,40,14,(148,104,104),9)
    for s in(-1,1): tubo(c,[(s*46,196),(s*58,300)],62,(70,84,130)); tubo(c,[(s*58,300),(s*50,388)],38,P)
    forma(c,[(-52,0),(52,0),(104,34),(112,206),(-112,206),(-104,34)],R,10,.13,lambda c:(cor(c,mc(R,INK,.28)),c.rectangle(54,-20,120,300),c.fill()))
    if frio: tubo(c,[(-96,52),(-84,150),(40,128)],44,R); tubo(c,[(96,52),(84,166),(-40,146)],44,R); [mao_punho(c,s*52,136+8*s,22,P) for s in(-1,1)]
    else: [(tubo(c,[(s*98,50),(s*122,140),(s*64,204)],44,R),mao_punho(c,s*60,206,22,P)) for s in(-1,1)]
    tubo(c,[(0,14),(0,-26)],46,P,9)
    if k==0: elip(c,0,-122,98,100,HB,10)
    elif k==1: [elip(c,x,y,40,40,HB,10) for x,y in((-72,-150),(-36,-190),(20,-198),(66,-162),(84,-116),(-86,-108))]
    else: forma(c,[(-94,-120),(-60,-206),(20,-216),(90,-160),(104,-20),(66,10),(-66,10),(-104,-20)],HB,10,.16)
    forma(c,[(-74,-150),(0,-178),(74,-150),(82,-90),(50,-30),(0,-14),(-50,-30),(-82,-90)],P,10,.17,lambda c:(cor(c,(130,190,240),.42 if frio else 0),c.rectangle(-120,-60,240,80),c.fill(),cor(c,(240,104,110),.5),c.new_path(),c.arc(-52,-62,15,0,7),c.fill(),c.new_path(),c.arc(52,-62,15,0,7),c.fill()))
    if k!=1: risco(c,[(-74,-134),(-20,-164),(30,-160),(76,-130)],26,HB)
    for s in(-1,1): olho(c,s*31,-96,22,24 if frio else 22,0,.1 if frio else .5,8,0 if frio else .45,7); risco(c,[(s*50,-134+(6 if frio else 0)),(s*16,-(144 if frio else 130))],10,HB)
    if frio: ret(c,-27,-58,54,24,9,(255,255,255),7); [risco(c,[(u,-54),(u,-38)],4) for u in(-13,0,13)]
    else: risco(c,[(-20,-46),(20,-48)],7)
    c.restore(); balde(c,frio,t)
    if frio: [risco(c,[(s*(118+10*q),-60+q*40),(s*(130+10*q),-40+q*40),(s*(118+10*q),-20+q*40)],7,(255,255,255)) for s in(-1,1) for q in(0,1)]
def _cab(k,doente):   # cabecinha 64 px
    s,c=S(150,150); (elip(c,75,75,71,71,(255,92,104),0) if doente else None); c.translate(75,80); P=((222,168,132),(126,80,58),(244,198,164),(176,116,80))[k%4]; H_=((44,30,44),(24,16,26),(206,112,56),(110,64,50),(230,190,90))[k%5]; elip(c,0,-12,58,56,H_,8); elip(c,0,4,48,48,P,8)
    if k%3==0: risco(c,[(-46,-14),(0,-36),(46,-14)],15,H_)
    if doente: elip(c,0,15,18,17,(255,40,60),6); [risco(c,[(s*28,-6),(s*18,0),(s*28,8)],7) for s in(-1,1)]; elip(c,-12,36,6,10,(150,226,255),5); elip(c,8,40,6,10,(150,226,255),5)
    else: [elip(c,s*17,0,6,7,INK,0) for s in(-1,1)]; risco(c,[(-13,22),(13,22)],6)
    return cv2.resize(A(s),(66,66),interpolation=cv2.INTER_AREA)
CBN=[_cab(k,0) for k in range(20)]; CBD=[_cab(k,1) for k in range(20)]
def _cbg(k): l=_cab(k,1); return l
def guarda(c,t,frio):   # globulo branco porteiro
    c.save(); c.translate(5*math.sin(t*70)*frio,0); c.scale(1-.24*frio,1-.34*frio); forma(c,[(-96,-60),(-40,-128),(50,-126),(104,-50),(96,60),(40,120),(-50,122),(-102,54)],mc((250,250,255),(170,206,240),frio),11,.18,lambda c:[elip(c,x,y,r,r,(214,220,240),0) for x,y,r in((40,60,26),(-60,40,18),(60,-10,14))]); [(tubo(c,[(s*50,112),(s*52,156)],20,(120,130,170)),tubo(c,[(s*92,0),(s*(136-40*frio),(40-60*frio)),(s*(120-70*frio),84-70*frio)],22,mc((250,250,255),(170,206,240),frio))) for s in(-1,1)]
    [olho(c,s*32,-30,24,26,0,.2,9,.0 if frio<.6 else 1,8) for s in(-1,1)]; [risco(c,[(s*56,-66+8*frio),(s*14,-54-10*frio)],11) for s in(-1,1)]; risco(c,[(-20,22),(20,22)] if frio<.4 else [(-22,24),(-10,16),(0,26),(12,16),(22,24)],8); ret(c,-88,-150,176,46,12,(40,46,86),9); ret(c,-108,-112,216,18,8,(40,46,86),8); c.restore()
