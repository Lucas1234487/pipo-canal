"""LEGENDA karaokê: tamanho, posição POR TRECHO e cores POR VÍDEO (pedido do Lucas, 07/12, ao ver os 1ºs shorts em inglês):
"As legendas estão muito grandes e estão no meio da tela, isso atrapalha a visualização. Elas podem ser dinâmicas. Quem produz
o JSON (a decupagem) pode dizer onde vai a legenda para não ocupar a tela. Gosto do estilo e das cores; as cores também podem
contrastar com o tema, uma coisa diferente."

Fonte única da verdade para quem DESENHA (kit/compose.py) e para quem PROTEGE a faixa (kit2d/moldes C/H/M, kit2d/render2d.py,
kit/decupagem.py, kit/qa_check.py). Formato em docs/sistema/roteiro/decupagem.md, seção "Legenda: onde e de que cor".

  decupagem.json, no topo:   "legenda_cores": {"ativa": "#FFD61E", "base": "#FFFFFF", "contorno": "#1A0824"}   (opcional)
  em cada trecho:            "legenda": {"y": 0.30, "motivo": "..."}  ou  {"y": "topo"} / {"y": "baixo"}  ou só "topo"/"baixo"
Sem decupagem ou sem a chave: "baixo" (y 0,76), acima da interface dos Shorts. Vídeos antigos da fila caem nesse padrão.
"""
import json, os, sys

OH = 1920.0
TAM = 60                    # px a 1080x1920 (era 84 até 07/12)
CONTORNO = 8                # px (era 11): proporcional ao tamanho
LARG_MAX = 0.80             # largura máxima do bloco (fração da largura); acima disso o compose quebra/encolhe
MEIA = (TAM * 0.75 + CONTORNO) / OH      # meia-altura da caixa que o compose grava no layout (0,0276)
FOLGA = 0.008               # folga da faixa protegida em volta da caixa
PILULA_FIM = 0.185          # pílula de texto do compose: centro y 0,155, 92 px de altura + sombra -> vai até ~0,185
TOPO = 0.23                 # logo abaixo das pílulas (0,185 + meia-altura + folga), sem colidir com elas
BAIXO = 0.76                # acima da barra de título/descrição dos Shorts (abaixo de ~0,80)
ATALHOS = {"topo": TOPO, "baixo": BAIXO}
Y_PADRAO = BAIXO
Y_MIN, Y_MAX = 0.13, 0.77   # centro: com a meia-altura a caixa fica em 0,10-0,80 (a zona segura do kit/qa_check.py)
MEIO = (0.40, 0.65)         # legenda no meio da tela: só com "motivo" (o decupagem.py avisa)
BOTOES_Y = 0.42             # coluna de botões dos Shorts (curtir, comentar, compartilhar): x > ~0,88, de y ~0,42 para baixo
BOTOES_X = 0.88
X_CENTRO_BOTOES = 0.46      # com a legenda na altura dos botões, o bloco anda para a esquerda: 0,06-0,86
CONTRASTE_MIN = 4.5         # razão de contraste WCAG entre o preenchimento (ativa e base) e o contorno
CORES_PADRAO = {"ativa": "#FFD61E", "base": "#FFFFFF", "contorno": "#1A0824"}   # amarelo, branco, roxo-escuro (as de sempre)


# ---------------------------------------------------------------- cores
def hex_rgb(v):
    """'#RRGGBB' ou '#RGB' -> (r, g, b). ValueError se inválido."""
    if not isinstance(v, str):
        raise ValueError(f"cor {v!r} não é texto '#RRGGBB'")
    s = v.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6 or any(c not in "0123456789abcdefABCDEF" for c in s):
        raise ValueError(f"cor '{v}' inválida (use '#RRGGBB')")
    return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))


def luminancia(rgb):
    def lin(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb[:3])
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contraste(a, b):
    """Razão de contraste WCAG (1 a 21) entre duas cores (rgb ou '#hex')."""
    la, lb = (luminancia(hex_rgb(c) if isinstance(c, str) else c) for c in (a, b))
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def valida_cores(bloco):
    """Erros do bloco legenda_cores (lista vazia = ok). None = usa o padrão."""
    if bloco is None:
        return []
    if not isinstance(bloco, dict):
        return ['legenda_cores tem que ser objeto {"ativa", "base", "contorno"}']
    erros = [f"legenda_cores: chave '{k}' desconhecida (use ativa, base, contorno)" for k in bloco if k not in CORES_PADRAO]
    cores = dict(CORES_PADRAO)
    for k in CORES_PADRAO:
        if k in bloco:
            try:
                hex_rgb(bloco[k]); cores[k] = bloco[k]
            except ValueError as e:
                erros.append(f"legenda_cores.{k}: {e}")
    if erros:
        return erros
    for k in ("ativa", "base"):
        c = contraste(cores[k], cores["contorno"])
        if c < CONTRASTE_MIN:
            erros.append(f"legenda_cores: '{k}' {cores[k]} x contorno {cores['contorno']} com contraste {c:.1f} (mínimo {CONTRASTE_MIN}): escureça o contorno ou clareie a letra")
    if contraste(cores["ativa"], cores["base"]) < 1.3:
        erros.append(f"legenda_cores: 'ativa' {cores['ativa']} quase igual à 'base' {cores['base']}: a palavra falada some no karaokê")
    return erros


def cores(decup):
    """{'ativa': rgb, 'base': rgb, 'contorno': rgb} do vídeo. Bloco inválido: ValueError (o compose recusa, não inventa)."""
    bloco = (decup or {}).get("legenda_cores") if isinstance(decup, dict) else None
    erros = valida_cores(bloco)
    if erros:
        raise ValueError("; ".join(erros))
    out = dict(CORES_PADRAO); out.update(bloco or {})
    return {k: hex_rgb(v) for k, v in out.items()}


# ---------------------------------------------------------------- posição
def y_valor(leg):
    """Centro y (fração da altura) de um bloco "legenda" de trecho, ou ValueError. None/ausente = padrão."""
    if leg is None:
        return Y_PADRAO
    v = leg.get("y") if isinstance(leg, dict) else leg
    if isinstance(v, str):
        k = v.strip().lower()
        if k not in ATALHOS:
            raise ValueError(f"legenda.y '{v}' desconhecido (use {', '.join(ATALHOS)} ou um número {Y_MIN} a {Y_MAX})")
        return ATALHOS[k]
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError('legenda tem que ser {"y": <número ou "topo"/"baixo">}')
    if not Y_MIN <= v <= Y_MAX:
        raise ValueError(f"legenda.y {v} fora de {Y_MIN}-{Y_MAX} (acima de {Y_MAX} a caixa entra na interface dos Shorts; abaixo de {Y_MIN}, na barra de cima)")
    return float(v)


def y_seguro(leg):
    """Como y_valor, mas nunca falha (o compose/motor caem no padrão; quem reprova é o decupagem.py)."""
    try:
        return y_valor(leg)
    except ValueError:
        return Y_PADRAO


def _trechos(decup):
    ts = (decup or {}).get("trechos") if isinstance(decup, dict) else None
    ok = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    return sorted([t for t in ts or [] if isinstance(t, dict) and ok(t.get("inicio")) and ok(t.get("fim"))], key=lambda t: t["inicio"])


def trecho_em(decup, t):
    """O trecho em que o tempo t (s) cai: inicio <= t < fim; antes do 1º = o 1º; depois do último = o último. None sem trechos."""
    ts = _trechos(decup)
    if not ts:
        return None
    for tr in ts:
        if tr["inicio"] <= t < tr["fim"]:
            return tr
    return ts[0] if t < ts[0]["inicio"] else ts[-1] if t >= ts[-1]["fim"] else min(ts, key=lambda tr: abs(tr["inicio"] - t))


def y_em(decup, t):
    tr = trecho_em(decup, t)
    return y_seguro(tr.get("legenda") if tr else None)


def faixa(y):
    """(y0, y1) protegida em volta de uma legenda centrada em y."""
    return (round(y - MEIA - FOLGA, 4), round(y + MEIA + FOLGA, 4))


def faixa_do_trecho(decup, t):
    """(y0, y1) da tela que a legenda ocupa no tempo t (com folga). Sem decupagem = faixa do padrão."""
    return faixa(y_em(decup, t))


def faixas_no_intervalo(decup, t0, t1):
    """Todas as faixas (sem repetir) dos trechos que tocam [t0, t1]: uma cena que atravessa dois trechos protege as duas."""
    ts = [tr for tr in _trechos(decup) if tr["inicio"] < t1 and tr["fim"] > t0] or [trecho_em(decup, t0)]
    out = []
    for tr in ts:
        f = faixa(y_seguro(tr.get("legenda") if tr else None))
        if f not in out:
            out.append(f)
    return out


def x_centro(y):
    """Centro x do bloco: na altura da coluna de botões dos Shorts, desloca para a esquerda."""
    return X_CENTRO_BOTOES if y + MEIA > BOTOES_Y else 0.5


def na_faixa(y0, y1, faixas):
    """True se o intervalo vertical (y0, y1) toca alguma faixa."""
    return any(not (y1 < a or y0 > b) for a, b in faixas)


def cobre(caixa, faixas, parte=1.0):
    """Maior fração vertical da caixa (x0, y0, x1, y1) coberta por uma faixa. parte=0,55 = só a metade de cima (rosto)."""
    y0, y1 = caixa[1], caixa[1] + (caixa[3] - caixa[1]) * parte
    if y1 <= y0:
        return 0.0
    return max([max(0.0, min(y1, b) - max(y0, a)) / (y1 - y0) for a, b in faixas] or [0.0])


# ---------------------------------------------------------------- arquivo
def carrega(work):
    """WORK/decupagem.json carregado, ou None (sem arquivo / JSON quebrado)."""
    if not work:
        return None
    p = os.path.join(work, "decupagem.json") if os.path.isdir(work) else work
    if not os.path.isfile(p):
        return None
    try:
        return json.load(open(p, encoding="utf-8"))
    except ValueError:
        return None


def carrega_auto():
    """Para os moldes (gen_cenas.py mora na pasta do vídeo): PIPO_WORK, a pasta do script principal ou a pasta atual."""
    main = sys.modules.get("__main__")
    for w in (os.environ.get("PIPO_WORK"), os.path.dirname(os.path.abspath(getattr(main, "__file__", "") or "")) if getattr(main, "__file__", None) else None, os.getcwd()):
        d = carrega(w)
        if d is not None:
            return d
    return None
