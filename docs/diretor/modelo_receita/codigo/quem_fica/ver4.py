import sys,json,subprocess,cv2,warnings,pickle; warnings.filterwarnings('ignore'); sys.path.insert(0,'/tmp/ml/run'); import numpy as np; from snapdados import carrega; from olho import le; from lista import pede; from concurrent.futures import ThreadPoolExecutor
v,y_,*_=carrega(); y=pickle.load(open('/tmp/ml/cache4.pkl','rb'))['y']; assert len(v)==len(y) and (y_==y).all(); np.save('/tmp/ml/v0.npy',v)
D=json.load(open(sys.argv[1])); O=json.load(open('/tmp/ml/snap/oids.json')); L=[]; N=int(sys.argv[3]) if len(sys.argv)>3 else 10
for g,I in D.items():
    I=[str(v[i]) for i in I][:N]; b,_=pede('https://huggingface.co/datasets/tcm03/SnapUGC_0.git/info/lfs/objects/batch',json.dumps({'operation':'download','transfers':['basic'],'objects':[{'oid':O[i][0],'size':O[i][1]} for i in I],'hash_algo':'sha256'}).encode(),{'Accept':'application/vnd.git-lfs+json','Content-Type':'application/vnd.git-lfs+json'}); U={q['oid']:q['actions']['download']['href'] for q in json.loads(b)['objects'] if 'actions' in q}
    def q(i):
        r=subprocess.run(['curl','-sL','-m','40','-r','0-1500000',U[O[i][0]]],capture_output=True).stdout
        try: K=le(r)[1]; return np.hstack([cv2.resize(K[min(j,len(K)-1)],(112,199)) for j in(0,2,3,4)]+[np.full((199,8,3),255,np.uint8)])
        except Exception as ex: return np.zeros((199,456,3),np.uint8)
    with ThreadPoolExecutor(4) as ex: R=list(ex.map(q,I))
    while len(R)%4: R.append(np.full((199,456,3),255,np.uint8))
    h=np.full((26,456*4,3),(20,20,90),np.uint8); cv2.putText(h,g,(8,19),0,.6,(255,255,255),1); L+=[h]+[np.hstack(R[k:k+4]) for k in range(0,len(R),4)]
cv2.imwrite(sys.argv[2],np.vstack(L)[...,::-1],[1,84]); print(np.vstack(L).shape)
