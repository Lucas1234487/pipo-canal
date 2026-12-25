# a disputa: todos os tipos de conta, com as mesmas entradas, mesma validacao e mesmo teste
import sys,json,time,warnings,os; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from snapdados import *; from redes import *; from seq import treina_seq
import lightgbm as lgb,xgboost as xgb,catboost as cb; from sklearn.linear_model import Ridge,LogisticRegression; from sklearn.preprocessing import SplineTransformer,StandardScaler; from sklearn.pipeline import make_pipeline; from sklearn.svm import SVR; from sklearn.neighbors import KNeighborsRegressor; from sklearn.naive_bayes import GaussianNB; from sklearn.tree import DecisionTreeRegressor; from sklearn.ensemble import RandomForestRegressor; from sklearn.decomposition import PCA; from sklearn.metrics import roc_auc_score as AUC; from scipy.stats import spearmanr
def monta(lim=None):
    v,y,s,c,f,w=carrega(); te=s=='test'
    if lim: k=np.r_[np.where(~te)[0][:lim],np.where(te)[0]]; v,y,s,c,f,w,te=v[k],y[k],s[k],c[k],f[k],w[k],te[k]
    tr=~te; cm=np.concatenate([c.mean(1),c[:,0],c[:,2:].mean(1)-c[:,0]],1); pc=PCA(64,random_state=0).fit(cm[tr]); pf=PCA(64,random_state=0).fit(c[tr].reshape(-1,512)); G={'aparece':pc.transform(cm)}
    for g,k in GR.items(): G[g]=f[:,[NOMES.index(q) for q in k]]
    pad={}
    for g in G: X=G[g]; med=np.nanmedian(X[tr],0); X=np.where(np.isnan(X),med,X); lo,hi=np.percentile(X[tr],[.5,99.5],0); X=np.clip(X,lo,hi); pad[g]=(med,lo,hi,X[tr].mean(0),X[tr].std(0)+1e-6)
    W=np.where(np.isfinite(w),w,np.nan); mw=np.nanmean(W[tr].reshape(-1,9),0); sw=np.nanstd(W[tr].reshape(-1,9),0)+1e-6; pad['_w']=(mw,sw); pad['_f']=pf.transform(c[tr].reshape(-1,512)).std()
    return v,y,te,c,f,w,aplica(G,pad),pc,pf,pad
def aplica(G_,pad): return {g:((np.clip(np.where(np.isnan(X),pad[g][0],X),pad[g][1],pad[g][2])-pad[g][3])/pad[g][4]).astype(np.float32) for g,X in G_.items()}
def sequencia(c,w,pf,pad): F=pf.transform(c.reshape(-1,512)).reshape(len(c),6,64)/pad['_f']; C=np.clip(np.nan_to_num((np.where(np.isfinite(w),w,np.nan)-pad['_w'][0])/pad['_w'][1]),-4,4); return F.astype(np.float32),C.astype(np.float32)
def nossos_g(pc,pad):
    K,cn,fn,wn=nossos(); G={'aparece':pc.transform(np.concatenate([cn.mean(1),cn[:,0],cn[:,2:].mean(1)-cn[:,0]],1))}
    for g,k in GR.items(): G[g]=fn[:,[NOMES.index(q) for q in k]]
    return K,aplica(G,pad),cn,fn,wn
def ordl(mk,X,y,Z): return sum(mk().fit(X,y>=k).predict_proba(Z)[:,1] for k in(1,2))
PL=dict(objective='huber',learning_rate=.03,num_leaves=15,min_data_in_leaf=40,feature_fraction=.4,bagging_fraction=.7,bagging_freq=1,lambda_l2=5,verbose=-1,num_threads=2)
T={'regressao linear':lambda X,y,Z:Ridge(100).fit(X,y).predict(Z),
 'regressao logistica':lambda X,y,Z:ordl(lambda:LogisticRegression(C=.01,max_iter=500),X,y,Z),
 'logistica com curvas':lambda X,y,Z:ordl(lambda:make_pipeline(SplineTransformer(4,degree=3,extrapolation='constant'),StandardScaler(),LogisticRegression(C=.002,max_iter=500)),X,y,Z),
 'arvore de decisao':lambda X,y,Z:DecisionTreeRegressor(max_depth=5,min_samples_leaf=40).fit(X,y).predict(Z),
 'Random Forest':lambda X,y,Z:RandomForestRegressor(300,min_samples_leaf=8,max_features=.25,n_jobs=2,random_state=0).fit(X,y).predict(Z),
 'XGBoost':lambda X,y,Z:xgb.XGBRegressor(n_estimators=400,learning_rate=.03,max_depth=4,subsample=.7,colsample_bytree=.4,min_child_weight=20,reg_lambda=5,n_jobs=2).fit(X,y).predict(Z),
 'LightGBM':lambda X,y,Z:lgb.train(PL,lgb.Dataset(X,y),400).predict(Z),
 'CatBoost':lambda X,y,Z:cb.CatBoostRegressor(iterations=500,learning_rate=.04,depth=5,l2_leaf_reg=8,verbose=0,thread_count=2,allow_writing_files=False).fit(X,y).predict(Z),
 'SVM (nucleo RBF)':lambda X,y,Z:SVR(C=.5,gamma=.35/X.shape[1],epsilon=.2).fit(X,y).predict(Z),
 'KNN':lambda X,y,Z:KNeighborsRegressor(50,weights='distance').fit(X,y).predict(Z),
 'Naive Bayes':lambda X,y,Z:(lambda p:p@np.arange(p.shape[1]))(GaussianNB(var_smoothing=.3).fit(X,y.astype(int)).predict_proba(Z))}
def med(p,y): e=y!=1; return round(float(spearmanr(p,y)[0]),3),round(float(AUC(y[e]==2,p[e])),3)
if __name__=='__main__':
    lim=int(sys.argv[1]) if len(sys.argv)>1 else None; v,y,te,c,f,w,G,pc,pf,pad=monta(lim); gs=list(G); tr=np.where(~te)[0]; ts=np.where(te)[0]; X=np.hstack([G[g] for g in gs]); XG=[G[g] for g in gs]; Fq,Cq=sequencia(c,w,pf,pad); fo=np.random.default_rng(0).integers(0,4,len(tr)); yf=y.astype(float); print('treino',len(tr),'teste',len(ts),'colunas',X.shape[1],flush=True); O={};P={}
    J={n:(lambda a,b,fn=fn:fn(X[a],yf[a],X[b])) for n,fn in T.items()}
    for a_ in('relu','seno','tanh','gauss','gelu'): J['MLP '+a_]=(lambda a,b,a_=a_:np.mean([treina([X[a]],yf[a],[a_],seed=s,larg=64)[0]([X[b]]) for s in range(2)],0))
    J['MLP relu sem reforco']=lambda a,b:np.mean([treina([X[a]],yf[a],['relu'],seed=s,larg=64,rl=0)[0]([X[b]]) for s in range(2)],0)
    J['rede mista (cada grupo escolhe)']=lambda a,b:np.mean([treina([x[a] for x in XG],yf[a],['mista']*len(XG),seed=s)[0]([x[b] for x in XG]) for s in range(3)],0)
    for n in('CNN','LSTM','Transformer'): J[n]=(lambda a,b,n=n:np.mean([treina_seq(n,Fq[a],Cq[a],yf[a],seed=s)(Fq[b],Cq[b]) for s in range(2)],0))
    R={}
    for n,fn in J.items():
        t=time.time(); oo=np.zeros(len(tr))
        try:
            for k in range(4): oo[fo==k]=fn(tr[fo!=k],tr[fo==k])
            pt=fn(tr,ts); O[n]=oo;P[n]=pt; R[n]=(*med(oo,y[tr]),*med(pt,y[ts])); print(f'{n:32s} validacao {R[n][0]:.3f}/{R[n][1]:.3f} | TESTE correlacao {R[n][2]:.3f} acerta {R[n][3]:.3f} | {time.time()-t:.0f}s',flush=True)
        except Exception as e: print(n,'ERRO',repr(e)[:200],flush=True)
    z=lambda p,r:(p-r.mean())/r.std(); ns=list(O); A=np.stack([z(O[n],O[n]) for n in ns],1); B=np.stack([z(P[n],P[n]) for n in ns],1); m=Ridge(300,positive=True).fit(A,yf[tr]); q=m.predict(B); print('JUNTO (pesos aprendidos)',med(q,y[ts]),{n:round(w_,3) for n,w_ in sorted(zip(ns,m.coef_),key=lambda t:-t[1])[:8]}); print('JUNTO (media simples)',med(B.mean(1),y[ts]))
    os.makedirs('/tmp/ml/sai2',exist_ok=True); json.dump(R,open('/tmp/ml/sai2/disputa.json','w')); np.savez('/tmp/ml/sai2/disputa.npz',A=A,B=B,n=np.array(ns),ytr=y[tr],yts=y[ts],vts=v[ts],vtr=v[tr])
