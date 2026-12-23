"""Capítulos 0 a 3."""
from base import *; from base import _png
def linha(c, pts, w, col): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.set_line_width(w); c.set_source_rgba(*col); c.stroke()
# ================= heroi: busto coroado em 3D
def heroi(t, u, luz=1., z=1.12, x=1010, y=640, rk=.55, fr=None, quente=1.):
    f = studio(t, x, 420, OURO, .34 * luz, 720); f += raios(t, x, 300, OURO, rk * luz, 150, 980, 9)
    b = seq3d("orb", 59 * cl(u) if fr is None else fr, key=1.9 * luz, rim=1.5 * (.35 + .65 * luz), ck=(1, .93, .82)); poe(f, b, x, y, z); brilho(f, x, 285, 420, OURO, .30 * luz); return poeira(f, t, .55 * luz + .1)
def hero1(t, d): return heroi(t, t / 6.3, eio((t - .2) / 2.2), 1.06 + .02 * t)
def hero2(t, d): return heroi(t + 2.8, (t + 2.8) / 6.3, 1., 1.06 + .02 * (t + 2.8), rk=.55 + .3 * eio(t / 1.5))
A_AURA, A_HELIO, A_HALO, A_LUZ = [lambda n=n: foto(AR + f"cena_{n}_1920x1080.png") for n in ("aura", "helio", "halo", "luz")]
def arte(a, t, d, s0, s1, c0, c1, sweep=.35, gan=1.):
    u = eio(t / d) * .5 + .5 * t / d; f = tela(a, mix(c0[0], c1[0], u), mix(c0[1], c1[1], u), mix(s0, s1, u)); X = np.arange(QW, dtype=np.float32)[None] * 4 + .4 * np.arange(QH, dtype=np.float32)[:, None] * 4
    return f * gan * (1 - .12 + sweep * up(np.exp(-((X - mix(-300, 2700, t / d)) / 330)**2))[..., None])
FLASH = {"arte_aura": lambda d: (d - 1.15, d + 1), "arte_halo": lambda d: (2.55, 3.6)}
def flash(n, t, d): a, b = FLASH[n](d); return a <= t < b
def arte_aura(t, d):
    """O busto vira placar de jogo; no fim da fala a estampa AURA corta seco, curta, para quem quiser pausar."""
    if flash("arte_aura", t, d): return tela(A_AURA(), 960, 540, 1.0 + .02 * (t - d + 1.15))
    f = heroi(t + 6.1, 1., 1., 1.18 + .05 * t, rk=.6); q = eio((t - .3) / 1.1); g = f.mean(2, keepdims=True) * np.array([.62, .74, 1.05], np.float32); f = f * (1 - .7 * q) + g * .7 * q
    for k, (x, y, s_) in enumerate(((560, 420, 84), (1480, 340, 84), (470, 700, 84), (1500, 640, 130))): mil(f, "+100" if k < 3 else "+1000", x, y, s_, t - .5 - .45 * k, sobe=60)
    return f
def moeda_close(t, d, luz=1.): return poe(studio(t, 960, 540, OURO, .22), varre(pm(cv2.imread(MU + "ptol_0.png", -1)), (t / d) * 1.1 - .05, .25, 1.0 * luz, .42), 960, 540, 1.02 + .03 * t)
def mosaico(t, seed=3, cor=(1, .72, .28), tam=26):
    """Parede de pastilhas de ouro: cada uma inclinada de um jeito, brilha quando a luz passa."""
    if not hasattr(mosaico, "m"):
        r = np.random.default_rng(seed); gy, gx = np.mgrid[0:H // tam + 2, 0:W // tam + 2]; n = gx.size; m = Layer(W, H); c = m.c; N = np.zeros((H, W, 2), np.float32); ids = Layer(W, H); lum = r.random(n)
        idn = np.zeros((H, W), np.int32)
        for k, (a, b) in enumerate(zip(gx.ravel(), gy.ravel())):
            x, y = a * tam + (b % 2) * tam * .3 - 8 + r.random() * 3, b * tam - 8 + r.random() * 3; q = [(x + 1 + r.random() * 2, y + 1 + r.random() * 2), (x + tam - 2 - r.random() * 2, y + 1 + r.random() * 2), (x + tam - 2 - r.random() * 2, y + tam - 2 - r.random() * 2), (x + 1 + r.random() * 2, y + tam - 2 - r.random() * 2)]
            cv2.fillPoly(idn, [np.array(q, np.int32)], k + 1)
        nx, ny = r.normal(0, .55, n + 1).astype(np.float32), r.normal(0, .55, n + 1).astype(np.float32); al = np.concatenate([[0], .55 + .45 * lum]).astype(np.float32); mosaico.m = (nx[idn], ny[idn], al[idn] * (idn > 0), cv2.GaussianBlur((idn > 0).astype(np.float32), (0, 0), .8), idn)
    return mosaico.m
def ouro_vivo(t, lx, ly, amb=.16, k=1.35, cor=(1., .70, .27)):
    nx, ny, al, m, _ = mosaico(t); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dx, dy = (lx - xx) / 700, (ly - yy) / 700; r2 = dx * dx + dy * dy
    s = np.exp(-((dx * .8 - nx)**2 + (dy * .8 - ny)**2) / .16) * np.exp(-r2 * .9); return rgb(al * (amb * (.4 + .6 * np.exp(-r2)) + k * s) * m, cor) + rgb((1 - m) * .03, (1, .8, .6))
def perfil(t, coroa=True, key=1.6, rim=1.2, x=960, y=640, z=.80, ck=(1, .92, .8), cr=(1, 1, 1), fill=0., cf=(1, 1, 1)): return poe
def relampago(t, d):
    a, b = 1.9, 3.9
    if t < a: f = moeda_close(t, 2.2); f *= .55 + .45 * min(1, t / .5)
    elif t < b:
        q = t - a; f = studio(t, 1000, 500, (1, .3, .12), .42); f += raios(t, 1000, 380, (1, .42, .15), .4, 130, 900, 8); poe(f, luz3d("perfil_c", 1.9, .1, 1.8, ck=(1, .62, .4), cr=(1, .45, .2)), 1000, 610, .84 + .02 * q); poeira(f, t, .8, 80, (1, .5, .2), -60)
    else: q = t - b; f = ouro_vivo(t, mix(300, 1700, q / (d - b)), 430)
    return f
SUN_D = [(0, "#1b3556"), (.45, "#4f7596"), (.72, "#c79a78"), (.80, "#e8b98a"), (1, "#e8b98a")]
HL2, HD2 = halo_layer(1500, 400); 
def ceu_halo(t, x, y, R, stops, hs=1., sol=1., dark=.30, nuv=.32, col=(1, .86, .62)):
    f = ceu(t, stops, (x, y), col, .34 * sol, nuv * .85, r=380); z = R / 400; h = aff(HL2, W, H, z, tx=x - W / 2, ty=y - H / 2); dk = aff(HD2, W, H, z, tx=x - W / 2, ty=y - H / 2); f *= 1 - (dk * dark * hs)[..., None]
    f += h * hs * .50 * (.6 + .8 * up(smoke(t, 14, 1., SM2))[..., None]); brilho(f, x, y, 200, (1, .93, .8), .75 * sol); brilho(f, x, y, 74, (1, 1, .95), 1.3 * sol); return f
def morro(f, y, seed, col, amp=60, luz=None):
    xs = np.arange(-180, W + 300, 60); r = np.random.default_rng(seed); ys = y + amp * (np.sin(xs * .0031 + seed) * .6 + np.sin(xs * .0083 + seed * 2) * .3) + r.normal(0, 3, len(xs)); l = Layer(W, H); c = l.c; path(c, [(-300, H + 200)] + list(zip(xs - 30, ys)) + [(W + 400, H + 200)]); c.set_source_rgb(*map(float, hexc(col))); c.fill(); over(f, l.arr()); return lambda X: float(np.interp(X, xs - 30, ys))
def ceu_teaser(t, d):
    f = ceu_halo(t, 960, 430, 330, SUN_D, eio((t - .3) / 1.8)); g = morro(f, 900, 3, "#1a1d28", 40); a, _ = silhueta(lambda c: pessoa(c, 960, g(960) + 6, 190, cab=-.12, casaco=.2 + .15 * math.sin(t * 2)), (.05, .05, .08), (0, 1), (1, .85, .6), .9); return over(f, a)
# ---------- grama com orvalho
def _grama():
    r = np.random.default_rng(4); w, h = W + 300, H + 200; a = np.zeros((h, w, 3), np.float32); l = Layer(w, h); c = l.c; c.set_source_rgb(.05, .085, .035); c.paint(); orv = []
    for k in range(9500):
        y = h * (k / 9500)**.8; p = .25 + .95 * y / h; x = r.random() * w; hh = (26 + 60 * r.random()) * p; dx = r.normal(0, 13) * p; v = .55 + .6 * r.random(); am = r.random()
        c.move_to(x - 2.4 * p, y); c.curve_to(x - 1.5 * p, y - hh * .5, x + dx * .4, y - hh * .8, x + dx, y - hh); c.curve_to(x + dx * .4 + 2 * p, y - hh * .75, x + 2.4 * p, y - hh * .4, x + 2.4 * p, y); c.set_source_rgb((.20 + .15 * am) * v, (.27 + .05 * am) * v, (.13 + .03 * am) * v); c.fill()
        if r.random() < .34: orv.append((x + dx * .8, y - hh * .8, p * (1.6 + 1.8 * r.random()), r.random() * 6.28))
    return l.arr()[..., :3], orv
@functools.lru_cache(None)
def GRAMA(): return _grama()
def grama(t, sombras, glow_em, z=1., cx=None, cy=None, brilho_k=1., raio=250, orv_k=1., tinta=(1., .93, .74)):
    """Gramado visto de cima. sombras: lista de (x, y_pes, y_cabeca, larg, fase). glow_em: [(x, y, força)]."""
    g, orv = GRAMA(); gw, gh = g.shape[1], g.shape[0]; cx = gw / 2 if cx is None else cx; cy = gh / 2 if cy is None else cy; f = aff(g, W, H, z, cx, cy, border=cv2.BORDER_REFLECT) * np.array(tinta, np.float32) * 1.02
    l = Layer(QW, QH); c = l.c; c.scale(.25, .25); c.set_source_rgba(0, 0, 0, 1)
    for s in sombras: s(c)
    sh = cv2.GaussianBlur(l.arr()[..., 3], (0, 0), 1.5); f *= (1 - .86 * up(sh))[..., None]
    D = np.zeros((QH, QW), np.float32)
    for x, y, k in glow_em: D += k * np.exp(-((np.sqrt((qx - x)**2 + ((qy - y) * 1.1)**2)) / raio)**1.7)
    luz_ = up(D * (1 - .72 * sh)); f *= 1 + 2.9 * brilho_k * luz_[..., None]; f += rgb(luz_ * .24 * brilho_k, (1, .95, .74))
    for x, y, p, fa in orv:
        X, Y = W / 2 + (x - cx) * z, H / 2 + (y - cy) * z
        if 0 < X < W and 0 < Y < H:
            v = float(D[int(Y) // 4, int(X) // 4]); s_ = 1 - .8 * float(sh[int(Y) // 4, int(X) // 4]); q = orv_k * (.16 * s_ * (.5 + .5 * math.sin(t * 2 + fa)) + 1.35 * v * brilho_k * (.7 + .3 * math.sin(t * 3.4 + fa)))
            if q > .05: G = G6 if p * z < 2.4 else G14; paste(f, G, X - G.shape[0] / 2, Y - G.shape[0] / 2, q * (1 - .75 * float(sh[int(Y) // 4, int(X) // 4])), True)
    return f
def sombra_de(x, yp, yc, esc=1., chapeu=0, t=0., bal=0., **k):
    """Sombra comprida no chão: a figura desenhada esticada, cabeça para cima do quadro."""
    def fn(c): c.save(); c.translate(x, yp); c.transform(cairo.Matrix(1, 0, bal, 1, 0, 0)); c.scale(1, (yp - yc) / (620 * esc)); pessoa(c, 0, 0, 620 * esc, chapeu=chapeu, **k); c.restore()
    return fn
def grama_teaser(t, d): return poeira(grama(t, [sombra_de(960, 1420, 300, 1.55, bE=(-.2, .1), bD=(.2, -.1), casaco=.1)], [(960, 370, eio((t - .6) / 2.2))], 1. + .012 * t), t, .3)
# ================= 1: o placar
def cartao_tela(k, w=330, h=440):
    im = [lambda: _t(foto(AR + "cena_aura_1920x1080.png"), 960, 420), lambda: _t(cv2.cvtColor(cv2.imread(MU + "ptol.jpg"), cv2.COLOR_BGR2RGB).astype(np.float32) / 255, 820, 800, 1000), lambda: ouro_vivo(0, 700, 400)[200:200 + h, 500:500 + w], lambda: _t(foto(AR + "cena_helio_1920x1080.png"), 960, 640), lambda: _t(foto(AR + "cena_halo_1920x1080.png"), 960, 470, 760)][k % 5](); return cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA)
def _t(a, cx, cy, h=820): w = int(h * .75); return a[max(0, cy - h // 2):cy + h // 2, max(0, cx - w // 2):cx + w // 2]
@functools.lru_cache(None)
def FEED(): return np.vstack([np.vstack([cartao_tela(k), np.full((22, 330, 3), .04, np.float32)]) for k in range(5)] * 2)
def celular(t, d):
    f = studio(t, 1200, 520, AZUL, .30, 640); x, y = 1220, 560; rot = .10 - .02 * t; fe = FEED(); esc = 1.55; pos = [0, 1, 2, 3, 4]; v = sum(eio((t - .5 - k * .85) / .45) for k in range(5)) * 462; brilho(f, x, y - 60, 620, AZUL, .35)
    tw, th = 330, 640; sc = fe[int(v) % (fe.shape[0] - th):][:th]; l = Layer(tw + 40, th + 40); c = l.c; r = 44; q = lambda x0, y0, w, h, r: (c.new_path(), c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi), c.arc(x0 + w - r, y0 + r, r, 1.5 * math.pi, 0), c.arc(x0 + w - r, y0 + h - r, r, 0, .5 * math.pi), c.arc(x0 + r, y0 + h - r, r, .5 * math.pi, math.pi), c.close_path())
    q(2, 2, tw + 36, th + 36, 46); c.set_source_rgb(.10, .11, .14); c.fill_preserve(); c.set_line_width(2.5); c.set_source_rgb(.45, .5, .6); c.stroke(); a = l.arr(); mk = Layer(tw, th); c = mk.c; q(0, 0, tw, th, 30); c.fill(); m = mk.arr()[..., 3:4]; a[20:20 + th, 20:20 + tw, :3] = a[20:20 + th, 20:20 + tw, :3] * (1 - m) + sc * m; poe(f, a, x, y, esc * (.94 + .015 * t), rot=rot)
    for k in range(4): mil(f, "+100", x + 400 + 60 * (k % 2), y + 60 - 150 * k, 62, t - .7 - .85 * k, sobe=90)
    return poeira(f, t, .3, col=AZUL)
RIO = [(0, "#223047"), (.35, "#5b5f70"), (.52, "#d59a68"), (.60, "#f0c08a"), (1, "#f0c08a")]
def rio(t, hy=560, sx=1350):
    f = ceu(t, RIO, (sx, hy - 90), (1, .72, .40), .75, .22); brilho(f, sx, hy - 90, 120, (1, .95, .8), 1.3); return f
def mata(f, hy, seed=5, dx=0., col=(.07, .085, .10), n=70, alt=90):
    r = np.random.default_rng(seed); l = Layer(W, H); c = l.c; c.set_source_rgb(*col)
    for k in range(n * 9): x = (r.random() * (W + 300) + dx) % (W + 300) - 150; h = alt * (.55 + .30 * math.sin(x * .011) + .22 * math.sin(x * .031 + 1)) * r.random()**.5; q = 5 + 13 * r.random(); c.arc(x, hy - h, q, 0, 7); c.fill(); c.rectangle(x - q * .8, hy - h, q * 1.6, h); c.fill()
    c.rectangle(0, hy - 14, W, 16); c.fill(); return over(f, l.arr())
def barco(c, x, y, L, t, n=11, dir_=1, danca=True, so_remo=False):
    """Canoa comprida; remadores em sincronia; figura na proa. L = comprimento em px."""
    e = L / 1500; bob = 5 * e * math.sin(t * 2.1); c.save(); c.translate(x, y + bob); c.rotate(.006 * math.sin(t * 2.1 + 1)); c.scale(e * dir_, e)
    c.move_to(-760, -52); c.curve_to(-700, 6, -560, 26, 0, 26); c.curve_to(520, 26, 690, 4, 800, -92); c.curve_to(700, -34, 520, -14, 0, -12); c.curve_to(-520, -14, -690, -26, -760, -52); c.fill()
    ph = t * 5.2; s = math.sin(ph)
    for k in range(n):
        px = -590 + k * 98; inc = .22 + .20 * s; ox, oy = px + 105 * math.sin(inc), -14 - 105 * math.cos(inc); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(px, -10); c.line_to(ox, oy); c.set_line_width(40); c.stroke(); c.arc(ox + 14, oy - 36, 19, 0, 7); c.fill()
        ma = (ox + 48 + 26 * s, oy + 34 + 10 * math.cos(ph)); mb = (ox + 26 + 20 * s, oy - 16 + 8 * math.cos(ph)); c.move_to(ox, oy + 8); c.line_to(*ma); c.move_to(ox, oy + 4); c.line_to(*mb); c.set_line_width(13); c.stroke(); dx, dy = ma[0] - mb[0], ma[1] - mb[1]; pa = (ma[0] + dx * 1.35 - 34 * s, ma[1] + dy * 1.75 + 12); c.move_to(*mb); c.line_to(*pa); c.set_line_width(7); c.stroke(); c.save(); c.translate(*pa); c.rotate(math.atan2(pa[1] - mb[1], pa[0] - mb[0])); c.scale(1.9, 1); c.arc(4, 0, 13, 0, 7); c.restore(); c.fill()
    r = None
    if danca: b = t * 3.1; r = pessoa(c, 742, -66, 205, inc=.03 * math.sin(b), cab=.05 * math.sin(b * .5), bE=(-1.15 + .55 * math.sin(b), .5 * math.cos(b)), bD=(1.15 + .55 * math.sin(b + 2.2), -.5 * math.cos(b + 2.2)), pE=(-.16 - .04 * math.sin(b), .10), pD=(.16 + .04 * math.sin(b), .10))
    c.restore(); return (x + dir_ * e * 745, y + bob - 200 * e) if r else None
def respingo(f, x, y, L, t, k=.5):
    r = np.random.default_rng(int(t * 5.2 / 6.283) + 7); u = (t * 5.2 / 6.283) % 1
    for i in range(50): px = x + (r.random() - .45) * L * .8; vy = 60 + 130 * r.random(); q = u * .9; paste(f, G6, px + 40 * q * (r.random() - .7) - 7, y - vy * q + 190 * q * q - 7, k * (1 - u) * r.random(), True)
    return f
def cena_barco(t, x, y, L, hy=560, sx=1350, halo=0., n=11, fundo=0.):
    f = rio(t, hy, sx); mata(f, hy, dx=-8 * t - fundo, alt=70); neblina(f, t, hy - 70, hy + 60, (1, .82, .62), .55); C = {}
    a, _ = silhueta(lambda c: C.setdefault("p", barco(c, x, y, L, t, n)), (.03, .032, .045), (-1, .6), (1, .75, .45), .9); p = C["p"]
    if halo > 0: f += raios(t, p[0], p[1], OURO, .75 * halo, L * .03, L * .32, 9); brilho(f, p[0], p[1], L * .16, OURO, .7 * halo)
    # reflexo: mar() espelha só o fundo; o barco entra refletido por cima
    mar(f, hy, t, (.10, .10, .13), .72, 8, sx, (1, .72, .42), .55); yy = y + 24 * L / 1500; ref = a[::-1]; M = np.float32([[1, 0, 6 * math.sin(t * 3)], [0, .55, yy + 4 - .55 * (H - 1 - yy)]]); q = cv2.warpAffine(ref, M, (W, H)); q[:int(yy)] = 0; over(f, cv2.blur(q, (9, 3)), .62); over(f, a); respingo(f, x, yy + 6, L, t); return f, p
def barco1(t, d): return cena_barco(t, mix(560, 1010, t / d), 800, 1180)[0]
def barco2(t, d): return cena_barco(t + 5, mix(560, 660, t / d), 880, 2500, 500, 1500, fundo=300)[0]
def barco3(t, d):
    f, p = cena_barco(t + 9.4, mix(150, 60, t / d), 930, 2700, 470, 1500, eio((t - .9) / 1.2), fundo=500); mil(f, "+1000", p[0] - 470, p[1] - 60, 120, t - 2.0); return f
def bola(f, x, y, r, a=1.):
    l = _bola(int(r)); return paste(f, l, x - l.shape[1] / 2, y - l.shape[0] / 2, a)
@functools.lru_cache(None)
def _bola(r):
    l = Layer(2 * r + 4, 2 * r + 4); c = l.c; g = cairo.RadialGradient(r * .7, r * .6, r * .1, r, r, r); g.add_color_stop_rgb(0, 1, .95, .7); g.add_color_stop_rgb(.45, .98, .74, .28); g.add_color_stop_rgb(1, .42, .22, .05); c.arc(r + 2, r + 2, r, 0, 7); c.set_source(g); c.fill(); return l.arr()
def chao(f, y, col=(.05, .055, .075), luzx=960, k=.22, lc=OURO):
    g = vss(qy, y - 3, y + 3); d = np.exp(-((qx - luzx) / 620)**2) * np.exp(-np.maximum(qy - y, 0) / 190); a = up(g)[..., None]; f *= 1 - a; f += a * (np.array(col, np.float32) + up(rgb(d * k, lc))); return f
def farmar(t, d):
    f = chao(studio(t, 960, 420, OURO, .26, 700), 800, luzx=960); T_ = .38; n = int(max(0, (t - .3) / T_)); u = max(0, (t - .3) / T_ - n) if t > .3 else 0; px = 560
    # pilha: cada bola apoiada nas de baixo
    pos = []; r = 36; base = 6
    for lin in range(base): pos += [(1180 + (k - (base - 1 - lin) / 2) * 2 * r, 800 - r - lin * r * 1.74) for k in range(base - lin)]
    for k, (x, y) in enumerate(pos[:n]): 
        q = cl((t - .3 - (k + 1) * T_) / .30)
        if q < 1: X, Y = mix(px, x, q), mix(720, y, q) - 300 * 4 * q * (1 - q) * .8
        else: X, Y = x, y
        bola(f, X, Y, r)
    pul = 105 * 4 * u * (1 - u) if t > .3 and n < len(pos) else 0; pipo(f, px, 800, 118, t, (1, .95, .85), pul, .16 * max(0, 1 - 8 * min(u, 1 - u)) if t > .3 else 0); put_text(f, "+%d" % (10 * min(n, len(pos))), BLACK, 92, px, 560 - 0, ss(t, .3, .6), col=AM); return poeira(f, t, .4)
def presenca(t, d):
    f = np.zeros((H, W, 3), np.float32); ab = eio((t - .3) / 1.5); x0, x1, y0, y1 = 820, 1100, 250, 800; s = smoke(t, 14); X = np.abs(qx - 960); f = up(rgb(.03 + .035 * s, (.6, .7, 1.)))
    fr = ab; ld = np.clip((qy - y1) / 280, 0, 1); hw = 140 * fr * (1 + 2.6 * ld); beam = vss(hw - X, -26, 26) * (qy > y1) * (1 - .55 * ld) * ab; vol = np.exp(-np.maximum(X - 140 * fr, 0) / 150) * np.exp(-np.abs(qy - 520) / 420) * .35 * ab * (.6 + .8 * s); f = chao(f, y1, (.028, .032, .045), k=0); f += up(rgb(beam * .75, OURO) + rgb(vol, OURO))
    l = Layer(W, H); c = l.c; c.rectangle(x0 - 26, y0 - 26, x1 - x0 + 52, y1 - y0 + 26); c.set_source_rgb(.07, .06, .06); c.fill(); g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, 1, .92, .74); g.add_color_stop_rgb(1, 1, .78, .46); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    w = (x1 - x0) * (1 - .86 * fr); c.move_to(x0, y0); c.line_to(x0 + w, y0 - 20 * fr); c.line_to(x0 + w, y1 + 34 * fr); c.line_to(x0, y1); c.close_path(); c.set_source_rgb(.10, .085, .08); c.fill(); over(f, l.arr()); brilho(f, 960, 520, 520, OURO, .42 * ab)
    q = eio((t - 2.1) / 2.6)
    if t > 2.1:
        h = mix(400, 600, q); y = mix(800, 905, q); a, _ = silhueta(lambda c: pessoa(c, 990, y, h, casaco=.3 * math.sin(t * 4), **passo(t * 4.6, .20 * (1 - q) + .02)), (.015, .014, .02), None); e = cv2.GaussianBlur(a[..., 3], (0, 0), 5); f += rgb(np.clip(e - a[..., 3], 0, 1) * 1.6, OURO); over(f, a, ss(t, 2.1, 2.25))
    return poeira(f, t, .6 * ab + .1)
def palco(t, cx=960, k=.30, col=OURO):
    f = studio(t, cx, 430, col, k, 640); f = chao(f, 860, luzx=cx, k=.30, lc=col); X = np.abs(qx - cx); w = 60 + (qy) * .32; f += up(rgb(np.clip(1 - X / w, 0, 1)**1.2 * .18 * (qy < 860) * (.6 + .8 * smoke(t, 20)), col)); return f
def placar1(t, d):
    f = palco(t, 960); x = mix(620, 960, eob(t / 2.4, 0) if t < 2.4 else 1); an = t < 2.2; p = passo(t * 5.0, .34) if an else dict(bE=(-.16, .1), bD=(.16, -.1)); q = eio((t - 1.9) / 1.); f += raios(t, 960, 420, OURO, .55 * q, 130, 700, 9)
    a, _ = silhueta(lambda c: pessoa(c, x, 868, 560, casaco=.5 + .5 * math.sin(t * 3.2), cab=.0, **p), (.02, .022, .03), (-.5, 1), OURO, 1.); over(f, a); mil(f, "+1000", 1370, 420, 150, t - 2.2); return poeira(f, t, .6)
def tapete(c, x=1000, y0=858, y1=930, w0=300, w1=372):
    """Tapete azul-petróleo em perspectiva, com listras claras, barra e franja nas pontas."""
    P = lambda u, v: (x + u * mix(w0, w1, v), mix(y0, y1, v))
    def faixa(u0, u1, v0, v1, col): c.move_to(*P(u0, v0)); c.line_to(*P(u1, v0)); c.line_to(*P(u1, v1)); c.line_to(*P(u0, v1)); c.close_path(); c.set_source_rgb(*col); c.fill()
    c.set_line_width(3); c.set_source_rgb(.86, .82, .70)
    for s in (-1, 1):
        for k in range(15): v = (k + .5) / 15; c.move_to(*P(s, v)); c.line_to(P(s, v)[0] + s * (20 + 7 * v), P(s, v)[1] + 3 * math.sin(k * 2.1)); c.stroke()
    faixa(-1, 1, 0, 1, (.04, .36, .40))
    for u in (-.90, -.74, -.40, .40, .74, .90): faixa(u - .028, u + .028, 0, 1, (.88, .84, .72))
    for u in (-.57, .57, 0): faixa(u - .055, u + .055, 0, 1, (.10, .55, .58))
    faixa(-1, 1, 0, .07, (.88, .84, .72)); faixa(-1, 1, .92, 1, (.88, .84, .72))
def placar2(t, d):
    f = palco(t, 960, .26, (.85, .75, .7)); l = Layer(W, H); c = l.c; tapete(c); over(f, l.arr())
    if t < 1.5: x, inc, p, y, rot = mix(500, 850, t / 1.5), -.05, passo(t * 5.4, .36), 868, 0
    else: q = cl((t - 1.5) / .75); g = q * q * (3 - 2 * q); x, inc, y = mix(850, 960, g), 0, 868; rot = 1.42 * g; p = dict(pE=(-.5 * math.sin(math.pi * q) - .1, .5 * math.sin(math.pi * q)), pD=(.35 * (1 - g), .3), bE=(-1.9 * math.sin(math.pi * min(1, q * .8)) - .5 * q, .3), bD=(1.9 * math.sin(math.pi * min(1, q * .8)) - .3 * q, -.3))
    def fn(c): c.save(); c.translate(x, y); c.rotate(rot); c.translate(-x, -y); pessoa(c, x, y + 6 - 26 * (rot / 1.42), 540, inc=inc, casaco=.4, **p); c.restore()
    a, _ = silhueta(fn, (.02, .022, .03), (-.5, 1), (1, .9, .8), .9); over(f, a)
    if t > 2.15: k = t - 2.15; f = np.roll(f, int(9 * math.exp(-k * 7) * math.sin(k * 60)), 0); mil(f, "-1000", 1420, 430, 150, k, col=(235, 70, 60), sobe=-60)
    return poeira(f, t, .5)
def praca(t, z=1.):
    f = ceu(t, [(0, "#070b18"), (.5, "#131a33"), (.75, "#3a2c40"), (1, "#3a2c40")], None, nuv=.10, ncol=(.5, .5, .7)); l = Layer(W, H); c = l.c; c.set_source_rgb(.05, .05, .085)
    for x, w, h in ((-20, 260, 250), (250, 180, 190), (440, 240, 280), (1240, 210, 220), (1460, 260, 290), (1720, 260, 200)): c.rectangle(x, 760 - h, w, h + 60); c.fill()
    c.set_source_rgb(.075, .07, .11); c.rectangle(800, 430, 320, 400); c.fill(); c.rectangle(760, 330, 90, 500); c.fill(); c.rectangle(1070, 330, 90, 500); c.fill()      # igreja de duas torres
    for x in (805, 1115): c.move_to(x - 50, 332); c.line_to(x, 230); c.line_to(x + 50, 332); c.close_path(); c.fill()
    c.move_to(800, 432); c.line_to(960, 350); c.line_to(1120, 432); c.close_path(); c.fill(); r = np.random.default_rng(6)
    for k in range(46):
        x, y = r.random() * W, 560 + r.random() * 190
        if not 760 < x < 1160: c.rectangle(x, y, 11, 15); c.set_source_rgba(1, .75, .4, .25 + .5 * r.random()); c.fill()
    c.arc(960, 520, 34, 0, 7); c.set_source_rgba(1, .8, .45, .7); c.fill(); over(f, l.arr())
    for ini, fim, y0 in ((-40, 980, 250), (940, 1960, 260), (300, 1620, 170)):
        for k in range(23): u = k / 22; x = mix(ini, fim, u); y = y0 + 330 * u * (1 - u); brilho(f, x, y + 4 * math.sin(t + k), 26, (1, .75, .4), .75 + .2 * math.sin(t * 2.3 + k * 1.7))
    return f
def multidao(f, t, y, h, n, seed, col, lk=.5, lc=OURO, mao=.3):
    r = np.random.default_rng(seed); dat = [(k * (W + 160) / n - 80 + r.normal(0, 14), h * (.88 + .24 * r.random()), r.random() * 6.28, r.random()) for k in range(n)]
    def fn(c):
        for x, hh, fa, q in dat: b = 8 * math.sin(t * 2.4 + fa); up_ = q < mao; pessoa(c, x, y + b, hh, bE=(-2.7 + .15 * math.sin(t * 5 + fa), .1) if up_ else (-.15, .1), bD=(2.6, -.2) if q < mao * .45 else (.15, -.1), largo=1.05)
    a, _ = silhueta(fn, col, (0, 1), lc, lk); return over(f, a)
def praca1(t, d):
    f = praca(t); f += up(rgb(np.clip(1 - np.abs(qx - 960) / (40 + .3 * np.maximum(qy - 100, 0)), 0, 1) * .34 * (qy < 800), OURO)); l = Layer(W, H); c = l.c; c.rectangle(620, 770, 680, 60); c.set_source_rgb(.16, .11, .10); c.fill(); c.rectangle(620, 766, 680, 6); c.set_source_rgb(.8, .6, .35); c.fill(); over(f, l.arr()); b = eio((t - 1) / 1.1)
    a, _ = silhueta(lambda c: pessoa(c, 960, 772, 300, bE=(-1.5 * b - .15, -1.35 * b), bD=(.25, .55 * b), pE=(-.16, .05), pD=(.16, .05), cab=-.10 * b, casaco=.3 * math.sin(t * 2)), (.03, .03, .045), (0, 1), OURO, 1.); f += raios(t, 960, 560, OURO, .4 * b, 60, 420, 8); over(f, a); multidao(f, t, 1210, 470, 15, 3, (.02, .02, .032)); return poeira(f, t, .4)
def praca2(t, d):
    f = praca(t + 6); f *= .5; f = cv2.GaussianBlur(f, (0, 0), 7); l = Layer(W, H); c = l.c; c.rectangle(300, 800, 1320, 300); g = cairo.LinearGradient(0, 800, 0, 1080); g.add_color_stop_rgb(0, .20, .13, .10); g.add_color_stop_rgb(1, .05, .035, .035); c.set_source(g); c.fill(); c.rectangle(300, 794, 1320, 9); c.set_source_rgb(.85, .62, .36); c.fill(); mesa = l.arr(); nota = [("9", "EGO"), ("10", "AURA"), ("8", "CRIAÇÃO")]; q = [eob((t - 1.0 - .45 * k) / .5, 1.2) if t > 1.0 + .45 * k else 0 for k in (0, 2.6, 1)]
    a, _ = silhueta(lambda c: [pessoa(c, 560 + 400 * k, 1130, 640, bD=(mix(.4, 2.45, min(1, q[k])), mix(.9, .45, min(1, q[k]))), bE=(-.3, .7)) for k in range(3)], (.03, .03, .045), (-.4, 1), OURO, .9); over(f, a); over(f, mesa)
    for k, (n, s) in enumerate(nota):
        if q[k] > 0:
            X, Y = 560 + 400 * k + 190, mix(860, 330, q[k]); l = Layer(230, 270); c = l.c; c.rectangle(105, 200, 20, 70); c.set_source_rgb(.45, .32, .2); c.fill(); c.rectangle(6, 6, 218, 206); c.set_source_rgb(*((.96, .92, .84) if k != 1 else (1, .82, .42))); c.fill(); s_ = l.arr(); poe(f, s_, X, Y + 30, 1.); put_text(f, n, BLACK, 104, X, Y - 14, col=(24, 20, 30), shadow=0); put_text(f, s, ARCH6, 34, X, Y + 58, col=(24, 20, 30), shadow=0)
    return f
def ponte1(t, d):
    f = studio(t, 960, 480, (.6, .7, 1), .20); n = 5
    for k in range(9):
        x = 200 + k * 190; q = cl((t - .4 - .22 * k) / .5); a = 1 - q
        if a > 0: put_text(f, "+%d" % (100 * (k + 1)), BLACK, 58, x, 300 + 90 * math.sin(k * 2.1) - 60 * q, a * .9, col=AM)
    e = eio((t - 1.4) / 2.6); poe(f, luz3d("frente_s", .02 + 1.1 * e, .25 * e, .7 * e, ck=(1, .9, .75), cf=(.6, .75, 1)), 960, 690, .92 + .02 * t, ss(t, 1.2, 1.8)); return poeira(f, t, .5)
def ponte2(t, d):
    e = eio((t - 2.2) / 1.8); f = studio(t, 960, 420, OURO, .18 + .22 * e); f += raios(t, 960, 330, OURO, .75 * e, 150, 950, 9); z = 1.0 + .02 * t; s = luz3d("frente_s", 1.1 + .7 * e, .25, .7 + .8 * e, ck=(1, .9, .75), cf=(.6, .75, 1)); c = luz3d("frente_c", 1.8, .2, 1.5, ck=(1, .92, .8)); poe(f, s * (1 - e) + c * e, 960, 690, z); brilho(f, 960, 330, 420, OURO, .5 * math.sin(math.pi * cl((t - 2.2) / 2.2)) + .22 * e); return poeira(f, t, .6)
# ================= 2: Hélio
def arte_helio(t, d):
    f = arte(A_HELIO(), t, d, 1.0, 1.0, (960, 540), (960, 540), 0, .0); f += np.array([.035, .033, .03], np.float32); f += raios(t, 960, 560, (1, .78, .25), .35, 330, 1000, 12); a = A_HELIO()[36:1064, 548:1372]; e = eob(t / .9, 1.1); X = np.arange(a.shape[1], dtype=np.float32)[None] + .5 * np.arange(a.shape[0], dtype=np.float32)[:, None]; g = 1 + .7 * np.exp(-((X - mix(-300, 1800, (t % 3) / 2.2)) / 90)**2); s = np.dstack([a * g[..., None], np.ones(a.shape[:2], np.float32)]).astype(np.float32); w = .5 + .5 * math.cos(math.pi * (1 - min(1, e))); s = cv2.resize(s, (max(8, int(s.shape[1] * max(.05, abs(w)) * 1.0)), s.shape[0])); return poe(f, s, 960, 530 + 6 * math.sin(t * 1.4), .93 + .012 * t, 1, .012 * math.sin(t * .9))
def VASO(): return recorte("lek2", (.30, .12, .70, .87), 900)
def pedestal(f, x, y, w, col=(.10, .10, .12)):
    l = Layer(W, H); c = l.c; g = cairo.LinearGradient(x - w / 2, 0, x + w / 2, 0); g.add_color_stop_rgb(0, .05, .05, .06); g.add_color_stop_rgb(.4, .20, .18, .17); g.add_color_stop_rgb(1, .03, .03, .04); c.rectangle(x - w / 2, y, w, H - y); c.set_source(g); c.fill(); c.save(); c.translate(x, y); c.scale(1, .08); c.arc(0, 0, w / 2, 0, 7); c.restore(); c.set_source_rgb(.24, .21, .19); c.fill(); return over(f, l.arr())
def vaso1(t, d):
    f = studio(t, 1240, 480, OURO, .30, 620); pedestal(f, 1240, 985, 420); return poeira(poe(f, varre(VASO(), .1 + .8 * t / d, .3, 1.0, .5), 1240, 997 - 450 * (.96 + .006 * t), .96 + .006 * t), t, .5)
def vaso2(t, d):
    a = foto(MU + "lek2.jpg"); u = eio(t / d); f = tela(a, mix(1470, 1395, u), mix(1950, 1880, u), mix(1.25, 1.9, u)); sx, sy = W / 2 + (1475 - mix(1470, 1395, u)) * mix(1.25, 1.9, u), H / 2 + (1880 - mix(1950, 1880, u)) * mix(1.25, 1.9, u)
    D = np.sqrt((qx - sx)**2 + (qy - sy)**2); f *= up(.42 + .75 * np.exp(-(D / 520)**2))[..., None]; e = eio((t - 1.4) / 1.6); f += raios(t, sx, sy, OURO, .62 * e, 95, 560, 13); brilho(f, sx, sy, 330, OURO, .45 * e); return poeira(f, t, .35)
def carro(t, d):
    sx = 960; f = ceu(t * 2.2, [(0, "#23324f"), (.4, "#8a5f55"), (.75, "#f0a860"), (1, "#ffd9a0")], (sx, 520), (1, .72, .36), .34, .30, (1, .80, .58), 40, 560) * .80; cv2.circle(f, (sx, 520), 270, (1.0, .80, .42), -1, cv2.LINE_AA); f += raios(t, sx, 520, OURO, .26, 270, 1100, 12); u = t / d; x = mix(1500, 1010, u); C = [(-85, -34, .92), (-395, -34, .92), (0, 36, 1.06), (-300, 36, 1.06)]      # par de trás primeiro, par da frente por cima
    for k, (dx, dy, s) in enumerate(C):
        q = (t * 13 + k * 5.3) % 24; a = _png(f"cavalo/{int(q):02d}_key").copy(); b = _png(f"cavalo/{int(q):02d}_rim"); o = np.concatenate([np.clip(a[..., :3] * .55 + b[..., :3] * 1.5, 0, 3)**(1 / 2.2), a[..., 3:4]], 2); m = vss(np.arange(o.shape[0], dtype=np.float32), o.shape[0] * .80, o.shape[0] * .70)[:, None, None]; poe(f, o * m, x + dx, 560 + dy + 14 * math.sin(t * 6 + k * 1.3), s * .86)
    def cr(c):
        yy = 640 + 6 * math.sin(t * 6); X = x + 300; c.save(); c.translate(X, yy); c.move_to(-110, -40); c.curve_to(-100, 40, 60, 60, 120, 20); c.line_to(150, -60); c.curve_to(60, -10, -60, -10, -110, -40); c.fill(); c.arc(20, 62, 74, 0, 7); c.set_line_width(13); c.stroke()
        for k in range(8): a = t * -5 + k * math.pi / 4; c.move_to(20, 62); c.line_to(20 + 70 * math.cos(a), 62 + 70 * math.sin(a)); c.set_line_width(6); c.stroke()
        for k in range(4): c.move_to(-60, -30); c.curve_to(-180, -90, -240 - 100 * k, -110, -300 - 115 * k, -92); c.set_line_width(3.5); c.stroke()
        r = pessoa(c, 30, 26, 330, inc=-.10, bE=(-1.35, .25), bD=(-1.15, .2), capa=1. + .4 * math.sin(t * 7), pE=(-.2, .2), pD=(.12, .1)); c.restore(); return X + r[0], yy + r[1]
    a, p = silhueta(cr, (.16, .09, .05), (-1, .4), (1, .85, .5), 1.); f += raios(t * 2, p[0], p[1], (1, .88, .58), .55, 44, 300, 10); over(f, a)
    s = np.clip(smoke(t * 6, 60, 1.2, SM, 2) * 1.7 - .35, 0, 1) * vss(qy, 660, 900); a = up(s)[..., None]; f *= 1 - a * .92; f += a * .92 * np.array([.90, .66, .44], np.float32); return poeira(f, t, .8, vy=-20)
MANHA = [(0, "#2a4a6d"), (.4, "#7f98a8"), (.62, "#e9c597"), (1, "#f4d3a0")]
def navio(c, x, y, e, t, vela=True):
    b = 3 * e * math.sin(t * 1.6 + x); c.save(); c.translate(x, y + b); c.scale(e, e); c.move_to(-70, -8); c.curve_to(-60, 16, 50, 16, 66, -10); c.line_to(84, -30); c.line_to(60, -12); c.line_to(-62, -12); c.line_to(-84, -28); c.close_path(); c.fill(); c.rectangle(-2, -90, 4, 82); c.fill()
    if vela: c.move_to(-44, -84); c.line_to(44, -84); c.curve_to(58, -58, 56, -40, 46, -24); c.line_to(-40, -24); c.curve_to(-28, -40, -30, -64, -44, -84); c.fill()
    for k in range(9): c.move_to(-48 + 11 * k, 2); c.line_to(-58 + 11 * k + 5 * math.sin(t * 3), 18); c.set_line_width(2); c.stroke()
    c.restore()
def rodes1(t, d):
    hy = 600; f = ceu(t, MANHA, (1420, hy - 120), (1, .85, .6), .7, .3); brilho(f, 1420, hy - 120, 130, (1, .97, .85), 1.2); morro_ilha(f, hy, t); mar(f, hy, t, (.08, .22, .30), .55, 7, 1420, (1, .85, .6), .5); a, _ = silhueta(lambda c: [navio(c, x + v * t, y, e, t) for x, y, e, v in ((420, 760, 1.5, 22), (1500, 700, 1., -10), (960, 660, .6, 6))], (.07, .07, .09), (1, .5), (1, .85, .6), .8); return over(f, a)
def morro_ilha(f, hy, t, x=760, w=620, h=190, col="#4d5f70"):
    l = Layer(W, H); c = l.c; r = np.random.default_rng(9); pts = [(x - w, hy + 4)] + [(x - w + 2 * w * u, hy - h * math.sin(math.pi * u)**.8 * (.72 + .28 * math.sin(u * 17 + 1)) - 4) for u in np.linspace(.04, .96, 17)] + [(x + w, hy + 4)]; path(c, pts); c.set_source_rgb(*map(float, hexc(col))); c.fill()
    c.set_source_rgb(.80, .72, .62)
    for k in range(60): a = r.random(); c.rectangle(x - 260 + 520 * a, hy - 8 - 58 * r.random(), 11 + 12 * r.random(), 9 + 7 * r.random()); c.fill()
    over(f, l.arr()); return neblina(f, t, hy - 90, hy + 40, (.95, .85, .72), .5)
def torre(c, x, y, h):
    w = h * .42; c.move_to(x - w / 2, y); c.line_to(x - w * .33, y - h); c.line_to(x + w * .33, y - h); c.line_to(x + w / 2, y); c.close_path(); c.fill()
    for k in (-1, 0, 1): c.arc(x + k * w * .33, y + h * .02, h * .05, 0, 7); c.fill()
def janelas(c, x, y, h, a):
    w = h * .42; c.set_source_rgba(1, .62, .25, a)
    for k in range(6): yy = y - h * (.12 + .145 * k); ww = w * (.42 - .05 * k); [c.rectangle(x + ww * q - 5, yy - 9, 11, 16) for q in (-.6, 0, .6)]; c.fill()
def muralha(c, y, col): 
    c.set_source_rgb(*col); c.rectangle(1130, y - 230, 900, 330); c.fill()
    for k in range(13): c.rectangle(1130 + 66 * k, y - 256, 36, 30); c.fill()
    for x in (1130, 1560): c.rectangle(x - 20, y - 330, 130, 430); c.fill(); [c.rectangle(x - 20 + 48 * k, y - 356, 30, 28) for k in range(3)]; c.fill()
def cerco1(t, d):
    f = ceu(t, [(0, "#070a14"), (.55, "#1b1a2b"), (.8, "#5a2e22"), (1, "#5a2e22")], (420, 780), (1, .4, .15), .55, .35, (.8, .4, .25), 30); morro(f, 800, 4, "#15121a", 26); X = mix(330, 600, t / d); l = Layer(W, H); c = l.c; muralha(c, 820, (.115, .095, .10)); c.set_source_rgb(.045, .035, .04); torre(c, X, 830, 560); torre(c, X - 330, 850, 430); janelas(c, X, 830, 560, .8 + .2 * math.sin(t * 9)); janelas(c, X - 330, 850, 430, .7); over(f, l.arr())
    for k in range(7): brilho(f, 1180 + 120 * k, 560 + 6 * math.sin(k), 60, (1, .55, .2), .6 + .2 * math.sin(t * 11 + k * 2))
    for k in range(7):
        u = ((t + .9 * k) % 2.6) / 2.6; x = mix(X + 60, 1250 + 110 * (k % 4), u); y = 420 - 330 * 4 * u * (1 - u) * .62 + 190 * u; brilho(f, x, y, 46, (1, .55, .2), 1.1); [brilho(f, x - q * 15, y + q * (6 - 12 * (u > .5)) * .8, 26, (1, .4, .12), .5 - .08 * q) for q in range(1, 6)]
    multidao(f, t, 1190, 330, 26, 8, (.02, .016, .02), .6, (1, .45, .2), .35); neblina(f, t, 720, 960, (.5, .25, .16), .4); return poeira(f, t, .9, 90, (1, .5, .2), -70)
def cerco2(t, d):
    f = ceu(t, MANHA, (1500, 560), (1, .85, .62), .55, .35); morro(f, 800, 4, "#6d6a63", 26); l = Layer(W, H); c = l.c; muralha(c, 820, (.44, .39, .35)); c.set_source_rgb(.17, .13, .11); torre(c, 560, 850, 560); c.save(); c.translate(200, 870); c.rotate(-.42); torre(c, 0, 0, 400); c.restore(); over(f, l.arr()); morro(f, 890, 7, "#3b352e", 16)
    for k in range(3): x = 540 - 330 * (k % 2); s = np.clip(smoke(t * 2, 30, 1., SM, k) * 1.5 - .4, 0, 1) * np.exp(-((qx - x - (850 - qy) * .35 - 20 * np.sin(qy * .01 + t)) / (40 + (850 - qy) * .16))**2) * (qy < 860) * vss(qy, 60, 400); a = up(s * .5)[..., None]; f *= 1 - a; f += a * np.array([.42, .38, .36], np.float32)
    def mov(c):
        for k in range(6): ph = t * 5 + k; pessoa(c, 1180 - 70 * k + 26 * t, 960 + 8 * (k % 2), 190, capa=.4, **passo(ph, .3))
    a, _ = silhueta(mov, (.10, .085, .075), (1, .5), (1, .88, .66), .8); return poeira(over(f, a), t, .4)
def colosso(t, u, x=960, y=600, z=1.02, sol=(1150, 330), mist=1., rk=.6):
    f = ceu(t, [(0, "#1d3350"), (.35, "#6e7f8c"), (.62, "#eab47c"), (1, "#f6d2a0")], sol, (1, .82, .52), .95, .35, (1, .9, .75), 16, 520); f += raios(t, sol[0], sol[1], OURO, rk, 160, 1200, 13); brilho(f, *sol, 170, (1, .97, .84), 1.2); b = seq3d("orbb", 51 * cl(u), key=.9, rim=3.2, ck=(.8, .85, 1), cr=(1, .9, .7)); poe(f, b, x, y, z); return f
def base_colosso(f, t, hy=850, bx=900):
    neblina(f, t, 700, 1000, (1, .88, .72), 1., 26); mar(f, hy, t, (.10, .20, .25), .5, 7, 1150, (1, .85, .6), .55); a, _ = silhueta(lambda c: [navio(c, X + v * t, Y, e, t) for X, Y, e, v in ((330, 905, .8, 12), (1560, 930, 1.05, -14), (1180, 885, .5, -6))], (.09, .08, .09), (1, .5), (1, .85, .6), .8); over(f, a); return neblina(f, t + 9, 780, 900, (1, .88, .72), .6, 34)
def colosso1(t, d): u = t / d; return poeira(base_colosso(colosso(t, u * .62, 960, mix(780, 600, eio(t / 5.2)), 1.10, (1180, mix(420, 330, u))), t), t, .5)
def colosso2(t, d): u = t / d; return poeira(base_colosso(colosso(t + 6.5, .62 + .38 * u, 1010, 640, 1.34 + .02 * t, (1240, 300), rk=.8), t + 6.5, 930), t, .5)
def estatua(c, x, y, h, q=0., jo=0., aberta=0.):
    """Homem de pé com coroa de raios; aberta = pernas afastadas."""
    if aberta: pr = dict(pE=(-aberta, 0), pD=(aberta, 0))
    else: pr = dict(pE=(-.035, 0), pD=(.035, 0))
    p = pessoa(c, x, y, h, bE=(-.12, -.05), bD=(2.55, .25) if not aberta else (2.6, .1), **pr)
    for k in range(9): a = -math.pi / 2 + (k - 4) * .30; r0, r1 = h * .066, h * .135; c.move_to(p[0] + r0 * math.cos(a - .07), p[1] + r0 * math.sin(a - .07)); c.line_to(p[0] + r1 * math.cos(a), p[1] + r1 * math.sin(a)); c.line_to(p[0] + r0 * math.cos(a + .07), p[1] + r0 * math.sin(a + .07)); c.close_path(); c.fill()
    return p
def porto_f(t, sol=(1380, 420), stops=MANHA, hy=700):
    f = ceu(t, stops, sol, (1, .85, .6), .7, .3); brilho(f, *sol, 130, (1, .97, .85), 1.1); morro_ilha(f, hy, t, 300, 640, 120, "#5d6c78"); return f
def cais(c, y, x0, x1): c.rectangle(x0, y, x1 - x0, 70); c.fill(); [c.rectangle(x0 + 30 * k, y - 8, 18, 8) for k in range(int((x1 - x0) / 30))]; c.fill()
def porto(t, d):
    f = porto_f(t); mar(f, 700, t, (.08, .22, .30), .55, 7, 1380); ab = eio((t - 3.3) / 1.4); xa, xb = mix(700, 300, ab), mix(1220, 1620, ab); a, _ = silhueta(lambda c: (cais(c, 830, 0, xa), cais(c, 830, xb, 1920), [navio(c, X + v * t, Y, e, t) for X, Y, e, v in ((900, 850, 1., 14), (1120, 780, .6, -8))]), (.13, .12, .13), (1, .5), (1, .85, .6), .7); over(f, a); e = ss(t, .2, .9); q = ss(t, 2.4, 3.2); g, _ = silhueta(lambda c: estatua(c, 960, 836, 900, aberta=.80), (.34, .22, .12), (1, .4), (1, .8, .5), .9); over(f, g, e * (1 - .78 * q))
    l = Layer(W, H); c = l.c; c.set_line_cap(cairo.LINE_CAP_ROUND); u = eio((t - 2.4) / .5); v = eio((t - 2.8) / .5)
    if u > 0: linha(c, [(660, 230), (mix(660, 1260, u), mix(230, 790, u))], 16, (.85, .2, .15, .95))
    if v > 0: linha(c, [(1260, 230), (mix(1260, 660, v), mix(230, 790, v))], 16, (.85, .2, .15, .95))
    w = eio((t - 3.5) / .9)
    if w > 0: [linha(c, p, 5, (1, .96, .86, w)) for p in ([(xa, 925), (xb, 925)], [(xa, 908), (xa, 942)], [(xb, 908), (xb, 942)])]
    over(f, l.arr()); return f
def pedes(c, x, y, w=250, h=90): c.rectangle(x - w / 2, y - h, w, h); c.fill(); c.rectangle(x - w / 2 - 16, y - h - 10, w + 32, 14); c.fill()
def SOLB(): return recorte("solar", (.24, .08, .82, .92), 700)
def gigante(luz=(1, .8, .5), k=1., corte=None):
    """O Colosso: bronze antigo de uma divindade solar (Met, CC0) como dublê; a aparência real não é conhecida."""
    s = SOLB().copy(); al = s[..., 3]; g = s[..., :3].mean(2); e = np.clip(al - np.roll(np.roll(al, 5, 0), -3, 1), 0, 1); s[..., :3] = rgb(g * .62 * k, (1.05, .72, .42)) + rgb(cv2.GaussianBlur(e, (0, 0), 1.4) * al * 1.1, luz); return s
def colosso3(t, d):
    f = porto_f(t + 7, (1180, 300)); f += raios(t, 1180, 250, OURO, .45, 140, 1000, 11); mar(f, 700, t, (.08, .22, .30), .55, 7, 1180); a, _ = silhueta(lambda c: (cais(c, 860, 700, 1920), pedes(c, 1140, 862, 300)), (.20, .13, .075), (.6, 1), (1, .82, .5), 1.2, 4); over(f, a); s = gigante(); u = eio(t / d); e = eio((t - 3.6) / 1.2); hx, hy = 1140 - 40, 768 - 640; f += raios(t * 1.5, hx, hy, (1, .9, .6), 1.1 * e, 110, 460, 11); poe(f, s, 1140, 768 - 350, 1.0); b, _ = silhueta(lambda c: [pessoa(c, 800 + 60 * k + 8 * t, 862, 46, **passo(t * 5 + k, .3)) for k in range(4)], (.10, .08, .08)); over(f, b); f = aff(f, W, H, 1 + .05 * u, 960, 480, ty=480 - 540, border=cv2.BORDER_REPLICATE); return poeira(f, t, .5)
def tremor(t, d):
    q = t - 2.5; f = porto_f(t + 14, (520, 380), [(0, "#2b3442"), (.45, "#6a6a70"), (.7, "#b08d74"), (1, "#b08d74")]); mar(f, 700, t, (.10, .16, .20), .5, 7 + 10 * (q > 0), 520, OURO, .3); cai = cl((q - .7) / 1.25)**2 if q > .7 else 0; ang = -1.60 * cai; a, _ = silhueta(lambda c: (cais(c, 860, 420, 1920), pedes(c, 1140, 862, 300)), (.19, .125, .075), (-.6, 1), (1, .8, .55), 1.); over(f, a); s = gigante((1, .8, .6), .95); hs, ws = s.shape[:2]; kn = int(hs * .765); cima, baixo = s.copy(), s.copy(); dente = kn + (9 * np.sin(np.arange(ws) * .23) + 6 * np.sin(np.arange(ws) * .61)).astype(int); Y = np.arange(hs)[:, None]; cima *= (Y < dente[None])[..., None]; baixo *= (Y >= dente[None])[..., None]; poe(f, baixo, 1140, 768 - hs / 2, 1.)
    jy = 768 - hs + kn; dy = (862 - 118 - jy) * cai; cxr, cyr = 0, kn - hs / 2; c, k = math.cos(ang), math.sin(ang); poe(f, cima, 1140 + (0 - (c * cxr - k * cyr)), jy + dy + (0 - (k * cxr + c * cyr)), 1., 1., ang)
    po = cl((q - 1.8) / .3) * (1 - .35 * cl((q - 2.6) / 1.5))
    if q > 0:
        n1, n2 = np.clip(smoke(t * 4, 60, 1.3) * 1.5 - .2, 0, 1), np.clip(smoke(t * 3, 60, 1.6, seed=3) * 1.4 - .3, 0, 1); z = n1 * np.exp(-((qx - 860) / 420)**2) * np.exp(-((qy - 840) / 130)**2) * po + .5 * n2 * np.exp(-((qx - 1140) / 130)**2) * np.exp(-((qy - 640) / 120)**2) * cl(q / .4) * (1 - .5 * cl(q - 1.5)); a = up(np.clip(z, 0, 1) * .92)[..., None]; f *= 1 - a; f += a * np.array([.70, .60, .52], np.float32); am = 15 * (math.exp(-q * .9) + .9 * math.exp(-max(0, q - 1.95) * 5) * (q > 1.95)); f = aff(f, W, H, 1.03, tx=am * math.sin(q * 47), ty=am * .7 * math.cos(q * 39))
    return f
def caido(t, d):
    f = ceu(t, [(0, "#31506d"), (.4, "#8fa3a8"), (.66, "#ecc997"), (1, "#ecc997")], (420, 430), (1, .85, .6), .7, .35); f += raios(t, 420, 430, OURO, .3, 160, 900, 11); mar(f, 640, t, (.09, .22, .28), .5, 7, 420); poe(f, luz3d("caido", 1.5, .4, 1.6, ck=(1, .92, .8), cf=(.7, .85, 1)), 1090, 690, 1.10 + .012 * t); g = morro(f, 925, 12, "#4b4033", 14)
    # areia sobre a base do bronze: apoia a peça
    def fn(c): pessoa(c, 560, g(560) + 14, 168, bD=(1.55, .1), cab=-.1); pessoa(c, 640 + 8 * t, g(640) + 18, 160, saia=.4, **passo(t * 3.4, .18)); pessoa(c, 440, g(440) + 22, 172, bE=(-.5, 1.3), bD=(.2, .1))
    a, _ = silhueta(fn, (.12, .09, .075), (-1, .5), (1, .88, .66), .8); return poeira(over(f, a), t, .5)
def recado(t, d):
    f = heroi(t, 1 - .5 * t / d, .85, 1.0, 1290, 640, .5 + .1 * math.sin(t)); a, _ = silhueta(lambda c: pessoa(c, 470, 1130, 640, cab=.10, bE=(-.2, .1), bD=(.2, -.1), capa=.4 + .1 * math.sin(t * 1.2)), (.02, .018, .022), (1, .6), OURO, 1.1, 4); q = eio((t - 3.6) / 1.4)
    over(f, a, eio((t - 2.6) / 1.2)); return f
# ================= 3: o rei
def moeda3d(t, x=960, y=540, z=.92, fr=None): a = seq3d("moeda", min(64.99, t * 22) if fr is None else fr, key=1.15, rim=.6, cr=(.75, .85, 1)); return a, x, y, z
def moeda1(t, d):
    f = studio(t, 1240, 500, OURO, .32, 640); a, x, y, z = moeda3d(t, 1240, 545); f += raios(t, 1240, 540, OURO, .28 * eio((t - 2.2) / 1.5), 330, 900, 11); poe(f, a, x, y, 1.0); return poeira(f, t, .7)
def MOEDA(): return _moeda()
@functools.lru_cache(None)
def _moeda(): return pm(cv2.imread(MU + "ptol_0.png", -1))
def moeda2(t, d):
    u = eio(t / d); z = mix(1.05, 1.42, u); x, y = 960 - (mix(0, 60, u)) * z, 540 + mix(0, 160, u) * z; f = poe(studio(t, 960, 540, OURO, .2), varre(MOEDA(), 1.0 * t / d, .30, .75, .62), x, y, z); e = eio((t - 2.4) / 1.2); f *= 1 + up(1.5 * e * np.exp(-((qx - x + 40 * z) / (250 * z))**2 - ((qy - y + 290 * z) / (170 * z))**2))[..., None]; return poeira(f, t, .5)
def moeda3(t, d):
    q = eio((t - 1.8) / 1.6); f = studio(t, 860, 540, OURO, .22 * (1 - .6 * q)); s = varre(MOEDA(), .35, .4, .6, .62 - .30 * q); g = s[..., :3].mean(2, keepdims=True); s[..., :3] = s[..., :3] * (1 - .75 * q) + g * np.array([.72, .80, .95], np.float32) * .75 * q; poe(f, s, mix(960, 760, q), 540, 1.0 - .05 * q); e = eio((t - 4.) / 1.3); a, _ = silhueta(lambda c: pessoa(c, 1430, 1120, 760, cab=-.06, bE=(-1.25 * e - .1, -.5 * e), bD=(.16, .1), capa=.35), (.03, .025, .028), (-1, .7), OURO, 1.1, 4); over(f, a, eio((t - 3.4) / 1.)); return poeira(f, t, .4)
def moeda4(t, d):
    f = poe(studio(t, 1000, 540, OURO, .24), varre(MOEDA(), .2 + .5 * t / d, .4, .6, .62), 1000, 540, 1.0); l = Layer(W, H); c = l.c
    for em, (x0, y0), (x1, y1), s, sb in ((.9, (930, 120), (560, 170), "COROA", "de Hélio"), (3.0, (1010, 870), (600, 900), "COURAÇA", "de Zeus"), (4.3, (640, 500), (420, 540), "TRIDENTE", "de Poseidon")):
        e = eio((t - em) / .5)
        if e > 0: linha(c, [(x0, y0), (mix(x0, x1, e), mix(y0, y1, e))], 4, (1, .84, .5, 1)); c.arc(x0, y0, 11, 0, 7); c.set_source_rgba(1, .84, .5, 1); c.fill()
    over(f, l.arr())
    for em, (x1, y1), s, sb in ((.9, (540, 170), "COROA", "de Hélio"), (3.0, (580, 900), "COURAÇA", "de Zeus"), (4.3, (400, 540), "TRIDENTE", "de Poseidon")): a = ss(t, em + .35, em + .65); put_text(f, s, BLACK, 50, x1, y1 - 22, a, "rm", col=BR); put_text(f, sb, PLAY_I, 42, x1, y1 + 34, a, "rm", col=AM)
    return poeira(f, t, .4)
def moeda5(t, d):
    f = poe(studio(t, 960, 500, OURO, .26), varre(MOEDA(), .5, .5, .5, .7), 960, 540, .82 + .01 * t); f += raios(t, 960, 420, OURO, .3, 420, 800, 13)
    for k, (x, y) in enumerate(((420, 330), (1500, 300), (1480, 640))): mil(f, "+1000", x, y, 96, t - .25 - .35 * k)
    e = eob((t - 2.9) / .4, 1.3) if t > 2.9 else 0
    if e > 0: l = Layer(560, 190); c = l.c; r = 50; c.arc(60, 60, r, math.pi, 1.5 * math.pi); c.arc(500, 60, r, 1.5 * math.pi, 0); c.arc(500, 110, r, 0, .5 * math.pi); c.line_to(170, 160); c.line_to(110, 188); c.line_to(120, 160); c.arc(60, 110, r, .5 * math.pi, math.pi); c.close_path(); c.set_source_rgb(.95, .93, .90); c.fill(); s = l.arr(); poe(f, s, 560, 780, e); put_text(f, "forçou", ARCH6, 74, 560, 762, ss(t, 3.0, 3.2), col=(28, 26, 34), shadow=0)
    return f
def colunas(f, t, k=1., col=(.22, .19, .17), dx=0.):
    l = Layer(W, H); c = l.c
    for x in (150, 430, 1500, 1780): X = x + dx; g = cairo.LinearGradient(X - 70, 0, X + 70, 0); g.add_color_stop_rgb(0, col[0] * .25, col[1] * .25, col[2] * .25); g.add_color_stop_rgb(.35, *col); g.add_color_stop_rgb(1, .02, .02, .03); c.rectangle(X - 66, 0, 132, H); c.set_source(g); c.fill(); [(c.rectangle(X - 58 + 23 * q, 0, 7, H), c.set_source_rgba(0, 0, 0, .28), c.fill()) for q in range(6)]
    a = l.arr() * k; return over(f, a)
def roma1(t, d):
    q = eio((t - 3.8) / 2.); f = studio(t, 960, 450, (.75, .82, 1), .28); colunas(f, t, dx=-6 * t); f += raios(t, 990, 330, (.85, .9, 1), .55 * q, 160, 900, 9); s = luz3d("perfil_s", .9, .5, 1.2, ck=(.8, .88, 1), cf=(.6, .75, 1), cr=(.85, .92, 1)); c = luz3d("perfil_c", 1.0, .5, 1.7, ck=(.85, .9, 1), cf=(.6, .75, 1), cr=(.95, .97, 1)); return poeira(poe(f, s * (1 - q) + c * q, 960, 690, .92 + .01 * t), t, .5, col=(.8, .9, 1))
def fogo(t): return .82 + .10 * math.sin(t * 11) + .08 * math.sin(t * 17.3 + 1)
def nero1(t, d): k = fogo(t) * eio(t / .8); f = studio(t, 960, 640, (1, .32, .10), .45 * k, 800); poe(f, luz3d("frente_s", 1.5 * k, 0, 1.9 * k, ck=(1, .48, .25), cr=(1, .4, .15)), 960, 640, 1.04 + .05 * eio(t / d)); return poeira(f, t, 1., 90, (1, .5, .18), -110)
def nero2(t, d):
    k = fogo(t + 3.7); q = eio((t - 1.2) / 1.5); f = studio(t, 960, 560, (1, .45, .16), .42 * k, 800); f += raios(t, 960, 300, (1, .7, .3), .85 * q, 150, 1000, 11); s = luz3d("frente_s", 1.5 * k, 0, 1.9 * k, ck=(1, .5, .27), cr=(1, .42, .16)); c = luz3d("frente_c", 1.8, 0, 2., ck=(1, .72, .45), cr=(1, .62, .3)); poe(f, s * (1 - q) + c * q, 960, 660, 1.09 - .01 * t); brilho(f, 960, 300, 420, OURO, .7 * math.sin(math.pi * cl((t - 1.2) / 1.9)))
    e = eio((t - 3.2) / 1.2); poe(f, pm(cv2.imread(MU + "nero_0.png", -1)), mix(2150, 1610, e), 560, .62, 1, .25 * (1 - e)); return poeira(f, t, .9, 90, (1, .55, .2), -80)
@functools.lru_cache(None)
def MOEDINHAS():
    """Moedas de bronze e prata com o perfil coroado em relevo (geradas do 3D)."""
    o = []; p = luz3d("perfil_c", 1.3, .4, 1.); p = cv2.resize(p, (420, 420), interpolation=cv2.INTER_AREA)
    for k, col in enumerate(((.80, .52, .26), (.72, .74, .78), (.92, .70, .30), (.55, .40, .28))):
        l = Layer(420, 420); c = l.c; g = cairo.RadialGradient(150, 130, 30, 210, 210, 210); g.add_color_stop_rgb(0, *[min(1, v * 1.15) for v in col]); g.add_color_stop_rgb(1, *[v * .5 for v in col]); c.arc(210, 210, 200, 0, 7); c.set_source(g); c.fill(); r = np.random.default_rng(k)
        for q in range(46): a = q * math.tau / 46; c.arc(210 + 182 * math.cos(a), 210 + 182 * math.sin(a), 6, 0, 7); c.set_source_rgb(*[min(1, v * 1.2) for v in col]); c.fill()
        a = l.arr(); m = Layer(420, 420); m.c.arc(210, 210, 172, 0, 7); m.c.fill(); m = m.arr()[..., 3]; g = p[..., :3].mean(2) / np.maximum(p[..., 3], .01); al = np.roll(p[..., 3], 34, 0) * m; g = np.roll(g, 34, 0); e = np.clip(p[..., 3] - np.roll(np.roll(p[..., 3], 4, 0), 4, 1), 0, 1); e = np.roll(e, 34, 0) * m; rel = np.array(col, np.float32) * (.42 + 1.1 * g)[..., None]; a[..., :3] = a[..., :3] * (1 - al[..., None]) + rel * al[..., None] + rgb(e * .5, col); a[..., :3] *= (.9 + .2 * fbm(420, 420, 40, 4, k))[..., None] * a[..., 3:4]; o.append(a)
    return o
def desfile(t, d, cor=1.):
    f = studio(t, 960, 540, OURO, .22 * cor); m = MOEDINHAS()
    for lin, (y, e, v) in enumerate(((230, .62, -120), (560, .78, 150), (900, .62, -110))):
        P = 420 * e + 40
        for k in range(-2, int(W / P) + 4):
            x = (k * P + v * t) % ((int(W / P) + 5) * P) - 1.5 * P; q = ss(t, .15 * lin, .5 + .15 * lin); poe(f, m[(k + lin) % 4], x, y, e * (.9 + .1 * q), q, v * t / (210 * e) * .18)
    X = up(np.exp(-((qx - mix(-200, 2200, (t / 5) % 1)) / 260)**2)); f *= (.68 + .7 * X)[..., None]; return f
def desfile2(t, d):
    f = desfile(t + 6.5, d); q = eio((t - .6) / 2.8); g = f.mean(2, keepdims=True) * np.array([.55, .6, .68], np.float32); return f * (1 - q) + g * q * .75
def const1(t, d): f = studio(t, 960, 460, (.55, .68, 1), .34); colunas(f, t, .8, (.15, .18, .24), 40 - 8 * t); poe(f, luz3d("frente_s", 1.1, .9, 1.3, ck=(.8, .88, 1), cf=(.5, .66, 1), cr=(1, .9, .7)), 960, 680, .98 + .012 * t); return poeira(f, t, .5, col=AZUL)
def const2(t, d):
    f = studio(t, 1130, 520, OURO, .30, 700); e = eio(t / 1.); R = 390; l = Layer(W, H); c = l.c; g = cairo.RadialGradient(990, 380, 40, 1130, 520, R + 60); g.add_color_stop_rgb(0, .96, .76, .36); g.add_color_stop_rgb(.7, .74, .50, .19); g.add_color_stop_rgb(1, .34, .20, .07); c.arc(1130, 520, R + 52, 0, 7); c.set_source(g); c.fill()
    for q in range(70): a = q * math.tau / 70; c.arc(1130 + (R + 36) * math.cos(a), 520 + (R + 36) * math.sin(a), 7, 0, 7); c.set_source_rgb(.98, .80, .42); c.fill()
    s = "SOLI INVICTO COMITI"; ft = ImageFont.truetype(CINZEL, 62); over(f, l.arr()); n = len(s)
    for k, ch in enumerate(s):
        q = ss(t, .5 + .07 * k, .8 + .07 * k); a = math.pi + (k + .5) * math.pi / n; im = text(ch, CINZEL, 64, col=(74, 42, 14), shadow=0); poe(f, im, 1130 + (R - 34) * math.cos(a), 520 + (R - 34) * math.sin(a), 1., q, a + math.pi / 2)
    def fn(c):
        p = pessoa(c, 1130, 880, 560, bD=(2.5, .25), bE=(-.7, 1.0), capa=.6, frente=1); c.arc(1130 - 165, 640, 30, 0, 7); c.fill()
        for k in range(9): a = -math.pi / 2 + (k - 4) * .32; c.move_to(p[0] + 38 * math.cos(a - .08), p[1] + 38 * math.sin(a - .08)); c.line_to(p[0] + 84 * math.cos(a), p[1] + 84 * math.sin(a)); c.line_to(p[0] + 38 * math.cos(a + .08), p[1] + 38 * math.sin(a + .08)); c.close_path(); c.fill()
        return p
    a, p = silhueta(fn, (.62, .40, .14), (-.7, 1), (1, .88, .55), 1.1, 4); so = np.roll(np.roll(a[..., 3:4], 6, 0), 6, 1); f *= 1 - .5 * so; over(f, a); f += raios(t, p[0], p[1], (1, .9, .55), .16 * eio((t - 1.6) / 1.2), 130, 330, 9); X = up(np.exp(-((qx + .4 * qy - mix(200, 2300, (t / d))) / 170)**2)); f *= (1 + .35 * X)[..., None]; return f
def const3(t, d):
    f = ceu(t, [(0, "#1c2740"), (.45, "#7a5c60"), (.72, "#eea868"), (1, "#eea868")], (1120, 620), (1, .8, .5), .8, .35); g = morro(f, 860, 15, "#1d1a20", 12); x = mix(820, 960, t / d); P = {}
    a, _ = silhueta(lambda c: (pessoa(c, x - 90, g(x - 90) + 8, 400, capa=.6, **passo(t * 4.2, .27)), P.setdefault("s", pessoa(c, x + 110, g(x + 110) + 8, 430, capa=.7, **passo(t * 4.2 + .5, .27)))), (.05, .04, .05), (1, .6), (1, .85, .55), 1.); p = P["s"]; f += raios(t, p[0], p[1], (1, .92, .62), 1.0, 44, 480, 11); brilho(f, p[0], p[1], 190, OURO, .7); return poeira(over(f, a), t, .5)
def const4(t, d):
    q = eio((t - 2.4) / 2.2); k = eio((t - 3.0) / 1.) * fogo(t); f = studio(t, 960, 420, OURO, .26 * (1 - q)); brilho(f, 1480, 600, 640, (1, .60, .25), .42 * k); poe(f, luz3d("frente_s", .9 * (1 - q) + .02, .5 * (1 - q) + 1.5 * k, 1. * (1 - q) + .5 * k, cf=mixcor((.5, .66, 1), (1, .60, .28), q), cr=mixcor((1, 1, 1), (1, .6, .3), q)), 900, 680, 1.03 + .01 * t); chama(f, 1480, 660, 1.5, t, eio((t - 3.) / .8)); return poeira(f, t, .4)
def mixcor(a, b, u): return tuple(mix(x, y, u) for x, y in zip(a, b))
def chama(f, x, y, e, t, a=1.):
    if a <= 0: return f
    l = Layer(160, 260); c = l.c; s = 7 * math.sin(t * 7) + 4 * math.sin(t * 13); h = 120 + 10 * math.sin(t * 9)
    for k, (w, hh, col) in enumerate(((30, 1., (1, .45, .10, .75)), (21, .78, (1, .72, .25, .9)), (11, .5, (1, .96, .8, 1)))): c.move_to(80, 210); c.curve_to(80 - w * 1.6, 180, 80 - w * .7 + s * .4, 210 - h * hh * .6, 80 + s * hh, 210 - h * hh); c.curve_to(80 + w * .7 + s * .4, 210 - h * hh * .6, 80 + w * 1.6, 180, 80, 210); c.set_source_rgba(*col); c.fill()
    im = cv2.GaussianBlur(l.arr(), (0, 0), 2.2); poe(f, im, x, y - 80 * e, e, a); return brilho(f, x, y - 60 * e, 190 * e, (1, .6, .25), .5 * a)
