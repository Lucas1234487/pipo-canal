# Canais na NOSSA fase (mediana dos 20 anteriores entre 300 e 5.000 views): com que frequencia furam o teto, o que muda no video que fura e o que acontece depois
import numpy as np,pandas as pd,glob,json,warnings; warnings.filterwarnings('ignore')
d=pd.read_pickle('/tmp/ml/pronto.pkl').sort_values(['channel_id','t']).reset_index(drop=True); E=np.load('/tmp/ml/emb_titulo.npy').astype(np.float32)[d.i.values]
g=d.groupby('channel_id').lv; d['past']=g.transform(lambda s:s.shift(1).rolling(20,min_periods=8).median()); d['r']=d.lv-d.past; d['k']=d.groupby('channel_id').cumcount()
p=d[(d.past>=np.log10(300))&(d.past<=np.log10(5000))].copy(); print('videos nessa fase',len(p),'canais',p.channel_id.nunique()); print(p.groupby('topics').channel_id.agg(['size','nunique']).to_string())
print('\nA. por video: 3x',round((p.r>=.477).mean()*100,1),'% | 5x',round((p.r>=.7).mean()*100,1),'% | 10x',round((p.r>=1).mean()*100,1),'% | passou de 10 mil views',round((p.views>=1e4).mean()*100,1),'% | de 100 mil',round((p.views>=1e5).mean()*100,1),'%')
q=p.groupby('channel_id').agg(n=('r','size'),t3=('r',lambda s:(s>=.477).mean()),t10=('r',lambda s:(s>=1).mean()),m10=('views',lambda s:(s>=1e4).mean())); q=q[q.n>=20]; print('por canal com 20+ videos na fase:',len(q)); print(q[['t3','t10','m10']].describe(percentiles=[.1,.25,.5,.75]).round(3).to_string())
def zero(n,lim,col):   # canais (janelas de n seguidos) sem nenhum estouro
    L=[]
    for _,x in p.groupby('channel_id'):
        w=(x[col].values>=lim)
        for a in range(0,len(w)-n+1,n): L.append(not w[a:a+n].any())
    return len(L),round(100*np.mean(L),1) if L else None
for n in(33,80): print(f'  janelas de {n} videos seguidos sem nenhum 3x: {zero(n,.477,"r")} | sem 10x: {zero(n,1,"r")} | sem passar de 10 mil: {zero(n,1e4,"views")}  (janelas, %)')
# dispersao: quao "chapado" e um canal? desvio do log das views em 33 seguidos
L=[]
for k,x in d.groupby('channel_id'):
    for a in range(0,len(x)-32,33): w=x.lv.values[a:a+33]; L.append((k,w.std(),np.percentile(w,90)-np.percentile(w,10),np.median(w)))
L=pd.DataFrame(L,columns=['c','sd','p9010','med']); f=glob.glob('/tmp/claude-tool-results/*/toolu_019gMYXfJN2YgohVPv1PyNQ5*.txt')[0]; j=json.load(open(f)); y=pd.DataFrame(j['rows'],columns=['t','url','views','media','lk','cm','sh','titulo']); y['views']=pd.to_numeric(y.views); y=y[~y.titulo.str.contains('TESTE')]; w=np.log10(y.views[y.views>20]); 
print(f'\nB. espalhamento das views (desvio em log10, 33 videos): NOSSO YouTube {w.std():.3f}; base percentis 1/5/25/50:',L.sd.quantile([.01,.05,.25,.5]).round(3).tolist(),'| nossa posicao: mais chapado que',round((L.sd>w.std()).mean()*100,1),'% das janelas; entre canais na fase:',round((L[(L.med>2.5)&(L.med<3.7)].sd>w.std()).mean()*100,1),'% de',int(((L.med>2.5)&(L.med<3.7)).sum()))
# C. video que fura x os 10 vizinhos do mesmo canal
rng=np.random.default_rng(0); F=['duration','title_word_count','title_question_count','title_number_count','title_exclamation_count','title_has_emojis','title_hashtags_count','has_transcript','speech_rate_wpm','mean_flow','mean_frame_diff','max_frame_diff','mean_entropy','mean_brightness','color_variance','text_presence_ratio','person_presence_ratio','thumb_has_text','thumb_visual_complexity','thumb_mean_saturation','title_thumbnail_consistency','title_sentiment']+[c for c in d if c.startswith(('hook_','emotion_'))]
def compara(P,lim):
    out=[]
    for x in F:
        v=P[x].astype(float); sd=d[x].std(); loc=v-P.groupby('channel_id')[x].transform('mean'); h=P.r>=lim; a=(loc[h]/sd).groupby(P.channel_id[h]).sum(); n=h.groupby(P.channel_id).sum(); a=a.reindex(n.index).fillna(0).values; n=n.values; b=[(lambda k:a[k].sum()/max(n[k].sum(),1))(rng.integers(0,len(a),len(a))) for _ in range(500)]; lo,hi=np.percentile(b,[2.5,97.5]); out.append((x[:42],a.sum()/n.sum(),lo,hi))
    return pd.DataFrame(out,columns=['x','dif_em_desvios','lo','hi'])
for nome,P in(('NA NOSSA FASE',p),('TODOS',d[d.r.notna()])):
    o=compara(P,1.); s=o[o.lo*o.hi>0].sort_values('dif_em_desvios'); print('\nC. o que o video 10x tem de diferente do resto do MESMO canal,',nome,'estouros',int((P.r>=1).sum()),'canais',P[P.r>=1].channel_id.nunique()); print(s.round(3).to_string(index=False))
# D. depois do 1o estouro 10x, o canal muda de patamar?
def patamar(P,cond,rot):
    R=[]
    for k,x in d.groupby('channel_id'):
        i=np.where(cond(x).values&x.index.isin(P.index))[0]
        ult=-99
        for a in i:
            if a-ult<60: continue
            if a>=20 and a+60<len(x): l=x.lv.values; R.append((k,np.median(l[a+1:a+21])-np.median(l[a-20:a]),np.median(l[a+21:a+61])-np.median(l[a-20:a]))); ult=a
    R=pd.DataFrame(R,columns=['c','v20','v60']); 
    if len(R): print(f'  {rot:34s} casos {len(R):4d} canais {R.c.nunique():3d} | 20 seguintes {10**R.v20.median():.2f}x (dobraram {100*(R.v20>.3).mean():.0f}%) | do 21o ao 60o {10**R.v60.median():.2f}x (dobraram {100*(R.v60>.3).mean():.0f}%)')
print('\nD. patamar do canal depois (mediana dos seguintes / mediana dos 20 anteriores)')
patamar(p,lambda x:x.r>=1,'nossa fase, depois de 10x'); patamar(p,lambda x:(x.r>-.15)&(x.r<.15),'nossa fase, depois de video normal'); patamar(d,lambda x:x.r>=1,'todos, depois de 10x'); patamar(d,lambda x:(x.r>-.15)&(x.r<.15),'todos, depois de video normal')
d.to_pickle('/tmp/ml/d_r.pkl')
# F. exemplos
z=p[(p.r>=1)&(p.views>=2e4)&p.topics.isin(['Science / Education','Animation','Comedy / Entertainment','Animals','Food / Cooking'])].sort_values('views',ascending=False); print('\nF. exemplos na nossa fase:',len(z)); print(z.groupby('channel_id').head(3)[['username','topics','past','views','duration','title']].assign(past=lambda q:(10**q.past).round(),title=lambda q:q.title.str[:85]).head(45).to_string(index=False))
