import warnings; warnings.filterwarnings('ignore')
from base import *
import pickle,re
from scipy.stats import spearmanr,rankdata
from sklearn.feature_extraction.text import HashingVectorizer
from scipy import sparse
E,fx=np.load('E.npy'),np.load('fx.npy'); G=np.load('ganho.npz'); por,g,f1=G['por'],G['g'],G['f_1']; can=np.searchsorted(ini,np.arange(N),'right')-1; Dt,ST,HT=pickle.load(open('txt.pkl','rb')); LIM=re.compile(r'#(fyp|foryou|foryoupage|viral|parati|trending|xyzbca|tiktok)\w*|@\S+|https?://\S+',re.I)
I=np.where(E&np.isfinite(por))[0]; W=np.unique(np.concatenate([np.arange(max(ini[can[i]],i-20),i+1) for i in I])); pos=np.full(N,-1); pos[W]=np.arange(len(W)); X=HashingVectorizer(n_features=2**18,alternate_sign=False,norm=None).transform([LIM.sub(' ',(ST[i]+' '+Dt[i]).replace('\xa0',' ')) for i in W]).tocsr(); df=np.asarray((X>0).sum(0)).ravel(); X=X@sparse.diags(np.log((1+X.shape[0])/(1+df))+1); n=np.sqrt(np.asarray(X.multiply(X).sum(1)).ravel()); X=(sparse.diags(1/np.maximum(n,1e-9))@X).tocsr()
s=np.full(len(I),np.nan)
for k,i in enumerate(I):
    j=np.arange(max(ini[can[i]],i-20),i)
    if len(j)>=8 and n[pos[i]]>0: s[k]=np.asarray((X[pos[j]]@X[pos[i]].T).todense()).mean()
k=np.isfinite(s); y=por[I]; print('estouro parecido com o canal x seguidor por mil views:',np.round(spearmanr(s[k],y[k]),4),'n',k.sum()); q=np.quantile(s[k],[0,.25,.5,.75,1]); print('  quartos (do menos ao mais parecido): mediana por mil',[round(float(np.median(y[k][(s[k]>=a)&(s[k]<=b)])),2) for a,b in zip(q[:-1],q[1:])])
d_=du[I]; print('por duracao (mediana de seguidores por mil views no estouro):',{f'{a}-{b}s':(round(float(np.median(y[(d_>a)&(d_<=b)])),2),int(((d_>a)&(d_<=b)).sum())) for a,b in((0,10),(10,20),(20,35),(35,60),(60,180),(180,900))})
F=np.maximum(ate(P,14),1)
for nm,M in(('salvos',K),('comentarios',C),('envios',S)): t=(np.maximum(ate(M,14),0)/F)[I]; q=np.quantile(t,[0,1/3,2/3,1]); print(nm,'por view, em tercos:',[round(float(np.median(y[(t>=a)&(t<=b)])),2) for a,b in zip(q[:-1],q[1:])])
# robustez dos 4 efeitos de texto e do "repete o melhor": 1a x 2a metade do periodo, e ingles x outros
ex=np.load('ex.npy'); en=np.load('mus.npz')['en']; q=np.where(fx)[0]; T=[(ST[i]+' \n '+re.sub(r'#\S+|@\S+',' ',Dt[i])).replace('\xa0',' ') for i in q]; gg=lambda p:np.array([bool(re.search(p,t,re.I)) for t in T]); K_={'texto na tela':np.array([bool(ST[i]) for i in q]),'situacao':gg(r"\bpov\b|\bwhen\b|\bquando\b|\bcuando\b|\bme (trying|when|after|before|if|at)\b"),'gente':gg(r"\b(friends?|bestie|boyfriend|girlfriend|bf|gf|husband|wife|amig[oa]s?|namorad[oa]|marido|esposa|mom|mum|dad|father|mother|sister|brother|kids?|son|daughter|m[aã]e|pai|irm[aã]o?|filh[oa]s?)\b"),'nao, nunca':gg(r"\b(never|no one|nobody|not|don.?t|can.?t|nunca|ningu[eé]m|n[aã]o)\b"),'repete o melhor (25% de cima)':ex[q]>=np.nanquantile(ex[q],.75)}
Y=E[q].astype(float); cc=can[q]; t2=ct[q]>np.median(ct[q].astype('datetime64[s]').astype(int)).astype('datetime64[s]') if False else ct[q].astype('datetime64[s]').astype(int)>np.median(ct[q].astype('datetime64[s]').astype(int))
def rr(k,sub): m=cc.max()+1; tx=np.bincount(cc[sub],Y[sub],minlength=m)/np.maximum(np.bincount(cc[sub],minlength=m),1); z=k&sub; w=(~k)&sub; return Y[z].sum()/max(1e-9,tx[cc[z]].sum())/(Y[w].sum()/max(1e-9,tx[cc[w]].sum()))
print('com x sem, no proprio canal:'); [print(f'  {nm:30s} 1a metade {rr(k,~t2):.2f}x | 2a metade {rr(k,t2):.2f}x | ingles {rr(k,en[q]):.2f}x | outras linguas {rr(k,~en[q]):.2f}x | ate 5 mil seguidores {rr(k,f1[q]<=5000):.2f}x') for nm,k in K_.items()]
