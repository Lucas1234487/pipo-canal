"""CONFRONTO: dois bichos de gravura entram pelos lados, se chocam, e um vira o jogo. Tela de luta desenhada por nós (divisa rasgada que anda com a força)."""
import json, math, os, random
import cairo, cv2, numpy as np
from estampa2 import Estampa2, ELIPSE
from estampa import AQUI, W, H, TINTA_FPS, cl, sm, sma, saida, mola, curva, tinge, malha, imprime, fundo_px, reticula
CREME = (250, 240, 214); TINTA = (8, 12, 22); AMA = (255, 208, 0)

class Bicho:
    """gravura deformável: malha na coordenada da obra -> pose (ponto fixo, escala, ângulo) -> tela"""
    def __init__(s, nome, n=30):
        J = s.J = json.load(open(f"{AQUI}/figuras/{nome}.json", encoding="utf-8")); i = cv2.imread(f"{AQUI}/figuras/{nome}.png"); s.k = J["k"]; s.o = J["origem"]
        s.nv = [i]; [s.nv.append(cv2.resize(s.nv[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)) for _ in range(2)]
        w, h = i.shape[1] / s.k, i.shape[0] / s.k; gx, gy = np.meshgrid(np.linspace(s.o[0], s.o[0] + w, n), np.linspace(s.o[1], s.o[1] + h, max(4, int(n * h / w)))); s.x, s.y = gx.ravel(), gy.ravel(); q = np.arange(gx.size).reshape(gx.shape); a, b, c, d = q[:-1, :-1].ravel(), q[:-1, 1:].ravel(), q[1:, :-1].ravel(), q[1:, 1:].ravel(); s.tri = np.vstack([np.c_[a, b, c], np.c_[b, d, c]])
    def ponto(s, x, y, p, dobra):
        x, y = dobra(np.asarray(x, float), np.asarray(y, float)); (lx, ly), (tx, ty), e, g = p; c, z = math.cos(math.radians(g)) * e, math.sin(math.radians(g)) * e; dx, dy = x - lx, y - ly; return tx + dx * c - dy * z, ty + dx * z + dy * c
    def desenha(s, p, dobra):
        sx, sy = s.ponto(s.x, s.y, p, dobra); r = p[2] / s.k; n = 2 if r < .3 else 1 if r < .62 else 0; f = s.k / 2 ** n; mx = np.full((H, W), -10, np.float32); my = mx.copy()
        malha(np.clip(sx, -1e5, 1e5), np.clip(sy, -1e5, 1e5), (s.x - s.o[0]) * f, (s.y - s.o[1]) * f, s.tri, mx, my); return cv2.remap(s.nv[n], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)

def mistura(t, ch):
    """chaves [(t, (lx,ly), (tx,ty), esc, ang, jeito)] -> pose; mantém o ponto fixo da chave de chegada"""
    v = curva(t, [(c[0], (*c[1], *c[2], c[3], c[4]), *(c[5:] or ("s",))) for c in ch]).tolist(); return (v[0], v[1]), (v[2], v[3]), v[4], v[5]

class Confronto(Estampa2):
    def __init__(s, cfg):
        super().__init__(cfg); s.ba, s.lu, s.bi = Bicho("cachalote"), Bicho("lula", 22), Bicho("bico", 8); r = random.Random(3)
        s.bolhas = [dict(x=r.uniform(-40, W + 40), f=r.random(), v=r.choice([1, 2, 2, 3]), r=r.choice([7, 9, 12, 16, 24, 36]), a=r.uniform(8, 40), w=r.randint(2, 5), fr=r.random() < .25) for _ in range(46)]
        arco = lambda x0, y0, x1, y1, b, n, r0, r1: [(x0 + (x1 - x0) * k + b * math.sin(k * math.pi) * .3 + (13 if q % 2 else -13), y0 + (y1 - y0) * k + b * math.sin(k * math.pi) + (9 if q % 2 else -9), r0 + (r1 - r0) * k) for q in range(n) for k in [q / (n - 1)]]
        s.marcas = arco(1215, 700, 1442, 640, 62, 11, 19, 8) + arco(1250, 575, 1430, 610, 14, 6, 11, 7) + arco(720, 640, 1090, 590, 50, 9, 20, 9)   # em fileira, como o rastro de um braço

    # ---------- poses
    def poses(s, t):
        a = s.at; C, L, P, B, S, X, V = a["cacha"], a["lula"], a["pele"], a["bico"], a["silencio"], a["explode"], a["volta"]; m = (830, 730); cab = (700, 393); T = s.T; G = V - .02
        ba = [(0, m, (455, 760), .66, 9), (C - .15, m, (420, 800), .68, 11), (C - .14, m, (-900, 560), 1.15, 4), (C + .22, m, (520, 920), .98, 27, "o"), (L - .02, m, (560, 950), 1.02, 23), (L + .3, m, (500, 640), .80, 13, "o"), (P - .02, m, (530, 660), .82, 14),
              (P + .25, (1330, 690), (560, 880), 2.35, -4, "o"), (B - .05, (1330, 690), (610, 890), 2.6, -7), (B + .3, m, (590, 940), .98, -14, "o"), (S - .02, m, (580, 930), 1.04, -17), (S, (1168, 616), (560, 560), 3.4, -6), (X - .01, (1168, 616), (560, 575), 3.7, -8),
              (X, m, (60, 200), .95, 40), (X + .28, (1250, 800), (560, 900), 1.0, 34, "o"), (X + .95, (1250, 800), (590, 930), 1.02, 30), (X + 1.02, (1250, 850), (640, 900), 1.12, 6, "i"), (X + 1.35, (1250, 850), (690, 860), 1.05, -14, "o"), (G, (1250, 850), (730, 800), .98, -20), (V, m, (380, 740), .64, 7), (T, m, (455, 760), .66, 9)]
        lu = [(0, cab, (640, 1210), .66, -128), (C - .15, cab, (650, 1190), .67, -124), (C - .14, cab, (1500, 2300), .7, -130), (L - .06, cab, (1500, 2300), .9, -130), (L + .24, cab, (660, 1290), 1.0, -132, "o"), (P - .02, cab, (640, 1260), 1.03, -128), (P, cab, (1350, 2300), 1.3, -125), (P + .35, cab, (930, 1760), 1.35, -112, "o"), (B - .15, cab, (900, 1720), 1.4, -118), (B, cab, (1500, 2500), 1.3, -118), (S - .02, cab, (1500, 2500), 1., -130),
              (S, (678, 461), (560, 1290), 3.6, -160), (X - .01, (678, 461), (555, 1280), 3.9, -164), (X, cab, (1200, 2000), 1., -118), (X + .28, cab, (700, 1170), 1.0, -112, "o"), (X + .95, cab, (690, 1150), 1.0, -108), (X + 1.02, (420, 393), (700, 1000), .82, 60, "i"), (X + 1.35, (420, 393), (735, 905), .74, 72, "o"), (G, (420, 393), (775, 850), .68, 78), (V, cab, (670, 1230), .64, -132), (T, cab, (640, 1210), .66, -128)]
        return mistura(t, ba), mistura(t, lu)

    def dobra_ba(s, t, vig, boca):
        w = 2 * math.pi * round(s.T) / s.T; b = math.radians(boca)
        def f(x, y):
            k = np.clip((1230 - x) / 1080, 0, 1) ** 1.7; y = y + k * vig * np.sin(w * t - (1230 - x) * .0042); x = x + k * vig * .25 * np.cos(w * t - (1230 - x) * .0042)
            q = sma(1196, 1240, x) * sma(832, 862, y - (x - 1200) * .12); dx, dy = x - 1200, y - 862; return x + q * (dx * (math.cos(b) - 1) - dy * math.sin(b)), y + q * (dx * math.sin(b) + dy * (math.cos(b) - 1))
        return f

    def dobra_lu(s, t, forca):
        w = 2 * math.pi * round(1.5 * s.T) / s.T; p = .05 * math.sin(w * t) * forca
        def f(x, y):
            k = np.exp(-((x - 400) / 190) ** 2); y = 393 + (y - 393) * (1 + p * k); n = sma(240, 130, x) * np.abs(y - 393) / 100; return x + n * 16 * np.sin(w * t), y + n * np.sign(y - 393) * 14 * np.sin(w * t + 1)
        return f

    def bracos(s, a, p, dobra, t, abraco, solta, alcance=1.):
        """oito braços e dois tentáculos com ventosas, no traço da prancha. a = [meio-tom, traço, máscara]"""
        w = 2 * math.pi / s.T; tk = int(t * 15) / 15; e = p[2]; ordem = [0, 7, 1, 6, 8, 9, 2, 5, 3, 4]
        for i in ordem:
            ten = i > 7; j = (i - 8) * 5 + 1 if ten else i; by = 334 + 118 * j / 7; d0 = (j - 3.5) * (.17 if not ten else .3); n = 26 if not ten else 40; Lg = (640 + 60 * math.sin(i * 2.1)) * alcance if not ten else 1050 * alcance; ds = Lg / n; x, y, th = 722., by, d0 * .5; pts = []
            for q in range(n + 1):
                u = q / n; pts.append((x, y)); lado = -1 if j < 3.5 else 1
                th += (d0 * 1.6 + (.55 + .3 * solta) * math.sin(w * round(7 + i % 3) * tk + i * 1.7 + u * 4.2) * u + lado * (2.6 * u ** 3 * (1 + .4 * math.sin(i))) * (1 - abraco) - lado * abraco * 3.0 * u ** .8 * (1.15 if u > .25 else .4)) / n * (1 + u); x += math.cos(th) * ds; y += math.sin(th) * ds
            P = np.array(pts); sx, sy = s.lu.ponto(P[:, 0], P[:, 1], p, dobra); P = np.c_[sx, sy]; g = np.gradient(P, axis=0); g /= np.linalg.norm(g, axis=1)[:, None] + 1e-6; no = np.c_[-g[:, 1], g[:, 0]]; u = np.linspace(0, 1, n + 1)
            wd = (17 * (1 - u) ** .75 + 2.2) * e if not ten else (6.5 + 15 * np.exp(-((u - .9) / .06) ** 2) - 4 * (u > .97)) * e; I = lambda q: np.int32(np.clip(q, -3000, 5000) * 8)
            def tira(c, l0, l1, v):
                A, B = P + no * (wd * l0)[:, None], P + no * (wd * l1)[:, None]
                for k in range(n): cv2.fillConvexPoly(c, I(np.array([A[k], A[k + 1], B[k + 1], B[k]])), v, cv2.LINE_AA, 3)
            f = 1 + 3.2 / np.maximum(wd, 2); wo = wd; wd = wo * f; tira(a[2], -1, 1, 255); tira(a[1], -1, 1, 255); wd = wo; tira(a[1], -1, 1, 0); tira(a[0], -1, 1, 235); tira(a[0], .1, 1, 120)
            q = 1.; Lu = Lg * e
            while q < n - 1:
                k = int(q); fr = q - k; r = float(wo[k]) * (.40 if not ten else .42)
                if (not ten or u[k] > .82) and r > 1.6:
                    c = P[k] * (1 - fr) + P[k + 1] * fr
                    for l in ((-.46, .2) if r > 3 else (-.3,)): z = c + no[k] * wo[k] * l; o = (int(z[0]), int(z[1])); cv2.circle(a[1], o, max(2, int(r)), 255, -1, cv2.LINE_AA); cv2.circle(a[1], o, max(1, int(r * .62)), 0, -1, cv2.LINE_AA); cv2.circle(a[0], o, max(1, int(r * .62)), 255, -1); r > 5 and cv2.circle(a[1], o, max(1, int(r * .22)), 255, -1, cv2.LINE_AA)
                q += max(.35, 2.3 * r / (Lu / n))

    # ---------- desenho
    def bicho(s, im, tx, m, cores, resp, borda, corluz, forca=1.):
        rb = cv2.dilate(m, ELIPSE(borda)); tinge(im, cv2.dilate(rb, ELIPSE(4)), TINTA); tinge(im, rb, cores[0]); de = cv2.GaussianBlur(cv2.resize(m, (W // 4, H // 4)), (0, 0), 3.5); luz = np.clip((cv2.resize(255 - de, (W, H)).astype(np.float32) - 40) * 1.7 * forca, 0, 255).astype(np.uint8); imprime(im, tx, m, s.dots, cores[0], cores[1], cores[2], resp, luz, corluz)

    def lula(s, im, p, t, cores, resp, abraco=0., solta=0., alcance=1., corpo_na_frente=True, borda=7):
        db = s.dobra_lu(t, 1.); a = [np.zeros((H, W), np.uint8) for _ in range(3)]; s.bracos(a, p, db, t, abraco, solta, alcance); tx = s.lu.desenha(p, db); m = tx[..., 2]; sil = cv2.max(m, a[2])
        def pinta():
            rb = cv2.dilate(sil, ELIPSE(borda)); tinge(im, cv2.dilate(rb, ELIPSE(4)), TINTA); tinge(im, rb, cores[0]); tinge(im, a[2], cores[0]); tinge(im, np.where(s.dots < (225 - a[0].astype(np.int16)) * 1.5, a[2], 0).astype(np.uint8), cores[2]); tinge(im, a[1], cores[1]); s.bicho_corpo(im, tx, m, cores, resp)
        return sil, pinta, np.where((a[1] > 127) | ((tx[..., 0] < 100) & (m > 127)), 255, 0).astype(np.uint8)
    def bicho_corpo(s, im, tx, m, cores, resp): z = np.zeros((H, W), np.uint8); imprime(im, tx, m, s.dots, cores[0], cores[1], cores[2], resp, z, cores[2])

    def ventosas(s, im, p, dobra, n, t, t0):
        for i, (x, y, r) in enumerate(s.marcas[:n]):
            k = mola(t - t0 - i * s.batida / 4, 18, 7)
            if k <= .05: continue
            sx, sy = [float(v) for v in s.ba.ponto(x, y, p, dobra)]; R = r * p[2] * k; q = np.linspace(0, 6.283, 49)
            for f, c in ((1.26, TINTA), (1.1, CREME), (.72, TINTA), (.52, (92, 122, 132))):
                rr = R * f * (1 + (.10 * (np.arange(49) % 2) if f == 1.08 else 0)); m = np.int32(np.c_[sx + np.cos(q) * rr, sy + np.sin(q) * rr * .9] * 8); z = [max(0, int(sx - R * 1.6)), min(W, int(sx + R * 1.6)), max(0, int(sy - R * 1.6)), min(H, int(sy + R * 1.6))]
                if z[1] - z[0] < 3 or z[3] - z[2] < 3: break
                u = np.zeros((z[3] - z[2], z[1] - z[0]), np.uint8); cv2.fillPoly(u, [m - np.int32([z[0] * 8, z[2] * 8])], 255, cv2.LINE_AA, 3); tinge(im[z[2]:z[3], z[0]:z[1]], u, c)

    def bolha(s, im, frente, t, forca, cor):
        m = np.zeros((H, W), np.uint8)
        for b in s.bolhas:
            if b["fr"] != frente: continue
            y = H + 60 - ((b["f"] + b["v"] * t / s.T) % 1) * (H + 120); x = b["x"] + b["a"] * math.sin(2 * math.pi * b["w"] * t / s.T + b["f"] * 9); r = b["r"] * (1 + .3 * forca); c = (int(x), int(y)); cv2.circle(m, c, int(r), 255, 3 if r < 20 else 5, cv2.LINE_AA); r > 8 and cv2.ellipse(m, c, (int(r * .6),) * 2, 0, 190, 250, 255, 3, cv2.LINE_AA)
        tinge(im, m, cor)

    def nuvem(s, im, cx, cy, raio, seed, cor=TINTA, n=26):
        """nuvem de tinta da lula, em gomos com borda de retícula"""
        if raio < 10: return
        r = random.Random(seed); m, q = np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8)
        for _ in range(n): an, d = r.uniform(0, 6.283), raio * r.random() ** .5; R = raio * r.uniform(.28, .5); c = (int(cx + math.cos(an) * d), int(cy + math.sin(an) * d)); cv2.circle(m, c, int(R), 255, -1, cv2.LINE_AA); cv2.circle(q, c, int(R * 1.13), 255, -1, cv2.LINE_AA)
        tinge(im, np.where(s.dots_f < 120, q, 0).astype(np.uint8), cor); tinge(im, m, cor)

    def pipo_mergulho(s, im, x, y, esc, t, e, pal, pose, forca=0., gira=0., suja=0., luz=1.):
        """a Pipo na bolha dela, de celular na mão, tentando filmar"""
        cx, cy, R = x, y - 235 * esc, 335 * esc; f = np.zeros((H, W), np.uint8); cv2.circle(f, (int(cx), int(cy)), int(R), 255, -1, cv2.LINE_AA); tinge(im, (f * .55).astype(np.uint8), pal["raio"]); s.pipo2(im, x, y + 40 * esc, esc, t, e, pal, pose, forca, laje=False, luz=luz)
        m = np.zeros((H, W), np.uint8); c = (int(cx), int(cy)); cv2.circle(m, c, int(R), 255, 13, cv2.LINE_AA); tinge(im, m, TINTA); m[:] = 0; cv2.circle(m, c, int(R), 255, 6, cv2.LINE_AA); cv2.ellipse(m, c, (int(R * .8),) * 2, gira, 200, 245, 255, 8, cv2.LINE_AA); tinge(im, m, CREME)
        if suja > 0:
            r = random.Random(4); m[:] = 0   # respingo irregular, com pontas e escorridos, mais em cima do celular
            for bx, by, br in ((.03, .30, .27), (-.42, .02, .11), (.40, -.02, .13), (-.30, .52, .10), (.16, -.38, .09), (.48, .46, .08), (-.10, -.10, .06)):
                q = br * R * (.35 + .65 * suja); o = (cx + bx * R, cy + by * R); n = 22; pt = [(o[0] + math.cos(k / n * 6.283) * q * (r.uniform(1.15, 1.6) if k % 3 == 0 else r.uniform(.7, .95)), o[1] + math.sin(k / n * 6.283) * q * (r.uniform(1.1, 1.5) if k % 3 == 0 else r.uniform(.7, .95))) for k in range(n)]
                cv2.fillPoly(m, [np.int32(np.array(pt) * 16)], 255, cv2.LINE_AA, 4); cv2.line(m, (int(o[0]), int(o[1])), (int(o[0]), int(o[1] + q * 2.3)), 255, max(3, int(q / 4)), cv2.LINE_AA)
            tinge(im, cv2.min(m, f), TINTA)

    def quadro(s, i):
        t = i / s.c["fps"]; a = s.at; C, LU, P, B, S, X, V = a["cacha"], a["lula"], a["pele"], a["bico"], a["silencio"], a["explode"], a["volta"]; ato = [q for q in s.c["atos"] if q["t"] <= t + 1e-6][-1]; nome = ato["nome"]; pal = s.pal[ato["paleta"]]
        bat = 0. if S <= t < X else math.exp(-((t / s.batida) % 1) * 5); g, zz, tr = s.golpe_cam(t); u = t * 13; q = int(u); u -= q; r0, r1 = random.Random(q), random.Random(q + 1); tr = 0. if S <= t < X else (2 + tr) * min(1., (s.T - t) / .3)
        dx, dy = [(r0.uniform(-1, 1) * (1 - u) + r1.uniform(-1, 1) * u) * tr for _ in range(2)]; e = {"ato": ato, "bat": bat, "cam": (1., 0, 0, dx, dy), "pulo": 0. if S <= t < X else 1.1}; pw = float(curva(t, [(0, .9), (C, 1.), (C + .2, 1.8, "o"), (LU, 1.4), (LU + .2, 1.5, "o"), (P, 1.3), (S - .1, 2.6), (S, 0.), (X, 2.), (X + .3, 4., "o"), (V, 2.5), (V + .5, .9), (s.T, .9)])); e["pw"] = pw
        im = np.zeros((H, W, 3), np.uint8); rot = (int(t * 12) / 12 * 14 / s.T) % 1.; fundo_px(im, s.ang, s.dist, s.dots_f, pal["tecido"], pal["raio"], 22. if nome == "explode" else 14., rot, 0, 330. - 90 * bat, .2 if nome != "silencio" else 0.)
        ant = {"cacha": "abismo", "pele": "baleia", "bico": "pele"}.get(nome); dt = t - ato["t"]
        if ant and dt < .35:
            p0 = s.pal[ant]; R = 1800 * (dt / .35) ** 1.2; o = im.copy(); fundo_px(o, s.ang, s.dist, s.dots_f, p0["tecido"], p0["raio"], 14., rot, 0, 330., .2); d = s.dist + (cv2.resize(s.nz, (W, H)) - .5) * 420; im = np.where((d < R)[..., None], im, o); tinge(im, ((d >= R) & (d < R + 34)).astype(np.uint8) * 255, TINTA)
        pb, pl = s.poses(t); pb = (pb[0], (pb[1][0] + dx, pb[1][1] + dy), pb[2], pb[3]); pl = (pl[0], (pl[1][0] - dx, pl[1][1] - dy), pl[2], pl[3])
        boca = float(curva(t, [(0, -20), (C - .1, -20), (C + .25, 12, "o"), (LU, 0), (P, -12), (B, -8), (S - .1, 6), (S, -20), (X, 8), (X + .28, 16, "o"), (X + .9, 18), (X + 1.02, -20, "i"), (V, -17), (s.T, -20)])); db = s.dobra_ba(t, 26 if nome not in ("pele", "silencio") else 6, boca); resp = 1.1 + .5 * bat
        if ato.get("antes") and dt < 1.: ato = dict(ato, palavra=ato["antes"])
        elif ato.get("antes"): dt -= 1.
        e["ato"] = ato
        cb, cl_ = (pal["papel"], TINTA, pal.get("spot_b", pal["spot"])), (pal["papel"], TINTA, pal.get("spot_l", pal["spot"])); w = ato["palavra"]; y = ato.get("y", 300) + dy * .4
        split = nome in ("lula", "silencio") or (nome == "explode" and t < X + .3)
        if split:   # divisa rasgada: anda com quem está empurrando
            br = s.pal["fogo"] if nome != "silencio" else s.pal["breu2"]; k = saida((t - LU) / .3) if nome == "lula" else 1.; emp = (60 * math.sin(t * 5.2) * bat + 40 * math.sin(t * 9)) * (nome == "lula"); r = random.Random(int(t * 8)); xs = np.linspace(-60, W + 60, 24); ys = [(1160 - .30 * x + emp + (r.uniform(-26, 26) + (34 if j % 2 else -34)) * (nome != "silencio") + (1 - k) * 1100) for j, x in enumerate(xs)]; pol = np.int32(np.r_[np.c_[xs, ys], [[W + 60, H + 900], [-60, H + 900]]]); mk = np.zeros((H, W), np.uint8); cv2.fillPoly(mk, [pol], 255, cv2.LINE_AA)
            o = np.zeros_like(im); fundo_px(o, s.ang, s.dist, s.dots_f, br["tecido"], br["raio"], 14., (1 - rot) % 1, 0, 330. - 90 * bat, .2 if nome != "silencio" else 0.); im = np.where(mk[..., None] > 127, o, im)
        # palavra: contorno atrás, letra cheia depois da aura
        lt = []
        if w:
            en = dt if ato["t"] and nome != "volta" else 9.; m = s.tela_letras(w, t, e, y, en, None, .3); lt.append((m, y, pal["palavra"])); s.eco_letras(im, m, pal["eco"], 4, 54 + 60 * bat, y)
            if ato.get("palavra2"): y2 = ato["y2"]; m = s.tela_letras(ato["palavra2"], t, e, y2, en, None, .3); lt.append((m, y2, CREME))
        tx = s.ba.desenha(pb, db); mb = tx[..., 2]; visto_l = nome in ("nadar", "lula", "pele", "explode", "volta"); sl = np.zeros((H, W), np.uint8)
        morde = nome == "explode" and t >= X + 1.0
        if visto_l: sl, pinta_l, trl = s.lula(im, pl, t, cl_, resp, float(curva(t, [(0, 0), (X, 0), (X + .35, 1., "o"), (X + .95, 1.15), (X + 1.1, 0, "o"), (s.T, 0)])), 1. if morde else .3, .9)
        if nome == "silencio":   # só os dois olhos, um em cada metade
            sl = s.lu.desenha(pl, s.dobra_lu(t, 0)); mk2 = mk; sb = np.where(mk2 > 127, 0, mb).astype(np.uint8); imprime(im, tx, sb, s.dots, pal["papel"], TINTA, pal["spot"], 1.1, np.zeros((H, W), np.uint8), CREME); q = np.where(mk2 > 127, sl[..., 2], 0).astype(np.uint8); imprime(im, sl, q, s.dots, (66, 40, 44), TINTA, (40, 24, 30), 1.1, np.zeros((H, W), np.uint8), CREME)
            ln = np.zeros((H, W), np.uint8); cv2.polylines(ln, [pol[:24]], False, 255, 9, cv2.LINE_AA); tinge(im, ln, (120, 112, 104)); ab = 1 + .25 * sm(S, X, t)
            for (px, py), f, cor, pl_ in ((s.ba.ponto(1168, 616, pb, db), 34, AMA, False), (s.lu.ponto(677, 461, pl, s.dobra_lu(t, 0)), 62, (255, 96, 40), True)):
                c = (int(px), int(py)); 
                for k, co in ((1.25, TINTA), (1., cor), (.55, TINTA)): z = np.zeros((H, W), np.uint8); cv2.ellipse(z, c, (int(f * k * ab), int(f * k * ab * (.62 if not pl_ else .95))), 0, 0, 360, 255, -1, cv2.LINE_AA); tinge(im, z, co)
                z = np.zeros((H, W), np.uint8); cv2.circle(z, (c[0] + int(f * .3), c[1] - int(f * .3)), int(f * .16), 255, -1, cv2.LINE_AA); tinge(im, z, CREME)
            s.pipo_cena(im, t, e, pal, X); return s.fecha(im, t, e, pal)
        todos = cv2.max(mb, sl); trb = np.where((tx[..., 0] < 100) & (mb > 127), 255, 0).astype(np.uint8); ea = dict(e, pw=pw)
        if nome != "pele":
            s.aura(im, todos, t, ea, pal); k = .07 + .05 * bat + .01 * pw; ec = [(pal["aura"][1], pal["aura"][0]), (pal["spot"], TINTA), (TINTA, pal["aura"][1])]; c = pb[1]
            for j in range(3 if nome in ("cacha", "explode") else 2, 0, -1): f, tt = ec[j - 1]; s.fantasma(im, mb, trb, 1 + k * j, c[0], c[1], -60 * k * j * 3, -40 * k * j * 3, f, tt, TINTA)
            if visto_l and nome != "volta":
                for j in range(2, 0, -1): f, tt = [((255, 190, 0), (222, 40, 18)), ((222, 40, 18), TINTA)][j - 1]; s.fantasma(im, sl, trl, 1 + k * j, pl[1][0], pl[1][1], 40 * k * j * 3, 40 * k * j * 3, f, tt, TINTA)
            s.aneis(im, todos, t, pal["papel"], 60 + 60 * pw, 44)
        for m, yy, cor in lt: s.cheia_letras(im, m, cor, yy, pal)
        s.bolha(im, False, t, bat, pal["papel"])
        if split and nome == "lula": ln = np.zeros((H, W), np.uint8); cv2.polylines(ln, [pol[:24]], False, 255, int(30 + 16 * bat), cv2.LINE_AA); tinge(im, ln, TINTA); ln[:] = 0; cv2.polylines(ln, [pol[:24]], False, 255, int(12 + 14 * bat), cv2.LINE_AA); tinge(im, ln, CREME)
        bz = 7 if pb[2] < 1.5 else 12
        if visto_l and morde: pinta_l()   # ela na boca dele: corpo atrás da mandíbula, braços soltos
        s.bicho(im, tx, mb, cb, resp, bz, pal["aura"][1])
        s.ventosas(im, pb, db, 26 if t >= P and nome != "volta" else 0, t, P + .3)
        if nome == "bico": s.raio_x(im, t, pb, db, pal, dt, bat)
        if visto_l and not morde: pinta_l()
        if nome == "explode":
            d = t - X - 1.0
            if 0 < d < 1.6: s.nuvem(im, 930 + 60 * d, 1420 + 90 * d, 260 * saida(d / .5) * (1 - sm(.5, 1.4, d)), 7, n=16)
        q = i - round(X * s.c["fps"]); im = s.ondas(im, t); s.bolha(im, True, t, bat, pal["papel"]); s.pipo_cena(im, t, e, pal, X)
        if q in (0, 1): im = s.impacto(im, todos, q)
        im = s.gira(im, 0. if S <= t < X else g, zz); d = t - V   # a tinta cobre tudo uma vez e abre na cena do começo
        if -.2 < d < .36: s.nuvem(im, 640, 1040, 1500 * (saida((d + .2) / .2) if d < 0 else 1 - sm(.0, .36, d)), 12, n=60)
        return s.fecha(im, t, e, pal, (230, 224, 210) if q in (0, 1) else None)

    def raio_x(s, im, t, p, db, pal, dt, bat):
        """janela no estômago com os bicos girando"""
        cx, cy = [float(v) for v in s.ba.ponto(790, 745, p, db)]; R = 330 * mola(dt - .12, 14, 6) * (1 + .05 * bat)
        if R < 5: return
        c = (int(cx), int(cy)); z = np.zeros((H, W), np.uint8)
        for k, co in ((26, TINTA), (14, CREME), (0, TINTA)): z[:] = 0; cv2.circle(z, c, int(R + k), 255, -1, cv2.LINE_AA); tinge(im, z, co)
        jan = z.copy(); an = np.zeros((H, W), np.uint8)
        for k in range(1, 5): cv2.circle(an, c, int(R * ((k / 4 + t * .5) % 1)), 255, 3, cv2.LINE_AA)
        tinge(im, cv2.min(an, jan), pal["spot"]); r = random.Random(2)
        for k in range(7):
            b0 = dt - .3 - k * s.batida / 2
            if b0 < 0: continue
            an_ = r.uniform(0, 6.28); d = R * (.62 if k else 0.); q = ((350, 350), (cx + math.cos(k * 1.047 + t * .5) * d, cy + math.sin(k * 1.047 + t * .5) * d - 60 * math.exp(-b0 * 6)), (.44 if k == 0 else .27) * mola(b0, 16, 6) * R / 300, math.degrees(an_) + 40 * math.sin(t * 1.5 + k)); tx = s.bi.desenha(q, lambda x, y: (x, y)); m = cv2.min(tx[..., 2], jan); tinge(im, cv2.min(cv2.dilate(m, ELIPSE(4)), jan), AMA); s.bicho_corpo(im, tx, m, (CREME, TINTA, (255, 150, 0)), 1.2)

    def pipo_cena(s, im, t, e, pal, X):
        """ela quer ser a primeira a filmar a luta; na hora H, leva tinta na lente"""
        a = s.at; C, L, P, B, S, V = a["cacha"], a["lula"], a["pele"], a["bico"], a["silencio"], a["volta"]; x, y, esc = curva(t, [(0, (890, 770, .35)), (C - .1, (890, 770, .35)), (C + .3, (190, 1400, .40), "o"), (L, (195, 1390, .40)), (L + .3, (910, 1030, .36), "o"), (P, (910, 1020, .36)), (P + .3, (190, 1420, .40), "o"), (B, (190, 1420, .40)), (B + .25, (890, 1420, .40), "o"), (S, (880, 1430, .40)), (X, (880, 1430, .40)), (X + .4, (200, 1390, .40), "o"), (V - .1, (205, 1380, .40)), (V, (890, 770, .35)), (s.T, (890, 770, .35))]).tolist(); y += 10 * math.sin(2 * math.pi * t / 2)
        f, suja, luz = 0., 0., 1.; p = {"segura": "celular", "olhar": "celular", "boca": "reta"}
        if C <= t < L: p.update(olhar="cima", boca="o"); f = .35
        elif L <= t < P: p.update(olhar="esq", boca="sorriso")
        elif P <= t < S: p.update(olhar="celular" if int(t * 1.5) % 2 else "camera", boca="sorriso")
        elif S <= t < X: p.update(olhar="celular", boca="o"); f = .8; luz = .8
        elif X <= t < X + 1.05: p.update(olhar="dir", boca="o"); f = 1.
        elif X + 1.05 <= t < V: suja = 1. - .5 * sm(X + 1.8, V, t); p = {"boca": "triste", "olhar": "baixo", "segura": "celular"}; f = 0.
        elif t >= V: p = {"boca": "triste", "olhar": "camera", "_arts": {"l": (150, -60), "r": (150, -60)}} if t < V + 1.2 else {"segura": "celular", "olhar": "celular", "boca": "reta"}
        s.pipo_mergulho(im, x, y, esc, t, e, pal, p, f, 30 * math.sin(t * 2), suja, luz)
