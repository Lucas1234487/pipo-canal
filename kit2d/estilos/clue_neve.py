"""Estilo clue_neve (série "Spot the clue", clue-01, 12/12): o quadro_investigacao + as peças do caso da torta na neve.
Lugares (cena["lugar"], palavra antes dos ":"): janela | cozinha_caso | polaroide | mural_caso.
  janela: close FIXO da janela da cozinha com a entrada coberta de neve lisa, carro e pá com capuz de neve. O desenho é o mesmo às 20h e às 21h
          (a pista é essa); só muda cena["neve_ate"] (s): flocos caindo até esse instante (ausente = nada cai).
  polaroide: depoimento; cena["quem"] = A | B | C. mural_caso: cena["cheio"] = True preenche as 3 fotos.
Parte 2 (fila/2026-12-13_C) reusa as mesmas peças. Posições fixas em px de mundo (câmera zoom 1) para janela/mural."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, papel, hexc
from estilos.quadro_investigacao import (PALETA, FONTE, TRILHA, SFX, ACESSORIO_PIPO, OBJETOS as _OBJ, BASE_SOMBRA as _BASE, _cortica, _madeira, _pino)
from estilo import texto, INK

COR = {"A": "#2EAD6B", "B": "#F28C28", "C": "#3A7BE0"}
JX0, JY0, JX1, JY1 = 270, 307, 1026, 1190       # vidro + moldura da janela (mundo)
BALCAO_Y = 1345                                  # tampo do balcão da cena da janela


def _ret(ctx, x0, y0, x1, y1, cor, a=1.0):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()


def _poli(ctx, pts, cor, contorno=None, lw=4, a=1.0):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*hexc(cor), a)
    if contorno:
        ctx.fill_preserve(); ctx.set_source_rgb(*hexc(contorno)); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    else:
        ctx.fill()


def _elip(ctx, x, y, rx, ry, cor, a=1.0, contorno=None, lw=4):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore()
    ctx.set_source_rgba(*hexc(cor), a)
    if contorno:
        ctx.fill_preserve(); ctx.set_source_rgb(*hexc(contorno)); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()


def _linha(ctx, pts, cor, lw, a=1.0):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgba(*hexc(cor), a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def _brilho(ctx, x, y, r, cor, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r); c = hexc(cor)
    g.add_color_stop_rgba(0, *c, a); g.add_color_stop_rgba(1, *c, 0); ctx.arc(x, y, r, 0, math.tau); ctx.set_source(g); ctx.fill()


# ------------------------------------------------------------------ vista da janela (a pista)
def _vista(ctx):
    """O que se vê pela janela. SEM tempo e SEM hora: 20h e 21h são o mesmo desenho. Neve lisa: nenhuma marca no chão da entrada."""
    x0, y0, x1, y1 = JX0, JY0, JX1, JY1
    K.gradiente_v(ctx, y0, 640, "#14213D", "#3D5A86")
    _ret(ctx, x0, 640, x1, y1, "#DCE8F7")
    _elip(ctx, 400, 405, 34, 34, "#F6F1D5")
    # casa vizinha e pinheiros no horizonte
    _poli(ctx, [(560, 645), (560, 560), (625, 510), (690, 560), (690, 645)], "#25324D")
    _poli(ctx, [(550, 565), (625, 505), (700, 565), (690, 575), (625, 528), (560, 575)], "#F2F7FF")
    _ret(ctx, 596, 578, 628, 612, "#FFC857")
    for px, h in ((300, 150), (356, 105), (730, 120)):
        for k in range(3):
            yy = 648 - k * h * 0.27
            _poli(ctx, [(px - 46 + k * 9, yy), (px, yy - h * 0.48), (px + 46 - k * 9, yy)], "#1E3A3A")
    _linha(ctx, [(x0, 648), (x1, 648)], "#AFC3E0", 4)
    # entrada da garagem: a MESMA neve funda do quintal (sem banco nem borda, que leriam como caminho já limpo); só os postes marcam onde ela é
    g = cairo.LinearGradient(0, 648, 0, y1); g.add_color_stop_rgb(0, *hexc("#CFDEF3")); g.add_color_stop_rgb(1, *hexc("#F7FAFF"))
    ctx.rectangle(x0, 650, x1 - x0, y1 - 650); ctx.set_source(g); ctx.fill()
    for px, py, h in ((452, 862, 62), (384, 1035, 88), (744, 862, 62), (772, 1035, 88)):       # postes com capuz, a base afundada na neve
        _ret(ctx, px - 7, py - h, px + 7, py, "#6B4A2B"); _elip(ctx, px, py - h, 17, 11, "#FFFFFF", contorno="#8FA9D4", lw=3)
        _elip(ctx, px, py, 24, 9, "#F1F6FF")
    # carro estacionado, coberto de neve lisa (ao fundo, à esquerda)
    cx, cy = 590, 752                                                        # no meio da entrada, longe da faixa lisa de baixo
    _elip(ctx, cx + 4, cy + 4, 118, 18, "#8FA9D4", 0.7)
    _poli(ctx, [(cx - 108, cy - 8), (cx - 102, cy - 56), (cx - 62, cy - 64), (cx - 38, cy - 106), (cx + 46, cy - 106), (cx + 74, cy - 64), (cx + 108, cy - 52), (cx + 108, cy - 8)], "#8E2F3C", "#1E1A22", 4)
    _poli(ctx, [(cx - 50, cy - 64), (cx - 30, cy - 92), (cx + 38, cy - 92), (cx + 58, cy - 64)], "#9FC3D9")
    for dx in (-64, 66):
        _elip(ctx, cx + dx, cy - 6, 25, 25, "#1E1A22")
    _poli(ctx, [(cx - 48, cy - 102), (cx - 36, cy - 130), (cx + 6, cy - 137), (cx + 46, cy - 128), (cx + 58, cy - 100), (cx + 8, cy - 108)], "#FFFFFF", "#8FA9D4", 3)
    _elip(ctx, cx - 84, cy - 62, 30, 13, "#FFFFFF"); _elip(ctx, cx + 90, cy - 56, 26, 12, "#FFFFFF")
    # neve funda engolindo o terço de baixo das rodas
    ctx.move_to(cx - 150, cy + 26); ctx.curve_to(cx - 125, cy - 2, cx - 95, cy + 6, cx - 66, cy + 1)
    ctx.curve_to(cx - 30, cy - 6, cx + 30, cy + 8, cx + 66, cy + 1); ctx.curve_to(cx + 100, cy - 6, cx + 128, cy + 4, cx + 152, cy + 28)
    ctx.curve_to(cx + 60, cy + 44, cx - 60, cy + 44, cx - 150, cy + 26); ctx.close_path(); ctx.set_source_rgb(*hexc("#E4EDFA")); ctx.fill()
    # varanda à direita: parede escura, lâmpada, piso e corrimão
    _ret(ctx, 796, y0, x1, y1, "#43242A")
    for yy in range(int(y0) + 40, y1, 62):
        _linha(ctx, [(796, yy), (x1, yy)], "#2C161C", 4)
    _ret(ctx, 780, y0, 806, y1, "#6B4A2B")
    _brilho(ctx, 975, 420, 200, "#FFD27A", 0.55); _elip(ctx, 975, 410, 22, 28, "#FFE2A0", contorno="#1E1A22")
    _ret(ctx, 640, 1100, x1, y1, "#7A5232"); _linha(ctx, [(640, 1100), (x1, 1100)], "#FFFFFF", 16)
    for px in (660, 720, 990):
        _ret(ctx, px - 9, 960, px + 9, 1100, "#B07A4A")
    _ret(ctx, 645, 945, x1, 972, "#C28B57"); _linha(ctx, [(648, 943), (x1, 943)], "#FFFFFF", 15)
    _elip(ctx, 828, 1126, 42, 10, "#2C161C", 0.55)                                    # sombra de contato do cabo no piso
    # a PÁ: encostada no corrimão, lâmina para cima, capuz de neve fofa intacto
    _linha(ctx, [(838, 1122), (896, 690)], "#1E1A22", 34); _linha(ctx, [(838, 1122), (896, 690)], "#E0A95C", 24)
    _linha(ctx, [(815, 1118), (866, 1128)], "#1E1A22", 28); _linha(ctx, [(815, 1118), (866, 1128)], "#C0392B", 18)
    _linha(ctx, [(890, 733), (900, 668)], "#1E1A22", 46); _linha(ctx, [(890, 733), (900, 668)], "#AEB8C4", 34)
    ctx.save(); ctx.translate(904, 640); ctx.rotate(math.radians(7))
    _poli(ctx, [(-82, -64), (82, -64), (72, 62), (-72, 62)], "#E23B33", "#1E1A22", 7)
    _linha(ctx, [(-40, -30), (-35, 44)], "#FF7A66", 9); _linha(ctx, [(40, -30), (35, 44)], "#A82822", 9)
    # capuz
    ctx.move_to(-96, -52); ctx.curve_to(-104, -98, -62, -112, -40, -104); ctx.curve_to(-22, -142, 34, -140, 46, -108)
    ctx.curve_to(78, -118, 106, -90, 96, -54); ctx.curve_to(70, -38, 54, -60, 30, -48); ctx.curve_to(8, -36, -14, -62, -40, -48); ctx.curve_to(-62, -34, -82, -40, -96, -52)
    ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#5C7FB8")); ctx.set_line_width(6); ctx.stroke()
    _linha(ctx, [(-64, -68), (-20, -62), (20, -70)], "#BFD2F0", 7)
    ctx.restore()


def _flocos(ctx, t, ate):
    a = max(0.0, min(1.0, (ate - t) / 0.35))
    if a <= 0:
        return
    for i in range(90):
        x = JX0 + (i * 137.5) % (JX1 - JX0); y = JY0 + (i * 211.3 + t * (150 + i % 5 * 30)) % (JY1 - JY0)
        _elip(ctx, x + 8 * math.sin(t * 2 + i), y, 5 + i % 3, 5 + i % 3, "#FFFFFF", 0.9 * a)


def fundo_janela(ctx, t, cena):
    _ret(ctx, -MARG, -MARG, W + MARG, H + MARG, "#C9843F")          # parede quente da cozinha
    for i in range(-1, 14):
        _ret(ctx, i * 90, -MARG, i * 90 + 44, H + MARG, "#FFFFFF", 0.07)
    _brilho(ctx, 150, 250, 700, "#FFD27A", 0.35)
    ctx.save(); ctx.rectangle(JX0, JY0, JX1 - JX0, JY1 - JY0); ctx.clip()
    _vista(ctx)
    if cena.get("neve_ate") is not None:
        _flocos(ctx, t, cena["neve_ate"])
    _poli(ctx, [(JX0, JY0), (JX0 + 190, JY0), (JX0, JY0 + 330)], "#FFFFFF", a=0.07)
    ctx.restore()
    for x0, y0, x1, y1 in ((JX0 - 26, JY0 - 26, JX1 + 26, JY0), (JX0 - 26, JY0, JX0, JY1), (JX1, JY0, JX1 + 26, JY1)):
        _ret(ctx, x0, y0, x1, y1, "#FFF6E6")
    ctx.rectangle(JX0 - 26, JY0 - 26, JX1 - JX0 + 52, JY1 - JY0 + 26); ctx.set_source_rgb(*hexc("#5A3B22")); ctx.set_line_width(7); ctx.stroke()
    # parapeito
    papel(ctx, [(JX0 - 52, JY1), (JX1 + 52, JY1), (JX1 + 52, JY1 + 46), (JX0 - 52, JY1 + 46)], "#FFF6E6", 4, off=(8, 14), alpha=0.35, amp=0, suave=False, grao=0.2)
    # balcão da frente é desenhado em pos_camada (por cima das pernas de quem está atrás)


def _balcao(ctx):
    _ret(ctx, -MARG, BALCAO_Y, W + MARG, BALCAO_Y + 48, "#E4DBCB")
    _linha(ctx, [(-MARG, BALCAO_Y), (W + MARG, BALCAO_Y)], "#1E1A22", 6)
    _ret(ctx, -MARG, BALCAO_Y + 48, W + MARG, H + MARG, "#5C3A24")
    _linha(ctx, [(-MARG, BALCAO_Y + 48), (W + MARG, BALCAO_Y + 48)], "#1E1A22", 6)
    for k in range(4):
        x = 20 + k * 270
        ctx.rectangle(x, BALCAO_Y + 90, 240, 460); ctx.set_source_rgba(0.1, 0.04, 0.02, 0.45); ctx.set_line_width(6); ctx.stroke()
        _elip(ctx, x + 205, BALCAO_Y + 180, 12, 12, "#E0B020")


# ------------------------------------------------------------------ cozinha do caso (plano geral; piso em y 1150 para caber sob os pés)
def fundo_cozinha_caso(ctx, t, cena):
    chao = 1150
    _ret(ctx, -MARG, -MARG, W + MARG, chao, "#B8733A")
    for i in range(-1, 14):
        _ret(ctx, i * 90, -MARG, i * 90 + 44, chao, "#FFFFFF", 0.06)
    # janela pequena (só como lugar): noite de neve lá fora
    x0, y0, x1, y1 = 420, 360, 690, 660
    _ret(ctx, x0 - 18, y0 - 18, x1 + 18, y1 + 18, "#FFF6E6")
    _ret(ctx, x0, y0, x1, y1, "#27406B")
    _ret(ctx, x0, y1 - 80, x1, y1, "#DCE8F7"); _elip(ctx, x0 + 60, y0 + 60, 22, 22, "#F6F1D5")
    _linha(ctx, [((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], "#FFF6E6", 10)
    _ret(ctx, x0 - 34, y1 + 16, x1 + 34, y1 + 40, "#FFF6E6")
    # geladeira à esquerda, armário e prateleira à direita
    papel(ctx, [(-20, 460), (190, 460), (190, chao + 10), (-20, chao + 10)], "#E9EEF0", 2, off=(10, 14), alpha=0.35, amp=0, suave=False, grao=0.2)
    _linha(ctx, [(-20, 700), (190, 700)], "#1E1A22", 5); _linha(ctx, [(160, 540), (160, 650)], "#1E1A22", 14); _linha(ctx, [(160, 750), (160, 920)], "#1E1A22", 14)
    for px, py, c in ((60, 530, "#E23B33"), (100, 800, "#3A7BE0")):
        _elip(ctx, px, py, 18, 18, c, contorno="#1E1A22")
    papel(ctx, [(800, 330), (W + 20, 330), (W + 20, 640), (800, 640)], "#6B4527", 3, off=(10, 14), alpha=0.35, amp=0, suave=False, grao=0.3)
    _linha(ctx, [(950, 340), (950, 630)], "#3B2416", 7)
    for px in (915, 985):
        _elip(ctx, px, 560, 11, 11, "#E0B020")
    _linha(ctx, [(760, 800), (W + 20, 800)], "#6B4527", 22)
    for px, c, h in ((820, "#C0392B", 90), (900, "#2EAD6B", 66), (985, "#F2D16B", 80)):
        ctx.rectangle(px - 30, 790 - h, 60, h); ctx.set_source_rgb(*hexc(c)); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#1E1A22")); ctx.set_line_width(4); ctx.stroke()
    # piso de madeira
    _ret(ctx, -MARG, chao, W + MARG, H + MARG, "#8E5A34")
    _linha(ctx, [(-MARG, chao), (W + MARG, chao)], "#3B2416", 12)
    for k in range(1, 9):
        y = chao + (k ** 1.35) * 46
        _linha(ctx, [(-MARG, y), (W + MARG, y)], "#5C3A24", 4)
    _brilho(ctx, 540, 250, 900, "#FFC56B", 0.3)


# ------------------------------------------------------------------ depoimentos
def _aspas(ctx, x, y, s, fecha=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if fecha else s, -s if fecha else s)
    for dx in (0, 78):
        _elip(ctx, dx, 20, 30, 30, "#C0392B")
        ctx.move_to(dx - 30, 20); ctx.curve_to(dx - 30, -30, dx - 2, -52, dx + 30, -58); ctx.curve_to(dx + 8, -36, dx + 2, -18, dx + 6, -8)
        ctx.close_path(); ctx.set_source_rgb(*hexc("#C0392B")); ctx.fill()
    ctx.restore()


def fundo_polaroide(ctx, t, cena):
    """rect = [x0, y0, x1, y1] da moldura em px de mundo; chao = y dos pés dentro da foto."""
    _quadro(ctx)
    x0, y0, x1, y1 = cena["rect"]; chao = cena["chao"]; q = cena.get("quem", "A")
    papel(ctx, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "#F7F3E8", 3, off=(14, 20), alpha=0.45, amp=0, suave=False, grao=0.3)
    ix0, iy0, ix1, iy1 = x0 + 30, y0 + 30, x1 - 30, y1 - 70
    ctx.save(); ctx.rectangle(ix0, iy0, ix1 - ix0, iy1 - iy0); ctx.clip()
    if q == "A":
        K.gradiente_v(ctx, iy0, chao - 90, "#14213D", "#3D5A86")
        _ret(ctx, ix0, chao - 90, ix1, iy1, "#DCE8F7")
        _elip(ctx, ix0 + 130, iy0 + 120, 40, 40, "#F6F1D5")
        _elip(ctx, ix1 - 90, chao - 20, 150, 60, "#FFFFFF"); _elip(ctx, ix0 + 80, chao - 10, 120, 50, "#FFFFFF")
    elif q == "B":
        _ret(ctx, ix0, iy0, ix1, iy1, "#8C5A78")
        for i in range(12):
            _ret(ctx, ix0 + i * 80, iy0, ix0 + i * 80 + 34, chao - 70, "#FFFFFF", 0.07)
        _poli(ctx, [(ix0, iy0), (ix1, iy0), (ix1, iy0 + 60), ((ix0 + ix1) / 2, iy0 + 10), (ix0, iy0 + 60)], "#4A2E45")
        _ret(ctx, ix0 + 70, iy0 + 120, ix0 + 260, iy0 + 330, "#22345C"); _linha(ctx, [(ix0 + 165, iy0 + 120), (ix0 + 165, iy0 + 330)], "#F7F3E8", 10)
        _ret(ctx, ix1 - 200, iy0 + 110, ix1 - 50, chao - 70, "#6B4A2B"); _elip(ctx, ix1 - 172, chao - 240, 10, 10, "#E0B020")   # porta
        _brilho(ctx, ix0 + 300, chao - 300, 330, "#FFC56B", 0.45)
        _ret(ctx, ix0, chao - 70, ix1, iy1, "#7A5232")
    else:
        _ret(ctx, ix0, iy0, ix1, iy1, "#27483F")
        _ret(ctx, ix0, chao - 70, ix1, iy1, "#6B4527")
        tx = ix0 + 150
        for k in range(4):
            yy = chao - 40 - k * 110
            _poli(ctx, [(tx - 140 + k * 24, yy), (tx, yy - 160), (tx + 140 - k * 24, yy)], "#2E7D4F", "#1E1A22", 4)
        for i in range(14):
            on = int(t * 3 + i) % 2 and i % 3 != 0
            _elip(ctx, tx - 80 + (i * 53) % 165, chao - 80 - (i * 67) % 350, 11, 11, ["#FFD23F", "#E23B33", "#3A7BE0"][i % 3] if on else "#4A5560")
        _brilho(ctx, ix1 - 160, iy0 + 200, 300, "#FFC56B", 0.3)
    ctx.restore()
    _pino(ctx, (x0 + x1) / 2, y0 + 8, COR[q], 20)
    _aspas(ctx, x0 + 55, y0 + 75, 1.0)
    _aspas(ctx, x1 - 55, y1 - 190, 1.0, fecha=True)


# ------------------------------------------------------------------ mural
def _quadro(ctx):
    _ret(ctx, -MARG, -MARG, W + MARG, H + MARG, "#2A393E")
    x0, y0, x1, y1 = 50, 250, 1030, 1560
    papel(ctx, [(x0 - 28, y0 - 28), (x1 + 28, y0 - 28), (x1 + 28, y1 + 28), (x0 - 28, y1 + 28)], "#5A3B22", 21, off=(14, 20), alpha=0.5, amp=0, suave=False, grao=0.3)
    cort = _cortica()
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    for ty in range(y0, y1, 640):
        for tx in range(x0, x1, 900):
            ctx.set_source_surface(cort, tx, ty); ctx.paint()
    ctx.restore()
    _ret(ctx, -MARG, 1700, W + MARG, H + MARG, "#6B4527")
    _linha(ctx, [(-MARG, 1700), (W + MARG, 1700)], "#1E1A22", 6)
    _brilho(ctx, 540, 300, 900, "#FFD27A", 0.2)


def _icone(ctx, q, x, y):
    if q == "A":                       # pá
        _linha(ctx, [(x, y - 80), (x, y + 20)], "#8A5C35", 18); _linha(ctx, [(x - 24, y - 84), (x + 24, y - 84)], "#8A5C35", 18)
        _poli(ctx, [(x - 52, y + 15), (x + 52, y + 15), (x + 44, y + 92), (x - 44, y + 92)], "#E23B33", "#1E1A22", 5)
    elif q == "B":                     # presente
        _ret(ctx, x - 66, y - 34, x + 66, y + 82, "#F28C28"); _ret(ctx, x - 76, y - 62, x + 76, y - 30, "#FFB35C")
        _ret(ctx, x - 14, y - 62, x + 14, y + 82, "#C0392B")
        for s in (-1, 1):
            _elip(ctx, x + s * 26, y - 76, 26, 16, "#C0392B")
    else:                              # pisca-pisca
        pts = [(x - 78 + i * 13, y + 34 * math.sin(i * 0.9)) for i in range(13)]
        _linha(ctx, pts, "#1E3A2A", 7)
        for i in range(0, 13, 2):
            _elip(ctx, pts[i][0], pts[i][1] + 24, 14, 20, ["#FFD23F", "#E23B33", "#3A7BE0"][(i // 2) % 3], contorno="#1E1A22", lw=3)


def fundo_mural(ctx, t, cena):
    _quadro(ctx)
    cheio = cena.get("cheio")
    pts = []
    for i, q in enumerate("ABC"):
        cx, cy, rot = 222 + i * 318, 870 + (i % 2) * 34, (-4, 2, 4)[i]
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.radians(rot))
        papel(ctx, [(-138, -210), (138, -210), (138, 200), (-138, 200)], "#F7F3E8", 40 + i, off=(8, 11), alpha=0.4, amp=0, suave=False, grao=0.3)
        _ret(ctx, -118, -190, 118, 82, "#BFD3DA" if cheio else "#8FA9B4")
        if cheio:
            _icone(ctx, q, 0, -55)
        else:
            texto(ctx, "?", 0, -55, 190, cor=hexc("#2B2530"), contorno=None, sombra=False)
        _ret(ctx, -60, 108, 60, 182, COR[q]); texto(ctx, q, 0, 145, 66, cor=(1, 1, 1), contorno=INK, lw=4, sombra=False)
        _pino(ctx, 0, -200, COR[q], 18)
        ctx.restore()
        pts.append((cx, cy - 200))
    # a foto do prato vazio no topo, ligada aos três por barbante
    ctx.save(); ctx.translate(540, 440); ctx.rotate(math.radians(-3))
    papel(ctx, [(-130, -110), (130, -110), (130, 120), (-130, 120)], "#F7F3E8", 50, off=(8, 11), alpha=0.4, amp=0, suave=False, grao=0.3)
    _ret(ctx, -112, -92, 112, 76, "#27406B"); _ret(ctx, -112, 34, 112, 76, "#FFF6E6"); _prato(ctx, 0, 40, 0.8, False)
    ctx.restore()
    for p in pts:
        _linha(ctx, [(540, 340), p], "#C0392B", 6)
    _pino(ctx, 540, 340, "#C0392B", 18)


_FUNDOS = {"janela": fundo_janela, "cozinha_caso": fundo_cozinha_caso, "polaroide": fundo_polaroide, "mural_caso": fundo_mural}


def _tipo(cena):
    return (cena.get("lugar") or "").split(":")[0].strip()


def fundo(ctx, t, cena):
    _FUNDOS[_tipo(cena)](ctx, t, cena)


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.25, (0.02, 0.02, 0.05))
    elif camada == "primeiro_plano" and _tipo(cena or {}) == "janela":
        _balcao(ctx)
    elif camada == "primeiro_plano" and (cena or {}).get("sepia"):     # lembrança (parte 2): tom sépia por cima
        ctx.save(); ctx.set_operator(cairo.OPERATOR_MULTIPLY); _ret(ctx, -MARG, -MARG, W + MARG, H + MARG, "#E8C48C", 0.75); ctx.restore()


# ------------------------------------------------------------------ objetos (origem = centro da base; relógio = centro)
def _prato(ctx, x, y, s, cheia, vapor_t=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _elip(ctx, 0, -18, 118, 30, "#DDEBF7", contorno="#1E1A22", lw=5)
    _elip(ctx, 0, -22, 92, 21, "#FFFFFF", contorno="#8FA9D4", lw=4)
    if cheia:
        _poli(ctx, [(-92, -30), (-80, -12), (80, -12), (92, -30)], "#C98A45", "#1E1A22", 5)
        _elip(ctx, 0, -40, 96, 30, "#E3AC62", contorno="#1E1A22", lw=5)
        _elip(ctx, 0, -42, 74, 20, "#8A4A1F")
        for i, (px, py) in enumerate(((-48, -44), (-18, -52), (16, -50), (46, -42), (-26, -34), (12, -33), (-2, -43))):
            _elip(ctx, px, py, 13, 8, "#5A2D0E", contorno="#D08A3C", lw=2)
        if vapor_t is not None:
            for k, px in enumerate((-40, 4, 46)):
                pts = [(px + 13 * math.sin(vapor_t * 3 + k + j), -76 - j * 24) for j in range(5)]
                _linha(ctx, pts, "#FFFFFF", 11, 0.75)
    else:
        for px, py, r in ((-52, -24, 9), (-30, -16, 6), (-8, -28, 11), (20, -19, 7), (44, -27, 10), (6, -14, 5), (62, -18, 5), (-70, -18, 5)):
            _elip(ctx, px, py, r, r * 0.7, "#A86A2C", contorno="#4A2A10", lw=2)
    ctx.restore()


def torta(ctx, st, t, pal, seed):
    _prato(ctx, 0, 0, 1.0, st.get("cheia", False), t if st.get("cheia") else None)
    if st.get("comida"):          # parte 2: falta uma fatia grande e o garfo está fincado
        _poli(ctx, [(0, -40), (108, -92), (130, -20), (60, -2)], "#F7E7C8", "#1E1A22", 5)
        _linha(ctx, [(-22, -44), (-72, -128)], "#1E1A22", 17); _linha(ctx, [(-22, -44), (-72, -128)], "#D5DCE4", 9)
    return {"corpo": (-120, -160 if st.get("cheia") else -52, 120, 12)}


def relogio_caso(ctx, st, t, pal, seed):
    h = st.get("hora", 8)
    _elip(ctx, 6, 9, 92, 92, "#1E1A22", 0.35)
    _elip(ctx, 0, 0, 92, 92, "#C0392B", contorno="#1E1A22", lw=6)
    _elip(ctx, 0, 0, 74, 74, "#FFF8EC", contorno="#1E1A22", lw=4)
    for i in range(12):
        a = i * math.pi / 6
        _linha(ctx, [(60 * math.sin(a), -60 * math.cos(a)), (68 * math.sin(a), -68 * math.cos(a))], "#1E1A22", 8 if i % 3 == 0 else 4)
    a = h * math.pi / 6
    _linha(ctx, [(0, 0), (0, -60)], "#1E1A22", 8)
    _linha(ctx, [(0, 0), (44 * math.sin(a), -44 * math.cos(a))], "#1E1A22", 13)
    _elip(ctx, 0, 0, 9, 9, "#C0392B")
    return {"corpo": (-96, -96, 96, 96)}


def mesa_caso(ctx, st, t, pal, seed):
    """Mesa de madeira; o tampo fica em y = -alt (alt em px, padrão 250)."""
    alt = st.get("alt", 250); meia = st.get("meia", 215)
    for x in (-meia + 30, meia - 62):
        _ret(ctx, x, -alt, x + 32, 0, "#5C3A24")
    _ret(ctx, -meia + 14, -alt + 20, meia - 14, -alt + 66, "#8A5C35")
    _poli(ctx, [(-meia, -alt), (meia, -alt), (meia, -alt + 30), (-meia, -alt + 30)], "#B07A4A", "#1E1A22", 5)
    return {"corpo": (-meia, -alt, meia, 0)}


def lupa_caso(ctx, st, t, pal, seed):
    _linha(ctx, [(0, 0), (-16, -48)], "#1E1A22", 24); _linha(ctx, [(0, 0), (-16, -48)], "#8A5C35", 15)
    _elip(ctx, -30, -90, 46, 46, "#BFE6F2", 0.65, contorno="#1E1A22", lw=17)
    ctx.arc(-30, -90, 46, 0, math.tau); ctx.set_source_rgb(*hexc("#E0B020")); ctx.set_line_width(9); ctx.stroke()
    _linha(ctx, [(-52, -100), (-40, -114)], "#FFFFFF", 8)
    return {"corpo": (-84, -144, 16, 8)}


def pa_depo(ctx, st, t, pal, seed):
    """Pá em pé na mão. Origem e escala = as do humano (centro; pés em +338). Desenhar ANTES dele, com mao_d=PA_MAO: a mão fecha sobre o cabo."""
    _linha(ctx, [(122, -70), (212, 272)], "#1E1A22", 30); _linha(ctx, [(122, -70), (212, 272)], "#E0A95C", 20)
    _linha(ctx, [(96, -63), (148, -77)], "#1E1A22", 32); _linha(ctx, [(96, -63), (148, -77)], "#C0392B", 22)
    _poli(ctx, [(166, 262), (258, 250), (276, 336), (170, 340)], "#E23B33", "#1E1A22", 7)
    _elip(ctx, 222, 338, 82, 16, "#FFFFFF", contorno="#8FA9D4")
    return {"corpo": (90, -90, 304, 354)}


def caixas_presente(ctx, st, t, pal, seed):
    for x, w, h, c, f in ((-70, 120, 100, "#3A7BE0", "#FFD23F"), (55, 100, 76, "#C0392B", "#F7F3E8"), (-20, 80, 58, "#2EAD6B", "#F7F3E8")):
        y = -100 if w == 80 else 0
        _ret(ctx, x - w / 2, y - h, x + w / 2, y, c); _ret(ctx, x - 9, y - h, x + 9, y, f); _ret(ctx, x - w / 2, y - h * 0.62, x + w / 2, y - h * 0.62 + 14, f)
        ctx.rectangle(x - w / 2, y - h, w, h); ctx.set_source_rgb(*hexc("#1E1A22")); ctx.set_line_width(4); ctx.stroke()
    _elip(ctx, 118, -22, 30, 30, "#F2D16B", contorno="#1E1A22"); _elip(ctx, 118, -22, 12, 12, "#8C5A78", contorno="#1E1A22")   # rolo de fita
    return {"corpo": (-132, -160, 150, 4)}


def pisca_embolado(ctx, st, t, pal, seed):
    pts = [(95 * math.sin(i * 0.55) + 30 * math.sin(i * 1.7), -90 + 70 * math.cos(i * 0.8)) for i in range(34)]
    _linha(ctx, pts, "#143024", 8)
    for i in range(1, 34, 3):
        on = i % 2 == 0 and int(t * 4 + i) % 3 != 0
        x, y = pts[i]
        if on:
            _brilho(ctx, x, y, 38, "#FFD23F", 0.6)
        _elip(ctx, x, y, 12, 17, ["#FFD23F", "#E23B33", "#3A7BE0"][i % 3] if on else "#5A6670", contorno="#1E1A22", lw=3)
    return {"corpo": (-135, -180, 135, 4)}


def fio_vermelho(ctx, st, t, pal, seed):
    """Barbante de mural que voa da origem (alfinete) até (dx, dy); progresso 0..1."""
    u = st.get("progresso", 1.0); dx, dy = st.get("dx", 200), st.get("dy", 300)
    pts = [(dx * u * k / 20, dy * u * k / 20 - 70 * math.sin(math.pi * k / 20) * u) for k in range(21)]
    _linha(ctx, pts, "#C0392B", 10)
    _pino(ctx, 0, 0, "#C0392B", 18); _pino(ctx, pts[-1][0], pts[-1][1], "#C0392B", 14)
    return {"corpo": (min(0, dx * u) - 20, min(0, dy * u) - 90, max(0, dx * u) + 20, max(0, dy * u) + 20)}


def anel(ctx, st, t, pal, seed):
    """Marcador: aro vermelho (círculo do cartão) ou, com luz=True, o foco da lupa varrendo a neve."""
    r = st.get("raio", 70)
    if st.get("luz"):
        _brilho(ctx, 0, 0, r * 1.5, "#FFE9A0", 0.6)
    ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgb(*hexc("#1E1A22")); ctx.set_line_width(20); ctx.stroke()
    ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgb(*hexc("#E0B020" if st.get("luz") else "#E23B33")); ctx.set_line_width(11); ctx.stroke()
    return {"corpo": (-r, -r, r, r)}


def caixa_forma(ctx, st, t, pal, seed):
    """Caixa aberta com a forma de torta NOVA (limpa) e laço vermelho."""
    _poli(ctx, [(-135, -120), (135, -120), (150, -205), (-150, -205)], "#B5482F", "#1E1A22", 5)
    _ret(ctx, -135, -120, 135, 0, "#C0392B"); _ret(ctx, -16, -120, 16, 0, "#FFD23F")
    ctx.rectangle(-135, -120, 270, 120); ctx.set_source_rgb(*hexc("#1E1A22")); ctx.set_line_width(5); ctx.stroke()
    _elip(ctx, 0, -138, 122, 44, "#5FB7C9", contorno="#1E1A22", lw=6)
    _elip(ctx, 0, -142, 92, 29, "#E8F8FB", contorno="#2E7F91", lw=5)
    for sx in (-1, 1):
        _poli(ctx, [(0, -100), (sx * 74, -138), (sx * 70, -76)], "#E23B33", "#1E1A22", 5)
    _elip(ctx, 0, -100, 18, 18, "#E23B33", contorno="#1E1A22")
    return {"corpo": (-150, -205, 150, 4)}


PA_MAO = (150, 45)
OBJETOS = dict(_OBJ, torta=torta, relogio_caso=relogio_caso, mesa_caso=mesa_caso, lupa_caso=lupa_caso, pa_depo=pa_depo,
               caixas_presente=caixas_presente, pisca_embolado=pisca_embolado, fio_vermelho=fio_vermelho, anel=anel, caixa_forma=caixa_forma)
BASE_SOMBRA = dict(_BASE, mesa_caso=(0, 215))
