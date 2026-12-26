import warnings; warnings.filterwarnings('ignore')
from base import *
import pickle,collections,re
from scipy.stats import spearmanr,rankdata
fx,E,b=np.load('fx.npy'),np.load('E.npy'),np.load('b20.npy'); r=fin/np.maximum(b,1); can=np.searchsorted(ini,np.arange(N),'right')-1
exec(open('a.py').read().split('def segue')[0].split("# seguidores no dia")[1]); exec('def segue'+open('a.py').read().split('def segue')[1].split('f0,f30')[0])
f_1,f7,f_15,f14=segue(-1),segue(7),segue(-15),segue(14); ganho=f7-f_1; antes=(f_1-f_15)/14*8; v7=ate(P,7); g=(ganho-antes); por=1000*g/np.maximum(v7,1); np.savez('ganho.npz',g=g,por=por,f_1=f_1,v7=v7)
q=E&np.isfinite(por); print('estouros com seguidores medidos',q.sum(),'| ganho liquido em 7 dias por mil views: pct 10,25,50,75,90',np.nanpercentile(por[q],[10,25,50,75,90]).round(2)); print('ganho liquido em 7 dias (pessoas): pct',np.nanpercentile(g[q],[10,25,50,75,90]).round())
for lo,hi in((1e4,3e4),(3e4,1e5),(1e5,1e6),(1e6,1e10)): k=q&(fin>=lo)&(fin<hi); print(f'  views {lo:.0f}-{hi:.0f}: n {k.sum()} por mil: mediana {np.median(por[k]):.2f} | pessoas: mediana {np.median(g[k]):.0f}')
Dt,ST,HT=pickle.load(open('txt.pkl','rb')); m=np.load('mus.npz'); F14=np.maximum(ate(P,14),1)
SIT=re.compile(r"\bpov\b|\bwhen\b|\bquando\b|\bme (trying|when|after|before|if|at)\b",re.I); PART=re.compile(r"\b(part|parte|pt\.?|ep\.?|episode|day|dia) ?\d+",re.I); VOCE=re.compile(r"\b(you|your|voc[eê]|seu|sua)\b",re.I); FOL=re.compile(r"\b(follow|siga|segue|sígueme|seguir)\b",re.I); FAM=re.compile(r"\b(mom|mum|dad|father|mother|sister|brother|husband|wife|boyfriend|girlfriend|bf|gf|friends?|kids|son|daughter|m[aã]e|pai|amig[oa]s?)\b",re.I); COMO=re.compile(r"\b(how|why|como|por ?qu[eê]|learn|tips?|dica)\b",re.I)
t=lambda i:(ST[i]+' '+Dt[i]).replace('\xa0',' '); Q=np.where(q)[0]
X={'curtidas/views':ate(L,14)/F14,'comentarios/views':ate(C,14)/F14,'envios/views':ate(S,14)/F14,'salvos/views':ate(K,14)/F14,'duracao':du,'tamanho do canal':f_1,'tamanho do estouro':fin,'som proprio':(m['dono']==au).astype(float)}
for nm,rx in(('situacao',SIT),('parte N',PART),('fala com voce',VOCE),('pede para seguir',FOL),('familia/amigo',FAM),('como/por que/dica',COMO)): x=np.full(N,np.nan); x[Q]=[bool(rx.search(t(i))) for i in Q]; X[nm]=x
x=np.full(N,np.nan); x[Q]=[bool(ST[i]) for i in Q]; X['texto na tela']=x
y=por
print('\no que acompanha mais seguidor por mil views, entre os estouros (correlacao de ordem; e so dentro do mesmo canal)')
for nm,x in X.items():
    k=q&np.isfinite(x); a=spearmanr(x[k],y[k]); 
    # dentro do canal: tira a media dos postos do canal
    rx_,ry=rankdata(x[k]),rankdata(y[k]); c=can[k]; o=np.argsort(c); 
    mu=lambda z:np.bincount(c,z,minlength=can.max()+1)/np.maximum(np.bincount(c,minlength=can.max()+1),1); w=np.bincount(c,minlength=can.max()+1)[c]>=3; dx=(rx_-mu(rx_)[c])[w]; dy=(ry-mu(ry)[c])[w]; cc=np.corrcoef(dx,dy)[0,1] if dx.std()>0 else np.nan
    print(f'  {nm:22s} n {k.sum():5d}  {a[0]:+.3f} (p {a[1]:.1e})   dentro do canal {cc:+.3f} (n {w.sum()})')
