import pyarrow.parquet as pq,pyarrow as pa,numpy as np,pickle,json
Z=np.load('chave.npz'); o=Z['o']; N=len(o); inv=np.empty(N,np.int64); inv[o]=np.arange(N); f=pq.ParquetFile('videos.parquet'); k=0
D=np.empty(N,object); ST=np.empty(N,object); HT=np.empty(N,object); mus=np.zeros(N,np.int64); dono=np.zeros(N,np.int64); ads=np.zeros(N,bool); ai=np.zeros(N,bool); en=np.zeros(N,bool)
for b in f.iter_batches(100000,columns=['desc','sticker_text','hashtags','music_id','music_owner_id','is_ads','created_by_ai','is_english']):
    n=b.num_rows; r=inv[k:k+n]; k+=n; c=lambda i:b.column(i).to_pylist()
    for j,x in zip(r,c(0)): D[j]=x or ''
    for j,x in zip(r,c(1)): ST[j]=(x if isinstance(x,str) else ' '.join(map(str,x))) if x else ''
    for j,x in zip(r,c(2)): HT[j]=tuple((h.get('hashtag_name') or '').lower() for h in x) if x else ()
    q=lambda i:np.array([int(float(x)) if x not in(None,'') else 0 for x in c(i)],np.int64)
    mus[r]=q(3); dono[r]=q(4); ads[r]=[bool(x) for x in c(5)]; ai[r]=[bool(x) for x in c(6)]; en[r]=[bool(x) for x in c(7)]
pickle.dump((D,ST,HT),open('txt.pkl','wb'),4); np.savez('mus.npz',mus=mus,dono=dono,ads=ads,ai=ai,en=en)
print('com texto',np.mean([bool(x) for x in D]).round(2),'com texto na tela',np.mean([bool(x) for x in ST]).round(3),'hashtags media',np.mean([len(x) for x in HT]).round(1),'som do proprio',np.mean(dono==Z['au']).round(2),'anuncio',ads.mean().round(3),'ia',ai.mean().round(4)); print([D[i][:80] for i in range(5)],[s[:60] for s in ST if s][:4])
