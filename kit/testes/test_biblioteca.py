import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import biblioteca as B


def test_catalogo_tem_os_moldes_e_o_misto():
    cat = B.catalogo()
    fontes = " ".join(cat)
    assert "moldes/C.py" in fontes and "misto_cen.py" in fontes
    assert sum(len(v) for v in cat.values()) >= 20


def test_markdown_traz_a_regra_e_o_total():
    md = B.markdown({"x.py": ["a", "b"]})
    assert "1 por semana" in md and "Total: 2 lugares" in md and "`a`" in md


if __name__ == "__main__":
    for k, f in sorted(globals().items()):
        if k.startswith("test_"):
            f(); print("ok", k)
