"""Legenda dinâmica (07/12, pedido do Lucas: "legendas muito grandes e no meio da tela"): kit/legenda.py (tamanho, posição por
trecho, cores por vídeo), a validação no kit/decupagem.py e as checagens novas do kit/qa_check.py (rosto de gente e botões dos Shorts).
Rodar: python -I kit/testes/test_legenda.py   (ou python -m pytest -q kit/testes, se houver pytest)
Não testa o desenho (compose.py precisa de ffmpeg) nem os moldes (precisam de pycairo).
"""
import copy, json, os, re, subprocess, sys, tempfile

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, KIT)
import legenda as LEG  # noqa: E402
import decupagem as dc  # noqa: E402

DOC = os.path.join(dc.RAIZ, "docs", "sistema", "roteiro", "decupagem.md")


def _dec(*legs, cores=None):
    """Decupagem mínima com um trecho de 2 s por item de legs (None = sem a chave)."""
    ts = []
    for i, lg in enumerate(legs):
        t = {"id": f"T{i + 1}", "inicio": 2.0 * i, "fim": 2.0 * (i + 1)}
        if lg is not None:
            t["legenda"] = lg
        ts.append(t)
    d = {"trechos": ts}
    if cores is not None:
        d["legenda_cores"] = cores
    return d


def _exemplo():
    txt = open(DOC, encoding="utf-8").read()
    return json.loads(re.search(r"```json\n(.*?)\n```", txt, re.S).group(1))


# ---------------------------------------------------------------- tamanho e padrão
def test_tamanho_menor_e_contorno_proporcional():
    assert LEG.TAM == 60 and LEG.CONTORNO == 8
    assert abs(LEG.CONTORNO / LEG.TAM - 11 / 84) < 0.01


def test_padrao_e_baixo_fora_do_meio_e_dentro_da_zona_segura():
    assert LEG.Y_PADRAO == LEG.ATALHOS["baixo"] == 0.76
    y0, y1 = LEG.faixa_do_trecho(None, 3.0)
    assert y0 > LEG.MEIO[1] and y1 <= 0.81
    assert LEG.BAIXO + LEG.MEIA <= 0.80 and LEG.Y_MAX + LEG.MEIA <= 0.80 and LEG.Y_MIN - LEG.MEIA >= 0.10


def test_topo_nao_colide_com_pilula():
    assert LEG.TOPO - LEG.MEIA > LEG.PILULA_FIM
    y0, _ = LEG.faixa(LEG.TOPO)
    assert y0 > 0.155 + 92 / 1920 / 2      # caixa da pílula do compose (centro 0,155, 92 px)


# ---------------------------------------------------------------- posição por trecho
def test_y_por_trecho_e_atalhos():
    d = _dec({"y": "topo"}, "baixo", {"y": 0.30}, None)
    assert LEG.y_em(d, 0.5) == LEG.TOPO
    assert LEG.y_em(d, 2.5) == LEG.BAIXO
    assert LEG.y_em(d, 4.0) == 0.30
    assert LEG.y_em(d, 7.9) == LEG.Y_PADRAO          # trecho sem a chave = padrão
    assert LEG.y_em(d, -1.0) == LEG.TOPO              # antes do 1º trecho = o 1º
    assert LEG.y_em(d, 99.0) == LEG.Y_PADRAO          # depois do último = o último


def test_fallback_sem_decupagem_e_valor_invalido():
    assert LEG.y_em(None, 1.0) == LEG.Y_PADRAO
    assert LEG.y_em({}, 1.0) == LEG.Y_PADRAO
    assert LEG.y_em(_dec({"y": 0.95}), 1.0) == LEG.Y_PADRAO     # fora da faixa: o compose não quebra (quem reprova é o decupagem.py)
    assert LEG.y_em(_dec({"y": "meio"}), 1.0) == LEG.Y_PADRAO
    for ruim in ({"y": 0.95}, {"y": 0.05}, {"y": "meio"}, {"y": True}, {"x": 1}):
        try:
            LEG.y_valor(ruim); assert False, ruim
        except ValueError:
            pass


def test_carrega_pasta_sem_arquivo_e_com_json_quebrado():
    w = tempfile.mkdtemp(prefix="leg_")
    assert LEG.carrega(w) is None
    open(os.path.join(w, "decupagem.json"), "w").write("{quebrado")
    assert LEG.carrega(w) is None and LEG.y_em(LEG.carrega(w), 1.0) == LEG.Y_PADRAO
    json.dump(_dec({"y": "topo"}), open(os.path.join(w, "decupagem.json"), "w"))
    assert LEG.y_em(LEG.carrega(w), 1.0) == LEG.TOPO


def test_faixas_no_intervalo_protege_os_dois_trechos():
    d = _dec("topo", "baixo")
    fx = LEG.faixas_no_intervalo(d, 1.5, 2.5)
    assert fx == [LEG.faixa(LEG.TOPO), LEG.faixa(LEG.BAIXO)]
    assert LEG.faixas_no_intervalo(d, 0.2, 0.8) == [LEG.faixa(LEG.TOPO)]
    assert LEG.faixas_no_intervalo(None, 0, 5) == [LEG.faixa(LEG.Y_PADRAO)]


def test_coluna_de_botoes_desloca_o_bloco():
    assert LEG.x_centro(LEG.TOPO) == 0.5
    cx = LEG.x_centro(LEG.BAIXO)
    assert cx + LEG.LARG_MAX / 2 + LEG.CONTORNO / 1080 < LEG.BOTOES_X and cx - LEG.LARG_MAX / 2 >= 0.05


def test_cobre_e_na_faixa():
    fx = [LEG.faixa(0.76)]
    assert LEG.na_faixa(0.74, 0.75, fx) and not LEG.na_faixa(0.40, 0.60, fx)
    pipo = (0.4, 0.66, 0.6, 0.93)                  # Pipo no piso: o rosto (55% de cima) fica na faixa "baixo"
    assert LEG.cobre(pipo, fx, 0.55) > 0.25
    assert LEG.cobre((0.4, 0.40, 0.6, 0.60), fx) == 0.0


# ---------------------------------------------------------------- cores
def test_cores_padrao_e_contraste():
    c = LEG.cores(None)
    assert c == {"ativa": (255, 214, 30), "base": (255, 255, 255), "contorno": (26, 8, 36)}
    assert LEG.valida_cores(None) == [] and LEG.valida_cores(LEG.CORES_PADRAO) == []
    assert abs(LEG.contraste("#FFFFFF", "#000000") - 21.0) < 0.01
    assert abs(LEG.contraste("#777777", "#777777") - 1.0) < 1e-9


def test_cores_do_video_validas():
    bloco = {"ativa": "#7FE3FF", "base": "#FFFFFF", "contorno": "#0B1F3A"}
    assert LEG.valida_cores(bloco) == []
    assert LEG.cores({"legenda_cores": bloco})["ativa"] == (0x7F, 0xE3, 0xFF)
    assert LEG.cores({"legenda_cores": {"ativa": "#F0F"}})["ativa"] == (255, 0, 255)    # parcial: o resto é o padrão


def test_cores_invalidas_sao_recusadas():
    casos = [{"ativa": "amarelo"}, {"ativa": "#12345"}, {"contorno": 26}, {"fundo": "#000000"},
             {"ativa": "#FFE066", "base": "#FFFFFF", "contorno": "#C8C8C8"},            # contorno claro: sem contraste
             {"ativa": "#FFFFFE", "base": "#FFFFFF"},                                    # ativa = base: karaokê some
             "amarelo"]
    for bloco in casos:
        assert LEG.valida_cores(bloco), bloco
        try:
            LEG.cores({"legenda_cores": bloco}); assert False, bloco
        except ValueError:
            pass


# ---------------------------------------------------------------- validação na decupagem
def test_exemplo_do_doc_continua_passando():
    f, a, o = dc.valida(_exemplo())
    assert f == [], f


def test_decupagem_recusa_legenda_fora_da_faixa_e_cor_ruim():
    d = _exemplo()
    d["trechos"][0]["legenda"] = {"y": 0.92}
    d["legenda_cores"] = {"ativa": "#FFFFFF", "base": "#FFFFFF", "contorno": "#EEEEEE"}
    f = dc.valida(d)[0]
    assert any("legenda.y 0.92" in x for x in f), f
    assert any("legenda_cores" in x and "contraste" in x for x in f), f


def test_decupagem_avisa_meio_sem_motivo():
    d = _exemplo()
    d["trechos"][0]["legenda"] = {"y": 0.50}
    a = dc.valida(d)[1]
    assert any("meio da tela" in x for x in a), a
    d["trechos"][0]["legenda"] = {"y": 0.50, "motivo": "parede vazia atrás"}
    assert not any("meio da tela" in x for x in dc.valida(d)[1])


def _rosto_y(d, tid):
    """y do rosto do 1º personagem humano do trecho (caixa estimada pelo validador)."""
    t = next(t for t in d["trechos"] if t["id"] == tid)
    cast = {c["id"]: c for c in d["cast"]}
    for el in t["elementos"]:
        if el.get("tipo") == "personagem" and el["id"] != "pipo":
            cb = dc.caixa(el, dc._especie(el, cast), dc._zoom(t))
            if cb:
                return cb[1] + (cb[3] - cb[1]) * dc.FACE_TOPO["humano"] / 2, el["id"]
    return None, None


def test_decupagem_falha_legenda_declarada_sobre_o_rosto():
    d = _exemplo()
    tid = d["trechos"][0]["id"]
    y, quem = _rosto_y(d, tid)
    assert y is not None
    d["trechos"][0]["legenda"] = {"y": round(min(max(y, LEG.Y_MIN), LEG.Y_MAX), 3), "motivo": "teste"}
    f = dc.valida(d)[0]
    assert any("rosto de" in x and quem in x for x in f), f


def test_decupagem_sem_chave_sobre_o_rosto_so_avisa():
    """Vídeos antigos da fila (sem 'legenda'): o padrão sobre um rosto não trava, só avisa."""
    d = _exemplo()
    t = d["trechos"][0]
    t.pop("legenda", None)
    for el in t["elementos"]:          # leva quem tem rosto para a faixa do padrão
        if el.get("tipo") == "personagem" and el["id"] != "pipo":
            el["posicao"] = {"x": "centro", "y": 0.90}
    f, a, _ = dc.valida(d)
    assert not any("rosto de" in x for x in f), f
    assert any("rosto de" in x and "declare" in x for x in a), a


def test_decupagem_avisa_legenda_no_texto_de_tela():
    d = _exemplo()
    d["trechos"][0]["texto_tela"] = [{"texto": "OI", "em": 0.0, "posicao": {"x": "centro", "y": 0.23}}]
    d["trechos"][0]["legenda"] = "topo"
    a = dc.valida(d)[1]
    assert any("texto de tela" in x for x in a), a


# ---------------------------------------------------------------- QA (caixa REAL gravada pelo compose)
def _qa_fake(boxes, cap):
    d = tempfile.mkdtemp(prefix="qa_")
    json.dump({"motor": "kit2d", "issues": [], "boxes": boxes}, open(os.path.join(d, "qa_scene.json"), "w"))
    json.dump({str(k): {"legenda": cap, "pilulas": []} for k in boxes}, open(os.path.join(d, "layout_pt.json"), "w"))
    subprocess.run([sys.executable, os.path.join(KIT, "qa_check.py"), d, "pt"], capture_output=True, text=True)
    return open(os.path.join(d, "qa_report_pt.md"), encoding="utf-8", errors="replace").read()


def test_qa_legenda_no_rosto_de_gente_reprova():
    rep = _qa_fake({str(i): {"rosto_mae": [0.40, 0.20, 0.60, 0.30]} for i in range(5)}, [0.10, 0.20, 0.90, 0.26])
    assert "rosto de uma pessoa" in rep and "REPROVADO" in rep


def test_qa_legenda_na_coluna_de_botoes_reprova():
    rep = _qa_fake({str(i): {} for i in range(5)}, [0.10, 0.73, 0.93, 0.79])
    assert "coluna de botões" in rep


def test_qa_legenda_baixo_deslocada_passa():
    cx = LEG.x_centro(LEG.BAIXO)
    rep = _qa_fake({str(i): {"rosto_mae": [0.40, 0.20, 0.60, 0.30]} for i in range(5)},
                   [cx - 0.35, LEG.BAIXO - LEG.MEIA, cx + 0.35, LEG.BAIXO + LEG.MEIA])
    assert "rosto de uma pessoa" not in rep and "coluna de botões" not in rep and "zona segura" not in rep


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")
