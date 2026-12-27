"""O que faz a pessoa MANDAR o video para alguem (livro Contagious, de Jonah Berger; artigo de Berger e Milkman com 6.956 textos do New York Times).
Aqui: 498 mil videos do TikTok, envio por view de cada um contra o costume do proprio canal, para cada caracteristica do texto, duracao e estilo. Partes 0 a 2 para medir, 3 para conferir; a 4 continua trancada.
Precisa de tt_band.npz (bandeiras do estouro_regras.bandeiras()). Rodar: python3 o_que_se_manda.py"""
import numpy as np,sys; Z=np.load(sys.argv[1] if len(sys.argv)>1 else '/tmp/r12/tt_band.npz',allow_pickle=True); P='/tmp/pm/estouro/'; q=Z['q']; n=len(q); F=np.unpackbits(Z['F'],axis=1)[:,:n].astype(bool); N=[str(x) for x in Z['N']]; G=[str(x) for x in Z['G']]; c=np.unique(Z['c'],return_inverse=True)[1]; fd=Z['fd']
M={k:np.load(P+k+'_count.npy',mmap_mode='r')[q].max(1).astype(float) for k in('play','like','comment','share','collect')}; v=M['play']; ok=v>=1000; nc=np.bincount(c[ok],minlength=c.max()+1); ok&=nc[c]>=10; print('videos',ok.sum(),'canais',len(np.unique(c[ok])))
R={}
for k in('share','collect','comment','like'):
    m=M[k][ok].sum()/v[ok].sum(); l=np.full(n,np.nan); cm=np.bincount(c[ok],M[k][ok])/np.bincount(c[ok],v[ok]).clip(1); K=2000 if k!='like' else 300; cm=np.r_[cm,np.zeros(c.max()+1-len(cm))]; r=(M[k]+K*cm[c]+.02)/(v+K); l[ok]=np.log(r[ok]); s=np.bincount(c[ok],l[ok],minlength=c.max()+1)/np.maximum(nc,1); R[k]=l-s[c]; print(k,'por mil views no total',round(1000*m,2),'| desvio dentro do canal',round(np.nanstd(R[k][ok]),2))
def ef(f,y,m):
    a,b=f&m,~f&m; # dentro do canal: tira a media das bandeiradas no canal
    pc=np.bincount(c[a],minlength=c.max()+1)/np.maximum(np.bincount(c[m],minlength=c.max()+1),1); w=f[m]-pc[c[m]]; d=(w*w).sum(); 
    if d<150: return np.nan,np.nan
    t=(w*y[m]).sum()/d; e=y[m]-t*w; g=np.bincount(c[m],w*e); return t,np.sqrt((g**2).sum())/d
T=[]
for j in range(len(N)):
    if G[j] in('memo','tempo','hist'): continue
    a=ef(F[j],R['share'],ok&(fd<3)); b=ef(F[j],R['share'],ok&(fd==3)); h=[ef(F[j],R[k],ok)[0] for k in('collect','comment','like')]; T.append((N[j],G[j],F[j][ok].mean(),*a,*b,*h))
T=[t for t in T if np.isfinite(t[3]) and np.isfinite(t[5])]; z=[t for t in T if abs(t[3]/t[4])>4 and np.sign(t[3])==np.sign(t[5]) and abs(t[5]/t[6])>1.6]; z.sort(key=lambda t:-t[3]); print(len(T),'caracteristicas,',len(z),'claras e confirmadas\n'); H=f"{'':<44}{'fatia':>6} {'envio':>7} {'confere':>8}   {'salvo':>6} {'coment':>6} {'curtida':>7}"; print(H)
f=lambda t:f'{t[0][:43]:<44}{100*t[2]:5.1f}% {np.exp(t[3]):6.2f}x {np.exp(t[5]):7.2f}x   '+' '.join(f'{np.exp(x):5.2f}x' for x in t[7:])
for t in z[:34]: print(f(t))
print('...'); [print(f(t)) for t in z[-26:]]
