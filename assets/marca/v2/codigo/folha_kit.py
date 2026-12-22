"""Folha de prévia do kit: perfis em círculo e todas as capas, com a área segura marcada."""
import os
from base import *
from kit import CAPAS, SAIDA

L = 2000
rot = fonte(MONO_B, 24)
blocos = []
# perfis
lin = Image.new("RGB", (L, 470), (40, 40, 44))
d = ImageDraw.Draw(lin)
for i, (n, leg) in enumerate([("instagram_perfil_1080", "PERFIL PRETO (todas as contas)"),
                              ("perfil_versao_branca_1080", "VERSÃO BRANCA (alternativa)")]):
    im = Image.open(os.path.join(SAIDA, n + ".png")).resize((380, 380), Image.LANCZOS)
    m = Image.new("L", (380, 380), 0)
    ImageDraw.Draw(m).ellipse([0, 0, 379, 379], fill=255)
    lin.paste(im, (40 + i * 460, 50), m)
    d.text((40 + i * 460, 440), leg, font=rot, fill=BRANCO)
    p = im.resize((64, 64), Image.LANCZOS)
    m2 = m.resize((64, 64))
    lin.paste(p, (40 + i * 460 + 390, 366), m2)
d.text((1000, 60), "Ao lado de cada círculo: o tamanho\nreal num celular (64 px).", font=rot, fill=BRANCO)
blocos.append(lin)
for n, (w, h, seg) in CAPAS.items():
    im = Image.open(os.path.join(SAIDA, n + ".jpg"))
    e = (L - 80) / w
    im = im.resize((int(w * e), int(h * e)), Image.LANCZOS)
    b = Image.new("RGB", (L, im.height + 70), (40, 40, 44))
    b.paste(im, (40, 20))
    d = ImageDraw.Draw(b)
    if seg:
        sx, sy = (w - seg[0]) / 2 * e, (h - seg[1]) / 2 * e
        d.rectangle([40 + sx, 20 + sy, 40 + im.width - sx, 20 + im.height - sy], outline=(60, 220, 90), width=3)
    leg = f"{n}  ({w}x{h})" + ("   verde = aparece em todo aparelho" if seg else "")
    d.text((40, im.height + 30), leg, font=rot, fill=BRANCO)
    blocos.append(b)
H = sum(b.height for b in blocos)
out = Image.new("RGB", (L, H), (40, 40, 44))
y = 0
for b in blocos:
    out.paste(b, (0, y))
    y += b.height
out.save(os.path.join(MARCA, "previa_kit_perfil_capa.jpg"), quality=86)
print(out.size)
