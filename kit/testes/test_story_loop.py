import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import story_loop as sl

LOOP = {"em_jogo": "a", "grande_pergunta": "b", "finta": "c", "novo_gancho": "d", "ate_s": 22}


# 12/12 (Lucas: "cadê o looping de retenção?"): o story loop virou FALHA nos 3 pilares.
def test_h_sem_loop_falha():
    f, w, o = sl.checa({}, "H")
    assert any("story_loop" in x for x in f)


def test_h_com_um_loop_falha():
    f, w, o = sl.checa({"story_loop": [LOOP]}, "H")
    assert any("pelo menos 2" in x for x in f)


def test_h_com_dois_loops_ok():
    f, w, o = sl.checa({"story_loop": [LOOP, LOOP]}, "H")
    assert not f and not w and o


def test_campo_faltando_falha():
    f, w, o = sl.checa({"story_loop": [{"em_jogo": "a"}]}, "C")
    assert any("grande_pergunta" in x for x in f)


def test_c_e_m_sem_loop_falham():
    for p in ("C", "M"):
        f, w, o = sl.checa({}, p)
        assert any("story_loop" in x for x in f), p


def test_c_com_um_loop_ok():
    f, w, o = sl.checa({"story_loop": [LOOP]}, "C")
    assert not f and o


def test_template_titulo():
    f, w, o = sl.checa({"story_loop": [LOOP]}, "C", meta={})
    assert any("template_titulo" in x for x in w)
    f, w, o = sl.checa({"story_loop": [LOOP]}, "C", meta={"template_titulo": "nenhum"})
    assert not w


if __name__ == "__main__":
    for k, fn in sorted(globals().items()):
        if k.startswith("test_"):
            fn(); print("ok", k)
