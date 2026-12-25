# "a conta" que da para ler: poucas caracteristicas com nome, peso e curva. Escolha por estabilidade (100 reamostragens), teste a parte.
import sys,json,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); from snapdados import *; from sklearn.linear_model import LogisticRegression; from sklearn.metrics import roc_auc_score as AUC; from scipy.stats import spearmanr
def nomeadas(c,f,w,ref=None):
    z=np.load('/tmp/ml/clip/conceitos.npz'); e=z['e'].astype(np.float32); s0=c[:,0]@e.T; sm=c.mean(1)@e.T; s0=s0-s0.mean(1,keepdims=True); sm=sm-sm.mean(1,keepdims=True); n=['tela: '+x for x in z['n']]+['1o quadro: '+x for x in z['n']]; muda=1-(c[:,0]*c[:,3]).sum(1); estavel=(c[:,1:]*c[:,:-1]).sum(2).mean(1)
    X=np.hstack([sm,s0,f[:,:-1],muda[:,None],estavel[:,None]]); return X.astype(np.float32),n+NOMES[:-1]+['imagem muda de 0 a 2 s','imagem parecida entre quadros']
def prep(X,tr):
    med=np.nanmedian(X[tr],0); lo,hi=np.nanpercentile(X[tr],[1,99],0); f=lambda Z:np.clip(np.where(np.isnan(Z),med,Z),lo,hi); m,s=f(X[tr]).mean(0),f(X[tr]).std(0)+1e-6; return lambda Z:(f(Z)-m)/s
if __name__=='__main__':
    v,y,s,c,f,w=carrega(); X,n=nomeadas(c,f,w); te=s=='test'; tr=np.where(~te)[0]; g=prep(X,tr); Z=g(X); ex=y!=1; a=tr[ex[tr]]; b=np.where(te&ex)[0]; t=np.where(te)[0]; rng=np.random.default_rng(0); print('treino',len(a),'teste',len(b),'caracteristicas',len(n))
    u=sorted(((AUC(y[a]==2,Z[a,j]),AUC(y[b]==2,Z[b,j]),n[j]) for j in range(len(n))),key=lambda r:-abs(r[0]-.5)); print('\nsozinhas, as 24 mais fortes (treino/teste; >0,5 segura, <0,5 solta)'); [print(f'  {p:.3f} {q:.3f} {m}') for p,q,m in u[:24]]
    fr=np.zeros(len(n)); sg=np.zeros(len(n))
    for k in range(60): i=rng.choice(a,len(a)//2,replace=False); m=LogisticRegression(penalty='l1',C=.02 if len(a)>2500 else .05,solver='liblinear').fit(Z[i],y[i]==2); fr+=m.coef_[0]!=0; sg+=np.sign(m.coef_[0])
    o=np.argsort(-fr); 
    for q in(6,10,15,25):
        k=o[:q]; m=LogisticRegression(C=1).fit(Z[a][:,k],y[a]==2); p=m.decision_function(Z[:,k]); print(f'conta com {q} termos: TESTE acerta {AUC(y[b]==2,p[b]):.3f} correlacao {spearmanr(p[t],y[t])[0]:.3f}')
    k=o[:15]; m=LogisticRegression(C=1).fit(Z[a][:,k],y[a]==2); print('\nA CONTA (15 termos): pontos por 1 desvio; frequencia com que foi escolhida'); [print(f'  {m.coef_[0][j]:+.2f}  {fr[k[j]]/60*100:3.0f}%  {n[k[j]]}') for j in np.argsort(-np.abs(m.coef_[0]))]
