# linha do tempo do short da primeira greve (50,5 s)
import os,sys; F3=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[F3+'/2027-01-11_SA',F3+'/2027-01-09_SA']
from comum import *
from greve import *
B='/tmp/r11'; TM=json.load(open(B+'/timing.json')); FIM=50.55
T0,T2,T3,T4,T5,T6,T7,T8,T9,T10,T11,T12,T13=5.34,8.40,11.94,16.40,19.86,22.94,27.76,30.78,35.40,39.98,42.76,45.58,47.92; ABRE=2.24
VERM_,AZUL_,VERDE_,AMA=(214,60,66),(52,84,160),(40,140,92),(255,226,120)
QUENTE=luzes(540,900,(255,214,140),(214,120,50)); RAIVA=luzes(540,900,(255,150,120),(150,36,60)); FRIO=luzes(540,900,(176,206,236),(60,84,150)); LUZ=luzes(540,760,(255,240,176),(236,150,50)); MUSEU=luzes(540,820,(120,110,160),(34,28,62)); VERDEL=luzes(540,900,(206,240,196),(70,150,110))
def _templo(noite=False):   # fachada de frente
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,200,0,1300,(0,(255,190,120)),(1,(255,238,190))) if not noite else grad(0,0,0,1400,(0,(16,18,52)),(1,(58,50,110)))); c.fill()
    if noite: r=np.random.default_rng(5); [elip(c,r.uniform(0,W),r.uniform(0,900),r.uniform(2,5),r.uniform(2,5),(255,250,220),0) for _ in range(70)]; elip(c,880,520,84,84,(250,240,206),0)
    k=lambda q: q if not noite else mc(q,(30,26,80),.62)
    ret(c,40,640,1000,130,6,k((250,220,166)),13); ret(c,80,760,920,50,4,k((226,184,124)),11); [ret(c,60+i*76,672,44,64,2,k(TURQ if i%2 else (214,84,70)),0) for i in range(13)]; elip(c,540,704,76,46,k(OURO),10); [forma(c,[(540+a*60,690),(540+a*250,660),(540+a*230,730),(540+a*60,722)],k((64,150,190)),9,.12) for a in(-1,1)]
    ret(c,110,800,860,560,0,k((206,160,104)),0); ret(c,400,850,280,520,8,(46,26,40),13)
    for x in(120,270,710,860): ret(c,x,830,100,540,6,k((240,206,150)),12); ret(c,x-16,806,132,40,6,k(TURQ if x in(120,860) else (214,84,70)),11); [risco(c,[(x+22+j*28,870),(x+22+j*28,1340)],7,k((206,164,112))) for j in range(3)]
    ret(c,30,1350,1020,56,6,k((226,186,130)),12); c.rectangle(0,1400,W,540); c.set_source(grad(0,1400,0,1920,(0,k((250,214,144))),(1,k((222,160,100))))); c.fill(); risco(c,[(0,1400),(W,1400)],12); return A(s)
TEMPLO,TNOITE=_templo(),_templo(True)
def tag(tx,q=VERM_,z=66,qt=(255,255,255)): return lado(tx,q,z,qt)
def balao(L,z=62,q=(255,255,255),qt=INK,rabo=1):
    P=[letra(l,mont(900,z),qt) for l in L]; w=max(p.shape[1] for p in P)+90; h=sum(int(z*1.2) for _ in P)+76; s,c=S(w+20,h+90); forma(c,[(w*.5+rabo*w*.12,h-10),(w*.5+rabo*w*.34,h-10),(w*.5+rabo*w*.36,h+70)],q,11,.02); ret(c,10,8,w,h,38,q,11); a=A(s)
    for i,p in enumerate(P): hh,ww=p.shape[:2]; y=46+int(i*z*1.2)+(int(z*1.2)-hh)//2; x=10+w//2-ww//2; a[y:y+hh,x:x+ww]=poe_l(a[y:y+hh,x:x+ww],p)
    return a
CAR=carimbo('ATRASADO',(206,34,44),150); ANOS=tag('há uns 3.180 anos',AZUL_,68,AMA); BVOLTA=balao(['VOLTEM','AO TRABALHO!'],70,rabo=-1); BFOME=balao(['ESTAMOS','COM FOME'],70); SEMR=tag('sem receber',VERM_,72); RAMS=tag('a tumba de Ramsés III',INK,58,AMA); SALC=tag('SALÁRIO = COMIDA',VERDE_,68,AMA); D18=tag('18 dias de atraso',VERM_,72); GUAR=tag('5 postos de guarda',INK,62,AMA); PAGO=carimbo('PAGO',(24,130,80),210); FALTA=carimbo('FALTA!',(206,34,44),150); PROX=tag('próximo templo →',AZUL_,66,AMA); JARR=tag('1 jarro',VERM_,84,AMA); SACOS=tag('5,5 sacos de grão pra cada um',VERDE_,54,AMA); TURIM=tag('Papiro da Greve, Turim',INK,56,AMA); ANO=tag('por volta de 1157 a.C.',AZUL_,58,AMA); RONC=letra('RONC...',mont(900,104),(255,226,90),14); OCUP=None
def _ocup():
    l=letra('OCUPADO',mont(900,150),VERM_); h,w=l.shape[:2]; s,c=S(w+90,h+60); ret(c,14,14,w+62,h+30,10,(255,250,236),12); a=A(s); a[29:29+h,45:45+w]=poe_l(a[29:29+h,45:45+w],l); return a
OCUP=_ocup()
def fumaca(c,x,y,t,e=1.): [elip(c,x+s*(158+70*u)*e,y-(10+70*u)*e,(18+20*u)*e,(14+17*u)*e,(255,255,255,1-.55*u),7) for s in(-1,1) for a in(0,.5) for u in[(t*1.7+a)%1]]
def poeira(c,x,y,d,e=1.): [elip(c,x+s*(60+260*d)*e*(1+.3*j),y-30*d*j,(34-26*d)*e,(26-20*d)*e,(246,222,176,max(0,1-d*1.6)),6) for s in(-1,1) for j in(0,1,2)] if 0<=d<.6 else None
def pipin(im,t,x=950,y=1850,e=.36,boca='o',olhar='esq',p=0.): return com_pipo(im,x=x,y=y,esc=e,t=t,boca=boca,olhar=olhar,pula=p)
def fecha(im,t,ini,sh=(0,0),z=1.02,f=.6): return move(clarao(im,t,ini,.1,f),sh,z)
# 1 e 14. a bandeja: Egito e hoje, a mesma pose
def oferta(t,hoje=False):
    ini=0 if not hoje else T13; u=t-ini; ab=ABRE if not hoje else 49.56; a=0. if t<ab else .60*min(1.15,mola(t,ab,12,6)); fe=0. if not hoje else sm(50.28,50.42,t); a*=1-fe; sh=tremor(t,[(0,22),(.60,18),(ABRE,34)] if not hoje else [(49.58,20),(50.40,12)])
    z=1.17+(.05*sm(.7,2.1,t)-.17*sm(3.0,4.3,t) if not hoje else .0+.05*sm(T13,49.5,t)-.05*sm(50.0,50.5,t)); M=lambda f:cam(560,1060,1+(z-1)*f,0,sh[0]*f,sh[1]*f+(70 if f>.95 else 50)*(1 if hoje else 1-.55*sm(3.0,4.3,t)))
    im=poe(zero(),VALE if not hoje else ESCR,M(.8)); mod=hoje; bx=mix(60,236,min(1.05,mola(t,ini-.16,8,7)))
    if not hoje:
        for i,(x,y,e) in enumerate(((985,1010,.60),(640,985,.56))): im=poe(im,camada(operario,x,y,e,t+i,(0,2)[i],(-.7,.1),'brava' if t<ABRE else 'o',1.),M(.92))
    fu=(t<ABRE) if not hoje else False; bo=('grita' if .56<t<1.35 else 'brava' if t<ABRE else 'o' if t<2.75 else 'serra') if not hoje else ('reta' if t<ab else 'o'); tw=7*math.sin(t*38)*(fu and .5<t<1.4)
    im=poe(im,camada(operario,848+tw,1064,1.02,t,1 if not hoje else 3,(-.85,.45) if t<ab-.02 or a>.2 else (-.8,.3),bo,1. if (not hoje and t<ABRE) or (not hoje and t>2.75) else -.2,moderno=mod,pisca=.9 if hoje and 48.75<t<48.87 else 0.),M(1.))
    s,c=S(); fumaca(c,848,838,t,1.0) if fu else None; im=poe(im,A(s),M(1.))
    bol=1. if not hoje else 0.; im=poe(im,camada(chefe,bx,1050,1.0,t,(.8,.25) if not hoje or t<ab else (.7,.6),'ri' if not hoje or t<ab else 'o',-.4,310,150+6*math.sin(t*5),a,bol,moderno=mod),M(1.))
    if hoje and a>.12: im=pipin(im,t,x=int(560+((bx+350)-560)*z),y=int(1060+(1196-1060)*z+70),e=.30*min(1.,a/.6),boca='mastiga' if 0 else 'ri',olhar='camera',p=16*abs(math.sin(t*13)))
    s,c=S(); d=t-ab
    if 0<=d<.45 and not fe: X,Y=bx+350,1090; [risco(c,[(X+math.cos(g)*(190+420*d),Y+math.sin(g)*(190+420*d)),(X+math.cos(g)*(280+640*d),Y+math.sin(g)*(280+640*d))],14,(255,255,255,max(0,1-d*2.3))) for g in np.arange(-3.0,.1,.36)]
    im=poe(im,A(s),M(1.))
    if not hoje:
        if .58<t<2.12: im=cola(im,CAR,560,600-900*sm(1.98,2.12,t),1.0*(1+1.6*max(0,1-(t-.58)/.10)),-7)
        im=pipin(im,t,x=965,y=1880,e=.34,boca='o' if t>ABRE else 'reta',olhar='esq',p=30*abs(math.sin((t-ABRE)*9))*math.exp(-(t-ABRE)*1.4) if t>ABRE else 0)
        if t>4.46: im=cola(im,ANOS,470,1730,mola(t,4.46,13,8),-2)
        return clarao(im,t,ABRE,.10,.6)
    return clarao(im,t,T13,.1,.6)
# 2. a tumba do rei
def tumba(t):
    im=poe(zero(),TUMBA,cam(540,960,1.05,0,0,-10*sm(T0,T2,t))); k=mola(t,7.02,10,7); hit=abs(math.sin(t*9.5)); sh=tremor(t,[(7.05,16)])
    if k>.02: im=poe(im,camada(farao,540,930+760*(1-min(1.04,k)),1.02,t,(-.7*math.sin(t*2),.4),'brava',1.,abs(math.sin(t*11))))
    b=lambda s:[(s*114,70),(s*196,60),(s*(150+30*hit),-70+90*hit)]; im=poe(im,camada(operario,196,1250,.86,t,2,(.2,-.6) if t<6.4 else (.6,.6),'reta' if t<6.4 else 'medo',.6 if t<6.4 else -1.,bd=b(1) if t<6.4 else [(114,70),(196,170),(230,60)],be=[(-114,70),(-190,150),(-120,60)] if t<6.4 else [(-114,70),(-196,170),(-230,60)]))
    im=poe(im,camada(operario,884,1250,.86,t+.4,0,(-.2,-.6) if t<6.4 else (-.6,.6),'reta' if t<6.4 else 'medo',.6 if t<6.4 else -1.,be=b(-1) if t<6.4 else [(-114,70),(-196,170),(-230,60)],bd=[(114,70),(190,150),(120,60)] if t<6.4 else [(114,70),(196,170),(230,60)])); s,c=S()
    if t<6.4: malho(c,330,1170+70*hit,.5-1.1*hit,.9); pincel(c,760,1190+60*hit,-.4,1.0); [elip(c,350+30*i,1130-90*((t*3+i*.3)%1),9,9,(240,210,160),5) for i in range(4)]
    im=poe(im,A(s)); im=cola(im,SEMR,540,320,mola(t,6.40,13,8),-3) if 6.38<t<7.4 else im; im=cola(im,RAMS,540,300,mola(t,7.52,13,8),-2) if t>7.5 else im
    return fecha(pipin(im,t,x=965,y=1880,e=.33,boca='reta' if t<7 else 'o',olhar='cima' if t>7.1 else 'esq'),t,T0,sh)
# 3. o salario era comida
def jantar(t):
    im=poe(zero(),CASA,cam(540,960,1.03,0,0,0)); sh=tremor(t,[(9.24,14),(9.98,26),(11.30,10)]); tri=t>9.98
    im=poe(im,camada(operario,286,1130,.92,t,0,(.6,-.5) if 9.1<t<9.98 else (.6,.6),'ri' if 9.1<t<9.98 else 'medo' if tri else 'reta',-.6 if not tri else -1.,cab='longa',vestido=True,be=[(-114,70),(-180,190),(-60,250)],bd=[(114,70),(180,190),(60,250)])); im=poe(im,camada(operario,800,1230,.66,t+1,1,(-.6,-.6) if 9.1<t<9.98 else (-.4,.6),'ri' if 9.1<t<9.98 else 'medo',-1.,cab='crianca',vestido=True,be=[(-114,70),(-180,190),(-60,250)],bd=[(114,70),(180,190),(60,250)]))
    s,c=S(); ret(c,60,1420,960,66,16,(170,112,74),13); [ret(c,x,1486,60,440,8,(140,90,62),12) for x in(120,900)]
    for x in(300,560,800): j=(10*abs(math.sin((t-11.3)*24))*math.exp(-(t-11.3)*4) if t>11.3 else 0); forma(c,[(x-96,1370-j),(x+96,1370-j),(x+56,1424-j),(x-56,1424-j)],(214,120,84),10,.10); elip(c,x,1370-j,96,20,(120,62,52),9)
    if tri: [elip(c,560+math.cos(t*7+i*2)*90,1310+math.sin(t*9+i*2)*36,9,7,INK,0) for i in(0,1)]
    im=poe(im,A(s)); k=mola(t,9.10,11,7)*(1-sm(9.96,10.06,t))
    if k>.03: im=poe(im,camada(sg,556,900,1.08*k,'GRÃO')) 
    s,c=S(); d=t-9.98; [elip(c,560+math.cos(g)*(60+420*d),860+math.sin(g)*(60+360*d),70*max(0,1-d*2),60*max(0,1-d*2),(255,250,236,max(0,1-d*2)),7) for g in np.arange(8)*.785] if 0<=d<.5 else None; im=poe(im,A(s))
    im=cola(im,SALC,540,330,mola(t,9.14,13,8),-2) if 9.1<t<9.98 else im; im=cola(im,D18,540,330,mola(t,10.02,13,8),-3) if tri else im; im=cola(im,RONC,800,1000,mola(t,11.20,13,7)*(1+.05*math.sin(t*40)),8) if t>11.18 else im
    return fecha(im,t,T2,sh)
# 4. largaram tudo, passaram e sentaram
def sg(c,tx='GRÃO'): saco_g(c,0,0,1.,tx)
def cai(t,g,alt,ch): d=t-g; q=.20; return alt+(ch-alt)*min(1,(d/q))**2 if d<q else ch-90*abs(math.sin((d-q)*11))*math.exp(-(d-q)*6)
SENT={}
def sentado(k,t,e,olhar=(0,.1),boca='brava',pisca=0.,an=1.):
    q=(k,int(t*6),e,olhar,boca,pisca>0,an)
    if q not in SENT:
        if len(SENT)>70: SENT.clear()
        SENT[q]=camada(operario,540,960,e,int(t*6)/6+k,k,olhar,boca,an,sentado=True,pisca=pisca)
    return SENT[q]
def desl(l,x,y): return cv2.warpAffine(l,np.float32([[1,0,x-540],[0,1,y-960]]),(W,H))
RODA=((0,250,1300,.66),(1,560,1240,.62),(2,860,1300,.66),(3,390,1470,.78),(0,730,1480,.78))
def largaram(t):
    if t<13.72:
        im=FUNDOS[...,:3].copy(); sh=tremor(t,[(g+.2,a) for g,a in((12.00,30),(12.26,18),(12.52,18),(12.80,26))]); s,c=S()
        for f,g,x,y,r,e in((malho,12.00,300,1560,1.9,2.5),(cinzel,12.26,800,1470,-1.2,2.3),(pincel,12.52,560,1640,1.2,2.3),(malho,12.80,820,1690,-1.7,2.2)):
            if t>g: d=t-g; f(c,x,cai(t,g,-300,y),r*min(1,d/.2)+.25*math.sin((d-.2)*16)*math.exp(-max(0,d-.2)*5)*(d>.2)+(1-min(1,d/.2))*2.5,e); poeira(c,x,y+90,d-.2,1.1)
        im=poe(im,A(s)); im=pipin(im,t,x=930,y=1390,e=.36,boca='o',olhar='esq',p=60*abs(math.sin((t-12.2)*8))*math.exp(-(t-12.2)*1.1) if t>12.2 else 0); return fecha(im,t,T3,sh)
    if t<14.74:
        u=t-13.72; im=poe(zero(),VALE,cam(540,960,1.12,0,90-120*u,0))
        for i,x in enumerate((130,950)): im=poe(im,camada(policial,x,930,.70,t+i,(.9*math.sin(t*5+i),.2),'o',-1.,-190 if i==0 else 190,40,[(130,76),(200,190),(170,330)],pl=(158,98,64) if i else None))
        for i in range(4): x=-320+u*820+i*250; im=poe(im,camada(operario,x,1230-14*abs(math.sin(t*9+i*1.6)),.86,t+i,i,(.8,0),'brava',1.,be=[(-114,70),(-190,160),(-120+60*math.sin(t*9+i),240)],bd=[(114,70),(190,160),(120+60*math.sin(t*9+i),240)],marcha=t+i*.35)) if -200<x<1280 else im
        im=cola(im,GUAR,540,320,mola(t,13.94,13,8),-2) if t>13.92 else im; return fecha(im,t,13.72)
    im=FUNDOS[...,:3].copy(); G=(14.80,14.96,15.12,15.28,15.44); s,c=S(); [poeira(c,x,y+300*e,t-g-.2,1.) for (k,x,y,e),g in zip(RODA,G)]
    for (k,x,y,e),g in zip(RODA,G): im=poe(im,desl(sentado(k,t,e),x,cai(t,g,-500,y))) if t>g else im
    im=poe(im,A(s)); im=pipin(im,t,x=1000,y=1640,e=.30,boca='reta',olhar='esq'); return fecha(im,t,14.74,tremor(t,[(g+.2,16) for g in G]))
# 5. voltem! ninguem levantou
def voltem(t):
    if t<18.50:
        im=poe(zero(),FUNDOS,cam(540,960,1.04,0,-20,0)); 
        for k,x,y,e in RODA[2:]+((1,1010,1500,.7),): im=poe(im,desl(sentado(k,t,e,(-.7,-.2),'brava'),x*.62+420,y+60))
        g=17.28<t<18.3; im=poe(im,camada(chefe,226,1010+8*math.sin(t*9),1.0,t,(.8,.4),'grita' if g else 'fala' if t>16.6 else 'reta',1.,sem=True,esq=[(-128,80),(-210,190),(-150,300)])); im=poe(im,camada(lambda c:braco_(c,[(128,80),(250,120),(340+20*math.sin(t*22)*g,20)],LINHO,PK[2],62,34),226,1010,1.0)); im=cola(im,BVOLTA,640,470,mola(t,17.26,13,8),2) if t>17.24 else im
        return fecha(im,t,T4,tremor(t,[(17.30,12)]))
    z=1.0+.05*sm(18.5,T5,t); im=poe(zero(),FUNDOS,cam(540,900,1.5*z,0,0,120))
    for i,(k,x,e) in enumerate(((0,170,1.12),(2,910,1.12),(1,540,1.34))): im=poe(im,desl(sentado(k,t,e,(-.0,.0),'reta',.95 if (19.02,19.42,18.86)[i]<t<(19.12,19.52,18.96)[i] else 0.,.7),x,1340 if i<2 else 1420))
    s,c=S(); x=1240-1500*(t-18.5)/(T5-18.5+.05); y=1640-110*abs(math.sin((t-18.5)*5)); c.save(); c.translate(x,y); c.rotate(-t*6); elip(c,0,0,104,98,(206,160,100),11); r=np.random.default_rng(2); [risco(c,[(r.uniform(-74,74),r.uniform(-70,70)) for _ in range(4)],8,(140,96,56)) for _ in range(9)]; c.restore(); im=poe(im,A(s)); im=cola(im,BFOME,560,470,mola(t,19.04,13,8),-2) if t>19.02 else im
    return fecha(im,t,18.50,(0,0),1.02)
# 6. bolinho contado
def conta(t):
    im=QUENTE.copy(); n=int(55*min(1,max(0,(t-20.55)/(22.50-20.55)))); im=poe(im,camada(operario,270,740,.80,t,3,(.5,.8),'fala' if 21.3<t<22.7 else 'reta',.2,cab='longa',vestido=True,bd=[(114,70),(220,150),(300+16*math.sin(t*16),190)])); s,c=S(); ret(c,30,1010,1020,640,26,(176,118,78),14); ret(c,54,1034,972,592,18,(214,160,110),0); im=poe(im,A(s)); s,c=S()
    for i in range(n): x,y=108+(i%11)*86,1130+(i//11)*112; g=20.55+(i+1)/55*(22.50-20.55); k=min(1.25,1+.6*max(0,1-(t-g)/.10)); (i==54 and t>22.72) or bolinho(c,x,y,.42*k)
    im=poe(im,A(s)); L=letra(str(n if t<22.74 else 54),mont(900,250),(255,255,255),20); im=cola(im,L,740,640,1.0+.06*math.sin(t*30)*(n<55),0); im=cola(im,tag('bolinhos',VERM_,64),740,840,mola(t,20.62,13,8),-3) if t>20.6 else im
    return fecha(pipin(im,t,x=1000,y=1700,e=.33,boca='ri' if t>22.72 else 'o',olhar='esq',p=20*abs(math.sin(t*9)) if t>22.7 else 0),t,T5,tremor(t,[(20.40,12),(22.50,12)]))
# 7. nao colou; outro templo; o atrasado apareceu
def naocolou(t):
    if t<23.92:
        im=RAIVA.copy(); h=23.26; im=poe(im,camada(chefe,540,1210,1.55,t,(0,-.6) if t<h else (.0,-.9),'reta' if t<h else 'o',-.6,sem=True)); s,c=S(); q=min(1,(t-T6)/(h-T6)); d=max(0,t-h); x,y=mix(1180,540,q),mix(1500,905,q)-300*math.sin(q*math.pi)*(q<1); y+=(160*min(1,d/.32)+2300*max(0,d-.34)**2); bolinho(c,x,y+60,1.7) if y<2100 else None; estrela(c,540,900,210*(1-d*4),t*2) if 0<d<.22 else None; [elip(c,540+a*(40+40*d),900+150*d,20,14,(255,240,206),6) for a in(-1,1)] if d>.1 else None; return fecha(poe(im,A(s)),t,T6,tremor(t,[(h,30)]))
    if t<26.26:
        im=poe(zero(),TEMPLO,cam(540,1000,1.02+.05*sm(23.92,26.2,t),0,0,0))
        for i in range(6): u=(t-23.60-i*.24)/.9; x=mix((-160,1240)[i%2],540,min(1,max(0,u))); e=mix(.92,.42,min(1,max(0,u))); y=mix(1300,1120,min(1,max(0,u))); im=poe(im,camada(operario,x,y-12*abs(math.sin(t*12+i)),e,t+i,i%4,(.6*(1,-1)[i%2],0),'grita',1.,be=[(-114,70),(-200,20),(-190,-110)],bd=[(114,70),(200,20),(190,-110)],marcha=t+i*.2)) if 0<u<1 else im
        im=cola(im,OCUP,540,720+0*t,0.94*mola(t,25.44,12,7),-2) if t>25.42 else im; return fecha(pipin(im,t,x=985,y=1640,e=.32,boca='o',olhar='esq'),t,23.92,tremor(t,[(25.46,20)]))
    im=LUZ.copy()
    for i,(x,k) in enumerate(((210,0),(870,2),(540,1))): im=poe(im,camada(operario,x,1050-34*abs(math.sin(t*8+i))*(t>26.9),.78,t+i,k,(0,.7) if t<26.9 else (0,-.2),'o' if t<26.9 else 'ri',-.6,be=[(-114,70),(-200,0),(-170+20*math.sin(t*12),-150)],bd=[(114,70),(200,0),(170+20*math.sin(t*12+1),-150)]))
    for i,(x,y,e) in enumerate(((250,1450,1.0),(830,1450,1.0),(540,1500,1.15))): g=26.36+i*.16; im=poe(im,camada(sg,x,cai(t,g,-300,y),e,'GRÃO')) if t>g else im
    im=cola(im,PAGO,540,560,1.0*(1+1.5*max(0,1-(t-26.98)/.10)),-10) if t>26.98 else im; return fecha(im,t,26.26,tremor(t,[(26.56,14),(26.72,14),(26.88,18),(27.06,30)]))
# 8. so que era o do mes passado
def _tabua():
    s,c=S(1000,1000); ret(c,20,20,960,960,20,(246,222,166),14); risco(c,[(500,60),(500,940)],10,(190,150,96)); risco(c,[(60,250),(940,250)],10,(190,150,96)); a=A(s)
    for tx,x in((('MÊS','PASSADO'),260),(('ESTE','MÊS'),740)):
        for j,w_ in enumerate(tx): l=letra(w_,mont(900,72),INK); h,w=l.shape[:2]; y=100+j*84; a[y-h//2:y-h//2+h,x-w//2:x-w//2+w]=poe_l(a[y-h//2:y-h//2+h,x-w//2:x-w//2+w],l)
    return a
TABUA=_tabua()
def faltava(t):
    im=FRIO.copy(); im=cola(im,TABUA,540,860,1.0*mola(t+.12,T7,12,8),0); s,c=S(); k=mola(t,28.50,12,7); [ (c.save(),c.translate(290,y),c.scale(k,k),saco_g(c,0,0,.62,'GRÃO'),c.restore()) for y in(790,1010)] if k>.02 else None
    if t>28.80: q=min(1,(t-28.80)/.18); P=[(190,1190),(270,1270),(420,1080)]; risco(c,[P[0],P[1]] if q<.4 else [P[0],P[1],(mix(270,420,(q-.4)/.6),mix(1270,1080,(q-.4)/.6))],58,INK); risco(c,[P[0],P[1]] if q<.4 else [P[0],P[1],(mix(270,420,(q-.4)/.6),mix(1270,1080,(q-.4)/.6))],34,(60,180,100))
    if t>29.30: [elip(c,780+math.cos(t*6+i*2)*70,900+math.sin(t*8+i*2)*60,10,8,INK,0) for i in(0,1,2)]
    im=poe(im,A(s)); im=cola(im,FALTA,776,1130,.86*(1+1.5*max(0,1-(t-29.54)/.10)),-9) if t>29.54 else im; im=poe(im,camada(operario,214,1700,.84,t,1,(.4,-.7) if t<30.0 else (0,0),'ri' if 28.6<t<29.5 else 'reta',-.3 if t<29.5 else .9)); im=pipin(im,t,x=930,y=1650,e=.36,boca='ri' if 28.6<t<29.5 else 'reta',olhar='cima' if t<30 else 'camera')
    return fecha(im,t,T7,tremor(t,[(29.60,28)]))
# 9. a policia
def policia(t):
    if t<32.86:
        im=RAIVA.copy(); k=min(1.03,mola(t,30.92,9,7)); z=1.+.12*sm(32.1,32.5,t); im=poe(im,camada(policial,540,1050+900*(1-k),1.34*z,t,(0,.5) if t<32.2 else (0,0),'reta',1.,-220,30,[(130,76),(230,170),(170,300)]))
        for i,(x,kk) in enumerate(((150,0),(930,2),(400,3),(700,1))): im=poe(im,camada(operario,x+5*math.sin(t*46+i),1760,.66,t+i,kk,(0,-.9),'medo',-1.,suor=1.)) 
        return fecha(im,t,T8,tremor(t,[(31.05,26),(31.70,16)]))
    u=t-32.86; im=poe(zero(),VALE,cam(540,960,1.10,0,60-34*u,0)); x0=-60+u*150
    fila=((4,-60),(3,170),(2,350),(1,560)); im=poe(im,camada(policial,x0+800,1010-10*abs(math.sin(t*8)),.92,t,(.7,0) if t<33.4 or t>34 else (-.7,0),'ri',-.4,-190,40,[(130,76),(236,10),(340,-60+14*math.sin(t*7))]))
    im=poe(im,camada(operario,x0+520,1130-12*abs(math.sin(t*8+1)),.84,t,0,(.7,-.1),'ri',-.4,cab='longa',vestido=True,be=[(-114,70),(-190,160),(-90,240)],bd=[(114,70),(190,160),(230,60)],marcha=t)); im=poe(im,camada(operario,x0+330,1310-22*abs(math.sin(t*11)),.52,t,1,(.7,-.2),'ri',-.6,cab='crianca',vestido=True,be=[(-114,70),(-210,10),(-200,-100)],bd=[(114,70),(210,10),(200,-100)],marcha=t))
    im=poe(im,camada(operario,x0+120,1130-12*abs(math.sin(t*8+2)),.88,t,2,(.7,0),'ri',-.2,be=[(-114,70),(-210,0),(-90,-330)],bd=[(114,70),(210,0),(90,-330)],marcha=t+.3)); s,c=S(); elip(c,x0+120,790-12*abs(math.sin(t*8+2)),150,96,(196,110,90),11); risco(c,[(x0+20,790),(x0+220,790)],8,(150,76,64)); bode(c,x0-130,1500,1.05,t); im=poe(im,A(s)); im=pipin(im,t,x=int(x0-176),y=1398,e=.32,boca='ri',olhar='camera',p=22*abs(math.sin(t*9))) if x0>140 else im
    im=cola(im,PROX,560,330,mola(t,34.40,13,8),-2) if t>34.38 else im; return fecha(im,t,32.86)
# 10. um jarro para todo mundo
def jarro(c,x,y,e,t=0,brilho=0.):
    c.save(); c.translate(x,y); c.scale(e,e); [risco(c,[(math.cos(a)*150,-60+math.sin(a)*150),(math.cos(a)*(190+16*math.sin(t*9)),-60+math.sin(a)*(190+16*math.sin(t*9)))],12,(255,244,160,brilho)) for a in np.arange(10)*math.pi/5+t*.6] if brilho>0 else None
    [tubo(c,[(s*52,-120),(s*110,-90),(s*78,-30)],20,(196,110,72),9) for s in(-1,1)]; forma(c,[(-46,-160),(46,-160),(40,-110),(96,-30),(70,70),(30,104),(-30,104),(-70,70),(-96,-30),(-40,-110)],(222,136,90),11,.14,lambda c:(cor(c,(182,98,64)),c.rectangle(30,-200,120,340),c.fill(),cor(c,(250,220,166)),c.rectangle(-120,-40,240,26),c.fill())); [elip(c,u,-168-abs(u)*.1,24,20,(255,252,240),8) for u in(-34,34,0)]; c.restore()
def espiga(c,x,y,e,t): c.save(); c.translate(x,y); c.scale(e,e); c.rotate(.05*math.sin(t*4)); [ (tubo(c,[(a*20,160),(a*60,-60)],10,(214,160,60),6),[elip(c,a*60+s*18,-60-k*30,14,22,(250,206,90),6,s*.5) for k in range(5) for s in(-1,1)]) for a in(-1,0,1)]; c.restore()
def cerveja(t):
    if t<37.72:
        im=QUENTE.copy(); im=poe(im,camada(operario,300,1200,1.06,t,2,(.5,-.7),'ri' if t>36.0 else 'fala',-.7,be=[(-114,70),(-190,170),(-60,210)],bd=[(114,70),(200,40),(210,-110)])); s,c=S(); k=mola(t,35.86,11,7)
        if k>.02: c.save(); c.translate(620,700); c.scale(k,k); [elip(c,x,y,r,r,(255,255,255),10) for x,y,r in((-200,330,30),(-150,250,44))]; ret(c,-330,-210,740,430,150,(255,255,255),13); c.restore()
        espiga(c,470,720,min(1.,1.0*mola(t,36.0,11,7)),t) if t>36.0 else None
        if t>36.55: q=min(1,(t-36.55)/.16); risco(c,[(590,700),(590+110*q,700)],34,INK); risco(c,[(590,700),(590+110*q,700)],14,(255,206,84)); (q>=1 and forma(c,[(690,656),(760,700),(690,744)],(255,206,84),10,.02))
        jarro(c,850,730,1.12*mola(t,36.90,11,7),t,min(1,max(0,t-36.95)*4)) if t>36.90 else None
        return fecha(pipin(poe(im,A(s)),t,boca='o',olhar='esq',p=26*abs(math.sin(t*8)) if t>36.9 else 0),t,T9,tremor(t,[(36.94,12)]))
    z=mix(1.75,1.0,sm(38.55,39.05,t)); M=cam(540,1420,z,0,0,mix(120,452,sm(38.55,39.05,t))); im=poe(zero(),FUNDOS,cam(540,1420,1+(z-1)*.9,0,0,mix(120,452,sm(38.55,39.05,t)))); P=[(k%4,x,y,e) for k,(x,y,e) in enumerate(((120,1000,.46),(330,960,.44),(540,940,.44),(750,960,.44),(960,1000,.46),(190,1180,.54),(890,1180,.54),(420,1130,.52),(660,1130,.52)))]
    if t>38.4:
        for i,(k,x,y,e) in enumerate(P): im=poe(im,camada(operario,x,y,e,int(t*8)/8+i,k,((540-x)/500,.9),'o' if t<39.5 else 'reta',-.7 if t<39.5 else .8),M)
    s,c=S(); ret(c,420,1500,240,150,18,(214,170,120),12); jy=cai(t,37.98,200,1470); jarro(c,540,jy-28,.46,t); poeira(c,540,1640,t-38.2,.8); im=poe(im,A(s),M)
    k=mola(t,39.05,11,7); im=pipin(im,t,x=790,y=int(1690+300*(1-min(1,k))),e=.36,boca='o',olhar='esq') if k>.02 else im
    if t>39.36: q=min(1,(t-39.36)/.16); s,c=S(); tubo(c,[(772,1566),(mix(772,690,q),mix(1566,1330,q)),(mix(772,560,q),mix(1566,1376,q))],17,(255,236,150),8); im=poe(im,A(s))
    im=cola(im,JARR,540,300,mola(t,38.20,13,8),-3) if t>38.18 else im; return fecha(im,t,37.72,tremor(t,[(38.18,22)]))
# 11. tochas
def tocha(c,x,y,t,e=1.): c.save(); c.translate(x,y); c.scale(e,e); ret(c,-14,-30,28,220,8,(150,96,62),9); [forma(c,[(-w_,-20),(-w_*.8,-80-10*math.sin(t*13+w_)),(8*math.sin(t*17),-h_-24*math.sin(t*15+w_)),(w_*.8,-80-10*math.sin(t*12+w_)),(w_,-20)],q,b,.16) for w_,h_,q,b in((52,190,(255,130,40),10),(32,130,(255,200,80),0),(16,80,(255,246,200),0))]; c.restore()
def tochas(t):
    im=poe(zero(),TNOITE,cam(540,960,1.02+.05*sm(T10,T11,t),0,0,0)); s,c=S(); pe=12*math.sin(t*30)*(t>40.7); im=poe(im,camada(chefe,540+pe,1085,.44,t,(.6*math.sin(t*6)*(t>40.6),.2),'medo' if t>40.7 else 'reta',-1.,sem=True,suor=1.*(t>40.7)))
    luz=np.zeros((H//8,W//8),np.float32); yy,xx=np.mgrid[0:H//8,0:W//8]*8.; P=[]
    for i,(k,x,y,e) in enumerate(((0,120,1180,.74),(2,960,1180,.74),(1,372,1450,.86),(3,712,1450,.86))): g=40.60+i*.16; q=min(1.04,mola(t,g,10,7)); yb=y+800*(1-q)-8*abs(math.sin(t*4+i)); up=[(114*(1,-1)[x>540],70),(210*(1,-1)[x>540],10),(196*(1,-1)[x>540],-150)]; im=poe(im,camada(operario,x,yb,e,t+i,k,(.0,.0),'brava',1.,be=up if x>540 else [(-114,70),(-180,180),(-90,250)],bd=up if x<540 else [(114,70),(180,180),(90,250)])) if q>.02 else im; P.append((x+up[2][0]*e,yb-190*e,e,g))
    s,c=S(); [tocha(c,x,y,t+i,.95*e+.1) for i,(x,y,e,g) in enumerate(P) if t>g]; im=poe(im,A(s))
    for x,y,e,g in P: luz+=np.exp(-((xx-x)**2+(yy-y)**2)/(300.+16*math.sin(t*19+x))**2)*(t>g)
    L=cv2.resize(np.clip(luz,0,1.),(W,H))[...,None]; im=np.clip(im*(.56+.50*L)+L*np.array([0,20,46],np.float32),0,255).astype(np.uint8); return fecha(im,t,T10,tremor(t,[(40.7,8),(40.86,8),(41.02,8),(41.18,8)]))
# 12. o salario
def salario(t):
    if t<44.56:
        k=sm(43.8,44.5,t); im=FRIO.copy(); s,c=S(); ret(c,250,560,580,900,14,(150,96,66),15); [ret(c,290+i*260,610,240,800,8,(120,74,54),10) for i in(0,1)]; [elip(c,x,1010,22,22,OURO,8) for x in(500,580)]; risco(c,[(540,570),(540,1450)],10+34*k*abs(math.sin(t*26)),(255,246,190)); im=poe(im,A(s))
        for i,(x,kk) in enumerate(((150,0),(930,2),(380,3),(700,1))): im=poe(im,camada(operario,x,1640,.74,t+i,kk,(0,-.9),'o' if t>43.8 else 'reta',-.8,braco=False)) if 0 else poe(im,camada(operario,x,1640,.74,t+i,kk,(0,-.9),'o' if t>43.8 else 'reta',-.8))
        return fecha(im,t,T11,(3*math.sin(t*50)*k,3*math.cos(t*47)*k),1.02+.06*k)
    im=LUZ.copy(); d=t-44.56; r=np.random.default_rng(7)
    for i,(x,k,e) in enumerate(((190,0,.80),(890,2,.80),(540,1,.92))): im=poe(im,camada(operario,x,1080-60*abs(math.sin(t*9+i*.9)),e,t+i,k,(0,-.3),'ri',-.7,be=[(-114,70),(-210,0),(-190+20*math.sin(t*13),-160)],bd=[(114,70),(210,0),(190+20*math.sin(t*13+1),-160)]))
    for i,(x,y,e) in enumerate(((180,1410,1.0),(900,1410,1.0),(350,1470,1.06),(730,1470,1.06),(540,1500,1.18))): im=poe(im,camada(sg,x,cai(t,44.50+i*.05,-200,y),e,'GRÃO'))
    s,c=S(); [elip(c,r.uniform(0,W),(-100+1500*((d*1.1+r.uniform(0,1))%1)),13,18,(250,206,90),6,r.uniform(0,3)) for _ in range(34)]; im=poe(im,A(s)); im=cola(im,SACOS,540,330,mola(t,44.92,13,8),-2) if t>44.9 else im; im=pipin(im,t,x=540,y=int(cai(t,44.70,-200,1500)-150),e=.36,boca='ri',olhar='camera',p=40*abs(math.sin(t*9))*(t>45)) if t>44.72 else im; return fecha(im,t,44.56,tremor(t,[(44.70,26),(44.9,14)]),1.02,.9)
# 13. o papiro
def _papiro():
    s,c=S(900,900); forma(c,[(40,60),(860,40),(850,300),(870,560),(840,850),(500,866),(60,850),(74,560),(46,320)],(232,196,132),13,.05); r=np.random.default_rng(3)
    for y in range(8): [hiero(c,130+x*82+r.uniform(-6,6),150+y*88,int(r.integers(0,24)),.62) for x in range(9) if not(y>5 and x>6)]
    [elip(c,x,y,rr,rr*.7,(150,104,70),7) for x,y,rr in((690,740,34),(90,480,20))]; return A(s)
PAPIRO=_papiro()
def papiro(t):
    im=MUSEU.copy(); s,c=S(); ret(c,90,470,900,900,20,(40,34,66),16); ret(c,110,490,860,860,12,(70,62,104),0); im=poe(im,A(s)); im=cola(im,PAPIRO,540,920,.90+.02*math.sin(t*2),.5*math.sin(t*1.6)); s,c=S(); u=(t-T12)*.55; [forma(c,[(x,480),(x+70,480),(x-250,1360),(x-320,1360)],(255,255,255,.16),0,.0) for x in(300+900*u,420+900*u)]; ret(c,90,470,900,900,20,None,16) if 0 else None; im=poe(im,A(s)); im=cola(im,TURIM,540,1450,mola(t,46.14,13,8),-1.5) if t>46.12 else im; im=cola(im,ANO,540,330,mola(t,46.42,13,8),-2) if t>46.4 else im
    return fecha(pipin(im,t,x=930,y=1880,e=.40,boca='o',olhar='esq'),t,T12,(0,0),1.02+.04*sm(T12,T13,t))
def quadro(t):
    for f,b in((oferta,T0),(tumba,T2),(jantar,T3),(largaram,T4),(voltem,T5),(conta,T6),(naocolou,T7),(faltava,T8),(policia,T9),(cerveja,T10),(tochas,T11),(salario,T12),(papiro,T13)):
        if t<b: return f(t)
    return oferta(t,True)
def YL(t): return 1560 if t<T2 else 1720 if t<T3 else 1770 if t<T4 else 1770 if t<18.5 else 1800 if t<T5 else 1740 if t<T6 else 1720 if t<23.92 else 1760 if t<26.26 else 1800 if t<T7 else 1760 if t<T8 else 1420 if t<32.86 else 1730 if t<T9 else 1740 if t<37.72 else 1790 if t<T10 else 1760 if t<T11 else 1740 if t<44.56 else 1800 if t<T12 else 1600 if t<T13 else 1560
if __name__=='__main__': roda(quadro,TM,'atrasou bolinho faraós tumba rei comida janta ferramentas guardas templo voltar ninguém contado colou outro atrasado apareceu passado faltava deste polícia família próximo cerveja jarro mundo tochas depois salário greve antiga empresa',dict(A=faixa(['Quando o salário atrasa','e a chefia manda bolinho'],70),B=faixa(['A primeira greve','da história'],82)),T0,YL,round(FIM*30))
