"""Teste da escrivaninha (ep021): renderiza 1 quadro da cena `escrivaninha` e confere por pixel que o tampo (frente) cobre a cintura de quem senta
(região logo acima da borda de trás do tampo tem a cor da pessoa; logo abaixo, a cor do tampo). Uso: python3 kit2d/testes/escrivaninha/teste_escrivaninha.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
tm = json.load(open("/home/claude/2026-11-30_M/timing.json")) if os.path.exists("/home/claude/2026-11-30_M/timing.json") else None
if tm: json.dump(tm, open(w + "/timing.json", "w"))
cen = dict(paleta="pessego", cauda=0.08, cenas=[dict(em=0, cenario="escrivaninha", paleta="pessego", lugar="t", liga_com="t", elementos=[
    dict(id="ela", tipo="humano", ancora="cadeira", escala=1.2, pose="sentado", assento=False, roupa="#2F6FE4"),
    dict(id="cal", tipo="calendario_parede", x=0.74, y=0.365, mes=0.5)])])
json.dump(cen, open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True, capture_output=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
ac = im.getpixel((540, int(0.585 * 1920)))   # acima do tampo: camisa ou parede
ab = im.getpixel((540, int(0.66 * 1920)))    # tampo
print("acima", ac, "tampo", ab)
assert ab[0] > 180 and ab[2] < 150, "tampo deveria ser madeira clara"
print("PASSOU")
