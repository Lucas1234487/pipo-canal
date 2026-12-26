import warnings; warnings.filterwarnings('ignore')
from base import *
import collections,pickle
fx,b=np.load('fx.npy'),np.load('b20.npy'); r=fin/np.maximum(b,1); can=np.searchsorted(ini,np.arange(N),'right')-1
exec(open('a.py').read().split('def segue')[0].split("# seguidores no dia")[1])
td=((ct-np.datetime64('2024-06-01'))/np.timedelta64(1,'D')).astype(int); R=[]
for c,(a,z) in enumerate(zip(ini[:-1],ini[1:])):
    q=D.get(int(au[a])); 
    if q is None: continue
    ok=np.where(~np.isnan(q))[0]
    if len(ok)<120: continue
    s=np.interp(np.arange(ok[0],ok[-1]+1),ok,q[ok]); f0,f1=np.median(s[:5]),np.median(s[-5:]); dd=np.diff(s); fi=fin[a:z]; med0=np.nanmedian(fi[:20]) if np.isfinite(fi[:20]).sum()>=8 else np.nan
    top=np.sort(dd)[::-1]; tot=f1-f0; j=np.convolve(dd,np.ones(14),'valid'); melhor=int(np.argmax(j)); t0=ok[0]+melhor     # as 2 semanas que mais deram seguidor
    k=np.where((td[a:z]>=t0-5)&(td[a:z]<=t0+13)&np.isfinite(fi))[0]; vv=np.sort(fi[k])[::-1] if len(k) else np.array([np.nan])
    R.append((c,f0,f1,len(s),z-a,med0,j[melhor]/max(tot,1),vv[0],vv[0]/max(np.nansum(vv),1),len(k),np.nansum((r[a:z]>=10)&(fi>=1e4)),a+k[np.argmax(fi[k])] if len(k) else -1,np.nansum(fi)))
R=np.array(R,float); np.save('canais.npy',R); c,f0,f1,nd,nv,med0,frac,vmax,conc,nk,ne,iv,vt=R.T
P_=(f0<=20000)&(med0>=100)&(med0<=2500); print('canais pequenos no comeco (ate 20 mil seg, mediana 100 a 2500 views):',P_.sum()); g=f1/f0
for nm,k in (('encolheu ou parado (<1,1x)',g<1.1),('1,1 a 1,5x',(g>=1.1)&(g<1.5)),('1,5 a 3x',(g>=1.5)&(g<3)),('3x ou mais (explodiu)',g>=3)):
    k=k&P_; print(f'{nm:28s} {k.sum():5d} canais ({100*k.sum()/P_.sum():.1f}%) | seg. {np.median(f0[k]):.0f} -> {np.median(f1[k]):.0f} | videos em 9 meses {np.median(nv[k]):.0f} | estouros por canal: mediana {np.median(ne[k]):.0f}, nenhum {100*np.mean(ne[k]==0):.0f}% | as 2 melhores semanas deram {100*np.median(np.clip(frac[k],0,2)):.0f}% do crescimento | maior video dessas semanas: {np.median(vmax[k]):.0f} views, {100*np.median(conc[k]):.0f}% das views | seg por mil views no total {np.median(1000*(f1[k]-f0[k])/np.maximum(vt[k],1)):.1f}')
k=(g>=3)&P_; o=np.argsort(-g*k)[:12]; Dt,ST,HT=pickle.load(open('txt.pkl','rb')); print()
for x in o: i=int(iv[x]); print(f'{f0[x]:.0f}->{f1[x]:.0f} | {vmax[x]:.0f} views ({r[i]:.0f}x) {du[i]:.0f}s | TELA: {ST[i][:90]!r} | {Dt[i][:90]!r} {ids[i]}')
