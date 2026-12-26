"""Monta a base do estouro (e do inscrito) a partir da base publica TikTok Creator and Video Engagement 1M (CC BY-NC 4.0, so estudo).
Passos: baixa -> tabelas -> textos -> sentido -> grupos de caracteristicas. Cada passo grava arquivo e e pulado se ja existir.
So entra na conta o que dava para saber ANTES de postar: o resultado dos videos anteriores e lido como estava na vespera."""
import os,sys,re,json,time,pickle,hashlib,zlib,collections,urllib.request
import numpy as np
CASA=os.path.join(os.environ.get('PIPO_ML') or os.path.join(os.path.expanduser('~'),'pipo_ml'),'estouro'); os.makedirs(CASA,exist_ok=True); cam=lambda *p:os.path.join(CASA,*p); HF='https://huggingface.co/'; D0=np.datetime64('2024-06-01')
def sem_pad(t):   # a versao nova do pacote tirou este comando
    try: t.no_padding()
    except AttributeError: pass
uteis=lambda e:[i for i,m in zip(e.ids,e.attention_mask) if m]
tem=lambda *n:all(os.path.exists(cam(x)) for x in n)
def diz(*a): print(time.strftime('%H:%M:%S'),*a,flush=True)
def baixa(u,p):
    if os.path.exists(p) and os.path.getsize(p)>1000: return p
    diz('baixando',os.path.basename(p)); r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'pesquisa/1.0'}),timeout=120)
    with open(p+'.tmp','wb') as f:
        while True:
            b=r.read(1<<20)
            if not b: break
            f.write(b)
    os.replace(p+'.tmp',p); return p
DS=HF+'datasets/lingbow/tiktok-video-engagement-1m/resolve/main/'; MED=('play_count','like_count','comment_count','share_count','collect_count')
def passo_tabelas():
    if tem('chave.npz','seg_dia.npz','obs.npy',*[m+'.npy' for m in MED]): return
    import pyarrow.parquet as pq,pyarrow as pa
    for f in('videos','engagement_daily','creator_daily'): baixa(DS+f+'.parquet',cam(f+'.parquet'))
    num=lambda c:np.array(c.cast(pa.int64()) if not pa.types.is_int64(c.type) else c); f=pq.ParquetFile(cam('videos.parquet')); I=[];A=[];C=[];U=[]
    for b in f.iter_batches(200000,columns=['video_id','author_id','create_time','duration']): I.append(num(b.column(0))); A.append(num(b.column(1))); C.append(np.array(b.column(2).cast(pa.string()).to_pylist(),dtype='datetime64[s]')); U.append(np.array(b.column(3).cast(pa.float32())))
    I,A,C,U=map(np.concatenate,(I,A,C,U)); o=np.lexsort((I,C,A)); ids=I[o]; N=len(o); ss=np.argsort(ids); idS=ids[ss]; M={m:np.full((N,31),-1,np.int32) for m in MED}
    for b in pq.ParquetFile(cam('engagement_daily.parquet')).iter_batches(500000,columns=['video_id','days_since_post',*MED]):
        v=num(b.column(0)); d=np.array(b.column(1).cast(pa.int64())); i=np.minimum(np.searchsorted(idS,v),N-1); ok=(idS[i]==v)&(d>=0)&(d<=30); r=ss[i[ok]]
        for k,m in enumerate(MED): x=np.nan_to_num(np.array(b.column(2+k).cast(pa.float64())),nan=-1); M[m][r,d[ok]]=np.minimum(x[ok],2**31-2).astype(np.int32)
    np.save(cam('obs.npy'),(M['play_count'][:,10:15]>=0).any(1))      # tem leitura entre o dia 10 e o 14
    for m in MED: np.save(cam(m+'.npy'),np.maximum.accumulate(M[m],1)); M[m]=None      # contador acumulado, sem buraco
    np.savez(cam('chave.npz'),ids=ids,au=A[o],ct=C[o],du=U[o],o=o); q=pq.read_table(cam('creator_daily.parquet'),columns=['author_id','date','follower_count']); a=num(q.column(0).combine_chunks()); dt=((np.array(q.column(1).cast(pa.string()).to_pylist(),dtype='datetime64[D]')-D0)/np.timedelta64(1,'D')).astype(int); fo=np.array(q.column(2).cast(pa.float64()))
    ua=np.unique(A); G=np.full((len(ua),306),np.nan,np.float32); k=(dt>=0)&(dt<306)&np.isfinite(fo); G[np.searchsorted(ua,a[k]),dt[k]]=fo[k]; t=np.arange(306)
    for g in G:
        z=np.where(~np.isnan(g))[0]
        if len(z)>=5: g[z[0]:z[-1]+1]=np.interp(t[z[0]:z[-1]+1],z,g[z])
    np.savez(cam('seg_dia.npz'),ua=ua,G=G); diz('tabelas prontas',N,'videos')
class Base:
    """leitura preguicosa das tabelas"""
    def __init__(s):
        Z=np.load(cam('chave.npz')); s.ids,s.au,s.ct,s.du=Z['ids'],Z['au'],Z['ct'],Z['du'].astype(np.float32); s.N=len(s.au); s.ini=np.r_[0,np.where(np.diff(s.au))[0]+1,s.N]; s.can=np.searchsorted(s.ini,np.arange(s.N),'right')-1; s.dia=((s.ct-D0)/np.timedelta64(1,'D')).astype(np.int32); q=np.load(cam('seg_dia.npz')); s.G=q['G'][np.searchsorted(q['ua'],s.au[s.ini[:-1]])]
    def __getattr__(s,n):
        m=dict(P='play_count',L='like_count',C='comment_count',S='share_count',K='collect_count')
        if n in m: x=np.load(cam(m[n]+'.npy'),mmap_mode='r'); setattr(s,n,x); return x
        raise AttributeError(n)
def passo_alvo():
    """fin = views em 14 dias; b20 = mediana dos 20 anteriores; razao; estouro = 10x e 10 mil ou mais; partes 0-3 desenvolvimento, 4 trancada"""
    if tem('alvo.npz'): return
    B=Base(); P=np.asarray(B.P); fin=P[:,14].astype(np.float64); fin[~np.load(cam('obs.npy'))]=np.nan; b=np.full(B.N,np.nan)
    for a,z in zip(B.ini[:-1],B.ini[1:]):
        y=fin[a:z]
        for i in range(10,z-a):
            q=y[max(0,i-20):i]; q=q[~np.isnan(q)]
            if len(q)>=10: b[a+i]=np.median(q)
    f0=B.G[B.can,np.clip(B.dia,0,305)]; r=fin/np.maximum(b,1); y=(r>=10)&(fin>=1e4); sel=np.isfinite(b)&np.isfinite(fin)&(b>=100)&(b<=10000)&(np.nan_to_num(f0,nan=1e9)<=200000); fold=np.array([int(hashlib.md5(str(int(a)).encode()).hexdigest(),16)%5 for a in B.au[B.ini[:-1]]],np.int8)[B.can]
    nossa=sel&(b>=200)&(b<=2500)&(f0<=20000); np.savez(cam('alvo.npz'),fin=fin.astype(np.float32),b=b.astype(np.float32),f0=f0,y=y,sel=sel,nossa=nossa,fold=fold); diz('linhas',sel.sum(),'estouros',(y&sel).sum(),'| faixa nossa',nossa.sum(),(y&nossa).sum())
def passo_textos():
    if tem('txt.pkl','mus.npz'): return
    import pyarrow.parquet as pq; o=np.load(cam('chave.npz'))['o']; N=len(o); inv=np.empty(N,np.int64); inv[o]=np.arange(N); D,ST,HT=(np.empty(N,object) for _ in range(3)); mus,dono=(np.zeros(N,np.int64) for _ in range(2)); ai=np.zeros(N,bool); en=np.zeros(N,bool); k=0
    for b in pq.ParquetFile(baixa(DS+'videos.parquet',cam('videos.parquet'))).iter_batches(100000,columns=['desc','sticker_text','hashtags','music_id','music_owner_id','created_by_ai','is_english']):
        r=inv[k:k+b.num_rows]; k+=b.num_rows; c=lambda i:b.column(i).to_pylist()
        for j,x in zip(r,c(0)): D[j]=x or ''
        for j,x in zip(r,c(1)): ST[j]=(x if isinstance(x,str) else ' '.join(map(str,x))) if x else ''
        for j,x in zip(r,c(2)): HT[j]=tuple((h.get('hashtag_name') or '').lower() for h in x) if x else ()
        q=lambda i:np.array([int(float(x)) if x not in(None,'') else 0 for x in c(i)],np.int64); mus[r]=q(3); dono[r]=q(4); ai[r]=[bool(x) for x in c(5)]; en[r]=[bool(x) for x in c(6)]
    pickle.dump((D,ST,HT),open(cam('txt.pkl'),'wb'),4); np.savez(cam('mus.npz'),mus=mus,dono=dono,ai=ai,en=en); diz('textos prontos')
GEN=re.compile(r'^(fyp|foryou|foryoupage|viral|parati|trending|xyzbca|tiktok|fy|pourtoi|fypシ|capcut|blowthisup|fypage|explore)',re.I); LK=re.compile(r'https?://\S+|@\S+')
def passo_sentido():
    """cada texto (tela + legenda + hashtags uteis) vira 256 numeros por um dicionario de sentido pronto (potion, 101 linguas) e depois 96"""
    if tem('W.npy','inv.npy','E96.npy'): return
    A=np.load(cam('alvo.npz')); B=Base()
    if not tem('W.npy','inv.npy','u.pkl'):
        D,ST,_=pickle.load(open(cam('txt.pkl'),'rb')); cs=np.unique(B.can[A['sel']]); W=np.concatenate([np.arange(B.ini[c],B.ini[c+1]) for c in cs]); T=[]
        for i in W: t=(ST[i]+' . ' if ST[i] else '')+re.sub(r'#(\w+)',lambda m:'' if GEN.match(m[1]) else m[1],LK.sub(' ',D[i])); T.append(re.sub(r'\s+',' ',t.replace('\xa0',' ')).strip()[:300])
        u,inv=np.unique(np.array(T,dtype=object).astype(str),return_inverse=True); np.save(cam('W.npy'),W); np.save(cam('inv.npy'),inv.astype(np.int32)); pickle.dump(list(u),open(cam('u.pkl'),'wb'),4); diz(len(W),'videos,',len(u),'textos diferentes')
    import struct; from tokenizers import Tokenizer
    R=HF+'minishlab/potion-multilingual-128M/resolve/main/'; baixa(R+'model.safetensors',cam('m2v.safetensors')); baixa(R+'tokenizer.json',cam('m2v_tok.json')); f=open(cam('m2v.safetensors'),'rb'); h=struct.unpack('<Q',f.read(8))[0]; j=json.loads(f.read(h))['embeddings']; f.close(); V=np.memmap(cam('m2v.safetensors'),np.float32,'r',8+h+j['data_offsets'][0],tuple(j['shape'])); t=Tokenizer.from_file(cam('m2v_tok.json')); sem_pad(t); t.enable_truncation(64); u=pickle.load(open(cam('u.pkl'),'rb')); n=len(u); X=np.zeros((n,256),np.float32)
    for k in range(0,n,20000):
        q=t.encode_batch_fast(u[k:k+20000],add_special_tokens=False) if hasattr(t,'encode_batch_fast') else t.encode_batch(u[k:k+20000],add_special_tokens=False); I=[uteis(e) for e in q]; c=np.array([len(i) for i in I]); z=np.concatenate([np.array(i,np.int64) for i in I]) if c.sum() else np.zeros(0,np.int64); uu,iv=np.unique(z,return_inverse=True); M=np.asarray(V[uu]); s=np.zeros((len(I),256),np.float32); np.add.at(s,np.repeat(np.arange(len(I)),c),M[iv]); X[k:k+20000]=s/np.maximum(np.linalg.norm(s,axis=1,keepdims=True),1e-6)
    r=np.random.default_rng(0); q=X[r.choice(n,min(n,80000),replace=False)]; m=q.mean(0); w,v=np.linalg.eigh(np.cov((q-m).T)); v=v[:,::-1][:,:96].astype(np.float32); E=np.zeros((n,96),np.float16)
    for k in range(0,n,50000): z=(X[k:k+50000]-m)@v; E[k:k+50000]=z/np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1e-6)
    np.save(cam('E96.npy'),E); diz('sentido pronto',E.shape,'explica',round(float(w[::-1][:96].sum()/w.sum()),2))
def tom(T,nproc=1,ntok=32):
    """MiniLM multilingue (384 numeros): pega o tom da frase. Mais lento, so para os videos da amostra"""
    R='Xenova/paraphrase-multilingual-MiniLM-L12-v2/resolve/main/'; baixa(HF+R+'onnx/model_quantized.onnx',cam('texto.onnx')); baixa(HF+R+'tokenizer.json',cam('texto_tok.json')); os.makedirs(cam('e'),exist_ok=True); o=np.argsort([len(t) for t in T],kind='stable'); chave=hashlib.md5(('|'.join(T[:50])+str(len(T))).encode()).hexdigest()[:8]; J=[(f'{chave}_{k:07d}',[T[i][:160] for i in o[k:k+8000]],ntok,1 if nproc>1 else 0) for k in range(0,len(T),8000)]; F=[q for q in J if not os.path.exists(cam('e',q[0]+'.npy'))]
    if nproc>1 and F:
        import multiprocessing as mp
        with mp.Pool(nproc) as p:
            for i,_ in enumerate(p.imap_unordered(_embute,F)): diz('tom',i+1,'de',len(F))
    else:
        for i,q in enumerate(F): _embute(q); diz('tom',i+1,'de',len(F))
    X=np.zeros((len(T),384),np.float32); [X.__setitem__(o[k:k+8000],np.load(cam('e',f'{chave}_{k:07d}.npy'))) for k in range(0,len(T),8000)]; return X
_m=None
def _embute(q):
    global _m
    import onnxruntime as ort; from tokenizers import Tokenizer
    if _m is None: s=ort.SessionOptions(); s.intra_op_num_threads=q[3]; _m=ort.InferenceSession(cam('texto.onnx'),s),Tokenizer.from_file(cam('texto_tok.json'))
    k,T,n,_=q; s,t=_m; t.enable_truncation(n); T=[x if x.strip() else '-' for x in T]; nomes={i.name for i in s.get_inputs()}; o=[]
    for a in range(0,len(T),128):
        e=t.encode_batch(T[a:a+128]); L=max(sum(x.attention_mask) for x in e); I=np.ones((len(e),L),np.int64); A=np.zeros((len(e),L),np.int64)
        for j,x in enumerate(e): z=sum(x.attention_mask); I[j,:z]=x.ids[:z]; A[j,:z]=1
        d={'input_ids':I,'attention_mask':A}
        if 'token_type_ids' in nomes: d['token_type_ids']=np.zeros_like(I)
        h=s.run(None,d)[0]; v=(h*A[...,None]).sum(1)/A.sum(1)[:,None]; o.append(v/np.linalg.norm(v,axis=1,keepdims=True))
    p=cam('e',f'{k}.npy'); np.save(p+'.t.npy',np.concatenate(o).astype(np.float16)); os.replace(p+'.t.npy',p); return k
