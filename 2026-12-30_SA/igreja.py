# igreja inglesa dos anos 1700: dorminhoco, cutucador, moca de touca, vitral, cartaz de emprego
import os,sys; P1=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[P1,os.path.dirname(P1)+'/2026-12-28_SA']
from tracos import *
import importlib.util as _u
_s=_u.spec_from_file_location('cenas28',os.path.dirname(P1)+'/2026-12-28_SA/cenas.py'); C28=_u.module_from_spec(_s); _s.loader.exec_module(C28); mont,letra,cola,etiqueta,poe_l,FA=C28.mont,C28.letra,C28.cola,C28.etiqueta,C28.poe_l,C28.FA
PL,PM,PR=(240,190,156),(226,172,140),(250,206,176); BR,CZ,PRE,OUR=(246,244,250),(206,204,222),(40,36,58),(246,190,76)
def cachos(c,L,q=BR): [elip(c,x,y,r,r,INK,18) for x,y,r in L]; [elip(c,x,y,r,r,q,0) for x,y,r in L]; [(c.new_path(),c.arc(x,y,r*.5,.6,4.6),cor(c,CZ),c.set_line_width(7),c.stroke()) for x,y,r in L]
def dorm(c,t,acorda=0.,galo=0.,susto_=0.,olhar=(.8,-.2)):   # homem gordinho de peruca
    forma(c,[(-90,0),(90,0),(210,60),(262,220),(280,700),(-280,700),(-262,220),(-210,60)],(150,86,58),11,.12,lambda c:(cor(c,(112,58,46)),c.rectangle(130,0,240,800),c.fill(),[elip(c,s*70,150+k*96,13,13,OUR,6) for k in range(5) for s in(-1,1)])); forma(c,[(-62,-10),(62,-10),(84,70),(30,150),(0,200),(-30,150),(-84,70)],(255,252,244),9,.14); [risco(c,[(-36,40+k*36),(36,40+k*36)],5) for k in range(3)]
    c.save(); g=mix(.22+.03*math.sin(t*1.9),0,acorda); c.translate(0,-10-24*susto_); c.rotate(g); cachos(c,[(-150,-250,52),(-172,-170,50),(-164,-92,46),(150,-250,52),(172,-170,50),(164,-92,46)])
    forma(c,[(-128,-300),(0,-344),(128,-300),(158,-190),(136,-70),(60,-12),(-60,-12),(-136,-70),(-158,-190)],PL,11,.17,lambda c:(cor(c,(214,150,120)),c.new_path(),c.arc(168,-130,118,0,7),c.fill(),cor(c,(244,110,110),.5),c.new_path(),c.arc(-88,-122,36,0,7),c.fill(),c.new_path(),c.arc(88,-122,36,0,7),c.fill()))
    cachos(c,[(-116,-324,56),(-54,-366,60),(20,-376,62),(88,-348,58),(134,-306,46)])
    if acorda<.5: [risco(c,[(s*60-38,-202),(s*60,-184),(s*60+38,-202)],12) for s in(-1,1)]; [risco(c,[(s*96,-250),(s*60,-262),(s*26,-252)],15,(150,140,164)) for s in(-1,1)]
    else: [olho(c,s*60,-206,50,58,*olhar,11 if susto_>.2 else 15) for s in(-1,1)]; [risco(c,[(s*104,-286-14*susto_),(s*62,-300-22*susto_),(s*24,-286-26*susto_)],15,(150,140,164)) for s in(-1,1)]
    elip(c,0,-140,34,28,(240,140,124),9); elip(c,-8,-150,9,7,(255,220,206),0)
    if acorda<.5:
        o=.5+.5*math.sin(t*2.6); forma(c,[(-34,-86),(0,-94),(34,-86),(28,-54-16*o),(0,-44-18*o),(-28,-54-16*o)],(120,20,48),9); risco(c,[(28,-60),(34,-34),(32,-14)],9,(170,226,255)); r=26+44*o; elip(c,46+r*.7,-150+r*.2,r,r,(190,232,255,.62),7); elip(c,46+r*.45,-150-r*.25,r*.22,r*.22,(255,255,255,.9),0)
    else: ret(c,-46,-94,92,40,14,(255,255,255),9); [risco(c,[(u,-88),(u,-60)],5) for u in(-23,0,23)]
    if galo>0: forma(c,[(-40,-392),(-24,-392-74*galo),(0,-392-92*galo),(24,-392-74*galo),(40,-392)],(244,110,104),9,.2); [risco(c,[(-10,-430-40*galo),(10,-414-40*galo)],8,(255,240,230)),risco(c,[(10,-430-40*galo),(-10,-414-40*galo)],8,(255,240,230))]
    c.restore()
def tricornio(c,y): forma(c,[(-190,y+20),(-120,y-26),(0,y-6),(120,y-26),(190,y+20),(110,y-86),(0,y-134),(-110,y-86)],PRE,11,.12); risco(c,[(-176,y+12),(-116,y-20),(0,y+2),(116,y-20),(176,y+12)],10,OUR)
def cutu(c,t,dorme=0.,maos=((-150,150),(120,190)),boca='sorriso',olhar=(-.95,.3)):   # alto, magro, chapeu de tres pontas
    forma(c,[(-70,0),(70,0),(150,50),(186,200),(206,900),(-206,900),(-186,200),(-150,50)],PRE,11,.12,lambda c:(cor(c,(26,22,42)),c.rectangle(96,0,240,1000),c.fill(),[elip(c,0,190+k*96,13,13,OUR,6) for k in range(6)])); forma(c,[(-44,-10),(44,-10),(58,60),(26,140),(0,170),(-26,140),(-58,60)],(255,252,244),9,.14)
    c.save(); c.translate(0,14*dorme); c.rotate(mix(-.05,.24+.03*math.sin(t*1.7),dorme)); [ (elip(c,s*118,-196+k*50,38,28,BR,9),risco(c,[(s*118-20,-196+k*50),(s*118+20,-196+k*50)],6,CZ)) for s in(-1,1) for k in range(3)]
    forma(c,[(-96,-300),(0,-326),(96,-300),(112,-200),(92,-80),(40,8),(0,22),(-40,8),(-92,-80),(-112,-200)],PM,11,.17,lambda c:(cor(c,(196,134,108)),c.new_path(),c.arc(118,-120,92,0,7),c.fill())); tricornio(c,-272)
    if dorme<.5: [ (olho(c,s*46,-186,38,40,*olhar,12),forma(c,[(s*46-44,-236),(s*46+44,-236),(s*46+42,-196),(s*46-42,-196)],PM,0,.03),risco(c,[(s*46-40,-196),(s*46+40,-196)],9)) for s in(-1,1)]; risco(c,[(-92,-236),(-50,-254),(-16,-232)],15,(150,140,164)); risco(c,[(92,-250),(50,-268),(16,-240)],15,(150,140,164))
    else: [risco(c,[(s*46-32,-186),(s*46,-170),(s*46+32,-186)],11) for s in(-1,1)]
    forma(c,[(-10,-170),(10,-170),(26,-106),(6,-88),(-28,-92),(-20,-112)],PM,8,.14)
    if dorme>=.5: o=.5+.5*math.sin(t*2.4); forma(c,[(-24,-52),(0,-58),(24,-52),(20,-26-14*o),(-20,-26-14*o)],(120,20,48),8); r=20+44*o; elip(c,-40-r*.7,-112+r*.3,r,r,(190,232,255,.62),7); elip(c,-40-r*.95,-112,r*.22,r*.22,(255,255,255,.9),0)
    elif boca=='sorriso': risco(c,[(-46,-52),(-8,-34),(48,-62)],10); risco(c,[(42,-70),(54,-56)],8)
    c.restore(); (ax,ay),(bx,by)=maos; tubo(c,[(-128,70),(-190,190),(ax,ay)],62,PRE,10); tubo(c,[(128,70),(210,210),(bx,by)],62,PRE,10); [ (ret(c,x-30,y-34,60,30,10,(255,252,244),7),mao_punho(c,x,y,36,PM)) for x,y in maos]
def moca(c,t,est='dorme',coc=0.):
    forma(c,[(-70,0),(70,0),(170,60),(214,220),(240,700),(-240,700),(-214,220),(-170,60)],(70,120,160),11,.12,lambda c:(cor(c,(48,86,126)),c.rectangle(110,0,240,800),c.fill())); forma(c,[(-120,20),(0,90),(120,20),(150,90),(0,190),(-150,90)],(255,252,244),9,.14)
    c.save(); c.translate(0,-30*(est=='espirra')); c.rotate(-.16 if est=='dorme' else -.05+.05*math.sin(t*22)*coc if est!='espirra' else .10); forma(c,[(-176,-250),(-90,-386),(90,-386),(176,-250),(168,-90),(120,-20),(-120,-20),(-168,-90)],(255,252,244),11,.17); cachos(c,[(-116,-292,34),(-66,-322,38),(-6,-332,38),(56,-324,38),(112,-294,34)],(206,120,60))
    forma(c,[(-112,-270),(0,-300),(112,-270),(136,-180),(112,-70),(44,-14),(-44,-14),(-112,-70),(-136,-180)],PR,10,.17,lambda c:(cor(c,(224,164,136)),c.new_path(),c.arc(150,-120,104,0,7),c.fill(),cor(c,(244,110,120),.5),c.new_path(),c.arc(-76,-114,30,0,7),c.fill(),c.new_path(),c.arc(76,-114,30,0,7),c.fill()))
    if est=='dorme': [risco(c,[(s*52-32,-184),(s*52,-168),(s*52+32,-184)],11) for s in(-1,1)]
    elif est=='coca': [risco(c,[(s*52-32,-172),(s*52,-190),(s*52+32,-172)],11) for s in(-1,1)]
    else: [risco(c,[(s*(20),-190),(s*70,-176),(s*24,-158)],12,INK,.02) for s in(-1,1)]
    risco(c,[(-10,-140),(4,-124),(14,-138)],8)
    if est=='espirra': forma(c,[(-52,-96),(0,-104),(52,-96),(44,-40),(0,-28),(-44,-40)],(120,20,48),9)
    elif est=='coca': risco(c,[(-34,-78),(-16,-90),(0,-76),(16,-90),(34,-78)],9)
    else: elip(c,0,-76,14,10,(120,20,48),7)
    forma(c,[(-30,-2),(-74,-34),(-78,36)],(214,60,84),8,.1); forma(c,[(30,-2),(74,-34),(78,36)],(214,60,84),8,.1); elip(c,0,2,22,20,(214,60,84),8); c.restore()
def cabeca(c,x,y,e,k,t,olha):   # povo julgando
    c.save(); c.translate(x,y); c.scale(e,e); forma(c,[(-90,40),(90,40),(170,120),(190,420),(-190,420),(-170,120)],((96,70,110),(70,92,84),(120,72,66),(76,74,120))[k%4],10,.12)
    if k%2: forma(c,[(-150,-120),(-80,-236),(80,-236),(150,-120),(130,20),(-130,20)],(236,232,244),10,.17)
    else: cachos(c,[(-116,-110,42),(-120,-36,40),(116,-110,42),(120,-36,40),(-74,-176,46),(0,-196,50),(74,-176,46)],(232,228,240))
    forma(c,[(-94,-120),(0,-152),(94,-120),(110,-40),(70,54),(-70,54),(-110,-40)],((236,184,150),(196,132,96),(244,200,168),(150,96,70))[k%4],9,.17)
    for s in(-1,1): olho(c,s*42,-58,32,34,*olha,10,b=7); c.save(); c.translate(s*42,-58); forma(c,[(-38,-46),(38,-46),(37,-6),(-37,-6)],((236,184,150),(196,132,96),(244,200,168),(150,96,70))[k%4],0,.03); risco(c,[(-35,-6),(35,-6)],8); c.restore()
    risco(c,[(-24,26),(0,18),(24,26)],8); c.restore()
def vitral(c,x,y,w,h,seed):
    r=np.random.default_rng(seed); q=[(214,52,70),(246,176,60),(54,120,214),(40,160,120),(150,80,190),(250,232,170)]; pt=lambda:(c.new_path(),c.move_to(x-w/2,y+h),c.line_to(x-w/2,y+w*.4),c.curve_to(x-w/2,y+w*.05,x-w*.1,y-w*.2,x,y-w*.42),c.curve_to(x+w*.1,y-w*.2,x+w/2,y+w*.05,x+w/2,y+w*.4),c.line_to(x+w/2,y+h),c.close_path()); pt(); cor(c,(34,30,54)); c.set_line_width(34); c.stroke(); c.save(); pt(); c.clip(); s=w/3
    for j in range(-2,int(h/s)+2):
        for k in range(3): xx,yy=x-w/2+k*s,y+j*s; P=[(xx,yy),(xx+s,yy),(xx+s,yy+s),(xx,yy+s)]; m=(xx+s/2,yy+s/2); [ (c.new_path(),c.move_to(*P[i]),c.line_to(*P[(i+1)%4]),c.line_to(*m),c.close_path(),cor(c,q[int(r.integers(0,6))]),c.fill_preserve(),cor(c,(34,30,54)),c.set_line_width(6),c.stroke()) for i in range(4)]
    c.restore()
def _nave():
    s,c=S(); c.set_source(grad(0,300,0,1400,(0,(104,112,150)),(1,(70,72,112)))); c.paint(); r=np.random.default_rng(5)
    for k,y in enumerate(range(380,1400,96)): [ret(c,x+4,y+4,190,88,8,(255,255,255,.05) if r.random()<.5 else (20,20,50,.10),0) for x in range(-100 if k%2 else 0,W+100,198) if r.random()<.6]
    for x,w,sd in((300,150,2),(540,190,7),(780,150,4)): vitral(c,x,560 if x!=540 else 530,w,400 if x!=540 else 470,sd)
    for x in(80,1000): ret(c,x-64,300,128,1200,20,(132,138,176),11); [risco(c,[(x-30+k*30,330),(x-30+k*30,1400)],6,(100,106,146)) for k in range(3)]
    return A(s)
def _luz():
    s,c=S(); 
    for x,q in((300,(255,120,130,.30)),(540,(255,214,120,.38)),(780,(120,170,255,.30))): c.new_path(); [c.line_to(*p) for p in((x-70,520),(x+70,520),(x-120,1500),(x-420,1500))]; c.close_path(); c.set_source(grad(x,500,x-240,1500,(0,q),(1,q[:3]+(0,)))); c.fill()
    return cv2.GaussianBlur(A(s),(61,61),0)[...,:3]
def _banco():
    s,c=S(); ret(c,-40,1330,1160,660,10,grad(0,1330,0,1920,(0,(150,92,62)),(.1,(120,70,52)),(1,(66,36,44))),12); ret(c,-40,1316,1160,56,14,(178,112,74),11); [ret(c,50+k*262,1580,190,260,10,(104,60,50),8) for k in range(4)]; return A(s)
NAVE,LUZN,BANCO=_nave(),_luz(),_banco(); VIN=(np.clip(1.14-((np.arange(W)[None]-520)**2/1200**2+(np.arange(H)[:,None]-1000)**2/1400**2),.36,1)*255).astype(np.uint8); VIN=cv2.merge([VIN]*3)
def bola(c,x,y,r=40): elip(c,x,y,r,r,OUR,10); elip(c,x-r*.3,y-r*.34,r*.26,r*.2,(255,246,200),0)
def rabo(c,x,y,e,t,g=0.):
    c.save(); c.translate(x,y); c.rotate(g+.10*math.sin(t*9)); c.scale(e,e); w=[(0,-24),(90,-74),(210,-92),(330,-66),(420,4),(330,70),(210,92),(90,72),(0,24)]; forma(c,w,(236,122,48),11,.2,lambda c:(cor(c,(206,88,36)),c.new_path(),c.arc(200,120,110,0,7),c.fill(),cor(c,(255,250,238)),c.new_path(),c.arc(430,0,130,0,7),c.fill())); [risco(c,[(110+k*66,-30+18*(k%2)),(146+k*66,-22+18*(k%2))],8,(190,80,34)) for k in range(3)]; ret(c,-20,-28,44,56,8,OUR,8); c.restore()
def vara(c,a,b,l=22): tubo(c,[a,b],l,(150,96,54),9,.0); [risco(c,[(mix(a[0],b[0],u),mix(a[1],b[1],u)-l*.2),(mix(a[0],b[0],u+.06),mix(a[1],b[1],u+.06)-l*.2)],5,(196,140,90)) for u in np.arange(.08,.9,.17)]
def estrela(c,x,y,r,g=0.):
    for k,q,b in((1.,(214,52,70),9),(.74,(255,208,64),0),(.44,(255,250,232),0)): forma(c,[(x+math.cos(g+i*math.pi/9)*r*k*(1 if i%2 else .58),y+math.sin(g+i*math.pi/9)*r*k*(1 if i%2 else .58)) for i in range(18)],q,b,.02)
