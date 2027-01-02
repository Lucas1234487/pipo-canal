import json, os, sys
from datetime import datetime, timedelta
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import aprender as A


def m(fala, topo="", **k): return {x for x, v in A.marcas(dict(fala=fala, topo=topo, **k)).items() if v}


def test_marcas_da_abertura():
    assert "contexto" in m("Virgínia, Estados Unidos, mil novecentos e noventa e dois. Sete milhões.")
    assert "contexto" in m("Filipinas. Primeiro de outubro. Noite de sorteio.")
    assert "contexto" not in m("Existe um país que ainda está em 2019.")
    assert "situacao" in m("Dormiu na igreja?", "Quando você dorme na igreja e o cutucador vem vindo")
    assert "situacao" not in m("A Lua não cresce quando nasce.")
    assert {"corte", "recorte", "comprido"} <= m("Oi.", corte=True, recorte=True, dur=46)


def test_sem_video_nosso_vale_a_base_e_com_muitos_anda():
    z = {k: 0 for k in A.MARCAS}
    e, _, _ = A.ajusta([], []); assert e["situacao"] == -3.0
    X = [dict(z, situacao=i % 2) for i in range(80)]; e, _, _ = A.ajusta(X, [6.0 if x["situacao"] else 0.0 for x in X])
    assert e["situacao"] > 0        # os nossos dizem o contrário da base, com 80 vídeos: muda de lado
    e, _, _ = A.ajusta(X[:2], [0.0, 30.0]); assert e["situacao"] < 1.5        # 1 vídeo fora da curva não manda


def _L(n, y1, d0): return [dict(quando=d0 + timedelta(days=i), y=y1 if i % 2 else 0.0, marcas={"x": i % 2}) for i in range(n)]


def test_indicio_so_vira_licao_com_video_de_depois_e_cai():
    d = datetime(2027, 1, 1); L = _L(20, -6.0, d)
    a = A.estado(None, -5.0, 1.0, 10, 10, L, "x", "2027-01-20 10:00"); assert a["estado"] == "indicio"
    b = A.estado(a, -5.0, 1.0, 10, 10, L, "x", "2027-01-21 10:00"); assert b["estado"] == "indicio"          # ninguém publicou depois
    c = A.estado(b, -5.0, 1.0, 15, 15, _L(30, -6.0, d), "x", "2027-02-01 10:00"); assert c["estado"] == "vale"
    f = A.estado(c, -0.2, 1.0, 20, 20, _L(40, 0.0, d), "x", "2027-02-10 10:00"); assert f["estado"] == "caiu"
    assert [h["estado"] for h in f["historico"]] == ["indicio", "vale", "caiu"]
    assert A.estado(None, -5.0, 1.0, 3, 50, L, "x", "2027-01-20 10:00")["estado"] == "base"


def test_importar_junta_sem_repetir(tmp_path, monkeypatch):
    monkeypatch.setattr(A, "PUB", str(tmp_path / "p.csv")); monkeypatch.setattr(A, "TEXTOS", str(tmp_path / "t.json"))
    monkeypatch.setattr(A, "da_fila", lambda c: '{"link": "https://www.instagram.com/reel/AAA/"}' if "01-02_S7/agendado" in c else "")
    import subprocess
    class R: stdout = "2027-01-02_S7\n"
    monkeypatch.setattr(subprocess, "run", lambda *a, **k: R)
    monkeypatch.setattr(A, "abertura_da_pasta", lambda p: dict(fala="Oi.", topo=""))
    j = {"headers": [{"columns": ["IGRE02", "IGRE06", "IGRE23", "IGRE30"]}], "rows": [["20270102150000", "https://www.instagram.com/reel/AAA/", "100", "30"]]}
    f = tmp_path / "x.json"; f.write_text(json.dumps(j))
    assert A.importar("instagram", str(f))[:2] == (1, 0)
    j["rows"][0][2] = "900"; f.write_text(json.dumps(j)); assert A.importar("instagram", str(f))[:2] == (0, 1)
    r = A.le_csv(A.PUB); assert len(r) == 1 and r[0]["views"] == "900" and r[0]["video"] == "2027-01-02_S7" and r[0]["quando"] == "2027-01-02 12:00"


def test_corte_recortado_ou_que_so_situa_vai_arrumar():
    O, _ = A.escolher([dict(id="a", fala="Paris, quase trezentos anos atrás.", corte=True, recorte=False), dict(id="b", fala="Existe um país em 2019.", corte=True, recorte=True),
                       dict(id="c", fala="Existe um país em 2019.", corte=True, recorte=False)])
    assert [x["id"] for x in O if x["passa"]] == ["c"]
