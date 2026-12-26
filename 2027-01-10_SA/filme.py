# linha do tempo do short do farejador de cafe
import os,sys; F3=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[F3+'/2027-01-10_SA',F3+'/2027-01-09_SA']
from comum import *
from cafe import *
B='/tmp/r10'; TM=json.load(open(B+'/timing.json')); FIM=25.5; T0,T2,T3,T4,T5,T6=4.05,6.32,11.20,14.86,18.82,22.88; BAM2=1.95
TOC=letra('TOC! TOC!',mont(900,150),(255,226,90),16); PROF=lado('emprego de verdade',(214,60,66),72)
def cozinha(t,fim=False):
    sh=tremor(t,[(0,26),(.62,16),(BAM2,38)]) if not fim else tremor(t,[(24.72,14),(24.95,14),(25.18,16)]); z=1.02+(.05*sm(.9,1.9,t)*(t<BAM2)+.03*(1-sm(2.5,3.4,t))*(t>=BAM2) if not fim else .05*(1-sm(T6,24.4,t))); M=lambda f:cam(420,1120,1+(z-1)*f,0,sh[0]*f+30,sh[1]*f+120)
    im=poe(zero(),COZ,M(.9)); s,c=S(); ab=0 if fim or t<BAM2 else min(1.06,mola(t,BAM2,13,6)); ba=lambda L:sum(math.exp(-(t-g)*9)*math.sin((t-g)*46) for g in L if t>=g); porta(c,ab,6*ba((0,.62)) if not fim else 5*ba((24.72,24.95,25.18)))
    ch=.5+.5*math.sin(t*13); L0=[(900,1080),(860,840),(740,760),(660,900),(600,990)]
    if not fim and t<BAM2: espia(c,t,ch,18*sm(.7,1.5,t)+8*math.sin(t*6.5))
    if fim and t<24.5: 0
    if fim and t>24.62: espia(c,t,ch,-230*(1-sm(24.62,24.86,t)))
    im=poe(im,A(s),M(1.)); av=(.0 if fim or t<BAM2 else mola(t,BAM2+.02,11,7))
    if av>.02: im=poe(im,camada(farejador,mix(120,318,min(1.08,av)),1080+7*abs(math.sin(t*9))*(t<4),.98*min(1.04,.6+.4*av),t,(.8,.1),'grita' if t<2.75 else 'serra',ch,'aponta'),M(1.02))
    ol=((-.9,.1) if not fim else (-.1,.5) if t<24.72 else (-.9,.1)); im=poe(im,camada(dona,800,1080+(5*math.sin(t*30) if not fim and t<.3 else 0),.92,t,'o' if not fim else 'ri' if t<24.72 else 'o',ol,True,1. if not fim else .0 if t<24.72 else 1.),M(1.)); im=poe(im,MES2,M(1.05)); s,c=S(); (cheiro(c,L0 if not fim else [(900,1080),(860,840),(740,760),(640,860),(480,900)],t,a=.9 if not fim else .9*sm(T6,23.4,t)) if (fim or t<BAM2) else None); im=poe(im,A(s),M(1.)); s,c=S()
    if not fim and t<.30: estrela(c,350,900,190*(.6+.4*mola(t+.03,0,26,12)),0)
    if not fim and BAM2<=t<BAM2+.5: d=t-BAM2; [risco(c,[(330+math.cos(a)*(330+500*d),950+math.sin(a)*(330+500*d)),(330+math.cos(a)*(430+700*d),950+math.sin(a)*(430+700*d))],16,(255,255,255,max(0,1-d*2.1))) for a in np.arange(-1.5,1.6,.42)]
    k=0 if fim else 60*sm(BAM2,BAM2+.25,t); caneca(c,866-k*.1,1842+k*.4,.52,t,(255,150,60),1. if fim or t<BAM2 else 0.) if fim or t<BAM2+.25 else None
    im=poe(im,A(s),M(1.)); im=com_pipo(im,x=975,y=1885,esc=.34,t=t,boca=('fala' if t<23.6 else 'reta') if fim and t<24.72 else 'o',olhar='esq',pula=26*abs(math.sin((t-BAM2)*9))*math.exp(-(t-BAM2)*2) if not fim and t>BAM2 else 0)
    if not fim and t>2.80: im=cola(im,PROF,540,1690,mola(t,2.80,13,8),-2)
    if fim and t>24.72: im=cola(im,TOC,430,640,mola(t,24.72,14,7)*(1+.05*math.sin(t*44)),-6)
    return clarao(im,t,BAM2,.10,.7) if not fim else clarao(im,t,T6,.1,.5)
ROXO=luzes(540,760,(196,130,214),(66,38,106)); FRED=etiqueta('Frederico, rei da Prússia',INK,(255,250,232),56)
def manda(t):   # sobe pelos fios ate o rei
    u=sm(4.85,5.72,t); y0=mix(-640,60,u); sh=tremor(t,[(T0,14),(5.80,30)]); im=move(ROXO,(0,.35*y0)); s,c=S(); dz=1+.05*sm(5.72,6.3,t)
    hx=(300,780); hy=700+y0+14*math.sin(t*5); bx=(430,650); by=1770+y0
    im=poe(im,camada(rei,540,590+y0,1.25*dz,t,'ri',(0,.7),'fios',((-196,150+12*math.sin(t*5)),(196,150-12*math.sin(t*5)))))
    for i in(0,1): risco(c,[(540+(-245,245)[i]*dz,590+y0+(150+12*math.sin(t*5)*(1,-1)[i])*1.25*dz),(540+(-150,150)[i],1560+y0)],7,(255,246,230))
    im=poe(im,A(s)); im=poe(im,camada(farejador,540+8*math.sin(t*5),1500+y0,.82,t,(0,-.9) if t>4.7 else (.6,.2),'serra' if t<4.8 else 'triste',.2,'placa'))
    im=com_pipo(im,x=950,y=1850,esc=.36,t=t,boca='o',olhar='cima' if t>4.8 else 'esq',pula=0) if t>5.7 else im
    im=cola(im,FRED,540,1120,mola(t,5.98,13,8),-2) if t>5.96 else im
    return move(clarao(clarao(im,t,T0,.1,.6),t,5.78,.1,.6),sh,1.03)
VERM=luzes(540,900,(255,176,120),(190,60,60)); ANO=lado('1781',(52,84,160),84,(255,226,120)); OUROF=luzes(540,900,(255,226,150),(214,130,50)); SOREI=lado('CAFÉ? SÓ O DO REI',(112,62,150),76,(255,226,120))
def frigideira(c,x,y,t,v): 
    tubo(c,[(x+170,y),(x+420,y-70)],44,(80,60,64),11); forma(c,[(x-220,y-30),(x+220,y-30),(x+180,y+70),(x-180,y+70)],(60,62,84),12,.12); elip(c,x,y-30,220,52,(84,88,112),12); r=np.random.default_rng(3)
    for i in range(22): f=r.uniform(0,6.28); h=abs(math.sin(t*(7+i%4)+f))*v*(60+r.uniform(0,170)); elip(c,x+r.uniform(-160,160),y-40-h+r.uniform(-14,14),24,17,mc((176,190,110),CAFE,sm(6.6,7.8,t)),7,f+t*3*v)
def fogo(c,x,y,t): [forma(c,[(x+k*92-46,y),(x+k*92-30,y-60-20*math.sin(t*11+k)),(x+k*92,y-120-34*math.sin(t*13+k*2)),(x+k*92+30,y-60-20*math.sin(t*12+k)),(x+k*92+46,y)],(255,150,50),9,.14) for k in(-1.5,-.5,.5,1.5)]; [forma(c,[(x+k*92-22,y),(x+k*92,y-56-16*math.sin(t*14+k)),(x+k*92+22,y)],(255,226,110),0,.14) for k in(-1.5,-.5,.5,1.5)]
def torra(t):
    if t<9.12:
        im=VERM.copy(); s,c=S(); v=.35+.65*sm(6.9,7.6,t); ret(c,250,1420,580,70,16,(90,60,70),11); fogo(c,540,1424,t); frigideira(c,500,1230,t,v if t<8.42 else .12); [cheiro(c,[(420+k*150,1080),(380+k*160,900),(470+k*140,720),(400+k*160,520)],t+k,20,.7) for k in(0,1)] if t<8.42 else None; im=poe(im,A(s))
        if t>8.40:
            k=1+1.6*max(0,1-(t-8.40)/.10); s,c=S(); c.save(); c.translate(540,1050); c.scale(k,k); c.new_path(); c.arc(0,0,390,0,7); c.set_line_width(116); cor(c,INK); c.stroke(); c.move_to(-262,-262); c.line_to(262,262); c.set_line_width(116); c.stroke(); c.arc(0,0,390,0,7); c.set_line_width(86); cor(c,(226,40,52)); c.stroke(); c.move_to(-262,-262); c.line_to(262,262); c.stroke(); c.restore(); im=poe(im,A(s))
        im=cola(im,ANO,540,300,mola(t,6.62,13,8),-3) if t>6.6 else im; im=com_pipo(im,x=950,y=1850,esc=.36,t=t,boca='o' if t>8.45 else 'reta',olhar='esq',pula=0); return move(clarao(im,t,T2,.1,.6),tremor(t,[(8.50,30)]),1.02+.03*sm(T2,8.4,t))
    im=OUROF.copy(); a=mola(t,9.14,9,7); im=poe(im,camada(rei,540,850+500*(1-min(1,a)),1.18,t,'ri',(0,.4),'fios',((-300+40*sm(9.7,10.1,t),240),(300-40*sm(9.7,10.1,t),240)))); s,c=S()
    for i,(x,y,e) in enumerate(((150,1330,1.05),(930,1330,1.05),(340,1470,1.12),(740,1470,1.12),(540,1560,1.2))): k=mola(t,9.36+i*.11,11,7); saco(c,x,y+700*(1-min(1.05,k)),e) if k>.02 else None
    [ (lambda u,x:(elip(c,x,300+1100*u,30*abs(math.cos(t*7+i))+6,30,OURO,8)) if 0<u<1 else None)(((t-9.9)*1.1+i*.137)%1 if t>9.9 else -1,90+i*128) for i in range(8)]; im=poe(im,A(s)); im=cola(im,SOREI,540,240,mola(t,10.12,13,8)*.96,-2) if t>10.1 else im
    return move(clarao(im,t,9.12,.1,.6),tremor(t,[(9.6,10),(9.85,10)]),1.02)
AZF=luzes(540,900,(170,206,240),(60,88,160)); CEM=lado('uns 400 ex-soldados',(214,60,66),76)
def _rua2():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,1300,(0,(120,176,232)),(1,(236,226,206)))); c.fill(); r=np.random.default_rng(8)
    for k,(x,w,h,q) in enumerate(((-40,250,420,(226,150,110)),(230,220,520,(150,176,140)),(470,250,440,(236,200,130)),(740,210,560,(190,130,140)),(960,220,460,(140,166,196)))): casinha(c,x,1420,w,h,q,0)
    c.rectangle(0,1420,W,520); c.set_source(grad(0,1420,0,1920,(0,(170,160,160)),(1,(120,108,120)))); c.fill(); risco(c,[(0,1420),(W,1420)],12); [elip(c,60+k*150+(j%2)*75,1480+j*70,60,24,(150,140,144),6) for j in range(6) for k in range(-1,8)]; return A(s)
RUA2=_rua2()
def exercito(t):
    if t<13.70:
        im=AZF.copy(); ma=lambda i:14*abs(math.sin(t*9.2+i*.0))
        for j,(y,e,n,dx) in enumerate(((800,.42,7,172),(960,.58,5,232),(1160,.80,3,330))):
            k=mola(t,(12.62,12.30,11.24)[j],10,7)
            if k<.02: continue
            for i in range(n): x=540+(i-(n-1)/2)*dx; im=poe(im,camada(farejador,x,y+900*(1-min(1.03,k))-ma(i)*e,e,t+i*.7,(0,.1),'serra',.3+.3*math.sin(t*9+i),'baixo')) if (j==2 or True) else im
        im=cola(im,CEM,540,330,mola(t,12.90,13,8),-2) if t>12.88 else im; return move(clarao(im,t,T3,.1,.6),(0,5*abs(math.sin(t*9.2))),1.02)
    u=(t-13.70)/(T4-13.70); M=cam(540,960,1.04,0,-60*u,0); im=poe(zero(),RUA2,M); s,c=S(); [cheiro(c,[(x,y),(x-40,y-120),(x+40,y-240),(x-20,y-360)],t+x,18,.75) for x,y in((340,880),(850,840))]
    im=poe(im,A(s),M); s,c=S(); x=mix(-420,470,sm(13.70,14.55,t)); ch=.5+.5*math.sin(t*15); narigao(c,x,1010+26*math.sin(t*7),2.9,t,ch,.05*math.sin(t*7)); im=poe(im,A(s))
    for i,x0 in enumerate((180,560,930)): im=poe(im,camada(farejador,x0+30*math.sin(t*3+i),1520-12*abs(math.sin(t*10+i)),.44,t+i,(.8*math.sin(t*4+i),-.4),'serra',ch,'baixo'))
    return move(clarao(im,t,13.70,.1,.5),tremor(t,[(14.3,8)]),1.02)
VRD=luzes(540,900,(200,236,190),(60,140,110)); LAR=luzes(540,900,(255,206,130),(226,110,60)); QUARTO=lado('1/4 PRA ELE',(214,60,66),88); MUL=carimbo('MULTA!',(206,34,44),190)
def _papel():
    s,c=S(760,900); ret(c,20,20,720,860,14,(255,250,236),12); a=A(s)
    for tx,z,y in(('CAFÉ ESCONDIDO',66,110),('em casa',50,190)): l=letra(tx,mont(900,z),INK); h,w=l.shape[:2]; a[y-h//2:y-h//2+h,380-w//2:380-w//2+w]=poe_l(a[y-h//2:y-h//2+h,380-w//2:380-w//2+w],l)
    s,c=S(760,900); [risco(c,[(90,560+k*70),(670-90*(k%2),560+k*70)],12,(190,186,196)) for k in range(4)]; caneca(c,380,410,1.35,0,(255,150,60),0.); return poe_l(a,A(s))
PAPEL=_papel()
def multa(t):
    if t<16.70:
        im=VRD.copy()
        if t<15.95: s,c=S(); caneca(c,760,1260,1.9,t,(255,150,60)); cheiro(c,[(740,1040),(640,900),(520,980),(420,930)],t,28); x=mix(-300,150,sm(T4,15.3,t))+18*math.sin(t*9); narigao(c,x,960,1.75,t,.5+.5*math.sin(t*16),.04*math.sin(t*9)); im=poe(im,A(s)); im=com_pipo(im,x=950,y=1850,esc=.36,t=t,boca='o',olhar='esq',pula=0); return move(clarao(im,t,T4,.1,.6),(0,0),1.02+.03*sm(T4,15.9,t))
        im=cola(im,PAPEL,540,940,1.16*mola(t+.1,15.95,13,8),-3); im=cola(im,MUL,540,1010,1.0*(1+1.5*max(0,1-(t-16.02)/.10)),-14) if t>16.02 else im; return move(im,tremor(t,[(16.12,42)]),1.02)
    im=LAR.copy(); g=sm(18.0,18.35,t); im=poe(im,camada(farejador,540,1180,1.30,t,mix(-.5,.0,g) if 0 else (0,-.7) if t<17.95 else (0,.1),'serra' if t<17.95 else 'ri',.3+.6*(t>17.9)*abs(math.sin(t*10)),'placa')); s,c=S(); k=mola(t,16.80,10,7); ab=96*mola(t,17.92,12,8) if t>17.9 else 0; moeda(c,520,470+0*k,230*min(1.05,k),1,ab) if k>.03 else None; im=poe(im,A(s))
    im=cola(im,QUARTO,540,1560,mola(t,17.98,13,8),-3) if t>17.96 else im; return move(clarao(im,t,16.70,.1,.6),tremor(t,[(17.96,14)]),1.02)
CIN=luzes(540,900,(206,210,226),(96,100,130)); A86,A87=lado('1786',(60,56,84),84,(255,226,120)),lado('1787',(214,60,66),84,(255,226,120))
def _lei():
    s,c=S(640,820); ret(c,20,20,600,780,10,(250,234,196),12); a=A(s)
    for tx,z,y,q in(('LEI',150,140,(150,40,56)),('DO CAFÉ',92,260,(150,40,56)),('torrar em casa',44,360,INK),('PROIBIDO',84,440,INK)): l=letra(tx,mont(900,z),q); h,w=l.shape[:2]; a[y-h//2:y-h//2+h,320-w//2:320-w//2+w]=poe_l(a[y-h//2:y-h//2+h,320-w//2:320-w//2+w],l)
    s,c=S(640,820); [risco(c,[(80,550+k*62),(560-80*(k%2),550+k*62)],11,(206,186,150)) for k in range(3)]; elip(c,500,720,44,44,(214,60,66),9); return poe_l(a,A(s))
LEI=_lei(); EMP=_e=None
def _placa_emp():
    s,c=S(760,420); ret(c,16,16,728,388,16,(222,176,120),13); a=A(s)
    for tx,z,y in(('PROCURO EMPREGO',64,120),('cheiro muito bem',58,220),('(experiência: 6 anos)',46,310)): l=letra(tx,mont(900 if z!=46 else 700,z),INK); h,w=l.shape[:2]; a[y-h//2:y-h//2+h,380-w//2:380-w//2+w]=poe_l(a[y-h//2:y-h//2+h,380-w//2:380-w//2+w],l)
    return a
EMP=_placa_emp()
def trono(c): 
    forma(c,[(-230,-420),(-250,-560),(-120,-500),(0,-620),(120,-500),(250,-560),(230,-420),(230,240),(-230,240)],OURO,13,.05); ret(c,-180,-400,360,560,40,(170,40,66),11); [elip(c,u,v,15,15,OURO,6) for u in(-90,0,90) for v in(-290,-170,-50)]; ret(c,-290,120,580,110,26,(214,60,84),13); [ret(c,s*270-46,-60,92,420,24,OURO,12) for s in(-1,1)]; ret(c,-250,230,500,110,14,OURO,12)
def acabou(t):
    if t<19.78:
        im=CIN.copy(); im=poe(im,camada(trono,540,1080,1.12)); s,c=S(); y=mix(-200,1136,min(1,((t-T5+.05)/.52)**2)) if t<19.29 else 1136-70*abs(math.sin((t-19.29)*9))*math.exp(-(t-19.29)*5); c.translate(540,y); c.rotate(.12*math.sin((t-19.29)*10)*math.exp(-(t-19.29)*4) if t>19.29 else .3*(19.29-t)); c.scale(1.35,1.35); forma(c,[(-120,60),(-134,-50),(-70,4),(0,-80),(70,4),(134,-50),(120,60)],OURO,11,.02); [elip(c,x,v,14,14,q,6) for x,v,q in((-136,-54,(214,60,84)),(0,-86,(60,150,214)),(136,-54,(214,60,84)))]; ret(c,-124,40,248,34,8,(236,170,50),8); im=poe(im,A(s)); im=cola(im,A86,540,300,mola(t,19.30,13,8),-3) if t>19.28 else im; return move(clarao(im,t,T5,.1,.6),tremor(t,[(19.29,16)]),1.02)
    if t<21.30:
        im=AZF.copy(); d=max(0,t-20.14); g=-2+ (46*min(1,d/.30) if d<.55 else 46+240*(d-.55)); y=880+(0 if d<.55 else 2600*(d-.55)**2); s,c=S(); elip(c,540,560,20,20,(90,60,70),8); im=poe(im,A(s)); im=cola(im,LEI,540+ (90*min(1,d/.3) if d<.55 else 90+120*(d-.55)),y,1.16*mola(t,19.80,12,8),g); im=cola(im,A87,540,300,mola(t,20.66,13,8),-3) if t>20.64 else im; im=com_pipo(im,x=950,y=1850,esc=.36,t=t,boca='o' if t>20.2 else 'reta',olhar='esq',pula=24*abs(math.sin(t*8)) if t>20.7 else 0); return move(clarao(im,t,19.78,.1,.5),tremor(t,[(20.16,12),(21.0,20)]),1.02)
    im=CIN.copy(); a=mola(t,21.32,10,7); im=poe(im,camada(farejador,540,1090+500*(1-min(1,a)),1.22,t,(0,.6) if t<22.3 else (.0,.0),'triste',.1,'placa',True,1.)); im=cola(im,EMP,540,1420+500*(1-min(1,a)),1.0,-2+1.2*math.sin(t*3)); s,c=S(); [elip(c,430-(t*0),1010+((t*260)%300),13,18,(150,210,255),6)] if 0 else None; return move(clarao(poe(im,A(s)),t,21.30,.1,.5),(0,0),1.02+.02*sm(21.3,T6,t))
def quadro(t): return cozinha(t) if t<T0 else manda(t) if t<T2 else torra(t) if t<T3 else exercito(t) if t<T4 else multa(t) if t<T5 else acabou(t) if t<T6 else cozinha(t,True)
if __name__=='__main__': roda(quadro,TM,'abre cheiro farejador café rei prússia torrar proibido vender tudo sozinho exército ex-soldados cheirar rua multa parte morreu lei caiu emprego sumiu pronto',dict(A=faixa(['Quando você passa um café','e batem na sua porta'],70),B=faixa(['O farejador de café'],82)),T0,lambda t:1560 if t<T0 else 1640 if t<T2 else 1660 if t<9.12 else 1700 if t<T3 else 1560 if t<13.7 else 1700 if t<T4 else 1600 if t<16.7 else 1700 if t<T5 else 1640 if t<21.3 else 1750 if t<T6 else 1560,round(FIM*30))
