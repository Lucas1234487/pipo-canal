# o que todo short da casa usa: tremor, Pipo, legendas, faixa branca e linha de comando
import os,sys; _P=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[_P,os.path.dirname(_P)+'/2027-01-06_SA']
from casa import *
import json,subprocess
def tremor(t,L): return tuple(sum(a*math.exp(-(t-g)*11)*math.sin((t-g)*w+f) for g,a in L if t>=g) for w,f in((63,1.),(55,0.)))
def com_pipo(im,**k):
    p=im[...,::-1].copy()
    try: pipo(p,**k)
    except Exception: k.update(boca='reta',olhar='camera'); pipo(p,**k)
    return p[...,::-1].copy()
def lado(tx,q,z=62,qt=(255,255,255)): l=letra(tx,mont(900,z),qt); h,w=l.shape[:2]; s,c=S(w+70,h+34); ret(c,10,8,w+50,h+18,14,q,9); a=A(s); a[17:17+h,35:35+w]=poe_l(a[17:17+h,35:35+w],l); return a
def clarao(im,t,t0,d=.12,f=.8): k=f*max(0,1-(t-t0)/d); return cv2.addWeighted(im,1-k,np.full_like(im,255),k,0) if 0<=t-t0<d else im
def move(im,sh=(0,0),z=1.,cx=540,cy=960): return cv2.warpAffine(im,cam(cx,cy,z,0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
def zero(): return np.zeros((H,W,3),np.uint8)
def legendas(TM):
    G=[]
    for k,v in TM.items():
        g=[]
        for w in v['palavras']:
            if g and (len(' '.join(x[0] for x in g))+len(w[0])+1>19 or len(g)>=4): G.append(g); g=[]
            g.append(w)
            if w[0][-1] in '.,:?!': G.append(g); g=[]
        if g: G.append(g)
    L=[[g[0][1]-.04,g[-1][1]+g[-1][2]+.16,' '.join(x[0] for x in g).rstrip('.,:')] for g in G]
    for x,y in zip(L,L[1:]): x[1]=min(x[1],y[0])
    return L
_pl={}
def placa_leg(s,CH):
    if s not in _pl:
        f=mont(900,78); D=[letra(p,f,(255,206,66) if p.strip('.,:?!').lower() in CH else (255,255,255),9) for p in s.split()]; e=-14; w=sum(d.shape[1] for d in D)+e*(len(D)-1); a=np.zeros((D[0].shape[0],w,4),np.uint8); x=0
        for d in D: a[:,x:x+d.shape[1]]=poe_l(a[:,x:x+d.shape[1]],d); x+=d.shape[1]+e
        _pl[s]=a
    return _pl[s]
def faixa(L,z,h=424):
    f=mont(800,z); s,c=S(1080,h+8); cor(c,INK); c.rectangle(0,0,1080,h+8); c.fill(); cor(c,(255,255,255)); c.rectangle(0,0,1080,h); c.fill(); a=A(s); lh=int(z*1.25); top=138+(h-138-lh*len(L))//2
    for k,l in enumerate(L): q=letra(l,f,INK); hh,w=q.shape[:2]; y=top+k*lh+(lh-hh)//2; a[y:y+hh,540-w//2:540-w//2+w]=poe_l(a[y:y+hh,540-w//2:540-w//2+w],q)
    return a
def roda(quadro,TM,CH,FR,T0,YL,N):   # python3 filme.py folha saida.jpg t t t | grande saida.jpg t t | corpo saida.mkv A|B|- q0 q1
    LEG=legendas(TM); CH=set(CH.split())
    def pronto(t,v='A'):
        im=np.ascontiguousarray(quadro(t))
        for a,b,s in LEG:
            if a<=t<b: l=placa_leg(s,CH); im=cola(im,l,540,YL(t),min(1.,900/l.shape[1])*(1+.14*math.exp(-(t-a)*14))); break
        if v in FR and t<T0: l=FR[v]; im[:l.shape[0]]=poe(im[:l.shape[0]],l)
        return im
    m,o=sys.argv[1:3]
    if m in('folha','grande'):
        import time; ts=[float(x) for x in sys.argv[3:]]; t0=time.time(); sz,n=((304,540),6) if m=='folha' else ((540,960),4); F=[cv2.resize(pronto(t),sz,interpolation=cv2.INTER_AREA) for t in ts]; print(round((time.time()-t0)/len(ts),3),'s/quadro'); F+=[F[0]*0]*(-len(F)%n); cv2.imwrite(o,np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]),[1,84])
    else:
        v,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        for i in range(a,min(b,N)): p.stdin.write(pronto(i/30,v).tobytes())
        p.stdin.close(); assert p.wait()==0; print('OK',o)
