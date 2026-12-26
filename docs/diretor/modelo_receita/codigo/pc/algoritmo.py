"""Como o algoritmo reage: com os contadores dia a dia de cada video (TikTok), mede quanto cada sinal dos primeiros dias (curtida, comentario, envio, salvo, ritmo) muda as views que ainda vao vir.
Ideia do Lucas (26/12, 12h06): descobrir a equacao do algoritmo e usar como alvo das outras contas. Uso: python algoritmo.py"""
import os; os.environ['ALVO']='estouro'
from estouro_dados import *
import warnings; warnings.filterwarnings('ignore')
SI=('curtida','comentario','envio','salvo')
def sinais(i,d,B,M4=None):
    """o que o app ja sabe do video no fim do dia d"""
    V=np.maximum(np.asarray(B.P[i,d]),0).astype(float); O=[]
    for M in (B.L,B.C,B.S,B.K): x=np.minimum(np.maximum(np.asarray(M[i,d]),0).astype(float),V+1); r=x.sum()/V.sum(); O.append(np.log((x+r*150)/(V+150)))      # taxa por view, puxada para a media quando ha pouca view
    return V,np.column_stack(O)
def monta(i,d,B,A,e):
    V,S=sinais(i,d,B); ant=np.maximum(np.asarray(B.P[i,d-1]),0).astype(float) if d>0 else np.zeros(len(i)); b=A['b'][i]; X=dict(zip(SI,S.T)); X['views ate aqui']=np.log(V+20); X['ritmo de hoje']=np.log((V-ant+10)/(V+20)) if d>0 else np.zeros(len(i)); X['costume do canal']=np.log(b+20); X['seguidores']=np.log(np.nan_to_num(A['f0'][i])+50); X['duracao']=np.log(np.clip(np.nan_to_num(np.asarray(B.du[i],float)),3,600)); return V,X
if __name__=='__main__':
    import lightgbm as lgb,estouro_busca as EB; B=Base(); A=np.load(cam('alvo.npz')); i=np.where(A['sel']&(A['fold']<4))[0]; c=B.can[i]; fd=A['fold'][i]; e=None; R={}
    for d in(0,1,2,4,7):
        V,X=monta(i,d,B,A,e); F=np.maximum(np.asarray(B.P[i,30]),0).astype(float); ok=(V>=30)&(F>=V); y=np.log((F-V+15)/(V+15)); no=[n for n in X if not(n=='ritmo de hoje' and d==0)]; Z=np.column_stack([X[n] for n in no]); tr,te=ok&(fd<3),ok&(fd==3)
        def dentro(M,q): _,u=np.unique(c[q],return_inverse=True); m=np.stack([np.bincount(u,M[q][:,j])/np.bincount(u) for j in range(M.shape[1])],1); return M[q]-m[u]
        W=np.column_stack([Z,y]); a,t=dentro(W,tr),dentro(W,te); s=a[:,:-1].std(0); C=a[:,:-1]/s; b=np.linalg.solve(C.T@C+1e-3*np.eye(len(s)),C.T@a[:,-1]); r2=1-((t[:,-1]-t[:,:-1]/s@b)**2).sum()/(t[:,-1]**2).sum(); el=b/s; dup={n:float(2**v) for n,v in zip(no,el)}
        so=[j for j,n in enumerate(no) if n not in SI]; C2=C[:,so]; b2=np.linalg.solve(C2.T@C2+1e-3*np.eye(len(so)),C2.T@a[:,-1]); r2s=1-((t[:,-1]-(t[:,:-1]/s)[:,so]@b2)**2).sum()/(t[:,-1]**2).sum()
        P=dict(verbose=-1,num_threads=int(os.environ.get('OMP_NUM_THREADS','2')),learning_rate=.06,num_leaves=31,min_data_in_leaf=200,feature_fraction=.8,lambda_l2=5); m=lgb.train(P,lgb.Dataset(Z[tr],y[tr]),250); p=m.predict(Z[te]); yy=y[te]; r2g=1-((yy-p)**2).sum()/((yy-yy.mean())**2).sum(); m0=lgb.train(P,lgb.Dataset(Z[tr][:,so],y[tr]),250); r2g0=1-((yy-m0.predict(Z[te][:,so]))**2).sum()/((yy-yy.mean())**2).sum()
        # chance de ainda explodir: de quem esta perto do costume no dia d, quem passa de 10x
        q=te&(V<3*A['b'][i]); est=(F[q]>=10*A['b'][i][q]); f=np.zeros(len(i)); f[te]=p; au=lambda s,y:(lambda r:(r[y].sum()-y.sum()*(y.sum()+1)/2)/(y.sum()*(~y).sum()))(np.argsort(np.argsort(s))+1.)
        R[f'dia {d}']=dict(videos=int(tr.sum()),dobrar={k:round(v,3) for k,v in dup.items()},explica_dentro_do_canal=round(float(r2),3),sem_os_sinais=round(float(r2s),3),arvores=round(float(r2g),3),arvores_sem_sinais=round(float(r2g0),3),auc_ainda_explode=round(float(au(f[q],est)),3),explosoes=int(est.sum()))
        print(f'dia {d}: videos {tr.sum()} | dobrar o sinal multiplica as views que ainda vem por:',{k:round(v,2) for k,v in dup.items()},f'| explica {r2:.3f} (sem os sinais {r2s:.3f}) | arvores {r2g:.3f} (sem {r2g0:.3f}) | acha quem ainda vai explodir: AUC {R[f"dia {d}"]["auc_ainda_explode"]} ({est.sum()})',flush=True)
    EB.grava('algoritmo_dias',R)
