# Regra de 19/12 (Lucas): a arte da estampa aparece no vídeo; a Pipo é detalhe minúsculo fora da linha própria dela.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import guardrails


def _r(meta):
    R = guardrails.Res()
    guardrails.checa_estampa_em_cena(R, meta)
    return str(R.__dict__)


def test_sem_estampa_nao_cobra():
    assert "estampa_em_cena" not in _r({})


def test_estampa_sem_cena_falha():
    r = guardrails.Res(); guardrails.checa_estampa_em_cena(r, {"estampa": "raio.png"})
    assert "estampa_em_cena" in str(r.__dict__) and "reaproveitar frame" in str(r.__dict__)


def test_estampa_com_cena_passa():
    assert "reaproveitar frame" not in _r({"estampa": "raio.png", "cena_estampa_s": 312})


def test_pipo_grande_fora_da_linha_avisa():
    assert "pipo_na_estampa" in _r({"estampa": "raio.png", "cena_estampa_s": 10, "pipo_na_estampa": "destaque"})
    assert "pipo_na_estampa" not in _r({"estampa": "pipo.png", "cena_estampa_s": 10, "pipo_na_estampa": "destaque", "linha_pipo": True})
