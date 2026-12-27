"""Letras como caminho cairo, direto do .ttf (sem depender de fonte instalada)."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.cairoPen import CairoPen
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fontes") + "/"
LARGA, SEMI, POP, ROMANA, ITAL = [D + x + ".ttf" for x in ("Archivo_wdth_wght_125_900", "Archivo_wght_600", "Poppins-Bold", "CormorantGaramond_wght_600", "Cormorant_Garamond_ital_wght_1_500")]
LATO = D + "Lato-Regular.ttf"
_F = {}
def _f(p):
    if p not in _F:
        f = TTFont(p); _F[p] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm, getattr(f["OS/2"], "sCapHeight", 0) or .7 * f["head"].unitsPerEm)
    return _F[p]
def larg(p, s, corpo, track=0):
    gs, cm, u, _ = _f(p); return sum(gs[cm[ord(ch)]].width for ch in s) * corpo / u + track * (len(s) - 1)
def altura(p, corpo): _, _, u, h = _f(p); return h * corpo / u
def caminho(c, p, s, corpo, x=0, y=0, ancora="m", track=0):
    """Acrescenta o texto ao caminho atual; y = linha de base."""
    gs, cm, u, _ = _f(p); w = larg(p, s, corpo, track); x -= {"l": 0, "m": w / 2, "r": w}[ancora]; k = corpo / u
    for ch in s:
        g = gs[cm[ord(ch)]]; c.save(); c.translate(x, y); c.scale(k, -k); g.draw(CairoPen(gs, c)); c.restore(); x += g.width * k + track
def texto(c, p, s, corpo, x, y, cor, ancora="m", track=0, contorno=None, lw=0):
    c.new_path(); caminho(c, p, s, corpo, x, y, ancora, track)
    if contorno: c.set_line_join(1); c.set_line_width(lw * 2); c.set_source_rgba(*contorno); c.stroke_preserve()
    c.set_source_rgba(*cor); c.fill()
