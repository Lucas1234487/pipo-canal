"""Treino com TODOS os videos (600 mil), nao so as mesas. Cada video entra com o que o canal sabia na vespera dele; a prova e nas mesmas mesas das outras contas.
Uso: python estouro_grande.py --processos 8 [--canais 0.2 para teste]"""
import os,sys,argparse
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); a.add_argument('--canais',type=float,default=1.); a.add_argument('--arvores',type=int,default=700); a.add_argument('--tom',type=int,default=0); g=a.parse_args()
import estouro_busca as EB
from estouro_dados import *
def passo_tom_tudo(nproc):
    """o tom da frase (MiniLM) para TODOS os videos, em 128 numeros, mais as 50 semelhancas com conceitos"""
    if tem('tom_tudo.npy'): return
    A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; W=np.load(cam('W.npy')); inv=np.load(cam('inv.npy')); pw=np.zeros(W.max()+1,np.int64); pw[W]=np.arange(len(W)); q=inv[pw[R]]; u=pickle.load(open(cam('u.pkl'),'rb')); uq,iv=np.unique(q,return_inverse=True); X=tom([u[i] for i in uq]+CONC,nproc); c=X[-len(CONC):]; t=X[:-len(CONC)]; s=t@c.T; s-=s.mean(1,keepdims=True); m=t[::9].mean(0); w,v=np.linalg.eigh(np.cov((t[::9]-m).T)); v=v[:,::-1][:,:128].astype(np.float32); Y=np.hstack([np.concatenate([(t[k:k+50000]-m)@v for k in range(0,len(t),50000)]),s]).astype(np.float16); Y[[not u[i] for i in uq]]=np.nan; np.save(cam('tom_tudo.npy'),Y[iv]); diz('tom de todos',Y[iv].shape)
def matriz(fr=1.,comtom=False):
    A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; B=Base(); c=B.can[R]; dev=A['fold'][R]<4
    if fr<1: u=np.unique(c[dev]); dev&=np.isin(c,np.random.default_rng(0).choice(u,int(len(u)*fr),replace=False))
    q=np.where(dev)[0]; X=[]; N=[]; G=[]
    for g in('memo','estado','tempo','dur','som','hash','texto','estilo','assunto'):
        if g in('memo','estado'): x=np.load(cam(f'{g}_tudo.npy'),mmap_mode='r')[q]; n=list(N_MEM if g=='memo' else N_EST2)
        elif g=='assunto': W=np.load(cam('W.npy')); inv=np.load(cam('inv.npy')); E=np.load(cam('E96.npy'),mmap_mode='r'); pw=np.zeros(W.max()+1,np.int64); pw[W]=np.arange(len(W)); x=np.asarray(E[inv[pw[R[q]]]][:,:40]); n=[f'assunto {i}' for i in range(40)]
        else: n=json.load(open(cam(f'f_{g}.json'),encoding='utf-8')); k=[j for j,v in enumerate(n) if v not in TIRA]; x=np.load(cam(f'f_{g}.npy'),mmap_mode='r')[q][:,k]; n=[n[j] for j in k]
        X.append(np.asarray(x,np.float16)); N+=n; G+=[g]*len(n)
    if comtom: x=np.load(cam('tom_tudo.npy'),mmap_mode='r')[q]; X.append(np.asarray(x,np.float16)); N+=[f'tomt {i}' for i in range(128)]+['parece: '+t for t in CONC]; G+=['tom']*x.shape[1]
    r=np.log(np.maximum(A['fin'][R[q]],1)/np.maximum(A['b'][R[q]],1)); return np.hstack(X),N,G,dict(razao=np.clip(r,-3,5).astype(np.float32),estouro=A['y'][R[q]].astype(np.float32),tres=(r>=L3).astype(np.float32)),A['fold'][R[q]],c[q]
def das_mesas(d,N,G):   # as mesmas colunas, para as linhas das mesas
    A=np.load(cam('alvo.npz')); W=np.load(cam('W.npy')); X=np.full((d.ng*Q,len(N)),np.nan,np.float32); L=d.L.ravel(); R=np.where(A['sel'])[0]; lin=(d.k[:,None]*Q+np.arange(Q)[None]).ravel(); M=np.load(cam(sf('m_memo.npy')),mmap_mode='r')[lin]; S=np.load(cam(sf('m_estado.npy')),mmap_mode='r')[lin]; inv=np.load(cam('inv.npy')); E=np.load(cam('E96.npy'),mmap_mode='r'); pw=np.zeros(W.max()+1,np.int64); pw[W]=np.arange(len(W)); As=np.asarray(E[inv[pw[R[L]]]][:,:40]); C={}
    for j,(g,n) in enumerate(zip(G,N)):
        if g=='memo': X[:,j]=M[:,N_MEM.index(n)]
        elif g=='estado': X[:,j]=S[:,N_EST2.index(n)]
        elif g=='assunto': X[:,j]=As[:,int(n.split()[1])]
        elif g=='tom':
            if g not in C: C[g]=(np.asarray(np.load(cam('tom_tudo.npy'),mmap_mode='r')[L],np.float32),[f'tomt {i}' for i in range(128)]+['parece: '+t for t in CONC])
            X[:,j]=C[g][0][:,C[g][1].index(n)]
        else:
            if g not in C: C[g]=(np.load(cam(f'f_{g}.npy'),mmap_mode='r')[L],json.load(open(cam(f'f_{g}.json'),encoding='utf-8')))
            X[:,j]=C[g][0][:,C[g][1].index(n)]
    return X
if __name__=='__main__':
    import lightgbm as lgb; tem(sf('f_sentido.npy')) or g.canais<1 or EB.prepara(g.processos); g_memo_tudo(g.processos); d=Dados(None if tem(sf('f_sentido.npy')) else [x for x in GRUPOS if x not in('assunto','tom')]); g.tom and passo_tom_tudo(g.processos); X,N,G,Y,fd,can=matriz(g.canais,bool(g.tom)); suf='_tom' if g.tom else ''; Z=das_mesas(d,N,G); diz('treino',X.shape,'mesas',Z.shape); res={}; imp=np.zeros(len(N)); O={}
    for alvo,ob in(('razao','huber'),('estouro','binary'),('tres','binary')):
        o=np.zeros(len(d.y),np.float32)
        for k in range(4):
            a=np.where(fd!=k)[0]; b=d.linhas(d.fd==k); P=dict(verbose=-1,num_threads=g.processos,learning_rate=.05,num_leaves=31,min_data_in_leaf=300,feature_fraction=.35,bagging_fraction=.7,bagging_freq=1,lambda_l2=20,objective=ob,max_bin=63); m=lgb.train(P,lgb.Dataset(X[a].astype(np.float32),Y[alvo][a],feature_name=[f'c{j}' for j in range(len(N))]),g.arvores); s=m.predict(Z[b]); o[b]=(s-s.mean())/(s.std()+1e-9); imp+=m.feature_importance('gain')/m.feature_importance('gain').sum() if alvo=='estouro' else 0
        O[alvo]=o; res[alvo]=dict(acerto=par(o),topo=topo(o),nossa=par(o,d.nossa),partes=[par(o[d.linhas(d.fd==k)]) for k in range(4)]); diz(alvo,res[alvo]); np.save(os.path.join(EB.OOF,f'grande{suf}_{alvo}.npy'),o)
    s=sum(O.values()); res['juntas']=dict(acerto=par(s),topo=topo(s),nossa=par(s,d.nossa)); diz('juntas',res['juntas']); o=np.argsort(-imp); EB.grava('grande'+suf,dict(linhas=int(X.shape[0]),resultado=res,importancia=[(round(float(imp[j]/imp.sum()*100),2),G[j],N[j]) for j in o[:80]]))
