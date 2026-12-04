"""Ceia de dezembro do pilar M (2026-12-03_M, uva-passa no arroz): travessa, prato com montinho, pisca-pisca, ventilador de mesa, folhinha,
balão com Roma (verão/inverno/mesa), uva-passa e os objetos de MÃO do humano (mao_d/mao_e + item_d/item_e no humano2)."""
import math
import cairo
from estilo import INK, BRANCO, AMARELO, VERMELHO, hexc, mix, escurece, forma, traco, texto, pts_elipse, pts_ret, clamp

PASSA, UVA, ARROZ, MADEIRA = hexc("#5A2430"), hexc("#7B3FA0"), hexc("#FFF6DC"), hexc("#C98A4B")


def _el(ctx, x, y, rx, ry, cor, lw=4, seed=1, amp=0.4, n=16):
    forma(ctx, pts_elipse(x, y, rx, ry, n), cor, sombra=False, lw=lw, seed=seed, amp=amp)


def passa(ctx, x, y, r=14, ang=0.0, seed=1):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    _el(ctx, 0, 0, r, r * 0.72, PASSA, 3.5, seed, r * 0.09, 12)
    traco(ctx, [(-r * 0.5, 0), (-r * 0.1, -r * 0.2), (r * 0.3, r * 0.15)], lw=2.5, cor=hexc("#2E0F18"), seed=seed + 1, amp=0.4)
    ctx.arc(-r * 0.35, -r * 0.3, r * 0.16, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.8, 0.8, 0.8); ctx.fill()
    ctx.restore()


def cacho(ctx, x, y, s=1.0, murcho=0.0, seed=1):
    """Cacho de uva (cabo em x,y); `murcho` 0 a 1 vira passa."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    traco(ctx, [(0, -22), (4, 6)], lw=8, cor=hexc("#6A4A25"), seed=seed)
    forma(ctx, [(4, -8), (30, -28), (48, -6), (22, 6)], hexc("#4C9A3A"), sombra=False, lw=4, seed=seed + 1, amp=0.4)
    cor = mix(UVA, PASSA, murcho)
    k = 0
    for j, n in enumerate((4, 3, 2, 1)):
        for i in range(n):
            k += 1
            gx, gy = (i - (n - 1) / 2) * 28, 14 + j * 25
            r = 17 * (1 - 0.22 * murcho)
            _el(ctx, gx, gy, r, r * (1 - 0.12 * murcho), cor, 4, seed + k, 0.4 + murcho * 1.6, 12)
            ctx.arc(gx - 5, gy - 5, 3.5, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - 0.6 * murcho)); ctx.fill()
    ctx.restore()


def _brilhos(ctx, t, pts):
    for k, (x, y) in enumerate(pts):
        r = 15 * (0.5 + 0.5 * math.sin(t * 6 + k * 2))
        ctx.move_to(x, y - r)
        for a, b in ((r, 0), (0, r), (-r, 0), (0, -r)):
            ctx.curve_to(x, y, x, y, x + a, y + b)
        ctx.set_source_rgba(1, 0.95, 0.6, 0.95); ctx.fill()


def desenha_travessa(ctx, st, t, pal, seed):
    """Travessa oval com arroz e uvas-passas. `chuva` 0/1: passas caindo; `brilho_f` 0/1. Base em y +60."""
    forma(ctx, [(-140, 0), (140, 0), (108, 52), (-108, 52)], hexc("#3E7CC9"), sombra=False, lw=6, seed=seed, sombreado=0.12)
    forma(ctx, [(-128, 4), (-104, -34), (-50, -58), (20, -64), (84, -46), (128, 4)], ARROZ, sombra=False, lw=5, seed=seed + 1, amp=1.2, sombreado=0.08)
    for k in range(34):
        x, y = -100 + (k * 47) % 200, -8 - (k * 23) % 36
        traco(ctx, [(x, y), (x + 8, y - 3)], lw=4, cor=hexc("#D9CBA6"), seed=seed + k, amp=0)
    for k, (x, y) in enumerate(((-82, -12), (-46, -36), (-8, -18), (26, -46), (58, -20), (92, -10), (-20, -50), (6, -4), (-62, -2), (46, -2))):
        passa(ctx, x, y, 13, k * 0.9, seed + 50 + k)
    traco(ctx, [(-142, 0), (142, 0)], lw=12, cor=INK, seed=seed + 2)
    traco(ctx, [(-138, 0), (138, 0)], lw=5, cor=hexc("#8FC0F5"), seed=seed + 2)
    if st.get("chuva", 0) > 0.5:
        for k in range(12):
            f = (t * 1.7 + k / 12.0) % 1.0
            passa(ctx, -75 + (k * 41) % 95, -190 + 150 * f * f + 10, 13, f * 5 + k, seed + 80 + k)
    if st.get("brilho_f", 0) > 0.5:
        _brilhos(ctx, t, ((-120, -60), (118, -50), (10, -105), (-60, -92)))
    return {"corpo": (-146, -66, 146, 56)}


def desenha_prato_monte(ctx, st, t, pal, seed):
    """Prato branco com arroz de um lado e o montinho de passas catadas no canto (`n` 0 a 9). Base em y +22."""
    _el(ctx, 0, 4, 92, 24, BRANCO, 5, seed, 0.5, 24)
    _el(ctx, 0, 1, 66, 14, hexc("#E8EEF8"), 3, seed + 1, 0.3, 24)
    forma(ctx, [(-8, 6), (8, -14), (34, -22), (58, -10), (66, 6)], ARROZ, sombra=False, lw=4, seed=seed + 2)
    pos = ((-62, 4), (-43, 6), (-24, 5), (-53, -9), (-33, -9), (-43, -22), (-70, -6), (-18, -8), (-30, -23))
    for k in range(int(round(clamp(st.get("n", 0), 0, 9)))):
        passa(ctx, pos[k][0], pos[k][1], 13, k, seed + 10 + k)
    return {"corpo": (-96, -34, 96, 30)}


def desenha_passa_solta(ctx, st, t, pal, seed):
    passa(ctx, 0, 0, 30, math.sin(t * 7) * 0.5, seed)
    if st.get("rastro", 0) > 0.5:
        _brilhos(ctx, t, ((-44, -20), (40, 24), (30, -34)))
    return {"corpo": (-32, -24, 32, 24)}


def desenha_pisca(ctx, st, t, pal, seed):
    """Fio de pisca-pisca pendurado na parede em 3 barrigas (~900 px)."""
    pts = [(-450 + k * 18, 34 * abs(math.sin(math.pi * k * 3 / 50.0))) for k in range(51)]
    traco(ctx, pts, lw=5, cor=hexc("#1F5A32"), seed=seed, amp=0)
    cores = ("#FF4D5E", "#FFD23F", "#4FE08A", "#4FB8FF")
    for i, k in enumerate(range(2, 50, 4)):
        x, y = pts[k]
        on = (int(t * 3) + i) % 2 == 0
        cor = hexc(cores[i % 4])
        if on:
            ctx.arc(x, y + 18, 28, 0, 2 * math.pi); ctx.set_source_rgba(*cor, 0.28); ctx.fill()
        _el(ctx, x, y + 18, 11, 16, cor if on else escurece(cor, 0.35), 3.5, seed + i, 0.2)
    return {"corpo": (-450, 0, 450, 70)}


def desenha_ventilador_mesa(ctx, st, t, pal, seed):
    """Ventilador de mesa ligado (hélice girando, grade redonda, fitinha voando). Base em y +120."""
    forma(ctx, pts_ret(-52, 92, 104, 28, 12), hexc("#2E9C8F"), sombra=False, lw=5, seed=seed)
    forma(ctx, pts_ret(-9, 40, 18, 60, 6), hexc("#2E9C8F"), sombra=False, lw=5, seed=seed + 1)
    _el(ctx, 0, -20, 84, 84, hexc("#DDF3F0"), 6, seed + 2, 0.4, 30)
    for k in range(3):
        ctx.save(); ctx.translate(0, -20); ctx.rotate(t * 17 + k * 2.094)
        _el(ctx, 0, -38, 24, 38, hexc("#35B8A8"), 3.5, seed + 3 + k, 0.2)
        ctx.restore()
    for r in (80, 56, 30):
        ctx.arc(0, -20, r, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(3); ctx.stroke()
    _el(ctx, 0, -20, 15, 15, hexc("#2E9C8F"), 4, seed + 7)
    for k, y in enumerate((-50, -14, 22)):   # vento + fitinha
        pts = [(-92 - i * 16, y + math.sin(t * 14 + i + k) * 7) for i in range(5)]
        traco(ctx, pts, lw=5, cor=VERMELHO if k == 1 else BRANCO, seed=seed + 8 + k, amp=0)
    return {"corpo": (-165, -106, 86, 120)}


def desenha_folhinha(ctx, st, t, pal, seed):
    """Folhinha de parede: DEZEMBRO, dia 24 grande, solzão de calor."""
    forma(ctx, pts_ret(-105, -105, 210, 220, 14), BRANCO, sombra=True, lw=6, seed=seed, sombra_off=(6, 8))
    forma(ctx, pts_ret(-105, -105, 210, 66, 14), hexc("#E8352A"), sombra=False, lw=6, seed=seed + 1)
    texto(ctx, "DEZEMBRO", 0, -71, 36, cor=BRANCO, contorno=None, sombra=False, max_w=190)
    texto(ctx, "24", -26, 36, 100, cor=INK, contorno=None, sombra=False)
    ctx.save(); ctx.translate(62, 62); ctx.rotate(t * 0.8)
    for k in range(8):
        a = k * math.pi / 4
        traco(ctx, [(math.cos(a) * 28, math.sin(a) * 28), (math.cos(a) * 40, math.sin(a) * 40)], lw=7, cor=hexc("#FF9F1C"), seed=seed + k, amp=0)
    _el(ctx, 0, 0, 23, 23, AMARELO, 4, seed + 9)
    ctx.restore()
    return {"corpo": (-110, -110, 110, 120)}


def _coluna(ctx, x, y0, y1, seed):
    forma(ctx, pts_ret(x - 24, y0, 48, y1 - y0, 6), hexc("#EFE6D2"), sombra=False, lw=5, seed=seed)
    for dx in (-8, 8):
        traco(ctx, [(x + dx, y0 + 20), (x + dx, y1 - 14)], lw=4, alpha=0.4, seed=seed + 1)
    for yy in (y0, y1 - 18):
        forma(ctx, pts_ret(x - 36, yy, 72, 20, 5), hexc("#DCCFB2"), sombra=False, lw=5, seed=seed + 2)


def _pote(ctx, x, y, s, seed):
    """Pote de barro cheio de passas (base em x,y)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    forma(ctx, [(-52, -128), (52, -128), (84, -78), (62, -6), (36, 0), (-36, 0), (-62, -6), (-84, -78)], hexc("#C96F3B"), sombra=False, lw=6, seed=seed, sombreado=0.14)
    for k, (px, py) in enumerate(((-36, -134), (-12, -142), (14, -136), (36, -132), (0, -156), (-22, -153), (24, -152))):
        passa(ctx, px, py, 17, k, seed + k)
    forma(ctx, pts_ret(-60, -134, 120, 18, 8), hexc("#E0894F"), sombra=False, lw=5, seed=seed + 20)
    traco(ctx, [(-72, -62), (-36, -50), (0, -62), (36, -50), (72, -62)], lw=6, cor=hexc("#7A3A1C"), seed=seed + 21)
    ctx.restore()


def desenha_balao_roma(ctx, st, t, pal, seed):
    """Balão de lembrança (940 x 700, contorno de nuvem) com UMA cena inteira: `fase` verao | inverno | mesa. `seca` 0 a 1: a uva vira passa."""
    fase = st.get("fase", "verao")
    n = 26
    borda = [(math.copysign(abs(math.cos(a)) ** 0.55, math.cos(a)) * 450, math.copysign(abs(math.sin(a)) ** 0.55, math.sin(a)) * 330) for a in [2 * math.pi * k / n for k in range(n)]]

    def nuvem():
        ctx.new_path(); ctx.move_to(*borda[0])
        for k in range(n):
            p0, p1 = borda[k], borda[(k + 1) % n]
            mx, my = (p0[0] + p1[0]) / 2 * 1.09, (p0[1] + p1[1]) / 2 * 1.09
            ctx.curve_to(mx, my, mx, my, *p1)
        ctx.close_path()

    for k, (bx, by, r) in enumerate(((60, 380, 30),)):
        _el(ctx, bx, by, r, r, BRANCO, 6, seed + k)
    nuvem(); ctx.set_source_rgb(*BRANCO); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.save(); nuvem(); ctx.clip()
    ceu = {"verao": "#9FDCFF", "inverno": "#46597F", "mesa": "#E8B98A"}[fase]
    ctx.rectangle(-480, -360, 960, 720); ctx.set_source_rgb(*hexc(ceu)); ctx.fill()
    chao = {"verao": "#D9A860", "inverno": "#8A6A55", "mesa": "#B5673F"}[fase]
    ctx.rectangle(-480, 190, 960, 180); ctx.set_source_rgb(*hexc(chao)); ctx.fill()
    traco(ctx, [(-470, 190), (470, 190)], lw=7, seed=seed + 3)
    _coluna(ctx, -350, -220, 200, seed + 4)
    if fase == "verao":
        ctx.save(); ctx.translate(270, -180)
        ctx.arc(0, 0, 105 + 8 * math.sin(t * 4), 0, 2 * math.pi); ctx.set_source_rgba(1, 0.85, 0.2, 0.35); ctx.fill()
        _el(ctx, 0, 0, 72, 72, AMARELO, 6, seed + 5, 0.5, 26)
        ctx.restore()
        for x in (-250, 170):   # varal de secagem
            forma(ctx, pts_ret(x - 10, -90, 20, 330, 6), MADEIRA, sombra=False, lw=5, seed=seed + 6 + x)
        traco(ctx, [(-262, -80), (182, -80)], lw=14, cor=hexc("#8A5A2B"), seed=seed + 7)
        for k, x in enumerate((-170, -40, 90)):
            cacho(ctx, x, -56, 1.35, clamp(st.get("seca", 0)), seed + 30 + k)
        for k in range(3):   # calor subindo
            x = 250 + k * 55
            traco(ctx, [(x + math.sin(t * 6 + i + k) * 9, 130 - i * 28) for i in range(5)], lw=6, cor=hexc("#FF8A2A"), seed=seed + 40 + k, amp=0)
    elif fase == "inverno":
        forma(ctx, pts_ret(30, -245, 320, 290, 18), hexc("#1C2A4C"), sombra=False, lw=10, seed=seed + 8)
        forma(ctx, [(40, 35), (110, -20), (190, 15), (270, -30), (340, 35)], hexc("#EAF4FF"), sombra=False, lw=4, seed=seed + 9)
        for k in range(30):
            x = 48 + (k * 67) % 284 + math.sin(t * 2 + k) * 8
            y = -235 + (k * 53 + t * 90) % 265
            ctx.arc(x, y, 5 + k % 3, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        traco(ctx, [(190, -240), (190, 40)], lw=9, seed=seed + 10); traco(ctx, [(35, -105), (345, -105)], lw=9, seed=seed + 11)
        forma(ctx, pts_ret(-300, 120, 600, 36, 8), MADEIRA, sombra=False, lw=6, seed=seed + 12)
        for x in (-270, 250):
            forma(ctx, pts_ret(x, 156, 26, 90, 4), MADEIRA, sombra=False, lw=5, seed=seed + 13 + x)
        _pote(ctx, -140, 122, 1.45, seed + 14)
        _pote(ctx, 110, 122, 1.0, seed + 15)
    else:   # mesa farta
        forma(ctx, [(-330, 40), (330, 40), (370, 100), (-370, 100)], hexc("#F6EBD7"), sombra=False, lw=6, seed=seed + 16)
        forma(ctx, pts_ret(-370, 100, 740, 150, 8), hexc("#B8323E"), sombra=False, lw=6, seed=seed + 17, sombreado=0.1)
        traco(ctx, [(-360, 130), (360, 130)], lw=9, cor=AMARELO, seed=seed + 18)
        _pote(ctx, 0, 70, 1.5, seed + 19)
        for k, x in enumerate((-240, 235)):
            _el(ctx, x, 56, 92, 22, hexc("#D99A3A"), 5, seed + 20 + k)
            cacho(ctx, x - 20, -52, 1.15, 0.0, seed + 22 + k)
            cacho(ctx, x + 40, -30, 0.9, 1.0, seed + 24 + k)
        for k, x in enumerate((-135, 140)):   # pães
            _el(ctx, x, 42, 56, 34, hexc("#E7A857"), 5, seed + 26 + k)
            traco(ctx, [(x - 22, 24), (x - 4, 44)], lw=5, seed=seed + 28)
        _brilhos(ctx, t, ((-190, -110), (180, -140), (60, -190), (-60, -200), (320, -60)))
    ctx.restore()
    return {"corpo": (-470, -350, 470, 350)}


def item(ctx, nome, x, y, st, t, pele, r, seed):
    """Objeto na MÃO do humano: desenhado na mão e os dedos redesenhados por cima do cabo (a mão fica visivelmente no objeto)."""
    ctx.save(); ctx.translate(x, y)
    if nome == "garfo":   # garfo em pé com uma uva-passa espetada
        traco(ctx, [(0, 30), (0, -48)], lw=17, seed=seed); traco(ctx, [(0, 30), (0, -48)], lw=8, cor=hexc("#D8DEE9"), seed=seed, amp=0)
        forma(ctx, [(-17, -78), (-17, -52), (0, -44), (17, -52), (17, -78), (10, -78), (9, -60), (4, -60), (3, -78), (-3, -78), (-4, -60), (-9, -60), (-10, -78)], hexc("#D8DEE9"), sombra=False, lw=4, seed=seed + 1, amp=0.2)
        passa(ctx, 0, -86, 19, 0.3, seed + 2)
    elif nome == "colher":   # colher de pau descendo na diagonal até a travessa
        traco(ctx, [(12, -22), (-52, 46)], lw=20, seed=seed); traco(ctx, [(12, -22), (-52, 46)], lw=11, cor=MADEIRA, seed=seed, amp=0)
        _el(ctx, -60, 54, 22, 17, MADEIRA, 5, seed + 1)
    elif nome == "tigela":   # tigela virando passas na travessa
        ctx.save(); ctx.translate(-30, -6); ctx.rotate(-0.75)
        for k in range(6):
            passa(ctx, -34 + k * 13, -14 - (k % 2) * 11, 13, k, seed + k)
        forma(ctx, [(-56, -8), (56, -8), (38, 36), (-38, 36)], hexc("#E5533D"), sombra=False, lw=5, seed=seed + 9, sombreado=0.12)
        traco(ctx, [(-58, -9), (58, -9)], lw=8, seed=seed + 10)
        ctx.restore()
    elif nome == "passa":
        passa(ctx, -4, -20, 19, 0.4, seed)
    elif nome == "caneca":   # caneca com café e vapor segurada pelo lado
        import escrivaninha
        ctx.save(); ctx.translate(-34, -14); ctx.scale(0.62, 0.62); escrivaninha.desenha_caneca(ctx, st, t, None, seed); ctx.restore()
    elif nome == "abanador":   # leque de palha abanando
        ctx.save(); ctx.rotate(math.sin(t * 11) * 0.28)
        traco(ctx, [(0, 24), (0, -40)], lw=18, seed=seed); traco(ctx, [(0, 24), (0, -40)], lw=9, cor=MADEIRA, seed=seed, amp=0)
        _el(ctx, 0, -86, 52, 52, hexc("#E9C46A"), 5, seed + 1, 0.6, 22)
        for k in range(-2, 3):
            traco(ctx, [(0, -40), (k * 22, -126 + abs(k) * 12)], lw=3, alpha=0.5, seed=seed + 2 + k)
        ctx.restore()
    # dedos por cima do cabo
    for k in range(3):
        _el(ctx, 3, -9 + k * 11, r * 0.62, 6.5, pele, 3.5, seed + 20 + k, 0.2, 12)
    ctx.restore()


DESENHOS_CEIA = {"travessa_arroz": desenha_travessa, "prato_monte": desenha_prato_monte, "passa_solta": desenha_passa_solta, "pisca_fio": desenha_pisca,
                 "ventilador_mesa": desenha_ventilador_mesa, "folhinha": desenha_folhinha, "balao_roma": desenha_balao_roma}
BASE_SOMBRA = {"travessa_arroz": (54, 150), "prato_monte": (24, 96), "ventilador_mesa": (120, 64)}
