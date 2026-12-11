import json, os, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import batida as B


def test_cortes_na_batida_tem_erro_zero():
    beat = 60 / 120
    assert B.erro_medio([beat * 3, beat * 7], 120, 0.0) < 1e-9


def test_offset_alinha_cortes_deslocados():
    beat = 60 / 115
    cortes = [beat * k + 0.2 for k in (2, 5, 9, 14)]
    off, err = B.melhor_offset(cortes, 115)
    assert err < 0.005 and B.erro_medio(cortes, 115, 0.0) > 0.1


def test_aplica_grava_cenas_e_meta():
    d = tempfile.mkdtemp()
    json.dump({"cenas": [{"em": 0}, {"em": 3.1}, {"em": 6.4}]}, open(os.path.join(d, "cenas.json"), "w"))
    json.dump({"titulo": "x"}, open(os.path.join(d, "meta.json"), "w"))
    n, antes, off, depois = B.aplica(d, 115)
    c = json.load(open(os.path.join(d, "cenas.json")))
    m = json.load(open(os.path.join(d, "meta.json")))
    assert n == 2 and c["musica"] == "procedural:batida_115" and m["e_musica"]["ig"] == "em_alta" and depois <= antes


def test_estilo_leve():
    d = tempfile.mkdtemp()
    json.dump({"cenas": [{"em": 0}, {"em": 2.0}]}, open(os.path.join(d, "cenas.json"), "w"))
    B.aplica(d, None, "leve")
    c = json.load(open(os.path.join(d, "cenas.json")))
    assert c["musica"] == "procedural:trilha_leve_96"

