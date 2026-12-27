"""O mesmo video postado duas vezes: quanto do resultado e do video, quanto e sorte, e se vale repostar.
Ideia do Music Lab (Salganik, Dodds e Watts, Science 2006): 14.341 pessoas, 48 musicas, 8 mundos paralelos; a mesma musica vai bem num mundo e mal no outro.
Aqui o mundo paralelo e a repostagem: mesmo canal, mesma frase (6+ palavras), usada exatamente 2 vezes, 1 dia ou mais depois. TikTok, partes 0 a 3; a parte 4 continua trancada.
y = log(views / costume do canal). r = correlacao entre a 1a e a 2a vez = fatia do resultado que e do video. Rodar: python3 repostar.py"""
import numpy as np,time; t0=time.time(); g=np.random.default_rng(0); P='/tmp/pm/estouro/'
A=np.load(P+'alvo.npz'); C=np.load(P+'chave.npz'); full=np.where(A['sel'])[0]; fold=A['fold'][full]; au=C['au'][full]; ct=C['ct'][full].astype('int64')/86400; T=np.load(P+'frase_ids.npz')['T']; nt=(T>=0).sum(1); nz=A['nossa'][full]; h=np.zeros(len(T),np.uint64)
for j in range(T.shape[1]): h=h*np.uint64(1000003)+(T[:,j].astype(np.int64)+7).astype(np.uint64)
v,li=(np.load(P+k+'_count.npy',mmap_mode='r')[full][:,:15].max(1).astype(float) for k in('play','like')); ini=np.r_[0,np.where(np.diff(au))[0]+1,len(au)]; tam=np.diff(ini); n=np.repeat(tam,tam)
loo=lambda l:l-(np.repeat(np.add.reduceat(l,ini[:-1]),tam)-l)/np.maximum(n-1,1)
y=np.clip(np.log(np.maximum(A['fin'][full],1)/np.maximum(A['b'][full],1)),-3.5,3.5); lk=loo(np.log((li+.5)/np.maximum(v,1)))
def grupo(*c):
    k=np.zeros(len(c[0]),np.int64)
    for x in c: _,i=np.unique(x,return_inverse=True); _,k=np.unique(k*(i.max()+1)+i,return_inverse=True)
    return k
i=np.where((fold<4)&(v>=500)&(nt>=6)&np.isfinite(y))[0]; k=grupo(au[i],h[i]); q=np.bincount(k); o=np.lexsort((ct[i],k)); i,k=i[o],k[o]; j=np.where((k[1:]==k[:-1])&(q[k[1:]]==2))[0]; a,b=i[j],i[j+1]; d=ct[b]-ct[a]; m=d>=1; a,b,d=a[m],b[m],d[m]; print(len(a),'repostagens em',len(np.unique(au[a])),'canais, de 1 a',int(d.max()),'dias depois')
I,O=[],[]
for z,(p,s) in enumerate(zip(b,a)):      # comparacao: os outros videos do canal na mesma epoca (5 antes e 5 depois da 2a vez)
    for e in range(-5,6):
        r=p+e
        if e and 0<=r<len(au) and au[r]==au[p] and r!=s and np.isfinite(y[r]): I.append(r); O.append(z)
I,O=np.array(I),np.array(O)
def sorteio(m,f,B=1000):
    z=np.where(m)[0]; c=np.unique(au[a[z]],return_inverse=True)[1]; ix=[z[c==u] for u in range(c.max()+1)]; return f(z),np.array([f(np.concatenate([ix[u] for u in g.integers(0,len(ix),len(ix))])) for _ in range(B)]),len(ix)
print('\n--- quanto do resultado e do video'); cor=lambda z:np.corrcoef(y[a[z]],y[b[z]])[0,1]; r,B,nc=sorteio(d>0,cor); viz=I[np.unique(O,return_index=True)[1]]; pz=O[np.unique(O,return_index=True)[1]]
print(f'views, 1a vez x 2a vez: correlacao {r:.2f} (margem {np.quantile(B,.05):.2f} a {np.quantile(B,.95):.2f}) | com outro video da mesma epoca: {np.corrcoef(y[a[pz]],y[viz])[0,1]:.2f} | curtida por view: {np.corrcoef(lk[a],lk[b])[0,1]:.2f}')
def teto(r,p=.13):   # acerto maximo ao apontar qual bombou (3x+), para quem soubesse tudo do video
    c,e=g.normal(size=300000),g.normal(size=300000); w=np.sqrt(r)*c+np.sqrt(1-r)*e; t=w>=np.quantile(w,1-p); s=np.sort(c[~t]); return 100*np.mean(np.searchsorted(s,c[t])/len(s))
print(f'teto de quem soubesse tudo do video: {teto(r):.0f}% ({teto(np.quantile(B,.05)):.0f} a {teto(np.quantile(B,.95)):.0f}%). O nosso modelo de texto, duracao e historico faz 64,9% (68,2% em canal do nosso tamanho)')
for alvo in(.649,.682): x=np.linspace(.01,.6,60); f=[teto(z) for z in x]; w=float(np.interp(100*alvo,f,x)); print(f'   {100*alvo:.1f}% equivale a explicar {100*w:.0f}% do resultado, de {100*r:.0f}% possiveis')
print('\n--- vale repostar? chance de passar de 3x o costume'); L=np.log(3); hv=np.bincount(O,y[I]>=L,minlength=len(a)); nv=np.bincount(O,minlength=len(a)); hb=(y[b]>=L).astype(float)
def par(z): z=z[nv[z]>0]; return hb[z].mean(),(hv[z]/nv[z]).mean()
for nome,m in(('a 1a vez passou de 3x',y[a]>=L),('   repostado em 1 a 7 dias',(y[a]>=L)&(d<7)),('   repostado depois de 7 dias',(y[a]>=L)&(d>=7)),('   canal do nosso tamanho',(y[a]>=L)&nz[a]),('a 1a vez fez de 1,5 a 3x',(y[a]>=np.log(1.5))&(y[a]<L)),('a 1a vez fez o de sempre (0,67 a 1,5x)',(y[a]>=np.log(.67))&(y[a]<np.log(1.5))),('a 1a vez foi mal (abaixo de 0,67x)',y[a]<np.log(.67))):
    p,B,nc=sorteio(m,par); R=B[:,0]/np.maximum(B[:,1],1e-3); print(f'{nome:<42}{m.sum():4d} casos, {nc:3d} canais | {100*p[0]:4.1f}% contra {100*p[1]:4.1f}% dos outros da epoca = {p[0]/p[1]:.1f}x ({np.quantile(R,.05):.1f} a {np.quantile(R,.95):.1f}) | mediana {np.exp(np.median(y[b[m]])):.2f}x')
print(round(time.time()-t0),'s')
