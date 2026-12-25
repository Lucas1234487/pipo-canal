# Correlacao implicita: dois videos parecidos (de canais diferentes ou do mesmo) vao bem juntos?
import numpy as np,pandas as pd
d=pd.read_pickle('/tmp/ml/pronto.pkl').sort_values(['channel_id','t']).reset_index(drop=True); E=np.load('/tmp/ml/emb_titulo.npy').astype(np.float32)[d.i.values]
g=d.groupby('channel_id').y; z=((d.y-g.transform('mean'))/g.transform('std')).clip(-3,3).values.astype(np.float32); c=d.channel_id.astype('category').cat.codes.values; nc=c.max()+1; t=(d.t.values.astype('datetime64[s]').astype(float)/86400).astype(np.float32)
rng=np.random.default_rng(1); I=np.sort(rng.choice(len(d),24000,replace=False)); SB=np.array([.1,.2,.3,.4,.5,.6,.7,.8,.9,.985],np.float32); TB=np.array([3,14,60],np.float32)
S=np.zeros((nc,2,4,11)); N=np.zeros((nc,2,4,11))
for a in range(0,len(I),400):
    ix=I[a:a+400]; s=E[ix]@E.T; b=np.searchsorted(SB,s); dt=np.searchsorted(TB,np.abs(t[ix][:,None]-t[None])); same=(c[ix][:,None]==c[None]); pr=z[ix][:,None]*z[None]; s=None
    np.put_along_axis(b,ix[:,None],0,1); pr[np.arange(len(ix)),ix]=0; same2=same.copy(); same2[np.arange(len(ix)),ix]=False
    k=(((np.where(same2,0,1)*4+dt)*11+b)); 
    for q in range(len(ix)): 
        v=np.bincount(k[q],pr[q],88).reshape(2,4,11); n=np.bincount(k[q],minlength=88).reshape(2,4,11); S[c[ix[q]]]+=v; N[c[ix[q]]]+=n
R=np.random.default_rng(2); K=[R.integers(0,nc,nc) for _ in range(300)]
lab=['<.1','.1-.2','.2-.3','.3-.4','.4-.5','.5-.6','.6-.7','.7-.8','.8-.9','.9-.985','igual']
for q,nome in((0,'MESMO CANAL'),(1,'CANAIS DIFERENTES')):
    print('\n##',nome,'(correlacao do desempenho entre pares; * = intervalo de 95% nao cruza zero)')
    for j,tb in enumerate(('ate 3 dias','3 a 14 dias','14 a 60 dias','mais de 60')):
        L=[]
        for b in range(11):
            n=N[:,q,j,b].sum()
            if n<800: L.append('   -   '); continue
            r=S[:,q,j,b].sum()/n; bo=[S[k,q,j,b].sum()/max(N[k,q,j,b].sum(),1) for k in K]; lo,hi=np.percentile(bo,[2.5,97.5]); L.append(f'{r:+.3f}{"*" if lo*hi>0 else " "}')
        print(f'  {tb:13s}',' '.join(f'{l}:{x}' for l,x in zip(lab,L)))
