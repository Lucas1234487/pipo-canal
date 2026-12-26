from base import *
b,d=np.load('b20.npy'),np.load('d20.npy'); s=np.load('seg.npz'); f0,f30,fm30=s['f0'],s['f30'],s['fm30']; r=fin/np.maximum(b,1)
fx=(b>=200)&(b<=2500)&np.isfinite(r)&(f0<=20000); E=fx&(r>=10)&(fin>=1e4); np.save('fx.npy',fx); np.save('E.npy',E)
def med(x): return np.nanmedian(x)
print('faixa: videos',fx.sum(),'canais',len(np.unique(au[fx])),'estouros',E.sum(),'canais com estouro',len(np.unique(au[E])))
# 1o estouro de cada canal
pr=[]; 
for a,bb in zip(ini[:-1],ini[1:]):
    i=np.where(E[a:bb])[0]
    if len(i): pr.append(a+i[0])
pr=np.array(pr); print('1os estouros',len(pr),'| video numero (desde o inicio da base), pct 10,25,50,75,90:',np.percentile([p-ini[np.searchsorted(ini,p,'right')-1]+1 for p in pr],[10,25,50,75,90]))
dep=d/np.maximum(b,1)
for nm,k in (('videos normais (0,5 a 2x)',fx&(r>=.5)&(r<2)),('3 a 10x',fx&(r>=3)&(r<10)),('10 a 30x',E&(r<30)),('30 a 100x',E&(r>=30)&(r<100)),('100x ou mais',E&(r>=100)),('1o estouro do canal',np.isin(np.arange(N),pr))):
    q=k&np.isfinite(dep); g=(f30/f0)[k]; print(f'{nm:27s} n {k.sum():6d} | 20 seguintes / 20 anteriores: mediana {med(dep[q]):.2f}, subiu 2x+ {np.mean(dep[q]>=2)*100:4.1f}%, subiu 5x+ {np.mean(dep[q]>=5)*100:4.1f}%, caiu p/ <0,8 {np.mean(dep[q]<.8)*100:4.1f}% | seguidores em 30 dias: mediana {100*(med(g)-1):+.1f}%, ganhou 20%+ {100*np.nanmean(g[np.isfinite(g)]>=1.2):.1f}%, dobrou {100*np.nanmean(g[np.isfinite(g)]>=2):.1f}%')
# estouro chama estouro? chance no proximo 10 videos
idx=np.arange(N); can=np.searchsorted(ini,idx,'right')-1
def passado(cond,n=10):
    cs=np.r_[0,np.cumsum(cond)]; a=np.maximum(ini[can],idx-n); return (cs[idx]-cs[a])>0
E1=(r>=10)&(fin>=1e4); M=(r>=3)&(r<10)
pe,pm=passado(E1),passado(M)
for nm,k in (('nada nos 10 anteriores',~pe&~pm),('um medio (3-10x) nos 10 anteriores',~pe&pm),('um estouro nos 10 anteriores',pe)): q=fx&k; print(f'{nm:38s} videos {q.sum():7d} chance de estourar {100*np.mean(E[q]):.2f}%')
# ritmo de quem estoura: dentro do canal
gap=np.full(N,np.nan); gap[1:]=(ct[1:]-ct[:-1])/np.timedelta64(1,'h'); gap[ini[:-1]]=np.nan
for a_,b_ in ((0,1),(1,3),(3,8),(8,16),(16,30),(30,60),(60,120),(120,400)): q=fx&(gap>=a_)&(gap<b_); print(f'intervalo desde o anterior {a_:3d}-{b_:3d} h: n {q.sum():6d} estoura {100*np.mean(E[q]):.2f}%')
