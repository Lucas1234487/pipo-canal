"""Cenários e cores dos três temas. Placas estáticas: desenhadas uma vez, em 1,25x, e só movidas pela câmera (com paralaxe)."""
import math, random
import numpy as np, cairo, cv2
import letras as T
from pipo import hexc
X0, Y0, PW, PH, RS = -520, -300, 2960, 1640, 1.25       # retângulo do mundo coberto pelas placas
W_, H_ = int(PW * RS), int(PH * RS)

def surf(): s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W_, H_); c = cairo.Context(s); c.scale(RS, RS); c.translate(-X0, -Y0); return s, c
def arr(s): return np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_stride() // 4, 4)[:, :s.get_width()].copy()
def bgr(h): r, g, b = hexc(h); return np.array([b, g, r], np.float32)
def ruido(sem, w, h, esc, oit=4):
    r = np.random.default_rng(sem); o = np.zeros((h, w), np.float32); a = 1.0
    for k in range(oit):
        n = r.random((max(2, int(h / esc) + 2), max(2, int(w / esc) + 2)), np.float32); o += a * cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC); a *= .5; esc = max(2, esc / 2)
    return (o - o.min()) / (o.max() - o.min())
def grade():
    y, x = np.mgrid[0:H_:4, 0:W_:4].astype(np.float32); return x / RS + X0, y / RS + Y0
def sobe(a): return cv2.resize(a, (W_, H_), interpolation=cv2.INTER_LINEAR)
def dither(a, sem=1, k=1.2): return np.clip(a * 255 + np.random.default_rng(sem).normal(0, k, a.shape[:2])[..., None], 0, 255).astype(np.uint8)

def serio(cfg):
    """Dourado sobre quase preto: parede com a marca em eco (energia da capa), raios saindo do disco, chão de laca."""
    x, y = grade(); D = cfg["disco"]; g, m, e = bgr(cfg["luz"]), bgr(cfg["meio"]), bgr(cfg["escuro"])
    d = np.hypot(x - D[0], (y - D[1])); a = np.arctan2(y - D[1], x - D[0])
    l = np.exp(-(d / 760) ** 1.25) * 1.0; raio = np.zeros_like(a)
    for k, f, p in ((.5, 9, .3), (.3, 17, 1.7), (.25, 31, .9)): raio += k * np.sin(a * f + p)
    l *= 1 + .26 * raio * np.clip((d - 160) / 300, 0, 1); l2 = .32 * np.exp(-((x - 520) / 900) ** 2 - ((y - 420) / 560) ** 2)
    par = e + (m - e) * np.clip(l + l2, 0, 1)[..., None] + (g - m) * (np.clip(l - .45, 0, 1) ** 1.5)[..., None] * .75
    par = sobe(par.astype(np.float32)); par *= (.90 + .2 * ruido(4, W_, H_, 260, 5))[..., None]
    s, c = surf(); c.set_line_join(1)                                   # PIPO / POP em contorno, como a marca
    for r in range(-2, 6):
        yy = 60 + r * 235; w = "PIPOPOP " * 3; k = .30 - .035 * abs(r - 1)
        T.caminho(c, T.LARGA, w, 262, 960 + (r % 2) * 210 - 105, yy + 90); c.set_line_width(3); c.set_source_rgba(*hexc(cfg["luz"]), max(.05, k)); c.stroke()
    o = arr(s).astype(np.float32) / 255; peso = sobe(np.clip(.25 + 1.2 * np.exp(-(d / 800) ** 2), 0, 1))[..., None]; par = par * (1 - o[..., 3:] * peso) + o[..., :3] * peso
    yy = np.arange(H_, dtype=np.float32) / RS + Y0                        # chão: laca escura com a poça de luz
    ch = np.clip((yy - 806) / 300, 0, 1); poca = sobe((np.exp(-((x - 1350) / 720) ** 2) * .95 + np.exp(-((x - 640) / 620) ** 2) * .55).astype(np.float32))
    prof = np.exp(-((yy - 880) / 120) ** 2)[:, None]; chao = e * .55 + (m * 1.02 - e * .55) * (poca * prof)[..., None] + (g - m) * ((poca * prof) ** 3)[..., None] * .35
    veio = cv2.resize(ruido(9, W_ // 8, H_, 12, 3), (W_, H_)); chao = chao * (.86 + .28 * veio[..., None])
    mk = np.clip((yy - 803) / 6, 0, 1)[:, None, None]; f = par * (1 - mk) + chao * mk; bord = np.exp(-((yy - 805) / 3.2) ** 2)[:, None, None]; f = f + g * bord * .30 * np.clip(poca, 0, 1)[..., None]
    return [(dither(np.clip(f, 0, 1)), 1.0)]

def cinema(cfg):
    """Estúdio vazio: parede de concreto, um disco de luz, chão fosco. Quase sem cor. `fundo` troca a parede por um quadro do vídeo."""
    x, y = grade(); D = cfg["disco"]; g, m, e = bgr(cfg["luz"]), bgr(cfg["meio"]), bgr(cfg["escuro"]); d = np.hypot(x - D[0], y - D[1])
    if cfg.get("fundo"):
        im = cv2.imread(cfg["fundo"]); h, w = im.shape[:2]; k = max(W_ / w, H_ / h); im = cv2.resize(im, None, fx=k, fy=k); h, w = im.shape[:2]; im = im[(h - H_) // 2:, (w - W_) // 2:][:H_, :W_]
        im = cv2.GaussianBlur(cv2.resize(im, (W_ // 4, H_ // 4)), (0, 0), 5); par = sobe(im.astype(np.float32) / 255); par = par * .34 + par.mean(2, keepdims=True) * .12
    else:
        l = .78 * np.exp(-(d / 640) ** 1.15) + .30 * np.exp(-((x - 560) / 800) ** 2 - ((y - 460) / 500) ** 2)
        par = sobe((e + (m - e) * np.clip(l, 0, 1)[..., None] + (g - m) * (np.clip(l - .4, 0, 1) ** 1.4)[..., None] * .55).astype(np.float32))
        par *= (.80 + .30 * ruido(12, W_, H_, 420, 6) + .06 * ruido(13, W_, H_, 14, 2))[..., None]
    yy = np.arange(H_, dtype=np.float32) / RS + Y0
    poca = sobe((np.exp(-((x - 1400) / 700) ** 2) + np.exp(-((x - 640) / 640) ** 2) * .55).astype(np.float32)); prof = np.exp(-((yy - 850) / 130) ** 2)[:, None]
    chao = e * .6 + (m * 1.05 - e * .6) * (poca * prof)[..., None]; chao *= (.78 + .36 * cv2.resize(ruido(15, W_ // 5, H_, 26, 5), (W_, H_)) + .10 * ruido(16, W_, H_, 6, 2))[..., None]
    mk = np.clip((yy - 800) / 26, 0, 1)[:, None, None]; f = par * (1 - mk) + chao * mk
    return [(dither(np.clip(f, 0, 1), 2, 1.6), 1.0)]

def _papel_tex(sem=21): t = ruido(sem, W_, H_, 7, 3) * .5 + ruido(sem + 1, W_, H_, 90, 3) * .5; return (.93 + .13 * t)[..., None]
def _camada(cam, path, cor, sombra=(9, 13, 9, .34), borda=True):
    """Uma folha: sombra macia na de baixo, fio claro na borda de cima (a espessura do corte)."""
    s, c = surf(); path(c); c.set_source_rgb(1, 1, 1); c.fill(); a = arr(s)[..., 3].astype(np.float32) / 255; dx, dy, bl, k = sombra
    sh = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, dx * RS], [0, 1, dy * RS]]), (W_, H_)), (0, 0), bl * RS); cam *= (1 - k * sh * (1 - a))[..., None]
    cor = bgr(cor) if isinstance(cor, str) else cor; f = np.broadcast_to(cor, cam.shape).copy()
    if borda: e = np.clip(a - cv2.warpAffine(a, np.float32([[1, 0, 1.5], [0, 1, 3.2 * RS]]), (W_, H_)), 0, 1)[..., None]; f = f * (1 - .5 * e) + .5 * e * np.float32([.86, .95, 1.0])
    a = a[..., None]; cam[:] = cam * (1 - a) + f * a
def _monte(cx, base, larg, alt, n, sem):
    """Curvas de nível empilhadas: devolve [(caminho, fração da altura)]"""
    r = random.Random(sem); ph = [r.uniform(0, 6.28) for _ in range(4)]; o = []
    for i in range(n):
        u = i / (n - 1); y1 = base - alt * u; w = larg * (1 - u) ** 1.15 + larg * .05; esp = alt / (n - 1) + 14
        def p(c, w=w, y1=y1, u=u, i=i):
            c.new_path(); N = 40; r_ = [w * (1 + .10 * math.sin(3 * k / N * math.pi + ph[0] + i * .22) + .05 * math.sin(7 * k / N * math.pi + ph[1])) for k in range(N + 1)]
            pts = [(cx - math.cos(k / N * math.pi) * r_[k], y1 - math.sin(k / N * math.pi) * (esp * .9 + w * .05)) for k in range(N + 1)]
            c.move_to(pts[0][0], y1); [c.line_to(*q) for q in pts]; c.curve_to(cx + w * .6, y1 + 10 + w * .07, cx - w * .6, y1 + 10 + w * .07, pts[0][0], y1); c.close_path()
        o.append((p, u))
    return o
def _pinho(c, x, y, h):
    c.new_path()
    for k in range(3): w = h * (.34 - .07 * k); yy = y - h * (.16 + .25 * k); c.move_to(x - w, yy); c.line_to(x, yy - h * .42); c.line_to(x + w, yy); c.close_path()
    c.rectangle(x - h * .05, y - h * .18, h * .1, h * .2)
def papel(cfg):
    """O mundo do 3D: céu petróleo, montes em curva de nível, chão em folhas. Luz de cima à esquerda."""
    P = cfg; yy = np.linspace(0, 1, H_, dtype=np.float32)[:, None, None]; mix = lambda a, b, k: bgr(a) * (1 - k) + bgr(b) * k; tex = _papel_tex()
    ceu = np.ones((H_, W_, 3), np.float32) * (bgr(P["ceu"]) * (1 - yy * .55) + bgr(P["ceu2"]) * yy * .55)
    for r, k in ((560, .10), (430, .10), (310, .12)): _camada(ceu, lambda c, r=r: (c.new_path(), c.arc(*P["disco"][:2], r, 0, 7)), tuple(mix(P["ceu2"], P["creme"], .10 + (560 - r) / 900)), (5, 7, 10, .16), False)
    longe = [(p, u) for p, u in _monte(1990, 860, 640, 430, 8, 5)]; ceu2 = ceu
    for p, u in longe: _camada(ceu2, p, mix(P["verde"], P["areia"], u) * .92 + bgr(P["ceu"]) * .08, (6, 9, 7, .30))
    for p, u in _monte(-160, 850, 560, 400, 8, 8): _camada(ceu2, p, mix(P["verde"], P["areia"], u) * .92 + bgr(P["ceu"]) * .08, (6, 9, 7, .30))
    def nuvem(c, x, y, k): c.new_path(); [(c.new_sub_path(), c.arc(x + a * k, y + b * k, r * k, 0, 7)) for a, b, r in ((-70, 0, 34), (-25, -22, 46), (32, -14, 40), (76, 4, 28))]; c.rectangle(x - 74 * k, y - 4 * k, 154 * k, 37 * k)
    for x, y, k in ((250, 215, 1.15), (905, 118, .85), (-250, 90, 1.0), (1985, 150, .9)):      # nuvens penduradas por linha
        _camada(ceu2, lambda c, x=x, y=y, k=k: (c.new_path(), c.rectangle(x - 1.3, Y0, 2.6, y - Y0)), P["petroleo"], (4, 5, 4, .25), False); _camada(ceu2, lambda c, x=x, y=y, k=k: nuvem(c, x, y, k), P["creme"], (10, 14, 10, .32))
    def onda(y, A, f, ph): return lambda c: (c.new_path(), c.move_to(X0, Y0 + PH), [c.line_to(xx, y + A * math.sin(xx * f + ph) + A * .4 * math.sin(xx * f * 2.7 + ph * 2)) for xx in range(X0, X0 + PW + 20, 16)], c.line_to(X0 + PW, Y0 + PH), c.close_path())
    for y, A, f, ph, cor in ((742, 26, .0042, .4, mix(P["verde"], P["musgo"], .3)), (790, 20, .0050, 2.2, mix(P["verde"], P["musgo"], .75))): _camada(ceu2, onda(y, A, f, ph), cor)
    for x, y, h in ((-60, 806, 92), (56, 800, 66), (1246, 790, 60), (1790, 800, 96), (1880, 806, 70), (2080, 800, 88), (-300, 800, 80)): _camada(ceu2, lambda c, x=x, y=y, h=h: _pinho(c, x, y, h), P["petroleo"], (8, 6, 5, .34))
    for y, A, f, ph, cor in ((828, 7, .006, 1.1, bgr(P["creme"])), (962, 9, .0052, 3.0, bgr(P["areia"])), (1010, 9, .0046, .6, bgr(P["terra"]))): _camada(ceu2, onda(y, A, f, ph), cor, (0, -7, 8, .30) if y > 900 else (6, 10, 9, .30))
    ceu2 *= tex; lx = np.linspace(1.06, .90, W_, dtype=np.float32)[None, :, None]; return [(dither(np.clip(ceu2 * lx, 0, 1), 3, 1.0), 1.0)]
