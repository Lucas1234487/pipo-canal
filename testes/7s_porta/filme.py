# prototipo v2, 6,6 s em laco: texto longo em cima e, embaixo, um quarto cheio de detalhe para achar nas voltas seguintes.
# escondido: o recado colado na parede diz o que ele foi buscar; a Pipo esta entre os bichos da prateleira com a tesoura; a noite inteira passa na janela; o retrato olha para ele; o gato acorda
# python3 filme.py folha saida.jpg t t t | video saida.mkv
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); F0=os.path.dirname(os.path.dirname(P0))+'/fila'; sys.path[:0]=[P0,F0+'/2027-01-09_SA']
from comum import *
FIM=198/30; POR=486; CHAO=1690; T1=96
TXT=['eu entrando no quarto decidido a pegar','uma coisa e, no segundo em que passo','pela porta, meu cérebro apaga o que era,','por que eu levantei e, às vezes,','até quem eu sou']
def faixa7(z=52):
    f=mont(800,z); lh=int(z*1.27); h=T1+lh*len(TXT)+30; s,c=S(1080,h+8); cor(c,INK); c.rectangle(0,0,1080,h+8); c.fill(); cor(c,(255,255,255)); c.rectangle(0,0,1080,h); c.fill(); a=A(s)
    for k,l in enumerate(TXT): q=letra(l,f,INK); hh,w=q.shape[:2]; e=min(1,1016/w); q=cv2.resize(q,None,fx=e,fy=e,interpolation=cv2.INTER_AREA) if e<1 else q; hh,w=q.shape[:2]; y=T1-12+k*lh; a[y:y+hh,540-w//2:540-w//2+w]=poe_l(a[y:y+hh,540-w//2:540-w//2+w],q)
    return a
FX=faixa7(); TOPO=FX.shape[0]; MAD,MAE=(166,108,78),(120,76,56)
def cl(c,x,y,w,h,r,q,b=9): ret(c,x,y,w,h,r,q,b)
def livro(c,x,y,w,h,q): ret(c,x,y-h,w,h,4,q,7); risco(c,[(x+5,y-h*.72),(x+w-5,y-h*.72)],5,mc(q,(255,255,255),.55))
def fundo():
    s,c=S(); ret(c,-20,0,POR+20,1920,0,(88,102,170),0); ret(c,POR,0,700,1920,0,(255,204,148),0)
    [risco(c,[(x,0),(x,1700)],5,(78,92,158)) for x in range(44,POR,92)]; [elip(c,POR+52+(k%6)*104+(k//6%2)*52,TOPO+44+(k//6)*104,8,8,(247,186,124),0) for k in range(72)]
    ret(c,-20,1546,POR+20,150,0,(70,82,146),0); risco(c,[(-20,1546),(POR,1546)],8,(60,70,130))
    ret(c,-20,CHAO,POR+20,300,0,(66,60,110),0); ret(c,POR,CHAO,700,300,0,(198,130,88),0); [risco(c,[(POR,CHAO+y),(1100,CHAO+y)],5,(172,108,72)) for y in(62,132,196)]; risco(c,[(-20,CHAO),(1100,CHAO)],10)
    # corredor: moldura da marca, retrato (olhos animados), cabide, mesinha com vaso, guarda-chuva, tenis
    ret(c,46,TOPO+34,196,196,12,(236,176,92),10); ret(c,64,TOPO+52,160,160,4,(255,255,255),7)
    ret(c,282,TOPO+58,150,196,10,(150,96,70),10); ret(c,298,TOPO+74,118,164,4,(206,226,214),6); forma(c,[(312,TOPO+236),(316,TOPO+196),(356,TOPO+180),(398,TOPO+196),(402,TOPO+236)],(150,92,170),6,.1); elip(c,356,TOPO+134,40,44,(238,190,160),7); [elip(c,x,y,17,17,(224,224,236),6) for x,y in((322,TOPO+104),(342,TOPO+86),(366,TOPO+84),(388,TOPO+102))]; risco(c,[(342,TOPO+162),(356,TOPO+166),(370,TOPO+162)],5)
    ret(c,10,1440,170,26,8,MAD,9); [ret(c,x,1466,20,226,0,MAE,8) for x in(26,144)]; forma(c,[(58,1440),(46,1392),(66,1362),(104,1362),(124,1392),(112,1440)],(80,186,190),9,.1); [ (risco(c,[(85,1364),(x,y)],7,(70,140,80)),elip(c,x,y,20,20,q,7)) for x,y,q in((52,1300,(255,120,140)),(88,1280,(255,214,90)),(122,1306,(255,150,90)))]
    ret(c,392,1560,62,132,10,(120,128,160),9); tubo(c,[(420,1580),(412,1450)],14,(200,60,80),7); c.new_path(); c.arc(398,1448,15,math.pi,0); cor(c,INK); c.set_line_width(22); c.stroke(); c.new_path(); c.arc(398,1448,15,math.pi,0); cor(c,MAE); c.set_line_width(9); c.stroke(); tubo(c,[(438,1580),(444,1476)],12,(70,150,110),7)
    ret(c,440,1196,28,48,5,(240,240,246),6); ret(c,448,1206,12,18,2,(190,196,216),4)
    # quarto: prateleira de baixo com livros, cartaz, mochila, tapete, bola, dinossauro, meia na luminaria
    ret(c,866,TOPO+330,240,24,6,MAD,9)
    ret(c,540,1010,84,112,4,(108,190,214),7); elip(c,582,1056,24,24,(255,240,200),6); risco(c,[(552,1100),(612,1100)],6,(255,255,255))
    c.save(); c.translate(752,1400); c.rotate(.10); ret(c,-13,-330,26,250,6,MAE,8); forma(c,[(-20,-392),(20,-392),(26,-330),(-26,-330)],(92,58,44),8,.05); [elip(c,s*28,-376+k*22,7,6,(240,236,220),5) for s in(-1,1) for k in(0,1)]; forma(c,[(-62,-70),(0,-96),(62,-70),(56,10),(86,120),(60,214),(0,236),(-60,214),(-86,120),(-56,10)],(222,140,70),10,.18); elip(c,0,66,30,30,(80,48,40),7); ret(c,-34,150,68,16,4,(92,58,44),6); [risco(c,[(q,-330),(q,150)],2.4,(250,246,230)) for q in(-7,0,7)]; c.restore()
    elip(c,770,1806,300,54,(232,98,112),9); elip(c,770,1806,236,38,(246,150,140),0); elip(c,770,1806,150,22,(232,98,112),0)
    ret(c,892,1530,220,164,14,(128,82,60),10); ret(c,874,1466,240,104,34,(104,150,232),10); forma(c,[(874,1520),(940,1540),(1000,1516),(1110,1540),(1110,1600),(874,1600)],(84,126,206),9,.12); ret(c,988,1420,130,74,28,(250,250,255),9)
    forma(c,[(548,1690),(540,1590),(566,1546),(626,1546),(648,1590),(642,1690)],(232,92,84),9,.1); ret(c,558,1616,74,52,12,(204,70,66),7); risco(c,[(566,1556),(576,1524),(616,1524),(624,1556)],9)
    elip(c,1010,1768,46,46,(250,250,255),9); [elip(c,1010+a,1768+b,13,13,INK,0) for a,b in((0,0),(-30,-20),(28,-24),(-20,30),(26,26))]
    c.save(); c.translate(590,1826); forma(c,[(-70,16),(-40,-20),(0,-30),(30,-60),(66,-62),(72,-36),(44,-24),(38,12),(20,24),(-50,24)],(110,196,120),8,.16); elip(c,52,-48,5,5,INK,0); [forma(c,[(a,-26-b),(a+12,-46-b),(a+22,-28-b)],(250,190,80),6,.02) for a,b in((-36,0),(-14,6),(6,16))]; c.restore()
    elip(c,860,1862,44,17,(250,250,255),8,-.2); risco(c,[(830,1858),(884,1850)],7,(232,98,112))
    return A(s)
FU=fundo()
def batente():
    s,c=S(); ret(c,POR-32,TOPO-10,64,CHAO+32-TOPO,0,(150,96,70),11); risco(c,[(POR-10,TOPO+20),(POR-10,CHAO)],6,(126,76,54)); ret(c,POR-46,CHAO,92,26,8,(120,72,52),9); return A(s)
BA=batente()
def recado():
    s,c=S(170,170); c.translate(85,85); c.rotate(.07); ret(c,-70,-58,140,118,3,(255,232,96),7); ret(c,-20,-74,40,26,2,(250,250,255),0); a=A(s)
    for t_,z,y in(('pegar a',21,62),('TESOURA',22,90)): l=letra(t_,mont(800,z),(60,50,90)); h,w=l.shape[:2]; a[y:y+h,85-w//2:85-w//2+w]=poe_l(a[y:y+h,85-w//2:85-w//2+w],l)
    return a
RE=recado()
def tesoura(c,x,y,e,g=0.,ab=1.):
    c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); [tubo(c,[(0,0),(s*34*ab,-120)],20,(206,216,232),8) for s in(-1,1)]
    for s in(-1,1): c.new_path(); c.arc(s*36*(.5+.5*ab),54,30,0,7); c.set_line_width(26); cor(c,INK); c.stroke(); c.new_path(); c.arc(s*36*(.5+.5*ab),54,30,0,7); c.set_line_width(12); cor(c,(232,64,84)); c.stroke(); tubo(c,[(0,0),(s*22,28)],16,(232,64,84),7)
    elip(c,0,0,9,9,(255,226,110),6); c.restore()
def balao(c,x,y,e,t,modo):
    if e<.03: return
    c.save(); c.translate(x,y); c.scale(e,e); [elip(c,a,b,r,r,INK,18) for a,b,r in((-64,0,58),(0,-30,74),(66,-2,58),(0,30,64))]; [elip(c,a,b,r,r,(255,255,255),0) for a,b,r in((-64,0,58),(0,-30,74),(66,-2,58),(0,30,64))]; [elip(c,a,b,r,r,(255,255,255),8) for a,b,r in((-46,106,17),(-64,144,10))]
    if modo=='sabe': [risco(c,[(math.cos(a)*62,-14+math.sin(a)*62),(math.cos(a)*(78+5*math.sin(t*12)),-14+math.sin(a)*(78+5*math.sin(t*12)))],8,(255,190,60)) for a in np.arange(7)*math.pi/6-math.pi]; elip(c,0,-16,38,40,(255,224,96),8); ret(c,-17,22,34,30,6,(150,156,180),7); risco(c,[(-12,-8),(-4,-22),(4,-8),(12,-22)],5,(190,120,30))
    else: [elip(c,48*math.cos(q*math.pi/4),48*math.sin(q*math.pi/4)-4,10,10,(70,76,110) if (q/8-t*1.1)%1>.55 else (206,210,226),0) for q in range(8)]
    c.restore()
def guri(c,t,fase,amp,olhar,boca,an=False,tomba=0.,pisca=0.):
    y0=-10*abs(math.sin(fase))*amp
    for s in(1,-1):
        a=.52*math.sin(fase+(0 if s>0 else math.pi))*amp; hx=s*34; kx,ky=hx+150*math.sin(a),300+y0+140*math.cos(a); b=a-.55*max(0,math.sin(fase+(0 if s>0 else math.pi)+1.2))*amp; fx,fy=kx+140*math.sin(b),min(ky+136*math.cos(b),574); tubo(c,[(hx,290+y0),(kx,ky),(fx,fy)],76,mc(PJ,INK,.16) if s>0 else PJ); pe(c,fx,fy+4,0 if amp<.1 else b*.6,t,.92,1)
        if s>0: g=-a; tubo(c,[(96,76+y0),(140+60*math.sin(g),170+y0),(120+110*math.sin(g),262+y0)],62,mc(PJ,INK,.16)); mao_punho(c,120+110*math.sin(g),276+y0,32,PN)
    c.save(); c.translate(0,y0); forma(c,[(-74,0),(74,0),(136,42),(150,170),(140,330),(-140,330),(-150,170),(-136,42)],PJ,10,.12,lambda c:(cor(c,(58,98,184)),c.rectangle(80,-20,200,420),c.fill(),[elip(c,a,b,14,14,(255,226,120),0) for a,b in EST])); c.restore()
    g=.52*math.sin(fase)*amp
    if amp<.1: tubo(c,[(-104,76),(-176,150),(-150,40)] if tomba else [(-104,76),(-150,170),(-140,264)],62,PJ); mao_punho(c,*((-134,2) if tomba else (-140,278)),32,PN)
    else: tubo(c,[(-104,76+y0),(-140+60*math.sin(g),170+y0),(-120+110*math.sin(g),262+y0)],62,PJ); mao_punho(c,-120+110*math.sin(g),276+y0,32,PN)
    tubo(c,[(0,20+y0),(0,-52+y0)],80,PN,10); forma(c,[(-86,2+y0),(-20,50+y0),(0,30+y0),(20,50+y0),(86,2+y0),(60,-22+y0),(-60,-22+y0)],(238,244,255),8,.1); c.save(); c.translate(0,y0); c.rotate(tomba); cabeca(c,t,olhar,17,boca,an,0.,pisca); c.restore()
XA,XB,E=196,716,.78; TP,TV=.80,5.02
def pos(t):
    if t<1.24: u=sm(0,1.24,t)*.65+.35*t/1.24; return mix(XA,XB,u),1.,min(1,t/.12)*min(1,(1.30-t)/.16)
    if t<4.34: return XB,1.,0.
    if t<5.66: u=(t-4.34)/1.32; u=.35*u+.65*sm(0,1,u); return mix(XB,XA,u),-1.,min(1,(t-4.34)/.12)*min(1,(5.72-t)/.16)
    return XA,(-1. if t<6.12 else 1.),0.
def dia(t):   # 0 noite, 1 dia claro: a noite inteira passa enquanto ele tenta lembrar
    return sm(2.7,3.7,t)*(1-sm(4.7,5.9,t))
def janela(c,t):
    d=dia(t); x,y,w,h=566,TOPO+40,178,240; ceu=mc((34,42,100),(140,210,250),d); ret(c,x-16,y-16,w+32,h+32,12,MAE,10); c.save(); c.rectangle(x,y,w,h); c.clip(); cor(c,ceu); c.paint(); cor(c,(255,170,110),.75*math.sin(math.pi*d)); c.rectangle(x,y+h*.5,w,h); c.fill()
    [elip(c,x+a,y+b,3.4,3.4,(255,255,255),0) for a,b in((24,40),(60,90),(120,30),(150,104),(92,140),(30,170))] if d<.4 else 0
    u=(t-1.0)/2.2; elip(c,x+30+u*150,y+150-math.sin(min(1,max(0,u))*math.pi)*96,24,24,(255,240,184),0) if t<3.1 or t>5.6 else 0
    if t>5.6: u=(t-6.6-1.0)/2.2; elip(c,x+30+u*150,y+150,24,24,(255,240,184),0)
    if d>0: k=sm(2.9,4.3,t); [risco(c,[(x+88+math.cos(a)*44,y+h-30-150*k+math.sin(a)*44),(x+88+math.cos(a)*62,y+h-30-150*k+math.sin(a)*62)],8,(255,214,90)) for a in np.arange(10)*math.pi/5+t]; elip(c,x+88,y+h-30-150*k,33,33,(255,214,90),7)
    forma(c,[(x-20,y+h+20),(x+40,y+h-34),(x+100,y+h-8),(x+150,y+h-44),(x+230,y+h+20)],mc((30,50,70),(104,190,110),d),6,.17); c.restore(); risco(c,[(x+w/2,y),(x+w/2,y+h)],8,MAE); risco(c,[(x,y+h/2),(x+w,y+h/2)],8,MAE)
def relogio(c,t):
    x,y=812,TOPO+92; elip(c,x,y,50,50,(255,255,255),10); [risco(c,[(x+math.cos(a)*36,y+math.sin(a)*36),(x+math.cos(a)*41,y+math.sin(a)*41)],5) for a in np.arange(12)*math.pi/6]; h=sm(1.3,4.3,t)*.5+t/6.6*.5; g=2*math.pi*(2*h)+4.19; m=2*math.pi*(24*h); risco(c,[(x,y),(x+math.cos(g-math.pi/2)*21,y+math.sin(g-math.pi/2)*21)],9); risco(c,[(x,y),(x+math.cos(m-math.pi/2)*33,y+math.sin(m-math.pi/2)*33)],6,(214,60,66)); elip(c,x,y,5,5,INK,0)
def urso(c,x,y,e,q): c.save(); c.translate(x,y); c.scale(e,e); [elip(c,s*30,-112,16,16,q,8) for s in(-1,1)]; elip(c,0,-34,40,40,q,9); elip(c,0,-84,44,40,q,9); elip(c,0,-74,19,15,mc(q,(255,255,255),.6),0); [elip(c,s*15,-94,5,6,INK,0) for s in(-1,1)]; elip(c,0,-80,7,5,INK,0); [elip(c,s*36,-34,13,20,q,8,s*.5) for s in(-1,1)]; [elip(c,s*24,-4,18,14,q,8) for s in(-1,1)]; c.restore()
def gato(c,t):
    q=(120,112,140); ac=sm(4.45,4.6,t)*(1-sm(6.2,6.4,t)); x,y=968,1462; g=.5*math.sin(t*2*math.pi/3.3); tubo(c,[(x+66,y-8),(x+104,y-30-14*g),(x+96,y-78-22*g)],22,q,9); forma(c,[(x-72,y+4),(x-60,y-44),(x,y-62),(x+62,y-44),(x+78,y+4)],q,9,.17); hx,hy=x-54,y-34-26*ac
    [forma(c,[(hx+s*36,hy-18),(hx+s*32,hy-58),(hx+s*6,hy-36)],q,8,.03) for s in(-1,1)]; elip(c,hx,hy,42,35,q,9)
    if ac>.5: [elip(c,hx+s*17,hy-4,10,11,(200,240,120),6) for s in(-1,1)]; [elip(c,hx+s*17-3,hy-4,3,8,INK,0) for s in(-1,1)]
    else: [risco(c,[(hx+s*17-9,hy-4),(hx+s*17,hy+2),(hx+s*17+9,hy-4)],6) for s in(-1,1)]
    elip(c,hx,hy+9,5,4,(255,150,160),0); [risco(c,[(hx+s*22,hy+10+k),(hx+s*48,hy+6+k*2.2)],3) for s in(-1,1) for k in(0,6)]
def quadro(t):
    im=FU.copy()[...,:3].copy(); x,lado_,amp=pos(t); y=CHAO-590*E; ol,bo,an,tb,pi=(.55,-.1),'sorriso',False,0.,0.; ve=False
    if TP<=t<TV:
        if t<1.24: ol,bo=(.1,-.2),'o'
        elif t<4.34: k=t-1.24; ve=1.85<k<2.75; ol=(-.8,.1) if .95<k<1.7 else (.75,-.72) if ve else (0,-.75) if k>=2.75 else (0,0); bo='reta_' if k<2.75 else 'medo'; tb=.13*sm(2.7,2.95,k); pi=1. if(.42<k<.52 or .72<k<.82 or 1.74<k<1.84) else 0.
        else: ol,bo=(.4,.45),'reta_'
    elif t>=TV: ol,bo=(.3,-.6),'grita' if t<5.95 else 'sorriso'
    s,c=S(); janela(c,t); relogio(c,t)
    ox=(x-356)/420; [ (elip(c,356+q*15,TOPO+130,9,10,(255,255,255),5),elip(c,356+q*15+5*max(-1,min(1,ox)),TOPO+131,4,4,INK,0)) for q in(-1,1)]      # o retrato acompanha
    ch=0 if t<1.3 else min(4,int((t-1.3)/.42)+1) if t<4.2 else 4 if t<6.3 else 0; corta=(1.3<t<4.7) and not ve
    if ch:                                                         # a tira de bonequinhos de papel cresce
        for q in range(ch): px,py=1010-6*math.sin(t*3+q),TOPO+362+q*46; elip(c,px,py,11,11,(255,255,255),5); risco(c,[(px,py+10),(px,py+32)],8,INK); risco(c,[(px,py+10),(px,py+32)],3,(255,255,255)); risco(c,[(px-18,py+18),(px+18,py+18)],8,INK); risco(c,[(px-18,py+18),(px+18,py+18)],3,(255,255,255))
    urso(c,902,TOPO+322,.86,(196,132,90)); urso(c,1056,TOPO+322,.80,(244,150,176)); gato(c,t); im=poe(im,A(s))
    im=com_pipo(im,x=978,y=TOPO+330,esc=.205,t=t if not ve else 0.,boca='sorriso' if corta else 'reta',olhar='baixo' if corta else 'camera',pula=0)
    s,c=S(); tesoura(c,1000,TOPO+300,.34,.5,.25+.75*abs(math.sin(t*9)) if corta else 1.); im=poe(im,A(s)); im=cola(im,RE,930,1214,.86,-3)
    s,c=S(); c.save(); c.translate(x,y+(-22*abs(math.sin((t-5.05)*9))*(5.05<t<5.4))); c.scale(E*lado_,E); guri(c,t,t*15.5,amp,ol,'nada' if bo=='reta_' else bo,an,tb,pi)
    if bo=='reta_': risco(c,[(-34,-96),(34,-96)],9)
    c.restore(); bx,by=x+(86 if x<520 else -60),y-424
    if t<TP: balao(c,bx,by,1.,t,'sabe')
    elif t<TP+.16: u=(t-TP)/.16; [risco(c,[(bx+math.cos(a)*(60+110*u),by+math.sin(a)*(60+110*u)),(bx+math.cos(a)*(96+150*u),by+math.sin(a)*(96+150*u))],13,(255,255,255)) for a in np.arange(8)*math.pi/4]
    elif 1.5<t<4.5: balao(c,bx,by,min(1.,mola(t,1.5,14,8))*(1-sm(4.36,4.5,t)),t,'carrega')
    elif t>=TV: balao(c,bx,by,mola(t,TV,15,8),t,'sabe')
    im=poe(im,A(s)); im=poe(im,BA); d=dia(t); im=cv2.convertScaleAbs(im,alpha=1.0-.10*(1-d)) if d<1 else im; im[:TOPO]=poe(im[:TOPO],FX); return im
if __name__=='__main__':
    m,o=sys.argv[1:3]
    if m in('folha','grande'): sz,n=((360,640),5) if m=='folha' else ((720,1280),2); F=[cv2.resize(quadro(float(t)),sz,interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]; F+=[F[0]*0]*(-len(F)%n); cv2.imwrite(o,np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]),[1,86])
    else: p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE); [p.stdin.write(quadro(i/30).tobytes()) for i in range(198)]; p.stdin.close(); assert p.wait()==0; print('OK')
