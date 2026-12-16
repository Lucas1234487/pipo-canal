"""Teste dos adereços do H 17/12 (central de defesa aérea, 1955): renderiza 1 quadro com cada adereço no escritório do mapa_antigo e confere que o quadro tem pixels variados.
Uso: python3 kit2d/testes/central_h/teste_central_h.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
tipos = ["telefone_preto", "fone_preto", "treno_pin", "radar", "recorte_casa", "icones_toque", "linha_telefone"]
els = [dict(id=t, tipo=t, x=0.2 + 0.3 * (k % 3), y=0.3 + 0.18 * (k // 3), escala=0.8, sombra=False, onda=1.0, toca=1.0, fone=0.0) for k, t in enumerate(tipos)]
json.dump(dict(paleta="noite", cauda=0.08, estilo="mapa_antigo", cenas=[dict(em=0, lugar="escritorio: teste", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
n = len(set(im.resize((108, 192)).getdata()))
print("quadro", im.size, "cores distintas:", n)
assert n > 120
print("PASSOU")
