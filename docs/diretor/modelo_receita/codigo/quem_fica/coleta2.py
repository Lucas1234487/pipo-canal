# le os 5 primeiros segundos dos videos da base publica, sem guardar video. Respeita o limite que o site informa.
import sys,json,subprocess,time,re,os; sys.path.insert(0,'/tmp/ml/run'); from olho import *
from concurrent.futures import ThreadPoolExecutor
p,np_=int(sys.argv[1]),int(sys.argv[2]); R=np.random.default_rng(0); T=[]
for s in('test','train','val'):
    d=json.load(open(f'/tmp/ml/snap/s0_{s}.json')); d=[(x['video'],int(x['label']),s) for x in d]; T.append([d[i] for i in R.permutation(len(d))])
O=json.load(open('/tmp/ml/snap/oids.json')); Q={k:[x for x in T[1]+T[2] if x[1]==k and x[0] in O] for k in(0,1,2)}; te=[x for x in T[0] if x[0] in O]; L=[]; i0=0
for i in range(8000):
    k=(2,1,2,0,2,1,2,0)[i%8] if i<3200 else (2,1,0)[i%3]   # recupera o atraso das respostas que faltavam
    if Q[k]: L.append(Q[k].pop(0))
    if i%6==0 and te: L.append(te.pop(0))
L=L[p::np_]; D='/tmp/ml/snap/g'; os.makedirs(D,exist_ok=True); feito=set()
for f in os.listdir(D): feito|=set(np.load(f'{D}/{f}',allow_pickle=True)['v'].tolist())
L=[x for x in L if x[0] not in feito]; print(p,len(L),'faltam',flush=True)
from lista import pede
U={}
def lote_urls(q):
    b,_=pede('https://huggingface.co/datasets/tcm03/SnapUGC_0.git/info/lfs/objects/batch',json.dumps({'operation':'download','transfers':['basic'],'objects':[{'oid':O[x[0]][0],'size':O[x[0]][1]} for x in q],'hash_algo':'sha256'}).encode(),{'Accept':'application/vnd.git-lfs+json','Content-Type':'application/vnd.git-lfs+json'}); m={o['oid']:o['actions']['download']['href'] for o in json.loads(b)['objects'] if 'actions' in o}
    for x in q: U[x[0]]=m.get(O[x[0]][0])
def baixa(x):
    if not U.get(x[0]): return x,None
    for k in range(3):
        r=subprocess.run(['curl','-sL','-m','40','-r','0-1300000',U[x[0]]],capture_output=True)
        if len(r.stdout)>20000: U.pop(x[0],None); return x,r.stdout
        time.sleep(3*(k+1))
    return x,None
ex=ThreadPoolExecutor(3); fila=[]; it=iter(L); B=[]; n=0; t0=time.time(); lote=int(time.time())
def salva():
    global B,lote
    if B: np.savez(f'{D}/p{p}_{lote}.npz',v=np.array([b[0][0] for b in B]),y=np.array([b[0][1] for b in B]),s=np.array([b[0][2] for b in B]),c=np.stack([b[1][0] for b in B]),f=np.stack([b[1][1] for b in B]),w=np.stack([b[1][2] for b in B])); B=[]; lote+=1
espera_=[]
while True:
    while len(fila)<5:
        if not espera_: espera_=list(__import__('itertools').islice(it,900)); espera_ and lote_urls(espera_)
        if not espera_: break
        x=espera_.pop(0)
        fila.append(ex.submit(baixa,x))
    if not fila or os.path.exists('/tmp/ml/snap/pare'): break
    x,b=fila.pop(0).result(); n+=1
    if b:
        try: r=tudo(b)
        except Exception: r=None
        if r: B.append((x,r))
    if len(B)>=100: salva(); print(p,n,round(n/(time.time()-t0),2),'/s',flush=True)
salva(); print(p,'fim',n,flush=True)
