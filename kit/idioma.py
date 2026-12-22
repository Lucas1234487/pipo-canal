"""Idioma do PipoPop.

VOLTA AO PORTUGUÊS (19/12, Lucas, 09:46): "Eu acho que pode ser tudo em português, o vídeo feito em português e a gente tem
áudio em inglês, faixa de áudio em inglês, não o vídeo ser feito para inglês." Desde VOLTA_PT (20/12) o vídeo NASCE EM PT em todas
as redes (YouTube, Instagram, Facebook): roteiro, fala, tela, título e descrição em PT, um upload.mp4 só. O inglês existe apenas
como faixa de áudio adicional no YouTube, no longo e nos shorts (kit/faixa_en.py -> faixa_en.mp3; 19/12, 12:57: "vai para os
shorts também"). O corte gera a faixa junto; short sem faixa_en.mp3 é FALHA no guardrails.py.
O E-IDIOMA (blocos PT/EN no YouTube) acabou em 19/12 por decisão do Lucas. O texto abaixo descreve o período EN (08 a 19/12):
as pastas desse período continuam sendo lidas como nascidas em EN (nasce_en pela data).

Período EN (virada para o inglês, decisão do Lucas 07/12):

Desde 08/12 os vídeos NASCEM EM INGLÊS: roteiro, fala, texto na tela, título e descrição em EN (idioma mestre).
O YouTube recebe a faixa de áudio em português (faixa_pt.mp3) e o Instagram/Facebook recebem a versão PT do
mesmo vídeo (upload_pt.mp4). Animação 1x; compose e cenas com texto desenhado 2x (uma por idioma).
Vídeos antigos em PT ficam como estão (rode com PIPO_LANG=pt se precisar refazer algum).

- PIPO_LANG (variável de ambiente): idioma da passada atual. Padrão "en" (o mestre).
- Texto de tela por idioma, em qualquer campo do cenas.json/events.json:
    "texto": {"en": "HE'S COUNTING", "pt": "ELE ESTÁ CONTANDO"}       (dicionário com as duas línguas)
    "texto": "@k3"  ->  WORK/textos.json {"k3": {"en": "...", "pt": "..."}}
  resolve_textos() troca pelo idioma pedido; string comum fica como está (e vale nos dois idiomas: evite).
- Unidades (Lucas, 07/12): na tela EN, a dos EUA em destaque e a convertida ao lado, menor e apagada:
    {"tipo": "texto", "texto": {"en": "30 FT", "pt": "9 M"}, "sub": {"en": "9 m", "pt": ""}}
  (o kit2d desenha "sub" à direita, menor e em cor apagada; nas pílulas do compose, 6º item ou campo "sub").
  Na fala PT, só métrico/°C/R$.
- Vozes: o roteirista escolhe "voz" (en-US, narrador) e "voz_pt" (pt-BR) da lista abaixo, a mais adequada ao tema.
  A PIPO NÃO FALA: só gesto e som. Toda fala é do narrador.
"""
import json, os, re

MESTRE = "pt"              # 19/12: o mestre volta a ser o português (de 08 a 19/12 foi "en")
IDIOMAS = ("en", "pt")
INICIO_EN = "2026-12-08"   # 1º dia de vídeos que nasceram em inglês (pastas AAAA-MM-DD_X a partir daqui)
VOLTA_PT = "2026-12-20"    # 1º dia de vídeos que nascem de novo em português (decisão do Lucas em 19/12)

# Vozes do motor atual (edge-tts; mesmas do Azure). Fonte: docs/pesquisa/14_som_vozes_neurais.md e doc 05 (07/12).
# rate/pitch sugeridos; o roteirista pode ajustar no roteiro.json ("rate", "pitch" / "rate_pt", "pitch_pt").
VOZES = {
    "en": {
        "en-US-AndrewMultilingualNeural": {"tom": "narrador de documentário, sério, quente (história real, ciência, mistério)", "rate": "+5%", "pitch": "+0Hz"},
        "en-US-BrianMultilingualNeural": {"tom": "casual, leve, amigo contando (cotidiano, humor, tipos de pessoa)", "rate": "+8%", "pitch": "+0Hz"},
        "en-US-EmmaMultilingualNeural": {"tom": "feminina leve e animada (curiosidade, bichos, corpo humano)", "rate": "+10%", "pitch": "+3Hz"},
        "en-US-AvaMultilingualNeural": {"tom": "feminina calorosa e próxima (psicologia, família, emoção)", "rate": "+6%", "pitch": "+0Hz"},
        "en-US-ChristopherNeural": {"tom": "masculina clássica, firme (alerta, regras, 'what if' sério)", "rate": "+5%", "pitch": "-2Hz"},
        "en-US-AnaNeural": {"tom": "infantil (só como personagem pontual; nunca narrador)", "rate": "+0%", "pitch": "+0Hz"},
        "en-GB-RyanNeural": {"tom": "britânico expressivo (tempero, paródia; nunca padrão para o público EUA)", "rate": "+5%", "pitch": "+0Hz"},
    },
    "pt": {
        "pt-BR-AntonioNeural": {"tom": "masculina séria (história, mistério, ciência)", "rate": "+4%", "pitch": "-2Hz"},
        "pt-BR-ThalitaMultilingualNeural": {"tom": "feminina leve (cotidiano, curiosidade); troca fonética em palavra estrangeira", "rate": "+6%", "pitch": "+2Hz"},
        "pt-BR-FranciscaNeural": {"tom": "feminina clara, só português (seguro para nomes e siglas)", "rate": "+6%", "pitch": "+0Hz"},
    },
}
VOZ_PADRAO = {"en": "en-US-AndrewMultilingualNeural", "pt": "pt-BR-AntonioNeural"}

# Taxa de fala (palavras/s) usada para os tetos de palavras. PT MEDIDO (lição 28/11: ~2,7 com rate +10%).
# EN ESTIMADO (07/12, sem medir: edge-tts não roda neste PC): as vozes neurais en-US falam ~150-160 palavras/min
# em rate +0% (2,5-2,7/s); com +5% a +10%, ~2,8/s. Palavra inglesa é mais curta, então o teto sobe pouco.
# Recalibrar com o piloto (3 shorts EN, moderador_r1 P6 passo 4): palavras / (total do timing.json - lead - pausas).
TAXA_FALA = {"pt": 2.7, "en": 2.8}


def lang(padrao=MESTRE):
    """Idioma da passada atual (PIPO_LANG)."""
    v = (os.environ.get("PIPO_LANG") or padrao).strip().lower()[:2]
    return v if v in IDIOMAS else padrao


def secundario(mestre=MESTRE):
    return "pt" if mestre == "en" else "en"


def nasce_en(pasta=None, meta=None, roteiro=None):
    """O vídeo nasceu em inglês? meta.lang_audio / roteiro.lang mandam; senão, a data da pasta (de 08/12 a 19/12)."""
    for d in (meta or {}, roteiro or {}):
        v = d.get("lang_audio") or d.get("lang")
        if v:
            return str(v).lower().startswith("en")
    nome = os.path.basename(os.path.normpath(pasta or ""))
    m = re.match(r"(\d{4}-\d{2}-\d{2})_", nome)
    return bool(m and INICIO_EN <= m.group(1) < VOLTA_PT)


def eh_bilingue(v):
    return isinstance(v, dict) and v and set(v) <= set(IDIOMAS) and all(k in v for k in IDIOMAS)


def carregar_textos(work):
    p = os.path.join(work or "", "textos.json")
    try:
        return json.load(open(p, encoding="utf-8")) if work and os.path.exists(p) else {}
    except Exception:
        return {}


def resolve_textos(obj, lg=None, textos=None):
    """Troca todo {"en":..,"pt":..} e toda "@chave" de textos.json pelo texto do idioma lg (recursivo, devolve cópia)."""
    lg = lg or lang()
    textos = textos or {}
    if eh_bilingue(obj):
        return resolve_textos(obj[lg], lg, textos)
    if isinstance(obj, dict):
        return {k: resolve_textos(v, lg, textos) for k, v in obj.items()}
    if isinstance(obj, list):
        return [resolve_textos(v, lg, textos) for v in obj]
    if isinstance(obj, str) and obj.startswith("@") and obj[1:] in textos and eh_bilingue(textos[obj[1:]]):
        return textos[obj[1:]][lg]
    return obj


def tem_bilingue(obj, textos=None):
    """O pedaço do cenas.json tem texto que muda com o idioma? (decide que cenas o kit2d renderiza 2x)"""
    textos = textos or {}
    if eh_bilingue(obj):
        return obj["en"] != obj["pt"]
    if isinstance(obj, dict):
        return any(tem_bilingue(v, textos) for v in obj.values())
    if isinstance(obj, list):
        return any(tem_bilingue(v, textos) for v in obj)
    return isinstance(obj, str) and obj.startswith("@") and obj[1:] in textos


CAMPOS_TEXTO = ("texto", "text", "texto_a", "texto_b", "total", "nome", "sub", "rotulo", "legenda")


def textos_sem_par(obj, textos=None, caminho=""):
    """Textos de tela escritos numa língua só (string comum com letra): na versão PT sairiam em inglês."""
    textos = textos or {}
    out = []
    if isinstance(obj, dict) and not eh_bilingue(obj):
        for k, v in obj.items():
            c = f"{caminho}.{k}" if caminho else k
            if k in CAMPOS_TEXTO and isinstance(v, str) and re.search(r"[A-Za-zÀ-ú]{2}", v) \
                    and not (v.startswith("@") and v[1:] in textos) and not (k == "nome" and obj.get("tipo") != "barra"):
                out.append(f"{c}='{v[:40]}'")
            else:
                out += textos_sem_par(v, textos, c)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            out += textos_sem_par(v, textos, f"{caminho}[{i}]")
    return out


def voz_valida(voz, lg):
    return voz in VOZES.get(lg, {})


def parece_portugues(texto):
    """Heurística barata para título/descrição: True se o texto parece português."""
    t = f" {str(texto or '').lower()} "
    if re.search(r"[ãõç]", t):
        return True
    pt = len(re.findall(r"\b(você|voce|não|nao|que|para|pra|com|uma|seu|sua|isso|esse|essa|mais|quando|porque|é|do|da|dos|das|no|na|os|as|um)\b", t))
    en = len(re.findall(r"\b(you|your|the|and|is|it|this|that|what|why|how|of|to|in|for|with|my|was|are|can|not|don't|it's)\b", t))
    return pt > en


# E-IDIOMA (12/12, Lucas: "testar" a volta ao português). Blocos de 2 dias a partir de 14/12: PT, PT, EN, EN, ...
# Dois dias por bloco para não coincidir com o E-APRES (par/ímpar). Só muda o que vai para o YouTube; IG/FB já é PT.
# ENCERRADO em 19/12 por decisão do Lucas (volta ao português): o teste ia até 29/12 (16 dias) e ficou com 6 (14 a 19/12).
E_IDIOMA = ("2026-12-14", 6)    # (início, dias): 14-15 PT, 16-17 EN, 18-19 PT


def bloco_idioma(d):
    """'pt' ou 'en' para o YouTube no dia d (str AAAA-MM-DD ou date); None fora do teste (vale o I1: EN)."""
    from datetime import date, timedelta
    d = date.fromisoformat(d[:10]) if isinstance(d, str) else d
    ini = date.fromisoformat(E_IDIOMA[0])
    if not ini <= d < ini + timedelta(days=E_IDIOMA[1]):
        return None
    return "pt" if ((d - ini).days // 2) % 2 == 0 else "en"


def _nasceu_pt(pasta, quando):
    """Vídeo da fase PT (pasta de VOLTA_PT em diante e sem lang_audio "en")? Sem data no nome da pasta, vale meta.lang_audio;
    sem pasta, a data de publicação. Pastas de antes de 20/12 seguem a regra antiga."""
    if pasta:
        try:
            meta = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8"))
        except Exception:
            meta = {}
        if nasce_en(pasta, meta):
            return False
        m = re.match(r"(\d{4}-\d{2}-\d{2})_", os.path.basename(os.path.normpath(pasta)))
        if m:
            return m.group(1) >= VOLTA_PT
        if meta.get("lang_audio"):
            return str(meta["lang_audio"]).lower().startswith("pt")
    return str(quando or "")[:10] >= VOLTA_PT


def arquivo_da_rede(rede, quando, pasta=None, fallback=False):
    """Qual mp4 a rede recebe. Nascido em PT (desde 20/12): upload.mp4 em todas as redes (a faixa EN do longo é áudio adicional
    do YouTube, não outro vídeo). Nascido em EN (08 a 19/12): IG/FB sempre PT; YouTube EN,
    menos nos blocos PT do E-IDIOMA (14 a 29/12).
    B2 (15/12): COM a cama é `upload_pt_yt.mp4` (E-MUSICA: o upload_pt.mp4 do IG/FB sai SEM cama, para a janela subir com áudio em alta).
    Por isso: YouTube em dia PT e o FALLBACK do IG/FB pelo Buffer (Chrome falhou, PAUTAS 15/12) usam `upload_pt_yt.mp4` quando a
    pasta o tem; sem a pasta (ou sem o arquivo), vale o upload_pt.mp4 de sempre."""
    if _nasceu_pt(pasta, quando):
        return "upload.mp4"
    yt_pt = rede == "youtube" and bloco_idioma(quando) == "pt"
    if rede in ("instagram", "facebook") or yt_pt:
        com_cama = yt_pt or fallback
        if com_cama and pasta and os.path.exists(os.path.join(pasta, "upload_pt_yt.mp4")):
            return "upload_pt_yt.mp4"
        return "upload_pt.mp4"
    return "upload.mp4"


def textos_da_rede(meta, rede, quando):
    """(titulo, descricao, comentario_fixado) da rede no dia: IG/FB e YouTube em dia PT = textos _pt (o fixado do YouTube
    PT tem `comentario_fixado_pt_yt` quando a pasta o traz); YouTube em dia EN = textos EN. B2 (15/12).
    Nascido em PT (meta.lang_audio = "pt", desde 20/12): os textos principais (titulo, descricao, comentario_fixado) em todas as redes."""
    if str(meta.get("lang_audio") or "").lower().startswith("pt"):
        return meta.get("titulo", ""), meta.get("descricao", ""), meta.get("comentario_fixado", "")
    pt = rede in ("instagram", "facebook") or bloco_idioma(quando) == "pt"
    if not pt:
        return meta.get("titulo", ""), meta.get("descricao", ""), meta.get("comentario_fixado", "")
    fix = (meta.get("comentario_fixado_pt_yt") if rede == "youtube" else None) or meta.get("comentario_fixado_pt") or ""
    return meta.get("titulo_pt") or meta.get("titulo", ""), meta.get("descricao_pt") or meta.get("descricao", ""), fix


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 2 and sys.argv[1] == "bloco_idioma":
        print(bloco_idioma(sys.argv[2]) or "en (fora do E-IDIOMA)")
