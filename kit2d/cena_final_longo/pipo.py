"""Boneco da Pipo para a cena final dos longos. Mesmo desenho do canal (peças de kit2d/biblioteca.py), com articulação nova:
mãos por ponto (IK), rosto que vira, seda/laço/maria-chiquinha que chegam depois, buraco do grão arrancado, inchaço.
Origem de tudo = os pés (0,0), y para baixo. Espiga tem ~640 de altura; pipoca ~525."""
import math, os, sys
import cairo
KIT2D = os.environ.get("PIPO_KIT2D", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit2d"))
sys.path.insert(0, KIT2D)
import biblioteca as B
from estilo import hexc
INK = B.INK
PE_ESPIGA, PE_PIPOCA = 284.0, 206.0      # y local dos pés em cada forma

def mix(a, b, k): return tuple(x * (1 - k) + y * k for x, y in zip(a, b))

BASE = dict(forma="espiga", mao_l=(-158, 188), mao_r=(158, 188), fx=0.0, fy=0.0, olhar=(0, 0), lid=.16, pisca=0.0, sob_l=0.0, sob_r=.1,
            boca="reta", abre=0.0, pes=(0, 0, 0, 0), seda=0.0, seda_y=0.0, laco=0.0, chiq=(0, 0), incha=0.0, rubor=0.0, buraco=False, grao_mao=False, aponta=None)

def _braco(c, sh, mao, lado, cor, r, aponta=False, grao=False):
    L = 78.0; dx, dy = mao[0] - sh[0], mao[1] - sh[1]; d = math.hypot(dx, dy) or 1
    h = math.sqrt(max(0, L * L - d * d / 4)) if d < 2 * L else 0
    mx, my = (sh[0] + mao[0]) / 2, (sh[1] + mao[1]) / 2
    a = (mx - dy / d * h, my + dx / d * h); b = (mx + dy / d * h, my - dx / d * h)
    el = max((a, b), key=lambda p: lado * p[0] + .45 * p[1])
    B._m_tubo(c, [sh, (el[0], el[1]), mao], 28, cor)
    ang = math.atan2(mao[0] - el[0], -(mao[1] - el[1]))
    if grao:
        grao_milho(c, mao[0], mao[1] + 4, 26, 0)
    B._m_luva(c, mao[0], mao[1], r, ang, aponta=aponta)

def grao_milho(c, x, y, s, rot, cor=None):
    c.save(); c.translate(x, y); c.rotate(rot)
    p = lambda c: (c.move_to(-s * .62, -s * .5), c.curve_to(-s * .6, -s, s * .6, -s, s * .62, -s * .5), c.curve_to(s * .7, s * .2, s * .3, s * .9, 0, s * .95),
                   c.curve_to(-s * .3, s * .9, -s * .7, s * .2, -s * .62, -s * .5), c.close_path())
    B._m_shp(c, p, cor or B.M_YEL, B.M_YEL_D, (-s * .2, -s * .1), lw=max(2.5, s * .14))
    c.new_path(); B._m_ell(c, -s * .22, -s * .45, s * .16, s * .1); c.set_source_rgba(1, 1, .9, .9); c.fill(); c.restore()

def _rosto(c, p, ex, ey, erx, ery, pr, cor, boca_y, boch, boch_y):
    fx, fy = p["fx"], p["fy"]; ox, oy = fx * 46, fy * 26
    lid = max(p["lid"], p["pisca"])
    for sx in (-1, 1):
        lon = 1 - .22 * max(0, sx * fx)          # o olho do lado para onde ela vira fica mais fino
        B._m_olho(c, sx * ex * (1 - .16 * abs(fx)) + ox, ey + oy, erx * lon, ery, p["olhar"], lid, cor, pr)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sx, s in ((-1, p["sob_l"]), (1, p["sob_r"])):    # sobrancelha: + sobe, - fecha (esforço)
        x, y = sx * ex + ox, ey + oy - ery - 13 - 30 * max(0, s); rx = erx * .72
        ins, fo = (y + 16 * max(0, -s), y - 6 * max(0, -s))
        a, b = ((x - rx, fo), (x + rx, ins)) if sx < 0 else ((x - rx, ins), (x + rx, fo))
        c.new_path(); c.move_to(*a); c.curve_to(x - rx * .3, min(a[1], b[1]) - 13, x + rx * .3, min(a[1], b[1]) - 13, *b)
        c.set_line_width(7.5); c.set_source_rgb(*INK); c.stroke()
    for sx in (-1, 1):
        c.new_path(); B._m_ell(c, sx * boch + ox * .8, boch_y + oy, 26 + 9 * p["rubor"], 15 + 9 * p["rubor"]); c.set_source_rgba(*B.M_ROSA, .5 + .3 * p["rubor"]); c.fill()
    bx, by = ox * 1.05, boca_y + oy
    if p["boca"] == "abre":
        k = p["abre"]
        B._m_shp(c, lambda c: B._m_ell(c, bx, by, 9 + 17 * k, 5 + 29 * k), B.M_BOCA, lw=4.5)
        if k > .4:
            c.save(); c.new_path(); B._m_ell(c, bx, by, 9 + 17 * k, 5 + 29 * k); c.clip(); c.new_path(); B._m_ell(c, bx, by + 24 * k, 15 * k, 12 * k); c.set_source_rgb(*B.M_LINGUA); c.fill(); c.restore()
    elif p["boca"] == "aperta":                # boca espremida, tremendo
        c.new_path(); c.move_to(bx - 24, by + 3)
        for i in range(1, 7): c.line_to(bx - 24 + 8 * i, by + (4 if i % 2 else -4))
        c.set_line_width(6); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(*INK); c.stroke()
    elif p["boca"] == "torta":                 # meio sorriso seco: um canto só
        c.new_path(); c.move_to(bx - 25, by + 1); c.curve_to(bx - 6, by + 7, bx + 14, by + 5, bx + 27, by - 9)
        c.set_line_width(6); c.set_source_rgb(*INK); c.stroke()
    else:
        B._m_boca(c, p["boca"], bx, by, 1.1)

def boca_ponto(p):
    """Ponto da boca em coordenadas locais (origem nos pés)."""
    return (p["fx"] * 48, (-30 - PE_ESPIGA if p["forma"] == "espiga" else -26 - PE_PIPOCA) + p["fy"] * 26)

def espiga(c, p):
    c.save(); c.translate(0, -PE_ESPIGA)
    cor = mix(B.M_YEL, hexc("#F0762E"), .55 * p["rubor"]); cd = mix(B.M_YEL_D, hexc("#C94A1C"), .5 * p["rubor"]); cl = mix(B.M_YEL_L, hexc("#FF9A4A"), .5 * p["rubor"])
    E = B.M_ESC; q = 1 + p["incha"]
    c.save(); c.translate(0, B.M_BASE); c.scale(E, E)
    dl, dr, xl, xr = p["pes"]
    for sx, dy, dx in ((-1, dl, xl), (1, dr, xr)):
        c.save(); c.translate(sx * 36 + dx, -8 - dy); c.rotate(-.022 * dy * (1 if dx >= 0 else -1))
        B._m_shp(c, lambda c: B._m_ell(c, 0, 0, 32, 15), B.M_PE, B.M_PE_D, (-8, -5), lw=4.5 / E); c.restore()
    for i, a in enumerate((-1.0, -.5, 0, .5, 1.0)):       # seda: a ponta chega depois do corpo
        w = p["seda"] * (1 + .22 * ((i * 7) % 3 - 1)); v = p["seda_y"] * (1 + .15 * (i % 2))
        p0, p1, p2 = (a * 20, -340), (a * 60 + w * .45, -392 - (i % 2) * 14 + v * .4), (a * 95 + w, -392 - (i % 3) * 8 + v + abs(w) * .25)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for ww, cc in ((14, INK), (7, B.M_SEDA)):
            c.new_path(); c.move_to(*p0); c.curve_to(p0[0], p1[1], p1[0], p1[1] - 8, *p2); c.set_line_width(ww); c.set_source_rgb(*cc); c.stroke()
    body = lambda c: B._m_ell(c, 0, -180, 88 * q, 172)
    B._m_shp(c, body, cor, cd, (-26, -6), stroke=False)
    c.save(); c.new_path(); body(c); c.clip()
    for r_i, yy in enumerate(range(-150, 0, 30)):
        for k in range(-4, 5):
            xx = (k * 30 + (15 if r_i % 2 else 0) + p["fx"] * 10) * q
            fal = p["buraco"] and r_i == 2 and k == -1
            c.new_path(); B._m_rr(c, xx - 12 * q, yy - 12, 24 * q, 24, 8); c.set_source_rgb(*(mix(cd, INK, .75) if fal else cd)); c.fill()
            if not fal:
                c.new_path(); B._m_rr(c, xx - 10 * q, yy - 11, 20 * q, 20, 7); c.set_source_rgb(*cl); c.fill()
    c.restore()
    c.new_path(); body(c); c.set_line_width(5.5 / E); c.set_source_rgb(*INK); c.stroke()
    for sx in (-1, 1):
        def leaf(c, sx=sx):
            c.move_to(sx * 26, -10); c.curve_to(sx * 128 * q, -14, sx * 140 * q, -96, sx * 112 * q, -168)
            c.curve_to(sx * 92 * q, -110, sx * 66 * q, -56, sx * 26, -10); c.close_path()
        B._m_shp(c, leaf, B.M_VERDE, B.M_VERDE_D, (-sx * 16, 0), lw=5 / E)
        c.new_path(); c.move_to(sx * 42, -22); c.curve_to(sx * 86 * q, -36, sx * 102 * q, -80, sx * 102 * q, -116); c.set_line_width(4 / E + 1.2); c.set_source_rgb(*B.M_VERDE_D); c.stroke()
    c.restore()
    B._m_laco(c, -80 + p["fx"] * 12, -248, 1.3, -.4 + p["laco"])
    _rosto(c, p, 54, -128, 50, 62, 20, cor, -30, 100, -46)
    for n, sx in (("l", -1), ("r", 1)):
        _braco(c, (sx * 118 * (1 + .5 * p["incha"]), 52), p["mao_" + n], sx, cor, 30, p["aponta"] == n, p["grao_mao"] and n == "l")
    c.restore()

def pipoca(c, p):
    c.save(); c.translate(0, -PE_PIPOCA)
    lob = B._pipoca_lobos(); tr = []
    for sx, k in ((-1, 0), (1, 1)):          # maria-chiquinhas giram na base com atraso
        a = p["chiq"][k]; bx, by = sx * 128, -205
        for x, y, r in ((170, -230, 52), (205, -175, 42), (205, -270, 40)):
            x, y = sx * x - bx, y - by; tr.append((bx + x * math.cos(a) - y * math.sin(a), by + x * math.sin(a) + y * math.cos(a), r))
    todos = lob + tr
    dl, dr, xl, xr = p["pes"]
    for sx, dy, dx in ((-1, dl, xl), (1, dr, xr)):
        B._m_shp(c, lambda c: B._m_ell(c, sx * 58 + dx, 184 - dy, 48, 22), B.M_PE, B.M_PE_D, (-12, -8), lw=4.5)
    def uni(c, e=0.0):
        for x, y, r in todos: c.new_sub_path(); c.arc(x, y, r - e, 0, 2 * math.pi)
    c.new_path(); uni(c, -2.75); c.set_source_rgb(*INK); c.fill()
    c.save(); c.new_path(); uni(c, 2.75); c.clip(); c.set_source_rgb(*B.M_PIPOCA_D); c.paint()
    c.translate(-22, -16); c.new_path(); uni(c, 2.75); c.set_source_rgb(*B.M_PIPOCA); c.fill(); c.restore()
    for i, (x, y, r) in enumerate(todos):
        a = .6 + i; c.new_path(); c.arc(x, y, r * .62, a, a + .7); c.set_line_width(5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*B.M_PIPOCA_D); c.stroke()
    for x, y, r in todos:
        if r >= 60:
            c.save(); c.translate(x - r * .38, y - r * .5); c.rotate(-.6); c.new_path(); B._m_ell(c, 0, 0, r * .2, r * .1); c.restore(); c.set_source_rgb(1, 1, 1); c.fill()
    for sx, k in ((-1, 0), (1, 1)): B._m_laco(c, sx * 128, -215, .85, sx * .3 + p["chiq"][k] * .6)
    casca = lambda c: (c.move_to(-54, 160), c.curve_to(-20, 146, 20, 146, 54, 160), c.curve_to(48, 186, 30, 200, 0, 202), c.curve_to(-30, 200, -48, 186, -54, 160), c.close_path())
    B._m_shp(c, casca, B.M_YEL, B.M_YEL_D, (-12, -6), lw=4.5)
    for gx in (-26, 0, 26): c.new_path(); B._m_rr(c, gx - 9, 166, 18, 16, 6); c.set_source_rgb(*B.M_YEL_L); c.fill()
    _rosto(c, p, 46, -112, 42, 52, 17, B.M_PIPOCA, -26, 92, -40)
    for n, sx in (("l", -1), ("r", 1)): _braco(c, (sx * 172, 10), p["mao_" + n], sx, B.M_PIPOCA, 28, p["aponta"] == n)
    c.restore()

def desenha(c, x, y, s, p, sx=1.0, sy=1.0, rot=0.0, incl=0.0):
    """x,y = pés no mundo; s = escala; sx/sy = achatar e esticar; rot = giro nos pés; incl = arrasto do corpo (cisalha)."""
    p = {**BASE, **p}
    c.save(); c.translate(x, y); c.rotate(rot); c.transform(cairo.Matrix(1, 0, incl, 1, 0, 0)); c.scale(s * sx, s * sy)
    (espiga if p["forma"] == "espiga" else pipoca)(c, p); c.restore()

def coracao(c, x, y, r, sx=1, sy=1, rot=0, cor="#E8403A", cor_d="#B3242A", brilho=True):
    """O grão que estourou em forma de coração: lóbulos de pipoca vermelha e a casquinha amarela embaixo. (x,y) = ponta de baixo."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r / 60 * sx, r / 60 * sy)
    lob = [(-27, -72, 31), (27, -72, 31), (-46, -58, 19), (46, -58, 19), (0, -52, 32), (-24, -40, 23), (24, -40, 23), (0, -22, 21), (-11, -28, 19), (11, -28, 19)]
    def u(c, e):
        for a, b, q in lob: c.new_sub_path(); c.arc(a, b, q - e, 0, 2 * math.pi)
    c.new_path(); u(c, -4); c.set_source_rgb(*INK); c.fill()
    c.save(); c.new_path(); u(c, 1); c.clip(); c.set_source_rgb(*hexc(cor_d)); c.paint(); c.translate(-7, -6); c.new_path(); u(c, 1); c.set_source_rgb(*hexc(cor)); c.fill(); c.restore()
    if brilho:
        for a, b, q in lob[:2]: c.save(); c.translate(a - 10, b - 13); c.rotate(-.6); c.new_path(); B._m_ell(c, 0, 0, 9, 4.5); c.restore(); c.set_source_rgba(1, .92, .88, .95); c.fill()
    B._m_shp(c, lambda c: (c.move_to(-15, -12), c.curve_to(-6, -17, 6, -17, 15, -12), c.curve_to(12, -2, 6, 1, 0, 1), c.curve_to(-6, 1, -12, -2, -15, -12), c.close_path()), B.M_YEL, B.M_YEL_D, (-4, -2), lw=3.5)
    c.restore()

def flocos(c, x, y, r, rot, i=0):
    """Pipoquinha comum."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(r / 20, r / 20)
    lob = [(-9, -4, 10), (9, -6, 11), (1, 8, 11), (-2, -13, 8)] if i % 2 else [(-10, 3, 11), (9, 5, 10), (0, -9, 12)]
    c.new_path()
    for a, b, q in lob: c.new_sub_path(); c.arc(a, b, q + 3, 0, 7)
    c.set_source_rgb(*INK); c.fill(); c.new_path()
    for a, b, q in lob: c.new_sub_path(); c.arc(a, b, q, 0, 7)
    c.set_source_rgb(*B.M_PIPOCA_D); c.fill(); c.new_path()
    for a, b, q in lob: c.new_sub_path(); c.arc(a - 2, b - 2, q - 2.5, 0, 7)
    c.set_source_rgb(*B.M_PIPOCA); c.fill(); c.new_path(); c.arc(0, 1, 4, 0, 7); c.set_source_rgb(*B.M_YEL); c.fill(); c.restore()
