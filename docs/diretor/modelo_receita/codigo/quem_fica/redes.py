# redes pequenas em JAX: um tipo de neuronio para tudo, ou mistura aprendida por grupo ("cada caracteristica escolhe o seu neuronio"), com reforco no fim
import os; os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=false')
import numpy as np,jax,jax.numpy as jnp,optax,functools
ACT={'relu':jax.nn.relu,'seno':lambda x:jnp.sin(2.5*x),'tanh':jnp.tanh,'gauss':lambda x:jnp.exp(-x*x)*2-1,'gelu':jax.nn.gelu,'linear':lambda x:x}; AN=list(ACT); MIX=['relu','seno','tanh','gauss','linear']
def ativa(h,a): return ACT[a](h) if a!='mista' else None
def cria(k,dims,modo,larg,fus):   # dims: tamanho de cada grupo
    P={'g':[], 'a':jnp.zeros((len(dims),len(MIX)))}
    for d in dims: k,q=jax.random.split(k); P['g'].append((jax.random.normal(q,(d,larg))*np.sqrt(1.5/d),jnp.zeros(larg)))
    k,q=jax.random.split(k); P['f']=(jax.random.normal(q,(larg*len(dims),fus))*np.sqrt(1.5/(larg*len(dims))),jnp.zeros(fus)); k,q=jax.random.split(k); P['o']=(jax.random.normal(q,(fus,1))*.1,jnp.zeros(1)); return P
def passa(P,X,modo,k=None,q=0.):
    H=[]
    for i,(x,(W,b)) in enumerate(zip(X,P['g'])):
        h=x@W+b
        if modo[i]=='mista': w=jax.nn.softmax(P['a'][i]*3); h=sum(w[j]*ACT[a](h) for j,a in enumerate(MIX))
        else: h=ACT[modo[i]](h)
        H.append(h)
    h=jnp.concatenate(H,1)
    if k is not None and q>0: k,s=jax.random.split(k); h=h*jax.random.bernoulli(s,1-q,h.shape)/(1-q)
    W,b=P['f']; h=jax.nn.relu(h@W+b)
    if k is not None and q>0: k,s=jax.random.split(k); h=h*jax.random.bernoulli(s,1-q,h.shape)/(1-q)
    W,b=P['o']; return (h@W+b)[:,0]
def treina(XG,y,modo,seed=0,ep=25,rl=25,larg=24,fus=32,lr=3e-3,wd=.03,q=.3,K=8,ent=.05,bs=256):
    """XG: lista de matrizes (uma por grupo) ja padronizadas; y 0..2. Devolve funcao de previsao e os pesos."""
    X=[jnp.asarray(x,jnp.float32) for x in XG]; Y=jnp.asarray((y-y.mean())/y.std(),jnp.float32); n=len(y); rng=np.random.default_rng(seed); modo=tuple(modo); P=cria(jax.random.PRNGKey(seed),[x.shape[1] for x in X],modo,larg,fus); bs=min(bs,n)
    op=optax.adamw(lr,weight_decay=wd); S=op.init(P)
    def L1(P,i,k): return jnp.mean((passa(P,[x[i] for x in X],modo,k,q)-Y[i])**2)
    def L2(P,I,k):
        s=passa(P,[x[I.reshape(-1)] for x in X],modo,k,q).reshape(I.shape); lp=jax.nn.log_softmax(s,1); p=jnp.exp(lp); R=Y[I]-Y[I].mean(1,keepdims=True); return -(p*R).sum(1).mean()*2+ent*(p*lp).sum(1).mean()   # recompensa esperada da escolha entre K
    def passo(L,o):
        @jax.jit
        def f(P,S,I,k):
            def g(c,i): P,S,k=c; k,s=jax.random.split(k); gr=jax.grad(L)(P,i,s); u,S=o.update(gr,S,P); return (optax.apply_updates(P,u),S,k),0.
            (P,S,k),_=jax.lax.scan(g,(P,S,k),I); return P,S
        return f
    f1=passo(L1,op)
    for e in range(ep): I=rng.permutation(n)[:n//bs*bs].reshape(-1,bs); P,S=f1(P,S,jnp.asarray(I),jax.random.PRNGKey(seed*1000+e))
    if rl:
        o2=optax.adamw(lr*.4,weight_decay=wd*2); S=o2.init(P); f2=passo(L2,o2); nb=max(2,n//(32*K))
        for e in range(rl): P,S=f2(P,S,jnp.asarray(rng.integers(0,n,(nb,32,K))),jax.random.PRNGKey(seed*1000+500+e))
    pv=jax.jit(lambda P,X:passa(P,X,modo)); return (lambda Z:np.asarray(pv(P,[jnp.asarray(z,jnp.float32) for z in Z]))),P
