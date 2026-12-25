import io,contextlib,sys,warnings; warnings.filterwarnings('ignore')
with contextlib.redirect_stdout(io.StringIO()): from receitas2 import *
from olho import tudo; P2=np.load('/tmp/ml/snap/pc1.npz'); lim=lambda w_:np.where(np.isfinite(w_),w_,np.nanmedian(np.where(np.isfinite(w_),w_,np.nan).reshape(-1,9),0)).astype(float); suav=lambda x:np.stack([x[:,i*4:i*4+4].mean(1) for i in range(10)],1); f_=lambda A_:(lambda x:(x-x.mean(1,keepdims=True))/(x.std(1,keepdims=True)+1e-6))(suav(lim(A_)[:,:,CH.index('vol')])); a0=f_(w); ap=f_(P2['w'].astype(np.float32)); yb=P2['y'].astype(int); km3=KMeans(12,n_init=6,random_state=2).fit(a0[~te]); g0,gp=km3.predict(a0),km3.predict(ap); sal=lambda Y,k:((Y[k]==2).mean()-(Y[k]==0).mean())*100; de=lambda v_:''.join(str(int(round(q*9))) for q in (v_-v_.min())/(v_.max()-v_.min()))
F='/home/claude/pipo-canal/fila/'
for p in('2026-12-28_SA/upload_hd.mp4','2026-12-29_SA/upload_hd.mp4','2026-12-28_R/upload.mp4','2026-12-29_R/upload.mp4','2026-12-30_R/upload.mp4','2026-12-31_R/upload.mp4','2026-12-27_K1/upload.mp4','2026-12-29_K1/upload.mp4'):
    r=f_(np.asarray(tudo(F+p)[2],np.float32)[None])[0]; q=km3.predict(r[None])[0]; print(p[5:],'curva',de(r),'-> forma',de(km3.cluster_centers_[q]),f'{sal(y,g0==q):+.0f} | {sal(yb,gp==q):+.0f}')
# pausa: volume cai num pedaco entre 1,5 e 3,5 s e volta
V=lambda A_:suav(lim(A_)[:,:,CH.index('vol')]); 
for nome,X,Y in(('base',V(w),y),('PC',V(P2['w'].astype(np.float32)),yb)):
    com=X[:,0]>np.median(X[:,0]); bur=X[:,3:7].min(1); pausa=com&(X[:,:3].max(1)-bur>12)&(X[:,7:].max(1)-bur>12); print(nome,'comeca alto e tem pausa e volta:',f'{sal(Y,pausa):+.0f} (n {pausa.sum()})','| comeca alto sem pausa',f'{sal(Y,com&~pausa):+.0f} (n {(com&~pausa).sum()})','| meio segundo inicial mudo',f'{sal(Y,X[:,0]<-60):+.0f} (n {(X[:,0]<-60).sum()})')
