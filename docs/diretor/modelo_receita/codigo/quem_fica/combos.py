# todas as 255 combinacoes de caracteristicas x 3 tipos de conta; escolha na validacao, numero final no teste
import sys,json,itertools,warnings,time; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from disputa import *
v,y,te,c,f,w,G,pc,pf,pad=monta(); gs=list(G); tr=np.where(~te)[0]; ts=np.where(te)[0]; r=np.random.default_rng(1); r.shuffle(tr); va,t2=tr[:len(tr)//4],tr[len(tr)//4:]; yf=y.astype(float); PL2=dict(PL,num_threads=1); R=[]; b=np.r_[va,ts]; nv=len(va)
M={'linear':lambda X:Ridge(100).fit(X[t2],yf[t2]).predict(X[b]),'arvores':lambda X:lgb.train(PL2,lgb.Dataset(X[t2],yf[t2]),180).predict(X[b]),'SVM':lambda X:SVR(C=.5,gamma=.35/X.shape[1],epsilon=.2).fit(X[t2],yf[t2]).predict(X[b])}
t0=time.time()
for k in range(1,9):
    for s in itertools.combinations(gs,k):
        X=np.hstack([G[g] for g in s])
        for m,fn in M.items(): p=fn(X); R.append((s,m,*med(p[:nv],y[va]),*med(p[nv:],y[ts])))
    print(k,round(time.time()-t0),flush=True)
json.dump(R,open('/tmp/ml/sai2/combos.json','w')); R.sort(key=lambda r:-r[2]); print('contas testadas',len(R)); [print(f'{r_[1]:9s} valid {r_[2]:.3f} TESTE {r_[4]:.3f} acerta {r_[5]:.3f} | {" + ".join(r_[0])}') for r_ in R[:8]]
for n in range(1,9): q=[x for x in R if len(x[0])==n]; print(n,'caracteristicas: melhor TESTE pela validacao',q[0][4],q[0][5],q[0][1],'+'.join(q[0][0]))
D={(x[0],x[1]):(x[2]+x[4])/2 for x in R}; print('quanto cada uma acrescenta em media:'); [print(f'   {g:11s}',' '.join(f'{m} {np.mean([D[s,m]-D[tuple(z for z in s if z!=g),m] for s,mm in D if mm==m and g in s and len(s)>1]):+.3f}' for m in M)) for g in gs]
