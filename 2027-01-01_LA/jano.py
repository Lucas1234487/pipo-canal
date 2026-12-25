# Short 3, estilo colagem de acervo: denario com Jano (Art Institute of Chicago, CC0) e gravura do Arco de Jano (Piranesi, The Met, dominio publico).
import sys
from papel import *
import papel as PP
sys.path.insert(0,'/home/claude/pipo-canal/testes/ano_novo_direcoes/fonte'); import com
NAVY=(20,27,74);RED=(232,64,38);CR=(247,238,214);YE=(255,196,46);SR='/tmp/la01/src/'
ESCURO=(27.92,28.28); BATE=.27
EVENTOS=dict(silencio=(27.88,28.30),sons=[(.0,'vento',1.),(BATE,'bate',1.3),(BATE,'rasgo',1.),(3.20,'papel',1.),(3.28,'bate',.7),(4.1,'papel',.9),(4.75,'toc',1.),(6.55,'vento',.8),(7.2,'papel',1.),(7.85,'vento',.9),(8.3,'papel',1.),(9.1,'vento',.7),(11.0,'papel',1.1),(11.05,'toc',.8),(11.68,'papel',1.1),(11.72,'toc',.8),(12.15,'rasgo',1.),(13.1,'papel',.8),(14.9,'plim',.9),(15.0,'vento',.5),(16.0,'bate',.5),(17.5,'papel',.7),(19.9,'bate',.8),(21.17,'papel',.9),(21.75,'bate',.6),(22.4,'papel',.6)]+[(23.3+.17*k,'papel',.5) for k in range(6)]+[(24.7,'toc',.7),(24.75,'plim',.8),(26.1,'plim',.6),(28.30,'sino',1.),(28.32,'bate',.9),(29.15,'vento',.9),(29.2,'toc',1.),(32.3,'vento',.8),(32.35,'plim',1.)])
def ret(a,A,B): return np.float32(A)*(1-a)+np.float32(B)*a
AZE,AZC=(9,14,52),(176,212,244); VME,VMC=(92,14,20),(255,232,176); NEU,NEC=(44,30,36),(255,240,206)
# cabeca de Jano, da moeda
k=1000/1000.; den=cv2.imread(SR+'den3.jpg'); a=den[250:1180,420:1420]
P=[(100,284),(118,262),(118,236),(136,232),(180,260),(205,262),(230,192),(250,192),(264,262),(296,260),(312,288),(332,214),(354,214),(356,244),(376,230),(398,238),(402,298),(436,326),(448,362),(464,408),(502,448),(482,468),(456,476),(438,487),(464,518),(464,536),(450,549),(472,570),(472,594),(442,627),(405,634),(372,628),(352,618),(352,650),(378,692),(388,720),(413,726),(413,740),(196,740),(194,728),(216,705),(236,662),(240,630),(208,644),(160,655),(130,643),(92,638),(88,612),(124,598),(98,580),(94,564),(108,551),(94,535),(104,518),(118,503),(68,496),(66,478),(93,466),(103,410),(112,382),(130,358),(134,338),(116,312)]
x0,x1,y0,y1=60,508,186,746; HL=700.; sc=HL*S/(x1-x0); g=cv2.createCLAHE(2.2,(4,4)).apply(cv2.cvtColor(a[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY)); g=cv2.resize(g,None,fx=sc,fy=sc,interpolation=cv2.INTER_LANCZOS4).astype(np.float32); g=g+.7*(g-cv2.GaussianBlur(g,(0,0),14)); g=np.clip((g-38)/162,0,1); g=np.where(np.arange(g.shape[1])[None]<(272-x0)*sc,g**.72,g**.9); hh,ww=g.shape
m=Image.new('L',(ww,hh),0); ImageDraw.Draw(m).polygon([((x-x0)*sc,(y-y0)*sc) for x,y in P],fill=255); m=np.asarray(m.filter(ImageFilter.GaussianBlur(7)).point(lambda v:255 if v>127 else 0).filter(ImageFilter.GaussianBlur(1.2))) if (ImageFilter:=__import__('PIL.ImageFilter',fromlist=['x'])) else 0
yy,xx=np.mgrid[0:hh,0:ww]; p=5.4*S; u=(xx+yy)/1.4142*2*np.pi/p; v=(xx-yy)/1.4142*2*np.pi/p; ht=(np.cos(u)+np.cos(v))/4+.5; kk=np.clip((g-(ht*.62+.14))*5+.5,0,1); mix=(kk*.5+g*.5)[...,None]
SEAM=int((272-x0)*sc)
def corta(img,ma,borda=9):   # borda branca de tesoura
    pd=int(borda*S)+4; img=np.pad(img,((pd,pd),(pd,pd),(0,0))); ma=np.pad(ma,pd); q=int(borda*S); e=cv2.dilate(ma,cv2.getStructuringElement(2,(2*q+1,)*2)); e=np.where(cv2.GaussianBlur(e,(0,0),q*.5)>127,255,0).astype(np.uint8); f=ma[...,None]/255.; return img*f+np.float32(CR)*(1-f),cv2.GaussianBlur(e,(0,0),.9)
def meia(lado,A,B):
    ma=m.copy(); 
    if lado==0: ma[:,SEAM:]=0
    if lado==1: ma[:,:SEAM]=0
    c,e=corta(ret(mix,A,B),ma); r=Rec(c,e); pd=(r.a.shape[1]-ww)//2; r.ax=pd+SEAM; r.ay=pd+hh/2; return r
CE,CD=meia(0,AZE,AZC),meia(1,VME,VMC); NE,ND=meia(0,NEU,NEC),meia(1,NEU,NEC)
# moeda inteira (denario)
mo=den[230:1200,215:1190]; gm=cv2.cvtColor(mo,cv2.COLOR_BGR2GRAY); fm=(np.abs(mo.astype(int)-den[20,20].astype(int)).sum(2)>26).astype(np.uint8); fm=cv2.morphologyEx(fm,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)); fm=cv2.morphologyEx(fm,cv2.MORPH_OPEN,np.ones((21,21),np.uint8)); cs,_=cv2.findContours(fm,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); fm[:]=0; cv2.drawContours(fm,[max(cs,key=cv2.contourArea)],-1,255,-1); fm=cv2.GaussianBlur(fm,(0,0),2); gq=np.clip((cv2.createCLAHE(2.,(6,6)).apply(gm).astype(np.float32)-30)/190,0,1)[...,None]
def moeda(tam): kx=tam*S/mo.shape[1]; c=cv2.resize(ret(gq,(30,26,40),(250,236,205)).astype(np.float32),None,fx=kx,fy=kx,interpolation=cv2.INTER_AREA); e=cv2.resize(fm,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA); return Rec(*corta(c,e,7))
MOE=moeda(760); MOEP=moeda(235)
# arco de Jano (Piranesi)
q=cv2.imread(SR+'pir_g.jpg'); q=q[60:1950,60:3920]; gq_=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY); ink=(cv2.GaussianBlur(gq_,(0,0),5)<178).astype(np.uint8); ink[:14]=0; ink=cv2.morphologyEx(ink,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(35,35))); ink=cv2.morphologyEx(ink,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(19,19))); ink[-120:]=1
n_,l_,s_,_=cv2.connectedComponentsWithStats(ink); mk=(l_==1+np.argmax(s_[1:,4])).astype(np.uint8); n_,l_,s_,_=cv2.connectedComponentsWithStats(1-mk)
for i in range(1,n_):
    if s_[i][4]<160000: mk[l_==i]=1
ESA=.43; VX=(2134-60)*ESA; VY=(1800-60)*ESA; ks=ESA*S; qq=cv2.resize(gq_,None,fx=ks,fy=ks,interpolation=cv2.INTER_AREA).astype(np.float32); mk=cv2.resize(mk*255,(qq.shape[1],qq.shape[0]),interpolation=cv2.INTER_AREA); gg=np.clip((qq-60)/(212-60),0,1)[...,None]; X=np.arange(qq.shape[1])[None,:,None]
ca=np.where(X<VX*S,ret(gg,(14,18,60),(150,182,230)),ret(gg,(74,14,18),(255,206,124))); c,e=corta(ca.astype(np.float32),mk,5); ARC=Rec(c,e); pd=(ARC.a.shape[1]-qq.shape[1])//2; ARC.ax=VX*S+pd; ARC.ay=VY*S+pd
CHAO=1545.   # piso do vao
# portas do vao
DW,DH=246,436
def vao(cor,pint=None):
    im=Image.new('RGB',(int(DW*S),int(DH*S)),cor); d=ImageDraw.Draw(im); 
    if pint: pint(d)
    ma=Image.new('L',im.size,0); z=ImageDraw.Draw(ma); z.pieslice((0,0,im.width-1,im.width-1),180,360,fill=255); z.rectangle((0,im.width//2,im.width,im.height),fill=255); return np.asarray(im).astype(np.float32),np.asarray(ma)
def tabuas(d):
    for x in range(0,DW,31): d.line((x*S,0,x*S,DH*S),fill=(84,38,20),width=int(4*S))
    for y in(120,250,380): d.rectangle((0,y*S,DW*S,(y+20)*S),fill=(222,160,60)); [d.ellipse(((x-6)*S,(y+4)*S,(x+6)*S,(y+16)*S),fill=(90,50,20)) for x in range(16,DW,31)]
    d.line((DW/2*S,0,DW/2*S,DH*S),fill=(50,20,12),width=int(5*S)); [d.ellipse(((DW/2+s*22-9)*S,205*S,(DW/2+s*22+9)*S,223*S),fill=(255,214,110)) for s in(-1,1)]
cp,mp=vao((132,62,32),tabuas); cp=grao(cp,.05); h2=int(DW*S/2); PE=Rec(cp[:,:h2],mp[:,:h2]); PE.ax=0; PE.ay=PE.a.shape[0]; PD=Rec(cp[:,h2:],mp[:,h2:]); PD.ax=PD.a.shape[1]; PD.ay=PD.a.shape[0]
def luzv(d): [d.polygon([(DW/2*S,DH*S),((DW/2+900*math.cos(a))*S,(DH-900*math.sin(a))*S),((DW/2+900*math.cos(a+.13))*S,(DH-900*math.sin(a+.13))*S)],fill=(255,246,200)) for a in np.arange(0,3.2,.26)]
cl,ml=vao((255,214,84),luzv); VAO=Rec(cl,ml); VAO.ay=VAO.a.shape[0]
CHA=folha(2400,520,NAVY,0); CHB=folha(1200,520,RED,0)
# fundo: noite e amanhecer
CEU=folha(2600,2600,NAVY,0,g=.05); DIA=folha(1400,2600,RED,0,g=.03); DIA.ax=0
def raio(): return svg(3000,3000,''.join(f'<path d="M1500 1500 L{1500+2100*math.cos(math.radians(a)):.0f} {1500+2100*math.sin(math.radians(a)):.0f} L{1500+2100*math.cos(math.radians(a+6)):.0f} {1500+2100*math.sin(math.radians(a+6)):.0f}Z" fill="#f47034"/>' for a in range(0,360,12)),0.)
RAI=raio(); SOL=svg(1000,1000,'<circle cx="500" cy="500" r="480" fill="#ffc42e"/>')
r_=np.random.default_rng(7); EST=[(r_.uniform(-60,540),r_.uniform(60,1150),r_.uniform(1.5,4.5),r_.uniform(0,6)) for _ in range(90)]
FOG=[(150,600,215,YE,30,.0,3.6),(400,520,130,(255,122,150),22,1.2,3.1),(70,900,150,(120,200,235),24,2.1,3.9),(330,850,110,CR,18,.6,2.8)]
def mascara_dir(rec,mt):   # so a metade direita do mundo aparece
    pass
# titulos
AN='Anton'; TH=236
def tit(t,w,cor=CR): f=letra(t,TH,cor,AN,w,3); f.esc=(8,9,34); return f
def letras_(t,w):   # letras separadas para o JAN|EIRO -> JANO
    f=fonte(AN,400); b=ImageDraw.Draw(Image.new('L',(9,9))).textbbox((0,0),t,font=f); tot=b[2]-b[0]; o=[]; k=w/tot
    for i,ch in enumerate(t):
        xa=f.getlength(t[:i])-b[0]; bb=ImageDraw.Draw(Image.new('L',(9,9))).textbbox((0,0),ch,font=f); L=Image.new('L',(bb[2]-bb[0],b[3]-b[1])); ImageDraw.Draw(L).text((-bb[0],-b[1]),ch,font=f,fill=255); r=relevo(np.asarray(L.resize((max(2,int(L.width*k*S)),int(TH*S)),3)),CR,3); r.esc=(8,9,34); o.append((r,(xa+bb[0]+L.width/2)*k-w/2))
    return o
T_JAN=letras_('JANEIRO',880); T_JANO=letras_('JANO',620); T_JUA=letras_('JANUÁRIO',900)
def tira(t,h,cor,tinta,fn='Archivo Black',pad=26):
    f=fonte(fn,h*.62*S); w=f.getlength(t)/S+2*pad; r=folha(w,h,cor,0,lambda im,d:d.text((im.width/2,im.height*.51),t,font=f,fill=tinta,anchor='mm')); n=r.a.shape[1]; rr=np.random.default_rng(len(t)); j=r.a.shape[0]
    for s in(0,1): e=np.interp(np.arange(j),np.linspace(0,j,9),rr.uniform(0,9*S,9)); [r.a.__setitem__((y,slice(0,int(e[y])) if s==0 else slice(n-int(e[y]),n)),0) for y in range(j)]
    return r
S_DEUS=tira('DEUS ROMANO DAS PORTAS',82,(255,250,238),NAVY); S_MOE=tira('MOEDA ROMANA, 119 A.C.',52,YE,(40,24,30)); S_OV=tira('OVÍDIO, POETA ROMANO',62,(255,250,238),NAVY); S_IG=tira('IGUAL DOS DOIS LADOS',84,YE,(40,24,30)); S_VE=tira('VELHO',110,(255,250,238),(32,48,130)); S_NO=tira('NOVO',110,(255,250,238),(214,44,30)); S_TR=tira('EXPLICAÇÃO TRADICIONAL',62,YE,(40,24,30)); S_MES=tira('O MÊS DE JANO',84,(255,250,238),(214,44,30)); S_DOC=tira('DOCES E BOAS PALAVRAS',78,(255,250,238),NAVY); S_MN=tira('MEIA-NOITE',96,YE,(40,24,30))
XIS=svg(300,130,'<path d="M12 20 L288 112 M286 14 L14 116" stroke="#e02818" stroke-width="20" stroke-linecap="round"/>')
def flh(dia,mes,ano,cor):
    def p(im,d): w,h=im.size; d.rectangle((0,0,w,60*S),fill=cor); d.text((w/2,32*S),mes,font=fonte('Archivo Black',34*S),fill=(255,250,238),anchor='mm'); d.text((w/2,140*S),dia,font=fonte(AN,140*S),fill=cor,anchor='mm'); d.text((w/2,238*S),ano,font=fonte('Archivo Black',36*S),fill=(30,24,40),anchor='mm')
    return folha(216,268,(252,248,236),0,p)
F31,F1=flh('31','DEZ','2026',(32,48,130)),flh('1','JAN','2027',(214,44,30))
OLHAR=svg(330,60,''.join(f'<circle cx="{14+k*30}" cy="30" r="{4+k*.9}" fill="#ffc42e"/>' for k in range(11)))
def borda_(r,b=6): c,e=corta(r.c.astype(np.float32),r.a,b); return Rec(c,e)
TAM=borda_(svg(110,130,'<path d="M55 14 C84 10 98 44 94 78 C90 112 72 124 55 124 C38 124 20 112 16 78 C12 44 26 10 55 14Z" fill="#6b3a1e"/><path d="M34 34 C28 60 30 92 40 108 M58 26 C54 60 58 96 62 114 M78 34 C82 60 80 90 72 106" stroke="#9a5c30" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M48 16 L62 16 L58 2 L52 2Z" fill="#c99a52"/>'))
FIG=borda_(svg(140,150,'<path d="M70 20 C88 40 128 62 126 100 C124 134 96 144 70 144 C44 144 16 134 14 100 C12 62 52 40 70 20Z" fill="#5a2f63"/><path d="M70 20 C66 12 68 6 74 2" stroke="#4c7a34" stroke-width="9" stroke-linecap="round" fill="none"/><path d="M44 74 C34 94 36 116 48 130 M70 60 C66 90 68 118 72 136 M96 74 C106 94 104 116 92 130" stroke="#8a5496" stroke-width="4" fill="none"/>'))
MEL=borda_(svg(150,160,'<rect x="22" y="34" width="106" height="118" rx="26" fill="#e39a1c"/><rect x="16" y="18" width="118" height="28" rx="10" fill="#a9572b"/><rect x="36" y="72" width="78" height="46" rx="6" fill="#fff4d6"/><text x="75" y="106" font-family="Archivo Black" font-size="29" text-anchor="middle" fill="#7a3f1c">MEL</text>'))
def balao(t,l): return borda_(svg(300,170,f'<path d="M20 10 H280 V120 H{70 if l else 230} L{30 if l else 270} 162 L{110 if l else 190} 120 H20Z" fill="#fffaee"/><text x="150" y="84" font-family="Archivo Black" font-size="50" text-anchor="middle" fill="#14204a">{t}</text>'),5)
B1,B2=balao('SAÚDE!',1),balao('SORTE!',0); PR=[tira(t,60,(255,250,238),c) for t,c in(('EU PROMETO…',NAVY),('ESTE ANO…',(214,44,30)),('AGORA VAI!',(20,120,80)),('EU PROMETO…',(214,44,30)),('DESTA VEZ…',NAVY),('ESTE ANO…',(20,120,80)))]
def pipo_():
    pp=com.pipo(); k=(150*S)/pp.height; pp=pp.resize((int(pp.width*k),int(150*S)),3); a=np.array(pp); r=Rec(*corta(a[...,:3].astype(np.float32),a[...,3],4)); r.ay=r.a.shape[0]-7; return r
PIPO=pipo_()
CAM=[(0,(540,860,1.10)),(BATE,(540,850,1.20)),(.8,(540,950,1.0)),(1.9,(540,950,1.02)),(3.2,(540,900,1.06)),(3.4,(540,890,1.09)),(4.4,(540,955,1.0)),(4.8,(540,985,1.03)),(6.3,(540,960,1.02)),(7.0,(430,930,1.13)),(7.75,(420,930,1.15)),(8.35,(650,930,1.13)),(9.0,(660,930,1.15)),(9.6,(540,955,1.0)),(10.9,(540,945,1.03)),(12.4,(540,935,1.05)),(14.8,(540,900,1.08)),(15.4,(540,945,1.02)),(16.6,(540,950,1.0)),(19.9,(540,900,1.05)),(20.1,(540,895,1.09)),(21.8,(540,950,1.01)),(24.4,(540,955,1.03)),(27.8,(540,985,1.05)),(28.3,(540,1000,1.05)),(29.2,(540,1050,1.12)),(30.6,(540,985,1.03)),(33.5,(540,955,1.0))]
Q=Mesa((.45,.85)); PX=(1.,1.)
CFT=[(r_.uniform(0,1080),r_.uniform(-900,0),r_.uniform(160,340),r_.uniform(0,6),int(r_.integers(0,5))) for _ in range(70)]; CORC=[folha(18,30,c) for c in(YE,CR,(255,122,150),(120,200,235),(240,90,60))]
def tremor(t,g,a): d=t-g; return a*math.exp(-d*8)*math.sin(d*58) if d>=0 else 0
def cola(r,x,y,t,a,g=0,z=26,e=1.,fim=99,alto=520,esp=0):   # chega de cima e gruda; no fim, descola e cai
    if t<a-.18 or t>fim+.6: return
    u=min(1.,max(0,(t-a+.18)/.18)); zz=z+(1-u*u)*alto; dy=0; gg=g+(1-u)*16
    if t>fim: d=t-fim; dy=1900*d*d; gg+=80*d
    Q.poe(r,M(x,y+dy,gg+.8*math.sin(t*2.6+x),e),zz,.75,esp)
def quadro(t0):
    t=math.floor(t0*15+1e-6)/15; cx,cy,z=tr(t0,CAM); h=sum(tremor(t0,g,a) for g,a in((BATE,24),(3.28,11),(11.05,6),(11.72,6),(16.0,7),(19.9,12),(21.75,8),(28.32,15)))
    Q.abre(cx+h+5*math.sin(t0*.8),cy+h*.6+5*math.sin(t0*.63),z,.4*math.sin(t0*.55)+h*.03)
    noite=sm(27.7,28.0,t0)-sm(29.1,30.0,t0); neu=sm(14.75,15.1,t0)-sm(16.2,16.7,t0)
    Q.poe(CEU,M(540,960),-160,0)
    for x,y,r,f in EST:
        q=Q.T(M(x,y),-120)@np.array([0,0,1.]); X,Y=q[0],q[1]
        if 0<X<W and 0<Y<H: cv2.circle(Q.CO,(int(X),int(Y)),max(1,int(r*(.7+.5*math.sin(t*3+f)))),(150,165,215),-1,cv2.LINE_AA)
    for x,y,r,c,n,a,per in FOG:
        d=((t0+a)%per)/per; q=Q.T(M(x,y),-90)@np.array([0,0,1.]); R0=r*sai(0,.35,d)*Q.z; 
        if d<.9:
            for k in range(n):
                an=2*math.pi*k/n+x; i0=R0*min(.92,max(.12,d*1.15)); f=lambda rr:(int(q[0]+rr*math.cos(an)),int(q[1]+rr*math.sin(an)+R0*.22*(rr/max(R0,1))**2+d*d*60)); cv2.line(Q.CO,f(i0),f(R0),c,max(1,int(5*(1-d)+1)),cv2.LINE_AA); cv2.circle(Q.CO,f(R0),max(1,int(6*(1-d)+1)),CR,-1,cv2.LINE_AA)
    # amanhecer: metade direita entra com o golpe
    ab=sm(BATE-.1,BATE+.12,t0); xd=540+620*(1-ab); esq=Q.CO.copy(); Q.poe(DIA,M(xd,960),-150,0); Q.poe(RAI,M(540,1130,t0*7),-150,0); Q.poe(SOL,M(540,1130,0,1+.02*math.sin(t0*3)),-120,.25)
    B=Q.T(M(xd,960),-150); xs=[(B@np.array([0,yy_,1.]))[0] for yy_ in(-1200,1200)]; ys=[(B@np.array([0,yy_,1.]))[1] for yy_ in(-1200,1200)]; X=np.interp(np.arange(H),ys,xs); ms=(np.arange(W)[None]<X[:,None]); Q.CO[ms]=esq[ms]; Q.LM[ms]=1
    # arco com o vao no eixo da virada
    sub=520*(1-sai(4.15,4.7,t0)) if t<4.8 else 0; sub=sub if t>1.2 else 520; ya=CHAO+sub
    Q.poe(CHA,M(540,ya+330),-6,0); Q.poe(ARC,M(540,ya),0,.8,raio=16); Q.poe(CHB,M(1140,ya+330),-2,0); 
    Q.poe(folha_ch,M(540,ya+330),-1,0)
    ap=[(4.8,.30),(5.6,.0),(9.0,.0)]; op=tr(t,[(0,0.),(4.75,0.),(5.2,.55),(6.2,.35),(16,.35),(17,0.),(29.1,0.),(29.75,1.),(40,1.)]); Q.poe(VAO,M(540,ya),1,0,luz=1.25)
    dentro=t>31.1; 
    if not dentro or True:
        pass
    px,py,pg,pz=pipo_h(t)
    if t>30.9: Q.poe(PIPO,M(px,py+sub,pg,pz),2,.6)
    for r,s,ax in((PE,1,540-DW/2),(PD,-1,540+DW/2)): Q.poe(r,M(ax,ya,0,max(.06,1-op*.94),1.),3,.7,luz=1.-.45*op)
    if t<=30.9: Q.poe(PIPO,M(px,py+(sub if t<4.8 else 0),pg,pz),14,.7)
    # titulo: JANEIRO -> JANO -> JANUARIO -> JANEIRO
    TY=330.; res=1+.05*math.sin(t*2)
    def pal(T,a,b,sai_=None):
        for i,(r,x) in enumerate(T):
            e=mola(t,a+i*.035,.4,2.4) if a>0 else 1
            if e<=0 or t>=b: continue
            Q.poe(r,M(540+x,TY-7*math.sin(t*2.6+i*.8),1.6*math.sin(t*1.7+i),max(.05,e)),24+8*math.sin(t*2+i),.75,8)
    if t<3.16: 
        kz=1 if t>=BATE else 0
        if kz: pal(T_JAN,.0,99)
    elif t<19.86:
        d=t-3.16
        if d<.8:
            for i,(r,x) in enumerate(T_JAN[3:]): Q.poe(r,M(540+x+(60+40*i)*d,TY+1500*d*d-260*d*(1+i%2),(i-1.5)*110*d),60,.6,8)
        for i,(r,x) in enumerate(T_JANO):
            u=sm(0,.22,d); xx=(T_JAN[i][1] if i<3 else x)*(1-u)+x*u; zz=24; e=1.
            if i==3: k=min(1,max(0,(d-.0)/.14)); zz=24+(1-k*k)*500
            Q.poe(r,M(540+xx,TY-7*math.sin(t*2.6+i*.8),1.6*math.sin(t*1.7+i)),zz,.75,8)
    elif t<21.72: pal(T_JUA,19.84,99)
    else: pal(T_JAN,21.70,99)
    # cabeca
    CY=800.; flu=8*math.sin(t*1.5)
    if t<BATE:
        u=t/BATE; Q.poe(MOE,M(540,CY-10,-40*(1-u)**2,.80+.34*u**2,(.80+.34*u**2)*1.),60+90*u,.7,4)
    else:
        d=t-BATE; ab_=150*math.exp(-d*3.4)*abs(math.cos(d*8)); br=1+.10*math.exp(-d*6)
        vira_=9*(sm(6.5,7.0,t)-sm(7.7,8.0,t)); vd=9*(sm(7.8,8.35,t)-sm(9.0,9.5,t)); sep=46*(sm(11.0,11.3,t)-sm(14.7,15.0,t))+10*math.sin(t*2)*(sm(9.1,9.4,t)-sm(9.9,10.3,t))
        no=noite*0; 
        for rA,rB,s,vv in((CE,NE,-1,vira_),(CD,ND,1,vd)):
            mt=M(540+s*(ab_+sep+vv*3),CY+flu-vv,s*(1.2*math.sin(t*1.3)+ab_*.05+vv*.35),br*(1+vv*.006)); Q.poe(rA,mt,30,.8)
            if neu>0: Q.poe(rB,mt,30,0,alfa=neu)
    # olhares, folhas do dia 31 e do dia 1
    for s,a,F_,xf in((-1,6.95,F31,158),(1,8.15,F1,846)):
        o=sm(a-.2,a+.15,t)*(1-sm(10.0,10.4,t))
        if o>0:
            for k in range(3): w=((t*1.6+k/3)%1); Q.poe(OLHAR,M(540+s*(330+60*w),CY-20-20*w,0 if s>0 else 180,.62),36,.3,alfa=o*math.sin(w*math.pi)*.95)
        if a-.18<=t<14.6+(s>0)*.1+.6: cola(F_,xf,1048,t,a+.25,-7*s*-1 if s<0 else -6,34,1.,14.6+(s>0)*.1)
        if t>=30.15: cola(F_,xf,1048,t,30.4+(s>0)*.35,7 if s<0 else -6,34)
    cola(S_DEUS,540,505,t,4.12,-2,44,fim=10.6); cola(MOEP,876,650,t,5.35,8,40,fim=10.7); cola(S_MOE,800,782,t,5.6,-3,52,fim=10.75)
    cola(S_VE,215,640,t,11.05,-7,46,fim=12.5); cola(S_NO,868,640,t,11.72,6,46,fim=12.6); cola(XIS,215,640,t,12.12,0,60,fim=12.5,alto=300); cola(XIS,868,640,t,12.3,0,60,fim=12.6,alto=300)
    cola(S_OV,540,505,t,13.1,2,44,fim=16.6); cola(S_IG,540,1115,t,15.95,-2,50,fim=17.2)
    cola(S_TR,540,505,t,17.5,-2,44,fim=21.6); cola(S_MES,540,1115,t,20.8,2,50,fim=22.2)
    for i,(r,x,y,g_) in enumerate(((TAM,120,560,-14),(FIG,960,590,12),(MEL,150,1080,6),(TAM,905,1070,20),(FIG,95,820,-8),(MEL,975,840,-6))): cola(r,x,y,t,23.35+i*.17,g_,42,1.15,fim=27.3+.05*i)
    cola(B1,200,690,t,24.72,-5,54,.95,27.4); cola(B2,872,700,t,25.05,5,54,.95,27.45); cola(S_DOC,540,505,t,24.1,-2,44,fim=27.5)
    cola(S_MN,540,505,t,28.34,-2,48,fim=31.9)
    for i,(r,x,y,g_) in enumerate(zip(PR,(190,880,215,860,170,890),(600,560,740,730,880,900),(-8,7,5,-6,-4,8))): cola(r,x,y-14*max(0,t-32.4-i*.05),t,31.95+i*.12,g_,50,.86)
    if t>30.2:
        for x,y,v_,f,c in CFT:
            yy_=y+(t-30.2)*v_*1.7
            if -40<yy_<1900: Q.poe(CORC[c],M(x+34*math.sin(t*3+f),yy_,t*160+f*60,1,max(.15,abs(math.cos(t*6+f)))),70,.35)
    # luz de mesa
    esc=1-.92*(sm(ESCURO[0],ESCURO[0]+.15,t0) if t0<28.3 else 0); g=G0_.copy(); 
    if noite>0: g*=1-.45*noite
    ab2=sm(29.1,29.7,t0)*(1-sm(32.4,33.4,t0)*.6)
    im=Q.fecha(cv2.warpAffine(g,np.float32([[1,0,18*math.sin(t0*.7)],[0,1,14*math.sin(t0*.5)]]),(270,480),borderMode=1),np.array((.92,.88,.82))*esc,np.array((.34,.35,.40))*esc*(1-.25*noite)+.004,1.0)
    if ab2>0:
        q=Q.T(M(540,CHAO-200),2)@np.array([0,0,1.]); yy_,xx_=YX_; gl=np.exp(-(((xx_*4-q[0])/330)**2+((yy_*4-q[1])/420)**2)); gl=cv2.resize((gl*ab2*70).astype(np.float32),(W,H))[...,None]; im=np.clip(im+gl*np.float32((1,.82,.42)),0,255).astype(np.uint8)
    return im
YX_=np.mgrid[0:480,0:270].astype(np.float32)
G0_=(1.08-.42*np.hypot((YX_[1]-110)/270,(YX_[0]-190)/480)).astype(np.float32)
folha_ch=Rec(np.concatenate([CHA.c[:,:int(1200*S)],CHB.c[:,:int(1200*S)]],1),np.minimum(CHA.a[:,:int(2400*S)],255)[:, :int(1200*S)*2]) if CHA.a.shape[1]>=int(1200*S)*2 else CHA
def pipo_h(t):   # bate na porta, espia, foge das etiquetas, prova um doce e atravessa a porta a meia-noite
    p=lambda a,h,d=.42:h*math.sin(min(1,max(0,(t-a)/d))*math.pi) if a<=t<a+d else 0
    x=tr(t,[(0,700.),(4.8,700.),(5.6,610.),(6.4,600.),(7.2,440.),(8.0,440.),(8.7,640.),(10.8,640.),(12.0,700.),(16.5,700.),(17.3,560.),(22.5,560.),(24.0,730.),(27.5,730.),(28.1,640.),(29.0,640.),(30.9,560.),(33.4,540.)]); y=CHAO+34-tr(t,[(0,0.),(29.8,0.),(30.9,30.),(33.4,62.)]); e=tr(t,[(0,1.),(30.0,1.),(33.4,.74)])
    an=5.0<t<5.6 or 6.5<t<7.2 or 8.<t<8.7 or 11<t<12 or 16.5<t<17.3 or 22.5<t<24 or 27.5<t<28.1 or t>29.8; g=(8*math.sin(t*11) if an else 2.4*math.sin(t*2.6)); y-=p(BATE,60)+p(3.28,34)+p(11.05,50)+p(11.72,40)+p(17.6,22,.25)+p(18.0,22,.25)+p(18.4,22,.25)+p(19.9,44)+p(24.8,54)+p(25.4,40)+p(28.32,60)+(8*abs(math.sin(t*11)) if an else 0); return x,y,g,e
