#!/usr/bin/env python3
"""Cortes dos longos (09/12; projeto em docs/sistema/longos/cortes.md).

Uso:
  python3 kit/cortes.py registra WORK              capitulos.json (cortes_candidatos) -> dados/cortes.jsonl (inicio_s/fim_s, consenso, data_alvo)
  python3 kit/cortes.py lista [--status candidato]  cortes da base, para o Diretor decidir
  python3 kit/cortes.py aprova CORTE [--redes yt,ig,fb] [--data AAAA-MM-DD]
  python3 kit/cortes.py gera CORTE                  cria fila/AAAA-MM-DD_K<n>/ com corte.json e o cenas.json vertical (janela do mesmo mundo)

Marcação (WORK/capitulos.json, "cortes_candidatos"): {"id","de","ate","revisor": "longo"|"short","por_que","abertura","fecho"}; `de`/`ate` são
ids de trecho (CnTk) das decupagem_capNN.json. Os tempos vêm dos trechos (inicio/fim em segundos do longo). Status: candidato -> aprovado -> na_fila ->
publicado | descartado. Regra fixa: o corte não contém o capítulo final (o payoff do loop grande).

Datas (19/12, Lucas: "Perfeito sobre os cortes, pode ser 20 por semana"; regras R23 a R28 e 42_shorts_distribuicao.md §1.3):
- cada longo marca 6 cortes candidatos e publica 3 (Lucas, 02/01/2027; eram 5), de preferência os de cena própria em pé na abertura
  ("cena_propria": true); os outros são reserva, sem data. Longo de qua/sex/sáb/dom segue a tabela da REGRAS §5.7 (datas_agenda);
- meta.json do longo grava "rotatividade": "alta" (viral do momento) ou "normal";
- alta: 2 cortes no dia do lançamento e os outros até +3 dias, um por dia;
- normal: 1 corte no dia do lançamento e os outros espalhados até +6, no máximo 1 por dia do mesmo longo depois do 1º dia;
- o 1º corte só sai depois do longo público (antes_do_longo, conferido no kit/guardrails.py);
- a grade da semana tem meta de 20 cortes e piso de 2 cortes por dia (checa_grade).
Antes (09/12): 1º corte em +3, espaçados de 2 dias, nunca 2 no mesmo dia. Isso não cumpria os 3 dias da alta rotatividade.
"""
import argparse, glob, json, os, re, sys
from datetime import date, datetime, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

ARQ = os.path.join(RAIZ, "dados", "cortes.jsonl")
STATUS = ("candidato", "aprovado", "na_fila", "publicado", "descartado")
CONSENSO_MIN = 0.5          # sobreposição entre marcações de revisores diferentes
MARCADOS, PUBLICADOS = 6, 3  # 02/01/2027: 6 candidatos no roteiro, 3 publicados (eram 5 desde 19/12)
AGENDA = {2: (0, 1, 2), 4: (0, 1, 3), 5: (0, 1, 3), 6: (0, 1, 3)}  # REGRAS §5.7: dias depois do longo, por dia da semana do longo
ROTATIVIDADES = ("alta", "normal")
PRAZO = {"alta": 3, "normal": 6}   # último corte até +3 (alta) ou +6 (normal; o teto do Lucas é uma semana)
NO_DIA = {"alta": 2, "normal": 1}  # cortes no dia do lançamento do longo
META_SEMANA, PISO_DIA = 20, 2
MUNDO_LARGO = (3413.0, 1920.0)
COLUNA = (1080.0, 1920.0)


# ---------------------------------------------------------------- tempos
def trechos_do_work(work):
    """{id do trecho: (índice global, inicio_s, fim_s, n do capítulo)} das decupagem_capNN.json em ordem."""
    out, k = {}, 0
    for p in sorted(glob.glob(os.path.join(work, "decupagem_cap*.json"))):
        d = json.load(open(p, encoding="utf-8"))
        m = re.search(r"cap(\d+)", os.path.basename(p))
        n = int(m.group(1)) if m else 0
        for t in d.get("trechos", []):
            out[t["id"]] = (k, float(t["inicio"]), float(t["fim"]), n)
            k += 1
    return out


def capitulo_final(work):
    """n do capítulo marcado final (payoff do loop grande), ou o último."""
    ci = json.load(open(os.path.join(work, "capitulos.json"), encoding="utf-8"))
    caps = ci.get("capitulos", [])
    for c in caps:
        if c.get("final") is True:
            return c.get("n")
    return caps[-1].get("n") if caps else None


def sobreposicao(a, b):
    """Fração do MENOR intervalo que se sobrepõe. a, b = (inicio, fim)."""
    ix = max(0.0, min(a[1], b[1]) - max(a[0], b[0]))
    menor = min(a[1] - a[0], b[1] - b[0])
    return ix / menor if menor > 0 else 0.0


def junta_marcacoes(marcas):
    """marcas: [{"id","revisor","ini","fim",...}] -> cortes: marcações de revisores diferentes que se sobrepõem >= 50% viram 1 (consenso, prioridade alta,
    união dos tempos); as demais seguem sozinhas. Ordenado por início."""
    usadas, cortes = set(), []
    for i, a in enumerate(marcas):
        if i in usadas:
            continue
        grupo = [a]; usadas.add(i)
        for j, b in enumerate(marcas):
            if j in usadas or b["revisor"] == a["revisor"]:
                continue
            if sobreposicao((a["ini"], a["fim"]), (b["ini"], b["fim"])) >= CONSENSO_MIN:
                grupo.append(b); usadas.add(j)
        cortes.append({"ids": [g["id"] for g in grupo], "ini": min(g["ini"] for g in grupo), "fim": max(g["fim"] for g in grupo),
                       "revisores": sorted({g["revisor"] for g in grupo}), "consenso": len({g["revisor"] for g in grupo}) > 1,
                       "cena_propria": any((g.get("c") or {}).get("cena_propria") is True for g in grupo), "base": grupo[0]})
    return sorted(cortes, key=lambda c: c["ini"])


def datas_alvo(data_longo, n, rotatividade="normal"):
    """n datas (AAAA-MM-DD) para os cortes de um longo, em ordem. alta: 2 no dia e o resto em +1, +2, +3; normal: 1 no dia e o resto
    espalhado de +1 a +6, um por dia. Se n passar da capacidade, os excedentes encostam no último dia do prazo (o Diretor decide)."""
    if rotatividade not in ROTATIVIDADES:
        raise SystemExit(f"rotatividade '{rotatividade}' fora de {ROTATIVIDADES}")
    d0 = data_longo if isinstance(data_longo, date) else datetime.strptime(str(data_longo)[:10], "%Y-%m-%d").date()
    prazo, hoje_n = PRAZO[rotatividade], NO_DIA[rotatividade]
    dias = [0] * min(n, hoje_n)
    k = n - len(dias)
    if k > 0:
        if rotatividade == "alta":
            resto = list(range(1, prazo + 1))[:k]
        elif k == 1:
            resto = [1]
        else:
            resto = sorted({min(prazo, int(1 + i * (prazo - 1) / (k - 1) + 0.5)) for i in range(k)})
        resto += [prazo] * (k - len(resto))
        dias += resto
    return [(d0 + timedelta(days=x)).isoformat() for x in dias]


def datas_agenda(data_longo, n, rotatividade="normal"):
    """Datas pela tabela da REGRAS §5.7 (nunca 2 cortes do mesmo longo no mesmo dia). Fora dela (outro dia da semana, mais de 3): datas_alvo."""
    d0 = data_longo if isinstance(data_longo, date) else date.fromisoformat(str(data_longo)[:10])
    dias = AGENDA.get(d0.weekday())
    if not dias or n > len(dias):
        return datas_alvo(d0, n, rotatividade)
    return [(d0 + timedelta(days=x)).isoformat() for x in dias[:n]]


def escolhe_publicados(cortes, n=PUBLICADOS):
    """(publicados, reserva): primeiro os de cena própria em pé, depois o consenso dos 2 revisores, depois a ordem do longo; os publicados voltam na ordem da história."""
    pri = sorted(cortes, key=lambda c: (not c.get("cena_propria"), not c.get("consenso"), c["ini"]))
    pub = sorted(pri[:n], key=lambda c: c["ini"])
    return pub, pri[n:]


def rotatividade(work):
    """'alta' ou 'normal', de WORK/meta.json (ou capitulos.json); sem o campo, 'normal'. Valor fora da lista: SystemExit."""
    for arq in ("meta.json", "capitulos.json"):
        p = os.path.join(work, arq)
        if os.path.exists(p):
            try:
                v = json.load(open(p, encoding="utf-8")).get("rotatividade")
            except Exception:
                v = None
            if v:
                v = str(v).strip().lower()
                if v not in ROTATIVIDADES:
                    raise SystemExit(f"{arq}: rotatividade '{v}' fora de {ROTATIVIDADES}")
                return v
    return "normal"


def antes_do_longo(horario_corte, horario_longo):
    """True se o corte sairia antes (ou junto) do longo de origem: o 1º corte só depois do longo público."""
    f = lambda h: datetime.fromisoformat(str(h).replace("Z", "+00:00"))
    return f(horario_corte) <= f(horario_longo)


def checa_grade(linhas, segunda):
    """Grade de cortes da semana que começa em `segunda` (date). (falhas, avisos): FALHA para dia com menos de PISO_DIA cortes;
    AVISO se a semana ficar abaixo da META_SEMANA. Conta os cortes não descartados com data_alvo."""
    d0 = segunda if isinstance(segunda, date) else date.fromisoformat(str(segunda)[:10])
    dias = [(d0 + timedelta(days=i)).isoformat() for i in range(7)]
    cont = {d: 0 for d in dias}
    for l in linhas:
        d = str(l.get("data_alvo") or "")[:10]
        if d in cont and l.get("status") != "descartado":
            cont[d] += 1
    falhas = [f"{d}: {c} corte(s) (piso de {PISO_DIA} shorts por dia: complete com short próprio)" for d, c in cont.items() if c < PISO_DIA]
    tot = sum(cont.values())
    avisos = [f"{tot} cortes na semana (meta de {META_SEMANA} shorts: complete com short próprio)"] if tot < META_SEMANA else []
    return falhas, avisos


def data_do_longo(work):
    m = re.match(r"(\d{4}-\d{2}-\d{2})_", os.path.basename(os.path.normpath(work)))
    if not m:
        raise SystemExit("o nome da pasta do longo tem que começar com AAAA-MM-DD_")
    return m.group(1)


# ---------------------------------------------------------------- base dados/cortes.jsonl
def ler(arq=ARQ):
    return [json.loads(l) for l in open(arq, encoding="utf-8")] if os.path.exists(arq) else []


def escreve(linhas, arq=ARQ):
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    with open(arq, "w", encoding="utf-8") as f:
        for l in linhas:
            f.write(json.dumps(l, ensure_ascii=False) + "\n")


def registra(work, arq=ARQ):
    """Lê cortes_candidatos do capitulos.json e grava/atualiza a base. Devolve (linhas novas, avisos). Corte com trecho do capítulo final = FALHA (SystemExit)."""
    ci = json.load(open(os.path.join(work, "capitulos.json"), encoding="utf-8"))
    cands = ci.get("cortes_candidatos") or []
    if not cands:
        return [], ["capitulos.json sem cortes_candidatos"]
    T = trechos_do_work(work); final = capitulo_final(work); avisos = []
    marcas = []
    for c in cands:
        de, ate = T.get(c.get("de")), T.get(c.get("ate"))
        if not de or not ate:
            raise SystemExit(f"corte {c.get('id')}: trecho {c.get('de') if not de else c.get('ate')} não existe nas decupagens")
        if de[0] > ate[0]:
            raise SystemExit(f"corte {c.get('id')}: '{c['de']}' vem depois de '{c['ate']}'")
        ns = {v[3] for k, v in T.items() if de[0] <= v[0] <= ate[0]}
        if final in ns:
            raise SystemExit(f"corte {c.get('id')}: contém trecho do capítulo final {final} (o payoff do loop grande não pode ir para um corte)")
        marcas.append({"id": c["id"], "revisor": c.get("revisor"), "ini": de[1], "fim": ate[2], "de": c["de"], "ate": c["ate"], "c": c})
        if not 15 <= ate[2] - de[1] <= 60:
            avisos.append(f"corte {c['id']}: {ate[2] - de[1]:.0f} s (um short tem ~15 a 60 s)")
    cortes = junta_marcacoes(marcas)
    longo = os.path.basename(os.path.normpath(work)); d0 = data_do_longo(work)
    rot = rotatividade(work)
    if len(cortes) < MARCADOS:
        avisos.append(f"{len(cortes)} corte(s) depois do consenso: marque {MARCADOS} candidatos ({PUBLICADOS} publicam, o resto é reserva)")
    pub, reserva = escolhe_publicados(cortes)
    sem = [c["ids"][0] for c in pub if not c["cena_propria"]]
    if sem:
        avisos.append(f"sem cena própria em pé na abertura: {', '.join(sem)}. Dê uma abertura nossa antes de produzir; sem isso o corte não sai (REGRAS §3.3)")
    alvos = {id(c): a for c, a in zip(pub, datas_agenda(d0, len(pub), rot))}
    base = ler(arq); por_id = {l["corte"]: l for l in base}
    novas = []
    for c in sorted(cortes, key=lambda c: c["ini"]):
        alvo = alvos.get(id(c))
        b = c["base"]; cid = f"{longo}#{c['ids'][0]}"
        linha = {"corte": cid, "longo": longo, "de": b["de"], "ate": b["ate"], "inicio_s": round(c["ini"], 2), "fim_s": round(c["fim"], 2),
                 "revisores": c["revisores"], "consenso": c["consenso"], "marcacoes": c["ids"], "status": "candidato", "data_alvo": alvo,
                 "redes": None, "short": None, "related_video": None, "rotatividade": rot, "reserva": alvo is None, "cena_propria": c["cena_propria"],
                 "abertura": b["c"].get("abertura"), "fecho": b["c"].get("fecho"), "por_que": b["c"].get("por_que")}
        ant = por_id.get(cid)
        if ant:                  # reregistrar não desfaz a decisão do Diretor
            for k2 in ("status", "redes", "short", "related_video", "data_alvo"):
                linha[k2] = ant.get(k2, linha[k2])
        por_id[cid] = linha; novas.append(linha)
    escreve(list(por_id.values()), arq)
    if len(cortes) == 1 and not cortes[0]["consenso"]:
        avisos.append("um corte só e sem consenso dos dois revisores")
    return novas, avisos


def muda(corte, arq=ARQ, **campos):
    L = ler(arq); achou = None
    for l in L:
        if l["corte"] == corte:
            l.update({k: v for k, v in campos.items() if v is not None}); achou = l
    if not achou:
        raise SystemExit(f"corte '{corte}' não está na base ({arq})")
    if achou.get("status") not in STATUS:
        raise SystemExit(f"status '{achou.get('status')}' fora de {STATUS}")
    escreve(L, arq)
    return achou


# ---------------------------------------------------------------- redesenho vertical
def foco_x(cena, t=None):
    """Foco horizontal (fração do mundo largo) de uma cena: `foco_espectador` x se existir, senão a média dos personagens, senão o centro da câmera."""
    f = cena.get("foco_espectador")
    if isinstance(f, (list, tuple)) and f:
        return float(f[0])
    xs = [e["x"] for e in cena.get("elementos", []) if e.get("tipo") in ("pipo", "humano", "bicho") and "x" in e]
    if xs:
        return sum(xs) / len(xs)
    return float(cena.get("cx", 0.5))


def reenquadra_cena(cena, mundo_origem):
    """Cena do 16:9 -> cena do 9:16 (janela de 1080 px do MESMO mundo). Cena de mundo `coluna`: já é a coluna, só o zoom (mesma largura visível). Cena
    de mundo `largo` (mídia pronta): vira coluna com o cover recalculado para 1080x1920 e os elementos deslocados para a janela centrada no foco."""
    c = json.loads(json.dumps(cena))
    mundo = c.get("mundo") or ("largo" if c.get("fundo_foto") else "coluna")
    c.pop("mundo", None); c.pop("_mundo_dims", None)
    if mundo == "coluna":
        return c
    fx = min(max(foco_x(c), 540 / MUNDO_LARGO[0]), 1 - 540 / MUNDO_LARGO[0])     # janela de 1080 px presa dentro do mundo
    ox = fx * MUNDO_LARGO[0] - 540
    for e in c.get("elementos", []):
        if "x" in e:
            e["x"] = round((e["x"] * MUNDO_LARGO[0] - ox) / COLUNA[0], 4)
        for a in e.get("acoes", []):
            if isinstance(a.get("para"), list) and len(a["para"]) == 2 and a.get("faz") == "move":
                a["para"] = [round((a["para"][0] * MUNDO_LARGO[0] - ox) / COLUNA[0], 4), a["para"][1]]
    if c.get("fundo_foto"):
        for k in ("kb_de", "kb_para"):
            if k in c:
                c[k] = [c[k][0], round(fx, 4), c[k][2]]    # o foco do Ken Burns segue o foco do espectador
    c["cx"] = 0.5
    return c


def gera(corte, arq=ARQ, raiz=RAIZ, fila=None):
    """Cria fila/AAAA-MM-DD_K<n>/ com corte.json (+ cenas.json vertical se o longo tem cenas.json). Devolve a pasta."""
    L = {l["corte"]: l for l in ler(arq)}
    if corte not in L:
        raise SystemExit(f"corte '{corte}' não está na base")
    l = L[corte]
    if l["status"] not in ("aprovado", "na_fila"):
        raise SystemExit(f"corte '{corte}' está '{l['status']}': aprove antes (kit/cortes.py aprova)")
    fila = fila or os.path.join(raiz, "fila")
    data = l.get("data_alvo") or date.today().isoformat()
    ja = [d for d in os.listdir(fila) if re.match(re.escape(data) + r"_K\d+$", d)] if os.path.isdir(fila) else []
    pasta = os.path.join(fila, f"{data}_K{len(ja) + 1}")
    os.makedirs(pasta, exist_ok=True)
    json.dump({"corte": corte, "longo": l["longo"], "de": l["de"], "ate": l["ate"], "inicio_s": l["inicio_s"], "fim_s": l["fim_s"], "abertura": l.get("abertura"),
               "fecho": l.get("fecho"), "redes": l.get("redes"), "related_video": l.get("related_video"),
               "novo": ["abertura própria (1 fala + quadro do momento mais forte)", "frase-ponte do loop", "gesto final da Pipo"]},
              open(os.path.join(pasta, "corte.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    cj = os.path.join(fila, l["longo"], "cenas.json")
    if os.path.exists(cj):
        cfg = json.load(open(cj, encoding="utf-8"))
        cfg["formato"] = "9:16"
        T = trechos_do_work(os.path.join(fila, l["longo"]))     # cada cena do longo traz "trecho": "CnTk" (o produtor grava; juiz_longo.md)
        i0, i1 = T[l["de"]][0], T[l["ate"]][0]
        cfg["cenas"] = [reenquadra_cena(c, None) for c in cfg.get("cenas", []) if c.get("trecho") in T and i0 <= T[c["trecho"]][0] <= i1]
        json.dump(cfg, open(os.path.join(pasta, "cenas.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    muda(corte, arq, status="na_fila")
    return pasta


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("registra").add_argument("work")
    a = sub.add_parser("lista"); a.add_argument("--status")
    b = sub.add_parser("aprova"); b.add_argument("corte"); b.add_argument("--redes"); b.add_argument("--data")
    sub.add_parser("gera").add_argument("corte")
    x = ap.parse_args()
    if x.cmd == "registra":
        novas, av = registra(x.work)
        for n in novas:
            print(f"{n['corte']}  {n['inicio_s']}-{n['fim_s']} s  alvo {n['data_alvo'] or 'reserva'}  {'CONSENSO' if n['consenso'] else n['revisores']}")
        for v in av:
            print("AVISO", v)
    elif x.cmd == "lista":
        for l in ler():
            if not x.status or l["status"] == x.status:
                print(f"{l['corte']:<28} {l['status']:<10} {l['data_alvo']}  {l['inicio_s']}-{l['fim_s']} s  {'consenso' if l['consenso'] else ''}  {l.get('por_que') or ''}")
    elif x.cmd == "aprova":
        r = muda(x.corte, status="aprovado", redes=x.redes.split(",") if x.redes else None, data_alvo=x.data)
        print("aprovado:", r["corte"], r["data_alvo"], r.get("redes"))
    else:
        print("pasta:", gera(x.corte))


if __name__ == "__main__":
    main()
