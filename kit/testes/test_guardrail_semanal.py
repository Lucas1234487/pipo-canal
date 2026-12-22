"""Testes do guardrail SEMANAL (kit/guardrail.py) e do registro de mudanças (kit/mudanca.py), 19/12/2026.
Especificação: ecossistema/44_guardrail_semanal.md, seção 6.4. Tudo com dados sintéticos em pasta temporária e --agora fixo.
Rodar: python3 -m pytest -q kit/testes/test_guardrail_semanal.py
"""
import json, os, sys
from datetime import date, datetime, timedelta

import pytest

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, KIT)
import guardrail as G  # noqa: E402
import mudanca as M  # noqa: E402

LONGE = "2030-01-05"   # início do formato novo no futuro: as regras de calendário não valem (isola o teste)


class Raiz:
    """Repositório sintético: dados/*.jsonl, fila/<video>/meta.json e docs/diretor/semanal/."""

    def __init__(s, base):
        s.p = str(base)
        for d in ("dados", "fila", os.path.join("docs", "diretor", "semanal")):
            os.makedirs(os.path.join(s.p, d), exist_ok=True)

    def _add(s, nome, linha):
        with open(os.path.join(s.p, "dados", nome), "a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")

    def post(s, video, rede, iso):
        s._add("posts.jsonl", {"video": video, "rede": rede, "id": video + rede, "publicado": iso, "caminho": "teste"})

    def metrica(s, video, rede, janela, m):
        s._add("metricas.jsonl", {"video": video, "rede": rede, "janela": janela, "metricas": m})

    def video(s, linha):
        s._add("videos.jsonl", linha)

    def corte(s, linha):
        s._add("cortes.jsonl", linha)

    def meta(s, video, m):
        os.makedirs(os.path.join(s.p, "fila", video), exist_ok=True)
        json.dump(m, open(os.path.join(s.p, "fila", video, "meta.json"), "w", encoding="utf-8"))

    def roda(s, semana, agora, inicio=LONGE, *extra):
        return G.main(["--semana", semana, "--agora", agora, "--raiz", s.p, "--inicio-formato", inicio, *extra])

    def hist(s):
        return [json.loads(l) for l in open(os.path.join(s.p, "dados", "guardrail_historico.jsonl"), encoding="utf-8")]


@pytest.fixture
def R(tmp_path):
    return Raiz(tmp_path)


def registra(R, agora, **kw):
    campos = dict(tipo="roteiro", o_que="cortes abrem na ação", por_que="S1 caiu 4 pontos, ver docs/diretor/semanal/2026-W51.md",
                  hipotese="abrir na ação sobe o stayed", alvo="S1", rede="youtube", criterio="stayed mediano >= base + 3, n >= 8",
                  reverter="stayed < base - 3", alcance="cortes da semana", controle="antes_depois",
                  data_leitura=(datetime.fromisoformat(agora).date() + timedelta(days=14)).isoformat())
    campos.update(kw)
    return M.registrar(R.p, campos, agora=agora)


# 1 ------------------------------------------------------------------------------------------------------------
def test_semana_sem_mudanca_reprova_e_sai_2(R):
    cod = R.roda("2027-W10", "2027-03-14T21:47")
    assert cod == 2
    h = R.hist()[-1]
    assert h["processo"] == "REPROVADO" and h["nivel"] == 3
    assert os.path.exists(os.path.join(R.p, "dados", "trava_semanal.json"))
    assert os.path.exists(os.path.join(R.p, "docs", "diretor", "semanal", "2027-W10.md"))


# 2 ------------------------------------------------------------------------------------------------------------
def test_criterio_editado_depois_quebra_o_hash(R):
    registra(R, "2027-03-10T10:00")
    arq = os.path.join(R.p, "dados", "mudancas.jsonl")
    L = [json.loads(l) for l in open(arq, encoding="utf-8")]
    assert M.integra(L[0])
    L[0]["criterio"] = "stayed mediano >= base + 1"
    open(arq, "w", encoding="utf-8").write("".join(json.dumps(l, ensure_ascii=False) + "\n" for l in L))
    assert not M.integra(M.carregar(R.p)[0])
    p = G.processo(M.carregar(R.p), "2027-W10", datetime(2027, 3, 14, 21, 47))
    assert p["veredito"] == "REPROVADO" and p["hash_quebrado"]
    with pytest.raises(ValueError):
        M.ler(R.p, L[0]["id"], "manteve", "S1 subiu 4 pontos", agora="2027-03-24T10:00")


# 3 ------------------------------------------------------------------------------------------------------------
def test_por_que_sem_numero_ou_sem_caminho_recusa(R):
    with pytest.raises(ValueError, match="número"):
        registra(R, "2027-03-10T10:00", por_que="achei que ficaria melhor, ver docs/diretor/semanal/x.md")
    with pytest.raises(ValueError, match="caminho"):
        registra(R, "2027-03-10T10:00", por_que="S1 caiu 4 pontos na semana")
    with pytest.raises(ValueError):
        registra(R, "2027-03-10T10:00", criterio="stayed melhor")         # critério sem número
    with pytest.raises(ValueError):
        registra(R, "2027-03-10T10:00", data_leitura="2027-04-10")         # leitura a mais de 21 dias
    assert M.carregar(R.p) == []


def test_teto_de_3_mudancas_e_prazo_ate_segunda_10h17(R):
    registra(R, "2027-03-02T10:00", alvo="S1", hipotese="h1")
    registra(R, "2027-03-03T10:00", alvo="S2", hipotese="h2")
    l = registra(R, "2027-03-08T09:00", alvo="S3", hipotese="h3")       # segunda antes de 10:17: conta para a semana anterior
    assert l["semana"] == "2027-W09"
    with pytest.raises(ValueError, match="teto"):
        registra(R, "2027-03-08T09:30", alvo="S4", hipotese="h4")
    l2 = registra(R, "2027-03-08T11:00", alvo="S4", hipotese="h5")
    assert l2["semana"] == "2027-W10"


def test_inconclusiva_duas_vezes_fecha_sem_efeito_e_vencida_trava_o_sinal(R):
    a = registra(R, "2027-03-16T10:00", alvo="S2", hipotese="Gancho com pergunta sobe a retenção", data_leitura="2027-03-30")
    with pytest.raises(ValueError, match="vencida"):
        registra(R, "2027-04-02T10:00", alvo="S2", hipotese="outra")      # S2 tem leitura vencida: ler antes de mexer de novo
    M.ler(R.p, a["id"], "inconclusivo", "n = 5, abaixo do mínimo de 8", agora="2027-04-02T10:00")
    b = registra(R, "2027-04-02T10:00", alvo="S2", hipotese="gancho com pergunta sobe a retenção ", data_leitura="2027-04-14")
    out = M.ler(R.p, b["id"], "inconclusivo", "n = 6, abaixo do mínimo de 8", agora="2027-04-14T10:00")
    assert out["status"] == "sem_efeito"
    with pytest.raises(ValueError, match="sem efeito"):
        registra(R, "2027-04-15T10:00", alvo="S2", hipotese="Gancho com pergunta sobe a retenção", data_leitura="2027-04-29")
    assert [l["status"] for l in M.carregar(R.p)] == ["inconclusiva", "sem_efeito"]


# 4 ------------------------------------------------------------------------------------------------------------
def test_leitura_vencida_4_dias_N2_e_8_dias_N3(R):
    registra(R, "2027-03-01T10:00", data_leitura="2027-03-10", alvo="S3", hipotese="pedir para salvar sobe S3")
    registra(R, "2027-03-08T11:00", alvo="S1", hipotese="h nova")           # P2 cumprido na semana W10
    assert R.roda("2027-W10", "2027-03-14T21:47") == 1                       # 4 dias vencida: N2 (plano)
    h = R.hist()[-1]
    assert h["nivel"] == 2 and any("vencida" in m for m in h["motivos_nivel"])
    assert h["processo"] == "APROVADO"
    R2 = Raiz(os.path.join(R.p, "outro"))
    registra(R2, "2027-03-01T10:00", data_leitura="2027-03-06", alvo="S3", hipotese="pedir para salvar sobe S3")
    registra(R2, "2027-03-08T11:00", alvo="S1", hipotese="h nova")
    assert R2.roda("2027-W10", "2027-03-14T21:47") == 2                      # 8 dias vencida: N3 (trava)
    assert R2.hist()[-1]["processo"] == "REPROVADO"


# 5, 6, 7 ------------------------------------------------------------------------------------------------------
def test_coorte_com_5_videos_e_sem_dado_nunca_piorou():
    v, _ = G.veredito("S1", [10, 11, 12, 9, 10], [60 + k % 5 for k in range(20)])
    assert v == "SEM_DADO"


def test_bootstrap_deterministico():
    a = [50 + (k * 7) % 13 for k in range(12)]
    b = [48 + (k * 5) % 11 for k in range(30)]
    assert G.veredito("S1", a, b) == G.veredito("S1", a, b)
    assert G.bootstrap_mediana(a, b) == G.bootstrap_mediana(a, b)
    v, (d, lo, hi) = G.veredito("S1", [70 + k % 3 for k in range(10)], [50 + k % 3 for k in range(20)])
    assert v == "MELHOROU" and lo > 0 and d >= 3


def test_poisson_com_zero_evento_e_sem_dado():
    assert G.veredito("S3", (0, 1000), (30, 5000))[0] == "SEM_DADO"
    assert G.veredito("S3", (5, 0), (30, 5000))[0] == "SEM_DADO"
    assert G.veredito("S4", (3, 1000), (4, 5000))[0] == "SEM_DADO"            # 7 eventos < 10
    assert G.veredito("S3", (100, 10000), (20, 10000))[0] == "MELHOROU"


# 8 ------------------------------------------------------------------------------------------------------------
def test_janela_parcial_ignorada(R):
    R.metrica("2027-03-02_K1", "instagram", "parcial_18h", {"views": 1000, "alcance": 900, "compartilhamentos": 50, "salvamentos": 50, "pulou_3s_pct": 10})
    ctx = G.carregar(R.p)
    assert G.valores(ctx, ["2027-03-02_K1"], "S1", "instagram") == []
    assert G.valores(ctx, ["2027-03-02_K1"], "S3", "instagram") == (0, 0)
    R.metrica("2027-03-02_K1", "instagram", "7d", {"views": 1000, "alcance": 900, "compartilhamentos": 5, "salvamentos": 4, "pulou_3s_pct": 40})
    ctx = G.carregar(R.p)
    assert G.valores(ctx, ["2027-03-02_K1"], "S1", "instagram") == [60.0]
    assert G.valores(ctx, ["2027-03-02_K1"], "S3", "instagram") == (9, 900)


# 9 ------------------------------------------------------------------------------------------------------------
def _semana_completa(R, dias_longo=(2, 4, 5, 6), cortes_por_dia=2, pular_dia=None):
    """Semana 2027-W10 (08 a 14/03/2027) no formato novo, com longos, cortes nas 3 redes e extras."""
    seg = date(2027, 3, 8)
    estilos = {2: "dark", 4: "animacao", 5: "3d", 6: "curta", 3: "dark"}
    for d in dias_longo:
        nome = (seg + timedelta(days=d)).isoformat() + "_L"
        R.post(nome, "youtube", (seg + timedelta(days=d)).isoformat() + "T09:00:00-03:00")
        R.meta(nome, {"formato": "longo", "estilo_longo": estilos[d], "rotatividade": "normal"})
    k = 0
    for d in range(7):
        dia = (seg + timedelta(days=d)).isoformat()
        if d in (0, 1, 3):
            R.meta(dia + "_X", {"origem": "extra", "loop": True})
            for rede in G.REDES:
                R.post(dia + "_X", rede, dia + "T18:00:00-03:00")
        if d == pular_dia:
            continue
        for _ in range(cortes_por_dia):
            k += 1
            for rede in G.REDES:
                R.post("%s_K%d" % (dia, k), rede, dia + "T12:00:00-03:00")


def _item(itens, regra):
    return [i for i in itens if i[1] == regra]


def test_R18_longo_na_quinta_falha(R):
    _semana_completa(R, dias_longo=(2, 3, 5, 6))
    ctx = G.carregar(R.p)
    itens = G.regras(ctx, "2027-W10", datetime(2027, 3, 14, 21, 47), date(2027, 1, 4))
    r18 = _item(itens, "R18")
    assert r18 and r18[0][0] == "FALHA" and "qui" in r18[0][2]


def test_R18_completo_passa_e_R26_dia_sem_2_cortes_falha(R):
    _semana_completa(R, cortes_por_dia=2, pular_dia=1)
    ctx = G.carregar(R.p)
    itens = G.regras(ctx, "2027-W10", datetime(2027, 3, 14, 21, 47), date(2027, 1, 4))
    assert _item(itens, "R18")[0][0] == "OK"
    assert _item(itens, "R19-R21")[0][0] == "OK"
    r26 = [i for i in _item(itens, "R26") if i[0] == "FALHA"]
    assert r26 and all("2027-03-09" in i[2] for i in r26)
    assert _item(itens, "R33")[0][0] == "OK"


# 10 -----------------------------------------------------------------------------------------------------------
def test_R27_corte_de_alta_no_4o_dia_falha_e_normal_no_6o_passa(R):
    R.post("2027-03-10_L", "youtube", "2027-03-10T09:00:00-03:00")
    R.meta("2027-03-10_L", {"formato": "longo", "rotatividade": "alta"})
    R.corte({"corte": "2027-03-14_K1", "longo": "2027-03-10_L", "status": "publicado"})
    R.post("2027-03-14_K1", "youtube", "2027-03-14T12:00:00-03:00")       # 4º dia depois do longo
    R.post("2027-03-06_L", "youtube", "2027-03-06T09:00:00-03:00")
    R.meta("2027-03-06_L", {"formato": "longo", "rotatividade": "normal"})
    R.meta("2027-03-12_K2", {"origem": "corte", "longo_pai": "2027-03-06_L"})
    R.post("2027-03-12_K2", "instagram", "2027-03-12T12:00:00-03:00")     # 6º dia: dentro do prazo normal (22/12: até +6)
    ctx = G.carregar(R.p)
    itens = G.regras(ctx, "2027-W10", datetime(2027, 3, 14, 21, 47), date(2027, 1, 4))
    r27 = {i[2].split()[0]: i[0] for i in _item(itens, "R27-R28")}
    assert r27["2027-03-10_L"] == "FALHA"
    assert r27["2027-03-06_L"] == "OK"


def test_R27_corte_normal_no_7o_dia_falha(R):
    """22/12: o prazo normal é +6 (igual ao kit/cortes.py PRAZO); o 7º dia já é atraso."""
    assert G.PRAZO_CORTE == {"alta": 3, "normal": 6}
    R.post("2027-03-06_L", "youtube", "2027-03-06T09:00:00-03:00")
    R.meta("2027-03-06_L", {"formato": "longo", "rotatividade": "normal"})
    R.meta("2027-03-13_K2", {"origem": "corte", "longo_pai": "2027-03-06_L"})
    R.post("2027-03-13_K2", "instagram", "2027-03-13T12:00:00-03:00")     # 7º dia
    ctx = G.carregar(R.p)
    itens = G.regras(ctx, "2027-W10", datetime(2027, 3, 14, 21, 47), date(2027, 1, 4))
    r27 = {i[2].split()[0]: i[0] for i in _item(itens, "R27-R28")}
    assert r27["2027-03-06_L"] == "FALHA"


# 11 -----------------------------------------------------------------------------------------------------------
def _h(semana, **kw):
    base = {"semana": semana, "processo": "APROVADO", "resultado": "IGUAL", "nivel": 0, "vereditos": {}, "falhas_duras": [],
            "guarda_piorou": False, "p4_aviso": False, "formacao": False, "trava": False}
    base.update(kw)
    return base


def test_escada_2_semanas_igual_no_alvo_da_N2():
    atual = _h("2027-W10", vereditos={"youtube": {"S1": "IGUAL"}}, alvos=[["S1", "youtube"]])
    hist = [_h("2027-W09", vereditos={"youtube": {"S1": "IGUAL"}})]
    n, mot = G.nivel(hist, atual)
    assert n == 2 and any("S1" in m for m in mot)
    n, _ = G.nivel([_h("2027-W08", vereditos={"youtube": {"S1": "IGUAL"}})], atual)   # semana pulada: não é seguida
    assert n == 0


def test_escada_3_semanas_piorou_no_guarda_da_N4():
    pior = {"instagram": {"S3": "PIOROU"}}
    atual = _h("2027-W10", resultado="IGUAL", vereditos=pior, guarda_piorou=True)
    hist = [_h("2027-W08", vereditos=pior, guarda_piorou=True), _h("2027-W09", vereditos=pior, guarda_piorou=True)]
    n, mot = G.nivel(hist, atual)
    assert n == 4 and any("guarda" in m for m in mot)
    # 4 semanas sem MELHOROU também chama o Lucas; base em formação não conta
    hist4 = [_h("2027-W07"), _h("2027-W08"), _h("2027-W09")]
    assert G.nivel(hist4, _h("2027-W10"))[0] == 4
    hist4[0]["resultado"] = "BASE EM FORMACAO"
    assert G.nivel(hist4, _h("2027-W10"))[0] < 4


# 12 -----------------------------------------------------------------------------------------------------------
def test_trava_segura_novidade_e_deixa_passar_o_corte_comum(R):
    assert G.checa_trava({"novidade": "série nova"}, R.p) == (False, "")
    json.dump({"semana": "2027-W10", "motivo": "semana sem mudança registrada"}, open(os.path.join(R.p, "dados", "trava_semanal.json"), "w"))
    trava, motivo = G.checa_trava({"novidade": "série nova"}, R.p)
    assert trava and "sem mudança" in motivo
    assert G.checa_trava({"origem": "corte", "longo_pai": "2027-03-10_L"}, R.p) == (False, "")
    assert G.checa_trava({"formato": "longo", "estilo_longo": "dark"}, R.p) == (False, "")
    assert G.checa_trava({"origem": "corte", "novidade": "abertura nova"}, R.p) == (False, "")   # a grade diária nunca para


# 13 -----------------------------------------------------------------------------------------------------------
def test_erro_de_leitura_sai_4_nunca_0(R):
    open(os.path.join(R.p, "dados", "metricas.jsonl"), "w").write('{"video": "x", "rede": \n')
    assert R.roda("2027-W10", "2027-03-14T21:47") == 4


# 14 -----------------------------------------------------------------------------------------------------------
def _coorte(R, segunda, n, valor, prefixo):
    for k in range(n):
        dia = (segunda + timedelta(days=k % 7)).isoformat()
        v = "%s_K%s%d" % (dia, prefixo, k)
        R.post(v, "instagram", dia + "T12:00:00-03:00")
        R.metrica(v, "instagram", "7d", {"views": 1000, "alcance": 1000, "compartilhamentos": 1, "salvamentos": 1,
                                          "pulou_3s_pct": 100 - (valor + k % 3), "seguidores_ganhos": 1})


def test_resultado_melhorou_no_alvo_ponta_a_ponta(R):
    seg = date(2027, 3, 1)                                                  # coorte W09; base W05 a W08
    for s in range(1, 5):
        _coorte(R, seg - timedelta(days=7 * s), 10, 50, "b%d" % s)
    _coorte(R, seg, 10, 60, "a")
    registra(R, "2027-03-08T11:00", alvo="S1", rede="instagram", hipotese="abrir na ação", data_leitura="2027-03-14")
    assert R.roda("2027-W10", "2027-03-14T21:47", LONGE, "--rede-principal", "instagram") == 0
    h = R.hist()[-1]
    assert h["vereditos"]["instagram"]["S1"] == "MELHOROU"
    assert h["resultado"] == "MELHOROU", h
    md = open(os.path.join(R.p, "docs", "diretor", "semanal", "2027-W10.md"), encoding="utf-8").read()
    assert "Processo: APROVADO" in md and "Resultado: MELHOROU" in md


def test_base_em_formacao_nas_4_primeiras_semanas(R):
    seg = date(2027, 1, 11)                                                 # coorte W02; formato começou em 04/01
    _coorte(R, seg, 10, 60, "a")
    registra(R, "2027-01-18T11:00", hipotese="x", alvo="S2")
    R.roda("2027-W03", "2027-01-24T21:47", "2027-01-04")
    h = R.hist()[-1]
    assert h["resultado"] == "BASE EM FORMACAO" and h["formacao"]


def test_vigia_so_processo_nao_apaga_a_rodada_de_domingo(R):
    registra(R, "2027-03-08T11:00", hipotese="h nova")
    R.roda("2027-W10", "2027-03-14T21:47")
    md = os.path.join(R.p, "docs", "diretor", "semanal", "2027-W10.md")
    antes = open(md, encoding="utf-8").read()
    R.roda("2027-W10", "2027-03-15T10:17", LONGE, "--so-processo")
    h = R.hist()
    assert len(h) == 1 and h[0]["resultado"] == "SEM DADO" and h[0]["processo"] == "APROVADO"
    assert open(md, encoding="utf-8").read() == antes
