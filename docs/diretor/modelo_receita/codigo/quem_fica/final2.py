# cardapio de frases e efeito de cada acao, so nos 6.320 novos (mesmo visual, som e, nas frases, contra as outras frases)
import io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):
    s=open('/tmp/ml/run5/conta2.py').read().split('nm=list(IT); A=')[0]; exec(s)
N=~np.isin(vb,np.load('/tmp/ml/snap/pc1.npz')['v']); s_=lambda z:(z.mean()*100,z.std()/len(z)**.5*100); ibn=np.where(Fb&(nb>=3)&N)[0]; ant=pickle.load(open('/tmp/ml/frases.pkl','rb')); w5=wt[len(y):]; out=[]
for n_ in MP:
    b=MP[n_][ibn].astype(float)
    if min(b.sum(),(1-b).sum())<20: continue
    p=aipw(XP[ibn],b,yb[ibn]-1.); u,su=s_(p); w2=w5[ibn]; lw=(w2*p).sum()/w2.sum()*100; sw=np.sqrt((w2**2*(p-lw/100)**2).sum())/w2.sum()*100; out.append((u,su,n_,b.sum(),sal(yb[ibn],b>0),lw,sw))
out.sort(key=lambda t:-t[0]); print(f'FRASES nos novos (n {len(ibn)}, saldo medio {sal(yb[ibn],np.ones(len(ibn),bool)):+.0f})'); [print(f'  {n_:46s} {u:+5.1f} +-{su:.1f} {"***" if abs(u)>4*su else "**" if abs(u)>3*su else "*" if abs(u)>2*su else "   "} parecidos com os nossos {lw:+4.0f}+-{sw:.0f} | saldo {sd:+.0f} n {n:.0f}') for u,su,n_,n,sd,lw,sw in out]
nm=[k for k in IT if k not in('F 5+ palavras',) and not k.startswith('F ')]; IT['MAOS (forte)']=(gs[:,5]>np.percentile(gs[:,5],80),gb[:,5]>np.percentile(gs[:,5],80),None); nm=[k if k!='cenario vazio forte' else 'MAOS (forte)' for k in nm]; i_=np.where(N)[0]; sF=np.column_stack([VP,Fb,sit(MP),MP['fala (aspas ou nome:)']]).astype(float); R=[]
for k in nm:
    t=np.asarray(IT[k][1])[i_].astype(float)
    if min(t.sum(),(1-t).sum())<40: continue
    X_=sF[i_] if 'frase' not in k else VP[i_]; p=aipw(X_,t,yb[i_]-1.); u,su=s_(p); w2=w5[i_]; lw=(w2*p).sum()/w2.sum()*100; sw=np.sqrt((w2**2*(p-lw/100)**2).sum())/w2.sum()*100; R.append((u,su,k,t.sum(),sal(yb[i_],t>0),lw,sw))
R.sort(key=lambda t:-t[0]); print(f'ACOES nos novos (n {len(i_)}), mesmo visual e mesma frase'); [print(f'  {n_:46s} {u:+5.1f} +-{su:.1f} {"***" if abs(u)>4*su else "**" if abs(u)>3*su else "*" if abs(u)>2*su else "   "} parecidos {lw:+4.0f}+-{sw:.0f} | saldo {sd:+.0f} n {n:.0f}') for u,su,n_,n,sd,lw,sw in R]
