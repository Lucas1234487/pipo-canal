# le o TEXTO escrito na tela no comeco (0,4 s e 3 s)
import sys,json,subprocess,os,time,cv2,numpy as np,av,io; sys.path.insert(0,'/tmp/ml/run'); from snapdados import *; from lista import pede; from concurrent.futures import ThreadPoolExecutor; from rapidocr_onnxruntime import RapidOCR
cv2.setNumThreads(1); ocr=RapidOCR(intra_op_num_threads=1,inter_op_num_threads=1)
def quadros(b,T=(.4,3.)):
    c=av.open(io.BytesIO(b) if isinstance(b,(bytes,bytearray)) else b); v=c.streams.video[0]; v.codec_context.thread_count=1; K=[];t0=None
    try:
        for f in c.decode(v):
            t=float(f.pts*v.time_base); t0=t if t0 is None else t0
            if t-t0>=T[len(K)]-.02:
                im=f.to_ndarray(format='bgr24'); h,w=im.shape[:2]; K.append(cv2.resize(im,(int(w*640/h),640) if h>=w else (448,int(h*448/w)),interpolation=cv2.INTER_AREA))
                if len(K)==len(T): break
    except Exception: pass
    c.close(); return K
def le_texto(im):
    r,_=ocr(im); h,w=im.shape[:2]; return [(x[1],round(float(x[2]),2),*(np.array(x[0]).min(0)/[w,h]).round(3).tolist(),*(np.array(x[0]).max(0)/[w,h]).round(3).tolist()) for x in (r or []) if float(x[2])>.6]
if __name__=='__main__':
    p=int(sys.argv[1]); sai=f'/tmp/ml/snap/ocr{p}.jsonl'
    if sys.argv[1]=='9':
        import glob
        with open(sai,'w') as o:
            for d in sorted(glob.glob('/home/claude/pipo-canal/fila/2026-1*/')):
                for a in('upload_pt.mp4','upload_ig.mp4','upload.mp4'):
                    if os.path.exists(d+a): o.write(json.dumps([d.split('/')[-2],[le_texto(q) for q in quadros(d+a)]],ensure_ascii=False)+'\n'); o.flush(); break
        sys.exit()
    v,y,s,c,f,w=carrega(); feito={json.loads(l)[0] for q in(0,1) if os.path.exists(f'/tmp/ml/snap/ocr{q}.jsonl') for l in open(f'/tmp/ml/snap/ocr{q}.jsonl')}; r=np.random.default_rng(0); T=[x for x in v[s=='test']]; Q=[[x for x in v[(s!='test')&(y==k)]] for k in(0,1,2)]; [r.shuffle(q) for q in Q]; r.shuffle(T); L=[]
    for i in range(max(map(len,Q))): L+=[q[i] for q in Q if i<len(q)]+T[i:i+1]
    L=[x for x in L if x not in feito][p::2]; O=json.load(open('/tmp/ml/snap/oids.json')); U={}; print(len(L),flush=True)
    for a in range(0,len(L),900): b,_=pede('https://huggingface.co/datasets/tcm03/SnapUGC_0.git/info/lfs/objects/batch',json.dumps({'operation':'download','transfers':['basic'],'objects':[{'oid':O[x][0],'size':O[x][1]} for x in L[a:a+900]],'hash_algo':'sha256'}).encode(),{'Accept':'application/vnd.git-lfs+json','Content-Type':'application/vnd.git-lfs+json'}); U.update({o['oid']:o['actions']['download']['href'] for o in json.loads(b)['objects'] if 'actions' in o})
    baixa=lambda x:(x,subprocess.run(['curl','-sL','-m','40','-r','0-1200000',U[O[x][0]]],capture_output=True).stdout); ex=ThreadPoolExecutor(3); it=iter(L); F=[ex.submit(baixa,x) for _,x in zip(range(5),it)]; n=0; t0=time.time()
    with open(sai,'a') as o:
        while F and not os.path.exists('/tmp/ml/snap/pare_ocr'):
            x,b=F.pop(0).result(); q=next(it,None); n+=1
            if q: F.append(ex.submit(baixa,q))
            try: o.write(json.dumps([x,[le_texto(k) for k in quadros(b)]],ensure_ascii=False)+'\n'); o.flush()
            except Exception as e: pass
            if n%100==0: print(n,round(n/(time.time()-t0),2),'/s',flush=True)
