"""Roteirista novo (06/12, decisão do Lucas): bloco "contrato" e pedido da Pipo sem verbo de pedido.
Ver docs/sistema/roteiro/ (nucleo.md F3-F5, L1; README.md; cartoes/INDICE.md com a lista de gêneros).

Virada para o inglês (07/12): os verbos de pedido proibidos valem em PT E em EN (comment, like, share, tag, save,
send this to, subscribe, follow, vote...); a lista de gêneros é LIDA de docs/sistema/roteiro/cartoes/INDICE.md
(1ª coluna da tabela = slug; gênero cuja coluna "pilares" é só "H" = lista narrativa só do H). Trocar os gêneros
(ex.: lista EUA) = trocar a tabela do INDICE.md, sem mexer aqui. A Pipo não fala (só gesto e som): fala com
"quem"/"personagem" = pipo é FALHA; o pedido final é gesto + pergunta do narrador ou escrita na tela.

Chamado por kit/gancho.py. checa(roteiro, cenas=None, pilar="", lang=None) -> (falhas, avisos, oks).

LONGO (07/12, docs/sistema/roteiro/nucleo_longo.md): roteiro.json com bloco "contrato_longo" vai para checa_longo():
gênero de docs/sistema/roteiro/cartoes_longo/INDICE.md (coluna "tipo" diz oC/oH/comp), tipo, capítulos ligados (bool),
narrador da lista de kit/idioma.py (nunca a voz infantil), SEM loop (LF3) e sem verbo de pedido em NENHUMA fala (F4 inteiro).
Roteiro sem "contrato_longo" segue a regra dos shorts, sem mudança.

CENA FINAL DOS CORTES (19/12, Lucas; R31 e R32 de docs/diretor/ecossistema/regras_historico_1912.md): a regra de 06/12 (nenhum verbo de pedido
no vídeo) cai SÓ para a "cena_final" de 3 s no fim de cada corte de longo (roteiro com "corte_de"):
  "cena_final": {"dur_s": 3, "chamada": "siga"|"curtir"|"comentar"|"guia"|"loja", "fala": "...", "tela": "...", "fala_fb": "..."}
Seguir pode vir junto do produto do momento, guia ou loja (Lucas 22/12, P4); comentar é aceito junto de guia ou loja,
porque é o jeito de receber. O gancho e o corpo do corte
continuam sem verbo de pedido. A versão do Facebook não fala "curte/curtir/like" (a Meta rebaixa isca de engajamento,
inclusive no áudio): use "fala_fb". Corte não precisa de loop (R30). Short extra em loop e longo não têm cena final.
"""
import os, re

RAIZ = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
INDICE = os.path.join(RAIZ, "docs", "sistema", "roteiro", "cartoes", "INDICE.md")

# reserva, se o INDICE.md sumir ou vier sem tabela: a lista EUA de 07/12 (docs/diretor/generos_eua/top22_shorts.md).
# A lista BR de 06/12 está em docs/sistema/roteiro/cartoes_br/ (arquivo morto).
_TOP22_RESERVA = ("relatable-pov", "weird-but-true", "types-of-people", "expectation-vs-reality", "your-body-is-weird", "what-if",
                  "scam-alert", "psychology-in-1-minute", "everyday-secrets", "pet-humor", "perception-test", "weird-animals",
                  "us-states-oddities", "myth-busting", "nature-doc-parody", "american-customs", "would-you-rather",
                  "scale-comparison", "absurd-true-history", "food-secrets", "real-mystery", "could-you-survive")
_SO_H_RESERVA = ()   # a lista EUA não tem gênero só do H (o H usa a linha "como vira H" dos cartões com H)
_SLUG = re.compile(r"^`?([a-z0-9]+(?:-[a-z0-9]+)*)`?$")


def ler_indice(caminho=INDICE):
    """Lê a tabela do INDICE.md: devolve (gerais, so_h). Linha de tabela cuja 1ª célula é um slug vira gênero;
    se a coluna 'pilares' (a que tem só letras M/H/C, vírgulas e parênteses) fora dos parênteses for só H, é do H."""
    try:
        linhas = open(caminho, encoding="utf-8").read().splitlines()
    except Exception:
        return _TOP22_RESERVA, _SO_H_RESERVA
    gerais, so_h = [], []
    for l in linhas:
        if not l.lstrip().startswith("|"):
            continue
        cel = [c.strip() for c in l.strip().strip("|").split("|")]
        m = _SLUG.match(cel[0]) if cel else None
        if not m or m.group(1) in ("slug",):
            continue
        slug = m.group(1)
        pil = next((c for c in cel[1:] if c and re.fullmatch(r"[MHC ,()/eE]+", c)), "")
        fora = re.sub(r"\(.*?\)", "", pil)
        letras = set(re.findall(r"[MHC]", fora))
        (so_h if letras == {"H"} else gerais).append(slug)
    if not gerais and not so_h:
        return _TOP22_RESERVA, _SO_H_RESERVA
    return tuple(dict.fromkeys(gerais)), tuple(dict.fromkeys(so_h))


INDICE_LONGO = os.path.join(RAIZ, "docs", "sistema", "roteiro", "cartoes_longo", "INDICE.md")
TIPOS_LONGO = ("oC", "oH", "comp", "dark", "animacao", "3d", "curta")   # os 4 últimos: grade de 19/12
TIPOS_GRADE4 = ("dark", "animacao", "3d", "curta")
CAMPOS_LONGO = ("genero", "tipo", "capitulos_ligados", "short_origem", "promessa_0_10", "loop_grande", "pipo_trama",
                "narrador", "proximo_longo")
NARRADOR_PROIBIDO = ("en-US-AnaNeural",)   # infantil: só personagem pontual, nunca narrador (kit/idioma.py)


def ler_indice_longo(caminho=INDICE_LONGO):
    """{slug: {tipos}} da tabela de cartoes_longo/INDICE.md (1ª coluna = slug; a célula só com oC/oH/comp = tipos)."""
    try:
        linhas = open(caminho, encoding="utf-8").read().splitlines()
    except Exception:
        return {}
    out = {}
    for l in linhas:
        if not l.lstrip().startswith("|"):
            continue
        cel = [c.strip() for c in l.strip().strip("|").split("|")]
        m = _SLUG.match(cel[0]) if cel else None
        if not m or m.group(1) == "slug":
            continue
        tp = next((c for c in cel[1:] if c and re.fullmatch(r"(?:oC|oH|comp)(?:\s*,\s*(?:oC|oH|comp))*", c)), "")
        out[m.group(1)] = set(re.findall(r"oC|oH|comp", tp))
    return out


def generos():
    """(gerais, so_h, todos) lidos agora do INDICE.md (a troca de lista vale sem reiniciar nada)."""
    g, h = ler_indice()
    return g, h, g + h


TOP22, SO_H, GENEROS = generos()          # nomes antigos, lidos na importação (compatibilidade)
MODIFICADORES = ("endorfina", "visual")      # só de ritmo, no máximo 1
CAMPOS = ("genero", "modificador", "pra_quem_manda", "pedido_pipo", "detalhe_rever")

# Verbos de pedido proibidos no áudio e no texto da tela (núcleo F4), em PT e EN.
# Os ambíguos (marca, salva, manda, like, share, save, follow...) só contam no começo de oração, onde são imperativo.
_INICIO = r"(?:^|[.!?,;:\-–—\"'(]\s*|\b(?:e|então|agora|já|aí|só|vai|corre)\s+)"
_SEMPRE = [
    r"\bcoment(?:a|e|em|ar|ando)\b", r"\bnos coment[áa]rios\b", r"\bcompartilh\w*", r"\bse inscrev\w*", r"\binscreva\w*",
    r"\bdeix[ae] (?:o |seu |teu |um )?like\b", r"\bd[áa] (?:o |um |aquele )?like\b", r"\bmanda (?:pra|pro|para|esse|este|isso|o v[íi]deo)\b",
    r"\bmande (?:pra|pro|para|esse|este|isso|o v[íi]deo)\b", r"\bmarqu(?:e|em)\b", r"\b1 ou 2\b", r"\bum ou dois nos\b",
    r"\b(?:me |a pipo )seg(?:ue|ue a|ui)\b", r"\bsegue a pipo\b", r"\bsiga a pipo\b", r"\bativa o sininho\b",
]
_IMPERATIVO = r"(?:curte|curta|curtam|marca|salva|salve|salvem|manda|mande|vota|vote|votem|segue|siga|sigam)\b"
# inglês (07/12)
_INICIO_EN = r"(?:^|[.!?,;:\-–—\"'(]\s*|\b(?:and|so|now|go|just|then|pls|please|quick|okay|ok)\s+)"
_SEMPRE_EN = [
    r"\bsubscrib\w*", r"\bin the comments?\b", r"\bcomment (?:below|down|if|your|which|what|who|with|now|it)\b",
    r"\b(?:drop|leave) (?:a |your |an? )?(?:comment|like|emoji|number)\b", r"\b(?:hit|smash|tap|press) (?:that |the )?(?:like|bell|subscribe|follow)\b",
    r"\blike (?:and|&) (?:subscribe|share|follow)\b", r"\bsend (?:this|it|the video) to\b", r"\bshare (?:this|it|the video) with\b",
    r"\btag (?:a |your |someone|somebody|a friend|the friend|them)\b", r"\bturn on (?:the )?notifications?\b",
    r"\bfollow (?:pipo|me|us|for more)\b", r"\bsave (?:this|it) for later\b", r"\b1 or 2\b", r"\bone or two in\b",
    r"\blet me know (?:below|in)\b", r"\bvote (?:below|in|now)\b", r"\bsend (?:it|this) to (?:your|a|the|someone)\b",
    r"\bfollow (?:the channel|for part)\b", r"\btag (?:them|him|her)\b",
]
# "like", "follow", "send", "tag" sozinhos são comuns na narração ("Like a rocket", "Follow the money"): só os padrões acima
_IMPERATIVO_EN = (r"(?:comment|share|save|vote|subscribe|repost|stitch|duet)\b(?! (?:of|as|that|than|to be)\b)"
                  r"|like (?:this video|the video|it|if|and|for|now)\b")
_EMOJI = r"\b(?:emoji|emoticon)s?\b"
PROIBIDO = re.compile("|".join(_SEMPRE + [_INICIO + _IMPERATIVO] + _SEMPRE_EN + [_INICIO_EN + "(?:" + _IMPERATIVO_EN + ")", _EMOJI]), re.I)
PIPO = re.compile(r"\bpipo\b", re.I)
FECHO_LONGO = 2     # falas do encerramento do longo que podem pedir engajamento
MANDA_DESCRITIVO = re.compile(r"\be manda (?=(?:uma? |a |o )?(?:parte|pedaço|luz|resto|de volta)\b)", re.I)   # "a gota junta a luz e manda parte de volta" não é pedido


def verbo_proibido(texto):
    """Devolve o trecho com verbo de pedido proibido (PT ou EN), ou None."""
    m = PROIBIDO.search(texto or "")
    return m.group(0).strip(" .,;:!?\"'") if m else None


def _textos_tela(cena):
    out = []
    for e in cena.get("elementos", []):
        for k in ("texto", "text", "texto_a", "texto_b", "total", "nome"):
            v = e.get(k)
            if isinstance(v, dict):   # texto por idioma {"en": ..., "pt": ...}: confere os dois
                out += [x for x in v.values() if isinstance(x, str) and x.strip()]
            elif isinstance(v, str) and v.strip() and (k != "nome" or e.get("tipo") == "barra"):
                out.append(v)
    return out


def _falas(r):
    return [(l.get("text") or l.get("texto") or "") if isinstance(l, dict) else str(l) for l in r.get("lines", [])]


def _pipo_fala(r):
    return [l for l in r.get("lines", []) if isinstance(l, dict) and
            any(PIPO.search(str(l.get(k) or "")) for k in ("quem", "personagem", "speaker", "fala_de"))]


def _vozes_en(lang="en"):
    """Vozes do motor para o idioma (o nome ficou por compatibilidade; desde 19/12 o longo nasce em PT)."""
    try:
        import idioma
        return set(idioma.VOZES.get(lang or "en", {}))
    except Exception:
        return None


# ---------------------------------------------------------------- cena final dos cortes (19/12)
CENA_FINAL_S = (2.5, 3.5)            # "cena final de 3 s"; meio segundo de folga para o corte na fala
CHAMADAS = {
    "siga": re.compile(r"\b(?:sig(?:a|am)|segue|seguir|follow)\b", re.I),
    "curtir": re.compile(r"\b(?:curt(?:e|a|am|ir)|like|deixa o like|d[áa] o like)\b", re.I),
    "comentar": re.compile(r"\b(?:coment\w*|comment\w*)\b", re.I),
    "guia": re.compile(r"\b(?:guia|e-?book|guide|material)\b", re.I),
    "loja": re.compile(r"\b(?:loja|estampa|camiseta|store|shop)\b", re.I),
}
CURTIR_FALADO = re.compile(r"\b(?:curt(?:e|a|am|ir|iu)|like)\b", re.I)


def cena_final_falhas(cf, rede=None):
    """Falhas da cena final de um corte. rede="facebook" confere a fala que vai ao Facebook (fala_fb, senão fala)."""
    F = []
    if not isinstance(cf, dict):
        return ["cena_final tem que ser objeto {dur_s, chamada, fala, tela}"]
    d = cf.get("dur_s")
    if not isinstance(d, (int, float)) or not CENA_FINAL_S[0] <= d <= CENA_FINAL_S[1]:
        F.append(f"cena_final com {d} s: tem que ter 3 s (Lucas 19/12)")
    ch = str(cf.get("chamada") or "").strip().lower()
    if ch not in CHAMADAS:
        F.append(f"cena_final.chamada '{ch}' fora de {list(CHAMADAS)}: chamada desconhecida")
    else:
        txt = " ".join(str(cf.get(k) or "") for k in ("fala", "tela"))
        achadas = {k for k, rx in CHAMADAS.items() if rx.search(txt)}
        ok = {ch}
        if ch in ("guia", "loja"):
            ok |= {"comentar", "siga"}
        elif ch == "siga":                       # seguir + UM produto (P4, 22/12)
            for produto in ("loja", "guia"):
                if produto in achadas:
                    ok |= {produto, "comentar"}
                    break
        extra = achadas - ok
        if extra:
            F.append(f"cena_final com mais de uma chamada ({ch} + {', '.join(sorted(extra))}): só seguir + o produto do momento")
    if rede == "facebook":
        fb = str(cf.get("fala_fb") or cf.get("fala") or "")
        m = CURTIR_FALADO.search(fb)
        if m:
            F.append(f"cena_final do Facebook fala '{m.group(0)}': a Meta rebaixa isca de engajamento no áudio; grave 'fala_fb' sem curtir")
    return F


def checa_longo(r, cenas=None, lang=None):
    """Roteiro LONGO (nucleo_longo.md, bloco contrato_longo). (falhas, avisos, oks)."""
    falhas, avisos, oks = [], [], []
    c = r.get("contrato_longo")
    if not isinstance(c, dict):
        return ['roteiro.json sem bloco "contrato_longo" (nucleo_longo.md)'], [], []
    falta = [k for k in CAMPOS_LONGO if k not in c or (k not in ("short_origem", "capitulos_ligados") and not str(c.get(k) or "").strip())]
    if falta:
        falhas.append(f"contrato_longo incompleto: falta {', '.join(falta)}")
    if "capitulos_ligados" in c and not isinstance(c["capitulos_ligados"], bool):
        falhas.append("contrato_longo.capitulos_ligados tem que ser true/false (LC6)")
    so = c.get("short_origem")
    if so is not None and not (isinstance(so, str) and so.strip()):
        falhas.append("contrato_longo.short_origem: id do short ligado ou null")
    tipo = c.get("tipo")
    if tipo not in TIPOS_LONGO:
        falhas.append(f"contrato_longo.tipo '{tipo}' fora de {TIPOS_LONGO} (19/12: quarta dark, sexta animacao, sábado 3d, domingo curta)")
    idx = ler_indice_longo()
    g = c.get("genero")
    if g and idx and g not in idx:
        falhas.append(f"contrato_longo.genero '{g}' fora da lista de longos (docs/sistema/roteiro/cartoes_longo/INDICE.md)")
    elif g and idx and tipo in TIPOS_GRADE4:
        avisos.append(f"contrato_longo.tipo {tipo}: os cartões de longo ainda não marcam os formatos de 19/12; gênero '{g}' não conferido pelo tipo")
    elif g and idx and tipo in TIPOS_LONGO and idx[g] and tipo not in idx[g]:
        falhas.append(f"contrato_longo.genero '{g}' não serve ao tipo {tipo} (o cartão diz {', '.join(sorted(idx[g]))})")
    elif g and idx:
        oks.append(f"gênero do longo: {g} ({tipo})")
    elif g:
        avisos.append("cartoes_longo/INDICE.md ilegível: gênero do longo não conferido")
    nar = c.get("narrador")
    vozes = _vozes_en(lang or "en")
    if nar in NARRADOR_PROIBIDO:
        falhas.append(f"contrato_longo.narrador '{nar}' é voz infantil: nunca narrador (LN1)")
    elif nar and vozes is not None and nar not in vozes:
        falhas.append(f"contrato_longo.narrador '{nar}' fora da lista de kit/idioma.py (VOZES {lang or 'en'}) (LN1)")
    for k in ("proximo_longo", "loop_grande", "promessa_0_10"):
        v = verbo_proibido(c.get(k))
        if v:
            falhas.append(f"contrato_longo.{k} com verbo de pedido proibido ('{v}') (F4)")
    if _pipo_fala(r):
        falhas.append("fala da Pipo no longo: a Pipo NÃO fala (gesto e sons; LP2, P0)")
    # F4 no longo (Lucas, 22 e 23/12): só o encerramento, as FECHO_LONGO últimas falas, pode pedir curtir, seguir e comentar
    falas = _falas(r)
    for f in falas[:-FECHO_LONGO]:
        v = verbo_proibido(MANDA_DESCRITIVO.sub(" ", f))
        if v:
            falhas.append(f"fala com verbo de pedido proibido ('{v}' em '{f[:60]}') (F4, LF2)")
            break
    tf = r.get("tela_final")
    telas = list(tf.values()) if isinstance(tf, dict) else [str(tf or "")]
    if cenas and cenas.get("cenas"):
        telas += _textos_tela(cenas["cenas"][-1])
    for t in telas:
        v = verbo_proibido(str(t))
        if v:
            falhas.append(f"texto de tela final com verbo de pedido proibido ('{v}' em '{str(t)[:60]}') (F4)")
            break
    if r.get("loop"):
        falhas.append('longo com "loop": o longo termina, não emenda no começo (LF3)')
    if r.get("cena_final"):
        falhas.append("longo com cena_final: a chamada de 3 s é só dos cortes (Lucas 19/12); o longo fecha na tela final")
    if not any("verbo" in x for x in falhas):
        oks.append("longo sem verbo de pedido")
    return falhas, avisos, oks


# A4 (backlog 15/12; cartão spot-the-clue.md, IMPARCIALIDADE, Lucas 12/12): o narrador não conduz, os 3 suspeitos têm tempo
# parecido (±20%) e a pista decisiva aparece UMA vez, sem repetição.
CONDUZ = re.compile(r"you'?ll think|you will think|you might think|look closer|look (?:at|again)\b|notice (?:the|how|that)|"
                    r"but wait|take a (?:closer )?look|pay attention|watch (?:the|closely)|"
                    r"olhe melhor|olha melhor|olhe de perto|olha de perto|voc[eê] vai achar|voc[eê] vai pensar|"
                    r"repare (?:no|na|que)|percebe\w* (?:o|a|que)|mas espera|presta aten[cç][aã]o", re.I)
TOL_SUSPEITOS = 0.20


def _tempos_suspeitos(r):
    """{id: segundos}: de contrato.suspeitos ({"A": s} ou [{"id","tempo_s"}]) ou das lines com "suspeito" e inicio/fim."""
    c = r.get("contrato") or {}
    sp = c.get("suspeitos", r.get("suspeitos"))
    t = {}
    if isinstance(sp, dict):
        for k, v in sp.items():
            v = v.get("tempo_s") if isinstance(v, dict) else v
            if isinstance(v, (int, float)):
                t[str(k)] = float(v)
    elif isinstance(sp, list):
        for i, v in enumerate(sp):
            if isinstance(v, dict) and isinstance(v.get("tempo_s"), (int, float)):
                t[str(v.get("id", i))] = float(v["tempo_s"])
    if not t:
        for l in r.get("lines", []):
            if isinstance(l, dict) and l.get("suspeito") and isinstance(l.get("inicio"), (int, float)) and isinstance(l.get("fim"), (int, float)):
                t[str(l["suspeito"])] = t.get(str(l["suspeito"]), 0.0) + l["fim"] - l["inicio"]
    return t


def checa_spot_the_clue(r, cenas=None):
    """Falhas do gênero spot-the-clue (imparcialidade). Chamado por checa() quando contrato.genero == 'spot-the-clue'."""
    F = []
    falas = _falas(r)
    for f in falas:
        m = CONDUZ.search(f)
        if m:
            F.append(f"spot-the-clue: o narrador conduz ('{m.group(0)}' em '{f[:60]}'): só fatos, na mesma voz para os 3 suspeitos")
            break
    t = _tempos_suspeitos(r)
    if len(t) != 3:
        F.append("spot-the-clue: declare o tempo de tela dos 3 suspeitos (contrato.suspeitos {A,B,C: segundos} ou lines com suspeito/inicio/fim)")
    elif min(t.values()) <= 0 or max(t.values()) / min(t.values()) - 1 > TOL_SUSPEITOS + 1e-9:
        F.append("spot-the-clue: tempo dos suspeitos desigual (" + ", ".join(f"{k} {v:.1f}s" for k, v in sorted(t.items())) + f"): tem que ficar dentro de ±{int(TOL_SUSPEITOS*100)}%")
    pista = str((r.get("contrato") or {}).get("pista_decisiva") or "").strip()
    if not pista:
        F.append("spot-the-clue: contrato.pista_decisiva vazia (escreva a palavra-chave da pista para a trava contar as aparições)")
    else:
        textos = list(falas)
        for cena in (cenas or {}).get("cenas", []):
            textos += _textos_tela(cena)
        n = sum(len(re.findall(re.escape(pista), x, re.I)) for x in textos)
        if n > 1:
            F.append(f"spot-the-clue: a pista decisiva '{pista}' aparece {n} vezes (fala e tela): só UMA, sem repetir (repetir entrega o caso)")
    return F


def checa(r, cenas=None, pilar="", lang=None):
    if isinstance(r, dict) and "contrato_longo" in r:
        return checa_longo(r, cenas, lang)
    falhas, avisos, oks = [], [], []
    pilar = (pilar or "").upper()
    gerais, so_h, todos = generos()
    c = r.get("contrato")
    if not isinstance(c, dict):
        falhas.append('roteiro.json sem bloco "contrato" {genero, modificador, pra_quem_manda, pedido_pipo, detalhe_rever} '
                      "(roteirista novo, docs/sistema/roteiro/README.md)")
        c = {}
    else:
        falta = [k for k in CAMPOS if k not in c or (k != "modificador" and not str(c.get(k) or "").strip())]
        if falta:
            falhas.append(f"contrato incompleto: falta {', '.join(falta)}")
        g = c.get("genero")
        if g and g not in todos:
            falhas.append(f"contrato.genero '{g}' fora da lista fechada (docs/sistema/roteiro/cartoes/INDICE.md)")
        elif g in so_h and pilar and pilar != "H":
            falhas.append(f"contrato.genero '{g}' é da lista narrativa só do H (pilar {pilar})")
        elif g:
            oks.append(f"gênero do contrato: {g}")
        mod = c.get("modificador")
        if isinstance(mod, (list, tuple)):
            (falhas if len(mod) > 1 else avisos).append("contrato.modificador: no máximo 1, e como texto (não lista)")
        elif mod not in (None, "", "nenhum", "none") and mod not in MODIFICADORES:
            falhas.append(f"contrato.modificador '{mod}' não é de ritmo ({', '.join(MODIFICADORES)})")
        v = verbo_proibido(c.get("pedido_pipo"))
        if v:
            falhas.append(f"contrato.pedido_pipo com verbo de pedido proibido ('{v}'): gesto ou pergunta, sem pedir (F4)")
    # A Pipo não fala (07/12): só gesto e som; toda fala é do narrador
    quem = _pipo_fala(r)
    if quem:
        falhas.append(f"{len(quem)} fala(s) da Pipo: a Pipo NÃO fala (só gesto e som); passe para o narrador ou para a tela (núcleo F3)")
    # corte de longo (19/12): a chamada só pode estar na cena_final; gancho e corpo inteiros sem verbo de pedido
    corte = bool(r.get("corte_de")) or pilar.startswith("K")
    cf = r.get("cena_final")
    if cf and not corte:
        falhas.append("cena_final só existe em corte de longo (roteiro com \"corte_de\"); o short extra em loop não tem cena final (Lucas 19/12)")
    elif cf:
        falhas += cena_final_falhas(cf)
        if not str(cf.get("fala_fb") or "").strip():
            falhas += [x for x in cena_final_falhas(cf, "facebook") if "Facebook" in x]
    # fala final (as 2 últimas falas cobrem os últimos ~1,5 s) e fecho_pipo antigo, se vier; no corte, todas as falas
    falas = _falas(r)
    for f in (falas if corte else falas[-2:]) + [str((r.get("fecho_pipo") or {}).get("fala") or "")]:
        v = verbo_proibido(f)
        if v:
            falhas.append(f"fala final com verbo de pedido proibido ('{v}' em '{f[:60]}'): troque por gesto, pergunta de rever ou conselho (F4)")
            break
    # texto de tela final: última cena do cenas.json e o campo opcional "tela_final" do roteiro (texto ou {en, pt})
    tf = r.get("tela_final")
    telas = list(tf.values()) if isinstance(tf, dict) else [str(tf or "")]
    if cenas and cenas.get("cenas"):
        telas += _textos_tela(cenas["cenas"][-1])
    for t in telas:
        v = verbo_proibido(str(t))
        if v:
            falhas.append(f"texto de tela final com verbo de pedido proibido ('{v}' em '{str(t)[:60]}') (F4)")
            break
    if (c or {}).get("genero") == "spot-the-clue":
        falhas += checa_spot_the_clue(r, cenas)
    if not r.get("loop") and not corte:
        falhas.append('sem "loop": todo vídeo fecha em loop e o pedido da Pipo vai dentro dele (núcleo L1, F3)')
    if not any("verbo" in x for x in falhas):
        oks.append("sem verbo de pedido " + ("no gancho e no corpo do corte" if corte else "no final"))
    return falhas, avisos, oks
