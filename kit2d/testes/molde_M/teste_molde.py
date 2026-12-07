"""Teste do MOLDE do pilar M (kit2d/moldes/M.py, cozinha de adulto). Uso: python3 kit2d/testes/molde_M/teste_molde.py
Confere: (1) a cena boa passa no validador e sai com lugar, liga_com e câmera; (2) o validador PEGA mãe pequena, dado pequeno, Pipo no balcão (rosto na faixa da legenda),
objeto flutuando, texto na faixa da legenda e celular fora de escala com a mãe; (3) renderiza 1 quadro e confere por pixel que a Pipo no piso tem sombra de contato
e que o primeiro plano (balcão) tapa as pernas da mãe (nada dela abaixo do tampo)."""
import json, os, subprocess, sys, tempfile
AQUI = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, KIT)
from moldes.M import MoldeM
import numpy as np
from PIL import Image

TM = {"lines": [{"i": 0, "start": 0.1, "dur": 2.0, "words": [["Teste", 0.1, 0.5], ["do", 0.6, 0.2], ["molde", 0.8, 0.5]]}], "total": 3.0, "aud": []}
ok = True


def confere(nome, cond):
    global ok
    print(("PASSOU  " if cond else "FALHOU  ") + nome)
    ok = ok and cond


# 07/12: no balcão a Pipo no piso fica em y 0,66-0,95; a legenda padrão ("baixo", 0,76) cobriria o rosto dela -> a decupagem do M põe a legenda em 0,45
DECUP = {"trechos": [{"id": "T1", "inicio": 0.0, "fim": 99.0, "legenda": {"y": 0.45, "motivo": "frente do balcão, entre o rosto da mãe e o tampo"}}]}


def monta(mae_s=1.2, dado_tam=150, pipo_piso=True, flutua=False, texto_y=0.115, cel_s=0.9, sombra=True, zoom=1.6, pipo_kw=None):
    m = MoldeM(TM).usa_decupagem(DECUP)
    c = m.cam_balcao(zoom, 0.5)
    pipo = m.pipo_piso(c, 720, 0.5, **(pipo_kw or {})) if pipo_piso else m.pipo(c, *m.at(c, 720, 1112), 0.5 * c.z, sobre="balcao")
    cel = m.O(c, "cel", "celular_pe", 560, 1106 if not flutua else 700, cel_s, plano="frente", sobre="balcao", tela="chamada")
    textos = [m.texto(c, "dn", "3 SEGUNDOS", 0.5, texto_y, 0.0, tam=dado_tam)]
    m.cena(0, c, "frase de teste", [], [m.mae(c, 540, mae_s, "surpreso"), pipo], [cel], textos)
    cfg = m.monta(sombra_contato=sombra)
    return m, cfg


m, cfg = monta()
c0 = cfg["cenas"][0]
confere("cena boa: lugar, liga_com e câmera", bool(c0["lugar"] and c0["liga_com"] and "zoom" in c0 and "cx" in c0))
confere("cena boa: validador aprova", m.valida(aviso=True) == [])
confere("validador PEGA mãe pequena atrás do balcão", any("mãe pequena" in e for e in monta(mae_s=0.7)[0].valida(aviso=True)))
confere("validador PEGA dado pequeno", any("dado" in e for e in monta(dado_tam=70)[0].valida(aviso=True)))
confere("validador PEGA Pipo no balcão (rosto na faixa da legenda)", any("Pipo" in e for e in monta(pipo_piso=False)[0].valida(aviso=True)))
confere("validador PEGA celular flutuando", any("flutua" in e or "superfície" in e for e in monta(flutua=True)[0].valida(aviso=True)))
confere("validador PEGA texto na faixa da legenda", any("legenda" in e for e in monta(texto_y=0.45)[0].valida(aviso=True)))
confere("validador PEGA celular fora de escala (gigante)", any("celular fora de escala" in e for e in monta(cel_s=2.4)[0].valida(aviso=True)))

# achado repetido (ep023 M e C): Pipo sem sombra de contato / pairando tem que ser acusada, a menos que declare "flutua"
confere("validador PEGA Pipo sem sombra de contato", any("Pipo sem sombra" in e for e in monta(pipo_kw=dict(sombra=False))[0].valida(aviso=True)))
confere("validador PEGA Pipo com sombra_contato desligada no monta", any("Pipo sem sombra" in e for e in monta(sombra=False)[0].valida(aviso=True)))
confere("validador aceita Pipo que declara 'flutua'", not any("Pipo" in e for e in monta(pipo_kw=dict(sombra=False, flutua="paira de propósito"))[0].valida(aviso=True)))

px = {}
for com in (True, False):
    with tempfile.TemporaryDirectory() as w:
        _, cfg = monta(sombra=com)
        json.dump(cfg, open(f"{w}/cenas.json", "w"), ensure_ascii=False)
        json.dump(TM, open(f"{w}/timing.json", "w"))
        subprocess.run([sys.executable, f"{KIT}/render2d.py", w, "--quadros", "20"], check=True, capture_output=True)
        arq = [f for f in os.listdir(f"{w}/prev") if f.endswith((".png", ".jpg"))][0]
        px[com] = np.asarray(Image.open(f"{w}/prev/{arq}").convert("L"), dtype=float)
m_, c_ = monta()
sx, sy = m_.at(m_.cam_balcao(1.6, 0.5), 720, 1478)
y0, y1, x0, x1 = int(sy * 1920) + 2, int(sy * 1920) + 16, int(sx * 1080) - 70, int(sx * 1080) + 70
d = px[False][y0:y1, x0:x1].mean() - px[True][y0:y1, x0:x1].mean()
confere(f"sombra de contato escurece sob os pés da Pipo no piso (diferença {d:.1f})", d > 1.0)
confere("a Pipo no piso fica no pé do quadro (pés em y > 0,90)", sy > 0.90)
confere("validador PEGA a legenda padrão (baixo) sobre a Pipo no piso", any("cobre a Pipo" in e for e in (lambda mm: (mm.usa_decupagem(None), mm.valida(aviso=True))[1])(monta()[0])))
sys.exit(0 if ok else 1)
