# abertura alegorica: o presidente dos EUA em desenho, serio, com o dedo sobre o botao vermelho
from cuba import *
TERNO,TERNO2=(36,48,96),(24,32,70); LOIRO,LOIRO2=(250,216,132),(222,176,92); PELE=(240,190,152)
def _gab():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(rgrad(540,820,1150,(0,(54,66,120)),(1,(14,16,44)))); c.fill()
    for s_ in(-1,1):
        for k in range(4): x=540+s_*(560-k*52); forma(c,[(x-34,380),(x+34,380),(x+30,1500),(x-30,1500)],((214,160,60),(190,132,48))[k%2],8,.02)
    ret(c,250,430,580,640,14,(28,34,72),12); ret(c,274,454,532,592,8,grad(0,454,0,1046,(0,(20,26,66)),(1,(70,56,104))),8); risco(c,[(540,454),(540,1046)],12); risco(c,[(274,740),(806,740)],12); return A(s)[...,:3].copy()
GAB=_gab()
def _mesa_g():
    s,c=S(); c.rectangle(-20,1486,1120,460); c.set_source(grad(0,1486,0,1920,(0,(150,92,62)),(.12,(122,72,52)),(1,(66,36,40)))); c.fill(); risco(c,[(-20,1486),(1100,1486)],14); [risco(c,[(60+k*190,1540+k%2*60),(200+k*190,1540+k%2*60)],6,(96,56,44)) for k in range(6)]
    forma(c,[(322,1400),(758,1400),(806,1560),(274,1560)],(206,212,226),13,.03); c.save(); suave(c,[(274,1500),(806,1500),(806,1560),(274,1560)],True,.01); c.clip(); [(c.new_path(),c.move_to(250+k*76,1580),c.line_to(290+k*76,1496),c.line_to(328+k*76,1496),c.line_to(288+k*76,1580),c.close_path(),cor(c,(40,36,52)),c.fill()) for k in range(8)]; c.restore(); risco(c,[(284,1498),(796,1498)],7); elip(c,540,1408,176,54,(120,128,150),12); return A(s)
MESAG=_mesa_g()
def botao(c,ap):   # ap 0..1 apertado
    y=1396; h=92*(1-.68*ap); c.new_path(); c.move_to(400,y); c.curve_to(400,y-h*1.5,680,y-h*1.5,680,y); c.curve_to(680,y+46,400,y+46,400,y); c.close_path(); c.set_source(rgrad(500,y-h*.8,230,(0,(255,120,104)),(.45,(236,34,44)),(1,(158,12,34)))); c.fill_preserve(); cor(c,INK); c.set_line_width(13); c.stroke(); elip(c,484,y-h*.72,46,14*(1-.5*ap),(255,214,204,.85),0,-.2)
def presid(c,t,olhar=(0,.05),pal=.34,an=1.,tensao=0.,grav=True):   # origem no pescoco
    P=PELE
    forma(c,[(-76,-10),(76,-10),(178,36),(248,170),(262,330),(256,620),(-256,620),(-262,330),(-248,170),(-178,36)],TERNO,12,.12,lambda c:(cor(c,TERNO2),c.rectangle(120,-20,260,760),c.fill()))
    forma(c,[(-70,-14),(70,-14),(96,60),(0,360),(-96,60)],BR,10,.04); (forma(c,[(-30,34),(30,34),(22,74),(48,330),(0,390),(-48,330),(-22,74)],(206,30,46),10,.05,lambda c:(cor(c,(160,16,38)),c.rectangle(10,60,80,400),c.fill())) if grav else None); forma(c,[(-34,14),(34,14),(24,72),(-24,72)],(220,40,54),9,.10)
    for s in(-1,1): forma(c,[(s*72,-16),(s*128,26),(s*120,150),(s*20,372),(s*82,120)],mc(TERNO,INK,.12),10,.04); forma(c,[(s*66,-18),(s*92,40),(s*36,64),(s*8,24)],BR,9,.05)
    c.save(); c.translate(-166,150); c.scale(.36,.36); b_eua(c,-60,-40,130,86,0,16); c.restore()
    tubo(c,[(0,8),(0,-40)],92,P,11); c.save(); c.translate(0,math.sin(t*2.3)*1.6+tensao*3*math.sin(t*46)); c.rotate(-.012)
    forma(c,[(-150,-180),(-168,-290),(-112,-382),(10,-412),(128,-382),(172,-296),(154,-180),(110,-130),(-110,-130)],LOIRO2,12,.14)
    [elip(c,s*138,-176,24,36,P,10) for s in(-1,1)]
    forma(c,[(-126,-262),(-66,-300),(66,-300),(126,-262),(140,-168),(122,-54),(66,4),(0,18),(-66,4),(-122,-54),(-140,-168)],P,11,.17,lambda c:(cor(c,mc(P,(150,70,60),.24)),c.new_path(),c.arc(168,-120,110,0,7),c.fill(),cor(c,(232,104,84),.34),c.new_path(),c.arc(-86,-98,30,0,7),c.fill(),c.new_path(),c.arc(86,-98,30,0,7),c.fill()))
    forma(c,[(-146,-214),(-164,-300),(-120,-372),(-20,-414),(96,-402),(170,-344),(184,-262),(150,-236),(120,-286),(40,-300),(-30,-284),(-96,-250)],LOIRO,11,.15); [risco(c,P_,6,LOIRO2) for P_ in([(-132,-262),(-90,-330),(20,-362),(130,-326)],[(-116,-246),(-60,-306),(40,-330),(140,-292)],[(-60,-388),(30,-396),(116,-370)])]
    for s in(-1,1):
        olho(c,s*56,-176,40,40,*olhar,14); c.save(); c.new_path(); c.save(); c.translate(s*56,-176); c.scale(41,41); c.arc(0,0,1,0,7); c.restore(); c.clip(); c.rectangle(s*56-60,-230,120,14+80*pal); cor(c,mc(P,(150,80,66),.20)); c.fill(); c.restore(); risco(c,[(s*56-42,-216+80*pal-1),(s*56+42,-216+80*pal-1)],9); risco(c,[(s*104,-236-6*an),(s*60,-238+4*an),(s*18,-214+20*an)],22,INK); risco(c,[(s*104,-236-6*an),(s*60,-238+4*an),(s*18,-214+20*an)],13,LOIRO2); risco(c,[(s*78,-122),(s*56,-116),(s*32,-122)],5,mc(P,INK,.35))
    risco(c,[(-10,-150),(18,-112),(-12,-98)],8); risco(c,[(s_*46,-96) for s_ in(-1,)]+[(-58,-70),(-60,-52)],5,mc(P,INK,.35)); risco(c,[(46,-96),(58,-70),(60,-52)],5,mc(P,INK,.35)); risco(c,[(-44,-46),(-20,-54),(0,-50),(20,-54),(44,-46)],10); risco(c,[(-20,-26),(0,-22),(20,-26)],6,mc(P,INK,.35)); risco(c,[(-4,-252+14),(-6,-214)],5,mc(P,INK,.3)); c.restore()
def braco_b(c,x,y,tr=0.):   # (x,y) = ponta do dedo; ombro fixo
    x+=tr; tubo(c,[(800,1010),(884,1180),(x+150,y-182)],104,TERNO,12); tubo(c,[(x+168,y-188),(x+112,y-150)],84,BR,11); tubo(c,[(x+6,y-150),(x,y-60),(x,y-24)],46,PELE,11); elip(c,x,y-20,17,15,(255,226,206),5)
    forma(c,[(x-40,y-196),(x+30,y-226),(x+108,y-212),(x+122,y-140),(x+70,y-94),(x-2,y-100),(x-44,y-140)],PELE,11,.17); [tubo(c,[(x+36+k*30,y-196+k*4),(x+42+k*28,y-132+k*2),(x+26+k*28,y-108)],30,PELE,8) for k in(2,1,0)]; tubo(c,[(x-34,y-172),(x-8,y-142),(x+34,y-138)],30,PELE,9)
def abre(t,AP=1.12):   # 0 a 1,74
    sh=tremor(t,[(0,10),(AP,34)]); d=sm(AP-.15,AP,t); ap=min(1,max(0,(t-AP+.03)/.05)); hov=-92+10*math.sin(t*17)*(t<AP-.15); y=1316+hov*(1-d)+46*ap; z=1.0+.05*sm(0,.9,t)+.55*sm(AP-.10,AP+.16,t); foco=sm(AP-.16,AP+.12,t); cx,cy=mix(540,540,foco),mix(960,1250,foco); M=lambda f:cam(cx,cy,1+(z-1)*f,0,sh[0]*f+(cx-540),sh[1]*f+(cy-960)*(1-.55*foco*0))
    im=cv2.warpAffine(GAB,M(.55),(W,H),borderMode=cv2.BORDER_REPLICATE); s,c=S()
    for s_ in(-1,1): mastro(c,540+s_*400,1500,960,b_eua if s_<0 else b_eua,(-250 if 0 else 250),176,t+s_) if s_<0 else (c.save(),c.translate(940,0),c.scale(-1,1),mastro(c,0,1500,960,b_eua,250,176,t+1),c.restore())
    im=poe(im,A(s),M(.75)); im=poe(im,camada(presid,540,900,1.20,t,(0,.05) if t<.74 else (.0,.9),.34 if t<.74 else .30,1.,1. if .3<t<AP else 0.),M(1.))
    im=poe(im,MESAG,M(1.06)); s,c=S(); botao(c,ap); braco_b(c,540,y,3*math.sin(t*39)*(t<AP-.15)); im=poe(im,A(s),M(1.06))
    pul=.55+.25*math.sin(t*9); im=acende(im,(84,86,128),[(540,760,430,(255,232,206),.72),(540,1400,330,(255,70,58),pul+(1.6 if ap else 0)),(980,1200,260,(120,150,255),.25)]); im=soma(im,[(540,1360,260,(120,10,10),pul*.5+ap*1.4)])
    if ap>0: k=max(0,1-(t-AP)/.34); im=cv2.addWeighted(im,1-.55*k,np.full_like(im,(40,30,255)),.55*k,0)
    return im
