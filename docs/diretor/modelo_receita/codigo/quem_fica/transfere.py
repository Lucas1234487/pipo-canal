# base publica (decorada + reforco) -> reforco com os NOSSOS videos, em ordem de tempo
import sys; sys.argv=['x','nada']; sys.path.insert(0,'/tmp/ml/run')
from rl import *
from emb import embute
v=pd.read_pickle('/tmp/ml/nossos_v.pkl') if os.path.exists('/tmp/ml/nossos_v.pkl') else None
q=v; sv=TruncatedSVD(48,random_state=0).fit(E[~novo]); base=sv.transform(E); mu,sd=base.mean(0),base.std(0)+1e-6
Et=np.clip((sv.transform(embute(q.titulo.astype(str).tolist()))-mu)/sd,-4,4)
def zz(B,O): return np.clip((O-np.nanmean(B,0))/(np.nanstd(B,0)+1e-6),-4,4)
dur=lambda s:np.stack([s,np.log(s.clip(lower=1))],1); ho=np.hstack([ciclo(q.t.dt.hour.values,24),ciclo(q.dia.values,7),zz(np.log1p(d.intervalo_h.fillna(24)).values[:,None],np.log1p(q.ant_h.fillna(12).clip(0,400)).values[:,None])])
ot=np.zeros((len(q),topo.shape[1])); ot[:,list(pd.get_dummies(d.topics).columns).index('Science / Education')]=1
Xo=np.hstack([ho,zz(dur(d.duration),dur(q.durs)),Et,ot]).astype(np.float32); gs=['horario','duracao','sentido_titulo']; cols=cols_de(gs); assert Xo.shape[1]==len(cols)
alvo={'views':q.lv.values,'curtidas_por_view':np.log10(q.curt_v.values)}
def pos(P,act,a,X,y,semente,passos=60):   # reforco: escolhe 1 entre 4 dos nossos ja publicados
    rng=np.random.default_rng(semente); op=optax.adamw(3e-4,weight_decay=.05); S=op.init(P); X=jnp.asarray(X); y=jnp.asarray((y-y.mean())/y.std(),jnp.float32)
    def L(P,I,k): s=rede(P,X[I].reshape(-1,X.shape[1]),act,k,.3)[:,a].reshape(I.shape); lp=jax.nn.log_softmax(s,1); p=jnp.exp(lp); ac=jax.random.categorical(k,s,axis=1)[:,None]; R=jnp.take_along_axis(y[I],ac,1)[:,0]-y[I].mean(1); return -(jnp.take_along_axis(lp,ac,1)[:,0]*R).mean()+.1*(p*lp).sum(1).mean()
    g=jax.jit(lambda P,S,I,k:(lambda gr:(lambda u:(optax.apply_updates(P,u[0]),u[1]))(op.update(gr,S,P)))(jax.grad(L)(P,I,k)))
    for e in range(passos): I=np.stack([rng.choice(len(y),4,replace=False) for _ in range(64)]); P,S=g(P,S,jnp.asarray(I),jax.random.PRNGKey(e))
    return P
todos=np.where(~novo)[0]
for act in('relu','seno'):
    for nome,(b,r) in {'publico + nossos':(10,12),'so nossos':(0,0)}.items():
        Z={a:[] for a in alvo}
        for s in range(3):
            P,_,_=treina(cols,act,todos,b,r,larg=(96,96),seed=s)
            for a,y in alvo.items():
                i=AL.index(a); p0=np.asarray(rede(P,jnp.asarray(Xo),act))[:,i]; p=np.full(len(y),np.nan)
                for c in range(25,len(y),8): p[c:c+8]=np.asarray(rede(pos(P,act,i,Xo[:c],y[:c],s,60 if b else 300),jnp.asarray(Xo[c:c+8]),act))[:,i]
                k=~np.isnan(p); Z[a].append((spearmanr(p0[k],y[k])[0],spearmanr(p[k],y[k])[0]))
        for a in Z: print(act,nome,a,'antes do nosso reforco',np.round(np.mean([x[0] for x in Z[a]]),2),'depois',np.round(np.mean([x[1] for x in Z[a]]),2),flush=True)
