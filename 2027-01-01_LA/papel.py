# Motor de papel (shorts 2 e 3): recortes com altura propria, sombra de sol, paralaxe e luz de janela. Sem 3D pesado.
import os,cv2,numpy as np,io,math,subprocess
from numba import njit,prange
from PIL import Image,ImageDraw,ImageFont
W,H=(1920,1080) if os.environ.get('LONGO16') else (1080,1920); S=1.5
LIN=((np.arange(256)/255.)**2.2).astype(np.float32); rng=np.random.default_rng(5)
FRED='/home/claude/pipo-canal/kit/Fredoka-700.ttf'
def fonte(n,s): return ImageFont.truetype(n if n.startswith('/') else subprocess.run(['fc-match','-f','%{file}',n],capture_output=True,text=True).stdout,int(s))
def grao(a,f=.018,fib=1.):
    h,w=a.shape[:2]; n=cv2.resize(cv2.GaussianBlur(rng.normal(0,1,(h//2+1,w//2+1)).astype(np.float32),(0,0),1),(w,h)); fb=cv2.GaussianBlur((rng.random((h,w))>.9986).astype(np.float32),(0,0),sigmaX=5,sigmaY=.7)*fib
    return np.clip(a*(1+f*n[...,None])-fb[...,None]*130,0,255).astype(np.uint8)
class Rec:   # recorte: cor, transparencia, ancora no mundo (centro)
    def __init__(s,rgb,a,ax=None,ay=None,s_=S): s.c=np.ascontiguousarray(rgb).astype(np.uint8); s.a=np.ascontiguousarray(a).astype(np.uint8); h,w=s.a.shape; s.ax=w/2 if ax is None else ax*s_; s.ay=h/2 if ay is None else ay*s_; s.l=None; s.s=s_; s.w,s.h=w/s_,h/s_
def folha(w,h,cor,r=0,pinta=None,g=.018):
    im=Image.new('RGB',(int(w*S),int(h*S)),cor); d=ImageDraw.Draw(im)
    if pinta: pinta(im,d)
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),int(r*S),fill=255); a=np.array(m); a=np.pad(a[2:-2,2:-2],2); return Rec(grao(np.asarray(im).astype(np.float32),g),cv2.GaussianBlur(a,(0,0),.7))
def svg(w,h,s,g=.02):
    o=subprocess.run(['rsvg-convert'],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*S}" height="{h*S}" viewBox="0 0 {w} {h}">{s}</svg>'.encode(),capture_output=True).stdout; a=np.array(Image.open(io.BytesIO(o)).convert('RGBA')); c=a[...,:3].astype(np.float32); return Rec(grao(c,g,.5),a[...,3])
def relevo(m,cor,r=5,g=.02):   # recorte grosso: quina clara em cima, escura embaixo
    m=np.pad(m,int(r*S)+2); b=(m>127).astype(np.uint8); d=np.clip(cv2.distanceTransform(b,2,5)/(r*S),0,1); z=np.sqrt(np.clip(1-(1-d)**2,0,1)); z=cv2.GaussianBlur(z,(0,0),1.2); gx=cv2.Sobel(z,5,1,0,ksize=3); gy=cv2.Sobel(z,5,0,1,ksize=3); l=np.clip(1+(gx*.45+gy*.6)*.9,.55,1.35); c=np.broadcast_to(np.float32(cor),(*m.shape,3)); R=Rec(grao(c.copy(),g,.3),m); R.l=l.astype(np.float32); R.esc=tuple(int(v*.62) for v in cor); return R
def letra(t,h,cor,fn=FRED,w=None,r=5):
    f=fonte(fn,400); b=ImageDraw.Draw(Image.new('L',(9,9))).textbbox((0,0),t,font=f); l=Image.new('L',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(l).text((-b[0],-b[1]),t,font=f,fill=255); k=h*S/l.height; ww=l.width*k if w is None else min(l.width*k,w*S); return relevo(np.asarray(l.resize((int(ww),int(h*S)),3)),cor,r)
def M(x,y,g=0,e=1.,ey=None):
    a=math.radians(g); c,s=math.cos(a),math.sin(a); ey=e if ey is None else ey; return np.array([[c*e,-s*ey,x],[s*e,c*ey,y],[0,0,1.]])
class Mesa:
    def __init__(s,ang=(.79,.92)): s.CO=np.zeros((H,W,3),np.uint8); s.LM=np.ones((H,W),np.float32); s.ang=ang
    def abre(s,cx=540,cy=960,z=1.,g=0): a=math.radians(g); c,k=math.cos(a)*z,math.sin(a)*z; s.cam=np.array([[c,-k,W/2-c*cx+k*cy],[k,c,H/2-k*cx-c*cy],[0,0,1]]); s.cx,s.cy,s.z=cx,cy,z; s.LM[:]=1
    def T(s,m,z): p=1+z/2400.; return s.cam@np.array([[p,0,s.cx*(1-p)],[0,p,s.cy*(1-p)],[0,0,1]])@m
    def poe(s,r,m,z=0,sombra=.85,esp=0,luz=1.,alfa=1.,raio=None):
        if alfa<=.01: return
        base=np.array([[1/r.s,0,-r.ax/r.s],[0,1/r.s,-r.ay/r.s],[0,0,1]]); t=s.T(m,z)@base; h,w=r.a.shape; q=t@np.array([[0,w,0,w],[0,0,h,h],[1,1,1,1.]]); x0,x1,y0,y1=int(math.floor(q[0].min()))-1,int(q[0].max())+2,int(math.floor(q[1].min()))-1,int(q[1].max())+2
        zs=z*s.z; ox,oy=s.ang[0]*zs,s.ang[1]*zs; sg=max(1.2,(2+z*.055)*s.z if raio is None else raio)
        if sombra>0:   # sombra em 1/4 do tamanho
            pd=int(3*sg)+4; a0,a1,b0,b1=max(0,int(x0+ox)-pd),min(W,int(x1+ox)+pd),max(0,int(y0+oy)-pd),min(H,int(y1+oy)+pd)
            if a1-a0>8 and b1-b0>8:
                k=4 if sg>3 else 2; t2=t.copy(); t2[0,2]+=ox-a0; t2[1,2]+=oy-b0; t2=np.diag([1/k,1/k,1.])@t2; sm=cv2.GaussianBlur(cv2.warpAffine(r.mini(),(t2@np.diag([4,4,1.]))[:2],((a1-a0)//k+1,(b1-b0)//k+1),flags=1),(0,0),sg/k); sm=cv2.resize(sm,((sm.shape[1])*k,(sm.shape[0])*k),interpolation=1)[:b1-b0,:a1-a0]; _somb(s.LM[b0:b1,a0:a1],sm,np.float32(sombra*alfa))
        X0,X1,Y0,Y1=max(0,x0-2),min(W,x1+2),max(0,y0-2),min(H,y1+2)
        if X1<=X0 or Y1<=Y0: return
        t=t.copy(); t[0,2]-=X0; t[1,2]-=Y0; sz=(X1-X0,Y1-Y0); f=lambda v,tt=t:cv2.warpAffine(v,tt[:2],sz,flags=1)
        a=f(r.a)
        if esp:
            n=max(1,int(esp*s.z)); ex=(-(s.cx-540)*.0+.35,.55)
            for i in range(n,0,-1):
                tt=t.copy(); tt[0,2]+=ex[0]*i; tt[1,2]+=ex[1]*i; aa=f(r.a,tt); _cola(s.CO[Y0:Y1,X0:X1],s.LM[Y0:Y1,X0:X1],np.zeros((1,1,3),np.uint8),aa,np.zeros((1,1),np.float32),np.float32(getattr(r,'esc',(120,110,100))),np.float32(.55),np.float32(alfa),True)
        L=f(r.l) if r.l is not None else np.ones((1,1),np.float32)
        _cola(s.CO[Y0:Y1,X0:X1],s.LM[Y0:Y1,X0:X1],f(r.c),a,L,np.zeros(3,np.float32),np.float32(luz),np.float32(alfa),False)
    def fecha(s,gobo,sol,amb,exp=1.): out=np.empty((H,W,3),np.uint8); _luz(s.CO,s.LM,cv2.resize(gobo,(W,H),interpolation=1),np.float32(sol),np.float32(amb),np.float32(exp),LIN,out); return out
def _mini(r):
    if not hasattr(r,'_m'): r._m=cv2.resize(r.a,(max(1,r.a.shape[1]//4),max(1,r.a.shape[0]//4)),interpolation=cv2.INTER_AREA)
    return r._m
Rec.mini=_mini
@njit(fastmath=True,parallel=True,cache=True)
def _somb(L,m,o):
    for y in prange(L.shape[0]):
        for x in range(L.shape[1]): L[y,x]*=1-o*m[y,x]/255.
@njit(fastmath=True,parallel=True,cache=True)
def _cola(CO,LM,c,a,l,cor,luz,alfa,liso):
    lm=l.shape[0]>1
    for y in prange(a.shape[0]):
        for x in range(a.shape[1]):
            if a[y,x]<2: continue
            f=a[y,x]/255.*alfa; v=luz*(l[y,x]/max(f/alfa,.4) if lm else 1.); LM[y,x]=LM[y,x]*(1-f)+v*f
            for k in range(3): q=cor[k] if liso else min(255.,c[y,x,k]/max(a[y,x]/255.,.35)) if a[y,x]<250 else c[y,x,k]; CO[y,x,k]=int(CO[y,x,k]*(1-f)+q*f)
@njit(fastmath=True,parallel=True,cache=True)
def _luz(CO,LM,G,sol,amb,e,LIN,out):
    h,w=LM.shape
    for y in prange(h):
        for x in range(w):
            u=x/w-.5; v=y/h-.5; vg=1-.42*(u*u*1.1+v*v*.8); g=G[y,x]*LM[y,x]
            for k in range(3): q=LIN[CO[y,x,k]]*(amb[k]*(.55+.45*min(1.,LM[y,x]))+sol[k]*g)*e*vg; q=q if q<.72 else .72+.28*(1-math.exp(-(q-.72)/.28)); out[y,x,k]=int(255*min(1.,q)**(1/2.2)+.5)
def dobra(r,th):   # curva a folha no eixo horizontal: th(v) = angulo (rad) ao longo da altura; devolve recorte novo preso no topo
    h,w=r.a.shape; v=np.arange(h)/h; t=th(v); y=np.cumsum(np.cos(t)); z=np.cumsum(np.sin(t)); p=1+z/(2400*r.s)*1.6; yy=y*p; H2=int(max(8,yy.max()+4)); fr=np.gradient(yy)>0.02; out=np.zeros((H2,w,3),np.uint8); al=np.zeros((H2,w),np.uint8); L=np.ones((H2,w),np.float32); Y=np.arange(H2)
    xx=np.arange(w)[None]
    for frente in(1,0):
        i=np.where(fr if frente else ~fr)[0]
        if len(i)<6: continue
        o=np.argsort(yy[i]); ys=yy[i][o]; vi=np.interp(Y,ys,i[o],left=-9,right=-9); pp=np.interp(Y,ys,p[i][o]); lt=np.interp(Y,ys,(np.cos(t)*.75+.25-np.sin(t)*.35)[i][o] if frente else np.full(len(i),.62)); mx=((xx-w/2)/pp[:,None]+w/2).astype(np.float32); my=np.repeat(vi[:,None],w,1).astype(np.float32); a=cv2.remap(r.a,mx,my,1,borderMode=0); c=cv2.remap(r.c,mx,my,1,borderMode=1) if frente else np.broadcast_to(np.uint8((244,238,224)),(H2,w,3)); k=a>100; out[k]=c[k]; al=np.maximum(al,a); L=np.where(k,lt[:,None],L).astype(np.float32)
    q=Rec(out,al,s_=r.s); q.ax=w/2; q.ay=0; q.l=L; return q
def bz(u): return u*u*(3-2*u)
def sm(a,b,t): return bz(min(1.,max(0.,(t-a)/(b-a))))
def sai(a,b,t): u=min(1.,max(0.,(t-a)/(b-a))); return 1-(1-u)**3
def mola(t,a,d=.45,o=1.7): u=min(1.,max(0.,(t-a)/d)); return 0. if u<=0 else 1+(o+1)*(u-1)**3+o*(u-1)**2
def tr(t,K):
    for (a,va),(b,vb) in zip(K,K[1:]):
        if t<b: u=sm(a,b,t); return tuple(x+(y-x)*u for x,y in zip(va,vb)) if isinstance(va,tuple) else va+(vb-va)*u
    return K[-1][1]
