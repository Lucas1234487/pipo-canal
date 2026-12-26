"""O nosso olheiro acerta? Compara o que o Gemini previu antes de postar (5 perfis) com o que aconteceu no YouTube.
So videos de coleta completa (antes das 21h). Uso, na raiz: python3 docs/diretor/modelo_receita/codigo/olheiro_gemini.py"""
import re,glob,json,datetime as dt,numpy as np
from scipy.stats import rankdata
d=json.load(open('dados/yt_curvas_2026-12-26.json')); T={}
for k,v in d.items():
    t=v.get('total') or {}; q=dt.datetime.fromisoformat(v['publicado'].replace('Z','+00:00'))-dt.timedelta(hours=3)
    if t and v.get('pasta') and v['duracao_s']<=180 and q.hour<21: T[v['pasta']]=dict(q=q,dur=v['duracao_s'],views=t['views'],insc=t.get('subscribersGained') or 0,curt=t.get('likes') or 0,pct=t.get('averageViewPercentage') or 0,comp=t.get('shares') or 0,t=v['titulo'])
def ler(p):
    s=open(p).read().replace('*','').replace(',','.'); s=re.sub(r'\(?\s*(?:de\s*)?0\s*(?:a|-|até)\s*10\s*\)?','',s,flags=re.I); N=[]; C=[]; M=[]; F=[]
    for l in s.split('\n'):
        m=re.search(r'\bnota\b[^0-9\n]{0,25}(\d{1,2}(?:\.\d+)?)',l,re.I)
        if m and 0<float(m.group(1))<=10: N.append(float(m.group(1)))
        m=re.search(r'curtiria[^a-zA-Zà-ú\n]{0,8}(sim|n[aã]o|talvez|provavelmente)',l,re.I)
        if m: C.append(1. if m.group(1).lower()[0] in 'sp' else .5 if m.group(1).lower()=='talvez' else 0.)
        m=re.search(r'(?:mandaria|enviaria|compartilharia)[^?\n:]{0,40}[?:][^a-zA-Zà-ú\n]{0,6}(sim|n[aã]o|talvez|provavelmente)',l,re.I)
        if m: M.append(1. if m.group(1).lower()[0] in 'sp' else .5 if m.group(1).lower()=='talvez' else 0.)
        m=re.search(r'(?:deslizaria|veria até o fim)[^:\n]{0,60}:(.*)',l,re.I)
        if m: F.append(1. if re.search(r'até o fim|até o final|completo|inteiro|não deslizaria|assistiria tudo|veria tudo',m.group(1),re.I) else 0.)
    return N[:5],C[:5],M[:5],F[:5]
R=[]
for p in sorted(glob.glob('fila/*/avaliacao_gemini.md')):
    f=p.split('/')[1]
    if f in T: R.append((f,)+ler(p)+(T[f],))
R.sort(key=lambda r:r[5]['q']); n=len(R); g=np.random.default_rng(0); print(n,'videos com avaliacao e resultado completo')
def junto(x,y,b,m=4000):
    a,s=rankdata(x),rankdata(y)
    for q in np.unique(b): i=b==q; a[i]-=a[i].mean(); s[i]-=s[i].mean()
    den=np.sqrt((a*a).sum()*(s*s).sum())
    if den==0: return 0,100
    c=(a*s).sum()/den; k=0
    for _ in range(m):
        z=s.copy()
        for q in np.unique(b): i=np.where(b==q)[0]; z[i]=s[g.permutation(i)]
        k+=abs((a*z).sum())>=abs((a*s).sum())-1e-9
    return c,100*k/m
P=dict(nota=lambda r:np.mean(r[1]) if len(r[1])>=4 else None,curtiria=lambda r:np.mean(r[2]) if len(r[2])>=4 else None,mandaria=lambda r:np.mean(r[3]) if len(r[3])>=4 else None,veria_ate_o_fim=lambda r:np.mean(r[4]) if len(r[4])>=4 else None)
print(f"{'o que o Gemini disse':<20}{'videos':>7}"+''.join(f'{y:>24}' for y in('curtidas','inscritos','% assistida','views')))
for nome,f in P.items():
    z=[r for r in R if f(r) is not None]; x=np.array([f(r) for r in z]); m=len(z)
    if m<12 or x.std()==0: print(nome,m,'sem variacao ou poucos'); continue
    linha=f'{nome:<20}{m:7d}'
    for y in('curt','insc','pct','views'):
        Y=np.array([r[5][y] for r in z],float); a=junto(x,Y,np.zeros(m)); b=junto(x,Y,np.digitize(np.arange(m),[m//3,2*m//3])); linha+=f'   {a[0]:5.2f} ({a[1]:3.0f}%) {b[0]:5.2f} ({b[1]:3.0f}%)'
    print(linha,'| disse em media %.2f'%x.mean())
# a nota descontando lingua e tamanho, e por faixa
z=[r for r in R if len(r[1])>=4]; a=np.array([np.mean(r[1]) for r in z]); S=np.array([r[5]['insc'] for r in z],float); L=np.array([r[5]['curt'] for r in z],float); D=np.array([r[5]['dur'] for r in z],float); en=np.array(['2026-12-07'<=str(r[5]['q'])[:10]<='2026-12-17' for r in z])
print('nota, descontando a lingua: inscritos %.2f (%.0f%%)'%junto(a,S,en*1),'curtidas %.2f (%.0f%%)'%junto(a,L,en*1)); print('nota, descontando lingua e tamanho: inscritos %.2f (%.0f%%)'%junto(a,S,en*2+(D>=29)),'curtidas %.2f (%.0f%%)'%junto(a,L,en*2+(D>=29)))
for c0,c1 in ((0,6.5),(6.5,7.5),(7.5,8.2),(8.2,10)):
    for nm,q in (('portugues',~en),('ingles',en)):
        y=(a>=c0)&(a<c1)&q
        if y.any(): print(f'  nota {c0} a {c1} em {nm:<10}{y.sum():3d} videos, inscritos {S[y].mean():.2f}, curtidas {L[y].mean():.1f}')
# cada perfil sozinho, na ordem em que aparece na avaliacao (os 5 perfis sao sempre os mesmos)
z=[r for r in R if len(r[1])==5]; m=len(z); b=np.digitize(np.arange(m),[m//3,2*m//3]); S=np.array([r[5]['insc'] for r in z],float); L=np.array([r[5]['curt'] for r in z],float)
for i,nome in enumerate(('1o jovem de 18','2o analista de 34','3o motoboy de 27','4o mae de 46','5o perfil')):
    x=np.array([r[1][i] for r in z]); print(f'{nome:<20}{m:3d} videos | curtidas {junto(x,L,np.zeros(m))[0]:.2f}, com epoca {junto(x,L,b)[0]:.2f} | inscritos {junto(x,S,np.zeros(m))[0]:.2f}, com epoca {junto(x,S,b)[0]:.2f} | nota media {x.mean():.1f}')
z=[r for r in R if len(r[2])>=4]; print('o Gemini disse que curtiriam: %.0f de cada 100; curtiram de verdade: %.1f de cada 100 views'%(100*np.mean([np.mean(r[2]) for r in z]),100*sum(r[5]['curt'] for r in z)/sum(r[5]['views'] for r in z)))
z=sorted([r for r in R if len(r[1])>=4],key=lambda r:-np.mean(r[1])); k=len(z)//3
for nome,y in(('nota alta',z[:k]),('nota do meio',z[k:-k]),('nota baixa',z[-k:])): print(f"{nome:<14} nota {np.mean([np.mean(r[1]) for r in y]):.1f} | curtidas {np.mean([r[5]['curt'] for r in y]):.1f} | inscritos {np.mean([r[5]['insc'] for r in y]):.2f} | assistida {np.mean([r[5]['pct'] for r in y]):.0f}% | views {np.mean([r[5]['views'] for r in y]):.0f} ({len(y)} videos)")
# o corte da nota, so em portugues, com a chance de ser sorte embaralhando dentro de 3 epocas
z=[r for r in R if len(r[1])>=4 and not '2026-12-07'<=str(r[5]['q'])[:10]<='2026-12-17']; a=np.array([np.mean(r[1]) for r in z]); m=len(z); b=np.digitize(np.arange(m),[m//3,2*m//3])
for y,nome in (('insc','inscritos'),('curt','curtidas')):
    S=np.array([r[5][y] for r in z],float)
    for c in (7.5,8.0,8.2,8.5):
        h=a>=c; o=S[h].mean()-S[~h].mean(); k=0
        for _ in range(4000):
            p=np.arange(m)
            for q in range(3): i=np.where(b==q)[0]; p[i]=g.permutation(i)
            k+=S[p][h].mean()-S[p][~h].mean()>=o-1e-9
        print(f'{nome}, nota {c} ou mais: {S[h].mean():.2f} em {int(h.sum())} videos; abaixo: {S[~h].mean():.2f} em {int((~h).sum())}; sorte daria em {100*k/4000:.0f}% | por epoca',[(round(S[h&(b==q)].mean(),2) if (h&(b==q)).any() else None,round(S[~h&(b==q)].mean(),2) if (~h&(b==q)).any() else None) for q in range(3)])
