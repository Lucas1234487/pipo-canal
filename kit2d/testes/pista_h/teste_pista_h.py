"""Teste dos adereços do H 21/12: renderiza 1 quadro com os 8 objetos e confere que todos desenham algo.
Uso: python3 kit2d/testes/pista_h/teste_pista_h.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
pos = [("bola_vidro", {}), ("cacos", {}), ("saco_gelo", dict(cupom="20:14")), ("cadeira_pano", {}), ("pano_ombro", {}), ("presente_etiqueta", dict(etiqueta="DA KÁTIA")), ("embrulho", {}), ("relogio_hora", dict(h=9, m=5))]
els = [dict(id=f"o{i}", tipo=t, x=0.25 + 0.5 * (i % 2), y=0.14 + 0.2 * (i // 2), escala=1.0, **kw) for i, (t, kw) in enumerate(pos)]
json.dump(dict(paleta="pessego", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="pessego", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
bg = im.getpixel((20, 20))
for i, (nome, _) in enumerate(pos):
    sx, sy = 0.25 + 0.5 * (i % 2), 0.14 + 0.2 * (i // 2)
    n = sum(1 for dx in range(-90, 91, 6) for dy in range(-90, 91, 6) if im.getpixel((int(sx * 1080) + dx, int(sy * 1920) + dy)) != bg)
    print(nome, "pixels diferentes do fundo:", n)
    assert n > 40, nome + " nao desenhou"
print("PASSOU", w)
