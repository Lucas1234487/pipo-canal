"""luz_foco (11/12): escurece as bordas e clareia o foco; sem a chave, nada muda."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import cairo, numpy as np  # noqa: E402
import render2d as R  # noqa: E402
from estilo import TW, TH  # noqa: E402


def _brilho(surf, x, y):
    a = np.ndarray((TH, TW, 4), np.uint8, surf.get_data())
    return a[y - 5:y + 5, x - 5:x + 5, :3].mean()


def test_borda_escurece_e_foco_clareia():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, TW, TH)
    ctx = cairo.Context(s); ctx.set_source_rgb(0.6, 0.6, 0.6); ctx.paint()
    antes_borda, antes_foco = _brilho(s, 30, 30), _brilho(s, int(TW * .33), int(TH * .55))
    R.luz_foco(ctx, {"x": 0.33, "y": 0.55, "raio": 0.26, "forca": 0.5}); s.flush()
    assert _brilho(s, 30, 30) < antes_borda * 0.85
    assert _brilho(s, int(TW * .33), int(TH * .55)) > antes_foco
