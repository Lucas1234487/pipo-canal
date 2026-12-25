# base sobreajustada -> reforco que afrouxa. MLP relu x seno. Uma rede por conjunto de grupos (2^n-1).
import os; os.environ['XLA_FLAGS']='--xla_cpu_multi_thread_eigen=true'
import numpy as np,pandas as pd,jax,jax.numpy as jnp,optax,itertools,json,sys,time
from sklearn.decomposition import TruncatedSVD
from scipy.stats import spearmanr
d=pd.read_pickle('/tmp/ml/pronto.pkl'); E=np.load('/tmp/ml/emb_titulo.npy').astype(np.float32)[d.i.values]
corte=pd.Timestamp('2026-01-01',tz='UTC'); novo=(d.t>=corte).values
v=d.views.clip(lower=1)
def rel(s):   # contra a mediana dos vizinhos do mesmo canal
    m=s.groupby(d.channel_id).transform(lambda x:x.rolling(31,center=True,min_periods=10).median()); return (s-m)
A={'views':d.y,'curtidas_por_view':rel(np.log10((d.likes.fillna(0)+1)/(v+20))),'comentarios_por_view':rel(np.log10((d.comments.fillna(0)+1)/(v+200)))}
AL=list(A); Y=np.stack([np.clip(np.nan_to_num(A[a].values),-1.5,1.5) for a in AL],1).astype(np.float32); SD=Y.std(0); Y/=SD
def ciclo(x,p): x=np.nan_to_num(x.astype(np.float32)); return np.stack([np.sin(2*np.pi*x/p),np.cos(2*np.pi*x/p)],1)
def z(X): X=np.asarray(X,np.float32); m=np.isnan(X); X=np.where(m,np.nanmedian(X,0),X); return np.clip((X-X.mean(0))/(X.std(0)+1e-6),-4,4)
h=[c for c in d if c.startswith(('hook_','emotion_'))]; tf=[c for c in d if c.startswith('title_') and c!='title_thumbnail_consistency']
G={'horario':np.hstack([ciclo(d.hora.values,24),ciclo(d.dia.values,7),z(np.log1p(d.intervalo_h.fillna(24)).values[:,None])]),
 'duracao':z(np.stack([d.duration,np.log(d.duration.clip(lower=1))],1)),
 'forma_titulo':z(d[tf].values),'gancho_emocao':z(d[h].values),
 'sentido_titulo':z(TruncatedSVD(48,random_state=0).fit(E[~novo]).transform(E)),
 'fala':z(d[['has_transcript','speech_rate_wpm']].values),
 'imagem':z(d[['mean_frame_diff','max_frame_diff','mean_flow','max_flow','mean_entropy','std_entropy','mean_brightness','color_variance','text_presence_ratio','person_presence_ratio','mean_person_count']].values),
 'capa':z(d[['thumb_has_text','thumb_text_ratio','thumb_mean_brightness','thumb_mean_saturation','thumb_visual_complexity','thumb_face_count','title_thumbnail_consistency']].values)}
N=list(G); X=np.hstack([G[g] for g in N]).astype(np.float32); D=np.concatenate([np.full(G[g].shape[1],i) for i,g in enumerate(N)])
ch=d.channel_id.astype('category').cat.codes.values; topo=pd.get_dummies(d.topics).values.astype(np.float32); X=np.hstack([X,topo]); D=np.concatenate([D,np.full(topo.shape[1],-1)])
def init(k,act,ns):
    P=[]
    for i,(a,b) in enumerate(zip(ns[:-1],ns[1:])):
        k,q=jax.random.split(k); u=jax.random.uniform(q,(a,b),minval=-1,maxval=1)
        W=u*(1/a if i==0 else np.sqrt(6/a)/W0) if act=='seno' else u*np.sqrt(6/a); P.append((W,jnp.zeros(b)))
    return P
W0=6.
def rede(P,x,act,k=None,q=0.):
    for i,(W,b) in enumerate(P[:-1]):
        x=x@W+b; x=jnp.sin((W0 if i==0 else 1.*W0)*x) if act=='seno' else jax.nn.relu(x)
        if q and k is not None: k,s=jax.random.split(k); x=x*jax.random.bernoulli(s,1-q,x.shape)/(1-q)
    W,b=P[-1]; return x@W+b
def mede(p,ix,a,sem=0):
    y=Y[ix,a]; c=ch[ix]; r=[];gn=[]; rng=np.random.default_rng(sem)
    for k in np.unique(c):
        m=c==k
        if m.sum()<20: continue
        pp,yy=p[m],y[m]; r.append(np.nan_to_num(spearmanr(pp,yy)[0])); s=rng.integers(0,m.sum(),(300,3)); gn.append((yy[s][np.arange(300),pp[s].argmax(1)]-yy[s].mean(1)).mean()*SD[a])
    r=np.array(r);gn=np.array(gn); b=np.array([gn[np.random.default_rng(j).integers(0,len(gn),len(gn))].mean() for j in range(400)]); f=lambda u:round(float(100*(10**u-1)),1)
    return dict(rho=round(float(r.mean()),3),pos=round(float((r>0).mean()),2),ganho=f(gn.mean()),lo=f(np.percentile(b,2.5)),hi=f(np.percentile(b,97.5)))
def treina(cols,act,tr,ep_base,ep_rl,larg=(128,128),seed=0,avalia=None,K=8,reforco=True,lr=1e-3,alvos=(0,1,2)):
    ma=jnp.asarray([float(i in alvos)*3/len(alvos) for i in range(3)])
    Xi=jnp.asarray(X[:,cols]); Yj=jnp.asarray(Y); P=init(jax.random.PRNGKey(seed),act,(len(cols),*larg,3)); rng=np.random.default_rng(seed); H=[]
    # 1) base: regressao sem freio nenhum, para decorar
    op=optax.adam(lr); S=op.init(P); bs=512
    def L1(P,x,y): return jnp.mean((rede(P,x,act)-y)**2*ma)
    @jax.jit
    def ep1(P,S,I):
        def f(c,i): P,S=c; l,g=jax.value_and_grad(L1)(P,Xi[i],Yj[i]); u,S=op.update(g,S); return (optax.apply_updates(P,u),S),l
        (P,S),l=jax.lax.scan(f,(P,S),I); return P,S,l.mean()
    prev=jax.jit(lambda P,x:rede(P,x,act))
    for e in range(ep_base):
        I=rng.permutation(tr); I=I[:len(I)//bs*bs].reshape(-1,bs); P,S,l=ep1(P,S,jnp.asarray(I))
        if avalia: H.append(('base',e+1,float(l),avalia(np.asarray(prev(P,Xi)))))
    if reforco and ep_rl:
        # 2) reforco: cada rodada mostra K videos do mesmo canal; a politica escolhe, a recompensa e o que rendeu. Entropia, dropout e decaimento afrouxam.
        op2=optax.adamw(lr*.5,weight_decay=.05); S=op2.init(P); por=[tr[ch[tr]==c] for c in np.unique(ch[tr])]; por=[p for p in por if len(p)>=K]; w=np.array([min(len(p),400) for p in por],float); w/=w.sum()
        def L2(P,x,y,k,b):
            s=rede(P,x.reshape(-1,x.shape[-1]),act,k,.3).reshape(*x.shape[:2],3); lp=jax.nn.log_softmax(s,1); p=jnp.exp(lp); ac=jax.random.categorical(k,s,axis=1); r=jnp.take_along_axis(y,ac[:,None,:],1)[:,0]; R=r-y.mean(1)
            lg=jnp.take_along_axis(lp,ac[:,None,:],1)[:,0]; return -(lg*R*ma).mean()*3+b*((p*lp).sum(1)*ma).mean()*3
        @jax.jit
        def ep2(P,S,I,k,b):
            def f(c,j): P,S,k=c; k,q=jax.random.split(k); l,g=jax.value_and_grad(L2)(P,Xi[j],Yj[j],q,b); u,S=op2.update(g,S,P); return (optax.apply_updates(P,u),S,k),l
            (P,S,k),l=jax.lax.scan(f,(P,S,k),I); return P,S,l.mean()
        for e in range(ep_rl):
            nb=len(tr)//(64*K); c=rng.choice(len(por),(nb,64),p=w); I=np.stack([[rng.choice(por[j],K,replace=False) for j in l] for l in c]) if False else None
            off=np.cumsum([0]+[len(p) for p in por]); cat=np.concatenate(por); tam=np.array([len(p) for p in por]); I=cat[off[c][...,None]+(rng.random((nb,64,K))*tam[c][...,None]).astype(int)]
            P,S,l=ep2(P,S,jnp.asarray(I),jax.random.PRNGKey(1000*seed+e),.05+.1*e/max(1,ep_rl)); 
            if avalia: H.append(('reforco',e+1,float(l),avalia(np.asarray(prev(P,Xi)))))
    return P,np.asarray(prev(P,Xi)),H
rng=np.random.default_rng(7); C=rng.permutation(np.unique(ch)); nC=len(C); cT,cV,cR=C[:nC//4],C[nC//4:nC//2],C[nC//2:]   # teste, validacao, treino por canal
te=np.where(np.isin(ch,cT)&novo)[0]; va=np.where(np.isin(ch,cV)&novo)[0]; tr=np.where(np.isin(ch,cR)&~novo)[0]
def cols_de(gs): return np.where(np.isin(D,[N.index(g) for g in gs]+[-1]))[0]
if __name__=='__main__' and sys.argv[1]=='curva':
    print(len(tr),len(va),len(te),X.shape,{g:G[g].shape[1] for g in N})
    for act in('relu','seno'):
        t=time.time(); f=lambda p:[(mede(p[:,a][q],q,a)['rho']) for q in(tr[::7],va) for a in range(3)]
        _,_,H=treina(np.arange(X.shape[1]),act,tr,40,30,avalia=f)
        for h_ in H:
            if h_[1] in(1,2,3,5,10,20,30,40): print(act,h_[0],h_[1],round(h_[2],3),'treino',h_[3][:3],'valid',h_[3][3:],flush=True)
        print(time.time()-t)
