# (a) formas de curva de som e movimento (b) qual segundo pesa mais (c) para quem a frase funciona (d) assuntos das frases, em grupos. Descobre na base 0, confirma no PC
import io,contextlib,sys,warnings; warnings.filterwarnings('ignore'); sys.argv=['x','/tmp/ml/snap/pc1.npz']
with contextlib.redirect_stdout(io.StringIO()): from confirma_pc import *
from sklearn.linear_model import LogisticRegressionCV; eb_=yb!=1; sal=lambda Y,k:((Y[k]==2).mean()-(Y[k]==0).mean())*100 if k.sum() else np.nan; lim=lambda w_:np.where(np.isnan(np.where(np.isfinite(w_),w_,np.nan)),np.nanmedian(np.where(np.isfinite(w_),w_,np.nan).reshape(-1,9),0),np.where(np.isfinite(w_),w_,0)).astype(float); W0,WP,WN=lim(w),lim(wb),lim(wn); suav=lambda x:np.stack([x[:,i*4:i*4+4].mean(1) for i in range(10)],1)
print('(a) FORMAS DE CURVA (cada numero = meio segundo; 0 = fraco, 9 = forte). segura menos solta: base 0 | PC | nossos')
for n_ in('vol','mov','ataque','luz'):
    j=CH.index(n_); f_=lambda A_:(lambda x:(x-x.mean(1,keepdims=True))/(x.std(1,keepdims=True)+1e-6))(suav(A_[:,:,j])); a0,ap,an3=f_(W0),f_(WP),f_(WN); km3=KMeans(12,n_init=6,random_state=2).fit(a0[~te]); g0,gp,gn3=km3.predict(a0),km3.predict(ap),km3.predict(an3); L=[]
    for q in range(12): ce=km3.cluster_centers_[q]; d=(ce-ce.min())/(ce.max()-ce.min()); L.append((sal(y,g0==q),sal(yb,gp==q),(g0==q).sum(),(gp==q).sum(),(gn3==q).mean()*100,''.join(str(int(round(v*9))) for v in d)))
    print(f' {n_}: correlacao base x PC {np.corrcoef([l[0] for l in L],[l[1] for l in L])[0,1]:.2f}'); [print(f'    {l[5]}  {l[0]:+4.0f} | {l[1]:+4.0f} (n {l[2]}/{l[3]}) nossos {l[4]:.0f}%') for l in sorted(L,key=lambda l:-min(l[0],l[1]))]
print('\n(b) QUAL PEDACO PESA MAIS (acerto no PC usando so aquele pedaco)'); TF_=[0,.5,1,2,3,4.5]
Y0=(y[e]==2)
def ac(X0,XP): m=LogisticRegression(C=.02 if X0.shape[1]>100 else .5,max_iter=400).fit((X0[e]-X0[e].mean(0))/(X0[e].std(0)+1e-6),Y0); return AUC(yb[eb_]==2,m.decision_function((XP[eb_]-X0[e].mean(0))/(X0[e].std(0)+1e-6)))
print('  imagem em: '+' | '.join(f'{TF_[i]} s {ac(c[:,i],cb[:,i]):.3f}' for i in range(6))); print('  som e movimento em: '+' | '.join(f'{i}-{i+1} s {ac(W0[:,i*8:i*8+8].reshape(len(W0),-1),WP[:,i*8:i*8+8].reshape(len(WP),-1)):.3f}' for i in range(5))); print('  so som: '+' | '.join(f'{i}-{i+1} s {ac(W0[:,i*8:i*8+8,5:].reshape(len(W0),-1),WP[:,i*8:i*8+8,5:].reshape(len(WP),-1)):.3f}' for i in range(5)),'| so movimento: '+' | '.join(f'{i}-{i+1} s {ac(W0[:,i*8:i*8+8,4:5].reshape(len(W0),-1),WP[:,i*8:i*8+8,4:5].reshape(len(WP),-1)):.3f}' for i in range(5)))
print('\n(c) PARA QUEM A FRASE DE 6+ PALAVRAS FUNCIONA: ganho da frase (com x sem), em pontos de segura menos solta'); XV_,Xb_=XV,Xb; jf=nv.index('frase de 6+ palavras')
an_b=np.max([(cb.mean(1)@z['e'].astype(np.float32).T)[:,list(z['n']).index(q)] for q in('desenho animado 2D','animacao 3D','jogo')],0)-np.max([(cb.mean(1)@z['e'].astype(np.float32).T)[:,list(z['n']).index(q)] for q in('pessoa falando para a camera','rosto de perto','grupo de pessoas','danca','esporte')],0); ani_b=an_b>np.percentile(an_[tr0],85) if len(an_)==len(v) else an_b>np.percentile(an_b,85)
S_={'conflito na cena':(XV[:,0]>0,Xb[:,0]>0),'com maos, algo por acontecer':(XV[:,4]>0,Xb[:,4]>0),'cenario vazio':(XV[:,5]==0,Xb[:,5]==0),'som forte que baixa':(XV[:,10]>0,Xb[:,10]>0),'som fraco no comeco':(XV[:,10]==0,Xb[:,10]==0),'para e anda':(XV[:,11]>0,Xb[:,11]>0),'cara de animacao':(ani,ani_b)}
for k_,(a,b) in S_.items(): g_=lambda Y,l,X,k:sal(Y,l&k&(X[:,jf]>0))-sal(Y,l&k&(X[:,jf]==0)); print(f'  {k_:32s} base {g_(y,lid,XV,a):+4.0f} | PC {g_(yb,lb,Xb,b):+4.0f}')
print('\n(d) ASSUNTOS DAS FRASES (grupos de sentido)'); i0=np.where(F0&(np.array([len(q) for q in wd])>=4))[0]; ib=np.where(Fb&(npb>=4))[0]; Z0=emb([T[j][:180] for j in i0]); Zb_=emb([Tb[j][:180] for j in ib]); km4=KMeans(16,n_init=8,random_state=3).fit(np.vstack([Z0,Zb_])); h0,hb=km4.labels_[:len(i0)],km4.labels_[len(i0):]; L=[]
for q in range(16):
    a,b=i0[h0==q],ib[hb==q]
    if len(a)<14 or len(b)<8: continue
    al=[T[j] for j in a[np.argsort(-(Z0[h0==q]@km4.cluster_centers_[q]))][:3]]; L.append((sal(y,np.isin(np.arange(len(y)),a)),sal(yb,np.isin(np.arange(len(yb)),b)),len(a),len(b),' / '.join(t[:48] for t in al)))
print(f'  correlacao base x PC {np.corrcoef([l[0] for l in L],[l[1] for l in L])[0,1]:.2f}'); [print(f'  {a:+4.0f} | {b:+4.0f} (n {n1}/{n2}) {t}') for a,b,n1,n2,t in sorted(L,key=lambda l:-min(l[0],l[1]))]
