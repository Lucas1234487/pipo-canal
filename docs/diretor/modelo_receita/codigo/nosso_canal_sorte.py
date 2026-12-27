"""O nosso canal visto por tres contas de fora: quanto os videos variam (formula Q), de quantos o canal vive (tamanho efetivo do catalogo, Netflix) e quem continua vivo depois do empurrao (Crane e Sornette).
Rodar na raiz do repositorio: python3 docs/diretor/modelo_receita/codigo/nosso_canal_sorte.py"""
import json,sys,os,glob,datetime as dt,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nota_qualidade import le
R=le(); v=np.array([r['v'] for r in R]); q=np.array([(r['q'].replace(tzinfo=None)-dt.datetime(2026,11,1)).total_seconds()/86400 for r in R]); D=json.load(open(sorted(glob.glob('dados/yt_dias_*.json'))[-1])); ult=max(x[0] for k in D for x in D[k]['dias']); fim=(dt.datetime.fromisoformat(ult)-dt.datetime(2026,11,1)).days+1
ok=(fim-q>=4)&(v>0); print(len(R),'shorts,',ok.sum(),'com 4 dias ou mais de vida; dados ate',ult)
# costume = mediana dos 15 vizinhos (7 antes, 7 depois)
i=np.where(ok)[0]; lv=np.log(v[i]); b=np.array([np.median(np.delete(lv,k)[max(0,k-7):k+7]) for k in range(len(i))]); y=lv-b; print('mediana de views',np.median(v[i]),'| maior',v[i].max(),'| desvio de log(views/costume)',round(y.std(),2),'| miolo (percentil 16 a 84)',round((np.quantile(y,.84)-np.quantile(y,.16))/2,2))
print('passaram de 2x:',(y>=np.log(2)).sum(),'| de 3x:',(y>=np.log(3)).sum(),'| de 10x:',(y>=np.log(10)).sum(),'| abaixo de 0,33x:',(y<=np.log(1/3)).sum())
for k in np.argsort(-y)[:6]: r=R[i[k]]; print(f"   {np.exp(y[k]):.1f}x {int(r['v'])} views | {r['t'][:70]}")
# de quantos videos o canal vive: ECS = 2*soma(p_i*i)-1, p em ordem decrescente (Gomez-Uribe e Hunt, 2015)
def ecs(x): p=np.sort(x[x>0])[::-1]; p=p/p.sum(); return 2*(p*np.arange(1,len(p)+1)).sum()-1
ins=np.array([r['inscrito'] for r in R]); cu=np.array([r['curtida'] for r in R]); print('\ntamanho efetivo do catalogo:',f'views {ecs(v):.0f} de {len(v)} | curtidas {ecs(cu):.0f} | inscritos {ecs(np.maximum(ins,0)):.0f}'); o=np.argsort(-ins); print('metade dos inscritos veio de',int(np.searchsorted(np.cumsum(ins[o]),ins.sum()/2)+1),'shorts;',int((ins<=0).sum()),'nao trouxeram nenhum'); g=np.random.default_rng(0); L=v/v.sum()*ins.sum(); print('se fosse so views, inscritos viriam de',round(np.mean([ecs(g.poisson(L)) for _ in range(500)])),'shorts (sorte pura, mesma taxa para todos)')
# vida depois do empurrao: fatia das views no dia de pico
F=[];H=[]
for k in np.where(ok&(v>=300))[0]:
    d=np.array([float(x[1] or 0) for x in D[R[k]['id']]['dias']]); F.append(d.max()/d.sum()); H.append(d[int(np.argmax(d))+3:].sum()/d.sum())
F,H=np.array(F),np.array(H); print('\nfatia das views no dia de pico: mediana',round(np.median(F),2),'| 80% ou mais (morre):',(F>=.8).sum(),'| 20 a 80%:',((F<.8)&(F>.2)).sum(),'| ate 20% (se espalha sozinho):',(F<=.2).sum(),'de',len(F)); print('views que chegam 3 dias ou mais depois do pico: mediana',round(100*np.median(H),1),'%')
k=np.where(ok&(v>=300))[0]; o=np.argsort(F)
for j in o[:8]: r=R[k[j]]; print(f"   pico {100*F[j]:.0f}% | {int(r['v'])} views | {int(r['inscrito'])} inscritos | {str(r['q'])[:10]} | {r['t'][:64]}")
from scipy.stats import spearmanr
print('pico x inscrito por view',spearmanr(F,(ins/v)[k]).statistic.round(2),'| pico x views',spearmanr(F,v[k]).statistic.round(2),'| pico x curtida por view',spearmanr(F,(cu/v)[k]).statistic.round(2))
