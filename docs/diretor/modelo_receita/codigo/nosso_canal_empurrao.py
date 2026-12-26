"""ALARME FALSO, guardado como aviso: o arquivo de 25/12 perdeu o primeiro dia de quem saiu as 21h ou depois (ver PADROES.md).
Quais dos nossos shorts nao receberam o empurrao inicial do YouTube (menos de 300 views) e por que.
Uso, na raiz do repositorio: python3 docs/diretor/modelo_receita/codigo/nosso_canal_empurrao.py"""
import json,re,sys,datetime as dt,numpy as np
ARQ=sys.argv[1] if len(sys.argv)>1 else 'dados/yt_curvas_2026-12-26.json'; ATE=sys.argv[2] if len(sys.argv)>2 else '2026-12-23'
d=json.load(open(ARQ)); R=[]
for k,v in d.items():
    t=v.get('total') or {}
    if v['duracao_s']<=180 and '2026-11-21'<=v['publicado'][:10]<=ATE:
        q=dt.datetime.fromisoformat(v['publicado'].replace('Z','+00:00'))-dt.timedelta(hours=3); R.append((q,v['duracao_s'],t.get('views') or 0,t.get('subscribersGained') or 0,v['titulo']))
R.sort(key=lambda r:r[0]); n=len(R); h=np.array([r[0].hour+r[0].minute/60 for r in R]); D=np.array([r[1] for r in R]); V=np.array([r[2] for r in R],float); S=np.array([r[3] for r in R],float); F=V<300
dia=[r[0].date() for r in R]; O=np.array([1+sum(x==dia[i] for x in dia[:i]) for i in range(n)]); G=np.array([99]+[(R[i][0]-R[i-1][0]).total_seconds()/3600 for i in range(1,n)])
ing=np.array([bool(re.search(r"\b(the|your|why|don't|you|is|how|this|it|are|they|her|one|couldn?|never|nobody)\b",r[4],re.I)) for r in R]); N=h>=21; L=D>37
print(n,'shorts;',int(F.sum()),'sem empurrao;',int(S.sum()),'inscritos')
f=lambda nome,z: print(f'{nome:<40}{z.sum():4d} videos{F[z].sum():4d} sem empurrao {100*F[z].mean() if z.any() else 0:4.0f}%  views (mediana) {np.median(V[z]) if z.any() else 0:5.0f}  inscritos por publicado {S[z].mean() if z.any() else 0:.2f}')
for nome,z in (('21h em diante',N),('20h a 21h',(h>=20)&~N),('17h a 20h',(h>=17)&(h<20)),('10h a 17h',(h>=10)&(h<17)),('antes das 10h',h<10)): f(nome,z)
print('\n21h ou antes, no mesmo tamanho'); [f(f'{a} | {b}',x&y) for a,x in(('antes das 21h',~N),('21h em diante',N)) for b,y in(('ate 28 s',D<29),('29 a 37 s',(D>=29)&~L),('mais de 37 s',L))]
print('\n21h ou antes, na mesma ordem do dia'); [f(f'{a} | {b}',x&y) for a,x in(('antes das 21h',~N),('21h em diante',N)) for b,y in(('1o ou 2o do dia',O<=2),('3o em diante',O>2))]
print('\n21h ou antes, no mesmo intervalo'); [f(f'{a} | {b}',x&y) for a,x in(('antes das 21h',~N),('21h em diante',N)) for b,y in(('ate 3 h do anterior',G<3),('mais de 3 h',G>=3))]
print('\nlingua'); [f(f'{a} | {b}',x&y) for a,x in(('antes das 21h',~N),('21h em diante',N)) for b,y in(('portugues',~ing),('ingles',ing))]
def prova(m,bl,nn=100000,sem=0):       # embaralha o horario so dentro do mesmo bloco
    r=np.random.default_rng(sem); o=F[m].sum(); c=0; I=[np.where(bl==b)[0] for b in np.unique(bl)]; e=0.
    for i in I: e+=m[i].sum()*F[i].mean()
    for _ in range(nn):
        s=0
        for i in I:
            k=int(m[i].sum())
            if k: s+=F[r.choice(i,k,replace=False)].sum()
        c+=s>=o
    return int(o),e,c/nn
semana=np.array([(x-dia[0]).days//7 for x in dia])
for nome,bl in (('mesmo tamanho',np.digitize(D,[29,37.1])),('mesmo tamanho e lingua',np.digitize(D,[29,37.1])*10+ing),('mesma ordem no dia',np.minimum(O,3)),('mesmo tamanho e ordem',np.digitize(D,[29,37.1])*10+np.minimum(O,3)),('mesma semana e tamanho longo ou curto',semana*10+L)):
    o,e,p=prova(N,bl,20000); print(f'21h em diante, comparando com {nome}: {o} sem empurrao, o acaso daria {e:.1f} (chance {100*p:.2f}%)')
for nome,bl in (('mesmo horario (21h ou antes)',N*1),): 
    o,e,p=prova(L,bl,20000); print(f'mais de 37 s, comparando com {nome}: {o} sem empurrao, o acaso daria {e:.1f} (chance {100*p:.2f}%)')
