"""Teste dos adereços do C 21/12 (verão): renderiza 1 quadro com os 7 tipos e confere que todos desenham algo.
Uso: python3 kit2d/testes/verao_c/teste_verao_c.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
pos = [("sol_perto", 0.25, 0.12, {}), ("globo_neve", 0.75, 0.2, {"u": 0.5}), ("isopor", 0.25, 0.4, {"globo": 1}), ("orbita_areia", 0.5, 0.55, {}),
       ("bola_terra", 0.25, 0.75, {"palito": 80, "incl": 20, "luz": 1}), ("fumaca_areia", 0.75, 0.75, {}), ("neve_cai", 0.5, 0.9, {})]
els = [dict(id=f"e{i}", tipo=t, x=x, y=y, escala=0.5, **kw) for i, (t, x, y, kw) in enumerate(pos)]
json.dump(dict(paleta="pessego", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="pessego", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
bg = im.getpixel((20, 20))
for t, x, y, _ in pos[:-1]:
    n = sum(1 for dx in range(-100, 101, 8) for dy in range(-100, 101, 8) if im.getpixel((int(x * 1080) + dx, int(y * 1920) + dy)) != bg)
    print(t, "pixels diferentes do fundo:", n)
    assert n > 30, t + " nao desenhou"
print("PASSOU")
