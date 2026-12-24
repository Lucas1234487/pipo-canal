"""GRAVIDADE x PRESSÃO, no espaço. O Sol é imagem real (NASA/SDO, AIA 304 e 171, 3/10/2024, um dia inteiro em 24 s).
As duas entidades são corpos 3D nossos, com músculos fundidos e luz do Sol calculada por pixel. Trabalha em luz (float) e só no fim vira cor."""
import json, math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, os.path.join(AQUI, "..", "estilo_estampa")]
import cairo, cv2, numpy as np
from numba import njit
from PIL import Image, ImageDraw
from estampa import cl, sm, saida, mola, curva, ruido, fonte, PIPO
from corpo import Tronco, ik, V3
W, H, w2, h2 = 1080, 1920, 540, 960; DADOS = os.environ.get("SOL_DADOS", "/tmp/sol"); cv2.setNumThreads(1)

@njit(cache=True, fastmath=True)
def solido(P, w, h, k):
    """cápsulas com união suave: z e normal por pixel"""
    Z = np.full((h, w), -1e9, np.float32); NX = np.zeros((h, w), np.float32); NY = np.zeros((h, w), np.float32); NZ = np.zeros((h, w), np.float32)
    for i in range(P.shape[0]):
        x0, y0, z0, r0, x1, y1, z1, r1, bu = P[i, :9]; kk = k * min(1., P[i, 9]); R = max(r0, r1) + max(bu, 0.) + 1; dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy + 1e-6
        for y in range(max(0, int(min(y0, y1) - R)), min(h - 1, int(max(y0, y1) + R) + 1) + 1):
            for x in range(max(0, int(min(x0, x1) - R)), min(w - 1, int(max(x0, x1) + R) + 1) + 1):
                px, py = x - x0, y - y0; s = (px * dx + py * dy) / L2; s = 0. if s < 0 else 1. if s > 1 else s; qx, qy = px - dx * s, py - dy * s; r = r0 + (r1 - r0) * s + bu * math.sin(math.pi * s); d2 = qx * qx + qy * qy
                if r <= .2 or d2 >= r * r: continue
                hh = math.sqrt(r * r - d2); z = z0 + (z1 - z0) * s + hh; nx, ny, nz = qx / r, qy / r, hh / r; o = Z[y, x]
                if o < -1e8: Z[y, x] = z; NX[y, x] = nx; NY[y, x] = ny; NZ[y, x] = nz; continue
                f = .5 + .5 * (z - o) / kk; f = 0. if f < 0 else 1. if f > 1 else f
                Z[y, x] = o * (1 - f) + z * f + kk * f * (1 - f); NX[y, x] = NX[y, x] * (1 - f) + nx * f; NY[y, x] = NY[y, x] * (1 - f) + ny * f; NZ[y, x] = NZ[y, x] * (1 - f) + nz * f
    return Z, NX, NY, NZ

def busto(q, giro, mandibula=0., olhar=0.):
    """tronco e cabeça de estátua"""
    c = q.cap; c((-48, 20, 0), (48, 20, 0), 98, 98); c((0, -50, 0), (0, -190, 0), 86, 70); c((0, 92, -4), (0, 160, 6), 44, 40)
    for l in (-1, 1):
        c((l * 34, 44, 26), (l * 104, 66, 12), 62, 50, 2); c((l * 98, 5, -14), (l * 62, -120, 0), 50, 28, 8); c((l * 22, 122, -8), (l * 118, 92, 0), 40, 38); c((l * 10, 104, 40), (l * 104, 104, 28), 13, 12)
        for i, b in enumerate((-46, -92, -138)): c((l * 22, b, 42 - i * 6), (l * 40, b - 4, 30 - i * 6), 28, 25)
    h = Tronco(q.p(0, 196, 20), q.S, 0, 0); i = math.radians(giro[1]); g = math.radians(giro[0]); h.r = V3(math.cos(g) * math.cos(i), math.cos(g) * math.sin(i), -math.sin(g)); h.u = V3(math.sin(i), -math.cos(i), 0) * math.cos(math.radians(giro[2])) + V3(math.sin(g) * math.cos(i), math.sin(g) * math.sin(i), math.cos(g)) * math.sin(math.radians(giro[2])); h.f = np.cross(h.u, h.r); h.f *= np.sign(h.f @ V3(math.sin(g), 0, math.cos(g))); c = h.cap
    c((0, 44, -14), (0, 40, 2), 66, 62); c((0, 0, 4), (0, -34, 16), 54, 34); c((-24, -40 - 6 * mandibula, 34), (24, -40 - 6 * mandibula, 34), 20, 20); c((-8, -52 - 8 * mandibula, 34), (8, -52 - 8 * mandibula, 34), 17, 17)
    for l in (-1, 1): c((l * 40, -6, 26), (l * 24, -16, 36), 17, 15); c((l * 46, 27, 38), (l * 9, 23, 56), 11, 11); c((l * 62, 4, -6), (l * 62, 22, -10), 12, 12)
    c((0, 26, 56), (0, -4, 72), 8.5, 11.5); c((-9, -6, 62), (9, -6, 62), 8.5, 8.5); c((-17, -25 , 52), (17, -25, 52), 6.5, 6.5); c((-14, -33 - 9 * mandibula, 50), (14, -33 - 9 * mandibula, 50), 7, 7)
    for j in range(len(h.P)): h.P[j].append(.62)
    return h

def membro(q, lado, pulso, alvo, dobra, aperta=0., S=None):
    """braço com mão aberta: palma voltada para o alvo, dedos com três falanges. aperta 0..1 fecha os dedos como quem espreme"""
    S = q.S; o = q.p(lado * 132, 68, 0); pulso, alvo = V3(*pulso), V3(*alvo); e, m = ik(o, pulso, 172 * S, 168 * S, dobra); c = lambda A, B, *a: q.cap(A, B, *a, mundo=True); fr = q.f * S
    c(o, o + (e - o) * .14, 62, 52); c(o, e, 40, 33, 4); c(o + (e - o) * .28 + fr * 14, o + (e - o) * .75 + fr * 12, 33, 25, 11); c(e, m, 39, 25, 10); n0 = len(q.P)
    f = alvo - m; f /= np.linalg.norm(f) + 1e-6; b = (m - e); b /= np.linalg.norm(b) + 1e-6; up = b * .55 + V3(0, 0, .35) + V3(-f[1], f[0], 0) * lado * -.25; up -= f * (up @ f) * .75; up /= np.linalg.norm(up); lat = np.cross(up, f); lat /= np.linalg.norm(lat); K = S * 1.28   # up = dedos, f = para onde a palma olha
    p0, p1 = m + up * 12 * K, m + up * 58 * K
    for t in (-1, -.35, .35, 1): c(p0 + lat * t * 15 * K, p1 + lat * t * 27 * K, 21, 19)
    for i, (t, L, r) in enumerate(((-1.12, .82, 11), (-.38, .98, 12.5), (.36, 1.05, 12.5), (1.08, .95, 12))):
        a = p1 + lat * t * 27 * K + up * 10 * K; d = up + lat * t * .22 * (1 - .5 * aperta); d /= np.linalg.norm(d)
        for j, l in enumerate((36, 27, 21)):
            an = .16 + .50 * aperta + .08 * i % .1; d = d * math.cos(an) + f * math.sin(an); d /= np.linalg.norm(d); z = a + d * l * L * K; c(a, z, r * (1.2 - .1 * j), r * (1.1 - .1 * j)); a = z
    s = 1 if (lat @ V3(-lado, 0, 0)) > 0 else -1; a = m + up * 16 * K + lat * s * 24 * K; d = lat * s * .8 + up * .55 + f * .25
    for j, l in enumerate((34, 28, 22)): d = d + f * (.18 + .35 * aperta) - lat * s * .22 * j * aperta; d /= np.linalg.norm(d); z = a + d * l * K; c(a, z, 16 - 2 * j, 14 - 2 * j); a = z
    return m + up * 40 * K + f * 24 * K

def leva(a, mx, my, *k, **q): return cv2.remap(a, np.asarray(mx, np.float32), np.asarray(my, np.float32), *k, **q)

class Estelar:
    def __init__(s, cfg):
        s.c = cfg; s.T = cfg["dur"]; s.at = {a["nome"]: a["t"] for a in cfg["atos"]}; s.batida = 60 / cfg["bpm"]; rng = np.random.default_rng(cfg["semente"]); s.a3, s.a1 = np.load(DADOS + "/0304.npy", mmap_mode="r"), np.load(DADOS + "/0171.npy", mmap_mode="r")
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
        s.cl_ = {}; f = "/tmp/batalha_sol/timing.json"
        if os.path.exists(f):
            L = []
            for x, l in zip(cfg["voz"]["falas"], json.load(open(f))["lines"]):
                w = l["words"]; k = 0; dd = x["t"] - l["start"]
                for b in x["blocos"]: n = len(b.split()); L.append(dict(txt=b, a=w[k][1] + dd - .05, b=w[min(len(w), k + n) - 1][1] + w[min(len(w), k + n) - 1][2] + dd + .25)); k += n
            for a, b in zip(L, L[1:]): a["b"] = min(a["b"], b["a"]) if b["a"] - a["b"] < .2 else a["b"]
            cfg["legendas"] = L

    # ---------- quem está vencendo: raio e brilho do Sol
    def estado(s, t):
        K = s.c["estado"]; v = lambda n: float(curva(t, [tuple(k) for k in K[n]])); return {n: v(n) for n in K}

    def camera(s, t): return curva(t, [tuple(k) for k in s.c["camera"]]).tolist()   # zoom, x, y do centro

    def ceu(s, t, z, dx=None, dy=None):
        o = np.zeros((h2, w2, 3), np.float32); tq = math.sin(2 * math.pi * t / s.T)
        for i, q in enumerate((s.neb, *s.ceus)):
            p = (.06, .10, .22, .42)[i]; k = 1 + (z - 1) * p; mx = 380 + (s.xx - 270) / k + 12 * tq * p * 4; my = 600 + (s.yy - 480) / k + 8 * tq * p * 4
            if dx is not None: mx = mx + dx; my = my + dy
            o += leva(q, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        return o

    # ---------- o Sol de verdade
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

    # ---------- entidades
    def entidade(s, quem, t, E, cam):
        z, fx, fy = cam; sx, sy = s.sol_xy; g = quem == "g"; o = 2 * math.pi * t / s.T
        ox, oy, di, e1, e2 = curva(t, [tuple(k) for k in s.c["pose_" + quem]]).tolist(); R = E["R"]; tr = 5 * max(0, e1 + e2 - 1.4) * math.sin(t * 47); vai = lambda A, B, k: V3(*A) * (1 - k) + V3(*B) * k
        if g:   # recolhe junto ao peito, abre a mão e desce com o corpo todo
            C = V3(195 + ox + 6 * math.sin(o * 3) + tr, 545 + oy + 8 * math.sin(o * 4), -60); q = Tronco(C, 1.16, 12 + di, 30 + di * .5); h = busto(q, (44, 14 + di * 1.25, -16 - di * .4)); nb = len(q.P); a = vai(C + V3(215, -10, 170), (sx + 34, sy - R - 146, 120), e1); b = vai(C + V3(-70, 250, 190), (sx - R - 108, sy + 74, 150), e2); m1 = membro(q, 1, a, (sx, sy, 20), (.6, -.8, .1), .10 + .55 * cl(e1)); m2 = membro(q, -1, b, (sx, sy, 20), (-1, .5, .2), .10 + .55 * cl(e2))
        else:   # empurrada, firma embaixo e estoura para cima com as duas mãos
            C = V3(855 + ox + 6 * math.sin(o * 3 + 2) + tr, 1500 + oy + .7 * (R - 212) + 8 * math.sin(o * 4 + 1), -60); q = Tronco(C, 1.16, -12 - di, -30 - di * .5); h = busto(q, (-44, -14 - di * 1.25, 16 + di * .4), cl(di / 18)); nb = len(q.P); a = vai(C + V3(100, -235, 170), (sx + R + 128, sy - 70, 120), e1); b = vai(C + V3(-235, -130, 190), (sx - 62, sy + R + 172, 150), e2); m1 = membro(q, 1, a, (sx, sy, 20), (1, .4, .1), .45 - .35 * cl(e1)); m2 = membro(q, -1, b, (sx, sy, 20), (-.5, .9, .2), .45 - .35 * cl(e2))
        P = [p[:9] + [30.] for p in q.P] + [p[:9] + [p[13]] for p in h.P]; P = np.array(P, float); 
        for i in (0, 4): pz = 1 + np.clip(P[:, i + 2], -300, 400) / 1800; P[:, i] = (540 + z * (P[:, i] - fx)) / 2; P[:, i + 1] = (900 + z * (P[:, i + 1] - fy)) / 2; P[:, i + 2] *= z / 2; P[:, i + 3] *= z * pz / 2
        P[:, 8] *= z / 2; Z, NX, NY, NZ = solido(P, w2, h2, 15. * z); m = (Z > -1e8).astype(np.float32); pm = cv2.GaussianBlur(m, (0, 0), 1.7 * z) + 1e-4; NX, NY, NZ = [cv2.GaussianBlur(v, (0, 0), 1.7 * z) / pm for v in (NX, NY, NZ)]; n = np.sqrt(NX ** 2 + NY ** 2 + NZ ** 2) + 1e-6; al = cv2.GaussianBlur(m, (0, 0), .8); c0 = ((540 + z * (q.C[0] - fx)) / 2, (900 + z * (q.C[1] - fy)) / 2); bx = ((s.xx - c0[0]) * q.u[0] + (s.yy - c0[1]) * q.u[1]) * 2 / z / q.S; nv, _ = s.fluxo(t, 0, 14 if g else -20, 1.6); some = np.clip((bx + 150 + 250 * (nv - .5)) / 230, 0, 1); bz = solido(P[nb:len(q.P)], w2, h2, 15. * z)[0] > -1e8; some = np.maximum(some, cv2.GaussianBlur(bz.astype(np.float32), (0, 0), 1.)); m = m * (some > .55); al = al * some; pr = lambda v: (540 + z * (v[0] - fx), 900 + z * (v[1] - fy)); ol = [pr(h.p(l * 27, 13, 62)) for l in (-1, 1)]; return dict(Z=Z, N=(NX / n, NY / n, NZ / n), m=m, al=al, maos=(pr(m1), pr(m2)), olhos=ol, C=pr(q.C), S=q.S * z, ext=(cl(e1 * 1.3 - .35, 0, 1.1), cl(e2 * 1.3 - .35, 0, 1.1)))

    def fluxo(s, t, vx, vy, esc=1.):
        a = leva(s.nz, (s.xx * 1.1 * esc + vx * t) % 512, (s.yy * 1.1 * esc + vy * t) % 512, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); b = leva(s.nz2, (s.xx * 1.3 * esc + 1.7 * vx * t + 90 * a) % 512, (s.yy * 1.3 * esc + 1.7 * vy * t + 60 * a) % 512, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); return a, b

    def ilumina(s, D, E, z):
        """luz vinda do Sol, com queda pela distância, e contorno"""
        sx, sy = s.sol_tela; Zq = np.where(D["m"] > 0, D["Z"], 0); lx, ly, lz = sx / 2 - s.xx, sy / 2 - s.yy, 70 * z - Zq * .8; d = np.sqrt(lx * lx + ly * ly + lz * lz) + 1; nx, ny, nz = D["N"]; dif = np.clip((nx * lx + ny * ly + nz * lz) / d, 0, 1); at = E["br"] / (1 + (d / (230 * z)) ** 2); hz = lz / d + 1; hn = np.sqrt((lx / d) ** 2 + (ly / d) ** 2 + hz * hz) + 1e-6; esp = np.clip((nx * lx / d + ny * ly / d + nz * hz) / hn, 0, 1) ** 38; den = cv2.distanceTransform((D["al"] > .5).astype(np.uint8), cv2.DIST_L2, 5); fres = (1 - np.clip(nz, 0, 1)) ** 2.2 * np.exp(-den / (13 * z)) * 1.25; return dif * at, esp * at, fres, d

    def quadro_luz(s, t):
        E = s.estado(t); cam = s.camera(t); z, fx, fy = cam; s.sol_xy = (540., 960.); s.sol_tela = (540 + z * (540 - fx), 900 + z * (960 - fy)); pz = E["pres"]
        ent = pz > .01 and z > .34; dx = dy = None
        if ent:
            G, P = s.entidade("g", t, E, cam), s.entidade("p", t, E, cam)
            # lente: o espaço curva em volta da Gravidade
            b = cv2.GaussianBlur(cv2.resize(G["m"], (135, 240)), (0, 0), 13); gx, gy = cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(b, cv2.CV_32F, 0, 1, ksize=3); k = 900 * pz * (1 + .5 * E["fg"]); dx, dy = cv2.resize(gx, (w2, h2)) * k, cv2.resize(gy, (w2, h2)) * k
        im = s.ceu(t, z, dx, dy) * (.95 if ent else 1.) * E["ceu"]
        if ent:
            # aura fria da Gravidade: poeira e luz caindo para dentro dela; aura da Pressão: plasma soprando para fora
            for D, g in ((G, True), (P, False)):
                m = cv2.resize(D["m"], (270, 480), interpolation=cv2.INTER_AREA); dist = cv2.distanceTransform((m < .5).astype(np.uint8), cv2.DIST_L2, 5) * 4 / z; dist = np.minimum(dist, 3000.); dist = cv2.resize(cv2.GaussianBlur(dist, (0, 0), 2), (w2, h2)); f = E["fg"] if g else E["fp"]; a, b = s.fluxo(t, 0 if g else 9, -26 if g else 74, .8); fio = np.clip(1 - np.abs(b - .5) * 9, 0, 1) ** 2
                q = np.exp(-dist / (70 + 90 * f)) * (.25 + 1.1 * a ** 1.5 + .8 * fio * a) * (.35 + .75 * f) * pz * E["vida"]; c = np.float32([.16, .34, 1.]) if g else np.float32([1.25, .42, .08]); im += q[..., None] * c * 1.15 + (np.exp(-dist / 13) * (.5 + .8 * f) * pz * E["vida"])[..., None] * (np.float32([.45, .75, 1.5]) if g else np.float32([1.6, .85, .3])) * .7
            # corpo da Gravidade: vazio com estrelas dentro, contorno de luz torcida
            dif, esp, fr, d = s.ilumina(G, E, z); nx, ny, nz = G["N"]; a, b = s.fluxo(t, 6, -14, 1.); dentro = leva(s.ceus[1] + s.ceus[2] * 1.5 + s.neb * 1.6, np.clip(380 + (s.xx - 270) * .7 - nx * 90, 2, 756), np.clip(600 + (s.yy - 480) * .7 - ny * 90, 2, 1196), cv2.INTER_LINEAR); veia = np.clip(1 - np.abs(b - .5) * 16, 0, 1) ** 2.2
            c = np.float32([.012, .018, .045]) + dentro * .55 + (dif ** 1.25)[..., None] * np.float32([1.0, .62, .36]) * .62 + esp[..., None] * np.float32([1., .85, .7]) * .9 + (fr * (.55 + .7 * E["fg"]))[..., None] * np.float32([.30, .58, 1.35]) + (veia * (.10 + .5 * E["fg"]) * (.3 + a))[..., None] * np.float32([.25, .5, 1.3]) * .7; al = (G["al"] * pz)[..., None]; im = im * (1 - al) + c * al * (.04 + .96 * E["vida"])
            # corpo da Pressão: plasma, com a pele do Sol real
            dif, esp, fr, d = s.ilumina(P, E, z); nx, ny, nz = P["N"]; a, b = s.fluxo(t, 10, 46, 1.2); i = int(t * 2.9) % len(s.a3); pele = leva(np.asarray(s.a3[i]), 512 + (s.xx - P["C"][0] / 2) / z * 1.35 + nx * 46 + 26 * (a - .5), 512 + (s.yy - P["C"][1] / 2) / z * 1.35 + ny * 46 + 26 * (b - .5), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)[..., ::-1].astype(np.float32) / 255; L = pele.max(2); veia = np.clip(1 - np.abs(b - .5) * 14, 0, 1) ** 2
            f = E["fp"]; vol = .22 + .78 * np.clip(-.35 * nx - .45 * ny + .75 * nz, 0, 1); c = (L ** 1.5 * vol)[..., None] * np.float32([1.15, .36, .07]) * (.62 + .9 * f) + (np.clip(L - .55, 0, 1) * vol)[..., None] * np.float32([1.6, 1.0, .4]) * (.8 + f) + (dif ** 1.2)[..., None] * np.float32([1.1, .74, .40]) * .75 + esp[..., None] * np.float32([1., .9, .7]) + (fr * (.7 + .8 * f))[..., None] * np.float32([1.5, .62, .16]) + (veia * (.12 + .6 * f) * vol)[..., None] * np.float32([1.5, .9, .35]); al = (P["al"] * pz)[..., None]; im = im * (1 - al) + c * al * E["vida"]
            for D, c in ((G, (.55, .85, 1.7)), (P, (1.9, 1.35, .7))):   # olhos
                for ox, oy in D["olhos"]: r2 = ((s.xx - ox / 2) / 1.9) ** 2 + (s.yy - oy / 2) ** 2; r_ = 4.0 * D["S"]; im += ((np.exp(-r2 / r_ ** 2) * 2.2 + .35 * np.exp(-r2 / (5 * r_) ** 2)) * pz)[..., None] * np.float32(c)
        im = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC); np.clip(im, 0, None, im)
        s.sol(im, t, *s.sol_tela, E["R"] * z, E["br"], E["qu"])
        if E["fus"] > .01: s.fusao(im, t, E, z)
        if ent: s.poderes(im, t, E, G, P, z)
        if E["terra"] > .01: s.fim(im, t, E, z)
        return im, E, cam

    def fusao(s, im, t, E, z):
        """o centro do Sol aberto como numa janela: núcleos correm, batem, se fundem e soltam luz"""
        k = E["fus"]; sx, sy = s.sol_tela; R = E["R"] * z * .80; n = int(R) + 2; x0, y0 = int(sx) - n, int(sy) - n; Y, X = np.mgrid[-n:n, -n:n].astype(np.float32); d = np.hypot(X, Y) / R; r = im[y0:y0 + 2 * n, x0:x0 + 2 * n]; jan = np.clip((1 - d) * 5, 0, 1) * k; a = leva(s.nz2, X * .9 + 256 + 60 * t, Y * .9 + 256 - 40 * t, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); fundo = (np.exp(-(d / .75) ** 2) * (.18 + .30 * a))[..., None] * np.float32([1.3, .62, .2]) + (np.exp(-(d / .28) ** 2) * .22)[..., None] * np.float32([1.3, 1.1, .8]); r[:] = r * (1 - jan[..., None] * .86) + fundo * jan[..., None]; L = np.zeros_like(r)
        for i in range(11):
            f = (t * .8 + i / 11) % 1; q = random.Random(i * 13 + int(t * .8 + i / 11)); an, rr = q.uniform(0, 6.28), .72 * math.sqrt(q.random()); cx, cy = math.cos(an) * rr * R, math.sin(an) * rr * R; b = q.uniform(0, 6.28); ab = (1 - min(1, f / .55)) ** 1.4 * R * .55; e = R * .055
            for l, c in ((-1, (1.5, .55, .25)), (1, (1.5, .55, .25))):
                g = l * ab; w = b + f * 3; px, py = cx + math.cos(w) * (g + l * e * .75), cy + math.sin(w) * (g + l * e * .75); m = np.hypot(X - px, Y - py) / e; h = np.sqrt(np.clip(1 - m * m, 0, 1)); L += ((h * .9 + np.exp(-m * m * .55) * .35) * min(1, f * 6, (1 - f) * 5))[..., None] * np.float32(c)
            if f > .55: u = (f - .55) / .45; m = np.hypot(X - cx, Y - cy) / R; L += ((np.exp(-(m / .07) ** 2) * (1 - u) * 1.5 + np.exp(-((m - .42 * u) / .018) ** 2) * (1 - u) * 1.1))[..., None] * np.float32([1.3, 1.15, .85])
        r += L * jan[..., None]

    def poderes(s, im, t, E, G, P, z):
        """as auras saem das palmas e se encontram na superfície do Sol"""
        a2 = np.zeros((h2, w2, 3), np.float32); sx, sy = s.sol_tela; R = E["R"] * z
        for D, f, c0, c1, g in ((G, E["fg"], (.22, .45, 1.5), (.8, 1.05, 1.7), True), (P, E["fp"], (1.6, .5, .08), (1.8, 1.25, .6), False)):
            f0 = f
            if f < .03: continue
            l0, l1 = np.zeros((h2, w2), np.uint8), np.zeros((h2, w2), np.uint8)
            for k, (mx, my) in enumerate(D["maos"]):
                f = f0 * D["ext"][k]
                if f < .04: continue
                ux, uy = sx - mx, sy - my; L = math.hypot(ux, uy) + 1e-6; ux, uy = ux / L, uy / L; ch = max(20., L - R * .97)
                for i, (a, b, c, v) in enumerate(s.part[k * 90:k * 90 + 90]):   # fios que torcem e abrem no contato
                    fase = (a + t * (1.1 * v)) % 1; pts = []
                    for u in np.linspace(max(0, fase - .30), min(1, fase + .02), 9): w = c * (16 + 96 * u ** 1.7) * z * (.5 + .7 * f) + 9 * z * math.sin(u * 9 + a * 40 + t * 8) * u; e = ch * u - (R * .22 * (u ** 6) * (c * c)) * -1; pts.append(((mx + ux * e - uy * w) / 2 * 8, (my + uy * e + ux * w) / 2 * 8))
                    cv2.polylines(l0 if i % 3 else l1, [np.int32(pts)], False, int(min(255, 235 * f * (.4 + .6 * b))), max(1, int((1 + 1.4 * b) * z + .5)), cv2.LINE_AA, 3)
                q = ((mx / 2, my / 2)); r2 = (s.xx - q[0]) ** 2 + (s.yy - q[1]) ** 2; a2 += (np.exp(-r2 / (20 * z) ** 2) * .7 * f + np.exp(-r2 / (70 * z) ** 2) * .16 * f)[..., None] * np.float32(c1)
            for l, c, k in ((l0, c0, 1.), (l1, c1, 1.1)): l = l.astype(np.float32) / 255; a2 += (l * k * .85 + cv2.GaussianBlur(l, (0, 0), 5) * .42 + cv2.GaussianBlur(l, (0, 0), 16) * .30)[..., None] * np.float32(c)
        # casca de choque em volta do Sol: azul espremendo, laranja empurrando
        d = np.hypot(s.xx - sx / 2, s.yy - sy / 2) / (R / 2); a, b = s.fluxo(t, 20, 30, 1.4)
        if E["choque"] > .01:   # as duas auras batem uma na outra sobre o Sol
            k = E["choque"]; v = ((s.xx - sx / 2) * .62 + (s.yy - sy / 2) * .78) / (R / 2); p = (-(s.xx - sx / 2) * .78 + (s.yy - sy / 2) * .62) / (R / 2); g1, g2 = s.fluxo(t, 60, 40, 1.8); lin = v - .55 * (g1 - .5) - .10 * math.sin(t * 23); env = np.exp(-(p / 2.3) ** 2); a2 += ((np.exp(-(lin / .035) ** 2) * 1.5 + np.exp(-(lin / .16) ** 2) * .30) * env * k)[..., None] * np.float32([1.2, 1.1, 1.25]); fil = np.clip(1 - np.abs(g2 - .5) * 12, 0, 1) ** 2 * env * np.exp(-np.abs(lin) * 1.3) * k; a2 += (fil * (lin < 0))[..., None] * np.float32([.3, .6, 1.8]) * 1.1 + (fil * (lin >= 0))[..., None] * np.float32([1.8, .7, .15]) * 1.1
        for f, c, sg in ((E["fg"], (.3, .6, 1.7), -1), (E["fp"], (1.8, .7, .15), 1)):
            for k in range(3): u = (t / s.batida * .5 + k / 3) % 1; r = 1.05 + .62 * (1 - u if sg < 0 else u); a2 += (np.exp(-((d - r - .10 * (a - .5)) / .028) ** 2) * f * math.sin(math.pi * u) * (.35 + b) * .9)[..., None] * np.float32(c)
        corpo = np.maximum(G["al"], P["al"]); a2 *= (1 - .62 * corpo * np.clip(np.minimum(*[np.hypot(s.xx - m[0] / 2, s.yy - m[1] / 2) for m in P["maos"]]) / (70 * z) - .6, 0, 1))[..., None]
        a2 *= (1 - .45 * np.clip((1. - d) * 6, 0, 1))[..., None]; im += cv2.resize(a2, (W, H), interpolation=cv2.INTER_LINEAR)

    def fim(s, im, t, E, z):
        """a Terra pequena, iluminada pelo Sol, e a mesma luta em outras estrelas"""
        k = E["terra"]; sx, sy = s.sol_tela
        for x, y, r, f in s.longe:
            if math.hypot(x - sx, y - sy) < 260 : continue
            n = int(r * 9); x0, y0 = int(x) - n, int(y) - n
            if x0 < 0 or y0 < 0 or x0 + 2 * n >= W or y0 + 2 * n >= H: continue
            Y, X = np.mgrid[-n:n, -n:n].astype(np.float32); d = np.hypot(X, Y); p = 1 + .10 * math.sin(2 * math.pi * (round(9 + 4 * f) * t / s.T + f)); g = np.exp(-(d / (r * .55 * p)) ** 2) * 2.4 + np.exp(-d / (r * 1.1)) * .5; an = np.arctan2(Y, X); la = np.cos(an - 2.4) ; u = (t * .5 + f) % 1; az = np.exp(-((d - r * (3.6 - 1.8 * u)) / (r * .28)) ** 2) * np.clip(la, 0, 1) * math.sin(math.pi * u); lr = np.exp(-((d - r * (1.6 + 1.8 * u)) / (r * .28)) ** 2) * np.clip(-la, 0, 1) * math.sin(math.pi * u); im[y0:y0 + 2 * n, x0:x0 + 2 * n] += (g[..., None] * np.float32([(1.2, 1, .75), (.9, 1, 1.25), (1.3, .75, .4)][int(f * 3)]) + az[..., None] * np.float32([.3, .6, 1.6]) + lr[..., None] * np.float32([1.6, .6, .15])) * k
        x, y, R = 760., 1290., 118.; X, Y = s.XX[int(y - 220):int(y + 220), int(x - 220):int(x + 220)] - x, s.YY[int(y - 220):int(y + 220), int(x - 220):int(x + 220)] - y; d = np.hypot(X, Y) / R; tx = leva(s.terra, s.tc[0] + X / R * s.tc[2] * .985, s.tc[1] + Y / R * s.tc[2] * .985, cv2.INTER_LINEAR); nz = np.sqrt(np.clip(1 - d * d, 0, 1)); l = V3(sx - x, sy - y, 210); l /= np.linalg.norm(l); lam = np.clip((X * l[0] + Y * l[1]) / R + nz * l[2] + .06, 0, 1); m = np.clip((1 - d) * R * .7, 0, 1); atm = np.exp(-np.clip(d - 1, 0, 9) * 16) * np.clip((X * l[0] + Y * l[1]) / R / np.maximum(d, .2) + .35, 0, 1); r = im[int(y - 220):int(y + 220), int(x - 220):int(x + 220)]; r[:] = r * (1 - (m * k)[..., None]) + (tx * (lam * 1.7)[..., None] + ((1 - nz) ** 3 * lam)[..., None] * np.float32([.4, .8, 1.6])) * (m * k)[..., None] + (atm * (1 - m) * .8 * k)[..., None] * np.float32([.3, .6, 1.4])

    # ---------- filme: brilho que vaza, contraste, grão
    def revela(s, im, i):
        p = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); p = np.clip(p - .55, 0, 6); g = cv2.GaussianBlur(p, (0, 0), 3) * .28 + cv2.GaussianBlur(p, (0, 0), 11) * .20 + cv2.GaussianBlur(p, (0, 0), 34) * .20; im = im + cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR); m_ = im.max(2, keepdims=True) + 1e-5; im = im * ((m_ * (1 + m_ * .10) / (1 + m_ * .72)) / m_) * .8 + .2 * im * (1 + im * .10) / (1 + im * .62); im = np.clip(im, 0, 1) ** .86; vi = 1 - .30 * (((s.XX - 540) / 760) ** 2 + ((s.YY - 940) / 1250) ** 2); im *= vi[..., None]
        r = np.random.default_rng(i % 24); gr = cv2.resize(r.normal(0, 1, (h2, w2)).astype(np.float32), (W, H)) * .011; return (np.clip(im + gr[..., None], 0, 1) * 255).astype(np.uint8)

    def legenda(s, im, t):
        for g in s.c.get("legendas", []):
            if g["a"] <= t < g["b"]:
                if g["txt"] not in s.cl_:
                    f = fonte("Archivo.ttf", 60, [700, 100]); q = Image.new("L", (W, 120)); ImageDraw.Draw(q).text((540, 60), g["txt"], font=f, fill=255, anchor="mm"); q = np.array(q); s.cl_[g["txt"]] = q, cv2.GaussianBlur(cv2.dilate(q, np.ones((9, 9), np.uint8)), (0, 0), 7)
                q, so = s.cl_[g["txt"]]; k = min(1, (t - g["a"]) / .08); r = im[1560:1680].astype(np.float32); r *= 1 - (so / 255. * .8 * k)[..., None]; r += (q / 255. * k)[..., None] * (np.float32([250, 244, 232]) - r); im[1560:1680] = r.astype(np.uint8)

    def pipo(s, im, t, E):
        """astronauta: flutua presa num cabinho, com a luz do Sol batendo no capacete"""
        x, y, e = curva(t, [tuple(k) for k in s.c["pipo"]]).tolist(); o = 2 * math.pi * t / s.T; y += 14 * math.sin(o * 5); S = 420; sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(sf); c.translate(S / 2, S / 2); c.rotate(math.radians(9 * math.sin(o * 3) + E["fg"] * -8 + E["fp"] * 10)); c.scale(e, e); fo = max(E["fg"], E["fp"]); tr = 5 * math.sin(t * 40) * (fo > .7)
        st = {"_t": t, "olhar": "esq" if s.sol_tela[0] < x else "dir", "boca": "o" if fo > .55 or E["ceu"] < .4 else "sorriso", "palpebra": 0., "_arts": {"l": (60 + 40 * fo + tr, -20), "r": (60 + 40 * fo - tr, -20)}}; PIPO._m_pipo_espiga(c, st, t, 7)
        c.new_path(); c.arc(0, -10, 250, 0, 6.2832); g = cairo.RadialGradient(-90, -110, 20, 0, 0, 260); g.add_color_stop_rgba(0, 1, 1, 1, .30); g.add_color_stop_rgba(.5, .6, .8, 1, .05); g.add_color_stop_rgba(1, .7, .88, 1, .34); c.set_source(g); c.fill(); c.set_line_width(13); c.arc(0, -10, 250, 0, 6.2832); c.set_source_rgba(.86, .92, 1, .9); c.stroke(); c.set_line_width(16); c.set_line_cap(1); c.arc(0, -10, 205, 3.5, 4.4); c.set_source_rgba(1, 1, 1, .8); c.stroke()
        b = np.frombuffer(sf.get_data(), np.uint8).reshape(S, S, 4).astype(np.float32) / 255; x0, y0 = int(x - S / 2), int(y - S / 2); xa, xb, ya, yb = max(0, x0), min(W, x0 + S), max(0, y0), min(H, y0 + S); b = b[ya - y0:yb - y0, xa - x0:xb - x0]; al = b[..., 3:]; ux, uy = s.sol_tela[0] - x, s.sol_tela[1] - y; n = math.hypot(ux, uy) + 1; ux, uy = ux / n, uy / n; X, Y = (s.XX[ya:yb, xa:xb] - x) / (250 * e), (s.YY[ya:yb, xa:xb] - y) / (250 * e)
        d = np.hypot(X, Y); nz = np.sqrt(np.clip(1.05 - d * d, 0, 1)); lam = np.clip((X * ux + Y * uy) * .85 + nz * .42, 0, 1); fo = min(1.15, .15 + .85 * E["br"]) * (.35 + .65 * E["vida"]); fr = .10 + .9 * max(0., .5 - .5 * (ux * .2 - uy)); luz = (lam ** 1.1 * 1.55 * fo)[..., None] * np.float32([1.12, .92, .70]) + np.float32([.07, .10, .20]) * (.3 + .7 * E["vida"]); r = im[ya:yb, xa:xb]; r[:] = r * (1 - al * .97) + (b[..., 2::-1] ** 1.7) * luz
        aro = np.exp(-((d - 1.) / .035) ** 2) * np.clip((X * ux + Y * uy) / np.maximum(d, .1), 0, 1) ** 1.5; vaza = np.exp(-np.abs(d - 1.) / .10) * np.clip((X * ux + Y * uy) / np.maximum(d, .1), 0, 1) ** 3; r += ((aro * 1.9 + vaza * .35) * fo)[..., None] * np.float32([1.3, .85, .45])

    def quadro(s, i):
        t = i / s.c["fps"]; L, E, cam = s.quadro_luz(t); s.pipo(L, t, E); im = s.revela(L * E["exp"], i); s.legenda(im, t)
        if not hasattr(s, "_ass"): q = Image.new("L", (W, 40)); ImageDraw.Draw(q).text((56, 8), s.c["assinatura"], font=fonte("IBMPlexMono-Medium.ttf", 20), fill=150); s._ass = np.array(q)
        r = im[1836:1876].astype(np.float32); r += (s._ass / 255.)[..., None] * (235 - r); im[1836:1876] = r.astype(np.uint8); return im
