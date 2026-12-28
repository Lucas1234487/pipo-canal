# linha do tempo do short curto de Cuba: o laco (25,2 s). python3 filme.py folha|grande saida.jpg t t t | corpo saida.mkv A q0 q1
from laco import *
B='/tmp/cuba2'; TM=json.load(open(B+'/timing.json')); FIM=25.2
T1,C1,C2,C3,C4,T2,T3,T4,T5=4.60,7.56,8.36,9.30,10.16,11.58,14.30,17.16,20.72
def tag(tx,q=VERM_,z=66,qt=(255,255,255)): return lado(tx,q,z,qt)
def pipin(im,t,x=950,y=1850,e=.36,boca='o',olhar='esq',p=0.,luz=1.): return com_pipo(im,x=x,y=y,esc=e,t=t,boca=boca,olhar=olhar,pula=p,luz=luz)
def zum(im,z,cx,cy,sh=(0,0)): M=cv2.getRotationMatrix2D((cx,cy),0,z); M[:,2]+=sh; return cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
def pop(im,l,x,y,t,t0,e=1.,g=0.): return cola(im,l,x,y,e*mola(t,t0,14,9),g) if t>t0 else im
def entra(im,l,x,y,t,t0,e=1.,g=0.): return cola(im,l,x,y,e*sm(t0,t0+.13,t)*(1+.06*math.exp(-max(0,t-t0-.13)*14)),g) if t>t0 else im
def fecha(im,t,ini,sh=(0,0),z=1.02,f=.4): return move(clarao(im,t,ini,.09,f),sh,z)
def chicote(im,t,t0,s=1,d=.12):   # passagem rapida de lado
    if not 0<=t-t0<d: return im
    k=(1-(t-t0)/d)**2; n=int(260*k)|1; im=cv2.warpAffine(im,np.float32([[1,0,s*620*k],[0,1,0]]),(W,H),borderMode=cv2.BORDER_REPLICATE); return cv2.blur(im,(max(1,n),1))
# 1. a corrida
JOGA,PEGA=3.42,3.92
def corrida(t):
    f=max(0,t-PEGA); d=900*min(t,PEGA)+(210*(1-math.exp(-f*5)) if f else 0); sh=tremor(t,[(PEGA,40)]); im=POENTE.copy(); im=poe(im,rola(NUV,d*.10+200)); im=poe(im,rola(ILHO,d*.42+100)); bob=lambda a:-26*abs(math.sin(t*11+a))
    cx=722+(20*math.sin(t*2.3) if not f else 20*math.sin(PEGA*2.3)-50*(1-math.exp(-f*9))); cy=1284+(8*math.sin(t*13) if not f else 0); tx=276-20*math.sin(t*2.3+.6)-(26*(1-math.exp(-f*8)) if f else 0); ty=850+(bob(0) if not f else 20*(1-math.exp(-f*9))); e,ei=.58,.86
    s,c=S(); mar_(c,t,d); br='gira' if t<JOGA else 'joga' if t<PEGA else 'puxa'
    c.save(); c.translate(tx,ty); c.scale(e,e); h=corredor(c,t,1. if not f else 0.,br,1.-math.exp(-f*9) if f else 0.,(.75,.25)); c.restore(); hx,hy=tx+h[0]*e,ty+h[1]*e
    # a corda antes de pegar
    if t<PEGA:
        k=min(1,max(0,(t-JOGA)/(PEGA-JOGA))); L=(mix(hx+20 if k==0 else tx+190,cx-26,k),mix(hy-74 if k==0 else ty-250,cy-6,k*k)-40*math.sin(math.pi*k)); rx,ry=mix(152,60,k),mix(38,112,k); a0=-t*16
        if k==0: corda_(c,[(hx,hy),(hx-8,hy-34),(L[0]-24+40*math.cos(t*16),L[1]+34)],13)
        else: corda_(c,[(hx,hy),((hx+L[0])/2,(hy+L[1])/2+60*(1-k)),(L[0]-rx*.9,L[1]+10)],13)
        corda_(c,elipse_pts(*L,rx,ry,.08*(1-k)+.05*math.sin(t*9),26,a0),13)
    else: corda_(c,[(cx-30+math.cos(a)*36,cy-4+math.sin(a)*104) for a in np.linspace(math.pi/2,3*math.pi/2,12)],13)
    # corrente, bola e ilha
    s2,c2=S(); c2.save(); c2.translate(cx,cy); c2.scale(ei,ei); a1=ilha(c2,t,1. if not f else .9,(-.7,-.1) if t<PEGA else (-.6,.2),'medo' if t<PEGA else 'grita',1. if t<PEGA else 0.,0.,(.10*math.exp(-f*6)*math.cos(f*34) if f else 0.)); c2.restore(); ax,ay=cx+a1[0]*ei,cy+a1[1]*ei
    bx,by=cx-318+14*math.sin(t*6),1424-(54*abs(math.sin(t*6.5)) if not f else 0); elos(c,[(mix(ax,bx+60,u),mix(ay,by-20,u)+30*math.sin(math.pi*u)) for u in np.linspace(0,1,6)],.9); bola(c,bx,by,0,70); pingos(c,bx,by+70,t,8,1.,4); pingos(c,cx+150,1444,t,9,.9,1); pingos(c,tx+60,1424,t,8,1.1,2) if not f else pingos(c,cx-60,1444,t,12,1.2,7)
    im=poe(im,A(s)); im=poe(im,A(s2)); s,c=S()
    if f:
        corda_(c,[(cx-30+math.cos(a)*36,cy-4+math.sin(a)*104) for a in np.linspace(-math.pi/2,math.pi/2,12)],13); v=16*math.exp(-f*5)*math.sin(f*70); corda_(c,[(hx,hy),((hx+cx-60)/2,(hy+cy)/2+v),(cx-60,cy+6)],13)
        if f<.26: [risco(c,[(cx-30+math.cos(g)*(130+300*f),cy+math.sin(g)*(130+300*f)),(cx-30+math.cos(g)*(180+520*f),cy+math.sin(g)*(180+520*f))],13,(255,255,255,1-f/.26)) for g in np.arange(-3.1,.1,.34)]
    im=poe(im,A(s)); im=pipin(im,t,x=140,y=1880,e=.32,boca='o' if t>3.3 else 'reta',olhar='dir' if t<4.2 else 'camera',p=20*abs(math.sin(t*9))*(t<PEGA)); z=1.0+.05*sm(0,3.3,t)+.07*sm(PEGA-.05,PEGA+.12,t); im=zum(im,z,560,1240,sh); return clarao(im,t,PEGA,.08,.5)
# 2. a festa
MIA=MIAMI if 'MIAMI' in globals() else None; NEON=letra('MIAMI',mont(900,210),(255,240,250),16,(236,40,140)); R1=np.random.default_rng(17); CONF=[(R1.uniform(0,W),R1.uniform(0,1),R1.uniform(200,460),[(255,220,90),(90,220,230),(255,120,150),(255,255,255),(120,240,150)][int(R1.integers(5))]) for _ in range(110)]
def confete(c,t,n=110,v=1.): [(c.save(),c.translate(x+34*math.sin(t*3+x),(q0*H+t*q*v)%H),c.rotate(t*6+x),c.scale(1,.35+.65*abs(math.cos(t*7+x))),c.rectangle(-11,-8,22,16),cor(c,cr),c.fill(),c.restore()) for x,q0,q,cr in CONF[:n]]
GENTE=[MOCA,HOMV,JOVE,MULH,MOCO]+HOJE
def _spr(P,pose,t=.3):
    bs={0:([(-126,80),(-230,10),(-200,-150)],[(126,80),(230,10),(196,-150)]),1:([(-126,80),(-240,60),(-236,-60)],[(126,80),(230,-10),(230,-190)]),2:([(-126,80),(-230,-10),(-236,-190)],[(126,80),(240,60),(236,-60)])}[pose]
    s,c=S(660,1130); c.translate(330,470); pessoa(c,t,P,(0,-.1),('ri','grita','ri')[pose],-.6,be=bs[0],bd=bs[1]); return A(s)
SPR=[[_spr(P,k) for k in(0,1,2)] for P in GENTE]
def povo(im,j,x,y,e,t,f): b=abs(math.sin(t*7.4+f)); return cola(im,SPR[j%len(SPR)][(0,1,0,2)[int(t*3.7/math.pi*2+f)%4] if e>.3 else 0],x,y-70*e*b,e,3*math.sin(t*7.4+f))
def feixes(im,t,L=((120,(255,60,160)),(420,(60,200,255)),(700,(255,200,60)),(980,(150,90,255))),y0=1420,k=.20):
    s,c=S(); 
    for i,(x,q) in enumerate(L): a=-math.pi/2+.42*math.sin(t*1.6+i*1.7); c.new_path(); c.move_to(x,y0); c.line_to(x+math.cos(a-.10)*1700,y0+math.sin(a-.10)*1700); c.line_to(x+math.cos(a+.10)*1700,y0+math.sin(a+.10)*1700); c.close_path(); cor(c,tuple(int(v*k) for v in q)); c.fill()
    return cv2.add(im,A(s)[...,:3])
def miami(t):
    u=sm(T1,6.7,t); im=MIAMI.copy(); im=feixes(im,t); im=cola(im,NEON,540,470,1.+.02*math.sin(t*20),-3); im=soma(im,[(540,470,330,(110,20,70),.8+.25*math.sin(t*20))])
    for i in range(10): im=povo(im,i*3+1,-20+i*122,1296,.30,t,i*1.3)
    for i in range(7): im=povo(im,i*2,10+i*178,1400,.46,t,i*2.1+.5)
    s,c=S(); [mastro(c,x,1560-26*abs(math.sin(t*7.4+k)),640+70*k,b_cuba,250,158,t+k) for k,x in enumerate((70,720))]; confete(c,t); im=poe(im,A(s))
    for i,(x,j,e) in enumerate(((150,1,.80),(930,0,.80),(540,2,.98))): im=povo(im,j,x,1500 if i<2 else 1545,e,t,i*1.1)
    return clarao(zum(im,mix(1.42,1.03,u),540,mix(300,1150,u)),t,T1,.12,.7)
R4=[luzes(540,900,a,b) for a,b in(((255,110,170),(140,20,90)),((110,190,255),(20,60,150)),((255,206,90),(220,110,30)),((190,130,255),(70,26,130)))]
GR=[letra(x,mont(900,z),(255,255,255),20) for x,z in(('PANELA!',190),('BANDEIRA!',158),('BUZINA!',190),('CHAMPANHE!',140))]
def conversivel(c,t):
    b=8*abs(math.sin(t*15)); [elip(c,x,96,92,92,(34,30,46),12) or elip(c,x,96,48,48,(214,220,234),9) or elip(c,x,96,16,16,(226,54,66),6) for x in(-270,270)]; c.save(); c.translate(0,-b)
    forma(c,[(-470,40),(-478,-30),(-440,-70),(-250,-92),(-150,-100),(230,-100),(300,-84),(452,-128),(486,-110),(470,40),(440,92),(-440,92)],(60,190,190),13,.07,lambda c:(cor(c,(246,248,250)),c.rectangle(-500,-26,1000,58),c.fill(),cor(c,(40,150,156)),c.rectangle(-500,60,1000,60),c.fill())); forma(c,[(-190,-96),(-120,-232),(-96,-232),(-140,-96)],(190,230,246),10,.02); elip(c,-452,-24,30,34,(255,246,190),10); ret(c,-500,46,120,30,12,(214,220,234),9); ret(c,400,46,110,30,12,(214,220,234),9); [elip(c,470,-60,15,20,(226,54,66),7)]; risco(c,[(-60,-60),(-60,70)],6,(36,120,130)); risco(c,[(130,-60),(130,70)],6,(36,120,130)); c.restore(); return b
def closes(t):
    if t<C2:
        im=R4[0].copy(); k=abs(math.sin((t-7.60)*15.7)); s,c=S(); c.save(); c.translate(500,1120+10*k); c.scale(3.1,3.1); panela(c,0,0,-.05+.04*k); c.restore(); c.save(); c.translate(860-150*(1-k),1010-60*k); c.rotate(-.95+.55*k); c.scale(2.6,2.6); colher(c,0,0); c.restore(); [estrela(c,690,880,120*(1-k*2),t*4)] if k<.4 else None; [risco(c,[(500+math.cos(g)*330,1010+math.sin(g)*280),(500+math.cos(g)*(390+50*k),1010+math.sin(g)*(340+50*k))],15,(255,255,255,.9)) for g in(-2.9,-2.5,-2.1)]; im=poe(im,A(s)); return chicote(entra(im,GR[0],540,430,t,7.70,1.,-3),t,C1,1)
    if t<C3:
        im=R4[1].copy(); s,c=S(); c.save(); c.translate(110,0); mastro(c,0,1980,1420,b_cuba,940,640,t*1.25,26); c.restore(); confete(c,t,60,1.6); im=poe(im,A(s)); return chicote(entra(im,GR[1],540,430,t,8.48,1.,2),t,C2,-1)
    if t<C4:
        im=R4[2].copy(); x=520+40*math.sin(t*3); s,c=S(); [mastro(c,x+a,1130,430,b_cuba,220,140,t+a) for a in(-20,330)]; im=poe(im,A(s)); b=8*abs(math.sin(t*15))
        for j,(dx,k) in enumerate(((20,2),(230,0),(130,3))): im=cola(im,SPR[k][j%2],x+dx,1190-b-20*abs(math.sin(t*9+j)),.60,3*math.sin(t*9+j))
        im[1290:1470]=R4[2][1290:1470]; s,c=S(); c.save(); c.translate(x,1290); conversivel(c,t); c.restore(); [(c.new_path(),c.arc(x-470,1262,60+k*56+((t*300)%56),math.pi-.55,math.pi+.55),cor(c,(255,255,255,.9-.2*k)),c.set_line_width(15),c.stroke()) for k in(0,1,2)]; c.rectangle(0,1470,W,460); cor(c,(120,70,60)); c.fill(); risco(c,[(0,1470),(W,1470)],12); im=poe(im,A(s)); return chicote(entra(im,GR[2],540,430,t,9.42,1.,-2),t,C3,1)
    im=R4[3].copy(); P=10.74; f=max(0,t-P); s,c=S(); tr=5*math.sin(t*60)*(t<P); c.save(); c.translate(500+tr,1480); c.rotate(.26)
    forma(c,[(-130,300),(-136,-60),(-120,-200),(-52,-330),(-46,-520),(46,-520),(52,-330),(120,-200),(136,-60),(130,300)],(40,96,66),14,.06,lambda c:(cor(c,(26,70,50)),c.rectangle(50,-600,200,1000),c.fill(),cor(c,(255,255,255,.35)),c.rectangle(-100,-150,24,420),c.fill())); ret(c,-126,-60,252,190,8,(255,240,206),11); [risco(c,[(-84,y),(84,y)],l,q) for y,l,q in((-10,9,(200,150,70)),(36,26,(200,150,70)),(82,9,(200,150,70)))]; forma(c,[(-56,-520),(56,-520),(60,-350),(-60,-350)],OURO,12,.04)
    if t<P: forma(c,[(-40,-520),(40,-520),(50,-590),(0,-606),(-50,-590)],(206,150,100),11,.12)
    c.restore(); ox,oy=500+520*math.sin(.26),1480-520*math.cos(.26)
    if f>0:
        r=np.random.default_rng(6)
        for i in range(110):
            b0=r.uniform(0,.62); u=f-b0
            if u<0: continue
            a=-math.pi/2+.30+r.normal(0,.30); v=r.uniform(900,1750); X,Y=ox+math.cos(a)*v*u,oy+math.sin(a)*v*u+1500*u*u; q=((255,250,232),(255,226,140),(255,255,255))[i%3]; ra=r.uniform(9,30)*(1-.4*min(1,u)); elip(c,X,Y,ra,ra,q,5) if Y<2000 else None
        a=f; X,Y=ox+340*a,oy-1500*a+900*a*a; c.save(); c.translate(X,Y); c.rotate(a*14); forma(c,[(-40,34),(40,34),(50,-30),(0,-46),(-50,-30)],(206,150,100),11,.12); c.restore()
        [risco(c,[(ox+math.cos(g)*(90+420*f),oy+math.sin(g)*(90+420*f)),(ox+math.cos(g)*(170+640*f),oy+math.sin(g)*(170+640*f))],15,(255,255,255,max(0,1-f*3.4))) for g in np.arange(0,6.28,.45)] if f<.3 else None
    confete(c,t,70,1.6) if f>0 else None; im=poe(im,A(s)); im=entra(im,GR[3],540,430,t,P+.02,.90,-2); return chicote(clarao(move(im,tremor(t,[(P,30)])),t,P,.10,.7),t,C4,-1)
# 3. o barco e a lua
def _noite_mar():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1180,(0,(8,14,46)),(.6,(26,42,98)),(1,(70,86,150)))); c.fill(); r=np.random.default_rng(14); [elip(c,r.uniform(0,W),r.uniform(0,1000),a,a,(255,252,232),0) for a in r.uniform(1.4,4.2,130)]; c.set_source(rgrad(690,560,620,(0,(190,214,255,.62)),(.35,(130,160,230,.26)),(1,(90,120,200,0)))); c.paint(); elip(c,690,560,196,196,(255,250,226),0); [elip(c,x,y,a,a*.9,(238,228,196),0) for x,y,a in((620,520,34),(740,620,46),(760,490,22),(660,650,20))]
    return A(s)[...,:3].copy()
NMAR=_noite_mar(); _rm=np.random.default_rng(31); CINT_=[(_rm.normal(0,1),_rm.uniform(0,1),_rm.uniform(0,6.28)) for _ in range(150)]
def barco(t):
    u=t-T2; im=NMAR.copy(); s,c=S(); sx=340-u*150
    if 0<u<1.2: k=u/1.2; risco(c,[(120+520*k,300+120*k),(120+520*max(0,k-.16),300+120*max(0,k-.16))],7,(255,255,240,1-k))
    forma(c,[(-60+sx*.3-40,1180),(-20+sx*.3-40,1128),(120+sx*.3-40,1108),(240+sx*.3-40,1140),(330+sx*.3-40,1180)],(16,22,56),0,.15); [c.rectangle(x+sx*.3-40,1108-h,26,h+30) or cor(c,(16,22,56)) or c.fill() for x,h in((60,40),(100,66),(150,34))]
    c.rectangle(0,1176,W,760); c.set_source(grad(0,1176,0,1920,(0,(66,88,156)),(.3,(34,50,112)),(1,(12,18,54)))); c.fill()
    for g,v,f in CINT_: y=1186+v**1.25*700; w=(26+v*130); x=690+g*(26+v*150)+10*math.sin(t*2+f); a=.35+.6*abs(math.sin(t*3.1+f)); risco(c,[(x-w/2,y),(x+w/2,y)],3+5*v,(255,248,214,a*.8))
    c.set_source(rgrad(1080,1180,360,(0,(255,196,120,.75)),(1,(255,150,90,0)))); c.paint(); im=poe(im,A(s))
    bx,by=mix(330,560,sm(0,2.8,u)),1330+14*math.sin(t*2.2); g=.05*math.sin(t*2.2+.8); s,c=S(); c.save(); c.translate(bx,by); c.rotate(g); c.scale(.98,.98); im2=None
    for x,P,e,k in((-150,MULH,.56,0),(150,HOMV,.58,1)): c.save(); c.translate(x,-150); c.scale(e,e); pessoa(c,t,P,(.7,-.1),'reta',-.7,be=[(-126,80),(-190,190),(-90,260)],bd=[(126,80),(196,190),(150+40*math.sin(t*2.2)*k,240)],so_cima=True); c.restore()
    c.save(); c.translate(0,-96); c.scale(.46,.46); pessoa(c,t,NET,(.6,-.4),'o' if u<1.4 else 'sorriso',-.6,be=[(-126,80),(-150,190),(-40,230)],bd=[(126,80),(150,190),(40,230)],so_cima=True); c.restore()
    vela(c,268,-10,.72,t,1.); forma(c,[(-360,-40),(340,-40),(400,-70),(330,90),(250,130),(-250,130),(-330,80)],(150,94,62),12,.06,lambda c:[risco(c,[(-420,y),(420,y)],6,(104,62,46)) for y in(6,52,96)]); risco(c,[(120,-70),(230+60*math.sin(t*2.2),120)],20); risco(c,[(120,-70),(230+60*math.sin(t*2.2),120)],8,(206,160,110)); c.restore()
    X=np.linspace(-40,1120,20); c.new_path(); [c.line_to(x,1440+12*math.sin(x*.012+t*2.4)) for x in X]; c.line_to(1120,1960); c.line_to(-40,1960); c.close_path(); cor(c,(24,38,92)); c.fill(); r=np.random.default_rng(3); [risco(c,[(x,y),(x+80,y)],5,(150,180,240,.4)) for x,y in zip(r.uniform(-40,1040,22),r.uniform(1470,1900,22))]
    im=poe(im,A(s)); lx,ly=bx+268,by-120; im=acende(im,(206,212,240),[(lx,ly,230,(255,214,150),.8),(690,560,240,(90,80,40),1.)]); im=soma(im,[(lx,ly,120,(130,78,24),.8*treme_v(t))]); return zum(clarao(im,t,T2,.12,.3),1.02+.05*sm(T2,T3,t),600,1100)
# 4. a cadeira grita
COV=balao(['COVARDE!'],120,rabo=-1)
def covarde(t):
    im=SALAO.copy(); im=poe(im,TRONO); im=cola(im,OLIV,540,1124-10*abs(math.sin(t*12)),1.30,2*math.sin(t*12)); f=t>16.26; s,c=S(); c.save(); c.translate(806,1220); c.rotate(-.16); c.scale(.62,.62); megaf(c,t,f,False); c.restore(); im=poe(im,A(s)); im=acende(im,(120,84,104) if not f else (170,96,100),[(540,1020,480,(255,226,200),.85)]); im=pop(im,COV,600,520,t,16.30,1.,-4); return fecha(pipin(im,t,x=150,y=1900,e=.30,boca='o' if f else 'reta',olhar='dir',p=40*abs(math.sin((t-16.3)*9))*math.exp(-(t-16.3)*3) if f else 0),t,T3,tremor(t,[(16.32,34)]))
def megaf(c,t,fala,us=True):
    q=(44,58,116) if us else (104,116,70); j=6*math.sin(t*50)*fala; c.save(); c.translate(j,0); forma(c,[(-560,-84),(-60,-250),(-60,250),(-560,84)],q,14,.02,lambda c:(cor(c,VEC),c.rectangle(-330,-300,90,600),c.fill(),cor(c,OURO),c.rectangle(-240,-300,40,600),c.fill(),cor(c,(0,0,0,.16)),c.rectangle(-700,40,700,300),c.fill())); est5(c,-440,0,44,VEC,9); ret(c,-640,-64,100,128,18,(70,70,96),12); elip(c,-60,0,58,256,(226,214,170),14); elip(c,-54,0,34,206,(70,60,86),0); tubo(c,[(-470,90),(-470,190),(-390,210)],34,(70,70,96),10); c.restore()
    if fala: [ (c.new_path(),c.arc(-20,0,150+k*92+((t*340)%92),-.62,.62),cor(c,(255,255,255,max(0,.85-.22*k))),c.set_line_width(16),c.stroke()) for k in range(3)]
# 5. a mesma corda: passaro ou laco
def _re(P,n=150):   # n pontos igualmente espacados numa curva suave
    P=np.array(P,float); m=len(P); O=[]
    for i in range(m-1):
        a,b,d,e=P[max(0,i-1)],P[i],P[i+1],P[min(m-1,i+2)]; u=np.linspace(0,1,24,endpoint=False)[:,None]; O.append(.5*((2*b)+(-a+d)*u+(2*a-5*b+4*d-e)*u**2+(-a+3*b-3*d+e)*u**3))
    O=np.vstack(O+[P[-1:]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(O,axis=0).T))]; q=np.linspace(0,d[-1],n); return np.c_[np.interp(q,d,O[:,0]),np.interp(q,d,O[:,1])]
PASS=_re([(420,60),(300,40),(170,90),(60,120),(-60,110),(-190,60),(-330,-60),(-400,-190),(-260,-150),(-120,-110),(-40,-90),(-60,-230),(-10,-390),(90,-470),(130,-330),(140,-190),(170,-120),(250,-150),(320,-130),(352,-90),(430,-70),(356,-44),(330,0),(290,40)])*np.array([1.02,1.02])
LACO=_re([(700,-560),(520,-430),(330,-250),(196,-120),(150,-40),(60,60),(-20,96),(-100,60),(-140,-20),(-100,-104),(-20,-136),(70,-104),(130,-40),(150,-40)])
FUNR=luzes(540,820,(70,150,170),(16,40,84)); LBD,LAC=letra('LIBERDADE',mont(900,140),(255,255,255),18),letra('LAÇO',mont(900,190),(255,206,66),20)
def dilema(t):
    k=sm(18.98,19.78,t); inn=sm(T4+.02,18.06,t); im=FUNR.copy(); P=PASS.copy(); asa_=1+.16*math.sin(t*9)*(1-k); P[:,1]=np.where(P[:,1]<-90,-90+(P[:,1]+90)*asa_,P[:,1]); Q=P*(1-k)+LACO*k; g_=13*math.sin(math.pi*k)**.7
    if g_>.4: Q=np.c_[gaussian_filter1d(Q[:,0],g_,mode='nearest'),gaussian_filter1d(Q[:,1],g_,mode='nearest')]
    ox,oy=540,860+16*math.sin(t*3)*(1-k)+230*k; Q=Q+np.array([ox,oy]); s,c=S(); f=max(0,t-19.88); n_=max(4,int(len(Q)*inn)); Q=Q[:n_]
    if t>18.98: y=1960-880*min(1.03,mola(t,18.98,8,6)); c.save(); c.translate(560,y); c.scale(1.12,1.12); ilha(c,t,0. if f else .3,(0,-.7) if not f else (-.3,-.5),'medo' if not f else 'grita',0.,0.,.10*math.exp(-f*7)*math.cos(f*36) if f else 0.); c.restore()
    ql=mc((255,244,220),(214,164,98),k); corda_(c,[tuple(p) for p in Q[::3]]+[tuple(Q[-1])],20,.17,ql)
    if k<.2 and inn>.9: elip(c,ox+318,oy-88,9,9,INK,0)
    if inn<1: X,Y=Q[-1]; [risco(c,[(X+math.cos(g)*26,Y+math.sin(g)*26),(X+math.cos(g)*52,Y+math.sin(g)*52)],8,(255,240,190)) for g in np.arange(0,6.28,.785)+t*6]
    if f and f<.25: [risco(c,[(540+math.cos(g)*(170+300*f),1080+math.sin(g)*(170+300*f)),(540+math.cos(g)*(230+520*f),1080+math.sin(g)*(230+520*f))],14,(255,255,255,1-f*4)) for g in np.arange(0,6.28,.42)]
    im=poe(im,A(s)); im=soma(im,[(540,760,420,(60,60,40),.7*inn*(1-k))]); im=entra(im,LBD,540,1330,t,18.10,1.*(1-sm(18.92,19.06,t)),0) if t<19.06 else im; im=entra(im,LAC,540,560,t,19.92,1.,-4); return fecha(im,t,T4,tremor(t,[(19.90,32)]))
# 6. solta
AMAN2=luzes(540,1010,(255,232,160),(255,150,96)); EV,CO=letra('E VOCÊ?',mont(900,200),(255,255,255),20),tag('comenta o seu lado',INK,60,AMA)
def solta(t):
    K=21.90; f=max(0,t-K); im=AMAN2.copy(); s,c=S(); elip(c,540,1010,250,250,(255,248,214),0); [c.save() or c.translate(x,y) or c.scale(e,e) or [elip(c,dx,dy,r1,r2,(255,255,255,.85),0) for dx,dy,r1,r2 in((0,0,90,22),(60,-14,70,24),(130,4,80,18))] or c.restore() for x,y,e in((90+t*14%200,690,1.),(720-t*9%160,560,.8))]; im=poe(im,A(s)); im=poe(im,cv2.warpAffine(GENTES,np.float32([[1,0,0],[0,1,520-16*abs(math.sin(t*8))*(f>0)]]),(W,H)))
    pu=0 if not f else 150*abs(math.sin(f*5.2)); cx,cy=(520,1190) if not f else (520+30*math.sin(f*4),1190-pu); s,c=S(); e=1.12
    if not f: corda_(c,[(cx-20+math.cos(a)*44,cy-4+math.sin(a)*124) for a in np.linspace(math.pi/2,3*math.pi/2,12)],17)
    c.save(); c.translate(cx,cy); c.rotate(0 if not f else -.10*math.sin(f*5.2)); c.scale(e,e); a1=ilha(c,t,.25 if not f else 0.,(.5,-.4) if not f else (0,-.1),'medo' if not f else 'ri',0.,1. if f else 0.,.05*math.sin(t*30) if not f else .08*math.sin(f*10),bool(f)); c.restore(); ax,ay=cx+a1[0]*e,cy+a1[1]*e; bx,by=150,1376+(900*f*f if f>.10 else 0)
    if not f: elos(c,[(mix(ax,bx+66,u),mix(ay,by-14,u)+26*math.sin(math.pi*u)) for u in np.linspace(0,1,7)]); bola(c,bx,by,0,82); corda_(c,[(cx-20+math.cos(a)*44,cy-4+math.sin(a)*124) for a in np.linspace(-math.pi/2,math.pi/2,12)],17); corda_(c,[(cx+22,cy-70),(860,880+8*math.sin(t*40)),(1140,640)],17)
    else:
        if f<.8: bola(c,bx-240*f,by,f*3,82); elos(c,[(ax-60-160*f+i*30,ay-30*i*f*4+900*f*f) for i in range(4)]); corda_(c,[(700+900*f,980-600*f),(900+900*f,820-700*f+60*math.sin(f*20)),(1160+900*f,620-700*f)],17)
        if f<.28: [estrela(c,x,y,190*(1-f/.28),t*3) for x,y in((800,850),(250,1370))]
        confete(c,t,110,1.3)
    ab=.50 if t<K-.10 else .50*(1-min(1,(t-K+.10)/.10)) if not f else .06; ky=mix(-600,0,min(1.02,mola(t,T5+.02,9,7))) if not f else -900*max(0,f-.35)**2*3
    if f<.9: c.save(); c.translate(930,960+ky+(20 if f else 0)); c.rotate(-.92); tesoura(c,ab,1.25); c.restore()
    im=poe(im,A(s)); im=pipin(im,t,x=mix(900,820,sm(K,K+.5,t)),y=mix(1905,1780,sm(K,K+.5,t)),e=mix(.40,.78,sm(K,K+.5,t)),boca='reta' if not f else ('o' if (22.5<t<24.2 and int(t*8)%2) else 'sorriso'),olhar='esq' if t<22.5 else 'camera',p=34*abs(math.sin(t*8))*(f>0)); im=entra(im,EV,540,420,t,22.62,1.,-3); im=entra(im,CO,400,1830,t,23.60,.92); return fecha(im,t,T5,tremor(t,[(K,30)]))
def quadro(t):
    for a,f in((T1,corrida),(C1,miami),(T2,closes),(T3,barco),(T4,covarde),(T5,dilema),(99,solta)):
        if t<a: return f(t)
def YL(t): return 1640 if t<T1 else 1720 if t<C1 else 1690 if t<T2 else 1640 if t<T3 else 1650 if t<T4 else 1560 if t<T5 else 1580 if t<22.4 else 2600
if __name__=='__main__': roda(quadro,TM,'lado cuba laço miami rua comemorar panela bandeira buzina champanhe tudo ditadura covarde liberdade solta você',dict(A=faixa(['Quando a notícia racha','até o grupo da família'],74)),T1,YL,round(FIM*30))
