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


# ------------------------------------------------------------------------------------------------ registrar: nota do Lucas e números das redes
def grava_json(p, d, **k):
    with open(p, "w", encoding="utf-8") as f: json.dump(d, f, ensure_ascii=False, **k)


def avaliar(pasta, veredito, palavras, nota=None, antes=False, em=None, arq=AVAL):
    """1 linha por avaliação; nunca apaga a anterior (ele pode mudar de ideia, e isso também ensina)."""
    l = dict(video=os.path.basename(pasta.rstrip("/\\")), em=em or datetime.now().strftime("%Y-%m-%d %H:%M"), veredito=veredito, nota=nota,
             antes_de_publicar=antes, palavras=palavras)
    with open(arq, "a", encoding="utf-8") as f: f.write(json.dumps(l, ensure_ascii=False) + "\n")
    return l


def da_fila(caminho):
    """Lê um arquivo do ramo fila: da pasta ./fila se existir, senão do git."""
    import subprocess
    loc = os.path.join(RAIZ, "fila")
    a = ["git", "-C", loc, "show", "HEAD:" + caminho] if os.path.isdir(os.path.join(loc, ".git")) else ["git", "-C", RAIZ, "show", "origin/fila:" + caminho]
    return subprocess.run(a, capture_output=True).stdout.decode("utf-8", "replace")


def familia(p):
    s = p.split("_", 1)[1] if "_" in p else ""
    return "longo" if s in ("LD", "LA", "LF", "LH", "LC", "L3") else "corte de longo" if re.fullmatch(r"K\d+", s) else "repost" if s in ("RP", "RQ") else "proprio"


def abertura_da_pasta(p):
    """O que a conta precisa saber do vídeo: 1ª fala, frase do topo, duração e se é corte recortado."""
    def js(n):
        try: return json.loads(da_fila(p + "/" + n))
        except ValueError: return {}
    m = js("meta.json"); r = js("roteiro_pt.json") or js("roteiro.json")
    if not m: return None
    tx = lambda x: x if isinstance(x, str) else next((x[k] for k in ("pt", "texto", "text", "fala", "t") if isinstance(x.get(k), str)), "")
    ab, pad, pl = m.get("abertura"), m.get("padrao") if isinstance(m.get("padrao"), dict) else {}, m.get("plano_producao") or ""
    fala = ab["pt"] if isinstance(ab, dict) and ab.get("pt") else " ".join(filter(None, map(tx, (r.get("lines") or r.get("falas") or [])[:2])))[:220]
    c = familia(p) == "corte de longo"
    return dict(fala=fala or m.get("titulo_pt") or m.get("titulo") or "", topo=m.get("faixa_topo") or pad.get("frase") or "", dur=m.get("duracao_s"), corte=c,
                recorte=c and ("corte_vertical" in pl or "recorte vertical" in pl), longo=m.get("longo_pai"), titulo=m.get("titulo_pt") or m.get("titulo"))


METRICOOL = {"IGRE02": "quando_utc", "FBRE02": "quando_utc", "IGRE06": "link", "FBRE06": "link", "IGRE23": "views", "FBRE10": "views", "IGRE11": "alcance",
             "IGRE30": "pulo_3s_pct", "IGRE24": "tempo_medio_s", "FBRE13": "tempo_medio_s", "IGRE21": "envios", "IGRE12": "salvos", "IGRE10": "curtidas",
             "FBRE08": "curtidas", "IGRE07": "comentarios"}


def importar(rede, arq, hoje=None):
    """Junta a leitura nova em dados/publicacoes.csv (1 linha por link). Devolve (novas, atualizadas, links sem pasta)."""
    bruto = open(arq, encoding="utf-8-sig").read()
    if bruto.lstrip().startswith("{"):
        j = json.loads(bruto); c = [METRICOOL.get(x, x) for x in j["headers"][0]["columns"]]; novas = [dict(zip(c, r)) for r in j["rows"]]
    else: novas = list(csv.DictReader(bruto.splitlines()))
    ident = lambda u: u.rstrip("/").split("/")[-1].split("=")[-1]
    R = le_csv(PUB); por = {(r["rede"], ident(r["link"])): r for r in R}; T = json.load(open(TEXTOS, encoding="utf-8")) if os.path.exists(TEXTOS) else {}
    n = a = 0; sem = []; cache = {}
    for x in novas:
        if not x.get("link"): continue
        q = datetime.strptime(x["quando_utc"][:14], "%Y%m%d%H%M%S") - timedelta(hours=3) if x.get("quando_utc") else quando(x["quando"])
        k = (rede, ident(x["link"])); r = por.get(k)
        if r is None:
            r = dict.fromkeys(COLS, ""); r.update(rede=rede, link=x["link"], quando=q.strftime("%Y-%m-%d %H:%M")); R.append(r); por[k] = r; n += 1
        else: a += 1
        r.update({c: str(x[c]) for c in COLS if c not in ("video", "rede", "quando", "link", "vez", "familia", "lido_em") and x.get(c) not in (None, "")})
        r["lido_em"] = hoje or datetime.now().strftime("%Y-%m-%d")
        if not r["video"]:
            if not cache:
                import subprocess
                loc = os.path.join(RAIZ, "fila"); ramo = (["-C", loc], "HEAD") if os.path.isdir(os.path.join(loc, ".git")) else (["-C", RAIZ], "origin/fila")
                ps = subprocess.run(["git", *ramo[0], "ls-tree", "--name-only", ramo[1]], capture_output=True, text=True).stdout.split()
                cache = {p: None for p in ps if re.match(r"20\d\d-\d\d-\d\d_", p)} or {"": ""}
            perto = [p for p in cache if p and abs((datetime.fromisoformat(p[:10]) - q).days) <= 12]
            for p in perto:
                if cache[p] is None: cache[p] = da_fila(p + "/agendado.json")
                if k[1] in cache[p]: r["video"] = p; break
            else: sem.append(r["link"])
    vez = {}; R.sort(key=lambda r: (r["quando"], r["rede"]))
    for r in R:
        if r["video"]:
            c = (r["video"], r["rede"]); vez[c] = vez.get(c, 0) + 1; r["vez"], r["familia"] = str(vez[c]), familia(r["video"])
            if r["familia"] != "longo" and r["video"] not in T:
                t = abertura_da_pasta(r["video"])
                if t: T[r["video"]] = t
    with open(PUB, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, COLS, extrasaction="ignore"); w.writeheader(); w.writerows(R)
    grava_json(TEXTOS, T, indent=0)
    return n, a, sem


# ------------------------------------------------------------------------------------------------ lições
def estado(ant, m, d, com, sem, L, k, hoje):
    """Estado da lição, com data. base: poucos nossos ainda. indicio: 80% de chance de ser para este lado. vale: 95%, 8 vídeos com e 8 sem a marca e
    confirmado em 4 ou mais vídeos publicados DEPOIS do indício. caiu: tinha virado indício ou lição e a chance voltou para baixo de 70%."""
    lado = "ajuda" if m < 0 else "atrapalha"; ch = max(cauda(m, d), 1 - cauda(m, d)); era = (ant or {}).get("estado", "base")
    e = dict(ant or {}, lado=lado, chance=round(ch, 2), efeito=round(m, 1), com=com, sem=sem)
    if min(com, sem) < 4: novo = "base"
    elif era in ("indicio", "vale") and (ch < .7 or lado != ant["lado"]): novo = "caiu"
    elif ch >= .8:
        novo = "vale" if era == "vale" else "indicio"
        if era == "indicio" and ch >= .95 and min(com, sem) >= 8:
            dep = [a for a in L if a["quando"] > quando(ant["desde"])]; c1 = [a["y"] for a in dep if a["marcas"][k]]; c0 = [a["y"] for a in dep if not a["marcas"][k]]
            if len(c1) >= 4 and len(c0) >= 4 and (st.mean(c1) < st.mean(c0)) == (lado == "ajuda"): novo = "vale"
    else: novo = "caiu" if era == "caiu" else "sem sinal"
    if novo != era or "desde" not in e:
        e["desde"] = hoje; e.setdefault("historico", []).append(dict(em=hoje, estado=novo, lado=lado, efeito=round(m, 1), com=com))
    e["estado"] = novo
    return e


def aprende(ate=None):
    L, regua = linhas(); ate = ate or datetime.now(); L = [a for a in L if ate - a["quando"] >= timedelta(hours=IDADE_H)]
    e, d, desl = ajusta([a["marcas"] for a in L], [a["y"] for a in L]); return L, regua, e, d, desl


def ler(agora=None):
    agora = agora or datetime.now(); hoje = agora.strftime("%Y-%m-%d %H:%M"); L, regua, e, d, _ = aprende(agora)
    ant = json.load(open(LIC, encoding="utf-8"))["licoes"] if os.path.exists(LIC) else {}
    N = {k: estado(ant.get(k), e[k], d[k], sum(a["marcas"][k] for a in L), sum(1 - a["marcas"][k] for a in L), L, k, hoje) for k in MARCAS}
    grava_json(LIC, dict(atualizado=hoje, videos=len(L), regua_pulo=regua, licoes=N), indent=1)
    A = [json.loads(l) for l in open(AVAL, encoding="utf-8")] if os.path.exists(AVAL) else []; T = json.load(open(TEXTOS, encoding="utf-8")); por = {a["video"]: a for a in L}
    fr = lambda a: (T[a["video"]].get("topo") or T[a["video"]]["fala"])[:80].replace("|", "/")
    o = [f"# Lições dos vídeos (gerado por `python3 kit/aprender.py ler` em {hoje}; não editar)", "",
         f"Régua: a mediana de pulo nos 3 s dos últimos {JANELA} reels é **{regua:.1f}%**. Lidos {len(L)} vídeos com 48 h ou mais. Explicação em `LEIA.md`.", "",
         "## O que mexe no pulo", "Efeito em pontos de pulo (negativo segura mais gente). Nada vira regra por um vídeo só.", "",
         "| Marca da abertura | A base dizia | Agora, com os nossos | Vídeos com / sem | Estado | Desde |", "|---|---|---|---|---|---|"]
    nome = {"base": "só a base pública", "indicio": "indício", "vale": "LIÇÃO", "caiu": "CAIU", "sem sinal": "sem sinal"}
    for k in sorted(MARCAS, key=lambda k: e[k]):
        b = MARCAS[k][1]; n = N[k]
        o.append(f"| {MARCAS[k][0]} | {'não mediu' if b is None else f'{b:+.1f}'} | {e[k]:+.1f} (erro {d[k]:.1f}) | {n['com']} / {n['sem']} | {nome[n['estado']]}"
                 f"{' de que ' + n['lado'] if n['estado'] in ('indicio', 'vale') else ''} | {n['desde'][:10]} |")
    rec = sorted((a for a in L if agora - a["quando"] <= timedelta(days=30)), key=lambda a: a["valor"])
    for tit, g in (("## Os 5 que mais seguraram em 30 dias (imitar a abertura, não o assunto)", rec[:5]), ("## Os 5 que mais perderam gente", rec[::-1][:5])):
        o += ["", tit] + [f"- {a['valor']:.0f}% pularam, {a['views']:.0f} views: \"{fr(a)}\" (`{a['video']}`)" for a in g]
    o += ["", "## O Lucas e o público", "| Vídeo | O Lucas | Pulo | Views |", "|---|---|---|---|"]
    ult = {}
    for a in A: ult[a["video"]] = a
    for v, a in sorted(ult.items(), reverse=True):
        if v in por: o.append(f"| `{v}` | {a['veredito']}: {a['palavras'][:90].replace('|', '/')} | {por[v]['valor']:.0f}% | {por[v]['views']:.0f} |")
    for ver in ("gostou", "normal", "reprovou"):
        g = [por[v] for v, a in ult.items() if v in por and a["veredito"] == ver]
        if g: o.append(f"\n{ver}: {len(g)} vídeos, {st.median(a['y'] for a in g):+.0f} ponto de pulo contra a régua do dia, {st.median(a['views'] for a in g):.0f} views (medianas).")
    os.makedirs(os.path.dirname(MD), exist_ok=True); open(MD, "w", encoding="utf-8").write("\n".join(o) + "\n")
    return N


# ------------------------------------------------------------------------------------------------ escolher
def escolher(ideias):
    """Ordena as ideias pelo pulo previsto e diz o que arrumar. A nota só ordena: no teste de 02/01 ela não acertou o bastante para reprovar sozinha.
    Quem reprova são as duas travas do corte (abertura que só situa e imagem recortada), tiradas dos 11 cortes medidos: ver LEIA.md."""
    _, regua, e, d, desl = aprende(); out = []
    for v in ideias:
        mk = marcas(v); p = previsto(e, 0, mk); falta, dica = [], []
        if mk["contexto"]: falta.append("a 1ª fala dá lugar ou época: comece pelo que acontece")
        if not mk["situacao"]: dica.append("teste uma frase de situação no alto (\"Quando...\", fala de alguém entre aspas)")
        if v.get("corte") and v.get("recorte"): falta.append("imagem recortada do longo: precisa de cena própria em pé na abertura")
        out.append(dict(id=v.get("id"), previsto=round(regua + p, 1), marcas=[k for k, x in mk.items() if x], passa=not falta, arrumar=falta, dica=dica))
    return sorted(out, key=lambda x: (not x["passa"], x["previsto"])), regua


def cortes_do_longo(pasta):
    """Cortes candidatos do longo, com a abertura sugerida por quem marcou. recorte = o que o plano do corte diz; sem plano, conta como recorte."""
    nome = os.path.basename(pasta.rstrip("/\\")); p = os.path.join(pasta, "capitulos.json"); C = []
    if os.path.exists(p): C = json.load(open(p, encoding="utf-8")).get("cortes_candidatos") or []
    if not C:
        C = [dict(json.loads(l), id=json.loads(l)["corte"]) for l in open(os.path.join(RAIZ, "dados", "cortes.jsonl"), encoding="utf-8") if json.loads(l)["longo"] == nome]
    return [dict(id=c["id"], fala=c.get("abertura") or "", topo=c.get("topo") or "", corte=True, recorte=not c.get("cena_propria"),
                 dur=(c["fim_s"] - c["inicio_s"]) if c.get("fim_s") else None) for c in C]


def mostra(r):
    O, regua = r; print(f"régua: {regua:.1f}% de pulo (mediana dos últimos {JANELA}). A ordem é palpite fraco; o que vale é a lista do que arrumar.")
    for x in O: print(f"{'PASSA  ' if x['passa'] else 'ARRUMAR'} {x['id']}  previsto {x['previsto']}%" + "".join(f"\n    - {t}" for t in x["arrumar"]) + "".join(f"\n    dica: {t}" for t in x["dica"]))
    print(f"{sum(x['passa'] for x in O)} de {len(O)} passam")


def main(a=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = ap.add_subparsers(dest="c", required=True)
    x = s.add_parser("avaliar"); x.add_argument("pasta"); x.add_argument("--veredito", required=True, choices=("gostou", "normal", "reprovou"))
    x.add_argument("--nota", type=float); x.add_argument("--palavras", required=True); x.add_argument("--antes", action="store_true"); x.add_argument("--em")
    x = s.add_parser("importar"); x.add_argument("rede", choices=("instagram", "facebook", "youtube")); x.add_argument("arquivo")
    s.add_parser("ler"); s.add_parser("escolher").add_argument("arquivo"); s.add_parser("cortes").add_argument("pasta"); s.add_parser("testar").add_argument("rede", nargs="?", default="instagram")
    o = ap.parse_args(a)
    if o.c == "avaliar": print(avaliar(o.pasta, o.veredito, o.palavras, o.nota, o.antes, o.em))
    elif o.c == "importar":
        n, at, sem = importar(o.rede, o.arquivo); print(f"{n} novas, {at} atualizadas"); [print("sem pasta:", l) for l in sem]
    elif o.c == "ler": ler(); print("escrito:", os.path.relpath(MD, RAIZ))
    elif o.c == "escolher": mostra(escolher(json.load(open(o.arquivo, encoding="utf-8"))))
    elif o.c == "cortes": mostra(escolher(cortes_do_longo(o.pasta)))
    else: testar(o.rede)


if __name__ == "__main__":
    for f in (sys.stdout, sys.stderr):
        if hasattr(f, "reconfigure"): f.reconfigure(encoding="utf-8")      # Windows
    main()
