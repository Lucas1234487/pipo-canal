# Trava do guardrail semanal dentro do portão por vídeo (19/12): segura só novidade, nunca o corte comum.
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import guardrail
import guardrails


def _pasta(tmp_path, meta):
    p = tmp_path / "2026-12-24_M"
    p.mkdir()
    (p / "meta.json").write_text(json.dumps(meta), encoding="utf-8")
    return str(p)


def _trava(tmp_path, monkeypatch):
    (tmp_path / "dados").mkdir()
    (tmp_path / "dados" / "trava_semanal.json").write_text(json.dumps({"semana": "2026-W52", "motivo": "sem mudança"}), encoding="utf-8")
    monkeypatch.setattr(guardrail, "RAIZ_PADRAO", str(tmp_path))
    real = guardrail.checa_trava
    monkeypatch.setattr(guardrail, "checa_trava", lambda m, raiz=None: real(m, str(tmp_path)))


def test_portao_segura_novidade(tmp_path, monkeypatch):
    _trava(tmp_path, monkeypatch)
    r = guardrails.checa(_pasta(tmp_path, {"novidade": "série nova"}))
    assert "semanal_reprovado" in str(r.__dict__)


def test_portao_deixa_passar_corte(tmp_path, monkeypatch):
    _trava(tmp_path, monkeypatch)
    r = guardrails.checa(_pasta(tmp_path, {"novidade": "série nova", "origem": "corte", "longo_pai": "x"}))
    assert "semanal_reprovado" not in str(r.__dict__)
