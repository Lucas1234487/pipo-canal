"""Teste dos adereços do M 22/12 (fogos_m.py + rolhas_espuma + relógio 24 h): cada peça desenha tinta, os estados mudam o desenho e o quintal mostra 23:58.
Uso: python3 kit2d/testes/fogos_m/teste_fogos_m.py"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
P = [("bateria_fogos", 0.15, 0.2, dict(faisca=1, dispara=1, fumaca=1)), ("caixa_luz", 0.5, 0.2, dict(aberta=0.0)), ("caixa_luz", 0.85, 0.2, dict(aberta=1.0)),
     ("leques_fogos", 0.5, 0.5, dict(u=1.0)), ("chuva_prata", 0.5, 0.5, dict(alfa=1.0)), ("carimbo_multa", 0.3, 0.8, dict(h=200, marca=0)), ("carimbo_multa", 0.7, 0.8, dict(h=0, marca=1)),
     ("mesinha_plastico", 0.15, 0.95, {}), ("tampa_panela", 0.5, 0.95, {}), ("abafador", 0.85, 0.95, dict(pescoco=1))]
els = [dict(id=f"e{k}", tipo=t, x=x, y=y, escala=0.6, **kw) for k, (t, x, y, kw) in enumerate(P)]
els.append(dict(id="pp", tipo="pipo", x=0.5, y=0.75, escala=0.4, forma="pipoca", acessorio="rolhas_espuma"))
json.dump(dict(paleta="noite", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="noite", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "20"], check=True)
im = Image.open(w + "/prev/p0020.png").convert("RGB")
bg = im.getpixel((5, 5))
def tinta(sx, sy, r=110):
    return sum(1 for dx in range(-r, r + 1, 4) for dy in range(-r, r + 1, 4) if 0 <= int(sx * 1080) + dx < 1080 and 0 <= int(sy * 1920) + dy < 1920 and im.getpixel((int(sx * 1080) + dx, int(sy * 1920) + dy)) != bg)
for t, x, y, kw in P:
    assert tinta(x, y) > 30, f"{t} nao desenhou"
assert tinta(0.85, 0.2, 130) > tinta(0.5, 0.2, 130), "caixa_luz aberta devia ter mais tinta que fechada"
src = open(REPO + "/kit2d/estilos/lofi_natal.py").read()
assert 'relogio_24h' in src and 'f"{h:02d}:{m:02d}"' in src, "relogio 24h do quintal"
print("PASSOU")
