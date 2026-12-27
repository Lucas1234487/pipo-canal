# vaga 1: o despertador humano
from cap0 import *
C1={k:ini(k) for k in('b1','b2','b3','b4','b5','b6','b7','b8','b9','b10','b11','b12','b13','b14')}; C1['fim']=ini('c1')
AZN=((18,22,52),(58,64,112))   # ceu da noite
def lua(c,x,y,r): c.set_source(rgrad(x,y,r*3.2,(0,(250,244,210,.42)),(1,(250,244,210,0)))); c.new_path(); c.arc(x,y,r*3.2,0,7); c.fill(); elip(c,x,y,r,r,(252,244,214),9); [elip(c,x+a*r,y+b*r,r*k,r*k*.9,(230,216,180),0) for a,b,k in((-.3,-.2,.2),(.3,.25,.15),(.05,.5,.1),(.35,-.35,.1))]
def estrelas(c,n=70,h=520,sd=2): r=np.random.default_rng(sd); [elip(c,r.uniform(0,W),r.uniform(0,h),u,u,(255,250,230,.8),0) for u in r.uniform(1.4,3.6,n)]
def tijolos(c,x,y,w,h,q,sd=1,bw=86,bh=38):
    ret(c,x,y,w,h,0,q,0); c.save(); c.rectangle(x,y,w,h); c.clip(); r=np.random.default_rng(sd)
    for j in range(int(h/bh)+1):
        for i in range(-1,int(w/bw)+1):
            if r.random()<.42: ret(c,x+i*bw+(j%2)*bw/2+3,y+j*bh+3,bw-6,bh-6,5,mc(q,INK if r.random()<.6 else (255,220,190),.13),0)
    c.restore()
def janela(c,x,y,w,h,luz=0.,q=(236,226,206)):   # janela de guilhotina
    ret(c,x-14,y-14,w+28,h+28,6,q,10); ret(c,x,y,w,h,2,mc((44,54,96),(255,220,130),luz),7); risco(c,[(x,y+h/2),(x+w,y+h/2)],10,q); risco(c,[(x+w/2,y+4),(x+w/2,y+h-4)],8,q); ret(c,x-30,y+h+12,w+60,24,5,q,9); (risco(c,[(x+w*.14,y+h*.40),(x+w*.38,y+h*.12)],8,(255,255,255,.35)) if luz<.5 else None)
def porta_(c,x,y0,w,h,q): ret(c,x-14,y0-h-14,w+28,h+16,6,(236,226,206),10); ret(c,x,y0-h,w,h,4,q,9); [ret(c,x+w*.16,y0-h+h*k,w*.68,h*.34,5,mc(q,INK,.2),7) for k in(.08,.52)]; elip(c,x+w*.86,y0-h*.46,8,8,OURO,5)
def lampiao(c,x,y0,h,ac=1.): tubo(c,[(x,y0),(x,y0-h)],18,(50,52,74),8); ret(c,x-34,y0-20,68,26,6,(50,52,74),8); forma(c,[(x-34,y0-h-90),(x+34,y0-h-90),(x+22,y0-h),(x-22,y0-h)],(255,226,130) if ac else (150,160,180),9,.02); forma(c,[(x-46,y0-h-88),(x,y0-h-136),(x+46,y0-h-88)],(50,52,74),8,.02)
def halo(x,y,r,q=(255,200,110),a=.55): s,c=S(); c.set_source(rgrad(x,y,r,(0,q+(a,)),(1,q+(0,)))); c.paint(); return A(s)[...,:3].copy()
# ---- anuncio com o cargo escondido
def _mist():
    s,c=papel(1060,860,PAPEL,21); ret(c,48,46,964,118,10,CORES[1],10); risco(c,[(60,372),(1000,372)],8); risco(c,[(60,390),(1000,390)],3); ret(c,90,196,880,148,14,(60,50,60),0); a=A(s); centro(a,letra('PRECISA-SE',fonte(SLAB,84),(255,250,236)),530,105); centro(a,letra('? ? ?',fonte(SLAB,110),(250,240,214)),530,262); return a
AN[91]=_mist(); FUNDO[91]=FUNDO[1]; BO[91]=BO[1]; CORES[91]=CORES[1]
def relogio(c,t,cara='ok',mola_=0.,e=1.):   # despertador de corda, com rosto
    q=(214,70,70); c.save(); c.scale(e,e); tr_=0
    [tubo(c,[(s*90,150),(s*128,206)],30,(120,90,70),10) for s in(-1,1)]; [(tubo(c,[(s*60,-150),(s*84,-196)],16,(190,150,60),8),forma(c,[(s*84-70,-190),(s*84-40,-250),(s*84+40,-250),(s*84+70,-190)],OURO,10,.17)) for s in(-1,1)]; tubo(c,[(0,-180),(0,-236)],14,(190,150,60),8); elip(c,0,-246,22,18,(190,150,60),9)
    if mola_>0:   # mola saltando para fora
        P=[(150+190*mola_*u+0,-60-230*mola_*u+34*math.sin(u*34)) for u in np.linspace(0,1,34)]; risco(c,P,22,INK,.2); risco(c,P,10,(190,200,220),.2); elip(c,P[-1][0],P[-1][1],22,22,(214,170,70),8)
    elip(c,0,0,188,188,q,13); elip(c,0,0,150,150,(255,250,236),10); [risco(c,[(math.cos(a)*128,math.sin(a)*128),(math.cos(a)*142,math.sin(a)*142)],9) for a in np.arange(12)*math.pi/6]
    if cara=='pane': [(risco(c,[(s*48-22,-52),(s*48+22,-12)],12),risco(c,[(s*48-22,-12),(s*48+22,-52)],12)) for s in(-1,1)]; risco(c,[(-34,62),(-12,48),(10,64),(34,50)],10); risco(c,[(0,6),(-34,100)],12,(90,80,96)); risco(c,[(0,6),(18,96)],12,(90,80,96))
    else: [olho(c,s*48,-30,32,38,.2 if cara=='ok' else math.sin(t*9)*.6,0,12) for s in(-1,1)]; (risco(c,[(-36,44),(0,66),(36,44)],10) if cara=='ok' else forma(c,[(-34,50),(0,44),(34,50),(26,84),(-26,84)],(120,20,48),8)); risco(c,[(0,6),(0,-88)],11,(90,80,96)); risco(c,[(0,6),(-56,-28)],13,(90,80,96))
    elip(c,0,6,12,12,(90,80,96),6); c.restore()
XIS=(lambda s,c:(risco(c,[(40,40),(260,260)],70),risco(c,[(260,40),(40,260)],70),risco(c,[(40,40),(260,260)],46,(226,50,60)),risco(c,[(260,40),(40,260)],46,(226,50,60)),A(s))[-1])(*S(300,300))
def etiqueta(c,tx_,g=0.): pass
def _preco(tx,q): l=letra(tx,mont(900,46),(255,255,255)); h,w=l.shape[:2]; s,c=S(w+110,h+50); forma(c,[(12,(h+50)/2),(52,12),(w+98,12),(w+98,h+38),(52,h+38)],q,9,.02); elip(c,54,(h+50)/2,11,11,(255,255,255),7); a=A(s); a[25:25+h,74:74+w]=poe_l(a[25:25+h,74:74+w],l); return a
CARO,VENDE,CONS=_preco('CARO',(40,130,90)),tag('VENDER',(110,100,130),50),tag('CONSERTAR',(110,100,130),50)
def chave(c): c.save(); c.rotate(.7); ret(c,-15,-70,30,190,10,(170,180,204),9); elip(c,0,-90,46,46,(170,180,204),9); forma(c,[(-20,-150),(20,-150),(16,-92),(-16,-92)],(255,255,255),0,.02); c.restore()
def sinos(c,t,k): [(tubo(c,[(s*20,-6),(s*34,-40)],9,(190,150,60),6),forma(c,[(s*36-34,-38),(s*36-20,-72),(s*36+20,-72),(s*36+34,-38)],OURO,7,.17)) for s in(-1,1)]; risco(c,[(0,0),(26*math.sin(t*60)*k,-52)],8,(120,90,60)); elip(c,26*math.sin(t*60)*k,-54,9,9,(120,90,60),5)
TRIM=letra('TRIIIM!',fonte(SLAB,120),(255,214,74),13)
def anuncio1(t):
    a,m,d=pal('b1','cedo'),pal('b1','muito'),pal('b2','despertador'); tv,tc,ts,tf=pal('b2','vender'),pal('b2','consertar'),pal('b2','ser'),pal('b2','despertador',1)
    L=[('HORÁRIO','cedo' if t<m-.05 else 'a partir das 3 da manhã',a-.05)]+([('SALÁRIO','uns trocados por cliente',d+.18),('RISCO','dormir no ponto',d+.42)] if t>=d else [])
    im=folha_vaga(91 if t<d-.05 else 1,t,C1['b1']+.55,L) if t>C1['b1'] else FUNDO[1].copy(); im=im if t<d-.05 else clarao(im,t,d-.05,.12,.6)
    px,py=1590,1000
    if t<tv-.25: im=pp(im,t,px,py,.74,'reta' if t<m else 'o' if t<d else 'sorriso','esq',34*abs(math.sin((t-m)*9))*math.exp(-(t-m)*3) if t>m else 0)
    elif t<ts-.05:
        for j,(q,tx,x) in enumerate(((tv,VENDE,1590),(tc,CONS,1590))):
            if t<q-.25 or (j==0 and t>=tc-.25): continue
            e=mola(t,q-.25,14,8); im=cena(im,((lambda c:relogio(c,t,'ok',0,.92)),x,430,e)); im=cola(im,tx,x,730,e,-3)
            if j==0: im=cola(im,_preco_v,x+170,590,e*.9,14+4*math.sin(t*7))
            else: im=cena(im,((lambda c:chave(c)),x+176,560+14*math.sin(t*16),e*1.0))
            if t>q+.16: im=cola(im,XIS,x,440,1.25*mola(t,q+.16,18,9),0)
    else:
        k=1. if t>tf else 0.; sx=9*math.sin(t*70)*k; im=pp(im,t,px+sx,py,.86,'sorriso' if t<tf else 'o','camera'); im=cena(im,((lambda c:sinos(c,t,k)),px+sx+4,py-.86*640+60,2.0*mola(t,ts-.05,14,8)))
        if t>tf: im=cola(im,TRIM,1590,190,mola(t,tf,16,8)*(1+.03*math.sin(t*50)),-6+3*math.sin(t*46)); im=move(im,(5*math.sin(t*61),4*math.cos(t*57)),1.012)
    return fecha(im)
_preco_v=_preco('À VENDA',(52,92,150))
# ---- a fabrica
def _fabrica():
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(120,96,130)),(.6,(236,150,110)),(1,(250,200,140)))); c.paint(); [elip(c,x+dx,y+dy,r,r*.55,(90,76,104,.45),0) for x,y in((250,150),(900,90),(1500,170)) for dx,dy,r in((-90,8,80),(0,-12,110),(110,10,86))]
    for x,h in((250,640),(470,720)): forma(c,[(x-46,860),(x-34,860-h),(x+34,860-h),(x+46,860)],(150,76,70),11,.02); ret(c,x-46,860-h-10,92,34,6,(110,56,58),9)
    for k in range(5): x=560+k*280; forma(c,[(x,330),(x+190,200),(x+280,330),(x+280,370),(x,370)],(120,70,76),10,.02); forma(c,[(x+196,214),(x+262,318),(x+214,318)],(255,220,140),6,.02)
    tijolos(c,-20,360,W+40,510,(186,96,80),4); risco(c,[(-20,360),(W+20,360)],12); [janela(c,x,440,120,170,.9) for x in(60,240,420,1590,1760)]
    # portao em arco com o relogio
    P=[(790,870),(790,470),(850,330),(1030,250),(1210,330),(1270,470),(1270,870)]; forma(c,P,(206,120,98),13,.10); P2=[(850,870),(850,540),(910,440),(1030,400),(1150,440),(1210,540),(1210,870)]; forma(c,P2,(60,40,60),11,.10); elip(c,1030,316,62,62,(255,250,236),11); [risco(c,[(1030+math.cos(a)*46,316+math.sin(a)*46),(1030+math.cos(a)*54,316+math.sin(a)*54)],6) for a in np.arange(12)*math.pi/6]; risco(c,[(1030,316),(1030,280)],8); risco(c,[(1030,316),(1052,286)],6,(200,50,60)); risco(c,[(1030,316),(1026,354)],8)
    c.rectangle(0,866,W,230); c.set_source(grad(0,866,0,H,(0,(150,116,110)),(1,(96,74,86)))); c.fill(); risco(c,[(-10,866),(W+10,866)],11); return A(s)[...,:3].copy()
FB=_fabrica(); MULTA=carimbo('MULTA',(214,40,50),120)
def fumaca(c,x,y,t,k=0): [elip(c,x+u*150+14*math.sin(t*1.4+j),y-u*150,24+60*u,(24+60*u)*.8,(96,84,110,.55*(1-u)),0) for j in range(5) for u in[(t*.22+j/5+k*.13)%1]]
def fabrica(t):
    ta,tm=pal('b3','atrasado'),pal('b3','multa'); T0=C1['b3']; im=FB.copy(); s,c=S(); fumaca(c,250,210,t); fumaca(c,470,130,t,2)
    f=sm(ta-.35,ta-.05,t); [ret(c,mix(852 if s_<0 else 1030+178-0,(852 if s_<0 else 1030),f) if s_>0 else 852,440,mix(8,178,f),430,2,(70,76,104),9) for s_ in(-1,1)]; [risco(c,[((852+j*36) if s_<0 else 1208-j*36,452),((852+j*36) if s_<0 else 1208-j*36,866)],9,(120,128,160)) for s_ in(-1,1) for j in range(1,5) if j*36<mix(8,178,f)]; im=poe(im,A(s))
    x=mix(-180,560,sm(T0+.1,ta+.35,t)); corre=t<ta+.35; y=440-(34*abs(math.sin(t*13)) if corre else 0)
    im=cena(im,((lambda c:pessoa(c,t,VARA,(-.9,.1),'brava' if t<tm else 'fala',1.,[(-126,80),(-220,130),(-250,30)] if t>ta-.1 else None,[(126,80),(190,190),(120,300)])),1440,420,.82),mapa=ME,rim=(255,226,180))
    if t>ta-.1: im=cena(im,((lambda c:(risco(c,[(0,0),(0,44)],8,OURO),elip(c,0,84,44,44,OURO,9),elip(c,0,84,31,31,BR,6),risco(c,[(0,84),(0,62)],6),risco(c,[(0,84),(14,90)],6))),1440-250*.82,420+34*.82,1.05,.18*math.sin(t*6)))
    bc=[(-126,80),(-210,30),(-170,-90)] if t>tm-.05 else [(-126,80),(-206,190),(-120,250 if not corre else 200+60*math.sin(t*13))]; bd=[(126,80),(210,30),(170,-90)] if t>tm-.05 else [(126,80),(206,190),(120,250 if not corre else 200-60*math.sin(t*13))]
    im=cena(im,((lambda c:pessoa(c,t,OPER,(.8,-.1),'grita' if t>tm-.05 else 'medo',-1.,bc,bd,suor=1.,marcha=(t if corre else 0.))),x,y,.80),mapa=MD,rim=(255,226,180))
    if t>=tm:
        d=t-tm; s,c=S(); [elip(c,mix(600,1330,u),mix(700,560,u)-300*math.sin(math.pi*u),24,24,OURO,8) for j in range(4) for u in[min(1,max(0,(d-.06*j)/.62))] if 0<u<1]; im=poe(im,A(s)); im=cola(im,MULTA,930,560,1.15*(1+1.2*max(0,1-d/.10)),-12); im=move(im,tremor(t,[(tm+.08,24)]))
    im=pp(im,t,250,1000,.40,'reta' if t<tm else 'o','dir'); return fecha(im)
def _quarto(noite=True):
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(64,62,110)),(1,(88,80,126)))); c.paint(); [ret(c,x,0,54,860,0,(255,255,255,.035),0) for x in range(0,W,130)]; [flor(c,x+(j%2)*65,y,9,(130,120,170),(170,150,190)) for j,y in enumerate(range(40,820,110)) for x in range(20,W,130)]; c.rectangle(0,850,W,240); c.set_source(grad(0,850,0,H,(0,(110,76,80)),(1,(66,46,62)))); c.fill(); risco(c,[(-10,850),(W+10,850)],11); return A(s)[...,:3].copy()
from cenas import flor
QT=_quarto()
def cama(c,t,P,acorda=0.,susto=0.,olhar=(.8,-.3),bolha_=True):   # cabeca a esquerda, pes a direita. origem = travesseiro
    ret(c,-250,-170,54,420,16,(130,80,60),11); ret(c,640,-20,46,270,14,(130,80,60),10); ret(c,-210,110,870,70,8,(150,96,70),10); ret(c,-206,30,860,100,24,(244,240,232),10); forma(c,[(-200,-46),(-60,-66),(60,-40),(70,30),(-60,48),(-200,40)],(255,255,255),10,.16)
    c.save(); c.translate(96,-6-70*susto); c.rotate(mix(-1.18,-.30,acorda)); c.scale(.74,.74); rosto(c,t,P,olhar,'ronca' if acorda<.3 else 'o' if susto>.1 else 'medo',-1.*(acorda>.3),pisca=0. if acorda>.3 else 1.); c.restore()
    r=10*math.sin(t*1.6)*(1-acorda); forma(c,[(70,24),(150,-54-r),(330,-70-r),(520,-40),(650,20),(660,130),(400,150),(120,150),(70,110)],(196,72,84),11,.14,lambda c:[(ret(c,x,y,70,62,4,((236,170,84),(84,130,190),(240,214,160))[(i+j)%3],0)) for i,x in enumerate(range(90,660,96)) for j,y in enumerate(range(-60,150,84))])
    for k,s_ in enumerate((150,230)): elip(c,s_,-46-r-26*susto,26,24,P['pele'],8)
    if acorda<.3 and bolha_: u=(t*.55)%1; [ (c.save(),c.translate(150+u_*110,-200-u_*150),c.scale(.6+u_*.7,.6+u_*.7),risco(c,[(-24,-24),(24,-24),(-24,24),(24,24)],13,(210,220,255,1-u_),.0),c.restore()) for u_ in(u,(u+.5)%1)]
DORM=dict(pele=(222,164,124),cab='curto',cabq=(84,54,40),chapeu='touca',chapq=(90,130,180),roupa=(240,236,228))
def relogio_caro(t):
    tr_,tc,tf=pal('b3','relógio'),pal('b3','caro'),pal('b3','falhava'); im=QT.copy(); im=cv2.add(im,HL); im=cena(im,((lambda c:cama(c,t,DORM)),330,640,.92),mapa=MN)
    s,c=S(); ret(c,1080,760,620,50,10,(160,104,74),12); [ret(c,x,806,50,300,0,(120,76,62),10) for x in(1130,1600)]; im=poe(im,A(s)); q=t>=tf-.05; d=t-tf+.05; e=1.55*mola(t,tr_-.2,12,8)
    toca=pal('b3','tocava')-.05<t<pal('b3','certa')+.3; im=cena(im,((lambda c:relogio(c,t,'pane' if q else 'toca' if toca else 'ok',min(1.15,mola(d,0,15,6)) if q else 0.)),1390+(7*math.sin(t*70) if toca else 0),470,max(.02,e),(.05*math.sin(t*60) if toca else 0)+(.12*math.exp(-d*5)*math.sin(d*30) if q else 0)))
    if t>tc-.08: im=cola(im,CARO,1120,250,1.5*mola(t,tc-.08,13,7),-14+8*math.sin(t*5)*math.exp(-(t-tc)*2))
    if q: im=move(im,tremor(t,[(tf-.05,26)]))
    return fecha(im)
HL=halo(1390,430,760,(255,200,120),.42)
# ---- a rua de madrugada
def _madruga():
    s,c=S(); c.set_source(grad(0,0,0,500,(0,AZN[0]),(1,AZN[1]))); c.paint(); estrelas(c); lua(c,230,150,72)
    tijolos(c,620,-20,1320,900,(122,74,84),7); risco(c,[(620,-20),(620,880)],12); [janela(c,x,110,200,270) for x in(760,1500)]; [janela(c,x,110,200,270,0.) for x in(1130,)]; ret(c,610,470,1330,34,0,(96,60,74),10); porta_(c,900,880,190,320,(70,110,120)); janela(c,1230,590,170,190,.0); porta_(c,1550,880,190,320,(150,70,80))
    for x,h,q in((-60,470,(70,60,96)),(200,400,(84,66,92)),(420,440,(64,62,100))): ret(c,x,880-h,230,h+10,0,q,10); forma(c,[(x-16,884-h),(x+115,790-h),(x+246,884-h)],mc(q,INK,.3),9,.02); [ret(c,x+34+i*104,930-h+j*150,58,80,3,(40,46,84),6) for i in(0,1) for j in(0,1)]
    c.rectangle(0,876,W,220); c.set_source(grad(0,876,0,H,(0,(74,70,104)),(1,(40,38,66)))); c.fill(); risco(c,[(-10,876),(W+10,876)],11); r=np.random.default_rng(3); [ret(c,x+(j%2)*70,896+j*48,112,32,14,(110,106,150,.16+.10*r.random()),0) for j in range(4) for x in range(-60,W,142)]; lampiao(c,540,930,470); return A(s)[...,:3].copy()
MD_=cv2.add(_madruga(),halo(540,410,520,(255,196,100),.50)); KNOCK=dict(pele=(206,150,112),cab='curto',cabq=(120,112,120),chapeu='boina',chapq=(86,92,120),roupa=(120,104,96),barba='bigode',barbaq=(150,142,150),calca=(70,66,90),gola='xale',golaq=(196,84,76))
def nevoa(im,t,a=.16): s,c=S(); [elip(c,(x+t*v)%(W+700)-350,y,420,70,(190,200,240,a),0) for x,y,v in((200,900,38),(1000,960,-26),(1600,890,30),(600,1000,22))]; l=A(s); return poe(im,cv2.GaussianBlur(cv2.resize(l,(W//4,H//4)),(0,0),9).repeat(4,0).repeat(4,1) if 0 else cv2.resize(cv2.GaussianBlur(cv2.resize(l,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),8),(W,H)))
TOCA=letra('TOC',fonte(SLAB,120),(255,255,255),14)
def pagou(t):   # voce paga uma pessoa
    im=move(RD,(0,0),1.10,960,700); im=cv2.multiply(im,(210,196,214,0),scale=1/255.); tp=pal('b4','pessoa')
    im=cena(im,((lambda c:pessoa(c,t,OPER,(.9,.2),'sorriso',0,[(-126,80),(-190,200),(-140,310)],[(126,80),(230,170),(330,150)])),600,430,.84),mapa=MD,rim=(255,226,180)); im=cena(im,((lambda c:pessoa(c,t,KNOCK,(-.9,.2),'ri' if t>tp else 'reta',0,[(-126,80),(-230,190),(-330,200)],[(126,80),(200,40),(216,-60)])),1320,430,.84),mapa=ME,rim=(255,226,180))
    s,c=S(); u=sm(pal('b4','pagava')-.1,tp,t); xx,yy=mix(890,1032,u),mix(540,585,u)-90*math.sin(math.pi*u); elip(c,xx,yy,30,30,OURO,9); elip(c,xx,yy,19,19,None,5); IG.vara(c,(1512,1000),(1488,40),24); [tubo(c,[(1478+k*15,372),(1482+k*15,398)],17,KNOCK['pele'],6) for k in range(3)]; im=poe(im,A(s)); im=cola(im,VOCE,600,96,mola(t,C1['b4']+.1,13,8),-4)
    return fecha(pp(im,t,960,1000,.42,'reta','dir'))
VOCE=tag('VOCÊ',(214,60,66),50)
def madrugada(t):
    a,v,b,j=pal('b4','ela'),pal('b4','comprida'),pal('b4','batia'),pal('b4','janela'); im=MD_.copy(); x=mix(-160,760-0,sm(a-.2,v-.15,t)); anda=t<v-.15; y=560-(12*abs(math.sin(t*8)) if anda else 0); e=.62
    k=mola(t,v-.12,9,6) if t>v-.12 else 0.; hit=[b+.05,b+.42,j+.02,j+.42]; ba=sum(math.exp(-abs(t-h)*16) for h in hit)
    mx,my=x+150*e,y+60*e; gx,gy=(1180,250); ang0=(mx+(190),my-430); tip=(mix(ang0[0],gx-26+26*min(1,ba),min(1.05,k)),mix(ang0[1],gy,min(1.05,k))) if k>0 else ang0; ini_=(mx-(tip[0]-mx)*.28,my-(tip[1]-my)*.28)
    # quem dorme la dentro
    s,c=S(); L=lin(j+.45,j+.6,t); janela(c,1130,110,200,270,L); im=poe(im,A(s))
    if L>0: s,c=S(); c.save(); c.rectangle(1130,110,200,270); c.clip(); c.translate(1230,400); c.scale(.60,.60); pessoa(c,t,DORM,(-.6,.5),'medo',-1,so_cima=True); c.restore(); risco(c,[(1130,245),(1330,245)],10,(236,226,206)); im=poe(im,A(s))
    im=cena(im,((lambda c:pessoa(c,t,KNOCK,(.7,-.5 if k>0 else 0.),'reta' if t<b else 'sorriso',0,[(-126,80),(-150,190),(20,190)],[(126,80),(214,150),(150,60)],marcha=t if anda else 0.)),x,y,e),mapa=MN,rim=(255,206,130))
    s,c=S(); IG.vara(c,ini_,tip,17); elip(c,*tip,15,15,(214,206,220),7); mao_punho(c,mx,my,22,KNOCK['pele'],8); im=poe(im,A(s))
    for h in hit:
        if 0<=t-h<.26: im=solto(im,lambda c:IG.estrela(c,gx+16,gy,74*(.6+.4*mola(t-h,0,26,12)),h))
    im=pp(im,t,x-250,1000-(14*abs(math.sin(t*10)) if anda else 0),.36,'reta','dir'); im=nevoa(im,t); return fecha(im)
# ---- toc toc toc
def toc(t):
    H3=[pal('b5','toc',k) for k in range(3)]; n=sum(t>=h for h in H3); im=QT.copy(); im=cv2.add(im,HJ); ac=1. if t>H3[2]+.02 else 0.; pul=sum(math.exp(-(t-h)*7)*abs(math.sin((t-h)*14)) for h in H3 if t>=h)
    s,c=S(); janela(c,1290,130,360,480,0.); c.save(); c.rectangle(1290,130,360,480); c.clip(); lua(c,1560,220,40); c.restore(); risco(c,[(1470,134),(1470,606)],12,(236,226,206)); risco(c,[(1290,370),(1650,370)],14,(236,226,206)); forma(c,[(1230,90),(1330,90),(1310,360),(1240,640),(1200,640)],(150,70,90),10,.10); forma(c,[(1610,90),(1720,90),(1750,640),(1700,640),(1640,360)],(150,70,90),10,.10); ret(c,1190,70,580,34,14,(130,90,70),9); im=poe(im,A(s))
    px=1470-0; kk=min((abs(t-h) for h in H3)); av=math.exp(-kk*15); s,c=S(); c.save(); c.rectangle(1290,130,360,480); c.clip(); ty=300+120*(1-av); tx=1390-70*(1-av); IG.vara(c,(tx,ty),(tx-300,ty+620),26); elip(c,tx,ty,24,24,(214,206,220),8); c.restore(); risco(c,[(1470,134),(1470,606)],12,(236,226,206)); im=poe(im,A(s))
    im=cena(im,((lambda c:cama(c,t,DORM,ac,.9*math.exp(-(t-H3[2])*4)*abs(math.sin((t-H3[2])*9+.5)) if ac else .25*pul,(.9,-.5))),420,650-14*pul,1.),mapa=MN,rim=(200,210,255))
    for k,h in enumerate(H3):
        if t>=h: im=cola(im,TOCA,(1060,1010,900)[k],(500,330,150)[k],(.75+.32*k)*mola(t,h,17,9),(-8,5,-6)[k])
        if 0<=t-h<.24: im=solto(im,lambda c:IG.estrela(c,1396,300,96*(.6+.4*mola(t-h,0,26,12)),h))
    im=pp(im,t,1800,1010,.40,'reta' if n<3 else 'o','esq',40*pul); return fecha(move(im,tremor(t,[(h,10+7*k) for k,h in enumerate(H3)])))
HJ=halo(1470,370,620,(150,170,255),.34)
# ---- vila de mineiro, com o quadro da hora
HORAS=('3:30','4:15','5:00','4:40')
def _vila():
    w=W*2; s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,H); c=cairo.Context(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source(grad(0,0,0,520,(0,AZN[0]),(1,AZN[1]))); c.paint(); r=np.random.default_rng(6); [elip(c,r.uniform(0,w),r.uniform(0,260),u,u,(255,250,230,.8),0) for u in r.uniform(1.4,3.4,110)]; lua(c,420,110,56)
    forma(c,[(2300,330),(2700,60),(3150,330)],(44,42,78),9,.02); ret(c,2860,40,30,280,4,(44,42,78),8); elip(c,2875,70,60,60,None,10)   # torre da mina
    for k in range(4):
        x=60+k*940; q=((150,96,84),(120,104,120),(156,110,80),(112,92,112))[k]; forma(c,[(x-30,330),(x+80,170),(x+760,170),(x+870,330)],mc(q,INK,.45),12,.02); [risco(c,[(x+80-u*100,170+u*150),(x+760+u*100,170+u*150)],5,mc(q,INK,.6)) for u in(.35,.7)]; ret(c,x+600,90,80,110,4,mc(q,INK,.2),10); tijolos(c,x,330,840,550,q,k+3); [risco(c,[(a,330),(a,880)],11) for a in(x,x+840)]; risco(c,[(x,330),(x+840,330)],11); porta_(c,x+110,880,200,380,((70,120,110),(150,70,76),(70,96,150),(130,90,60))[k]); janela(c,x+560,440,200,230)
    c.rectangle(0,876,w,220); c.set_source(grad(0,876,0,H,(0,(84,78,106)),(1,(44,42,70)))); c.fill(); risco(c,[(-10,876),(w+10,876)],11); return A(s)[...,:3].copy()
VL=_vila()
def lousa(c,tx=None,k=1.): ret(c,-92,-70,184,140,8,(150,104,70),9); ret(c,-76,-54,152,108,4,(44,58,60),6)
_gz={}
def giz(tx,z):
    if (tx,z) not in _gz: a=letra(tx,mont(800,z),(240,244,240)); n=cv2.resize(np.random.default_rng(3).integers(0,255,(a.shape[0]//3+1,a.shape[1]//3+1)).astype(np.uint8),(a.shape[1],a.shape[0])); _gz[tx,z]=cv2.multiply(a,cv2.merge([np.where(n<52,120,255).astype(np.uint8)]*4),scale=1/255.)
    return _gz[tx,z]
CHK=(lambda s,c:(risco(c,[(30,90),(76,136),(170,30)],46,INK,.0),risco(c,[(30,90),(76,136),(170,30)],26,(96,214,110),.0),A(s))[-1])(*S(200,170))
def vila(t):
    q,g,e_,p,l=pal('b6','quadrinho'),pal('b6','escrita'),pal('b6','giz'),pal('b6','passar'),pal('b6','lista')
    if q-.18<t<C1['b7'] and t<pal('b6','era')-.14:   # a lousa de perto
        s,c=S(); tijolos(c,0,0,W,H,(150,96,84),9,170,76); ret(c,470,130,980,700,30,(150,104,70),16); [elip(c,x,y,13,13,(200,170,110),7) for x in(506,1414) for y in(166,794)]; ret(c,540,200,840,560,10,(44,58,60),12); risco(c,[(960,130),(960,40)],12,(200,190,170)); im=A(s)[...,:3].copy()
        k=lin(g-.05,e_+.42,t); l_=giz('4:15',330); w_=int(l_.shape[1]*k)
        if k>0: m=l_.copy(); m[:,w_:]=0; im=cola(im,m,960,470,1.)
        if g-.35<t: hx=960-l_.shape[1]/2+w_+16; hy=470+(60*math.sin(t*22) if 0<k<1 else 90); im=cena(im,((lambda c:(tubo(c,[(0,0),(34,-40)],26,(250,250,246),8),tubo(c,[(60,60),(220,330),(300,600)],86,OPER['roupa'],11),mao_punho(c,46,20,52,OPER['pele'],10))),hx,hy,1.))
        s,c=S(); c.set_source(rgrad(960,300,1200,(0,(255,220,150,.0)),(1,(14,10,40,.62)))); c.paint(); return poe(im,A(s))
    z0=C1['b6']; u=(sm(z0,q,t)*.12 if t<q else .12+.62*sm(p-.35,C1['b7']-.05,t)); X=int(u*W*1.0); im=VL[:,X:X+W].copy(); per=lambda k:p-.12+.42*k
    s,c=S(); 
    for k in range(4):
        x=60+k*940-X; a=t>=per(k)+.12 and t>p-.4
        if a: janela(c,x+560,440,200,230,1.)
        c.save(); c.translate(x+430,420); lousa(c); c.restore()
    im=poe(im,A(s)); 
    for k in range(4):
        x=60+k*940-X
        if -200<x+430<W+200: im=cola(im,giz(HORAS[k],56),x+430,420,1.)
        if t>=per(k)+.12 and t>p-.4 and -200<x+430<W+200: im=cola(im,CHK,x+520,350,.9*mola(t,per(k)+.12,16,8),0)
    if t>p-.45:   # ele passa e cumpre a lista
        xk=mix(-140,1130,lin(p-.45,C1['b7'],t)); s,c=S(); im=cena(im,((lambda c:pessoa(c,t,KNOCK,(.8,0.),'sorriso',0,[(-126,80),(-190,190),(-90,250)],[(126,80),(214,120),(190,10)],marcha=t)),xk,690-(12*abs(math.sin(t*9))),.44),mapa=MN,rim=(255,206,130)); s,c=S(); mx,my=xk+190*.44,690+10*.44; IG.vara(c,(mx-50,my+190),(mx+96,my-370),12); mao_punho(c,mx,my,15,KNOCK['pele'],6); im=poe(im,A(s)); im=pp(im,t,xk-190,985-14*abs(math.sin(t*11)),.30,'sorriso','dir')
    else: im=pp(im,t,1720,1000,.40,'reta','esq')
    return fecha(nevoa(im,t,.12))
# ---- Mary Smith
def _londres():
    s,c=S(); c.set_source(grad(0,0,0,880,(0,(40,38,84)),(.7,(110,86,140)),(1,(190,130,150)))); c.paint(); estrelas(c,50,360,9); q=(56,50,92)
    ret(c,250,250,130,640,0,q,9); forma(c,[(236,254),(315,90),(394,254)],q,9,.02); elip(c,315,330,46,46,(255,232,170),9); risco(c,[(315,330),(315,300)],7); risco(c,[(315,330),(336,340)],7); [ret(c,x,890-h,w,h,0,mc(q,(90,74,120),k*.25),8) for x,w,h,k in((0,250,300,1),(380,210,360,2),(590,170,260,0),(760,250,330,1),(1010,190,270,2))]; r=np.random.default_rng(2); [ret(c,x,y,20,28,2,(255,216,130,.75),0) for x in range(30,1180,56) for y in range(620,840,60) if r.random()<.35]
    tijolos(c,1330,-20,620,910,(150,86,80),12); risco(c,[(1330,-20),(1330,890)],12); janela(c,1500,120,250,320); janela(c,1500,600,220,190); ret(c,1320,500,640,34,0,(116,66,70),10)
    c.rectangle(0,880,W,210); c.set_source(grad(0,880,0,H,(0,(92,80,116)),(1,(50,44,76)))); c.fill(); risco(c,[(-10,880),(W+10,880)],11); return A(s)[...,:3].copy()
LD=_londres(); PLACA=tag('MARY SMITH, LONDRES',(150,52,90),64)
def canudo(c,a,b,l=34): tubo(c,[a,b],l,(214,176,110),10,.0); [risco(c,[(mix(a[0],b[0],u)-6,mix(a[1],b[1],u)-l*.4),(mix(a[0],b[0],u)+6,mix(a[1],b[1],u)+l*.4)],7,(170,126,74)) for u in(.18,.5,.82)]
def mary(t):
    n,v=pal('b7','mary'),pal('b7','não'); vv=pal('b7','vara'); T0=C1['b7']; im=move(LD,(0,0),1.0+.02*(t-T0),900,500); x=mix(-160,820,sm(T0,T0+1.25,t)); an=t<T0+1.25; y=440-(16*abs(math.sin(t*8)) if an else 0)
    bd=[(126,80),(200,190),(110,250)] if t<v else [(126,80),(230,90),(262,-20)]
    im=cena(im,((lambda c:pessoa(c,t,MARY,(0,0) if t<v else (.9,.1),'sorriso' if t<v else 'reta',0. if t<v else 1.,[(-126,80),(-200,190),(-110,250)],bd,marcha=t if an else 0.)),x,y,.84),mapa=MD,rim=(255,214,190))
    if t>n-.1: im=cola(im,PLACA,900,890,mola(t,n-.1,13,8)*(1-sm(v-.55,v-.40,t)),-2)
    if t>v-.35:
        k=mola(t,v-.35,12,8); q=t>=vv+.02; d=max(0,t-vv-.02); gx=1200; s,c=S(); c.translate(gx+240*d,480+1500*d*d); c.rotate(.12+2.6*d); IG.vara(c,(0,430*k),(0,-430*k),28); im=poe(im,A(s))
        if q: im=cola(im,XIS,1200,430,1.35*mola(t,vv+.02,18,9),0); im=move(im,tremor(t,[(vv+.02,20)]))
    return fecha(pp(im,t,210,1000,.40,'reta','dir'))
TEC=letra('TEC!',fonte(SLAB,150),(170,226,110),15)
def ervilha(c,x,y,r,t): elip(c,x,y,r,r,(132,184,72),max(4,r*.26)); elip(c,x-r*.3,y-r*.35,r*.28,r*.2,(214,240,160),0); [risco(c,[(x+r*.1,y+r*.2),(x+r*.5,y+r*.05)],r*.13,(86,130,50))] if r>14 else None
def sopro(t):
    a,b,s1,er,vi=pal('b8','usava'),pal('b8','canudo'),pal('b8','soprava'),pal('b8','ervilha'),pal('b8','vidro'); TI=er+.06; TV=vi-.02; T0=C1['b8']
    # camera: Mary, depois segue a ervilha ate a janela
    u=sm(TI,TV,t) if t>TI else 0.; uu=lin(TI,TV,t); px=mix(1010,1610,uu); py=mix(352,276,uu)-150*math.sin(math.pi*uu)*.55
    im=LD.copy(); ac=sm(TV+.02,TV+.12,t)
    if ac>0: s,c=S(); janela(c,1500,120,250,320,ac); c.save(); c.rectangle(1500,120,250,320); c.clip(); c.translate(1625,470); c.scale(.66,.66); pessoa(c,t,DORM,(-.8,.4),'medo',-1,so_cima=True); c.restore(); risco(c,[(1500,280),(1750,280)],10,(236,226,206)); im=poe(im,A(s))
    inf=sm(s1-.1,er-.02,t)*(t<TI+.05); k=mola(t,b-.25,12,7); M0=(820+4*.84,440-72*.84); ponta=(M0[0]+230*min(1.05,k),M0[1]-34*min(1.05,k)); bo='sopra' if t>s1-.12 else 'sorriso'; P=dict(MARY); g=-.05*inf
    def m(c): pessoa(c,t,P,(.8,-.35),bo,.6*(t>s1),[(-126,80),(-200,190),(-110,250)] if t<b-.25 else [(-126,80),(-190,150),(96,-46)],[(126,80),(230,60),(170,-70)] if t>b-.25 else None)
    im=cena(im,(m,820,440,.84,g*.3),mapa=MD,rim=(255,214,190))
    if inf>0: im=solto(im,lambda c:[elip(c,820+s_*66*.84,440-84*.84,(26+26*inf)*.84,(24+22*inf)*.84,(244,150,140),8) for s_ in(-1,1)])
    if t>b-.25: s,c=S(); canudo(c,M0,ponta); mao_punho(c,820+122*.84,440-88*.84,27,MARY['pele'],8); mao_punho(c,820+190*.84,440-96*.84,27,MARY['pele'],8); im=poe(im,A(s))
    if TI<=t<TV: s,c=S(); [elip(c,mix(1010,1610,w_),mix(352,276,w_)-150*math.sin(math.pi*w_)*.55,13*(1-j/9),13*(1-j/9),(214,240,160,.5*(1-j/9)),0) for j in range(1,9) for w_ in[max(0,uu-.022*j)]]; ervilha(c,px,py,17,t); im=poe(im,A(s))
    if t>=TV:
        d=t-TV; s,c=S(); ervilha(c,1606-190*d,276+40*d+760*d*d,17,t); (IG.estrela(c,1612,276,100*(.6+.4*mola(d,0,26,12)),.3) if d<.24 else None); im=poe(im,A(s)); im=cola(im,TEC,1360,150,mola(t,TV,17,8),-8)
    if TI<=t<TI+.16: im=solto(im,lambda c:[risco(c,[(ponta[0]+20+math.cos(z_)*26,ponta[1]-4+math.sin(z_)*26),(ponta[0]+20+math.cos(z_)*70,ponta[1]-4+math.sin(z_)*70)],10,(255,255,255)) for z_ in(-.7,-.2,.3)])
    im=pp(im,t,210,1000,.40,'reta' if t<TI else 'o','dir',30*abs(math.sin((t-TI)*8))*math.exp(-(t-TI)*3) if t>TI else 0)
    z=1+.42*sm(s1-.35,s1+.1,t); cx,cy=mix(960,px,sm(s1-.35,s1+.1,t)),mix(540,py+60,sm(s1-.35,s1+.1,t)); im=leva(im,min(W-960/z,max(960/z,cx)),min(H-540/z,max(540/z,cy)),z) if z>1.001 else im
    if t>=TV: im=move(im,tremor(t,[(TV,20)]))
    return fecha(im)
def desperta(t):
    if t<C1['b3']: return anuncio1(t)
    if t<ini_rel: return corta(fabrica(t),t,C1['b3'])
    if t<C1['b4']: return corta(relogio_caro(t),t,ini_rel)
    if t<ini_mad: return corta(pagou(t),t,C1['b4'])
    if t<C1['b5']: return corta(madrugada(t),t,ini_mad)
    if t<C1['b6']: return corta(toc(t),t,C1['b5'])
    if t<C1['b7']: return corta(vila(t),t,C1['b6'])
    if t<C1['b8']: return corta(mary(t),t,C1['b7'])
    return corta(sopro(t),t,C1['b8'])
qd=lambda x:round(x*FPS)/FPS
ini_rel=qd(pal('b3','relógio')-.16); ini_mad=qd(pal('b4','ela')-.16)
F1,A1=qd(fim('a7')+.32),qd(fim('b1')*0+pal('b1','precisa')-.34)
def quadro(t):
    if t<F1-.32: return abre(t)
    if t<A1+.34: return passagem(t,F1,A1,1,abre,desperta,'Inglaterra, séculos 19 e 20',pal('b1','um'))
    return desperta(t)
if __name__=='__main__': linha(lambda t:legenda(quadro(t),t))
