"""Composição em luz linear: céu com lente, manto, Sol real, figuras, ondas, brilho, letras. Uso: python3 comp.py CENA PASTA SAIDA.jpg"""
import json, math, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import cv2, numpy as np
from PIL import Image, ImageDraw
from base2d import *
from estampa import fonte
from exr import le
from quadros_sol import CENAS
F3 = np.float32; bl = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def largo(a, s):
    """desfoque grande, feito pequeno"""
    k = max(1, int(s / 4)); h, w = a.shape[:2]; q = cv2.resize(a, (max(8, w // k), max(8, h // k)), interpolation=cv2.INTER_AREA); return cv2.resize(bl(q, s / k), (w, h), interpolation=cv2.INTER_CUBIC)
class Comp(Base):
    def __init__(s): super().__init__(); s.R2 = np.random.default_rng(1); s.n3 = [ruido(1024, k, np.random.default_rng(40 + k), 6) for k in (3, 5, 9, 18)]
    def ru(s, i, X, Y): return leva(s.n3[i], np.float32(X) % 1024, np.float32(Y) % 1024, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    def camada(s, f):
        a = np.nan_to_num(le(f)); a = np.minimum(a, 60.); L = a[..., :3].max(2, keepdims=True) + 1e-6; a[..., :3] *= L ** -.20 * 1.12; return cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC if a.shape[0] < H else cv2.INTER_AREA).clip(0)
    def poeira(s, C):
        """nuvens: azul fundo do lado da Gravidade, brasa do lado da Pressão"""
        X, Y = s.xx, s.yy; a = s.ru(0, X * .8, Y * .8); b = s.ru(1, X * .9 + 220 * a, Y * .9 + 160 * a); c = s.ru(2, X * 1.1 + 260 * b, Y * 1.1 - 200 * b); g = C["eixo"]; d = ((X - 270) * g[0] + (Y - 480) * g[1]) / 480; fr = np.clip(.5 - d * 1.1, 0, 1); qu = np.clip(.5 + d * 1.1, 0, 1); n = np.clip(b * 1.5 - .45, 0, 1) ** 1.6 * (.35 + 1.1 * c); fi = np.clip(1 - np.abs(c - .5) * 9, 0, 1) ** 3 * n
        return ((n * fr)[..., None] * F3([.08, .19, .70]) + (n * qu)[..., None] * F3([.85, .20, .05]) + (fi * fr)[..., None] * F3([.12, .26, .8]) * .5 + (fi * qu)[..., None] * F3([1., .32, .07]) * .5) * C.get("poeira", 1.)
    def raios(s, pts, n, esp, sem, desvio):
        """descargas quebradas ao longo de uma linha"""
        g = np.random.default_rng(sem); m = np.zeros((h2, w2), np.uint8)
        for k in range(n):
            p = np.float32(pts) / 2
            for o in range(7): q = (p[1:] + p[:-1]) / 2; e = np.linalg.norm(p[1:] - p[:-1], axis=1, keepdims=True); q = q + g.normal(0, 1, q.shape) * e * desvio * (1.7 if o == 0 else 1); r = np.empty((len(p) + len(q), 2), np.float32); r[::2] = p; r[1::2] = q; p = r
            cv2.polylines(m, [np.int32(p * 8)], False, int(g.uniform(90, 255)) if k else 255, esp if k == 0 else 1, cv2.LINE_AA, 3)
        return m.astype(np.float32) / 255
    def placa(s, C, sx, sy, R, t):
        """onde as duas forças se encontram: lâmina fina de luz, com fios frios de um lado e quentes do outro. arco = distância do centro (0 = reta que passa pelo Sol)"""
        ang, arco, forca, alc = C; X, Y = (s.xx - sx / 2) * 2, (s.yy - sy / 2) * 2; nx, ny = math.cos(ang), math.sin(ang); a = s.ru(1, s.xx * .9, s.yy * .9); b = s.ru(2, s.xx * .8 + 190 * a, s.yy * .8 - 150 * a); c = s.ru(3, s.xx * .5 + 120 * b, s.yy * .5 + 160 * a)
        if arco: r = np.hypot(X, Y); d = arco * R - r; p = np.arctan2(X * -ny + Y * nx, X * nx + Y * ny) * arco * R
        else: d = X * nx + Y * ny; p = -X * ny + Y * nx
        l = d + 150 * (a - .5) + 60 * (b - .5); env = np.exp(-(p / alc) ** 2) * forca; nu = np.exp(-(l / 5.) ** 2) * 2.4 + np.exp(-(l / 20.) ** 2) * .7 + np.exp(-np.abs(l) / 80.) * .28; f = np.clip(1 - np.abs(b - .5) * 11, 0, 1) ** 2.2 + .7 * np.clip(1 - np.abs(c - .5) * 10, 0, 1) ** 3; fi = f * np.exp(-np.abs(l) / 190.) * 1.5; q = (np.exp(-(np.mod(l * np.sign(l), 95.) - 40) ** 2 / 40.) * np.exp(-np.abs(l) / 230.) * .22) * (.3 + a)
        o = (nu * env)[..., None] * F3([1.05, 1.02, 1.25]) + ((fi + q) * env * (l < 0))[..., None] * F3([.28, .58, 1.7]) + ((fi + q) * env * (l >= 0))[..., None] * F3([1.8, .70, .16]); o *= (1 - .72 * np.clip((R - np.hypot(X, Y)) / 30, 0, 1))[..., None]; return cv2.resize(o + largo(o, 10) * .5, (W, H), interpolation=cv2.INTER_CUBIC)
    def quadro(s, nome, pasta):
        C = CENAS[nome]; Q = C["comp"]; cam = C["cam"]; pos, alv = cam["pos"], cam["alvo"]; D = np.linalg.norm(alv - pos); z = (alv - pos) / D; x = np.cross(z, V3(0, 1, 0)); x /= np.linalg.norm(x); y = np.cross(x, z); ro = math.radians(cam.get("rola", 0)); f = W / cam["larg"] * D
        def pr(p): d = np.array(p, float) - pos; a, b, c = d @ x, d @ y, d @ z; a, b = a * math.cos(ro) + b * math.sin(ro), -a * math.sin(ro) + b * math.cos(ro); return 540 + a * f / c, 960 - b * f / c, f / c
        sx, sy, k = pr((0, 0, 0)); R = C["Rs"] * k; X, Y = s.xx - sx / 2, s.yy - sy / 2; r = np.hypot(X, Y) * 2 + 1e-3; an = np.arctan2(Y, X); t = Q.get("t", 3.)
        # lente em volta da Gravidade: a luz das estrelas desvia
        dx = dy = 0
        for p, E in Q.get("lentes", []): a, b, k2 = pr(p); u, v = s.xx - a / 2, s.yy - b / 2; d2 = u * u + v * v + 30; e = (E * k2 / 2) ** 2; dx = dx - u * e / d2; dy = dy - v * e / d2
        ceu = s.ceu(t, 1., dx, dy) * 1.25; po = s.poeira(Q) ; po = leva(po, s.xx + dx, s.yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) if Q.get("lentes") else po; im = cv2.resize(ceu + po, (W, H), interpolation=cv2.INTER_CUBIC) * Q.get("ceu", 1.)
        if os.path.exists(f"{pasta}/{nome}_manto.exr"): a = s.camada(f"{pasta}/{nome}_manto.exr"); im = im * (1 - a[..., 3:].clip(0, 1)) + a[..., :3] * Q.get("manto", 1.)
        # ondas: o próprio espaço é empurrado (refração) e a crista brilha pouco
        o = Q.get("ondas"); XX, YY = s.XX - sx, s.YY - sy; rr = np.hypot(XX, YY) + 1e-3; a = s.ru(1, s.XX * .5, s.YY * .5)
        if o:
            am, lam, alc, f0 = o; q = (rr - R) / lam + .55 * (a - .5) - f0; env = np.exp(-np.clip(rr - R, 0, None) / alc) * np.clip((rr - R) / 60, 0, 1); des = am * np.sin(2 * math.pi * q) * env; im = np.dstack([leva(im[..., k_], s.XX + XX / rr * des * e_, s.YY + YY / rr * des * e_, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) for k_, e_ in enumerate((.90, 1., 1.11))]); cr = np.clip(np.sin(2 * math.pi * q + .9), 0, 1) ** 14 * env * np.clip(s.ru(2, np.arctan2(YY, XX) * 320 + 512, rr * .12) * 2.2 - .6, 0, 1.3); lado = np.clip(.5 + (XX * Q["eixo"][0] + YY * Q["eixo"][1]) / (rr * 1.4), 0, 1)[..., None]; im += cr[..., None] * (F3([.30, .60, 1.5]) * (1 - lado) + F3([1.5, .62, .16]) * lado) * Q.get("crista", .5)
        if R > 2: y0, y1 = max(0, int(sy - R)), int(sy + R); d_ = np.clip((R - rr[y0:y1]) / 3, 0, 1)[..., None]; s.sol(im, t, sx, sy, R, Q.get("br", 1.), Q.get("qu", .1)); a = im[y0:y1]; L = a.max(2, keepdims=True); a[:] = a * (1 - d_ + d_ * np.clip(L, .02, 9) ** .55 * .95)
        if "extra_sol" in Q: Q["extra_sol"](s, im, sx, sy, R, t)
        # frente de choque atrás das figuras
        if "placa" in Q: im += s.placa(Q["placa"], sx, sy, R, t)
        l = np.zeros((h2, w2, 3), np.float32)
        for pts, n, esp, sem, dv, cor, forca in Q.get("raios", []): m = s.raios([pr(p)[:2] for p in pts], n, esp, sem, dv); l += (m * 1.5 + bl(m, 3) * 1.2 + largo(m, 14) * 1.6)[..., None] * F3(cor) * forca
        if l.any(): im += cv2.resize(l, (W, H)) 
        # partículas arrastadas pelo choque
        g = np.random.default_rng(9); m = np.zeros((H, W, 3), np.float32); n = Q.get("part", 500)
        for i in range(n): b = g.uniform(0, 6.283); d = R * (1.05 + 2.4 * g.random() ** 1.6); L = g.uniform(4, 34) * (1 + d / 900) * Q.get("risco", 1.); c, e = math.cos(b), math.sin(b); fr = c * Q["eixo"][0] + e * Q["eixo"][1] < 0; cor = (.35, .65, 1.6) if fr else (1.6, .70, .18); v_ = float(g.uniform(.1, 1.) ** 2) * 1.5; e_ = int(g.integers(1, 3)); cv2.line(m, (int((sx + c * d) * 8), int((sy + e * d) * 8)), (int((sx + c * (d + L)) * 8), int((sy + e * (d + L)) * 8)), [v * v_ for v in cor], e_, cv2.LINE_AA, 3)
        im += m
        for quem in Q.get("ordem", "gp"):
            f_ = f"{pasta}/{nome}_{quem}.exr"
            if not os.path.exists(f_): continue
            a = s.camada(f_); al = a[..., 3:].clip(0, 1); c = a[..., :3]; q = cv2.resize(al, (270, 480), interpolation=cv2.INTER_AREA); h_ = np.clip(largo(q, 13) * .8 + largo(q, 40) * .6, 0, 1); fl = cv2.resize(s.ru(2, s.xx * 1.6 + 150 * cv2.resize(a, (w2, h2))[..., 0] * 0, s.yy * 1.2), (270, 480)); au = cv2.resize(h_ * (.35 + fl), (W, H), interpolation=cv2.INTER_CUBIC)[..., None] * F3((.05, .16, .62) if quem == "g" else (.75, .20, .03)) * Q.get("aura", {}).get(quem, .6); im += au * (1 - al); im = im * (1 - al) + c * Q.get("exp", {}).get(quem, 1.)
        # contato das palmas
        for p, cor, e in Q.get("contato", []): a, b, k2 = pr(p); d2 = (s.XX - a) ** 2 + (s.YY - b) ** 2; im += (np.exp(-d2 / (2 * (16 * e) ** 2)) * 1.2 + .30 * np.exp(-np.sqrt(d2) / (34 * e)))[..., None] * F3(cor)
        im += m * .22
        E = dict(fg=Q.get("fg", .6), fp=Q.get("fp", .6), br=Q.get("br", 1.), vida=1., ceu=1.); s.sol_tela = (sx, sy); s.pipo(im, t, E, *Q["pipo"]); return s.revela(im * Q.get("expo", 1.), Q)
    def revela(s, im, Q):
        p = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA); L = p.max(2, keepdims=True); p = p * np.clip((L - .75) / (L + 1e-4), 0, 1); p = np.minimum(p, 9); g = bl(p, 1.6) * .16 + bl(p, 5) * .12 + bl(p, 15) * .10 + bl(p, 42) * .09; im = im + cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC) * Q.get("bloom", 1.); vi = 1 - .38 * (((s.XX - 540) / 780) ** 2 + ((s.YY - 940) / 1300) ** 2); im = np.clip(im * vi[..., None], 0, None)
        m = im.max(2, keepdims=True) + 1e-5; n = 1 - np.exp(-m * 1.12); c = im / m; de = np.clip((m - 1.1) / 6, 0, .62); c = c * (1 - de) + de; im = np.clip(c * n, 0, 1) ** (1 / 1.22); im = np.clip(im * 1.03 - .012, 0, 1); im = im + (im - im * im) * (im - .5) * .35; gr = cv2.resize(s.R2.normal(0, 1, (h2, w2)).astype(np.float32), (W, H)) * .010; return (np.clip(im + gr[..., None], 0, 1) * 255).astype(np.uint8)
    def letras(s, im, txt, cred="PIPOPOP  /  SOL: NASA/SDO, EQUIPE AIA"):
        q = Image.new("L", (W, H)); d = ImageDraw.Draw(q); f = fonte("Archivo.ttf", 64, [700, 100]); ls = txt.split("\n"); [d.text((540, 1590 + 76 * i - 38 * (len(ls) - 1)), l, font=f, fill=255, anchor="mm") for i, l in enumerate(ls)]; q = np.array(q); so = bl(cv2.dilate(q, np.ones((9, 9), np.uint8)), 9) / 255.; r = im.astype(np.float32) * (1 - so[..., None] * .72); r += (q / 255.)[..., None] * (F3([252, 246, 234]) - r); q = Image.new("L", (W, 40)); ImageDraw.Draw(q).text((56, 8), cred, font=fonte("IBMPlexMono-Medium.ttf", 20), fill=150); b = r[1836:1876]; b += (np.array(q) / 255.)[..., None] * (235 - b); return r.clip(0, 255).astype(np.uint8)
if __name__ == "__main__":
    s = Comp(); nome, pasta, saida = sys.argv[1:4]; im = s.letras(s.quadro(nome, pasta), CENAS[nome]["comp"]["txt"]); Image.fromarray(im).save(saida, quality=94)
