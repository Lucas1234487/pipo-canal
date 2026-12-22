#!/usr/bin/env python3
"""Guardrail SEMANAL do PipoPop (pedido do Lucas, 19/12/2026): "guardrail que rode toda semana, guardrail.py mesmo, que valide se a
gente está melhorando ou não... é na mudança que vem a melhoria". Regras R54 a R57. Especificação: ecossistema/44_guardrail_semanal.md.

NÃO confundir com kit/guardrails.py (com s): aquele é o portão POR VÍDEO, antes de agendar. Este olha a SEMANA inteira, depois do fato.

Uso:
  python3 kit/guardrail.py [semana] [--semana 2026-W52] [--agora 2026-12-27T21:47] [--fila <pasta>] [--inicio-formato 2026-12-21]
                           [--rede-principal youtube] [--sem-escrever] [--json] [--so-processo] [--raiz <repo>]
  python3 kit/guardrail.py mudanca registrar|ler|listar ...     (atalho para kit/mudanca.py)

Julga duas coisas separadas, sem nota única:
  PROCESSO da semana W (APROVADO/REPROVADO): mudança nova registrada (P2), leituras em dia (P3), critério sem edição (hash),
           mais as regras de calendário conferíveis (P1), foco de tema (P4) e checklist de qualidade (P5).
  RESULTADO da coorte W-1 (vídeos com 7 dias): sinais S1 a S6 por rede (taxas, nunca totais) contra a mediana ou a taxa somada das
           4 coortes anteriores. MELHOROU / IGUAL / PIOROU / SEM DADO; nas 4 primeiras semanas do formato novo, BASE EM FORMACAO.
Níveis: N0 verde, N1 aviso, N2 plano de ação, N3 trava (só novidades), N4 chamar o Lucas.
Saída: 0 verde ou aviso; 1 plano (N2); 2 trava (N3); 3 chamar o Lucas (N4); 4 erro do próprio script (nunca vira verde).
Escreve: docs/diretor/semanal/AAAA-Www.md, uma linha em dados/guardrail_historico.jsonl e dados/trava_semanal.json quando N3.
Sem modelo de IA: só leitura de arquivo e conta. Roda em segundos e não gasta o limite do plano.
"""
import argparse, glob, csv, json, math, os, random, re, statistics as st, sys
from collections import Counter
from datetime import date, datetime, timedelta

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_PADRAO = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import mudanca  # noqa: E402

try:
    from zoneinfo import ZoneInfo
    SP = ZoneInfo("America/Sao_Paulo")
except Exception:  # pragma: no cover
    SP = None

# ------------------------------------------------------------------------------------------------ configuração (44, seções 1 e 3)
# id: (tipo, mínimo que importa, n mínimo, quem entra). pct_video: porcentagem por vídeo (bootstrap da mediana); taxa: eventos por exposição (Poisson).
SINAIS = {
    "S1": ("pct_video", 3.0, 8, "short"),     # gancho: YT stayed; IG/FB 100 - pulou nos 3 s
    "S2": ("pct_video", 3.0, 8, "short"),     # retenção: % médio visto
    "S3": ("taxa", 1.25, 10, "short"),        # ressonância: (compartilhamentos + salvamentos) por alcance
    "S4": ("taxa", 1.25, 10, "short"),        # conversão: seguidores ganhos por views
    "S5": ("taxa", 1.25, 10, "longo"),        # ponte short para longo: views do longo vindas de Shorts / views dos cortes
    "S6": ("pct_video", 0.5, 3, "longo"),     # profundidade: minutos assistidos por view do longo
    "S2L": ("pct_video", 5.0, 8, "longo"),    # retenção do longo (% médio visto), janela de 4 semanas
}
NOMES = {"S1": "gancho", "S2": "retenção", "S3": "ressonância", "S4": "conversão", "S5": "ponte short-longo", "S6": "profundidade do longo",
         "S2L": "retenção do longo"}
GUARDAS = ("S1", "S3")
REDES = ("youtube", "instagram", "facebook")
PRINCIPAL = "youtube"
SEMENTE, REAMOSTRAS, BASE_SEMANAS = 20261219, 2000, 4
INICIO_FORMATO = "2026-12-21"        # 1ª segunda do formato novo (configurável por --inicio-formato)
SEMANAS_FORMACAO = 4
FIM_IDIOMA = "2027-01-01"            # até o E-IDIOMA fechar, o YouTube é lido por idioma
JANELA = "7d"                        # só janela de 7 dias entra no veredito; "parcial_*", 24h e 72h ficam fora

# Calendário do formato novo (decisões do Lucas de 19/12)
DIA_SEM = ("seg", "ter", "qua", "qui", "sex", "sáb", "dom")
LONGO_DIAS = {2: "dark", 4: "animacao", 5: "3d", 6: "curta"}
ESTILO_ALIAS = {"dark": "dark", "animacao": "animacao", "animação": "animacao", "2d": "animacao", "2d_serio": "animacao",
                "3d": "3d", "curta": "curta"}
EXTRA_DIAS = (0, 1, 3)               # seg, ter, qui: short extra em loop
CORTES_DIA, CORTES_SEMANA = 2, 20
PRAZO_CORTE = {"alta": 3, "normal": 6}   # 22/12: igual ao kit/cortes.py PRAZO (normal até +6; era 7)
DURACAO_LONGO = (480.0, 630.0)       # 8:00 a 10:30 (19/12); a curta pode ser menor
CHECKLIST = ("simetria", "proporcao", "alinhamento", "progressao_cenas", "progressao_temas")
PAGAS = ("elevenlabs", "midjourney", "runway", "pika", "heygen", "synthesia", "sora", "kling", "suno pro", "canva pro", "epidemic")
CAMPOS_NOVOS = ("estilo_longo", "rotatividade", "pesquisa_tendencia", "checklist_qualidade", "fio_semana", "liga_com", "origem",
                "longo_pai", "loop", "cena_final", "link_longo", "data_roteiro", "ferramentas", "novidade",
                "métricas views_vindas_de_shorts/views_cortes (S5)", "stayed_pct/pct_visto/seguidores_ganhos de 7 dias")
NAO_CONFERIDO = ("R24 corte casa com o trecho do longo (precisa dos mp4 e do ffmpeg)", "R13 miniatura antes do render",
                 "R10 conhecimento com fonte", "R12 pagamento do gancho", "R32 cena final cita produto (loja ainda não existe)",
                 "R36-R37 arco da Pipo", "R41-R52 loja e estampas (loja ainda não existe)")


# ------------------------------------------------------------------------------------------------ datas
def agora_sp():
    n = datetime.now(SP) if SP else datetime.now()
    return n.replace(tzinfo=None)


def semana_iso(d):
    a, s, _ = d.isocalendar()
    return f"{a}-W{s:02d}"


def segunda(w):
    a, s = w.split("-W")
    return date.fromisocalendar(int(a), int(s), 1)


def desloca(w, k):
    return semana_iso(segunda(w) + timedelta(days=7 * k))


def data_local(iso):
    """Data no fuso de São Paulo de um horário ISO (aceita Z e offset) ou de uma data pura."""
    if not iso:
        return None
    s = str(iso).strip().replace("Z", "+00:00")
    try:
        dt = datetime.fromisoformat(s)
    except ValueError:
        try:
            return date.fromisoformat(s[:10])
        except ValueError:
            return None
    if dt.tzinfo is not None and SP:
        dt = dt.astimezone(SP)
    return dt.date()


# ------------------------------------------------------------------------------------------------ leitura (erro de leitura sobe: saída 4)
def _jsonl(p):
    if not os.path.exists(p):
        return []
    out = []
    for i, l in enumerate(open(p, encoding="utf-8"), 1):
        if l.strip():
            try:
                out.append(json.loads(l))
            except json.JSONDecodeError as e:
                raise RuntimeError(f"{os.path.relpath(p)} linha {i} ilegível: {e}")
    return out


def carregar(raiz, fila=None):
    """Junta o que o repositório tem: posts, métricas, vídeos, cortes, mudanças, histórico, metas da fila e CSVs do Studio."""
    d = os.path.join(raiz, "dados")
    ctx = {"raiz": raiz, "fila": fila or os.path.join(raiz, "fila"),
           "posts": _jsonl(os.path.join(d, "posts.jsonl")), "metricas": _jsonl(os.path.join(d, "metricas.jsonl")),
           "videos": {v["video"]: v for v in _jsonl(os.path.join(d, "videos.jsonl")) if v.get("video")},
           "cortes": _jsonl(os.path.join(d, "cortes.jsonl")), "mudancas": _jsonl(os.path.join(d, "mudancas.jsonl")),
           "hist": _jsonl(os.path.join(d, "guardrail_historico.jsonl")), "_metas": {}, "studio": {}}
    ctx["fila_existe"] = os.path.isdir(ctx["fila"])
    # métricas de 7 dias por (vídeo, rede); a última medição vence
    m7 = {}
    for m in ctx["metricas"]:
        if m.get("janela") == JANELA:
            m7[(m.get("video"), m.get("rede"))] = m.get("metricas") or {}
    ctx["m7"] = m7
    # CSV do Studio (plano B do S1 no YouTube): só linhas ligadas a um vídeo por pasta_ou_ep; o arquivo mais novo vence
    for p in sorted(glob.glob(os.path.join(d, "yt_retencao_*.csv"))):
        for l in csv.DictReader(open(p, encoding="utf-8")):
            v = (l.get("pasta_ou_ep") or "").strip()
            if v and l.get("stayed_pct"):
                ctx["studio"][v] = float(str(l["stayed_pct"]).replace(",", "."))
    # data de publicação por (vídeo, rede): a primeira
    pub = {}
    for p in ctx["posts"]:
        dl = data_local(p.get("publicado"))
        if dl and p.get("video") and p.get("rede"):
            k = (p["video"], p["rede"])
            pub[k] = min(pub.get(k, dl), dl)
    ctx["pub"] = pub
    return ctx


def meta(ctx, video):
    """meta.json da fila sobreposto à linha de videos.jsonl (o que existir)."""
    if video not in ctx["_metas"]:
        m = dict(ctx["videos"].get(video) or {})
        p = os.path.join(ctx["fila"], video, "meta.json")
        if os.path.exists(p):
            try:
                m.update(json.load(open(p, encoding="utf-8")))
            except json.JSONDecodeError as e:
                raise RuntimeError(f"{p} ilegível: {e}")
        ctx["_metas"][video] = m
    return ctx["_metas"][video]


def tipo_video(ctx, video):
    """longo | corte | extra | short (short = formato antigo ou origem não declarada)."""
    m = meta(ctx, video)
    if m.get("formato") == "longo" or re.search(r"_L[A-Z]{0,2}$", video):
        return "longo"
    if m.get("origem") == "corte" or m.get("longo_pai") or re.search(r"_K\d+$", video):
        return "corte"
    if m.get("origem") == "extra":
        return "extra"
    return "short"


def publicacao(ctx, video, rede=None):
    if rede:
        return ctx["pub"].get((video, rede))
    ds = [d for (v, _), d in ctx["pub"].items() if v == video]
    return min(ds) if ds else None


def publicados(ctx, ini, fim, rede=None):
    """Vídeos publicados entre ini e fim (datas, inclusivo), na rede ou em qualquer uma."""
    out = set()
    for (v, r), d in ctx["pub"].items():
        if (rede is None or r == rede) and ini <= d <= fim:
            out.add(v)
    return sorted(out)


# ------------------------------------------------------------------------------------------------ sinais
def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _pct(ctx, video, sinal, rede):
    m = ctx["m7"].get((video, rede))
    if sinal == "S1":
        if m is not None:
            for k in ("stayed_pct", "nao_pulou_3s_pct", "visualizado_pct"):
                if _num(m.get(k)) is not None:
                    return _num(m[k])
            for k in ("pulou_3s_pct", "skip_3s_pct"):
                if _num(m.get(k)) is not None:
                    return 100.0 - _num(m[k])
        if rede == "youtube" and video in ctx["studio"]:
            return ctx["studio"][video]
        return None
    if m is None:
        return None
    if sinal in ("S2", "S2L"):
        for k in ("pct_visto", "retencao_media_pct"):
            if _num(m.get(k)) is not None:
                return _num(m[k])
        return None
    if sinal == "S6":
        if _num(m.get("min_por_view")) is not None:
            return _num(m["min_por_view"])
        return _num(m.get("duracao_media_s")) / 60.0 if _num(m.get("duracao_media_s")) is not None else None
    return None


TAXA = {  # sinal: (eventos, exposição) por rede; o vídeo só entra se tiver TODAS as chaves (nunca imputar)
    "S3": {"youtube": (("compartilhamentos",), "views"), "_": (("compartilhamentos", "salvamentos"), "alcance")},
    "S4": {"_": (("seguidores_ganhos",), "views")},
    "S5": {"_": (("views_vindas_de_shorts",), "views_cortes")},
}


def valores(ctx, videos, sinal, rede):
    """pct_video: lista de valores por vídeo. taxa: (eventos, exposição) somados. Só janela de 7 dias."""
    if SINAIS[sinal][0] == "pct_video":
        return [v for v in (_pct(ctx, x, sinal, rede) for x in videos) if v is not None]
    ev, ex = TAXA[sinal].get(rede) or TAXA[sinal]["_"]
    e = x = 0
    for v in videos:
        m = ctx["m7"].get((v, rede))
        if not m or any(_num(m.get(k)) is None for k in ev) or not _num(m.get(ex)):
            continue
        e += sum(_num(m[k]) for k in ev)
        x += _num(m[ex])
    return (int(e) if float(e).is_integer() else e, int(x) if float(x).is_integer() else x)


def bootstrap_mediana(a, b, semente=SEMENTE, n=REAMOSTRAS):
    """Diferença das medianas (a - b) e intervalo de 95% por bootstrap com semente fixa (reprodutível)."""
    rng = random.Random(semente)
    difs = sorted(st.median(rng.choices(a, k=len(a))) - st.median(rng.choices(b, k=len(b))) for _ in range(n))
    return round(st.median(a) - st.median(b), 2), round(difs[int(0.025 * n)], 2), round(difs[int(0.975 * n) - 1], 2)


def razao_poisson(e1, x1, e0, x0):
    r = (e1 / x1) / (e0 / x0)
    se = math.sqrt(1 / e1 + 1 / e0)
    return round(r, 3), round(r * math.exp(-1.96 * se), 3), round(r * math.exp(1.96 * se), 3)


def veredito(sinal, atual, base):
    """('MELHOROU'|'IGUAL'|'PIOROU'|'SEM_DADO', (estimativa, ic_baixo, ic_alto) ou None). Sem dado nunca vira piorou."""
    tipo, minimo, n_min, _ = SINAIS[sinal]
    if tipo == "pct_video":
        if len(atual) < n_min or len(base) < n_min:
            return "SEM_DADO", None
        d, lo, hi = bootstrap_mediana(list(atual), list(base))
        if lo > 0 and d >= minimo:
            return "MELHOROU", (d, lo, hi)
        if hi < 0 and d <= -minimo:
            return "PIOROU", (d, lo, hi)
        return "IGUAL", (d, lo, hi)
    (e1, x1), (e0, x0) = atual, base
    if not x1 or not x0 or not e1 or not e0 or e1 + e0 < n_min:
        return "SEM_DADO", None
    r, lo, hi = razao_poisson(e1, x1, e0, x0)
    if lo > 1 and r >= minimo:
        return "MELHOROU", (r, lo, hi)
    if hi < 1 and r <= 1 / minimo:
        return "PIOROU", (r, lo, hi)
    return "IGUAL", (r, lo, hi)


def _era(w, inicio):
    return "nova" if segunda(w) >= inicio else "antiga"


def _videos_semana(ctx, w, rede, quem, idioma=None):
    ini = segunda(w)
    out = []
    for v in publicados(ctx, ini, ini + timedelta(days=6), rede):
        t = tipo_video(ctx, v)
        if (quem == "longo") != (t == "longo"):
            continue
        if idioma and (meta(ctx, v).get("lang_audio") or "pt") != idioma:
            continue
        out.append(v)
    return out


def julgar_resultado(ctx, w_res, inicio):
    """Vereditos por grupo (rede, e YouTube por idioma até o E-IDIOMA fechar) e sinal, para a coorte w_res."""
    era = _era(w_res, inicio)
    formacao = era == "nova" and segunda(w_res) < inicio + timedelta(days=7 * SEMANAS_FORMACAO)
    base_ws = [desloca(w_res, -k) for k in range(1, BASE_SEMANAS + 1)]
    base_ws = [w for w in base_ws if _era(w, inicio) == era]
    grupos, lacunas = {}, []
    for rede in REDES:
        idiomas = [None]
        if rede == "youtube" and segunda(w_res) < date.fromisoformat(FIM_IDIOMA):
            idiomas = ["pt", "en"]
        for idi in idiomas:
            g = rede if idi is None else f"{rede}_{idi}"
            grupos[g] = {}
            for s, (tipo, _, n_min, quem) in SINAIS.items():
                if quem == "longo":
                    continue
                atual_v = _videos_semana(ctx, w_res, rede, "short", idi)
                base_v = [v for w in base_ws for v in _videos_semana(ctx, w, rede, "short", idi)]
                a, b = valores(ctx, atual_v, s, rede), valores(ctx, base_v, s, rede)
                v, est = veredito(s, a, b)
                n_a = len(a) if tipo == "pct_video" else a[0]
                n_b = len(b) if tipo == "pct_video" else b[0]
                if formacao and v != "SEM_DADO":
                    v = "EM_FORMACAO"
                grupos[g][s] = {"veredito": v, "est": est, "n": n_a, "n_base": n_b, "videos": len(atual_v)}
                if v == "SEM_DADO":
                    lacunas.append(f"{g} {s}: {_motivo_sem_dado(s, tipo, n_a, n_b, n_min, len(atual_v))}")
    # longos: janela de 4 semanas (16 longos) contra as 4 anteriores; o longo da semana aparece só como posição
    janela = [desloca(w_res, -k) for k in range(0, 4)]
    antes = [desloca(w_res, -k) for k in range(4, 8)]
    antes = [w for w in antes if _era(w, inicio) == era]
    g = "youtube_longo"
    grupos[g] = {}
    for s in ("S2L", "S5", "S6"):
        tipo, _, n_min, _ = SINAIS[s]
        av = [v for w in janela for v in _videos_semana(ctx, w, "youtube", "longo")]
        bv = [v for w in antes for v in _videos_semana(ctx, w, "youtube", "longo")]
        a, b = valores(ctx, av, s, "youtube"), valores(ctx, bv, s, "youtube")
        v, est = veredito(s, a, b)
        n_a = len(a) if tipo == "pct_video" else a[0]
        n_b = len(b) if tipo == "pct_video" else b[0]
        if formacao and v != "SEM_DADO":
            v = "EM_FORMACAO"
        grupos[g][s] = {"veredito": v, "est": est, "n": n_a, "n_base": n_b, "videos": len(av)}
        if v == "SEM_DADO":
            lacunas.append(f"{g} {s}: {_motivo_sem_dado(s, tipo, n_a, n_b, n_min, len(av))}")
    posicoes = []
    for v in _videos_semana(ctx, w_res, "youtube", "longo"):
        val = _pct(ctx, v, "S6", "youtube")
        ref = sorted(valores(ctx, [x for w in antes for x in _videos_semana(ctx, w, "youtube", "longo")], "S6", "youtube"))
        if val is None or len(ref) < 4:
            posicoes.append(f"{v}: sem dado ou sem longos anteriores suficientes")
            continue
        q = st.quantiles(ref, n=4)
        pos = "acima do 75º percentil" if val > q[2] else "abaixo do 25º percentil" if val < q[0] else "no meio"
        posicoes.append(f"{v}: {val:.2f} min por view, {pos} dos anteriores")
    return {"semana": w_res, "era": era, "formacao": formacao, "base_semanas": base_ws, "grupos": grupos, "lacunas": lacunas, "posicoes_longo": posicoes}


def _motivo_sem_dado(s, tipo, n_a, n_b, n_min, n_videos):
    if n_videos == 0:
        return "nenhum vídeo publicado nesta rede na coorte"
    unid = "vídeos com o dado de 7 dias" if tipo == "pct_video" else "eventos"
    falta = {"S1": "stayed_pct (YT) ou pulou_3s_pct (IG/FB)", "S2": "pct_visto", "S3": "compartilhamentos, salvamentos e alcance",
             "S4": "seguidores_ganhos", "S5": "views_vindas_de_shorts e views_cortes", "S6": "duracao_media_s do longo",
             "S2L": "pct_visto do longo"}[s]
    return f"{n_a} {unid} na coorte e {n_b} na base (mínimo {n_min}); campo: {falta}"


# ------------------------------------------------------------------------------------------------ regras conferíveis (seção 3.1)
def _campo(ctx, v, k):
    x = meta(ctx, v).get(k)
    return x if x not in (None, "", [], {}) else None


def regras(ctx, w, agora, inicio):
    """Itens (STATUS, regra, mensagem, dura). STATUS: OK, FALHA, AVISO, SEM_DADO, NA. Só valem no formato novo."""
    itens = []
    add = lambda s, r, m, dura=True: itens.append((s, r, m, dura))  # noqa: E731
    seg = segunda(w)
    if seg < inicio:
        add("NA", "calendário", f"regras do formato novo valem a partir de {inicio.isoformat()} (semana {w} é do formato antigo)", False)
        return itens
    hoje = agora.date()
    dias = [seg + timedelta(days=k) for k in range(7) if seg + timedelta(days=k) <= hoje]
    semana_v = publicados(ctx, seg, seg + timedelta(days=6))
    longos = [v for v in semana_v if tipo_video(ctx, v) == "longo"]
    cortes = [v for v in semana_v if tipo_video(ctx, v) == "corte"]
    extras = [v for v in semana_v if tipo_video(ctx, v) == "extra"]
    soltos = [v for v in semana_v if tipo_video(ctx, v) == "short"]

    # R18: 4 longos em qua, sex, sáb e dom
    dias_longo = {}
    for v in longos:
        d = publicacao(ctx, v, "youtube") or publicacao(ctx, v)
        dias_longo.setdefault(d.weekday(), []).append(v)
    esperados = [k for k in LONGO_DIAS if seg + timedelta(days=k) <= hoje]
    faltam = [DIA_SEM[k] for k in esperados if k not in dias_longo]
    fora = [f"{DIA_SEM[k]} ({', '.join(vs)})" for k, vs in dias_longo.items() if k not in LONGO_DIAS]
    if faltam or fora:
        add("FALHA", "R18", "longo faltando em " + (", ".join(faltam) or "nenhum dia") + ("; longo fora do dia: " + "; ".join(fora) if fora else ""))
    else:
        add("OK", "R18", f"{len(longos)} longo(s) nos dias certos")

    # R19-R21 + curta: os 4 estilos cobertos (qua dark, sex animação, sáb 3D, dom curta)
    estilos = {v: ESTILO_ALIAS.get(str(_campo(ctx, v, "estilo_longo") or "").lower()) for v in longos}
    sem = [v for v, e in estilos.items() if e is None]
    if sem:
        add("SEM_DADO", "R19-R21", "estilo_longo ausente em " + ", ".join(sem))
    elif len(esperados) == 4:
        falt = sorted(set(LONGO_DIAS.values()) - set(estilos.values()))
        add("FALHA" if falt else "OK", "R19-R21", ("estilos faltando: " + ", ".join(falt)) if falt else "dark, animação, 3D e curta cobertos")
    trocado = [f"{v} é {estilos[v]} no dia de {LONGO_DIAS.get(publicacao(ctx, v).weekday())}" for v in longos
               if estilos.get(v) and LONGO_DIAS.get(publicacao(ctx, v).weekday()) not in (None, estilos[v])]
    if trocado:
        add("AVISO", "R19-R21 dia", "; ".join(trocado), False)

    # duração 8:00 a 10:30 (a curta pode ser menor)
    for v in longos:
        dur = _num(meta(ctx, v).get("duracao_s"))
        if dur is not None and estilos.get(v) != "curta" and not DURACAO_LONGO[0] <= dur <= DURACAO_LONGO[1]:
            add("AVISO", "duração", f"{v} tem {dur:.0f} s (alvo 480 a 630)", False)

    # R26: todo dia pelo menos 2 cortes por rede; 20 cortes na semana
    falhas26 = []
    for d in dias:
        for rede in REDES:
            n = sum(1 for v in cortes if ctx["pub"].get((v, rede)) == d)
            if n < CORTES_DIA:
                falhas26.append((d, rede, n))
    for d, rede, n in falhas26:
        add("FALHA", "R26", f"{d.isoformat()} ({DIA_SEM[d.weekday()]}) {rede}: {n} corte(s), piso {CORTES_DIA}")
    if not falhas26:
        add("OK", "R26", f"piso de {CORTES_DIA} cortes por dia cumprido nas 3 redes")
    if len(dias) == 7 and len(cortes) < CORTES_SEMANA:
        add("AVISO", "cortes/semana", f"{len(cortes)} cortes na semana, meta {CORTES_SEMANA}", False)

    # R33: seg, ter e qui têm short extra (em pelo menos uma rede; aviso nas redes que ficaram sem)
    for k in EXTRA_DIAS:
        d = seg + timedelta(days=k)
        if d > hoje:
            continue
        ex = [v for v in extras if publicacao(ctx, v) == d]
        sem_origem = [v for v in soltos if publicacao(ctx, v) == d]
        if not ex:
            add("SEM_DADO" if sem_origem else "FALHA", "R33", f"{d.isoformat()} ({DIA_SEM[k]}): " +
                ("vídeos sem o campo origem: " + ", ".join(sem_origem) if sem_origem else "nenhum short extra"))
            continue
        sem_rede = [r for r in REDES if not any(ctx["pub"].get((v, r)) == d for v in ex)]
        if sem_rede:
            add("AVISO", "R33 rede", f"{d.isoformat()}: extra não saiu em {', '.join(sem_rede)}", False)
    if not any(i[1] == "R33" for i in itens) and any(seg + timedelta(days=k) <= hoje for k in EXTRA_DIAS):
        add("OK", "R33", "short extra em seg, ter e qui")

    # R27/R28: prazo de corte (alta 3 dias, normal 6) contado até o último corte; longos da semana passada e desta
    pais = {}
    for c in ctx["cortes"]:
        if c.get("longo") and c.get("corte"):
            pais.setdefault(c["longo"], set()).add(c["corte"])
    for v in {x for (x, _) in ctx["pub"]}:
        lp = meta(ctx, v).get("longo_pai")
        if lp:
            pais.setdefault(lp, set()).add(v)
    for lg in publicados(ctx, seg - timedelta(days=7), seg + timedelta(days=6)):
        if tipo_video(ctx, lg) != "longo":
            continue
        rot = str(_campo(ctx, lg, "rotatividade") or "").lower()
        d0 = publicacao(ctx, lg, "youtube") or publicacao(ctx, lg)
        if rot not in PRAZO_CORTE:
            add("SEM_DADO", "R27-R28", f"{lg} sem o campo rotatividade (alta ou normal)")
            continue
        prazo = PRAZO_CORTE[rot]
        datas = sorted(d for d in (publicacao(ctx, c) for c in pais.get(lg, ())) if d)
        atraso = [d for d in datas if (d - d0).days > prazo]
        if atraso:
            add("FALHA", "R27-R28", f"{lg} ({rot}, {prazo} dias): corte no {(atraso[-1] - d0).days}º dia")
        elif not datas and (hoje - d0).days > prazo:
            add("FALHA", "R27-R28", f"{lg} ({rot}): nenhum corte publicado em {prazo} dias")
        elif (hoje - d0).days > prazo or datas:
            add("OK", "R27-R28", f"{lg} ({rot}): {len(datas)} corte(s), último no {(datas[-1] - d0).days if datas else 0}º dia")

    # R30/R34: extra tem loop
    for v in extras:
        lp = meta(ctx, v).get("loop")
        if lp is None:
            add("SEM_DADO", "R30", f"{v} sem o campo loop")
        elif not lp:
            add("FALHA", "R30", f"{v}: short extra sem loop")
    # R31: corte termina com a cena final da Pipo; R29: link para o longo gravado em cada rede
    for v in cortes:
        cf = meta(ctx, v).get("cena_final")
        if cf is None:
            add("SEM_DADO", "R31", f"{v} sem o campo cena_final")
        elif not (cf.get("presente") if isinstance(cf, dict) else cf):
            add("FALHA", "R31", f"{v} sem a cena final da Pipo")
        ll = meta(ctx, v).get("link_longo")
        redes_v = [r for r in REDES if (v, r) in ctx["pub"]]
        if ll is None:
            add("SEM_DADO", "R29", f"{v} sem o campo link_longo")
        else:
            falt = [r for r in redes_v if not (ll.get(r) if isinstance(ll, dict) else ll)]
            if falt:
                add("FALHA", "R29", f"{v}: link para o longo não gravado em {', '.join(falt)}")

    # R15: pesquisa de tendência datada, até 7 dias antes do roteiro; R09/P5: checklist de 5 itens; R49: liga_com
    fios = []
    for v in longos:
        d_rot = data_local(meta(ctx, v).get("data_roteiro")) or publicacao(ctx, v)
        pt = meta(ctx, v).get("pesquisa_tendencia")
        dp = data_local(pt.get("data")) if isinstance(pt, dict) else None
        if not pt:
            add("SEM_DADO", "R15", f"{v} sem o campo pesquisa_tendencia")
        elif not dp or not (d_rot - timedelta(days=7) <= dp <= d_rot):
            add("FALHA", "R15", f"{v}: pesquisa de tendência {dp} fora da janela de 7 dias antes do roteiro ({d_rot})")
        ck = meta(ctx, v).get("checklist_qualidade")
        if not ck:
            add("SEM_DADO", "R09/P5", f"{v} sem o campo checklist_qualidade")
        else:
            falt = [k for k in CHECKLIST + ("revisor", "data") if not ck.get(k)]
            add("FALHA" if falt else "OK", "R09/P5", f"{v}: " + ("faltam " + ", ".join(falt) if falt else "5 itens avaliados"))
        lc = meta(ctx, v).get("liga_com")
        if lc is None:
            add("SEM_DADO", "R49", f"{v} sem o campo liga_com")
        else:
            conhecidos = set(ctx["videos"]) | {x for (x, _) in ctx["pub"]} | (set(os.listdir(ctx["fila"])) if ctx["fila_existe"] else set())
            ruins = [x for x in (lc if isinstance(lc, list) else [lc]) if x not in conhecidos]
            add("FALHA" if (ruins or not lc) else "OK", "R49", f"{v}: " + ("liga com id inexistente " + ", ".join(ruins) if ruins else "sem ligação" if not lc else "ligado"))
        fios.append(_campo(ctx, v, "fio_semana"))
        ferr = meta(ctx, v).get("ferramentas")
        if ferr is not None:
            pagas = [f for f in ferr if any(p in str(f).lower() for p in PAGAS)]
            if pagas:
                add("FALHA", "gasto zero", f"{v} usa ferramenta paga: {', '.join(pagas)}")
    # P4: pelo menos 3 dos 4 longos no fio da semana
    if longos:
        if any(f is None for f in fios):
            add("SEM_DADO", "P4", "fio_semana ausente em algum longo", False)
        else:
            fio, n = Counter(fios).most_common(1)[0]
            add("OK" if n >= 3 or n == len(longos) else "AVISO", "P4", f"{n} de {len(longos)} longos no fio '{fio}'", False)
    return itens


def p1_pct(itens):
    ok = sum(1 for i in itens if i[3] and i[0] == "OK")
    fa = sum(1 for i in itens if i[3] and i[0] == "FALHA")
    return None if ok + fa == 0 else round(100.0 * ok / (ok + fa), 1)


# ------------------------------------------------------------------------------------------------ processo (P2, P3, hash)
def processo(mudancas, w, agora):
    novas = [l for l in mudancas if l.get("semana") == w]
    venc = [(l["id"], d, l["alvo"]) for l, d in mudanca.vencidas(mudancas, agora.date())]
    quebrado = [l["id"] for l in mudancas if not mudanca.integra(l)]
    motivos = []
    if not novas:
        motivos.append(f"semana {w} sem mudança nova registrada (R56)")
    if any(d > 7 for _, d, _ in venc):
        motivos.append("leitura vencida há mais de 7 dias: " + ", ".join(f"{i} ({d} dias)" for i, d, _ in venc if d > 7))
    if quebrado:
        motivos.append("critério editado depois do registro (hash não bate): " + ", ".join(quebrado))
    return {"veredito": "REPROVADO" if motivos else "APROVADO", "novas": [l["id"] for l in novas], "vencidas": venc,
            "hash_quebrado": quebrado, "motivos": motivos, "excesso": len(novas) > mudanca.TETO_SEMANA}


def alvos_da_semana(mudancas, w):
    """Sinais-alvo das mudanças que vencem ou foram lidas nesta semana: [(sinal, rede)]."""
    fim = segunda(w) + timedelta(days=6)
    out = []
    for l in mudancas:
        lida = data_local(l.get("lida_em"))
        if (l.get("status") == "aberta" and date.fromisoformat(l["data_leitura"]) <= fim) or (lida and segunda(w) <= lida <= fim):
            out.append([l["alvo"], l.get("rede") or "todas", l["id"]])
    return out


def _rede(g):
    return g.split("_")[0]


def resultado_semana(res, alvos, principal=PRINCIPAL):
    if res["formacao"]:
        return "BASE EM FORMACAO"
    G = res["grupos"]
    com_dado = {s for g, sinais in G.items() if _rede(g) == principal for s, x in sinais.items() if x["veredito"] != "SEM_DADO"}
    if len(com_dado) < 3:
        return "SEM DADO"
    redes_guarda = {_rede(g) for g, sinais in G.items() for s, x in sinais.items() if s in GUARDAS and x["veredito"] == "PIOROU"}
    pior_mesma = any(sum(1 for x in sinais.values() if x["veredito"] == "PIOROU") >= 2 for sinais in G.values())
    if len(redes_guarda) >= 2 or pior_mesma:
        return "PIOROU"
    melhorou_alvo = any(x["veredito"] == "MELHOROU" for s, r, *_ in alvos for g, sinais in G.items()
                        if r in ("todas", _rede(g)) for s2, x in sinais.items() if s2 == s or (s == "S2" and s2 == "S2L"))
    if melhorou_alvo and not redes_guarda:
        return "MELHOROU"
    return "IGUAL"


# ------------------------------------------------------------------------------------------------ níveis (seção 4.1)
def _seguidas(hist, atual, k):
    """As k semanas seguidas que terminam na atual (inclusive), ou None se faltar alguma no histórico."""
    por = {h["semana"]: h for h in hist}
    out = [atual]
    for i in range(1, k):
        h = por.get(desloca(atual["semana"], -i))
        if h is None:
            return None
        out.append(h)
    return out


def nivel(hist, atual):
    """(N 0..4, motivos). hist = linhas anteriores de guardrail_historico.jsonl; atual = a linha desta semana (sem nível)."""
    mot = {0: [], 1: [], 2: [], 3: [], 4: []}
    # N4
    s3 = _seguidas(hist, atual, 3)
    if s3 and all(h.get("guarda_piorou") for h in s3):
        mot[4].append("3 semanas seguidas com sinal-guarda PIOROU")
    s4 = _seguidas(hist, atual, 4)
    if s4 and all(h.get("resultado") in ("IGUAL", "PIOROU", "SEM DADO") for h in s4):
        mot[4].append("4 semanas seguidas sem nenhum MELHOROU")
    s2 = _seguidas(hist, atual, 2)
    if s2 and all(h.get("resultado") == "SEM DADO" for h in s2):
        mot[4].append("SEM DADO na rede principal 2 semanas seguidas: sem dado não existe melhoria contínua")
    trava_agora = atual.get("processo") == "REPROVADO"
    # N3
    if trava_agora:
        mot[3].append("processo REPROVADO: " + "; ".join(atual.get("motivos_processo") or []))
    ant = s2[1] if s2 else None
    if ant and ant.get("nivel") == 2 and not atual.get("plano_anterior_existe", True):
        mot[3].append(f"plano de ação de {ant['semana']} (N2) não foi feito")
    if ant:
        rep = sorted(set(ant.get("falhas_duras") or []) & set(atual.get("falhas_duras") or []))
        if rep:
            mot[3].append("mesma regra dura falhou 2 semanas seguidas: " + ", ".join(rep))
    if mot[3]:
        mes = [h for h in hist if h["semana"] in {desloca(atual["semana"], -k) for k in (1, 2, 3)}]
        if any(h.get("trava") or h.get("nivel") == 3 for h in mes):
            mot[4].append("N3 duas vezes no mês")
    # N2
    for s, r, *_ in atual.get("alvos") or []:
        for g, sinais in (atual.get("vereditos") or {}).items():
            if r not in ("todas", _rede(g)) or s not in sinais:
                continue
            prev = ((ant or {}).get("vereditos") or {}).get(g, {}).get(s)
            if sinais[s] in ("IGUAL", "PIOROU") and prev in ("IGUAL", "PIOROU"):
                mot[2].append(f"sinal-alvo {s} em {g} {sinais[s]} 2 semanas seguidas")
    if atual.get("p1_pct") is not None and atual["p1_pct"] < 85:
        mot[2].append(f"P1 (calendário) em {atual['p1_pct']}%, abaixo de 85%")
    if 3 < (atual.get("vencida_max") or 0) <= 7:
        mot[2].append(f"leitura vencida há {atual['vencida_max']} dias")
    if atual.get("p4_aviso") and ant and ant.get("p4_aviso"):
        mot[2].append("P4 (foco de tema) em aviso 2 semanas seguidas")
    # N1
    pioraram = [f"{s} em {g}" for g, sinais in (atual.get("vereditos") or {}).items() for s, v in sinais.items() if v == "PIOROU"]
    if pioraram:
        mot[1].append("piorou: " + ", ".join(pioraram))
    if atual.get("falhas_duras"):
        mot[1].append("regra conferível falhou: " + ", ".join(atual["falhas_duras"]))
    if 0 < (atual.get("vencida_max") or 0) <= 3:
        mot[1].append(f"leitura atrasada {atual['vencida_max']} dia(s)")
    n = max([k for k in mot if mot[k]] or [0])
    return n, [f"N{k}: {m}" for k in sorted(mot, reverse=True) for m in mot[k]]


SAIDA = {0: 0, 1: 0, 2: 1, 3: 2, 4: 3}
NOME_NIVEL = {0: "N0 verde", 1: "N1 aviso", 2: "N2 plano de ação obrigatório", 3: "N3 trava de novidades", 4: "N4 chamar o Lucas"}


# ------------------------------------------------------------------------------------------------ trava (lida pelo portão kit/guardrails.py)
def checa_trava(m, raiz=None):
    """(trava, motivo). Com dados/trava_semanal.json, segura só NOVIDADE (meta.novidade: estilo, série, lugar, produto ou experimento
    novo). Corte, extra e o longo do calendário nunca são travados: a publicação diária não para (R26)."""
    m = m or {}
    p = os.path.join(raiz or RAIZ_PADRAO, "dados", "trava_semanal.json")
    if not os.path.exists(p) or not m.get("novidade"):
        return False, ""
    if m.get("origem") in ("corte", "extra") or m.get("longo_pai"):
        return False, ""      # a grade diária (cortes e extras) nunca para, mesmo marcada como novidade
    try:
        t = json.load(open(p, encoding="utf-8"))
    except Exception:
        t = {}
    return True, (f"trava do guardrail semanal ({t.get('semana', '?')}): {t.get('motivo') or 'pendência do guardrail semanal'}. "
                  f"Registre/leia a mudança com kit/mudanca.py ou publique sem a novidade '{m.get('novidade')}'")


# ------------------------------------------------------------------------------------------------ relatório
def _fmt_est(s, x):
    if not x["est"]:
        return "-"
    e, lo, hi = x["est"]
    if SINAIS[s][0] == "taxa":
        return f"razão {e:.2f} ({lo:.2f} a {hi:.2f})"
    return f"{e:+.1f} ({lo:+.1f} a {hi:+.1f})"


def relatorio_md(r):
    res, pr, itens = r["res"], r["proc"], r["itens"]
    leituras = [f"{i} ({s}, {rd})" for s, rd, i in r["alvos"]] or ["nenhuma"]
    faltas = sorted(set(r["campos_faltando"]))
    out = [f"# Guardrail semanal {r['semana']} (gerado por kit/guardrail.py em {r['gerado_em']}; não editar à mão)", "",
           f"- **Processo: {pr['veredito']}**" + (f" ({'; '.join(pr['motivos'])})" if pr["motivos"] else f" ({len(pr['novas'])} mudança(s) nova(s): {', '.join(pr['novas'])})"),
           f"- **Resultado: {r['resultado']}** (coorte {res['semana']}, base {', '.join(res['base_semanas']) or 'nenhuma'}; rede principal {r['principal']})",
           f"- **Nível: {NOME_NIVEL[r['nivel']]}** (saída {SAIDA[r['nivel']]})",
           f"- Mudanças a ler nesta semana: {', '.join(leituras)}",
           f"- Falta de dado: {len(res['lacunas'])} sinal(is) sem dado; " + (f"fila não encontrada, meta.json não lidos ({r['fila']})" if not r["fila_existe"]
               else f"campos ausentes nos meta.json: {', '.join(faltas) or 'nenhum'}"), ""]
    if r["nivel"] >= 2:
        out += ["## Por que este nível", ""] + [f"- {m}" for m in r["motivos_nivel"] if m[:2] in ("N2", "N3", "N4")] + [""]
    if r["nivel"] == 2:
        out += [f"Plano obrigatório: gravar docs/diretor/semanal/{r['semana']}_plano.md até terça, com causa provável (com número), 1 a 3 mudanças e quem faz.", ""]
    out += ["## Sinais de resultado (taxas; sem dado nunca vira zero)", "", "| grupo | sinal | veredito | diferença ou razão (IC 95%) | n coorte | n base |", "|---|---|---|---|---|---|"]
    for g, sinais in res["grupos"].items():
        for s, x in sinais.items():
            out.append(f"| {g} | {s} {NOMES[s]} | {x['veredito']} | {_fmt_est(s, x)} | {x['n']} | {x['n_base']} |")
    if res["formacao"]:
        out += ["", "Base em formação: as 4 primeiras semanas do formato novo só coletam; os números aparecem sem veredito."]
    if res["posicoes_longo"]:
        out += ["", "Longos da coorte (posição, sem veredito): " + "; ".join(res["posicoes_longo"])]
    out += ["", "## Processo e regras da semana", "", f"P1 calendário: {r['p1'] if r['p1'] is not None else 'sem regra aplicável'}{'%' if r['p1'] is not None else ''}. "
            f"P2 mudanças novas: {len(pr['novas'])} (mín. 1, teto 3). P3 vencidas: " + (", ".join(f"{i} ({d} dias)" for i, d, _ in pr["vencidas"]) or "nenhuma") +
            (". Hash quebrado: " + ", ".join(pr["hash_quebrado"]) if pr["hash_quebrado"] else "") + ".", ""]
    if itens:
        out += ["| status | regra | detalhe |", "|---|---|---|"]
        ordem = {"FALHA": 0, "AVISO": 1, "SEM_DADO": 2, "NA": 3, "OK": 4}
        for s, rg, m, _ in sorted(itens, key=lambda i: ordem[i[0]])[:40]:
            out.append(f"| {s} | {rg} | {m} |")
        if len(itens) > 40:
            out.append(f"| ... | | mais {len(itens) - 40} item(ns) no JSON (--json) |")
    out += ["", "## O que falta de dado (e quem resolve)", ""]
    out += [f"- {l}" for l in res["lacunas"][:15]] + ([f"- ... mais {len(res['lacunas']) - 15}"] if len(res["lacunas"]) > 15 else [])
    if r["regras_na"]:
        out.append(f"- Campos que o formato novo precisa gravar (conferidos a partir de {r['inicio']}): {', '.join(CAMPOS_NOVOS)}.")
    if faltas:
        out.append(f"- Campos do formato novo que ainda não existem nos meta.json: {', '.join(faltas)} (quem produz grava; ver 44, seção 3).")
    if not r["fila_existe"]:
        out.append(f"- Pasta da fila não encontrada ({r['fila']}): regras que leem meta.json ficaram SEM DADO. Rodar com --fila <checkout da branch fila>.")
    out.append("- Métricas por vídeo de 7 dias: coleta no Órion local (YouTube Analytics e Graph API do Instagram) ou Metricool; Studio CSV como reserva (Lucas).")
    out += ["", "Não conferido pelo script (revisor ou dado futuro): " + "; ".join(NAO_CONFERIDO) + "."]
    if r.get("revisao_8"):
        out += ["", "Revisão do próprio guardrail (8 semanas): sinais que nunca deram MELHOROU nem PIOROU: " + (", ".join(r["revisao_8"]) or "nenhum") + "."]
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------------------------------------ comando
def _campos_faltando(itens):
    out = []
    for s, _, m, _ in itens:
        if s == "SEM_DADO":
            for k in ("estilo_longo", "rotatividade", "cena_final", "longo_pai", "loop", "checklist_qualidade", "pesquisa_tendencia",
                      "fio_semana", "link_longo", "liga_com", "origem"):
                if k in m:
                    out.append(k)
    return out


def semana_cmd(a):
    raiz = os.path.abspath(a.raiz)
    w = a.semana
    if a.agora:
        agora = datetime.fromisoformat(a.agora)
    else:
        agora = agora_sp()
        if w and agora.date() > segunda(w) + timedelta(days=6):
            agora = datetime.combine(segunda(w) + timedelta(days=6), datetime.min.time()).replace(hour=23, minute=59)
    w = w or semana_iso(agora.date())
    inicio = date.fromisoformat(a.inicio_formato)
    ctx = carregar(raiz, a.fila)
    hist = [h for h in ctx["hist"] if h.get("semana") != w]
    hist.sort(key=lambda h: segunda(h["semana"]))
    pr = processo(ctx["mudancas"], w, agora)
    anterior = next((h for h in ctx["hist"] if h.get("semana") == w), None)
    itens = [] if a.so_processo else regras(ctx, w, agora, inicio)
    res = julgar_resultado(ctx, desloca(w, -1), inicio)
    alvos = alvos_da_semana(ctx["mudancas"], w)
    resultado = "NAO RODADO (--so-processo)" if a.so_processo else resultado_semana(res, alvos, a.rede_principal)
    vered = {g: {s: x["veredito"] for s, x in sinais.items()} for g, sinais in res["grupos"].items()}
    falhas = sorted({i[1] for i in itens if i[0] == "FALHA" and i[3]})
    plano_ant = os.path.join(raiz, "docs", "diretor", "semanal", f"{desloca(w, -1)}_plano.md")
    atual = {"semana": w, "gerado_em": agora.isoformat(timespec="minutes"), "processo": pr["veredito"], "motivos_processo": pr["motivos"],
             "resultado": resultado, "vereditos": vered, "alvos": alvos, "falhas_duras": falhas, "p1_pct": p1_pct(itens),
             "p4_aviso": any(i[1] == "P4" and i[0] == "AVISO" for i in itens),
             "guarda_piorou": any(v == "PIOROU" for x in vered.values() for s, v in x.items() if s in GUARDAS),
             "vencida_max": max([d for _, d, _ in pr["vencidas"]] or [0]), "formacao": res["formacao"],
             "mudancas_novas": len(pr["novas"]), "plano_anterior_existe": os.path.exists(plano_ant),
             "lacunas": len(res["lacunas"])}
    if a.so_processo and anterior:
        # vigia de segunda: reaproveita o resultado e as regras da rodada completa de domingo; só o processo é refeito
        for k in ("resultado", "vereditos", "falhas_duras", "p1_pct", "p4_aviso", "guarda_piorou", "formacao", "lacunas"):
            atual[k] = anterior.get(k)
    n, mot = nivel(hist, atual)
    atual.update({"nivel": n, "motivos_nivel": mot, "trava": n == 3 or (n == 4 and pr["veredito"] == "REPROVADO")})
    revisao = None
    ult8 = (hist + [atual])[-8:]
    if len(ult8) == 8 and (len(hist) + 1) % 8 == 0:
        mexeu = {s for h in ult8 for x in (h.get("vereditos") or {}).values() for s, v in x.items() if v in ("MELHOROU", "PIOROU")}
        revisao = sorted(set(SINAIS) - mexeu)
    rel = {"semana": w, "gerado_em": atual["gerado_em"], "res": res, "proc": pr, "itens": itens, "resultado": resultado, "alvos": alvos,
           "nivel": n, "motivos_nivel": mot, "p1": atual["p1_pct"], "principal": a.rede_principal, "campos_faltando": _campos_faltando(itens),
           "fila_existe": ctx["fila_existe"], "fila": ctx["fila"], "revisao_8": revisao, "inicio": inicio.isoformat(),
           "regras_na": any(i[0] == "NA" for i in itens)}
    md = relatorio_md(rel)
    if not a.sem_escrever:
        pasta = os.path.join(raiz, "docs", "diretor", "semanal")
        os.makedirs(pasta, exist_ok=True)
        if not a.so_processo:
            open(os.path.join(pasta, f"{w}.md"), "w", encoding="utf-8").write(md)
        hp = os.path.join(raiz, "dados", "guardrail_historico.jsonl")
        linhas = [h for h in ctx["hist"] if h.get("semana") != w] + [atual]
        linhas.sort(key=lambda h: segunda(h["semana"]))
        with open(hp, "w", encoding="utf-8") as f:
            for h in linhas:
                f.write(json.dumps(h, ensure_ascii=False) + "\n")
        tp = os.path.join(raiz, "dados", "trava_semanal.json")
        if atual["trava"]:
            json.dump({"semana": w, "motivo": "; ".join(m[4:] for m in mot if m.startswith("N3")) or "pendência do guardrail semanal",
                       "criada_em": atual["gerado_em"], "segura": "só novidades (meta.novidade); publicação diária, cortes e longo do calendário seguem"},
                      open(tp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        elif os.path.exists(tp):
            try:
                tw = json.load(open(tp, encoding="utf-8")).get("semana") or w
            except Exception:
                tw = w
            if segunda(tw) <= segunda(w):
                os.remove(tp)
    if a.json:
        print(json.dumps({k: atual[k] for k in atual}, ensure_ascii=False, indent=1))
    else:
        print(md)
    return SAIDA[n]


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        if argv and argv[0] == "mudanca":
            return mudanca.main(argv[1:])
        if argv and argv[0] == "semana":
            argv = argv[1:]
        ap = argparse.ArgumentParser(description="Guardrail semanal do PipoPop (R54 a R57). Não confundir com kit/guardrails.py.")
        ap.add_argument("--semana", help="semana ISO a fechar (ex.: 2026-W52); padrão: a semana de --agora")
        ap.add_argument("--agora", help="AAAA-MM-DDTHH:MM no horário de São Paulo; padrão: agora (ou o fim da --semana, se já passou)")
        ap.add_argument("--raiz", default=RAIZ_PADRAO)
        ap.add_argument("--fila", help="pasta da fila (checkout da branch fila); padrão: <raiz>/fila")
        ap.add_argument("--inicio-formato", default=INICIO_FORMATO)
        ap.add_argument("--rede-principal", default=PRINCIPAL, choices=REDES)
        ap.add_argument("--sem-escrever", action="store_true")
        ap.add_argument("--json", action="store_true")
        ap.add_argument("--so-processo", action="store_true", help="vigia de segunda 10:17: só processo (mudança registrada, leituras)")
        a = ap.parse_args(argv)
        return semana_cmd(a)
    except SystemExit as e:
        return 4 if e.code not in (0, None) else 0
    except Exception as e:  # erro do script nunca vira verde
        print(f"ERRO guardrail: {type(e).__name__}: {e}")
        return 4


if __name__ == "__main__":
    sys.exit(main())
