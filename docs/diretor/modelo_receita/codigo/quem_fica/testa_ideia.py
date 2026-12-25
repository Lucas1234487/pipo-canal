# testa a CENA de abertura de uma ideia antes de produzir: como foram, na base, os videos com cena parecida
import sys,io,contextlib,pickle,numpy as np,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run')
with contextlib.redirect_stdout(io.StringIO()): from conceitos import emb
from sklearn.linear_model import Ridge; from sklearn.metrics import roc_auc_score as auc
C=pickle.load(open('/tmp/ml/cache4.pkl','rb')); n_=lambda x:x/np.linalg.norm(x,axis=-1,keepdims=True); I0,IP=n_(C['c'].mean(1)),n_(C['cb'].mean(1)); y,yb=C['y'],C['yb']; BK=np.load('/tmp/ml/clip/cenas.npz',allow_pickle=True); kb=[k for k in BK.files]; 
ref=n_(BK[[k for k in kb if BK[k].ndim==2 and BK[k].shape[1]==512][0]].astype(np.float32)); m0,mP=(I0@ref.T).mean(1),(IP@ref.T).mean(1)
w=[Ridge(3.).fit(X-X.mean(0),Y-1.).coef_ for X,Y in((I0,y),(IP,yb))]; mt=ref.mean(0)
def nota(P):
    E=n_(emb(P)); a,b=(I0@E.T)-m0[:,None],(IP@E.T)-mP[:,None]; R=[]
    for j in range(len(P)):
        q0,qp=a[:,j]>=np.percentile(a[:,j],94),b[:,j]>=np.percentile(b[:,j],94); R.append((auc(y[y!=1]==2,a[y!=1,j]),auc(yb[yb!=1]==2,b[yb!=1,j]),(y[q0]==2).mean()*100,(y[q0]==0).mean()*100,(yb[qp]==2).mean()*100,(yb[qp]==0).mean()*100,float((E[j]-mt)@w[0]),float((E[j]-mt)@w[1])))
    return np.array(R)
if __name__=='__main__':
    ref_p=[str(k) for k in BK['n']] if 'n' in kb else None
    if len(sys.argv)<2:
        print({k:BK[k].shape for k in kb})
        if ref_p: R=nota(ref_p); print('so pelo texto (sem olhar imagem) x mapa das imagens: correlacao',np.corrcoef(R[:,6]+R[:,7],R[:,0]+R[:,1])[0,1].round(2),'| base x PC',np.corrcoef(R[:,0],R[:,1])[0,1].round(2),'| top 6% base x PC',np.corrcoef(R[:,2]-R[:,3],R[:,4]-R[:,5])[0,1].round(2))
    else:
        L=[l.strip() for l in open(sys.argv[1],encoding='utf-8') if '|' in l]; R=nota([l.split('|')[1].strip() for l in L]); o=np.argsort(-(R[:,0]+R[:,1])); print('cena | nota base/PC (0,50 = tanto faz) | 6% mais parecidos: segura/solta base, PC'); [print(f'{L[i].split("|")[0].strip():70s} {R[i,0]:.2f}/{R[i,1]:.2f} | {R[i,2]:.0f}/{R[i,3]:.0f}, {R[i,4]:.0f}/{R[i,5]:.0f}') for i in o]
