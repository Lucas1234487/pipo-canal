# Motor do estilo muralha: relevo de tijolo esmaltado reiluminado quadro a quadro (altura + cor + brilho), sem 3D pesado.
# Cada peca (cabeca, coroa, braco, leao) e um mapa de altura que se move por baixo da malha de tijolos fixa.
import os,cv2,numpy as np,io,math,subprocess,os
from numba import njit,prange
from PIL import Image,ImageDraw,ImageFont
W,H=(1920,1080) if os.environ.get('LONGO16') else (1080,1920); S=2
hx=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)
LIN=((np.arange(256)/255.)**2.2).astype(np.float32)
_r=np.random.default_rng(3)
def _ruido(n,ks):
    z=np.zeros((n,n),np.float32)
    for k,w in ks:
        m=n//k; a=_r.normal(0,1,(m,m)).astype(np.float32); a=cv2.GaussianBlur(np.tile(a,(3,3)),(0,0),1.5)[m:2*m,m:2*m]; b=cv2.resize(np.tile(a,(3,3)),(3*n,3*n),interpolation=cv2.INTER_CUBIC)[n:2*n,n:2*n]; z+=b/b.std()*w
    return z/z.std()
NZ=_ruido(1024,((2,1),(8,1.2),(16,1))); WR=_ruido(1024,((16,1),(32,1))); BV=_r.normal(0,1,(128,128)).astype(np.float32); BU=_r.random((128,128)).astype(np.float32)
class Peca:
    """camadas svg (cor,altura,raio,svg) -> altura, cor e recorte; x0,y0 = origem no mundo"""
    def __init__(s,L,box,extra=None):
        x0,y0,x1,y1=box; s.x0,s.y0=x0,y0; w,h=int((x1-x0)*S),int((y1-y0)*S); s.h=np.zeros((h,w),np.float32); s.c=np.zeros((h,w,3),np.uint8); s.a=np.zeros((h,w),np.uint8); s.box=box
        # junta camadas seguidas iguais
        J=[]
        for l in L:
            if J and J[-1][:3]==l[:3]: J[-1]=(*l[:3],J[-1][3]+l[3])
            else: J.append(l)
        for cor,al,r,svg in J: s.poe(rast(svg,box),hx(cor),al,r)
        if extra: extra(s)
        s.fecha()
    def poe(s,m,c,al,r):
        ys=np.where(m.max(1)>127)[0]; xs=np.where(m.max(0)>127)[0]
        if not len(ys): return
        q=np.s_[max(ys[0]-6,0):ys[-1]+7,max(xs[0]-6,0):xs[-1]+7]; m=m[q]; b=(m>127)
        d=cv2.distanceTransform(np.pad(b.astype(np.uint8),1),2,5)[1:-1,1:-1]/S; t=np.clip(d/r,0,1); z=al*.55+al*.45*np.sqrt(np.clip(1-(1-t)**2,0,1))
        e=np.clip(1-d/3.2,0,1)[...,None]*.38; cc=(c[q] if getattr(c,'ndim',1)==3 else c)*(1-e)
        s.h[q]=np.where(b,z,s.h[q]); f=(m/255.)[...,None]*(s.a[q][...,None]>0)+(s.a[q][...,None]==0); s.c[q]=np.where((m>8)[...,None],s.c[q]*(1-f)+np.broadcast_to(cc,(*m.shape,3))*f,s.c[q]).astype(np.uint8); s.a[q]=np.maximum(s.a[q],m)
    def fecha(s):
        ys=np.where(s.a.max(1)>0)[0]; xs=np.where(s.a.max(0)>0)[0]; a,b,c,d=max(ys[0]-3,0),ys[-1]+4,max(xs[0]-3,0),xs[-1]+4
        s.h=s.h[a:b,c:d].copy(); s.c=s.c[a:b,c:d].copy(); s.a=s.a[a:b,c:d].copy(); s.x0+=c/S; s.y0+=a/S; s.d=max(1,s.h.max())
        s.c=np.where((s.a==0)[...,None],cv2.dilate(s.c,np.ones((5,5),np.uint8)),s.c)
        s.mini={}
    def nivel(s,esc):   # reducao previa para nao serrilhar
        k=1
        while esc*k<.55 and k<8: k*=2
        if k not in s.mini: s.mini[k]=(s.h,s.c,s.a) if k==1 else tuple(cv2.resize(x,(max(1,x.shape[1]//k),max(1,x.shape[0]//k)),interpolation=cv2.INTER_AREA) for x in(s.h,s.c,s.a))
        return k,s.mini[k]
def rast(svg,box):
    x0,y0,x1,y1=box
    o=subprocess.run(['rsvg-convert'],input=f'<svg xmlns="http://www.w3.org/2000/svg" width="{(x1-x0)*S}" height="{(y1-y0)*S}" viewBox="{x0} {y0} {x1-x0} {y1-y0}" fill="#fff">{svg}</svg>'.encode(),capture_output=True).stdout
    return np.array(Image.open(io.BytesIO(o)).convert('RGBA'))[...,3]
P=lambda d:f'<path d="{d}"/>'
SW=lambda d,w:f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
C=lambda x,y,r:f'<circle cx="{x}" cy="{y}" r="{r}"/>'
def fonte(n,s): return ImageFont.truetype(subprocess.run(['fc-match','-f','%{file}',n],capture_output=True,text=True).stdout,s)
def letras(t,cx,y,w,h,cor,al=20,r=9,fn='Archivo Black'):
    f=fonte(fn,400); b=ImageDraw.Draw(Image.new('L',(9,9))).textbbox((0,0),t,font=f); l=Image.new('L',(b[2]-b[0],b[3]-b[1])); ImageDraw.Draw(l).text((-b[0],-b[1]),t,font=f,fill=255); w=w or h*l.width/l.height
    m=np.zeros((int(h*S)+24,int(w*S)+24),np.uint8); m[12:12+int(h*S),12:12+int(w*S)]=np.asarray(l.resize((int(w*S),int(h*S)),3)); p=Peca.__new__(Peca); p.x0,p.y0=cx-w/2-6,y-6; p.h=np.zeros(m.shape,np.float32); p.c=np.zeros((*m.shape,3),np.uint8); p.a=np.zeros(m.shape,np.uint8); p.poe(m,hx(cor),al,r); p.fecha(); return p
I3=np.array([[1,0,0],[0,1,0],[0,0,1]],np.float64)
def gira(cx,cy,g=0,e=1.,dx=0,dy=0,ex=None):
    a=math.radians(g); c,s=math.cos(a),math.sin(a); ex=e if ex is None else ex; M=np.array([[c*ex,-s*e,0],[s*ex,c*e,0],[0,0,1]]); M[0,2]=cx+dx-(M[0,0]*cx+M[0,1]*cy); M[1,2]=cy+dy-(M[1,0]*cx+M[1,1]*cy); return M
class Quadro:
    def __init__(s): s.HT=np.zeros((H,W),np.float32); s.CO=np.zeros((H,W,3),np.uint8); s.FG=np.zeros((H,W),np.uint8); s.GL=np.zeros((H,W,3),np.float32); s.op=1
    def abre(s,cx,cy,z,g=0):   # camera: centro no mundo, zoom, giro
        s.HT[:]=0; s.FG[:]=0; s.GL[:]=0; a=math.radians(g); c,k=math.cos(a)*z,math.sin(a)*z; s.cam=np.array([[c,-k,W/2-c*cx+k*cy],[k,c,H/2-k*cx-c*cy],[0,0,1]]); s.z=z; s.inv=np.linalg.inv(s.cam)
    def poe(s,p,M=I3,sobe=1.,mais=0.,clip=None,tinge=None,alfa=1.):
        """sobe multiplica a altura (0 = afundado na parede); clip = (x0,y0,x1,y1) do mundo; tinge = (cor, 0..1)"""
        if alfa<=.01: return
        T=s.cam@M; e=math.sqrt(abs(T[0,0]*T[1,1]-T[0,1]*T[1,0]))/S; k,(h,c,a)=p.nivel(e); E=np.array([[k/S,0,p.x0+(k-1)/2/S],[0,k/S,p.y0+(k-1)/2/S],[0,0,1]]); T=T@E
        q=T@np.array([[0,h.shape[1],0,h.shape[1]],[0,0,h.shape[0],h.shape[0]],[1,1,1,1.]]); x0,x1=int(max(0,q[0].min()-1)),int(min(W,q[0].max()+2)); y0,y1=int(max(0,q[1].min()-1)),int(min(H,q[1].max()+2))
        if clip:
            v=s.cam@np.array([[clip[0],clip[2]],[clip[1],clip[3]],[1,1]]); x0,x1=max(x0,int(v[0,0])),min(x1,int(v[0,1])); y0,y1=max(y0,int(v[1,0])),min(y1,int(v[1,1]))
        if x1<=x0 or y1<=y0: return
        T=T.copy(); T[0,2]-=x0; T[1,2]-=y0; f=lambda m,i:cv2.warpAffine(m,T[:2],(x1-x0,y1-y0),flags=i,borderMode=cv2.BORDER_CONSTANT)
        hh,cc,aa=f(h,1),f(c,1),f(a,1); t=np.zeros(3,np.float32) if tinge is None else tinge[0]; _mistura(s.HT[y0:y1,x0:x1],s.CO[y0:y1,x0:x1],s.FG[y0:y1,x0:x1],hh,cc,aa,np.float32(sobe),np.float32(mais),np.asarray(t,np.float32),np.float32(0 if tinge is None else tinge[1]),np.float32(alfa))
    def brilho(s,x,y,r,cor,f):   # luz solta (lagrima, olho aceso), em coordenadas do mundo
        q=s.cam@np.array([x,y,1]); r=r*s.z; x0,x1=int(max(0,q[0]-3*r)),int(min(W,q[0]+3*r)); y0,y1=int(max(0,q[1]-3*r)),int(min(H,q[1]+3*r))
        if x1<=x0 or y1<=y0: return
        yy,xx=np.mgrid[y0:y1,x0:x1]; g=np.exp(-((xx-q[0])**2+(yy-q[1])**2)/(2*r*r)).astype(np.float32); s.GL[y0:y1,x0:x1]+=g[...,None]*np.float32(cor)*f
    def luz(s,key,cor,amb,exp=1.,onda=None,racha=None,rasante=1.,fill=1.,par=(0.,0.)):
        on=np.float32(onda if onda else (0,0,0,0)); iv=s.inv[:2].astype(np.float32); G=np.empty((H,W),np.float32); R=np.empty((H,W),np.float32); rc=racha if racha is not None else np.zeros((1,1),np.uint8)
        _parede(s.HT,s.CO,s.FG,iv,np.float32(s.z),NZ,WR,BV,BU,on,G,R)
        if racha is not None:
            m=cv2.warpAffine(racha[0],(s.cam@np.array([[2.,0,racha[1]],[0,2.,racha[2]],[0,0,1]]))[:2],(W,H),flags=cv2.INTER_LINEAR); _racha(s.HT,s.CO,s.FG,R,m,np.float32(s.z))
        ao=cv2.resize(cv2.GaussianBlur(cv2.resize(s.HT,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),5*max(.6,s.z)),(W,H)); k=s.cam@np.array([key[0],key[1],1]); out=np.empty((H,W,3),np.float32)
        _sombreia(s.HT,s.CO,R,ao,np.float32([k[0],k[1],key[2]*s.z]),np.float32(cor),np.float32(amb),np.float32(s.z),np.float32(rasante),np.float32(fill),np.float32(key[3]*s.z),LIN,out)
        out+=s.GL; b=cv2.GaussianBlur(cv2.resize(np.maximum(out-1.0,0),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9); out+=cv2.resize(b,(W,H))*.32; return _tom(out,np.float32(exp),s.op)
@njit(fastmath=True,parallel=True,cache=True)
def _mistura(HT,CO,FG,h,c,a,sobe,mais,t,tk,alfa):
    for y in prange(a.shape[0]):
        for x in range(a.shape[1]):
            if a[y,x]<6: continue
            f=a[y,x]/255.*alfa; z=h[y,x]/max(a[y,x]/255.,.3)*sobe+mais; HT[y,x]=HT[y,x]*(1-f)+z*f; FG[y,x]=max(FG[y,x],int(a[y,x]*alfa*min(1.,.2+sobe)))
            for k in range(3): CO[y,x,k]=int((CO[y,x,k]*(1-f)+(c[y,x,k]*(1-tk)+t[k]*tk)*f) if FG[y,x]>0 and f<.999 and HT[y,x]>0 else c[y,x,k]*(1-tk)+t[k]*tk)
@njit(fastmath=True,parallel=True,cache=True)
def _parede(HT,CO,FG,iv,z,NZ,WR,BV,BU,on,G,R):
    bw,bh=108.,48.
    for y in prange(HT.shape[0]):
        for x in range(HT.shape[1]):
            X=iv[0,0]*x+iv[0,1]*y+iv[0,2]; Y=iv[1,0]*x+iv[1,1]*y+iv[1,2]; r=math.floor(Y/bh); xs=X+(r%2)*bw/2; c=math.floor(xs/bw); fx=xs-c*bw; fy=Y-r*bh; i=int(X*2)&1023; j=int(Y*2)&1023
            ed=min(min(fx,bw-fx),min(fy,bh-fy))+WR[j,i]*1.1; g=1/(1+math.exp((ed-2.3)*2.2)); bv=BV[int(r)&127,int(c)&127]; u=BU[int(r)&127,int(c)&127]; nz=NZ[j,i]; f=FG[y,x]/255.
            # onda do golpe: cada tijolo salta inteiro
            sal=0.
            if on[3]>0:
                bx=(c+.5)*bw-(r%2)*bw/2-on[0]; by=(r+.5)*bh-on[1]; d=math.sqrt(bx*bx+by*by); q=(d-on[2])/90.; sal=on[3]*math.exp(-q*q)*(1.+.5*bv)*(1-.45*f)
            w=min(1.,max(0.,(nz-2.15+g*.9)*3))*.85
            if f<.996:
                if u>.82: cr,cg,cb=36.,89.,180.
                elif u<.1: cr,cg,cb=20.,44.,120.
                else: cr,cg,cb=27.,63.,158.
                m=1+.17*bv; cr*=m; cg*=m; cb*=m; cr=cr*(1-f)+CO[y,x,0]*f; cg=cg*(1-f)+CO[y,x,1]*f; cb=cb*(1-f)+CO[y,x,2]*f; hb=bv*1.3+min(ed,8.)*.25
            else:
                m=1+.05*bv; cr=CO[y,x,0]*m; cg=CO[y,x,1]*m; cb=CO[y,x,2]*m; hb=0.
            k=.62*g; cr=cr*(1-k)+74*k; cg=cg*(1-k)+52*k; cb=cb*(1-k)+35*k; cr=cr*(1-w)+185*w; cg=cg*(1-w)+141*w; cb=cb*(1-w)+94*w; m=1+.045*nz
            CO[y,x,0]=int(min(255.,max(0.,cr*m))); CO[y,x,1]=int(min(255.,max(0.,cg*m))); CO[y,x,2]=int(min(255.,max(0.,cb*m)))
            HT[y,x]=(HT[y,x]*(1. if f>.9 else 1.)+hb*(1-f)+bv*.7*f-g*3.4-w*1.2+nz*.18+sal)*z; R[y,x]=min(.95,max(.08,.16+.05*nz+g*.5+w*.5))
@njit(fastmath=True,parallel=True,cache=True)
def _racha(HT,CO,FG,R,m,z):
    for y in prange(m.shape[0]):
        for x in range(m.shape[1]):
            if m[y,x]>3:
                k=m[y,x]/255.*(1-.85*FG[y,x]/255.); HT[y,x]-=9*k*z; R[y,x]=min(.95,R[y,x]+.4*k)
                CO[y,x,0]=int(CO[y,x,0]*(1-k)+10*k); CO[y,x,1]=int(CO[y,x,1]*(1-k)+10*k); CO[y,x,2]=int(CO[y,x,2]*(1-k)+20*k)
@njit(fastmath=True,parallel=True,cache=True)
def _sombreia(HT,CO,R,AO,K,cor,amb,z,ras,fill,alc,LIN,out):
    h,w=HT.shape
    for y in prange(h):
        ya=max(0,y-1); yb=min(h-1,y+1)
        for x in range(w):
            xa=max(0,x-1); xb=min(w-1,x+1); z0=HT[y,x]
            gx=((HT[ya,xb]-HT[ya,xa])*.25+(HT[y,xb]-HT[y,xa])*.5+(HT[yb,xb]-HT[yb,xa])*.25)*.62; gy=((HT[yb,xa]-HT[ya,xa])*.25+(HT[yb,x]-HT[ya,x])*.5+(HT[yb,xb]-HT[ya,xb])*.25)*.62
            il=1/math.sqrt(gx*gx+gy*gy+1); nx=-gx*il; ny=-gy*il; nz=il
            lx=K[0]-x; ly=K[1]-y; lz=K[2]-z0; d2=lx*lx+ly*ly+lz*lz; d=math.sqrt(d2); lx/=d; ly/=d; lz/=d; at=1/(1+d2/(alc*alc))
            # sombra: caminha pelo relevo na direcao da luz
            hv=math.sqrt(lx*lx+ly*ly)+1e-6; ux=lx/hv; uy=ly/hv; tg=lz/hv; so=1.; p=1.6*z
            for i in range(13):
                px=int(x+ux*p); py=int(y+uy*p)
                if px<0 or py<0 or px>=w or py>=h: break
                q=(HT[py,px]-z0-p*tg)/(p*.10+1.2)
                if q>0: so=min(so,1-min(1.,q))
                if so<=0: break
                p=p*1.32+.8*z
            nl=max(0.,nx*lx+ny*ly+nz*lz); r=R[y,x]; a=max(.03,r*r); vx=(w*.5-x)/3200.; vy=(h*.5-y)/3200.; hx=lx+vx; hy=ly+vy; hz=lz+1; n=1/math.sqrt(hx*hx+hy*hy+hz*hz); hx*=n; hy*=n; hz*=n
            nh=max(0.,nx*hx+ny*hy+nz*hz); dd=nh*nh*(a*a-1)+1; D=a*a/(3.1416*dd*dd); vh=max(0.,hz); F=.045+.955*(1-vh)**5; sp=min(6.,D*F*.25/max(.12,nz*.6+.1))
            oc=min(1.,max(.25,1-(AO[y,x]-z0)/(26*z)*.75)); oc=min(oc,1.)
            # reflexo do ambiente no esmalte: janela fria a direita e brasa embaixo
            rx=2*nz*nx-vx; ry=2*nz*ny-vy; e1=min(1.,max(0.,(rx-.32)*5))*min(1.,max(0.,(.85-rx)*5))*(1-r)**2; e2=min(1.,max(0.,(ry-.30)*4))*min(1.,max(0.,(.9-ry)*4))*(1-r)**2; f2=.05+.5*(1-nz)**2
            fl=max(0.,nx*.62-ny*.05+nz*.42)*fill; fb=max(0.,ny*.7+nz*.25)*fill
            for k in range(3):
                al=LIN[CO[y,x,k]]; ki=cor[k]*at*so; ce=(.62,.78,1.)[k]; cq=(1.,.6,.3)[k]
                out[y,x,k]=al*(ki*nl*ras+oc*(amb[k]+fl*.20*ce+fb*.16*cq))+ki*nl*sp*.9+oc*(e1*f2*ce*1.5+e2*f2*cq*1.1)*fill
@njit(fastmath=True,parallel=True,cache=True)
def _tom(o,e,op):
    h,w=o.shape[:2]; r=np.empty((h,w,3),np.uint8)
    for y in prange(h):
        for x in range(w):
            u=(x/w-.5); v=(y/h-.5); vg=1-.55*(u*u*1.2+v*v*.9)
            for k in range(3):
                q=o[y,x,k]*e*vg; q=(q*(2.51*q+.03))/(q*(2.43*q+.59)+.14); r[y,x,k]=int(255*min(1.,max(0.,q))**(1/2.2))
    return r
