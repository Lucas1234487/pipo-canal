# loja de cobre em Ur: cliente bravo, vendedor folgado, mensageiro, barra de cobre, pilha de reclamacoes
import os,sys; P1=os.path.dirname(os.path.abspath(__file__)); F1=os.path.dirname(P1); sys.path[:0]=[P1,F1+'/2026-12-29_SA',F1+'/2026-12-28_SA']
from escola import *
import importlib.util as _u
_s=_u.spec_from_file_location('cenas28',F1+'/2026-12-28_SA/cenas.py'); C28=_u.module_from_spec(_s); _s.loader.exec_module(C28); mont,letra,cola,etiqueta,poe_l,FA=C28.mont,C28.letra,C28.cola,C28.etiqueta,C28.poe_l,C28.FA
COB,COB2,VDE=(232,128,66),(178,80,48),(92,168,140); CL,VE=(206,134,92),(172,106,70); PRE=(40,30,46)
def barba(c,P,q=PRE,ln=5,cl=6,y0=-60,x0=-96,dx=38): forma(c,P,q,11,.10,lambda c:[(c.new_path(),c.arc(x0+k*dx+(dx/2 if j%2 else 0),y0+j*32,13,.4,5.6),cor(c,(96,78,108)),c.set_line_width(6),c.stroke()) for j in range(ln) for k in range(cl)])
def cliente(c,t,raiva=0.,boca='grita',olhar=(.8,.1),bracos='mesa',bate=0.,mod=False,osso=False):
    R=(70,140,96) if not mod else (90,96,168); tr_=[(-84,0),(84,0),(176,48),(214,190),(232,760),(-232,760),(-214,190),(-176,48)]; pl=mc(CL,(232,74,60),.72*raiva)
    if osso: pl=(244,240,224)
    forma(c,tr_,R,11,.12,lambda c:(cor(c,mc(R,INK,.34)),c.rectangle(110,0,240,900),c.fill(),*([ (cor(c,(246,214,120)),c.rectangle(-260,250,520,26),c.fill(),[ (c.rectangle(-240+k*34,276,14,40),c.fill()) for k in range(15)]) ] if not mod else [(cor(c,(250,250,255)),c.new_path(),c.arc(0,210,58,0,7),c.fill())])))
    tubo(c,[(0,24),(0,-44)],86,pl,10); c.save(); c.translate(3*math.sin(t*46)*raiva,-8*bate); c.rotate(.04*math.sin(t*3)); [elip(c,s*150,-190,27,38,pl,10) for s in(-1,1)]
    forma(c,[(-140,-296),(-70,-362),(0,-372),(70,-362),(140,-296),(150,-190),(108,-74),(0,-30),(-108,-74),(-150,-190)],pl,11,.17,lambda c:(cor(c,mc(pl,(110,40,40),.32)),c.new_path(),c.arc(156,-130,106,0,7),c.fill()))
    if osso: [elip(c,s*58,-206,46,50,INK,8) for s in(-1,1)]; [elip(c,s*58+10,-206,9,9,(255,255,255),0) for s in(-1,1)]; forma(c,[(-14,-140),(0,-166),(14,-140)],INK,4,.05); ret(c,-56,-112,112,42,10,(255,255,255),8); [risco(c,[(u,-108),(u,-74)],5) for u in(-34,-12,12,34)]; risco(c,[(-110,-330),(-60,-290),(-90,-250)],6,(150,146,130)); 
    else:
        forma(c,[(-150,-270),(-120,-372),(-40,-410),(50,-408),(126,-366),(152,-268),(96,-316),(0,-330),(-96,-316)],PRE,10,.17)
        if not mod: barba(c,[(-128,-120),(-96,-92),(-46,-112),(0,-116),(46,-112),(96,-92),(128,-120),(112,-6),(56,44),(-56,44),(-112,-6)],PRE,4,6,-84,-96,36)
        for s in(-1,1): olho(c,s*58,-206,48,50,*olhar,12+3*(1-raiva)); forma(c,[(s*58-52,-262),(s*58+52,-262),(s*(58+50),-240+16*raiva),(s*(58-50),-222+30*raiva)],pl,0,.03)
        risco(c,[(-112,-262+8*raiva),(-62,-246+8*raiva),(-18,-216+18*raiva)],22,PRE); risco(c,[(112,-262+8*raiva),(62,-246+8*raiva),(18,-216+18*raiva)],22,PRE); forma(c,[(-14,-190),(14,-190),(32,-130),(8,-116),(-26,-120),(-28,-136)],pl,8,.14)
        if boca=='grita': forma(c,[(-54,-104),(0,-112),(54,-104),(46,-36),(0,-22),(-46,-36)],(120,20,48),9,.14,lambda c:(cor(c,(255,255,255)),c.rectangle(-64,-122,128,32),c.fill(),cor(c,(244,96,110)),c.new_path(),c.arc(0,-18,34,0,7),c.fill()))
        elif boca=='serra': ret(c,-48,-102,96,40,12,(255,255,255),8); [risco(c,[(u,-97),(u,-67)],5) for u in(-24,0,24)]
        else: risco(c,[(-36,-74),(0,-90),(36,-74)],10)
        if raiva>.35:
            for s in(-1,1):
                for k in range(3): u=(t*1.7+k/3)%1; elip(c,s*(176+90*u),-214-60*u,(12+20*u)*raiva,(12+20*u)*raiva,(255,255,255,.85*(1-u)),0)
            risco(c,[(70,-318),(96,-336),(92,-306),(120,-322)],8,(190,30,40))
    c.restore()
    if bracos=='mesa': [tubo(c,[(s*150,90),(s*248,230-26*bate),(s*150,350-90*bate*(s>0))],62,pl if not mod else R,10) for s in(-1,1)]; [mao_punho(c,s*148,350-90*bate*(s>0),42,pl) for s in(-1,1)]
    elif bracos=='tab': [tubo(c,[(s*150,90),(s*236,240),(s*112,250)],62,pl,10) for s in(-1,1)]; tabuleta(c,0,214,1.16,.05*math.sin(t*5)); [mao_punho(c,s*116,262,40,pl) for s in(-1,1)]
def vendedor(c,t,boca='assobia',olhar=(.1,-.7),mod=False,susto_=0.,braco=None):
    R=(150,70,140) if not mod else (60,130,190); tr_=[(-96,0),(96,0),(214,64),(256,230),(270,760),(-270,760),(-256,230),(-214,64)]
    if braco: tubo(c,[(-180,110),(-270,120),braco],62,R,10); mao_punho(c,*braco,40,VE)
    [elip(c,s*104,812,84,36,(214,150,70),10) for s in(-1,1)]; forma(c,tr_,R,11,.14,lambda c:(cor(c,mc(R,INK,.34)),c.rectangle(128,0,240,900),c.fill(),*([(cor(c,(255,214,100)),[flor(c,-180+k*92+(46 if j%2 else 0),130+j*96,18,(255,214,100),(255,246,214)) for j in range(4) for k in range(5)])] if not mod else []))); [tubo(c,[(-96,34+k*24),(0,96+k*30),(96,34+k*24)],15,OUR,6) for k in range(2)]
    c.save(); c.rotate(.05*math.sin(t*2.4)); [ (elip(c,s*156,-176,27,36,VE,10),elip(c,s*162,-122,17,22,OUR,7)) for s in(-1,1)]; forma(c,[(-142,-270),(-80,-330),(0,-342),(80,-330),(142,-270),(162,-160),(126,-52),(0,-8),(-126,-52),(-162,-160)],VE,11,.17,lambda c:(cor(c,(132,76,54)),c.new_path(),c.arc(170,-110,112,0,7),c.fill(),cor(c,(232,110,90),.4),c.new_path(),c.arc(-88,-106,32,0,7),c.fill()))
    if not mod: forma(c,[(-168,-268),(-150,-350),(-60,-396),(60,-396),(150,-350),(168,-268),(60,-292),(-60,-292)],(246,236,214),11,.17); risco(c,[(-150,-312),(0,-340),(150,-312)],9,(206,60,70)); forma(c,[(-20,-392),(0,-424),(20,-392),(0,-366)],(60,170,190),7,.05)
    else: forma(c,[(-150,-250),(-120,-346),(0,-372),(120,-346),(150,-250),(60,-300),(-60,-300)],PRE,10,.17); c.new_path(); c.arc(0,-190,176,math.pi*1.06,math.pi*1.94); cor(c,INK); c.set_line_width(24); c.stroke(); [elip(c,s*170,-170,26,38,(60,60,80),8) for s in(-1,1)]; tubo(c,[(-168,-150),(-150,-70),(-70,-52)],10,(60,60,80),4)
    if not mod: barba(c,[(-140,-96),(-100,-66),(-46,-88),(0,-92),(46,-88),(100,-66),(140,-96),(126,44),(60,104),(-60,104),(-126,44)],PRE,5,7,-56,-108,36)
    for s in(-1,1): olho(c,s*56,-186,46,44+14*susto_,*olhar,14-3*susto_); (forma(c,[(s*56-50,-240),(s*56+50,-240),(s*56+48,-186),(s*56-48,-186)],VE,0,.03),risco(c,[(s*56-46,-186),(s*56+46,-186)],9)) if susto_<.5 else None; risco(c,[(s*106,-250-20*susto_),(s*60,-266-26*susto_),(s*20,-250-26*susto_)],18,PRE)
    forma(c,[(-16,-172),(16,-172),(38,-108),(10,-92),(-30,-96),(-34,-114)],VE,8,.14)
    if boca=='assobia': elip(c,-6,-56,17,20,(120,20,48),8)
    elif boca=='sorriso': forma(c,[(-52,-76),(0,-66),(52,-76),(36,-38),(0,-28),(-36,-38)],(255,255,255),8,.14)
    elif boca=='serra': ret(c,-44,-76,88,36,12,(255,255,255),8); [risco(c,[(u,-72),(u,-44)],5) for u in(-22,0,22)]
    c.restore()
def nota_m(c,x,y,e): c.save(); c.translate(x,y); c.scale(e,e); elip(c,0,0,15,11,(255,255,255),6); risco(c,[(12,-2),(12,-56),(34,-44)],9,(255,255,255)); c.restore()
def barra(c,x,y,e=1.,ruim=0.,g=0.,t=0.):
    c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e)
    if ruim<.5: P=[(-190,60),(-140,-60),(140,-60),(190,60)]; forma(c,P,grad(-190,-60,190,60,(0,(255,196,130)),(.4,COB),(1,COB2)),11,.02,lambda c:(cor(c,(255,232,196),.8),c.new_path(),[c.line_to(*p) for p in((-100,-60),(-50,-60),(-90,60),(-140,60))],c.fill())); [ (lambda a,b,r:forma(c,[(a+math.cos(k*.785)*(r if k%2==0 else r*.22),b+math.sin(k*.785)*(r if k%2==0 else r*.22)) for k in range(8)],(255,255,240),0,.01))(a,b,30+10*math.sin(t*6+a)) for a,b in((-150,-70),(120,-30),(30,40))]
    else:
        P=[(-196,30),(-160,-40),(-96,-24),(-60,-66),(10,-30),(66,-58),(120,-10),(186,-30),(170,44),(90,70),(40,46),(-40,76),(-120,50)]; forma(c,P,grad(-190,-60,190,60,(0,(150,120,90)),(.5,(120,110,86)),(1,VDE)),11,.14,lambda c:(cor(c,VDE,.8),[ (c.new_path(),c.arc(a,b,r,0,7),c.fill()) for a,b,r in((-120,0,26),(30,10,34),(140,20,24),(-40,40,18))],cor(c,(70,56,52)),[ (c.new_path(),c.arc(a,b,r,0,7),c.fill()) for a,b,r in((-70,-10,11),(76,-6,13),(0,40,9),(-150,14,7))])); risco(c,[(-20,-40),(4,-10),(-14,14),(10,46)],6)
        for k in range(3): a=t*(7+k)+k*2; x_,y_=math.cos(a)*(120+k*30),-100-k*16+math.sin(a*1.4)*26; elip(c,x_,y_,8,6,INK,0); risco(c,[(x_-10,y_-8),(x_,y_-2),(x_+10,y_-8)],4,(220,230,240))
    c.restore()
def _loja():
    s,c=S(); c.set_source(grad(0,300,0,1400,(0,(26,72,92)),(1,(18,44,72)))); c.paint()
    for y in(700,980): ret(c,-20,y,1120,26,4,(120,76,58),9)
    r=np.random.default_rng(3)
    for y in(700,980):
        x=30
        while x<1050:
            k=int(r.integers(0,4)); q=grad(x,y-120,x+90,y,(0,(255,186,120)),(1,COB2))
            if k==0: forma(c,[(x+10,y),(x,y-50),(x+24,y-86),(x+20,y-104),(x+62,y-104),(x+58,y-86),(x+82,y-50),(x+72,y)],q,8,.12)
            elif k==1: ret(c,x,y-44,96,44,6,q,8); ret(c,x+14,y-84,70,40,6,q,8)
            elif k==2: elip(c,x+44,y-44,42,42,q,8); elip(c,x+44,y-44,20,20,(70,40,50),6)
            else: forma(c,[(x+20,y),(x+4,y-70),(x+84,y-70),(x+68,y)],q,8,.03); risco(c,[(x+10,y-70),(x+44,y-116),(x+78,y-70)],9,INK); risco(c,[(x+10,y-70),(x+44,y-116),(x+78,y-70)],4,(255,186,120))
            x+=int(r.integers(112,150))
    ret(c,250,470,580,120,16,(214,60,84),11); c.select_font_face('Montserrat',0,1); c.set_font_size(50); cor(c,(255,236,170)); q=c.text_extents('COBRE DO EA-NASIR'); c.move_to(540-q.width/2-q.x_bearing,548); c.show_text('COBRE DO EA-NASIR'); [risco(c,[(x,432),(x,472)],8) for x in(320,760)]
    return A(s)
def _luzes(t):
    s,c=S(); 
    for k in range(9): x=60+k*120; c.set_source(rgrad(x,452+18*math.sin(k),120,(0,(255,214,120,.42)),(1,(255,170,90,0)))); c.new_path(); c.arc(x,452+18*math.sin(k),120,0,7); c.fill()
    c.set_source(rgrad(540,900,900,(0,(255,190,120,.20)),(1,(255,140,90,0)))); c.paint(); return A(s)[...,:3]
def _balcao():
    s,c=S(); ret(c,-40,1290,1160,700,10,grad(0,1290,0,1920,(0,(172,104,72)),(.1,(136,78,60)),(1,(70,36,48))),12); ret(c,-40,1276,1160,54,14,(206,140,96),11); [ (ret(c,60+k*340,1580,280,240,12,(116,64,54),8),forma(c,[(200+k*340-50,1700),(200+k*340,1640),(200+k*340+50,1700),(200+k*340,1760)],OUR,7,.03)) for k in range(3)]; return A(s)
LOJA,LUZL,BALC=_loja(),_luzes(0),_balcao(); MC=(lambda a,b:np.broadcast_to((np.array(a)+(np.array(b)-np.array(a))*np.linspace(0,1,W)[:,None])[None],(H,W,3)).astype(np.uint8).copy())((236,244,255),(196,196,226)); MV=(lambda a,b:np.broadcast_to((np.array(a)+(np.array(b)-np.array(a))*np.linspace(0,1,W)[:,None])[None],(H,W,3)).astype(np.uint8).copy())((206,204,230),(216,214,240))
def mensageiro(c,t,g=0.):
    c.save(); c.rotate(g); [ (tubo(c,[(s*30,150),(s*(46+20*math.sin(t*9+s)),230),(s*60,300)],30,CL,8),ret(c,s*60-34,288,68,24,8,(110,70,50),7)) for s in(-1,1)]; forma(c,[(-70,-20),(70,-20),(92,170),(-92,170)],(240,214,150),10,.08); tubo(c,[(-64,-16),(60,120)],16,(120,76,58),7); ret(c,34,84,86,70,10,(150,92,62),9); [tubo(c,[(s*64,10),(s*140,-30),(s*170,-110)],30,CL,8) for s in(-1,1)]
    forma(c,[(-76,-170),(0,-206),(76,-170),(84,-96),(44,-22),(-44,-22),(-84,-96)],CL,10,.17); forma(c,[(-84,-150),(-60,-220),(0,-240),(60,-220),(84,-150),(0,-176)],PRE,9,.17); [olho(c,s*32,-108,27,31,0,0,9,b=7) for s in(-1,1)]; elip(c,0,-52,17,20,(120,20,48),7); c.restore()
