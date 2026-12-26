import json,pickle,numpy as np,collections,warnings; warnings.filterwarnings('ignore')
from sklearn.svm import SVR; from sklearn.decomposition import PCA; from sklearn.metrics import roc_auc_score
E=pickle.load(open('emb_yt.pkl','rb')); J=json.load(open('trios_yt.json')); can={int(k):x for k,x in J['can'].items()}; TR=[[i for i in t if i in E] for t in J['TR'] if t[0] in E]; TR=[t for t in TR if len(t)>=2]; print('estouros',len(TR),'canais',len({can[t[0]] for t in TR}))
D=pickle.load(open('/tmp/ml/cache6.pkl','rb')); X0=np.vstack([D['c'][:,0],D['cb'][:,0]]).astype(np.float32); X0/=np.linalg.norm(X0,axis=1,keepdims=True); Y=np.r_[D['y'],D['yb']].astype(float); rng=np.random.default_rng(0); te=np.zeros(len(Y),bool); te[rng.permutation(len(Y))[:3000]]=True
pc=PCA(128,random_state=0).fit(X0[~te]); f=lambda e:pc.transform(e)/pc.transform(X0[:2000])[:,0].std(); A=f(X0); g=.6/A.shape[1]/A.var(); tr=rng.permutation(np.where(~te)[0])[:14000]; M=SVR(C=.7,gamma=g,cache_size=1500).fit(A[tr],Y[tr]); p=M.predict(A[te]); y=Y[te]; print('so o 1o quadro, no Snapchat: separa segura de solta em',round(roc_auc_score(y[y!=1]==2,p[y!=1]),3))
ids=sorted(E); P=dict(zip(ids,M.predict(f(np.stack([E[i] for i in ids]))))); w=collections.Counter(can[t[0]] for t in TR)
def teste(nota):
    s=[];ww=[];cc=[]
    for t in TR: x=np.mean([(nota[t[0]]>nota[j])+.5*(nota[t[0]]==nota[j]) for j in t[1:]]); s.append(x); ww.append(1/w[can[t[0]]]); cc.append(can[t[0]])
    s,ww,cc=map(np.array,(s,ww,cc)); m=np.average(s,weights=ww); u=np.unique(cc); mc=np.array([s[cc==c].mean() for c in u]); return m,mc.std(ddof=1)/np.sqrt(len(mc))
m,e=teste(P); print(f'nota de quem fica: o estouro ganha do normal do mesmo canal em {100*m:.1f}% (erro {100*e:.1f}; sorte 50%)')
z=np.load('/tmp/ml/clip/conceitos.npz',allow_pickle=True); print(z.files,z['e'].shape); P_=[str(x) for x in z[[k for k in z.files if k!='e'][0]]]; C=z['e'].astype(np.float32); C/=np.linalg.norm(C,axis=1,keepdims=True); Q=np.stack([E[i] for i in ids])@C.T; Q-=Q.mean(1,keepdims=True); R=[]
for j in range(len(P_)): m,e=teste(dict(zip(ids,Q[:,j]))); R.append(((m-.5)/e,100*m,P_[j]))
R.sort(reverse=True); print('mais no estouro:'); [print(f'  {b:.0f}%  t {a:+.1f}  {c}') for a,b,c in R[:14]]; print('mais no normal:'); [print(f'  {b:.0f}%  t {a:+.1f}  {c}') for a,b,c in R[-10:]]
