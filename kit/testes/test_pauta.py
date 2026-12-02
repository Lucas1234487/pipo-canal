"""Banco de pautas (kit/pauta.py): rotação e filtro de atenção."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import pauta  # noqa: E402
from datetime import date


def _p(i, fam, pilar, usada=None):
    return {"id": i, "familia": fam, "pilar": pilar, "premissa": i, "gancho": i, "virada": i, "prova": "x", "usada": usada}


def test_banco_real_valido():
    ps = pauta.carregar()
    assert len(ps) >= 40
    assert len({p["id"] for p in ps}) == len(ps)
    for p in ps:
        assert p["familia"] in pauta.FAMILIAS[p["pilar"]]


def test_h_nao_repete_familia_dos_3_ultimos():
    ps = [_p("a1", "H-REGRAS", "H", "2026-12-01"), _p("a2", "H-REGRAS", "H"), _p("b1", "H-MITO", "H"), _p("c1", "H-LENDA", "H")]
    seq = [p["familia"] for _, pil, p in pauta.proximas(ps, 2, date(2026, 12, 3)) if pil == "H"]
    assert seq[0] != "H-REGRAS" and seq[1] != "H-REGRAS"


def test_c_ese_volta_a_cada_3():
    ps = [_p(f"e{i}", "C-ESE", "C") for i in range(3)] + [_p(f"t{i}", "C-TELA", "C") for i in range(3)] + [_p(f"m{i}", "C-MITO", "C") for i in range(3)]
    seq = [p["familia"] for _, pil, p in pauta.proximas(ps, 6, date(2026, 12, 3)) if pil == "C"]
    assert seq[0] == "C-ESE"
    for i in range(len(seq) - 2):
        assert "C-ESE" in seq[i:i + 3]


def test_filtro_reprova_morna_e_sem_bloco():
    ps = [_p("h1", "H-LENDA", "H")]
    f, _, _ = pauta.checa_roteiro({}, "H", ps)
    assert f
    sopa = {"pauta": {"id": "h1", "familia": "H-LENDA", "atencao": {"aposta": 0, "provado": 0, "nome": 0, "bar": 1, "virada": 1}}}
    f, _, _ = pauta.checa_roteiro(sopa, "H", ps)
    assert any("MORNA" in x for x in f)
    zero = {"pauta": {"id": "h1", "familia": "H-LENDA", "atencao": {"aposta": 2, "provado": 0, "nome": 2, "bar": 2, "virada": 2}}}
    assert pauta.checa_roteiro(zero, "H", ps)[0]
    boa = {"pauta": {"id": "h1", "familia": "H-LENDA", "atencao": {"aposta": 2, "provado": 2, "nome": 1, "bar": 2, "virada": 1}}}
    assert pauta.checa_roteiro(boa, "H", ps)[0] == []


def test_m_nao_passa_pelo_banco():
    assert pauta.checa_roteiro({}, "M", []) == ([], [], [])


def test_serie_pode_repetir_familia():
    pautas = [{"id": "h-mundo-a", "familia": "H-MUNDO", "pilar": "H", "usada": "2026-12-12"},
              {"id": "h-mundo-b", "familia": "H-MUNDO", "pilar": "H", "usada": None}]
    bloco = {"id": "h-mundo-b", "familia": "H-MUNDO",
             "atencao": {"aposta": 2, "provado": 2, "nome": 1, "bar": 2, "virada": 2}}
    f, _, _ = pauta.checa_roteiro({"pauta": bloco}, "H", pautas)
    assert any("repetida" in x for x in f)
    f, _, _ = pauta.checa_roteiro({"pauta": bloco, "serie": "O mundo dos 5 segundos", "parte": 2}, "H", pautas)
    assert not f
