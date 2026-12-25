# 3 capas de conceitos diferentes (REGRAS 4.23): python3 capas.py a|b|c|f; a -> miniatura_mural.jpg; f -> miniatura_a.jpg, a escolhida pelo Lucas (b + moeda da c + mural da a; roda depois da a) (1280x720)
import os,sys; os.environ['LONGO16']='1'
P0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,P0); q=sys.argv[1]; sys.argv=['x']
import cv2,numpy as np,math
def salva(im,n): im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA); cv2.imwrite(f'{P0}/miniatura_{n}.jpg',im[...,::-1],[1,93]); cv2.imwrite(f'/tmp/la01/capa_{n}_p.jpg',cv2.resize(im,(320,180),interpolation=cv2.INTER_AREA)[...,::-1],[1,92])
if q=='a':   # muralha: o tapa, a lagrima e o titulo moldado
    import tapa_h as T; from relevo import *
    Q=T.Q; Q.abre(880,900,1.04,-1.); T1=letras('TAPA',1430,560,600,250,T.YEL,34,12); T2=letras('NO REI',1430,845,600,205,T.WHI,34,12)
    MC=gira(815,1090,15,1,30,8); Q.poe(T.SAC,gira(200,1450,2)); Q.poe(T.REI,gira(800,1450,2)); Q.poe(T.CAB['dor'],MC); Q.poe(T.FITA,MC); Q.poe(T.COROA,MC); Q.poe(T.CS[1],gira(180,1100,6,1,12,0)); T.BRACO=[(0,(632,930)),(9,(632,930))]; T.braco(0.45,1.,None)
    for x,y,g,e in((470,700,62,1.9),(420,800,80,1.4),(505,610,40,1.3)): Q.poe(T.GOTA,gira(0,0,g,e,x,y),mais=60); Q.brilho(x,y,22,(.25,.6,.9),.35)
    Q.poe(T1); Q.poe(T2)
    for x,y,r,e,k in((470,900,20,1.3,0),(1010,560,50,1.5,0),(1040,820,110,1.2,1),(450,1000,70,1.1,1),(560,1130,30,1.2,0),(1020,1010,10,1.3,0)): Q.poe(T.CACO2 if k else T.CACO1,gira(27,20,r,e,x,y),mais=70)
    salva(Q.luz((120,380,700,1900),(3.0,2.45,1.75),(.17,.19,.27),1.12,(660,880,330,40),(T.RACHA[0],T.RACHA[2],T.RACHA[3])),'mural')
elif q=='b':   # papel: a palavra arrancada
    import palavra_h as Z; from palavra import *
    Q=Z.Q; Q.abre(960,540,1.); Q.poe(Z.PARE,M(960,540),-60,0); Q.poe(folha(1760,940,(252,247,234)),M(960,560,-1),20,.9); Q.poe(letra('Em 2027 eu vou',130,ESC),M(760,215,-1),30,.4,3)
    b=folha(1760,330,(92,60,38)); Q.poe(b,M(960,470,-1),22,0,luz=.5); Q.poe(letra('COMEÇAR',300,VERD,w=1500),M(930,500,-1),44,.8,14)
    Q.poe(folha(1220,330,PAP,3),M(1090,840,7),120,.9); Q.poe(letra('PARAR',230,VERM,w=1050),M(1090,840,7),140,.8,12); Q.poe(svg(1240,330,'<path d="M30 60 L1210 270 M1190 40 L40 290" stroke="#2b2430" stroke-width="30" stroke-linecap="round"/>'),M(1090,840,7),160,.6); Q.poe(PIPO,M(250,1010,-4,1.7),150,.8,5)
    A=np.float32([[1.75,0,-150],[0,1.0,-190]]); g=.35+.7*cv2.warpAffine(GB,A,(480,270),flags=1,borderMode=1); salva(Q.fecha(g,np.array((1.35,1.12,.85)),np.array((.42,.45,.54)),1.05),'b')
elif q=='f':   # escolhida: b com a moeda de Jano e o mural do tapa como detalhes
    import palavra_h as Z; import longo as G; from palavra import *; from PIL import Image
    mu=Image.open(f'{P0}/miniatura_mural.jpg').convert('RGB').crop((40,0,800,560))
    def foto(im,d): w,h=im.size; b=int(20*S); im.paste(mu.resize((w-2*b,h-2*b),Image.LANCZOS),(b,b))
    Q=Z.Q; Q.abre(960,540,1.); Q.poe(Z.PARE,M(960,540),-60,0); Q.poe(folha(1760,940,(252,247,234)),M(960,560,-1),20,.9); Q.poe(letra('Em 2027 eu vou',130,ESC),M(760,215,-1),30,.4,3)
    b=folha(1760,330,(92,60,38)); Q.poe(b,M(960,470,-1),22,0,luz=.5); Q.poe(letra('COMEÇAR',300,VERD,w=1500),M(930,500,-1),44,.8,14)
    k=.84; Q.poe(folha(1220,330,PAP,3),M(1270,850,6,k),120,.9); Q.poe(letra('PARAR',230,VERM,w=1050),M(1270,850,6,k),140,.8,12); Q.poe(svg(1240,330,'<path d="M30 60 L1210 270 M1190 40 L40 290" stroke="#2b2430" stroke-width="30" stroke-linecap="round"/>'),M(1270,850,6,k),160,.6)
    Q.poe(folha(610,460,(255,252,244),4,foto),M(362,838,-5),130,.95,luz=.86); Q.poe(PIPO,M(690,985,4,1.15),170,.8,5); Q.poe(G.objeto('moeda_jano',300),M(1700,186,8),130,.95)
    A=np.float32([[1.75,0,-150],[0,1.0,-190]]); g=.45+.6*cv2.warpAffine(GB,A,(480,270),flags=1,borderMode=1); salva(Q.fecha(g,np.array((1.35,1.12,.85)),np.array((.42,.45,.54)),1.05),'a')
else:   # a porta entre 31 e 1, com o Jano da moeda
    import longo as G; from papel import *
    Q=Mesa((.62,.9)); Q.abre(960,540,1.); Q.poe(folha(2000,1200,(255,206,84),0),M(960,540),-60,0); Q.poe(svg(2600,2600,''.join(f'<path d="M1300 1300 L{1300+1900*math.cos(math.radians(a)):.0f} {1300+1900*math.sin(math.radians(a)):.0f} L{1300+1900*math.cos(math.radians(a+7.5)):.0f} {1300+1900*math.sin(math.radians(a+7.5)):.0f}Z" fill="#fff0b4"/>' for a in range(0,360,15)),0.),M(960,560),-50,0)
    for s,cor in((-1,(24,40,110)),(1,(214,60,36))):
        def tab(im,d,cor=cor): [d.line((x*S,0,x*S,1080*S),fill=tuple(int(v*.55) for v in cor),width=int(7*S)) for x in range(0,700,116)]
        Q.poe(folha(640,1080,cor,0,tab,g=.06),M(960+s*640,540),30,.9)
        for y in(110,970): Q.poe(folha(640,60,(222,160,60),0,g=.05),M(960+s*640,y),40,.8)
    def fl(dia,mes,cor):
        def p(im,d): w,h=im.size; d.rectangle((0,0,w,110*S),fill=cor); d.text((w/2,58*S),mes,font=fonte('Archivo Black',78*S),fill=(255,250,238),anchor='mm'); d.text((w/2,315*S),dia,font=fonte('Anton',330*S),fill=cor,anchor='mm')
        return folha(420,540,(252,248,236),0,p)
    Q.poe(fl('31','DEZ',(32,48,130)),M(300,470,-6),70,.9); Q.poe(fl('1','JAN',(214,44,30)),M(1620,470,6),70,.9); Q.poe(G.objeto('moeda_jano',600),M(960,400,4),90,.9)
    Q.poe(G.tira('PROMETEU?',250,(255,250,238),(28,24,40)),M(960,880,-2),130,.9); Q.poe(G.PIPO,M(1740,1060,5,1.25),140,.8); g=np.full((270,480),1.,np.float32); salva(Q.fecha(g,np.array((1.02,.95,.84)),np.array((.36,.37,.40)),1.08),'c')
