# Trecho 2 do longo em 16:9: a cabeca de Jano no meio da virada, noite de um lado e manha do outro, titulo inteiro atras e o arco com a porta a direita.
import os; os.environ['LONGO16']='1'
import sys
import jano as Z
from jano import *
CX=960
CAMH=[(0,(960,540,1.12)),(BATE,(960,540,1.20)),(.8,(960,540,1.0)),(1.9,(960,540,1.02)),(3.2,(960,500,1.05)),(3.4,(960,495,1.08)),(4.4,(1000,545,1.0)),(4.8,(1010,560,1.03)),(6.3,(960,540,1.0)),(7.0,(720,520,1.14)),(7.75,(705,520,1.16)),(8.35,(1210,520,1.14)),(9.0,(1225,520,1.16)),(9.6,(960,540,1.0)),(10.9,(960,540,1.03)),(12.4,(960,535,1.06)),(14.8,(960,510,1.10)),(15.4,(960,540,1.02)),(16.6,(960,540,1.0)),(19.9,(960,490,1.08)),(20.1,(960,480,1.12)),(21.8,(960,540,1.0)),(24.4,(960,540,1.04)),(27.8,(1000,560,1.06)),(28.3,(1100,560,1.10)),(29.2,(1420,690,1.42)),(30.6,(1200,590,1.12)),(33.9,(960,540,1.0))]
# arco grande, cor por lado da tela
ESH=.60; kh=ESH*S; qh=cv2.resize(Z.gq_,None,fx=kh,fy=kh,interpolation=cv2.INTER_AREA).astype(np.float32); gh=np.clip((qh-60)/152,0,1)[...,None]; VXh=(2134-60)*ESH; VYh=(1800-60)*ESH; XP=1500; CHH=960.   # vao em x=1500
mh=cv2.resize(Z.mk,(qh.shape[1],qh.shape[0]),interpolation=cv2.INTER_AREA); Xh=np.arange(qh.shape[1])[None,:,None]/S-VXh+XP
cah=np.where(Xh<CX,ret(gh,(14,18,60),(150,182,230)),ret(gh,(74,14,18),(255,206,124))); ch_,eh=corta(cah.astype(np.float32),mh,5); ARCH=Rec(ch_,eh); pdh=(ARCH.a.shape[1]-qh.shape[1])//2; ARCH.ax=VXh*S+pdh; ARCH.ay=VYh*S+pdh; KP=1.40
CEUH=folha(3000,1800,NAVY,0,g=.05); DIAH=folha(1700,1800,RED,0,g=.03); DIAH.ax=0; CHAH=Rec(np.concatenate([CHA.c[:,:int(1500*S)],CHB.c[:,:int(1100*S)]],1),np.full((CHA.c.shape[0],int(1500*S)+int(1100*S)),255,np.uint8)); CHAH.ax=1500*S; CHAH.ay=0
Z.TH=330
def LT(t,w): Z.TH=330; return Z.letras_(t,w)
TJ,TO,TU=LT('JANEIRO',1640),LT('JANO',1240),LT('JANUÁRIO',1720)
FO=[(300,330,230,YE,30,.0,3.6),(620,200,140,(255,122,150),22,1.2,3.1),(130,680,170,(120,200,235),24,2.1,3.9),(560,700,120,CR,18,.6,2.8)]; rr_=np.random.default_rng(3); ES=[(rr_.uniform(-80,960),rr_.uniform(-60,900),rr_.uniform(1.5,4.5),rr_.uniform(0,6)) for _ in range(120)]
CF=[(rr_.uniform(0,1920),rr_.uniform(-800,0),rr_.uniform(160,340),rr_.uniform(0,6),int(rr_.integers(0,5))) for _ in range(110)]
def quadro(t0):
    Q=Z.Q; t=math.floor(t0*15+1e-6)/15; cx,cy,z=tr(t0,CAMH); h=sum(tremor(t0,g,a) for g,a in((BATE,24),(3.28,11),(11.05,6),(11.72,6),(16.0,7),(19.9,12),(21.75,8),(28.32,15)))
    Q.abre(cx+h+5*math.sin(t0*.8),cy+h*.6+5*math.sin(t0*.63),z,.4*math.sin(t0*.55)+h*.03); noite=sm(27.7,28.0,t0)-sm(29.1,30.0,t0); neu=sm(14.75,15.1,t0)-sm(16.2,16.7,t0)
    Q.poe(CEUH,M(960,540),-160,0)
    for x,y,r,f in ES:
        q=Q.T(M(x,y),-120)@np.array([0,0,1.]); X,Y=q[0],q[1]
        if 0<X<W and 0<Y<H: cv2.circle(Q.CO,(int(X),int(Y)),max(1,int(r*(.7+.5*math.sin(t*3+f)))),(150,165,215),-1,cv2.LINE_AA)
    for x,y,r,c,n,a,per in FO:
        d=((t0+a)%per)/per; q=Q.T(M(x,y),-90)@np.array([0,0,1.]); R0=r*sai(0,.35,d)*Q.z
        if d<.9:
            for k in range(n):
                an=2*math.pi*k/n+x; i0=R0*min(.92,max(.12,d*1.15)); f=lambda rr:(int(q[0]+rr*math.cos(an)),int(q[1]+rr*math.sin(an)+R0*.22*(rr/max(R0,1))**2+d*d*60)); cv2.line(Q.CO,f(i0),f(R0),c,max(1,int(5*(1-d)+1)),cv2.LINE_AA); cv2.circle(Q.CO,f(R0),max(1,int(6*(1-d)+1)),CR,-1,cv2.LINE_AA)
    ab=sm(BATE-.1,BATE+.12,t0); xd=CX+1150*(1-ab); esq=Q.CO.copy(); Q.poe(DIAH,M(xd,540),-150,0); Q.poe(RAI,M(CX,700,t0*7),-150,0); Q.poe(SOL,M(CX,700,0,.92+.02*math.sin(t0*3)),-120,.25)
    B=Q.T(M(xd,540),-150); xs=[(B@np.array([0,y,1.]))[0] for y in(-900,900)]; ys=[(B@np.array([0,y,1.]))[1] for y in(-900,900)]; X=np.interp(np.arange(H),ys,xs); ms=(np.arange(W)[None]<X[:,None]); Q.CO[ms]=esq[ms]; Q.LM[ms]=1
    sub=560*(1-sai(4.15,4.7,t0)) if t>1.2 else 560; ya=CHH+sub; Q.poe(ARCH,M(XP,ya),0,.8,raio=16); Q.poe(CHAH,M(CX,ya+66),-1,0)
    op=tr(t,[(0,0.),(4.75,0.),(5.2,.55),(6.2,.35),(16,.35),(17,0.),(29.1,0.),(29.75,1.),(40,1.)]); Q.poe(VAO,M(XP,ya,0,KP),1,0,luz=1.25)
    p=lambda a,hh,d=.42:hh*math.sin(min(1,max(0,(t-a)/d))*math.pi) if a<=t<a+d else 0
    px=tr(t,[(0,1820.),(4.6,1820.),(5.6,1590.),(8.7,1600.),(10.8,1600.),(12.0,1660.),(16.5,1660.),(17.3,1520.),(22.5,1520.),(24.0,1640.),(27.5,1640.),(28.1,1590.),(29.0,1590.),(30.9,1505.),(33.9,1500.)]); an=4.6<t<5.6 or 11<t<12 or 16.5<t<17.3 or 22.5<t<24 or 27.5<t<28.1 or t>29.8; pg=8*math.sin(t*11) if an else 2.4*math.sin(t*2.6); pe=tr(t,[(0,1.),(30,1.),(33.9,.74)])
    py=CHH+22-tr(t,[(0,0.),(29.8,0.),(30.9,24.),(33.9,58.)])-(p(5.7,34)+p(11.05,50)+p(11.72,40)+p(17.6,22,.25)+p(18,22,.25)+p(18.4,22,.25)+p(19.9,44)+p(24.8,54)+p(25.4,40)+p(28.32,60)+(8*abs(math.sin(t*11)) if an else 0))
    if t>30.9: Q.poe(PIPO,M(px,py+sub,pg,pe),2,.6)
    for r,ax in((PE,XP-DW/2*KP),(PD,XP+DW/2*KP)): Q.poe(r,M(ax,ya,0,max(.06,1-op*.94)*KP,KP),3,.7,luz=1.-.45*op)
    if t<=30.9: Q.poe(PIPO,M(px,py+sub,pg,pe),14,.7)
    TY=232.
    def pal(T,a,b):
        for i,(r,x) in enumerate(T):
            e=mola(t,a+i*.035,.4,2.4) if a>0 else 1
            if e>0 and t<b: Q.poe(r,M(CX+x,TY-7*math.sin(t*2.6+i*.8),1.4*math.sin(t*1.7+i),max(.05,e)),24+8*math.sin(t*2+i),.75,9)
    if BATE<=t<3.16: pal(TJ,.0,99)
    elif 3.16<=t<19.86:
        d=t-3.16
        if d<.8:
            for i,(r,x) in enumerate(TJ[3:]): Q.poe(r,M(CX+x+(60+60*i)*d,TY+1500*d*d-260*d*(1+i%2),(i-1.5)*110*d),60,.6,9)
        for i,(r,x) in enumerate(TO):
            u=sm(0,.22,d); xx=(TJ[i][1] if i<3 else x)*(1-u)+x*u; zz=24+((1-min(1,d/.14)**2)*500 if i==3 else 0); Q.poe(r,M(CX+xx,TY-7*math.sin(t*2.6+i*.8),1.4*math.sin(t*1.7+i)),zz,.75,9)
    elif 19.86<=t<21.72: pal(TU,19.84,99)
    elif t>=21.72: pal(TJ,21.70,99)
    CY=600.; flu=8*math.sin(t*1.5); EB=.98
    if t<BATE: u=t/BATE; Q.poe(MOE,M(CX,540,-40*(1-u)**2,.86+.34*u**2),60+90*u,.7,4)
    else:
        d=t-BATE; ab_=170*math.exp(-d*3.4)*abs(math.cos(d*8)); br=EB*(1+.10*math.exp(-d*6)); va=9*(sm(6.5,7.0,t)-sm(7.7,8.0,t)); vd=9*(sm(7.8,8.35,t)-sm(9.0,9.5,t)); sep=60*(sm(11.0,11.3,t)-sm(14.7,15.0,t))+10*math.sin(t*2)*(sm(9.1,9.4,t)-sm(9.9,10.3,t))
        for rA,rB,s,vv in((CE,NE,-1,va),(CD,ND,1,vd)):
            mt=M(CX+s*(ab_+sep+vv*3),CY+flu-vv,s*(1.2*math.sin(t*1.3)+ab_*.05+vv*.35),br*(1+vv*.006)); Q.poe(rA,mt,30,.8); neu>0 and Q.poe(rB,mt,30,0,alfa=neu)
    for s,a,F_,xf in((-1,6.95,F31,250),(1,8.15,F1,1690)):
        o=sm(a-.2,a+.15,t)*(1-sm(10.0,10.4,t))
        if o>0:
            for k in range(3): w=((t*1.2+k/3)%1); Q.poe(OLHAR,M(CX+s*(360+250*w),CY-30-10*w,0 if s>0 else 180,.8),36,.3,alfa=o*math.sin(w*math.pi)*.95)
        c=lambda *q,**k:cola(*q,**k)
        cola(F_,xf,470,t,a+.25,7 if s<0 else -6,34,1.35,14.6+(s>0)*.1)
        if t>=30.15: cola(F_,xf,480,t,30.4+(s>0)*.35,7 if s<0 else -6,34,1.35)
    cola(S_DEUS,440,470,t,4.12,-3,44,1.05,fim=6.75); cola(MOEP,1420,480,t,5.35,8,40,1.5,fim=7.7); cola(S_MOE,1430,690,t,5.6,-3,52,1.2,fim=7.75)
    cola(S_VE,400,770,t,11.05,-7,46,1.5,fim=12.5); cola(S_NO,1500,770,t,11.72,6,46,1.5,fim=12.6); cola(XIS,400,770,t,12.12,0,60,1.5,fim=12.5,alto=300); cola(XIS,1500,770,t,12.3,0,60,1.5,fim=12.6,alto=300)
    cola(S_OV,420,800,t,13.1,-3,44,1.2,fim=16.6); cola(S_IG,960,905,t,15.95,-2,50,1.1,fim=17.2); cola(S_TR,440,470,t,17.5,-3,44,1.2,fim=21.6); cola(S_MES,1450,480,t,20.8,3,50,1.2,fim=22.2)
    for i,(r,x,y,g_) in enumerate(((TAM,150,430,-14),(FIG,1770,430,12),(MEL,330,700,6),(TAM,1650,700,20),(FIG,560,820,-8),(MEL,1340,800,-6))): cola(r,x,y,t,23.35+i*.17,g_,42,1.5,fim=27.3+.05*i)
    cola(B1,430,480,t,24.72,-5,54,1.25,27.4); cola(B2,1500,480,t,25.05,5,54,1.25,27.45); cola(S_DOC,960,905,t,24.1,-2,44,1.1,fim=27.5); cola(S_MN,470,480,t,28.34,-3,48,1.3,fim=31.6)
    for i,(r,x,y,g_) in enumerate(zip(PR,(420,1480,250,1700,520,1420),(300,300,760,760,620,560),(-8,7,5,-6,-4,8))): cola(r,x,y-14*max(0,t-32.4-i*.05),t,31.95+i*.12,g_,50,1.25)
    if t>30.2:
        for x,y,v_,f,c in CF:
            y2=y+(t-30.2)*v_*1.7
            if -60<y2<1100: Q.poe(CORC[c],M(x+34*math.sin(t*3+f),y2,t*160+f*60,1,max(.15,abs(math.cos(t*6+f)))),70,.35)
    esc=1-.92*(sm(ESCURO[0],ESCURO[0]+.15,t0) if t0<28.3 else 0); g=GH.copy(); g=g*(1-.45*noite) if noite>0 else g; ab2=sm(29.1,29.7,t0)*(1-sm(32.4,33.4,t0)*.6)
    im=Q.fecha(cv2.warpAffine(g,np.float32([[1,0,18*math.sin(t0*.7)],[0,1,14*math.sin(t0*.5)]]),(480,270),borderMode=1),np.array((.92,.88,.82))*esc,np.array((.34,.35,.40))*esc*(1-.25*noite)+.004,1.0)
    if ab2>0: q=Q.T(M(XP,CHH-260),2)@np.array([0,0,1.]); gl=np.exp(-(((YH[1]*4-q[0])/420)**2+((YH[0]*4-q[1])/460)**2)); gl=cv2.resize((gl*ab2*70).astype(np.float32),(W,H))[...,None]; im=np.clip(im+gl*np.float32((1,.82,.42)),0,255).astype(np.uint8)
    return im
YH=np.mgrid[0:270,0:480].astype(np.float32); GH=(1.10-.42*np.hypot((YH[1]-200)/480,(YH[0]-80)/270)).astype(np.float32)
if __name__=='__main__':
    ims=[cv2.resize(quadro(float(x)),None,fx=float(sys.argv[2]),fy=float(sys.argv[2]),interpolation=3) for x in sys.argv[1].split(',')]; c=int(sys.argv[3]); ims+=[ims[0]*0]*(-len(ims)%c); cv2.imwrite('/tmp/la01/h_jano.jpg',np.vstack([np.hstack(ims[i:i+c]) for i in range(0,len(ims),c)])[...,::-1],[1,86])
