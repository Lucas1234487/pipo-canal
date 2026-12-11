"""mapa_antigo: ilha 'Ata no pergaminho (H 2026-12-11, os seis meninos de Tonga, 1965-66).
Lugares (cena["lugar"], pelo prefixo): "ata:penhasco" | "ata:costa" | "ata:horta" | "mapa:..." (mar de mapa sem o galeao fixo do estilo).
Objetos: ata_* (origem = base/apoio, salvo os que flutuam). Registrados pelo mapa_antigo."""
import math, random
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc, mix, escurece, clareia
from estilo import texto, path_suave, clamp, ease_out_back
from estilos import acessorios as ACC

TINTA = hexc("#3B2A1A")
HZ = 960                                   # horizonte do penhasco
BORDA = [(600, 975), (700, 1095), (850, 1215), (930, 1385), (975, 1560), (1000, 1750), (1012, 2300)]   # borda do penhasco
TOPO_COSTA = 812                           # linha de apoio no alto do paredao (costa)
SABADO = None


def nosso(lugar):
    return str(lugar or "").split(":")[0] in ("ata", "mapa")


def _MA():
    import estilos.mapa_antigo as MA
    return MA


def _pol(ctx, pts, cor=None, a=1.0, lw=0, la=0.92):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    if cor:
        ctx.set_source_rgba(*(hexc(cor) if isinstance(cor, str) else cor), a)
        ctx.fill_preserve() if lw else ctx.fill()
    if lw:
        ctx.set_source_rgba(*TINTA, la); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def _blob(ctx, pts, cor, lw=4, a=1.0):
    path_suave(ctx, pts, True); ctx.set_source_rgba(*(hexc(cor) if isinstance(cor, str) else cor), a)
    if lw:
        ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.92); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()


def _linha(ctx, pts, cor, lw, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgba(*(hexc(cor) if isinstance(cor, str) else cor), a); ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def _traco_tubo(ctx, pts, cor, lw):
    _linha(ctx, pts, TINTA, lw + 8); _linha(ctx, pts, cor, lw)


def _el(ctx, x, y, rx, ry, cor, a=1.0, lw=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(max(0.1, rx), max(0.1, ry)); ctx.new_path(); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore()
    ctx.set_source_rgba(*(hexc(cor) if isinstance(cor, str) else cor), a)
    if lw:
        ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.92 * a); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()


def _perg(ctx):
    ctx.save(); ctx.translate(-MARG, -MARG); ctx.scale((W + 2 * MARG) / 540, (H + 2 * MARG) / 960)
    ctx.set_source_surface(_MA()._pergaminho(), 0, 0); ctx.paint(); ctx.restore()


def _veu(ctx, cor, a, y0=-MARG, y1=H + MARG):
    ctx.rectangle(-MARG, y0, W + 2 * MARG, y1 - y0); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()


def _ondas(ctx, t, x0, y0, x1, y1, seed=3, passo=44, a=0.42):
    r = random.Random(seed); j = 0; y = y0
    while y < y1:
        x = x0 + (j % 2) * 60 + r.uniform(-15, 15)
        while x < x1:
            ox = 7 * math.sin(t * 1.1 + x * 0.01 + j)
            _MA()._tinta(ctx, [(x - 28 + ox, y), (x - 10 + ox, y - 9), (x + 10 + ox, y + 5), (x + 28 + ox, y - 2)], 2.6, a)
            x += 132
        y += passo; j += 1


def _tufos(ctx, pts, a=0.8):
    for x, y in pts:
        for d in (-13, 0, 13):
            _linha(ctx, [(x + d * 0.5, y), (x + d * 1.5, y - 28 + abs(d) * 0.7)], TINTA, 3.2, a)


def _ciclo(cena, t):
    """0 = dia, 1 = noite (time-lapse do fogo): cena["ciclo"] = (t0, periodo)."""
    c = cena.get("ciclo")
    if not c:
        return 0.0
    u = max(0.0, t - c[0]) / c[1]
    return clamp(0.5 - 0.62 * math.cos(u * math.tau))


# ---------------------------------------------------------------- penhasco
def _penhasco(ctx, t, cena):
    _perg(ctx)
    luz = cena.get("tom", "dourado")
    if luz == "dourado":
        g = cairo.LinearGradient(0, 150, 0, HZ); g.add_color_stop_rgba(0, 0.93, 0.62, 0.3, 0.10); g.add_color_stop_rgba(1, 0.98, 0.72, 0.25, 0.42)
    elif luz == "rosa":
        g = cairo.LinearGradient(0, 150, 0, HZ); g.add_color_stop_rgba(0, 0.8, 0.45, 0.5, 0.18); g.add_color_stop_rgba(1, 0.95, 0.5, 0.42, 0.42)
    else:
        g = cairo.LinearGradient(0, 150, 0, HZ); g.add_color_stop_rgba(0, 0.9, 0.7, 0.4, 0.08); g.add_color_stop_rgba(1, 0.9, 0.7, 0.4, 0.2)
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, HZ + MARG); ctx.set_source(g); ctx.fill()
    noite = _ciclo(cena, t)
    if noite > 0:
        _veu(ctx, "#1B2552", 0.72 * noite, -MARG, HZ)
        r = random.Random(8)
        for i in range(34):
            _el(ctx, r.uniform(0, W), r.uniform(80, HZ - 120), 3.2, 3.2, "#FFF1C4", noite * (0.6 + 0.4 * math.sin(t * 5 + i)))
    # sol baixo / lua
    if cena.get("ciclo"):
        if noite > 0.5:
            _el(ctx, 270, 700, 50, 50, "#FFF1C4", 1.0, 4); _el(ctx, 292, 686, 42, 42, "#2A3560")
        else:
            _el(ctx, 270, 700, 56, 56, "#F3B13E", 1.0, 4)
    else:
        _el(ctx, 205, 860, 74, 74, "#F3B13E" if luz != "rosa" else "#E8806A", 0.95, 4)
        for k in range(9):
            a = math.pi + k * math.pi / 8
            _linha(ctx, [(205 + 94 * math.cos(a), 860 + 94 * math.sin(a)), (205 + 124 * math.cos(a), 860 + 124 * math.sin(a))], TINTA, 3, 0.5)
    # mar
    _veu(ctx, "#7C9A8E", 0.5, HZ, H + MARG)
    _linha(ctx, [(-MARG, HZ), (W + MARG, HZ)], TINTA, 4, 0.85)
    _ondas(ctx, t, 560, HZ + 40, W + MARG, H + MARG, 3)
    # topo do penhasco (capim seco)
    alto = [(-MARG, 1010), (-60, 990), (140, 962), (330, 978), (470, 955)]
    pol = alto + BORDA + [(-MARG, 2300)]
    _pol(ctx, pol, "#D8BF7C")
    # face de rocha ao longo da borda
    face = BORDA + [(x + 74 + i * 5, y + 26) for i, (x, y) in reversed(list(enumerate(BORDA)))]
    _pol(ctx, face, "#8A6A45", 0.95, 4)
    for i in range(len(BORDA) - 1):
        (x0, y0), (x1, y1) = BORDA[i], BORDA[i + 1]
        for k in range(1, 5):
            u = k / 5; x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u
            _linha(ctx, [(x + 12, y + 14), (x + 46 + 8 * (k % 2), y + 62)], TINTA, 2.6, 0.55)
    path_suave(ctx, alto + BORDA[:1], False); ctx.set_source_rgba(*TINTA, 0.9); ctx.set_line_width(4); ctx.stroke()
    _linha(ctx, BORDA, TINTA, 5, 0.95)
    r = random.Random(21)
    for i in range(260):
        y = r.uniform(1000, 1900); x = r.uniform(0, 960 if y > 1380 else 560)
        _linha(ctx, [(x, y), (x + r.uniform(-4, 6), y - r.uniform(7, 17))], TINTA, 2.2, 0.28)
    _tufos(ctx, [(95, 1095), (250, 1030), (520, 1080), (80, 1390), (330, 1620), (600, 1700), (180, 1760), (760, 1640)])
    if noite > 0:
        _veu(ctx, "#1B2552", 0.34 * noite, HZ, H + MARG)


# ---------------------------------------------------------------- costa
def _costa(ctx, t, cena):
    _perg(ctx)
    tom = cena.get("tom", "dourado")
    if tom == "nublado":
        _veu(ctx, "#8F8A7E", 0.28)
        for cx, cy, rx in ((200, 330, 240), (640, 250, 300), (960, 420, 220)):
            for k in (0, 1, 2):
                _linha(ctx, [(cx - rx + k * 30, cy + k * 22), (cx + rx - k * 50, cy + k * 22)], TINTA, 3, 0.28)
    else:
        g = cairo.LinearGradient(0, 100, 0, 1100); g.add_color_stop_rgba(0, 0.93, 0.62, 0.3, 0.08); g.add_color_stop_rgba(1, 0.98, 0.7, 0.22, 0.38)
        ctx.rectangle(-MARG, -MARG, W + 2 * MARG, 1100 + MARG); ctx.set_source(g); ctx.fill()
    # mar
    _veu(ctx, "#7C9A8E", 0.55, 1060, H + MARG)
    _linha(ctx, [(-MARG, 1060), (W + MARG, 1060)], TINTA, 4, 0.8)
    _ondas(ctx, t, 640, 1100, W + MARG, H + MARG, 5)
    # paredao
    topo = [(-MARG, 752), (90, 738), (260, 760), (430, 742), (590, 765), (720, 750), (770, 772)]
    wall = topo + [(800, 900), (835, 1010), (820, 1130), (880, 1260), (900, 1420), (-MARG, 1420)]
    _pol(ctx, wall, "#A98859", 1.0, 5)
    ctx.save(); _pol(ctx, wall); ctx.new_path(); ctx.move_to(*wall[0]); [ctx.line_to(*p) for p in wall[1:]]; ctx.close_path(); ctx.clip()
    r = random.Random(14)
    for i in range(15):
        x = -60 + i * 68 + r.uniform(-15, 15); y = r.uniform(880, 980)
        _linha(ctx, [(x, y), (x + r.uniform(-20, 20), y + 130), (x + r.uniform(-30, 30), y + 270 + r.uniform(0, 120))], TINTA, 3, 0.3)
    for i in range(70):
        x = r.uniform(-100, 880); y = r.uniform(900, 1390)
        _linha(ctx, [(x, y), (x + r.uniform(14, 40), y + r.uniform(-4, 8))], TINTA, 2.4, 0.3)
    ctx.restore()
    # capim no alto (superficie vista um pouco de cima)
    cap = topo + [(778, 842), (600, 862), (430, 846), (250, 866), (80, 848), (-MARG, 860)]
    _pol(ctx, cap, "#D8BF7C", 1.0, 4)
    _tufos(ctx, [(60, 790), (210, 826), (390, 788), (560, 838), (700, 800), (120, 842)], 0.75)
    # pedras e linha d'agua embaixo
    chao = [(-MARG, 1385), (60, 1365), (230, 1395), (420, 1370), (610, 1400), (780, 1385), (900, 1430), (940, 1540), (1000, 1640), (1010, 2300), (-MARG, 2300)]
    _pol(ctx, chao, "#8F7A5E", 1.0, 5)
    r = random.Random(31)
    for i in range(46):
        x = r.uniform(-40, 900); y = r.uniform(1420, 1900); rx = r.uniform(30, 90)
        _el(ctx, x, y, rx, rx * 0.34, "#A08A6A" if i % 2 else "#7B6749", 0.9, 3)
    for k in range(3):                       # espuma
        path_suave(ctx, [(780 + k * 22, 1385), (900 + k * 24, 1440), (950 + k * 26, 1545 + 6 * math.sin(t * 2 + k)), (1020 + k * 28, 1660), (1030 + k * 28, 1900)], False)
        ctx.set_source_rgba(1, 0.97, 0.86, 0.75 - 0.2 * k); ctx.set_line_width(7 - 2 * k); ctx.stroke()


# ---------------------------------------------------------------- horta
def _horta(ctx, t, cena):
    _perg(ctx)
    chuva = cena.get("tom") == "chuva"
    if chuva:
        k = 1.0 - clamp((t - cena.get("sol_em", 1e9)) / 0.8)
        _veu(ctx, "#5F7488", 0.3 * k, -MARG, 900)
        _el(ctx, 880, 660, 58, 58, "#F3B13E", 1 - k, 4)
    else:
        _veu(ctx, "#F2B552", 0.16, -MARG, 900)
    # borda da cratera
    borda = [(-MARG, 760), (40, 720), (190, 830), (330, 770), (500, 880), (660, 800), (830, 860), (960, 730), (1100, 800), (W + MARG, 760)]
    pol = borda + [(W + MARG, 1060), (-MARG, 1060)]
    _pol(ctx, pol, "#A98859", 1.0, 5)
    r = random.Random(17)
    for i in range(1, len(borda) - 1):
        x, y = borda[i]
        for k in range(5):
            _linha(ctx, [(x - 40 + k * 20, y + 40 + r.uniform(0, 30)), (x - 62 + k * 24, y + 110 + r.uniform(0, 40))], TINTA, 2.6, 0.35)
    for i in range(18):
        x = i * 68 - 40 + r.uniform(-10, 10)
        _el(ctx, x, 1010 + r.uniform(-14, 14), r.uniform(34, 62), r.uniform(26, 44), "#7E8A4E" if i % 2 else "#6E7C46", 1.0, 3)
    # chao do fundo da cratera
    _veu(ctx, "#C9A468", 0.72, 1030, H + MARG)
    _linha(ctx, [(-MARG, 1032), (W + MARG, 1032)], TINTA, 3.5, 0.7)
    for i in range(220):
        _el(ctx, r.uniform(0, W), r.uniform(1060, 1900), 2, 1.6, TINTA, 0.28)
    # galinheiro de gravetos ao fundo
    gx, gy = 330, 1140
    _pol(ctx, [(gx - 110, gy - 90), (gx, gy - 165), (gx + 110, gy - 90)], "#B98F4E", 1.0, 4)
    for k in range(9):
        _traco_tubo(ctx, [(gx - 96 + k * 24, gy), (gx - 96 + k * 24, gy - 96)], "#8A6436", 7)
    _traco_tubo(ctx, [(gx - 108, gy - 62), (gx + 108, gy - 62)], "#8A6436", 6)
    _tufos(ctx, [(90, 1180), (620, 1100), (980, 1230), (70, 1640), (520, 1730), (940, 1700), (300, 1850)])


# ---------------------------------------------------------------- mapa (mar do estilo, sem o galeao fixo)
def _mapa(ctx, t, cena):
    MA = _MA()
    _perg(ctx)
    tempo = cena.get("tom") == "tempestade"
    r = random.Random(9)
    areia = cena.get("areia", 1268)
    for j in range(28):
        y = 130 + j * 40
        if y > areia - 30:
            break
        for i in range(10):
            x = (i * 130 + (j % 2) * 65 + r.uniform(-20, 20)) % W
            ox = (22 if tempo else 6) * math.sin(t * (3.0 if tempo else 0.8) + i + j)
            MA._tinta(ctx, [(x - 26 + ox, y), (x - 10 + ox, y - (20 if tempo else 8)), (x + 10 + ox, y + (14 if tempo else 6)), (x + 26 + ox, y - 2)], 2.4, 0.5 if tempo else 0.32)
    if not cena.get("limpo"):
        MA._ilha(ctx, 215, 360, 74, 46, 2); MA._ilha(ctx, 900, 930, 66, 44, 3)
        MA._monstro(ctx, 250, 1170, t, 0.55)
    MA._rosa(ctx, 820, 1130 if not cena.get("rosa_alta") else 420, 84, t)
    for rt in cena.get("rotas", []):         # [pts, t0, dur, cor]
        pts, t0, dur = rt[0], rt[1], rt[2]
        u = clamp((t - t0) / dur)
        seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; alvo = u * sum(seg); des = [tuple(pts[0])]; acc = 0
        for i, s in enumerate(seg):
            if acc + s <= alvo:
                des.append(tuple(pts[i + 1])); acc += s
            else:
                f = (alvo - acc) / s
                des.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f)); break
        if len(des) > 1 and u > 0:
            ctx.save(); ctx.set_dash([1, 20]); ctx.new_path(); ctx.move_to(*des[0]); [ctx.line_to(*q) for q in des[1:]]
            ctx.set_source_rgba(*hexc("#B5452B"), 0.95); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()
    costa = [(x, areia + 14 * math.sin(x / 90 + 1) + 6 * math.sin(x / 31)) for x in range(-260, W + 340, 60)]
    ctx.new_path(); ctx.move_to(*costa[0]); [ctx.line_to(*p) for p in costa[1:]]
    ctx.line_to(W + MARG, H + MARG); ctx.line_to(-MARG, H + MARG); ctx.close_path(); ctx.set_source_rgb(*hexc("#E0CB93")); ctx.fill()
    for kk, a in ((0, 0.9), (14, 0.32), (28, 0.18)):
        path_suave(ctx, [(p[0], p[1] - kk) for p in costa], False); ctx.set_source_rgba(*TINTA, a); ctx.set_line_width(4 if kk == 0 else 2.2); ctx.stroke()
    for k in range(420):
        _el(ctx, r.uniform(0, W), r.uniform(areia + 25, H), 2, 1.6, TINTA, 0.22)
    _tufos(ctx, [(90, 1390), (330, 1660), (640, 1500), (960, 1720), (150, 1820)])
    if tempo:
        _veu(ctx, "#27304A", 0.34, -MARG, H + MARG)
        r = random.Random(40)
        for i in range(90):
            x = (r.uniform(-200, W + 200) - t * 900) % (W + 400) - 200
            y = (r.uniform(0, areia) + t * 1300) % areia
            _linha(ctx, [(x, y), (x - 34, y + 62)], TINTA, 3, 0.45)
        for cx, cy, s in ((230, 330, 1.0), (760, 300, 1.2), (520, 210, 0.9)):
            for k in range(5):
                _el(ctx, cx + (k - 2) * 62 * s + 8 * math.sin(t * 2 + k), cy - 22 * (k % 2), 60 * s, 40 * s, "#4A4A5A", 0.92, 4)
        if int(t * 7) % 9 == 0:
            _linha(ctx, [(300, 380), (260, 470), (310, 465), (255, 580)], "#FFF1C4", 10)


def fundo(ctx, t, cena):
    lugar = str(cena.get("lugar") or "")
    if lugar.startswith("mapa"):
        return _mapa(ctx, t, cena)
    if lugar.startswith("ata:costa"):
        return _costa(ctx, t, cena)
    if lugar.startswith("ata:horta"):
        return _horta(ctx, t, cena)
    return _penhasco(ctx, t, cena)


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.4, (0.17, 0.09, 0.03))


# ================================================================ objetos
def _ret(box):
    return {"corpo": box}


def fogueira(ctx, st, t, pal, seed):
    chama, falha, calor = st.get("chama", 1.0), st.get("falha", 0.0), st.get("calor", 1.0)
    for k, (x, y) in enumerate(((-62, -4), (-34, 8), (0, 12), (36, 8), (64, -4), (30, -14), (-30, -14))):
        _el(ctx, x, y, 24, 15, "#8F8474" if k % 2 else "#A79B86", 1, 4)
    _traco_tubo(ctx, [(-52, -6), (36, -42)], "#7A4B26", 18); _traco_tubo(ctx, [(52, -6), (-36, -42)], "#8A5A32", 18)
    if chama > 0.02:
        s = chama
        halo = cairo.RadialGradient(0, -60, 10, 0, -60, 190 * s)
        halo.add_color_stop_rgba(0, 1, 0.7, 0.2, 0.4 * s * calor); halo.add_color_stop_rgba(1, 1, 0.7, 0.2, 0)
        ctx.set_source(halo); ctx.arc(0, -60, 190 * s, 0, math.tau); ctx.fill()
        for dx, alt, larg, cor, fase in ((-24, 108, 30, "#E2632B", 0.0), (24, 96, 28, "#E2632B", 2.1), (0, 150, 40, "#F08A2C", 4.2), (0, 88, 22, "#FFD45A", 1.0)):
            a = (alt + 14 * math.sin(t * 11 + fase)) * s; l = larg * s; w = 10 * math.sin(t * 8 + fase) * s
            _blob(ctx, [(dx - l, -26), (dx - l * 0.7, -26 - a * 0.42), (dx + w, -26 - a), (dx + l * 0.75, -26 - a * 0.4), (dx + l, -26), (dx, -12)], cor, 4)
    qtd = max(falha, min(1.0, chama))
    if qtd > 0.02:                           # fumaca em espiral de tinta
        for k in range(5):
            u = (t * 0.55 + k * 0.2) % 1.0
            x = 34 * math.sin(u * 7 + k) * (0.4 + u); y = -60 - 150 * chama - 230 * u
            if falha > 0.02 and chama < 0.05:
                y = -45 - 150 * u
            ctx.new_path(); ctx.arc(x, y, 12 + 30 * u, t * 2 + k, t * 2 + k + 4.8)
            ctx.set_source_rgba(*TINTA, 0.5 * (1 - u) * qtd); ctx.set_line_width(6); ctx.stroke()
    return _ret((-90, -280 * chama - 40, 90, 26))


def manchas(ctx, st, t, pal, seed):
    """Tres manchas de capim queimado; u = tamanho; pts = [(dx, dy)]; anel = circulo de binoculo em volta."""
    u = st.get("u", 1.0)
    for k, (dx, dy, s) in enumerate(st.get("pts", [(-70, 0, 1.0), (55, -42, 0.8), (62, 48, 0.9)])):
        q = clamp(u * 1.4 - k * 0.2)
        if q <= 0:
            continue
        r = random.Random(61 + k)
        pts = [(dx + math.cos(a) * 62 * s * q * r.uniform(0.7, 1.15), dy + math.sin(a) * 24 * s * q * r.uniform(0.7, 1.2)) for a in [i * math.tau / 11 for i in range(11)]]
        _blob(ctx, pts, "#241A14", 0, 0.94)
        for i in range(10):
            x = dx + r.uniform(-52, 52) * s * q; y = dy + r.uniform(-16, 16) * s * q
            _linha(ctx, [(x, y), (x + r.uniform(-4, 4), y - r.uniform(8, 18))], "#120C08", 3.4)
    an = st.get("anel", 0.0)
    if an > 0.02:
        R = st.get("raio", 120) * (1.5 - 0.5 * ease_out_back(clamp(an)))
        ctx.new_path(); ctx.arc(0, -4, R, 0, math.tau); ctx.set_source_rgba(*TINTA, an); ctx.set_line_width(16); ctx.stroke()
        ctx.new_path(); ctx.arc(0, -4, R, 0, math.tau); ctx.set_source_rgba(*hexc("#FFF1C4"), an); ctx.set_line_width(8); ctx.stroke()
    return _ret((-140, -80, 140, 80))


def pedra(ctx, st, t, pal, seed):
    """Origem = topo da pedra (onde a Pipo pisa)."""
    _blob(ctx, [(-100, 14), (-60, -6), (10, -10), (72, -2), (104, 26), (92, 66), (10, 80), (-84, 68)], st.get("cor", "#8F8474"), 5)
    _linha(ctx, [(-50, 22), (-18, 44), (22, 38)], TINTA, 3, 0.6); _linha(ctx, [(40, 12), (66, 40)], TINTA, 3, 0.5)
    return _ret((-100, -10, 100, 80))


def barco_longe(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, 3 * math.sin(t * 2.4)); ctx.rotate(0.03 * math.sin(t * 1.9))
    _pol(ctx, [(-90, -28), (96, -34), (66, 8), (-66, 8)], "#7A4B26", 1, 5)
    _pol(ctx, [(10, -30), (10, -78), (58, -80), (58, -32)], "#F4EBD0", 1, 4)
    ctx.rectangle(20, -68, 28, 20); ctx.set_source_rgb(*hexc("#4A6A8A")); ctx.fill()
    _linha(ctx, [(-34, -30), (-34, -118)], TINTA, 6)
    _pol(ctx, [(-34, -118), (-4, -108), (-34, -98)], "#B5452B", 1, 3)
    ctx.restore()
    for k in (-1, 1):
        _linha(ctx, [(k * 100, 12), (k * 120, 4), (k * 146, 12)], TINTA, 3, 0.55)
    return _ret((-100, -120, 100, 12))


def barco_deck(ctx, st, t, pal, seed):
    """Conves de barco de pesca de madeira. Origem = linha do conves (pes de quem esta em pe)."""
    L, R = -230, 380
    # cabine pequena e mastro (atras de quem esta no conves)
    if st.get("parte", "tudo") != "casco":
        _pol(ctx, [(188, 6), (188, -210), (332, -214), (332, 6)], "#E8DCBA", 1, 5)
        _pol(ctx, [(172, -210), (348, -214), (336, -246), (186, -244)], "#B5452B", 1, 5)
        _pol(ctx, [(212, -180), (308, -182), (308, -112), (212, -110)], "#6F8E9A", 1, 4)
        _traco_tubo(ctx, [(360, 0), (360, -330)], "#7A4B26", 14)
        for k in range(5):                   # rede
            _linha(ctx, [(360, -300 + k * 46), (300 + k * 12, -4)], TINTA, 2.2, 0.5)
            _linha(ctx, [(354 - k * 10, -270 + k * 52), (372, -230 + k * 52)], TINTA, 2.2, 0.5)
    if st.get("parte", "tudo") != "cabine":
        casco = [(L - 70, -6), (R + 30, -6), (R - 20, 150), (R - 90, 196), (L + 80, 196), (L - 6, 128)]
        _pol(ctx, casco, "#8A5530", 1, 6)
        for y in (40, 88, 136):
            _linha(ctx, [(L - 40 + (y // 3), y), (R + 6 - (y // 4), y)], TINTA, 3, 0.55)
        _pol(ctx, [(L - 74, -12), (R + 34, -12), (R + 30, 14), (L - 68, 14)], "#C9954F", 1, 5)
        _el(ctx, 70, 86, 34, 34, "#F4EBD0", 1, 5); _el(ctx, 70, 86, 16, 16, "#8A5530", 1, 4)
    return _ret((L - 70, -250, R + 40, 200))


def agua(ctx, st, t, pal, seed):
    """Faixa de mar na frente (cobre o corpo de quem nada). Origem = linha d'agua; w = meia largura."""
    w = st.get("w", 420); alt = st.get("alt", 560)
    topo = [(x, 7 * math.sin(x / 55 + t * 3.2) + 3 * math.sin(x / 23 - t * 2)) for x in range(-w, w + 40, 40)]
    ctx.new_path(); ctx.move_to(*topo[0]); [ctx.line_to(*p) for p in topo[1:]]
    ctx.line_to(topo[-1][0], alt); ctx.line_to(-w, alt); ctx.close_path()
    ctx.set_source_rgb(*hexc("#8FA58F")); ctx.fill()
    path_suave(ctx, topo, False); ctx.set_source_rgba(*TINTA, 0.9); ctx.set_line_width(4.5); ctx.stroke()
    path_suave(ctx, [(x, y + 14) for x, y in topo], False); ctx.set_source_rgba(1, 0.97, 0.86, 0.7); ctx.set_line_width(6); ctx.stroke()
    r = random.Random(77)
    for i in range(24):
        x = r.uniform(-w, w) + 7 * math.sin(t * 2 + i); y = r.uniform(44, alt - 30)
        _linha(ctx, [(x - 26, y), (x - 9, y - 8), (x + 9, y + 5), (x + 26, y - 2)], TINTA, 2.6, 0.42)
    for k in range(3):                       # respingo do nado
        x = st.get("nado_x", 0) + 70 + 18 * k
        _el(ctx, st.get("nado_x", 0) - 90 + 26 * k, -18 - 16 * abs(math.sin(t * 6 + k)), 7, 9, "#EAF3EC", 0.95, 2.5)
    return _ret((-w, -20, w, alt))


def troncos(ctx, st, t, pal, seed):
    """Dois troncos ocos deitados (cisternas) enchendo de agua; u = nivel."""
    u = st.get("u", 0.7)
    for dx, dy in ((-30, -54), (40, 14)):
        ctx.save(); ctx.translate(dx, dy)
        _blob(ctx, [(-148, -40), (110, -48), (140, -18), (136, 14), (108, 34), (-146, 30), (-168, -4)], "#7A5232", 5)
        for k in range(5):
            _linha(ctx, [(-126 + k * 48, -2 + (k % 2) * 12), (-94 + k * 48, -4 + (k % 2) * 12)], TINTA, 3, 0.6)
        _blob(ctx, [(-132, -34), (-20, -50), (92, -38), (-18, -18)], "#2E2016", 4)
        if u > 0.02:
            _blob(ctx, [(-120, -34), (-20, -46 + 8 * (1 - u)), (80, -37), (-18, -24)], "#8FB8C4", 3, clamp(u * 1.4))
            for k in range(2):
                q = (t * 1.6 + k * 0.5) % 1
                ctx.save(); ctx.translate(-70 + k * 100, -35); ctx.scale(1, 0.3); ctx.new_path(); ctx.arc(0, 0, 6 + 22 * q, 0, math.tau); ctx.restore()
                ctx.set_source_rgba(1, 1, 1, 0.9 * (1 - q) * st.get("pingos", 1.0)); ctx.set_line_width(2.5); ctx.stroke()
        _el(ctx, 126, -6, 22, 36, "#C9A468", 1, 4); _el(ctx, 126, -6, 10, 18, "#7A5232", 1, 3)
        ctx.restore()
    return _ret((-200, -110, 190, 52))


def bananeira(ctx, st, t, pal, seed):
    alt = st.get("alt", 190)
    bal = 5 * math.sin(t * 1.7 + seed)
    _el(ctx, 0, 2, 44, 12, "#7A5A36", 1, 3)
    _traco_tubo(ctx, [(0, 0), (bal * 0.5, -alt * 0.55)], "#8FA04E", 16)
    topo = (bal * 0.5, -alt * 0.55)
    for ang, comp in ((-2.55, 0.62), (-1.85, 0.74), (-1.2, 0.7), (-0.5, 0.6)):
        x1, y1 = topo[0] + math.cos(ang) * alt * comp + bal, topo[1] + math.sin(ang) * alt * comp
        mx, my = (topo[0] + x1) / 2, (topo[1] + y1) / 2
        nx, ny = -(y1 - topo[1]) * 0.2, (x1 - topo[0]) * 0.2
        _blob(ctx, [topo, (mx + nx, my + ny), (x1, y1), (mx - nx, my - ny)], "#5E8A45", 4)
        _linha(ctx, [topo, (x1, y1)], "#B9D07A", 3)
    return _ret((-110, -alt, 110, 12))


def galinha(ctx, st, t, pal, seed):
    esp = 1 if st.get("dir", 1) > 0 else -1
    ctx.save(); ctx.scale(esp, 1)
    q = math.sin(t * 16 + seed); sobe = -9 * abs(q)
    for k, dx in enumerate((-14, 14)):
        _linha(ctx, [(dx, -28 + sobe), (dx + (14 if k else -14) * q, 0)], "#C97A22", 7)
    _blob(ctx, [(-62, -78 + sobe), (-36, -52 + sobe), (-8, -60 + sobe), (30, -58 + sobe), (46, -38 + sobe), (24, -18 + sobe), (-22, -16 + sobe), (-48, -38 + sobe)], st.get("cor", "#F4EBD0"), 4)
    _el(ctx, 40, -70 + sobe, 20, 20, st.get("cor", "#F4EBD0"), 1, 4)
    _blob(ctx, [(32, -88 + sobe), (38, -100 + sobe), (44, -90 + sobe), (52, -98 + sobe), (52, -84 + sobe)], "#B5452B", 3)
    _pol(ctx, [(57, -74 + sobe), (78, -68 + sobe), (56, -62 + sobe)], "#E2A13C", 1, 3)
    _el(ctx, 44, -74 + sobe, 4, 4, TINTA)
    _linha(ctx, [(-22, -42 + sobe), (4, -30 + sobe - 8 * q), (20, -44 + sobe)], TINTA, 3, 0.7)
    ctx.restore()
    return _ret((-70, -100, 80, 4))


def banana(ctx, st, t, pal, seed):
    ctx.save(); ctx.rotate(0.12 * math.sin(t * 12))
    _blob(ctx, [(-86, -16), (-50, 14), (0, 26), (52, 12), (88, -22), (74, -28), (44, -8), (0, 0), (-44, -8), (-72, -28)], "#F2C53D", 5)
    _linha(ctx, [(86, -22), (96, -36)], "#6B4A2B", 12)
    ctx.restore()
    return _ret((-90, -36, 96, 28))


def gravetos(ctx, st, t, pal, seed):
    """Dois gravetos esfregados (origem = ponto de atrito); mesma frequencia das maos do menino."""
    osc = math.sin(t * st.get("hz", 5.0) * math.tau) * st.get("amp", 22)
    _traco_tubo(ctx, [(-110, 44), (90, 26)], "#8A5A32", 17)
    _traco_tubo(ctx, [(-20 + osc, -86), (8 + osc, 34)], "#A8743E", 14)
    br = st.get("brasa", 0.0)
    if br > 0.02:
        _el(ctx, 8, 36, 26 * br, 12 * br, "#FF8A2A", br)
        for k in range(6):
            a = -2.6 + k * 0.42; q = (t * 4 + k * 0.17) % 1
            _el(ctx, 8 + math.cos(a) * 70 * q, 34 + math.sin(a) * 70 * q, 5, 5, "#FFD45A", br * (1 - q))
    return _ret((-110, -90, 100, 50))


def lenha(ctx, st, t, pal, seed):
    n = int(st.get("n", 4))
    for k in range(n):
        y = -k * 17 + (k % 2) * 4
        _traco_tubo(ctx, [(-70 + (k % 2) * 12, y), (66 + (k % 3) * 8, y - 8)], "#8A5A32" if k % 2 else "#7A4B26", 15)
        _el(ctx, 66 + (k % 3) * 8, y - 8, 8, 8, "#C9A468", 1, 3)
    return _ret((-80, -n * 17 - 14, 90, 14))


def pernas_joelho(ctx, st, t, pal, seed):
    """Pernas de quem esta de joelhos (o humano com ajoelhado=1 nao desenha pernas). Origem = chao, em escala do humano."""
    pele, calca = hexc(st.get("pele", "#B67650")), hexc(st.get("calca", "#4A6A8A"))
    for sx in (-1, 1):
        _traco_tubo(ctx, [(sx * 40, -16), (sx * 118, -14)], pele, 40)          # canela para tras/lado
        _el(ctx, sx * 134, -14, 28, 20, pele, 1, 5)
        _traco_tubo(ctx, [(sx * 34, -96), (sx * 56, -24)], calca, 56)          # coxa
        _el(ctx, sx * 56, -20, 31, 24, calca, 1, 5)
    return _ret((-165, -120, 165, 12))


def pernas_tala(ctx, st, t, pal, seed):
    """Menino sentado no tronco: uma perna dobrada e a outra esticada com a tala (gravetos + folhas). Origem = chao, entre os pes."""
    pele, calca = hexc(st.get("pele", "#B67650")), hexc(st.get("calca", "#C9B48A"))
    ctx.save(); ctx.scale(st.get("esp", 1), 1)
    # perna dobrada (esquerda da tela)
    _traco_tubo(ctx, [(-34, -96), (-92, -80)], calca, 54)
    _traco_tubo(ctx, [(-92, -80), (-96, -8)], pele, 38); _el(ctx, -108, -2, 36, 18, pele, 1, 5)
    # perna esticada (direita)
    _traco_tubo(ctx, [(28, -96), (120, -70)], calca, 56)
    _traco_tubo(ctx, [(120, -70), (262, -28)], pele, 38); _el(ctx, 280, -24, 22, 32, pele, 1, 5)
    u = st.get("u", 1.0)
    if u > 0.02:
        for k, (dx, dy) in enumerate(((0, -27), (4, 23))):
            _traco_tubo(ctx, [(112 + dx, -73 + dy), (112 + 144 * u + dx, -73 + 42 * u + dy)], "#8A5A32", 13)
        for k, x in enumerate((140, 192, 236)):
            if (x - 112) / 144 > u:
                continue
            y = -73 + (x - 112) * 0.292
            _blob(ctx, [(x - 16, y - 40), (x + 14, y - 34), (x + 22, y + 38), (x - 8, y + 42)], "#5E8A45", 4)
            _linha(ctx, [(x - 2, y - 34), (x + 8, y + 36)], "#B9D07A", 3)
            _linha(ctx, [(x - 22, y - 8), (x + 24, y + 8)], "#E8D3A0", 9)
    ctx.restore()
    return _ret((-300, -130, 300, 20))


def tronco_seco(ctx, st, t, pal, seed):
    _blob(ctx, [(-160, -92), (140, -96), (164, -52), (146, -4), (-154, 2), (-178, -44)], "#7A5232", 5)
    for k in range(5):
        _linha(ctx, [(-130 + k * 56, -50 + (k % 2) * 24), (-96 + k * 56, -52 + (k % 2) * 24)], TINTA, 3, 0.6)
    _el(ctx, 146, -50, 24, 44, "#C9A468", 1, 4); _el(ctx, 146, -50, 10, 22, "#A8844E", 1, 3)
    return _ret((-180, -96, 170, 4))


def folha(ctx, st, t, pal, seed):
    ctx.save(); ctx.rotate(st.get("ang", 0.0) + 0.06 * math.sin(t * 3 + seed))
    _blob(ctx, [(0, 0), (46, -52), (60, -120), (14, -172), (-40, -122), (-44, -54)], "#5E8A45", 5)
    _linha(ctx, [(0, 24), (4, -60), (14, -160)], "#B9D07A", 6)
    for y in (-50, -90, -124):
        _linha(ctx, [(4, y), (38, y - 26)], "#B9D07A", 3); _linha(ctx, [(4, y), (-30, y - 24)], "#B9D07A", 3)
    ctx.restore()
    return _ret((-60, -180, 70, 24))


def muda(ctx, st, t, pal, seed):
    _el(ctx, 0, 4, 40, 12, "#7A5A36", 1, 3)
    _traco_tubo(ctx, [(0, 0), (0, -52)], "#8FA04E", 11)
    for ang in (-2.4, -1.57, -0.75):
        x, y = math.cos(ang) * 62, -50 + math.sin(ang) * 62
        _blob(ctx, [(0, -50), (x * 0.5 - 15, (y - 50) / 2), (x, y), (x * 0.5 + 15, (y - 50) / 2)], "#5E8A45", 4)
    return _ret((-70, -120, 70, 14))


def poeira(ctx, st, t, pal, seed):
    u = st.get("u", 0.0)
    if 0.02 < u < 0.99:
        r = random.Random(5)
        for i in range(11):
            a = -r.uniform(0.1, 3.0); d = 30 + 150 * u * r.uniform(0.5, 1.2)
            _el(ctx, math.cos(a) * d, math.sin(a) * d * 0.7, 30 * (1 - u * 0.6) + 8, 26 * (1 - u * 0.6) + 6, "#E8D3A0", 1 - u, 3)
    return _ret((-180, -160, 180, 40))


def binoculo(ctx, st, t, pal, seed):
    for sx in (-1, 1):
        _el(ctx, sx * 40, 0, 36, 36, "#2B2A30", 1, 5)
        _el(ctx, sx * 40, 0, 22, 22, "#8FB8C4", 1, 4); _el(ctx, sx * 48, -8, 7, 6, "#FFFFFF")
    ctx.rectangle(-10, -10, 20, 18); ctx.set_source_rgb(*hexc("#2B2A30")); ctx.fill()
    return _ret((-80, -40, 80, 40))


def lagrima(ctx, st, t, pal, seed):
    q = (t * 0.9) % 1
    y = 18 * q
    ctx.new_path(); ctx.move_to(0, -16 + y); ctx.curve_to(14, 4 + y, 12, 18 + y, 0, 18 + y); ctx.curve_to(-12, 18 + y, -14, 4 + y, 0, -16 + y)
    ctx.set_source_rgb(*hexc("#8FD3F4")); ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.9); ctx.set_line_width(3.5); ctx.stroke()
    return _ret((-14, -16, 14, 36))


def chuva(ctx, st, t, pal, seed):
    a = st.get("u", 1.0)
    if a > 0.02:
        r = random.Random(12)
        for i in range(120):
            x = r.uniform(-650, 650); y = (r.uniform(0, 1600) + t * 1500) % 1600 - 1200
            _linha(ctx, [(x, y), (x - 10, y + 46)], "#46627E", 3.6, 0.65 * a)
    return _ret((-650, -1200, 650, 400))


def gota(ctx, st, t, pal, seed):
    ctx.new_path(); ctx.move_to(0, -34); ctx.curve_to(26, 4, 24, 26, 0, 26); ctx.curve_to(-24, 26, -26, 4, 0, -34)
    ctx.set_source_rgb(*hexc("#8FD3F4")); ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.9); ctx.set_line_width(5); ctx.stroke()
    return _ret((-26, -34, 26, 26))


def chapeu_mao(ctx, st, t, pal, seed):
    vy, hz = st.get("bal") or (0, 0)
    ctx.translate(0, -vy * math.sin(t * hz * math.tau))
    ACC.canotier(ctx, 1.0)
    return _ret((-210, -100, 210, 80))


# ---------------------------------------------------------------- objetos de mapa
def astro(ctx, st, t, pal, seed):
    """Sol e lua alternando (dias a deriva)."""
    q = (t * st.get("vel", 2.6)) % 2
    if q < 1:
        _el(ctx, 0, 0, 46, 46, "#F3B13E", 1, 5)
        for k in range(8):
            a = k * math.tau / 8 + t
            _linha(ctx, [(60 * math.cos(a), 60 * math.sin(a)), (82 * math.cos(a), 82 * math.sin(a))], TINTA, 5)
    else:
        _el(ctx, 0, 0, 46, 46, "#6F7FA8", 1, 5); _el(ctx, 0, 0, 38, 38, "#FFF1C4", 1, 0); _el(ctx, 18, -12, 32, 32, "#6F7FA8", 1, 0)
    return _ret((-85, -85, 85, 85))


def _casco_mapa(ctx, cor):
    _blob(ctx, [(-96, -24), (0, -16), (100, -30), (66, 22), (-62, 22)], cor, 5)
    for k in (-1, 1):
        _linha(ctx, [(k * 104, 26), (k * 126, 18), (k * 152, 26)], TINTA, 3.4, 0.55)


def barquinho6(ctx, st, t, pal, seed):
    """Barquinho de mapa com seis cabecinhas; vela 1 = com vela, 0 = sem; leme idem; gira = balanco forte."""
    gira = st.get("gira", 0.0)
    ctx.save(); ctx.translate(0, 4 * math.sin(t * 3) + gira * 10 * math.sin(t * 9)); ctx.rotate(0.05 * math.sin(t * 2.2) + gira * 0.38 * math.sin(t * 7))
    _linha(ctx, [(-6, -20), (-6, -178)], TINTA, 9)
    if st.get("vela", 1.0) > 0.5:
        _blob(ctx, [(-2, -172), (62, -140), (88, -96), (0, -88)], "#F4EBD0", 5)
        _pol(ctx, [(-6, -180), (30, -170), (-6, -158)], "#B5452B", 1, 3)
    pele = ["#B67650", "#A8683D", "#B67650", "#9E603A", "#B67650", "#A8683D"]
    roupa = ["#EADBB8", "#6B7F3A", "#B5452B", "#7C9A8E", "#D8A84A", "#F2EAD6"]
    for k, x in enumerate((-72, -44, -16, 14, 42, 70)):
        y = -36 - (10 if k % 2 else 0)
        _el(ctx, x, y + 14, 15, 17, roupa[k], 1, 3.5)
        _el(ctx, x, y - 10, 16, 17, pele[k], 1, 3.5)
        _blob(ctx, [(x - 17, y - 14), (x - 10, y - 30), (x + 10, y - 30), (x + 17, y - 14), (x, y - 20)], "#22203A", 2)
        _el(ctx, x - 5, y - 8, 2.5, 2.5, TINTA); _el(ctx, x + 6, y - 8, 2.5, 2.5, TINTA)
    _casco_mapa(ctx, "#8A5530")
    if st.get("leme", 1.0) > 0.5:
        _pol(ctx, [(-92, -4), (-124, 0), (-118, 40), (-86, 18)], "#7A4B26", 1, 4)
    ctx.restore()
    return _ret((-150, -185, 150, 40))


def pano(ctx, st, t, pal, seed):
    qual = st.get("qual", "vela")
    ctx.save(); ctx.rotate(t * (7 if qual == "vela" else 9))
    if qual == "vela":
        _blob(ctx, [(-50, -44), (20, -56), (52, -8), (30, 40), (-34, 28), (-58, -6)], "#F4EBD0", 5)
        _linha(ctx, [(-30, -20), (24, 16)], TINTA, 3, 0.6)
    else:
        _traco_tubo(ctx, [(-44, 0), (8, 0)], "#8A5530", 12)
        _pol(ctx, [(4, -26), (48, -20), (48, 24), (4, 20)], "#7A4B26", 1, 4)
    ctx.restore()
    return _ret((-60, -60, 60, 60))


def ilhota_tonga(ctx, st, t, pal, seed):
    _MA()._ilha(ctx, 0, 0, 108, 52, 11)
    for x in (-40, -10):                      # porto
        _linha(ctx, [(x + 60, -8), (x + 78, -44)], TINTA, 5)
    _linha(ctx, [(46, 20), (128, 6)], "#7A4B26", 14)
    for x in (60, 90, 120):
        _linha(ctx, [(x, 14), (x + 2, 36)], TINTA, 5)
    _pol(ctx, [(-88, 58), (88, 56), (86, 112), (-86, 114)], "#F4EBD0", 1, 4)
    texto(ctx, "TONGA", 0, 86, 46, cor=TINTA, contorno=None, sombra=False)
    return _ret((-110, -60, 130, 114))


def ilha_alta(ctx, st, t, pal, seed):
    """Ilha alta e rochosa vista no mapa; u = quanto subiu do pergaminho; x = X vermelho; fumo = fio de fumaca."""
    u = st.get("u", 1.0)
    if u > 0.02:
        ctx.save(); ctx.scale(1, ease_out_back(clamp(u), 1.4))
        _blob(ctx, [(-230, 40), (-170, -10), (-130, -110), (-60, -150), (-20, -120), (50, -190), (110, -150), (150, -60), (230, 36), (90, 70), (-90, 72)], "#B9975E", 6)
        for x, y in ((-130, -80), (-60, -128), (40, -165), (105, -130), (150, -40), (-20, -70), (60, -60)):
            _linha(ctx, [(x, y), (x + 10, y + 46), (x - 4, y + 84)], TINTA, 3.4, 0.55)
        for k in (1.16, 1.34):
            ctx.new_path(); ctx.save(); ctx.translate(0, 40); ctx.scale(238 * k, 62 * k); ctx.arc(0, 0, 1, 0.15, math.pi - 0.15); ctx.restore()
            ctx.set_source_rgba(*TINTA, 0.35); ctx.set_line_width(3); ctx.stroke()
        for x, y in ((-170, 18), (-130, 30), (140, 12), (180, 32)):
            _tufos(ctx, [(x, y)])
        ctx.restore()
    xk = st.get("x_", 0.0)
    if xk > 0.02:
        s = 30 * ease_out_back(clamp(xk), 2.0)
        for a, b in (((-s, -s), (s, s)), ((s, -s), (-s, s))):
            _linha(ctx, [(10 + a[0], -64 + a[1]), (10 + b[0], -64 + b[1])], "#B5452B", 16)
    f = st.get("fumo", 0.0)
    if f > 0.02:
        for k in range(7):
            q = (t * 0.45 + k / 7) % 1
            ctx.new_path(); ctx.arc(-46 + 30 * math.sin(q * 6 + k) + 40 * q, -156 - 170 * q, 10 + 24 * q, t * 2 + k, t * 2 + k + 4.6)
            ctx.set_source_rgba(*TINTA, 0.65 * (1 - q) * f); ctx.set_line_width(7); ctx.stroke()
        _el(ctx, -46, -146, 12, 14, "#E2632B", f, 3)
    return _ret((-240, -200, 240, 80))


def ilha_cima(ctx, st, t, pal, seed):
    """'Ata vista de cima: duas trilhas pontilhadas saem do centro para pontas opostas (u 0..1) e voltam."""
    pts = [(-370, -20), (-300, -170), (-130, -230), (60, -205), (240, -250), (370, -120), (390, 60), (260, 190), (60, 240), (-150, 205), (-320, 130)]
    _blob(ctx, pts, "#D8C48A", 7)
    for k in (1.07, 1.14):
        path_suave(ctx, [(x * k, y * k) for x, y in pts], True); ctx.set_source_rgba(*TINTA, 0.28); ctx.set_line_width(3); ctx.stroke()
    for x, y in ((-90, -140), (20, -120), (110, -160), (-40, 130), (90, 150)):
        _linha(ctx, [(x - 30, y + 18), (x, y - 30), (x + 30, y + 18)], TINTA, 4)
    for x, y in ((-210, -110), (210, -130), (-220, 110), (210, 120), (0, -40)):
        _tufos(ctx, [(x, y)])
    u = st.get("u", 1.0)
    for sx, q in ((-1, st.get("u", 0.0)), (1, st.get("u", 0.0))):
        if q <= 0.01:
            continue
        cam = [(sx * 30, 40), (sx * 110, 70), (sx * 190, 30), (sx * 300, 40)]
        seg = [math.dist(cam[i], cam[i + 1]) for i in range(len(cam) - 1)]; alvo = clamp(q) * sum(seg); des = [cam[0]]; acc = 0
        for i, s in enumerate(seg):
            if acc + s <= alvo:
                des.append(cam[i + 1]); acc += s
            else:
                f = (alvo - acc) / s; des.append((cam[i][0] + (cam[i + 1][0] - cam[i][0]) * f, cam[i][1] + (cam[i + 1][1] - cam[i][1]) * f)); break
        if len(des) > 1:
            ctx.save(); ctx.set_dash([1, 22]); _linha(ctx, des, "#B5452B", 12); ctx.restore()
    return _ret((-400, -260, 400, 260))


def boneco(ctx, st, t, pal, seed):
    """Bonequinho de tinta de um dos meninos visto no mapa (anda; ok = polegar/maos juntas)."""
    cor = st.get("cor", "#6B7F3A")
    q = math.sin(t * 13) * st.get("anda", 1.0)
    _el(ctx, 0, 4, 34, 11, TINTA, 0.25)
    for sx in (-1, 1):
        _traco_tubo(ctx, [(sx * 12, -42), (sx * 16 + sx * q * 9, 0 - max(0, sx * q) * 10)], "#B67650", 13)
    _blob(ctx, [(-28, -98), (28, -98), (24, -36), (-24, -36)], cor, 5)
    d = st.get("dir", 1)
    _traco_tubo(ctx, [(d * 22, -86), (d * 58, -62)], "#B67650", 12)
    _traco_tubo(ctx, [(-d * 22, -86), (-d * 40, -52)], "#B67650", 12)
    _el(ctx, 0, -128, 33, 34, "#B67650", 1, 5)
    _blob(ctx, [(-35, -136), (-20, -166), (20, -166), (35, -136), (0, -150)], "#22203A", 3)
    _el(ctx, -10 + d * 4, -126, 4.5, 4.5, TINTA); _el(ctx, 10 + d * 4, -126, 4.5, 4.5, TINTA)
    _linha(ctx, [(-8 + d * 4, -110), (d * 4, -106), (8 + d * 4, -110)], TINTA, 4)
    return _ret((-60, -170, 60, 6))


def relogio(ctx, st, t, pal, seed):
    h = st.get("horas", 0.0)
    _el(ctx, 0, -112, 18, 18, "#C9954F", 1, 5)
    _el(ctx, 0, 0, 98, 98, "#C9954F", 1, 7); _el(ctx, 0, 0, 78, 78, "#F4EBD0", 1, 5)
    for k in range(12):
        a = k * math.tau / 12
        _linha(ctx, [(62 * math.cos(a), 62 * math.sin(a)), (72 * math.cos(a), 72 * math.sin(a))], TINTA, 5)
    am = h * math.tau - math.pi / 2; ah = h * math.tau / 12 - math.pi / 2
    _linha(ctx, [(0, 0), (58 * math.cos(am), 58 * math.sin(am))], TINTA, 7)
    _linha(ctx, [(0, 0), (38 * math.cos(ah), 38 * math.sin(ah))], "#B5452B", 11)
    _el(ctx, 0, 0, 9, 9, TINTA)
    return _ret((-100, -130, 100, 100))


def barco_mapa(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, 4 * math.sin(t * 3)); ctx.rotate(0.05 * math.sin(t * 2.2))
    _pol(ctx, [(8, -24), (8, -92), (66, -94), (66, -26)], "#F4EBD0", 1, 5)
    ctx.rectangle(20, -80, 34, 24); ctx.set_source_rgb(*hexc("#4A6A8A")); ctx.fill()
    _linha(ctx, [(-34, -20), (-34, -150)], TINTA, 8)
    _pol(ctx, [(-34, -150), (6, -136), (-34, -122)], "#B5452B", 1, 4)
    _linha(ctx, [(-34, -128), (-86, -26)], TINTA, 3, 0.7)
    _casco_mapa(ctx, "#4A6A8A")
    ctx.restore()
    return _ret((-110, -150, 110, 30))


OBJETOS = {"ata_" + f.__name__: f for f in (fogueira, manchas, pedra, barco_longe, barco_deck, agua, troncos, bananeira, galinha, banana, gravetos, lenha,
                                             pernas_joelho, pernas_tala, tronco_seco, folha, muda, poeira, binoculo, lagrima, chuva, gota, chapeu_mao, astro,
                                             barquinho6, pano, ilhota_tonga, ilha_alta, ilha_cima, boneco, relogio, barco_mapa)}
