"""Longo (07/12): decupagem por capítulo (kit/decupagem.py, juiz_longo.md) e contrato_longo (kit/contrato_roteiro.py, nucleo_longo.md).
Os shorts não mudam: os testes de test_decupagem.py e test_contrato_roteiro.py cobrem isso.
Rodar: python -I kit/testes/test_longo.py   (ou python -m pytest -q kit/testes, se houver pytest)
"""
import copy, json, os, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import decupagem as dc  # noqa: E402
import contrato_roteiro as cr  # noqa: E402

CAST = [{"id": "pipo", "especie": "pipo", "escala_base": 0.244, "roupa": "amarela", "folha_poses": "folha_pipo.jpg"}]
# capítulos: 0 = cold open + mapa; 1 a 4 = conteúdo; 5 = payoff + tela final ("final": true). 480 s no total.
LIMITES = [(0, 40), (40, 150), (150, 260), (260, 370), (370, 450), (450, 480)]


def _trecho(n, k, a, b, pipo=True, final=False):
    t = {"id": f"C{n}T{k}", "inicio": a, "fim": b, "fala": "x", "enquadramento": "geral", "camera": {"tipo": "parada"},
         "lugar": "laboratório", "luz": "dia", "liga_com": "corte seco", "foco_espectador": "o planeta",
         "elementos": [{"id": "terra", "tipo": "objeto", "escala": 1.5, "plano": "fundo", "camada": 1,
                        "posicao": {"x": "centro", "y": "meio"}, "estado": "girando"}]}
    if pipo:
        t["elementos"].append({"id": "pipo", "tipo": "personagem", "escala": 0.244, "plano": "frente", "camada": 3,
                               "posicao": {"x": 0.9, "y": "baixo"}, "expressao": "curiosa", "olhar": "terra", "pose": "em pé"})
        t["pipo"] = {"onde": "na bancada", "reacao": "segura a pipoca", "arco": "começa"}
        if final:
            t["pipo"]["gesto_final"] = "empurra o quadro do próximo vídeo"
    return t


def _cap(n, a, b, final=False):
    ts, k, x = [], 1, float(a)
    while x < b - 1e-9:
        y = min(b, x + 6.0)
        ts.append(_trecho(n, k, x, y, pipo=(k % 3 == 1) or (final and y >= b), final=final and y >= b))
        k += 1; x = y
    return {"formato": "16:9", "cast": copy.deepcopy(CAST), "trechos": ts}


def _indice():
    caps = []
    for n, (a, b) in enumerate(LIMITES):
        c = {"n": n, "titulo": f"cap {n}", "inicio": float(a), "fim": float(b), "pergunta": "por quê?", "re_gancho": "mas...",
             "arquivo": f"decupagem_cap{n:02d}.json"}
        if n == len(LIMITES) - 1:
            c["final"] = True
        caps.append(c)
    return {"tipo": "oC", "genero": "what-if-long", "capitulos_ligados": True, "promessa_0_10": "a Terra para",
            "loop_grande": "alguém sobrevive?", "short_origem": None, "capitulos": caps, "cortes_candidatos": []}


def _grava(w, indice=None, mexe=None):
    ind = indice or _indice()
    json.dump(ind, open(os.path.join(w, "capitulos.json"), "w", encoding="utf-8"))
    for c in ind["capitulos"]:
        d = _cap(c["n"], c["inicio"], c["fim"], final=c.get("final", False))
        if mexe:
            mexe(c["n"], d)
        json.dump(d, open(os.path.join(w, c["arquivo"]), "w", encoding="utf-8"))
    return ind


def _roda(indice=None, mexe=None, timing=None, licencas=None):
    with tempfile.TemporaryDirectory() as w:
        _grava(w, indice, mexe)
        if timing:
            json.dump(timing, open(os.path.join(w, "timing.json"), "w", encoding="utf-8"))
        if licencas is not None:
            json.dump(licencas, open(os.path.join(w, "licencas.json"), "w", encoding="utf-8"))
        return dc.checa_pasta(w)


def test_longo_bom_passa():
    f, a, o = _roda(timing={"total": 480.0, "lines": [{"text": "x", "start": 0.2, "dur": 470.0}]})
    assert f == [], f
    assert any("capitulos.json: oC, 16:9, 4 capítulos" in x for x in o), o


def test_formato_16x9_mundo_largo_regua_igual():
    assert dc.MUNDO_W["16:9"] == round(1920 * 16 / 9, 1) and dc.MUNDO_W["9:16"] == 1080.0
    assert dc.altura_px(1.0) == 537.6                       # a régua em px não muda com o formato
    el = {"escala": 1.0, "plano": "frente", "posicao": {"x": 0.5, "y": 0.9}}
    c9, c16 = dc.caixa(el, "humano", 1.0), dc.caixa(el, "humano", 1.0, mw=dc.MUNDO_W["16:9"])
    assert abs((c9[3] - c9[1]) - (c16[3] - c16[1])) < 1e-9 and (c16[2] - c16[0]) < (c9[2] - c9[0])


def test_capitulos_descolados_e_duracao():
    ind = _indice(); ind["capitulos"][2]["inicio"] = 151.0
    f, _, _ = _roda(ind)
    assert any("não estão colados" in x for x in f), f
    ind = _indice(); ind["capitulos"] = ind["capitulos"][:1] + ind["capitulos"][3:]
    ind["capitulos"][1]["inicio"] = 40.0
    f, _, _ = _roda(ind)
    assert any("capítulos de conteúdo" in x for x in f), f
    ind = _indice()
    for c in ind["capitulos"]:
        c["inicio"] /= 2; c["fim"] /= 2
    f, _, _ = _roda(ind)
    assert any("8 a 10,5 min" in x for x in f), f            # 19/12 (Lucas): 8 a 10,5 min (antes 6 a 9)


def test_tipo_e_formato():
    ind = _indice(); ind["tipo"] = "short"
    assert any("tipo 'short'" in x for x in _roda(ind)[0])
    ind = _indice(); ind["formato"] = "9:16"
    assert any("tipo oC é 16:9" in x for x in _roda(ind)[0])


def test_ids_loop_e_gesto_final():
    def ids(n, d):
        if n == 2:
            d["trechos"][0]["id"] = "T1"
    assert any("id tem que ser C2T<k>" in x for x in _roda(mexe=ids)[0])

    def loop(n, d):
        if n == 5:
            d["trechos"][-1]["loop"] = {"volta_para": "C0T1", "como": "x"}
    assert any("longo não tem loop" in x for x in _roda(mexe=loop)[0])

    def gesto_cedo(n, d):
        if n == 1:
            d["trechos"][0]["pipo"]["gesto_final"] = "aponta"
    assert any("gesto_final só no último trecho do capítulo final" in x for x in _roda(mexe=gesto_cedo)[0])

    def sem_gesto(n, d):
        if n == 5:
            del d["trechos"][-1]["pipo"]["gesto_final"]
    assert any("sem pipo.gesto_final" in x for x in _roda(mexe=sem_gesto)[0])


def test_pipo_sem_arco_falha_e_pipo_opcional():
    def sem_arco(n, d):
        if n == 1:
            del d["trechos"][0]["pipo"]["arco"]
    assert any("sem arco" in x for x in _roda(mexe=sem_arco)[0])
    f, _, _ = _roda()           # trechos sem a Pipo (k % 3 != 1) não pedem bloco pipo
    assert f == [], f


def test_midia_pronta_exige_licenca():
    def midia(n, d):
        if n == 1:
            d["trechos"][1]["elementos"].append({"id": "foto_nasa", "tipo": "midia", "arquivo": "midia/terra.jpg", "plano": "fundo",
                                                 "camada": 0, "recorte": [0, 0, 1, 1], "movimento": {"kb_de": [1, 0.5, 0.5]}})
    assert any("falta licenca_id" in x for x in _roda(mexe=midia)[0])

    def midia_ok(n, d):
        midia(n, d)
        if n == 1:
            d["trechos"][1]["elementos"][-1]["licenca_id"] = "L1"
    assert _roda(mexe=midia_ok)[0] == []
    assert any("não está em licencas.json" in x for x in _roda(mexe=midia_ok, licencas=[{"id": "L2"}])[0])
    assert _roda(mexe=midia_ok, licencas={"itens": [{"id": "L1"}]})[0] == []


def test_formato_lista_aceita_sete_itens():
    """27/12: no formato lista cada item é um capítulo (longos/README, L-LISTA); fora dele continua 4 a 6."""
    t = 505.0 / 9
    ci = dict(_indice(), capitulos=[dict(n=n, titulo=f"item {n}", inicio=round(n * t, 3), fim=round((n + 1) * t, 3), pergunta="?") for n in range(9)])
    ci["capitulos"][-1]["final"] = True
    assert any("capítulos de conteúdo" in x for x in dc.valida_capitulos(ci)[0])
    assert not any("capítulos de conteúdo" in x for x in dc.valida_capitulos(dict(ci, lista=True))[0])


def test_cast_igual_em_todos_os_capitulos():
    def cast(n, d):
        if n == 3:
            d["cast"][0]["escala_base"] = 0.3
    assert any("mesmo cast em todos" in x for x in _roda(mexe=cast)[0])


def test_cortes_candidatos():
    ind = _indice()
    ind["cortes_candidatos"] = [{"id": "k1", "de": "C2T1", "ate": "C2T6", "revisor": "longo", "por_que": "a virada se sustenta"},
                                {"id": "k2", "de": "C3T2", "ate": "C3T8", "revisor": "short", "por_que": "gancho visual forte"}]
    f, a, _ = _roda(ind)
    assert f == [], f
    assert not any("só por" in x for x in a), a
    ind["cortes_candidatos"][1].update(revisor="longo", ate="C3T99")
    f, a, _ = _roda(ind)
    assert any("'C3T99' (ate) não existe" in x for x in f), f
    assert any("DOIS revisores" in x for x in a), a
    ind["cortes_candidatos"][1].update(de="C3T8", ate="C3T2")
    assert any("vem depois" in x for x in _roda(ind)[0])


def test_compilado_vertical_com_bloco_short():
    ind = _indice(); ind["tipo"] = "comp"; ind["genero"] = "long-quiz"

    def bloco(n, d):
        d["formato"] = "9:16"
        if n == 1:
            t = d["trechos"][0]
            d["trechos"][0] = {"id": t["id"], "inicio": t["inicio"], "fim": t["fim"], "bloco_short": "2026-12-10_C", "corte": [0.0, 6.0]}
    f, a, o = _roda(ind, mexe=bloco)
    assert f == [], f
    assert any("9:16" in x for x in o), o

    def bloco_ruim(n, d):
        bloco(n, d)
        if n == 1:
            d["trechos"][0]["corte"] = [0.0, 9.0]
    assert any("não bate com fim - inicio" in x for x in _roda(ind, mexe=bloco_ruim)[0])


def test_short_continua_igual():
    # sem capitulos.json, checa_pasta segue o caminho do short (decupagem.json)
    with tempfile.TemporaryDirectory() as w:
        f, _, _ = dc.checa_pasta(w)
        assert f and "decupagem.json" in f[0]


# ---------------------------------------------------------------- contrato_longo
BOM = {"genero": "what-if-long", "tipo": "oC", "capitulos_ligados": True, "short_origem": None,
       "promessa_0_10": "the Earth stops spinning", "loop_grande": "Could anyone survive the first day?",
       "pipo_trama": "Pipo guards a bowl of popcorn", "narrador": "en-US-ChristopherNeural",
       "proximo_longo": "What happens to your body if you never sleep?"}


def _r(**kw):
    r = {"lines": [{"text": "The Earth just stopped."}, {"text": "Next: what happens if you never sleep?"}], "contrato_longo": dict(BOM)}
    r.update(kw)
    return r


def test_contrato_longo_bom_passa():
    f, _, o = cr.checa(_r(), pilar="C")
    assert f == [], f
    assert any("gênero do longo" in x for x in o), o


def test_contrato_longo_campos_tipo_genero():
    c = dict(BOM); del c["loop_grande"]; del c["short_origem"]
    f = cr.checa(_r(contrato_longo=c))[0]
    assert any("loop_grande" in x and "short_origem" in x for x in f), f
    assert any("tipo 'x'" in x for x in cr.checa(_r(contrato_longo=dict(BOM, tipo="x")))[0])
    assert any("fora da lista de longos" in x for x in cr.checa(_r(contrato_longo=dict(BOM, genero="what-if")))[0])
    assert any("não serve ao tipo oH" in x for x in cr.checa(_r(contrato_longo=dict(BOM, tipo="oH")))[0])
    assert any("true/false" in x for x in cr.checa(_r(contrato_longo=dict(BOM, capitulos_ligados="sim")))[0])


def test_contrato_longo_narrador():
    assert any("voz infantil" in x for x in cr.checa(_r(contrato_longo=dict(BOM, narrador="en-US-AnaNeural")))[0])
    assert any("fora da lista" in x for x in cr.checa(_r(contrato_longo=dict(BOM, narrador="en-US-JennyNeural")))[0])


def test_contrato_longo_sem_loop_e_sem_pedido():
    assert any("LF3" in x for x in cr.checa(_r(loop=["a", "b"]))[0])
    r = _r(); r["lines"].insert(0, {"text": "Subscribe for part two."}); r["lines"] += [{"text": "Fim."}, {"text": "Mesmo."}]
    assert any("verbo de pedido" in x for x in cr.checa(r)[0])
    r = _r(); r["lines"][0]["quem"] = "pipo"
    assert any("Pipo NÃO fala" in x for x in cr.checa(r)[0])
    assert any("proximo_longo" in x for x in cr.checa(_r(contrato_longo=dict(BOM, proximo_longo="Subscribe and see")))[0])


def test_indice_longo_lido():
    idx = cr.ler_indice_longo()
    assert len(idx) == 22 and idx["what-if-long"] == {"oC"} and idx["long-quiz"] == {"comp", "oC"}


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")
