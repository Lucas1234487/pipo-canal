"""kit/licencas.py: licenças permitidas, crédito obrigatório em CC BY, bloco de créditos, CLI.
Rodar: python -I kit/testes/test_licencas.py   (ou python -m pytest -q kit/testes)
"""
import json, os, sys, tempfile

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, KIT)
import licencas  # noqa: E402

OK_CC0 = {"id": "m1", "arquivo": "a.jpg", "fonte_url": "https://example.org/a", "autor": "X",
          "licenca": "CC0", "licenca_url": "", "onde_usa": "cap1", "credito": ""}
OK_BY = {"id": "m2", "arquivo": "b.mp4", "fonte_url": "https://commons.wikimedia.org/wiki/File:B.webm", "autor": "Ana",
         "licenca": "cc by 4.0", "licenca_url": "https://creativecommons.org/licenses/by/4.0/", "onde_usa": "cap2",
         "credito": '"B" by Ana, CC BY 4.0, via Wikimedia Commons'}


def test_normaliza():
    assert licencas.normaliza("public domain") == "PD"
    assert licencas.normaliza("CC0 1.0") == "CC0"
    assert licencas.normaliza("cc by 4.0") == "CC-BY-4.0"
    for ruim in ("CC-BY-SA-4.0", "CC-BY-NC-4.0", "CC-BY-ND-2.0", "royalty free", "", None):
        assert licencas.normaliza(ruim) is None, ruim


def test_valida_ok_e_erros():
    assert licencas.valida([OK_CC0, OK_BY]) == []
    ruim = dict(OK_BY, id="m3", licenca="CC-BY-SA-4.0")
    assert any("não permitida" in e for e in licencas.valida([ruim]))
    sem = dict(OK_BY, id="m4", credito="")
    assert any("crédito" in e for e in licencas.valida([sem]))
    assert any("repetido" in e for e in licencas.valida([OK_CC0, OK_CC0]))
    assert any("fonte_url" in e for e in licencas.valida([dict(OK_CC0, fonte_url="")]))


def test_bloco_creditos():
    bloco = licencas.bloco_creditos([OK_CC0, OK_BY])
    assert bloco.startswith("Credits:") and "by Ana" in bloco and "a.jpg" not in bloco


def test_cli():
    with tempfile.TemporaryDirectory() as d:
        assert licencas.main(["validar", d]) == 1  # sem licencas.json
        with open(os.path.join(d, "licencas.json"), "w", encoding="utf-8") as f:
            json.dump([OK_CC0, OK_BY], f)
        assert licencas.main(["validar", d]) == 0
        assert licencas.main(["creditos", d]) == 0
        assert licencas.main(["adicionar", d, "--id", "m9", "--arquivo", "c.wav", "--url", "https://freesound.org/s/1/",
                              "--autor", "Z", "--licenca", "CC-BY-NC-4.0"]) == 1


if __name__ == "__main__":
    for nome, fn in list(globals().items()):
        if nome.startswith("test_"):
            fn()
            print("ok", nome)
