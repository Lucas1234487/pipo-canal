"""cine.py: motor de pintura por código (numpy + OpenCV + cairo) para cenas de luz: céu, nuvem em volume, halo, brilho, película.
Cores em float32 0..1 (RGB). Camadas RGBA pré-multiplicadas."""
import math, os, cv2, cairo, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
cv2.setNumThreads(1)
F = os.path.dirname(os.path.abspath(__file__)) + "/fontes/"
if not os.path.isdir(F): F = "/tmp/la/fonts/"
BLACK, WIDE6, PLAY_I, PLAY_B, CINZEL, CORM, ARCH6, FRAU = [F + x + ".ttf" for x in ("Archivo_wdth_wght_125_900", "Archivo_wdth_wght_125_600",
    "Playfair_Display_ital_wght_1_500", "Playfair_Display_wght_700", "Cinzel_wght_600", "Cormorant_Garamond_ital_wght_1_500", "Archivo_wght_600", "Fraunces_wght_600")]

def hexc(s): s = s.lstrip("#"); return np.array([int(s[i:i+2], 16) / 255 for i in (0, 2, 4)], np.float32)
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(x, a=0., b=1.):
    u = cl((x - a) / (b - a)); return u * u * (3 - 2 * u)
def eio(x): x = cl(x); return x * x * x * (x * (6 * x - 15) + 10)
def eob(x, k=1.2): x = cl(x) - 1; return x * x * ((k + 1) * x + k) + 1
def mix(a, b, u): return a + (b - a) * u
def vss(x, a, b):
    u = np.clip((x - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)

def fbm(w, h, base=6, oct=6, seed=0, sx=1.0, sy=1.0, gain=.55, tile=False):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); a = 1.; tot = 0
    for o in range(oct):
        gh, gw = max(2, int(base * 2**o * sy * h / max(w, h)) + 2), max(2, int(base * 2**o * sx * w / max(w, h)) + 2)
        g = r.random((gh, gw)).astype(np.float32)
        if tile: g[:, -1] = g[:, 0]
        out += a * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC); tot += a; a *= gain
    out /= tot; lo, hi = np.percentile(out, [1, 99]); return np.clip((out - lo) / (hi - lo), 0, 1)

def aff(img, W, H, s=1., cx=None, cy=None, tx=0., ty=0., rot=0., border=cv2.BORDER_CONSTANT, inter=cv2.INTER_LINEAR):
    """Amostra img numa tela WxH: o ponto (cx, cy) da imagem cai no centro da tela + (tx, ty), com escala s."""
    h, w = img.shape[:2]; cx = w / 2 if cx is None else cx; cy = h / 2 if cy is None else cy
    c, k = math.cos(rot) * s, math.sin(rot) * s
    M = np.float32([[c, -k, W / 2 + tx - c * cx + k * cy], [k, c, H / 2 + ty - k * cx - c * cy]])
    return cv2.warpAffine(img, M, (W, H), flags=inter, borderMode=border)

def over(dst, src, a=1.):
    """dst RGB <- src RGBA pré-multiplicada."""
    if a <= 0: return dst
    dst *= (1 - src[..., 3:4] * a); dst += src[..., :3] * a; return dst

def paste(dst, spr, x, y, a=1., add=False):
    """Cola sprite RGBA pré-mult. (ou RGB aditivo) com canto em (x, y)."""
    x, y = int(round(x)), int(round(y)); H, W = dst.shape[:2]; h, w = spr.shape[:2]
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0 or a <= 0: return dst
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x]; d = dst[y0:y1, x0:x1]
    if add: d += s[..., :3] * a
    elif dst.shape[2] == 4: d *= (1 - s[..., 3:4] * a); d += s * a
    else: d *= (1 - s[..., 3:4] * a); d += s[..., :3] * a
    return dst

class Layer:
    """Camada cairo WxH -> RGBA float pré-multiplicada."""
    def __init__(s, w, h):
        s.w, s.h = w, h; s.sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); s.c = cairo.Context(s.sf)
    def arr(s):
        s.sf.flush(); a = np.ndarray((s.h, s.w, 4), np.uint8, s.sf.get_data())
        return cv2.cvtColor(a, cv2.COLOR_BGRA2RGBA).astype(np.float32) / 255
def path(c, pts, close=True):
    """Curva suave (Catmull-Rom) pelos pontos."""
    n = len(pts); g = lambda i: pts[i % n] if close else pts[max(0, min(n - 1, i))]
    c.move_to(*pts[0])
    for i in range(n if close else n - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        c.curve_to(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, *p2)
    if close: c.close_path()

def glow(r, p=2.0, col=(1, 1, 1)):
    """Brilho radial RGB (aditivo), raio r."""
    y, x = np.mgrid[-r:r, -r:r].astype(np.float32); d = np.sqrt(x * x + y * y) / r
    g = np.clip(1 - d, 0, 1) ** p; return g[..., None] * np.array(col, np.float32)

def bloom(img, th=.75, k=.5, sig=18, d=4):
    s = cv2.resize(img, (img.shape[1] // d, img.shape[0] // d), interpolation=cv2.INTER_AREA)
    s = np.maximum(s - th, 0); s = cv2.GaussianBlur(s, (0, 0), sig / d) + .5 * cv2.GaussianBlur(s, (0, 0), 3 * sig / d)
    return img + k * cv2.resize(s, (img.shape[1], img.shape[0]))

_g = {}
def film(img, i, grain=.022, vig=.28, lift=(.012, .012, .02), tint=(1, 1, 1)):
    H, W = img.shape[:2]
    if (W, H) not in _g:
        r = np.random.default_rng(7); y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((x - W / 2) / (W * .62))**2 + ((y - H / 2) / (H * .62))**2)
        _g[W, H] = ([cv2.GaussianBlur(r.standard_normal((H, W)).astype(np.float32), (0, 0), .8)[..., None] * 1.6 for _ in range(7)], vss(d, .55, 1.45)[..., None])
    gr, v = _g[W, H]
    img = img * (1 - vig * v) * np.array(tint, np.float32) + np.array(lift, np.float32)
    img = img + grain * gr[i * 3 % 7]
    return img

def out8(img): return (np.clip(img, 0, 1) * 255 + .5).astype(np.uint8)

_tc = {}
def text(s, font, size, col=(255, 255, 255), track=0, shadow=.75, blur=10, stroke=0, scol=(0, 0, 0)):
    """Texto -> RGBA pré-mult. com sombra suave. Devolve sprite (margem 40)."""
    k = (s, font, size, tuple(col), track, shadow, blur, stroke)
    if k in _tc: return _tc[k]
    f = ImageFont.truetype(font, size); m = 40
    w = sum(f.getlength(ch) + track for ch in s) - track if track else f.getlength(s)
    asc, desc = f.getmetrics(); im = Image.new("L", (int(w) + 2 * m, asc + desc + 2 * m), 0); d = ImageDraw.Draw(im)
    st = Image.new("L", im.size, 0); ds = ImageDraw.Draw(st)
    def put(d, sw):
        if track:
            x = m
            for ch in s: d.text((x, m), ch, font=f, fill=255, stroke_width=sw); x += f.getlength(ch) + track
        else: d.text((m, m), s, font=f, fill=255, stroke_width=sw)
    put(d, 0); put(ds, stroke + 2)
    A = np.asarray(im, np.float32) / 255; S = cv2.GaussianBlur(np.asarray(st, np.float32) / 255, (0, 0), blur) * shadow * 1.4
    if stroke: S = np.maximum(S, np.asarray(st, np.float32) / 255)
    S = np.clip(S, 0, 1); o = np.zeros(A.shape + (4,), np.float32); c = np.array(col, np.float32) / 255; sc = np.array(scol, np.float32) / 255
    o[..., :3] = c * A[..., None] + sc * (S * (1 - A))[..., None]; o[..., 3] = A + S * (1 - A)
    if len(_tc) > 80: _tc.clear()
    _tc[k] = o; return o
def put_text(dst, s, font, size, x, y, a=1., anchor="mm", **k):
    """Ancora pelo corpo do texto (sem a margem)."""
    t = text(s, font, size, **k); h, w = t.shape[:2]
    X = {"l": x - 40, "m": x - w / 2, "r": x - w + 40}[anchor[0]]; return paste(dst, t, X, y - h / 2, a)

_pf = {}
def cloud(w, h, balls, light=(-.45, -.8), seed=0, col_l=(1, 1, 1), col_d=(.25, .3, .42), dens=.55, n=26, solto=1.25, ybase=None):
    """Nuvem em volume por tufos macios: cada esfera (x, y, r, z) vira n tufos com ruído, pintados de trás para a frente.
    Tufo do lado da luz clareia; o miolo de baixo escurece. RGBA pré-mult."""
    r = np.random.default_rng(seed)
    if not _pf:
        yy, xx = np.mgrid[-1:1:160j, -1:1:160j].astype(np.float32); d = np.sqrt(xx * xx + yy * yy)
        for k in range(10):
            q = fbm(160, 160, 5, 5, 900 + k); a = np.clip((1 - d) * 1.55 - .75 * q, 0, 1); _pf[k] = (a * a * (3 - 2 * a), xx, yy, q)
    out = np.zeros((h, w, 4), np.float32); ps = []; lx, ly = light; m = math.hypot(lx, ly); lx /= m; ly /= m
    ys = [b[1] for b in balls]; y0, y1 = min(ys), max(ys) + 1; cl_, cd = np.array(col_l, np.float32), np.array(col_d, np.float32)
    for x, y, R, z in balls:
        for _ in range(n):
            a = r.random() * 6.283; d = R * r.random()**.5 * solto * .8; dx, dy = d * math.cos(a), d * .85 * math.sin(a)
            lum = .5 + .55 * (dx * lx + dy * ly) / R + .22 * (1 - (y - y0) / (y1 - y0)) - .10; ps.append((z + .55 * R * (dx * lx + dy * ly) / R + r.random() * 30, x + dx, y + dy, R * (.32 + .42 * r.random()), lum + .12 * r.random()))
    for z, x, y, R, lum in sorted(ps):
        t, xx, yy, q = _pf[int(r.integers(10))]; k = max(8, int(2 * R)); X, Y = int(x - R), int(y - R)
        L = np.clip(lum + .30 * (xx * lx + yy * ly) + .22 * (q - .5), 0, 1)[..., None]; A = (t * dens)[..., None]
        if r.random() < .5: A, L = A[:, ::-1], L
        spr = np.concatenate([(cd + (cl_ - cd) * L**1.25) * A, A], 2); paste(out, cv2.resize(spr, (k, k), interpolation=cv2.INTER_AREA), X, Y)
    return out

def halo_layer(size, R, core=.0):
    """Anel de 22 graus: borda interna nítida e avermelhada, miolo mais escuro, cauda azulada para fora. (add RGB, escurecimento)"""
    y, x = np.mgrid[0:size, 0:size].astype(np.float32); c = size / 2; q = np.sqrt((x - c)**2 + (y - c)**2) / R
    def prof(sh, w): return np.where(q < 1 + sh, np.exp(-((q - 1 - sh) / .018)**2), np.exp(-(q - 1 - sh) / w))
    rgb = np.dstack([prof(-.012, .085), prof(.006, .12) * .95, prof(.022, .17) * .93]).astype(np.float32)
    rgb *= (np.clip((size / 2 / R - q) / .25, 0, 1))[..., None]
    dark = (1 - vss(q, .90, 1.0)) * vss(q, .0, .25); return rgb, dark.astype(np.float32)

HEXV = [(math.cos(k * math.pi / 3 + math.pi / 6), math.sin(k * math.pi / 3 + math.pi / 6)) for k in range(6)]
def crystal(c, x, y, r, th, ax, ay, az, bright=1., tint=(.62, .8, 1.), L=(-.3, -.8, .5), lw=1.):
    """Prisma de gelo hexagonal em 3D (raio r, meia altura th*r) girado por ax, ay, az."""
    cx, sx, cy, sy, cz, sz = math.cos(ax), math.sin(ax), math.cos(ay), math.sin(ay), math.cos(az), math.sin(az)
    def T(p):
        X, Y, Z = p; Y, Z = Y * cx - Z * sx, Y * sx + Z * cx; X, Z = X * cy + Z * sy, -X * sy + Z * cy; return X * cz - Y * sz, X * sz + Y * cz, Z
    top = [T((a, b, th)) for a, b in HEXV]; bot = [T((a, b, -th)) for a, b in HEXV]
    fs = [top, bot[::-1]] + [[bot[k], bot[(k + 1) % 6], top[(k + 1) % 6], top[k]] for k in range(6)]
    fs.sort(key=lambda f: sum(p[2] for p in f) / len(f)); l = math.sqrt(sum(v * v for v in L))
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for f in fs:
        u = [f[1][i] - f[0][i] for i in range(3)]; v = [f[2][i] - f[1][i] for i in range(3)]
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]); m = math.sqrt(sum(q * q for q in n)) or 1
        d = sum(n[i] * L[i] for i in range(3)) / m / l; front = n[2] > 0
        c.move_to(x + f[0][0] * r, y + f[0][1] * r)
        for p in f[1:]: c.line_to(x + p[0] * r, y + p[1] * r)
        c.close_path(); spec = max(0, d) ** 6
        xs = [p[0] for p in f]; ys = [p[1] for p in f]
        g = cairo.LinearGradient(x + min(xs) * r, y + min(ys) * r, x + max(xs) * r, y + max(ys) * r); b = bright
        g.add_color_stop_rgba(0, *(min(1, q * b * (.7 + .5 * max(0, d)) + spec * .6) for q in tint), (.30 if front else .13) + .45 * spec)
        g.add_color_stop_rgba(1, *(min(1, q * b * .75) for q in tint), (.10 if front else .05) + .2 * spec)
        c.set_source(g); c.fill_preserve(); c.set_line_width(max(.8, r * .018 * lw)); c.set_source_rgba(min(1, .8 * b), min(1, .93 * b), min(1, b), .85 if front else .28); c.stroke()

def pipo_sprite(alt, qual="avatar_pipo_pipoca.png", pisca=False, raiz="/home/claude/pipo-canal/assets/marca/"):
    """Pipo oficial recortada do fundo (o desenho dela não muda). RGBA pré-mult."""
    a = np.array(Image.open(raiz + qual).convert("RGB")); h, w = a.shape[:2]; mask = np.zeros((h + 2, w + 2), np.uint8)
    for p in [(x, y) for x in range(0, w, 40) for y in (0, h - 1)] + [(x, y) for y in range(0, h, 40) for x in (0, w - 1)]:
        if not mask[p[1] + 1, p[0] + 1]: cv2.floodFill(a.copy(), mask, p, 0, (4,) * 3, (4,) * 3, 4 | cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    al = 255 - mask[1:-1, 1:-1]; al = cv2.GaussianBlur(cv2.erode(al, np.ones((3, 3), np.uint8)), (3, 3), 0)
    ys, xs = np.where(al > 20); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    if pisca:                                                          # piscadinha: pálpebra fechada no olho direito da tela
        cv2.ellipse(a, (607, 445), (60, 72), 0, 0, 360, (255, 243, 212), -1, cv2.LINE_AA); cv2.ellipse(a, (607, 440), (46, 24), 0, 15, 165, (30, 16, 36), 11, cv2.LINE_AA)
    f = np.dstack([a, al])[y0:y1, x0:x1].astype(np.float32) / 255; f[..., :3] *= f[..., 3:4]
    return cv2.resize(f, (round((x1 - x0) * alt / (y1 - y0)), alt), interpolation=cv2.INTER_AREA)
