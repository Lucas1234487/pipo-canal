# escuta o que e DITO nos primeiros 6 s dos videos da base (nada de video fica guardado)
import sys,json,subprocess,time,re,io,itertools; sys.path.insert(0,'/tmp/ml/run'); import numpy as np,av; av.logging.set_level(av.logging.PANIC); from lista import pede; from concurrent.futures import ThreadPoolExecutor
qual=sys.argv[1]; R_={'0':'SnapUGC_0','1':'SnapUGC_1'}[qual]; SAI=f'/tmp/ml/falas/f{qual}.jsonl'
V=[str(a) for a in (np.load('/tmp/ml/v0.npy') if qual=='0' else np.load('/tmp/ml/snap/pc1.npz')['v'])]
if qual=='0': O=json.load(open('/tmp/ml/snap/oids.json'))
else:
    p='/tmp/ml/falas/oids1.json'
    try: O=json.load(open(p))
    except OSError:
        O={}
        for d in sorted({v.rsplit('/',1)[0] for v in V}):
            u=f'https://huggingface.co/api/datasets/tcm03/{R_}/tree/main/{d}?limit=1000'
            while u:
                try: b,h=pede(u)
                except Exception as e: print(d,repr(e)[:80]); break
                for x in json.loads(b):
                    if x['type']=='file': O[x['path']]=(x['lfs']['oid'] if 'lfs' in x else x['oid'],x['size'])
                m=re.search(r'<([^>]+)>;\s*rel="next"',h.get('Link') or ''); u=m[1] if m else None
        json.dump(O,open(p,'w')); print('oids',len(O),flush=True)
import glob; feito=set()
for a_ in glob.glob(f'/tmp/ml/falas/f{qual}*.jsonl'): feito|={json.loads(l)['v'] for l in open(a_)}
L=[v for v in V if v in O and v not in feito]; L=[L[i] for i in np.random.default_rng(12).permutation(len(L))]; pp,nn=int(sys.argv[2]),int(sys.argv[3]); L=L[pp::nn]; SAI=SAI.replace('.jsonl',f'_{pp}.jsonl'); print(qual,len(V),'na lista,',len(L),'faltam',flush=True)
from faster_whisper import WhisperModel; import faster_whisper.transcribe as ft; PT=ft.pad_or_trim; ft.pad_or_trim=(lambda a,length=3000,*,axis=-1: PT(a,1000,axis=axis)); M=WhisperModel('/tmp/ml/wh/base',device='cpu',compute_type='int8',cpu_threads=1)
U={}
def urls(q):
    b,_=pede(f'https://huggingface.co/datasets/tcm03/{R_}.git/info/lfs/objects/batch',json.dumps({'operation':'download','transfers':['basic'],'objects':[{'oid':O[x][0],'size':O[x][1]} for x in q],'hash_algo':'sha256'}).encode(),{'Accept':'application/vnd.git-lfs+json','Content-Type':'application/vnd.git-lfs+json'}); m={o['oid']:o['actions']['download']['href'] for o in json.loads(b)['objects'] if 'actions' in o}
    for x in q: U[x]=m.get(O[x][0])
def som(b):
    c=av.open(io.BytesIO(b)); rs=av.AudioResampler(format='s16',layout='mono',rate=16000); X=[]; n=0
    try:
        for f in c.decode(c.streams.audio[0]):
            for g in rs.resample(f): a=g.to_ndarray().ravel(); X.append(a); n+=len(a)
            if n>=96000: break
    except Exception: pass
    return np.concatenate(X)[:96000].astype(np.float32)/32768 if X else None
def baixa(x):
    if not U.get(x): return x,None
    for k in range(3):
        r=subprocess.run(['curl','-sL','-m','40','-r','0-1500000',U[x]],capture_output=True)
        if len(r.stdout)>20000:
            try: return x,som(r.stdout)
            except Exception: return x,None
        time.sleep(3*(k+1))
    return x,None
def ouve(a):
    if a is None or len(a)<8000 or np.sqrt((a**2).mean())<1e-3: return dict(t='',mudo=True)
    S,i=M.transcribe(a,beam_size=1,temperature=0.,condition_on_previous_text=False,without_timestamps=False,word_timestamps=True,vad_filter=False,max_new_tokens=48); W=[];q=[];T=[]
    for s in S: q.append((s.avg_logprob,s.no_speech_prob)); T.append(s.text.strip()); W+=[(round(float(w.start),2),round(float(w.end),2)) for w in (s.words or [])]
    return dict(t=' '.join(T).strip(),l=i.language,lp=round(i.language_probability,2),w=W[:40],lg=round(float(np.mean([a for a,_ in q])),2) if q else None,ns=round(float(np.mean([b for _,b in q])),2) if q else None)
ex=ThreadPoolExecutor(3); it=iter(L); esp=[]; fila=[]; n=0; t0=time.time(); sa=open(SAI,'a')
while True:
    while len(fila)<7:
        if not esp: esp=list(itertools.islice(it,700)); esp and urls(esp)
        if not esp: break
        fila.append(ex.submit(baixa,esp.pop(0)))
    if not fila: break
    x,a=fila.pop(0).result()
    try: d=ouve(a)
    except Exception as e: d=dict(t='',erro=repr(e)[:60])
    sa.write(json.dumps(dict(v=x,**d),ensure_ascii=False)+'\n'); n+=1
    if n%50==0: sa.flush(); print(n,round((time.time()-t0)/n,2),'s cada',flush=True)
sa.close(); print('fim',n,round(time.time()-t0),'s',flush=True)
