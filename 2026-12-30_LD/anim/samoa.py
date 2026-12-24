"""Samoa, 29 a 31/12/2011: cena cinematográfica. Três monumentos de pedra no mar (QUI 29, SEX 30, SÁB 31), a linha da data como lâmina de luz.
0 s a lâmina corta a sexta-feira (clímax); 2,9 s as ilhas com as luzes acesas; 7,3 s a linha separa sexta de sábado; 15 s ela bate e a sexta resiste;
20 s a linha anda; 25,2 s escuro; 26,2 s o corte e a queda; 30,7 s quinta e sábado se encontram. A paisagem é ilustração, não o mapa."""
from base import *
FR = 1.0   # escala do mundo: x, y (altura), z (distância); mar em y = 0
rng = np.random.default_rng(5); ES = [(rng.uniform(-1, 1), rng.uniform(0, 1) ** 1.3, rng.uniform(.3, 1), rng.uniform(0, 6)) for _ in range(420)]
OND = np.stack([cv2.resize(ruido(512, 10, rng, 5), (1024, 1024)) for _ in range(2)])
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
CAM = [(0, (0, 150, -900, .0)), (1.2, (0, 170, -1050, 0)), (2.85, (30, 200, -1250, 0)), (2.9, (-60, 130, -1700, 0)), (7.2, (60, 190, -1400, 0)), (7.3, (-260, 170, -1250, 0)), (12.0, (330, 170, -1200, 0)), (15.0, (260, 170, -1250, 0)), (15.3, (120, 90, -820, 0)), (19.9, (60, 100, -900, 0)), (20.0, (170, 180, -1300, 0)), (25.1, (40, 160, -980, 0)), (25.2, (0, 130, -900, 0)), (26.15, (0, 130, -800, 0)), (26.3, (0, 150, -950, 0), "o"), (30.6, (0, 200, -1250, 0)), (30.7, (0, 200, -1350, 0)), (32.3, (0, 170, -1050, 0)), (37.4, (0, 230, -1550, 0))]
def lam_x(t):
    """posição da lâmina da data"""
    return float(curva(t, [(0, 240), (.32, 0, "i"), (1.0, -260, "o"), (2.85, -330), (2.86, 330), (7.3, 330), (15.4, 330), (15.62, 150, "i"), (15.9, 235, "o"), (17.2, 250), (17.45, 140, "i"), (17.8, 225, "o"), (18.7, 240), (18.9, 132, "i"), (19.3, 215, "o"), (20.0, 300), (23.0, 235), (24.6, 175), (25.2, 160), (26.15, 170), (26.24, 0, "i"), (26.6, -330, "o"), (37.4, -520)]))
GOLPES = [(.32, 1.2), (15.62, .6), (17.45, .7), (18.9, .9), (26.24, 1.5), (32.1, 1.2)]
def pedra(txt1, txt2):
    """face do monumento: basalto gravado com o dia"""
    w, h = 460, 900; r = np.random.default_rng(len(txt1) + ord(txt1[0])); g = (ruido(512, 6, r, 6) - .5); g = cv2.resize(g, (w, h)); b = 92 + 90 * g + r.normal(0, 7, (h, w)); 
    for y in (0, 225, 450, 675): b[y:y + 5] *= .45; b[y + 5:y + 9] *= 1.35
    im = np.dstack([b * .92, b * .98, b * 1.08]); m = np.zeros((h, w), np.uint8)
    for t, y, al in ((txt1, 70, 190), (txt2, 300, 400)): q = texto_px(t, al, 380); m[y:y + al, 40:420] = q
    d = cv2.GaussianBlur(m, (0, 0), 2).astype(np.float32); rel = np.roll(d, (5, 5), (0, 1)) - np.roll(d, (-5, -5), (0, 1)); im = im * (1 - .55 * m[..., None] / 255.) + rel[..., None] * .35; return np.clip(im, 0, 255).astype(np.uint8), m
PED = {k: pedra(*k) for k in (("QUI", "29"), ("SEX", "30"), ("SÁB", "31"))}
CORTE = 0.62   # inclinação do corte na sexta

class Cena:
    T = 37.4
    def cam(s, t):
        x, y, z, _ = curva(t, CAM); tr = 1.5 * math.sin(t * .9); f = sum(26 * g * math.exp(-(t - h) * 6) for h, g in GOLPES if 0 <= t - h < 1.2); jx, jy = treme(t, 0 if 25.2 < t < 26.2 else f); return x + tr, y + tr * .6, z * (.86 if VERT else .74), jx, jy
    def pj(s, x, y, z, c):
        F = 1050. if VERT else 960.; d = max(40., z - c[2]); return W / 2 + F * (x - c[0]) / d + c[3], s.hz + F * (c[1] - y) / d + c[4], F / d
    def quad(s, im, spr, P, luz, alfa=1., corta=None):
        h, w = spr.shape[:2]; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(P)); x0, y0 = np.floor(np.min(P, 0)).astype(int); x1, y1 = np.ceil(np.max(P, 0)).astype(int); x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if x1 - x0 < 2 or y1 - y0 < 2: return
        if corta is not None: y0, y1 = (max(y0, int(corta)), y1) if alfa < 1 else (y0, min(y1, int(corta)))
        if y1 - y0 < 2: return
        M = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1.]]) @ M; q = cv2.warpPerspective(spr, M, (x1 - x0, y1 - y0), flags=cv2.INTER_AREA); a = q[..., 3:].astype(np.float32) / 255 * alfa; v = im[y0:y1, x0:x1]; v[:] = v * (1 - a) + np.clip(q[..., :3] * np.asarray(luz, np.float32), 0, 255) * a
    def bloco(s, im, k, x, c, luz, dy=0., brasa=0., gira=0., metade=0, esp=False):
        """monumento em pé no mar. metade: -1 = parte de baixo, 1 = parte de cima do corte"""
        face, m = PED[k]; h, w = m.shape; ck = (k, metade)
        if not hasattr(s, "_f"): s._f = {}
        if ck not in s._f:
            A = np.full((h, w), 255, np.uint8)
            if metade: yy, xx = np.mgrid[0:h, 0:w]; lin = 470 + (xx - w / 2) * CORTE + 7 * np.sin(xx * .07); A = np.where((yy < lin) == (metade > 0), 255, 0).astype(np.uint8)
            s._f[ck] = A
        A = s._f[ck]; g = face.astype(np.float32); f = np.array([255, 190, 90] if k[0] != "SÁB" else [140, 220, 255], np.float32) if k[0] != "QUI" else np.array([190, 170, 255], np.float32); g = g * (1 - brasa * m[..., None] / 255.) + f * brasa * (m[..., None] / 255.)
        spr = np.dstack([np.clip(g, 0, 255).astype(np.uint8), A]); lx, ly = 118., 460.; ang = math.radians(gira); piv = (0, 230)
        def cto(px, py, pz=0):
            q = py - piv[1]; X = px * math.cos(ang) - q * math.sin(ang); Y = px * math.sin(ang) + q * math.cos(ang) + piv[1]; return x + X, (Y + dy) * (-1 if esp else 1), pz
        P = [s.pj(*cto(a, b, -45), c)[:2] for a, b in ((-lx, ly), (lx, ly), (lx, 0), (-lx, 0))]; F = [s.pj(*cto(a, b, 45), c)[:2] for a, b in ((-lx, ly), (lx, ly), (lx, 0), (-lx, 0))]
        if not metade and not esp:   # laterais e topo
            la = (1, 2) if c[0] > x else (0, 3); poli(im, [P[la[0]], F[la[0]], F[la[1]], P[la[1]]], tuple(int(v) for v in np.clip(np.array((26, 29, 36)) * np.mean(luz), 0, 255)))
        s.quad(im, spr, P, luz, .34 if esp else 1., s.pj(x, 0, -45, c)[1]); return P
    def brilho(s, im, m, cor, r, g=1.):
        q = cv2.GaussianBlur(cv2.resize(m, (W // 8, H // 8), interpolation=cv2.INTER_AREA), (0, 0), r / 8); q = cv2.resize(q, (W, H)).astype(np.float32)[..., None] / 255 * g; im[:] = np.clip(im + q * np.asarray(cor, np.float32), 0, 255).astype(np.uint8)
    def quadro(s, t):
        t = min(t, s.T); breu = 25.2 <= t < 26.2; abre = t < 2.88; c = s.cam(t); s.hz = H * (.60 if VERT else .64) + .10 * (c[1] - 170); lx = lam_x(t); im = np.zeros((H, W, 3), np.uint8); hz = s.hz + c[4]
        aurora = sm(31.5, 36, t); no = np.array([6, 10, 24.]); az = np.array([20, 44, 84.]); v = np.clip(_yy[:, :1] / hz, 0, 1); ceu = no * (1 - v ** 2)[..., None] + (az * (1 - aurora) + np.array([236, 130, 70]) * aurora) * (v ** 3)[..., None]
        if breu: ceu = ceu * .25
        im[:] = np.clip(np.repeat(ceu, W, 1), 0, 255); k = .25 if breu else 1 - .8 * aurora
        for x, y, b, f in ES:
            X, Y = int(W / 2 + x * W * .6 - c[0] * .12), int(y * hz * .92); q = b * k * (.7 + .3 * math.sin(t * 2 + f)); 0 <= X < W - 1 and 0 <= Y < H - 1 and cv2.circle(im, (X, Y), 1 if b < .8 else 2, tuple(int(255 * q * w + 10) for w in (.85, .93, 1)), -1, cv2.LINE_AA)
        # nuvens baixas
        nu = cv2.resize(np.roll(OND[0], int(t * 5), 1)[300:560, 100:700], (W, int(hz * .5))); y0 = int(hz) - nu.shape[0]; a = np.clip((nu - .52) * 2.4, 0, .75)[..., None] * np.linspace(0, 1, nu.shape[0])[:, None, None]; im[y0:y0 + nu.shape[0]] = im[y0:y0 + nu.shape[0]] * (1 - a) + a * (np.array([30, 42, 66]) * (.3 if breu else 1) * (1 - aurora) + np.array([255, 170, 120]) * aurora)
        # mar em perspectiva
        n = H - int(hz) - 1; yy = np.arange(1, n + 1, dtype=np.float32); F = 1050. if VERT else 960.; Z = np.clip(F * max(30., c[1]) / yy, 0, 9000); X = (_xx[:n] - W / 2) / F * Z[:, None] + c[0]; Zz = np.repeat((Z + c[2])[:, None], W, 1)
        on = cv2.remap(OND[0], ((X * .9 + t * 46) % 1023).astype(np.float32), ((Zz * 1.5 - t * 70) % 1023).astype(np.float32), cv2.INTER_LINEAR); o2 = cv2.remap(OND[1], ((X * 2.1 - t * 60) % 1023).astype(np.float32), ((Zz * 3.2 + t * 40) % 1023).astype(np.float32), cv2.INTER_LINEAR); on = on * .6 + o2 * .4 - .5
        for h, g in GOLPES:   # onda do impacto
            d = t - h
            if 0 <= d < 2.2: R = 900 * d; q = np.hypot(X, Zz); on += .5 * g * np.exp(-((q - R) / 60) ** 2) * math.exp(-d * 1.4)
        fz = np.exp(-Z / 2600)[:, None]; base = np.array([8, 22, 40.]) * (.25 if breu else 1) * (1 - aurora) + np.array([120, 70, 60]) * aurora; mar = base[None, None] * (1 + 1.3 * on * fz)[..., None] + (np.clip(on - .10, 0, 1) * fz)[..., None] * (np.array([90, 130, 170]) * (.2 if breu else 1) * (1 - aurora) + np.array([420, 300, 190]) * aurora)
        # reflexo da lâmina e dos monumentos
        vis = not (abre and t < 0); lz = 0.
        forte = 0. if breu and t < 26.0 else 1.; mar += (np.exp(-np.abs(X - lx) / (26 + 26 * np.abs(on))) * fz * forte)[..., None] * np.array([120, 220, 255.]) * (1. + 1.2 * np.clip(on, 0, 1))[..., None]
        im[int(hz) + 1:int(hz) + 1 + n] = np.clip(mar, 0, 255).astype(np.uint8)[:H - int(hz) - 1]
        # ilhas: serra vulcânica com luzes das casas
        for j, (x0, w, h, z) in enumerate(((-620, 1300, 560, 1900), (900, 1000, 400, 2300))):
            p = [s.pj(x0 + w * (i / 40 - .5), h * (math.sin(math.pi * i / 40) ** .8) * (.75 + .35 * NZ[(i * 9 + j * 90) % 512, 40]), z, c)[:2] for i in range(41)]; poli(im, p, tuple(int(v) for v in (np.array([7, 12, 20]) * (1 - aurora) + np.array([44, 26, 36]) * aurora)) if not breu else (3, 4, 8)); r = random.Random(j)
            for i in range(90):
                X, Y, e = s.pj(x0 + w * r.uniform(-.44, .44), r.uniform(4, 90), z - 60, c); ap = 1. if not breu else .35; cv2.circle(im, (int(X), int(Y)), 2 if W > 1500 or i % 3 else 3, tuple(int(v * ap * (.75 + .25 * math.sin(t * 3 + i))) for v in (255, 204, 120)), -1, cv2.LINE_AA)
        # luz nos monumentos
        def luz(x):
            d = abs(x - lx); b = .55 + 1.5 * math.exp(-d / 150) * forte; a = np.array([b * .75, b * .98, b * 1.12]) * (1 - aurora) + np.array([1.9, 1.3, .95]) * aurora; return a * (.24 + .5 * math.exp(-abs(t - 26.2) * 6) if breu else 1.)
        cort = t >= 26.24 or (abre and t >= .32); d = t - (26.24 if t > 20 else .32); jun = sm(30.7, 32.1, t) ** 3; xs = {"QUI": -330 + 200 * jun, "SEX": 0, "SÁB": 330 - 200 * jun}; L = [("QUI", "29"), ("SÁB", "31"), ("SEX", "30")]
        for esp in (True, False):
            for kk in L:
                x = xs[kk[0]]; tre = sum(6 * g * math.exp(-(t - h) * 9) * math.sin((t - h) * 60) for h, g in GOLPES if 0 <= t - h < .8) if kk[0] == "SEX" else 0
                if kk[0] == "SEX":
                    if cort and d < 4.4:
                        cai = max(0, d - .35); s.bloco(im, kk, x, c, luz(x), -150 * cai ** 1.7, .9 * math.exp(-d * .8), 0, -1, esp); s.bloco(im, kk, x - 60 * d - 26 * d * d, c, luz(x), -40 * d - 120 * d ** 2.2, .9 * math.exp(-d * .8), 16 * d + 12 * d * d, 1, esp)
                    elif not cort: s.bloco(im, kk, x + tre, c, luz(x), 0, (.95 if t < 25.2 else .28 + .1 * math.sin(t * 9)) if t > 2.9 or abre else .9, tre * .15, 0, esp)
                else: s.bloco(im, kk, x, c, luz(x), 0, (.75 if kk[0] == "QUI" else .85) * (1 if not breu else .08), 0, 0, esp)
        # lâmina de luz: plano vertical que sai do mar
        if forte or True:
            a, b = s.pj(lx, 0, -60, c), s.pj(lx, 2600, -60, c); m = np.zeros((H, W), np.uint8); e = max(2, int(5 * a[2] * (1 + .3 * math.sin(t * 31)))); incl = -(H * CORTE * .0); cv2.line(m, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), 255, e, cv2.LINE_AA); q = .12 if breu else 1.; s.brilho(im, m, np.array([60, 190, 255]) * 2.6 * q, 46); s.brilho(im, m, np.array([90, 210, 255]) * 1.6 * q, 12); tinge(im, m if not breu else (m * .3).astype(np.uint8), (236, 252, 255))
            if 7.3 <= t < 15.2:   # de um lado é sexta, do outro já é sábado
                al = min(1, (t - 7.4) * 2, (15.2 - t) * 3)
                for txt, xx, cor, t0 in (("SAMOA", 0, (255, 204, 120), 9.0), ("NOVA ZELÂNDIA", 330 + 60, (150, 226, 255), 13.9)):
                    if t > t0: X, Y, e = s.pj(xx if xx == 0 else 330, 520 if xx == 0 else 590, 0, c); g = im.copy(); escreve(g, txt, X, Y, 46 if VERT else 42, cor, None, min(1, (t - t0) * 4), 0, 5, (6, 10, 20)); im = cv2.addWeighted(g, al, im, 1 - al, 0)
        # corte: fio de fogo na diagonal, lascas e espuma
        if cort and d < .5:
            p0, p1 = s.pj(-150, 230 + 92 + 60, -60, c), s.pj(150, 230 - 92 - 20, -60, c); m = np.zeros((H, W), np.uint8); k = saida(d / .12); cv2.line(m, (int(p1[0]), int(p1[1])), (int(p1[0] + (p0[0] - p1[0]) * k), int(p1[1] + (p0[1] - p1[1]) * k)), 255, max(2, int(9 * (1 - d / .5) * p0[2])), cv2.LINE_AA); s.brilho(im, m, np.array([255, 190, 90]) * 3 * (1 - d / .5), 30); tinge(im, m, (255, 250, 230))
        for n_, (h, g) in enumerate(GOLPES):
            q = t - h
            if 0 <= q < 1.8:
                r = random.Random(n_ * 5); X0 = 0 if h in (.32, 26.24, 32.1) else 118
                for i in range(int(90 * g)):
                    vx, vy, vz = r.uniform(-1, 1) * 420 * g, r.uniform(.1, 1) * 620 * g, r.uniform(-1, .5) * 260; y = 250 * r.random() + vy * q - 620 * q * q
                    if y > 0: X, Y, e = s.pj(X0 + vx * q, y, -60 + vz * q, c); cor = (255, 200, 120) if i % 3 else (190, 236, 255); f = 1 - q / 1.8; cv2.line(im, (int(X), int(Y)), (int(X - vx * .02 * e), int(Y + (vy - 1240 * q) * .02 * e)), tuple(int(v * f + 20) for v in cor), max(1, int(r.uniform(1.5, 5) * e)), cv2.LINE_AA)
        if 26.9 <= t < 31 or .9 < t < 2.88:   # espuma onde a sexta afunda
            r = random.Random(9); d2 = t - (26.9 if t > 20 else .9)
            for i in range(60): a = r.uniform(0, 6.28); R = r.uniform(40, 200) * min(1.4, .3 + d2 * .6); X, Y, e = s.pj(math.cos(a) * R, 26 * r.random() * max(0, math.sin(d2 * 3 + i)), math.sin(a) * R * .5 - 60, c); cv2.circle(im, (int(X), int(Y)), max(1, int(r.uniform(3, 13) * e * max(0, 1 - d2 / 4))), (170, 200, 216), -1, cv2.LINE_AA)
        # Pipo numa canoa simples, tentando atravessar para a festa de sábado
        X, Y, e = s.pj(float(curva(t, [(0, -200), (2.9, -180), (7.3, -150), (15, 175), (15.62, 170), (16.2, 150), (20, 150), (26.2, 150), (28, 215), (32, 250), (37.4, 230)])), 0, -230, c); bal = 5 * math.sin(t * 2.2) + sum(16 * g * math.exp(-(t - h - .25) * 2) * math.sin((t - h) * 9) for h, g in GOLPES if t - h > .25); q = .30 * e
        pipo(im, X, Y - 6 * e + bal * .4, max(.05, q * .36), t, "o" if any(0 < t - h < 1 for h, _ in GOLPES) else "sorriso", "dir" if t < 26 else "camera", 0, 0, 0, bal * .5, (240, 160, 20), .25 if breu else .72 + .28 * aurora, borda=False)
        w = 120 * q * .95; poli(im, [(X - w, Y - 9 * e + bal * .4 - bal * .3), (X + w, Y - 9 * e + bal * .4 + bal * .3), (X + w * .6, Y + 7 * e + bal * .4), (X - w * .6, Y + 7 * e + bal * .4)], (14, 11, 13), 2, (90, 120, 140))
        if t >= 32.1: s.brilho(im, s.disco(W / 2, hz, 130), np.array([255, 170, 90]) * .9 * aurora, 160)
        vg = 1 - .5 * np.clip(((_xx / W - .5) ** 2 + (_yy / H - .5) ** 2) * 1.7, 0, 1) if not hasattr(s, "vg") else s.vg; s.vg = vg; im = (im * vg[..., None]).astype(np.uint8); g = cv2.resize(rng.integers(0, 14, (H // 2, W // 2), np.uint8), (W, H)); return cv2.add(im, cv2.merge([g] * 3))
    def disco(s, x, y, r): m = np.zeros((H, W), np.uint8); cv2.circle(m, (int(x), int(y)), int(r), 255, -1); return m
