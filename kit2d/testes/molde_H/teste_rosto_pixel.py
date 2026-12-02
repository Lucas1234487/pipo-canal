"""Teste da checagem de ROSTO COBERTO POR PIXEL (02/12: uma cadeira/carteira ficou na frente do rosto de uma criança num vídeo de exemplo e passou, porque a checagem
por caixa ignorava "objeto genérico sem tamanho conhecido"). Aqui o valida() do molde H renderiza o que vem depois do personagem e mede o rosto coberto.
Sem MP4: só o validador (render2d.Filme.rosto_coberto, 3 quadros por cena). Uso: python3 kit2d/testes/molde_H/teste_rosto_pixel.py"""
import os, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(os.path.dirname(AQUI))
sys.path.insert(0, KIT)
from moldes.H import MoldeH
TM = {"lines": [{"i": 0, "start": 0.1, "dur": 2.0, "words": [["Teste", 0.1, 0.5]]}], "total": 3.0, "aud": []}
ok = True


def confere(n, c):
    global ok; print(("PASSOU  " if c else "FALHOU  ") + n); ok = ok and c


def monta(cadeira=None, abraco=None, abraco_perm=False, cad_perm=False, crianca=True):
    """Criança (ou adulto) em pé no corredor; `cadeira`: None | "frente" | "atras" (poltrona, objeto genérico sem tamanho conhecido); `abraco`: segunda pessoa (escala maior, desenhada depois) na frente do rosto."""
    m = MoldeH(TM); c = m.cam(1.0, 0.5, 0.55)
    kw = dict(idade="crianca") if crianca else {}
    pes = [m.pessoa(c, "kid", 540, "corredor", 1.0, dy=60, **kw)]
    if abraco:
        kw2 = dict(permite_sobre_rosto=True) if abraco_perm else {}
        pes.append(m.pessoa(c, "mae", 540, "corredor", abraco, dy=60, **kw2))
    fundo, frente = [], []
    if cadeira:
        kw3 = dict(permite_sobre_rosto=True) if cad_perm else {}
        o = m.O(c, "cadeira", "poltrona", 540, 1500, 1.6, plano="frente" if cadeira == "frente" else "fundo", sobre="piso", **kw3)
        (frente if cadeira == "frente" else fundo).append(o)
    m.cena(0, "corredor", c, "teste", fundo, pes, frente, [])
    m.monta(); return m


def pixel(m):
    t0 = time.time(); e = [x for x in m.valida(aviso=True) if "rosto de '" in x and "cobre" in x]; return e, time.time() - t0


e, dt = pixel(monta()); confere(f"criança sozinha: nada cobre o rosto ({dt:.1f} s)", e == [])
e, dt = pixel(monta(cadeira="frente"))
print("   ", e)
confere(f"PEGA a cadeira na frente do rosto da criança ({dt:.1f} s)", any("'cadeira' cobre" in x and "do rosto de 'kid'" in x for x in e))
confere("mensagem no formato 'cena N: <elemento> cobre X% do rosto de <personagem>'", any(x.startswith("cena 0: 'cadeira' cobre ") and "% do rosto de 'kid'" in x for x in e))
e, dt = pixel(monta(cadeira="atras")); confere("a MESMA cadeira atrás da criança passa", e == [])
e, dt = pixel(monta(cadeira="frente", cad_perm=True)); confere("cadeira na frente com permite_sobre_rosto=True passa", e == [])
e, dt = pixel(monta(abraco=1.6)); print("   ", e)
confere("PEGA a mãe desenhada por cima do rosto da criança (sem declarar)", any("'mae' cobre" in x and "'kid'" in x for x in e))
e, dt = pixel(monta(abraco=1.6, abraco_perm=True)); confere("abraço com permite_sobre_rosto=True passa", e == [])
print("OK" if ok else "FALHOU"); sys.exit(0 if ok else 1)
