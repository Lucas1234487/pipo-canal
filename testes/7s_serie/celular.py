# 7 s, variacao da porta: procurando o celular com a lanterna do celular. Laco: ilumina embaixo do sofa, o celular toca na mao, ele atende ("agora nao, vo, perdi o celular!"), desliga e continua.
# escondido embaixo do sofa: a tesoura que ele esqueceu na porta, os oculos reserva, o rato com o queijo da geladeira, o quarto da Pipo e um monstro que so mostra os olhos no escuro; quem liga e a avo do retrato
from base7 import *
import oculos as O
TXT=['eu procurando meu celular pela casa','toda, já nervoso, pedindo para alguém','me ligar, iluminando embaixo do sofá','com a lanterna, que, aliás, é a','lanterna do meu celular']
FX=faixa_txt(TXT); TOPO=FX.shape[0]; E=.78; XP=236; SF,SF2=O.SF,O.SF2; BS=1424; PIS=1690; TOCA,ATE,DES=2.50,3.12,5.36   # base do sofa; toca, atende, desliga
def sofa_n(c,t):
    ret(c,470,960,660,360,56,SF,11); [risco(c,[(x,1004),(x+4,1270)],7,SF2) for x in(700,930)]; [elip(c,x,1110,9,9,SF2,5) for x in(600,816,1040)]
def sofa_f(c):
    ret(c,452,1276,660,104,36,mc(SF,(255,255,255),.14),11); ret(c,474,1366,640,58,14,SF,11); tubo(c,[(700,1284),(700,1360)],8,SF2,0); [ret(c,x,BS,36,PIS+22-BS,8,MAE,9) for x in(486,1030)]; c.save(); c.translate(452,1372); ret(c,-58,-146,118,200,48,SF,11); elip(c,0,-96,36,36,mc(SF,(255,255,255),.2),8); c.restore()
def vela(c,x,y): pass
def retrato(c,t,fala):   # a avo esta no telefone: e ela que liga
    x,y=640,TOPO+150; ret(c,x-96,y-118,192,240,10,(150,96,70),10); ret(c,x-78,y-100,156,204,4,(206,226,214),6); c.save(); c.rectangle(x-76,y-98,152,200); c.clip(); forma(c,[(x-68,y+120),(x-60,y+64),(x,y+42),(x+60,y+64),(x+68,y+120)],(150,92,170),7,.1); [elip(c,x+a,y+b,23,23,(224,224,236),7) for a,b in((-44,-32),(-22,-58),(14,-60),(42,-34))]; elip(c,x,y,50,55,(238,190,160),8); [elip(c,x+s*20,y-8,14,15,(255,255,255),5) for s in(-1,1)]; [elip(c,x+s*20-6,y-3,5,5,INK,0) for s in(-1,1)]
    (elip(c,x-4,y+30,11,9+5*math.sin(t*17),(120,20,48),6) if fala else risco(c,[(x-14,y+30),(x,y+35),(x+14,y+30)],6)); c.restore()
    c.save(); c.translate(x+56,y+4); c.rotate(.16); ret(c,-14,-36,28,72,7,(50,54,84),6); c.restore(); tubo(c,[(x+66,y+100),(x+84,y+58),(x+62,y+20)],19,(150,92,170),6); mao_punho(c,x+60,y+18,15,(238,190,160),6)
def bolha_chama(c,x,y,t): [ (c.new_path(),c.arc(x,y,r,-.9+.0,.55),cor(c,k),c.set_line_width(w),c.stroke()) for r in(66+6*math.sin(t*40),100+6*math.sin(t*40)) for w,k in((20,INK),(10,(255,236,120)))]; [ (c.new_path(),c.arc(x,y,r,math.pi-.55,math.pi+.9),cor(c,k),c.set_line_width(w),c.stroke()) for r in(66+6*math.sin(t*40),100+6*math.sin(t*40)) for w,k in((20,INK),(10,(255,236,120)))]
def cel(c,x,y,g,liga,t,e=1.):   # celular com a tela para nos e a lanterna acesa na ponta de cima
    c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); ret(c,-40,-78,80,156,16,(44,48,76),9); ret(c,-30,-64,60,126,8,(90,226,130) if liga else (120,190,250),5)
    if liga: escreve(c,0,-16,'vó',34); elip(c,0,32,17,17,(255,255,255),5); risco(c,[(-8,30),(0,38),(9,26)],6,(60,180,90))
    else: [ret(c,-20+q%2*24,-50+q//2*26,16,16,4,((255,120,120),(255,220,110),(150,230,140),(200,160,255),(255,170,90),(255,255,255))[q],3) for q in range(6)]
    elip(c,24,-84,10,8,(255,255,220),6); c.restore()
def rato(c,x,y,t,luz):
    c.save(); c.translate(x,y); q=(176,172,196); tubo(c,[(40,-10),(74,-20),(84,-48+6*math.sin(t*5))],7,(255,170,180),5); forma(c,[(-40,0),(-44,-40),(-10,-70),(34,-46),(44,0)],q,8,.17); [elip(c,s*24-6,-98,18,18,q,7) for s in(-1,1)]; [elip(c,s*24-6,-98,9,9,(255,170,180),0) for s in(-1,1)]; elip(c,-6,-70,32,28,q,8); [elip(c,s*12-6,-74,5,7 if luz else 1.5,INK,0) for s in(-1,1)]; elip(c,-6,-60,5,4,(255,130,150),0); forma(c,[(-66,0),(-66,-34),(-22,-46),(-16,0)],(255,206,80),7,.03); [elip(c,a,b,r,r,(222,160,50),4) for a,b,r in((-50,-14,7),(-32,-26,5))]; c.restore()
def monstro(c,x,y,t,luz):   # no escuro, so os olhos
    q=(96,196,190); c.save(); c.translate(x,y)
    P=[(math.cos(a)*(74+(10 if k%2 else -4)),-82+math.sin(a)*(82+(10 if k%2 else -4))) for k,a in enumerate(np.arange(26)*2*math.pi/26)]; forma(c,P,q,9,.05); [forma(c,[(s*34-12,-150),(s*44,-196),(s*34+16,-146)],(255,220,120),7,.05) for s in(-1,1)]
    risco(c,[(-24,-46),(0,-34),(24,-46)],8); [ret(c,a,-46,11,13,2,(255,255,255),4) for a in(-14,4)]; tubo(c,[(58,-60),(88,-104-10*math.sin(t*12)),(84,-130-12*math.sin(t*12))],20,q,7) if luz else None; c.restore()
def olhos_m(c,x,y,luz,t): p=1. if 1.9<t%D<2.0 else 0.; [olho(c,x+s*26,y-96,22,25,-.6 if not luz else 0,.0,9,p,7) for s in(-1,1)]
def cama(im,t,luz):   # o quarto da Pipo: caixa de fosforo
    x,y=576,PIS+6; s,c=S(); ret(c,x-84,y-150,16,150,4,(214,90,80),7); im=poe(im,A(s)); im=com_pipo(im,x=x-26,y=y-16,esc=.165,t=t,boca='reta' if luz else 'sorriso',olhar='camera',pula=0)
    s,c=S(); my=y-100-(26 if luz else 0); risco(c,[(x-66,my),(x+14,my)],7,(90,60,140)); [forma(c,[(x-26+s_*17-15,my-9),(x-26+s_*17+15,my-9),(x-26+s_*17+11,my+13),(x-26+s_*17-11,my+13)],(150,110,220),5,.12) for s_ in(-1,1)]
    forma(c,[(x-72,y-58),(x-20,y-66),(x+40,y-56),(x+84,y-60),(x+84,y-8),(x-72,y-8)],(255,160,190),8,.08); [elip(c,x+a,y-34+b,6,6,(255,255,255),0) for a,b in((-46,4),(-14,-8),(18,8),(50,-6))]; ret(c,x-86,y-20,176,26,5,(250,206,120),8); escreve(c,x+4,y-1,'FÓSFOROS',19,(200,60,60))
    if not luz:
        for k in range(2): u=(t*.6+k*.5)%1; escreve(c,x+34+26*u,y-104-54*u,'z',20+16*u,(255,255,255))
    return poe(im,A(s))
def embaixo(im,t,sx,acesa):
    L=lambda x,r=120:acesa and abs(sx-x)<r
    s,c=S(); tesoura(c,712,PIS-24,.52,1.75,.7); oculosinho2(c,806,PIS+6); monstro(c,980,PIS+6,t,L(980)); rato(c,884,PIS+10,t,L(884)); [elip(c,x,y,r,r*.8,(190,180,190),5) for x,y,r in((700,PIS+4,12),(716,PIS+8,9),(930,PIS+14,10))]; im=poe(im,A(s)); return cama(im,t,L(576))
def oculosinho2(c,x,y): O.oculosinho(c,x,y-26,.52,-.12,(70,150,230))
def fundo():
    s,c=S(); ret(c,-20,0,1120,1920,0,(255,216,138),0); [ret(c,x,0,46,1700,0,(255,206,120),0) for x in range(0,1100,92)]; ret(c,-20,PIS-54,1120,54,0,(255,248,232),8); ret(c,-20,PIS,1120,260,0,(176,126,96),0); [risco(c,[(0,PIS+y),(1080,PIS+y)],5,(150,102,76)) for y in(58,128,206)]; risco(c,[(-20,PIS),(1100,PIS)],10)
    ret(c,844,TOPO+40,184,184,8,(236,176,92),9); ret(c,860,TOPO+56,152,152,3,(255,132,56),6)
    x,y,w,h=52,TOPO+38,250,330; ret(c,x-16,y-16,w+32,h+32,12,MAE,10); ret(c,x,y,w,h,2,(38,46,108),0); elip(c,x+176,y+86,40,40,(255,244,200),0); elip(c,x+160,y+76,34,34,(38,46,108),0); [elip(c,x+a,y+b,4,4,(255,255,255),0) for a,b in((30,40),(80,90),(110,30),(40,150),(210,190),(140,210))]; c.save(); c.rectangle(x,y,w,h); c.clip(); forma(c,[(x-20,y+h+20),(x-20,y+h-60),(x+60,y+h-96),(x+130,y+h-50),(x+200,y+h-100),(x+w+20,y+h-50),(x+w+20,y+h+20)],(26,34,70),6,.17); c.restore(); risco(c,[(x+w/2,y),(x+w/2,y+h)],9,MAE); risco(c,[(x,y+h/2),(x+w,y+h/2)],9,MAE); ret(c,x-26,y+h+2,w+52,22,5,MAD,9)
    return A(s)
FU=None; qy,qx=np.mgrid[0:480,0:270].astype(np.float32)*4+2
def feixe(px,py,sx,sy,rx,ry,g=1.):   # mapa de luz (0 a 1) em 1/4 do tamanho: mancha + cone
    m=np.clip(1.25-((qx-sx)/rx)**2-((qy-sy)/ry)**2,0,1); dx,dy=sx-px,sy-py; L2=dx*dx+dy*dy; u=np.clip(((qx-px)*dx+(qy-py)*dy)/L2,0,1); d=np.abs((qx-px)*dy-(qy-py)*dx)/math.sqrt(L2); lar=10+u*min(rx,ry)*.95; cone=np.clip(1.15-(d/lar)**2,0,1)*(u>0)*(u<1); return np.maximum(m,cone*.72)*g
def quadro(t):
    global FU
    if FU is None: FU=fundo()
    im=FU[...,:3].copy(); y0=PIS-590*E; toca=TOCA<=t<ATE; fala=ATE+.12<t<DES-.1; sobe=sm(ATE-.02,ATE+.26,t)*(1-sm(DES-.04,DES+.24,t))
    # varredura da lanterna embaixo do sofa
    sx=mix(610,1000,sm(-.35,1.35,t)-sm(-.35,1.35,0)*(1-t/1.35 if t<1.35 else 0)) if t<1.62 else mix(1000,770,sm(1.62,2.3,t)) if t<DES else mix(700,596,sm(5.55,6.15,t))+14*sm(6.15,6.6,t); sx+=(9*math.sin(t*61) if toca else 5*math.sin(t*7)*(1-abs(1-min(2,t/D*2)))); sy=1580+(5*math.sin(t*57) if toca else 0)
    im=poe_marca(im,863,TOPO+59,146,146,220,t); s,c=S(); retrato(c,t,fala or toca); sofa_n(c,t); gat=(min(1,max(-1,(sx-760)/260))*.8,.6) if sobe<.5 else (-.8,-.1); gatinho(c,860,980,.96,t,gat,.5+.5*toca,pisca=1. if 1.1<t<1.2 or 4.3<t<4.42 else 0.); im=poe(im,A(s))
    s,c=S(); cor(c,(206,150,128)); c.rectangle(486,BS,560,PIS-BS); c.fill(); cor(c,(176,122,108)); c.rectangle(486,BS,560,46); c.fill(); im=poe(im,A(s)); ac=sobe<.4; im=embaixo(im,t,sx,ac); s,c=S(); sofa_f(c); im=poe(im,A(s))
    # braco e celular
    ag=170*(1-sobe); inc=.10*(1-sobe); treme=7*math.sin(t*88) if toca else 0.; hx,hy=mix(404,398,sobe)+treme,mix(1500,1052,sobe)
    lx,ly=(hx+18,hy-60) if sobe>.5 else (hx+40,hy+4); px_,py_=lx,ly; tx,ty=mix(sx,642,sobe),mix(sy,TOPO+168,sobe); F=feixe(px_,py_,tx,ty,mix(158,176,sobe),mix(132,176,sobe)); K=cv2.GaussianBlur(cv2.resize(F,(1080,1920),interpolation=cv2.INTER_LINEAR),(0,0),5)[...,None]; ESC=np.array([.50,.36,.33],np.float32); im=np.clip(im.astype(np.float32)*(ESC+(1-ESC)*K)+K*np.array([16,34,44],np.float32),0,255).astype(np.uint8)
    # olhos que brilham no escuro: gato e monstro
    s,c=S(); olhos_m(c,980,PIS+6,ac and abs(sx-980)<120,t); al=.5+.5*toca
    if not(1.1<t<1.2 or 4.3<t<4.42): [(elip(c,860+k*33,807,22,24,(214,250,120),7),elip(c,860+k*33+gat[0]*10.5,807+gat[1]*10.5,6+8*al,15+3*al,INK,0),elip(c,860+k*33+gat[0]*10.5-4,800+gat[1]*10.5,4,4,(255,255,255),0)) for k in(-1,1)]
    im=poe(im,A(s))
    # menino, mais claro que o quarto
    ol,bo,an,pi=(.85,.62),'reta',False,0.
    if t<TOCA: bo='torta' if t<1.6 else 'reta'; pi=1. if .9<t<1.0 else 0.; ol=(.62+.30*min(1,max(0,(sx-560)/440)),.62)
    elif t<ATE: ol,bo=(.8,.75),'o'
    elif t<DES: ol,an,bo=(.55,-.35) if t<4.6 else (0,-.1),True,'grita' if int(t*7)%2 and fala else 'reta'
    elif t<5.9: ol,bo=(.4,.6),'reta'
    s,c=S(); c.save(); c.translate(XP,PIS); c.rotate(inc); c.translate(0,-(590-ag)*E); c.scale(E,E); ca,sa=math.cos(-inc),math.sin(-inc); vx,vy=hx-XP,hy-PIS; lx2,ly2=(vx*ca-vy*sa)/E,(vx*sa+vy*ca)/E+(590-ag); be=[(-104,76),(-190,150),(-110,226)] if sobe<.5 else [(-104,76),(-190,40+20*math.sin(t*15)),(-216,-40+30*math.sin(t*15))]
    boneco(c,t,0.,0.,ol,bo,an,.05*sobe,pi,be,[(96,76),((96+lx2)/2+mix(20,70,sobe),(76+ly2)/2+mix(10,40,sobe)),(lx2,ly2)],frente=False,ag=ag,mao=True); c.restore(); men=A(s); men[...,:3]=cv2.multiply(men[...,:3],(.92,.80,.78,0)); im=poe(im,men)
    s,c=S(); cel(c,hx,hy,mix(1.36,.16,sobe),toca or fala,t,.86); mao_punho(c,hx-6,hy+18,28,mc(PN,(20,20,60),.12)); (bolha_chama(c,hx,hy,t) if toca else None); im=poe(im,A(s))
    if ATE+.2<t<DES+.02:
        e=mola(t,ATE+.2,15,9)*(1-sm(DES-.10,DES+.02,t)); im=cola(im,FALA,XP+500,TOPO+438,e*.93,-2)
    im[:TOPO]=poe(im[:TOPO],FX); return im
def _fala():
    s,c=S(640,300); forma(c,[(60,196),(26,288),(150,214)],(255,255,255),10,.03); ret(c,14,14,606,200,56,(255,255,255),10); forma(c,[(74,186),(44,264),(146,200)],(255,255,255),0,.03); a=A(s)
    for l,y in(('agora não, vó,',34),('perdi o celular!',110)): q=letra(l,mont(800,66),INK); h,w=q.shape[:2]; a[y:y+h,317-w//2:317-w//2+w]=poe_l(a[y:y+h,317-w//2:317-w//2+w],q)
    return a
FALA=_fala()
if __name__=='__main__': cena_7(quadro)
