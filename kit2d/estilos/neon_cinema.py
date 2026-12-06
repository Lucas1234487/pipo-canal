"""Estilo neon_cinema: sala escura de cinema com letreiro de neon ciano/magenta. Titulo de capitulo grande, condensado e so em contorno
("CENA 2"), tira de filme rolando no topo, feixe de projetor, chao em grade (synthwave) e poltronas em silhueta na frente. Glow = desfoque somado
(cache por processo; a luz pulsa/cintila so pelo brilho do halo). A Pipo e' o modelo de sempre, de pe no palco, com cartola de neon.
cenas.json: cena["titulo"] (padrao "CENA 1") e cena["subtitulo"] (padrao "CAPITULO"). Lugares: cinema (padrao) | estreia (mesmos, so mais magenta)."""
import math
import cairo
import numpy as np
from PIL import Image, ImageFilter
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc
from estilos.maquete import _para_pil, _para_surf

PALETA = ["#07050F", "#1B0B3A", "#00E5FF", "#FF2BD6", "#FFFFFF", "#7A2BFF", "#2A0A22", "#FFB020"]
FONTE = ("Inter", 800)
TRILHA = "procedural:ambiente_neon"
SFX = {"zumbido": "procedural:zumbido_duo", "click": "procedural:click", "riser": "procedural:riser", "thump": "procedural:thump",
       "ding": "procedural:ding", "revela": "procedural:whoosh", "pop": "procedural:pop"}
ACESSORIO_PIPO = "cartola_neon"
PREVIA = {"lugar": "cinema", "cena": {"titulo": "CENA 2", "subtitulo": "CAPÍTULO"},
          "objeto": {"tipo": "neon_pipoca", "x": 0.80, "y": 0.74, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["thump", 0.2, 0.5], ["zumbido", 1.6, 0.25]]}

CIANO, MAGENTA = (0.0, 0.9, 1.0), (1.0, 0.17, 0.84)
SW, SH = W + 2 * MARG, H + 2 * MARG
HORIZ = 1090
_cache = {}


def _neon(ctx, cor, lw, alpha=1.0):
    """Tubo de neon sobre o caminho atual: halo fino na cor, nucleo claro por dentro (o glow grande vem do desfoque somado depois)."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*cor, 0.55 * alpha); ctx.set_line_width(lw * 2.0); ctx.stroke_preserve()
    ctx.set_source_rgba(*cor, alpha); ctx.set_line_width(lw); ctx.stroke_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.9 * alpha); ctx.set_line_width(max(1.5, lw * 0.35)); ctx.stroke()


def _brilho(surf_im, raios=(10, 34)):
    """Glow: soma de desfoques gaussianos (calculados em metade da resolucao)."""
    peq = surf_im.resize((surf_im.width // 2, surf_im.height // 2), Image.BILINEAR)
    a = [np.asarray(peq.filter(ImageFilter.GaussianBlur(r / 2.0))).astype(np.float32) for r in raios]
    tot = np.clip(a[0] * 1.1 + a[1] * 1.3, 0, 255).astype(np.uint8)
    return Image.fromarray(tot, "RGB").resize(surf_im.size, Image.BILINEAR)


def _texto_condensado(ctx, s, cx, base, tam, maxw):
    ctx.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(tam)
    xb, yb, tw, th, xa, _ = ctx.text_extents(s)
    k = 0.76
    if tw * k > maxw:
        k = maxw / tw
    ctx.save(); ctx.translate(cx - (tw / 2 + xb) * k, base); ctx.scale(k, 1); ctx.move_to(0, 0); ctx.text_path(s); ctx.restore()


def _desenha_neon(ctx, titulo, sub, magenta_forte):
    cor_t = MAGENTA if not magenta_forte else (1.0, 0.1, 0.6)
    # chao em grade (convergindo para o horizonte) com fade perto do horizonte
    ctx.save(); ctx.rectangle(-MARG, HORIZ, SW, SH); ctx.clip()
    for i in range(-16, 17):
        xb = 540 + i * 210
        ctx.move_to(540 + i * 12, HORIZ); ctx.line_to(xb, 2300); ctx.set_source_rgba(*MAGENTA, 0.75); ctx.set_line_width(4); ctx.stroke()
    for k in range(1, 18):
        y = HORIZ + 26 * k ** 1.75
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(*MAGENTA, min(0.85, 0.2 + k * 0.07)); ctx.set_line_width(2 + k * 0.35); ctx.stroke()
    ctx.restore()
    ctx.move_to(-MARG, HORIZ); ctx.line_to(W + MARG, HORIZ); _neon(ctx, CIANO, 7)                     # horizonte do palco
    # titulo do capitulo (so contorno, condensado)
    _texto_condensado(ctx, titulo, 540, 560, 300, 900); ctx.set_line_width(12); _neon(ctx, cor_t, 12)
    _texto_condensado(ctx, sub, 540, 330, 84, 760); _neon(ctx, CIANO, 6)
    # molduras finas laterais (colunas de neon)
    for x in (46, W - 46):
        ctx.move_to(x, 330); ctx.line_to(x, HORIZ); _neon(ctx, CIANO, 5, 0.8)


def _cache_cena(titulo, sub, forte):
    k = (titulo, sub, forte)
    if k in _cache:
        return _cache[k]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH)
    c = cairo.Context(s); c.set_source_rgb(0, 0, 0); c.paint(); c.translate(MARG, MARG)
    _desenha_neon(c, titulo, sub, forte); s.flush()
    nitido = _para_pil(s)
    brilho = _brilho(nitido)
    r = (_para_surf(nitido), _para_surf(brilho))
    _cache[k] = r
    return r


PITCH = 230


def _cache_tira():
    if "tira" in _cache:
        return _cache["tira"]
    w, h = SW + 2 * PITCH, 190
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    c = cairo.Context(s); c.set_source_rgb(0, 0, 0); c.paint()
    c.rectangle(0, 20, w, h - 40); c.set_source_rgb(*hexc("#120A26")); c.fill()
    for i in range(int(w // PITCH) + 1):
        x = i * PITCH + 34
        for yy in (28, h - 50):      # furos de perfuracao
            c.rectangle(x + 40, yy, 38, 22); c.set_source_rgb(0, 0, 0); c.fill()
            c.rectangle(x + 120, yy, 38, 22); c.fill()
        c.rectangle(x, 62, PITCH - 68, h - 124); c.set_source_rgb(*hexc("#241046")); c.fill()
        c.rectangle(x, 62, PITCH - 68, h - 124); _neon(c, MAGENTA if i % 2 else CIANO, 4, 0.9)
        cx, cy = x + (PITCH - 68) / 2, h / 2    # icone dentro do quadro: estrela / triangulo
        if i % 3 == 0:
            for a in range(10):
                r = 24 if a % 2 == 0 else 10
                (c.move_to if a == 0 else c.line_to)(cx + math.cos(a * math.pi / 5 - math.pi / 2) * r, cy + math.sin(a * math.pi / 5 - math.pi / 2) * r)
            c.close_path(); _neon(c, (1.0, 0.7, 0.2), 3)
        elif i % 3 == 1:
            c.move_to(cx - 16, cy + 18); c.line_to(cx + 22, cy); c.line_to(cx - 16, cy - 18); c.close_path(); _neon(c, CIANO, 3)
    for yy in (20, h - 20):
        c.move_to(0, yy); c.line_to(w, yy); _neon(c, CIANO, 4, 0.9)
    s.flush()
    nit = _para_pil(s); bri = _brilho(nit, (8, 22))
    _cache["tira"] = (_para_surf(nit), _para_surf(bri))
    return _cache["tira"]


def _soma(ctx, surf, x, y, alpha=1.0):
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source_surface(surf, x, y); ctx.paint_with_alpha(alpha); ctx.restore()


def fundo(ctx, t, cena):
    if NL.tipo(cena.get("lugar")):          # sala: neon_lugares.py (H 06/12, Papai Noel)
        return NL.fundo_sala(ctx, t, cena)
    lugar = cena.get("lugar") or "cinema"
    titulo = str(cena.get("titulo") or "CENA 1").upper(); sub = str(cena.get("subtitulo") or "CAPÍTULO").upper()
    g = cairo.LinearGradient(0, -MARG, 0, SH)
    g.add_color_stop_rgb(0, *hexc("#07050F")); g.add_color_stop_rgb(0.5, *hexc("#1B0B3A")); g.add_color_stop_rgb(1, *hexc("#0A0618"))
    ctx.rectangle(-MARG, -MARG, SW, SH); ctx.set_source(g); ctx.fill()
    # feixe do projetor (cone de luz do alto)
    cone = cairo.LinearGradient(0, 0, 0, 1250); cone.add_color_stop_rgba(0, 0.7, 0.9, 1, 0.20); cone.add_color_stop_rgba(1, 0.7, 0.9, 1, 0)
    ctx.move_to(700, -20); ctx.line_to(820, -20); ctx.line_to(960, 1250); ctx.line_to(120, 1250); ctx.close_path(); ctx.set_source(cone); ctx.fill()
    # luz pulsante + cintilar leve ocasional
    pulso = 0.82 + 0.18 * math.sin(t * 3.0)
    if math.sin(t * 13.0) * math.sin(t * 5.3) > 0.93:
        pulso *= 0.7
    (ns, nd), (bs, bd) = _cache_cena(titulo, sub, lugar == "estreia")
    _soma(ctx, bs, -MARG, -MARG, pulso); _soma(ctx, ns, -MARG, -MARG, 1.0)
    # tira de filme rolando
    (ts, td), (tbs, tbd) = _cache_tira()
    off = -MARG - ((t * 70) % PITCH)
    _soma(ctx, tbs, off, 70, pulso * 0.9); _soma(ctx, ts, off, 70, 1.0)


def _pipo(cena):
    for e in (cena or {}).get("elementos", []):
        if e.get("tipo") == "pipo":
            return e
    return None


def pos_camada(ctx, t, camada, cena=None):
    if cena and NL.tipo(cena.get("lugar")):
        return NL.pos_camada_sala(ctx, t, camada, cena)
    if camada == "fundo":
        K.vinheta(ctx, 0.5, (0.0, 0.0, 0.04))
    elif camada == "personagem":
        e = _pipo(cena)
        px, py = (e["x"] * W, e["y"] * H + 290 * e.get("escala", 1)) if e else (540, 1200)
        for cor, rx, ry, a in ((MAGENTA, 330, 60, 0.35), (CIANO, 200, 36, 0.35)):    # poca de luz neon no palco
            ctx.save(); ctx.translate(px, py); ctx.scale(rx, ry)
            g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, *cor, a * (0.85 + 0.15 * math.sin(t * 3))); g.add_color_stop_rgba(1, *cor, 0)
            ctx.set_source(g); ctx.arc(0, 0, 1, 0, math.tau); ctx.fill(); ctx.restore()
    elif camada == "primeiro_plano":
        # poltronas em silhueta na frente (costas dobradas com luz de contorno magenta)
        for i in range(-1, 6):
            x = i * 250 - 40 + (i % 2) * 14; topo = 1745 + (i % 2) * 22
            ctx.move_to(x, 1960); ctx.line_to(x, topo + 50); ctx.curve_to(x, topo - 6, x + 30, topo - 20, x + 125, topo - 20)
            ctx.curve_to(x + 220, topo - 20, x + 250, topo - 6, x + 250, topo + 50); ctx.line_to(x + 250, 1960); ctx.close_path()
            ctx.set_source_rgb(*hexc("#14061E")); ctx.fill_preserve()
            ctx.set_source_rgba(*MAGENTA, 0.35); ctx.set_line_width(10); ctx.stroke_preserve(); ctx.set_source_rgba(1, 0.5, 0.9, 0.85); ctx.set_line_width(3); ctx.stroke()


# ---------------- objeto da previa: balde de pipoca de cinema (listrado) no palco, com luz de contorno ciano/magenta
def neon_pipoca(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, 110)
    K.elipse_sombra(ctx, 0, 4, 150, 22, 0.6)
    topo, base = -250, 0
    cx = lambda y, lado: lado * (95 + (base - y) * -0.12)   # mais largo em cima
    corpo = [(cx(topo, -1), topo), (cx(topo, 1), topo), (cx(base, 1), base), (cx(base, -1), base)]
    ctx.save(); ctx.move_to(*corpo[0]); [ctx.line_to(*p) for p in corpo[1:]]; ctx.close_path(); ctx.clip()
    for i in range(-7, 8):
        ctx.rectangle(i * 26 - 13, topo - 10, 26, 270); ctx.set_source_rgb(*(hexc("#E63946") if i % 2 else hexc("#F8F1E4"))); ctx.fill()
    g = cairo.LinearGradient(-130, 0, 130, 0); g.add_color_stop_rgba(0, *CIANO, 0.55); g.add_color_stop_rgba(0.35, 0, 0, 0, 0); g.add_color_stop_rgba(0.7, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, *MAGENTA, 0.55)
    ctx.rectangle(-140, topo, 280, 260); ctx.set_source(g); ctx.fill(); ctx.restore()
    ctx.move_to(*corpo[0]); [ctx.line_to(*p) for p in corpo[1:]]; ctx.close_path(); ctx.set_source_rgba(0.1, 0.03, 0.12, 0.9); ctx.set_line_width(5); ctx.stroke()
    for (px, py, r) in ((-80, -262, 36), (-30, -290, 40), (28, -285, 38), (78, -262, 36), (-52, -245, 30), (50, -248, 30), (0, -318, 34), (-95, -296, 24), (96, -296, 24)):
        ctx.arc(px, py, r, 0, math.tau); ctx.set_source_rgb(*hexc("#FFF1C4")); ctx.fill()
        ctx.arc(px - 8, py - 6, r * 0.55, 0, math.tau); ctx.set_source_rgb(*hexc("#FFE08A")); ctx.fill()
        ctx.arc(px, py, r, 0, math.tau); ctx.set_source_rgba(0.3, 0.1, 0.1, 0.8); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(cx(topo, -1) - 8, topo); ctx.line_to(cx(topo, 1) + 8, topo); ctx.set_source_rgb(*hexc("#F8F1E4")); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    return {"corpo": (-150, -240, 150, 115)}


OBJETOS = {"neon_pipoca": neon_pipoca}
BASE_SOMBRA = {"neon_pipoca": (110, 150)}


from estilos import neon_lugares as NL      # noqa: E402 (depois das funcoes que ele importa)
OBJETOS.update(NL.OBJETOS)
BASE_SOMBRA.update(NL.BASE_SOMBRA)
