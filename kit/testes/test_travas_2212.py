"""Travas apertadas em 22/12/2026 (revisão das decisões, regras e ganchos; docs/diretor/ecossistema/revisao_2212/relatorio.md §1.6).

Cobre: longo de 1.250 a 1.800 palavras (8 a 10,5 min) e sufixos LD/LA/L3/LF no gancho; regra de 2ª pessoa por tipo (corte, extra,
pilar antigo); texto com cara de IA em português (AVISO); foto de short com banco grátis e foto de notícia com crédito; fontes
(short 2 links, longo 2 por fato ou 4 no total); guardrails.py --help; prazo normal do corte +6; longo novo com 6 cortes
candidatos e 1 quiz/detetive; piso de 2 shorts por dia no portão do corte/extra.
Rodar: python3 -m pytest -q kit/testes/test_travas_2212.py
"""
import json, os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.join(AQUI, "..")
sys.path.insert(0, KIT)
sys.path.insert(0, AQUI)
import guardrails as G  # noqa: E402
import gancho as GA  # noqa: E402
import decupagem as DC  # noqa: E402
import licencas as L  # noqa: E402
import texto_humano as TH  # noqa: E402
import test_longo as TL  # noqa: E402


def _pasta(nome, roteiro=None, meta=None):
    d = os.path.join(tempfile.mkdtemp(prefix="t2212_"), nome); os.makedirs(d)
    if roteiro is not None:
        json.dump(roteiro, open(os.path.join(d, "roteiro.json"), "w", encoding="utf-8"), ensure_ascii=False)
    if meta is not None:
        json.dump(meta, open(os.path.join(d, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False)
    return d


def _itens(R, chave):
    return [(s, m) for s, k, m in R.itens if k == chave]


# ---------------------------------------------------------------- 1 e 2. longo: tamanho e sufixos novos
def test_palavras_longo_8_a_10_e_meio_min():
    assert GA.PALAVRAS_LONGO == (1250, 1800)
    r = {"lang": "pt", "lines": [{"text": "Em 1911 um homem saiu vivo do gelo."}, {"text": " ".join(["palavra"] * 1100)}]}
    f, _, _ = GA.checa(_pasta("2026-12-23_LD", r))
    msg = [x for x in f if "palavras na fala" in x]
    assert msg and "8 a 10,5 min" in msg[0] and "480 a 630 s" in msg[0]        # 1.108 palavras: curto demais
    r["lines"][1]["text"] = " ".join(["palavra"] * 1400)
    f, _, _ = GA.checa(_pasta("2026-12-23_LD", r))
    assert not any("palavras na fala" in x for x in f)


def test_sufixos_novos_nao_viram_LH_nem_pilar_H():
    for suf in ("LD", "LA", "L3", "LF"):
        assert GA.tipo_longo(f"fila/2026-12-23_{suf}") == suf
        assert GA.pilar_do_longo(suf) == ""
    assert GA.tipo_longo("fila/2026-12-11_LH") == "LH" and GA.pilar_do_longo("LH") == "H"
    r = {"lang": "pt", "lines": [{"text": "Em 1911 um homem saiu vivo do gelo."}, {"text": " ".join(["palavra"] * 1400)}]}
    f, a, o = GA.checa(_pasta("2026-12-25_LA", r))
    assert any(x.startswith("longo LA") for x in o), o
    assert not any("pauta" in x for x in f), f                                   # sem bloco pauta: AVISO no longo novo
    assert any("pauta" in x for x in a)
    f, a, o = GA.checa(_pasta("2026-12-11_LH", dict(r, lang="pt")))
    assert any("pauta" in x for x in f)                                          # o LH antigo segue cobrado como H


# ---------------------------------------------------------------- 3. 2ª pessoa por tipo
LINHAS_3A = [{"text": "Um raio é cinco vezes mais quente que o Sol."}, {"text": "E ele cai duas vezes no mesmo lugar."}]
SEGUNDA_PESSOA = "sem 2ª pessoa"


def test_corte_nao_tem_regra_de_segunda_pessoa():
    f, a, o = GA.checa(_pasta("2026-12-23_K1", {"corte_de": "2026-12-23_LD", "lines": LINHAS_3A}, {"lang_audio": "pt"}))
    assert not any(SEGUNDA_PESSOA in x for x in f + a), (f, a)


def test_short_extra_sem_segunda_pessoa_e_aviso():
    f, a, o = GA.checa(_pasta("2026-12-22_X", {"lines": LINHAS_3A}, {"origem": "extra", "lang_audio": "pt"}))
    assert not any(SEGUNDA_PESSOA in x for x in f), f
    assert any("short extra" in x and SEGUNDA_PESSOA in x for x in a), a


def test_pasta_antiga_C_continua_falhando():
    f, _, _ = GA.checa(_pasta("2026-12-20_C", {"lines": LINHAS_3A}, {"lang_audio": "pt"}))
    assert any("C/M sem 2ª pessoa" in x for x in f)


# ---------------------------------------------------------------- 4. cara de IA em português
def test_texto_ia_em_portugues_gera_aviso_nunca_falha():
    falas = ["Seu celular esquenta, mas não é bateria.", "É fascinante.", "Você sabia que o calor vem do processador?",
             "Vale ressaltar que em suma ninguém te conta isso."]
    w = TH.checa_pt(" ".join(falas), "fala", falas)
    assert any("fascinante" in x and "vale ressaltar" in x and "em suma" in x for x in w), w
    assert any("você sabia" in x for x in w)
    assert TH.checa_pt("Seu celular esquenta, mas não é a bateria. É o processador.", "fala", ["x"]) == []
    f, a, o = GA.checa(_pasta("2026-12-22_X", {"lines": [{"text": x} for x in falas]}, {"origem": "extra", "lang_audio": "pt"}))
    assert any("cara de IA em português" in x for x in a)
    assert not any("cara de IA" in x for x in f)


# ---------------------------------------------------------------- 5 e 6. foto no short: bancos e notícia com crédito
def _short_com_foto(linhas_tsv=None, licencas_json=None):
    d = _pasta("2026-12-22_X")
    os.makedirs(os.path.join(d, "img")); open(os.path.join(d, "img", "foto1.jpg"), "wb").write(b"x")
    if linhas_tsv is not None:
        open(os.path.join(d, "img", "proveniencia.tsv"), "w", encoding="utf-8").write("\n".join(linhas_tsv) + "\n")
    if licencas_json is not None:
        json.dump(licencas_json, open(os.path.join(d, "licencas.json"), "w", encoding="utf-8"))
    R = G.Res(); G.checa_proveniencia_short(R, d)
    return _itens(R, "proveniencia")


PEXELS = "foto1.jpg\tPraia\tAna\tPexels\thttps://www.pexels.com/photo/praia-123/\tdata=2026-12-22\tlicenca_url=https://www.pexels.com/license/"


def test_short_aceita_banco_gratis_com_url_data_e_licenca():
    assert all(s == "OK" for s, _ in _short_com_foto([PEXELS]))
    sem_data = PEXELS.replace("\tdata=2026-12-22", "")
    assert any(s == "FALHA" and "data" in m for s, m in _short_com_foto([sem_data]))
    for b in ("Pixabay\thttps://pixabay.com/photos/x-1/", "Unsplash\thttps://unsplash.com/photos/x", "Coverr\thttps://coverr.co/videos/x",
              "Mixkit\thttps://mixkit.co/free-stock-video/x/"):
        lin = f"foto1.jpg\tx\tAna\t{b}\tdata=2026-12-22\tlicenca_texto=licença do banco em 22/12"
        assert all(s == "OK" for s, _ in _short_com_foto([lin])), b
    assert all(s == "OK" for s, _ in _short_com_foto(["foto1.jpg\tFile:x\tHartung\tPublic domain\thttps://commons.wikimedia.org/x"]))


def test_short_noticia_com_credito_e_aviso_e_proibidos_falham():
    nota = "foto1.jpg\tPrefeito\tJoão Silva\tnoticia_credito\thttps://g1.globo.com/sp/noticia/x.ghtml\tfonte=g1"
    it = _short_com_foto([nota])
    assert not any(s == "FALHA" for s, _ in it), it
    assert any(s == "AVISO" and L.AVISO_NOTICIA in m for s, m in it)
    assert any(s == "FALHA" and "fonte" in m for s, m in _short_com_foto([nota.replace("\tfonte=g1", "")]))
    for url in ("https://media.giphy.com/x.gif", "https://tenor.com/view/x", "https://www.esa.int/x", "https://www.google.com/imgres?x=1"):
        assert any(s == "FALHA" and "proibida" in m for s, m in _short_com_foto([f"foto1.jpg\tx\ty\tnoticia_credito\t{url}\tfonte=z"])), url
    assert any(s == "FALHA" for s, _ in _short_com_foto(["foto1.jpg\tx\ty\tCC BY-SA 4.0\thttps://x.org/a"]))
    assert any(s == "FALHA" for s, _ in _short_com_foto(None))                    # foto sem registro


def test_licencas_noticia_campos_aviso_e_credito():
    ok = {"id": "n1", "arquivo": "n1.jpg", "fonte_url": "https://www.folha.uol.com.br/x", "licenca": "noticia_credito",
          "fonte": "Folha", "autor": "Maria Souza"}
    assert L.normaliza("noticia_credito") == "NOTICIA" and L.valida([ok]) == []
    assert L.avisos([ok]) == ["n1: " + L.AVISO_NOTICIA]
    assert L.exige_credito(ok) and "Maria Souza / Folha" in L.bloco_creditos([ok])
    assert any("fonte" in e for e in L.valida([dict(ok, fonte="")]))
    assert any("autor" in e for e in L.valida([dict(ok, autor="")]))
    assert L.valida([dict(ok, autor="", veiculo="Folha")]) == []
    assert any("fonte_url" in e for e in L.valida([dict(ok, fonte_url="")]))
    assert L.valida([dict(ok, fonte_url="", url="https://www.folha.uol.com.br/x")]) == []
    it = _short_com_foto(licencas_json=[ok])
    assert any(s == "AVISO" for s, _ in it) and not any(s == "FALHA" for s, _ in it)


# ---------------------------------------------------------------- 7. fontes (Lucas 10a: 3 na pauta, 2 por fato no roteiro)
def test_short_pede_2_links():
    d = _pasta("2026-12-22_X", meta={})
    open(os.path.join(d, "fatos.md"), "w").write("- https://a.org/1\n")
    assert ("FALHA", "fontes") in {(s, k) for s, k, _ in G.checa(d).itens}
    open(os.path.join(d, "fatos.md"), "a").write("- https://b.org/2\n")
    assert ("OK", "fontes") in {(s, k) for s, k, _ in G.checa(d).itens}


def test_longo_2_por_fato_ou_4_no_total():
    R = G.Res(); G.checa_fontes_longo(R, "1. fato um https://a/1 https://a/2\n2. fato dois\n   - https://b/1\n")
    assert _itens(R, "fontes")[0][0] == "FALHA" and "2 (1)" in _itens(R, "fontes")[0][1]
    R = G.Res(); G.checa_fontes_longo(R, "1. um https://a/1 https://a/2\n2. dois https://b/1 https://b/2\n")
    assert _itens(R, "fontes")[0][0] == "OK"
    R = G.Res(); G.checa_fontes_longo(R, "\n".join(f"- https://x/{i}" for i in range(3)))
    assert _itens(R, "fontes")[0][0] == "FALHA"
    R = G.Res(); G.checa_fontes_longo(R, "\n".join(f"- https://x/{i}" for i in range(4)))
    assert _itens(R, "fontes")[0][0] == "OK"
    assert G.LIMITES_LONGO["fontes_min"] == 4 and G.LIMITES_LONGO["fontes_por_fato"] == 2


# ---------------------------------------------------------------- 8 e 9. CLI e mensagens
def test_guardrails_help_e_sem_argumento_saem_2():
    for args in ([], ["--help"], ["-h"], ["--json"]):
        r = subprocess.run([sys.executable, os.path.join(KIT, "guardrails.py"), *args], capture_output=True, text=True, timeout=60)
        assert r.returncode == 2, (args, r.stderr)
        assert "Traceback" not in r.stderr and "Uso" in r.stdout


def test_mensagens_sem_prazo_e_duracao_antigos():
    for arq in ("guardrails.py", "gancho.py", "guardrail.py"):
        t = open(os.path.join(KIT, arq), encoding="utf-8").read()
        assert "normal: em até 7" not in t and "8 a 12 min" not in t, arq
    R = G.Res(); G.checa_rotatividade(R, "fila/2026-12-23_LD", {})
    assert "+6" in _itens(R, "rotatividade")[0][1]


# ---------------------------------------------------------------- 12. longo novo: 6 cortes candidatos; quiz/detetive opcional (22/12 11:02)
def _cand(i, **kw):
    c = {"id": f"k{i}", "de": "C1T1", "ate": "C1T2", "revisor": "longo" if i % 2 else "short", "por_que": "x"}
    c.update(kw)
    return c


def test_longo_novo_exige_6_cortes_e_quiz_opcional():
    F, A = DC._cortes({"cortes_candidatos": []}, {}, novo=True)
    assert any("cortes_candidatos: 0" in x for x in F) and not any("quiz" in x for x in A)
    F, A = DC._cortes({"cortes_candidatos": [_cand(i) for i in range(5)]}, {}, novo=True)
    assert any("cortes_candidatos: 5" in x for x in F)
    F, A = DC._cortes({"cortes_candidatos": [_cand(i) for i in range(6)]}, {}, novo=True)
    assert not any("cortes_candidatos:" in x for x in F) and not any("quiz" in x for x in A)
    for marca in ({"tipo": "quiz"}, {"tipo": "detetive"}, {"quiz": {"pergunta": "qual?", "resposta": "x"}}):
        F, A = DC._cortes({"cortes_candidatos": [_cand(i) for i in range(5)] + [_cand(5, **marca)]}, {}, novo=True)
        assert not any("quiz" in x for x in A), marca
    F, A = DC._cortes({"cortes_candidatos": []}, {})                              # LH/LC antigos: como era
    assert F == [] and A == []


def test_valida_longo_pela_pasta():
    for nome, falha in (("2026-12-23_LD", True), ("2026-12-26_L3", True), ("2026-12-11_LH", False)):
        w = os.path.join(tempfile.mkdtemp(), nome); os.makedirs(w)
        TL._grava(w)
        F, _, _ = DC.valida_longo(w)
        assert any("cortes_candidatos:" in x for x in F) == falha, (nome, F)


# ---------------------------------------------------------------- 13. piso de 2 shorts por dia no portão do corte/extra
def test_grade_do_dia_avisa_no_corte_e_no_extra():
    base = os.path.join(tempfile.mkdtemp(), "cortes.jsonl")
    with open(base, "w", encoding="utf-8") as f:
        f.write(json.dumps({"corte": "2026-12-23_K1", "data_alvo": "2026-12-23", "status": "na_fila"}) + "\n")
    R = G.Res(); G.checa_grade_dia(R, "fila/2026-12-23_K1", {}, base)
    assert _itens(R, "grade_dia")[0][0] == "AVISO"
    R = G.Res(); G.checa_grade_dia(R, "fila/2026-12-23_X", {"origem": "extra"}, base)
    assert _itens(R, "grade_dia")[0][0] == "AVISO"
    with open(base, "a", encoding="utf-8") as f:
        f.write(json.dumps({"corte": "2026-12-23_K2", "data_alvo": "2026-12-23", "status": "aprovado"}) + "\n")
    R = G.Res(); G.checa_grade_dia(R, "fila/2026-12-23_K2", {}, base)
    assert _itens(R, "grade_dia")[0][0] == "OK"
    R = G.Res(); G.checa_grade_dia(R, "fila/2026-12-20_C", {}, base)               # short de pilar antigo: não confere
    assert _itens(R, "grade_dia") == []
