"""Base dos videos LONGOS do YouTube: YouNiverse (Zenodo 4650046, CC BY 4.0): 136 mil canais em ingles, 73 milhoes de videos ate 2019, mais inscritos por semana de cada canal.
Le direto da internet em pedacos paralelos e guarda so os canais pequenos e medios escolhidos. Uso: python longo_base.py --gb 4"""
import os,sys,re,json,time,zlib,gzip,io,argparse,urllib.request,pickle,hashlib,concurrent.futures as cf
import numpy as np
CASA=os.path.join(os.environ.get('PIPO_ML') or os.path.join(os.path.expanduser('~'),'pipo_ml'),'longo'); os.makedirs(CASA,exist_ok=True); cam=lambda *p:os.path.join(CASA,*p); U='https://zenodo.org/api/records/4650046/files/%s/content'; diz=lambda *a:print(time.strftime('%H:%M:%S'),*a,flush=True)
def pedaco(f,a,b):
    for k in range(8):
        try:
            r=urllib.request.urlopen(urllib.request.Request(U%f,headers={'User-Agent':'pesquisa/1.0','Range':f'bytes={a}-{b-1}'}),timeout=90); x=r.read()
            if len(x)==b-a: return x
        except Exception as e: err=e
        time.sleep(3*(k+1))
    raise RuntimeError(f'sem rede {f} {a} {err!r}')
def fluxo(f,tam,ate,n=8,pc=8<<20):
    """bytes descomprimidos, em ordem"""
    ate=min(ate,tam); d=zlib.decompressobj(31); t=time.time(); ult=t
    with cf.ThreadPoolExecutor(n) as p:
        fila=[]; pos=0
        while pos<ate or fila:
            while pos<ate and len(fila)<n+2: fim=min(pos+pc,ate); fila.append(p.submit(pedaco,f,pos,fim)); pos=fim
            x=fila.pop(0).result(); y=d.decompress(x)
            while d.eof and d.unused_data: u=d.unused_data; d=zlib.decompressobj(31); y+=d.decompress(u)
            yield y
            if time.time()-ult>60: ult=time.time(); diz(f,round((pos-len(fila)*pc)/1e9,2),'GB',round((pos-len(fila)*pc)/1e6/(ult-t),1),'MB/s')
def linhas(g):
    r=b''
    for y in g:
        L=(r+y).split(b'\n'); r=L.pop(); yield L
    if r: yield [r]
def tamanhos(): return {f['key']:f['size'] for f in json.load(urllib.request.urlopen(urllib.request.Request('https://zenodo.org/api/records/4650046',headers={'User-Agent':'pesquisa/1.0'}),timeout=60))['files']}
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--gb',type=float,default=4); a.add_argument('--maxsub',type=int,default=300000); a.add_argument('--um_em',type=int,default=4); g=a.parse_args(); T=tamanhos(); f='df_channels_en.tsv.gz'; Z=[l.decode('utf-8','replace').split('\t') for L in linhas(fluxo(f,T[f],T[f])) for l in L if l]; C={z[2]:(int(float(z[4] or 0)),int(float(z[5] or 0)),z[0]) for z in Z[1:] if len(z)>=6}; bons={c.encode():v for c,v in C.items() if v[0]<=g.maxsub and 40<=v[1]<=1500 and int(hashlib.md5(c.encode()).hexdigest()[:8],16)%g.um_em==0}; diz('canais',len(C),'servem',len(bons)); pat=re.compile(rb'"channel_id": "([^"]{20,28})"'); n=0; ng=0; f='yt_metadata_en.jsonl.gz'; vistos=set(); W=gzip.open(cam('videos.tsv.gz.parte'),'wt',compresslevel=3,encoding='utf-8'); lim=lambda x:re.sub(r'\s+',' ',x or '').strip()
    try:
        for L in linhas(fluxo(f,T[f],int(g.gb*1e9))):
            n+=len(L)
            for l in L:
                m=pat.search(l,0,200)
                if m and m[1] in bons:
                    try: j=json.loads(l)
                    except Exception: continue
                    if j.get('view_count') is None or not j.get('upload_date'): continue
                    vistos.add(m[1]); t=j.get('tags') or ''; ng+=1; W.write('\t'.join(map(str,(j['channel_id'],j['upload_date'][:10],lim(j.get('title')),int(j.get('duration') or 0),int(j['view_count']),j.get('like_count'),j.get('dislike_count'),j.get('categories') or '',lim(t)[:200],len(j.get('description') or ''),j['crawl_date'][:10])))+'\n')
    except Exception as e: diz('parou',repr(e)[:200])
    W.close(); os.replace(cam('videos.tsv.gz.parte'),cam('videos.tsv.gz')); diz('lidas',n,'guardadas',ng,'canais',len(vistos)); pickle.dump({c.decode():bons[c] for c in vistos},open(cam('canais.pkl'),'wb'),4); f='df_timeseries_en.tsv.gz'; v=set(c.decode() for c in vistos); ns=0; W=gzip.open(cam('semanas.tsv.gz.parte'),'wt',compresslevel=3)
    for L in linhas(fluxo(f,T[f],T[f])):
        for l in L:
            z=l.decode('utf-8','replace').split('\t')
            if z[0] in v: ns+=1; W.write(f'{z[0]}\t{z[2][:10]}\t{float(z[3]):.0f}\t{float(z[5]):.0f}\t{int(float(z[7]))}\n')
    W.close(); os.replace(cam('semanas.tsv.gz.parte'),cam('semanas.tsv.gz')); diz('semanas',ns); diz('PRONTO')
