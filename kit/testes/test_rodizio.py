import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import guardrails as g


def test_antes_do_rodizio_grade_cedo_fixa():
    assert dict(zip("MCH", g.slots_do_dia("2026-12-14"))) == {"M": "12:07", "C": "07:33", "H": "18:03"}
    assert g.rodizio("2026-12-14") == "CMH"


def test_rodizio_de_3_dias():
    assert [g.rodizio(f"2026-12-{d}") for d in (15, 16, 17, 18)] == ["CMH", "MHC", "HCM", "CMH"]
    assert dict(zip("MCH", g.slots_do_dia("2026-12-17"))) == {"M": "18:03", "C": "12:07", "H": "07:33"}


def test_cada_pilar_passa_pelos_3_horarios():
    for p in "MCH":
        horas = {g.slot_pilar(f"2026-12-{d}", p) for d in (15, 16, 17)}
        assert horas == {"07:33", "12:07", "18:03"}, (p, horas)


def test_fim_de_semana_usa_horarios_de_sabado_e_domingo():
    assert sorted(g.slots_do_dia("2026-12-19")) == ["08:37", "12:13", "18:06"]


if __name__ == "__main__":
    for k, f in sorted(globals().items()):
        if k.startswith("test_"):
            f(); print("ok", k)
