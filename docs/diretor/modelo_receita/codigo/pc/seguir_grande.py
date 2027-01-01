"""Inscrito com TODOS os videos escolhidos do Kuaishou, nao so as mesas: cada video contra o resto do proprio canal. A prova e nas mesmas mesas. Uso: ALVO=seguir python seguir_grande.py --processos 8 [--tom 1]
--prova [aberta|ensaio]: notas nas mesas trancadas (parte 4) para o prova_final.py, sem olhar resultado; ensaio = faz de conta que a parte 3 e a trancada"""
import os,sys,argparse
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); a.add_argument('--arvores',type=int,default=700); a.add_argument('--tom',type=int,default=0); a.add_argument('--prova',nargs='?',const='aberta',choices=['aberta','ensaio'],default=None); g=a.parse_args()
import seguir_base as SB
from seguir_base import *
import estouro_busca as EB
from estouro_dados import *
import warnings; warnings.filterwarnings('ignore')
def memo_canal(e,vz,y,K_,ld,tl,toks):
    """as 28 contas de memoria (NMk), cada video contra os outros do canal"""
    n=len(y); D=np.eye(n,dtype=bool); v=~vz; V=v[:,None]&v[None]&~D; S=np.where(V,e@e.T,-9.); mi=(y.sum()-y)/(n-1); Y=np.where(D,0,y[None]-mi[:,None]); t=np.argsort(-S,1); ys=np.where(np.take_along_axis(S,t,1)>-5,np.take_along_axis(Y,t,1),0); q=np.where(V,S,np.nan); tem_=V.any(1); me=np.where(tem_,np.nanmean(q,1),np.nan); ks=lambda tau:(lambda w:(w*Y).sum(1)/(w.sum(1)+1))(np.where(V,np.exp((S-.55)/tau),0)); od=np.argsort(np.where(D,99,-y[None].repeat(n,0)),1); b3=od[:,:3]; w3=np.argsort(np.where(D,99,y[None].repeat(n,0)),1)[:,:3]; med=lambda k_:(Y*k_).sum(1)/(k_.sum(1)+1.5); bp=S>=.6; c1=(K_[:,:1]==K_[:,0][None])&~D; c2=(K_[:,1:2]==K_[:,1][None])&~D; nc=c1.sum(1); pc=np.array([np.bincount(np.delete(K_[:,0],i)+130).argmax()-130 for i in range(n)]) if n<60 else np.full(n,np.bincount(K_[:,0]+130).argmax()-130); dl=ld[:,None]-ld[None]; wd=np.where(D,0,np.exp(-(dl/.3)**2)); md=np.array([np.median(np.delete(ld,i)) for i in range(n)]); tot=np.where(V,S,0).sum(); par_=np.where(V,S,0).sum(1); tip=(tot-2*par_)/max((n-1)*(n-2),1); ov=np.array([[len(a&b) for b in toks] for a in toks],np.float32); ov[D]=0; ov/=np.maximum(np.array([len(a) for a in toks]),1)[:,None]; ant=np.r_[np.nan,np.where(v[1:]&v[:-1],(e[1:]*e[:-1]).sum(1),np.nan)]
    pg=lambda M,ix:np.take_along_axis(M,ix,1)
    return np.column_stack([np.full(n,np.log1p(n-1)),me,np.where(tem_,S.max(1),np.nan),ks(.05),ks(.1),ks(.2),ys[:,0],ys[:,:3].mean(1),ys[:,:5].mean(1),np.nanmean(pg(q,b3),1)-me,np.nanmean(pg(q,w3),1)-me,np.log1p(bp.sum(1)),med(bp),nc/(n-1),med(c1),med(c2),K_[:,0]==pc,nc==0,ld-md,np.abs(ld-md),ld-ld[b3].mean(1),(wd*Y).sum(1)/(wd.sum(1)+1.5),(tl[b3]==tl[:,None]).mean(1),med((tl[:,None]==tl[None])&~D),S.max(1)>=.985,tip-me,ant,(ov*Y).sum(1)/(ov.sum(1)+.5)]).astype(np.float16)
def _lote_memo(a):
    c0,c1=a; B=Kuai(); E=np.load(k('E96.npy'),mmap_mode='r'); vz=np.load(k('vazio.npy')); K_=np.load(k('cat.npz'))['K']; Zt=np.load(k('tok.npz')); T,nT=Zt['t'],Zt['n']; it=np.r_[0,np.cumsum(nT)]; S=pickle.load(open(k('leg.pkl'),'rb'))[1]; tl=np.array([bool(x) for x in S]); del S; ld=np.log(np.clip(B.F[:,0],1,900)); x,g,r=B.taxa(ALVOS[ALVO]); h=B.idade(ALVOS[ALVO]); can=B.can; rc=np.bincount(can,x)/np.maximum(np.bincount(can,B.pl*h),1); rb=((rc[can]*np.bincount(can,B.pl*h)[can]+g*2000)/(np.bincount(can,B.pl*h)[can]+2000))*h; y=np.log((x+rb*1000)/(B.pl+1000)/rb); O=[]
    for c in range(c0,c1): a_,b_=B.ini[c],B.ini[c+1]; O.append(memo_canal(np.asarray(E[a_:b_],np.float32),vz[a_:b_],y[a_:b_],K_[a_:b_],ld[a_:b_],tl[a_:b_],[set(T[it[v]:it[v+1]].tolist()) for v in range(a_,b_)]))
    return np.concatenate(O)
def tudo_linhas(nproc,comtom):
    """todas as caracteristicas, para todos os videos, na mesma ordem de nomes do arquivo das mesas"""
    Z=np.load(SB.monta(ALVO,nproc)); N=[str(n) for n in Z['nomes']]; G=[str(n) for n in Z['gr']]; f=f'linhas_{ALVO}_{int(comtom)}.npy'
    if temk(f): return np.load(k(f),mmap_mode='r'),N,G,Z
    B=Kuai(); 
    if not temk(f'memo_{ALVO}.npy'): q=max(1,nproc*5); e=np.linspace(0,B.nc,q+1).astype(int); M=np.concatenate(paralelo(_lote_memo,list(zip(e[:-1],e[1:])),min(nproc,6))); np.save(k(f'memo_{ALVO}.npy'),M); diz('memoria de todos',M.shape); del M
    X=np.full((B.N,len(N)),np.nan,np.float16); ix={(g,n):j for j,(g,n) in enumerate(zip(G,N))}; poe=lambda g,n,v:X.__setitem__((slice(None),ix[(g,n)]),v) if (g,n) in ix else None; M=np.load(k(f'memo_{ALVO}.npy'),mmap_mode='r'); [poe('memo',n,M[:,j]) for j,n in enumerate(NMk)]; Kz=np.load(k('cat.npz')); K_,Pr=Kz['K'],Kz['Pr']; nm=json.load(open(k('cat_nomes.json'),encoding='utf-8')); Zt=np.load(k('tok.npz')); T,nT=Zt['t'],Zt['n']; E=np.load(k('E96.npy'),mmap_mode='r'); vz=np.load(k('vazio.npy'))
    x,g,r=B.taxa(ALVOS[ALVO]); peso=B.pl*r/(B.pl*r+5); Y=np.log((x+r*1000)/(B.pl+1000)/r); um=np.ones(B.N,np.int64); cod=lambda y,p,t,n,c:codifica(B,y,p,t,n,c)
    for a,n in((0,'assunto'),(1,'assunto fino'),(2,'assunto mais fino')): poe('mundo',f'{n}: quanto rende nos outros canais',cod(Y,peso,K_[:,a]+130,um,int(K_[:,a].max())+140)[:,0])
    w=cod(Y,peso,T,nT,1<<20); [poe('mundo',n,w[:,j]) for j,n in enumerate(('palavras: quanto rendem nos outros canais (media)','palavras: a que mais rende','palavras: a que menos rende'))]
    for n,m,q in SAIDAS[:3]:
        if m!=ALVOS[ALVO]: x2,_,r2=B.taxa(m); poe('mundo',f'palavras: quanto rendem em {n}',cod(np.log((x2+r2*1000)/(B.pl+1000)/r2),B.pl*r2/(B.pl*r2+5),T,nT,1<<20)[:,0])
    for a in np.unique(K_[:,0]): poe('assunto','tema '+str(nm.get(f'0_{a}')),K_[:,0]==a)
    for a in np.unique(K_[:,1]): poe('assunto','subtema '+str(nm.get(f'1_{a}')),K_[:,1]==a)
    [poe('assunto',n,Pr[:,j]) for j,n in enumerate(('certeza do tema','certeza do subtema','certeza do tema fino'))]; d=B.F[:,0]; ld=np.log(np.clip(d,1,900)); poe('dur','duracao',ld); poe('dur','foto',d<=0); [poe('dur',n,(d>a)&(d<=b)) for a,b,n in((0,7,'ate 7 s'),(7,10,'7 a 10 s'),(10,15,'10 a 15 s'),(15,20,'15 a 20 s'),(20,30,'20 a 30 s'),(30,45,'30 a 45 s'),(45,60,'45 a 60 s'),(60,90,'60 a 90 s'),(90,180,'90 a 180 s'),(180,1e9,'mais de 3 min'))]; poe('dur','resto da divisao por 15 s',(d%15)/15)
    w,h=B.F[:,1],B.F[:,2]; p=w/np.maximum(h,1); dw=(np.nan_to_num(B.F[:,5])+2)%7; [poe('forma',n,v) for n,v in(('largura / altura',p),('em pe',p<.7),('quase quadrado',(p>=.7)&(p<1.05)),('deitado',p>=1.05),('imagem grande',w>=1000),('dia da semana sen',np.sin(2*np.pi*dw/7)),('dia da semana cos',np.cos(2*np.pi*dw/7)),('fim de semana',dw>=5))]; [poe('forma','envio '+a,B.F[:,4]==j) for j,a in enumerate(UT)]; [poe('forma',f'som tipo {a}',B.F[:,3]==a) for a in(9,4,8,7)]
    C,S=pickle.load(open(k('leg.pkl'),'rb')); J=[list(zip(C[a:a+20000],S[a:a+20000])) for a in range(0,B.N,20000)]; O=paralelo(SB._lote_zh,J,nproc); A1=np.vstack([o[0] for o in O]); A2=np.vstack([o[1] for o in O]); del O; [poe('texto',n,A1[:,j]) for j,n in enumerate(list(PZ)+['CAPA '+a for a in TZ])]; [poe('estilo',n,A2[:,j]) for j,n in enumerate(NZ)]; q=np.vstack(paralelo(SB._trama_zh,[(j,0) for j in J],nproc)); [poe('trama',n,q[:,j]) for j,n in enumerate(NTK)]
    for j in range(40): v=np.asarray(E[:,j],np.float32).copy(); v[vz]=np.nan; poe('sentido',f'sentido {j}',v)
    if comtom:
        TT=pickle.load(open(k('txt.pkl'),'rb')); uq,iv=np.unique(np.array([t[:160] for t in TT],dtype=object).astype(str),return_inverse=True); t=tom(list(uq)+CONCK,nproc); c=t[-len(CONCK):]; t=t[:-len(CONCK)]; L=Z['L'].ravel(); tm=t[np.unique(iv[L])]; m=tm.mean(0); w_,v_=np.linalg.eigh(np.cov((tm-m).T)); s=t@c.T; s-=s.mean(1,keepdims=True); a=((t-m)@v_[:,::-1][:,:40]); sinal=1; [poe('tom',f'tom {j}',np.where(vz,np.nan,a[iv,j])) for j in range(40)]; [poe('tom','parece: '+n,np.where(vz,np.nan,s[iv,j])) for j,n in enumerate(CONCK)]
    np.save(k(f),X); diz('linhas prontas',X.shape,'vazias',[n for j,n in enumerate(N) if not np.isfinite(X[:2000,j]).any()][:6]); return np.load(k(f),mmap_mode='r'),N,G,Z
if __name__=='__main__':
    import lightgbm as lgb; n=g.processos; X,N,G,Z=tudo_linhas(n,bool(g.tom)); B=Kuai(); x,g0,r=B.taxa(ALVOS[ALVO]); mu=B.pl*r; bom=mu>=3; Y=np.clip(np.log((x+r*1000)/(B.pl+1000)/r),-2.5,3); y2=(x>=2*mu)&(x>=10)&((x-mu)/np.sqrt(mu+1)>=3); fd=B.fold[B.can]; peso=mu/(mu+5); d=Dados(); L=Z['L'][d.k].ravel(); Zx=Z['X'][(d.k[:,None]*Q+np.arange(Q)[None]).ravel()].astype(np.float32); us=[j for j,q in enumerate(G) if g.tom or q!='tom']; suf='_tom' if g.tom else ''; res,O={}, {}; imp=np.zeros(len(us))
    P_=lambda ob:dict(verbose=-1,num_threads=n,learning_rate=.05,num_leaves=31,min_data_in_leaf=300,feature_fraction=.35,bagging_fraction=.7,bagging_freq=1,lambda_l2=20,objective=ob,max_bin=63)
    if g.prova:   # mesmas contas do OOF, nota = media delas (como no prova_final.py); na parte 4 so grava, nao mede
        ens=g.prova=='ensaio'; treino=[0,1,2] if ens else [0,1,2,3]; k4=np.where(Z['fold']==4)[0]; Zp=Zx[d.linhas(d.fd==3)] if ens else Z['X'][(k4[:,None]*Q+np.arange(Q)[None]).ravel()].astype(np.float32); diz('prova',g.prova,'mesas',len(Zp)//Q)
        for alvo,ob,yy,ww in(('taxa','huber',Y,peso),('dobro','binary',y2.astype(float),None)):
            o=np.zeros(len(Zp))
            for f in treino: a=np.where(bom&(fd!=f)&np.isin(fd,treino))[0]; m=lgb.train(P_(ob),lgb.Dataset(np.asarray(X[a][:,us],np.float32),yy[a],weight=None if ww is None else ww[a]),g.arvores); s=m.predict(Zp[:,us]); o+=(s-s.mean())/(s.std()+1e-9)
            o=(o/len(treino)).astype(np.float32); fn=os.path.join(EB.OOF,f'prova_{g.prova}_grande{suf}_{alvo}.npy'); np.save(fn,o); diz('gravado',fn,o.shape)
            if ens: diz(alvo,'ensaio na parte 3',round(par(o),4))
        raise SystemExit(0)
    for alvo,ob,yy,ww in(('taxa','huber',Y,peso),('dobro','binary',y2.astype(float),None)):
        o=np.zeros(len(d.y),np.float32)
        for f in range(4):
            a=np.where(bom&(fd!=f)&(fd<4))[0]; b=d.linhas(d.fd==f); P=P_(ob); m=lgb.train(P,lgb.Dataset(np.asarray(X[a][:,us],np.float32),yy[a],weight=None if ww is None else ww[a]),g.arvores); s=m.predict(Zx[b][:,us]); o[b]=(s-s.mean())/(s.std()+1e-9); imp+=m.feature_importance('gain')/m.feature_importance('gain').sum()
        O[alvo]=o; res[alvo]=dict(acerto=par(o),topo=topo(o),nossa=par(o,d.nossa),partes=[par(o[d.linhas(d.fd==f)]) for f in range(4)]); diz(alvo,res[alvo]); np.save(os.path.join(EB.OOF,f'grande{suf}_{alvo}.npy'),o)
    s=sum(O.values()); res['juntas']=dict(acerto=par(s),topo=topo(s),nossa=par(s,d.nossa)); diz('juntas',res['juntas']); q=np.argsort(-imp); EB.grava('grande'+suf,dict(linhas=int((bom&(fd<4)).sum()),resultado=res,importancia=[(round(float(imp[j]/imp.sum()*100),2),G[us[j]],N[us[j]]) for j in q[:80]]))
