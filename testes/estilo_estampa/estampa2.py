"""Estampa viva, versão exagerada: ecos da figura, anéis de contorno, letras soltas, câmera que gira e Pipo sempre em cena.
Herda o motor de estampa.py. As cenas novas (raio_v2, confronto, fraco_ao_forte) usam estas peças."""
import math, random
import cairo, cv2, numpy as np
from PIL import Image, ImageDraw
import estampa as E
from estampa import Estampa, W, H, CX, CY, TINTA_FPS, cl, sm, sma, saida, mola, curva, tinge, malha, imprime, fundo_px, acaba, fonte, PIPO

PRETO = (16, 14, 20)
ELIPSE = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r) + 1,) * 2)

class Estampa2(Estampa):
    def __init__(s, cfg):
        super().__init__(cfg); s.golpes = cfg.get("golpes", []); s.letras = {}
        for a in cfg["atos"]:
            if a["palavra"]: s._letras(a["palavra"], a.get("alt", 430 if len(a["palavra"]) < 5 else 390))
            if a.get("antes"): s._letras(a["antes"], a.get("alt", 380))
            if a.get("palavra2"): s._letras(a["palavra2"], a.get("alt2", 230), a.get("larg2", 620))
        s._voo2()

    # ---------- letras soltas
    def _letras(s, txt, alt, larg=985):
        f = fonte("Archivo.ttf", 400, [900, 125]); b = f.getbbox(txt); kx, ky = larg / (b[2] - b[0]), alt / (b[3] - b[1]); L = []
        for i, c in enumerate(txt):
            if c == " ": continue
            x = f.getlength(txt[:i]); q = f.getbbox(c); m = Image.new("L", (q[2] - q[0] + 8, b[3] - b[1] + 8)); ImageDraw.Draw(m).text((4 - q[0], 4 - b[1]), c, font=f, fill=255)
            m = np.array(m.resize((max(2, int(m.width * kx)), int(m.height * ky)), Image.LANCZOS)); L.append((m, (x + (q[0] + q[2]) / 2 - (b[0] + b[2]) / 2) * kx))
        s.letras[txt] = L

    def tela_letras(s, txt, t, e, y, entra=9., estoura=None, tremor=0.):
        """máscara da palavra com cada letra pulando na batida"""
        o = np.zeros((H, W), np.uint8); n = len(s.letras[txt]); b = s.batida
        for i, (m, dx) in enumerate(s.letras[txt]):
            fase = ((t - i * .035) / b) % 1; pul = math.exp(-fase * 6) * e.get("pulo", 1.); k = mola(max(0., entra - i * .045) * 1.6, 15, 6) if entra < 1.2 else 1.
            if k <= .02: continue
            r = random.Random(int(t * 12) * 31 + i); sx = k * (1 + .05 * pul); sy = k * (1 + .26 * pul); g = math.radians((i % 2 * 2 - 1) * 3.2 * pul + r.uniform(-1, 1) * tremor); ox, oy = dx, -.13 * m.shape[0] * pul + r.uniform(-3, 3) * tremor
            if estoura is not None and 0 <= estoura < 1: q = math.exp(-estoura * 6) * math.sin(min(1, estoura * 9) * math.pi / 2); ox *= 1 + .55 * q; oy -= 150 * q * (1 - abs(dx) / 700); g += (dx / 500) * .5 * q
            c, z = math.cos(g), math.sin(g); h, w = m.shape; M = np.float32([[c * sx, -z * sy, 540 + ox], [z * sx, c * sy, y + oy]]); M[:, 2] -= M[:, :2] @ [w / 2, h / 2]
            x0, x1 = max(0, int(540 + ox - w * .9)), min(W, int(540 + ox + w * .9)); y0, y1 = max(0, int(y + oy - h)), min(H, int(y + oy + h))
            if x1 - x0 < 2 or y1 - y0 < 2: continue
            M[:, 2] -= [x0, y0]; o[y0:y1, x0:x1] = cv2.max(o[y0:y1, x0:x1], cv2.warpAffine(m, M, (x1 - x0, y1 - y0)))
        return o

    def eco_letras(s, im, m, cor, n, esp, y):
        c = cv2.subtract(cv2.dilate(m, np.ones((5, 5), np.uint8)), m); d = lambda dy: cv2.warpAffine(c, np.float32([[1, 0, 0], [0, 1, dy]]), (W, H))
        for i in range(n, 0, -1): tinge(im, d(i * esp), cor); tinge(im, d(-i * esp * .85), cor)

    def cheia_letras(s, im, m, cor, y, pal):
        tinge(im, cv2.dilate(m, ELIPSE(10)), pal["tinta"]); som = np.clip((np.arange(H)[:, None] - y - 40) * 1.1, 0, 200); tinge(im, np.where(s.dots_f < som, 0, m).astype(np.uint8), cor)

    # ---------- ecos da figura
    def fantasma(s, im, sil, traco, esc, cx, cy, dx, dy, fundo, tinta, borda=None):
        M = np.float32([[esc, 0, cx * (1 - esc) + dx], [0, esc, cy * (1 - esc) + dy]]); a = cv2.warpAffine(sil, M, (W, H))
        if borda: tinge(im, cv2.dilate(a, ELIPSE(4)), borda)
        tinge(im, a, fundo); tinge(im, cv2.min(cv2.warpAffine(traco, M, (W, H)), a), tinta)

    def aneis(s, im, sil, t, cor, alcance, passo=30, vel=1., gros=.17):
        """linhas de contorno que saem do corpo, como curva de nível"""
        if alcance < 8: return
        q = 4; m = cv2.resize(sil, (W // q, H // q), interpolation=cv2.INTER_AREA); D = cv2.distanceTransform((m < 128).astype(np.uint8), cv2.DIST_L2, 5); D = np.minimum(D, 1000) * q; D = cv2.resize(cv2.GaussianBlur(np.minimum(D, 4000), (0, 0), 1.5), (W, H))
        v = round(vel * s.T) / s.T; f = (D / passo - v * int(t * TINTA_FPS) / TINTA_FPS) % 1; g = gros * np.clip(1.25 - D / alcance, 0, 1); tinge(im, (np.clip((g - np.abs(f - .5)) * passo * 1.3, 0, 1) * (D > 6) * 255).astype(np.uint8), cor)

    # ---------- pedras
    def _voo2(s):
        r = random.Random(s.c["semente"] + 5); s.voo2 = []
        a, b = s.c.get("pedras", [1.6, 9.0])
        for i in range(s.c.get("n_pedras", 90)):
            d = r.choice([.4, .55, .7, .85, .85, 1.3, 1.7]); x = r.uniform(-600, 600)
            if d > 1: x = math.copysign(r.uniform(400, 640), x)
            s.voo2.append(dict(k=r.randrange(9), d=d, x=x, t0=a + (b - a) * r.random() ** .8, v=r.uniform(120, 330), g=r.uniform(-1, 1), a0=r.uniform(0, 360), e=r.uniform(.2, .62) * (1.6 if d > 1 else 1.)))

    def pedras2(s, im, t, e, pal, frente, para, bum):
        """sobem devagar, param no silêncio (para) e são jogadas no golpe (bum)"""
        for p in s.voo2:
            if (p["d"] > 1) != frente or t < p["t0"]: continue
            u = min(t, para) - p["t0"]
            if u <= 0: continue
            sobe = p["v"] * (u - .5 * (1 - math.exp(-2 * u))) + 26 * math.exp(-((min(t, para) / s.batida) % 1) * 5); x, y = p["x"], 640 - sobe; ang = p["a0"] + p["g"] * 60 * u; k = p["e"] * saida(u / .3)
            if t > bum:
                dt = t - bum; n = math.hypot(x, y + 60) + 1; v = 2900 * (1 - math.exp(-dt * 1.5)) / 1.5; x += x / n * v; y += (y + 60) / n * v + 900 * dt * dt; ang += p["g"] * 500 * dt; k *= 1 + 1.5 * dt * p["d"]
            z = e["cam"][0] ** (.3 * p["d"]); px, py = CX + x * z + e["cam"][3] * p["d"], CY + y * z + e["cam"][4] * p["d"]
            if -200 < px < W + 200 and -200 < py < H + 200: s.cola(im, s.ped[p["k"]], px, py, k * z, ang, pal)

    # ---------- câmera
    def gira(s, im, ang, zoom=1.):
        if abs(ang) < .02 and abs(zoom - 1) < .002: return im
        c = 1 + abs(math.sin(math.radians(ang))) * .9; return cv2.warpAffine(im, cv2.getRotationMatrix2D((540, 960), ang, zoom * c), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    def golpe_cam(s, t, gs=None):
        """giro e tranco amortecidos depois de cada golpe: (graus, zoom, tremor)"""
        a, z, tr = 0., 1., 0.
        for i, (g, f) in enumerate(gs or s.golpes):
            d = t - g
            if 0 <= d < 1.2: a += (1 if i % 2 else -1) * 5.5 * f * math.exp(-d * 5) * math.cos(d * 13); z += .13 * f * math.exp(-d * 7); tr += 26 * f * math.exp(-d * 8)
        return a, z, tr

    def ondas(s, im, t, gs=None):
        for g, f in (gs or s.golpes):
            if 0 < t - g < .7 and f >= .5: im = s.onda(im, t - g)
        return im

    # ---------- Pipo com pose livre
    def pipo2(s, im, x, y, esc, t, e, pal, pose, forca=0., dt=-1., laje=True, luz=1., aura_=None, chapeu=None):
        """pose: dict do desenho (boca, olhar, _arts...). forca treme e incha; dt >= 0 = já estourou em pipoca. (x, y) = pés"""
        S = 460; sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(sf); c.translate(S / 2, S - 70 - 281 * esc); c.scale(esc, esc)
        st = dict({"_t": t, "olhar": "camera", "boca": "reta", "palpebra": 0.}, **pose)
        if dt < 0:
            c.translate(math.sin(t * 90) * 9 * forca, 0); c.translate(0, 281); c.scale(1 + .16 * forca, 1 - .11 * forca); c.translate(0, -281); PIPO._m_pipo_espiga(c, st, t, 7)
        else:
            k = max(.05, mola(dt, 14, 5)); PIPO.particulas_estouro(c, dt, 7); c.translate(0, 75 - 170 * math.sin(math.pi * cl(dt / .5))); c.scale(k, k); PIPO._m_pipoca(c, st, t, 7)
        if chapeu: chapeu(c)
        if laje: s.cola(im, s.ped[4], x + 4, y + 52 * esc / .36, 1.25 * esc / .36, 4, pal); s.cola(im, s.ped[7], x + 60, y + 112 * esc / .36, .95 * esc / .36, 40, pal)
        b = np.frombuffer(sf.get_data(), np.uint8).reshape(S, S, 4); x0, y0 = int(x - S / 2), int(y - S + 70); xa, xb, ya, yb = max(0, x0), min(W, x0 + S), max(0, y0), min(H, y0 + S)
        if xb - xa < 4 or yb - ya < 4: return
        sub = b[ya - y0:yb - y0, xa - x0:xb - x0]; A = sub[..., 3].copy(); r = im[ya:yb, xa:xb]
        if aura_ and dt < 0 and forca > .1:
            f = (ut := int(t * 12)) * 2.1; tinge(r, cv2.dilate(A, ELIPSE(13 + 16 * forca + 4 * math.sin(f))), aura_[0]); tinge(r, cv2.dilate(A, ELIPSE(8 + 8 * forca + 3 * math.sin(f + 1))), aura_[1])
        tinge(r, cv2.dilate(A, ELIPSE(5)), pal["tinta"]); tinge(r, cv2.dilate(A, ELIPSE(4)), (250, 240, 214) if luz > .9 else pal["papel"]); al = A[..., None].astype(np.float32) / 255
        r[:] = np.clip(sub[..., 2::-1] * luz + r * (1 - al), 0, 255).astype(np.uint8)

    def fecha(s, im, t, e, pal, tecido=None):
        s.legenda(im, t, e, pal); tinge(im, s.ass_f, pal["tinta"]); tinge(im, s.ass, (250, 240, 214)); acaba(im, s.tex, s.falha, tecido or pal["tecido"]); return im


class RaioV2(Estampa2):
    """RAIO com o dobro de exagero: quatro estágios de tamanho, cortes na batida e a Pipo subindo numa pedra."""
    def estado(s, t):
        a = s.at; e = super().estado(t); X, S, V, F, A = a["explode"], a["silencio"], a["volta"], a["ferve"], a["aperta"]
        cam = [(0, (.80, 505, 520)), (1.95, (.84, 505, 520)), (2.0, (1.18, 505, 560), "i"), (2.25, (1.02, 505, 560), "o"), (F - .04, (1.06, 505, 560)), (F, (1.95, 505, 380), "i"), (F + .28, (1.52, 505, 362), "o"),
               (5.96, (1.58, 505, 360)), (6.0, (2.1, 505, 370), "i"), (6.25, (1.74, 508, 352), "o"), (A - .02, (1.8, 510, 350)), (A + .3, (1.4, 500, 440), "o"), (8.48, (1.46, 500, 430))]
        cam += [(8.5, (2.7, 690, 420), "i"), (8.98, (2.85, 695, 425)), (9.0, (1.9, 540, 1440), "i"), (9.48, (2.0, 540, 1445)), (9.5, (2.2, 540, 420), "i"), (S - .1, (2.75, 520, 330)), (S + .1, (3.25, 500, 262), "o"), (X - .01, (3.45, 498, 256)),
                (X, (2.3, 480, 420)), (X + .35, (.68, 480, 470), "o"), (11.98, (.72, 480, 480)), (12.05, (.86, 470, 520), "o"), (12.98, (.80, 475, 520)), (13.05, (.92, 470, 560), "o"), (V, (.86, 480, 540)), (V + .5, (.80, 505, 520)), (s.T, (.80, 505, 520))]
        z, fx, fy = curva(t, cam).tolist(); g, zz, tr = s.golpe_cam(t); u = t * 13; q = int(u); u -= q; r0, r1 = random.Random(q), random.Random(q + 1); tr = 0. if S < t < X else (1.5 + tr) * min(1., (s.T - t) / .3)
        e["cam"] = (z, fx, fy, (r0.uniform(-1, 1) * (1 - u) + r1.uniform(-1, 1) * u) * tr, (r0.uniform(-1, 1) * (1 - u) + r1.uniform(-1, 1) * u) * tr); e["giro"] = 0. if S < t < X else g; e["zoom"] = 1. if S < t < X else zz
        e["pw2"] = float(curva(t, [(0, .8), (1.95, .8), (2.2, 1.5, "o"), (F, 1.4), (F + .2, 2.3, "o"), (6.0, 2.1), (6.2, 3., "o"), (A, 2.8), (S - .3, 3.6), (S, 0, "i"), (X - .01, 0), (X, 1.6), (X + .35, 2.6, "o"), (V, 2.4), (s.T, .8)]))
        e["enche"] = float(curva(t, [(0, -.2), (1.95, -.1), (2.2, .5, "o"), (F, .4), (F + .2, 1., "o"), (6., .9), (6.2, 1.45, "o"), (A, 1.3), (S - .2, -.55), (X - .01, -.8), (X, 1.2), (X + .25, 2., "o"), (V, 1.4), (s.T, -.2)]))
        e["pulo"] = 0. if S <= t < X else float(curva(t, [(0, .7), (F, 1.2), (S, 1.4), (X, 1.7), (V, 1.2), (s.T, .7)])); e["vento"] = .5 + .75 * e["pw2"] ** .8
        return e

    def onde_pipo(s, t):
        a = s.at; return curva(t, [(0, (905, 1290, .34)), (3.2, (905, 1285, .34)), (a["ferve"], (920, 960, .36)), (6, (930, 850, .37)), (a["aperta"], (935, 830, .37)), (a["silencio"], (915, 640, .42)), (a["explode"], (915, 620, .42)), (a["explode"] + .5, (925, 1020, .44), "o"), (12.6, (915, 1230, .40)), (13.2, (905, 1290, .38)), (s.T, (905, 1290, .34))]).tolist()

    def quadro(s, i):
        t = i / s.c["fps"]; e = s.estado(t); a = s.at; S, X, F, V = a["silencio"], a["explode"], a["ferve"], a["volta"]; nome = e["ato"]["nome"]; pal = s.pal[e["ato"]["paleta"]]; breu = nome == "silencio"; clar = nome == "explode"
        im = np.zeros((H, W, 3), np.uint8); z = e["cam"][0]; ti = int(t * TINTA_FPS); pw = e["pw2"]; bat = e["bat"]
        fundo_px(im, s.ang, s.dist, s.dots_f, pal["tecido"], pal["raio"], 22. if clar else 14., (int(t * 12) / 12 * 14 / s.T) % 1., 0, 330. - 90 * bat, 0. if breu else .2)
        ant = {"ferve": "noite", "aperta": "brasa", "volta": "clarao"}.get(nome)
        if ant and t - e["ato"]["t"] < .4:
            p0 = s.pal[ant]; R = 1700 * ((t - e["ato"]["t"]) / .4) ** 1.3; o = im.copy(); fundo_px(o, s.ang, s.dist, s.dots_f, p0["tecido"], p0["raio"], 14., 0., 0, 330., .2); q = s.dist + (cv2.resize(s.nz, (W, H)) - .5) * 420; im = np.where((q < R)[..., None], im, o); tinge(im, ((q >= R) & (q < R + 34)).astype(np.uint8) * 255, pal["tinta"])
        corpo, br = s.figura(t, e); mb, ma = corpo[..., 2], br[..., 2]; sil = cv2.max(mb, ma); traco = np.where(ma > 127, br[..., 0], corpo[..., 0]); traco = np.where((traco < 100) & (sil > 127), 255, 0).astype(np.uint8)
        px, py = [float(v[0]) for v in s.tela([525], [620], e)]; w = e["ato"]["palavra"]; y = e["ato"].get("y", 400) + e["cam"][4] * .3
        # gigante no céu, só no golpe
        if clar:
            dt = t - X; k = 2.0 + .35 * saida(dt / .5) + .06 * bat; s.fantasma(im, sil, traco, k, px, py, 90, 420 - 200 * saida(dt / .6), (255, 226, 92), (240, 120, 0), pal["tinta"])
        if w:
            en = t - e["ato"]["t"] if e["ato"]["t"] and nome not in ("volta", "aperta") else 9.
            m = s.tela_letras(w, t, e, y, en, t - X if clar else None, 1.2 if nome == "aperta" else .3); s.eco_letras(im, m, pal["eco"], 5, (60 + 60 * bat + 8 * pw) * (1 - .85 * sm(a["aperta"], S, t) * (nome == "aperta")), y)
        ea = dict(e, pw=pw); s.aura(im, sil, t, ea, pal)
        if not breu:   # ecos da figura, do maior para o menor
            n = 1 + (t >= 2) + (t >= F) + (t >= 6) if t < X else 3 if t < V else 2; ab = (.085 + .05 * bat + .012 * pw) * (1. if t < X or t > V else 1 + .8 * math.exp(-(t - X) * 3)); cores = [(pal["aura"][1], pal["aura"][0]), (pal["spot"], pal["tinta"]), (pal["tinta"], pal["aura"][1]), (pal["aura"][1], pal["tinta"])]
            if clar: cores = [((255, 208, 0), pal["tinta"]), ((222, 40, 18), pal["tinta"]), ((255, 208, 0), (222, 40, 18))]
            some = 1 - sm(s.T - .8, s.T - .2, t) if n > 1 and t > V else 1.
            for j in range(n, 0, -1): f, tt = cores[j - 1]; k = j * ab * (some if j > 1 else 1.); s.fantasma(im, sil, traco, 1 + k, px, py + 260 * z, (j % 2 * 2 - 1) * 16 * k * 8, -30 * k * 4, f, tt, pal["tinta"])
            s.aneis(im, sil, t, pal["papel"] if not clar else pal["tinta"], 70 + 95 * pw, 40)
        # raios
        mao = [float(v[0]) for v in s.tela(*s.braco([s.J["mao"][0]], [s.J["mao"][1]], t, e), e)]; clv = [float(v[0]) for v in s.tela(*s.deforma([s.J["clava"][0]], [s.J["clava"][1]], t, e), e)]
        L = [np.zeros((H, W), np.uint8) for _ in range(3)]; Lf = [np.zeros((H, W), np.uint8) for _ in range(3)]
        if t < S:
            for g in [0.] + [g for g, _ in s.golpes if g < S]:
                d = t - g
                if 0 <= d < .42:
                    r = random.Random(int(g * 10)); s.raios_tinta(*L, (clv[0] + r.uniform(-260, 260), -60), clv, int(g * 10) * 7 + int(d * 5), 62 * (1 - d * 1.6), .17, 3); q = random.Random(int(g * 10) + 1)
                    for k in range(3 if g else 0): n = q.uniform(0, 6.28); s.raios_tinta(*Lf, (px, py), (px + math.cos(n) * 900, py + math.sin(n) * 900), int(g * 10) * 5 + k + int(d * 5), 26 * (1 - d * 1.8), .15, 2)
            for k in range(int(1 + pw * 1.2)):
                q = random.Random(int(t * 5 + k * .37) * 7 + k * 101); d0 = (t * 5 + k * .37) % 1; b = s.J["contorno"][q.randrange(0, 250)]; p = [float(v[0]) for v in s.tela(*s.deforma([b[0]], [b[1]], t, e), e)]; n = math.atan2(p[1] - 800, p[0] - 540) + q.uniform(-.7, .7); d = q.uniform(140, 330) * (1 + .3 * pw); s.raios_tinta(*(Lf if k % 3 == 0 else L), p, (p[0] + math.cos(n) * d, p[1] + math.sin(n) * d), int(t * 5 + k * .37) * 13 + k, (15 + 3 * pw) * (1 - .8 * d0), .22, 2)
        elif clar:
            dt = t - X; tk = int(dt * 3) + 40; q = random.Random(tk); fo = (1 - sm(2.2, 3.2, dt)) * (1 - .6 * (dt * 3 % 1)); nb = 12 if dt < 1 else 7
            for j in range(nb): n = (j + q.random() * .7) / nb * 6.283; s.raios_tinta(*L, (px, py - 100), (px + math.cos(n) * 1600, py - 100 + math.sin(n) * 1600), tk * 11 + j, 48 * fo + 4, .13, 2)
            s.raios_tinta(*Lf, mao, (mao[0] - q.uniform(40, 200), -80), tk * 3 + 1, (100 - 70 * sm(.3, .9, dt)) * fo + 8, .12, 3); s.raios_tinta(*Lf, mao, (mao[0] - q.uniform(60, 300), mao[1] + q.uniform(300, 900)), tk * 3 + 2, 40 * fo + 5, .16, 2)
        def raio(l): tinge(im, l[0], pal["tinta"]); tinge(im, l[1], pal["aura"][1] if not clar else pal["papel"]); tinge(im, l[2], pal["papel"] if not clar else (255, 255, 255))
        if clar: raio(L); s.pedras2(im, t, e, pal, False, S, X)
        if w: s.cheia_letras(im, m, pal["palavra"], y, pal)
        if not clar: raio(L); s.pedras2(im, t, e, pal, False, S, X)
        # figura
        rb = cv2.dilate(sil, ELIPSE(9 * z ** .7)); tinge(im, cv2.dilate(rb, ELIPSE(5)), pal["tinta"]); tinge(im, rb, pal["papel"] if not breu else pal["spot"]); resp = 1.15 + .4 * math.sin(2 * math.pi * t / s.batida / 4) + .7 * bat
        de = cv2.GaussianBlur(cv2.resize(sil, (W // 4, H // 4)), (0, 0), 3.2 * z ** .5); luz = np.zeros((H, W), np.uint8) if breu else np.clip((cv2.resize(255 - de, (W, H)).astype(np.float32) - 40) * 1.6, 0, 255).astype(np.uint8)
        pele = lambda tx, m: imprime(im, tx, m, s.dots, pal["papel"], pal["tinta"], pal["spot"], resp, luz, pal["aura"][1])
        pele(corpo, mb); s.pano(im, t, e, pal)
        if abs(e["om"]) > 2 or abs(e["co"]) > 2: tinge(im, cv2.min(cv2.warpAffine(ma, np.float32([[1, 0, -8 * z], [0, 1, 10 * z]]), (W, H)), mb), pal["tinta"])
        pele(br, ma); ol = sm(F, F + .3, t) * (.7 + .3 * sm(a["aperta"], S, t)) if t < X else 1 - sm(V - .3, V + .5, t)
        if ol > .02: s.olhos(im, t, e, ol, pal)
        s.fumaca(im, t, e, pal); s.chao(im, t, e, pal); raio(Lf); s.pedras2(im, t, e, pal, True, S, X)
        s.pipo_cena(im, t, e, pal)
        q = i - round(X * s.c["fps"])
        im = s.ondas(im, t)
        if q in (0, 1): im = s.impacto(im, sil, q)
        im = s.gira(im, e["giro"], e["zoom"]); return s.fecha(im, t, e, pal, (230, 224, 210) if q in (0, 1) else None)

    def pipo_cena(s, im, t, e, pal):
        """ela sobe numa pedra que levita e acha que é força dela; no golpe, vira pipoquinha e a pedra desce"""
        a = s.at; S, X = a["silencio"], a["explode"]; x, y, esc = s.onde_pipo(t); tp = X + .5; dt = t - tp; y += 9 * math.sin(2 * math.pi * t / 2); F = s.T; br = 14 * math.sin(t * 36)
        y += 780 * (1 - min(saida(t / .4), 1 - sm(F - .4, F, t)))   # entra e sai por baixo: é o que esconde a troca pipoca/espiga no loop
        if dt >= 0: p = {"boca": "o" if dt < .9 else "sorriso_torto", "olhar": "baixo" if .5 < dt < 1.3 else "camera"}; f = 0.
        elif t < 1.5: p = {"olhar": "esq", "boca": "o"}; f = 0.
        elif t < 4.6: f = sm(1.5, 2., t) * .6; p = {"boca": "triste", "palpebra": .35, "_arts": {"l": (62 + br * f, -30), "r": (62 - br * f, -30)}}
        elif t < 7.2: f = .45; p = {"boca": "sorriso", "olhar": "baixo" if t < 5.4 else "camera", "_arts": {"l": (118 + br * .4, -20), "r": (118 - br * .4, -20)}}   # acha que levitou sozinha
        elif t < S: f = .6 + .5 * sm(7.2, S, t); p = {"boca": "triste", "palpebra": .4, "_arts": {"l": (70 + br * f, -40), "r": (70 - br * f, -40)}}
        else: f = 1.25; p = {"boca": "reta", "_pisca": 1.}
        s.pipo2(im, x, y, esc, t, e, pal, p, f, dt, luz=.8 if S <= t < X else 1., aura_=None if S <= t < X else (pal["tinta"], pal["aura"][1]))
