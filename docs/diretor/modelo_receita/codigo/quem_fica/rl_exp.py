import sys; modo,fatia=sys.argv[1],int(sys.argv[2]); sys.argv=['x','nada']; sys.path.insert(0,'/tmp/ml/run')
from rl import *
def linha(o,**k): open(f'/tmp/ml/sai/{modo}{fatia}.jsonl','a').write(json.dumps({**k,**o})+'\n')
def res(p,ix): return {a:mede(p[ix,i],ix,i) for i,a in enumerate(AL)}
if modo=='abl':   # o sobreajuste inicial ajuda?
    act=('relu','seno')[fatia]
    for seed in range(3):
        for nome,(b,r) in {'so base curta':(3,0),'so base decorada':(40,0),'reforco do zero':(0,25),'base curta + reforco':(3,25),'base decorada + reforco':(40,25)}.items():
            _,p,_=treina(np.arange(X.shape[1]),act,tr,b,r,seed=seed); linha({'val':res(p,va),'te':res(p,te)},act=act,nome=nome,seed=seed)
else:
    S=[c for k in range(1,len(N)+1) for c in itertools.combinations(N,k)]; J=[(s,a) for s in S for a in('relu','seno')][fatia::2]
    for s,a in J:
        P,p0,_=treina(cols_de(s),a,tr,10,0,larg=(96,96)); _,p,_=treina(cols_de(s),a,tr,10,12,larg=(96,96)); linha({'val0':res(p0,va),'val':res(p,va),'te':res(p,te)},act=a,grupos=s)
