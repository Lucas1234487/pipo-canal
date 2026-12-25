from com import *
import io,math
W,H=1080,1920;rng=np.random.default_rng(3);S=2
CREAM='#efe0bd';YEL='#e9a92a';TUR='#2fa9a0';WHI='#f3ecd9';DK='#141a3a';BR='#b5651d'
L=[] # (cor, altura, raio, svg)
def add(col,h,r,s):
    if L and L[-1][:3]==(col,h,r): L[-1]=(col,h,r,L[-1][3]+s)
    else: L.append((col,h,r,s))
P=lambda d:f'<path d="{d}"/>'
SW=lambda d,w:f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
C=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}"/>'
# faixas
for y in (372,): 
    pass
for y in (1452,1492,1838): add(YEL,10,6,f'<rect x="-10" y="{y}" width="1100" height="14"/>')
for x in range(-20,1120,56): add(WHI if (x//56)%2 else TUR,9,6,f'<path d="M{x} 1468 L{x+28} 1488 L{x+56} 1468 Z"/>')
# REI, de perfil para a esquerda
add(YEL,20,26,P('M600 1130 C660 1085 850 1080 930 1150 C1010 1230 1040 1340 1050 1450 L560 1450 C560 1330 560 1210 600 1130Z'))
for k in range(7): add(WHI,27,7,SW(f'M{640+k*62} 1450 C{640+k*60} 1380 {650+k*50} 1300 {668+k*38} 1215',7))
add(TUR,28,12,P('M640 1120 C720 1075 850 1080 912 1140 L890 1196 C820 1140 720 1140 650 1180Z'))
for k in range(6): add(YEL,33,7,C(676+k*42,1140-math.sin(k/5*3.14)*26,11))
add(CREAM,26,22,P('M740 960 L880 960 L890 1130 L720 1130Z'))
# cabelo e coque
add(TUR,32,26,P('M720 640 C850 630 905 690 905 790 C905 860 950 880 940 960 C930 1040 830 1050 790 990 C770 940 760 800 720 640Z'))
for i,(x,y) in enumerate([(838,700),(872,745),(835,770),(880,810),(850,850),(905,890),(868,915),(905,955),(860,980),(822,940)]): add(TUR,40,15,C(x,y,21))
# rosto
add(CREAM,36,40,P('M556 628 L742 628 C772 690 738 740 752 790 L772 960 L560 930 C540 915 528 900 526 884 C522 878 520 872 530 864 L538 858 L522 848 C518 838 524 828 530 820 C516 822 494 816 492 800 C490 790 530 742 542 712 C538 692 546 664 556 628Z'))
# barba
BE='M556 892 C590 880 640 900 690 890 C730 860 742 800 748 760 L800 770 C810 900 800 1010 770 1090 C750 1180 700 1230 640 1235 C590 1230 570 1160 560 1090 C552 1020 538 950 540 915Z'
add(TUR,42,28,P(BE))
for r in range(9):
    for q in range(5):
        x=580+q*42+(r%2)*21;y=930+r*34
        if x<770-(r>5)*40-(r>7)*30: add(TUR,50,13,C(x,y,16))
add(TUR,42,8,P('M524 838 C560 820 610 835 640 872 C600 862 560 862 530 858Z'))
add('#a8432e',41,6,P('M524 874 C540 856 570 858 592 884 C572 878 545 882 530 890Z'))
add(CREAM,44,14,'<ellipse cx="790" cy="800" rx="26" ry="42"/>');add(YEL,48,8,C(792,858,13))
# olho espremido e sobrancelha
add(WHI,42,10,P('M560 748 C590 726 640 728 672 756 C640 772 590 772 560 748Z'));add(DK,45,8,C(604,750,13))
add(DK,46,5,SW('M552 748 C588 720 645 722 684 760',9));add(DK,46,7,SW('M548 676 C590 664 650 690 698 736',17))
# tiara cônica
add(YEL,40,36,P('M540 628 C556 550 640 440 740 386 C766 374 786 390 788 412 C800 480 838 570 846 628Z'))
add(WHI,46,14,P('M532 596 L850 596 L852 650 L530 650Z'))
for k in range(6): add(TUR,51,9,C(562+k*52,623,15));add(YEL,55,5,C(562+k*52,623,6))
add(TUR,45,6,SW('M640 500 C690 520 760 520 816 500',10));add(TUR,45,6,SW('M676 450 C710 468 766 468 800 456',10))
add(WHI,30,9,SW('M848 640 C900 700 960 760 958 880 C956 960 990 1010 1000 1090',22))
for k in range(9): add(WHI,29,8,C(590+k*54,1424,13))
for k in range(8): add(TUR,29,8,C(617+k*54,1392,8))
# SACERDOTE, de perfil para a direita
add(WHI,20,26,P('M-20 1190 C40 1120 160 1090 270 1110 C370 1130 420 1220 430 1450 L-20 1450Z'))
for k in range(6): add(TUR,27,7,SW(f'M{20+k*70} 1450 C{24+k*66} 1360 {40+k*52} 1280 {70+k*40} 1190',9))
add(CREAM,26,22,P('M120 980 L262 980 L276 1130 L104 1140Z'));
add(YEL,32,8,SW('M96 1130 C150 1170 230 1165 284 1120',22))
add(CREAM,36,46,P('M96 1000 C40 950 20 850 40 770 C64 680 140 630 220 640 C300 650 336 700 336 760 C334 776 342 788 348 800 C362 826 384 850 382 862 C378 876 356 876 346 880 C352 890 356 900 350 908 L334 916 L350 924 C354 936 348 944 342 950 C346 980 330 1010 290 1014 C230 1020 170 1030 96 1000Z'))
add('#a8432e',40,5,P('M346 914 C326 910 304 912 290 920 C308 930 330 930 346 924Z'))
add(WHI,42,10,P('M322 806 C300 778 250 776 222 808 C250 832 298 832 322 806Z'));add(DK,45,8,C(290,805,17))
add(DK,46,5,SW('M328 806 C300 772 246 772 214 810',9));add(DK,46,7,SW('M336 764 C300 732 244 736 206 772',16))
add(CREAM,44,14,'<ellipse cx="128" cy="858" rx="28" ry="44"/>');add(YEL,48,8,C(124,916,13))
TT='<g transform="translate(16,24)">'
# braço e mão do tapa
add(WHI,50,34,P('M150 1250 C190 1150 260 1130 330 1130 L400 1060 L470 1130 C420 1210 330 1300 250 1330 C190 1340 140 1310 150 1250Z'))
add(TUR,57,10,SW('M396 1072 L462 1138',20))
add(CREAM,56,34,P('M420 1050 L560 905 L632 965 L478 1108Z'))
add(YEL,64,12,SW('M536 922 L612 984',26))
0 and add(CREAM,62,30,P('M556 915 C566 880 590 850 626 838 C660 826 706 850 712 890 C712 930 680 968 630 976 C600 980 560 950 556 915Z')+'</g>')
add(CREAM,63,24,TT+P('M556 915 C562 890 566 862 572 832 C576 808 610 808 612 834 C613 850 612 858 616 862 C624 830 640 780 652 748 C662 726 692 734 690 760 C688 784 684 806 682 820 C694 796 708 766 722 750 C740 734 764 750 756 776 C748 802 738 822 732 838 C746 820 760 802 774 792 C794 780 812 798 802 820 C790 844 776 862 766 876 C778 866 790 858 802 854 C822 850 832 870 818 886 C780 924 730 978 640 980 C600 982 560 950 556 915Z')+'</g>')
for a in ('M682 822 L672 862','M732 838 L712 876','M766 876 L738 902','M616 862 C622 880 640 896 660 900'): add('#b8976a',62,3,TT+SW(a,5)+'</g>')
# lágrimas
def gota(x,y,s,rot): add('#bfe8f5',52,12,f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><path d="M0 -34 C10 -12 22 2 22 16 A22 22 0 0 1 -22 16 C-22 2 -10 -12 0 -34Z"/></g>')
gota(566,800,1.0,10);gota(452,770,1.25,62);gota(430,862,.95,40);gota(476,690,.85,95)
# rosetas ao lado
def ros(x,y,s,al=9):
    for k in range(12):
        a=k*30;add(WHI,al+k%2,5,f'<g transform="translate({x},{y}) rotate({a}) scale({s})"><ellipse cx="0" cy="-25" rx="6.6" ry="14"/></g>')
    add(YEL,al+4,6,C(x,y,11*s))
for x,y in ((80,560),(235,560),(390,560),(985,560)): ros(x,y,1.05)
# leão
def leao(dx,dy,s):
    g=lambda t:f'<g transform="translate({dx},{dy}) scale({s})">{t}</g>'
    add(YEL,14,20,g(P('M40 120 C60 84 130 78 200 84 C260 70 330 60 380 74 C420 90 430 150 400 190 C340 206 240 196 180 200 C130 204 70 196 46 170Z')))
    add(YEL,12,12,g(P('M52 130 C40 180 60 200 40 236 L10 268 L14 282 L62 282 L92 236 C120 220 130 190 120 150Z')))
    add(YEL,16,12,g(P('M80 150 C96 196 130 214 128 246 L112 270 L118 284 L170 284 L172 262 C176 226 170 190 150 150Z')))
    add(YEL,12,12,g(P('M300 170 C306 210 290 236 272 264 L276 282 L322 282 L346 236 L360 170Z')))
    add(YEL,17,12,g(P('M340 160 C352 206 384 226 404 258 L404 282 L456 282 L450 258 C430 226 412 196 408 150Z')))
    add(BR,20,18,g(P('M300 66 C330 20 400 10 440 34 L450 110 C440 160 400 196 350 190 C310 180 284 120 300 66Z')))
    for x,y in ((325,80),(350,55),(385,45),(330,115),(362,95),(398,85),(345,150),(380,130),(412,122),(375,168),(405,158)): add(BR,26,8,g(f'<ellipse cx="{x}" cy="{y}" rx="17" ry="14"/>'))
    add(YEL,27,16,g(P('M404 40 C430 22 470 28 486 46 C500 54 524 60 524 74 C522 86 506 88 484 88 L470 96 L500 112 C494 126 460 130 436 118 C410 104 396 66 404 40Z')))
    add('#a8432e',22,5,g(P('M470 92 L508 88 L498 112Z')));add(WHI,29,3,g(P('M492 86 L506 86 L500 98Z')));add(DK,33,4,g(C(458,54,6)))
    add(YEL,24,6,g(C(418,34,14)))
    add(YEL,12,8,g(SW('M48 128 C10 110 -14 150 -30 190 C-40 220 -60 226 -78 214',15)));add(BR,16,8,g('<ellipse cx="-80" cy="212" rx="22" ry="12"/>'))
leao(110,1530,1.03);leao(880,1530,1.03)
def rast(s):
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W*S}" height="{H*S}" viewBox="0 0 {W} {H}" fill="#fff">{s}</svg>'
    o=subprocess.run(['rsvg-convert'],input=svg.encode(),capture_output=True).stdout
    return np.array(Image.open(io.BytesIO(o)).convert('RGBA'))[...,3].astype('float32')/255
hx=lambda c:np.array([int(c[i:i+2],16) for i in (1,3,5)],'float32')
# parede: tijolos
bw,bh=108,48;yy,xx=np.mgrid[0:H*S,0:W*S].astype('float32')/S
warp=cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(480,270)).astype('float32'),(0,0),3),(W*S,H*S),interpolation=2)*14
row=np.floor(yy/bh).astype(int);xs=xx+(row%2)*bw/2;cl=np.floor(xs/bw).astype(int)
v=rng.normal(0,1,(60,16));bv=v[row,cl]
fx=xs-cl*bw;fy=yy-row*bh;ed=np.minimum(np.minimum(fx,bw-fx),np.minimum(fy,bh-fy))+warp*.35
gro=1/(1+np.exp((ed-2.3)*2.2))
v2=rng.random((60,16))[row,cl][...,None]
col=hx('#1b3f9e')*(1+.17*bv[...,None]);col=np.where(v2>.82,hx('#2459b4'),col);col=np.where(v2<.1,hx('#142c78'),col)
ht=(bv*1.3+np.minimum(ed,8)*.25).astype('float32');col=col.astype('float32')
fig=np.zeros((H*S,W*S),'float32')
def put(m,c,h,r):
    ys=np.where((m>.5).any(1))[0];xs_=np.where((m>.5).any(0))[0]
    if not len(ys): return
    q=np.s_[max(ys[0]-8,0):ys[-1]+9,max(xs_[0]-8,0):xs_[-1]+9]
    m=m[q];c=c[q] if c.ndim==3 else c[None,None]
    d=cv2.distanceTransform((m>.5).astype('uint8'),2,5)/S;t=np.clip(d/r,0,1);z=h*.55+h*.45*np.sqrt(np.clip(1-(1-t)**2,0,1))
    a=m>.5;ht[q]=np.where(a,z+bv[q]*.7,ht[q]);e=np.clip(1-d/3.2,0,1)[...,None]*.38
    col[q]=np.where(a[...,None],c*(1+.05*bv[q][...,None])*(1-e),col[q]);fig[q]=np.maximum(fig[q],m)
for c,h,r,s in L: put(rast(s),hx(c),h,r)
# letras moldadas
def txt(t,fn,cx,cy,w,h,c,al):
    f=font(fn,400);b=ImageDraw.Draw(Image.new('L',(9,9))).textbbox((0,0),t,font=f);l=Image.new('L',(b[2]-b[0],b[3]-b[1]));ImageDraw.Draw(l).text((-b[0],-b[1]),t,font=f,fill=255)
    M=Image.new('L',(W*S,H*S));M.paste(l.resize((w*S,h*S),3),(int((cx-w/2)*S),int(cy*S)));put(np.asarray(M).astype('float32')/255,hx(c),al,9)
txt('ANO-NOVO NA BABILÔNIA','Archivo Black',540,96,840,58,WHI,12)
txt('TAPA NO REI','Archivo Black',540,176,960,170,YEL,22)
# Pipo na procissão
pp=pipo();ph=250;pp=pp.resize((int(pp.width*ph*S/pp.height),ph*S),3);A=np.zeros((H*S,W*S,4),'uint8');px,py=700*S,1572*S;A[py:py+pp.height,px:px+pp.width]=np.array(pp)
put(A[...,3]/255.,A[...,:3].astype('float32'),22,24)
# rachaduras do tapa
M=Image.new('L',(W*S,H*S));dr=ImageDraw.Draw(M)
for a in (-160,-148,-128,-105,-62,-38,-12,14,35,200,172):
    x,y=665.,850.;a=math.radians(a);wd=8.
    for k in range(34):
        a2=a+rng.normal(0,.45);nx,ny=x+15*math.cos(a2),y+15*math.sin(a2);dr.line([x*S,y*S,nx*S,ny*S],fill=255,width=max(1,int(wd*S)));x,y=nx,ny;wd*=.95
        if rng.random()<.1:
            bx,by=x,y;ba=a+rng.choice([-.8,.8])
            for j in range(6): cx,cy=bx+11*math.cos(ba+rng.normal(0,.4)),by+11*math.sin(ba+rng.normal(0,.4));dr.line([bx*S,by*S,cx*S,cy*S],fill=230,width=int(wd*.55*S)+1);bx,by=cx,cy
cr=cv2.GaussianBlur(np.asarray(M).astype('float32')/255,(0,0),1)*(1-np.clip(fig,0,1))
# esmalte gasto
nz=sum(cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(H//k,W//k)).astype('float32'),(0,0),1.5),(W*S,H*S),interpolation=2)*w for k,w in ((2,1),(6,1.2),(16,1)))
nz/=nz.std();wear=np.clip((nz-2.15+gro*.9)*3,0,1)*.85
clay=hx('#b98d5e')
col=col*(1-.62*gro[...,None])+hx('#4a3423')*.62*gro[...,None]
col=col*(1-wear[...,None])+clay*wear[...,None];col=col*(1-cr[...,None])+hx('#0a0a14')*cr[...,None]
col=col*(1+.045*nz[...,None])
ht=ht-gro*3.4-cr*9-wear*1.2+nz*.18
rough=np.clip(.16+.05*nz+gro*.5+wear*.5+cr*.4,.08,.95)
col=np.clip(col,0,255).astype('uint8')
Image.fromarray(col).save('col.png',compress_level=1);np.save('ht.npy',ht.astype('float32'))
Image.fromarray((rough*255).astype('uint8')).save('rough.png',compress_level=1)
h16=np.clip((ht+14)/100*65535,0,65535).astype('uint16');cv2.imwrite('ht.png',h16)
ht=ht.astype("float32");gx=cv2.Sobel(ht,5,1,0)/8*S;gy=cv2.Sobel(ht,5,0,1)/8*S;l=np.clip((.55*gx*1.0+.75*gy+1)/np.sqrt(gx**2+gy**2+1),0,2.2)
Image.fromarray(np.clip(col*(.35+.65*l[...,None]),0,255).astype('uint8')).resize((W,H)).save('prev.jpg')
