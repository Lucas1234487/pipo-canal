# estouro chama estouro? compara com a ordem embaralhada dentro do proprio canal
import warnings; warnings.filterwarnings('ignore')
from base import *
fx,b=np.load('fx.npy'),np.load('b20.npy'); r=fin/np.maximum(b,1); E1=(r>=10)&(fin>=1e4); M=(r>=3)&(r<10); idx=np.arange(N); can=np.searchsorted(ini,idx,'right')-1; rng=np.random.default_rng(0)
def razao(e,m,f,n=10):
    a=np.maximum(ini[can],idx-n); ce=np.r_[0,np.cumsum(e)]; cm=np.r_[0,np.cumsum(m)]; pe=(ce[idx]-ce[a])>0; pm=((cm[idx]-cm[a])>0)&~pe; z=f&~pe&~pm; return e[f&pe].mean(),e[f&pm].mean(),e[z].mean()
o=razao(E1,M,fx); S=[]
for _ in range(20):
    p=np.lexsort((rng.random(N),(idx-ini[can])//60,can)); S.append(razao(E1[p],M[p],fx[p]))       # embaralha em blocos de 60 videos do canal
S=np.mean(S,0); print('chance de estouro nos seguintes: depois de estouro {:.2%}, depois de medio {:.2%}, sem nada {:.2%}'.format(*o)); print('com a ordem embaralhada no mesmo canal:   {:.2%}, {:.2%}, {:.2%}'.format(*S)); print('razao verdadeira/embaralhada:',np.round(np.array(o)/S,2))
