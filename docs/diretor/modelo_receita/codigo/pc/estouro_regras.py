"""Receitas: quais combinacoes de 2 a 5 caracteristicas multiplicam a chance de estourar, dentro do proprio canal, usando os 600 mil videos.
Acha nas partes 0 a 2 e confere na parte 3 (canais que nao participaram). A parte 4 continua trancada. Uso: python estouro_regras.py"""
import os,sys,argparse
import estouro_busca as EB
from estouro_dados import *
def bandeiras():
    """cada caracteristica vira sim/nao: tem ou nao tem; ou esta entre as 15% mais altas / mais baixas"""
    A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; B=Base(); c=B.can[R]; fd=A['fold'][R]; q=np.where(fd<4)[0]; c,fd=c[q],fd[q]; y=A['y'][R[q]]; y3=A['fin'][R[q]]>=3*A['b'][R[q]]; F,N,G=[],[],[]; g_memo_tudo(1)
    for g in('memo','tempo','dur','som','hash','texto','estilo'):
        if g=='memo': X=np.load(cam('memo_tudo.npy'),mmap_mode='r'); n=N_MEM
        else: X=np.load(cam(f'f_{g}.npy'),mmap_mode='r'); n=json.load(open(cam(f'f_{g}.json'),encoding='utf-8'))
        for j,m in enumerate(n):
            if g!='memo' and m in TIRA|{'epoca do ano sen','epoca do ano cos','dia do mes','dias para virar o mes','ordem no dia','horas desde o anterior'}: continue      # habito de postagem do canal, nao conteudo
            x=np.asarray(X[q,j],np.float32); ok=np.isfinite(x); u=np.unique(x[ok][:20000])
            if len(u)<=2: F.append(ok&(x>u.min())); N.append(m); G.append(g)
            else:
                lo,hi=np.quantile(x[ok],[.15,.85])
                for nome,k in((m+' ALTO',ok&(x>hi)),(m+' BAIXO',ok&(x<lo))):
                    if .02*len(x)<k.sum()<.4*len(x): F.append(k); N.append(nome); G.append(g)
    tela=N_EST.index('palavras na tela'); x=np.asarray(np.load(cam('f_estilo.npy'),mmap_mode='r')[q,tela],np.float32)
    for a,b,n in((1,7,'1 a 7 palavras na tela'),(8,14,'8 a 14 palavras na tela'),(15,25,'15 a 25 palavras na tela'),(26,999,'mais de 25 palavras na tela')): F.append((x>=a)&(x<=b)); N.append(n); G.append('estilo')
    return np.array(F),N,G,c,fd,y.astype(np.float32),y3.astype(np.float32),A['nossa'][R[q]]
def base(c,y): n=c.max()+1; return ((np.bincount(c,y,minlength=n)+.0)/np.maximum(np.bincount(c,minlength=n),1))[c].astype(np.float32)
def corre(nmin=250,cmin=90,feixe=80,fundo=5,teto=60,dados=None,nome='regras'):
    F,N,G,c,fd,y,y3,nossa=dados or bandeiras(); b,b3=base(c,y),base(c,y3); r=np.random.default_rng(0); o=np.lexsort((r.random(len(c)),c)); pos=np.arange(len(c))-np.r_[0,np.where(np.diff(c[o]))[0]+1][np.cumsum(np.r_[0,np.diff(c[o])!=0])]; cabe=np.zeros(len(c),bool); cabe[o[pos<teto]]=True      # no maximo 60 videos por canal: sem isso meia duzia de canais manda na conta
    ach=(fd<3)&cabe; pro=(fd==3)&cabe; diz(len(N),'bandeiras,',ach.sum(),'videos para achar,',pro.sum(),'para conferir'); L=ach; Fa=F[:,L]; ya,ba,y3a,b3a,ca=y[L],b[L],y3[L],b3[L],c[L]
    def mede(k,m): s=k&m; o,e,o3,e3=y[s].sum(),b[s].sum(),y3[s].sum(),b3[s].sum(); cc=c[s]; n_=c.max()+1; oc,ec=np.bincount(cc,y3[s],minlength=n_),np.bincount(cc,b3[s],minlength=n_); q=ec>0; rz=o3/max(e3,1e-9); er=float(np.sqrt(((oc[q]-rz*ec[q])**2).sum())/max(e3,1e-9)); return dict(erro3=er,vezes=float(o/max(e,1e-9)),estouros=int(o),videos=int(s.sum()),canais=int(len(np.unique(c[s]))),vezes3=float(o3/max(e3,1e-9)),acima3=int(o3))
    def nota(o,e): return (o-1.3*np.sqrt(o+1))/np.maximum(e,1e-9)      # limite de baixo: nao se empolga com pouco caso
    S=Fa.astype(np.float32); s1=[(float(nota(o,e)),(i,)) for i,(o,e,n) in enumerate(zip(S@ya,S@ba,S.sum(1))) if n>=nmin]; s1.sort(reverse=True); vistos=set(); B_=s1[:feixe]; T=list(s1[:40]); diz('sozinhas',[(N[i[0]],round(v,2)) for v,i in s1[:6]])
    for prof in range(2,fundo+1):
        novo=[]
        for v,idx in B_:
            k=np.logical_and.reduce(Fa[list(idx)]); o,e,n=S[:,k]@ya[k],S[:,k]@ba[k],S[:,k].sum(1)
            for j in np.where((n>=nmin)&(o>=8))[0]:
                t=tuple(sorted(idx+(int(j),)))
                if j in idx or t in vistos: continue
                vistos.add(t); w=float(nota(o[j],e[j]))
                if w>v*1.04: novo.append((w,t))      # so entra se melhorar de verdade
        novo.sort(reverse=True); B_=[]; usados=collections.Counter()
        for w,t in novo:
            kk=np.logical_and.reduce(Fa[list(t)])
            if len(np.unique(ca[kk]))<cmin or any(usados[i]>feixe//4 for i in t): continue
            usados.update(t); B_.append((w,t))
            if len(B_)>=feixe: break
        T+=B_; diz('com',prof,'condicoes:',len(vistos),'testadas, melhor',round(B_[0][0],2) if B_ else '-',[N[i] for i in B_[0][1]] if B_ else ''); 
        if not B_: break
    T.sort(reverse=True); sai=[]; jac=[]
    for w,t in T:
        k=np.logical_and.reduce(F[list(t)]); 
        if any((k&q).sum()/max((k|q).sum(),1)>.6 for q in jac): continue
        jac.append(k); sai.append(dict(receita=[f'{N[i]} [{G[i]}]' for i in t],achar=mede(k,ach),conferir=mede(k,pro),nossa_faixa=mede(k&nossa,fd<4)))
        if len(sai)>=80: break
    sai.sort(key=lambda x:-(x['achar']['vezes3']-1.5*x['achar']['erro3'])); r=[x for x in sai if x['conferir']['videos']>=40]; diz('na conferencia:',round(float(np.median([x['conferir']['vezes3'] for x in r])),2),'vezes (3x ou mais) na mediana das',len(r)); EB.grava(nome,dict(testadas=len(vistos)+len(N),receitas=sai)); return sai
if __name__=='__main__': [print(' + '.join(x['receita']),'| achar',{k:round(v,2) if isinstance(v,float) else v for k,v in x['achar'].items()},'| conferir',{k:round(v,2) if isinstance(v,float) else v for k,v in x['conferir'].items()}) for x in corre()[:40]]
