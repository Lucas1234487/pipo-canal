"""Virada de 19/12/2026 (decisões do Lucas às 04:03, 04:10 e 09:46; docs/diretor/pedidos_lucas/2026-12-19_ecossistema.md).

Cobre: temas liberados (política, religião, futebol) com aviso de escudo/rosto de jogador em arte; grade de 4 longos
(quarta dark, sexta animação séria, sábado 3D, domingo curta) de 8 a 10,5 min; pedido de chamada só na cena final de 3 s
dos cortes; cortes por rotatividade (6 marcados, 5 publicados, piso de 2 por dia, meta de 20 por semana); bancos de imagem
grátis com licença guardada; vídeo em português em todas as redes e inglês só como faixa de áudio dos longos.
Rodar: python3 -m pytest -q kit/testes/test_virada_1912.py
"""
import json, os, sys, tempfile
from datetime import date

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
import guardrails as G  # noqa: E402
import gancho as GA  # noqa: E402
import contrato_roteiro as cr  # noqa: E402
import cortes as C  # noqa: E402
import licencas as L  # noqa: E402
import idioma as I  # noqa: E402
import decupagem as DC  # noqa: E402


def _falhas(itens):
    return [i for i in itens if i[0] == "FALHA"]


def _avisos(itens):
    return [i for i in itens if i[0] == "AVISO"]


# ---------------------------------------------------------------- 1. temas liberados e marca de clube
def test_politica_religiao_futebol_liberados():
    for txt in ("o raio do Rodrygo no Real Madrid", "flamengo x corinthians", "Zeus, Deus do trovão, e a igreja",
                "Bolsonaro, Lula e a eleição", "Manchester City campeão", "Trump and the elections", "NFL Super Bowl"):
        assert not any(__import__("re").search(p, txt.lower()) for p in G.PROIBIDAS), txt


def test_escudo_de_clube_em_arte_e_miniatura_so_avisa():
    R = G.Res(); G.checa_marca_clube(R, {"miniatura": "Pipo com o escudo do Manchester City no peito"})
    assert _avisos(R.itens) and not _falhas(R.itens)
    R = G.Res(); G.checa_marca_clube(R, {"estampa": {"arte": "raio aquarelado com o logo do Flamengo"}})
    assert _avisos(R.itens) and not _falhas(R.itens)
    R = G.Res(); G.checa_marca_clube(R, {"miniatura": "rosto do Rodrygo ao lado do raio"})
    assert _avisos(R.itens)
    R = G.Res(); G.checa_marca_clube(R, {"miniatura": "raio aquarelado em azul-celeste", "titulo": "o escudo do City"})
    assert not _avisos(R.itens)              # o título pode falar de clube; o aviso é só para arte e miniatura


# ---------------------------------------------------------------- 1. grade de 4 longos
def test_grade_de_4_longos_e_duracao():
    assert G.slot_longo(date(2026, 12, 23)) == ("11:00", "dark")          # quarta
    assert G.slot_longo(date(2026, 12, 25)) == ("11:00", "animacao")      # sexta
    assert G.slot_longo(date(2026, 12, 26)) == ("11:00", "3d")            # sábado
    assert G.slot_longo(date(2026, 12, 27)) == ("11:00", "curta")         # domingo
    assert G.slot_longo(date(2026, 12, 24)) is None and G.slot_longo(date(2026, 12, 28)) is None
    assert G.slot_longo(date(2027, 6, 2)) == ("11:00", "dark")            # sem ajuste de horário de verão dos EUA
    assert G.LIMITES_LONGO["duracao"] == (480.0, 630.0)
    assert DC.DUR_LONGO == (480.0, 630.0)
    for suf in ("LD", "LA", "L3", "LF"):
        assert G.eh_longo(f"fila/2026-12-23_{suf}") and GA.eh_longo(f"fila/2026-12-23_{suf}")


def _semana(*nomes):
    r = tempfile.mkdtemp()
    for n in nomes:
        os.makedirs(os.path.join(r, n))
    return r


def test_ate_4_longos_por_semana_com_estilo_do_dia():
    r = _semana("2026-12-23_LD", "2026-12-25_LA", "2026-12-26_L3", "2026-12-27_LF")
    for n in os.listdir(r):
        R = G.Res(); G.checa_longo_semana(R, os.path.join(r, n))
        assert not _falhas(R.itens), (n, R.itens)
    r = _semana("2026-12-24_LD")                                           # quinta não tem longo
    R = G.Res(); G.checa_longo_semana(R, os.path.join(r, "2026-12-24_LD")); assert _falhas(R.itens)
    r = _semana("2026-12-25_LD")                                           # sexta é animação séria, não dark
    R = G.Res(); G.checa_longo_semana(R, os.path.join(r, "2026-12-25_LD")); assert _falhas(R.itens)
    r = _semana("2026-12-23_LD", "2026-12-23_LA")                          # dois no mesmo dia
    R = G.Res(); G.checa_longo_semana(R, os.path.join(r, "2026-12-23_LD")); assert _falhas(R.itens)


def test_rotatividade_do_longo_no_meta():
    R = G.Res(); G.checa_rotatividade(R, "fila/2026-12-23_LD", {"rotatividade": "alta"}); assert not _falhas(R.itens)
    R = G.Res(); G.checa_rotatividade(R, "fila/2026-12-23_LD", {}); assert _falhas(R.itens)
    R = G.Res(); G.checa_rotatividade(R, "fila/2026-12-23_LD", {"rotatividade": "media"}); assert _falhas(R.itens)


# ---------------------------------------------------------------- 2. chamada só na cena final dos cortes
CF = {"dur_s": 3.0, "chamada": "siga", "fala": "Siga para valorizar a ciência.", "tela": "SIGA A PIPO"}


def _corte(**kw):
    r = {"corte_de": "2026-12-23_LD", "lines": [{"text": "Um raio é cinco vezes mais quente que o Sol."},
                                                 {"text": "E ele cai duas vezes no mesmo lugar, sim."}],
         "contrato": {"genero": cr.generos()[0][0], "modificador": None, "pra_quem_manda": "x", "pedido_pipo": "gesto", "detalhe_rever": "y"},
         "cena_final": dict(CF)}
    r.update(kw)
    return r


def test_cena_final_do_corte_permite_uma_chamada_e_dispensa_loop():
    f = cr.checa(_corte(), None, "K")[0]
    assert f == [], f


def test_cena_final_fora_de_corte_falha():
    r = _corte(); r.pop("corte_de"); r["loop"] = ["E é por isso que", "Um raio..."]
    assert any("cena_final" in x for x in cr.checa(r, None, "C")[0])


def test_cena_final_dura_3s_e_uma_chamada():
    r = _corte(cena_final=dict(CF, dur_s=5))
    assert any("3 s" in x for x in cr.checa(r, None, "K")[0])
    r = _corte(cena_final=dict(CF, fala="Siga a Pipo e curta o vídeo."))
    assert any("chamada" in x for x in cr.checa(r, None, "K")[0])
    r = _corte(cena_final=dict(CF, chamada="guia", fala="Comenta RAIO que eu te mando o guia.", tela="GUIA GRÁTIS"))
    assert cr.checa(r, None, "K")[0] == []                               # comentar é o meio de receber o guia: 1 chamada
    r = _corte(cena_final=dict(CF, chamada="pular"))
    assert any("chamada" in x for x in cr.checa(r, None, "K")[0])


def test_cena_final_seguir_mais_produto():
    """Lucas 22/12 (P4): seguir e o produto do momento juntos; curtir continua fora."""
    cf = dict(CF, chamada="siga", fala="Siga a Pipo e visite a loja.", tela="")
    assert cr.cena_final_falhas(cf) == []
    assert cr.cena_final_falhas(dict(cf, chamada="guia", fala="Siga e comenta AURA pelo guia.")) == []
    assert cr.cena_final_falhas(dict(cf, fala="Siga, curta e visite a loja."))


def test_cena_final_no_facebook_sem_curte_falado():
    cf = dict(CF, chamada="curtir", fala="Curte se você aprendeu algo hoje.", tela="")
    assert cr.cena_final_falhas(cf, "youtube") == []
    assert any("Facebook" in x for x in cr.cena_final_falhas(cf, "facebook"))
    assert cr.cena_final_falhas(dict(cf, fala_fb="Você aprendeu algo hoje?"), "facebook") == []
    assert any("Facebook" in x for x in cr.checa(_corte(cena_final=cf), None, "K")[0])   # sem fala_fb o corte não vai ao Facebook


def test_pedido_no_gancho_ou_no_corpo_do_corte_falha():
    r = _corte(lines=[{"text": "Comenta aí se você sabia."}, {"text": "Um raio é mais quente que o Sol."}, {"text": "E cai duas vezes."}])
    assert any("verbo" in x for x in cr.checa(r, None, "K")[0])
    r = _corte(lines=[{"text": "Um raio é mais quente que o Sol."}, {"text": "Deixa o like, porque"}, {"text": "ele cai duas vezes."}])
    assert any("verbo" in x for x in cr.checa(r, None, "K")[0])


def test_longo_nao_tem_cena_final():
    r = {"contrato_longo": {}, "cena_final": dict(CF)}
    assert any("cena_final" in x for x in cr.checa(r, None, "D")[0])


# ---------------------------------------------------------------- 3. cortes por rotatividade
def test_datas_alta_rotatividade():
    ds = C.datas_alvo("2026-12-23", 5, "alta")
    assert ds == ["2026-12-23", "2026-12-23", "2026-12-24", "2026-12-25", "2026-12-26"]


def test_datas_fluxo_normal():
    ds = C.datas_alvo("2026-12-25", 5, "normal")
    assert ds[0] == "2026-12-25" and len(set(ds)) == 5 and max(ds) <= "2026-12-31"
    assert C.datas_alvo("2026-12-25", 5) == ds                            # normal é o padrão


def test_marca_6_publica_3():
    assert C.MARCADOS == 6 and C.PUBLICADOS == 3
    cortes = [{"ini": float(i), "consenso": i in (2, 4)} for i in range(6)]
    pub, res = C.escolhe_publicados(cortes)
    assert len(pub) == 3 and len(res) == 3 and not any(c["consenso"] for c in res)
    assert [c["ini"] for c in pub] == sorted(c["ini"] for c in pub)       # ordem da história
    cortes = [{"ini": float(i), "consenso": i in (0, 1), "cena_propria": i in (3, 4, 5)} for i in range(6)]
    assert [c["ini"] for c in C.escolhe_publicados(cortes)[0]] == [3.0, 4.0, 5.0]   # cena própria vem antes do consenso


def test_datas_dos_3_cortes_seguem_a_tabela_5_7():
    assert C.datas_agenda("2027-01-06", 3) == ["2027-01-06", "2027-01-07", "2027-01-08"]           # quarta: qua, qui, sex
    assert C.datas_agenda("2027-01-08", 3, "alta") == ["2027-01-08", "2027-01-09", "2027-01-11"]   # sexta: sex, sáb, seg
    assert C.datas_agenda("2027-01-09", 3) == ["2027-01-09", "2027-01-10", "2027-01-12"]           # sábado: sáb, dom, ter
    assert C.datas_agenda("2027-01-10", 3) == ["2027-01-10", "2027-01-11", "2027-01-13"]           # domingo: dom, seg, qua
    assert C.datas_agenda("2027-01-05", 3) == C.datas_alvo("2027-01-05", 3)                         # fora da tabela


def test_grade_da_semana_piso_2_por_dia_e_meta_20():
    seg = date(2026, 12, 28)
    linhas = [{"data_alvo": f"2026-12-{28 + (i % 4)}", "status": "aprovado"} for i in range(8)]
    falhas, avisos = C.checa_grade(linhas, seg)
    assert falhas and any("20" in a for a in avisos)
    linhas = [{"data_alvo": (date.fromordinal(seg.toordinal() + d)).isoformat(), "status": "aprovado"} for d in range(7) for _ in range(3)]
    assert C.checa_grade(linhas, seg) == ([], [])


def test_primeiro_corte_so_depois_do_longo_publico():
    assert C.antes_do_longo("2026-12-23T07:33:00-03:00", "2026-12-23T11:00:00-03:00")
    assert not C.antes_do_longo("2026-12-23T12:07:00-03:00", "2026-12-23T11:00:00-03:00")


def test_rotatividade_vem_do_meta_do_longo():
    w = os.path.join(tempfile.mkdtemp(), "2026-12-23_LD"); os.makedirs(w)
    assert C.rotatividade(w) == "normal"
    json.dump({"rotatividade": "alta"}, open(os.path.join(w, "meta.json"), "w"))
    assert C.rotatividade(w) == "alta"
    json.dump({"rotatividade": "rapida"}, open(os.path.join(w, "meta.json"), "w"))
    try:
        C.rotatividade(w); assert False
    except SystemExit as e:
        assert "rotatividade" in str(e)


# ---------------------------------------------------------------- 4. bancos de imagem
BANCO = {"id": "p1", "arquivo": "raio.mp4", "fonte_url": "https://www.pexels.com/video/raio-123/", "autor": "Ana",
         "licenca": "Pexels", "banco": "Pexels", "data": "2026-12-19", "licenca_url": "https://www.pexels.com/license/",
         "onde_usa": "cap1", "credito": ""}


def test_banco_de_imagem_aceito_com_registro():
    assert L.normaliza("Pexels License") == "BANCO" and L.normaliza("pixabay") == "BANCO"
    assert L.valida([BANCO]) == []
    for falta in ("data", "banco", "licenca_url"):
        it = dict(BANCO); it.pop(falta)
        assert L.valida([it]), falta
    assert L.valida([dict(BANCO, licenca_url="", licenca_texto="Free to use. No attribution required.")]) == []
    assert any("data" in e for e in L.valida([dict(BANCO, data="ontem")]))
    assert any("banco" in e for e in L.valida([dict(BANCO, fonte_url="https://example.org/raio.mp4")]))


def test_origens_proibidas_continuam():
    for url in ("https://giphy.com/gifs/raio-abc", "https://tenor.com/view/raio-123", "https://www.google.com/imgres?imgurl=x",
                "https://images.google.com/x", "https://www.esa.int/ESA_Multimedia/Images/2020/raio"):
        assert L.valida([dict(BANCO, fonte_url=url, licenca="CC0", banco="")]), url
    assert L.normaliza("CC BY-SA 3.0 IGO") is None


# ---------------------------------------------------------------- 5. idioma
def test_video_nasce_em_portugues_desde_20_12():
    assert I.MESTRE == "pt" and I.VOLTA_PT == "2026-12-20"
    assert I.nasce_en("/x/2026-12-19_C") and not I.nasce_en("/x/2026-12-20_C") and not I.nasce_en("/x/2026-12-23_LD")
    assert I.bloco_idioma("2026-12-19") == "pt" and I.bloco_idioma("2026-12-20") is None   # E-IDIOMA encerrado em 19/12
    w = os.path.join(tempfile.mkdtemp(), "2026-12-21_C"); os.makedirs(w)
    for rede in ("youtube", "instagram", "facebook"):
        assert I.arquivo_da_rede(rede, "2026-12-21T12:07:00-03:00", w) == "upload.mp4"
    meta = {"titulo": "Por que o raio", "descricao": "d", "comentario_fixado": "f", "lang_audio": "pt"}
    assert I.textos_da_rede(meta, "instagram", "2026-12-21") == ("Por que o raio", "d", "f")


def test_ingles_so_como_faixa_dos_longos():
    R = G.Res(); G.checa_idioma_pt(R, "fila/2026-12-21_C", {"lang_audio": "en"}); assert _falhas(R.itens)
    R = G.Res(); G.checa_idioma_pt(R, "fila/2026-12-21_C", {"lang_audio": "pt"}); assert not _falhas(R.itens)
    w = os.path.join(tempfile.mkdtemp(), "2026-12-23_LD"); os.makedirs(w)
    R = G.Res(); G.checa_faixa_en_longo(R, w, {}); assert _falhas(R.itens)
    R = G.Res(); G.checa_faixa_en_longo(R, w, {"faixa_en_motivo": "edge-tts fora"}); assert _avisos(R.itens) and not _falhas(R.itens)
    open(os.path.join(w, "faixa_en.mp3"), "w").write("x")
    R = G.Res(); G.checa_faixa_en_longo(R, w, {}); assert not _falhas(R.itens)
    assert "upload_pt.mp4" not in G.arquivos_longo(w, {}) and "upload.mp4" in G.arquivos_longo(w, {})


def test_cli_adicionar_item_de_banco():
    d = tempfile.mkdtemp()
    assert L.main(["adicionar", d, "--id", "p1", "--arquivo", "r.mp4", "--url", "https://pixabay.com/videos/raio-1/", "--autor", "X",
                   "--licenca", "Pixabay", "--banco", "pixabay", "--data", "2026-12-19", "--licenca-url", "https://pixabay.com/service/license-summary/"]) == 0
    assert L.carrega(d)[0]["licenca"] == "Pixabay" and L.main(["validar", d]) == 0
