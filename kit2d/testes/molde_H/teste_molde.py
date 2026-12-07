"""Teste do MOLDE H (kit2d/moldes/H.py). Uso: python3 kit2d/testes/molde_H/teste_molde.py
Confere: cena boa passa; o validador PEGA porta flutuando, porta fora de escala, panela gigante, Pipo sem apoio, texto na legenda; e 1 quadro renderizado do corredor sem erro."""
import os, sys, json, tempfile, subprocess
AQUI = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, KIT)
from moldes.H import MoldeH
TM = {"lines": [{"i": 0, "start": 0.1, "dur": 2.0, "words": [["Teste", 0.1, 0.5]]}], "total": 3.0, "aud": []}
ok = True
def confere(n, c):
    global ok; print(("PASSOU  " if c else "FALHOU  ") + n); ok = ok and c
def monta(porta_y=None, porta_s=1.0, panela_s=1.0, pipo_sobre="piso", texto_y=0.12, pipo_sx=None, pipo_sy=None, texto="OI", texto_sx=0.5, cam_texto=None, leg="topo"):
    # 07/12: legenda por trecho (kit/legenda.py). Com a Pipo no piso, a legenda padrão ("baixo") cobre a Pipo: a cena boa usa "topo"
    m = MoldeH(TM).usa_decupagem({"trechos": [{"id": "T1", "inicio": 0, "fim": 99, "legenda": leg}]} if leg else None); c = m.cam(1.0, 0.5, 0.55)
    portas = [m.porta(c, "702", 800, s=porta_s)] if porta_y is None else [m.O(c, "p", "porta_apto", 800, porta_y, 1.0, num="702", parede=False)]
    pip = m.pipo_em(c, 200, 1720 if pipo_sobre == "piso" else 1000, 0.5, sobre=pipo_sobre) if pipo_sx is None else m.pipo_tela(c, pipo_sx, pipo_sy, 0.55)
    m.cena(0, "corredor", c, "teste", portas + [m.O(c, "pan", "panela", 450, 1330, panela_s, plano="frente")], [m.pessoa(c, "h", 450, "corredor", 1.0), pip], [], [m.texto(cam_texto or c, "t", texto, texto_sx, texto_y, 0)])
    m.monta(); return m
confere("cena boa passa", monta().valida(aviso=True) == [])
confere("PEGA porta flutuando", any("porta" in e for e in monta(porta_y=900).valida(aviso=True)))
confere("PEGA porta fora de escala", any("escala" in e and "porta" in e for e in monta(porta_s=1.6).valida(aviso=True)))
confere("PEGA panela gigante", any("panela" in e for e in monta(panela_s=3.0).valida(aviso=True)))
confere("PEGA Pipo sem apoio", any(("Pipo" in e or "nada" in e) for e in monta(pipo_sobre="nada").valida(aviso=True)))
confere("PEGA texto na faixa da legenda", any("legenda" in e for e in monta(texto_y=0.23).valida(aviso=True)))
confere("PEGA Pipo cortada na borda", any("borda" in e for e in monta(pipo_sx=0.05, pipo_sy=0.88).valida(aviso=True)))
confere("PEGA Pipo sob a legenda (padrão baixo)", any("legenda cobre a Pipo" in e for e in monta(pipo_sx=0.5, pipo_sy=0.86, leg=None).valida(aviso=True)))
confere("Pipo na tela acima da legenda passa", monta(pipo_sx=0.5, pipo_sy=0.70, leg=None).valida(aviso=True) == [])
confere("PEGA rosto sob a legenda escolhida na decupagem", any("rosto na faixa" in e for e in monta(leg={"y": 0.40}).valida(aviso=True)))
confere("PEGA texto fora da zona segura (largo)", any("zona segura" in e for e in monta(texto="10 ANOS NO ELEVADOR DE TODOS NOS", texto_sx=0.5).valida(aviso=True)))
confere("PEGA texto fora da zona segura (deslocado)", any("zona segura" in e for e in monta(texto="10 ANOS NO ELEVADOR", texto_sx=0.85).valida(aviso=True)))
confere("PEGA texto com a câmera de outra cena", any("OUTRA" in e for e in monta(cam_texto=MoldeH(TM).cam(1.0, 0.7, 0.5)).valida(aviso=True)))
w = tempfile.mkdtemp(); m = monta(); json.dump(m.cenas and m.monta(), open(w + "/cenas.json", "w")); json.dump(TM, open(w + "/timing.json", "w"))
r = subprocess.run([sys.executable, os.path.join(KIT, "render2d.py"), w, "--quadros", "1"], capture_output=True, text=True)
confere("renderiza 1 quadro do corredor", r.returncode == 0 and os.path.exists(w + "/prev"))
print("OK" if ok else "FALHOU"); sys.exit(0 if ok else 1)
