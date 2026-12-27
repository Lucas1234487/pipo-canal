# vaga 2: o cutucador de igreja
from cap1b import *
C2={k:ini(k) for k in(f'c{i}' for i in range(1,13))}; C2['fim']=ini('d1')
A2=qd(pal('c1','também')-.30); F2=qd(fim('b14')+.36)
def vaga(n,t,t0,LIN,extra=None,**p): return fecha(folha_vaga(n,t,t0,LIN,dict(dict(x=1640,y=1000,esc=.74,t=t,boca='reta',olhar='esq',pula=0),**p) if p is not None else None,extra))
def anuncio2(t):
    e,p=pal('c1','esses'),pal('c1','pediram')
    def ex(im,t):
        if t<e-.25: return im
        k=mola(t,e-.25,12,8); d=t-(e+.15); ac=d>=0; im=cena(im,((lambda c:IG.dorm(c,t,1. if ac else 0.,min(1.2,mola(d,.05,14,7)) if ac else 0.,max(0,1-d*1.3) if ac else 0.,(.6,-.5))),1590,800+500*(1-min(1,k)),.98))
        px=1900-90*sm(e-.1,e+.15,t)+60*sm(e+.25,e+.5,t); im=solto(im,lambda c:(IG.vara(c,(px-60,520),(px+400,380),24),IG.bola(c,px-90,530,40),IG.estrela(c,px-110,530,100*(.6+.4*mola(d,0,26,12)),d) if 0<=d<.25 else None))
        return pop(im,bl(['Eu não pedi!'],54,rabo=0),1560,300,t,p-.35,1.,-4)
    return vaga(2,t,A2+.05,[('HORÁRIO','só durante o sermão',pal('c1','acordar')-.1),('SALÁRIO','20 xelins por ano',pal('c1','acordar')+.25),('RISCO','a hora da saída',pal('c1','outros')+.05)],ex,x=1640 if t<e-.25 else 2300)
def _pulpito():
    s,c=S(); forma(c,[(90,560),(560,560),(520,1100),(130,1100)],(150,92,62),12,.02,lambda c:[ret(c,150+k*130,620,100,400,8,(120,70,52),8) for k in range(3)]); ret(c,66,530,520,46,12,(182,114,76),11); return A(s)
PUL=_pulpito(); BLAH=[letra(x,mont(900,z),(255,255,255),9) for x,z in(('blá',70),('blá',54),('blá blá',62),('blá',48))]
POVO=[dict(pele=(236,186,156),cab='peruca',cabq=(236,232,240),roupa=(96,70,120),gola='babado'),dict(pele=(150,98,70),cab='coque',cabq=(46,34,40),roupa=(150,80,90)),dict(pele=(214,154,118),cab='curto',cabq=(120,80,50),roupa=(80,110,96),barba='curta'),dict(pele=(240,194,166),cab='longo',cabq=(200,140,70),roupa=(80,110,160)),dict(pele=(196,136,100),cab='careca',cabq=(170,164,174),roupa=(120,96,70),barba='bigode',barbaq=(170,164,174))]
def peixe(c,q=(90,170,214)): forma(c,[(0,-60),(30,-20),(26,30),(0,56),(-26,30),(-30,-20)],q,8,.17); forma(c,[(0,48),(34,92),(-34,92)],q,8,.08); elip(c,10,-26,7,7,INK,0)
def povo_(im,t,dorme,vara_=0.,x0=760,dx=250,y=690,e=.74):
    L=[]
    for k in range(5):
        d=dorme and k%2==0 or k==3 and dorme; cab=.16*abs(math.sin(t*1.7+k)) if d else 0; L.append(((lambda c,k=k,d=d,cab=cab:pessoa(c,t+k,POVO[k],(-.8,-.1),'ronca' if d else 'reta',0,so_cima=True,pisca=1. if d else 0.,gira=cab if k%2 else -cab)),x0+dx*k,y+(14*abs(math.sin(t*1.7+k)) if d else 0),e))
    im=cena(im,*L,mapa=MN,rim=(255,236,200)); im=poe(im,BC)
    if vara_>0:
        s,c=S()
        for k in(0,2,3):
            x=x0+dx*k; b=6*math.sin(t*3+k); a=(x+60,y+130); p=(x+60+150*vara_,y-60-230*vara_+b); tubo(c,[a,((a[0]+p[0])/2-8,(a[1]+p[1])/2),p],13,(196,150,90),7); l=300*vara_; risco(c,[p,(p[0]+6*math.sin(t*2+k),p[1]+l)],5,(240,240,250)); mao_punho(c,a[0]+8,a[1]-16,24,POVO[k]['pele'],8); c.save(); c.translate(p[0]+6*math.sin(t*2+k),p[1]+l+56); c.rotate(.2*math.sin(t*9+k)); peixe(c,((90,170,214),(240,150,80),(150,200,110))[k%3]); c.restore()
        im=poe(im,A(s))
    return im
def sermao(t):
    T0=C2['c2']; b,p=pal('c2','banco'),pal('c2','pescando'); im=move(NV,(0,0),1.02); im=cena(im,((lambda c:IG.dorm if 0 else padre16(c,t)),320,420,1.55),mapa=MD,rim=(255,240,214)); im=poe(im,PUL)
    l=lin(T0+.4,p,t); s,c=S(); P=[(320,540),(330,700),(300,900),(420,1010),(700,1040),(1100,1030),(1500,1050),(1960,1040)]; n=max(2,int(2+l*(len(P)-2)+.5)); tubo(c,P[:n],70,(255,250,232),9,.17); l_=A(s)
    im=povo_(im,t,t>pal('c2','sermão')+.2,sm(p-.12,p+.18,t) if t>p-.12 else 0.)
    im=poe(im,l_)
    for k in range(7):
        a=T0+.3+k*.42; u=(t-a)/2.6
        if 0<u<1: im=cola(im,BLAH[k%4],470+900*u,330-60*math.sin(u*5+k)-20*(k%3),(.5+.7*u)*(1-sm(.8,1.,u)),6*math.sin(t*3+k))
    im=pop(im,tg('INGLATERRA, ANOS 1700',(150,52,62),46),1500,96,t,T0+.3,1.,2)
    if b-.1<t<b+.8: im=pop(im,tt('AI!',90,(255,214,74),12,True),1010,300,t,b+.1,1.,-8); 
    return fecha(pp(im,t,640,880,.34,'reta','esq'))
def padre16(c,t):
    forma(c,[(-62,-4),(62,-4),(104,60),(120,300),(-120,300),(-104,60)],(250,248,252),9,.12); risco(c,[(-24,10),(-24,140)],16,PRE_); risco(c,[(24,10),(24,140)],16,PRE_); IG.cachos(c,[(-78,-96,30),(-82,-46,28),(78,-96,30),(82,-46,28)]); forma(c,[(-64,-120),(0,-142),(64,-120),(72,-44),(32,16),(-32,16),(-72,-44)],(240,192,160),9,.17); [olho(c,s*28,-76,17,20,.6,.3,7) for s in(-1,1)]; [risco(c,[(s*48,-108),(s*14,-102)],9,(170,160,180)) for s in(-1,1)]; elip(c,0,-18,16,7+12*abs(math.sin(t*9)),(120,20,48),7)
    [ (tubo(c,[(s*96,70),(s*150,130),(s*110,150-26*abs(math.sin(t*4+s)))],34,(250,248,252),8),mao_punho(c,s*104,140-26*abs(math.sin(t*4+s)),17,(240,192,160),7)) for s in(-1,1)]
PRE_=(38,32,54)
def _portal():
    s,c=S(); c.set_source(grad(0,0,0,H,(0,(84,86,128)),(1,(52,50,84)))); c.paint(); r=np.random.default_rng(4); [ret(c,x+4,y+4,190,88,8,(255,255,255,.05) if r.random()<.5 else (16,16,44,.12),0) for k,y in enumerate(range(-20,1000,96)) for x in range(-100 if k%2 else 0,W+100,198) if r.random()<.6]
    P=[(620,1000),(620,380),(700,190),(960,70),(1220,190),(1300,380),(1300,1000)]; forma(c,P,(120,124,166),14,.12); P2=[(676,1000),(676,400),(740,240),(960,140),(1180,240),(1244,400),(1244,1000)]; forma(c,P2,(255,240,190),11,.12); c.rectangle(0,960,W,130); cor(c,(96,70,84)); c.fill(); risco(c,[(-10,960),(W+10,960)],11); return A(s)[...,:3].copy()
PORT=_portal()
def contrata(t):
    T0=C2['c3']; k=pal('c3','cutucador'); u=sm(T0+.05,T0+.45,t); im=PORT.copy(); s,c=S(); [ (lambda w,x:(ret(c,x,150,w,810,4,(130,78,56),11),risco(c,[(x+w*.5,170),(x+w*.5,950)],6,(100,58,46))))(mix(284,40,u),676 if s_<0 else 1244-mix(284,40,u)) for s_ in(-1,1)]; 
    if u>0: c.new_path(); [c.line_to(*p) for p in((690,960),(1230,960),(1700,1090),(220,1090))]; c.close_path(); cor(c,(255,240,190,.5*u)); c.fill()
    im=poe(im,A(s)); esc=1-sm(k-.2,k,t); y=mix(700,520,sm(T0+.2,k-.1,t)); e=mix(.55,.92,sm(T0+.2,k-.1,t)); l=S(); c=l[1]; c.translate(960,y); c.scale(e,e); IG.vara(c,(188,520),(168,-520),30); IG.bola(c,167,-540,46); IG.cutu(c,t,0.,((-150,190),(178,160)),'sorriso',(-.1,.1)); l=A(l[0]); l[...,:3]=cv2.multiply(l[...,:3],1-.88*esc); im=poe(im,l) if u>.1 else im
    im=pop(im,tt('O CUTUCADOR',130,(255,214,74),16,True),960,880,t,k-.05,1.,-2); return fecha(move(im,tremor(t,[(k+.02,18)])))
def _tapete():
    s,c=S(W*2,H); s2=None; c.set_source(grad(0,0,W*2,0,(0,(120,30,60)),(.5,(168,44,74)),(1,(110,26,58)))); c.paint(); r=np.random.default_rng(2); [ (risco(c,[(x,0),(x+60*math.sin(x),H)],r.uniform(20,60),(0,0,20,.05),.17)) for x in range(-40,W*2,160)]; return A(s)[...,:3].copy()
TAP=_tapete()
def corredor(t):   # ele passa entre os bancos
    T0=C2['c4']; im=move(NV,(0,0),1.04+.02*(t-T0)); im=cena(im,*[((lambda c,k=k:pessoa(c,t+k,POVO[k%5],(.0,.2),'ronca',0,so_cima=True,pisca=1.,gira=.14*math.sin(t*1.7+k))),x,650,.60) for k,x in enumerate((160,480,1440,1760))],mapa=MN); s,c=S(); [ret(c,x,740,660,60,10,(182,114,76),11) or ret(c,x,790,660,120,8,(130,78,54),11) for x in(-20,1280)]; im=poe(im,A(s))
    x=mix(1500,900,sm(T0-.2,T0+2.2,t)) if 0 else 960; e=mix(.60,.98,sm(T0,T0+2.4,t)); y=mix(560,520,sm(T0,T0+2.4,t)); dx=26*math.sin(t*5); L=[((lambda c:(IG.vara(c,(-330,300),(420,120),24),IG.bola(c,-356,306,40),IG.rabo(c,414,120,.62,t,-.24),IG.cutu(c,t,0.,((-150,257),(150,184)),'sorriso',(-.6 if math.sin(t*1.6)>0 else .6,.3)))),x+dx,y-14*abs(math.sin(t*5)),e)]
    im=cena(im,*L,mapa=MD,rim=(255,240,214)); im=cena(im,*[((lambda c,k=k:pessoa(c,t+k,POVO[(k+2)%5],(0,.2),'ronca',0,so_cima=True,pisca=1.,gira=.14*math.sin(t*1.7+k))),x_,800,.86) for k,x_ in enumerate((90,440,1480,1830))],mapa=MD,rim=(255,240,214)); s,c=S(); [ret(c,x_,930,760,60,10,(182,114,76),11) or ret(c,x_,980,760,120,8,(120,70,52),11) for x_ in(-60,1220)]; return fecha(poe(im,A(s)))
def pontas(t):
    a,b=pal('c4','bolinha'),pal('c4','rabo'); X=int(mix(0,1500,sm(b-.75,b-.15,t))); im=TAP[:,X:X+W].copy(); im=solto(im,lambda c:(IG.vara(c,(430-X,540),(2950-X,520),64)))
    z=1+.05*math.sin(t*2); im=solto(im,lambda c:(IG.bola(c,360-X,540,150*min(1.06,mola(t,a-.35,11,8))+20),[risco(c,[(360-X+math.cos(k)*210,540+math.sin(k)*210),(360-X+math.cos(k)*(250+12*math.sin(t*9)),540+math.sin(k)*(250+12*math.sin(t*9)))],12,(255,244,200)) for k in np.linspace(1.6,4.7,7)] if t>a else None)) if X<900 else im
    if X>500: im=solto(im,lambda c:(c.translate(2850-X,520),c.scale(1.75,1.75),IG.rabo(c,0,0,1.15,t*1.4,0)))
    im=pop(im,tg('METAL',(70,80,130),60),760,250,t,a-.05,1.,-3) if X<300 else im; im=pop(im,tg('RABO DE RAPOSA',(190,90,40),60),900,220,t,b+.2,1.,3) if X>1200 else im; return fecha(im)
def _met(n): s,c=S(); return None
F_HC=luzes(960,540,(200,214,250),(84,120,190)); F_H,F_M=luzes(480,540,(200,214,250),(84,120,190)),luzes(1440,540,(250,206,220),(200,90,130))
def dois(t):
    h,b,m,r,k=pal('c5','homem'),pal('c5','bolinha'),pal('c5','mulher'),pal('c5','rabo'),pal('c5','cara'); e2=sm(m-.35,m-.1,t); im=F_HC.copy() if e2<=0 else F_H.copy(); hx=mix(960,520,e2)-520; 
    ac=t>=b-.02; d=t-b+.02; px=mix(-200,250,sm(b-.8,b-.4,t)); px=mix(px,330,sm(b-.12,b-.02,t)) if t>b-.12 else px; px-=120*sm(b+.12,b+.6,t); im=cena(im,((lambda c:IG.dorm(c,t,1. if ac else 0.,min(1.2,mola(d,.05,14,7)) if ac else 0.,max(0,1-d*1.3) if ac else 0.,(-.8,-.2))),520+hx,660,1.10),mapa=MD,rim=(255,240,214)); im=solto(im,lambda c:(IG.vara(c,(px+hx-20,560),(px+hx-1200,830),28),IG.bola(c,px+hx,552,48),IG.estrela(c,px+hx+30,545,150*(.6+.4*mola(d,0,26,12)),d) if 0<=d<.3 else None))
    if e2<1: pass
    s_=S(); im2=F_M.copy(); at=k+.10; est='dorme' if t<r-.1 else 'coca' if t<at-.08 else 'espirra'; im2=cena(im2,((lambda c:IG.moca(c,t,est,1. if est=='coca' else 0.)),1420,660,1.10),mapa=MD,rim=(255,240,214)); rx=mix(2100,1660,sm(r-.5,r-.05,t)); im2=solto(im2,lambda c:(IG.vara(c,(rx+20,520),(rx+900,300),28),IG.rabo(c,rx+30,520,1.0,t,math.pi+.35+.20*math.sin(t*15)*(t<at)-1.0*mola(t,at,9,5)*(t>=at))))
    if t>=at: im2=cola(im2,ATC_,1500,250,mola(t,at,18,8),-7+2*math.sin(t*40)*math.exp(-(t-at)*5)); im2=move(im2,tremor(t,[(at,22)]))
    x0=int(mix(1920,960,e2)); 
    if x0<1920: im[:,x0:]=im2[:,x0:] if e2>=1 else np.roll(im2,x0-960,1)[:,x0:]; im=solto(im,lambda c:risco(c,[(x0,-10),(x0,H+10)],20))
    if ac and d<1.2: im[:,:min(x0,W)]=move(im,tremor(t,[(b,22)]))[:,:min(x0,W)] if x0>=1920 else im[:,:min(x0,W)]
    return fecha(im)
ATC_=letra('ATCHIM!',fonte(SLAB,150),(214,232,250),15)
def _cemit():
    s,c=S(); c.set_source(grad(0,0,0,760,(0,(26,26,66)),(1,(92,82,140)))); c.paint(); estrelas(c,60,420,3); lua(c,1560,190,92); forma(c,[(-60,700),(400,610),(960,660),(1500,600),(1990,680),(1990,1200),(-60,1200)],(52,84,84),11,.15); [ (tubo(c,[(x,640),(x+8,360),(x-20,240)],34,(58,42,56),9),tubo(c,[(x+4,420),(x+90,320),(x+110,250)],20,(58,42,56),8),tubo(c,[(x+4,470),(x-80,380),(x-100,320)],20,(58,42,56),8)) for x in(230,)]; [ (c.save(),c.translate(x,y),c.scale(e,e),lapide(c,q=(120,120,150)),c.restore()) for x,y,e in((560,560,.42),(1380,540,.40),(1700,600,.5))]; return A(s)[...,:3].copy()
CEM=_cemit()
def morto(t):
    T0=C2['c6']; a,m=pal('c6','às'),pal('c6','morto'); im=CEM.copy(); u=sm(m-.35,m+.1,t); fy=mix(980,430,min(1.05,mola(t,m-.35,9,7)) if t>m-.35 else 0); im=cena(im,((lambda c:fantasma(c,t)),1130,fy,1.05)) if t>m-.35 else im
    im=cena(im,((lambda c:lapide(c)),900,640,1.12),mapa=MD,rim=(220,226,255)); im=pop(im,tt('?',260,(255,214,74),16,True),900,330,t,pal('c6','pagava')-.1,1-0*sm(m-.4,m-.3,t),6*math.sin(t*4)) if t<m-.35 else im
    if t>m-.2: im=cena(im,((lambda c:saco_(c)),1330,560+14*math.sin(t*3),1.05*min(1.05,mola(t,m-.2,13,8)),.08*math.sin(t*4))); im=solto(im,lambda c:tubo(c,[(1240,520+14*math.sin(t*4)),(1290,520),(1322,500+14*math.sin(t*3))],40,(240,246,255),10))
    return fecha(nevoa(pp(im,t,520,1000,.46,'reta' if t<m else 'o','dir',30*abs(math.sin((t-m)*9))*math.exp(-(t-m)*3) if t>m else 0),t,.14))
def _testam():
    s,c=papel(760,900,PAPEL,9); a=A(s); centro(a,letra('TESTAMENTO',fonte(SLAB,70),INK),380,120); return a
TST=_testam()
def pena(c): forma(c,[(0,0),(26,-60),(70,-150),(140,-250),(120,-130),(60,-40)],(250,250,255),8,.15); risco(c,[(-8,14),(60,-100),(128,-232)],6,(170,170,196))
def testamento(t):
    T0=C2['c7']; m,v,p,g,q,d=pal('c7','moedas'),pal('c7','vinte'),pal('c7','pobre'),pal('c7','igreja'),pal('c7','rudge'),pal('c7','dormir')
    if t<p-.16:
        im=QT.copy(); im=cv2.add(im,HR2); im=cena(im,((lambda c:cama(c,t,RUDGE,1.,0.,(.9,.2),False)),190,700,1.05),mapa=MD,rim=(255,220,170)); im=pop(im,tg('JOHN RUDGE',(52,92,150),56),500,250,t,q-.15,1.,-3)
        im=cola(im,TST,1420,500,.98,3); s,c=S(); u=lin(T0+.5,v,t); [risco(c,[(1130,330+k*58),(1130+ (540,480,520,300)[k]*min(1,max(0,u*4-k)),330+k*58+ (540,480,520,300)[k]*min(1,max(0,u*4-k))*.05)],12,(120,100,96)) for k in range(4)]; kk=min(3,int(u*4)); hx,hy=1130+(540,480,520,300)[kk]*min(1,max(0,u*4-kk)),330+kk*58; im=poe(im,A(s))
        if t>v-.1: im=pop(im,tt('20 XELINS POR ANO',54,(196,40,56),0),1425,640,t,v-.1,1.,3); im=pop(im,tt('1725',84,INK,0,True,INK),1300,760,t,m,1.,3); im=solto(im,lambda c:selo(c,1610,800,62*mola(t,m+.1,14,8)))
        im=cena(im,((lambda c:pena(c)),hx,hy+6*math.sin(t*26),1.2)); return fecha(im)
    im=move(NV,(0,0),1.03); im=cena(im,((lambda c:pessoa(c,t,POBRE,(.7,-.2) if t<g else (-.6 if math.sin(t*3)>0 else .6,.1),'ri' if t<g else 'sorriso',0,[(-126,80),(-200,60),(-216,-10)] if t<g else [(-126,80),(-190,190),(-40,200)],[(126,80),(230,90),(280,0)] if t<g else [(126,80),(214,150),(150,40)],marcha=t if t>g-.1 else 0.)),mix(820,1000,sm(g-.1,d,t)),470,.86),mapa=MD,rim=(255,240,214))
    x=mix(820,1000,sm(g-.1,d,t)); dy=mix(-900,0,sm(p-.1,p+.25,t)); im=solto(im,lambda c:(IG.vara(c,(x-120,840+dy) if t<g else (x-200,760),(x+280,120+dy) if t<g else (x+360,190),26),IG.bola(c,*((x+290,104+dy) if t<g else (x+376,176)),40),mao_punho(c,*((x+241,470+dy*0) if t<g else (x+130,506)),28,POBRE['pele'],9)))
    im=cena(im,*[((lambda c,k=k:pessoa(c,t+k,POVO[k],(.7 if x_<x else -.7,-.2),'reta' if t>d-.4 else 'ronca',0,so_cima=True,pisca=0. if t>d-.4 else 1.)),x_,740,.62) for k,x_ in enumerate((170,430,1500,1760))],mapa=MN); im=poe(im,BC); return fecha(pp(im,t,640,806,.34,'reta','dir'))
HR2=halo(520,560,640,(255,200,120),.36); POBRE=dict(pele=(214,154,118),cab='curto',cabq=(120,80,50),roupa=(150,130,104),colete=(110,92,76),calca=(96,84,76),barba='curta',chapeu='palha')
def cachorros(t):
    T0=C2['c8']; k=pal('c8','cachorros'); im=move(NV,(0,0),1.03); L=[]
    for j,(q,d) in enumerate((((214,150,84),0.),((120,92,84),.32),((240,232,220),.60))): x=mix(-260,2300,lin(k-1.15+d,k+.75+d,t)); L.append(((lambda c,q=q,j=j:cao(c,t+j,q,1.,1.,j==0)),x,760-60*abs(math.sin(t*9+j)),1.15))
    xc=mix(-900,1500,lin(k-1.0,k+1.5,t)); im=cena(im,((lambda c:(IG.vara(c,(-90,300),(420,60),24),IG.bola(c,440,50,40),IG.cutu(c,t,0.,((-60,286),(180,172)),'x',(.9,.1)))),xc-120,430-26*abs(math.sin(t*11)),.86),mapa=MD,rim=(255,240,214)); im=cena(im,*L); s,c=S(); ret(c,-40,900,2000,200,10,(130,78,54),12); ret(c,-40,884,2000,46,14,(182,114,76),11); im=poe(im,A(s))
    for j in range(3): im=pop(im,tt(('AU!','AU AU!','AU!')[j],84,(255,255,255),12,True),(720,1080,1500)[j],(200,300,360)[j],t,k-.55+.28*j,1-sm(k+.5+.2*j,k+.7+.2*j,t),(-8,5,-4)[j])
    return fecha(pp(im,t,1760,890,.36,'o','esq',40*abs(math.sin(t*9))))
def leito(t):
    T0=C2['c9']; m,pr,k=pal('c9','morrendo'),pal('c9','preocupação'),pal('c9','cochilar'); im=QT.copy(); im=cv2.add(im,HR2); im=cena(im,*[((lambda c,j=j,P=P:pessoa(c,t+j,P,(-.6,.5),'medo',-1.,[(-126,80),(-190,60),(-60,-90)],[(126,80),(190,190),(80,240)],suor=1.)),x,y,.70) for j,(P,x,y) in enumerate(((FILHA,1290,470),(POVO[2],1530,450),(MARY,1760,480)))],mapa=MN,rim=(255,220,170))
    im=cena(im,((lambda c:cama(c,t,RUDGE,1.,.0,(.2,-.8) if t>pr-.2 else (.6,.2),False)),240,720,1.15),mapa=MD,rim=(255,220,170))
    if t>pr-.15:   # balao de pensamento com alguem dormindo no banco
        e=mola(t,pr-.15,10,7); s,c=S(); c.translate(900,250); c.scale(e,e); [elip(c,x,y,r,r*.9,INK,20) for x,y,r in BP]; [elip(c,x,y,r,r*.9,BR,0) for x,y,r in BP]; elip(c,-330,250,34,28,BR,10); elip(c,-400,330,20,17,BR,9); c.save(); c.new_path(); c.save(); c.scale(300,205); c.arc(0,.10,.92,0,7); c.restore(); c.clip(); c.save(); c.translate(0,100); c.scale(.60,.60); IG.dorm(c,t); c.restore(); ret(c,-320,104,640,140,8,(182,114,76),9); c.restore(); im=poe(im,A(s))
    im=pop(im,tt('E SE ELE COCHILAR?!',64,(255,214,74),11),900,70,t,k-.15,1.,-2); return fecha(im)
BP=[(-170,40,120),(-70,-60,130),(70,-70,130),(180,20,120),(110,110,110),(-60,120,116),(0,20,170)]
def _cracha(L1,L2,q):
    s,c=S(900,470); ret(c,20,60,860,390,30,(250,246,236),12); ret(c,20,60,860,110,30,q,12); ret(c,400,10,100,70,16,(120,126,150),10); ret(c,60,210,210,210,14,(200,214,236),9); c.save(); c.rectangle(65,215,200,200); c.clip(); c.translate(165,402); c.scale(.46,.46); IG.cutu(c,0.,0.,((-150,250),(150,250)),'sorriso',(.2,0)); c.restore(); a=A(s); centro(a,letra('CARGO',fonte(SLAB,58),(255,250,236)),450,112); [esq(a,letra(x,mont(900,z),INK),300,y) for x,z,y in L1]; return a
CRA1=_cracha([('SLUGGARD',74,270),('WAKER',74,360)],'',(52,92,150)); CRA2=_cracha([('ACORDADOR DE',62,270),('PREGUIÇOSO',74,356)],'',(150,52,62))
def cracha(t):
    T0=C2['c10']; tr_,a,p=pal('c10','traduzindo'),pal('c10','acordador'),pal('c10','preguiçoso'); im=fundo((90,150,120),.55,1300,480); f=sm(a-.40,a-.05,t); e=abs(math.cos(math.pi*f)); l=CRA1 if f<.5 else CRA2; g=-4+3*math.sin(t*2); w=max(2,int(l.shape[1]*e)); l=cv2.resize(l,(w,l.shape[0]),interpolation=cv2.INTER_AREA); im=cola(im,l,600,420,1.12*mola(t,T0+.02,10,8),g); im=cena(im,((lambda c:(c.save(),c.scale(.56,.56),IG.cutu(c,t,0.,((-150,250),(150,250)),'sorriso',(.7,0)),c.restore())),340,860,.0001)) if 0 else im
    s,c=S(); IG.vara(c,(1040,170),(1960,150),30); im=poe(im,A(s)); ac=t>p-.02; im=cena(im,((lambda c:preguica(c,t*(1 if not ac else 4),1. if ac else 0.)),1470,162,1.30))
    px=mix(2200,1720,sm(p-.5,p-.05,t)); im=solto(im,lambda c:(IG.vara(c,(px+30,470),(px+600,620),24),IG.bola(c,px,462,40),IG.estrela(c,px-40,462,100*(.6+.4*mola(t-p+.02,0,26,12)),t) if 0<=t-p+.02<.25 else None)) if t>p-.5 else im
    return fecha(pp(im,t,1000,1000,.42,'reta' if not ac else 'sorriso','dir'))
BOM,RUIM=tg('LADO BOM',(40,150,90),62),tg('LADO RUIM',(214,60,66),62)
def lados(t):
    T0=C2['c11']; r,n,s_=pal('c11','lado',1),pal('c11','mundo'),pal('c11','sabe')
    if t<r-.18:
        im=povo_(move(NV,(0,0),1.02),t,True,0.,x0=200,dx=380,y=700,e=.74); im=cena(im,((lambda c:(IG.vara(c,(150,460),(236,-330),24),IG.bola(c,239,-356,40),IG.cutu(c,t,0.,((-150,200),(188,110)),'sorriso',(0,0)))),960,470,.98),mapa=MD,rim=(255,240,214)); im=poe(im,BC); im=pop(im,BOM,330,110,t,T0+.1,1.,-3); im=pop(im,tt('ACORDADO',80,(255,214,74),12),1450,200,t,pal('c11','única')-.1,1.,3); return fecha(im)
    im=PORT.copy(); im=cena(im,((lambda c:(IG.vara(c,(150,460),(236,-330),24),IG.bola(c,239,-356,40),IG.cutu(c,t,0.,((-150,200),(188,110)),'x',(.6*math.sin(t*5),.3)))),960+4*math.sin(t*40)*(t>s_),430,.80),mapa=MN); L=[]
    for k,x in enumerate((110,420,720,1200,1500,1810)):
        L.append(((lambda c,k=k,x=x:(pessoa(c,t+k,POVO[k%5],(.8 if x<960 else -.8,-.35),'brava',1.,[(-126,80),(-190,190),(-90,250)],[(126,80),(190,190),(90,250)]),(c.translate(0,64 if POVO[k%5]['cab']=='careca' else 14),forma(c,[(-40,-372),(-22,-426),(0,-446),(22,-426),(40,-372)],(244,110,104),9,.2))[-1])),x,690+500*(1-min(1.03,mola(t,r-.05+.07*k,10,8))),.80))
    im=cena(im,*L,mapa=MD,rim=(255,226,190)); im=pop(im,RUIM,330,110,t,r-.05,1.,-3); im=pop(im,tt('FOI ELE.',110,(255,255,255),14,True),1440,170,t,pal('c11','foi')-.15,1.,4); return fecha(im)
qC=dict(pon=qd(pal('c4','numa')-.16))
def vaga2(t):
    c=C2
    if t<c['c2']: return anuncio2(t)
    if t<c['c3']: return corta(sermao(t),t,c['c2'])
    if t<c['c4']: return corta(contrata(t),t,c['c3'])
    if t<qC['pon']: return corta(corredor(t),t,c['c4'])
    if t<c['c5']: return corta(pontas(t),t,qC['pon'])
    if t<c['c6']: return corta(dois(t),t,c['c5'])
    if t<c['c7']: return corta(morto(t),t,c['c6'])
    if t<c['c8']: return corta(testamento(t),t,c['c7'])
    if t<c['c9']: return corta(cachorros(t),t,c['c8'])
    if t<c['c10']: return corta(leito(t),t,c['c9'])
    if t<c['c11']: return corta(cracha(t),t,c['c10'])
    if t<c['c12']: return corta(lados(t),t,c['c11'])
    return corta(aceita(2,t,c['c12']+.06),t,c['c12'])
def quadro2(t): return passagem(t,F2,A2,2,vaga1b,vaga2,'Inglaterra, séculos 17 e 18',pal('c1','dois')) if t<A2+.34 else vaga2(t)
if __name__=='__main__': linha(lambda t:legenda(quadro2(t),t))
