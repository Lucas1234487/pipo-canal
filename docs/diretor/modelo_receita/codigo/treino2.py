import numpy as np,pandas as pd,lightgbm as lgb,warnings,json; warnings.filterwarnings('ignore')
from scipy.stats import spearmanr
from sklearn.model_selection import GroupKFold
from sklearn.decomposition import TruncatedSVD
d=pd.read_pickle('/tmp/ml/base.pkl'); E=np.load('/tmp/ml/emb_titulo.npy').astype(np.float32)
d['t']=pd.to_datetime(d.publishedAt,utc=True); d['i']=np.arange(len(d)); d['lv']=np.log10(d.views.clip(lower=1))
# alvo: quanto o video rende contra a mediana dos vizinhos do MESMO canal (15 antes e 15 depois no tempo)
d=d.sort_values(['channel_id','t']).reset_index(drop=True)
g=d.groupby('channel_id').lv; d['med']=g.transform(lambda s:s.rolling(31,center=True,min_periods=10).median()); d['n']=g.transform('size')
d['y']=d.lv-d.med; d=d[d.y.notna()&(d.n>=30)&(d.views>0)].reset_index(drop=True); E=E[d.i.values]
FUSO={'US':-6,'GB':0,'CA':-5,'DE':1,'FR':1,'ES':1,'IT':1,'BR':-3,'MX':-6}
d['hora']=(d.t.dt.hour+d.country.map(FUSO).fillna(0))%24; d['dia']=d.t.dt.dayofweek
gap=d.groupby('channel_id').t.diff().dt.total_seconds()/3600; d['intervalo_h']=gap.clip(upper=400)
d['topico']=d.topics.astype('category').cat.codes
tit=[c for c in d if c.startswith(('title_','hook_','emotion_')) and c!='title_thumbnail_consistency']
base=['duration','hora','dia','intervalo_h','topico']; fala=['has_transcript','speech_rate_wpm','has_description','has_tags']
vis=['mean_frame_diff','max_frame_diff','mean_flow','max_flow','mean_entropy','std_entropy','mean_brightness','color_variance','text_presence_ratio','person_presence_ratio','mean_person_count','thumb_has_text','thumb_text_ratio','thumb_mean_brightness','thumb_mean_saturation','thumb_visual_complexity','thumb_face_count','title_thumbnail_consistency']
for c in tit+base+fala+vis: d[c]=pd.to_numeric(d[c],errors='coerce').astype(np.float32)
S=TruncatedSVD(48,random_state=0); 
P=dict(objective='huber',alpha=.6,learning_rate=.04,num_leaves=31,min_data_in_leaf=200,feature_fraction=.6,bagging_fraction=.7,bagging_freq=1,lambda_l2=10,verbose=-1,num_threads=2,seed=0)
def mede(p,q):
    r=[];w=[];gan=[];rng=np.random.default_rng(0)
    for c,x in q.assign(p=p).groupby('channel_id'):
        if len(x)<20: continue
        r.append(spearmanr(x.p,x.y)[0] if x.p.nunique()>1 else 0.)
        k=rng.integers(0,len(x),(400,3)); pv=x.p.values[k]; yv=x.y.values[k]; gan.append((yv[np.arange(400),pv.argmax(1)]-yv.mean(1)).mean()); w.append((x.y.values[np.argsort(-x.p.values)[:max(3,len(x)//5)]]).mean()-x.y.mean())
    r=np.nan_to_num(r); return dict(spearman=float(np.mean(r)),canais_positivos=float(np.mean(r>0)),n_canais=len(r),ganho_1de3=float(10**np.mean(gan)-1),ganho_top20=float(10**np.mean(w)-1),erro_abs=float((p-q.y).abs().mean()),erro_abs_chute=float((q.y-0).abs().mean()))

corte=pd.Timestamp('2026-01-01',tz='UTC').to_datetime64(); T=d.t.values; cols=base+tit+fala+vis
def ic(p,q,f):   # intervalo por reamostragem de canais
    a=[]
    for c,x in q.assign(p=p).groupby('channel_id'):
        if len(x)>=20: k=np.random.default_rng(len(a)).integers(0,len(x),(400,3)); a.append((x.y.values[k][np.arange(400),x.p.values[k].argmax(1)]-x.y.values[k].mean(1)).mean())
    a=np.array(a); b=[np.random.default_rng(j).choice(a,len(a)).mean() for j in range(1000)]; return [round(100*(10**v-1),1) for v in (a.mean(),*np.percentile(b,[2.5,97.5]))]
NI=d.topics.isin(['Science / Education','Animation']).values
d['top']=(d.y>=d.groupby('channel_id').y.transform(lambda s:s.quantile(.8))).astype(int)
def roda(nome,alvo,conhecido=False,nicho=False,semvis=False,rounds=400):
    oof=np.full(len(d),np.nan); C=[c for c in cols if not(semvis and c in vis)]
    for tr,te in GroupKFold(5,shuffle=True,random_state=0).split(d,groups=d.channel_id):
        tr=np.where(T<corte)[0] if conhecido else tr[T[tr]<corte]; te=te[T[te]>=corte]
        if nicho: tr=tr[NI[tr]]; te=te[NI[te]]
        s=TruncatedSVD(48,random_state=0).fit(E[tr]); X=np.hstack([d[C].values,s.transform(E)])
        if conhecido: X=np.hstack([X,d.channel_id.astype('category').cat.codes.values[:,None]])
        p=dict(P); y=d.y.values
        if alvo=='top': p.update(objective='binary'); p.pop('alpha'); y=d.top.values
        if alvo=='rank':
            p.update(objective='lambdarank',lambdarank_truncation_level=30); p.pop('alpha'); y=np.clip(np.floor(d.groupby('channel_id').y.rank(pct=True).values*8),0,7).astype(int)
            G=(d.channel_id.astype('category').cat.codes.values*1000+(d.groupby('channel_id').cumcount().values//60)); G=G[tr]; _,n=np.unique(G,return_counts=True); ds=lgb.Dataset(X[tr],y[tr],group=n)
        else: ds=lgb.Dataset(X[tr],y[tr],categorical_feature=[X.shape[1]-1] if conhecido else 'auto')
        oof[te]=lgb.train(p,ds,rounds).predict(X[te])
    for r,k in(('todos',~np.isnan(oof)),('ciencia+animacao',~np.isnan(oof)&NI)):
        q=d[k]; m=mede(pd.Series(oof[k],index=q.index),q); u=q.assign(p=oof[k]); u['g']=u.groupby('channel_id').p.rank(pct=True); a=u[u.g>=.8].top.mean(); b=u[u.g<=.2].top.mean()
        print(f"{nome:34s}{r:17s} canais {m['n_canais']:3d} spearman {m['spearman']:.3f} pos {m['canais_positivos']:.2f} ganho 1 de 3 (%) {ic(oof[k],q,0)} acerto top20: melhores {a:.3f} piores {b:.3f} media {u.top.mean():.3f}",flush=True)
    return oof
o1=roda('canal novo, valor','y'); o2=roda('canal novo, chance de estourar','top'); o3=roda('canal novo, ordem','rank'); roda('so nicho, ordem','rank',nicho=True,rounds=150); roda('sem imagem (so roteiro), ordem','rank',semvis=True); o5=roda('canal conhecido, valor','y',conhecido=True)
np.save('/tmp/ml/sai/ordem.npy',o3)
