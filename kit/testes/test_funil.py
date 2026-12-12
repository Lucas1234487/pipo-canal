import os, sys
from datetime import date
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import funil as F


def test_rodizio_cobre_os_3_bracos():
    assert {F.braco_do_dia(date(2026, 12, d)) for d in (10, 11, 12)} == set(F.BRACOS)


def test_pausado_desde_13_12():
    assert {F.braco_do_dia(date(2026, 12, d)) for d in range(13, 31)} == {"nenhum"}


def test_mimo_valido():
    m = {"funil": {"tipo": "mimo", "palavra": "PISTA", "mimo": "resposta",
                   "chamada_pt": "Comenta PISTA que eu te mando a resposta no direct",
                   "texto_dm_pt": "A pista era a farinha no avental do Ben: ele foi o único que tocou na massa."}}
    assert F.checa(m) == []


def test_mimo_sem_texto_falha():
    m = {"funil": {"tipo": "mimo", "palavra": "PISTA", "mimo": "resposta", "chamada_pt": "Comenta PISTA"}}
    assert any("texto_dm_pt" in x for x in F.checa(m))


def test_participacao_precisa_pergunta():
    assert F.checa({"funil": {"tipo": "participacao"}})
    assert F.checa({"funil": {"tipo": "participacao", "pergunta_pt": "O que a Pipo deveria fazer agora?"}}) == []


def test_sem_funil_avisa():
    assert F.checa({})
