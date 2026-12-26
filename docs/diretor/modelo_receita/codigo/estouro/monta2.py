import pyarrow.parquet as pq,pyarrow as pa,numpy as np,time,gc
t0=time.time(); f=pq.ParquetFile('videos.parquet'); print(f.metadata.num_rows,f.metadata.num_row_groups,f.schema_arrow.field('video_id'))
num=lambda col: np.array(col.cast(pa.int64()) if not pa.types.is_int64(col.type) else col)
ids=[];au=[];ct=[];du=[]
for b in f.iter_batches(200000,columns=['video_id','author_id','create_time','duration']):
    ids.append(num(b.column(0))); au.append(num(b.column(1))); ct.append(np.array(b.column(2).cast(pa.string()).to_pylist(),dtype='datetime64[s]')); du.append(np.array(b.column(3).cast(pa.float32())))
ids,au,ct,du=map(np.concatenate,(ids,au,ct,du)); o=np.lexsort((ids,ct,au)); np.savez('chave.npz',ids=ids[o],au=au[o],ct=ct[o],du=du[o],o=o); ids_s=np.sort(ids); pos=np.empty(len(ids),np.int32); rk=np.argsort(ids[o]); print(len(ids),len(np.unique(au)),round(time.time()-t0),'s'); idso=ids[o]; ordn=np.argsort(idso); idsS=idso[ordn]
N=len(ids); M={m:np.full((N,31),-1,np.int32) for m in('play_count','like_count','comment_count','share_count','collect_count')}
g=pq.ParquetFile('engagement_daily.parquet'); print(g.metadata.num_rows,g.metadata.num_row_groups)
for b in g.iter_batches(500000,columns=['video_id','days_since_post']+list(M)):
    v=num(b.column(0)); d=np.array(b.column(1).cast(pa.int64())); i=np.searchsorted(idsS,v); i=np.minimum(i,N-1); ok=(idsS[i]==v)&(d>=0)&(d<=30); r=ordn[i[ok]]
    for k,m in enumerate(M): x=b.column(2+k); x=np.nan_to_num(np.array(x.cast(pa.float64())),nan=-1); M[m][r,d[ok]]=np.minimum(x[ok],2**31-2).astype(np.int32)
for m in M: np.save(m+'.npy',M[m])
print('ok',round(time.time()-t0),'s'); P=M['play_count']; print('dias com dado',(P>=0).mean(0).round(2)[:31])
