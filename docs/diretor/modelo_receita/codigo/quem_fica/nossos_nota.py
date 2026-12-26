# o modelo maior (11.230 videos) olhando os nossos: acompanha o resultado? e os shorts novos ficam onde?
import io,contextlib,re,pickle,glob,os,sys
sys.path.insert(0,'/tmp/ml/run5'); sys.path.insert(0,'/tmp/ml/run')
import numpy as np,warnings; warnings.filterwarnings('ignore'); from scipy.stats import rankdata,spearmanr; from sklearn.svm import SVR; from sklearn.decomposition import PCA; from sklearn.metrics import roc_auc_score
globals().update(pickle.load(open('/tmp/ml/cache5.pkl','rb'))); novo=~np.isin(vb,np.load('/tmp/ml/snap/pc1.npz')['v']); r=np.random.default_rng(9); te_=np.zeros(len(yb),bool); te_[r.permutation(np.where(novo)[0])[:1500]]=True
suav=lambda x:np.stack([x[:,i*4:i*4+4].mean(1) for i in range(10)],1); som=lambda W_:np.hstack([suav(W_[:,:,CH.index(n)]) for n in('vol','mov','ataque','voz')]); im=lambda c_:np.concatenate([c_.mean(1),c_[:,0],c_[:,2:].mean(1)-c_[:,0]],1); nz=lambda c_:c_/np.linalg.norm(c_,axis=2,keepdims=True)
from olho import tudo
NV=[]; Q=[]
for d in sorted(glob.glob('/home/claude/pipo-canal/fila/2026-12-2[6-9]*'))+sorted(glob.glob('/home/claude/pipo-canal/fila/2026-12-3*'))+sorted(glob.glob('/home/claude/pipo-canal/fila/2027-01-0*')):
    p=d+'/upload.mp4'; b=os.path.basename(d)
    if not os.path.exists(p) or re.search(r'_L[A-Z0-9]$',b): continue
    try: a=tudo(p); NV.append(b); Q.append(a)
    except Exception as ex: print(b,repr(ex)[:60])
cz_=nz(np.stack([np.asarray(a[0],np.float32) for a in Q])); wz=np.stack([np.asarray(a[2],np.float32) for a in Q]); med=np.nanmedian(W0.reshape(-1,W0.shape[2]),0); wz=np.where(np.isfinite(wz),wz,med)
pc=PCA(200,random_state=0).fit(im(np.vstack([c,cb]))[::2]); s1=pc.transform(im(c))[:,0].std(); S0=som(W0); m_,d_=S0.mean(0),S0.std(0); f_=lambda c_,W_:np.hstack([pc.transform(im(c_))/s1,(som(W_)-m_)/d_*.2]); A,B,N_,Z_=f_(c,W0),f_(cb,WP),f_(cn,WN),f_(cz_,wz); X=np.vstack([A,B[~te_]]); Y=np.r_[y,yb[~te_]].astype(float); g=.6/X.shape[1]/X.var(); M=SVR(C=.7,gamma=g,cache_size=1500).fit(X,Y); pt,pn,pz=M.predict(B[te_]),M.predict(N_),M.predict(Z_); yt_=yb[te_]; print('so imagem e som, sem ler o texto: acerto %.3f em 1.500 novos'%roc_auc_score(yt_[yt_!=1]==2,pt[yt_!=1]))
kig=np.isfinite(ig); kyt=np.isfinite(yt); C3=np.column_stack([np.ones(kig.sum()),rankdata(dia[kig]),rankdata(du[kig])]); rs=lambda x:x-C3@np.linalg.lstsq(C3,x,rcond=None)[0]; q=rs(rankdata(pn[kig])); a,b=np.corrcoef(q,rs(rankdata(vw[kig])))[0,1],np.corrcoef(q,rs(rankdata(-ig[kig])))[0,1]; n=kig.sum(); from math import atanh,erfc,sqrt; pv=lambda r_,n_:erfc(abs(atanh(r_))*sqrt(n_-5)/sqrt(2)); print(f'nos nossos: Instagram (n {n}) nota x views {a:+.2f} (acaso {pv(a,n):.3f}), x nao pular {b:+.2f} (acaso {pv(b,n):.3f}); YouTube (n {kyt.sum()}) x fica {spearmanr(pn[kyt],yt[kyt])[0]:+.2f}')
t3=np.percentile(pn[kig],[33,67]); print('Instagram por terco da nota: '+' | '.join(f'{nn}: views {np.median(vw[kig][k]):.0f}, pulo {np.median(ig[kig][k]):.0f}% (n {k.sum()})' for nn,k in(('baixa',pn[kig]<=t3[0]),('media',(pn[kig]>t3[0])&(pn[kig]<=t3[1])),('alta',pn[kig]>t3[1]))))
pct=lambda v:(np.r_[pt]<v).mean()*100; print('lugar na base, 0 a 100: mediana dos nossos publicados %.0f'%pct(np.median(pn))); [print(f'   {b} {pct(v):.0f}') for b,v in sorted(zip(NV,pz),key=lambda t:-t[1])]
