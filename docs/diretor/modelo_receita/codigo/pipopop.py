# o modelo acerta nos nossos proprios videos? (so o que se sabe antes de publicar: titulo, duracao, hora, dia)
import sys; sys.path.insert(0,'/tmp/ml/run')
import numpy as np,pandas as pd,json,lightgbm as lgb,re
from scipy.stats import spearmanr
from sklearn.decomposition import TruncatedSVD
from emb import embute
D='/home/claude/pipo-canal/dados/'; v={}
for l in open(D+'videos.jsonl'): x=json.loads(l); v[x['video']]=x
q=[]
for l in open(D+'metricas.jsonl'):
    x=json.loads(l); w=x['metricas'].get('views'); h=x['metricas'].get('idade_h') or 0
    if w and x['video'] in v and h>=40: q.append((x['rede'],x['video'],h,w))
q=pd.DataFrame(q,columns=['rede','video','h','views']).sort_values('h').groupby(['rede','video']).last().reset_index()
q['titulo']=q.video.map(lambda k:v[k]['titulo']); q['duration']=q.video.map(lambda k:v[k].get('duracao_s')); q['t']=pd.to_datetime(q.video.map(lambda k:v[k].get('horario')),utc=True,errors='coerce').dt.tz_convert('America/Sao_Paulo')
q=q[q.t.notna()&q.duration.notna()&(q.duration<181)].reset_index(drop=True); q['hora']=q.t.dt.hour; q['dia']=q.t.dt.dayofweek
d=pd.read_pickle('/tmp/ml/pronto.pkl'); E=np.load('/tmp/ml/emb_titulo.npy').astype(np.float32)[d.i.values]
s=TruncatedSVD(48,random_state=0).fit(E); C=['duration','hora','dia']
P=dict(objective='huber',alpha=.6,learning_rate=.04,num_leaves=31,min_data_in_leaf=200,feature_fraction=.6,bagging_fraction=.7,bagging_freq=1,lambda_l2=10,verbose=-1,num_threads=2,seed=0)
m=lgb.train(P,lgb.Dataset(np.hstack([d[C].values,s.transform(E)]),d.y.values),400)
q['p']=m.predict(np.hstack([q[C].values.astype(np.float32),s.transform(embute([re.sub(r'#\S+','',t) for t in q.titulo]))]))
for r,x in q.groupby('rede'):
    c,pv=spearmanr(x.p,x.views); print(r,'videos',len(x),'mediana',x.views.median(),'spearman modelo',round(c,2),'p',round(pv,2),'| duracao',round(spearmanr(x.duration,x.views)[0],2),'| idade medida',round(spearmanr(x.h,x.views)[0],2))
