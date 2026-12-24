"""GELO x VULCÃO. Cadeia: 1 a lava sobe e soca o gelo; 2 o gelo esfria a lava, que vira casca; 3 o calor derrete o gelo;
4 a água se junta em cima da lava; 5 a água cai na lava, vira vapor e explode; 6 a lava se despedaça em cinza, que sobe."""
import math, random
import cv2, numpy as np
from cena import *
from corpo import Tronco, musculos, braco, V3

FOGO = dict(base=(34, 16, 24), meio=(172, 26, 14), tinta=(12, 6, 12), q0=(240, 84, 0), q1=(255, 226, 96), modo=1)
GELO = dict(base=(250, 246, 230), meio=(96, 206, 230), tinta=(8, 24, 58), q0=(0, 0, 0), q1=(0, 0, 0), modo=0)
SUJO = dict(GELO, base=(196, 194, 196), meio=(112, 122, 140))
FRIO = [(10, 50, 120), (60, 190, 240), (232, 252, 255)]
MAO0 = (215, 905)      # onde a palma do Gelo junta a água

class GeloVulcao(Batalha):
    def __init__(s, cfg):
        super().__init__(cfg); r = random.Random(4)
        s._letras("GELO", 170, 400); s._letras("VULCÃO", 190, 520); s.letras["GELO "] = s.letras["GELO"]; s.letras["VULCÃO "] = s.letras["VULCÃO"]; s._letras("OU", 130, 210)
        # socos: (tempo, mão, x do alvo, força). Os ímpares da rajada são da outra mão
        s.socos = [(-.5, 1, 640, .3), (.5, 1, 640, .5), (1., -1, 380, .4), (1.5, 1, 600, .5), (2., -1, 330, .4), (2.5, 1, 520, .7)] + [(3 + k * .25, 1 if k % 2 else -1, r.uniform(300, 480) if k % 2 == 0 else r.uniform(540, 760), .5 if k % 4 else .8) for k in range(12)]
        s.socos += [(6., 1, 640, 1.)] + [(9 + k * .25, 1 if k % 2 else -1, r.uniform(290, 480) if k % 2 == 0 else r.uniform(540, 780), .7 if k % 4 else 1.) for k in range(13)]
        s.col = [(x, r.uniform(.8, 1.2), r.uniform(-18, 18), r.uniform(46, 70)) for x in np.linspace(-10, 1090, 17)]   # colunas da geleira
        s.pl = [dict(f=r.random(), v=r.randint(7, 12), vx=r.uniform(-150, 150), vy=r.uniform(420, 760), r=r.uniform(12, 34)) for _ in range(34)]
        s.go = [dict(x=r.uniform(-1, 1), y=r.random(), r=r.uniform(.6, 1.3), v=r.uniform(.7, 1.3)) for _ in range(60)]

    # ---------- quanto já derreteu: altura do teto da caverna em cada x
    def teto(s, x, t):
        a = 1065 + 95 * abs((x - 520) / 360) ** 2.4 + 900 * float(sma(330, 470, abs(x - 520))); d = 0.
        for h, _, hx, f in s.socos:
            if h > 0 and t > h: q = math.exp(-((x - hx) / 120) ** 2); d += q * f * (17 * saida((t - h) / .1) - 0 + 26 * math.exp(-(t - h) * 9)) * (.55 if h < 3 else 1.)
        d = min(d, 135); d += 330 * math.exp(-((x - 520) / 330) ** 4) * saida((t - 13.) / .25) * (t >= 13)
        return a - d

    # ---------- Vulcão
    def vulcao(s, t, dt_eco=0.):
        """devolve o Tronco pronto e os pontos que os efeitos usam"""
        t = t - dt_eco; ant = [h for h in s.socos if h[0] <= t] or [(-1.5, -1, 380, .4)]; prox = [h for h in s.socos if h[0] > t]; u = ant[-1]; v = prox[0] if prox and prox[0][0] - t < .5 else None
        ax, k = u[2], math.exp(-(t - u[0]) * 5)
        if v: w = sm(v[0] - min(.25, v[0] - u[0]), v[0], t); ax = ax * (1 - w) + v[2] * w; k = max(k * (1 - w), w ** 3)
        x = 520 + (ax - 520) * .42; y = 1432 - 42 * k + 6 * math.sin(t * math.pi * 4); inc = (ax - 520) * .035; gi = (24 if (v or u)[1] < 0 else -24) * k
        furia = 1. if 3 <= t < 6 or 9 <= t < 12.25 else .4; cal = .10 + .12 * furia; hc = V3(0, 0, 0); preso = 6. <= t < 7.75; brL = brR = None; ca = {-1: .35, 1: .35}; cm = {-1: 1., 1: 1.}
        if 6. <= t < 9.:   # a mão direita gruda no gelo e vira casca fria; ele puxa, sacode e quebra a casca
            pux = float(curva(t, [(6., 0), (6.8, 0), (6.95, 1, "o"), (7.1, .2), (7.25, 1.1, "o"), (7.4, .2), (7.6, 1.3, "o"), (7.75, 0)])); fr = sm(6.05, 6.9, t) if t < 8.5 else 0.
            if preso: brR = V3(650 - 6 * pux, s.teto(650, t) - 34 + 8 * pux, 90); x += -34 * pux; y += 46 * pux; inc = 5 - 9 * pux
            else: q = t - 7.75; brR = V3(740 + 14 * math.sin(t * 46) * (t < 8.5), 1290 + 40 * math.exp(-q * 6), 160) if t < 8.5 else V3(800, 1190 - 60 * sm(8.5, 8.62, t), 120); x = 500; inc = 6 if t < 8.5 else -4; gi = -18
            ca[1] = -1. if fr > .5 else .35; cm[1] = -1. if fr > .1 else 1.
        q = Tronco((x, y, 0), .95, inc, gi, passo=7.5)
        if 12.25 <= t < 13.: inc = 0
        if t >= 13.:   # a água cai: ele leva o golpe, tenta socar o jato e perde um braço de cada vez
            d = t - 13; y = 1470 + 60 * math.exp(-d * 5) * math.cos(d * 14) + 30 * sm(13, 16, t) + (0 if t < 16.5 else 16 * math.sin(t * 70)); x = 520 + 14 * math.sin(d * 9); inc = 10 * math.exp(-d * 2) * math.sin(d * 9); q = Tronco((x, y, 0), .95 * (1 + .14 * sm(16.5, 17, t)), inc, 0, passo=7.5); cal = .12 if t < 16.4 else .12 + .7 * sm(16.4, 17., t)
        # corpo que nasce do lago de lava
        c = q.cap; b0 = q.p(0, -140, 0); bx = V3(520 + (b0[0] - 520) * .4, 1800, -20)
        for i, (w0, w1, dx) in enumerate(((64, 150, 0), (36, 70, -80), (36, 70, 84))): c(b0 + V3(dx * .4, 0, 14 * (i > 0)), bx + V3(dx * 1.7, 0, 10 * (i > 0)), w0, w1, 0, .75, mundo=True)
        musculos(q, cal)
        # cabeça: um morro com cratera
        hq = Tronco(q.p(0, 128, 18), .95, inc * .5 + (8 * math.sin(t * 50) if 7.75 <= t < 8.5 else 0), gi * .6, passo=7.); hq.cap((0, 0, 0), (0, 112, 0), 100, 40, -10, cal * .8); hq.cap((-46, 36, 62), (-12, 28, 78), 17, 15, 0, cal); hq.cap((46, 36, 62), (12, 28, 78), 17, 15, 0, cal); hq.cap((-30, -36, 40), (30, -36, 40), 38, 38, 0, cal)
        for i in range(8): a = i / 8 * 6.283; hq.cap((44 * math.cos(a), 142 + 9 * math.sin(a * 3), 26 * math.sin(a)), (42 * math.cos(a), 128, 26 * math.sin(a)), 14, 18, 0, .75)
        hq.cap((0, 128, 6), (0, 140, 6), 34, 34, 0, 1.); q.P += hq.P
        maos = {}
        for l in (-1, 1):
            g = q.p(l * 128, -40, 130); m = g + V3(0, 8 * math.sin(t * 12.56 + l), 0)
            for h, lado, hx, f in s.socos:
                if lado != l or (h == 6. and False): continue
                d = t - h
                if -.24 < d < .26:
                    al = V3(hx, s.teto(hx, h - .001) - 30 * f, 60); ar = g + V3(l * 30, 46, -60)
                    if d < -.09: k = sm(-.24, -.09, d); m = g * (1 - k) + ar * k
                    elif d < 0: k = ((d + .09) / .09) ** 1.6; m = ar * (1 - k) + al * k
                    elif d < .05: m = al
                    else: k = sm(.05, .26, d); m = al * (1 - k) + g * k
            if 12.05 < t < 13.: m = q.p(l * 190, 100, 60) + V3(0, -30, 0)   # braços abertos, achando que ganhou
            if l == 1 and brR is not None: m = brR
            if t >= 13.:
                fim = 14. if l < 0 else 15.; d = t - fim
                if d >= 0: s_ = q.p(l * 130, 66, 0); c(s_, s_ + V3(l * 40, 34, 0) * .95, 58, 34, 0, .9, mundo=True); maos[l] = None; continue
                m = q.p(l * 170, 70, 120) + V3(0, 10 * math.sin(t * 20), 0) if d < -.3 else None
                if m is None: al = V3(520 + l * 26, 1130, 100); k = cl((d + .3) / .3) ** 2; m = q.p(l * 190, -30, 60) * (1 - k) + al * k
            _, e, mm = braco(q, l, m, (l, .5, -.2), max(ca[l], cal) if ca[l] >= 0 else -1., cm[l], 1.12); maos[l] = mm
        return q, hq, maos

    def cara_v(s, im, hq, t, cam, esc=1.):
        """olhos em brasa e boca rasgada"""
        P = lambda a, b, c=80: s.pt(*hq.p(a, b, c)[:2], cam); fe = 7.75 <= t < 8.5 or 13. <= t < 16.4; ri = 12. <= t < 13. or 8.55 <= t < 9 or t < 3; z = cam[0]; ab = 10 if not fe else 20
        for l in (-1, 1):
            o = [P(l * 50, 20 + (0 if not fe else -4)), P(l * 12, 8), P(l * 16, 8 - ab), P(l * 44, 12 - ab)]; s.poli(im, o, (255, 238, 150), int(9 * z)); m = P(l * 27, 8 - ab * .3); cv2.circle(im, (int(m[0]), int(m[1])), max(2, int(4 * z)), (150, 10, 6), -1, cv2.LINE_AA)
        n = 7; ab = (17 if ri else 26 if 3 <= t < 6 or 9 <= t < 12.25 else 14) if not fe else 30; sg = 1 if not fe else -1; cima = [P(-42 + 84 * i / n, -30 + sg * 10 * abs(i / n - .5) * 2 + (4 if i % 2 else -4)) for i in range(n + 1)]; bx = [P(-42 + 84 * i / n, -30 + sg * 10 * abs(i / n - .5) * 2 - ab * math.sin(math.pi * (i + .3) / (n + .6)) + (4 if i % 2 else -4)) for i in range(n + 1)]; s.poli(im, cima + bx[::-1], (255, 196, 40), int(8 * z))

    def pluma(s, im, hq, t, cam, pal, forca):
        """lava que jorra da cratera"""
        L = []; o = hq.p(0, 138, 0); u = hq.u; vz = -s.dir * 260
        for p in s.pl:
            f = (p["f"] + p["v"] * t / s.T * 2) % 1; d = f * .62; x = o[0] + (p["vx"] + u[0] * p["vy"] + vz * f) * d * forca; y = o[1] + u[1] * p["vy"] * d * forca + 950 * d * d * forca; r = p["r"] * (1 - .75 * f) * (.6 + .5 * forca); vy = u[1] * p["vy"] + 1900 * d; L.append((*s.pt(x, y, cam), r * cam[0], (p["vx"] + vz * 2 * f) * .07 * cam[0], vy * .07 * cam[0]))
        s.bolas(im, L, (TINTA, (232, 84, 4), (250, 140, 20)) if 3 <= t < 6 or 9 <= t < 12.2 else (TINTA, (240, 84, 0), (255, 226, 96)))

    # ---------- Gelo
    def gelo(s, t):
        tr = sum(f * math.exp(-(t - h) * 12) * math.cos((t - h) * 40) for h, _, _, f in s.socos if 0 <= t - h < .4); af = 34 * sm(3, 12, t) if t < 23 else 0; des = 13. <= t < 23; sac = 26 * math.exp(-(t - 13) * 4) * math.cos((t - 13) * 18) if des else 0
        q = Tronco((585, 735 + af + 5 * tr, 0), 1.1, .6 * tr + sac * .25, 14, passo=10, faceta=1.); c = q.cap; c((-50, 10, 0), (50, 10, 0), 100, 100); c((0, -20, 0), (0, -120, 0), 100, 130)
        for l in (-1, 1): c((l * 40, 10, 40), (l * 104, 66, 20), 62, 50); c((l * 24, 118, -5), (l * 112, 92, 0), 38, 36); 
        c((0, 92, 0), (0, 142, 12), 46, 42)
        olhar = s.olhar(t); hq = Tronco(q.p(4, 140, 24), 1.1, 9 - 9 * olhar[2], 26 - 40 * olhar[2], passo=10, faceta=1.); h = hq.cap; h((0, 20, 0), (0, 100, 0), 66, 74); h((0, 34, 60), (0, 74, 62), 17, 10); h((-58, 86, 48), (-14, 84, 66), 13, 14); h((58, 86, 48), (14, 84, 66), 13, 14)
        for i, (a, b, r) in enumerate(((-60, 176, 26), (-34, 206, 40), (6, 262, 54), (44, 196, 38), (66, 168, 24))):   # picos: é uma montanha
            if t >= 13.02 and t < 23 and i in (1, 3): b = 158
            h((a * .7, 118, 0), (a * 1.0, b, -6), r, 7)
        for i, (a, b, r) in enumerate(((-52, -34, 15), (-34, -72, 16), (-13, -104, 18), (10, -112, 18), (32, -78, 16), (52, -38, 14))): h((a, 26, 40), (a * .8, b, 46), r, 2.5)   # barba de pingentes
        q.P += hq.P
        # manto: a geleira, em colunas
        for i, (x, k, dx, r) in enumerate(s.col):
            yt = 905 + 26 * abs(x - 560) / 300 * k + af + 60 * abs((x - 560) / 560) ** 2; yb = min(1840, s.teto(x, t) + 26 * (i % 2)); yb2 = s.teto(x, t)
            if yb < yt + 20: continue
            q.cap(V3(x + dx, yt, -30 + 14 * (i % 3)), V3(x, yb - 30, -20 + 14 * (i % 3)), r, r * .8, mundo=True, ps=11)
            if yb < 1700: q.cap(V3(x + 8, yb - 40, 0), V3(x + dx * .4, yb + 34 * k + (20 if i % 2 else 0), 0), r * .55, 2.5, mundo=True)
        for i in range(8): x = 180 + i * 108; d = abs(x - 560); q.cap(V3(560 + (x - 560) * .55, 800 + af + d * .1, -8), V3(x, 930 + af + (i % 2) * 24, 10), 64, 66, mundo=True, ps=11)
        # braço do queixo (nem se mexe) e braço da água
        braco(q, 1, hq.p(34, -14, 62), (1, 1.1, .5), grosso=1.05)
        k = s.vira(t); m = None
        if not (17.02 <= t < 23.): m = V3(MAO0[0] + 190 * k, MAO0[1] + af * (1 - k) + 50 * k, 170); braco(q, -1, m, (-.8, 1, 0), aberto=1., ang=180 - 8 + 130 * -k if k else 172, grosso=1.05)
        else: o = q.p(-130, 66, 0); q.cap(o, o + V3(-70, 84, 10), 60, 30, mundo=True)
        return q, hq, m

    def vira(s, t): return float(sm(12.66, 12.86, t)) if t < 23 else 0.
    def olhar(s, t):
        """(quanto o olho abre, para onde olha, quanto a cabeça vira para baixo)"""
        if t >= 23: t -= s.T
        ab = float(curva(t, [(0, .34), (6.3, .34), (6.45, .1), (7.2, .1), (7.4, .36), (12.3, .3), (12.5, 1., "o"), (13., 1.), (13.4, .9), (17., .8), (18., .3), (23., .34)])); lk = float(curva(t, [(0, 1), (12.3, 1), (12.6, -1, "o"), (17., -1), (18., 1), (23, 1)])); vr = float(curva(t, [(0, 0), (12.35, 0), (12.65, 1, "o"), (17, .8), (18.2, 0), (23, 0)])); return ab, lk, vr

    def cara_g(s, im, hq, t, cam, breu=False):
        ab, lk, _ = s.olhar(t); z = cam[0] * 1.1; P = lambda a, b, c=72: s.pt(*hq.p(a, b, c)[:2], cam); azul, bco = ((0, 96, 170), (255, 255, 250)) if not breu else ((90, 226, 255), (214, 246, 255))
        for l in (-1, 1):
            x, y = P(l * 33, 62); w, h = 23 * z, 15 * z; p = [(x + math.cos(a) * w, y + math.sin(a) * h * (.62 if math.sin(a) < 0 else .8)) for a in np.linspace(0, 6.283, 28)]; top = y - h * .62 + h * 1.35 * (1 - ab); s.poli(im, p, (150, 214, 232) if not breu else (40, 60, 84), int(8 * z)); ol = [(a, max(b, top)) for a, b in p]; s.poli(im, ol, bco); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(ol)], 255); i = np.zeros((H, W), np.uint8); cx, cy = int(x + lk * 8 * z), int(y + (3 if lk > 0 else 5) * z); cv2.circle(i, (cx, cy), int(9.5 * z), 255, -1, cv2.LINE_AA); tinge(im, cv2.min(i, m), azul); i[:] = 0; cv2.circle(i, (cx, cy), max(2, int(4.4 * z)), 255, -1, cv2.LINE_AA); tinge(im, cv2.min(i, m), (6, 12, 34)); cv2.line(im, (int(x - w * 1.08), int(top)), (int(x + w * 1.08), int(top)), (8, 18, 44), max(3, int(5.5 * z)), cv2.LINE_AA)
        a, b = P(-17, 10), P(20, 13); cv2.line(im, tuple(np.int32(a).tolist()), tuple(np.int32(b).tolist()), (8, 24, 58), max(3, int(6 * z)), cv2.LINE_AA)

    # ---------- água
    def agua(s, im, t, m, cam):
        if t >= 23: return
        nivel = float(curva(t, [(0, 0), (3, 0), (6, 24), (9, 40), (12.25, 124), (12.75, 130), (13.2, 105), (15.5, 60), (16.7, 0)]))
        if m is not None and nivel > 3:
            x, y = s.pt(m[0] - 46, m[1] - 12 - nivel * .96, cam); r = nivel * cam[0]; w = [(x + math.cos(a) * r * (1 + .06 * math.sin(3 * a + t * 9)), y + math.sin(a) * r * (1 + .06 * math.sin(2 * a - t * 11))) for a in np.linspace(0, 6.283, 40)]; e = .55 if 12.25 <= t < 13 else 1.; q = lambda c: tuple(int(v * e) for v in c)
            s.poli(im, w, q((46, 150, 220)), int(12 * cam[0])); s.poli(im, [(x + (a - x) * .8 - r * .06, y + (b - y) * .8 - r * .08) for a, b in w], q((96, 206, 240))); cv2.ellipse(im, (int(x), int(y)), (int(r * .66),) * 2, 0, 190, 262, (255, 255, 250), max(3, int(8 * cam[0])), cv2.LINE_AA)
        # pingos do teto que correm para a palma
        L = []
        if 3.2 < t < 12.25:
            n = 16 if t > 9 else 7
            for i in range(n):
                f = (t * (.9 + .1 * (i % 3)) + i * .377) % 1; x0 = 300 + (i * 83) % 480; y0 = s.teto(x0, t) + 30; x1, y1 = MAO0[0] - 40, MAO0[1] - 40; k = f * f * (3 - 2 * f); x = x0 + (x1 - x0) * k; y = y0 + (y1 - y0) * k + 150 * math.sin(math.pi * f) * (1 if i % 2 else .5); L.append((*s.pt(x, y, cam), (9 + i % 3 * 4) * cam[0], (x1 - x0) * .09, (y1 - y0) * .09 + 100 * math.cos(math.pi * f) * .3))
            s.bolas(im, L, (TINTA, (70, 190, 232), (240, 252, 252)))

    def jato(s, im, t, cam):
        """a água toda despenca na lava"""
        if not 12.95 <= t < 16.7: return
        d = t - 12.95; y0 = 925; y1 = min(1290, 940 + d * 5000); lar = 118 * (1 - .55 * sm(13.6, 16.5, t)) * (1 - sm(16.4, 16.7, t)); n = 18; E, D = [], []
        for i in range(n + 1): y = y0 + (y1 - y0) * i / n; w = lar * (.42 + .62 * i / n) * (1 + .13 * math.sin(i * 1.3 - t * 26)); x = 372 + 140 * saida(i / n * .8) + 14 * math.sin(i * .5 - t * 15) * i / n; E.append(s.pt(x - w, y, cam)); D.append(s.pt(x + w, y, cam))
        s.poli(im, E + D[::-1], (46, 150, 220), 14); 
        for k in (.16, .42, .66, .86): p = [(e[0] + (q[0] - e[0]) * (k + .05 * math.sin(i * .9 - t * 22 + k * 9)), e[1]) for i, (e, q) in enumerate(zip(E, D))]; cv2.polylines(im, [np.int32(p)], False, (244, 252, 250) if k != .42 else (120, 222, 244), 11 if k != .66 else 6, cv2.LINE_AA)
        r = random.Random(int(t * 12)); s.bolas(im, [(*s.pt(500 + math.cos(a := r.uniform(3.3, 6.1)) * (q := r.uniform(100, 330)), y1 + 20 + math.sin(a) * q * .6, cam), r.uniform(8, 22), math.cos(a) * 40, math.sin(a) * 40) for _ in range(16)] if y1 > 1250 else [], (TINTA, (70, 190, 232), (240, 252, 252)))

    # ---------- vapor, explosão e cinza
    def nuvens(s, im, t, cam, frente):
        if 13.05 <= t < 17.2:   # vapor: nasce no encontro da água com a lava e abre para os lados
            L = []
            for i, g in enumerate(s.go[:44]):
                if (i % 3 == 0) != frente: continue
                f = (t * g["v"] * .9 + g["y"]) % 1; 
                if t - 13.05 < f * .8 / g["v"]: continue
                a = g["x"]; e = 1 - (1 - f) ** 2; x = 520 + a * 640 * e; y = 1330 - 60 * abs(a) - 520 * f * (.35 + .65 * abs(a)); L.append((*s.pt(x, y, cam), (58 + 62 * min(1, abs(a) * 1.6)) * g["r"] * math.sin(math.pi * min(1, f * 1.05)) ** .6 * cam[0]))
            s.gomos(im, L, (250, 246, 236), (150, 214, 230))
        if 17. <= t < 23.:   # cinza: coluna que sobe e abre em cima
            L = []; q = saida((t - 17) / 1.4)
            for i, g in enumerate(s.go):
                f = (t * g["v"] * .34 + g["y"]) % 1; y = 1640 - 1350 * f * q
                if (y > 1010) != frente: continue
                ab = .20 + .10 * math.sin(f * 9) + .85 * sm(.45, .9, f); x = 520 + g["x"] * 520 * ab; L.append((*s.pt(x, y, cam), 118 * g["r"] * (.75 + .6 * f) * min(1, (t - 17) * 5)))
            c0, c1 = ((74, 72, 84), (34, 32, 42)) if not frente else ((104, 102, 114), (52, 50, 62)); s.gomos(im, L, c0, c1, (10, 9, 16))
            if frente and t > 17.25: s.cara_po(im, t, cam)

    def contorno(s, im, x, y, r, seed):
        """impacto da rajada: estrela só de contorno, para não piscar"""
        q = random.Random(seed); a0 = q.uniform(0, 6); p = [(x + math.cos(a0 + i * math.pi / 8) * r * (q.uniform(.85, 1.3) if i % 2 == 0 else .5), y + math.sin(a0 + i * math.pi / 8) * r * (q.uniform(.85, 1.3) if i % 2 == 0 else .5)) for i in range(16)]
        for cor, l in ((TINTA, 17), ((255, 208, 0), 7)): cv2.polylines(im, [np.int32(p)], True, cor, l, cv2.LINE_AA)

    def cara_po(s, im, t, cam):
        """o que sobrou do Vulcão: a cara tonta dele no meio da cinza"""
        z = cam[0] * 1.5 * mola(t - 17.25, 14, 6); x0, y0 = 520 + 10 * math.sin(t * 3), 1190 + 8 * math.sin(t * 2.3)
        for l in (-1, 1):
            x, y = s.pt(x0 + l * 62, y0, cam); p = [(x + math.cos(a * 1.0 + t * 5 * l) * a * 2.6 * z, y + math.sin(a + t * 5 * l) * a * 2.6 * z) for a in np.linspace(0, 11.5, 44)]; cv2.circle(im, (int(x), int(y)), int(34 * z), TINTA, -1, cv2.LINE_AA); cv2.circle(im, (int(x), int(y)), int(29 * z), (255, 150, 0), -1, cv2.LINE_AA); cv2.polylines(im, [np.int32(p)], False, TINTA, max(2, int(6 * z)), cv2.LINE_AA)
        p = [s.pt(x0 - 52 + i * 15, y0 + 82 + (9 if i % 2 else -9), cam) for i in range(8)]; cv2.polylines(im, [np.int32(p)], False, TINTA, int(17 * z), cv2.LINE_AA); cv2.polylines(im, [np.int32(p)], False, (255, 150, 0), int(7 * z), cv2.LINE_AA)

    def lago(s, im, t, cam, frente):
        w = 2 * math.pi / s.T; y0 = 1700 if not frente else 1752; k = 1. if t < 13 or t >= 23 else 1 - .8 * sm(13, 16, t)
        for j, (cor, d) in enumerate(((TINTA, -12), ((222, 50, 8), 0), ((255, 150, 0), 28), ((255, 226, 96), 74)) if k > .5 else ((TINTA, -12), ((70, 30, 34), 0), ((40, 26, 34), 34))):
            xs = np.linspace(-40, W + 40, 40); p = []
            for x in xs: y = y0 + d + 16 * math.sin(x * .012 + w * round(18) * t + j) + 9 * math.sin(x * .031 - w * 26 * t + j * 2 + (3 if frente else 0)); p.append(s.pt(x, y, cam))
            s.poli(im, p + [(W + 60, H + 60), (-60, H + 60)], cor)

    def aviao(s, im, t, cam):
        """vem, dá de cara com a cinza, dá meia-volta"""
        if not 19.9 <= t < 22.9: return
        x = float(curva(t, [(19.9, -330), (21., 250, "o"), (21.35, 262), (22.7, -420, "i")])); y = 1130 + 14 * math.sin(t * 5); vira = float(curva(t, [(21.05, 1), (21.4, -1)])); inc = -5 * vira; e = 1.55; c, q = math.cos(math.radians(inc)), math.sin(math.radians(inc)); P = lambda L: [(x + (a * vira * e) * c - b * e * q, y + (a * vira * e) * q + b * e * c) for a, b in L]
        s.poli(im, P([(-20, -8), (-92, -74), (-66, -74), (34, -8)]), (190, 188, 192), 10); s.poli(im, P([(-128, -8), (-160, -66), (-132, -66), (-92, -14)]), (222, 44, 18), 10); s.poli(im, P([(-140, -10), (-60, -24), (70, -24), (116, -12), (134, 4), (112, 18), (40, 24), (-70, 22)]), CREME, 11); s.poli(im, P([(-10, 8), (-84, 78), (-52, 78), (56, 10)]), (214, 212, 208), 10)
        for i in range(6): p = P([(-54 + i * 24, -7)])[0]; cv2.circle(im, (int(p[0]), int(p[1])), 7, (20, 60, 110), -1, cv2.LINE_AA)
        s.poli(im, P([(92, -14), (118, -8), (122, 0), (94, -2)]), (20, 60, 110))
        if 20.9 < t < 21.8: 
            for k, dx in ((58, TINTA), (46, (255, 208, 0))): cv2.putText(im, "!", (int(x + 170), int(y - 90)), cv2.FONT_HERSHEY_TRIPLEX, 5, dx, k - 26 if k > 50 else 16, cv2.LINE_AA)

    # ---------- câmera
    #  início, fim, (zoom, x, y) de entrada, (zoom, x, y) de saída, contra-plongée, palavra na frente
    PLANOS = [(0, 1.5, (1., 540, 900), (1.04, 540, 925), 0, 0), (1.5, 2.5, (1.22, 520, 1190), (1.36, 520, 1200), .42, 1), (2.5, 3., (2.1, 520, 1075), (2.35, 520, 1065), 0, 1), (3., 4., (1.18, 520, 1170), (1.34, 530, 1175), .45, 1), (4., 5., (1.9, 490, 1050), (2.0, 550, 1040), 0, 1), (5., 6., (1., 540, 890), (1.06, 540, 890), .12, 0),
        (6., 7., (1.50, 600, 800), (1.38, 590, 792), 0, 0), (7., 7.75, (1.9, 650, 985), (2.2, 655, 985), 0, 1), (7.75, 9., (1.32, 590, 1170), (1.5, 620, 1190), .2, 1), (9., 10., (1.12, 520, 1160), (1.30, 520, 1165), .45, 1), (10., 11., (1.75, 285, 900), (2.0, 265, 880), 0, 1), (11., 11.5, (1.22, 575, 745), (1.28, 575, 740), .5, 0), (11.5, 12.25, (1., 540, 890), (1.08, 540, 885), .1, 0),
        (12.25, 12.66, (2.3, 570, 600), (2.5, 566, 610), 0, 0), (12.66, 12.88, (1.9, 340, 910), (2.05, 370, 930), 0, 0), (12.88, 13., (1.2, 500, 960), (1.2, 500, 960), .2, 0), (13., 13.9, (.92, 540, 890), (1., 540, 890), 0, 1), (13.9, 14.75, (1.5, 500, 1130), (1.62, 520, 1140), 0, 1), (14.75, 16., (1.12, 520, 1170), (1.28, 520, 1180), .4, 1), (16., 17., (1.25, 520, 1230), (1.6, 520, 1250), .15, 1), (17., 18.2, (.86, 540, 880), (.96, 540, 890), 0, 0), (18.2, 19.5, (1.42, 600, 812), (1.32, 595, 806), .3, 0), (19.5, 23., (1., 540, 890), (1.06, 540, 890), 0, 0), (23., 24.01, (1., 540, 900), (1., 540, 900), 0, 0)]

    def extras(s, q, t):
        """a rajada: seis braços a mais, cada um no seu tempo"""
        n = 5 if 4 <= t < 5 else 6; P0, q.P = q.P, []; hits = []
        for j in range(n):
            u = t * (2.4 if 4 <= t < 5 else 3.4) + j / n; c = math.floor(u); f = u - c; r = random.Random(int(c) * 31 + j); l = -1 if j % 2 else 1; hx = 520 + l * r.uniform(30, 300); al = V3(hx, s.teto(hx, t) - 16, 10); ar = q.p(l * 210, -60 + 40 * (j % 3), -60); k = (f / .42) ** 2 if f < .42 else 1 - sm(.55, 1, f); m = ar * (1 - k) + al * k; braco(q, l, m, (l, .5 - .3 * (j % 3), -.3), 1., 1., 1.0, grosso=.86)
            if .40 < f < .62: hits.append((hx, al[1], j))
        E, q.P = q.P, P0; return E, hits

    def quadro(s, i):
        s.tg = i / s.c["fps"]; t = s.cena_em(s.tg)
        if t < 0: return s.escolha(s.tg)
        ato = [q for q in s.c["atos"] if q["t"] <= t + 1e-6][-1]; nome = ato["nome"]; dt = t - ato["t"]; pal = s.pal[ato["paleta"]]; breu = nome == "silencio"; tc = t if t < 23 else t - s.T; pos = 13. <= t < 23.
        bat = 0. if breu else math.exp(-((t / s.batida) % 1) * 5); g, zz, tr = s.golpe_cam(t); jx, jy = s.treme(t, 0. if breu else (2 + tr) * min(1., (s.T - t) / .3)); cam = (*s.camera(t), jx, jy); e = {"ato": ato, "bat": bat, "cam": (cam[0], 505, 640, jx, jy), "pulo": 0. if breu else .4 if 3 <= t < 6 else 1.1}
        if s.tg < 3: dt = 9.
        s.dir = (s.vulcao(tc)[0].C[0] - s.vulcao(tc, .08)[0].C[0]) / 60.; im = np.zeros((H, W, 3), np.uint8); s.fundo(im, pal, t, bat, 22. if nome == "explode" else 14., breu)
        w, y = ato["palavra"], ato.get("y", 260) + jy * .4; m = None
        if w: m = s.tela_letras(w, t, e, y, dt if ato["t"] and nome != "volta" else 9., dt if nome in ("explode", "cinza") and s.tg >= 3 else None, .3); s.eco_letras(im, m, pal["eco"], 4, 46 + 50 * bat, y)
        # ---- Gelo atrás, Vulcão na caverna
        gq, gh, mao = s.gelo(tc); rg = s.raster(gq.P, cam); corg = SUJO if 17.6 <= t < 23.4 else GELO
        if breu:
            C_ = dict(GELO, base=(60, 84, 116), meio=(26, 44, 72), tinta=(6, 9, 18)); k = sm(12.42, 12.95, t); k and s.aura(im, rg[2], t, dict(e, pw=2.6 * k), dict(pal, aura=[(8, 40, 84), (24, 110, 170), (120, 220, 246)])); s.pessoa(im, rg, C_, 0, esc=1.); s.cara_g(im, gh, t, cam, True)
            if t > 12.88:   # a única reação: a mão vira. Embaixo, só os olhos dele em brasa
                vq, vh, _ = s.vulcao(t); s.pessoa(im, s.raster(vq.P, cam), dict(FOGO, base=(16, 8, 12), meio=(60, 14, 10), q0=(110, 34, 4), q1=(220, 120, 30)), 0); s.cara_v(im, vh, t, cam)
            s.agua(im, t, mao, cam); im = s.contra(im, s.plano(t)[4]); s.pipo_cena(im, t, e, pal); return s.fecha(im, t, e, pal, pal["tecido"])
        fr = s.plano(t)[5]
        if 17 <= t < 23: s.nuvens(im, t, cam, False)
        if m is not None and not fr: s.cheia_letras(im, m, pal["palavra"], y, pal)
        cav = [s.pt(x, y_, cam) for x, y_ in ((60, 985), (980, 985), (980, 1900), (60, 1900))]; s.poli(im, cav, (44, 10, 18) if not pos else (30, 16, 30)); mk = np.zeros((H, W), np.uint8); cv2.fillPoly(mk, [np.int32(cav)], 255); cx, cy = s.pt(520, 1450, cam)
        if t < 13 or t >= 23: d = np.clip(230 - (np.hypot(*np.meshgrid(np.arange(W) - cx, np.arange(H) - cy)) - 200) * .42 / cam[0] + (0 if 3 <= t < 6 or 9 <= t < 12.2 else 40 * bat), 0, 255); tinge(im, np.where((s.dots_f < d), mk, 0).astype(np.uint8), (196, 30, 10))
        vis = not (17. <= t < 23.)
        if vis:
            vq, vh, maos = s.vulcao(tc); rv = s.raster(vq.P, cam); pw = 1.5 if t < 3 or t >= 23 else 2.4 if t < 6 else 1.1 if t < 8.5 else 2.8 if t < 13 else .9 + 1.6 * sm(16.4, 17, t); raj = 3 <= t < 6 or 9 <= t < 12.1; o = im.copy(); s.aura(o, rv[2], t, dict(e, pw=pw), dict(pal, aura=[(190, 38, 8), (208, 54, 8), (224, 74, 8)] if raj else [(150, 16, 8), (255, 110, 0), (255, 226, 96)])); im = np.where((mk > 0)[..., None], o, im)
        if 13 <= t < 17: o = im.copy(); s.aura(o, rg[2], t, dict(e, pw=2.6 * math.exp(-(t - 13) * .4)), dict(pal, aura=FRIO)); s.aneis(o, rg[2], t, CREME, 150, 44); im = np.where((mk == 0)[..., None], o, im)
        s.pessoa(im, rg, corg, 6, TINTA)
        s.cara_g(im, gh, tc, cam)
        # calor subindo no gelo: a borda do teto acende
        if t < 13:
            for h, _, hx, f in s.socos:
                d = t - h
                if h > 0 and 0 <= d < .5: x_, y_ = s.pt(hx, s.teto(hx, t) - 4, cam); mm = np.zeros((H, W), np.uint8); cv2.ellipse(mm, (int(x_), int(y_)), (int(130 * f * cam[0]), int(70 * f * cam[0])), 0, 0, 360, 255, -1); mm = cv2.min(mm, rg[2]); tinge(im, np.where(s.dots < 250 * (1 - d / .5), mm, 0).astype(np.uint8), (255, 214, 170) if 3 <= t < 6 or 9 <= t < 12.2 else (255, 120, 0))
        s.lago(im, t, cam, False)
        if vis:
            s.pluma(im, vh, t, cam, pal, 1.25 if t < 13 or t >= 23 else .5 + sm(16.3, 17, t))
            raj = 3 <= t < 6 or 9 <= t < 12.1; hits = []
            if raj:
                for k in ((2, 1) if not 4 <= t < 5 else (1,)):
                    eq, _, _ = s.vulcao(t, k * .07); re = s.raster(eq.P, cam); f = [(190, 36, 8), (222, 70, 6)][2 - k]; tinge(im, cv2.dilate(re[2], ELIPSE(5)), TINTA); tinge(im, re[2], f); tinge(im, np.where(re[0] > 200, re[2], 0).astype(np.uint8), (90, 10, 8))
                for a, f in ((.045, (206, 56, 6)), (0., (240, 98, 6))): ex, hits = s.extras(vq, t - a); re = s.raster(np.array(ex), cam); tinge(im, cv2.dilate(re[2], ELIPSE(5)), TINTA); tinge(im, re[2], f); tinge(im, np.where(re[0] > 170, re[2], 0).astype(np.uint8), (120, 16, 6))
            s.pessoa(im, rv, dict(FOGO, q1=(250, 152, 26)) if raj else FOGO, 6, (255, 190, 40)); s.cara_v(im, vh, tc if t < 23 else 0.1, cam)
        for x_, y_, j in (hits if vis and raj else ()): s.contorno(im, *s.pt(x_, y_, cam), 60 * cam[0] ** .6, j)
        s.lago(im, t, cam, True); t < 17 and s.nuvens(im, t, cam, False); s.jato(im, t, cam); s.agua(im, t, mao, cam)
        # impactos dos socos
        for n, (h, l, hx, f) in enumerate(s.socos):
            d = t - h
            rj = 3 <= h < 6 or 9 <= h < 12.2
            if rj and 0 <= d < .13: s.contorno(im, *s.pt(hx, s.teto(hx, h - .001) - 6, cam), (64 + 44 * f) * cam[0] ** .6 * (1 + d * 2), n)
            elif h >= 0 and 0 <= d < .13: x_, y_ = s.pt(hx, s.teto(hx, h - .001) - 6, cam); s.estrela(im, x_, y_, (92 + 70 * f) * cam[0] * (1 + d * 2), n, (TINTA, (255, 208, 0) if h != 6 else (120, 226, 244), (255, 252, 236)))
            if h >= 0: s.cacos(im, t, h, hx, s.teto(hx, h) - 20, int(9 + 11 * f), 900 * f + 300, dict(pal, pedra=(130, 186, 208), tinta=(26, 66, 116)) if rj else dict(pal, pedra=(214, 240, 246), tinta=(10, 30, 66)), n * 7 + 1, cam, .8, (.30 + .2 * f) * (.74 if rj else 1.), sobe=-.2)
        if 6.3 <= t < 7.7: s.gelada(im, t, cam)
        ESC = dict(pal, pedra=(120, 128, 150), tinta=(16, 16, 26)); s.cacos(im, t, 8.5, 780, 1180, 22, 1000, ESC, 5, cam, .9, .4)
        if 0 <= t - 8.5 < .16: s.estrela(im, *s.pt(790, 1160, cam), 230, 3, (TINTA, (255, 150, 0), (255, 240, 170)))
        CIN = dict(pal, pedra=(96, 92, 104), tinta=(12, 10, 18))
        for h, l in ((14., -1), (15., 1)):   # o punho encontra a água e se despedaça
            s.cacos(im, t, h, 520 + l * 60, 1130, 26, 1300, CIN, int(h), cam, 1., .42)
            if 0 <= t - h < .16: s.estrela(im, *s.pt(520 + l * 40, 1130, cam), 280 * (1 + (t - h)), int(h), (TINTA, (255, 252, 240), (120, 222, 244)), 11)
        s.cacos(im, t, 13., 520, 900, 34, 1500, dict(pal, pedra=(214, 240, 246), tinta=(10, 30, 66)), 9, cam, 1.3, .55); s.cacos(im, t, 17., 520, 1300, 46, 2100, CIN, 12, cam, 1.4, .55, 1.4)
        if 0 <= t - 17. < .2: s.estrela(im, *s.pt(520, 1300, cam), 680 * saida((t - 17) / .2) + 420, 77, (TINTA, (255, 150, 0), (255, 244, 200)), 13)
        s.nuvens(im, t, cam, True); s.aviao(im, t, cam); s.po(im, t); im = s.ondas(im, t, [(13., 1.2), (17., 1.)])
        q = i - round(13 * s.c["fps"])
        if q in (0, 1): im = s.impacto(im, None, q)
        im = s.contra(im, s.plano(t)[4])
        if m is not None and fr: s.cheia_letras(im, m, pal["palavra"], y, pal)
        im = s.gira(im, g, zz)
        # a cinza cobre tudo e abre na cena do começo
        if 22.68 < t < 23.3: k = ((t - 22.68) / .24) ** .7 if t < 22.92 else 1. if t < 23.02 else 1 - sm(23.02, 23.3, t); s.gomos(im, [(540 + g_["x"] * 640, -60 + H * 1.06 * ((j * .618) % 1), 330 * g_["r"] * k) for j, g_ in enumerate(s.go[:46])], (74, 72, 84), (34, 32, 42), (10, 9, 16))
        s.pipo_cena(im, t, e, pal); return s.fecha(im, t, e, pal, (230, 224, 210) if q in (0, 1) else None)

    def escolha(s, tg):
        """tela dividida: Time Gelo ou Time Vulcão?"""
        t0 = 3.; d = tg - t0; t = tg - 3.; s.dir = 0.; bat = math.exp(-((t / s.batida) % 1) * 5); a, b = s.pal["noite"], s.pal["brasa"]; jx, jy = s.treme(tg, 2.); e = {"ato": {"palavra": "", "nome": "escolha", "t": t0}, "bat": bat, "cam": (1., 505, 640, jx, jy), "pulo": 1.}; k = 1 - saida(d / .25)
        im = np.zeros((H, W, 3), np.uint8); o = im.copy(); s.fundo(im, a, t, bat); s.fundo(o, dict(b, tecido=(196, 40, 10), raio=(222, 78, 8)), t, bat); xs = np.linspace(-60, W + 60, 24); r = random.Random(int(t * 8)); ys = [1080 - .16 * x + (30 if j % 2 else -30) + r.uniform(-14, 14) for j, x in enumerate(xs)]; pol = np.int32(np.r_[np.c_[xs, ys], [[W + 60, H + 900], [-60, H + 900]]]); mk = np.zeros((H, W), np.uint8); cv2.fillPoly(mk, [pol], 255, cv2.LINE_AA)
        c1 = (1.12, 560 + 700 * k, 860, jx, jy); g, gh, _ = s.gelo(0.); R = s.raster(g.P, c1); s.aura(im, R[2], t, dict(e, pw=1.), dict(a, aura=FRIO)); s.pessoa(im, R, GELO, 6, TINTA); s.cara_g(im, gh, 0., c1); im = np.where(mk[..., None] > 127, o, im)
        ln = np.zeros((H, W), np.uint8); cv2.polylines(ln, [pol[:24]], False, 255, 34, cv2.LINE_AA); tinge(im, ln, TINTA); ln[:] = 0; cv2.polylines(ln, [pol[:24]], False, 255, 14, cv2.LINE_AA); tinge(im, ln, CREME)
        c2 = (1.12, 450 - 700 * k, 1010, jx, jy); v, vh, _ = s.vulcao(t % 2.4); s.lago(im, t, c2, False); s.pluma(im, vh, t, c2, b, .7); s.pessoa(im, s.raster(v.P, c2), FOGO, 6, (255, 190, 40)); s.cara_v(im, vh, .1, c2); s.lago(im, t, c2, True)
        for w, x, y, c, t1 in (("GELO ", 250, 905, (120, 226, 244), .15), ("VULCÃO ", 290, 1420, AMA, .85), ("OU", 170, 1130, CREME, .6)):
            if d > t1: s.cheia_letras(im, s.letras_em(w, tg, e, x, y, d - t1), c, y, a)
        if not hasattr(s, "_perg"):
            f = fonte("Archivo.ttf", 72, [900, 100]); q = Image.new("RGB", (880, 120), (16, 14, 20)); D = ImageDraw.Draw(q); D.rectangle((0, 0, 879, 119), outline=CREME, width=5); D.text((440, 60), "DE QUE TIME VOCÊ É?", font=f, fill=AMA, anchor="mm"); s._perg = np.array(q)
        im[190:310, 100:980] = s._perg; s.pipo2(im, 945, 1010, .34, t, e, a, {"boca": "o", "olhar": "cima" if d < 1.4 else "baixo", "_arts": {"l": (150, -50), "r": (24, 0)} if d < 1.4 else {"l": (24, 0), "r": (150, -50)}}, 0.); return s.fecha(im, t, e, a)

    def gelada(s, im, t, cam):
        """o frio desce pelo braço: riscos de geada saindo do ponto em que a mão gruda"""
        x, y = s.pt(650, s.teto(650, t) - 20, cam); r = random.Random(8); k = saida((t - 6.3) / .5)
        for i in range(11):
            a = i / 11 * 6.283 + r.uniform(-.2, .2); L = r.uniform(120, 230) * k * cam[0]; p = (x + math.cos(a) * 70 * cam[0], y + math.sin(a) * 60 * cam[0]); q = (x + math.cos(a) * L, y + math.sin(a) * L)
            for cor, l in ((TINTA, 15), ((226, 250, 255), 7)):
                cv2.line(im, tuple(np.int32(p).tolist()), tuple(np.int32(q).tolist()), cor, l, cv2.LINE_AA)
                for f in (.55, .8):
                    b = (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
                    for sg in (-.8, .8): cv2.line(im, tuple(np.int32(b).tolist()), (int(b[0] + math.cos(a + sg) * L * .2), int(b[1] + math.sin(a + sg) * L * .2)), cor, l - 1, cv2.LINE_AA)

    def po(s, im, t):
        """cinza caindo"""
        if not 17.8 < t < 23: return
        r = random.Random(2); m = np.zeros((H, W), np.uint8)
        for i in range(120): f = (r.random() + t * r.uniform(.12, .3)) % 1; x = r.uniform(0, W) + 40 * math.sin(t * 2 + i); cv2.circle(m, (int(x), int(f * H)), r.choice([3, 4, 5, 8]), 255 if t > 18.2 else int(255 * (t - 17.8) / .4), -1, cv2.LINE_AA)
        tinge(im, m, (40, 38, 48))

    def pipo_cena(s, im, t, e, pal):
        """ela sobe na geleira para passar frio, adora o calorzinho da luta, e o vapor faz dela uma pipoca coberta de cinza"""
        x, y, esc = curva(t, [(0, (900, 1130, .36)), (2.95, (900, 1130, .36)), (3.2, (915, 860, .37), "o"), (5.9, (915, 850, .37)), (6.15, (180, 900, .37), "o"), (8.9, (180, 900, .37)), (9.15, (915, 900, .37), "o"), (12.25, (915, 900, .37)), (12.3, (905, 1330, .37)), (12.99, (905, 1330, .37)), (13.3, (900, 760, .40), "o"), (14.4, (905, 800, .40)), (15.6, (905, 860, .40)), (16.9, (905, 880, .40)), (17.3, (905, 700, .40), "o"), (18.2, (900, 1180, .40)), (22.7, (900, 1190, .40)), (23., (900, 1130, .36)), (24., (900, 1130, .36))]).tolist(); y += 8 * math.sin(math.pi * t); f, dtp, luz, tr = 0., -1., 1., 6 * math.sin(t * 60)
        if t < 3 or t >= 23: p = {"boca": "triste", "olhar": "esq", "palpebra": .2, "_arts": {"l": (34 + tr, -96), "r": (34 - tr, -96)}}; x += tr * .5   # com frio, abraçada nela mesma
        elif t < 6: p = {"boca": "sorriso", "olhar": "baixo", "_arts": {"l": (74, 20), "r": (74, 20)}}   # aquece as mãos
        elif t < 9: p = {"boca": "o", "olhar": "dir", "_arts": {"l": (50, -10), "r": (110, -20)}}
        elif t < 12.25: f = .25 + .4 * sm(9, 12, t); p = {"boca": "triste", "palpebra": .3, "olhar": "camera", "_arts": {"l": (150 + 3 * tr, -70), "r": (30, 0)}}   # agora está quente demais
        elif t < 13: p = {"boca": "o", "olhar": "esq", "_arts": {"l": (60, -10), "r": (60, -10)}}; luz = .75
        elif t < 14.4: f = 1.; p = {"boca": "o", "olhar": "esq", "_arts": {"l": (140 + tr, -30), "r": (140 - tr, -30)}}
        else: dtp = t - 14.4; p = {"boca": "o" if t < 15.6 or 17 <= t < 18.3 else "reta" if t < 20 else "sorriso_torto", "olhar": "baixo" if 15 < t < 15.6 else "camera" if t < 20 else "esq"}; luz = 1. if t < 17.8 else .74   # suja de cinza
        s.pipo2(im, x, y, esc, t, e, pal, p, f, dtp, luz=luz, aura_=None)
