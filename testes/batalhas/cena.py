"""Peças comuns das batalhas: câmera, golpes, borrifos, fumaça em gomos, legenda. Usa o motor de ../estilo_estampa sem mudar nada lá."""
import math, os, random, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "estilo_estampa"))
import cv2, numpy as np
from PIL import Image, ImageDraw
from estampa import W, H, TINTA_FPS, cl, sm, sma, saida, mola, curva, tinge, fundo_px, fonte
from estampa2 import Estampa2, ELIPSE
import corpo as C
CREME, TINTA, AMA = (250, 240, 214), (12, 12, 22), (255, 208, 0); LUZ = np.array([-.5, -.62, .6]); CASCA = np.array([[34, 38, 52], [70, 84, 108], [170, 214, 232]])

class Batalha(Estampa2):
    LEG_Y = 1600
    def __init__(s, cfg):
        cfg = dict(cfg, figura="figuras/hercules.json"); super().__init__(cfg); s.golpes = cfg.get("golpes_cena", s.golpes); s.tg = 0.

    def raster(s, P, cam, f=1.):
        return C.rasteriza(C.camera(P, cam), W, H, s.nz2, LUZ)

    def pessoa(s, im, r, cor, borda=7, contorno=None, esc=1.):
        """cor = dict(base, meio, tinta, q0, q1, modo)"""
        if borda: b = cv2.dilate(r[2], ELIPSE(borda)); tinge(im, cv2.dilate(b, ELIPSE(4)), TINTA if esc > .5 else (4, 4, 8)); tinge(im, b, contorno or CREME)
        C.pinta(im, *r[:5], s.dots, *[np.array(cor[k], np.int64) for k in ("base", "meio", "tinta", "q0", "q1")], cor["modo"], CASCA, esc)

    def pt(s, x, y, cam): z, fx, fy, jx, jy = cam; return 540 + z * (x - fx) + jx, 900 + z * (y - fy) + jy

    def gomos(s, im, L, cor, som, tinta=TINTA, borda=7):
        """fumaça, vapor ou cinza: gomos com contorno e retícula do lado de baixo. L = [(x, y, r)] na tela"""
        m = np.zeros((H, W), np.uint8); L = [(int(x), int(y), int(r)) for x, y, r in L if r > 3 and -r < x < W + r and -r < y < H + r]
        if not L: return m
        for x, y, r in L: cv2.circle(m, (x, y), r, 255, -1, cv2.LINE_AA)
        tinge(im, cv2.dilate(m, ELIPSE(borda)), tinta); tinge(im, m, cor); h = np.zeros((H, W), np.uint8)
        for x, y, r in L: cv2.circle(h, (x - r // 5, y - r // 4), int(r * .86), 255, -1, cv2.LINE_AA)
        tinge(im, np.where((s.dots_f < 150) & (h < 128), m, 0).astype(np.uint8), som); l = np.zeros((H, W), np.uint8)
        for i, (x, y, r) in enumerate(L):
            if r > 26:
                for k in (.94, .74): cv2.ellipse(l, (x, y), (int(r * k),) * 2, 0, 200 + i * 37 % 60, 262 + i * 37 % 60, 255, 4 if k > .8 else 3, cv2.LINE_AA)
        tinge(im, cv2.min(l, m), tinta); return m

    def estrela(s, im, x, y, r, seed, cores, n=9):
        """marca do impacto: estrela irregular em camadas"""
        q = random.Random(seed); a0 = q.uniform(0, 6); R = [q.uniform(.75, 1.25) for _ in range(n)]
        for k, cor in zip((1.16, 1., .55), cores): cv2.fillPoly(im, [np.int32([(x + math.cos(a0 + i * math.pi / n) * r * k * (R[i // 2] if i % 2 == 0 else .46), y + math.sin(a0 + i * math.pi / n) * r * k * (R[i // 2] if i % 2 == 0 else .46)) for i in range(2 * n)])], cor, cv2.LINE_AA)

    def bolas(s, im, L, cores, bordas=(6, 0, -.42)):
        """pingos em camadas (contorno, cor, miolo). L = [(x, y, r, dx, dy)] com rastro"""
        for cor, b in zip(cores, bordas):
            m = np.zeros((H, W), np.uint8)
            for x, y, r, dx, dy in L:
                q = r + b if b >= 0 else r * (1 + b)
                if q > 1 and -99 < x < W + 99 and -99 < y < H + 99:
                    cv2.circle(m, (int(x), int(y)), int(q), 255, -1, cv2.LINE_AA)
                    if dx or dy: n = math.hypot(dx, dy) + 1e-6; cv2.fillConvexPoly(m, np.int32([(x - dy / n * q, y + dx / n * q), (x + dy / n * q, y - dx / n * q), (x - dx, y - dy)]), 255, cv2.LINE_AA)
            tinge(im, m, cor)

    def cacos(s, im, t, t0, x, y, n, vel, pal, seed, cam, dur=1., tam=.3, sobe=1., g=1700):
        """pedaços que voam no impacto"""
        d = t - t0
        if not 0 <= d < dur: return
        r = random.Random(seed); z = cam[0]
        for i in range(n):
            a = r.uniform(0, 6.283); v = vel * r.uniform(.4, 1.); px, py = x + math.cos(a) * v * d, y + (math.sin(a) * v - .35 * vel * sobe) * d + g * d * d / 2; q = s.pt(px, py, cam); s.cola(im, s.ped[r.randrange(9)], q[0], q[1], tam * r.uniform(.4, 1.2) * z * (1 - (d / dur) ** 3), r.uniform(0, 360) + d * r.uniform(-500, 500), pal)

    def poli(s, im, pts, cor, borda=0, tinta=TINTA):
        p = np.int32(np.clip(np.array(pts, float), -3000, 5000) * 16)
        if borda: cv2.polylines(im, [p], True, tinta, borda, cv2.LINE_AA, 4)
        cv2.fillPoly(im, [p], cor, cv2.LINE_AA, 4)

    def cena_em(s, t):
        """tempo do vídeo -> tempo da cena. "mapa" no config: [[início no vídeo, início na cena]]; cena < 0 = tela de escolha"""
        m = s.c.get("mapa")
        if not m: return t
        a, b = [q for q in m if q[0] <= t + 1e-6][-1]; return b if b < 0 else b + t - a

    def selo(s, im):
        """número do episódio, discreto, no alto à esquerda"""
        if not s.c.get("selo"): return
        if not hasattr(s, "_selo"):
            f = fonte("Archivo.ttf", 34, [900, 105]); w = int(f.getlength(s.c["selo"])) + 36; q = Image.new("RGB", (w, 58), (16, 14, 20)); d = ImageDraw.Draw(q); d.rectangle((0, 0, w - 1, 57), outline=CREME, width=3); d.text((18, 29), s.c["selo"], font=f, fill=AMA, anchor="lm"); s._selo = np.array(q)
        h, w = s._selo.shape[:2]; im[44:44 + h, 48:48 + w] = s._selo

    def letras_em(s, txt, t, e, x, y, entra):
        m = s.tela_letras(txt, t, e, y, entra, None, .3); return cv2.warpAffine(m, np.float32([[1, 0, x - 540], [0, 1, 0]]), (W, H))

    def fecha(s, im, t, e, pal, tecido=None): s.selo(im); return super().fecha(im, t, e, pal, tecido)

    def legenda(s, im, t, e, pal):
        t = s.tg
        for g in s.c.get("legendas", []):
            if g["a"] <= t < g["b"]:
                dt = t - g["a"]; k = 1 + .16 * math.exp(-dt * 14); q = s._leg(g["txt"], pal); h, w = q.shape[:2]; r = math.radians(-2.2); M = np.float32([[k * math.cos(r), k * math.sin(r), 0], [-k * math.sin(r), k * math.cos(r), 0]]); c = M[:, :2] @ [w / 2, h / 2]; Y = s.LEG_Y; M[:, 2] = [540 - c[0], Y - c[1]]
                a = cv2.warpAffine(q[..., 3], M, (W, H)); b = cv2.warpAffine(q[..., :3], M, (W, H), borderMode=cv2.BORDER_REPLICATE); y0, y1 = Y - 170, min(H, Y + 180); A = a[y0:y1, :, None].astype(np.uint16); im[y0:y1] = ((im[y0:y1] * (255 - A) + b[y0:y1] * A) // 255).astype(np.uint8)

    def fundo(s, im, pal, t, bat, n=14., breu=False):
        rot = (int(t * 12) / 12 * 14 / s.T) % 1.; fundo_px(im, s.ang, s.dist, s.dots_f, pal["tecido"], pal["raio"], n, rot, 0, 330. - 90 * bat, 0. if breu else .2)

    def contra(s, im, k):
        """contra-plongée: a base cresce e o topo se afasta, como câmera no chão olhando para cima"""
        if not k: return im
        d = W * k / 4; M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W - d, H], [d, H]]), np.float32([[0, 0], [W, 0], [W, H], [0, H]])); return cv2.warpPerspective(im, M, (W, H), flags=cv2.INTER_LINEAR)

    PLANOS = []   # (início, fim, (zoom, x, y) de entrada, (zoom, x, y) de saída, contra-plongée, palavra na frente)
    def plano(s, t): return [p for p in s.PLANOS if p[0] <= t + 1e-6][-1]
    def camera(s, t):
        a, b, p, q, _, _ = s.plano(t); k = saida((t - a) / (b - a) * .8) if b - a > .3 else (t - a) / (b - a); return tuple(x + (y - x) * k for x, y in zip(p, q))

    def treme(s, t, tr):
        u = t * 13; q = int(math.floor(u)); u -= q; a, b = random.Random(q + 1000), random.Random(q + 1001); return [(a.uniform(-1, 1) * (1 - u) + b.uniform(-1, 1) * u) * tr for _ in range(2)]
