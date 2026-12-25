import sys,time,json,pickle,os; os.environ.setdefault('OMP_NUM_THREADS','1')
from formula import *; from sklearn.decomposition import PCA; from sklearn.svm import SVR; from sklearn.metrics.pairwise import pairwise_kernels as PK; from sklearn.model_selection import KFold; from scipy.stats import rankdata
P0=int(sys.argv[1]); LIM=float(sys.argv[2]); v,y,s,c,f,w=carrega(); te=s=='test'; tr=np.where(~te)[0]; ts=np.where(te)[0]; O=le_ocr(v); E_,ne=exotico(c,f,w,O); cz=np.load('/tmp/ml/clip/txt_emb.npy') if os.path.exists('/tmp/ml/clip/txt_emb.npy') else None
def pc(X,k): p=PCA(k,random_state=0).fit(X[tr]); Z=p.transform(X); return Z/Z[tr][:,0].std()
def pz(X): g=prep(X,tr); return np.nan_to_num(g(X))
G={'img':pc(c.mean(1),64)*3,'img0':pc(c[:,0],64)*3,'dif':pc(c[:,3:].mean(1)-c[:,0],32)*2,'som_mov':pz(f),'exot':pz(E_),'texto':np.nan_to_num(pz(O))}
if cz is not None: G['frase']=pc(cz,32)*3
G={k:(g/np.sqrt(g.shape[1])).astype(np.float64) for k,g in G.items()}; yr=(rankdata(y[tr])-len(tr)/2)/len(tr); Yt=y[tr].astype(float)
A_={'tanh':np.tanh,'relu':lambda x:np.maximum(0,x),'seno':np.sin,'tangente':lambda x:np.tan(np.clip(x,-1.45,1.45)),'sino':lambda x:np.exp(-x*x),'quebrado':lambda x:x-np.floor(x),'primo':lambda x:EP[np.minimum(3999,np.round(6*np.abs(x)).astype(int))].astype(float),'quadrado':lambda x:x*x,'modulo':np.abs,'degrau':np.sign,'log':lambda x:np.sign(x)*np.log1p(np.abs(x)),'swish':lambda x:x/(1+np.exp(-x))}
def faz(cf):
    X=np.hstack([g*cf['g'][k] for k,g in G.items() if cf['g'][k]>0]); 
    if cf['m']=='rede':
        r=np.random.default_rng(cf['s']); H=A_[cf['a']](X@(r.normal(size=(X.shape[1],cf['h']))*cf['e'])+r.uniform(-1.5,1.5,cf['h'])); H=np.hstack([H/np.sqrt(cf['h']),X*cf['lin']]); 
        def go(i,k): M=H[i].mean(0); a=H[i]-M; KK=a@a.T; KK[np.diag_indices(len(i))]+=cf['l']; return (H[k]-M)@(a.T@np.linalg.solve(KK,Y_[i]-Y_[i].mean()))
    elif cf['m']=='nucleo':
        kw=dict(gamma=cf['e']) if cf['a'] in('rbf','laplacian') else dict(gamma=cf['e'],degree=cf['d'],coef0=1) if cf['a']=='polynomial' else {}; KM=PK(X,metric=cf['a'],**kw)
        def go(i,k): return SVR(kernel='precomputed',C=cf['C'],epsilon=.2).fit(KM[np.ix_(i,i)],Y_[i]).predict(KM[np.ix_(k,i)]) if cf['l']<0 else (lambda KK:KM[np.ix_(k,i)]@np.linalg.solve(KK+cf['l']*np.eye(len(i)),Y_[i]-Y_[i].mean()))(KM[np.ix_(i,i)])
    else:
        def go(i,k): return lgb.train(dict(cf['p'],verbose=-1,num_threads=1,objective='huber'),lgb.Dataset(X[i],Y_[i]),cf['n']).predict(X[k])
    return go
import lightgbm as lgb; Y_=np.zeros(len(v)); Y_[tr]=Yt
def sorteia(r):
    g={k:float(r.choice([0,.5,1,1,1.6])) for k in G}; g['img']=max(g['img'],.5); lu=lambda a,b:float(np.exp(r.uniform(np.log(a),np.log(b)))); m=r.choice(['rede','rede','nucleo','arvore'],p=[.35,.25,.27,.13])
    if m=='rede': return dict(m='rede',a=str(r.choice(list(A_))),h=int(r.choice([300,800,2000])),e=lu(.1,3),l=lu(.003,3),lin=float(r.choice([0,.3,1])),s=int(r.integers(99)),g=g)
    if m=='nucleo': return dict(m='nucleo',a=str(r.choice(['rbf','laplacian','polynomial','cosine'])),e=lu(.02,1.5),d=int(r.choice([2,3])),C=lu(.1,5),l=float(r.choice([-1,lu(.1,10)])),g=g)
    return dict(m='arvore',a='LightGBM',n=int(r.integers(150,600)),p=dict(learning_rate=lu(.012,.06),num_leaves=int(r.integers(5,40)),min_data_in_leaf=int(r.integers(15,90)),feature_fraction=lu(.08,.7),bagging_fraction=.7,bagging_freq=1,lambda_l2=lu(.5,50)),g=g)
r=np.random.default_rng(100+P0); t0=time.time(); L=[]; F=list(KFold(4,shuffle=True,random_state=0).split(tr))
while time.time()-t0<LIM:
    cf=sorteia(r)
    try:
        go=faz(cf); oo=np.zeros(len(tr))
        for i,k in F: oo[k]=go(tr[i],tr[k])
        q=spearmanr(oo,y[tr])[0]
        if q!=q: continue
        L.append((q,cf,rankdata(oo),rankdata(go(tr,ts))))
    except Exception as ex_: print('erro',cf['m'],cf['a'],str(ex_)[:80],flush=True)
pickle.dump(L,open(f'/tmp/ml/gp/hiper{P0}.pkl','wb')); print(P0,len(L),'configuracoes',flush=True)
