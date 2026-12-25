import pandas as pd
r=pd.read_json('/tmp/ml/d/YTShorts-92K_raw_data.json'); f=pd.read_json('/tmp/ml/d/YTShorts-92K_features.json')
print(r.shape,f.shape); print(list(r.columns)); print(list(f.columns))
r=r.drop_duplicates('video_id');f=f.drop_duplicates('video_id')
d=r.drop(columns=[c for c in r.columns if c in f.columns and c!='video_id']).merge(f,on='video_id')
for c in d.columns:
    if d[c].map(type).isin([list,dict]).any(): d[c]=d[c].astype(str)
d.to_pickle('/tmp/ml/base.pkl'); print(d.shape); print(d.iloc[0].astype(str).str[:70].to_string())
print(d.topics.value_counts().to_string()); print(d.country.value_counts().head(25).to_string()); print(d.views.describe(percentiles=[.01,.1,.5,.9,.99]))
