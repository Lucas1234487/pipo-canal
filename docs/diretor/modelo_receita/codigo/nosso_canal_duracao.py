"""SUBSTITUIDO por nosso_canal_moneyball.py: este usa videos com o primeiro dia faltando.
Duracao dos nossos shorts contra inscritos (YouTube), descontando a epoca. Uso, na raiz do repositorio: python3 docs/diretor/modelo_receita/codigo/nosso_canal_duracao.py"""
import json,numpy as np,re
d=json.load(open('dados/yt_curvas_2026-12-26.json')); R=[]
for k,v in d.items():
    t=v.get('total') or {}; vi=t.get('views') or 0
    if vi>=300 and v['duracao_s']<=180: R.append((v['duracao_s'],vi,t.get('subscribersGained') or 0,v['titulo'],v['publicado'][:10],v['pasta'] or ''))
R.sort(key=lambda r:r[4]); D=np.array([r[0] for r in R],float); V=np.array([r[1] for r in R],float); S=np.array([r[2] for r in R],float); dia=np.array([r[4] for r in R]); md=np.median(D); L=D>=1.2*md
ing=np.array([bool(re.search(r'\b(the|your|why|don.t|you|is|how|this|it)\b',r[3],re.I)) for r in R])
print('por epoca (longos = 29 s ou mais)')
B=np.digitize(np.arange(len(R)),[16,32,48])
for b in range(4):
    z=B==b; g=lambda m:f'{m.sum()} videos {1000*S[m].sum()/max(V[m].sum(),1):.2f}/mil, {S[m].sum()/max(m.sum(),1):.2f} por video'; print(dia[z][0],dia[z][-1],'| longos',g(z&L),'| curtos',g(z&~L))
def teste(m,q,bl,n=20000,sem=0):   # troca as etiquetas so dentro de cada epoca
    rng=np.random.default_rng(sem); m,bl,v,s=m[q],bl[q],V[q],S[q]; e=np.zeros(len(v))
    for b in np.unique(bl): z=bl==b; e[z]=v[z]*s[z].sum()/v[z].sum()      # esperado de cada video pela epoca
    r=lambda m:(s[m].sum()/e[m].sum())/(s[~m].sum()/e[~m].sum()); r0=r(m); I=[np.where(bl==b)[0] for b in np.unique(bl)]; c=0
    for _ in range(n):
        x=m.copy()
        for i in I: x[i]=m[rng.permutation(i)]
        c+=r(x)>=r0
    return r0,100*c/n,int(m.sum()),int((~m).sum())
t=np.ones(len(R),bool)
print('descontando a epoca (4 blocos): vezes %.2f, sorte daria em %.1f%% | %d longos, %d curtos'%teste(L,t,B)); print('descontando a epoca, sem titulo em ingles: vezes %.2f, sorte daria em %.1f%% | %d, %d'%teste(L,~ing,B)); B8=np.digitize(np.arange(len(R)),range(8,64,8)); print('8 blocos: vezes %.2f, sorte daria em %.1f%% | %d, %d'%teste(L,t,B8))
for a,b in((0,21),(21,24),(24,29),(29,36),(36,50),(50,99)): z=(D>=a)&(D<b); print(f'{a} a {b-1} s: {z.sum()} videos, {1000*S[z].sum()/max(V[z].sum(),1):.2f} por mil, {S[z].sum()/max(z.sum(),1):.2f} inscritos por video, {V[z].mean():.0f} views por video')
# sem os 3 melhores, para ver se nao e um video so
o=np.argsort(-S)[:3]; q=t.copy(); q[o]=False; print('sem os 3 que mais trouxeram: vezes %.2f, sorte %.1f%% | %d, %d'%teste(L,q,B))
