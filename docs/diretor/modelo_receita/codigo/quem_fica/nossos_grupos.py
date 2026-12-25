import sys,json,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from padroes import *; import pandas as pd; from sklearn.linear_model import Ridge; import lightgbm as lgb; from texto_vale import feat,N as NT; from sklearn.metrics import roc_auc_score as AUC; from scipy.stats import spearmanr
v,y,te,c,f,w,X,Z,n,g,pc,B,km,L=grupos(30); K,cn,fn,wn=nossos(); An,_=nomeadas(cn,fn,wn); Zn=g(An); q=pc.transform(cn.mean(1)); q0=pc.transform(c.mean(1))[~te]; q/=q0.std(); low=Zn[:,[n.index(k) for k in('luz','satur','mov_med','cortes','db_s1','voz','ritmo_fala','detalhe')]]*.12; Ln=km.predict(np.hstack([q,low]).astype(B.dtype)); tr=~te
o=pd.read_pickle('/tmp/ml/nossos.pkl'); o=o[(o.views>=60)&o.pasta.notna()].drop_duplicates('pasta').set_index('pasta'); u=pd.read_pickle('/tmp/ml/yt_fica2.pkl').dropna(subset=['pasta']); u=u[u.v>300].drop_duplicates('pasta').set_index('pasta').s
R=[]
for i,k in enumerate(K):
    if k[1]=='ig': R.append((k[0],Ln[i],o.pulo.get(k[0],np.nan),o.views.get(k[0],np.nan),u.get(k[0],np.nan)))
R=pd.DataFrame(R,columns=['pasta','grupo','pulo','views','fica_yt']); t={k:((y[(L==k)&tr]==2).mean(),(y[(L==k)&tr]==0).mean()) for k in range(30)}
print('em que grupo da base os nossos caem'); 
for k,x in R.groupby('grupo'): z=Z[(L==k)&tr].mean(0); a=np.argsort(-z[:66])[:3]; print(f'  grupo {k:2d} base: segura {t[k][0]*100:.0f}% solta {t[k][1]*100:.0f}% | nossos {len(x)} pulo {x.pulo.median():.0f}% views {x.views.median():.0f} fica YT {x.fica_yt.median():.0f} | {" + ".join(dict.fromkeys(n[j].split(": ")[1] for j in a))} | {x.pasta.tolist()[-4:]}')
R['s']=[t[k][0]-t[k][1] for k in R.grupo]; r=R.dropna(subset=['pulo']); print('nota do grupo x nossos: pulo',spearmanr(r.s,-r.pulo),'views',spearmanr(r.s,r.views)[0].round(2))
# posicao prevista x o que aconteceu nos mais novos
full=lambda c:np.concatenate([c.mean(1),c[:,0],c[:,2:].mean(1)-c[:,0]],1); yf=y.astype(float); PL=dict(objective='huber',learning_rate=.03,num_leaves=15,min_data_in_leaf=40,feature_fraction=.4,bagging_fraction=.7,bagging_freq=1,lambda_l2=5,verbose=-1,num_threads=2); m1=Ridge(60).fit(full(c)[tr],yf[tr]); m2=lgb.train(PL,lgb.Dataset(Z[tr],yf[tr]),350); a,b=m1.predict(full(c)[te]),m2.predict(Z[te]); pb=(a-a.mean())/a.std()+(b-b.mean())/b.std(); pn=(m1.predict(full(cn))-a.mean())/a.std()+(m2.predict(Zn)-b.mean())/b.std(); po=np.array([(pb<x).mean()*100 for x in pn]); P={k[0]:po[i] for i,k in enumerate(K) if k[1]=='ig'}; R['pos']=R.pasta.map(P)
print(R[R.pasta>='2026-12-20'][['pasta','grupo','pos','pulo','views']].round(0).to_string(index=False)); json.dump({k:round(float(x)) for k,x in P.items()},open('/tmp/ml/sai2/posicao.json','w'))
# texto + o resto
D={}
for z in(0,1):
    for l in open(f'/tmp/ml/snap/ocr{z}.jsonl'):
        try: k,x=json.loads(l)
        except Exception: continue
        if x: D[k]=x
ix=np.array([i for i,k in enumerate(v) if k in D]); FT=np.array([feat(D[v[i]])[0] for i in ix]); e=y[ix]; t2=te[ix]; pa=lgb.train(PL,lgb.Dataset(FT[~t2],yf[ix][~t2]),150).predict(FT[t2]); mm=Ridge(60).fit(full(c)[ix][~t2],yf[ix][~t2]); s1=mm.predict(full(c)[ix][t2]); m3=lgb.train(PL,lgb.Dataset(np.hstack([Z[ix],FT])[~t2],yf[ix][~t2]),300).predict(np.hstack([Z[ix],FT])[t2]); m4=lgb.train(PL,lgb.Dataset(Z[ix][~t2],yf[ix][~t2]),300).predict(Z[ix][t2]); zz=lambda p:(p-p.mean())/p.std(); et=e[t2]; q=et!=1
print('\ncom texto lido',len(ix),'teste',t2.sum()); [print(f'   {nm:34s} correlacao {spearmanr(p,et)[0]:.3f} acerta {AUC(et[q]==2,p[q]):.3f}') for nm,p in(('so dados do texto',pa),('imagem+som',zz(s1)+zz(m4)),('imagem+som+texto',zz(s1)+zz(m3)))]
from scipy.stats import mannwhitneyu as MW
bom=[k for k in range(30) if t[k][0]-t[k][1]>.15]; ruim=[k for k in range(30) if t[k][0]-t[k][1]<0]; print('\ngrupos bons',bom,'ruins',ruim)
for nome,q in(('todos',r),('sem os 2 primeiros dias',r[r.pasta>'2026-11-26z']),('so dezembro',r[r.pasta>'2026-12'])):
    a,b=q[q.grupo.isin(bom)],q[q.grupo.isin(ruim)]; print(f'{nome:24s} bom n {len(a)} views {a.views.median():.0f} passou de 400: {(a.views>400).mean()*100:.0f}% pulo {a.pulo.median():.1f} | ruim n {len(b)} views {b.views.median():.0f} passou {(b.views>400).mean()*100:.0f}% pulo {b.pulo.median():.1f} | p views {MW(a.views,b.views)[1]:.3f} p pulo {MW(a.pulo,b.pulo)[1]:.3f}')
q=r[r.pasta>'2026-12']; print('posicao prevista em tercos (so dezembro):'); q=q.assign(t=pd.qcut(q.pos,3,labels=['baixo','meio','alto'])); print(q.groupby('t').agg(n=('views','size'),views=('views','median'),passou=('views',lambda s:(s>400).mean()),pulo=('pulo','median'),fica=('fica_yt','median')).round(2).to_string()); print('rho',spearmanr(q.pos,q.views),spearmanr(q.pos,-q.pulo))
