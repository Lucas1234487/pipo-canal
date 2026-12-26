"""Procura os melhores ajustes de cada familia de modelo, com sorteio e depois passos perto dos melhores. Cada tentativa tambem escolhe quais grupos entram.
Uso: python estouro_ajustes.py --processos 8 --minutos 60"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys,time,argparse
import estouro_busca as EB
from estouro_dados import *
FAMS=('lgb','lgb_ordena','xgb','cat','logit','ondas','svm','knn','mlp')
E_={'lgb':dict(lr=(.01,.12,'l'),folhas=(4,64,'li'),minimo=(20,400,'li'),ff=(.05,.8,'l'),bf=(.4,1.,'f'),l2=(.1,200,'l'),n=(100,900,'li'),ent=('X','C','XC')),'logit':dict(l2=(1.,3000,'l'),curva=(0,1),ent=('X',)),'ondas':dict(g=(.02,3.,'l'),D=(400,3000,'li'),l2=(.1,60,'l'),ent=('X','C')),'svm':dict(C=(.05,10,'l'),g=(.02,3.,'l'),n=(800,2200,'li'),ent=('X','C')),'knn':dict(k=(20,600,'li'),dim=(6,80,'li'),peso=(0,1),ent=('C',)),'mlp':dict(h=(8,128,'li'),l2=(1e-4,1.,'l'),lr=(3e-4,1e-2,'l'),ep=(3,14,'li'),ent=('C','X')),'cat':dict(lr=(.02,.15,'l'),prof=(3,7,'li'),l2=(1,60,'l'),n=(100,700,'li'),rsm=(.05,.6,'l'),ent=('X','XC'))}
E_['lgb_ordena']=E_['lgb']; E_['xgb']={**{k:v for k,v in E_['lgb'].items() if k!='folhas'},'prof':(2,7,'li')}
def sorteia(r,f,G):
    o={'fam':f,'grupos':[g for g in G if r.random()<.8] or list(G)}
    for k,v in E_[f].items():
        if isinstance(v[-1],str) and v[-1] in('l','li','f') and len(v)==3: x=np.exp(r.uniform(np.log(v[0]),np.log(v[1]))) if v[2]!='f' else r.uniform(v[0],v[1]); o[k]=int(round(x)) if v[2]=='li' else float(x)
        else: o[k]=v[int(r.integers(len(v)))]
    return o
def perto(r,b,G):   # passo pequeno a partir de um bom
    z=sorteia(r,b['fam'],G); o=dict(b); o['grupos']=[g for g in G if (g in b['grupos'])!=(r.random()<.08)] or b['grupos']
    for k in E_[b['fam']]:
        if r.random()<.35:
            if isinstance(b[k],float): o[k]=float(np.clip(b[k]*np.exp(r.normal()*.35),*E_[b['fam']][k][:2]))
            elif isinstance(b[k],int) and len(E_[b['fam']][k])==3: o[k]=int(np.clip(round(b[k]*np.exp(r.normal()*.35)),*E_[b['fam']][k][:2]))
            else: o[k]=z[k]
    return o
def roda(d,p,a,b,sem=0):
    i=np.where(np.isin(d.gr,p['grupos']))[0]; pega=lambda q:np.hstack([M[q][:,i] for M in((d.X,) if p['ent']=='X' else (d.C,) if p['ent']=='C' else (d.X,d.C))]); X,Z=pega(a),pega(b); y=d.y[a]; f=p['fam']; ng=len(a)//Q
    if f in('lgb','lgb_ordena'):
        import lightgbm as lgb; kw=dict(group=np.full(ng,Q)) if f=='lgb_ordena' else {}; return lgb.train(dict(verbose=-1,num_threads=1,seed=sem,objective='binary' if f=='lgb' else 'rank_xendcg',learning_rate=p['lr'],num_leaves=p['folhas'],min_data_in_leaf=p['minimo'],feature_fraction=p['ff'],bagging_fraction=p['bf'],bagging_freq=1,lambda_l2=p['l2'],max_bin=63),lgb.Dataset(X,y,**kw),p['n']).predict(Z)
    if f=='xgb': import xgboost as xgb; A=xgb.DMatrix(X,y); A.set_group(np.full(ng,Q)); return xgb.train(dict(objective='rank:pairwise',eta=p['lr'],max_depth=p['prof'],subsample=p['bf'],colsample_bytree=p['ff'],min_child_weight=p['minimo']/6,reg_lambda=p['l2'],nthread=1,seed=sem,max_bin=64),A,p['n']).predict(xgb.DMatrix(Z))
    if f=='cat': import catboost as cb; return cb.CatBoost(dict(loss_function='QuerySoftMax',iterations=p['n'],learning_rate=p['lr'],depth=p['prof'],l2_leaf_reg=p['l2'],rsm=p['rsm'],thread_count=1,verbose=0,allow_writing_files=False,random_seed=sem,border_count=64)).fit(cb.Pool(X,y,group_id=np.repeat(np.arange(ng),Q))).predict(Z)
    if f=='logit':
        if p['curva']: q=[np.unique(np.quantile(X[:,j],[.15,.5,.85])) for j in range(X.shape[1])]; h=lambda V:np.hstack([np.maximum(V[:,k:k+1]-t[None],0) for k,t in enumerate(q)]+[V]).astype(np.float32); X,Z=h(X),h(Z); m,s=X.mean(0),X.std(0)+1e-6; X,Z=(X-m)/s,(Z-m)/s
        return Z@EB.logit_mesa(X,ng,p['l2'],50)
    if f=='ondas': r=np.random.default_rng(sem); W=(r.normal(size=(X.shape[1],p['D']))*np.sqrt(2*p['g']/X.shape[1])).astype(np.float32); c=r.uniform(0,2*np.pi,p['D']).astype(np.float32); h=lambda V:np.cos(V@W+c)*np.sqrt(2/p['D']); A=h(X); M=A.reshape(ng,Q,-1); A=(M-M.mean(1,keepdims=True)).reshape(len(A),-1); return h(Z)@EB.ridge(A,y-1/Q,p['l2'])
    if f=='svm': from sklearn.svm import SVC; g=np.random.default_rng(sem).permutation(ng)[:p['n']]; s=(g[:,None]*Q+np.arange(Q)[None]).ravel(); return SVC(C=p['C'],gamma=p['g']/X.shape[1],class_weight='balanced',cache_size=500).fit(X[s],y[s]).decision_function(Z)
    if f=='knn':
        u,s,v=np.linalg.svd(X[::5],full_matrices=False); v=v[:min(p['dim'],X.shape[1])].T; X,Z=X@v,Z@v; o=[]; n2=(X**2).sum(1)[None]
        for k in range(0,len(Z),1000): D=n2-2*Z[k:k+1000]@X.T+(Z[k:k+1000]**2).sum(1)[:,None]; t=np.argpartition(D,p['k'],1)[:,:p['k']]; w=1/(np.take_along_axis(D,t,1)+1) if p['peso'] else np.ones(t.shape); o.append((w*y[t]).sum(1)/w.sum(1))
        return np.concatenate(o)
    from sklearn.neural_network import MLPClassifier; r=np.random.default_rng(sem); return sum(MLPClassifier((p['h'],),alpha=p['l2'],learning_rate_init=p['lr'],max_iter=p['ep'],batch_size=256,random_state=sem+s).fit(X,y).predict_proba(Z)[:,1] for s in range(2))
def _uma(a):
    i,p,k,sem=a; d=EB.dados(); tr,va=d.partes()[k]; t=time.time()
    try: z=np.asarray(roda(d,p,d.linhas(tr),d.linhas(va),sem),np.float64); v=par(z) if np.isfinite(z).all() else .5
    except Exception as e: z,v=None,.5; print('erro',p['fam'],repr(e)[:120],flush=True)
    return i,k,v,z if sem>=900 else None,time.time()-t
def procura(n,seg,sem=0):
    r=np.random.default_rng(sem); d=EB.dados(); G=list(d.grupos); A=[]; t0=time.time(); pend=set(); gasto=collections.Counter(); med=lambda a:np.mean(list(a[1].values()))-(.006,.004,.002,0)[len(a[1])-1] if a[1] else -1
    def prox():
        for f in FAMS:   # as boas de cada familia sao medidas nas 4 partes
            P=sorted([a for a in A if a[1] and a[0]['fam']==f],key=lambda a:-med(a))[:4]
            for a in P:
                q=[k for k in range(4) if k not in a[1] and (a[2],k) not in pend]
                if q: pend.add((a[2],q[0])); return a[2],a[0],q[0],sem
        f=min(FAMS,key=lambda x:gasto[x]); P=sorted([a for a in A if a[1] and a[0]['fam']==f],key=lambda a:-med(a)); p=sorteia(r,f,G) if len(P)<12 or r.random()<.25 else perto(r,P[int(min(r.exponential(2),len(P)-1))][0],G); A.append([p,{},len(A)]); k=int(r.integers(4)); pend.add((len(A)-1,k)); gasto[f]+=20; return len(A)-1,p,k,sem
    import multiprocessing as mp; p=mp.get_context('spawn' if os.name=='nt' else 'fork').Pool(n) if n>1 else None; F=[]; ult=t0
    def salva(extra={}): B=[sorted([a for a in A if len(a[1])==4 and a[0]['fam']==f],key=lambda a:-np.mean(list(a[1].values())))[:3] for f in FAMS]; EB.grava(f'ajustes_{sem}',dict(testadas=len(A),minutos=round((time.time()-t0)/60),por_familia={f:dict(testadas=sum(a[0]['fam']==f for a in A),melhores=[dict(media=float(np.mean(list(a[1].values()))),partes=a[1],ajustes=a[0]) for a in b]) for f,b in zip(FAMS,B)},**extra)); return B
    while time.time()-t0<seg or F:
        while len(F)<(n+1 if p else 1) and time.time()-t0<seg: x=prox(); F.append((x,p.apply_async(_uma,(x,)) if p else x))
        pr=[y for y in F if not p or y[1].ready()]; F=[y for y in F if y not in pr]
        for x,y in pr: i,k,v,_,s=y.get() if p else _uma(y); A[i][1][k]=v; gasto[A[i][0]['fam']]+=s-(20 if len(A[i][1])==1 else 0)
        if time.time()-ult>90: ult=time.time(); B=salva(); diz('ajustes',len(A),{f:round(np.mean(list(b[0][1].values())),4) for f,b in zip(FAMS,B) if b})
        if not pr: time.sleep(.05)
    B=salva(); T=[(f'{f}_{q}',a[0],k,900+s) for f,b in zip(FAMS,B) for q,a in enumerate(b[:2]) for k in range(4) for s in range(2)]; O=collections.defaultdict(lambda:np.zeros(len(d.y),np.float32))
    for nome,k,v,z,s in (p.imap_unordered(_uma,T) if p else map(_uma,T)):
        if z is not None: O[nome][d.linhas(d.fd==k)]+=(z-z.mean())/(z.std()+1e-9)
    [np.save(os.path.join(EB.OOF,f'ajuste{sem}_{n_}.npy'),o) for n_,o in O.items()]; R={n_:round(par(o),4) for n_,o in O.items()}; salva(dict(refeitas=R)); diz('refeitas com outra semente',R)
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); a.add_argument('--minutos',type=float,default=60); a.add_argument('--sem',type=int,default=0); g=a.parse_args(); procura(g.processos,g.minutos*60,g.sem)
