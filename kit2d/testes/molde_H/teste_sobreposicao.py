"""Teste da checagem de SOBREPOSIÇÃO de rosto do valida() (H de 02/12: o bebê saiu grudado na cara da mãe, ninguém viu antes de ir ao ar).
Sem render (só o validador): cena boa passa; bebê no rosto da mãe e cachorro na frente do rosto são PEGOS; `permite_sobre_rosto=True` (abraço de propósito) libera.
Uso: python3 kit2d/testes/molde_H/teste_sobreposicao.py"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, KIT)
from moldes.H import MoldeH
TM = {"lines": [{"i": 0, "start": 0.1, "dur": 2.0, "words": [["Teste", 0.1, 0.5]]}], "total": 3.0, "aud": []}
ok = True


def confere(n, c):
    global ok; print(("PASSOU  " if c else "FALHOU  ") + n); ok = ok and c


def monta(bebe_dy=None, bebe_perm=False, cao_wx=None, cao_s=1.0):
    m = MoldeH(TM); c = m.cam(1.0, 0.5, 0.55)
    pes = [m.pessoa(c, "mae", 540, "quarto_bebe", 1.0, dy=60)]
    if bebe_dy is not None:
        kw = dict(permite_sobre_rosto=True) if bebe_perm else {}
        pes.append(m.pessoa(c, "bebe", 540, "quarto_bebe", 0.35, dy=bebe_dy, **kw))
    if cao_wx is not None:
        pes.append(m.cao(c, "cao", cao_wx, "quarto_bebe", cao_s, dy=100))
    m.cena(0, "quarto_bebe", c, "teste", [], pes, [], [])
    m.monta(); return m


def sobre(m):
    return [e for e in m.valida(aviso=True) if "cobre o rosto" in e]


confere("mãe sozinha: sem erro de sobreposição", sobre(monta()) == [])
confere("bebê longe do rosto (no chão ao lado): passa", sobre(monta(bebe_dy=60)) == [])
confere("PEGA bebê grudado no rosto da mãe", any("'bebe' cobre o rosto de 'mae'" in e for e in sobre(monta(bebe_dy=-440))))
confere("abraço declarado (permite_sobre_rosto=True) passa", sobre(monta(bebe_dy=-440, bebe_perm=True)) == [])
confere("PEGA cachorro grande na frente do rosto", any("'cao' cobre o rosto" in e for e in sobre(monta(cao_wx=540, cao_s=3.0))))
confere("cachorro pequeno ao lado: passa", sobre(monta(cao_wx=900, cao_s=0.8)) == [])
print("OK" if ok else "FALHOU"); sys.exit(0 if ok else 1)
