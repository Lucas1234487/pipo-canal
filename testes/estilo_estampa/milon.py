"""DO FRACO AO FORTE: o mesmo homem ergue quatro cargas do chão ao ombro (agacha, trava no meio, treme, sobe) e, no meio,
a lente mostra por que ele fica mais forte: a carga puxa a fibra, a fibra fabrica proteína e engrossa."""
import math, random
import cv2, numpy as np
from estampa2 import Estampa2, ELIPSE
from estampa import W, H, TINTA_FPS, cl, sm, sma, saida, mola, curva, tinge, imprime, fundo_px
from confronto import Bicho, CREME
AMARELO = (255, 208, 0)
#            bicho, meio da barriga na obra, escala por largura, quanto afunda no ombro
CARGA = [("bezerro", (690, 615), .86, 30), ("novilho", (560, 1420), .47, 34), ("boi", (640, 760), .70, 40), ("touro", (640, 862), .86, 46)]
PE = [330, 490, 262, 280]   # da barriga ao casco, na obra
FORCA = [0., .38, .72, 1.12]; ESC = [.66, .73, .80, .87]

class Milon(Estampa2):
    D = 0.   # atraso da história quando há abertura antes dela (MilonV2)
    def __init__(s, cfg):
        super().__init__(cfg); s.h, s.cab = Bicho("beham", 26), Bicho("beham_cabeca", 6); s.b = [Bicho(c[0], 24) for c in CARGA]

    def dobra_h(s, t, forca, agacha=0., passo=0.):
        """engrossa em volta do eixo de cada membro; agacha dobra os joelhos e inclina o tronco sobre o quadril"""
        w = 2 * math.pi * round(s.T) / s.T; L = .70 + .36 * forca
        def f(x, y):
            X, Y = np.asarray(x, float), np.asarray(y, float); pe = sma(800, 880, Y); esq = sma(600, 560, X)
            ex = 550 + (Y - 850) * -.72; dr = 700 + (Y - 850) * -.17; eixo = (ex * esq + dr * (1 - esq)) * pe + 610 * (1 - pe); lg = L * (1 - pe) + (L + .04) * pe
            solto = sma(760, 800, X) * sma(660, 700, Y); x2 = eixo + (X - eixo) * (lg * (1 - solto) + solto) - solto * (1 - L) * 140; y2 = Y + solto * 14 * np.sin(X * .02 - w * t); x2 = x2 + solto * 8 * np.sin(Y * .05 + w * t)
            tr = sma(560, 380, Y) * forca; x2 = x2 + tr * (X - 620) * .06; y2 = y2 - tr * 10
            u = np.clip((Y - 780) / 332, 0, 1); x2 = x2 + np.sin(np.pi * u) * agacha * (70 * (1 - esq) - 62 * esq); y2 = np.where(Y > 780, 1112 - (1112 - y2) * (1 - .46 * agacha), y2 + .46 * 332 * agacha)   # joelhos para fora, quadril desce
            q = sma(800, 640, Y) * (1 - solto); g = math.radians(27 * agacha); hx, hy = 610, 780 + .46 * 332 * agacha; dx, dy = x2 - hx, y2 - hy; return x2 + q * (dx * math.cos(g) - dy * math.sin(g) - dx), y2 + q * (dx * math.sin(g) + dy * math.cos(g) - dy)
        return f

    def dobra_b(s, i, t, mole):
        w = 2 * math.pi * round(s.T) / s.T; cx, cy = CARGA[i][1]; e = 1 / CARGA[i][2]
        def f(x, y):
            x, y = np.asarray(x, float), np.asarray(y, float); k = np.clip((y - cy) * CARGA[i][2] / 220, 0, 1); lado = np.sign(x - cx); ar = ((x - cx) * CARGA[i][2] / 420) ** 2
            return x + k * e * mole * (22 * np.sin(w * t + (lado > 0) * 1.4) + lado * 10), y + ar * e * 22 * mole * (1 + .5 * math.sin(w * t)) - k * e * 16 * mole
        return f

    def homem(s, x, y, esc, i, forca, t, h=1., agacha=0., treme=0., incl=0.):
        """homem com a carga i na altura h (0 = no chão, 1 = no ombro, mais que 1 = acima): de trás para a frente"""
        dh = s.dobra_h(t, forca, agacha); jx, jy = treme * math.sin(t * 77), treme * .6 * math.sin(t * 91 + 1); p = ((610, 1112), (x + jx * .5, y), esc, incl); o = [("h", s.cab.desenha(p, dh))]
        ox, oy = [float(v) for v in s.h.ponto(620, 338, p, dh)]; n = CARGA[i]; k = esc * n[2]; ch = y - PE[i] * k + 6; om = oy + n[3] * esc; by = ch + (om - ch) * min(h, 1.) - max(0, h - 1) * 300 * esc; bx = x + 40 * esc + (ox - x - 40 * esc) * sm(.2, 1., h)
        b = s.b[i].desenha((n[1], (bx + jx, by + jy), k, incl + treme * .35 * math.sin(t * 63) + 2. * math.sin(2 * math.pi * round(s.T) * t / s.T) * (h > .9)), s.dobra_b(i, t, .35 + .65 * sm(.15, .5, h)))
        o += [("b", b), ("h", s.h.desenha(p, dh))] if h > .55 else [("h", s.h.desenha(p, dh))]
        if h <= .55: o.insert(0, ("b", b)); o = [o[0], o[1], o[2]]
        return o

    def junta(s, L): m = L[0][1][..., 2].copy(); [cv2.max(m, a[..., 2], m) for _, a in L[1:]]; return m
    def tracos(s, L):
        o = np.zeros((H, W), np.uint8)
        for _, a in L: o = np.where(a[..., 2] > 127, np.where(a[..., 0] < 100, 255, 0), o)
        return o.astype(np.uint8)

    def pinta(s, im, L, sil, pal, resp, corluz, borda, fo=1.):
        rb = cv2.dilate(sil, ELIPSE(borda)); tinge(im, cv2.dilate(rb, ELIPSE(4)), pal["tinta"]); tinge(im, rb, pal["papel"]); de = cv2.GaussianBlur(cv2.resize(sil, (W // 4, H // 4)), (0, 0), 3.4); luz = np.clip((cv2.resize(255 - de, (W, H)).astype(np.float32) - 40) * 1.6 * fo, 0, 255).astype(np.uint8)
        for q, a in L:
            m = a[..., 2]
            if q == "h" and a is L[-1][1]: tinge(im, cv2.min(cv2.warpAffine(m, np.float32([[1, 0, 5], [0, 1, -9]]), (W, H)), L[1][1][..., 2]), pal["tinta"])
            imprime(im, a, m, s.dots, pal["papel"], pal["tinta"], pal["spot"] if q == "h" else pal.get("spot_b", pal["aura"][1]), resp, luz, corluz)

    # ---------- os levantamentos: t -> (carga, altura, agachamento, tremor, força do corpo)
    LEV = [(0, (0, 0., 1., 0., 0.)), (.35, (0, 0., 1., 0., 0.)), (.75, (0, .45, .75, 5., 0.)), (1.0, (0, .5, .7, 6., 0.)), (1.5, (0, 1., 0., 0., .04), "i"), (3.0, (0, 1., .05, 0., .04)),
           (8.4, (1, 0., 1., 0., .32)), (8.8, (1, .02, .95, 3., .32)), (9.3, (1, .42, .72, 9., .32)), (10.05, (1, .48, .74, 13., .32)), (10.5, (1, 1., 0., 0., .38), "i"), (11.6, (1, 1., .06, 0., .40)),
           (11.62, (2, 0., 1., 0., .66)), (11.95, (2, .04, .95, 5., .66)), (12.5, (2, .40, .70, 12., .68)), (13.1, (2, .46, .76, 17., .70)), (13.5, (2, 1., 0., 0., .74), "i"), (14.2, (2, 1., .06, 0., .76)),
           (14.22, (3, 0., 1., 0., .98)), (14.6, (3, .02, 1., 9., .98)), (15.2, (3, .30, .80, 18., 1.)), (15.6, (3, .34, .84, 24., 1.)), (15.98, (3, .26, .95, 26., 1.)), (16.0, (3, .30, .86, 6., 1.)), (16.98, (3, .34, .82, 12., 1.05)), (17.0, (3, .5, .5, 0., 1.1)), (17.22, (3, 1.42, -.06, 0., 1.35), "o"), (17.6, (3, 1.34, 0., 0., 1.3)), (18.0, (3, 1., .10, 0., 1.2), "i"), (18.3, (3, 1., 0., 0., 1.15))]

    def lev(s, t):
        k = [c for c in s.LEV if c[0] <= t][-1]; n = next((c for c in s.LEV if c[0] > t), k)
        if n[1][0] != k[1][0]: return k[1]
        v = curva(t, [(k[0], k[1]), (n[0], n[1], *(n[2:] or ("s",)))] if n is not k else [(k[0], k[1])]).tolist(); return (int(k[1][0]), *v[1:])

    def fibras(s, im, t, t0, t1, pal, bat):
        """lente no músculo: a carga estica as fibras, chegam proteínas, as fibras engrossam"""
        k = mola(t - t0, 12, 5.5) * (1 - sm(t1 - .25, t1, t))
        if k < .03: return
        cx, cy, R = 540, 900, int(405 * k); d = t - t0; m = np.zeros((H, W), np.uint8); cv2.circle(m, (cx, cy), R, 255, -1, cv2.LINE_AA)
        for ex, c in ((30, pal["tinta"]), (18, pal["papel"]), (0, (122, 18, 16))): z = np.zeros((H, W), np.uint8); cv2.circle(z, (cx, cy), R + ex, 255, -1, cv2.LINE_AA); tinge(im, z, c)
        puxa = (.5 + .5 * math.sin(2 * math.pi * t / s.batida - 1.2)) * sm(.1, .5, d) * (1 - .55 * sm(2.0, 2.8, d)); eng = sm(2.6, 4.7, d); x0, x1 = cx - R - 40, cx + R + 40; T, F, S = [np.zeros((H, W), np.uint8) for _ in range(3)]; tk = int(t * 12); N = 5; xs = np.linspace(x0, x1, 60)
        for q in range(N):   # cada fibra: tubo com estrias; ao puxar, afina no meio e as estrias se afastam
            yc = cy + (q - (N - 1) / 2) * 150 * k; g = (34 + 34 * eng) * k * (1 + .04 * math.sin(q * 2 + t * 3)); af = 1 - .34 * puxa * np.exp(-((xs - cx) / 190) ** 2); tr = 7 * puxa * np.sin(xs * .05 + t * 50 + q); up, dn = yc - g * af + tr, yc + g * af + tr; P = np.int32(np.r_[np.c_[xs, up], np.c_[xs, dn][::-1]] * 8); cv2.fillPoly(F, [P], 255, cv2.LINE_AA, 3); cv2.polylines(T, [P], True, 255, 8, cv2.LINE_AA, 3)
            passo = 30 * (1 + .55 * puxa)
            for j in range(-16, 17):
                x = cx + j * passo + 4 * math.sin(q)
                if x0 < x < x1: a = np.interp(x, xs, up); b = np.interp(x, xs, dn); cv2.ellipse(S, (int(x), int((a + b) / 2)), (7, max(1, int((b - a) / 2))), 0, -90, 90, 255, 4, cv2.LINE_AA)
        F, T, S = [cv2.min(z, m) for z in (F, T, S)]; tinge(im, F, (236, 96, 70)); yy = (np.arange(H)[:, None] - cy) / (150 * k) + (N - 1) / 2; so = np.clip((np.abs((yy + .5) % 1 - .5) + .10 * ((yy + .5) % 1 - .5)) * 520 - 60, 0, 235); tinge(im, np.where(s.dots < so, F, 0).astype(np.uint8), (170, 26, 22)); tinge(im, S, (255, 206, 170)); tinge(im, T, pal["tinta"])
        if .35 < d:   # setas da carga puxando dos dois lados
            f = puxa * k
            for sg in (-1, 1): a = np.array([(0, -46), (0, -20), (70, -20), (70, 20), (0, 20), (0, 46), (-62, 0)], float); a[:, 0] = -a[:, 0]; p = np.int32(np.c_[cx + sg * (R - 118 + 46 * f + a[:, 0]), cy + a[:, 1]]); z = np.zeros((H, W), np.uint8); cv2.fillPoly(z, [p], 255, cv2.LINE_AA); vis = 1 - sm(2.0, 2.3, d); vis > .5 and (tinge(im, cv2.dilate(z, ELIPSE(8)), pal["tinta"]), tinge(im, z, AMARELO))
        if d > 1.9:   # proteínas: contas que entram na lente e encaixam na fibra
            r = random.Random(8); B0, B1, B2 = [np.zeros((H, W), np.uint8) for _ in range(3)]
            for j in range(46):
                n = 2.1 + j * .055; u = sm(n, n + .55, d)
                if u <= 0: continue
                q = r.randrange(N); an = r.uniform(0, 6.283); fx, fy = cx + r.uniform(-.75, .75) * R, cy + (q - 2) * 150 * k + r.choice([-1, 1]) * 26 * k; sx, sy = cx + math.cos(an) * (R + 60), cy + math.sin(an) * (R + 60); x, y = sx + (fx - sx) * u, sy + (fy - sy) * u + 60 * math.sin(u * 3.14) * (1 if j % 2 else -1); rr = 15 * (1 - .35 * (u >= 1)) * (1 - sm(4.5, 5.0, d))
                if rr > 2: cv2.circle(B0, (int(x), int(y)), int(rr + 6), 255, -1, cv2.LINE_AA); cv2.circle(B1, (int(x), int(y)), int(rr), 255, -1, cv2.LINE_AA); cv2.circle(B2, (int(x - rr * .3), int(y - rr * .3)), int(rr * .35), 255, -1, cv2.LINE_AA)
            tinge(im, cv2.min(B0, m), pal["tinta"]); tinge(im, cv2.min(B1, m), AMARELO); tinge(im, cv2.min(B2, m), (255, 255, 246))
        cv2.ellipse(m := np.zeros((H, W), np.uint8), (cx, cy), (int(R * .9),) * 2, 0, 205, 245, 255, 10, cv2.LINE_AA); tinge(im, m, (255, 246, 226)); cb = np.zeros((H, W), np.uint8); cv2.line(cb, (int(cx + R * .74), int(cy + R * .74)), (int(cx + R * 1.12), int(cy + R * 1.12)), 255, 58, cv2.LINE_AA); ci = np.zeros((H, W), np.uint8); cv2.line(ci, (int(cx + R * .80), int(cy + R * .80)), (int(cx + R * 1.12), int(cy + R * 1.12)), 255, 34, cv2.LINE_AA); tinge(im, cb, pal["tinta"]); tinge(im, ci, AMARELO)

    def suor(s, im, x, y, t, f):
        """gotas de esforço saltando da nuca"""
        if f < .15: return
        m, n = np.zeros((H, W), np.uint8), np.zeros((H, W), np.uint8)
        for j in range(int(4 + 8 * f)):
            u = (t * 1.9 + j * .37) % 1; r = random.Random(int(t * 1.9 + j * .37) * 17 + j); an = r.uniform(-2.9, -.25); v = r.uniform(150, 330) * (.6 + .5 * f); px, py = x + math.cos(an) * v * u, y + math.sin(an) * v * u + 260 * u * u; R = (13 * (1 - u) + 4)
            for c, ex in ((m, 5), (n, 0)): cv2.fillPoly(c, [np.int32([(px - (R + ex) * .7, py), (px, py - (R + ex) * 1.9), (px + (R + ex) * .7, py)])], 255, cv2.LINE_AA); cv2.circle(c, (int(px), int(py)), int((R + ex) * .78), 255, -1, cv2.LINE_AA)
        tinge(im, m, (24, 16, 14)); tinge(im, n, (120, 214, 255))

    def quadro(s, i):
        t = i / s.c["fps"]; a = s.at; S, X, A, V = a["silencio"], a["explode"], a["escada"], a["volta"]; F0, F1 = a["puxa"], a["pesoII"]; ato = [q for q in s.c["atos"] if q["t"] <= t + 1e-6][-1]; nome = ato["nome"]; pal = s.pal[ato["paleta"]]; dt = t - ato["t"]; breu = nome == "silencio"
        bat = 0. if breu else math.exp(-((t / s.batida) % 1) * 5); g, zz, tr = s.golpe_cam(t); u = t * 13; q = int(u); u -= q; r0, r1 = random.Random(q), random.Random(q + 1); tr = 0. if breu else (1.5 + tr) * min(1., (s.T - t) / .3); dx, dy = [(r0.uniform(-1, 1) * (1 - u) + r1.uniform(-1, 1) * u) * tr for _ in range(2)]
        st = min(3, sum(t >= x for x in s.c["estagios"]) - 1) if t < V or s.D else 0; e = {"ato": ato, "bat": bat, "cam": (1., 505, 640, dx, dy), "pulo": 0. if breu else [.5, .8, 1.1, 1.4][st]}
        pw = [.45, 1.1, 1.9, 2.8][st] if not breu else 0.; pw = pw + .9 * sum(math.exp(-(t - x) * 4) for x in s.c["travas"] if t >= x) * (not breu)
        if nome == "explode": pw = 4.2 - 1.2 * sm(0, 1, dt)
        if nome == "regra": pw = 2.6
        if nome == "abre": pw = 3.2 + 1.4 * math.exp(-dt * 2.5)
        if nome == "fim": pw = 2.6 + 2. * sm(.6, 1.5, dt)
        if nome == "volta": pw = .45 + .8 * math.exp(-dt * 4)
        e["pw"] = pw; im = np.zeros((H, W, 3), np.uint8); rot = (int(t * 12) / 12 * 14 / s.T) % 1.; fundo_px(im, s.ang, s.dist, s.dots_f, pal["tecido"], pal["raio"], 22. if nome in ("explode", "abre", "fim") else 14., rot, 0, 330. - 90 * bat, 0. if breu else .2)
        an = [q for q in s.c["atos"] if q["t"] < ato["t"]]
        if an and dt < .35 and not breu and nome != "explode" and an[-1]["paleta"] != ato["paleta"]:
            p0 = s.pal[an[-1]["paleta"]]; Rr = 1800 * (dt / .35) ** 1.2; o = im.copy(); fundo_px(o, s.ang, s.dist, s.dots_f, p0["tecido"], p0["raio"], 14., rot, 0, 330., .2); d = s.dist + (cv2.resize(s.nz, (W, H)) - .5) * 420; im = np.where((d < Rr)[..., None], im, o); tinge(im, ((d >= Rr) & (d < Rr + 34)).astype(np.uint8) * 255, pal["tinta"])
        w = ato["antes"] if dt < ato.get("antes_ate", 0) else ato["palavra"]; dt2 = dt - ato.get("antes_ate", 0) if dt >= ato.get("antes_ate", 0) else dt; y = ato.get("y", 280) + dy * .4; m = None; resp = 1.05 + .5 * bat
        if w: m = s.tela_letras(w, t, e, y, dt2 if ato["t"] and nome not in ("volta", "fim") else 9., dt if nome == "explode" else None, .3); s.eco_letras(im, m, pal["eco"], 4, 50 + 50 * bat, y)
        if nome == "escada": s.escada(im, t, dt, e, pal, resp, bat)
        else:
            ca, h, ag, tm, fo = s.lev(min(t, 18.3 + s.D) if nome != "fim" else t); st = ca; es = ESC[ca]; x, yy, inc = 500 + dx, 1500 + dy, 0.
            if F0 <= t < F1: rep = .5 + .5 * math.cos(2 * math.pi * (t - F0) / (2 * s.batida)); ca, h, ag, tm, fo, es, yy = 0, 1., .30 * (1 - rep), 0., .04 + .28 * sm(2.6, 4.7, t - F0), .84, 1500 + dy
            if nome in ("explode",): es = ESC[3] * (1.16 - .12 * saida(dt / .5)); yy = 1545 + dy; x = 515
            if nome == "regra": ca, st, h, fo, es, yy, x, tm = 3, 3, 1. + .34 * math.exp(-((t / (2 * s.batida)) % 1) * 3.2), 1.15, .90, 1545, 515, 0.; ag = .22 * math.exp(-(((t / (2 * s.batida)) % 1) - .92) ** 2 * 90)
            if nome == "volta": k = 1 - sm(0, .55, dt); ca = st = 0; h, ag, fo, tm = k, 1 - k, 0., 0.; es = ESC[0]; yy = 1500
            if nome == "abre": es, yy, x = .82 + .05 * math.exp(-dt * 3), 1545 + dy, 490 + dx; zz = 1 + (zz - 1) * .3; g *= .22
            if nome == "fim": es, yy, x = .87, 1545 + dy, 490 + dx
            if s.D and nome == "explode": k = curva(dt, [(0, (1.62, 455, 2330)), (.12, (1.55, 455, 2270), "o"), (.45, (1.50, 460, 2230)), (1.05, (.92, 515, 1545), "o")]).tolist(); es, x, yy = k[0], k[1] + dx, k[2] + dy   # sobe de perto, colado nas costas, e só depois abre
            if breu: es, x, yy, inc = 1.72 + .07 * dt, 440, 2330 + 40 * dt, 0.
            L = s.homem(x, yy, es, ca, fo, t, h, ag, tm, inc); sil = s.junta(L); tc = s.tracos(L)
            if breu:
                for q_, a_ in L: imprime(im, a_, a_[..., 2], s.dots, pal["papel"], pal["tinta"], pal["spot"], 1.1, np.zeros((H, W), np.uint8), CREME)
            else:
                cx, cy = x, yy - 500 * es
                if nome in ("explode", "regra", "abre", "fim") and es < 1.2: q_ = nome != "regra" and pal["tecido"][0] > 200; s.fantasma(im, sil, tc, 1.75 + .06 * bat, cx, cy, 60, 260, (255, 214, 60) if q_ else pal["raio"], (240, 120, 0) if q_ else pal["tecido"], pal["tinta"])
                s.aura(im, sil, t, e, pal); n = [1, 2, 3, 3][st] if nome != "volta" else 1; k = .05 + .045 * bat + .012 * pw; cores = [(pal["aura"][1], pal["aura"][0]), (pal["spot"], pal["tinta"]), (pal["tinta"], pal["aura"][1])]
                for j in range(n, 0, -1): f, tt = cores[j - 1]; s.fantasma(im, sil, tc, 1 + k * j, cx, cy + 300 * es, (j % 2 * 2 - 1) * 60 * k * j, -60 * k * j, f, tt, pal["tinta"])
                s.aneis(im, sil, t, pal["papel"], 40 + 62 * pw, 42)
                if m is not None: s.cheia_letras(im, m, pal["palavra"], y, pal)
                tv = X + .10 + t if nome == "abre" else t; pd = nome == "abre" or (t > 9 + s.D and nome != "fim")
                if pd or nome in ("explode", "regra"): s.pedras2(im, tv, e, pal, False, S, X)
                if nome == "explode" or (nome == "abre" and dt < 1.5):
                    Lr = [np.zeros((H, W), np.uint8) for _ in range(3)]; tk = int(dt * 3); q = random.Random(tk + 3); fa = (1 - .6 * (dt * 3 % 1)) * (1 - sm(1., 1.5, dt) * (nome == "abre"))
                    for j in range(9): n_ = (j + q.random() * .7) / 9 * 6.283; s.raios_tinta(*Lr, (cx, cy - 120), (cx + math.cos(n_) * 1500, cy - 120 + math.sin(n_) * 1500), tk * 11 + j, 40 * fa + 4, .13, 2)
                    tinge(im, Lr[0], pal["tinta"]); tinge(im, Lr[1], pal["papel"]); tinge(im, Lr[2], (255, 255, 255))
                if nome == "abre": s.cheia_letras(im, m, pal["palavra"], y, pal)   # na abertura a palavra fica na frente dos raios, para se ler no quadro 0
                s.pinta(im, L, sil, pal, resp, pal["aura"][1], 7)
                if nome in ("explode", "abre") and es < 1.2: s.fumaca(im, X + .16 + t if nome == "abre" else t, dict(e, cam=(1., 505, 1296 - 560, 0, 0)), pal)
                zc = .9; ec = dict(e, cam=(zc, 505 + (505 - x) * 0, 1296 - (yy - 960 - 8) / zc - 0, dx, dy)); s.chao(im, tv, ec, pal); (pd or not s.D) and s.pedras2(im, tv, e, pal, True, S, X)
                s.suor(im, x + 60 * es, yy - 800 * es * (1 - .3 * ag), t, tm / 18)
                if F0 <= t < F1 + .1: s.fibras(im, t, F0, F1, pal, bat)
                s.estagio(im, t, st, pal, bat) if nome not in ("volta",) else None
        s.pipo_cena(im, t, e, pal); q = i - round(X * s.c["fps"]); im = s.ondas(im, t)
        if s.D: q = 9   # na v2 não há quadro invertido: o escuro virando cor já é o clarão da virada
        if q in (0, 1): im = s.impacto(im, im[..., 0], q)
        im = s.gira(im, 0. if breu else g, zz if not breu else 1.); return s.fecha(im, t, e, pal, (230, 224, 210) if q in (0, 1) else None)

    def estagio(s, im, t, st, pal, bat):
        """quatro blocos de peso empilhados no canto: um acende por estágio"""
        x = 44; y = 1290
        for i in range(4):
            ac = i <= st; k = 1 + (.22 * math.exp(-(t - s.c["estagios"][i]) * 6) if ac and t >= s.c["estagios"][i] else 0); w_, h_ = int((62 + 26 * i) * k), int(40 * k); yy = y - i * 54; cv2.rectangle(im, (x - 6, yy - h_ - 6), (x + w_ + 6, yy + 6), pal["tinta"], -1); cv2.rectangle(im, (x, yy - h_), (x + w_, yy), pal["papel"], -1)
            if ac: cv2.rectangle(im, (x + 5, yy - h_ + 5), (x + w_ - 5, yy - 5), pal["aura"][1] if pal["aura"][1] != pal["tecido"] else pal["spot"], -1)

    def escada(s, im, t, dt, e, pal, resp, bat):
        """os quatro estágios lado a lado, subindo degraus: a carga sobe aos poucos"""
        X0 = [120, 345, 590, 860]; E = [.21, .27, .34, .43]; Y = [1330, 1215, 1080, 925]; dg = np.zeros((H, W), np.uint8); hc = np.zeros((H, W), np.uint8); todos = []
        for i in range(4):
            k = saida((dt - .02 - i * .24) / .26)
            if k > 0:
                y = Y[i] + (1 - k) * 900; x0 = 0 if i == 0 else (X0[i - 1] + X0[i]) // 2; x1 = W if i == 3 else (X0[i] + X0[i + 1]) // 2; cv2.rectangle(dg, (int(x0), int(y)), (int(x1), H), 255, -1); [cv2.line(hc, (int(q), int(y) + 24), (int(q) - 60, H), 255, 3, cv2.LINE_AA) for q in range(int(x0) + 24, int(x1) + 60, 74)]; todos.append((i, k, x0, x1, y))
        hc = cv2.min(hc, dg); sils = []
        for i, k, x0, x1, y in todos: L = s.homem(X0[i], y + 4 - 14 * math.exp(-(((t - i * .06) / s.batida) % 1) * 6), E[i], i, FORCA[i], t + i * .3, 1., 0.); sils.append((i, L, s.junta(L), y, x0, x1))
        if sils:
            tot = sils[0][2].copy(); [cv2.max(tot, q[2], tot) for q in sils[1:]]; s.aura(im, tot, t, dict(e, pw=1.5), pal); s.aneis(im, tot, t, pal["papel"], 120, 40)
        w = e["ato"]["palavra"]; y = e["ato"].get("y", 280); s.cheia_letras(im, s.tela_letras(w, t, e, y, dt, None, .3), pal["palavra"], y, pal)
        tinge(im, cv2.dilate(dg, ELIPSE(8)), pal["tinta"]); tinge(im, dg, pal["papel"]); tinge(im, np.where(s.dots_f < np.clip((np.arange(H)[:, None] - 1100) * .5, 0, 200), dg, 0).astype(np.uint8), pal["spot"]); tinge(im, hc, pal["tinta"])
        for i, L, sil, y, x0, x1 in sils: cv2.line(im, (int(x0), int(y)), (int(x1), int(y)), pal["tinta"], 9); s.pinta(im, L, sil, pal, resp, pal["aura"][1], 4, .6)

    def pipo_cena(s, im, t, e, pal):
        """ela treina junto: a pedra dela também cresce, até ganhar dela"""
        a = s.at; S, X, V, F0, F1 = a["silencio"], a["explode"], a["volta"], a["puxa"], a["pesoII"]; es = s.c["estagios"]; st = sum(t >= x for x in es) - 1; esc = .36; x, y = 925., 1500.
        x, y = curva(t, [(0, (925, 1500)), (S - .05, (925, 1500)), (S, (900, 1700)), (X, (900, 1700)), (X + .3, (925, 1530), "o"), (a["escada"], (925, 1530)), (a["escada"] + .25, (150, 1650), "o"), (V - .02, (150, 1650)), (V, (925, 1500)), (s.T, (925, 1500))]).tolist(); ped = [.17, .30, .46, .66][min(3, st)]; f = [.15, .45, .8, 1.1][min(3, st)]; luz = .8 if S <= t < X else 1.; cai = t - X - .12
        if s.D and t >= V: x, y, ped, f, cai = 925., 1500. + 420 * (1 - saida((t - V - .1) / .3)), .66, 1.1, -1.
        elif t >= V: ped, f, cai = .17, .15, -1.
        elif t >= X and t < V:   # a pedra ganha: amassa, e ela sai por baixo
            k = saida(cai / .18); amassa = k * (1 - sm(1.3, 1.7, cai)); tonta = cai > 1.5; esc2 = esc
            s.pipo2(im, x, y, esc2, t, e, pal, {"boca": "triste" if not tonta else "sorriso_torto", "olhar": "cima" if not tonta else "camera", "_pisca": 1. if amassa > .6 and cai < .5 else 0., "_arts": {"l": (20, 0), "r": (20, 0)}}, 1.9 * amassa, laje=False, luz=luz)
            px = x + 120 * sm(1.3, 1.7, cai) * (-1 if t < a["escada"] else 1); py = y - 235 + (120 * amassa) + 190 * sm(1.3, 1.7, cai); s.cola(im, s.ped[2], px, py, .72, 14 * math.sin(cai * 6) * math.exp(-cai * 2) + 60 * sm(1.3, 1.7, cai), pal); return
        b = math.exp(-((t / s.batida) % 1) * 5) if not S <= t < X else 0; tr = 5 * math.sin(t * 60) * f
        s.pipo2(im, x, y, esc, t, e, pal, {"boca": "sorriso" if f < .3 else "reta" if f < .6 else "triste", "palpebra": .1 + .35 * f, "olhar": "camera" if f < .3 else "cima", "_arts": {"l": (155, -50), "r": (155, -50)}}, f * .8, laje=False, luz=luz, aura_=(pal["tinta"], pal["aura"][1]) if f > .4 and not S <= t < X else None)
        s.cola(im, s.ped[2], x + tr, y - 262 * esc / .36 * .86 - 70 * ped - 14 * b, ped * 1.05, 6 * math.sin(t * 3), pal)


class MilonV2(Milon):
    """abre no momento mais forte (o touro já no alto) e só depois volta ao bezerro; o fim deixa o touro no chão e a subida emenda no quadro 0"""
    D = 2.5
    def __init__(s, cfg):
        super().__init__(cfg); s.at["volta"] = cfg["atos"][-1]["t"]; D = s.D; H0 = [(0, (3, 1.30, -.06, 0., 1.35)), (.5, (3, 1.24, 0., 0., 1.3)), (1., (3, 1., .14, 0., 1.2), "i"), (1.35, (3, 1.02, 0., 0., 1.15)), (1.9, (3, 1.10, 0., 0., 1.15)), (2.2, (3, 1., .05, 0., 1.15)), (2.49, (3, 1., .02, 0., 1.15))]
        F0 = [(24.5, (3, 1., .05, 0., 1.15)), (24.95, (3, .42, .80, 6., 1.1)), (25.7, (3, .36, .90, 24., 1.1)), (26., (3, 1.27, -.04, 0., 1.33), "i")]
        s.golpes = [[g, .35 if abs(g - s.at["explode"] - 1) < .01 else min(f, .9) if g == s.at["explode"] else f] for g, f in s.golpes]   # só a imagem; o som usa o config
        L = cfg.get("legendas"); L and L[0].update(a=0.)   # a legenda já está no quadro 0
        s.LEV = H0 + [(k[0] + D, *k[1:]) for k in Milon.LEV] + F0
