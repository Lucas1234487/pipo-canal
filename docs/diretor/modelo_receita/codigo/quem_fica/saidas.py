# combinacoes das RESPOSTAS (7) em cima dos melhores grupos de entrada (escolhidos so na validacao)
import sys; f=int(sys.argv[1]); sys.argv=['x','nada']; sys.path.insert(0,'/tmp/ml/run')
from rl2 import *
R=[json.loads(l) for i in(0,1) for l in open(f'/tmp/ml/sai/sub{i}.jsonl')]; Q=[]
for a in AL:
    for x in sorted(R,key=lambda x:-x['val'][a]['rho'])[:2]: Q.append(tuple(x['grupos']))
Q=list(dict.fromkeys(Q+[tuple(N)])); O=[c for k in(1,2,3) for c in itertools.combinations(range(3),k)]; J=[(g,o,a,s) for g in Q for o in O for a in('relu','seno') for s in(0,1)][f::2]
for g,o,a,s in J:
    _,p,_=treina(cols_de(g),a,tr,3,15,larg=(96,96),alvos=o,seed=s); open(f'/tmp/ml/sai/out{f}.jsonl','a').write(json.dumps(dict(grupos=g,alvos=[AL[i] for i in o],act=a,seed=s,val={AL[i]:mede(p[va,i],va,i) for i in o},te={AL[i]:mede(p[te,i],te,i) for i in o}))+'\n')
