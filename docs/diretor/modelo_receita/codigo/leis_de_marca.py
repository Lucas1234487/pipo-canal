"""Leis de marca medidas em 40 mil canais do Kuaishou.
(1) Dupla penalidade (Ehrenberg; How Brands Grow, Byron Sharp): marca pequena tem menos gente e essa gente e um pouco menos fiel. Aqui: canal pequeno tem menos curtida e menos inscrito por view?
(2) Sobra acima da lei: canal que tem mais curtida do que o tamanho dele pede cresce depois?
(4) Foco (The Bestseller Code): canal de um assunto so cresce mais?
(3) New Coke (metrica do gole contra a da lata inteira): gancho forte com conteudo fraco atrapalha o video seguinte?
Partes 0 a 2 para medir, parte 3 para conferir; a parte 4 continua trancada. Rodar: python3 leis_de_marca.py"""
import numpy as np,time; from scipy.stats import rankdata; t0=time.time(); g=np.random.default_rng(0); Q='/tmp/pm/estouro/seguir_1k/'
z=np.load(Q+'esc.npz'); w,can,fc=z['w'],z['can'],z['fold']; N=np.asarray(np.load(Q+'num.npy',mmap_mode='r')[w],np.float64); F=np.asarray(np.load(Q+'forma.npy',mmap_mode='r')[w]); o=np.lexsort((np.arange(len(w)),F[:,5],can)); N,F,can=N[o],F[o],can[o]; ok=(N[:,2]>=50)&np.isfinite(F[:,5])&(fc[can]<4)&(F[:,0]>=5)&(F[:,0]<=300); N,F,can=N[ok],F[ok],can[ok]
ini=np.r_[0,np.where(np.diff(can))[0]+1,len(can)]; tam=np.diff(ini); C=dict(curtida=8,comentario=9,inscrito=10,envio=11,salvo=13,terminou=4,pulo=7,naoquero=14); pl=N[:,2]; print('videos',len(pl),'canais',len(tam))
soma=lambda x:np.add.reduceat(x,ini[:-1])
print('\n=== 1. dupla penalidade: canais com 10+ videos, taxa por faixa de tamanho (views medianas do canal)')
med=np.array([np.median(pl[a:b]) for a,b in zip(ini[:-1],ini[1:])]); gr=tam>=10; T={k:soma(N[:,c])/soma(pl) for k,c in C.items()}; fd=fc[can[ini[:-1]]]
fx=[(50,300),(300,1000),(1000,3000),(3000,10000),(10000,100000),(100000,1e9)]
print(f"{'views medianas':<18}{'canais':>7}"+''.join(f'{k:>12}' for k in C))
for a,b in fx:
    m=gr&(med>=a)&(med<b)
    if m.sum()>30: print(f'{a:>7.0f} a {b:<9.0f}{m.sum():7d}'+''.join(f'{1000*np.median(T[k][m]):12.2f}' for k in C))
x=np.log10(med[gr]); print('dez vezes mais views no canal multiplica a taxa por:',{k:round(float(10**np.polyfit(x,np.log10(np.maximum(T[k][gr],1e-7)),1)[0]),2) for k in C},'(comparacao entre canais)')
# separa tamanho de amostra: conta ruido? usa so canais com 20 mil views no total ou mais
m=gr&(soma(pl)>=20000); x=np.log10(med[m]); print('so canais com 20 mil views somadas ou mais:',{k:round(float(10**np.polyfit(x,np.log10(np.maximum(T[k][m],1e-7)),1)[0]),2) for k in C},m.sum(),'canais')
print('\n=== 2. quem esta acima da lei cresce? metade 1 do canal mede a taxa, metade 2 mostra as views')
A=[];B=[];S=[];R={k:[] for k in C};O=[]
for j in np.where(tam>=12)[0]:
    a,b=ini[j],ini[j+1]; h=(a+b)//2; s=pl[a:h].sum()
    if s<3000: continue
    A.append(np.log(np.median(pl[a:h]))); B.append(np.log(np.median(pl[h:b]))); S.append(s); O.append(j); [R[k].append(np.log((N[a:h,c].sum()+.5)/s)) for k,c in C.items()]
A,B,S,O=map(np.array,(A,B,S,O)); cresce=B-A; d1=np.array([(F[(ini[j]+ini[j+1])//2:ini[j+1],5].mean()-F[ini[j]:(ini[j]+ini[j+1])//2,5].mean()) for j in O]); X0=np.column_stack([np.ones(len(A)),A,A**2,d1]); tira=lambda y:y-X0@np.linalg.lstsq(X0,y,rcond=None)[0]; cz=tira(np.clip(cresce,*np.quantile(cresce,(.01,.99)))); te=fd[O]==3; print(len(A),'canais')
for k in C:
    r=tira(np.array(R[k])); q=lambda m:np.corrcoef(rankdata(r[m]),rankdata(cz[m]))[0,1]; p=np.quantile(r,(.2,.8)); print(f'  {k:<11} acima do normal do tamanho x crescimento: {q(~te):+.3f} (conferencia {q(te):+.3f}) | os 20% de cima cresceram {np.exp(cz[r>=p[1]].mean()-cz[r<=p[0]].mean()):.2f}x os 20% de baixo')
print('\n=== 3. o video de hoje mexe no alcance do proximo? (exibicoes do proximo, contra o costume do canal)')
n=np.repeat(tam,tam); ls=np.log(np.maximum(N[:,1],1)); lp=np.log(pl); loo=lambda l:l-np.repeat(soma(l)/tam,tam)
L={k:loo(np.log((N[:,c]+.5)/pl)) for k,c in C.items()}; L['pulo']=-L['pulo']; yv=loo(lp); ys=loo(ls); i=np.where((can[1:]==can[:-1])&(n[1:]>=10)&(pl[:-1]>=1000))[0]; dd=F[i+1,5]-F[i,5]; i=i[(dd>=0)&(dd<=7)]; te=fc[can[i]]==3; ld=loo(np.log(F[:,0]))
cl=lambda v:np.clip(v,*np.quantile(v,(.005,.995))); K=['views deste','gancho (menos pulo)','terminou','curtida','comentario','envio','salvo','nao quero ver','inscrito','duracao']; X=np.column_stack([cl(v[i]) for v in(yv,L['pulo'],L['terminou'],L['curtida'],L['comentario'],L['envio'],L['salvo'],L['naoquero'],L['inscrito'],ld)]); sd=X.std(0); Y=cl(ys[i+1]); Z=np.column_stack([np.ones(len(i)),X/sd])
def aj(m): return np.linalg.lstsq(Z[m],Y[m],rcond=None)[0][1:]
b=aj(~te); bt=aj(te); u=np.unique(can[i]); gid=np.searchsorted(u,can[i]); XX=np.zeros((len(u),Z.shape[1],Z.shape[1])); XY=np.zeros((len(u),Z.shape[1]))
for c in range(Z.shape[1]):
    XY[:,c]=np.bincount(gid,Z[:,c]*Y,len(u))
    for e in range(Z.shape[1]): XX[:,c,e]=np.bincount(gid,Z[:,c]*Z[:,e],len(u))
BB=np.array([np.linalg.solve(XX[q].sum(0),XY[q].sum(0))[1:] for q in(g.integers(0,len(u),len(u)) for _ in range(200))]).std(0); print(len(i),'pares de videos seguidos,',len(u),'canais. Efeito de 1 desvio, em % de exibicoes do proximo')
for k,a,e,t in zip(K,b,BB,bt): print(f'  {k:<22}{100*(np.exp(a)-1):+6.1f}% +- {100*e:.1f} (conferencia {100*(np.exp(t)-1):+.1f}%)')
# o caso New Coke: gancho acima do costume e termino/curtida abaixo, com as mesmas views
h=X[:,1]>np.quantile(X[:,1],.7); f=(X[:,2]/sd[2]+X[:,3]/sd[3]); lo,hi=np.quantile(f,(.3,.7)); r=Y-X[:,0]/sd[0]*b[0]
for nome,m in(('gancho forte, resto fraco',h&(f<lo)),('gancho forte, resto forte',h&(f>hi)),('gancho fraco, resto forte',(X[:,1]<np.quantile(X[:,1],.3))&(f>hi)),('gancho fraco, resto fraco',(X[:,1]<np.quantile(X[:,1],.3))&(f<lo))): print(f'  {nome:<28}{m.sum():7d} casos: proximo video {np.exp(r[m].mean()-r.mean()):.3f}x')
print('\n=== 4. foco: fatia dos 2 assuntos mais usados na 1a metade, contra o crescimento na 2a')
K=np.load(Q+'cat.npz')['K'][o][ok]
for niv in (1,):
    X=[];Y=[];Z=[];A=[];fo=[];S=[]
    for j in np.where(tam>=16)[0]:
        a,b=ini[j],ini[j+1]; h=(a+b)//2; k=K[a:h,niv]; k=k[k>0]
        if len(k)<8: continue
        c=np.sort(np.bincount(k))[::-1]; X.append(c[:2].sum()/len(k)); A.append(np.log(np.median(N[a:h,2]))); Y.append(np.log(np.median(N[h:b,2]))); Z.append(np.log((N[h:b,10].sum()+.5)/N[h:b,2].sum())); S.append(np.log(b-a)); fo.append(fc[can[a]])
    X,Y,Z,A,S,fo=map(np.array,(X,Y,Z,A,S,fo)); B=np.column_stack([np.ones(len(A)),A,A**2,S]); tira=lambda y:y-B@np.linalg.lstsq(B,y,rcond=None)[0]; gy,gz,x=tira(Y-A),tira(Z),tira(X); te=fo==3; r=lambda a,b,m:np.corrcoef(rankdata(a[m]),rankdata(b[m]))[0,1]
    f=X; q=np.quantile(f,(.33,.67)); print(f'{len(X)} canais | fatia dos 2 assuntos mais usados: mediana {np.median(X):.2f} | foco x crescimento {r(x,gy,~te):+.3f} ({r(x,gy,te):+.3f}) | foco x inscrito por view {r(x,gz,~te):+.3f} ({r(x,gz,te):+.3f})')
    for nome,m in(('espalhado (terco de baixo)',f<=q[0]),('meio',(f>q[0])&(f<q[1])),('focado (terco de cima)',f>=q[1])): print(f'    {nome:<28} fatia {f[m].mean():.2f} | views na 2a metade {np.exp(gy[m].mean()):.2f}x | inscrito por view {np.exp(gz[m].mean()):.2f}x')
print(round(time.time()-t0),'s')
