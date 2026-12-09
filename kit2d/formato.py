"""Formato do vídeo (09/12): "9:16" (shorts, padrão, tudo byte a byte como sempre) ou "16:9" (longos).
Projeto em docs/sistema/longos/motor_16x9.md. Um parâmetro só, lido (nesta ordem) de PIPO_FORMATO, do campo "formato" do topo do
WORK/cenas.json (ativa_de_work) ou do padrão "9:16". Importe ANTES de estilo/render2d; o Pool herda o ambiente.

TELA  = tamanho do vídeo de saída.
MUNDOS = tamanho do mundo desenhado por TIPO DE CENA (o desenho antigo, em px absolutos, vive na "coluna" 1080x1920):
  coluna (padrão)  1080x1920 - todos os cenários e estilos antigos (tipo B). No 16:9 a câmera mostra uma faixa de 1080x607 px
                   do mundo (escala de base TW/1080 = 1,778): é o plano médio/close; zoom 1 já enche a largura.
  largo            3413x1920 (altura do mundo mantida; 1920 x 16/9) - mídia pronta em tela cheia (tipo A) e cenários largos (tipo C).
                   Escala de base TH/1920 = 0,5625: zoom 1 mostra o mundo inteiro.
No 9:16 só existe a coluna e a escala de base é 1: nada muda.
"""
import json, os

FORMATOS = {
    "9:16": {"tela": (1080, 1920), "mundos": {"coluna": (1080, 1920)}},
    "16:9": {"tela": (1920, 1080), "mundos": {"coluna": (1080, 1920), "largo": (3413, 1920)}},
}
# Zonas (frações da TELA). legenda: faixa y, fonte, largura máxima; texto: caixa segura; pilula_y: centro da pílula de título.
ZONAS = {
    "9:16": {"legenda": {"y0": 0.60, "y1": 0.72, "fonte": 84, "larg": 0.86}, "texto": {"x0": 0.03, "x1": 0.97, "y0": 0.07, "y1": 0.84}, "pilula_y": 0.155},
    "16:9": {"legenda": {"y0": 0.80, "y1": 0.93, "fonte": 64, "larg": 0.70}, "texto": {"x0": 0.05, "x1": 0.95, "y0": 0.06, "y1": 0.78}, "pilula_y": 0.10},
}
# régua da Pipo no 16:9 (fração da altura da tela): 0,18 a 0,35 (LP3)
REGUA_PIPO = {"9:16": (0.07, 0.20), "16:9": (0.18, 0.35)}


def formato_atual():
    f = os.environ.get("PIPO_FORMATO", "9:16")
    return f if f in FORMATOS else "9:16"


def ativa(formato):
    """Fixa o formato no ambiente (antes de importar estilo/render2d). Devolve o formato válido."""
    if formato not in FORMATOS:
        raise SystemExit(f"formato '{formato}' não existe. Use: {', '.join(FORMATOS)}")
    os.environ["PIPO_FORMATO"] = formato
    _recalcula()
    return formato


def ativa_de_work(work):
    """Lê o campo "formato" do topo de WORK/cenas.json e ativa (PIPO_FORMATO já definido no ambiente tem prioridade)."""
    if "PIPO_FORMATO" in os.environ:
        return formato_atual()
    f = None
    for arq in ("cenas.json", "capitulos.json"):      # longo: o capitulos.json também traz "formato"
        try:
            f = json.load(open(os.path.join(work, arq), encoding="utf-8")).get("formato")
        except (OSError, ValueError, AttributeError):
            f = None
        if f:
            break
    return ativa(f or "9:16")


def _recalcula():
    global FORMATO, TW, TH, MUNDOS, ZONA
    FORMATO = formato_atual()
    TW, TH = FORMATOS[FORMATO]["tela"]
    MUNDOS = FORMATOS[FORMATO]["mundos"]
    ZONA = ZONAS[FORMATO]


_recalcula()


def mundo_dims(nome):
    """(largura, altura) do mundo `nome` neste formato. Mundo que o formato não tem cai na coluna."""
    return MUNDOS.get(nome, MUNDOS["coluna"])


def escala_base(nome):
    """Escala de base mundo -> tela (com zoom de câmera 1). Coluna no 9:16 = 1,0 (idêntico ao motor antigo)."""
    w, h = mundo_dims(nome)
    return TW / w if nome == "coluna" else TH / h


def ky(nome="coluna"):
    """Fator vertical mundo(fração da altura) -> tela(fração da altura) com zoom 1: 1,0 no 9:16; no 16:9 a coluna mostra só 607 px de 1920 (3,16)."""
    w, h = mundo_dims(nome)
    return h * escala_base(nome) / TH


def mundo_da_cena(d):
    """Mundo de uma cena (dict do cenas.json). No 9:16 sempre coluna. No 16:9: campo "mundo", ou "largo" se tem fundo_foto, senão coluna."""
    if FORMATO == "9:16":
        return "coluna"
    m = d.get("mundo")
    if m is None:
        m = "largo" if d.get("fundo_foto") else "coluna"
    if m not in MUNDOS:
        raise SystemExit(f"mundo '{m}' não existe no formato {FORMATO}. Use: {', '.join(MUNDOS)}")
    return m
