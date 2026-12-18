"""Testes das guardas do modo enxuto (Órion de Vídeo, 28/11).
Rodar: python3 -m pytest -q kit/testes   (ou python3 kit/testes/test_guardas.py)
"""
import json, os, subprocess, sys, tempfile

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, KIT)
import guardrails  # noqa: E402

GEM_OK = "Perfil 1\nNota: 8 / 10\nPerfil 2\nNota: 8.5 / 10\nSem erro grave.\n"
GEM_BAIXA = "Nota: 7 / 10\nNota: 7 / 10\n"


def pasta(qa, gem=GEM_OK, meta=None):
    d = tempfile.mkdtemp(prefix="2026-11-29_C_")
    d2 = d + "_C"
    os.rename(d, d2)
    open(os.path.join(d2, "qa_claude.md"), "w").write(qa)
    open(os.path.join(d2, "avaliacao_gemini.md"), "w").write(gem)
    json.dump(meta or {"aposta": "seguro", "melhoria_aplicada": "x", "estilo": "pipopop"}, open(os.path.join(d2, "meta.json"), "w"))
    return d2


def item(d, chave):
    R = guardrails.checa(d)
    return [i for i in R.itens if i[1] == chave][0][0]


def test_aviso_molde_sem_valida():
    d = pasta("VEREDITO: APROVA")
    open(os.path.join(d, "gen_cenas.py"), "w").write("m.salva(cfg, W)\n")
    assert item(d, "molde_valida") == "AVISO"
    open(os.path.join(d, "gen_cenas.py"), "w").write("m.valida()\n")
    assert item(d, "molde_valida") == "OK"


def test_dispensa_sem_gatilho_passa():
    assert item(pasta("QA-Claude dispensado: formato recorrente, nota 8,2"), "qa_claude") == "OK"


def test_dispensa_com_nota_baixa_falha():
    assert item(pasta("QA-Claude dispensado: pressa", gem=GEM_BAIXA), "qa_claude") == "FALHA"


def test_dispensa_com_ousado_falha():
    assert item(pasta("QA-Claude dispensado: x", meta={"aposta": "ousado"}), "qa_claude") == "FALHA"


def test_dispensa_sem_gemini_falha():
    d = pasta("QA-Claude dispensado: x")
    os.remove(os.path.join(d, "avaliacao_gemini.md"))
    assert item(d, "qa_claude") == "FALHA"


def test_dispensa_com_erro_grave_falha():
    assert item(pasta("QA-Claude dispensado: x", gem="Nota: 9 / 10\nHá um fato errado no segundo 12."), "qa_claude") == "FALHA"


def test_veredito_aprova_continua_valendo():
    assert item(pasta("## VEREDITO: APROVA"), "qa_claude") == "OK"


def test_sem_veredito_nem_dispensa_falha():
    assert item(pasta("rascunho"), "qa_claude") == "FALHA"


def test_buffer_recusa_video_sem_pasta():
    r = subprocess.run([sys.executable, os.path.join(KIT, "buffer.py"), "agendar", "--rede", "youtube",
                        "--video", "https://x/y.mp4", "--quando", "2026-11-29T12:07:00-03:00"],
                       capture_output=True, text=True)
    assert r.returncode == 2 and "--pasta" in r.stderr


def test_buffer_recusa_pasta_reprovada():
    d = pasta("rascunho")  # sem upload.mp4, sem veredito -> guardrails reprova
    r = subprocess.run([sys.executable, os.path.join(KIT, "buffer.py"), "agendar", "--rede", "youtube", "--pasta", d,
                        "--video", "https://x/y.mp4", "--quando", "2026-11-29T12:07:00-03:00"],
                       capture_output=True, text=True)
    assert r.returncode == 2 and "guardrails" in r.stderr


import tem_trabalho  # noqa: E402
from datetime import datetime  # noqa: E402


def fila_fake(pastas, trava=None):
    f = tempfile.mkdtemp()
    for n, ok in pastas.items():
        os.makedirs(os.path.join(f, n))
        if ok:
            json.dump({"youtube": {"id": 1}, "meta_ig_fb": {"instagram": "x"}}, open(os.path.join(f, n, "agendado.json"), "w"))
    if trava:
        json.dump({"inicio": trava}, open(os.path.join(f, "_trava_producao.json"), "w"))
    return f


def test_nao_publicado_atrasado_mais_de_24h():
    """E5 (17/12): pasta de 3 dias atrás com pendente_api continua na triagem, marcada atrasado_24h; a de ontem não."""
    f = fila_fake({"2026-12-14_C": False, "2026-12-16_C": False, "2026-12-01_C": False})
    for n in ("2026-12-14_C", "2026-12-16_C", "2026-12-01_C"):
        json.dump({"youtube": {"via": "pendente_api"}}, open(os.path.join(f, n, "agendado.json"), "w"))
    r = tem_trabalho.triagem(f, datetime(2026, 12, 17, 12, 0))
    por = {x["pasta"]: x for x in r["publicar"]}
    assert por["2026-12-14_C"]["atrasado_24h"] is True and por["2026-12-16_C"]["atrasado_24h"] is False
    assert "2026-12-01_C" not in por          # fora da janela de 7 dias


def test_ig_esperando_api_conta_como_encaminhado_mas_segue_parado():
    """18/12 (ordem API > Buffer > Chrome): FB agendado no Buffer e IG esperando a API do Órion local. A pasta não volta para
    'agendar', mas o IG sem id aparece em 'publicar' até sair (API ou Buffer de reserva)."""
    f = fila_fake({"2026-12-18_M": False})
    json.dump({"youtube": {"id": 1}, "ig_fb": {"publicado": False, "motivo": "api: instagram pelo Órion local",
               "horario": "2026-12-18T12:07:00-03:00", "facebook": "fb1", "facebook_via": "buffer"}},
              open(os.path.join(f, "2026-12-18_M", "agendado.json"), "w"))
    p = os.path.join(f, "2026-12-18_M")
    assert tem_trabalho.agendado_ok(p) is True
    assert tem_trabalho.nao_publicado(p) == ["ig_fb"]
    a = json.load(open(os.path.join(p, "agendado.json")))
    a["ig_fb"].update({"instagram": "ig1", "instagram_via": "buffer"})
    json.dump(a, open(os.path.join(p, "agendado.json"), "w"))
    assert tem_trabalho.nao_publicado(p) == []


def test_vigia_noite_sem_trabalho():
    # sáb 28/11 20:23: slots de hoje já passaram; amanhã (D+1) está inteiro na fila -> nada
    r = tem_trabalho.triagem(fila_fake({f"2026-11-29_{p}": True for p in "MCH"}), datetime(2026, 11, 28, 20, 23))
    assert not r["produzir"] and not r["agendar"]


def test_vigia_manha_produz_pilar_faltando():
    r = tem_trabalho.triagem(fila_fake({"2026-11-28_M": True}), datetime(2026, 11, 28, 9, 23))
    # B5 (16/12): sáb 28/11 na grade ORIGINAL: M 15:52 (já existe), C 10:41 (1 h 18 min: sem folga de 2 h), H 19:06 (folga) -> só o H
    assert [x for x in r["produzir"] if x.startswith("2026-11-28")] == ["2026-11-28_H"], r


def test_vigia_respeita_trava():
    r = tem_trabalho.triagem(fila_fake({}, trava="2026-11-28T08:00:00-03:00"), datetime(2026, 11, 28, 9, 23))
    assert r["trava_ativa"] and not r["produzir"]


def test_vigia_acha_pasta_sem_agendar():
    r = tem_trabalho.triagem(fila_fake({"2026-11-29_M": False, "2026-11-29_H": True}), datetime(2026, 11, 28, 20, 23))
    assert r["agendar"] == ["2026-11-29_M"]


def test_quadro1_sem_texto_falha():
    d = pasta("VEREDITO: APROVA")
    json.dump({"cenas": [{"em": 0, "elementos": [{"tipo": "texto", "texto": "OI", "acoes": []}]}]}, open(os.path.join(d, "cenas.json"), "w"))
    assert item(d, "quadro1") == "FALHA"


def test_quadro1_com_texto_passa():
    d = pasta("VEREDITO: APROVA")
    json.dump({"cenas": [{"em": 0, "elementos": [{"tipo": "texto", "texto": "OLHO NA FRENTE = ALMOÇO", "acoes": [{"em": -0.4, "faz": "entra"}]}]}]}, open(os.path.join(d, "cenas.json"), "w"))
    assert item(d, "quadro1") == "OK"


def _qa_fake(boxes, cap):
    d = tempfile.mkdtemp(prefix="qa_")
    json.dump({"motor": "kit2d", "issues": [], "boxes": boxes}, open(os.path.join(d, "qa_scene.json"), "w"))
    json.dump({str(k): {"legenda": cap, "pilulas": []} for k in boxes}, open(os.path.join(d, "layout_pt.json"), "w"))
    r = subprocess.run([sys.executable, os.path.join(KIT, "qa_check.py"), d, "pt"], capture_output=True, text=True)
    return open(os.path.join(d, "qa_report_pt.md")).read()


def test_qa_pipo_cortada_na_borda_reprova():
    rep = _qa_fake({str(i): {"pipo": [-0.08, 0.40, 0.20, 0.55]} for i in range(5)}, [0.2, 0.62, 0.8, 0.68])
    assert "Pipo cortada na borda" in rep and "REPROVADO" in rep


def test_qa_legenda_no_corpo_da_pipo_reprova():
    rep = _qa_fake({str(i): {"pipo": [0.40, 0.56, 0.60, 0.70]} for i in range(5)}, [0.2, 0.60, 0.8, 0.68])
    assert "corpo da Pipo" in rep and "REPROVADO" in rep


def test_qa_pipo_ok_passa():
    rep = _qa_fake({str(i): {"pipo": [0.40, 0.40, 0.60, 0.58]} for i in range(5)}, [0.2, 0.62, 0.8, 0.68])
    assert "corpo da Pipo" not in rep and "borda" not in rep


def test_qa_pipo_em_cima_do_botao_reprova():
    rep = _qa_fake({str(i): {"pipo": [0.40, 0.40, 0.60, 0.58], "texto_b1": [0.30, 0.35, 0.70, 0.45]} for i in range(20)}, [0.2, 0.62, 0.8, 0.68])
    assert "em cima de texto/botao" in rep


def test_qa_pipo_roca_texto_so_alerta():
    rep = _qa_fake({str(i): {"pipo": [0.40, 0.40, 0.60, 0.58], "texto_t": [0.30, 0.30, 0.70, 0.42]} for i in range(20)}, [0.2, 0.62, 0.8, 0.68])
    assert "encostando em texto/botao" in rep and "em cima de texto" not in rep



def test_reprova_de_gosto_nao_trava():
    d = pasta("## VEREDITO: REPROVA\nfundo fraco")
    R = guardrails.checa(d)
    assert not [i for i in R.itens if i[1] == "qa_claude" and i[0] == "FALHA"]
    assert [i for i in R.itens if i[1] == "abaixo_do_qa"]


def test_reprova_regra_dura_trava():
    assert item(pasta("## VEREDITO: REPROVA\nREGRA DURA: personagem com direito autoral"), "qa_claude") == "FALHA"


def test_corrige_sem_correcao_trava():
    assert item(pasta("## VEREDITO: CORRIGE\n1. fundo sem relação"), "qa_claude") == "FALHA"


def test_gemini_baixo_nao_trava():
    R = guardrails.checa(pasta("## VEREDITO: APROVA", gem=GEM_BAIXA.replace("7 / 10", "5 / 10")))
    assert [i for i in R.itens if i[1] == "abaixo_do_qa" and i[0] == "AVISO"]


def test_pontuacao_visual_nao_entra_na_media():
    n, _ = guardrails.notas_gemini(pasta("x", gem="Nota: 8 / 10\nPontuação visual: 3 de 10\n"))
    assert n == [8.0]



def test_sem_melhoria_aplicada_trava():
    assert item(pasta("## VEREDITO: APROVA", meta={"aposta": "seguro"}), "melhoria_aplicada") == "FALHA"


def _pasta_cenas(nome, cenas):
    d = os.path.join(tempfile.mkdtemp(), nome)
    os.makedirs(d)
    open(os.path.join(d, "qa_claude.md"), "w").write("VEREDITO: APROVA\n")
    open(os.path.join(d, "avaliacao_gemini.md"), "w").write(GEM_OK)
    json.dump({"aposta": "seguro", "melhoria_aplicada": "x", "estilo": "pipopop"}, open(os.path.join(d, "meta.json"), "w"))
    json.dump({"cenas": cenas}, open(os.path.join(d, "cenas.json"), "w"))
    return d


def test_cena_sem_lugar_falha_a_partir_de_dezembro():
    d = _pasta_cenas("2026-12-01_C", [{"lugar": "quarto", "liga_com": "zumbido"}, {"lugar": "quarto"}])
    assert item(d, "lugar_liga_com") != "OK"
    R = guardrails.checa(d)
    assert any(i[1] == "lugar_liga_com" for i in R.itens)


def test_cena_com_lugar_passa():
    d = _pasta_cenas("2026-12-01_M", [{"lugar": "quarto", "liga_com": "zumbido"}])
    assert item(d, "lugar_liga_com") == item(d, "melhoria_aplicada")


import gancho  # noqa: E402


def _h_fake(raiz, nome, roteiro, pipo_no_fim=True):
    w = os.path.join(raiz, nome); os.makedirs(w)
    json.dump(roteiro, open(os.path.join(w, "roteiro.json"), "w"))
    json.dump({"pilar": "X"}, open(os.path.join(w, "meta.json"), "w"))
    els = [{"tipo": "pipo", "id": "pipo"}] if pipo_no_fim else [{"tipo": "texto", "id": "t"}]
    json.dump({"cenas": [{"cenario": "quarto", "elementos": [{"tipo": "humano", "id": "h", "expressao": "assustado"}]},
                         {"cenario": "quarto", "elementos": els}]}, open(os.path.join(w, "cenas.json"), "w"))
    return w


CONTRATO = {"genero": __import__("contrato_roteiro").generos()[0][0], "modificador": None, "pra_quem_manda": "o amigo atrasado",
            "pedido_pipo": "Pipo aponta a própria sombra: 'Viu ela piscar?'", "detalhe_rever": "a sombra pisca no 3º segundo"}


def test_fecho_pipo_antigo_substituido_por_loop_e_contrato():
    """Roteirista novo (06/12): o FECHO DA PIPO de 05/12 (pedir seguir/curtir) saiu; todo vídeo fecha em loop."""
    with tempfile.TemporaryDirectory() as d:
        w = _h_fake(d, "2026-12-06_X", {"lines": [{"text": "Você acordou sem sombra."}, {"text": "Fim."}], "contrato": CONTRATO})
        f, _, _ = gancho.checa(w)
        assert any('sem "loop"' in x for x in f), f
        r = {"lines": [{"text": "Você acordou sem sombra."}, {"text": "Segue a Pipo antes que a sua sombra fuja também!"}],
             "fecho_pipo": {"acao": "Pipo pisa na própria sombra", "fala": "Segue a Pipo antes que a sua sombra fuja também!"},
             "contrato": CONTRATO, "loop": ["fuja também!", "Você acordou sem sombra."]}
        f, _, _ = gancho.checa(_h_fake(d, "2026-12-07_X", r))
        assert any("verbo de pedido" in x for x in f), f


def test_loop_com_contrato_passa_e_sem_pipo_no_fim_so_avisa():
    with tempfile.TemporaryDirectory() as d:
        w = _h_fake(d, "2026-12-06_X", {"lines": [{"text": "Qual o seu nome?"}, {"text": "e ele perguntou:"}],
                                        "loop": ["e ele perguntou:", "Qual o seu nome?"], "contrato": CONTRATO}, pipo_no_fim=False)
        f, a, _ = gancho.checa(w)
        assert not any("contrato" in x or "Pipo" in x or "loop" in x or "verbo" in x for x in f), f
        assert any("última cena não tem a Pipo" in x for x in a), a


def test_estilo_fora_do_catalogo_trava():
    assert item(pasta("## VEREDITO: APROVA", meta={"melhoria_aplicada": "x", "estilo": "qualquer"}), "estilo") == "FALHA"


def test_estilo_do_catalogo_passa():
    assert item(pasta("## VEREDITO: APROVA", meta={"melhoria_aplicada": "x", "estilo": "papel_recortado"}), "estilo") == "OK"




def test_estilo_escolha_as_cegas_fica_com_maior_nota():
    m = {"melhoria_aplicada": "x", "estilo": "aquarela", "estilos_candidatos": ["vhs_analog_horror", "aquarela"]}
    assert item(pasta("## VEREDITO: APROVA", meta=m), "estilo_escolha") == "OK"


def test_estilo_escolha_errada_trava():
    m = {"melhoria_aplicada": "x", "estilo": "vhs_analog_horror", "estilos_candidatos": ["vhs_analog_horror", "aquarela"]}
    assert item(pasta("## VEREDITO: APROVA", meta=m), "estilo_escolha") == "FALHA"


def test_estilo_abaixo_do_corte_trava():
    m = {"melhoria_aplicada": "x", "estilo": "aquarela", "estilos_candidatos": ["teatro_sombras", "aquarela"]}
    assert item(pasta("## VEREDITO: APROVA", meta=m), "estilo_escolha") == "FALHA"


def _pasta_data(data, meta=None):
    d = tempfile.mkdtemp()
    d2 = os.path.join(d, data + "_C")
    os.mkdir(d2)
    open(os.path.join(d2, "qa_claude.md"), "w").write("VEREDITO: APROVA")
    open(os.path.join(d2, "avaliacao_gemini.md"), "w").write(GEM_OK)
    json.dump(meta or {"aposta": "seguro", "melhoria_aplicada": "x", "estilo": "pipopop"}, open(os.path.join(d2, "meta.json"), "w"))
    return d2


def test_faixa_en_falta_falha():
    assert item(_pasta_data("2026-12-07"), "faixa_en") == "FALHA"


def test_faixa_en_presente_ok():
    d = _pasta_data("2026-12-07")
    open(os.path.join(d, "faixa_en.mp3"), "wb").write(b"x")
    assert item(d, "faixa_en") == "OK"


def test_faixa_en_com_motivo_aviso():
    d = _pasta_data("2026-12-07", meta={"aposta": "seguro", "estilo": "pipopop", "faixa_en_motivo": "edge-tts fora"})
    assert item(d, "faixa_en") == "AVISO"


def test_faixa_en_antes_de_0612_nao_cobra():
    R = guardrails.checa(_pasta_data("2026-12-05"))
    assert not [i for i in R.itens if i[1] == "faixa_en"]

def test_hashtags_en_iguais_ao_pt_avisa():
    d = _pasta_data("2026-12-07", meta={"aposta": "seguro", "estilo": "pipopop", "descricao": "x #PipoPop #curiosidades", "descricao_en": "x #PipoPop #curiosidades"})
    assert item(d, "hashtags_en") == "AVISO"


def test_hashtags_en_traduzidas_ok():
    d = _pasta_data("2026-12-07", meta={"aposta": "seguro", "estilo": "pipopop", "descricao": "x #PipoPop #curiosidades", "descricao_en": "x #PipoPop #funfacts"})
    assert item(d, "hashtags_en") == "OK"


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")


def test_b1_producao_das_13h30_faz_o_dia_seguinte():
    f = fila_fake({"2026-11-29_M": True})
    antes = tem_trabalho.triagem(f, datetime(2026, 11, 28, 13, 29))
    assert not any(x.startswith("2026-11-29") for x in antes["produzir"]), antes
    r = tem_trabalho.triagem(f, datetime(2026, 11, 28, 13, 30))
    assert [x for x in r["produzir"] if x.startswith("2026-11-29")] == ["2026-11-29_C", "2026-11-29_H"], r
    r = tem_trabalho.triagem(fila_fake({}, trava="2026-11-28T16:00:00Z"), datetime(2026, 11, 28, 14, 0))   # trava ativa: não produz
    assert r["trava_ativa"] and not r["produzir"]


def test_b1_trava_em_utc_vira_horario_de_brasilia():
    assert tem_trabalho.inicio_local("2026-12-15T22:52:00Z") == datetime(2026, 12, 15, 19, 52)
    assert tem_trabalho.inicio_local("2026-12-15T19:52:00-03:00") == datetime(2026, 12, 15, 19, 52)
    assert tem_trabalho.inicio_local("2026-12-15T19:52:00") == datetime(2026, 12, 15, 19, 52)
    # 22:52Z = 19:52 em Brasília: às 23:00 de Brasília está ativa (3 h); com o bug antigo contava 0 h e às 02:00 ainda valeria
    assert tem_trabalho.triagem(fila_fake({}, trava="2026-12-15T22:52:00Z"), datetime(2026, 12, 15, 23, 0))["trava_ativa"]
    assert not tem_trabalho.triagem(fila_fake({}, trava="2026-12-15T22:52:00Z"), datetime(2026, 12, 16, 1, 0))["trava_ativa"]   # 6 h depois


def test_b1_trava_ativa_false_nao_bloqueia():
    f = fila_fake({})
    json.dump({"inicio": "2026-12-15T22:52:00Z", "ativa": False}, open(os.path.join(f, "_trava_producao.json"), "w"))
    assert not tem_trabalho.triagem(f, datetime(2026, 12, 15, 23, 0))["trava_ativa"]
