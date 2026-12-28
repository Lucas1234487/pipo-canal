# linha do tempo do short de Cuba (60,6 s). python3 filme.py folha|grande saida.jpg t t t | corpo saida.mkv A q0 q1
from gabinete import *
B='/tmp/cuba'; TM=json.load(open(B+'/timing.json')); FIM=60.55
T1,T2,T3,T4,T5,T6,T6b,T7,T8,T8b,T9,T10,T10b,T11,T11b,T12,T12b,T12c,T13,T14=1.72,5.42,8.08,11.56,15.90,19.92,22.28,24.98,27.92,30.74,34.08,38.04,40.44,45.08,46.72,49.16,50.28,51.64,53.72,57.36
def tag(tx,q=VERM_,z=66,qt=(255,255,255)): return lado(tx,q,z,qt)
def pipin(im,t,x=950,y=1850,e=.36,boca='o',olhar='esq',p=0.,luz=1.): return com_pipo(im,x=x,y=y,esc=e,t=t,boca=boca,olhar=olhar,pula=p,luz=luz)
def fecha(im,t,ini,sh=(0,0),z=1.02,f=.45): return move(clarao(im,t,ini,.09,f),sh,z)
def pop(im,l,x,y,t,t0,e=1.,g=0.): return cola(im,l,x,y,e*mola(t,t0,14,8),g) if t>t0 else im
def bate_(im,l,x,y,t,t0,e=1.,g=-8): return cola(im,l,x,y,e*(1+1.3*max(0,1-(t-t0)/.10)),g) if t>=t0 else im
def zum(im,z,cx,cy,sh=(0,0)): M=cv2.getRotationMatrix2D((cx,cy),0,z); M[:,2]+=sh; return cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
def cheio(l,a=235):   # carimbo com papel por baixo, para ler em cima de texto
    h,w=l.shape[:2]; s,c=S(w,h); ret(c,14,14,w-28,h-28,12,(255,250,236,a/255),0); return poe_l(A(s),l)
def warp(l,M): return cv2.warpAffine(l,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
# 1. a janela da vo
def _aman():   # a mesma vista, com o sol
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,440,0,960,(0,(120,190,236)),(.6,(255,214,140)),(1,(255,170,90)))); c.fill(); [ (c.rectangle(x,900-h,w,h+10),cor(c,(206,120,110)),c.fill()) for x,w,h in((110,70,90),(176,54,140),(226,84,70),(306,60,120),(362,92,84),(450,56,160),(502,90,96),(588,70,130))]; c.rectangle(0,900,W,300); c.set_source(grad(0,900,0,1040,(0,(255,206,140)),(1,(90,170,210)))); c.fill(); return A(s)[...,:3].copy()
AMAN=_aman()
def quarto(t,fl=0.,ve=1.,oV=(0,0),oN=(0,0),bV='reta',bN='o',sh=(0,0),am=0.,trem=0.,z=1.,anN=-1.,pV=0.,abr=1.):
    M=lambda f:cam(540,1000,1+(z-1)*f,0,sh[0]*f,sh[1]*f+40*f); f_=FORA if am<=0 else cv2.addWeighted(FORA,1-am,AMAN,am,0)
    if am>0: s,c=S(); elip(c,300,1010-250*am,74,74,(255,248,206),0); [risco(c,[(300+math.cos(a)*96,1010-250*am+math.sin(a)*96),(300+math.cos(a)*(120+8*math.sin(t*5+a*3)),1010-250*am+math.sin(a)*(120+8*math.sin(t*5+a*3)))],10,(255,240,170)) for a in np.arange(12)*math.pi/6]; f_=poe(f_,A(s))
    if fl>.02: s,c=S(); [elip(c,440+dx*fl**.4,850+dy,r*fl**.5,r*fl**.5,q,0) for dx,dy,r,q in((0,0,190,(255,110,40,.8)),(-60,-40,120,(255,170,60,.9)),(50,-70,110,(255,190,80,.9)),(0,-30,84,(255,250,214)))]; f_=poe(f_,A(s))
    im=warp(f_,M(.8)); im=poe(im,PAR1,M(.88))
    s,c=S(); g=.30*math.sin(t*5.2)*trem; c.save(); c.translate(760,300); c.rotate(g); risco(c,[(0,-380),(0,250)],8); forma(c,[(-22,250),(22,250),(26,284),(-26,284)],(80,70,90),7,.05); elip(c,0,318,32,38,(226,226,214),8); c.restore(); im=poe(im,A(s),M(.92))
    im=poe(im,camada(pessoa,668,1150,1.02,t,VOC,oV,bV,-.7,be=[],bd=[(126,80),(176,220),(150,330)],pisca=pV),M(1.)); im=poe(im,camada(pessoa,352,1262,.86,t,NET,oN,bN,anN,be=[(-126,80),(-168,190),(-64,160)],bd=[(126,80),(166,200),(70,168)]),M(1.)); s,c=S(); braco_(c,[(552,1232),(452,1330),(282,1346)],VOC['roupa'],VOC['pele'],62,34); im=poe(im,A(s),M(1.))
    im=poe(im,COLCHA,M(1.06)); im=poe(im,CRIADO,M(1.12)); s,c=S(); vela(c,966,1448,1.05,t,ve); agua(c,880,1448,.66,t,trem); im=poe(im,A(s),M(1.12))
    k=treme_v(t)*ve; im=acende(im,mc((46,52,104),(255,240,222),am),[(400,820,330+260*fl,(255,160,84),(.30+1.5*fl)*(1-am)),(380,820,560,(255,214,150),.7*am),(980,1360,300,CERA,1.05*k*(1-.6*am))]); im=soma(im,[(985,1320,110,(120,70,20),.8*k*(1-am)),(420,800,300,(150,70,24),1.1*fl)]); return im
def noite1(t):
    F2_=5.26; J=1.15*math.exp(-(t-T1)*1.7) if t<F2_ else 1.5; A_=max(math.exp(-(t-T1)*.75),.25)+(1. if t>F2_ else 0); sh=tremor(t,[(T1,34),(T1+.34,16),(F2_,46)])
    oN,bN=((-.1,-.4),'medo') if t<2.4 else ((.7,-.4),'fala' if t<3.5 else 'o'); oV,bV,pV=((-.8,.0),'o',0.) if t<2.9 else ((-.7,.35),'reta',.95 if 3.62<t<3.74 else 0.) if t<4.36 else ((-.5,.45),'reta',0.)
    im=quarto(t,J,max(0.,1-(max(0,t-F2_)/.10)) if t>F2_ else 1.,oV,oN,bV,bN,sh,trem=min(1,A_),z=1.02+.10*sm(3.6,5.2,t)); im=clarao(im,t,T1,.12,.9); s,c=S(); r=np.random.default_rng(5); [elip(c,r.uniform(0,W),430+((t-T1)*r.uniform(300,700)+r.uniform(0,900))%1500,3.4,3.4,(230,220,200,.6),0) for _ in range(26)]; im=poe(im,A(s))
    im=pipin(im,t,x=930,y=1890,e=.34,boca='o' if t<2.6 or t>5.1 else 'reta',olhar='esq',p=26*abs(math.sin((t-T1)*9))*math.exp(-(t-T1)*1.6),luz=.72); return clarao(im,t,F2_,.24,1.) if t>=F2_ else im
# 2. o dedo aperta o porto
def _dedo():
    s,c=S(760,1500); c.translate(380,0); forma(c,[(-210,-60),(210,-60),(196,640),(-196,640)],TERNO,14,.02,lambda c:(cor(c,TERNO2),c.rectangle(70,-80,300,900),c.fill())); [elip(c,-120,470+k*66,17,17,OURO,8) for k in(0,1)]; ret(c,-178,630,356,96,20,BR,13); tubo(c,[(-96,980),(-104,1180),(-98,1400)],128,PELE,14); elip(c,-98,1412,42,40,(255,226,206),8); forma(c,[(-176,720),(170,720),(196,860),(170,1010),(60,1060),(-60,1050),(-176,960)],PELE,14,.15); [tubo(c,[(50+k*62,880+k*4),(62+k*58,1010),(28+k*56,1056)],78,PELE,11) for k in(1,0)]; tubo(c,[(-170,860),(-40,960),(66,968)],74,PELE,12); return A(s)
DEDO=_dedo()
def cola_g(im,l,x,y,e): h,w=l.shape[:2]; return poe(im,cv2.warpAffine(l,np.float32([[e,0,x],[0,e,y]]),(W,H)))      # canto superior esquerdo
def porto(t):
    HIT=5.62; d=sm(T2-.02,HIT,t); up=sm(6.55,7.5,t); fy=1120-900*(1-d)-1500*up; sh=tremor(t,[(HIT,48),(HIT+.30,20)]); z=1.10-.08*sm(HIT,8.,t); M=lambda f:cam(540,1000,1+(z-1)*f,0,sh[0]*f,sh[1]*f+40)
    im=warp(CEU,M(.5)); s,c=S(); [fumo(c,x,1080,t+a,8,e) for x,a,e in((610,.0,1.15),(790,1.4,.9),(420,2.2,.7))] if t>HIT+.1 else None
    im=poe(im,CIDADE,M(.8)); im=poe(im,A(s),M(.9)) if t>HIT+.1 else im; im=poe(im,CAIS,M(1.)); im=cola_g(im,DEDO,640-(380-98)*.86,fy-1450*.86,.86)
    s,c=S(); explode(c,640,1090,t-HIT,2.1); explode(c,820,1120,t-HIT-.22,1.3); [chama_g(c,x,1140,e,t+x) for x,e in((560,1.5),(660,2.),(760,1.5),(880,1.2))] if t>HIT+.3 else None; im=poe(im,A(s),M(1.)); im=poe(im,MAR,M(1.05))
    J=max(0,1.6*math.exp(-(t-HIT)*2.2)) if t>HIT else 0; q=.62+.12*math.sin(t*15) if t>HIT else .2
    im=acende(im,(104,104,150),[(640,1080,520,(255,170,90),q+J),(640,1500,420,(255,130,80),.4*q),(130,740,140,(255,230,170),.6)]); im=soma(im,[(640,1080,300,(150,60,20),.7*J)])
    s,c=S()
    for a,y,e in((5.86,500,1.15),(6.20,690,.86)):
        x=1400-(t-a)*1500
        if -400<x<1500: [risco(c,[(x+(210+k*60)*e,y+j*26*e),(x+(420+k*150)*e,y+j*26*e)],7*e,(255,255,255,.35)) for k in(0,1) for j in(-1,1)]; c.save(); c.translate(x,y); c.scale(e,e); caca(c,(92,104,146)); c.restore()
    im=poe(im,A(s)); im=clarao(im,t,HIT,.16,.95); im=pop(im,HAV,540,280,t,6.05); im=pop(im,SOAR,540,382,t,6.50); im=pop(im,FERI,540,476,t,7.05); return im
def chama_g(c,x,y,e,t): w=10*math.sin(t*9); forma(c,[(x-34*e,y),(x-44*e,y-50*e),(x-14*e+w,y-120*e-14*math.sin(t*13)),(x+4*e,y-78*e),(x+22*e+w,y-104*e),(x+42*e,y-44*e),(x+32*e,y)],(255,130,40),8,.15); forma(c,[(x-16*e,y),(x-20*e,y-32*e),(x+w*.5,y-70*e),(x+20*e,y-30*e),(x+15*e,y)],(255,226,120),0,.15)
FERI=tag('1 ferido, segundo o governo cubano',INK,44,BR); HAV=tag('Havana, 28/12/2026',INK,64,AMA); SOAR=tag('pelo ar, sem tropa em terra',VERM_,54)
# 3. o escuro e mais velho
_z=lambda t:.98+.24*sm(T3,T4,t)
def mapa(t):
    z=_z(t); M=cam(700,1110,z,-5+5*sm(T3,10.6,t),0,-40); im=warp(MAPA3,M); s,c=S(); r=np.random.default_rng(1); vivo=0
    for i,(x,y,ra,br,cu) in enumerate(LUZ3):
        X,Y=M@np.array([x+160,y+190,1.]); a=br
        if cu: off=8.75+max(0,min(1,(x-60)/900))*1.95+r.uniform(-.12,.12); a*=(1 if t<off else 0) if t<off-.18 or t>off else (.2 if int(t*40)%2 else 1.)
        if a<=0 or not(-20<X<1100 and -20<Y<1940): continue
        q=(255,214,120); [elip(c,X,Y,ra*k*z,ra*k*z,(*q,a*o),0) for k,o in((3.4,.16),(1.9,.30),(.9,1.))]
    im=poe(im,A(s)); im=cola(im,CUBAL,*(M@np.array([730+160,820+190,1.])),.9*mola(t,8.3,13,8),-5) if t>8.3 else im
    k=sm(10.7,11.0,t); im=acende(im,mc((255,255,255),(120,124,150),k),[(860,1560,200,CERA,1.2*k*treme_v(t))]) if k>0 else im; s,c=S(); vela(c,838,1770,.72,t,1.); im=poe(im,A(s)); return pipin(im,t,x=930,y=1800,e=.40,boca='o' if t>10.4 else 'reta',olhar='cima' if t<11 else 'camera')
CUBAL=letra('CUBA',mont(900,92),(255,255,255),12)
# 4. a cadeira so troca de quepe
def cadeira(t):
    KICK,CAI=13.52,14.98; sh=tremor(t,[(KICK,26),(CAI,34)]); am=.05*math.exp(-(t-CAI)*9)*math.cos((t-CAI)*30) if t>CAI else 0; z=1.0+.05*sm(T4,T5,t); M=lambda f:cam(540,1000,1+(z-1)*f,0,sh[0]*f,sh[1]*f+20)
    im=warp(SALAO,M(.7)); im=poe(im,cv2.warpAffine(TRONO,np.float32([[1+am,0,-540*am],[0,1-am,1580*am]]),(W,H)),M(1.))
    if t<KICK: im=cola(im,QUEP,540,1128-6*abs(math.sin(t*3)),1.15,0)
    else: u=t-KICK; im=cola(im,QUEP,540-1350*u,1128-1500*u+1500*u*u,1.15,-900*u)
    bx=1500 if t<13.18 else mix(1500,640,sm(13.18,KICK,t)) if t<KICK+.12 else mix(640,1600,sm(KICK+.12,14.3,t)); s,c=S()
    if bx<1450: c.save(); c.translate(bx,1150); c.rotate(.35*(1-sm(13.2,KICK,t))-.10); bota(c); c.restore()
    if 0<=t-KICK<.28: estrela(c,560,1110,190*(1-(t-KICK)/.28),t*3)
    if t>CAI: d=t-CAI; [elip(c,540+s_*(150+300*d),1180-40*d*j,(40-40*d)*max(0,1-d*1.4)+1,(30-30*d)*max(0,1-d*1.4)+1,(255,236,206,max(0,.9-d*1.4)),0) for s_ in(-1,1) for j in(0,1,2)] if d<.6 else None
    im=poe(im,A(s),M(1.)); y=1128 if t>CAI else -200+1328*max(0,(t-14.62)/(CAI-14.62))**2; im=cola(im,OLIV,540,y-(46*abs(math.sin((t-CAI)*12))*math.exp(-(t-CAI)*7) if t>CAI else 0),1.30,0 if t>CAI else 14*(1-(t-14.62)/.36)) if t>14.62 else im
    im=acende(im,(104,92,122),[(540,1000,520,(255,236,206),.95),(200,430,200,(255,240,214),.5)]); n=1959 if t<15.12 else int(mix(1959,2026,sm(15.12,15.70,t))); n=n if n in CAL else (2026 if n>2024 else 1959+3*((n-1959)//3)); im=cola(im,CAL[n],214,430+(8*math.sin(t*60) if 15.12<t<15.7 else 0),.88*mola(t,11.72,13,8),-4) if t>11.72 else im
    return fecha(pipin(im,t,x=966,y=1500,e=.33,boca='o' if t>13.4 else 'reta',olhar='esq' if t<13.9 else 'cima',p=30*abs(math.sin((t-CAI)*10))*math.exp(-(t-CAI)*3) if t>CAI else 0),t,T4)
# 5. a cedula de um nome so
AZR,VMR,VDR,RXR=luzes(540,900,(128,150,206),(48,58,120)),luzes(540,900,(230,90,90),(96,16,40)),luzes(540,900,(170,224,190),(48,130,104)),luzes(540,960,(166,140,216),(62,44,120))
PROIC,DITAC=cheio(PROI,215),cheio(DITA,250)
def cedula(t):
    D=19.08; sh=tremor(t,[(17.32,16),(17.58,16),(17.84,20),(D,44)]); im=(AZR if t<D else VMR).copy(); im=cola(im,CED,540,900+6*math.sin(t*2),.98*mola(t+.14,T5,12,8),-2)
    for i,g in enumerate((17.32,17.58,17.84)): im=bate_(im,PROIC,560-8*i,900-560*.98+(214+(i+1)*216+62)*.98,t,g,.92,(-6,5,-4)[i])
    if t<D: s,c=S(); c.save(); c.translate(250+14*math.sin(t*5),1010+240*sm(16.7,17.3,t)); lapis(c,.55+.05*math.sin(t*9),.9); c.restore(); im=poe(im,A(s)) if t<17.32 else im
    im=bate_(im,DITAC,540,900,t,D,.84,-9) if t>=D else im; return fecha(pipin(im,t,x=930,y=1850,e=.38,boca='reta' if t<17.3 else 'o',olhar='cima',p=36*abs(math.sin((t-17.3)*9))*math.exp(-(t-17.3)*2) if t>17.3 else 0),t,T5,sh)
# 6. o balao atras da grade
LIB=balao(['¡LIBERTAD!'],98); PRESOS=tag('presos políticos',VERM_,74); FONTE=tag('conta da ONG Prisoners Defenders, nov/2026',INK,37,AMA)
def protesta(t,livre=0.):
    im=RUA.copy(); b=lambda k:-150-46*abs(math.sin(t*8+k))
    for x,e,P,k in((214,.74,MOCO,1.),(872,.74,MOCA,2.)): im=poe(im,camada(pessoa,x,1130,e,t+k,P,(0,0),'grita' if t<21.8 or livre else 'medo',1. if t<21.8 or livre else -1.,be=[(-126,80),(-226,10),(-196,b(k))],bd=[(126,80),(226,10),(196,b(k+1))]))
    pr=t>21.86 and not livre; g=1 if pr else 0; im=poe(im,camada(pessoa,540,1080,1.08,t,MULH,(0,0) if not pr else (0,-.6),'grita' if not pr else 'brava',1.,be=[(-126,80),(-236,30),(-206,-110)] if not pr else [(-126,80),(-200,180),(-150,20)],bd=[(126,80),(236,30),(150+50*abs(math.sin(t*15)),-150)] if not pr else [(126,80),(200,180),(150,20)]))
    s,c=S()
    if not pr: panela(c,540-206*1.08-10,1080-150*1.08-10,-.1,1.15); colher(c,540+(150+50*abs(math.sin(t*15)))*1.08-10,1080-160*1.08,-1.0+.5*abs(math.sin(t*15)),1.)
    im=poe(im,A(s)); return im
def presa(t):
    if t<T6b:
        G=21.90; y=-1900*(1-min(1,max(0,(t-21.66)/(G-21.66)))**2); y+=-60*abs(math.sin((t-G)*16))*math.exp(-(t-G)*9) if t>G else 0; im=protesta(t); im=pop(im,LIB,560,470,t,20.30,1.0*(1+.04*math.sin(t*22)),-4); k=sm(21.66,21.92,t); im=acende(im,mc((255,255,255),(74,80,128),k),[(540,640,300,(255,230,180),.4*k)]) if k>0 else im
        im=poe(im,cv2.warpAffine(GRADE,np.float32([[1,0,0],[0,1,y]]),(W,H))) if t>21.62 else im; return fecha(pipin(im,t,x=940,y=1870,e=.36,boca='o',olhar='esq',p=(40*abs(math.sin((t-G)*9))*math.exp(-(t-G)*3) if t>G else 0)),t,T6,tremor(t,[(G,50)]))
    im=CELA.copy(); u=min(1,max(0,(t-22.40)/1.7)); y=int(230+840*u); s,c=S(); c.rectangle(0,0,W,y); cor(c,(0,0,0)); c.fill(); m=A(s)[...,3]; l=cv2.bitwise_and(RISC,cv2.merge([m]*4)); im=poe(im,l); n=int(1360*u**.8); im=acende(im,(120,124,160),[(540,1150,430,(255,220,160),.9)]); im=poe(im,GRADE)
    tx=f'{n:,}'.replace(',','.'); im=cola(im,letra(tx,mont(900,250),(255,255,255),18),540,1180,1.02+.05*math.sin(t*30)*(u<1),0); im=pop(im,PRESOS,540,1352,t,23.70,1.,-2); im=pop(im,FONTE,540,1470,t,22.60); s,c=S(); vela(c,846,1800,.62,t,1.); im=poe(im,A(s)); return fecha(pipin(im,t,x=930,y=1830,e=.36,boca='reta',olhar='cima'),t,T6b)
# 7. o povo leva a luz na mala
JANM=[(-20+20+a*46+14,1140-420+36+b*76+22) for a in range(3) for b in range(5)]+[(124+20+a*46+14,1140-520+36+b*76+22) for a in range(2) for b in range(6)]+[(238+20+a*46+14,1140-360+36+b*76+22) for a in range(2) for b in range(4)]
MILH=tag('mais de 1 milhão desde 2021',AZUL_,58,AMA)
def malas(t):
    im=MALE.copy(); s,c=S(); r=np.random.default_rng(9); o=r.permutation(len(JANM)); n=int(len(JANM)*(1-sm(25.1,27.2,t))); [ret(c,JANM[i][0]-12,JANM[i][1]-20,24,40,3,(255,220,120),0) for i in o[:n]]; X=1250-(t-T7)*420; c.save(); c.translate(X,430); c.scale(.72,.72); aviao(c); c.restore(); im=poe(im,A(s)); L=[]
    for j in range(9): x=-420+j*168+(t-T7)*150; P=(HOJE+POVO)[j%8]; im=poe(im,camada(pessoa,x,1074-6*abs(math.sin(t*9+j)),.36,t+j,P,(.7,0),'reta',-.5,be=[(-126,80),(-150,200),(-110,300)],bd=[(126,80),(150,200),(120,310)],marcha=t+j*.3)) if -120<x<1200 else im; L.append((x+44,1200,50,(255,206,110),.55))
    F=[(-330,MOCA,(206,90,80)),(-40,HOMV,(150,96,60)),(270,MULH,(70,120,170)),(590,JOVE,(120,150,80))]
    for j,(x0,P,q) in enumerate(F):
        x=x0+(t-T7)*150; y=1090-12*abs(math.sin(t*9+j*1.3)); im=poe(im,camada(pessoa,x,y,.86,t+j,P,(.8,.1),'reta',-.8,be=[(-126,80),(-168,190),(-120+40*math.sin(t*9+j),290)],bd=[(126,80),(166,200),(150,330)],marcha=t+j*.37)); s,c=S(); mala(c,x+150*.86,y+366*.86,q,.98,.05*math.sin(t*9+j)); [ret(c,x+150*.86-52,y+366*.86+20+18*k,104,7,3,(255,232,150),0) for k in(0,)]; im=poe(im,A(s)); L.append((x+150*.86,y+410*.86,120,(255,206,110),.95))
    im=acende(im,mc((190,176,196),(120,110,160),sm(25.2,27.4,t)),L+[(760,1060,330,(255,220,160),.5)]); im=soma(im,[(a,b,60,(90,60,16),.7) for a,b,*_ in L[-4:]]); im=pop(im,MILH,540,300,t,25.60,1.,-2); return fecha(pipin(im,t,x=150+(t-T7)*60,y=1890,e=.30,boca='reta',olhar='dir' if t<26.6 else 'camera',p=16*abs(math.sin(t*9))),t,T7)
# 8. o petroleo barrado e a luz que some
BLOQ=tag('petróleo barrado pelos EUA, 2026',INK,46,AMA); H20=tag('até 20 h por dia sem luz',VERM_,64)
def barra(c,g,L=340): ret(c,-40,-40,80,460,10,(90,96,124),12); c.save(); c.rotate(g); ret(c,-L,-32,L+30,64,10,BR,12); c.rectangle(-L+4,-26,L-40,52); c.clip(); [(c.new_path(),c.move_to(-L+k*150,-28),c.line_to(-L+k*150+76,-28),c.line_to(-L+k*150+46,28),c.line_to(-L+k*150-30,28),c.close_path(),cor(c,VEC if k%2==0 else (40,52,110)),c.fill()) for k in range(5)]; c.restore(); elip(c,0,0,42,42,(200,206,222),11); est5(c,0,0,26,(40,52,110))
def petroleo(t):
    BA=29.70; g=1.45*(1-min(1.,max(0,(t-29.46)/(BA-29.46)))**2)-(.10*abs(math.sin((t-BA)*18))*math.exp(-(t-BA)*7) if t>BA else 0); x=mix(-420,292,min(1,(t-T8)/(BA-T8))) if t<BA else 292-26*math.exp(-(t-BA)*4)*math.sin((t-BA)*14); im=MARS.copy(); im=poe(im,ILHA); s,c=S(); mastro(c,772,1290,600,b_eua,190,126,t,10); c.save(); c.translate(x,1092+8*math.sin(t*3)); c.rotate(.02*math.sin(t*2.6)-(.07*math.exp(-(t-BA)*3)*math.cos((t-BA)*9) if t>BA else 0)); c.scale(.72,.72); navio(c); c.restore(); c.save(); c.translate(772,1000); barra(c,g); c.restore(); fumo_n(c,x-200,852,t); onda_mar(c,t); im=poe(im,A(s))
    im=pop(im,BLOQ,540,300,t,29.74,1.,-2); return fecha(pipin(im,t,x=930,y=1130,e=.24,boca='o' if t>BA else 'sorriso',olhar='esq'),t,T8,tremor(t,[(BA,36)]))
def fumo_n(c,x,y,t): [elip(c,x-60*u,y-190*u,18+34*u,16+30*u,(120,124,146,.8*(1-u)),0) for i in range(4) for u in[(t*.6+i/4)%1]]
JANP=[(x,y) for y in JY for x in JX]; _rp=np.random.default_rng(3); OFFP=[31.45+1.75*v for v in _rp.permutation(len(JANP))/len(JANP)]
def apagao(t):
    im=PRED.copy(); s,c=S(); vivos=0
    for i,((x,y),o) in enumerate(zip(JANP,OFFP)):
        if t<o or (t<o+.12 and int(t*40)%2):
            vivos+=1; c.rectangle(x-56,y-46,112,92); cor(c,((255,220,130),(255,206,110),(255,232,160))[i%3]); c.fill(); q=(120,70,60)
            if i%4==0: elip(c,x-8,y-2,17,19,q,0); forma(c,[(x-42,y+46),(x-34,y+22),(x+18,y+22),(x+26,y+46)],q,0,.1)
            elif i%4==1: forma(c,[(x-56,y-46),(x-20,y-46),(x-34,y+46),(x-56,y+46)],(214,120,90),0,.05); forma(c,[(x+56,y-46),(x+20,y-46),(x+34,y+46),(x+56,y+46)],(214,120,90),0,.05)
            elif i%4==2: ret(c,x-30,y+4,60,40,4,q,0); elip(c,x+20,y-24,9,9,q,0)
            risco(c,[(x,y-46),(x,y+46)],6); risco(c,[(x-56,y),(x+56,y)],6)
    h=6+20*sm(32.3,33.95,t); c.save(); c.translate(540,286); relogio_(c,h,150); c.restore(); im=poe(im,A(s)); f=vivos/len(JANP); im=acende(im,mc((92,96,150),(255,255,255),f),[(540,286,250,(255,240,206),.8*(1-f)),(822,470,240,CERA,1.1*(1-f)*treme_v(t))]); s,c=S(); vela(c,806,488,.62,t,1.); im=poe(im,A(s)); im=soma(im,[(806,400,90,(120,70,20),.8*(1-f*.6))])
    im=pop(im,H20,540,1500,t,33.02,1.,-2); return fecha(pipin(im,t,x=890,y=500,e=.27,boca='o' if t>31.6 else 'sorriso',olhar='esq'),t,T8b,(0,0),1.02)
# 9. dois megafones, um menino no meio
def megaf(c,t,fala,us=True):   # boca do megafone em (0,0), corpo para a esquerda
    q=(44,58,116) if us else (104,116,70); j=6*math.sin(t*50)*fala; c.save(); c.translate(j,0); forma(c,[(-560,-84),(-60,-250),(-60,250),(-560,84)],q,14,.02,lambda c:(cor(c,VEC if us else (206,40,52)),c.rectangle(-330,-300,90,600),c.fill(),cor(c,BR if us else OURO),c.rectangle(-240,-300,40,600),c.fill(),cor(c,(0,0,0,.16)),c.rectangle(-700,40,700,300),c.fill())); est5(c,-440,0,44,BR if us else VEC,9); ret(c,-640,-64,100,128,18,(70,70,96),12); elip(c,-60,0,58,256,(236,236,244) if us else (226,214,170),14); elip(c,-54,0,34,206,(70,60,86),0); tubo(c,[(-470,90),(-470,190),(-390,210)],34,(70,70,96),10); c.restore()
    if fala: [ (c.new_path(),c.arc(-20,0,150+k*92+((t*340)%92),-.62,.62),cor(c,(255,255,255,max(0,.85-.22*k))),c.set_line_width(16),c.stroke()) for k in range(3)]
BDR,BMT=balao(['DRONES','E MÍSSEIS!'],80,rabo=-1),balao(['É MENTIRA!'],88,rabo=1)
def _racha():
    a=luzes(300,900,(120,150,214),(40,54,120)); b=luzes(800,1000,(226,120,96),(120,30,46)); m=np.zeros((H,W),np.uint8); P=[(620,-10)]+[(540+(60 if k%2 else -60),k*160+80) for k in range(12)]+[(460,1930),(-10,1930),(-10,-10)]; cv2.fillPoly(m,[np.int32(P)],255); im=np.where(m[...,None]>0,a,b).astype(np.uint8).copy(); cv2.polylines(im,[np.int32(P[:-3])],False,(38,15,20),16,cv2.LINE_AA); return im
RACHA=_racha()
def megafones(t):
    f1=34.16<t<36.40; f2=36.50<t<37.95; im=RACHA.copy(); s,c=S(); c.save(); c.translate(306+16*math.sin(t*2),760); c.rotate(.24); c.scale(.80,.80); megaf(c,t,f1,True); c.restore(); c.save(); c.translate(774+16*math.sin(t*2+1),760); c.scale(-1,1); c.rotate(.24); c.scale(.80,.80); megaf(c,t,f2,False); c.restore(); im=poe(im,A(s)); q=8*math.sin(t*46)*(f1 or f2)
    im=poe(im,camada(pessoa,540+q*.6,1290,.86,t,NET,((-.8 if f1 else .8),-.4),'medo',-1.,be=[(-126,80),(-230,-20),(-146,-160)],bd=[(126,80),(230,-20),(146,-160)])); im=acende(im,(255,255,255),[]) if 0 else im
    im=pop(im,BDR,300,300,t,35.30,.86,-4); im=pop(im,BMT,762,486,t,37.18,.94,4); return fecha(im,t,T9,tremor(t,[(35.36,14),(37.24,18)]))
# 10. festa em miami, papel sem assinatura
NEON=letra('MIAMI',mont(900,210),(255,240,250),16,(236,40,140)); R1=np.random.default_rng(17); CONF=[(R1.uniform(0,W),R1.uniform(0,1),R1.uniform(200,420),[(255,220,90),(90,220,230),(255,120,150),(255,255,255)][int(R1.integers(4))]) for _ in range(60)]
def festa(t):
    im=MIAMI.copy(); im=cola(im,NEON,540,440,1.+.02*math.sin(t*20),-3); im=soma(im,[(540,440,330,(110,20,70),.7+.2*math.sin(t*20))]); s,c=S(); [mastro(c,x,1500-30*abs(math.sin(t*7+k)),760+60*k,b_cuba,260,164,t+k) for k,x in enumerate((60,640))]; im=poe(im,A(s))
    for j,(x,e,P,k) in enumerate(((190,.80,HOMV,0),(880,.80,MOCA,1.4),(540,1.02,JOVE,.7))):
        y=(1200 if j<2 else 1130)-56*abs(math.sin(t*7+k)); im=poe(im,camada(pessoa,x,y,e,t+k,P,(0,-.1),'ri' if j else 'grita',-.6,be=[(-126,80),(-230,10),(-200,-140)],bd=[(126,80),(230,10),(150+50*abs(math.sin(t*15+k)),-150)])); s,c=S(); panela(c,x-206*e-8,y-170*e,-.1,1.05*e); colher(c,x+(150+50*abs(math.sin(t*15+k)))*e-10,y-160*e,-1.+.5*abs(math.sin(t*15+k)),e); im=poe(im,A(s))
    s,c=S(); [ (c.save(),c.translate(x+30*math.sin(t*3+x),(v*H+(t-T10)*q)%H),c.rotate(t*6+x),c.rectangle(-9,-6,18,12),cor(c,cr),c.fill(),c.restore()) for x,v,q,cr in CONF]; return fecha(pipin(poe(im,A(s)),t,x=965,y=1900,e=.30,boca='sorriso',olhar='esq',p=30*abs(math.sin(t*7))),t,T10)
FALTC=cheio(FALT,240)
def papel(t):
    c0=T10b; z=1.+.07*sm(42.4,44.2,t); im=warp(WASH,cam(540,960,1.04,0,0,-150)); k=mola(t,c0-.05,11,8); f=t>41.4
    im=poe(im,camada(elefante,236-420*(1-min(1.05,k)),850+6*math.sin(t*3),.94,t,(.5,.7) if f else (.8,0))); im=poe(im,camada(burro,848+420*(1-min(1.05,k)),860+6*math.sin(t*3+1),.98,t,(-.5,.7) if f else (-.8,0))); s,c=S(); c.rectangle(-20,1600,1120,400); cor(c,(150,96,66)); c.fill(); risco(c,[(-20,1600),(1100,1600)],14); im=poe(im,A(s)); im=cola(im,FOLHA,540,1400,.88*mola(t,41.0,12,8),0) if t>41.0 else im
    if 42.4<t<44.13: s,c=S(); x=540; y=0; c.new_path(); cor(c,VERM_); c.set_line_width(12); c.save(); c.translate(540,1400+(490-310)*.88-6); c.scale(262,46); c.arc(0,0,1,-1.4,-1.4+6.6*sm(42.5,43.1,t)); c.restore(); c.stroke(); im=poe(im,A(s))
    im=bate_(im,FALTC,540,1392,t,44.16,.90,-7); return fecha(zum(im,z,540,1420),t,c0,tremor(t,[(44.18,30)]))
# 11. a bomba se discute; a liberdade, nao
CERT,ERRA=balao(['CERTO!'],84,rabo=-1),balao(['ERRADO!'],84,rabo=1); _o11=sorted(range(len(VELAS)),key=lambda i:math.hypot(VELAS[i][0]-540,(VELAS[i][1]-1650)*.8)); G11={i:47.02+1.42*(k/len(VELAS))**.72 for k,i in enumerate(_o11)}
def discute(t):
    im=RXR.copy(); im=poe(im,camada(bomba,540,1030+8*math.sin(t*30)*(t>46.1),1.25,t)); u=int((t-T11)/.41)%2; im=pop(im,CERT,300,560,t,T11+.08,1.05*(1.08 if u==0 else .94),-6); im=pop(im,ERRA,770,640,t,T11+.42,1.05*(1.08 if u else .94),6); return fecha(pipin(im,t,x=930,y=1850,e=.38,boca='reta',olhar='esq' if u==0 else 'cima'),t,T11)
def velas(t):
    D=48.52; k=sm(D-.02,D+.30,t); im=NOITE.copy(); s,c=S(); (mastro(c,150,1240-20,mix(300,900,mola(t,D-.02,8,6)),b_cuba,760,440,t*.7,16) if t>D-.04 else None); im=poe(im,A(s)); im=poe(im,GENTES); L=[]; s,c=S()
    for i,(x,y,e) in enumerate(VELAS):
        if t>G11[i]: a=min(1,(t-G11[i])/.14); f=treme_v(t+i); L.append((x,y,150*e+26,CERA,.62*a*f)); w=3*math.sin(t*9+i); forma(c,[(x-7*e,y+6*e),(x-9*e,y-10*e),(x+w*e,y-40*e*f),(x+9*e,y-10*e),(x+7*e,y+6*e)],(255,226,130),0,.14)
    im=acende(im,mc((9,10,26),(132,116,150),k),L+[(540,640,420,(255,214,170),.55*k)]); im=poe(im,A(s)); im=soma(im,[(x,y,34*e+10,(110,66,20),.55) for x,y,e in [(q[0],q[1],q[3-3+0] if 0 else VELAS[0][2]) for q in L[::3]]]) if L else im; z=1.24-.20*sm(47.0,49.1,t); return zum(im,z,540,1500,tremor(t,[(D,22)]))
# 12. falar, escolher, ficar ou ir
FAL,ESC,FIC=[letra(x,mont(900,150),(255,255,255),18) for x in('FALAR','ESCOLHER','FICAR OU IR')]
def asa(c,s_,t): c.save(); c.scale(s_,1); c.rotate(-.35+.42*math.sin(t*16)); forma(c,[(0,0),(60,-120),(190,-190),(300,-170),(250,-110),(270,-60),(200,-40),(200,10),(110,10),(60,40)],BR,11,.16); c.restore()
def falar(t):
    Q=49.86; d=max(0,t-Q); im=protesta(t,1.); y=470-60*sm(Q,T12b,t); s,c=S(); [ (c.save(),c.translate(540+s_*286,y),asa(c,s_,t),c.restore()) for s_ in(-1,1)] if t>Q else None; im=poe(im,A(s)); im=cola(im,LIB,540,y,1.05*(1+.05*math.sin(t*20)),-3)
    if t<Q+.5:
        for a,(x0,x1) in((-1,(0,540)),(1,(540,1080))): g=GRADE.copy(); g[:,:x0]=0; g[:,x1:]=0; im=poe(im,cam(0,0,1) is None or cv2.warpAffine(g,(lambda M:(M.__setitem__((0,2),M[0,2]+a*2600*d*d+a*120*d),M)[1])(cv2.getRotationMatrix2D((540+a*300,960),-a*160*d,1.)),(W,H)))
    im=acende(im,mc((110,112,160),(255,255,255),sm(Q-.05,Q+.15,t))) if t<Q+.15 else im; return fecha(pop(im,FAL,540,1400,t,T12+.10,1.),t,T12,tremor(t,[(Q,40)]))
def escolher(t):
    im=VDR.copy(); im=cola(im,CEDL,540,900,.98*mola(t+.14,T12b,12,8),2); V=51.10; s,c=S(); q=min(1,max(0,(t-V)/.16)); X,Y=540-440*.98+120*.98,900-560*.98+(214+2*216+60)*.98; P=[(X-44,Y+4),(X-6,Y+44),(X+62,Y-64)]
    if q>0: L=[P[0],P[1]] if q<.4 else [P[0],P[1],(mix(P[1][0],P[2][0],(q-.4)/.6),mix(P[1][1],P[2][1],(q-.4)/.6))]; risco(c,L,34); risco(c,L,18,(40,150,90))
    px,py=(mix(700,P[0][0],sm(T12b+.1,V,t)),mix(1500,P[0][1],sm(T12b+.1,V,t))) if q<=0 else (P[1] if q<.4 else P[2]); c.save(); c.translate(px,py); lapis(c,.6,.95); c.restore(); return fecha(pop(poe(im,A(s)),ESC,540,1540,t,T12b+.10,.92),t,T12b,tremor(t,[(V+.1,14)]))
def ficar(t):
    im=CAMPO.copy(); lado_=t<52.24; s,c=S(); c.save(); c.translate(352,1110); c.scale(.92,.92); placa_d(c); c.restore(); im=poe(im,A(s)); f=sm(T12c+.05,T12c+.4,t); im=poe(im,camada(pessoa,800,1070,1.0,t,MOCA,(-.7,-.1) if t<52.9 else (0,0),'sorriso' if t<52.9 else 'ri',-.4,be=[(-126,80),(-236,60),(-262,-40)] if t<52.9 else [(-126,80),(-190,190),(-130,250)],bd=[(126,80),(180,190),(150,320)] if f<1 else [(126,80),(190,190),(130,250)])); s,c=S(); mala(c,960-10*f,1400+190*f,(206,90,80),1.2,0); im=poe(im,A(s)); return fecha(pipin(pop(im,FIC,540,1700,t,T12c+.12,.88),t,x=520,y=1660,e=.32,boca='sorriso',olhar='dir',p=26*abs(math.sin(t*7))) if 0 else pop(im,FIC,540,430,t,T12c+.12,.88),t,T12c)
# 13. a mesma janela, agora o sol
def sol(t):
    am=sm(54.9,56.7,t); im=quarto(t,0.,1.-.55*am,(-.7,.0) if t<56 else (-.5,-.1),(-.4,-.4),'reta' if t<56.2 else 'sorriso','reta' if t<56.0 else 'ri',(0,0),am=am,trem=.10*(1-am),z=1.05+.05*sm(T13,T14,t),anN=-.6); return pipin(clarao(im,t,T13,.1,.3),t,x=930,y=1890,e=.34,boca='reta' if t<56 else 'sorriso',olhar='esq',luz=.75+.25*am)
# 14. a pipo pergunta
Q1,Q2=letra('DE QUE LADO',mont(900,128),(255,255,255),18),letra('VOCÊ ESTÁ?',mont(900,142),AMA,18); COM=tag('comenta aqui embaixo',INK,54,AMA)
def _fundo14():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1300,(0,(74,120,190)),(.6,(255,196,130)),(1,(255,224,160)))); c.fill(); elip(c,540,1040,330,330,(255,244,196),0); [ (c.new_path(),c.move_to(540,1040),c.line_to(540+2200*math.cos(a),1040+2200*math.sin(a)),c.line_to(540+2200*math.cos(a+.14),1040+2200*math.sin(a+.14)),cor(c,(255,255,255,.16)),c.fill()) for a in np.arange(22)*math.tau/22]; im=A(s)[...,:3].copy(); M=np.float32([[1,0,0],[0,1,330]]); return poe(im,cv2.warpAffine(GENTES,M,(W,H)))
FUN14=_fundo14()
def final(t):
    im=FUN14.copy(); d=min(1.04,mola(t+.05,T14,10,7)); s,c=S(); [ (c.save(),c.translate(540+s_*(700-440*d),1010),c.scale(-s_,1),c.rotate(.20),c.scale(.62,.62),megaf(c,t,False,s_<0),c.restore()) for s_ in(-1,1)]; im=poe(im,A(s)); im=acende(im,(255,246,236),[]); SO=59.86; ol='esq' if t<57.75 else 'dir' if t<58.15 else 'camera'; bo='reta' if t<57.5 else ('o' if int(t*8)%2 else 'sorriso') if t<59.7 else 'sorriso' if t<SO-.1 else 'o' if t<SO+.22 else 'sorriso'
    im=pipin(im,t,x=520,y=1640,e=.92,boca=bo,olhar=ol,p=18*abs(math.sin(t*5))*(t>58.2)); s,c=S(); k=1-sm(SO,SO+.12,t); vela(c,800,1640,1.5,t,k)
    if t>SO: u=t-SO; [elip(c,800+math.sin(u*6+i)*22,1420-260*u-i*46,(16+20*u)*(1-.1*i),(14+18*u)*(1-.1*i),(236,236,244,max(0,.8-u)),0) for i in range(4)]
    im=poe(im,A(s)); im=soma(im,[(800,1410,120,(110,60,16),.7*k)]) if k>0 else im; im=cola(im,Q1,540,330,.96*sm(58.24,58.40,t)*(1+.05*math.exp(-max(0,t-58.40)*14)),0) if t>58.24 else im; im=cola(im,Q2,540,500,.98*sm(58.90,59.06,t)*(1+.05*math.exp(-max(0,t-59.06)*14)),0) if t>58.90 else im; im=pop(im,COM,540,1780,t,59.6,1.); return fecha(im,t,T14,(0,0),1.02,.5)
def quadro(t):
    for a,f in((T1,abre),(T2,noite1),(T3,porto),(T4,mapa),(T5,cadeira),(T6,cedula),(T7,presa),(T8,malas),(T8b,petroleo),(T9,apagao),(T10,megafones),(T10b,festa),(T11,papel),(T11b,discute),(T12,velas),(T12b,falar),(T12c,escolher),(T13,ficar),(T14,sol),(99,final)):
        if t<a: return f(t)
def YL(t): return 1690 if t<T1 else 1600 if t<T2 else 1660 if t<T3 else 1480 if t<T4 else 1690 if t<T5 else 1590 if t<T6 else 1700 if t<T6b else 1620 if t<T7 else 1690 if t<T8 else 1640 if t<T8b else 1700 if t<T9 else 1560 if t<T10 else 1660 if t<T10b else 1740 if t<T11 else 1470 if t<T11b else 1440 if t<T12 else 1610 if t<T12b else 1690 if t<T12c else 1760 if t<T13 else 1610 if t<T14 else 2600
if __name__=='__main__': roda(quadro,TM,'trump botão trovão bomba caças havana escuro cuba antes ditador cadeira só proibidos ditadura rua preso mil políticos milhão mala embora petróleo luz vinte horas drones mísseis mentira miami festa washington partidos congresso discutir liberdade não medo escolher ficar quer janela sol',dict(A=faixa(['POV: um botão separa um povo','de uma ditadura. Será mesmo?'],58)),T2,YL,round(FIM*30))
