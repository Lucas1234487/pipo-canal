# Onde a gente esta contra os canais pequenos da base, e o que muda quando um canal pequeno passa de fase
import numpy as np,pandas as pd,json,glob
b=pd.read_pickle('/tmp/ml/base.pkl'); b['t']=pd.to_datetime(b.publishedAt,utc=True); b=b[b.views>0]; b['lk']=b.likes.fillna(0)/b.views; b['cm']=b.comments.fillna(0)/b.views
s=b.groupby('channel_id').agg(subs=('subscribers','first'),n=('views','size'),med=('views','median'),mx=('views','max'),topico=('topics','first'),nome=('username','first'),dur=('duration','median'),lk=('lk','median')).reset_index()
s['faixa']=pd.cut(s.subs,[-1,1e3,1e4,1e5,1e6,1e10],labels=['<1 mil','1-10 mil','10-100 mil','100 mil-1 mi','>1 mi']); print(s.groupby('faixa',observed=False).agg(canais=('n','size'),videos=('n','sum'),mediana_views=('med','median'),mediana_max=('mx','median'),curtida=('lk','median')).round(4).to_string())
f=glob.glob('/tmp/claude-tool-results/*/toolu_019gMYXfJN2YgohVPv1PyNQ5*.txt')[0]; j=json.load(open(f)); q=pd.DataFrame(j['rows'],columns=['t','url','views','media','lk','cm','sh','titulo'])
for c in('views','media','lk','cm','sh'): q[c]=pd.to_numeric(q[c],errors='coerce')
q=q[(q.views>20)&~q.titulo.str.contains('TESTE')]; print('\nNOSSO YOUTUBE: videos',len(q),'views mediana',q.views.median(),'max',q.views.max(),'min',q.views.min(),'| curtida/view',round((q.lk/q.views).median(),4),'| coment/view',round((q.cm/q.views).median(),5),'| compart/view',round(q.sh.sum()/q.views.sum(),5)); print(np.histogram(np.log10(q.views),bins=np.arange(1.4,4.2,.2)))
v=pd.read_pickle('/tmp/ml/nossos.pkl'); v=v[v.views>=60]; print('NOSSO INSTAGRAM: videos',len(v),'mediana',v.views.median(),'max',v.views.max(),'max/mediana',round(v.views.max()/v.views.median(),1),'| curtida/view',round((v.curt/v.views).median(),4),'| compart/view',round(v.comp.sum()/v.views.sum(),5),'salvos/view',round(v.salvos.sum()/v.views.sum(),5))
print('\nquantas vezes o MAIOR video de 80 seguidos passa da mediana, por tamanho de canal')
b=b.sort_values(['channel_id','t']); R=[]
for k,x in b.groupby('channel_id'):
    w=x.views.values
    for a in range(0,len(w)-79,40): R.append((k,w[a:a+80].max()/np.median(w[a:a+80]),np.median(w[a:a+80])))
R=pd.DataFrame(R,columns=['channel_id','raz','med']).merge(s[['channel_id','faixa']],on='channel_id'); print(R.groupby('faixa',observed=False).raz.describe(percentiles=[.05,.1,.25,.5,.75]).round(1).to_string()); print('janelas com maximo menor que 4x a mediana:',round((R.raz<4).mean()*100,1),'% | mediana de views < 3000:',R[R.med<3000].raz.describe(percentiles=[.05,.1,.25,.5]).round(1).to_dict())
p=b.merge(s[['channel_id','faixa','med']],on='channel_id'); p=p[p.subs_ok] if 'subs_ok' in p else p
for nome,k in(('canais ate 10 mil inscritos',p.faixa.isin(['<1 mil','1-10 mil'])),('canais 10-100 mil',p.faixa=='10-100 mil')):
    x=p[k]; print('\n##',nome,len(x),x.channel_id.nunique()); print(' histograma log10 views',dict(zip(np.arange(1,7,.25).round(2),np.histogram(np.log10(x.views),bins=np.arange(1,7.25,.25))[0])))
    print(x.groupby(pd.cut(x.views,[0,300,1000,3000,10000,100000,1e10]),observed=False).agg(n=('views','size'),canais=('channel_id','nunique'),curtida=('lk','median'),coment=('cm','median'),dur=('duration','median'),fala=('has_transcript','mean'),mov=('mean_flow','median')).round(4).to_string())
print('\nCANAIS PEQUENOS E PARECIDOS (ciencia, animacao; ate 100 mil)'); z=s[(s.subs<1e5)&s.topico.isin(['Science / Education','Animation'])].sort_values('med',ascending=False); print(z[['nome','topico','subs','n','med','mx','dur','lk']].to_string())
