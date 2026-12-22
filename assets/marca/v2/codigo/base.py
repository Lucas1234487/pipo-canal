"""Base da marca PipoPop (22/12/2026): reaproveita a biblioteca das estampas AURA v2."""
import os, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

AQUI = os.path.dirname(os.path.abspath(__file__))
MARCA = os.path.dirname(AQUI)
LIB = os.environ.get("PIPO_LIB_ESTAMPAS", "/mnt/project-files/pipopop/loja/estampas_aura_v2/codigo")
sys.path.insert(0, os.path.abspath(LIB))
from lib_v2 import (fonte, hexrgb, mascara_texto, contorno, ajustar_largura, colar_mascara,  # noqa: E402,F401
                    halftone, desgaste, pipo, GROT, GROT_B, SANS, SANS_B, MONO, MONO_B, GOT, ITAL)

PRETO = hexrgb("#111112")
BRANCO = hexrgb("#F2EFE8")
VERM = hexrgb("#D7262B")


_ORIG = None


def sil_mask(tam):
    """Máscara da Pipo com o lado maior = tam (aumenta também, ao contrário do thumbnail)."""
    global _ORIG
    if _ORIG is None:
        _ORIG = pipo(2000, (255, 255, 255)).getchannel("A")
    e = tam / max(_ORIG.size)
    m = _ORIG.resize((max(1, round(_ORIG.width * e)), max(1, round(_ORIG.height * e))), Image.LANCZOS)
    return m.point(lambda v: 255 if v > 127 else 0).filter(ImageFilter.GaussianBlur(max(0.6, tam / 900)))


def sil(tam, cor):
    """A logo: Pipo (pipoca) em silhueta de uma cor só, como nas estampas."""
    return massa(sil_mask(tam), cor)


def luz_halftone(w, h, cx, cy, raio, pitch, cor, forca=1.0, angulo=45, raios=0, semente=0):
    """Luz radial em retícula de pontos reais (holofote/sol de cinema)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot(xx - cx, yy - cy) / raio
    t = np.clip(1 - d, 0, 1) ** 1.6 * forca
    if raios:
        ang = np.arctan2(yy - cy, xx - cx)
        t = t * (0.55 + 0.45 * np.clip(np.cos(ang * raios), 0, 1) ** 3)
    cob = halftone(np.clip(t, 0, 1), pitch, angulo)
    out = Image.new("RGBA", (w, h), cor + (0,))
    out.putalpha(Image.fromarray((cob * 255).astype(np.uint8)))
    return out


def grao(img, forca=10, semente=1):
    rng = np.random.default_rng(semente)
    a = np.asarray(img.convert("RGB"), dtype=np.int16)
    n = rng.normal(0, forca, a.shape[:2])[..., None]
    a = np.clip(a + n, 0, 255).astype(np.uint8)
    out = Image.fromarray(a)
    if img.mode == "RGBA":
        out = out.convert("RGBA"); out.putalpha(img.getchannel("A"))
    return out


def massa(m, cor):
    c = Image.new("RGBA", m.size, cor + (0,)); c.putalpha(m); return c


def contorno_mask(m, esp):
    """Contorno de uma máscara (silhueta) com espessura esp."""
    gross = m.filter(ImageFilter.MaxFilter(esp * 2 + 1))
    return ImageChops.subtract(gross, m)


def cantos_mira(d, x0, y0, x1, y1, l, esp, cor):
    """Cantos de visor de câmera."""
    for (x, y, sx, sy) in [(x0, y0, 1, 1), (x1, y0, -1, 1), (x0, y1, 1, -1), (x1, y1, -1, -1)]:
        d.rectangle([min(x, x + sx * l), min(y, y + sy * esp), max(x, x + sx * l), max(y, y + sy * esp)], fill=cor)
        d.rectangle([min(x, x + sx * esp), min(y, y + sy * l), max(x, x + sx * esp), max(y, y + sy * l)], fill=cor)
