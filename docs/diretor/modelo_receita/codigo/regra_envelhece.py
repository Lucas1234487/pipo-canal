"""Regra envelhece? (ideia de Hewitt e colegas, APSR 2024: em 146 testes de anuncio de campanha, quase nenhuma caracteristica do anuncio funcionou nas duas eleicoes)
Aqui: cada padrao de titulo, duracao e capricho dos videos longos do YouTube, medido ano a ano, sempre dentro do mesmo canal. Vale se o efeito de uma epoca se repete na outra.
Partes 0 a 3 dos canais; a parte 4 continua trancada. Rodar: python3 regra_envelhece.py"""
import numpy as np,sys,os,time; os.environ.setdefault('PIPO_ML','/tmp/pm'); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'pc')); t0=time.time(); P='/tmp/pm/longo/'
Z=np.load(P+'longo.npz'); D={k:Z[k] for k in ('canal','data','coleta','dur','views')}; import longo_dados as LD; q,r,c=LD.razao(D); B=np.load(P+'band_longo_1389115.npz',allow_pickle=True); n=len(q); print('videos',n,round(time.time()-t0),'s'); assert n==1389115
F=np.unpackbits(B['F'],axis=1)[:,:n].astype(bool); N=[str(x) for x in B['N']]; ano=D['data'][q].astype('datetime64[Y]').astype(int)+1970; nome=D['canal'][q]
import hashlib; u=np.unique(nome); fd=np.array([int(hashlib.md5(str(x).encode()).hexdigest(),16)%5 for x in u])[np.searchsorted(u,nome)]; ok=fd<4
y=(r>=3); ini=np.r_[0,np.where(np.diff(c))[0]+1,n]; print('chance geral de 3x',round(100*y.mean(),2),'% | videos por ano',{int(a):int((ano==a).sum()) for a in np.unique(ano)})
# esperado: taxa do canal na mesma epoca (canal x ano, encolhida para a do canal)
ch=c*100+(ano-2010); k=np.unique(ch,return_inverse=True)[1]; nk=np.bincount(k); sk=np.bincount(k,y); nc=np.bincount(c); sc=np.bincount(c,y); pc=(sc+.5)/(nc+10); e=((sk[k]-y)+10*pc[c])/((nk[k]-1)+10)
def efeito(m):   # observado / esperado de cada bandeira, com erro
    o=np.array([(y&f&m).sum() for f in F],float); s=np.array([e[f&m].sum() for f in F]); b=(y&m).sum()/e[m].sum(); return np.log(np.maximum(o,1)/s/b),1/np.sqrt(np.maximum(o,1)),o
ep={'2013 a 2015':(2013,2015),'2016 e 2017':(2016,2017),'2018 e 2019':(2018,2019)}; E={}
for a,(x,z) in ep.items(): E[a]=efeito(ok&(ano>=x)&(ano<=z)); print(a,int((ok&(ano>=x)&(ano<=z)).sum()),'videos')
L=np.array([E[a][0] for a in ep]); S=np.array([E[a][1] for a in ep]); O=np.array([E[a][2] for a in ep]); g=(O>=60).all(0); print('caracteristicas com dado nas 3 epocas',g.sum())
for i,j in((0,1),(1,2),(0,2)):
    a,b=L[i,g],L[j,g]; ru=lambda s:(s**2); v=np.cov(a,b)[0,1]/np.sqrt(max(a.var()-ru(S[i,g]).mean(),1e-9)*max(b.var()-ru(S[j,g]).mean(),1e-9)); f=np.abs(a/S[i,g])>3; print(f'{list(ep)[i]} x {list(ep)[j]}: correlacao dos efeitos {np.corrcoef(a,b)[0,1]:.2f} (tirando o ruido {min(v,1):.2f}) | das {f.sum()} que eram fortes, {np.mean(np.sign(a[f])==np.sign(b[f]))*100:.0f}% mantiveram o lado e {np.mean((np.sign(a[f])==np.sign(b[f]))&(np.abs(b[f]/S[j,g][f])>2))*100:.0f}% continuaram claras')
for i,j,an in((0,1,2.4),(1,2,2.1),(0,2,4.5)): x,y_=L[i,g],L[j,g]; w=1/(S[i,g]**2+S[j,g]**2); inc=(w*x*y_).sum()/((w*x*x).sum()-(w*S[i,g]**2).sum()); print(f'o efeito que sobra de {list(ep)[i]} para {list(ep)[j]}: {100*inc:.0f}% ({an} anos; por ano sobra {100*inc**(1/an):.0f}%)')
print('\nas que mais mudaram (efeito em chance de 3x, por epoca)'); d=(L[2]-L[0])/np.sqrt(S[2]**2+S[0]**2); o=np.argsort(d); 
for q_ in list(o[np.isin(o,np.where(g)[0])][:14])+[None]+list(o[np.isin(o,np.where(g)[0])][-14:]): print('  ---' if q_ is None else f"  {N[q_]:<38}"+' '.join(f'{np.exp(L[i,q_]):5.2f}' for i in range(3))+f'   mudou {d[q_]:+.1f} erros')
print('\nas mais firmes (fortes e do mesmo tamanho nas 3 epocas)'); fi=np.abs(L).min(0)*(np.sign(L).sum(0).__abs__()==3); 
for q_ in np.argsort(-fi*g)[:24]: print(f"  {N[q_]:<38}"+' '.join(f'{np.exp(L[i,q_]):5.2f}' for i in range(3)))
print(round(time.time()-t0),'s')
