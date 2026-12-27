"""Atuação: onde tudo está em cada instante. Nada de desenho aqui, só tempo, peso e intenção.
Mundo: 1920x1080 no enquadramento final (câmera 960,540, zoom 1). Chão em y=905."""
import math, random
import numpy as np
import letras as T
CHAO, TX = 905.0, 120
S_ESP, S_PIP = .55, .69
clamp = lambda x, a=0.0, b=1.0: a if x < a else b if x > b else x
EASE = {"io": lambda u: u * u * (3 - 2 * u), "o": lambda u: 1 - (1 - u) ** 3, "i": lambda u: u * u * u, "l": lambda u: u,
        "b": lambda u: 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2, "s": lambda u: 0.0}

def trilha(t, ks):
    """ks = [(tempo, valor, curva até aqui)]. Curva 's' segura o valor anterior e troca seco."""
    if t <= ks[0][0]: return ks[0][1]
    for a, b in zip(ks, ks[1:]):
        if t < b[0]:
            u = EASE[b[2]]((t - a[0]) / (b[0] - a[0]))
            return a[1] + (b[1] - a[1]) * u if not isinstance(a[1], tuple) else tuple(p + (q - p) * u for p, q in zip(a[1], b[1]))
    return ks[-1][1]

def osc(t, t0, A, f, k): d = t - t0; return 0.0 if d < 0 else A * math.exp(-k * d) * math.cos(2 * math.pi * f * d)
def mola(alvo, f, z):
    """Segue o alvo com massa: f em Hz, z = amortecimento (1 = sem balanço)."""
    alvo = np.asarray(alvo, float); out = np.empty_like(alvo); x = alvo[0].copy() if alvo.ndim > 1 else alvo[0]; v = x * 0; w = 2 * math.pi * f; h = 1 / TX / 4
    for i in range(len(alvo)):
        for _ in range(4): v = v + (w * w * (alvo[i] - x) - 2 * z * w * v) * h; x = x + v * h
        out[i] = x
    return out

def tempos(d, fim=11.0, passo=1):
    """Batidas a partir das durações das 4 falas. d = [f1, curte, f2, f3, f4]: durações, e o segundo em que 'curte' começa dentro da f1."""
    f1, curte, f2, f3, f4 = d; b = {}
    b["chega"] = .42; b["solta"] = b["chega"] + .48; b["pim"] = b["solta"] + .47       # casado com o tum, (gota), pim da Pipo
    b["f1"] = max(.34, b["pim"] - curte + .02); b["cora"] = b["pim"] + .56
    b["f2"] = max(b["f1"] + f1 + .22, b["cora"] + .1); b["anda"] = b["f2"] + .02; b["para"] = b["anda"] + .97
    b["f3"] = max(b["f2"] + f2 + .28, b["para"] + .34); b["balao"] = b["f3"] + .04
    b["ombros"] = b["balao"] + .74; b["forca"] = b["ombros"] + .5; b["pop"] = max(b["forca"] + .5, b["f3"] + f3 + .12)
    b["forca"] = b["pop"] - .5; b["ombros"] = min(b["ombros"] + .15, b["forca"] - .48)
    b["pouso"] = b["pop"] + .56; b["f4"] = b["pop"] + .62; b["limpo"] = b["pouso"] + .22
    b["toc"] = max(b["f4"] + f4 + .35, b["pouso"] + 1.9); b["aponta"] = b["toc"] + 1.25; b["fim"] = fim
    return {k: v if k in ("f1", "f2", "f3", "f4", "fim") else round(v * 30 / passo) * passo / 30 for k, v in b.items()}     # batidas no quadro exato

class Ato:
    def __init__(s, b, I=1.0, fonte=T.LARGA, palavras=("CURTE", "SEGUE", "COMENTA"), cap=118, entrada="cai", semente=5, z_fim=1.0):
        s.b, s.I, s.entrada, s.fonte, s.z_fim = b, I, entrada, fonte, z_fim; s.corpo = cap / T.altura(fonte, 1000) * 1000; s.cap = cap
        s.n = int((b["fim"] + .3) * TX); s.ts = np.arange(s.n) / TX
        s._corpo(); s._partes(); s._letras(palavras); s._balao(); s._particulas(semente); s._camera()
    def i(s, t): return min(s.n - 1, max(0, int(round(t * TX))))
    # ---------------------------------------------------------------- corpo
    def altura(s, t):
        b = s.b; h = 0.0
        if s.entrada == "cai" and t < b["chega"]: u = clamp((t - .02) / (b["chega"] - .02)); h = 820 * (1 - u * u)
        if t > b["chega"] and s.entrada == "cai": h += abs(osc(t, b["chega"] + .13, 1, 0, 9)) * 0
        a, z = b["anda"], b["para"]
        if a < t < z: h += abs(math.sin(s.passo(t))) * 20 * math.sin(math.pi * clamp((t - a) / (z - a))) ** .5
        if b["pop"] <= t < b["pouso"]: u = (t - b["pop"]) / (b["pouso"] - b["pop"]); h += (190 + 90 * s.I) * 4 * u * (1 - u)
        d = (t - b["pouso"]) / .2
        if 0 < d < 1: h += 20 * s.I * 4 * d * (1 - d)
        return h
    def passo(s, t): return (t - s.b["anda"]) * 2 * math.pi / .34
    def px(s, t):
        b = s.b; x = trilha(t, [(b["anda"] - .16, 830, "l"), (b["anda"], 812, "io"), (b["anda"] + .22, 880, "i"), (b["para"] - .16, 1420, "l"), (b["para"] + .06, 1494, "o"), (b["para"] + .3, 1480, "io"), (b["pop"], 1480, "l"), (b["pouso"], 1512, "l")])
        if b["forca"] < t < b["pop"]: u = (t - b["forca"]) / (b["pop"] - b["forca"]); x += math.sin(t * 2 * math.pi * 14) * 7 * u * u
        return x
    def _corpo(s):
        b, I = s.b, s.I; sy, rot, ps = [], [], []
        for t in s.ts:
            v = 1.0 + .010 * math.sin(t * 2 * math.pi / 2.1); r = 0.0
            if s.entrada == "cai":
                v += .20 * clamp(t / .3) * (t < b["chega"]) + osc(t, b["chega"], -.36, 3.1, 8.5)
            else: v += osc(t, b["chega"], -.10, 3, 9)
            c0, c1 = b["chega"] + .12, b["solta"]
            v += trilha(t, [(c1 - .24, 0, "l"), (c1 - .02, .07, "io"), (c1, .07, "l"), (c1 + .01, 0, "l")]) + osc(t, c1, -.09, 3.4, 8)
            r += trilha(t, [(c0, 0, "l"), (c0 + .12, -.03, "io"), (c1 - .02, .17, "io"), (c1, .17, "l"), (c1 + .1, -.09, "o"), (c1 + .5, -.02, "io"), (b["cora"], 0, "io")])
            if c1 - .2 < t < c1: r += math.sin(t * 2 * math.pi * 17) * .02
            v += osc(t, b["pim"], .05, 4, 9) + osc(t, b["cora"], -.03, 4, 9)
            a, z = b["anda"], b["para"]
            v += trilha(t, [(a - .18, 0, "l"), (a - .02, -.11, "io"), (a + .12, .05, "o"), (z - .1, 0, "io")]) + osc(t, z, -.10, 3.2, 8)
            if a < t < z: v += .035 * math.cos(2 * s.passo(t))
            r += trilha(t, [(a - .18, 0, "l"), (a - .02, -.10, "io"), (a + .16, .15, "io"), (z - .14, .13, "l"), (z + .06, -.13, "io"), (z + .3, .03, "io"), (z + .45, 0, "io")])
            m = b["balao"]
            v += trilha(t, [(m - .24, 0, "l"), (m - .02, .13, "io"), (m + .1, -.05, "o"), (m + .24, .02, "io"), (m + .32, -.05, "o"), (m + .46, .02, "io"), (m + .54, -.05, "o"), (m + .7, 0, "io")])
            r += trilha(t, [(m - .24, 0, "l"), (m - .02, .09, "io"), (m + .12, -.10, "o"), (m + .6, -.07, "io"), (b["ombros"] + .1, 0, "io")])
            v += trilha(t, [(b["ombros"], 0, "l"), (b["ombros"] + .14, .05, "o"), (b["ombros"] + .36, 0, "io")])
            f, p = b["forca"], b["pop"]
            v += trilha(t, [(f, 0, "l"), (f + .14, -.13, "io"), (p - .06, -.05, "io"), (p, -.16, "i"), (p + .001, 0, "l")])
            if p <= t < b["pouso"]: v += trilha(t, [(p, .34, "l"), (p + .34, .0, "io"), (b["pouso"], .12, "i")])
            v += osc(t, b["pouso"], -.24, 2.7, 7) + osc(t, b["toc"], -.13, 3.4, 8)
            r += trilha(t, [(p, 0, "l"), (p + .2, .16, "o"), (b["pouso"], -.03, "io"), (b["pouso"] + .3, 0, "io")]) + .012 * math.sin(max(0, t - b["pouso"]) * 2.4)
            r += trilha(t, [(b["aponta"] - .2, 0, "l"), (b["aponta"], .05, "io"), (b["aponta"] + .22, -.06, "o"), (b["aponta"] + 1.3, -.05, "l"), (b["aponta"] + 1.6, 0, "io")])
            sy.append(v); rot.append(r); ps.append((s.px(t), s.altura(t)))
        s.sy = 1 + (np.array(sy) - 1) * (.55 + .45 * I); s.rot = np.array(rot) * (.6 + .4 * I); s.pos = np.array(ps)
        s.vx = np.gradient(s.pos[:, 0]) * TX; s.vh = np.gradient(s.pos[:, 1]) * TX
    # ---------------------------------------------------------------- partes que chegam depois
    def _partes(s):
        b = s.b; ch, so, pi, co, an, pa, ba, om, fo, po, pu, tc, ap = [b[k] for k in ("chega", "solta", "pim", "cora", "anda", "para", "balao", "ombros", "forca", "pop", "pouso", "toc", "aponta")]
        cai = s.entrada == "cai"; R = (-158, 186); RR = (158, 186)
        ol = [(0, (0, .5) if cai else (0, 0), "l"), (ch, (0, .6), "l"), (ch + .1, (0, 0), "o"), (ch + .17, (-.35, .95), "o"), (so, (-.35, .95), "l"), (so + .1, (-.7, -.2), "o"), (pi - .05, (-.85, -.95), "o"), (pi + .1, (-.85, -.95), "l"), (co, (-.95, .45), "io"),
              (co + .1, (-.95, .5), "l"), (an - .06, (0, 0), "o"), (an + .05, (.9, 0), "o"), (pa - .08, (.9, 0), "l"), (pa + .02, (-.95, .6), "o"), (ba - .1, (-.95, .6), "l"), (ba, (-.5, -.6), "o"), (ba + .56, (-.9, -.55), "io"), (om - .04, (-.9, -.55), "l"), (om + .06, (0, 0), "o"),
              (po, (0, 0), "l"), (pu + .3, (0, 0), "l"), (pu + .42, (-.95, -.6), "o"), (tc - .02, (-.95, -.5), "l"), (tc + .08, (0, -1), "o"), (tc + .55, (0, -1), "l"), (tc + .66, (0, 0), "o"), (ap - .1, (0, 0), "l"), (ap + .02, (-1, -.45), "o"), (ap + .55, (-1, -.45), "l"), (ap + .68, (0, 0), "o")]
        fx = [(0, 0, "l"), (ch + .1, 0, "l"), (ch + .22, -.2, "io"), (so, -.1, "l"), (pi, -.55, "io"), (co, -.65, "io"), (an - .1, 0, "io"), (an + .12, .85, "io"), (pa - .08, .85, "l"), (pa + .06, -.75, "io"), (ba, -.6, "l"), (om, -.5, "l"), (om + .1, 0, "io"), (pu + .3, 0, "l"), (pu + .5, -.6, "io"), (tc + .5, -.5, "l"), (tc + .75, 0, "io"), (ap, -.6, "io"), (ap + .6, -.55, "l"), (ap + .8, -.25, "io")]
        fy = [(0, 0, "l"), (ch + .12, 0, "l"), (ch + .25, .5, "io"), (so, .5, "l"), (pi, -.8, "io"), (pi + .15, -.8, "l"), (co, .3, "io"), (an, 0, "io"), (pa + .06, .5, "io"), (ba - .12, .5, "l"), (ba, -.7, "io"), (om, -.4, "l"), (om + .1, 0, "io"), (fo + .2, .35, "io"), (po, 0, "l"), (pu + .5, -.4, "io"), (tc, -.4, "l"), (tc + .05, .3, "o"), (tc + .4, -.3, "io"), (tc + .8, 0, "io")]
        ml = [(0, (-230, -90) if cai else R, "l"), (ch, (-235, -80) if cai else R, "l"), (ch + .13, (-120, 100), "io"), (ch + .22, (-50, 133), "o"), (so - .02, (-98, 152), "io"), (so + .10, (-262, -100), "o"), (pi, (-225, -60), "io"), (co, (-165, 120), "io"), (an - .02, (-120, 150), "io"), (an + .12, (-185, 120), "io"), (pa, (-185, 120), "l"), (pa + .14, (-235, 40), "o"), (ba - .22, (-170, 160), "io"),
              (ba - .02, (-60, 60), "io"), (ba + .2, (-238, 40), "o"), (om, (-225, 60), "l"), (om + .14, (-262, 28), "o"), (fo - .02, (-255, 44), "l"), (fo + .14, (-165, 150), "io"), (po, (-172, 140), "l"), (po + .06, (-300, -190), "o"), (pu - .06, (-290, -170), "l"), (pu + .16, (-205, 150), "io"), (tc, (-205, 120), "l"), (tc + .1, (-280, 20), "o"), (tc + .5, (-205, 120), "io"), (ap - .12, (-190, 130), "l"), (ap, (-150, 60), "io"), (ap + .16, (-345, -70), "o"), (ap + 1.3, (-338, -62), "l"), (ap + 1.6, (-205, 122), "io")]
        mr = [(0, (230, -90) if cai else RR, "l"), (ch, (235, -80) if cai else RR, "l"), (ch + .22, (175, 150), "io"), (so, (205, 90), "io"), (so + .2, (150, 175), "io"), (an, RR, "l"), (an + .12, (185, 120), "io"), (pa, (185, 120), "l"), (pa + .12, (240, 0), "o"), (ba - .2, RR, "io"), (ba, (80, 90), "io"), (ba + .3, (165, 170), "io"), (om, (165, 170), "l"), (om + .14, (262, 28), "o"), (fo - .02, (255, 44), "l"), (fo + .14, (165, 150), "io"),
              (po, (172, 140), "l"), (po + .06, (300, -190), "o"), (pu - .06, (290, -170), "l"), (pu + .16, (205, 150), "io"), (tc, (205, 120), "l"), (tc + .1, (280, 20), "o"), (tc + .5, (205, 120), "io")]
        E = lambda k: np.array([trilha(t, k) for t in s.ts])
        s.olh = E(ol); s.fx = mola(E(fx), 5.5, .75); s.fy = mola(E(fy), 5.5, .75); L, Rm = E(ml), E(mr)
        for j, t in enumerate(s.ts):           # braços do passo, no contratempo dos pés
            if an < t < pa: q = math.sin(s.passo(t)); L[j] += (q * 46, -abs(q) * 26); Rm[j] += (q * 46, -abs(q) * 26)
            if pu + .5 < t: q = math.sin(t * 2.6) * 3; L[j] += (0, q); Rm[j] += (0, -q)
        s.ml, s.mr = mola(L, 7.5, .62), mola(Rm, 7.0, .60)
        ax = -np.gradient(s.vx) * TX; ah = np.gradient(s.vh) * TX; ax = np.clip(ax, -9000, 9000); ah = np.clip(ah, -14000, 14000)
        gira = np.gradient(s.rot) * TX
        s.seda = mola(np.clip(-s.vx * .085 - gira * 14, -95, 95), 2.7, .24); s.seda_y = mola(np.clip(s.vh * .035, -80, 60), 2.6, .22)
        s.laco = mola(np.clip(-s.vx * .0004 + s.vh * .0004, -.5, .5), 3.2, .22)
        q = np.clip(s.vh * .0011, -.95, .8); g = -s.vx * .0005
        s.chiq = np.stack([mola(q + g, 2.5, .2), mola(-q + g, 2.7, .2)], 1)
    def pipo(s, t):
        """(dict de pose, x, altura, escala, sx, sy, rot, incl)"""
        b = s.b; i = s.i(t); x, h = s.pos[i]; pipoca = t >= b["pop"]; p = dict(forma="pipoca" if pipoca else "espiga")
        p.update(mao_l=tuple(s.ml[i]), mao_r=tuple(s.mr[i]), fx=s.fx[i], fy=s.fy[i], olhar=tuple(s.olh[i]), seda=s.seda[i], seda_y=s.seda_y[i], laco=s.laco[i], chiq=tuple(s.chiq[i]))
        p["buraco"] = t > b["chega"] + .24; p["grao_mao"] = b["solta"] - .02 <= t < b["solta"] + .045
        if b["anda"] < t < b["para"] + .05:
            ph = s.passo(t); w = clamp((t - b["anda"]) / .1) * clamp((b["para"] + .05 - t) / .1); a, c = math.sin(ph), math.cos(ph)
            p["pes"] = (max(0, a) * 34 * w, max(0, -a) * 34 * w, -c * 24 * w, c * 24 * w)
        elif pipoca and t < b["pouso"]: u = (t - b["pop"]) / (b["pouso"] - b["pop"]); q = math.sin(u * math.pi); p["pes"] = (-26 * q, -10 * q, -14 * q, 14 * q)
        # rosto
        ch, so, pi, co, an, pa, ba, om, fo, po, pu, tc, ap = [b[k] for k in ("chega", "solta", "pim", "cora", "anda", "para", "balao", "ombros", "forca", "pop", "pouso", "toc", "aponta")]
        p["lid"] = trilha(t, [(0, 0, "l"), (ch, 0, "l"), (ch + .03, .9, "l"), (ch + .1, .16, "o"), (so - .15, .3, "io"), (so, .3, "l"), (so + .05, 0, "o"), (co, 0, "l"), (co + .16, .34, "io"), (an, .34, "l"), (an + .1, .12, "io"), (pa + .1, .05, "o"), (ba, .1, "l"), (ba + .5, .05, "l"), (om, .05, "l"), (om + .1, .38, "io"), (fo, .38, "l"), (fo + .12, .62, "io"), (po - .04, .8, "io"), (po, 0, "l"), (pu, 0, "l"), (pu + .03, .8, "l"), (pu + .14, .12, "o"), (tc, .12, "l"), (tc + .03, .95, "l"), (tc + .12, 0, "o"), (tc + .55, 0, "l"), (tc + .7, .4, "io"), (ap, .3, "l"), (ap + .7, .36, "io")])
        for q in (.62 if s.entrada != "cai" else 9e9, pa + .02, om + .02, pu + 1.15, tc + .62, ap + .6, ap + 1.75):      # piscadas nas trocas de olhar
            if abs(t - q) < .05: p["pisca"] = 1.0
        s1 = [(0, .5, "l"), (ch + .1, .1, "io"), (so - .2, -.7, "io"), (so, -.8, "l"), (so + .08, .7, "o"), (co, .5, "l"), (co + .15, .05, "io"), (an, .05, "l"), (pa + .12, .5, "o"), (ba - .1, .1, "io"), (ba + .1, .8, "o"), (om, .4, "l"), (om + .1, .75, "o"), (fo - .02, .6, "l"), (fo + .12, -1, "io"), (po, -1, "l"), (po + .01, 1, "l"), (pu + .3, .15, "io"), (tc, .1, "l"), (tc + .08, .9, "o"), (tc + .55, .7, "l"), (tc + .7, 0, "io")]
        p["sob_l"] = trilha(t, s1); p["sob_r"] = trilha(t, s1[:-1] + [(tc + .75, .85, "io"), (ap - .1, .85, "l"), (ap + .1, .2, "io"), (ap + .6, .2, "l"), (ap + .8, .9, "io")])
        if co + .1 < t < an: p["sob_r"] = trilha(t, [(co + .1, .3, "l"), (co + .24, .9, "o")])
        boca = "o" if t < ch else "aperta" if ch + .2 < t < so else "torta" if co + .12 < t < an + .05 else "reta"
        ab = 0
        if so <= t < co: boca, ab = "abre", trilha(t, [(so, .25, "l"), (pi, .15, "l"), (pi + .06, .7, "o"), (co, .05, "io")])
        if ba - .22 < t < om: boca, ab = "abre", trilha(t, [(ba - .22, 0, "l"), (ba - .04, .55, "io"), (ba + .06, 1, "o"), (ba + .24, .5, "io"), (ba + .3, 1, "o"), (ba + .46, .5, "io"), (ba + .52, 1, "o"), (om, .35, "io")])
        if om <= t < fo: boca = "reta"
        if fo <= t < po: boca = "aperta"
        if t >= po: boca, ab = ("abre", trilha(t, [(po, 1, "l"), (pu, .8, "l"), (pu + .3, .0, "io")])) if t < pu + .28 else ("torta", 0)
        if tc <= t < tc + .5: boca, ab = "abre", trilha(t, [(tc, .1, "l"), (tc + .06, .45, "o"), (tc + .5, 0, "io")])
        p["boca"], p["abre"] = boca, ab; p["aponta"] = "l" if ap + .02 < t < ap + 1.45 else None
        if fo < t < po: u = (t - fo) / (po - fo); p["incha"] = .30 * u ** 1.4 + .02 * math.sin(t * 60) * u; p["rubor"] = u
        esc = S_PIP * trilha(t, [(po, .62, "l"), (po + .1, 1.08, "o"), (po + .24, 1, "io")]) if pipoca else S_ESP
        sy = s.sy[i]; return p, x, h, esc, 1 - (sy - 1) * .78, sy, s.rot[i], clamp(-s.vx[i] * .00009, -.1, .1)
    def boca_mundo(s, t):
        import pipo as P
        p, x, h, e, sx, sy, r, inc = s.pipo(t); bx, by = P.boca_ponto(p); bx, by = bx * e * sx, by * e * sy; bx += inc * by
        return x + bx * math.cos(r) - by * math.sin(r), CHAO - h + bx * math.sin(r) + by * math.cos(r)
    # ---------------------------------------------------------------- coração
    def grao(s, t):
        b = s.b
        if not b["solta"] + .045 <= t < b["pim"]: return None
        u = (t - b["solta"] - .045) / (b["pim"] - b["solta"] - .045); x0, y0 = 830 - 262 * S_ESP, CHAO - (284 + 100) * S_ESP
        return x0 + (600 - x0) * u, y0 + (425 - y0) * (1 - (1 - u) ** 2), 17 + 5 * u, -u * 11
    def cora(s, t):
        """(x, altura da ponta, r, sx, sy, rot)"""
        b = s.b; R = 46
        if t < b["pim"]: return None
        d = t - b["pim"]; r = R * trilha(d, [(0, .35, "l"), (.09, 1.35, "o"), (.22, 1, "io")]); sy = 1 + osc(d, 0, .12, 5, 8); rot = 0.0
        a, z = b["anda"] + .17, b["para"] + .1; xf = 1480 - 166
        if t < b["cora"]:
            u = d / (b["cora"] - b["pim"]); u2 = clamp((u - .16) / .84); h = (CHAO - 425) * (1 - u2 * u2); x = 600 + 65 * EASE["io"](u); rot = math.sin(u * 7) * .32 * (1 - u); sy += .12 * u2
        else:
            x = 648; d = t - b["cora"]; h = 0
            if d < .24: h = 46 * 4 * (d / .24) * (1 - d / .24)
            sy += osc(t, b["cora"], -.30, 4, 11) + osc(t, b["cora"] + .24, -.16, 4, 10)
        N = 4
        if a - .1 < t < a: sy -= .22 * EASE["io"]((t - a + .1) / .1)
        if a <= t:
            u = clamp((t - a) / (z - a)) * N; k = min(N - 1, int(u)); f = u - k if t < z else 1
            q = clamp((f - .14) / .86); x = 648 + (xf + 10 - 648) * (k + EASE["io"](q) * .5 + q * .5) / N; h = (74, 88, 80, 52)[k] * 4 * q * (1 - q); sy += -.17 * max(0, 1 - f / .16) + .16 * abs(1 - 2 * q) * (q > 0) * (f < 1); rot = .24 * (1 - 2 * q) * (f < 1)
        if t >= z:       # bate nela e volta
            d = t - z; x = xf + 10 - 26 * EASE["o"](clamp(d / .2)); h = 16 * 4 * clamp(d / .2) * (1 - clamp(d / .2)); sx0 = osc(t, z, -.26, 4.2, 9); sy = 1 - sx0 * .8; rot = osc(t, z, -.16, 2.5, 7)
        p, q = b["pop"], b["pouso"] + .2
        if t >= p:       # o estouro joga longe
            u = clamp((t - p) / (q - p)); x = xf - 16 + (1262 - xf + 16) * u; h = 300 * (.6 + .4 * s.I) * 4 * u * (1 - u); rot = -2 * math.pi * EASE["io"](u) if u < 1 else 0; sy = 1 + .1 * abs(1 - 2 * u)
            if t >= q: d = t - q; sy = 1 + osc(t, q, -.28, 3.8, 9); h = 22 * 4 * clamp(d / .2) * (1 - clamp(d / .2))
        for h0, alt in ((b["f4"] + 1.0, 26), (b["toc"] + .42, 40), (b["aponta"] + .35, 34)):       # vida no fim: pulinhos com antecipação
            d = t - h0
            if -.1 < d < 0: sy -= .15 * (1 + d / .1)
            if 0 <= d < .26: u = d / .26; h += alt * 4 * u * (1 - u); sy += .1 * abs(1 - 2 * u)
            sy += osc(t, h0 + .26, -.16, 4, 10)
        return x, h, r, 1 - (sy - 1) * .8, sy, rot
    # ---------------------------------------------------------------- letras
    def _pos(s, w, dir_=None, centro=None, vao=16):
        L = [T.larg(s.fonte, ch, s.corpo) for ch in w]; tot = sum(L) + vao * (len(w) - 1); x = dir_ - tot if dir_ is not None else centro - tot / 2; o = []
        for l in L: o.append(x + l / 2); x += l + vao
        return o, L
    def _letras(s, pal):
        s.pal = pal; s.p1, s.l1 = s._pos(pal[0], dir_=572); s.p2, s.l2 = s._pos(pal[1], dir_=1246); s.p3, s.l3 = s._pos(pal[2], centro=640, vao=11); s.rg = random.Random(3).random
        s.al = [(random.Random(i).uniform(-1, 1), random.Random(i + 40).uniform(-1, 1)) for i in range(12)]
    def letras(s, t):
        """[(glifo, x, altura, rot, escala_x, i, largura)]"""
        b = s.b; o = []; n1, n2 = len(s.pal[0]), len(s.pal[1]); n = max(n1, n2)
        if t < b["pop"] + .5:
            for j in range(n):          # j = 0 é a mais à direita: a que vai logo atrás do coração
                i1, i2 = n1 - 1 - j, n2 - 1 - j; r1, r2 = s.al[j]; ch = s.pal[0][i1] if i1 >= 0 else None; x = s.p1[max(0, i1)]; w = s.l1[max(0, i1)]
                t0 = b["pim"] + .20 + .075 * (n - 1 - j) + .02 * r1; h = rot = 0.0; fl = 1.0
                if t < t0 - .4: continue
                if t < t0: u = (t - t0 + .4) / .4; h = 900 * (1 - u * u); rot = r1 * .5 * (1 - u) + r2 * .12
                else: d = t - t0; h = 26 * 4 * clamp(d / .17) * (1 - clamp(d / .17)); rot = osc(t, t0, r2 * .12, 3.2, 8)
                a, z = b["anda"] + .24 + .07 * j, b["para"] + .16 + .055 * j; N = 3
                if t >= a and i2 < 0:       # sobrou letra: essa não vai, tomba
                    d = t - a; u = clamp(d / .42); rot = -math.pi / 2 * (u ** 3) + osc(t, a + .42, .07, 4, 9) * (d > .42); h = w * .5 * math.sin(-rot) * 0
                elif t >= a:
                    u = clamp((t - a) / (z - a)) * N; k = min(N - 1, int(u)); f = u - k if t < z else 1; q = clamp((f - .1) / .9); xa, xb = x, s.p2[i2]
                    x = xa + (xb + 8 - xa) * (k + q) / N; h = (64, 96, 46)[k] * (.7 + .3 * s.I) * 4 * q * (1 - q); rot = .2 * (1 - 2 * q) * (f < 1) * (1 if q else 0)
                    if k > 1 or (k == 1 and q > .5): ch = s.pal[1][i2]; w = s.l2[i2]
                    if k == 1: fl = abs(math.cos(math.pi * q)) if ch else q
                    if ch is None: continue
                    if t >= z: d = t - z; x = xb + 8 * math.exp(-9 * d) + osc(t, z, 7, 3.5, 8) - 7 * math.exp(-8 * d); rot = osc(t, z, .10, 3.2, 7)
                if ch is None: continue
                if t >= b["pop"]:
                    d = t - b["pop"]; x -= d * (260 + 190 * j); h += d * (2700 + 300 * r1) - 500 * d * d; rot += d * (r2 * 9 - 3)
                    if h > 1050: continue
                o.append((ch, x, h, rot, max(.06, fl), j, w))
        for i, ch in enumerate(s.pal[2]):
            r1, r2 = s.al[(i * 5 + 3) % 12]; t0 = b["pouso"] - .10 + .052 * ((i * 3) % len(s.pal[2])); 
            if t < t0 - .36: continue
            if t < t0: u = (t - t0 + .36) / .36; h = 980 * (1 - u * u); rot = r1 * .7 * (1 - u) + r2 * .16
            else: d = t - t0; h = 30 * 4 * clamp(d / .18) * (1 - clamp(d / .18)); rot = osc(t, t0, r2 * .16, 3, 6.5)
            g = b["aponta"] + .3 + .05 * i; d = t - g           # onda seca quando ela aponta
            if 0 < d < .24: h += 24 * 4 * (d / .24) * (1 - d / .24)
            o.append((ch, s.p3[i], h, rot, 1.0, i, s.l3[i]))
        return o
    # ---------------------------------------------------------------- balão
    def _balao(s):
        b = s.b; m = b["balao"]; E = lambda k: np.array([trilha(t, k) for t in s.ts])
        q = E([(m, 0, "l"), (m + .06, .13, "o"), (m + .24, .13, "l"), (m + .30, .22, "o"), (m + .46, .22, "l"), (m + .52, .31, "o"), (b["forca"], .31, "l"), (b["pop"] - .02, .25, "io"), (b["pop"], 1, "l")])
        s.bq = mola(q, 2.9, .42); s.bp = mola(E([(m, (1330, 640), "l"), (m + .5, (1206, 548), "io"), (b["pop"] - .01, (1206, 548), "l"), (b["pop"], (690, 385), "l")]), 2.5, .55)
        s.bw = mola(np.gradient(s.bq) * TX * .05, 2.2, .18)
        s.tip = mola(np.array([s.boca_mundo(t) for t in s.ts]), 6, .7)
    def balao(s, t):
        b = s.b
        if t < b["balao"] + .01: return None
        i = s.i(t); q = max(.02, s.bq[i]); w = s.bw[i]; x, y = s.bp[i]; k = clamp((q - .3) / .7); y += 5 * math.sin(t * 1.7) * k; j = 0
        if b["forca"] < t < b["pop"]: j = math.sin(t * 95) * 3
        tx, ty = s.tip[i]; return dict(x=x + j, y=y, w=940 * q * (1 + w * .5), h=566 * q * (1 - w * .5), tip=(tx - 34 - 118 * k, ty - 4 - 10 * k), k=k, q=q)
    def graos_digitando(s, t):
        """Três grãos quicando dentro do balão: 'digitando...'. A capa do próximo vídeo cobre."""
        b = s.b; o = []; bl = s.balao(t)
        for i in range(3):
            t0 = b["limpo"] + .10 + i * .13; d = t - t0
            if d < 0: continue
            e = trilha(d, [(0, 0, "l"), (.12, 1.2, "o"), (.24, 1, "io")]); f = (d - .5 - i * 0) % 1.5 if d > .5 else 9; u = f / .34
            o.append((bl["x"] + (i - 1) * 132, bl["y"] - 6 - (44 * 4 * u * (1 - u) if 0 < u < 1 else 0), 46 * e))
        return o
    # ---------------------------------------------------------------- estouro
    def _particulas(s, sem):
        r = random.Random(sem); b = s.b; x0, y0 = 1480, CHAO - 170; s.part = []
        for i in range(int(16 + 26 * s.I)):
            a = -math.pi / 2 + r.gauss(0, 1.0); v = r.uniform(500, 1750) * (.75 + .25 * s.I); s.part.append(dict(t=b["pop"], x=x0, y=y0, vx=math.cos(a) * v * (.75 if math.cos(a) < 0 else 1.1), vy=math.sin(a) * v, r=r.uniform(13, 27), rv=r.uniform(-9, 9), i=i, k="floco" if i % 3 else "grao", chao=CHAO + (r.uniform(-14, 4) if i % 5 == 0 else r.uniform(48, 88)), e=r.uniform(.25, .42)))
        s.sim = []
        for p in s.part:
            x, y, vx, vy, ro, rv = p["x"], p["y"], p["vx"], p["vy"], r.uniform(0, 6), p["rv"]; tr = []; g = 2500
            for _ in range(int((b["fim"] + .3 - p["t"]) * TX)):
                vy += g / TX; vx *= .9965; vy *= .998; x += vx / TX; y += vy / TX; ro += rv / TX
                lim = p["chao"] - p["r"] * .62
                if y > lim and vy > 0:
                    y = lim; vy = -vy * p["e"]; vx *= .5; rv *= .5
                    if abs(vy) < 130: vy = 0; vx *= .8; rv *= .7
                tr.append((x, y, ro))
            if 120 < x < 1215 and (p["i"] % 5 or p["chao"] < CHAO + 20): tr = tr[:1]          # não acumula na frente das letras
            s.sim.append(np.array(tr))
        # a pipoca atrasada, que cai na cabeça dela
        s.topo = CHAO - 512 * S_PIP
    def particulas(s, t):
        """[(tipo, x, y, r, rot, i, chao)]"""
        o = []
        for p, tr in zip(s.part, s.sim):
            j = int((t - p["t"]) * TX)
            if 0 <= j < len(tr):
                x, y, ro = tr[j]
                if 1330 < x < 1690 and p["chao"] < CHAO + 24 and t > s.b["pouso"]: continue      # nada parado atravessando os pés dela
                o.append((p["k"], x, y, p["r"], ro, p["i"], p["chao"]))
        tc = s.b["toc"]; d = t - tc; xt = s.pos[s.i(t)][0]
        if -.62 < d < 0: u = 1 + d / .62; o.append(("floco", xt + 14, -80 + (s.topo - 12 + 80) * u * u, 28, 3 * u, 1, 9999))
        elif 0 <= d < .62: u = d / .62; o.append(("floco", xt + 14 + 165 * u, s.topo - 12 - 420 * u + (CHAO + 40 - s.topo + 420 - 4) * u * u, 28, 3 + 8 * u, 1, CHAO + 52))
        elif d >= .62: u = clamp((d - .62) / .2); o.append(("floco", xt + 179 + 22 * EASE["o"](u), CHAO + 36 - 34 * 4 * u * (1 - u), 28, 11 + 1.2 * EASE["o"](u), 1, CHAO + 52))
        return o
    # ---------------------------------------------------------------- câmera
    def _camera(s):
        b = s.b; E = lambda k: np.array([trilha(t, k) for t in s.ts]); f, p = b["forca"], b["pop"]
        c = E([(0, (800, 640, 1.42), "l"), (b["chega"], (806, 660, 1.5), "l"), (b["solta"], (790, 660, 1.62), "io"), (b["solta"] + .02, (560, 590, 1.24), "l"), (b["cora"], (500, 590, 1.24), "l"), (b["anda"], (530, 600, 1.27), "l"), (b["para"] - .1, (1120, 630, 1.30), "io"), (b["balao"], (1178, 636, 1.33), "io"), (b["ombros"], (1205, 640, 1.38), "io"), (f, (1228, 645, 1.42), "l"), (p - .01, (1330, 662, 1.68), "i"), (p, (960, 540, 1.0), "l"), (b["fim"], (960, 540, 1.0), "l")])
        antes = mola(c, 1.9, .95); dep = mola(c, 1.75, .78); ip = s.i(p); c2 = antes.copy()
        # depois do estouro, a mola parte do ponto em que a câmera estava
        x = antes[ip].copy(); v = np.zeros(3); w = 2 * math.pi * 1.55
        for i in range(ip, s.n):
            for _ in range(4): v += (w * w * (np.array([960, 540, 1.0]) - x) - 2 * .74 * w * v) / TX / 4; x = x + v / TX / 4
            c2[i] = x
        s.c = c2
    def camera(s, t):
        b = s.b; i = s.i(t); x, y, z = s.c[i]; I = s.I
        for t0, A, k in ((b["chega"], 9 if s.entrada == "cai" else 0, 11), (b["pop"], 30, 6.5), (b["pouso"], 11, 9)):
            d = t - t0
            if d > 0: x += A * I * math.exp(-k * d) * math.sin(d * 71); y += A * I * math.exp(-k * d) * math.sin(d * 88 + 1)
        u = clamp((t - b["limpo"]) / (b["fim"] - b["limpo"])); z *= 1 + .018 * EASE["io"](u)
        return x, y, z * s.z_fim, 0.0
