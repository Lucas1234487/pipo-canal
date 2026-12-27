#!/usr/bin/env python3
"""CENA FINAL DOS LONGOS do PipoPop: "O balão vazio". Uso e parâmetros no LEIA.md.
  python3 final_longo.py serio|cinema|papel [--saida X.mp4] [--fb] [--quadros 1.2,3.4] [--folha 12]"""
import argparse, copy, json, math, os, random, subprocess, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import numpy as np, cairo, cv2
cv2.setNumThreads(1)
import pipo as P, letras as T, atuacao as A, cenarios as C, voz as V
from temas import TEMAS
from pipo import hexc
LW, LH, FPS = 1920, 1080, 30
MARCA = os.environ.get("PIPO_MARCA", os.path.join(AQUI, "marca.png"))
EASE, clamp, trilha = A.EASE, A.clamp, A.trilha

def falas_do(cfg, fb):
    """Lista [(texto, amostras, palavras)] das 4 falas; na versão fb a primeira perde o 'curte'."""
    fs = [cfg["fala_fb"]] + cfg["falas"][1:] if fb else cfg["falas"]; o = []
    for t, r, p in fs: y, w = V.fala(t, cfg["voz"], r, p); o.append((t, y, w))
    return o

class Cena:
    def __init__(s, tema="serio", fb=False, dur=11.0, **muda):
        s.cfg = copy.deepcopy(TEMAS[tema]) if isinstance(tema, str) else copy.deepcopy(tema); s.cfg.update(muda); g = s.cfg; s.fb = fb; s.dur = dur
        s.falas = falas_do(g, fb); f = s.falas; ult = f[0][2][-1]; s.leg_on = g.get("legendas", True)
        d1 = len(f[0][1]) / V.SR; s.b = A.tempos((d1, ult[1] if not fb else d1 - .1, len(f[1][1]) / V.SR, len(f[2][1]) / V.SR, len(f[3][1]) / V.SR), fim=dur, passo=g["passo"])
        pal = (g["palavra_fb"],) + tuple(g["palavras"][1:]) if fb else g["palavras"]
        s.a = A.Ato(s.b, g["intensidade"], g["fonte"], pal, g["cap"], g["entrada"], z_fim=g["zoom"])
        s.m3 = None
        if g["cenario"] == "tres_d":
            import hashlib, mundo3d
            assina = hashlib.md5((json.dumps([g, s.b, pal], sort_keys=True, default=str) + "".join(open(os.path.join(AQUI, x)).read() for x in ("mundo3d.py", "atuacao.py", "pipo.py"))).encode()).hexdigest()[:10]; s.m3 = mundo3d.Mundo3D(s, os.path.join(os.environ.get("PIPO_TMP3D", "/tmp/final3d"), assina)); s.placas = []
        else: s.placas = getattr(C, g["cenario"])(g)
        s.camada = [cairo.ImageSurface(cairo.FORMAT_ARGB32, LW, LH) for _ in range(4)]
        r = np.random.default_rng(8); s.graos = [cv2.GaussianBlur(r.normal(0, 1, (LH + 64, LW + 64)).astype(np.float32), (0, 0), .7) * 1.6 for _ in range(3)]
        y, x = np.mgrid[0:LH, 0:LW].astype(np.float32); d = np.hypot((x - 960) / 1180, (y - 520) / 760); s.vin = (1 - g["vinheta"] * np.clip(d - .35, 0, 1) ** 1.6)[..., None]
        s.marca = cairo.ImageSurface.create_from_png(MARCA); s.po = [(random.Random(i).uniform(-500, 2400), random.Random(i + 99).uniform(-200, 860), random.Random(i + 7).uniform(.4, 1.6), random.Random(i + 3).uniform(0, 6.3)) for i in range(70)]
        s.tex = (.94 + .11 * C.ruido(77, LW, LH, 6, 3))[..., None]; s._leg = {}; s.ps = [(l0, l0 + len(q[1]) / V.SR) for l0, q in zip((s.b["f1"], s.b["f2"], s.b["f3"], s.b["f4"]), f)]
    # ------------------------------------------------ utilidades
    def ctx(s, i, cam):
        sf = s.camada[i]; c = cairo.Context(sf); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER); x, y, z, r = cam
        c.translate(960, 540); c.scale(z, z); c.rotate(r); c.translate(-x, -y); return c
    def px(s, i):
        sf = s.camada[i]; sf.flush(); return np.frombuffer(sf.get_data(), np.uint8).reshape(LH, LW, 4)
    def caixa(s, a, m=0):
        x, y, w, h = cv2.boundingRect(a[..., 3]) if a.ndim == 3 else cv2.boundingRect(a)
        return None if w == 0 else (max(0, x - m), max(0, y - m), min(LW, x + w + m), min(LH, y + h + m))
    def cola(s, f, i, luz=None):
        """Camada i sobre o quadro, com o acabamento do tema."""
        a = s.px(i); g = s.cfg; m = 46 if g["luz_pipo"] == "papel" else 14; q = s.caixa(a, m)
        if not q: return
        x0, y0, x1, y1 = q; a = a[y0:y1, x0:x1].astype(np.float32) / 255; rgb, al = a[..., :3].copy(), a[..., 3]; d = f[y0:y1, x0:x1]; z = s.z
        if g["luz_pipo"] == "papel" and luz != "liso":
            b = cv2.dilate(al, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(7 * z) * 2 + 1,) * 2)); b = cv2.GaussianBlur(b, (0, 0), .8)
            M = np.float32([[1, 0, 9 * z], [0, 1, 12 * z]]); h, w = b.shape; sh = cv2.GaussianBlur(cv2.warpAffine(b, M, (w, h)), (0, 0), 7 * z)
            d *= (1 - .36 * sh)[..., None]; e = np.clip(b - cv2.warpAffine(b, np.float32([[1, 0, -1.5], [0, 1, -2.5 * z]]), (w, h)), 0, 1)
            pap = np.float32([.90, .96, .985]) * (1 - .22 * e)[..., None]; d[:] = d * (1 - b[..., None]) + pap * b[..., None]; rgb *= s.tex[y0:y1, x0:x1]
        elif g["luz_pipo"] == "contra" and luz in ("pipo", "obj"):
            h, w = al.shape; k = 1.0 if luz == "pipo" else .6; so = cv2.GaussianBlur(al, (0, 0), 5 * z); mv = lambda dx, dy: cv2.warpAffine(so, np.float32([[1, 0, dx * z], [0, 1, dy * z]]), (w, h))
            c = np.clip(al - mv(-7, 9), 0, 1) * al; fr = np.clip(al - mv(26, -8), 0, 1) * al; lz = C.bgr(g["luz"]); amb = .98 if g["dessat"] == 0 else .80
            if g["dessat"]: cz = rgb @ np.float32([.11, .59, .30]); rgb = rgb * (1 - g["dessat"]) + cz[..., None] * g["dessat"]; ver = np.clip(rgb[..., 2] - rgb[..., 1] * 1.7, 0, 1)[..., None]
            rgb = rgb * (amb - .36 * fr[..., None] * k) * (np.float32([.86, .95, 1.03]) if not g["dessat"] else np.float32([.94, .98, 1.0])); rgb = rgb + (lz * .95 * c[..., None] * k) * (al[..., None])
            rgb = np.minimum(rgb, al[..., None])
        d[:] = d * (1 - al[..., None]) + rgb
    def tela(s, x, y): cx, cy, z, _ = s.cam; return 960 + (x - cx) * z, 540 + (y - cy) * z
    # ------------------------------------------------ peças
    def letra(s, c, L):
        ch, x, h, rot, fl, i, w = L; g = s.cfg; k = s.a.corpo; cap = s.a.cap; c.save(); c.translate(x, A.CHAO - 2 - h)
        if rot: bx = w * .42 * (1 if rot > 0 else -1); c.translate(bx, 0); c.rotate(rot); c.translate(-bx, 0)     # balança na quina, como objeto rígido
        c.scale(fl, 1); cam = lambda dx=0, dy=0: (c.new_path(), T.caminho(c, g["fonte"], ch, k, dx, dy)); c.set_line_join(1)
        if g["letra"] == "ouro":
            for j, al in ((2, .30), (1, .62)): cam(9 * j, -9 * j); c.set_line_width(3); c.set_source_rgba(*hexc("#FFCB57"), al); c.stroke()      # eco
            cam(); c.set_line_width(9); c.set_source_rgb(*hexc("#1A0E05")); c.stroke_preserve(); gr = cairo.LinearGradient(0, -cap, 0, 0); gr.add_color_stop_rgb(0, *hexc("#FFF0BE")); gr.add_color_stop_rgb(.45, *hexc("#F9C54B")); gr.add_color_stop_rgb(1, *hexc("#B87415")); c.set_source(gr); c.fill()
        elif g["letra"] == "luz": cam(); gr = cairo.LinearGradient(0, -cap, 0, 0); gr.add_color_stop_rgb(0, *hexc("#F2EBDB")); gr.add_color_stop_rgb(1, *hexc("#A79F8E")); c.set_source(gr); c.fill()
        else: cam(); c.set_source_rgb(*hexc((g["laranja"], g["amarelo"], g["petroleo"], g["vinho"])[(i * 3) % 4 if i < 9 else 0])); c.fill()
        c.restore()
    def _corpo_balao(s, c, b, ex=0):
        x, y, w, h, (tx, ty) = b["x"], b["y"], b["w"] + ex * 2, b["h"] + ex * 2, b["tip"]; r = h * .36; c.new_path(); P.B._m_rr(c, x - w / 2, y - h / 2, w, h, r)
        cx, cy = x + w / 2 - r, y + h / 2 - r; q = lambda g, k=1: (cx + math.cos(math.radians(g)) * r * k, cy + math.sin(math.radians(g)) * r * k); p1, p2 = q(18), q(66); mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        c.new_sub_path(); c.move_to(*q(18, .97)); c.line_to(*p1); c.curve_to(*q(30, 1.12), mx + (tx - mx) * .6, my + (ty - my) * .35, tx, ty); c.curve_to(mx + (tx - mx) * .5, my + (ty - my) * .72, *q(58, 1.14), *p2); c.line_to(*q(66, .97)); c.close_path()
    def balao(s, c, b, t):
        g = s.cfg; cor = hexc(g["balao"]); lw = 7 if b["k"] > .4 else 6; c.set_line_join(1)
        if g["balao_eco"]:
            for j, al in ((2, .28), (1, .6)): c.save(); c.translate(-15 * j * (.5 + .5 * b["k"]), 15 * j * (.5 + .5 * b["k"])); s._corpo_balao(c, b); c.set_line_width(4); c.set_source_rgba(*hexc(g["luz"]), al); c.stroke(); c.restore()
        al = 1.0 if g["letra"] != "luz" else .94; c.push_group(); s._corpo_balao(c, b)
        if g["letra"] != "papel": c.set_line_width(lw * 2 if g["letra"] == "ouro" else 0.1); c.set_source_rgb(*hexc(g["escuro"])); c.stroke_preserve()
        gr = cairo.RadialGradient(b["x"] + b["w"] * .3, b["y"] - b["h"] * .4, 10, b["x"], b["y"], b["w"] * .85); cl = P.mix(cor, (1, 1, 1), .35); es = P.mix(cor, hexc(g.get("meio", "#C9B48A")), .30 if g["letra"] != "papel" else .12)
        gr.add_color_stop_rgb(0, *cl); gr.add_color_stop_rgb(.45, *cor); gr.add_color_stop_rgb(1, *es); c.set_source(gr); c.fill(); c.pop_group_to_source(); c.paint_with_alpha(al)
        for x, y, r in s.a.graos_digitando(t):
            if r > 1: P.grao_milho(c, x, y, r, 0, hexc(g["laranja"]) if g["letra"] == "papel" else hexc("#B08F52") if g["letra"] == "luz" else None)
    def disco(s, f, t):
        g = s.cfg; b = s.b; x, y, r = g["disco"]; c = s.ctx(0, s.cam); fl = math.exp(-max(0, t - b["pop"]) * 3.0) * (t >= b["pop"]); k = 1 + .06 * A.osc(t, b["pop"], 1, 2.2, 4); R = r * k; m = EASE["b"](clamp((t - b["limpo"] - .02) / .34))
        if g["letra"] == "ouro":
            c.new_path(); c.arc(x, y, R, 0, 7); c.set_source_rgba(*hexc(g["escuro"]), .55); c.fill()
            for rr, lw, al in ((R, 9, 1), (R + 17, 2.5, .6), (R + 30 + 40 * fl, 1.6, .35)): c.new_path(); c.arc(x, y, rr, 0, 7); c.set_line_width(lw); c.set_source_rgba(*hexc("#FFE39A"), al * (.72 + .28 * fl)); c.stroke()
        elif g["letra"] == "luz":
            gr = cairo.RadialGradient(x - 30, y - 30, 10, x, y, R); q = s.nivel(t); gr.add_color_stop_rgba(0, *hexc("#F4ECDA"), .93 * q); gr.add_color_stop_rgba(.93, *hexc("#CFC7B5"), .90 * q); gr.add_color_stop_rgba(1, *hexc("#CFC7B5"), 0); c.set_source(gr); c.new_path(); c.arc(x, y, R, 0, 7); c.fill()
        else:
            c.new_path(); c.arc(x, y, R, 0, 7); c.set_source_rgb(*hexc(g["laranja"])); c.fill(); c.new_path(); c.arc(x, y, R * .80, 0, 7); c.set_source_rgb(*hexc(g["amarelo"])); c.fill()
        if m > .01: q = R * 1.36 / 600 * m; c.save(); c.translate(x, y); c.scale(q, q); c.set_source_surface(s.marca, -300, -300); c.get_source().set_filter(cairo.FILTER_BEST); c.paint(); c.restore()
        s.cola(f, 0, None)
        if g["letra"] != "papel":       # brilho do aro, em 1/8 da resolução
            sx, sy = s.tela(x, y); yy, xx = np.mgrid[0:LH // 8, 0:LW // 8].astype(np.float32); d = np.hypot(xx * 8 - sx, yy * 8 - sy); q = np.exp(-(np.abs(d - R * s.z) / (46 * s.z + 150 * fl)) ** 1.1) * (.34 + .55 * fl) if g["letra"] == "ouro" else np.exp(-(np.maximum(0, d - R * s.z) / (120 * s.z)) ** .9) * .22 * (s.nivel(t) + fl)
            f += cv2.resize(q, (LW, LH))[..., None] * C.bgr(g["luz"])
    def nivel(s, t):
        """Luz da sala. No cinema ela acende no 'tum', com uma falhada."""
        if s.cfg["entrada"] != "luz": return clamp(t / .12)
        d = t - s.b["chega"]; return .10 if d < 0 else (.8 if d < .06 else .35 if d < .11 else .35 + .65 * EASE["o"](clamp((d - .11) / .35)))
    def sombras(s, f, t):
        """Contato: elipse que encolhe e clareia quando o objeto sobe. Mais a projeção (reflexo, sombra longa)."""
        m = np.zeros((LH // 4, LW // 4), np.float32); z = s.z; o = []; p, x, h, e, sx, sy, r, inc = s.a.pipo(t); o.append((x, (165 if p["forma"] == "espiga" else 190) * e * sx, h, 1.0)); q = s.a.cora(t)
        if q: o.append((q[0], 36 * q[2] / 46, q[1], .8))
        o += [(L[1], L[6] * .5 * max(.25, L[4]), L[2], .8) for L in s.a.letras(t)]; o += [(x, r * .8, max(0, ch - r * .62 - y), .55) for k, x, y, r, ro, i, ch in s.a.particulas(t) if ch < 9000 and ch - y < 160]
        chs = {0: A.CHAO}
        for x, w, h, k in o:
            q = max(clamp(1 - h / 420), .34 * clamp(1 - h / 1100)); X, Y = s.tela(x, A.CHAO + 3); a = k * q ** 1.6
            if a > .02: cv2.ellipse(m, ((X / 4, Y / 4), (max(1, 2 * w * z * (.8 + .35 * (1 - q)) / 4), max(1, w * z * .19 / 4)), 0), a, -1, cv2.LINE_AA)
        m = cv2.GaussianBlur(m, (0, 0), 2.4 * z); f *= 1 - (.62 if s.cfg["letra"] != "papel" else .42) * np.clip(cv2.resize(m, (LW, LH)), 0, 1)[..., None]
    def projeta(s, f):
        g = s.cfg; _, gy = s.tela(0, A.CHAO); gy = int(gy)
        if g["letra"] == "papel" or gy >= LH - 4: return
        ref = g["letra"] == "ouro"; k = .62 if ref else .95; inc = 0 if ref else -.42; al = np.zeros((LH // 2, LW // 2, 4), np.float32); M = np.float32([[.5, inc * .5, -inc * .5 * gy], [0, -.5 * k, .5 * gy * (1 + k)]])
        for i in (1, 2): w = cv2.warpAffine(s.px(i), M, (LW // 2, LH // 2), flags=cv2.INTER_AREA).astype(np.float32) / 255; al = al * (1 - w[..., 3:]) + w
        al = cv2.GaussianBlur(al, (0, 0), 3 if ref else 5); al = cv2.resize(al, (LW, LH)); y = np.arange(LH, dtype=np.float32); fd = np.where(y > gy, np.exp(-(y - gy) / ((90 if ref else 150) * s.z)), 0)[:, None, None]
        if ref: f *= 1 - .30 * al[..., 3:] * fd; f += al[..., :3] * fd * .34 * C.bgr(g["luz"]) ** .6
        else: f *= 1 - .72 * al[..., 3:] * fd
    # ------------------------------------------------ quadro
    def mundo(s, t):
        g, b, a = s.cfg, s.b, s.a; s.cam = cam = a.camera(t); s.z = z = cam[2]; tc = t if g["passo"] == 1 else math.floor(t * FPS / g["passo"] + 1e-6) * g["passo"] / FPS
        if s.m3:
            f = s.m3.quadro(t); d = tc - b["pop"]
            if 0 <= d < .5: f += math.exp(-d * 13) * .16 * C.bgr(g["luz"])
            return f * (.15 + .85 * s.nivel(t))
        for im, pf in s.placas:
            k = z / C.RS; M = np.float32([[k, 0, 960 + (C.X0 - cam[0]) * z], [0, k, 540 + (C.Y0 - cam[1]) * z]]); f = cv2.warpAffine(im, M, (LW, LH), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255
        f *= .15 + .85 * s.nivel(t); s.disco(f, tc)
        # poses nas camadas: 1 = letras + coração, 2 = Pipo, 3 = balão / frente
        c = s.ctx(1, cam); [s.letra(c, L) for L in a.letras(tc)]; q = a.cora(tc)
        if q: x, h, r, sx, sy, ro = q; P.coracao(c, x, A.CHAO + 6 - h, r, sx, sy, ro)
        gr = a.grao(tc)
        if gr: P.grao_milho(c, *gr)
        frente = []
        for k, x, y, r, ro, i, ch in a.particulas(tc): (frente.append((k, x, y, r, ro, i)) if ch > A.CHAO + 18 and (y > A.CHAO - 50 or abs(x - 1500) > 185) else (P.flocos(c, x, y, r, ro, i) if k == "floco" else P.grao_milho(c, x, y, r * .8, ro)))
        p, x, h, e, sx, sy, ro, inc = a.pipo(tc); c = s.ctx(2, cam); P.desenha(c, x, A.CHAO - h, e, p, sx, sy, ro, inc)
        s.projeta(f); s.sombras(f, tc); bl = a.balao(tc); ordem = lambda: s.cola(f, 3, "liso" if g["letra"] != "papel" else None)
        if bl:
            c = s.ctx(3, cam); s.balao(c, bl, tc)
            if g["letra"] == "ouro": s._sombra_parede(f)
            ordem()
        # clarões: o grão e o estouro
        c = s.ctx(3, cam); d = tc - b["pim"]
        pap = g["letra"] == "papel"        # no papel o clarão é um recorte: abre, segura e fecha, sem transparência
        if 0 <= d < .22: s.estrela(c, 600, 400, trilha(d, [(0, 60, "l"), (.08, 250, "o"), (.12, 250, "l"), (.22, 0, "i")]) if pap else 34 + 300 * EASE["o"](d / .22), 9, 1 if pap else (1 - d / .22) ** 1.3, .3)
        d = tc - b["pop"]
        if 0 <= d < .30:
            u = clamp(d / .17); X, Y = 1480, A.CHAO - 190; s.estrela(c, X, Y, trilha(d, [(0, 300, "l"), (.07, 560, "o"), (.13, 540, "l"), (.28, 0, "i")]) if pap else 190 + 520 * EASE["o"](u), 15, 1 if pap else (1 - u) ** 1.2, .1); g["letra"] != "luz" and s.riscos(c, X, Y, d)
        s.cola(f, 3, "liso"); nv = s.nivel(t) if g["entrada"] == "luz" else 1; s.cola(f, 1, "obj"); s.cola(f, 2, "pipo")
        if frente:
            c = s.ctx(3, cam); [(P.flocos(c, x, y, r, ro, i) if k == "floco" else P.grao_milho(c, x, y, r * .8, ro)) for k, x, y, r, ro, i in frente]; s.cola(f, 3, "obj")
        if nv < 1: f *= .22 + .78 * nv
        d = tc - b["pop"]
        if 0 <= d < .5: f += (math.exp(-d * 13) * (.24 if g["letra"] != "papel" else .16)) * C.bgr(g["luz"])
        return f
    def _sombra_parede(s, f):
        a = s.px(3)[::4, ::4, 3].astype(np.float32) / 255; h, w = a.shape; a = cv2.GaussianBlur(cv2.warpAffine(a, np.float32([[1, 0, -4 * s.z], [0, 1, 7 * s.z]]), (w, h)), (0, 0), 8 * s.z); f *= 1 - .5 * cv2.resize(a, (LW, LH))[..., None]
    def estrela(s, c, x, y, r, n, al, ph):
        if r < 2 or al <= 0: return
        if s.cfg["letra"] == "luz":        # sóbrio: clarão redondo e macio, sem estrela
            g = cairo.RadialGradient(x, y, 0, x, y, r); [g.add_color_stop_rgba(k, *hexc(s.cfg["luz"]), al * q) for k, q in ((0, .95), (.25, .6), (.6, .16), (1, 0))]; c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 7); c.fill(); return
        c.new_path()
        for i in range(n * 2): a = ph + i * math.pi / n; q = r * ((1.0 + .22 * math.sin(i * 2.3)) if i % 2 == 0 else .46); c.line_to(x + math.cos(a) * q, y + math.sin(a) * q)
        c.close_path(); g = cairo.RadialGradient(x, y, 0, x, y, r * 1.1); lz = hexc(s.cfg.get("clarao", s.cfg["luz"])); ouro = s.cfg["letra"] == "ouro"; g.add_color_stop_rgba(0, *P.mix(lz, (1, 1, 1), .25 if ouro else .1), al); g.add_color_stop_rgba(.55, *P.mix(lz, (1, 1, 1), .1), al * .95); g.add_color_stop_rgba(1, *lz, al * (.25 if s.cfg["letra"] != "papel" else .9)); c.set_source(g); c.fill()
    def riscos(s, c, x, y, d):
        r = random.Random(4); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(18): a = i / 18 * 6.283 + r.uniform(-.12, .12); v = r.uniform(1700, 3000); r0 = 170 + v * d; l = 190 * (1 - d / .30) * r.uniform(.5, 1); c.new_path(); c.move_to(x + math.cos(a) * r0, y + math.sin(a) * r0); c.line_to(x + math.cos(a) * (r0 + l), y + math.sin(a) * (r0 + l)); c.set_line_width(7 * (1 - d / .32)); c.set_source_rgba(*P.mix(hexc(s.cfg["luz"]), (1, 1, 1), .3), .9); c.stroke()
    def poeira(s, f, t):
        g = s.cfg
        if g["letra"] == "papel": return
        m = np.zeros((LH // 4, LW // 4), np.float32); d = max(0, t - s.b["pop"]); emp = 90 * (1 - math.exp(-d * 2.5))
        for x, y, r, ph in s.po:
            X = x + 26 * math.sin(t * .5 + ph) + (emp * (x - 1480) / (abs(x - 1480) + 300) if d else 0); Y = y - 11 * t * r + 14 * math.sin(t * .8 + ph * 2); sx, sy = s.tela(X, Y); cv2.circle(m, (int(sx * 4), int(sy * 4)), max(8, int(r * 1.5 * 16 * s.z / 4)), .30 + .30 * math.sin(t * 1.3 + ph * 3), -1, cv2.LINE_AA, 4)
        f += cv2.resize(cv2.GaussianBlur(m, (0, 0), 1.1), (LW, LH))[..., None] * C.bgr(g["luz"]) * (.55 if g["letra"] == "ouro" else .30) * s.nivel(t)
    def amostras(s, t):
        """Desfoque de movimento de verdade: quantas subposições, conforme a velocidade na tela do que mais corre."""
        if not s.cfg["desfoque"]: return 1
        d = .5 / FPS; a = s.a; m = 0.0; ca, cb = a.camera(t), a.camera(t + d); tela = lambda x, y, c: np.array([(x - c[0]) * c[2], (y - c[1]) * c[2]])
        def v(p, q): return float(np.abs(tela(*p, cb) - tela(*q, ca)).max()) if abs(tela(*q, ca)[0]) < 1100 and abs(tela(*q, ca)[1]) < 800 else 0
        i, j = a.i(t), a.i(t + d); m = max(v((a.pos[j][0], 700 - a.pos[j][1]), (a.pos[i][0], 700 - a.pos[i][1])), v((960, 540), (960, 540)) * .5, .6 * v(a.bp[j], a.bp[i]))
        for L, M in zip(a.letras(t), a.letras(t + d)):
            if L[0] == M[0]: m = max(m, v((M[1], 850 - M[2]), (L[1], 850 - L[2])))
        if 0 <= t - s.b['pop'] < .34: return 12
        return 1 if m < 3 else min(12, 2 + int(m / 7))
    def quadro(s, i):
        t = i / FPS; n = s.amostras(t); g = s.cfg
        if n == 1: f = s.mundo(t)
        else: f = sum(s.mundo(t + k * .5 / FPS / (n - 1)) for k in range(n)) / n          # obturador de 180 graus
        s.poeira(f, t)
        if g["brilho"]: q = cv2.resize(f, (LW // 4, LH // 4), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(np.clip(q - .62, 0, 1), (0, 0), 9) + .6 * cv2.GaussianBlur(np.clip(q - .75, 0, 1), (0, 0), 26); f += cv2.resize(q, (LW, LH)) * g["brilho"]
        f *= s.vin; f = np.where(f > .8, .8 + .2 * np.tanh((f - .8) / .2), f)
        if g["grao"]: r = random.Random(i); gx, gy = r.randrange(64), r.randrange(64); f += (s.graos[i % 3][gy:gy + LH, gx:gx + LW] * g["grao"])[..., None]
        if g["faixa"]: f[:g["faixa"]] = 0; f[LH - g["faixa"]:] = 0
        if s.leg_on: s.legenda(f, t)
        if g.get("sai", .30): f *= clamp((s.dur - t - 1 / FPS) / g.get("sai", .30))
        return (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8)
    # ------------------------------------------------ legenda
    def legenda(s, f, t):
        for (a, z), (txt, _, ws) in zip(s.ps, s.falas):
            if a - .03 <= t < z + .18:
                at = max([j for j, w in enumerate(ws) if w[1] + a <= t + .04] or [0]); k = (txt, at)
                if k not in s._leg: s._leg[k] = s._faz_leg([w[0] for w in ws], at)
                im, (x, y) = s._leg[k]; h, w = im.shape[:2]; o = clamp((t - a + .03) / .08) * clamp((z + .18 - t) / .10); d = f[y:y + h, x:x + w]; d[:] = d * (1 - im[..., 3:] * o) + im[..., :3] * o; return
    def _faz_leg(s, pal, at):
        kind, sz, cor, dest = s.cfg["legenda"]; fo = {"semi": T.SEMI, "lato": T.LATO, "cartao": T.POP}[kind]; e = T.larg(fo, "n", sz) * .5; L = [T.larg(fo, p, sz) for p in pal]; tw = sum(L) + e * (len(L) - 1); W, H = int(tw + 110), int(sz * 2.3)
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); x = 55; by = H / 2 + T.altura(fo, sz) / 2; yc = {"semi": 1008, "lato": 1012, "cartao": 1004}[kind]
        if kind == "cartao":
            for q in range(6): c.rectangle(12 + 5 - q, 8 + 7 - q, W - 32 + 2 * q, H - 24 + 2 * q); c.set_source_rgba(0, 0, 0, .05); c.fill()
            c.rectangle(12, 6, W - 32, H - 22); c.set_source_rgb(*hexc("#F8EFDC")); c.fill(); c.rectangle(12, 6, 8, H - 22); c.set_source_rgb(*hexc(dest)); c.fill(); by -= 5
        for j, p in enumerate(pal):
            if kind == "semi": T.texto(c, fo, p, sz, x, by, (0, 0, 0, 0), "l", contorno=(0, 0, 0, .55), lw=4)
            T.texto(c, fo, p, sz, x, by, (*hexc(dest if j == at else cor), 1), "l"); x += L[j] + e
        a = C.arr(sf).astype(np.float32) / 255; return a, (960 - W // 2, yc - H // 2)

def monta(tema="serio", saida=None, fb=False, dur=11.0, som=True, **muda):
    """Renderiza vídeo + som. Devolve o caminho e a lista de tempos (onde encaixar a tela final do YouTube)."""
    import som as S
    nome = tema if isinstance(tema, str) else "tema"; saida = saida or os.path.join(AQUI, f"final_{nome}{'_fb' if fb else ''}.mp4"); t0 = time.time(); s = Cena(tema, fb, dur, **muda); wav = saida[:-4] + "_som.wav"; S.mixa(s, wav); tmp = saida[:-4] + "_tmp.mp4"; n = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{LW}x{LH}", "-r", str(FPS), "-i", "-", "-i", wav, "-vf", "scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "20M", "-bufsize", "30M", "-threads", "1",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(s.quadro(i).tobytes())
        if i % 60 == 0: print(i, n, round(time.time() - t0), "s", flush=True)
    p.stdin.close()
    if p.wait(): raise RuntimeError("ffmpeg falhou")
    os.replace(tmp, saida); b = {k: round(float(v), 2) for k, v in s.b.items()}; print(saida, round(time.time() - t0), "s", b); return saida, b

def troca_som(tema, mp4=None, fb=False, dur=11.0, **muda):
    """Refaz só o som de um mp4 já renderizado; a imagem é copiada sem recodificar."""
    import som as S
    mp4 = mp4 or os.path.join(AQUI, f"final_{tema}{'_fb' if fb else ''}.mp4"); s = Cena(tema, fb, dur, **muda); wav = mp4[:-4] + "_som.wav"; S.mixa(s, wav); tmp = mp4[:-4] + "_tmp.mp4"
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-t", str(dur), "-movflags", "+faststart", tmp]); os.replace(tmp, mp4); return mp4

def folha(s, ts, arq, cols=4, larg=480):
    q = [cv2.resize(s.quadro(int(round(t * FPS))), (larg, larg * 9 // 16), interpolation=cv2.INTER_AREA) for t in ts]
    for im, t in zip(q, ts): cv2.putText(im, f"{t:.2f}", (6, 16), 0, .45, (255, 255, 255), 1, cv2.LINE_AA)
    while len(q) % cols: q.append(q[0] * 0)
    cv2.imwrite(arq, np.vstack([np.hstack(q[i:i + cols]) for i in range(0, len(q), cols)]), [1, 88])

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("tema", choices=list(TEMAS)); ap.add_argument("--saida"); ap.add_argument("--so-som", action="store_true", help="refaz só o som do mp4 que já existe"); ap.add_argument("--fb", action="store_true"); ap.add_argument("--dur", type=float, default=11.0)
    ap.add_argument("--muda", default="{}", help="JSON com chaves do tema a trocar"); ap.add_argument("--quadros", help="tempos separados por vírgula: só gera uma folha"); ap.add_argument("--cols", type=int, default=4); ap.add_argument("--larg", type=int, default=480); a = ap.parse_args(); m = json.loads(a.muda)
    if a.so_som: troca_som(a.tema, a.saida, a.fb, a.dur, **m)
    elif a.quadros:
        if ":" in a.quadros: x, y, r = map(float, a.quadros.split(":")); ts = list(np.arange(x, y, 1 / r))
        else: ts = [float(x) for x in a.quadros.split(",")]
        folha(Cena(a.tema, a.fb, a.dur, **m), ts, a.saida or f"/tmp/folha_{a.tema}.jpg", a.cols, a.larg)
    else: monta(a.tema, a.saida, a.fb, a.dur, **m)
