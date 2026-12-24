"""CORPO x VÍRUS. Cadeia: 1 o vírus entra na célula e a faz fabricar cópias; 2 a primeira defesa engole o que consegue;
3 ela não reconhece esse vírus, e ele passa; 4 em dias o corpo acha o anticorpo que encaixa; 5 travado pelos espinhos, o vírus não entra na célula e é engolido; 6 fica a memória."""
import math, random
import cv2, numpy as np
from cena import *
from corpo import Tronco, musculos, braco, ik, V3

VIR = dict(base=(30, 14, 48), meio=(132, 22, 140), tinta=(10, 4, 20), q0=(150, 220, 30), q1=(232, 255, 150), modo=1)
GUA = dict(base=(250, 244, 228), meio=(110, 200, 214), tinta=(12, 26, 56), q0=(214, 120, 0), q1=(255, 214, 60), modo=0)
OURO = dict(base=(255, 226, 90), meio=(255, 160, 0), tinta=(70, 26, 8), q0=(0, 0, 0), q1=(0, 0, 0), modo=0)
CHAO = 1490

class CorpoVirus(Batalha):
    PLANOS = [(0, .95, (1., 540, 900), (1.12, 580, 960), 0, 0), (.95, 2., (1.55, 740, 1190), (1.75, 770, 1210), 0, 1), (2., 4., (1.06, 540, 930), (1., 540, 900), .25, 0), (4., 4.95, (1., 560, 900), (1.05, 580, 910), 0, 0), (4.95, 6., (1.55, 800, 1170), (1.7, 800, 1180), 0, 1), (6., 6.95, (1.3, 560, 930), (1.45, 560, 920), .2, 1),
        (6.95, 7.45, (1.35, 640, 900), (1.2, 640, 880), .2, 1), (7.45, 8., (1.15, 640, 940), (1.1, 640, 940), 0, 0), (8., 8.5, (1.05, 450, 800), (1.2, 450, 830), .45, 0), (8.5, 9.5, (.86, 540, 900), (.95, 540, 890), 0, 0), (9.5, 12.25, (1., 540, 900), (1.1, 520, 920), .15, 1), (12.25, 12.62, (2.3, 560, 660), (2.45, 560, 660), 0, 0), (12.62, 13., (1., 540, 900), (1.05, 540, 900), 0, 0),
        (13., 13.45, (.9, 540, 890), (1., 540, 900), 0, 0), (13.45, 13.95, (1.5, 400, 800), (1.62, 390, 780), 0, 0), (13.95, 14.45, (1.5, 690, 800), (1.62, 710, 780), 0, 0), (14.45, 14.95, (1.55, 540, 800), (1.7, 540, 770), .2, 1), (14.95, 16., (1.05, 540, 900), (1., 540, 900), .25, 0), (16., 16.9, (1.05, 540, 910), (1.2, 580, 960), .2, 0), (16.9, 17.6, (1.5, 760, 1150), (1.65, 780, 1160), 0, 1), (17.6, 18.45, (1.05, 520, 920), (1.2, 480, 930), .25, 0), (18.45, 19.5, (1.1, 450, 930), (1., 470, 920), 0, 0),
        (19.5, 21.3, (1.28, 640, 1080), (1.18, 610, 1040), 0, 0), (21.3, 22.05, (1., 520, 940), (1.02, 500, 940), 0, 0), (22.05, 23., (1.1, 480, 940), (1.02, 520, 920), .2, 0), (23., 24.01, (1., 540, 900), (1., 540, 900), 0, 0)]
    TRAVAS = [(13.5, "maoL", (90, 1240)), (14., "maoR", (990, 1240)), (14.5, "h0", (70, 900)), (15., "h1", (1010, 900)), (15.25, "peito", (540, 1500)), (15.5, "h2", (540, 1700))]

    def __init__(s, cfg):
        super().__init__(cfg); r = random.Random(6)
        for w in ("DIA 2", "DIA 3", "DIA 5", "DIA 7", "OUTRO?"): s._letras(w, 300)
        s._letras("ENGOLE", 200, 560); s.engole_p = s.letras["ENGOLE"]; s._letras("ENGOLE", 290); s._letras("TRAVA", 200, 520); s._letras("TIME ", 90, 230); s._letras("OU", 130, 210); s.letras["ENGOLE "] = s.engole_p
        n = 30; s.dirs = [V3(math.cos(i * 2.39996) * math.sqrt(1 - z * z), z, math.sin(i * 2.39996) * math.sqrt(1 - z * z)) for i in range(n) for z in [1 - 2 * (i + .5) / n]]
        s.turma = [dict(x=r.uniform(-30, 30), f=r.random(), s=r.uniform(.40, .54), v=(r.uniform(-700, 700), r.uniform(-2100, -1300)), g=r.uniform(-500, 500)) for _ in range(12)]
        s.go = [(r.uniform(-1, 1), r.random(), r.uniform(.6, 1.3)) for _ in range(46)]

    # ---------- VÍRUS
    def pose(s, t):
        """peito, inclinação, giro, escala, mãos (mundo)"""
        K = [(-1., (400, 885), -4, 14, 1.12, (205, 1010), (590, 1030), "s"), (.12, (400, 885), -4, 14, 1.12, (205, 1010), (590, 1030)), (.36, (345, 880), -14, -34, 1.12, (330, 1080), (150, 900)), (.5, (560, 965), 24, 34, 1.12, (330, 1130), (850, 1290), "i"), (3.45, (548, 955), 21, 30, 1.13, (320, 1120), (850, 1290)), (3.7, (390, 870), -10, -6, 1.18, (140, 800), (640, 780), "o"), (4.6, (385, 880), -4, 16, 1.18, (180, 1010), (600, 1010)),
             (5.9, (385, 880), 2, 20, 1.18, (200, 1020), (610, 980)), (6.05, (365, 890), -14, 10, 1.18, (190, 1040), (640, 880), "o"), (6.75, (340, 890), -16, -30, 1.18, (120, 960), (640, 890)), (6.99, (440, 890), 16, 34, 1.18, (690, 850), (540, 1040), "i"), (7.2, (450, 890), 18, 36, 1.18, (740, 830), (520, 1050), "o"), (7.33, (430, 890), 2, 20, 1.18, (560, 1000), (420, 1090)), (7.5, (520, 910), 18, -30, 1.18, (330, 1060), (860, 1080), "i"), (7.7, (520, 910), 20, -30, 1.18, (320, 1060), (880, 1060)),
             (8.25, (450, 830), -4, 0, 1.24, (290, 500), (630, 500), "o"), (8.42, (450, 820), -4, 0, 1.24, (290, 490), (630, 490)), (8.5, (460, 1010), 10, 0, 1.24, (330, 1450), (620, 1450), "i"), (8.9, (460, 1000), 10, 0, 1.24, (330, 1440), (620, 1440)), (9.3, (500, 850), -6, 0, 1.24, (250, 700), (760, 700), "o"), (9.6, (560, 830), 0, 0, 1.28, (290, 720), (830, 720)), (12.25, (560, 822), 0, 0, 1.34, (270, 660), (850, 660)), (12.99, (560, 830), 0, 0, 1.30, (270, 700), (850, 700)),
             (13., (560, 850), 0, 0, 1.2, (300, 760), (820, 760)), (13.48, (555, 850), 0, 10, 1.2, (260, 740), (850, 760)), (13.6, (610, 860), 14, 20, 1.2, (330, 700), (850, 800), "o"), (13.98, (560, 850), 2, 0, 1.2, (330, 960), (830, 740)), (14.1, (500, 860), -14, -20, 1.18, (320, 1040), (740, 700), "o"), (14.48, (540, 850), 0, 0, 1.18, (350, 960), (730, 960)), (14.6, (575, 880), 14, 10, 1.17, (380, 1020), (730, 1060), "o"), (14.98, (550, 860), 0, 0, 1.17, (360, 1040), (720, 1040)), (15.1, (500, 885), -14, -10, 1.16, (330, 1080), (670, 1080), "o"), (15.6, (520, 890), 6, 0, 1.15, (340, 1090), (680, 1090)), (16.1, (400, 885), 0, 14, 1.12, (230, 1060), (570, 1060)),
             (16.84, (345, 880), -14, -34, 1.12, (330, 1080), (150, 900)), (17., (520, 945), 20, 34, 1.12, (330, 1130), (668, 1240), "i"), (17.12, (500, 930), 12, 20, 1.12, (320, 1110), (640, 1180), "o"), (17.3, (440, 885), -18, -10, 1.12, (240, 900), (600, 820), "o"), (17.6, (430, 890), -8, 0, 1.1, (270, 1080), (600, 1080)), (17.95, (440, 900), 10 , 0, 1.08, (250, 760), (640, 760)), (18.45, (400, 1050), 30, 40, .34, (320, 960), (480, 960), "i"), (19., (400, 1050), 30, 40, .3, (320, 960), (480, 960))]
        if 19.5 <= t < 23.:   # ele volta igual, e a memória responde na hora
            K = [(19.5, (-400, 1010), 10, 20, .86, (-500, 1080), (-250, 1090), "s"), (21.3, (-400, 1010), 10, 20, .86, (-500, 1080), (-250, 1090)), (21.6, (150, 1010), 14, 10, .86, (60, 1120), (300, 1090), "o"), (21.99, (185, 1000), -8, -30, .86, (150, 1120), (30, 960)), (22.08, (140, 1010), -26, -20, .86, (0, 900), (300, 860), "o"), (22.6, (-420, 900), -70, -20, .86, (-500, 800), (-300, 760), "i"), (23., (-420, 900), -70, -20, .86, (-500, 800), (-300, 760))]
        v = curva(t, [(k[0], (*k[1], k[2], k[3], k[4], *k[5], *k[6]), k[7] if len(k) > 7 else "s") for k in K]).tolist(); return v

    def virus(s, t, eco=0.):
        t -= eco; x, y, inc, gi, S, lx, ly, rx, ry = s.pose(t); w = math.sin(t * 6.2832); y += 7 * w; ry += 7 * w; ly += 7 * w; furia = 7 <= t < 13; cal = .0
        q = Tronco((x, y, 0), S, inc, gi, passo=7.5); musculos(q, cal); c = q.cap; pe = []
        for l in (-1, 1):   # pernas e saiote de placas (a casca dele)
            o = q.p(l * 34, -165, 0); f = V3(x + l * (120 + 26 * abs(inc) / 10) * S - inc * 2.4, CHAO - 14, 20 + 30 * l) if t < 17.7 or 23 <= t else o + V3(l * 80 * S, 260 * S, 0)
            if t >= 21.95 and t < 23: f = q.p(l * 90, -420, 40)
            k, f = ik(o, f, 172 * S, 172 * S, (l * .8, 0, 1)); C_ = lambda A, B, *a: c(A, B, *a, mundo=True); pe.append(k); C_(o, k, 56, 40, 6); C_(k, f, 40, 24, 10); C_(f, f + V3(l * 44, 10, 40) * S, 26, 20)
        jo = [np.array(p) for p in pe]   # saia larga de placas, do cinto até quase o joelho, na frente de tudo
        for i in range(9): u = i / 8; a = q.p((u - .5) * 150, -138, 58 - 60 * abs(u - .5)); b = jo[0] * (1 - u) + jo[1] * u; b = b + (b - a) * (-.10) + V3((u - .5) * 70 * S, 14 * (i % 2), 0); b[2] = 90 - 70 * abs(u - .5); C_(a, b, 30, 40 + 5 * (i % 2)); q.P[-1][9] = .72 if i % 2 else 0.; q.P[-1][10] = 1.
        c((-66, -134, 40), (66, -134, 40), 34, 34, 0, .85)
        hq = Tronco(q.p(0, 176, 14), S, inc * .6 + 5 * math.sin(t * 9) * furia, gi * .5, passo=7.); h = hq.cap; h((0, 0, 0), (0, .5, 0), 82, 82, 0, .0); pts = []
        a = .35 * math.sin(t * 1.7) + gi * .01
        for d in s.dirs:   # espinhos com ponta em cone
            v = V3(d[0] * math.cos(a) + d[2] * math.sin(a), d[1], -d[0] * math.sin(a) + d[2] * math.cos(a))
            if v[2] > .62 and abs(v[0]) < .62 and -.62 < v[1] < .55: continue   # livra o rosto
            h(tuple(v * 74), tuple(v * 112), 8, 7, 0, 0.); h(tuple(v * 108), tuple(v * 136), 18, 2.5, 0, .9); pts.append(hq.p(*(v * 136)))
        q.P += hq.P; m = {}
        for l, T_ in ((-1, V3(lx, ly, 90)), (1, V3(rx, ry, 110))):
            o, e, mm = braco(q, l, T_, (l, .7, -.3), 0., .0, 1.1); m[l] = mm; d = (mm - e) / (np.linalg.norm(mm - e) + 1e-6); n = V3(-d[1], d[0], 0)
            for k in (.25, .55, .8): b = e + (mm - e) * k; g = b - n * l * 26 * S; q.cap(g, g - n * l * 34 * S, 17, 2.5, 0, .9, mundo=True)
            for k in (-30, 10): b = q.p(l * 142, 92 + k * .6, 10 + k); q.cap(b, b + (q.r * l * .8 + q.u * .7) * 60 * S, 20, 2.5, 0, .9, mundo=True)
        return q, hq, m, pts

    def cara_v(s, im, hq, t, cam, esc=1.):
        P = lambda a, b, c=80: s.pt(*hq.p(a, b, c)[:2], cam); z = cam[0] * hq.S; medo = 13 <= t < 15.9 or 17 <= t < 19 or 22 <= t < 23 or 12.75 <= t < 13; ri = 3.6 <= t < 6 or 8.6 <= t < 12.6; col = (214, 255, 60)
        for l in (-1, 1):
            if medo: x, y = P(l * 31, 12); cv2.circle(im, (int(x), int(y)), int(23 * z), TINTA, -1, cv2.LINE_AA); cv2.circle(im, (int(x), int(y)), int(18 * z), col, -1, cv2.LINE_AA); cv2.circle(im, (int(x), int(y)), max(2, int(5 * z)), TINTA, -1, cv2.LINE_AA)
            else: s.poli(im, [P(l * 56, 30), P(l * 12, 8), P(l * 18, -4), P(l * 50, 4)], col, int(9 * z)); x, y = P(l * 32, 8); cv2.circle(im, (int(x), int(y)), max(2, int(5 * z)), TINTA, -1, cv2.LINE_AA)
        ab = 30 if ri else 34 if medo else 12; n = 8; sg = -1 if medo else 1; cur = lambda i: -26 + sg * 13 * (abs(i / n - .5) * 2) ** 2 - (0 if sg > 0 else -4); w = 44 if not medo else 26
        s.poli(im, [P(-w + 2 * w * i / n, cur(i)) for i in range(n + 1)] + [P(-w + 2 * w * i / n, cur(i) - ab * math.sin(math.pi * (i + .2) / (n + .4))) for i in range(n, -1, -1)], (90, 10, 50), int(8 * z))
        if not medo: s.poli(im, [P(-w + 2 * w * i / n, cur(i) - (8 if i % 2 else 0)) for i in range(n + 1)] + [P(-w + 2 * w * i / n, cur(i) + 1) for i in range(n, -1, -1)], (250, 244, 220))

    def mini(s, im, x, y, r, rot, preso=False):
        """cópia do vírus"""
        if r < 3 or not (-80 < x < W + 80 and -80 < y < H + 80): return
        for cor, e, l in ((TINTA, 1.16, .34), ((176, 40, 170), 1., .16)):
            for i in range(9): a = rot + i * .698; cv2.line(im, (int(x + math.cos(a) * r * .8), int(y + math.sin(a) * r * .8)), (int(x + math.cos(a) * r * 1.5 * (e if l > .2 else 1)), int(y + math.sin(a) * r * 1.5 * (e if l > .2 else 1))), cor, max(2, int(r * l)), cv2.LINE_AA)
            cv2.circle(im, (int(x), int(y)), int(r * e), cor, -1, cv2.LINE_AA)
        for i in range(9): a = rot + i * .698; cv2.circle(im, (int(x + math.cos(a) * r * 1.5), int(y + math.sin(a) * r * 1.5)), max(2, int(r * .17)), (190, 240, 60), -1, cv2.LINE_AA)
        for l in (-1, 1): s.poli(im, [(x + l * r * .62, y - r * .36), (x + l * r * .12, y - r * .08), (x + l * r * .2, y + r * .12), (x + l * r * .58, y)], (214, 255, 60) if not preso else (150, 140, 160))
        cv2.ellipse(im, (int(x), int(y + r * .34)), (int(r * .34), int(r * .2)), 0, 0 if not preso else 180, 180 if not preso else 360, TINTA, max(2, int(r * .12)), cv2.LINE_AA)

    def quantas(s, t):
        """cópias em volta dele: cada uma tem hora de nascer e de sumir"""
        L = [(2. + i * .25, 8.5 + 99) for i in range(8)] + [(8.6 + i * .3, 99.) for i in range(12)]; L[1] = (2.25, 4.5); L[3] = (2.75, 5.); L[5] = (3.25, 5.5); return L

    def copias(s, im, t, cam, frente):
        if not (2 <= t < 16.2): return
        x, y, _, _, S = s.pose(t)[:5]
        for i, (a, b) in enumerate(s.quantas(t)):
            if t < a or t >= b or (i % 2 == 0) != frente: continue
            an = i * 2.4 + t * 1.1; R = (300 + 60 * (i % 3)) * S; px, py = x + math.cos(an) * R, y - 40 + math.sin(an) * R * .86; r = (30 + 9 * (i % 3)) * mola(t - a, 14, 6)
            if t - a < .5 and a < 4: k = saida((t - a) / .5); px, py = 850 + (px - 850) * k, 1290 + (py - 1290) * k - 160 * math.sin(math.pi * k)
            if b < 90 and t > b - .25: k = cl((t - b + .25) / .25) ** 1.5; bx, by = s.boca_de(b); px, py = px + (bx - px) * k, py + (by - py) * k; r *= 1 - .3 * k
            preso = t > 13.2 + i * .1
            if preso: d = t - 13.2 - i * .1; py += 1500 * d * d; px += 60 * d * (1 if i % 2 else -1)
            q = s.pt(px, py, cam); s.mini(im, q[0], q[1], r * cam[0], t * 2 + i, preso)

    # ---------- célula
    def celula(s, im, t, cam):
        if t >= 23: t -= s.T
        if t < 4.1: x, y, r = 850, 1310, 172; inf = sm(.5, 1.9, t); r *= 1 + .08 * inf * math.sin(t * 12) + sum(.16 * math.exp(-(t - a) * 9) * math.cos((t - a) * 30) for a in (.5, 2., 2.5, 3., 3.5) if t >= a); r *= 1 - .96 * sm(3.55, 3.95, t); boa = False
        elif 15.9 <= t < 18.: x, y, r = 850 + 500 * (1 - saida((t - 15.9) / .4)) + 700 * sm(17.55, 17.95, t), 1310, 172; inf = 0.; r *= 1 + (.12 * math.exp(-(t - 17) * 7) * math.cos((t - 17) * 34) if t >= 17 else 0); boa = t >= 17.05
        else: return
        if r < 12: return
        cx, cy = s.pt(x, y, cam); r *= cam[0]; m = np.zeros((H, W), np.uint8); C_ = (int(cx), int(cy)); rs = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 6.283, 15)[:-1]]
        for co, si in rs:   # receptores: as portas dela
            p, q = (cx + co * r * .95, cy + si * r * .95), (cx + co * r * 1.13, cy + si * r * 1.13)
            for cor, l in ((TINTA, 17), ((0, 150, 160) if inf < .5 else (190, 240, 60), 8)): cv2.line(im, tuple(np.int32(p).tolist()), tuple(np.int32(q).tolist()), cor, int(l * cam[0]), cv2.LINE_AA); cv2.ellipse(im, tuple(np.int32((cx + co * r * 1.2, cy + si * r * 1.2)).tolist()), (int(15 * cam[0]),) * 2, math.degrees(math.atan2(si, co)), 90, 270, cor, int(l * cam[0]), cv2.LINE_AA)
        cv2.circle(m, C_, int(r), 255, -1, cv2.LINE_AA); tinge(im, cv2.dilate(m, ELIPSE(8)), TINTA); a, b = np.array((255, 176, 150)), np.array((176, 40, 150)); tinge(im, m, tuple(int(v) for v in a * (1 - inf) + b * inf)); h = np.zeros_like(m); cv2.circle(h, (int(cx - r * .14), int(cy - r * .16)), int(r * .86), 255, -1); tinge(im, np.where((s.dots_f < 150) & (h < 128), m, 0).astype(np.uint8), (222, 70, 60) if inf < .5 else (60, 14, 90)); cv2.circle(im, C_, int(r * .88), CREME if inf < .5 else (240, 120, 200), max(2, int(5 * cam[0])), cv2.LINE_AA)
        if inf > .1:   # linha de montagem: cópias aparecendo lá dentro
            for i in range(7): a = i * .9 + t * 1.6; k = cl((inf - .15 - i * .09) * 5); s.mini(im, cx + math.cos(a) * r * .56, cy + math.sin(a) * r * .5, 25 * k * cam[0], a)
        e = r * .5 if inf < .1 else r * .3; f = 1 - .55 * cl(inf * 2)
        for l in (-1, 1): p = (int(cx + l * r * .27), int(cy - r * .08)); cv2.circle(im, p, int(r * .17), TINTA, -1, cv2.LINE_AA); cv2.circle(im, p, int(r * .135), CREME, -1, cv2.LINE_AA); cv2.circle(im, (p[0] - (0 if boa else int(r * .05)), p[1] + (0 if boa else -2)), int(r * (.07 if boa else .045)), TINTA, -1, cv2.LINE_AA)
        if boa: cv2.ellipse(im, (int(cx), int(cy + r * .22)), (int(r * .2), int(r * .14)), 0, 0, 180, TINTA, int(8 * cam[0]), cv2.LINE_AA)
        else: cv2.ellipse(im, (int(cx), int(cy + r * .32)), (int(r * .13), int(r * .17)), 0, 0, 360, TINTA, -1, cv2.LINE_AA)

    # ---------- EXÉRCITO
    def guarda(s, x, y, S, inc=0., mL=None, mR=None, boca=0., gordo=0., solto=False, simples=False, lanca=None, passo=8., gr=0):
        """célula de defesa: corpo redondo e mole, capacete dourado, braços e pernas curtas. boca 0..1"""
        q = Tronco((x, y, 0), S, inc, 0, passo=passo); c = q.cap; g = 1 + gordo; c((0, -26, 0), (0, 34, 0), 122 * g, 104 * g)
        if not simples:
            for i in range(11):
                a = -2.6 + i * .52 if i < 11 else 0; c((math.sin(a) * 104 * g, 4 - math.cos(a) * 100 * g, -20), (math.sin(a) * 112 * g, 4 - math.cos(a) * 108 * g, -20), 30, 26)
        c((0, 84, 6), (0, 104, 0), 84, 66, 0, 1.); c((-70, 78, 40), (70, 78, 40), 15, 15, 0, 1.); c((0, 150, 0), (0, 186, 0), 15, 6, 0, 1.)
        for l in (-1, 1):
            o = q.p(l * 52, -112, 0); f = V3(o[0] + l * 26 * S, CHAO - 12 * S, 20) if not solto else q.p(l * 90, -214, 0); k, f = ik(o, f, 62 * S, 62 * S, (l, 0, 1)); q.cap(o, k, 36, 30, mundo=True); q.cap(k, f, 30, 26, mundo=True); q.cap(f, f + (q.r * l * 30 + V3(0, 6, 30)) * S, 28, 24, mundo=True)
        m = {}
        for l, T_ in ((-1, mL), (1, mR)):
            T_ = q.p(l * 190, -40, 80) if T_ is None else V3(*T_, 100); o = q.p(l * 96, 26, 10); e, mm = ik(o, T_, 112 * S, 104 * S, (l, .8, 0)); q.cap(o, e, 34, 28, 4, mundo=True); q.cap(e, mm, 29, 24, 4, mundo=True); q.cap(mm, mm + V3(0, -2, 6), 40, 40, mundo=True); m[l] = mm
        return q, m

    def cara_g(s, im, q, t, cam, boca, brava=True, dentro=False):
        P = lambda a, b: s.pt(*q.p(a, b, 110)[:2], cam); z = cam[0] * q.S
        for l in (-1, 1):
            x, y = P(l * 38, 34 + 14 * boca); cv2.ellipse(im, (int(x), int(y)), (int(23 * z), int(27 * z)), q.inc if hasattr(q, "inc") else 0, 0, 360, TINTA, -1, cv2.LINE_AA); cv2.ellipse(im, (int(x), int(y)), (int(17 * z), int(21 * z)), 0, 0, 360, (255, 255, 250), -1, cv2.LINE_AA); cv2.circle(im, (int(x - 4 * z), int(y + 2 * z)), max(2, int(8 * z)), TINTA, -1, cv2.LINE_AA)
            if brava: a, b = P(l * 66, 74 + 12 * boca), P(l * 12, 52 + 12 * boca); cv2.line(im, tuple(np.int32(a).tolist()), tuple(np.int32(b).tolist()), TINTA, max(3, int(13 * z)), cv2.LINE_AA)
        x, y = P(0, -34)
        if boca > .08: 
            for k, cor in ((1.12, TINTA), (1., (150, 24, 50))): cv2.ellipse(im, (int(x), int(y)), (int((34 + 44 * boca) * z * k), int(74 * boca * z * k)), 0, 0, 360, cor, -1, cv2.LINE_AA)
            cv2.ellipse(im, (int(x), int(y + 40 * boca * z)), (int(36 * boca * z), int(24 * boca * z)), 0, 0, 360, (240, 90, 100), -1, cv2.LINE_AA)
        else: cv2.ellipse(im, (int(x), int(y + 10 * z)), (int(26 * z), int(12 * z)), 0, 180 if brava else 0, 360 if brava else 180, TINTA, max(3, int(9 * z)), cv2.LINE_AA)

    ENG = {4.5: "A", 5.: "C", 5.5: "A"}
    def boca_de(s, b): return (842, 1300) if s.ENG[b] == "A" else (1060, 1330)

    def exercito(s, t):
        """lista de (x, y, S, inclinação, mãos, boca, gordo, solto) dos três da frente"""
        L = []; y0 = lambda S: CHAO - 212 * S
        if 3.95 <= t < 9.4:
            e = saida((t - 3.95) / .4); comeu = lambda hs: (max([math.exp(-(t - h) * 5) for h in hs if t >= h] or [0])); abre = lambda hs: max([sm(h - .3, h - .08, t) * (t < h + .02) for h in hs])
            hs = (4.5, 5.5); x, y, inc, so = 850 + 420 * (1 - e), y0(1.) - 10 * abs(math.sin(t * 9)), -6, False
            if t >= 7.5: d = t - 7.5; x += 1500 * d; y += -900 * d + 1500 * d * d; inc = 260 * d; so = True
            L.append((x, y, 1., inc, None, None, abre(hs) if t < 7.4 else .5, .12 * comeu(hs) + .05 * (t > 5.5), so))
            hs = (5.,); x, y, inc, so = 1062 + 420 * (1 - e), y0(.82) - 10 * abs(math.sin(t * 9 + 1)), -8, False
            if t >= 8.5: d = t - 8.5; x += 700 * d; y += -1900 * d + 1700 * d * d; inc = 420 * d; so = True
            L.append((x, y, .82, inc, None, None, abre(hs) if t < 8.4 else .5, .14 * comeu(hs), so))
            if t < 6.: x, y, inc, so = 610 + 520 * (1 - e), y0(.8) - 10 * abs(math.sin(t * 9 + 2)), -8, False; k = sm(5.72, 6., t); mR = s.pose(6.05)[7:9]; x += (mR[0] - 24 - x) * k; y += (mR[1] + 10 - y) * k - 150 * math.sin(math.pi * k); so = k > 0; bo = k
            elif t < 7.: mR = s.pose(t)[7:9]; x, y, inc, so, bo = mR[0] - 10 + 7 * math.sin(t * 50), mR[1] + 34, 12 * math.sin(t * 24), True, .28   # agarrado no braço dele, mordendo
            else: d = t - 7.; x, y, inc, so, bo = 690 + 1100 * d, 880 - 1500 * d + 1500 * d * d, 620 * d, True, .6
            L.append((x, y, .8, inc, None, None, bo, 0., so))
        if 13. <= t < 17.6:   # voltam com o anticorpo
            e = saida((t - 13) / .3); sai = 500 * sm(16., 16.5, t)
            for j, (x, sg, hs) in enumerate(((120, -1, (13.5, 14.5)), (960, 1, (14., 15.)))):
                jog = max([sm(h - .4, h - .26, t) * (1 - sm(h - .24, h - .14, t)) for h in hs]); fr = max([sm(h - .26, h - .16, t) * (1 - sm(h, h + .2, t)) for h in hs]); x = x + sg * (420 * (1 - e) + sai); y = y0(1.) - 10 * abs(math.sin(t * 9 + j)); m = (x + sg * (150 * jog - 170 * fr), y - 60 - 130 * jog - 60 * fr); o = (x - sg * 150, y + 20)
                L.append((x, y, 1., sg * (12 * jog - 14 * fr), m if sg < 0 else o, o if sg < 0 else m, .3 + .5 * fr, 0., False))
        return L

    def anticorpo(s, P, pos, d, S=1.):
        """Y: as duas pontas encostam em pos; d = direção de quem veio (para onde o cabo aponta)"""
        d = V3(d[0], d[1], 0); d = d / (np.linalg.norm(d) + 1e-6); n = V3(-d[1], d[0], 0); pos = V3(pos[0], pos[1], 260); g = pos + d * 62 * S; ad = lambda A, B, a, b: P.append([*A, a * S, *B, b * S, 0, 0, 1., 7., 0]); ad(g, g + d * 104 * S, 15, 17)
        for l in (-1, 1): ad(g, pos + n * l * 40 * S + d * 4 * S, 15, 14); ad(pos + n * l * 40 * S + d * 14 * S, pos + n * l * 46 * S - d * 14 * S, 21, 17)

    def ancora(s, nome, v):
        q, hq, m, pts = v
        if nome == "maoL": return m[-1] + V3(-26, 34, 0), (-.7, .7)
        if nome == "maoR": return m[1] + V3(30, 30, 0), (.7, .7)
        if nome == "peito": return q.p(10, -30, 80), (0., 1.)
        a = {"h0": (-.86, .2), "h1": (.86, .15), "h2": (.1, .98)}[nome]; return hq.p(a[0] * 122, a[1] * 122, 20), tuple((hq.r * a[0] + hq.u * a[1])[:2])

    def turma_(s, im, t, cam, pal):
        """as fileiras de trás"""
        if not (3.95 <= t < 9.6 or 13. <= t < 19.4): return
        arm = t >= 13; P, caras, Y = [], [], []; e = saida((t - (13 if arm else 3.95)) / .5)
        for i, g in enumerate(s.turma):
            if arm: x = -10 + i * 100 + g["x"]; y0 = 1235 + (i % 2) * 55; x += (1 - e) * (-700 if x < 540 else 700); y = y0
            else: x = 560 + (i % 6) * 98 + g["x"] + 700 * (1 - e); y = 1200 + (i // 6) * 75
            y -= 26 * abs(math.sin(t * 6.283 + g["f"] * 2)); inc = 6 * math.sin(t * 6.283 + i); so = True
            if not arm and t >= 8.5: d = t - 8.5 - .03 * (i % 6); d = max(0, d); x += g["v"][0] * d; y += g["v"][1] * d + 1900 * d * d; inc = g["g"] * d
            S = g["s"]; a = (x + 74 * S, y - 200 * S) if arm else None; q, m = s.guarda(x, y, S, inc, None, a, simples=True, solto=so, passo=7); P += q.P; caras.append(q)
            if arm: s.anticorpo(Y, (a[0], a[1] - 120 * S), (0, 1), S * 1.25)
        r = s.raster(P, cam); s.pessoa(im, r, dict(GUA, base=(226, 236, 226)), 4, TINTA)
        if Y: s.pessoa(im, s.raster(Y, cam), OURO, 4, TINTA)
        for q in caras: s.cara_g(im, q, t, cam, 0. if not arm else .35)

    def chao(s, im, t, cam, pal):
        """tecido: uma fileira de células"""
        for j, (y, r, cor, c2) in enumerate(((CHAO + 60, 92, (222, 96, 90), (176, 50, 70)), (CHAO + 190, 120, (255, 160, 136), (222, 80, 80)), (CHAO + 370, 150, (222, 96, 90), (176, 50, 70)))):
            for i in range(-1, 9 - j):
                x = i * r * 1.72 + (j % 2) * 90; p = s.pt(x, y + 7 * math.sin(t * 3.1416 + i), cam); k = cam[0]; o = (int(p[0]), int(p[1]))
                if not (-200 < o[0] < W + 200 and o[1] - 200 < H): continue
                cv2.ellipse(im, o, (int(r * k), int(r * .92 * k)), 0, 0, 360, TINTA, -1, cv2.LINE_AA); cv2.ellipse(im, o, (int((r - 8) * k), int((r * .92 - 8) * k)), 0, 0, 360, cor, -1, cv2.LINE_AA); cv2.ellipse(im, o, (int(r * .72 * k), int(r * .66 * k)), 0, 200, 290, CREME, max(2, int(5 * k)), cv2.LINE_AA); cv2.circle(im, o, int(r * .3 * k), c2, -1, cv2.LINE_AA); cv2.circle(im, o, int(r * .3 * k), TINTA, max(2, int(4 * k)), cv2.LINE_AA)

    # ---------- a busca pela arma certa
    def oficina(s, im, t, bat):
        """janela: dois espinhos do vírus em cima; de baixo sobe um Y por vez. Só o de encaixe em V serve"""
        dt = t - 9.55; R = 236 * mola(dt, 14, 7)
        if R < 20 or t >= 12.25: return
        cx, cy = 292, 1240; m = np.zeros((H, W), np.uint8); cv2.circle(m, (cx, cy), int(R), 255, -1, cv2.LINE_AA); tinge(im, cv2.dilate(m, ELIPSE(22)), TINTA); tinge(im, cv2.dilate(m, ELIPSE(12)), CREME); o = np.zeros_like(im); o[:] = (20, 60, 84); tinge(o, np.where(s.dots_f < 70, 255, 0).astype(np.uint8), (0, 110, 130))
        n = min(4, int(max(0, t - 9.6) / .5)); u = (t - 9.6 - n * .5); certo = n == 4; k = cl(u / .16) ** 2; bate = 0. if u < .16 else math.exp(-(u - .16) * 12); up = 120 * (1 - k) + (0 if certo else 34 + 26 * bate); y = cy - 40 + up
        for l in (-1, 1):
            x = cx + l * 78; s.poli(o, [(x - 15, cy - 260), (x + 15, cy - 260), (x + 15, cy - 118), (x + 42, cy - 118), (x, cy - 40), (x - 42, cy - 118), (x - 15, cy - 118)], (176, 40, 170), 13)
            t0 = {0: [(-46, -44), (-20, -44), (-20, -8), (20, -8), (20, -44), (46, -44)], 1: [(-46, -44), (-26, -44), (-22, -18), (0, -6), (22, -18), (26, -44), (46, -44)], 2: [(-46, -30), (46, -30)], 3: [(-46, -56), (-30, -14), (-14, -46), (0, -14), (14, -46), (30, -14), (46, -56)], 4: [(-54, -78), (-42, -78), (0, 0), (42, -78), (54, -78)]}[n]
            s.poli(o, [(x + a, y + b) for a, b in t0] + [(x + 46, y + 34), (x + 20, y + 40), (cx + 17 * (1 if l > 0 else -1) + 17, y + 150), (cx + 17 * (1 if l > 0 else -1) - 17, y + 150), (x - 20 if l > 0 else x - 20, y + 40), (x - 46, y + 34)], (255, 200, 30) if certo else (190, 198, 204), 13)
        s.poli(o, [(cx - 20, y + 130), (cx + 20, y + 130), (cx + 20, y + 330), (cx - 20, y + 330)], (255, 200, 30) if certo else (190, 198, 204), 13)
        if u > .17:
            if certo: p = [(cx - 60, cy + 120), (cx - 14, cy + 166), (cx + 84, cy + 66)]; L = [p]; cor = (150, 240, 60)
            else: L = [[(cx - 54, cy + 62), (cx + 54, cy + 170)], [(cx + 54, cy + 62), (cx - 54, cy + 170)]]; cor = (240, 40, 40)
            for l, c in ((44, TINTA), (24, cor)): [cv2.polylines(o, [np.int32(p)], False, c, l, cv2.LINE_AA) for p in L]
        a = m[..., None].astype(np.uint16); im[:] = ((im * (255 - a) + o * a) // 255).astype(np.uint8)

    # ---------- memória
    def memoria(s, im, t, cam):
        if not 19.5 <= t < 23.: return
        S = 1.22; x, y = 700 + 500 * (1 - saida((t - 19.4) / .35)), CHAO - 212 * S - 8 * abs(math.sin(t * 6.283)); jog = sm(21.66, 21.8, t) * (1 - sm(21.82, 21.9, t)); fr = sm(21.8, 21.88, t) * (1 - sm(22.05, 22.4, t)); mL = (x - 215 + 330 * jog - 60 * fr, y - 30 - 210 * jog - 40 * fr); q, m = s.guarda(x, y, S, 10 * jog - 14 * fr, mL, (x + 190, y - 150), solto=False); 
        # retrato falado: ele guarda a cara do vírus
        s.pessoa(im, s.raster(q.P, cam), GUA, 6, TINTA); s.cara_g(im, q, t, cam, .5 * fr, brava=t > 21.35); px, py = s.pt(m[1][0] + 14, m[1][1] - 118, cam); k = cam[0]; g = math.radians(6 + 3 * math.sin(t * 6)); c, z = math.cos(g), math.sin(g); Q = lambda a, b: (px + (a * c - b * z) * k, py + (a * z + b * c) * k); s.poli(im, [Q(-104, -128), Q(104, -128), Q(104, 128), Q(-104, 128)], (250, 236, 200), 14); s.poli(im, [Q(-84, -108), Q(84, -108), Q(84, 60), Q(-84, 60)], (0, 150, 160), 8); a = Q(0, -24); s.mini(im, a[0], a[1], 44 * k, .3)
        for i in range(2): cv2.line(im, tuple(np.int32(Q(-70, 84 + i * 22)).tolist()), tuple(np.int32(Q(70 - 40 * i, 84 + i * 22)).tolist()), TINTA, max(3, int(9 * k)), cv2.LINE_AA)
        h = q.p(0, 34, 0); P = []
        if t < 21.8: s.anticorpo(P, (m[-1][0] - 20, m[-1][1] - 110), (.15, 1), 1.15)
        elif t < 22.7: v = s.virus(t); a, d = s.ancora("h1", v); f = cl((t - 21.8) / .2); p = V3(m[-1][0], m[-1][1] - 40, 0) * (1 - f) + a * f; s.anticorpo(P, p, (1, -.1), 1.15)
        if P: s.pessoa(im, s.raster(P, cam), OURO, 5, TINTA)

    # ---------- quadro
    def quadro(s, i):
        s.tg = i / s.c["fps"]; t = s.cena_em(s.tg)
        if t < 0: return s.escolha(s.tg)
        ato = dict([q for q in s.c["atos"] if q["t"] <= t + 1e-6][-1]); nome = ato["nome"]; dt = t - ato["t"]; pal = s.pal[ato["paleta"]]; breu = nome == "silencio"; tc = t if t < 23 else t - s.T
        if nome == "dias": n = min(4, int(max(0, t - 9.6) / .5)); ato["palavra"] = ("DIA 1", "DIA 2", "DIA 3", "DIA 5", "DIA 7")[n]; dt = 9. if n else dt
        if s.tg < 2: dt = 9.
        if s.tg >= s.T - .5: ato.update(palavra="OUTRO?", paleta="magenta"); pal = s.pal["magenta"]; dt = s.tg - s.T + .5
        bat = 0. if breu else math.exp(-((t / s.batida) % 1) * 5); g, zz, tr = s.golpe_cam(t); jx, jy = s.treme(t, 0. if breu else (2 + tr) * min(1., (s.T - t) / .3)); cam = (*s.camera(t), jx, jy); e = {"ato": ato, "bat": bat, "cam": (cam[0], 505, 640, jx, jy), "pulo": 0. if breu else 1.1}
        im = np.zeros((H, W, 3), np.uint8); s.fundo(im, pal, t, bat, 22. if nome == "arma" else 14., breu); fr = s.plano(t)[5]
        vis = t < 18.5 or 21.3 < t; v = s.virus(tc) if vis else None; rv = s.raster(v[0].P, cam) if vis else None
        if breu:
            k = sm(12.25, 12.6, t); s.aura(im, rv[2], t, dict(e, pw=.9), dict(pal, aura=[(34, 10, 52), (60, 16, 84), (90, 26, 110)])); s.pessoa(im, rv, dict(VIR, base=(14, 8, 24), meio=(44, 16, 60), q0=(70, 110, 14), q1=(130, 180, 60)), 0); s.cara_v(im, v[1], t, cam)
            if t > 12.6:   # no escuro, os Y vão acendendo em volta dele
                P = []
                for j in range(14):
                    if t > 12.62 + j * .025: x = (j % 7) * 178 + 10; P_ = (x, 1210 + 170 * (j // 7) - 30 * math.sin(j * 2.1)); s.anticorpo(P, P_, (0, 1), .8)
                if P: s.pessoa(im, s.raster(P, cam), OURO, 5, (90, 50, 0))
            s.pipo_cena(im, t, e, pal); return s.fecha(im, t, e, pal, pal["tecido"])
        w, y = ato["palavra"], ato.get("y", 260) + jy * .4; m = s.tela_letras(w, t, e, y, dt if ato["t"] and nome != "volta" else 9., dt if nome == "arma" else None, .3); s.eco_letras(im, m, pal["eco"], 4, 46 + 50 * bat, y)
        pw = float(curva(t, [(0, .8), (.5, .8), (.6, 1.6, "o"), (2, 1.4), (3.6, 2.4), (3.8, 3.4, "o"), (6, 2.6), (7, 3.), (8.3, 3.8), (8.5, 5., "o"), (9.5, 3.8), (12.2, 4.6), (13., 3.2), (13.5, 2.4), (14., 1.9), (14.5, 1.3), (15., .8), (16., .5), (17., 1.0), (17.2, .2), (21., .2), (21.5, 1.3), (22., 1.1), (22.1, .2), (23., .8), (24., .8)])); sumindo = 18.2 < t < 19.5
        if vis and pw > .1: s.aura(im, rv[2], t, dict(e, pw=pw), dict(pal, aura=pal["aura"] if nome != "volta" else pal["aura"])); s.aneis(im, rv[2], t, CREME, 40 + 44 * pw, 44)
        if not fr: s.cheia_letras(im, m, pal["palavra"], y, pal)
        s.turma_(im, t, cam, pal); s.chao(im, t, cam, pal); s.copias(im, t, cam, False)
        G = None
        if 17.55 <= t < 19.5:   # o maior deles abre a boca e engole o vírus travado
            ab = sm(17.7, 18.05, t) * (1 - sm(18.44, 18.52, t)); gl = .22 * math.exp(-(t - 18.5) * 3) * (1 + .3 * math.cos((t - 18.5) * 30)) if t > 18.5 else 0; X = 400 - 760 * (1 - saida((t - 17.55) / .3)); G, gm = s.guarda(X, CHAO - 212 * 1.95 + 60 * 0, 1.95, 0, (X - 350, 1180 - 200 * ab), (X + 350, 1180 - 200 * ab), gordo=gl + .06 * (t > 18.5)); s.pessoa(im, s.raster(G.P, cam), GUA, 7, TINTA); s.cara_g(im, G, t, cam, ab * 1.5 if ab > .1 else 0., brava=t < 18.5)
        if vis:
            fr_ = [(214, 30, 130), (120, 20, 140)] if nome in ("roxo", "copia", "volta", "dias") else [(190, 240, 60), (120, 20, 140)]; rap = any(0 < t - h < .22 for h in (.45, 6.93, 7.44, 8.44, 16.94)) or any(-.1 < t - h < .06 for h in (.5, 7., 7.5, 8.5, 17.))
            if rap:
                for k in (2, 1): re = s.raster(s.virus(tc, k * .045)[0].P, cam); tinge(im, cv2.dilate(re[2], ELIPSE(4)), TINTA); tinge(im, re[2], fr_[k - 1]); tinge(im, np.where(re[0] > 200, re[2], 0).astype(np.uint8), TINTA)
            if t < 21.3 or t > 21.3: s.pessoa(im, rv, VIR, 6 if not sumindo else 4, (190, 240, 60) if nome not in ("arma",) else CREME); s.cara_v(im, v[1], tc, cam)
        if t >= 7 and t < 9.5 or t >= 13: pass
        s.celula(im, t, cam)
        for (x, y_, S, inc, a, b, bo, go, so) in s.exercito(t):
            q, mm = s.guarda(x, y_, S, inc, a, b, bo, go, so); s.pessoa(im, s.raster(q.P, cam), GUA, 6, TINTA); s.cara_g(im, q, t, cam, bo, brava=not so or t < 7)
        s.copias(im, t, cam, True)
        # anticorpos voando e travando
        if 13.1 <= t < 18.5:
            P = []
            for h, nm, o in s.TRAVAS:
                if t < h - .22: continue
                a, d = s.ancora(nm, v); f = cl((t - h + .22) / .22); p = V3(*o, 0) * (1 - f) + a * f; s.anticorpo(P, p, (d[0], d[1]) if f > .8 else (o[0] - a[0], o[1] - a[1]), 1.05 * v[0].S / 1.15)
            for j, (a, b) in enumerate(((.55, .8), (-.55, .82), (.95, -.3), (-.92, -.35))):
                h = 15.3 + j * .12
                if t > h: p = v[1].p(a * 126, b * 126, 30); d = v[1].r * a + v[1].u * b; s.anticorpo(P, p, (d[0], d[1]), .8 * v[0].S / 1.15 * mola(t - h, 16, 7))
            if P: s.pessoa(im, s.raster(P, cam), OURO, 5, TINTA)
            for h, nm, _ in s.TRAVAS:
                if 0 <= t - h < .14: a, _ = s.ancora(nm, v); s.estrela(im, *s.pt(a[0], a[1], cam), 150 * cam[0] * (1 + 2 * (t - h)), int(h * 4), (TINTA, (255, 214, 40), (255, 252, 236)))
        s.memoria(im, t, cam)
        VP = dict(pal, pedra=(230, 90, 190), tinta=(40, 8, 60)); GP = dict(pal, pedra=(214, 240, 246), tinta=(10, 30, 66))
        for h, x, y_, r, pp, c in ((.5, 700, 1220, 230, VP, (190, 240, 60)), (4.52, 842, 1290, 74, VP, (255, 208, 0)), (5.02, 1060, 1330, 70, VP, (255, 208, 0)), (5.52, 842, 1290, 74, VP, (255, 208, 0)), (6., 640, 880, 190, VP, (120, 226, 244)), (7., 700, 850, 300, GP, (190, 240, 60)), (7.5, 850, 1120, 300, GP, (190, 240, 60)), (8.5, 475, 1470, 290, GP, (190, 240, 60)), (17., 690, 1240, 330, dict(pal, pedra=(255, 214, 40), tinta=(70, 26, 8)), (120, 226, 244)), (18.5, 400, 1080, 260, VP, (255, 208, 0)), (22., 300, 850, 240, VP, (255, 214, 40))):
            if 0 <= t - h < .15: s.estrela(im, *s.pt(x, y_, cam), r * cam[0] ** .7 * (1 + 2 * (t - h)), int(h * 10), (TINTA, c, (255, 252, 236)), 10)
            s.cacos(im, t, h, x, y_, int(r / 14), 1100 if r > 200 else 600, pp, int(h * 7), cam, .8, .2 + r / 1400)
        if nome == "dias": s.oficina(im, t, bat)
        im = s.ondas(im, t, [(8.5, 1.2), (13., 1.), (17., .8)]); im = s.contra(im, s.plano(t)[4])
        if fr: s.cheia_letras(im, m, pal["palavra"], y, pal)
        q = i - round(13 * s.c["fps"])
        im = s.gira(im, g, zz)
        if 22.7 < t < 23.3: k = ((t - 22.7) / .22) ** .7 if t < 22.92 else 1. if t < 23.02 else 1 - sm(23.02, 23.3, t); s.gomos(im, [(540 + a * 640, -60 + H * 1.06 * ((j * .618) % 1), 330 * r * k) for j, (a, _, r) in enumerate(s.go)], (150, 26, 140), (62, 20, 96), (18, 8, 30))
        s.pipo_cena(im, t, e, pal); return s.fecha(im, t, e, pal)

    def escolha(s, tg):
        """tela dividida: de que time você é? Quem engole em cima, quem trava embaixo"""
        t = tg; t0 = 2.; d = t - t0; bat = math.exp(-((t / s.batida) % 1) * 5); a, b = s.pal["corpo"], s.pal["ouro"]; jx, jy = s.treme(t, 2.); cam = (1., 540, 900, jx, jy); e = {"ato": {"palavra": "", "nome": "escolha", "t": t0}, "bat": bat, "cam": (1., 505, 640, jx, jy), "pulo": 1.}
        im = np.zeros((H, W, 3), np.uint8); o = im.copy(); s.fundo(im, a, t, bat); s.fundo(o, b, t, bat); k = 1 - saida(d / .25); xs = np.linspace(-60, W + 60, 24); r = random.Random(int(t * 8)); ys = [1010 - .16 * x + (30 if j % 2 else -30) + r.uniform(-14, 14) for j, x in enumerate(xs)]; pol = np.int32(np.r_[np.c_[xs, ys], [[W + 60, H + 900], [-60, H + 900]]]); mk = np.zeros((H, W), np.uint8); cv2.fillPoly(mk, [pol], 255, cv2.LINE_AA); im = np.where(mk[..., None] > 127, o, im)
        ab = max(sm(h - .3, h - .06, d) * (d < h + .02) for h in (.75, 1.75)); go = max([math.exp(-(d - h) * 5) for h in (.75, 1.75) if d >= h] or [0]); g, m = s.guarda(300 - 700 * k, 690, 1.36, 4 * math.sin(t * 6.28), None, (520 - 700 * k, 560), ab, .14 * go, True); s.aneis(im, (R := s.raster(g.P, cam))[2], t, CREME, 90, 44); im[:] = np.where(mk[..., None] > 127, o, im); s.pessoa(im, R, GUA, 7, TINTA); s.cara_g(im, g, t, cam, ab)
        for h in (.75, 1.75):
            u = (d - h + .5) / .5
            if 0 < u < 1: s.mini(im, 1010 + (300 - 1010) * u ** 1.5, 560 + (645 - 560) * u, 44, t * 5)
        ln = np.zeros((H, W), np.uint8); cv2.polylines(ln, [pol[:24]], False, 255, 34, cv2.LINE_AA); tinge(im, ln, TINTA); ln[:] = 0; cv2.polylines(ln, [pol[:24]], False, 255, 14, cv2.LINE_AA); tinge(im, ln, CREME)
        l = .5 - .5 * math.cos(d * 6.283); g, m = s.guarda(770 + 700 * k, 1330, 1.3, -6 * l, (540 + 700 * k, 1230 - 70 * l), None, 0., 0., True); s.pessoa(im, s.raster(g.P, cam), GUA, 7, TINTA); s.cara_g(im, g, t, cam, 0.); Y = []; s.anticorpo(Y, (m[-1][0] - 60, m[-1][1] - 150), (.42, 1), 1.5); s.pessoa(im, s.raster(Y, cam), OURO, 6, TINTA)
        for w, x, y, c, t1 in (("ENGOLE ", 740, 830, AMA, .1), ("TRAVA", 296, 1400, (190, 30, 60), .85), ("OU", 540, 985, CREME, .6)):
            if d > t1: q = s.letras_em(w, t, e, x, y, d - t1); s.cheia_letras(im, q, c, y, a)
        if not hasattr(s, "_perg"):
            f = fonte("Archivo.ttf", 66, [900, 100]); q = Image.new("RGB", (880, 176), (16, 14, 20)); D = ImageDraw.Draw(q); D.rectangle((0, 0, 879, 175), outline=CREME, width=5); D.text((440, 52), "QUEM É O MAIS", font=f, fill=CREME, anchor="mm"); D.text((440, 122), "FORTE DA DEFESA?", font=f, fill=AMA, anchor="mm"); s._perg = np.array(q)
        im[196:372, 100:980] = s._perg; s.pipo2(im, 130, 1165, .33, t, e, a, {"boca": "o", "olhar": "cima" if d < 1.2 else "baixo", "_arts": {"l": (150, -50), "r": (24, 0)} if d < 1.2 else {"l": (24, 0), "r": (24, 0)}}, 0.); return s.fecha(im, t, e, a)

    def pipo_cena(s, im, t, e, pal):
        """ela entra na briga com um garfo: torce, tenta espetar, oferece o garfo como arma e no fim ganha um anticorpo de verdade"""
        x, y, esc = curva(t, [(0, (120, 1440, .34)), (3.9, (120, 1440, .34)), (4.2, (130, 1430, .37), "o"), (6.9, (130, 1430, .37)), (7.1, (150, 780, .37), "o"), (8.45, (150, 770, .37)), (8.65, (170, 560, .37), "o"), (9.4, (170, 1360, .37), "i"), (9.6, (900, 1390, .39), "o"), (12.99, (900, 1390, .39)), (13.3, (925, 1430, .38), "o"), (15.9, (925, 1430, .38)), (16.2, (150, 760, .38), "o"), (17.5, (150, 760, .38)), (17.8, (900, 1300, .39), "o"), (19.4, (900, 1300, .39)), (19.7, (150, 1380, .39), "o"), (21.2, (150, 1380, .39)), (21.5, (930, 660, .38), "o"), (22.7, (930, 660, .38)), (23., (120, 1440, .34)), (24., (120, 1440, .34))]).tolist(); y += 8 * math.sin(math.pi * t); tr = 6 * math.sin(t * 50); f, luz, arma = 0., 1., "garfo"; L, R_ = (150, -50), (24, 0)
        if t < .5 or t >= 23: p = {"boca": "reta", "olhar": "dir", "_arts": {"l": R_, "r": L}}
        elif t < 4: p = {"boca": "o", "olhar": "dir", "_arts": {"l": (60, -10), "r": (150 + tr, -50)}}; f = .15
        elif t < 6.9: p = {"boca": "sorriso", "olhar": "dir", "_arts": {"l": (140 + 2 * tr, -30), "r": (150 - 2 * tr, -50)}}
        elif t < 9.5: p = {"boca": "o", "olhar": "camera", "_arts": {"l": (140 + 2 * tr, -30), "r": (150, -50)}}; f = .6
        elif t < 12.25: p = {"boca": "sorriso" if t < 10.2 else "triste", "olhar": "esq", "_arts": {"l": R_, "r": L}}
        elif t < 13: p = {"boca": "o", "olhar": "esq", "_arts": {"l": (60, -10), "r": L}}; luz = .75
        elif t < 16: p = {"boca": "sorriso", "olhar": "esq", "_arts": {"l": (120 + 2 * tr, -30), "r": (150 - 2 * tr, -50)}}; arma = "y"
        elif t < 17.6: p = {"boca": "o" if t < 17 else "sorriso", "olhar": "dir", "_arts": {"l": (60, -10), "r": L}}; arma = "y"
        elif t < 19.5: p = {"boca": "o", "olhar": "esq", "_arts": {"l": (90, -20), "r": L}}; arma = "y"
        else: p = {"boca": "sorriso_torto", "olhar": "camera" if t < 21.3 else "esq", "_arts": {"l": R_, "r": L}}; arma = "y"
        def ob(c):
            c.save(); c.translate(*s.MAO); c.rotate(.18); cor = (.84, .87, .9) if arma == "garfo" else (1., .8, .12)
            def risco():
                c.move_to(0, 60); c.line_to(0, -40)
                if arma == "garfo":
                    c.move_to(-26, -100); c.line_to(-26, -52); c.curve_to(-26, -30, 26, -30, 26, -52); c.line_to(26, -100); c.move_to(0, -100); c.line_to(0, -40)
                else: c.move_to(0, -30); c.line_to(-40, -92); c.move_to(0, -30); c.line_to(40, -92)
            c.set_line_cap(1); c.set_line_join(1); risco(); c.set_line_width(30 if arma == "y" else 24); c.set_source_rgb(.05, .04, .09); c.stroke(); risco(); c.set_line_width(17 if arma == "y" else 11); c.set_source_rgb(*cor); c.stroke(); c.restore()
        s.pipo2(im, x, y, esc, t, e, pal, p, f, luz=luz, chapeu=ob)
    MAO = (212, -118)
