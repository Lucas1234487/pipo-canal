"""Teste dos adereços do M 13/12: renderiza 1 quadro com cartaz_barra, cartaz_casas e cartao_postal e confere que os 3 desenham algo (pixels fora do fundo liso).
Uso: python3 kit2d/testes/natal_cartaz/teste_natal_cartaz.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
els = [dict(id="a", tipo="cartaz_barra", x=0.5, y=0.2, escala=0.6, valor=0.43), dict(id="b", tipo="cartaz_casas", x=0.5, y=0.5, escala=0.6, acende=1.0),
       dict(id="c", tipo="cartao_postal", x=0.5, y=0.8, escala=0.6)]
json.dump(dict(paleta="pessego", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="pessego", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
bg = im.getpixel((20, 20))
for nome, sy in (("cartaz_barra", 0.2), ("cartaz_casas", 0.5), ("cartao_postal", 0.8)):
    n = sum(1 for dx in range(-150, 151, 6) for dy in range(-80, 81, 6) if im.getpixel((540 + dx, int(sy * 1920) + dy)) != bg)
    print(nome, "pixels diferentes do fundo:", n)
    assert n > 200, nome + " nao desenhou"
print("PASSOU")
