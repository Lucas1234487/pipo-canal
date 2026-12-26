"""As 44 perguntas de sentido (a pessoa se ve nisso? mandaria para um amigo? algo da errado?) respondidas para todos os videos da busca de padroes, nao so os das mesas.
Vira bandeiras a mais para o padroes.py (MAIS=perguntas). Uso: ALVO=estouro TETO=120 python perguntas_todos.py --processos 8"""
import os,sys,argparse
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); g=a.parse_args(); import padroes as P,estouro_perguntas as EP,pickle; from estouro_dados import cam
    os.environ.pop('MAIS',None); s=P.Serie('conteudo'); lin=s.lin; f=P.arquivo_mais()
    if not os.path.exists(f):
        if P.QUAL=='estouro': W=np.load(cam('W.npy')); inv=np.load(cam('inv.npy')); pw=np.zeros(W.max()+1,np.int64); pw[W]=np.arange(len(W)); u=pickle.load(open(cam('u.pkl'),'rb')); T=[u[i] for i in inv[pw[lin]]]
        else: import seguir_base as SB; t=pickle.load(open(SB.k('txt.pkl'),'rb')); T=[t[i] for i in lin]
        T=[x[:180] for x in T]; tem=np.array([len(x.split())>=3 or (len(x)>=6 and not x.isascii()) for x in T]); uq,iv=np.unique(np.array([x if k else '' for x,k in zip(T,tem)],dtype=object).astype(str),return_inverse=True); print(len(T),'videos,',tem.sum(),'com frase,',len(uq),'frases diferentes',flush=True); X=EP.responde(list(uq),g.processos)[iv]; X[~tem]=np.nan; F,N=[],[]
        for j,n in enumerate(EP.PQ): x=X[:,j]; lo,hi=np.nanquantile(x,[.12,.88]); F+=[np.nan_to_num(x,nan=-99)>hi,np.nan_to_num(x,nan=99)<lo]; N+=['parece: '+n,'nao parece: '+n]
        np.savez(f+'.t.npz',lin=lin,F=np.array(F),N=np.array(N)); os.replace(f+'.t.npz',f)
    print('PRONTO',f)
