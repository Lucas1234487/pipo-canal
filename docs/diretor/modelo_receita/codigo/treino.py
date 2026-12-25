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
CJ={'1 duracao, hora, dia, intervalo':(base,0),'2 + titulo (contagens, gancho)':(base+tit,0),'3 + sentido do titulo (embedding)':(base+tit,1),'4 + fala, imagem e capa':(base+tit+fala+vis,1)}
corte=pd.Timestamp('2026-01-01',tz='UTC'); print(len(d),d.channel_id.nunique(),'teste apos corte',(d.t>=corte).sum()); print('desvio y',d.y.std())
R={}; OOF={}
for nome,(cols,emb) in CJ.items():
    oof=np.full(len(d),np.nan)
    for tr,te in GroupKFold(5,shuffle=True,random_state=0).split(d,groups=d.channel_id):
        tr=tr[(d.t.values[tr]<corte.to_datetime64())]; te=te[(d.t.values[te]>=corte.to_datetime64())]   # canal novo E data futura
        X=d[cols].values
        if emb: s=TruncatedSVD(48,random_state=0).fit(E[tr]); X=np.hstack([X,s.transform(E)])
        m=lgb.train(P,lgb.Dataset(X[tr],d.y.values[tr]),400); oof[te]=m.predict(X[te])
    k=~np.isnan(oof); R[nome]=mede(pd.Series(oof[k],index=d.index[k]),d[k]); OOF[nome]=oof; print(nome,{a:round(b,3) for a,b in R[nome].items()},flush=True)
json.dump(R,open('/tmp/ml/sai/resultado.json','w'),ensure_ascii=False,indent=1); np.save('/tmp/ml/sai/oof.npy',OOF['4 + fala, imagem e capa']); d.drop(columns=['description','tags']).to_pickle('/tmp/ml/pronto.pkl')
