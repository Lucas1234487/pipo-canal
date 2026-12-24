"""Motor "estampa viva": figura de gravura tratada como serigrafia, em camadas com malha, aura, raios e retícula.
Cada quadro é função só do tempo (dá para dividir o render em processos). Uso: python3 render.py config_raio.json"""
import json, math, os, random, sys
import cairo, cv2, numpy as np
from numba import njit
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "kit2d"))
import biblioteca as PIPO  # noqa: E402  (desenho oficial da Pipo)

W, H, CX, CY = 1080, 1920, 540., 960.
TINTA_FPS = 12                       # a "tinta" é redesenhada a 12 q/s; a câmera anda a 30
cv2.setNumThreads(1)


# ---------------------------------------------------------------- contas
def cl(x, a=0., b=1.): return a if x < a else b if x > b else x
def sm(a, b, x): x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x)
def sma(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def saida(x): return 1 - (1 - cl(x)) ** 4
def mola(x, w=16, q=5.5): return 1 - math.exp(-q * x) * math.cos(w * x) if x > 0 else 0.
def curva(t, ch):
    """interpola [(t, valor(es), jeito)]; jeito: 's' suave, 'o' chega rápido, 'i' acelera"""
    if t <= ch[0][0]: return np.array(ch[0][1], float)
    for (a, va, *_), (b, vb, *j) in zip(ch, ch[1:]):
        if t < b:
            x = (t - a) / (b - a); j = j[0] if j else "s"
            x = sm(0, 1, x) if j == "s" else saida(x) if j == "o" else x ** 3
            return np.array(va, float) * (1 - x) + np.array(vb, float) * x
    return np.array(ch[-1][1], float)


@njit(cache=True)
def malha(sx, sy, u, v, tri, mx, my):
    """rasteriza a malha: para cada pixel da tela, de onde ele vem na figura"""
    h, w = mx.shape
    for k in range(len(tri)):
        a, b, c = tri[k]
        x0, y0, x1, y1, x2, y2 = sx[a], sy[a], sx[b], sy[b], sx[c], sy[c]
        d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(d) < 1e-6: continue
        ya, yb = max(0, int(np.floor(min(y0, y1, y2)))), min(h - 1, int(np.ceil(max(y0, y1, y2))))
        xa, xb = max(0, int(np.floor(min(x0, x1, x2)))), min(w - 1, int(np.ceil(max(x0, x1, x2))))
        for y in range(ya, yb + 1):
            for x in range(xa, xb + 1):
                l1 = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) / d
                l2 = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) / d
                if l1 >= -1e-3 and l2 >= -1e-3 and l1 + l2 <= 1.001:
                    mx[y, x] = u[a] + l1 * (u[b] - u[a]) + l2 * (u[c] - u[a])
                    my[y, x] = v[a] + l1 * (v[b] - v[a]) + l2 * (v[c] - v[a])


@njit(cache=True)
def tinge(im, m, cor):
    r, g, b = cor
    for y in range(im.shape[0]):
        for x in range(im.shape[1]):
            a = int(m[y, x])
            if a:
                q = im[y, x]; i = 255 - a
                q[0] = (q[0] * i + r * a) // 255; q[1] = (q[1] * i + g * a) // 255; q[2] = (q[2] * i + b * a) // 255


@njit(cache=True)
def imprime(im, f, mk, dots, papel, tinta, spot, resp, luz, corluz):
    """figura em 3 tintas: papel, cor em retícula (com registro torto de 3 px) e traço preto. luz = contraluz por pixel"""
    h, w = mk.shape
    for y in range(h):
        for x in range(w):
            a = int(mk[y, x])
            if a < 4: continue
            som = 255 - int(f[y, min(w - 1, x + 3), 1])
            lim = (som - 62) * resp
            p = spot if dots[y, x] < lim else papel
            L = int(f[y, x, 0])
            li = int(luz[y, x])
            if li > 0 and dots[y, x] < li: p = corluz
            k = min(255, max(0, (L - 82) * 5))
            q = im[y, x]; i = 255 - a
            for c in range(3):
                q[c] = (q[c] * i + ((tinta[c] * (255 - k) + p[c] * k) // 255) * a) // 255


@njit(cache=True)
def fundo_px(im, ang, dist, dots, tec, cor, n, rot, cx, grad, inv):
    """tecido com feixes de raios e degradê em retícula"""
    for y in range(im.shape[0]):
        for x in range(im.shape[1]):
            a = (ang[y, x] * n + rot) % 1.0
            r = a < .5
            d = dist[y, x]
            g = (d - grad) * inv
            if dots[y, x] < g: r = not r if inv > 0 else r
            c = cor if r else tec
            im[y, x, 0] = c[0]; im[y, x, 1] = c[1]; im[y, x, 2] = c[2]


@njit(cache=True)
def acaba(im, tex, falha, tec):
    """trama do tecido + tinta rachada"""
    for y in range(im.shape[0]):
        for x in range(im.shape[1]):
            t = int(tex[y, x]); f = int(falha[y, x]); q = im[y, x]
            for c in range(3):
                v = (q[c] * (255 - f) + tec[c] * f) // 255
                v = v * t // 224
                q[c] = 255 if v > 255 else v


# ---------------------------------------------------------------- texturas
def ruido(n, esc, rng, oit=4):
    """ruído que emenda nas bordas"""
    o = np.zeros((n, n), np.float32); a = 1.
    for _ in range(oit):
        g = rng.random((esc, esc)).astype(np.float32); g = np.pad(g, 2, mode="wrap")
        k = n / esc; big = cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC); d = int(2 * k)
        o += a * big[d:d + n, d:d + n]; a *= .5; esc = min(n, esc * 2)
    o -= o.min(); return o / o.max()

def reticula(p):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); a = 2 * math.pi / p / math.sqrt(2)
    return ((np.cos((x + y) * a) * np.cos((x - y) * a) * -.5 + .5) * 254).astype(np.uint8)

def fonte(nome, tam, eixos=None):
    f = ImageFont.truetype(os.path.join(AQUI, "fontes", nome), tam)
    if eixos: f.set_variation_by_axes(eixos)
    return f

def letreiro(txt, larg, alt):
    f = fonte("Archivo.ttf", 400, [900, 125]); 
    b = f.getbbox(txt); m = Image.new("L", (b[2] - b[0], b[3] - b[1])); ImageDraw.Draw(m).text((-b[0], -b[1]), txt, font=f, fill=255)
    return np.array(m.resize((larg, alt), Image.LANCZOS))


class Estampa:
    def __init__(s, cfg):
        s.c = cfg; s.T = cfg["dur"]; s.N = round(s.T * cfg["fps"]); s.batida = 60 / cfg["bpm"]
        rng = np.random.default_rng(cfg["semente"])
        s.at = {a["nome"]: a["t"] for a in cfg["atos"]}; s.at["fim"] = s.T
        s.pal = {k: {q: ([tuple(z) for z in v] if q == "aura" else tuple(v)) for q, v in p.items()} for k, p in cfg["paletas"].items()}
        # figura
        s.J = json.load(open(os.path.join(AQUI, cfg["figura"]), encoding="utf-8")); base = os.path.join(AQUI, cfg["figura"])[:-5]
        s.fig = []
        for n in ("", "_braco"):
            i = cv2.imread(base + n + ".png"); s.fig.append((i, cv2.resize(cv2.GaussianBlur(i, (0, 0), .7), None, fx=.62, fy=.62, interpolation=cv2.INTER_AREA)))
        s.kf = s.fig[0][0].shape[1] / s.J["largura_ref"]
        s.mb = s._grade(20, 8, 940, 1330, 23); b = np.array(s.J["braco"]); s.ma = s._grade(b[:, 0].min() - 8, b[:, 1].min() - 8, b[:, 0].max() + 8, b[:, 1].max() + 8, 12)
        # texturas fixas do tecido
        s.dots = reticula(11); s.dots_f = reticula(17)
        y, x = np.mgrid[0:H, 0:W]
        t = 214 + 9 * np.sin(x * 2 * math.pi / 4) * np.sin(y * 2 * math.pi / 4) + rng.normal(0, 6, (H, W)) + (cv2.resize(ruido(512, 4, rng), (W, H)) - .5) * 34
        t = t + 6 * np.sign(np.sin(x * math.pi / 2 + (y // 2 % 2) * math.pi))
        s.tex = np.clip(t, 0, 255).astype(np.uint8)
        r1, r2 = cv2.resize(np.tile(ruido(1024, 128, rng, 4), (2, 2))[:H, :W], (W, H)), cv2.resize(ruido(512, 5, rng, 3), (W, H))
        s.falha = (np.clip((r1 - .765 + (r2 - .5) * .3) * 9, 0, 1) * 130).astype(np.uint8)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dx, dy = xx - 540, yy - 760
        s.dist = np.hypot(dx, dy); s.ang = (np.arctan2(dy, dx) / (2 * math.pi) + .5 + (cv2.resize(ruido(512, 24, rng, 2), (W, H)) - .5) * .012).astype(np.float32)
        s.nz = ruido(512, 8, rng, 3); s.nz2 = ruido(512, 16, rng, 3)
        # palavras
        s.pals = {a["palavra"]: letreiro(a["palavra"], 985, 430 if len(a["palavra"]) < 5 else 390) for a in cfg["atos"] if a["palavra"]}
        s.cont, s.gord = {}, {}
        for k, m in s.pals.items():
            p = cv2.copyMakeBorder(m, 24, 24, 24, 24, cv2.BORDER_CONSTANT); s.pals[k] = p; s.gord[k] = cv2.dilate(p, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19)))
            s.cont[k] = cv2.subtract(cv2.dilate(p, np.ones((5, 5), np.uint8)), cv2.erode(p, np.ones((3, 3), np.uint8)))
        s._pedras(); s._chao(rng); s._assina()

    # ---------- peças fixas
    def _grade(s, x0, y0, x1, y1, n):
        xs, ys = np.linspace(x0, x1, n), np.linspace(y0, y1, int(n * (y1 - y0) / (x1 - x0)))
        gx, gy = np.meshgrid(xs, ys); i = np.arange(gx.size).reshape(gx.shape)
        a, b, c, d = i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel()
        return gx.ravel(), gy.ravel(), np.vstack([np.c_[a, b, c], np.c_[b, d, c]])

    def _pedras(s):
        """pedras facetadas em 3 tintas; canais: papel, retícula, traço (pintadas com a paleta na hora)"""
        s.ped = []
        for k in range(9):
            r = random.Random(k * 7 + 3); n = r.randint(6, 8); S = 260
            p = [(S / 2 + math.cos(i / n * 6.283 + r.uniform(-.25, .25)) * r.uniform(78, 118), S / 2 + math.sin(i / n * 6.283 + r.uniform(-.2, .2)) * r.uniform(62, 100)) for i in range(n)]
            c = (S / 2 + r.uniform(-24, 10), S / 2 + r.uniform(-30, 0)); I = lambda q: np.int32(np.array(q) * 16)
            m = np.zeros((S, S), np.uint8); cv2.fillPoly(m, [I(p)], 255, cv2.LINE_AA, 4)
            tom = np.full((S, S), 255, np.uint8)
            for i in range(n):
                a, b = p[i], p[(i + 1) % n]; nm = math.atan2((a[1] + b[1]) / 2 - c[1], (a[0] + b[0]) / 2 - c[0]); l = .5 - .5 * math.cos(nm - .9)
                cv2.fillPoly(tom, [I([a, b, c])], int(25 + 230 * l), cv2.LINE_8, 4)
            tr = np.zeros((S, S), np.uint8); cv2.polylines(tr, [I(p)], True, 255, 9, cv2.LINE_AA, 4)
            for i in range(n):
                cv2.line(tr, tuple(I(p[i]).tolist()), tuple(I(c).tolist()), 255, 3, cv2.LINE_AA, 4)
                a, b = np.array(p[i]), np.array(p[(i + 1) % n])
                if tom[int((a[1] + b[1] + c[1]) / 3), int((a[0] + b[0] + c[0]) / 3)] < 150:   # hachura de gravura
                    for q in np.arange(.12, .95, .11):
                        u = a + (b - a) * q; v = u + (np.array(c) - u) * r.uniform(.45, .85); cv2.line(tr, tuple(I(u).tolist()), tuple(I(v).tolist()), 255, 2, cv2.LINE_AA, 4)
            s.ped.append(np.dstack([tom, tr, m]))
        r = random.Random(s.c["semente"]); s.voo = []
        for i in range(40):
            d = r.choice([.55, .7, .85, 1.25, 1.6]); x = r.uniform(-640, 640)
            if d > 1: x = math.copysign(r.uniform(330, 640), x)
            s.voo.append(dict(k=r.randrange(9), d=d, x=x, t0=r.uniform(s.at.get("ferve", 4.) - 2.2, s.at.get("aperta", 7.) + 1.6), v=r.uniform(170, 340), g=r.uniform(-1.1, 1.1), a0=r.uniform(0, 6), e=r.uniform(.22, .55) * (1.35 if d > 1 else .8)))

    def _chao(s, rng):
        """plataforma de rocha em gravura, com fendas que acendem"""
        r = random.Random(11); hw, hh = 1700, 620; m = np.zeros((hh, hw), np.uint8); tom = np.full((hh, hw), 70, np.uint8); tr = np.zeros((hh, hw), np.uint8)
        topo = [(x, 78 + 26 * math.sin(x * .011) + r.uniform(-16, 16) - 30 * math.exp(-((x - 850) / 420.) ** 2)) for x in range(0, hw + 60, 58)]
        cv2.fillPoly(m, [np.int32(topo + [(hw, hh), (0, hh)])], 255, cv2.LINE_AA)
        for i, (a, b) in enumerate(zip(topo, topo[1:])):   # facetas
            q = (a[0] + r.uniform(-30, 50), a[1] + r.uniform(60, 150)); q2 = (b[0] + r.uniform(-30, 50), b[1] + r.uniform(60, 150))
            cv2.fillPoly(tom, [np.int32([a, b, q2, q])], r.choice([255, 235, 170, 120])); cv2.fillPoly(tom, [np.int32([q, q2, (q2[0] + 40, 430), (q[0] - 30, 460)])], r.choice([150, 90, 60, 40]))
            cv2.line(tr, tuple(np.int32(a)), tuple(np.int32(q)), 255, 4, cv2.LINE_AA); cv2.line(tr, tuple(np.int32(q)), tuple(np.int32(q2)), 255, 4, cv2.LINE_AA)
            for z in np.arange(0, 1, .09):
                u = (q[0] + (q2[0] - q[0]) * z, q[1] + (q2[1] - q[1]) * z); cv2.line(tr, tuple(np.int32(u)), (int(u[0] - 24), int(u[1] + r.uniform(40, 190))), 255, 2, cv2.LINE_AA)
        cv2.polylines(tr, [np.int32(topo)], False, 255, 9, cv2.LINE_AA)
        s.rocha = np.dstack([tom, tr, m]); s.fendas = []
        for x, dr in ((560, -1), (790, .2), (1000, .5), (1210, 1), (330, -1.3)):
            for z in range(2):
                p = [(x, 60)]; 
                while p[-1][1] < 560: p.append((p[-1][0] + dr * r.uniform(0, 60) + r.uniform(-46, 46), p[-1][1] + r.uniform(22, 60)))
                s.fendas.append(p); x += 40; dr += r.uniform(-1, 1)

    def _assina(s):
        im = Image.new("L", (W, H)); d = ImageDraw.Draw(im); f = fonte("IBMPlexMono-Medium.ttf", 21); t = s.c["assinatura"]
        d.text((56, 1838), t, font=f, fill=255); s.ass = np.array(im); s.ass_f = cv2.dilate(s.ass, np.ones((13, 13), np.uint8))

    # ---------- estado no tempo
    def estado(s, t):
        a = s.at; e = {}; X = a["explode"]; S = a["silencio"]; V = a["volta"]
        e["ato"] = [q for q in s.c["atos"] if q["t"] <= t + 1e-6][-1]
        e["pw"] = float(curva(t, [(0, .55), (.5, .38), (a["ferve"], .5), (a["ferve"] + .15, .95, "o"), (a["aperta"], .85), (S - .25, 1.35), (S, 0, "i"), (X - .01, 0), (X, 1.9), (X + .35, 1.75, "o"), (V, 1.1), (s.T, .55)]))
        cam = [(0, (1.0, 505, 640)), (.12, (1.07, 505, 625), "o"), (a["ferve"] - .02, (1.2, 500, 560)), (a["ferve"] + .3, (1.6, 505, 352), "o"), (a["aperta"], (1.78, 510, 350)),
               (a["aperta"] + .35, (1.4, 505, 470), "o"), (S - .1, (2.75, 505, 300), "s"), (S + .1, (3.25, 500, 262), "o"), (X - .01, (3.45, 498, 256)), (X, (2.2, 480, 420)),
               (X + .4, (.84, 455, 600), "o"), (V, (.98, 470, 610)), (s.T, (1.0, 505, 640))]
        z, fx, fy = curva(t, cam).tolist(); u = t * 15; q = int(u); u -= q; r0, r1 = random.Random(q), random.Random(q + 1); r = type("", (), {"uniform": lambda _, a, b: r0.uniform(a, b) * (1 - u) + r1.uniform(a, b) * u})()
        tr = 0. if S < t < X else 2 + 4 * min(1.2, e["pw"]) ** 2 + (40 * math.exp(-(t - X) * 8) if t >= X else 0) + 26 * math.exp(-(t - a["ferve"]) * 9) * (t >= a["ferve"])
        if t > s.T - .3: tr *= (s.T - t) / .3
        e["cam"] = (z, fx, fy, r.uniform(-1, 1) * tr, r.uniform(-1, 1) * tr)
        b = (t / s.batida) % 1; e["bat"] = 0. if S <= t < X else math.exp(-b * 5)
        # corpo
        e["enche"] = float(curva(t, [(0, .12), (a["ferve"], .35), (a["aperta"], .5), (S - .2, -.55), (X - .01, -.8), (X, .9), (X + .25, 1.25, "o"), (V, .9), (s.T, .12)]))
        e["om"] = float(curva(t, [(0, 0), (a["ferve"], 6), (a["aperta"], 16), (S, -9), (X - .01, -14), (X + .16, 118, "o"), (X + .5, 102), (V, 98), (V + .75, 4), (s.T, 0)]))
        e["co"] = float(curva(t, [(0, 0), (a["ferve"], 10), (a["aperta"], 30), (S, 26), (X - .01, 30), (X + .2, 84, "o"), (X + .5, 66), (V, 62), (V + .75, 0), (s.T, 0)]))
        e["inclina"] = float(curva(t, [(0, 0), (a["aperta"], 1.5), (S, 5), (X, 5), (X + .2, -7, "o"), (V, -5), (s.T, 0)]))
        e["vento"] = .5 + 1.2 * e["pw"]
        return e

    def deforma(s, x, y, t, e):
        """de coordenada da gravura para a pose do momento"""
        x, y = np.asarray(x, np.float32).copy(), np.asarray(y, np.float32).copy(); X, Y = x.copy(), y.copy()
        w = 2 * math.pi * round(1.5 * s.T) / s.T; v = e["vento"]; en = e["enche"] + .1 * math.sin(2 * math.pi * round(s.T / 2) * t / s.T)
        k = np.exp(-(((X - 520) / 230) ** 2 + ((Y - 480) / 190) ** 2)); x += (X - 525) * .13 * en * k; y += (Y - 560) * .07 * en * k
        cp = sma(330, 60, X) * sma(320, 380, Y) * (Y < 560)                              # ponta da capa
        x += cp * (-26 * v + 14 * v * np.sin(X * .03 - w * t)); y += cp * (-30 * v + 30 * v * np.sin(X * .028 + w * t))
        pl = sma(265, 190, X) * sma(540, 600, Y); x += pl * v * (-16 + 12 * np.sin(Y * .03 - w * t)); y += pl * v * 9 * np.sin(X * .05 + w * t * 1)
        dr = sma(690, 810, X) * sma(500, 600, Y) * (Y < 900); x += dr * v * (24 + 15 * np.sin(Y * .025 - w * t)); y += dr * v * (-14 + 10 * np.sin(X * .04 + w * t))
        cb = sma(870, 1130, Y) * np.exp(-((X - 490) / 85) ** 4); x += cb * v * (26 * np.sin(Y * .014 - w * t) - 14); y -= cb * v * 16
        jb = (sma(440, 400, X) + sma(570, 650, X)) * sma(400, 330, Y) * sma(140, 190, Y); x += jb * v * 7 * np.sin(Y * .06 - w * t); y += jb * v * (5 * np.sin(X * .05 + w * t) - 7)
        hd = sma(370, 300, Y); g = math.radians(e["inclina"]) ; dx, dy = x - 525, y - 335; x += hd * (dx * (math.cos(g) - 1) - dy * math.sin(g)); y += hd * (dx * math.sin(g) + dy * (math.cos(g) - 1))
        ag = -.045 * min(0, e["enche"]) ; y = 1310 - (1310 - y) * (1 - ag); x = 540 + (x - 540) * (1 + ag * .6)
        return x, y

    def braco(s, x, y, t, e):
        """braço em dois ossos com pele macia no cotovelo"""
        x, y = np.asarray(x, np.float32), np.asarray(y, np.float32); (ox, oy), (cx, cy) = s.J["ombro"], s.J["cotovelo"]
        tr = 1.2 * e["pw"] * math.sin(t * 71)
        def gira(px, py, qx, qy, g): c, q = np.cos(g), np.sin(g); return qx + (px - qx) * c - (py - qy) * q, qy + (px - qx) * q + (py - qy) * c
        wc = sma(cy - 45, cy + 45, y + (x - cx) * .15); x1, y1 = gira(x, y, cx, cy, np.radians(e["co"] + tr) * wc)
        ws = sma(oy - 75, oy + 25, y); x2, y2 = gira(x1, y1, ox, oy, np.radians(e["om"]) * (.35 + .65 * ws))
        dx, dy = s.deforma([ox], [oy], t, e); return x2 + dx[0] - ox, y2 + dy[0] - oy

    def tela(s, x, y, e, d=1.):
        z, fx, fy, tx, ty = e["cam"]; k = z ** d
        return CX + k * (np.asarray(x) - 505 - (fx - 505) * d) + tx * d, CY + k * (np.asarray(y) - 640 - (fy - 640) * d) + ty * d

    # ---------- camadas
    def raios_tinta(s, m0, m1, m2, a, b, seed, larg=16., rug=.2, gal=3, dens=1.):
        """raio desenhado: tronco e galhos que afinam, em 3 tintas (contorno, cor, miolo)"""
        r = random.Random(seed); fila = [(np.array(a, float), np.array(b, float), larg, gal)]
        while fila:
            p, q, l, g = fila.pop(); pts = [p, q]; d = np.linalg.norm(q - p)
            if d < 8: continue
            am = d * rug
            while d > 34:
                n = []
                for u, v in zip(pts, pts[1:]):
                    o = np.array([-(v - u)[1], (v - u)[0]]) / (np.linalg.norm(v - u) + 1e-6); n += [u, (u + v) / 2 + o * r.uniform(-am, am)]
                pts = n + [pts[-1]]; am *= .56; d /= 2
            P = np.array(pts); n = len(P); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-6; no = np.c_[-t[:, 1], t[:, 0]]
            w = l * (1 - .75 * np.linspace(0, 1, n)) * np.array([r.uniform(.6, 1.25) for _ in range(n)]) * .5
            for m, ex in ((m0, 7 + l * .25), (m1, 0), (m2, -l * .23)):
                ww = np.maximum(w + ex, .8 if m is not m2 else 0)[:, None]; pol = np.vstack([P + no * ww, (P - no * ww)[::-1]])
                q4 = np.int32(np.clip(pol, -4000, 6000) * 8)
                for i in range(n - 1): cv2.fillConvexPoly(m, np.int32(np.clip(np.array([P[i] + no[i] * ww[i], P[i + 1] + no[i + 1] * ww[i + 1], P[i + 1] - no[i + 1] * ww[i + 1], P[i] - no[i] * ww[i]]), -4000, 6000) * 8), 255, cv2.LINE_AA, 3)
            if g:
                for _ in range(int(r.randint(2, 4) * dens)):
                    i = r.randrange(1, max(2, n - 2)); v = (q - p) * r.uniform(.18, .42); c, z = math.cos(an := r.choice([-1, 1]) * r.uniform(.4, 1.1)), math.sin(an)
                    fila.append((P[i], P[i] + np.array([v[0] * c - v[1] * z, v[0] * z + v[1] * c]), l * .5, g - 1))

    def aura(s, im, sil, t, e, pal):
        """chama em camadas: distância até a silhueta, empurrada por ruído que sobe"""
        pw = e["pw"]
        if pw < .02: return
        q = 4; h, w = H // q, W // q; m = cv2.resize(sil, (w, h), interpolation=cv2.INTER_AREA); m = cv2.copyMakeBorder(m, 60, 60, 60, 60, cv2.BORDER_REPLICATE if e["cam"][0] > 1.5 else cv2.BORDER_CONSTANT)
        D = cv2.distanceTransform((m < 128).astype(np.uint8), cv2.DIST_L2, 5)[60:-60, 60:-60]; D = np.minimum(D, 4000); tt = int(t * TINTA_FPS) / TINTA_FPS
        y, x = np.mgrid[0:h, 0:w].astype(np.float32); z = e["cam"][0]
        lado = (x - w / 2) * .10
        n1 = cv2.remap(s.nz, (x * 1.5 / z ** .5) % 512, (y * .8 / z ** .5 + tt * 512 * round(s.T / 2) / s.T) % 512, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        n2 = cv2.remap(s.nz2, (x * 1.8 / z ** .5 + 90) % 512, (y * 1.1 / z ** .5 + tt * 512 * round(s.T / 1.6) / s.T) % 512, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        pul = 1 + .22 * e["bat"]; ff = (n1 ** 2.2) * 1.5 + .28 * n2
        for i, (cor, k) in enumerate(zip(pal["aura"], (1., .58, .2))):
            R = 40 * pw ** .8 * k * pul * z ** .5
            f = cv2.remap(D, x - lado * ff * pw * k * 1.2, y + R * 2.6 * ff, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            f = R * (.14 + .8 * ff) - f; f = cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC)
            mk = np.clip(f * 90 + 128, 0, 255).astype(np.uint8)
            tinge(im, mk, cor)
            if i == 1:   # retícula que respira entre as camadas
                tinge(im, np.where((s.dots_f < np.clip(150 - f * 11, 0, 255)) & (mk > 128), 255, 0).astype(np.uint8), pal["aura"][0])

    def cola(s, im, spr, cx, cy, esc, ang, pal, lim=170):
        S0 = spr.shape[1], spr.shape[0]; r = math.hypot(*S0) / 2 * esc + 4
        x0, y0, x1, y1 = [int(v) for v in (max(0, cx - r), max(0, cy - r), min(W, cx + r), min(H, cy + r))]
        if x1 - x0 < 4 or y1 - y0 < 4: return
        M = cv2.getRotationMatrix2D((S0[0] / 2, S0[1] / 2), ang, esc); M[:, 2] += [cx - S0[0] / 2 - x0, cy - S0[1] / 2 - y0]
        a = cv2.warpAffine(spr, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA if esc < .6 else cv2.INTER_LINEAR); s._pinta3(im[y0:y1, x0:x1], a, s.dots[y0:y1, x0:x1], pal)

    @staticmethod
    def _pinta3(roi, a, dots, pal):
        tinge(roi, a[..., 2], pal["pedra"]); tinge(roi, np.where(dots < (215 - a[..., 0].astype(np.int16)) * 1.1, a[..., 2], 0).astype(np.uint8), pal["tinta"]); tinge(roi, cv2.min(a[..., 1], a[..., 2]), pal["tinta"])

    def palavra(s, im, t, e, pal, cheia):
        w = e["ato"]["palavra"]; a = s.at
        if not w: return
        t0 = e["ato"]["t"]; dt = t - t0; bat = e["bat"]; m, c = s.pals[w], s.cont[w]; z = min(1.03, e["cam"][0] ** .16)
        if t0 == 0 or e["ato"]["nome"] == "volta": k = 1.
        else: k = 1 + .55 * math.exp(-dt * 9) * math.cos(dt * 22)
        aperta = sm(a["aperta"], a["silencio"], t) if e["ato"]["nome"] == "aperta" else 0.
        cy = e["ato"].get("y", 400) + e["cam"][4] * .3; esp = (64 + 46 * bat + 20 * e["pw"]) * (1 - .9 * aperta)
        def poe(mk, dy, cor, sx=1., sy=1., f=None):
            hh, ww = mk.shape; M = np.float32([[z * k * sx, 0, 540 + e["cam"][3] * .3 - ww / 2 * z * k * sx], [0, z * k * sy, cy + dy - hh / 2 * z * k * sy]])
            tinge(im, cv2.warpAffine(mk, M, (W, H), flags=cv2.INTER_LINEAR) if f is None else f(cv2.warpAffine(mk, M, (W, H), flags=cv2.INTER_LINEAR)), cor)
        for i in range(5, 0, -1) if not cheia else ():
            vis = cl(dt * 9 - i * .7) if t0 and e["ato"]["nome"] != "volta" else 1.
            if vis > .5:
                poe(c, i * esp, pal["eco"]); 
                if i < 4: poe(c, -i * esp * .9, pal["eco"])
        if not cheia: return
        som = lambda q: np.where(s.dots_f < np.clip((np.arange(H)[:, None] - cy - 40) * 1.1, 0, 200), 0, q).astype(np.uint8)
        poe(s.gord[w], 7, pal["tinta"]); poe(m, 0, pal["palavra"], f=som)
        if aperta > 0: poe(c, 0, pal["papel"])

    def figura(s, t, e):
        """devolve (textura, máscara) na tela, com corpo e braço já deformados"""
        n = 1 if e["cam"][0] < 1.3 else 0; k = s.kf * (.62 if n else 1.); o = np.zeros((H, W, 3), np.uint8); mk = np.zeros((H, W), np.uint8); cam = []
        for i, (g, f) in enumerate(((s.mb, s.deforma), (s.ma, s.braco))):
            x, y = f(g[0], g[1], t, e); sx, sy = s.tela(x, y, e); mx = np.full((H, W), -10, np.float32); my = mx.copy()
            malha(sx.astype(np.float64), sy.astype(np.float64), g[0] * k, g[1] * k, g[2], mx, my)
            a = cv2.remap(s.fig[i][n], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT); cam.append(a)
        return cam

    def pano(s, im, t, e, pal):
        """pano de cintura ao vento: cobre o quadril e a emenda da mão"""
        w = 2 * math.pi * round(1.5 * s.T) / s.T; v = e["vento"]
        def P(u, h):
            x = 352 + 296 * u; y = 672 + 34 * math.sin(math.pi * u) + h * (205 - 45 * abs(u - .45)); k = max(h, 0) ** 1.4
            x += (u - .5) * 60 * h - k * v * 30 + 20 * v * k * math.sin(u * 7 - w * t + h * 3); y += -k * v * 16 + 16 * v * k * math.sin(u * 9 + w * t)
            a, b = s.deforma([x], [y], t, dict(e, vento=0)); a, b = s.tela(a, b, e); return float(a[0]), float(b[0])
        z = e["cam"][0]; us = np.linspace(0, 1, 15); hs = np.linspace(0, 1, 7); I = lambda p: np.int32(np.clip(np.array(p), -4000, 6000) * 16)
        dente = lambda i: 1 - .09 * (i % 2)
        cont = [P(u, 0) for u in us] + [P(1, h) for h in hs[1:-1]] + [P(u, dente(i)) for i, u in enumerate(us)][::-1] + [P(0, h) for h in hs[1:-1]][::-1]
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [I(cont)], 255, cv2.LINE_AA, 4); tinge(im, m, pal["spot"])
        d = np.zeros((H, W), np.uint8)
        for u in (.13, .3, .42, .6, .74, .9):
            q = [P(u, h) for h in hs]; q2 = [P(u + .055 * math.sin(math.pi * h), h) for h in hs]; cv2.fillPoly(d, [I(q + q2[::-1])], 255, cv2.LINE_AA, 4)
        cv2.polylines(d, [I(cont)], True, 255, max(2, int(5 * z)), cv2.LINE_AA, 4)
        for h0, h1 in ((-.02, .1),):
            tinge(im, d, pal["tinta"]); c = np.zeros((H, W), np.uint8); cv2.fillPoly(c, [I([P(u, h0) for u in us] + [P(u, h1) for u in us][::-1])], 255, cv2.LINE_AA, 4); tinge(im, c, pal["papel"])
            l = np.zeros((H, W), np.uint8); cv2.polylines(l, [I([P(u, h0) for u in us] + [P(u, h1) for u in us][::-1])], True, 255, max(2, int(4 * z)), cv2.LINE_AA, 4); tinge(im, l, pal["tinta"])

    def pipo(s, im, t, e, pal):
        """a historinha: espia, imita, faz força, e o que sai é uma pipoquinha"""
        a = s.at; X = a["explode"] + .55; F = s.T
        esc = .30 * e["cam"][0] ** .3; x, y = s.tela(505 + 372, 640 + 268, e, .3)
        dentro = min(saida((t - .25) / .5), 1 - sm(F - .75, F - .2, t)); q = 210 * (1 - dentro)
        S = 420; sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(sf); c.rectangle(0, 0, S, 318); c.clip(); c.translate(S / 2, 236); c.scale(esc / .3 * .3, esc / .3 * .3); c.translate(0, q / esc)
        ff = sm(1.5, 2.2, t) * (.65 + .35 * sm(a["ferve"], a["silencio"], t)); dt = t - X
        st = {"_t": t, "olhar": "esq" if t < 1.7 or 11 < t < 11.4 else "camera", "boca": "o" if t < 1.7 else "reta", "palpebra": .0}
        if dt < 0:
            if a["silencio"] <= t: st["_pisca"] = 1.; ff = 1.25
            elif ff > .3: st["palpebra"] = .15 + .4 * ff; st["boca"] = "triste"; st["_arts"] = {"l": (62 + 14 * math.sin(t * 40) * ff, -30), "r": (62 - 14 * math.sin(t * 40) * ff, -30)}
            c.translate(math.sin(t * 90) * 9 * ff, 0); c.translate(0, 270); c.scale(1 + .14 * ff, 1 - .1 * ff); c.translate(0, -270)
            PIPO._m_pipo_espiga(c, st, t, 7)
        else:
            k = max(.05, mola(dt, 14, 5)); st["boca"] = "o" if dt < 1.0 else "sorriso_torto"; st["olhar"] = "baixo" if .5 < dt < 1.2 else "camera"
            PIPO.particulas_estouro(c, dt, 7); c.translate(0, 70 - 150 * math.sin(math.pi * cl(dt / .5))); c.scale(k, k); PIPO._m_pipoca(c, st, t, 7)
        b = np.frombuffer(sf.get_data(), np.uint8).reshape(S, S, 4); al = b[..., 3]; x0, y0 = int(x - S / 2), int(y - S / 2 - 40)
        full = np.zeros((H, W), np.uint8); xa, xb = max(0, x0), min(W, x0 + S); ya, yb = max(0, y0), min(H, y0 + S)
        if xb > xa and yb > ya:
            sub = b[ya - y0:yb - y0, xa - x0:xb - x0]; A = sub[..., 3]; full[ya:yb, xa:xb] = A
            if dt < 0 and ff > .3 and t < a["silencio"]:   # auraszinha falhando
                o = cv2.dilate(full, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(8 + 8 * ff * (.5 + .5 * math.sin(int(t * 12) * 2.1))) + 1,) * 2)); tinge(im, o, pal["aura"][1])
            tinge(im, cv2.dilate(full, np.ones((9, 9), np.uint8)), pal["papel"])
            r = im[ya:yb, xa:xb]; al = A[..., None].astype(np.uint16); esc_ = .28 if e["ato"]["paleta"] == "breu" else 1.
            r[:] = np.clip(sub[..., 2::-1] * esc_ + r * ((255 - al) / 255.), 0, 255).astype(np.uint8)
        # lajota onde ela pisa
        s.cola(im, s.ped[4], x + 6, y + 96 * (esc / .3) + 14, 1.02 * esc / .3, 4, pal)
        s.cola(im, s.ped[7], x + 92, y + 150 * (esc / .3), 1.0 * esc / .3, 40, pal)

    def chao(s, im, t, e, pal):
        z = e["cam"][0]; x, y = s.tela(540, 1296, e); a = s.at; M = np.float32([[z, 0, float(x) - 850 * z], [0, z, float(y) - 66 * z]])
        if y - 120 * z > H: return
        b = cv2.warpAffine(s.rocha, M, (W, H), flags=cv2.INTER_LINEAR); s._pinta3(im, b, s.dots, pal)
        ab = float(curva(t, [(0, .12), (1.2, .12), (a["silencio"], .75), (a["explode"], .75), (a["explode"] + .15, 1.3, "o"), (a["volta"], 1), (s.T, .12)]))
        m = np.zeros((H, W), np.uint8); m1 = m.copy()
        for f in s.fendas:
            n = len(f); k = max(2, int(n * min(1, ab)))
            for i in range(k - 1):
                l = max(1., (16 - 13 * i / n) * ab * z); p, q = [tuple(np.int32(M[:, :2] @ np.array(v) + M[:, 2]).tolist()) for v in (f[i], f[i + 1])]
                cv2.line(m, p, q, 255, int(l + 7 * z), cv2.LINE_AA); cv2.line(m1, p, q, 255, max(1, int(l)), cv2.LINE_AA)
        tinge(im, m, pal["tinta"]); tinge(im, m1, pal["aura"][1] if e["ato"]["paleta"] != "breu" else pal["papel"])

    def pedras(s, im, t, e, pal, frente):
        a = s.at; S, X = a["silencio"], a["explode"]
        for p in s.voo:
            if (p["d"] > 1) != frente or t < p["t0"]: continue
            u = min(t, S) - p["t0"]; sobe = p["v"] * (u - .5 * (1 - math.exp(-2 * u))) if u > 0 else 0; x, y = p["x"], 640 - sobe; ang = p["a0"] * 57 + p["g"] * 60 * u; k = p["e"]
            if t < p["t0"] + .4: y += 60 * (1 - (t - p["t0"]) / .4)
            if t > X:
                dt = t - X; n = math.hypot(x, y + 60) + 1; v = 2600 * (1 - math.exp(-dt * 1.6)) / 1.6; x += x / n * v; y += (y + 60) / n * v + 700 * dt * dt; ang += p["g"] * 500 * dt; k *= 1 + 1.3 * dt * p["d"]
            z = e["cam"][0] ** (.35 * p["d"]); s.cola(im, s.ped[p["k"]], CX + x * z + e["cam"][3] * p["d"], CY + y * z + e["cam"][4] * p["d"], k * z, ang, pal)

    def fumaca(s, im, t, e, pal):
        """nuvem de tinta do estouro, em gomos"""
        dt = t - s.at["explode"]
        if not 0 < dt < 1.5: return
        r = random.Random(5); ab = saida(dt / .9); some = sm(.35, 1.5, dt); m = [np.zeros((H, W), np.uint8) for _ in range(3)]; x0, y0 = s.tela(520, 1240, e)
        for i in range(34):
            an = r.uniform(-.15, 1.15) * math.pi; d = r.uniform(180, 760) * ab; R = r.uniform(50, 120) * (.35 + .75 * ab) * (1 - some)
            if R < 16: continue
            c = (int(x0 + math.cos(an) * d), int(y0 + 60 - abs(math.sin(an)) * d * .26 + 150 * some)); 
            cv2.circle(m[0], c, int(R + 7), 255, -1, cv2.LINE_AA); cv2.circle(m[1], c, int(R), 255, -1, cv2.LINE_AA); cv2.circle(m[2], (int(c[0] - R * .16), int(c[1] - R * .2)), int(R * .62), 255, -1, cv2.LINE_AA)
        tinge(im, m[0], pal["tinta"]); tinge(im, np.where(s.dots < 150, m[1], 0).astype(np.uint8), pal["spot"]); tinge(im, np.where(s.dots >= 150, m[1], 0).astype(np.uint8), pal["papel"]); tinge(im, cv2.min(m[2], m[1]), pal["papel"])

    def legenda(s, im, t, e, pal):
        for g in s.c.get("legendas", []):
            if g["a"] <= t < g["b"]:
                dt = t - g["a"]; k = 1 + .16 * math.exp(-dt * 14); q = s._leg(g["txt"], pal); h, w = q.shape[:2]; r = math.radians(-2.2)
                M = np.float32([[k * math.cos(r), k * math.sin(r), 0], [-k * math.sin(r), k * math.cos(r), 0]]); c = M[:, :2] @ [w / 2, h / 2]; M[:, 2] = [540 - c[0], 1500 - c[1]]
                a = cv2.warpAffine(q[..., 3], M, (W, H)); b = cv2.warpAffine(q[..., :3], M, (W, H), borderMode=cv2.BORDER_REPLICATE); y0, y1 = 1330, 1680
                A = a[y0:y1, :, None].astype(np.uint16); im[y0:y1] = ((im[y0:y1] * (255 - A) + b[y0:y1] * A) // 255).astype(np.uint8)

    def _leg(s, txt, pal):
        s.__dict__.setdefault("cl", {}); ch = (txt, pal["tecido"])
        if ch not in s.cl:
            f = fonte("Archivo.ttf", 74, [900, 105]); ps = txt.upper().split(); d = [p.strip(".,:?!…").lower() in s.c["destaques"] for p in ps]; sp = f.getlength(" "); w = int(sum(f.getlength(p) for p in ps) + sp * (len(ps) - 1)) + 56
            im = Image.new("RGBA", (w, 116), (16, 14, 20, 255)); D = ImageDraw.Draw(im); D.rectangle((0, 0, w - 1, 115), outline=(250, 240, 214), width=5); x = 28
            for p, k in zip(ps, d): D.text((x, 58), p, font=f, fill=(255, 208, 0) if k else (250, 240, 214), anchor="lm"); x += f.getlength(p) + sp
            a = np.array(im); s.cl[ch] = a if w <= 1000 else cv2.resize(a, (1000, int(116 * 1000 / w)), interpolation=cv2.INTER_AREA)
        return s.cl[ch]

    # ---------- quadro
    def quadro(s, i):
        t = i / s.c["fps"]; e = s.estado(t); a = s.at; S, X = a["silencio"], a["explode"]; pal = s.pal[e["ato"]["paleta"]]; im = np.zeros((H, W, 3), np.uint8); ti = int(t * TINTA_FPS); z = e["cam"][0]
        clarao = e["ato"]["nome"] == "explode"
        fundo_px(im, s.ang, s.dist, s.dots_f, pal["tecido"], pal["raio"], 14. if not clarao else 22., (int(t * 12) / 12 * 14 / s.T) % 1. * 1., 0, 330. - 60 * e["bat"], .2 if e["ato"]["paleta"] != "breu" else 0.)
        ant = {"ferve": "noite", "aperta": "brasa", "volta": "clarao"}.get(e["ato"]["nome"])   # a cor nova entra como tinta derramada
        if ant and t - e["ato"]["t"] < .4:
            p0 = s.pal[ant]; R = 1700 * ((t - e["ato"]["t"]) / .4) ** 1.3; o = im.copy(); fundo_px(o, s.ang, s.dist, s.dots_f, p0["tecido"], p0["raio"], 14., 0., 0, 330., .2)
            q = s.dist + (cv2.resize(s.nz, (W, H)) - .5) * 420; im = np.where((q < R)[..., None], im, o); tinge(im, ((q >= R) & (q < R + 34)).astype(np.uint8) * 255, pal["tinta"])
        s.palavra(im, t, e, pal, False)
        corpo, br = s.figura(t, e); mb, ma = corpo[..., 2], br[..., 2]; sil = cv2.max(mb, ma)
        # raios de trás
        mao = s.braco([s.J["mao"][0]], [s.J["mao"][1]], t, e); mao = [float(v[0]) for v in s.tela(*mao, e)]; clv = s.deforma([s.J["clava"][0]], [s.J["clava"][1]], t, e); clv = [float(v[0]) for v in s.tela(*clv, e)]
        L = [np.zeros((H, W), np.uint8) for _ in range(3)]; Lf = [np.zeros((H, W), np.uint8) for _ in range(3)]; r = random.Random(ti * 31 + 5); jt = t * TINTA_FPS % 1
        gr = 1 + .25 * (z - 1)
        cai = [0.0, 2.0, 5.0, 6.5, 8.5]   # descargas do céu na clava, na batida
        for c0 in cai:
            if c0 <= t < c0 + .34: s.raios_tinta(*L, (540 + r.uniform(-260, 260), -60), clv, int(c0 * 10) * 7 + int((t - c0) * 10), 46 * (1 - (t - c0) * 1.6), .17, 3)
        if t < S and r.random() < .35 + .5 * e["pw"]:
            for _ in range(1 + int(2 * e["pw"])):
                q = random.Random(ti * 7 + _); b = s.J["contorno"][q.randrange(0, 250)]; p = s.tela(*s.deforma([b[0]], [b[1]], t, e), e); p = [float(v[0]) for v in p]; n = math.atan2(p[1] - 800, p[0] - 540) + q.uniform(-.7, .7); d = q.uniform(120, 330) * gr
                s.raios_tinta(*(Lf if q.random() < .4 else L), p, (p[0] + math.cos(n) * d, p[1] + math.sin(n) * d), ti * 13 + _, 13 * gr, .22, 2)
        if clarao and t - X < 2.9:
            dt = t - X; tk = int(dt * 3); fo = (1 - sm(2.0, 2.9, dt)) * (1 - .55 * (dt * 3 % 1))   # só 3 desenhos por segundo: afina em vez de piscar
            tk += 40; q = random.Random(tk)
            for j in range(9 if dt < .8 else 4):
                n = (j + q.random() * .7) / (9 if dt < .8 else 4) * 6.283; s.raios_tinta(*L, (540, 760), (540 + math.cos(n) * 1500, 760 + math.sin(n) * 1500), tk * 11 + j, 40 * fo + 6, .13, 2)
            s.raios_tinta(*Lf, mao, (mao[0] - q.uniform(60, 330), -80), tk * 3 + 1, (74 - 38 * sm(.5, 1.1, dt)) * fo + 6, .12, 3); s.raios_tinta(*Lf, mao, (mao[0] - q.uniform(120, 420), mao[1] + q.uniform(100, 900)), tk * 3 + 2, 30 * fo + 5, .16, 2)
        def poe_raio(l):
            tinge(im, l[0], pal["tinta"]); tinge(im, l[1], pal["aura"][1] if not clarao else pal["papel"]); tinge(im, l[2], pal["papel"] if not clarao else (255, 255, 255))
        if not clarao: poe_raio(L)
        s.aura(im, sil, t, e, pal)
        if clarao: poe_raio(L)
        s.palavra(im, t, e, pal, True)
        s.pedras(im, t, e, pal, False)
        if z < 2.6: s.pipo(im, t, e, pal)
        # figura: borda de adesivo, contraluz, 3 tintas
        b = cv2.dilate(sil, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(9 * z ** .7) * 2 + 1,) * 2)); breu = e["ato"]["paleta"] == "breu"
        tinge(im, b, pal["papel"] if not breu else pal["spot"]); dv = int(7 + 9 * z)
        desl = lambda m, dx, dy: cv2.warpAffine(m, np.float32([[1, 0, dx], [0, 1, dy]]), (W, H))
        resp = 1.15 + .4 * math.sin(2 * math.pi * t / s.batida / 4) + .5 * e["bat"]; cor = pal["aura"][1] if not breu else (250, 240, 214); fo = .9 if not breu else .0
        def pele(tx, m):
            dentro = cv2.GaussianBlur(cv2.resize(sil, (W // 4, H // 4)), (0, 0), 3.2 * z ** .5); luz = cv2.resize(255 - dentro, (W, H)); luz = (np.clip((luz.astype(np.float32) - 40) * 1.7 * fo * min(1.3, .4 + e["pw"]), 0, 255)).astype(np.uint8)
            imprime(im, tx, m, s.dots, pal["papel"], pal["tinta"], pal["spot"], resp, luz, cor)
        pele(corpo, mb); s.pano(im, t, e, pal)
        if abs(e["om"]) > 2 or abs(e["co"]) > 2: tinge(im, cv2.min(desl(ma, -8 * z, 10 * z), mb), pal["tinta"])
        pele(br, ma)
        ol = sm(a["aperta"] + .8, S, t) if t < X else 1 - sm(V0 := a["volta"] - .6, a["volta"] + .4, t)
        if ol > .02: s.olhos(im, t, e, ol, pal)
        s.fumaca(im, t, e, pal); s.chao(im, t, e, pal); poe_raio(Lf); s.pedras(im, t, e, pal, True)
        if clarao and t - X < .7: im = s.onda(im, t - X)
        q = i - round(X * s.c["fps"])   # quadro de impacto: um só clarão, 2 quadros iguais em preto e branco invertido
        if q in (0, 1): im = s.impacto(im, sil, q)
        s.legenda(im, t, e, pal); tinge(im, s.ass_f, pal["tinta"]); tinge(im, s.ass, pal["papel"])
        acaba(im, s.tex, s.falha, pal["tecido"] if q not in (0, 1) else (230, 224, 210)); return im

    def olhos(s, im, t, e, k, pal):
        z = e["cam"][0]
        for j, (x, y) in enumerate(s.J["olhos"]):
            x, y = s.deforma([x], [y], t, e); x, y = [float(v[0]) for v in s.tela(x, y, e)]; f = k * z * (1 if j == 0 else .8) * (1 + .12 * math.sin(int(t * 12) * 2.3))
            for esc, cor in ((1.5, pal["tinta"]), (1.15, (255, 208, 0)), (.7, (255, 252, 240))):
                m = np.zeros((H, W), np.uint8); a, b = 15 * f * esc, 5.5 * f * esc; r = 34 * f * esc
                pts = [(x + math.cos(u) * a, y + math.sin(u) * b + math.cos(u) * 1.5 * f) for u in np.linspace(0, 6.283, 24)]; cv2.fillPoly(m, [np.int32(np.array(pts) * 16)], 255, cv2.LINE_AA, 4)
                if esc < 1.4: cv2.fillPoly(m, [np.int32(np.array([(x - r * 1.5, y - 2 * f), (x, y - 2.4 * f), (x + r * 1.5, y + 2 * f), (x, y + 2.4 * f)]) * 16)], 255, cv2.LINE_AA, 4)
                tinge(im, m, cor)

    def impacto(s, im, sil, q):
        g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY); b = (g > 105); b = ~b; o = np.where(b[..., None], np.uint8([250, 246, 236]), np.uint8([12, 10, 14])).astype(np.uint8); return o

    def onda(s, im, dt):
        """anel do choque: empurra a estampa inteira"""
        q = 4; y, x = np.mgrid[0:H // q, 0:W // q].astype(np.float32) * q; dx, dy = x - 500, y - 800; d = np.hypot(dx, dy) + 1; R = 1900 * saida(dt / .75); k = np.exp(-((d - R) / 120) ** 2) * 70 * (1 - dt / .7)
        mx = cv2.resize(x - dx / d * k, (W, H)); my = cv2.resize(y - dy / d * k, (W, H)); return cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
