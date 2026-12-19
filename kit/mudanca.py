#!/usr/bin/env python3
"""Registro de MUDANÇAS do PipoPop (R56: "toda semana os dados são analisados e pelo menos uma mudança é feita e registrada").
Especificação: ecossistema/44_guardrail_semanal.md, seção 2. Lido pelo guardrail semanal (kit/guardrail.py).

Fonte da verdade: dados/mudancas.jsonl, escrito SÓ por este comando (nunca à mão). Visão legível gerada em docs/diretor/MUDANCAS.md.

Uso:
  python3 kit/mudanca.py registrar --tipo roteiro --o-que "..." --por-que "S1 caiu 4 pontos, ver docs/diretor/semanal/2026-W51.md" \\
      --hipotese "..." --alvo S1 --rede youtube --criterio "stayed mediano >= base + 3, n >= 8" --reverter "stayed < base - 3" \\
      --alcance "cortes de 22/12 a 28/12" --controle antes_depois --leitura 2027-01-04
  python3 kit/mudanca.py ler M-2026-W52-1 --resultado manteve|reverteu|inconclusivo --nota "S1 +4,1 (n=12), ver docs/diretor/semanal/2027-W01.md"
  python3 kit/mudanca.py ler M-2026-W52-1 --adiar --nota "alvo sem dado"    (uma vez, +7 dias; na segunda, fecha inconclusiva)
  python3 kit/mudanca.py listar [--abertas]
  Opções comuns: --raiz <repo> (padrão: este repositório), --agora AAAA-MM-DDTHH:MM (padrão: agora em São Paulo).

Regras (seção 2 e 4.2):
  - por_que precisa de um número e de um caminho de arquivo; critério e reversão precisam de número.
  - data de leitura depois do registro e no máximo 21 dias depois.
  - teto de 3 mudanças novas por semana ISO; a semana vai até segunda 10:17 da semana seguinte (a vigia confere nessa hora).
  - no máximo 2 mudanças com braço de controle abertas ao mesmo tempo (regra do Lucas de 12/12).
  - não abre mudança num sinal que tem leitura vencida: ler antes de mexer de novo.
  - hash de pré-registro (sha256 de hipótese, alvo, critério e reversão): se alguém editar depois, o guardrail reprova e "ler" recusa.
  - a mesma hipótese inconclusiva 2 vezes fecha como sem_efeito e não pode ser reaberta.
Sem modelo de IA: só leitura de arquivo e conta.
"""
import argparse, hashlib, json, os, re, sys, unicodedata
from datetime import date, datetime, timedelta

try:
    from zoneinfo import ZoneInfo
    SP = ZoneInfo("America/Sao_Paulo")
except Exception:  # pragma: no cover
    SP = None

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_PADRAO = os.path.dirname(AQUI)
ARQ = os.path.join("dados", "mudancas.jsonl")
VISAO = os.path.join("docs", "diretor", "MUDANCAS.md")

TIPOS = ("conteudo", "formato", "visual", "roteiro", "distribuicao", "processo", "produto", "remocao")
ALVOS = ("S1", "S2", "S3", "S4", "S5", "S6", "S7", "P1", "P2", "P3", "P4", "P5")
CONTROLES = ("antes_depois", "bracos", "nenhum")
REDES = ("youtube", "instagram", "facebook", "todas")
RESULTADOS = {"manteve": "mantida", "reverteu": "revertida", "inconclusivo": "inconclusiva"}
TETO_SEMANA, MAX_BRACOS, MAX_DIAS_LEITURA = 3, 2, 21
PRAZO_SEMANA = timedelta(hours=10, minutes=17)    # segunda 10:17 ainda conta para a semana anterior
RE_NUM = re.compile(r"\d")
RE_CAMINHO = re.compile(r"[\w.\-]+/[\w.\-/]*\w\.(md|jsonl|json|csv|py|txt|yaml)\b")


def agora_sp():
    n = datetime.now(SP) if SP else datetime.now()
    return n.replace(tzinfo=None)


def _agora(v):
    if v is None:
        return agora_sp()
    return v if isinstance(v, datetime) else datetime.fromisoformat(str(v))


def semana_iso(d):
    a, s, _ = d.isocalendar()
    return f"{a}-W{s:02d}"


def semana_da_mudanca(quando):
    """Semana ISO a que a mudança pertence: o registro de segunda antes de 10:17 conta para a semana anterior."""
    return semana_iso((quando - PRAZO_SEMANA).date())


def _norm(t):
    t = unicodedata.normalize("NFKD", str(t or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^\w ]", " ", t)).strip()


def hash_pre(l):
    txt = "\n".join(str(l.get(k) or "") for k in ("hipotese", "alvo", "criterio", "reverter"))
    return hashlib.sha256(txt.encode("utf-8")).hexdigest()


def integra(l):
    """True se o critério escrito no registro não mudou depois (hash de pré-registro bate)."""
    return l.get("hash_preregistro") == hash_pre(l)


def caminho(raiz):
    return os.path.join(raiz or RAIZ_PADRAO, ARQ)


def carregar(raiz=None):
    p = caminho(raiz)
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def _gravar(raiz, L):
    p = caminho(raiz)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        for l in L:
            f.write(json.dumps(l, ensure_ascii=False) + "\n")
    _visao(raiz, L)


def _visao(raiz, L):
    """docs/diretor/MUDANCAS.md, gerado (nunca editar à mão)."""
    p = os.path.join(raiz or RAIZ_PADRAO, VISAO)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    out = ["# Mudanças registradas (gerado por kit/mudanca.py; não editar à mão)", "",
           "| id | status | alvo | rede | o quê | leitura | resultado |", "|---|---|---|---|---|---|---|"]
    for l in reversed(L):
        cel = lambda v: str(v or "").replace("|", "/").replace("\n", " ")[:90]  # noqa: E731
        out.append(f"| {l['id']} | {l['status']}{'' if integra(l) else ' (HASH QUEBRADO)'} | {l['alvo']} | {l['rede']} | "
                   f"{cel(l['o_que'])} | {l['data_leitura']} | {cel(l.get('nota'))} |")
    open(p, "w", encoding="utf-8").write("\n".join(out) + "\n")


def vencidas(L, hoje):
    """[(mudança, dias de atraso)] das abertas com data de leitura anterior a hoje."""
    out = []
    for l in L:
        if l.get("status") == "aberta":
            d = (hoje - date.fromisoformat(l["data_leitura"])).days
            if d > 0:
                out.append((l, d))
    return out


def registrar(raiz, campos, agora=None):
    """Valida e grava uma mudança nova. Devolve a linha. ValueError com o motivo quando recusa."""
    quando = _agora(agora)
    c = {k: (v.strip() if isinstance(v, str) else v) for k, v in campos.items()}
    falta = [k for k in ("tipo", "o_que", "por_que", "hipotese", "alvo", "rede", "criterio", "reverter", "alcance", "controle", "data_leitura") if not c.get(k)]
    if falta:
        raise ValueError("faltam campos: " + ", ".join(falta))
    if c["tipo"] not in TIPOS:
        raise ValueError(f"tipo deve ser um de {TIPOS}")
    if c["alvo"] not in ALVOS:
        raise ValueError(f"alvo deve ser um dos sinais {ALVOS}")
    if c["rede"] not in REDES:
        raise ValueError(f"rede deve ser uma de {REDES}")
    if c["controle"] not in CONTROLES:
        raise ValueError(f"controle deve ser um de {CONTROLES}")
    if not RE_NUM.search(c["por_que"]):
        raise ValueError("por_que precisa citar um número do dado de origem ('achei melhor' não passa)")
    if not RE_CAMINHO.search(c["por_que"]):
        raise ValueError("por_que precisa citar o caminho de um arquivo (ex.: docs/diretor/semanal/2026-W51.md)")
    for k in ("criterio", "reverter"):
        if not RE_NUM.search(c[k]):
            raise ValueError(f"{k} precisa ser numérico (ex.: 'stayed mediano >= base + 3, n >= 8')")
    try:
        leitura = date.fromisoformat(c["data_leitura"])
    except ValueError:
        raise ValueError("data_leitura no formato AAAA-MM-DD")
    if not quando.date() < leitura <= quando.date() + timedelta(days=MAX_DIAS_LEITURA):
        raise ValueError(f"data_leitura deve ficar entre amanhã e {MAX_DIAS_LEITURA} dias depois do registro")
    L = carregar(raiz)
    semana = semana_da_mudanca(quando)
    if sum(1 for l in L if l["semana"] == semana) >= TETO_SEMANA:
        raise ValueError(f"teto de {TETO_SEMANA} mudanças novas por semana atingido em {semana}: mais que isso ninguém sabe o que causou o quê")
    if c["controle"] == "bracos" and sum(1 for l in L if l["status"] == "aberta" and l.get("controle") == "bracos") >= MAX_BRACOS:
        raise ValueError(f"já há {MAX_BRACOS} mudanças com braço de controle abertas (regra do Lucas de 12/12)")
    venc = [l["id"] for l, _ in vencidas(L, quando.date()) if l["alvo"] == c["alvo"]]
    if venc:
        raise ValueError(f"o sinal {c['alvo']} tem leitura vencida ({', '.join(venc)}): ler antes de mexer de novo")
    h = _norm(c["hipotese"])
    if any(_norm(l["hipotese"]) == h and l["status"] == "sem_efeito" for l in L):
        raise ValueError("esta hipótese já fechou como sem efeito detectável (inconclusiva 2 vezes) e não pode ser reaberta")
    n = 1 + sum(1 for l in L if l["semana"] == semana)
    while any(l["id"] == f"M-{semana}-{n}" for l in L):
        n += 1
    linha = {"id": f"M-{semana}-{n}", "semana": semana, "registrada_em": quando.isoformat(timespec="minutes")}
    for k in ("tipo", "o_que", "por_que", "hipotese", "alvo", "rede", "criterio", "reverter", "alcance", "controle", "data_leitura"):
        linha[k] = c[k]
    linha.update({"indicio": c["controle"] == "nenhum", "hash_preregistro": None, "status": "aberta",
                  "resultado": None, "nota": None, "lida_em": None, "adiada": False})
    linha["hash_preregistro"] = hash_pre(linha)
    L.append(linha)
    _gravar(raiz, L)
    return linha


def ler(raiz, mid, resultado=None, nota="", agora=None, adiar=False):
    """Registra a leitura. resultado: manteve | reverteu | inconclusivo. adiar=True empurra 7 dias uma vez (alvo sem dado)."""
    quando = _agora(agora)
    L = carregar(raiz)
    alvo = next((l for l in L if l["id"] == mid), None)
    if alvo is None:
        raise ValueError(f"mudança {mid} não existe")
    if alvo["status"] != "aberta":
        raise ValueError(f"mudança {mid} já foi lida ({alvo['status']})")
    if not integra(alvo):
        raise ValueError(f"o critério de {mid} foi editado depois do registro (hash não bate): leitura recusada, o guardrail reprova o processo")
    if not nota or not RE_NUM.search(nota):
        raise ValueError("a nota da leitura precisa do número lido (ex.: 'S1 +4,1, n=12')")
    if adiar and not alvo.get("adiada"):
        alvo["data_leitura"] = (date.fromisoformat(alvo["data_leitura"]) + timedelta(days=7)).isoformat()
        alvo["adiada"] = True
        alvo["nota"] = nota
        _gravar(raiz, L)
        return alvo
    if adiar:
        resultado = "inconclusivo"
        nota = nota + " (segunda vez sem dado: fecha inconclusiva)"
    if resultado not in RESULTADOS:
        raise ValueError(f"resultado deve ser um de {tuple(RESULTADOS)}")
    status = RESULTADOS[resultado]
    if status == "inconclusiva":
        h = _norm(alvo["hipotese"])
        if any(l is not alvo and _norm(l["hipotese"]) == h and l["status"] in ("inconclusiva", "sem_efeito") for l in L):
            status = "sem_efeito"
    alvo.update({"status": status, "resultado": resultado, "nota": nota, "lida_em": quando.isoformat(timespec="minutes")})
    _gravar(raiz, L)
    return alvo


def listar(raiz=None, abertas=False, agora=None):
    hoje = _agora(agora).date()
    linhas = []
    for l in carregar(raiz):
        if abertas and l["status"] != "aberta":
            continue
        atraso = (hoje - date.fromisoformat(l["data_leitura"])).days if l["status"] == "aberta" else 0
        marca = (" VENCIDA há %d dia(s)" % atraso if atraso > 0 else "") + ("" if integra(l) else " HASH QUEBRADO")
        linhas.append(f"{l['id']}  {l['status']:<12} {l['alvo']:<3} {l['rede']:<9} leitura {l['data_leitura']}{marca}  {l['o_que'][:70]}")
    return linhas


def main(argv=None):
    ap = argparse.ArgumentParser(description="Registro de mudanças do PipoPop (R56).")
    ap.add_argument("--raiz", default=RAIZ_PADRAO)
    ap.add_argument("--agora")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("registrar", aliases=["add"])
    for k in ("tipo", "o-que", "por-que", "hipotese", "alvo", "rede", "criterio", "reverter", "alcance", "controle", "leitura"):
        r.add_argument("--" + k, required=k not in ("rede", "controle", "alcance"))
    r.add_argument("--raiz", dest="raiz2")
    r.add_argument("--agora", dest="agora2")
    le = sub.add_parser("ler")
    le.add_argument("id")
    le.add_argument("--resultado", choices=tuple(RESULTADOS))
    le.add_argument("--nota", default="")
    le.add_argument("--adiar", action="store_true")
    le.add_argument("--raiz", dest="raiz2")
    le.add_argument("--agora", dest="agora2")
    li = sub.add_parser("listar", aliases=["lista"])
    li.add_argument("--abertas", action="store_true")
    li.add_argument("--raiz", dest="raiz2")
    li.add_argument("--agora", dest="agora2")
    a = ap.parse_args(argv)
    raiz = a.raiz2 or a.raiz
    agora = a.agora2 or a.agora
    try:
        if a.cmd in ("registrar", "add"):
            l = registrar(raiz, {"tipo": a.tipo, "o_que": a.o_que, "por_que": a.por_que, "hipotese": a.hipotese, "alvo": a.alvo,
                                 "rede": a.rede or "todas", "criterio": a.criterio, "reverter": a.reverter,
                                 "alcance": a.alcance or "a semana", "controle": a.controle or "antes_depois", "data_leitura": a.leitura}, agora)
            print(f"registrada {l['id']} ({l['semana']}), leitura em {l['data_leitura']}, hash {l['hash_preregistro'][:12]}")
        elif a.cmd == "ler":
            l = ler(raiz, a.id, a.resultado, a.nota, agora, a.adiar)
            print(f"{l['id']}: {l['status']}" + (f", leitura adiada para {l['data_leitura']}" if l["status"] == "aberta" else ""))
        else:
            print("\n".join(listar(raiz, a.abertas, agora)) or "nenhuma mudança registrada")
    except ValueError as e:
        print(f"RECUSADO: {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
