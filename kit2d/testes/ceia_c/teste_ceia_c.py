"""Teste dos adereços do C 20/12: renderiza 1 quadro com frango_assado, parmesao, taca_vinho e lua_sono e confere que todos desenham algo.
Uso: python3 kit2d/testes/ceia_c/teste_ceia_c.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
els = [dict(id="a", tipo="frango_assado", x=0.3, y=0.3, escala=1.0), dict(id="b", tipo="parmesao", x=0.7, y=0.3, escala=1.0, brilho=1),
       dict(id="c", tipo="taca_vinho", x=0.3, y=0.7, escala=1.0), dict(id="d", tipo="lua_sono", x=0.7, y=0.7, escala=1.0), dict(id="e", tipo="peru_assado", x=0.3, y=0.5, escala=1.0), dict(id="f", tipo="panetone", x=0.7, y=0.5, escala=1.0)]
json.dump(dict(paleta="pessego", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="pessego", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
bg = im.getpixel((20, 20))
for nome, sx, sy in (("frango", 0.3, 0.3), ("parmesao", 0.7, 0.3), ("taca", 0.3, 0.7), ("lua", 0.7, 0.7), ("peru", 0.3, 0.47), ("panetone", 0.7, 0.47)):
    n = sum(1 for dx in range(-80, 81, 6) for dy in range(-80, 81, 6) if im.getpixel((int(sx * 1080) + dx, int(sy * 1920) + dy)) != bg)
    print(nome, "pixels diferentes do fundo:", n)
    assert n > 40, nome + " nao desenhou"
print("PASSOU")
