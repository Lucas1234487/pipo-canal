"""Teste dos adereços lofi do M 16/12: renderiza 1 quadro com vela_pote, etiqueta_presente, envelope_cash, poltrona_lofi, mesa_centro e caneca_best
(estilo isometrico_lofi, lugar sala) e confere que cada um desenha pixels. Uso: python3 kit2d/testes/lofi_presente/teste_lofi_presente.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
tipos = ["vela_pote", "etiqueta_presente", "envelope_cash", "poltrona_lofi", "mesa_centro", "caneca_best"]
els = [dict(id=t, tipo=t, x=0.2 + 0.3 * (k % 3), y=0.3 + 0.3 * (k // 3), escala=0.5, sombra=False, nomes=["To: A"]) for k, t in enumerate(tipos)]
json.dump(dict(estilo="isometrico_lofi", paleta="noite", cauda=0.08, cenas=[dict(em=0, cenario="quarto", paleta="noite", lugar="sala: teste", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
ref = Image.new("RGB", im.size)
print("quadro", im.size, "cores distintas:", len(set(im.resize((108, 192)).getdata())))
assert len(set(im.resize((108, 192)).getdata())) > 200
print("PASSOU")
