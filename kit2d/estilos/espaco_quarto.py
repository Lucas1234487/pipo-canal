"""espaco_3d: lugar `quarto` (quarto a noite com janela grande de estrelas e peitoril largo) e lugar `espaco` (vacuo profundo, sem chao) + objetos do C 2026-12-09
(Voyager 1 a um dia-luz). Objetos (origem na base ou no centro, y negativo = para cima):
  cama_q (cama com cobertor azul; base em y 0), disco_dourado (disco de ouro com sulcos; centro), sonda (prato + corpo + hastes + disco; centro),
  feixe (ponto de luz com rastro para a esquerda; `rastro` px), regua (linha tracejada com 2 marcas; `larg` px; origem na ponta esquerda),
  terra_q (esfera azul/branca; centro), sol_q (esfera quente com halo; `u` brilho; centro), lua_q (esfera cinza; centro).
Medidas nativas (altura em px): cama_q 330, disco_dourado 150, sonda 300, terra_q 200, sol_q 240, lua_q 200."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc

# janela no mundo (px de mundo 1080x1920)
JAN = (600, 600, 930, 1180)       # x0, y0, x1, y1 do vidro
PEITORIL_Y = 1180
CHAO_Q = 1400


def _estrelas_clip(ctx, t, x0, y0, x1, y1):
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *hexc("#05061A")); g.add_color_stop_rgb(1, *hexc("#241A66"))
    ctx.set_source(g); ctx.paint()
    for i in range(46):
        x = x0 + (i * 97 + 23) % int(x1 - x0); y = y0 + (i * 61 + 11) % int(y1 - y0)
        tw = 0.65 + 0.35 * math.sin(t * (1.2 + (i % 3)) + i * 1.9)
        r = 2.2 + (i % 4) * 0.9
        ctx.arc(x, y, r, 0, math.tau); ctx.set_source_rgba(1, 0.97, 0.88, 0.9 * tw); ctx.fill()
        if i % 5 == 0:
            ctx.set_line_width(2); ctx.move_to(x - 11, y); ctx.line_to(x + 11, y); ctx.move_to(x, y - 11); ctx.line_to(x, y + 11); ctx.set_source_rgba(1, 1, 1, 0.4 * tw); ctx.stroke()
    ng = cairo.RadialGradient(x0 + 120, y0 + 380, 0, x0 + 120, y0 + 380, 260); ng.add_color_stop_rgba(0, 0.42, 0.3, 0.85, 0.35); ng.add_color_stop_rgba(1, 0.42, 0.3, 0.85, 0)
    ctx.set_source(ng); ctx.paint()
    ctx.restore()


def fundo_quarto(ctx, t, cena):
    x0, y0, x1, y1 = JAN
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CHAO_Q + MARG); ctx.set_source_rgb(*hexc("#1B1650")); ctx.fill()
    for i in range(0, 1920, 120):          # papel de parede: listras suaves
        ctx.rectangle(i % W, -MARG, 38, CHAO_Q + MARG); ctx.set_source_rgba(1, 1, 1, 0.025); ctx.fill()
    g = cairo.LinearGradient(0, 0, 0, CHAO_Q); g.add_color_stop_rgba(0, 0, 0, 0.1, 0.35); g.add_color_stop_rgba(1, 0, 0, 0.1, 0)
    ctx.rectangle(-MARG, 0, W + 2 * MARG, CHAO_Q); ctx.set_source(g); ctx.fill()
    # piso de madeira escura
    g = cairo.LinearGradient(0, CHAO_Q, 0, H + MARG); g.add_color_stop_rgb(0, *hexc("#2B2058")); g.add_color_stop_rgb(1, *hexc("#171136"))
    ctx.rectangle(-MARG, CHAO_Q, W + 2 * MARG, H + MARG - CHAO_Q); ctx.set_source(g); ctx.fill()
    for k in range(1, 7):
        y = CHAO_Q + k * k * 14
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(-MARG, CHAO_Q - 26, W + 2 * MARG, 26); ctx.set_source_rgb(*hexc("#3A2E78")); ctx.fill()     # rodape
    # janela: estrelas, moldura, travessa, peitoril
    _estrelas_clip(ctx, t, x0, y0, x1, y1)
    gl = cairo.LinearGradient(x0, y0, x1, y1); gl.add_color_stop_rgba(0, 1, 1, 1, 0.10); gl.add_color_stop_rgba(0.4, 1, 1, 1, 0); gl.add_color_stop_rgba(1, 1, 1, 1, 0.05)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(gl); ctx.fill()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.rectangle(x0 - 18, y0 - 18, x1 - x0 + 36, y1 - y0 + 36); ctx.set_source_rgb(*hexc("#E8ECF4")); ctx.set_line_width(36); ctx.stroke()
    ctx.rectangle(x0 - 36, y0 - 36, x1 - x0 + 72, y1 - y0 + 72); ctx.set_source_rgb(*hexc("#0B0A28")); ctx.set_line_width(6); ctx.stroke()
    xm = (x0 + x1) / 2
    ctx.move_to(xm, y0); ctx.line_to(xm, y1); ctx.move_to(x0, (y0 + y1) / 2 - 60); ctx.line_to(x1, (y0 + y1) / 2 - 60); ctx.set_source_rgb(*hexc("#E8ECF4")); ctx.set_line_width(16); ctx.stroke()
    ctx.rectangle(x0 - 70, y1 + 18, x1 - x0 + 140, 34); ctx.set_source_rgb(*hexc("#F4F6FB")); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#0B0A28")); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x0 - 60, y1 + 52, x1 - x0 + 120, 12); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()


def fundo_espaco(ctx, t, cena):
    import estilos.espaco_3d as E3
    K.gradiente_v(ctx, -MARG, H + MARG, "#04051A", "#1C1450")
    E3._nebulosa(ctx, t)
    E3._estrelas(ctx, t * 0.5)


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.45, (0.0, 0.0, 0.08))


def _cont(ctx, cor, lw=6):
    ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#0B0A28")); ctx.set_line_width(lw)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def cama_q(ctx, st, t, pal, seed):
    ctx.save()
    ctx.save(); ctx.translate(0, 6); ctx.scale(1, 0.12); ctx.arc(0, 0, 330, 0, math.tau); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill()
    ctx.rectangle(-290, -330, 36, 330); _cont(ctx, "#6B4A2E", 6)                       # cabeceira
    ctx.rectangle(-270, -120, 560, 120); _cont(ctx, "#8A5E3A", 6)                      # estrutura
    ctx.rectangle(-260, -190, 540, 90); _cont(ctx, "#3A5BB8", 6)                       # colchao + cobertor azul
    ctx.rectangle(-260, -190, 540, 26); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    ctx.rectangle(-60, -190, 80, 90); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    ctx.save(); ctx.translate(-190, -214); ctx.scale(1, 0.55); ctx.arc(0, 0, 70, 0, math.tau); ctx.restore(); _cont(ctx, "#F2F3F8", 5)  # travesseiro
    ctx.restore()
    return {"corpo": (-290, -330, 290, 0)}


def disco_dourado(ctx, st, t, pal, seed):
    g = cairo.RadialGradient(0, 0, 40, 0, 0, 120); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.35 + 0.1 * math.sin(t * 3)); g.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
    ctx.set_source(g); ctx.arc(0, 0, 120, 0, math.tau); ctx.fill()
    ctx.arc(0, 0, 72, 0, math.tau); _cont(ctx, "#E3A92B", 6)
    for r, c in ((60, "#F6CF5E"), (46, "#C98A1E"), (32, "#F6CF5E")):
        ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgb(*hexc(c)); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(0, 0, 14, 0, math.tau); _cont(ctx, "#0B0A28", 4)
    ctx.arc(-26, -30, 10, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    return {"corpo": (-75, -75, 75, 75)}


def sonda(ctx, st, t, pal, seed):
    ctx.save()
    for s in (-1, 1):                                    # hastes
        ctx.move_to(s * 40, -10); ctx.line_to(s * 150, 70 + s * 10); ctx.set_source_rgb(*hexc("#B8BFCE")); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.arc(s * 150, 70 + s * 10, 12, 0, math.tau); _cont(ctx, "#F6CF5E", 4)
    ctx.save(); ctx.translate(0, -90); ctx.scale(1, 0.42); ctx.arc(0, 0, 150, 0, math.tau); ctx.restore(); _cont(ctx, "#F4F6FB", 6)     # prato
    ctx.save(); ctx.translate(0, -90); ctx.scale(1, 0.42); ctx.arc(0, 0, 100, 0, math.tau); ctx.restore(); ctx.set_source_rgba(0.5, 0.55, 0.7, 0.35); ctx.fill()
    ctx.rectangle(-52, -40, 104, 80); _cont(ctx, "#C9CED8", 6)                            # corpo
    ctx.rectangle(-52, -40, 104, 18); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill()
    ctx.save(); ctx.translate(0, 62); ctx.scale(0.8, 0.8)
    ctx.arc(0, 0, 40, 0, math.tau); _cont(ctx, "#E3A92B", 5)
    for r in (31, 22):
        ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgb(*hexc("#F6CF5E")); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    g = cairo.RadialGradient(0, 62, 10, 0, 62, 80); g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.3 + 0.1 * math.sin(t * 3)); g.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
    ctx.set_source(g); ctx.arc(0, 62, 80, 0, math.tau); ctx.fill()
    ctx.restore()
    return {"corpo": (-165, -165, 165, 90)}


def feixe(ctx, st, t, pal, seed):
    rastro = float(st.get("rastro", 260))
    g = cairo.LinearGradient(-rastro, 0, 0, 0); g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0.85)
    ctx.move_to(-rastro, 0); ctx.line_to(0, -12); ctx.line_to(0, 12); ctx.close_path(); ctx.set_source(g); ctx.fill()
    g2 = cairo.RadialGradient(0, 0, 0, 0, 0, 46); g2.add_color_stop_rgba(0, 1, 1, 0.9, 1); g2.add_color_stop_rgba(0.35, 1, 0.9, 0.45, 0.7); g2.add_color_stop_rgba(1, 1, 0.8, 0.3, 0)
    ctx.set_source(g2); ctx.arc(0, 0, 46, 0, math.tau); ctx.fill()
    return {"corpo": (-rastro, -30, 30, 30)}


def regua(ctx, st, t, pal, seed):
    L = float(st.get("larg", 900)); u = float(st.get("u", 1.0))
    ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_dash([26, 20]); ctx.move_to(0, 0); ctx.line_to(L * u, 0); ctx.stroke(); ctx.set_dash([])
    for x in (0, L * u):
        ctx.move_to(x, -26); ctx.line_to(x, 26); ctx.stroke()
    return {"corpo": (-10, -30, L + 10, 30)}


def terra_q(ctx, st, t, pal, seed):
    r = 100
    g = cairo.RadialGradient(0, 0, r, 0, 0, r * 1.5); g.add_color_stop_rgba(0, 0.4, 0.7, 1, 0.35); g.add_color_stop_rgba(1, 0.4, 0.7, 1, 0)
    ctx.set_source(g); ctx.arc(0, 0, r * 1.5, 0, math.tau); ctx.fill()
    ctx.save(); ctx.arc(0, 0, r, 0, math.tau); ctx.clip()
    ctx.set_source_rgb(*hexc("#2E78D0")); ctx.paint()
    for (x, y, w, h) in ((-45, -30, 60, 50), (20, 25, 55, 40), (-20, 55, 40, 25)):
        ctx.save(); ctx.translate(x, y); ctx.scale(1, h / w); ctx.arc(0, 0, w / 2, 0, math.tau); ctx.restore(); ctx.set_source_rgb(*hexc("#4FAE5B")); ctx.fill()
    for (x, y) in ((-30, -70), (30, 60)):
        ctx.save(); ctx.translate(x, y); ctx.scale(2.4, 0.7); ctx.arc(0, 0, 18, 0, math.tau); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    s = cairo.RadialGradient(-35, -40, 10, -10, -10, r * 1.3); s.add_color_stop_rgba(0, 1, 1, 1, 0.25); s.add_color_stop_rgba(0.5, 0, 0, 0, 0); s.add_color_stop_rgba(1, 0, 0.02, 0.15, 0.7)
    ctx.set_source(s); ctx.paint(); ctx.restore()
    ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgb(*hexc("#0B0A28")); ctx.set_line_width(5); ctx.stroke()
    return {"corpo": (-r, -r, r, r)}


def sol_q(ctx, st, t, pal, seed):
    r = 100; u = float(st.get("u", 1.0))
    g = cairo.RadialGradient(0, 0, r * 0.8, 0, 0, r * 2.6); g.add_color_stop_rgba(0, 1, 0.75, 0.2, 0.55 * u); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
    ctx.set_source(g); ctx.arc(0, 0, r * 2.6, 0, math.tau); ctx.fill()
    for i in range(16):
        a = i * math.tau / 16 + t * 0.15
        ctx.move_to(math.cos(a) * r * 1.05, math.sin(a) * r * 1.05); ctx.line_to(math.cos(a) * r * (1.35 + 0.1 * math.sin(t * 3 + i)), math.sin(a) * r * (1.35 + 0.1 * math.sin(t * 3 + i)))
    ctx.set_source_rgba(1, 0.85, 0.3, 0.8); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    g = cairo.RadialGradient(-20, -25, 8, 0, 0, r); g.add_color_stop_rgb(0, *hexc("#FFF3B0")); g.add_color_stop_rgb(0.6, *hexc("#FFC53D")); g.add_color_stop_rgb(1, *hexc("#F08A24"))
    ctx.arc(0, 0, r, 0, math.tau); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#7A3A12")); ctx.set_line_width(5); ctx.stroke()
    return {"corpo": (-r, -r, r, r)}


def lua_q(ctx, st, t, pal, seed):
    r = 100
    g = cairo.RadialGradient(-30, -35, 8, 0, 0, r); g.add_color_stop_rgb(0, *hexc("#F2F4FA")); g.add_color_stop_rgb(1, *hexc("#8C93A3"))
    ctx.arc(0, 0, r, 0, math.tau); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#0B0A28")); ctx.set_line_width(5); ctx.stroke()
    for (x, y, rr) in ((-30, -20, 18), (35, 20, 24), (-10, 45, 12), (25, -45, 10)):
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.8); ctx.arc(0, 0, rr, 0, math.tau); ctx.restore(); ctx.set_source_rgba(0.35, 0.38, 0.5, 0.45); ctx.fill()
    return {"corpo": (-r, -r, r, r)}


OBJETOS = {"cama_q": cama_q, "disco_dourado": disco_dourado, "sonda": sonda, "feixe": feixe, "regua": regua, "terra_q": terra_q, "sol_q": sol_q, "lua_q": lua_q}
BASE_SOMBRA = {"cama_q": (0, 300)}
