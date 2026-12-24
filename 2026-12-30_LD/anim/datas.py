"""Três datas ao mesmo tempo, 10h às 11h UTC: a Terra vista do espaço (texturas da NASA, luz do Sol na posição real de 1º de janeiro, 10h30 UTC).
ONTEM = violeta, só na Samoa Americana e em Niue (UTC-11); AMANHÃ = ciano, nas ilhas Line (UTC+14); HOJE = dourado, o resto do planeta.
0 s os três se chocam; 3,2 s o relógio de Brasília; 8 s o Amanhã nasce em Kiritimati; 13,8 s o Ontem se segura; 19,3 s o Hoje; 22,5 s escuro; 23,5 s 8h: o Ontem cai; 27,4 s o planeta gira e recomeça."""
from base import *
TX = os.environ.get("TX", "/tmp/ld30/tx"); DIA = cv2.imread(TX + "/dia.jpg")[..., ::-1].copy(); NOI = cv2.imread(TX + "/noite.jpg")[..., ::-1].copy(); TH, TW = DIA.shape[:2]
VIO, OURO, CIA = np.array([178, 92, 255.]), np.array([255, 178, 50.]), np.array([60, 226, 255.])
KIR, ASA = (-157.4, 1.9), (-170.7, -14.3); BSB = (-47.9, -15.8)
GOLPES = [(.35, 1.2), (1.6, .6), (10.4, 1.), (12.9, .5), (15.4, .7), (16.6, .6), (18.1, .8), (20.6, .9), (24.7, .8), (26.0, 1.5), (28.9, .7)]
CAM = [(0, (-166, -4, 2.3)), (.35, (-164, -5, 2.0), "i"), (1.2, (-163, -5, 1.55), "o"), (2.9, (-150, -4, 1.25)), (3.2, (-140, -6, 1.)), (5.2, (-52, -10, .98)), (7.4, (-48, -10, 1.05)), (8.6, (-150, 0, 1.5)), (10.3, (-157, 2, 3.0)), (13.4, (-160, 0, 2.7)), (14.6, (-170, -11, 3.1)), (18.9, (-169, -10, 2.8)), (19.3, (-160, -6, 2.0)), (22.4, (0, 4, .95)), (22.45, (-166, -8, 2.0)), (23.5, (-168, -10, 2.5)), (25.9, (-170, -12, 3.1)), (26.0, (-168, -10, 2.6)), (26.9, (-164, -8, 1.35), "o"), (27.4, (-164, -6, 1.2)), (31.4, (-520, -4, 1.0)), (32.9, (-524, -4, 1.3))]
ROT = [(0, "", ""), (3.2, "7h", "BRASÍLIA"), (8.0, "AMANHÃ", "KIRITIMATI · 0h"), (13.8, "ONTEM", "SAMOA AMERICANA · 23h"), (19.3, "HOJE", "QUASE O PLANETA INTEIRO"), (22.45, "", ""), (23.5, "8h", "BRASÍLIA"), (26.0, "O ONTEM CAI", ""), (27.36, "AMANHÃ, 7h", "TUDO DE NOVO"), (30.2, "HOJE VIRA ONTEM", "")]
r0 = np.random.default_rng(8); ES = [(r0.uniform(0, 1), r0.uniform(0, 1), r0.uniform(.2, 1)) for _ in range(500)]
_y, _x = np.mgrid[0:H, 0:W].astype(np.float32); NUV = cv2.resize(ruido(1024, 8, r0, 7), (2048, 1024))
def vet(lo, la): lo, la = math.radians(lo), math.radians(la); return np.array([math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo)])
SOL = vet((12 - 10.5) * 15, -23.)

class Cena:
    T = 32.9; CX, CY = W / 2, H * (.50 if VERT else .53)
    def base(s, lo, la):
        f = vet(lo, la); r = np.cross([0, 1., 0], f); r /= np.linalg.norm(r); return r, np.cross(f, r), f
    def pj(s, lo, la, alt, B, R):
        v = vet(lo, la) * (1 + alt); return s.CX + s.jx + R * (v @ B[0]), s.CY + s.jy - R * (v @ B[1]), v @ B[2]
    def soma(s, im, m, cor, r, g):
        q = 8 if r > 20 else 4; k = cv2.resize(cv2.GaussianBlur(cv2.resize(m, (W // q, H // q), interpolation=cv2.INTER_AREA), (0, 0), r / q), (W, H)); im += (k.astype(np.float32) * (g / 255.))[..., None] * cor.astype(np.float32)
    def ser(s, im, lo, la, cor, t, B, R, forca, alvo=None, seed=0):
        """a data como ser de luz: coluna que nasce da ilha, com chamas, e um braço que chicoteia o alvo"""
        if forca <= .02: return
        x, y, z = s.pj(lo, la, 0, B, R)
        if z < .05: return
        m = np.zeros((H, W), np.uint8); fino = np.zeros((H, W), np.uint8); topo = s.pj(lo, la, .42 * forca, B, R); dx, dy = topo[0] - x, topo[1] - y; n = math.hypot(dx, dy)
        if n < R * .24: dx, dy, n = 0, -R * .24 * forca, R * .24 * forca   # vista de cima: a chama sobe na tela
        ux, uy = dx / n, dy / n
        for k in range(7):
            p = []; w = (k - 3) / 3
            for i in range(22): u = i / 21; o = (w * .09 * math.sin(math.pi * min(1, u * 1.5 + .12)) + .035 * math.sin(u * 9 - t * 9 + k * 2 + seed) * u) * R * forca; p.append((x + dx * u * (1 - .25 * abs(w)) - uy * o, y + dy * u * (1 - .25 * abs(w)) + ux * o))
            cv2.polylines(m, [np.int32(p)], False, 255, max(2, int(R * .016 * forca)), cv2.LINE_AA); cv2.polylines(fino, [np.int32(p)], False, 255, max(1, int(R * .0035)), cv2.LINE_AA)
        if alvo:
            ax, ay, az = s.pj(*alvo[:2], .05, B, R); k = alvo[2]; hx, hy = x + dx * .72, y + dy * .72; ex, ey = hx + (ax - hx) * k, hy + (ay - hy) * k; p = []
            for i in range(30): u = i / 29; a = math.sin(math.pi * u); p.append((hx + (ex - hx) * u - (ey - hy) * .35 * a * (1 - k * .6) + a * R * .03 * math.sin(u * 14 - t * 30), hy + (ey - hy) * u + (ex - hx) * .35 * a * (1 - k * .6) - a * R * .10 * (1 - k)))
            cv2.polylines(m, [np.int32(p)], False, 255, max(3, int(R * .022)), cv2.LINE_AA); cv2.polylines(fino, [np.int32(p)], False, 255, max(2, int(R * .006)), cv2.LINE_AA)
        s.soma(im, m, cor, R * .07, 1.7); s.soma(im, m, cor, R * .016, .9); im += (fino.astype(np.float32) / 255)[..., None] * (cor * .4 + 150)
    def quadro(s, t):
        t = min(t, s.T - .001); breu = 22.45 <= t < 23.5; lo, la, z = curva(t, CAM); esc = .05 if breu else 1.; R = (505. if VERT else 455.) * z; f = sum(30 * g * math.exp(-(t - h) * 7) for h, g in GOLPES if 0 <= t - h < 1); s.jx, s.jy = treme(t, 0 if breu else f); B = s.base(lo, la)
        im = np.zeros((H, W, 3), np.float32); im[:] = (3, 5, 11)
        for x, y, b in ES: X, Y = int((x * W - lo * 3) % W), int(y * H); im[Y, X] += 230 * b * (.25 if breu else 1); b > .85 and Y + 1 < H and X + 1 < W and im[Y:Y + 2, X:X + 2].__iadd__(120 * b * esc)
        X, Y = (_x - s.CX - s.jx) / R, -(_y - s.CY - s.jy) / R; r2 = X * X + Y * Y; den = r2 < 1; Zz = np.sqrt(np.clip(1 - r2, 0, 1)); N = [X * B[0][i] + Y * B[1][i] + Zz * B[2][i] for i in range(3)]
        lon = np.arctan2(N[0], N[2]); lat = np.arcsin(np.clip(N[1], -1, 1)); u, v = ((lon / 6.283185 + .5) * TW).astype(np.float32), ((.5 - lat / 3.14159265) * TH).astype(np.float32); d = cv2.remap(DIA, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32); n = cv2.remap(NOI, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP).astype(np.float32); nu = cv2.remap(NUV, (u * 2048 / TW + t * 3) % 2047, v * 1024 / TH, cv2.INTER_LINEAR); nu = np.clip((nu - .56) * 4, 0, .8)[..., None]
        l = N[0] * SOL[0] + N[1] * SOL[1] + N[2] * SOL[2]; k = np.clip(l * 4 + .5, 0, 1)[..., None]; dia = (d * 1.15 + 6) * (1 - nu) + 235 * nu; noi = d * np.array([.13, .20, .36], np.float32) + n * 1.5 + 26 * nu; g = dia * np.clip(l * 1.3 + .12, .06, 1.1)[..., None] * k + noi * (1 - k); borda = (1 - Zz) ** 3
        # territórios das datas: distância angular às ilhas
        lod, lad = lon * 57.29578, lat * 57.29578
        def dist(c, ex=1., ey=1.): q = (lod - c[0] + 180) % 360 - 180; return np.hypot(q * ex, (lad - c[1]) * ey)
        ond = .55 * np.sin(lod * .8 + t * 4) + .55 * np.sin(lad * .95 - t * 3.4) + .35 * np.sin((lod + lad) * 1.7 + t * 7)
        amr = float(curva(t, [(0, 8), (3, 8), (8.0, .1), (10.4, 1.0, "i"), (10.8, 8.5, "o"), (15.4, 7.5), (22.4, 8.), (26.0, 8), (27.3, 11, "o"), (32.9, 11)])); ont = float(curva(t, [(0, 8), (13.8, 7.5), (18.9, 6.5), (24.7, 5.5), (25.95, 3.2), (26.0, 3), (26.35, 0, "i")])); ga = float(curva(t, [(0, .5), (3.2, .22), (13.7, .22), (19.3, .25), (20.6, .75, "o"), (22.4, .5), (23.5, .5), (26.4, .8), (28, .4), (32.9, .3)]))
        da, do = dist(KIR, 1., .75) + ond, dist(ASA, 1.1, 1.) - ond; MA = np.clip((amr - da) * .9, 0, 1); MO = np.clip((ont - do) * .9, 0, 1) * (1 - MA); BA, BO = np.exp(-((da - amr) / .8) ** 2) * (amr > .4), np.exp(-((do - ont) / .8) ** 2) * (ont > .4)
        cH, cA = OURO, CIA
        if t > 27.3:   # o dia novo anda da linha da data para o oeste; o que era Hoje vira Ontem
            sw = 300 * sm(27.3, 31.4, t); oe = (-163 + 9 * np.sin(lad * .04) - lod) % 360; F_ = np.clip((sw - oe) * .5, 0, 1); BF = np.exp(-((oe - sw) / 1.6) ** 2) * (sw < 299); q = sm(29.6, 31.2, t); MA = np.maximum(MA * (1 - q), F_); BA = np.maximum(BA * (1 - q), BF); cA = CIA * (1 - q) + OURO * q; cH = OURO * (1 - q) + VIO * q; ga = max(ga, .5 * q + .3); nA = np.clip((9 * mola(t - 31.5, 9, 5) - dist(KIR, 1., .75) + ond) * .9, 0, 1) if t > 31.5 else 0 * MA; MA = MA * .45
        ond2 = .5 + .5 * np.sin(dist(BSB) * .32 - t * 7); MH = (1 - MA - MO) * ga * (.42 + .10 * ond2)
        g = g * (1 - .45 * (MA + MO) - .15 * MH)[..., None] + ((MA * 95 + BA * 240)[..., None] * (cA / 255) + (MO * 95 + BO * 240)[..., None] * (VIO / 255) + (MH * 80 + (BA + BO) * 60 * ga)[..., None] * (cH / 255)) .astype(np.float32)
        if t > 31.5: g = g * (1 - .6 * nA)[..., None] + (nA * 150)[..., None] * (CIA / 255).astype(np.float32)
        g += (borda * 170)[..., None] * np.array([.35, .62, 1], np.float32) * np.clip(l + .7, .15, 1)[..., None]
        aa = np.clip((1 - np.sqrt(r2)) * R, 0, 1)[..., None]; im = im * (1 - aa) + g * esc * 1.4 * aa if breu else im * (1 - aa) + g * aa; at = np.exp(-np.clip(np.sqrt(r2) - 1, 0, 9) * 14) * (~den); im += (at * 80 * esc)[..., None] * np.array([.3, .6, 1], np.float32)
        # os seres
        def braco(hs):   # estende até o alvo no instante do golpe
            q = [t - h for h in hs]; return max([math.exp(-((x) / (.16 if x < 0 else .34)) ** 2) for x in q] + [0.])
        fo = (.12 if breu else 1.); fam = min(1.25, amr / 8) * fo if t > 10.3 or t < 8 else .12; fot = (ont / 7.5) * fo; fh = float(curva(t, [(0, 1), (2.8, .8), (3.3, 0), (19.2, 0), (20.6, 1.2, "o"), (22.4, .8), (23.6, .6), (26, 1.1, "i"), (27.4, .5), (28.2, 0)])) * fo
        if amr < 40 and t < 29.6: s.ser(im, *KIR, CIA, t, B, R, fam, (*ASA, braco([.35, 1.6, 12.9, 15.4, 18.1, 24.7])), 1)
        t > 31.6 and s.ser(im, *KIR, CIA, t, B, R, .9 * saida((t - 31.6) / .4), None, 1); s.ser(im, *ASA, VIO, t, B, R, fot, (*KIR, braco([.35, 16.6])), 5)
        for q in (-178, -140) if t < 4 or t > 18.5 else (): s.ser(im, q, -22 if q < -160 else 10, OURO, t, B, R, fh * .8, (*(ASA if q < -160 else KIR), braco([.35, 1.6, 20.6, 24.7, 26.0])), 9 + q)
        # golpes: centelhas e onda na esfera
        for i, (h, gq) in enumerate(GOLPES):
            e = t - h
            if 0 <= e < 1.3 and not breu:
                c = (-164, -6) if h < 3 else KIR if h in (10.4, 12.9, 28.9) else ASA; x, y, zz = s.pj(*c, .06, B, R)
                if zz > 0:
                    cor = CIA if h in (10.4, 15.4, 18.1, 28.9) else VIO if h == 16.6 else OURO; m = np.zeros((H, W), np.uint8); r = random.Random(i)
                    for _ in range(int(70 * gq)): a = r.uniform(0, 6.283); v_ = r.uniform(.15, 1) * R * .75 * gq ** .5; p = v_ * saida(e / 1.3); q = p * .86; cv2.line(m, (int(x + math.cos(a) * q), int(y + math.sin(a) * q)), (int(x + math.cos(a) * p), int(y + math.sin(a) * p)), int(255 * (1 - e / 1.3)), max(1, int(R * .005)), cv2.LINE_AA)
                    s.soma(im, m, cor, R * .02, 1.6); im += (m.astype(np.float32) / 255)[..., None] * 200
                    m = np.zeros((H, W), np.uint8); cv2.circle(m, (int(x), int(y)), int(R * .06 * gq), 255, -1, cv2.LINE_AA); s.soma(im, m, cor * .5 + 128, R * .10 * gq, 2.4 * math.exp(-e * 5)); da_ = dist(c); im += (np.exp(-((da_ - e * 75 * gq) / 2.2) ** 2) * den * 170 * (1 - e / 1.3))[..., None] * (cor / 255).astype(np.float32)
        im = np.clip(im, 0, 255); im = (255 * (1 - np.exp(-(im / 255) ** 1.12 * 1.55)) * 1.16).clip(0, 255).astype(np.uint8)
        # letreiros
        a, w1, w2 = [q for q in ROT if q[0] <= t][-1]; dt = t - a; al = min(1, dt * 4); yt = H * (.135 if VERT else .13)
        if w1:
            cor = (190, 120, 255) if "ONTEM" in w1 else (110, 236, 255) if w1.startswith("AMANHÃ") else (255, 204, 90); g = im.copy(); hh = 150 if VERT else 128; escreve(g, w1, W / 2, yt, hh, cor, min(W * .88, texto_px(w1, hh).shape[1]), 1 + .25 * math.exp(-dt * 9), 0, 7, (5, 7, 16)); w2 and escreve(g, w2, W / 2, yt + hh * .5 + 46, 46 if VERT else 40, (240, 240, 235), None, 1, 0, 4, (5, 7, 16)); im = cv2.addWeighted(g, al, im, 1 - al, 0)
            if w2 == "BRASÍLIA":   # marca de Brasília no globo
                x, y, zz = s.pj(*BSB, .0, B, R); zz > .2 and (cv2.circle(im, (int(x), int(y)), int(9 + 8 * abs(math.sin(t * 4))), (255, 220, 120), 3, cv2.LINE_AA), cv2.circle(im, (int(x), int(y)), 6, (255, 255, 240), -1, cv2.LINE_AA))
        # Pipo em órbita, dentro de um capacete, trocando de chapéu a cada data
        px, py = (W * .86, H * .745 + 10 * math.sin(t * 1.3)) if VERT else (W * .90, H * .90 + 8 * math.sin(t * 1.3)); lado = (178, 92, 255) if 13.8 <= t < 19.3 else (60, 206, 240) if 8 <= t < 13.8 or t > 27.4 else (255, 178, 50); e = .17 if VERT else .19; susto = any(0 < t - h < .7 and g_ > .75 for h, g_ in GOLPES); pipo(im, px, py, e, t, "o" if susto else "sorriso", "esq", 0, 0, 0, 10 * math.sin(t * .9), lado, .3 if breu else 1., borda=False); c = (int(px), int(py - 285 * e)); o = im.copy(); cv2.circle(o, c, int(430 * e), (150, 200, 240), -1, cv2.LINE_AA); cv2.addWeighted(o, .10 * (1 if not breu else .3), im, 1 - .10 * (1 if not breu else .3), 0, im); cv2.circle(im, c, int(430 * e), tuple(int(v * (1 if not breu else .3)) for v in (190, 220, 245)), 3, cv2.LINE_AA)
        return im
