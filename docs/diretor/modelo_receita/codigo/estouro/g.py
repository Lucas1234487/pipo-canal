import warnings; warnings.filterwarnings('ignore')
from base import *
import pickle,collections
from sklearn.feature_extraction.text import HashingVectorizer
from scipy import sparse
b,E=np.load('b20.npy'),np.load('E.npy'); r=fin/np.maximum(b,1); can=np.searchsorted(ini,np.arange(N),'right')-1; PR,F,U,Lp,Sp=pickle.load(open('pares.pkl','rb')); Dt,ST,HT=pickle.load(open('txt.pkl','rb')); mus=np.load('mus.npz')['mus']
W=np.unique(np.concatenate([np.arange(max(ini[can[i]],i-45),min(ini[can[i]+1],i+21)) for i,_ in PR])); pos=np.full(N,-1); pos[W]=np.arange(len(W))
import re; LIM=re.compile(r'#(fyp|foryou|foryoupage|viral|parati|trending|xyzbca|tiktok)\w*|@\S+|https?://\S+',re.I)
tx=[LIM.sub(' ',(ST[i]+' '+Dt[i]).replace('\xa0',' ')) for i in W]; X=HashingVectorizer(analyzer='word',ngram_range=(1,1),n_features=2**18,alternate_sign=False,norm=None).transform(tx).tocsr()
df=np.asarray((X>0).sum(0)).ravel(); idf=np.log((1+X.shape[0])/(1+df))+1; X=X@sparse.diags(idf); n=np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()); X=sparse.diags(1/np.maximum(n,1e-9))@X; X=X.tocsr(); vaz=n==0
ld=np.log(np.maximum(du,1)); tela=np.array([bool(s) for s in ST]); nh=np.array([len(h) for h in HT])
def novid(i):    # quanto o video i se parece com os 20 anteriores do canal
    a=max(ini[can[i]],i-20); j=np.arange(a,i); j=j[np.isfinite(r[j])]
    if len(j)<10 or pos[a]<0: return None
    s=np.asarray((X[pos[j]]@X[pos[i]].T).todense()).ravel() if not vaz[pos[i]] else np.full(len(j),np.nan); f=fin[j]; best=np.argsort(-f)[:3]; res=np.setdiff1d(np.arange(len(j)),best)
    return [np.nanmean(s),np.nanmax(s),np.nanmean(s[best])-np.nanmean(s[res]),abs(ld[i]-np.median(ld[j])),abs(float(tela[i])-tela[j].mean()),float(mus[i]!=0 and mus[i] in mus[j[best]])-float(mus[i]!=0 and mus[i] in mus[j[res]])*3/max(1,len(res)), f[best].mean()/max(1,np.median(f))]
nomes=['parecido com os 20 anteriores (media)','parecido com o mais parecido','mais parecido com os 3 melhores que com o resto','duracao longe do costume','texto na tela fora do costume','mesmo som de um dos 3 melhores','melhores 3 / mediana']
rng=np.random.default_rng(1); dc=[collections.defaultdict(list) for _ in nomes]; A=[[] for _ in nomes]; B=[[] for _ in nomes]
for i,j in PR:
    x=novid(i)
    if x is None: continue
    js=[k for k in j if k-20>=ini[can[i]]]; js=rng.choice(js,min(6,len(js)),replace=False) if js else []; q=[novid(k) for k in js]; q=np.array([y for y in q if y is not None],float)
    if len(q)<3: continue
    for k in range(len(nomes)):
        c=q[:,k]; c=c[np.isfinite(c)]
        if np.isfinite(x[k]) and len(c)>=2: dc[k][can[i]].append(x[k]-c.mean()); A[k].append(x[k]); B[k].append(c.mean())
for k,nm in enumerate(nomes): c=np.array([np.mean(v) for v in dc[k].values()]); print(f'{nm:52s} estouros {len(A[k]):5d} canais {len(c):5d}  estouro {np.mean(A[k]):.3f} normal {np.mean(B[k]):.3f}  dif {c.mean():+.4f} t {c.mean()/(c.std(ddof=1)/np.sqrt(len(c))):+.1f}')
