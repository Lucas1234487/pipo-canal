import warnings; warnings.filterwarnings('ignore')
from base import *
fx,E,b,d=np.load('fx.npy'),np.load('E.npy'),np.load('b20.npy'),np.load('d20.npy'); r=fin/np.maximum(b,1); i=np.arange(N); a20=np.maximum(ini[np.searchsorted(ini,i,'right')-1],i-20)
for dia in(0,1):
    p=ate(P,dia); tem=P[:,dia]>=0; bp=base_ant(np.where(tem,p,np.nan)); rel=p/np.maximum(bp,1); q=E&np.isfinite(rel)&tem
    print(f'dia {dia}: dos {q.sum()} estouros, ja estavam acima de 2x o costume do canal: {100*np.mean(rel[q]>2):.0f}%, acima de 5x: {100*np.mean(rel[q]>5):.0f}%, acima de 10x: {100*np.mean(rel[q]>10):.0f}% | parte das views de 14 dias ja feita: mediana {100*np.nanmedian(p[q]/fin[q]):.0f}%')
    for lo,hi in ((0,1),(1,2),(2,3),(3,5),(5,10),(10,30),(30,1e9)): k=fx&tem&(rel>=lo)&(rel<hi); print(f'   no dia {dia} com {lo}-{hi}x do costume: {k.sum():6d} videos, chance de virar estouro {100*np.mean(E[k]):.2f}%')
# taxas no fim dos 14 dias, contra as do proprio canal
def soma(x): c=np.r_[0,np.cumsum(np.nan_to_num(x))]; return c[i]-c[a20]
F=ate(P,14); den=soma(np.where(obs,F,0)); grupos=(('normal 0,5-2x',fx&(r>=.5)&(r<2)),('3-10x',fx&(r>=3)&(r<10)),('10-30x',E&(r<30)),('30-100x',E&(r>=30)&(r<100)),('100x+',E&(r>=100)))
print('\ntaxa por 100 views (soma do grupo) e, entre parenteses, mediana contra a taxa dos 20 anteriores do canal')
for nm,M in (('curtidas',L),('comentarios',C),('envios',S),('salvos',K)):
    x=ate(M,14); tc=soma(np.where(obs,x,0))/np.maximum(den,1); t=x/np.maximum(F,1); print(f'{nm:12s}',' | '.join(f'{g}: {100*x[k].sum()/F[k].sum():.2f} ({np.nanmedian((t/np.where(tc>0,tc,np.nan))[k]):.2f}x)' for g,k in grupos))
