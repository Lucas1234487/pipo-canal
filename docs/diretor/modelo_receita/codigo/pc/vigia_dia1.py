"""Alarme do 1o dia: com os numeros do fim do 1o dia (views, curtidas, comentarios, envios, salvos), quais videos que ainda NAO bombaram vao bombar depois?
Serve para decidir onde gastar a continuacao. Acha nas partes 0 a 2, confere na 3. Uso: python vigia_dia1.py"""
import os; os.environ['ALVO']='estouro'
from algoritmo import *
if __name__=='__main__':
    import lightgbm as lgb,estouro_busca as EB; B=Base(); A=np.load(cam('alvo.npz')); i=np.where(A['sel']&(A['fold']<4))[0]; fd=A['fold'][i]; no_=A['nossa'][i]; b=A['b'][i].astype(float); F=np.maximum(np.asarray(B.P[i,30]),0).astype(float); n=int(os.environ.get('OMP_NUM_THREADS','2')); R={}
    for d in(0,1,2):
        V,X=monta(i,d,B,A,None); X['views contra o costume']=np.log((V+15)/(b+15)); no=list(X); Z=np.column_stack([X[k] for k in no]); ainda=(V<3*b)&(V>=20); est=F>=10*b; tres=F>=3*np.maximum(b,1); tr,te=ainda&(fd<3),ainda&(fd==3); P=dict(verbose=-1,num_threads=n,objective='binary',learning_rate=.04,num_leaves=15,min_data_in_leaf=200,feature_fraction=.8,lambda_l2=20); m=lgb.train(P,lgb.Dataset(Z[tr],est[tr]),200); p=m.predict(Z[te]); m3=lgb.train(P,lgb.Dataset(Z[tr],tres[tr]),200); p3=m3.predict(Z[te])
        base,base3=est[te].mean(),tres[te].mean(); o=np.argsort(-p); o3=np.argsort(-p3); q={}
        for f in(.01,.05,.10,.2): k=int(f*len(p)); q[f'{int(100*f)}% mais fortes']=dict(chance_10x=float(est[te][o[:k]].mean()),vezes_10x=float(est[te][o[:k]].mean()/base),pega_dos_10x=float(est[te][o[:k]].sum()/est[te].sum()),chance_3x=float(tres[te][o3[:k]].mean()),vezes_3x=float(tres[te][o3[:k]].mean()/base3),pega_dos_3x=float(tres[te][o3[:k]].sum()/tres[te].sum()))
        # regra simples, de conta de cabeca: views no dia contra o costume, envio e salvo por view contra a media
        S=np.column_stack([X['views contra o costume'],X['envio'],X['salvo'],X['curtida'],X['comentario']]); S=(S-S[tr].mean(0))/S[tr].std(0); from numpy.linalg import lstsq
        w=np.zeros(5); 
        for _ in range(30): pr=1/(1+np.exp(-(S[tr]@w+np.log(tres[tr].mean()/(1-tres[tr].mean()))))); W=pr*(1-pr); w+=np.linalg.solve((S[tr]*W[:,None]).T@S[tr]+5*np.eye(5),S[tr].T@(tres[tr]-pr)-5*w*0)
        s=S[te]@w; ox=np.argsort(-s); k=int(.1*len(s)); R[f'fim do dia {d}']=dict(ainda_nao_bombaram=int(ainda.sum()),chance_normal_10x=float(base),chance_normal_3x=float(base3),**q,regra_simples_10pc=dict(chance_3x=float(tres[te][ox[:k]].mean()),vezes_3x=float(tres[te][ox[:k]].mean()/base3)),pesos_da_regra=dict(zip(('views contra o costume','envio','salvo','curtida','comentario'),[round(float(x),2) for x in w])),canal_pequeno_10pc=dict(chance_3x=float(tres[te&no_][np.argsort(-m3.predict(Z[te&no_]))[:int(.1*(te&no_).sum())]].mean()),normal=float(tres[te&no_].mean()))); print(d,json.dumps(R[f'fim do dia {d}'],ensure_ascii=False,indent=1),flush=True)
    EB.grava('vigia_dia1',R)
