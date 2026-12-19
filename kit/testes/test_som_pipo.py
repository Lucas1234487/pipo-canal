"""R80 (19/12): o "tum, pim" da Pipo (Q110_inv100_x1.5, escolhido pelo Lucas às 14:32)."""
import json, os, tempfile, wave
import numpy as np
from kit import som_pipo, guardrails


def test_asset_bate_com_o_gerador():
    w = wave.open(som_pipo.ASSET)
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16)
    b = (som_pipo.gera() * 32767).astype(np.int16)
    assert w.getframerate() == som_pipo.SR_GERA and np.array_equal(a, b)


def test_short_toca_no_comeco_e_no_fundo():
    assert som_pipo.momentos({"pipo_fundo_s": [12.5]}, "9:16") == [0.0, 12.5]


def test_longo_so_quando_pedido():
    assert som_pipo.momentos({}, "16:9") == []
    assert som_pipo.momentos({"pipo_fundo_s": [40]}, "16:9") == [40.0]


def test_desligado_com_motivo():
    assert som_pipo.momentos({"sem_som_pipo": True}, "9:16") == []


class R:
    def __init__(self): self.v = []
    def ok(self, k, m=""): self.v.append(("ok", k))
    def aviso(self, k, m=""): self.v.append(("aviso", k))
    def falha(self, k, m=""): self.v.append(("falha", k))


def test_portao_avisa_sem_som():
    d = os.path.join(tempfile.mkdtemp(), "2026-12-21_C"); os.mkdir(d)
    r = R(); guardrails.checa_som_pipo(r, d); assert r.v == [("aviso", "som_pipo")]
    json.dump({"em": [0.0]}, open(os.path.join(d, "som_pipo.json"), "w"))
    r = R(); guardrails.checa_som_pipo(r, d); assert r.v == [("ok", "som_pipo")]
