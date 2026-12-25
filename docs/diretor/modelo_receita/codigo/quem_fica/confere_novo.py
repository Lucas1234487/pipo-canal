# mede num video nosso os itens do padrao, com os cortes da base
import io,contextlib,sys
with contextlib.redirect_stdout(io.StringIO()): from receitas2 import *
from olho import tudo
def mede(p,frase=None):
    c1,f1,w1=tudo(p); c1=np.asarray(c1,np.float32)[None]; c1/=np.linalg.norm(c1,axis=2,keepdims=True); f1=np.asarray(f1)[None]; w1=np.asarray(w1,np.float32)[None]; E1,_=exotico(np.repeat(c1,2,0),np.repeat(f1,2,0),np.repeat(w1,2,0)); x=lambda n:E1[0,ne.index(n)]; s1=ctr(c1.mean(1)); g={q:z_(s1[:,[P_.index(a) for a in L]],sm[tr0][:,[P_.index(a) for a in L]]).mean() for q,L in GR_.items()}
    pct=lambda q:round(float((gs_[q][tr0]<g[q]).mean()*100)); it={'conflito':(pct(k0),65),'cara de meme':(pct(k2),65),'prestes a acontecer (maos)':(pct(k4),70),'sem cenario vazio':(100-pct(k5),50),'escola':(pct(k3),75),'som forte que baixa':(round(float((nz('vol: 1o segundo / resto')[tr0]<x('vol: 1o segundo / resto')).mean()*100)),50),'para e anda':(round(float((nz('mov: Gini (concentrado?)')[tr0]<x('mov: Gini (concentrado?)')).mean()*100)),60)}
    print(p.split('/')[-2]+'/'+p.split('/')[-1],'| lugar entre os videos da base, de 0 a 100 (precisa de): '+', '.join(f'{k} {a} ({b}){" ok" if a>=b else ""}' for k,(a,b) in it.items())); top=np.argsort(-((s1[0]-sm[tr0].mean(0))/sm[tr0].std(0)))[:9]; print('   o que ele enxerga:',', '.join(P_[j] for j in top))
for p in sys.argv[1:]: mede(p)
