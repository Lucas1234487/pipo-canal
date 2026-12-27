# abertura: igreja, farejador, o homem do pum, "nessa ordem", pagamento, agencia e a regra do jogo
from base16 import *
C0={k:ini(k) for k in('a1','a2','a3','a4','a5','a6','a7')}; C0['fim']=ini('b1')
# ---- igreja deitada
def _nave():
    s,c=S(); c.set_source(grad(0,0,0,H,(0,(112,118,160)),(1,(70,72,112)))); c.paint(); r=np.random.default_rng(5)
    for k,y in enumerate(range(20,1000,96)): [ret(c,x+4,y+4,190,88,8,(255,255,255,.05) if r.random()<.5 else (20,20,50,.10),0) for x in range(-100 if k%2 else 0,W+100,198) if r.random()<.6]
    [IG.vitral(c,x,170 if x!=960 else 150,w,420 if x!=960 else 480,sd) for x,w,sd in((400,220,2),(960,270,7),(1520,220,4))]
    for x in(130,680,1240,1790): ret(c,x-62,-30,124,1100,16,(134,140,180),11); [risco(c,[(x-30+k*30,0),(x-30+k*30,1000)],6,(100,106,146)) for k in range(3)]; ret(c,x-84,60,168,46,12,(150,156,196),10)
    return A(s)
def _luz():
    s,c=S()
    for x,q in((400,(255,120,130,.30)),(960,(255,214,120,.40)),(1520,(120,170,255,.30))): c.new_path(); [c.line_to(*p) for p in((x-100,170),(x+100,170),(x-120,1080),(x-520,1080))]; c.close_path(); c.set_source(grad(x,170,x-300,1080,(0,q),(1,q[:3]+(0,)))); c.fill()
    return cv2.GaussianBlur(A(s),(0,0),22)[...,:3]
def _banco():
    s,c=S(); ret(c,-40,800,2000,400,10,grad(0,800,0,1080,(0,(154,94,64)),(.2,(120,70,52)),(1,(66,36,44))),12); ret(c,-40,784,2000,54,14,(182,114,76),11); [ret(c,60+k*300,872,230,190,10,(104,60,50),8) for k in range(7)]; return A(s)
NV=cv2.add(poe(np.zeros((H,W,3),np.uint8),_nave()),_luz()); BC=_banco(); POKE=1.52
def igreja(t):
    ac=t>=POKE; d=t-POKE; sh=tremor(t,[(POKE,26)]); im=move(NV,(sh[0]*.4,sh[1]*.4),1.03+.02*t)
    im=cena(im,*[((lambda c,k=k,x=x:IG.cabeca(c,0,0,1.,k,t,((.8,.4) if x<700 else (-.8,.4)) if ac else (0,.3))),x,y,.60) for k,(x,y) in enumerate(((180,700),(1120,690)))],mapa=MN)
    px=1010-90*sm(0.,.35,t)-40*sm(.75,.95,t)+50*sm(1.18,1.36,t); px=mix(px,772,sm(1.40,POKE,t)) if t<POKE else 772+150*sm(POKE+.10,2.1,t)
    im=cena(im,(lambda c:IG.dorm(c,t,1. if ac else 0.,min(1.2,mola(d,.05,14,7)) if ac else 0.,max(0,1-d*1.3) if ac else 0.,(.85,-.3)),650,800-46*abs(math.sin(d*7))*math.exp(-d*3.5)*ac,1.12),mapa=MD,rim=(255,240,214))
    im=cena(im,(lambda c:IG.cutu(c,t,0.,((-150,150),(110,176)),'sorriso',(-.95,.3)),1490,560,1.08),mapa=ME,rim=(255,236,200))
    q=lambda X:648+(X-px)*(752-648)/(1609-px)
    s,c=S(); IG.vara(c,(px+30,q(px+30)),(1840,q(1840)),24); IG.bola(c,px,q(px),40); [tubo(c,[(X-20+k*16,q(X)-22),(X-16+k*16,q(X)+18)],18,PM,6) for X in(1328,1609) for k in range(3)]; im=poe(im,A(s)); im=poe(im,BC,cam(960,1080,1.02,0,*sh))
    if 0<=d<.32: im=solto(im,lambda c:IG.estrela(c,770,640,200*(.6+.4*mola(d,0,26,12)),d))
    im=pp(im,t,300,1000 if 0 else 806,.42,'reta' if not ac else 'o','dir' if not ac else 'dir',34*abs(math.sin(d*9))*math.exp(-d*3) if ac else 0)
    return fecha(move(im,sh))
# ---- rua do farejador
def fachada(c,x,w,h,q,tel,jan=(255,226,150),y0=850,nj=2,porta_=True,aceso=1.):   # casa de rua, base em y0
    ret(c,x,y0-h,w,h,4,q,10); cor(c,mc(q,INK,.12)); c.rectangle(x+w*.80,y0-h+5,w*.2-5,h-10); c.fill()
    forma(c,[(x-20,y0-h+4),(x+w*.5,y0-h-150),(x+w+20,y0-h+4)],tel,10,.02); [risco(c,[(x+w*.5-u*w*.5,y0-h-150+u*150),(x+w*.5+u*w*.5,y0-h-150+u*150)],5,mc(tel,INK,.25)) for u in(.4,.7)]
    for j in range(nj):
        for i in(0,1): X,Y=x+w*(.16+.44*i),y0-h+44+j*190; ret(c,X,Y,w*.24,112,6,jan if (i+j+int(x))%2 or aceso>=1 else (60,70,110),8); risco(c,[(X+w*.12,Y+4),(X+w*.12,Y+108)],6); risco(c,[(X+4,Y+54),(X+w*.24-4,Y+54)],6); ret(c,X-10,Y+112,w*.24+20,16,5,mc(q,(255,255,255),.4),7)
    if porta_: ret(c,x+w*.36,y0-170,w*.28,170,10,mc(tel,(60,40,40),.4),9); elip(c,x+w*.58,y0-84,7,7,OURO,4)
def _rua(ceu,L,chao,noite=False):
    s,c=S(); c.set_source(grad(0,0,0,860,(0,ceu[0]),(1,ceu[1]))); c.paint()
    if not noite: [elip(c,x+dx,y+dy,r,r*.8,(255,255,255,.55),0) for x,y in((300,150),(1500,110)) for dx,dy,r in((-60,8,44),(0,-10,62),(64,8,46))]
    [fachada(c,*l) for l in L]
    c.rectangle(0,850,W,240); c.set_source(grad(0,850,0,H,(0,chao[0]),(1,chao[1]))); c.fill(); risco(c,[(-10,850),(W+10,850)],11); r=np.random.default_rng(3)
    for j in range(4): [ret(c,x+(j%2)*70+r.uniform(-8,8),872+j*52,110,34,14,mc(chao[0],INK,.10+.06*r.random()),0) for x in range(-60,W,142)]
    return A(s)[...,:3].copy()
RD=_rua(((255,206,150),(255,238,204)),[(-60,330,520,(226,140,104),(150,70,70)),(280,300,420,(120,170,190),(80,90,130)),(590,330,560,(238,196,110),(160,90,60)),(930,300,450,(196,130,160),(110,60,100)),(1560,330,540,(150,190,140),(90,110,80))],((206,166,130),(140,100,90)))
def rua(t):
    u=t-C0['a2']; ch=pal('a2','cheirando')-C0['a2']; ca=pal('a2','casa')-C0['a2']; pas=u<ch-.25; x=mix(-160,830,sm(-.1,ch-.25,u)); nz=max(0,mola(u,ch,14,6))*(1-.5*sm(ca+.3,ca+.5,u)); im=RD.copy()
    # janela grande da vizinha com o bule
    abre=u<ca+.28; s,c=S(); ret(c,1170,120,600,740,4,(232,170,140),12); cor(c,(204,140,116)); c.rectangle(1650,126,114,728); c.fill(); forma(c,[(1130,130),(1470,-90),(1810,130)],(130,70,80),12,.02); ret(c,1250,300,440,430,10,(120,76,66),14); ret(c,1276,326,388,378,4,(255,222,150),0)
    c.save(); c.rectangle(1276,326,388,378); c.clip(); c.translate(1470,560+(0 if abre else 150*sm(ca+.28,ca+.42,u))); c.scale(.82,.82); CF.dona(c,t,'sorriso' if u<ch else 'o',(-.9,.2),True,0. if u<ch else .6); c.restore(); ret(c,1276,326,388,378,4,None,10); ret(c,1226,700,488,42,8,(150,96,80),10)
    for s_ in(-1,1):   # folhas da janela fecham
        k=sm(ca+.24,ca+.36,u); w=mix(60,194,k); X=1276-60*(1-k) if s_<0 else 1664+60*(1-k)-w; ret(c,X if s_<0 else X,326,w,378,4,(90,140,130),10); [risco(c,[(X+14,y),(X+w-14,y)],6,(60,104,100)) for y in range(366,700,44)]
    im=poe(im,A(s))
    y=330-(16*abs(math.sin(u*9)) if pas else 0); im=cena(im,(lambda c:CF.farejador(c,t,(.95,.1),'serra' if u<ch else 'x',nz,'baixo' if pas else 'aponta'),x,y,.72 if 0 else .80),mapa=MD,rim=(255,240,214))
    if u<ca+.3: s,c=S(); CF.cheiro(c,[(1380,470),(1250,380),(mix(1180,x+130,.5),400),(x+66,302)],t,38,.95*sm(.5,1.1,u)*(1-sm(ca+.1,ca+.3,u))); im=poe(im,A(s))
    im=pp(im,t,1130 if u<ca else 1130-0,980,.44,'reta' if u<ch else 'o','esq',26*abs(math.sin((u-ch)*8))*math.exp(-(u-ch)*2.4) if u>ch else 0)
    if u>=ca+.36: im=move(im,tremor(u,[(ca+.36,16)]))
    z=1+.07*sm(ch-.1,ch+.25,u); return fecha(move(im,(0,0),z,x,400))
# ---- salao do rei
def _salao():
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(96,78,96)),(1,(146,112,104)))); c.paint(); r=np.random.default_rng(8)
    for k,y in enumerate(range(0,860,86)): [ret(c,x+3,y+3,166,80,10,(255,240,220,.07) if r.random()<.5 else (30,14,40,.12),0) for x in range(-90 if k%2 else 0,W+90,172) if r.random()<.7]
    for x in(300,1620):   # janelas em arco
        P=[(x-86,520),(x-86,250),(x-60,190),(x,150),(x+60,190),(x+86,250),(x+86,520)]; forma(c,P,(150,200,240),12,.10); risco(c,[(x,160),(x,516)],9); risco(c,[(x-84,330),(x+84,330)],9)
    for x,q in((620,(196,52,70)),(960,(60,90,170)),(1300,(196,52,70))): forma(c,[(x-90,60),(x+90,60),(x+90,430),(x,500),(x-90,430)],q,11,.0,lambda c:(cor(c,mc(q,INK,.2)),c.rectangle(x+44,40,80,480),c.fill(),forma(c,[(x-50,300),(x-58,220),(x-26,252),(x,204),(x+26,252),(x+58,220),(x+50,300)],OURO,8,.02))); ret(c,x-112,44,224,28,12,(150,100,66),9)
    ret(c,-20,-20,W+40,62,6,(120,76,58),11); [ret(c,x-34,-20,68,120,6,(136,88,66),10) for x in(130,1790)]
    c.rectangle(0,800,W,290); c.set_source(grad(0,800,0,H,(0,(150,110,96)),(1,(96,66,74)))); c.fill(); risco(c,[(-10,800),(W+10,800)],11); forma(c,[(700,804),(1220,804),(1500,1090),(420,1090)],(186,44,62),10,.0); [risco(c,[(700-u*0+30,808),(460,1086)],8,OURO) for u in(0,)]; risco(c,[(1190,808),(1460,1086)],8,OURO); return A(s)[...,:3].copy()
SL=_salao()
def tocha(c,x,y,t,k=0): ret(c,x-13,y,26,110,6,(110,70,52),9); ret(c,x-26,y-16,52,30,6,(90,84,104),8); f=1+.12*math.sin(t*13+k)+.08*math.sin(t*23+k); forma(c,[(x-28,y-22),(x-36,y-62*f),(x-8,y-90*f),(x+4,y-138*f),(x+24,y-84*f),(x+34,y-54*f),(x+26,y-22)],(255,146,48),8,.18); forma(c,[(x-14,y-24),(x-16,y-50*f),(x+2,y-86*f),(x+16,y-48*f),(x+14,y-24)],(255,232,120),0,.18)
def trono(c): ret(c,-170,-420,340,900,30,(150,96,56),12); ret(c,-128,-370,256,800,20,(186,44,62),9); [elip(c,s*170,-420,40,40,OURO,10) for s in(-1,1)]; forma(c,[(-70,-430),(-86,-540),(-36,-490),(0,-570),(36,-490),(86,-540),(70,-430)],OURO,10,.02)
def mapa_terra(c,k=1.):   # pergaminho com a terra
    c.save(); c.scale(max(.02,k),1); ret(c,-250,-170,500,340,8,(250,234,196),11); c.save(); c.rectangle(-232,-152,464,304); c.clip(); cor(c,(150,206,120)); c.paint(); forma(c,[(-260,-20),(-120,-70),(40,-20),(180,-60),(270,-20),(270,200),(-260,200)],(112,180,96),0,.17); risco(c,[(-240,120),(-100,60),(40,90),(240,20)],22,(236,206,140)); [ (ret(c,x-7,y,14,26,3,(130,84,60),5),elip(c,x,y-14,26,28,(70,150,80),7)) for x,y in((-170,-20),(-120,10),(140,-40),(190,70),(80,120))]; ret(c,-30,-10,70,54,3,(250,240,220),7); forma(c,[(-44,-8),(5,-56),(54,-8)],(200,80,70),7,.02); c.restore(); [ret(c,s*250-22,-188,44,376,18,(226,196,140),10) for s in(-1,1)]; c.restore()
UMA,ANO=tag('UMA COISA SÓ',(214,60,66),52),tag('1 VEZ POR ANO',(52,92,150),52)
def nuvem_pum(c,k,t):   # nuvem crescendo
    for i,(x,y,r) in enumerate(((0,0,62),(74,-34,54),(140,6,66),(92,48,50),(196,-40,48),(222,34,56),(30,52,44))): r2=r*min(1.15,k)*(1+.05*math.sin(t*9+i)); elip(c,x*k,y*k,r2,r2,INK,16)
    for i,(x,y,r) in enumerate(((0,0,62),(74,-34,54),(140,6,66),(92,48,50),(196,-40,48),(222,34,56),(30,52,44))): r2=r*min(1.15,k)*(1+.05*math.sin(t*9+i)); elip(c,x*k,y*k,r2,r2,(178,206,84),0); elip(c,x*k-r2*.3,y*k-r2*.35,r2*.34,r2*.24,(226,240,150),0)
def nota(c,q,k=0): risco(c,[(18,0),(18,-86)],11); (risco(c,[(18,-86),(70,-70),(66,-34)],11) if k%2 else (risco(c,[(18,-86),(84,-100),(84,-14)],11),elip(c,66,-8,24,18,q,9,-.3))); elip(c,0,4,24,18,q,9,-.3)
BE_CIMA,BD_CIMA=[(-126,80),(-230,10),(-236,-130)],[(126,80),(230,10),(236,-130)]
def salao(t):
    T0=C0['a3']; tt,ts,ta=pal('a3','terra'),pal('a3','só'),pal('a3','vez'); tp=pal('a3','pulo')
    if t<tp-.22:   # o rei entrega a terra
        im=move(SL,(0,0),1.04+.012*(t-T0),700,400); im=cena(im,(lambda c:trono(c),560,560,1.),((lambda c:tocha(c,0,0,t)),130,420,1.),((lambda c:tocha(c,0,0,t,2)),1790,420,1.))
        u1=mola(t,ts-.1,13,7); dedo=[(126*1.2,80),(250,60),(262,-60-60*min(1,u1))] if t>ts-.15 else [(150,80),(260,150),(330,60)]
        im=cena(im,(lambda c:pessoa(c,t,REIM,(.8,.25),'fala' if I['a3'][0]<t<ta+.5 else 'ri',0.,[(-150,80),(-216,200),(-190,320)],dedo),570,500,.96),mapa=MD,rim=(255,226,180))
        if t>ts-.15: im=solto(im,lambda c:tubo(c,[(570+262*.96,500+(-70-60*min(1,u1))*.96),(570+262*.96,500+(-140-60*min(1,u1))*.96)],24,REIM['pele'],8))
        im=cena(im,(lambda c:pessoa(c,t,ROLA,(-.8,-.2),'o' if t<tt+.7 else 'ri',-1 if t<tt+.7 else 0,[(-126,80),(-200,60),(-216,-20)],[(126,80),(200,60),(216,-20)]),1420,450,.92),mapa=ME,rim=(255,226,180))
        if t>tt-.1: k=mola(t,tt-.1,12,7); im=cena(im,((lambda c:mapa_terra(c,k)),1010,330-0*k,.98,-.04+.02*math.sin(t*2)))
        if t>ts-.1: im=cola(im,UMA,1010,620,mola(t,ts-.1,14,8),-3)
        if t>ta-.3: im=cola(im,ANO,1010,740,mola(t,ta-.3,14,8),2)
        return fecha(pp(im,t,1740,1000,.44,'reta' if t<tt else 'sorriso','esq'))
    ta_,tu=pal('a3','assobio'),pal('a3','pum'); im=move(SL,(0,0),1.12,960,420); im=cena(im,((lambda c:tocha(c,0,0,t)),110,420,1.),((lambda c:tocha(c,0,0,t,2)),1810,420,1.))
    pu=min(1,max(0,(t-tp+.02)/.52)); h=270*math.sin(math.pi*pu); des=.42*h; fed=t>=tu; d=t-tu
    im=cena(im,((lambda c:trono(c)),330,520,.80),((lambda c:pessoa(c,t,REIM,(.9,-.1 if h>60 else .15),'ri' if fed else 'reta' if t<tp else 'o',0.,so_cima=True)),330,430,.84),mapa=MN)
    G=[((lambda c,k=k,x=x:pessoa(c,t+k,CORTE[k],((-.8 if x>960 else .8),(-.4 if h>60 else .1)),'ri' if fed and k%2 else 'medo' if fed else 'o' if h>60 else 'reta',-1 if fed else 0,None if not(fed and k%2==0) else [(-126,80),(-170,60),(-30,-90)])),x+(26*math.exp(-d*3)*math.sin(d*30) if fed else 0),500,.72) for k,x in enumerate((1330,1530,1730,1870))]
    im=cena(im,*G,mapa=MN); im=solto(im,lambda c:elip(c,960,962,170-h*.30,24-h*.045,(40,16,40,.42),0))
    if t<tp+.5: B1,B2,bo=(BE_CIMA,BD_CIMA,'grita') if h>20 else (None,None,'sorriso')
    elif t<tu-.28: B1,B2,bo=[(-126,80),(-200,190),(-110,230)],[(126,80),(200,190),(110,230)],'assobia' if t>ta_-.08 else 'sorriso'
    else: B1,B2,bo=[(-126,80),(-210,170),(-150,300)],[(126,80),(230,130),(170,220)],('serra' if not fed else 'ri')
    if des>1: im=move(im,(0,des))
    g=0. if t<tu-.28 else -.10*sm(tu-.28,tu-.05,t); am=1-.10*math.exp(-abs(t-tp-.52)*16); s,c=S(); c.translate(960,470-h+des); c.rotate(g); c.scale(.82,.82*am)
    if fed: c.save(); c.translate(130,330); k_=1.5*mola(t,tu,10,6); c.scale(k_,k_); nuvem_pum(c,1.1,t); c.restore()
    pessoa(c,t,ROLA,(.0,-.1) if not fed else (.7,.4),bo,0. if not(tu-.28<t<tu) else 1.,B1,B2,marcha=0.); c.restore() if 0 else None; im=poe(im,ilumina(A(s),MD,(255,236,190),(8,-2),8))
    if ta_-.05<t<tu-.1: im=cena(im,*[((lambda c,k=k:nota(c,((255,206,84),(236,96,128),(90,190,220))[k%3],k)),1100+90*k+120*v,330-60*k-150*v,.9*min(1,v*5)*(1-.6*v)) for k in range(3) for v in[(t-ta_-.06*k)%1.1/1.1] if t>ta_+.12*k])
    if fed: im=cola(im,PUM,1440,190,1.05*mola(t,tu,16,8),-8+5*math.sin(t*40)*math.exp(-d*6)); im=move(im,tremor(t,[(tu,30)]))
    if t<tp-.10: im=clarao(im,t,tp-.22,.10,.5)
    return fecha(pp(im,t,640,1010,.42,'o' if fed else 'reta','dir',30*abs(math.sin(d*9))*math.exp(-d*3) if fed else 0))
PUM=letra('PUM!',fonte(SLAB,200),(214,232,96),16)
# ---- nessa ordem
F_ORD=luzes(960,480,(255,240,190),(250,196,90)); NB=[bolha(k,q,66) for k,q in((1,(214,60,66)),(2,(52,92,150)),(3,(70,140,70)))]
def ordem(t):
    T0=C0['a4']; im=F_ORD.copy()
    for k in range(3):
        a=T0+.02+.20*k; e=mola(t,a,14,8)
        if e<=0: continue
        def med(c,k=k):
            elip(c,0,0,236,236,((255,214,206),(204,226,250),(222,240,190))[k],13); c.save(); c.new_path(); c.arc(0,0,228,0,7); c.clip()
            if k==0: c.save(); c.translate(0,20-34*abs(math.sin(t*7))); c.scale(.52,.52); pessoa(c,t,ROLA,(0,-.3),'grita',0,BE_CIMA,BD_CIMA); c.restore()
            elif k==1: c.save(); c.translate(-40,190); c.scale(.98,.98); rosto(c,t,ROLA,(.7,-.3),'assobia'); c.restore(); [(c.save(),c.translate(96+36*j,-20-70*j-10*math.sin(t*6+j)),c.scale(.62,.62),nota(c,(255,206,84),j),c.restore()) for j in(0,1)]
            else: c.save(); c.translate(-128,30); nuvem_pum(c,1.12,t); c.restore()
            c.restore()
        im=cena(im,(med,370+590*k,470,e*(1+.05*math.exp(-abs(t-a-.2)*9)))); im=cola(im,NB[k],370+590*k-170,270,mola(t,a+.05,15,8),-6)
        if k<2 and t>a+.2: im=solto(im,lambda c:(tubo(c,[(370+590*k+252,470),(370+590*k+318,470)],20,(255,250,236),9),forma(c,[(370+590*k+306,436),(370+590*k+352,470),(370+590*k+306,504)],(255,250,236),9,.02)))
    return fecha(pp(im,t,960,1000 if 0 else 962,.34,'reta','camera'))
# ---- dia de pagamento: tres quadros
PG=[luzes(320,480,mc(q,(255,255,255),.5),q) for q in((150,52,62),(110,70,52),(196,150,40))]
def saco_(c,k=1.): forma(c,[(-70,-30),(-40,-74),(40,-74),(70,-30),(96,60),(60,104),(-60,104),(-96,60)],(226,186,120),10,.15,lambda c:(cor(c,(190,146,86)),c.rectangle(36,-90,90,230),c.fill())); forma(c,[(-40,-70),(-58,-110),(0,-96),(58,-110),(40,-70)],(226,186,120),9,.14); risco(c,[(-44,-68),(0,-60),(44,-68)],13,(170,90,60)); elip(c,0,28,34,34,OURO,8); risco(c,[(0,8),(0,48)],8)
def paga(t):
    T0=C0['a5']; im=np.full((H,W,3),(38,15,20),np.uint8); Q=[pal('a5','pagamento'),pal('a5','e',1) if 0 else pal('a5','pagamento')+.28,pal('a5','tudo',1)]
    MO=[((214,150,110),[(-150,150),(150,150)]),(CF.PF,None),(ROLA['pele'],None)]
    for k in range(3):
        a=T0+.10*k; e=min(1.03,mola(t,a,10,7)); q=Q[k]; tem=t>=q; d=t-q; P=np.zeros((H,W,3),np.uint8); P[:,:640]=PG[k][:,:640]; y0=(1-e)*1100*(1 if k%2 else -1); by=(690 if k!=1 else 640)+20*math.exp(-d*7)*math.sin(d*26)*tem; q_y=mix(-160,by,sm(q-.20,q,t)) if not tem else by; de=10*math.exp(-max(0,d)*7)*tem
        if k==0: L=[((lambda c:IG.cutu(c,t,0.,((-86,248),(86,248)),'sorriso',(0,.5 if tem else -.2))),320,430+de,.92)]
        elif k==1: L=[((lambda c:CF.farejador(c,t,(0,.6 if tem else -.2),'x',.5*tem,'placa')),320,420+de,.86)]
        else: L=[((lambda c:pessoa(c,t,ROLA,(0,.6 if tem else -.2),'ri' if tem else 'sorriso',0,[(-126,80),(-190,210),(-70,262)],[(126,80),(190,210),(70,262)])),320,420+de,.96)]
        P=cena(P,*L); s,c=S(); c.save(); c.translate(320,q_y); c.scale(1.05,1.05); saco_(c); c.restore()
        if tem: [elip(c,320+(j*97%240-120)*(.6+d*2),by-60-(330+j%3*70)*d+900*d*d,20,20,OURO,7) for j in range(7)]
        P=poe(P,A(s)); M=np.float64([[1,0,k*640],[0,1,y0]]); w=cv2.warpAffine(P[:,:640],M,(W,H)); m=cv2.warpAffine(np.full((H,640),255,np.uint8),M,(W,H)); im=np.where(m[...,None]>128,w,im)
    im=solto(im,lambda c:[risco(c,[(x,-10),(x,H+10)],20) for x in(640,1280)])
    if t>Q[2]+.06: im=cola(im,PAGO,960,884,mola(t,Q[2]+.06,16,8),-4)
    return im
PAGO=tag('EMPREGO DE VERDADE',(40,150,90),66)
# ---- agencia
def _agencia():
    s,c=S(); c.set_source(grad(0,0,0,880,(0,(70,140,140)),(1,(48,104,116)))); c.paint(); [ret(c,x,0,46,880,0,(255,255,255,.05),0) for x in range(0,W,120)]; c.rectangle(0,880,W,210); c.set_source(grad(0,880,0,H,(0,(170,112,80)),(1,(110,68,64)))); c.fill(); risco(c,[(-10,880),(W+10,880)],11); [risco(c,[(k*240-20,884),(k*300-220,1084)],6,(130,82,66)) for k in range(9)]
    ret(c,60,250,360,632,10,(96,58,54),13); ret(c,86,276,308,606,6,(140,206,220),0); ret(c,520,60,1360,800,16,(146,94,64),14); ret(c,552,92,1296,736,8,(222,178,120),8); r=np.random.default_rng(4); [elip(c,r.uniform(570,1830),r.uniform(110,812),r.uniform(3,8),r.uniform(2,6),(190,142,90),0) for _ in range(220)]
    a=A(s); s,c=S(); ret(c,24,96,432,124,14,(250,240,214),11); b=A(s); centro(b,letra('EMPREGOS',fonte(SLAB,54),(190,60,60)),240,138); centro(b,letra('DO PASSADO',fonte(SLAB,38),INK),240,192); return poe(a[...,:3].copy(),b)
AG=_agencia()
def _d1(c): c.save(); c.scale(.40,.40); c.translate(0,170); rosto(c,0.,MARY,(.4,.1),'sopra'); c.restore()
def _d2(c): c.save(); c.scale(.40,.40); c.translate(0,190); IG.cutu(c,0.,0.,((-150,150),(120,190)),'sorriso',(-.9,.2)); c.restore()
import palco as PA
def _d3(c): PA.dente(c,0,0,.62,0.,0,0.)
def _d4(c): CF.narigao(c,-64,6,.62,0.,.6)
def _d5(c): c.save(); c.scale(.38,.38); c.translate(0,150); rosto(c,0.,EREM,(0,0),'reta',1.); c.restore()
def _d6(c): c.save(); c.scale(.40,.40); c.translate(0,190); rosto(c,0.,HENR,(0,0),'brava',1.); c.restore()
def _d7(c): c.save(); c.scale(.50,.50); c.translate(-90,10); nuvem_pum(c,1.1,0.); c.restore()
NC={1:'Despertador',2:'Cutucador',3:'Músico',4:'Farejador',5:'Eremita',6:'Banheiro',7:'Pum'}
def _cart(n,des):   # recorta o desenho dentro da moldura do cartao
    def D(c): ret(c,-122,-112,244,196,10,mc(CORES[n],(255,255,255),.62),8); c.save(); c.rectangle(-118,-108,236,188); c.clip(); des(c); c.restore()
    return cartao(n,NC[n],D,CORES[n])
CT={n:_cart(n,d) for n,d in zip(range(1,8),(_d1,_d2,_d3,_d4,_d5,_d6,_d7))}
EXI=carimbo('EXISTIU',(20,130,74),60); SETE=letra('7 VAGAS',fonte(SLAB,170),(255,250,236),16)
def mala(c,q=(150,86,60)): ret(c,-30,-74,60,40,14,None,11); ret(c,-84,-46,168,116,14,q,10); [ret(c,x,-46,20,116,2,mc(q,INK,.3),0) for x in(-56,36)]; ret(c,-14,-4,28,20,4,OURO,6)
POSC=[(740,300,-3),(1050,290,2),(1360,302,-2),(1670,292,3),(890,650,2),(1200,640,-3),(1510,652,2)]
def agencia(t):
    T0=C0['a6']; im=AG.copy(); tv,ts,te=pal('a6','sete'),pal('a6','vagas'),pal('a6','existiram'); ab=sm(T0,T0+.25,t)*(1-sm(T0+1.1,T0+1.5,t))
    s,c=S(); w=mix(308,70,ab); ret(c,86,276,w,606,6,(170,104,76),10); (ret(c,86+w*.18,320,w*.64,220,6,(150,214,226),8),elip(c,86+w*.86,600,14,14,OURO,7)); im=poe(im,A(s))
    for k,(x,y,g) in enumerate(POSC):
        a=mix(T0+.42,tv-.35,k/6.); e=mola(t,a,15,8)
        if e>0: im=cola(im,CT[k+1],x,y,.84*e,g); im=solto(im,lambda c:elip(c,x,y-158,12,12,(214,60,66),6)) if e>.6 else im
    if t>=te-.12:
        for k,(x,y,g) in enumerate(POSC):
            a=te-.12+.075*k
            if t>=a: im=cola(im,EXI,x+6,y+46,(.62 if 0 else .66)*(1+.9*max(0,1-(t-a)/.09)),-14)
        im=move(im,tremor(t,[(te-.12+.075*k,8) for k in range(7)]))
    if tv-.05<t<te-.16: im=cola(im,SETE,1205,470,mola(t,tv-.05,13,8)*(1-sm(te-.30,te-.18,t)),-4)
    an=sm(T0+.15,T0+1.0,t); x=mix(130,330,an); an_=0<an<1; y=1000-(18*abs(math.sin(t*10)) if an_ else 0); im=pp(im,t,x,y,.56,'sorriso' if t>tv else 'reta','dir'); im=cena(im,(lambda c:mala(c),x+128,y-52,.86,.05*math.sin(t*8)*an_)); return fecha(im)
# ---- a regra
def _regra():
    s,c=papel(700,820,PAPEL,3); ret(c,44,44,612,110,10,(214,60,66),10); ret(c,70,190,560,250,8,(226,214,184),9); [ret(c,(300,290,240)[k],506+k*92,(300,240,320)[k],34,8,(222,208,176),0) for k in range(3)]; a=A(s); centro(a,letra('?',fonte(SLAB,190),(150,130,110)),350,312); [esq(a,letra(x,mont(900,44),(52,92,150)),70,523+k*92) for k,x in enumerate(('HORÁRIO','SALÁRIO','RISCO'))]; centro(a,letra('PRECISA-SE',fonte(SLAB,72),(255,250,236)),350,98); return a
RG=_regra(); F_RG=luzes(960,540,(210,238,236),(70,160,160)); NQ=[bolha(k,CORES[k],78) for k in range(1,8)]; GUA=letra('GUARDA O SEU NÚMERO',mont(900,84),(255,214,74),13)
def regra(t):
    T0=C0['a7']; im=F_RG.copy(); tv,tg,tn,tp=pal('a7','você'),pal('a7','guarda'),pal('a7','número'),pal('a7','fim')
    if t<tg-.14:
        im=cola(im,RG,620,500,.98*mola(t,T0+.02,10,8),-4); u=lin(tv,tv+.1,t)
        im=cola(im,SIM,1350,330,1.2*mola(t,tv-.1,14,8)*(1+.06*max(0,math.sin(t*9))),-3); im=cola(im,NAO,1350,560,1.2*mola(t,tv+.14,14,8)*(1+.06*max(0,-math.sin(t*9))),3); return fecha(pp(im,t,1350,985,.52,'reta' if t<tv else 'sorriso','esq' if t<tv else 'camera'))
    im=clarao(im,t,tg-.14,.1,.5); r=int(max(0,(t-tn+.05)*7)); esc=4
    for k in range(7):
        a=tg-.10+.05*k; e=mola(t,a,15,8); al=t>tn+.35 and k==esc; pula=16*max(0,math.sin((t-a)*7-k*.5))*(t<tn+.35); x=330+k*210; im=cola(im,NQ[k],x,300-pula-(60*sm(tn+.35,tn+.55,t) if al else 0),e*(1.35 if al else (1.-.18*sm(tn+.35,tn+.55,t))),4*math.sin(k*2.)) if e>0 else im
    if t>tn-.1: im=cola(im,GUA,960,520,mola(t,tn-.1,13,8),-2)
    z=1+.5*sm(tp-.15,tp+.25,t); im=pp(im,t,960,1000+330*(z-1),.60*z,'sorriso' if t<tp else 'reta','cima' if t<tp-.1 else 'camera',0); return fecha(im)
# ---- porta entre vagas (serve para todas)
_pc={}
def folha_porta(n):
    if n not in _pc:
        q=mc(CORES[n],(60,30,40),.25); s,c=S(980,H); ret(c,-30,-30,1000,H+60,0,q,14); [(ret(c,120,y,720,400,14,mc(q,INK,.18),11),ret(c,160,y+40,640,320,10,mc(q,(255,255,255),.10),8)) for y in(80,590)]; [risco(c,[(960,y),(960,y+30)],10,INK) for y in(-10,)]; elip(c,890,540,34,34,OURO,10); elip(c,882,532,10,8,(255,246,200),0); _pc[n]=A(s)
    return _pc[n]
def portas(im,n,k,t,LOC=None):   # k 0 aberta, 1 fechada
    if k<=0: return im
    f=folha_porta(n); x=int(980*k); im=im.copy(); 
    if x>0: e=f[:,980-x:]; im[:,:min(x,W)]=poe(np.ascontiguousarray(im[:,:min(x,W)]),np.ascontiguousarray(e[:,:min(x,W)])); d=f[:,::-1][:,:x]; im[:,W-x:]=poe(np.ascontiguousarray(im[:,W-x:]),np.ascontiguousarray(d))
    return im
def passagem(t,f,a,n,antes,depois,LOC,num):   # fecha no instante f, abre em a; o numero pula de novo quando a voz diz (num)
    if t<f-.30: return antes(t)
    if t>a+.30: return depois(t)
    k=sm(f-.30,f,t)*(1-sm(a,a+.30,t)); im=portas((antes if t<f+.1 else depois)(t),n,k,t)
    if t>=f: s_=1-sm(a-.10,a+.02,t); im=cola(im,BO[n],960,420,(1.75*mola(t,f+.02,13,8)+.35*math.exp(-abs(t-num)*10))*s_,0); im=cola(im,_loc(LOC),960,700,mola(t,f+.16,13,8)*s_,0)
    return move(im,tremor(t,[(f,22)]))
_lo={}
def _loc(L):
    if L not in _lo: _lo[L]=tag(L,(250,240,214),58,INK)
    return _lo[L]
def abre(t):
    if t<C0['a2']: return igreja(t)
    if t<C0['a3']: return corta(rua(t),t,C0['a2'])
    if t<C0['a4']: return corta(salao(t),t,C0['a3'])
    if t<C0['a5']: return corta(ordem(t),t,C0['a4'])
    if t<C0['a6']: return paga(t)
    if t<C0['a7']: return corta(agencia(t),t,C0['a6'])
    return corta(regra(t),t,C0['a7'])
if __name__=='__main__': linha(lambda t:legenda(abre(t),t))
