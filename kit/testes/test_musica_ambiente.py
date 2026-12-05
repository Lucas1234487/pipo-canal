"""Musica ambiente de leve em todos os videos (05/12): sempre presente, sem bateria, baixa sob a voz e sem cobrir a fala.
Rodar: python3 -m pytest -q kit/testes/test_musica_ambiente.py   (ou python3 kit/testes/test_musica_ambiente.py)
A previa de cada estilo (kit2d/estilos/previa.py) repete esta medicao com a voz de teste e grava audio_relatorio.json."""
import os, sys
import numpy as np

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, KIT)
sys.path.insert(0, os.path.join(KIT, "..", "kit2d"))
import audio_estilo as AE  # noqa: E402
import sfx_procedural as S  # noqa: E402
from estilos import previa as P  # noqa: E402

SR = AE.SR


def _db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def test_ambiente_sem_bateria_e_em_loop():
    for nome in S.AMBIENTES:
        x = AE.procedural("ambiente_" + nome)
        assert len(x) / SR >= 8 and 0.7 < np.abs(x).max() <= 0.85
        assert abs(x[0] - x[-1]) < 0.15                        # sem degrau na emenda do loop
        env = np.abs(x).reshape(-1, SR // 20).max(axis=1)
        assert env.max() / (np.median(env) + 1e-9) < 4        # sem batidas (bateria teria picos de 10x)


def test_musica_nao_cobre_a_fala():
    n = 4 * SR
    voz = P.voz_teste(n, 4)
    ev = {"music_ambiente": True}
    cama = AE.cama(AE.procedural("ambiente_leve"), voz, n, ev)
    fala = np.abs(voz) > 0.02
    assert _db(cama[fala]) - _db(voz[fala]) <= -20            # musica pelo menos 20 dB abaixo da voz
    assert _db(cama[~fala]) > _db(cama[fala]) - 1             # sem voz a musica sobe (nao some)
    antigo = AE.cama(AE.procedural("ambiente_leve"), voz, n, {})   # sem a marca: ducking antigo (-20 dB) continua
    assert _db(antigo[fala]) > _db(cama[fala]) + 5


def test_procedural_nos_eventos():
    for nome in ("tesoura", "alfinete", "rangido", "ondas", "folha", "riscar", "pop"):
        assert len(AE.procedural(nome)) > 100


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f(); print("ok", k)
