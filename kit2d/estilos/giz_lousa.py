"""Estilo giz_lousa: sala de aula com lousa verde-escura, moldura de madeira, canaleta com giz e apagador. O que esta escrito na lousa e'
desenhado de verdade com traco de giz GRANULADO que se revela aos poucos (animacao de traco, nao pula pronto), sobre manchas de apagador.
A Pipo e' o modelo de sempre na frente da lousa, no chao; so ganha o capelo. O giz nunca passa por cima dela.
Lugares (cena["lugar"]): sala_aula (padrao: "minha ideia:" + lampada + setas) | ciencia (atomo + equacao).
cena["titulo"] troca o texto; cena["lousa_t"] = quando comeca a desenhar (padrao 0.3 s); cena["lousa_dur"] = duracao (padrao 3.2 s)."""
import math
import cairo
import numpy as np
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, mix, escurece, clareia, elipse_sombra, gradiente_v
from estilo import pts_elipse, path_suave, INK, clamp, ease_in_out
import estilo as E

PALETA = ["#2C4A3C", "#22372D", "#F4F1E6", "#F2D16B", "#EFA3B5", "#8FD0E8", "#8A5A33", "#D9D2B8"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_giz"
SFX = {"giz": "procedural:riscar", "apagar": "procedural:folha", "toc": "procedural:click", "ding": "procedural:ding",
       "pop": "procedural:pop", "revela": "procedural:whoosh", "pagina": "procedural:pagina_pop"}
ACESSORIO_PIPO = "capelo"
PREVIA = {"lugar": "sala_aula", "objeto": {"tipo": "giz_livros", "x": 0.80, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["giz", 0.3, 0.35], ["toc", 2.5, 0.4]]}

LX, LY, LW_, LH = 70, 150, 940, 800     # lousa (mundo): x, y, largura, altura
GIZ = {"b": (0.96, 0.95, 0.9), "a": (0.95, 0.82, 0.42), "r": (0.94, 0.64, 0.72), "c": (0.56, 0.82, 0.92)}
_c = {}


def _mascara_giz():
    """Mascara de alfa granulada: o giz so cobre parte dos graos da lousa (falhas e pontos)."""
    if "m" in _c:
        return _c["m"][0]
    r = np.random.default_rng(5); n = 256
    a = np.clip(0.55 + 0.45 * r.random((n, n)) ** 0.7 - 0.5 * (r.random((n, n)) > 0.86), 0.12, 1)
    buf = np.zeros((n, n, 4), np.uint8); buf[..., 3] = (a * 255).astype(np.uint8)
    d = bytearray(buf.tobytes())
    s = cairo.ImageSurface.create_for_data(d, cairo.FORMAT_ARGB32, n, n, n * 4)
    p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT)
    _c["m"] = (p, d, s)
    return p


def _po(ctx, forca=1.0):
    """Po de giz e riscos de apagador (translucido), cacheado: usado na lousa inteira."""
    k = ("po", forca)
    if k in _c:
        return _c[k][0]
    r = np.random.default_rng(9); n = 256
    a = (r.random((n, n)) ** 9) * 0.9 * forca
    buf = np.zeros((n, n, 4), np.uint8); buf[..., 0] = buf[..., 1] = buf[..., 2] = (a * 240).astype(np.uint8); buf[..., 3] = (a * 255).astype(np.uint8)
    d = bytearray(buf.tobytes())
    s = cairo.ImageSurface.create_for_data(d, cairo.FORMAT_ARGB32, n, n, n * 4)
    p = cairo.SurfacePattern(s); p.set_extend(cairo.EXTEND_REPEAT)
    _c[k] = (p, d, s)
    return p


# ---------------- tracos de giz que se desenham
def _amostra(pts, passo=6):
    out = [pts[0]]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d = math.hypot(x1 - x0, y1 - y0); n = max(1, int(d / passo))
        out += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(1, n + 1)]
    return out


def arco(cx, cy, rx, ry, a0=0, a1=360, n=40):
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def _comprimento(p):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:]))


def revela(ctx, tracos, prog, lw=9, q=0):
    """tracos = [(pontos, cor 'b'|'a'|'r'|'c')]. prog 0..1 revela os tracos em sequencia (por comprimento). Giz: linha tremida com falhas."""
    tracos = [(_amostra(p), c) for p, c in tracos]
    total = sum(_comprimento(p) for p, _ in tracos) or 1
    quer = prog * total; feito = 0
    import random
    for k, (p, c) in enumerate(tracos):
        L = _comprimento(p)
        if quer <= feito:
            break
        frac = min(1.0, (quer - feito) / L) if L else 1; feito += L
        n = max(2, int(len(p) * frac))
        r = random.Random(k * 31 + q)
        q_ = p[:n]
        for passo, (lwk, al) in enumerate(((lw, 0.78), (lw * 0.55, 0.9))):
            ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.set_dash([14 + r.random() * 12, 1.5 + r.random() * 3], r.random() * 20)
            ctx.move_to(q_[0][0] + r.uniform(-1, 1), q_[0][1] + r.uniform(-1, 1))
            for x, y in q_[1:]:
                ctx.line_to(x + r.uniform(-1.2, 1.2), y + r.uniform(-1.2, 1.2))
            ctx.set_source_rgba(*GIZ[c], al); ctx.set_line_width(lwk); ctx.stroke(); ctx.restore()
        # pontinhos de po de giz ao lado do traco
        for i in range(0, n, 3):
            if r.random() < 0.5:
                x, y = q_[i]; ctx.arc(x + r.uniform(-9, 9), y + r.uniform(-9, 9), r.uniform(0.8, 2), 0, math.tau)
                ctx.set_source_rgba(*GIZ[c], 0.5); ctx.fill()


def texto_giz(ctx, s, x, y, tam, prog, cor="b"):
    """Texto manuscrito que aparece da esquerda para a direita (clip que anda) com a ponta do giz na frente."""
    ctx.save()
    ctx.select_font_face(E.FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(tam)
    w = ctx.text_extents(s)[4]
    ctx.rectangle(x - 10, y - tam * 1.1, (w + 20) * clamp(prog), tam * 1.6); ctx.clip()
    ctx.move_to(x, y); ctx.text_path(s)
    ctx.set_source_rgba(*GIZ[cor], 0.95); ctx.fill_preserve()
    ctx.set_line_width(2.2); ctx.set_source_rgba(*GIZ[cor], 0.7); ctx.stroke()
    ctx.restore()
    return w


# ---------------- doodles (coordenadas da lousa; origem no canto superior esquerdo)
def _lampada(ox, oy, s=1.0):
    c = lambda pts: [(ox + x * s, oy + y * s) for x, y in pts]
    return [(c(arco(0, 0, 70, 70, 140, 400, 30)), "a"), (c([(-34, 62), (-30, 100), (30, 100), (34, 62)]), "b"),
            (c([(-30, 118), (30, 118)]), "b"), (c([(-18, 136), (18, 136)]), "b"),
            (c([(-100, -90), (-130, -112)]), "a"), (c([(0, -112), (0, -150)]), "a"), (c([(100, -90), (130, -112)]), "a"),
            (c([(-34, 62), (-16, 10), (0, 40), (16, 10), (34, 62)]), "r")]


def _atomo(ox, oy, s=1.0):
    out = []
    for ang in (0, 60, 120):
        pts = []
        for i in range(41):
            a = math.tau * i / 40
            x, y = 130 * math.cos(a), 46 * math.sin(a); ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            pts.append((ox + (x * ca - y * sa) * s, oy + (x * sa + y * ca) * s))
        out.append((pts, "c"))
    out.append(([(ox + 12 * math.cos(math.tau * i / 16) * s, oy + 12 * math.sin(math.tau * i / 16) * s) for i in range(17)], "a"))
    return out


def _seta(x0, y0, x1, y1, cor="r"):
    a = math.atan2(y1 - y0, x1 - x0); h = 26
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2 - 22
    return [([(x0, y0), (mx, my), (x1, y1)], cor), ([(x1 - h * math.cos(a - 0.5), y1 - h * math.sin(a - 0.5)), (x1, y1), (x1 - h * math.cos(a + 0.5), y1 - h * math.sin(a + 0.5))], cor)]


def _estrela(ox, oy, r=36):
    p = [(ox + (r if i % 2 == 0 else r * 0.42) * math.sin(math.pi * i / 5), oy - (r if i % 2 == 0 else r * 0.42) * math.cos(math.pi * i / 5)) for i in range(11)]
    return [(p, "a")]


def _conteudo(lugar):
    """Desenhos nas areas livres da lousa (a Pipo fica na frente do meio-esquerdo: x 190 a 510, abaixo de y 480)."""
    if lugar == "ciencia":
        return _estrela(130, 330, 34) + _seta(200, 330, 520, 330) + _atomo(740, 400, 0.95) + [([(120, 470), (170, 470), (170, 490), (120, 490), (120, 510), (170, 510)], "b"), ([(210, 490), (300, 490)], "b")]
    return _estrela(130, 330, 34) + _seta(200, 330, 520, 330) + _lampada(740, 400, 1.0) + _seta(760, 560, 760, 700, "c") + [(arco(760, 740, 50, 36), "b")]


def _lousa(ctx, t, cena):
    lugar = cena.get("lugar") or "sala_aula"
    # moldura de madeira, superficie verde com mancha de apagador e po
    ctx.save(); ctx.translate(12, 14); ctx.rectangle(LX - 26, LY - 26, LW_ + 52, LH + 52); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); ctx.restore()
    ctx.rectangle(LX - 26, LY - 26, LW_ + 52, LH + 52); ctx.set_source_rgb(*hexc("#8A5A33")); ctx.fill()
    ctx.rectangle(LX - 26, LY - 26, LW_ + 52, 10); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    ctx.save()
    ctx.rectangle(LX, LY, LW_, LH); ctx.set_source_rgb(*hexc("#2C4A3C")); ctx.fill_preserve(); ctx.clip()
    g = cairo.RadialGradient(LX + LW_ * 0.45, LY + LH * 0.4, 100, LX + LW_ * 0.45, LY + LH * 0.4, LW_ * 0.8)
    g.add_color_stop_rgba(0, 0.5, 0.65, 0.55, 0.20); g.add_color_stop_rgba(1, 0, 0.05, 0.02, 0.35); ctx.set_source(g); ctx.paint()
    for i, (x, y, w, h, rot) in enumerate(((120, 160, 520, 120, -0.18), (420, 520, 460, 110, 0.12), (140, 640, 380, 100, -0.08), (600, 230, 300, 90, 0.2))):
        ctx.save(); ctx.translate(LX + x + w / 2, LY + y + h / 2); ctx.rotate(rot)   # faixa larga de apagador
        ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source_rgba(0.85, 0.92, 0.88, 0.075); ctx.fill(); ctx.restore()
    ctx.set_source(_po(1.0)); ctx.paint()
    # giz: titulo + doodles, revelados com o tempo
    t0, dur = cena.get("lousa_t", 0.3), cena.get("lousa_dur", 3.2)
    p = clamp((t - t0) / dur)
    ctx.translate(LX, LY)
    ctx.push_group()
    titulo = cena.get("titulo", "minha ideia:" if lugar != "ciencia" else "como funciona?")
    texto_giz(ctx, titulo, 70, 130, 92, clamp(p / 0.28))
    ctx.move_to(70, 150)   # sublinhado
    if p > 0.28:
        revela(ctx, [([(70, 156), (330, 150), (620, 158)], "a")], clamp((p - 0.28) / 0.1), 8, q=int(t * 8))
    revela(ctx, _conteudo(lugar), clamp((p - 0.36) / 0.64), 9, q=int(t * 8))
    grupo = ctx.pop_group()
    ctx.set_source(grupo); ctx.mask(_mascara_giz())
    ctx.restore()


def _sala(ctx, t, cena):
    lugar = cena.get("lugar") or "sala_aula"
    gradiente_v(ctx, -MARG, CHAO_Y, "#CFC8AE", "#B9B196")
    gradiente_v(ctx, CHAO_Y - 240, CHAO_Y, "#7FA08C", "#6C8D7A")             # parede de baixo (lambri verde)
    ctx.rectangle(-MARG, CHAO_Y - 244, W + 2 * MARG, 8); ctx.set_source_rgb(*hexc("#F4F1E6")); ctx.fill()
    _lousa(ctx, t, cena)
    # canaleta da lousa com giz e apagador (apoiados na canaleta)
    ty = LY + LH + 26
    ctx.rectangle(LX - 40, ty, LW_ + 80, 30); ctx.set_source_rgb(*hexc("#6E4524")); ctx.fill()
    ctx.rectangle(LX - 40, ty, LW_ + 80, 8); ctx.set_source_rgba(1, 1, 1, 0.2); ctx.fill()
    elipse_sombra(ctx, LX + 220, ty + 8, 110, 12, 0.35)
    ctx.rectangle(LX + 130, ty - 50, 180, 50); ctx.set_source_rgb(*hexc("#4A3B33")); ctx.fill()      # apagador de feltro
    ctx.rectangle(LX + 130, ty - 50, 180, 20); ctx.set_source_rgb(*hexc("#E4D9A8")); ctx.fill()
    for i, c in enumerate(("#F4F1E6", "#F2D16B", "#EFA3B5")):
        ctx.save(); ctx.translate(LX + 600 + i * 46, ty - 10)
        ctx.rectangle(-6, -52 + i * 8, 12, 52 - i * 8); ctx.set_source_rgb(*hexc(c)); ctx.fill(); ctx.restore()
        elipse_sombra(ctx, LX + 600 + i * 46, ty + 4, 22, 5, 0.3)
    # relogio de parede acima da lousa
    ctx.save(); ctx.translate(W - 140, 70)
    ctx.arc(0, 0, 54, 0, math.tau); ctx.set_source_rgb(*hexc("#F4F1E6")); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#4A3B33")); ctx.set_line_width(7); ctx.stroke()
    for h_, l_, w_ in ((t * 0.1, 30, 6), (t * 1.2, 42, 4)):
        ctx.move_to(0, 0); ctx.line_to(l_ * math.sin(h_), -l_ * math.cos(h_)); ctx.set_line_width(w_); ctx.set_source_rgb(*hexc("#2B2420")); ctx.stroke()
    ctx.restore()
    ctx.rectangle(-MARG, CHAO_Y - 16, W + 2 * MARG, 16); ctx.set_source_rgb(*hexc("#4A3B33")); ctx.fill()   # rodape
    gradiente_v(ctx, CHAO_Y, H + MARG, "#A9805A", "#6E4F36")
    for k in range(1, 7):   # tabuas do assoalho
        y = CHAO_Y + k * (H - CHAO_Y) / 6.5
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(0.2, 0.1, 0.04, 0.3); ctx.set_line_width(3); ctx.stroke()


def fundo(ctx, t, cena):
    _sala(ctx, t, cena)


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.3)
    elif camada == "primeiro_plano":
        # po de giz caindo no chao (so na faixa do piso, abaixo dos pes) e luz suave: nada cobre a Pipo
        ctx.save(); ctx.rectangle(-MARG, H * 0.70, W + 2 * MARG, H); ctx.clip()
        for i in range(16):
            x = (i * 173 + 40) % W; y = H * 0.72 + (i * 97) % 480
            ctx.arc(x, y, 2 + i % 3, 0, math.tau); ctx.set_source_rgba(0.96, 0.95, 0.9, 0.25); ctx.fill()
        K.vinheta(ctx, 0.2)
        ctx.restore()


# ---------------- objeto da previa: pilha de livros com maca e regua, apoiada no chao
def giz_livros(ctx, st, t, pal, seed):
    ctx.save()
    livros = [("#B2362B", 300, 58, -5), ("#2F6EA8", 270, 52, 4), ("#3E8F4F", 240, 48, -3)]
    y = 0
    for cor, w, h, rot in livros:
        ctx.save(); ctx.translate(0, y); ctx.rotate(math.radians(rot) * 0.4)
        ctx.save(); ctx.translate(8, 6); ctx.rectangle(-w / 2, -h, w, h); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); ctx.restore()
        ctx.rectangle(-w / 2, -h, w, h); ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.rectangle(-w / 2 + 18, -h + 4, w - 22, h - 8); ctx.set_source_rgb(*hexc("#F4EBD0")); ctx.fill()                # folhas
        for k in range(3):
            ctx.move_to(-w / 2 + 22, -h + 14 + k * 12); ctx.line_to(w / 2 - 6, -h + 14 + k * 12); ctx.set_source_rgba(0.5, 0.4, 0.3, 0.4); ctx.set_line_width(2); ctx.stroke()
        ctx.rectangle(-w / 2, -h, 20, h); ctx.set_source_rgb(*escurece(hexc(cor), 0.18)); ctx.fill()                       # lombada
        ctx.restore()
        y -= h
    ctx.save(); ctx.translate(30, y)   # maca em cima da pilha
    ctx.save(); ctx.translate(6, 6); ctx.arc(0, -44, 48, 0, math.tau); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill(); ctx.restore()
    pts = [(-46, -50), (-30, -86), (0, -80), (30, -86), (46, -50), (30, -6), (0, -2), (-30, -6)]
    path_suave(ctx, pts, True); ctx.set_source_rgb(*hexc("#D63E3E")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(-18, -58, 10, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
    ctx.move_to(0, -80); ctx.curve_to(2, -96, 6, -104, 12, -110); ctx.set_source_rgb(*hexc("#5A3A1E")); ctx.set_line_width(6); ctx.stroke()
    path_suave(ctx, [(10, -104), (34, -126), (56, -112), (34, -98)], True); ctx.set_source_rgb(*hexc("#4FAF5B")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    ctx.restore()
    return {"corpo": (-155, y - 130, 155, 0)}


OBJETOS = {"giz_livros": giz_livros}
BASE_SOMBRA = {"giz_livros": (0, 170)}
