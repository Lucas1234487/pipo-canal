"""Recorta a Pipo espiga (antes de estourar) do avatar antigo do canal -> imagens/espiga_recorte.png.
Mesmo critério de pipo_recorte.py (fundo roxo/rosa: azul bem acima do verde), sem scipy:
o fundo é o que a inundação a partir das bordas alcança."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("PIPO_AVATAR_ESPIGA", "/home/user/pipo-canal/assets/marca/avatar_pipo.png")
im = Image.open(SRC).convert("RGB")
a = np.asarray(im).astype(int)
cand = ((a[..., 2] - a[..., 1]) > 40).astype(np.uint8) * 255
m = Image.fromarray(cand).copy()
W, H = m.size
for xy in [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1), (W // 2, 0), (0, H // 2), (W - 1, H // 2)]:
    if m.getpixel(xy) == 255:
        ImageDraw.floodfill(m, xy, 128)
fundo = np.asarray(m) == 128
mask = Image.fromarray((~fundo * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))
rgba = im.convert("RGBA")
rgba.putalpha(mask)
rgba = rgba.crop(mask.getbbox())
out = os.path.join(os.path.dirname(AQUI), "imagens", "espiga_recorte.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
rgba.save(out)
print(rgba.size)
