"""Lugares e objetos novos do estilo aquarela (H 2026-12-06, "a ultima frase da mae dele"): a COZINHA da mae (5 climas: fria, dia, noite, inverno, quente), a rua da escola
(rua_escola, rua_mudanca) e o apartamento (apto). Escolha: a PRIMEIRA palavra de cena["lugar"] antes dos ":" ("cozinha_fria: descricao"). Tudo e' mancha de agua (lav: lavagem
com borda umida escurecida, 2 camadas, gradiente e grao) + nanquim solto; respingos de tinta, papel branco nas bordas, vapor/neve/luz que se mexem.
Coordenadas de MUNDO 1080x1920. Chao da cozinha: parede ate y 1130, ladrilho em perspectiva de 1130 a 1920; pes dos personagens ~y 1250 (fundo) a 1700 (atras da mesa).
Janela da cozinha: x 700-1010, y 470-930, parapeito y 930 (superficie "parapeito"). Objetos: origem na BASE (BASE_SOMBRA) salvo os de parede (centro)."""
import math, random
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc, mix, escurece, clareia
from estilo import path_suave
import estilos.aquarela as A
from estilos.aquarela import mancha, nanquim, _espalha

CLIMAS = {   # parede, parede2, chao, chao2, ceu, luz
    "fria": dict(p="#BFCBE0", p2="#9FB0D4", c="#B9C0CE", c2="#A3ABC0", ceu="#B9C4D8", janela="nublado"),
    "dia": dict(p="#F3E0BB", p2="#F2C9A0", c="#E7C79A", c2="#D9B07C", ceu="#A9D2EE", janela="sol"),
    "noite": dict(p="#7F89BE", p2="#5E6BA6", c="#7A82B4", c2="#646CA0", ceu="#27306A", janela="lua"),
    "inverno": dict(p="#E7D9C9", p2="#D8C6B4", c="#CDBBA6", c2="#BBA78F", ceu="#C9D3DF", janela="neve"),
    "quente": dict(p="#F8CF93", p2="#F2A877", c="#EDB27A", c2="#DE9A62", ceu="#FBE2A4", janela="sol"),
}
LUGARES = ("cozinha_fria", "cozinha_dia", "cozinha_noite", "cozinha_inverno", "cozinha_quente", "rua_escola", "rua_mudanca", "apto")
NANQ = A.NANQUIM


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else None


def _c(c):
    return hexc(c) if isinstance(c, str) else c


def _sub(pts, passo=120):
    """Subdivide um poligono fechado (cantos continuam retos no catmull-rom)."""
    out = []
    for i, (a, b) in enumerate(zip(pts, pts[1:] + pts[:1])):
        n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) // passo))
        out += [(a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n) for j in range(n)]
    return out


OPACO = [False]      # objetos (nao o fundo) preenchem antes com papel opaco: o que esta atras nao transparece


def lav(ctx, pts, cor, seed, alpha=0.6, k=1.0, grao=True, borda=0.8, amp=6, grad=0.22, op=True):
    """Lavagem de aquarela num poligono: 3 camadas deslocadas (pigmento irregular), gradiente claro->escuro, grao e borda umida escurecida."""
    cor = _c(cor); rnd = random.Random(seed)
    base = _sub(pts)
    base = [(x + rnd.uniform(-amp, amp), y + rnd.uniform(-amp, amp)) for x, y in base]
    a = alpha * (0.5 + 0.5 * k)
    if OPACO[0] and op:
        path_suave(ctx, base, True); ctx.set_source_rgba(*hexc("#FBF7EE"), min(1.0, k * 1.6)); ctx.fill()
    for i in range(2):
        q = [(x + rnd.uniform(-amp * 1.5, amp * 1.5), y + rnd.uniform(-amp * 1.5, amp * 1.5)) for x, y in base]
        path_suave(ctx, q, True); ctx.set_source_rgba(*cor, a * (0.5 if i else 0.75)); ctx.fill()
    path_suave(ctx, base, True); ctx.set_source_rgba(*cor, a * 0.55); ctx.fill_preserve()
    ys = [p[1] for p in base]; y0, y1 = min(ys), max(ys)
    ctx.save(); ctx.clip()
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *escurece(cor, grad), 0.30 * a); g.add_color_stop_rgba(1, *mix(cor, (1, 1, 1), 0.35), 0.30 * a)
    ctx.set_source(g); ctx.paint()
    if grao:
        K.aplica_grao(ctx, 0.42)
    ctx.restore()
    if borda:
        path_suave(ctx, base, True); ctx.set_source_rgba(*escurece(cor, 0.24), a * borda); ctx.set_line_width(3.2); ctx.stroke()


def ret(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def traco(ctx, pts, lw=4.2, seed=1, alpha=0.9, lac=True):
    nanquim(ctx, pts, lw, seed, alpha, lac)


def contorno(ctx, pts, lw=4.2, seed=1, alpha=0.9):
    nanquim(ctx, pts + [pts[0]], lw, seed, alpha, True)


def respingos(ctx, seed, n, caixa, cores):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.uniform(caixa[0], caixa[2]), rnd.uniform(caixa[1], caixa[3]); r = rnd.uniform(3, 11)
        c = _c(rnd.choice(cores)); ctx.arc(x, y, r, 0, math.tau); ctx.set_source_rgba(*c, rnd.uniform(0.35, 0.7)); ctx.fill()


def _texto(ctx, s, x, y, tam, cor, a=1.0):
    ctx.save(); ctx.select_font_face("Fredoka", 0, 1); ctx.set_font_size(tam)
    e = ctx.text_extents(s); ctx.move_to(x - (e.width / 2 + e.x_bearing), y); ctx.set_source_rgba(*_c(cor), a); ctx.show_text(s); ctx.restore()


def _elipse(ctx, x, y, rx, ry, cor, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore(); ctx.set_source_rgba(*_c(cor), a); ctx.fill()


def vapor(ctx, x, y, t, seed, n=3, alt=170, a=0.45):
    for i in range(n):
        ph = (t * 0.45 + i / n + seed * 0.13) % 1.0
        xx = x + (i - 1) * 26 + math.sin(t * 2 + i + seed) * 12 * ph
        ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(xx, y - ph * 40); ctx.curve_to(xx - 20, y - ph * 40 - alt * 0.35, xx + 22, y - ph * 40 - alt * 0.7, xx - 4, y - ph * 40 - alt)
        ctx.set_source_rgba(1, 1, 1, a * (1 - ph)); ctx.set_line_width(11 * (1 - ph * 0.5)); ctx.stroke(); ctx.restore()


# ====================================================================== COZINHA
def _janela(ctx, t, cl, k):
    x0, y0, x1, y1 = 700, 470, 1010, 930
    lav(ctx, ret(x0, y0, x1, y1), cl["ceu"], 301, 0.85, k, borda=0.5)
    j = cl["janela"]
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    if j == "sol":
        mancha(ctx, 920, 590, 70, 70, "#FBE27A", 302, 0.9, k, grao=False)
        mancha(ctx, 790, 700, 110, 40, "#FFFFFF", 303, 0.7, k, grao=False)
        mancha(ctx, 880, 860, 200, 90, "#A9D49B", 304, 0.6, k)
    elif j == "nublado":
        mancha(ctx, 800, 590, 130, 50, "#8D98B2", 302, 0.55, k); mancha(ctx, 930, 700, 120, 45, "#9AA5BC", 303, 0.55, k)
        mancha(ctx, 860, 880, 210, 70, "#9FAFA6", 304, 0.5, k)
    elif j == "lua":
        mancha(ctx, 930, 590, 52, 52, "#F7EAB0", 302, 0.95, k, grao=False)
        for i in range(9):
            x = 730 + (i * 71) % 250; y = 520 + (i * 53) % 300; s = 4 + (i % 3) * 2
            ctx.set_source_rgba(1, 0.95, 0.75, 0.55 + 0.35 * math.sin(t * 2 + i)); ctx.rectangle(x, y, s, s); ctx.fill()
        mancha(ctx, 860, 900, 220, 70, "#18204E", 304, 0.7, k)
    elif j == "neve":
        mancha(ctx, 850, 640, 170, 70, "#DDE3EC", 302, 0.7, k); mancha(ctx, 880, 880, 220, 80, "#F4F6FA", 304, 0.85, k)
        for i in range(34):               # flocos caindo (3 profundidades)
            sp = 55 + (i % 3) * 30; xx = x0 + ((i * 97 + 31) % 300) + math.sin(t * 1.3 + i) * 14; yy = y0 + ((t * sp + i * 41) % (y1 - y0))
            ctx.arc(xx, yy, 3 + (i % 3) * 1.5, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.92); ctx.fill()
    ctx.restore()
    traco(ctx, [(x0, y0), (x1, y0 - 4), (x1 + 3, y1), (x0 - 2, y1 + 4), (x0, y0)], 6, 311)
    traco(ctx, [(855, y0), (857, y1)], 5, 312); traco(ctx, [(x0, 700), (x1, 696)], 5, 313)
    lav(ctx, ret(x0 - 30, y1, x1 + 30, y1 + 36), "#F6EEDF", 314, 0.9, k, borda=0.9, amp=3)        # parapeito
    traco(ctx, [(x0 - 30, y1 + 36), (x1 + 30, y1 + 34)], 4, 315)
    for lado, cx in ((-1, 690), (1, 1020)):                                                       # cortinas (balancam)
        sw = math.sin(t * 0.9 + lado) * 7
        pts = [(cx, 440), (cx + lado * 60 + sw, 440), (cx + lado * 78 + sw * 1.6, 700), (cx + lado * 52 + sw, 940), (cx, 940)]
        lav(ctx, pts, "#E58A7E" if cl["janela"] != "lua" else "#8C6AA8", 316 + lado, 0.7, k, amp=3)
        for q in range(3):
            traco(ctx, [(cx + lado * (14 + q * 16), 450), (cx + lado * (22 + q * 18) + sw, 700), (cx + lado * (12 + q * 14) + sw * .6, 930)], 3, 320 + q + lado * 5, 0.55, False)


def cozinha(ctx, t, cena, clima):
    cl = CLIMAS[clima]; k = _espalha(t, 0.0, 1.2)
    A._papel(ctx)
    lav(ctx, [(34, 60), (1046, 48), (1050, 1146), (28, 1150)], cl["p"], 201, 0.78, k, amp=9, grad=0.3)                      # parede
    mancha(ctx, 360, 380, 330, 260, cl["p2"], 202, 0.32, k); mancha(ctx, 850, 250, 260, 200, mix(_c(cl["p2"]), (1, 1, 1), 0.3), 203, 0.28, k)
    traco(ctx, [(34, 60), (500, 52), (1046, 48)], 3.2, 204, 0.5)
    # porta
    lav(ctx, ret(470, 400, 660, 1136), "#B47A52" if clima != "noite" else "#4F4A78", 210, 0.8, k, amp=3)
    contorno(ctx, ret(470, 400, 660, 1136), 5, 211)
    contorno(ctx, ret(500, 440, 630, 700), 3.4, 212, 0.7); contorno(ctx, ret(500, 740, 630, 1060), 3.4, 213, 0.7)
    _elipse(ctx, 626, 800, 11, 11, "#E8C25A", 0.95); traco(ctx, [(615, 800), (637, 800)], 3, 214, 0.8, False)
    _janela(ctx, t, cl, k)
    # bancada (esquerda): armario alto, azulejo, pia e fogao
    lav(ctx, ret(46, 300, 430, 560), "#E8D3B4" if clima != "noite" else "#6A72A8", 220, 0.82, k, amp=3)
    contorno(ctx, ret(46, 300, 430, 560), 5, 221); traco(ctx, [(238, 304), (240, 556)], 3.6, 222)
    for x in (214, 262):
        _elipse(ctx, x, 540, 6, 6, "#4A3A3A", 0.8)
    lav(ctx, ret(46, 700, 430, 830), "#CFE4EE" if clima != "noite" else "#7C93C4", 223, 0.6, k, amp=3)                      # azulejo
    for i in range(9):
        traco(ctx, [(46 + i * 43, 702), (46 + i * 43 + 2, 828)], 2.2, 224 + i, 0.4, False)
    for j in range(3):
        traco(ctx, [(46, 702 + j * 42), (430, 704 + j * 42)], 2.2, 240 + j, 0.4, False)
    lav(ctx, ret(40, 830, 438, 1136), "#D9A97D" if clima != "noite" else "#58608F", 230, 0.82, k, amp=3)
    lav(ctx, ret(30, 800, 448, 840), "#8A6A55", 231, 0.88, k, amp=3, borda=1)                                                # tampo
    contorno(ctx, ret(40, 840, 438, 1136), 5, 232); traco(ctx, [(240, 842), (242, 1132)], 3.6, 233)
    for x in (206, 274):
        _elipse(ctx, x, 920, 7, 7, "#4A3A3A", 0.85)
    lav(ctx, [(70, 800), (210, 800), (200, 826), (80, 826)], "#B9C8D2", 234, 0.9, k, borda=0.9, amp=2)                       # pia
    traco(ctx, [(140, 800), (140, 740), (170, 726), (190, 744)], 5, 235)                                                      # torneira
    lav(ctx, ret(290, 804, 420, 830), "#4A4A5A", 236, 0.85, k, borda=0.9, amp=2)                                              # fogao (bocas)
    for x in (320, 392):
        traco(ctx, [(x - 24, 802), (x + 24, 802)], 4, 237 + x, 0.8, False)
    lav(ctx, [(330, 760), (400, 760), (406, 804), (324, 804)], "#9AA4B0", 238, 0.9, k, borda=1, amp=2)                       # panela
    traco(ctx, [(330, 760), (400, 760), (406, 804), (324, 804), (330, 760)], 4, 239); traco(ctx, [(406, 772), (432, 770)], 5, 243)
    vapor(ctx, 365, 752, t, 1, 3, 150, 0.5)
    # luz e clima
    if clima == "noite":
        g = cairo.RadialGradient(540, 760, 40, 540, 760, 640); g.add_color_stop_rgba(0, 1, 0.78, 0.4, 0.34); g.add_color_stop_rgba(1, 1, 0.7, 0.3, 0)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 1500); ctx.fill()
    if clima in ("dia", "quente"):    # raio de sol da janela no piso (poeira dançando)
        raio = [(710, 940), (1000, 940), (1090, 1500), (470, 1500)]
        path_suave(ctx, _sub(raio), True); ctx.set_source_rgba(1, 0.93, 0.6, 0.20 if clima == "dia" else 0.30); ctx.fill()
        for i in range(12):
            xx = 600 + (i * 83) % 380 + math.sin(t + i) * 14; yy = 1000 + (i * 71 + t * 22) % 420
            ctx.arc(xx, yy, 3.5, 0, math.tau); ctx.set_source_rgba(1, 1, 0.9, 0.55); ctx.fill()
    # piso de ladrilho em perspectiva
    lav(ctx, [(28, 1128), (1052, 1128), (1056, 1904), (24, 1910)], cl["c"], 250, 0.82, k, amp=8, grad=0.28)
    vx, vy = 540, 700
    for i in range(-5, 7):          # fileiras de ladrilhos alternados (xadrez)
        for j in range(7):
            if (i + j) % 2:
                continue
            y_a = 1130 + 790 * (j / 7.0) ** 1.35; y_b = 1130 + 790 * ((j + 1) / 7.0) ** 1.35
            xa = lambda x0, y: vx + (x0 - vx) * (y - vy) / (1130 - vy)
            quad = [(xa(540 + i * 150, y_a), y_a), (xa(540 + (i + 1) * 150, y_a), y_a), (xa(540 + (i + 1) * 150, y_b), y_b), (xa(540 + i * 150, y_b), y_b)]
            if max(p[0] for p in quad) < 20 or min(p[0] for p in quad) > 1060:
                continue
            ctx.save(); ctx.rectangle(24, 1128, 1032, 782); ctx.clip(); path_suave(ctx, _sub(quad, 400), True)
            ctx.set_source_rgba(*_c(cl["c2"]), 0.42 + 0.06 * ((i * 3 + j) % 3)); ctx.fill(); ctx.restore()
    for i in range(-5, 7):
        pts = [(vx + (540 + i * 150 - vx) * (y - vy) / (1130 - vy), y) for y in (1130, 1330, 1560, 1900)]
        pts = [(min(max(x, 30), 1050), y) for x, y in pts]
        traco(ctx, pts, 2.6, 260 + i, 0.4, True)
    for j in range(1, 7):
        y = 1130 + 790 * (j / 7.0) ** 1.35; traco(ctx, [(28, y), (500, y + 2), (1052, y)], 2.4, 280 + j, 0.4, True)
    lav(ctx, ret(28, 1120, 1052, 1160), escurece(_c(cl["c"]), 0.4), 290, 0.55, k, borda=0, amp=3)      # sombra da parede no chao
    traco(ctx, [(26, 1132), (500, 1128), (1054, 1132)], 5, 291)
    respingos(ctx, 295, 18, (40, 90, 1040, 1100), [cl["p2"], "#E58A7E", "#9CCBE8"])
    respingos(ctx, 296, 10, (40, 1700, 1040, 1890), [cl["c2"], "#B9A3C9"])


def cozinha_frente(ctx, t, cena, clima):
    """Primeiro plano: bordas de piso mais escuras (pigmento acumulado), gotas de tinta e papel branco nos cantos."""
    k = _espalha(t, 0.3, 1.0); cl = CLIMAS[clima]
    mancha(ctx, 130, 1865, 270, 80, escurece(_c(cl["c2"]), 0.15), 400, 0.5, k, grao=False)
    mancha(ctx, 960, 1870, 240, 70, escurece(_c(cl["c2"]), 0.15), 401, 0.5, k, grao=False)
    lav(ctx, [(60, 1790), (1020, 1780), (1030, 1880), (50, 1890)], "#B8433E" if clima != "noite" else "#8C5A8A", 403, 0.55, k, borda=0.6, amp=5, op=False)     # tapete de trapo no piso
    for i in range(9):
        traco(ctx, [(90 + i * 110, 1800), (96 + i * 110, 1872)], 3.4, 410 + i, 0.35, False)
    respingos(ctx, 402, 7, (20, 1780, 1060, 1900), [escurece(_c(cl["c2"]), 0.2), "#7B6A8A"])


# ====================================================================== RUA
def rua(ctx, t, cena, tag):
    mud = tag == "rua_mudanca"; k = _espalha(t, 0.0, 1.2)
    A._papel(ctx)
    lav(ctx, [(30, 40), (1050, 34), (1052, 700), (26, 690)], "#BFC9D8" if mud else "#A9D2EE", 501, 0.75, k, amp=9)
    mancha(ctx, 260, 250, 190, 70, "#FFFFFF", 502, 0.7, k, grao=False); mancha(ctx, 800, 360, 170, 60, "#FFFFFF", 503, 0.7, k, grao=False)
    if not mud:
        mancha(ctx, 900, 180, 80, 80, "#FBE27A", 504, 0.85, k, grao=False)
    else:
        mancha(ctx, 540, 300, 400, 120, "#9AA5BC", 505, 0.35, k)
    for i, (x, w, h, c) in enumerate(((20, 190, 300, "#E3A58E"), (880, 190, 360, "#C6A6D6"))):   # casas ao longe
        lav(ctx, ret(x, 720 - h, x + w, 720), c, 510 + i, 0.55, k, amp=4); contorno(ctx, ret(x, 720 - h, x + w, 720), 4, 512 + i)
        for j in range(2):
            contorno(ctx, ret(x + 36 + j * 80, 720 - h + 50, x + 86 + j * 80, 720 - h + 110), 3, 514 + i * 3 + j, 0.7)
    # muro da escola + portao
    lav(ctx, [(26, 640), (1054, 634), (1056, 1100), (24, 1108)], "#E8B58F" if not mud else "#C9A58E", 520, 0.82, k, amp=5)
    for r in range(7):
        traco(ctx, [(30, 690 + r * 62), (540, 692 + r * 62), (1050, 690 + r * 62)], 2.6, 530 + r, 0.4, True)
        for q in range(9):
            if r % 2 == 0:
                traco(ctx, [(60 + q * 118 + (r % 2) * 59, 690 + r * 62), (60 + q * 118 + (r % 2) * 59 + 1, 750 + r * 62)], 2.2, 540 + r * 9 + q, 0.3, False)
    lav(ctx, ret(330, 560, 750, 1104), "#6C7F9E", 550, 0.5, k, amp=3, borda=0.6)
    for i in range(14):
        x = 346 + i * 29; traco(ctx, [(x, 600 + abs(7 - i) * 6), (x + 1, 1100)], 4, 560 + i, 0.85, False)
    traco(ctx, [(330, 1100), (330, 640), (540, 540), (750, 640), (750, 1100)], 6, 575); traco(ctx, [(330, 860), (750, 858)], 4.4, 576)
    lav(ctx, ret(520, 520, 560, 560), "#6C7F9E", 577, 0.0, k, borda=0)
    traco(ctx, [(540, 470), (540, 520)], 5, 577)                                        # sino do portao (pendurado no arco)
    lav(ctx, [(505, 580), (515, 540), (540, 524), (565, 540), (575, 580)], "#E8C25A", 578, 0.95, k, amp=2, borda=1)
    contorno(ctx, [(505, 580), (515, 540), (540, 524), (565, 540), (575, 580)], 4, 579)
    _elipse(ctx, 540, 588, 9, 9, "#6B5A3A", 0.95)
    mancha(ctx, 790, 560, 70, 30, "#D95A4F", 574, 0.8, k, grao=False); traco(ctx, [(740, 470), (742, 600)], 5, 573)     # bandeirinha no mastro
    # arvore
    mancha(ctx, 120, 560, 120, 140, "#7FB77A", 580, 0.7, k); traco(ctx, [(118, 1040), (112, 800), (120, 680)], 9, 581)
    # calcada + meio-fio + rua
    lav(ctx, [(24, 1100), (1056, 1098), (1058, 1500), (22, 1506)], "#D8D2C6" if not mud else "#C3BEB4", 590, 0.85, k, amp=6)
    for i in range(1, 6):
        traco(ctx, [(vx_ := 540 + (i - 3) * 190, 1104), (540 + (i - 3) * 290, 1500)], 2.6, 600 + i, 0.4, True)
    for j in (1230, 1360):
        traco(ctx, [(26, j), (540, j + 2), (1054, j)], 2.6, 610 + j, 0.4, True)
    lav(ctx, ret(22, 1500, 1058, 1540), "#A8A39B", 620, 0.9, k, amp=3); traco(ctx, [(22, 1500), (1058, 1498)], 5, 621)
    lav(ctx, [(20, 1540), (1060, 1540), (1062, 1910), (18, 1912)], "#8F94A6", 622, 0.82, k, amp=8)
    for i in range(5):
        lav(ctx, ret(80 + i * 220, 1720, 220 + i * 220, 1748), "#F2EFE4", 630 + i, 0.8, k, amp=3, borda=0.4)
    respingos(ctx, 640, 16, (40, 60, 1040, 640), ["#9CCBE8", "#F2A7B8", "#E9D58A"])
    respingos(ctx, 641, 10, (40, 1560, 1040, 1890), ["#6B6A86", "#9CA0B8"])


def rua_frente(ctx, t, cena, tag):
    k = _espalha(t, 0.3, 1.0)
    mancha(ctx, 220, 1880, 260, 60, "#7B7C92", 700, 0.5, k, grao=False); mancha(ctx, 900, 1885, 240, 55, "#7B7C92", 701, 0.5, k, grao=False)
    respingos(ctx, 702, 6, (20, 1800, 1060, 1900), ["#6B6A86", "#9CA0B8"])


# ====================================================================== APTO (Tiago, 30 anos)
def apto(ctx, t, cena):
    k = _espalha(t, 0.0, 1.2)
    A._papel(ctx)
    lav(ctx, [(34, 60), (1046, 52), (1050, 1146), (28, 1150)], "#C7D8D6", 801, 0.8, k, amp=9, grad=0.3)
    mancha(ctx, 300, 420, 300, 240, "#A9C3CE", 802, 0.3, k)
    # janela com a cidade
    lav(ctx, ret(560, 330, 1000, 860), "#BBD6EE", 810, 0.9, k, borda=0.5)
    for i, (x, w, h, c) in enumerate(((580, 80, 200, "#D79E8A"), (670, 100, 300, "#98AAD0"), (780, 90, 220, "#E3CC8A"), (880, 100, 340, "#B99ACB"))):
        lav(ctx, ret(x, 860 - h, x + w, 860), c, 811 + i, 0.75, k, amp=3, borda=0.7)
        for j in range(int(h // 90)):
            contorno(ctx, ret(x + 20, 860 - h + 30 + j * 90, x + 44, 860 - h + 62 + j * 90), 2.6, 820 + i * 4 + j, 0.6)
    contorno(ctx, ret(560, 330, 1000, 860), 6, 830); traco(ctx, [(780, 330), (782, 860)], 5, 831)
    lav(ctx, ret(530, 860, 1030, 896), "#F6EEDF", 832, 0.9, k, borda=0.9, amp=3)
    # estante e calendario ao lado
    lav(ctx, ret(60, 380, 330, 1130), "#B88A64", 840, 0.8, k, amp=3)
    contorno(ctx, ret(60, 380, 330, 1130), 5, 841)
    for j, y in enumerate((560, 740, 920)):
        traco(ctx, [(62, y), (330, y)], 4.5, 842 + j)
        for q in range(4):
            lav(ctx, ret(80 + q * 58, y - 78 + (q % 2) * 14, 118 + q * 58, y - 4), ["#E58A7E", "#8FB7D8", "#E9D58A", "#9CCB8C"][(q + j) % 4], 850 + j * 4 + q, 0.8, k, amp=2, borda=0.9)
    # piso de madeira
    lav(ctx, [(28, 1128), (1052, 1128), (1056, 1904), (24, 1910)], "#D9B58A", 860, 0.82, k, amp=8, grad=0.28)
    for i in range(1, 9):
        y = 1130 + 780 * (i / 9.0) ** 1.4; traco(ctx, [(28, y), (540, y + 3), (1052, y)], 2.8, 861 + i, 0.4, True)
    for i in range(-4, 6):
        x0 = 540 + i * 120; traco(ctx, [(x0 * 0.5 + 270, 1130), (x0 + (x0 - 540) * 0.5, 1900)], 2.4, 880 + i, 0.3, True)
    mancha(ctx, 560, 1560, 380, 150, "#E58A7E", 890, 0.45, k)                       # tapete
    traco(ctx, [(26, 1132), (500, 1128), (1054, 1132)], 5, 891)
    lav(ctx, ret(28, 1120, 1052, 1160), "#A98A66", 892, 0.5, k, borda=0, amp=3)
    respingos(ctx, 893, 16, (40, 70, 1040, 1100), ["#9CCBE8", "#E58A7E", "#E9D58A"])


def apto_frente(ctx, t, cena):
    k = _espalha(t, 0.3, 1.0)
    mancha(ctx, 130, 1870, 280, 70, "#A98A66", 900, 0.5, k, grao=False); mancha(ctx, 950, 1875, 240, 60, "#A98A66", 901, 0.5, k, grao=False)


FUNDOS = {t_: (lambda ctx, t, cena, _t=t_: cozinha(ctx, t, cena, _t.split("_")[1])) for t_ in LUGARES if t_.startswith("cozinha")}
FUNDOS.update({"rua_escola": lambda ctx, t, c: rua(ctx, t, c, "rua_escola"), "rua_mudanca": lambda ctx, t, c: rua(ctx, t, c, "rua_mudanca"), "apto": apto})


def frente(ctx, t, cena):
    tg = tipo((cena or {}).get("lugar"))
    if not tg:
        return False
    if tg.startswith("cozinha"):
        cozinha_frente(ctx, t, cena, tg.split("_")[1])
    elif tg.startswith("rua"):
        rua_frente(ctx, t, cena, tg)
    else:
        apto_frente(ctx, t, cena)
    return True


# ====================================================================== OBJETOS (origem na base; os de parede: no centro)
def _sombra(ctx, x, y, rx, ry=None, a=0.28):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, (ry or rx * 0.18) / rx)
    mancha(ctx, 0, 0, rx, rx, "#6B6A86", int(x) % 97 + 3, a, 1.0, grao=False); ctx.restore()


def desenha_mesa_cozinha(ctx, st, t, pal, seed):
    """Mesa de cozinha em 1o plano (toalha xadrez vermelha, tampo em perspectiva). item: leite | bolo | sopa | nada. Base y=0 (no chao); tampo a ~420 px acima."""
    k = _espalha(t, 0.0, 0.8); item = st.get("item", "nada")
    _sombra(ctx, 0, -6, 560, 40, 0.3)
    lav(ctx, [(-470, -430), (470, -430), (580, -330), (-580, -330)], "#F7EBD6", seed + 1, 0.95, k, borda=1, amp=3)
    contorno(ctx, [(-470, -430), (470, -430), (580, -330), (-580, -330)], 5, seed + 2)
    for x in (-500, 500):                                          # pernas da mesa (o piso do ladrilho aparece embaixo da toalha curta)
        lav(ctx, ret(x - 22, -200, x + 22, -6), "#9A6B48", seed + 6 + x, 0.95, k, borda=1, amp=2)
    lav(ctx, [(-580, -330), (580, -330), (590, -215), (480, -190), (320, -218), (160, -192), (0, -220), (-160, -194), (-320, -219), (-480, -190), (-590, -216)], "#E36B5E", seed + 3, 0.85, k, amp=3)
    for i in range(-5, 6):                                         # xadrez: faixas claras verticais e horizontais
        lav(ctx, ret(i * 110 - 28, -330, i * 110 + 28, -205), "#FFF3E6", seed + 10 + i, 0.30, k, borda=0, amp=2, grao=False, op=False)
    for j in range(2):
        lav(ctx, ret(-575, -312 + j * 62, 575, -286 + j * 62), "#FFF3E6", seed + 30 + j, 0.28, k, borda=0, amp=2, grao=False, op=False)
    traco(ctx, [(-580, -330), (580, -330)], 5, seed + 4)
    traco(ctx, [(-590, -216), (-480, -190), (-320, -218), (-160, -192), (0, -220), (160, -192), (320, -218), (480, -190), (590, -215)], 4.5, seed + 5)
    if item == "leite":
        x = -170; lav(ctx, [(x - 46, -470), (x + 46, -470), (x + 38, -388), (x - 38, -388)], "#FFFFFF", seed + 40, 0.95, k, borda=1, amp=1.5, grao=False)
        lav(ctx, [(x - 44, -468), (x + 44, -468), (x + 42, -440), (x - 42, -440)], "#F4F1E6", seed + 41, 0.9, k, borda=0, amp=1, grao=False)
        contorno(ctx, [(x - 46, -470), (x + 46, -470), (x + 38, -388), (x - 38, -388)], 4, seed + 42)
        traco(ctx, [(x + 44, -452), (x + 82, -440), (x + 80, -412), (x + 40, -406)], 5, seed + 43)
        _elipse(ctx, x, -386, 56, 11, "#6B6A86", 0.28); vapor(ctx, x, -472, t, 2, 2, 90, 0.5)
    elif item == "bolo":
        x = 0; lav(ctx, [(x - 120, -470), (x + 120, -470), (x + 126, -392), (x - 126, -392)], "#F6D8B8", seed + 50, 0.95, k, borda=1, amp=2)
        lav(ctx, [(x - 124, -470), (x + 124, -470), (x + 118, -440), (x + 60, -428), (x, -448), (x - 60, -426), (x - 118, -442)], "#FFF4F0", seed + 51, 0.95, k, borda=0.7, amp=1.5, grao=False)
        contorno(ctx, [(x - 120, -470), (x + 120, -470), (x + 126, -392), (x - 126, -392)], 4.4, seed + 52)
        _texto(ctx, "90", x, -408, 46, "#B8433E", 0.9)
        traco(ctx, [(x, -470), (x, -520)], 7, seed + 53, 1, False); fl = math.sin(t * 9) * 4
        ctx.save(); ctx.translate(x + fl * 0.5, -540); ctx.scale(1, 1.5); mancha(ctx, 0, 0, 13, 13, "#FFD23F", seed + 54, 0.95, 1.0, grao=False); ctx.restore()
        g = cairo.RadialGradient(x, -535, 4, x, -535, 160); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.40); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0); ctx.set_source(g); ctx.rectangle(x - 170, -700, 340, 340); ctx.fill()
    elif item == "sopa":
        for x in (-230, 230):
            lav(ctx, [(x - 70, -448), (x + 70, -448), (x + 46, -388), (x - 46, -388)], "#F7F2E8", seed + 60 + x, 0.95, k, borda=1, amp=1.5, grao=False)
            _elipse(ctx, x, -446, 66, 13, "#E58A4E", 0.85); contorno(ctx, [(x - 70, -448), (x + 70, -448), (x + 46, -388), (x - 46, -388)], 4, seed + 62 + x)
            vapor(ctx, x, -452, t, x // 100, 2, 130, 0.5)
        lav(ctx, [(-34, -500), (34, -500), (40, -392), (-40, -392)], "#FFF4F0", seed + 70, 0.95, k, borda=1, amp=1.5, grao=False)      # vela 90
        contorno(ctx, [(-34, -500), (34, -500), (40, -392), (-40, -392)], 4, seed + 71); _texto(ctx, "90", 0, -430, 30, "#B8433E", 0.9)
        traco(ctx, [(0, -500), (0, -528)], 5, seed + 72, 1, False)
        ctx.save(); ctx.translate(math.sin(t * 9) * 2, -548); ctx.scale(1, 1.5); mancha(ctx, 0, 0, 10, 10, "#FFD23F", seed + 73, 0.95, 1.0, grao=False); ctx.restore()
    return {"corpo": (-580, -520, 580, 0)}


def desenha_cadeira_casaco(ctx, st, t, pal, seed):
    """Cadeira de madeira com o casaco marrom no encosto (casaco=False: so a cadeira). Base y=0."""
    k = _espalha(t, 0.0, 0.8); cas = st.get("casaco", True)
    _sombra(ctx, 0, -4, 150, 22, 0.3)
    for x in (-100, 100):
        traco(ctx, [(x, -250), (x, -4)], 11, seed + x, 0.95, False)
    lav(ctx, [(-120, -258), (120, -258), (132, -226), (-132, -226)], "#B47A52", seed + 1, 0.95, k, borda=1, amp=2)
    contorno(ctx, [(-120, -258), (120, -258), (132, -226), (-132, -226)], 4.4, seed + 2)
    for x in (-98, 98):
        traco(ctx, [(x, -258), (x, -560)], 11, seed + 3 + x, 0.95, False)
    lav(ctx, ret(-110, -560, 110, -470), "#B47A52", seed + 4, 0.95, k, borda=1, amp=2); contorno(ctx, ret(-110, -560, 110, -470), 4.4, seed + 5)
    if cas:
        lav(ctx, [(-130, -560), (130, -560), (150, -500), (166, -300), (120, -270), (60, -330), (40, -300), (-40, -330), (-120, -270), (-166, -300), (-150, -500)], "#8A5A3A", seed + 6, 0.92, k, amp=3)
        contorno(ctx, [(-130, -560), (130, -560), (150, -500), (166, -300), (120, -270), (60, -330), (40, -300), (-40, -330), (-120, -270), (-166, -300), (-150, -500)], 4.6, seed + 7)
        traco(ctx, [(0, -556), (0, -330)], 4, seed + 8, 0.7); traco(ctx, [(-120, -556), (-60, -520), (0, -556), (60, -520), (120, -556)], 4, seed + 9, 0.8)
        for q in range(3):
            _elipse(ctx, 14, -500 + q * 50, 8, 8, "#E8C25A", 0.95)
    return {"corpo": (-170, -570, 170, 0)}


def desenha_casaco_aq(ctx, st, t, pal, seed):
    """Casaco marrom visto de frente, ESTICADO (centro do desenho = origem). abre: 0..1 da gola. Mangas caidas; botoes e gola de la."""
    k = _espalha(t, 0.0, 0.6)
    corpo = [(-110, -230), (-50, -250), (0, -228), (50, -250), (110, -230), (190, -120), (210, 130), (150, 150), (126, -20), (122, 230), (-122, 230), (-126, -20), (-150, 150), (-210, 130), (-190, -120)]
    lav(ctx, corpo, "#8A5A3A", seed + 1, 0.95, k, amp=3)
    contorno(ctx, corpo, 5, seed + 2)
    lav(ctx, [(-50, -250), (0, -228), (50, -250), (70, -200), (0, -170), (-70, -200)], "#C9A27A", seed + 3, 0.95, k, amp=2, borda=1)     # gola de la
    traco(ctx, [(0, -170), (0, 228)], 4.2, seed + 4, 0.8)
    for q in range(4):
        _elipse(ctx, 22, -100 + q * 80, 11, 11, "#E8C25A", 0.95); traco(ctx, [(15, -100 + q * 80), (29, -100 + q * 80)], 2.4, seed + 5 + q, 0.7, False)
    lav(ctx, ret(-110, 40, -50, 100), "#6F4529", seed + 9, 0.7, k, amp=2, borda=0.8, op=False); lav(ctx, ret(50, 40, 110, 100), "#6F4529", seed + 10, 0.7, k, amp=2, borda=0.8, op=False)   # bolsos
    for x in (-210, 210):
        _elipse(ctx, x * 0.98, 142, 34, 26, "#F0C09A", 0.95)
    return {"corpo": (-215, -250, 215, 230)}


def desenha_relogio_aq(ctx, st, t, pal, seed):
    """Relogio de parede (centro). hora: horas decimais (21.92 = 21:55)."""
    k = _espalha(t, 0.0, 0.6); h = float(st.get("hora", 10.1)) % 12; m = (float(st.get("hora", 10.1)) % 1) * 60
    ctx.save(); mancha(ctx, 0, 0, 100, 100, "#F7F2E4", seed + 1, 0.95, k, grao=False); ctx.restore()
    ctx.set_source_rgba(*NANQ, 0.9); ctx.set_line_width(6); ctx.arc(0, 0, 98, 0, math.tau); ctx.stroke()
    for i in range(12):
        a = i * math.tau / 12; ctx.move_to(math.sin(a) * 80, -math.cos(a) * 80); ctx.line_to(math.sin(a) * 90, -math.cos(a) * 90); ctx.set_line_width(5); ctx.stroke()
    ah, am = (h + m / 60) * math.tau / 12, m * math.tau / 60
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(0, 0); ctx.line_to(math.sin(ah) * 52, -math.cos(ah) * 52); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(math.sin(am) * 76, -math.cos(am) * 76); ctx.set_line_width(6); ctx.stroke()
    _elipse(ctx, 0, 0, 8, 8, "#B8433E")
    return {"corpo": (-100, -100, 100, 100)}


def desenha_calendario_aq(ctx, st, t, pal, seed):
    """Calendario de parede (centro) com o dia da semana em destaque (texto, ex.: DOM)."""
    k = _espalha(t, 0.0, 0.6)
    lav(ctx, ret(-90, -110, 90, 110), "#FFFDF6", seed + 1, 0.97, k, borda=1, amp=2, grao=False); lav(ctx, ret(-90, -110, 90, -56), "#D95A4F", seed + 2, 0.95, k, borda=1, amp=2, grao=False)
    contorno(ctx, ret(-90, -110, 90, 110), 4.6, seed + 3); _texto(ctx, st.get("texto", "DOM"), 0, -68, 38, "#FFFFFF")
    for i in range(3):
        for j in range(4):
            _elipse(ctx, -50 + j * 33, -14 + i * 36, 7, 7, "#B8B2A6", 0.6)
    _elipse(ctx, 0, 60, 26, 20, "#D95A4F", 0.35); traco(ctx, [(-26, 60), (-8, 76), (28, 40)], 5, seed + 4, 0.9, False)
    return {"corpo": (-90, -110, 90, 110)}


def desenha_bengala_aq(ctx, st, t, pal, seed):
    """Bengala de madeira com punho curvo (origem na ponta de baixo; 330 px = 86 cm)."""
    k = _espalha(t, 0.0, 0.5)
    _sombra(ctx, 6, 0, 40, 8, 0.3)
    traco(ctx, [(0, 0), (0, -240), (0, -320)], 11, seed + 1, 0.97, False)
    traco(ctx, [(0, -320), (24, -346), (58, -338), (64, -304)], 11, seed + 2, 0.97, False)
    traco(ctx, [(0, 0), (0, -318)], 6, seed + 3, 0.9, False); ctx.set_source_rgba(0.72, 0.5, 0.32, 0.9); ctx.set_line_width(7); ctx.move_to(0, -2); ctx.line_to(0, -318); ctx.stroke()
    _elipse(ctx, 0, -4, 9, 5, "#3A3A3A", 0.9)
    return {"corpo": (-20, -350, 70, 0)}


def desenha_mochila_aq(ctx, st, t, pal, seed):
    k = _espalha(t, 0.0, 0.6); _sombra(ctx, 0, -2, 100, 16, 0.32)
    lav(ctx, [(-80, -20), (80, -20), (92, -130), (60, -176), (-60, -176), (-92, -130)], "#E58A4E", seed + 1, 0.92, k, amp=3)
    contorno(ctx, [(-80, -20), (80, -20), (92, -130), (60, -176), (-60, -176), (-92, -130)], 4.6, seed + 2)
    lav(ctx, [(-56, -90), (56, -90), (60, -34), (-60, -34)], "#C9692F", seed + 3, 0.9, k, amp=2); contorno(ctx, [(-56, -90), (56, -90), (60, -34), (-60, -34)], 3.6, seed + 4, 0.8)
    traco(ctx, [(-20, -176), (-24, -204), (24, -204), (20, -176)], 6, seed + 5, 0.9, False)
    return {"corpo": (-95, -205, 95, 0)}


def desenha_prato_aq(ctx, st, t, pal, seed):
    k = _espalha(t, 0.0, 0.5)
    mancha(ctx, 0, 0, 62, 62, "#FFFFFF", seed + 1, 0.95, k, grao=False)
    ctx.set_source_rgba(*NANQ, 0.9); ctx.set_line_width(4.5); ctx.arc(0, 0, 60, 0, math.tau); ctx.stroke(); ctx.set_line_width(3); ctx.arc(0, 0, 38, 0, math.tau); ctx.stroke()
    return {"corpo": (-62, -62, 62, 62)}


def desenha_balao_aq(ctx, st, t, pal, seed):
    """Balao de voz (centro). forma: bronca (vermelho rabiscado, sem palavras) | nome (vermelho com TIAGO!) | eco (azul claro, te vejo amanha) | coracao (coracao de cachecol)."""
    f = st.get("forma", "bronca"); k = _espalha(t, 0.0, 0.4); tr = math.sin(t * 38) * 4 if f in ("bronca", "nome") else 0
    ctx.save(); ctx.translate(tr, 0)
    if f == "coracao":
        cor = "#E0524A"; pts = [(0, 100), (-130, -10), (-120, -80), (-60, -110), (0, -60), (60, -110), (120, -80), (130, -10)]
        lav(ctx, pts, cor, seed + 1, 0.9, k, amp=4); contorno(ctx, pts, 5, seed + 2)
        for q in range(-3, 4):
            traco(ctx, [(q * 30, -60 + abs(q) * 10), (q * 24, 70 - abs(q) * 18)], 3.6, seed + 10 + q, 0.55, False)
        ctx.restore(); return {"corpo": (-140, -115, 140, 105)}
    cor = {"bronca": "#D9473F", "nome": "#D9473F", "eco": "#CFE3F6"}[f]
    pts = [(-170, -20), (-150, -90), (-60, -120), (40, -125), (140, -95), (175, -20), (150, 60), (60, 85), (-10, 150), (-30, 80), (-110, 70)]
    lav(ctx, pts, cor, seed + 1, 0.92, k, amp=4, grad=0.15); contorno(ctx, pts, 5, seed + 2)
    if f == "bronca":
        rnd = random.Random(seed)
        for i in range(5):
            y = -80 + i * 32; traco(ctx, [(-120 + rnd.uniform(-8, 8), y), (-60, y - 16), (0, y + 14), (60, y - 14), (120 + rnd.uniform(-8, 8), y + 6)], 5, seed + 20 + i, 0.9, False)
    elif f == "nome":
        _texto(ctx, "TIAGO!", 0, 2, 74, "#FFFFFF")
    else:
        _texto(ctx, "Te vejo", 0, -22, 42, "#4A6FA5"); _texto(ctx, "amanhã", 0, 30, 42, "#4A6FA5")
        for r_, a_ in ((200, 0.5), (232, 0.3), (264, 0.15)):               # ondas de som (a frase ecoa na cabeca dele)
            ctx.set_source_rgba(0.29, 0.44, 0.65, a_ * (0.6 + 0.4 * math.sin(t * 6))); ctx.set_line_width(5); ctx.arc(0, 10, r_, math.radians(200), math.radians(340)); ctx.stroke()
    ctx.restore()
    return {"corpo": (-180, -130, 180, 150)}


def desenha_caminhao_aq(ctx, st, t, pal, seed):
    """Caminhao de mudanca de lado, de frente para a ESQUERDA, com o amigo acenando na janela (origem: chao entre as rodas)."""
    k = _espalha(t, 0.0, 0.6); _sombra(ctx, 0, 0, 330, 26, 0.34); bob = math.sin(t * 14) * 2
    ctx.save(); ctx.translate(0, bob)
    lav(ctx, ret(-60, -380, 320, -60), "#F1DDB8", seed + 1, 0.95, k, amp=3, borda=1); contorno(ctx, ret(-60, -380, 320, -60), 5, seed + 2)
    lav(ctx, [(0, -150), (230, -150), (230, -110), (0, -110)], "#D9564A", seed + 11, 0.8, k, amp=2, op=False)             # sofa pintado no caminhao (mudanca)
    lav(ctx, [(10, -230), (60, -230), (60, -150), (10, -150)], "#D9564A", seed + 12, 0.8, k, amp=2, op=False); lav(ctx, [(170, -230), (220, -230), (220, -150), (170, -150)], "#D9564A", seed + 13, 0.8, k, amp=2, op=False)
    lav(ctx, [(60, -215), (170, -215), (170, -150), (60, -150)], "#E58A7E", seed + 14, 0.8, k, amp=2, op=False)
    traco(ctx, [(-60, -250), (320, -250)], 3, seed + 3, 0.5, False)
    cab = [(-300, -60), (-300, -200), (-240, -280), (-80, -290), (-60, -290), (-60, -60)]
    lav(ctx, cab, "#D9564A", seed + 4, 0.92, k, amp=3, borda=1); contorno(ctx, cab, 5, seed + 5)
    lav(ctx, [(-280, -210), (-236, -266), (-98, -270), (-98, -210)], "#BFDDF0", seed + 6, 0.95, k, amp=2, borda=1, grao=False); contorno(ctx, [(-280, -210), (-236, -266), (-98, -270), (-98, -210)], 4, seed + 7)
    ctx.save(); ctx.rectangle(-270, -262, 170, 50); ctx.clip()                       # amigo na janela, acenando
    _elipse(ctx, -190, -214, 44, 52, "#F0C09A"); _elipse(ctx, -190, -256, 46, 26, "#E8A64E"); _elipse(ctx, -208, -232, 5, 6, "#2B2B3A"); _elipse(ctx, -172, -232, 5, 6, "#2B2B3A")
    ctx.restore()
    aw = math.sin(t * 8) * 0.5; ctx.save(); ctx.translate(-130, -214); ctx.rotate(aw); _elipse(ctx, 0, -30, 12, 28, "#F0C09A"); ctx.restore()
    for x in (-190, 40, 240):
        _elipse(ctx, x, -34, 46, 46, "#3F3F4C", 0.95); ctx.set_source_rgba(*NANQ, 0.9); ctx.set_line_width(5); ctx.arc(x, -34, 46, 0, math.tau); ctx.stroke(); _elipse(ctx, x, -34, 18, 18, "#C9C9D6", 0.95)
    traco(ctx, [(-306, -80), (330, -80)], 5, seed + 8, 0.7, False)
    ctx.restore()
    return {"corpo": (-310, -390, 330, 12)}


def desenha_sofa_aq(ctx, st, t, pal, seed):
    """Sofa em 1o plano (so o braco e o encosto aparecem em cima da base): origem no chao, centro."""
    k = _espalha(t, 0.0, 0.7); _sombra(ctx, 0, -4, 520, 36, 0.3)
    lav(ctx, [(-520, -90), (520, -90), (520, -330), (-520, -330)], "#7FA39A", seed + 1, 0.9, k, amp=4); contorno(ctx, [(-520, -90), (520, -90), (520, -330), (-520, -330)], 5, seed + 2)
    lav(ctx, [(-560, -110), (-440, -110), (-440, -250), (-560, -250)], "#6B8F86", seed + 3, 0.9, k, amp=3); contorno(ctx, [(-560, -110), (-440, -110), (-440, -250), (-560, -250)], 4.6, seed + 4)
    lav(ctx, [(440, -110), (560, -110), (560, -250), (440, -250)], "#6B8F86", seed + 5, 0.9, k, amp=3); contorno(ctx, [(440, -110), (560, -110), (560, -250), (440, -250)], 4.6, seed + 6)
    return {"corpo": (-560, -330, 560, 0)}


def _desenha_dummy(ctx, st, t, pal, seed):
    return {"corpo": (0, 0, 1, 1)}


def _opaco(fn):
    def w(ctx, st, t, pal, seed):
        OPACO[0] = True
        try:
            return fn(ctx, st, t, pal, seed)
        finally:
            OPACO[0] = False
    return w


OBJETOS = {k[8:]: _opaco(v) for k, v in list(globals().items()) if k.startswith("desenha_") and k != "_desenha_dummy"}
BASE_SOMBRA = {"mesa_cozinha": (0, 400), "cadeira_casaco": (0, 140), "bengala_aq": (0, 20), "mochila_aq": (0, 90), "caminhao_aq": (0, 300), "sofa_aq": (0, 500)}
