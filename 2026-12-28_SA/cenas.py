# delegacia da cozinha (suspeitos) e cordel (o boato)
from cozinha import *
FT='/usr/share/fonts/truetype/google-fonts/ofl'
def mont(w,z,_c={}):
    k=(w,z)
    if k not in _c: f=ImageFont.truetype(FT+'/montserrat/Montserrat[wght].ttf',z); f.set_variation_by_axes([w]); _c[k]=f
    return _c[k]
def letra(t,f,q,b=0,qb=INK,esp=0):   # texto -> BGRA multiplicado
    w=int(f.getlength(t))+2*b+16; a,d=f.getmetrics(); im=Image.new('RGBA',(w,a+d+2*b+8),(0,0,0,0)); ImageDraw.Draw(im).text((b+8,b+4),t,font=f,fill=q+(255,),stroke_width=b,stroke_fill=qb+(255,)); x=np.array(im).astype(np.uint16); x[...,:3]=x[...,:3]*x[...,3:]//255; return x[...,[2,1,0,3]].astype(np.uint8)
def cola(im,l,x,y,e=1.,g=0.):   # sprite centrado
    h,w=l.shape[:2]; R_=int(math.hypot(w,h)*e/2)+3; x0,y0,x1,y1=max(0,int(x)-R_),max(0,int(y)-R_),min(W,int(x)+R_),min(H,int(y)+R_)
    if x1-x0<2 or y1-y0<2 or e<.02: return im
    M=cv2.getRotationMatrix2D((w/2,h/2),-g,e); M[0,2]+=x-x0-w/2; M[1,2]+=y-y0-h/2; q=cv2.warpAffine(l,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if e<.7 else cv2.INTER_LINEAR); v=im[y0:y1,x0:x1]; a=cv2.cvtColor(255-q[...,3],cv2.COLOR_GRAY2BGR); v[:]=cv2.add(cv2.multiply(v,a,scale=1/255.),q[...,:3]); return im
def carimbo(t,q,z=96):
    l=letra(t,mont(900,z),q); h,w=l.shape[:2]; s,c=S(w+70,h+44); ret(c,12,12,w+46,h+20,16,None,0); c.new_path(); c.set_line_width(11); cor(c,q); c.rectangle(14,14,w+42,h+16); c.stroke(); a=A(s); a[22:22+h,35:35+w]=cv2.max(a[22:22+h,35:35+w],l); n=cv2.resize(np.random.default_rng(3).integers(0,255,(a.shape[0]//5+1,a.shape[1]//5+1)).astype(np.uint8),(a.shape[1],a.shape[0])); return cv2.multiply(a,cv2.merge([np.where(n<34,70,255).astype(np.uint8)]*4),scale=1/255.)
INOC,NADA=carimbo('INOCENTE',(20,150,84),84),carimbo('NÃO ACHAMOS',(206,34,44),82)
# ---------- delegacia
def _sala():
    s,c=S(); c.set_source(grad(0,0,0,H,(0,(198,210,214)),(1,(150,166,178)))); c.paint(); c.select_font_face('Montserrat',0,1)
    for k in range(9):
        y=560+k*112; cor(c,(96,112,130) if k%2==0 else (138,154,168)); c.set_line_width(9 if k%2==0 else 5); c.move_to(0,y); c.line_to(W,y); c.stroke()
        if k%2==0: ret(c,30,y-32,132,64,12,(232,238,240),6); c.set_font_size(34); cor(c,INK); c.move_to(44,y+12); c.show_text(f'{25-k//2*5} cm')
    c.rectangle(0,1500,W,500); c.set_source(grad(0,1500,0,1920,(0,(92,84,120)),(1,(52,46,84)))); c.fill(); risco(c,[(0,1500),(W,1500)],12); ret(c,150,228,780,150,18,(36,54,110),11); c.set_font_size(37); cor(c,(255,214,90)); c.move_to(424,280); c.show_text('DELEGACIA'); c.set_font_size(66); cor(c,(255,255,255)); q=c.text_extents('DA COZINHA'); c.move_to(540-q.width/2,350); c.show_text('DA COZINHA')
    for x in(182,898): elip(c,x,303,10,10,(200,206,220),5)
    return A(s)[...,:3]
SALA=_sala()
def placa(c,x,y,t,g=0,w=232): c.save(); c.translate(x,y); c.rotate(g); ret(c,-w/2,-46,w,92,8,(28,26,40),9); c.select_font_face('Montserrat',0,1); c.set_font_size(52 if len(t)>1 else 70); q=c.text_extents(t); cor(c,(255,255,255)); c.move_to(-q.width/2-q.x_bearing,18 if len(t)>1 else 26); c.show_text(t); c.restore()
def pernas(c,dx,y0,y1,q=INK):
    for s in(-1,1): tubo(c,[(s*dx,y0),(s*dx*1.05,y1)],13,q,3); elip(c,s*dx*1.05+s*16,y1+8,40,21,(238,58,66),8)
def manga_p(c,t,medo=1.,feliz=0.,lx=0.,ly=0.):
    b=math.sin(t*(34 if medo>.5 else 5))*(4*medo); pernas(c,56,190,338); c.save(); c.translate(b,abs(math.sin(t*6))*-14*feliz); P=[(6,-232),(104,-196),(168,-96),(172,34),(120,156),(8,208),(-112,178),(-174,62),(-162,-82),(-92,-192)]
    forma(c,P,grad(-150,-200,150,200,(0,(255,214,76)),(.5,(252,146,44)),(1,(212,58,64))),11,.17,lambda c:(cor(c,(120,178,74),.85),c.new_path(),c.arc(-96,190,96,0,7),c.fill(),cor(c,(255,246,190),.8),c.new_path(),c.arc(-92,-128,26,0,7),c.fill())); risco(c,[(8,-226),(18,-268)],15,(96,66,40)); forma(c,[(14,-262),(80,-316),(146,-296),(86,-244)],(94,176,84),9)
    for s in(-1,1):
        if feliz>.5: risco(c,[(s*60-40,-34),(s*60,-74),(s*60+40,-34)],13)
        else: olho(c,s*60,-46,50,60,lx,ly,15)
        risco(c,[(s*104,-122),(s*62,-136-10*feliz),(s*24,-116-26*medo)],16,(120,52,30))
    if feliz>.5: forma(c,[(-46,30),(0,38),(46,30),(30,72),(0,84),(-30,72)],(120,20,48),8)
    else: risco(c,[(-40,46),(-20,34),(0,48),(20,34),(40,46)],10)
    if medo>.3:
        for x,y,a in((-190,-150,0),(196,-170,.5)): u=(t*1.1+a)%1; elip(c,x,y+66*u,12,18,(150,226,255),6)
    for s in(-1,1): tubo(c,[(s*166,20),(s*196,100),(s*122,156)],15,INK,2)
    placa(c,0,152,'MANGA',.03*math.sin(t*3)); [elip(c,s*122,154,23,23,(255,255,255),8) for s in(-1,1)]; c.restore()
def leite_p(c,t,pego=0.,lx=0.):
    pernas(c,64,196,338); c.save(); c.translate(math.sin(t*40)*5*pego,0); ret(c,-132,-260,264,466,10,grad(-132,0,132,0,(0,(255,255,255)),(.7,(240,244,252)),(1,(190,202,224))),11); forma(c,[(-132,-254),(-92,-372),(92,-372),(132,-254)],grad(-132,0,132,0,(0,(240,244,252)),(1,(190,202,224))),11,.02); ret(c,-104,-430,208,66,8,(74,142,226),10); c.rectangle(-126,-250,252,40); cor(c,(74,142,226)); c.fill()
    for s in(-1,1):
        olho(c,s*56,-112,46,54,lx if pego<.5 else 0,0,20 if pego<.5 else 11)
        if pego<.5: forma(c,[(s*56-52,-172),(s*56+52,-172),(s*56+50,-116),(s*56-50,-116)],(226,232,246),8,.05); risco(c,[(s*100,-196),(s*20,-190)],14,(60,90,160))
        else: risco(c,[(s*104,-186),(s*20,-214)],14,(60,90,160))
    if pego<.5: elip(c,14,-20,17,21,(120,20,48),8); [elip(c,150+k*46+math.sin(t*4+k)*8,-60-k*58-(t*60%40),13,10,INK,0) or risco(c,[(162+k*46+math.sin(t*4+k)*8,-62-k*58-(t*60%40)),(162+k*46+math.sin(t*4+k)*8,-104-k*58-(t*60%40))],6) for k in range(2)]
    else: ret(c,-50,-46,100,42,14,(255,255,255),9); [risco(c,[(u,-40),(u,-10)],5) for u in(-25,0,25)]
    for s in(-1,1): tubo(c,[(s*128,0),(s*180,90),(s*120,134)],15,INK,2)
    placa(c,0,130,'LEITE',-.03*math.sin(t*3)); [elip(c,s*120,132,23,23,(255,255,255),8) for s in(-1,1)]; c.restore()
def vulto(c,t):   # quem inventou?
    forma(c,[(-250,420),(-226,120),(-130,10),(130,10),(226,120),(250,420)],INK,0,.12); elip(c,0,-110,112,130,INK,0); elip(c,0,-196,250,46,INK,0); ret(c,-118,-360,236,170,46,INK,0); tubo(c,[(-150,60),(-226,230),(-110,262)],56,INK,0); tubo(c,[(150,60),(226,230),(110,262)],56,INK,0); placa(c,0,262,'?',.04*math.sin(t*4),190); [elip(c,s*98,262,26,26,INK,0) for s in(-1,1)]
    for s in(-1,1): elip(c,s*44,-118,17,12,(255,244,214),0)
def delegacia(t):
    q3=sm(13.2,13.75,t); acusa=t>=11.5; u=sm(10.4,10.55,t); vai=.5+.5*math.sin((t-10.4)*11) if t<11.42 else 1.; x1,x2=300-110*q3,792+96*q3
    L=camada(lambda c:(c.save(),c.translate(x1,1142),manga_p(c,t,0. if t>12.45 else 1.,1. if 12.45<t<13.2 else 0.,.8 if t<13.2 else .9,0),c.restore(),c.save(),c.translate(x2,1142),leite_p(c,t,1. if 11.5<=t<13.2 else 0.,-.7),c.restore()),0,0,1.)
    im=poe(SALA.copy(),L)
    if q3>0: im=poe(im,camada(vulto,540,1012+640*(1-mola(t,13.3,9,7)),1.,t))
    if t>12.45: k=1+1.1*math.exp(-(t-12.45)*16); im=cola(im,INOC,x1+44,980,k*.78,-10)
    if 11.62<t<13.15: e=mola(t,11.62,15,9); im=cola(im,ETQ,724,636,e,2)
    if 8.62<t<10.3: e=mola(t,8.62,15,9)*(1-sm(10.15,10.3,t)); im=cola(im,PODE,540,640,e,-3)
    # luz de holofote
    m=np.full((480,270),92,np.uint8); C_=[]
    if t<10.4: C_=[(300,1.),(792,1.)]
    elif t<12.35: C_=[(300+492*vai,1.)]
    elif t<13.2: C_=[(300,1.),(792,1.)]
    else: C_=[(792-252*sm(13.2,13.5,t),1.)]
    for x,_ in C_: cv2.ellipse(m,(int(x/4),278),(72,122),0,0,360,255,-1,cv2.LINE_AA); cv2.fillPoly(m,[np.int32([[int(x/4)-14,-10],[int(x/4)+14,-10],[int(x/4)+62,250],[int(x/4)-62,250]])],206,cv2.LINE_AA)
    cv2.rectangle(m,(30,50),(240,100),225,-1); m=cv2.resize(cv2.GaussianBlur(m,(13,13),0),(W,H)); q=cv2.merge([cv2.add(cv2.convertScaleAbs(m,alpha=.9),24),m,m]); im=cv2.multiply(im,q,scale=1/255.)
    if 9.6<t<10.4 and int(t*8)%2: im=cv2.add(im,np.full_like(im,(0,0,60)))
    z=1+.05*sm(7.4,13,t); 
    if t>14.45: d=sm(14.45,14.98,t); z=1+26*d**3; return cv2.warpAffine(im,cam(540,1010,z,0),(W,H),borderValue=INK[::-1])
    r=mola(t,7.4,14,9); return cv2.warpAffine(im,cam(540,960,z*(1.14-.14*r),0),(W,H))
def etiqueta(t,q,f=(255,255,255),z=44):
    l=letra(t,mont(800,z),q); h,w=l.shape[:2]; s,c=S(w+48,h+30); ret(c,8,8,w+32,h+14,16,f,8); a=A(s); return poe_l(a,np.pad(l,((15,a.shape[0]-h-15),(24,a.shape[1]-w-24),(0,0))))
ETQ,PODE=etiqueta('só pra quem não tolera',INK,(255,226,120),42),etiqueta('Quem tolera leite: tudo bem',(14,110,64),(232,255,238),46)
# ---------- cordel
TI=(30,20,26); rg=np.random.default_rng(8); GR=cv2.GaussianBlur(rg.normal(0,1,(1160,800)).astype(np.float32),(0,0),1.3); GR/=GR.std(); GR2=cv2.GaussianBlur(rg.normal(0,1,(1160,800)).astype(np.float32),(0,0),22); GR2/=GR2.std()
FA=next(p for p in(FT+'/alfaslabone/AlfaSlabOne-Regular.ttf',FT+'/bevan/Bevan-Regular.ttf',FT+'/rubikmonoone/RubikMonoOne-Regular.ttf',FT+'/archivoblack/ArchivoBlack-Regular.ttf') if os.path.exists(p))
def folheto(papel,tit,des,des2=None):
    s,c=S(800,1160); P=[(24+rg.uniform(-4,4),26),(776+rg.uniform(-4,4),22),(780,1138+rg.uniform(-5,5)),(20,1134)]; forma(c,P,papel,0,.01); base=A(s).astype(np.float32); base[...,:3]*=np.clip(1+GR2[...,None]*.035+GR[...,None]*.012,0,1.15); base=np.clip(base,0,255).astype(np.uint8); O=[]
    for d in(des,des2):
        if d is None: O.append(None); continue
        s,c=S(800,1160); cor(c,TI); c.set_line_width(9); c.rectangle(50,52,700,1056); c.stroke(); c.set_line_width(4); c.rectangle(66,68,668,1024); c.stroke(); f=ImageFont.truetype(FA,10); z=int(10*600/max(1,f.getlength(tit))); z=min(z,132); d(c); a=A(s); l=letra(tit,ImageFont.truetype(FA,z),TI); y0=92+(150-l.shape[0])//2; x0=400-l.shape[1]//2; a[y0:y0+l.shape[0],x0:x0+l.shape[1]]=cv2.max(a[y0:y0+l.shape[0],x0:x0+l.shape[1]],l)
        falha=np.where(GR+GR2*.55>1.75,.12,1.)[...,None]; a=(a*falha).astype(np.uint8); O.append(poe_l(base,a))
    return O
def risca(c,P,l): c.set_operator(cairo.OPERATOR_DEST_OUT); risco(c,P,l,(0,0,0)); c.set_operator(cairo.OPERATOR_OVER)
def fura(c,f): c.set_operator(cairo.OPERATOR_DEST_OUT); f(); c.set_operator(cairo.OPERATOR_OVER)
def raios(c,x,y,r0,n=34):
    c.save(); c.rectangle(70,262,660,826); c.clip()
    for k in range(n): a=k*2*math.pi/n; c.new_path(); c.move_to(x+math.cos(a-.03)*r0,y+math.sin(a-.03)*r0); c.line_to(x+math.cos(a-.045)*1200,y+math.sin(a-.045)*1200); c.line_to(x+math.cos(a+.045)*1200,y+math.sin(a+.045)*1200); c.close_path(); cor(c,TI); c.fill()
    c.restore()
def chapeu(c,x,y,e=1.): elip(c,x,y,232*e,40*e,TI,0); ret(c,x-104*e,y-150*e,208*e,152*e,44*e,TI,0); risca(c,[(x-100*e,y-34*e),(x,y-26*e),(x+100*e,y-34*e)],15*e)
def jarro(c,x,y,e=1.,cad=True):
    fura(c,lambda:forma(c,[(x-104*e,y+4),(x-112*e,y-190*e),(x-58*e,y-256*e),(x-62*e,y-312*e),(x+62*e,y-312*e),(x+58*e,y-256*e),(x+112*e,y-190*e),(x+104*e,y+4)],(0,0,0),22*e,.1)); suave(c,[(x-104*e,y),(x-112*e,y-190*e),(x-58*e,y-256*e),(x-62*e,y-312*e),(x+62*e,y-312*e),(x+58*e,y-256*e),(x+112*e,y-190*e),(x+104*e,y)],True,.1); cor(c,TI); c.set_line_width(13*e); c.stroke()
    for k in range(5): risco(c,[(x+(40+k*13)*e,y-(180-k*8)*e),(x+(42+k*12)*e,y-14*e)],5*e,TI)
    f=ImageFont.truetype(FA,int(50*e)); c.set_font_face(cairo.ToyFontFace('Montserrat',0,1)); c.set_font_size(46*e); cor(c,TI); q=c.text_extents('LEITE'); c.move_to(x-q.width/2-14*e,y-184*e); c.show_text('LEITE')
    if cad: elip(c,x-10*e,y-104*e,24*e,28*e,None,0); c.new_path(); c.arc(x-10*e,y-108*e,24*e,math.pi,0); cor(c,TI); c.set_line_width(11*e); c.stroke(); ret(c,x-46*e,y-108*e,72*e,62*e,9*e,TI,0); fura(c,lambda:elip(c,x-10*e,y-82*e,8*e,8*e,(0,0,0),0)); risca(c,[(x-10*e,y-80*e),(x-10*e,y-62*e)],6*e)
def des_senhor(c):
    raios(c,400,640,250); fura(c,lambda:(elip(c,400,560,150,170,(0,0,0),0),elip(c,400,470,262,66,(0,0,0),0),forma(c,[(120,1100),(170,760),(300,660),(500,660),(630,760),(680,1100)],(0,0,0),18,.1)))
    c.save(); c.rectangle(70,262,660,826); c.clip(); forma(c,[(130,1110),(180,770),(306,676),(494,676),(620,770),(670,1110)],TI,0,.1); [risca(c,[(180+k*26,820+k*4),(160+k*28,1090)],5) for k in range(3)]; [risca(c,[(620-k*26,820+k*4),(640-k*28,1090)],5) for k in range(3)]; elip(c,400,588,112,122,TI,0); chapeu(c,400,486,1.06)
    for s in(-1,1): fura(c,lambda:elip(c,400+s*44,566,27,15,(0,0,0),0)); elip(c,400+s*44,567,10,10,TI,0); risca(c,[(400+s*78,528),(400+s*22,542)],9)
    risca(c,[(396,574),(384,610),(404,614)],7); fura(c,lambda:forma(c,[(400,626),(330,620),(286,650),(340,664),(400,646),(460,664),(514,650),(470,620)],(0,0,0),0)); [risco(c,[(400+s*(20+k*20),632),(400+s*(26+k*20),652)],5,TI) for k in range(4) for s in(-1,1)]; risca(c,[(372,684),(428,684)],7); jarro(c,400,1080,1.08)
    for s in(-1,1): risca(c,[(400+s*190,850),(400+s*214,960),(400+s*96,1012)],84); risco(c,[(400+s*190,850),(400+s*214,960),(400+s*96,1012)],62,TI); [risca(c,[(400+s*(110-k*2),992+k*16),(400+s*(82-k*2),994+k*16)],5) for k in range(3)]
    c.restore()
MGL=(244,136,36)
def mg(c,x,y,r,g=0.): c.save(); c.translate(x,y); c.rotate(g); fura(c,lambda:elip(c,0,0,r*1.22,r*1.42,(0,0,0),0)); elip(c,0,0,r*.95,r*1.16,MGL,0); elip(c,0,0,r*.95,r*1.16,None,0); c.new_path(); c.save(); c.scale(r*.95,r*1.16); c.arc(0,0,1,0,7); c.restore(); cor(c,TI); c.set_line_width(7); c.stroke(); risco(c,[(0,-r*1.1),(3,-r*1.5)],7,TI); risco(c,[(r*.4,-r*.5),(r*.5,r*.3)],5,TI); c.restore()
def des_mangueira(c,k=0):
    c.save(); c.rectangle(70,262,660,826); c.clip(); [risco(c,[(80,980+q*22),(720,980+q*22+8*math.sin(q))],5,TI) for q in range(6)]; forma(c,[(340,1010),(366,820),(330,700),(470,700),(436,820),(470,1010),(560,1040),(250,1040)],TI,0,.12); [risca(c,[(372+q*22,760),(368+q*24,880),(356+q*30,1010)],5) for q in range(4)]
    for x,y,r in((400,470,170),(230,520,130),(570,520,130),(300,640,120),(500,640,120),(400,620,140),(200,620,90),(600,620,90)): elip(c,x,y,r,r,TI,0)
    r2=np.random.default_rng(4)
    for _ in range(96): x,y=r2.uniform(130,670),r2.uniform(330,720); a=r2.uniform(0,3.1); risca(c,[(x,y),(x+math.cos(a)*15,y+math.sin(a)*15),(x+math.cos(a)*34,y+math.sin(a)*22)],8)
    for x,y,g in((220,560,.2),(330,470,-.2),(450,560,.1),(570,500,.25),(620,610,-.1),(300,690,0),(510,690,.1),(400,400,-.1)): mg(c,x,y,33,g)
    for x,y,g in((170,1030,1.2),(250,1060,.4),(330,1036,-1.),(520,1062,.9),(600,1030,-.5),(664,1066,1.4),(430,1070,.2)): mg(c,x,y,35,g)
    mg(c,150,840 if k else 780,33,.3+.5*k); mg(c,642,790 if k else 890,33,-.4*k); c.restore()
def perfil(c,x,y,s,fala=0,lenco=False):   # cabeca de lado olhando para s
    P=[(-70,-150),(10,-172),(76,-140),(92,-70),(86,-44),(126,8),(92,24),(98,50),(78+fala*8,60),(98,84+fala*16),(84,120+fala*20),(30,146+fala*10),(-20,130),(-40,220),(-160,230),(-150,60),(-130,-60)]; P=[(x+a*s,y+b) for a,b in P]; fura(c,lambda:forma(c,P,(0,0,0),16)); forma(c,P,TI,0); fura(c,lambda:elip(c,x+s*46,y-34,22,13,(0,0,0),0)); elip(c,x+s*52,y-34,9,9,TI,0); risca(c,[(x+s*18,y-72),(x+s*66,y-66)],8); risca(c,[(x+s*(-50),y-20),(x+s*(-74),y+4),(x+s*(-54),y+36)],8)
    if lenco: forma(c,[(x+s*88,y-104),(x+s*30,y-200),(x-s*90,y-190),(x-s*150,y-90),(x-s*110,y-20),(x-s*20,y-84)],TI,0); elip(c,x-s*140,y-30,34,26,TI,0); elip(c,x-s*162,y+14,22,36,TI,0); risca(c,[(x+s*94,y-98),(x+s*30,y-96),(x-s*30,y-74),(x-s*96,y-24)],10); [fura(c,lambda:elip(c,x+s*a,y+b,8,8,(0,0,0),0)) for a,b in((40,-150),(-6,-164),(-54,-160),(-96,-134),(-20,-122),(-66,-108),(-108,-86),(14,-126))]
def des_boato(c,k=0):
    c.save(); c.rectangle(70,262,660,826); c.clip(); perfil(c,206,620,1,k); chapeu(c,186,482,.80); fura(c,lambda:forma(c,[(206,690),(262,664),(300,684),(262,706)],(0,0,0),0)); [risco(c,[(222+q*16,672),(228+q*16,698)],4,TI) for q in range(4)]; forma(c,[(70,1100),(70,860),(170,810),(280,870),(330,1100)],TI,0,.1); perfil(c,612,650,-1,0,True); forma(c,[(730,1100),(730,880),(650,840),(520,900),(470,1100)],TI,0,.1); [risca(c,[(560+q*40,920),(548+q*44,1090)],6) for q in range(4)]
    jarro(c,240,1084,.62); risca(c,[(90,930),(130,1010),(206,1010)],66); risco(c,[(90,930),(130,1010),(206,1010)],48,TI); mg(c,470,936,40,.3); risca(c,[(600,990),(530,1000),(480,968)],58); risco(c,[(600,990),(530,1000),(480,968)],42,TI)
    e=1.06 if k else 1.; X=[(400+math.cos(a)*(158 if q%2 else 120)*e*1.12,404+math.sin(a)*(110 if q%2 else 80)*e) for q,a in enumerate(np.arange(22)*math.pi/11)]; fura(c,lambda:forma(c,X,(0,0,0),18,.02)); forma(c,X,(214,40,44),0,.01); suave(c,X,True,.01); cor(c,TI); c.set_line_width(9); c.stroke(); c.set_font_face(cairo.ToyFontFace('Montserrat',0,1)); c.set_font_size(72*e); q=c.text_extents('MATA!'); cor(c,(255,248,226)); c.move_to(400-q.width/2-q.x_bearing,430); c.show_text('MATA!'); c.restore()
def des_arquivo(c,ab=0):
    c.save(); c.rectangle(70,262,660,826); c.clip(); [risco(c,[(80+q*34,270),(80+q*34,1090)],3,TI) for q in range(20)]; fura(c,lambda:c.rectangle(150,300,500,800) or c.fill()); ret(c,170,318,460,790,10,TI,0)
    for r in range(3):
        for k in range(2):
            x,y=196+k*212,350+r*244; fura(c,lambda:ret(c,x,y,196,212,6,(0,0,0),0)); ret(c,x+8,y+8,180,196,4,None,0); c.new_path(); c.rectangle(x+10,y+10,176,192); cor(c,TI); c.set_line_width(7); c.stroke(); [risco(c,[(x+22,y+130+q*16),(x+174,y+130+q*16)],4,TI) for q in range(4)]; ret(c,x+58,y+46,80,40,5,TI,0); fura(c,lambda:ret(c,x+66,y+54,64,24,3,(0,0,0),0)); elip(c,x+98,y+110,13,10,TI,0)
    if ab:
        fura(c,lambda:forma(c,[(120,560),(700,560),(748,760),(72,760)],(0,0,0),20,.01)); forma(c,[(150,580),(650,580),(700,650),(100,650)],TI,0,.01); [risca(c,[(170+q*44,590),(130+q*56,642)],4) for q in range(11)]; ret(c,86,650,628,190,8,TI,0); fura(c,lambda:ret(c,104,668,592,154,5,(0,0,0),0)); [risco(c,[(118,700+q*18),(682,700+q*18)],5,TI) for q in range(6)]; ret(c,290,690,220,64,6,TI,0); fura(c,lambda:ret(c,300,700,200,44,4,(0,0,0),0)); c.set_font_face(cairo.ToyFontFace('Montserrat',0,1)); c.set_font_size(36); cor(c,TI); c.move_to(318,736); c.show_text('PROVAS'); elip(c,400,790,30,18,TI,0)
        for q in range(4): a=.35+q*.3; risca(c,[(160,582),(160+math.cos(a)*150,582+math.sin(a)*64)],4)
    c.restore()
BX=(400,470,.34)   # janela do balao no folheto que se repete: centro e escala
def des_dizem(c):
    c.save(); c.rectangle(70,262,660,826); c.clip(); perfil(c,196,900,1,1); perfil(c,612,900,-1,0); chapeu(c,176,764,.72); [risco(c,[(330+q*16,890-20*math.cos(a)),(352+q*22,890),(330+q*16,890+24)],8,TI) for q,a in enumerate((0,.5,1.))]
    w,h=800*BX[2]/2,1160*BX[2]/2; fura(c,lambda:ret(c,BX[0]-w-14,BX[1]-h-4,2*w+28,2*h+8,16,(0,0,0),0)); c.new_path(); c.rectangle(BX[0]-w-8,BX[1]-h+2,2*w+16,2*h-4); cor(c,TI); c.set_line_width(10); c.stroke(); forma(c,[(330,664),(372,664),(318,744)],TI,0,.01); c.restore()
FO=dict(leite=folheto((248,202,88),'O LEITE',des_senhor)[0],manga=folheto((150,206,150),'A MANGA',lambda c:des_mangueira(c,0),lambda c:des_mangueira(c,1)),boato=folheto((150,204,226),'O BOATO',lambda c:des_boato(c,0),lambda c:des_boato(c,1)),prova=folheto((240,226,192),'A PROVA',lambda c:des_arquivo(c,0),lambda c:des_arquivo(c,1)),dizem=folheto((250,168,96),'DIZEM QUE',des_dizem)[0])
def _feira():
    w=W+900; r=np.random.default_rng(2); n=sum(cv2.resize(r.normal(0,1,(H//k+2,w//k+2)).astype(np.float32),(w,H),interpolation=cv2.INTER_CUBIC)*a for k,a in((160,.05),(30,.03),(5,.03))); b=np.array([70,86,196],np.float32)*(1+n[...,None]); b*=np.linspace(1.08,.72,H)[:,None,None]; return np.clip(b,0,255).astype(np.uint8)
FEIRA=_feira(); XF=dict(leite=0,manga=940,boato=1880,prova=2820,dizem=3760)
PIN=(lambda s,c:(ret(c,14,6,34,96,8,(226,176,110),7),ret(c,50,6,34,96,8,(206,150,88),7),risco(c,[(10,40),(88,40)],9,(150,150,164)),A(s))[-1])(*S(98,112))
def cordel(t):
    X=0
    for a,b,x in((18.62,18.95,940),(20.0,20.32,1880),(24.6,24.95,2820),(28.42,28.75,3760)): X=mix(X,x,sm(a,b,t))
    v=abs(X-round(X/940)*940)/470; g=int(t*8)%2; im=FEIRA[:,int(X*.22)%900:int(X*.22)%900+W].copy()
    P=[(x,250+34*math.sin((x+X)/300)) for x in range(-20,W+40,40)]; [cv2.polylines(im,[np.int32(P)],False,q,l,cv2.LINE_AA) for q,l in((INK[::-1],15),((150,206,232),7))]
    for n,x in XF.items():
        px=540+x-X
        if not -520<px<W+520: continue
        f=FO[n]; f=f if n in('leite','dizem') else f[(1 if t>27.2 else 0) if n=='prova' else g]; bal=2.2*math.sin(t*2.4+x)+7*v*math.sin(t*9); e=1.06
        if n=='dizem': f=DRO
        sh=np.zeros_like(f); sh[...,3]=f[...,3]//3; im=cola(im,sh,px+18,840+22,e,bal); im=cola(im,f,px,840,e,bal); im=cola(im,PIN,px-250,262,1.,bal-4); im=cola(im,PIN,px+250,262,1.,bal+5)
        if n=='prova' and t>27.86: im=cola(im,NADA,px+4,1196,(1+1.2*math.exp(-(t-27.86)*16))*.98,-9)
    return im
def droste(f,dentro=None,nv=3):
    q=f
    for k in range(nv):
        b=f.copy(); s=BX[2]*.985; h,w=int(1160*s),int(800*s); y0,x0=int(BX[1]-h/2),int(BX[0]-w/2); src=q if k or dentro is None else dentro; b[y0:y0+h,x0:x0+w]=poe_l(b[y0:y0+h,x0:x0+w],cv2.resize(src,(w,h),interpolation=cv2.INTER_AREA)); q=b
    return q
DRO=droste(FO['dizem'])
def mergulho(t,fim,t0=28.95,t1=31.65):   # entra no folheto que mostra o folheto que mostra o folheto... ate a cozinha
    s=BX[2]*.985; K=3; u=sm(t0,t1,t); Z=math.exp(u*math.log(1.655/(1.06*s**K))); py=(BX[1]-580*s)/(1-s); Py=mix(840+(py-580)*1.06,960-(580-py)*1.655,u); im=cv2.warpAffine(FEIRA[:,int(3760*.22)%900:int(3760*.22)%900+W],cam(540,Py,1+.4*u,0,0,0)@np.float32([[1,0,0],[0,1,0],[0,0,1]]),(W,H),borderMode=cv2.BORDER_REFLECT) if u<.4 else np.zeros((H,W,3),np.uint8)
    for k in range(K+1):
        e=1.06*Z*s**k
        if e>9 or e<.02: continue
        l=FO['dizem'] if k<K else fim; M=np.float32([[e,0,540-400*e],[0,e,Py-py*e]]); q=cv2.warpAffine(l,M,(W,H),flags=cv2.INTER_LINEAR if e>.6 else cv2.INTER_AREA); im=poe(im,q)
        if k==0 and u<.35: g=2.2*math.sin(t*2.4+3760)*(1-sm(0,.1,u)); im=cola(im,PIN,540+(-250)*Z,Py-(py-0)*e*.0+(262-840-(py-580)*1.06)*Z,Z,0); im=cola(im,PIN,540+250*Z,Py+(262-840-(py-580)*1.06)*Z,Z,0)
    return im
if __name__=='__main__':
    F=[delegacia(8.9),delegacia(12.8),delegacia(14.2),cordel(16.5),cordel(19.3),cordel(22.),cordel(28.),cordel(29.2)]; F=[cv2.resize(f,(400,711),interpolation=cv2.INTER_AREA) for f in F]; cv2.imwrite('/tmp/r28/t2.jpg',np.vstack([np.hstack(F[:4]),np.hstack(F[4:])]),[1,84])
