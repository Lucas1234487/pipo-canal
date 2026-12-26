# 7 s, variacao da porta: procurando os oculos com eles no rosto. Laco: revira o sofa, desconfia do gato, limpa a lente (e o mundo embaca), poe de volta e continua.
# escondido: a tabela do oculista diz "ta na sua cara"; o cartaz de procura-se tem a foto dele de oculos; o gato aponta; a avo do retrato bate nos oculos dela e para quando ele olha; a Pipo espia de binoculo; ele joga fora um par reserva
from base7 import *
TXT=['eu revirando a casa inteira atrás dos','meus óculos, já desconfiando de todo','mundo, até do gato, sem estranhar nem','um pouco que eu estou enxergando','tudo muito bem']
FX=faixa_txt(TXT); TOPO=FX.shape[0]; E=.78; XP=268; SF,SF2=(150,112,206),(112,78,166); VER=(236,60,84)
def oculosinho(c,x,y,e,g=0.,q=VER,lente=None):
    c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e)
    for s in(-1,1): elip(c,s*42,0,34,34,lente or (220,242,255,.75),0); [ (c.new_path(),c.arc(s*42,0,36,0,7),cor(c,k),c.set_line_width(w),c.stroke()) for w,k in((20,INK),(9,q))]
    [ (risco(c,[(-8,-6),(0,-10),(8,-6)],w,k),[risco(c,[(s*76,-8),(s*104,-22)],w,k) for s in(-1,1)]) for w,k in((20,INK),(9,q))]; c.restore()
def cartaz(c):   # procura-se
    c.save(); c.translate(152,TOPO+176); c.rotate(-.05); ret(c,-104,-138,208,276,3,(248,226,170),9); escreve(c,0,-92,'PROCURA-SE',27,(120,50,40)); ret(c,-70,-74,140,140,2,(214,190,140),6); c.save(); c.rectangle(-67,-71,134,134); c.clip(); c.translate(0,112); c.scale(.33,.33); cabeca(c,0.,(0,0),17,'nada'); aro(c); risco(c,[(-34,-96),(34,-96)],11); c.restore(); escreve(c,0,96,'meus óculos',24,(120,50,40)); escreve(c,0,124,'(vermelhos)',18,(150,80,60)); [elip(c,s*92,-126,6,6,(226,60,60),4) for s in(-1,1)]; c.restore()
def tabela(c):   # exame de vista: T / A N / A S U / A C A R A
    x,y=382,TOPO+34; ret(c,x-92,y,184,272,6,(255,255,255),9); [escreve(c,x,y+h,l,z) for h,l,z in((72,'T',74),(126,'A N',50),(170,'A S U',38),(206,'A C A R A',28))]; risco(c,[(x-70,y+222),(x+70,y+222)],5,(80,180,110)); risco(c,[(x-70,y+236),(x+70,y+236)],5,(226,60,60)); escreve(c,x,y+260,'20/20',15,(140,140,160))
def avo(c,t,olha):   # retrato: bate com o dedo nos proprios oculos, para quando ele olha
    x,y=586,TOPO+146; ret(c,x-88,y-112,176,226,10,(150,96,70),10); ret(c,x-70,y-94,140,190,4,(206,226,214),6); c.save(); c.rectangle(x-68,y-92,136,186); c.clip(); forma(c,[(x-62,y+110),(x-56,y+58),(x,y+38),(x+56,y+58),(x+62,y+110)],(150,92,170),7,.1); [elip(c,x+a,y+b,22,22,(224,224,236),7) for a,b in((-42,-32),(-20,-56),(14,-58),(40,-34))]; elip(c,x,y,48,53,(238,190,160),8); [elip(c,x+s*19,y-8,14,15,(255,255,255),5) for s in(-1,1)]; [elip(c,x+s*19-6,y-4,5,5,INK,0) for s in(-1,1)]; [ (c.new_path(),c.arc(x+s*19,y-8,18,0,7),cor(c,INK),c.set_line_width(6),c.stroke()) for s in(-1,1)]; risco(c,[(x-12,y+30),(x,y+34),(x+12,y+30)],6); c.restore()
    if not olha: b=abs(math.sin(t*9)); tubo(c,[(x+58,y+104),(x+72,y+52),(x+46-5*b,y+8)],17,(238,190,160),6); risco(c,[(x+46-5*b,y+8),(x+38-7*b,y-4)],18,INK); risco(c,[(x+46-5*b,y+8),(x+38-7*b,y-4)],8,(238,190,160))
def sofa(c,t,mexe):
    j=4*math.sin(t*31)*mexe; ret(c,470,1096+j*.4,660,420,56,SF,11); [risco(c,[(x,1140),(x+4,1400)],7,SF2) for x in(700,930)]; [elip(c,x,1240+j*.3,9,9,SF2,5) for x in(600,816,1040)]
def assento(c,t,mexe):
    j=5*math.sin(t*29)*mexe; ret(c,452,1404+j,660,132,40,mc(SF,(255,255,255),.14),11); ret(c,474,1512,640,130,16,SF,11); [ret(c,x,1640,34,52,6,MAE,8) for x in(500,1040)]; tubo(c,[(700,1410+j),(700,1500+j)],8,SF2,0)
    c.save(); c.translate(452,1500); ret(c,-58,-146,118,300,48,SF,11); elip(c,0,-96,36,36,mc(SF,(255,255,255),.2),8); c.restore()
def estante(c):   # prateleira alta: quadro da marca, Pipo e vaso
    ret(c,716,TOPO+246,388,22,4,MAD,9); ret(c,1034,TOPO+246-72,56,72,6,(120,196,190),8); [risco(c,[(1062,TOPO+178),(1062+a,TOPO+120-b)],8,(80,160,90)) for a,b in((-26,0),(0,22),(24,4))]
QR2=[(236,84,96),(92,190,170),(255,206,84),(110,150,230)]
def binoculo(c,x,y): [ (forma(c,[(x+s*17-13,y-14),(x+s*17+13,y-14),(x+s*17+17,y+20),(x+s*17-17,y+20)],(60,60,86),7,.05),elip(c,x+s*17,y+20,16,7,(150,210,240),5)) for s in(-1,1)]; ret(c,x-7,y-8,14,14,3,(60,60,86),5)
def coisa(c,k,x,y,g,e=1.):
    c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e)
    if k==0: forma(c,[(-62,-54),(0,-46),(62,-54),(54,0),(62,54),(0,46),(-62,54),(-54,0)],(255,170,90),9,.1); [risco(c,[(-40,-24+j*24),(40,-24+j*24)],7,(236,120,60)) for j in range(3)]
    if k==1: ret(c,-22,-62,44,124,12,(60,60,84),8); elip(c,0,-42,8,8,(236,60,70),4); [elip(c,-9+18*(j%2),-14+(j//2)*20,5,5,(220,224,236),0) for j in range(6)]
    if k==2: forma(c,[(-16,-56),(18,-56),(18,6),(50,26),(42,54),(-6,48),(-20,22)],(120,210,150),8,.12); risco(c,[(-14,-38),(16,-38)],9,(255,255,255))
    if k==3: forma(c,[(-54,-18),(-20,20),(26,26),(60,-4),(66,-20),(30,0),(-10,-8),(-40,-34)],(255,220,80),8,.16); risco(c,[(60,-8),(70,-22)],10,(120,80,40))
    if k==4: elip(c,0,18,48,30,(255,214,70),8); elip(c,28,-20,26,25,(255,214,70),8); forma(c,[(48,-22),(74,-16),(48,-8)],(250,130,50),6,.05); elip(c,34,-26,4.5,5,INK,0); forma(c,[(-30,8),(4,4),(-4,26),(-26,26)],(240,180,40),6,.16)
    if k==5: oculosinho(c,0,0,.78,0.,(70,150,230))
    if k==6: elip(c,0,0,34,34,(255,255,255),8); [elip(c,a,b,8,8,INK,0) for a,b in((0,0),(-18,-12),(16,-16),(-10,20),(18,14))]
    c.restore()
VOO=[(0,.02,.78),(1,.44,.74),(2,.84,.74),(3,1.24,.74),(4,1.60,.74),(6,5.02,.74),(5,5.44,.80),(2,5.86,.72)]   # coisa, saida, duracao
def caixa(c,frente):
    if not frente: ret(c,14,1600,226,60,4,(150,104,70),8); return
    ret(c,8,1626,238,170,5,(216,170,116),10); escreve(c,127,1708,'JÁ',44,(110,66,50)); escreve(c,127,1756,'OLHEI',44,(110,66,50))
def fundo():
    s,c=S(); ret(c,-20,0,1120,1920,0,(255,216,138),0); [ret(c,x,0,46,1700,0,(255,206,120),0) for x in range(0,1100,92)]; ret(c,-20,CHAO-50,1120,50,0,(255,248,232),8); ret(c,-20,CHAO,1120,260,0,(176,126,96),0); [risco(c,[(0,CHAO+y),(1080,CHAO+y)],5,(150,102,76)) for y in(58,128,206)]; risco(c,[(-20,CHAO),(1100,CHAO)],10); elip(c,640,1806,420,60,(96,176,170),9); elip(c,640,1806,340,42,(140,206,196),0)
    cartaz(c); tabela(c); estante(c); ret(c,736,TOPO+74,168,168,8,(236,176,92),9); ret(c,752,TOPO+90,136,136,3,(255,132,56),6); return A(s)
FU=None
def quadro(t):
    global FU
    if FU is None: FU=fundo()
    im=FU[...,:3].copy(); cava=1. if t<2.22 or t>5.0 else 0.; olha=2.36<t<3.52; semo=3.86<=t<4.62; b=sm(3.80,3.96,t)*(1-sm(4.56,4.68,t)); im=poe_marca(im,755,TOPO+93,130,130,196,t)
    s,c=S(); avo(c,t,olha); im=poe(im,A(s)); im=com_pipo(im,x=970,y=TOPO+246,esc=.215,t=t,boca='reta' if olha else 'sorriso',olhar='dir' if olha else 'esq',pula=0)
    s,c=S(); (binoculo(c,964,TOPO+140) if not olha else None); sofa(c,t,cava); ap=sm(2.62,2.78,t)*(1-sm(3.62,3.76,t)); gatinho(c,878,1112+3*math.sin(t*31)*cava,.98,t,((.72,.15) if not olha else (.75,-.1)),ap,q=(120,112,140),esp=-1,pata=(52+120*ap,-92-74*ap+6*math.sin(t*16)*ap) if ap>.03 else None,boca='mia' if 2.8<t<3.3 else 'nada',pisca=1. if 1.0<t<1.1 or 5.3<t<5.42 else 0.); assento(c,t,cava); caixa(c,False); im=poe(im,A(s))
    if b>.02: im[TOPO:]=cv2.resize(cv2.GaussianBlur(cv2.resize(im[TOPO:],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),.5+6.5*b),(1080,1920-TOPO))
    s,c=S()
    for k,t0,d in VOO:
        for sh in(0,D):
            u=(t+sh-t0)/d
            if 0<=u<1: xx_,yy_=mix(640,110,u),1400*(1-u)+1640*u-2960*u*(1-u); coisa(c,k,xx_,yy_,-u*7.5,1.15)
    im=poe(im,A(s))
    # menino
    y=CHAO-590*E; ol,bo,an,tb,pi,be,bd,fr,ocu,inc=(.7,.35),'reta',False,0.,0.,None,None,True,True,0.; L_=lambda px,py:((px-XP)/E,(py-y)/E)
    if cava: ent=1. if t<2.0 or t>5.2 else (1-sm(2.0,2.22,t)) if t<3 else sm(5.0,5.2,t); q=t*13; inc=.13*ent; bd=[(96,76),(mix(142,228,ent),mix(170,120+22*math.sin(q),ent)),(mix(132,322+34*math.sin(q),ent),mix(262,176+30*math.cos(q),ent))]; be=[(-104,76),(mix(-150,10,ent),mix(170,190-16*math.sin(q),ent)),(mix(-140,300-34*math.sin(q),ent),mix(264,214-30*math.cos(q),ent))]; ol=(.62+.12*math.sin(t*5),.62); bo='torta' if (t*1.4)%1<.5 else 'reta'; tb=.04*math.sin(q)
    elif t<3.60: k=sm(2.36,2.56,t)*(1-sm(3.46,3.58,t)); bd=[(96,76),(mix(142,210,k),mix(170,34,k)),(mix(132,330,k),mix(262,-36+8*math.sin(t*22),k))]; ol,an,bo=(.82,-.12),k>.5,'torta' if t<2.7 else 'grita' if t<3.2 else 'reta'
    elif t<5.0:
        k=sm(3.60,3.80,t)*(1-sm(3.86,4.02,t))+sm(4.44,4.62,t)*(1-sm(4.70,4.90,t)); w=26*math.sin(t*26)*(4.0<t<4.44); ocu=not semo; bd=[(96,76),(mix(156,196,k),mix(170,20,k)),(mix(34+w,140,k),mix(206,-226,k))]; be=[(-104,76),(-160,176),(-20-w*.4,214)]; ol=(.1,.2) if semo else (.0,.1); pi=.52 if semo else 0.; bo='reta'
    s,c=S(); c.save(); c.translate(XP,CHAO); c.rotate(inc); c.translate(0,-590*E); c.scale(E,E); boneco(c,t,0.,0.,ol,bo,an,tb,pi,be,bd,frente=fr,ocu=ocu)
    if semo: k=sm(3.86,4.02,t)*(1-sm(4.44,4.62,t)); hx,hy=bd[-1]; oculosinho(c,mix(68,hx-16,k) if t<4.2 else mix(60,hx-16,k),mix(-226,hy-6,k),1.12*(1-.12*k),.0+.35*k+.1*math.sin(t*26)*k); mao_punho(c,hx+14,hy+16,32,PN)
    c.restore()
    if 2.6<t<3.4:
        for a in(-.5,-.15,.2): r0=150; [risco(c,[(XP+270*1.0+math.cos(a)*30,y-34+math.sin(a)*30),(XP+270+math.cos(a)*62,y-34+math.sin(a)*62)],10)]
    if cava: jj=5*math.sin(t*29); c.save(); c.rectangle(524,1380,700,126); c.clip(); ret(c,452,1404+jj,660,132,40,mc(SF,(255,255,255),.14),11); tubo(c,[(700,1410+jj),(700,1500+jj)],8,SF2,0); c.restore()
    caixa(c,True); im=poe(im,A(s)); im[:TOPO]=poe(im[:TOPO],FX); return im
if __name__=='__main__': cena_7(quadro)
