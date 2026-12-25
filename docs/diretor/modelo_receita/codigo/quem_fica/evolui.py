from formula import *; from concurrent.futures import ThreadPoolExecutor; import pickle
seg=float(sys.argv[1]); sem=int(sys.argv[2]); v,y,s,c,f,w,Z,nm,E1,V1,T1=dados(); print('evolui em',len(E1),'escolhe em',len(V1),'prova final em',len(T1),'| entradas',len(nm),flush=True); D='/tmp/ml/gp/'; grava(Z,y,E1,D+'d.bin'); grava(Z,y,E1,D+'e.bin',emb=5); sp=lambda p,i:spearmanr(p[i],y[i])[0]
def roda(a):
    fam,q,sh=a; o=f'{D}s_{fam}_{q}_{int(sh)}.txt'; r=subprocess.run([D+'gp',D+('e.bin' if sh else 'd.bin'),o,str(seg),str(q+11),str(fam)],capture_output=True,text=True); return a,r.stdout.strip(),le(o)
J=[(fam,q,False) for fam in range(6) for q in range(sem)]+[(5,90+q,True) for q in range(max(1,sem//2))]
with ThreadPoolExecutor(2) as e: R=list(e.map(roda,J))
pickle.dump(R,open(D+'evolui.pkl','wb')); out={}
for a,ms,L in R:
    for n,ft,m,tok in L: p=ex(tok,Z); sg=np.sign(m) or 1; out.setdefault((a[0],a[2]),[]).append((sg*sp(p,V1),sg*sp(p,T1),abs(m),n,tok,sg))
print('\nfamilia | treino | escolha | PROVA | tamanho'); 
for (fam,sh),L in out.items(): b=max(L,key=lambda r:r[0]); print(f"{'SORTEIO (respostas embaralhadas)' if sh else FAM[fam]:34s} {b[2]:.3f} {b[0]:.3f} {b[1]:.3f} {b[3]}")
print('\nas melhores por tamanho (todas as familias), escolhidas sem olhar a prova'); A=[(r,k[0]) for k,L in out.items() if not k[1] for r in L]
for n in(1,3,4,5,6,7,8,9,11,13,15,17):
    L=[r for r in A if r[0][3]==n]
    if L: (a,b,m,_,tok,sg),fam=max(L,key=lambda r:r[0][0]); print(f'{n:2d} pecas | escolha {a:.3f} PROVA {b:.3f} | {FAM[fam][:12]:12s} | {"-" if sg<0 else "+"} {txt(tok,nm)}')
# quais entradas a evolucao mais usa; e a media das 12 melhores
from collections import Counter; C=Counter(nm[f] for (r,k) in A if r[0]>.25 for f in {f for o,f,_ in r[4] if o==0}); print('\nmais usadas:',', '.join(f'{a} ({b})' for a,b in C.most_common(22)))
O=Counter(OPS[o] for (r,k) in A if k==5 and r[0]>.25 for o,_,_ in r[4] if o>1); print('operacoes preferidas em "tudo junto":',dict(O.most_common(14)))
B=sorted(A,key=lambda r:-r[0][0])[:14]; from scipy.stats import rankdata; M=np.mean([rankdata(r[5]*ex(r[4],Z))/len(Z) for r,_ in B],0); e=y[T1]!=1; print(f'media das 14 melhores formulas: escolha {sp(M,V1):.3f} PROVA {sp(M,T1):.3f} acerta {AUC(y[T1][e]==2,M[T1][e]):.3f}'); np.save(D+'media14.npy',M)
