"""Luta: o nosso calendário (2026, azul) x o calendário etíope (2019, dourado). Cada golpe é um fato:
7,8 s a contagem dos anos (queda de braço, 7 ou 8 de diferença); 15,3 s doze meses desiguais (folhas de 31, 28, 30 dias); 21 s doze meses iguais de 30 (muralha);
26 s o mês treze, de 5 ou 6 dias; 31 s soma dos dias: empate em 365. Tempos presos à narração."""
from base import *
from corpo import Tronco, musculos, braco, V3, ik, rasteriza
LUZ = np.array([-.5, -.62, .6]); CH = 1760.   # chão
NOSSO = dict(base=(206, 230, 252), meio=(44, 122, 214), tinta=(8, 20, 56), modo=0, z=(120, 210, 255)); ETI = dict(base=(255, 210, 122), meio=(224, 118, 20), tinta=(54, 20, 10), modo=0, z=(255, 214, 80))
import corpo as C
CALCA = (np.array([[14, 26, 66], [30, 58, 122], [130, 186, 240]]), np.array([[70, 22, 14], [122, 44, 18], [255, 190, 90]]))
PAL = dict(noite=((16, 28, 62), (28, 50, 98), (90, 170, 230)), brasa=((214, 60, 22), (178, 34, 16), (255, 196, 40)), azul=((22, 96, 190), (12, 66, 148), (190, 232, 255)), ouro=((246, 176, 20), (232, 134, 10), (150, 40, 10)), breu=((5, 6, 14), (5, 6, 14), (20, 26, 44)), sol=((250, 120, 30), (255, 164, 40), (255, 236, 170)))
ATOS = [(0, "brasa", "2019"), (2.85, "ouro", "ETIÓPIA"), (7.7, "noite", "2026−2019"), (12.4, "noite", "7 OU 8 ANOS"), (15.2, "azul", "12 MESES"), (19.85, "ouro", "12 × 30"), (24.95, "breu", ""), (26.0, "brasa", "MÊS 13"), (30.85, "noite", "365=365"), (35.35, "sol", "1 SOL")]
# poses: (t, x, dy, inclina, giro, mão da frente (dx, dy), mão de trás (dx, dy), jeito). dx > 0 = para o adversário, dy > 0 = para cima, a partir do peito
G = ((150, 60), (90, 10))   # guarda
A_ = [(0., -205, 0, 10, 34, (250, 60), (-120, 40)), (.35, -165, 10, 16, 40, (330, 40), (60, 20), "i"), (.6, -215, 6, 2, 34, (240, 80), (40, 30), "o"), (.95, -230, 0, -6, 20, (60, 90), (-190, 60)), (1.2, -170, 14, 16, -30, (80, 40), (400, 90), "i"), (1.45, -200, 0, 4, 10, *G, "o"),
      (1.9, -220, 0, 0, 30, *G), (2.0, -330, 34, -26, 30, (40, 170), (-90, 130), "i"), (2.6, -350, 26, -16, 30, (90, 60), (30, -20), "o"), (4.2, -300, 0, 4, 30, *G), (4.75, -260, 0, -8, 0, (40, 90), (-210, 70)), (4.95, -120, 20, 22, -34, (90, 0), (430, 150), "i"), (5.5, -160, 20, 14, -30, (90, 0), (330, 90), "o"),
      (6.0, -240, 0, -4, 20, (90, 60), (-160, 60)), (6.2, -190, 10, 12, 38, (330, 60), (0, 30), "i"), (7.3, -190, 10, 12, 38, (330, 60), (0, 30)), (7.8, -225, 0, 8, 30, (225, 120), (215, -60)), (9.2, -190, 20, 18, 30, (190, 120), (185, -60)), (10.9, -250, 10, -4, 30, (250, 120), (245, -60)), (12.3, -185, 24, 18, 30, (185, 120), (180, -60)), (13.4, -245, 0, 6, 30, (245, 130), (240, -50)), (14.6, -230, 0, 2, 30, (235, 100), (230, -60)),
      (15.2, -350, 0, -4, 30, (120, 60), (-60, 60)), (15.6, -360, 0, -10, 20, (40, 120), (-160, 160)), (16.0, -330, 10, 12, 34, (270, 90), (40, 60), "i"), (16.5, -350, 0, -10, -10, (60, 60), (-170, 190)), (17.1, -310, 14, 16, -34, (40, 20), (330, 80), "i"), (17.8, -350, 0, -12, 24, (-120, 190), (-60, 60)), (18.45, -310, 14, 16, 36, (330, 90), (40, 30), "i"), (18.9, -350, 0, -12, -10, (40, 60), (-180, 190)), (19.3, -300, 20, 18, -34, (30, 20), (340, 70), "i"),
      (20.3, -330, 0, 0, 30, *G), (21.1, -340, 0, 4, 30, *G), (22.6, -370, 20, -8, 30, (170, 120), (150, 40)), (22.75, -430, 30, -18, 30, (150, 150), (140, 30), "i"), (24.2, -440, 24, -10, 30, (150, 90), (130, 40), "o"), (24.9, -420, 10, 0, 30, *G), (26.0, -250, 6, 4, 30, *G), (26.05, -250, 0, -30, 30, (60, 220), (-60, 200), "i"), (26.7, -470, -190, -62, 30, (30, 260), (-120, 160), "o"), (27.5, -500, 70, -34, 30, (60, 40), (-100, -60), "i"), (28.8, -480, 60, -16, 30, (80, -40), (0, -100)), (30.6, -400, 0, 6, 30, *G),
      (31.4, -420, 10, -10, 0, (60, 60), (-200, 60)), (32.4, -400, 20, -14, -10, (40, 60), (-230, 70)), (32.62, -235, 20, 18, -34, (40, 20), (236, 60), "i"), (33.6, -240, 26, 20, -34, (40, 20), (241, 60)), (35.2, -238, 20, 18, -34, (40, 20), (239, 60)), (36.2, -290, 0, 0, 14, (70, -150), (-60, -160)), (40, -290, 0, 0, 14, (70, -150), (-60, -160))]
B_ = [(0., 215, 0, 6, 34, (220, 30), (-80, 60)), (.35, 180, 10, 10, 40, (300, 60), (40, 20), "i"), (.6, 225, 4, 0, 34, *G, "o"), (1.1, 225, 0, 0, 34, (150, 100), (110, 20)), (1.2, 245, 6, -8, 34, (110, 120), (90, 30), "i"), (1.6, 240, 0, -6, 0, (60, 70), (-200, 60)), (2.0, 120, 16, 18, -34, (60, 20), (400, 130), "i"), (2.4, 150, 10, 10, -30, (60, 20), (320, 100), "o"),
      (3.2, 230, 0, 0, 14, (70, -140), (-60, -150)), (4.7, 230, 0, 0, 14, (70, -140), (-60, -150)), (4.95, 330, 20, -28, 14, (60, -110), (-60, -130), "i"), (5.6, 300, 6, -8, 14, (70, -120), (-60, -140), "o"), (6.1, 260, 0, 0, 30, (120, 60), (-20, -60)), (6.2, 250, 0, 0, 34, (110, 60), (-20, -40), "i"), (7.3, 250, 0, 0, 34, (110, 60), (-20, -40)), (7.8, 225, 0, 8, 30, (225, 120), (215, -60)), (9.2, 260, 0, -4, 30, (260, 120), (255, -60)), (10.9, 190, 20, 18, 30, (190, 120), (185, -60)), (12.3, 255, 0, -4, 30, (255, 120), (250, -60)), (13.4, 215, 0, 8, 30, (215, 130), (210, -50)), (14.6, 230, 0, 2, 30, (235, 100), (230, -60)),
      (15.2, 340, 0, 0, 30, *G), (17.3, 340, 0, 2, 34, (150, 110), (130, 20)), (17.45, 375, 10, -8, 34, (130, 120), (110, 20), "i"), (18.6, 350, 0, 2, 34, (150, 110), (130, 20)), (18.8, 385, 10, -10, 34, (130, 120), (110, 20), "i"), (19.55, 395, 12, -10, 34, (130, 120), (110, 20)), (20.6, 360, 0, 0, 20, (60, 200), (-40, 200)), (21.0, 340, 34, 8, 20, (120, -190), (60, -200), "i"), (22.4, 350, 20, 4, 20, (100, 60), (60, 50)), (22.7, 300, 14, 14, 34, (330, 40), (290, 30), "i"), (23.7, 320, 0, 6, 30, (230, 30), (150, 10)), (24.6, 330, 0, -4, 0, (90, 40), (-170, -40)), (25.0, 240, 30, -4, -6, (110, 40), (-160, -120)), (26.0, 170, 60, 4, -20, (90, 20), (-60, -190)),
      (26.05, 70, -10, -8, -40, (40, -40), (250, 260), "i"), (26.8, 90, -40, -10, -40, (40, -60), (180, 420), "o"), (28., 200, 0, 0, 10, (60, -130), (170, 330)), (30.4, 220, 0, 0, 14, (60, -130), (170, 320)), (31.4, 420, 10, -10, 0, (60, 60), (-200, 60)), (32.4, 400, 20, -14, -10, (40, 60), (-230, 70)), (32.62, 235, 20, 18, -34, (40, 20), (236, 60), "i"), (33.6, 240, 26, 20, -34, (40, 20), (241, 60)), (35.2, 238, 20, 18, -34, (40, 20), (239, 60)), (36.2, 290, 0, 0, 14, (70, -150), (-60, -160)), (40, 290, 0, 0, 14, (70, -150), (-60, -160))]
# impactos: (t, x, altura, força)
HITS = [(.35, 0, 1010, 1.), (1.2, 160, 960, .6), (2., -250, 900, 1.1), (4.95, 180, 890, .3), (6.2, 130, 960, .7), (9.2, 0, 930, .35), (10.9, 0, 930, .35), (13.4, 0, 930, .8), (17.45, 240, 950, .8), (18.8, 250, 950, .8), (19.6, 260, 950, .9), (22.75, -280, 940, .9), (26.05, -190, 830, 1.5), (27.5, -480, 1500, .6), (32.62, 0, 965, 1.4)]
CAM = [(0, (1.12, 0, 1080)), (.3, (1.3, 0, 1040)), (.7, (1.08, 0, 1090), "o"), (1.9, (1.12, 0, 1080)), (2.0, (1.45, -120, 960), "i"), (2.8, (1.2, -60, 1020), "o"), (2.85, (1.95, 235, 880)), (4.6, (1.7, 230, 900)), (4.85, (1.12, 30, 1060), "i"), (6.15, (1.2, 40, 1040)), (6.25, (1.75, 110, 930), "i"), (7.6, (1.85, 110, 930)), (7.7, (1.18, 0, 1050)), (12.3, (1.45, 0, 990)), (13.4, (1.0, 0, 1120), "o"), (15.2, (.98, 0, 1130)), (15.25, (1.5, -330, 960)), (16., (1.42, -300, 960)), (16.6, (1.0, 0, 1110)), (19.8, (1.04, 0, 1100)), (20.2, (1.02, 40, 1100)), (22.4, (.96, 0, 1120)), (22.8, (1.12, -80, 1080), "i"), (24.0, (1.05, 0, 1090)), (24.95, (1.3, 240, 1050)), (25.0, (1.5, 235, 1050)), (26.0, (1.75, 190, 1040)), (26.05, (1.5, -60, 900), "i"), (26.7, (.9, -120, 1040), "o"), (27.7, (.98, -60, 1100)), (28.0, (1.18, 90, 960), "o"), (30.8, (1.28, 90, 940)), (30.9, (.98, 0, 1120)), (32.5, (.94, 0, 1130)), (32.62, (1.5, 0, 1000), "i"), (33.4, (1.12, 0, 1060), "o"), (35.3, (1.3, 0, 1020)), (35.4, (1.0, 0, 1090)), (40.4, (.9, 0, 1060))]
FOLHAS = [(15.95, 17.45, "31"), (16.9, 17.6, "31"), (17.1, 17.9, "28"), (18.2, 18.8, "31"), (18.45, 19.05, "30"), (18.95, 19.35, "31"), (19.25, 19.6, "30"), (19.3, 19.75, "31")]
Z0 = 1. if VERT else .84; CY = .47 if VERT else .60

def folha(txt, cor, sub=None, w=300, h=340):
    """folha de calendário com furos, cabeçalho e dias"""
    im = np.zeros((h, w, 4), np.uint8); im[6:-6, 6:-6] = (*CREME, 255); im[6:70, 6:-6, :3] = cor
    for i in range(6): cv2.circle(im, (40 + i * (w - 80) // 5, 26), 10, (*TINTA, 255), -1, cv2.LINE_AA)
    for r in range(4):
        for c in range(7): cv2.rectangle(im, (24 + c * (w - 48) // 7, h - 96 + r * 22), (24 + c * (w - 48) // 7 + 24, h - 82 + r * 22), (*[int(v * .5 + 120) for v in cor], 255), -1)
    m = texto_px(txt, 104, min(w - 40, 62 * len(txt) + 20)); y, x = 92 if not sub else 78, (w - m.shape[1]) // 2; A = m[..., None] / 255.; q = im[y:y + m.shape[0], x:x + m.shape[1], :3]; q[:] = q * (1 - A) + np.array(TINTA) * A
    cv2.rectangle(im, (5, 5), (w - 6, h - 6), (*TINTA, 255), 9, cv2.LINE_AA); return im
FA, FB = folha("2026", (52, 128, 214), h=330), folha("2019", (214, 112, 20), h=330)
FM = {k: folha(k, (52, 128, 214), h=300 + 6 * int(k) - 160) for k in ("31", "28", "30")}; FE = folha("30", (214, 112, 20), h=320); F13 = folha("5", (214, 40, 20), w=220, h=240)

class Cena:
    T = 40.4
    def pose(s, tab, t):
        c = [(q[0], (*q[1:5], *q[5], *q[6]), *q[7:]) for q in tab]; return curva(t, c)
    def cam(s, t):
        z, x, y = curva(t, [(a, b, *c) for a, b, *c in CAM]); tr = 2 + sum(34 * f * math.exp(-(t - h) * 7) for h, _, _, f in HITS if 0 <= t - h < 1); jx, jy = treme(t, 0 if 24.95 <= t < 26 else tr); return z * Z0, x if VERT else x * .8, y - (0 if VERT else 25 - 170 * max(0., z - 1.15)), jx, jy
    def pt(s, x, y, c): return W / 2 + c[0] * (x - c[1]) + c[3], H * CY + c[0] * (y - c[2]) + c[4]
    def corpo(s, tab, t, d, eti):
        x, dy, inc, gi, fx, fy, bx, by = s.pose(tab, t); resp = 5 * math.sin(t * 5 + eti); S = 1.02; q = Tronco((x, CH - 640 + dy + resp, 0), S, inc * d, gi * d, passo=9.); musculos(q); c = q.cap
        # pernas: pés plantados, joelho para a frente
        for l in (-1, 1):
            h = q.p(l * 46, -160, 0); alto = max(0, -dy - 60) * 1.2; pe = V3(x * .82 + d * -30 + l * 118, CH - 30 - alto, 40 * l * d); k, a = ik(h, pe, 270, 262, (d, -.1, .4)); c(h, k, 78, 58, 10, -1., mundo=True); c(k, k + (a - k) * .55, 56, 46, 10, -1., mundo=True); c(k + (a - k) * .5, a, 48, 34, 0, mundo=True); c(a + V3(-d * 14, 12, 0), a + V3(d * 74, 24, 10), 32, 20, 4, mundo=True)
        c((-62, -158, 6), (62, -158, 6), 62, 62, 0, -1.); c((-70, -118, 20), (70, -118, 20), 26, 26)
        # cabeça: capacete com duas argolas de calendário
        hq = Tronco(q.p(d * 6, 146, 20), S, inc * d * .4, gi * d * 1.3, passo=8.); h = hq.cap; h((0, 34, 0), (0, 84, 0), 60, 66); h((0, 0, 26), (0, 22, 26), 40, 48); h((-40, 74, 52), (40, 74, 52), 15, 15); h((0, 60, 62), (0, 38, 70), 11, 13)
        h((-62, 128, 6), (62, 128, 6), 20, 20, 0, -1.)   # barra e espiral, como a do calendário de mesa
        for l in (-2, -1, 0, 1, 2):
            for a, b in zip(range(5), range(1, 6)): u, v = a / 5 * math.pi, b / 5 * math.pi; h((l * 27, 136 + 26 * math.sin(u), 26 * math.cos(u)), (l * 27 + 5, 136 + 26 * math.sin(v), 26 * math.cos(v)), 7, 7)
        if eti:   # ombreiras iguais, em degraus
            for l in (-1, 1):
                for i in range(3): c((l * (92 + i * 30), 116 - i * 24, 0), (l * (128 + i * 30), 104 - i * 24, 0), 30, 30)
        else:     # ombreiras em pontas desiguais
            for l in (-1, 1):
                for i, a in enumerate((92, 52, 76)): c((l * (84 + i * 34), 104 - i * 14, 0), (l * (100 + i * 42), 128 + a - i * 26, -10), 22, 4)
        q.P += hq.P; M = {}
        for nome, lado, (mx, my) in (("f", -d, (bx, by)), ("t", d, (fx, fy))): m = V3(x + d * mx, q.C[1] - my, 150 if nome == "t" else 60); M[nome] = braco(q, lado, m, (-d * .5, 1, .2), punho=1.2)[2]
        return q, hq, M
    def pinta(s, im, q, hq, cor, c, esc=1.):
        P = np.array(q.P, float); z = c[0]
        for i in (0, 4): pz = 1 + np.clip(P[:, i + 2], -300, 500) / 2200; P[:, i] = W / 2 + z * (P[:, i] - c[1]) + c[3]; P[:, i + 1] = H * CY + z * (P[:, i + 1] - c[2]) + c[4]; P[:, i + 2] *= z; P[:, i + 3] *= z * pz
        P[:, 8] *= z; P[:, 11] *= max(.85, z ** .75); r = rasteriza(P, W, H, NZ, LUZ); b = cv2.dilate(r[2], EL(6)); tinge(im, cv2.dilate(b, EL(4)), TINTA); tinge(im, b, CREME if esc > .5 else cor["z"])
        C.pinta(im, *r[:5], dots, *[np.array(cor.get(k, (0, 0, 0)), np.int64) for k in ("base", "meio", "tinta", "q0", "q1")], 0, CALCA[cor is ETI], esc)
        # folha com o ano no peito; braços na frente dela pela profundidade
        F = FB if cor is ETI else FA; h, w = F.shape[:2]; cs = [q.p(a, b, 104) for a, b in ((-104, 84), (104, 84), (96, -140), (-96, -140))]; dst = np.float32([s.pt(p[0], p[1], c) for p in cs]); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), dst); g = cv2.warpPerspective(F, M, (W, H)); zc = q.p(0, 0, 112)[2] * z; A = np.where(r[5] < zc, g[..., 3], 0).astype(np.uint8); k = A > 100; im[k] = (g[..., :3][k] * esc).astype(np.uint8)
        # olhos
        for l in (-1, 1):
            p = [s.pt(*hq.p(l * a, b, 66)[:2], c) for a, b in ((8, 58), (40, 66), (38, 52), (12, 48))]; poli(im, p, cor["z"] if esc < .5 else (255, 255, 250), 7 * z, TINTA)
        return r
    def quadro(s, t):
        t = min(t, s.T); ato = [a for a in ATOS if a[0] <= t + 1e-6][-1]; dt = t - ato[0]; tec, raio, eco = PAL[ato[1]]; breu = ato[1] == "breu"; c = s.cam(t); im = np.zeros((H, W, 3), np.uint8); cx, cy = s.pt(0, 960, c)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) if not hasattr(s, "ang") else (None, None)
        if xx is not None: xx -= W / 2; yy -= H * .42; s.dist = np.hypot(xx, yy); s.ang = (np.arctan2(yy, xx) / 6.2832 + .5).astype(np.float32)
        fundo_px(im, s.ang, s.dist, dots_f, tec, raio, 14., (int(t * 12) / 12 * .16) % 1., 0, 380., 0. if breu else .2)
        if t >= 35.35:   # o mesmo Sol
            R = (420 if VERT else 360) * mola(t - 35.35, 9, 5); X, Y = W / 2, H * (.36 if VERT else .42)
            for k, cor in ((1.12, TINTA), (1.08, CREME), (1., (255, 214, 60))): cv2.circle(im, (int(X), int(Y)), max(1, int(R * k)), cor, -1, cv2.LINE_AA)
        w = ato[2]; ye = H * (.145 if VERT else .15); m = None
        if w:
            pul = 1 + .05 * math.exp(-(t % .5) * 6); e = (mola(dt * 1.4, 15, 6) if ato[0] else 1.) * pul; larg = (900 if VERT else min(1350, 210 * len(w))); escreve(im, w, W / 2, ye, 220 if VERT else 190, CREME if ato[1] != "sol" else (255, 250, 230), larg, e, 0, 11, TINTA, eco, 3, 50)
        # chão
        g0 = [s.pt(x, CH + 14 * math.sin(x * .021) + 8 * math.sin(x * .05), c) for x in range(-2200, 2201, 60)]; esc = .16 if breu else 1.
        poli(im, g0 + [(W + 99, H + 99), (-99, H + 99)], tuple(int(v * esc) for v in (44, 34, 48)), 12); mk = np.zeros((H, W), np.uint8); cv2.fillPoly(mk, [np.int32(g0 + [(W + 99, H + 99), (-99, H + 99)])], 255); Y0 = s.pt(0, CH, c)[1]; tinge(im, np.where(dots_f < np.clip(210 - (np.arange(H)[:, None] - Y0) * .9, 0, 255), mk, 0).astype(np.uint8), tuple(int(v * esc) for v in raio))
        if 13.4 <= t < 19.8 or 26.05 <= t < 30.85:   # o chão racha no golpe
            r = random.Random(4); k = saida((t - (13.4 if t < 20 else 26.05)) / .3)
            for d in (-1, 1):
                p = [(0, CH)]; [p.append((p[-1][0] + d * r.uniform(40, 130) * k, CH + i * 26 + r.uniform(-24, 24))) for i in range(1, 7)]; cv2.polylines(im, [np.int32([s.pt(*q, c) for q in p])], False, TINTA, max(3, int(16 * c[0])), cv2.LINE_AA)
        # muralha: doze placas iguais de 30
        mur = []
        if 20.9 <= t < 24.95:
            av = 190 * saida((t - 22.6) / .2) if t > 22.6 else 0; qd = sm(24.2, 24.9, t) * 900
            for i in range(12):
                k = mola((t - 21. - i * .07) * 1.6, 14, 6) if t > 21 + i * .07 else 0; X = (-20 + (i % 3) * 92 - av) + (i // 3) * 6; Y = CH - 90 - (i // 3) * 178 + (1 - k) * 700 + qd; k > .02 and mur.append((X, Y, .56))
        for eti in ((1, 0) if t < 24.9 or t > 30.8 else (0, 1)):
            cor, tab, d = (ETI, B_, -1) if eti else (NOSSO, A_, 1); q, hq, M = s.corpo(tab, t, d, eti)
            forte = [h for h in ((.35, 2.), (2., 2.), (22.75, 22.75), (26.05, 26.05)) if 0 <= t - h[0] < .22]
            if breu and not eti: continue
            if forte and (t - forte[0][0]) < .22 and (eti or t < 1):   # rastro do golpe
                q2, h2, _ = s.corpo(tab, t - .07, d, eti); P = np.array(q2.P, float); z = c[0]; o = np.zeros((H, W), np.uint8)
                for p in P: cv2.line(o, tuple(int(v) for v in s.pt(p[0], p[1], c)), tuple(int(v) for v in s.pt(p[4], p[5], c)), 255, max(2, int((p[3] + p[7]) * z)), cv2.LINE_AA)
                tinge(im, cv2.dilate(o, EL(6)), TINTA); tinge(im, o, cor["meio"])
            s.pinta(im, q, hq, cor, c, .22 if breu else 1.)
            if eti and 24.4 < t < 31.2:   # a folha pequena do mês treze, na mão do golpe
                x, y = s.pt(*M["f"][:2], c); e = .95 * c[0] * (1 + .12 * math.sin(t * 9)); R = 150 * c[0] * (1 + .1 * math.sin(t * 11)); br = 1.
                if t < 26.05:
                    g = np.zeros((H, W), np.uint8); cv2.circle(g, (int(x), int(y)), int(R * 2.1), 150, -1); g = cv2.resize(cv2.GaussianBlur(cv2.resize(g, (W // 8, H // 8)), (0, 0), 14 * c[0]), (W, H)); tinge(im, np.where(dots_f < g, 255, 0).astype(np.uint8), (170, 70, 10))
                cola(im, F13 if t < 29.05 else s.f6(), x, y - 70 * c[0], e * (1.35 if 28 < t else 1), -10 + 6 * math.sin(t * 4))
        for X, Y, e in mur: cola(im, FE, *s.pt(X, Y, c), e * c[0], 0)
        # folhas desiguais voando
        for i, (a, b, n) in enumerate(FOLHAS):
            if a <= t < b: u = (t - a) / (b - a); X = -120 + 380 * u; Y = 960 - 260 * math.sin(math.pi * u) * (.5 + .3 * (i % 3)); [cola(im, FM[n], *s.pt(X - k * 46, Y + k * 10, c), .62 * c[0], 520 * u + i * 50 - k * 22) for k in (2, 1, 0)]
            elif 0 <= t - b < 1.1: d = t - b; cola(im, FM[n], *s.pt(260 - 300 * d * (.5 + i % 3 * .4), 960 - 420 * d + 1500 * d * d, c), .5 * c[0], 300 * d * (1 if i % 2 else -1))
        # contadores de anos na queda de braço
        if 7.9 <= t < 15.2:
            r = random.Random(2)
            for i in range(14):
                f = (t * .5 + i / 14) % 1; l = -1 if i % 2 else 1; X, Y = l * (330 + 260 * r.random()), 1500 - 1100 * f; n = (2026 if l < 0 else 2019) - int((1 - f) * 30); escreve(im, str(n), *s.pt(X, Y, c), 60, (190, 220, 250) if l < 0 else (255, 206, 110), None, c[0] * math.sin(math.pi * f), 0, 5)
        # impactos
        for n, (h, x, y, f) in enumerate(HITS):
            d = t - h
            if 0 <= d < .14: estrela(im, *s.pt(x, y, c), (80 + 95 * f) * c[0] * (1 + 1.5 * d), n, (TINTA, (255, 176, 20), (255, 250, 230)))
            if 0 <= d < .55 and f > .5: X, Y = s.pt(x, y, c); R = 2600 * f ** .5 * saida(d / .7) * c[0] * .6; [cv2.circle(im, (int(X), int(Y)), int(R * k), cor, max(1, int(l * (1 - d / .55))), cv2.LINE_AA) for k, cor, l in ((1, TINTA, 40), (.97, CREME, 20), (.8, eco, 12))]
            if 0 <= d < 1.1:
                r = random.Random(n * 7)
                for i in range(int(8 + 16 * f)):
                    a = r.uniform(0, 6.28); v = r.uniform(400, 1500) * f ** .5; X, Y = x + math.cos(a) * v * d, y + math.sin(a) * v * d - 300 * d + 900 * d * d; e = r.uniform(.07, .2) * c[0] * (1 - (d / 1.1) ** 3); cola(im, FA if i % 2 else FB, *s.pt(X, Y, c), e, r.uniform(0, 360) + d * r.uniform(-600, 600))
        # Pipo: comemora o ano que está ganhando e troca de chapéu; no empate, põe os dois
        px, py = (W - 130, H * .735) if VERT else (W - 190, H - 60); az, ou = (52, 128, 214), (240, 160, 20); lado = az if t < 2 or 15.2 < t < 21 else ou; susto = any(0 <= t - h < .5 and f > .75 for h, _, _, f in HITS)
        if not breu: pipo(im, px, py, .30 if VERT else .34, t, "o" if susto else "sorriso", "esq", 0, 34 * abs(math.sin(t * 6)) if t > 35.3 or 27 < t < 30 else (60 * math.exp(-(t % 1) * 5) if susto else 0), .6 if susto else 0, 0, lado, 1., None if t < 30.9 else "=")
        else: pipo(im, px, py, .30 if VERT else .34, t, "o", "esq", 0, 0, 0, 0, ou, .3, borda=False)
        k = [1.] + [0]; z = 1 + sum(.10 * f * math.exp(-(t - h) * 8) for h, _, _, f in HITS if 0 <= t - h < .8); g = sum((1 if i % 2 else -1) * 3.2 * f * math.exp(-(t - h) * 5) * math.cos((t - h) * 13) for i, (h, _, _, f) in enumerate(HITS) if 0 <= t - h < 1.1); im = cv2.warpAffine(im, cv2.getRotationMatrix2D((W / 2, H / 2), g, z * (1 + abs(math.sin(math.radians(g))) * .9)), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        acaba(im, TEX, FALHA, tec); return im
    def f6(s):
        if not hasattr(s, "_f6"): s._f6 = folha("6", (214, 40, 20), w=220, h=240)
        return s._f6
