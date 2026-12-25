import sys; sys.argv=['x','nada']; sys.path.insert(0,'/tmp/ml/run')
from rl3 import *; import lightgbm as lgb
C=[c for f in(0,1) for c in json.load(open(f'/tmp/ml/sai/afina{f}.json'))]; print('ajustes testados',len(C)); r=lambda p,ix:pd.Series(p[ix]).groupby(ch[ix]).rank(pct=True).values
GB=[]
for i in range(3):
    P=dict(objective='huber',alpha=.9,learning_rate=.03,num_leaves=31,min_data_in_leaf=200,feature_fraction=.5,bagging_fraction=.7,bagging_freq=1,lambda_l2=10,verbose=-1,num_threads=2); GB.append(np.mean([lgb.train(dict(P,seed=s),lgb.Dataset(X[tr],Y[tr,i]),500).predict(X) for s in range(3)],0))
def auc(p,ix,i):
    y=pd.Series(Y[ix,i]).groupby(ch[ix]).rank(pct=True).values; q=r(p,ix); hi,lo=y>.8,y<.2; from sklearn.metrics import roc_auc_score as A; k=hi|lo; return round(A(hi[k],q[k]),3)
for i,a in enumerate(AL):
    O=sorted(C,key=lambda c:-c['val'][a]); print('\n##',a); print(' melhor ajuste:',{k:v for k,v in O[0].items() if k not in('arq','val')})
    for nome,L in(('1 rede',O[:1]),('10 redes relu',[c for c in O if c['act']=='relu'][:10]),('10 redes seno',[c for c in O if c['act']=='seno'][:10]),('10 melhores juntas',O[:10]),('arvores',None),('redes + arvores','m')):
        W=[np.load('/tmp/ml/sai/'+c['arq']).astype(np.float32)[:,i] for c in(O[:10] if L=='m' else L or [])]; z1=lambda p:(p-p[tr].mean())/(p[tr].std()+1e-9); p=np.mean([z1(w) for w in W],0) if W else 0; p=(p*1. if L not in(None,) else 0)+(z1(GB[i]) if L in(None,'m') else 0)
        print(f' {nome:20s} val {mede(p[va],va,i)["rho"]:.3f} | TESTE {mede(p[te],te,i)} | acerta melhor x pior {auc(p,te,i)}',flush=True)
