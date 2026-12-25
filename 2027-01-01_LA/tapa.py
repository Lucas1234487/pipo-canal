# Short 1, estilo muralha. python3 tapa.py folha 0.2,0.4,...  |  python3 tapa.py render
import sys,json
from relevo import *
CREAM='#efe0bd';YEL='#e3922a';TUR='#2fa9a0';WHI='#f3ecd9';DK='#141a3a';BR='#b5651d';VM='#a8432e';AZ='#1b3f9e'
L=[]
def add(c,h,r,s): L.append((c,h,r,s))
def fim(box,extra=None):
    global L
    p=Peca(L,box,extra); L=[]; return p
# ---------- parede: faixas, rosetas
CHAO=1452
for y in(1452,1492,1800): add(YEL,10,6,f'<rect x="-900" y="{y}" width="4200" height="14"/>')
for x in range(-920,3300,56): add(WHI if(x//56)%2 else TUR,9,6,f'<path d="M{x} 1468 L{x+28} 1488 L{x+56} 1468 Z"/>')
FAIXA=fim((-900,1440,3300,1830))
def ros(x,y,s,al=9):
    for k in range(12): add(WHI,al+k%2,5,f'<g transform="translate({x},{y}) rotate({k*30}) scale({s})"><ellipse cx="0" cy="-25" rx="6.6" ry="14"/></g>')
    add(YEL,al+4,6,C(x,y,11*s))
ros(0,0,1.05); ROS=fim((-60,-60,60,60))
# ---------- rei
for _ in(0,):
    add(YEL,20,26,P('M600 1130 C660 1085 850 1080 930 1150 C1010 1230 1040 1340 1050 1700 L560 1700 C560 1330 560 1210 600 1130Z'))
    for k in range(7): add(WHI,27,7,SW(f'M{640+k*62} 1700 L{640+k*62} 1450 C{640+k*60} 1380 {650+k*50} 1300 {668+k*38} 1215',7))
    add(TUR,28,12,P('M640 1120 C720 1075 850 1080 912 1140 L890 1196 C820 1140 720 1140 650 1180Z'))
    for k in range(6): add(YEL,33,7,C(676+k*42,1140-math.sin(k/5*3.14)*26,11))
    for k in range(9): add(WHI,29,8,C(590+k*54,1424,13))
    for k in range(8): add(TUR,29,8,C(617+k*54,1392,8))
    REI=fim((540,1060,1080,1700))
def cabeca(olho):
    add(CREAM,26,22,P('M740 960 L880 960 L890 1150 L720 1150Z'))
    add(TUR,32,26,P('M720 640 C730 560 850 560 880 640 C905 690 905 740 905 790 C905 860 950 880 940 960 C930 1040 830 1050 790 990 C770 940 760 800 720 640Z'))
    for x,y in[(790,610),(845,625),(838,700),(872,745),(835,770),(880,810),(850,850),(905,890),(868,915),(905,955),(860,980),(822,940)]: add(TUR,40,15,C(x,y,21))
    add(CREAM,36,40,P('M556 628 C566 560 700 550 742 628 C772 690 738 740 752 790 L772 960 L560 930 C540 915 528 900 526 884 C522 878 520 872 530 864 L538 858 L522 848 C518 838 524 828 530 820 C516 822 494 816 492 800 C490 790 530 742 542 712 C538 692 546 664 556 628Z'))
    add(TUR,42,28,P('M556 892 C590 880 640 900 690 890 C730 860 742 800 748 760 L800 770 C810 900 800 1010 770 1090 C750 1180 700 1230 640 1235 C590 1230 570 1160 560 1090 C552 1020 538 950 540 915Z'))
    for r in range(9):
        for q in range(5):
            x=580+q*42+(r%2)*21;y=930+r*34
            if x<770-(r>5)*40-(r>7)*30: add(TUR,50,13,C(x,y,16))
    add(TUR,42,8,P('M524 838 C560 820 610 835 640 872 C600 862 560 862 530 858Z'))
    if olho=='dor': add('#5a1a14',38,5,P('M522 866 C540 852 580 856 598 880 C580 900 545 902 528 896Z')); add(WHI,43,4,P('M534 868 C550 862 572 864 586 876 L582 882 C566 874 548 874 536 876Z'))
    else: add(VM,41,6,P('M524 874 C540 856 570 858 592 884 C572 878 545 882 530 890Z'))
    add(CREAM,44,14,'<ellipse cx="790" cy="800" rx="26" ry="42"/>');add(YEL,48,8,C(792,858,13))
    if olho=='aberto': add(WHI,42,10,P('M560 748 C590 726 640 728 672 756 C640 772 590 772 560 748Z'));add(DK,45,8,C(604,750,13));add(DK,46,5,SW('M552 748 C588 720 645 722 684 760',9))
    elif olho=='triste': add(WHI,42,10,P('M560 752 C590 734 640 734 672 756 C640 778 590 778 560 752Z'));add(DK,45,8,C(602,757,13));add(DK,46,5,SW('M552 756 C588 728 645 726 684 758',9));add('#8fd3ea',47,4,SW('M572 768 C600 780 640 778 662 766',8))
    else: add(DK,46,5,SW('M560 742 L650 762 L566 778',10)); add(DK,46,4,SW('M664 744 L690 736',7)); add(DK,46,4,SW('M664 768 L692 778',7))
    if olho=='triste': add(DK,46,7,SW('M552 716 C590 694 650 690 698 706',17))
    elif olho=='dor': add(DK,46,7,SW('M552 712 C590 706 650 706 700 690',18))
    else: add(DK,46,7,SW('M548 676 C590 664 650 690 698 736',17))
    return fim((470,540,970,1260))
CAB={k:cabeca(k) for k in('aberto','dor','triste')}
add(WHI,30,9,SW('M848 640 C900 700 960 760 958 880 C956 960 990 1010 1000 1090',22)); FITA=fim((800,600,1040,1120))

add(YEL,52,36,P('M540 628 C556 550 640 440 740 386 C766 374 786 390 788 412 C800 480 838 570 846 628Z'));add(WHI,58,14,P('M532 596 L850 596 L852 650 L530 650Z'))
for k in range(6): add(TUR,63,9,C(562+k*52,623,15));add(YEL,67,5,C(562+k*52,623,6))
add(TUR,57,6,SW('M640 500 C690 520 760 520 816 500',10));add(TUR,57,6,SW('M676 450 C710 468 766 468 800 456',10))
COROA=fim((520,360,1020,1110))
# ---------- sacerdote
add(WHI,20,26,P('M-190 1700 C-190 1330 -170 1190 -60 1140 C40 1090 160 1085 270 1110 C370 1130 420 1220 430 1450 L430 1700Z'))
for k in range(9): add(TUR,27,7,SW(f'M{-190+k*70} 1700 L{-190+k*70} 1450 C{-180+k*66} 1360 {-130+k*56} 1280 {-60+k*40} 1190',9))
SAC=fim((-200,1070,440,1700))
def csac(o):
    add(CREAM,26,22,P('M120 980 L262 980 L276 1150 L104 1150Z')); add(YEL,32,8,SW('M96 1130 C150 1170 230 1165 284 1120',22))
    add(CREAM,36,46,P('M96 1000 C40 950 20 850 40 770 C64 680 140 630 220 640 C300 650 336 700 336 760 C334 776 342 788 348 800 C362 826 384 850 382 862 C378 876 356 876 346 880 C352 890 356 900 350 908 L334 916 L350 924 C354 936 348 944 342 950 C346 980 330 1010 290 1014 C230 1020 170 1030 96 1000Z'))
    add(VM,40,5,P('M346 914 C326 910 304 912 290 920 C308 930 330 930 346 924Z'))
    if o: add(WHI,42,10,P('M322 806 C300 778 250 776 222 808 C250 832 298 832 322 806Z'));add(DK,45,8,C(290,805,17));add(DK,46,5,SW('M328 806 C300 772 246 772 214 810',9))
    else: add(DK,46,5,SW('M326 812 C300 826 250 826 216 810',10))
    add(DK,46,7,SW('M336 764 C300 740 244 736 206 760',16)); add(CREAM,44,14,'<ellipse cx="128" cy="858" rx="28" ry="44"/>');add(YEL,48,8,C(124,916,13))
    return fim((20,620,400,1190))
CS={1:csac(1),0:csac(0)}
# mao (palma), pulso em (588,968)
add(CREAM,30,24,P('M556 915 C562 890 566 862 572 832 C576 808 610 808 612 834 C613 850 612 858 616 862 C624 830 640 780 652 748 C662 726 692 734 690 760 C688 784 684 806 682 820 C694 796 708 766 722 750 C740 734 764 750 756 776 C748 802 738 822 732 838 C746 820 760 802 774 792 C794 780 812 798 802 820 C790 844 776 862 766 876 C778 866 790 858 802 854 C822 850 832 870 818 886 C780 924 730 978 640 980 C600 982 560 950 556 915Z'))
for a in('M682 822 L672 862','M732 838 L712 876','M766 876 L738 902','M616 862 C622 880 640 896 660 900'): add('#b8976a',29,3,SW(a,5))
MAO=fim((540,720,840,1000)); PULSO=(600,958); GMAO=-38.   # angulo natural do antebraco desenhado
# ---------- Marduk: estatua de ouro sobre pedestal, com a pa (simbolo dele)
MX=1760; m=lambda s:f'<g transform="translate({MX-1240},0)">{s}</g>'
OU='#cf8a2a';OU2='#eab050'
for i,(a,b,y) in enumerate(((900,1580,1390),(950,1530,1330),(1000,1480,1272))): add('#c9b48a' if i%2 else '#a98f63',18+i*4,8,m(f'<rect x="{a}" y="{y}" width="{b-a}" height="62"/>'))
add(OU,24,40,m(P('M1050 1280 C1040 1100 1040 960 1120 900 L1360 900 C1450 960 1450 1100 1440 1280Z')))
for k in range(5): add(OU2,31,8,m(SW(f'M{1064+k*4} {1240-k*62} C1160 {1262-k*62} 1330 {1262-k*62} {1432-k*4} {1240-k*62}',12)))
add(OU,30,34,m(P('M1150 560 C1160 500 1330 500 1350 570 C1372 640 1350 700 1352 760 L1372 900 L1180 900 C1160 870 1130 860 1130 836 C1126 828 1126 820 1136 812 L1142 806 L1128 798 C1126 788 1130 780 1136 774 C1122 776 1100 770 1098 756 C1098 746 1132 700 1142 672 C1138 640 1140 600 1150 560Z')))
add(OU2,36,20,m(P('M1158 836 C1200 830 1270 840 1300 740 L1350 750 C1360 860 1350 960 1310 1030 C1270 1080 1180 1080 1170 1010 C1160 950 1140 890 1146 856Z')))
for r in range(7):
    for q in range(4):
        x=1184+q*40+(r%2)*20; 
        if x<1330-r*6: add(OU,44,12,m(C(x,872+r*30,15)))
add(OU,36,28,m(P('M1330 600 C1410 620 1420 760 1410 860 C1400 930 1340 930 1336 860 C1330 780 1340 700 1330 600Z')))
for y in(660,710,760,810,860): add(OU2,44,14,m(C(1376,y,20)))
add(OU2,40,24,m(P('M1136 590 L1150 400 L1366 400 L1376 590Z')))
for k in range(6): add(TUR,48,8,m(C(1172+k*36,440,12)))
for k in range(3): add(OU,50,9,m(SW(f'M1140 {580-k*34} C1200 {596-k*34} 1300 {596-k*34} 1374 {574-k*34} C1398 {560-k*34} 1402 {540-k*34} 1392 {524-k*34}',13)))
for k in range(8): add(WHI,44,7,m(P(f'M{1150+k*27} 400 C{1146+k*27} 360 {1160+k*27} 340 {1164+k*27} 340 C{1172+k*27} 350 {1178+k*27} 370 {1176+k*27} 400Z')))
add(BR,40,6,m(SW('M1010 1270 L1010 720',18)));add(OU2,46,14,m(P('M1010 600 C1050 640 1050 700 1040 740 L980 740 C970 700 970 640 1010 600Z')))
add(OU,46,22,m(P('M1010 1010 C1060 980 1120 1010 1180 1080 L1150 1130 C1090 1090 1040 1090 990 1070Z')))
MARD=fim((840,320,1760+400,1460))
def olhom(f):
    if f: add(WHI,42,8,m(P('M1158 716 C1186 696 1230 700 1250 724 C1224 738 1186 738 1158 716Z')));add('#5a1a14',45,7,m(C(1192,716,12)));add('#6b3d10',46,7,m(SW('M1150 690 C1190 690 1230 676 1262 650',16)) if f==2 else m(SW('M1150 676 C1186 652 1230 656 1262 680',14)))
    if f==2: add('#6b3d10',41,4,m(SW('M1140 818 C1160 804 1184 804 1204 816',9)))
    else: add('#6b3d10',41,4,m(SW('M1140 806 C1160 822 1190 820 1206 804',9)))
    return fim((840,320,1760+400,1460))
OM={1:olhom(1),2:olhom(2)}
# ---------- leoes e portas
def leao(fase):
    a=math.sin(fase)*10; b=math.sin(fase+math.pi)*10
    add(YEL,14,20,P('M40 120 C60 84 130 78 200 84 C260 70 330 60 380 74 C420 90 430 150 400 190 C340 206 240 196 180 200 C130 204 70 196 46 170Z'))
    r=lambda t,x,g:f'<g transform="rotate({g:.1f} {x} 140)">{t}</g>'
    add(YEL,12,12,r(P('M52 130 C40 180 60 200 40 236 L10 268 L14 282 L62 282 L92 236 C120 220 130 190 120 150Z'),86,a)); add(YEL,16,12,r(P('M80 150 C96 196 130 214 128 246 L112 270 L118 284 L170 284 L172 262 C176 226 170 190 150 150Z'),115,b))
    add(YEL,12,12,r(P('M300 170 C306 210 290 236 272 264 L276 282 L322 282 L346 236 L360 170Z'),330,b)); add(YEL,17,12,r(P('M340 160 C352 206 384 226 404 258 L404 282 L456 282 L450 258 C430 226 412 196 408 150Z'),374,a))
    add(BR,20,18,P('M300 66 C330 20 400 10 440 34 L450 110 C440 160 400 196 350 190 C310 180 284 120 300 66Z'))
    for x,y in((325,80),(350,55),(385,45),(330,115),(362,95),(398,85),(345,150),(380,130),(412,122),(375,168),(405,158)): add(BR,26,8,f'<ellipse cx="{x}" cy="{y}" rx="17" ry="14"/>')
    add(YEL,27,16,P('M404 40 C430 22 470 28 486 46 C500 54 524 60 524 74 C522 86 506 88 484 88 L470 96 L500 112 C494 126 460 130 436 118 C410 104 396 66 404 40Z'));add(VM,22,5,P('M470 92 L508 88 L498 112Z'));add(DK,33,4,C(458,54,6));add(YEL,24,6,C(418,34,14))
    add(YEL,12,8,SW(f'M48 128 C10 110 -14 {150+a} -30 {190+a} C-40 220 -60 226 -78 {214+a}',15));add(BR,16,8,f'<ellipse cx="-80" cy="{212+a}" rx="22" ry="12"/>'); return fim((-120,0,540,300))
LEOES=[leao(k/8*2*math.pi) for k in range(8)]
def porta(e):
    g=lambda s:s if e else f'<g transform="translate(760,0) scale(-1,1)">{s}</g>'
    add('#7a3f1c',40,14,g('<rect x="0" y="0" width="760" height="2600"/>'))
    for x in(30,215,400,585): add('#96532a',47,10,g(f'<rect x="{x}" y="30" width="165" height="2540"/>'))
    for y in range(120,2600,330): 
        add(YEL,56,9,g(f'<rect x="0" y="{y}" width="760" height="62"/>'))
        for x in range(50,760,92): add(WHI,66,12,g(C(x,y+31,17)))
    add(YEL,60,12,g(C(655,1330,70)));add('#7a3f1c',62,8,g(C(655,1330,36)));add(YEL,72,9,g(SW('M655 1350 C600 1350 600 1450 655 1450 C710 1450 710 1350 655 1350',20))); return fim((0,0,760,2600))
PT={1:porta(1),0:porta(0)}
# gota
add('#6cc6ee',26,12,'<path d="M0 -34 C10 -12 22 2 22 16 A22 22 0 0 1 -22 16 C-22 2 -10 -12 0 -34Z"/>'); GOTA=fim((-30,-40,30,45))
add(AZ,24,8,'<rect x="0" y="0" width="54" height="40"/>'); CACO1=fim((-6,-6,60,46)); add('#c08a52',20,8,P('M0 6 L40 0 L50 26 L18 40Z')); CACO2=fim((-6,-6,60,46))
T1=letras('ANO-NOVO NA BABILÔNIA',540,96,840,58,WHI,12); T2=letras('TAPA NO REI',540,176,960,170,YEL,24)
R_REI=letras('REI',700,190,330,130,YEL,24,9); R_SAC=letras('SACERDOTE',190,470,560,96,WHI,22,8); R_MAR=letras('MARDUK',MX+10,100,640,130,YEL,24,9); R_DEUS=letras('DEUS DA BABILÔNIA',MX+10,250,640,52,WHI,16,6)
INT=letras('?',540,560,430,760,YEL,34,22)
# Pipo: relevo a partir do desenho oficial
def pipo():
    sys.path.insert(0,'/home/claude/pipo-canal/testes/ano_novo_direcoes/fonte'); import com; im=com.pipo(); k=230*S/im.height; im=im.resize((int(im.width*k),int(im.height*k)),3); a=np.array(im); p=Peca.__new__(Peca); h,w=a.shape[:2]; a=np.pad(a,((8,8),(8,8),(0,0))); p.x0,p.y0=-w/2/S-4,-h/S-4; p.h=np.zeros(a.shape[:2],np.float32); p.c=np.zeros((*a.shape[:2],3),np.uint8); p.a=np.zeros(a.shape[:2],np.uint8); p.poe(a[...,3],a[...,:3].astype(np.float32),30,20); p.fecha(); return p
PIPO=pipo()
def rachas(cx,cy,sem,n=11):
    r=np.random.default_rng(sem); im=Image.new('L',(1100,1100)); q=Image.new('F',(1100,1100),99.); d=ImageDraw.Draw(im); e=ImageDraw.Draw(q)
    for a in np.linspace(0,2*math.pi,n,endpoint=False)+r.uniform(-.25,.25,n):
        x=y=550.; wd=5.
        for k in range(46):
            a2=a+r.normal(0,.45); nx,ny=x+11*math.cos(a2),y+11*math.sin(a2); w=max(1,int(wd)); d.line([x,y,nx,ny],fill=255,width=w); e.line([x,y,nx,ny],fill=k/46,width=w+3); x,y=nx,ny; wd*=.965
            if r.random()<.12:
                bx,by=x,y; ba=a+r.choice([-.8,.8])
                for j in range(8): ux,uy=bx+9*math.cos(ba+r.normal(0,.4)),by+9*math.sin(ba+r.normal(0,.4)); d.line([bx,by,ux,uy],fill=230,width=max(1,int(wd*.55))); e.line([bx,by,ux,uy],fill=(k+j)/46,width=4); bx,by=ux,uy
    return cv2.GaussianBlur(np.asarray(im),(0,0),.8),np.asarray(q),cx-1100,cy-1100
RACHA=rachas(640,860,5)
# ---------- tempo
FIM=36.2; G0,G1,G2=.30,15.98,22.80
sm=lambda a,b,t:(lambda u:u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
def tr(t,K):   # quadros-chave com suavizacao
    for (a,va),(b,vb) in zip(K,K[1:]):
        if t<b: u=sm(a,b,t); return tuple(x+(y-x)*u for x,y in zip(va,vb)) if isinstance(va,tuple) else va+(vb-va)*u
    return K[-1][1]
OMB=(205.,1235.)
BRACO=[  # pulso do sacerdote no mundo
 (0,(-60,690)),(.13,(110,590)),(.24,(480,780)),(G0,(618,930)),(.62,(640,932)),(1.1,(500,1150)),(1.7,(330,1590)),
 (12.95,(330,1590)),(13.7,(545,705)),(14.25,(548,690)),(14.95,(470,1330)),(15.2,(120,930)),(15.62,(-60,700)),(15.80,(110,590)),(15.93,(480,780)),(G1,(618,930)),(16.4,(628,935)),(17.2,(420,1200)),(17.8,(330,1590)),
 (19.3,(330,1590)),(19.75,(470,1330)),(20.45,(545,705)),(20.8,(545,705)),(21.4,(150,900)),(21.9,(-50,700)),(22.62,(-70,690)),(22.74,(300,640)),(G2,(618,930)),(23.35,(628,932)),(23.8,(450,1200)),(24.2,(330,1590)),(60,(330,1590))]
def coroa(t):  # posicao (dx,dy,escala,giro)
    chao=(-190.,810.,.62,0.)
    return tr(t,[(0,(0.,0.,1.,0.)),(13.72,(0.,0.,1.,0.)),(14.25,(-40.,-40.,1.,-8.)),(14.95,chao),(19.75,chao),(20.45,(-20.,-30.,1.,-6.)),(20.7,(0.,0.,1.,0.)),(60,(0.,0.,1.,0.))])
def tremor(t,g,a): d=t-g; return a*math.exp(-d*7)*math.sin(d*62) if d>=0 else 0.
def recuo(t): return sum(a*(sm(0,.05,t-g)*math.exp(-max(0,t-g-.05)*3.2)*math.cos(max(0,t-g)*7)) for g,a in((G0,17),(G1,13),(G2,20)) if t>=g)
def rei_baixo(t): return tr(t,[(0,0.),(16.7,0.),(17.6,150.),(19.5,150.),(20.3,0.),(60,0.)])
CAM=[(0,(520,955,.86)),(.27,(545,955,.90)),(.36,(560,935,.98)),(1.0,(480,1008,.76)),(3.9,(470,1000,.80)),(4.4,(585,860,1.45)),(5.9,(600,850,1.70)),(6.6,(470,1000,.78)),(8.0,(470,1000,.80)),(9.3,(500,990,.84)),(9.75,(700,1010,.92)),(10.1,(690,1010,.92)),(10.45,(230,1010,.92)),(11.0,(240,1010,.94)),(11.75,(1745,1010,.84)),(12.75,(1755,1010,.88)),
 (13.45,(500,980,.86)),(15.3,(470,1000,.80)),(15.95,(520,960,.88)),(16.15,(560,940,.98)),(17.6,(660,1060,1.05)),(19.2,(655,1050,1.12)),(20.5,(490,1000,.80)),(21.2,(500,1000,.82)),(22.7,(540,950,.95)),(22.86,(570,930,1.08)),(23.4,(600,880,1.3)),(24.1,(590,870,1.68)),(24.75,(610,900,1.62)),(25.25,(1735,960,.95)),(26.3,(1735,940,1.02)),(27.0,(1745,870,1.12)),(28.1,(1740,850,1.2)),(28.9,(480,1000,.78)),(31.2,(470,1008,.76)),(32.2,(480,1000,.78)),(36.4,(510,965,.88))]
ESC=lambda t:sm(6.45,6.95,t)-sm(7.75,8.6,t)   # portas fechadas
rnp=np.random.default_rng(8); CAC=[(rnp.uniform(-2.6,.5),rnp.uniform(350,1100),rnp.uniform(-500,500),rnp.integers(0,2),rnp.uniform(.35,1.0),rnp.uniform(300,900)) for _ in range(34)]
Q=Quadro()
def pipo_h(t):  # historia: foge do leao, leva susto a cada tapa, faz amizade e vai de carona
    y=1776.; pulo=sum(90*math.sin(min(1,(t-g)/.45)*math.pi) for g in(G0,G1,G2) if g<=t<g+.45)
    if t<17: x=tr(t,[(0,560.),(4.4,650.),(6.6,690.),(9,560.),(12,640.),(15.9,700.),(17,740.)]); g=6*math.sin(t*9)
    elif t<23.2: x=tr(t,[(17,740.),(19.3,770.),(22.8,690.),(23.2,690.)]); g=5*math.sin(t*9)
    elif t<28.3: x=690.; g=3*math.sin(t*3)
    else: x=tr(t,[(28.3,560.),(36.4,640.)]); y=1660.; g=5*math.sin(t*6); pulo=6*abs(math.sin(t*6))
    return x,y-pulo-(0 if t>28.3 else 8*abs(math.sin(t*9))),g
def leao_x(t): return tr(t,[(0,-90.),(4.4,10.),(9,-40.),(15.9,60.),(16.2,20.),(22.8,100.),(23.1,40.),(28.3,300.),(36.4,390.)])
def quadro(t):
    tm=t; cx,cy,z=tr(t,CAM)
    for g,a in((G0,22),(G1,13),(G2,26)): cx+=tremor(t,g,a); cy+=tremor(t+.02,g,a*.7) if t>=g else 0
    cy+=4*math.sin(t*.9); cx+=5*math.sin(t*.7); giro=.5*math.sin(t*.6)+tremor(t,G0,1.2)+tremor(t,G2,1.6)
    Q.abre(cx,cy,z,giro)
    some=1-.94*(sm(29.3,30.3,t)-sm(31.8,32.6,t)); tg=(np.float32([27,63,158]),1-min(1,some*1.1)) if some<.99 else None
    v=lambda x0,x1:cx-560/z-60<x1 and cx+560/z+60>x0
    Q.poe(FAIXA)
    for x in range(-500,2900,155):
        if v(x-60,x+60) and not 440<x<960 and not 1500<x<2050: Q.poe(ROS,gira(0,0,t*14 if t<60 else 0,1.,x,560))
    sobe=sm(.30,.62,t); 
    tt=1-sm(6.9,7.2,t)+sm(28.9,29.4,t)*(1-sm(29.4,29.9,t))+sm(32,32.6,t)
    if v(0,1080) and tt>0: Q.poe(T1,sobe=(.8+.2*sobe)*tt,alfa=tt); Q.poe(T2,sobe=(.8+.2*sobe+.5*math.exp(-abs(t-.42)*9))*tt,alfa=tt)
    # friso: leoes e Pipo
    lx=leao_x(t); f=t*(7 if 28.3<t or t<4 else 3.2)
    for k in range(-1,5):
        X=lx+k*790
        if v(X-120,X+540): Q.poe(LEOES[int(f*8/6.283+k*3)%8],gira(0,0,0,1,X,1515))
    X=1000
    if v(300,1000):
        x,y,g=pipo_h(t); Q.poe(PIPO,gira(0,0,g,1.,x,y))
    if v(MX-420,MX+420):
        Q.poe(MARD); fur=t>26.3; Q.poe(OM[2 if fur else 1]); Q.poe(R_MAR); Q.poe(R_DEUS)
        if t>24.8: 
            u=sm(25.1,25.5,t)*(1-sm(26.15,26.5,t))+sm(26.5,27.3,t)*(1.+.12*math.sin(t*9)); Q.brilho(MX-1240+1192,716,17,(1.,.72,.25) if not fur else (1.,.10,.03),2.2*u)
    if v(-200,1090):
        rb=rei_baixo(t); rr=recuo(t); cl=(-900,-900,3300,CHAO)
        incl=-11*sm(17,17.8,t)*(1-sm(19.4,20.2,t))-3*(sm(23.6,24.3,t))*(1-sm(25,25.4,t))+1.3*math.sin(t*1.3); dr=dict(sobe=some,tinge=tg,clip=cl)
        Q.poe(REI,gira(800,1450,rr*.18,1,0,rb),**dr); MC=gira(815,1090,rr+incl,1,rr*2.2,rb+rr*.5)
        est='dor' if any(g-.02<=t<g+d for g,d in((G0,2.2),(G1,.7),(G2,.75))) or 17.9<t<18.02 else 'triste' if t<6.6 or 17<t<19.6 or t>23.5 else 'aberto'
        Q.poe(CAB[est],MC,**dr)
        c=coroa(t); 
        if c[2]>.995 and abs(c[0])<1: Q.poe(FITA,MC,**dr); Q.poe(COROA,MC,**dr)
        else: Q.poe(COROA,gira(690,640,c[3],c[2],c[0],c[1]+0),**{**dr,'clip':None})
        # sacerdote
        inc=tr(t,[(0,5.),(G0,7.),(1.2,0.),(12.9,0.),(13.8,3.),(15.2,-2.),(G1,7.),(17,0.),(22.6,-3.),(G2,8.),(24.4,0.),(60,0.)])+.8*math.sin(t*1.1); Q.poe(SAC,gira(200,1450,inc*.35),**dr); pis=1 if (t%3.7)>.13 else 0; Q.poe(CS[pis],gira(180,1100,inc,1,inc*1.5,0),**dr)
        braco(t,some,tg)
        if 8.5<t<12.6:
            u=sm(9.45,9.75,t); 
            u*=1-sm(9.95,10.2,t)
            if u>0: Q.poe(R_REI,sobe=u,alfa=u)
            u=sm(10.25,10.55,t)
            if u>0: Q.poe(R_SAC,sobe=u,alfa=u)
        lagrima(t,MC,some)
        iu=(sm(29.5,30.2,t)-sm(31.6,32.1,t))
        if iu>0: Q.poe(INT,gira(540,940,5*math.sin(t*2.2),.75+.25*iu),sobe=iu*1.2,alfa=min(1,iu*1.5))
    for g,n in((G0,34),(G1,14),(G2,34)):
        d=t-g
        if 0<=d<1.5:
            for k,(a,vv,rot,tp,e,h) in enumerate(CAC[:n]): Q.poe(CACO2 if tp else CACO1,gira(27,20,rot*d,e*(1+.25*d),640+vv*d*math.cos(a)-27,870+vv*d*math.sin(a)+900*d*d-20),mais=30+h*.12*math.sin(min(1,d/1.2)*math.pi))
    pf=ESC(t)
    if pf>0:
        fe=sm(6.45,6.95,t); ab=sm(7.75,8.6,t); lim=760*(1-fe)+900*ab; cxp=540; 
        for e in(1,0): Q.poe(PT[e],gira(0,0,0,1,cxp-760-lim if e else cxp+lim,-360),mais=30)
    # luz
    on=None
    for g,a in((G0,46),(G1,26),(G2,54)):
        d=t-g
        if 0<=d<1.1: on=(640,870,60+1500*d,a*math.exp(-d*2.6))
    ra=None
    for g in(G0,G2):
        if t>=g: k=max(0,1-sm(5.2,6.5,t)) if g==G0 else 1-sm(32,33.4,t); r=min(1.,(t-g)/.28); ra=((np.where(RACHA[1]<=r,RACHA[0],0)*k).astype(np.uint8),RACHA[2],RACHA[3]) if k>0 else ra
    fl=1+.05*math.sin(t*11)+.04*math.sin(t*17.3+1)
    kx,ky=tr(t,[(0,(-420.,60.)),(2.5,(-150.,-120.)),(6.4,(1300.,0.)),(9,(200.,150.)),(11.0,(200.,200.)),(11.8,(1250.,250.)),(12.8,(1350.,200.)),(13.5,(-250.,100.)),(17.6,(400.,150.)),(21,(-200.,0.)),(24.8,(0.,100.)),(25.3,(1200.,150.)),(28,(1250.,1100.)),(28.9,(1250.,100.)),(36.4,(-250.,50.))]); nt=sm(7.6,8.6,t)*(1-sm(28.4,29.2,t))
    pre=1-.985*(sm(22.12,22.34,t) if t<G2 else 0); quente=(1.,.80,.56)
    if 26.3<t<28.5: q=sm(26.35,27.1,t)*(1-sm(28.2,28.5,t)); quente=(1.,.80-.52*q,.56-.46*q)
    cor=tuple(3.3*c*fl*pre*(1-.12*nt) for c in quente); amb=tuple(a*pre*(1-.45*nt) for a in(.15,.17,.24)); r=max(.02,pre)
    ex=1.0+.10*math.exp(-(t-G2)*6)*(t>=G2)
    if t<G2 and t>22.2: Q.brilho(290,805,12,(1.,.75,.4),.35*sm(22.3,22.5,t))
    return Q.luz((kx,ky,560,1500),cor,amb,ex,on,ra,1.,r*(1-.4*nt))
def capsula(pts,ws,box):
    x0,y0,x1,y1=box; m=np.zeros((int((y1-y0)*S),int((x1-x0)*S)),np.uint8)
    for (x,y),w in zip(pts,ws): cv2.circle(m,(int((x-x0)*S*8),int((y-y0)*S*8)),int(w*S*8),255,-1,cv2.LINE_AA,3)
    return m
def braco(t,some,tg):
    wx,wy=tr(t,BRACO); sx,sy=OMB; a,b=318.,392.; dx,dy=wx-sx,wy-sy; c=min(math.hypot(dx,dy),a+b-4); an=math.atan2(dy,dx); wx,wy=sx+c*math.cos(an),sy+c*math.sin(an)
    be=math.acos(max(-1,min(1,(a*a+c*c-b*b)/(2*a*c)))); lado=1. if wx>sx-40 else tr(wx,[(-400,-1.),(165,1.)]); lado=max(-1,min(1,(wx-60)/110)) ; be*=lado if abs(lado)>.15 else .15*(1 if lado>=0 else -1)
    ex,ey=sx+a*math.cos(an+be),sy+a*math.sin(an+be); 
    if abs(lado)<1: ex,ey=(ex+wx*0),ey
    # cotovelo curvo: bezier que passa rente ao cotovelo
    n=70; u=np.linspace(0,1,n); q=np.array([[sx,sy],[ex,ey],[wx,wy]]); k=.90; c1=q[0]+(q[1]-q[0])*k; c2=q[2]+(q[1]-q[2])*k; p=((1-u)**3)[:,None]*q[0]+(3*u*(1-u)**2)[:,None]*c1+(3*u*u*(1-u))[:,None]*c2+(u**3)[:,None]*q[2]
    lw=np.interp(u,[0,.35,.62,1],[88,74,62,46]); la=np.interp(u,[0,.5,1],[54,46,34]); x0,y0=p.min(0)-110; x1,y1=p.max(0)+110; box=(x0,y0,x1,y1)
    pc=Peca.__new__(Peca); w,h=int((x1-x0)*S),int((y1-y0)*S); pc.x0,pc.y0=x0,y0; pc.h=np.zeros((h,w),np.float32); pc.c=np.zeros((h,w,3),np.uint8); pc.a=np.zeros((h,w),np.uint8)
    i=int(n*.64); pc.poe(capsula(p[i-6:],la[i-6:],box),hx(CREAM),56,34); pc.poe(capsula(p[:i],lw[:i],box),hx(WHI),62,40)
    T=p[i]-p[i-3]; T/=np.linalg.norm(T); N=np.array([-T[1],T[0]]); e=p[i-1]; m=np.zeros((h,w),np.uint8); A,B_=[((e+N*s_*lw[i]*.86+T*8-np.array([x0,y0]))*S).astype(int) for s_ in(1,-1)]; cv2.line(m,tuple(map(int,A)),tuple(map(int,B_)),255,int(24*S),cv2.LINE_AA); pc.poe(m,hx(TUR),70,11)
    for f,k_ in((.12,5),(.3,5)):   # dobras do pano
        j=int(n*f); Tn=p[j+2]-p[j]; Tn/=np.linalg.norm(Tn); Nn=np.array([-Tn[1],Tn[0]]); m=np.zeros((h,w),np.uint8); A,B_=[((p[j]+Nn*s_*lw[j]*.55+Tn*(10*s_)-np.array([x0,y0]))*S).astype(int) for s_ in(1,-1)]; cv2.line(m,tuple(map(int,A)),tuple(map(int,B_)),255,int(k_*S),cv2.LINE_AA); pc.poe(m,hx('#cfc6ae'),60,4)
    j=n-9; Tn=p[-1]-p[-6]; Tn/=np.linalg.norm(Tn); Nn=np.array([-Tn[1],Tn[0]]); m=np.zeros((h,w),np.uint8); A,B_=[((p[j]+Nn*s_*34-np.array([x0,y0]))*S).astype(int) for s_ in(1,-1)]; cv2.line(m,tuple(map(int,A)),tuple(map(int,B_)),255,int(20*S),cv2.LINE_AA); pc.poe(m,hx(YEL),68,9)
    pc.a[:]=np.minimum(pc.a,255); pc.mini={}; g=math.degrees(math.atan2(Tn[1],Tn[0]))
    dr=dict(tinge=tg,sobe=some,clip=(-900,-900,3300,CHAO)); Q.poe(pc,**dr); bate=max(0,1-min(abs(t-x) for x in(G0+.2,G1+.15,G2+.3))/.5); gm=(g-GMAO)*(1-.55*min(1,bate*2)); Q.poe(MAO,gira(*PULSO,gm,1,wx+Tn[0]*6-PULSO[0],wy+Tn[1]*6-PULSO[1]),mais=34*some,**dr)
def lagrima(t,MC,some):
    P_=[(4.7,(585,790)),(5.3,(560,830)),(6.4,(566,905))]; g=None
    if 4.6<t<6.6: g=tr(t,P_),sm(4.6,5.0,t)
    if 23.55<t<25.2: g=tr(t,[(23.55,(590,786)),(23.95,(590,790)),(24.5,(556,850)),(25.1,(566,1010))]),sm(23.55,23.95,t)*1.25
    if t>32.6: g=tr(t,[(32.6,(588,788)),(34.3,(588,792)),(35.2,(556,850)),(36.3,(562,960))]),sm(32.6,33.2,t)*1.1
    if g:
        (x,y),e=g; q=MC@np.array([x,y,1]); Q.poe(GOTA,gira(0,0,0,e*1.35,q[0],q[1]),mais=48); Q.brilho(q[0],q[1]+4,20*e,(.25,.6,.9),.40)
if __name__=='__main__':
    if sys.argv[1]=='folha':
        import time; ts=[float(x) for x in sys.argv[2].split(',')]; ims=[]
        for t in ts: a=time.time(); ims.append(quadro(t)); print(t,round(time.time()-a,2),flush=True)
        e=float(sys.argv[3]) if len(sys.argv)>3 else .36; c=int(sys.argv[4]) if len(sys.argv)>4 else 5; ims=[cv2.resize(i,None,fx=e,fy=e,interpolation=cv2.INTER_AREA) for i in ims]; ims+=[ims[0]*0]*(-len(ims)%c); cv2.imwrite('/tmp/la01/folha_tapa.jpg',np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)])[...,::-1],[1,88])
