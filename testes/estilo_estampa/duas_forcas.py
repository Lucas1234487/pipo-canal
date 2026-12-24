"""DUAS FORÇAS: luta dentro do Sol. Cada golpe é um passo do ciclo: a gravidade esmaga (o espaço dobra), o centro esquenta,
núcleos se fundem, a pressão empurra (ondas de calor), o Sol incha e esfria, a gravidade aperta de novo, e o equilíbrio volta."""
import math, random
import cairo, cv2, numpy as np
from estampa2 import Estampa2, ELIPSE
from estampa import W, H, TINTA_FPS, cl, sm, sma, saida, mola, curva, tinge, imprime, fundo_px, PIPO
from confronto import CREME
from boneco import Boneco
TINTA = (14, 10, 22); AMA = (255, 208, 0)

class DuasForcas(Estampa2):
    def __init__(s, cfg):
        super().__init__(cfg); s.g, s.p = Boneco("gravidade", 20), Boneco("pressao", 20); y, x = np.mgrid[0:H, 0:W].astype(np.float32); s.xx, s.yy = x, y

    # ---------- coreografia: (t, x, y, escala, ângulo, braço, clava ou esticada, cabeça, jeito). x, y = peito na tela
    BRIGA_G = [(0, 290, 650, .78, 10, 0, 0, 0), (2.5, 290, 650, .78, 10, 0, 0, 0), (3.2, 190, 560, .86, -10, -26, -18, -10), (3.36, 185, 555, .86, -11, -28, -18, -10), (3.5, 255, 700, .98, 26, 98, 165, 14, "i"), (4.2, 262, 715, .99, 28, 101, 167, 15), (5.0, 280, 670, .9, 18, 20, 20, 8), (7.8, 330, 700, .98, 24, 34, 24, 14),
        (8.5, 325, 695, .97, 23, 30, 22, 13), (8.62, 215, 590, .88, 0, -12, -22, -20, "o"), (8.92, 285, 640, .88, 12, 6, 0, 0), (9.0, 285, 640, .88, 12, 6, 0, 0), (9.12, 180, 570, .85, -6, -22, -28, -24, "o"), (9.42, 250, 610, .85, 6, 0, 0, -4), (9.5, 250, 610, .85, 6, 0, 0, -4), (9.62, 150, 540, .82, -12, -32, -34, -28, "o"), (10.3, 215, 600, .80, 0, -8, -10, -8), (10.5, 230, 610, .80, 2, -4, -6, -4),
        (10.64, 120, 400, .74, -36, -56, -66, -42, "o"), (11.8, 105, 385, .72, -30, -42, -44, -30), (13.2, 170, 520, .76, -8, -8, -8, -4), (14.1, 175, 500, .92, -14, -34, -24, -10), (14.36, 170, 492, .93, -15, -36, -25, -11), (14.5, 255, 720, 1.06, 30, 104, 168, 16, "i"), (15.4, 262, 735, 1.07, 32, 106, 169, 17), (15.98, 260, 710, 1.0, 26, 90, 155, 14),
        (16.0, 235, 610, .92, -6, -28, -20, -8), (16.98, 220, 595, .93, -9, -34, -24, -10), (17.0, 240, 650, 1.0, 20, 86, 150, 12), (17.9, 262, 690, 1.0, 24, 92, 156, 12), (18.6, 285, 650, .84, 12, 4, 4, 2), (18.9, 270, 630, .84, 6, -14, -10, -6), (19.0, 300, 670, .86, 18, 56, 60, 8, "i"), (19.5, 290, 655, .82, 12, 4, 4, 2), (20.0, 290, 650, .80, 10, 0, 0, 0), (20.12, 250, 610, .79, 2, -12, -14, -12, "o"), (20.7, 288, 648, .79, 10, 0, 0, 0), (20.9, 275, 635, .80, 6, -10, -8, -4), (21.0, 298, 664, .81, 15, 34, 36, 5, "i"), (21.5, 290, 650, .79, 11, 2, 2, 0), (22.0, 290, 650, .78, 10, 0, 0, 0), (22.12, 272, 632, .78, 6, -6, -8, -6, "o"), (22.6, 290, 650, .78, 10, 0, 0, 0), (24, 290, 650, .78, 10, 0, 0, 0)]
    BRIGA_P = [(0, 775, 1430, .9, 0, 0, 1, 0), (3.5, 775, 1430, .9, 0, 0, 1, 0), (3.64, 830, 1590, .80, 10, -45, .88, 20, "o"), (4.6, 815, 1550, .83, 7, -22, .9, 14), (5.4, 800, 1520, .86, 6, 58, .74, 10), (7.9, 800, 1500, .97, 7, 74, .68, 10), (8.36, 805, 1505, .98, 9, 82, .66, 12), (8.5, 740, 1400, 1.02, -5, 36, 1.25, -12, "i"), (8.66, 742, 1403, 1.02, -5, 38, 1.22, -12), (8.88, 795, 1490, .99, 8, 80, .68, 10), (9.0, 735, 1392, 1.03, -6, 34, 1.28, -12, "i"), (9.16, 737, 1395, 1.03, -6, 36, 1.25, -12), (9.38, 800, 1495, 1.0, 9, 82, .66, 11), (9.5, 730, 1385, 1.04, -7, 32, 1.3, -14, "i"), (9.68, 732, 1388, 1.04, -7, 34, 1.26, -13), (10.1, 835, 1570, 1.0, 15, 88, .62, 15), (10.36, 840, 1580, 1.0, 16, 90, .60, 16),
        (10.5, 650, 1230, 1.12, -14, 32, 1.5, -18, "i"), (11.6, 642, 1218, 1.12, -15, 30, 1.48, -18), (12.2, 700, 1330, 1.04, -8, 12, 1.2, -8), (13.6, 795, 1490, .90, 7, -62, .92, 22), (14.5, 800, 1500, .89, 8, -64, .92, 23), (14.64, 860, 1660, .78, 16, -92, .85, 32, "o"), (15.98, 845, 1610, .82, 11, -40, .86, 20), (16.0, 825, 1545, .92, 10, 78, .68, 10), (16.98, 830, 1550, .93, 11, 86, .62, 12), (17.0, 720, 1385, 1.04, -6, 36, 1.3, -12), (17.9, 700, 1360, 1.05, -8, 33, 1.36, -13), (18.6, 770, 1425, .93, 0, 6, 1, 0), (19.0, 772, 1428, .92, 0, 4, 1, 0), (19.12, 805, 1500, .88, 6, -20, .94, 12, "o"), (19.7, 778, 1435, .91, 1, 40, .8, 4), (19.9, 782, 1440, .91, 2, 62, .74, 6), (20.0, 740, 1390, .95, -5, 26, 1.18, -10, "i"), (20.6, 772, 1428, .91, 0, 4, 1, 0), (21.0, 775, 1430, .9, 0, 0, 1, 0), (21.12, 792, 1465, .89, 3, -10, .97, 6, "o"), (21.7, 776, 1432, .9, 0, 30, .86, 2), (21.9, 778, 1435, .9, 1, 44, .82, 3), (22.0, 758, 1412, .92, -3, 16, 1.1, -5, "i"), (22.6, 775, 1430, .9, 0, 0, 1, 0), (24, 775, 1430, .9, 0, 0, 1, 0)]
    SOL_R = [(0, 1.), (3.46, 1.), (3.6, .60, "o"), (4.8, .62), (7.9, .50), (8.5, .52), (8.62, .74, "o"), (9., .70), (9.12, .88, "o"), (9.5, .84), (9.62, 1.04, "o"), (10.48, .98), (10.64, 1.46, "o"), (12., 1.56), (13.9, 1.44), (14.48, 1.40), (14.62, .66, "o"), (15.98, .58), (16., .34), (16.98, .22), (17., .5), (17.25, 1.32, "o"), (17.8, .84), (18.3, 1.12), (18.95, 1.), (19.12, .84, "o"), (19.9, .94), (20.12, 1.14, "o"), (20.9, 1.04), (21.12, .93, "o"), (21.9, .98), (22.12, 1.05, "o"), (22.7, 1.), (24, 1.)]
    CALOR = [(0, 0.), (3.5, 0.), (4.8, .15), (7.8, 1.), (10.5, 1.), (12., .5), (13.8, -1.), (14.5, -1.), (15.6, .3), (17., .6), (19., 0.), (24, 0.)]
    ATAQUES = [(3.5, "g", 1.), (8.5, "p", .55), (9., "p", .65), (9.5, "p", .8), (10.5, "p", 1.2), (14.5, "g", 1.15), (17., "x", 1.3), (19., "g", .5), (20., "p", .5), (21., "g", .3), (22., "p", .3)]

    def trava(s, t):
        """parada de impacto: a pose congela por um instante quando o golpe entra, e isso dá peso"""
        for g, _, f in s.ATAQUES:
            h = .10 * min(1., f)
            if g <= t < g + h: return g + (t - g) * .12
            if g + h <= t < g + h * 2.4: u = (t - g - h) / (h * 1.4); return g + h * .12 + (h * 2.4 - h * .12) * u
        return t

    def pose(s, K, t, tremor):
        v = curva(t, [(k[0], k[1:8], *k[8:]) for k in K]).tolist(); v[0] += tremor * math.sin(t * 71); v[1] += tremor * math.sin(t * 83 + 1); return v

    # ---------- poderes
    def espaco(s, im, t, puxao, cor, so):
        """o espaço como malha que afunda na direção do Sol: o poder da gravidade"""
        if puxao < .03: return
        cx, cy, R = so; m = np.zeros((H, W), np.uint8); u = np.linspace(-200, H + 200, 90)
        def afunda(x, y): dx, dy = x - cx, y - cy; d = np.hypot(dx, dy) + 1; k = 1 - puxao * .75 * np.exp(-(d / 520) ** 2); return cx + dx * k, cy + dy * k
        for q in range(-180, W + 200, 90): x, y = afunda(np.full_like(u, q), u); cv2.polylines(m, [np.int32(np.c_[x, y] * 8)], False, 255, 5, cv2.LINE_AA, 3)
        u = np.linspace(-200, W + 200, 70)
        for q in range(-180, H + 200, 90): x, y = afunda(u, np.full_like(u, q)); cv2.polylines(m, [np.int32(np.c_[x, y] * 8)], False, 255, 5, cv2.LINE_AA, 3)
        tinge(im, (m * min(1., puxao * 1.6)).astype(np.uint8), cor)

    def suga(s, im, k, so):
        """a imagem inteira é puxada para o Sol"""
        if k < .02: return im
        q = 4; cx, cy, _ = so; y, x = np.mgrid[0:H // q, 0:W // q].astype(np.float32) * q; dx, dy = x - cx, y - cy; f = 1 + k * np.exp(-((dx * dx + dy * dy) / (2 * 430. ** 2))); return cv2.remap(im, cv2.resize((cx + dx * f).astype(np.float32), (W, H)), cv2.resize((cy + dy * f).astype(np.float32), (W, H)), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def calorao(s, im, t, so):
        """ondas de calor em anel denteado: o poder da pressão"""
        cx, cy, _ = so
        for g, q, f in s.ATAQUES:
            if q == "g": continue
            for n in range(1 + int(f > .7) + int(f > 1.1)):
                d = (t - g - n * .13) / .75
                if not 0 < d < 1: continue
                R = 120 + 1250 * saida(d * .9); an = np.linspace(0, 6.283, 181)[:-1]; w = R * (1 + .045 * np.where(np.arange(180) % 9 < 5, 1, -1) + .02 * np.sin(an * 7 + t * 9)); esp = 95 * f ** .5 * (1 - d) + 6; P = lambda k: np.int32(np.c_[cx + np.cos(an) * (w + k), cy + np.sin(an) * (w + k)])
                for ex, cor in ((9, TINTA), (0, (232, 52, 14)), (-esp * .3, (255, 150, 0)), (-esp * .62, (255, 226, 90))):
                    m = np.zeros((H, W), np.uint8); cv2.polylines(m, [P(-max(0, -ex) * .5)], True, 255, max(1, int(esp + (18 if ex > 0 else 2 * min(0, ex)))), cv2.LINE_AA); tinge(im, m, cor)

    def estrela(s, im, x, y, R, seed, cor):
        """marca de impacto: estrela de pontas tortas em três tintas"""
        if R < 8: return
        r = random.Random(seed); n = 26; a0 = r.uniform(0, 6); k = [(r.uniform(.85, 1.25) if j % 2 == 0 else r.uniform(.38, .55)) for j in range(n)]
        for e, c in ((1.16, TINTA), (1., cor), (.62, CREME)): m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32([(x + math.cos(a0 + j / n * 6.283) * R * k[j] * e, y + math.sin(a0 + j / n * 6.283) * R * k[j] * e) for j in range(n)])], 255, cv2.LINE_AA); tinge(im, m, c)

    def cacos(s, im, x, y, t, g, f, pal):
        d = t - g
        if not 0 < d < .9: return
        r = random.Random(int(g * 10))
        for j in range(int(9 * f) + 3): an = r.uniform(0, 6.283); v = r.uniform(500, 1500) * f ** .5; s.cola(im, s.ped[r.randrange(9)], x + math.cos(an) * (190 + v * d), y + math.sin(an) * (190 + v * d) + 900 * d * d, r.uniform(.16, .4) * (1 - d * .6), r.uniform(0, 360) + 500 * d, pal)

    def nucleos(s, im, t, so):
        """no miolo do Sol: dois núcleos de hidrogênio (+) correm um para o outro e se fundem no golpe"""
        cx, cy, R = so; hs = [g for g, q, _ in s.ATAQUES if q == "p" and 8 < g < 10]; ini = 7.3
        if not ini < t < 10.1: return
        J = max(R * .74, 118) * saida((t - ini) / .3) * (1 - sm(9.9, 10.1, t)); m = np.zeros((H, W), np.uint8); c = (int(cx), int(cy)); cv2.circle(m, c, int(J + 9), 255, -1, cv2.LINE_AA); tinge(im, m, CREME); m[:] = 0; cv2.circle(m, c, int(J), 255, -1, cv2.LINE_AA); tinge(im, m, TINTA); jan = m
        prox = next((h for h in hs if h > t), None); ult = next((h for h in hs[::-1] if h <= t), None)
        def bola(x, y, r, cor, mais=1):
            for ex, co in ((6, CREME), (0, cor)): z = np.zeros((H, W), np.uint8); cv2.circle(z, (int(x), int(y)), int(r + ex), 255, -1, cv2.LINE_AA); tinge(im, cv2.min(z, jan), co)
            z = np.zeros((H, W), np.uint8); [(cv2.line(z, (int(x - r * .5 + o), int(y)), (int(x + r * .5 + o), int(y)), 255, max(3, int(r * .22)), cv2.LINE_AA), cv2.line(z, (int(x + o), int(y - r * .5)), (int(x + o), int(y + r * .5)), 255, max(3, int(r * .22)), cv2.LINE_AA)) for o in ([0] if mais == 1 else [0])]; tinge(im, cv2.min(z, jan), CREME)
        rb = J * .24
        if ult is not None and t - ult < .26: d = (t - ult) / .26; s.estrela(im, cx, cy, J * (1.5 - .5 * d), int(ult * 10), (255, 226, 60)); bola(cx, cy, rb * 1.35, (255, 120, 0))
        elif prox is None: bola(cx, cy, rb * 1.35, (255, 120, 0))
        else: u = 1 - cl((prox - t) / (.5 if ult else 1.1)); k = 1 - u ** 2.2; gir = .5 + 1.4 * u; ox, oy = math.cos(gir) * J * .72 * k, math.sin(gir) * J * .72 * k; bola(cx - ox, cy - oy, rb, (226, 40, 20)); bola(cx + ox, cy + oy, rb, (226, 40, 20))

    # ---------- o Sol
    def sol(s, im, t, r, pal, bat, breu=False, cx=540., cy=960., calor=0.):
        """disco de gravura com grãos que borbulham e coroa de labaredas; achata na direção de quem aperta"""
        R = 205 * r * (1 + .03 * bat); u = math.radians(52); ach = 1 - .16 * max(0, 1 - r); dx, dy = s.xx - cx, s.yy - cy; a = (dx * math.cos(u) + dy * math.sin(u)) / ach; b = (-dx * math.sin(u) + dy * math.cos(u)) * ach ** .5
        q, f = max(0, calor), max(0, -calor); mis = lambda c0, c1, c2: tuple(int(c0[i] * (1 - q - f) + c1[i] * q + c2[i] * f) for i in range(3)); A1, A2, D0, D1, D2 = mis((232, 60, 20), (255, 150, 0), (120, 16, 20)), mis(AMA, (255, 255, 236), (214, 70, 24)), mis((255, 236, 150), (255, 255, 250), (236, 120, 50)), mis((255, 150, 0), (255, 220, 70), (190, 44, 20)), mis((222, 46, 16), (255, 150, 0), (110, 14, 20))   # quente fica branco, frio fica vermelho escuro
        y0, y1 = int(max(0, cy - R * 2.4)), int(min(H, cy + R * 2.4)); a, b = a[y0:y1], b[y0:y1]; d = np.sqrt(a * a + b * b); an = np.arctan2(b, a); w = 2 * math.pi / s.T; tk = int(t * TINTA_FPS) / TINTA_FPS; roi = im[y0:y1]
        if breu:
            m = (np.clip((R - d) * .8 + .5, 0, 1) * 255).astype(np.uint8); tinge(roi, cv2.dilate(m, ELIPSE(9)), (96, 34, 8)); tinge(roi, m, (255, 170, 40)); tinge(roi, (np.clip((R * .55 - d) * .8 + .5, 0, 1) * 255).astype(np.uint8), (255, 244, 200)); return (cx, cy, R)
        lb = np.abs(((an * 14 / (2 * math.pi) + .35 * np.sin(d * .02 - w * 16 * tk)) % 1) - .5) * 2; lb2 = np.abs(((an * 14 / (2 * math.pi) + .5 - .35 * np.sin(d * .022 - w * 13 * tk)) % 1) - .5) * 2; pul = 1 + .22 * bat
        for L, k, cor in ((lb2, 1.62, TINTA), (lb2, 1.55, A1), (lb, 1.44, TINTA), (lb, 1.37, A2)): tinge(roi, (np.clip((R * (1.06 + (k * pul - 1.06) * L ** 1.4) - d) * .8 + .5, 0, 1) * 255).astype(np.uint8), cor)
        m = (np.clip((R - d) * .8 + .5, 0, 1) * 255).astype(np.uint8); tinge(roi, cv2.dilate(m, ELIPSE(8)), TINTA); tinge(roi, m, D0)
        z = R / 205; px, py = (a / z * 1.1 + 256).astype(np.float32), (b / z * 1.1 + 256).astype(np.float32); n1 = cv2.remap(s.nz2, (px + 512 * 2 * tk / s.T) % 512, py % 512, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); n2 = cv2.remap(s.nz, px % 512, (py + 512 * 2 * tk / s.T) % 512, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        v = n1 * .6 + n2 * .6; rel = np.clip(d / max(R, 1), 0, 1); tom = np.clip((v - .52) * 620 + (rel ** 3) * 150, 0, 255); dt = s.dots[y0:y1]; tinge(roi, np.where(dt < tom, m, 0).astype(np.uint8), D1); tinge(roi, np.where(dt < tom - 130, m, 0).astype(np.uint8), D2); ri = (np.abs(((v * 7) % 1) - .5) < .07 + .08 * rel) & (rel > .25); tinge(roi, np.where(ri, m, 0).astype(np.uint8), TINTA)
        nu = (np.clip((R * .30 * (1 + .1 * bat) - d) * .8 + .5, 0, 1) * 255).astype(np.uint8); tinge(roi, cv2.dilate(nu, ELIPSE(6)), TINTA); tinge(roi, nu, (255, 255, 246)); return (cx, cy, R)

    def setas(s, im, sol, t, dentro, forca):
        """setas em volta toda: a gravidade aponta para o centro, a pressão para fora"""
        cx, cy, R = sol; n = 10; m0, m1 = np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8); f = (t / s.batida) % 1
        if forca < .1: return
        for i in range(n):
            u = (i + (0 if dentro else .5)) / n * 6.283 + .15; e = 1 - (1 - f) ** 3; b = R * 1.62 + 70 - 60 * e if dentro else R * 1.25 + 90 * e; c, z = math.cos(u), math.sin(u); sg = -1 if dentro else 1; q = 1.15 * forca
            P = [(sg * 46, 0), (-sg * 4, 34), (-sg * 4, 13), (-sg * 46, 13), (-sg * 46, -13), (-sg * 4, -13), (-sg * 4, -34)]; pt = np.array([(cx + c * (b + x * q) - z * y * q, cy + z * (b + x * q) + c * y * q) for x, y in P]); cv2.fillPoly(m1, [np.int32(pt * 16)], 255, cv2.LINE_AA, 4)
        m0 = cv2.dilate(m1, ELIPSE(8)); tinge(im, m0, TINTA); tinge(im, m1, (92, 140, 255) if dentro else (255, 236, 200))

    def quadro(s, i):
        t = i / s.c["fps"]; a = s.at; S, X = a["silencio"], a["explode"]; ato = [q for q in s.c["atos"] if q["t"] <= t + 1e-6][-1]; nome = ato["nome"]; dt = t - ato["t"]; breu = nome == "silencio"; pal = s.pal[ato["paleta"]]; tp = s.trava(t)
        bat = 0. if breu else math.exp(-((t / s.batida) % 1) * 5); g, zz, tr = s.golpe_cam(t); u = t * 13; q = int(u); u -= q; r0, r1 = random.Random(q), random.Random(q + 1); tr = 0. if breu else (1.5 + tr) * min(1., (s.T - t) / .3); dx, dy = [(r0.uniform(-1, 1) * (1 - u) + r1.uniform(-1, 1) * u) * tr for _ in range(2)]
        e = {"ato": ato, "bat": bat, "cam": (1., 505, 640, dx, dy), "pulo": 0. if breu else 1.}; r = float(curva(tp, s.SOL_R)); cal = float(curva(t, s.CALOR)); im = np.zeros((H, W, 3), np.uint8); rot = (int(t * 12) / 12 * 14 / s.T) % 1.; az, la = s.pal["azul"], s.pal["fogo"]; so = (540. + dx * .5, 960. + dy * .5, 205 * r)
        junto = 8 * sm(17.2, 17.8, t) * (1 - sm(18.2, 18.6, t)); vg = s.pose(s.BRIGA_G, tp, 5 * sm(5.2, 7.8, t) * (t < 8.5) + junto); vp = s.pose(s.BRIGA_P, tp, 9 * sm(5.2, 7.9, t) * (t < 8.5) + junto + 5 * breu * (t - S))
        rsp = math.sin(2 * math.pi * round(s.T) * t / s.T); pg = ((785, 640), (vg[0] + dx, vg[1] + dy + 7 * rsp), vg[2], vg[3]); ag = {"bracos": vg[4] + 2 * rsp, "clava": vg[5], "cabeca": vg[6]}; pp = ((850, 900), (vp[0] - dx, vp[1] - dy - 7 * rsp), vp[2], vp[3]); ap = {"braco": vp[4] + 2 * rsp, "cabeca": vp[6]}; ep = {"braco": vp[5]}
        def bg(x, y): x, y = np.asarray(x, float), np.asarray(y, float); k = np.exp(-(((x - 780) / 160) ** 2 + ((y - 800) / 180) ** 2)); return x + (x - 780) * .06 * k * rsp, y
        w = 2 * math.pi * round(s.T) / s.T
        def bp(x, y): x, y = np.asarray(x, float), np.asarray(y, float); k = np.exp(-(((x - 850) / 190) ** 2 + ((y - 900) / 190) ** 2)); n = sma(1130, 1290, x) * sma(780, 860, y); return x + (x - 850) * (.07 * rsp + .10 * max(0, cal) * (t < 10.5)) * k + n * 16 * np.sin(y * .03 - w * t), y + n * 12 * np.sin(x * .04 + w * t)
        tg = s.g.monta(pg, ag, {}, bg, ["clava", "tronco", "cabeca", "bracos"]); tpx = s.p.monta(pp, ap, ep, bp, ["tronco", "cabeca", "braco"]); mg, mp = tg[..., 2], tpx[..., 2]; pont = s.g.onde("clava", 420, 440, pg, ag, {}, bg); punho = s.p.onde("braco", 386, 420, pp, ap, ep, bp)
        if breu:
            fundo_px(im, s.ang, s.dist, s.dots_f, (7, 5, 12), (7, 5, 12), 14., 0., 0, 330., 0.); z0 = np.zeros((H, W), np.uint8); imprime(im, tpx, mp, s.dots, (84, 40, 22), TINTA, (46, 22, 14), 1.1, z0, CREME); imprime(im, tg, mg, s.dots, (38, 46, 88), TINTA, (20, 25, 52), 1.1, z0, CREME); s.sol(im, t, r * (1 + .2 * math.exp(-((t - S) % .5) * 9)), pal, 0, True, cx=so[0], cy=so[1], calor=0.); s.pipo_cena(im, t, e, pal, so); return s.fecha(im, t, e, pal, (7, 5, 12))
        gan = float(curva(tp, [(0, 0), (3.46, 0), (3.6, .75, "o"), (7.9, .55), (8.62, .2, "o"), (9.62, -.2, "o"), (10.48, -.1), (10.64, -.95, "o"), (12, -.9), (14.48, -.2), (14.62, .9, "o"), (15.98, .7), (17., 0), (19., 0), (19.12, .3, "o"), (20., .1), (20.12, -.3, "o"), (21., 0), (24, 0)]))
        fundo_px(im, s.ang, s.dist, s.dots_f, az["tecido"], az["raio"], 14., rot, 0, 330. - 90 * bat, .2); puxao = .30 + .7 * max([f * math.exp(-(t - g_) * 1.6) for g_, q_, f in s.ATAQUES if q_ in "gx" and t >= g_] + [0]) + .35 * sm(5, 7.8, t) * (t < 8.5) - .25 * (10.5 < t < 13.5); s.espaco(im, t, min(1.15, max(0, puxao)), (84, 128, 255), so)
        o = np.zeros_like(im); fundo_px(o, s.ang, s.dist, s.dots_f, la["tecido"], la["raio"], 14., (1 - rot) % 1, 0, 330. - 90 * bat, .2); rr = random.Random(int(t * 8)); xs = np.linspace(-60, W + 60, 26); ys = [1400 - .78 * x + 400 * gan + rr.uniform(-24, 24) + (32 if j % 2 else -32) for j, x in enumerate(xs)]; mk = np.zeros((H, W), np.uint8); cv2.fillPoly(mk, [np.int32(np.r_[np.c_[xs, ys], [[W + 60, H + 1200], [-60, H + 1200]]])], 255, cv2.LINE_AA); im = np.where(mk[..., None] > 127, o, im); pl = np.int32(np.c_[xs, ys]); ln = np.zeros((H, W), np.uint8)
        wd = ato["palavra"]; y = ato.get("y", 240) + dy * .4; m = None
        if wd: m = s.tela_letras(wd, t, e, y, dt if ato["t"] and nome != "volta" else 9., dt if nome == "explode" else None, .3); s.eco_letras(im, m, pal["eco"], 3, 50 + 50 * bat, y)
        resp = 1.1 + .5 * bat; fg = 1.1 + 1.6 * max([f * math.exp(-(t - g_ + .5) * 1.5) for g_, q_, f in s.ATAQUES if q_ in "gx" and t >= g_ - .5] + [0]); fp = 1.1 + 1.5 * max([f * math.exp(-(t - g_ + .5) * 1.5) for g_, q_, f in s.ATAQUES if q_ in "px" and t >= g_ - .5] + [0]) + 1.6 * sm(5, 7.8, t) * (t < 8.5) - .7 * sm(12.4, 13.6, t) * (t < 15.9)
        for tx, mm, p_, f_, paa, sg in ((tg, mg, pg, fg, az, -1), (tpx, mp, pp, max(.3, fp), la, 1)):
            tc = np.where((tx[..., 0] < 100) & (mm > 127), 255, 0).astype(np.uint8); s.aura(im, mm, t, dict(e, pw=1.3 * f_), paa); k = (.05 + .05 * bat) * f_
            for j in range(2, 0, -1): f, tt = [(paa["aura"][1], paa["aura"][0]), (paa["spot"], TINTA)][j - 1]; s.fantasma(im, mm, tc, 1 + k * j, p_[1][0], p_[1][1], sg * 170 * k * j, sg * 110 * k * j, f, tt, TINTA)
            s.aneis(im, mm, t, CREME, 50 + 55 * f_, 42)
        cv2.polylines(ln, [pl], False, 255, int(28 + 14 * bat), cv2.LINE_AA); tinge(im, ln, TINTA); ln[:] = 0; cv2.polylines(ln, [pl], False, 255, int(10 + 12 * bat), cv2.LINE_AA); tinge(im, ln, CREME)
        if m is not None: s.cheia_letras(im, m, pal["palavra"], y, pal)
        s.calorao(im, t, so)
        # Sol atrás dos dois: os golpes chegam nele e passam por cima
        s.sol(im, t, r, pal, bat, cx=so[0], cy=so[1], calor=cal); s.nucleos(im, t, so); s.setas(im, so, t, True, max(cl(gan * 1.5), .9 * sm(18.4, 18.9, t) * (1 - sm(22.4, 22.6, t)))); s.setas(im, so, t, False, max(cl(-gan * 1.5), .9 * sm(18.4, 18.9, t) * (1 - sm(22.4, 22.6, t))))
        def corpo(tx, mm, paa):
            rb = cv2.dilate(mm, ELIPSE(8)); tinge(im, cv2.dilate(rb, ELIPSE(4)), TINTA); tinge(im, rb, CREME); de = cv2.GaussianBlur(cv2.resize(mm, (W // 4, H // 4)), (0, 0), 3.4); luz = np.clip((cv2.resize(255 - de, (W, H)).astype(np.float32) - 40) * 1.7, 0, 255).astype(np.uint8); imprime(im, tx, mm, s.dots, CREME, TINTA, paa["spot"], resp, luz, paa["aura"][1])
        if nome == "explode" and dt < 1.6:
            L = [np.zeros((H, W), np.uint8) for _ in range(3)]; tk = int(dt * 3); q = random.Random(tk + 9); fo = (1 - sm(.8, 1.6, dt)) * (1 - .6 * (dt * 3 % 1)); [s.raios_tinta(*L, (540, 960), (540 + math.cos(n) * 1500, 960 + math.sin(n) * 1500), tk * 11 + j, 44 * fo + 3, .13, 2) for j in range(8) for n in [(j + q.random() * .7) / 8 * 6.283]]; tinge(im, L[0], TINTA); tinge(im, L[1], CREME); tinge(im, L[2], (255, 255, 255))
        frente_p = 8.2 < t < 13.6 or 19.6 < t < 20.8
        for w_ in ("gp" if frente_p else "pg"): (corpo(tpx, mp, la), s.base(im, pp, t, la, 1)) if w_ == "p" else (corpo(tg, mg, az), s.base(im, pg, t, az, -1))
        # rastro da clava e do punho, estrela no contato, cacos
        for g_, q_, f in s.ATAQUES:
            d = t - g_
            if -.13 < d < .1 and q_ in "gx":
                pt = []; v1 = np.array(s.pose(s.BRIGA_G, g_, 0)); v0 = np.array(s.pose(s.BRIGA_G, g_ - .135, 0)); fim = 1. if d >= 0 else ((d + .135) / .135) ** 3
                for h in np.linspace(max(0, fim - .62), fim, 25): v = v0 * (1 - h) + v1 * h; pt.append(s.g.onde("clava", 420, 440, ((785, 640), (v[0], v[1]), v[2], v[3]), {"bracos": v[4], "clava": v[5], "cabeca": 0}, {}, bg))
                for lg, co in ((74, TINTA), (56, az["aura"][1]), (26, CREME)): z = np.zeros((H, W), np.uint8); [cv2.line(z, tuple(np.int32(pt[k])), tuple(np.int32(pt[k + 1])), 255, max(2, int(lg * (k + 1) / 25)), cv2.LINE_AA) for k in range(24)]; tinge(im, z, co)
            if 0 <= d < .28:
                k = (1 - d / .28) ** .6 * f ** .5; tk = int(g_ * 10)
                if q_ in "gx": s.estrela(im, 540 + 90 * r, 960 - 120 * r, 230 * k, tk, (130, 190, 255))
                if q_ in "px":
                    alvo = (punho[0], punho[1]) if g_ in (10.5, 20., 22.) else (vg[0] + 70, vg[1] - 30); s.estrela(im, *alvo, (260 if g_ == 10.5 else 190) * k, tk + 1, (255, 170, 0))
            s.cacos(im, 540, 940, t, g_, f, pal)
        s.pipo_cena(im, t, e, pal, so); im = s.suga(im, .42 * max([f * math.sin(min(1, (t - g_) / .1) * 1.57) * math.exp(-(t - g_) * 4.5) for g_, q_, f in s.ATAQUES if q_ in "g" and t >= g_] + [0]), so)
        q = i - round(X * s.c["fps"]); im = s.ondas(im, t, [(g_, f) for g_, q_, f in s.ATAQUES if q_ in "px" and f >= .5])
        if q in (0, 1): im = s.impacto(im, mg, q)
        im = s.gira(im, g, zz); return s.fecha(im, t, e, pal, (230, 224, 210) if q in (0, 1) else None)

    def base(s, im, p, t, paa, sg):
        """nuvem de tinta que esconde a cintura das duas figuras"""
        bi = s.g if sg < 0 else s.p; pts = [(690 + k * 55, 1040) for k in range(6)] if sg < 0 else [(600 + k * 85, 1225) for k in range(7)]; m = np.zeros((H, W), np.uint8); r = random.Random(6); w = 2 * math.pi / s.T
        for k, (x, y) in enumerate(pts): cx, cy = [float(v) for v in bi.ponto(x, y, p, lambda a, b: (a, b))]; R = (88 if sg < 0 else 104) * p[2] * (1 + .10 * math.sin(w * 6 * t + k * 1.9)) * r.uniform(.85, 1.2); cv2.circle(m, (int(cx), int(cy)), int(R), 255, -1, cv2.LINE_AA)
        tinge(im, cv2.dilate(m, ELIPSE(8)), TINTA); tinge(im, m, paa["aura"][1]); h = cv2.warpAffine(m, np.float32([[1, 0, 14], [0, 1, 20]]), (W, H)); tinge(im, np.where((s.dots_f < 150) & (h < 128), m, 0).astype(np.uint8), CREME)

    def pipo_cena(s, im, t, e, pal, so):
        """a juíza: aponta quem acertou, é puxada pela gravidade, empurrada pelo calor, e no empate cochila"""
        a = s.at; S, X = a["silencio"], a["explode"]; x, y, esc = 158., 1398. + 9 * math.sin(2 * math.pi * t / 2), .35; f, luz = 0., 1.; L, R_, B = (150, -60), (20, 0), (12, 0); dorme = 20.8 < t < s.T - .8
        ult = next((q for q in s.ATAQUES[::-1] if q[0] <= t), None); d = t - ult[0] if ult else 9
        if ult and d < 1.: k = ult[2] * math.exp(-d * 4) * math.sin(min(1, d / .08) * 1.57); x, y = x + (60 if ult[1] == "g" else -55) * k, y - (50 if ult[1] == "g" else -30) * k; f = min(1., k)
        if S <= t < X: p = {"boca": "o", "olhar": "camera", "_arts": {"l": (60, -10), "r": (60, -10)}}; luz = .8
        elif dorme: p = {"boca": "reta", "_pisca": 1., "_arts": {"l": B, "r": B}}
        elif t >= 18.4 and t < 20.8: p = {"boca": "reta", "olhar": "camera", "_arts": {"l": L, "r": L}}
        elif ult and d < 1.6: p = {"boca": "o", "olhar": "cima" if ult[1] == "g" else "dir", "_arts": {"l": L if ult[1] == "g" else R_, "r": R_ if ult[1] == "g" else L}}
        else: p = {"boca": "reta", "olhar": "dir" if int(t) % 2 else "cima", "_arts": {"l": R_, "r": R_}}
        def apito(c): c.set_line_width(7); c.set_source_rgb(.06, .04, .09); c.rectangle(-6, -38, 58, 24); c.stroke_preserve(); c.set_source_rgb(.36, .55, 1); c.fill(); c.arc(62, -18, 24, 0, 6.3); c.stroke_preserve(); c.set_source_rgb(.36, .55, 1); c.fill(); c.arc(62, -18, 8, 0, 6.3); c.set_source_rgb(.06, .04, .09); c.fill()
        if dorme:
            z = np.zeros((H, W), np.uint8); q = (t % 1.5) / 1.5
            for k in range(3): u = (q + k / 3) % 1; o = (x + 60 + 60 * u, y - 190 - 120 * u); h = 14 + 20 * u; cv2.polylines(z, [np.int32([(o[0], o[1]), (o[0] + h, o[1]), (o[0], o[1] + h), (o[0] + h, o[1] + h)])], False, 255, 7, cv2.LINE_AA)
            tinge(im, cv2.dilate(z, ELIPSE(5)), TINTA); tinge(im, z, CREME)
        s.pipo2(im, x, y, esc, t, e, pal, p, f, luz=luz, chapeu=None if dorme else apito)
