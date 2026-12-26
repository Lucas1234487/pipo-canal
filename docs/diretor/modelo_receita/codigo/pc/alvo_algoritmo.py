"""Teste da ideia do Lucas (26/12, 12h06): em vez de treinar para adivinhar a view final, treinar para adivinhar o que o algoritmo premia.
Cada alvo treina a mesma conta, com os mesmos 500 mil videos, e a prova e sempre a mesma: achar o estouro nas mesas de canais que nao participaram.
Uso: ALVO=estouro python alvo_algoritmo.py --processos 8"""
import os,sys,argparse
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); a.add_argument('--arvores',type=int,default=350); g=a.parse_args()
import estouro_busca as EB
from estouro_dados import *
from estouro_grande import matriz,das_mesas
if __name__=='__main__':
    import lightgbm as lgb; g_memo_tudo(g.processos); d=Dados(['dur']); X,N,G,Y,fd,can=matriz(1.,False); Z=das_mesas(d,N,G); X=X.astype(np.float32); A=np.load(cam('alvo.npz')); R=np.where(A['sel'])[0]; i=R[A['fold'][R]<4]; B=Base(); diz('treino',X.shape); P=np.maximum(np.asarray(B.P[i]),0).astype(np.float64); b=A['b'][i].astype(float); est=np.load(cam('estado_tudo.npy'),mmap_mode='r')[A['fold'][R]<4]; ix=N_EST2.index
    def taxa(M,dia,k_): V=P[:,dia]; x=np.minimum(np.maximum(np.asarray(M[i,dia]),0).astype(float),V+1); r=x.sum()/V.sum(); y=np.log((x+r*150)/(V+150)); m=np.asarray(est[:,ix(k_)],float); y=y-np.where(np.isfinite(m),m,np.nanmedian(m)); return np.clip(y-np.nanmedian(y),*np.nanpercentile(y-np.nanmedian(y),[.5,99.5]))
    S1={n:taxa(M,1,k_) for n,M,k_ in(('curtida',B.L,'curtida/view'),('comentario',B.C,'comentario/view'),('envio',B.S,'envio/view'),('salvo',B.K,'salvo/view'))}; S14={n:taxa(M,14,k_) for n,M,k_ in(('curtida',B.L,'curtida/view'),('comentario',B.C,'comentario/view'),('envio',B.S,'envio/view'),('salvo',B.K,'salvo/view'))}
    l1=np.clip(np.log((P[:,1]+15)/(b+15)),-3,4); l0=np.clip(np.log((P[:,0]+15)/(b+15)),-4,4); emp=np.clip(np.log((P[:,14]-P[:,1]+15)/(P[:,1]+15)),-3,4); W1=np.column_stack([l0,l1,*S1.values(),np.log(b+20),np.log(np.nan_to_num(A['f0'][i])+50),np.log(np.clip(np.nan_to_num(np.asarray(B.du[i],float)),3,600))]); raz=np.clip(np.log(np.maximum(A['fin'][i],1)/np.maximum(b,1)),-3,5)
    pe={'envio':np.log2(1.10),'salvo':np.log2(1.08),'curtida':np.log2(1.03),'comentario':np.log2(1.02)}; T={'razao final (como era)':raz,'3x ou mais (como era)':(raz>=np.log(3)).astype(float),'estouro 10x (como era)':Y['estouro'],'views do 1o dia':l1,'empurrao depois do 1o dia':emp,'nota do algoritmo (so sinais do 1o dia)':sum(pe[n]*S1[n] for n in pe),'nota do algoritmo (sinais dos 14 dias)':sum(pe[n]*S14[n] for n in pe),'envio':S14['envio'],'salvo':S14['salvo'],'curtida':S14['curtida'],'comentario':S14['comentario']}
    O={n:np.zeros(len(d.y),np.float32) for n in [*T,'previsao do algoritmo no 1o dia','previsao do algoritmo no 1o dia (chance de 3x)']}; PR=dict(verbose=-1,num_threads=g.processos,learning_rate=.07,num_leaves=31,min_data_in_leaf=300,feature_fraction=.35,bagging_fraction=.7,bagging_freq=1,lambda_l2=20,max_bin=63)
    for k in range(4):
        a=np.where(fd!=k)[0]; q=d.linhas(d.fd==k); u,v=np.unique(can[a],return_inverse=True); m=np.random.default_rng(k).permutation(len(u))[v]%2; s1,s3=np.zeros(len(a)),np.zeros(len(a))
        for h in(0,1):   # o que o algoritmo faria com os sinais do 1o dia: aprende em metade dos canais e aplica na outra
            e,f=a[m!=h],a[m==h]; s1[m==h]=lgb.train(dict(PR,objective='huber',feature_fraction=.8),lgb.Dataset(W1[e],raz[e]),200).predict(W1[f]); s3[m==h]=lgb.train(dict(PR,objective='binary',feature_fraction=.8),lgb.Dataset(W1[e],(raz[e]>=np.log(3)).astype(float)),200).predict(W1[f],raw_score=True)
        ds=lgb.Dataset(X[a],free_raw_data=False,params=dict(max_bin=63,min_data_in_leaf=300)); ds.construct()
        for n in O:
            y=(s1 if n.endswith('1o dia') and n.startswith('previsao') else s3 if n.startswith('previsao') else np.asarray(T[n],float)[a]); ds.set_label(y); r=lgb.train(dict(PR,objective='binary' if set(np.unique(y[:5000]))<={0.,1.} else 'huber'),ds,g.arvores).predict(Z[q]); O[n][q]=(r-r.mean())/(r.std()+1e-9)
        diz('parte',k,{n[:28]:round(par(o[q]),3) for n,o in O.items()})
    res={n:dict(acerto=par(o),topo=topo(o),nossa=par(o,d.nossa),partes=[par(o[d.linhas(d.fd==k)]) for k in range(4)]) for n,o in O.items()}
    # juntar: pesos escolhidos nas outras 3 partes
    no=list(O); M=np.stack([O[n].reshape(-1,Q) for n in no],-1); M=M-M.mean(1,keepdims=True); M/=M.std((0,1)); y=np.tile(np.r_[1.,np.zeros(Q-1)],d.ng)-1/Q
    def junta(q_):
        o=np.zeros(d.ng*Q)
        for k in range(4): tr=d.fd!=k; C=M[tr][:,:,q_].reshape(-1,len(q_)); w=np.linalg.solve(C.T@C+50*np.eye(len(q_)),C.T@y.reshape(-1,Q)[tr].ravel()); o[d.linhas(d.fd==k)]=(M[~tr][:,:,q_].reshape(-1,len(q_))@w)
        return o
    ve=[0,1,2]; gr={'como era (3 alvos)':ve,'como era + algoritmo':list(range(len(no))),'so os alvos do algoritmo':[j for j in range(len(no)) if j not in ve],'como era + previsao do 1o dia':ve+[len(no)-2,len(no)-1],'como era + envio, salvo, curtida, comentario':ve+[no.index(x) for x in('envio','salvo','curtida','comentario')]}
    for n,q_ in gr.items(): o=junta(q_); res['JUNTO: '+n]=dict(acerto=par(o),topo=topo(o),nossa=par(o,d.nossa),erro=erro(o,d.canal),partes=[par(o[d.linhas(d.fd==k)]) for k in range(4)]); np.save(os.path.join(EB.OOF,'alvoalg_'+str(list(gr).index(n))+'.npy'),o.astype(np.float32))
    for n,v in sorted(res.items(),key=lambda t:-t[1]['acerto']): diz(f"{n:58s} {100*v['acerto']:.2f}% | acha entre 6 {100*v['topo']:.1f}% | canal pequeno {100*v['nossa']:.1f}% | partes {[round(100*x,1) for x in v['partes']]}")
    [np.save(os.path.join(EB.OOF,f'alvo_{j}.npy'),O[n]) for j,n in enumerate(no)]; EB.grava('alvo_algoritmo',res)
