from base import *
fx,E,b=np.load('fx.npy'),np.load('E.npy'),np.load('b20.npy'); s=np.load('seg.npz'); f0=s['f0']
from sklearn.metrics import roc_auc_score
from sklearn.linear_model import LogisticRegression
def tira(d): return [ate(M,d) for M in(P,L,C,S,K)]
rng=np.random.default_rng(0)
for dia in(1,2):
    p,l,c,h,k=tira(dia); tem=(P[:,dia]>=0); bp=base_ant(np.where(tem,p,np.nan)); rel=p/np.maximum(bp,1)
    R={}
    for nm,x in (('curtida',l),('comentario',c),('envio',h),('salvo',k)):
        tx=np.where(tem&(p>=50),x/np.maximum(p,1),np.nan)
        cum=[np.nan_to_num(np.where(tem&(p>=50),y,0)) for y in(x,p)]     # taxa do canal nos 20 anteriores (soma / soma)
        cs=[np.r_[0,np.cumsum(y)] for y in cum]; i=np.arange(N); a=np.maximum(ini[np.searchsorted(ini,i,'right')-1],i-20); num,den=[z[i]-z[a] for z in cs]; tc=(num+.5)/(den+50)
        R[nm]=np.log((x+tc*200)/(p+200)/tc)                             # taxa do video contra a do proprio canal, encolhida
    base=fx&tem&(p>=100)&np.isfinite(rel)&(rel<=2)                      # no dia ainda parecia normal
    y=(fin>=1e4)&(fin>=10*b); q=base; print(f'\nDIA {dia}: {q.sum()} videos que ainda pareciam normais (ate 2x o costume do canal no dia {dia}); {y[q].sum()} estouraram depois ({100*y[q].mean():.2f}%)')
    X=np.column_stack([np.log(rel),*[R[n] for n in R]]); X[~np.isfinite(X)]=0; nomes=['views do dia','curtida','comentario','envio','salvo']
    for j,nm in enumerate(nomes): print(f'  {nm:13s} AUC {roc_auc_score(y[q],X[q,j]):.3f}',end='')
    print(); Z_=(X[q]-X[q].mean(0))/X[q].std(0); m=LogisticRegression(C=1.).fit(Z_,y[q]); print('  juntos, peso por desvio:',{n:round(float(w),2) for n,w in zip(nomes,m.coef_[0])})
    for nm in('envio','salvo','comentario','curtida'):
        z=R[nm][q]; cut=np.quantile(z,[0,.2,.4,.6,.8,.95,1]); print(f'  {nm:11s} chance por faixa (20% menores ... 5% maiores):',' '.join(f'{100*y[q][(z>=lo)&(z<=hi)].mean():.2f}%' for lo,hi in zip(cut[:-1],cut[1:])))
