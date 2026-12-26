"""Redes que escolhem o proprio desenho, treinadas em varios nucleos (numpy puro). Cada rede tem, por grupo de caracteristicas: ligado ou nao, tipo de neuronio (13) e tamanho;
depois o jeito de juntar (lado a lado, soma, produto, atencao), o neuronio da camada do meio, a linha direta, as respostas extras na saida, quanto treina por recompensa e os ajustes.
As boas viram pais das proximas. Uso: python estouro_evolui.py --processos 14 --minutos 90"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); os.environ.setdefault('MKL_NUM_THREADS','1')
import sys,time,json,argparse
from estouro_dados import *
import estouro_busca as EB
NA=['reta','relu','tanh','seno','sino','degrau','modulo','quadrado','vale','quebrado','swish','tangente','primo']; JU=('lado a lado','soma','produto','atencao')
_P=np.array([0,0]+[int(all(p%q for q in range(2,int(p**.5)+1))) for p in range(2,400)],np.float32); sg_=lambda x:1/(1+np.exp(-np.clip(x,-30,30)))
def ativa(a,x):   # valor e inclinacao
    if a==0: return x,np.ones_like(x)
    if a==1: g=(x>0).astype(np.float32); return x*g,g
    if a==2: h=np.tanh(x); return h,1-h*h
    if a==3: return np.sin(1.5*x),1.5*np.cos(1.5*x)
    if a==4: e=np.exp(-x*x); return 2*e-1,-4*x*e
    if a==5: s=sg_(5*x); return 2*s-1,10*s*(1-s)
    if a==6: return np.abs(x),np.sign(x)
    if a==7: q=x*x; return np.minimum(q,9)-1,2*x*(q<9)
    if a==8: e=np.exp(-x*x/2); return (1-x*x)*e,(x*x*x-3*x)*e
    if a==9: return x-np.floor(x)-.5,np.ones_like(x)
    if a==10: s=sg_(x); return x*s,s+x*s*(1-s)
    if a==11: c=np.clip(.5*x,-1.4,1.4); t=np.tan(c); return t,.5*(1+t*t)*(np.abs(x)<2.8)
    return _P[np.minimum(399,np.round(4*np.abs(x)).astype(int))],np.zeros_like(x)
def corta(g): g=list(g); return [(g.index(k),len(g)-g[::-1].index(k)) for k in dict.fromkeys(g)]
def inicia(r,g,C,no):
    n=lambda a,b,k=1.6:(r.normal(size=(a,b))*np.sqrt(k/a)).astype(np.float32); h2=g['h2']; P={}
    for i,(a,b) in enumerate(C):
        if g['lig'][i]: P[f'W{i}']=n(b-a,g['larg'][i]); P[f'b{i}']=r.uniform(-.8,.8,g['larg'][i]).astype(np.float32)
    on=[i for i in range(len(C)) if g['lig'][i]]; t=sum(g['larg'][i] for i in on)
    if g['jun'][0]: P['A']=n(t,h2,1.5)
    if any(g['jun'][1:]):
        for i in on: P[f'V{i}']=n(g['larg'][i],h2,1.5/len(on) if g['jun'][1] else 1.5)
    if g['jun'][3]: P['q']=np.zeros(len(on),np.float32); [P.__setitem__(f'k{i}',n(g['larg'][i],1,.3)) for i in on]
    P['c']=np.zeros(h2,np.float32); P['O']=(r.normal(size=(h2,1+no))*.05).astype(np.float32); P['oc']=np.zeros(1+no,np.float32); P['l']=np.zeros(C[-1][1],np.float32); return P
def passa(P,X,g,C,tr=None):
    on=[i for i in range(len(C)) if g['lig'][i]]; H,D=[],[]; m=1.
    if tr is not None and g['q1']>0: m=(tr.random(X.shape[1])>g['q1']).astype(np.float32)/(1-g['q1']); X=X*m
    for i in on: a,b=C[i]; h,d=ativa(g['act'][i],X[:,a:b]@P[f'W{i}']+P[f'b{i}']); H.append(h); D.append(d)
    z=np.broadcast_to(P['c'],(len(X),len(P['c']))).copy(); j=g['jun']; T=K=U=None
    if j[0]: U=np.hstack(H); z+=U@P['A']
    if any(j[1:]): T=[h@P[f'V{i}'] for h,i in zip(H,on)]
    if j[1]: z+=sum(T)
    if j[2]: th=[np.tanh(t) for t in T]; pr=np.ones_like(z); [np.multiply(pr,1+.5*t,out=pr) for t in th]; z+=pr-1
    else: th=pr=None
    if j[3]: e=np.stack([(h@P[f'k{i}'])[:,0] for h,i in zip(H,on)],1)+P['q']; e-=e.max(1,keepdims=True); K=np.exp(e); K/=K.sum(1,keepdims=True); z+=sum(K[:,q:q+1]*t for q,t in enumerate(T))
    v,dv=ativa(g['act2'],z); m2=1.
    if tr is not None and g['q2']>0: m2=(tr.random(v.shape)>g['q2']).astype(np.float32)/(1-g['q2'])
    v=v*m2; o=v@P['O']+P['oc']
    if g['lin']: o[:,0]+=X@P['l']
    return o,(on,X,H,D,U,T,th,pr,K,dv*m2,v)
def volta(P,o,go,cx,g,C):
    on,X,H,D,U,T,th,pr,K,dv,v=cx; G={}; G['O']=v.T@go; G['oc']=go.sum(0); G['l']=(X.T@go[:,0]) if g['lin'] else 0*P['l']; gz=(go@P['O'].T)*dv; G['c']=gz.sum(0); gH=[0.]*len(on); j=g['jun']
    if j[0]:
        G['A']=U.T@gz; gu=gz@P['A'].T; p=0
        for q,i in enumerate(on): w=g['larg'][i]; gH[q]=gH[q]+gu[:,p:p+w]; p+=w
    if any(j[1:]):
        gT=[0.]*len(on)
        if j[1]: gT=[gz]*len(on)
        if j[2]: gT=[a+gz*pr/(1+.5*t)*.5*(1-t*t) for a,t in zip(gT,th)]
        if j[3]:
            s=np.stack([(gz*t).sum(1) for t in T],1); ge=K*(s-(K*s).sum(1,keepdims=True)); G['q']=ge.sum(0); gT=[a+K[:,q:q+1]*gz for q,a in enumerate(gT)]
            for q,i in enumerate(on): G[f'k{i}']=H[q].T@ge[:,q:q+1]; gH[q]=gH[q]+ge[:,q:q+1]@P[f'k{i}'].T
        for q,i in enumerate(on): G[f'V{i}']=H[q].T@gT[q]; gH[q]=gH[q]+gT[q]@P[f'V{i}'].T
    for q,i in enumerate(on): a,b=C[i]; d=gH[q]*D[q]; G[f'W{i}']=X[:,a:b].T@d; G[f'b{i}']=d.sum(0)
    return G
def perda(o,R,O,g,aux):   # valor e gradiente na saida; 1a linha de cada mesa e o que deu certo
    n=len(o)//Q; s=o[:,0].reshape(n,Q); s=s-s.max(1,keepdims=True); p=np.exp(s); p/=p.sum(1,keepdims=True); go=np.zeros_like(o); a=p.copy(); a[:,0]-=1; r=R.reshape(n,Q); er=(p*r).sum(1,keepdims=True); go[:,0]=(((1-g['rl'])*a-g['rl']*p*(r-er))/n).ravel(); L=(1-g['rl'])*-np.log(p[:,0]+1e-12).mean()-g['rl']*er.mean()
    if aux.any(): d=(o[:,1:]-O)*aux; go[:,1:]=.3*d/len(o); L+=.15*(d*(o[:,1:]-O)).sum(1).mean()
    return L,go
def treina(d,g,tr,va,sem=0,ep=14,olha=(4,6,8,10,12,14),bs=128,C=None,O=None,para=None):
    C=C or corta(d.gr); r=np.random.default_rng(sem); aux=np.array(g['aux'],np.float32); P=inicia(r,g,C,len(aux)); M={k:np.zeros_like(v) for k,v in P.items()}; V={k:np.zeros_like(v) for k,v in P.items()}; t=np.where(tr)[0]; b=d.linhas(va); XV=d.X[b]; Rw=O[:,0].reshape(-1,Q); Rw=(Rw-Rw.mean(1,keepdims=True)).ravel(); st=0; melhor=(0,None,0); N=ep*(len(t)//bs)
    for e in range(1,ep+1):
        q=r.permutation(t)
        for k in range(0,len(q)//bs*bs,bs):
            i=(q[k:k+bs][:,None]*Q+np.arange(Q)[None]).ravel(); o,cx=passa(P,d.X[i],g,C,r); _,go=perda(o,Rw[i],O[i],g,aux); G=volta(P,o,go,cx,g,C); st+=1; lr=g['lr']*min(1,st/60)*(.5*(1+np.cos(np.pi*st/N)) if g['cos'] else 1.); c1,c2=1-.9**st,1-.999**st
            for w in P: G_=G[w]; M[w]=.9*M[w]+.1*G_; V[w]=.999*V[w]+.001*G_*G_; P[w]=P[w]-(lr*M[w]/c1/(np.sqrt(V[w]/c2)+1e-8)).astype(np.float32)-(lr*g['wd']*P[w] if P[w].ndim>1 or w=='l' else 0)
        if e in olha:
            z=np.concatenate([passa(P,XV[k:k+9000],g,C)[0][:,0] for k in range(0,len(XV),9000)]); a=par(z) if np.isfinite(z).all() else .5
            if a>melhor[0]: melhor=(a,z,e)
            if para and e>=para[0] and melhor[0]<para[1]: break
    return melhor
def sorteia(r,n,no):
    w=r.random()<.45; a0=int(r.integers(len(NA)-1)); jun=[0,0,0,0]; jun[int(r.choice(4,p=[.4,.25,.15,.2]))]=1; jun=[float(j or r.random()<.2) for j in jun]
    return dict(lig=[float(r.random()<.85) for _ in range(n)],act=[a0 if w else int(r.integers(len(NA))) for _ in range(n)],larg=[int(r.choice([2,4,8,16,32])) for _ in range(n)],jun=jun,act2=int(r.integers(len(NA)-1)),h2=int(r.choice([8,16,32,64])),lin=float(r.random()<.6),q1=float(r.choice([0,.1,.25,.4,.55])),q2=float(r.choice([0,.2,.4,.6])),lr=float(np.exp(r.uniform(np.log(3e-4),np.log(6e-3)))),wd=float(np.exp(r.uniform(np.log(1e-3),np.log(1.))) ),cos=float(r.random()<.5),rl=float(r.choice([0,0,.3,.7])),aux=[float(r.random()<.3) for _ in range(no)])
def muda(r,a,b,n,no):
    z=sorteia(r,n,no); o={}
    for k in z: o[k]=[z[k][i] if r.random()<.08 else (a if r.random()<.5 else b)[k][i] for i in range(len(z[k]))] if isinstance(z[k],list) else (z[k] if r.random()<.12 else (a if r.random()<.5 else b)[k])
    if not any(o['jun']): o['jun'][0]=1.
    if not any(o['lig']): o['lig'][int(r.integers(n))]=1.
    return o
_d=None
def _ini():
    global _d,_O,_C
    if _d is None: _d=Dados(); O=np.nan_to_num(_d.out); _O=np.clip((O-O.mean(0))/(O.std(0)+1e-6),-4,4).astype(np.float32); _C=corta(_d.gr)
def _tarefa(a):
    _ini(); i,g,k,s,bruto=a; tr,va=_d.partes()[k]
    try: v,z,e=treina(_d,g,tr,va,s,C=_C,O=_O,para=None if bruto else (6,.60 if ALVO=='estouro' else .5))
    except FloatingPointError: v,z,e=.5,None,0
    return i,k,float(v),(z.astype(np.float32) if bruto and z is not None else None),e
def resumo(A,gs,on):
    """o que as redes boas tem que as outras nao tem (pontos de acerto, x100), descontando a parte em que cada uma foi medida"""
    mk={k:np.median([a[1][k] for a in A if k in a[1]] or [0]) for k in range(4)}; y=np.array([np.mean([v-mk[k] for k,v in a[1].items()]) for a in A]); y=np.maximum(y,np.percentile(y,5)); o={}
    ef=lambda x:[round(float(100*(y[x].mean()-y[~x].mean())),2),round(float(100*np.sqrt(y[x].var()/x.sum()+y[~x].var()/(~x).sum())),2),int(x.sum())] if 15<=x.sum()<=len(x)-15 else None
    for i,g in enumerate(gs): lg=np.array([a[0]['lig'][i]>0 for a in A]); ac=np.array([a[0]['act'][i] for a in A]); w=np.array([a[0]['larg'][i] for a in A]); o[g]=dict(ligado=ef(lg),neuronio={NA[q]:ef(lg&(ac==q)) for q in range(len(NA))},largura={str(q):ef(lg&(w==q)) for q in(2,4,8,16,32)})
    z=lambda k,q:ef(np.array([a[0][k]==q for a in A])); o['_geral']=dict(juncao={n:ef(np.array([a[0]['jun'][i]>0 for a in A])) for i,n in enumerate(JU)},neuronio_do_meio={NA[q]:z('act2',q) for q in range(len(NA)-1)},tamanho_do_meio={str(q):z('h2',q) for q in(8,16,32,64)},linha_direta=z('lin',1.),recompensa={str(q):z('rl',q) for q in(0.,.3,.7)},respostas={n:ef(np.array([a[0]['aux'][i]>0 for a in A])) for i,n in enumerate(on)},apaga_entrada={str(q):z('q1',q) for q in(0.,.1,.25,.4,.55)},apaga_meio={str(q):z('q2',q) for q in(0.,.2,.4,.6)}); return o
def evolui(n,seg,sem=0,log=60):
    import collections as co; _ini(); gs=[str(_d.gr[a]) for a,_ in _C]; ng,no=len(gs),len(_d.out_n); r=np.random.default_rng(sem); A=[]; t0=time.time(); f=os.path.join(EB.RES,f'evolucao_{sem}.json'); med=lambda a:np.mean(list(a[1].values()))-(.006,.004,.002,0)[len(a[1])-1] if a[1] else -1; pend=co.Counter(); ult=t0; tot=0
    def prox():
        nonlocal tot
        P=sorted([a for a in A if a[1]],key=lambda a:-med(a)); tot+=1
        for a in P[:max(10,len(P)//12)]:   # as boas sao medidas nas 4 partes
            i=a[2]; k=[q for q in range(4) if q not in a[1] and pend[(i,q)]==0]
            if k: pend[(i,k[0])]+=1; return (i,a[0],k[0],sem*100000+tot,False)
        g=sorteia(r,ng,no) if len(P)<120 or r.random()<.12 else muda(r,*[P[int(min(r.exponential(len(P)/14),len(P)-1))][0] for _ in range(2)],ng,no); A.append([g,{},len(A)]); k=int(r.integers(4)); pend[(len(A)-1,k)]+=1; return (len(A)-1,g,k,sem*100000+tot,False)
    def salva(p=None,extra={}):
        B=sorted([a for a in A if len(a[1])==4],key=lambda a:-np.mean(list(a[1].values()))); V=[a for a in A if a[1]]
        if len(V)>60: EB.grava(f'evolucao_{sem}',dict(testadas=len(V),treinos=sum(len(a[1]) for a in V),minutos=round((time.time()-t0)/60),melhores=[dict(media=float(np.mean(list(a[1].values()))),partes=a[1],desenho=dict(por_grupo={g:(f"{NA[a[0]['act'][i]]} x{a[0]['larg'][i]}" if a[0]['lig'][i] else 'desligado') for i,g in enumerate(gs)},junta=[n for n,j in zip(JU,a[0]['jun']) if j],meio=f"{NA[a[0]['act2']]} x{a[0]['h2']}",saida=['certo']+[n for n,j in zip(_d.out_n,a[0]['aux']) if j],ajustes={k:a[0][k] for k in('lin','q1','q2','lr','wd','cos','rl')})) for a in B[:12]],o_que_ajuda=resumo(V,gs,_d.out_n),**extra))
        return B
    def anda(res):
        nonlocal ult; i,k,v,_,e=res; A[i][1][k]=v
        if time.time()-ult>log: ult=time.time(); B=salva(); diz('redes',len(A),'melhor',round(np.mean(list(B[0][1].values())),4) if B else '-','min',round((time.time()-t0)/60,1))
    if n<=1:
        while time.time()-t0<seg: anda(_tarefa(prox()))
        faz=lambda T:map(_tarefa,T)
    else:
        import multiprocessing as mp; p=mp.get_context('spawn' if os.name=='nt' else 'fork').Pool(n,_ini); F=[]
        while time.time()-t0<seg or F:
            while len(F)<n+2 and time.time()-t0<seg: F.append(p.apply_async(_tarefa,(prox(),)))
            pr=[x for x in F if x.ready()]; F=[x for x in F if not x.ready()]
            for x in pr:
                try: anda(x.get())
                except Exception as ex: diz('erro',repr(ex)[:150])
            if not pr: time.sleep(.05)
        faz=lambda T:p.imap_unordered(_tarefa,T)
    B=salva(); b=B[:10]; o=np.zeros((len(b),len(_d.y)),np.float32); T=[(q,a[0],k,700+s,True) for q,a in enumerate(b) for k in range(4) for s in range(3)]   # as 10 melhores, treinadas de novo do zero com 3 sementes novas: e o acerto honesto
    for q,k,v,z,e in faz(T): i=_d.linhas(_d.partes()[k][1]); o[q,i]+=(z-z.mean())/(z.std()+1e-9)
    [np.save(os.path.join(EB.OOF,f'evolucao_{sem}_{q}.npy'),o[q]) for q in range(len(o))]; salva(extra=dict(refeitas=[par(x) for x in o],mistura=par(o.sum(0)),mistura_topo=topo(o.sum(0)))); diz('refeitas',[round(par(x),4) for x in o],'mistura',round(par(o.sum(0)),4),'topo',round(topo(o.sum(0)),3))
def confere():   # o gradiente feito a mao bate com o numerico?
    r=np.random.default_rng(0); C=[(0,3),(3,7),(7,9)]; X=r.normal(size=(12*Q,9)); O=r.normal(size=(12*Q,2)); R=r.normal(size=12*Q); pior=0
    for a in range(len(NA)-1):
        for j in range(4):
            g=dict(lig=[1,1,1],act=[a,(a+3)%12,(a+5)%12],larg=[4,4,2],jun=[float(j==q) for q in range(4)],act2=a,h2=5,lin=1.,q1=0,q2=0,rl=.4,aux=[1,1]); P={k:v.astype(np.float64) for k,v in inicia(r,g,C,2).items()}; aux=np.ones(2); f=lambda:perda(passa(P,X,g,C)[0],R,O,g,aux)[0]; o,cx=passa(P,X,g,C); G=volta(P,o,perda(o,R,O,g,aux)[1],cx,g,C)
            for k in P:
                q=tuple(r.integers(s) for s in P[k].shape); v=P[k][q]; P[k][q]=v+1e-6; u=f(); P[k][q]=v-1e-6; w=f(); P[k][q]=v; n=(u-w)/2e-6
                if a not in(9,) and 9 not in g['act']: pior=max(pior,abs(n-G[k][q])/(1e-4+abs(n)+abs(G[k][q])))
    print('maior diferenca entre o gradiente a mao e o numerico:',round(pior,5))
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); a.add_argument('--minutos',type=float,default=90); a.add_argument('--sem',type=int,default=0); a.add_argument('--confere',action='store_true'); g=a.parse_args()
    if g.confere: confere()
    else: evolui(g.processos,g.minutos*60,g.sem)
