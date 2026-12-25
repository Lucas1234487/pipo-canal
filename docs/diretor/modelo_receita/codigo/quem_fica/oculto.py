import numpy as np,pandas as pd,itertools,warnings; warnings.filterwarnings('ignore')
from sklearn.cluster import MiniBatchKMeans
from scipy.stats import spearmanr
d=pd.read_pickle('/tmp/ml/pronto.pkl').sort_values(['channel_id','t']).reset_index(drop=True); E=np.load('/tmp/ml/emb_titulo.npy').astype(np.float32)[d.i.values]
c=d.channel_id; d['e']=(d.y>=1).astype(float); d['e3']=(d.y>=np.log10(3)).astype(float); print('estouro 10x:',int(d.e.sum()),round(d.e.mean()*100,2),'% | 3x:',round(d.e3.mean()*100,1),'% | canais com ao menos um 10x',d[d.e>0].channel_id.nunique(),'de',c.nunique())
u=c.unique(); rng=np.random.default_rng(5); A=set(rng.permutation(u)[:len(u)//2]); IA=c.isin(A).values
taxa=d.groupby('channel_id').e3.transform('mean').values; tx10=d.groupby('channel_id').e.transform('mean').values
# --- variancia
tot=d.lv.var(); ent=d.groupby('channel_id').lv.transform('mean').var(); print('\nviews (log): canal explica',round(ent/tot*100),'%, a mediana local do canal',round((1-d.y.var()/tot)*100),'%, resto',round(d.y.var()/tot*100),'%')
# --- embalo: base so do passado
g=d.groupby('channel_id').lv; past=g.transform(lambda s:s.shift(1).rolling(20,min_periods=8).median()); d['r']=d.lv-past
print('\nEMBALO: r = views contra a mediana dos 20 anteriores')
for k in(1,2,3,5,10,20): x=d.groupby('channel_id').r.shift(k); m=x.notna()&d.r.notna(); dd=d.r-d.groupby('channel_id').r.transform('mean'); xx=x-d.groupby('channel_id').r.transform('mean'); print(' atraso',k,'correlacao',round(np.corrcoef(dd[m],xx[m])[0,1],3))
pr=d.groupby('channel_id').r.shift(1); ph=d.groupby('channel_id').t.diff().dt.total_seconds()/3600
for n,f in(('<0,3x',pr<-.5),('0,3 a 1x',(pr>=-.5)&(pr<0)),('1 a 3x',(pr>=0)&(pr<.5)),('3 a 10x',(pr>=.5)&(pr<1)),('10x ou mais',pr>=1)):
    q=d[f&d.r.notna()]; print('  anterior',n,'n',len(q),'-> este: mediana',round(10**q.r.median(),2),'x; chance de 3x',round((q.r>=np.log10(3)).mean()*100,1),'%; de 10x',round((q.r>=1).mean()*100,1),'%')
q=d[(pr>=1)&d.r.notna()]
for n,a,b in(('ate 12h',0,12),('12-30h',12,30),('30-72h',30,72),('+72h',72,1e9)): w=q[(ph[q.index]>a)&(ph[q.index]<=b)]; print('   depois de um 10x, proximo em',n,'n',len(w),'mediana',round(10**w.r.median(),2),'x')
sim=np.r_[np.nan,(E[1:]*E[:-1]).sum(1)]; sim[(c!=c.shift()).values]=np.nan; d['sim']=sim; w=d[(pr>=.5)&d.r.notna()&d.sim.notna()].copy(); w['s']=w.groupby('channel_id').sim.rank(pct=True); w=w[w.groupby('channel_id').sim.transform('size')>=8]
for n,a,b in(('assunto diferente',0,.33),('medio',.33,.67),('assunto parecido',.67,1.01)): z=w[(w.s>a)&(w.s<=b)]; print('   depois de um 3x+,',n,'n',len(z),'mediana',round(10**z.r.median(),2),'x, 3x de novo',round((z.r>=.477).mean()*100,1),'%')
# --- assuntos escondidos
def lift(mask,I,col='e3',t=taxa):   # observado / esperado pela taxa do proprio canal
    k=mask&I; ex=t[k].sum(); return (d[col].values[k].sum()/ex if ex>5 else np.nan),int(k.sum()),d.channel_id[k].nunique()
km=MiniBatchKMeans(60,random_state=0,n_init=5).fit(E); L=km.labels_; R=[]
for k in range(60): m=L==k; a=lift(m,IA); b=lift(m,~IA); R.append((k,*a,*b,lift(m,IA|~IA,'e',tx10)[0]))
R=pd.DataFrame(R,columns='k la na ca lb nb cb l10'.split()); R=R[(R.ca>=8)&(R.cb>=8)]; print('\nASSUNTOS: grupos validos',len(R),'correlacao do ganho entre as metades',round(spearmanr(R.la,R.lb)[0],2))
R['m']=np.minimum(R.la,R.lb); X=km.transform(E)
for nome,O in(('sobem nas 2 metades',R.sort_values('m',ascending=False).head(8)),('caem nas 2',R.assign(m=np.maximum(R.la,R.lb)).sort_values('m').head(6))):
    print(nome)
    for r in O.itertuples(): j=np.argsort(X[:,r.k])[:400]; ex=d.iloc[j].drop_duplicates('channel_id').title.str[:55].tolist()[:4]; print(f'  A {r.la:.2f} B {r.lb:.2f} 10x {r.l10:.2f} n {r.na+r.nb} canais {r.ca+r.cb}',ex)
# --- combinacoes 1, 2 e 3
B={}
for n,(s,e,l) in {'dur':(d.duration,[0,15,25,40,60,181],['ate15','15-25','25-40','40-60','60+']),'palavras':(d.title_word_count,[-1,4,8,12,99],['1-4','5-8','9-12','13+'])}.items(): x=pd.cut(s,e,labels=l); B.update({f'{n}={k}':(x==k).values for k in l})
for x in('title_question_count','title_number_count','title_exclamation_count','title_has_emojis','title_hashtags_count','has_transcript','thumb_has_text'): B[x+'+']=(d[x]>0).values; B[x+'0']=(d[x]<=0).values
for x in d.columns:
    if x.startswith(('hook_','emotion_')): B[x[:45]]=(d[x]>0).values
for x in('mean_flow','mean_frame_diff','max_frame_diff','mean_brightness','color_variance','speech_rate_wpm','person_presence_ratio','thumb_visual_complexity','thumb_mean_saturation','title_thumbnail_consistency','text_presence_ratio'): q=d.groupby('channel_id')[x].rank(pct=True).values; B[x+' alto']=q>.75; B[x+' baixo']=q<.25
gp=d.intervalo_h; B['intervalo<6h']=(gp<6).values; B['intervalo>48h']=(gp>48).values; B['fim de semana']=(d.dia>=5).values
sm=pd.Series(d.sim).groupby(c).rank(pct=True).values; B['parecido com o anterior']=sm>.75; B['diferente do anterior']=sm<.25
K=list(B); M=np.stack([B[k] for k in K]); y=d.e3.values; 
def busca(M,y,tx,I): return lambda idx:(y[I&np.logical_and.reduce(M[list(idx)])].sum(),tx[I&np.logical_and.reduce(M[list(idx)])].sum())
def roda(y,tx,n):
    fa,fb=busca(M,y,tx,IA),busca(M,y,tx,~IA); out=[]
    for idx in itertools.combinations(range(len(K)),n):
        o,e=fa(idx)
        if e<25: continue
        out.append((idx,o/e,(o-e)/np.sqrt(e)))
    out.sort(key=lambda r:-r[2]); return [(i,l,z,*fb(i)) for i,l,z in out[:25]],len(out)
for n in(1,2):
    T,N_=roda(y,taxa,n); rep=[t for t in T if t[4]>5]; lb=np.array([t[3]/t[4] for t in rep]); print(f'\nCOMBINACOES de {n}: testadas',N_,'| 25 melhores na metade A: ganho medio',round(np.mean([t[1] for t in T]),2),'-> metade B',round(np.average(lb,weights=[t[4] for t in rep]),2))
    for t in sorted(rep,key=lambda t:-(t[3]-t[4])/np.sqrt(t[4]))[:7]: print(f'   A {t[1]:.2f} B {t[3]/t[4]:.2f} (esperado B {t[4]:.0f})',' + '.join(K[j] for j in t[0]))
rng=np.random.default_rng(0); T2,_=roda(y,taxa,2); base=[t[0] for t in T2[:12]]; out=[]
fa,fb=busca(M,y,taxa,IA),busca(M,y,taxa,~IA)
for b in base:
    for j in range(len(K)):
        if j in b: continue
        o,e=fa((*b,j)); 
        if e>=20: out.append(((*b,j),o/e,(o-e)/np.sqrt(e)))
out=sorted({tuple(sorted(o[0])):o for o in out}.values(),key=lambda r:-r[2])[:20]; print('\nCOMBINACOES de 3'); r3=[(i,l,*fb(i)) for i,l,z in out]; print('  A',round(np.mean([r[1] for r in r3]),2),'-> B',round(sum(r[2] for r in r3)/sum(r[3] for r in r3),2)); [print(f'   A {r[1]:.2f} B {r[2]/r[3]:.2f}',' + '.join(K[j] for j in r[0])) for r in sorted(r3,key=lambda r:-r[2]/r[3])[:5]]
# --- canais que cresceram
S=[]
for k,x in d.groupby('channel_id'):
    x=x.sort_values('t'); s=(x.t.iloc[-1]-x.t.iloc[0]).days
    if s<200 or len(x)<60: continue
    a=x[x.t<x.t.iloc[0]+pd.Timedelta(days=90)]; b=x[x.t>x.t.iloc[-1]-pd.Timedelta(days=90)]
    if len(a)<10 or len(b)<10: continue
    e=E[a.index]; m=e.mean(0); S.append(dict(cresc=b.lv.median()-a.lv.median(),ini=a.lv.median(),subs=x.subscribers.iloc[0],por_semana=len(a)/12.9,regular=-(a.intervalo_h.std()/(a.intervalo_h.mean()+1)),dur=a.duration.median(),dur_varia=a.duration.std()/a.duration.mean(),foco=float((m**2).sum()),pal=a.title_word_count.mean(),fala=a.has_transcript.mean(),mov=a.mean_flow.median(),estouro=(a.y>=.477).mean(),muda_freq=np.log2((len(b)+1)/(len(a)+1)),muda_foco=float((E[b.index].mean(0)**2).sum()-(m**2).sum()),muda_dur=np.log2(b.duration.median()/max(1,a.duration.median())),semelh=float((E[b.index].mean(0)@m)/np.linalg.norm(E[b.index].mean(0))/np.linalg.norm(m)),curt=np.median(np.log10((a.likes.fillna(0)+1)/a.views.clip(lower=1))),topico=x.topics.iloc[0]))
S=pd.DataFrame(S); S['res']=S.cresc-np.poly1d(np.polyfit(S.ini,S.cresc,1))(S.ini); me=S.ini<S.ini.median(); print('\nCANAIS que da para acompanhar',len(S),'| cresceram 2x+',int((S.cresc>.3).sum()),'cairam pela metade',int((S.cresc<-.3).sum()),'| menor canal, inscritos',int(S.subs.min()))
F=[x for x in S if x not in('cresc','res','topico','subs')]
print(pd.DataFrame([(x,*(f'{r:+.2f}{"*" if p<.01 else ""}' for r,p in(spearmanr(S[x],S.res),spearmanr(S[x][me],S.res[me])))) for x in F],columns=['o que','todos','metade menor']).to_string(index=False)); print(S.groupby('topico').res.agg(['size','median']).round(2).sort_values('median').to_string())
