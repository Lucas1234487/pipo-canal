"""Teste dos adereços do H 16/12 (Trégua de 1914): renderiza 1 quadro com cada adereço na floresta com geada (hora=amanhecer) e confere que o quadro
tem pixels variados, e que o cenário com geada não tem barras laterais (colunas das bordas iguais às vizinhas). Uso: python3 kit2d/testes/tregua_h/teste_tregua_h.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
tipos = ["bola_couro", "bone_chao", "lanterna_chao", "foto_sepia", "jornal_antigo", "cartas_barbante", "guardanapo_placar", "barra_choco", "lata_cigarros", "soldados_miudos"]
els = [dict(id=t, tipo=t, x=0.2 + 0.3 * (k % 3), y=0.45 + 0.1 * (k // 3), escala=0.8, sombra=False, manchete="LOST 3-2", interroga=True, aberta=1.0, moldura=True) for k, t in enumerate(tipos)]
els.append(dict(id="fl", tipo="fileira_luzes", x=0.5, y=0.38, escala=0.8, sombra=False))
json.dump(dict(paleta="noite", cauda=0.08, cenas=[dict(em=0, cenario="floresta", geada=True, hora="amanhecer", paleta="noite", lugar="floresta: teste", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
print("quadro", im.size, "cores distintas:", len(set(im.resize((108, 192)).getdata())))
assert len(set(im.resize((108, 192)).getdata())) > 120
W_, H_ = im.size
for y in (int(H_ * 0.15), int(H_ * 0.95)):                      # sem barras: a coluna da borda é parecida com a de 60 px para dentro
    a, b = im.getpixel((2, y)), im.getpixel((60, y))
    assert sum(abs(a[i] - b[i]) for i in range(3)) < 60, f"barra lateral em y={y}: {a} x {b}"
print("PASSOU")
