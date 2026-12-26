"""Junta os grupos de caracteristicas nas linhas da amostra e entrega em 'mesas': 1 estouro + 5 videos normais vizinhos do mesmo canal.
Partes 0-3 sao de desenvolvimento; a parte 4 (canais que nenhuma conta viu) so abre com prova=True."""
from estouro_feat import *
Q=6
def saidas():
    """respostas possiveis, sempre contra o costume do canal antes da mesa"""
    if tem(sf('saidas.npz')): return
    B=Base(); A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; L,_=amostra(); i=R[L.ravel()]; mat=np.load(cam('mat.npy')); F=np.maximum(np.asarray(B.P[i,14]),0).astype(float); e=np.load(cam(sf('m_estado.npy'))); no=N_EST2.index; lb=np.log1p(A['b'][R[L[:,0]]]).repeat(L.shape[1]); O={'razao':np.log1p(A['fin'][i])-lb,'3x ou mais':(A['fin'][i]>=3*np.expm1(lb)).astype(float),'1o dia':np.log1p(np.maximum(np.asarray(B.P[i,1]),0))-mat[1]-lb}; ta=lambda M:np.log((np.maximum(np.asarray(M[i,14]),0)+.5)/(F+100))
    for n,M,k in(('envio',B.S,'envio/view'),('salvo',B.K,'salvo/view'),('comentario',B.C,'comentario/view'),('curtida',B.L,'curtida/view')): O[n]=ta(M)-e[:,no(k)]
    ga,vi,_=rende(); y=np.sign(ga[i])*np.log1p(np.abs(ga[i])/np.maximum(vi[i],100)*1000); O['seguidor por mil views']=y; X=np.column_stack([np.clip(v,*np.nanpercentile(v,[.5,99.5])) for v in O.values()]); np.savez(cam(sf('saidas.npz')),X=X.astype(np.float32),n=np.array(list(O)))
KUAI=('seguir','enviar','salvar','comentar')   # alvos da base do Kuaishou (seguir_base.py)
def centra(M):   # valor menos a media da mesa. Soma em ordem de tamanho e arredonda: sem isso o ultimo algarismo da media mudava conforme a posicao do certo (sempre o 1o) e as arvores colavam por ai
    o=np.empty_like(M)
    for a in range(0,M.shape[0],2000): z=M[a:a+2000].astype(np.float64); o[a:a+2000]=np.round(z-np.sort(z,1).mean(1,keepdims=True),5)
    return o
class Dados:
    def __init__(s,grupos=None,prova=False,seq=False,estado=False):
        if ALVO in KUAI: X=s._kuai(grupos,prova)
        else: X=s._tiktok(grupos or GRUPOS,prova,estado)
        for g in [x for x in os.environ.get('EXTRA','').split(',') if x]:      # grupos da 2a rodada
            if grupos is None or g in grupos: Z=np.load(cam(f'{g}_{ALVO}_{VER}.npy'),mmap_mode='r'); n=json.load(open(cam(f'{g}.json'),encoding='utf-8')); X=np.concatenate([X,np.asarray(Z[(s.k[:,None]*Q+np.arange(Q)[None]).ravel()],np.float32)],1); s.nomes+=n; s.gr+=[g]*len(n)
        s.gr=np.array(s.gr); s.grupos=list(dict.fromkeys(s.gr.tolist())); f=cam(sf(f'escala{"_e" if estado else ""}{os.environ.get("RODADA","")}.npz')); parcial=grupos is not None and tuple(grupos)!=tuple(GRUPOS)
        if prova: Z=np.load(f); med,lo,hi,mu,sd=(Z[k] for k in('med','lo','hi','mu','sd'))
        else:
            med=np.nan_to_num(np.nanmedian(X,0)); lo,hi=np.nanpercentile(X,[.5,99.5],0); lo,hi=np.nan_to_num(lo),np.nan_to_num(hi); hi=np.where(hi>lo,hi,np.nanmax(np.nan_to_num(X),0)); X1=np.clip(np.where(np.isfinite(X),X,med),lo,np.where(hi>lo,hi,lo+1)); mu,sd=X1.mean(0),X1.std(0)+1e-6
            if not parcial and not os.path.exists(f): np.savez(f+f'.{os.getpid()}.npz',med=med,lo=lo,hi=hi,mu=mu,sd=sd); os.replace(f+f'.{os.getpid()}.npz',f)
        X=(np.clip(np.where(np.isfinite(X),X,med),lo,np.where(hi>lo,hi,lo+1))-mu)/sd; s.X=np.clip(X,-8,8).astype(np.float32); M=s.X.reshape(s.ng,Q,-1); s.C=centra(M).reshape(s.ng*Q,-1); s.y=np.tile(np.r_[1.,np.zeros(Q-1)],s.ng).astype(np.float32); s.F=s.X.shape[1]
        if seq: s.S=np.load(cam(sf('m_seq.npy')),mmap_mode='r')[(s.k[:,None]*Q+np.arange(Q)[None]).ravel()].astype(np.float32)
    def _kuai(s,grupos,prova):
        import seguir_base as SB; Z=np.load(SB.monta(ALVO)); fd=Z['fold']; k=np.where((fd==4) if prova else (fd<4))[0]; s.k=k; s.fd=fd[k].astype(int); s.canal=Z['canal'][k]; s.ng=len(k); s.nossa=Z['nossa'][k]; lin=(k[:,None]*Q+np.arange(Q)[None]).ravel(); gr=Z['gr']; c=np.arange(len(gr)) if grupos is None else np.where(np.isin(gr,list(grupos)))[0]; s.gr=[str(g) for g in gr[c]]; s.nomes=[str(n) for n in Z['nomes'][c]]; s.out=Z['out'][lin].astype(np.float32); s.out_n=[str(n) for n in Z['out_n']]; return Z['X'][lin][:,c].astype(np.float32)
    def _tiktok(s,grupos,prova,estado):
        A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; L,_=amostra(); saidas(); au=np.load(cam('chave.npz'))['au']; fd=A['fold'][R[L[:,0]]]; k=np.where((fd==4) if prova else (fd<4))[0]; s.k=k; s.L=L[k]; s.fd=fd[k].astype(int); s.canal=au[R[s.L[:,0]]]; s.ng=len(k); s.nossa=A['nossa'][R[s.L[:,0]]]; lin=(k[:,None]*Q+np.arange(Q)[None]).ravel(); s.nomes=[]; s.gr=[]; X=[]
        for g in tuple(grupos)+(('estado',) if estado else ()):
            if g in('memo','estado'): x=np.load(cam(sf(f'm_{g}.npy')),mmap_mode='r')[lin]; q=list(N_MEM if g=='memo' else N_EST2)
            else:
                f=sf('f_sentido.npy') if g in('assunto','tom') else sf(f'f_{g}.npy') if g in('mundo','trama') else f'f_{g}.npy'; q=json.load(open(cam(f.replace('.npy','.json')),encoding='utf-8')); c=[j for j,n in enumerate(q) if n not in TIRA and (g!='assunto' or n.startswith('assunto ')) and (g!='tom' or not n.startswith('assunto '))]; x=np.load(cam(f),mmap_mode='r')[s.L.ravel()][:,c]; q=[q[j] for j in c]
            X.append(np.asarray(x,np.float32)); s.nomes+=q; s.gr+=[g]*len(q)
        Z=np.load(cam(sf('saidas.npz'))); s.out=Z['X'][lin]; s.out_n=[str(x) for x in Z['n']]; return np.concatenate(X,1)
    def linhas(s,k): return (np.where(k)[0][:,None]*Q+np.arange(Q)[None]).ravel()
    def partes(s): return [(s.fd!=k,s.fd==k) for k in range(4)]
def par(sc,k=None):   # de quantos normais o estouro ganha (sorte = 0,5)
    S=np.asarray(sc,float).reshape(-1,Q); S=S if k is None else S[k]; return float(((S[:,:1]>S[:,1:])+.5*(S[:,:1]==S[:,1:])).mean())
def topo(sc): S=np.asarray(sc,float).reshape(-1,Q); return float((S[:,0]>S[:,1:].max(1)).mean())   # acerta o estouro entre 6 (sorte = 0,167)
def erro(sc,canal,n=200):   # incerteza sorteando canais
    S=np.asarray(sc,float).reshape(-1,Q); g=((S[:,:1]>S[:,1:])+.5*(S[:,:1]==S[:,1:])).mean(1); u,i=np.unique(canal,return_inverse=True); a,b=np.bincount(i,g),np.bincount(i); r=np.random.default_rng(0); W=r.multinomial(len(u),np.ones(len(u))/len(u),n); return float((W@a/(W@b)).std())
