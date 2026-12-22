"""Render do short extra 2026-12-24_C (halo lunar). Uso: render.py stills t1 t2 ... | render.py full  -> frames em /tmp/la/s/frames"""
import sys, json; from cine import *
W, H, FPS = 1080, 1920, 30; HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(HERE + "/timing.json")); L = T["lines"]; w0 = lambda l, k: L[l]["words"][k][1]
B = [0] + [L[i]["start"] - .1 for i in (1, 3, 4, 5, 6)] + [L[7]["start"] + .07] + [round(T["total"] * FPS) / FPS]; N = round(B[-1] * FPS)
A_, B_, C_, FIMQ = w0(2, 0), w0(2, 2), w0(2, 4), L[3]["start"] - .1
MX, MY, R = 540, 660, 300
print("cortes", [round(b, 2) for b in B], N)
# ---------- texturas
CIR = np.clip(.65 * fbm(1700, 2300, 5, 7, 3, 1.0, 2.6, .6) + .5 * fbm(1700, 2300, 14, 5, 4, .7, 2.2) - .22, 0, 1)
CIR2 = fbm(1700, 2300, 4, 6, 9, 1, 1.8)
HL, HD = halo_layer(1500, R)
G_M = glow(520, 3.2, (.62, .74, 1.)); G_C = glow(150, 2.4, (1, .97, .9)); G_S = glow(12, 2.2)
def grad(stops, h=H, w=W):
    ys = np.linspace(0, 1, h, dtype=np.float32); o = np.stack([np.interp(ys, [s[0] for s in stops], [hexc(s[1])[k] for s in stops]) for k in range(3)], 1)
    return np.repeat(o[:, None], w, 1).astype(np.float32)
NOITE = grad([(0, "#050a1c"), (.35, "#0b1836"), (.62, "#1a2c55"), (.78, "#3a3f63"), (.86, "#6a5160")])
DIA = grad([(0, "#5f8fc4"), (.35, "#9db9d6"), (.6, "#f0cfae"), (.78, "#f7b27e"), (.9, "#ee9166")])
rs = np.random.default_rng(5); STARS = [(rs.random() * W, rs.random() * H * .7, rs.random()**3, rs.random() * 6) for _ in range(170)]
def ceu(t, mx=MX, my=MY, hs=1., z=1., ex=0., dark=.55):
    f = NOITE.copy(); dx = 26 * t
    c = aff(CIR, W, H, 1.0, 850 + dx * .5, 1100, border=cv2.BORDER_REFLECT); c2 = aff(CIR2, W, H, 1.1, 850 - dx * .3, 1100, border=cv2.BORDER_REFLECT)
    c = np.clip(c * (.45 + .8 * c2), 0, 1)
    for x, y, b, p in STARS:
        d = math.hypot(x - mx, y - my)
        if d > R * z * 1.15: paste(f, G_S, x - 12, y - 12, (.25 + .8 * b) * (.75 + .25 * math.sin(t * 2.2 + p)) * (1 - .8 * float(c[int(y), int(x)])), True)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d2 = np.sqrt((xx - mx)**2 + (yy - my)**2)
    lum = .10 + .62 * np.exp(-d2 / (430 * z)); f += (c * lum)[..., None] * np.array([.62, .72, .95], np.float32) * (.9 + ex)
    h = aff(HL, W, H, z, tx=mx - W / 2, ty=my - H / 2); dk = aff(HD, W, H, z, tx=mx - W / 2, ty=my - H / 2)
    f *= 1 - (dk * dark * min(1, hs))[..., None] * (.55 + .45 * np.exp(-d2 / (900 * z)))[..., None] if hs > 0 else 1
    f += h * ((.50 + .62 * c) * .62 * hs)[..., None]
    pul = 1 + .03 * math.sin(t * 1.7); paste(f, G_M, mx - 520, my - 520, .85 * pul, True); paste(f, G_C, mx - 150, my - 150, 1.25 * pul, True)
    cv2.circle(f, (int(mx * 16), int(my * 16)), int(23 * z**.5 * 16), (1.25, 1.22, 1.15), -1, cv2.LINE_AA, 4)
    return f
# ---------- laje
def predios(dia):
    l = Layer(W + 160, 700); c = l.c; r = np.random.default_rng(12)
    for camada, (y0, var, col) in enumerate([(250, 190, "#1a2544"), (340, 130, "#101a34")] if not dia else [(250, 190, "#b98a7e"), (340, 130, "#8d6a6c")]):
        x = -20
        while x < W + 160:
            w = r.integers(46, 110); y = y0 + r.random() * var; c.set_source_rgb(*map(float, hexc(col))); c.rectangle(x, y, w, 700); c.fill()
            if r.random() < .4: c.rectangle(x + w * .5, y - 26, 3, 28); c.fill()
            for wy in np.arange(y + 14, 640, 22):
                for wx in np.arange(x + 9, x + w - 12, 17):
                    if r.random() < (.17 if not dia else .5):
                        c.set_source_rgba(*((1, .78, .42, .35 + .5 * r.random()) if not dia else (.35, .24, .28, .35))); c.rectangle(wx, wy, 7, 10); c.fill()
            x += w + r.integers(-4, 14)
    return l.arr()
PN, PD = predios(False), predios(True)
def laje(dia):
    """mureta + caixa d'água + varal; mundo 1240x760, topo da mureta em y=330"""
    w, h = W + 160, 760; l = Layer(w, h); c = l.c; q = (lambda a, b: tuple(map(float, hexc(b if dia else a))))
    c.set_source_rgb(*q("#0d1427", "#7b6460"))                      # base da caixa d'água
    c.rectangle(930, 250, 250, 130); c.fill()
    g = cairo.LinearGradient(945, 0, 1165, 0); g.add_color_stop_rgb(0, *q("#16305c", "#3f78b5")); g.add_color_stop_rgb(.35, *q("#2c5592", "#6ea6da")); g.add_color_stop_rgb(1, *q("#0b1a36", "#27507f"))
    c.move_to(950, 90); c.line_to(1160, 90); c.line_to(1142, 252); c.line_to(968, 252); c.close_path(); c.set_source(g); c.fill()
    c.save(); c.translate(1055, 90); c.scale(1, .17); c.arc(0, 0, 112, 0, 7); c.restore(); c.set_source_rgb(*q("#3d69a8", "#8fc0ea")); c.fill()
    for y in (140, 190): c.move_to(958 + (y - 90) * .1, y); c.line_to(1152 - (y - 90) * .1, y); c.set_line_width(3); c.set_source_rgba(0, 0, 0, .22); c.stroke()
    g = cairo.LinearGradient(0, 330, 0, 600); g.add_color_stop_rgb(0, *q("#2b3654", "#c99a82")); g.add_color_stop_rgb(1, *q("#0c1226", "#7e5d5a")); c.rectangle(0, 330, w, 430); c.set_source(g); c.fill()
    c.rectangle(0, 318, w, 22); c.set_source_rgb(*q("#5a6a94", "#f3cfae")); c.fill(); c.rectangle(0, 340, w, 7); c.set_source_rgba(0, 0, 0, .35); c.fill()
    r = np.random.default_rng(3)
    for y in range(386, 600, 44):
        c.move_to(0, y); c.line_to(w, y); c.set_line_width(2); c.set_source_rgba(0, 0, 0, .16); c.stroke()
        for x in range(int(r.integers(0, 90)), w, 104): c.move_to(x, y); c.line_to(x, y + 44); c.stroke()
    c.rectangle(0, 600, w, 200); g = cairo.LinearGradient(0, 600, 0, 760); g.add_color_stop_rgb(0, *q("#1a2340", "#a87f70")); g.add_color_stop_rgb(1, *q("#080c1b", "#6d504e")); c.set_source(g); c.fill()
    c.rectangle(0, 596, w, 9); c.set_source_rgba(0, 0, 0, .3); c.fill()
    a = l.arr(); n = fbm(w, h, 60, 3, 8)[..., None]; a[..., :3] *= .86 + .28 * n; return a
LN, LD_ = laje(False), laje(True)
def mulher(t, braco=0., guarda=0., dia=False, mao=0.):
    """De costas. Origem = pés em (300, 900). braco 0..1 = aponta para o céu com o braço direito. guarda 0..1 = guarda-chuva aberto."""
    l = Layer(700, 960); c = l.c; q = lambda a, b: tuple(map(float, hexc(b if dia else a))); s = math.sin
    resp = s(t * 1.9) * 2.2; vento = s(t * 1.3) * 5 + s(t * 2.9) * 2; ox, oy = 300, 900; c.translate(ox, oy)
    pele, cab, casaco, saia = q("#4a3542", "#b77a5b"), q("#0c0a16", "#2a1a1a"), q("#5b2f49", "#c4574f"), q("#1a2140", "#3f4f7c")
    c.save(); c.scale(1, .16); c.arc(0, 0, 130, 0, 7); c.restore(); c.set_source_rgba(0, 0, 0, .42); c.fill()      # sombra de contato
    for x in (-34, 34):
        c.rectangle(x - 15, -96, 30, 90); c.set_source_rgb(*pele); c.fill(); path(c, [(x - 24, -10), (x - 16, -24), (x + 16, -24), (x + 24, -10), (x + 20, 2), (x - 20, 2)]); c.set_source_rgb(*q("#0a0c18", "#4a3030")); c.fill()
    path(c, [(-62, -330), (62, -330), (86, -210), (98 + vento, -84), (40 + vento, -74), (-40 + vento, -74), (-96 + vento, -84), (-84, -210)]); c.set_source_rgb(*saia); c.fill()
    for k in (-40, -8, 26, 58): c.move_to(k * .7, -300); c.curve_to(k, -220, k * 1.2 + vento, -150, k * 1.25 + vento, -82); c.set_line_width(3); c.set_source_rgba(0, 0, 0, .22); c.stroke()
    y = -resp
    def membro(pts, w0_, w1_, col):
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgb(*col)
        (x0, y0), (x1, y1), (x2, y2) = pts
        for a, b, u0, u1 in ((pts[0], pts[1], w0_, (w0_ + w1_) / 2), (pts[1], pts[2], (w0_ + w1_) / 2, w1_)):
            for k in range(15): u = k / 14; c.arc(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, (u0 + (u1 - u0) * u) / 2, 0, 7); c.fill()
    # tronco: casaco
    path(c, [(-30, -612 + y), (30, -612 + y), (78, -590 + y), (92, -540 + y), (80, -420 + y), (90, -300 + y * .4), (96 + vento * .5, -238), (0, -228), (-96 + vento * .5, -238), (-90, -300 + y * .4), (-80, -420 + y), (-92, -540 + y), (-78, -590 + y)])
    g = cairo.LinearGradient(0, -610, 0, -230); g.add_color_stop_rgb(0, *[min(1, v * 1.35) for v in casaco]); g.add_color_stop_rgb(1, *[v * .7 for v in casaco]); c.set_source(g); c.fill()
    c.move_to(0, -590 + y); c.curve_to(4, -480, -3, -360, 2, -236); c.set_line_width(3); c.set_source_rgba(0, 0, 0, .2); c.stroke()
    # braço esquerdo (parado, ou segurando o cabo do guarda-chuva)
    if guarda > 0:
        ex, ey, mx, my = -124, -440 + y, -84, -590 + y
        c.move_to(-70, -900 + y + 30); c.line_to(-85, -550 + y); c.set_line_width(7); c.set_source_rgb(*q("#222", "#3b2a2a")); c.stroke()
        membro([(-74, -560 + y), (ex, ey), (mx, my)], 46, 30, casaco); c.arc(mx, my, 17, 0, 7); c.set_source_rgb(*pele); c.fill()
    else:
        membro([(-74, -558 + y), (-104, -440 + y), (-92 + vento * .3, -330 + y)], 46, 32, casaco); c.arc(-91 + vento * .3, -312 + y, 15, 0, 7); c.set_source_rgb(*pele); c.fill()
    # braço direito: aponta (cotovelo e pulso articulados) ou mão estendida pedindo gota
    if mao > 0: e, m = (mix(104, 128, mao), mix(-440, -470, mao) + y), (mix(94, 214, mao), mix(-330, -520, mao) + y)
    else: e, m = (mix(104, 142, braco), mix(-440, -640, braco) + y), (mix(94, 176, braco), mix(-330, -774, braco) + y)
    membro([(74, -558 + y), e, m], 46, 30, casaco); c.arc(*m, 16, 0, 7); c.set_source_rgb(*pele); c.fill()
    if braco > .5:
        a = math.atan2(m[1] - e[1], m[0] - e[0]); c.move_to(*m); c.line_to(m[0] + 40 * math.cos(a), m[1] + 40 * math.sin(a)); c.set_line_width(9); c.stroke()
    if mao > .5: c.save(); c.translate(m[0] + 18, m[1] - 3); c.rotate(-.15); c.scale(1, .42); c.arc(0, 0, 24, 0, 7); c.restore(); c.fill()
    # pescoço, cabeça, cabelo preso
    c.rectangle(-17, -650 + y, 34, 50); c.set_source_rgb(*pele); c.fill(); path(c, [(-42, -632 + y), (0, -616 + y), (42, -632 + y), (56, -596 + y), (0, -582 + y), (-56, -596 + y)]); c.set_source_rgb(*[min(1, v * 1.15) for v in casaco]); c.fill()
    inc = -.05 - .03 * s(t * .7); c.save(); c.translate(0, -640 + y); c.rotate(inc)
    path(c, [(-50, -62), (-40, -108), (0, -128), (40, -108), (50, -62), (38, -18), (0, -2), (-38, -18)]); c.set_source_rgb(*cab); c.fill()
    for x in (-51, 51): c.arc(x, -52, 11, 0, 7); c.set_source_rgb(*pele); c.fill()
    path(c, [(-30, -128), (-12, -168), (24, -164), (36, -130), (18, -104), (-16, -104)]); c.set_source_rgb(*[min(1, v * 1.8 + .02) for v in cab]); c.fill()
    for k in (0, 3): c.move_to(-34 + 22 * k, -20); c.curve_to(-36 + 22 * k, 6, -30 + 22 * k + vento, 18, -26 + 22 * k + vento * 1.6, 30 + 4 * k); c.set_line_width(3); c.set_source_rgb(*cab); c.stroke()
    c.restore()
    if guarda > 0:      # copa do guarda-chuva por cima da cabeça
        gx, gy, rr = -70, -770 + y, 210 * (.25 + .75 * guarda); hh = 120 * (1.5 - .5 * guarda)
        c.save(); c.translate(gx, gy); c.rotate(-.07 + .012 * s(t * 1.6)); c.move_to(-rr, 0); c.curve_to(-rr * .9, -hh * 1.15, rr * .9, -hh * 1.15, rr, 0)
        for k in range(6): x1 = rr - (k + 1) * rr / 3; c.curve_to(x1 + rr / 4.4, -20, x1 + rr / 9, -20, x1, 0)
        g = cairo.RadialGradient(-60, -90, 10, 0, 0, 260); g.add_color_stop_rgb(0, *q("#335", "#5a7fc0")); g.add_color_stop_rgb(1, *q("#112", "#263c70")); c.set_source(g); c.fill()
        for k in (-2, -1, 0, 1, 2): c.move_to(0, -hh * .87); c.curve_to(k * rr * .2, -hh * .8, k * rr * .33, -hh * .4, k * rr / 3, 0); c.set_line_width(2); c.set_source_rgba(0, 0, 0, .25); c.stroke()
        c.move_to(0, -hh * .86); c.line_to(0, -hh * .86 - 20); c.set_line_width(6); c.stroke(); c.restore()
    a = l.arr(); al = a[..., 3]                                       # luz de contorno (Lua ou Sol) pelo gradiente do alfa
    up = np.clip(al - np.roll(np.roll(al, 5, 0), -2, 1), 0, 1); a[..., :3] += cv2.GaussianBlur(up, (0, 0), 1.2)[..., None] * al[..., None] * np.array([.62, .75, 1.] if not dia else [1., .82, .55], np.float32) * .85
    return a
PIPO = pipo_sprite(118); PIPO_P = pipo_sprite(118, pisca=True); GA = glow(70, 2., (1, .86, .5))
def pipo(f, x, y, t, aro=1., dia=False, pul=0.):
    """Sentada na mureta (pés em x, y), aro de luz sobre a cabeça."""
    sq = 1 + .018 * math.sin(t * 2.3) - .05 * pul; s = cv2.resize(PIPO_P if pul > .15 else PIPO, (round(PIPO.shape[1] * (2 - sq)), round(PIPO.shape[0] * sq)), interpolation=cv2.INTER_AREA)
    sh = Layer(150, 30); sh.c.save(); sh.c.translate(75, 15); sh.c.scale(1, .16); sh.c.arc(0, 0, 58, 0, 7); sh.c.restore(); sh.c.set_source_rgba(0, 0, 0, .5); sh.c.fill(); paste(f, sh.arr(), x - 75, y - 14)
    s = s.copy(); s[..., :3] *= np.array([.62, .68, .92] if not dia else [1, .93, .86], np.float32); y = y - pul * 26; paste(f, s, x - s.shape[1] / 2, y - s.shape[0] + 3)
    if pul > 0:                                                        # estouro da assinatura: grãos de luz
        for k in range(9): a = k * .7 + .3; r = 60 + 70 * (1 - pul) ; paste(f, G_S, x + r * math.cos(a) - 12, y - 60 + r * .8 * math.sin(a) - 12, 1.6 * pul, True)
    if aro > 0:
        l = Layer(160, 70); l.c.translate(80, 35); l.c.save(); l.c.scale(1, .3); l.c.arc(0, 0, 44, 0, 7); l.c.restore(); l.c.set_line_width(5); l.c.set_source_rgba(1, .9, .62, 1); l.c.stroke()
        yy = y - s.shape[0] - 14 + 3 * math.sin(t * 2.3 + .6); paste(f, cv2.GaussianBlur(l.arr(), (0, 0), 7) * 1.6, x - 80, yy - 35, aro, True); paste(f, l.arr(), x - 80, yy - 35, aro)
def cena_laje(t, dia=False, z=1., foco=(540, 1000), **k):
    """Quadro da laje em mundo WxH; câmera (zoom z em volta do foco) aplicada por camada (paralaxe)."""
    P = lambda x, y, p=1.: (W / 2 + (x - foco[0]) * (1 + (z - 1) * p) + (foco[0] - W / 2), foco[1] + (y - foco[1]) * (1 + (z - 1) * p))
    if dia:
        f = DIA.copy(); c = aff(CIR, W, H, 1., 850 + 14 * t, 1100, border=cv2.BORDER_REFLECT); f += (c * .22)[..., None] * np.array([1, .9, .8], np.float32); paste(f, glow(620, 2.4, (1, .72, .4)), 250 - 620, 1270 - 620, .5, True)
    else: mx, my = P(MX, MY, .25); f = ceu(t, mx, my, k.get("hs", 1.), 1 + (z - 1) * .5)
    def cam(a, x, y, p):
        s = 1 + (z - 1) * p; X, Y = P(x, y, p); h, w = a.shape[:2]; M = np.float32([[s, 0, X], [0, s, Y]]); return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR)
    over(f, cam(PD if dia else PN, -80, 1080, .55)); hz = np.exp(-((np.arange(H) - 1500) / 170)**2).astype(np.float32)[:, None, None]; f += hz * np.array([.16, .13, .16] if not dia else [.25, .15, .08], np.float32)
    over(f, cam(LD_ if dia else LN, -80, 1190, 1.))
    px, py = P(735, 1511); pipo(f, px, py, t, k.get("aro", 1.), dia, k.get("pul", 0.))
    m = mulher(t, k.get("braco", 0.), k.get("guarda", 0.), dia, k.get("mao", 0.)); s = .80 * (1 + (z - 1) * 1.1); X, Y = P(345, 1892, 1.1)
    M = np.float32([[s, 0, X - 300 * s], [0, s, Y - 900 * s]]); over(f, cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_AREA)); return f
def titulo(f, a, l1="LUA COM ANEL", l2="= CHUVA AMANHÃ?"):
    put_text(f, l1, BLACK, 78, 64, 150, a, "lm", col=(255, 255, 255)); put_text(f, l2, BLACK, 58, 64, 232, a, "lm", col=(255, 214, 90))
# ---------- quiz
OPC = [("A", "POEIRA", A_), ("B", "GELO", B_), ("C", "REFLEXO DO MAR", C_)]
def icone(c, k, t):
    if k == 0:
        r = np.random.default_rng(4)
        for i in range(34): a = r.random() * 6.28 + t * .6; d = 36 * r.random()**.5; c.arc(d * math.cos(a), d * .8 * math.sin(a), 1.5 + 3 * r.random(), 0, 7); c.set_source_rgba(.95, .8, .55, .5 + .5 * r.random()); c.fill()
    elif k == 1: crystal(c, 0, 0, 36, .3, .7 + t * .5, .4 + t * .7, .2, 1.2)
    else:
        for i in range(4): c.move_to(-40, -20 + 15 * i); [c.line_to(x, -20 + 15 * i + 5 * math.sin(x * .14 + t * 3 + i)) for x in range(-38, 41, 4)]; c.set_line_width(4.5); c.set_source_rgba(.5, .8, 1, .95 - .15 * i); c.stroke()
def quiz(t):
    u = eio((t - B[1]) / 1.2); f = ceu(t, MX, mix(MY, 560, u), 1., mix(1.12, 1.0, u)); f *= .9
    put_text(f, "O ANEL É FEITO DE QUÊ?", BLACK, 54, 540, 150, ss(t, B[1] + .1, B[1] + .45), track=0)
    l = Layer(W, H); c = l.c
    c0 = L[2]["start"] + L[2]["dur"]                                   # contagem: o próprio anel se apaga
    if t > c0:
        q = cl((t - c0) / (FIMQ - c0)); c.arc(MX, 560, R * 1.03, -math.pi / 2 + 2 * math.pi * q, 1.5 * math.pi); c.set_line_width(14); c.set_source_rgba(1, .84, .35, .95); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    tx = []
    for k, (ltr, nome, em) in enumerate(OPC):
        a = ss(t, em - .12, em + .18)
        if a <= 0: continue
        x0, y0 = 150 - 60 * (1 - eob((t - em + .12) / .45)), 985 + k * 134; hh = 112
        on = 1.; cg = (.05, .08, .17, .82 * a)
        r_ = hh / 2; c.new_path(); c.arc(x0 + r_, y0 + r_, r_, math.pi / 2, 1.5 * math.pi); c.arc(x0 + 780 - r_, y0 + r_, r_, -math.pi / 2, math.pi / 2); c.close_path()
        c.set_source_rgba(*cg); c.fill_preserve(); c.set_line_width(3); c.set_source_rgba(.65, .78, 1, .55 * a); c.stroke()
        c.arc(x0 + r_, y0 + r_, 42, 0, 7); c.set_source_rgba(1, .84, .35, a); c.fill(); c.save(); c.translate(x0 + 712, y0 + r_); icone(c, k, t); c.restore(); tx.append((ltr, nome, x0, y0 + r_, a))
    g = l.arr(); f += cv2.GaussianBlur(g[..., :3], (0, 0), 9) * .25; over(f, g)
    for ltr, nome, x0, y, a in tx: put_text(f, ltr, BLACK, 54, x0 + 56, y - 2, a, col=(20, 16, 40), shadow=0); put_text(f, nome, BLACK, 42, x0 + 122, y - 2, a, "lm")
    return f
# ---------- cristais
MAR = cloud(1500, 700, [(x, 330 + 60 * math.sin(x * .013) + rs.random() * 60, 95 + 70 * rs.random(), rs.random() * 60) for x in range(-60, 1600, 60)] + [(x, 520 + 40 * rs.random(), 150, 120) for x in range(-40, 1600, 110)] + [(x, 660, 160, 200) for x in range(0, 1600, 110)], (-.1, -.9), 21, (.62, .73, .98), (.07, .11, .24))
_c = lambda x, y, z: dict(x=x, y=y, z=z, r=rs.random(4) * 6.28, v=rs.random(3) * .9 + .25, th=.18 + .6 * rs.random()**2)
CR = [_c(rs.random(), rs.random(), .16 + .13 * rs.random()) for _ in range(26)] + [_c(x, y, z) for x, y, z in      # os grandes em vagas próprias: nenhum passa por dentro do outro
    [(.06, .05, .62), (.93, .16, .5), (.10, .33, .45), (.90, .42, .78), (.07, .60, .85), (.94, .70, .48), (.12, .84, .5), (.88, .93, .66), (.50, .93, .55), (.47, .08, .42)]]
def cristais(t):
    tt = t - B[2]; f = NOITE.copy() * .9; c0 = aff(CIR2, W, H, 1.1, 850 + 20 * t, 900, border=cv2.BORDER_REFLECT); f += (c0 * .10)[..., None] * np.array([.6, .75, 1.], np.float32)
    f *= .7 + .5 * vss(np.arange(H, dtype=np.float32), 1900, 200)[:, None, None]; mx, my = 800, 330; paste(f, G_M, mx - 520, my - 520, 1.1, True); paste(f, G_C, mx - 150, my - 150, 1.1, True); cv2.circle(f, (mx, my), 26, (1.25, 1.22, 1.15), -1, cv2.LINE_AA)
    over(f, aff(MAR, W, H, 1.0, 700 + 16 * tt, 350, ty=720 + 60 * (1 - eio(tt / 1.5)))); sub = 1 - eio(tt / 1.6)
    lay = [(Layer(W, H), b) for b in (7, 0, 0)]
    for k in CR:
        z = k["z"]; big = z > .3; x = k["x"] * W + 9 * tt; y = (k["y"] * (H + 300) + tt * (70 if big else 25 + 60 * z) + sub * (900 if big else 1500 * z)) % (H + 300) - 150; r = 12 + 92 * z * z
        if big and abs(x - 540) < 200 and abs(y - 800) < 330: continue      # nada por cima do cristal principal
        i = 0 if z < .3 else 1 if z < .72 else 2; crystal(lay[i][0].c, x, y, r, k["th"], k["r"][0] + k["v"][0] * tt, k["r"][1] + k["v"][1] * tt, k["r"][2] + k["v"][2] * .4 * tt, .7 + .6 * z)
    e = eob((tt - .15) / .9); crystal(lay[2][0].c, 540, 800 + 10 * math.sin(tt * 1.5), 205 * e, .34, .95 + .32 * tt, .5 + .5 * tt, .12 * tt, 1.35)
    for l, b in lay:
        a = l.arr(); a = cv2.GaussianBlur(a, (0, 0), b) if b else a; over(f, a); f += cv2.GaussianBlur(cv2.resize(a[..., :3], (W // 4, H // 4)), (0, 0), 7).repeat(4, 0).repeat(4, 1)[:H, :W] * .35
    a = ss(tt, .05, .35); put_text(f, "B", BLACK, 60, 120, 168, a, col=(255, 214, 90)); put_text(f, "É GELO", BLACK, 84, 170, 165, a, "lm")
    te = w0(3, 7) - B[2]; km = 5 * eio((tt - te + .3) / 1.0); a = ss(tt, te - .3, te)
    put_text(f, "+ de 5 km de altura", WIDE6, 50, 540, 1210, a, col=(200, 225, 255)); return f
# ---------- desvio de 22 graus (prisma de 60°, n = 1,31, desvio mínimo)
NG = 1.31; INC = math.asin(NG * .5); DEV = 2 * INC - math.pi / 3
ART = cv2.cvtColor(cv2.imread("/tmp/la/art/cena_halo_1920x1080.png"), cv2.COLOR_BGR2RGB).astype(np.float32) / 255 if os.path.exists("/tmp/la/art/cena_halo_1920x1080.png") else None
T_G = L[4]["start"] + L[4]["dur"] - .15; T_ART = T_G + .5
def desvio(t):
    tt = t - B[3]
    if t >= T_ART: return arte(t)
    f = NOITE.copy() * .62; c0 = aff(CIR2, W, H, 1.1, 850 + 20 * t, 900, border=cv2.BORDER_REFLECT); f += (c0 * .08)[..., None] * np.array([.6, .75, 1.], np.float32)
    cx, cy, r = 500, 690, 300 * (1 + .03 * eio(tt / 2.4)); l = Layer(W, H); c = l.c; G = math.radians(34)          # diagrama girado: a luz vem do alto
    rot = lambda p: (cx + (p[0] - cx) * math.cos(G) - (p[1] - cy) * math.sin(G), cy + (p[0] - cx) * math.sin(G) + (p[1] - cy) * math.cos(G))
    V = [rot((cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k)))) for k in range(6)]; esp = 46
    for k in range(6):                                                 # espessura do cristal
        a, b = V[k], V[(k + 1) % 6]; c.move_to(*a); c.line_to(*b); c.line_to(b[0] + esp, b[1] + esp); c.line_to(a[0] + esp, a[1] + esp); c.close_path(); c.set_source_rgba(.5, .7, 1, .10); c.fill_preserve(); c.set_line_width(2.5); c.set_source_rgba(.75, .88, 1, .38); c.stroke()
    c.move_to(*V[0]); [c.line_to(*v) for v in V[1:]]; c.close_path(); g = cairo.LinearGradient(cx - r, cy - r, cx + r, cy + r); g.add_color_stop_rgba(0, .8, .92, 1, .50); g.add_color_stop_rgba(.45, .4, .62, .95, .16); g.add_color_stop_rgba(1, .7, .88, 1, .30); c.set_source(g); c.fill_preserve(); c.set_line_width(7); c.set_source_rgba(.88, .96, 1, .95); c.stroke()
    # faces de entrada e de saída formam 60°. No desvio mínimo o raio interno é paralelo à base
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); pin, pout = mid(V[3], V[4]), mid(V[5], V[0]); d = DEV / 2
    e0 = (pin[0] - 620 * math.cos(G - d), pin[1] - 620 * math.sin(G - d))
    u1, u2, u3 = eio((tt - .05) / .45), eio((tt - .42) / .3), eio((tt - .65) / .5); rl = Layer(W, H); q = rl.c; q.set_line_cap(cairo.LINE_CAP_ROUND)
    def seg(a, b, u, w, col): q.move_to(*a); q.line_to(mix(a[0], b[0], u), mix(a[1], b[1], u)); q.set_line_width(w); q.set_source_rgba(*col); q.stroke()
    if u1 > 0: seg(e0, pin, u1, 14, (1, .97, .86, 1))
    if u2 > 0: seg(pin, pout, u2, 14, (1, .97, .9, .95))
    if u3 > 0:
        for k, col in ((.03, (.45, .65, 1, .95)), (0, (1, 1, .9, 1)), (-.03, (1, .45, .3, .95))):       # o vermelho desvia menos
            a = G + d + k; seg(pout, (pout[0] + 700 * math.cos(a), pout[1] + 700 * math.sin(a)), u3, 9, col)
        c.set_dash([18, 16]); c.move_to(*pout); c.line_to(pout[0] + 420 * u3 * math.cos(G - d), pout[1] + 420 * u3 * math.sin(G - d)); c.set_line_width(5); c.set_source_rgba(1, 1, 1, .6); c.stroke(); c.set_dash([])
    ua = eio((tt - .95) / .55)
    if ua > 0: c.arc(*pout, 250, G - d, G - d + 2 * d * ua); c.set_line_width(8); c.set_source_rgba(1, .84, .35, 1); c.stroke()
    over(f, l.arr()); ra = rl.arr(); f += cv2.GaussianBlur(ra[..., :3], (0, 0), 16) * 1.1; over(f, ra)
    put_text(f, "%d°" % round(22 * ua), BLACK, 150, 880, 1210, ss(tt, .9, 1.05), col=(255, 214, 90)); put_text(f, "luz da Lua", ARCH6, 42, 60, 470, ss(tt, .3, .6), "lm", col=(230, 236, 255)); put_text(f, "cristal de gelo", ARCH6, 42, 400, 1120, ss(tt, .3, .6), col=(200, 225, 255))
    v = ss(t, T_G, T_ART)                                              # milhões de cristais: o anel nasce e casa com o anel da arte
    if v > 0: f = f * (1 - v) + ceu(t, 540, 760, 1.3, mix(.5, .857, eio((t - T_G) / .5))) * v
    return f
def arte(t):
    """Quadro da camiseta HALO: o anel do céu casa com o anel da arte (centro ~ (1200*1.2, 191*... )."""
    u = (t - T_ART) / max(.1, B[4] - T_ART); s = mix(1.16, 1.21, u); f = aff(ART, W, H, s, 960, 468, ty=760 - H / 2, border=cv2.BORDER_REPLICATE, inter=cv2.INTER_CUBIC); fl = 1 - ss(u, 0, .28)
    return f * .95 + fl * .22
# ---------- frente fria
CB = cloud(1500, 1500, [(750 + 360 * (rs.random() - .5) * (1 + .5 * abs(y - 700) / 500), y, 95 + 75 * rs.random(), rs.random() * 130) for y in np.linspace(330, 1090, 60)] + [(330 + 900 * rs.random(), 300 + 70 * rs.random(), 80 + 40 * rs.random(), 60 * rs.random()) for _ in range(22)] + [(400 + 800 * rs.random(), 1120 + 40 * rs.random(), 100, 150 * rs.random()) for _ in range(26)], (-.8, -.5), 31, (.80, .86, 1.), (.05, .07, .15), .6)
VEU = np.clip(fbm(2400, 520, 4, 7, 41, .8, 3.2, .62) * 1.5 - .45, 0, 1) * vss(np.arange(520, dtype=np.float32), 0, 150)[:, None] * vss(np.arange(520, dtype=np.float32), 520, 330)[:, None]
def frente(t):
    tt = t - B[4]; D_ = B[5] - B[4]; u = tt / D_; f = grad([(0, "#071026"), (.5, "#14264c"), (.8, "#38436b"), (.86, "#4a4a68")]) if not hasattr(frente, "g") else frente.g.copy()
    if not hasattr(frente, "g"): frente.g = f.copy()
    for x, y, b, p in STARS: paste(f, G_S, x - 12, y - 12, .35 * b, True)
    mx, my = 270, 470; ve = ss(tt, .0, 1.4); hz = .42; paste(f, G_M, mx - 520, my - 520, .8, True)
    h = aff(HL, W, H, hz, tx=mx - W / 2, ty=my - H / 2); f += h * (.62 * ve); paste(f, G_C, mx - 150, my - 150, 1., True); cv2.circle(f, (mx, my), 15, (1.25, 1.22, 1.15), -1, cv2.LINE_AA)
    va = aff(VEU, W, H, 1., 1360 - 420 + 240 * u, 260, ty=460 - H / 2, border=cv2.BORDER_CONSTANT); xs = np.arange(W, dtype=np.float32); mask = vss(xs, mix(620, -500, eio(tt / 1.8)), mix(1150, 120, eio(tt / 1.8)))[None]
    a = (va * mask * .62)[..., None]; f = f * (1 - a) + a * np.array([.74, .82, 1.], np.float32)
    cbx = mix(1240, 930, eio(u * .9 + .1 * u)); fl = max(0, math.sin((tt - 2.05) * 26)) * (2.05 < tt < 2.3) * .9 + (2.42 < tt < 2.5) * .7
    rain = Layer(W, H); c = rain.c; r = np.random.default_rng(8)
    for _ in range(230): x = cbx - 330 + 760 * r.random(); y = 1130 + ((r.random() * 470 + tt * 900) % 470); c.move_to(x, y); c.line_to(x - 9, y + 36)
    c.set_line_width(2); c.set_source_rgba(.7, .8, 1, .42); c.stroke(); over(f, rain.arr())
    cb = aff(CB, W, H, .82, 750, 700, tx=cbx - W / 2, ty=770 - H / 2); cb = cb.copy(); cb[..., :3] *= 1 + .32 * fl; over(f, cb); f += fl * np.array([.05, .06, .1], np.float32)
    l = Layer(W, H); c = l.c                                            # chão, morros, casa e a mulher pequena
    path(c, [(-50, 1630), (140, 1590), (360, 1608), (600, 1570), (860, 1600), (1140, 1576), (1140, 2000), (-50, 2000)]); c.set_source_rgb(.055, .085, .15); c.fill()
    path(c, [(-50, 1690), (240, 1656), (520, 1680), (800, 1660), (1140, 1690), (1140, 2000), (-50, 2000)]); c.set_source_rgb(.03, .045, .085); c.fill()
    c.rectangle(190, 1590, 150, 82); c.set_source_rgb(.10, .13, .22); c.fill(); c.move_to(176, 1594); c.line_to(265, 1540); c.line_to(354, 1594); c.close_path(); c.set_source_rgb(.17, .13, .19); c.fill(); c.rectangle(228, 1614, 34, 30); c.set_source_rgb(1, .78, .4); c.fill(); over(f, l.arr()); paste(f, glow(90, 2., (.9, .6, .25)), 245 - 90, 1629 - 90, .5, True)
    a1, a2 = ss(tt, .5, .8), ss(tt, w0(5, 9) - B[4] - .1, w0(5, 9) - B[4] + .2)
    put_text(f, "NUVEM DE GELO", BLACK, 46, 300, 215, a1, col=(210, 230, 255)); put_text(f, "chega antes", PLAY_I, 44, 300, 272, a1, col=(235, 240, 255))
    if a2 > 0: put_text(f, "FRENTE FRIA", BLACK, 46, 790, 330, a2, col=(255, 214, 90))
    l = Layer(W, H); c = l.c; ar = eio((tt - w0(5, 9) + B[4]) / .7)
    if ar > 0: x0, x1 = 1000, mix(1000, 640, ar); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x0, 392); c.line_to(x1, 392); c.move_to(x1 + 26, 370); c.line_to(x1, 392); c.line_to(x1 + 26, 414); c.set_line_width(8); c.set_source_rgba(1, .84, .35, 1); c.stroke(); over(f, l.arr())
    return f
def seco(t):
    tt = t - B[5]; g = 1.; return_ = cena_laje(t, True, mix(1.10, 1.17, eio(tt / 2.7)), (470, 1430), guarda=eob((tt + .3) / .7, 1.) * 1., mao=eio((tt - .5) / .7), aro=0.)
    put_text(return_, "NO DIA SEGUINTE", BLACK, 50, 540, 160, ss(tt, .05, .3)); put_text(return_, "nem uma gota", PLAY_I, 72, 540, 246, ss(t, w0(6, 5) - .1, w0(6, 5) + .2), col=(255, 250, 235)); return return_
Z0 = 1.10
def frame(i):
    t = i / FPS
    if t < B[1]:   f = cena_laje(t, False, mix(Z0, 1.0, eio(t / 2.9)), hs=1 + .45 * math.sin(math.pi * cl((t - .2) / 1.6))**2, braco=eio((t - .55) / .8) * (1 - eio((t - 2.5) / .6))); titulo(f, 1.)
    elif t < B[2]: f = quiz(t)
    elif t < B[3]: f = cristais(t)
    elif t < B[4]: f = desvio(t)
    elif t < B[5]: f = frente(t)
    elif t < B[6]: f = seco(t)
    else:
        tt = t - B[6]; D_ = B[7] - B[6]; pt = w0(7, 4) - B[6]; pu = math.sin(math.pi * cl((tt - pt) / .34)) if tt > pt else 0
        # volta ao quadro 0: o tempo do céu e da roupa fecha em t=0
        f = cena_laje(t - B[7], False, mix(1.22, Z0, eio(tt / (D_ - .25))), pul=pu); a = ss(tt, .15, .4) * (1 - ss(tt, pt - .35, pt - .1)); put_text(f, "PISTA", BLACK, 104, 540, 150, a, col=(255, 214, 90)); put_text(f, "não é promessa", PLAY_I, 66, 540, 248, a); titulo(f, ss(tt, pt - .05, pt + .2))
    ca = (B[3] - .0 <= t < B[4] and t >= T_ART)
    if not ca: f = bloom(f, .8, .45); f = film(f, i)
    else: f = film(f, i, .012, .08, (0, 0, 0))
    for b in B[1:-1]:                                                  # corte com respiro de luz de 3 quadros
        d = t - b
        if 0 <= d < .1: f = f + (.1 - d) * 1.2
    return out8(f)
def go(rg):
    for i in rg: cv2.imwrite(f"/tmp/la/s/frames/f{i+1:04d}.png", frame(i)[..., ::-1], [cv2.IMWRITE_PNG_COMPRESSION, 1])
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ts = [float(x) for x in sys.argv[2:]]; ims = [cv2.resize(frame(min(N - 1, int(t * FPS))), (432, 768), interpolation=cv2.INTER_AREA) for t in ts]
        cv2.imwrite("/tmp/la/s/st/s.jpg", np.vstack([np.hstack((ims + [ims[0] * 0] * 4)[k:k + 4]) for k in range(0, len(ims), 4)])[..., ::-1], [1, 88])
    else:
        from multiprocessing import Pool; os.makedirs("/tmp/la/s/frames", exist_ok=True); a = int(sys.argv[2]) if len(sys.argv) > 2 else 0; b = int(sys.argv[3]) if len(sys.argv) > 3 else N
        with Pool(2) as p: p.map(go, [range(k, min(b, k + 20)) for k in range(a, b, 20)], chunksize=1)
