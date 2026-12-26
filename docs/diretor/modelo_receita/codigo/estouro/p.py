# o "repete o melhor" sobrevive sem repostagem (legenda quase igual) e sem os do mesmo dia?
import warnings; warnings.filterwarnings('ignore')
exec(open('/tmp/estouro/yt.py').read().split("X=d[FE]")[0].replace('print(','(lambda *a,**k:None)('))
def det(i,Hx,vv,inn,tt):
    a=max(inn,i-20); j=np.arange(a,i)
    if len(j)<10: return (np.nan,)*3
    s=np.asarray((Hx[j]@Hx[i].T).todense()).ravel(); dias=(tt[i]-tt[j]).astype('timedelta64[h]').astype(float)/24; k=dias>=1; j2,s2=j[k],s[k]
    if len(j2)<10: return s.max(),np.nan,s.mean()
    o=np.argsort(-vv[j2]); return s.max(),s2[o[:3]].mean()-s2[o[3:]].mean(),s.mean()
tt=d.t.values; Z=np.array([det(i,H,v,ini[can[i]],tt) for i in range(N)]); mx,ex=Z[:,0],Z[:,1]
def rr(k,sub,y): m=can.max()+1; tx=np.bincount(can[sub],y[sub],minlength=m)/np.maximum(np.bincount(can[sub],minlength=m),1); z=k&sub; w=(~k)&sub; return y[z].sum()/tx[can[z]].sum()/(y[w].sum()/tx[can[w]].sum()),z.sum()
y=(r>=5).astype(float); y10=(r>=10).astype(float)
for nm,sub in (('YOUTUBE todos',np.isfinite(ex)&np.isfinite(r)),('sem legenda quase igual (<0,9) e so com videos de outro dia',np.isfinite(ex)&np.isfinite(r)&(mx<.9)),('sem legenda parecida (<0,6)',np.isfinite(ex)&np.isfinite(r)&(mx<.6))):
    k=ex>=np.nanquantile(ex[sub],.9); print(f'{nm:62s} n {sub.sum()} | 10% que mais repetem o melhor x resto: 5x {rr(k,sub,y)[0]:.2f}, 10x {rr(k,sub,y10)[0]:.2f}')
# TikTok
from base import fin as f2,ini as in2,ct as c2,N as N2
import pickle; from sklearn.feature_extraction.text import HashingVectorizer as HV_
fx,E=np.load('fx.npy'),np.load('E.npy').astype(float); can2=np.searchsorted(in2,np.arange(N2),'right')-1; Dt,ST,HT=pickle.load(open('txt.pkl','rb')); LIM=re.compile(r'#(fyp|foryou|foryoupage|viral|parati|trending|xyzbca|tiktok)\w*|@\S+|https?://\S+',re.I); hv=HV_(n_features=2**18,alternate_sign=False,norm=None); rng=np.random.default_rng(0); cs=np.unique(can2[fx]); ch=np.unique(can2[E>0]); cs=np.unique(np.r_[ch,rng.choice(cs,300,replace=False)]); mx2=np.full(N2,np.nan); ex2=np.full(N2,np.nan); dfc=np.zeros(2**18); nd=0
for c in rng.choice(cs,400,replace=False): a,z=in2[c],in2[c+1]; X=hv.transform([LIM.sub(' ',(ST[i]+' '+Dt[i]).replace('\xa0',' ')) for i in range(a,z)]); dfc+=np.asarray((X>0).sum(0)).ravel(); nd+=z-a
idf=sparse.diags(np.log((1+nd)/(1+dfc))+1)
for c in cs:
    a,z=in2[c],in2[c+1]
    if z-a<12 or z-a>1500: continue
    X=(hv.transform([LIM.sub(' ',(ST[i]+' '+Dt[i]).replace('\xa0',' ')) for i in range(a,z)])@idf).tocsr(); n=np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()); X=(sparse.diags(1/np.maximum(n,1e-9))@X).tocsr(); G=(X@X.T).tocsr()
    for i in np.where(fx[a:z])[0]:
        j=np.arange(max(0,i-20),i); j=j[np.isfinite(f2[a+j])]
        if len(j)<10 or n[i]==0: continue
        s=np.asarray(G[i].todense()).ravel()[j]; mx2[a+i]=s.max(); k=(c2[a+i]-c2[a+j])>=np.timedelta64(24,'h'); s,jj=s[k],j[k]
        if len(jj)<10: continue
        o=np.argsort(-f2[a+jj]); ex2[a+i]=s[o[:3]].mean()-s[o[3:]].mean()
def rr2(k,sub): m=can2.max()+1; tx=np.bincount(can2[sub],E[sub],minlength=m)/np.maximum(np.bincount(can2[sub],minlength=m),1); z=k&sub; w=(~k)&sub; return E[z].sum()/tx[can2[z]].sum()/(E[w].sum()/tx[can2[w]].sum())
b0=np.isfinite(ex2)&fx
for nm,sub in (('TIKTOK todos, so contra videos de outro dia',b0),('sem legenda quase igual (<0,9)',b0&(mx2<.9)),('sem legenda parecida (<0,6)',b0&(mx2<.6))): k=ex2>=np.nanquantile(ex2[sub],.9); print(f'{nm:62s} n {sub.sum()} | 10% que mais repetem o melhor x resto: {rr2(k,sub):.2f}')
