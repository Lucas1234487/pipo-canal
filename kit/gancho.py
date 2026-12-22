"""Checagem da ABERTURA A2 (os 2 primeiros segundos), experimento E3 de 02/12. Ver docs/sistema/specs/G2_roteiro.md "ABERTURA A2".

Base: 23 shorts lidos no YouTube Studio em 02/12 (dados/yt_retencao_2026-12-02.csv). Os que mais ficaram (60 a 68% "stayed to watch")
abriam com fala em 2ª pessoa sobre algo que a pessoa vive (seu ouvido, sua vó, sua filha, sua mãe) + uma contradição curta
("não é ataque. É uma cantada", "Só que não é ela"), com uma pessoa de rosto assustado ocupando a tela no quadro 0.
Os que menos ficaram (28 a 45%) abriam com número/dinheiro/data ("Em cinco dias, o seu décimo terceiro..."), ordem ("Tira print..."),
terceira pessoa desconhecida ("A tia comprou...") e quadro 0 de infográfico (moldura, tela de celular, painel), sem rosto.

Uso:
  python3 kit/gancho.py <pasta>             # pasta com roteiro.json (e cenas.json, se já existir) e meta.json (pilar)
  python3 kit/gancho.py <pasta> --pilar C   # sem meta.json
Saída 0 = passa; 1 = tem FALHA (o Diretor reescreve a 1ª fala ou o quadro 0 ANTES de mandar ao produtor/render).
Cobra o bloco "pauta" (kit/pauta.py; 07/12: sem banco, o tema vem do pesquisador de tendências): FALHA no H e C, AVISO no M.
Virada para o inglês (07/12): regras e tetos por idioma (REGRAS["en"|"pt"]); roteiro EN exige "voz" e "voz_pt" da lista
de kit/idioma.py; a Pipo não fala; verbos de pedido proibidos em PT e EN.
Roteirista novo (06/12, docs/sistema/roteiro/): cobra o bloco "contrato" (gênero da lista fechada), o "loop" em todo pilar
e reprova verbo de pedido (comenta, curte, compartilha, marca, salva, manda pra quem, vota...) na fala final,
no texto de tela da última cena e no pedido_pipo (kit/contrato_roteiro.py).
19/12 (Lucas): corte de longo (roteiro com "corte_de") pode ter UMA chamada na "cena_final" de 3 s (siga, curtir, comentar,
guia ou loja), sem loop; o gancho e o corpo continuam sem verbo de pedido. Short extra em loop não tem cena final.
Decupagem (06/12, docs/sistema/roteiro/decupagem.md): com WORK/decupagem.json, roda kit/decupagem.py (FALHA se inválida);
sem ele, AVISO (o roteirista entrega na 2ª passada, depois do juiz).
Rode duas vezes: com só o roteiro.json (antes do produtor) e de novo com o cenas.json (antes do render)."""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contrato_roteiro  # noqa: E402  roteirista novo (06/12)
import decupagem  # noqa: E402  2ª passada do roteirista (06/12): decupagem.json

import idioma  # noqa: E402  virada para o inglês (07/12)

# Regras por idioma (07/12, virada para o inglês). O idioma do roteiro: roteiro.json "lang" > meta.json "lang_audio"
# > data da pasta (>= 2026-12-08 nasce em inglês; ver kit/idioma.py). PT fica para os vídeos antigos.
# Tetos de palavras: PT MEDIDO (~2,7 palavras/s com rate +10%, lição 28/11: 62 palavras para 18-26 s).
# EN ESTIMADO (premissa registrada em kit/idioma.py TAXA_FALA): vozes neurais en-US do edge-tts a ~150-160 palavras/min
# em rate +0%, ~2,8 palavras/s com +5% a +10%. 26 s x 2,8 = 73 palavras brutas; descontando lead (0,3 s) e as pausas entre
# falas (~0,3 s x 6-8 falas = ~2 s, ~10%), ~66 palavras. 1ª frase: PT 12 -> EN 10 (a frase inglesa diz o mesmo com
# ~15-20% menos palavras, doc 05). Recalibrar depois do piloto de 3 shorts EN medindo o timing.json real.
REGRAS = {
    "pt": {
        "max_cm": 62,          # E4 (ciclo 03): C/M de 18-26 s; ~2,7 palavras/s com rate +10% (lição 28/11)
        "max_1a": 12,          # 1ª fala; a do H da 702 (15 palavras) ficou em 52,7%
        "falha_1a": 14,
        "fecho_morto": ("se inscreve", "segue a pipo", "até a próxima", "tchau", "fui", "beijo"),
        "proibido_inicio": ("você sabia", "parte ", "oi", "olá", "ola", "hoje eu", "hoje vamos", "neste vídeo", "nesse vídeo", "fala galera", "e aí"),
        "segunda": re.compile(r"\b(você|voce|seu|sua|seus|suas|te|teu|tua)\b", re.I),
        "virada": re.compile(r"\b(não|nao|só que|mas|nunca|ninguém|ninguem|errado|mentira)\b", re.I),
        "abstrato": re.compile(r"^\s*(em \w+ dias|\d|r\$|dia \d|até (segunda|terça|quarta|quinta|sexta|sábado|domingo))", re.I),
        "parte": re.compile(r"\bparte (um|dois|três|tres|1|2|3)\b"),
    },
    "en": {
        "max_cm": 66,          # ESTIMADO 07/12 (~2,8 palavras/s en-US, ver acima); recalibrar com o piloto
        "max_1a": 10,
        "falha_1a": 13,
        "fecho_morto": ("subscribe", "follow pipo", "follow for more", "see you next time", "see ya", "bye", "peace out", "that's all for today"),
        "proibido_inicio": ("did you know", "part ", "hi ", "hi,", "hello", "hey guys", "hey everyone", "what's up", "whats up", "today i",
                            "today we", "in this video", "welcome", "fun fact"),
        "segunda": re.compile(r"\b(you|your|yours|you're|youre|you've|you'll|you'd|yourself|ya)\b", re.I),
        "virada": re.compile(r"\b(not|no|never|nobody|no one|but|wrong|lie|lying|actually|isn't|isnt|aren't|wasn't|doesn't|don't|can't|won't|n't)\b|n't\b", re.I),
        "abstrato": re.compile(r"^\s*(in \w+ days|\d|\$|us\$|on the \d|by (monday|tuesday|wednesday|thursday|friday|saturday|sunday))", re.I),
        "parte": re.compile(r"\bpart (one|two|three|1|2|3)\b"),
    },
}
# nomes antigos (PT), mantidos para quem importa daqui
MAX_PALAVRAS_CM = REGRAS["pt"]["max_cm"]
FECHO_MORTO = REGRAS["pt"]["fecho_morto"]
MAX_PALAVRAS = REGRAS["pt"]["max_1a"]
PROIBIDO_INICIO = REGRAS["pt"]["proibido_inicio"]
SEGUNDA = REGRAS["pt"]["segunda"]
VIRADA = REGRAS["pt"]["virada"]
ABSTRATO = REGRAS["pt"]["abstrato"]
CENARIO_INFOGRAFICO = {"chapado", "celular"}     # fundo liso ou tela de celular: o 13º (34,8%) e o print do preço (38,5%)
NEUTRAS = {"neutro", None, ""}


def _t(v, padrao=9.0):
    """'em' pode ser segundo ou âncora de palavra ('linha1'): âncora conta como 'depois do começo'."""
    return v if isinstance(v, (int, float)) else padrao


def _falas(r):
    out = []
    for l in r.get("lines", []):
        out.append((l.get("text") or l.get("texto") or "") if isinstance(l, dict) else str(l))
    return out


PALAVRAS_LONGO = (1250, 1800)     # 22/12: 8 a 10,5 min (480 a 630 s, Lucas 19/12) a ~2,6 a 2,85 palavras/s; era 850 a 1450 (6 a 9 min)
SUF_LONGO = r"L(?:[HCK]|D|A|3|F)"  # LH/LC/LK (grade antiga) e LD/LA/L3/LF (grade de 19/12)
TIPOS_LONGO_NOVOS = ("LD", "LA", "L3", "LF")
ABERTURA_LONGO_S = 10             # a promessa vem até 0:10 (LX1): ~28 palavras no máximo na 1ª fala + 2ª


def eh_longo(pasta):
    """AAAA-MM-DD_LH | _LC | _LK (grade antiga), _LD | _LA | _L3 | _LF (grade de 19/12), ou pasta com capitulos.json (09/12).
    Os shorts nunca passam por aqui."""
    return bool(re.search(r"_" + SUF_LONGO + r"$", os.path.basename(os.path.normpath(pasta)))) or os.path.exists(os.path.join(pasta, "capitulos.json"))


def tipo_longo(pasta):
    """Sufixo do longo (LH, LC, LK, LD, LA, L3, LF). Pasta sem sufixo (só capitulos.json): "L" (genérico, nunca cobrado como pilar H)."""
    m = re.search(r"_(" + SUF_LONGO + r")$", os.path.basename(os.path.normpath(pasta)))
    return m.group(1) if m else "L"


def pilar_do_longo(tipo):
    """Pilar que as regras de short herdam: só os longos antigos LH/LC carregam pilar (H/C). Os novos e o genérico, nenhum ("")."""
    return tipo[-1] if tipo in ("LH", "LC") else ""


def checa_longo(pasta):
    """Portão do roteiro de LONGO (nucleo_longo.md): contrato_longo, gancho de 10 s, voz EN/PT, tamanho do texto, pauta, decupagem de longo e licenças.
    Sem a regra de 2 s dos shorts (A2) nem o loop. (falhas, avisos, oks)"""
    falhas, avisos, oks = [], [], []
    rp = os.path.join(pasta, "roteiro.json")
    if not os.path.exists(rp):
        return ["sem roteiro.json"], [], []
    r = json.load(open(rp, encoding="utf-8"))
    tipo = tipo_longo(pasta)
    lang = "en" if idioma.nasce_en(pasta, {}, r) else "pt"
    RG = REGRAS[lang]
    falas = _falas(r)
    if not falas:
        return ["roteiro.json sem lines"], [], []
    oks.append(f"longo {tipo}, idioma do roteiro: {lang}")
    cp = os.path.join(pasta, "cenas.json")
    cenas = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else None
    cf, cw, co = contrato_roteiro.checa(r, cenas, pilar_do_longo(tipo), lang)      # com contrato_longo desvia para checa_longo
    falhas += cf; avisos += cw; oks += co
    f0 = falas[0].strip()
    if f0.lower().startswith(RG["proibido_inicio"]):
        falhas.append(f"1ª fala começa com abertura morta ('{f0[:20]}...'): a promessa vem até 0:10")
    prom = len(" ".join(falas[:2]).split())
    (avisos if prom > 40 else oks).append(f"promessa nas 2 primeiras falas: {prom} palavras (~{prom / 2.8:.0f} s; a promessa tem que caber em {ABERTURA_LONGO_S} s)")
    tot = sum(len(x.split()) for x in falas)
    lo, hi = PALAVRAS_LONGO
    (oks if lo <= tot <= hi else falhas).append(f"{tot} palavras na fala ({lo} a {hi} para 8 a 10,5 min, 480 a 630 s)")
    if any(m in falas[-1].lower() for m in RG["fecho_morto"]):
        falhas.append("fecho morto na última fala (subscribe/bye): a tela final aponta o próximo vídeo")
    if lang == "pt":
        import texto_humano as _th
        avisos += _th.checa_pt(" ".join(falas), "fala", falas)
    if lang == "en":
        for campo, lg in (("voz", "en"), ("voz_pt", "pt")):
            v = r.get(campo) or (r.get("voice") if campo == "voz" else None)
            if not v:
                falhas.append(f'roteiro.json sem "{campo}" (kit/idioma.py VOZES {lg})')
            elif not idioma.voz_valida(v, lg):
                falhas.append(f'"{campo}" = {v} fora da lista de vozes {lg}')
            else:
                oks.append(f"{campo}: {v}")
    import pauta as _pauta
    pf, pw, po = _pauta.checa_roteiro(r, pilar_do_longo(tipo) or tipo)    # longo novo: pauta não é cobrada como pilar H
    falhas += pf; avisos += pw; oks += po
    if os.path.exists(os.path.join(pasta, "capitulos.json")):
        df, dw, do = decupagem.checa_pasta(pasta)
        falhas += [f"decupagem: {x}" for x in df]; avisos += [f"decupagem: {x}" for x in dw]; oks += [f"decupagem: {x}" for x in do]
        import glob as _g, licencas as _lic
        usa = any('"licenca_id"' in open(d, encoding="utf-8").read() for d in _g.glob(os.path.join(pasta, "decupagem_cap*.json")))
        if os.path.exists(os.path.join(pasta, "licencas.json")):
            er = _lic.valida(_lic.carrega(pasta))
            falhas += [f"licencas: {x}" for x in er]
            if not er:
                oks.append("licencas.json válido")
        elif usa:
            falhas.append("licencas: a decupagem usa mídia pronta mas não há licencas.json")
    else:
        avisos.append("sem capitulos.json ainda: o roteirista entrega a decupagem por capítulo na 2ª passada (juiz_longo.md)")
    return falhas, avisos, oks


def checa(pasta, pilar=None):
    if eh_longo(pasta):
        return checa_longo(pasta)
    falhas, avisos, oks = [], [], []
    rp = os.path.join(pasta, "roteiro.json")
    if not os.path.exists(rp):
        return ["sem roteiro.json"], [], []
    r = json.load(open(rp, encoding="utf-8"))
    try:
        meta = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8"))
    except Exception:
        meta = {}
    if not pilar:
        pilar = meta.get("pilar") or os.path.basename(os.path.normpath(pasta))[-1:]
    lang = "en" if idioma.nasce_en(pasta, meta, r) else "pt"
    RG = REGRAS[lang]
    oks.append(f"idioma do roteiro: {lang}" + (" (nasce em inglês; faixa PT e versão PT depois)" if lang == "en" else ""))
    pilar = (pilar or "").upper()
    falas = _falas(r)
    if not falas:
        return ["roteiro.json sem lines"], [], []
    f0 = falas[0].strip()
    frase0 = re.split(r"(?<=[.!?])\s+", f0)[0]
    n = len(frase0.split())
    (falhas if n > RG["falha_1a"] else avisos if n > RG["max_1a"] else oks).append(f"1ª frase com {n} palavras (máx {RG['max_1a']}, {lang}): '{frase0}'")
    low = f0.lower()
    if low.startswith(RG["proibido_inicio"]):
        falhas.append(f"1ª fala começa com abertura morta ('{f0[:20]}...'): comece no conflito")
    if RG["parte"].search(" ".join(falas[:2]).lower()):
        falhas.append("'parte N' falado nos primeiros segundos (lição 29/11): só pequeno na tela")
    abertura = " ".join(falas[:2])
    # 22/12: os pilares M/C/H acabaram. Corte de longo (roteiro com "corte_de" ou pasta _K<n>) não tem a regra de 2ª pessoa;
    # short extra (pasta sem pilar M/C/H) só recebe AVISO; as pastas _M/_C/_H antigas seguem como eram.
    nome = os.path.basename(os.path.normpath(pasta))
    corte = bool(r.get("corte_de")) or bool(re.search(r"_K\d+$", nome)) or meta.get("origem") == "corte"
    if RG["segunda"].search(abertura):
        oks.append("2ª pessoa na abertura")
    elif corte:
        oks.append("corte de longo: sem a regra de 2ª pessoa na abertura")
    elif pilar not in ("M", "C", "H"):
        avisos.append("short extra sem 2ª pessoa na abertura (seu/sua/você): ajuda a reter, mas não trava")
    elif pilar in ("C", "M"):
        falhas.append("C/M sem 2ª pessoa na abertura (seu/sua/você; you/your): fale do corpo, da casa ou da família DE QUEM ASSISTE")
    else:
        avisos.append("H sem 2ª pessoa: ok se o quadro 0 já mostra a pessoa em perigo/conflito")
    (oks if RG["virada"].search(abertura) else avisos).append(
        "contradição na abertura" if RG["virada"].search(abertura) else "abertura sem contradição ('não é X, é Y', 'só que não é ela'): os 2 melhores tinham")
    if RG["abstrato"].search(f0):
        avisos.append("1ª fala abre com número/data/dinheiro: os 3 piores abriam assim; ponha a pessoa antes do número")
    # E4 (ciclo 03, 02/12): C e M curtos e em loop
    if pilar in ("C", "M"):
        tot = sum(len(x.split()) for x in falas)
        mx = RG["max_cm"]
        (falhas if tot > mx + 8 else avisos if tot > mx else oks).append(
            f"E4: {tot} palavras na fala (alvo <= {mx} em {lang}, ~18-26 s)")
        ult = falas[-1].strip().lower()
        if any(m in ult for m in RG["fecho_morto"]):
            falhas.append("E4: fecho morto na última fala (inscreve/tchau): corta, o vídeo acaba na resposta e emenda no começo")
    # Roteirista novo (06/12, decisão do Lucas; substitui o FECHO DA PIPO de 05/12): bloco "contrato",
    # loop em todo pilar e pedido da Pipo sem verbo de pedido na fala e na tela finais (docs/sistema/roteiro/)
    cp = os.path.join(pasta, "cenas.json")
    cenas = json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else None
    cf, cw, co = contrato_roteiro.checa(r, cenas, pilar, lang)
    falhas += cf; avisos += cw; oks += co
    # Story Loop e modelo de título (11/12, aprovado pelo Lucas; espinha_60s.md, kit/story_loop.py)
    import story_loop as _sl
    sf, sw, so = _sl.checa(r, pilar, meta)
    falhas += sf; avisos += sw; oks += so
    # texto com cara de gente (11/12, kit/texto_humano.py): trava vocabulário/marcas de IA; avisa especificidade e ritmo
    import texto_humano as _th
    _txt_meta = " ".join(str(meta.get(k) or "") for k in ("titulo", "descricao", "comentario_fixado"))
    if lang == "en":
        for rot, txt in (("fala", " ".join(_falas(r))), ("meta", _txt_meta)):
            tf, tw, _ = _th.checa(txt, rot)
            falhas += tf; avisos += tw
    else:   # 22/12: em português também, só AVISO (lista PT curta + marcas tipográficas)
        avisos += _th.checa_pt(" ".join(falas), "fala", falas)
        avisos += _th.checa_pt(_txt_meta, "meta")
    # virada para o inglês (07/12): vozes escolhidas pelo roteirista; texto de tela com as duas línguas
    if lang == "en":
        for campo, lg in (("voz", "en"), ("voz_pt", "pt")):
            v = r.get(campo) or (r.get("voice") if campo == "voz" else None)
            if not v:
                falhas.append(f'roteiro.json sem "{campo}": escolha a voz do narrador ({lg}) mais adequada ao tema em kit/idioma.py VOZES')
            elif not idioma.voz_valida(v, lg):
                falhas.append(f'"{campo}" = {v}: fora da lista de vozes {lg} do motor (kit/idioma.py VOZES)')
            else:
                oks.append(f"{campo}: {v}")
        if cenas:
            sem = idioma.textos_sem_par(cenas, idioma.carregar_textos(pasta))
            if sem:
                avisos.append(f"{len(sem)} texto(s) de tela só numa língua (sairiam iguais na versão PT): use {{\"en\": ..., \"pt\": ...}}: {sem[:3]}")
    # decupagem (06/12, pedido do Lucas): 2ª passada do roteirista; o produtor executa a partir dela
    if os.path.exists(os.path.join(pasta, "decupagem.json")):
        df, dw, do = decupagem.checa_pasta(pasta)
        falhas += [f"decupagem: {x}" for x in df]; avisos += [f"decupagem: {x}" for x in dw]; oks += [f"decupagem: {x}" for x in do]
    else:
        avisos.append("sem decupagem.json: o roteirista escreve na 2ª passada, com a história aprovada (docs/sistema/roteiro/decupagem.md)")
    # pauta (07/12: sem o banco brasileiro; tema do pesquisador de tendências no gênero do Diretor; FALHA no H/C, AVISO no M)
    import pauta as _pauta
    pf, pw, po = _pauta.checa_roteiro(r, pilar)
    falhas += pf; avisos += pw; oks += po
    # quadro 0
    if cenas:
        c0 = cenas["cenas"][0]
        els = c0.get("elementos", [])
        cen = c0.get("cenario") or ("foto" if c0.get("foto") or c0.get("imagem") or c0.get("fundo_foto") else "chapado")
        foto = cen == "foto"
        if cen in CENARIO_INFOGRAFICO:
            falhas.append(f"quadro 0 com cenário '{cen}' (infográfico/tela): use um lugar de verdade com a pessoa dentro")
        hum = [e for e in els if e.get("tipo") == "humano" or (e.get("ancora") and e.get("tipo") not in ("pipo", "texto"))]
        if not hum and foto:
            avisos.append("quadro 0 é foto: só passa se a foto mostra uma pessoa/rosto vivendo a situação (o sorvete, 60%, mostrava; o pombo, 49%, e o Natal do espaço, 47%, não)")
        elif not hum:
            falhas.append("quadro 0 sem pessoa (só Pipo, objeto ou texto): ponha um humano com rosto na tela")
        else:
            h = hum[0]
            ents = [_t(a.get("em"), 0.0) for a in h.get("acoes", []) if a.get("faz") == "entra"]
            if ents and min(ents) > 0.1:
                falhas.append(f"a pessoa do quadro 0 só entra em {min(ents)} s: ela tem que estar na tela no 1º quadro")
            exprs = [h.get("expressao")] + [a.get("para") for a in h.get("acoes", []) if a.get("faz") == "expressao" and _t(a.get("em")) <= 0.5]
            if all(x in NEUTRAS for x in exprs):
                avisos.append("pessoa do quadro 0 com cara neutra: use surpreso/assustado/nervoso/envergonhado até 0,5 s")
            else:
                oks.append(f"rosto com emoção no quadro 0 ({[x for x in exprs if x not in NEUTRAS][0]})")
            esc = (h.get("escala") or 0) * c0.get("zoom", 1.0)
            if esc and esc < 0.9:
                avisos.append(f"pessoa pequena no quadro 0 (escala na tela ~{esc:.2f}): chegue a câmera (zoom) até ela ocupar uns 40% da altura")
        for e in els:
            for a in e.get("acoes", []):
                if a.get("faz") == "entra" and a.get("jeito") in ("fade", "esmaece") and _t(a.get("em"), 0.0) < 0.5 and e.get("tipo") != "texto":
                    falhas.append(f"'{e.get('id')}' entra com fade no 1º meio segundo: tela lavada no começo (o print do preço, 38,5%)")
        if c0.get("transicao") in ("fade", "branco", "flash") or c0.get("entrada") in ("fade", "branco"):
            falhas.append("quadro 0 abre com fade/flash: corte seco")
        if r.get("lead", 0.15) > 0.3:
            falhas.append(f"voz só começa em {r.get('lead')} s (lead): máx 0,3")
        ult = cenas["cenas"][-1]
        if not any(e.get("tipo") == "pipo" for e in ult.get("elementos", [])):
            avisos.append("a última cena não tem a Pipo: o pedido dela (gesto ou pergunta, núcleo F3) acontece ali")
    else:
        avisos.append("sem cenas.json ainda: rode de novo antes do render")
    return falhas, avisos, oks


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit(2)
    pilar = a[a.index("--pilar") + 1] if "--pilar" in a else None
    f, w, o = checa(a[0], pilar)
    for x in o: print("OK    ", x)
    for x in w: print("AVISO ", x)
    for x in f: print("FALHA ", x)
    print(f"ABERTURA A2: {'PASSA' if not f else 'REESCREVER'} ({len(f)} falha(s), {len(w)} aviso(s))")
    sys.exit(1 if f else 0)


if __name__ == "__main__":
    main()
