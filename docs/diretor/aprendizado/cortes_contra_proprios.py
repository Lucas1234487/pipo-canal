"""Corte de longo contra short próprio, por rede, no mesmo período. Uso, na raiz: python3 docs/diretor/aprendizado/cortes_contra_proprios.py
Entram publicações de 20/12 em diante de 20 a 31/12, com 33 h ou mais na leitura (o Instagram para de crescer em 1 a 2 dias), 1ª vez do vídeo, sem longo nem reprise."""
import csv, json, itertools, statistics as st
from datetime import datetime, timedelta
T = json.load(open('dados/aberturas.json', encoding='utf-8')); R = list(csv.DictReader(open('dados/publicacoes.csv', encoding='utf-8')))
f = lambda x: float(x) if x not in ('', None) else None
def med(x): return f'{st.median(x):.1f}' if x else '-'
def acaso(a, b, maior=True):      # troca os grupos de todos os jeitos possíveis (ou 20 mil sorteios) e vê quantas vezes a diferença sai igual ou maior
    import random; j = a + b; d = abs(st.median(a) - st.median(b)); rng = random.Random(0); n = ac = 0
    for _ in range(20000): rng.shuffle(j); n += 1; ac += abs(st.median(j[:len(a)]) - st.median(j[len(a):])) >= d - 1e-9
    return ac / n
for rede, fim in (('instagram', '2027-01-02 08:00'), ('facebook', '2027-01-02 08:00'), ('youtube', '2026-12-28 00:00')):
    L = [r for r in R if r['rede'] == rede and r['quando'] >= '2026-12-20' and r['vez'] == '1' and r['familia'] in ('proprio', 'corte de longo')
         and datetime.fromisoformat(r['quando'][:16]) <= datetime.fromisoformat(fim) - timedelta(hours=33) and f(r['views']) is not None]
    C = [r for r in L if r['familia'] == 'corte de longo']; P = [r for r in L if r['familia'] == 'proprio']
    G = {'próprios': P, 'cortes': C, '  com cena própria em pé': [r for r in C if not T[r['video']]['recorte']], '  recortados do longo': [r for r in C if T[r['video']]['recorte']]}
    print(f'\n== {rede}')
    for n, g in G.items():
        v = [f(r['views']) for r in g]; p = [f(r['pulo_3s_pct']) for r in g if f(r['pulo_3s_pct'])]
        print(f"{n:<26} {len(g):>2} vídeos | views {med(v):>7} | com 800 ou mais: {sum(x >= 800 for x in v)} de {len(v)} | pulo {med(p)} | curtidas por mil views {1000 * sum(f(r['curtidas']) or 0 for r in g) / max(1, sum(v)):.0f}")
    if len(C) > 2: print('chance de a diferença de views ser acaso:', f"{acaso([f(r['views']) for r in C], [f(r['views']) for r in P]):.0%}")
    if rede == 'instagram':
        a, b = ([f(r['pulo_3s_pct']) for r in G[k]] for k in ('  recortados do longo', '  com cena própria em pé'))
        print('recortado x próprio (pulo), acaso:', f"{acaso(a, [f(r['pulo_3s_pct']) for r in P]):.0%}", '| recortado x cena própria, acaso:', f'{acaso(a, b):.0%}', a, b)
I = [r for r in R if r['rede'] == 'instagram' and f(r['pulo_3s_pct']) and (f(r['alcance']) or 0) >= 100 and r['familia'] != 'longo']
print('\n== pulo e views no Instagram, todos os reels')
for lo, hi in ((0, 27), (27, 31), (31, 36), (36, 99)):
    g = [f(r['views']) for r in I if lo <= f(r['pulo_3s_pct']) < hi]; print(f'pulo de {lo} a {hi}: {len(g)} reels, {sum(x >= 800 for x in g) / len(g):.0%} passaram de 800 views')
print('\n== o mesmo vídeo publicado 2 vezes no Instagram'); por = {}
for r in I: por.setdefault(r['video'], []).append(r)
for v, g in por.items():
    if v and len(g) > 1: print(v, ' | '.join(f"pulo {r['pulo_3s_pct']}, {r['views']} views" for r in g))
