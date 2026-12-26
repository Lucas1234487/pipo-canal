# 7 s, variacao da porta: armario lotado e nada para vestir. Laco: abre, passa roupa por roupa, joga uma, "nada!", fecha, pensa, abre de novo.
# escondido: no vaso nasce mesmo uma camiseta e o gato come; a Pipo pendurada num cabide troca de fantasia; o reflexo no espelho ja esta de terno esperando; convite da festa das 20h e o relogio passando; caixa DOAR vazia; manga presa na porta; a cadeira das roupas
from base7 import *
TXT=['eu abrindo o armário lotado, olhando','roupa por roupa, com toda a atenção,','dizendo que não tenho nada para vestir','e abrindo de novo, para conferir','se nasceu alguma']
FX=faixa_txt(TXT); TOPO=FX.shape[0]; E=.78; X0,X1,Y0,Y1=478,1048,646,1676; MD,MD2,DEN=(214,142,92),(168,102,66),(104,62,70); XP=286
QR=[(236,84,96),(92,190,170),(255,206,84),(140,120,220),(250,150,80),(110,180,240),(244,130,180),(150,200,100),(90,100,160),(240,236,224),(200,80,130),(70,150,150)]
AB,FE=(0.,.3),(3.28,3.62)
def aberto(t): return max(0.,min(1.08,mola(t,-.03,12,9)))*(1-sm(*FE,t)) if t<FE[1] else 0.
def fundo():
    s,c=S(); ret(c,-20,0,1120,1920,0,(248,176,170),0)
    for k in range(10):
        for q in range(9): x,y=30+q*128+(64 if k%2 else 0),TOPO+40+k*128; forma(c,[(x,y-13),(x+13,y),(x,y+13),(x-13,y)],(240,158,154),0,.02)
    ret(c,-20,CHAO-46,1120,46,0,(255,244,232),8); ret(c,-20,CHAO,1120,260,0,(186,122,110),0); [risco(c,[(0,CHAO+y),(1080,CHAO+y)],5,(160,98,92)) for y in(58,128,206)]; [risco(c,[(x,CHAO+a),(x,CHAO+b)],5,(160,98,92)) for x,a,b in((180,0,58),(520,0,58),(900,0,58),(320,58,128),(740,58,128),(120,128,206),(560,128,206),(980,128,206))]; risco(c,[(-20,CHAO),(1100,CHAO)],10)
    # em cima do armario: mala, caixas de chapeu e o quadro da marca
    ret(c,520,Y0-116,196,112,16,(86,136,170),9); ret(c,592,Y0-136,52,24,8,None,9); [ret(c,x,Y0-116,16,112,0,(60,100,134),6) for x in(556,664)]; elip(c,790,Y0-12,56,14,(240,190,90),8); ret(c,734,Y0-72,112,60,4,(240,190,90),8); elip(c,790,Y0-74,60,14,(255,214,120),8)
    ret(c,872,Y0-178,168,168,8,(236,176,92),9); ret(c,888,Y0-162,136,136,3,(110,196,190),6)
    # cadeira das roupas (o monte e animado)
    ret(c,-12,1486,150,20,6,MAD,8); ret(c,-14,1230,18,456,4,MAE,7); [ret(c,x,1504,18,186,4,MAE,7) for x in(-6,108)]
    # convite e tapete
    c.save(); c.translate(346,TOPO+246); c.rotate(.06); ret(c,-56,-66,112,132,4,(255,250,236),7); escreve(c,0,-22,'FESTA',29,(226,60,100)); escreve(c,0,16,'hoje',22); escreve(c,0,50,'20h',30); elip(c,0,-62,9,9,(226,60,60),5); c.restore()
    elip(c,300,1790,250,44,(120,170,200),9); elip(c,300,1790,190,28,(160,204,224),0); return A(s)
def espelho(c,t):   # o reflexo ja esta pronto e esperando
    x,y=148,TOPO+196; elip(c,x,y,122,166,(236,190,96),10); elip(c,x,y,100,144,(196,226,238),7); c.save(); c.new_path(); c.save(); c.translate(x,y); c.scale(97,141); c.arc(0,0,1,0,7); c.restore(); c.clip(); c.translate(x,y+70); c.scale(.40,.40)
    olha=3.7<t<5.2; r=1.15<t<2.3; forma(c,[(-74,0),(74,0),(150,42),(172,190),(160,330),(-160,330),(-172,190),(-150,42)],(44,48,86),10,.12); forma(c,[(-46,-6),(0,120),(46,-6)],(255,255,255),7,.04); tubo(c,[(0,20),(0,-52)],80,PN,10); [forma(c,[(0,24),(s*48,2),(s*48,46)],(232,64,84),8,.1) for s in(-1,1)]
    c.save(); c.rotate(.05*math.sin(t*2)); cabeca(c,t,(0,.75) if r else (.75,.3) if olha else (.35,.1),17,'nada',False,0.,1. if 2.6<t<2.75 or 5.6<t<5.75 else 0.); [risco(c,[(s*126,-318+10),(s*30,-322)],20,(48,30,52)) for s in(-1,1)]; risco(c,[(-34,-96),(34,-96)],9) if not 4.2<t<4.9 else elip(c,0,-94,24,30,(120,20,48),8); c.restore()
    if r: tubo(c,[(130,300),(150,150),(40,96)],60,(44,48,86)); elip(c,60,104,26,30,(255,255,255),8); risco(c,[(60,104),(60,88)],6); risco(c,[(60,104),(72,108)],6)
    c.restore(); risco(c,[(x-70,y-70),(x-30,y-110)],10,(255,255,255,.8)); risco(c,[(x-78,y-34),(x-60,y-56)],8,(255,255,255,.8))
def roupa(c,k,x,y,g=0.,e=1.):
    q=QR[k%12]; tp=(0,1,2,0,4,3,0,1,2,4,3,0)[k%12]; q2=mc(q,INK,.22); cl_=mc(q,(255,255,255),.6); c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); risco(c,[(0,4),(0,-14),(9,-24),(0,-34),(-8,-28)],7)
    def est(c):
        cor(c,q2); c.rectangle(26,-10,90,420); c.fill()
        if k%3==0: [risco(c,[(-90,40+j*44),(90,40+j*44)],13,cl_) for j in range(9)]
        elif k%3==1: [elip(c,-60+(j%4)*38+(19 if (j//4)%2 else 0),40+(j//4)*42,7,7,cl_,0) for j in range(32)]
        else: risco(c,[(0,0),(0,400)],6,q2); [elip(c,10,50+j*56,5,5,cl_,3) for j in range(6)]
    P={0:[(-26,0),(0,10),(26,0),(64,22),(84,120),(50,130),(46,74),(50,310),(-50,310),(-46,74),(-50,130),(-84,120),(-64,22)],1:[(-24,0),(24,0),(36,34),(26,130),(80,392),(-80,392),(-26,130),(-36,34)],2:[(-28,0),(0,16),(28,0),(66,24),(78,250),(48,254),(50,400),(-50,400),(-48,254),(-78,250),(-66,24)],3:[(-26,0),(0,14),(26,0),(62,24),(72,210),(46,214),(48,340),(-48,340),(-46,214),(-72,210),(-62,24)],4:[(-36,4),(36,4),(46,360),(8,360),(0,70),(-8,360),(-46,360)]}[tp]; forma(c,P,q,8,.07,est); c.restore()
def monte(c,t):   # a cadeira: uma peca a mais por volta
    n=7+(1 if t>3.02 else 0)
    for j in range(n):
        y=1478-j*40; g=.10*math.sin(j*2.1); dx=0.
        if j==7 and t>6.30: dx=-190*sm(6.30,6.58,t)
        q=QR[(j*5+2)%12] if j<7 else QR[6]; c.save(); c.translate(60+dx,y); c.rotate(g); forma(c,[(-86,0),(-78,-34),(-20,-44),(44,-38),(84,-26),(88,0),(40,8),(-40,10)],q,8,.16,lambda c,q=q:(cor(c,mc(q,INK,.2)),c.rectangle(30,-60,90,90),c.fill())); c.restore()
        if j%3==1: tubo(c,[(118+dx,y-14),(136+dx,y+24),(130+dx,y+62)],24,q,7)
FANT=[0,1,2,3]
def fantasia(c,k,x,y,t):   # em volta da Pipo (pes em x,y; altura ~170)
    ty=y-150
    if k==0: elip(c,x,ty+12,60,12,(150,92,56),7); forma(c,[(x-34,ty+10),(x-30,ty-34),(x,ty-24),(x+30,ty-34),(x+34,ty+10)],(180,116,72),7,.12); risco(c,[(x-32,ty+2),(x+32,ty+2)],8,(80,40,40))
    if k==1: [ret(c,x+s*21-19,ty+50,38,24,8,INK,0) for s in(-1,1)]; risco(c,[(x-6,ty+58),(x+6,ty+58)],7); forma(c,[(x-10,y-66),(x+10,y-66),(x+15,y-14),(x,y-2),(x-15,y-14)],(226,60,90),6,.04)
    if k==2: ret(c,x-32,ty-56,64,64,4,INK,0); elip(c,x,ty+8,52,9,INK,0); ret(c,x-32,ty-14,64,12,0,(226,60,90),0); [forma(c,[(x,ty+84),(x+s*20,ty+74),(x+s*42,ty+82),(x+s*22,ty+94)],INK,0,.18) for s in(-1,1)]
    if k==3: [elip(c,x+a,ty+b,20,20,(255,120,190),6) for a,b in((-40,26),(-30,-2),(0,-16),(30,-2),(40,26))]; [elip(c,x+s*20,ty+62,17,17,None,8) for s in(-1,1)]
def dentro(c,t,pip):   # pip: desenha a Pipo entre as roupas (camada separada)
    ret(c,X0,Y0,X1-X0,Y1-Y0,14,MD,11); ret(c,X0+20,Y0+22,X1-X0-40,Y1-Y0-52,6,DEN,9); ret(c,X0+20,Y0+66,X1-X0-40,14,6,(200,206,220),6); c.save(); c.rectangle(X0+20,Y0+22,X1-X0-40,Y1-Y0-52); c.clip(); p=-1+14*sm(.42,2.55,t); inc=1+.05*math.exp(-max(0,t)*5)*math.cos(t*19)
    for k in range(12):
        d=k-p; g=.17*math.exp(-(d*d)/1.6)*(1 if d>0 else -1) if .4<t<2.7 else 0.; x=X0+68+k*40-(10*max(0,min(1,-d*.5)) if .4<t<3.2 else 0)
        if k==6 and t>2.62: continue
        roupa(c,k,763+(x-763)*inc,Y0+104,g+.02*math.sin(k*2+t*3*math.exp(-t)),.96)
    c.restore()
def baixo(c,t):   # prateleira das dobradas, sapatos e caixa DOAR
    a,l=X0+24,X1-X0-48; ret(c,a,1286,l,16,3,MD,7)
    for q in range(4):
        for j in range(5): w=112-(j*7)%16; ret(c,a+10+q*130+(j*5)%11,1286-(j+1)*24+3,w,23,8,QR[(q*5+j*3+1)%12],6)
    for x,q in((a+16,(232,64,84)),(a+118,(80,110,190))): [forma(c,[(x+d,1622),(x+d+4,1586),(x+d+30,1582),(x+d+44,1604),(x+d+76,1610),(x+d+78,1624)],q,7,.14) for d in(12,0)]; risco(c,[(x,1624),(x+78,1624)],8,(255,255,255))
    ret(c,a+240,1500,186,126,4,(216,170,116),8); ret(c,a+240,1500,186,26,0,(150,104,70),7); escreve(c,a+333,1588,'DOAR',40,(110,66,50)); [risco(c,[(a+246,1504),pp],2.6,(255,255,255,.9)) for pp in((a+322,1508),(a+300,1548),(a+262,1580))]; [risco(c,[(a+246+r,1506),(a+246+r*.7,1504+r*.6),(a+246,1504+r)],2.6,(255,255,255,.9)) for r in(26,50,72)]
    ret(c,a+16,1330,150,120,8,(120,196,200),8); elip(c,a+91,1390,34,34,(255,240,200),7); [ret(c,a+196+j*62,1322+(j%2)*16,50,130-(j%2)*16,6,QR[(j*4+3)%12],7) for j in range(5)]
def porta_arm(c,u,s):   # s=-1 porta esquerda, 1 porta direita
    hx=X0 if s<0 else X1; w=(X1-X0)/2; th=u*1.98; co=math.cos(th); xf=hx-s*w*co*(1 if co>0 else .40); k=24*math.sin(th); P=[(hx,Y0+8),(xf,Y0+8-k),(xf,Y1-24+k),(hx,Y1-24)]; c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); pinta(c,MD if co>0 else MD2,10)
    if co>.12: a,b=min(hx,xf),max(hx,xf); [ret(c,a+(b-a)*.14,y,(b-a)*.72,h,6,mc(MD,(255,255,255),.16),7) for y,h in((Y0+60,390),(Y0+500,460))]; elip(c,xf+s*24*co,1180,9*co+3,13,(255,226,120),6)
    return xf
def broto(c,t):   # nasce uma camiseta de verdade
    x,y=628,1868; g=sm(.2,3.6,t)*(1-sm(6.12,6.2,t)); h=26+120*g; f=mola(t,3.9,12,6) if 3.9<t<6.12 else 0.; risco(c,[(x,y-60),(x+9*math.sin(t*2),y-60-h*.5),(x+4,y-60-h)],15); risco(c,[(x,y-60),(x+9*math.sin(t*2),y-60-h*.5),(x+4,y-60-h)],6,(90,180,90)); [forma(c,[(x+2,y-74-20*g),(x+s*26*g+s*8,y-96-30*g),(x+s*44*g+s*12,y-78-30*g),(x+s*22*g+s*6,y-68-22*g)],(120,206,110),6,.16) for s in(-1,1)]
    if g>.02: elip(c,x+4,y-66-h,13*(1-min(1,f))+2,17*(1-min(1,f))+2,(255,150,190),6) if f<.95 else None
    if f>.03:
        c.save(); c.translate(x+4,y-86-h); c.scale(f,f); c.rotate(.12*math.sin(t*5)); [risco(c,[(math.cos(a)*62,math.sin(a)*62),(math.cos(a)*78,math.sin(a)*78)],7,(255,240,150)) for a in np.arange(8)*math.pi/4+t]; forma(c,[(-16,-34),(0,-28),(16,-34),(46,-16),(38,8),(26,2),(28,38),(-28,38),(-26,2),(-38,8),(-46,-16)],(255,214,84),8,.06); forma(c,[(0,16),(-13,2),(-7,-9),(0,-3),(7,-9),(13,2)],(236,72,96),5,.14); c.restore()
    forma(c,[(x-48,y-66),(x+48,y-66),(x+36,y),(x-36,y)],(226,112,72),9,.03); ret(c,x-54,y-80,108,24,6,(240,132,88),8)
FU=fundo(); NADA7=letra('nada!',mont(900,92),(255,255,255),11)
def quadro(t):
    im=FU[...,:3].copy(); u=aberto(t); y=CHAO-590*E; x=XP; im=poe_marca(im,891,Y0-159,130,130,196,t)
    s,c=S(); espelho(c,t); relogio2(c,t); monte(c,t); dentro(c,t,None) if u>.01 else ret(c,X0,Y0,X1-X0,Y1-Y0,14,MD,11); im=poe(im,A(s))
    if u>.01:
        k=0 if t<1.0 else 1 if t<1.72 else 2 if t<2.42 else 3; px,py=930,1196; olha=1.9<t<2.5; s,c=S(); risco(c,[(px,Y0+72),(px,Y0+60),(px+9,Y0+50)],7); risco(c,[(px-62,py-86),(px,Y0+80),(px+62,py-86)],8,INK,.02); im=poe(im,A(s)); im=com_pipo(im,x=px,y=py,esc=.225,t=0. if olha else t,boca='reta' if olha else 'sorriso',olhar='camera' if olha else 'esq',pula=0)
        s,c=S(); fantasia(c,k,px,py,t)
        for tz in(1.0,1.72,2.42):
            v=(t-tz)/.16
            if 0<=v<1: [risco(c,[(px+math.cos(a)*(50+40*v),py-90+math.sin(a)*(50+40*v)),(px+math.cos(a)*(70+60*v),py-90+math.sin(a)*(70+60*v))],8,(255,255,255)) for a in np.arange(8)*math.pi/4]
        baixo(c,t); im=poe(im,A(s))
    s,c=S(); xe=porta_arm(c,u,-1); xd=porta_arm(c,u,1)
    if FE[1]-.06<t<6.5: g=sm(FE[1]-.06,FE[1]+.1,t)*(1-sm(6.4,6.5,t)); tubo(c,[(763,1010),(763+34*g,1016+6*math.sin(t*6)*math.exp(-(t-3.6)*1.2)),(763+44*g,1010+84*g)],30,QR[0],8); elip(c,763+44*g,1014+88*g,18,10,mc(QR[0],INK,.25),6)
    if 0<=t<.75: v=t/.75; sx,sy=700+320*v,1000-420*v+900*v*v; c.save(); c.translate(sx,sy); c.rotate(v*7); forma(c,[(-14,-44),(16,-44),(16,4),(40,20),(34,42),(-4,38),(-16,16)],(255,255,255),7,.12); risco(c,[(-12,-30),(14,-30)],8,(236,84,96)); c.restore()
    im=poe(im,A(s))
    # menino
    ol,bo,an,tb,pi,bd,be,fr=(.8,.05),'reta',False,0.,0.,None,None,False; L_=lambda px,py:((px-x)/E,(py-y)/E); braco=lambda px,py,s_=1:[(s_*96+(0 if s_>0 else -8),76),((px-x)/E*.5+s_*34,((py-y)/E+76)/2+34),L_(px,py)]
    if t<.40: bo='o'; bd=braco(min(560,xe+30) if u<.6 else 540,1180); fr=True
    elif t<2.58: k=sm(.42,2.5,t); bd=braco(570+130*k+16*math.sin(t*17),Y0+300+14*math.sin(t*11)); fr=True; ol=(.62+.3*k,-.42+.10*math.sin(t*6)); pi=1. if 1.30<t<1.38 or 2.0<t<2.08 else 0.
    elif t<3.0: k=sm(2.58,2.92,t); bd=[(96,76),(150-10*k,-30),(190-250*k,-60-130*math.sin(k*math.pi))]; fr=True; ol=(.2,-.3); bo='torta'
    elif t<3.30: k=sm(3.0,3.1,t); bd=[(96,76),(190,120),(230,20-20*k)]; be=[(-104,76),(-196,120),(-232,20-20*k)]; bo='grita'; ol=(0,-.1); fr=True; tb=.05*math.sin(t*40)
    elif t<3.80: bd=braco(max(520,min(xe,600))-4,1150); be=[(-104,76),(-70,170),L_(max(500,min(xe,580))-26,1230)]; fr=True; ol,bo=(.7,.1),'reta'
    elif t<5.25: be=[(-104,76),(-196,150),(-112,214)]; bd=[(96,76),(150,150),(36,-26)] if t<4.8 else None; fr=True; ol=(-.25,-.75) if t<4.5 else (-.6,.0); bo='torta'; pi=1. if 4.42<t<4.52 else 0.
    elif t<5.95: ol,bo,tb=(.85,-.1),'o' if t>5.5 else 'reta',.04
    else: k=sm(5.95,6.3,t); bd=[(96,76),(mix(142,180,k),mix(170,110,k)),(mix(132,(560-x)/E,k),mix(262,(1180-y)/E,k))]; fr=True; ol,bo=(.8,.0),'sorriso'
    s,c=S()
    if 2.60<t<3.04: k=(t-2.6)/.44; roupa(c,6,mix(x+150,66,k),mix(900,1150,k)-430*math.sin(math.pi*k)*.55,-k*5.5,.62)
    c.save(); c.translate(x,y); c.scale(E,E); boneco(c,t,0.,0.,ol,bo,an,tb,pi,be,bd,frente=fr); c.restore()
    broto(c,t); cm=sm(6.02,6.14,t)*(1-sm(6.32,6.5,t)); gatinho(c,800-128*cm,1886-24*cm,.92,t,(-.75,-.1 if t<3.9 else -.45) if cm<.2 else (-.3,.2),sm(3.7,4.1,t)*(1-sm(6.3,6.5,t)),q=(236,150,84),boca='mia' if 3.95<t<4.3 or .3<cm<.99 else 'nada',pisca=1. if 1.4<t<1.5 or 6.36<t<6.55 else 0.); im=poe(im,A(s)); im=cola(im,NADA7,x+30,y-398,mola(t,3.0,18,9)*(1-sm(3.40,3.48,t)),-5) if 3.0<t<3.48 else im; im[:TOPO]=poe(im[:TOPO],FX); return im
def relogio2(c,t):
    x,y=346,TOPO+92; elip(c,x,y,54,54,(255,255,255),10); [risco(c,[(x+math.cos(a)*38,y+math.sin(a)*38),(x+math.cos(a)*44,y+math.sin(a)*44)],5) for a in np.arange(12)*math.pi/6]; m=2*math.pi*t/D; h=2*math.pi*(8/12)+m/12*0+.0; risco(c,[(x,y),(x+math.cos(h-math.pi/2)*22,y+math.sin(h-math.pi/2)*22)],9); risco(c,[(x,y),(x+math.cos(m-math.pi/2)*36,y+math.sin(m-math.pi/2)*36)],6,(214,60,66)); elip(c,x,y,5,5,INK,0)
if __name__=='__main__': cena_7(quadro)
