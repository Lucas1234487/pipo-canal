"""Cartão de capítulo com a marca Eco da Pipo, modular: cada capítulo é um dicionário (paleta, fundo, aro, título).
Usar: from marca_capitulo import Cartao; c = Cartao(dict(num='I', titulo='...', papel=, destaque=, tinta=, fundo='x.jpg', aro='meses'), 1920, 804, fonte=f)
Por quadro: img = c.quadro(t, dur)  -> RGB uint8. Aro novo: escreva uma função aro_x(d, c, r, cor, dest, u, t) e registre em AROS.
Encerramento: c.quadro(t, dur, palavras=[(segundo, 'Curta'), ...]). Marca lida de assets/marca (webm) e do PNG do estúdio."""
import math,os,subprocess
import numpy as np, cv2
from PIL import Image,ImageDraw
AQUI=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(AQUI))
WEBM=REPO+'/assets/marca/marca_animada_eco.webm'; ESTATICA=AQUI+'/marca_eco_estatica.png'
_ease=lambda x:(lambda v:v*v*(3-2*v))(max(0.,min(1.,x)))
_anim=None
def _quadros():
    global _anim
    if _anim is None:
        b=subprocess.run(['ffmpeg','-v','error','-c:v','libvpx-vp9','-i',WEBM,'-f','rawvideo','-pix_fmt','rgba','-'],capture_output=True).stdout
        _anim=np.frombuffer(b,np.uint8).reshape(-1,360,360,4)
    return _anim
def recolore(a,tinta,papel,dest):       # preto -> tinta, branco -> papel, amarelo -> destaque
    f=a[:,:,:3].astype(np.float32); l=(f.max(2)/255)[:,:,None]; am=np.clip((f[:,:,0]-f[:,:,2]-40)/90,0,1)[:,:,None]
    c=np.float32(tinta)*(1-l)+np.float32(papel)*l; c=c*(1-am)+(np.float32(tinta)*(1-l)+np.float32(dest)*l)*am
    return np.dstack([np.clip(c,0,255).astype(np.uint8),a[:,:,3]])
def _pt(c,r,g): g=math.radians(g-90); return (c+r*math.cos(g),c+r*math.sin(g))
def _mix(a,b,k): return tuple(int(x*(1-k)+y*k) for x,y in zip(a,b))
def aro_tracos(n,acesos,longo=26):      # n marcas, algumas acesas: 12 meses com 10, 60 minutos com 11, 30 dias sem 11
    def f(d,c,r,cor,dest,u,t):
        for k in range(n):
            if k/n>u: break
            a=k in acesos; g=360*k/n; d.line((_pt(c,r,g),_pt(c,r+(longo if a else longo*.45),g)),fill=(dest if a else cor)+(255 if a else 120,),width=7 if a else 4)
    return f
def aro_muro(d,c,r,cor,dest,u,t):       # tres fiadas de pedra
    for j in range(3):
        n=16; R=r+j*17
        for k in range(n):
            if (k+j*.5)/n>u: break
            g=360*(k+j*.5)/n; q=(k*7+j*5)%9==0; d.arc((c-R,c-R,c+R,c+R),g-90,g-90+360/n-3.2,fill=(dest if q else cor)+(235 if q else 150,),width=11)
def aro_sol(d,c,r,cor,dest,u,t):
    for k in range(48):
        if k/48>u: break
        g=360*k/48+t*1.5; L=(38,14,24,14)[k%4]; d.line((_pt(c,r,g),_pt(c,r+L,g)),fill=(dest if k%4==0 else cor)+(230 if k%4==0 else 130,),width=5 if k%4==0 else 3)
def aro_estrelas(d,c,r,cor,dest,u,t):
    for k in range(34):
        R=r+(k*37%50); g=(k*137.5)%360+t*3; q=k%7==0; d.arc((c-R,c-R,c+R,c+R),g,g+(12+k*13%34)*u,fill=(dest if q else cor)+(230 if q else 60+k*23%110,),width=4 if q else 3)
AROS=dict(meses=aro_tracos(12,set(range(2,12)),30),muro=aro_muro,sol=aro_sol,minutos=aro_tracos(60,set(range(11)),30),dias=aro_tracos(30,set(range(30))-set(range(2,13)),26),estrelas=aro_estrelas)
class Cartao:
    def __init__(s,cfg,W,H,fonte,lado=230):
        s.c=cfg; s.W,s.H,s.f,s.lado=W,H,fonte,lado; s.cy=int(H*.37)
        im=cv2.cvtColor(cv2.imread(cfg['fundo']),cv2.COLOR_BGR2GRAY); h,w=im.shape; k=max(W*1.12/w,H*1.12/h); im=cv2.resize(im,(int(w*k)+1,int(h*k)+1),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
        y0=int((im.shape[0]-H*1.12)*cfg.get('fy',.5)); im=im[y0:y0+int(H*1.12),:int(W*1.12)]
        x=im.astype(np.float32); x=(x-x.min())/(np.ptp(x)+1); x=x[:,:,None]; a=np.float32(cfg['tinta']); b=np.float32(cfg['papel'])*cfg.get('luz',.34)
        yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]].astype(np.float32); yy=yy/im.shape[0]-.46; xx=xx/im.shape[1]-.5
        r=np.sqrt((xx*1.7)**2+(yy*1.5)**2); m=np.clip(.22+r*1.35,0,1)*np.clip(1.5-r*1.1,.25,1); s.bg=np.clip(a+(b-a)*x*m[:,:,None],0,255).astype(np.uint8)
        cor=lambda q:recolore(q,cfg['tinta'],cfg['papel'],cfg['destaque'])
        s.an=[cv2.resize(cor(q),(lado,lado),interpolation=cv2.INTER_AREA) for q in _quadros()[:46]]
        e=np.array(Image.open(ESTATICA).convert('RGBA')); s.est=cv2.resize(cor(e),(lado,lado),interpolation=cv2.INTER_AREA); s.tx={}
    def _cola(s,f,q,x,y,al=1.):
        h,w=q.shape[:2]; r=f[y:y+h,x:x+w]; a=q[:,:,3:4].astype(np.float32)/255*al; r[:]=(r*(1-a)+q[:,:,:3]*a).astype(np.uint8)
    def _texto(s,t,sz,cor,it=False):
        if (t,sz) not in s.tx:
            f=s.f(sz,500,it); w=int(f.getlength(t))+40; im=Image.new('RGBA',(w,int(sz*1.5)),tuple(cor)+(0,)); ImageDraw.Draw(im).text((20,sz*1.05),t,font=f,fill=tuple(cor)+(255,),anchor='ls'); s.tx[t,sz]=np.array(im)
        return s.tx[t,sz]
    def quadro(s,t,dur,palavras=None):
        W,H,c=s.W,s.H,s.c; z=1.0+.05*t/dur; hh,ww=s.bg.shape[:2]; M=np.float32([[z,0,W/2-z*ww/2],[0,z,H/2-z*hh/2]])
        f=cv2.warpAffine(s.bg,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        R=int(s.lado*.66)*2; D=2*R+260; im=Image.new('RGBA',(D,D),tuple(c['papel'])+(0,)); AROS[c['aro']](ImageDraw.Draw(im),D/2,R,tuple(_mix(c['tinta'],c['papel'],.75)),tuple(c['destaque']),_ease((t-.15)/1.5)*1.001,t)
        q=cv2.resize(np.array(im),(D//2,D//2),interpolation=cv2.INTER_AREA); s._cola(f,q,(W-D//2)//2,s.cy-D//4,min(1,t/.3))
        x,y=(W-s.lado)//2,s.cy-s.lado//2; k=int((t-.15)*30)
        if 0<=k<46: s._cola(f,s.an[k],x,y,1-_ease((k-37)/8))
        if k>=37: s._cola(f,s.est,x,y,_ease((k-37)/7))
        if palavras is None:
            a=_ease((t-.45)/.7); n=s._texto(c['num'],50,c['destaque']); s._cola(f,n,(W-n.shape[1])//2,int(H*.625),a); n=s._texto(c['titulo'],92,c['papel']); s._cola(f,n,(W-n.shape[1])//2,int(H*.70),a)
        else:
            n=s._texto(c['titulo'],84,c['papel']); s._cola(f,n,(W-n.shape[1])//2,int(H*.635),_ease((t-.5)/.7)); P=[s._texto(p,54,c['destaque'],True) for _,p in palavras]; gap=70; tot=sum(p.shape[1] for p in P)+gap*(len(P)-1); X=(W-tot)//2
            for (ts,_),p in zip(palavras,P): s._cola(f,p,X,int(H*.80),_ease((t-ts)/.45)); X+=p.shape[1]+gap
        al=min(_ease(t/.35),_ease((dur-t)/.45)); return cv2.convertScaleAbs(f,alpha=al) if al<1 else f
