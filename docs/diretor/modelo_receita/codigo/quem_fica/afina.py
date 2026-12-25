# busca de ajuste (so olha a validacao) e depois conjunto de redes
import sys; f=int(sys.argv[1]); sys.argv=['x','nada']; sys.path.insert(0,'/tmp/ml/run')
import rl3; from rl3 import *
rng=np.random.default_rng(11+f); T0=time.time(); C=[]
Q=[tuple(N)]+[tuple(json.loads(x)) for x in open('/tmp/ml/sai/melhores.json').read().splitlines()]
while time.time()-T0<900:
    act=('relu','seno')[rng.random()<.35]; h=dict(larg=tuple([int(rng.choice([64,128,256]))]*int(rng.choice([1,2,3]))),K=int(rng.choice([4,8,16,32])),lr=float(rng.choice([5e-4,1e-3,2e-3])),b=int(rng.choice([0,2,4])),r=int(rng.choice([10,20,35])),DROP=float(rng.choice([.1,.3,.5])),ENT=float(rng.choice([.02,.1,.3])),WD=float(rng.choice([.01,.05,.2])),W0=float(rng.choice([2,4,6]))); g=Q[rng.integers(len(Q))]
    rl3.DROP,rl3.ENT,rl3.WD,rl3.W0=h['DROP'],h['ENT'],h['WD'],h['W0']
    _,p,_=treina(cols_de(g),act,tr,h['b'],h['r'],larg=h['larg'],K=h['K'],lr=h['lr'],seed=int(rng.integers(1e6)))
    np.save(f'/tmp/ml/sai/af_{f}_{len(C)}.npy',p.astype(np.float16)); C.append(dict(h,act=act,grupos=g,arq=f'af_{f}_{len(C)}.npy',val={a:mede(p[va,i],va,i)['rho'] for i,a in enumerate(AL)})); open(f'/tmp/ml/sai/afina{f}.json','w').write(json.dumps(C))
