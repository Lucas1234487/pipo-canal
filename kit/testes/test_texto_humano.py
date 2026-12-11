import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import texto_humano as th

NOSSO = ("You're not wishing on comet dust. It's rock. Most meteor showers are crumbs of icy comets. "
         "But these come from Phaethon, a rock over three miles wide. It dives closer to the Sun than Mercury, "
         "so it cracks, and Earth plows through its grit every December.")


def test_nosso_roteiro_passa_na_trava():
    f, w, n = th.checa(NOSSO)
    assert not f and n["SLOP DENSITY"] == 100.0


def test_vocabulario_de_ia_trava():
    f, w, n = th.checa("Let's delve into this seamless, robust journey. Stop scrolling and follow for more, "
                       "because in today's fast-paced world it is crucial to leverage every moment.")
    assert any("slop" in x for x in f)


def test_travessao_trava():
    f, w, n = th.checa("Your grandma swears she saw it — but it wasn't her. She was at the store, and the clock said nine.")
    assert any("fingerprint" in x for x in f)


def test_vazio():
    assert th.checa("") == ([], [], {})
