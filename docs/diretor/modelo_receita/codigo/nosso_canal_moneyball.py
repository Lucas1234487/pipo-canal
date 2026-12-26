"""O que anda junto com inscrito nos nossos shorts (YouTube), so com videos de coleta completa.
A coleta de 25/12 comecou a contar no dia em UTC. O YouTube conta o dia pelo horario da California, entao quem saiu as 21h ou depois perdeu o primeiro dia.
Uso, na raiz do repositorio: python3 docs/diretor/modelo_receita/codigo/nosso_canal_moneyball.py"""
import json,datetime as dt,numpy as np
from scipy.stats import rankdata
d=json.load(open('dados/yt_curvas_2026-12-26.json')); R=[]
for k,v in d.items():
    t=v.get('total') or {}; q=dt.datetime.fromisoformat(v['publicado'].replace('Z','+00:00'))-dt.timedelta(hours=3)
    if t and q.hour<21 and v['duracao_s']<=180 and dt.date(2026,11,21)<=q.date()<=dt.date(2026,12,22): R.append((q,v['duracao_s'],t['views'],t.get('subscribersGained') or 0,t.get('likes') or 0,t.get('shares') or 0,t.get('averageViewPercentage') or 0,t.get('averageViewDuration') or 0))
R.sort(key=lambda r:r[0]); D,V,S,L,H,P,W=np.array([r[1:] for r in R],float).T; n=len(R); g=np.random.default_rng(0)
blocos={k:np.digitize(np.arange(n),[i*n//k for i in range(1,k)]) for k in(1,4,8)}
print(n,'videos,',int(S.sum()),'inscritos, %.2f por video'%S.mean())
def junto(x,b,m=4000):
    a,s=rankdata(x),rankdata(S).copy()
    for q in np.unique(b): i=b==q; a[i]-=a[i].mean(); s[i]-=s[i].mean()
    c=(a*s).sum()/np.sqrt((a*a).sum()*(s*s).sum()); k=0
    for _ in range(m):
        z=s.copy()
        for q in np.unique(b): i=np.where(b==q)[0]; z[i]=s[g.permutation(i)]
        k+=abs((a*z).sum())>=abs((a*s).sum())
    return c,100*k/m
print(f"{'':<22}"+''.join(f'{"sem epoca" if k==1 else str(k)+" epocas":>20}' for k in blocos))
for nm,x in (('views',V),('curtidas',L),('curtidas por mil',1000*L/V),('compartilhar',H),('% assistida',P),('segundos assistidos',W),('duracao',D)): print(f'{nm:<22}'+''.join('{:>11.2f} ({:3.0f}%)  '.format(*junto(x,b)) for b in blocos.values()))
def vezes(l,z,b,m=4000):
    e=np.zeros(n)
    for q in np.unique(b): y=(b==q)&z; e[y]=V[y]*S[y].sum()/V[y].sum() if y.any() else 0
    r=lambda l:(S[l&z].sum()/max(e[l&z].sum(),1e-9))/max(S[~l&z].sum()/max(e[~l&z].sum(),1e-9),1e-9); o=r(l); k=0
    for _ in range(m):
        x=l.copy()
        for q in np.unique(b): i=np.where((b==q)&z)[0]; x[i]=l[g.permutation(i)]
        k+=r(x)>=o
    return o,100*k/m
for nome,l,z in (('29 a 37 s contra ate 28 s',(D>=29)&(D<=37),D<=37),('29 s ou mais contra ate 28 s',D>=29,np.ones(n,bool))):
    print(nome,f'| por video {S[l&z].mean():.2f} contra {S[~l&z].mean():.2f}',''.join(f' | {k} epoca(s): {o:.2f}x, sorte {p:.0f}%' for k,b in blocos.items() for o,p in [vezes(l,z,b)]))
for k in(4,): 
    b=blocos[k]
    for q in range(k): y=b==q; print(R[np.where(y)[0][0]][0].strftime('%d/%m'),R[np.where(y)[0][-1]][0].strftime('%d/%m'),'curtos',int((y&(D<29)).sum()),'%.2f'%(S[y&(D<29)].mean() if (y&(D<29)).any() else 0),'| longos',int((y&(D>=29)).sum()),'%.2f'%(S[y&(D>=29)].mean() if (y&(D>=29)).any() else 0))
