"""Pauta do vídeo (kit/pauta.py): filtro de atenção sem o banco brasileiro (aposentado em 07/12).
Rodar: python -I kit/testes/test_pauta.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import pauta  # noqa: E402

TEND = {"fonte": "YouTube search US", "sinal": "3 shorts com 2 mi de views na semana"}


def _b(**kw):
    b = {"tema": "why dogs stare at the door", "tendencia": dict(TEND),
         "atencao": {"aposta": 2, "provado": 2, "nome": 1, "bar": 2, "virada": 1}}
    b.update(kw)
    return {"pauta": b}


def test_nao_depende_do_banco():
    assert pauta.carregar() == [] and pauta.proximas() == [] and pauta.livres() == {}
    assert pauta.main(["proximas"]) == 0


def test_filtro_reprova_morna_e_sem_bloco():
    f, _, _ = pauta.checa_roteiro({}, "H")
    assert f
    f, _, _ = pauta.checa_roteiro(_b(atencao={"aposta": 0, "provado": 0, "nome": 0, "bar": 1, "virada": 1}), "H")
    assert any("MORNA" in x for x in f)
    assert pauta.checa_roteiro(_b(atencao={"aposta": 2, "provado": 0, "nome": 2, "bar": 2, "virada": 2}), "C")[0]
    assert pauta.checa_roteiro(_b(), "H")[0] == []


def test_tendencia_obrigatoria_no_h_e_c():
    r = _b(); del r["pauta"]["tendencia"]
    assert any("tendencia" in x for x in pauta.checa_roteiro(r, "C")[0])


def test_m_so_avisa():
    f, w, _ = pauta.checa_roteiro({}, "M")
    assert f == [] and w


def test_genero_diferente_do_contrato_avisa():
    r = _b(genero="pet-humor"); r["contrato"] = {"genero": "weird-but-true"}
    f, w, _ = pauta.checa_roteiro(r, "C")
    assert not f and any("gênero" in x for x in w)


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")


def test_prova_de_crenca_em_mito_e_polemica():
    # A5: mito->verdade e polêmica exigem pauta.prova_crenca com tipo e número/fonte/link
    for marca in ({"formato": "mito_verdade"}, {"mito": "Dogs see only black and white"}, {"formato": "polemica"}):
        r = dict(_b(), **marca)
        assert any("prova_crenca" in x for x in pauta.checa_roteiro(r, "C")[0]), marca
        assert not any("prova_crenca" in x for x in pauta.checa_roteiro(r, "M")[0])        # no M só avisa
        assert any("prova_crenca" in x for x in pauta.checa_roteiro(r, "M")[1])
        r["pauta"]["prova_crenca"] = {"tipo": "busca", "numero": "40 mil buscas/mês"}
        assert not any("prova_crenca" in x for x in pauta.checa_roteiro(r, "C")[0])
    r = dict(_b(), formato="mito_verdade"); r["pauta"]["prova_crenca"] = {"tipo": "busca"}      # tipo sem número/fonte/link
    assert any("prova_crenca" in x for x in pauta.checa_roteiro(r, "H")[0])
    assert pauta.checa_roteiro(_b(), "H")[0] == []                                               # outro gênero: não exige
