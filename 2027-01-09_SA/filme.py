# linha do tempo do short do caroco de melancia
from comum import *
from quintal import *
B='/tmp/r09'; TM=json.load(open(B+'/timing.json')); FIM=25.6; T0,T2,T3,T4,T5,T6=3.88,6.98,10.48,15.42,19.14,22.98; BAM2=2.30
def quintal(t,fim=False):
    sh=tremor(t,[(0,24),(BAM2,30)]) if not fim else (0,0); z=1.02+(.05*sm(1.4,2.25,t)*(t<BAM2)+.04*(t>=BAM2)*(1-sm(3.2,3.8,t)) if not fim else 0); M=lambda f:cam(480,1100,1+(z-1)*f,0,sh[0]*f-60,sh[1]*f+140); im=poe(zero(),QUI,M(.7)); inc=sm(1.35,2.2,t)*(1+.22*math.sin(t*38)) if not fim and t<BAM2 else 0; k=mola(t,BAM2,12,6) if not fim else 0; tr=6*math.sin(t*60)*inc
    s,c=S(); c.translate(372+tr,1086); c.scale(.86,.86); arvore(c,k,t); im=poe(im,A(s),M(1.))
    if not fim: ol,bo=((.8,-.2),'medo') if t<1.35 else ((0,0),'medo') if t<BAM2 else ((0,-1.),'o'); im=poe(im,camada(guri,372+tr,1086,.86,t,ol,bo,inc,1. if t<BAM2 else 0),M(1.))
    else: ex=.5+.5*math.sin(t*7) if t<24.3 else 0; im=poe(im,camada(guri,372,1086,.86,t,(.8,-.2),'grita' if t<24.3 else 'medo',0,0,t>24.75,ex),M(1.))
    ent=mola(t+.16,0,11,7) if not fim else 1; im=poe(im,camada(mae_q,850+300*(1-ent),1016+(6*abs(math.sin(t*15)) if not fim and t<1.3 else 0),.97,t,'aponta' if not fim else 'braco','grita' if not fim and t<1.3 else 'serra' if not fim and t<BAM2 else 'sorriso' if not fim else 'reta',(.85,.3) if t<BAM2 or fim else (.7,-.5),1. if not fim and t<BAM2 else .1 if not fim else .8),M(1.)); im=poe(im,MESA,M(1.05)); s,c=S()
    if not fim and t>=BAM2: d=t-BAM2; [folha(c,372+math.cos(a)*(180+620*d*v)*(1),700+math.sin(a)*(120+420*d*v)+700*d*d,a+d*7,.7,((92,186,90),(120,206,100),(70,160,80))[i%3]) for i,(a,v) in enumerate(((.3,1.),(1.2,.7),(2.2,.9),(3.1,1.1),(4.0,.8),(5.1,1.),(5.8,.75)))]; (passaro(c,mix(1160,440,sm(2.75,3.3,t)),mix(480,566,sm(2.75,3.3,t)),t) if t>2.75 else None)
    if not fim and 0<=t<.28: estrela(c,600,1250,170*(.6+.4*mola(t+.03,0,26,12)),0)
    im=poe(im,A(s),M(1.)); im=com_pipo(im,x=960,y=1880,esc=.33,t=t,boca='o' if not fim and t>BAM2 else 'reta',olhar='esq',pula=30*abs(math.sin((t-BAM2)*9))*math.exp(-(t-BAM2)*2) if not fim and t>BAM2 else 0); return im
R1,R2_=lado('RAIO-X',(40,120,220),58),etiqueta('Estados Unidos, 2010',INK,(255,250,232),50); ERR=etiqueta('foi pelo caminho errado',(255,255,255),(206,50,60),48)
def raiox(t):
    zz=sm(4.75,5.4,t); sr=tremor(t,[(T0,14),(4.86,18)]); M=cam(mix(540,400,zz),mix(960,880,zz),1.0+.55*zz,0,sr[0],sr[1]-40*zz); im=poe(zero(),RX,M); s,c=S(); k=mola(t,4.82,12,7)
    if k>.02: broto(c,330,980-30*min(1,k),1.35*k,t,True,(.4,-.2) if t<5.9 else (0,0))
    if t<4.9: [risco(c,[(140,y),(940,y)],10,(200,255,255,.5)) for y in(340+((t-T0)*900)%1000,)]
    im=poe(im,A(s),M); a=mola(t,5.62,12,7); im=poe(im,camada(velho,850,1640+400*(1-min(1,a)),.96,t,'o',0.,True),None) if a>.02 else im
    im=cola(im,R1,540,150,mola(t,T0+.02,13,8),-2); im=cola(im,ERR,540,1400,mola(t,6.1,13,8),-3) if 0 else im
    im=cv2.convertScaleAbs(im,alpha=.55) if 4.02<t<4.08 or 4.16<t<4.2 else im; return clarao(im,t,T0,.10,.9)
AZ=luzes(540,900,(150,190,236),(60,80,150)); VE_=luzes(540,900,(206,240,206),(80,160,130))
def tosse(t):
    im=AZ.copy(); b=abs(math.sin((t-T2)*8.2)); f=t<8.5
    im=poe(im,camada(velho,540 if f else mix(540,700,sm(8.5,8.75,t)),1120-10*b,1.32 if f else mix(1.32,1.06,sm(8.5,8.75,t)),t,'tosse' if f else 'o'))
    if f:
        s,c=S(); [elip(c,540+math.cos(a)*(120+v*260*((t*2.2+a)%1)),1090+math.sin(a)*(30+v*150*((t*2.2+a)%1)),13*(1-((t*2.2+a)%1))+3,13*(1-((t*2.2+a)%1))+3,(236,246,255),5) for a,v in((.2,1.),(.9,.8),(1.6,.7),(2.3,.9),(3.0,1.),(5.9,.9),(3.5,.8))]; im=poe(im,A(s))
    else: a=mola(t,8.6,12,7); im=poe(im,camada(velho,250,1200+260*(1-min(1,a)),1.10,t,'o',0.,True)); s,c=S(); [(elip(c,250+u,760-60*abs(math.sin(t*6+u)),9,9,(255,255,255),4)) for u in(-40,0,40)] if 0 else None; ret(c,372,1330,210,290,14,(196,140,92),10); ret(c,392,1366,170,236,4,(255,255,255),6); [risco(c,[(412,1410+k*40),(540,1410+k*40)],9,(150,160,190)) for k in range(4)]; elip(c,477,1340,34,20,(200,206,220),7); mao_punho(c,372,1480,40,(176,116,80)); im=poe(im,A(s))
    im=cola(im,R2_,540,240,mola(t,7.2,13,8),-2); return move(im,tremor(t,[(8.5,10)]),1.02+.02*sm(T2,T3,t))
REG=lado('1,25 cm',(255,214,90),84,INK)
def tira(t):
    if t<12.36:   # pinca
        im=VE_.copy(); s,c=S(); y=1040-20*math.sin(t*3); x=540; k=mola(t,T3+.05,12,7); broto(c,x,y,2.3*k,t,True,(0,-.6)); g=0.; [tubo(c,[(x+s_*40,y-330),(x+s_*150,y-560),(x+s_*30,y-1010)],34,(196,206,224),10) for s_ in(-1,1)]; [tubo(c,[(x+s_*40,y-330),(x+s_*8,y-250)],26,(196,206,224),10) for s_ in(-1,1)]; ret(c,820,700,120,620,10,(255,236,170),10); [risco(c,[(820,740+u*36),(820+(70 if u%4==0 else 40),740+u*36)],8) for u in range(16)]; im=poe(im,A(s)); im=cola(im,REG,540,1390,mola(t,11.0,13,8),-3) if t>11. else im
        if t>11.79: im=move(im,(0,-1500*(t-11.79)**2),1.)
        return clarao(im,t,T3,.10,.5)
    im=VE_.copy(); im=poe(im,camada(velho,540,1110-8*abs(math.sin(t*7)),1.26,t,'ri',1.)); s,c=S()
    for i,(x,y0,g,e) in enumerate(LT):
        d=t-13.46-i*.055
        if d>0: y=min(y0,-120+2400*d*d); lata(c,x,y-(26*math.exp(-(d-.8)*5)*abs(math.sin(d*15)) if y>=y0 else 0),e,g if y>=y0 else g+d*4)
    im=poe(im,A(s)); return move(im,tremor(t,[(14.1+k*.055,6) for k in range(12)]),1.02)
LT=[(110+(k%6)*172+(40 if (k//6)%2 else 0),1790-(k//6)*150,((k*7)%5-2)*.10,1.02) for k in range(17)]
AC_,LZ=lado('ÁCIDO',(110,160,30),60),lado('SEM LUZ',(40,30,60),60,(255,226,110))
def barriga(t):
    im=poe(zero(),BARR); s,c=S(); [semente(c,x,1200+0*k,e,t+k,True,(0,-.7) if t<18 else (.4,-.9),'medo') for k,(x,e) in enumerate(((250,1.15),(560,1.4),(860,1.1)))]; acido(c,t); 
    for k,(x,e) in enumerate(((250,1.15),(560,1.4),(860,1.1))): c.save(); c.rectangle(0,0,W,1230+16*math.sin(t*3+k)); c.clip(); semente(c,x,1200,e,t+k,True,(0,-.7) if t<18 else (.4,-.9),'medo'); c.restore()
    im=poe(im,A(s)); im=cola(im,AC_,300,1420,mola(t,17.43,13,8),-4) if t>17.4 else im
    if t>18.05: k=1 if (t*9)%1>.3 or t>18.5 else .5; im=cv2.convertScaleAbs(im,alpha=mix(1.,.34,min(1,(t-18.05)*4))*1.0+.10*(k<1)); s,c=S(); [(elip(c,x+u*26*e,1192+10*math.sin((t+k_)*3+x),16*e,19*e,(255,255,255),0),elip(c,x+u*26*e,1192+10*math.sin((t+k_)*3+x),7*e,8*e,INK,0)) for k_,(x,e) in enumerate(((250,1.15),(560,1.4),(860,1.1))) for u in(-1,1)]; im=poe(im,A(s)); im=cola(im,LZ,760,560,mola(t,18.4,13,8),3)
    return move(clarao(im,t,T4,.10,.5),tremor(t,[(17.43,8)]),1.02+.03*sm(T4,T5,t))
def _tubos():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(rgrad(540,960,1200,(0,(250,196,176)),(1,(206,120,122)))); c.fill(); P=[(150,-60),(170,260),(520,330),(900,360),(930,600),(560,680),(180,740),(160,1000),(520,1060),(900,1110),(930,1390),(640,1480),(540,1700),(540,2000)]; tubo(c,P,176,(240,140,150),13,.17); tubo(c,P,96,(255,206,200),0,.17); return A(s),P
TUB,TP=_tubos()
def _pt(u): n=len(TP)-1; i=min(n-1,int(u*n)); f=u*n-i; g=lambda j:TP[min(n,max(0,j))]; a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c1,c2=tuple(b[q]+(d[q]-a[q])*.17 for q in(0,1)),tuple(d[q]-(e[q]-b[q])*.17 for q in(0,1)); return tuple((1-f)**3*b[q]+3*(1-f)**2*f*c1[q]+3*(1-f)*f*f*c2[q]+f**3*d[q] for q in(0,1))
OCU=lado('OCUPADO',(206,50,60),66)
def saida(t):
    if t<21.02:
        im=poe(zero(),TUB); s,c=S()
        for k in range(4):
            u=(t-T5-.02-k*.17)/1.62
            if 0<u<1: x,y=_pt(u**.9); x2,y2=_pt(min(1,u**.9+.01)); c.save(); c.translate(x,y); c.rotate(math.atan2(y2-y,x2-x)-math.pi/2); semente(c,0,0,.72,0,False,(0,.5),'ri'); c.restore(); [risco(c,[(x-(x2-x)*q*3+10*q,y-(y2-y)*q*3-60),(x-(x2-x)*q*3+10*q,y-(y2-y)*q*3-110)],7,(255,255,255,.8)) for q in(-1,1)]
        return move(poe(im,A(s)),(0,0),1.02)
    im=poe(zero(),WC); im=cola(im,OCU,540,700,mola(t,21.05,13,8)*(1+.02*math.sin(t*9)),-2); d=t-21.7
    if d>0: s,c=S(); [elip(c,540+math.cos(a)*(60+380*v*min(1,d*2)),1480+math.sin(a)*70-520*v*d+620*d*d,16,20,(150,216,250),6) for a,v in((-.2,1.),(-.8,.8),(-1.5,1.1),(-2.2,.9),(-2.9,1.),(-1.1,.6),(-1.9,.7)) if d<1.]; im=poe(im,A(s))
    im=com_pipo(im,x=900,y=1690,esc=.62,t=t,boca='o' if t>21.7 else 'reta',olhar='esq',pula=0); return move(im,tremor(t,[(21.02,10),(21.7,16)]),1.02+.03*sm(21.,T6,t))
def quadro(t): return quintal(t) if t<T0 else raiox(t) if t<T2 else tosse(t) if t<T3 else tira(t) if t<T4 else barriga(t) if t<T5 else saida(t) if t<T6 else quintal(t,True)
if __name__=='__main__': roda(quadro,TM,'engoliu caroço árvore barriga ervilha brotou pulmão tossia meses séria brotinho bem lata difícil ácido luz melancia direto sai ela',dict(A=faixa(['Sua mãe: “engoliu o caroço?','vai nascer uma árvore aí”'],66),B=faixa(['Engoliu o caroço'],82)),T0,lambda t:1640 if t<T0 or t>=T6 else 1560 if t<T2 else 1660 if t<T3 else 1570 if t<12.36 else 1400 if t<T4 else 1640 if t<T5 else 1240 if t<21.02 else 1300,round(FIM*30))
