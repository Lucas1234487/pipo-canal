import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import story_loop as sl

LOOP = {"em_jogo": "a", "grande_pergunta": "b", "finta": "c", "novo_gancho": "d", "ate_s": 22}


def test_h_sem_loop_avisa():
    f, w, o = sl.checa({}, "H")
    assert not f and any("story_loop" in x for x in w)


def test_h_com_um_loop_avisa():
    f, w, o = sl.checa({"story_loop": [LOOP]}, "H")
    assert any("pelo menos 2" in x for x in w)


def test_h_com_dois_loops_ok():
    f, w, o = sl.checa({"story_loop": [LOOP, LOOP]}, "H")
    assert not f and not w and o


def test_campo_faltando():
    f, w, o = sl.checa({"story_loop": [{"em_jogo": "a"}]}, "C")
    assert any("grande_pergunta" in x for x in w)


def test_c_sem_loop_nao_avisa():
    f, w, o = sl.checa({}, "C")
    assert not f and not w


def test_template_titulo():
    f, w, o = sl.checa({}, "C", meta={})
    assert any("template_titulo" in x for x in w)
    f, w, o = sl.checa({}, "C", meta={"template_titulo": "nenhum"})
    assert not w
