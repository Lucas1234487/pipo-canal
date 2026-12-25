# lista os arquivos e pega os enderecos em lote pelo protocolo oficial (git-lfs), em vez de um pedido por video
import json,urllib.request,time,re,sys
B='https://huggingface.co/api/datasets/tcm03/SnapUGC_0/tree/main/'
def pede(u,data=None,h={}):
    for k in range(8):
        try: r=urllib.request.urlopen(urllib.request.Request(u,data=data,headers={'User-Agent':'pesquisa/1.0',**h}),timeout=60); return r.read(),r.headers
        except urllib.error.HTTPError as e:
            if e.code==429: w=int(e.headers.get('retry-after') or 30)+1; print('espera',w,flush=True); time.sleep(w); continue
            raise
if __name__=='__main__':
    O={}
    for p in [f'test/test_{i}' for i in range(10)]+[f'train/train_{i}' for i in range(10)]:
        u=B+p+'?limit=1000'; n=0
        while u:
            try: b,h=pede(u)
            except Exception as e: print(p,'fim',repr(e)[:80]); break
            for x in json.loads(b):
                if x['type']=='file': O[x['path']]=(x['lfs']['oid'] if 'lfs' in x else x['oid'],x['size']); n+=1
            m=re.search(r'<([^>]+)>;\s*rel="next"',h.get('Link') or ''); u=m[1] if m else None
        print(p,n,flush=True)
    json.dump(O,open('/tmp/ml/snap/oids.json','w')); print(len(O))
