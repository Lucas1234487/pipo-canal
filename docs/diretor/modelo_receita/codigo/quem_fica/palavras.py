# que PALAVRAS e comecos de frase seguram, com o mesmo visual e som: descobre em 2/3, confirma em 1/3 (11.230 videos)
import io,contextlib,re,pickle
with contextlib.redirect_stdout(io.StringIO()):
    s=open('/tmp/ml/run5/conta2.py').read().split('nm=list(IT); A=')[0]; exec(s)
from collections import Counter,defaultdict
novo=~np.isin(vb,np.load('/tmp/ml/snap/pc1.npz')['v']); r=np.random.default_rng(5); conf=np.r_[np.zeros(len(y),bool),novo&(r.random(len(yb))<.55)]; tt=np.r_[t0,tb]; Y=np.r_[y,yb]-1.; Xa=np.vstack([X0,XP]); fr=np.r_[F0&(n0>=2),Fb&(nb>=2)]; f=r.permutation(len(Y))%5; h=np.zeros(len(Y))
for k in range(5): a=(f!=k)&fr; h[(f==k)]=Ridge(80).fit(Xa[a],Y[a]).predict(Xa[f==k])
R_=(Y-h)*100; ix=np.where(fr)[0]; tok=[re.findall(r"[a-z']+|\d+|[?!:\"“”$]",str(tt[i])) for i in ix]; G=defaultdict(set)
for j,q in enumerate(tok):
    q=q[:40]
    for n in(1,2,3):
        for a in range(len(q)-n+1): G[' '.join(q[a:a+n])].add(j)
    for n in(1,2): G['^'+' '.join(q[:n])].add(j)
c_=conf[ix]; res=R_[ix]; out=[]
for g,J_ in G.items():
    if len(J_)<34: continue
    J_=np.array(sorted(J_)); a,b=J_[~c_[J_]],J_[c_[J_]]
    if len(a)<18 or len(b)<9: continue
    za,zb=res[a].mean()/(res[a].std()/len(a)**.5),res[b].mean()/(res[b].std()/len(b)**.5); out.append((za,zb,g,len(a),len(b),res[a].mean(),res[b].mean(),res[J_].mean(),res[J_].std()/len(J_)**.5))
print(len(ix),'frases;',len(out),'pedacos testados; correlacao entre as duas partes %.2f'%np.corrcoef([o[0] for o in out],[o[1] for o in out])[0,1]); P=[o for o in out if o[0]>1.8 and o[1]>1.2]; Ng=[o for o in out if o[0]<-1.8 and o[1]<-1.2]; esperado=len(out)*.036*.115; print('passaram nas duas:',len(P),'a favor e',len(Ng),'contra; por acaso seriam',round(esperado,1),'de cada')
P.sort(key=lambda o:-(o[0]+o[1])); Ng.sort(key=lambda o:o[0]+o[1]); [print(f'  + {g:24s} {m:+.0f} (erro {e_:.0f}) partes {a:+.0f} {b:+.0f} n {na}/{nb_}') for za,zb,g,na,nb_,a,b,m,e_ in P[:46]]; [print(f'  - {g:24s} {m:+.0f} (erro {e_:.0f}) partes {a:+.0f} {b:+.0f} n {na}/{nb_}') for za,zb,g,na,nb_,a,b,m,e_ in Ng[:26]]
