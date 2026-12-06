"""Estilo caderno_checklist: folha de caderno quadriculado (margem vermelha, espiral), titulo com marca-texto, lista com caixinhas desenhadas
a mao que se marcam com traco de caneta aparecendo aos poucos (um item por vez), fita washi, clipe, post-it e adesivos com sombra.
A Pipo e' o modelo de sempre, de pe sobre uma regua amarela apoiada na folha (sombra de contato), com bone de estudante.
cenas.json: cena["titulo"] (padrao "CHECKLIST"), cena["itens"] (lista de textos), cena["marca_em"] (segundo do 1o check, padrao 0.6).
Lugares: mesa (padrao) | escola (papel mais azulado)."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc, escurece, clareia

PALETA = ["#FBF7EA", "#BFD7EA", "#E8505B", "#2C3E8F", "#FFE66D", "#7FD1AE", "#F2A6C8", "#D9A441"]
FONTE = ("Fredoka", 600)
TRILHA = "procedural:ambiente_caderno"
SFX = {"risco": "procedural:riscar", "click": "procedural:click", "pagina": "procedural:pagina_pop", "folha": "procedural:folha",
       "ding": "procedural:ding", "pop": "procedural:pop", "toc": "procedural:tum"}
ACESSORIO_PIPO = "bone_estudante"
PREVIA = {"lugar": "mesa", "cena": {"titulo": "CHECKLIST", "itens": ["acordar cedo", "beber água", "sem celular"]},
          "objeto": {"tipo": "caderno_lapis", "x": 0.72, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["risco", 0.5, 0.5], ["risco", 1.4, 0.5], ["ding", 2.6, 0.3]]}
TINTA = "#2C3E8F"
GRADE = 54


def _poli(ctx, pts, cor, a=1.0):
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()


def _sombra_papel(ctx, pts, off=(8, 11), a=0.28):
    ctx.save(); ctx.translate(*off)
    for k in range(3):   # sombra macia em camadas
        ctx.save(); ctx.translate(k * 2, k * 2)
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source_rgba(0.1, 0.07, 0.03, a / 3); ctx.fill(); ctx.restore()
    ctx.restore()


def _wobble(i, k, amp=2.5):
    return math.sin(i * 12.9898 + k * 78.233) * amp


def _caixinha(ctx, x, y, s, i):
    pts = [(x + _wobble(i, 1), y + _wobble(i, 2)), (x + s + _wobble(i, 3), y + _wobble(i, 4)), (x + s + _wobble(i, 5), y + s + _wobble(i, 6)), (x + _wobble(i, 7), y + s + _wobble(i, 8))]
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill_preserve(); ctx.set_source_rgb(*hexc(TINTA)); ctx.set_line_width(6); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def _check(ctx, x, y, s, p):
    """Marca de caneta (v grande, vermelha) desenhada ate a fracao p (0..1)."""
    pts = [(x + s * 0.12, y + s * 0.55), (x + s * 0.42, y + s * 0.92), (x + s * 1.18, y - s * 0.28)]
    comp = [math.dist(pts[0], pts[1]), math.dist(pts[1], pts[2])]; tot = sum(comp); alvo = tot * max(0, min(1, p))
    if alvo <= 0:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgb(*hexc("#E8505B")); ctx.set_line_width(11)
    ctx.move_to(*pts[0])
    if alvo <= comp[0]:
        f = alvo / comp[0]; ctx.line_to(pts[0][0] + (pts[1][0] - pts[0][0]) * f, pts[0][1] + (pts[1][1] - pts[0][1]) * f)
    else:
        f = (alvo - comp[0]) / comp[1]; ctx.line_to(*pts[1]); ctx.line_to(pts[1][0] + (pts[2][0] - pts[1][0]) * f, pts[1][1] + (pts[2][1] - pts[1][1]) * f)
    ctx.stroke()


def _texto_mao(ctx, s, x, y, tam, cor=TINTA, seed=0):
    ctx.select_font_face("Fredoka", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(tam)
    cx = x
    for i, ch in enumerate(s):
        ctx.save(); ctx.translate(cx, y + _wobble(seed + i, 9, 3)); ctx.rotate(math.radians(_wobble(seed + i, 5, 3)))
        ctx.move_to(0, 0); ctx.set_source_rgb(*hexc(cor)); ctx.show_text(ch); ctx.restore()
        cx += ctx.text_extents(ch)[4]
    return cx


def _washi(ctx, x, y, w, h, ang, c1, c2):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang))
    ctx.rectangle(-w / 2 + 6, -h / 2 + 9, w, h); ctx.set_source_rgba(0.1, 0.07, 0.03, 0.22); ctx.fill()
    ctx.save(); ctx.rectangle(-w / 2, -h / 2, w, h); ctx.clip()
    ctx.set_source_rgba(*hexc(c1), 0.92); ctx.paint()
    for i in range(-int(w // 28), int(w // 28) + 2):
        ctx.move_to(i * 28 - h, h / 2); ctx.line_to(i * 28 + h, -h / 2); ctx.set_source_rgba(*hexc(c2), 0.85); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()
    for sx in (-w / 2, w / 2):   # bordas serrilhadas
        for k in range(-int(h // 14), int(h // 14) + 1):
            ctx.arc(sx, k * 14, 6, 0, math.tau); ctx.set_source_rgb(*hexc("#FBF7EA")); ctx.fill()
    ctx.restore()


def _post_it(ctx, x, y, s, ang, texto):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(ang))
    pts = [(-s / 2, -s / 2), (s / 2, -s / 2), (s / 2, s / 2 - 34), (s / 2 - 34, s / 2), (-s / 2, s / 2)]
    _sombra_papel(ctx, pts, (7, 10), 0.3)
    _poli(ctx, pts, "#FFE66D")
    _poli(ctx, [(s / 2, s / 2 - 34), (s / 2 - 34, s / 2), (s / 2 - 34, s / 2 - 34)], "#E8C84A")
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.rectangle(-s / 2, -s / 2, s, 34); ctx.fill()
    _texto_mao(ctx, texto, -s / 2 + 18, 20, 40, "#7A4A12", 3)
    ctx.restore()


def _clipe(ctx, x, y):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(8))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    def caminho():
        ctx.move_to(0, 0); ctx.line_to(0, 140); ctx.curve_to(0, 170, 44, 170, 44, 140); ctx.line_to(44, 20); ctx.curve_to(44, -12, 12, -12, 12, 20); ctx.line_to(12, 110)
    ctx.save(); ctx.translate(6, 8); caminho(); ctx.set_source_rgba(0.1, 0.07, 0.03, 0.25); ctx.set_line_width(7); ctx.stroke(); ctx.restore()
    caminho(); ctx.set_source_rgb(*hexc("#9AA3B0")); ctx.set_line_width(7); ctx.stroke()
    caminho(); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(2.5); ctx.stroke()
    ctx.restore()


def _adesivo(ctx, x, y, r, tipo, cor):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(5, 8, r + 8, 0, math.tau); ctx.set_source_rgba(0.1, 0.07, 0.03, 0.25); ctx.fill()
    ctx.arc(0, 0, r + 8, 0, math.tau); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgb(*hexc(cor)); ctx.fill()
    ctx.set_source_rgb(*hexc("#2B2B33")); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if tipo == "sorriso":
        for ex in (-r * 0.35, r * 0.35):
            ctx.arc(ex, -r * 0.2, r * 0.09, 0, math.tau); ctx.fill()
        ctx.arc(0, r * 0.05, r * 0.5, 0.25, math.pi - 0.25); ctx.stroke()
    else:
        for a in range(10):
            rr = r * (0.62 if a % 2 == 0 else 0.27)
            (ctx.move_to if a == 0 else ctx.line_to)(math.cos(a * math.pi / 5 - math.pi / 2) * rr, math.sin(a * math.pi / 5 - math.pi / 2) * rr)
        ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def _regua(ctx):
    """Regua amarela deitada na folha: o 'chao' da Pipo (borda de cima em y=1216)."""
    y0, y1 = 1216, 1306
    _sombra_papel(ctx, [(-MARG, y0), (W + MARG, y0), (W + MARG, y1), (-MARG, y1)], (0, 14), 0.38)
    _poli(ctx, [(-MARG, y0), (W + MARG, y0), (W + MARG, y1), (-MARG, y1)], "#F2C94C")
    _poli(ctx, [(-MARG, y0), (W + MARG, y0), (W + MARG, y0 + 8), (-MARG, y0 + 8)], "#FFE58A")
    _poli(ctx, [(-MARG, y1 - 8), (W + MARG, y1 - 8), (W + MARG, y1), (-MARG, y1)], "#C9A02E")
    ctx.set_source_rgba(0.3, 0.2, 0.05, 0.85); ctx.set_line_width(3)
    for i, x in enumerate(range(-200, W + 260, 18)):
        ctx.move_to(x, y1 - 8); ctx.line_to(x, y1 - 8 - (34 if i % 5 == 0 else 20)); ctx.stroke()
    ctx.select_font_face("Fredoka", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(26)
    for i, x in enumerate(range(-200, W + 260, 90)):
        ctx.move_to(x + 4, y0 + 28); ctx.show_text(str(i + 1))


def fundo(ctx, t, cena):
    lugar = cena.get("lugar") or "mesa"
    papel = "#F7FAFC" if lugar == "escola" else "#FBF7EA"
    # mesa ao redor (so aparece nos cantos) e folha de caderno
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source_rgb(*hexc("#C79A6B")); ctx.fill()
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source_rgb(*hexc(papel)); ctx.fill()
    ctx.set_source_rgba(*hexc("#8FB8DA"), 0.55); ctx.set_line_width(2.5)
    for x in range(-MARG // GRADE * GRADE, W + MARG, GRADE):
        ctx.move_to(x, -MARG); ctx.line_to(x, H + MARG); ctx.stroke()
    for y in range(-MARG // GRADE * GRADE, H + MARG, GRADE):
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.stroke()
    ctx.move_to(150, -MARG); ctx.line_to(150, H + MARG); ctx.set_source_rgba(*hexc("#E8505B"), 0.8); ctx.set_line_width(4); ctx.stroke()   # margem
    ctx.move_to(158, -MARG); ctx.line_to(158, H + MARG); ctx.set_line_width(2); ctx.stroke()
    # espiral: furos e aneis metalicos na lateral esquerda
    ctx.rectangle(-MARG, -MARG, MARG + 96, H + 2 * MARG); ctx.set_source_rgba(0.1, 0.07, 0.03, 0.10); ctx.fill()
    for y in range(70, H + 100, 120):
        ctx.arc(62, y, 20, 0, math.tau); ctx.set_source_rgb(*hexc("#7B6A55")); ctx.fill()
        ctx.arc(62, y, 15, 0, math.tau); ctx.set_source_rgb(*hexc("#C79A6B")); ctx.fill()
        ctx.move_to(-40, y + 6); ctx.curve_to(40, y - 38, 120, y - 30, 130, y + 4); ctx.set_source_rgba(0.1, 0.07, 0.03, 0.3); ctx.set_line_width(14); ctx.stroke()
        ctx.move_to(-40, y); ctx.curve_to(40, y - 42, 120, y - 34, 130, y - 2); ctx.set_source_rgb(*hexc("#B8BEC9")); ctx.set_line_width(11); ctx.stroke()
        ctx.move_to(-40, y - 3); ctx.curve_to(40, y - 45, 120, y - 37, 130, y - 5); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(3); ctx.stroke()
    # titulo com marca-texto
    titulo = str(cena.get("titulo") or "CHECKLIST").upper()
    ctx.select_font_face("Fredoka", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(104)
    tw = ctx.text_extents(titulo)[4]
    ctx.save(); ctx.translate(210, 200); ctx.rotate(math.radians(-1.5))
    ctx.rectangle(-12, -34, tw + 40, 62); ctx.set_source_rgba(*hexc("#FFE66D"), 0.9); ctx.fill()
    _texto_mao(ctx, titulo, 0, 0, 104, TINTA, 1); ctx.restore()
    # itens da lista: caixinha + texto; o check aparece em sequencia
    itens = cena.get("itens") or ["acordar cedo", "beber água", "sem celular"]
    t0 = float(cena.get("marca_em", 0.5))
    for i, it in enumerate(itens[:5]):
        y = 280 + i * 110
        _caixinha(ctx, 205, y, 66, i)
        _texto_mao(ctx, it, 320, y + 52, 62, TINTA, i * 5)
        ctx.move_to(318, y + 74); ctx.line_to(1010, y + 76 + _wobble(i, 4, 3)); ctx.set_source_rgba(*hexc(TINTA), 0.25); ctx.set_line_width(3); ctx.stroke()
        _check(ctx, 205, y, 66, (t - (t0 + i * 0.9)) / 0.4)
    # papelaria: washi, clipe, post-it, adesivos
    _post_it(ctx, 935, 175, 180, 6, "dica!")
    _washi(ctx, 935, 80, 200, 54, -4, "#F2A6C8", "#FFFFFF")
    _washi(ctx, 120, 1530, 250, 54, -38, "#7FD1AE", "#FFFFFF")
    _clipe(ctx, 1000, 560)
    _adesivo(ctx, 250, 1480, 62, "sorriso", "#FFD84D")
    _adesivo(ctx, 400, 1600, 48, "estrela", "#F2994A")
    _regua(ctx)
    # rabiscos de caneta na margem direita
    ctx.set_source_rgba(*hexc("#E8505B"), 0.8); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(930, 1430); ctx.curve_to(960, 1380, 1010, 1420, 985, 1470); ctx.curve_to(965, 1500, 930, 1480, 940, 1450); ctx.stroke()
    ctx.move_to(780, 1700); ctx.line_to(1010, 1690); ctx.move_to(800, 1722); ctx.line_to(1000, 1714); ctx.stroke()


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.aplica_grao(ctx, 0.35)
        K.vinheta(ctx, 0.12, (0.25, 0.15, 0.05))
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.9, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.12, (0.25, 0.15, 0.05)); ctx.restore()


# ---------------- objeto da previa: lapis deitado na folha (sombra projetada), borracha e ponta de grafite
def caderno_lapis(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, 20); ctx.rotate(math.radians(-14))
    L, h = 470, 44
    ctx.save(); ctx.translate(14, 20); ctx.rectangle(-L / 2, -h / 2, L, h); ctx.set_source_rgba(0.1, 0.07, 0.03, 0.32); ctx.fill(); ctx.restore()
    corpo = [(-L / 2 + 70, -h / 2), (L / 2 - 90, -h / 2), (L / 2 - 90, h / 2), (-L / 2 + 70, h / 2)]
    _poli(ctx, corpo, "#F2C94C")
    ctx.rectangle(-L / 2 + 70, -h / 2, L - 160, 12); ctx.set_source_rgba(1, 1, 0.8, 0.55); ctx.fill()
    ctx.rectangle(-L / 2 + 70, h / 2 - 12, L - 160, 12); ctx.set_source_rgba(0.5, 0.3, 0.0, 0.35); ctx.fill()
    ctx.rectangle(-L / 2 + 70, -h / 2 + 12, L - 160, 20); ctx.set_source_rgba(0.9, 0.7, 0.2, 0.5); ctx.fill()
    _poli(ctx, [(L / 2 - 90, -h / 2), (L / 2 - 90, h / 2), (L / 2, 0)], "#E6C9A0")          # madeira apontada
    _poli(ctx, [(L / 2 - 28, -h / 2 * 0.34), (L / 2 - 28, h / 2 * 0.34), (L / 2, 0)], "#3A3A44")          # grafite
    _poli(ctx, [(-L / 2 + 28, -h / 2), (-L / 2 + 70, -h / 2), (-L / 2 + 70, h / 2), (-L / 2 + 28, h / 2)], "#B8BEC9")   # virola
    for k in range(3):
        ctx.move_to(-L / 2 + 40 + k * 10, -h / 2); ctx.line_to(-L / 2 + 40 + k * 10, h / 2); ctx.set_source_rgba(0.3, 0.3, 0.35, 0.7); ctx.set_line_width(2); ctx.stroke()
    ctx.move_to(-L / 2 + 28, -h / 2); ctx.arc(-L / 2 + 28, -h / 2 + 22, 22, -math.pi / 2, math.pi / 2); ctx.line_to(-L / 2 + 28, h / 2); ctx.close_path(); ctx.set_source_rgb(*hexc("#F2A6C8")); ctx.fill()
    ctx.rectangle(-L / 2 + 70, -h / 2, L - 160, h); ctx.set_source_rgba(0.15, 0.1, 0.05, 0.8); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    return {"corpo": (-250, -120, 250, 110)}


OBJETOS = {"caderno_lapis": caderno_lapis}
BASE_SOMBRA = {"caderno_lapis": (30, 2)}
