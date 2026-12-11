"""Objetos de AQUARELA do M de 11/12 (Poinsettia Day): bico-de-papagaio (vaso -> arbusto de mais de 3 m), mesa lateral,
caixote com carimbo, regua de 10 pes, folhinha DEC 11 -> 12 e neve na janela do `apto` (aquarela_lugares.py).
Origem na BASE (centro), menos folhinha (centro) e neve (canto 0,0 do mundo relativo a janela: centro)."""
import math, random
import cairo
from estilos.comum import hexc, mix, escurece
from estilo import path_suave
from estilos.aquarela import mancha, _espalha
from estilos import aquarela_lugares as LA
from estilos.aquarela_lugares import lav, ret, traco, contorno, _elipse, _sombra, _texto

NANQ = (0.17, 0.16, 0.22)
VERM, VERM2, VERDE, VERDE2 = "#D6342C", "#B0221F", "#3F8F52", "#2F7442"


def _c01(v, d=0.0):
    try:
        return max(0.0, min(1.0, float(v)))
    except (TypeError, ValueError):
        return d


def _folha(ctx, x, y, ang, comp, larg, cor, seed, k, veia=None, lw=3.6, claro=0.0):
    """Folha/bractea pontuda saindo de (x, y) na direcao ang, com nervura central e laterais."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    pts = [(0, 0), (comp * 0.22, -larg * 0.72), (comp * 0.52, -larg), (comp * 0.76, -larg * 0.55), (comp, 0),
           (comp * 0.76, larg * 0.55), (comp * 0.52, larg), (comp * 0.22, larg * 0.72)]
    c = hexc(cor) if isinstance(cor, str) else cor
    if claro:
        c = mix(c, hexc("#FF8A70"), claro)
    lav(ctx, pts, c, seed, 0.97, k, amp=1.4, borda=1, grao=False)
    contorno(ctx, pts, lw, seed + 1, 0.8)
    vc = veia or escurece(c, 0.35)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*vc, 0.85); ctx.set_line_width(lw * 0.8)
    ctx.move_to(4, 0); ctx.line_to(comp * 0.86, 0); ctx.stroke()
    ctx.set_line_width(lw * 0.55)
    for u in (0.24, 0.42, 0.60):
        for s in (-1, 1):
            ctx.move_to(comp * u, 0); ctx.line_to(comp * (u + 0.16), s * larg * 0.62); ctx.stroke()
    ctx.restore()


def _miolo(ctx, x, y, r, t, seed, brilho=0.0):
    """Flores de verdade (ciatios): cacho de bolinhas amarelo-esverdeadas com a boquinha vermelha."""
    if brilho > 0.02:
        pul = 0.85 + 0.15 * math.sin(t * 7)
        g = cairo.RadialGradient(x, y, r * 0.5, x, y, r * 3.0 * pul)
        g.add_color_stop_rgba(0, 1.0, 0.93, 0.35, 0.85 * brilho); g.add_color_stop_rgba(1, 1.0, 0.9, 0.3, 0)
        ctx.set_source(g); ctx.arc(x, y, r * 3.0 * pul, 0, math.tau); ctx.fill()
    pontos = [(0, 0), (-0.78, -0.18), (0.76, -0.24), (-0.36, 0.66), (0.44, 0.62), (0.06, -0.76), (-0.62, -0.74), (0.66, 0.38), (-0.82, 0.42)]
    for i, (px, py) in enumerate(pontos):
        bx = x + px * r + math.sin(t * 9 + i * 1.7) * r * 0.10 * brilho
        by = y + py * r + math.cos(t * 8 + i) * r * 0.10 * brilho
        rr = r * (0.40 if i else 0.46)
        ctx.set_source_rgba(*NANQ, 0.95); ctx.arc(bx, by, rr + 2.4, 0, math.tau); ctx.fill()
        _elipse(ctx, bx, by, rr, rr, "#FFD91F" if i % 3 else "#E7E04A", 1)
        _elipse(ctx, bx - rr * 0.2, by - rr * 0.3, rr * 0.34, rr * 0.34, "#FFF6B0", 1)
        _elipse(ctx, bx + rr * 0.15, by + rr * 0.2, rr * 0.22, rr * 0.22, "#C8322A", 1)


def _roseta(ctx, x, y, r, t, seed, k, brilho=0.0, nervura=0.0, folhas=True):
    """Uma 'flor' vista de frente: folhas verdes atras, 2 coroas de bracteas vermelhas e o miolo amarelo."""
    if folhas:
        for i, a in enumerate((165, 14, 128, 52, 90)):
            _folha(ctx, x, y + r * 0.1, math.radians(a), r * (1.22 if i < 2 else 1.02), r * 0.30, VERDE if i % 2 else VERDE2, seed + 3 * i, k, lw=r * 0.030 + 1)
    for i in range(7):
        a = math.radians(-90 + i * 360 / 7 + 12)
        _folha(ctx, x, y, a, r * 1.08, r * 0.30, VERM, seed + 40 + 3 * i, k, lw=r * 0.028 + 1)
    for i in range(6):
        a = math.radians(-62 + i * 60)
        _folha(ctx, x, y, a, r * 0.70, r * 0.22, VERM2 if i % 2 else "#E4483A", seed + 80 + 3 * i, k, lw=r * 0.024 + 1)
    if nervura > 0.02:                   # a 'petala' que se entrega: nervura de folha bem clara, lamina maior e contorno verde
        e = 1.0 + 0.16 * nervura
        a = math.radians(-145)
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        _folha(ctx, 0, 0, 0, r * 1.14 * e, r * 0.36 * e, VERM, seed + 120, k, veia=mix(hexc(VERM), hexc("#D9F2A6"), nervura), lw=r * 0.04 + 1.5, claro=0.1 * nervura)
        pts = [(0, 0), (r * 0.25, -r * 0.28), (r * 0.6, -r * 0.42), (r * 0.9, -r * 0.22), (r * 1.22 * e, 0), (r * 0.9, r * 0.22), (r * 0.6, r * 0.42), (r * 0.25, r * 0.28)]
        path_suave(ctx, pts, True); ctx.set_source_rgba(0.24, 0.62, 0.30, nervura * (0.75 + 0.25 * math.sin(t * 8))); ctx.set_line_width(r * 0.06); ctx.stroke()
        ctx.restore()
    _miolo(ctx, x, y, r * 0.23, t, seed + 7, brilho)


def _vaso(ctx, k, seed):
    pts = [(-52, -82), (52, -82), (38, 0), (-38, 0)]
    lav(ctx, pts, "#C9774A", seed + 1, 0.97, k, amp=1.2, borda=1); contorno(ctx, pts, 4.4, seed + 2)
    aba = ret(-60, -102, 60, -80)
    lav(ctx, aba, "#D98C5F", seed + 3, 0.97, k, amp=1.2, borda=1); contorno(ctx, aba, 4.4, seed + 4)
    traco(ctx, [(-44, -42), (44, -42)], 3, seed + 5, 0.4, True)


def desenha_poinsettia_aq(ctx, st, t, pal, seed):
    """Bico-de-papagaio (origem: base do vaso; nativo ~260 de altura). `cresce` 0..1 vira arbusto de ~1200 nativos;
    `brilho_miolo`, `nervura` 0..1; `vaso` False tira o vaso."""
    k = _espalha(t, 0.0, 0.5); g = _c01(st.get("cresce", 0.0)); br = _c01(st.get("brilho_miolo", 0.0)); ne = _c01(st.get("nervura", 0.0))
    vaso = st.get("vaso", True)
    topo = -150 - 900 * g
    if g > 0.01:                          # troncos lenhosos saindo do vaso + rosetas pelo arbusto
        lobos = [(-250, 0.50, 0.9), (235, 0.58, 0.95), (-170, 0.80, 1.0), (180, 0.84, 0.9), (-285, 0.28, 0.7), (270, 0.30, 0.72), (-40, 0.60, 0.8), (60, 0.38, 0.7)]
        for i, (dx, h, e) in enumerate(lobos):
            x, y = dx * g, -150 + (topo + 150) * h
            pts = [(0, -90), (x * 0.25, -90 + (y + 90) * 0.55), (x, y)]
            for cor, lw in ((NANQ, 17 * g + 6), (hexc("#7A5236"), 11 * g + 3)):
                ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*cor, 1); ctx.set_line_width(lw)
                ctx.move_to(*pts[0]); ctx.curve_to(pts[1][0], pts[1][1], pts[1][0], pts[1][1], pts[2][0], pts[2][1]); ctx.stroke()
        for cor, lw in ((NANQ, 30 * g + 8), (hexc("#6F4A30"), 22 * g + 4)):
            ctx.set_source_rgba(*cor, 1); ctx.set_line_width(lw); ctx.move_to(0, -90); ctx.curve_to(-30, topo * 0.4, 30, topo * 0.7, 0, topo); ctx.stroke()
    if vaso:
        _sombra(ctx, 0, -1, 76, 10, 0.3)
        _vaso(ctx, k, seed + 300)
    if g > 0.01:
        for i, (dx, h, e) in enumerate(lobos):
            x, y = dx * g, -150 + (topo + 150) * h
            _roseta(ctx, x, y, 105 * e * (0.35 + 0.65 * g), t, seed + 500 + i * 11, k)
    else:
        for i, x in enumerate((-22, 0, 22)):
            traco(ctx, [(x * 0.4, -98), (x, -132)], 7, seed + 20 + i, 0.9, False)
    _roseta(ctx, 0, topo, 98 + 30 * g, t, seed + 400, k, br, ne)
    topo_total = topo - 140
    return {"corpo": (-140 - 270 * g, topo_total, 140 + 270 * g, 0)}


def desenha_mesa_lateral_aq(ctx, st, t, pal, seed):
    """Mesinha lateral de madeira (origem: chao, centro; 340 x 221, tampo a y -221)."""
    k = _espalha(t, 0.0, 0.6); _sombra(ctx, 0, -2, 180, 16, 0.3)
    for sx in (-1, 1):
        lav(ctx, [(sx * 136 - 11, -200), (sx * 136 + 11, -200), (sx * 148 + 8, 0), (sx * 148 - 8, 0)], "#9C6F4C", seed + 2 + sx, 0.97, k, amp=1.2, borda=1)
    lav(ctx, ret(-142, -84, 142, -68), "#A97C55", seed + 5, 0.95, k, amp=1.5, borda=1)
    lav(ctx, ret(-150, -200, 150, -172), "#B47F56", seed + 6, 0.97, k, amp=1.5, borda=1)
    tampo = ret(-170, -221, 170, -197)
    lav(ctx, tampo, "#C99468", seed + 8, 0.98, k, amp=1.5, borda=1); contorno(ctx, tampo, 4.4, seed + 9)
    traco(ctx, [(-155, -209), (155, -209)], 2.2, seed + 10, 0.4, True)
    return {"corpo": (-172, -224, 172, 0)}


def desenha_caixote_aq(ctx, st, t, pal, seed):
    """Caixote de embarque (origem: chao, centro; 300 x 170). `carimbo` = pais (texto), `nome` = plaquinha."""
    k = _espalha(t, 0.0, 0.5); _sombra(ctx, 0, -2, 170, 18, 0.34)
    cx = ret(-145, -160, 145, 0)
    lav(ctx, cx, "#D2A671", seed + 1, 0.99, k, amp=1.4, borda=1)
    for y in (-108, -54):
        traco(ctx, [(-143, y), (143, y)], 3.4, seed + 3 - y, 0.7, False)
    for x in (-132, 132):
        r = ret(x - 13, -160, x + 13, 0)
        lav(ctx, r, "#B4844F", seed + 7 + x, 0.97, k, amp=1, borda=1); contorno(ctx, r, 3.2, seed + 9 + x)
        for y in (-140, -20):
            _elipse(ctx, x, y, 4.5, 4.5, "#4A3A2A", 1)
    contorno(ctx, cx, 5, seed + 11)
    _texto(ctx, str(st.get("carimbo", "MEXICO")), 0, -98, 52, "#B8322C", 0.95)
    placa = ret(-112, -74, 112, -22)
    lav(ctx, placa, "#FFF6E0", seed + 13, 0.99, k, amp=1, borda=1, grao=False); contorno(ctx, placa, 3.4, seed + 14)
    _texto(ctx, str(st.get("nome", "JOEL POINSETT")), 0, -38, 28, "#2B2B3A", 1)
    return {"corpo": (-150, -164, 150, 0)}


def desenha_regua_aq(ctx, st, t, pal, seed):
    """Regua de 10 pes (origem: chao; 995 de altura nativa = 3,05 m). `desenha` 0..1 sobe de baixo para cima."""
    d = _c01(st.get("desenha", 1.0)); h = 995 * d
    if h < 4:
        return {"corpo": (-30, -4, 30, 0)}
    lav(ctx, ret(-24, -h, 24, 0), "#F7D56A", seed + 1, 0.97, 1.0, amp=1.2, borda=1, grao=False); contorno(ctx, ret(-24, -h, 24, 0), 4.4, seed + 2)
    ctx.set_source_rgba(*NANQ, 0.95); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(1, 21):
        y = -99.5 * i / 2.0
        if -y > h:
            break
        ctx.set_line_width(5 if i % 2 == 0 else 3); ctx.move_to(-24, y); ctx.line_to(2 if i % 2 == 0 else -9, y); ctx.stroke()
    if d > 0.98:
        placa = ret(-62, -1058, 62, -1002)
        lav(ctx, placa, "#FFF6E0", seed + 5, 0.99, 1.0, amp=1, borda=1, grao=False); contorno(ctx, placa, 4, seed + 6)
        _texto(ctx, str(st.get("rotulo", "10 FT")), 0, -1017, 38, "#2B2B3A", 1)
    return {"corpo": (-62, -1060, 62, 0)}


def desenha_folhinha_aq(ctx, st, t, pal, seed):
    """Folhinha (origem: centro; 180 x 220). `mes`, `vira` 0..1 (a folha 11 sobe e sai, aparece o 12 com respingo vermelho)."""
    k = _espalha(t, 0.0, 0.5); v = _c01(st.get("vira", 0.0))

    def pagina(dia, cor):
        lav(ctx, ret(-90, -110, 90, 110), "#FFFDF6", seed + 1, 0.99, k, borda=1, amp=1.4, grao=False)
        lav(ctx, ret(-90, -110, 90, -56), "#D95A4F", seed + 2, 0.97, k, borda=1, amp=1.4, grao=False)
        contorno(ctx, ret(-90, -110, 90, 110), 4.6, seed + 3)
        _texto(ctx, str(st.get("mes", "DEC")), 0, -69, 40, "#FFFFFF")
        _texto(ctx, dia, 0, 66, 118, cor)

    if v >= 0.5:
        r = min(1.0, (v - 0.5) * 2)
        mancha(ctx, 0, 10, 128 * r, 128 * r, "#E0524A", seed + 20, 0.5, 1.0, grao=False)
        pagina("12", "#B0221F")
        for i, (x, y, s) in enumerate(((-118, -40, 13), (112, -76, 10), (124, 52, 15), (-104, 92, 9), (38, 132, 11), (-40, -136, 8))):
            _elipse(ctx, x * r, y * r, s, s, "#C8322A", 0.9)
    else:
        pagina("12" if v > 0.02 else "11", "#2B2B3A")
        e = max(0.0, 1.0 - v * 2)
        ctx.save(); ctx.translate(0, -56); ctx.scale(1, max(0.02, e)); ctx.translate(0, 56)
        if e > 0.04:
            pagina("11", "#2B2B3A")
        ctx.restore()
    for x in (-50, 50):
        _elipse(ctx, x, -110, 8, 8, "#6B6A86", 1)
    return {"corpo": (-90, -118, 90, 110)}


def desenha_neve_aq(ctx, st, t, pal, seed):
    """Neve caindo na janela do apto (origem: centro da janela; 440 x 530)."""
    ctx.save(); ctx.rectangle(-218, -263, 436, 526); ctx.clip()
    for i in range(46):
        sp = 48 + (i % 3) * 28
        x = -210 + (i * 97 + 31) % 420 + math.sin(t * 1.3 + i) * 12
        y = -265 + (t * sp + i * 61) % 530
        ctx.arc(x, y, 3.2 + (i % 3) * 1.6, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    ctx.restore()
    return {"corpo": (-218, -263, 218, 263)}


def desenha_pernas_chao_aq(ctx, st, t, pal, seed):
    """Pernas de quem caiu SENTADO no chao, abertas em V para a frente (origem: o quadril, centro). Calca + meia."""
    calca, meia = st.get("calca", "#EFE3CC"), st.get("meia", "#C8362E")
    _sombra(ctx, 0, 74, 220, 26, 0.3)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for s in (-1, 1):
        for cor, lw in ((hexc("#1E2A4A"), 74), (hexc(calca), 63)):
            ctx.set_source_rgba(*cor, 1); ctx.set_line_width(lw)
            ctx.move_to(s * 34, 4); ctx.curve_to(s * 80, 6, s * 130, 34, s * 178, 62); ctx.stroke()
        pe = [(s * 172, 30), (s * 214, 26), (s * 238, 50), (s * 232, 86), (s * 200, 96), (s * 170, 82)]
        lav(ctx, pe, meia, seed + 3 + s, 0.99, 1.0, amp=1, borda=1, grao=False); contorno(ctx, pe, 4.6, seed + 5 + s)
    quadril = [(-72, -22), (72, -22), (78, 20), (40, 36), (0, 24), (-40, 36), (-78, 20)]
    lav(ctx, quadril, calca, seed + 9, 0.99, 1.0, amp=1, borda=1, grao=False)
    traco(ctx, [(-76, 18), (-40, 35), (0, 20), (40, 35), (76, 18)], 4, seed + 10, 0.8, False)
    return {"corpo": (-240, -26, 240, 98)}


OBJETOS = {k[8:]: LA._opaco(v) for k, v in list(globals().items()) if k.startswith("desenha_")}
OBJETOS["neve_aq"] = desenha_neve_aq
BASE_SOMBRA = {k: (0, 0) for k in OBJETOS}
