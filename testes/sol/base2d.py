"""O que veio de testes/batalhas/estelar.py e o Lucas aprovou: o Sol (imagens reais do SDO/AIA 304 e 171, 3/10/2024, crédito NASA/SDO e equipe AIA), o céu e a Pipo na bolha."""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(AQUI, "..", "estilo_estampa")]
import cairo, cv2, numpy as np
from estampa import ruido, PIPO
W, H, w2, h2 = 1080, 1920, 540, 960; DADOS = os.environ.get("SOL_DADOS", "/tmp/sol"); V3 = lambda *a: np.array(a, float)
def leva(a, mx, my, *k, **q): return cv2.remap(a, np.asarray(mx, np.float32), np.asarray(my, np.float32), *k, **q)

class Base:
    def __init__(s):
        s.T = 24.; rng = np.random.default_rng(7); s.a3, s.a1 = np.load(DADOS + "/0304.npy", mmap_mode="r"), np.load(DADOS + "/0171.npy", mmap_mode="r")
        s.nz, s.nz2 = ruido(512, 6, rng, 5), ruido(512, 20, rng, 4); s.yy, s.xx = np.mgrid[0:h2, 0:w2].astype(np.float32); s.YY, s.XX = np.mgrid[0:H, 0:W].astype(np.float32)
        # céu: três camadas de estrelas e poeira, maior que a tela para a lente ter de onde puxar
        s.ceus = []
        for n, r, b in ((5200, .7, .5), (900, 1.1, .8), (110, 2.0, 1.2)):
            q = np.zeros((1200, 760, 3), np.float32)
            for _ in range(n): x, y = rng.uniform(4, 756), rng.uniform(4, 1196); c = np.array([(1, .86, .72), (.78, .88, 1), (1, 1, 1)][rng.integers(3)]) * b * rng.random() ** 2.2 * 1.6; rr = r * rng.uniform(.6, 1.2); xi, yi = int(x), int(y); y0, x0 = np.mgrid[yi - 3:yi + 4, xi - 3:xi + 4]; g = np.exp(-((x0 - x) ** 2 + (y0 - y) ** 2) / rr ** 2); q[yi - 3:yi + 4, xi - 3:xi + 4] += g[..., None] * c
            s.ceus.append(q)
        a = cv2.resize(ruido(1024, 3, rng, 7), (760, 1200)); b = cv2.resize(ruido(1024, 5, rng, 7), (760, 1200)); y, x = np.mgrid[0:1200, 0:760]; faixa = np.exp(-((x * .52 + y * .86 - 720) / 260.) ** 2); s.neb = (np.clip(a - .42, 0, 1) ** 1.6)[..., None] * faixa[..., None] * np.float32([.16, .20, .42]) * 1.5 + (np.clip(b - .5, 0, 1) ** 1.8)[..., None] * faixa[..., None] * np.float32([.55, .20, .20]) * .8; s.neb = s.neb.astype(np.float32)
        t = cv2.imread(DADOS + "/terra.jpg")[..., ::-1].astype(np.float32) / 255; s.terra = cv2.resize(t, (480, 480), interpolation=cv2.INTER_AREA); m = (s.terra.sum(2) > .06).astype(np.uint8); ys, xs = np.where(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((9, 9)))); s.tc = ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, (xs.max() - xs.min() + ys.max() - ys.min()) / 4)
        r = random.Random(4); s.part = [(r.random(), r.random(), r.uniform(-1, 1), r.uniform(.6, 1.4)) for _ in range(420)]; s.longe = [(150, 300, 17, .1), (900, 200, 20, .45), (560, 330, 11, .8), (330, 520, 9, .3), (960, 640, 13, .7), (110, 820, 12, .5), (420, 1440, 12, .15), (130, 1560, 15, .9), (930, 1590, 10, .35)]

    def ceu(s, t, z, dx=None, dy=None):
        o = np.zeros((h2, w2, 3), np.float32); tq = math.sin(2 * math.pi * t / s.T)
        for i, q in enumerate((s.neb, *s.ceus)):
            p = (.06, .10, .22, .42)[i]; k = 1 + (z - 1) * p; mx = 380 + (s.xx - 270) / k + 12 * tq * p * 4; my = 600 + (s.yy - 480) / k + 8 * tq * p * 4
            if dx is not None: mx = mx + dx; my = my + dy
            o += leva(q, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return o


    def sol(s, im, t, x, y, R, brilho, quente):
        """disco e coroa das imagens do SDO, no tempo delas; brilho e cor reagem à luta"""
        n = len(s.a3); f = (t / s.T * n) % n; i = int(f); k = f - i; j = (i + 1) % n if i + 1 < n else i
        pega = lambda a: cv2.addWeighted(np.asarray(a[i]), 1 - k, np.asarray(a[j]), k, 0)
        lim = 2.45 * R; x0, x1, y0, y1 = max(0, int(x - lim)), min(W, int(x + lim) + 1), max(0, int(y - lim)), min(H, int(y + lim) + 1)
        if x1 - x0 < 4 or y1 - y0 < 4: return
        X, Y = s.XX[y0:y1, x0:x1] - x, s.YY[y0:y1, x0:x1] - y; e = 407. / R; mx, my = 512 + X * e, 512 + Y * e; A = leva(pega(s.a3), mx, my, cv2.INTER_LINEAR, borderValue=(0, 0, 0))[..., ::-1].astype(np.float32) / 255; B = leva(pega(s.a1), mx, my, cv2.INTER_LINEAR, borderValue=(0, 0, 0))[..., ::-1].astype(np.float32) / 255
        d = np.hypot(X, Y) / R; dentro = np.clip((1.004 - d) * R * .7, 0, 1)[..., None]; la, lb = A.max(2), B.max(2); lum = .66 * la ** 1.45 + .60 * lb ** 1.6 + .05; mu = np.sqrt(np.clip(1 - d * d, 0, 1)); lum = lum * (.62 + .5 * mu) + .16 * mu
        frio, morno, alvo = np.float32([1.25, .30, .035]), np.float32([1.35, .62, .15]), np.float32([1.42, .98, .46]); c = morno * (1 - quente) + alvo * quente if quente > 0 else morno * (1 + quente) + frio * -quente
        disco = lum[..., None] * c * 1.5 + (np.clip(lum - .62, 0, 2) ** 1.5)[..., None] * np.float32([1.2, 1., .7]) * 1.1; q = 1.03 * 2.45; borda = np.clip((2.42 - d) / 1.1, 0, 1); la, lb = np.clip(la - .055, 0, 1), np.clip(lb - .055, 0, 1); cor = (la * .95)[..., None] * np.float32([1.3, .42, .12]) + (np.clip(lb - .03, 0, 1) * 1.05)[..., None] * np.float32([1.1, .66, .26]); cor *= (borda * np.exp(-np.clip(d - 1, 0, 9) * 1.2))[..., None]; hal = np.exp(-np.clip(d - 1, 0, 9) * 4.2) * .55 + .10 * np.exp(-np.clip(d - 1, 0, 9) * 1.6); cor += (hal * borda)[..., None] * c * .8
        r = im[y0:y1, x0:x1]; r[:] = r * (1 - dentro) + np.minimum(disco, 1.9) * dentro * min(1.12, .25 + .75 * brilho) + cor * (1 - dentro) * brilho


    def pipo(s, im, t, E, x, y, e):
        """astronauta: flutua presa num cabinho, com a luz do Sol batendo no capacete"""
        o = 2 * math.pi * t / s.T; y += 14 * math.sin(o * 5); S = 420; sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(sf); c.translate(S / 2, S / 2); c.rotate(math.radians(9 * math.sin(o * 3) + E["fg"] * -8 + E["fp"] * 10)); c.scale(e, e); fo = max(E["fg"], E["fp"]); tr = 5 * math.sin(t * 40) * (fo > .7)
        st = {"_t": t, "olhar": "esq" if s.sol_tela[0] < x else "dir", "boca": "o" if fo > .55 or E["ceu"] < .4 else "sorriso", "palpebra": 0., "_arts": {"l": (60 + 40 * fo + tr, -20), "r": (60 + 40 * fo - tr, -20)}}; PIPO._m_pipo_espiga(c, st, t, 7)
        c.new_path(); c.arc(0, -10, 250, 0, 6.2832); g = cairo.RadialGradient(-90, -110, 20, 0, 0, 260); g.add_color_stop_rgba(0, 1, 1, 1, .30); g.add_color_stop_rgba(.5, .6, .8, 1, .05); g.add_color_stop_rgba(1, .7, .88, 1, .34); c.set_source(g); c.fill(); c.set_line_width(13); c.arc(0, -10, 250, 0, 6.2832); c.set_source_rgba(.86, .92, 1, .9); c.stroke(); c.set_line_width(16); c.set_line_cap(1); c.arc(0, -10, 205, 3.5, 4.4); c.set_source_rgba(1, 1, 1, .8); c.stroke()
        b = np.frombuffer(sf.get_data(), np.uint8).reshape(S, S, 4).astype(np.float32) / 255; x0, y0 = int(x - S / 2), int(y - S / 2); xa, xb, ya, yb = max(0, x0), min(W, x0 + S), max(0, y0), min(H, y0 + S); b = b[ya - y0:yb - y0, xa - x0:xb - x0]; al = b[..., 3:]; ux, uy = s.sol_tela[0] - x, s.sol_tela[1] - y; n = math.hypot(ux, uy) + 1; ux, uy = ux / n, uy / n; X, Y = (s.XX[ya:yb, xa:xb] - x) / (250 * e), (s.YY[ya:yb, xa:xb] - y) / (250 * e)
        d = np.hypot(X, Y); nz = np.sqrt(np.clip(1.05 - d * d, 0, 1)); lam = np.clip((X * ux + Y * uy) * .85 + nz * .42, 0, 1); fo = min(1.15, .15 + .85 * E["br"]) * (.35 + .65 * E["vida"]); fr = .10 + .9 * max(0., .5 - .5 * (ux * .2 - uy)); luz = (lam ** 1.1 * 1.55 * fo)[..., None] * np.float32([1.12, .92, .70]) + np.float32([.07, .10, .20]) * (.3 + .7 * E["vida"]); r = im[ya:yb, xa:xb]; r[:] = r * (1 - al * .97) + (b[..., 2::-1] ** 1.7) * luz
        aro = np.exp(-((d - 1.) / .035) ** 2) * np.clip((X * ux + Y * uy) / np.maximum(d, .1), 0, 1) ** 1.5; vaza = np.exp(-np.abs(d - 1.) / .10) * np.clip((X * ux + Y * uy) / np.maximum(d, .1), 0, 1) ** 3; r += ((aro * 1.9 + vaza * .35) * fo)[..., None] * np.float32([1.3, .85, .45])

