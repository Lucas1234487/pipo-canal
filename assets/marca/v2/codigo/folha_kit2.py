"""Folha de prévia do kit v2."""
import os
from base import *
from kit2 import CAPAS, SAIDA

L = 2000
rot = fonte(MONO_B, 24)
blocos = []
lin = Image.new("RGB", (L, 520), (40, 40, 44))
d = ImageDraw.Draw(lin)
for i, (op, leg) in enumerate([("duo", "PERFIL 1 · DUO"), ("pop", "PERFIL 2 · POP"), ("eco", "PERFIL 3 · ECO")]):
    im = Image.open(os.path.join(SAIDA, f"perfil_{op}_instagram_1080.png")).resize((400, 400), Image.LANCZOS)
    m = Image.new("L", (400, 400), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 399, 399], fill=255)
    x = 40 + i * 640
    lin.paste(im, (x, 40), m)
    lin.paste(im.resize((64, 64), Image.LANCZOS), (x + 420, 376), m.resize((64, 64)))
    d.text((x, 470), leg + "  · 64 px ao lado", font=rot, fill=BRANCO)
blocos.append(lin)
itens = [("youtube_capa_2560x1440", (2560, 1440, (1546, 423))), ("youtube_capa_2560x1440_creme", (2560, 1440, (1546, 423)))]
itens += [(n, v) for n, v in CAPAS.items() if n != "youtube_capa_2560x1440"]
for n, (w, h, seg) in itens:
    im = Image.open(os.path.join(SAIDA, n + ".jpg"))
    e = (L - 80) / w
    im = im.resize((int(w * e), int(h * e)), Image.LANCZOS)
    b = Image.new("RGB", (L, im.height + 70), (40, 40, 44))
    b.paste(im, (40, 20))
    d = ImageDraw.Draw(b)
    if seg:
        sx, sy = (w - seg[0]) / 2 * e, (h - seg[1]) / 2 * e
        d.rectangle([40 + sx, 20 + sy, 40 + im.width - sx, 20 + im.height - sy], outline=(30, 160, 70), width=3)
    leg = f"{n}  ({w}x{h})" + ("   verde = aparece em todo aparelho" if seg else "")
    d.text((40, im.height + 30), leg, font=rot, fill=BRANCO)
    blocos.append(b)
out = Image.new("RGB", (L, sum(b.height for b in blocos)), (40, 40, 44))
y = 0
for b in blocos:
    out.paste(b, (0, y)); y += b.height
out.save(os.path.join(MARCA, "previa_kit_v2_perfil_capa.jpg"), quality=86)
print(out.size)
