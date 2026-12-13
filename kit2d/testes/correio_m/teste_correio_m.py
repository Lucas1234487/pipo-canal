"""Teste dos adereços do M 14/12: renderiza 1 quadro com caixa_correio, nota_20, cartao_cafe e cartao_visa e confere que todos desenham algo.
Uso: python3 kit2d/testes/correio_m/teste_correio_m.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
els = [dict(id="a", tipo="caixa_correio", x=0.3, y=0.6, escala=1.0), dict(id="b", tipo="nota_20", x=0.7, y=0.2, escala=0.8, suor=True),
       dict(id="c", tipo="cartao_cafe", x=0.7, y=0.5, escala=0.8), dict(id="d", tipo="cartao_visa", x=0.7, y=0.8, escala=0.8)]
json.dump(dict(paleta="pessego", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="pessego", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
bg = im.getpixel((20, 20))
for nome, sx, sy in (("caixa_correio", 0.3, 0.4), ("nota_20", 0.7, 0.2), ("cartao_cafe", 0.7, 0.5), ("cartao_visa", 0.7, 0.8)):
    n = sum(1 for dx in range(-80, 81, 6) for dy in range(-40, 41, 6) if im.getpixel((int(sx * 1080) + dx, int(sy * 1920) + dy)) != bg)
    print(nome, "pixels diferentes do fundo:", n)
    assert n > 100, nome + " nao desenhou"
print("PASSOU")
