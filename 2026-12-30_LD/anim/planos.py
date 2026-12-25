# Planos novos do longo: Etiopia, Samoa e as tres datas. python3 anim/planos.py portao
import os,sys,json,math
import numpy as np, cv2
WD=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,WD)
import render as R
from PIL import Image,ImageDraw,ImageFilter,ImageFont
W,H=1920,1080; N='/tmp/ld30/novo'; ARC,OURO,COR=R.ARC,R.OURO,R.COR
PAPEL=(243,237,224); TINTA=(34,32,38); VERM=(190,44,36); VERDE=(12,128,58)
def abre(p,w=W,h=H,z=1.,fx=.5,fy=.5):
    im=Image.open(p).convert('RGB'); s=max(w/im.width,h/im.height)*z
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    if s>1.2: im=im.filter(ImageFilter.UnsharpMask(2.2,80,2))
    x=int((im.width-w)*fx); y=int((im.height-h)*fy); return np.asarray(im.crop((x,y,x+w,y+h))).copy()
def noite(a,g=1.,t=(.20,.33,.60)):
    l=cv2.cvtColor(a,cv2.COLOR_RGB2GRAY).astype(np.float32)/255; l=l**1.5*g
    c=a.astype(np.float32)/255*.10; return np.clip((l[...,None]*np.array(t,np.float32)+c*.6+np.array([.012,.02,.05],np.float32))*255,0,255).astype(np.uint8)
def poe(f,s,cx,cy,rot=0,esc=1.,sombra=(0,0),al=1.,borr=22,forca=.55):
    """cola um recorte RGBA (numpy) centrado em cx,cy, com sombra"""
    h,w=s.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),rot,esc); M[:,2]+=[cx-w/2,cy-h/2]
    pm=s.astype(np.float32); pm[...,:3]*=pm[...,3:]/255
    k=cv2.warpAffine(pm,M,(f.shape[1],f.shape[0]),flags=cv2.INTER_AREA if esc<.6 else cv2.INTER_LINEAR); a=k[...,3:]/255*al
    if sombra!=(0,0):
        q=cv2.resize(k[...,3],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); q=cv2.GaussianBlur(q,(0,0),borr/4)
        q=cv2.resize(q,(f.shape[1],f.shape[0])); q=cv2.warpAffine(q,np.float32([[1,0,sombra[0]],[0,1,sombra[1]]]),(f.shape[1],f.shape[0]))
        f=f*(1-q[...,None]/255*forca*al)
    return np.clip(f*(1-a)+k[...,:3]*al,0,255).astype(np.uint8)
_r=np.random.default_rng(3)
def papel(w,h,cor=PAPEL):
    g=cv2.GaussianBlur(_r.normal(0,1,(h,w)).astype(np.float32),(0,0),1.1)*7+cv2.resize(_r.normal(0,1,(h//40+2,w//40+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*1.6
    lz=np.linspace(1.03,.93,h)[:,None]*np.linspace(1.01,.97,w)[None]
    return Image.fromarray(np.clip((np.array(cor)[None,None]+g[...,None])*lz[...,None],0,255).astype(np.uint8)).convert('RGBA')
def txt(d,xy,t,f,c,a='mm'): d.text(xy,t,font=f,fill=tuple(c)+(255,),anchor=a)
def cabe(t,mx,w,l,s0):
    while ARC(s0,w,l).getlength(t)>mx: s0-=2
    return ARC(s0,w,l)
# ---- folha de calendario de parede
def folha(ano,mes,ini,dias,cor,marca=None,w=700,h=860):
    im=papel(w,h); d=ImageDraw.Draw(im); d.rectangle((0,0,w,150),fill=cor+(255,)); txt(d,(w/2,84),mes,cabe(mes,w-90,850,112,74),(250,246,236))
    txt(d,(w/2,290),ano,cabe(ano,w-60,900,118,270),TINTA)
    cw=(w-80)/7
    for k,s in enumerate('DSTQQSS'): txt(d,(40+cw*(k+.5),455),s,ARC(30,800,105),cor)
    d.line((40,482,w-40,482),fill=cor+(255,),width=3)
    for n in range(1,dias+1):
        k=ini+n-1; x,y=40+cw*(k%7+.5),522+(k//7)*62
        if n==marca: d.ellipse((x-29,y-29,x+29,y+29),fill=cor+(255,))
        txt(d,(x,y),str(n),ARC(36,700,100),(250,246,236) if n==marca else (VERM if k%7==0 else TINTA))
    return np.asarray(im)
def argola(f,cx,y,w):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for k in range(15):
        x=cx-w/2+34+k*(w-68)/14; d.ellipse((x-9,y+8,x+9,y+26),fill=(26,22,24,255)); d.rounded_rectangle((x-6,y-32,x+6,y+20),6,fill=(196,190,180,255)); d.line((x-2,y-28,x-2,y+14),fill=(255,252,244,255),width=3)
    return poe(f,np.asarray(im),W/2,H/2,sombra=(3,5),borr=8)
def curva(s,ang=62,lado=1):
    """folha solta: enrola de leve na diagonal, com luz"""
    h,w=s.shape[:2]; P=80; o=np.zeros((h+2*P,w+2*P,4),np.uint8); y,x=np.mgrid[0:h+2*P,0:w+2*P].astype(np.float32); u=(x-P)/w; v=(y-P)/h
    b=np.sin(np.clip(v,0,1)*math.pi); sx=u+lado*.045*np.sin(v*3.4+.3); sy=v+.05*np.sin(u*3.1+.4)*(v-.1)
    r=cv2.remap(s,sx*w,sy*h,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)).astype(np.float32)
    lz=1.02-.30*np.clip(np.sin(v*3.6+u*1.2-1.2),-.2,1); r[...,:3]=np.clip(r[...,:3]*lz[...,None],0,255); return r.astype(np.uint8)
def bandeira(n,w,h,fase=0.,amp=.03):
    a=cv2.resize(cv2.cvtColor(cv2.imread(f'{N}/src/Flag_of_{n}.png'),cv2.COLOR_BGR2RGB),(w,h),interpolation=cv2.INTER_AREA); a=np.dstack([a,np.full((h,w),255,np.uint8)])
    p=int(h*amp*2)+4; y,x=np.mgrid[0:h+2*p,0:w].astype(np.float32); u=x/w; fz=u*7.5-fase+(y/h)*.7
    dy=np.sin(fz)*h*amp*(.25+u); r=cv2.remap(a,x,y-p-dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)).astype(np.float32)
    r[...,:3]=np.clip(r[...,:3]*(.88+.20*np.cos(fz))[...,None],0,255); return r.astype(np.uint8)
def texto(f,itens,sombra=.8):
    def fn(d):
        for xy,t,ft,c,a in itens: d.text(xy,t,font=ft,fill=tuple(c)+(255,),anchor=a)
    R.cola(f,R.camada(fn,sombra=sombra),1.); return f
def fecha(f,t,fr=0): f=R.grao(f,fr).copy(); legenda(f,t); return f
def legenda(f,t):
    for a,b,x in R.LEG:
        if a<=t<b: R.cola(f,R.leg_im(x),1.); break
# ---- 1. abertura
def q_abertura():
    a=abre(N+'/f/2062954.jpg',z=1.25,fx=1.,fy=.86); f=R.trata(a,R.lut(.92),.95,R.mascara({}))
    f=(f*np.clip(1.0-.45*np.clip((R.xx-.48)/.3,0,1)-.35*np.clip((.36-R.yy)/.3,0,1),.35,1)[...,None]).astype(np.uint8)
    f=poe(f,bandeira('Ethiopia',400,200,1.2),290,158,sombra=(8,14)); f=texto(f,[((86,382),'ETIÓPIA',ARC(118,900,112),COR,'ls')])
    s=folha('2019','TAHSAS',4,30,VERDE,21); f=poe(f,s,1310,500,-1,1.0,sombra=(18,30),borr=40); f=argola(f,1310,82,700)
    v=curva(folha('2026','DEZEMBRO',2,31,(38,66,120),30)); return poe(f,v,1715,690,-15,.50,sombra=(22,38),borr=44)
# ---- 2. os meses
def folhinha(top,num,cor,w=164,h=214,tn=100):
    im=papel(w,h); d=ImageDraw.Draw(im); d.rectangle((0,0,w,46),fill=cor+(255,)); txt(d,(w/2,25),top,ARC(29,850,108),(250,246,236)); txt(d,(w/2,46+(h-46)/2),num,ARC(tn,900,100),TINTA if num!='28' else VERM); return np.asarray(im)
def q_meses():
    a=abre(N+'/f/4117569.jpg',z=2.4,fx=.62,fy=.02); a=cv2.GaussianBlur(a,(0,0),5); f=R.trata(a,R.lut(.68),.8,R.mascara({}))
    AZ=(38,66,120); M='JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ'.split(); D=[31,28,31,30,31,30,31,31,30,31,30,31]
    for k in range(12):
        x,y=158+k%4*186,310+k//4*238; h={28:166,30:194,31:214}[D[k]]
        f=poe(f,folhinha(M[k],str(D[k]),AZ,h=h),x,y-107+h/2,[-2,1.4,-1,2.2][(k*5)%4],sombra=(7,11),borr=14)
        f=poe(f,folhinha('MÊS %d'%(k+1),'30',VERDE,h=204),955+k%4*182,y-3,0,sombra=(7,11),borr=14)
    f=poe(f,folhinha('MÊS 13','5',(214,150,20),w=196,h=190,tn=128),1757,520,4,1.15,sombra=(10,16),borr=18)
    return texto(f,[((437,150),'NOSSO',ARC(84,900,114),COR,'ms'),((1228,150),'ETÍOPE',ARC(84,900,114),COR,'ms'),((1757,706),'às vezes, 6',ARC(46,850,106),OURO,'ms')])
# ---- 3. Samoa: mapa de verdade com lupa
G=json.load(open(N+'/ne_10m_admin_0_countries.geojson'))['features']
def aneis(q=None):
    for g in G:
        if q and g['properties']['ADMIN'] not in q: continue
        c=g['geometry']; 
        for pl in (c['coordinates'] if c['type']=='MultiPolygon' else [c['coordinates']]): yield g['properties']['ADMIN'],np.array(pl[0],np.float32)
# mesmo tracado dos outros mapas do longo; so o trecho junto de Samoa e Tokelau e detalhado, antes e depois de 2011
NORTE=[(180,20),(180,5),(-160,5),(-150,4),(-150,-11),(-156,-11)]; SUL=[(-172.5,-16.4),(-172.5,-45),(180,-51),(180,-60)]
ANTES=NORTE+[(-173.5,-9),(-173.5,-15.6)]+SUL; DEPOIS=NORTE+[(-171.1,-9),(-171.1,-15.6)]+SUL
def carta(lo,la,pg,w,h,lin,luz=1.):
    D=R.mem('dia',lambda:cv2.imread(R.B+'/tx/dia.jpg')[:,:,::-1].copy()); D3=R.mem('dia3',lambda:np.concatenate([D,D],1)); th,tw=D.shape[:2]
    P=lambda q:np.stack([w/2+((q[:,0]-lo+540)%360-180)*pg,h/2-(q[:,1]-la)*pg],1); cx=((lo+180)%360)/360*tw; cx+=tw if cx<tw*.3 else 0; sc=pg*360/tw
    f=cv2.warpAffine(D3,np.float32([[sc,0,w/2-cx*sc],[0,sc,h/2-(90-la)/180*th*sc]]),(w,h),flags=cv2.INTER_CUBIC)
    mar=np.full((h,w),255,np.uint8); cost=np.zeros((h,w),np.uint8)
    for _,p in aneis():
        x=((p[:,0]-lo+540)%360-180); 
        if x.max()-x.min()>180: continue
        q=P(p)
        if q[:,0].max()<0 or q[:,0].min()>w or q[:,1].max()<0 or q[:,1].min()>h: continue
        cv2.fillPoly(mar,[np.int32(q*8)],0,cv2.LINE_AA,3); cv2.polylines(cost,[np.int32(q*8)],True,255,2,cv2.LINE_AA,3)
    m=mar[...,None]/255.; g=f.astype(np.float32); agua=g*np.array([.35,.75,1.05])+np.array([10,30,62]); terra=np.clip(g*1.25+np.array([34,32,14]),0,255)
    f=agua*m+terra*(1-m); L=P(np.array(lin,np.float32)); pol=np.concatenate([L,[[w+9000,L[-1,1]],[w+9000,L[0,1]]]]); leste=np.zeros((h,w),np.uint8); cv2.fillPoly(leste,[np.int32(np.clip(pol,-9999,9999))],255,cv2.LINE_AA)
    e=leste[...,None]/255.; f=f*(1-e)*1.12+(f*np.array([.62,.50,.80])+np.array([14,0,26]))*e; f+=cost[...,None]*.35; return np.clip(f*luz,0,255).astype(np.uint8),P
def risca(f,p,cor=(255,214,92),esp=9,trac=False,halo=1.):
    m=np.zeros(f.shape[:2],np.uint8); p=np.clip(p,-9000,9000)
    if trac:
        for a,b in zip(p,p[1:]):
            n=max(1,int(np.hypot(*(b-a))/34))
            for k in range(n): u=a+(b-a)*k/n; v=a+(b-a)*(k+.55)/n; cv2.line(m,tuple(int(z) for z in u),tuple(int(z) for z in v),255,esp,cv2.LINE_AA)
    else: cv2.polylines(m,[np.int32(p)],False,255,esp,cv2.LINE_AA)
    g=cv2.GaussianBlur(cv2.resize(m,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),5); g=cv2.resize(g,(f.shape[1],f.shape[0]))[...,None]/255.
    a=m[...,None]/255.; return np.clip((f*(1-.5*g)+g*np.array(cor)*.9*halo)*(1-a)+np.array(cor)*a,0,255).astype(np.uint8)
def q_samoa():
    lo,la,pg=180,-27.5,21; f,P=carta(lo,la,pg,W,H,DEPOIS,.92); f=risca(f,P(np.array(DEPOIS,np.float32)),esp=8)
    r=335; c=(1555,455); z,Q=carta(-171.55,-13.95,142,2*r,2*r,DEPOIS); z=risca(z,Q(np.array(ANTES,np.float32)),(235,235,240),7,True,.0); z=risca(z,Q(np.array(DEPOIS,np.float32)),esp=13)
    im=Image.fromarray(z); d=ImageDraw.Draw(im); x0,x1=Q(np.array([(-173.5,-13.),(-171.1,-13.)],np.float32))[:,0]; y=112
    d.line((x0+16,y,x1-44,y),fill=(255,214,92),width=11); d.polygon([(x1-18,y),(x1-54,y-25),(x1-54,y+25)],fill=(255,214,92))
    z=np.asarray(im); lente=np.zeros((2*r,2*r),np.uint8); cv2.circle(lente,(r,r),r-4,255,-1,cv2.LINE_AA)
    alvo=P(np.array([(-171.75,-13.95)],np.float32))[0]; o=f.copy()
    for s in(-1,1):   # cone da lupa
        cv2.line(o,(int(alvo[0]),int(alvo[1]+s*16)),(int(c[0]-r*.42),int(c[1]+s*r*.90)),(250,240,215),3,cv2.LINE_AA)
    f=cv2.addWeighted(o,.8,f,.2,0); cv2.circle(f,(int(alvo[0]),int(alvo[1])),20,(250,240,215),4,cv2.LINE_AA)
    f=poe(f,np.dstack([z,lente]),*c,sombra=(12,18),borr=40); cv2.circle(f,c,r-3,(250,240,215),8,cv2.LINE_AA)
    f=poe(f,bandeira('Samoa',210,105,.8),c[0]-80,c[1]+180,sombra=(5,8),borr=12)
    pt=lambda lon,lat:tuple(P(np.array([(lon,lat)],np.float32))[0]); az=pt(146,-25); nz=pt(173.5,-37.6)
    return texto(f,[((az[0]+6,az[1]),'AUSTRÁLIA',ARC(50,850,108),COR,'mm'),((nz[0]-70,nz[1]-30),'NOVA ZELÂNDIA',ARC(50,850,108),COR,'mm'),
      ((c[0]-80,c[1]+92),'SAMOA',ARC(58,900,110),COR,'mm'),((c[0]+190,c[1]+72),'SAMOA',ARC(31,850,106),COR,'mm'),((c[0]+190,c[1]+106),'AMERICANA',ARC(31,850,106),COR,'mm'),
      ((690,190),'SÁBADO',ARC(104,900,114),(255,255,255),'ms'),((1590,925),'SEXTA',ARC(104,900,114),(214,190,255),'ms')])
# ---- 4. tres datas
def relogio(h,m,r=150):
    k=3; s=r*2*k; im=Image.new('RGBA',(s,s),(0,0,0,0)); d=ImageDraw.Draw(im); c=s/2; d.ellipse((2,2,s-2,s-2),fill=(30,28,32,255)); d.ellipse((15*k/1.5,)*2+(s-10*k,)*2,fill=PAPEL+(255,))
    for q in range(12): a=q*math.pi/6; e=(r-20)*k; i=(r-(44 if q%3==0 else 34))*k; d.line((c+math.sin(a)*i,c-math.cos(a)*i,c+math.sin(a)*e,c-math.cos(a)*e),fill=TINTA+(255,),width=(8 if q%3==0 else 4)*k)
    for a,l,w in(((h%12+m/60)*math.pi/6,.50,13),(m*math.pi/30,.74,8)): d.line((c-math.sin(a)*12*k,c+math.cos(a)*12*k,c+math.sin(a)*l*r*k,c-math.cos(a)*l*r*k),fill=TINTA+(255,),width=w*k)
    d.ellipse((c-11*k,c-11*k,c+11*k,c+11*k),fill=VERM+(255,)); return np.asarray(im.resize((2*r,2*r),Image.LANCZOS))
def estrelas(f,x0,x1,y1,n,seed):
    q=np.random.default_rng(seed)
    for _ in range(n): x,y,b=int(q.uniform(x0,x1)),int(y1*q.random()**1.3),q.random(); cv2.circle(f,(x,y),1 if b<.8 else 2,tuple(int(v*(.45+.5*b)) for v in(215,228,255)),-1,cv2.LINE_AA)
def q_datas():
    w=640; f=np.zeros((H,W,3),np.uint8)
    a=noite(abre(N+'/f/113759.jpg',w,H,1.0,.52,.5),1.15); b=R.trata(np.dstack([abre(N+'/f/5991196.jpg',W,H,1.0,.5,.5)]),R.lut(.98),.95,R.mascara({})); c=noite(abre(N+'/f/1663125.jpg',w,H,1.0,.68,.5),.95)
    b0=560; f[:,:w]=a; f[:,w:2*w]=np.clip(b[:,b0:b0+w]*np.array([1.10,1.0,.86]),0,255); f[:,2*w:]=c; estrelas(f,1280,1900,420,130,5)
    g=np.ones((H,1,1),np.float32); yv=np.arange(H)/H; g[:,0,0]=1-.42*np.clip((yv-.45)/.4,0,1)-.25*np.clip((.2-yv)/.2,0,1); f=(f*g).astype(np.uint8)
    for x in(w,2*w): f[:,x-3:x+3]=COR
    it=[]
    for k,(n,hh,t,dia,dt,lug,fl,cr) in enumerate([('ONTEM',23,'23h','TERÇA','29 dez','Samoa Americana','American_Samoa',(196,176,255)),('HOJE',7,'7h','QUARTA','30 dez','Brasília','Brazil',(255,255,255)),('AMANHÃ',0,'0h','QUINTA','31 dez','Kiritimati','Kiribati',OURO)]):
        x=k*w+w//2; f=poe(f,relogio(hh,0,138),x,322,sombra=(8,14),borr=26); it+=[((x,136),n,ARC(100,900,112),cr,'ms'),((x,655),t,ARC(200,900,108),COR,'ms'),((x,765),dia,ARC(96,900,112),cr,'ms')]
        ft=ARC(42,800,106); lw=ft.getlength(lug); fw=84; x0=x-(lw+fw+20)/2; f=poe(f,bandeira(fl,fw,59 if fl=='Brazil' else 42,.6,.02),x0+fw/2,848,sombra=(3,5),borr=8); it.append(((x0+fw+20,848),lug,ft,COR,'lm'))
    return texto(f,it)
if __name__=='__main__':
    Q=dict(a=(q_abertura,2.0),m=(q_meses,28.0),s=(q_samoa,303.0),d=(q_datas,378.0)); os.makedirs(N+'/q',exist_ok=True)
    for k in (sys.argv[2:] or list(Q)): fn,t=Q[k]; cv2.imwrite(f'{N}/q/{k}.png',fecha(fn(),t)[:,:,::-1])
    I=[cv2.resize(cv2.imread(f'{N}/q/{k}.png'),(960,540),interpolation=cv2.INTER_AREA) for k in Q]; cv2.imwrite('/tmp/ld30/portao.jpg',np.vstack([np.hstack(I[:2]),np.hstack(I[2:])]),[1,92])
