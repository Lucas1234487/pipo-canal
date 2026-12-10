"""Estilo infografico_vintage: cartaz informativo anos 50 impresso em papel creme envelhecido. Formas chapadas em vermelho e azul desbotados
com mostarda de apoio, retícula (halftone) nos cantos, moldura dupla, faixa de titulo, barras de grafico e icones ao fundo, seta de chamada,
numero enorme desbotado, carimbo "APROVADO" no chao e leve desalinhamento de impressao (off-register). A Pipo e' o modelo de sempre, de pe
numa plataforma azul do cartaz (sombra de contato), com canotier (chapeu de palha) vermelho e creme.
cenas.json: cena["titulo"] (padrao "QUANTO CUSTA?"), cena["numero"] (numero gigante ao fundo, padrao "R$ 5"), cena["carimbo"] (padrao "APROVADO").
Lugares (cena["lugar"]): cartaz (padrao, barras de grafico) | cidade (predios-barra) | campo (colinas e sol de icone)."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, escurece, clareia, mix
from estilo import FONT, INK, pts_elipse

PALETA = ["#F1E6C8", "#C8553D", "#2F5D7C", "#E0A93B", "#8FB3A0", "#243447", "#E4D3A6", "#A33B2A"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_infografico"
SFX = {"carimbo": "procedural:tum", "ding": "procedural:ding", "pagina": "procedural:pagina_pop", "folha": "procedural:folha",
       "click": "procedural:click", "pop": "procedural:pop", "revela": "procedural:whoosh", "risco": "procedural:riscar"}
ACESSORIO_PIPO = "canotier"
PREVIA = {"lugar": "cartaz", "objeto": {"tipo": "pilha_moedas", "x": 0.78, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["pagina", 0.2, 0.4], ["carimbo", 1.8, 0.5]]}
CREME, VERM, AZUL, MOST, VERDE, TINTA = "#F1E6C8", "#C8553D", "#2F5D7C", "#E0A93B", "#8FB3A0", "#243447"


def _txt(ctx, s, x, y, tam, cor, ancora="c", alpha=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(tam)
    xb, yb, tw, th, _, _ = ctx.text_extents(s)
    ox = {"c": -tw / 2 - xb, "l": -xb, "r": -tw - xb}[ancora]
    ctx.move_to(ox, -yb - th / 2)
    ctx.set_source_rgba(*hexc(cor), alpha); ctx.show_text(s); ctx.restore()


def _poly(ctx, pts, cor, a=1.0, contorno=None, lw=4):
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
    ctx.set_source_rgba(*hexc(cor), a)
    if contorno:
        ctx.fill_preserve(); ctx.set_source_rgba(*hexc(contorno), 0.9); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    else:
        ctx.fill()


def _reticula(ctx, cx, cy, raio, passo, cor, a=0.35, raio_pt=7):
    """Retícula de pontos que diminuem do centro para fora (halftone de grafica)."""
    n = int(raio / passo)
    for j in range(-n, n + 1):
        for i in range(-n, n + 1):
            x = i * passo + (passo / 2 if j % 2 else 0); y = j * passo * 0.87
            d = math.hypot(x, y) / raio
            if d < 1:
                ctx.arc(cx + x, cy + y, raio_pt * (1 - d) + 0.6, 0, math.tau); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()


def _icone_sol(ctx, x, y, r, cor):
    for i in range(12):
        a = i * math.tau / 12
        _poly(ctx, [(x + math.cos(a - .1) * r * 1.15, y + math.sin(a - .1) * r * 1.15), (x + math.cos(a) * r * 1.6, y + math.sin(a) * r * 1.6),
                    (x + math.cos(a + .1) * r * 1.15, y + math.sin(a + .1) * r * 1.15)], cor)
    ctx.arc(x, y, r, 0, math.tau); ctx.set_source_rgb(*hexc(cor)); ctx.fill()


def _moeda(ctx, x, y, r, cor=MOST, cifrao=True):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(0, 0, r * 0.74, 0, math.tau); ctx.set_source_rgba(*hexc(TINTA), 0.5); ctx.set_line_width(2.5); ctx.stroke()
    if cifrao:
        _txt(ctx, "$", 0, 0, r * 1.15, TINTA, alpha=0.85)
    ctx.restore()


def _barras(ctx, lugar):
    """Barras de grafico (ou predios / colinas) em pe sobre a linha do chao do cartaz, com sombra projetada para a direita."""
    cores = [VERM, AZUL, MOST, VERDE, VERM, AZUL]
    if lugar == "campo":
        for k, (x, r, c) in enumerate(((190, 210, VERDE), (620, 300, "#7FA48F"), (980, 230, VERDE))):
            ctx.save(); ctx.rectangle(-MARG, 0, W + 2 * MARG, CHAO_Y); ctx.clip()
            ctx.arc(x, CHAO_Y + 40, r, math.pi, 0); ctx.set_source_rgba(*hexc(c), 0.9); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(TINTA), 0.5); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
        _icone_sol(ctx, 860, 560, 60, MOST)
        return
    alturas = [330, 470, 250, 560, 400, 300] if lugar != "cidade" else [520, 380, 640, 330, 480, 560]
    larg = 150 if lugar != "cidade" else 170
    for i, h in enumerate(alturas):
        x = 40 + i * (larg + 18)
        _poly(ctx, [(x + 14, CHAO_Y - h + 10), (x + larg + 14, CHAO_Y - h + 10), (x + larg + 14, CHAO_Y), (x + 14, CHAO_Y)], TINTA, 0.16)   # sombra de impressao
        _poly(ctx, [(x, CHAO_Y - h), (x + larg, CHAO_Y - h), (x + larg, CHAO_Y), (x, CHAO_Y)], cores[i], 0.88, TINTA, 3.5)
        if lugar == "cidade":
            for jy in range(int(h // 90)):
                for jx in range(2):
                    _poly(ctx, [(x + 30 + jx * 70, CHAO_Y - h + 30 + jy * 90), (x + 70 + jx * 70, CHAO_Y - h + 30 + jy * 90),
                                (x + 70 + jx * 70, CHAO_Y - h + 70 + jy * 90), (x + 30 + jx * 70, CHAO_Y - h + 70 + jy * 90)], CREME, 0.75)
        else:
            _poly(ctx, [(x, CHAO_Y - h), (x + larg, CHAO_Y - h), (x + larg, CHAO_Y - h + 22), (x, CHAO_Y - h + 22)], CREME, 0.28)   # brilho de tinta na tampa
            _moeda(ctx, x + larg / 2, CHAO_Y - h - 46, 34, MOST if i % 2 == 0 else CREME, cifrao=(i % 2 == 0))                   # icone no topo


def _seta(ctx, pts_c, cor, lw=12):
    """Seta curva de cartaz (corpo grosso + cabeca triangular) ao longo de uma curva de bezier cubica pts_c = [p0,p1,p2,p3]."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts_c
    ctx.move_to(x0, y0); ctx.curve_to(x1, y1, x2, y2, x3, y3); ctx.set_source_rgba(*hexc(cor), 0.9); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    a = math.atan2(y3 - y2, x3 - x2)
    _poly(ctx, [(x3 + math.cos(a) * 36, y3 + math.sin(a) * 36), (x3 + math.cos(a + 2.4) * 34, y3 + math.sin(a + 2.4) * 34),
                (x3 + math.cos(a - 2.4) * 34, y3 + math.sin(a - 2.4) * 34)], cor, 0.9)


def _tag_lugar(cena):
    cab = (cena.get("lugar") or "").lower().split(":")[0].strip() if cena else ""
    return cab if cab in ("leitura", "barracao", "deposito") else None


def fundo(ctx, t, cena):
    if _tag_lugar(cena):          # leitura | barracao | deposito (C 06/12, Marie Curie): infografico_lugares.py
        return LG.FUNDOS[_tag_lugar(cena)](ctx, t, cena)
    lugar = (cena.get("lugar") or "cartaz")
    if lugar in ("cidade", "campo"):
        pass
    else:
        lugar = "cartaz"
    limpo = bool(cena.get("limpo"))     # cartaz sem barras, numero, seta e carimbo (10/12: close de ilusao de cor)
    K.gradiente_v(ctx, -MARG, H + MARG, "#F3E9CC", "#E8D8AE")
    _reticula(ctx, 90, 230, 330, 30, VERM, 0.20); _reticula(ctx, W - 80, 760, 300, 30, AZUL, 0.18)    # reticulas de grafica nos cantos
    if not limpo:
        _barras(ctx, lugar)
    _txt(ctx, "" if limpo else str(cena.get("numero", "R$ 5")), 540, 560, 330, AZUL, alpha=0.22)                          # numero enorme desbotado
    # faixa de titulo (fita vermelha com pontas em V) e fios duplos de moldura
    _poly(ctx, [(60, 140), (1020, 140), (1000, 200), (1020, 260), (60, 260), (80, 200)], VERM, 0.93, TINTA, 4)
    _poly(ctx, [(60, 140), (1020, 140), (1020, 150), (60, 150)], CREME, 0.35)
    tt = str(cena.get("titulo", "QUANTO CUSTA?")).upper()
    _txt(ctx, tt, 540, 203, min(96, int(96 * 14 / max(len(tt), 1))), CREME)
    _txt(ctx, str(cena.get("sub", "CURIOSIDADE EM NÚMEROS  -  EDIÇÃO ESPECIAL")), 540, 308, 30, AZUL, alpha=0.8)
    ctx.rectangle(34, 34, W - 68, H - 68); ctx.set_source_rgba(*hexc(AZUL), 0.85); ctx.set_line_width(7); ctx.stroke()
    ctx.rectangle(52, 52, W - 104, H - 104); ctx.set_source_rgba(*hexc(VERM), 0.75); ctx.set_line_width(3); ctx.stroke()
    # seta de chamada apontando do titulo para o numero
    if not limpo:
        _seta(ctx, [(880, 360), (960, 460), (930, 560), (840, 640)], VERM)
    chao = int(cena.get("chao", CHAO_Y))
    # plataforma azul do cartaz (onde todo mundo pisa): topo claro, listras de impressao
    _poly(ctx, [(-MARG, chao), (W + MARG, chao), (W + MARG, H + MARG), (-MARG, H + MARG)], AZUL, 0.92)
    _poly(ctx, [(-MARG, chao), (W + MARG, chao), (W + MARG, chao + 16), (-MARG, chao + 16)], CREME, 0.35)
    ctx.rectangle(-MARG, chao, W + 2 * MARG, 6); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.fill()
    for k in range(1, 9):
        y = chao + 16 + (k ** 1.35) * 26
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(*hexc(CREME), 0.18); ctx.set_line_width(3 + k * 0.6); ctx.stroke()
    # carimbo no chao, torto e falhado
    if limpo:
        return
    ctx.save(); ctx.translate(340, 1520); ctx.rotate(-0.21)
    sel = str(cena.get("carimbo", "APROVADO")).upper()
    ctx.rectangle(-240, -62, 480, 124); ctx.set_source_rgba(*hexc("#E8D5B0"), 0.75); ctx.set_line_width(10); ctx.stroke()
    ctx.rectangle(-226, -48, 452, 96); ctx.set_line_width(3); ctx.stroke()
    _txt(ctx, sel, 0, 2, 78, "#E8D5B0", alpha=0.8)
    ctx.restore()


def pos_camada(ctx, t, camada, cena=None):
    if _tag_lugar(cena):
        return LG.pos_camada(ctx, t, camada, cena, _tag_lugar(cena))
    if camada == "fundo":      # papel velho: grao, mancha amarelada nas bordas e vinheta quente (so no fundo: nunca recolore a Pipo)
        ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.clip(); K.aplica_grao(ctx, 1.0); ctx.restore()
        K.vinheta(ctx, 0.30, (0.35, 0.22, 0.05))
    elif camada == "primeiro_plano":    # rodape do cartaz: listra vermelha com estrelas creme, na frente de tudo (tapa o pe de quem esta atras)
        y0 = H * 0.935
        _poly(ctx, [(-MARG, y0 + 6), (W + MARG, y0 - 4), (W + MARG, H + MARG), (-MARG, H + MARG)], VERM, 0.95)
        ctx.rectangle(-MARG, y0 + 28, W + 2 * MARG, 6); ctx.set_source_rgba(*hexc(CREME), 0.8); ctx.fill()
        for i in range(9):
            cx, cy = 80 + i * 115, y0 + 80
            pts = [(cx + math.cos(a * math.pi / 5 - math.pi / 2) * (22 if a % 2 == 0 else 9), cy + math.sin(a * math.pi / 5 - math.pi / 2) * (22 if a % 2 == 0 else 9)) for a in range(10)]
            _poly(ctx, pts, CREME, 0.85)
        ctx.save(); ctx.rectangle(-MARG, y0, W + 2 * MARG, H); ctx.clip(); K.aplica_grao(ctx, 0.8); ctx.restore()


# ---------------- objeto da previa: pilha de moedas ($) em pe na plataforma, com sombra de contato
def pilha_moedas(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, 110)
    K.elipse_sombra(ctx, 6, 6, 150, 20, 0.5)
    for dx, n in ((-58, 5), (46, 8), (-6, 3)):
        for k in range(n):
            y = -k * 22 - 18
            ctx.save(); ctx.translate(dx + (3 if k % 2 else -3), y); ctx.scale(1, 0.4)
            ctx.arc(0, 0, 52, 0, math.tau); ctx.restore()
            ctx.set_source_rgb(*hexc("#B8821F")); ctx.fill()                               # borda lateral
            ctx.save(); ctx.translate(dx + (3 if k % 2 else -3), y - 12); ctx.scale(1, 0.4)
            ctx.arc(0, 0, 52, 0, math.tau); ctx.restore()
            ctx.set_source_rgb(*hexc("#E8B64A")); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(3.5); ctx.stroke()
    ctx.save(); ctx.translate(46, -8 * 22 - 28); ctx.scale(1, 0.4); _txt(ctx, "$", 0, 0, 110, TINTA, alpha=0.8); ctx.restore()
    ctx.restore()
    return {"corpo": (-150, -240, 150, 115)}


OBJETOS = {"pilha_moedas": pilha_moedas}
BASE_SOMBRA = {"pilha_moedas": (110, 150)}
from estilos import infografico_lugares as LG      # noqa: E402 (depois das funcoes que ele importa)
OBJETOS.update(LG.OBJETOS)
BASE_SOMBRA.update(LG.BASE_SOMBRA)
from estilos import enfeites_listrados as EL   # noqa: E402  (10/12: enfeites da ilusao do confete)
OBJETOS.update(EL.OBJETOS)
BASE_SOMBRA.update(EL.BASE_SOMBRA)
