"""Mary Celeste (H 04/12): convés, cabine, porão, escritório de 1884 e a ilustração que vira papel.
Cenários (opções na cena): nv_conves (`ouro`, `rasgada`, `azul`, `botes` 0/1 = bote pendurado; sem bote ficam os turcos vazios),
nv_cabine (`ouro`: dois botes na vigia e porta), nv_porao (`agua`: água até a cintura na frente de quem está de pé), nv_escritorio (`janela` "chuva"/"rua", `noite`),
nv_mesa (mesa do escritor vista de cima). Elementos `nv_*`: origem na BASE (apoio), salvo nv_papel (coordenadas absolutas) e nv_mao (ponta da pena)."""
import math, random
import cairo
from estilo import INK, hexc, mix, texto
from midas import ret, elip, poli, linha, brilho4, cl, _fill

MAD, MAD_E, MAD_L = hexc("#8A5A3A"), hexc("#6B4128"), hexc("#B07C52")
LONA, LONA_E = hexc("#F4EBDC"), hexc("#D9CBB0")
OURO, OURO_L = hexc("#F5C033"), hexc("#FFE58A")
NAVY, CORAL, TEAL = hexc("#1E2A4A"), hexc("#F05D4E"), hexc("#2A9D8F")
CORDA = hexc("#C9A46B")
BRANCO = hexc("#FFF8EC")


def grad(ctx, y0, y1, c0, c1, x0=-600, x1=1680):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(g); ctx.fill()


def luz(ctx, x, y, r, cor, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *cor, a); g.add_color_stop_rgba(1, *cor, 0)
    ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()


def curva(ctx, p0, c1, c2, p1, lw, cor, a=1.0):
    ctx.new_path(); ctx.move_to(*p0); ctx.curve_to(*c1, *c2, *p1); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*cor, a); ctx.stroke()


# ---------------------------------------------------------------- navio
def bote(ctx, x, y, w=300, cor=None, k=1.0, lw=6):
    """Bote de madeira: centro da borda em (x, y). `k` < 1 = desenhado só em parte (a pena terminando)."""
    cor = cor or MAD_L
    h = w * 0.27
    if k < 0.999:
        ctx.save(); ctx.new_path(); ctx.rectangle(x - w / 2 - 20, y - 40, (w + 40) * cl(k), h + 80); ctx.clip()
    ctx.new_path(); ctx.move_to(x - w / 2, y); ctx.line_to(x + w / 2, y)
    ctx.curve_to(x + w * 0.42, y + h * 1.15, x + w * 0.2, y + h, x, y + h); ctx.curve_to(x - w * 0.2, y + h, x - w * 0.42, y + h * 1.15, x - w / 2, y)
    ctx.close_path(); _fill(ctx, cor, lw)
    curva(ctx, (x - w * 0.42, y + h * 0.45), (x - w * 0.2, y + h * 0.62), (x + w * 0.2, y + h * 0.62), (x + w * 0.42, y + h * 0.45), 4, MAD_E)
    ret(ctx, x - w / 2 - 6, y - 12, w + 12, 18, MAD, r=8, lw=lw * 0.7)
    if k < 0.999:
        ctx.restore()


def turcos(ctx, x, y, w=300):
    """Os dois braços curvos (turcos) que seguram o bote."""
    for s in (-1, 1):
        bx = x + s * (w / 2 + 14)
        curva(ctx, (bx, y + 160), (bx, y - 40), (bx, y - 130), (bx - s * 62, y - 112), 20, NAVY)
        linha(ctx, [(bx - s * 62, y - 112), (bx - s * 62, y - 6)], 5, CORDA)


def vela(ctx, cx, y0, w, h, t, rasgada, cor, sombra):
    bojo = 18 * math.sin(t * 1.7 + cx)
    ctx.new_path(); ctx.move_to(cx - w / 2, y0); ctx.line_to(cx + w / 2, y0)
    ctx.curve_to(cx + w / 2 + 30 + bojo, y0 + h * 0.4, cx + w / 2 + 16, y0 + h * 0.75, cx + w / 2 - 6, y0 + h)
    if rasgada:
        f = 24 * math.sin(t * 9)
        for px, py in ((0.30, 0.96), (0.22, 0.62), (0.10, 0.88), (0.02, 0.34), (-0.09, 0.70), (-0.16, 0.52), (-0.24, 0.99)):
            ctx.line_to(cx + w * px + (f if py < 0.8 else 0), y0 + h * py)
        ctx.line_to(cx - w / 2 + 8, y0 + h * 0.80)
    else:
        ctx.curve_to(cx + w * 0.2, y0 + h + 40 + bojo, cx - w * 0.2, y0 + h + 40 + bojo, cx - w / 2 + 6, y0 + h)
    ctx.curve_to(cx - w / 2 - 16 + bojo, y0 + h * 0.7, cx - w / 2 - 20, y0 + h * 0.35, cx - w / 2, y0); ctx.close_path()
    _fill(ctx, cor, 6)
    for k in (-0.27, 0.27):
        curva(ctx, (cx + w * k, y0 + 10), (cx + w * k * 1.2 + bojo, y0 + h * 0.3), (cx + w * k * 1.15, y0 + h * 0.4), (cx + w * k * 1.1, y0 + h * 0.5), 4, sombra)
    if rasgada:                                   # tiras soltas batendo
        for k, (px, py, c) in enumerate(((0.12, 0.88, 170), (-0.20, 0.60, 140))):
            x, y = cx + w * px, y0 + h * py
            b = 34 * math.sin(t * 10 + k * 2)
            poli(ctx, [(x - 20, y - 6), (x + 22, y - 10), (x + 40 + b, y + c * 0.55), (x + 66 + b * 1.6, y + c), (x + 8 + b, y + c * 0.7)], cor, 5)
    ret(ctx, cx - w / 2 - 34, y0 - 20, w + 68, 24, MAD_E, r=12, lw=5)


def fundo_conves(ctx, S):
    t = S.tv; o = S.opts
    ouro, azul, ras = o.get("ouro"), o.get("azul"), o.get("rasgada", not o.get("ouro"))
    if ouro:
        ceu0, ceu1, mar0, mar1, esp = "#F2A93B", "#FFE9A8", "#D99A45", "#9C6A3C", "#FFE9A8"
        deck, deck_l, deck_e = hexc("#D99A4E"), hexc("#F2BE6A"), hexc("#A86C32")
        vl, vs = hexc("#FFF0C2"), hexc("#E9C77A")
    elif azul:
        ceu0, ceu1, mar0, mar1, esp = "#2C4474", "#6D8FC0", "#3C5C8C", "#1F3358", "#A9C4E8"
        deck, deck_l, deck_e = hexc("#566A8C"), hexc("#6C82A6"), hexc("#39496A")
        vl, vs = hexc("#B8C8E0"), hexc("#8CA0C0")
    else:
        ceu0, ceu1, mar0, mar1, esp = "#6E8096", "#BCC7D1", "#6C8394", "#33495E", "#D6E0E6"
        deck, deck_l, deck_e = hexc("#7C6A5C"), hexc("#948070"), hexc("#55483F")
        vl, vs = hexc("#DAD8CF"), hexc("#B6B4AA")
    grad(ctx, -600, 800, hexc(ceu0), hexc(ceu1))
    if ouro:
        luz(ctx, 330, 700, 620, hexc("#FFF6C8"), 0.95); elip(ctx, 330, 735, 95, 95, hexc("#FFF4C0"))
    else:
        for i, (x, y, r) in enumerate(((140, 240, 190), (560, 160, 230), (980, 380, 200), (330, 560, 160))):
            x += 22 * math.sin(t * 0.25 + i)
            for dx, dy, k in ((0, 0, 1), (-r * .7, r * .2, .65), (r * .75, r * .18, .7)):
                elip(ctx, x + dx, y + dy, r * k, r * k * .42, hexc("#8E9DB0" if not azul else "#4D6896"), a=0.55)
    # mar desfocado: faixas suaves e manchas sem contorno
    grad(ctx, 790, 1130, hexc(mar0), hexc(mar1))
    rnd = random.Random(7)
    for i in range(90):
        y = 800 + (rnd.random() ** 1.4) * 280
        x = (rnd.random() * 1500 - 200 + t * (10 + y * 0.03)) % 1500 - 200
        for g, a in ((1.7, 0.10), (1.2, 0.16), (0.8, 0.22)):
            elip(ctx, x, y + 4 * math.sin(t * 2 + i), (24 + (y - 800) * 0.2) * g, (4 + (y - 800) * 0.018) * g, hexc(esp), a=a)
    # mastros, velas e cordame
    for mx, larg in ((880, 34), (170, 28)):
        ret(ctx, mx - larg / 2, -600, larg, 1750, MAD, lw=6); ret(ctx, mx - larg / 2 + 5, -600, 8, 1750, MAD_L)
    for p0, p1 in (((880, 40), (1180, 1010)), ((880, 40), (520, 1010)), ((170, 90), (-120, 1010)), ((170, 90), (470, 1010))):
        linha(ctx, [p0, p1], 5, NAVY, a=0.75)
    vela(ctx, 880, 110, 470, 230, t, False, vl, vs)
    vela(ctx, 880, 400, 540, 280, t, ras, vl, vs)
    vela(ctx, 170, 150, 360, 220, t, ras, vl, vs)
    vela(ctx, 170, 430, 420, 240, t, False, vl, vs)
    if ras:                                       # cabos soltos
        for x, y, ln in ((660, 400, 520), (360, 430, 420)):
            b = 45 * math.sin(t * 2.2 + x)
            curva(ctx, (x, y), (x + 10, y + ln * .4), (x + b, y + ln * .6), (x + b * 1.5, y + ln), 8, CORDA)
    # botes (ou os turcos vazios)
    turcos(ctx, 285, 925, 250)
    if o.get("botes", 1 if ouro else 0):
        bote(ctx, 285, 918, 250)
    # amurada
    for x in range(-560, 1660, 92):
        ret(ctx, x, 1040, 38, 110, deck, r=14, lw=5)
    ret(ctx, -600, 1006, 2280, 46, deck_l, r=14, lw=6)
    # tábuado em perspectiva
    ret(ctx, -600, 1135, 2280, 1400, deck)
    linha(ctx, [(-600, 1137), (1680, 1137)], 8, deck_e)
    for i in range(-9, 10):
        linha(ctx, [(540 + i * 92, 1140), (540 + i * 330, 2300)], 6, deck_e)
    for k, y in enumerate((1230, 1390, 1600, 1860)):
        for i in range(-4, 5):
            x = 540 + (i * 2 + k % 2) * (92 + (y - 1140) * 0.205)
            linha(ctx, [(x, y), (x + 70 + (y - 1140) * .1, y)], 5, deck_e)
            elip(ctx, x + 12, y + 16, 5, 3, deck_e)
    if not ouro:                                  # tábuas molhadas
        for x, y, rx in ((330, 1300, 120), (820, 1480, 170), (500, 1760, 220)):
            elip(ctx, x, y, rx, rx * .16, hexc(esp), a=0.28); linha(ctx, [(x - rx * .5, y - 4), (x + rx * .2, y - 4)], 5, BRANCO, a=0.35)
    if ouro:                                      # dourado demais (a pista da virada)
        luz(ctx, 330, 800, 1100, hexc("#FFE08A"), 0.28)
        for i in range(14):
            rnd2 = random.Random(i)
            brilho4(ctx, rnd2.randrange(40, 1040), rnd2.randrange(180, 1700), 26 * max(0, math.sin(t * 2.4 + i * 1.7)), 0.9)


def fundo_cabine(ctx, S):
    t = S.tv; ouro = S.opts.get("ouro")
    par, par_e, piso = (hexc("#B9834F"), hexc("#97673A"), hexc("#8A5A34")) if ouro else (hexc("#5F5E68"), hexc("#474752"), hexc("#3F3A3C"))
    ret(ctx, -600, -600, 2280, 3000, par)
    for x in range(-540, 1700, 118):
        linha(ctx, [(x, -600), (x, 1230)], 6, par_e)
        elip(ctx, x + 22, 360, 6, 6, par_e); elip(ctx, x + 22, 1170, 6, 6, par_e)
    ret(ctx, -600, 150, 2280, 70, MAD_E, lw=6)
    for x in (80, 540, 1000):
        ret(ctx, x - 30, -600, 60, 750, MAD_E, lw=6)
    # vigia redonda
    vx, vy, r = 262, 520, 185
    elip(ctx, vx, vy, r + 28, r + 28, OURO if ouro else hexc("#9A8F6E"), 6)
    ctx.save(); ctx.new_path(); ctx.arc(vx, vy, r, 0, 2 * math.pi); ctx.clip()
    grad(ctx, vy - r, vy + 40, hexc("#F2A93B" if ouro else "#7F92A6"), hexc("#FFE9A8" if ouro else "#BCC7D1"))
    grad(ctx, vy + 40, vy + r, hexc("#D99A45" if ouro else "#5E7688"), hexc("#9C6A3C" if ouro else "#33495E"))
    for i in range(7):
        elip(ctx, vx - r + (i * 73 + t * 22) % (2 * r), vy + 62 + (i % 4) * 28, 30, 5, BRANCO, a=0.4)
    if ouro:                                      # os dois botes pendurados certinhos
        linha(ctx, [(vx - r, vy - 92), (vx + r, vy - 92)], 12, MAD_E)
        for bx in (vx - 82, vx + 86):
            for s in (-48, 48):
                linha(ctx, [(bx + s, vy - 92), (bx + s, vy - 6)], 5, NAVY)
            bote(ctx, bx, vy - 6, 146, hexc("#FFF0C2"), lw=5)
    ctx.restore()
    ctx.new_path(); ctx.arc(vx, vy, r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for a in range(8):
        elip(ctx, vx + (r + 14) * math.cos(a * math.pi / 4), vy + (r + 14) * math.sin(a * math.pi / 4), 7, 7, NAVY)
    # porta aberta
    ret(ctx, 640, 430, 360, 810, MAD_E, r=14, lw=7)
    grad(ctx, 460, 1228, hexc("#E9B664" if ouro else "#333A4C"), hexc("#B07C46" if ouro else "#232838"), 668, 972)
    for k in range(5):
        ret(ctx, 668, 1228 - k * 54 - 20, 304 - k * 30, 14, MAD_E, a=0.6)
    # prateleira de mapas
    for i, (x, c) in enumerate(((78, LONA), (128, LONA_E), (176, LONA))):
        ret(ctx, x, 912 - i % 2 * 14, 44, 98 + i % 2 * 14, c, r=20, lw=5); elip(ctx, x + 22, 922 - i % 2 * 14, 14, 9, par_e, 3); ret(ctx, x, 958, 44, 12, CORAL)
    ret(ctx, 40, 1008, 440, 28, MAD_L, r=8, lw=6)
    for x in (80, 430):
        poli(ctx, [(x, 1036), (x + 18, 1036), (x, 1096)], MAD_E, 5)
    ret(ctx, -600, 1225, 2280, 1200, piso)
    for y in (1300, 1420, 1580, 1780):
        linha(ctx, [(-600, y), (1680, y)], 6, par_e)
    # lampião pendurado balançando
    ctx.save(); ctx.translate(560, 220); ctx.rotate(0.12 * math.sin(t * 1.5))
    linha(ctx, [(0, 0), (0, 130)], 6, NAVY); luz(ctx, 0, 185, 260, hexc("#FFE08A" if ouro else "#9FB4D8"), 0.5)
    ret(ctx, -36, 130, 72, 20, NAVY, r=6); ret(ctx, -28, 148, 56, 76, hexc("#FFE58A" if ouro else "#7E8CA8"), r=20, lw=5); ret(ctx, -40, 220, 80, 22, NAVY, r=6)
    ctx.restore()
    if ouro:
        luz(ctx, 540, 700, 1000, hexc("#FFE08A"), 0.30)


def fundo_porao(ctx, S):
    t = S.tv
    ret(ctx, -600, -600, 2280, 3000, hexc("#2A2A3A"))
    for x in range(-500, 1700, 190):
        ret(ctx, x, -600, 56, 1900, hexc("#3C3640"), lw=5)
    for y in (330, 700, 1040):
        ret(ctx, -600, y, 2280, 34, hexc("#4A3F44"), lw=5)
    # luz que entra pela escotilha
    poli(ctx, [(330, -100), (750, -100), (990, 1500), (90, 1500)], hexc("#AFC3DA"), a=0.16)
    for k, (y, s, d) in enumerate(((760, 0.62, 0.45), (1010, 0.8, 0.2))):
        for i in range(-1, 8):
            barril_(ctx, i * 195 * s + 60 + k * 50, y, s, d)
    ret(ctx, -600, 1100, 2280, 1500, hexc("#4C3B34"))
    for y in (1180, 1300, 1460, 1680):
        linha(ctx, [(-600, y), (1680, y)], 6, hexc("#33262A"))


def frente_porao(ctx, S):
    t = S.tv
    if not S.opts.get("agua"):
        return
    y0 = S.opts.get("nivel", 1300)

    def onda(dy, amp, vel):
        ctx.new_path(); ctx.move_to(-600, y0 + dy)
        for x in range(-600, 1701, 60):
            ctx.line_to(x, y0 + dy + amp * math.sin(x * 0.018 + t * vel))
        ctx.line_to(1700, 2500); ctx.line_to(-600, 2500); ctx.close_path()
    onda(0, 16, 3.2); ctx.set_source_rgba(*hexc("#1F6E80"), 0.80); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#BFE6E8")); ctx.set_line_width(8); ctx.stroke()
    onda(150, 22, -2.4); ctx.set_source_rgba(*hexc("#123F55"), 0.75); ctx.fill()
    rnd = random.Random(3)
    for i in range(26):
        x, y = rnd.randrange(-100, 1200), y0 + 40 + rnd.randrange(0, 560)
        linha(ctx, [(x + 26 * math.sin(t * 2 + i), y), (x + 70 + 26 * math.sin(t * 2 + i), y)], 6, hexc("#8FD0D6"), a=0.55)
    for x, f in ((200, 0.0), (850, 2.0)):          # tábua e balde boiando
        yy = y0 + 90 + 14 * math.sin(t * 2.6 + f)
        ret(ctx, x - 90 + 18 * math.sin(t + f), yy, 180, 34, MAD_L, r=10, lw=5)


def fundo_escritorio(ctx, S):
    t = S.tv; o = S.opts; noite = o.get("noite")
    ret(ctx, -600, -600, 2280, 3000, hexc("#7E5A44" if not noite else "#4A3A48"))
    for x in range(-560, 1700, 96):
        ret(ctx, x, -600, 30, 1750, hexc("#8C664C" if not noite else "#554254"))
        for y in range(60, 1100, 150):
            elip(ctx, x + 64, y + (x // 96 % 2) * 60, 9, 15, hexc("#A57E5A" if not noite else "#675064"))
    # janela
    wx, wy, w, h = 640, 330, 360, 560
    ret(ctx, wx - 24, wy - 24, w + 48, h + 48, MAD_E, r=14, lw=7)
    ctx.save(); ctx.new_path(); ctx.rectangle(wx, wy, w, h); ctx.clip()
    grad(ctx, wy, wy + h, hexc("#22304E"), hexc("#4A5C7C"), wx, wx + w)
    if o.get("janela") == "rua":
        grad(ctx, wy, wy + h, hexc("#8FA0B4"), hexc("#C9CFD6"), wx, wx + w)
        for x, hh, c in ((wx, 300, "#8E5B4C"), (wx + 120, 370, "#6F6478"), (wx + 245, 260, "#9A7A52")):
            ret(ctx, x, wy + h - hh - 60, 125, hh, hexc(c), lw=5)
            for yy in range(wy + h - hh - 30, wy + h - 130, 70):
                ret(ctx, x + 24, yy, 28, 38, OURO_L, lw=3); ret(ctx, x + 74, yy, 28, 38, OURO_L, lw=3)
        ret(ctx, wx, wy + h - 66, w, 70, hexc("#6E6A66"))
        jornaleiro(ctx, wx + 185 + 10 * math.sin(t * 1.6), wy + h - 18, t)
    for i in range(50):
        rnd = random.Random(i)
        x = wx + rnd.randrange(w); y = wy + (rnd.randrange(h) + t * 620) % h
        linha(ctx, [(x, y), (x - 8, y + 30)], 3.5, hexc("#CFE0F5"), a=0.55)
    ctx.restore()
    linha(ctx, [(wx + w / 2, wy), (wx + w / 2, wy + h)], 12, MAD_E); linha(ctx, [(wx, wy + h * 0.38), (wx + w, wy + h * 0.38)], 12, MAD_E)
    ret(ctx, wx - 40, wy + h + 16, w + 80, 30, MAD_L, r=8, lw=6)
    # estante
    for y in ((520, 760) if o.get("estante", True) else ()):
        x = 40
        rnd = random.Random(y)
        while x < 390:
            ww, hh = rnd.randrange(34, 56), rnd.randrange(120, 175)
            ret(ctx, x, y - hh, ww, hh, hexc(("#B23A48", "#2A9D8F", "#26355C", "#C9972F", "#6B4128")[rnd.randrange(5)]), r=5, lw=4)
            ret(ctx, x + 6, y - hh + 22, ww - 12, 9, OURO_L); x += ww + 4
        ret(ctx, 24, y, 400, 26, MAD_E, r=6, lw=5)
    ret(ctx, -600, 1150, 2280, 1400, hexc("#6B4630" if not noite else "#45303A"))
    for i in range(-8, 9):
        linha(ctx, [(540 + i * 100, 1150), (540 + i * 330, 2300)], 6, MAD_E)
    ret(ctx, -600, 1128, 2280, 34, MAD_E, lw=5)
    elip(ctx, 540, 1580, 520, 120, hexc("#9A3F48"), 6); elip(ctx, 540, 1580, 410, 88, hexc("#B9575A"))
    luz(ctx, 220, 900, 760, hexc("#FFC866"), 0.22)


def fundo_mesa(ctx, S):
    t = S.tv; noite = S.opts.get("noite")
    ret(ctx, -600, -600, 2280, 3000, hexc("#7A4E30" if not noite else "#4E3330"))
    for y in range(-500, 2300, 210):
        linha(ctx, [(-600, y), (1680, y)], 7, MAD_E)
        rnd = random.Random(y)
        for i in range(7):
            x = rnd.randrange(-500, 1500); yy = y + rnd.randrange(30, 180)
            curva(ctx, (x, yy), (x + 80, yy - 16), (x + 160, yy + 16), (x + 260, yy), 5, MAD_E, a=0.7)
    for i, (x, y, r) in enumerate(((60, 330, -0.25), (1010, 1330, 0.3), (40, 1450, 0.12))):
        ctx.save(); ctx.translate(x, y); ctx.rotate(r); ret(ctx, -150, -200, 300, 400, LONA_E, r=6, lw=6)
        for k in range(8):
            linha(ctx, [(-110, -150 + k * 42), (100 - (k % 3) * 30, -150 + k * 42)], 6, hexc("#8C7A64"))
        ctx.restore()
    luz(ctx, 130, 130, 900, hexc("#FFC866"), 0.45 + 0.04 * math.sin(t * 7))


# ---------------------------------------------------------------- objetos
def barril_(ctx, x, y, s=1.0, escuro=0.0):
    c = mix(MAD_L, hexc("#1C1C2A"), escuro); a = mix(NAVY, hexc("#1C1C2A"), escuro)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.new_path(); ctx.move_to(-82, -270); ctx.curve_to(-125, -180, -125, -90, -82, 0); ctx.line_to(82, 0); ctx.curve_to(125, -90, 125, -180, 82, -270); ctx.close_path(); _fill(ctx, c, 6)
    for k in (-40, 0, 40):
        curva(ctx, (k * 0.8, -266), (k * 1.25, -180), (k * 1.25, -90), (k * 0.8, -4), 4, mix(MAD_E, hexc("#1C1C2A"), escuro))
    for yy, w in ((-232, 100), (-62, 100)):
        ret(ctx, -w - 2, yy, 2 * w + 4, 24, a, r=8, lw=4)
    elip(ctx, 0, -270, 82, 22, mix(MAD, hexc("#1C1C2A"), escuro), 6)
    ctx.restore()


def d_barril(ctx, st, t, pal, seed):
    barril_(ctx, 0, 0)
    d = st.get("toca", 0)
    if d > 0.01:
        for r in (40, 75):
            ctx.new_path(); ctx.arc(0, -140, r + 30 * d, -0.6, 0.6); ctx.set_source_rgba(*BRANCO, d); ctx.set_line_width(7); ctx.stroke()
    return {"corpo": (-112, -292, 112, 0)}


def rolo(ctx, x, y):
    for k in range(5):
        elip(ctx, x, y - k * 20, 118 - k * 9, 36 - k * 3, CORDA, 6)
    elip(ctx, x, y - 80, 34, 11, MAD_E, 5)
    curva(ctx, (x + 100, y - 10), (x + 180, y + 20), (x + 130, y + 50), (x + 220, y + 56), 20, CORDA)


def d_primeiro(ctx, st, t, pal, seed):
    """1º plano do convés: barril + rolo de corda."""
    barril_(ctx, 0, 0, 1.15); rolo(ctx, 185, 20)
    return {"corpo": (-130, -335, 400, 70)}


def d_escotilha(ctx, st, t, pal, seed):
    """Escotilha aberta no tábuado, com a tampa caída ao lado."""
    poli(ctx, [(-230, -150), (170, -150), (230, 20), (-270, 20)], MAD_L, 7)
    poli(ctx, [(-195, -126), (142, -126), (185, -6), (-226, -6)], hexc("#10141F"), 6)
    ctx.save(); _p = [(-195, -126), (142, -126), (185, -6), (-226, -6)]; ctx.new_path(); ctx.move_to(*_p[0])
    for p in _p[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.clip()
    for k in range(4):
        yy = -62 + k * 18 + 4 * math.sin(t * 3 + k)
        linha(ctx, [(-190 + k * 40, yy), (-60 + k * 70, yy)], 6, hexc("#5FA8B8"), a=0.8)
    linha(ctx, [(-150, -126), (-175, -20)], 10, MAD); linha(ctx, [(-90, -126), (-115, -20)], 10, MAD)
    for y in (-100, -70, -40):
        linha(ctx, [(-155, y), (-95, y)], 8, MAD)
    ctx.restore()
    poli(ctx, [(190, -40), (400, -96), (470, 20), (260, 80)], MAD, 7)
    for k in (0.3, 0.55, 0.8):
        linha(ctx, [(190 + 70 * k, -40 + 120 * k), (400 + 70 * k, -96 + 116 * k)], 6, MAD_E)
    return {"corpo": (-270, -150, 470, 80)}


def d_corrimao(ctx, st, t, pal, seed):
    for x in range(-640, 700, 210):
        ret(ctx, x - 34, 20, 68, 520, MAD_E, r=18, lw=7)
    ret(ctx, -700, -10, 1400, 76, MAD, r=26, lw=7)
    linha(ctx, [(-660, 8), (660, 8)], 8, BRANCO, a=0.45)          # molhado
    for i, x in enumerate((-430, -150, 230, 480)):
        u = (t * 0.9 + i * 0.37) % 1.0
        elip(ctx, x, 70 + 90 * u * u, 8, 13, hexc("#CFE6F5"), a=1 - u)
    return {"corpo": (-700, -10, 700, 400)}


def d_caderno(ctx, st, t, pal, seed):
    """Diário de bordo aberto com 10 riscos (um por pessoa)."""
    poli(ctx, [(-190, 0), (-170, -190), (170, -190), (190, 0)], MAD_E, 7)
    poli(ctx, [(-170, -10), (-153, -178), (-4, -168), (0, -4)], LONA, 5); poli(ctx, [(170, -10), (153, -178), (4, -168), (0, -4)], LONA, 5)
    for k in range(5):
        linha(ctx, [(-135, -140 + k * 28), (-30, -136 + k * 28)], 5, hexc("#8C7A64"))
    n = int(st.get("n", 10) + 0.001)
    for i in range(n):
        x = 26 + (i % 5) * 24 + (0 if i % 5 else 0); y = -138 if i < 5 else -76
        linha(ctx, [(x, y), (x - 5, y + 44)], 7, NAVY)
    return {"corpo": (-190, -190, 190, 0)}


def d_suporte(ctx, st, t, pal, seed):
    """Berço vazio do bote APOIADO na escotilha principal; cabo amarrado nele, passando pela amurada até o mar. Origem na base do berço."""
    elip(ctx, 0, 74, 400, 40, hexc("#000000"), a=0.30)
    poli(ctx, [(-350, -36), (350, -36), (392, 44), (-392, 44)], MAD_E, 7)      # tampo da escotilha
    ret(ctx, -392, 42, 784, 38, MAD, r=6, lw=6)
    for k in range(-5, 6):
        linha(ctx, [(k * 62, -32), (k * 69, 40)], 6, mix(MAD_E, INK, 0.5))
    linha(ctx, [(-368, 2), (368, 2)], 6, mix(MAD_E, INK, 0.5))
    elip(ctx, 0, 6, 310, 20, hexc("#000000"), a=0.30)
    poli(ctx, [(-300, 0), (-262, -70), (262, -70), (300, 0)], MAD, 7)
    for k in range(-2, 3):
        linha(ctx, [(k * 96, -68), (k * 112, -4)], 5, MAD_E)
    for x in (-180, 180):
        ctx.new_path(); ctx.move_to(x - 80, -70); ctx.line_to(x - 80, -210)
        ctx.curve_to(x - 55, -95, x + 55, -95, x + 80, -210); ctx.line_to(x + 80, -70); ctx.close_path(); _fill(ctx, MAD_L, 7)
        ctx.new_path(); ctx.move_to(x - 62, -165); ctx.curve_to(x - 40, -105, x + 40, -105, x + 62, -165); ctx.set_source_rgb(*MAD_E); ctx.set_line_width(7); ctx.stroke()
    b = 7 * math.sin(t * 2.4)
    # amarra no berço -> corrimão (y local -512) -> mar além da amurada
    curva(ctx, (250, -190), (250 + b, -290), (190 + b, -400), (200, -515), 18, INK); curva(ctx, (250, -190), (250 + b, -290), (190 + b, -400), (200, -515), 12, CORDA)
    curva(ctx, (200, -515), (240, -600), (290, -640), (320, -575), 14, INK); curva(ctx, (200, -515), (240, -600), (290, -640), (320, -575), 9, CORDA)
    for dy in (-196, -178):
        linha(ctx, [(232, dy), (272, dy - 8)], 15, INK); linha(ctx, [(234, dy), (270, dy - 8)], 9, CORDA)
    for dx in (-9, 9):
        linha(ctx, [(200 + dx, -530), (200 + dx * 0.4, -500)], 12, CORDA)
    return {"corpo": (-392, -210, 392, 80)}


def d_caixote(ctx, st, t, pal, seed):
    for i, (x, c) in enumerate(((-95, LONA_E), (0, LONA), (92, LONA_E))):
        ctx.new_path(); ctx.move_to(x - 55, -150); ctx.curve_to(x - 75, -270, x - 20, -250, x - 22, -285); ctx.line_to(x + 22, -285)
        ctx.curve_to(x + 20, -250, x + 75, -270, x + 55, -150); ctx.close_path(); _fill(ctx, c, 6); ret(ctx, x - 24, -268, 48, 12, CORDA, r=5, lw=3)
    for x, c in ((-150, TEAL), (150, CORAL)):
        ret(ctx, x - 34, -250, 68, 105, c, r=10, lw=5); ret(ctx, x - 34, -220, 68, 42, LONA, lw=3); elip(ctx, x, -250, 34, 10, hexc("#C9CFD6"), 5)
    ret(ctx, -200, -165, 400, 165, MAD_L, r=8, lw=7)
    for y in (-112, -56):
        linha(ctx, [(-196, y), (196, y)], 6, MAD_E)
    for x in (-184, 164):
        ret(ctx, x, -165, 22, 165, MAD, lw=4)
    return {"corpo": (-200, -285, 200, 0)}


def d_mesa_cabine(ctx, st, t, pal, seed):
    """Mesa da cabine (origem no tampo). `posta`: toalha, xícaras fumegando e prato servido; senão vazia e molhada."""
    posta = st.get("posta", 1)
    for x in (-360, 360):
        ret(ctx, x - 24, 20, 48, 420, MAD_E, r=10, lw=6)
    poli(ctx, [(-390, -64), (390, -64), (450, 22), (-450, 22)], LONA if posta else MAD_L, 7)
    if posta:
        ctx.new_path(); ctx.move_to(-450, 22); ctx.line_to(450, 22); ctx.line_to(446, 110)
        for i in range(9, -10, -2):
            ctx.curve_to(i * 49.5 + 25, 140, i * 49.5 - 25, 140, (i - 1) * 49.5, 100)
        ctx.close_path(); _fill(ctx, BRANCO, 6)
        linha(ctx, [(-440, 56), (440, 56)], 10, CORAL)
        for x in (-250, 235):
            elip(ctx, x, -10, 76, 20, hexc("#C9D8F0"), 5)
            ret(ctx, x - 44, -80, 88, 72, BRANCO, r=24, lw=6); elip(ctx, x, -76, 40, 12, hexc("#9A5A2E"), 4)
            ctx.new_path(); ctx.arc(x + 54, -48, 20, -1.4, 1.4); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
            for k in (-18, 16):
                b = 14 * math.sin(t * 3 + k + x)
                curva(ctx, (x + k, -96), (x + k + 26 + b, -135), (x + k - 26 - b, -165), (x + k + b, -210), 9, BRANCO, a=0.85)
        elip(ctx, 0, -18, 125, 34, BRANCO, 6); elip(ctx, 0, -22, 88, 22, hexc("#DDE6F2"))
        elip(ctx, -30, -34, 46, 24, hexc("#C9772F"), 5); elip(ctx, 40, -30, 34, 17, hexc("#6FA84C"), 5); elip(ctx, 10, -44, 20, 14, OURO, 4)
    else:
        for k in range(-3, 4):
            linha(ctx, [(k * 105, -60), (k * 122, 18)], 5, MAD_E)
        ret(ctx, -450, 22, 900, 36, MAD, r=8, lw=6)
        for x, rx in ((-230, 100), (150, 150)):
            elip(ctx, x, -22, rx, 20, hexc("#9FC4E0"), a=0.7); linha(ctx, [(x - rx * .5, -28), (x + rx * .1, -28)], 6, BRANCO, a=0.8)
        u = (t * 1.1) % 1.0
        elip(ctx, 150, -340 + 320 * u * u, 9, 15, hexc("#CFE6F5"), 3)
        if u < 0.25:
            ctx.new_path(); ctx.save(); ctx.translate(150, -22); ctx.scale(1, 0.25); ctx.arc(0, 0, 40 + 260 * u, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(*BRANCO, 1 - 4 * u); ctx.set_line_width(5); ctx.stroke()
    return {"corpo": (-450, -80, 450, 150)}


def d_armario(ctx, st, t, pal, seed):
    """Armário de instrumentos aberto sobre uma cômoda: na espuma, só os moldes do sextante e do cronômetro. Origem na base do armário."""
    elip(ctx, 0, 178, 250, 26, hexc("#000000"), a=0.30)
    for x in (-205, 185):
        ret(ctx, x, 120, 24, 55, MAD_E, r=6, lw=5)
    ret(ctx, -225, 0, 450, 135, MAD, r=10, lw=7)
    for x in (-205, 10):
        ret(ctx, x, 40, 195, 74, MAD_L, r=8, lw=5); elip(ctx, x + 98, 77, 12, 12, OURO, 4)
    ret(ctx, -240, -6, 480, 28, MAD_E, r=8, lw=6)
    ret(ctx, -180, -400, 360, 400, MAD_E, r=14, lw=7); ret(ctx, -154, -374, 308, 348, hexc("#4F8A86"), r=8, lw=5)
    fundo, borda = hexc("#142A2C"), hexc("#BFEAE0")
    # sextante: setor de 60 graus com arco graduado, alidade, luneta e punho
    def setor():
        ctx.new_path(); ctx.move_to(-12, -356); ctx.line_to(12, -356); ctx.line_to(112, -232)
        ctx.curve_to(60, -188, -60, -188, -112, -232); ctx.close_path()
    setor(); ctx.set_source_rgb(*fundo); ctx.fill_preserve(); ctx.set_source_rgb(*borda); ctx.set_line_width(7); ctx.stroke()
    curva(ctx, (-90, -238), (-48, -208), (48, -208), (90, -238), 5, borda)
    for k in range(-4, 5):
        x = k * 21; y = -216 - (k * k) * 1.4
        linha(ctx, [(x, y), (x * 1.04, y + 11)], 4, borda)
    linha(ctx, [(0, -346), (34, -213)], 8, borda); elip(ctx, 0, -343, 13, 13, borda, 3)
    linha(ctx, [(-92, -288), (-26, -306)], 20, borda); linha(ctx, [(-88, -289), (-30, -305)], 11, fundo)
    elip(ctx, 50, -290, 17, 17, fundo); ctx.new_path(); ctx.arc(50, -290, 17, 0, 2 * math.pi); ctx.set_source_rgb(*borda); ctx.set_line_width(5); ctx.stroke()
    # cronômetro: caixa quadrada com mostrador redondo, marcas e ponteiros
    ret(ctx, -82, -172, 164, 140, fundo, r=16)
    ctx.new_path(); ctx.rectangle(-82, -172, 164, 140); ctx.set_source_rgb(*borda); ctx.set_line_width(7); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -102, 56, 0, 2 * math.pi); ctx.stroke()
    for k in range(12):
        a = k * math.pi / 6
        linha(ctx, [(42 * math.cos(a), -102 + 42 * math.sin(a)), (51 * math.cos(a), -102 + 51 * math.sin(a))], 4, borda)
    linha(ctx, [(0, -102), (0, -140)], 6, borda); linha(ctx, [(0, -102), (26, -88)], 6, borda)
    poli(ctx, [(-180, -400), (-262, -424), (-262, -12), (-180, 0)], MAD, 7); elip(ctx, -240, -210, 11, 11, OURO, 4)
    u = (t * 1.1) % 1.0                           # goteira
    elip(ctx, 205, -430 + 430 * u * u, 8, 13, hexc("#CFE6F5"), 3)
    elip(ctx, 205, 6, 34, 7, hexc("#9FC4E0"), a=0.9)
    return {"corpo": (-262, -424, 240, 175)}


def d_tabua(ctx, st, t, pal, seed):
    """Escrivaninha alta de pés finos (as pernas de quem escreve aparecem). Origem no chão."""
    h = st.get("h", 300); w = st.get("w", 520)
    for x in (-w / 2 + 26, w / 2 - 26):
        ret(ctx, x - 14, -h, 28, h, MAD_E, r=8, lw=6)
    poli(ctx, [(-w / 2 + 40, -h - 58), (w / 2 - 40, -h - 58), (w / 2, -h), (-w / 2, -h)], MAD_L, 7)
    ret(ctx, -w / 2, -h, w, 40, MAD, r=10, lw=7)
    elip(ctx, 0, -h + 20, 12, 10, OURO, 4)
    return {"corpo": (-w / 2, -h - 58, w / 2, 0)}


def d_folha(ctx, st, t, pal, seed):
    """Folha manuscrita DEITADA no tampo (baixa, em perspectiva); linhas escritas conforme `u`."""
    poli(ctx, [(-142, -44), (142, -44), (156, 0), (-156, 0)], LONA, 4)
    texto(ctx, st.get("titulo", "Depoimento"), -62, -28, 28, cor=NAVY, contorno=None, sombra=False, max_w=150)
    u = st.get("u", 1.0)
    for k in range(2):
        f = cl(u * 2 - k)
        if f > 0.02:
            linha(ctx, [(-128, -13 + k * 8), (-128 + 190 * f, -13 + k * 8)], 3, NAVY)
    linha(ctx, [(30, -31), (118, -31)], 3, NAVY)
    return {"corpo": (-156, -44, 156, 0)}


def d_escreve(ctx, st, t, pal, seed):
    """Punho e mão do escritor sobre a folha, com a caneta-tinteiro (origem no centro da mão)."""
    pele, casaco = hexc("#F7B6A2"), hexc("#7A3040")
    dx, dy = 6 * math.sin(t * 13), 2 * math.sin(t * 17)
    linha(ctx, [(34, -52), (10 + dx, -10 + dy)], 52, INK); linha(ctx, [(34, -52), (10 + dx, -10 + dy)], 41, casaco)
    ctx.save(); ctx.translate(dx, dy)
    linha(ctx, [(20, -58), (-42, 22)], 17, INK); linha(ctx, [(20, -58), (-42, 22)], 9, NAVY)
    poli(ctx, [(-39, 18), (-52, 35), (-48, 14)], OURO, 3)
    elip(ctx, 0, 0, 32, 24, pele, 5, rot=-0.4)
    for p0, p1 in (((-8, -10), (-27, 1)), ((-1, 8), (-18, 15))):
        linha(ctx, [p0, p1], 19, INK); linha(ctx, [p0, p1], 11, pele)
    ctx.restore()
    return {"corpo": (-52, -60, 55, 35)}


def d_tinteiro(ctx, st, t, pal, seed):
    if st.get("apoio"):
        elip(ctx, 16, -2, 112, 20, hexc("#000000"), a=0.38)
    ret(ctx, -78, -110, 156, 110, hexc("#2F3E6E"), r=30, lw=7); ret(ctx, -52, -140, 104, 34, NAVY, r=10, lw=6)
    elip(ctx, 0, -140, 52, 13, hexc("#10162C"), 5); linha(ctx, [(-50, -80), (-50, -36)], 12, hexc("#8CA0D8"))
    return {"corpo": (-78, -153, 78, 0)}


def d_lampiao(ctx, st, t, pal, seed):
    """Lampião a óleo; `aceso` 0..1."""
    a = st.get("aceso", 1.0); f = 1 + 0.08 * math.sin(t * 13)
    if st.get("apoio"):
        elip(ctx, 18, -2, 135, 24, hexc("#000000"), a=0.38)
    if a > 0.02:
        luz(ctx, 0, -250, 330, hexc("#FFC866"), 0.55 * a)
    ret(ctx, -86, -30, 172, 30, OURO, r=14, lw=6); elip(ctx, 0, -88, 92, 66, hexc("#C9972F"), 7); ret(ctx, -46, -170, 92, 34, OURO, r=10, lw=6)
    ctx.new_path(); ctx.move_to(-48, -170); ctx.curve_to(-98, -250, -44, -300, -34, -370); ctx.line_to(34, -370); ctx.curve_to(44, -300, 98, -250, 48, -170); ctx.close_path()
    ctx.set_source_rgba(*mix(hexc("#6E7890"), hexc("#FFF0C0"), a), 0.75); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    if a > 0.05:
        ctx.new_path(); ctx.move_to(0, -186); ctx.curve_to(-36 * a, -210, -14, -250, 0, -186 - 96 * a * f); ctx.curve_to(14, -250, 36 * a, -210, 0, -186); _fill(ctx, hexc("#F28C28"))
        elip(ctx, 0, -208, 12 * a, 22 * a, OURO_L)
    return {"corpo": (-95, -370, 95, 0)}


def d_mao(ctx, st, t, pal, seed):
    """Mão com punho e caneta-tinteiro; origem na PONTA da pena."""
    ctx.save(); ctx.translate(4 * math.sin(t * 19), 3 * math.sin(t * 23))
    poli(ctx, [(0, 0), (30, -18), (190, -180), (160, -210), (14, -34)], NAVY, 6)
    poli(ctx, [(0, 0), (34, -20), (16, -38)], OURO, 4)
    pele, pele_e = hexc("#E8AD8A"), hexc("#CE8F6C")
    linha(ctx, [(330, -80), (720, 240)], 190, INK); linha(ctx, [(330, -80), (720, 240)], 178, hexc("#35456E"))
    linha(ctx, [(306, -100), (356, -60)], 176, INK); linha(ctx, [(309, -98), (353, -62)], 164, BRANCO)
    elip(ctx, 232, -140, 108, 88, pele, 7, rot=-0.6)
    for p0, p1, w in (((200, -190), (96, -118), 50), ((230, -130), (120, -72), 48), ((266, -90), (172, -40), 44)):
        linha(ctx, [p0, p1], w + 12, INK); linha(ctx, [p0, p1], w, pele)
    linha(ctx, [(250, -208), (140, -190)], 62, INK); linha(ctx, [(250, -208), (140, -190)], 50, pele)
    elip(ctx, 142, -190, 14, 10, pele_e)
    ctx.restore()
    return {"corpo": (0, -240, 420, 60)}


_IMGS = {}


def _img(p):
    if p not in _IMGS:
        _IMGS[p] = cairo.ImageSurface.create_from_png(p)
    return _IMGS[p]


def folha_img(ctx, path, cx, cy, s, rot, u=1.0, k_bote=None):
    """A cena (PNG 1080x1920) como ILUSTRAÇÃO numa folha: u=0 é a própria cena na tela; u=1 é papel com margem, tom de tinta e hachura."""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    m = 72
    ret(ctx, -540 - m + 26, -960 - m + 34, 1080 + 2 * m, 1920 + 2 * m, hexc("#000000"), r=10, a=0.30 * u)
    ret(ctx, -540 - m, -960 - m, 1080 + 2 * m, 1920 + 2 * m, hexc("#F6E9C8"), r=10, lw=6)
    ctx.save(); ctx.new_path(); ctx.rectangle(-540, -960, 1080, 1920); ctx.clip()
    ctx.set_source_surface(_img(path), -540, -960); ctx.paint()
    if u > 0.01:
        ret(ctx, -540, -960, 1080, 1920, hexc("#E9C27A"), a=0.22 * u)
        for k in range(-40, 60):
            linha(ctx, [(-540 + k * 46, -960), (-540 + k * 46 - 640, 960)], 2.4, hexc("#6B4128"), a=0.13 * u)
    if k_bote is not None:                         # o último bote, a bico de pena
        x, y = 310, -42
        if k_bote > 0.02:                           # os turcos junto à amurada, riscados antes do bote
            ctx.save(); ctx.new_path(); ctx.rectangle(x - 180, y - 145, 360, 320 * cl(k_bote * 2.5)); ctx.clip()
            turcos(ctx, x, y + 6, 240)
            ctx.restore()
        if k_bote > 0.01:
            bote(ctx, x, y, 240, mix(LONA, MAD_L, cl(k_bote * 1.6 - 0.6)), k=k_bote, lw=9)
    ctx.restore()
    ctx.new_path(); ctx.rectangle(-540, -960, 1080, 1920); ctx.set_source_rgba(*hexc("#6B4128"), u); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()


def d_papel(ctx, st, t, pal, seed):
    """Coordenadas ABSOLUTAS (elemento em x=0,y=0, escala 1, respira False). `u` 0 = tela cheia; 1 = folha em (px,py) com escala ps."""
    u = cl(st.get("u", 1.0))
    s = 1 + (st.get("ps", 0.6) - 1) * u
    folha_img(ctx, st["img"], 540 + (st.get("px", 540) - 540) * u, 960 + (st.get("py", 860) - 960) * u, s, st.get("pr", -0.05) * u, u, st.get("bote"))
    return {}


def d_revistas(ctx, st, t, pal, seed):
    """Pilha de revistas impressas; a de cima aberta na ilustração (origem na base)."""
    for k in range(6):
        ret(ctx, -270 + (k % 3) * 18, -34 - k * 32, 500, 32, hexc(("#E9DCC0", "#D9CBB0", "#C9B48C")[k % 3]), r=6, lw=5)
    poli(ctx, [(-330, -218), (-292, -560), (-6, -530), (0, -212)], LONA, 6); poli(ctx, [(330, -218), (292, -560), (6, -530), (0, -212)], LONA, 6)
    folha_img(ctx, st["img"], -158, -382, 0.150, -0.03)
    for k in range(9):
        linha(ctx, [(40, -486 + k * 28), (270 - (k % 3) * 36, -476 + k * 28)], 6, hexc("#8C7A64"))
    f = (t * 0.7) % 1.0                           # página virando
    if f < 0.55:
        x = 300 * max(0.04, math.cos(f / 0.55 * math.pi * 0.5))
        poli(ctx, [(0, -530), (x, -558 - 50 * math.sin(f / 0.55 * math.pi)), (x * 1.08, -218 - 40 * math.sin(f / 0.55 * math.pi)), (0, -212)], BRANCO, 5)
    return {"corpo": (-330, -610, 330, 0)}


def d_foto(ctx, st, t, pal, seed):
    """Imagem (a ilustração ou o esboço) deitada sobre a mesa; origem no centro."""
    folha_img(ctx, st["img"], 0, 0, st.get("tam", 0.28), st.get("giro", 0.0))
    return {}


def jornaleiro(ctx, x, y, t):
    """Jornaleiro na rua (de costas), braço estendido e mão segurando a revista com o navio dourado."""
    casaco, pele = hexc("#6E7E48"), hexc("#E09E7C")
    x -= 55
    for s in (-1, 1):
        ret(ctx, x + s * 22 - 15, y - 110, 30, 110, NAVY, r=8, lw=4); ret(ctx, x + s * 22 - 20, y - 14, 40, 20, hexc("#2B1D16"), r=8)
    linha(ctx, [(x - 46, y - 210), (x - 70, y - 120)], 36, INK); linha(ctx, [(x - 46, y - 210), (x - 70, y - 120)], 28, casaco)
    elip(ctx, x - 71, y - 108, 13, 15, pele, 4)
    ret(ctx, x - 55, y - 235, 110, 140, casaco, r=38, lw=5)
    elip(ctx, x, y - 270, 40, 42, hexc("#4A2E2A"), 5); ret(ctx, x - 46, y - 320, 92, 36, CORAL, r=18, lw=5)
    b = 4 * math.sin(t * 3)
    braco = [(x + 40, y - 212), (x + 84, y - 168), (x + 108, y - 222 + b)]
    linha(ctx, braco, 38, INK); linha(ctx, braco, 29, casaco)
    mx, my = x + 112, y - 236 + b
    ret(ctx, mx - 36, my - 112, 108, 128, LONA, r=6, lw=5)             # revista
    ret(ctx, mx - 27, my - 102, 90, 84, hexc("#FFD76A"), r=4, lw=3)    # ilustração dourada
    for dx, h in ((2, 52), (34, 42)):
        linha(ctx, [(mx + dx, my - 42), (mx + dx, my - 42 - h)], 4, MAD_E)
        poli(ctx, [(mx + dx + 2, my - 42 - h), (mx + dx + 24, my - 52), (mx + dx + 2, my - 52)], BRANCO, 3)
    poli(ctx, [(mx - 20, my - 44), (mx + 56, my - 44), (mx + 42, my - 28), (mx - 6, my - 28)], MAD_L, 4)
    for k in range(2):
        linha(ctx, [(mx - 22, my - 8 + k * 11), (mx + 52 - k * 20, my - 8 + k * 11)], 4, hexc("#8C7A64"))
    elip(ctx, mx - 4, my + 8, 20, 16, pele, 5)                         # mão por cima da revista
    linha(ctx, [(mx - 2, my + 4), (mx + 16, my - 8)], 15, INK); linha(ctx, [(mx - 2, my + 4), (mx + 16, my - 8)], 8, pele)


def d_chapeu(ctx, st, t, pal, seed):
    """Cabideiro com chapéu de caçador (duas abas) e capa."""
    ret(ctx, -14, -720, 28, 720, MAD_E, r=10, lw=6)
    for s in (-1, 1):
        linha(ctx, [(0, -30), (s * 90, 0)], 22, MAD_E); curva(ctx, (0, -600), (s * 40, -590), (s * 80, -600), (s * 86, -640), 18, MAD_E)
    xad, xad_e = hexc("#A8865A"), hexc("#7E5E3A")
    for s in (-1, 1):                              # casaco pendurado: ombros, mangas e botões
        linha(ctx, [(s * 78, -600), (s * 128, -350)], 58, INK); linha(ctx, [(s * 78, -600), (s * 128, -350)], 46, xad_e)
    poli(ctx, [(-26, -655), (-98, -608), (-86, -460), (-118, -250), (118, -250), (86, -460), (98, -608), (26, -655), (0, -590)], xad, 6)
    linha(ctx, [(0, -590), (0, -252)], 6, xad_e)
    for k in range(4):
        elip(ctx, 22, -540 + k * 74, 10, 10, xad_e, 4)
    ctx.new_path(); ctx.arc(0, -748, 82, math.pi, 2 * math.pi); ctx.close_path(); _fill(ctx, xad, 7)
    for s in (-1, 1):
        elip(ctx, s * 92, -746, 46, 17, xad_e, 6, rot=s * 0.25)
    for k in (-40, 0, 40):
        linha(ctx, [(k, -822 + abs(k) * 0.4), (k * 1.2, -752)], 5, xad_e)
    linha(ctx, [(-80, -764), (80, -764)], 9, xad_e); elip(ctx, 0, -832, 13, 10, CORAL, 4)
    return {"corpo": (-140, -845, 140, 0)}


def d_cachimbo(ctx, st, t, pal, seed):
    curva(ctx, (-20, -36), (40, -30), (60, -100), (120, -92), 22, NAVY)
    ret(ctx, -76, -88, 62, 76, MAD, r=18, lw=6); elip(ctx, -45, -86, 31, 10, hexc("#2B1D16"), 5)
    for k in range(3):
        u = (t * 0.6 + k / 3) % 1.0
        elip(ctx, -45 + 18 * math.sin(u * 6), -105 - 130 * u, 10 + 20 * u, 8 + 14 * u, BRANCO, a=0.55 * (1 - u))
    return {"corpo": (-76, -100, 130, 0)}


def d_costas(ctx, st, t, pal, seed):
    """Marinheiro adulto DE COSTAS (duas pernas, pés no chão em y=0, ~640 px de altura)."""
    casaco, calca, cab = hexc(st.get("roupa", "#B08A56")), hexc(st.get("calca", "#2B2440")), hexc(st.get("cabelo_cor", "#4A2E1E"))
    pele = hexc(st.get("pele_cor", "#E09E7C")); b = 3 * math.sin(t * 2.2 + seed)
    for s in (-1, 1):
        ret(ctx, s * 40 - 30, -250, 60, 240, calca, r=18, lw=6); ret(ctx, s * 44 - 38, -34, 76, 34, hexc("#2B1D16"), r=14, lw=5)
    for s in (() if st.get("sem_bracos") else (-1, 1)):          # sem_bracos: quem chama desenha os braços
        linha(ctx, [(s * 92, -440 + b), (s * 128, -250 + b)], 60, INK); linha(ctx, [(s * 92, -440 + b), (s * 128, -250 + b)], 48, casaco)
        elip(ctx, s * 130, -226 + b, 24, 28, pele, 5)
    poli(ctx, [(-112, -470 + b), (-60, -500 + b), (60, -500 + b), (112, -470 + b), (92, -230 + b), (-92, -230 + b)], casaco, 7)
    linha(ctx, [(0, -480 + b), (0, -240 + b)], 5, mix(casaco, INK, 0.4))
    linha(ctx, [(-90, -300 + b), (90, -300 + b)], 16, mix(casaco, INK, 0.45))
    ret(ctx, -24, -528 + b, 48, 40, pele, r=12, lw=5)
    elip(ctx, -78, -572 + b, 16, 22, pele, 5); elip(ctx, 78, -572 + b, 16, 22, pele, 5)
    elip(ctx, 0, -584 + b, 82, 84, cab, 7)                       # nuca coberta pelo cabelo curto
    for x0, y0, x1, y1 in ((-4, -660, -40, -626), (8, -658, 46, -624), (-30, -618, -52, -566), (4, -624, -4, -556), (36, -614, 52, -562), (-22, -540, -14, -512), (24, -540, 16, -512)):
        curva(ctx, (x0, y0 + b), ((x0 + x1) / 2 + 10, y0 + b), (x1, (y0 + y1) / 2 + b), (x1, y1 + b), 5, mix(cab, INK, 0.4))
    return {"corpo": (-155, -695, 155, 0)}


def d_descendo(ctx, st, t, pal, seed):
    """Hipótese: bote no mar ao lado e silhuetas ADULTAS de costas descendo pela escada de corda (sem rosto). Origem na borda da amurada."""
    c = hexc("#16233F")
    for x in (-46, 46):
        linha(ctx, [(x, 0), (x + 40, 330)], 9, CORDA)
    for k in range(1, 7):
        linha(ctx, [(-46 + 6 * k, k * 48), (46 + 6 * k, k * 48)], 8, CORDA)
    def vulto(x, y, s, sobe=False):
        for lado in (-1, 1):
            linha(ctx, [(x + lado * 16 * s, y), (x + lado * 24 * s, y + 70 * s)], 24 * s, c)
            linha(ctx, [(x + lado * 36 * s, y - 80 * s), (x + lado * (60 if sobe else 52) * s, y + (-130 if sobe else -14) * s)], 20 * s, c)
        ret(ctx, x - 42 * s, y - 100 * s, 84 * s, 112 * s, c, r=26 * s); elip(ctx, x, y - 130 * s, 32 * s, 34 * s, c)
    q = 14 * math.sin(t * 3)
    vulto(10, 150 + q, 1.0, True)
    yb = 330 + 12 * math.sin(t * 2.2)
    for x, s in ((170, 0.8), (290, 0.74)):
        vulto(x, yb - 6, s)
    bote(ctx, 150, yb, 480, hexc("#2E4066"), lw=6)
    for x in (-140, 60, 260, 430):
        curva(ctx, (x - 60, yb + 130), (x - 20, yb + 108), (x + 20, yb + 152), (x + 60, yb + 130), 9, hexc("#CFE0F5"), a=0.7)
    return {"corpo": (-100, -20, 460, 480)}


def fundo_costado(ctx, S):
    """HIPÓTESE vista de fora: casco e amurada do navio, escada de corda presa na amurada, bote NO MAR ao lado com adultos de costas."""
    t = S.tv
    grad(ctx, -600, 880, hexc("#2C4474"), hexc("#6D8FC0"))
    grad(ctx, 880, 2400, hexc("#4A6C9C"), hexc("#182A4C"))
    rnd = random.Random(3)
    for i in range(70):
        y = 900 + rnd.random() ** 1.3 * 900
        x = (rnd.random() * 1500 - 200 + t * 18) % 1500 - 200
        elip(ctx, x, y + 4 * math.sin(t * 2 + i), 30 + (y - 900) * 0.08, 5, hexc("#A9C4E8"), a=0.28)
    for mx in (150, 390):
        ret(ctx, mx - 14, -600, 28, 1420, hexc("#3A2E3A"), lw=6)
    vela(ctx, 150, 220, 300, 200, t, True, hexc("#B8C8E0"), hexc("#8CA0C0"))
    vela(ctx, 390, 480, 250, 180, t, False, hexc("#B8C8E0"), hexc("#8CA0C0"))
    # casco
    ctx.new_path(); ctx.move_to(-620, 800); ctx.line_to(540, 800); ctx.curve_to(600, 1050, 590, 1300, 500, 1560); ctx.line_to(-620, 1580); ctx.close_path()
    _fill(ctx, hexc("#5A4450"), 8)
    for y in range(900, 1560, 82):
        linha(ctx, [(-600, y), (560 - max(0, y - 1300) * 0.25, y)], 6, hexc("#3A2B38"))
    ret(ctx, -620, 860, 1185, 50, hexc("#2A2036"), lw=5)
    for x in (60, 220):
        elip(ctx, x, 1070, 38, 38, hexc("#8CA0C0"), 8); elip(ctx, x, 1070, 24, 24, hexc("#1F3358"), 4)
    for x in range(-560, 540, 86):                # balaústres e corrimão da amurada
        ret(ctx, x, 725, 30, 80, hexc("#6C5666"), r=10, lw=5)
    ret(ctx, -620, 696, 1180, 40, hexc("#80687A"), r=14, lw=6)
    # escada de corda amarrada na amurada, encostada no casco
    for x in (425, 505):
        linha(ctx, [(x, 712), (x + 14, 1440)], 16, INK); linha(ctx, [(x, 712), (x + 14, 1440)], 9, CORDA)
        for dy in (700, 720, 736):
            linha(ctx, [(x - 15, dy), (x + 15, dy - 5)], 9, CORDA)
    for k in range(1, 11):
        linha(ctx, [(425 + k, 736 + k * 66), (507 + k, 736 + k * 66)], 10, CORDA)

    def vulto(x, y, s, casaco, cab, bob, **kw):
        ctx.save(); ctx.translate(x, y + bob); ctx.scale(s, s)
        d_costas(ctx, dict(roupa=casaco, calca="#1B2442", cabelo_cor=cab, pele_cor="#A98A94", **kw), t, None, int(x))
        ctx.restore()
    vulto(473, 1250, 0.55, "#5C6E8C", "#2A2036", 7 * math.sin(t * 3), sem_bracos=True)
    for k in (-1, 1):                             # braços segurando os degraus
        braco = [(473 + k * 46, 1015), (473 + k * 62, 955), (473 + k * 34, 905)]
        linha(ctx, braco, 36, INK); linha(ctx, braco, 27, hexc("#5C6E8C")); elip(ctx, 473 + k * 33, 902, 16, 15, hexc("#A98A94"), 5)
    yb = 1450 + 10 * math.sin(t * 2.2)
    ctx.save(); ctx.new_path(); ctx.rectangle(-600, -600, 2280, yb + 600); ctx.clip()
    vulto(640, yb + 150, 0.56, "#6B5C48", "#2A1E2A", 0)
    vulto(810, yb + 160, 0.54, "#3F6E78", "#5A2E24", 0)
    ctx.restore()
    bote(ctx, 660, yb, 540, hexc("#8A6A5E"), lw=7)
    for j, (y, c) in enumerate(((yb + 135, "#2E4A74"), (yb + 250, "#223A60"), (yb + 390, "#182A4C"))):
        ctx.new_path(); ctx.move_to(-620, 2500)
        for i in range(0, 39):
            x = -620 + i * 60
            ctx.line_to(x, y + 18 * math.sin(i * 1.1 + t * 2.5 + j))
        ctx.line_to(1680, 2500); ctx.close_path(); _fill(ctx, hexc(c), 0)
        for i in range(0, 12):
            x = -500 + i * 180 + j * 70
            curva(ctx, (x, y + 14), (x + 24, y - 6), (x + 56, y - 6), (x + 80, y + 14), 8, hexc("#CFE0F5"), a=0.6)


def d_flash(ctx, st, t, pal, seed):
    k = st.get("k", 1.0)
    ret(ctx, -700, -1100, 1400, 2200, hexc(st.get("cor", "#FFF3C0")), a=cl(k))
    return {}


DESENHOS = {"nv_barril": d_barril, "nv_primeiro": d_primeiro, "nv_escotilha": d_escotilha, "nv_corrimao": d_corrimao, "nv_caderno": d_caderno,
            "nv_suporte": d_suporte, "nv_caixote": d_caixote, "nv_mesa_cabine": d_mesa_cabine, "nv_armario": d_armario, "nv_tabua": d_tabua, "nv_folha": d_folha,
            "nv_tinteiro": d_tinteiro, "nv_lampiao": d_lampiao, "nv_mao": d_mao, "nv_papel": d_papel, "nv_revistas": d_revistas, "nv_foto": d_foto,
            "nv_chapeu": d_chapeu, "nv_escreve": d_escreve, "nv_cachimbo": d_cachimbo, "nv_costas": d_costas, "nv_descendo": d_descendo, "nv_flash": d_flash}
BASE_SOMBRA = {"nv_barril": (0, 230), "nv_caixote": (0, 400), "nv_tabua": (0, 480), "nv_chapeu": (0, 200), "nv_costas": (0, 200),
               "nv_suporte": (0, 560), "nv_tinteiro": (0, 170), "nv_lampiao": (0, 190)}
CENARIOS = {"nv_conves": (fundo_conves, None), "nv_cabine": (fundo_cabine, None), "nv_porao": (fundo_porao, frente_porao),
            "nv_escritorio": (fundo_escritorio, None), "nv_mesa": (fundo_mesa, None), "nv_costado": (fundo_costado, None)}


def registra(B, C2, base_sombra):
    import misto_cen
    B.DESENHOS.update(DESENHOS)
    base_sombra.update(BASE_SOMBRA)
    for nome, (f, fr) in CENARIOS.items():
        d = dict(fundo=f, ancoras={})
        if fr:
            d["frente"] = fr
        C2.CENARIOS[nome] = d
        C2.ASSENTOS[nome] = set()
        C2.HALOS[nome] = []
        misto_cen.CENAS[nome] = (f, fr)
