"""Objetos do "por que seu gato não faz barulho" (2026-12-04_C, mito do Gleipnir) na cozinha à noite: forma + 2 tons + brilho, nunca bloco com palavra.
Origem no centro. geladeira_aberta usa o centro da geladeira do cenário `cozinha` (px de mundo 195, 905); clima_parede o centro da tela (540, 960).
  janela_noite (a cozinha chapada não tem janela), geladeira_aberta (porta de baixo aberta, luz acesa), clima_parede (`cor`, `a`: tinge a parede atrás de quem atua), sombra_lobo (silhueta própria; `u` 0..1 acende os olhos),
  ondinhas (som das patas que some; `u` 0..1), clang (explosão de som; `u`), onda_passos (a ondinha de som pescada, brilhando), colher, gaveta,
  fita_magica (`u` 0..1 comprimento, brilha), panelao (`brilho` 0..1, `splash` 0..1), raiz_pedra, barba_tufo, peixe_bafo."""
import math
import cairo
from estilo import INK, BRANCO, AMARELO, hexc, mix, escurece, clareia, forma, traco, pts_elipse, pts_ret, clamp

NAVY = hexc("#1E2A4A"); TEAL = hexc("#2A9D8F"); YEL = hexc("#F5C033"); CORAL = hexc("#F05D4E"); CREAM = hexc("#F4EBDC")
MAD = hexc("#9A5F34"); METAL = hexc("#C9D2E0"); METAL_E = hexc("#98A5BD")


def _el(ctx, x, y, rx, ry, cor, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*cor, a); ctx.fill()


def _poli(ctx, pts, cor, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*cor, a); ctx.fill()


def _linha(ctx, pts, cor, lw, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(lw)
    ctx.set_source_rgba(*cor, a); ctx.stroke()


def _estrela(ctx, x, y, r, a=1.0, cor=BRANCO):
    pts = [(x + math.cos(i * math.pi / 4) * (r if i % 2 == 0 else r * 0.28), y + math.sin(i * math.pi / 4) * (r if i % 2 == 0 else r * 0.28)) for i in range(8)]
    _poli(ctx, pts, cor, a)


def desenha_geladeira_aberta(ctx, st, t, pal, seed):
    luz = hexc("#FFF3C4")
    _poli(ctx, [(120, -235), (330, -330), (360, 525), (120, 525)], luz, 0.13)                # facho de luz saindo
    forma(ctx, pts_ret(-135, -238, 258, 750, 18), luz, sombra=False, lw=6, seed=seed)
    forma(ctx, pts_ret(-116, -218, 220, 710, 10), hexc("#FFE79A"), sombra=False, lw=0, seed=seed + 1)
    for k, y in enumerate((-70, 110, 290)):
        _linha(ctx, [(-116, y), (104, y)], METAL_E, 10)
    # leite, garrafa, queijo, pote, verdura
    forma(ctx, [(-92, -70), (-92, -160), (-68, -188), (-44, -160), (-44, -70)], BRANCO, sombra=False, lw=5, seed=seed + 2)
    _el(ctx, -68, -112, 14, 14, hexc("#4C8FD6"))
    forma(ctx, pts_ret(22, -150, 44, 80, 14), TEAL, sombra=False, lw=5, seed=seed + 3)
    forma(ctx, pts_ret(33, -180, 22, 34, 6), TEAL, sombra=False, lw=5, seed=seed + 4)
    forma(ctx, [(-90, 110), (-90, 58), (0, 80), (0, 110)], YEL, sombra=False, lw=5, seed=seed + 5)
    _el(ctx, -55, 88, 8, 8, hexc("#DDA21F")); _el(ctx, -28, 98, 6, 6, hexc("#DDA21F"))
    forma(ctx, pts_ret(30, 42, 56, 68, 12), CORAL, sombra=False, lw=5, seed=seed + 6)
    forma(ctx, pts_ret(28, 28, 60, 18, 5), CREAM, sombra=False, lw=4, seed=seed + 7)
    for k, (x, c) in enumerate(((-70, "#6FBF4A"), (-30, "#4FA83A"), (50, "#F28A3A"))):
        forma(ctx, pts_elipse(x, 255, 36, 34, 12), hexc(c), sombra=False, lw=5, seed=seed + 8 + k)
        _el(ctx, x - 10, 243, 8, 8, BRANCO, 0.4)
    # porta aberta, vista de quina, para a esquerda (polígono reto: `forma` arredondaria em oval)
    porta = [(-135, -238), (-172, -262), (-172, 538), (-135, 512)]
    _poli(ctx, porta, hexc("#FBF6EE")); _linha(ctx, porta + [porta[0]], INK, 6)
    _linha(ctx, [(-160, -110), (-160, 60)], NAVY, 10)
    return {"corpo": (-190, -270, 150, 550)}


def desenha_janela_noite(ctx, st, t, pal, seed):
    """Janela da cozinha com céu e lua (300 x 340, origem no centro)."""
    forma(ctx, pts_ret(-150, -170, 300, 340, 16), hexc("#31548F"), sombra=False, lw=6, seed=seed)
    _el(ctx, 62, -92, 40, 40, hexc("#FFF3C4")); _el(ctx, 80, -104, 34, 34, hexc("#31548F"))
    for k, (x, y) in enumerate(((-100, -110), (-48, -60), (104, 10), (-110, 40), (10, -130))):
        _estrela(ctx, x, y, 8 + 4 * math.sin(t * 3 + k), 0.9)
    _poli(ctx, [(-150, 90), (-96, 90), (-96, 50), (-40, 50), (-40, 110), (30, 110), (30, 70), (90, 70), (90, 100), (150, 100), (150, 168), (-150, 168)], NAVY)
    for x, y in ((-76, 74), (50, 90), (112, 124), (-20, 134)):
        _poli(ctx, [(x, y), (x + 14, y), (x + 14, y + 16), (x, y + 16)], YEL)
    for pts in ([(0, -170), (0, 170)], [(-150, 0), (150, 0)]):
        _linha(ctx, pts, CREAM, 12)
    ctx.new_path(); ctx.rectangle(-150, -170, 300, 340); ctx.set_line_width(20); ctx.set_source_rgb(*CREAM); ctx.stroke()
    forma(ctx, pts_ret(-176, 168, 352, 26, 8), CREAM, sombra=False, lw=5, seed=seed + 1)
    return {"corpo": (-176, -180, 176, 194)}


def desenha_chao_cozinha(ctx, st, t, pal, seed):
    """Piso na frente do armário (origem na linha do rodapé), com tapetinho e o pote de ração do gato: dá chão ao balcão."""
    _poli(ctx, [(-1100, 0), (1100, 0), (1100, 700), (-1100, 700)], hexc("#D2C3A8"))
    _linha(ctx, [(-1100, 0), (1100, 0)], NAVY, 12)
    for x in range(-900, 1000, 220):
        _linha(ctx, [(x, 6), (x * 1.35, 420)], hexc("#BFAE90"), 5)
    _el(ctx, -60, 120, 330, 62, CORAL); _el(ctx, -60, 120, 270, 44, hexc("#F58173"))
    _el(ctx, 270, 112, 108, 26, INK, 0.18)
    forma(ctx, [(184, 62), (336, 62), (362, 112), (158, 112)], hexc("#4C8FD6"), sombra=False, lw=6, seed=seed)
    forma(ctx, pts_elipse(260, 62, 78, 18, 18), hexc("#3A72B0"), sombra=False, lw=6, seed=seed + 1)
    for k, (x, y) in enumerate(((226, 58), (250, 52), (276, 56), (298, 60), (262, 64), (238, 66))):
        _el(ctx, x, y, 13, 10, MAD)
    _el(ctx, 260, 90, 18, 12, CREAM)                                                           # peixinho no pote
    _poli(ctx, [(274, 90), (292, 78), (292, 102)], CREAM)
    return {"corpo": (-540, -5, 540, 200)}


def desenha_clima_parede(ctx, st, t, pal, seed):
    cor = hexc(st.get("cor", "#0E6B73"))
    ctx.rectangle(-700, -1100, 1400, 1100 + 470); ctx.set_source_rgba(*cor, st.get("a", 0.5)); ctx.fill()
    return {"corpo": (-540, -960, 540, 470)}


def desenha_sombra_lobo(ctx, st, t, pal, seed):
    """Cabeça de lobo de perfil (olhando para a esquerda), pelagem em pontas: sombra própria, sem copiar personagem de filme/jogo."""
    cor = (0.035, 0.05, 0.11)
    resp = 1 + 0.015 * math.sin(t * 2.4)
    ctx.save(); ctx.scale(resp, resp)
    pts = [(-300, -20), (-286, -52), (-200, -72), (-120, -96), (-70, -150), (-40, -190), (-10, -310), (50, -220), (82, -205), (150, -305), (168, -180),
           (215, -130), (190, -112), (265, -60), (222, -48), (300, 40), (242, 40), (310, 150), (238, 132), (290, 260), (190, 220), (200, 320),
           (110, 250), (80, 330), (30, 220), (-30, 250), (-45, 150), (-90, 110), (-130, 96), (-150, 60), (-176, 92), (-196, 56), (-224, 86),
           (-244, 54), (-262, 76), (-262, 40), (-180, 24), (-120, 20), (-190, 10), (-214, 38), (-236, 8), (-256, 34), (-274, 6), (-292, 8)]
    _poli(ctx, pts, cor, st.get("a", 0.9))
    _el(ctx, -292, -26, 20, 17, cor, 1.0)                                                       # focinho
    _poli(ctx, [(18, -270), (40, -214), (4, -205)], (0.12, 0.16, 0.28), 0.8)                  # dentro da orelha
    u = clamp(st.get("u", 0.4))
    pis = 0.85 + 0.15 * math.sin(t * 7)
    _el(ctx, -62, -78, 52, 34, hexc("#F5C033"), 0.22 * u * pis)
    _poli(ctx, [(-100, -88), (-62, -96), (-24, -78), (-60, -68)], hexc("#FFD663"), 0.35 + 0.65 * u)
    _el(ctx, -60, -82, 6, 13, cor)
    ctx.restore()
    return {"corpo": (-310, -310, 310, 330)}


def desenha_ondinhas(ctx, st, t, pal, seed):
    """Arcos de som que somem (u 0 = visíveis, 1 = sumiram, com um X de silêncio nenhum: o som simplesmente vira pontinhos)."""
    u = clamp(st.get("u", 0.0))
    for lado in (-1, 1):
        for k in range(3):
            r = 34 + k * 30 + ((t * 46) % 30)
            a = (1 - u) * (1 - k * 0.22)
            if a <= 0.02:
                continue
            a0 = (math.pi - 0.7) if lado < 0 else -0.7
            ctx.new_path(); ctx.arc(lado * 20, 0, r, a0, a0 + 1.4)
            ctx.set_dash([] if u < 0.35 else [10, 22]); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_width(9 * (1 - u * 0.5)); ctx.set_source_rgba(*BRANCO, a); ctx.stroke(); ctx.set_dash([])
    return {"corpo": (-150, -90, 150, 90)}


def desenha_clang(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 0.0))
    if u <= 0.01:
        return {"corpo": (-10, -10, 10, 10)}
    for k in range(3):
        v = clamp(u * 1.6 - k * 0.25)
        if v > 0:
            ctx.new_path(); ctx.arc(0, 0, 50 + v * (70 + k * 55), math.pi * 1.0, math.pi * 2.0)
            ctx.set_line_width(14 - k * 3); ctx.set_source_rgba(*(YEL if k % 2 == 0 else BRANCO), 1 - v * 0.45); ctx.stroke()
    for i in range(7):
        a = math.pi * (1.06 + i * 0.147)
        r0, r1 = 40 + 40 * u, 80 + 90 * u
        _linha(ctx, [(math.cos(a) * r0, math.sin(a) * r0), (math.cos(a) * r1, math.sin(a) * r1)], CORAL, 14)
    return {"corpo": (-230, -230, 230, 20)}


def desenha_onda_passos(ctx, st, t, pal, seed):
    """A ondinha do som dos passos: onda grossa brilhante com duas patinhas."""
    _el(ctx, 0, 0, 130, 70, YEL, 0.22)
    pts = [(-110 + i * 11, math.sin(i * 0.9 - t * 12) * 34 * math.sin(math.pi * i / 20)) for i in range(21)]
    _linha(ctx, pts, INK, 24); _linha(ctx, pts, hexc("#9EF0E4"), 13)
    for sx, sy in ((-70, -62), (60, 64)):
        _el(ctx, sx, sy, 16, 13, BRANCO)
        for k in range(3):
            _el(ctx, sx - 15 + k * 15, sy - 18 - (4 if k == 1 else 0), 6, 7, BRANCO)
    _estrela(ctx, 100, -44, 18 + 5 * math.sin(t * 9)); _estrela(ctx, -108, 42, 14 + 4 * math.sin(t * 7))
    return {"corpo": (-130, -85, 130, 85)}


def desenha_colher(ctx, st, t, pal, seed):
    forma(ctx, pts_ret(-30, -9, 150, 18, 9), METAL, sombra=False, lw=5, seed=seed)
    forma(ctx, pts_elipse(-62, 0, 44, 28, 16), METAL, sombra=False, lw=6, seed=seed + 1, sombreado=0.14)
    _el(ctx, -72, -8, 16, 8, BRANCO, 0.85)
    return {"corpo": (-110, -30, 122, 30)}


def desenha_gaveta(ctx, st, t, pal, seed):
    """Gaveta puxada do armário: vão escuro atrás (no armário), laterais em perspectiva ligando o vão à frente e sombra projetada embaixo.
    Origem dentro da caixa da gaveta; a frente fica mais baixa (puxada para a câmera)."""
    escuro = hexc("#141022")
    forma(ctx, pts_ret(-112, -92, 224, 118, 8), escuro, sombra=False, lw=7, seed=seed)                       # vão no armário
    _poli(ctx, [(-122, 100), (122, 100), (100, 152), (-100, 152)], INK, 0.28)                                # sombra no armário
    _el(ctx, 0, 106, 138, 18, INK, 0.25)
    dentro = [(-100, -80), (100, -80), (130, 4), (-130, 4)]
    _poli(ctx, dentro, escurece(MAD, 0.5)); _linha(ctx, dentro + [dentro[0]], INK, 6)                        # fundo da caixa visto de cima
    for sx in (-1, 1):                                                                                       # laterais: parede interna + borda de madeira
        lado = [(sx * 100, -80), (sx * 130, 4), (sx * 130, 72), (sx * 100, 4)]
        _poli(ctx, lado, MAD if sx < 0 else escurece(MAD, 0.2)); _linha(ctx, lado + [lado[0]], INK, 6)
        _linha(ctx, [(sx * 100, -80), (sx * 130, 4)], clareia(MAD, 0.25), 9)
    _el(ctx, 0, -34, 66, 16, YEL, 0.35 + 0.15 * math.sin(t * 6))
    forma(ctx, pts_ret(-134, 2, 268, 92, 12), hexc("#2FB3A3"), sombra=False, lw=6, seed=seed + 1, sombreado=0.1)
    forma(ctx, pts_ret(-40, 38, 80, 18, 9), CREAM, sombra=False, lw=4, seed=seed + 2)
    _el(ctx, -100, 20, 18, 7, BRANCO, 0.5)
    return {"corpo": (-136, -95, 136, 155)}


def desenha_fita_puxada(ctx, st, t, pal, seed):
    """A mesma fita, esticada da gaveta (origem) até a mão da Pipo: `p0` -> `p1` conforme `k`; `u` = quanto já saiu."""
    u = clamp(st.get("u", 1.0)); k = clamp(st.get("k", 0.0))
    (ax, ay), (bx, by) = st["p0"], st["p1"]
    ex, ey = ax + (bx - ax) * k, ay + (by - ay) * k
    d = math.hypot(ex, ey) or 1.0
    nx, ny = -ey / d, ex / d
    pts = []
    for i in range(int(30 * u) + 1):
        v = i / 30.0
        w = math.sin(v * 12 - t * 6) * 22 * math.sin(math.pi * v)
        pts.append((ex * v + nx * w, ey * v + ny * w))
    if len(pts) > 1:
        _linha(ctx, pts, YEL, 40, 0.25); _linha(ctx, pts, INK, 22); _linha(ctx, pts, hexc("#E9F1FF"), 13); _linha(ctx, pts, hexc("#9FB8F0"), 4)
        for j in range(3):
            x, y = pts[int((len(pts) - 1) * (0.2 + j * 0.28))]
            f = 0.5 + 0.5 * math.sin(t * 8 + j * 2)
            _estrela(ctx, x + (30 if j % 2 else -30), y - 12, 9 + 12 * f, 0.5 + 0.5 * f)
    return {"corpo": (min(0, ex) - 30, min(0, ey) - 30, max(0, ex) + 30, max(0, ey) + 30)}


def desenha_fita_magica(ctx, st, t, pal, seed):
    """Fita fina de seda brilhante (Gleipnir): sai da origem para cima, ondulando. `u` = comprimento, `larg` px."""
    u = clamp(st.get("u", 1.0))
    n = max(2, int(30 * u))
    pts = []
    for i in range(n + 1):
        v = i / 30.0
        pts.append((math.sin(v * 8.5 - t * 4.5) * 70 * min(1.0, v * 2) + v * st.get("dx", 60), -v * st.get("alt", 360)))
    if u > 0.02:
        _linha(ctx, pts, YEL, 46, 0.22)
        _linha(ctx, pts, INK, 24)
        _linha(ctx, pts, hexc("#E9F1FF"), 15)
        _linha(ctx, [(x + 3, y) for x, y in pts], hexc("#9FB8F0"), 5)
        for k in range(4):
            x, y = pts[int((len(pts) - 1) * ((k * 0.27 + 0.12) % 1))]
            f = 0.5 + 0.5 * math.sin(t * 8 + k * 2)
            _estrela(ctx, x + (34 if k % 2 else -34), y, 10 + 14 * f, 0.5 + 0.5 * f)
    return {"corpo": (-110, -st.get("alt", 360) - 20, 140, 20)}


def desenha_panelao(ctx, st, t, pal, seed):
    """Panela no fogareiro de uma boca (base em y +112)."""
    b = clamp(st.get("brilho", 0.0))
    if b > 0:
        _el(ctx, 0, -60, 200, 150, YEL, 0.28 * b)
    forma(ctx, pts_ret(-150, 78, 300, 34, 12), NAVY, sombra=False, lw=5, seed=seed)
    for k, x in enumerate((-70, -30, 10, 50)):                                                 # chama
        h = 26 + 8 * math.sin(t * 17 + k * 2)
        _poli(ctx, [(x - 4, 80), (x + 10, 80 - h), (x + 26, 80)], hexc("#5FD0F0"))
    for sx in (-1, 1):
        forma(ctx, pts_ret(sx * 128 - 24, -36, 48, 24, 10), NAVY, sombra=False, lw=4, seed=seed + 3 + sx)
    forma(ctx, [(-124, -56), (124, -56), (112, 56), (96, 70), (-96, 70), (-112, 56)], CORAL, sombra=False, lw=7, seed=seed + 5, sombreado=0.14)
    forma(ctx, pts_elipse(0, -56, 128, 30, 26), METAL, sombra=False, lw=7, seed=seed + 6)
    _el(ctx, 0, -54, 108, 21, mix(hexc("#2F8F7F"), YEL, b))
    for k in range(4):                                                                          # bolhas
        v = (t * 0.9 + k * 0.27) % 1.0
        x = -70 + k * 46
        ctx.new_path(); ctx.arc(x, -56 - v * 26, 6 + 8 * (1 - v), 0, 2 * math.pi); ctx.set_line_width(4); ctx.set_source_rgba(*BRANCO, 1 - v); ctx.stroke()
    _el(ctx, -78, 4, 12, 36, BRANCO, 0.45)
    s = clamp(st.get("splash", 0.0))
    if 0 < s < 1:
        for i in range(7):
            a = math.pi * (1.1 + i * 0.133)
            r = 70 + 120 * s
            _el(ctx, math.cos(a) * r * 0.9, -56 + math.sin(a) * r * 0.8 + 90 * s * s, 13 * (1 - s) + 5, 16 * (1 - s) + 6, hexc("#9EF0E4"), 1 - s * 0.6)
    return {"corpo": (-155, -100, 155, 112)}


def _raiz(ctx, pts, w0, cor, borda):
    """Raiz que afina: segmentos curtos com a largura caindo de w0 até quase nada."""
    fino = []
    for i in range(len(pts) - 1):                    # curva suave (Catmull-Rom): sem "joelhos"
        p0, p1, p2, p3 = pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]
        for j in range(8):
            v = j / 8.0
            fino.append(tuple(0.5 * (2 * p1[c] + (p2[c] - p0[c]) * v + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * v * v
                                     + (3 * p1[c] - p0[c] - 3 * p2[c] + p3[c]) * v ** 3) for c in (0, 1)))
    fino.append(pts[-1])
    n = len(fino) - 1
    for c, extra in ((borda, 9), (cor, 0)):
        for i in range(n):
            _linha(ctx, fino[i:i + 2], c, w0 * (1 - 0.88 * i / n) + extra)


def desenha_raiz_pedra(ctx, st, t, pal, seed):
    """Raiz de montanha: pedra arredondada num torrão de terra, com um emaranhado de raízes que afinam e se ramificam."""
    raiz = hexc("#C08A52"); terra = hexc("#6B4326")
    for pts, w in (([(-34, 20), (-48, 56), (-70, 72), (-78, 112), (-100, 146)], 17), ([(-8, 24), (4, 62), (-10, 96), (2, 132), (-6, 170)], 20),
                   ([(28, 20), (40, 48), (66, 80), (70, 104), (94, 138)], 17), ([(-50, 8), (-80, 28), (-96, 26), (-124, 52)], 11),
                   ([(48, 8), (76, 26), (102, 28), (122, 58)], 11), ([(-48, 56), (-30, 90), (-40, 118)], 8), ([(-10, 96), (-34, 112), (-38, 142)], 8),
                   ([(4, 62), (30, 92), (28, 118), (42, 140)], 9), ([(66, 80), (46, 104), (52, 126)], 7), ([(-78, 112), (-64, 136)], 6),
                   ([(-96, 26), (-104, 52)], 5), ([(2, 132), (18, 154)], 6)):
        _raiz(ctx, pts, w, raiz, INK)
    torrao = [(-76, -2), (-48, -16), (-8, -6), (34, -18), (78, -4), (62, 14), (68, 28), (36, 24), (18, 44), (0, 28), (-18, 36), (-42, 40), (-48, 22), (-70, 20)]
    _poli(ctx, torrao, terra); _linha(ctx, torrao + [torrao[0]], INK, 6)
    pedra = [(-68, -8), (-72, -34), (-46, -44), (-34, -70), (-10, -58), (18, -76), (34, -50), (62, -46), (74, -14), (40, -6), (6, -16), (-30, -4)]   # facetas retas
    _poli(ctx, pedra, hexc("#8E9AB2"))
    _poli(ctx, [(18, -76), (34, -50), (62, -46), (74, -14), (40, -6), (22, -34)], hexc("#6F7A94"))
    _poli(ctx, [(-72, -34), (-46, -44), (-34, -70), (-26, -40), (-44, -22)], hexc("#AEB8CC"))
    _linha(ctx, pedra + [pedra[0]], INK, 7)
    _linha(ctx, [(-34, -70), (-26, -40), (-44, -22), (-30, -4)], hexc("#66708A"), 5); _linha(ctx, [(18, -76), (22, -34), (40, -6)], hexc("#56607A"), 5)
    for x, y, r in ((-40, 16, 9), (28, 12, 7), (-4, 14, 5), (-92, 84, 7), (92, 76, 6)):                       # pedrinhas e torrões soltos
        forma(ctx, pts_elipse(x, y, r, r * 0.8, 9), hexc("#A8A29A") if x > -50 else terra, sombra=False, lw=3, seed=seed + 2)
    return {"corpo": (-126, -80, 124, 172)}


def desenha_barba_tufo(ctx, st, t, pal, seed):
    """Tufo de barba castanha: mechas cacheadas presas num bigodinho."""
    c = hexc("#7A4A2A")
    forma(ctx, [(-96, -40), (-60, -62), (-20, -44), (0, -56), (20, -44), (60, -62), (96, -40), (90, 10), (66, 62), (44, 46), (28, 104), (8, 74),
                (-8, 118), (-24, 76), (-46, 98), (-58, 54), (-80, 62), (-92, 8)], c, sombra=False, lw=7, seed=seed, sombreado=0.12)
    for k, x in enumerate((-56, -20, 18, 54)):
        pts = [(x + math.sin(i * 1.5 + k) * 11, -12 + i * 14 + abs(x) * -0.1) for i in range(6)]
        _linha(ctx, pts, hexc("#B57A47"), 7)
    forma(ctx, [(-70, -34), (-30, -52), (0, -34), (30, -52), (70, -34), (34, -14), (0, -22), (-34, -14)], hexc("#935A32"), sombra=False, lw=5, seed=seed + 1)
    return {"corpo": (-100, -65, 100, 120)}


def desenha_peixe_bafo(ctx, st, t, pal, seed):
    """Peixe de boca aberta soltando uma bolha de bafo (nuvenzinha verde dentro)."""
    corpo = hexc("#4FB6E0")
    rabo = math.sin(t * 11) * 10
    forma(ctx, [(60, 20), (128, -34 + rabo), (112, 20), (130, 70 + rabo)], hexc("#F28A3A"), sombra=False, lw=6, seed=seed)
    forma(ctx, pts_elipse(0, 20, 90, 56, 22), corpo, sombra=False, lw=7, seed=seed + 1, sombreado=0.14)
    forma(ctx, [(-10, -34), (30, -66), (44, -28)], hexc("#F28A3A"), sombra=False, lw=5, seed=seed + 2)
    for k in range(3):
        ctx.new_path(); ctx.arc(2 + k * 26, 20, 20, -0.9, 0.9); ctx.set_line_width(5); ctx.set_source_rgba(*escurece(corpo, 0.3), 1); ctx.stroke()
    _el(ctx, -46, 4, 18, 18, BRANCO); _el(ctx, -50, 4, 9, 10, INK); _el(ctx, -53, 0, 3, 3, BRANCO)
    _el(ctx, -86, 32, 13, 11, INK)
    p = 1 + 0.07 * math.sin(t * 6)
    ctx.save(); ctx.translate(-150, -50); ctx.scale(p, p)
    for x, y, r in ((-14, 8, 24), (16, 6, 22), (2, -14, 22)):
        _el(ctx, x, y, r, r, hexc("#B5D86A"), 0.95)
    ctx.new_path(); ctx.arc(0, 0, 56, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgba(*BRANCO, 1); ctx.stroke()
    _el(ctx, -24, -28, 13, 8, BRANCO, 0.9)
    ctx.restore()
    _el(ctx, -100, 6, 9, 9, BRANCO, 0.8)
    return {"corpo": (-215, -110, 135, 90)}


DESENHOS_COZINHA_C = {k[8:]: v for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA = {"panelao": (112, 150), "colher": (28, 100)}
