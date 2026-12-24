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
        for asa, (n, comp, lar) in dict(abre=(7, 3.5, .62), sobe=(4, 1.9, .36), cobre=(4, 2.5, .50)).items():
            for x in (-1, 1): s.pen += [dict(asa=asa, x=x, s=(i + .5) / n, L=comp * g.uniform(.8, 1.15), w=lar * g.uniform(.8, 1.2), f=g.uniform(0, 6.28), k=int(BONS[g.integers(6)] * 4096 / 2400), sem=g.uniform(0, 900), cur=g.uniform(.25, .6)) for i in range(n)]
        s.ol = []
        for i, (R, n, S) in enumerate(((1.06, 26, .105), (.78, 19, .09), (.50, 13, .08))): s.ol += [dict(r=i, R=R, a=2 * math.pi * (j + g.uniform(-.2, .2)) / n, S=S * g.uniform(.75, 1.45), o=g.random(), f=g.uniform(0, 6.28)) for j in range(n)]
    def penas(s, C, t, infla, bate):
        """linha de centro, largura e frente de cada labareda. infla 0..1 abre as asas"""
        for p in s.pen:
            x = p["x"]; e = lambda *q: [C + V(x * a, b, c) for a, b, c in q]; a = infla; u = p["s"]
            if p["asa"] == "abre": osso = e((.3, 0, -.7), (1.6, 1.0 + .7 * a, -1.), (3.0, 1.0 + 1.3 * a, -.9), (4.2 + .9 * a, .2 + 1.2 * a, -.5)); d = un(V(x * (.35 + .8 * u), -1 + .75 * u * (.4 + a), .1))
            elif p["asa"] == "sobe": osso = e((.15, .2, -.3), (1.5, .1, -.2), (2.3, .5 + .4 * a, -.3), (2.2, 1.0 + .55 * a, -.4)); d = un(V(x * (.85 - 1.05 * u), .25 + .8 * u, 0))
            else: osso = e((.5, .5, .7), (1.5 + .3 * a, .6, .9), (1.8 + .5 * a, -.6, 1.), (1.2 + .5 * a, -1.7, 1.)); d = un(V(x * (.45 - .75 * u), -.9, .1))
            b = bez(osso, u)[0]; k = np.linspace(0, 1, 34); lat = un(np.cross(V(0, 0, 1), d)) * x; L = p["L"] * (.72 + .33 * a) * (1 + .03 * math.sin(t + p["f"])); sw = .10 * np.sin(2.6 * k - 2 * t + p["f"]) * k
            c = b + np.outer(k * L, d) + np.outer((k ** 2 * p["cur"] + sw) * L * .55, lat) + np.outer(k ** 2.4 * L * .10, V(0, -1, 0) if p["asa"] != "sobe" else V(0, .3, 0)) + np.outer(np.sin(np.pi * k) * .25, V(0, 0, 1)); yield p, c, lat, p["w"] * (.45 + 1.0 * np.sin(np.pi * np.clip(k * .8 + .10, 0, 1)) ** .8) * (.8 + .3 * a)
    def asas(s, pr, C, t, infla=1., forca=1., bate=0., solz=None):
        """camada em meia resolução: cor (já com a transparência) e transparência"""
        w, h = 540, 960; I = np.zeros((h, w, 3), np.float32); Al = np.zeros((h, w), np.float32); T = grade(34, 7); U = np.tile(np.linspace(-1, 1, 7), 34); K = np.repeat(np.linspace(0, 1, 34), 7); fr = (t / (2 * math.pi) * 24) % 72; i0 = int(fr); f = fr - i0; L = []
        for p, c, lat, la in s.penas(C, t, infla, bate): P = c[:, None] + (la[:, None] * np.linspace(-1, 1, 7))[..., None] * lat; q = pr(P.reshape(-1, 3)); q[:, :2] /= 2; L.append((q[:, 2].mean(), p, q))
        for _, p, q in sorted(L, key=lambda z: -z[0]):
            x0, y0 = np.maximum(np.floor(q[:, :2].min(0)), 0).astype(int); x1, y1 = np.minimum(np.ceil(q[:, :2].max(0)) + 1, (w, h)).astype(int)
            if x1 - x0 < 3 or y1 - y0 < 3: continue
            q = q - (x0, y0, 0); O = np.zeros((y1 - y0, x1 - x0, 2)); zb = np.full(O.shape[:2], 1e9); pinta(q, np.stack([U, K], 1), T, O.shape[1], O.shape[0], zb, O); m = zb < 1e8; u, v = F3(O[..., 0]), F3(O[..., 1])
            if solz is not None: m &= ~solz(zb, x0, y0)
            sm = p["sem"]; n1 = s.ru(1, u * 60 + sm, v * 170 - t * 40.7 * 4 + sm) ; n2 = s.ru(2, u * 110 + 170 * n1 + 40 * np.sin(5 * v + sm) + sm, v * 95 - t * 40.7 * 6 + 110 * n1); n3 = s.ru(3, u * 130 + 210 * n2 + sm, v * 60 + 120 * n1 - t * 40.7 * 8); fib = np.clip(1 - np.abs(n2 - .5) * 6.5, 0, 1) ** 2 * .75 + np.clip(1 - np.abs(n3 - .5) * 7, 0, 1) ** 2 * .45
            mx, my = np.float32(p["k"] + (u + .25 * (n1 - .5)) * 105) % 4095, np.float32(3 + v.clip(0) ** .8 * 140 + 14 * (n1 - .5)).clip(0, 158); S = cv2.remap(np.asarray(s.pm[i0]), mx, my, cv2.INTER_LINEAR) * F3(1 - f) + cv2.remap(np.asarray(s.pm[(i0 + 1) % 72]), mx, my, cv2.INTER_LINEAR) * F3(f); S = S / 255.
            rasga = np.abs(u) ** 2.6 * 1.05 + .55 * (n1 - .5) + v ** 3 * .55 * (.5 + n2); bd = np.exp(-((rasga - .74) / .085) ** 2) * (1 - v) ** .5; e = sv(1., .72, rasga) * sv(1., .72, v + .30 * (n2 - .5)) * sv(0, .05, v); x = e * (.04 + .26 * bd * (.35 + n2) + .52 * fib * (1 - .45 * v) + 1.7 * S ** 1.05 * (1 - .4 * v) + .34 * np.exp(-(v / .20) ** 2)) * (.75 + .5 * n1)
            al = np.where(m, np.clip(e * (.34 + x * .6), 0, .9), 0); x = np.where(m, x, 0) * forca * dict(abre=.92, sobe=1.15, cobre=.80)[p["asa"]]; r = I[y0:y1, x0:x1]; r[:] = r * (1 - al[..., None]) + cor_fogo(x); r = Al[y0:y1, x0:x1]; r[:] = r + al * (1 - r)
        return I, Al
    def aros(s, C, t):
        out = []
        for i, (R, th, tx, ty, v) in enumerate(((1.06, .17, 8, 10, 1), (.78, .135, -34, 40, -1), (.50, .11, 34, -46, 2))): out.append((R, th, rot((0, 1, 0), np.radians(ty)) @ rot((1, 0, 0), np.radians(tx) - .5), v * t * .5))
        return out
    def rodas(s, pr, C, t, luz, acesos=.16, brilho=1., pos=None, sol=V(0, 0, 0), infla=1.):
        """metal queimado iluminado de leve pelo Sol; olhos: a maioria só um reflexo, alguns acesos. acesos = fração"""
        w, h = 1080, 1920; zb = np.full((h, w), 1e9); O = np.zeros((h, w, 7)); N, M = 200, 14; a = np.linspace(0, 2 * np.pi, N); b = np.linspace(0, 2 * np.pi, M); T = grade(N, M); A = s.aros(C, t)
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
