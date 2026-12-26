import numpy as np,subprocess,time
t0=time.time(); T=np.load('frase_ids.npz')['T']; N=len(T); nv=82795
T=np.sort(T,1)[:,::-1].copy(); T[:,1:][T[:,1:]==T[:,:-1]]=-1                       # tira repetidas
n=np.bincount(T[T>=0].ravel(),minlength=nv); ok=(n>=40)&(n<=.03*N); print('palavras usadas',ok.sum(),'| cortadas por comuns demais',(n>.03*N).sum())
M=np.where((T>=0)&ok[np.maximum(T,0)],T,-1); K=24; M=np.sort(M,1)[:,::-1][:,:K].astype(np.int32); M.tofile('/tmp/r11/T.bin'); print('palavras por video',(M>=0).sum(1).mean(),round(time.time()-t0))
print(subprocess.run(['/tmp/r11/raro','/tmp/r11/T.bin',str(N),str(K),str(nv),'15','/tmp/r11/O.bin'],capture_output=True,text=True).stdout,round(time.time()-t0)); O=np.fromfile('/tmp/r11/O.bin',np.float32).reshape(N,4)
A=np.load('alvo.npz'); sel=A['sel']; pos=np.where(sel,np.cumsum(sel)-1,-1); L=np.load('amostra_estouro_v2.npz')['L']; f=A['fold'][L[:,0]]; L=L[f<4]; P=pos[L]; print('mesas (canais abertos)',len(P),'linhas fora',(P<0).sum()); Y=A['y'][L]; print('certo na 1a posicao',Y[:,0].mean(),Y[:,1:].mean())
g=np.random.default_rng(0); X=O[P]; bom=np.isfinite(X[...,0]).all(1); X=X[bom]; print('mesas com texto suficiente nos 6',len(X))
def ordem(x): r=x+g.random(x.shape)*1e-6; return np.argsort(np.argsort(r,1),1)[:,0]
def mostra(nome,x):
    o=ordem(x); h=np.bincount(o,minlength=6)/len(o); z=(h-1/6)/np.sqrt(1/6*5/6/len(o)); print(f'{nome:<40}',' '.join(f'{100*a:5.1f}%({b:+.1f})' for a,b in zip(h,z)),'| ganha de',round(100*o.mean()/5,1),'%')
print('posicao do que estourou entre os 6 do canal (do menor para o maior; sorte = 16,7%)')
mostra('quanto o par tipico e comum (mediana)',X[...,0]); mostra('quanto o par mais raro e comum (10%)',X[...,1]); mostra('fatia de pares nunca vistos',X[...,2]); mostra('numero de palavras',X[...,3])
m=X[...,0]>np.median(X[...,0],1)[:,None]; r=X[...,1]<np.median(X[...,1],1)[:,None]
for a,na in((1,'comum'),(0,'incomum')):
    for b,nb in((1,'com par raro'),(0,'sem par raro')):
        z=(m==a)&(r==b); ob=z[:,0].sum(); es=z.sum()/6; print(f'base {na:<8}{nb:<14} {z.sum():6d} videos, chance de estourar contra o costume {ob/es:.2f} +- {np.sqrt(ob)/es:.2f}')
np.savez('/tmp/r11/raro.npz',O=O)
