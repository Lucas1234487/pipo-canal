"""H 05/12 "Qual o seu nome?": ponte de estação numa cidade brasileira, quarto, mesa; pulseiras com halo e partículas.
Cenários: ph_ponte (`noite`), ph_quarto (`dia`), ph_mesa. Elementos `ph_*` (origem no centro, salvo os de BASE_SOMBRA: origem na base).
ph_braco: origem no PULSO (`lado` -1 vem da esquerda). ph_clarao: `boom` 0 a 1 = anel, mistura das cores e luz. humano com `pulseira`="#cor" usa no_pulso()."""
import math, random
import cairo
from estilo import INK, hexc, mix, texto
from midas import ret, elip, poli, linha, brilho4, cl, _fill

AZUL, ROSA = hexc("#2FB8FF"), hexc("#FF4FA8")
ROXO, OURO = hexc("#B06BFF"), hexc("#FFD23F")
BRANCO, PAPEL = hexc("#FFF8EC"), hexc("#FBF1DC")
MAD, MAD_E, MAD_L = hexc("#8A5A3A"), hexc("#5E3A26"), hexc("#B07C52")
TAU = 2 * math.pi


def grad(ctx, y0, y1, c0, c1, x0=-700, x1=1780):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(g); ctx.fill()


def luz(ctx, x, y, r, cor, a, add=False):
    ctx.save()
    if add:
        ctx.set_operator(cairo.OPERATOR_ADD)
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *cor, a); g.add_color_stop_rgba(0.45, *cor, a * 0.45); g.add_color_stop_rgba(1, *cor, 0)
    ctx.new_path(); ctx.arc(x, y, r, 0, TAU); ctx.set_source(g); ctx.fill()
    ctx.restore()


def bola(ctx, x, y, r, cor, a=1.0):
    ctx.new_path(); ctx.arc(x, y, r, 0, TAU); ctx.set_source_rgba(*cor, a); ctx.fill()


def particulas(ctx, t, x, y, cor, n, raio, a=1.0, seed=3, tam=6.0):
    r = random.Random(seed)
    for i in range(n):
        fase = (t * r.uniform(0.35, 0.8) + r.random()) % 1.0
        ang = r.uniform(0, TAU) + t * r.uniform(-0.9, 0.9)
        d = raio * (0.25 + 0.85 * fase)
        px, py = x + math.cos(ang) * d, y + math.sin(ang) * d * 0.8 - 40 * fase
        k = a * math.sin(math.pi * fase)
        bola(ctx, px, py, tam * 2.1, cor, 0.28 * k)
        bola(ctx, px, py, tam * (1 - 0.5 * fase), mix(cor, BRANCO, 0.55), k)


def aro(ctx, cx, cy, ang, larg, alt, cor, t, k=1.0, particulas_n=10, raio=150, seed=3):
    """Pulseira: halo pulsante + faixa com contas atravessando o pulso (ang = direção do braço) + partículas."""
    p = 0.5 + 0.5 * math.sin(t * 5.2 + seed)
    luz(ctx, cx, cy, raio * (0.95 + 0.22 * p) * (0.6 + 0.4 * k), cor, (0.55 + 0.25 * p) * cl(k), True)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    w, h = larg, alt
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, c in ((w + 9, INK), (w, cor)):
        ctx.new_path(); ctx.move_to(0, -h / 2); ctx.curve_to(w * 0.35, -h / 4, w * 0.35, h / 4, 0, h / 2)
        ctx.set_line_width(lw); ctx.set_source_rgb(*c); ctx.stroke()
    for i in range(5):
        u = -0.4 + 0.2 * i
        bola(ctx, w * 0.26 * (1 - (2 * u) ** 2), u * h, w * 0.21, mix(cor, BRANCO, 0.55 + 0.4 * p))
    ctx.restore()
    if k > 0.05:
        particulas(ctx, t, cx, cy, cor, particulas_n, raio * 0.8, cl(k), seed, max(3.0, w * 0.16))
        brilho4(ctx, cx + w * 0.4, cy - h * 0.42, w * (0.35 + 0.35 * p), 1.0, BRANCO) if p > 0.35 else None


def no_pulso(ctx, wr, a2, st, t):
    """Chamado pelo humano2 no braço `pulseira_lado`: wr = ponto do pulso/mão, a2 = ângulo do antebraço."""
    x, y = wr[0] - math.cos(a2) * 16, wr[1] - math.sin(a2) * 16
    aro(ctx, x, y, a2, 20, 52, hexc(st.get("pulseira")), t, st.get("pk", 1.0), 8, 100, 7 if st.get("pulseira") == "#FF4FA8" else 3)


def mao_grande(ctx, pele, esc):
    """Mão vista de lado, apontando para +x a partir do pulso (0,0)."""
    sombra = mix(pele, hexc("#7A3A22"), 0.28)
    for k, (yy, comp) in enumerate(((-48, 128), (-16, 148), (17, 138), (48, 110))):
        linha(ctx, [(70, yy), (70 + comp * 0.78, yy + 10 + k * 2)], 44, INK)
        linha(ctx, [(70, yy), (70 + comp * 0.78, yy + 10 + k * 2)], 32, pele if k % 2 == 0 else mix(pele, sombra, 0.35))
    elip(ctx, 62, 0, 88, 76, pele, 8)
    linha(ctx, [(28, 52), (104, 106)], 54, INK); linha(ctx, [(28, 52), (104, 106)], 40, pele)
    bola(ctx, 58, 22, 40, pele)


def d_braco(ctx, st, t, pal, seed):
    lado = st.get("lado", -1)
    cor = hexc(st.get("cor", "#2FB8FF")); manga = hexc(st.get("manga_cor", "#E9A23B")); pele = hexc(st.get("pele_cor", "#D99A6C"))
    ang = st.get("ang", 0.22)
    trem = st.get("treme_k", 0.0)
    ctx.save()
    ctx.translate(math.sin(t * 47 + seed) * 5 * trem, math.cos(t * 39 + seed) * 6 * trem)
    if lado > 0:
        ctx.scale(-1, 1)
    ctx.rotate(-ang)
    linha(ctx, [(-1000, 40), (-250, 8)], 214, INK); linha(ctx, [(-1000, 40), (-250, 8)], 196, manga)
    linha(ctx, [(-900, -22), (-300, -46)], 30, mix(manga, BRANCO, 0.3))
    poli(ctx, [(-270, -80), (30, -60), (30, 60), (-270, 90)], pele, 8)
    linha(ctx, [(-260, -90), (-258, 100)], 34, mix(manga, INK, 0.25))
    mao_grande(ctx, pele, 1)
    if not st.get("sem_aro"):
        aro(ctx, -48, 0, 0.0, 56, 150, cor, t, st.get("k", 1.0), 22, 260, 3 if lado < 0 else 9)
    ctx.restore()
    return {"corpo": (-420, -200, 420, 200)}


def d_aro(ctx, st, t, pal, seed):
    """Pulseira solta, desenhada por cima dos dois braços cruzados (as duas inteiras no toque)."""
    aro(ctx, 0, 0, st.get("ang", 0.0), 53, 142, hexc(st.get("cor", "#2FB8FF")), t, st.get("k", 0.7), 10, 120, seed)
    return {}


def d_faiscas(ctx, st, t, pal, seed):
    k = cl(st.get("k", 1.0))
    r = random.Random(int(t * 14) + seed)
    for i in range(int(3 + 5 * k)):
        cor = AZUL if i % 2 else ROSA
        x, y = r.uniform(-120, 120) * 0.4, r.uniform(-150, 150)
        pts = [(x, y)]
        for _ in range(3):
            x += r.uniform(-55, 55); y += r.uniform(-45, 45); pts.append((x, y))
        linha(ctx, pts, 12, mix(cor, INK, 0.05), a=0.55 * k)
        linha(ctx, pts, 4, BRANCO, a=k)
    return {}


def d_clarao(ctx, st, t, pal, seed):
    """O clímax: núcleo, anéis, partículas azul e rosa espiralando até virar roxo e dourado, raios e flash (`flash` 0 a 1)."""
    b = cl(st.get("boom", 0.0)); fl = cl(st.get("flash", 0.0))
    if b > 0.001:
        e = 1 - (1 - b) ** 2.2
        luz(ctx, 0, 0, 150 + 900 * e, mix(ROXO, ROSA, 0.25), 0.8 * min(1, b * 6) * (1 - 0.35 * b))
        luz(ctx, -90 - 120 * e, 0, 300 + 300 * e, AZUL, 0.55, True); luz(ctx, 90 + 120 * e, 0, 300 + 300 * e, ROSA, 0.55, True)
        ctx.save(); ctx.rotate(t * 0.5)
        for i in range(16):
            a = i * TAU / 16
            poli_pts = [(0, 0), (math.cos(a - 0.045) * 1200 * e, math.sin(a - 0.045) * 1200 * e), (math.cos(a + 0.045) * 1200 * e, math.sin(a + 0.045) * 1200 * e)]
            ctx.new_path(); ctx.move_to(*poli_pts[0]); ctx.line_to(*poli_pts[1]); ctx.line_to(*poli_pts[2]); ctx.close_path()
            ctx.set_source_rgba(*(OURO if i % 2 else BRANCO), 0.2 * (1 - 0.5 * b)); ctx.fill()
        ctx.restore()
        for atraso, cor, lw in ((0.0, BRANCO, 30), (0.16, OURO, 20), (0.34, ROXO, 26), (0.55, AZUL, 14)):
            u = cl((b - atraso) / (1 - atraso))
            if u > 0:
                r = 40 + 620 * (1 - (1 - u) ** 2)
                for esp, a in ((3.0, 0.22), (1.0, 0.95)):
                    ctx.new_path(); ctx.arc(0, 0, r, 0, TAU); ctx.set_line_width(lw * esp * (1 - 0.6 * u)); ctx.set_source_rgba(*cor, a * (1 - u * 0.75)); ctx.stroke()
        r_ = random.Random(11)
        for i in range(110):
            base = AZUL if i % 2 else ROSA
            m = cl(b * 1.5 - r_.random() * 0.4)
            cor = mix(base, ROXO if i % 3 else OURO, m)
            a0 = (math.pi if i % 2 else 0) + r_.uniform(-0.7, 0.7)
            d = (60 + r_.uniform(80, 620)) * e
            an = a0 + 3.4 * e * r_.uniform(0.6, 1.2) + t * 0.5
            x, y = math.cos(an) * d, math.sin(an) * d
            s = r_.uniform(6, 17) * (1 - 0.4 * b)
            linha(ctx, [(math.cos(an - 0.16) * d * 0.94, math.sin(an - 0.16) * d * 0.94), (x, y)], s, cor, a=0.75)
            bola(ctx, x, y, s * 0.75, mix(cor, BRANCO, 0.45))
        luz(ctx, 0, 0, 230, BRANCO, min(1, b * 8), True)
        brilho4(ctx, 0, 0, 150 * (0.8 + 0.2 * math.sin(t * 20)), 1.0, BRANCO)
    if fl > 0.001:
        ret(ctx, -1600, -2200, 3200, 4400, mix(BRANCO, ROXO, 0.08), a=fl)
    return {}


def d_halo(ctx, st, t, pal, seed):
    cor = hexc(st.get("cor", "#FF4FA8")); R = st.get("raio", 260)
    p = 0.5 + 0.5 * math.sin(t * 3.2)
    luz(ctx, 0, 0, R * 1.45, cor, 0.6)
    bola(ctx, 0, 0, R, mix(cor, hexc("#241640"), 0.62), 0.93)
    luz(ctx, 0, -R * 0.2, R, cor, 0.45)
    for i, (f, a) in enumerate(((1.0, 0.95), (1.08, 0.45), (1.17, 0.22))):
        ctx.new_path(); ctx.arc(0, 0, R * (f + 0.015 * p), 0, TAU); ctx.set_line_width(12 - 3 * i); ctx.set_source_rgba(*mix(cor, BRANCO, 0.4), a); ctx.stroke()
    particulas(ctx, t, 0, 0, cor, 14, R * 1.3, 0.9, seed, 7)
    return {}


def d_prova(ctx, st, t, pal, seed):
    ctx.save(); ctx.rotate(-0.1 + 0.03 * math.sin(t * 2))
    ret(ctx, -70, -90, 140, 180, PAPEL, r=8, lw=6)
    for i in range(5):
        linha(ctx, [(-48, -52 + i * 28), (24 - (i % 2) * 20, -52 + i * 28)], 7, hexc("#8C7A64"))
        linha(ctx, [(36, -56 + i * 28), (45, -46 + i * 28), (60, -66 + i * 28)], 7, hexc("#D8352A")) if i < 4 else None
    ctx.new_path(); ctx.arc(30, 62, 20, 0, TAU); ctx.set_line_width(7); ctx.set_source_rgb(*hexc("#D8352A")); ctx.stroke()
    ctx.restore()
    return {}


def d_nuvem(ctx, st, t, pal, seed):
    for i in range(7):
        x = -75 + i * 25
        f = (t * 1.6 + i * 0.37) % 1.0
        linha(ctx, [(x, 5 + 100 * f), (x - 8, 30 + 100 * f)], 8, hexc("#8FD6FF"), a=1 - f * 0.6)
    for x, y, r in ((-55, -10, 42), (0, -35, 58), (58, -8, 44)):
        bola(ctx, x, y, r + 6, INK)
    ret(ctx, -60, -22, 122, 54, INK, r=22)
    for x, y, r in ((-55, -10, 42), (0, -35, 58), (58, -8, 44)):
        bola(ctx, x, y, r, hexc("#C9D4EA"))
    ret(ctx, -58, -18, 118, 44, hexc("#C9D4EA"), r=18)
    return {}


def d_caozinho(ctx, st, t, pal, seed):
    """Cara de cachorro caramelo (orelhas caídas, língua)."""
    c, e = hexc("#D99440"), hexc("#9C5F24")
    b = 6 * math.sin(t * 7)
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 66, -38); ctx.rotate(sx * (0.45 + 0.05 * math.sin(t * 5))); elip(ctx, 0, 34, 30, 62, e, 6); ctx.restore()
    elip(ctx, 0, 0, 78, 74, c, 6)
    elip(ctx, 0, 30, 44, 34, hexc("#F2D3A4"), 5)
    elip(ctx, 4, 62 + b, 15, 23, hexc("#FF6F8D"), 5)
    elip(ctx, 0, 26, 44, 20, hexc("#F2D3A4"))
    elip(ctx, 0, 14, 17, 12, INK)
    for sx in (-1, 1):
        bola(ctx, sx * 30, -16, 11, INK); bola(ctx, sx * 30 + 4, -20, 4, BRANCO)
    return {}


def d_onibus(ctx, st, t, pal, seed):
    b = 3 * math.sin(t * 11)
    ctx.save(); ctx.translate(0, b)
    ret(ctx, -135, -80, 270, 140, hexc("#F2B22E"), r=24, lw=7)
    for i in range(4):
        x = -118 + i * 62
        ret(ctx, x, -62, 52, 60, hexc("#BDE6FF"), r=8, lw=4)
        for dx, dy, c in ((15, 14, "#8A5A3A"), (36, 8, "#D99A6C"), (26, 30, "#6B4128")):
            bola(ctx, x + dx, -52 + dy + 12, 13, hexc(c))
    ret(ctx, -135, 16, 270, 16, hexc("#D8352A"))
    ctx.restore()
    for x in (-80, 82):
        bola(ctx, x, 66, 30, INK); bola(ctx, x, 66, 12, hexc("#9AA3B5"))
    return {}


def d_abajur(ctx, st, t, pal, seed):
    luz(ctx, 0, -20, 170, hexc("#FFD98A"), 0.75, True)
    linha(ctx, [(0, -10), (0, 66)], 14, INK)
    elip(ctx, 0, 72, 46, 13, hexc("#7A5BC0"), 6)
    poli(ctx, [(-42, -74), (42, -74), (68, 0), (-68, 0)], hexc("#FFE08A"), 7)
    return {}


def d_relogio(ctx, st, t, pal, seed):
    """Despertador digital (origem na base)."""
    luz(ctx, 0, -60, 190, AZUL, 0.25)
    ret(ctx, -145, -128, 290, 122, hexc("#3A3258"), r=26, lw=7)
    ret(ctx, -122, -108, 244, 82, hexc("#0E1230"), r=12, lw=4)
    texto(ctx, st.get("hora", "21:00"), 0, -67, 68, hexc("#7CF7C4" if int(t * 2) % 2 == 0 else "#B8FFE0"))
    for x in (-100, 100):
        ret(ctx, x - 18, -8, 36, 12, INK, r=4)
    return {"corpo": (-145, -128, 145, 6)}


def _linhas_tinta(ctx, t, some):
    r = random.Random(5)
    for i in range(6):
        y = -200 + i * 72
        k = cl(some * 6 - i)                    # cada linha evapora na sua vez
        x = -250.0
        while x < 210:
            w = r.uniform(38, 78)
            pts = [(x + w * u / 6, y + r.uniform(-15, 11)) for u in range(7)]
            if k < 1:
                linha(ctx, pts, 8, hexc("#23306B"), a=(1 - k))
            if 0 < k < 1:
                for px, py in pts[::2]:
                    f = (k + r.random() * 0.4) % 1.0
                    bola(ctx, px + 24 * math.sin(t * 5 + px), py - 130 * f, 7 * (1 - f) + 2, mix(hexc("#23306B"), ROSA, f), 1 - f)
            x += w + 26


def d_caderno(ctx, st, t, pal, seed):
    """Caderno aberto numa página (centro). `some` 0 a 1: a tinta evapora; `escrito` 0 a 1: quanto já foi escrito."""
    ret(ctx, -330, -290, 660, 580, hexc("#2A8A7E"), r=26, lw=9)
    ret(ctx, -300, -265, 600, 530, PAPEL, r=10, lw=5)
    for i in range(7):
        linha(ctx, [(-272, -170 + i * 72), (272, -170 + i * 72)], 4, hexc("#B9D2EA"))
    for i in range(9):
        bola(ctx, -300, -230 + i * 57, 13, hexc("#5A5470"))
    ctx.save(); ctx.new_path(); ctx.rectangle(-300, -265, 600, 60 + 470 * cl(st.get("escrito", 1.0))); ctx.clip()
    _linhas_tinta(ctx, t, cl(st.get("some", 0.0)))
    ctx.restore()
    return {"corpo": (-330, -290, 330, 290)}


def d_caneta(ctx, st, t, pal, seed):
    """Mão escrevendo; origem na ponta da caneta."""
    dx, dy = 26 * math.sin(t * 13), 8 * math.sin(t * 19)
    ctx.save(); ctx.translate(dx, dy)
    pele = hexc("#D99A6C")
    linha(ctx, [(0, 0), (120, -165)], 34, INK); linha(ctx, [(14, -19), (120, -165)], 22, hexc("#F05D4E"))
    linha(ctx, [(190, 10), (520, 280)], 170, INK); linha(ctx, [(190, 10), (520, 280)], 154, hexc("#E9A23B"))
    elip(ctx, 135, -52, 80, 66, pele, 8)
    linha(ctx, [(110, -80), (55, -76)], 44, INK); linha(ctx, [(110, -80), (55, -76)], 32, pele)
    aro(ctx, 200, 6, 0.7, 30, 100, AZUL, t, st.get("k", 0.5), 6, 110, 3)
    ctx.restore()
    return {}


def d_caderno40(ctx, st, t, pal, seed):
    """Caderno aberto em duas páginas: a frase da fala 40 vezes (20 por página), a letra piorando."""
    ret(ctx, -480, -440, 960, 880, hexc("#2A8A7E"), r=26, lw=9)
    n = int(round(st.get("n", 40)))
    r = random.Random(8)
    for p, x0 in enumerate((-455, 8)):
        ret(ctx, x0, -418, 447, 836, PAPEL, r=10, lw=5)
        for i in range(20):
            y = -388 + i * 41
            linha(ctx, [(x0 + 18, y + 17), (x0 + 430, y + 17)], 3, hexc("#B9D2EA"))
            j = p * 20 + i
            ang, jx = r.uniform(-0.035, 0.035), r.uniform(-8, 8)
            if j < n:
                ctx.save(); ctx.translate(x0 + 224 + jx, y); ctx.rotate(ang)
                ctx.select_font_face("DejaVu Sans", cairo.FONT_SLANT_OBLIQUE, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(30)
                s = "não encosta nela"; w = ctx.text_extents(s).x_advance
                ctx.set_source_rgb(*(hexc("#B3202A") if j >= 34 or j % 11 == 7 else hexc("#23306B"))); ctx.move_to(-w / 2, 11); ctx.show_text(s)
                ctx.restore()
    linha(ctx, [(0, -418), (0, 418)], 10, hexc("#8C7A64"))
    return {"corpo": (-480, -440, 480, 440)}


def d_nome(ctx, st, t, pal, seed):
    """O nome (um rabisco ilegível, rosa) dentro de um balão de pensamento, desfazendo em partículas (`some` 0 a 1)."""
    k = cl(st.get("some", 0.0))
    for x, y, rr in ((-120, 140, 22), (-170, 185, 13)):
        elip(ctx, x, y, rr, rr, BRANCO, 5)
    elip(ctx, 0, 0, 210, 115, BRANCO, 8)
    r = random.Random(2)
    pts = [(-140 + i * 14, 30 * math.sin(i * 1.7) + r.uniform(-16, 16)) for i in range(21)]
    corte = int(len(pts) * (1 - k))
    if corte > 1:
        linha(ctx, pts[:corte], 13, ROSA)
    for i, (x, y) in enumerate(pts[corte:]):
        f = cl(k * 2.2 - i / 22)
        for j in range(3):
            bola(ctx, x + f * r.uniform(40, 220), y - f * r.uniform(30, 230) + 6 * math.sin(t * 6 + i + j), r.uniform(5, 12) * (1 - 0.6 * f), ROSA, 1 - 0.75 * f)
    return {}


def d_placa(ctx, st, t, pal, seed):
    """Placa da passarela: desenho da ponte, o dia e as duas bolinhas se encontrando."""
    pe = st.get("pe", 0)
    if pe:                                       # dois postes fincados no chão da passarela, com sombra
        for x in (-285, 285):
            elip(ctx, x, pe, 60, 14, hexc("#150A28"), 0, a=0.45)
            linha(ctx, [(x, 150), (x, pe)], 34, INK); linha(ctx, [(x, 150), (x, pe)], 22, hexc("#3D4466"))
            ret(ctx, x - 30, pe - 16, 60, 18, hexc("#3D4466"), r=5, lw=6)
    ret(ctx, -330, -190, 660, 380, hexc("#14539A"), r=30, lw=10)
    ret(ctx, -310, -170, 620, 340, hexc("#14539A"), r=22, lw=6, borda=BRANCO) if False else None
    texto(ctx, st.get("dia", "SEXTA"), 0, -105, 104, OURO)
    linha(ctx, [(-260, 70), (260, 70)], 18, BRANCO)
    ctx.new_path(); ctx.move_to(-240, 150); ctx.curve_to(-120, 0, 120, 0, 240, 150); ctx.set_line_width(16); ctx.set_source_rgb(*BRANCO); ctx.stroke()
    for i in range(-3, 4):
        linha(ctx, [(i * 66, 70), (i * 66, 24)], 9, BRANCO)
    u = (t * 0.6) % 1.0
    for sx, c in ((-1, AZUL), (1, ROSA)):
        x = sx * (230 - 195 * u)
        luz(ctx, x, 40, 60, c, 0.8, True); bola(ctx, x, 40, 18, mix(c, BRANCO, 0.3))
    return {"corpo": (-330, -190, 330, 190)}


def _pessoa_longe(ctx, x, y, s, casaco, cab, pele, passo, costas=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    elip(ctx, 0, 0, 70, 14, hexc("#150A28"), 0, a=0.35)
    for sx in (-1, 1):
        linha(ctx, [(sx * 24, -120), (sx * 28 + sx * 8 * passo, -6)], 34, INK); linha(ctx, [(sx * 24, -120), (sx * 28 + sx * 8 * passo, -6)], 24, hexc("#2B2440"))
    ret(ctx, -62, -250, 124, 148, casaco, r=44, lw=6)
    elip(ctx, 0, -296, 46, 52, pele if not costas else cab, 6)
    elip(ctx, 0, -322, 50, 34, cab, 0)
    ctx.restore()


def d_multidao(ctx, st, t, pal, seed):
    """Gente de costas indo e vindo na passarela (origem na linha dos pés)."""
    r = random.Random(st.get("sem", 4))
    cores = ("#5D6FA8", "#8A5A7E", "#3F7F78", "#A8704A", "#6B6F82", "#4C5C8A")
    n = st.get("n", 6); x0, x1 = st.get("x0", -420), st.get("x1", 420)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n + 22 * math.sin(t * 0.9 + i * 2)
        s = r.uniform(0.8, 1.0)
        _pessoa_longe(ctx, x, r.uniform(-25, 15) - 5 * abs(math.sin(t * 4 + i)), s, hexc(r.choice(cores)), hexc(r.choice(("#2B1D16", "#5A3A22", "#1E1830", "#8C8C99"))), hexc("#C98C64"), math.sin(t * 4 + i))
    return {}


def d_brilho_rosa(ctx, st, t, pal, seed):
    p = 0.5 + 0.5 * math.sin(t * 6)
    luz(ctx, 0, 0, 120 + 40 * p, ROSA, 0.95, True)
    bola(ctx, 0, 0, 16 + 4 * p, BRANCO)
    brilho4(ctx, 0, 0, 50 + 30 * p, 1.0, BRANCO)
    particulas(ctx, t, 0, 0, ROSA, 12, 130, 1.0, 9, 6)
    return {}


def d_lagrima(ctx, st, t, pal, seed):
    f = (t * 0.55) % 1.0
    for x, fa in ((-st.get("abre", 44), f), (st.get("abre", 44), (f + 0.5) % 1.0)):
        y = 70 * fa
        ctx.new_path(); ctx.move_to(x, y - 22); ctx.curve_to(x + 18, y, x + 14, y + 16, x, y + 16); ctx.curve_to(x - 14, y + 16, x - 18, y, x, y - 22); ctx.close_path()
        ctx.set_source_rgb(*hexc("#8FD6FF")); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgb(*hexc("#1D6FB0")); ctx.stroke()
    return {}


def d_veu(ctx, st, t, pal, seed):
    ret(ctx, -2000, -2600, 4000, 5200, hexc(st.get("cor", "#FFF6FF")), a=cl(st.get("k", 1.0)))
    return {}


# ---------------------------------------------------------------- cenários
def fundo_ponte(ctx, S):
    """Passarela de estação numa cidade brasileira ao entardecer: serra, morro com casinhas coloridas, prédios, trilhos e trem metropolitano, postes."""
    t = S.tv
    noite = S.opts.get("noite")
    grad(ctx, -700, 480, hexc("#3B2A6E"), hexc("#E0628A")); grad(ctx, 478, 900, hexc("#E0628A"), hexc("#FFC16B"))
    luz(ctx, 830, 640, 420, hexc("#FFE08A"), 0.8); bola(ctx, 830, 660, 90, hexc("#FFE9A8"))
    for k in range(4):
        x = (t * 9 + k * 520) % 2300 - 600
        for dx, dy, rx in ((0, 0, 90), (60, 8, 70), (-60, 12, 60)):
            elip(ctx, x + dx, 180 + k * 90 + dy, rx, 24, hexc("#F58FA0"), 0, a=0.55)
    ctx.new_path(); ctx.move_to(-700, 760); ctx.curve_to(-250, 520, 100, 640, 330, 690); ctx.curve_to(650, 560, 1100, 560, 1780, 760); ctx.line_to(1780, 900); ctx.line_to(-700, 900); ctx.close_path()
    ctx.set_source_rgb(*hexc("#7A4A80")); ctx.fill()
    r = random.Random(21)
    for i in range(70):                                       # casinhas no morro
        x = r.uniform(-500, 520); y = r.uniform(660, 800) - max(0, 120 - abs(x + 150) * 0.4)
        ret(ctx, x, y, r.uniform(34, 60), r.uniform(30, 52), hexc(r.choice(("#C8645A", "#D9A24E", "#4E8F96", "#B75E8C", "#E6C9A0"))), r=3)
        ret(ctx, x + 10, y + 10, 12, 14, hexc("#FFE08A"), a=0.9 if r.random() < 0.6 else 0.2)
    for x, w, h, c in ((420, 120, 330, "#51447E"), (545, 90, 230, "#6A5290"), (900, 130, 380, "#463A70"), (1040, 110, 260, "#5C4A86"), (1170, 150, 330, "#443868"), (-640, 130, 300, "#51447E")):
        ret(ctx, x, 880 - h, w, h, hexc(c))
        for i in range(int(h / 52)):
            for j in range(int(w / 34)):
                if r.random() < 0.55:
                    ret(ctx, x + 10 + j * 34, 880 - h + 16 + i * 52, 18, 24, hexc("#FFD98A"), a=0.85)
        linha(ctx, [(x + w / 2, 880 - h), (x + w / 2, 880 - h - 44)], 6, hexc("#2B2150"))
        bola(ctx, x + w / 2, 880 - h - 46, 7, hexc("#FF5A5A"), 1.0 if int(t * 1.6) % 2 else 0.3)
    grad(ctx, 860, 1060, hexc("#4A3A5E"), hexc("#2E2442"))      # leito dos trilhos lá embaixo
    for yy in (930, 1000):
        linha(ctx, [(-700, yy), (1780, yy)], 7, hexc("#B9A9C9"))
        for x in range(-680, 1780, 58):
            linha(ctx, [(x, yy - 4), (x - 10, yy + 18)], 8, hexc("#5A4656"))
    xt = (t * 150 + 500) % 3200 - 1500
    for v in range(3):                                          # trem metropolitano
        x = xt + v * 345
        ret(ctx, x, 850, 332, 98, hexc("#D5DBE6"), r=14, lw=5)
        ret(ctx, x, 918, 332, 18, hexc("#D8352A"))
        for j in range(5):
            ret(ctx, x + 18 + j * 62, 866, 44, 38, hexc("#FFE9A8"), r=6, lw=3)
    # tabuleiro da passarela
    ret(ctx, -700, 1040, 2480, 40, hexc("#7D7390"), lw=6)
    grad(ctx, 1080, 2600, hexc("#A89AB0"), hexc("#6A5C7E"))
    for i in range(-9, 10):
        linha(ctx, [(540 + i * 120, 1082), (540 + i * 420, 2500)], 4, hexc("#85769A"))
    for yy in (1130, 1215, 1340, 1520, 1780, 2100):
        linha(ctx, [(-700, yy), (1780, yy)], 4, hexc("#85769A"))
    for x in range(-640, 1780, 92):                              # guarda-corpo de ferro do fundo
        linha(ctx, [(x, 950), (x, 1075)], 9, hexc("#2F7D74"))
    linha(ctx, [(-700, 950), (1780, 950)], 22, INK); linha(ctx, [(-700, 950), (1780, 950)], 14, hexc("#3FA295"))
    for x in (-330, 70, 1010, 1420):                              # postes
        linha(ctx, [(x, 1075), (x, 330)], 22, INK); linha(ctx, [(x, 1075), (x, 330)], 13, hexc("#3D4466"))
        luz(ctx, x, 330, 150, hexc("#FFD98A"), 0.7, True)
        elip(ctx, x, 330, 30, 22, hexc("#FFE9A8"), 6)
    if noite:
        ret(ctx, -700, -700, 2480, 3300, hexc("#150E3A"), a=0.35)


def frente_ponte(ctx, S):
    for x in range(-620, 1780, 190):
        linha(ctx, [(x, 1560), (x, 2100)], 34, INK); linha(ctx, [(x, 1560), (x, 2100)], 22, hexc("#2F7D74"))
    for y, w in ((1560, 52), (1720, 28)):
        linha(ctx, [(-700, y), (1780, y)], w + 12, INK); linha(ctx, [(-700, y), (1780, y)], w, hexc("#3FA295"))
    linha(ctx, [(-700, 1545), (1780, 1545)], 9, hexc("#FFD98A"), a=0.8)


def fundo_quarto(ctx, S):
    t = S.tv; dia = S.opts.get("dia")
    grad(ctx, -700, 1200, hexc("#F6D9A8" if dia else "#2A2A5E"), hexc("#EAB884" if dia else "#1B1B42"))
    # janela com a cidade
    ret(ctx, 640, 250, 400, 470, hexc("#FFF4DE" if dia else "#8C84C0"), r=16, lw=9)
    grad(ctx, 270, 700, hexc("#7FC8F2" if dia else "#101A4C"), hexc("#FFE3B0" if dia else "#3A3A86"), 660, 1020)
    bola(ctx, 940, 350, 46, hexc("#FFE36B" if dia else "#F4F0D8"))
    r = random.Random(9)
    for x in range(660, 1010, 70):
        h = r.uniform(110, 240)
        ret(ctx, x, 700 - h, 66, h, hexc("#B8788A" if dia else "#151238"))
        for i in range(int(h / 40)):
            if r.random() < 0.5:
                ret(ctx, x + 14, 700 - h + 12 + i * 40, 16, 18, hexc("#FFF4DE" if dia else "#FFD98A"))
    linha(ctx, [(840, 260), (840, 710)], 12, INK); linha(ctx, [(650, 490), (1030, 490)], 12, INK)
    for x, sx in ((610, 1), (1070, -1)):
        s = 10 * math.sin(t * 1.4 + x)
        poli(ctx, [(x - 40, 230), (x + 40, 230), (x + 24 + s, 760), (x - 52 + s, 760)], hexc("#2A9D8F"), 6)
    # prateleira e pôster
    ret(ctx, 80, 430, 320, 22, MAD, lw=5)
    for i, (c, h) in enumerate((("#F05D4E", 110), ("#2A9D8F", 140), ("#F5C033", 96), ("#7A5BC0", 126))):
        ret(ctx, 110 + i * 48, 430 - h, 40, h, hexc(c), r=4, lw=5)
    ret(ctx, 120, 560, 190, 230, hexc("#F05D4E"), r=8, lw=7); bola(ctx, 215, 650, 52, hexc("#F5C033")); poli(ctx, [(135, 775), (205, 690), (295, 775)], hexc("#2B2440"))
    # cabeceira
    ret(ctx, 190, 900, 700, 380, MAD, r=60, lw=8); ret(ctx, 225, 935, 630, 330, MAD_E, r=44)
    ret(ctx, 260, 1030, 270, 150, hexc("#F4EBDC"), r=60, lw=6); ret(ctx, 550, 1030, 270, 150, hexc("#E9DCC0"), r=60, lw=6)
    # criado-mudo
    ret(ctx, 915, 1100, 270, 330, MAD, r=14, lw=8); ret(ctx, 895, 1080, 310, 34, MAD_L, r=8, lw=6)
    grad(ctx, 1430, 2600, hexc("#9A6A48" if dia else "#2E2250"), hexc("#6B4128" if dia else "#1A1238"))
    if dia:
        ctx.new_path(); ctx.move_to(660, 270); ctx.line_to(1030, 270); ctx.line_to(520, 1500); ctx.line_to(30, 1500); ctx.close_path(); ctx.set_source_rgba(1, 0.92, 0.6, 0.2); ctx.fill()


def frente_quarto(ctx, S):
    dia = S.opts.get("dia")
    cob = hexc("#F05D4E" if dia else "#7A3A78")
    ctx.new_path(); ctx.move_to(60, 1290); ctx.curve_to(300, 1235, 760, 1330, 1000, 1262); ctx.line_to(1140, 2600); ctx.line_to(-60, 2600); ctx.close_path()
    ctx.set_source_rgb(*cob); ctx.fill_preserve(); ctx.set_line_width(9); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.new_path(); ctx.move_to(62, 1300); ctx.curve_to(300, 1245, 760, 1340, 998, 1272); ctx.line_to(1008, 1342); ctx.curve_to(760, 1410, 300, 1315, 52, 1370); ctx.close_path()
    ctx.set_source_rgb(*hexc("#F4EBDC")); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.stroke()
    for x, y in ((230, 1520), (520, 1470), (820, 1540), (360, 1720), (700, 1750)):
        linha(ctx, [(x - 60, y), (x + 60, y + 24)], 10, mix(cob, INK, 0.25))


def fundo_mesa(ctx, S):
    dia = S.opts.get("dia", True)
    grad(ctx, -700, 2600, hexc("#B07C52"), hexc("#6B4128"))
    for y in range(-600, 2600, 190):
        linha(ctx, [(-700, y), (1780, y + 12)], 6, hexc("#5E3A26"))
        linha(ctx, [(-200 + (y % 700), y + 90), (180 + (y % 700), y + 96)], 5, hexc("#9A6A48"))
    luz(ctx, 760, 480, 800, hexc("#FFE9A8" if dia else "#8FB8FF"), 0.4)
    # caneca e caneta soltas
    elip(ctx, 160, 420, 118, 118, hexc("#2A9D8F"), 9); elip(ctx, 160, 420, 82, 82, hexc("#5A3218"), 6)
    ctx.new_path(); ctx.arc(290, 420, 44, -1.2, 1.2); ctx.set_line_width(24); ctx.set_source_rgb(*hexc("#2A9D8F")); ctx.stroke()
    linha(ctx, [(850, 1540), (1050, 1260)], 38, INK); linha(ctx, [(850, 1540), (1050, 1260)], 26, hexc("#F5C033"))


DESENHOS = {"ph_braco": d_braco, "ph_faiscas": d_faiscas, "ph_aro": d_aro, "ph_clarao": d_clarao, "ph_halo": d_halo, "ph_prova": d_prova, "ph_nuvem": d_nuvem, "ph_caozinho": d_caozinho,
            "ph_onibus": d_onibus, "ph_abajur": d_abajur, "ph_relogio": d_relogio, "ph_caderno": d_caderno, "ph_caneta": d_caneta, "ph_caderno40": d_caderno40,
            "ph_nome": d_nome, "ph_placa": d_placa, "ph_multidao": d_multidao, "ph_brilho_rosa": d_brilho_rosa, "ph_lagrima": d_lagrima, "ph_veu": d_veu}
BASE_SOMBRA = {"ph_relogio": (0, 150), "ph_multidao": (0, 1)}
CENARIOS = {"ph_ponte": (fundo_ponte, frente_ponte), "ph_quarto": (fundo_quarto, frente_quarto), "ph_mesa": (fundo_mesa, None)}


def registra(B, C2, base_sombra):
    import misto_cen
    B.DESENHOS.update(DESENHOS)
    base_sombra.update(BASE_SOMBRA)
    for nome, (f, fr) in CENARIOS.items():
        d = dict(fundo=f, ancoras={})
        if fr:
            d["frente"] = fr
        C2.CENARIOS[nome] = d
        C2.ASSENTOS[nome] = set()
        C2.HALOS[nome] = []
        misto_cen.CENAS[nome] = (f, fr)
