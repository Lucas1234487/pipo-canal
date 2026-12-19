"""19/12 (Lucas, 12:57): a faixa de áudio em inglês vale também para os shorts nascidos em português."""
import json, os, tempfile
from kit import guardrails


def _pasta(data, extra=None):
    d = os.path.join(tempfile.mkdtemp(), data + "_C"); os.mkdir(d)
    m = {"aposta": "seguro", "melhoria_aplicada": "x", "estilo": "pipopop"}
    m.update(extra or {})
    json.dump(m, open(os.path.join(d, "meta.json"), "w"))
    return d


def _st(d):
    return [i[0] for i in guardrails.checa(d).itens if i[1] == "faixa_en"]


def test_short_pt_depois_da_volta_sem_faixa_falha():
    assert _st(_pasta("2026-12-21")) == ["FALHA"]


def test_short_pt_depois_da_volta_com_faixa_ok():
    d = _pasta("2026-12-21"); open(os.path.join(d, "faixa_en.mp3"), "wb").write(b"x")
    assert _st(d) == ["OK"]


def test_short_pt_com_motivo_aviso():
    assert _st(_pasta("2026-12-21", {"faixa_en_motivo": "edge-tts fora"})) == ["AVISO"]
