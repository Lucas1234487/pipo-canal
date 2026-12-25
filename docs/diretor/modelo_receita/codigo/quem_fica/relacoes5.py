# (1) melhor modelo com tudo, prova em metade do PC nunca usada (2) cardapio: tipos de abertura achados sozinhos, com taxa nas duas bases e quanto usamos
import io,contextlib,sys; 
with contextlib.redirect_stdout(io.StringIO()): from relacoes4 import *
from sklearn.svm import SVR; from sklearn.linear_model import Ridge; from sklearn.ensemble import ExtraTreesRegressor; from sklearn.mixture import GaussianMixture
def evs(L): return np.column_stack([f_(*L) for f_ in ev.values()]).astype(float)
cedo=lambda W_:(entra(W_)==0).astype(float)
def extra(W_,c_,X_,L_): return np.column_stack([X_,evs(L_),cedo(W_),junto(W_),ct(c_.mean(1)@EI.T)*12])
EA,EP2,EN2=extra(W0,c,XV,L0),extra(WP,cb,Xb,LP),None
r=np.random.default_rng(7); idx=r.permutation(len(yb)); H1,H2=idx[:len(idx)//2],idx[len(idx)//2:]; se=StandardScaler_=None
mu,sd=np.nanmean(EA,0),np.nanstd(EA,0)+1e-6; Z=lambda E_:np.nan_to_num((E_-mu)/sd)
F0b,FPb=np.hstack([full(c)*9,g(np.hstack([A_,Ez]))*.35,Z(EA)*.55]),np.hstack([full(cb)*9,g(np.hstack([Ab,Eb]))*.35,Z(EP2)*.55]); Tx=lambda i,j,X0,XP_:np.vstack([X0,XP_[i]]) if j else X0
rk=lambda p:rankdata(p)/len(p); t2=H2[yb[H2]!=1]; Yt=yb[t2]==2; print('(1) prova em',len(t2),'videos do PC nunca usados no treino')
def mods(X,Y,XT):
    P={}
    P['SVR']=np.mean([SVR(C=C,gamma=gm/X.shape[1]).fit(X,Y).predict(XT) for C,gm in((.5,.3),(1.,.2),(.8,.5))],0)
    P['Ridge']=Ridge(900).fit(X,Y).predict(XT)
    nb=1536; P['arvores (som, frase, cena)']=np.mean([lgb.train(dict(objective='huber',learning_rate=.025,num_leaves=13,min_data_in_leaf=35,feature_fraction=.25,bagging_fraction=.7,bagging_freq=1,lambda_l2=8,verbose=-1,num_threads=2,seed=q),lgb.Dataset(X[:,nb:],Y),420).predict(XT[:,nb:]) for q in range(3)],0)
    P['ExtraTrees']=ExtraTreesRegressor(400,min_samples_leaf=5,max_features=.2,n_jobs=2,random_state=0).fit(X[:,nb:],Y).predict(XT[:,nb:]); return P
Pa=mods(F0b,y.astype(float),FPb[t2]); X2,Y2=np.vstack([F0b,FPb[H1]]),np.r_[y,yb[H1]].astype(float); Pb2=mods(X2,Y2,FPb[t2])
for nome,P in(('treino so na base 0',Pa),('base 0 + metade do PC',Pb2)): print(f'  {nome}: '+' | '.join(f'{k} {AUC(Yt,p):.3f}' for k,p in P.items())+f' | JUNTOS {AUC(Yt,sum(rk(p) for p in P.values())):.3f}')
pj=sum(rk(p) for p in Pb2.values()); o=np.argsort(pj); n5=len(o)//5; print('  nos 20% que o modelo mais gosta, seguram',round(Yt[o[-n5:]].mean()*100),'% ; nos 20% de que menos gosta,',round(Yt[o[:n5]].mean()*100),'% (entre os que seguram ou soltam)')
# 2. cardapio
CM=dict(conflito=0,emocao=1,meme=2,escola=3,maos=4,com_cenario=5); sx=lambda G_:np.column_stack([np.clip(G_[g_],-2,2) for g_ in GR_]); tone=lambda c_:ct(c_.mean(1)@EI.T); mt,st=tone(c).mean(0),tone(c).std(0)
def alto(c_,W_,G_,L_,phr6,phr,voce): return np.column_stack([sx(G_),np.clip((tone(c_)-mt)/st,-2,2)*.7,evs(L_)*1.0,cedo(W_)*1.4,np.clip(junto(W_)*2,-1.5,1.5),phr6*1.8,phr*1.0,voce*1.5])
HA=alto(c,W0,gs_,L0,B['frase com 6+ palavras'].astype(float),F0.astype(float),B['frase fala com voce'].astype(float)); HP=alto(cb,WP,G_b,LP,(Fb&(npb>=6)).astype(float),Fb.astype(float),temb(W['pessoa que fala com voce']).astype(float)); HN=alto(cn,WN,gn_,LN,BN['frase com 6+ palavras'].astype(float),Fn.astype(float),BN['frase fala com voce'].astype(float)); mh,sh_=HA.mean(0),HA.std(0)+1e-6; nh=[g_.split(' (')[0] for g_ in GR_]+['tom '+t for t in TO]+list(ev)+['fala ja no 1o meio segundo','som e imagem sobem juntos','frase longa','tem frase','fala com voce']
from sklearn.decomposition import PCA; pc=PCA(16,random_state=0).fit((HA-mh)/sh_); K_=14; km5=KMeans(K_,n_init=12,random_state=5).fit(pc.transform((HA-mh)/sh_)[lid]); q0,qP,qN=km5.predict(pc.transform((HA-mh)/sh_)),km5.predict(pc.transform((HP-mh)/sh_)),km5.predict(pc.transform((HN-mh)/sh_)); R=[]
for k in range(K_): a,b=(q0==k)&lid,(qP==k); d=((HA[a].mean(0)-mh)/sh_); tp=np.argsort(-np.abs(d))[:9]; ig_=(qN==k)&kig; R.append((sal(y,a),sal(yb,b),(y[a]==2).mean()*100,(yb[b]==2).mean()*100,a.sum(),b.sum(),(qN[lidn]==k).mean()*100,np.median(vw[ig_]) if ig_.sum()>2 else np.nan,np.median(ig[ig_]) if ig_.sum()>2 else np.nan,ig_.sum(),', '.join(('+' if d[t]>0 else '-')+nh[t] for t in tp)))
print(f'\n(2) CARDAPIO: {K_} tipos de abertura; correlacao base x PC {np.corrcoef([r_[0] for r_ in R],[r_[1] for r_ in R])[0,1]:.2f}. segura-solta base|PC, % que segura, n, nossos (%, views e pulo no IG)'); R.sort(key=lambda t:-min(t[0],t[1])); [print(f'  {t[0]:+4.0f}|{t[1]:+4.0f}  {t[2]:.0f}%|{t[3]:.0f}% n {t[4]}/{t[5]} nossos {t[6]:.0f}% ({t[7]:.0f} views, pulo {t[8]:.0f}, n {t[9]}) {t[10]}') for t in R]
import pickle; pickle.dump(dict(km=km5,pc=pc,mh=mh,sh=sh_),open('/tmp/ml/cardapio.pkl','wb')); json.dump({str(k):[str(a) for a in v[(q0==k)&lid&(y==2)][:9]] for k in range(K_)},open('/tmp/ml/ver_cardapio.json','w'))
