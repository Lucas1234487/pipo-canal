"""Testes do kit/gemini.py sem rede: ordem dos modelos com busca e código 3 quando a busca está sem cota."""
import os, sys
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import gemini  # noqa: E402

LISTA = [{"name": f"models/{n}", "supportedGenerationMethods": ["generateContent"]}
         for n in ["gemini-3.8-flash", "gemini-3.6-flash", "gemini-2.5-flash", "gemini-4-argon"]]


def test_busca_tenta_familia_2_primeiro(monkeypatch):
    monkeypatch.setattr(gemini, "modelos", lambda: LISTA)
    assert gemini.candidatos("flash", busca=True)[0] == "gemini-2.5-flash"
    assert gemini.candidatos("flash")[0] == "gemini-3.8-flash"


def test_busca_sem_cota_sai_com_codigo_3(monkeypatch, tmp_path):
    monkeypatch.setattr(gemini, "modelos", lambda: LISTA)
    def falha(*a, **k):
        raise gemini.ErroAPI(429, "RESOURCE_EXHAUSTED")
    monkeypatch.setattr(gemini, "gerar", falha)
    monkeypatch.setattr(sys, "argv", ["gemini.py", "texto", "--prompt", "fato x", "--busca"])
    with pytest.raises(SystemExit) as e:
        gemini.main()
    assert e.value.code == 3


def test_sem_busca_erro_continua_codigo_1(monkeypatch):
    monkeypatch.setattr(gemini, "modelos", lambda: LISTA)
    def falha(*a, **k):
        raise gemini.ErroAPI(429, "x")
    monkeypatch.setattr(gemini, "gerar", falha)
    monkeypatch.setattr(sys, "argv", ["gemini.py", "texto", "--prompt", "rascunho"])
    with pytest.raises(SystemExit) as e:
        gemini.main()
    assert e.value.code == 1
