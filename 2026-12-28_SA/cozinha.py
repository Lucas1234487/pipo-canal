# a cozinha de madrugada: so a luz da geladeira e a do corredor
from tracos import *
def _parede():
    s,c=S(); c.set_source(grad(0,0,W,0,(0,(74,132,160)),(.3,(44,78,122)),(.62,(30,42,88)),(1,(34,36,80)))); c.paint(); cor(c,(16,22,58),.55); c.set_line_width(5)
    for y in range(-20,H,108): c.move_to(0,y); c.line_to(W,y); c.stroke()
    for k,y in enumerate(range(-20,H,108)):
        for x in range(-54 if k%2 else 0,W+60,108): c.move_to(x,y); c.line_to(x,y+108); c.stroke()
    for k,y in enumerate(range(-20,H,108)):
        for x in range(-54 if k%2 else 0,W+60,108):
            if (x//54+k*3)%5==0: flor(c,x+54,y+54,17,(110,170,190,.5),(200,230,235,.5))
    # relogio 3h
    elip(c,455,560,78,78,(236,226,206),11); [risco(c,[(455+math.sin(a)*58,560-math.cos(a)*58),(455+math.sin(a)*66,560-math.cos(a)*66)],7) for a in np.arange(12)*math.pi/6]; risco(c,[(455,560),(497,560)],11); risco(c,[(455,560),(455,504)],8); elip(c,455,560,8,8,(238,58,66),4)
    return A(s)
def _porta():
    s,c=S(); ret(c,566,452,470,1200,10,(88,62,108),11); ret(c,604,490,394,1200,6,grad(0,490,0,1500,(0,(255,226,150)),(.5,(255,186,96)),(1,(240,130,74))),10); ret(c,640,560,92,120,6,(226,150,84),7); elip(c,686,614,24,30,(190,110,70),5); return A(s)
def _geladeira():
    s,c=S(); ret(c,-60,500,284,1300,34,(226,240,246),11); ret(c,-60,566,240,1200,14,grad(0,0,190,0,(0,(255,255,255)),(1,(196,238,250))),8)
    for y in(800,1030,1260): risco(c,[(-20,y),(176,y)],9,(120,170,190)); risco(c,[(-20,y+9),(176,y+9)],4,(255,255,255))
    for k in range(3): elip(c,34+k*52,770,24,29,(255,238,214),6)
    ret(c,14,910,142,116,16,(248,214,96),8); ret(c,4,892,162,28,10,(236,70,90),7); ret(c,34,946,102,40,4,(255,255,255),5); c.select_font_face('Montserrat',0,1); c.set_font_size(23); cor(c,INK); c.move_to(42,975); c.show_text('FEIJÃO')
    ret(c,30,1100,60,154,14,(255,255,255),7); ret(c,102,1140,56,114,12,(146,206,120),7); elip(c,60,1330,50,46,(255,170,50),8); elip(c,130,1346,40,40,(230,70,70),8)
    # pinguim
    forma(c,[(60,498),(56,420),(84,366),(118,352),(152,366),(180,420),(176,498)],(34,34,56),9); forma(c,[(82,496),(80,436),(100,404),(118,416),(136,404),(156,436),(154,496)],(255,255,255),0); forma(c,[(104,418),(118,410),(132,418),(118,438)],(255,170,40),6); return A(s)
def _luz(q):   # soma: cone frio da geladeira (0) e quente do corredor (1)
    s,c=S(); c.set_source(rgrad(80,980,900,(0,(150,226,255,.42)),(.45,(90,170,230,.17)),(1,(40,90,190,0))) if q==0 else rgrad(790,980,640,(0,(255,170,80,.34)),(1,(255,120,60,0)))); c.paint(); return A(s)[...,:3]
def _mesa():
    q=np.zeros((880,1080,3),np.uint8); q[:]=(214,206,226)
    for y in range(0,880,110):
        for x in range(0,1080,120):
            k=(x//120+y//110)%2; q[y:y+110,x:x+120]=(88,58,206) if k else (212,206,230)
    P=cv2.getPerspectiveTransform(np.float32([[0,0],[1080,0],[1080,880],[0,880]]),np.float32([[90,1492],[990,1492],[1560,1990],[-480,1990]])); im=cv2.warpPerspective(q,P,(W,H),flags=cv2.INTER_AREA); m=cv2.warpPerspective(np.full((880,1080),255,np.uint8),P,(W,H)); g=np.linspace(1.,.55,W)[None,:,None]; im=(im*g*np.array([1.,.86,.80])).astype(np.uint8); im=cv2.multiply(im,cv2.cvtColor(m,cv2.COLOR_GRAY2BGR),scale=1/255.); l=np.dstack([im,m]).copy()
    s,c=S(); risco(c,[(80,1492),(1000,1492)],16)
    # caixa de leite, manga cortada, manga inteira
    ret(c,868,1310,150,300,10,(250,250,255),10); forma(c,[(868,1316),(890,1256),(996,1256),(1018,1316)],(226,232,244),10,.02); ret(c,884,1226,118,34,6,(74,142,226),8); c.rectangle(873,1392,140,92); cor(c,(74,142,226)); c.fill(); c.select_font_face('Montserrat',0,1); c.set_font_size(44); cor(c,(255,255,255)); c.move_to(880,1454); c.show_text('LEITE')
    forma(c,[(64,1640),(90,1560),(180,1524),(272,1556),(300,1636),(186,1684)],(242,130,40),10); forma(c,[(80,1624),(106,1566),(180,1540),(256,1564),(284,1622),(184,1656)],(255,190,56),0); [risco(c,[(110+k*36,1560),(94+k*44,1646)],6,(226,132,30)) for k in range(5)]; [risco(c,[(96,1578+k*24),(180,1600+k*22),(270,1576+k*24)],6,(226,132,30)) for k in range(3)]
    return poe_l(l,A(s))
def poe_l(b,l): a=cv2.merge([255-l[...,3]]*4); return cv2.add(cv2.multiply(b,a,scale=1/255.),l)
def _manga():
    s,c=S(); forma(c,[(560,1604),(556,1530),(620,1464),(706,1470),(752,1530),(734,1612),(650,1652)],grad(560,1480,750,1640,(0,(255,206,70)),(.5,(250,138,44)),(1,(214,60,62))),10,.17,lambda c:(cor(c,(120,176,70),.8),c.new_path(),c.arc(600,1650,64,0,7),c.fill(),cor(c,(255,240,170),.8),c.new_path(),c.arc(620,1510,20,0,7),c.fill())); risco(c,[(676,1468),(684,1442)],11,(96,66,40)); forma(c,[(684,1448),(742,1420),(780,1444),(728,1470)],(90,170,80),8); return A(s)
PAREDE,PORTA,GELA,LUZ,LUZQ,MESA,MANGA=_parede(),_porta(),_geladeira(),_luz(0),_luz(1),_mesa(),_manga()
_x=np.linspace(0,1,W)[None,:,None]; _m=lambda a,b,c,p=.5:np.broadcast_to(np.where(_x<p,np.array(a)+(np.array(b)-np.array(a))*_x/p,np.array(b)+(np.array(c)-np.array(b))*(_x-p)/(1-p)),(H,W,3)).astype(np.uint8).copy()
MAPA_F=_m((255,255,250),(236,206,196),(150,110,120)); MAPA_P=_m((196,150,160),(190,146,162),(196,156,176))   # BGR: frente e porta
VINH=(np.clip(1.12-((np.arange(W)[None]-540)**2/1300**2+(np.arange(H)[:,None]-1000)**2/1500**2),.35,1)*255).astype(np.uint8); VINH=cv2.merge([VINH]*3)
def camada(f,x,y,e,*a,**k): s,c=S(); c.translate(x,y); c.scale(e,e); f(c,*a,**k); return A(s)
def cozinha(t,frente,porta,C=(540,960,1.,0),mexe=0.,extra=None,cinza=0.,pip=None,lente=None,corredor=1.,tras=None,treme=(0,0)):
    """frente e porta = camadas; C = camera; mexe = deslocamento lateral por profundidade; extra = camada na frente de tudo (chinelo); lente = brilho somado; corredor = luz da porta"""
    cx,cy,z,r=C; M=lambda f:cam(cx,cy,1+(z-1)*f,r*f,(mexe+treme[0])*f,treme[1]*f)
    im=np.zeros((H,W,3),np.uint8); im=poe(im,PAREDE,M(.5)); im=cv2.add(im,LUZ); pt=PORTA if corredor>=1 else np.dstack([cv2.convertScaleAbs(PORTA[...,:3],alpha=.10+.9*corredor),PORTA[...,3]]); im=poe(im,pt,M(.62))
    if corredor>.02: im=cv2.add(im,LUZQ if corredor>=1 else cv2.convertScaleAbs(LUZQ,alpha=corredor))
    if porta is not None: im=poe(im,ilumina(porta,MAPA_P,(255,196,110),(-9,-4),9),M(.7))
    if lente is not None: im=cv2.add(im,cv2.warpAffine(lente,M(.7),(W,H))[...,:3])
    im=poe(im,GELA,M(.8)); im=poe(im,ilumina(frente,MAPA_F,(200,244,255),(15,2),10),M(1.)); im=poe(im,MESA,M(1.18)); im=poe(im,MANGA,M(1.24)); im=cv2.multiply(im,VINH,scale=1/255.)
    if cinza: g=cv2.cvtColor(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); g=cv2.multiply(g,np.full_like(g,(255,206,160)),scale=1/255.); im=cv2.addWeighted(im,1-cinza,g,cinza,0)
    if tras is not None: im=poe(im,tras,M(1.1))
    if extra is not None: im=poe(im,extra,M(1.3))
    if pip: p=im[...,::-1].copy(); [pipo(p,**q) for q in(pip if isinstance(pip,list) else [pip])]; im=p[...,::-1].copy()
    return im
