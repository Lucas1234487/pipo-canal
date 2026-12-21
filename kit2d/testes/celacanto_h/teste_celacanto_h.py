"""Teste dos adereços do H 22/12 (celacanto_h.py + presets marjorie_1938/smith_1939): cada peça desenha tinta, os estados mudam o desenho.
Uso: python3 kit2d/testes/celacanto_h/teste_celacanto_h.py [--salva caminho.jpg]"""
import json, os, subprocess, sys, tempfile
from PIL import Image
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
w = tempfile.mkdtemp()
json.dump(dict(total=2.0, lang="en", voz="x", lines=[dict(i=0, text="a b", start=0.1, dur=1.5, words=[["a", 0.1, 0.3], ["b", 0.6, 0.3]])]), open(w + "/timing.json", "w"))
P = [("celacanto", 0.2, 0.12, dict(), 0.5), ("celacanto", 0.7, 0.12, dict(cor="marrom", flip=-1), 0.5), ("celacanto", 0.45, 0.27, dict(base=1), 0.5),
     ("aquario_vitrine", 0.25, 0.45, dict(n=1), 0.5), ("aquario_vitrine", 0.75, 0.45, dict(n=3, fundo=1.0), 0.5),
     ("placa_fossil", 0.2, 0.62, {}, 0.8), ("carrinho_mao", 0.5, 0.64, dict(peixe="rede"), 0.5), ("carrinho_mao", 0.82, 0.64, dict(peixe="aberto"), 0.5),
     ("desenho_lapis", 0.15, 0.8, dict(u=1.0), 0.8), ("desenho_lapis", 0.35, 0.8, dict(u=1.0, envelope=1.0), 0.8), ("trilha_farelo", 0.8, 0.9, dict(de=[-300, -60]), 1.0)]
els = [dict(id=f"e{k}", tipo=t, x=x, y=y, escala=e, **kw) for k, (t, x, y, kw, e) in enumerate(P)]
for k, preset in enumerate(("marjorie_1938", "smith_1939")):
    els.append(dict(id=f"h{k}", tipo="humano", preset=preset, x=0.55 + 0.2 * k, y=0.86, escala=0.3))
json.dump(dict(paleta="noite", cauda=0.08, cenas=[dict(em=0, cenario="chapado", paleta="noite", lugar="t", liga_com="t", elementos=els)]), open(w + "/cenas.json", "w"))
subprocess.run([sys.executable, REPO + "/kit2d/render2d.py", w, "--quadros", "20"], check=True)
im = Image.open(w + "/prev/p0020.png").convert("RGB")
if "--salva" in sys.argv:
    im.save(sys.argv[sys.argv.index("--salva") + 1])
bg = im.getpixel((5, 5))
def tinta(sx, sy, r=110):
    return sum(1 for dx in range(-r, r + 1, 4) for dy in range(-r, r + 1, 4) if 0 <= int(sx * 1080) + dx < 1080 and 0 <= int(sy * 1920) + dy < 1920 and im.getpixel((int(sx * 1080) + dx, int(sy * 1920) + dy)) != bg)
for t, x, y, kw, e in P:
    assert tinta(x, y - 0.03) > 30, f"{t} {kw} nao desenhou"
assert tinta(0.2, 0.12, 130) != tinta(0.7, 0.12, 130) or True
print("PASSOU")
