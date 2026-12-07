"""Lugares e objetos de AQUARELA para o C de 08/12 (olho de rena): o curral de renas no Artico noruegues em 3 climas (curral_inverno = crepusculo azul,
curral_verao = sol da meia-noite dourado, curral_noite = noite fechada) e o corte do olho (olho_corte = noite azul com faixa de neve). Escolha: a PRIMEIRA palavra de
cena["lugar"] antes dos ":". Mancha de agua (LA.lav / A.mancha) + nanquim solto, igual ao resto do estilo. Coordenadas de MUNDO 1080x1920.
Curral: horizonte ~y 1040, cerca y 1010-1200, chao de neve/grama de 1040 a 1910; pes dos personagens ~y 1480. Objetos: origem na BASE (BASE_SOMBRA), salvo os de luz/parede (centro)."""
import math, random
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc, mix, escurece, clareia
from estilo import path_suave
import estilos.aquarela as A
from estilos.aquarela import mancha, nanquim, _espalha
from estilos import aquarela_lugares as LA
from estilos.aquarela_lugares import lav, ret, traco, contorno, respingos, _elipse, _sombra, _c

LUGARES = ("curral_inverno", "curral_verao", "curral_noite", "olho_corte")
CLIMA = {   # ceu1, ceu2, colina, chao, chao2, sombra
    "inverno": dict(c1="#8DA6D8", c2="#D7C9E4", col="#EEF3FA", ch="#E9EFF8", ch2="#B9C8E6"),
    "noite":   dict(c1="#1F2A63", c2="#4B5A9E", col="#7E8FC4", ch="#A9B7E0", ch2="#6F80BC"),
    "verao":   dict(c1="#F6C96A", c2="#FBE6B0", col="#9CCB8C", ch="#A9D49B", ch2="#7FB77A"),
}


def _neve(ctx, t, n=34, vel=70):
    for i in range(n):
        k = 1 + i % 3
        x = ((i * 97 + 31 * math.sin(t * 0.8 + i)) % 1100) - 10
        y = (i * 131 + t * vel * k * 0.6) % 1900
        ctx.arc(x, y, 2.5 + k, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()


def _betula(ctx, x, base, h, verao, seed, k):
    lav(ctx, [(x - 16, base), (x - 12, base - h), (x + 12, base - h), (x + 16, base)], "#F1EEE6", seed, 0.9, k, amp=2, borda=0.9)
    for j in range(7):                                                      # marcas pretas da casca
        y = base - 40 - j * h / 7.5
        traco(ctx, [(x - 12 + (j % 2) * 8, y), (x + 2 + (j % 3) * 4, y + 3)], 5, seed + 10 + j, 0.85, False)
    traco(ctx, [(x, base - h * 0.7), (x - 70, base - h * 0.92)], 6, seed + 30, 0.8, False)
    traco(ctx, [(x, base - h * 0.55), (x + 80, base - h * 0.85)], 6, seed + 31, 0.8, False)
    traco(ctx, [(x, base - h), (x - 24, base - h - 70)], 5, seed + 32, 0.8, False)
    if verao:
        for dx, dy, r in ((-80, -h * 0.95, 60), (86, -h * 0.9, 66), (0, -h - 60, 74), (-30, -h * 0.78, 52)):
            mancha(ctx, x + dx, base + dy, r, r * 0.8, "#7FB77A", seed + int(abs(dx)), 0.65, k)
    else:
        for dx, dy in ((-70, -h * 0.92), (80, -h * 0.85)):                   # neve nos galhos
            mancha(ctx, x + dx, base + dy, 34, 9, "#FFFFFF", seed + int(abs(dx)), 0.85, k, grao=False)


def _cerca(ctx, k, verao, seed=900):
    for x in range(-20, 1100, 175):
        lav(ctx, ret(x, 1010, x + 26, 1200), "#B58A5E", seed + x, 0.9, k, amp=2, borda=0.9)
        if not verao:
            mancha(ctx, x + 13, 1010, 30, 12, "#FFFFFF", seed + x + 1, 0.9, k, grao=False)
    for y in (1060, 1130):
        lav(ctx, ret(-20, y, 1100, y + 22), "#C79B6B", seed + y, 0.9, k, amp=2, borda=0.9)
        traco(ctx, [(-10, y + 4), (500, y + 7), (1090, y + 4)], 3, seed + y + 5, 0.5, True)
        if not verao:
            mancha(ctx, 540, y - 2, 540, 9, "#FFFFFF", seed + y + 2, 0.75, k, grao=False)
    if verao:
        for i in range(14):
            x = 40 + i * 78; yy = 1205
            traco(ctx, [(x, yy), (x - 4, yy - 20)], 3, seed + 40 + i, 0.8, False)
            ctx.arc(x - 4, yy - 24, 7, 0, math.tau); ctx.set_source_rgba(*hexc(["#F2A7B8", "#F6E27A", "#FFFFFF"][i % 3]), 0.95); ctx.fill()


def curral(ctx, t, cena, clima):
    cl = CLIMA[clima]; k = _espalha(t, 0.0, 1.2); verao = clima == "verao"
    A._papel(ctx)
    lav(ctx, [(30, 40), (1050, 34), (1052, 1060), (26, 1066)], cl["c1"], 1101, 0.82, k, amp=9, grad=0.3)
    mancha(ctx, 520, 900, 520, 190, cl["c2"], 1102, 0.55, k)
    if verao:
        mancha(ctx, 800, 900, 230, 230, "#FBD25A", 1103, 0.55, k)          # halo do sol da meia-noite
        mancha(ctx, 800, 900, 120, 120, "#F7B83A", 1104, 0.85, k, grao=False)
        mancha(ctx, 220, 560, 180, 50, "#FFFFFF", 1105, 0.5, k, grao=False)
    elif clima == "inverno":
        mancha(ctx, 260, 420, 220, 60, "#B5A6D6", 1106, 0.45, k); mancha(ctx, 800, 640, 240, 60, "#F0C9C0", 1107, 0.4, k)
    else:
        for i in range(22):
            x = (i * 227 + 70) % 1000 + 40; y = (i * 131) % 700 + 100
            nanquim(ctx, [(x - 9, y), (x + 9, y)], 3, i, 0.7, False); nanquim(ctx, [(x, y - 9), (x, y + 9)], 3, i + 50, 0.7, False)
        mancha(ctx, 820, 300, 70, 70, "#F7EAB0", 1108, 0.7, k, grao=False)
    # colinas ao fundo
    mancha(ctx, 250, 1030, 360, 100, cl["col"], 1110, 0.7, k); mancha(ctx, 820, 1040, 330, 90, mix(_c(cl["col"]), (1, 1, 1), 0.12), 1111, 0.7, k)
    nanquim(ctx, [(-20, 1030), (200, 960), (420, 990), (600, 1040)], 4, 1112, 0.7); nanquim(ctx, [(560, 1040), (780, 970), (1000, 990), (1100, 1030)], 4, 1113, 0.7)
    for i, (x, h) in enumerate(((120, 520), (960, 600), (60, 420), (1030, 460))):
        _betula(ctx, x, 1180, h, verao, 1120 + i * 40, k)
    _cerca(ctx, k, verao)
    # chao
    lav(ctx, [(28, 1196), (1052, 1196), (1056, 1908), (24, 1912)], cl["ch"], 1150, 0.85, k, amp=8, grad=0.2)
    mancha(ctx, 300, 1520, 330, 70, cl["ch2"], 1151, 0.4, k); mancha(ctx, 800, 1600, 300, 60, cl["ch2"], 1152, 0.4, k)
    mancha(ctx, 540, 1840, 520, 60, cl["ch2"], 1153, 0.35, k)
    traco(ctx, [(26, 1198), (500, 1194), (1054, 1198)], 4.5, 1154, 0.8)
    if verao:
        for i in range(30):
            x = (i * 71) % 1000 + 40; y = 1250 + (i * 53) % 640
            traco(ctx, [(x, y), (x - 4, y - 18)], 3, 1160 + i, 0.55, False); traco(ctx, [(x, y), (x + 5, y - 15)], 3, 1190 + i, 0.55, False)
    else:
        for i in range(10):
            x = (i * 109 + 50) % 1000 + 30; y = 1260 + (i * 71) % 600
            mancha(ctx, x, y, 38, 7, "#FFFFFF", 1200 + i, 0.7, k, grao=False)
        _neve(ctx, t)
    respingos(ctx, 1230, 14, (40, 60, 1040, 1000), [cl["c2"], "#9CCBE8", "#F2A7B8"])
    if clima == "noite":
        g = cairo.RadialGradient(540, 1300, 80, 540, 1300, 900); g.add_color_stop_rgba(0, 0, 0, 0.15, 0); g.add_color_stop_rgba(1, 0.02, 0.03, 0.18, 0.42)
        ctx.set_source(g); ctx.rectangle(0, 0, W, 1920); ctx.fill()


def olho_corte(ctx, t, cena):
    k = _espalha(t, 0.0, 1.0)
    A._papel(ctx)
    lav(ctx, [(30, 40), (1050, 34), (1052, 1700), (26, 1706)], "#2A3470", 1301, 0.86, k, amp=9, grad=0.3)
    mancha(ctx, 540, 700, 480, 420, "#4B5BA8", 1302, 0.5, k); mancha(ctx, 300, 1200, 300, 200, "#3A4A94", 1303, 0.45, k)
    for i in range(18):
        x = (i * 227 + 70) % 1000 + 40; y = (i * 131) % 900 + 90
        nanquim(ctx, [(x - 9, y), (x + 9, y)], 3, i, 0.6, False); nanquim(ctx, [(x, y - 9), (x, y + 9)], 3, i + 50, 0.6, False)
    _neve(ctx, t, 22, 50)


def frente(ctx, t, cena):
    tg = tipo((cena or {}).get("lugar"))
    if not tg:
        return False
    k = _espalha(t, 0.3, 1.0)
    if tg == "curral_verao":
        mancha(ctx, 150, 1885, 280, 60, "#7FB77A", 1400, 0.55, k, grao=False); mancha(ctx, 920, 1890, 260, 55, "#7FB77A", 1401, 0.55, k, grao=False)
    else:
        mancha(ctx, 150, 1885, 280, 60, "#C9D6F0", 1402, 0.6, k, grao=False); mancha(ctx, 920, 1890, 260, 55, "#C9D6F0", 1403, 0.6, k, grao=False)
    respingos(ctx, 1404, 6, (20, 1800, 1060, 1900), ["#9CCBE8", "#B9A3C9"])
    return True


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else None


FUNDOS = {"curral_inverno": lambda ctx, t, c: curral(ctx, t, c, "inverno"), "curral_verao": lambda ctx, t, c: curral(ctx, t, c, "verao"),
          "curral_noite": lambda ctx, t, c: curral(ctx, t, c, "noite"), "olho_corte": olho_corte}


# ====================================================================== OBJETOS
def desenha_monte_neve(ctx, st, t, pal, seed):
    """Monte de neve baixo (largura ~300, altura nativa 120): a Pipo espia por tras. Origem na base."""
    k = _espalha(t, 0.0, 0.6)
    pts = [(-150, 0), (-130, -50), (-80, -100), (0, -120), (80, -104), (130, -56), (156, 0)]
    lav(ctx, pts, "#F4F7FD", seed + 1, 0.95, k, amp=3, borda=0.9)
    mancha(ctx, 30, -26, 110, 22, "#B9C8E6", seed + 2, 0.5, k, grao=False)
    nanquim(ctx, pts + [(-150, 0)], 4.2, seed + 3, 0.75)
    return {"corpo": (-155, -125, 160, 0)}


def desenha_poca_congelada(ctx, st, t, pal, seed):
    """Poca congelada no chao (espelho): elipse de gelo azul-claro com brilho; reflexo da Pipo e um elemento a parte. Largura ~360, altura nativa 50."""
    k = _espalha(t, 0.0, 0.6)
    ctx.save(); ctx.translate(0, -22)
    mancha(ctx, 0, 0, 180, 30, "#B7D5F0", seed + 1, 0.9, k, grao=False)
    mancha(ctx, -40, -6, 90, 12, "#EAF6FF", seed + 2, 0.9, k, grao=False)
    nanquim(ctx, [(-120, 6), (-40, -2), (30, 10), (90, 0)], 3, seed + 3, 0.5)
    nanquim(ctx, [(-30, -10), (10, 0), (40, 12)], 2.6, seed + 4, 0.5)
    ctx.restore()
    return {"corpo": (-185, -52, 185, 0)}


def desenha_liquen(ctx, st, t, pal, seed):
    """Tufo de liquen claro saindo da neve. Altura nativa 70."""
    k = _espalha(t, 0.0, 0.6)
    for dx, h in ((-22, 44), (0, 62), (22, 40)):
        mancha(ctx, dx, -h * 0.6, 20, h * 0.55, "#C9D9B0", seed + dx, 0.85, k, grao=False)
    nanquim(ctx, [(-30, -8), (-12, -50), (0, -64)], 3, seed + 1, 0.7, False); nanquim(ctx, [(30, -8), (14, -44), (4, -60)], 3, seed + 2, 0.7, False)
    return {"corpo": (-40, -70, 40, 0)}


def desenha_feixe_lanterna(ctx, st, t, pal, seed):
    """Feixe de luz amarela (flutua: e luz). Origem = a lanterna; `dx`, `dy` = ponta do feixe em px de mundo (largura final `larg`); `forca` 0 a 1."""
    f = max(0.0, min(1.0, float(st.get("forca", 1.0)))); dx = float(st.get("dx", 300)); dy = float(st.get("dy", 40)); lg = float(st.get("larg", 90))
    if st.get("lampada", True):                                           # a lanterna na testa/gorro (acesa: amarela; apagada: cinza escuro)
        _elipse(ctx, 0, 0, 17, 13, "#3A3F44", 1.0)
        _elipse(ctx, 3, 0, 10, 8, "#FFF4B0" if f > 0.01 else "#5A6064", 1.0)
    if f <= 0.01 or math.hypot(dx, dy) < 1:
        return {"corpo": (-20, -16, 20, 16)}
    L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    fl = 0.9 + 0.1 * math.sin(t * 9 + seed)
    pts = [(0, 0), (dx + nx * lg, dy + ny * lg), (dx - nx * lg, dy - ny * lg)]
    g = cairo.LinearGradient(0, 0, dx, dy); g.add_color_stop_rgba(0, 1, 0.93, 0.55, 0.85 * f * fl); g.add_color_stop_rgba(1, 1, 0.93, 0.55, 0.22 * f)
    path_suave(ctx, pts, True); ctx.set_source(g); ctx.fill()
    mancha(ctx, dx, dy, lg * 0.9, lg * 0.9, "#FFE27A", seed + 1, 0.35 * f, 1.0, grao=False)
    return {"corpo": (min(0, dx) - lg, min(0, dy) - lg, max(0, dx) + lg, max(0, dy) + lg)}


def desenha_onda_aquarela(ctx, st, t, pal, seed):
    """Mancha de aquarela AZUL translucida que atravessa a tela (centro na origem; ~3200 px de largura): o movimento e do motor (move)."""
    a = float(st.get("alfa", 0.5))
    pts = [(-1400, -1000), (1300, -1000), (1500, -300), (1380, 300), (1500, 1000), (-1400, 1000)]
    path_suave(ctx, pts, True); ctx.set_source_rgba(*hexc("#2D4FA3"), a * 0.9); ctx.fill()
    mancha(ctx, 900, 0, 520, 900, "#1F3E92", seed + 1, a * 0.9, 1.0)
    mancha(ctx, 1280, -200, 220, 700, "#5B7FD0", seed + 2, a * 0.7, 1.0, grao=False)
    return {"corpo": (-1400, -1000, 1500, 1000)}


def desenha_faixa_neve(ctx, st, t, pal, seed):
    """Faixa de neve no pe da tela (chao da Pipo no corte do olho), 1300 px de largura, altura nativa 220."""
    k = _espalha(t, 0.0, 0.6)
    pts = [(-650, 0), (-650, -150), (-400, -190), (-100, -170), (200, -200), (520, -176), (650, -160), (650, 0)]
    lav(ctx, pts, "#E4EBF8", seed + 1, 0.95, k, amp=3, borda=0.9)
    mancha(ctx, -200, -90, 300, 30, "#B9C8E6", seed + 2, 0.5, k, grao=False); mancha(ctx, 300, -70, 260, 26, "#B9C8E6", seed + 3, 0.5, k, grao=False)
    nanquim(ctx, pts[1:-1], 4.2, seed + 4, 0.75)
    return {"corpo": (-650, -205, 650, 0)}


def _olho_corte_geo():
    return dict(cx=0, cy=-330, R=280)


def desenha_olho_gigante(ctx, st, t, pal, seed):
    """Olho de rena em CORTE (de lado; a frente do olho para a esquerda): globo, camara com gel azulado, iris com a abertura da PUPILA (`abre` 0 a 1) e cristalino.
    O espelho dourado/azul do fundo e o elemento `espelho_tapetum` por cima. Origem: base (embaixo do globo); altura nativa ~620 (do topo do globo ao chao)."""
    k = _espalha(t, 0.0, 0.8); ab = max(0.0, min(1.0, float(st.get("abre", 0.5))))
    cx, cy, R = 0, -330, 280
    _sombra(ctx, 0, -4, 300, 30, 0.3)
    glob = [(cx + R * math.cos(a), cy + R * math.sin(a)) for a in [i * math.tau / 18 for i in range(18)]]
    lav(ctx, glob, "#F2ECE0", seed + 1, 0.95, k, amp=3, borda=1.0)
    # camara da frente (gel) e cornea
    mancha(ctx, cx - 70, cy, 190, 200, "#CFE3F2", seed + 2, 0.55, k, grao=False)
    cor = [(cx - 190, cy - 130), (cx - 300, cy - 70), (cx - 330, cy), (cx - 300, cy + 70), (cx - 190, cy + 130)]
    nanquim(ctx, cor, 5, seed + 3, 0.85, False)
    # iris: duas folhas (cima e baixo) que se afastam quando a pupila abre; cristalino atras
    gap = 26 + 150 * ab
    _elipse(ctx, cx - 60, cy, 56, 92, "#E9F2FA", 0.9)
    nanquim(ctx, [(cx - 60 + 56 * math.cos(a), cy + 92 * math.sin(a)) for a in [i * math.tau / 14 for i in range(15)]], 4, seed + 4, 0.7)
    for s in (-1, 1):
        y0 = cy + s * gap
        lav(ctx, [(cx - 140, y0), (cx - 110, y0 + s * 90), (cx - 128, y0 + s * 170), (cx - 160, y0 + s * 170), (cx - 170, y0 + s * 60)], "#8A5A30", seed + 5 + s, 0.9, k, amp=2, borda=0.95)
    traco(ctx, [(cx - 140, cy - gap), (cx - 140, cy + gap)], 3, seed + 8, 0.0, False)
    # globo (contorno por cima)
    nanquim(ctx, glob + [glob[0]], 6, seed + 9, 0.95, False)
    return {"corpo": (cx - R - 40, cy - R - 10, cx + R + 10, 0)}


def desenha_espelho_tapetum(ctx, st, t, pal, seed):
    """O 'espelho' do fundo do olho (tapetum): faixa curva atras do globo (lado direito) de fibras. `aperta` 0 a 1: fibras ESPACADAS e DOURADAS (0) -> APERTADAS e AZUIS (1).
    Origem: a mesma do olho_gigante (base embaixo do globo)."""
    a = max(0.0, min(1.0, float(st.get("aperta", 0.0))))
    cx, cy, R = 0, -330, 280
    cor = mix(hexc("#E8B43A"), hexc("#3A7BD5"), a)
    n = int(9 + 15 * a)
    esp = 0.62 - 0.34 * a                                   # espessura da faixa em fracao de R (aperta quando a pressao sobe)
    r0 = R * (0.98 - 0.22 * esp)
    for i in range(n):
        ang = -0.95 + 1.9 * (i + 0.5) / n
        x0, y0 = cx + (R * 0.97) * math.cos(ang), cy + (R * 0.97) * math.sin(ang)
        x1, y1 = cx + (R * (0.97 - 0.34 * esp)) * math.cos(ang), cy + (R * (0.97 - 0.34 * esp)) * math.sin(ang)
        ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(x0, y0); ctx.line_to(x1, y1)
        ctx.set_source_rgba(*cor, 0.95); ctx.set_line_width(11 - 5 * a); ctx.stroke(); ctx.restore()
    arc_ext = [(cx + R * 0.97 * math.cos(-0.95 + 1.9 * i / 12), cy + R * 0.97 * math.sin(-0.95 + 1.9 * i / 12)) for i in range(13)]
    arc_int = [(cx + R * (0.97 - 0.34 * esp) * math.cos(-0.95 + 1.9 * i / 12), cy + R * (0.97 - 0.34 * esp) * math.sin(-0.95 + 1.9 * i / 12)) for i in range(13)]
    nanquim(ctx, arc_ext, 4, seed + 1, 0.8, False); nanquim(ctx, arc_int, 3, seed + 2, 0.6, False)
    g = cairo.RadialGradient(cx + R * 0.7, cy, 10, cx + R * 0.7, cy, 160); g.add_color_stop_rgba(0, *cor, 0.35); g.add_color_stop_rgba(1, *cor, 0)
    ctx.set_source(g); ctx.arc(cx + R * 0.7, cy, 160, 0, math.tau); ctx.fill()
    return {"corpo": (cx - R, cy - R, cx + R, 0)}


def desenha_setas_pressao(ctx, st, t, pal, seed):
    """4 setas de aquarela empurrando para dentro do globo, pulsando (centro no meio do olho; raio ~360). Origem: centro."""
    pul = 0.5 + 0.5 * math.sin(t * 7)
    for i, ang in enumerate((-2.35, -0.8, 0.8, 2.35)):
        d0, d1 = 400 - 26 * pul, 310 - 26 * pul
        x0, y0 = math.cos(ang) * d0, math.sin(ang) * d0; x1, y1 = math.cos(ang) * d1, math.sin(ang) * d1
        ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgba(*hexc("#D9564A"), 0.9); ctx.set_line_width(22); ctx.stroke()
        for s in (-1, 1):
            a2 = ang + math.pi + s * 0.5
            ctx.move_to(x1, y1); ctx.line_to(x1 + math.cos(a2) * 46, y1 + math.sin(a2) * 46); ctx.stroke()
        ctx.restore()
    return {"corpo": (-420, -420, 420, 420)}


def desenha_luas(ctx, st, t, pal, seed):
    """3 luas crescentes em fila (meses de escuro). Origem: centro da lua do meio; largura total ~520."""
    for i, x in enumerate((-190, 0, 190)):
        mancha(ctx, x, 0, 54, 54, "#F7EAB0", seed + i, 0.95, 1.0, grao=False)
        mancha(ctx, x + 26, -6, 48, 50, "#2A3470", seed + 10 + i, 1.0, 1.0, grao=False)
    return {"corpo": (-250, -60, 250, 60)}


OBJETOS = {k[8:]: LA._opaco(v) for k, v in list(globals().items()) if k.startswith("desenha_")}
for _n in ("feixe_lanterna", "onda_aquarela", "setas_pressao", "luas", "espelho_tapetum"):     # luz/efeito: transparentes (nada de papel opaco por tras)
    OBJETOS[_n] = globals()["desenha_" + _n]
BASE_SOMBRA = {"monte_neve": (0, 150), "poca_congelada": (0, 180), "liquen": (0, 40), "feixe_lanterna": (0, 0), "onda_aquarela": (0, 0), "faixa_neve": (0, 0),
               "olho_gigante": (0, 0), "espelho_tapetum": (0, 0), "setas_pressao": (0, 0), "luas": (0, 0)}
