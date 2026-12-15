"""Mídia pesada fora do git: originais -> midia/<id>.jpg (original em JPG) e /tmp/lc/midia16/<id>.jpg (1920x1080: foto nítida sobre ela mesma desfocada) + fundo liso."""
import json, os, sys
from PIL import Image, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__)); DL = "/tmp/lc/dl"; M16 = "/tmp/lc/midia16"
os.makedirs(M16, exist_ok=True); os.makedirs(f"{HERE}/midia", exist_ok=True)
bg = Image.new("RGB", (2400, 1350), (26, 26, 34)); bg.save(f"{M16}/_arquivo.png")
falta = []
for x in json.load(open(f"{HERE}/licencas.json")):
    src = f"{DL}/{x['id']}.src"
    if not os.path.exists(src):
        falta.append(x["id"]); continue
    im = Image.open(src); im = im.convert("RGB")
    im.save(f"{HERE}/midia/{x['id']}.jpg", quality=92)
    W, H = 1920, 1080
    s = max(W / im.width, H / im.height)
    b = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (b.width - W) // 2, (b.height - H) // 2
    b = b.crop((l, t, l + W, t + H)).filter(ImageFilter.GaussianBlur(38))
    b = ImageEnhance.Brightness(b).enhance(0.5)
    s2 = min(1780 / im.width, 1010 / im.height, 2.2)
    f = im.resize((max(1, round(im.width * s2)), max(1, round(im.height * s2))), Image.LANCZOS)
    pad = Image.new("RGB", (f.width + 16, f.height + 16), (255, 255, 255)); pad.paste(f, (8, 8))
    b.paste(pad, ((W - pad.width) // 2, (H - pad.height) // 2))
    b.save(f"{M16}/{x['id']}.jpg", quality=90)
    print(x["id"], im.size, "->", f.size)
print("faltam:", falta)
