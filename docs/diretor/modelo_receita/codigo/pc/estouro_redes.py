"""Redes que escolhem o proprio desenho: para cada grupo de caracteristicas, liga ou desliga, tipo de neuronio e tamanho; depois a juncao (lado a lado, soma, produto),
as respostas na saida e quanto do treino e por recompensa. Varias redes treinam juntas. E as redes que leem o filme do canal (20 videos anteriores)."""
import os; os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
import sys,time,json,argparse
from estouro_dados import *
import jax,jax.numpy as jnp,optax
from functools import partial
H=16; H2=48; NA=['reta','relu','tanh','seno','sino','degrau','modulo','quadrado','vale','quebrado','swish','tangente','primo']
_P=jnp.array([0,0]+[int(all(p%q for q in range(2,int(p**.5)+1))) for p in range(2,400)],jnp.float32)
def acts(x): return jnp.stack([x,jax.nn.relu(x),jnp.tanh(x),jnp.sin(1.5*x),jnp.exp(-x*x)*2-1,jax.nn.sigmoid(5*x)*2-1,jnp.abs(x),jnp.clip(x*x,0,9)-1,(1-x*x)*jnp.exp(-x*x/2),x-jnp.floor(x)-.5,jax.nn.swish(x),jnp.tan(jnp.clip(x*.5,-1.4,1.4)),_P[jnp.clip(jnp.round(4*jnp.abs(x)),0,399).astype(int)]*1.+0*x],-1)
def corta(g): return [(g.index(k),len(g)-g[::-1].index(k)) for k in dict.fromkeys(g)]
def inicia(k,C,no):
    ks=jax.random.split(k,2*len(C)+8); P={'W':[jax.random.normal(ks[i],(b-a,H))*np.sqrt(1.6/(b-a)) for i,(a,b) in enumerate(C)],'b':jax.random.uniform(ks[-1],(len(C),H),minval=-.8,maxval=.8)}; n=len(C)
    P['A']=jax.random.normal(ks[-2],(n*H,H2))*np.sqrt(1.5/(n*H)); P['B']=jax.random.normal(ks[-3],(H,H2))*np.sqrt(1.5/H); P['C']=jax.random.normal(ks[-4],(H,H2))*np.sqrt(1.5/H); P['c']=jnp.zeros(H2); P['o']=jax.random.normal(ks[-5],(H2,1+no))*.05; P['oc']=jnp.zeros(1+no); P['l']=jnp.zeros((C[-1][1],)); return P
def passa(P,X,G,C,k=None):
    """G: genoma em numeros: lig(n), act(n,NA), larg(n,H), jun(3), act2(NA), lin, q1, q2"""
    if k is not None: k1,k2=jax.random.split(k); m=jax.random.bernoulli(k1,1-G['q1'],(1,X.shape[1])); X=X*m/(1-G['q1'])
    hs=[]
    for i,(a,b) in enumerate(C): h=(acts(X[:,a:b]@P['W'][i]+P['b'][i])*G['act'][i]).sum(-1); hs.append(h*G['larg'][i]*G['lig'][i])
    U=jnp.stack(hs,1); n=U.shape[0]; z=G['jun'][0]*(U.reshape(n,-1)@P['A'])+G['jun'][1]*(U.sum(1)@P['B'])+G['jun'][2]*((jnp.prod(1+.5*jnp.tanh(U),1)-1)@P['C'])+P['c']; z=(acts(z)*G['act2']).sum(-1)
    if k is not None: z=z*jax.random.bernoulli(k2,1-G['q2'],z.shape)/(1-G['q2'])
    o=z@P['o']+P['oc']; return o.at[:,0].add(G['lin']*(X@P['l']))
def perda(P,X,Y,O,G,C,k):
    o=passa(P,X,G,C,k); s=o[:,0].reshape(-1,Q); lp=jax.nn.log_softmax(s,1); ce=-(lp*Y.reshape(-1,Q)).sum(1).mean(); R=O[:,0].reshape(-1,Q); R=R-R.mean(1,keepdims=True); rl=-(jnp.exp(lp)*R).sum(1).mean(); aux=(((o[:,1:]-O)**2)*G['aux']).sum(1).mean(); return (1-G['rl'])*ce+G['rl']*rl+.15*aux
class Fabrica:
    def __init__(s,d,P=16,bs=256):
        s.d=d; s.C=corta(list(d.gr)); s.P=P; s.bs=bs; O=np.nan_to_num(d.out); O=(O-O.mean(0))/(O.std(0)+1e-6); s.O=jnp.asarray(np.clip(O,-4,4),jnp.float32); s.X=jnp.asarray(d.X); s.Y=jnp.asarray(d.y); s.no=O.shape[1]; C=s.C; s.ini=jax.jit(jax.vmap(lambda k:inicia(k,C,s.no)))
        op=optax.inject_hyperparams(optax.adamw)(learning_rate=1e-3,weight_decay=1e-2); s.op=op
        def um(P,S,I,G,k): i=(I[:,None]*Q+jnp.arange(Q)[None]).ravel(); g=jax.grad(perda)(P,s.X[i],s.Y[i],s.O[i],G,C,k); u,S=op.update(g,S,P); return optax.apply_updates(P,u),S
        @jax.jit
        def epoca(P,S,T,G,k):
            def f(c,I): P,S,k=c; k,q=jax.random.split(k); ks=jax.random.split(q,s.P); P,S=jax.vmap(um,(0,0,None,0,0))(P,S,I,G,ks); return (P,S,k),0.
            return jax.lax.scan(f,(P,S,k),T)[0][:2]
        s.epoca=epoca; s.prev=jax.jit(jax.vmap(lambda P,G,X:passa(P,X,G,C)[:,0],(0,0,None)))
    def genomas(s,L):
        n=len(s.C); f=lambda k:jnp.asarray(np.array([g[k] for g in L]),jnp.float32); e=np.eye(len(NA)); return dict(lig=f('lig'),act=jnp.asarray(np.array([[e[a] for a in g['act']] for g in L]),jnp.float32),larg=jnp.asarray(np.array([[(np.arange(H)<w)*np.sqrt(H/w) for w in g['larg']] for g in L]),jnp.float32),jun=f('jun'),act2=jnp.asarray(np.array([e[g['act2']] for g in L]),jnp.float32),lin=f('lin'),q1=f('q1'),q2=f('q2'),rl=f('rl'),aux=f('aux'))
    def treina(s,L,tr,va,sem=0,ep=14,olha=(5,8,11,14),bruto=False):
        L=L+[L[-1]]*(s.P-len(L)); G=s.genomas(L); P=s.ini(jax.random.split(jax.random.PRNGKey(sem),s.P)); S=jax.vmap(s.op.init)(P); S=S._replace(hyperparams={**S.hyperparams,'learning_rate':jnp.asarray([g['lr'] for g in L],jnp.float32),'weight_decay':jnp.asarray([g['wd'] for g in L],jnp.float32)}); r=np.random.default_rng(sem); t=np.where(tr)[0]; i=s.d.linhas(va); XV=s.X[i]; o=[]
        for e in range(1,ep+1):
            T=r.permutation(t)[:len(t)//s.bs*s.bs].reshape(-1,s.bs); P,S=s.epoca(P,S,jnp.asarray(T),G,jax.random.PRNGKey(sem*997+e))
            if e in olha: Z=np.asarray(s.prev(P,G,XV)); o.append((np.array([par(z) if np.isfinite(z).all() else .5 for z in Z]),Z))
        A=np.stack([x[0] for x in o]); b=A.argmax(0)
        return (A.max(0),np.stack([o[b[j]][1][j] for j in range(s.P)])) if bruto else A.max(0)
def sorteia(r,n,no):
    w=r.random()<.5; a0=int(r.integers(len(NA)-1)); jun=[0,0,0]; jun[int(r.integers(3))]=1; jun=[float(j or r.random()<.35) for j in jun]; return dict(lig=[float(r.random()<.85) for _ in range(n)],act=[a0 if w else int(r.integers(len(NA))) for _ in range(n)],larg=[int(r.choice([2,4,8,16])) for _ in range(n)],jun=jun,act2=int(r.integers(len(NA)-1)),lin=float(r.random()<.6),q1=float(r.choice([0,.1,.25,.4])),q2=float(r.choice([0,.2,.4,.6])),lr=float(np.exp(r.uniform(np.log(4e-4),np.log(8e-3)))),wd=float(np.exp(r.uniform(np.log(1e-3),np.log(.5)))),rl=float(r.choice([0,0,.3,.7])),aux=[float(r.random()<.35) for _ in range(no)])
def muda(r,a,b,n,no):
    g={k:(list(v) if isinstance(v,list) else v) for k,v in (a if r.random()<.5 else b).items()}; z=sorteia(r,n,no); 
    for k in g:
        if isinstance(g[k],list): g[k]=[z[k][i] if r.random()<.10 else (a if r.random()<.5 else b)[k][i] for i in range(len(g[k]))]
        else: g[k]=z[k] if r.random()<.15 else (a if r.random()<.5 else b)[k]
    if not any(g['jun']): g['jun'][0]=1.
    if not any(g['lig']): g['lig'][0]=1.
    return g
def evolui(d,seg,P=16,sem=0,log=True):
    F=Fabrica(d,P); r=np.random.default_rng(sem); n,no=len(F.C),F.no; pt=d.partes(); A=[]; t0=time.time(); ger=0   # A: [genoma, notas por parte]
    chv=lambda g:json.dumps(g,sort_keys=True); med=lambda a:np.mean([v for v in a[1].values()])-(.004 if len(a[1])<2 else .002 if len(a[1])<4 else 0)
    base={k:[] for k in range(4)}
    while time.time()-t0<seg:
        prontos=[a for a in A if len(a[1])]; prontos.sort(key=lambda a:-med(a)); falta=[a for a in prontos[:max(12,len(prontos)//6)] if len(a[1])<4]
        if falta and ger%3==2: L=falta[:P]; k=min(range(4),key=lambda q:sum(q in a[1] for a in L)); L=[a for a in falta if k not in a[1]][:P] or L
        else:
            k=int(r.integers(4)); L=[[sorteia(r,n,no) if len(prontos)<4*P or r.random()<.15 else muda(r,*[prontos[int(min(r.exponential(len(prontos)/12),len(prontos)-1))][0] for _ in range(2)],n,no),{}] for _ in range(P)]; A+=L
        v=F.treina([a[0] for a in L],*pt[k],sem=sem*1000+ger); base[k]+=list(v[:len(L)])
        for a,x in zip(L,v): a[1][k]=float(x)
        ger+=1
        if log and ger%10==0: b=max([a for a in A if len(a[1])==4] or prontos or A,key=med); diz('evolucao',ger,'rodadas',len(A),'redes, melhor',round(np.mean(list(b[1].values())),4),'em',len(b[1]),'partes',round(time.time()-t0),'s')
    return F,A
def resumo(F,A,d):
    """o que as redes boas tem que as outras nao tem"""
    gs=[str(d.gr[a]) for a,_ in F.C]; mk={k:np.median([a[1][k] for a in A if k in a[1]]) for k in range(4)}; y=np.array([np.mean([v-mk[k] for k,v in a[1].items()]) for a in A]); o={}
    ef=lambda x:(float(100*(y[x].mean()-y[~x].mean())),int(x.sum())) if 8<=x.sum()<=len(x)-8 else None
    for i,g in enumerate(gs): lg=np.array([a[0]['lig'][i]>0 for a in A]); ac=np.array([a[0]['act'][i] for a in A]); w=np.array([a[0]['larg'][i] for a in A]); o[g]=dict(ligado=ef(lg),neuronio={NA[q]:ef(lg&(ac==q)) for q in range(len(NA)) if (lg&(ac==q)).sum()>=8},largura={int(q):ef(lg&(w==q)) for q in(2,4,8,16)})
    z=lambda k,q:ef(np.array([a[0][k]==q for a in A])); o['_geral']=dict(juncao={n:ef(np.array([a[0]['jun'][i]>0 for a in A])) for i,n in enumerate(('lado a lado','soma','produto'))},neuronio_final={NA[q]:z('act2',q) for q in range(len(NA))},linha_direta=z('lin',1.),recompensa={str(q):z('rl',q) for q in(0.,.3,.7)},respostas={d.out_n[i]:ef(np.array([a[0]['aux'][i]>0 for a in A])) for i in range(F.no)},apaga_entrada={str(q):z('q1',q) for q in(0.,.1,.25,.4)}); return o
# ---------- redes do filme do canal
def n_(k,a,b,g=1.): return (jax.random.normal(k,(a,b))*np.sqrt(g/a),jnp.zeros(b))
D_=lambda p,x:x@p[0]+p[1]; ln=lambda x:(x-x.mean(-1,keepdims=True))/(x.std(-1,keepdims=True)+1e-5)
def f_ini(k,t,ds,dx,h=32): a=jax.random.split(k,16); P=dict(e=n_(a[0],ds,h),x=n_(a[1],dx,h),m=n_(a[2],2*h,h,2.),o=n_(a[3],h,1,.05),l=jnp.zeros(dx)); P.update({'GRU':dict(z=n_(a[4],2*h,2*h),c=n_(a[5],2*h,h)),'LSTM':dict(g=n_(a[4],2*h,4*h)),'CNN':dict(c1=n_(a[4],3*h,h,2.),c2=n_(a[5],3*h,h,2.)),'Transformer':dict(p=jax.random.normal(a[6],(20,h))*.1,q=n_(a[7],h,h),k=n_(a[8],h,h),v=n_(a[9],h,h),u=n_(a[10],h,h,.3),f1=n_(a[11],h,2*h,2.),f2=n_(a[12],2*h,h,.3)),'memoria com atencao':dict(a1=n_(a[4],ds,16,2.),a2=n_(a[5],16,4,.3),v=n_(a[6],ds,8),r=n_(a[7],32,h,2.))}[t]); return P
def f_passa(P,S,X,t,k=None,q=.3):
    if k is not None: k1,k2=jax.random.split(k); X=X*jax.random.bernoulli(k1,.8,(1,X.shape[1]))/.8
    B=S.shape[0]; e=jnp.tanh(D_(P['e'],S)); h0=jnp.zeros((B,e.shape[2])); R=e[:,::-1].transpose(1,0,2)
    if t=='GRU':
        def f(h,x): z=jax.nn.sigmoid(D_(P['z'],jnp.concatenate([x,h],1))); u,r=jnp.split(z,2,1); c=jnp.tanh(D_(P['c'],jnp.concatenate([x,r*h],1))); h=u*h+(1-u)*c; return h,None
        s=jax.lax.scan(f,h0,R)[0]
    elif t=='LSTM':
        def f(c_,x): h,c=c_; i,g,fo,o=jnp.split(D_(P['g'],jnp.concatenate([x,h],1)),4,1); c=jax.nn.sigmoid(fo+1)*c+jax.nn.sigmoid(i)*jnp.tanh(g); h=jax.nn.sigmoid(o)*jnp.tanh(c); return (h,c),None
        s=jax.lax.scan(f,(h0,h0),R)[0][0]
    elif t=='CNN': w=lambda x:jnp.concatenate([jnp.pad(x,((0,0),(1,1),(0,0)))[:,i:i+x.shape[1]] for i in range(3)],2); z=jax.nn.relu(D_(P['c1'],w(e))); z=jax.nn.relu(D_(P['c2'],w(z))); s=z.max(1)+z.mean(1)
    elif t=='Transformer': z=e+P['p']; y=ln(z); H4=lambda x:x.reshape(B,20,4,-1).transpose(0,2,1,3); a=jax.nn.softmax(H4(D_(P['q'],y))@H4(D_(P['k'],y)).transpose(0,1,3,2)/np.sqrt(8.),-1); z=z+D_(P['u'],(a@H4(D_(P['v'],y))).transpose(0,2,1,3).reshape(B,20,-1)); z=z+D_(P['f2'],jax.nn.gelu(D_(P['f1'],ln(z)))); s=z.mean(1)
    else: a=jax.nn.softmax(D_(P['a2'],jnp.tanh(D_(P['a1'],S))),1); s=jax.nn.relu(D_(P['r'],jnp.einsum('btk,btd->bkd',a,D_(P['v'],S)).reshape(B,-1)))
    z=jax.nn.relu(D_(P['m'],jnp.concatenate([s,jnp.tanh(D_(P['x'],X))],1)))
    if k is not None: z=z*jax.random.bernoulli(k2,1-q,z.shape)/(1-q)
    return D_(P['o'],z)[:,0]+X@P['l']
def filme(d,t,so_filme=False,sems=2,ep=12):
    X=jnp.asarray(d.X*(0 if so_filme else 1)); S=jnp.asarray(d.S); Y=jnp.asarray(d.y); o=np.zeros(len(d.y),np.float32); op=optax.adamw(2e-3,weight_decay=.05)
    L=lambda P,i,k:-(jax.nn.log_softmax(f_passa(P,S[i],X[i],t,k).reshape(-1,Q),1)*Y[i].reshape(-1,Q)).sum(1).mean()
    @jax.jit
    def epoca(P,St,T,k):
        def f(c,I): P,St,k=c; k,q=jax.random.split(k); i=(I[:,None]*Q+jnp.arange(Q)[None]).ravel(); u,St=op.update(jax.grad(L)(P,i,q),St,P); return (optax.apply_updates(P,u),St,k),0.
        return jax.lax.scan(f,(P,St,k),T)[0][:2]
    pv=jax.jit(lambda P,i:f_passa(P,S[i],X[i],t))
    for tr,va in d.partes():
        z=0
        for s in range(sems):
            P=f_ini(jax.random.PRNGKey(s),t,d.S.shape[2],d.F); St=op.init(P); r=np.random.default_rng(s); q=np.where(tr)[0]
            for e in range(ep): P,St=epoca(P,St,jnp.asarray(r.permutation(q)[:len(q)//128*128].reshape(-1,128)),jax.random.PRNGKey(s*99+e))
            z=z+np.asarray(pv(P,jnp.asarray(d.linhas(va))))
        o[d.linhas(va)]=(z-z.mean())/(z.std()+1e-9)
    return o
if __name__=='__main__':
    from estouro_busca import grava,le,OOF   # a evolucao de verdade esta em estouro_evolui.py (10 vezes mais rapida)
    a=argparse.ArgumentParser(); a.add_argument('--minutos',type=float,default=60); a.add_argument('--sem',type=int,default=0); a.add_argument('--redes',type=int,default=16); a.add_argument('--so',default=''); g=a.parse_args()
    if g.so!='evolucao':
        d=Dados(seq=True); R=[]
        for t in('GRU','LSTM','CNN','Transformer','memoria com atencao'):
            for sf in(True,False): t0=time.time(); o=filme(d,t,sf); np.save(os.path.join(OOF,f'filme_{t}_{int(sf)}.npy'.replace(' ','_')),o); R.append(dict(rede=t,entrada='so o filme do canal' if sf else 'filme + tudo',acerto=par(o),topo=topo(o),seg=round(time.time()-t0))); diz(R[-1])
        grava('filme',R)
    if g.so!='filme':
        d=Dados(); F,A=evolui(d,g.minutos*60,g.redes,g.sem); B=sorted([x for x in A if len(x[1])==4],key=lambda x:-np.mean(list(x[1].values()))); res=resumo(F,A,d); b=[x[0] for x in B[:8]]; o=np.zeros((min(8,len(b)),len(d.y)),np.float32)
        for k,(tr,va) in enumerate(d.partes()):
            for s in range(2): _,Z=F.treina(b,tr,va,sem=70+s,olha=(12,),ep=12,bruto=True); Z=Z[:len(b)]; o[:,d.linhas(va)]+=((Z-Z.mean(1,keepdims=True))/(Z.std(1,keepdims=True)+1e-9))
        [np.save(os.path.join(OOF,f'rede_{g.sem}_{i}.npy'),o[i]) for i in range(len(o))]; grava(f'redes_{g.sem}',dict(testadas=len(A),treinos=int(sum(len(x[1]) for x in A)),melhores=[dict(partes=x[1],genoma={k:([NA[q] for q in v] if k=='act' else NA[v] if k=='act2' else v) for k,v in x[0].items()}) for x in B[:10]],refeitas=[par(x) for x in o],mistura=par(o.sum(0)),topo=topo(o.sum(0)),o_que_ajuda=res,grupos=[str(d.gr[q]) for q,_ in F.C])); diz('melhores redes, treinadas de novo com outra semente:',[round(par(x),4) for x in o],'mistura',round(par(o.sum(0)),4))
