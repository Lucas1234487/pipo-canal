"""Kokoro no kit/tts.py (19/12): provedor por configuracao, reserva para o edge-tts, tempos estimados.
O modelo e simulado (nada de download nem de rede). Rodar: python3 -m pytest -q kit/testes/test_tts_kokoro.py"""
import json, math, os, shutil, sys, wave

import pytest

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
import tts  # noqa: E402

precisa_ffmpeg = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="sem ffmpeg")


class KokoroFalso:
    """Imita o Kokoro em ONNX: silencio, tom de 0,1 s por palavra, silencio. Sem tempos por palavra."""
    onnx = object()

    def __init__(self, falha=False):
        self.chamadas = []; self.falha = falha

    def fala(self, texto, voz, speed):
        if self.falha:
            raise RuntimeError("modelo quebrado")
        self.chamadas.append((texto, voz, speed))
        sr = 24000
        n = int(0.1 * sr * len(texto.split()) / speed)
        tom = [0.5 * math.sin(2 * math.pi * 220 * i / sr) for i in range(n)]
        return [0.0] * 2400 + tom + [0.0] * 2400, sr, None


def _work(tmp_path, roteiro, pt=None):
    (tmp_path / "roteiro.json").write_text(json.dumps(roteiro), encoding="utf-8")
    if pt:
        (tmp_path / "roteiro_pt.json").write_text(json.dumps(pt), encoding="utf-8")
    return str(tmp_path)


@pytest.fixture(autouse=True)
def _sem_config(monkeypatch, tmp_path):
    monkeypatch.delenv("PIPO_TTS", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path / "casa"))   # nenhum ~/.pipo/tts.json de verdade entra no teste


# ---------- configuracao ----------

def test_padrao_e_auto():
    assert tts.config()["provedor"] == "auto"


def test_env_arquivo_e_roteiro(monkeypatch, tmp_path):
    casa = tmp_path / "casa" / ".pipo"; casa.mkdir(parents=True)
    (casa / "tts.json").write_text(json.dumps({"provedor": "edge", "voz_pt": "pf_dora"}))
    assert tts.config()["provedor"] == "edge"
    monkeypatch.setenv("PIPO_TTS", "kokoro")
    assert tts.config()["provedor"] == "kokoro"                 # ambiente vence o arquivo
    assert tts.config({"tts": "edge"})["provedor"] == "edge"    # roteiro vence os dois
    monkeypatch.setenv("PIPO_TTS", "qualquer")
    assert tts.config()["provedor"] == "auto"


def test_mapa_de_vozes():
    assert tts.voz_kokoro("pt-BR-AntonioNeural", "pt") == "pm_alex"
    assert tts.voz_kokoro("pt-BR-ThalitaMultilingualNeural", "pt") == "pf_dora"
    assert tts.voz_kokoro("en-US-AndrewMultilingualNeural", "en") == "am_michael"
    assert tts.voz_kokoro("en-US-EmmaMultilingualNeural", "en") == "af_heart"
    assert tts.voz_kokoro("x", "pt", {"voz_kokoro": "pm_santa"}) == "pm_santa"
    assert tts.voz_kokoro("x", "pt", None, {"voz_pt": "pf_dora"}) == "pf_dora"


def test_rate_para_speed():
    assert tts.rate_para_speed("+6%") == pytest.approx(1.06)
    assert tts.rate_para_speed("-10%") == pytest.approx(0.9)
    assert tts.rate_para_speed(None) == 1.0
    assert tts.rate_para_speed("+300%") == 2.0


# ---------- tempos ----------

def test_estima_palavras_cobre_a_frase_em_ordem():
    ws = tts.estima_palavras("Dizem que o raio cai, sim. Em 1969 caiu.", 3.0)
    assert [w for w, _, _ in ws] == "Dizem que o raio cai, sim. Em 1969 caiu.".split()
    inicios = [s for _, s, _ in ws]
    assert inicios == sorted(inicios) and inicios[0] >= 0
    fim = ws[-1][1] + ws[-1][2]
    assert 2.8 <= fim <= 3.0
    d = {w: du for w, _, du in ws}
    assert d["1969"] > d["Dizem"] > d["o"]                       # numero falado por extenso dura mais


def test_apara_tira_silencio():
    a = [0.0] * 1000 + [0.5] * 500 + [0.0] * 1000
    b = tts.apara(a, 24000, folga=0)
    assert len(b) == 500


# ---------- narracao completa ----------

@precisa_ffmpeg
def test_narra_com_kokoro(tmp_path, monkeypatch):
    monkeypatch.setenv("PIPO_TTS", "kokoro")   # 19/12 13:03: o padrao passou a ser o edge; Kokoro escolhido no roteiro/env
    w = _work(tmp_path, {"voz": "en-US-AndrewMultilingualNeural", "rate": "+10%",
                         "lines": [{"text": "They say lightning never strikes twice.", "pause": 0.3}, "Wrong."]})
    k = KokoroFalso()
    T = tts.narra(w, "", k)
    assert T["tts"] == "kokoro" and T["voz"] == "am_michael" and T["tempos"] == "estimado"
    assert T["voz_edge"] == "en-US-AndrewMultilingualNeural"
    assert k.chamadas[0][2] == pytest.approx(1.18)            # +10% do roteiro + 8 pontos (VELOCIDADE_EXTRA)
    disco = json.load(open(os.path.join(w, "timing.json"), encoding="utf-8"))
    assert [l["i"] for l in disco["lines"]] == [0, 1]
    l0, l1 = disco["lines"]
    assert l0["start"] == 0.45                                   # lead padrao, igual a antes
    assert l1["start"] == pytest.approx(l0["start"] + l0["dur"] + 0.3)
    assert len(l0["words"]) == 6 and all(len(x) == 3 for x in l0["words"])
    assert l0["words"][0][1] >= l0["start"]
    with wave.open(os.path.join(w, "aud", "l0.wav")) as f:
        assert f.getframerate() == 48000 and f.getnchannels() == 1
        assert abs(f.getnframes() / 48000 - l0["dur"]) < 1e-6
    assert not [n for n in os.listdir(os.path.join(w, "aud")) if n.endswith("_k.wav")]


@precisa_ffmpeg
def test_faixa_pt_alinha_ao_mestre(tmp_path):
    w = _work(tmp_path, {"voz": "en-US-AndrewMultilingualNeural", "voz_pt": "pt-BR-ThalitaMultilingualNeural",
                         "lines": ["One two three.", "Four five."]},
              {"lines": ["Um dois tres.", "Quatro cinco."], "align_to_master": True})
    tts.narra(w, "", KokoroFalso())
    T = tts.narra(w, "pt", KokoroFalso())
    m = json.load(open(os.path.join(w, "timing.json")))
    assert T["voz"] == "pf_dora" and T["lang"] == "pt"
    assert T["lines"][1]["start"] >= m["lines"][1]["start"]
    assert os.path.exists(os.path.join(w, "aud_pt", "l1.wav"))


def test_auto_usa_edge_primeiro(tmp_path, monkeypatch):
    """19/12 (Lucas, 13:03): prefere as vozes do edge; o Kokoro fica de reserva."""
    w = _work(tmp_path, {"voz": "pt-BR-AntonioNeural", "lines": ["Oi.", "Tchau."]})
    chamado = {}

    def edge_falso(R, AD, voz, rate, pitch, lg="pt"):
        chamado["voz"] = voz; chamado["rate"] = rate
        return [(0.5, [("Oi.", 0.0, 0.4)]), (0.6, [("Tchau.", 0.0, 0.5)])]

    monkeypatch.setattr(tts, "linhas_edge", edge_falso)
    T = tts.narra(w, "", KokoroFalso(falha=True))
    assert T["tts"] == "edge" and T["voz"] == "pt-BR-AntonioNeural" and T["tempos"] == "edge"
    assert chamado["voz"] == "pt-BR-AntonioNeural" and chamado["rate"].startswith("+")


def test_reserva_quando_kokoro_nem_carrega(tmp_path, monkeypatch):
    monkeypatch.setenv("PIPO_KOKORO_DIR", str(tmp_path / "vazio"))
    monkeypatch.setitem(sys.modules, "kokoro", None)            # pacote PyTorch ausente
    w = _work(tmp_path, {"voz": "pt-BR-AntonioNeural", "lines": ["Oi."]})
    monkeypatch.setattr(tts, "linhas_edge", lambda *a: [(0.5, [("Oi.", 0.0, 0.4)])])
    assert tts.narra(w)["tts"] == "edge"


def test_so_kokoro_nao_cai_para_edge(tmp_path, monkeypatch):
    monkeypatch.setenv("PIPO_TTS", "kokoro")
    w = _work(tmp_path, {"voz": "pt-BR-AntonioNeural", "lines": ["Oi."]})
    monkeypatch.setattr(tts, "linhas_edge", lambda *a: pytest.fail("nao podia usar o edge"))
    with pytest.raises(SystemExit):
        tts.narra(w, "", KokoroFalso(falha=True))


def test_so_edge_nao_toca_no_kokoro(tmp_path, monkeypatch):
    monkeypatch.setenv("PIPO_TTS", "edge")
    w = _work(tmp_path, {"voz": "pt-BR-AntonioNeural", "lines": ["Oi."]})
    monkeypatch.setattr(tts, "linhas_edge", lambda *a: [(0.5, [("Oi.", 0.0, 0.4)])])
    k = KokoroFalso()
    assert tts.narra(w, "", k)["tts"] == "edge" and k.chamadas == []


def test_importar_nao_roda_nada():
    assert callable(tts.narra) and not hasattr(tts, "WORK")    # antes o modulo lia sys.argv ao ser importado


def test_auto_cai_para_kokoro_quando_edge_falha(tmp_path, monkeypatch):
    w = _work(tmp_path, {"voz": "en-US-AndrewMultilingualNeural", "lines": ["Wrong."]})

    def edge_quebrado(*a, **k):
        raise SystemExit("TTS falhou")

    monkeypatch.setattr(tts, "linhas_edge", edge_quebrado)
    assert tts.narra(w, "", KokoroFalso())["tts"] == "kokoro"


def test_acelera_soma_oito_pontos():
    assert tts.acelera("+6%") == "+14%" and tts.acelera("-10%") == "-2%" and tts.acelera(None) == "+8%"
