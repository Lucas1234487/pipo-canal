import warnings; warnings.filterwarnings('ignore')
import pickle,numpy as np,pandas as pd,collections
d=pickle.load(open('/tmp/ml/base.pkl','rb')); d['t']=pd.to_datetime(d.publishedAt); d=d.sort_values(['channel_id','t']).reset_index(drop=True); d=d[d.t<d.t.max()-pd.Timedelta(days=14)].reset_index(drop=True); v=d.views.astype(float).values; can=d.channel_id.factorize()[0]; N=len(d); ini=np.r_[0,np.where(np.diff(can))[0]+1,N]
b=np.full(N,np.nan); dep=np.full(N,np.nan)
for a,z in zip(ini[:-1],ini[1:]):
    for i in range(a,z):
        if i-a>=10: b[i]=np.median(v[max(a,i-20):i])
        if z-i-1>=10: dep[i]=np.median(v[i+1:i+21])
r=v/np.maximum(b,1); print('videos',N,'canais',len(ini)-1,'| mediana do canal: pct 5,25,50,75',np.nanpercentile(b,[5,25,50,75]).round())
for nm,k in (('todos',np.isfinite(r)),('mediana ate 5 mil',b<=5000),('ate 20 mil',b<=20000),('ate 100 mil',b<=100000)): print(f'{nm:18s} videos {k.sum():6d} canais {len(np.unique(can[k])):4d} | >=5x {100*np.mean(r[k]>=5):.2f}% >=10x {100*np.mean(r[k]>=10):.2f}% (n {int((r[k]>=10).sum())}) | depois do estouro, 20 seguintes/20 anteriores mediana {np.nanmedian((dep/b)[k&(r>=10)]):.2f}, subiu 2x+ {100*np.nanmean((dep/b)[k&(r>=10)&np.isfinite(dep)]>=2):.0f}%')
FE=['duration','title_word_count','title_question_count','title_has_emojis','title_number_count','title_hashtags_count','title_caps_count','title_exclamation_count','has_transcript','speech_rate_wpm','title_sentiment','emotion_anger','emotion_disgust','emotion_fear','emotion_joy','emotion_neutral','emotion_sadness','emotion_surprise']+[c for c in d.columns if c.startswith('hook_') and not c.endswith('_y')]+['mean_frame_diff','max_frame_diff','mean_brightness','color_variance','mean_entropy','text_presence_ratio','person_presence_ratio','mean_person_count','thumb_has_person','thumb_has_animal','thumb_has_food','thumb_face_count','thumb_largest_face_ratio','thumb_has_text','thumb_text_ratio','title_thumbnail_consistency']
import re; T=d.title.fillna('').values; SIT=re.compile(r"\bpov\b|\bwhen\b|\bquando\b|\bme (trying|when|after|before|if|at)\b",re.I); FAM=re.compile(r"\b(mom|mum|mother|dad|father|sister|brother|grandma|husband|wife|boyfriend|girlfriend|friends?|kids|son|daughter|m[aã]e|pai|amig[oa]s?)\b",re.I); NEG=re.compile(r"\b(never|no one|nobody|not|don.?t|can.?t|nunca|n[aã]o|no)\b",re.I)
d['T situacao']=[bool(SIT.search(x)) for x in T]; d['T familia']=[bool(FAM.search(x)) for x in T]; d['T nao/nunca']=[bool(NEG.search(x)) for x in T]; d['ate 15 s']=d.duration<=15; d['15 a 30 s']=(d.duration>15)&(d.duration<=30); d['30 a 60 s']=(d.duration>30)&(d.duration<=60); d['mais de 60 s']=d.duration>60; FE+=['T situacao','T familia','T nao/nunca','ate 15 s','15 a 30 s','30 a 60 s','mais de 60 s']
# parecido com os 3 melhores dos 20 anteriores
from sklearn.feature_extraction.text import HashingVectorizer
from scipy import sparse
H=HashingVectorizer(n_features=2**18,alternate_sign=False,norm=None).transform([re.sub(r'#shorts?\b','',x,flags=re.I) for x in T]).tocsr(); df=np.asarray((H>0).sum(0)).ravel(); H=H@sparse.diags(np.log((1+N)/(1+df))+1); n=np.sqrt(np.asarray(H.multiply(H).sum(1)).ravel()); H=(sparse.diags(1/np.maximum(n,1e-9))@H).tocsr()
def volta(i):
    a=max(ini[can[i]],i-20); j=np.arange(a,i)
    if len(j)<10: return np.nan,np.nan
    s=np.asarray((H[j]@H[i].T).todense()).ravel(); o=np.argsort(-v[j]); return s[o[:3]].mean()-s[o[3:]].mean(),s.mean()
X=d[FE].astype(float).values
for lim,mn in ((5,'5x'),(10,'10x')):
    I=np.where((r>=lim)&(v>=10000))[0]; dc=collections.defaultdict(lambda:collections.defaultdict(list)); A=collections.defaultdict(list); B=collections.defaultdict(list); rng=np.random.default_rng(0)
    for i in I:
        a,z=ini[can[i]],ini[can[i]+1]; j=np.r_[np.arange(max(a,i-20),i),np.arange(i+1,min(z,i+21))]; j=j[np.isfinite(r[j])&(r[j]<2)]
        if len(j)<8: continue
        for k,f in enumerate(FE):
            q=X[j,k]; q=q[np.isfinite(q)]
            if np.isfinite(X[i,k]) and len(q)>=5: dc[f][can[i]].append(X[i,k]-q.mean()); A[f].append(X[i,k]); B[f].append(q.mean())
        xi=volta(i); js=rng.choice(j,min(5,len(j)),replace=False); q=np.array([volta(k) for k in js])
        for t,nmz in enumerate(('repete o melhor do canal','parecido com os 20 anteriores')):
            if np.isfinite(xi[t]) and np.isfinite(q[:,t]).sum()>=2: m=np.nanmean(q[:,t]); dc[nmz][can[i]].append(xi[t]-m); A[nmz].append(xi[t]); B[nmz].append(m)
    R=[]
    for f in dc: c=np.array([np.mean(x) for x in dc[f].values()]); R.append((c.mean()/(c.std(ddof=1)/np.sqrt(len(c))+1e-12),f,len(A[f]),len(c),np.mean(A[f]),np.mean(B[f])))
    R.sort(key=lambda t:-t[0]); print(f'\nESTOURO {mn}: {len(I)} videos'); [print(f'  {f[:62]:62s} n {n_:4d} canais {k:3d}  estouro {a:9.3f} normal {bb:9.3f}  t {t:+.1f}') for t,f,n_,k,a,bb in R if abs(t)>1.8]
