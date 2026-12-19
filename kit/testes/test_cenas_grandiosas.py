"""19/12 (Lucas, 13:01): cenas grandiosas no começo e no meio de todo longo (AVISO)."""
from kit import guardrails


class R:
    def __init__(self): self.v = []
    def ok(self, k, m=""): self.v.append(("ok", k, m))
    def aviso(self, k, m=""): self.v.append(("aviso", k, m))
    def falha(self, k, m=""): self.v.append(("falha", k, m))


def _r(m):
    r = R(); guardrails.checa_cenas_grandiosas(r, m); return r.v[0]


def test_sem_marcacao_avisa():
    assert _r({})[0] == "aviso"


def test_comeco_e_meio_ok():
    assert _r({"cenas_grandiosas_s": [40, 290], "duracao_s": 600})[0] == "ok"


def test_so_comeco_avisa_meio():
    v = _r({"cenas_grandiosas_s": [30], "duracao_s": 600})
    assert v[0] == "aviso" and "meio" in v[2]
