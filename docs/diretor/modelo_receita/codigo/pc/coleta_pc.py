"""Le os 5 primeiros segundos de videos da base publica SnapUGC e guarda so numeros (nenhum video fica no disco).
Uso:  python coleta_pc.py --minutos 40            (usa todos os nucleos menos 1; pode parar e rodar de novo, continua de onde parou)
Saida: pasta pipo_ml do usuario, arquivos snap_pc_1.npz, snap_pc_2.npz... (uns 20 MB cada)
Precisa: pip install numpy opencv-python-headless av onnxruntime rapidocr-onnxruntime"""
import os,sys,json,time,re,argparse,itertools,urllib.request,urllib.error,multiprocessing as mp
from concurrent.futures import ThreadPoolExecutor
CASA=os.path.join(os.path.expanduser('~'),'pipo_ml'); os.environ.setdefault('PIPO_ML',CASA); CASA=os.environ['PIPO_ML']; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
BASE='https://huggingface.co/'; UA={'User-Agent':'pesquisa/1.0'}
def pede(u,dados=None,h={},t=60):
    for k in range(12):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,data=dados,headers={**UA,**h}),timeout=t); return r.read(),r.headers
        except urllib.error.HTTPError as e:
            if e.code==429: w=int(e.headers.get('retry-after') or 30)+1; print(f'  o site pediu para esperar {w}s',flush=True); time.sleep(w); continue   # respeita o limite do site
            if e.code in(500,502,503,504): time.sleep(5*(k+1)); continue
            raise
        except (urllib.error.URLError,TimeoutError,ConnectionError): time.sleep(3*(k+1))
    raise RuntimeError('sem resposta de '+u[:80])
def baixa_arq(u,p):
    if not os.path.exists(p) or os.path.getsize(p)<1000: b,_=pede(u,t=600); open(p+'.tmp','wb').write(b); os.replace(p+'.tmp',p)
    return p
def prepara(n):
    os.makedirs(os.path.join(CASA,'partes'),exist_ok=True); baixa_arq(BASE+'Xenova/clip-vit-base-patch32/resolve/main/onnx/vision_model_quantized.onnx',os.path.join(CASA,'vision_model_quantized.onnx')); R=f'tcm03/SnapUGC_{n}'; T={}
    for s in('train','val','test'): d=json.load(open(baixa_arq(f'{BASE}datasets/{R}/resolve/main/snapugc{n}_{s}.json',os.path.join(CASA,f's{n}_{s}.json')),encoding='utf-8')); T[s]=[(x['video'],int(x['label']),s) for x in d]
    po=os.path.join(CASA,f'oids_{n}.json')
    if not os.path.exists(po):
        O={}
        for p in sorted({x[0].rsplit('/',1)[0] for L in T.values() for x in L},key=lambda p:(p.split('/')[0],int(p.split('_')[-1]))):
            u=f'{BASE}api/datasets/{R}/tree/main/{p}?limit=1000'
            while u:
                b,h=pede(u); [O.__setitem__(x['path'],((x.get('lfs') or x)['oid'],x['size'])) for x in json.loads(b) if x['type']=='file']; m=re.search(r'<([^>]+)>;\s*rel="next"',h.get('Link') or ''); u=m[1] if m else None
            print('  lista',p,len(O),flush=True)
        json.dump(O,open(po,'w'))
    return R,T,json.load(open(po))
def ordem(T,O):   # as pastas estao separadas por resposta: aqui a amostra sai equilibrada
    import random; r=random.Random(0); Q={k:[x for x in T['train']+T['val'] if x[1]==k and x[0] in O] for k in(0,1,2)}; te=[x for x in T['test'] if x[0] in O]; [r.shuffle(q) for q in Q.values()]; r.shuffle(te); L=[]
    for i in range(max(map(len,Q.values()))*3):
        if Q[i%3]: L.append(Q[i%3].pop())
        if i%5==0 and te: L.append(te.pop())
    return L
def feitos():
    import numpy as np; F=set()
    for f in os.listdir(os.path.join(CASA,'partes')):
        if f.endswith('.npz'): F|=set(np.load(os.path.join(CASA,'partes',f))['v'].tolist())
    return F
def trabalha(p,L,R,O,fim,cont,pulou):
    import numpy as np; from olho import tudo; U={}; B=[]; pasta=os.path.join(CASA,'partes'); it=iter(L); espera=[]
    def urls(q):
        b,_=pede(f'{BASE}datasets/{R}.git/info/lfs/objects/batch',json.dumps({'operation':'download','transfers':['basic'],'objects':[{'oid':O[x[0]][0],'size':O[x[0]][1]} for x in q],'hash_algo':'sha256'}).encode(),{'Accept':'application/vnd.git-lfs+json','Content-Type':'application/vnd.git-lfs+json'}); m={o['oid']:o['actions']['download']['href'] for o in json.loads(b)['objects'] if 'actions' in o}; agora=time.time(); [U.__setitem__(x[0],(m[O[x[0]][0]],agora)) for x in q if O[x[0]][0] in m]
    def pega(x):
        for k in range(3):
            u,quando=U.get(x[0]) or (None,0)
            if not u or time.time()-quando>2700:   # os links valem 1 hora: com 45 min, pede outro
                try: urls([x]); u,quando=U.get(x[0]) or (None,0)
                except Exception: u=None
            if not u: time.sleep(2*(k+1)); continue
            try: b=urllib.request.urlopen(urllib.request.Request(u,headers={**UA,'Range':'bytes=0-1300000'}),timeout=40).read(); U.pop(x[0],None); return x,(b if len(b)>20000 else None)
            except urllib.error.HTTPError as e:
                if e.code in(400,401,403): U.pop(x[0],None)   # link vencido ou recusado
                time.sleep(2*(k+1))
            except Exception: time.sleep(2*(k+1))
        U.pop(x[0],None); return x,None
    def salva():
        if B: n=os.path.join(pasta,f'p{p}_{int(time.time()*1000)}.npz'); np.savez_compressed(n,v=np.array([b[0][0] for b in B]),y=np.array([b[0][1] for b in B]),s=np.array([b[0][2] for b in B]),c=np.stack([b[1][0] for b in B]),f=np.stack([b[1][1] for b in B]),w=np.stack([b[1][2] for b in B]),t=np.array([b[1][3] for b in B])); B.clear()
    ex=ThreadPoolExecutor(3); fila=[]
    while time.time()<fim:
        while len(fila)<5:
            if not espera:
                espera=list(itertools.islice(it,100)); 
                if espera: urls(espera)
            if not espera: break
            fila.append(ex.submit(pega,espera.pop(0)))
        if not fila: break
        x,b=fila.pop(0).result()
        try: r=tudo(b) if b else None
        except Exception: r=None
        if r: B.append((x,r))
        else:
            with pulou.get_lock(): pulou.value+=1
        with cont.get_lock(): cont.value+=1
        if len(B)>=50: salva()
    salva()
def junta(n):
    import numpy as np; P=os.path.join(CASA,'partes'); Z=[np.load(os.path.join(P,f)) for f in sorted(os.listdir(P)) if f.endswith('.npz')]; J={k:np.concatenate([z[k] for z in Z]) for k in('v','y','s','c','f','w','t')}; _,i=np.unique(J['v'],return_index=True); np.random.default_rng(0).shuffle(i); k=0
    for f in os.listdir(CASA):
        if f.startswith('snap_pc'): os.remove(os.path.join(CASA,f))
    for a in range(0,len(i),3000): k+=1; q=i[a:a+3000]; o=os.path.join(CASA,f'snap_pc_{k}.npz'); np.savez_compressed(o,base=np.array([n]),**{c:x[q] for c,x in J.items()}); print(f'{o}: {len(q)} videos, {os.path.getsize(o)/1e6:.0f} MB')
    print(f'PRONTO: {len(i)} videos lidos, respostas {np.bincount(J["y"][i]).tolist()}')
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('--minutos',type=float,default=40); a.add_argument('--base',type=int,default=1); a.add_argument('--processos',type=int,default=max(1,(os.cpu_count() or 2)-1)); g=a.parse_args(); t0=time.time(); R,T,O=prepara(g.base); F=feitos(); L=[x for x in ordem(T,O) if x[0] not in F]; print(f'{len(F)} ja lidos, {len(L)} na fila, {g.processos} processos, {g.minutos:.0f} minutos',flush=True)
    fim=time.time()+g.minutos*60; c=mp.Value('i',0); pu=mp.Value('i',0); W=[mp.Process(target=trabalha,args=(p,L[p::g.processos],R,O,fim,c,pu)) for p in range(g.processos)]; [w.start() for w in W]
    while any(w.is_alive() for w in W): time.sleep(20); print(f'  {c.value} videos em {(time.time()-t0)/60:.0f} min, {pu.value} pulados',flush=True)
    junta(g.base)
    if pu.value: print(f'{pu.value} videos nao abriram nesta rodada. Rode de novo para tentar outra vez: ele so le o que falta.')
