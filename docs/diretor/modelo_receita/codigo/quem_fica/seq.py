# redes que leem a ORDEM: CNN 1-D, GRU/LSTM e um Transformer pequeno. Entrada: 6 quadros (resumo da imagem) e 40 pontos de curva (luz, contraste, cor, detalhe, movimento, volume, voz, brilho do som, ataque)
import os; os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=false')
import numpy as np,jax,jax.numpy as jnp,optax
N=lambda k,a,b,g=1.:(jax.random.normal(k,(a,b))*np.sqrt(g/a),jnp.zeros(b)); D=lambda p,x:x@p[0]+p[1]
def drop(k,x,q): return x if k is None else x*jax.random.bernoulli(k,1-q,x.shape)/(1-q)
def ks(k,n): return [None]*n if k is None else list(jax.random.split(k,n))
def cnn_i(k,df,dc): a=jax.random.split(k,6); return dict(c1=(jax.random.normal(a[0],(5,dc,24))*.15,jnp.zeros(24)),c2=(jax.random.normal(a[1],(5,24,32))*.12,jnp.zeros(32)),f1=(jax.random.normal(a[2],(3,df,32))*.08,jnp.zeros(32)),h=N(a[3],64+64,32,2.),o=N(a[4],32,1,.05))
def conv(p,x,s): return jax.lax.conv_general_dilated(x,p[0],(s,),'SAME',dimension_numbers=('NWC','WIO','NWC'))+p[1]
def cnn(P,F,C,k=None):
    a=ks(k,3); x=jax.nn.relu(conv(P['c1'],C,2)); x=jax.nn.relu(conv(P['c2'],x,2)); y=jax.nn.relu(conv(P['f1'],drop(a[0],F,.3),1)); h=jnp.concatenate([x.mean(1),x.max(1),y.mean(1),y.max(1)],1); h=jax.nn.relu(D(P['h'],drop(a[1],h,.4))); return D(P['o'],drop(a[2],h,.3))[:,0]
def lstm_i(k,df,dc): a=jax.random.split(k,5); H=32; return dict(l1=N(a[0],df+H,4*H),l2=N(a[1],dc*2+H,4*H),h=N(a[2],4*H,32,2.),o=N(a[3],32,1,.05))
def lstm(p,X,H=32):
    def f(s,x): h,c=s; z=D(p,jnp.concatenate([x,h],1)); i,g,fo,o=jnp.split(z,4,1); c=jax.nn.sigmoid(fo+1)*c+jax.nn.sigmoid(i)*jnp.tanh(g); h=jax.nn.sigmoid(o)*jnp.tanh(c); return (h,c),h
    z=jnp.zeros((X.shape[0],H)); (_,_),S=jax.lax.scan(f,(z,z),X.transpose(1,0,2)); return jnp.concatenate([S[-1],S.mean(0)],1)
def rnn(P,F,C,k=None): a=ks(k,3); C2=C.reshape(C.shape[0],20,-1); h=jnp.concatenate([lstm(P['l1'],drop(a[0],F,.3)),lstm(P['l2'],C2)],1); h=jax.nn.relu(D(P['h'],drop(a[1],h,.4))); return D(P['o'],drop(a[2],h,.3))[:,0]
def tr_i(k,df,dc):
    a=jax.random.split(k,16); H=32; L=[dict(q=N(a[2+6*j],H,H),k=N(a[3+6*j],H,H),v=N(a[4+6*j],H,H),o=N(a[5+6*j],H,H,.3),m1=N(a[6+6*j],H,64,2.),m2=N(a[7+6*j],64,H,.3)) for j in range(2)]; return dict(f=N(a[0],df,H),c=N(a[1],dc*8,H),pos=jax.random.normal(a[14],(11,H))*.1,L=L,o=N(a[15],H,1,.05))
def ln(x): return (x-x.mean(-1,keepdims=True))/(x.std(-1,keepdims=True)+1e-5)
def tra(P,F,C,k=None):
    a=ks(k,6); B=F.shape[0]; x=jnp.concatenate([D(P['f'],drop(a[0],F,.3)),D(P['c'],C.reshape(B,5,-1))],1)+P['pos']
    for j,p in enumerate(P['L']):
        z=ln(x); s=lambda t:t.reshape(B,11,2,16).transpose(0,2,1,3); q,kk,v=(s(D(p[n],z)) for n in 'qkv'); w=jax.nn.softmax(q@kk.transpose(0,1,3,2)/4.,-1); x=x+drop(a[1+j],D(p['o'],(w@v).transpose(0,2,1,3).reshape(B,11,32)),.2); x=x+drop(a[3+j],D(p['m2'],jax.nn.gelu(D(p['m1'],ln(x)))),.2)
    return D(P['o'],drop(a[5],ln(x).mean(1),.3))[:,0]
M={'CNN':(cnn_i,cnn),'LSTM':(lstm_i,rnn),'Transformer':(tr_i,tra)}
def treina_seq(nome,F,C,y,seed=0,ep=25,rl=15,lr=2e-3,bs=128,K=8):
    ini,f=M[nome]; F=jnp.asarray(F,jnp.float32); C=jnp.asarray(C,jnp.float32); Y=jnp.asarray((y-y.mean())/y.std(),jnp.float32); n=len(y); rng=np.random.default_rng(seed); P=ini(jax.random.PRNGKey(seed),F.shape[2],C.shape[2]); bs=min(bs,n)
    L1=lambda P,i,k:jnp.mean((f(P,F[i],C[i],k)-Y[i])**2)
    def L2(P,I,k): i=I.reshape(-1); s=f(P,F[i],C[i],k).reshape(I.shape); lp=jax.nn.log_softmax(s,1); p=jnp.exp(lp); return -(p*(Y[I]-Y[I].mean(1,keepdims=True))).sum(1).mean()*2+.05*(p*lp).sum(1).mean()
    def passo(L,o):
        @jax.jit
        def g(P,S,I,k):
            def h(c,i): P,S,k=c; k,s=jax.random.split(k); u,S=o.update(jax.grad(L)(P,i,s),S,P); return (optax.apply_updates(P,u),S,k),0.
            return jax.lax.scan(h,(P,S,k),I)[0][:2]
        return g
    o=optax.adamw(lr,weight_decay=.05); S=o.init(P); g=passo(L1,o)
    for e in range(ep): P,S=g(P,S,jnp.asarray(rng.permutation(n)[:n//bs*bs].reshape(-1,bs)),jax.random.PRNGKey(e))
    if rl:
        o2=optax.adamw(lr*.3,weight_decay=.1); S=o2.init(P); g=passo(L2,o2)
        for e in range(rl): P,S=g(P,S,jnp.asarray(rng.integers(0,n,(max(2,n//(16*K)),16,K))),jax.random.PRNGKey(900+e))
    pv=jax.jit(lambda P,F,C:f(P,F,C)); return lambda F,C:np.concatenate([np.asarray(pv(P,jnp.asarray(F[a:a+500],jnp.float32),jnp.asarray(C[a:a+500],jnp.float32))) for a in range(0,len(F),500)])
