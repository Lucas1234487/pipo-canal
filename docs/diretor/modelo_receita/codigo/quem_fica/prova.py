# a conta vale para NOS? Controla o que ja sabemos que mexe nos nossos numeros: idioma do audio, fase 3D antiga, duracao e epoca
import sys,json,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from disputa import *; import pandas as pd; from conta import nomeadas,prep
from scipy.stats import rankdata
v,y,te,c,f,w,G,pc,pf,pad=monta(); K,Gn,cn,fn,wn=nossos_g(pc,pad); gs=list(G); tr=np.arange(len(y)); X=np.hstack([G[g] for g in gs]); Xn=np.hstack([Gn[g] for g in gs]); yf=y.astype(float); full=lambda c:np.concatenate([c.mean(1),c[:,0],c[:,2:].mean(1)-c[:,0]],1)
P={'imagem (completa)':Ridge(60).fit(full(c),yf).predict(full(cn))}
for g in gs: P['so '+g]=ordl(lambda:LogisticRegression(C=.01,max_iter=500),G[g],yf,Gn[g])
P['logistica']=T['regressao logistica'](X,yf,Xn); P['SVM']=T['SVM (nucleo RBF)'](X,yf,Xn); P['LightGBM']=T['LightGBM'](X,yf,Xn); P['MLP relu']=np.mean([treina([X],yf,['relu'],seed=s,larg=64)[0]([Xn]) for s in range(4)],0)
z=lambda p:(p-p.mean())/p.std(); P['JUNTO']=sum(z(P[k]) for k in('imagem (completa)','logistica','SVM','LightGBM','MLP relu'))
A,n=nomeadas(c,f,w); An,_=nomeadas(cn,fn,wn); q=prep(A,tr); Z,Zn=q(A),q(An); ex=y!=1; fr=np.zeros(len(n)); r=np.random.default_rng(0); i2=np.where(ex)[0]
for _ in range(60): i=r.choice(i2,len(i2)//2,replace=False); fr+=LogisticRegression(penalty='l1',C=.02,solver='liblinear').fit(Z[i],y[i]==2).coef_[0]!=0
k15=np.argsort(-fr)[:15]; P['a conta de 15 termos']=LogisticRegression(C=1).fit(Z[ex][:,k15],y[ex]==2).decision_function(Zn[:,k15])
meta={}
for p in glob.glob('/home/claude/pipo-canal/fila/2026-1*/meta.json'): meta[p.split('/')[-2]]=json.load(open(p))
u=pd.read_pickle('/tmp/ml/yt_fica2.pkl').dropna(subset=['pasta']); u=u[u.v>300].drop_duplicates('pasta').set_index('pasta'); o=pd.read_pickle('/tmp/ml/nossos.pkl'); o=o[(o.views>=60)&o.pasta.notna()].drop_duplicates('pasta').set_index('pasta')
def parc(a,b,C):   # correlacao de postos depois de tirar os controles
    R=lambda x:rankdata(x); C=np.column_stack([np.ones(len(a))]+[R(c) if len(set(c))>2 else c for c in C]); f_=lambda x:x-C@np.linalg.lstsq(C,x,rcond=None)[0]; e1,e2=f_(R(a)),f_(R(b)); rr=np.corrcoef(e1,e2)[0,1]; m=len(a)-C.shape[1]-1; from scipy.stats import t as Td; return rr,2*Td.sf(abs(rr)*np.sqrt(m/(1-rr**2)),m)
for rede,alvo,nome in(('yt',u.s,'YouTube: quantos ficam'),('ig',-o.pulo,'Instagram: nao pular'),('ig',np.log10(o.views),'Instagram: views')):
    I=[j for j,k in enumerate(K) if k[1]==rede and k[0] in alvo.index]; pas=[K[j][0] for j in I]; t=np.array([alvo[p] for p in pas],float); dia=np.array([(pd.Timestamp(p[:10])-pd.Timestamp('2026-11-20')).days for p in pas],float); en=np.array([meta.get(p,{}).get('lang_audio')=='en' for p in pas],float) if rede=='yt' else np.zeros(len(pas)); du=fn[I][:,NOMES.index('duracao')]; Cn=[dia,du]+([en] if en.any() and not en.all() else [])
    print(f'\n## {nome}: {len(I)} videos, {int(en.sum())} com audio em ingles | controle: idioma {spearmanr(en,t)[0] if en.any() else 0:+.2f} duracao {spearmanr(du,t)[0]:+.2f} epoca {spearmanr(dia,t)[0]:+.2f}')
    for m,p in P.items(): a=spearmanr(p[I],t); b=parc(p[I],t,Cn); print(f'   {m:24s} direta {a[0]:+.2f} (p {a[1]:.3f}) | sem idioma, duracao e epoca {b[0]:+.2f} (p {b[1]:.3f})')
np.savez('/tmp/ml/sai2/prova.npz',**{k.replace(' ','_'):p for k,p in P.items()},K=np.array(K))
