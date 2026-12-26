"""Ideia do Lucas (26/12, 13h19): cada caracteristica no seu melhor neuronio, cada conjunto na sua melhor ML, e uma conta final juntando os especialistas.
Para cada parte da prova, tudo (neuronio, ML do conjunto, conta final) e escolhido so com os canais das outras partes. Uso: ALVO=estouro python especialistas.py --processos 10"""
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import argparse,warnings; warnings.filterwarnings('ignore')
import estouro_busca as EB
from estouro_dados import *
RAPIDAS=(os.environ.get('CONTAS') or 'regressao linear;regressao logistica (escolha entre 6);logistica com curvas;LDA;nucleo por ondas aleatorias;LightGBM').split(';')
def nome(m,g): return f'{m}__{g}.npy'.replace(' ','_').replace('/','_')
def t_melhor(j):
    """para cada parte: o neuronio (tipo, peso, ponto) que foi melhor nas outras 3, e a caracteristica ja passada por ele"""
    d=EB.dados(); x=d.X[:,j]; S,K=[],[]
    for a,f in EB.AT.items():
        for w in((1.,) if a in('reta','modulo','quadrado','log') else (.5,1.,2.,4.)):
            for b in((0,) if a=='reta' else (-2,-1.2,-.6,0,.6,1.2,2)):
                z=f(w*x+b).reshape(-1,Q); g=((z[:,:1]>z[:,1:])+.5*(z[:,:1]==z[:,1:])).mean(1); S.append([g[d.fd==k].mean() for k in range(4)]); K.append((a,w,b))
    S=np.array(S)-.5; o=[]
    for k in range(4):
        tr=[q for q in range(4) if q!=k]; m=S[:,tr].mean(1); pi=np.abs(S[:,tr]*np.sign(m)[:,None]).min(1)*(np.sign(S[:,tr])==np.sign(m)[:,None]).all(1); e=int(np.argmax(np.abs(m)+.5*pi)); a,w,b=K[e]; o.append((a,w,b,float(np.sign(m[e]) or 1),float(abs(m[e])),float(abs(m[0]))))      # a 1a da lista e a propria caracteristica, sem neuronio
    return j,o
def varios(f,T,n):
    if n<=1: return [f(t) for t in T]
    with EB.pool(n) as p: return list(p.imap_unordered(f,T,chunksize=4))
def segundo(d,S,tipo,tr,te,extra=None):
    """conta final: S = notas dos especialistas (linhas x especialistas), ja sem a media da mesa"""
    a,b=d.linhas(tr),d.linhas(te); X,Z=S[a],S[b]; y=d.y[a]; ng=len(a)//Q
    if tipo=='media simples': return Z.mean(1)
    if tipo=='reta': return Z@EB.ridge(X,y-1/Q,30.)
    if tipo=='escolha entre 6': return Z@EB.logit_mesa(X.astype(np.float64),ng,3.,80)
    if tipo=='escolha entre 6 com pares':
        i,j=np.triu_indices(X.shape[1]); f=lambda V:np.hstack([V,V[:,i]*V[:,j]]); A=f(X); m,s=A.mean(0),A.std(0)+1e-9; return ((f(Z)-m)/s)@EB.logit_mesa(((A-m)/s).astype(np.float64),ng,60.,80)
    if tipo=='curvas': q=[np.quantile(X[:,j],[.2,.5,.8]) for j in range(X.shape[1])]; f=lambda V:np.hstack([V]+[np.maximum(V[:,j:j+1]-t[None],0) for j,t in enumerate(q)]); A=f(X); m,s=A.mean(0),A.std(0)+1e-9; return ((f(Z)-m)/s)@EB.logit_mesa(((A-m)/s).astype(np.float64),ng,40.,80)
    if tipo in('arvores','arvores que veem o canal'):
        import lightgbm as lgb; e=extra if tipo!='arvores' else None; f=lambda V,l:V if e is None else np.hstack([V,e[l]]); return lgb.train(dict(verbose=-1,num_threads=1,objective='rank_xendcg',learning_rate=.03,num_leaves=7,min_data_in_leaf=150,feature_fraction=.6,bagging_fraction=.7,bagging_freq=1,lambda_l2=30),lgb.Dataset(f(X,a),y,group=np.full(ng,Q)),180).predict(f(Z,b))
    if tipo=='rede':
        from sklearn.neural_network import MLPClassifier; s=X.std(0)+1e-9; return sum(MLPClassifier((16,),activation='tanh',alpha=.3,learning_rate_init=2e-3,max_iter=12,batch_size=256,random_state=r).fit(X/s,y).predict_proba(Z/s)[:,1] for r in range(3))
FINAIS=['media simples','reta','escolha entre 6','escolha entre 6 com pares','curvas','arvores','arvores que veem o canal','rede']
def cent(v): M=v.reshape(-1,Q).astype(np.float64); M=M-M.mean(1,keepdims=True); return (M/(M.std()+1e-9)).ravel()
def mede(d,o): return dict(acerto=par(o),topo=topo(o),nossa=par(o,d.nossa),partes=[par(o[d.linhas(d.fd==k)]) for k in range(4)])
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-2)); g=a.parse_args(); EB.prepara(g.processos); d=EB.dados(); n=g.processos; R={}
    falta=[(m,q) for q in d.grupos for m in RAPIDAS if not os.path.exists(os.path.join(EB.OOF,nome(m,q)))]
    if falta: diz('contas que faltam',len(falta)); EB.corre(EB.t_disputa,falta,n,'conta de cada conjunto')
    N={q:[(f[:-4].split('__')[0],np.load(os.path.join(EB.OOF,f))) for f in sorted(os.listdir(EB.OOF)) if f.endswith(f'__{q}.npy')] for q in d.grupos}; N={q:[(m,cent(o)) for m,o in L if np.isfinite(o).all() and len(o)==len(d.y)] for q,L in N.items()}; AC={q:np.array([[par(o[d.linhas(d.fd==k)]) for k in range(4)] for _,o in L]) for q,L in N.items()}
    estado=None
    try: ex=Dados(['dur'],estado=True); estado=ex.X[:,ex.gr=='estado']
    except Exception as e: diz('sem estado do canal',repr(e)[:80])
    # 1) especialistas: melhor ML de cada conjunto (ou as 3 melhores), escolhida fora da parte
    for quantas in(1,3,99):
        E=np.zeros((4,len(d.y),len(d.grupos))); esc={}
        for k in range(4):
            tr=[q for q in range(4) if q!=k]
            for i,q in enumerate(d.grupos): m=AC[q][:,tr].mean(1); t=np.argsort(-m)[:quantas]; E[k,:,i]=cent(sum(N[q][j][1] for j in t)); esc.setdefault(q,[]).append([N[q][j][0] for j in t[:3]])
        if quantas==1: R['melhor ML de cada conjunto']=esc
        for tipo in FINAIS:
            if tipo=='arvores que veem o canal' and estado is None: continue
            o=np.zeros(len(d.y))
            for k in range(4): s=np.asarray(segundo(d,E[k],tipo,d.fd!=k,d.fd==k,estado),float); o[d.linhas(d.fd==k)]=(s-s.mean())/(s.std()+1e-9)
            c=f'especialistas ({"a melhor ML" if quantas==1 else "as 3 melhores" if quantas==3 else "todas"} de cada conjunto), conta final: {tipo}'; R[c]=mede(d,o); np.save(os.path.join(EB.OOF,f'esp{quantas}_{tipo.replace(" ","_")}.npy'),o.astype(np.float32)); diz(f'{c:95s}',{x:round(v,4) if not isinstance(v,list) else [round(z,3) for z in v] for x,v in R[c].items()})
    EB.grava('especialistas',R)
    if os.environ.get('NEURONIOS')=='0': diz('PRONTO (so especialistas)'); raise SystemExit(0)
    # 2) cada caracteristica no seu melhor neuronio, depois as MLs por cima
    f=os.path.join(EB.OOF,'..',f'neuronio_escolhido_{ALVO}{os.environ.get("RODADA","")}.json')
    if os.path.exists(f): J=json.load(open(f))
    else: J=sorted(varios(t_melhor,list(range(d.F)),n)); json.dump(J,open(f,'w'))
    import collections as co; R['neuronios mais usados']=co.Counter(o[0][0] for _,o in J).most_common(); ms=EB.modelos(); X0,C0,F0=d.X,d.C,d.F; f=os.path.join(EB.OOF,'..','x.tmp')
    def passa(k,modo):   # a caracteristica depois do neuronio, com o neuronio escolhido sem ver a parte k
        T=np.empty(X0.shape,np.float32); usa=np.ones(F0,bool)
        for j,o in J:
            at,w,b,s,g1,g0=o[k]; z=s*EB.AT[at](w*X0[:,j]+b); T[:,j]=(z-z.mean())/(z.std()+1e-6); usa[j]=g1-g0>=.004
        if modo=='troca': return T
        if modo=='troca so onde a curva ganha': return np.where(usa[None],T,X0)
        return np.hstack([X0,T[:,usa]])
    for modo in('troca','troca so onde a curva ganha','original + neuronio onde ganha'):
        for m in('regressao linear','regressao logistica (escolha entre 6)','LDA','LightGBM'):
            o=np.zeros(len(d.y))
            try:
                for k in range(4): d.X=passa(k,modo); d.F=d.X.shape[1]; d.C=centra(d.X.reshape(d.ng,Q,-1)).reshape(d.ng*Q,-1); s=np.asarray(ms[m](d,d.linhas(d.fd!=k),d.linhas(d.fd==k),np.arange(d.F)),float); o[d.linhas(d.fd==k)]=(s-s.mean())/(s.std()+1e-9)
            except Exception as e: diz('pulou',m,repr(e)[:100]); d.X,d.C,d.F=X0,C0,F0; continue
            d.X,d.C,d.F=X0,C0,F0; c=f'neuronio por caracteristica ({modo}), depois {m}'; R[c]=mede(d,o); np.save(os.path.join(EB.OOF,f'neu{len(modo)}_'+nome(m,'tudo')),o.astype(np.float32)); diz(f'{c:95s}',{x:round(v,4) if not isinstance(v,list) else [round(z,3) for z in v] for x,v in R[c].items()}); EB.grava('especialistas',R)
    EB.grava('especialistas',R); diz('PRONTO')
