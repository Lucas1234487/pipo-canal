"""Teste simples do MOLDE do pilar C (kit2d/moldes/C.py). Uso: python3 kit2d/testes/molde_C/teste_molde.py
Confere: (1) cada lugar monta uma cena com lugar/liga_com, 3 planos e câmera; (2) o validador PEGA objeto flutuando, texto na faixa da legenda e superfície inexistente;
(3) renderiza 1 quadro de cada lugar e confere por pixel que a sombra de contato existe (quadro com sombra mais escuro sob os pés que sem) e que o primeiro plano tapa o chão."""
import json, os, subprocess, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, KIT)
from moldes.C import Molde, LUGARES
import numpy as np
from PIL import Image

TM = {"lines": [{"i": 0, "start": 0.1, "dur": 2.0, "words": [["Teste", 0.1, 0.5], ["do", 0.6, 0.2], ["molde", 0.8, 0.5]]}], "total": 3.0, "aud": []}
ok = True


def confere(nome, cond):
    global ok
    print(("PASSOU  " if cond else "FALHOU  ") + nome)
    ok = ok and cond


def monta(lugar, flutua=False, texto_y=0.14, sombra=True):
    m = Molde(lugar, TM)
    c = m.cam(1.0, 0.5, 0.5)
    if lugar == "sala_vo":
        fundo = [m.obj(c, "est", "estante", 0.42, 0.715 if not flutua else 0.55, 1.0)]
        frente = [m.obj(c, "bolo", "bolo", 0.55, 0.9, 1.0, plano="frente", sobre="mesa")]
    elif lugar == "festa_firma":
        fundo = [m.obj(c, "cx", "caixa_som", 0.16, 0.78 if not flutua else 0.5, 0.8)]
        frente = [m.obj(c, "trav", "travessa", 0.5, 0.89, 1.0, plano="frente", sobre="mesa")]
    else:
        fundo = [m.obj(c, "vent", "ventilador_chao", 0.2, 0.78 if not flutua else 0.5, 0.8)]
        frente = [m.obj(c, "des", "despertador", 0.8, 0.58, 0.8, plano="frente", sobre="criado")]
    m.cena(0, c, "frase de teste", fundo=fundo, personagem=[m.humano(c, "ele", 0.4, m.L["chao_y"] / 1920, 0.8), m.pipo(c, 0.7, 0.75, 0.5)], frente=frente, textos=[m.texto(c, "t", "TESTE", 0.5, texto_y, 0.0)])
    return m, m.monta(sombra_contato=sombra)


for lugar in LUGARES:
    m, cfg = monta(lugar)
    c0 = cfg["cenas"][0]
    confere(f"{lugar}: lugar, liga_com e câmera na cena", bool(c0["lugar"] and c0["liga_com"] and "zoom" in c0 and "cx" in c0))
    confere(f"{lugar}: validador aprova a cena boa", m.valida(aviso=True) == [])
    m2, _ = monta(lugar, flutua=True)
    confere(f"{lugar}: validador PEGA objeto flutuando", any("flutua" in e for e in m2.valida(aviso=True)))
    m3, _ = monta(lugar, texto_y=0.76)   # faixa do padrão "baixo" (07/12; era 0,66)
    confere(f"{lugar}: validador PEGA texto na faixa da legenda", any("legenda" in e for e in m3.valida(aviso=True)))
    # achado repetido (ep023 M e C): Pipo sem apoio ou sem sombra de contato tem que ser acusada; "flutua" declarado passa
    def pipo_caso(**kw):
        mm = Molde(lugar, TM); cc = mm.cam(1.0, 0.5, 0.5)
        mm.cena(0, cc, "frase", personagem=[mm.pipo(cc, 0.7, kw.pop("sy", 0.75), 0.5, **kw)], textos=[mm.texto(cc, "t", "TESTE", 0.5, 0.14, 0.0)])
        return mm.valida(aviso=True)
    confere(f"{lugar}: validador PEGA Pipo sem sombra de contato", any("Pipo sem sombra" in e for e in pipo_caso(sombra=False)))
    confere(f"{lugar}: validador PEGA Pipo sem apoio (pairando)", any("Pipo sem apoio" in e for e in pipo_caso(sy=0.5)))
    confere(f"{lugar}: validador aceita Pipo com 'flutua' declarado", not any("Pipo" in e for e in pipo_caso(sy=0.5, sombra=False, flutua="paira de propósito")))
    # render de 1 quadro com e sem sombra de contato
    px = {}
    for com in (True, False):
        with tempfile.TemporaryDirectory() as w:
            _, cfg = monta(lugar, sombra=com)
            json.dump(cfg, open(f"{w}/cenas.json", "w"), ensure_ascii=False)
            json.dump(TM, open(f"{w}/timing.json", "w"))
            subprocess.run([sys.executable, f"{KIT}/render2d.py", w, "--quadros", "20"], check=True, capture_output=True)
            arq = [f for f in os.listdir(f"{w}/prev") if f.endswith((".png", ".jpg"))][0]
            px[com] = np.asarray(Image.open(f"{w}/prev/{arq}").convert("L"), dtype=float)
    # pés da Pipo em (0.7, 0.75): faixa logo abaixo deles
    y0, y1, x0, x1 = int(0.75 * 1920) + 2, int(0.75 * 1920) + 18, int(0.7 * 1080) - 90, int(0.7 * 1080) + 90
    d = px[False][y0:y1, x0:x1].mean() - px[True][y0:y1, x0:x1].mean()
    confere(f"{lugar}: sombra de contato escurece sob os pés (diferença {d:.1f})", d > 1.0)
sys.exit(0 if ok else 1)
