"""Objetos de PAPEL RECORTADO para o M de 17/12 (elfo na prateleira: fofo ou vigilancia). Registrados em papel_recortado.py (PE.OBJETOS / PE.BASE_SOMBRA).
Origem no CENTRO da base; altura nativa em px de mundo (escala 1,0) na docstring. Sem texto desenhado. Elfo GENERICO de feltro (sem gola branca nem roupa vermelha do produto).
Objetos: elfo_papel, binoculo_papel, bandeja_farinha, mesa_centro_papel, estante_papel, mapa_eua_papel, relogio_papel, sofa_papel."""
import math
from estilos.comum import papel, hexc, mix, escurece, clareia
from estilo import pts_elipse


def R(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def P(ctx, pts, cor, seed=1, off=(4, 6), alpha=0.28, amp=0, suave=False, **kw):
    return papel(ctx, pts, cor, seed, off=off, alpha=alpha, amp=amp, suave=suave, **kw)


def _binoculo(ctx, x, y, seed, s=1.0):
    for dx in (-13, 13):
        P(ctx, R(x + dx * s - 10 * s, y - 20 * s, x + dx * s + 10 * s, y + 20 * s), "#3A3F4A", seed + dx, off=(2, 3), alpha=0.25)
        P(ctx, pts_elipse(x + dx * s, y + 20 * s, 11 * s, 7 * s, 10), "#8FD3E8", seed + dx + 1, off=(0, 0), alpha=0, borda=False, suave=True)
    P(ctx, R(x - 6 * s, y - 8 * s, x + 6 * s, y + 4 * s), "#C8323C", seed + 5, off=(1, 2), alpha=0.2)


def binoculo_papel(ctx, st, t, pal, seed):
    """Binoculo de brinquedo (vermelho e cinza). Altura nativa 50 px (largura 56); origem no centro."""
    _binoculo(ctx, 0, 0, seed, 1.0)
    return {"corpo": (-28, -22, 28, 28)}


def elfo_papel(ctx, st, t, pal, seed):
    """Elfo generico de feltro: gorro verde redondo com pompom lime, roupa listrada verde e mostarda, cachecol mostarda. Altura nativa 170 px (largura 90).
    binoculo=True: olha por um binoculo de brinquedo; deitado=True (anjo de neve): deitado de costas, bracos e pernas abertos, altura 60 px, largura 150."""
    verde, mos, lime, pele = "#2F7D4F", "#E3A82B", "#A7D948", "#F2C9A0"
    if st.get("deitado"):
        P(ctx, R(-34, -34, 34, 0), verde, seed, off=(3, 4), alpha=0.25)
        for k in range(3):
            P(ctx, R(-34 + 12 + k * 22 - 6, -34, -34 + 12 + k * 22 + 6, 0), mos, seed + k, off=(0, 0), alpha=0, borda=False)
        for sx in (-1, 1):
            P(ctx, [(sx * 30, -28), (sx * 78, -48), (sx * 82, -34), (sx * 34, -8)], verde, seed + 5 + sx, off=(2, 3), alpha=0.2)
            P(ctx, [(sx * 18, -2), (sx * 44, 22), (sx * 32, 28), (sx * 8, 4)], "#3A4B7A", seed + 8 + sx, off=(2, 3), alpha=0.2)
        P(ctx, pts_elipse(0, -50, 24, 22, 18), pele, seed + 9, off=(2, 3), alpha=0.25, suave=True)
        P(ctx, [(-24, -56), (0, -92), (24, -56)], verde, seed + 10, off=(2, 3), alpha=0.25)
        P(ctx, pts_elipse(0, -94, 8, 8, 10), lime, seed + 11, off=(1, 2), alpha=0.2, suave=True)
        P(ctx, pts_elipse(-8, -52, 3, 3, 8), "#2B2B3A", seed + 12, off=(0, 0), alpha=0, borda=False, suave=True)
        P(ctx, pts_elipse(8, -52, 3, 3, 8), "#2B2B3A", seed + 13, off=(0, 0), alpha=0, borda=False, suave=True)
        return {"corpo": (-84, -96, 84, 28)}
    P(ctx, R(-26, -62, -6, 0), "#3A4B7A", seed + 1, off=(2, 3), alpha=0.22)
    P(ctx, R(6, -62, 26, 0), "#3A4B7A", seed + 2, off=(2, 3), alpha=0.22)
    P(ctx, R(-38, -12, -4, 2), "#7A4B2A", seed + 3, off=(1, 2), alpha=0.2)
    P(ctx, R(4, -12, 38, 2), "#7A4B2A", seed + 4, off=(1, 2), alpha=0.2)
    P(ctx, R(-34, -112, 34, -52), verde, seed + 5, off=(3, 4), alpha=0.28)
    for k in range(3):
        P(ctx, R(-34, -104 + k * 18, 34, -96 + k * 18), mos, seed + 6 + k, off=(0, 0), alpha=0, borda=False)
    P(ctx, [(-34, -112), (34, -112), (30, -100), (-30, -100)], mos, seed + 9, off=(2, 3), alpha=0.25)         # cachecol
    P(ctx, R(30, -110, 42, -80), mos, seed + 10, off=(1, 2), alpha=0.2)
    if st.get("binoculo"):
        for sx in (-1, 1):
            P(ctx, [(sx * 30, -104), (sx * 14, -128), (sx * 6, -120), (sx * 22, -98)], verde, seed + 11 + sx, off=(1, 2), alpha=0.2)
    else:
        for sx in (-1, 1):
            P(ctx, [(sx * 30, -104), (sx * 54, -84), (sx * 46, -74), (sx * 28, -92)], verde, seed + 11 + sx, off=(1, 2), alpha=0.2)
    P(ctx, pts_elipse(0, -128, 26, 24, 18), pele, seed + 14, off=(2, 3), alpha=0.25, suave=True)
    if st.get("binoculo"):
        _binoculo(ctx, 0, -128, seed + 20, 0.9)
    else:
        for ex in (-9, 9):
            P(ctx, pts_elipse(ex, -130, 3.2, 3.2, 8), "#2B2B3A", seed + 15, off=(0, 0), alpha=0, borda=False, suave=True)
        P(ctx, [(-8, -118), (0, -113), (8, -118)], "#C8323C", seed + 16, off=(0, 0), alpha=0, borda=False)
    P(ctx, [(-30, -142), (0, -176), (30, -142), (22, -148), (0, -160), (-22, -148)], verde, seed + 17, off=(2, 3), alpha=0.25)
    P(ctx, [(-32, -142), (32, -142), (28, -150), (-28, -150)], verde, seed + 18, off=(2, 3), alpha=0.25)
    P(ctx, pts_elipse(0, -172, 9, 9, 10), lime, seed + 19, off=(1, 2), alpha=0.2, suave=True)
    return {"corpo": (-42, -180, 42, 2)}


def bandeja_farinha(ctx, st, t, pal, seed):
    """Bandeja de papel com farinha branca. anjo (0 a 1) = quanto da marca do anjo de neve aparece. Altura nativa 26 px (largura 220)."""
    P(ctx, R(-110, -22, 110, 0), "#B9C3CC", seed, off=(3, 5), alpha=0.28)
    P(ctx, pts_elipse(0, -20, 100, 9, 24), "#FFFFFF", seed + 1, off=(0, 0), alpha=0.1, borda=False, suave=True)
    a = float(st.get("anjo", 0))
    if a > 0:
        c = "#D9E4EC"
        P(ctx, pts_elipse(0, -20, 14 * a, 6 * a, 12), c, seed + 2, off=(0, 0), alpha=0, borda=False, suave=True)
        for sx in (-1, 1):
            P(ctx, [(sx * 6, -20), (sx * 70 * a, -23), (sx * 70 * a, -17)], c, seed + 3, off=(0, 0), alpha=0, borda=False)
    return {"corpo": (-110, -24, 110, 0)}


def mesa_centro_papel(ctx, st, t, pal, seed):
    """Mesa de centro de madeira de papel com tampo e 2 pernas. Altura nativa 190 px (largura 330); tampo em y=-190."""
    P(ctx, R(-150, -170, -126, 0), "#7A4B2A", seed, off=(3, 3), alpha=0.25)
    P(ctx, R(126, -170, 150, 0), "#7A4B2A", seed + 1, off=(3, 3), alpha=0.25)
    P(ctx, R(-150, -92, 150, -76), "#8A5A33", seed + 2, off=(2, 4), alpha=0.2)
    P(ctx, R(-165, -190, 165, -164), "#A8693A", seed + 3, off=(4, 6), alpha=0.3)
    return {"corpo": (-165, -190, 165, 0)}


def estante_papel(ctx, st, t, pal, seed):
    """Estante alta de papel: 4 prateleiras, livros coloridos, guirlanda de pinheiro no topo. Altura nativa 760 px (largura 300); tampo em y=-760."""
    P(ctx, R(-150, -760, 150, 0), "#8A5A33", seed, off=(7, 8), alpha=0.3)
    cores = ["#C8323C", "#2F7D4F", "#E3A82B", "#3A4B7A", "#7A3FA0", "#F2994A"]
    for k in range(4):
        y1 = -40 - k * 170
        P(ctx, R(-136, y1 - 150, 136, y1), "#5E3C20", seed + 1 + k, off=(0, 0), alpha=0, borda=False)
        x = -128
        for i in range(11):
            w = 18 + (i * 7 + k * 5) % 9
            h = 100 + (i * 13 + k * 17) % 40
            if k == 3 and 4 <= i <= 6:
                x += w; continue
            P(ctx, R(x, y1 - h, x + w - 2, y1), cores[(i + k) % 6], seed + 10 + i + k * 11, off=(1, 2), alpha=0.2)
            x += w
        P(ctx, R(-140, y1, 140, y1 + 12), "#A8693A", seed + 40 + k, off=(0, 4), alpha=0.25)
    for i in range(9):
        px = -140 + i * 35
        P(ctx, [(px - 16, -758), (px, -778 - (i % 2) * 6), (px + 16, -758), (px, -738)], "#2F8D4B", seed + 60 + i, off=(1, 3), alpha=0.18, borda=False)
    for i in (1, 4, 7):
        P(ctx, pts_elipse(-140 + i * 35, -756, 6, 6, 8), "#C8323C", seed + 70 + i, off=(0, 0), alpha=0, borda=False, suave=True)
    return {"corpo": (-150, -780, 150, 0)}


_EUA = [(-250, -150), (-200, -190), (-110, -180), (-20, -190), (60, -170), (130, -175), (190, -200), (225, -150), (250, -110), (220, -60), (190, -40), (170, 20),
        (140, 40), (120, 10), (60, -10), (20, 30), (-30, 40), (-90, -5), (-150, -30), (-210, -60), (-245, -100)]


def mapa_eua_papel(ctx, st, t, pal, seed):
    """Mapa de papel dos EUA (silhueta simplificada) com 50 bolinhas = estados. u (0 a 1) revela as bolinhas: as 31 primeiras roxas (assustador),
    depois 15 mostarda (fofo), 4 cinza. Altura nativa 260 px (largura 500); origem = centro (parede=True)."""
    P(ctx, R(-270, -150, 270, 128), "#F6EAD0", seed, off=(5, 7), alpha=0.28)
    P(ctx, [(x, y + 20) for x, y in _EUA], "#CDE7D6", seed + 1, off=(2, 3), alpha=0.2)
    u = float(st.get("u", 1.0))
    n = int(round(50 * u))
    k = 0
    for r in range(5):
        for c in range(10):
            if k >= 50:
                break
            cx, cy = -190 + c * 42 + (r % 2) * 18, -118 + r * 50
            if k < n:
                cor = "#7A3FA0" if k < 31 else ("#E3A82B" if k < 46 else "#9AA3B5")
                P(ctx, pts_elipse(cx, cy, 15, 15, 12), cor, seed + 3 + k, off=(1, 2), alpha=0.2, suave=True)
            else:
                P(ctx, pts_elipse(cx, cy, 9, 9, 10), "#E4D9BE", seed + 3 + k, off=(0, 0), alpha=0, borda=False, suave=True)
            k += 1
    return {"corpo": (-270, -150, 270, 128)}


def relogio_papel(ctx, st, t, pal, seed):
    """Relogio de parede de papel marcando `hora`:`min` (padrao 3:00). Altura nativa 130 px (largura 130); origem = centro (parede=True)."""
    import cairo
    P(ctx, pts_elipse(0, 0, 65, 65, 28), "#7A4B2A", seed, off=(4, 6), alpha=0.3, suave=True)
    P(ctx, pts_elipse(0, 0, 54, 54, 28), "#FFF6DC", seed + 1, off=(0, 0), alpha=0.1, borda=False, suave=True)
    for k in range(12):
        a = k * math.pi / 6
        P(ctx, pts_elipse(math.sin(a) * 45, -math.cos(a) * 45, 3, 3, 6), "#3A2B2B", seed + 2 + k, off=(0, 0), alpha=0, borda=False, suave=True)
    h, m = float(st.get("hora", 3)), float(st.get("min", 0))
    for ang, ln, w in (((h % 12 + m / 60) * math.pi / 6, 28, 7), (m * math.pi / 30, 42, 5)):
        ctx.save(); ctx.set_source_rgb(0.2, 0.15, 0.15); ctx.set_line_width(w); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(0, 0); ctx.line_to(math.sin(ang) * ln, -math.cos(ang) * ln); ctx.stroke(); ctx.restore()
    return {"corpo": (-65, -65, 65, 65)}


def sofa_papel(ctx, st, t, pal, seed):
    """Sofa de papel (costas, assento, 2 bracos, 2 almofadas). Altura nativa 300 px (largura 640); origem = centro da base."""
    cor = st.get("cor", "#3A7F8F")
    P(ctx, R(-300, -300, 300, -90), cor, seed, off=(5, 7), alpha=0.3)
    P(ctx, R(-340, -190, -270, 0), escurece(hexc(cor), 0.12), seed + 1, off=(3, 4), alpha=0.28)
    P(ctx, R(270, -190, 340, 0), escurece(hexc(cor), 0.12), seed + 2, off=(3, 4), alpha=0.28)
    P(ctx, R(-280, -130, 280, -20), clareia(hexc(cor), 0.08), seed + 3, off=(0, 5), alpha=0.28)
    P(ctx, R(-2, -128, 2, -22), escurece(hexc(cor), 0.2), seed + 4, off=(0, 0), alpha=0, borda=False)
    for sx, c2 in ((-1, "#E3A82B"), (1, "#C8323C")):
        P(ctx, [(sx * 190 - 40, -140), (sx * 190 + 40, -140), (sx * 190 + 34, -230), (sx * 190 - 34, -230)], c2, seed + 5 + sx, off=(2, 3), alpha=0.22)
    return {"corpo": (-340, -300, 340, 0)}


OBJETOS = {"elfo_papel": elfo_papel, "binoculo_papel": binoculo_papel, "bandeja_farinha": bandeja_farinha, "mesa_centro_papel": mesa_centro_papel,
           "estante_papel": estante_papel, "mapa_eua_papel": mapa_eua_papel, "relogio_papel": relogio_papel, "sofa_papel": sofa_papel}
BASE_SOMBRA = {"elfo_papel": (0, 34), "bandeja_farinha": (0, 100), "mesa_centro_papel": (0, 160), "estante_papel": (0, 140), "sofa_papel": (0, 300)}


def risco_farinha(ctx, st, t, pal, seed):
    """Risco de farinha branca (na manga da mae). Altura nativa 46 px (largura 14); origem = centro (parede=True)."""
    P(ctx, [(-5, -23), (7, -20), (5, 4), (8, 22), (-4, 23), (-7, 2)], "#FFFFFF", seed, off=(1, 1), alpha=0.12, amp=0.8)
    return {"corpo": (-8, -23, 8, 23)}


def bloquinho_papel(ctx, st, t, pal, seed):
    """Bloquinho de anotacoes de papel (capa mostarda, folha com linhas). Altura nativa 40 px (largura 30); origem = centro (parede=True)."""
    P(ctx, R(-15, -20, 15, 20), "#E3A82B", seed, off=(2, 2), alpha=0.25)
    P(ctx, R(-12, -16, 12, 17), "#FFFFFF", seed + 1, off=(0, 0), alpha=0.08, borda=False)
    for k in range(4):
        P(ctx, R(-9, -11 + k * 7, 9, -9.5 + k * 7), "#9AA3B5", seed + 2 + k, off=(0, 0), alpha=0, borda=False)
    return {"corpo": (-15, -20, 15, 20)}


OBJETOS.update({"risco_farinha": risco_farinha, "bloquinho_papel": bloquinho_papel})
