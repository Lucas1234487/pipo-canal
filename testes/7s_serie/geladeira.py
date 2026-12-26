# 7 s, variacao da porta: a quarta vez na geladeira. Laco: abre, olha, nao tem nada, fecha, anda, volta.
# escondido: o pudim esta la e a Pipo come enquanto ele olha para outro lado; pote de sorvete com feijao; rato no queijo; os vizinhos abrem a geladeira na mesma hora; os imas mudam de NADA para DE NOVO; o gato ganha e perde a esperanca
from base7 import *
TXT=['eu abrindo a geladeira pela quarta vez','em dez minutos, olhando tudo de novo','com muita calma, como se, desde a','última vez, alguém tivesse colocado','lá dentro o que eu quero comer']
FX=faixa_txt(TXT); TOPO=FX.shape[0]; E=.78; X0,X1,Y0,Y1,YP=600,1010,640,1672,896; GE,GE2=(238,84,84),(176,48,66)
AB,FE=(0.,.34),(3.12,3.36)
def aberto(t): return max(0.,min(1.12,mola(t,-.02,11,9)))*(1-sm(*FE,t)) if t<FE[1] else 0.
def fundo():
    s,c=S(); ret(c,-20,0,1120,1920,0,(120,190,178),0); [risco(c,[(0,y),(1080,y)],5,(98,166,156)) for y in range(1100,1690,98)]; [risco(c,[(x+(49 if k%2 else 0),1100+k*98),(x+(49 if k%2 else 0),1198+k*98)],5,(98,166,156)) for k in range(6) for x in range(0,1100,98)]; ret(c,-20,1070,1120,30,0,(236,220,186),8)
    ret(c,-20,CHAO,1120,260,0,(238,226,204),0)
    for k in range(4):
        for q in range(14):
            if (k+q)%2: x0,x1=540+(q*84-540)*(1+k*.10),540+((q+1)*84-540)*(1+k*.10); x2,x3=540+(q*84-540)*(1+(k+1)*.10),540+((q+1)*84-540)*(1+(k+1)*.10); c.new_path(); [c.line_to(*p) for p in((x0,CHAO+k*58),(x1,CHAO+k*58),(x3,CHAO+(k+1)*58),(x2,CHAO+(k+1)*58))]; c.close_path(); cor(c,(96,92,130)); c.fill()
    risco(c,[(-20,CHAO),(1100,CHAO)],10); ret(c,-20,CHAO-34,560,34,0,(236,220,186),8)
    # bancada com pia, escorredor e cafeteira
    ret(c,-20,1330,176,360,4,(222,142,92),9); ret(c,-30,1296,204,40,6,(246,238,226),9); ret(c,60,1400,62,14,6,(120,76,56),6); risco(c,[(28,1296),(28,1226),(76,1226),(76,1246)],15,INK); risco(c,[(28,1296),(28,1226),(76,1226),(76,1246)],6,(206,214,226))
    ret(c,360,560,196,20,4,MAD,8); [ (ret(c,x,560-h,w,h,8,q,7),ret(c,x-3,560-h-12,w+6,16,5,(240,236,226),6)) for x,w,h,q in((374,48,70,(255,190,90)),(430,44,56,(196,120,90)),(484,54,84,(150,200,120)))]; escreve(c,396,535,'sal',20); escreve(c,452,540,'café',16,(255,255,255)); escreve(c,511,525,'doce',19)
    ret(c,738,TOPO+12,168,168,8,(236,176,92),9); ret(c,754,TOPO+28,136,136,3,(255,132,56),6); return A(s)
def vizinhos(c,t):   # predio da frente: quase todo mundo com a geladeira aberta
    x,y,w,h=44,TOPO+36,286,330; ret(c,x-16,y-16,w+32,h+32,10,(246,238,226),10); c.save(); c.rectangle(x,y,w,h); c.clip(); cor(c,(30,36,88)); c.paint(); elip(c,x+246,y+42,22,22,(255,240,190),0); elip(c,x+236,y+36,20,20,(30,36,88),0); [elip(c,x+a,y+b,3,3,(255,255,255),0) for a,b in((20,30),(66,16),(120,40),(170,20),(206,70))]
    cor(c,(62,56,104)); c.rectangle(x+18,y+86,w-36,h); c.fill(); ret(c,x+18,y+86,w-36,h,2,None,7)
    for k in range(9):
        a,b=x+38+(k%3)*76,y+108+(k//3)*76; f=(t/D+(.0,.62,.31,.5,.12,.8,.4,.2,.9)[k])%1; ab=k not in(2,) and f<.5; ret(c,a,b,54,52,3,(214,240,255) if ab else (44,42,84),6)
        if ab: q=.5+.5*math.sin(t*3+k); ret(c,a+34,b+8,16,44,2,(255,255,255),4); elip(c,a+18,b+22+2*q,8,9,INK,0); tubo(c,[(a+18,b+36+2*q),(a+18,b+52)],15,INK,0); risco(c,[(a+20,b+36),(a+35,b+34)],5)
        elif k==2: elip(c,a+27,b+30,13,11,(255,120,90),0); elip(c,a+27,b+27,7,6,(255,220,120),0)
    c.restore(); risco(c,[(x+w/2,y),(x+w/2,y+h)],8,(246,238,226)); risco(c,[(x,y+h*.42),(x+w,y+h*.42)],8,(246,238,226))
IMA=[(255,214,90),(110,200,255),(150,230,120),(255,150,190),(200,160,255),(255,170,90),(120,230,210)]
def imas(c,t):   # letras coloridas: caem e viram outra palavra
    novo=FE[1]<=t<6.5; t0=FE[1] if novo else (6.5 if t>=6.5 else 6.5-D); w='DE NOVO?' if novo else 'NADA'; L=[k for k in w if k!=' ']; u=t-t0; P=[(-62,-34),(-8,-30),(-108,36),(-46,40),(12,34),(72,40),(132,36)] if novo else [(-120,0),(-40,6),(40,-4),(120,4)]
    for k,l in enumerate(L): d=max(0,1-u/.24); x,y=P[k][0],P[k][1]-90*d*d*(1+k%3*.4); escreve(c,(X0+X1)/2+x+3,YP-122+y+22,l,64 if novo else 78,INK,.10*math.sin(k*2.3)+d*1.2); escreve(c,(X0+X1)/2+x,YP-122+y+18,l,64 if novo else 78,IMA[k%7],.10*math.sin(k*2.3)+d*1.2)
def pudim(c,x,y,n):   # n = quanto sobrou
    elip(c,x,y,58,13,(250,250,255),6)
    if n<.05: elip(c,x-8,y-3,16,5,(170,90,40),0); return
    c.save(); c.rectangle(x-70,y-90,18+104*n,100); c.clip(); forma(c,[(x-44,y-4),(x-30,y-58),(x+30,y-58),(x+44,y-4)],(250,206,110),7,.06); forma(c,[(x-34,y-46),(x-29,y-60),(x,y-66),(x+29,y-60),(x+34,y-46),(x+14,y-36),(x+2,y-44),(x-14,y-34)],(150,74,34),6,.16); c.restore()
    if n<.95: risco(c,[(x-52+104*n,y-6),(x-46+104*n,y-26),(x-54+104*n,y-44)],7)
def pote(c,x,y,w,h,q,tampa): ret(c,x,y-h,w,h,8,q,7); ret(c,x-5,y-h-12,w+10,18,6,tampa,7)
def miolo(c,t,n):   # dentro da geladeira
    a,b,l,h=X0+24,YP+22,X1-X0-48,Y1-YP-52; ret(c,X0,YP,X1-X0,Y1-YP,18,GE,10); ret(c,a,b,l,h,10,(226,246,255),9); elip(c,a+l/2,b+14,60,9,(255,255,220),5)
    for y in(1086,1262,1432): ret(c,a+4,y,l-8,12,3,(150,196,222),5)
    pote(c,a+14,1086,124,64,(255,244,214),(255,120,150)); escreve(c,a+76,1050,'SORVETE',21,(226,60,100)); c.save(); c.translate(a+92,1072); c.rotate(-.10); ret(c,-38,-13,76,25,2,(255,236,110),4); escreve(c,0,7,'feijão',19); c.restore()
    [ (ret(c,x,1086-118,34,118,8,(170,214,250),6),ret(c,x+7,1086-134,20,18,3,(60,120,220),5)) for x in(a+164,a+206)]; [elip(c,a+262+k*30,1086-15,14,18,(255,240,226),5) for k in range(3)]
    ret(c,a+14,1262-62,120,62,14,(150,156,176),7); ret(c,a+2,1262-50,16,12,4,INK,0); ret(c,a+130,1262-50,16,12,4,INK,0); forma(c,[(a+18,1200),(a+44,1184),(a+76,1194),(a+104,1180),(a+130,1200)],(226,232,244),6,.1); forma(c,[(a+166,1258),(a+158,1222),(a+186,1204),(a+214,1222),(a+206,1258)],(214,130,190),6,.16); [c.new_path() or c.arc(a+186,1256,r,math.pi,0) or cor(c,(250,226,246)) or c.set_line_width(5) or c.stroke() for r in(12,22)]
    # queijo com rato
    forma(c,[(a+20,1430),(a+20,1382),(a+128,1356),(a+138,1430)],(255,206,80),7,.03); [elip(c,x,y,r,r,(222,160,50),5) for x,y,r in((a+46,1408,10),(a+112,1388,9))]; elip(c,a+82,1402,19,19,(120,70,40),6); m=sm(1.0,1.2,t)*(1-sm(2.9,3.0,t))*(1-(.0 if not 1.75<t<2.35 else sm(1.75,1.85,t)-sm(2.25,2.35,t)))
    if m>.02: c.save(); c.new_path(); c.arc(a+82,1402,17,0,7); c.clip(); yy=1402+34*(1-m); [elip(c,a+82+s*12,yy-13,8,8,(180,176,196),4) for s in(-1,1)]; elip(c,a+82,yy+2,14,14,(180,176,196),4); [elip(c,a+82+s*5,yy-1,2.6,3,INK,0) for s in(-1,1)]; elip(c,a+82,yy+6,3,2.4,(255,130,150),0); c.restore()
    ret(c,a+170,1430-86,36,86,10,(222,50,50),6); ret(c,a+179,1430-106,18,24,4,(255,255,255),5); escreve(c,a+188,1396,'k',26,(255,255,255)); ret(c,a+226,1430-60,58,60,8,(196,226,120),6); ret(c,a+222,1430-72,66,16,4,(90,150,70),6); escreve(c,a+255,1408,'2019',19)
    # gaveta da dieta com teia
    ret(c,a+10,1462,l-20,150,8,(196,228,240),7); [elip(c,x,1526,24,24,q,6) for x,q in((a+70,(120,190,90)),(a+300,(236,90,70)),(a+180,(250,150,60)))]; ret(c,a+10,1550,l-20,62,8,(224,244,250),7); escreve(c,a+l/2,1592,'DIETA',32,(90,140,170)); W_=[(a+18,1470),(a+110,1470),(a+18,1560)]; [risco(c,[W_[0],p],2.6,(255,255,255)) for p in((a+116,1474),(a+96,1520),(a+58,1552),(a+20,1566))]; [risco(c,[(a+18+r,1472),(a+18+r*.72,1470+r*.45),(a+18+r*.42,1470+r*.78),(a+18,1470+r)],2.6,(255,255,255)) for r in(30,56,82)]
    pudim(c,a+l-86,1262,n)
def porta_gel(c,u):   # u 0 fechada, 1 aberta para a direita
    th=u*1.92; xf=X1-(X1-X0)*math.cos(th)*(1 if math.cos(th)>0 else .42); k=26*math.sin(th); q=GE if math.cos(th)>0 else (232,238,246); P=[(X1,YP),(xf,YP-k),(xf,Y1-30+k),(X1,Y1-30)]; c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); pinta(c,q,10)
    if math.cos(th)>0.04: e=math.cos(th); ret(c,xf+20*e,YP+120-k*.6,max(6,26*e),230,min(12,10*e+2),(236,240,248),8)
    if math.cos(th)>.5: e=math.cos(th); ret(c,xf+(X1-xf)*.42,YP+330,120*e,150,3,(255,255,255),7); escreve(c,xf+(X1-xf)*.42+60*e,YP+372,'comprar:',21*e); [risco(c,[(xf+(X1-xf)*.42+16*e,YP+400+j*26),(xf+(X1-xf)*.42+(100-j*14)*e,YP+400+j*26)],5,(150,156,180)) for j in range(3)]
    return xf
def corpo_gel(c): ret(c,X0+16,Y1-16,44,36,4,INK,0); ret(c,X1-60,Y1-16,44,36,4,INK,0); ret(c,X0,Y0,X1-X0,Y1-Y0,34,GE,11); ret(c,X1-40,Y0+14,28,Y1-Y0-28,12,GE2,0); risco(c,[(X0,YP),(X1,YP)],10); ret(c,X0+22,Y0+150,26,82,10,(236,240,248),8)
FU=fundo(); yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32)
def _luz(ab):
    if not ab: g=np.full((1920,1080),.56,np.float32)
    else:
        d=np.clip(1-np.hypot((xx-805)/900,(yy-1270)/760),0,1); g=.58+.62*d**.8; g[(xx>X0)&(xx<X1)&(yy>YP)&(yy<Y1-20)]=1.06
    m=np.stack([np.clip(g*b,0,1) for b in((1.12,1.02,.96) if ab else (1.18,.98,.90))],-1); return cv2.GaussianBlur((m*255).astype(np.uint8),(0,0),9)
LZ0,LZ1=_luz(0),_luz(1); XP=338
def onde(t):   # x, lado, passo
    if t<3.44: return XP,1.,0.
    if t<4.52: u=(t-3.44)/1.08; return mix(XP,176,sm(0,1,u)*.6+.4*u),-1.,min(1,(t-3.44)/.12)*min(1,(4.60-t)/.16)
    if t<5.22: return 176,(-1. if t<4.86 else 1.),0.
    if t<6.26: u=(t-5.22)/1.04; return mix(176,XP,sm(0,1,u)*.6+.4*u),1.,min(1,(t-5.22)/.12)*min(1,(6.34-t)/.16)
    return XP,1.,0.
def quadro(t):
    im=FU[...,:3].copy(); u=aberto(t); x,ld,amp=onde(t); y=CHAO-590*E; n=1. if t<.62 else .66 if t<1.86 else .33 if t<2.24 else 0. if t<3.4 else 1.
    s,c=S(); vizinhos(c,t); corpo_gel(c); imas(c,t); im=poe(im,A(s)); im=poe_marca(im,757,TOPO+31,130,130,196,t)
    if u>.01:
        s,c=S(); miolo(c,t,n); im=poe(im,A(s)); come=.55<t<1.02 or 1.80<t<2.40; px=(X1-24)-52; q=X0+24
        im=com_pipo(im,x=X1-76,y=1262,esc=.185,t=t if come or t>2.5 else 0.,boca='sorriso' if come or t>2.5 else 'reta',olhar='baixo' if come else 'esq' if t>2.5 else 'camera',pula=0)
        s,c=S(); tubo(c,[(X1-104,1196),(X1-76,1206),(X1-50,1194)],15,(232,64,84),6); tubo(c,[(X1-60,1204),(X1-52,1232)],13,(232,64,84),6)
        if n<1: elip(c,X1-92,1184,5,4,(150,74,34),0)
        im=poe(im,A(s))
    s,c=S(); xf=porta_gel(c,u); im=poe(im,A(s)); im=cv2.multiply(im,cv2.addWeighted(LZ0,1-min(1,u),LZ1,min(1,u),0),scale=1/255.)
    # menino
    ol,bo,tb,pi,cy,an=(.75,.1),'reta',0.,0.,0.,False; bd=None; be=None
    if t<.42: bo='o'; ol=(.8,.1); hx=min(xf+30,770); bd=[(96,76),((hx-x)/E*.55+40,60),((hx-x)/E,(YP+240-y)/E-8)]
    elif t<3.0: ol=(.80,-.62) if t<1.06 else (.85,-.05) if t<1.72 else (.72,.62) if t<2.42 else (0,.05); bo='torta' if t>=2.42 else 'reta'; pi=1. if 1.04<t<1.12 or 1.70<t<1.78 or 2.40<t<2.50 else 0.; tb=.10*sm(.42,.7,t)*(1-sm(2.4,2.6,t)); be=[(-104,76),(-178,140),(-96,196)] if t>2.42 else None; ol=(ol[0]+.10*math.sin(t*9),ol[1])
    if 3.0<=t<3.44: hx=min(xf+30,770); bd=[(96,76),((hx-x)/E*.55+40,60),((hx-x)/E,(YP+240-y)/E-8)]; ol=(.5,.2)
    if 3.44<=t<4.52: ol,bo=(.3,.5),'reta'
    if 4.52<=t<5.22: ol,bo=((-.2,-.75) if t<4.86 else (.8,-.2)),('reta' if t<4.86 else 'o'); be=[(-104,76),(-168,180),(-60,-34)] if t<4.86 else None
    if 5.22<=t<6.26: ol,bo=(.75,-.05),'sorriso'
    if t>=6.26: bo='sorriso'; k=sm(6.26,6.46,t); hx=mix(x+120*E,X0+33,k); hy=mix(y+262*E,YP+240,k); bd=[(96,76),((hx-x)/E*.55+40,mix(170,60,k)),((hx-x)/E,(hy-y)/E-8)]
    s,c=S(); c.save(); c.translate(x,y); c.scale(E*ld,E); boneco(c,t,(t-3.44)*15.5,amp,ol,bo,an,tb,pi,be,bd,frente=bd is not None,cy=cy); c.restore()
    if 4.62<t<5.24: e=mola(t,4.62,15,8)*(1-sm(5.14,5.24,t)); bx,by=x+96,y-420; c.save(); c.translate(bx,by); c.scale(e,e); [elip(c,a,b,r,r,INK,18) for a,b,r in((-64,0,58),(0,-30,74),(66,-2,58),(0,30,64))]; [elip(c,a,b,r,r,(255,255,255),0) for a,b,r in((-64,0,58),(0,-30,74),(66,-2,58),(0,30,64))]; [elip(c,a,b,r,r,(255,255,255),8) for a,b,r in((-46,106,17),(-64,144,10))]; c.scale(1.15,1.15); pudim(c,0,30,1.); c.restore()
    im=poe(im,A(s)); s,c=S(); al=u if t<3.3 else 0.; ret(c,672,1846,120,40,14,(236,96,110),8); elip(c,732,1846,60,14,(120,40,56),7); gatinho(c,532,1886,.92,t,((.75,-.35) if u>.05 else (-.3 if t<4.9 else .2,-.55)),max(0.,min(1.,al)),boca='mia' if .5<t<1.0 else 'nada',pisca=1. if 3.5<t<3.7 or 5.6<t<5.7 else 0.); im=poe(im,cv2.multiply(A(s),(.80,.76,.74,1.))); im[:TOPO]=poe(im[:TOPO],FX); return im
if __name__=='__main__': cena_7(quadro)
