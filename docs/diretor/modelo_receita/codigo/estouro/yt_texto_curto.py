import pickle,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
d=pickle.load(open('/tmp/ml/base.pkl','rb')); d=d.sort_values(['channel_id','publishedAt']).reset_index(drop=True); v=d.views.values.astype(float); can=pd.factorize(d.channel_id)[0]; ini=np.r_[0,np.where(np.diff(can))[0]+1,len(d)]; m=np.full(len(d),np.nan)
for a,z in zip(ini[:-1],ini[1:]):
    y=v[a:z]
    for i in range(z-a): j=np.r_[np.arange(max(0,i-15),i),np.arange(i+1,min(z-a,i+16))]; m[a+i]=np.median(y[j]) if len(j)>=10 else np.nan
r=v/np.maximum(m,1); ok=np.isfinite(r); print('videos',ok.sum(),'canais',len(ini)-1,'5x',round(100*(r[ok]>=5).mean(),2),'10x',round(100*(r[ok]>=10).mean(),2)); du=d.duration.values.astype(float); tp=d.text_presence_ratio.values.astype(float); tt=d.thumb_text_ratio.fillna(0).values.astype(float); nc=can.max()+1
def vez(q,y):
    s=ok&q; b=np.bincount(can[ok],y[ok],minlength=nc)/np.maximum(np.bincount(can[ok],minlength=nc),1); e=b[can[s]].sum(); o=y[s].sum(); n=np.bincount(can[s],minlength=nc); oc=np.bincount(can[s],y[s],minlength=nc); z=o/max(e,1e-9); return f'{z:.2f}+-{np.sqrt(((oc-z*b*n)**2).sum())/max(e,1e-9):.2f} ({int(o)} de {int(s.sum())}, {int((n>0).sum())} canais)'
y5,y10=(r>=5),(r>=10); print('duracao',np.nanpercentile(du,[5,25,50,75,95]),'texto na capa area',np.nanpercentile(tt[tt>0],[25,50,75,90]))
for n,q in(('ate 7 s',du<=7),('8 a 10 s',(du>7)&(du<=10)),('11 a 15',(du>10)&(du<=15)),('16 a 30',(du>15)&(du<=30)),('31 a 60',(du>30)&(du<=60)),('mais de 60',du>60)):
    print(n,'| todos 5x',vez(q,y5),'10x',vez(q,y10)); [print('     ',t,'5x',vez(q&w,y5),'| 10x',vez(q&w,y10)) for t,w in(('sem texto na capa',tt==0),('pouco texto (ate 3% da capa)',(tt>0)&(tt<=.03)),('texto medio (3 a 8%)',(tt>.03)&(tt<=.08)),('muito texto (mais de 8%)',tt>.08))]
