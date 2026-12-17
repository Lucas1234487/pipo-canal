"""A6 e A7 (backlog 15/12): aval do dia (troca) e pipo_charme em kit/guardrails.py.
Rodar: python -I kit/testes/test_aval.py   (ou pytest)
"""
import json, os, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import guardrails  # noqa: E402

AVAL = """# Aval 2026-12-20
| pilar | tema | gancho | virada | prova de crença | charme | status |
|---|---|---|---|---|---|---|
| C | tema c | g | v | p | não | ok |
| M | tema m | g | v | p | sugiro | troca: outro tema, de animal |
| H | tema h | g | v | p | ok | ok |
"""


def _raiz(aval=AVAL):
    r = tempfile.mkdtemp()
    os.makedirs(os.path.join(r, "docs", "diretor", "aval"))
    if aval:
        open(os.path.join(r, "docs", "diretor", "aval", "2026-12-20.md"), "w", encoding="utf-8").write(aval)
    os.makedirs(os.path.join(r, "fila"))
    return r


def _roda(r, nome, meta, aval_raiz=None):
    pasta = os.path.join(r, "fila", nome)
    os.makedirs(pasta, exist_ok=True)
    json.dump(meta, open(os.path.join(pasta, "meta.json"), "w"))
    R = guardrails.Res()
    guardrails.checa_aval(R, pasta, nome[-1], meta, raiz=aval_raiz or r)
    return R.itens


def _falhas(it):
    return [i for i in it if i[0] == "FALHA"]


def test_troca_nao_pode_ser_produzida():
    r = _raiz()
    assert any("troca" in i[2] for i in _falhas(_roda(r, "2026-12-20_M", {})))
    assert not _falhas(_roda(r, "2026-12-20_M", {"aval_troca_atendida": True}))      # tema refeito
    assert not _falhas(_roda(r, "2026-12-20_C", {}))                                  # status ok


def test_sem_aval_so_avisa():
    r = _raiz(aval=None)
    it = _roda(r, "2026-12-20_C", {})
    assert not _falhas(it) and any(i[0] == "AVISO" for i in it)


def test_pipo_charme_exige_ok_no_aval():
    r = _raiz()
    assert any("sem 'ok'" in i[2] for i in _falhas(_roda(r, "2026-12-20_M", {"pipo_charme": True, "aval_troca_atendida": True})))
    assert not _falhas(_roda(_raiz(), "2026-12-20_H", {"pipo_charme": True}))        # charme ok no aval
    assert any("sem aval" in i[2] for i in _falhas(_roda(_raiz(aval=None), "2026-12-20_H", {"pipo_charme": True})))


def test_pipo_charme_so_um_por_semana():
    r = _raiz()
    json.dump({"pipo_charme": True}, open(os.path.join(os.makedirs(os.path.join(r, "fila", "2026-12-17_M"), exist_ok=True) or r, "fila", "2026-12-17_M", "meta.json"), "w"))
    assert any("na semana" in i[2] for i in _falhas(_roda(r, "2026-12-20_H", {"pipo_charme": True})))
    os.makedirs(os.path.join(r, "fila", "2026-12-10_M"), exist_ok=True)               # fora da janela de 6 dias
    json.dump({"pipo_charme": True}, open(os.path.join(r, "fila", "2026-12-10_M", "meta.json"), "w"))
    r2 = _raiz()
    os.makedirs(os.path.join(r2, "fila", "2026-12-10_M")); json.dump({"pipo_charme": True}, open(os.path.join(r2, "fila", "2026-12-10_M", "meta.json"), "w"))
    assert not _falhas(_roda(r2, "2026-12-20_H", {"pipo_charme": True}))


def test_bloco_idioma_pt_exige_experimento_idioma():
    """E2 (17/12): 2026-12-18 é bloco PT do E-IDIOMA; 2026-12-20 é bloco EN; antes de 18/12 não cobra."""
    for nome, meta, falha in [("2026-12-18_C", {}, True), ("2026-12-18_C", {"experimento_idioma": "en"}, True),
                              ("2026-12-18_C", {"experimento_idioma": "pt"}, False), ("2026-12-20_C", {}, False),
                              ("2026-12-15_C", {}, False)]:
        R = guardrails.Res()
        guardrails.checa_bloco_idioma(R, os.path.join(tempfile.mkdtemp(), nome), meta)
        assert bool(_falhas(R.itens)) == falha, (nome, meta)


def test_so_um_longo_por_semana():
    """E3 (17/12): 2026-12-15 (terça) já tem longo; 2026-12-17 é a mesma semana ISO, 2026-12-22 é a seguinte."""
    r = tempfile.mkdtemp()
    for n in ("2026-12-15_LC", "2026-12-17_LH", "2026-12-22_LC", "2026-12-17_M"):
        os.makedirs(os.path.join(r, n))
    def roda(n):
        R = guardrails.Res(); guardrails.checa_longo_semana(R, os.path.join(r, n)); return R.itens
    assert _falhas(roda("2026-12-17_LH")) and _falhas(roda("2026-12-15_LC"))
    assert not _falhas(roda("2026-12-22_LC")) and not roda("2026-12-17_M")


def test_fixado_en_e_pt_iguais_falham():
    """E4 (17/12): AN6, comentário fixado por rede."""
    def roda(m):
        R = guardrails.Res(); guardrails.checa_fixado_por_rede(R, m); return R.itens
    assert _falhas(roda({"comentario_fixado": "What would you do?", "comentario_fixado_pt": " what would you do? "}))
    assert not _falhas(roda({"comentario_fixado": "What would you do?", "comentario_fixado_pt": "O que você faria?"}))
    assert roda({"comentario_fixado": "x"}) == []        # sem versão PT (dia EN): nada a comparar


if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"):
            v(); print("ok", k)
