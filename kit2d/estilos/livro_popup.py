"""Estilo livro_popup: livro de contos aberto sobre a mesa; as camadas de papel se LEVANTAM da pagina (escala vertical a partir da dobra
da base, com sobressalto) em tempos diferentes: sol e nuvens sobem por tras, depois castelo, bosque e colinas. Cada peca tem sombra projetada,
aba de colagem e vinco na base, e a pagina tem a dobra central (lombada) com sombra. A Pipo e' o modelo de sempre, em pe na pagina da frente
(chao = a pagina); so ganha o chapeu de conto.
Lugares (cena["lugar"]): castelo (padrao) | floresta | vila. cena["texto_pagina"] = frase na pagina (padrao "Era uma vez..."),
cena["popup_t"] = quando as pecas comecam a subir (padrao 0.1 s)."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, papel, hexc, mix, escurece, clareia, gradiente_v, elipse_sombra
from estilo import pts_elipse, path_suave, INK, clamp, ease_out_back
import estilo as E

PALETA = ["#7FB5DA", "#F6D9B0", "#8CCB7A", "#4F9E5B", "#C9B8E8", "#C0504D", "#F4EBD0", "#7A4B3A"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_popup"
SFX = {"pop": "procedural:pop", "pagina": "procedural:pagina_pop", "levanta": "procedural:whoosh", "papel": "procedural:folha",
       "dobra": "procedural:folha", "ding": "procedural:ding", "revela": "procedural:riser", "toc": "procedural:click"}
ACESSORIO_PIPO = "chapeu_conto"
PREVIA = {"lugar": "castelo", "objeto": {"tipo": "popup_cogumelo", "x": 0.80, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["pagina", 0.05, 0.5], ["pop", 0.3, 0.45], ["pop", 0.7, 0.4]]}

PY = 800          # beira de tras da pagina (onde a primeira peca se apoia); o chao da Pipo e' a pagina inteira abaixo disso
GUT = W / 2


def _prog(t, t0, dur=0.55):
    return ease_out_back(clamp((t - t0) / dur), 1.5)


def _peca(ctx, pts, cor, seed, suave=False):
    return papel(ctx, pts, cor, seed, off=(8, 10), alpha=0.3, amp=0, suave=suave, grao=0.5)


def _base(ctx, x0, x1, cor):
    """Aba de colagem dobrada na base de uma peca: faixa escura com vinco claro."""
    ctx.rectangle(x0, -12, x1 - x0, 12); ctx.set_source_rgb(*escurece(hexc(cor), 0.25)); ctx.fill()
    ctx.move_to(x0, -12); ctx.line_to(x1, -12); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(2); ctx.stroke()


def _sombra_dobra(ctx, y, a=0.35, larg=90):
    """Sombra da peca caindo sobre a pagina a sua frente (faixa suave abaixo da dobra)."""
    g = cairo.LinearGradient(0, y, 0, y + larg)
    g.add_color_stop_rgba(0, 0.2, 0.1, 0.05, a); g.add_color_stop_rgba(1, 0.2, 0.1, 0.05, 0)
    ctx.rectangle(-MARG, y, W + 2 * MARG, larg); ctx.set_source(g); ctx.fill()


# ---------- pecas
def _castelo(ctx):
    pedra, tel1, tel2 = "#E6DCF0", "#C0504D", "#4A6FA5"
    _peca(ctx, [(330, 0), (330, -270), (750, -270), (750, 0)], pedra, 1)
    for x in range(340, 750, 56):   # ameias
        _peca(ctx, [(x, -270), (x, -304), (x + 34, -304), (x + 34, -270)], pedra, 2)
    for x0, x1, topo, tel, ap in ((240, 360, -430, tel2, -570), (720, 840, -390, tel2, -520), (470, 610, -490, tel1, -650)):
        _peca(ctx, [(x0, 0), (x0, topo), (x1, topo), (x1, 0)], clareia(hexc(pedra), -0.04) if False else "#DCD0EA", 3)
        _peca(ctx, [(x0 - 14, topo), ((x0 + x1) / 2, ap), (x1 + 14, topo)], tel, 4)
        ctx.move_to((x0 + x1) / 2, ap); ctx.line_to((x0 + x1) / 2, ap - 50); ctx.set_source_rgb(*hexc("#4A3B33")); ctx.set_line_width(4); ctx.stroke()
        K.papel(ctx, [((x0 + x1) / 2, ap - 50), ((x0 + x1) / 2 + 44, ap - 36), ((x0 + x1) / 2, ap - 22)], "#E2B13C", 5, off=(2, 3), alpha=0.2, amp=0, suave=False, borda=False)
        for yy in (topo + 60, topo + 170):
            if yy < -60:
                _peca(ctx, [((x0 + x1) / 2 - 12, yy), ((x0 + x1) / 2 - 12, yy + 44), ((x0 + x1) / 2 + 12, yy + 44), ((x0 + x1) / 2 + 12, yy)], "#3A3358", 6)
    _peca(ctx, [(480, 0), (480, -130), (540, -170), (600, -130), (600, 0)], "#3A2A22", 7)      # portao em arco
    _base(ctx, 240, 840, "#E6DCF0")


def _colina(ctx, x0, x1, alt, fase, cor, seed):
    n = 12
    pts = [(x0 + (x1 - x0) * i / n, -alt - 60 * math.sin(i / n * 5.5 + fase) - 28 * math.sin(i / n * 12 + fase * 2)) for i in range(n + 1)]
    _peca(ctx, pts + [(x1, 0), (x0, 0)], cor, seed, suave=False)
    _base(ctx, x0, x1, cor)


def _pinheiro(ctx, x, alt, larg, cor, tronco="#7A4B3A"):
    _peca(ctx, [(x - 14, 0), (x - 14, -alt * 0.22), (x + 14, -alt * 0.22), (x + 14, 0)], tronco, int(x))
    for k in range(3):
        y0 = -alt * (0.18 + 0.27 * k); y1 = -alt * (0.55 + 0.27 * k)
        w = larg * (1 - 0.22 * k)
        _peca(ctx, [(x - w / 2, y0), (x, y1), (x + w / 2, y0)], mix(hexc(cor), hexc("#2F7A4A"), 0.18 * k), int(x) + k)


def _casinha(ctx, x, w, h, cor, telhado="#C0504D"):
    _peca(ctx, [(x, 0), (x, -h), (x + w, -h), (x + w, 0)], cor, int(x))
    _peca(ctx, [(x - 16, -h), (x + w / 2, -h - w * 0.55), (x + w + 16, -h)], telhado, int(x) + 1)
    _peca(ctx, [(x + w / 2 - 20, 0), (x + w / 2 - 20, -h * 0.5), (x + w / 2 + 20, -h * 0.5), (x + w / 2 + 20, 0)], "#7A4B3A", int(x) + 2)
    _peca(ctx, [(x + 14, -h * 0.7), (x + 14, -h * 0.5 - 8), (x + 40, -h * 0.5 - 8), (x + 40, -h * 0.7)], "#F6E27A", int(x) + 3)
    _base(ctx, x - 16, x + w + 16, cor)


def _nuvem(ctx, x, y, s, seed):
    pts = [(-110, 20), (-120, -10), (-80, -34), (-62, -66), (-14, -80), (30, -62), (62, -74), (104, -44), (122, -8), (112, 22)]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); papel(ctx, pts, "#FFFFFF", seed, off=(8, 12), alpha=0.22, amp=0.8); ctx.restore()


def _sol(ctx, x, y, r, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.15)
    raios = []
    for i in range(14):
        a0, a1 = i * math.tau / 14, (i + 0.5) * math.tau / 14
        raios += [(math.cos(a0) * r * 1.55, math.sin(a0) * r * 1.55), (math.cos(a1) * r * 1.12, math.sin(a1) * r * 1.12)]
    papel(ctx, raios, "#F2A93B", 3, off=(6, 8), alpha=0.22, amp=0, suave=False)
    papel(ctx, pts_elipse(0, 0, r, r, 24), "#FFD84D", 4, off=(4, 6), alpha=0.22, amp=0.6)
    ctx.restore()


def _camada(ctx, base_y, prog, fn):
    ctx.save(); ctx.translate(0, base_y); ctx.scale(1, max(prog, 0.001)); fn(ctx); ctx.restore()


def fundo(ctx, t, cena):
    lugar = cena.get("lugar") or "castelo"
    if lugar not in ("castelo", "floresta", "vila"):
        lugar = "castelo"
    t0 = cena.get("popup_t", 0.1)
    # parede de tras: cartao do ceu (verso da pagina em pe) + mesa escura nas bordas
    gradiente_v(ctx, -MARG, PY, "#6FA8D8", "#F6D9B0")
    # sol e nuvens sobem por tras (nascem na linha da pagina e crescem)
    _camada(ctx, PY, _prog(t, t0), lambda c: _sol(c, 820, -470, 78, t))
    for i, (x, y, s) in enumerate(((220, -520, 1.0), (560, -700, 0.8), (900, -330, 0.7))):
        _camada(ctx, PY, _prog(t, t0 + 0.08 * i + 0.05), lambda c, x=x, y=y, s=s, i=i: _nuvem(c, x + 12 * math.sin(t * 0.7 + i), y, s, 10 + i))
    # pagina (chao): creme com grao, lombada no meio
    ctx.rectangle(-MARG, PY, W + 2 * MARG, H - PY + MARG); ctx.set_source_rgb(*hexc("#F4EBD0")); ctx.fill()
    ctx.save(); ctx.rectangle(-MARG, PY, W + 2 * MARG, H - PY + MARG); ctx.clip(); K.aplica_grao(ctx, 0.7); ctx.restore()
    for x0, x1 in ((0, GUT), (GUT, W)):   # as duas paginas levemente sombreadas perto da lombada
        g = cairo.LinearGradient(x0, 0, x1, 0)
        if x0 == 0:
            g.add_color_stop_rgba(0, 0.35, 0.25, 0.1, 0.0); g.add_color_stop_rgba(0.7, 0.35, 0.25, 0.1, 0.0); g.add_color_stop_rgba(1, 0.35, 0.25, 0.1, 0.42)
        else:
            g.add_color_stop_rgba(0, 0.35, 0.25, 0.1, 0.42); g.add_color_stop_rgba(0.3, 0.35, 0.25, 0.1, 0.0); g.add_color_stop_rgba(1, 0.35, 0.25, 0.1, 0.0)
        ctx.rectangle(x0, PY, x1 - x0, H - PY + MARG); ctx.set_source(g); ctx.fill()
    ctx.move_to(GUT, PY); ctx.line_to(GUT, H + MARG); ctx.set_source_rgba(0.3, 0.2, 0.1, 0.35); ctx.set_line_width(3); ctx.stroke()
    # pecas em pe, de tras para a frente
    if lugar == "castelo":
        _camada(ctx, PY + 40, _prog(t, t0 + 0.30), lambda c: _colina(c, -MARG, W + MARG, 120, 0.4, "#9BD38C", 20))
        _sombra_dobra(ctx, PY + 40, 0.25, 60)
        _camada(ctx, PY + 70, _prog(t, t0 + 0.45), _castelo)
        _sombra_dobra(ctx, PY + 70, 0.3, 70)
    elif lugar == "floresta":
        _camada(ctx, PY + 40, _prog(t, t0 + 0.30), lambda c: _colina(c, -MARG, W + MARG, 180, 1.4, "#7FBF7A", 21))
        _sombra_dobra(ctx, PY + 40, 0.25, 60)
        def trees(c):
            for k, x in enumerate((90, 330, 600, 860, 1010)):
                _pinheiro(c, x, 420 + 70 * (k % 3), 250, "#3F8F52")
        _camada(ctx, PY + 90, _prog(t, t0 + 0.45), trees)
        _sombra_dobra(ctx, PY + 90, 0.3, 70)
    else:
        _camada(ctx, PY + 40, _prog(t, t0 + 0.30), lambda c: _colina(c, -MARG, W + MARG, 150, 0.9, "#A8D98A", 22))
        _sombra_dobra(ctx, PY + 40, 0.25, 60)
        def vila(c):
            for x, w, h, cor, tel in ((70, 220, 190, "#F2C94C", "#C0504D"), (400, 260, 250, "#EFA3B5", "#4A6FA5"), (780, 230, 200, "#8FD0E8", "#C0504D")):
                _casinha(c, x, w, h, cor, tel)
        _camada(ctx, PY + 90, _prog(t, t0 + 0.45), vila)
        _sombra_dobra(ctx, PY + 90, 0.3, 70)
    # colinas da frente (mais baixas: a Pipo fica na frente de todas)
    _camada(ctx, PY + 190, _prog(t, t0 + 0.6), lambda c: _colina(c, -MARG, W + MARG, 150, 2.4, "#4F9E5B", 23))
    _sombra_dobra(ctx, PY + 190, 0.35, 90)
    # texto da pagina (so abaixo dos pes) e fitilho marcador na lombada
    ctx.select_font_face("DejaVu Serif", cairo.FONT_SLANT_ITALIC, cairo.FONT_WEIGHT_NORMAL); ctx.set_font_size(56)
    ctx.move_to(80, 1370); ctx.set_source_rgba(0.36, 0.22, 0.14, 0.85); ctx.show_text(cena.get("texto_pagina", "Era uma vez..."))
    for lado in (110, 600):
        for k in range(5):
            y = 1440 + k * 62
            ctx.move_to(lado, y); ctx.line_to(lado + 360 - (80 if k == 4 else 0), y + 2); ctx.set_source_rgba(0.36, 0.22, 0.14, 0.22); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(GUT + 6, 1250); ctx.line_to(GUT + 40, 1250); ctx.line_to(GUT + 46, 1760); ctx.line_to(GUT + 24, 1730); ctx.line_to(GUT + 2, 1766); ctx.close_path()   # fitilho marcador com ponta em V
    ctx.set_source_rgb(*hexc("#C0504D")); ctx.fill()
    # capas do livro nas laterais e a mesa em volta (so abaixo da dobra da pagina)
    for x0 in (-MARG, W - 30):
        ctx.rectangle(x0, PY, MARG + 30, H - PY + MARG); ctx.set_source_rgb(*hexc("#6B2A2A")); ctx.fill()
        for k in range(6):
            ctx.move_to(x0 + (MARG if x0 < 0 else 0), PY); ctx.rel_line_to(0, H); ctx.set_source_rgba(1, 0.95, 0.8, 0.5); ctx.set_line_width(2)
    for xe, sg in ((0, 1), (W, -1)):   # pilha de folhas na borda
        for k in range(5):
            ctx.move_to(xe + sg * (4 + 5 * k), PY + 6); ctx.line_to(xe + sg * (4 + 5 * k), H); ctx.set_source_rgba(0.55, 0.45, 0.3, 0.5); ctx.set_line_width(2); ctx.stroke()


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        g = cairo.RadialGradient(W * 0.5, PY, 100, W * 0.5, PY, H * 0.9)
        g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.10); g.add_color_stop_rgba(1, 0.2, 0.1, 0.05, 0.28)
        ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()
    elif camada == "primeiro_plano":
        # canto de pagina levantado no fim da pagina da direita, com sombra (longe da Pipo e do objeto)
        pts = [(W - 190, H + 10), (W + 10, H - 210), (W + 10, H + 10)]
        ctx.save(); ctx.translate(-14, -10)
        g = cairo.LinearGradient(W - 100, H - 100, W - 190, H + 10)
        g.add_color_stop_rgba(0, 0.2, 0.1, 0.05, 0.4); g.add_color_stop_rgba(1, 0.2, 0.1, 0.05, 0)
        ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path(); ctx.set_source(g); ctx.fill(); ctx.restore()
        papel(ctx, [(W - 190, H + 10), (W - 14, H - 190), (W + 10, H - 210), (W + 10, H + 10)], "#FFF8E4", 90, off=(-9, -9), alpha=0.28, amp=0, suave=False, grao=0.4)


# ---------- objeto da previa: cogumelo de papel em pe (aba de colagem dobrada na pagina), apoiado
def popup_cogumelo(ctx, st, t, pal, seed):
    ctx.save()
    ctx.rotate(K.balanco(t, seed, 1.2, 1.0) * 0.4)
    papel(ctx, [(-24, 0), (-18, -130), (18, -130), (24, 0)], "#F4EBD0", seed, off=(8, 8), alpha=0.28, amp=0.4)
    papel(ctx, [(-60, 0), (-24, 0), (-24, -14), (-60, -6)], "#D9CBA4", seed + 1, off=(3, 3), alpha=0.2, amp=0, suave=False, borda=False)   # aba de colagem
    papel(ctx, [(24, 0), (60, 0), (60, -6), (24, -14)], "#D9CBA4", seed + 2, off=(3, 3), alpha=0.2, amp=0, suave=False, borda=False)
    chapeu = [(-130, -120), (-118, -190), (-60, -240), (0, -254), (60, -240), (118, -190), (130, -120), (60, -100), (-60, -100)]
    papel(ctx, chapeu, "#D63E3E", seed + 3, off=(9, 11), alpha=0.28, amp=0.5)
    for cx, cy, r in ((-60, -190, 20), (30, -222, 24), (74, -158, 17), (-10, -150, 13)):
        K.papel(ctx, pts_elipse(cx, cy, r, r * 0.9, 12), "#FFFFFF", seed + 5, off=(2, 3), alpha=0.2, amp=0, borda=False)
    ctx.restore()
    return {"corpo": (-135, -260, 135, 0)}


import popup_1926 as _P26   # pecas de 1926 (H 10/12: carro_1926 e aderecos)

OBJETOS = {"popup_cogumelo": popup_cogumelo, **_P26.OBJETOS}
BASE_SOMBRA = {"popup_cogumelo": (0, 90), **_P26.BASE_SOMBRA}
