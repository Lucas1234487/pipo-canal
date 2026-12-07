"""Teste do lugar `sala_sofa` do MOLDE M (kit2d/moldes/M.py + kit2d/sala_sofa.py). Uso: python3 kit2d/testes/molde_M/teste_sala_sofa.py
Confere: (1) a cena boa (homem sentado em escala real, Pipo no braço do sofá com sombra grande, objetos na mesa, dado grande) passa no validador e sai com lugar/liga_com;
(2) o validador PEGA Pipo sem apoio de sofá, Pipo com sombra pequena, adulto fora de escala, criança em pé com o rosto na faixa da legenda, texto na faixa da legenda e dado pequeno;
(3) renderiza 1 quadro e confere por pixel que a Pipo no braço tem sombra de contato (mais escuro com a sombra ligada) e que o celular da tela `retro` desenha a capa (pixels da capa amarelada)."""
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


def monta(s_homem=1.0, sobre="braco_dir", sombra_larg=1.9, texto_y=0.12, dado_tam=104, crianca_em_pe=False, sombra=True, leg=None):
    m = MoldeM(TM, "sala_sofa").usa_decupagem({"trechos": [{"id": "T1", "inicio": 0, "fim": 99, "legenda": leg}]} if leg else None)
    c = m.cam_sala(1.4, 0.56, 0.60)
    pipo = m.pipo_sofa(c, 790, sobre=sobre, sombra_larg=sombra_larg) if sobre != "piso_chao" else m.pipo(c, *m.at(c, 790, 1500), 0.5 * c.z, sobre=None, sombra_larg=sombra_larg)
    pers = [m.homem(c, 520, s_homem, "envergonhado", segura="celular", olhar="celular", tela="retro"), pipo]
    if crianca_em_pe:
        pers.append(m.crianca(c, 345, 1585, 0.6))
    cel = m.O(c, "fone", "fone", 430, 1721, 1.0, plano="frente", sobre="mesa")
    m.cena(0, c, "frase de teste", [], pers, [cel], [m.texto(c, "dn", "30 ANOS E MEIO", 0.5, texto_y, 0.0, tam=dado_tam)])
    return m, m.monta(sombra_contato=sombra)


m, cfg = monta()
c0 = cfg["cenas"][0]
confere("cena boa: lugar, liga_com e câmera", bool(c0["lugar"] and c0["liga_com"] and "zoom" in c0 and "cx" in c0))
confere("cena boa: validador aprova", m.valida(aviso=True) == [])
confere("validador PEGA Pipo sem apoio de sofá (no chão)", any("Pipo sem apoio" in e for e in monta(sobre="piso_chao")[0].valida(aviso=True)))
confere("validador PEGA Pipo com sombra pequena", any("sombra de contato pequena" in e for e in monta(sombra_larg=1.0)[0].valida(aviso=True)))
confere("validador PEGA adulto fora de escala real", any("fora de escala real" in e for e in monta(s_homem=1.5)[0].valida(aviso=True)))
confere("validador PEGA criança em pé com o rosto na faixa da legenda", any("faixa da legenda" in e and "crianca" in e for e in monta(crianca_em_pe=True, leg={"y": 0.60})[0].valida(aviso=True)))
confere("validador PEGA texto na faixa da legenda", any("legenda" in e for e in monta(texto_y=0.76)[0].valida(aviso=True)))
confere("validador PEGA dado pequeno", any("dado" in e for e in monta(dado_tam=60)[0].valida(aviso=True)))
confere("validador PEGA Pipo sem sombra de contato (sombra_contato desligada)", any("sem sombra" in e for e in monta(sombra=False)[0].valida(aviso=True)))

px = {}
for com in (True, False):
    with tempfile.TemporaryDirectory() as w:
        _, cfg = monta(sombra=com)
        json.dump(cfg, open(f"{w}/cenas.json", "w"), ensure_ascii=False)
        json.dump(TM, open(f"{w}/timing.json", "w"))
        subprocess.run([sys.executable, f"{KIT}/render2d.py", w, "--quadros", "20"], check=True, capture_output=True)
        arq = [f for f in os.listdir(f"{w}/prev") if f.endswith((".png", ".jpg"))][0]
        px[com] = np.asarray(Image.open(f"{w}/prev/{arq}").convert("RGB"), dtype=float)
m_, _ = monta()
c_ = m_.cam_sala(1.4, 0.56, 0.60)
sx, sy = m_.at(c_, 790, 1157)
y0, y1, x0, x1 = int(sy * 1920) + 2, int(sy * 1920) + 14, int(sx * 1080) - 60, int(sx * 1080) + 60
d = px[False][y0:y1, x0:x1].mean() - px[True][y0:y1, x0:x1].mean()
confere(f"sombra de contato escurece sob a base da Pipo no braço do sofá (diferença {d:.1f})", d > 1.0)
# a capa amarelada da tela `retro` (celular na mão do homem) existe: pixels amarelo-areia (B49A6A) no meio do quadro
reg = px[True][700:1250, 300:760]
areia = ((abs(reg[..., 0] - 0xB4) < 22) & (abs(reg[..., 1] - 0x9A) < 22) & (abs(reg[..., 2] - 0x6A) < 22)).sum()
confere(f"a tela `retro` desenha a capa velha amarelada ({int(areia)} px)", areia > 300)
sys.exit(0 if ok else 1)
