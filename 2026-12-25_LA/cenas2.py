"""Capítulos 4 a 6."""
from cenas1 import *
# ================= 4: o disco de ouro
@functools.lru_cache(None)
def _afresco(halo):
    """Pintura de catacumba (genérica): figura de túnica, sem rosto definido, com a parede gasta por cima."""
    l = Layer(1100, 1100); c = l.c; c.set_source_rgb(.62, .50, .37); c.paint(); c.set_line_width(12); c.set_source_rgb(.50, .20, .13); c.arc(550, 560, 470, 0, 7); c.stroke(); c.arc(550, 560, 440, 0, 7); c.set_line_width(4); c.stroke()
    if halo:
        g = cairo.RadialGradient(550, 400, 60, 550, 400, 178); g.add_color_stop_rgb(0, 1, .86, .48); g.add_color_stop_rgb(1, .86, .60, .20); c.arc(550, 400, 176, 0, 7); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.42, .20, .10); c.set_line_width(7); c.stroke()
    path(c, [(550, 520), (700, 575), (760, 760), (790, 1010), (310, 1010), (340, 760), (400, 575)]); c.set_source_rgb(.80, .72, .58); c.fill()
    for s in (-1, 1):
        path(c, [(550 + s * 120, 580), (550 + s * 250, 640), (550 + s * 330, 520), (550 + s * 372, 520), (550 + s * 300, 720), (550 + s * 170, 760)]); c.set_source_rgb(.76, .67, .53); c.fill(); path(c, [(550 + s * 335, 525), (550 + s * 330, 460), (550 + s * 352, 430), (550 + s * 376, 462), (550 + s * 372, 525)]); c.set_source_rgb(.62, .42, .28); c.fill()
    for x in (-70, 50): c.rectangle(550 + x, 585, 24, 425); c.set_source_rgb(.45, .18, .14); c.fill()
    for k in range(7): x = 390 + 54 * k; c.move_to(x, 700 + 20 * (k % 2)); c.curve_to(x - 10, 820, x + 8, 900, x - 4, 1005); c.set_line_width(5); c.set_source_rgba(.40, .30, .22, .55); c.stroke()
    path(c, [(520, 480), (580, 480), (586, 560), (514, 560)]); c.set_source_rgb(.58, .39, .26); c.fill(); path(c, [(550, 285), (612, 318), (622, 400), (596, 470), (550, 500), (504, 470), (478, 400), (488, 318)]); c.set_source_rgb(.68, .47, .32); c.fill()
    path(c, [(550, 268), (628, 300), (640, 400), (622, 440), (606, 350), (550, 322), (494, 350), (478, 440), (460, 400), (472, 300)]); c.set_source_rgb(.27, .16, .10); c.fill()
    c.set_source_rgb(.24, .14, .10); c.set_line_width(5)
    for s in (-1, 1): c.save(); c.translate(550 + s * 27, 395); c.scale(1, .5); c.arc(0, 0, 12, 0, 7); c.restore(); c.fill(); c.move_to(550 + s * 12, 374); c.curve_to(550 + s * 24, 364, 550 + s * 38, 366, 550 + s * 46, 376); c.stroke()
    c.move_to(548, 395); c.line_to(543, 430); c.line_to(556, 432); c.stroke(); c.move_to(532, 456); c.curve_to(545, 461, 556, 461, 568, 456); c.stroke()
    return l.arr()[..., :3]
@functools.lru_cache(None)
def _reboco():
    n = fbm(W, H, 5, 6, 61); r = np.random.default_rng(8); a = np.array([.55, .44, .33], np.float32) * (.75 + .4 * n + .25 * (fbm(W, H, 60, 4, 62) - .5))[..., None]; l = Layer(W, H); c = l.c; c.set_source_rgba(.10, .07, .05, .8)
    for k in range(16):
        x, y = r.random() * W, r.random() * H; x = x * .28 if x < W / 2 else W - (W - x) * .28; c.move_to(x, y); an = r.random() * 6.28
        for q in range(24): an += r.normal(0, .5); x += 26 * math.cos(an); y += 26 * math.sin(an); c.line_to(x, y)
        c.set_line_width(1 + 2.4 * r.random()); c.stroke()
    return a, l.arr(), np.clip((fbm(W, H, 9, 6, 63) - .30) * 5, 0, 1)
def catac(t, halo, lx, ly, k):
    base_, rac, des = _reboco(); f = base_.copy(); fr = _afresco(False) if halo <= 0 else _afresco(False) * (1 - halo) + _afresco(True) * halo; x0, y0 = 410, -10; h = min(1100, H - max(0, y0)); m = des[0:H, x0:x0 + 1100, None] * .93; sub = f[0:H, x0:x0 + 1100]; q = fr[10:10 + H]; sub[:q.shape[0]] = sub[:q.shape[0]] * (1 - m[:q.shape[0]]) + q * (.86 + .24 * (PAP[:q.shape[0], :1100, None] - .5)) * m[:q.shape[0]]; over(f, rac)
    D = np.sqrt((qx - lx)**2 + (qy - ly)**2); f = aff(f, W, H, 1.02 + .008 * t); return f * up(rgb(.13 + 1.75 * k * np.exp(-(D / 560)**1.5), (1, .74, .46)))
def lampiao(f, x, y, t, k=1.):
    l = Layer(260, 140); c = l.c; path(c, [(30, 60), (90, 40), (170, 44), (232, 58), (180, 100), (80, 104)]); c.set_source_rgb(.23, .12, .07); c.fill(); c.move_to(60, 52); c.curve_to(120, 38, 160, 42, 200, 52); c.set_line_width(4); c.set_source_rgb(.85, .5, .25); c.stroke(); poe(f, l.arr(), x, y + 40, 1.1); return chama(f, x + 98, y + 28, .62, t, k)
def catac1(t, d): k = fogo(t); lx = mix(330, 760, eio(t / d)); f = catac(t, 0, lx + 100, 560, k * eio(t / 1.2)); return poeira(lampiao(f, lx - 60, 800, t), t, .4)
def catac2(t, d): k = fogo(t + 6); h = eio((t - 2.2) / 1.8); f = catac(t + 6, h, 860, 560, k); brilho(f, 960, 400, 420, OURO, .22 * h); f += raios(t, 960, 398, OURO, .22 * h, 330, 620, 13); return poeira(lampiao(f, 700 - 14 * t, 800, t + 6), t, .5)
def SOLAR(): return recorte("solar", (.24, .08, .82, .92), 960)
def nimbo(t, d):
    f = studio(t, 960, 420, OURO, .28); q = eio((t - 1.6) / 1.2); s = varre(SOLAR(), .1 + .9 * t / d, .3, .9, .6); x, y = 1240, 610; l = Layer(W, H); c = l.c; hx, hy = x - 34, y - 372
    if q > 0: c.arc(hx, hy, 175 * q, 0, 7); c.set_source_rgba(1, .80, .40, .24 * q); c.fill_preserve(); c.set_line_width(5); c.set_source_rgba(1, .86, .52, .95 * q); c.stroke(); f += raios(t, hx, hy, OURO, .45 * q, 180, 560, 13); over(f, l.arr())
    poe(f, s, x, y, .88); a = ss(t, 2.4, 2.9); put_text(f, "bronze, séculos 3 a 2 a.C.", PLAY_I, 40, 110, 860, a, "lm", col=(220, 210, 195)); return poeira(f, t, .5)
def buda(t, d):
    f = studio(t, 1220, 440, (1, .72, .42), .30); s = varre(recorte("buda", (.27, .08, .72, .905), 940), .05 + .95 * t / d, .30, .95, .74); e = eio((t - 4.6) / 1.4); f += raios(t, 1220, 330, OURO, .45 * e, 250, 700, 17); poe(f, s, 1220, 560, 1.0 + .008 * t); return poeira(f, t, .5)
def medalha(t, d): f = studio(t, 960, 540, OURO, .26); m = _med(); f += raios(t, 960, 540, OURO, .3, 440, 900, 15); return poeira(poe(f, varre(m, .1 + .9 * t / d, .22, .8, .55), 960, 540, .98 + .012 * t, rot=-.05 + .02 * t), t, .5)
@functools.lru_cache(None)
def _med():
    a = cv2.imread(MU + "cristo.jpg"); h = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); m = ((h[..., 1] > 55) | (h[..., 2] < 150)).astype(np.uint8) * 255; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((21, 21), np.uint8)); c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); k = np.zeros(m.shape, np.uint8); cv2.drawContours(k, [c], -1, 255, -1); k = cv2.GaussianBlur(cv2.erode(k, np.ones((7, 7), np.uint8)), (0, 0), 1.5); e = 960 / a.shape[0]; return pm(cv2.resize(np.dstack([a, k]), None, fx=e, fy=e, interpolation=cv2.INTER_AREA))
def justin(t, d):
    a = foto(MU + "just.jpg"); u = eio(t / (d - .4)); X, Y = mix(2000, 1935, u), mix(1450, 640, u); z = mix(.50, 1.30, u); f = tela(a, X, Y, z); hx, hy = W / 2 + (1925 - X) * z, H / 2 + (545 - Y) * z; D = np.sqrt((qx - hx)**2 + (qy - hy)**2); f *= up(.62 + .62 * np.exp(-(D / mix(1500, 480, u))**2))[..., None]; e = eio((t - 3.4) / 1.2); brilho(f, hx, hy, 300, OURO, .30 * e); return poeira(f, t, .3)
@functools.lru_cache(None)
def _dupla():
    """Duas figuras em pastilha: halo redondo e halo quadrado. Desenho -> cada pastilha pega a cor do que está embaixo."""
    l = Layer(W, H); c = l.c; c.set_source_rgb(.86, .60, .22); c.paint()
    for x, q, tn in ((560, 0, (.30, .33, .55)), (1360, 1, (.50, .18, .20))):
        c.new_path(); c.set_source_rgb(.99, .87, .56) if not q else c.set_source_rgb(.55, .74, .78)
        if q: c.rectangle(x - 178, 210, 356, 372)
        else: c.arc(x, 400, 205, 0, 7)
        c.fill_preserve(); c.set_source_rgb(.45, .13, .10); c.set_line_width(20); c.stroke(); path(c, [(x - 60, 560), (x + 60, 560), (x + 235, 660), (x + 290, 1120), (x - 290, 1120), (x - 235, 660)]); c.set_source_rgb(*tn); c.fill(); path(c, [(x - 40, 600), (x + 40, 600), (x + 70, 1120), (x - 70, 1120)]); c.set_source_rgb(.93, .88, .76); c.fill()
        path(c, [(x - 38, 480), (x + 38, 480), (x + 48, 620), (x - 48, 620)]); c.set_source_rgb(.72, .50, .35); c.fill(); path(c, [(x, 268), (x + 82, 310), (x + 92, 410), (x + 58, 500), (x, 536), (x - 58, 500), (x - 92, 410), (x - 82, 310)]); c.set_source_rgb(.84, .62, .45); c.fill(); path(c, [(x, 246), (x + 104, 288), (x + 112, 430), (x + 88, 380), (x + 70, 326), (x, 312), (x - 70, 326), (x - 88, 380), (x - 112, 430), (x - 104, 288)]); c.set_source_rgb(.25, .15, .11); c.fill()
        c.set_source_rgb(.20, .11, .09)
        for s in (-1, 1): c.save(); c.translate(x + s * 36, 404); c.scale(1, .62); c.arc(0, 0, 17, 0, 7); c.restore(); c.fill(); c.move_to(x + s * 14, 372); c.curve_to(x + s * 30, 356, x + s * 50, 360, x + s * 64, 376); c.set_line_width(10); c.stroke()
        c.move_to(x - 2, 404); c.line_to(x - 10, 452); c.line_to(x + 12, 454); c.set_line_width(8); c.stroke(); c.move_to(x - 26, 486); c.curve_to(x - 8, 494, x + 10, 494, x + 28, 486); c.set_line_width(9); c.stroke()
    d = l.arr()[..., :3]; t_ = 15; r = np.random.default_rng(5); gy, gx = np.mgrid[0:H // t_ + 1, 0:W // t_ + 1]; cor = cv2.resize(cv2.blur(d, (t_, t_)), (gx.shape[1], gx.shape[0]), interpolation=cv2.INTER_AREA); cor *= (.78 + .44 * r.random(gx.shape))[..., None]; idn = np.zeros((H, W), np.int32); k = 0
    for b in range(gx.shape[0]):
        for a in range(gx.shape[1]): k += 1; x, y = a * t_, b * t_; j = r.random(8) * 2.6; cv2.fillPoly(idn, [np.array([(x + j[0], y + j[1]), (x + t_ - 2 - j[2], y + j[3]), (x + t_ - 2 - j[4], y + t_ - 2 - j[5]), (x + j[6], y + t_ - 2 - j[7])], np.int32)], k)
    n = gx.size + 1; C = np.vstack([[.10, .07, .05], cor.reshape(-1, 3)]).astype(np.float32); return C[idn], r.normal(0, .5, n).astype(np.float32)[idn], r.normal(0, .5, n).astype(np.float32)[idn], (idn > 0).astype(np.float32)
def pastilhas(t, lx, ly, amb=.5):
    C, nx, ny, m = _dupla(); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dx, dy = (lx - xx) / 800, (ly - yy) / 800; r2 = dx * dx + dy * dy; s = np.exp(-((dx - nx)**2 + (dy - ny)**2) / .12) * m * np.exp(-r2 * .8); return C * (amb * (.45 + .75 * np.exp(-r2 * .8)) + 1.15 * s)[..., None] + rgb(s * .16, OURO)
def quadrado1(t, d): u = eio(t / d); f = pastilhas(t, mix(500, 1400, eio((t - .8) / 3)), 380 + 40 * math.sin(t)); z = mix(1.0, 1.42, eio((t - 1.8) / 3.)); return poeira(aff(f, W, H, z, mix(960, 1236, (z - 1) / .42), mix(540, 470, (z - 1) / .42)), t, .3)
def quadrado2(t, d):
    f = pastilhas(t + 6, 960 + 500 * math.sin(t * .8), 380, .55); l = Layer(W, H); c = l.c
    for x, em, s in ((560, .4, "SANTO"), (1360, 1.8, "GENTE VIVA")): a = ss(t, em, em + .3); w = 190 if s == "SANTO" else 285; c.rectangle(x - w, 690, 2 * w, 100); c.set_source_rgba(.05, .04, .05, .82 * a); c.fill()
    over(f, l.arr()); [put_text(f, s, BLACK, 62, x, 738, ss(t, em, em + .3), col=AM) for x, em, s in ((560, .4, "SANTO"), (1360, 1.8, "GENTE VIVA"))]; e = eob((t - 3.6) / .45, 1.4) if t > 3.6 else 0
    if e > 0:
        l = Layer(150, 150); c = l.c
        for k in range(24): a = k * math.pi / 12; r = 66 if k % 2 else 57; (c.line_to if k else c.move_to)(75 + r * math.cos(a), 75 + r * math.sin(a))
        c.close_path(); c.set_source_rgb(.18, .52, .95); c.fill(); c.move_to(48, 78); c.line_to(68, 97); c.line_to(104, 56); c.set_line_width(12); c.set_source_rgb(1, 1, 1); c.stroke(); poe(f, l.arr(), 1590, 250, 1.1 * e)
    return poeira(f, t, .3)
def vela(t, d):
    a = foto(MU + "pedro.jpg", h=1500); k = fogo(t) * eio((t - .8) / 1.4); lx = 960 + 330 * math.sin((t - 1) * .75); ly = 640; cx, cy = a.shape[1] / 2, 610; f = tela(a, cx, cy, 1.05 + .014 * t); bo = up((np.abs(qx - 960) < a.shape[1] * .5 * (1.05 + .014 * t)).astype(np.float32))[..., None]; f *= bo
    D = np.sqrt((qx - lx)**2 + (qy - ly)**2); q = cv2.resize(f, (QW, QH), interpolation=cv2.INTER_AREA); ou = np.clip((q[..., 0] - q[..., 2]) * 2.4 - .35, 0, 1) * np.clip(q.mean(2) * 2.2, 0, 1); f = f * up(rgb(.045 + .95 * k * np.exp(-(D / 520)**1.6), (1, .74, .44))); f += f * 0 + up(rgb(ou * k * .85 * np.exp(-((qx - lx * .6 - 384) / 260)**2) * np.exp(-(D / 760)**2), (1, .70, .28))); l = Layer(W, H); c = l.c; vx = lx
    c.rectangle(vx - 22, 905, 44, 200); g = cairo.LinearGradient(vx - 22, 0, vx + 22, 0); g.add_color_stop_rgb(0, .45, .33, .20); g.add_color_stop_rgb(.4, 1, .86, .62); g.add_color_stop_rgb(1, .35, .22, .12); c.set_source(g); c.fill(); over(f, l.arr(), ss(t, .3, 1.)); chama(f, vx, 900, .95, t, eio((t - .7) / .7)); return poeira(f, t, .5, 60)
def santo(t, d):
    q = eio((t - 2.6) / 2.9); f = studio(t, 960, 460, mixc((1, .78, .42), (.8, .85, 1), q), .30); R = 330; x, y = 960, 330; l = Layer(W, H); c = l.c; k = 1 - q; c.arc(x, y, R, 0, 7); g = cairo.RadialGradient(x, y, 60, x, y, R); g.add_color_stop_rgba(0, 1, .84, .46, .95 * k); g.add_color_stop_rgba(1, .84, .56, .18, .95 * k); c.set_source(g); c.fill(); c.arc(x, y, R - 14, 0, 7); c.set_line_width(mix(10, 2.5, q)); c.set_source_rgba(1, .90, .62, 1 - .92 * eio((t - 4.8) / 1.6)); c.stroke()
    for a in range(36): an = a * math.tau / 36; c.arc(x + (R - 44) * math.cos(an), y + (R - 44) * math.sin(an), 9, 0, 7); c.set_source_rgba(.55, .32, .08, .8 * k); c.fill()
    over(f, l.arr()); brilho(f, x, y, 520, OURO, .3 * k); poe(f, luz3d("frente_s", 1.5, .5, 1.1, ck=(1, .92, .82), cf=(.6, .75, 1)), 960, 690, 1.02 + .012 * t); return poeira(f, t, .5)
def mixc(a, b, u): return tuple(mix(x, y, u) for x, y in zip(a, b))
def liberdade(t, d):
    a = foto(MU + "lib.jpg"); u = eio(t / d); X, Y, z = mix(2000, 1990, u), mix(1450, 1020, u), mix(.52, 1.05, u); f = tela(a, X, Y, z); hx, hy = W / 2 + (1915 - X) * z, H / 2 + (965 - Y) * z; D = np.sqrt((qx - hx)**2 + (qy - hy)**2); f = f * up(.40 + .62 * np.exp(-(D / 760)**2))[..., None] * np.array([1., .95, .85], np.float32); e = eio((t - 1.4) / 2.); ang = np.arctan2(qy - hy, qx - hx); p = (.5 + .5 * np.cos(ang * 26 + .5 * np.sin(t * .7)))**5 * (ang < -.05) * (ang > -3.09); f += up(rgb(p * np.exp(-D / 800) * vss(D, 20, 90) * .55 * e, (1, .92, .7))); brilho(f, hx, hy, 260, (1, .93, .72), .65 * e); return poeira(f, t, .35)
_bp = np.random.default_rng(31); BP = _bp.random((2600, 4)).astype(np.float32)
def brisa(t, d):
    """A palavra AURA feita de poeira que o vento traz e leva."""
    if not hasattr(brisa, "p"):
        im = text("AURA", CINZEL, 420, shadow=0)[..., 3]; ys, xs = np.where(im > .5); r = np.random.default_rng(3); k = r.integers(0, len(xs), 5200); brisa.p = (xs[k] - im.shape[1] / 2 + 960, ys[k] - im.shape[0] / 2 + 470, r.random(5200), r.random(5200), r.random(5200))
    X, Y, a, b, c_ = brisa.p; f = studio(t, 960, 470, (.62, .80, 1), .20, 900, v=60); u = np.clip((t - .2 - .9 * a) / 1.7, 0, 1); u = u * u * (3 - 2 * u); v = np.clip((t - 4.1 - 1. * a) / 1.6, 0, 1); v = v * v; x = X + (1 - u) * (-900 - 700 * b) + v * (900 + 900 * b) + 5 * np.sin(t * 2 + 9 * c_); y = Y + (1 - u) * (240 * np.sin(3 * b + t * 1.2) - 120 * c_) + v * (-260 * np.sin(2.5 * c_ + t)) + 4 * np.cos(t * 1.7 + 7 * b); al = u * (1 - .85 * v)
    c = np.zeros((H, W), np.float32); xi, yi = np.round(x).astype(int), np.round(y).astype(int); ok = (xi > 2) & (xi < W - 3) & (yi > 2) & (yi < H - 3); np.add.at(c, (yi[ok], xi[ok]), (al * (.6 + .6 * c_))[ok].astype(np.float32)); c = cv2.GaussianBlur(c, (0, 0), 1.5) * 9; f += rgb(np.minimum(c, 1.25), (.93, .96, 1)) + rgb(cv2.GaussianBlur(cv2.resize(c, (QW, QH)), (0, 0), 5).repeat(4, 0).repeat(4, 1), (.5, .7, 1)) * .55
    for k in range(9): q = np.linspace(0, 1, 40); xx = q * 2100 - 90; yy = 180 + 85 * k + 40 * np.sin(q * 5 + t * 1.5 + k); l = None
    return f
CORES = ((.95, .30, .30), (1, .66, .22), (.98, .92, .40), (.38, .85, .50), (.32, .62, 1), (.68, .42, .98))
def cores(t, d, k=1., vazio=0.):
    f = studio(t, 960, 500, (.6, .6, 1), .10); 
    for i, col in enumerate(CORES[::-1]):
        n = 5 - i; e = eio((t - .3 - .22 * n) / .9) * k; r = 1 + .025 * math.sin(t * 1.6 + n); X = (qx - 960) / ((190 + 62 * n) * r); Y = (qy - 520) / ((400 + 48 * n) * r); D = np.sqrt(X * X + Y * Y) + .06 * (smoke(t * 2, 30, 1.4, SM, n) - .5) * 2; f += up(rgb(np.exp(-((D - .88) / .13)**2) * .42 * e, col) + rgb(np.exp(-D * D * 2.2) * .055 * e, col))
    a, _ = silhueta(lambda c: pessoa(c, 960, 935, 760, bE=(-.22, .1), bD=(.22, -.1), pE=(-.06, 0), pD=(.06, 0)), (.02, .02, .035), (0, 1), (.9, .85, 1), .7); f = chao(f, 930, (.02, .02, .035), k=.10 * k, lc=(.7, .6, 1)); return poeira(over(f, a), t, .4, col=(.8, .8, 1))
@functools.lru_cache(None)
def _folha():
    l = Layer(900, 900); c = l.c; c.translate(450, 860); pts = []
    for s in (1, -1):
        for u in np.linspace(0, 1, 15): pts.append((s * (235 * math.sin(math.pi * u**.8) * (1 - .25 * u) + 13 * ((int(u * 14) % 2) - .5) * (0 < u < 1)), -760 * u if s == 1 else -760 * (1 - 0) + 760 * u))
    L_ = [(235 * math.sin(math.pi * u**.8) * (1 - .25 * u) + (12 if i % 2 else -8) * (0 < u < 1), -90 - 690 * u) for i, u in enumerate(np.linspace(0, 1, 19))]; c.move_to(0, 20); [c.line_to(*p) for p in L_]; [c.line_to(-p[0], p[1]) for p in L_[::-1]]; c.close_path(); c.fill(); m = l.arr()[..., 3]; n = Layer(900, 900); c = n.c; c.translate(450, 860); c.set_source_rgb(1, 1, 1); c.move_to(0, 20); c.line_to(0, -770); c.set_line_width(7); c.stroke()
    for k in range(9): y = -130 - 66 * k; w = 200 * math.sin(math.pi * ((-y - 90) / 690)**.8) * .9 + 14; [(c.move_to(0, y), c.curve_to(s * w * .4, y - 20, s * w * .8, y - 60, s * w, y - 96), c.set_line_width(3.4), c.stroke()) for s in (1, -1)]
    return m, n.arr()[..., 3] * m
def kirlian(t, d):
    m, n = _folha(); f = studio(t, 1180, 540, (.35, .4, 1), .10); r = np.random.default_rng(int(t * 15)); liga = eio((t - 1.) / .4) * (.82 + .18 * math.sin(t * 40)); l = Layer(900, 900); c = l.c; cs = cv2.findContours((m > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]; P = max(cs, key=len)[:, 0].astype(float); N = len(P)
    for k in range(230):
        i = int(r.integers(N)); a, b = P[i - 9], P[(i + 9) % N]; tx, ty = b - a; q = math.hypot(tx, ty) or 1; nx, ny = -ty / q, tx / q
        if (P[i][0] + nx * 8 - 450) * nx + (P[i][1] + ny * 8 - 430) * ny < 0: nx, ny = -nx, -ny
        x, y = P[i]; L_ = 16 + 62 * r.random()**2.2; c.move_to(x, y)
        for s in range(5): c.line_to(x + nx * L_ * (s + 1) / 5 + r.normal(0, 3.2), y + ny * L_ * (s + 1) / 5 + r.normal(0, 3.2))
        c.set_line_width(1 + 1.9 * r.random()); c.set_source_rgba(.72 + .28 * r.random(), .72, 1, .85); c.stroke()
    a = l.arr()[..., :3]; e = np.clip(cv2.GaussianBlur(m, (0, 0), 7) * (1 - m) * 2.4, 0, 1.3); s = (rgb(e, (.55, .45, 1)) + a * 1.1 + cv2.GaussianBlur(a, (0, 0), 7) * 1.2 + rgb(n * .55 + m * .07, (.75, .55, 1))) * liga + rgb(m * .10 + n * .12, (.4, .8, .4)); y0, x0 = 90, 730; h = min(900, H - y0); f[y0:y0 + h, x0:x0 + 900] += s[:h]; q = eio((t - 5.) / .9)
    put_text(f, "alta tensão + umidade", PLAY_I, 58, 120, 640, q, "lm", col=(205, 200, 255)); return poeira(f, t, .3, col=(.7, .7, 1))
def teste(t, d):
    f = studio(t, 960, 500, (.75, .8, 1), .26); f = chao(f, 850, luzx=960, k=.22, lc=(.8, .85, 1)); qual = [2, 0, 3, 1][int(max(0, t - .5) / 1.35) % 4]; l = Layer(W, H); c = l.c
    for k in range(4):
        x = 420 + 360 * k; ac = (k == qual) * (t > .5); g = cairo.LinearGradient(0, 330, 0, 850); g.add_color_stop_rgb(0, .34 + .14 * ac, .33 + .10 * ac, .36); g.add_color_stop_rgb(1, .17, .17, .20); c.rectangle(x - 140, 320, 280, 530); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.09, .08, .08); c.set_line_width(12); c.stroke(); [(c.move_to(x + s * 47, 326), c.line_to(x + s * 47, 846), c.set_line_width(3), c.set_source_rgba(0, 0, 0, .35), c.stroke()) for s in (-1, 1)]; [(c.rectangle(x + s * 130 - 9, 846, 18, 16), c.set_source_rgb(.07, .06, .06), c.fill()) for s in (-1, 1)]
    over(f, l.arr()); rev = eio((t - 4.6) / .8); [put_text(f, "?", BLACK, 150, 420 + 360 * k, 560, (.35 + .65 * (k == qual)) * (1 - rev) * ss(t, .2, .5), col=AM if k == qual else BR) for k in range(4)]
    if rev > 0: ps, _ = silhueta(lambda c: pessoa(c, 780, 846, 470), (.05, .05, .07), (-1, .3), (.9, .95, 1), .5); over(f, ps, rev * .9)
    a, _ = silhueta(lambda c: pessoa(c, 420 + 360 * _suave(t) + 60, 1130, 420, bD=(1.9, .3), bE=(-.2, .5), cab=.03 * math.sin(t * 3)), (.02, .02, .03), (0, 1), (.85, .9, 1), .8); over(f, a); a_ = ss(t, 4.8, 5.2); put_text(f, "RESULTADO: CHUTE", BLACK, 66, 960, 190, a_, col=(235, 90, 75)); return f
def _suave(t):
    s = [2, 0, 3, 1]; q = max(0, t - .3) / 1.35; i = int(q); return mix(s[i % 4], s[(i + 1) % 4], eio((q - i - .55) / .45)) if t < 4.4 else mix(s[3], 1, eio((t - 4.4) / .6))
def vira(t, d):
    q = eio((t - 1.7) / .7); s = eio((t - 3.6) / 2.6); cam = 1080 * s; f = cores(t + 3, d, 1 - q) if t < 3.6 else None; r = 1 + .0 * t
    if s > 0:
        g = ceu_halo(t, 960, 470 - 300 * (1 - s), 330, SUN_D, eio((t - 4.9) / 1.4), .8 + .2 * s)
        if f is None: f = cores(t + 3, d, 0)
        dy = int(cam); o = np.zeros_like(f); o[dy:] = f[:H - dy] if dy < H else 0; o[:dy] = g[H - dy:] if dy < H else g; m = max(0, dy - 160), min(H, dy + 160)
        w = vss(np.arange(H, dtype=np.float32), dy - 10, dy + 260)[:, None, None]; gg = aff(g, W, H, 1., ty=dy - H, border=cv2.BORDER_REPLICATE); f = gg * (1 - w) + o * w if dy < H else g
    return f
# ================= 5: o céu
SOL_ = [(0, "#123860"), (.4, "#336791"), (.7, "#6690a8"), (.86, "#93a5a6"), (1, "#93a5a6")]
def halo1(t, d): f = ceu_halo(t, 960, 500, mix(300, 345, eio(t / 3)), SOL_, eio((t - .7) / 1.8), 1., .32, .42, (1, .93, .8)); return f
def halo2(t, d):
    z = eio(t / d); f = ceu_halo(t + 3, 960, 470, mix(345, 380, z), SOL_, 1, 1, .32, .42, (1, .93, .8)); g = morro(f, 880, 21, "#26332c", 40); morro(f, 960, 22, "#141c1a", 30)
    def fn(c):
        for k in range(7): x = 180 + 118 * k + 32 * t * (1 if k % 2 else .7); pessoa(c, x, g(x) + 10, 128, cab=.45, bD=(.9, 1.3), bE=(-.1, .2), **{a: b for a, b in passo(t * 4 + k * 1.3, .26).items() if a[0] == "p"})
        return pessoa(c, 1420, g(1420) + 10, 140, cab=-.42, bE=(-.12, .05), bD=(.12, 0))
    a, _ = silhueta(fn, (.05, .06, .06), (-1, 1), (1, .95, .8), .8); return over(f, a)
def quiz1(t, d):
    W0 = (2.35, 3.55, 4.75); f = ceu_halo(t + 10, 960, 330, 250, SOL_, 1, 1, .32, .42, (1, .93, .8)) * .80; l = Layer(W, H); c = l.c; fim = d - .05; c0 = QZF
    if t > c0: q = cl((t - c0) / (fim - c0)); c.arc(960, 330, 262, -math.pi / 2 + math.tau * q, 1.5 * math.pi); c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .80, .34, 1); c.stroke()
    tx = []
    for k, (L_, n) in enumerate((("A", "GELO"), ("B", "POEIRA"), ("C", "GOTA DE CHUVA"))):
        a = ss(t, QZ[k] - .15, QZ[k] + .15); x = 338 + 622 * k; y = 740 + 40 * (1 - eob((t - QZ[k] + .15) / .45)); r = 58
        if a <= 0: continue
        w = 292; c.new_path(); c.arc(x - w + r, y, r, .5 * math.pi, 1.5 * math.pi); c.arc(x + w - r, y, r, -.5 * math.pi, .5 * math.pi); c.close_path(); c.set_source_rgba(.03, .06, .11, .86 * a); c.fill_preserve(); c.set_line_width(3); c.set_source_rgba(.8, .9, 1, .6 * a); c.stroke(); c.arc(x - w + r, y, 44, 0, 7); c.set_source_rgba(1, .80, .34, a); c.fill(); tx.append((L_, n, x, y, a, w, r))
    over(f, l.arr()); [(put_text(f, L_, BLACK, 54, x - w + r, y - 3, a, col=(22, 20, 34), shadow=0), put_text(f, n, BLACK, 42 if len(n) < 9 else 36, x - w + 2 * r + 12, y - 3, a, "lm", col=BR)) for L_, n, x, y, a, w, r in tx]; return f
QZ = [2.35, 3.55, 4.75]; QZF = 6.4
NOITE_ = [(0, "#0a1f3d"), (.5, "#24507c"), (.8, "#86aac4"), (1, "#c7d6da")]
def _cr(seed, n, zmin, zmax): r = np.random.default_rng(seed); return [dict(x=r.random(), y=r.random(), z=mix(zmin, zmax, r.random()), r=r.random(4) * 6.28, v=r.random(3) * .8 + .2, th=.18 + .6 * r.random()**2) for _ in range(n)]
CF, CG = _cr(3, 60, .12, .30), [dict(x=x, y=y, z=z, r=np.random.default_rng(int(x * 99)).random(4) * 6.28, v=np.random.default_rng(int(y * 99)).random(3) * .7 + .2, th=.2 + .5 * ((x * 7) % 1)) for x, y, z in ((.06, .2, .7), (.20, .72, .55), (.33, .15, .42), (.80, .16, .5), (.93, .55, .85), (.74, .86, .48), (.10, .93, .5), (.55, .05, .38))]
@functools.lru_cache(None)
def MARN(): r = np.random.default_rng(6); return cloud(2300, 620, [(x, 300 + 60 * math.sin(x * .008) + r.random() * 70, 100 + 80 * r.random(), r.random() * 60) for x in range(-60, 2400, 74)] + [(x, 500, 170, 160) for x in range(-40, 2400, 130)], (-.2, -.9), 21, (1, .97, .92), (.35, .47, .62), .6)
def cristais(t, principal=True, sol=(1500, 210)):
    f = ceu(t, NOITE_, sol, (1, .95, .85), .55, .18, (1, 1, 1)); brilho(f, *sol, 230, (1, .97, .88), 1.1); over(f, aff(MARN(), W, H, 1., 1050 + 14 * t, 310, ty=390)); L1, L2 = Layer(W, H), Layer(W, H)
    for k in CF: z = k["z"]; crystal(L1.c, (k["x"] * W * 1.1 + 12 * t) % (W * 1.1) - 60, (k["y"] * 1200 + t * (20 + 80 * z)) % 1200 - 60, 8 + 60 * z * z, k["th"], *(k["r"][q] + k["v"][q] * t for q in range(3)), .8, lw=.7)
    for k in CG: z = k["z"]; crystal(L2.c, k["x"] * W + 8 * t, (k["y"] * 1350 + t * 52) % 1350 - 130, 14 + 92 * z * z, k["th"], *(k["r"][q] + k["v"][q] * t for q in range(3)), .75 + .5 * z)
    if principal: crystal(L2.c, 960, 500 + 12 * math.sin(t * 1.3), 215 * eob(t / 1., 1.), .34, .9 + .30 * t, .5 + .42 * t, .10 * t, 1.35)
    a = L1.arr(); over(f, a); a = L2.arr(); over(f, a); f += up(cv2.GaussianBlur(cv2.resize(a[..., :3], (QW, QH), interpolation=cv2.INTER_AREA), (0, 0), 5)) * .4; return f
def quiz2(t, d): return cristais(t)
def cristal1(t, d): f = cristais(t + 3.7); return f
NG = 1.31; DEV = 2 * math.asin(NG * .5) - math.pi / 3
def desvio(t, d):
    f = ceu(t, [(0, "#071426"), (1, "#16314e")], None, nuv=.12); cx, cy, r, G = 900, 520, 300, math.radians(24); rot = lambda p: (cx + (p[0] - cx) * math.cos(G) - (p[1] - cy) * math.sin(G), cy + (p[0] - cx) * math.sin(G) + (p[1] - cy) * math.cos(G)); V = [rot((cx + r * math.cos(math.radians(60 * k)), cy + r * math.sin(math.radians(60 * k)))) for k in range(6)]; l = Layer(W, H); c = l.c
    for k in range(6): a, b = V[k], V[(k + 1) % 6]; c.move_to(*a); c.line_to(*b); c.line_to(b[0] + 50, b[1] + 42); c.line_to(a[0] + 50, a[1] + 42); c.close_path(); c.set_source_rgba(.6, .8, 1, .10); c.fill_preserve(); c.set_line_width(2.5); c.set_source_rgba(.8, .92, 1, .4); c.stroke()
    c.move_to(*V[0]); [c.line_to(*v) for v in V[1:]]; c.close_path(); g = cairo.LinearGradient(cx - r, cy - r, cx + r, cy + r); g.add_color_stop_rgba(0, .85, .95, 1, .5); g.add_color_stop_rgba(.5, .45, .68, .95, .16); g.add_color_stop_rgba(1, .75, .9, 1, .32); c.set_source(g); c.fill_preserve(); c.set_line_width(7); c.set_source_rgba(.92, .98, 1, .95); c.stroke(); mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); pin, pout = mid(V[3], V[4]), mid(V[5], V[0]); dd = DEV / 2; e0 = (pin[0] - 900 * math.cos(G - dd), pin[1] - 900 * math.sin(G - dd)); u1, u2, u3 = eio((t - .1) / .9), eio((t - .85) / .5), eio((t - 1.25) / .8); R_ = Layer(W, H); q = R_.c; q.set_line_cap(cairo.LINE_CAP_ROUND); seg = lambda a, b, u, w, col: linha(q, [a, (mix(a[0], b[0], u), mix(a[1], b[1], u))], w, col)
    if u1 > 0: seg(e0, pin, u1, 14, (1, .97, .86, 1))
    if u2 > 0: seg(pin, pout, u2, 14, (1, .97, .9, .95))
    if u3 > 0:
        for k, col in ((.03, (.45, .65, 1, .95)), (0, (1, 1, .9, 1)), (-.03, (1, .45, .3, .95))): a = G + dd + k; seg(pout, (pout[0] + 900 * math.cos(a), pout[1] + 900 * math.sin(a)), u3, 9, col)
        c.set_dash([18, 16]); linha(c, [pout, (pout[0] + 520 * u3 * math.cos(G - dd), pout[1] + 520 * u3 * math.sin(G - dd))], 5, (1, 1, 1, .6)); c.set_dash([])
    ua = eio((t - 2.2) / .8)
    if ua > 0: c.new_path(); c.arc(*pout, 330, G - dd, G - dd + 2 * dd * ua); c.set_line_width(8); c.set_source_rgba(1, .84, .35, 1); c.stroke()
    over(f, l.arr()); ra = R_.arr(); f += up(cv2.GaussianBlur(cv2.resize(ra[..., :3], (QW, QH), interpolation=cv2.INTER_AREA), (0, 0), 5)) * 1.2; over(f, ra); put_text(f, "luz do Sol", PLAY_I, 44, 120, 420, ss(t, .3, .6), "lm", col=BR); put_text(f, "cristal de gelo", PLAY_I, 44, 880, 905, ss(t, .3, .6), col=(205, 228, 255)); put_text(f, "%d°" % round(22 * ua), BLACK, 150, 1610, 500, ss(t, 2.1, 2.4), col=AM); return f
def cristal2(t, d):
    if not hasattr(cristal2, "p"): r = np.random.default_rng(12); n = 5200; a = r.random(n) * math.tau; R = 330 * (1 + np.abs(r.normal(0, .10, n)) - .004); fora = r.random(n) < .38; cristal2.p = (np.where(fora, r.random(n) * W, 960 + R * np.cos(a)), np.where(fora, r.random(n) * H, 500 + R * np.sin(a)), a, r.random(n), r.random(n), fora, R / 330)
    X, Y, a, b, c_, fora, q = cristal2.p; f = ceu(t, [(0, "#0c2442"), (.6, "#2c5a86"), (1, "#7fa3bb")], (960, 500), (1, .94, .82), .40, .2); u = eio((t - 1.6) / 3.2); on = (c_ < .004 + u) & (~fora | (np.sin(t * 5 + b * 40) > .93)); br_ = np.where(fora, .7, .55 + .45 * np.sin(t * 4 + b * 30)); R_, G_, B_ = [np.zeros((H, W), np.float32) for _ in range(3)]; xi, yi = np.clip(X.astype(int), 0, W - 1), np.clip(Y.astype(int), 0, H - 1); ok = on
    if t < 1.9: brilho(f, 960 + 330 * math.cos(-.7), 500 + 330 * math.sin(-.7), 70, (1, .95, .8), 1.2 * abs(math.sin(t * 3)))
    for M, w in ((R_, np.where(fora, 1, np.clip(1.25 - (q - 1) * 3, .4, 1.3))), (G_, np.where(fora, 1, np.clip(.75 + (q - 1) * 3, .4, 1.1))), (B_, np.where(fora, 1, np.clip(.45 + (q - 1) * 6, .3, 1.2)))): np.add.at(M, (yi[ok], xi[ok]), (br_ * w)[ok].astype(np.float32))
    s = np.dstack([R_, G_, B_]); s = cv2.GaussianBlur(s, (0, 0), 1.5) * 11 + up(cv2.GaussianBlur(cv2.resize(s, (QW, QH), interpolation=cv2.INTER_AREA), (0, 0), 2.4)) * 15; f += np.minimum(s, 1.3); v = eio((t - 4.2) / 1.6); h = aff(HL2, W, H, 330 / 400, tx=0, ty=-40); f += h * .5 * v; brilho(f, 960, 500, 230, (1, .95, .85), .9); brilho(f, 960, 500, 80, (1, 1, .95), 1.2); return f
def halo3(t, d):
    z = mix(1., 2.3, eio(t / 3.4)); R = 345 * z; an = -.55; sx, sy = 960 - (R * math.cos(an)) * eio(t / 3.4), 500 - (R * math.sin(an)) * eio(t / 3.4); f = ceu_halo(t + 20, sx, sy, R, SOL_, 1.35, 1., .30, .36, (1, .93, .8)); a = ss(t, 2.4, 2.9); l = Layer(W, H); c = l.c
    if a > 0: linha(c, [(960 - 40, 520), (960 - 210, 640)], 4, (1, .72, .6, a)); linha(c, [(960 + 80, 440), (960 + 260, 330)], 4, (.75, .88, 1, a))
    over(f, l.arr()); put_text(f, "vermelho por dentro", PLAY_I, 52, 960 - 230, 672, a, "rm", col=(255, 190, 165)); put_text(f, "azul por fora", PLAY_I, 52, 960 + 280, 312, ss(t, 2.9, 3.4), "lm", col=(200, 225, 255)); return f
def estocolmo(t, k=1.):
    f = ceu(t, [(0, "#26384a"), (.45, "#5b625f"), (.72, "#9a7f5c"), (1, "#9a7f5c")], (960, 390), (1, .85, .58), .22, .32); S_ = (960, 390)
    for x, y, R, a in ((960, 390, 250, 1.), (960, 390, 440, .45)): h = aff(HL2, W, H, R / 400, tx=x - W / 2, ty=y - H / 2); f += h * .42 * a * k
    l = Layer(W, H); c = l.c; c.save(); c.translate(960, 150); c.scale(1, .33); c.arc(0, 0, 760, 0, 7); c.restore(); c.set_line_width(9); c.set_source_rgba(1, .95, .82, .42 * k); c.stroke(); f += cv2.GaussianBlur(l.arr()[..., :3], (0, 0), 5)
    brilho(f, *S_, 170, (1, .92, .72), .75); brilho(f, *S_, 56, (1, 1, .92), 1.1)
    for x, y, r, e in ((700, 392, 120, .9), (1220, 392, 120, .9), (420, 330, 80, .55), (1500, 330, 80, .55)): q = k * e * (.85 + .15 * math.sin(t * 1.7 + x)); brilho(f, x, y, r * .75, (1, .74, .45), q * .7); brilho(f, x, y, r * .3, (1, .95, .8), q)
    l = Layer(W, H); c = l.c; r = np.random.default_rng(15); c.set_source_rgb(.17, .16, .17)
    x = -20
    while x < W: w = 44 + r.integers(0, 60); h = 60 + r.integers(0, 90); c.rectangle(x, 860 - h, w, h + 60); c.fill(); c.move_to(x - 4, 860 - h); c.line_to(x + w / 2, 860 - h - 36 - r.integers(0, 22)); c.line_to(x + w + 4, 860 - h); c.close_path(); c.fill(); x += w
    for X, h, w in ((960, 330, 74), (520, 230, 50), (1390, 250, 54), (1700, 190, 44)): c.rectangle(X - w / 2, 860 - h * .62, w, h * .7); c.fill(); c.move_to(X - w / 2 - 5, 860 - h * .62); c.line_to(X, 860 - h); c.line_to(X + w / 2 + 5, 860 - h * .62); c.close_path(); c.fill(); c.rectangle(X - 2, 860 - h - 26, 4, 28); c.fill()
    c.set_source_rgb(.10, .10, .115); c.rectangle(0, 900, W, 200); c.fill(); over(f, l.arr()); return mar(f, 905, t, (.12, .14, .16), .45, 5, 960, OURO, .3)
def estoc1(t, d): return estocolmo(t, eio((t - .4) / 2.))
def estoc2(t, d):
    z = mix(1.0, .56, eio((t - 1.3) / 2.4)); q = eio((t - 1.) / 1.6); e = estocolmo(t * (1 - q * .8) + 6, 1); p = np.round(e * 7) / 7 * .35 + cv2.GaussianBlur(e, (0, 0), 2.2) * .65; p = p * (.80 + .42 * (PAP[:H, :W, None] - .1)) * np.array([1.02, .93, .76], np.float32); e = e * (1 - q) + p * q; f = np.full((H, W, 3), 0, np.float32); f += studio(t, 960, 480, (1, .8, .55), .22); w, h = int(W * z), int(H * z); x0, y0 = 960 - w // 2, 500 - h // 2; l = Layer(W, H); c = l.c
    for m, col in ((58, (.24, .15, .07)), (46, (.70, .48, .20)), (30, (.38, .24, .10)), (14, (.80, .58, .27))): c.rectangle(x0 - m, y0 - m, w + 2 * m, h + 2 * m); c.set_source_rgb(*col); c.fill()
    if z < .999: over(f, l.arr())
    im = cv2.resize(e, (w, h), interpolation=cv2.INTER_AREA); Y0, X0 = max(0, y0), max(0, x0); f[Y0:y0 + h, X0:x0 + w] = im[Y0 - y0:, X0 - x0:][:H - Y0, :W - X0]
    if z < .75:
        b, _ = silhueta(lambda c: [pessoa(c, 520 + 230 * k + 30 * (k == 2), 1190, 440, cab=-.08, bD=(1.5, .2) if k == 1 else (.12, .1), bE=(-.12, .05), casaco=.2) for k in range(4)], (.02, .018, .022), (0, 1), OURO, .7); over(f, b, ss(t, 3., 3.8))
    return f
def arte_halo(t, d):
    """Céu sem ninguém olhando; a estampa HALO entra em corte seco por 1 s, destoando de tudo."""
    if flash("arte_halo", t, d): return tela(A_HALO(), 960, 540, 1.0 + .015 * (t - 2.55)) * .97
    f = ceu_halo(t + 30, 960, 430, 330 + 4 * t, SOL_, 1.1, 1., .32, .42, (1, .93, .8)); morro(f, 850, 71, "#22302b", 34); morro(f, 940, 72, "#131b19", 24); return f
def costas(c, x, y, h, **p): return pessoa(c, x, y, h, frente=1, **p)
def dois(t, d):
    f = ceu(t, SOL_, (960, 380), (1, .93, .8), .30, .30); q = eio((t - 2.6) / 1.4); 
    for s, col in ((-1, (1, .86, .62)), (1, (.72, .88, 1))): h = aff(HL2, W, H, 300 / 400, tx=s * 34 * q, ty=380 - H / 2); f += h * np.array(col, np.float32) * mix(.32, .46, q)
    brilho(f, 960, 380, 170, (1, .95, .85), .7); brilho(f, 960, 380, 60, (1, 1, .95), 1.2); g = morro(f, 900, 31, "#1b2622", 20); a, _ = silhueta(lambda c: (costas(c, 790, 990, 470, cab=-.04, casaco=.3 * math.sin(t * 1.6), bE=(-.14, .08), bD=(.12, .05)), costas(c, 1130, 990, 450, cab=.04, saia=.5 * math.sin(t * 1.4), bE=(-.12, 0), bD=(.14, -.08))), (.03, .04, .045), (0, 1), (1, .95, .82), .9); return over(f, a)
def dois2(t, d):
    f = dois(t + 6.1, d); l = Layer(W, H); c = l.c; r = np.random.default_rng(3); u = eio((t - .3) / 1.4)
    for s, (hx, hy), col in ((-1, (790, 520), (1, .82, .45)), (1, (1130, 540), (.55, .80, 1))):
        for k in range(7): a = -2.6 + .72 * k * .45 + (s > 0) * .16; X, Y = 960 + s * 34 + 300 * math.cos(a), 380 + 300 * math.sin(a); linha(c, [(X, Y), (mix(X, hx, u), mix(Y, hy, u))], 2.6, (*col, .75)); c.arc(X, Y, 7, 0, 7); c.set_source_rgba(*col, 1); c.fill()
    a = l.arr(); f += cv2.GaussianBlur(a[..., :3], (0, 0), 6) * .6; return over(f, a)
# ================= 6: a sua
AURORA = [(0, "#3d5a78"), (.35, "#93a3a8"), (.6, "#f0c58f"), (.72, "#fbdca8"), (1, "#fbdca8")]
def cell1(t, d):
    f = ceu(t, AURORA, (1560, 560), (1, .80, .48), .34, .24) * .86; brilho(f, 1560, 560, 130, (1, .93, .74), 1.1); f += raios(t, 1560, 560, OURO, .34, 150, 1100, 11); morro(f, 640, 41, "#7d8a80", 46); neblina(f, t, 580, 720, (1, .88, .68), .7); g2 = morro(f, 730, 42, "#4a5a45", 34); x = mix(1330, 930, t / d); g = morro(f, 860, 43, "#2c3a22", 16); l = Layer(W, H); c = l.c; r = np.random.default_rng(9)
    for X in range(-10, W + 20, 7): h = 14 + 24 * r.random(); y = g(X) + 6; c.move_to(X, y); c.line_to(X + r.normal(0, 6) + 2 * math.sin(t * 1.5 + X * .02), y - h); c.set_line_width(2.4); c.set_source_rgb(.20 + .1 * r.random(), .27 + .08 * r.random(), .13); c.stroke()
    over(f, l.arr()); so = Layer(W, H); c = so.c; Y = g(x); c.save(); c.translate(x, Y + 6); c.transform(cairo.Matrix(1, 0, 2.3, -.34, 0, 0)); pessoa(c, 0, 0, 430, chapeu=1, capa=.5, **espelha(passo(t * 4., .27))); c.restore(); sa = cv2.GaussianBlur(so.arr()[..., 3:4], (0, 0), 3); f *= 1 - .55 * (sa if sa.ndim == 3 else sa[..., None])
    a, _ = silhueta(lambda c: esp(c, x, Y + 8, 430, chapeu=1, capa=.6 + .3 * math.sin(t * 4), **passo(t * 4., .27)), (.07, .055, .06), (-1, .5), (1, .86, .56), 1.2, 4); over(f, a)
    for q in range(60): X = (q * 137.5) % W; brilho(f, X, g(X) - 6 - (q * 7) % 22, 9, (1, .97, .85), .5 + .5 * math.sin(t * 3 + q))
    return poeira(f, t, .7)
def espelha(p): return p
def esp(c, x, y, h, **p): c.save(); c.translate(x, 0); c.scale(-1, 1); r = pessoa(c, 0, y, h, **p); c.restore(); return r
def cell2(t, d): u = eio(t / d); return poeira(grama(t, [sombra_de(960 + 5 * math.sin(t * 4), 1400, 330, 1.3, chapeu=1, capa=.5, bal=.03 * math.sin(t * 2), **{k: v for k, v in passo(t * 3 * (1 - u), .14 * (1 - u)).items()})], [(960, 375, eio((t - 2.2) / 1.6))], 1.02 + .03 * u, cy=640 - 60 * (1 - u)), t, .3)
def cell3(t, d): u = eio(t / d); e = eio((t - 3.4) / 1.8); f = grama(t + 5.6, [sombra_de(960, 1700, 420, 1.75, chapeu=1, capa=.5, bE=(-.2 - 1.2 * eio((t - 2.4) / 1.6), .2), bD=(.2 + 1.2 * eio((t - 2.4) / 1.6), -.2))], [(960, 480, 1. + .25 * e)], 1.35 + .05 * u, raio=310); f += raios(t, 960, 480, OURO, .22 * e, 170, 620, 13); return poeira(f, t, .4)
def cell4(t, d): k = [eio((t - 1.6 - .28 * q) / .8) for q in (1, 0, 2, 3)]; X = (330, 750, 1290, 1640); return grama(t, [sombra_de(x, 1350, 400 + 30 * (i % 2), 1.05, chapeu=int(i == 1), casaco=.1 * i, saia=.4 if i == 3 else 0, bE=(-.18, .1), bD=(.18, -.1)) for i, x in enumerate(X)], [(x, 440 + 30 * (i % 2), 1. if i == 1 else k[i]) for i, x in enumerate(X)], 1.02, raio=185)
def gota(t, d):
    f = ceu(t, [(0, "#1c2f1e"), (.6, "#3c5a2c"), (1, "#22351a")], (420, 120), (1, .92, .6), .6, .1, (.6, .8, .4)); f = cv2.GaussianBlur(f, (0, 0), 3)
    for k in range(14): a = k * 1.7; brilho(f, (k * 263) % W, 120 + (k * 97) % 520, 60 + 30 * (k % 3), (.8, 1, .55), .16 + .06 * math.sin(t + a))
    cx, cy, r = 1060, 560, 250; l = Layer(W, H); c = l.c; c.move_to(-40, 930); c.curve_to(500, 800, 1300, 800, 1960, 720); c.line_to(1960, 1100); c.line_to(-40, 1100); c.close_path(); g = cairo.LinearGradient(0, 780, 0, 1080); g.add_color_stop_rgb(0, .42, .62, .22); g.add_color_stop_rgb(1, .10, .20, .06); c.set_source(g); c.fill(); c.move_to(-40, 960); c.curve_to(500, 850, 1300, 850, 1960, 790); c.set_line_width(9); c.set_source_rgba(.75, .9, .45, .5); c.stroke()
    for k in range(20): x = 60 + 95 * k; y = 905 - 70 * math.sin(math.pi * x / 1900) - x * .045; c.move_to(x, y); c.line_to(x + 12 * math.sin(k), y - 46); c.set_line_width(3); c.set_source_rgba(.8, .95, .55, .6); c.stroke()
    over(f, l.arr()); bk = cv2.flip(aff(f, 2 * r, 2 * r, .42, cx, cy - 60), -1); yy, xx = np.mgrid[-1:1:2j * r, -1:1:2j * r].astype(np.float32); d2 = np.sqrt(xx**2 + yy**2); m = np.clip((1 - d2) * r / 2, 0, 1); s = bk * (.75 + .5 * (1 - d2))[..., None] + rgb(np.clip(d2 - .72, 0, 1)**1.5 * 2.2 * (yy > -.3), (.8, 1, .7)) + rgb(np.exp(-((xx + .42)**2 + (yy + .48)**2) / .018) * 1.3, (1, 1, .95)); f[cy - r:cy + r, cx - r:cx + r] = f[cy - r:cy + r, cx - r:cx + r] * (1 - m[..., None]) + s * m[..., None]
    u1, u2, u3 = eio((t - .9) / .9), eio((t - 2.3) / .7), eio((t - 4.2) / 1.3); R_ = Layer(W, H); q = R_.c; q.set_line_cap(cairo.LINE_CAP_ROUND); foco = (1085, 838); dx, dy = .56, .83
    for k in (-2, -1, 0, 1, 2):
        ox, oy = cx + k * 78 * dy, cy - k * 78 * dx; ex, ey = ox - math.sqrt(max(0, r * r - (k * 78)**2)) * dx, oy - math.sqrt(max(0, r * r - (k * 78)**2)) * dy; A = (ex - 700 * dx, ey - 700 * dy)
        if u1 > 0: linha(q, [A, (mix(A[0], ex, u1), mix(A[1], ey, u1))], 8, (1, .94, .70, .9))
        if u2 > 0: linha(q, [(ex, ey), (mix(ex, foco[0], u2), mix(ey, foco[1], u2))], 7, (1, .94, .70, .9))
        if u3 > 0 and k % 2 == 0: w = 1; P = (ex + 22, ey - 14); linha(q, [foco, (mix(foco[0], P[0], cl(u3 * 2)), mix(foco[1], P[1], cl(u3 * 2)))], 5, (1, .62, .30, .95)); z = cl(u3 * 2 - 1); linha(q, [P, (mix(P[0], P[0] - 700 * dx, z), mix(P[1], P[1] - 700 * dy, z))], 5, (1, .62, .30, .95)) if z > 0 else None
    a = R_.arr(); f += up(cv2.GaussianBlur(cv2.resize(a[..., :3], (QW, QH), interpolation=cv2.INTER_AREA), (0, 0), 4)) * .9; over(f, a); brilho(f, *foco, 90, (1, .95, .75), 1.1 * u2); put_text(f, "luz que entra", PLAY_I, 46, 1240, 170, ss(t, 1.2, 1.6), "lm", col=(255, 240, 200)); put_text(f, "luz que volta", PLAY_I, 46, 1240, 232, ss(t, 4.4, 4.8), "lm", col=(255, 180, 120)); return f
def sombra1(t, d):
    hy = 760; f = ceu(t, AURORA, (1640, 125), (1, .80, .48), .28, .20) * .72; brilho(f, 1640, 125, 120, (1, .95, .78), 1.2); l = Layer(W, H); c = l.c; c.rectangle(0, hy, W, H); g = cairo.LinearGradient(0, hy, 0, H); g.add_color_stop_rgb(0, .25, .36, .15); g.add_color_stop_rgb(1, .08, .13, .05); c.set_source(g); c.fill(); r = np.random.default_rng(2)
    for x in range(0, W, 9): c.move_to(x, hy + 4); c.line_to(x + r.normal(0, 5), hy - 10 - 16 * r.random()); c.set_line_width(2.6); c.set_source_rgb(.24 + .1 * r.random(), .36, .14); c.stroke()
    over(f, l.arr()); px, h = 1090, 430; hx, hy_ = px - 6, hy - h * .885; ex, ey = 1640, 125; sl = (hy_ - ey) / (ex - hx) ; sx = hx - (hy - hy_) / max(sl, .01); 
    sx = 250; sol = Layer(W, H); c = sol.c; c.move_to(px, hy + 4); c.line_to(sx, hy + 4); c.line_to(sx, hy + 22); c.line_to(px, hy + 26); c.close_path(); c.set_source_rgba(0, 0, 0, .6); c.fill(); c.save(); c.translate(sx, hy + 13); c.scale(1, .3); c.arc(0, 0, 40, 0, 7); c.restore(); c.fill(); over(f, cv2.GaussianBlur(sol.arr(), (0, 0), 2)); dirx, diry = hx - sx, hy_ - hy; P0_ = (hx + dirx * .92, hy_ + diry * .92); u1, u2 = eio((t - .4) / 1.1), eio((t - 1.6) / 1.4); R_ = Layer(W, H); q = R_.c; q.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-26, 26):
        A = (P0_[0], P0_[1] + k - 14); B = (sx + k * 1.2, hy + 2); 
        if u1 > 0: linha(q, [A, (mix(A[0], B[0], u1), mix(A[1], B[1], u1))], 6, (1, .95, .74, .85))
    if u2 > 0: [linha(q, [(sx + k, hy), (mix(sx + k, hx - 24, u2), mix(hy, hy_ + 4, u2))], 6, (1, .60, .28, 1)) for k in (-14, 14)]
    a = R_.arr(); f += up(cv2.GaussianBlur(cv2.resize(a[..., :3], (QW, QH), interpolation=cv2.INTER_AREA), (0, 0), 4)) * .8; over(f, a); b, _ = silhueta(lambda c: esp(c, px, hy + 8, h, cab=.20, casaco=.15), (.07, .06, .065), (1, .4), (1, .86, .58), 1.1, 4); over(f, b); e = eio((t - 2.9) / 1.2); brilho(f, sx, hy + 6, 190, (1, .95, .7), 1. * e); put_text(f, "seu olho", PLAY_I, 46, 1165, 340, ss(t, 2.2, 2.6), "lm", col=BR); put_text(f, "sombra da cabeça", PLAY_I, 46, 150, 900, ss(t, 3.6, 4.), "lm", col=BR); return f
def sombra2(t, d): q = eio((t - 2.6) / 1.2); r = eio((t - 4.9) / 1.); return poeira(grama(t, [sombra_de(660, 1360, 370, 1.2, casaco=.1, bE=(-.18, .1), bD=(.18, -.1)), sombra_de(1260, 1360, 410, 1.15, saia=.3, bE=(-.18, .1), bD=(.35 + .8 * eio((t - .8) / .8) * (1 - q), .3))], [(660, 420, max(1 - q, r)), (1260, 455, q)], 1.02, raio=235), t, .3)
def nome(t, d): f = grama(t, [sombra_de(1300, 1500, 420, 1.4, casaco=.1)], [(1300, 475, 1.)], 1.1 + .01 * t, raio=260) * .8; f *= up(.42 + .58 * vss(qx, 500, 1150))[..., None]; return poeira(f, t, .4)
def teste2(t, d):
    """A Pipo faz o teste: pequena na grama, com o brilho em volta da própria sombra."""
    f = ceu(t, AURORA, (1500, 260), (1, .80, .50), .30, .22) * .88; brilho(f, 1560, 210, 110, (1, .94, .76), 1.1); hy = 470; morro(f, hy - 30, 51, "#7b8a78", 26); neblina(f, t, hy - 90, hy + 30, (1, .9, .7), .6); g, orv = GRAMA(); M = np.float32([[1, 0, -150], [0, .62, hy - 120]]); G = cv2.warpAffine(g, M, (W, H), borderMode=cv2.BORDER_REFLECT) * 1.55; m = vss(np.arange(H, dtype=np.float32), hy - 12, hy + 14)[:, None, None]; f = f * (1 - m) + G * m * np.array([1, .95, .75], np.float32); px, py = 1130, 690; sx, sy = 560, 865; l = Layer(W, H); c = l.c; c.move_to(px - 34, py - 4); c.line_to(sx + 70, sy - 52); c.line_to(sx + 90, sy + 40); c.line_to(px + 26, py + 6); c.close_path(); c.set_source_rgba(0, 0, 0, .7); c.fill(); c.save(); c.translate(sx + 30, sy - 4); c.rotate(-.30); c.scale(1.35, .62); c.arc(0, 0, 78, 0, 7); c.arc(-26, -72, 34, 0, 7); c.arc(-26, 72, 34, 0, 7); c.restore(); c.fill(); so = cv2.GaussianBlur(l.arr()[..., 3:4], (0, 0), 5); f *= 1 - (so if so.ndim == 3 else so[..., None]); e = eio((t - 1.8) / 1.3); D = np.exp(-(np.sqrt((qx - sx - 20)**2 + ((qy - sy) * 1.7)**2) / 235)**1.7) * e; f *= 1 + 2.6 * up(D)[..., None]; f += rgb(up(D) * .16, (1, .95, .7)); r = np.random.default_rng(4)
    for k in range(420): X, Y = r.random() * W, hy + 30 + (H - hy) * r.random(); v = float(D[min(QH - 1, int(Y) // 4), int(X) // 4]); q = (.18 + 1.5 * v) * (.6 + .4 * math.sin(t * 3 + k)); paste(f, G6 if v < .3 else G14, X - 7, Y - 7, q, True)
    u = cl((t - 3.7) / .5); pipo(f, px, py, 150, t, (1, .93, .82), 46 * 4 * u * (1 - u), .10 * math.sin(math.pi * cl((t - 3.45) / .25)), sombra=.0); return poeira(f, t, .5)
def final1(t, d):
    f = np.zeros((H, W, 3), np.float32); w = W // 3; P = [heroi(t, .5 + .3 * t / d, 1., .98, 960, 690), poeira(poe(studio(t, 960, 540, OURO, .24), varre(MOEDA(), .1 + .8 * t / d, .3, .8, .55), 960, 540, .56 + .01 * t), t, .4), poe(studio(t, 960, 540, OURO, .22), varre(_med(), .1 + .8 * t / d, .3, .8, .55), 960, 540, .58 + .01 * t)]
    for k, p in enumerate(P): e = eio((t - .9 * k - .1) / .7); f[:, k * w:(k + 1) * w] = p[:, 960 - w // 2:960 + w // 2] * e
    f[:, w - 3:w + 3] = 0; f[:, 2 * w - 3:2 * w + 3] = 0; return f
def final2(t, d): X = (220, 520, 830, 1120, 1420, 1720); return poeira(grama(t, [sombra_de(x, 1330, 420 + 46 * ((i * 7) % 3), .86 + .06 * ((i * 5) % 3), casaco=.1 * (i % 3), saia=.4 * (i % 3 == 1), chapeu=int(i == 3), bE=(-.18, .1), bD=(.18, -.1)) for i, x in enumerate(X)], [(x, 455 + 46 * ((i * 7) % 3), eio((t - .4 - .3 * i) / .9)) for i, x in enumerate(X)], 1.06 - .012 * t, raio=140), t, .5)
def arte_luz(t, d): return arte(A_LUZ(), t, d, 1.0, 1.06, (960, 540), (960, 520), .06, .95)
_e = np.random.default_rng(8); EST = [(_e.random() * W, _e.random() * 760, _e.random()**3, _e.random() * 6) for _ in range(330)]
def proximo(t, d):
    f = ceu(t, [(0, "#050a1a"), (.5, "#0f2140"), (.8, "#2b3a5c"), (1, "#3c4668")], (1330, 330), (.6, .75, 1), .35, .16, (.7, .8, 1))
    for x, y, b, p in EST: paste(f, G6, x - 7, y - 7, (.25 + .9 * b) * (.7 + .3 * math.sin(t * 2 + p)), True)
    h = aff(HL2, W, H, 215 / 400, tx=1330 - W / 2, ty=330 - H / 2); f += h * .30; brilho(f, 1330, 330, 150, (.85, .92, 1), .9); brilho(f, 1330, 330, 50, (1, 1, 1), 1.2); q = (t - 2.2) % 3.4
    if 0 < q < .7: u = q / .7; x, y = 380 + 420 * u, 130 + 170 * u; l = Layer(W, H); g = cairo.LinearGradient(x - 170, y - 69, x, y); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(1, 1, 1, 1, math.sin(math.pi * u)); l.c.move_to(x - 170, y - 69); l.c.line_to(x, y); l.c.set_source(g); l.c.set_line_width(4); l.c.stroke(); over(f, l.arr())
    g = morro(f, 840, 61, "#0c1220", 26); px = 1500; py = g(px) + 6; fim = d - 1.15; u = cl((t - fim) / .42); pu, pisca = 0, False; aponta = eio((t - 1.2) / .7); pipo(f, px - 40 * aponta, py, 128, t, (.70, .78, 1), pu, .10 * math.sin(math.pi * cl((t - fim + .22) / .22)), pisca, rot=-.16 * aponta)
    if pisca: [brilho(f, px + (70 + 60 * u) * math.cos(k * .7), py - 70 - pu + (60 + 50 * u) * math.sin(k * .7), 16, (1, .92, .7), 1.4 * (1 - u)) for k in range(9)]
    a, _ = silhueta(lambda c: costas(c, 1180, g(1180) + 8, 210, cab=-.08, casaco=.2 * math.sin(t * 1.7)), (.03, .04, .07), (0, 1), (.65, .78, 1), .9); over(f, a); return f
# ================= transição de capítulo: a marca Eco da Pipo na cor do capítulo que vem
TR = 2.1; COR = {1: (.42, .66, 1.), 2: (1., .60, .18), 3: (.98, .27, .18), 4: (1., .76, .28), 5: (.38, .80, 1.), 6: (.62, .95, .38)}
@functools.lru_cache(80)
def _eco(i, c):
    a = cv2.cvtColor(cv2.imread(f"/tmp/la/eco/f{i:03d}.png", -1), cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255; mx, mn = a[..., :3].max(2), a[..., :3].min(2); s = np.clip((mx - mn) / np.maximum(mx, .01) * 1.6 - .25, 0, 1)[..., None]; a[..., :3] = a[..., :3] * (1 - s) + mx[..., None] * np.array(COR[c], np.float32) * s
    a[..., :3] *= a[..., 3:4]; return cv2.resize(a, (560, 560), interpolation=cv2.INTER_CUBIC)
def transicao(t, c, titulo):
    """Fundo na cor do capítulo, marca da Pipo ao centro (ecos, estouro, pipoca) e o nome do capítulo embaixo."""
    col = COR[c]; p = ss(t, 0, .25) * (1 - ss(t, TR - .22, TR)); f = studio(t + c * 7, 960, 420, col, .46, 820, tuple(.03 + .05 * v for v in col)); k = eio((t - .85) / .35); f += raios(t, 960, 400, col, .55 * k * (1 - .5 * ss(t, 1.2, 2.)), 200, 1000, 12)
    poe(f, _eco(min(69, 1 + int(t * 30 * 66 / 63 * .97)), c), 960, 400, 1. + .05 * eio(t / TR)); put_text(f, str(c), PLAY_I, 80, 960, 716, ss(t, .30, .6), col=tuple(int(255 * min(1, v * 1.1 + .1)) for v in col)); put_text(f, titulo.upper(), BLACK, 74, 960, 824 + 24 * (1 - eio((t - .3) / .5)), ss(t, .35, .7), col=BR); poeira(f, t, .6, col=col); return f * p
@functools.lru_cache(None)
def _pipog(p): return pipo_sprite(330, pisca=p)
FQ = [1.16, 1.49, 3.25, 5.8]
def fecho(t, d):
    """A Pipo de perto na noite; coração, seguir e balão saltam na palavra do narrador."""
    f = ceu(t + 8, [(0, "#0a1230"), (.5, "#1c2f63"), (.8, "#4a4478"), (1, "#5a4a78")], (1330, 250), (.7, .75, 1), .35, .18, (.75, .8, 1))
    for x, y, b, p in EST: paste(f, G6, x - 7, y - 7, (.25 + .9 * b) * (.7 + .3 * math.sin(t * 2 + p)), True)
    f += aff(HL2, W, H, 200 / 400, tx=1430 - W / 2, ty=270 - H / 2) * .30; brilho(f, 1430, 270, 140, (.85, .92, 1), .85); brilho(f, 1430, 270, 46, (1, 1, 1), 1.2); g = morro(f, 850, 61, "#10172b", 22)
    px = 1430; py = g(px) + 10; fim = d - 1.15; u = cl((t - fim) / .42); pisca = 0 < u < 1; h = 330; pul = 90 * 4 * u * (1 - u); jo = sum(34 * abs(math.sin(math.pi * cl((t - q) / .42))) * (0 < t - q < .42) for q in FQ[:3]); am = .10 * math.sin(math.pi * cl((t - fim + .22) / .22)); s = _pipog(pisca).copy(); s[..., :3] *= np.array([.88, .90, 1.], np.float32); sq = 1 + .016 * math.sin(t * 2.2) - am; l = Layer(460, 90); l.c.translate(230, 45); l.c.scale(1, .16); l.c.arc(0, 0, 150 * (1 - .3 * min(1, (pul + jo) / 90)), 0, 7); l.c.set_source_rgba(0, 0, 0, .5); l.c.fill(); paste(f, cv2.GaussianBlur(l.arr(), (0, 0), 5), px - 230, py - 50)
    s = cv2.resize(s, (int(s.shape[1] * (2 - sq)), int(s.shape[0] * sq)), interpolation=cv2.INTER_AREA); inc = -.07 * eio((t - .8) / .6) + .07 * eio((t - FQ[2] + .3) / .5) * 1.0 + .03 * math.sin(t * 1.6); poe(f, s, px, py - pul - jo - s.shape[0] / 2 + 4, 1., 1., inc)
    if pisca: [brilho(f, px + (170 + 120 * u) * math.cos(k * .7), py - 170 - pul + (150 + 100 * u) * math.sin(k * .7), 26, (1, .9, .6), 1.5 * (1 - u)) for k in range(9)]
    l = Layer(W, H); c = l.c; T_ = []
    for k, (em, cor, tx, sb) in enumerate(((FQ[0], (.96, .30, .36), "CURTE", "se você gostou"), (FQ[1] + .1, (1, .78, .30), "SEGUE", "o PipoPop"), (FQ[2], (.36, .72, 1), "COMENTA", "que tema você quer ver"))):
        e_ = eob((t - em) / .4, 1.5) if t > em else 0; y = 260 + 200 * k
        if e_ <= 0: continue
        c.save(); c.translate(240, y); c.scale(e_, e_); c.arc(0, 0, 74, 0, 7); c.set_source_rgb(*cor); c.fill(); c.set_source_rgb(1, 1, 1)
        if k == 0: c.move_to(0, 38); c.curve_to(-62, -4, -38, -50, 0, -18); c.curve_to(38, -50, 62, -4, 0, 38); c.fill()
        elif k == 1: c.rectangle(-32, -7, 64, 14); c.rectangle(-7, -32, 14, 64); c.set_source_rgb(.12, .10, .16); c.fill()
        else: c.arc(0, -6, 36, .75 * math.pi, 2.35 * math.pi); c.line_to(-30, 40); c.close_path(); c.fill()
        c.restore(); T_.append((tx, sb, y, ss(t, em + .05, em + .3)))
    a = l.arr(); f += up(cv2.GaussianBlur(cv2.resize(a[..., :3], (QW, QH), interpolation=cv2.INTER_AREA), (0, 0), 8)) * .30; over(f, a)
    for tx, sb, y, al in T_: put_text(f, tx, BLACK, 74, 350, y - 22, al, "lm", col=BR); put_text(f, sb, PLAY_I, 44, 353, y + 44, al, "lm", col=AM)
    return poeira(f, t, .5, col=(.8, .85, 1))
