# combinacoes: chance de estouro contra a media do proprio canal (base TikTok, faixa nossa)
import warnings; warnings.filterwarnings('ignore')
from base import *
import pickle,re
from sklearn.feature_extraction.text import HashingVectorizer
from scipy import sparse
fx,E=np.load('fx.npy'),np.load('E.npy'); can=np.searchsorted(ini,np.arange(N),'right')-1; Dt,ST,HT=pickle.load(open('txt.pkl','rb')); q=np.where(fx)[0]
T=[(ST[i]+' \n '+re.sub(r'#\S+|@\S+|https?://\S+',' ',Dt[i])).replace('\xa0',' ') for i in q]; g=lambda p:np.array([bool(re.search(p,t,re.I)) for t in T])
tela=np.array([bool(ST[i]) for i in q]); sit=g(r"\bpov\b|\bwhen\b|\bquando\b|\bcuando\b|\bme (trying|when|after|before|if|at)\b"); rel=g(r"\b(friends?|bestie|bff|boyfriend|girlfriend|bf|gf|husband|wife|amig[oa]s?|namorad[oa]|marido|esposa|mom|mum|mother|dad|father|sister|brother|grandma|kids?|son|daughter|parents?|m[aã]e|pai|irm[aã]o?|filh[oa]s?)\b"); neg=g(r"\b(never|no one|nobody|not|don.?t|can.?t|nunca|ningu[eé]m|n[aã]o)\b"); cur=du[q]<=10
# parecido com os 3 melhores dos 20 anteriores: em blocos por canal
LIM=re.compile(r'#(fyp|foryou|foryoupage|viral|parati|trending|xyzbca|tiktok)\w*|@\S+|https?://\S+',re.I); cs=np.unique(can[q]); ex=np.full(N,np.nan); HV=HashingVectorizer(n_features=2**18,alternate_sign=False,norm=None); alvo=np.zeros(N,bool); alvo[q]=True
dfc=np.zeros(2**18); nd=0; rng=np.random.default_rng(0)
for c in rng.choice(cs,min(600,len(cs)),replace=False): a,z=ini[c],ini[c+1]; X=HV.transform([LIM.sub(' ',(ST[i]+' '+Dt[i]).replace('\xa0',' ')) for i in range(a,z)]); dfc+=np.asarray((X>0).sum(0)).ravel(); nd+=z-a
idf=sparse.diags(np.log((1+nd)/(1+dfc))+1)
for c in cs:
    a,z=ini[c],ini[c+1]
    if z-a<12: continue
    X=(HV.transform([LIM.sub(' ',(ST[i]+' '+Dt[i]).replace('\xa0',' ')) for i in range(a,z)])@idf).tocsr(); n=np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()); X=sparse.diags(1/np.maximum(n,1e-9))@X; G=(X@X.T).tocsr() if z-a<=1500 else None
    if G is None: continue
    for i in np.where(alvo[a:z])[0]:
        j=np.arange(max(0,i-20),i); j=j[np.isfinite(fin[a+j])]
        if len(j)<10 or n[i]==0: continue
        s=np.asarray(G[i].todense()).ravel()[j]; o=np.argsort(-fin[a+j]); ex[a+i]=s[o[:3]].mean()-s[o[3:]].mean()
np.save('ex.npy',ex); x=ex[q]; ok=np.isfinite(x); cc=can[q]; y=E[q].astype(float); m=cs.max()+1; tx=np.bincount(cc,y,minlength=m)/np.maximum(np.bincount(cc,minlength=m),1); esp=tx[cc]; volta=x>=np.nanquantile(x,.75); rr=lambda k:(y[k].sum()/max(1e-9,esp[k].sum()),k.sum(),100*y[k].mean()); print('media geral da faixa: 1 estouro a cada',round(1/y.mean()))
cu=np.nanquantile(x,[0,.25,.5,.75,.9,.97,1]); print('repete o melhor, por faixa:',' '.join(f'{rr(ok&(x>=a)&(x<=b))[0]:.2f}x' for a,b in zip(cu[:-1],cu[1:])))
for nm,k in (('nenhuma das 4 e longe do melhor',~tela&~sit&~rel&~neg&ok&(x<=0)),('texto na tela',tela),('gente (amigo, casal, familia)',rel),('texto + situacao',tela&sit),('texto + gente',tela&rel),('texto + situacao + gente',tela&sit&rel),('repete o melhor',volta&ok),('repete + texto',volta&ok&tela),('repete + texto + gente',volta&ok&tela&rel),('repete + texto + (situacao ou gente ou nao/nunca)',volta&ok&tela&(sit|rel|neg)),('repete + texto + 2 dos 3',volta&ok&tela&((sit.astype(int)+rel+neg)>=2)),('idem, ate 10 s',volta&ok&tela&((sit.astype(int)+rel+neg)>=1)&cur)): a=rr(k); print(f'  {nm:52s} {a[0]:.2f}x a chance do proprio canal (n {a[1]}, estouros {int(y[k].sum())})')
