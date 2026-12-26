"""Tres ideias de fora medidas nas mesas do TikTok: combinacao rara dentro do comum, diferenca na medida certa, explorar antes de focar.
Precisa de O.bin, feito por raro.py + raro.c (contagem de pares de palavras). Resultado em IDEIAS_DE_FORA.md. Rodar na pasta com alvo.npz e frase_ids.npz."""
import numpy as np,time,sys
t0=time.time(); g=np.random.default_rng(0); A=np.load('alvo.npz'); full=np.where(A['sel'])[0]; N=len(full); fold=A['fold'][full]; raz=(A['fin']/np.maximum(A['b'],1))[full]; y=A['y'][full]
L=np.load('amostra_estouro_v2.npz')['L']; L=L[fold[L[:,0]]<4]; O=np.fromfile('/tmp/r11/O.bin',np.float32).reshape(N,4); print('mesas',len(L))
def ordem(x): return np.argsort(np.argsort(x+g.random(x.shape)*1e-7*np.nanstd(x),1),1)[:,0]
def mostra(nome,x):
    b=np.isfinite(x).all(1); x=x[b]; o=ordem(x); h=np.bincount(o,minlength=6)/len(o); z=(h-1/6)/np.sqrt(1/6*5/6/len(o)); e=(np.isin(o,(0,5)).mean()-1/3)/np.sqrt(2/9/len(o)); print(f'{nome:<50}',' '.join(f'{100*a:4.1f}({c:+.1f})' for a,c in zip(h,z)),f'| ganha de {100*o.mean()/5:.1f}% | pontas {100*np.isin(o,(0,5)).mean():.1f}% (sorte 33,3; {e:+.1f}) n={len(o)}')
print('--- 1. combinacao rara dentro do comum. Posicao do que estourou, do menor ao maior; sorte 16,7')
X=O[L]; mostra('par tipico: quanto e comum',X[...,0]); mostra('par mais raro: quanto e comum',X[...,1]); mostra('fatia de pares nunca vistos',X[...,2])
b=np.isfinite(X[...,0]).all(1); Z=X[b]; m=Z[...,0]>np.median(Z[...,0],1)[:,None]; r=Z[...,1]<np.median(Z[...,1],1)[:,None]
for a,na in((1,'comum'),(0,'incomum')):
    for c,nc in((1,'com par raro'),(0,'sem par raro')): z=(m==a)&(r==c); ob=z[:,0].sum(); es=z.sum()/6; print(f'   base {na:<8} {nc:<13} {z.sum():6d} videos: {ob/es:.2f} +- {np.sqrt(ob)/es:.2f}')
z=np.load('frase_ids.npz'); T,V=z['T'],z['V'].astype(np.float32); n=np.bincount(T[T>=0].ravel(),minlength=len(V)); w=1e-3/(1e-3+n/N); V*=w[:,None]; U=np.zeros((N,64),np.float32); amo=g.choice(N,20000,replace=False)
def med(i): t=T[i]; k=t>=0; e=(V[np.maximum(t,0)]*k[...,None]).sum(1); return e/np.maximum(k.sum(1),1)[:,None]
S=med(amo); mu=S.mean(0); _,_,W=np.linalg.svd(S-mu,full_matrices=False); W=W[:64].T
for a in range(0,N,20000): U[a:a+20000]=(med(np.arange(a,min(a+20000,N)))-mu)@W
U/=np.maximum(np.linalg.norm(U,axis=1),1e-6)[:,None]; tem=(T>=0).sum(1)>=4; print('frases prontas',round(time.time()-t0),'s')
print('--- 2. diferenca na medida certa: parecenca com o que bombou nos outros canais')
hit=np.where((raz>=3)&(fold<4)&tem)[0]; H=g.choice(hit,min(24000,len(hit)),replace=False); q=L.ravel(); C=np.zeros(len(q),np.float32); cen=np.zeros(len(q),np.float32); UH=U[H]; perto=np.abs(q[:,None]-0)
for a in range(0,len(q),2000):
    D=U[q[a:a+2000]]@UH.T; D[np.abs(q[a:a+2000][:,None]-H[None])<400]=-1; D.partition(D.shape[1]-50,1); C[a:a+2000]=D[:,-50:].mean(1)
cen=(U[q]@UH.mean(0)); ok=tem[q].reshape(L.shape).all(1); mostra('parecido com os 50 mais proximos que bombaram',np.where(ok[:,None],C.reshape(L.shape),np.nan)); mostra('parecido com a media do que bombou',np.where(ok[:,None],cen.reshape(L.shape),np.nan))
print('--- 3. explorar antes: variedade dos 20 videos anteriores do canal'); 
def var_ant(i,k): j=i[:,None]-np.arange(1,k+1); s=U[np.maximum(j,0)].mean(1); return 1-np.linalg.norm(s,axis=1)
cs=np.concatenate([np.zeros((1,64)),np.cumsum(U.astype(np.float64),0)]); 
def variedade(i,a,b): lo,hi=np.maximum(i-b,0),np.maximum(i-a,0); return 1-np.linalg.norm((cs[hi]-cs[lo])/np.maximum(hi-lo,1)[:,None],axis=1)
v1=variedade(q,1-1,5).reshape(L.shape); v2=variedade(q,5,25).reshape(L.shape); mostra('variedade dos 5 anteriores',v1); mostra('variedade do 6o ao 25o anterior',v2); mostra('explorou antes e focou agora (diferenca)',v2-v1); print(round(time.time()-t0),'s')
