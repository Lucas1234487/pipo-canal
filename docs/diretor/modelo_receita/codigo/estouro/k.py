import warnings; warnings.filterwarnings('ignore')
from base import *
import pickle,re
from scipy.stats import spearmanr,rankdata
from sklearn.feature_extraction.text import HashingVectorizer
from scipy import sparse
R=np.load('canais.npy'); c,f0,f1,nd,nv,med0,frac,vmax,conc,nk,ne,iv,vt=R.T; k=(f0<=20000)&(med0>=100)&(med0<=2500)&(vt>=30000)&(nv>=40); R=R[k]; c,f0,f1,nd,nv,med0,frac,vmax,conc,nk,ne,iv,vt=R.T; print('canais',len(R))
Dt,ST,HT=pickle.load(open('txt.pkl','rb')); mm=np.load('mus.npz'); LIM=re.compile(r'#(fyp|foryou|foryoupage|viral|parati|trending|xyzbca|tiktok)\w*|@\S+|https?://\S+',re.I); HV=HashingVectorizer(n_features=2**16,alternate_sign=False,norm='l2')
F14=np.maximum(ate(P,14),0); L1,C1,S1,K1=[np.maximum(ate(M,14),0) for M in(L,C,S,K)]; gap=np.r_[np.nan,(ct[1:]-ct[:-1])/np.timedelta64(1,'D')]
VOCE=re.compile(r"\b(you|your|voc[eê]|seu|sua)\b",re.I); PART=re.compile(r"\b(part|parte|pt\.?|ep\.?|episode|day|dia) ?\d+",re.I); PER=re.compile(r'\?'); X=[]; b=np.load('b20.npy')
for ci,v0 in zip(c.astype(int),vt):
    a,z=ini[ci],ini[ci+1]; s=slice(a,z); nn=fin[s]; norm=nn<=3*np.nanmedian(nn); w=lambda M:M[s][norm].sum()/max(1,F14[s][norm].sum()); t=[LIM.sub(' ',(ST[i]+' '+Dt[i])) for i in range(a,z)]; H=HV.transform(t); u=np.asarray(H.sum(0)).ravel(); n=H.shape[0]; cons=(u@u-n)/max(1,n*(n-1)); y=du[s]; 
    X.append([w(L1),w(C1),w(S1),w(K1),np.median(y),np.std(np.log(np.maximum(y,1))),np.mean([bool(ST[i]) for i in range(a,z)]),cons,(z-a)/273*7,np.mean([bool(PART.search(q)) for q in t]),np.mean([bool(VOCE.search(q)) for q in t]),np.mean([bool(PER.search(q)) for q in t]),np.mean(mm['dono'][s]==au[a]),len(np.unique(mm['mus'][s]))/(z-a),np.nanmedian(nn)])
X=np.array(X,float); nm=['curtidas/views (videos comuns)','comentarios/views (videos comuns)','envios/views (videos comuns)','salvos/views (videos comuns)','duracao mediana','duracao varia muito','com texto na tela','legendas parecidas entre si','videos por semana','partes numeradas','fala com voce','pergunta','som proprio','sons diferentes','views do video comum']
conv=1000*(f1-f0)/vt; ry=rankdata(conv); ctrl=np.column_stack([rankdata(f0),rankdata(vt),np.ones(len(R))]); res=lambda q:q-ctrl@np.linalg.lstsq(ctrl,q,rcond=None)[0]
print('seguidores ganhos por mil views, por canal: pct 10,25,50,75,90',np.percentile(conv,[10,25,50,75,90]).round(2)); print('correlacao com ganhar seguidor por view (descontando tamanho e total de views)   |   com o canal crescer (f1/f0)')
for j,n in enumerate(nm):
    a=spearmanr(res(rankdata(X[:,j])),res(ry)); g=spearmanr(res(rankdata(X[:,j])),res(rankdata(f1/f0))); q=np.argsort(np.argsort(X[:,j]))/len(R); print(f'  {n:36s} {a[0]:+.2f} (p {a[1]:.0e})  terco de baixo {np.median(conv[q<1/3]):.2f} | terco de cima {np.median(conv[q>2/3]):.2f} por mil   |  {g[0]:+.2f}')
np.savez('conv.npz',X=X,conv=conv,c=c,f0=f0,f1=f1,vt=vt)
