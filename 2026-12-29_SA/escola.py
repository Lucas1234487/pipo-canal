# escola suméria: sala, fiscal com a vara, aluno com a tabuleta; mosaico no estilo do Estandarte de Ur; estatueta
import os,sys; P1=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[P1,os.path.dirname(P1)+'/2026-12-28_SA']
from tracos import *
PEL,PAL,BAR=(178,112,74),(204,136,92),(212,146,96); CRE,VRM,LAP,OUR=(246,234,204),(196,58,48),(30,60,136),(236,178,70)
def cunha(c,x,y,a,s,q=(120,70,46)): c.save(); c.translate(x,y); c.rotate(a); c.scale(s,s); c.new_path(); c.move_to(-9,-9); c.line_to(9,-9); c.line_to(1.6,5); c.line_to(1.2,26); c.line_to(-1.2,26); c.line_to(-1.6,5); c.close_path(); cor(c,q); c.fill(); c.restore()
def escrita(c,x,y,w,h,s=1.,seed=1,q=(120,70,46),lin=None):
    r=np.random.default_rng(seed); ly=int(h//(46*s))
    for j in range(ly):
        yy=y+j*46*s; xx=x; risco(c,[(x-6*s,yy+38*s),(x+w+4*s,yy+38*s)],2.4*s,q+(.55,) if len(q)==3 else q)
        while xx<x+w-14*s:
            for _ in range(int(r.integers(2,5))): cunha(c,xx+r.uniform(0,20)*s,yy+r.uniform(4,14)*s,(0,-math.pi/2,.7)[int(r.integers(0,3))],s*r.uniform(.7,.95),q)
            xx+=r.uniform(34,46)*s
def tabuleta(c,x,y,e=1.,ang=0.,rabisco=False,quebra=0.):
    c.save(); c.translate(x,y); c.rotate(ang); c.scale(max(e,.001),max(e,.001)); P=[(-92,-118),(60,-124),(70,-86),(100,-78),(96,116),(0,126),(-96,118)]
    def corpo(P_,cl=None): forma(c,P_,BAR,9,.08,lambda c:(cor(c,(182,116,72)),c.rectangle(56,-200,80,400),c.fill(),(rab() if rabisco else escrita(c,-72,-98,140,196,.86,3))))
    def rab(): elip(c,-6,-8,58,58,None,7); [elip(c,-6+s*22,-24,7,9,(120,70,46),0) for s in(-1,1)]; risco(c,[(-34,8),(-6,30),(24,6)],7,(120,70,46)); forma(c,[(-10,24),(8,20),(10,48),(-6,50)],(224,96,96),5); [risco(c,[(-6+math.cos(a)*66,-8+math.sin(a)*66),(-6+math.cos(a)*84,-8+math.sin(a)*84)],6,(120,70,46)) for a in np.arange(9)*.698]
    if quebra<=0: corpo(P)
    else:
        for s in(-1,1): c.save(); c.translate(s*quebra*46,quebra*22); c.rotate(s*quebra*.34); c.new_path(); [c.line_to(*p) for p in((s*200,-260),(s*200,260),(8,260),(-16,60),(20,0),(-14,-60),(6,-260))]; c.close_path(); c.clip(); corpo(P); c.restore()
    c.restore()
def _sala():
    s,c=S(); c.set_source(grad(0,300,0,1500,(0,(236,184,122)),(1,(190,122,86)))); c.paint(); r=np.random.default_rng(6)
    for k,y in enumerate(range(380,1330,86)):
        for x in range(-90 if k%2 else 0,W+90,172):
            if r.random()<.62: ret(c,x+5,y+5,162,76,12,(255,214,150,.20) if r.random()<.5 else (120,60,40,.14),0)
    ret(c,392,480,250,300,20,(120,196,226),11); forma(c,[(404,776),(470,690),(560,700),(630,776)],(226,196,120),0); tubo(c,[(560,776),(552,650),(566,590)],15,(150,100,60),6); [forma(c,[(566,592),(566+math.cos(a)*50,592+math.sin(a)*42-14),(566+math.cos(a)*86,592+math.sin(a)*62)],(70,160,90),5,.2) for a in(-2.9,-2.3,-1.4,-.7,-.1,.5,2.6)]; ret(c,392,480,250,300,20,None,11); risco(c,[(380,790),(654,790)],20,(150,92,62))
    ret(c,880,560,240,18,4,(150,92,62),8); [tabuleta(c,x,510,.36,g) for x,g in((920,.06),(1000,-.05),(1066,.1))]; return A(s)
def _luz():
    s,c=S(); c.new_path(); [c.line_to(*p) for p in((400,488),(634,488),(300,1500),(-260,1500))]; c.close_path(); c.set_source(grad(500,480,100,1500,(0,(255,226,150,.42)),(1,(255,200,110,0)))); c.fill(); return cv2.GaussianBlur(A(s),(41,41),0)[...,:3]
def _banco():
    s,c=S(); ret(c,-40,1290,1160,700,16,grad(0,1290,0,1920,(0,(206,140,96)),(.07,(170,106,74)),(1,(104,62,58))),12); ret(c,-40,1290,1160,46,10,(232,176,124),11); [ret(c,60+k*250,1560,170,250,14,(140,84,64),8) for k in range(4)]; [elip(c,145+k*250,1690,40,40,LAP,7) for k in range(4)]; elip(c,930,1284,84,26,(120,190,214),10); c.save(); c.new_path(); c.rectangle(0,1284,1080,60); c.clip(); elip(c,930,1284,84,60,(206,140,96),10); c.restore(); elip(c,930,1282,70,17,(120,190,214),6); tubo(c,[(700,1300),(800,1282)],10,(226,196,120),5); return A(s)
SALA,LUZS,BANCO=_sala(),_luz(),_banco(); VIN=(np.clip(1.14-((np.arange(W)[None]-540)**2/1300**2+(np.arange(H)[:,None]-1000)**2/1500**2),.4,1)*255).astype(np.uint8); VIN=cv2.merge([VIN]*3)
def pol(a,l): return l*math.cos(math.radians(a)),l*math.sin(math.radians(a))
def fiscal(c,t,g=0.,boca='grita',susto_=0.,mole=0.,olha=-.8):   # g: 0 = vara no alto, 1 = na mesa
    U,F,V=mix(-135,-240,g),mix(-95,-215,g),mix(-120,-185,g)+mole*150; S0=(-128,84); a=pol(U,150); E0=(S0[0]+a[0],S0[1]+a[1]); a=pol(F,140); M0=(E0[0]+a[0],E0[1]+a[1]); a=pol(V,300); PT=(M0[0]+a[0],M0[1]+a[1]); tr_=[(-150,6),(150,6),(196,120),(214,420),(230,760),(-230,760),(-214,420),(-196,120)]
    tubo(c,[(122,84),(236,190),(150,300)],70,PEL,10); mao_punho(c,140,304,42,PEL); forma(c,tr_,PEL,11,.12,lambda c:(cor(c,(140,82,58)),c.rectangle(110,-20,200,900),c.fill()))
    def pelo(c):
        for j in range(8):
            for k in range(9): x,y=-250+k*62+(31 if j%2 else 0),140+j*74; forma(c,[(x-32,y),(x+32,y),(x+20,y+74),(x,y+94),(x-20,y+74)],CRE if (j+k)%3 else (232,214,176),5,.12)
    c.save(); suave(c,tr_,True,.12); c.clip(); suave(c,[(-260,250),(-120,196),(60,120),(210,10),(300,40),(300,900),(-300,900)],True,.1); c.clip(); pelo(c); c.restore(); risco(c,[(-206,250),(-110,206),(60,122),(176,22)],11,VRM)
    c.save(); c.rotate(math.radians(-5-6*g)); c.translate(0,-6*math.sin(t*3)-10*susto_)
    for s in(-1,1): elip(c,s*142,-150,28,38,PEL,10); elip(c,s*150,-98,16,20,OUR,7)
    forma(c,[(-128,-196),(-96,-286),(0,-318),(96,-286),(128,-196),(130,-90),(80,0),(-80,0),(-130,-90)],PEL,11,.17,lambda c:(cor(c,(140,82,58)),c.new_path(),c.arc(140,-150,86,0,7),c.fill(),cor(c,(255,226,190),.55),c.new_path(),c.ellipse(0,0,1,1) if 0 else c.arc(-44,-268,24,0,7),c.fill()))
    BB=[(-134,-108),(-108,-86),(-52,-78),(0,-74),(52,-78),(108,-86),(134,-108),(132,20),(100,120),(-100,120),(-132,20)]; forma(c,BB,(34,26,44),11,.08,lambda c:[(c.new_path(),c.arc(-112+k*38+(19 if j%2 else 0),-66+j*34,14,.4,5.6),cor(c,(86,70,100)),c.set_line_width(6),c.stroke()) for j in range(6) for k in range(7)])
    for s in(-1,1): olho(c,s*54,-176,42,40+12*susto_,olha,.35-.3*susto_,13,b=8); forma(c,[(s*54-48,-226),(s*54+48,-226),(s*(54+44),-196+(0 if s>0 else 0)),(s*(54-44),-172-30*susto_)],PEL,0,.03) if susto_<.5 else None
    risco(c,[(-104,-222-20*susto_),(-54,-218-26*susto_),(0,-190-36*susto_),(54,-218-26*susto_),(104,-222-20*susto_)],25,(34,26,44)); forma(c,[(-10,-172),(12,-172),(34,-108),(14,-92),(-22,-94),(-30,-110)],PEL,8,.14)
    if boca=='grita': forma(c,[(-50,-66),(0,-74),(50,-66),(44,2),(0,16),(-44,2)],(120,20,48),9,.14,lambda c:(cor(c,(255,255,255)),c.rectangle(-60,-84,120,30),c.fill(),cor(c,(244,96,110)),c.new_path(),c.arc(0,20,34,0,7),c.fill()))
    elif boca=='serra': ret(c,-44,-62,88,36,14,(255,255,255),8); [risco(c,[(u,-58),(u,-30)],5) for u in(-22,0,22)]
    else: elip(c,0,-36,24,30,(120,20,48),8)
    c.restore(); tubo(c,[S0,E0,M0],70,PEL,10,.10); q=mix(.45,.5,g); b=(S0[0]+(E0[0]-S0[0])*.62,S0[1]+(E0[1]-S0[1])*.62); elip(c,*b,42,42,OUR,8)
    if mole>.02: a=pol(V-60*mole,150); m2=(M0[0]+a[0],M0[1]+a[1]); tubo(c,[(M0[0]-a[0]*.2,M0[1]-a[1]*.2),m2,(m2[0]-60,m2[1]+130*mole)],20,(150,96,54),8)
    else: a=pol(V,60); tubo(c,[(M0[0]-a[0],M0[1]-a[1]),PT],20,(150,96,54),8,.0); [elip(c,mix(M0[0],PT[0],u),mix(M0[1],PT[1],u),13,13,(170,112,66),6) for u in(.35,.7)]
    mao_punho(c,*M0,44,PEL)
def aluno(c,t,est='medo',olhar=(.8,-.4),pr=16,quebra=0.,tonto=0.,oculos_y=None,suor=1.,corre=0.):
    up=est=='pula'; tub=(0,170) if est!='feia' else (10,-150); forma(c,[(-74,4),(74,4),(150,48),(186,190),(196,430),(206,700),(-206,700),(-196,430),(-186,190),(-150,48)],CRE,10,.12,lambda c:(cor(c,(214,196,158)),c.rectangle(96,0,200,800),c.fill(),cor(c,VRM),c.rectangle(-300,330,600,40),c.fill())); risco(c,[(-72,6),(0,60),(72,6)],14,VRM); tubo(c,[(0,24),(0,-50)],82,PAL,10)
    c.save(); c.rotate(.05*math.sin(t*2.2)+.10*math.sin(t*26)*tonto); [elip(c,s*158,-206,28,40,PAL,10) for s in(-1,1)]; forma(c,[(-146,-300),(-80,-372),(0,-386),(80,-372),(146,-300),(160,-206),(118,-88),(0,-40),(-118,-88),(-160,-206)],PAL,10,.17,lambda c:(cor(c,(164,98,66)),c.new_path(),c.arc(164,-150,108,0,7),c.fill(),cor(c,(150,104,84),.55),c.new_path(),c.arc(0,-420,150,0,7),c.fill(),cor(c,(236,96,84),.4),c.new_path(),c.arc(-98,-136,30,0,7),c.fill(),c.new_path(),c.arc(98,-136,30,0,7),c.fill()))
    T_=[(-62,-376,46),(-6,-404,54),(56,-380,46),(-34,-428,38),(30,-432,40)]; [elip(c,x,y,r,r,INK,18) for x,y,r in T_]; [elip(c,x,y,r,r,(48,30,52),0) for x,y,r in T_]; [(c.new_path(),c.arc(x-4,y-4,r*.55,3.6,5.2),cor(c,(96,66,104)),c.set_line_width(8),c.stroke()) for x,y,r in T_]
    for s in(-1,1):
        if tonto>.5: elip(c,s*64,-226,54,60,(255,255,255),8); P=[(s*64+math.cos(a+t*9*s)*a*5.2,-226+math.sin(a+t*9*s)*a*5.6) for a in np.arange(.4,8.4,.35)]; risco(c,P,7)
        else: olho(c,s*64,-226,54,63,*olhar,pr)
        risco(c,[(s*118,-300),(s*72,-318-(16 if oculos_y is None else 0)),(s*28,-334 if oculos_y is None else -300)],18,(48,30,52))
    risco(c,[(-4,-176),(13,-155),(-4,-147)],8)
    if est=='fala': forma(c,[(-96,-112),(-60,-126),(-26,-112),(-34,-76),(-62,-66),(-90,-80)],(120,20,48),8)
    elif est=='feliz': forma(c,[(-62,-122),(0,-112),(62,-122),(44,-72),(0,-58),(-44,-72)],(120,20,48),9,.14,lambda c:(cor(c,(255,255,255)),c.rectangle(-70,-130,140,32),c.fill()))
    elif est=='pula': forma(c,[(-40,-120),(0,-128),(40,-120),(34,-74),(0,-62),(-34,-74)],(120,20,48),9)
    else: forma(c,[(-52,-104),(-18,-114),(20,-106),(52,-114),(46,-78),(16,-84),(-18,-74),(-48,-80)],(255,255,255),8); risco(c,[(-48,-93),(-18,-97),(18,-93),(48,-97)],5)
    if oculos_y is not None:
        c.save(); c.translate(0,oculos_y); [forma(c,[(s*8,-258),(s*122,-262),(s*118,-196),(s*70,-184),(s*18,-200)],(22,18,30),7,.08) for s in(-1,1)]; risco(c,[(-20,-250),(20,-250)],16); [risco(c,[(s*64-26,-240),(s*64+2,-208)],8,(120,140,200)) for s in(-1,1)]; c.restore()
    if suor>0: 
        for x,y,a in((-188,-310,0),(192,-330,.4)): u=(t*1.1+a)%1; elip(c,x+(-14 if x<0 else 14)*u,y+60*u,11*suor,17*suor,(150,226,255),6)
    c.restore()
    if est=='pula': tb=(0,-480); [tubo(c,[(s*140,80),(s*196,-90),(s*82,-420)],58,PAL,9) for s in(-1,1)]; tabuleta(c,*tb,.8,.05*math.sin(t*20)); [mao_punho(c,s*84,-430,34,PAL) for s in(-1,1)]
    elif est!='feliz': tabuleta(c,*tub,1.14 if est=='feia' else 1.02,.04*math.sin(t*4),est=='feia',quebra); [tubo(c,[(s*142,82),(s*214,250),(s*(106+quebra*40),tub[1]+30)],58,PAL,9) for s in(-1,1)]; [mao_punho(c,s*(104+quebra*40),tub[1]+26,34,PAL) for s in(-1,1)]
    else: [tubo(c,[(s*142,82),(s*230,230),(s*150,336)],58,PAL,9) for s in(-1,1)]; [mao_punho(c,s*146,336,38,PAL) for s in(-1,1)]
def estrela(c,x,y,r,g=0.):
    for k,q,b in((1.,VRM,9),(.74,(255,208,64),0),(.44,(255,250,232),0)): forma(c,[(x+math.cos(g+i*math.pi/9)*r*k*(1 if i%2 else .58),y+math.sin(g+i*math.pi/9)*r*k*(1 if i%2 else .58)) for i in range(18)],q,b,.02)
# ---------- mosaico (Estandarte de Ur)
def _mos():
    r=np.random.default_rng(12); im=np.full((H,W+120,3),(70,30,14),np.uint8); y=-10
    while y<H:
        h=int(r.integers(26,40)); x=-int(r.integers(0,40))
        while x<W+120: w=int(r.integers(28,70)); v=r.uniform(.72,1.16); q=np.array([150,66,30])*v+r.normal(0,5,3)+(np.array([40,34,8]) if r.random()<.10 else 0); cv2.fillPoly(im,[np.int32([[x+2,y+2+r.integers(0,3)],[x+w-2,y+2],[x+w-2+r.integers(-2,2),y+h-2],[x+2,y+h-2-r.integers(0,3)]])],np.clip(q,0,255).tolist(),cv2.LINE_AA); x+=w
        y+=h
    s,c=S(W+120,H)
    for y0 in(392,1236):
        c.rectangle(-5,y0,W+130,92); cor(c,INK); c.fill()
        for k in range(16): x=k*78-10; forma(c,[(x,y0+10),(x+70,y0+10),(x+35,y0+82)],(196,58,48),0,.01); forma(c,[(x+42,y0+82),(x+110,y0+82),(x+76,y0+12)],CRE,0,.01)
        for z in(y0-6,y0+86): c.rectangle(-5,z,W+130,12); cor(c,OUR); c.fill()
    return poe_x(im,A(s))
def poe_x(im,l): a=cv2.cvtColor(255-l[...,3],cv2.COLOR_GRAY2BGR); return cv2.add(cv2.multiply(im,a,scale=1/255.),l[...,:3])
MOS=_mos(); CON=(250,240,214); LI=(74,44,40)
def saia(c,x,y,w,h,q=CON,q2=(230,212,176),n=5):
    for j in range(n):
        for k in range(6): u=x-w/2+w*(k+.5)/6; forma(c,[(u-w/11,y+h*j/n),(u+w/11,y+h*j/n),(u+w/15,y+h*(j+.95)/n),(u,y+h*(j+1.15)/n),(u-w/15,y+h*(j+.95)/n)],q if (j+k)%2 else q2,3.5,.12)
def perfil_m(c,x,y,s,e=1.,cab=False,barba=False):   # cabeca de perfil em concha, olhando para s
    c.save(); c.translate(x,y); c.scale(s*e,e); forma(c,[(-52,-60),(-20,-92),(34,-88),(60,-52),(62,-24),(100,10),(66,20),(72,44),(40,72),(4,74),(6,112),(-52,112),(-48,40),(-62,-10)],CON,7,.13); elip(c,26,-24,21,15,(255,255,255),5); elip(c,30,-24,9,9,LAP,0); risco(c,[(2,-48),(28,-54),(54,-46)],7,LI); risco(c,[(38,44),(62,40)],5,LI); elip(c,-28,0,11,17,None,5)
    if cab: [elip(c,a,b,24,24,(48,30,52),4) for a,b in((-34,-92),(0,-108),(34,-98))]
    if barba: forma(c,[(74,38),(66,120),(30,150),(4,120),(8,62),(40,60)],(48,30,52),6,.1); [risco(c,[(18+k*16,78),(20+k*14,124)],4,(120,100,130)) for k in range(3)]
    c.restore()
def pessoa_m(c,x,y,s,e=1.,h=360,cab=False,barba=False,braco=(120,-10),t=0.,manto=None):   # em pe, pes em y
    c.save(); c.translate(x,y); c.scale(s*e,e); [forma(c,[(a-16,-60),(a+16,-60),(a+14,-14),(a+54,-10),(a+54,2),(a-18,2)],CON,6,.05) for a in(-34,30)]; saia(c,0,-h*.62,150,h*.5); forma(c,[(-62,-h*.97),(52,-h*.97),(64,-h*.58),(-66,-h*.58)],CON,7,.08)
    if manto: forma(c,[(-76,-h*1.),(64,-h*1.),(86,-60),(-92,-60)],manto,8,.06); [flor(c,a,b,13,OUR,(255,246,220)) for a,b in((-40,-h*.8),(30,-h*.7),(-30,-h*.5),(40,-h*.4),(-46,-h*.24),(20,-h*.2))]
    tubo(c,[(10,-h*.86),(70,-h*.70),(braco[0],-h*.70+braco[1])],30,CON,6); elip(c,braco[0],-h*.70+braco[1],20,20,CON,6); c.restore(); perfil_m(c,x-4*s*e,y-h*e-92*e,s,e,cab,barba)
def lira(c,x,y,e): c.save(); c.translate(x,y); c.scale(max(e,.001),max(e,.001)); forma(c,[(-80,60),(80,60),(96,10),(-60,0)],OUR,7,.06); tubo(c,[(-66,6),(-78,-150)],15,VRM,6); tubo(c,[(74,14),(84,-150)],15,VRM,6); tubo(c,[(-96,-150),(104,-150)],17,OUR,6); [risco(c,[(-50+k*26,8),(-54+k*28,-146)],4,CON) for k in range(5)]; forma(c,[(92,10),(142,-6),(150,20),(120,40),(94,40)],CON,6,.1); c.restore()
