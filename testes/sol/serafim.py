"""O SERAFIM em 2D sobre pontos 3D: malhas projetadas e pintadas por pixel, para poder animar barato.
Asas: poucas labaredas grandes, com a textura das proeminências reais do SDO (AIA 304, borda do disco aberta em faixa). Rodas: metal queimado, quase no escuro; só alguns olhos acendem."""
import math, os
import cv2, numpy as np
from numba import njit
from corpo import V, un, rot
F3 = np.float32
@njit(cache=True, fastmath=True)
def pinta(P, A, T, w, h, zb, O):
    """triângulos com perspectiva: P (n,3)=x,y,profundidade; A atributos; zb profundidade; O saída"""
    k = A.shape[1]
    for i in range(T.shape[0]):
        a, b, c = T[i]; x0, y0, z0 = P[a]; x1, y1, z1 = P[b]; x2, y2, z2 = P[c]; d = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
        if abs(d) < 1e-6 or min(z0, z1, z2) < .2: continue
        for y in range(max(0, int(math.ceil(min(y0, y1, y2)))), min(h - 1, int(max(y0, y1, y2))) + 1):
            for x in range(max(0, int(math.ceil(min(x0, x1, x2)))), min(w - 1, int(max(x0, x1, x2))) + 1):
                l1 = ((x - x0) * (y2 - y0) - (x2 - x0) * (y - y0)) / d; l2 = ((x1 - x0) * (y - y0) - (x - x0) * (y1 - y0)) / d; l0 = 1 - l1 - l2
                if l0 < -1e-4 or l1 < -1e-4 or l2 < -1e-4: continue
                q0, q1, q2 = l0 / z0, l1 / z1, l2 / z2; z = 1 / (q0 + q1 + q2)
                if z >= zb[y, x]: continue
                zb[y, x] = z
                for j in range(k): O[y, x, j] = (A[a, j] * q0 + A[b, j] * q1 + A[c, j] * q2) * z
def grade(n, m): i = np.arange(n * m).reshape(n, m); a, b, c, d = i[:-1, :-1].ravel(), i[1:, :-1].ravel(), i[1:, 1:].ravel(), i[:-1, 1:].ravel(); return np.concatenate([np.stack([a, b, c], 1), np.stack([a, c, d], 1)])
def bez(p, t): p = np.array(p, float); t = np.atleast_1d(t)[:, None]; n = len(p) - 1; return sum(math.comb(n, i) * (1 - t) ** (n - i) * t ** i * p[i] for i in range(n + 1))
sv = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def cor_fogo(x):
    """escuro âmbar, ouro, branco"""
    x = np.clip(x, 0, 1.6)[..., None]; return F3([1., .42, .16]) * x * .40 + F3([1., .70, .38]) * x ** 2 * 1.5 + F3([1., .93, .80]) * x ** 4 * 2.4
BONS = (1109, 73, 2253, 807, 958, 1259)   # onde a borda real tem proeminências (em 2400 partes)
class Serafim:
    def __init__(s, ruido, dados="/tmp/sol"):
        s.pm = np.load(dados + "/prom.npy", mmap_mode="r"); s.ru = ruido; g = np.random.default_rng(6); s.pen = []
        for asa, (n, comp, lar) in dict(abre=(11, 1.75, .185), sobe=(7, 1.15, .135), cobre=(8, 1.05, .13)).items():   # penas longas e, por cima da raiz delas, uma fila curta e o osso aceso
            for x in (-1, 1):
                for fila, m, kc, kl in ((0, n, 1., 1.), (1, n - 2, .46, 1.05), (2, 1, 1., 1.)): s.pen += [dict(asa=asa, x=x, fila=fila, s=(i + .5) / m, L=comp * kc * g.uniform(.93, 1.06), w=lar * kl * g.uniform(.92, 1.08), f=g.uniform(0, 6.28), k=int(BONS[g.integers(6)] * 4096 / 2400), sem=g.uniform(0, 900), cur=g.uniform(.10, .20)) for i in range(m)]
        s.ol = []
        for i, (R, n, S) in enumerate(((.933, 26, .092), (.686, 19, .079), (.44, 13, .070))): s.ol += [dict(r=i, R=R, a=2 * math.pi * (j + g.uniform(-.2, .2)) / n, S=S * g.uniform(.75, 1.45), o=g.random(), f=g.uniform(0, 6.28)) for j in range(n)]
    def penas(s, C, t, infla, bate):
        """linha de centro, largura e frente de cada labareda. infla 0..1 abre as asas"""
        for p in s.pen:
            x = p["x"]; e = lambda *q: [C + V(x * a, b, c) for a, b, c in q]; a = infla; u = p["s"]; y = .06 * math.sin(t * 2)
            if p["asa"] == "abre": osso = e((.25, .1, -.6), (.9 + .2 * a, .7 + .9 * a + y, -.8), (1.7 + .5 * a, .55 + 1.0 * a + y, -.8), (2.0 + .75 * a, .1 + .75 * a, -.6)); an = -84 + (30 + 66 * a) * u ** 1.05 + 8 * a; pl = .72 + .50 * math.sin(math.pi * (.25 + .5 * u))
            elif p["asa"] == "sobe": osso = e((.15, .15, .1), (.9, -.05, .3), (1.45, .05 + .2 * a, .3), (1.45, .55 + .45 * a, .1)); an = 45 + (62 + 22 * a) * u + 12 * a; pl = .65 + .5 * u
            else: osso = e((.45, .30, .8), (.85 + .35 * a, .30, .9), (1.10 + .45 * a, -.10, .9), (1.0 + .5 * a, -.65, .9)); an = -78 - 40 * u * (1 - .55 * a) + 14 * a; pl = .75 + .45 * math.sin(math.pi * u)
            k = np.linspace(0, 1, 64)
            if p["fila"] == 2: c = bez(osso, k); tg = un(np.gradient(c, axis=0)); lat = un(np.cross(V(0, 0, 1), tg)) * x; yield p, c + V(0, 0, .12), lat, p["w"] * .62 * np.sin(np.pi * np.clip(k * .92 + .06, 0, 1)) ** .5; continue
            b = bez(osso, .06 + .92 * u)[0]; an = math.radians(an); d = V(x * math.cos(an), math.sin(an), 0); lat = un(np.cross(V(0, 0, 1), d)) * x; L = p["L"] * pl * (.80 + .22 * a) * (1 + .02 * math.sin(t + p["f"])); sw = .035 * np.sin(2.2 * k - 2 * t + 3 * u) * k; sg = -1 if p["asa"] != "sobe" else 1
            c = b + np.outer(k * L, d) + np.outer((sg * k ** 2 * p["cur"] + sw) * L, lat) + np.outer(np.sin(np.pi * k) * .10 + .02 * p["fila"] - .012 * (u * 11 % 2), V(0, 0, 1)); yield p, c, lat, p["w"] * (.62 + .55 * np.sin(np.pi * np.clip(k, 0, .62) / 1.24)) * np.sqrt(np.clip(1 - np.clip((k - .70) / .30, 0, 1) ** 2, 0, 1)) * (.88 + .22 * a) + 1e-3
    def asas(s, pr, C, t, infla=1., forca=1., bate=0., solz=None):
        """camada em meia resolução: cor (já com a transparência) e transparência"""
        w, h = 540, 960; I = np.zeros((h, w, 3), np.float32); Al = np.zeros((h, w), np.float32); T = grade(64, 7); U = np.tile(np.linspace(-1, 1, 7), 64); K = np.repeat(np.linspace(0, 1, 64), 7); fr = (t / (2 * math.pi) * 24) % 72; i0 = int(fr); f = fr - i0; L = []
        for p, c, lat, la in s.penas(C, t, infla, bate): P = c[:, None] + (la[:, None] * np.linspace(-1, 1, 7))[..., None] * lat.reshape(-1, 1, 3); q = pr(P.reshape(-1, 3)); q[:, :2] /= 2; L.append((q[:, 2].mean(), p, q))
        for _, p, q in sorted(L, key=lambda z: ({"abre": 0, "sobe": 1, "cobre": 2}[z[1]["asa"]], z[1]["fila"], z[1]["s"])):
            x0, y0 = np.maximum(np.floor(q[:, :2].min(0)), 0).astype(int); x1, y1 = np.minimum(np.ceil(q[:, :2].max(0)) + 1, (w, h)).astype(int)
            if x1 - x0 < 3 or y1 - y0 < 3: continue
            q = q - (x0, y0, 0); O = np.zeros((y1 - y0, x1 - x0, 2)); zb = np.full(O.shape[:2], 1e9); pinta(q, np.stack([U, K], 1), T, O.shape[1], O.shape[0], zb, O); m = zb < 1e8; u, v = F3(O[..., 0]), F3(O[..., 1])
            if solz is not None: m &= ~solz(zb, x0, y0)
            sm = p["sem"]; n1 = s.ru(1, u * 60 + sm, v * 170 - t * 40.7 * 4 + sm) ; n2 = s.ru(2, u * 110 + 170 * n1 + 40 * np.sin(5 * v + sm) + sm, v * 95 - t * 40.7 * 6 + 110 * n1); n3 = s.ru(3, u * 130 + 210 * n2 + sm, v * 60 + 120 * n1 - t * 40.7 * 8); fib = np.clip(1 - np.abs(n2 - .5) * 6.5, 0, 1) ** 2 * .75 + np.clip(1 - np.abs(n3 - .5) * 7, 0, 1) ** 2 * .45
            mx, my = np.float32(p["k"] + (u + .25 * (n1 - .5)) * 60) % 4095, np.float32(3 + v.clip(0) ** .8 * 140 + 14 * (n1 - .5)).clip(0, 158); S = cv2.remap(np.asarray(s.pm[i0]), mx, my, cv2.INTER_LINEAR) * F3(1 - f) + cv2.remap(np.asarray(s.pm[(i0 + 1) % 72]), mx, my, cv2.INTER_LINEAR) * F3(f); S = S / 255.
            au = np.abs(u + .16 * (n1 - .5)); osso = p["fila"] == 2; e = sv(.95, .22, au) * (1 if osso else sv(0, .22 if p["fila"] == 0 else .12, v)) * sv(1.0, .62, v + .10 * (n2 - .5))
            if osso: x = e * (.30 + .75 * fib + .8 * S) * (.8 + .4 * n1)
            else: ha = np.exp(-(u / .075) ** 2) * (1 - v).clip(0) ** .5; bo = np.exp(-((au - .80) / .10) ** 2); x = e * (.24 + .55 * ha + .20 * bo * (.4 + n2) + .75 * fib * (.4 + .6 * au) * (1 - .75 * sv(.25, .95, v)) + 1.9 * S ** 1.05) * (.72 + .5 * np.exp(-(v / .30) ** 2)) * (1 - .72 * sv(.35, 1., v)) * (.80 + .4 * n1) * (.86 + .22 * u * p["x"]) * (1.12 if p["fila"] else 1.)
            al = np.where(m, np.clip(e * (.80 + x * .3), 0, .96), 0); x = np.where(m, x, 0) * forca * dict(abre=1.25, sobe=1.45, cobre=1.05)[p["asa"]]; r = I[y0:y1, x0:x1]; r[:] = r * (1 - al[..., None]) + cor_fogo(x); r = Al[y0:y1, x0:x1]; r[:] = r + al * (1 - r)
        return I, Al
    def aros(s, C, t):
        out = []
        for i, (R, th, tx, ty, v) in enumerate(((.933, .15, 8, 10, 1), (.686, .119, -34, 40, -1), (.44, .097, 34, -46, 2))): out.append((R, th, rot((0, 1, 0), np.radians(ty)) @ rot((1, 0, 0), np.radians(tx) - .5), v * t * .5))
        return out
    def rodas(s, pr, C, t, luz, acesos=.16, brilho=1., pos=None, sol=V(0, 0, 0), infla=1.):
        """metal queimado iluminado de leve pelo Sol; olhos: a maioria só um reflexo, alguns acesos. acesos = fração"""
        C = C + V(0, .10, 0); w, h = 1080, 1920; zb = np.full((h, w), 1e9); O = np.zeros((h, w, 7)); N, M = 200, 14; a = np.linspace(0, 2 * np.pi, N); b = np.linspace(0, 2 * np.pi, M); T = grade(N, M); A = s.aros(C, t)
        for j, (R, th, Q, g) in enumerate(A):
            ca, sa, cb, sb = np.cos(a)[:, None], np.sin(a)[:, None], np.cos(b)[None], np.sin(b)[None]; sg = lambda z: np.sign(z) * abs(z) ** .5; ra, z = sg(cb) * th, sg(sb) * th * .28; X = np.stack([ca * (R + ra), sa * (R + ra), z + 0 * ca], -1).reshape(-1, 3) @ Q.T + C; n = un(np.stack([ca * sg(cb) * .4, sa * sg(cb) * .4, sg(sb) + 0 * ca], -1).reshape(-1, 3)) @ Q.T; pinta(pr(X), np.c_[n, np.repeat(a - g, M) * R, np.tile(cb[0], N), np.full(N * M, 1.), np.full(N * M, j)], T, w, h, zb, O)
        ys, xs = np.where(O[..., 5] > 0); I = np.zeros((h, w, 3), np.float32); al = np.zeros((h, w), np.float32)
        if len(ys) == 0: return I, al
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; o = F3(O[y0:y1, x0:x1]); on = o[..., 5]; q1 = s.ru(2, o[..., 3] * 130 + 77 * o[..., 6], o[..., 4] * 50); q2 = s.ru(3, o[..., 3] * 210, o[..., 4] * 90 + 60 * q1); lz = un(sol - C); vw = un(pos - C); nd = o[..., :3] @ F3(lz); df = np.clip(nd, 0, 1); hv = un(lz + vw); es = np.clip(np.abs(o[..., :3] @ F3(hv)), 0, 1) ** 26; bo = np.clip(abs(o[..., 4]) - .72, 0, 1) * 3.5
        met = (.016 + .10 * q1 ** 2)[..., None] * F3([1., .62, .40]) + ((df * .55 + es * 1.3) * (.15 + 2.2 * q2 ** 2.2) * luz)[..., None] * F3([1., .60, .28]) + (np.clip(1 - np.abs(q2 - .5) * 16, 0, 1) ** 2 * q1 ** 3 * 1.5 * luz)[..., None] * F3([1., .28, .05]) * .5 + (bo * (.08 + .95 * df) * q2 * luz)[..., None] * F3([1., .7, .42]); som = sv(-.9, .9, (np.mgrid[y0:y1, x0:x1][0] - pr(C[None])[0, 1]) / -330.)[..., None]; I[y0:y1, x0:x1] = met * on[..., None] * (.25 + .95 * som); al[y0:y1, x0:x1] = on
        for e in s.ol:
            R, th, Q, g = A[e["r"]]; an = e["a"] + g; c = V(math.cos(an) * R, math.sin(an) * R, .06) @ Q.T + C; zv = un(pos - c); tg = V(-math.sin(an), math.cos(an), 0) @ Q.T; tg = un(tg - zv * (tg @ zv)); p, q = pr(np.stack([c, c + tg * e["S"]])); r = np.hypot(*(q - p)[:2]); n = int(r * 1.25) + 2; cx, cy = p[:2]; x0, y0 = int(cx) - n, int(cy) - n
            if x0 < 0 or y0 < 0 or x0 + 2 * n > w or y0 + 2 * n > h or r < 2 or zb[int(cy), int(cx)] < p[2] - .30: continue
            X, Y = np.meshgrid(np.arange(2 * n) + x0 - cx, np.arange(2 * n) + y0 - cy); ux, uy = (q - p)[:2] / r; u, v = F3((X * ux + Y * uy) / r), F3((-X * uy + Y * ux) / r); pis = 1 - .97 * max(0, 1 - abs(((t / (2 * math.pi) * 3 + e["f"]) % 1) - .5) / .025); ab = .50 * max(.03, pis) * (.75 + .5 * e["o"]); hh = ab * np.clip(1 - np.abs(u) ** 2.1, 0, 1) ** .8; d = np.abs(v) - hh; den = np.clip(-d * r * .9, 0, 1) * (np.abs(u) < 1); ac = brilho * float(sv(1 - acesos - .04, 1 - acesos + .02, e["o"])); rr = np.hypot(u, v * 1.02) / .42; ang = np.arctan2(v, u); fi = s.ru(3, np.cos(ang) * 150 + 40 * e["f"], np.sin(ang) * 150 + rr * 30); iris = np.clip((1 - rr) * 12, 0, 1) * np.clip((rr - .36) * 14, 0, 1)
            pal = np.exp(-(d / .06) ** 2) * (np.abs(u) < 1.05); escl = den * (1 - np.clip((1.05 - rr) * 12, 0, 1)); L = (iris * (.10 + 3.2 * fi ** 3) * np.clip(1.5 - 1.1 * rr, .08, 1) * np.clip(1.05 - .9 * (-v / np.maximum(hh, .05)), .25, 1.3))[..., None] * F3([1., .66, .28]) * (.035 + 2.9 * ac) + escl[..., None] * F3([.8, .62, .45]) * (.012 + .16 * ac) + pal[..., None] * F3([1., .55, .22]) * (.05 + .5 * ac) * (.4 + luz * .6); gl = np.exp(-(((u + .12) / .05) ** 2 + ((v + .13) / .05) ** 2)); L += (gl * den)[..., None] * F3([1, .93, .8]) * (.25 * luz + 1.5 * ac); L *= np.clip(den + pal, 0, 1)[..., None]; k = np.clip(den + pal * .8, 0, 1)[..., None]; b = I[y0:y0 + 2 * n, x0:x0 + 2 * n]; b[:] = b * (1 - k) + L; b += (np.exp(-(X ** 2 + Y ** 2) / (r * 1.1) ** 2) * .05 * ac)[..., None] * F3([1., .6, .25]) * 1.; z = al[y0:y0 + 2 * n, x0:x0 + 2 * n]; z[:] = np.maximum(z, k[..., 0])
        return I, al
