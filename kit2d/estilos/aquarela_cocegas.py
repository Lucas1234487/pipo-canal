"""Objetos de AQUARELA do C de 08/12 (cocegas): robozinho de cocegas (lata, alavanca e pena), mesinha de centro e balao de pensamento com cerebro
(o CEREBELO acende, a seta 'toque chegando' bate num carimbo vermelho). Mancha de agua + nanquim solto, igual ao resto do estilo.
Usa o lugar `apto` de aquarela_lugares.py (sala, estante, janela, tapete) e o sofa_aq. Coordenadas locais: origem na BASE (centro) salvo o balao (centro)."""
import math
import cairo
from estilos.comum import hexc, mix, escurece
import estilos.aquarela as A
from estilos.aquarela import mancha, _espalha
from estilos import aquarela_lugares as LA
from estilos.aquarela_lugares import lav, ret, traco, contorno, _elipse, _sombra

NANQ = (0.17, 0.16, 0.22)


def _c01(v, d=0.0):
    try:
        return max(0.0, min(1.0, float(v)))
    except (TypeError, ValueError):
        return d


def desenha_robo_cocega(ctx, st, t, pal, seed):
    """Robozinho de lata (origem: base, centro; altura nativa ~170). `alavanca` 0 a 1 (0 = em pe, 1 = puxada) na ESQUERDA;
    `pena` 0 a 1 no braco da DIREITA (0 = braco erguido com a pena para cima, 1 = braco estendido para a direita, pena tocando)."""
    k = _espalha(t, 0.0, 0.5); al = _c01(st.get("alavanca", 0.0)); pe = _c01(st.get("pena", 0.0))
    _sombra(ctx, 0, -2, 62, 8, 0.28)
    for sx in (-1, 1):                                                              # pes
        lav(ctx, ret(sx * 30 - 14, -16, sx * 30 + 14, 0), "#7C8AA3", seed + 1 + sx, 0.9, k, amp=1.5, borda=1)
    corpo = ret(-50, -96, 50, -14)
    lav(ctx, corpo, "#A9B8CC", seed + 3, 0.95, k, amp=2, borda=1); contorno(ctx, corpo, 4.2, seed + 4)
    traco(ctx, [(-50, -78), (50, -78)], 2.6, seed + 5, 0.5, False); traco(ctx, [(-50, -34), (50, -34)], 2.6, seed + 6, 0.5, False)   # costuras da lata
    _elipse(ctx, 0, -56, 12, 12, "#E58A7E", 0.95); _elipse(ctx, 0, -56, 5, 5, "#B8433E", 0.95)                                        # botao
    cab = ret(-30, -150, 30, -98)
    lav(ctx, cab, "#BFCBDB", seed + 7, 0.95, k, amp=1.8, borda=1); contorno(ctx, cab, 4, seed + 8)
    _elipse(ctx, -12, -128, 6, 7, "#FFFFFF", 1); _elipse(ctx, 12, -128, 6, 7, "#FFFFFF", 1)
    _elipse(ctx, -11, -127, 3, 3.4, "#2B2B3A", 1); _elipse(ctx, 13, -127, 3, 3.4, "#2B2B3A", 1)
    traco(ctx, [(-12, -110), (12, -110)], 3, seed + 9, 0.8, False)                                                                      # boca reta
    traco(ctx, [(0, -150), (0, -166)], 3.4, seed + 10, 0.85, False); _elipse(ctx, 0, -170, 5, 5, "#D9564A", 1)                          # antena
    # alavanca (esquerda): haste que gira em torno do pivo (-50, -80)
    ang = math.radians(-20 + 95 * al)                                               # 0 = em pe (leve para a esquerda), 1 = puxada para baixo/esq
    px_, py_ = -50, -80
    ex, ey = px_ - 54 * math.sin(ang) * -1 * 0 - 54 * math.cos(math.radians(90) - ang) * 0, 0
    hx, hy = px_ - 58 * math.sin(ang + math.radians(10)), py_ - 58 * math.cos(ang + math.radians(10))
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(px_, py_); ctx.line_to(hx, hy); ctx.set_source_rgba(*NANQ, 0.9); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()
    _elipse(ctx, hx, hy, 9, 9, "#D9564A", 1); _elipse(ctx, px_, py_, 6, 6, "#7C8AA3", 1)
    # braco da direita com a pena: 0 = erguido (70 graus), 1 = horizontal para a direita
    a = math.radians(70 * (1 - pe)); sx0, sy0 = 50, -74
    bx, by = sx0 + 76 * math.cos(a), sy0 - 76 * math.sin(a)
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(sx0, sy0); ctx.line_to(bx, by); ctx.set_source_rgba(*NANQ, 0.9); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    _elipse(ctx, sx0, sy0, 6, 6, "#7C8AA3", 1)
    # pena na ponta (segue a direcao do braco)
    ctx.save(); ctx.translate(bx, by); ctx.rotate(-a)
    lav(ctx, [(0, 0), (22, -9), (58, -9), (64, 0), (58, 9), (22, 9)], "#F2A7B8", seed + 20, 0.95, k, amp=1.2, borda=1, op=False)
    ctx.move_to(0, 0); ctx.line_to(62, 0); ctx.set_source_rgba(*NANQ, 0.85); ctx.set_line_width(3); ctx.stroke()
    for i in range(5):
        x = 14 + i * 9; ctx.move_to(x, 0); ctx.line_to(x + 8, -8); ctx.move_to(x, 0); ctx.line_to(x + 8, 8)
    ctx.set_line_width(1.8); ctx.stroke()
    ctx.restore()
    return {"corpo": (-110, -180, 150, 0)}


def desenha_mesinha_aq(ctx, st, t, pal, seed):
    """Mesinha de centro baixa (origem: chao, centro; ~420 x 130; o tampo fica a y -110)."""
    k = _espalha(t, 0.0, 0.6); _sombra(ctx, 0, -2, 230, 16, 0.3)
    for sx in (-1, 1):
        lav(ctx, ret(sx * 170 - 12, -104, sx * 170 + 12, 0), "#9C6F4C", seed + 1 + sx, 0.9, k, amp=1.5, borda=1)
    tampo = ret(-210, -124, 210, -100)
    lav(ctx, tampo, "#C48E63", seed + 3, 0.95, k, amp=2, borda=1); contorno(ctx, tampo, 4.4, seed + 4)
    traco(ctx, [(-196, -112), (196, -112)], 2.2, seed + 5, 0.4, True)
    return {"corpo": (-215, -128, 215, 0)}


def _cerebro(ctx, k, seed, brilho, pulso):
    """Cerebro de lado (frente para a esquerda): cerebro rosa com dobras; CEREBELO (listrado) embaixo atras; tronco. brilho 0 a 1 acende o cerebelo."""
    cer = [(-150, 10), (-170, -50), (-130, -110), (-60, -140), (30, -140), (110, -110), (150, -50), (140, 10), (90, 40), (20, 50), (-60, 50), (-120, 44)]
    lav(ctx, cer, "#F2A7B8", seed + 1, 0.9, k, amp=3, borda=1); contorno(ctx, cer, 5, seed + 2)
    for i, pts in enumerate((((-120, -60), (-80, -90), (-40, -60), (0, -92)), ((-130, -20), (-90, -40), (-50, -12), (-10, -38)), ((10, -108), (50, -80), (90, -104), (120, -70)),
                             ((20, -50), (60, -24), (100, -48), (128, -18)), ((-60, 20), (-20, 4), (20, 22), (60, 8)))):
        traco(ctx, list(pts), 3.6, seed + 10 + i, 0.6, False)
    # cerebelo (atras e embaixo, lado direito do desenho)
    cx, cy = 118, 52
    if brilho > 0.02:
        for r_, a in ((96, 0.10), (78, 0.16), (62, 0.24)):
            _elipse(ctx, cx, cy, r_ * 1.05, r_ * 0.72, "#FFD23F", a * brilho * (0.8 + 0.2 * pulso))
    cb = [(cx - 54, cy - 8), (cx - 46, cy - 36), (cx, cy - 46), (cx + 48, cy - 36), (cx + 64, cy - 4), (cx + 40, cy + 30), (cx - 10, cy + 40), (cx - 46, cy + 26)]
    cor = mix(hexc("#B87AB0"), hexc("#FFB830"), brilho)
    lav(ctx, cb, cor, seed + 30, 0.95, k, amp=2, borda=1, op=False); contorno(ctx, cb, 4.6, seed + 31)
    for j in range(5):
        y = cy - 30 + j * 14
        traco(ctx, [(cx - 44 + abs(j - 2) * 4, y), (cx + 54 - abs(j - 2) * 6, y + 2)], 3, seed + 40 + j, 0.7, False)
    lav(ctx, [(60, 40), (84, 40), (88, 100), (66, 104)], "#E58A7E", seed + 50, 0.9, k, amp=2, borda=1, op=False)                 # tronco


def desenha_cerebro_aq(ctx, st, t, pal, seed):
    """Balao de pensamento com cerebro (origem: centro). `cerebelo` 0 a 1 (brilho do cerebelo), `seta` 0 a 1 (seta 'toque chegando' vinda da esquerda),
    `carimbo` 0 a 1 (carimbo vermelho CANCELADO em forma de X no circulo, bate no cerebelo)."""
    k = _espalha(t, 0.0, 0.6); br = _c01(st.get("cerebelo", 0.0)); se = _c01(st.get("seta", 0.0)); ca = _c01(st.get("carimbo", 0.0))
    ctx.save(); OPAC = A.OPACO if hasattr(A, "OPACO") else None
    bal = [(-300, -20), (-280, -160), (-170, -230), (0, -245), (170, -230), (290, -150), (300, -20), (270, 110), (170, 190), (0, 205), (-170, 190), (-270, 110)]
    mancha(ctx, 0, -20, 320, 230, "#FFFFFF", seed + 1, 0.98, k, grao=False)
    lav(ctx, bal, "#F4EFE4", seed + 2, 0.6, k, amp=3, borda=1, op=False); contorno(ctx, bal, 5.4, seed + 3)
    for i, (bx, by, br_) in enumerate(((190, 240, 30), (240, 300, 20), (270, 345, 12))):                                          # bolinhas do pensamento, rumo a cabeca (direita-baixo)
        _elipse(ctx, bx, by, br_, br_, "#F4EFE4", 0.95)
        ctx.set_source_rgba(*NANQ, 0.9); ctx.set_line_width(4); ctx.arc(bx, by, br_, 0, math.tau); ctx.stroke()
    pulso = 0.5 + 0.5 * math.sin(t * 9)
    ctx.save(); ctx.translate(-10, -30); _cerebro(ctx, k, seed + 10, br, pulso); ctx.restore()
    # seta 'toque chegando': vem da esquerda e bate no cerebelo (cerebelo em ~ (108, 22) no balao)
    if se > 0.01:
        x1 = -250 + (118 - -250 - 90) * se
        ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-250, 66); ctx.line_to(x1, 66 - 40 * se); ctx.set_source_rgba(0.85, 0.28, 0.25, 0.95); ctx.set_line_width(14); ctx.stroke()
        ctx.move_to(x1, 66 - 40 * se); ctx.line_to(x1 - 22, 66 - 40 * se - 16); ctx.line_to(x1 - 22, 66 - 40 * se + 16); ctx.close_path(); ctx.fill()
        ctx.restore()
    if ca > 0.01:
        s = 0.6 + 0.4 * min(1.0, ca * 1.4) ; rot = -0.22
        ctx.save(); ctx.translate(108, 20); ctx.rotate(rot); ctx.scale(s, s)
        _elipse(ctx, 0, 0, 74, 74, "#D9473F", 0.30 * ca)
        ctx.set_source_rgba(0.85, 0.28, 0.25, 0.95 * ca); ctx.set_line_width(10); ctx.arc(0, 0, 66, 0, math.tau); ctx.stroke()
        for sg in (-1, 1):
            ctx.move_to(-38, -38 * sg); ctx.line_to(38, 38 * sg)
        ctx.set_line_width(12); ctx.stroke()
        ctx.restore()
    ctx.restore()
    return {"corpo": (-310, -250, 310, 205)}


OBJETOS = {k[8:]: LA._opaco(v) for k, v in list(globals().items()) if k.startswith("desenha_")}
OBJETOS["cerebro_aq"] = globals()["desenha_cerebro_aq"]          # balao com fundo proprio e transparencia (mesmo padrao de luz/efeito)
BASE_SOMBRA = {"robo_cocega": (0, 60), "mesinha_aq": (0, 210), "cerebro_aq": (0, 0)}
