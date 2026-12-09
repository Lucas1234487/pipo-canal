"""HQ quadrinho: lugar `cozinha` (cozinha brasileira de Natal em reticula) e objetos do golpe da tabela do Pix (M 2026-12-09).
Objetos (origem na base, y negativo = para cima; apoio em y 0): geladeira_hq (`u_cadeado` 0..1 = brilho do cadeado), cartaz_post (post gigante de tabela),
cedulas_hq (3 notas voando), moeda_hq (`texto`), anzol_hq (`texto`, linha ate o topo; origem no anzol), porta_aco_hq (porta de cofre com cadeado), pilha_notas_hq (`texto`)."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, hexc
from estilo import INK, texto

import estilos.hq_quadrinho as Q


def _cont(ctx, cor, lw=7):
    ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def _rr(ctx, x, y, w, h, r=10):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()


def _cadeado(ctx, cx, cy, s, brilho=0.0, t=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.set_line_width(9); ctx.set_source_rgb(*INK)
    ctx.arc(0, -14, 24, math.pi, 0); ctx.stroke()
    ctx.set_line_width(5); ctx.set_source_rgb(*hexc("#C9CED6")); ctx.arc(0, -14, 24, math.pi, 0); ctx.stroke()
    _rr(ctx, -34, -16, 68, 56, 10); _cont(ctx, "#F2C94C", 7)
    ctx.arc(0, 8, 8, 0, math.tau); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.rectangle(-3, 8, 6, 18); ctx.fill()
    if brilho > 0:
        k = 1 + 0.12 * math.sin(t * 9)
        for i in range(8):
            a = i * math.tau / 8 + t
            ctx.move_to(60 * k * math.cos(a) * 0.6, 12 + 60 * k * math.sin(a) * 0.6)
            ctx.line_to(78 * k * math.cos(a), 12 + 78 * k * math.sin(a))
        ctx.set_source_rgba(1, 0.95, 0.4, brilho); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()


def _seta_linha(ctx, x, y, w, a, b, lw=5):
    texto(ctx, a, x + 40, y, 34, cor=INK, contorno=None, lw=0, sombra=False)
    ctx.move_to(x + 82, y); ctx.line_to(x + 118, y); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(x + 108, y - 11); ctx.line_to(x + 120, y); ctx.line_to(x + 108, y + 11); ctx.stroke()
    texto(ctx, b, x + 190, y, 34, cor=INK, contorno=None, lw=0, sombra=False)


def geladeira_hq(ctx, st, t, pal, seed):
    ub = float(st.get("u_cadeado", 0) or 0)
    ctx.save()
    ctx.save(); ctx.scale(1, 0.18); ctx.translate(22, 6); ctx.arc(0, 0, 190, 0, math.tau); ctx.set_source_rgba(0, 0, 0, 0.28); ctx.fill(); ctx.restore()
    _rr(ctx, -150, -640, 300, 640, 16); _cont(ctx, "#F4F4F0", 8)                 # corpo
    ctx.save(); _rr(ctx, -150, -640, 300, 640, 16); ctx.clip()
    Q._pontos(ctx, 40, -640, 150, 0, (0.3, 0.3, 0.4, 0.35), 6, 14, (0.0, 1.0), vertical=False)
    ctx.restore()
    ctx.move_to(-150, -400); ctx.line_to(150, -400); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for y0 in (-590, -350):                                                       # puxadores
        ctx.rectangle(110, y0, 14, 90); _cont(ctx, "#9AA3AF", 5)
    # cartaz da tabela colado (ima)
    ctx.save(); ctx.translate(-8, -500); ctx.rotate(-0.03)
    ctx.rectangle(-112, -110, 224, 220); _cont(ctx, "#FFF3B0", 6)
    for i, (a, b) in enumerate((("10", "100"), ("100", "1K"), ("1K", "10K"))):
        y = -62 + i * 62
        if i < 2 or ub >= 0:
            _seta_linha(ctx, -112 + 4, y, 224, a, b)
    ctx.restore()
    # cadeadinho cobrindo a ultima linha (detalhe de rever)
    _cadeado(ctx, 48 - 8, -500 + 70, 0.62, ub, t)
    ctx.restore()
    return {"corpo": (-150, -640, 150, 0)}


def cartaz_post(ctx, st, t, pal, seed):
    ctx.save()
    bob = 6 * math.sin(t * 2.2)
    ctx.translate(0, bob)
    ctx.save(); ctx.translate(14, 16); _rr(ctx, -330, -230, 660, 460, 22); ctx.set_source_rgba(0, 0, 0, 0.30); ctx.fill(); ctx.restore()
    _rr(ctx, -330, -230, 660, 460, 22); _cont(ctx, "#FFE14A", 9)
    ctx.save(); _rr(ctx, -330, -230, 660, 460, 22); ctx.clip()
    Q._pontos(ctx, -330, -230, 330, 230, (0.9, 0.25, 0.2, 0.55), 9, 22, (0.0, 1.0))
    ctx.restore()
    _rr(ctx, -300, -200, 600, 400, 14); _cont(ctx, "#FFFDF0", 7)
    # faixa do titulo e gorro de Papai Noel no canto
    _rr(ctx, -270, -180, 430, 78, 10); _cont(ctx, "#D7263D", 6)
    texto(ctx, "10x", -55, -141, 64, cor=hexc("#FFFFFF"), contorno=INK, lw=7)
    for i, (a, b) in enumerate((("10", "100"), ("100", "1K"), ("1K", "10K"))):
        y = -40 + i * 78
        texto(ctx, a, -170, y, 54, cor=INK, contorno=None, lw=0, sombra=False)
        ctx.move_to(-95, y); ctx.line_to(-15, y); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        ctx.move_to(-38, y - 22); ctx.line_to(-12, y); ctx.line_to(-38, y + 22); ctx.set_line_width(10); ctx.stroke()
        texto(ctx, b, 90, y, 54, cor=hexc("#2A9D4B"), contorno=INK, lw=5)
    for i in range(5):                                                            # brilhos
        a = t * 2 + i * 1.3
        sx, sy = 215 + 55 * math.cos(a * 0.7 + i), -20 + 120 * math.sin(a * 0.5 + i * 2)
        r = 12 + 5 * math.sin(a * 3)
        ctx.move_to(sx, sy - r * 2); ctx.line_to(sx + r * 0.5, sy - r * 0.5); ctx.line_to(sx + r * 2, sy); ctx.line_to(sx + r * 0.5, sy + r * 0.5)
        ctx.line_to(sx, sy + r * 2); ctx.line_to(sx - r * 0.5, sy + r * 0.5); ctx.line_to(sx - r * 2, sy); ctx.line_to(sx - r * 0.5, sy - r * 0.5); ctx.close_path()
        ctx.set_source_rgb(1, 0.85, 0.1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    # gorro de Papai Noel no canto superior direito
    ctx.save(); ctx.translate(300, -210); ctx.rotate(0.45)
    ctx.move_to(-60, 0); ctx.curve_to(-50, -90, 20, -110, 70, -60); ctx.line_to(70, 0); ctx.close_path(); _cont(ctx, "#D7263D", 7)
    ctx.arc(75, -66, 20, 0, math.tau); _cont(ctx, "#FFFFFF", 6)
    _rr(ctx, -70, -14, 150, 34, 17); _cont(ctx, "#FFFFFF", 6)
    ctx.restore()
    ctx.restore()
    return {"corpo": (-330, -230, 330, 230)}


def cedulas_hq(ctx, st, t, pal, seed):
    for i, (dx, dy, r) in enumerate(((-120, 0, -0.35), (0, -70, 0.1), (125, -10, 0.4))):
        ctx.save(); ctx.translate(dx, dy + 14 * math.sin(t * 5 + i * 2)); ctx.rotate(r + 0.12 * math.sin(t * 4 + i))
        _rr(ctx, -80, -42, 160, 84, 8); _cont(ctx, "#7BD389", 6)
        ctx.arc(0, 0, 22, 0, math.tau); _cont(ctx, "#C8F0CE", 4)
        ctx.rectangle(-66, -28, 20, 12); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.rectangle(46, 16, 20, 12); ctx.fill()
        ctx.restore()
    return {"corpo": (-220, -130, 220, 80)}


def moeda_hq(ctx, st, t, pal, seed):
    tx = str(st.get("texto", "10"))
    ctx.save()
    k = 1 + 0.04 * math.sin(t * 8)
    ctx.scale(k, k)
    ctx.arc(0, 0, 100, 0, math.tau); _cont(ctx, "#F2C94C", 9)
    ctx.arc(0, 0, 78, 0, math.tau); ctx.set_source_rgb(*hexc("#FFE680")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    texto(ctx, tx, 0, 4, 84 if len(tx) < 3 else 66, cor=hexc("#FFFFFF"), contorno=INK, lw=8)
    ctx.arc(-40, -42, 14, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    if st.get("brilha"):
        for i in range(8):
            a = i * math.tau / 8 + t * 2
            ctx.move_to(118 * math.cos(a), 118 * math.sin(a)); ctx.line_to(150 * math.cos(a), 150 * math.sin(a))
        ctx.set_source_rgba(1, 0.95, 0.4, 0.9); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    return {"corpo": (-100, -100, 100, 100)}


def anzol_hq(ctx, st, t, pal, seed):
    tx = str(st.get("texto", "100"))
    L = float(st.get("linha", 2200))
    ctx.save()
    ctx.move_to(0, -150); ctx.line_to(0, -150 - L); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # moeda presa
    ctx.save(); ctx.translate(0, 0)
    ctx.arc(0, 10, 80, 0, math.tau); _cont(ctx, "#F2C94C", 8)
    ctx.arc(0, 10, 62, 0, math.tau); ctx.set_source_rgb(*hexc("#FFE680")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    texto(ctx, tx, 0, 14, 56, cor=hexc("#FFFFFF"), contorno=INK, lw=7)
    ctx.restore()
    # anzol (J) por cima
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, c in ((15, INK), (8, hexc("#C9CED6"))):
        ctx.set_source_rgb(*c); ctx.set_line_width(w)
        ctx.move_to(0, -150); ctx.line_to(0, -62)
        ctx.curve_to(0, 28, -78, 40, -80, -30); ctx.stroke()
    ctx.move_to(-80, -30); ctx.line_to(-98, -50); ctx.line_to(-62, -44); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()
    return {"corpo": (-110, -170, 100, 100)}


def porta_aco_hq(ctx, st, t, pal, seed):
    ctx.save()
    ctx.save(); ctx.scale(1, 0.14); ctx.translate(0, 8); ctx.arc(0, 0, 240, 0, math.tau); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); ctx.restore()
    _rr(ctx, -210, -540, 420, 540, 14); _cont(ctx, "#8E99A8", 10)
    ctx.save(); _rr(ctx, -210, -540, 420, 540, 14); ctx.clip()
    Q._pontos(ctx, 0, -540, 210, 0, (0.1, 0.12, 0.2, 0.45), 7, 16, (0.0, 1.0), vertical=False)
    ctx.restore()
    for i in range(2):                                                            # reforcos e rebites
        ctx.rectangle(-170, -490 + i * 270, 340, 20); _cont(ctx, "#6C7686", 5)
    for (rx, ry) in ((-186, -520), (186, -520), (-186, -20), (186, -20), (-186, -270), (186, -270)):
        ctx.arc(rx, ry, 9, 0, math.tau); _cont(ctx, "#C9CED6", 4)
    ctx.arc(0, -290, 82, 0, math.tau); _cont(ctx, "#6C7686", 9)                    # roda do cofre
    for i in range(6):
        a = i * math.tau / 6
        ctx.move_to(0, -290); ctx.line_to(66 * math.cos(a), -290 + 66 * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    _cadeado(ctx, 0, -250, 1.6, 0.0, t)
    ctx.restore()
    return {"corpo": (-210, -540, 210, 0)}


def pilha_notas_hq(ctx, st, t, pal, seed):
    tx = str(st.get("texto", "1K"))
    ctx.save()
    for i in range(5):
        ctx.save(); ctx.translate(((i * 37) % 21) - 10, -i * 44 - 22); ctx.rotate(0.05 * (1 if i % 2 else -1))
        _rr(ctx, -110, -26, 220, 52, 6); _cont(ctx, "#7BD389" if i % 2 else "#5CC47A", 6)
        ctx.arc(0, 0, 14, 0, math.tau); _cont(ctx, "#C8F0CE", 3)
        ctx.restore()
    ctx.save(); ctx.translate(0, -112)
    _rr(ctx, -62, -26, 124, 52, 8); _cont(ctx, "#FFFFFF", 5)
    texto(ctx, tx, 0, 2, 40, cor=INK, contorno=None, lw=0, sombra=False)
    ctx.restore()
    ctx.restore()
    return {"corpo": (-120, -270, 120, 0)}


OBJETOS = {"geladeira_hq": geladeira_hq, "cartaz_post": cartaz_post, "cedulas_hq": cedulas_hq, "moeda_hq": moeda_hq, "anzol_hq": anzol_hq,
           "porta_aco_hq": porta_aco_hq, "pilha_notas_hq": pilha_notas_hq}
BASE_SOMBRA = {"geladeira_hq": (0, 170), "porta_aco_hq": (0, 230), "pilha_notas_hq": (0, 130)}


# ---------------------------------------------------------------- lugar `cozinha` (fundos dos 3 paineis)
def _janela(ctx, x, y, w, h):
    ctx.rectangle(x, y, w, h); ctx.set_source_rgb(*hexc("#2B2A6B")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    for i in range(9):
        sx, sy = x + 30 + (i * 53) % (w - 50), y + 24 + (i * 37) % (h - 70)
        ctx.arc(sx, sy, 4, 0, math.tau); ctx.set_source_rgb(1, 0.95, 0.6); ctx.fill()
    ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()


def _luzinhas(ctx, x0, x1, y, t):
    ctx.move_to(x0, y)
    ctx.curve_to(x0 + (x1 - x0) * 0.3, y + 60, x0 + (x1 - x0) * 0.7, y + 60, x1, y); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    cores = ["#E63946", "#FFE14A", "#2A9D4B", "#2A6FDB"]
    for i in range(11):
        u = (i + 0.5) / 11
        x = x0 + (x1 - x0) * u; yy = y + 3 * 4 * u * (1 - u) * 15 * 1.0
        on = (int(t * 3) + i) % 2 == 0
        ctx.arc(x, yy + 8, 11 if on else 8, 0, math.tau); ctx.set_source_rgb(*hexc(cores[i % 4])); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()


def fundo(ctx, t, cena):
    ctx.rectangle(-K.MARG, -K.MARG, W + 2 * K.MARG, H + 2 * K.MARG); ctx.set_source_rgb(*hexc("#F7EFD8")); ctx.fill()

    def painel_a(ctx, x0, y0, x1, y1):   # parede alta: janela de noite, luzinhas de Natal
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*hexc("#FFD98A")); ctx.fill()
        Q._pontos(ctx, x0, y0, x1, y1, (1, 0.6, 0.3, 0.45), 9, 24, (1.0, 0.0))
        _janela(ctx, x0 + 60, y0 + 70, 250, 260)
        _luzinhas(ctx, x0 + 340, x1 - 30, y0 + 70, t)
        ctx.arc(x1 - 140, y0 + 300, 70, 0, math.tau)   # relogio de parede
        ctx.set_source_rgb(*hexc("#FFFFFF")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.move_to(x1 - 140, y0 + 300); ctx.line_to(x1 - 140, y0 + 255); ctx.move_to(x1 - 140, y0 + 300); ctx.line_to(x1 - 110, y0 + 310); ctx.set_line_width(6); ctx.stroke()

    def painel_b(ctx, x0, y0, x1, y1):   # azulejo + bancada + piso
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*hexc("#FFE9A8")); ctx.fill()
        Q._raios(ctx, W * 0.42, 820, x0, y0, x1, CHAO_Y + 150, (1, 1, 1, 0.5), 30, t)
        for r in range(0, 6):                                                   # azulejos
            for c in range(0, 12):
                ctx.rectangle(x0 + c * 90, y0 + r * 90, 90, 90)
        ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.set_source_rgba(0.1, 0.07, 0.18, 0.18); ctx.stroke()
        Q._pontos(ctx, x0, y0, x1, y1 - 300, (0.9, 0.35, 0.25, 0.25), 8, 26, (0.0, 1.0))
        ch = CHAO_Y + 150
        ctx.rectangle(x0, ch, x1 - x0, y1 - ch); ctx.set_source_rgb(*hexc("#D9A066")); ctx.fill()
        for k in range(-2, 12):                                                 # tabuas do piso
            ctx.move_to(x0 + k * 110, ch); ctx.line_to(x0 + k * 110 - 80, y1)
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        Q._pontos(ctx, x0, ch, x1, y1, (0, 0, 0, 0.30), 9, 20, (1.0, 0.05))
        ctx.move_to(x0, ch); ctx.line_to(x1, ch); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()

    def painel_c(ctx, x0, y0, x1, y1):   # fechamento: onomatopeia sem texto fixo (so a explosao)
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*hexc("#FFD43B")); ctx.fill()
        Q._pontos(ctx, x0, y0, x1, y1, (0.9, 0.2, 0.2, 0.8), 11, 24, (0.2, 1.0), vertical=False)
        cx, cy = x0 + 520, (y0 + y1) / 2
        k = 1.0 + 0.04 * math.sin(t * 6)
        pts = []
        for i in range(28):
            r = (118 if i % 2 == 0 else 66) * k; a = i * math.tau / 28
            pts.append((cx + 3.4 * r * math.cos(a), cy + 0.85 * r * math.sin(a)))
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
        ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()

    te = t + 0.9   # os paineis ja estao montados no quadro 0 (o conflito aparece no 1o quadro); a entrada em sequencia fica antes do corte
    Q._paineis_base(ctx, te, 0, Q.P_A, painel_a); Q._paineis_base(ctx, te, 1, Q.P_B, painel_b); Q._paineis_base(ctx, te, 2, Q.P_C, painel_c)
