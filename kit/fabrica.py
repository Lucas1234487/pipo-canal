"""Fábrica de personagens (REGRAS §13). Gera o pedido, corta fichas fracas e anota o juiz em sombra.
Não publica, não agenda, não dobra nem mata personagem.

  python3 kit/fabrica.py prompt                 pedido de geração, já com os personagens que não podem se repetir
  python3 kit/fabrica.py cortar fichas.json     corta por regra objetiva; não dá nota e não mede graça
  python3 kit/fabrica.py sombra                 anota em dados/personagens_sombra.jsonl a chance de cada personagem medido
"""
import json
import math
import os
import re
import statistics
import sys
import unicodedata
from datetime import datetime

CASA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FABRICA = os.path.join(CASA, "docs", "diretor", "fabrica")
sys.path.insert(0, FABRICA)
import juiz  # noqa: E402

CAMPOS = ("nome", "traco", "lugar", "acao", "narrador", "segredo", "episodios")
EPISODIOS_MINIMOS = 5  # na ficha; as que passam abrem 20 antes do quadro parado
PROIBIDO = ("wesley", "cuia", "escola", "olho amarelo", "olhos amarelos", "sorriso gigante", "sorriso enorme")
VAZIAS = {"dona", "seu", "uma", "com", "que", "para", "dele", "dela", "sem", "dos", "das", "num", "numa", "nas", "nos", "por", "quase", "tem"}
REDES = {"instagram": "alcance", "youtube": "views"}  # o juiz só foi calibrado nestas duas
JANELAS = ("24h", "72h")  # 1º dia; 72 h só se faltar a de 24 h, com a base na mesma janela

PEDIDO = """Crie 30 personagens para shorts em 2D, em português do Brasil, humor adulto e seco. Devolva só um JSON: lista de objetos com
"nome", "traco" (um traço visual absurdo e fixo, legível em silhueta), "lugar" (fixo, do dia a dia brasileiro), "acao" (que se repete com
resultado diferente), "narrador" (quem é e a relação com o personagem), "segredo" (nunca dito) e "episodios" (5 objetos com "titulo" e
"desfecho", todos diferentes; cada desfecho traz um fato verdadeiro que dá para conferir em 2 fontes). Os 30 diferem entre si em traço, lugar e ação. Não copiar personagem, marca ou pessoa real.
Nada de Wesley, cuia, escola, olho amarelo ou sorriso gigante.
Não repetir nem imitar: {existentes}."""


def limpa(texto):
    t = unicodedata.normalize("NFKD", str(texto).lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def palavras(texto):
    return {p for p in re.findall(r"[a-z]{3,}", limpa(texto)) if p not in VAZIAS}


def parecido(a, b):
    x, y = palavras(a), palavras(b)
    return bool(x and y) and len(x & y) / len(x | y) >= 0.5


def existentes():
    with open(os.path.join(FABRICA, "personagens.json"), encoding="utf-8") as f:
        return json.load(f)


def motivo_do_corte(ficha, anteriores):
    falta = [c for c in CAMPOS if not ficha.get(c)]
    if falta:
        return "falta " + ", ".join(falta)
    visivel = limpa(" ".join(str(ficha[c]) for c in ("nome", "traco", "lugar")))
    for termo in PROIBIDO:
        if re.search(rf"\b{limpa(termo)}s?\b", visivel):
            return f"usa '{termo}', que copia a referência"
    eps = ficha["episodios"]
    if not isinstance(eps, list) or not all(isinstance(e, dict) and e.get("titulo") and e.get("desfecho") for e in eps):
        return "episódios sem título e desfecho"
    if len(eps) < EPISODIOS_MINIMOS:
        return f"menos de {EPISODIOS_MINIMOS} episódios"
    for campo in ("titulo", "desfecho"):
        if len({limpa(e[campo]).strip(" .!?") for e in eps}) < len(eps):
            return f"{campo} repetido (o YouTube não paga a mesma situação com o mesmo desfecho)"
    for outro in anteriores:
        if palavras(ficha["nome"]) & palavras(outro["nome"]):
            return f"nome parecido com {outro['nome']}"
        for campo, rotulo in (("traco", "traço"), ("lugar", "lugar"), ("acao", "ação")):
            if parecido(ficha[campo], outro.get(campo, "")):
                return f"{rotulo} parecido com o de {outro['nome']}"
    return None


def cortar(fichas):
    """(aprovadas, [(nome, motivo)]). Passar não quer dizer que é bom, original ou engraçado."""
    vistas, passou, caiu = list(existentes()), [], []
    for f in fichas:
        m = motivo_do_corte(f, vistas)
        if m:
            caiu.append((f.get("nome", "(sem nome)"), m))
        else:
            passou.append(f)
            vistas.append(f)
    return passou, caiu


def _linhas(caminho):
    if not os.path.exists(caminho):
        return []
    with open(caminho, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def notas(videos, metricas):
    """{personagem: [(video, nota, redes, envios_por_mil)]}, em ordem de data."""
    videos = {v["video"]: v for v in videos}
    valor, envios = {}, {}
    for m in metricas:
        x = m.get("metricas", {})
        campo = REDES.get(m.get("rede"))
        if campo and x.get(campo) and m.get("janela") in JANELAS:
            valor[(m["video"], m["rede"], m["janela"])] = x[campo]
        if m.get("rede") == "instagram" and x.get("alcance") and m.get("janela") in JANELAS and x.get("compartilhamentos") is not None:
            envios[m["video"]] = max(envios.get(m["video"], 0), 1000 * x["compartilhamentos"] / x["alcance"])

    def normal(video, rede, janela):
        """Mediana dos 20 shorts anteriores, sem vídeos de personagem nem em inglês."""
        antes = sorted(v for (v, r, j) in valor if r == rede and j == janela and v[:10] < video[:10]
                       and not videos.get(v, {}).get("personagem") and videos.get(v, {}).get("lang_audio") != "en"
                       and videos.get(v, {}).get("formato") != "longo" and not re.search(r"_L[A-Z0-9]$", v))[-20:]
        return statistics.median(valor[(v, rede, janela)] for v in antes) if len(antes) >= 5 else None

    saida = {}
    for nome in sorted(videos):
        quem = videos[nome].get("personagem")
        if not quem:
            continue
        por_rede = {}
        for rede in REDES:
            for janela in JANELAS:
                base = normal(nome, rede, janela)
                if (nome, rede, janela) in valor and base:
                    por_rede[rede] = math.log(valor[(nome, rede, janela)] / base)
                    break
        if por_rede:
            saida.setdefault(quem, []).append((nome, sum(por_rede.values()) / len(por_rede), sorted(por_rede), envios.get(nome)))
    return saida


def sombra(dados=os.path.join(CASA, "dados")):
    """Anota uma vez por (personagem, quantidade de episódios, redes). O que foi anotado nunca é reescrito."""
    arquivo = os.path.join(dados, "personagens_sombra.jsonl")
    ja = {(l["personagem"], l["episodios"], json.dumps(l["redes"])) for l in _linhas(arquivo)}
    novas, quadro = [], []
    for quem, eps in notas(_linhas(os.path.join(dados, "videos.jsonl")), _linhas(os.path.join(dados, "metricas.jsonl"))).items():
        valores = [n for _, n, _, _ in eps]
        linha = {"personagem": quem, "episodios": len(eps), "redes": [r for _, _, r, _ in eps], "videos": [v for v, _, _, _ in eps],
                 "vezes_o_normal": round(math.exp(sum(valores) / len(valores)), 2), "chance": round(juiz.chance(valores), 3),
                 "envios_por_mil": [None if e is None else round(e, 2) for _, _, _, e in eps],
                 "anotado_em": datetime.now().isoformat(timespec="minutes")}
        quadro.append(linha)
        if (quem, linha["episodios"], json.dumps(linha["redes"])) not in ja:
            novas.append(linha)
    if novas:
        with open(arquivo, "a", encoding="utf-8") as f:
            f.writelines(json.dumps(l, ensure_ascii=False) + "\n" for l in novas)
    return quadro, len(novas)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["prompt"]:
        print(PEDIDO.format(existentes="; ".join(f"{p['nome']} ({p['traco']}, {p['lugar']})" for p in existentes())))
    elif a[:1] == ["cortar"] and len(a) == 2:
        with open(a[1], encoding="utf-8") as f:
            passou, caiu = cortar(json.load(f))
        for nome, motivo in caiu:
            print(f"cortado: {nome} ({motivo})")
        print(f"passaram {len(passou)}: {', '.join(p['nome'] for p in passou) or '-'}")
        print("Não conferido: graça, originalidade e se bate com marca ou pessoa real.")
    elif a[:1] == ["sombra"]:
        quadro, novas = sombra()
        if not quadro:
            print("sombra: nenhum episódio de personagem medido ainda")
        for l in quadro:
            print(f"sombra: {l['personagem']}: {l['episodios']} ep, {l['vezes_o_normal']}x o normal, chance {l['chance']:.0%}")
        print(f"{novas} anotação(ões) nova(s). Só registro: quem decide é a regra escrita (26/01).")
    else:
        sys.exit(__doc__)
