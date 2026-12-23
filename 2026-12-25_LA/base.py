"""base.py: apoio das cenas 16:9 do longo (luz, água, figuras articuladas, recortes, texto)."""
import json, functools
from cine import *
W, H, FPS = 1920, 1080, 30; HERE = os.path.dirname(os.path.abspath(__file__)); RB = "/tmp/la/rb/"; MU = "/tmp/la/mus/"; AR = "/tmp/la/art/"
OURO, AZUL, CREME = (1., .78, .42), (.55, .7, 1.), (1., .95, .85); AM = (255, 206, 110); BR = (246, 240, 228)
QW, QH = W // 4, H // 4; qy, qx = np.mgrid[0:QH, 0:QW].astype(np.float32); qx = qx * 4 + 2; qy = qy * 4 + 2
SM = fbm(2600, 1500, 4, 6, 11, 1, 1.3, .58); SM2 = fbm(2600, 1500, 7, 6, 12, .8, 2.4, .6); PAP = fbm(W + 200, H + 200, 90, 4, 77, gain=.75)
def up(q): return cv2.resize(q, (W, H), interpolation=cv2.INTER_LINEAR)
def rgb(q, col): return q[..., None] * np.array(col, np.float32)
def smoke(t, v=18, s=1., tex=None, seed=0):
    tex = SM if tex is None else tex
    return aff(tex, QW, QH, .25 * s, 1300 + v * t + seed * 91, 750 + seed * 37, border=cv2.BORDER_REFLECT_101)
def studio(t, cx=960, cy=480, col=OURO, k=.32, r=760, amb=(.018, .021, .032), fum=.6, v=16):
    """Fundo de estúdio escuro: mancha de luz com fumaça que anda."""
    d = np.exp(-(((qx - cx) / r)**2 + ((qy - cy) / (r * .8))**2)); s = smoke(t, v)
    return up(rgb(d * k * (1 - fum + fum * 1.5 * s), col) + np.array(amb, np.float32) * (1 + .8 * s[..., None]))
def raios(t, cx, cy, col=OURO, k=.5, r0=120, R=900, n=11, seed=0., rot=.05):
    """Feixes de luz saindo de um ponto (macios, giram devagar)."""
    dx, dy = qx - cx, qy - cy; d = np.sqrt(dx * dx + dy * dy); a = np.arctan2(dy, dx) + rot * t
    p = (.5 + .5 * np.cos(n * a + seed))**6 + .45 * (.5 + .5 * np.cos((2 * n + 1) * a - .23 * t + seed * 2))**8 + .3 * (.5 + .5 * np.cos((3 * n - 2) * a + .17 * t))**6
    f = p * np.exp(-np.maximum(d - r0, 0) / (R * .42)) * vss(d, r0 * .55, r0 * 1.1); return up(rgb(f * k, col))
_r = np.random.default_rng(99); PO = [(_r.random(), _r.random(), .3 + .7 * _r.random(), _r.random() * 6.28) for _ in range(90)]; G6, G14, G40 = glow(7, 2.), glow(15, 2.2), glow(42, 2.4)
def poeira(f, t, k=.5, n=70, col=CREME, vy=-9, area=(0, 0, W, H)):
    """Poeirinha na luz."""
    c = np.array(col, np.float32); x0, y0, x1, y1 = area
    for a, b, z, p in PO[:n]:
        x = x0 + (a * (x1 - x0) + 14 * z * t + 22 * math.sin(t * .5 + p)) % (x1 - x0); y = y0 + (b * (y1 - y0) + vy * z * t) % (y1 - y0); g = G14 if z > .75 else G6
        paste(f, g * c, x - g.shape[0] / 2, y - g.shape[0] / 2, k * z * z * (.55 + .45 * math.sin(t * 1.3 + p)), True)
    return f
@functools.lru_cache(None)
def GL(r, p=2.): return glow(r, p)
def brilho(f, x, y, r, col=OURO, a=1., p=2.): return paste(f, GL(int(r), p) * np.array(col, np.float32), x - int(r), y - int(r), a, True)
# ---------- 3D (Blender) reiluminado: passes key, fill e rim somados em luz linear
@functools.lru_cache(14)
def _png(n, esc=1.):
    a = cv2.cvtColor(cv2.imread(RB + n + ".png", -1), cv2.COLOR_BGRA2RGBA)
    if esc != 1: a = cv2.resize(a, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA)
    a = a.astype(np.float32) / 255; a[..., :3] = a[..., :3]**2.2 * a[..., 3:4]; return a
def luz3d(n, key=1., fill=0., rim=0., ck=(1, 1, 1), cf=(1, 1, 1), cr=(1, 1, 1), esc=1.):
    A = None; o = None
    for p, g, c in (("key", key, ck), ("fill", fill, cf), ("rim", rim, cr)):
        if g <= 0 and not (p == "key" and A is None): continue
        a = _png(f"{n}_{p}", esc); A = a[..., 3:4]; q = a[..., :3] * (g * np.array(c, np.float32)); o = q if o is None else o + q
    return np.concatenate([np.clip(o, 0, 4)**(1 / 2.2), A], 2)
def seq3d(pasta, fr, **k):
    i = int(fr); u = fr - i; a = luz3d(f"{pasta}/{i:03d}", **k)
    if u < .02: return a
    return a * (1 - u) + luz3d(f"{pasta}/{i + 1:03d}", **k) * u
def poe(f, s, x, y, esc=1., a=1., rot=0.):
    """Sprite com centro em (x, y), escala e giro."""
    h, w = s.shape[:2]; c, k = math.cos(rot) * esc, math.sin(rot) * esc; R = math.hypot(w, h) * esc / 2 + 2
    x0, y0, x1, y1 = max(0, int(x - R)), max(0, int(y - R)), min(W, int(x + R)), min(H, int(y + R))
    if x1 <= x0 or y1 <= y0: return f
    M = np.float32([[c, -k, x - x0 - c * w / 2 + k * h / 2], [k, c, y - y0 - k * w / 2 - c * h / 2]])
    q = cv2.warpAffine(s, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if esc < .6 else cv2.INTER_LINEAR); d = f[y0:y1, x0:x1]; d *= 1 - q[..., 3:4] * a; d += q[..., :3] * a; return f
def pm(a):
    a = cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255; a[..., :3] *= a[..., 3:4]; return a
@functools.lru_cache(None)
def recorte(n, caixa=None, alt=1000, ferro=5):
    """Peça de museu recortada do fundo liso (GrabCut) com máscara em cache."""
    arq = f"/tmp/la/mus/_{n}.png"
    if not os.path.exists(arq):
        a = cv2.imread(MU + n + ".jpg"); h, w = a.shape[:2]; x0, y0, x1, y1 = caixa; a = a[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; e = 1300 / a.shape[0]; a = cv2.resize(a, None, fx=e, fy=e, interpolation=cv2.INTER_AREA)
        m = np.zeros(a.shape[:2], np.uint8); q = 10; cv2.grabCut(a, m, (q, q, a.shape[1] - 2 * q, a.shape[0] - 2 * q), np.zeros((1, 65)), np.zeros((1, 65)), ferro, cv2.GC_INIT_WITH_RECT); m = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
        nn, lb, st, _ = cv2.connectedComponentsWithStats(m); m = np.where(lb == 1 + np.argmax(st[1:, 4]), 255, 0).astype(np.uint8); m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)), (0, 0), 1.3); cv2.imwrite(arq, np.dstack([a, m]))
    a = cv2.imread(arq, -1); ys, xs = np.where(a[..., 3] > 40); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; e = alt / a.shape[0]; return pm(cv2.resize(a, None, fx=e, fy=e, interpolation=cv2.INTER_AREA))
def varre(s, x, larg=.22, k=1.2, base=.45, inc=.3, col=(1, 1, 1)):
    """Luz que varre a peça: x de 0 a 1."""
    h, w = s.shape[:2]; X = np.arange(w, dtype=np.float32)[None] / w + inc * np.arange(h, dtype=np.float32)[:, None] / h; g = base + k * np.exp(-((X - x * (1 + inc)) / larg)**2)
    o = s.copy(); o[..., :3] *= g[..., None] * np.array(col, np.float32); return o
@functools.lru_cache(None)
def foto(arq, w=None, h=None):
    a = cv2.cvtColor(cv2.imread(arq), cv2.COLOR_BGR2RGB); e = (w / a.shape[1]) if w else (h / a.shape[0]) if h else 1
    return (cv2.resize(a, None, fx=e, fy=e, interpolation=cv2.INTER_AREA if e < 1 else cv2.INTER_CUBIC).astype(np.float32) / 255)
def tela(a, cx, cy, s): return aff(a, W, H, s, cx, cy, border=cv2.BORDER_REPLICATE)
# ---------- céu, mar
def ceu(t, stops, sol=None, col=(1, .75, .45), k=.5, nuv=.25, ncol=(1, .9, .8), v=14, r=520):
    ys = (np.arange(QH) * 4 + 2) / H; g = np.stack([np.interp(ys, [s[0] for s in stops], [hexc(s[1])[c] for s in stops]) for c in range(3)], 1).astype(np.float32); q = np.repeat(g[:, None], QW, 1)
    c = np.clip(smoke(t, v, 1., SM2) * 1.35 - .35, 0, 1); d = 1.
    if sol: D = np.sqrt((qx - sol[0])**2 + (qy - sol[1])**2); d = .35 + 1.3 * np.exp(-D / 620); q = q + rgb(k * np.exp(-D / r) + .5 * k * np.exp(-(D / 130)**2), col)
    q = q + rgb(c * nuv * d, ncol); return up(q)
def mar(f, hy, t, col=(.10, .16, .24), k=.62, amp=9., brilho_x=None, bcol=OURO, bk=.5):
    """Água abaixo de hy: reflexo com ondas e trilha de luz."""
    n = H - hy; yy, xx = np.mgrid[0:n, 0:W].astype(np.float32); dep = yy / n; w1 = np.sin(yy * (.9 - .62 * dep) + t * 2.6 + 1.8 * np.sin(xx * .006 + t * .5)) * (1 + 6 * dep)
    mx = xx + w1 * amp * (.25 + dep); my = np.clip(hy - 2 - yy * .92 - w1 * 2.2, 0, hy - 1); r = cv2.remap(f[:hy], mx, my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = k * (1 - .55 * dep)[..., None]; o = r * m + np.array(col, np.float32) * (1 - m)
    if brilho_x is not None:
        g = np.exp(-((xx - brilho_x) / (60 + 420 * dep))**2) * np.clip(np.sin(xx * .05 * (1.4 - dep) + yy * (1.1 - .75 * dep) + t * 3.1) + np.sin(xx * .021 - t * 1.9 + yy * .37) - .55, 0, 2)
        o += rgb(g * bk, bcol)
    f[hy:] = o; return f
def neblina(f, t, y0, y1, col=(.8, .85, .95), k=.5, v=22):
    s = smoke(t, v, 1.1, SM); m = vss(qy, y0, (y0 + y1) / 2) * (1 - vss(qy, (y0 + y1) / 2, y1)); a = up(np.clip(m * (s * 1.4 - .1), 0, 1) * k)[..., None]; f *= 1 - a; f += a * np.array(col, np.float32); return f
# ---------- figura articulada (silhueta adulta)
P0 = dict(inc=0., cab=0., bE=(-.12, -.05), bD=(.12, .05), pE=(-.07, 0.), pD=(.07, 0.), casaco=0., capa=0., chapeu=0, saia=0., largo=1.)
def pessoa(c, x, y, h, **p):
    """Silhueta de pé em (x, y), altura h. Ângulos a partir da vertical para baixo, positivo = direita. b* = (ombro, cotovelo), p* = (coxa, joelho)."""
    p = {**P0, **p}; S = math.sin; C_ = math.cos; L = p["largo"]; c.save(); c.translate(x, y); c.scale(h, h); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def pt(o, a, l): return o[0] + l * S(a), o[1] + l * C_(a)
    def memb(a, b, w0, w1):
        n = 26
        for k in range(n + 1): u = k / n; c.arc(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, (w0 + (w1 - w0) * u) / 2, 0, 7); c.fill()
    pes = []
    for (a, j), sx in ((p["pE"], -.045), (p["pD"], .045)):
        jo = pt((sx * L, 0), a, .245); to = pt(jo, a - j, .235); pes.append(to[1])
    q = -max(pes) - .02; qd = (0, q); om = (qd[0] + .315 * S(p["inc"]), q - .315 * C_(p["inc"]))
    for (a, j), sx in ((p["pE"], -.045), (p["pD"], .045)):
        o = (sx * L, q); jo = pt(o, a, .245); to = pt(jo, a - j, .235); memb(o, jo, .092, .066); memb(jo, to, .066, .042); d = 1 if a - j >= -.02 or sx > 0 else -1; memb(to, (to[0] + .042 * (1 if p.get("frente") is None else (1 if sx > 0 else -1)), to[1] + .008), .038, .026)
    if p["saia"]: v = p["saia"]; c.move_to(-.085, q - .06); c.line_to(.085, q - .06); c.curve_to(.11, q + .15, .13 + .02 * v, q + .3, .15 + .03 * v, -.03); c.curve_to(.05, -.01, -.05, -.05, -.14 + .03 * v, -.03); c.curve_to(-.13, q + .3, -.11, q + .15, -.085, q - .06); c.fill()
    pe = lambda u, w: (qd[0] + (om[0] - qd[0]) * u + w * C_(p["inc"]), qd[1] + (om[1] - qd[1]) * u + w * S(p["inc"]))      # contorno do tronco
    path(c, [pe(-.12, -.075 * L), pe(.35, -.074 * L), pe(.8, -.108 * L), pe(1.0, -.098 * L), pe(1.1, -.03), pe(1.1, .03), pe(1.0, .098 * L), pe(.8, .108 * L), pe(.35, .074 * L), pe(-.12, .075 * L)]); c.fill()
    if p["casaco"]: v = p["casaco"]; c.move_to(*pe(.4, -.08)); c.line_to(*pe(.4, .08)); c.curve_to(.10, q + .05, .12 + .03 * v, q + .13, .115 + .05 * v, q + .2); c.line_to(-.115 + .05 * v, q + .2); c.curve_to(-.12 + .03 * v, q + .13, -.10, q + .05, *pe(.4, -.08)); c.fill()
    if p["capa"]: v = p["capa"]; c.move_to(*pe(1.0, -.09)); c.line_to(*pe(1.0, .07)); c.curve_to(.02, q, -.02 - .04 * v, q + .15, -.03 - .05 * v, q + .30); c.line_to(-.17 - .10 * v, q + .27); c.curve_to(-.17 - .05 * v, q + .1, -.13, q - .1, *pe(1.0, -.09)); c.fill()
    for (a, j), sx in ((p["bE"], -.092 * L), (p["bD"], .092 * L)):
        o = pe(.95, sx); co = pt(o, a, .155); ma = pt(co, a + j, .15); memb(o, co, .058, .044); memb(co, ma, .044, .032); c.arc(ma[0], ma[1], .021, 0, 7); c.fill()
    pc = (om[0] + .06 * S(p["inc"]), om[1] - .055); memb(om, pc, .055, .045); hc = (pc[0] + .05 * S(p["inc"] + p["cab"]), pc[1] - .055); c.save(); c.translate(*hc); c.rotate(p["inc"] * .6 + p["cab"]); c.scale(1, 1.22); c.arc(0, 0, .054, 0, 7); c.restore(); c.fill()
    if p["chapeu"]: c.save(); c.translate(hc[0], hc[1] - .035); c.rotate(p["cab"] - .06); c.scale(1, .30); c.arc(0, 0, .098, 0, 7); c.restore(); c.fill(); c.save(); c.translate(hc[0] - .005, hc[1] - .055); c.scale(1, .55); c.arc(0, 0, .066, 0, 7); c.restore(); c.fill()
    c.restore(); return x + hc[0] * h, y + hc[1] * h
def passo(ph, amp=.42):
    """Ciclo de passo: devolve pernas e braços."""
    a, b = math.sin(ph), math.sin(ph + math.pi); k = lambda s, co: .12 + .75 * max(0, co)
    return dict(pE=(amp * a, k(a, math.cos(ph))), pD=(amp * b, k(b, math.cos(ph + math.pi))), bE=(-amp * .8 * a, .25), bD=(-amp * .8 * b, .25))
def silhueta(fn, col=(.012, .014, .022), luz=None, lcol=OURO, lk=.8, esp=3):
    """Desenha com fn(ctx) e põe luz de contorno vinda de `luz` = (dx, dy)."""
    l = Layer(W, H); l.c.set_source_rgb(*col); r = fn(l.c); a = l.arr()
    if luz:
        al = a[..., 3]; e = np.clip(al - np.roll(np.roll(al, int(luz[1] * esp), 0), int(luz[0] * esp), 1), 0, 1); a[..., :3] += rgb(cv2.GaussianBlur(e, (0, 0), 1.1) * al * lk, lcol)
    return a, r
def mil(f, s, x, y, tam, t, col=AM, sobe=40):
    """Contador +1000 que salta com mola e some subindo."""
    if t < 0: return f
    e = eob(t / .35, 1.6); a = ss(t, 0, .12); tx = text(s, BLACK, tam, col=col, blur=16); return poe(f, tx, x, y - sobe * eio(t / 2.4), max(.05, e), a)
PIPO, PIPO_P = pipo_sprite(150), pipo_sprite(150, pisca=True)
def pipo(f, x, y, h, t, luz=(1, 1, 1), pulo=0., amassa=0., pisca=False, sombra=.5, rot=0.):
    """Pipo pequena, com pés em (x, y): respira, amassa e pula com sombra de contato."""
    s = (PIPO_P if pisca else PIPO).copy(); s[..., :3] *= np.array(luz, np.float32); e = h / 150; sq = 1 + .018 * math.sin(t * 2.2) - amassa
    if sombra: l = Layer(int(h * 1.6), int(h * .4)); l.c.translate(h * .8, h * .2); l.c.scale(1, .2); l.c.arc(0, 0, h * .46 * (1 - .4 * min(1, pulo / h)), 0, 7); l.c.set_source_rgba(0, 0, 0, sombra); l.c.fill(); paste(f, cv2.GaussianBlur(l.arr(), (0, 0), 3), x - h * .8, y - h * .2)
    s = cv2.resize(s, (max(2, int(s.shape[1] * e * (2 - sq))), max(2, int(h * sq))), interpolation=cv2.INTER_AREA); return poe(f, s, x, y - pulo - s.shape[0] / 2 + 2, 1., 1., rot)
