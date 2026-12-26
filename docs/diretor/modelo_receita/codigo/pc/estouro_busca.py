"""Busca do melhor modelo de estouro. Uso:
  python estouro_busca.py --minutos 240            (monta a base se faltar, busca, grava resultado_estouro.json; pode parar e rodar de novo)
Etapas: a) um neuronio para cada caracteristica  b) pares nao obvios  c) todas as combinacoes de grupos  d) disputa de modelos no todo e em cada grupo
        e) quais respostas ajudam na saida  f) redes que escolhem neuronio, tamanho e juncao por grupo (evolucao)  g) filme do canal  h) formulas  i) mistura final
A parte trancada nao e aberta aqui."""
import os,sys,time,json,pickle,argparse,itertools,traceback; os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
import warnings; warnings.filterwarnings('ignore')
from estouro_dados import *
RES=cam(f'res_{ALVO}_{VER}'+os.environ.get('RODADA','')); OOF=cam(f'oof_{ALVO}_{VER}'+os.environ.get('RODADA','')); os.makedirs(OOF,exist_ok=True); os.makedirs(RES,exist_ok=True)
def le():   # um arquivo por etapa: varios processos podem gravar sem se atropelar
    o={}
    for f in os.listdir(RES):
        if f.endswith('.json'):
            try: o[f[:-5]]=json.load(open(os.path.join(RES,f),encoding='utf-8'))
            except Exception: pass
    return o
def grava(k,v): p=os.path.join(RES,k+'.json'); json.dump(v,open(p+'.t','w',encoding='utf-8'),ensure_ascii=False,default=lambda x:x.item() if hasattr(x,'item') else str(x)); os.replace(p+'.t',p)
D=None
def dados(seq=False):
    global D
    if D is None or (seq and not hasattr(D,'S')): D=Dados(seq=seq,estado=False)
    return D
PR_=np.array([0,0]+[int(all(p%q for q in range(2,int(p**.5)+1))) for p in range(2,4000)],float)
AT={'reta':lambda x:x,'relu':lambda x:np.maximum(x,0),'tanh':np.tanh,'seno':lambda x:np.sin(1.5*x),'sino':lambda x:np.exp(-x*x),'degrau':lambda x:(x>0)*1.,'modulo':np.abs,'quadrado':lambda x:x*x,'tangente':lambda x:np.tan(np.clip(x,-1.45,1.45)),'quebrado':lambda x:x-np.floor(x),'vale':lambda x:(1-x*x)*np.exp(-x*x/2),'swish':lambda x:x/(1+np.exp(-np.clip(x,-30,30))),'log':lambda x:np.sign(x)*np.log1p(np.abs(x)),'primo':lambda x:PR_[np.minimum(3999,np.round(6*np.abs(x)).astype(int))]}
# ---------- a) um neuronio por caracteristica
def t_neuronio(j):
    d=dados(); x=d.X[:,j]; P=d.partes(); W=(.5,1.,2.,4.); Bs=(-2,-1.2,-.6,0,.6,1.2,2); S={}
    def g(h): z=h.reshape(-1,Q); return ((z[:,:1]>z[:,1:])+.5*(z[:,:1]==z[:,1:])).mean(1)
    for a,f in AT.items():
        for w in((1.,) if a in('reta',) else W):
            for b in((0,) if a=='reta' else Bs):
                if a in('modulo','quadrado','log') and w!=1.: continue
                S[(a,w,b)]=g(f(w*x+b))
    m=np.array([[v[d.fd==k].mean() for k in range(4)] for v in S.values()]); K=list(S); o={}
    for a in AT:
        i=[q for q,k in enumerate(K) if k[0]==a]; t=[]; e=None
        for k in range(4): tr=[q for q in range(4) if q!=k]; z=m[i][:,tr].mean(1)-.5; e=i[int(np.abs(z).argmax())]; t.append(.5+np.sign(m[e][tr].mean()-.5)*(m[e][k]-.5))
        o[a]=(float(np.mean(t)),float(np.min(t)))
    b=max(o,key=lambda a:o[a][0]); return dict(n=d.nomes[j],g=str(d.gr[j]),reta=o['reta'][0],melhor=b,acerto=o[b][0],pior_parte=o[b][1],todos={a:round(v[0],4) for a,v in o.items()})
# ---------- contas rapidas
def ridge(C,y,l): G=C.T@C; G[np.diag_indices(len(G))]+=l; return np.linalg.solve(G,C.T@y)
def logit_mesa(X,ng,l=1.,it=60,w=None):   # escolha 1 entre 6 (logit condicional), L-BFGS
    from scipy.optimize import minimize; n=X.shape[1]
    def f(b): s=(X@b).reshape(ng,Q); s=s-s.max(1,keepdims=True); e=np.exp(s); p=e/e.sum(1,keepdims=True); L=-(np.log(p[:,0]+1e-12)).sum()+.5*l*(b@b); r=p.copy(); r[:,0]-=1; return L,(X.T@r.ravel().astype(X.dtype))+l*b
    r=minimize(f,np.zeros(n,X.dtype) if w is None else w,jac=True,method='L-BFGS-B',options=dict(maxiter=it)); return r.x.astype(np.float32)
# ---------- b) pares nao obvios: o que sobra depois da soma de tudo
OPS={'vezes':lambda a,b:a*b,'o maior dos dois':np.maximum,'o menor dos dois':np.minimum,'distancia entre eles':lambda a,b:np.abs(a-b),'sinais diferentes':lambda a,b:(np.sign(a)!=np.sign(b))*1.,'so quando o 2o e alto':lambda a,b:a*(b>.5),'so quando o 2o e baixo':lambda a,b:a*(b<-.5),'dividido':lambda a,b:a/np.sqrt(1+b*b)}
def t_pares(a):
    op,i0,i1=a; d=dados(); r=residuo(); f=OPS[op]; out=[]
    for i in range(i0,i1):
        b=d.X; Z=f(b[:,i:i+1],b) if op!='vezes' else b*b[:,i:i+1]; M=Z.reshape(d.ng,Q,-1); Z=(M-M.mean(1,keepdims=True)).reshape(d.ng*Q,-1); c=np.stack([Z[d.linhas(d.fd==k)].T@r[d.linhas(d.fd==k)] for k in range(4)]); v=np.sqrt((Z**2).reshape(d.ng,Q,-1).sum(1).T@(r.reshape(d.ng,Q)**2).mean(1)+1e-9); z=c.sum(0)/v; mesmo=(np.sign(c)==np.sign(z)[None]).all(0)
        for j in np.where((np.abs(z)>4.2)&mesmo)[0]:
            if j!=i or op!='vezes': out.append((float(z[j]),op,d.nomes[i],d.nomes[j],str(d.gr[i]),str(d.gr[j]),i,int(j)))
    return out
_r=None
def residuo():
    global _r
    if _r is None: d=dados(); y=d.y-1/Q; s=np.zeros(len(y),np.float32); [s.__setitem__(d.linhas(va),d.C[d.linhas(va)]@ridge(d.C[d.linhas(tr)],y[d.linhas(tr)],300.)) for tr,va in d.partes()]; _r=(y-s).astype(np.float32); m=_r.reshape(-1,Q); _r=(m-m.mean(1,keepdims=True)).ravel()
    return _r
# ---------- c) todas as combinacoes de grupos
def t_combos(a):
    d=dados(); y=d.y-1/Q; G=[(d.C[d.linhas(d.fd==k)].T@d.C[d.linhas(d.fd==k)],d.C[d.linhas(d.fd==k)].T@y[d.linhas(d.fd==k)]) for k in range(4)]; out=[]
    for m in range(a[0],a[1]):
        if m==0: continue
        gs=[g for q,g in enumerate(d.grupos) if m>>q&1]; i=np.where(np.isin(d.gr,gs))[0]; r=[]
        for k in range(4): A=sum(G[q][0] for q in range(4) if q!=k)[np.ix_(i,i)].copy(); A[np.diag_indices(len(i))]+=300; w=np.linalg.solve(A,sum(G[q][1] for q in range(4) if q!=k)[i]); r.append(par(d.C[d.linhas(d.fd==k)][:,i]@w))
        out.append((float(np.mean(r)),float(np.min(r)),gs))
    return out
# ---------- d) disputa: todo tipo de conta, com tudo e com cada grupo sozinho
def modelos():
    import lightgbm as lgb
    P=dict(verbose=-1,num_threads=1,learning_rate=.04,num_leaves=15,min_data_in_leaf=60,feature_fraction=.3,bagging_fraction=.8,bagging_freq=1,lambda_l2=10)
    def bic(X,C): return np.hstack([X,C])
    def rff(C,n,g,s): r=np.random.default_rng(s); W=r.normal(size=(C.shape[1],n)).astype(np.float32)*np.sqrt(2*g/C.shape[1]); b=r.uniform(0,2*np.pi,n).astype(np.float32); return lambda Z:np.cos(Z@W+b)*np.sqrt(2/n)
    def m_ridge(d,a,b,i): w=ridge(d.C[a][:,i],d.y[a]-1/Q,300.); return d.C[b][:,i]@w
    def m_logit(d,a,b,i): w=logit_mesa(d.X[a][:,i],len(a)//Q,30.); return d.X[b][:,i]@w
    def m_curvas(d,a,b,i):
        q=[np.unique(np.quantile(d.X[a][:,j],[.1,.3,.5,.7,.9])) for j in i]; f=lambda Z:np.hstack([np.maximum(Z[:,k:k+1]-t[None],0)/1. for k,t in enumerate(q)]+[Z]).astype(np.float32); A=f(d.X[a][:,i]); m,s=A.mean(0),A.std(0)+1e-6; w=logit_mesa((A-m)/s,len(a)//Q,120.,40); return ((f(d.X[b][:,i])-m)/s)@w
    def m_nb(d,a,b,i): y=d.y[a]>0; X=d.C[a][:,i]; m1,m0=X[y].mean(0),X[~y].mean(0); s=X.var(0)+.05; return d.C[b][:,i]@((m1-m0)/s)
    def m_lda(d,a,b,i): X=d.C[a][:,i]; y=d.y[a]>0; S=X.T@X/len(X); S=.7*S+.3*np.eye(len(i))*np.trace(S)/len(i); return d.C[b][:,i]@np.linalg.solve(S,X[y].mean(0)-X[~y].mean(0))
    def m_knn(d,a,b,i):
        X,Z=d.C[a][:,i],d.C[b][:,i]; u,s,v=np.linalg.svd(X[::7],full_matrices=False); v=v[:min(24,len(i))].T; X,Z=X@v,Z@v; o=[]
        for k in range(0,len(Z),1000): D2=(X**2).sum(1)[None]-2*Z[k:k+1000]@X.T; t=np.argpartition(D2,150,1)[:,:150]; o.append(d.y[a][t].mean(1))
        return np.concatenate(o)
    def m_svm(d,a,b,i):
        from sklearn.svm import SVC; r=np.random.default_rng(0); g=r.permutation(len(a)//Q)[:1700]; s=a[(g[:,None]*Q+np.arange(Q)[None]).ravel()]; m=SVC(C=1.,gamma=.5/len(i),class_weight='balanced',cache_size=800).fit(d.C[s][:,i],d.y[s]); return m.decision_function(d.C[b][:,i])
    def m_rff(d,a,b,i): f=rff(d.C[:,i],1200,.35,0); w=ridge(f(d.C[a][:,i]),d.y[a]-1/Q,3.); return f(d.C[b][:,i])@w
    def m_arv(d,a,b,i): from sklearn.tree import DecisionTreeClassifier as T; return T(max_depth=6,min_samples_leaf=150,class_weight='balanced').fit(bic(d.X[a][:,i],d.C[a][:,i]),d.y[a]).predict_proba(bic(d.X[b][:,i],d.C[b][:,i]))[:,1]
    def m_flor(T): 
        def f(d,a,b,i): return T(200,min_samples_leaf=20,max_features=.15,n_jobs=1,random_state=0).fit(bic(d.X[a][:,i],d.C[a][:,i]),d.y[a]).predict_proba(bic(d.X[b][:,i],d.C[b][:,i]))[:,1]
        return f
    def m_lgb(ob,n=350): 
        def f(d,a,b,i):
            X,Z=bic(d.X[a][:,i],d.C[a][:,i]),bic(d.X[b][:,i],d.C[b][:,i]); kw=dict(group=np.full(len(a)//Q,Q)) if ob!='binary' else {}
            return lgb.train(dict(P,objective=ob),lgb.Dataset(X,d.y[a],**kw),n).predict(Z)
        return f
    def m_xgb(d,a,b,i):
        import xgboost as xgb; A=xgb.DMatrix(bic(d.X[a][:,i],d.C[a][:,i]),d.y[a]); A.set_group(np.full(len(a)//Q,Q)); return xgb.train(dict(objective='rank:pairwise',eta=.05,max_depth=4,subsample=.8,colsample_bytree=.3,min_child_weight=20,reg_lambda=10,nthread=1),A,300).predict(xgb.DMatrix(bic(d.X[b][:,i],d.C[b][:,i])))
    def m_cat(d,a,b,i):
        import catboost as cb; p=cb.Pool(bic(d.X[a][:,i],d.C[a][:,i]),d.y[a],group_id=np.repeat(np.arange(len(a)//Q),Q)); return cb.CatBoost(dict(loss_function='QuerySoftMax',iterations=400,learning_rate=.05,depth=5,l2_leaf_reg=10,rsm=.3,thread_count=1,verbose=0,allow_writing_files=False)).fit(p).predict(bic(d.X[b][:,i],d.C[b][:,i]))
    from sklearn.ensemble import RandomForestClassifier as RF,ExtraTreesClassifier as ET
    return {'regressao linear':m_ridge,'regressao logistica (escolha entre 6)':m_logit,'logistica com curvas':m_curvas,'Naive Bayes':m_nb,'LDA':m_lda,'KNN':m_knn,'SVM (nucleo RBF)':m_svm,'nucleo por ondas aleatorias':m_rff,'arvore de decisao':m_arv,'Random Forest':m_flor(RF),'Extra Trees':m_flor(ET),'LightGBM':m_lgb('binary'),'LightGBM que ordena':m_lgb('lambdarank'),'LightGBM que ordena (xendcg)':m_lgb('rank_xendcg'),'XGBoost que ordena':m_xgb,'CatBoost que escolhe':m_cat}
def t_disputa(a):
    nome,g=a; d=dados(); i=np.arange(d.F) if g=='tudo' else np.where(d.gr==g)[0]; o=np.zeros(len(d.y),np.float32); t=time.time()
    for tr,va in d.partes(): b=d.linhas(va); s=np.asarray(modelos()[nome](d,d.linhas(tr),b,i),float); o[b]=(s-s.mean())/(s.std()+1e-9)
    np.save(os.path.join(OOF,f'{nome}__{g}.npy'.replace(' ','_').replace('/','_')),o); return dict(conta=nome,grupo=g,acerto=par(o),partes=[par(o[d.linhas(va)]) for _,va in d.partes()],topo=topo(o),seg=round(time.time()-t))
# ---------- e) quais respostas ajudam na saida
def t_saida(j):
    import lightgbm as lgb; d=dados(); y=d.out[:,j]; o=np.zeros(len(y),np.float32); P=dict(verbose=-1,num_threads=1,learning_rate=.05,num_leaves=15,min_data_in_leaf=60,feature_fraction=.3,bagging_fraction=.8,bagging_freq=1,lambda_l2=10,objective='huber' if d.out_n[j]!='3x ou mais' else 'binary')
    for tr,va in d.partes(): a,b=d.linhas(tr),d.linhas(va); k=np.isfinite(y[a]); o[b]=lgb.train(P,lgb.Dataset(np.hstack([d.X[a],d.C[a]])[k],y[a][k]),300).predict(np.hstack([d.X[b],d.C[b]]))
    np.save(os.path.join(OOF,f'saida_{j}.npy'),o); return dict(saida=d.out_n[j],acerto=par(o))
def combos_saida(d):
    S=[np.load(os.path.join(OOF,f'saida_{j}.npy')) for j in range(len(d.out_n))]; b=np.load(os.path.join(OOF,'LightGBM_que_ordena__tudo.npy')); X=np.column_stack([b]+S); M=X.reshape(d.ng,Q,-1); X=(M-M.mean(1,keepdims=True)).reshape(-1,X.shape[1]); X/=X.std(0); y=d.y-1/Q; out=[]
    for m in range(1,1<<X.shape[1]):
        i=[q for q in range(X.shape[1]) if m>>q&1]; o=np.zeros(len(y)); [o.__setitem__(d.linhas(va),X[d.linhas(va)][:,i]@ridge(X[d.linhas(tr)][:,i],y[d.linhas(tr)],10.)) for tr,va in d.partes()]; out.append((par(o),['estouro']*(m&1)+[d.out_n[q-1] for q in i if q>0]))
    return sorted(out,key=lambda t:-t[0])
# ---------- h) formulas
def t_formula(a):
    fam,sem,seg,top=a; import estouro_formula as EF; d=dados(); r=np.random.default_rng(sem); tr=np.where(d.fd!=3)[0]; g=r.permutation(tr)[:1800]; i=(g[:,None]*Q+np.arange(Q)[None]).ravel(); X=d.X[i][:,top].T.copy(); L,n=EF.busca(X,len(g),Q,d.fd[g],[d.nomes[t] for t in top],fam,seg,sem); o=[]
    for f in L[:6]: s=EF.aplica(f,d.X[:,top].T); s=s*np.sign(par(s[d.linhas(d.fd!=3)])-.5); o.append(dict(familia=fam,no_treino=par(s[d.linhas(d.fd!=3)]),fora=par(s[d.linhas(d.fd==3)]),tamanho=f[1],formula=f[5],bruto=[f[1],f[2],[int(top[q]) for q in f[3]],f[4]]))
    return dict(n=n,L=o)
def prepara(n):
    if ALVO in KUAI: import seguir_base as SB; SB.monta(ALVO,n)
    else: tudo(n)
def pool(n):
    import multiprocessing as mp; return mp.get_context('spawn' if os.name=='nt' else 'fork').Pool(n)
def corre(f,T,n,nome,lim=None):
    t0=time.time(); o=[]
    if n<=1:
        for k,t in enumerate(T):
            try: o.append(f(t))
            except Exception as e: diz('erro',nome,str(t)[:60],repr(e)[:120])
            if lim and time.time()-t0>lim: break
    else:
        with pool(n) as p:
            for k,x in enumerate(p.imap_unordered(_seguro,[(f.__name__,t) for t in T])):
                if x is not None: o.append(x)
                if lim and time.time()-t0>lim: p.terminate(); break
    diz(nome,len(o),'de',len(T),'em',round(time.time()-t0),'s'); return o
def _seguro(a):
    try: return globals()[a[0]](a[1])
    except Exception as e: print('erro',a[0],str(a[1])[:70],repr(e)[:140],flush=True); return None
def etapas(n,minutos,so=None):
    import multiprocessing; ini=time.time(); d=dados(); quer=lambda e:(so is None or e in so) and e not in le(); diz('mesas',d.ng,'caracteristicas',d.F,'canais',len(set(d.canal))); grava('base',dict(mesas=d.ng,caracteristicas=d.F,canais=len(set(d.canal.tolist())),grupos={g:int((d.gr==g).sum()) for g in d.grupos}))
    if quer('neuronios'): r=corre(t_neuronio,list(range(d.F)),n,'neuronio por caracteristica'); grava('neuronios',sorted(r,key=lambda x:-x['acerto']))
    if quer('combos'): m=1<<len(d.grupos); s=max(8,m//(n*6)); r=sum(corre(t_combos,[(k,min(m,k+s)) for k in range(0,m,s)],n,'combinacoes de grupos'),[]); r.sort(key=lambda t:-t[0]); grava('combos',dict(total=len(r),melhores=r[:40],sozinhos=[t for t in r if len(t[2])==1],sem_um=[t for t in r if len(t[2])==len(d.grupos)-1],tudo=[t for t in r if len(t[2])==len(d.grupos)]))
    if quer('pares'): r=sum(corre(t_pares,[(o,k,min(d.F,k+20)) for o in OPS for k in range(0,d.F,20)],n,'pares nao obvios'),[]); r.sort(key=lambda t:-abs(t[0])); grava('pares',dict(testados=len(OPS)*d.F**2,passaram=len(r),melhores=r[:150]))
    if quer('disputa'):
        rapida=os.environ.get('DISPUTA')=='rapida'; lentas=('Random Forest','Extra Trees','SVM (nucleo RBF)','KNN','arvore de decisao'); T=[(m,'tudo') for m in modelos() if not(rapida and m in lentas)]+[(m,g) for g in d.grupos for m in modelos() if m not in('SVM (nucleo RBF)','LightGBM que ordena (xendcg)') and not(rapida and m in lentas+('LightGBM que ordena','XGBoost que ordena'))]; T.sort(key=lambda t:t[1]!='tudo'); r=corre(t_disputa,T,n,'disputa de modelos'); grava('disputa',sorted(r,key=lambda x:-x['acerto']))
    if quer('saidas'): r=corre(t_saida,list(range(len(d.out_n))),n,'respostas na saida'); c=combos_saida(d); grava('saidas',dict(sozinhas=r,combinacoes=len(c),melhores=c[:25],so_estouro=[t for t in c if t[1]==['estouro']]))
    if quer('formulas'):
        import estouro_formula as EF; ne=le()['neuronios']; o=[]; c=collections.Counter()
        for x in ne:
            if c[x['g']]<14: c[x['g']]+=1; o.append(d.nomes.index(x['n']))
        top=np.array(o[:110]); seg=max(40,min(900,(minutos*60-(time.time()-ini))/3/max(1,len(EF.FAM)*2/n))); r=corre(t_formula,[(f,s,seg,top) for s in range(2) for f in EF.FAM],n,'formulas'); L=sorted(sum([x['L'] for x in r],[]),key=lambda x:-min(x['no_treino'],x['fora'])); grava('formulas',dict(testadas=int(sum(x['n'] for x in r)),melhores=L[:40]))
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--minutos',type=float,default=240); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); a.add_argument('--so',default=None); g=a.parse_args(); prepara(g.processos); etapas(g.processos,g.minutos,g.so.split(',') if g.so else None); diz('PRONTO',RES)
