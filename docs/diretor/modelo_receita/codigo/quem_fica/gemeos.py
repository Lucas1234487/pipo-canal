# videos quase iguais no assunto e no visual, com resultado oposto: o que mudou entre eles?
from formula import *; from scipy.stats import binomtest
v,y,s,c,f,w,Z,nm,E1,V1,T1=dados(); C=np.concatenate([c.mean(1),c[:,0]],1); C/=np.linalg.norm(C,axis=1,keepdims=True); a,b=np.where(y==2)[0],np.where(y==0)[0]; S=C[a]@C[b].T; S-=.5*(S.mean(0,keepdims=True)-S.mean()); from scipy.optimize import linear_sum_assignment; i,j=linear_sum_assignment(-S); q=(C[a[i]]*C[b[j]]).sum(1); print('pares',len(i),'semelhanca mediana',round(np.median(q),3)); 
for cor in(.80,.86):
    k=q>=cor; A,B=a[i[k]],b[j[k]]; print(f'\npares com semelhanca >= {cor}:',k.sum())
    if k.sum()<60: continue
    h=np.random.default_rng(0).random(len(A))<.5; R=[]
    for t,n in enumerate(nm):
        if n.startswith(('tela:','1o quadro:')): continue
        d=Z[A,t]-Z[B,t]; u=d!=0; f1=lambda m:(d[m&u]>0).mean() if (m&u).sum()>10 else .5; R.append((f1(h),f1(~h),binomtest(int((d[u]>0).sum()),int(max(1,u.sum()))).pvalue,AUC(y[y!=1]==2,Z[y!=1,t]),n))
    R=[r for r in R if (r[0]-.5)*(r[1]-.5)>0]; R.sort(key=lambda r:r[2]); print('em quantos pares o que SEGURA tem mais disso (metade A / metade B) | p | sozinha'); [print(f'  {r[0]*100:3.0f}% {r[1]*100:3.0f}%  p {r[2]:.1e}  {r[3]:.2f}  {r[4]}') for r in R[:26]]
