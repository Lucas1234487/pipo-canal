"""Teste dos adereços do M 20/12: prato_biscoitos (n=6 e n=0) e farelo_trilha (apagada e acesa) desenham algo e o prato vazio tem menos tinta que o cheio.
Uso: python3 kit2d/testes/biscoitos_m/teste_biscoitos_m.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
els = [dict(id="a", tipo="prato_biscoitos", x=0.3, y=0.3, escala=1.5, n=6), dict(id="b", tipo="prato_biscoitos", x=0.7, y=0.3, escala=1.5, n=0),
       dict(id="c", tipo="farelo_trilha", x=0.5, y=0.6, escala=1.0, n=9, larg=700), dict(id="d", tipo="farelo_trilha", x=0.5, y=0.8, escala=1.0, n=9, larg=700, acesa=1.0), dict(id="e", tipo="luz_lado", x=0.5, y=0.45, escala=0.5, largura=400, altura=300, cor="#FFD58A", alfa=0.6, neve=1)]
json.dump(dict(paleta="pessego", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="pessego", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
bg = im.getpixel((20, 20))
def tinta(sx, sy, r=150):
    return sum(1 for dx in range(-r, r + 1, 4) for dy in range(-60, 61, 4) if im.getpixel((int(sx * 1080) + dx, int(sy * 1920) + dy)) != bg)
cheio, vazio, f1, f2 = tinta(0.3, 0.3 - 0.01), tinta(0.7, 0.3 - 0.01), tinta(0.5, 0.6, 340), tinta(0.5, 0.8, 340)
print("cheio", cheio, "vazio", vazio, "farelo", f1, "farelo aceso", f2)
assert vazio > 40 and cheio > vazio, "biscoitos nao diferenciam n"
assert f1 > 20 and f2 > f1, "farelo nao desenhou/acendeu"
assert tinta(0.5, 0.45, 100) > 100, "luz_lado nao desenhou"
print("PASSOU")
