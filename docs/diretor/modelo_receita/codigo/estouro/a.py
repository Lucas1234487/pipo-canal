from base import *
import os,pickle
b=base_ant(fin); d=base_dep(fin); np.save('b20.npy',b); np.save('d20.npy',d)
# seguidores no dia
import duckdb
f=duckdb.sql("select cast(author_id as bigint) a,date_diff('day',date '2024-06-01',cast(date as date)) t,follower_count fo from '/tmp/estouro/creator_daily.parquet' where follower_count is not null").fetchnumpy()
A,T,F=np.asarray(f['a']),np.asarray(f['t']).astype(int),np.asarray(f['fo']).astype(float); D={}
for x in np.unique(A): k=A==x; q=np.full(305,np.nan); tt=np.clip(T[k],0,304); q[tt]=F[k]; D[int(x)]=q
def segue(delta):
    r=np.full(N,np.nan); t=((ct-np.datetime64('2024-06-01'))/np.timedelta64(1,'D')).astype(int)+delta
    for a,bb in zip(ini[:-1],ini[1:]):
        q=D.get(int(au[a])); 
        if q is None: continue
        q=q.copy(); m=np.isnan(q); idx=np.where(~m)[0]
        if len(idx)<5: continue
        z=np.interp(np.arange(305),idx,q[idx],left=np.nan,right=np.nan); tt=t[a:bb]; ok=(tt>=0)&(tt<305); r[a:bb][ok]=z[tt[ok]]
    return r
f0,f30,fm30=segue(0),segue(30),segue(-30); np.savez('seg.npz',f0=f0,f30=f30,fm30=fm30)
print('videos',N,'com final',np.isfinite(fin).sum(),'mediana final',np.nanmedian(fin)); print('seguidores no dia: pct 5,25,50,75,95',np.nanpercentile(f0,[5,25,50,75,95]).round())
print('mediana do canal (20 ant.): pct',np.nanpercentile(b,[5,25,50,75,95]).round())
r=fin/b
for nm,k in (('todos',np.isfinite(r)),('faixa views 200-2500',(b>=200)&(b<=2500)&np.isfinite(r)),('faixa + ate 5 mil seg',(b>=200)&(b<=2500)&np.isfinite(r)&(f0<=5000)),('faixa + ate 1 mil seg',(b>=200)&(b<=2500)&np.isfinite(r)&(f0<=1000))):
    print(f'{nm:24s} videos {k.sum():7d} canais {len(np.unique(au[k])):5d} |',' '.join(f'>={x}x {np.mean(r[k]>=x)*100:.2f}%' for x in(3,5,10,30,100)),'| >=10x e 10 mil:',f'{np.mean((r[k]>=10)&(fin[k]>=1e4))*100:.2f}%', '1 a cada',round(1/max(1e-9,np.mean((r[k]>=10)&(fin[k]>=1e4)))))
