"""Estilo quadro_investigacao (retro): quadro de cortica numa parede de sala de detetive, fotos polaroid com icone desenhado, post-its,
alfinetes e a linha vermelha que se estica de pista em pista; X vermelho no suspeito e carimbo final. A Pipo e' o modelo de sempre
(so ganha o chapeu de detetive). Chao de madeira, mesa na frente com os objetos apoiados no tampo.
cena: "lugar": sala_detetive (padrao) | porao ; "pistas": [{"icone": casa|pessoa|chave|alvo|lupa|duvida, "rotulo": "ONDE?", "x_vermelho": true}] ;
"carimbo": "NINGUEM" (aparece em "carimbo_t" s, padrao 2.6) ; "linha_t": quando a linha comeca (padrao 0.5)."""
import math
import cairo
import numpy as np
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, papel, hexc, mix, escurece, clareia
from estilo import texto, pts_elipse, INK, clamp, ease_in_out
from estilos import investigacao_lugares as IL      # sala | quadro | livraria | escritorio (H 07/12, Voynich)

PALETA = ["#2C3A3F", "#B98B5A", "#F4EBD0", "#C0392B", "#F2D16B", "#3C6E8F", "#6B4A2B", "#1E1A22"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_investigacao"
SFX = {"alfinete": "procedural:alfinete", "linha": "procedural:riscar", "foto": "procedural:folha", "postit": "procedural:pagina_pop",
       "carimbo": "assets/sfx/100-cc0-sfx-2/sfx100v2_hit_02.ogg", "revela": "procedural:thump", "tique": "assets/sfx/100-cc0-sfx-2/sfx100v2_switch_01.ogg"}
ACESSORIO_PIPO = "chapeu_detetive"
PREVIA = {"lugar": "sala_detetive", "objeto": {"tipo": "invest_caixa", "x": 0.78, "y": 0.775, "escala": 1.0},
          "pipo": {"x": 0.36, "y": 0.50, "escala": 0.9}, "sfx": [["alfinete", 0.4, 0.5], ["linha", 0.8, 0.35], ["carimbo", 2.7, 0.5]]}

BX, BY, BW, BH = 90, 150, 900, 640     # quadro (mundo)
PISTAS_PADRAO = [{"icone": "casa", "rotulo": "ONDE?"}, {"icone": "pessoa", "rotulo": "QUEM?", "x_vermelho": True},
                 {"icone": "chave", "rotulo": "COMO?"}, {"icone": "duvida", "rotulo": "POR QUE?"}]
POS = [(0.17, 0.28, -5), (0.47, 0.27, 3), (0.78, 0.30, 4), (0.80, 0.70, -4)]   # posicao relativa no quadro e giro (graus)
_cache = {}


def _cortica():
    if "c" in _cache:
        return _cache["c"][0]
    r = np.random.default_rng(3)
    w, h = BW, BH
    base = np.array([186, 139, 90], float)
    ruido = r.normal(0, 1, (h, w)); 
    k = np.ones(3) / 3
    ruido = np.apply_along_axis(lambda v: np.convolve(v, k, "same"), 1, ruido)
    img = np.ones((h, w, 3)) * base + ruido[..., None] * 18
    for _ in range(9000):   # pelotas escuras e claras da cortica
        x, y, s = r.integers(0, w), r.integers(0, h), r.integers(1, 4)
        c = r.choice([-45, -30, 30, 45]); img[y:y + s, x:x + s] += c
    buf = np.zeros((h, w, 4), np.uint8)
    buf[..., 0] = np.clip(img[..., 2], 0, 255); buf[..., 1] = np.clip(img[..., 1], 0, 255); buf[..., 2] = np.clip(img[..., 0], 0, 255); buf[..., 3] = 255   # BGRA
    dados = bytearray(buf.tobytes())
    surf = cairo.ImageSurface.create_for_data(dados, cairo.FORMAT_ARGB32, w, h, w * 4)
    _cache["c"] = (surf, dados)
    return surf


def _madeira(ctx, x0, y0, x1, y1, base, seed, veio=7):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*hexc(base)); ctx.fill()
    r = np.random.default_rng(seed)
    for _ in range(int((y1 - y0) / 14)):
        y = r.uniform(y0, y1); ctx.move_to(x0, y); ctx.curve_to(x0 + (x1 - x0) * .3, y + r.uniform(-4, 4), x0 + (x1 - x0) * .7, y + r.uniform(-4, 4), x1, y)
        ctx.set_source_rgba(0.15, 0.07, 0.02, r.uniform(0.06, 0.16)); ctx.set_line_width(r.uniform(1, veio / 2)); ctx.stroke()


def _pino(ctx, x, y, cor="#C0392B", raio=15):
    ctx.save()
    ctx.arc(x + 6, y + 9, raio, 0, math.tau); ctx.set_source_rgba(0.08, 0.04, 0.02, 0.4); ctx.fill()     # sombra do alfinete
    g = cairo.RadialGradient(x - raio * .35, y - raio * .35, raio * .1, x, y, raio)
    g.add_color_stop_rgb(0, *clareia(hexc(cor), 0.5)); g.add_color_stop_rgb(1, *escurece(hexc(cor), 0.25))
    ctx.arc(x, y, raio, 0, math.tau); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def _icone(ctx, nome, cx, cy, s):
    """Icone desenhado dentro da foto (area ~ 2s x 2s)."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s / 60, s / 60)
    tinta = hexc("#2B2530")
    if nome == "casa":
        K.papel(ctx, [(-38, 40), (-38, -5), (38, -5), (38, 40)], "#D98E5F", 1, off=(0, 0), alpha=0, amp=0, suave=False, borda=False)
        K.papel(ctx, [(-48, -2), (0, -42), (48, -2)], "#9B3B30", 2, off=(0, 0), alpha=0, amp=0, suave=False, borda=False)
        K.papel(ctx, [(-8, 40), (-8, 10), (10, 10), (10, 40)], "#4A3626", 3, off=(0, 0), alpha=0, amp=0, suave=False, borda=False)
        K.papel(ctx, [(16, 6), (30, 6), (30, 20), (16, 20)], "#F2D16B", 4, off=(0, 0), alpha=0, amp=0, suave=False, borda=False)
    elif nome == "pessoa":    # silhueta de suspeito
        ctx.arc(0, -14, 20, 0, math.tau); ctx.set_source_rgb(*tinta); ctx.fill()
        ctx.move_to(-40, 46); ctx.curve_to(-40, 6, -22, 6, 0, 6); ctx.curve_to(22, 6, 40, 6, 40, 46); ctx.close_path(); ctx.fill()
    elif nome == "chave":
        ctx.set_source_rgb(*hexc("#C9A227")); ctx.set_line_width(9); ctx.arc(-18, -8, 20, 0, math.tau); ctx.stroke()
        ctx.move_to(0, 6); ctx.line_to(42, 38); ctx.stroke(); ctx.move_to(28, 28); ctx.line_to(20, 40); ctx.move_to(40, 36); ctx.line_to(32, 48); ctx.stroke()
    elif nome == "lupa":
        ctx.set_source_rgb(*tinta); ctx.set_line_width(9); ctx.arc(-8, -8, 26, 0, math.tau); ctx.stroke()
        ctx.move_to(12, 12); ctx.line_to(42, 42); ctx.set_line_width(14); ctx.stroke()
    elif nome == "alvo":
        for i, c in enumerate(("#C0392B", "#F4EBD0", "#C0392B", "#F4EBD0")):
            ctx.arc(0, 0, 40 - i * 10, 0, math.tau); ctx.set_source_rgb(*hexc(c)); ctx.fill()
    else:                     # duvida
        ctx.set_source_rgb(*tinta); ctx.select_font_face("Fredoka Light", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(100); xb, yb, tw, th, _, _ = ctx.text_extents("?"); ctx.move_to(-tw / 2 - xb, -th / 2 - yb); ctx.show_text("?")
    ctx.restore()


def _polaroid(ctx, x, y, rot, pista, seed, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot) + K.balanco(t, seed, 0.5, 0.8))
    w, h = 190, 232
    papel(ctx, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], "#F7F3E8", seed, off=(7, 9), alpha=0.35, amp=0, suave=False)
    ctx.rectangle(-w / 2 + 14, -h / 2 + 14, w - 28, w - 28); g = cairo.LinearGradient(0, -h / 2, 0, h / 2)
    g.add_color_stop_rgb(0, *hexc("#8FB6C4")); g.add_color_stop_rgb(1, *hexc("#D9E4D0")); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.rectangle(-w / 2 + 14, -h / 2 + 14, w - 28, w - 28); ctx.clip(); _icone(ctx, pista.get("icone", "duvida"), 0, -h / 2 + 14 + (w - 28) / 2, 66); ctx.restore()
    texto(ctx, pista.get("rotulo", ""), 0, h / 2 - 24, 30, cor=INK, contorno=None, sombra=False, max_w=w - 24)
    _pino(ctx, 0, -h / 2 + 2, ["#C0392B", "#2F6FB0", "#E0B020", "#2E8B57"][seed % 4])
    if pista.get("x_vermelho"):
        ctx.set_source_rgb(*hexc("#C0392B")); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(-w / 2 + 22, -h / 2 + 22); ctx.line_to(w / 2 - 22, w / 2 - 6 - h / 2 + 22); ctx.move_to(w / 2 - 22, -h / 2 + 22); ctx.line_to(-w / 2 + 22, w / 2 - 6 - h / 2 + 22); ctx.stroke()
    ctx.restore()
    return (x, y - h / 2 + 2 * 0)    # ponto do alfinete (aprox., sem giro)


def _linha(ctx, a, b, u, sag=26):
    """Barbante vermelho esticado de a a b (u 0..1 = quanto ja foi esticado), com pequena barriga e sombra na cortica."""
    if u <= 0:
        return
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + sag
    def pt(s):
        return ((1 - s) ** 2 * a[0] + 2 * (1 - s) * s * mx + s * s * b[0], (1 - s) ** 2 * a[1] + 2 * (1 - s) * s * my + s * s * b[1])
    for dx, dy, cor, lw, al in ((5, 8, (0.08, 0.04, 0.02), 5, 0.35), (0, 0, hexc("#C0392B"), 4.5, 1.0)):
        ctx.move_to(a[0] + dx, a[1] + dy)
        for i in range(1, 25):
            p = pt(u * i / 24); ctx.line_to(p[0] + dx, p[1] + dy)
        ctx.set_source_rgba(*cor, al); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


def fundo(ctx, t, cena):
    lugar = cena.get("lugar") or "sala_detetive"
    if IL.tipo(lugar):
        return IL.FUNDOS[IL.tipo(lugar)][0](ctx, t, cena)
    porao = lugar == "porao"
    K.gradiente_v(ctx, -MARG, CHAO_Y, "#1F2A2E" if not porao else "#2A2A30", "#34464C" if not porao else "#3A3A44")
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CHAO_Y + MARG); ctx.clip()
    if porao:      # tijolos
        for j in range(int(CHAO_Y / 60) + 6):
            for i in range(-1, 8):
                x = i * 170 + (85 if j % 2 else 0); y = j * 60 - 250
                ctx.rectangle(x + 3, y + 3, 164, 54); ctx.set_source_rgba(0.45, 0.3, 0.25, 0.28); ctx.fill()
    else:          # papel de parede listrado
        for i in range(-1, 14):
            ctx.rectangle(i * 90, -MARG, 44, CHAO_Y + 2 * MARG); ctx.set_source_rgba(1, 1, 1, 0.045); ctx.fill()
    K.aplica_grao(ctx, 0.5); ctx.restore()
    # rodape e chao de madeira
    papel(ctx, [(-MARG, CHAO_Y - 40), (W + MARG, CHAO_Y - 40), (W + MARG, CHAO_Y), (-MARG, CHAO_Y)], "#4A3626", 5, off=(0, 6), alpha=0.35, amp=0, suave=False)
    _madeira(ctx, -MARG, CHAO_Y, W + MARG, H + MARG, "#8A5C35", 11)
    for k in range(1, 7):
        y = CHAO_Y + (H - CHAO_Y) * (k / 6.0) ** 1.5; ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(0.1, 0.04, 0.02, 0.35); ctx.set_line_width(3); ctx.stroke()
    # quadro: prego/sombra na parede, moldura, cortica
    moldura = [(BX - 28, BY - 28), (BX + BW + 28, BY - 28), (BX + BW + 28, BY + BH + 28), (BX - 28, BY + BH + 28)]
    papel(ctx, moldura, "#5A3B22", 21, off=(14, 20), alpha=0.5, amp=0, suave=False, grao=0.3)
    _madeira(ctx, BX - 28, BY - 28, BX + BW + 28, BY + BH + 28, "#6B4A2B", 5, 5)
    ctx.save(); ctx.translate(BX, BY); ctx.set_source_surface(_cortica(), 0, 0); ctx.rectangle(0, 0, BW, BH); ctx.fill()
    g = cairo.LinearGradient(0, 0, 0, 60); g.add_color_stop_rgba(0, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0); ctx.rectangle(0, 0, BW, 60); ctx.set_source(g); ctx.fill()   # sombra interna da moldura
    ctx.restore()
    # prateleira com a base do quadro (apoio: o quadro nao flutua)
    papel(ctx, [(BX - 40, BY + BH + 28), (BX + BW + 40, BY + BH + 28), (BX + BW + 56, BY + BH + 62), (BX - 56, BY + BH + 62)], "#4A3626", 22, off=(10, 16), alpha=0.5, amp=0, suave=False, grao=0.3)
    # pistas, post-its, linha
    pistas = cena.get("pistas") or PISTAS_PADRAO
    pts = []
    for i, p in enumerate(pistas[:4]):
        fx, fy, rot = POS[i]
        pts.append((BX + fx * BW, BY + fy * BH - 116 + 2))
    t_l = cena.get("linha_t", 0.5); n = max(1, len(pts) - 1)
    seq = clamp((t - t_l) / (0.55 * n), 0, 1) * n   # progresso total da linha (0..n)
    for i in range(len(pts) - 1):
        _linha(ctx, pts[i], pts[i + 1], clamp(seq - i), sag=30 if i % 2 == 0 else -22)
    # post-it
    ctx.save(); ctx.translate(BX + BW * 0.50, BY + BH * 0.52); ctx.rotate(math.radians(-3))
    papel(ctx, [(-80, -60), (80, -60), (80, 62), (-80, 62)], "#F2D16B", 30, off=(6, 8), alpha=0.35, amp=0, suave=False, grao=0.4)
    texto(ctx, cena.get("postit", "ACHEI!"), 0, 4, 38, cor=INK, contorno=None, sombra=False, max_w=140); _pino(ctx, 0, -52, "#2F6FB0", 11); ctx.restore()
    for i, p in enumerate(pistas[:4]):
        fx, fy, rot = POS[i]; _polaroid(ctx, BX + fx * BW, BY + fy * BH, rot, p, 40 + i, t)
    if cena.get("carimbo"):
        tc = cena.get("carimbo_t", 2.6); k = clamp((t - tc) / 0.18)
        if k > 0:
            ctx.save(); ctx.translate(BX + BW / 2, BY + BH * 0.5); ctx.rotate(math.radians(-14)); s = 1 + 0.6 * (1 - ease_in_out(k)); ctx.scale(s, s)
            ctx.rectangle(-230, -60, 460, 120); ctx.set_source_rgba(*hexc("#C0392B"), 0.9 * k); ctx.set_line_width(10); ctx.stroke()
            texto(ctx, cena["carimbo"], 0, 0, 84, cor=hexc("#C0392B"), contorno=None, sombra=False, max_w=420); ctx.restore()
    # luz do abajur em cima + luz fria da janela
    g = cairo.RadialGradient(W * 0.5, BY - 80, 40, W * 0.5, BY + 200, 900); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.28); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


def pos_camada(ctx, t, camada, cena=None):
    if IL.tipo((cena or {}).get("lugar")):
        return IL.FUNDOS[IL.tipo(cena["lugar"])][1](ctx, t, camada, cena)
    if camada == "fundo":
        K.vinheta(ctx, 0.42, (0.02, 0.02, 0.04))
    elif camada == "primeiro_plano":     # mesa de detetive na frente: tampo (superficie de apoio) + frente escura
        topo, base = H * 0.745, H * 0.80
        papel(ctx, [(-MARG, topo), (W + MARG, topo), (W + MARG, base), (-MARG, base)], "#9A6A3E", 51, off=(0, -10), alpha=0.45, amp=0, suave=False, grao=0.3)
        _madeira(ctx, -MARG, topo, W + MARG, base, "#9A6A3E", 14, 5)
        ctx.rectangle(-MARG, base, W + 2 * MARG, H + MARG); ctx.set_source_rgb(*hexc("#3B2817")); ctx.fill()
        ctx.rectangle(-MARG, base, W + 2 * MARG, 10); ctx.set_source_rgba(0, 0, 0, 0.45); ctx.fill()
        ctx.save(); ctx.rectangle(-MARG, topo, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.3, (0.02, 0.02, 0.04)); ctx.restore()


def invest_caixa(ctx, st, t, pal, seed):
    """Caixa de arquivo com pastas e papeis saindo, apoiada no tampo da mesa (origem = base)."""
    papel(ctx, [(-70, -150), (-40, -190), (-20, -150)], "#F4EBD0", 1, off=(4, 5), alpha=0.25, amp=0, suave=False)
    papel(ctx, [(10, -150), (30, -205), (70, -150)], "#D9E4B0", 2, off=(4, 5), alpha=0.25, amp=0, suave=False)
    corpo = [(-110, 0), (-110, -160), (110, -160), (110, 0)]
    papel(ctx, corpo, "#C79A5E", 3, off=(9, 8), alpha=0.35, amp=0, suave=False)
    papel(ctx, [(-120, -160), (120, -160), (120, -190), (-120, -190)], "#B8884D", 4, off=(5, 6), alpha=0.3, amp=0, suave=False)   # tampa
    papel(ctx, [(-60, -112), (60, -112), (60, -48), (-60, -48)], "#F4EBD0", 5, off=(2, 2), alpha=0.2, amp=0, suave=False, borda=False)  # etiqueta
    texto(ctx, "CASO", 0, -80, 44, cor=hexc("#C0392B"), contorno=None, sombra=False, max_w=100)
    ctx.set_source_rgba(0.3, 0.15, 0.05, 0.5); ctx.rectangle(-30, -158, 60, 14); ctx.fill()   # alca
    return {"corpo": (-120, -205, 120, 0)}


OBJETOS = {"invest_caixa": invest_caixa}
BASE_SOMBRA = {"invest_caixa": (0, 125)}

OBJETOS.update(IL.OBJETOS)
BASE_SOMBRA.update(IL.BASE_SOMBRA)
