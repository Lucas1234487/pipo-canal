"""Decupagem do vídeo (06/12, pedido do Lucas): kit/decupagem.py, o exemplo de docs/sistema/roteiro/decupagem.md e a chamada pelo kit/gancho.py.
Rodar: python -I kit/testes/test_decupagem.py   (ou python -m pytest -q kit/testes, se houver pytest)
"""
import copy, json, os, re, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import decupagem as dc  # noqa: E402
import gancho  # noqa: E402

DOC = os.path.join(dc.RAIZ, "docs", "sistema", "roteiro", "decupagem.md")


def _exemplo():
    txt = open(DOC, encoding="utf-8").read()
    return json.loads(re.search(r"```json\n(.*?)\n```", txt, re.S).group(1))


def _falhas(d, pasta=None):
    return dc.valida(d, pasta)[0]


def _el(d, tid, eid):
    t = next(t for t in d["trechos"] if t["id"] == tid)
    return next(e for e in t["elementos"] if e["id"] == eid)


def test_exemplo_do_doc_passa():
    f, a, o = dc.valida(_exemplo())
    assert f == [], f
    assert o


def test_regua_bate_com_a_tabela_de_alturas():
    assert abs(dc.REGUA_PX - 537.6) < 0.01                           # moça do gen_cenas: 672 * 0,80
    assert dc.altura_px(1.0) == 537.6
    assert abs(dc.altura_px(0.244) - 131) < 1                        # Pipo = 131 px na tabela
    assert dc.escala_motor(1.0) == 0.8 and abs(dc.escala_motor(0.244, especie="pipo") - 0.20) < 0.005
    assert dc.altura_px(1.0, "fundo") == 268.8 and dc.altura_px(1.0, "frente", 1.3) == 698.9
    t = dc.tabela_alturas()
    for k, v in dc.ALTURAS_PX.items():                               # a cópia bate com o arquivo (ou é ele, se faltar)
        assert abs(t[k] - v) < 0.6, (k, t[k], v)
    r = dc.regua_da_tabela()
    assert r["moca"] == 1.0 and r["pipo"] == 0.244 and r["mesa"] == 0.456


def test_tabela_lida_de_gen_cenas_sem_executar():
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "gen_cenas.py")
        open(p, "w", encoding="utf-8").write("import os\nos.remove('nada')\nESC_A, ESC_B = 0.80, 0.60\nESC_PIPO = 0.2\n"
                                             "ALT = dict(a=672 * ESC_A, b=672 * ESC_B, pipo=round(0.34 * 1920 * ESC_PIPO), porta=410)\n")
        t = dc.tabela_alturas(p)
        assert t == {"a": 537.6, "b": 403.2, "pipo": 131.0, "porta": 410.0}, t


def test_sem_campo_obrigatorio_falha():
    d = _exemplo(); del d["trechos"][1]["foco_espectador"]; del _el(d, "T1", "mae")["olhar"]
    del _el(d, "T2", "caminhao")["estado"]
    f = _falhas(d)
    assert any("T2: falta foco_espectador" in x for x in f), f
    assert any("'mae': falta olhar" in x for x in f), f
    assert any("objeto 'caminhao': falta estado" in x for x in f), f


def test_buraco_e_sobreposicao_falham():
    d = _exemplo(); d["trechos"][1]["inicio"] = 3.5
    assert any("buraco de 0.30 s" in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][1]["inicio"] = 3.0
    assert any("sobreposição" in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][0]["inicio"] = 0.5
    assert any("buraco no começo" in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][-1]["fim"] = 8.0
    assert any("vídeo tem 9.00 s" in x for x in _falhas(d))


def test_cobertura_pelo_timing_e_fala_ancora():
    with tempfile.TemporaryDirectory() as w:
        tm = {"total": 9.0, "lines": [{"text": "Sua mãe não pergunta se você comeu. Ela fiscaliza.", "start": 0.15, "dur": 6.0},
                                      {"text": "Viu o prato no canto? E é por isso que", "start": 6.4, "dur": 2.5}]}
        json.dump(tm, open(os.path.join(w, "timing.json"), "w", encoding="utf-8"))
        f, a, _ = dc.valida(_exemplo(), w)
        assert f == [], f
        assert not any("fala âncora" in x for x in a), a
        d = _exemplo(); d["trechos"][2]["fala"] = "frase que não existe"
        assert any("fala âncora" in x for x in dc.valida(d, w)[1])
        tm["total"] = 12.0; tm["lines"][1]["dur"] = 5.0
        json.dump(tm, open(os.path.join(w, "timing.json"), "w", encoding="utf-8"))
        f = _falhas(_exemplo(), w)
        assert any("a fala vai até 11.40 s" in x for x in f) and any("vídeo tem 12.00 s" in x for x in f), f


def test_escala_fora_da_faixa_falha():
    d = _exemplo(); _el(d, "T2", "caminhao")["escala"] = 5.0
    assert any("'caminhao': escala 5.0 fora da faixa" in x for x in _falhas(d))
    d = _exemplo(); d["cast"][2]["escala_base"] = 0.6
    for t in d["trechos"]:
        _el(d, t["id"], "pipo")["escala"] = 0.6
    assert any("'pipo': escala 0.6 fora da faixa 0.18-0.35" in x for x in _falhas(d))
    d = _exemplo(); d["cast"][1]["escala_base"] = 1.0; _el(d, "T1", "tiago")["escala"] = 1.0; _el(d, "T2", "tiago")["escala"] = 1.0
    assert any("para personagem crianca" in x for x in _falhas(d))


def test_mae_menor_que_o_tiago_falha():
    """O caso de 06/12: a mesma pessoa mudando de escala e o adulto saindo menor que a criança."""
    d = _exemplo(); _el(d, "T2", "mae")["escala"] = 0.6
    f = _falhas(d)
    assert any("difere da escala_base" in x for x in f), f
    d = _exemplo(); _el(d, "T2", "mae")["plano"] = "fundo"
    assert any("adulto 'mae'" in x and "menor que a criança 'tiago'" in x for x in _falhas(d))


def test_pipo_no_peito_de_personagem_falha():
    d = _exemplo(); _el(d, "T1", "pipo")["posicao"] = {"x": 0.62, "y": 0.70}    # no peito da mãe
    assert any("Pipo fica sobre o corpo de 'mae'" in x for x in _falhas(d))
    d = _exemplo(); _el(d, "T1", "pipo")["movimento"] = {"de": {"x": 0.88, "y": 0.9}, "para": {"x": 0.3, "y": 0.75},
                                                        "velocidade": "rapida", "easing": "salto"}
    assert any("Pipo fica sobre o corpo de 'tiago'" in x for x in _falhas(d))   # termina o pulo no Tiago
    d = _exemplo(); _el(d, "T1", "pipo")["posicao"] = {"x": "dir", "y": "baixo"}
    assert not any("Pipo" in x for x in _falhas(d))


def test_caixa_estimada():
    cx = dc.caixa({"escala": 1.0, "plano": "frente", "posicao": {"x": 0.5, "y": 1.0}}, "humano", 1.0)
    assert abs((cx[3] - cx[1]) * dc.H - 537.6) < 0.01 and abs((cx[2] - cx[0]) * dc.W - 160) < 0.5


def test_cast_sem_folha_de_poses_falha():
    d = _exemplo(); d["cast"][1]["folha_poses"] = ""
    assert any("'tiago' sem folha_poses" in x for x in _falhas(d))
    d = _exemplo(); d["cast"] = [c for c in d["cast"] if c["id"] != "tiago"]
    f = _falhas(d)
    assert any("'tiago' fora do cast" in x for x in f) and not any("sem folha_poses" in x for x in f), f
    d = _exemplo(); d["cast"] = [c for c in d["cast"] if c["id"] != "pipo"]
    assert any("Pipo (id 'pipo') não está no cast" in x for x in _falhas(d))


def test_ultimo_trecho_gesto_e_loop():
    d = _exemplo(); del d["trechos"][-1]["pipo"]["gesto_final"]
    assert any("sem pipo.gesto_final" in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][-1]["loop"]["volta_para"] = "T2"
    assert any("tem que emendar no 1º trecho ('T1')" in x for x in _falhas(d))
    d = _exemplo(); del d["trechos"][-1]["loop"]
    assert any('sem "loop"' in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][-1]["elementos"] = [e for e in d["trechos"][-1]["elementos"] if e["id"] != "pipo"]
    assert any("a Pipo não está nos elementos" in x for x in _falhas(d))


def test_assinatura_da_pipo_f6():
    assert _falhas(_exemplo()) == []
    d = _exemplo(); d["trechos"][-1]["pipo"]["gesto_final"] = "aponta o prato"
    assert any("assinatura F6" in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][-1]["sfx"] = []
    assert any("sem o som `estouro`" in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][-1]["sfx"] = [{"som": "estouro", "em": 3.0}]
    assert any("último ~1,5 s" in x for x in _falhas(d))


def test_lugar_da_biblioteca_e_lugar_novo():
    assert _falhas(_exemplo()) == []
    d = _exemplo(); d["trechos"][0]["lugar"] = "castelo_x"
    assert any("não está em docs/sistema/BIBLIOTECA.md" in x for x in _falhas(d))
    d["trechos"][0]["lugar_novo_motivo"] = "a história se passa num castelo"
    assert not any("BIBLIOTECA" in x for x in _falhas(d))
    d["trechos"][1]["lugar"] = "vulcao_y"; d["trechos"][1]["lugar_novo_motivo"] = "outro"
    assert any("2 lugares novos no mesmo vídeo" in x for x in _falhas(d))


def test_so_um_lugar_novo_por_semana():
    raiz = tempfile.mkdtemp()
    def grava(nome, lugar):
        d = _exemplo(); d["trechos"][0]["lugar"] = lugar; d["trechos"][0]["lugar_novo_motivo"] = "novo"
        os.makedirs(os.path.join(raiz, nome)); json.dump(d, open(os.path.join(raiz, nome, "decupagem.json"), "w"))
        return d
    grava("2026-12-10_M", "castelo_x")
    d = grava("2026-12-12_C", "vulcao_y")
    f = _falhas(d, os.path.join(raiz, "2026-12-12_C"))
    assert any("já houve lugar novo na semana em 2026-12-10_M" in x for x in f), f
    d2 = grava("2026-12-25_H", "vulcao_y")                       # 15 dias depois: outra semana
    assert not any("na semana" in x for x in _falhas(d2, os.path.join(raiz, "2026-12-25_H")))


def test_centro_livre_sem_barras_laterais():
    assert _falhas(_exemplo()) == []
    def com(el):
        d = _exemplo(); d["trechos"][0]["elementos"].append(el); return _falhas(d)
    base = {"tipo": "objeto", "escala": 1.0, "plano": "frente", "camada": 9}
    assert any("vinheta" in x for x in com(dict(base, id="vinheta_escura", posicao={"x": 0.5, "y": 0.5})))
    assert any("barra" in x for x in com(dict(base, id="barra_lateral", posicao={"x": "esq", "y": 0.5})))
    assert any("cortina" in x for x in com(dict(base, id="x", estado="cortina nas bordas", posicao={"x": 0.5, "y": 0.5})))
    assert not any("bordas" in x for x in com(dict(base, id="barra_de_progresso", posicao={"x": 0.9, "y": 0.5})))
    assert not any("bordas" in x for x in com(dict(base, id="barra_balcao", posicao={"x": 0.5, "y": 0.5})))


def test_camera_e_enquadramento():
    d = _exemplo(); d["trechos"][1]["camera"] = {"tipo": "pan"}
    assert any("câmera 'pan' sem de/para" in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][0]["enquadramento"] = "plano americano"
    assert any("enquadramento" in x for x in _falhas(d))
    d = _exemplo(); d["trechos"][0]["enquadramento"] = "médio"
    assert _falhas(d) == []


def test_camada_repetida_so_avisa():
    d = _exemplo(); _el(d, "T1", "tiago")["camada"] = 3
    f, a, _ = dc.valida(d)
    assert f == [] and any("camada 3 repetida" in x for x in a), (f, a)


def test_cli_exit_code():
    import subprocess
    with tempfile.TemporaryDirectory() as w:
        json.dump(_exemplo(), open(os.path.join(w, "decupagem.json"), "w", encoding="utf-8"))
        py = [sys.executable, "-I", os.path.join(dc.AQUI, "decupagem.py"), w]
        assert subprocess.run(py, capture_output=True).returncode == 0
        d = _exemplo(); del d["cast"]
        json.dump(d, open(os.path.join(w, "decupagem.json"), "w", encoding="utf-8"))
        assert subprocess.run(py, capture_output=True).returncode == 1


def test_gancho_chama_a_decupagem():
    r = {"lines": [{"text": "Sua mãe não pergunta se você comeu."}, {"text": "Viu o prato no canto? E é por isso que"}],
         "loop": ["E é por isso que", "Sua mãe não pergunta se você comeu."],
         "contrato": {"genero": "relatable-pov", "modificador": None, "pra_quem_manda": "a mãe que pergunta se você já comeu",
                      "pedido_pipo": "Pipo aponta o prato: 'Viu o prato no canto?'", "detalhe_rever": "o prato enche sozinho no fundo"}}
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, "2026-12-07_M"); os.makedirs(w)
        json.dump(r, open(os.path.join(w, "roteiro.json"), "w", encoding="utf-8"))
        json.dump({"pilar": "M"}, open(os.path.join(w, "meta.json"), "w", encoding="utf-8"))
        f, a, _ = gancho.checa(w)
        assert any("sem decupagem.json" in x for x in a) and not any("decupagem" in x for x in f), (f, a)
        ruim = _exemplo(); _el(ruim, "T1", "pipo")["posicao"] = {"x": 0.62, "y": 0.70}
        json.dump(ruim, open(os.path.join(w, "decupagem.json"), "w", encoding="utf-8"))
        f, _, _ = gancho.checa(w)
        assert any(x.startswith("decupagem:") and "Pipo fica sobre" in x for x in f), f
        json.dump(_exemplo(), open(os.path.join(w, "decupagem.json"), "w", encoding="utf-8"))
        f, a, o = gancho.checa(w)
        assert not any("decupagem" in x for x in f) and not any("sem decupagem" in x for x in a), (f, a)
        assert any("folha_poses 'folha_modelos.jpg' ainda não existe" in x for x in a), a     # folha ainda não gerada: só aviso
        assert any("decupagem:" in x for x in o), o


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")
