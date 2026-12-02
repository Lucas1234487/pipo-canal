"""Teste do lugar `quarto_bebe` do MOLDE H (ep027): cena boa passa (cachorro, carrinho e forro no quarto); o validador PEGA carrinho flutuando, carrinho fora de escala, quarto sem personagem sem exceção;
e renderiza 1 quadro do quarto. Uso: python3 kit2d/testes/molde_H/teste_quarto_bebe.py [--ver DIR] (salva o quadro em DIR)"""
import os, sys, json, tempfile, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, KIT)
from moldes.H import MoldeH
TM = {"lines": [{"i": 0, "start": 0.1, "dur": 2.0, "words": [["Teste", 0.1, 0.5]]}], "total": 3.0, "aud": []}
ok = True
def confere(n, c):
    global ok; print(("PASSOU  " if c else "FALHOU  ") + n); ok = ok and c
def monta(carrinho_wy=1360, carrinho_s=1.0, excecao="quarto vazio de propósito", com_humano=False):
    m = MoldeH(TM); c = m.cam(1.0, 0.5, 0.55)
    car = m.O(c, "car", "carrinho", 540, carrinho_wy, carrinho_s, plano="fundo", sobre="piso" if carrinho_wy > 1300 else None, dir=1)
    pes = [m.pessoa(c, "h", 300, "quarto_bebe", 1.0, dy=60)] if com_humano else []
    m.cena(0, "quarto_bebe", c, "teste", [m.forro(c, "forro", 540, rach=0.6, fio=1.0), car], pes + [m.cao(c, "cao", 820, "quarto_bebe", 1.0, pose="sentado", alta=1.0, late=True)], [], [], excecao=excecao)
    m.monta(); return m
confere("quarto boa passa", monta().valida(aviso=True) == [])
confere("PEGA carrinho flutuando", any("carrinho" in e and "flutua" in e for e in monta(carrinho_wy=900).valida(aviso=True)))
confere("PEGA carrinho gigante", any("carrinho" in e and "escala" in e for e in monta(carrinho_s=2.6, com_humano=True).valida(aviso=True)))
confere("PEGA quarto sem personagem e sem exceção", any("sem personagem" in e for e in monta(excecao=None).valida(aviso=True)))
w = tempfile.mkdtemp(); m = monta(); json.dump(m.monta(), open(w + "/cenas.json", "w")); json.dump(TM, open(w + "/timing.json", "w"))
r = subprocess.run([sys.executable, os.path.join(KIT, "render2d.py"), w, "--quadros", "1"], capture_output=True, text=True)
confere("renderiza 1 quadro do quarto", r.returncode == 0 and os.path.exists(w + "/prev"))
if "--ver" in sys.argv:
    import shutil; shutil.copytree(w + "/prev", sys.argv[sys.argv.index("--ver") + 1], dirs_exist_ok=True)
if r.returncode: print(r.stdout[-800:], r.stderr[-1500:])
print("OK" if ok else "FALHOU"); sys.exit(0 if ok else 1)
