"""Filme do Véu e do Serafim: 25 s em laço, 6 planos, sobre camadas 3D (filme3d.py) e o Sol real.
Uso: python3 filme.py CAMADAS quadro T saida.jpg | python3 filme.py CAMADAS video INICIO FIM saida.mkv | python3 filme.py CAMADAS folha saida.jpg"""
import json, subprocess, functools
from veu_comp import *
from filme3d import CAMS, NL, RAIOS
from quadros_sol import rot
import veu
DUR, FPS = 25., 30
def K(t, *p):
    """curva suave por chaves (t, valor)"""
    if t <= p[0][0]: return p[0][1]
    for (a, x), (b, y) in zip(p, p[1:]):
        if t < b: u = (t - a) / (b - a); return x + (y - x) * u * u * (3 - 2 * u)
    return p[-1][1]
def solta_(t, t0, v): return 0. if t < t0 else 1 - math.exp(-(t - t0) * v)
def sobe_(z): return 1475 - (1109 + 523 * z)   # deixa a base das rodas sempre em y = 1475
def roteiro(t):
    """o que cada força está fazendo em t"""
    e = dict(cam="aberta", z=1., cx=540., cy=960., R=.93, qu=.15, br=1.1, solta=0., infla=.8, asa=.85, prata=1., ouro=1., olhos=.16, dentro=0., longe=0., treme=0., pipo=(540, 1705, .060))
    if t < 2.6: e.update(z=K(t, (0, 1.08), (2.6, 1.02)), R=1.06 - .16 * solta_(t, 0, 2.2) + 0., qu=.05 + .25 * solta_(t, 0, 1.5), infla=.55, treme=math.exp(-t * 3))
    elif t < 6.1: e.update(cam="perto", z=K(t, (2.6, 1.0), (5.5, 1.10), (6.1, 1.55)), R=K(t, (2.6, 1.06), (3.2, .98), (3.5, .96), (4.2, .86), (4.6, .85), (5.5, .75), (6.1, .75)), qu=K(t, (2.6, 0), (5.6, 1.)), br=K(t, (2.6, 1.), (6., 1.45)), infla=.35, asa=.5, pipo=(945, 1365, .10))
    elif t < 10.: e.update(cam="perto", z=K(t, (6.1, 1.55), (7., 2.0), (10., 2.18)), R=.75, qu=1., br=1.35, dentro=K(t, (6.1, 0), (6.8, 1)), infla=.3, asa=K(t, (6, .4), (10, .9)), treme=K(t, (8.6, 0), (10., .5)), pipo=(135, 1355, .10), cy=930.)
    elif t < 15.: q = solta_(t, 10.05, 1.5); f = K(t, (13.35, 0), (13.85, 1)); g = solta_(t, 13.85, 4); e.update(z=K(t, (10, 1.08), (11.2, 1.0), (13.3, 1.0), (13.85, 1.03), (15, 1.05)), R=(.76 + .54 * q) * (1 - g) + .92 * g, qu=(1. - 1.75 * q) * (1 - g) + .25 * g, br=(1.5 - .55 * q) * (1 - g) + 1.15 * g, solta=17 * solta_(t, 10.15, 2.2) * (1 - f), infla=.25 + 1.0 * q - .55 * g, asa=.9 + .6 * math.exp(-max(0, t - 10) * .8), olhos=.16 + .25 * q * (1 - g), treme=1.2 * math.exp(-(t - 10) * 2.2) + (t > 13.85) * 1.3 * math.exp(-(t - 13.85) * 3)); e["br"] *= K(t, (14.55, 1), (15., .45)); e["prata"] = K(t, (14.55, 1), (15, .35))
    elif t < 17.6: k = K(t, (15., .45), (15.35, .0)); e.update(z=K(t, (15, 1.05), (17.6, 1.08)), R=.92, qu=-.75 * (1 - k), br=.075 + k, prata=.012 + .35 * k, ouro=.02 + k, asa=.035 + k * .8, olhos=.24, infla=.6)
    elif t < 20.: a = t - 17.6; e.update(z=K(t, (17.6, 1.10), (18.3, 1.04), (20., 1.0)), R=.90 + .035 * math.sin(a * 5.2) * math.exp(-a * .5), qu=.35, br=1.2 + .5 * math.exp(-a * 2.5), infla=1.05 + .10 * math.sin(a * 5.2 + 1), asa=1.15, prata=1.2, olhos=.42, treme=1.8 * math.exp(-a * 1.7))
    else: v = K(t, (20., 0), (22.2, 1), (24.05, 1.06), (25., 0)); e.update(z=math.exp(math.log(1.0) * (1 - v) + math.log(.15) * v) if t < 24.05 else math.exp(math.log(1.08) * (1 - v / 1.06) + math.log(.143) * v / 1.06), longe=v, R=K(t, (20, .90), (24.1, .93), (25., 1.06)), qu=.1, infla=K(t, (20, 1.05), (25, .55)), asa=1., pipo=(K(t, (20., 540), (20.7, 95), (22.2, 95), (23.2, 185), (24.0, 95), (24.45, 95), (25., 540)), K(t, (20.6, 1705), (21.5, 1310), (24.0, 1310), (24.6, 1705)), K(t, (20.6, .06), (21.4, .07), (22.4, .16), (23.2, .16), (24.0, .07), (24.6, .06))))
    return e
ONDAS = [(-.22, 1.5), (3.25, .7), (4.35, .8), (5.45, .8), (10.03, 1.3), (13.85, 1.7), (17.6, 2.1), (18.55, 1.5), (19.4, 1.1)]
LEG = None
class Filme(Quadro):
    def __init__(s, pasta): super().__init__(); s.pasta = pasta; s.T = DUR; s.ser = Serafim(s.ru); s.cam_ = CAMS["aberta"]; s.pedras_(); s.c0 = corpo(); s.cen = [cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) for q in (s.ceu(3., 1.),)][0]; s.nuv = [s.ru(0, s.XX * .35, s.YY * .35)]; s.nuv.append(s.ru(1, s.XX * .45 + 200 * s.nuv[0], s.YY * .45 + 150 * s.nuv[0]))
    def prv(s, P):
        C = s.cam_; pos, z = C["pos"], C["alvo"] - C["pos"]; z = z / np.linalg.norm(z); x = np.cross(z, V3(0, 1, 0)); x /= np.linalg.norm(x); y = np.cross(x, z); f = 960 / math.tan(math.radians(C["vert"] / 2)); d = np.asarray(P, float) - pos; c = d @ z; return np.stack([540 + d @ x * f / c, 960 - d @ y * f / c, c], 1)
    def luzes(s, n):
        """EXR com as três luzes separadas; recorte das mãos volta para o lugar"""
        f = f"{s.pasta}/{n}.exr"
        if not os.path.exists(f): import glob; f = min(glob.glob(f"{s.pasta}/{n[:-3]}*.exr"), key=lambda z: abs(int(z[-7:-4]) - int(n[-3:])))   # prévia com poucas camadas: a mais próxima
        a = np.nan_to_num(le(f)).clip(0, 40)
        if a.shape[1] / a.shape[0] > .7: q = np.zeros((H, W, 4), np.float32); x0, x1, y0, y1 = round(.2 * W), round(.8 * W), H - round(.62 * H), H - round(.28 * H); q[y0:y1, x0:x1] = cv2.resize(a, (x1 - x0, y1 - y0)); return q
        return a if a.shape[0] == H else cv2.resize(a, (W, H))
    @functools.lru_cache(4)
    def camada_(s, tipo, cam, i): return s.luzes(f"{tipo}_{cam}_{i:03d}")
    def entre(s, tipo, cam, x, n, volta=False):
        i = int(math.floor(x)); f = x - i; j = (i + 1) % n if volta else min(i + 1, n - 1); i = i % n if volta else min(max(i, 0), n - 1); a = s.camada_(tipo, cam, i); return a if f < .02 or i == j else cv2.addWeighted(a, 1 - f, s.camada_(tipo, cam, j), f, 0)
    @functools.lru_cache(80)
    def tips(s, R): c = corpo(R); P = np.array([dedo(c, l, i) * ESC for l in "LR" for i in range(1, 6)]); return P
    def pedras_(s):
        g = np.random.default_rng(8); f = (1 + 5 ** .5) / 2; v = un_(np.array([(a, b * f, 0) for a in (-1, 1) for b in (-1, 1)] + [(0, a, b * f) for a in (-1, 1) for b in (-1, 1)] + [(b * f, 0, a) for a in (-1, 1) for b in (-1, 1)], float)); from scipy.spatial import ConvexHull; F = ConvexHull(v).simplices; v = un_(np.concatenate([v, np.unique(np.round([(v[a] + v[b]) / 2 for q in F for a, b in ((q[0], q[1]), (q[1], q[2]), (q[2], q[0]))], 6), axis=0)])); F = ConvexHull(v).simplices; s.pd = [dict(r=g.random(), a=g.uniform(0, 6.28), w=g.normal(0, .16), t=.02 + .20 * g.random() ** 6 + .02 * g.random(), v=talha(v, g), e=g.normal(0, 1, 3), g=g.uniform(-4, 4), n=int(g.integers(1, 3))) for _ in range(190)]; s.pf = F; C, n = rosto(corpo()); s.vz = C * ESC, n, un_(np.cross(V3(0, 1, 0), n)); s.po = [(g.random(), g.uniform(0, 6.28), g.normal(0, .14), g.uniform(.08, .3), g.uniform(.1, .7), int(g.integers(1, 4))) for _ in range(330)]
    def cai(s, r, a, w): C, n, e1 = s.vz; e2 = np.cross(n, e1); a = a + 2.4 * np.log(np.maximum(r, .1)); return C + np.multiply.outer(r * np.cos(a), e1) + np.multiply.outer(r * np.sin(a), e2) + np.multiply.outer(.35 + .42 * r + w * r, n)
    def pedras(s, im, t, prata):
        P, N, F, o = [], [], [], 0; u = t / DUR; lz = un_(V3(-14, 12, -5)); lz2 = un_(V3(13, 9, 3))
        for p in s.pd:
            f = (p["r"] - u * p["n"]) % 1; r = .55 + 5.8 * f ** 1.2; c = s.cai(np.array([r]), p["a"], p["w"])[0]; tam = p["t"] * min(1, f * 6, (1 - f) * 8) * (.5 + r / 4) * min(1, float(np.linalg.norm(c - s.cam_["pos"])) / 8.5) ** 1.5; q = p["v"] @ rot(p["e"], p["g"] * u * 6.283 * 1.).T * tam + c; T = q[s.pf]; n = un_(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])); n *= np.sign(((T.mean(1) - c) * n).sum(1, keepdims=True)); P.append(T.reshape(-1, 3)); N.append(np.repeat(np.c_[np.clip(n @ lz, 0, 1) ** 2 * 1.7 + np.clip(n @ lz2, 0, 1) ** 2 * .6 + .012, np.clip(-n @ un_(c) , 0, 1) * .16], 3, 0))
        P = s.prv(np.concatenate(P)); A = np.concatenate(N); O = np.zeros((H, W, 2)); zb = np.full((H, W), 1e9); from serafim import pinta; pinta(P, A, np.arange(len(P)).reshape(-1, 3), W, H, zb, O); m = zb < 1e8; im[m] = (F3(O[m][:, :1]) * F3([.84, .92, 1.]) * prata + F3(O[m][:, 1:]) * F3([1., .6, .24]))
        l = np.zeros((H, W), np.uint8)
        for r0, a0, w, L, b, n in s.po:
            f = (r0 - u * n) % 1; r = .5 + 5.2 * f ** 1.5; q = s.prv(s.cai(r * (1 - L * np.linspace(0, 1, 14)), np.full(14, a0), w)); cv2.polylines(l, [np.int32(q[:, :2] * 8)], False, int(210 * b * min(1, f * 5, (1 - f) * 6)), 1, cv2.LINE_AA, 3)
        im += (F3(l) / 255 * .55 * prata)[..., None] * F3([.92, .95, 1.]); return im
    def nucleo(s, im, t, sx, sy, R, k):
        """dentro do Sol: núcleos correm, batem e se fundem, cada vez mais rápido enquanto a gravidade aperta"""
        g = K(t, (6.2, .25), (9.8, 1.)); X, Y = s.XX - sx, s.YY - sy; d = np.hypot(X, Y) / R; jan = sv_(1., .80, d + .06 * (s.nuv[1] - .5)) * k; a = s.ru(2, X * .5 + 300 + 50 * t, Y * .5 + 300 - 40 * t); b = s.ru(3, X * .4 + 160 * a, Y * .4 - 60 * t); fu = (np.exp(-(d / .8) ** 2) * (.16 + .75 * a * b))[..., None] * F3([1., .40, .09]) * (.8 + .9 * g) + (np.exp(-(d / (.20 + .12 * g)) ** 2) * (.20 + .75 * g))[..., None] * F3([1., .72, .36]); L = np.zeros_like(im); PV = 26; ff = s.fase_nuc(t)
        for i in range(PV):
            x = ff + i / PV; n = int(x); f = x - n; q = random.Random(i * 13 + n * 7); an, rr = q.uniform(0, 6.28), .66 * math.sqrt(q.random()); cx, cy = sx + math.cos(an) * rr * R, sy + math.sin(an) * rr * R; an2 = q.uniform(0, 6.28); ab = (1 - min(1, f / .5)) ** 1.3 * R * .42; e = R * q.uniform(.028, .044); vis = min(1, f * 7, (1 - f) * 4)
            def bola(px, py, e, c, br):
                m = int(e * 3) + 2; x0, y0 = int(px) - m, int(py) - m
                if x0 < 0 or y0 < 0 or x0 + 2 * m > W or y0 + 2 * m > H: return
                D = np.hypot(s.XX[y0:y0 + 2 * m, x0:x0 + 2 * m] - px, s.YY[y0:y0 + 2 * m, x0:x0 + 2 * m] - py) / e; h = np.sqrt(np.clip(1 - D * D, 0, 1)); L[y0:y0 + 2 * m, x0:x0 + 2 * m] += ((h * .9 * (.4 + .6 * h) + np.exp(-D * D * .8) * .30 * np.clip(3 - D, 0, 1)) * br)[..., None] * F3(c)
            for l in (-1, 1): w_ = an2 + f * 2.6; px, py = cx + math.cos(w_) * l * (ab + e * .8), cy + math.sin(w_) * l * (ab + e * .8); bola(px, py, e, (1., .50, .20), vis)
            if f > .5:
                u = (f - .5) / .5; m = int(R * .4); x0, y0 = max(0, int(cx) - m), max(0, int(cy) - m); x1, y1 = min(W, int(cx) + m), min(H, int(cy) + m)
                if x1 > x0 and y1 > y0: D = np.hypot(s.XX[y0:y1, x0:x1] - cx, s.YY[y0:y1, x0:x1] - cy) / R; L[y0:y1, x0:x1] += ((np.exp(-(D / .06) ** 2) * (1 - u) ** 2 * 1.3 + np.exp(-((D - .34 * u) / .014) ** 2) * (1 - u) ** 1.5 * .55) * (.6 + .5 * g))[..., None] * F3([1., .86, .58])
        return im * (1 - jan[..., None] * .95) + (fu * 1.35 + L) * jan[..., None]
    def fase_nuc(s, t): a = t - 6.1; return .45 * a + .085 * a * a
    def onda(s, im, t, sx, sy, z):
        """frente que dobra o espaço (efeito visual): lente em anel que nasce no Sol e abre"""
        X, Y = s.XX - sx, s.YY - sy; r = np.hypot(X, Y) + 1e-3; d = 0; cr = 0
        for t0, f in ONDAS:
            for a in (t - t0, t - t0 - DUR):
                if 0 <= a < 1.7: r0 = (150 + 1150 * a ** .85) * max(z, .3); q = (r - r0) / (150 * max(z, .3) * (1 + .5 * a)) + .35 * (s.nuv[1] - .5); en = np.exp(-q * q * .8) * f * math.exp(-a * 1.3) * min(1, r0 / 250); d = d + 38 * min(1, z) * np.sin(2.6 * q) * en; cr = cr + np.exp(-((q - .25) / .16) ** 2) * en * .10
        if np.isscalar(d): return im
        d = d * np.clip(np.minimum(np.minimum(s.XX, W - 1 - s.XX), np.minimum(s.YY, H - 1 - s.YY)) / 110, 0, 1)
        im = np.dstack([cv2.remap(im[..., k], np.float32(s.XX + X / r * d * e), np.float32(s.YY + Y / r * d * e), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) for k, e in enumerate((.94, 1., 1.07))]); return im * (1 + 1.6 * cr[..., None]) + cr[..., None] * F3([.30, .32, .36])
    def quadro(s, t):
        t = t % DUR; e = roteiro(t); cam = e["cam"]; s.cam_ = CAMS[cam]; pr = lambda p: s.prv(np.asarray(p, float)[None])[0]; sx, sy, dz = pr((0, 0, 0)); fo = 960 / math.tan(math.radians(s.cam_["vert"] / 2)); R = e["R"] * fo / math.sqrt(max(1, dz ** 2 - e["R"] ** 2)); X, Y = s.XX - sx, s.YY - sy; r = np.hypot(X, Y); fx, fy, _ = pr(s.vz[0]); a, nev = s.nuv[0], np.clip(s.nuv[1] * 1.5 - .3, 0, 1); br, pt = e["br"], e["prata"]; nb = 1 - sv_(0, .20, e["longe"]); fp = 2 * math.pi * t / DUR
        im = s.cen.mean(2, keepdims=True) * .30 * (.25 + .75 * min(1, pt)) * nb; g = np.exp(-(((s.XX - fx + 60) / 560) ** 2 + ((s.YY - fy - 120) / 760) ** 2)) * (.45 + .75 * nev); im = im + (g * pt * nb)[..., None] * F3([.30, .325, .36])
        cor = np.float32([[1., .6, .24], [1., .73, .42], [.84, .90, 1.]]) * np.float32([[br * (1 if e["qu"] > -.3 else .8)], [e["ouro"]], [pt]]); pint = lambda v: (v[..., :3] @ cor) * F3([1., .97, .94])
        v = s.entre("pano", cam, t / DUR * 4 * NL, NL, True) if cam == "aberta" else s.entre("pano", cam, (t - 2.6) / DUR * 4 * NL, 56); al = v[..., 3:].clip(0, 1); im = im * (1 - al) + pint(v)
        ih = (e["R"] - RAIOS[0]) / (RAIOS[1] - RAIOS[0]); mv = s.entre("solta", cam, e["solta"], 18) if e["solta"] > .05 else s.entre("mao", cam, ih, 40 if cam == "aberta" else 24)
        gl = np.exp(-np.clip(r - R, 0, None) / 210); im += (gl * (.12 + .30 * nev) * br)[..., None] * F3([1., .56, .22]) * .42; ma = mv[..., 3:].clip(0, 1); mc = pint(mv); im = im * (1 - ma) + mc
        if e["dentro"] < 1 or True: im = s.pedras(im, t, pt) if e["dentro"] < .99 else im
        y0, y1 = max(0, int(sy - R)), min(H, int(sy + R) + 1); d_ = np.clip((R - r[y0:y1]) / 2, 0, 1)[..., None]; pre = im.copy(); s.sol(im, t, sx, sy, R, br, e["qu"]); q = im[y0:y1]; l = q.max(2, keepdims=True); q[:] = q * (1 - d_ + d_ * np.clip(l, .02, 9) ** .5) * (1 - d_ * (1 - min(1, br)) * .5); aperto = float(np.clip((1.12 - e["R"]) / .25, 0, 1)) * (e["solta"] < .05)
        if aperto > .02: luz = im - pre; T = s.tips(round(e["R"], 2)); T = T[T @ s.cam_["pos"] > .1 * e["R"] * np.linalg.norm(s.cam_["pos"])]; x0, y0, n, o = s.aperta(luz, sx, sy, R, s.prv(T)[:, :2] if len(T) else [], aperto); luz[y0:y0 + 2 * n, x0:x0 + 2 * n] = o; im = pre * (1 - np.clip((R - r) / 3, 0, 1))[..., None] + np.maximum(luz, 0)
        qh = float(np.clip((e["qu"] - .3) / .7, 0, 1)); im = im * (1 - qh * np.clip((R - r) / 3 + .5, 0, 1)[..., None] * F3([-.08, .15, .40])) if qh > 0 else im
        if e["dentro"] > 0: im = s.nucleo(im, t, sx, sy, R, e["dentro"])
        k = ma * (.72 if e["dentro"] > .5 else 1.); im = im * (1 - k) + (mc + (gl * (.12 + .30 * nev) * br)[..., None] * F3([1., .56, .22]) * .12) * k
        hz = np.clip((s.YY - 1080) / 700, 0, 1) ** 1.2 * (.25 + .9 * nev); im = im * (1 - .55 * hz[..., None]) + hz[..., None] * F3([.085, .070, .058]) * min(1, pt) * nb
        SR_ = SER; solz = lambda zb, x, y: (np.hypot(s.xx[y:y + zb.shape[0], x:x + zb.shape[1]] * 2 - sx, s.yy[y:y + zb.shape[0], x:x + zb.shape[1]] * 2 - sy) < R) & (zb > dz - .5)
        w, al = s.ser.asas(s.prv, SR_, fp, e["infla"], e["asa"] * .95, solz=solz); w = bl(w, .7); q = largo(cv2.resize(w, (270, 480), interpolation=cv2.INTER_AREA), 14); im += cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC).clip(0) * .55; im = im * (1 - cv2.resize(al, (W, H)))[..., None] + cv2.resize(w, (W, H), interpolation=cv2.INTER_CUBIC).clip(0)
        if cam == "aberta": w, al = s.ser.rodas(s.prv, SR_, fp, .7 * min(1, br), e["olhos"], pos=s.cam_["pos"]); im = im * (1 - al)[..., None] + w
        if cam == "aberta": hz = np.clip((s.YY - 1560) / 360, 0, 1) ** 1.5 * (.6 + .5 * a); im = im * (1 - hz.clip(0, .93)[..., None])
        # câmera: zoom em volta do Sol, tremor pesado; no recuo, a cena inteira vira uma estrela entre outras
        z = e["z"]; tr = e["treme"] * 9; ox, oy = tr * math.sin(t * 31), tr * math.sin(t * 27 + 1); cx, cy = (sx, sy) if e["longe"] <= 0 else (sx, sy); px, py = (540 + (sx - 540) * .6, sy) if cam == "aberta" else (540, 960 if e["dentro"] <= 0 and t < 5.5 else sy + (960 - sy) * K(t, (5.5, 0), (6.6, 1)))
        if cam == "aberta" and e["longe"] <= 0: M = np.float32([[z, 0, sx - z * sx + ox], [0, z, sy - z * sy + oy + sobe_(z)]]); im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); qx, qy = sx, sy + sobe_(z)
        elif cam == "perto": M = np.float32([[z, 0, px - z * sx + ox], [0, z, py - z * sy + oy]]) if t >= 5.5 else np.float32([[z, 0, sx - z * sx + ox], [0, z, sy - z * sy + oy]]); im = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); qx, qy = M[0, 0] * sx + M[0, 2], M[1, 1] * sy + M[1, 2]
        else:
            k = min(1, e["longe"]); y_ = sy + sobe_(max(1., e["z"])); qx, qy = sx + (540 - sx) * k, y_ + (760 - y_) * k; z = e["z"]; M = np.float32([[z, 0, qx - z * sx], [0, z, qy - z * sy]]); some = 1 - sv_(.42, 1., np.hypot((s.XX - 540) / 600, (s.YY - 1000) / 1050)); mk = sv_(0, .018, k); peq = cv2.warpAffine(cv2.GaussianBlur(im, (0, 0), .45 / z) if z < .7 else im, M, (W, H), flags=cv2.INTER_LINEAR); ms = cv2.warpAffine(np.float32(some * mk + (1 - mk)), M, (W, H), flags=cv2.INTER_LINEAR); fundo = s.cen * .55 * k; im = fundo * (1 - ms[..., None]) + peq * ms[..., None] * (1 + .6 * k); s.irmas(im, t, k, qx, qy)
        im = s.onda(im, t, qx, qy, min(1., z)); s.sol_tela = (qx, qy); s.pipo(im, t, dict(fg=.1, fp=.6, br=min(1.25, .12 + br), vida=min(1, .15 + br), ceu=1.), *e["pipo"]); return s.revela(im, dict(bloom=1.05))
    def irmas(s, im, t, k, sx, sy):
        """a Terra, e a mesma disputa em outras estrelas"""
        for x, y, r, f in ((165, 300, 15, .1), (905, 240, 19, .45), (590, 170, 9, .8), (300, 560, 8, .3), (965, 600, 11, .7), (95, 860, 11, .5), (880, 1010, 8, .2)):
            n = int(r * 8); x0, y0 = int(x) - n, int(y) - n; x1, y1 = max(0, x0), max(0, y0); b = im[y1:y0 + 2 * n, x1:x0 + 2 * n]; X, Y = s.XX[y1:y0 + 2 * n, x1:x0 + 2 * n][:b.shape[0], :b.shape[1]] - x, s.YY[y1:y0 + 2 * n, x1:x0 + 2 * n][:b.shape[0], :b.shape[1]] - y; d = np.hypot(X, Y); p = 1 + .14 * math.sin(2 * math.pi * ((8 + round(4 * f)) * t / DUR + f)); an = np.arctan2(Y, X); c = [(1.2, 1, .75), (.9, 1, 1.2), (1.3, .75, .4)][int(f * 3)]; u = (t * .5 + f) % 1
            b += ((np.exp(-(d / (r * .55 * p)) ** 2) * 2.2 + np.exp(-d / (r * 1.1)) * .4)[..., None] * F3(c) + (np.exp(-((d - r * (3.4 - 1.7 * u)) / (r * .30)) ** 2) * np.clip(-np.sin(an), 0, 1) * math.sin(math.pi * u) * .6)[..., None] * F3([.8, .88, 1.]) + (np.exp(-((d - r * (1.5 + 1.7 * u)) / (r * .30)) ** 2) * np.clip(np.sin(an), 0, 1) * math.sin(math.pi * u) * .8)[..., None] * F3([1.2, .7, .3])) * k
        x, y, R = 790. + 500 * (1 - k), 1240., 120.; x0, x1, y0, y1 = int(max(0, x - 200)), int(min(W, x + 200)), int(y - 200), int(y + 200)
        if x1 - x0 > 5: X, Y = s.XX[y0:y1, x0:x1] - x, s.YY[y0:y1, x0:x1] - y; d = np.hypot(X, Y) / R; tx = leva(s.terra, s.tc[0] + X / R * s.tc[2] * .985, s.tc[1] + Y / R * s.tc[2] * .985, cv2.INTER_LINEAR); nz = np.sqrt(np.clip(1 - d * d, 0, 1)); l = V3(sx - x, sy - y, 210); l /= np.linalg.norm(l); lam = np.clip((X * l[0] + Y * l[1]) / R + nz * l[2] + .06, 0, 1); m = np.clip((1 - d) * R * .7, 0, 1); atm = np.exp(-np.clip(d - 1, 0, 9) * 16) * np.clip((X * l[0] + Y * l[1]) / R / np.maximum(d, .2) + .35, 0, 1); b = im[y0:y1, x0:x1]; b[:] = b * (1 - m[..., None]) + (tx ** 1.3 * (lam * 1.7)[..., None] + ((1 - nz) ** 3 * lam)[..., None] * F3([.4, .8, 1.6])) * m[..., None] + (atm * (1 - m) * .7)[..., None] * F3([.3, .6, 1.4])
    def texto(s, im, t):
        global LEG
        if LEG is None: LEG = json.load(open(AQUI + "/legendas.json")) if os.path.exists(AQUI + "/legendas.json") else []
        f = fonte("Archivo.ttf", 62, [700, 100])
        for g in LEG:
            if g["a"] <= t < g["b"]:
                if g["txt"] not in s.cl_:
                    q = Image.new("RGB", (W, 130)); al = Image.new("L", (W, 130)); d, m = ImageDraw.Draw(q), ImageDraw.Draw(al); x = 540 - d.textlength(g["txt"], font=f) / 2
                    for w_ in g["txt"].split(" "): c = (188, 208, 236) if w_.lower().startswith("gravidade") else (255, 196, 92) if w_.lower().startswith("press") else (252, 246, 234); d.text((x, 65), w_, font=f, fill=c, anchor="lm"); m.text((x, 65), w_, font=f, fill=255, anchor="lm"); x += d.textlength(w_ + " ", font=f)
                    al = np.array(al); s.cl_[g["txt"]] = F3(np.array(q)), F3(al) / 255, F3(bl(cv2.dilate(al, np.ones((9, 9), np.uint8)), 8)) / 255
                q, al, so = s.cl_[g["txt"]]; k = min(1, (t - g["a"]) / .09); r = im[1460:1590].astype(np.float32) * (1 - so[..., None] * .78 * k); im[1460:1590] = (r * (1 - al[..., None] * k) + q * al[..., None] * k).clip(0, 255).astype(np.uint8)
        q = Image.new("L", (W, 40)); ImageDraw.Draw(q).text((56, 8), "PIPOPOP  /  SOL: NASA/SDO, EQUIPE AIA", font=fonte("IBMPlexMono-Medium.ttf", 20), fill=140); b = im[1836:1876].astype(np.float32); b += (np.array(q) / 255.)[..., None] * (235 - b); im[1836:1876] = b.astype(np.uint8); return im
def talha(v, g):
    """pedra lascada: esfera achatada, cortada por planos e com a face irregular"""
    q = v * g.uniform(.6, 1.25, 3) * g.uniform(.84, 1.10, (len(v), 1))
    for d in un_(g.normal(0, 1, (6, 3))): q = q - np.outer(np.clip(q @ d - g.uniform(.45, .75), 0, None), d)
    return q
def un_(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def sv_(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
if __name__ == "__main__":
    cv2.setNumThreads(1); s = Filme(sys.argv[1]); s.cl_ = {}; modo = sys.argv[2]
    if modo == "quadro": t = float(sys.argv[3]); Image.fromarray(s.texto(s.quadro(t), t)).save(sys.argv[4], quality=93)
    elif modo == "folha":
        ts = [float(x) for x in sys.argv[4].split(",")]; o = Image.new("RGB", (216 * 7, 384 * math.ceil(len(ts) / 7)))
        for i, t in enumerate(ts): o.paste(Image.fromarray(s.texto(s.quadro(t), t)).resize((216, 384), 3), (216 * (i % 7), 384 * (i // 7)))
        o.save(sys.argv[3], quality=88)
    else:
        a, b, out = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "11", "-threads", "1", out], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(s.texto(s.quadro(i / FPS), i / FPS).tobytes())
        p.stdin.close(); assert p.wait() == 0
