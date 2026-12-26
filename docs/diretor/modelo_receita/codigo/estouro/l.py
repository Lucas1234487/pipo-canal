# o que da para saber ANTES de publicar: quanto cada coisa multiplica a chance, e quanto a conta acerta em canal nunca visto
import warnings; warnings.filterwarnings('ignore')
from base import *
import pickle,re
from sklearn.linear_model import LogisticRegression,SGDClassifier
from sklearn.feature_extraction.text import HashingVectorizer
from scipy import sparse
b=np.load('b20.npy'); r=fin/np.maximum(b,1); can=np.searchsorted(ini,np.arange(N),'right')-1; PR,F,U,Lp,Sp=pickle.load(open('pares.pkl','rb')); Dt,ST,HT=pickle.load(open('txt.pkl','rb'))
LIM=re.compile(r'#(fyp|foryou|foryoupage|viral|parati|trending|xyzbca|tiktok)\w*|@\S+|https?://\S+',re.I); W=np.unique(np.concatenate([np.arange(max(ini[can[i]],i-45),min(ini[can[i]+1],i+21)) for i,_ in PR])); pos=np.full(N,-1); pos[W]=np.arange(len(W))
H=HashingVectorizer(n_features=2**18,alternate_sign=False,norm=None).transform([LIM.sub(' ',(ST[i]+' '+Dt[i]).replace('\xa0',' ')) for i in W]).tocsr(); df=np.asarray((H>0).sum(0)).ravel(); H=H@sparse.diags(np.log((1+H.shape[0])/(1+df))+1); n=np.sqrt(np.asarray(H.multiply(H).sum(1)).ravel()); H=(sparse.diags(1/np.maximum(n,1e-9))@H).tocsr()
def volta(i):   # parecido com os 3 melhores dos 20 anteriores, menos o parecido com o resto
    a=max(ini[can[i]],i-20); j=np.arange(a,i); j=j[np.isfinite(r[j])]
    if len(j)<10: return 0.
    s=np.asarray((H[pos[j]]@H[pos[i]].T).todense()).ravel(); o=np.argsort(-fin[j]); return s[o[:3]].mean()-s[o[3:]].mean()
nm=['tem texto na tela','situacao (pov, when, me trying)','nao, nunca, ninguem','familia, amigo, namoro','ate 10 s','fala com voce','como, por que']; rng=np.random.default_rng(0); A=[];B_=[];G=[]
for i,j in PR:
    j=[k for k in j if k-20>=ini[can[i]]]
    if len(j)<4: continue
    j=rng.choice(j,4,replace=False); f=lambda k:[float(np.nan_to_num(F[q][k])) for q in nm]+[volta(k)]; xi=f(i)
    for k in j: A.append(xi); B_.append(f(k)); G.append((can[i],i,k))
A,B_=np.array(A),np.array(B_); G=np.array(G); D=A-B_; nm+=['repete o melhor do canal']; sd=np.r_[np.ones(7),np.std(np.r_[A[:,7],B_[:,7]])]; D=D/sd
w=1/np.bincount(G[:,0])[G[:,0]]; y=np.ones(len(D)); X2=np.r_[D,-D]; y2=np.r_[y,1-y]; w2=np.r_[w,w]; m=LogisticRegression(C=100,fit_intercept=False).fit(X2,y2,w2); cs=np.unique(G[:,0]); bs=[]
for _ in range(60):
    q=rng.choice(cs,len(cs)); ct_=np.bincount(q,minlength=can.max()+1)[G[:,0]]*w; bs.append(LogisticRegression(C=100,fit_intercept=False).fit(X2,y2,np.r_[ct_,ct_]).coef_[0])
bs=np.array(bs); print('pares',len(D),'canais',len(cs)); [print(f'  {q:34s} multiplica a chance por {np.exp(c):.2f}  (95%: {np.exp(lo):.2f} a {np.exp(hi):.2f})') for q,c,lo,hi in zip(nm,m.coef_[0],*np.percentile(bs,[2.5,97.5],axis=0))]
# acerto em canal nunca visto: 5 partes por canal
f=rng.permutation(len(cs))%5; fd=dict(zip(cs,f)); fo=np.array([fd[x] for x in G[:,0]]); sc=np.zeros(len(D)); st=np.zeros(len(D)); T=H[pos[G[:,1]]]-H[pos[G[:,2]]]
for k in range(5):
    tr=fo!=k; te=~tr; mm=LogisticRegression(C=1.,fit_intercept=False).fit(np.r_[D[tr],-D[tr]],np.r_[np.ones(tr.sum()),np.zeros(tr.sum())],np.r_[w[tr],w[tr]]); sc[te]=D[te]@mm.coef_[0]
    t=LogisticRegression(C=.5,fit_intercept=False,max_iter=300).fit(sparse.vstack([T[tr],-T[tr]]),np.r_[np.ones(tr.sum()),np.zeros(tr.sum())],np.r_[w[tr],w[tr]]); st[te]=np.asarray(T[te]@t.coef_[0]).ravel()
ac=lambda s:np.average((s>0)+.5*(s==0),weights=w); print(f'acerto em canal nunca visto (sorte 50%): 8 coisas {ac(sc):.3f} | palavras {ac(st):.3f} | juntos {ac(sc/sc.std()+st/st.std()):.3f}')
q=sc; print('quando a conta aposta forte (20% com maior certeza):',round(np.average((q>0)[np.abs(q)>=np.quantile(np.abs(q),.8)],weights=w[np.abs(q)>=np.quantile(np.abs(q),.8)]),3))
