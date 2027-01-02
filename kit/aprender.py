#!/usr/bin/env python3
"""Ciclo de aprendizado da Pipo (pedido do Lucas, 02/01/2027): ver os vídeos, juntar a nota dele com a reação do público e usar isso para escolher
o próximo, cortes de longo incluídos. Explicação: docs/diretor/aprendizado/LEIA.md. Só biblioteca padrão (roda no Windows, sem instalar nada).

Uso, na raiz do repo:
  python3 kit/aprender.py avaliar <pasta> --veredito gostou|normal|reprovou [--nota 0-10] --palavras "o que ele disse" [--antes]
  python3 kit/aprender.py importar <rede> <arquivo>   CSV com quando_utc,link,views,... ou o JSON do Metricool (rede: instagram|facebook|youtube)
  python3 kit/aprender.py ler                          refaz as lições: dados/licoes_video.json e docs/diretor/aprendizado/LICOES.md
  python3 kit/aprender.py escolher <ideias.json>       [{"id","fala","topo","dur","recorte",...}] -> ordem, previsto e passa ou não
  python3 kit/aprender.py cortes <pasta do longo>      o mesmo para os cortes_candidatos do capitulos.json (ou dados/cortes.jsonl)
  python3 kit/aprender.py testar                       refaz o teste na ordem do tempo (docs/diretor/aprendizado/TESTE.md)

A conta: resultado = pulo nos 3 s do reel menos a mediana dos 14 reels anteriores (menor é melhor). Cada marca do vídeo começa valendo o que a base
pública mostrou e anda com os nossos números; quanto menos vídeos nossos, mais perto da base ela fica. Nada aqui publica, agenda ou apaga.
"""
import argparse, csv, json, math, os, random, re, statistics as st, sys
from datetime import datetime, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.dirname(AQUI); sys.path.insert(0, AQUI)
import padrao  # noqa: E402
PUB, AVAL = os.path.join(RAIZ, "dados", "publicacoes.csv"), os.path.join(RAIZ, "dados", "avaliacoes_lucas.jsonl")
TEXTOS, LIC = os.path.join(RAIZ, "dados", "aberturas.json"), os.path.join(RAIZ, "dados", "licoes_video.json")
MD = os.path.join(RAIZ, "docs", "diretor", "aprendizado", "LICOES.md")
COLS = ["video", "rede", "quando", "link", "vez", "familia", "views", "alcance", "pulo_3s_pct", "ficou_pct", "tempo_medio_s", "envios", "salvos",
        "curtidas", "comentarios", "lido_em"]
JANELA, IDADE_H, RUIDO, FOLGA = 14, 48, 7.0, 2.0      # reels anteriores da régua; idade mínima; desvio de 1 vídeo; quanto a base pode estar errada (pontos)

# marca: (o que é, quanto a base pública diz em pontos de pulo; negativo = pula menos). Conversão: 10 pontos de "segura menos solta" = 1 ponto de pulo
# (82 pontos é 1 desvio lá; 8 é 1 desvio aqui). None = a base não mediu: começa em zero.
MARCAS = {
    "situacao": ("frase de situação, fala de alguém ou tentativa na abertura", -3.0),       # PADRAO.md: 53/17 contra 35/30
    "perto": ("fala de gente ou coisa do dia a dia de quem vê", -0.8),                       # família +16, "você" +1
    "pergunta": ("pergunta na abertura", -1.8),                                              # +18
    "numero": ("número ou data na 1ª fala", 0.6),                                            # -6
    "contexto": ("1ª fala situa lugar ou época antes de acontecer algo", None),
    "recorte": ("imagem recortada do longo deitado, sem cena própria em pé", None),
    "corte": ("é corte de longo", None),
    "comprido": ("mais de 40 s", None),
}
SITUA = r"^\W*(quando|se|pov|todo mundo|tod[ao] vez|ninguém)\b|^\W*[\"“]"
NUM = r"\d|\b(quatro|cinco|seis|sete|oito|nove|dez|vinte|trinta|quarenta|cinquenta|cem|cento|duzentos|trezentos|novecentos|mil|milh(ão|ões))\b"
PERTO = r"\b(você|vc|seu|sua|seus|suas|vó|vô|mãe|pai|tio|tia|filh[oa]|amig[oa]|famíli[a]|vizinho|chefe|casal|a gente|todo mundo)\b"
EPOCA = r"século|anos? atrás|antes de cristo|\bano (mil|cento|\d)|^em (\d|mil|janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)|^(janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro) de"


def marcas(v):
    """{marca: 0|1} de um vídeo ou ideia: fala (1ª fala), topo (frase escrita), dur, corte, recorte."""
    fala, topo = (v.get("fala") or "").strip(), (v.get("topo") or "").strip()
    uma = re.split(r"(?<=[.!?…])\s", fala)[0]
    lugar = re.match(r"[A-ZÀ-Ý][\wà-ÿ]+( [A-ZÀ-Ý][\wà-ÿ]+)*(, |\.\s|\.$)", fala)        # "Paris, ...", "Filipinas. ..."
    return {"situacao": int(bool(padrao.tipos(topo) or re.search(SITUA, uma.lower()))), "perto": int(bool(re.search(PERTO, (topo + " " + uma).lower()))),
            "pergunta": int("?" in topo + uma), "numero": int(bool(re.search(NUM, uma.lower()))),
            "contexto": int(bool(lugar) or bool(re.search(EPOCA, uma.lower()))), "recorte": int(bool(v.get("recorte"))),
            "corte": int(bool(v.get("corte"))), "comprido": int((v.get("dur") or 0) > 40)}


# ------------------------------------------------------------------------------------------------ a conta (regressão bayesiana pequena)
def resolve(A, b):
    n = len(b); M = [list(A[i]) + [b[i]] for i in range(n)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(M[i][c])); M[c], M[p] = M[p], M[c]
        for i in range(n):
            if i != c:
                f = M[i][c] / M[c][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def ajusta(X, y, modo="base+nossos"):
    """-> (médias, desvios) de cada marca, na ordem de MARCAS, e o deslocamento. modo: base | nossos | base+nossos"""
    k = list(MARCAS); m0 = [0.0] + [(MARCAS[x][1] or 0.0) if modo != "nossos" else 0.0 for x in k]
    if modo == "base" or not y:
        return dict(zip(k, m0[1:])), {x: FOLGA for x in k}, 0.0
    p0 = [1 / 25.0] + [1 / FOLGA ** 2] * len(k); Z = [[1.0] + [float(r[x]) for x in k] for r in X]; n = len(p0); w = 1 / RUIDO ** 2
    A = [[w * sum(z[i] * z[j] for z in Z) + (p0[i] if i == j else 0) for j in range(n)] for i in range(n)]
    b = [w * sum(z[i] * t for z, t in zip(Z, y)) + p0[i] * m0[i] for i in range(n)]
    m = resolve(A, b); dp = [math.sqrt(resolve(A, [float(i == j) for i in range(n)])[j]) for j in range(n)]
    return dict(zip(k, m[1:])), dict(zip(k, dp[1:])), m[0]


def cauda(m, d):  # chance de o efeito ser menor que zero (pular menos)
    return 0.5 * (1 + math.erf(-m / d / math.sqrt(2)))


# ------------------------------------------------------------------------------------------------ dados
def le_csv(p):
    return list(csv.DictReader(open(p, encoding="utf-8"))) if os.path.exists(p) else []


def num(x):
    try: return float(x)
    except (TypeError, ValueError): return None


def quando(s): return datetime.fromisoformat(s[:16])


def linhas(rede="instagram"):
    """Publicações com resultado, em ordem: 1ª vez de cada vídeo, alcance de 100 ou mais, sem longo. y = pulo menos a régua do dia."""
    T = json.load(open(TEXTOS, encoding="utf-8")); R = sorted((r for r in le_csv(PUB) if r["rede"] == rede), key=lambda r: r["quando"])
    campo, sinal = ("pulo_3s_pct", 1) if rede == "instagram" else ("ficou_pct", -1)
    ant, out = [], []
    for r in R:
        v = num(r[campo]); tam = num(r["alcance"] if rede == "instagram" else r["views"])
        if v is None or (tam or 0) < 100 or r["familia"] == "longo": continue
        if len(ant) >= 5 and r["video"] in T and r["vez"] == "1":
            out.append(dict(video=r["video"], quando=quando(r["quando"]), valor=v, y=sinal * (v - st.median(ant[-JANELA:])), views=num(r["views"]),
                            alcance=num(r["alcance"]), marcas=marcas(T[r["video"]]), corte=T[r["video"]].get("corte")))
        ant.append(v)
    return out, (st.median(ant[-JANELA:]) if ant else None)


def previsto(efe, desl, mk): return desl + sum(efe[k] * mk[k] for k in MARCAS)


def posto(x):
    o = sorted(range(len(x)), key=lambda i: x[i]); r = [0.0] * len(x); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and x[o[j + 1]] == x[o[i]]: j += 1
        for q in range(i, j + 1): r[o[q]] = (i + j) / 2
        i = j + 1
    return r


def correl(a, b):
    a, b = posto(a), posto(b); ma, mb = st.mean(a), st.mean(b); da = math.sqrt(sum((x - ma) ** 2 for x in a)); db = math.sqrt(sum((x - mb) ** 2 for x in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (da * db) if da and db else 0.0


def testar(rede="instagram"):
    L, _ = linhas(rede); print(f"{rede}: {len(L)} vídeos com marcas")
    for modo in ("base", "nossos", "base+nossos"):
        P, Y, V = [], [], []
        for i, a in enumerate(L):
            pas = [b for b in L[:i] if a["quando"] - b["quando"] >= timedelta(hours=IDADE_H)]
            if len(pas) < 10: continue
            e, _, d = ajusta([b["marcas"] for b in pas], [b["y"] for b in pas], modo)
            P.append(previsto(e, d, a["marcas"])); Y.append(a["y"]); V.append(a)
        rng = random.Random(0); r = correl(P, Y); S = list(Y); ac = 0
        for _ in range(3000): rng.shuffle(S); ac += correl(P, S) >= r
        G = [list(range(i, i + 4)) for i in range(0, len(P) - 3, 4)]          # escolher 1 de 4 vídeos vizinhos
        def ganho(Q, y): return st.mean(y[min(g, key=lambda i: Q[i])] - st.mean(y[i] for i in g) for g in G)
        g0 = ganho(P, Y); ag = 0
        for _ in range(3000):
            y = list(Y)
            for g in G:
                q = [y[i] for i in g]; rng.shuffle(q)
                for i, t in zip(g, q): y[i] = t
            ag += ganho(P, y) <= g0
        print(f"  {modo:<12} {len(P)} previstos | correlação {r:+.2f} (acaso {ac / 3000:.0%}) | escolher 1 de 4: {g0:+.1f} ponto de pulo (acaso {ag / 3000:.0%})"
              f" | melhor em {sum(min(g, key=lambda i: P[i]) == min(g, key=lambda i: Y[i]) for g in G)} de {len(G)} grupos")
        ult = [i for i, a in enumerate(V) if a["corte"]]
        if modo == "base+nossos" and len(ult) >= 4:
            print(f"  só os cortes ({len(ult)}): correlação {correl([P[i] for i in ult], [Y[i] for i in ult]):+.2f}")
            for i in ult: print(f"    {V[i]['video']}  previsto {P[i]:+.1f}  aconteceu {Y[i]:+.1f}  {V[i]['views']:.0f} views  {[k for k, x in V[i]['marcas'].items() if x]}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["testar"]:
        testar(sys.argv[2] if len(sys.argv) > 2 else "instagram")
