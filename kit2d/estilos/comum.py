"""Ferramentas compartilhadas pelos estilos (textura de papel, sombra projetada, balanco, chao).
Tudo em coordenadas do mundo (tela W x H = 1080 x 1920, antes da camera)."""
import math, random
import cairo
import numpy as np
from estilo import W, H, INK, hexc, mix, escurece, clareia, path_suave, jitter, pts_elipse

CHAO_Y = int(H * 0.60)      # linha do chao de todos os estilos: os pes da Pipo (y 0,48 a 0,52) caem 3 a 6 % abaixo dela
MARG = 260                  # o fundo passa da borda da tela para a camera poder mexer
_grao = {}


def cor(h):
    return hexc(h) if isinstance(h, str) else h


def padrao_grao(tom="papel", tam=256, forca=1.0):
    """Padrao repetido de grao de papel (RGBA translucido): pontos claros e escuros + fibras. Cacheado."""
    k = (tom, tam, forca)
    if k in _grao:
        return _grao[k][0]
    r = np.random.default_rng(7 + len(tom))
    claro = r.random((tam, tam)) ** 6; escuro = r.random((tam, tam)) ** 6
    a = np.clip(claro * 0.5 + escuro * 0.45, 0, 1) * forca
    cor_ = np.where(claro[..., None] > escuro[..., None], 255, 40)
    for _ in range(int(tam * 0.5)):                     # fibras curtas
        x, y, l = r.integers(0, tam), r.integers(0, tam), r.integers(4, 14)
        for j in range(l):
            a[(y + j // 3) % tam, (x + j) % tam] = max(a[(y + j // 3) % tam, (x + j) % tam], 0.16 * forca)
    buf = np.zeros((tam, tam, 4), np.uint8)
    buf[..., 0] = (cor_[..., 0] * a).astype(np.uint8); buf[..., 1] = buf[..., 0]; buf[..., 2] = buf[..., 0]   # premultiplicado, cinza
    buf[..., 3] = (a * 255).astype(np.uint8)
    dados = bytearray(buf.tobytes())
    surf = cairo.ImageSurface.create_for_data(dados, cairo.FORMAT_ARGB32, tam, tam, tam * 4)
    p = cairo.SurfacePattern(surf); p.set_extend(cairo.EXTEND_REPEAT)
    _grao[k] = (p, dados, surf)
    return p


def aplica_grao(ctx, forca=1.0, tom="papel"):
    """Pinta o grao no caminho/clip atual (chame depois de clip())."""
    ctx.set_source(padrao_grao(tom, forca=forca)); ctx.paint()


def balanco(t, seed, graus=1.2, vel=0.9):
    return math.radians(graus) * math.sin(t * vel + seed * 1.7)


def _caminho(ctx, p, suave=True):
    if suave:
        path_suave(ctx, p, True)
    else:
        ctx.move_to(*p[0])
        for q in p[1:]:
            ctx.line_to(*q)
        ctx.close_path()


def sombra_projetada(ctx, pts, off=(7, 10), alpha=0.32, passos=4, suave=True):
    """Sombra offset borrada (varias copias translucidas) de uma forma: da profundidade ao recorte de papel."""
    for i in range(passos, 0, -1):
        k = i / passos
        ctx.save(); ctx.translate(off[0] * (0.55 + 0.6 * k), off[1] * (0.55 + 0.6 * k))
        _caminho(ctx, pts, suave)
        ctx.set_source_rgba(0.08, 0.04, 0.12, alpha / passos * (1.4 if i == 1 else 1)); ctx.fill(); ctx.restore()


def papel(ctx, pts, cor_, seed=1, off=(7, 10), alpha=0.32, amp=1.4, grao=0.6, borda=True, suave=True):
    """Peca de papel recortado: sombra projetada + preenchimento + grao + borda clara em cima/esquerda e escura embaixo/direita."""
    cor_ = cor(cor_)
    p = jitter(pts, amp, seed) if amp else pts
    sombra_projetada(ctx, p, off, alpha, suave=suave)
    ctx.save()
    _caminho(ctx, p, suave)
    ctx.set_source_rgb(*cor_); ctx.fill_preserve(); ctx.clip()
    if grao:
        aplica_grao(ctx, grao)
    ctx.restore()
    if borda:   # espessura do papel: fio claro por cima, fio escuro por baixo (deslocamentos de 1,5 px)
        for dx, dy, c, a in ((-1.4, -1.4, (1, 1, 0.95), 0.5), (1.4, 1.6, (0.1, 0.05, 0.1), 0.22)):
            ctx.save(); ctx.translate(dx, dy)
            _caminho(ctx, p, suave)
            ctx.set_source_rgba(*c, a); ctx.set_line_width(2.2); ctx.stroke(); ctx.restore()
    return p


def festao(x0, x1, y, raio, n=None, base=0):
    """Borda ondulada (nuvem/grama): lista de pontos de x0 a x1 em y com semicirculos de `raio` para cima."""
    n = n or max(2, int((x1 - x0) / (raio * 1.8)))
    out = [(x0, base)]
    for i in range(n):
        for a in range(0, 181, 30):
            xx = x0 + (i + 0.5 - 0.5 * math.cos(math.radians(a))) * (x1 - x0) / n
            out.append((xx, y - math.sin(math.radians(a)) * raio))
    out.append((x1, base))
    return out


def colina(x0, x1, y_base, y_topo, fase=0.0, n=14):
    """Silhueta de colina suave (senoide) fechada por baixo em y_base."""
    pts = [(x0 + (x1 - x0) * i / n, y_topo + 55 * math.sin(i / n * 6.0 + fase) + 25 * math.sin(i / n * 13 + fase * 2)) for i in range(n + 1)]
    return pts + [(x1, y_base), (x0, y_base)]


def elipse_sombra(ctx, x, y, rx, ry, a=0.4):
    """Sombra de contato no chao (elipse com borda desfocada)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 0.05, 0.02, 0.08, a); g.add_color_stop_rgba(0.6, 0.05, 0.02, 0.08, a * 0.6); g.add_color_stop_rgba(1, 0.05, 0.02, 0.08, 0)
    ctx.set_source(g); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.fill(); ctx.restore()


def vinheta(ctx, a=0.28, cor_=(0.1, 0.05, 0.02)):
    g = cairo.RadialGradient(W / 2, H * 0.45, H * 0.35, W / 2, H * 0.45, H * 0.85)
    g.add_color_stop_rgba(0, *cor_, 0); g.add_color_stop_rgba(1, *cor_, a)
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


def gradiente_v(ctx, y0, y1, c0, c1, x0=-MARG, x1=W + MARG):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *cor(c0)); g.add_color_stop_rgb(1, *cor(c1))
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source(g); ctx.fill()
