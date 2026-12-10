"""Pecas de papel de 1926 para o estilo livro_popup (H 10/12/2026, o sumico de Agatha Christie).
Elemento novo: carro_1926 (carro de dois lugares anos 1920, pop-up). O resto sao adereços simples de cena (livro de hospedes, jornal,
piano, banjo, porta-retrato, folha de calendario, linha de rota). Origem = base no chao (y = 0), centro em x, salvo indicacao.
Textos aceitam {"en","pt"} no cenas.json (resolvidos pelo render antes de chegar aqui)."""
import math
import cairo
from estilos.comum import papel, hexc
from estilo import pts_elipse, INK, clamp, ease_out_back

CREME, TINTA, MAD, MADE, NAVY, VERM, DOURADO = "#F4EBD0", "#2B2233", "#8A5A3A", "#5A3826", "#2B3A67", "#C0504D", "#E2B13C"


def _p(ctx, pts, cor, seed=1, ln=4.0, off=(7, 9), a=0.28):
    papel(ctx, pts, cor, seed, off=off, alpha=a, amp=0, suave=False, grao=0.4, borda=False)
    if ln:
        ctx.new_path(); ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path(); ctx.set_source_rgb(*hexc(TINTA)); ctx.set_line_width(ln); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def _r(ctx, x, y, w, h, cor, seed=1, ln=4.0, **kw):
    _p(ctx, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], cor, seed, ln, **kw)


def _l(ctx, pts, cor=TINTA, w=4.0, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for q in pts[1:]:
        ctx.line_to(*q)
    ctx.set_source_rgba(*hexc(cor), a); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def _t(ctx, s, x, y, tam, cor=TINTA, larg=None, italico=False):
    ctx.select_font_face("DejaVu Serif" if italico else "Fredoka", cairo.FONT_SLANT_ITALIC if italico else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(tam)
    xb, _, tw, _, _, _ = ctx.text_extents(str(s))
    if larg and tw > larg:
        tam *= larg / tw; ctx.set_font_size(tam); xb, _, tw, _, _, _ = ctx.text_extents(str(s))
    ctx.move_to(x - tw / 2 - xb, y); ctx.set_source_rgb(*hexc(cor)); ctx.show_text(str(s))


def _roda(ctx, x, y, r):
    for rr, cor in ((r, TINTA), (r * 0.72, "#D9CBA4"), (r * 0.2, VERM)):
        ctx.new_path(); ctx.arc(x, y, rr, 0, math.tau); ctx.set_source_rgb(*hexc(cor)); ctx.fill()
    for k in range(8):
        a = k * math.tau / 8
        _l(ctx, [(x, y), (x + math.cos(a) * r * 0.68, y + math.sin(a) * r * 0.68)], MADE, 4)


def carro_1926(ctx, st, t, pal, seed):
    """ELEMENTO NOVO. Dois lugares anos 1920 virado para a direita; ~560 de comprimento x 340 de altura."""
    cor = st.get("cor", "#4E7A66")
    tr = math.sin(t * 22) * 2.0 if st.get("motor") else 0.0
    if st.get("farois"):
        g = cairo.RadialGradient(262, -128, 10, 262, -128, 210)
        g.add_color_stop_rgba(0, 1, 0.92, 0.5, 0.75); g.add_color_stop_rgba(1, 1, 0.92, 0.5, 0.0)
        ctx.new_path(); ctx.arc(262, -128, 210, 0, math.tau); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(0, tr)
    # capota de lona sobre hastes
    for x in (-148, 52):
        _l(ctx, [(x, -165), (x, -330)], TINTA, 11)
    _p(ctx, [(-185, -318), (-160, -352), (40, -356), (78, -322), (70, -308), (-180, -304)], CREME, seed)
    # motorista (busto), so quando dirige
    if st.get("motorista"):          # mulher dos anos 1920: cabelo curto ondulado e chapeu cloche (10/12, QA do longo)
        _p(ctx, pts_elipse(-48, -236, 50, 50, 22), "#6B3F22", seed + 18)
        _p(ctx, [(-92, -140), (-84, -194), (-50, -208), (-12, -194), (2, -140)], "#9C5A6B", seed + 1)
        _p(ctx, pts_elipse(-42, -234, 33, 38, 24), "#F6C9A0", seed + 2)
        _p(ctx, [(-94, -232), (-92, -270), (-70, -296), (-40, -302), (-12, -290), (2, -256), (-14, -262), (-40, -268), (-66, -258), (-72, -232)], "#B0453F", seed + 3)
        _l(ctx, [(-90, -258), (-4, -268)], "#2B1D16", 7)
        for ex in (-34, -14):
            _p(ctx, pts_elipse(ex, -232, 4, 5, 10), TINTA, seed, 0, a=0.0)
            _l(ctx, [(ex + 2, -238), (ex + 9, -243)], TINTA, 3)
        _p(ctx, pts_elipse(-22, -213, 9, 5, 10), "#B8333F", seed + 19, 2, a=0.0)
        _l(ctx, [(4, -192), (44, -172)], TINTA, 12)
        _l(ctx, [(34, -200), (52, -160)], TINTA, 9)
    # casaco de pele dobrado sobre o banco: corpo liso, mangas, gola felpuda e botoes (10/12: antes parecia um ourico)
    if st.get("casaco"):
        _p(ctx, [(-104, -236), (-12, -236), (6, -150), (-122, -150)], "#8A5A3A", seed + 4)
        _p(ctx, [(-104, -234), (-132, -216), (-146, -160), (-122, -154), (-102, -204)], "#7A4E31", seed + 14)
        _p(ctx, [(-12, -234), (16, -216), (30, -160), (6, -154), (-14, -204)], "#7A4E31", seed + 15)
        for cx_, cy_, r_ in ((-96, -234, 15), (-78, -246, 17), (-58, -250, 18), (-38, -246, 17), (-20, -234, 15)):
            _p(ctx, pts_elipse(cx_, cy_, r_, r_ * 0.85, 14), "#D9B98C", seed + 16, 3, a=0.0)
        _l(ctx, [(-58, -232), (-58, -170)], "#5C3A22", 4)
        for by_ in (-218, -198, -178):
            _p(ctx, pts_elipse(-47, by_, 6, 6, 10), "#2B1D16", seed + 17, 2, a=0.0)
    if st.get("mala"):                # mala e carteira de motorista que ficaram no carro
        _r(ctx, -372, -96, 118, 92, "#8C5A32", seed + 20)
        _l(ctx, [(-338, -96), (-336, -118), (-290, -118), (-288, -96)], "#4A2E1A", 8)
        _l(ctx, [(-346, -96), (-346, -4)], "#4A2E1A", 6); _l(ctx, [(-282, -96), (-282, -4)], "#4A2E1A", 6)
        ctx.save(); ctx.translate(-236, -44); ctx.rotate(-0.15)
        _r(ctx, 0, 0, 74, 50, "#F4EBD0", seed + 21, 3)
        _p(ctx, pts_elipse(17, 22, 10, 12, 10), "#8A8F99", seed + 22, 2, a=0.0)
        for yy in (14, 26, 38):
            _l(ctx, [(34, yy), (64, yy)], TINTA, 3)
        ctx.restore()
    # cabine/porta e capo quadrado
    _p(ctx, [(-230, -62), (-232, -150), (-196, -172), (40, -172), (62, -150), (62, -62)], cor, seed + 5)
    _p(ctx, [(62, -62), (62, -150), (206, -142), (206, -62)], cor, seed + 6)
    _r(ctx, 206, -156, 26, 94, DOURADO, seed + 7)
    for k in range(5):
        _l(ctx, [(92 + k * 20, -128), (92 + k * 20, -86)], TINTA, 5)
    _r(ctx, -120, -152, 112, 78, cor, seed + 8, off=(0, 0))
    _r(ctx, -34, -128, 18, 8, DOURADO, seed + 9, 3, off=(0, 0))
    _l(ctx, [(52, -172), (66, -238)], TINTA, 10); _l(ctx, [(66, -238), (68, -178)], "#CFE6F0", 7)
    # estribo, paralamas e rodas
    _r(ctx, -110, -62, 200, 18, MADE, seed + 10)
    for x in (-160, 165):
        _roda(ctx, x, -58, 58)
        _p(ctx, [(x - 82, -56), (x - 66, -112), (x - 24, -134), (x + 30, -134), (x + 70, -108), (x + 84, -56), (x + 58, -64), (x + 38, -104), (x, -118), (x - 40, -102), (x - 56, -62)], TINTA, seed + 11, 0)
    # farol redondo
    _l(ctx, [(214, -156), (240, -132)], TINTA, 8)
    _p(ctx, pts_elipse(250, -128, 28, 28, 18), DOURADO, seed + 12)
    _p(ctx, pts_elipse(256, -128, 17, 19, 16), "#FFF3A8" if st.get("farois") else "#CFE6F0", seed + 13, 3, a=0.0)
    ctx.restore()
    return {"corpo": (-250, -360, 290, 0)}


def _rosto_desenho(ctx, x, y, r):
    _p(ctx, pts_elipse(x, y, r, r * 1.08, 20), "#EFD9BE", 3, 3, a=0.0)
    _p(ctx, [(x - r * 1.18, y - r * 0.2), (x - r, y - r * 1.0), (x, y - r * 1.3), (x + r, y - r * 1.0), (x + r * 1.18, y - r * 0.2), (x, y - r * 0.55)], "#5A5F73", 4, 3, a=0.0)
    for s in (-1, 1):
        ctx.new_path(); ctx.arc(x + s * r * 0.36, y, r * 0.11, 0, math.tau); ctx.set_source_rgb(*hexc(TINTA)); ctx.fill()
    _l(ctx, [(x - r * 0.25, y + r * 0.5), (x, y + r * 0.58), (x + r * 0.25, y + r * 0.5)], TINTA, 3)


def jornal_1926(ctx, st, t, pal, seed):
    """Jornal aberto de pe: manchete + retrato desenhado (generico). 300 x 200."""
    _p(ctx, [(-150, -6), (-156, -196), (-4, -184), (0, 0)], "#F7F1DF", seed)
    _p(ctx, [(0, 0), (-4, -184), (154, -198), (150, -8)], "#EDE5CC", seed + 1)
    _t(ctx, st.get("manchete", "MISSING"), -2, -148, 52, TINTA, larg=272)
    _l(ctx, [(-134, -134), (134, -134)], TINTA, 4)
    _rosto_desenho(ctx, -72, -72, 36)
    for k in range(6):
        _l(ctx, [(18, -112 + k * 18), (130 - (k % 3) * 18, -113 + k * 18)], TINTA, 5, 0.5)
    return {"corpo": (-156, -198, 154, 0)}


def pilha_jornais_1926(ctx, st, t, pal, seed):
    for k in range(7):
        x = ((k * 37) % 40) - 20
        _r(ctx, -150 + x, -28 - k * 26, 300, 26, ("#F7F1DF", "#E6DCC2")[k % 2], seed + k)
    ctx.save(); ctx.translate(0, -182); jornal_1926(ctx, st, t, pal, seed); ctx.restore()
    return {"corpo": (-170, -384, 170, 0)}


def piano_1926(ctx, st, t, pal, seed):
    """Piano de cauda de papel, tampa aberta. 420 x 330."""
    for x in (-180, -20, 170):
        _r(ctx, x - 10, -120, 20, 120, "#221B26", seed + 1)
    _p(ctx, [(-200, -205), (60, -340), (205, -320), (180, -210)], "#3A3040", seed + 2)
    _l(ctx, [(70, -210), (110, -326)], DOURADO, 8)
    _p(ctx, [(-210, -120), (-210, -210), (190, -210), (205, -165), (170, -120)], "#2D2434", seed + 3)
    _r(ctx, -222, -160, 150, 34, "#F7F3E8", seed + 4)
    for k in range(8):
        _r(ctx, -212 + k * 18, -160, 9, 20, TINTA, seed, 0, off=(0, 0))
    return {"corpo": (-222, -340, 205, 0)}


def banjo_1926(ctx, st, t, pal, seed):
    """Banjo (origem no centro da caixa redonda); braco sobe para a direita."""
    _l(ctx, [(30, -30), (165, -165)], TINTA, 30); _l(ctx, [(30, -30), (165, -165)], MAD, 20)
    _r(ctx, 152, -196, 36, 40, MADE, seed)
    _p(ctx, pts_elipse(0, 0, 80, 80, 32), "#B5622B", seed + 1, 6)
    _p(ctx, pts_elipse(0, 0, 58, 58, 32), "#F7F3E8", seed + 2, 3, a=0.0)
    for d in (-8, 0, 8):
        _l(ctx, [(-34 + d, 34 + d), (160 + d * 0.5, -164 + d * 0.5)], TINTA, 2)
    return {"corpo": (-80, -200, 190, 80)}


def retrato_nome(ctx, st, t, pal, seed):
    """Porta-retrato com SILHUETA (sem rosto) e etiqueta com o nome. 230 x 300, sobe como pop-up (u)."""
    u = ease_out_back(clamp(st.get("u", 1.0)), 1.4)
    if u < 0.03:
        return {"corpo": (-115, -300, 115, 0)}
    ctx.save(); ctx.scale(1, u)
    _p(ctx, [(-40, 0), (0, -80), (40, 0)], MADE, seed)
    _r(ctx, -115, -300, 230, 292, DOURADO, seed + 1, 5)
    _r(ctx, -94, -280, 188, 196, "#EFE0C0", seed + 2, off=(0, 0))
    _p(ctx, pts_elipse(0, -214, 38, 44, 22), NAVY, seed + 3, 0)
    _p(ctx, [(-72, -86), (-60, -144), (-20, -168), (20, -168), (60, -144), (72, -86)], NAVY, seed + 4, 0)
    _r(ctx, -104, -72, 208, 50, CREME, seed + 5)
    _t(ctx, st.get("nome", "NANCY NEELE"), 0, -36, 34, TINTA, larg=192)
    ctx.restore()
    return {"corpo": (-115, -300, 115, 0)}


def registro_hotel(ctx, st, t, pal, seed):
    """Livro de hospedes aberto, inclinado para a camera, com o nome legivel. 340 x 190."""
    _p(ctx, [(-176, 0), (-168, -182), (0, -172), (168, -182), (176, 0)], VERM, seed)
    _p(ctx, [(-160, -10), (-154, -170), (-2, -160), (-2, -6)], "#FFF8E4", seed + 1, 3)
    _p(ctx, [(2, -6), (2, -160), (154, -170), (160, -10)], "#FFF8E4", seed + 2, 3)
    for k in range(5):
        _l(ctx, [(-142, -136 + k * 27), (-22 - (k % 3) * 20, -134 + k * 27)], "#6C6480", 4, 0.55)
    for k in (0, 4):
        _l(ctx, [(22, -136 + k * 27), (136, -137 + k * 27)], "#6C6480", 4, 0.55)
    _r(ctx, 8, -118, 146, 74, "#FFE36B" if st.get("destaque") else "#FFF8E4", seed + 3, 3 if st.get("destaque") else 0, off=(0, 0))
    linhas = str(st.get("nome", "T. NEELE")).split("|")
    for k, s in enumerate(linhas):
        _t(ctx, s, 81, -72 + (k - (len(linhas) - 1) / 2) * 34, 32, "#1E2A5A", larg=138, italico=True)
    return {"corpo": (-176, -182, 176, 0)}


def folha_dia11(ctx, st, t, pal, seed):
    """Folha de calendario com o numero do dia (origem na base). 170 x 200."""
    _r(ctx, -85, -200, 170, 200, "#FFF8E4", seed)
    _r(ctx, -85, -200, 170, 52, VERM, seed + 1)
    _t(ctx, st.get("ano", "1926"), 0, -161, 38, "#FFF8E4")
    _t(ctx, st.get("numero", "11"), 0, -34, 112, TINTA)
    return {"corpo": (-85, -200, 85, 0)}


def interrogacao_papel(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, math.sin(t * 3) * 10)
    _p(ctx, pts_elipse(0, -20, 78, 84, 28), "#FFF8E4", seed)
    _t(ctx, "?", 0, 18, 120, VERM)
    ctx.restore()
    return {"corpo": (-80, -105, 80, 65)}


def livro_branco(ctx, st, t, pal, seed):
    """Autobiografia aberta com a pagina de 1926 em branco; uma folha virando. 480 x 300."""
    _p(ctx, [(-248, 0), (-240, -290), (0, -270), (240, -290), (248, 0)], NAVY, seed)
    _p(ctx, [(-228, -16), (-222, -272), (-3, -254), (-3, -10)], "#FFF8E4", seed + 1, 3)
    _p(ctx, [(3, -10), (3, -254), (222, -272), (228, -16)], "#FFF8E4", seed + 2, 3)
    for k in range(8):
        _l(ctx, [(-200, -222 + k * 26), (-26 - (k % 3) * 24, -214 + k * 26)], "#6C6480", 5, 0.55)
    _t(ctx, "1926", 112, -200, 56, TINTA)
    f = (t * 0.9) % 1.0
    if f < 0.4:
        x = 215 * math.cos(f / 0.4 * math.pi * 0.5)
        _p(ctx, [(3, -254), (x + 3, -272 - 40 * math.sin(f / 0.4 * math.pi)), (x + 8, -30 - 30 * math.sin(f / 0.4 * math.pi)), (3, -10)], "#F4EBD0", seed + 3, 3)
    return {"corpo": (-248, -290, 248, 0)}


def rota_norte(ctx, st, t, pal, seed):
    """Linha pontilhada que se desenha para o norte (u 0..1), da casinha ao alfinete do hotel. Origem no centro."""
    u = clamp(st.get("u", 1.0))
    pts = [(-250, 130), (-150, 80), (-110, 10), (10, -10), (60, -80), (170, -105), (220, -140)]
    _r(ctx, -276, 112, 46, 38, "#F2C94C", seed); _p(ctx, [(-284, 114), (-253, 82), (-222, 114)], VERM, seed + 1)
    n = len(pts) - 1
    ctx.save(); ctx.set_dash([22, 18])
    cam = [pts[0]]
    for i in range(n):
        f = clamp(u * n - i)
        if f <= 0:
            break
        cam.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f))
    _l(ctx, cam, "#FFF8E4", 18); _l(ctx, cam, VERM, 10)
    ctx.restore()
    if u > 0.97:
        _p(ctx, [(220, -140), (192, -192), (200, -218), (220, -228), (240, -218), (248, -192)], VERM, seed + 2)
        _p(ctx, pts_elipse(220, -200, 11, 11, 12), "#FFF8E4", seed + 3, 0)
    return {"corpo": (-284, -228, 250, 150)}


def prancheta_1926(ctx, st, t, pal, seed):
    _r(ctx, -42, -56, 84, 112, MAD, seed); _r(ctx, -34, -44, 68, 92, "#FFF8E4", seed + 1, 3, off=(0, 0)); _r(ctx, -18, -64, 36, 18, DOURADO, seed + 2, 3)
    for k in range(4):
        _l(ctx, [(-24, -24 + k * 18), (22, -24 + k * 18)], "#6C6480", 4, 0.7)
    return {"corpo": (-42, -64, 42, 56)}


def balcao_hotel(ctx, st, t, pal, seed):
    w = st.get("w", 300)
    _r(ctx, -w / 2 + 8, -270, w - 16, 270, "#8A93A3", seed)
    for k in range(3):
        _r(ctx, -w / 2 + 24 + k * (w - 40) / 3, -236, (w - 40) / 3 - 14, 200, "#6E7F8E", seed + k + 1, 3, off=(0, 0))
    _r(ctx, -w / 2, -300, w, 34, MAD, seed + 9)
    return {"corpo": (-w / 2, -300, w / 2, 0)}


def lupa_1926(ctx, st, t, pal, seed):
    """Lupa da Pipo (origem no centro da lente)."""
    _l(ctx, [(-24, 24), (-62, 62)], "#6B4527", 14)
    for r, cor, a in ((40, "#4A3626", 1.0), (31, "#CFE6F0", 0.85)):
        ctx.new_path(); ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()
    ctx.new_path(); ctx.arc(-10, -11, 8, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    return {"corpo": (-70, -40, 40, 70)}


def nota_musical(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(math.sin(t * 3 + seed) * 8, math.sin(t * 4 + seed) * 12)
    for dx in (-30, 30):
        _l(ctx, [(dx + 16, 18), (dx + 16, -52)], NAVY, 9)
        _p(ctx, pts_elipse(dx, 22, 20, 15, 16), NAVY, seed, 0)
    _l(ctx, [(-14, -52), (46, -52)], NAVY, 16)
    ctx.restore()
    return {"corpo": (-52, -62, 52, 40)}


def carta_1926(ctx, st, t, pal, seed):
    """Tres envelopes (n mostra quantos; `aberta` abre o do meio com o texto). 520 x 250, base no chao."""
    n = int(st.get("n", 3)); aberta = st.get("aberta"); brilho = st.get("brilho_carta", -1)
    for i in range(n):
        x = (i - (n - 1) / 2) * 175; w = 150
        if aberta is not None and i == int(aberta):
            _r(ctx, x - 90, -262, 180, 190, "#FFF8E4", seed + 20 + i)
            for k, s in enumerate(str(st.get("texto", "...")).split("|")):
                _t(ctx, s, x, -214 + k * 42, 30, "#1E2A5A", larg=164, italico=True)
        if i == brilho:
            g = cairo.RadialGradient(x, -55, 20, x, -55, 140)
            g.add_color_stop_rgba(0, 1, 0.9, 0.4, 0.9); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0)
            ctx.new_path(); ctx.arc(x, -55, 140, 0, math.tau); ctx.set_source(g); ctx.fill()
        _r(ctx, x - w / 2, -108, w, 108, "#F4EBD0", seed + i)
        _l(ctx, [(x - w / 2, -108), (x, -50), (x + w / 2, -108)], TINTA, 4)
        if not (aberta is not None and i == int(aberta)):
            _p(ctx, pts_elipse(x, -52, 16, 16, 14), VERM, seed + 9 + i, 3, a=0.0)
    return {"corpo": (-262, -262, 262, 0)}


def arquivo_caso(ctx, st, t, pal, seed):
    """Pasta do caso com ate 3 abas (rotulos a/b/c) que sobem (`u` 0..3); `incl` inclina uma aba (0..2). 440 x 330."""
    u = st.get("u", 3.0); incl = st.get("incl", -1)
    for i, k in enumerate(("a", "b", "c")):
        f = clamp(u - i)
        if f <= 0 or not st.get(k):
            continue
        ctx.save(); ctx.translate(-142 + i * 142, -176)
        if incl in (i, 9):
            ctx.rotate(0.22 if i < 2 else -0.22)
        ctx.scale(1, f)
        _r(ctx, -68, -136, 136, 150, ("#F7C65A", "#8FD0E8", "#EFA3B5")[i], seed + i)
        for j, s in enumerate(str(st.get(k)).split("|")):
            _t(ctx, s, 0, -98 + j * 30, 26, TINTA, larg=124)
        ctx.restore()
    _p(ctx, [(-230, 0), (-230, -196), (-90, -196), (-66, -172), (230, -172), (230, 0)], "#C9A15A", seed + 5)
    _r(ctx, -120, -122, 240, 66, "#FFF8E4", seed + 6, 3, off=(0, 0))
    _t(ctx, st.get("rotulo", "CASE FILE"), 0, -76, 38, VERM, larg=224)
    return {"corpo": (-230, -312, 230, 0)}


def placa_1926(ctx, st, t, pal, seed):
    """Placa/carimbo de papel com texto. 360 x 110, base no centro de baixo."""
    cor = st.get("cor", NAVY)
    _r(ctx, -180, -110, 360, 110, cor, seed, 5)
    _r(ctx, -166, -98, 332, 86, "#FFF8E4", seed + 1, 3, off=(0, 0))
    _t(ctx, st.get("nome", "SWAN HYDRO"), 0, -38, 52, cor, larg=314)
    return {"corpo": (-180, -110, 180, 0)}


def mesa_1926(ctx, st, t, pal, seed):
    """Mesa de madeira de papel (tampo em y -150). 900 de largura."""
    for x in (-410, 380):
        _r(ctx, x, -130, 30, 130, MADE, seed + 1)
    _r(ctx, -450, -158, 900, 40, MAD, seed)
    return {"corpo": (-450, -158, 450, 0)}


def pedestal_1926(ctx, st, t, pal, seed):
    """Pilha de livros onde a Pipo sobe. 190 x 200 (topo em y -200)."""
    for k, cor in enumerate((VERM, NAVY, "#4F9E5B", DOURADO)):
        w = 200 - (k % 2) * 22
        _r(ctx, -w / 2 + (k % 2) * 8, -50 * (k + 1), w, 50, cor, seed + k)
        _l(ctx, [(-w / 2 + 16, -50 * k - 25), (w / 2 - 24, -50 * k - 25)], "#FFF8E4", 5, 0.8)
    return {"corpo": (-100, -200, 100, 0)}


OBJETOS = {"carta_1926": carta_1926, "arquivo_caso": arquivo_caso, "placa_1926": placa_1926, "mesa_1926": mesa_1926, "pedestal_1926": pedestal_1926, "nota_musical": nota_musical, "lupa_1926": lupa_1926, "balcao_hotel": balcao_hotel, "carro_1926": carro_1926, "jornal_1926": jornal_1926, "pilha_jornais_1926": pilha_jornais_1926, "piano_1926": piano_1926,
           "banjo_1926": banjo_1926, "retrato_nome": retrato_nome, "registro_hotel": registro_hotel, "folha_dia11": folha_dia11,
           "interrogacao_papel": interrogacao_papel, "livro_branco": livro_branco, "rota_norte": rota_norte, "prancheta_1926": prancheta_1926}
BASE_SOMBRA = {"carta_1926": (0, 260), "arquivo_caso": (0, 230), "placa_1926": (0, 180), "mesa_1926": (0, 440), "pedestal_1926": (0, 110), "balcao_hotel": (0, 160), "banjo_1926": (76, 80), "carro_1926": (0, 250), "jornal_1926": (0, 140), "pilha_jornais_1926": (0, 170), "piano_1926": (0, 200), "retrato_nome": (0, 90),
               "registro_hotel": (0, 170), "folha_dia11": (0, 80), "livro_branco": (0, 240)}
