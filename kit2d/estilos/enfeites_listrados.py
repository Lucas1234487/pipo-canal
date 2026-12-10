"""Enfeites de Natal da ilusao do confete (Munker / Novick & Kitaoka), C 2026-12-10. Objetos para o estilo infografico_vintage.
Origem = CENTRO da bola. A bola e' bege chapada #E9D2B0; as listras (5 px a cada 9 px NA TELA, presas na grade de pixels do quadro,
sem moire) so aparecem dentro do circulo. Use camera parada e nenhuma tinta de luz por cima.
st: r (raio local), cor (cor das listras; None = lisa), saida (0 = listras no lugar, 1 = fora), metade (so a metade esquerda),
cordao (comprimento do fio para cima; 0 = sem), deitado (sem argola de pendurar)."""
import math
import cairo
from estilos.comum import hexc

BOLA, OURO, TINTA = "#E9D2B0", "#C9A23A", "#243447"
LARG, PASSO = 5.0, 15.0           # confete (Munker): 3 cores alternadas; na bola fica so a faixa da cor dela
VERMELHO, VERDE, AZUL = "#E0283C", "#22A04A", "#2C5BD8"


def _disco(ctx, r):
    ctx.new_path(); ctx.arc(0, 0, r, 0, math.tau)


def _listras(ctx, r, cor, saida, metade):
    cx, cy = ctx.user_to_device(0, 0)
    rd = abs(ctx.user_to_device_distance(r, 0)[0])
    k = ctx.get_target().get_width() / 1080.0
    larg, passo = LARG * k, PASSO * k
    fase = {VERMELHO: 0, VERDE: 1, AZUL: 2}.get(cor, 0) * larg
    y = math.floor((cy - rd) / passo) * passo - passo + fase
    i = 0
    while y < cy + rd:
        p = min(1.0, max(0.0, saida * 1.5 - (i % 5) * 0.12))          # cada linha puxada com um pequeno atraso
        if p < 1.0:
            ctx.save(); ctx.identity_matrix(); ctx.new_path()
            if metade:                                                # so a metade esquerda
                ctx.rectangle(cx - rd, cy - rd - passo, rd, 2 * (rd + passo)); ctx.clip()
            if p <= 0:
                ctx.arc(cx, cy, rd, 0, math.tau); ctx.clip()
                ctx.rectangle(cx - rd, y, 2 * rd, larg); ctx.set_source_rgb(*hexc(cor))
            else:                                                     # fio puxado para a esquerda, saindo da bola
                dy = min(rd, abs(y + larg / 2 - cy))
                meia = math.sqrt(max(0.0, rd * rd - dy * dy))
                ctx.rectangle(cx - meia - p * rd * 2.6, y, 2 * meia, larg)
                ctx.set_source_rgba(*hexc(cor), 1.0 - p)
            ctx.fill(); ctx.restore()
        y += passo; i += 1


def bola(ctx, r, cor=None, saida=0.0, metade=False, argola=True):
    _disco(ctx, r); ctx.set_source_rgb(*hexc(BOLA)); ctx.fill()
    if cor and saida < 1.0:
        _listras(ctx, r, cor, saida, metade)
    _disco(ctx, r); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(max(2.0, r * 0.025)); ctx.stroke()
    ctx.save(); ctx.translate(-r * 0.46, -r * 0.5); ctx.rotate(-0.6); ctx.scale(r * 0.16, r * 0.09)
    ctx.new_path(); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    if argola:
        ctx.rectangle(-r * 0.2, -r * 1.2, r * 0.4, r * 0.24); ctx.set_source_rgb(*hexc(OURO)); ctx.fill_preserve()
        ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(max(2.0, r * 0.03)); ctx.stroke()
        ctx.new_path(); ctx.arc(0, -r * 1.3, r * 0.11, 0, math.tau); ctx.set_source_rgb(*hexc(OURO)); ctx.set_line_width(max(2.5, r * 0.045)); ctx.stroke()


def painel(ctx, st, t, pal, seed):
    """Faixa de listras vermelho/verde/azul atras das bolas (origem = centro; st w, h, saida). Sem ela a ilusao nao acontece."""
    w, h, saida = float(st.get("w", 1000)), float(st.get("h", 420)), float(st.get("saida", 0.0))
    cx, cy = ctx.user_to_device(0, 0)
    wd = abs(ctx.user_to_device_distance(w, 0)[0]); hd = abs(ctx.user_to_device_distance(0, h)[1])
    k = ctx.get_target().get_width() / 1080.0
    larg, passo = LARG * k, PASSO * k
    ctx.save(); ctx.identity_matrix(); ctx.new_path()
    ctx.rectangle(cx - wd / 2, cy - hd / 2, wd, hd); ctx.clip()
    y = math.floor((cy - hd / 2) / passo) * passo
    i = 0
    while y < cy + hd / 2:
        p = min(1.0, max(0.0, saida * 1.5 - (i % 5) * 0.12))
        if p < 1.0:
            for n, cor in enumerate((VERMELHO, VERDE, AZUL)):
                ctx.rectangle(cx - wd / 2 - p * wd * 1.3, y + n * larg, wd, larg)
                ctx.set_source_rgba(*hexc(cor), 1.0 - p); ctx.fill()
        y += passo; i += 1
    ctx.restore()
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


def enfeite(ctx, st, t, pal, seed):
    r = float(st.get("r", 100)); fio = float(st.get("cordao", 0))
    if fio:
        ctx.move_to(0, -r * 1.4); ctx.line_to(0, -r * 1.4 - fio); ctx.set_source_rgba(*hexc(TINTA), 0.85)
        ctx.set_line_width(max(2.0, r * 0.025)); ctx.stroke()
    bola(ctx, r, st.get("cor_listra"), float(st.get("saida", 0.0)), bool(st.get("metade")), not st.get("deitado"))
    return {"corpo": (-r, -r * 1.4, r, r)}


def suporte(ctx, st, t, pal, seed):
    """Suporte de arame em pe no tampo (origem = base) com 2 enfeites pendurados: verde e azul."""
    r = float(st.get("r", 55)); h = r * 3.6; w = r * 2.4
    ctx.set_source_rgba(*hexc(TINTA), 0.95); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-w / 2 - r * 0.3, 0); ctx.line_to(w / 2 + r * 0.3, 0); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(0, -h); ctx.stroke()
    ctx.move_to(-w / 2, -h); ctx.line_to(w / 2, -h); ctx.stroke()
    for sx, cor in ((-w / 2, VERDE), (w / 2, AZUL)):
        ctx.save(); ctx.translate(sx, -h + r * 1.9)
        ctx.move_to(0, -r * 1.4); ctx.line_to(0, -r * 1.9); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(3); ctx.stroke()
        bola(ctx, r, cor)
        ctx.restore()
    return {"corpo": (-w / 2 - r, -h, w / 2 + r, 0)}


def seta_vazamento(ctx, st, t, pal, seed):
    """Seta de cartaz apontando para baixo e a esquerda (origem = meio)."""
    ctx.move_to(90, -80); ctx.curve_to(40, -90, -20, -60, -50, 10)
    ctx.set_source_rgb(*hexc("#A33B2A")); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.move_to(-76, 62); ctx.line_to(-84, -6); ctx.line_to(-22, 18); ctx.close_path(); ctx.fill()
    return {"corpo": (-90, -90, 100, 66)}


def cerebro_mistura(ctx, st, t, pal, seed):
    """Cartaz pequeno: amostra bege + amostra da listra = cor percebida, sob um cerebro."""
    ctx.new_path()
    lobos = ((-62, -92, 46), (-20, -122, 50), (36, -118, 48), (70, -84, 42), (24, -66, 46), (-30, -64, 44))
    for x, y, r in lobos:
        ctx.new_sub_path(); ctx.arc(x, y, r, 0, math.tau)
    ctx.set_source_rgb(*hexc(TINTA)); ctx.set_line_width(10); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc("#E79AA0")); ctx.fill()
    ctx.set_source_rgba(*hexc(TINTA), 0.55); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a, b, c, d in ((-70, -90, -34, -110), (-10, -140, 4, -100), (30, -100, 70, -100), (-40, -70, -4, -80), (10, -60, 46, -72)):
        ctx.move_to(a, b); ctx.curve_to(a + 14, b - 18, c - 8, d + 18, c, d); ctx.stroke()

    def amostra(x, cor):
        ctx.new_path(); ctx.rectangle(x - 36, 6, 72, 72); ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve()
        ctx.set_source_rgb(*hexc(TINTA)); ctx.set_line_width(5); ctx.stroke()

    def sinal(x, igual):
        ctx.set_source_rgb(*hexc(TINTA)); ctx.set_line_width(9)
        ctx.move_to(x - 15, 34 if igual else 42); ctx.line_to(x + 15, 34 if igual else 42)
        if igual:
            ctx.move_to(x - 15, 52); ctx.line_to(x + 15, 52)
        else:
            ctx.move_to(x, 27); ctx.line_to(x, 57)
        ctx.stroke()

    amostra(-120, BOLA); sinal(-60, False); amostra(0, VERMELHO); sinal(60, True); amostra(120, "#E47A72")
    return {"corpo": (-160, -175, 160, 80)}


OBJETOS = {"el_painel": painel, "el_enfeite": enfeite, "el_suporte": suporte, "el_seta": seta_vazamento, "el_cerebro": cerebro_mistura}
BASE_SOMBRA = {"el_suporte": (0, 200)}
