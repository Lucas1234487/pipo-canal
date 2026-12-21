"""Teste dos adereços do C 22/12 (spot the clue parte 2): renderiza 1 quadro com os 6 desenhos e confere que todos desenham algo.
Uso: python3 kit2d/testes/pista_c/teste_pista_c.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
pos = [("balao_alibi", 0.25, 0.12, {"quem": "davi"}), ("balao_alibi", 0.75, 0.12, {"quem": "katia", "lado": 1}), ("interrogacao", 0.25, 0.32, {"alt": 0.5}),
       ("ponta_asa", 0.75, 0.46, {"u": 1.0}), ("fila_padaria", 0.35, 0.72, {"u": 0.0}), ("circulo_marca", 0.75, 0.62, {"u": 1.0, "rx": 200, "ry": 90})]
els = [dict(id=f"e{i}", tipo=t, x=x, y=y, escala=0.5, flutua="teste", **kw) for i, (t, x, y, kw) in enumerate(pos)]
json.dump(dict(paleta="pessego", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="pessego", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "1"], check=True)
im = Image.open(w + "/prev/p0001.png").convert("RGB")
bg = im.getpixel((20, 20))
for t, x, y, _ in pos:
    n = sum(1 for dx in range(-100, 101, 8) for dy in range(-100, 101, 8) if im.getpixel((int(x * 1080) + dx, int(y * 1920) + dy)) != bg)
    print(t, "pixels diferentes do fundo:", n)
    assert n > 30, t + " nao desenhou"
print("PASSOU", w)
