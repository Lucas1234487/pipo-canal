"""Confere a nota grande (quem_fica_v2) nos nossos reels e tenta ajusta-la com os nossos dados.
Regras fixadas antes de rodar (01/01/2027):
- principal: a nota como ela e (nunca viu os nossos) contra o pulo relativo (pulo menos a mediana
  dos 14 reels anteriores), nos 86 reels e, a parte, nos 25 de 20/12 em diante
- ajuste A: ridge com a nota + os 11 itens de nota_nossa.py
- ajuste B: ridge com a imagem e o som do jeito que o modelo os enxerga (240 numeros)
- A e B treinam nos reels antes de 20/12 (freio escolhido so ali) e sao testados de 20/12 em diante
- o periodo de teste ja foi olhado uma vez por nota_nossa.py; tratar ganho pequeno como acaso
Uso, na raiz do repo: python3 docs/diretor/modelo_receita/codigo/nota_grande_nossos.py nossos_feat.npz quem_fica_v2.npz"""
import os, sys
import numpy as np, pandas as pd
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, os.path.join(AQUI, 'quem_fica')]
import nota_abertura as N
from nota_nossa import ITENS, CORTE_TESTE, ridge, spearman

def visto_pelo_modelo(M, c, w):   # mesmas contas de nota_abertura.nota
    CH = [str(x) for x in M['canais']]
    c = c.astype(np.float32); c = c / np.linalg.norm(c, axis=1, keepdims=True)
    w = w.astype(np.float32); w = np.where(np.isfinite(w), w, M['mediana_som'])
    C = np.r_[c.mean(0), c[0], c[2:].mean(0) - c[0]]
    S = np.concatenate([[w[i * 4:i * 4 + 4, CH.index(n)].mean() for i in range(10)] for n in ('vol', 'mov', 'ataque', 'voz')]).astype(np.float32)
    return np.r_[(C - M['mc']) @ M['v'] / M['s1'], (S - M['ms']) / M['ds'] * .2]

def acaso(a, b, n=20000):   # chance de uma correlacao de ordem desse tamanho ou maior sem relacao nenhuma
    rng = np.random.default_rng(0); r = spearman(a, b)
    return r, np.mean([spearman(a, rng.permutation(b)) >= r for _ in range(n)])

def main():
    F = np.load(sys.argv[1], allow_pickle=False); M = N.carrega(sys.argv[2])
    D = pd.read_csv('dados/nota_nossa_itens.csv').drop(columns='previsto')
    i = {str(v): k for k, v in enumerate(F['video'])}
    D['nota'] = [N.nota(M, F['c'][i[v]], F['w'][i[v]]) for v in D.video]
    X = np.stack([visto_pelo_modelo(M, F['c'][i[v]], F['w'][i[v]]) for v in D.video])
    rel = (D.pulo - D.base).values; tr = (D.data < CORTE_TESTE).values; te = ~tr
    print('NOTA GRANDE SEM AJUSTE (positivo = nota alta pula menos)')
    for nome, m in (('todos', tr | te), ('antes de 20/12', tr), ('de 20/12 em diante', te)):
        d = D[m]; r, p = acaso(d.nota.values, -rel[m])
        o = np.argsort(d.nota.values, kind='stable'); k = len(d) // 3
        print(f'  {nome:20s} n={m.sum():3d} correlacao {r:+.2f} (acaso {p:.2f}) | pulo mediano: terco de nota alta {np.median(d.pulo.values[o[-k:]]):.1f}% x terco de nota baixa {np.median(d.pulo.values[o[:k]]):.1f}%'
              f' | x views {spearman(d.nota, d.views):+.2f}')
    print(f'  nota dos nossos: mediana {D.nota.median():.0f}, minimo {D.nota.min()}, maximo {D.nota.max()}')
    for nome, A, lams in (('A (nota + 11 itens)', D[['nota'] + ITENS].values.astype(float), (1, 3, 10, 30, 100, 300)),
                          ('B (imagem e som do modelo)', X.astype(float), (30, 100, 300, 1000, 3000, 10000))):
        Xt, y = A[tr], rel[tr]
        erro = {l: np.mean([abs(ridge(np.delete(Xt, j, 0), np.delete(y, j), l)[0](Xt[j:j + 1])[0] - y[j]) for j in range(len(y))]) for l in lams}
        lam = min(erro, key=erro.get); prev = ridge(Xt, y, lam)[0](A[te])
        r, p = acaso(prev, rel[te])
        print(f'AJUSTE {nome}: freio {lam} | treino deixa-um-fora {erro[lam]:.2f} x mediana {np.mean(abs(y)):.2f} | TESTE n={te.sum()} correlacao {r:+.2f} (acaso {p:.2f}), erro {np.mean(abs(prev - rel[te])):.2f} x mediana {np.mean(abs(rel[te])):.2f}')
    D[['video', 'data', 'pulo', 'base', 'views', 'nota']].to_csv('dados/nota_grande_nossos.csv', index=False)

if __name__ == '__main__':
    main()
