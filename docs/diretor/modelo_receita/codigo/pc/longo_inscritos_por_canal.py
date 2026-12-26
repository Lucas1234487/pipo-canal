import gzip,pickle,collections,numpy as np
C=pickle.load(open('/tmp/pm/longo/canais.pkl','rb')); S=collections.defaultdict(list)
for l in gzip.open('/tmp/pm/longo/semanas.tsv.gz','rt'):
    z=l.rstrip('\n').split('\t'); S[z[0]].append((z[1],float(z[2]),float(z[3]),int(z[4])))
R=collections.defaultdict(list); T=[]
import sys; sys.path.insert(0,'/home/claude/pipo-canal/docs/diretor/modelo_receita/codigo/pc')
Z=np.load('/tmp/pm/longo/longo.npz'); ca,cat,dur,data=Z['canal'],Z['cat'],Z['dur'],Z['data']; o=np.argsort(ca,kind='stable'); u,ini=np.unique(ca[o],return_index=True); fim=np.r_[ini[1:],len(o)]; IN={str(x):(a,b) for x,a,b in zip(u,ini,fim)}
for c,L in S.items():
    L.sort(); a,b=L[0],L[-1]
    if len(L)<30 or c not in IN: continue
    dv,ds=b[1]-a[1],b[2]-a[2]; i=o[IN[c][0]:IN[c][1]]; q=(data[i]>=np.datetime64(a[0]))&(data[i]<=np.datetime64(b[0]))
    if dv<50000 or ds<=0 or q.sum()<8: continue
    k=collections.Counter(cat[i].tolist()).most_common(1)[0][0]; sem=(np.datetime64(b[0])-np.datetime64(a[0])).astype(int)/7; T.append((k,1000*ds/dv,np.median(dur[i][q])/60,q.sum()/sem,ds/q.sum(),a[2],dv/q.sum()))
import pandas as pd
d=pd.DataFrame(T,columns=['cat','insc_mil','dur','por_semana','insc_por_video','seg_ini','views_por_video']); print(len(d)); g=d.groupby('cat'); print(pd.DataFrame(dict(canais=g.size(),insc_mil=g.insc_mil.median().round(2),q75=g.insc_mil.quantile(.75).round(1),dur_min=g.dur.median().round(1),insc_por_video=g.insc_por_video.median().round(0),views_por_video=g.views_por_video.median().round(0))).sort_values('insc_mil',ascending=False).to_string())
p=d[d.cat.isin(['Education','Science & Technology','Film & Animation','Entertainment'])].copy()
for n,col,cor in(('duracao mediana (min)','dur',[0,3,5,8,12,20,1e9]),('videos por semana','por_semana',[0,.25,.5,1,2,4,1e9])):
    print('\n'+n,'(educacao, ciencia, animacao, entretenimento)'); q=pd.cut(p[col],cor); r=p.groupby(q,observed=True); print(pd.DataFrame(dict(canais=r.size(),insc_mil=r.insc_mil.median().round(2),insc_por_video=r.insc_por_video.median().round(0),views_por_video=r.views_por_video.median().round(0))).to_string())
