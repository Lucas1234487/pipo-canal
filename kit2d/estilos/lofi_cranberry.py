"""isometrico_lofi: C 2026-12-11 (cranberry quica). Lugar "escada" (escada de sotao de fazenda, anos 1840, lampiao) e objetos
cr_* (cranberry fresco/mole, tigela com o estragado, corte gigante com 4 bolsas, barril, cascata na escada, livros, panela)."""
import math
import cairo
from estilos.comum import W, H, MARG, hexc
from estilos import comum as K
from estilos.lofi_lugares import _rgb, _el, _ret, _halo, _ceu, mesa

LUGARES_NOVOS = ("escada",)
TINTA = "#2A1830"
# escada em px de mundo: patamar (y) -> 8 degraus descendo para a direita -> chao
PAT_Y, X0, DX, DY, N = 770, 440, 62, 108, 8
CHAO_Y = PAT_Y + DY * N          # 1634
PROF = (46, -30)                 # profundidade (3/4) para cima e para a direita


def degrau_y(k):                 # topo do degrau k (1..8); 0 = patamar
    return PAT_Y + DY * k


def degrau_x(k):                 # centro do degrau k
    return X0 + DX * (k - 0.5)


def _pol(ctx, pts, cor, a=1.0, lw=0):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*_rgb(cor), a)
    if lw:
        ctx.fill_preserve(); ctx.set_source_rgba(*_rgb(TINTA), 0.8); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()


# ---------------------------------------------------------------- cenario "escada"
def fundo_escada(ctx, t, cena):
    _ceu(ctx, t, "#1A1235", "#0E0A22")
    mesa(ctx, t) if False else None
    # parede de tabuas (sotao)
    _pol(ctx, [(-MARG, -MARG), (W + MARG, -MARG), (W + MARG, CHAO_Y), (-MARG, CHAO_Y)], "#7A4E3A")
    for k in range(-2, 12):
        x = k * 118
        ctx.rectangle(x, -MARG, 5, CHAO_Y + MARG); ctx.set_source_rgba(0.15, 0.07, 0.07, 0.45); ctx.fill()
        ctx.rectangle(x + 5, -MARG, 3, CHAO_Y + MARG); ctx.set_source_rgba(1, 0.8, 0.55, 0.09); ctx.fill()
    # vigas do telhado
    _pol(ctx, [(-MARG, 90), (W * 0.55, -MARG), (W * 0.55 + 90, -MARG), (-MARG, 190)], "#4A2C20", lw=5)
    _pol(ctx, [(W * 0.45, -MARG), (W + MARG, 190), (W + MARG, 290), (W * 0.45 - 90, -MARG)], "#4A2C20", lw=5)
    # janelinha do sotao com lua
    _ret(ctx, 668, 400, 232, 262, "#C9A06A", r=14); _ret(ctx, 684, 416, 200, 230, "#222A63", r=8)
    _el(ctx, 836, 468, 28, 28, "#FFF1C4"); _el(ctx, 848, 460, 24, 24, "#222A63")
    _ret(ctx, 780, 416, 8, 230, "#C9A06A"); _ret(ctx, 684, 527, 200, 8, "#C9A06A")
    # chao
    _pol(ctx, [(-MARG, CHAO_Y), (W + MARG, CHAO_Y), (W + MARG, H + MARG), (-MARG, H + MARG)], "#8A5A3C")
    for k in range(1, 6):
        ctx.rectangle(-MARG, CHAO_Y + k * 56 + k * k * 3, W + 2 * MARG, 4); ctx.set_source_rgba(0.2, 0.08, 0.08, 0.5); ctx.fill()
    ctx.rectangle(-MARG, CHAO_Y, W + 2 * MARG, 10); ctx.set_source_rgba(1, 0.85, 0.6, 0.18); ctx.fill()
    # vao embaixo da escada
    pts = [(-MARG, PAT_Y), (X0, PAT_Y)]
    for k in range(1, N + 1):
        pts += [(X0 + DX * (k - 1), degrau_y(k)), (X0 + DX * k, degrau_y(k))]
    pts += [(X0 + DX * N, CHAO_Y), (-MARG, CHAO_Y)]
    _pol(ctx, pts, "#4E2F24", lw=6)
    ctx.save()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.clip()
    for k in range(0, 9):
        ctx.rectangle(40 + k * 112, PAT_Y, 5, CHAO_Y - PAT_Y); ctx.set_source_rgba(0.1, 0.04, 0.05, 0.4); ctx.fill()
    ctx.restore()
    px, py = PROF
    # patamar (topo da escada)
    _pol(ctx, [(-MARG, PAT_Y), (X0, PAT_Y), (X0 + px, PAT_Y + py), (-MARG, PAT_Y + py)], "#D49A62", lw=5)
    _pol(ctx, [(-MARG, PAT_Y), (X0, PAT_Y), (X0, PAT_Y + 30), (-MARG, PAT_Y + 30)], "#A8703F", lw=5)
    # degraus: topo claro, frente media, lado escuro
    for k in range(1, N + 1):
        x0, x1, y = X0 + DX * (k - 1), X0 + DX * k, degrau_y(k)
        _pol(ctx, [(x0, y), (x1, y), (x1 + px, y + py), (x0 + px, y + py)], "#D49A62", lw=5)
        _pol(ctx, [(x0, y), (x1, y), (x1, y + 30), (x0, y + 30)], "#A8703F", lw=5)
        _pol(ctx, [(x1, y), (x1 + px, y + py), (x1 + px, y + py + 30), (x1, y + 30)], "#7A4C2C", lw=4)
    # corrimao ao fundo
    ctx.set_source_rgb(*_rgb("#3E2418")); ctx.set_line_width(12)
    for k in (1, 3, 5, 7):
        ctx.move_to(degrau_x(k) + px, degrau_y(k) + py); ctx.line_to(degrau_x(k) + px, degrau_y(k) + py - 150); ctx.stroke()
    ctx.set_line_width(18); ctx.move_to(degrau_x(1) + px - 40, degrau_y(1) + py - 220); ctx.line_to(degrau_x(7) + px + 20, degrau_y(7) + py - 130 + 20); ctx.stroke()
    # lampiao a oleo na parede
    lx, ly = 960, 900
    fl = math.sin(t * 9) * 0.03 + math.sin(t * 23) * 0.02
    _halo(ctx, lx, ly, 520, 0.42 + fl, (1, 0.66, 0.25))
    ctx.set_source_rgb(*_rgb(TINTA)); ctx.set_line_width(8); ctx.move_to(1100, ly - 90); ctx.line_to(lx, ly - 90); ctx.line_to(lx, ly - 54); ctx.stroke()
    _ret(ctx, lx - 38, ly - 56, 76, 18, "#4A3326", r=6); _ret(ctx, lx - 32, ly - 40, 64, 86, "#FFD58A", a=0.92, r=22)
    _el(ctx, lx, ly + 8, 12, 24 + 40 * fl, "#FF8A2E"); _el(ctx, lx, ly + 14, 6, 12, "#FFF4C0")
    _ret(ctx, lx - 42, ly + 44, 84, 22, "#4A3326", r=8)


def pos_camada(ctx, t, camada, cena, tag):
    if camada == "fundo":
        K.vinheta(ctx, 0.45, (0.02, 0.0, 0.06))


# ---------------------------------------------------------------- cranberry
def baga(ctx, x, y, r, mole=False, achata=0.0, brilho=True, giro=0.0):
    """Um cranberry centrado em (x, y). mole: escuro e murcho; achata 0..1."""
    ctx.save(); ctx.translate(x, y)
    if mole:
        ctx.translate(0, r * 0.35 * achata); ctx.scale(1 + 0.45 * achata, 1 - 0.4 * achata)
    ctx.rotate(giro)
    cor = "#5E1630" if mole else "#E0213F"
    _el(ctx, 0, 0, r + 3.5, r * 1.08 + 3.5, TINTA)
    _el(ctx, 0, 0, r, r * 1.08, cor)
    _el(ctx, r * 0.16, r * 0.3, r * 0.68, r * 0.62, "#3E0C22" if mole else "#B0122F", 0.75)
    if mole:
        ctx.set_source_rgba(0.12, 0.02, 0.08, 0.9); ctx.set_line_width(max(2.0, r * 0.13))
        for dx, dy in ((-0.45, -0.15), (0.1, 0.1), (0.35, -0.4)):
            ctx.move_to(dx * r, dy * r); ctx.curve_to(dx * r + r * 0.12, dy * r + r * 0.18, dx * r + r * 0.28, dy * r, dx * r + r * 0.36, dy * r + r * 0.2); ctx.stroke()
    elif brilho:
        _el(ctx, -r * 0.34, -r * 0.42, r * 0.27, r * 0.2, "#FFD0D8", 0.95)
    _el(ctx, 0, -r * 1.02, r * 0.2, r * 0.13, "#5A2A1E")
    ctx.restore()


def desenha_cr_baga(ctx, st, t, pal, seed):
    """Cranberry parado. r (px), mole."""
    r = st.get("r", 22)
    baga(ctx, 0, 0, r, st.get("mole", False), st.get("achata", 0.0))


def desenha_cr_quique(ctx, st, t, pal, seed):
    """Cranberry com quiques: origem (0,0) = piso; 'pontos' = [[t, dx, h], ...] em ordem; entre dois pontos a trajetoria e uma parabola.
    Ponto com h=0 = batida no piso (achata um instante). 'sino'=[...] nao usado. r = raio."""
    P = st["pontos"]; r = st.get("r", 22)
    if t < P[0][0]:
        x, h = P[0][1], P[0][2]
    elif t >= P[-1][0]:
        x, h = P[-1][1], P[-1][2]
    else:
        for a, b in zip(P, P[1:]):
            if a[0] <= t < b[0]:
                break
        k = (t - a[0]) / (b[0] - a[0])
        x = a[1] + (b[1] - a[1]) * k
        if a[2] == 0 and b[2] == 0:                    # pulo: apice no meio
            h = (a[3] if len(a) > 3 else 60) * 4 * k * (1 - k)
        elif a[2] > b[2]:                              # queda (acelera)
            h = a[2] + (b[2] - a[2]) * k * k
        else:                                          # subida (desacelera)
            h = a[2] + (b[2] - a[2]) * (1 - (1 - k) * (1 - k))
    perto = max([0.0] + [1 - abs(t - p[0]) / 0.07 for p in P if p[2] == 0])
    sc = max(0.35, 1 - h / 900)
    _el(ctx, x, r * 0.9, r * 1.25 * sc, r * 0.4 * sc, "#200A18", 0.4)
    ctx.save(); ctx.translate(x, -h - r * 0.2 + r * 0.25 * perto); ctx.scale(1 + 0.3 * perto, 1 - 0.28 * perto)
    baga(ctx, 0, 0, r, giro=h / 140)
    ctx.restore()
    if perto > 0.15:                                    # risquinhos do boing
        ctx.set_source_rgba(1, 0.97, 0.85, 0.9 * perto); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for s in (-1, 1):
            for ang in (0.15, 0.55):
                ctx.move_to(x + s * r * 1.6 * math.cos(ang), r * 0.7 - r * 1.6 * math.sin(ang))
                ctx.line_to(x + s * r * 2.5 * math.cos(ang), r * 0.7 - r * 2.5 * math.sin(ang)); ctx.stroke()


def desenha_cr_tigela(ctx, st, t, pal, seed):
    """Tigela de ceramica com cranberries (origem = base). estragado: um escuro e amassado na borda da frente."""
    _el(ctx, 8, 2, 78, 24, "#200A18", 0.35)
    _el(ctx, 0, -52, 80, 29, TINTA); _el(ctx, 0, -52, 76, 26, "#9FB8D8")
    for i, (x, y) in enumerate(((-46, -60), (-22, -68), (4, -70), (30, -66), (52, -58), (-36, -50), (-8, -56), (20, -54), (44, -46), (-52, -48), (-20, -42), (8, -42), (-2, -80), (24, -80), (-28, -80))):
        baga(ctx, x, y, 14.5)
    ctx.move_to(-78, -52); ctx.curve_to(-70, -2, -40, 4, 0, 4); ctx.curve_to(40, 4, 70, -2, 78, -52)
    ctx.curve_to(60, -22, -60, -22, -78, -52); ctx.close_path()
    ctx.set_source_rgb(*_rgb("#EAF0FA")); ctx.fill_preserve(); ctx.set_source_rgb(*_rgb(TINTA)); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(-62, -20); ctx.curve_to(-30, -4, 30, -4, 62, -20); ctx.set_source_rgb(*_rgb("#4A6FB8")); ctx.set_line_width(8); ctx.stroke()
    if st.get("estragado", True):
        baga(ctx, -14, -35, 19, mole=True, achata=0.45)


def desenha_cr_gigante(ctx, st, t, pal, seed):
    """Cranberry gigante cortado ao meio (origem = base). 'luz' = [t1..t4]: cada bolsa de ar acende."""
    R = st.get("r", 108); luz = st.get("luz", [0, 0, 0, 0])
    _el(ctx, 10, 0, R * 0.95, R * 0.24, "#200A18", 0.4)
    cy = -R * 1.02
    _el(ctx, 0, cy, R + 8, R * 1.04 + 8, TINTA)
    _el(ctx, 0, cy, R, R * 1.04, "#C4143A")
    _el(ctx, 0, cy, R * 0.86, R * 0.9, "#F08A9A")
    _el(ctx, 0, cy, R * 0.78, R * 0.82, "#FFC9CF")
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        k = max(0.0, min(1.0, (t - luz[i]) / 0.18))
        cx, yy = sx * R * 0.33, cy + sy * R * 0.35
        ctx.save(); ctx.translate(cx, yy); ctx.rotate(sx * sy * -0.72)
        if k > 0:
            _halo(ctx, 0, 0, R * 0.62, 0.75 * k * (0.85 + 0.15 * math.sin(t * 6 + i)), (0.55, 0.92, 1))
        pop = 1 + 0.22 * math.sin(k * math.pi)
        _el(ctx, 0, 0, R * 0.2 * pop + 5, R * 0.34 * pop + 5, "#8A1030")
        _el(ctx, 0, 0, R * 0.2 * pop, R * 0.34 * pop, "#6E1430")
        if k > 0:
            _el(ctx, 0, 0, R * 0.17 * pop, R * 0.3 * pop, "#BDF0FF", k)
            _el(ctx, -R * 0.05, -R * 0.1, R * 0.05, R * 0.08, "#FFFFFF", k)
        ctx.restore()
    for dx, dy in ((0, 0), (-0.07, 0.1), (0.08, -0.08), (0.05, 0.13), (-0.08, -0.1)):    # sementes
        _el(ctx, dx * R, cy + dy * R, R * 0.035, R * 0.055, "#C98A4B")
    _el(ctx, 0, cy - R * 1.04, R * 0.11, R * 0.07, "#5A2A1E")


# ---------------------------------------------------------------- barril e escada
def desenha_cr_barril(ctx, st, t, pal, seed):
    """Barril de madeira (origem = base, canto direito do apoio). 'tomba' 0..1 inclina para a direita despejando."""
    k = st.get("tomba", 0.0)
    ctx.save(); ctx.translate(55, 0); ctx.rotate(k * math.radians(76)); ctx.translate(-55, 0)

    def corpo():
        ctx.move_to(-55, 0); ctx.curve_to(-82, -50, -82, -110, -58, -158); ctx.line_to(58, -158); ctx.curve_to(82, -110, 82, -50, 55, 0); ctx.close_path()
    corpo(); ctx.set_source_rgb(*_rgb("#B87A44")); ctx.fill_preserve(); ctx.set_source_rgb(*_rgb(TINTA)); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); corpo(); ctx.clip()
    _ret(ctx, 28, -170, 70, 180, "#7A4A28", a=0.55)
    for x in (-40, -14, 14, 40):
        _ret(ctx, x, -170, 4, 180, "#6A3E22", a=0.7)
    for y in (-135, -38):
        _ret(ctx, -90, y, 180, 17, "#4A4450")
    ctx.restore()
    _el(ctx, 0, -158, 60, 18, TINTA); _el(ctx, 0, -158, 54, 14, "#5E1630")
    if k < 0.55:
        for x, y in ((-30, -163), (-6, -168), (20, -163), (38, -160), (6, -158)):
            baga(ctx, x, y, 12)
    ctx.restore()


def _traj_firme(u):
    """u (s) desde que saiu da boca -> (x, y, no_chao): pulos de 2 degraus ate o chao."""
    marcos = [(560, PAT_Y - 80), (degrau_x(2), degrau_y(2)), (degrau_x(4), degrau_y(4)), (degrau_x(6), degrau_y(6)), (degrau_x(8), degrau_y(8)), (X0 + DX * N - 60, CHAO_Y + 55)]
    T = 0.27
    i = int(u / T)
    if i >= len(marcos) - 1:
        v = u - T * (len(marcos) - 1)
        x, y = marcos[-1]
        a = math.exp(-v * 3)
        return x - 60 * (1 - a), y - abs(math.sin(v * 11)) * 60 * a
    k = u / T - i
    (x0, y0), (x1, y1) = marcos[i], marcos[i + 1]
    return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k * k - 95 * 4 * k * (1 - k)


def desenha_cr_cascata(ctx, st, t, pal, seed):
    """Cranberries na escada, em px de MUNDO (elemento em 0,0). t0 = hora em que comecam a sair; n firmes; 'parados' = moles que ficam nos 2 primeiros degraus
    (aparecem em t0 + atraso); 'pega' = [t, x, y]: a 1a baga termina na mao da Pipo."""
    t0 = st.get("t0", 0.0); r = 21
    ctx.translate(-540, -1000)                          # elemento em (540, 1000) de mundo
    moles = [(degrau_x(2) - 14, degrau_y(2), 0.35), (degrau_x(2) + 24, degrau_y(2), 0.6), (degrau_x(3) - 6, degrau_y(3), 0.8), (degrau_x(3) + 26, degrau_y(3), 1.0)]
    for i, (mx, my, atraso) in enumerate(moles):
        a = t - (t0 + atraso * st.get("atraso_moles", 1.0))
        if a >= 0:
            k = min(1.0, a / 0.28)
            x = 560 + (mx - 560) * k; y = (PAT_Y - 80) + (my - r * 0.7 - (PAT_Y - 80)) * k * k
            baga(ctx, x, y, r, mole=True, achata=0.7 if k >= 1 else 0.0)
    pega = st.get("pega")
    for i in range(st.get("n", 9)):
        u = t - (t0 + i * st.get("passo", 0.13))
        if u < 0:
            continue
        x, y = _traj_firme(u)
        x += (i % 3 - 1) * 9
        if u > 1.35:
            x -= (i * 47) % 260
        if pega and i == 0 and t >= pega[0] - 0.3:
            k = min(1.0, (t - (pega[0] - 0.3)) / 0.3)
            x0_, y0_ = _traj_firme(pega[0] - 0.3 - t0)
            x = x0_ + (pega[1] - x0_) * k; y = y0_ + (pega[2] - y0_) * k - 120 * 4 * k * (1 - k)
        baga(ctx, x, y - r, r, giro=u * 6 if u < 1.4 else 0)


# ---------------------------------------------------------------- livros e panela (T7)
def desenha_cr_livros(ctx, st, t, pal, seed):
    """Pilha de livros de receita em degrau (origem = base, centro). Topos: x=-55 y=-102, x=0 y=-70, x=55 y=-38."""
    _el(ctx, 8, 2, 96, 18, "#200A18", 0.35)
    cores = ("#4A6FB8", "#8C4FA8", "#3E9A68")
    for col, n in ((0, 3), (1, 2), (2, 1)):
        x = -82 + col * 55
        for j in range(n):                                       # livro deitado: capa, miolo creme com folhas, capa e lombada
            y = -32 * (j + 1) - (6 if j == n - 1 else 0)
            h = 32 + (6 if j == n - 1 else 0)
            cor = cores[(col + j) % 3]
            dx = (-3, 3, -1)[j % 3]
            _ret(ctx, x + dx - 2, y, 59, h, TINTA, r=7)
            _ret(ctx, x + dx, y + 2, 55, h - 4, cor, r=5)
            _ret(ctx, x + dx + 12, y + 9, 43, h - 17, "#FFF4DC")
            for k in range(3):
                _ret(ctx, x + dx + 12, y + 12 + k * (h - 20) / 3, 43, 2, "#C9B48A")
            _ret(ctx, x + dx + 5, y + 5, 3, h - 10, "#FFD58A")


def desenha_cr_panela(ctx, st, t, pal, seed):
    """Panela de molho (origem = base)."""
    _el(ctx, 8, 2, 66, 18, "#200A18", 0.35)
    _ret(ctx, -84, -62, 40, 16, TINTA, r=8); _ret(ctx, 44, -62, 40, 16, TINTA, r=8)
    ctx.move_to(-58, -72); ctx.line_to(-54, -14); ctx.curve_to(-50, 6, 50, 6, 54, -14); ctx.line_to(58, -72); ctx.close_path()
    ctx.set_source_rgb(*_rgb("#5A7A9A")); ctx.fill_preserve(); ctx.set_source_rgb(*_rgb(TINTA)); ctx.set_line_width(5); ctx.stroke()
    _el(ctx, 0, -72, 61, 20, TINTA); _el(ctx, 0, -72, 55, 16, "#2A2447"); _el(ctx, 0, -68, 46, 10, "#8A1030")
    _ret(ctx, -40, -50, 12, 34, "#BFD8F0", a=0.5, r=6)


def desenha_cr_despejo(ctx, st, t, pal, seed):
    """Bagas indo da mao ate a panela pulando nos livros (px de mundo, elemento em 0,0). 'rota' = [[x,y],...], t0, n, passo."""
    R = st["rota"]; T = 0.24; r = 15
    ctx.translate(-540, -1000)
    for i in range(st.get("n", 12)):
        u = t - (st.get("t0", 0) + i * st.get("passo", 0.2))
        if u < 0:
            continue
        j = int(u / T)
        if j >= len(R) - 1:
            continue                                  # caiu dentro da panela
        k = u / T - j
        (x0, y0), (x1, y1) = R[j], R[j + 1]
        alt = 12 if j == 0 else 52
        baga(ctx, x0 + (x1 - x0) * k, y0 + (y1 - y0) * k * k - alt * 4 * k * (1 - k) - r, r, giro=u * 7)


FUNDOS_NOVOS = {"escada": fundo_escada}
OBJETOS_NOVOS = {k[8:]: v for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA_NOVOS = {}
