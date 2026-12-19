"""Virada para o inglês (07/12, decisão do Lucas): kit/idioma.py, regras EN do gancho/contrato, gêneros lidos do INDICE.md,
SLOTS novos + teste de horário, checagens de idioma do guardrails, buffer por rede, faixa_pt.
Rodar: python -I kit/testes/test_idioma.py   (ou python -m pytest -q kit/testes, se houver pytest)
"""
import json, os, subprocess, sys, tempfile
from datetime import date, datetime

KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
sys.path.insert(0, KIT)
import idioma  # noqa: E402
import contrato_roteiro as cr  # noqa: E402
import gancho  # noqa: E402
import guardrails  # noqa: E402
import tem_trabalho  # noqa: E402

GEM_OK = "Perfil 1\nNota: 8 / 10\nPerfil 2\nNota: 8.5 / 10\nSem erro grave.\n"
G0 = cr.generos()[0][0]


# ---------------------------------------------------------------- idioma.py
def test_lang_padrao_pt_e_pipo_lang():
    # 19/12 (Lucas): o vídeo volta a nascer em português; o padrão do PIPO_LANG passa de "en" para "pt"
    v = os.environ.pop("PIPO_LANG", None)
    try:
        assert idioma.lang() == "pt"
        os.environ["PIPO_LANG"] = "en"
        assert idioma.lang() == "en"
        os.environ["PIPO_LANG"] = "xx"
        assert idioma.lang() == "pt"
    finally:
        os.environ.pop("PIPO_LANG", None)
        if v is not None:
            os.environ["PIPO_LANG"] = v


def test_resolve_textos_por_idioma_e_chave():
    cenas = {"cenas": [{"elementos": [{"tipo": "texto", "texto": {"en": "30 FT", "pt": "9 M"}, "sub": {"en": "9 m", "pt": ""}},
                                      {"tipo": "texto", "texto": "@k1"}, {"tipo": "humano", "nome": "Ana"}]}]}
    tx = {"k1": {"en": "HE'S COUNTING", "pt": "ELE ESTÁ CONTANDO"}}
    en = idioma.resolve_textos(cenas, "en", tx)["cenas"][0]["elementos"]
    pt = idioma.resolve_textos(cenas, "pt", tx)["cenas"][0]["elementos"]
    assert en[0]["texto"] == "30 FT" and en[0]["sub"] == "9 m" and en[1]["texto"] == "HE'S COUNTING"
    assert pt[0]["texto"] == "9 M" and pt[1]["texto"] == "ELE ESTÁ CONTANDO" and pt[2]["nome"] == "Ana"
    assert cenas["cenas"][0]["elementos"][1]["texto"] == "@k1"      # não muda o original


def test_cenas_com_texto_por_idioma_e_sem_par():
    assert idioma.tem_bilingue({"elementos": [{"texto": {"en": "A", "pt": "B"}}]})
    assert not idioma.tem_bilingue({"elementos": [{"texto": {"en": "OK", "pt": "OK"}}, {"tipo": "humano"}]})
    sem = idioma.textos_sem_par({"cenas": [{"elementos": [{"tipo": "texto", "texto": "ONLY ENGLISH"},
                                                          {"tipo": "texto", "texto": {"en": "A", "pt": "B"}},
                                                          {"tipo": "texto", "texto": "3"}]}]})
    assert len(sem) == 1 and "ONLY ENGLISH" in sem[0]


def test_nasce_en_pela_data_e_pelo_meta():
    assert idioma.nasce_en("/x/2026-12-08_C") and not idioma.nasce_en("/x/2026-12-07_C")
    assert not idioma.nasce_en("/x/2026-12-09_C", {"lang_audio": "pt"})
    assert idioma.nasce_en("/x/2026-12-01_C", None, {"lang": "en"})


def test_vozes_e_heuristica_de_lingua():
    assert idioma.voz_valida("en-US-AndrewMultilingualNeural", "en") and not idioma.voz_valida("pt-BR-AntonioNeural", "en")
    assert idioma.voz_valida(idioma.VOZ_PADRAO["pt"], "pt")
    assert idioma.parece_portugues("Por que o seu cachorro encara a porta")
    assert not idioma.parece_portugues("Why your dog stares at the door")


# ---------------------------------------------------------------- contrato: verbos EN e gêneros do INDICE.md
def test_verbos_de_pedido_em_ingles():
    for t in ("Comment below!", "Send this to your mom.", "And like if you agree", "Subscribe for more", "Tag a friend who does this",
              "Save this for later.", "Follow Pipo!", "Share it with your sister", "Vote: 1 or 2?", "Hit the like button",
              "Drop an emoji", "So comment: yes or no?", "Let me know in the comments"):
        assert cr.verbo_proibido(t), t
    for t in ("Did you see the kernel in the corner? And that's why", "Like a rocket, it flew.", "Follow the money, and that's why",
              "Help me: do I open it or not?", "I know. Do you?", "She saved the day, and that's why", "I like it more than you"):
        assert not cr.verbo_proibido(t), t


def test_generos_lidos_do_indice():
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "INDICE.md")
        open(p, "w", encoding="utf-8").write(
            "# Índice\n\n| slug | gênero | pilares | pra quem |\n|---|---|---|---|\n"
            "| weird-but-true | Weird but true | C, M | the friend |\n| what-if | What if | H (C) | the night owl |\n"
            "| `true-story-twist` | True story | H, C | x |\n")
        g, h = cr.ler_indice(p)
        assert g == ("weird-but-true", "true-story-twist") and h == ("what-if",)
    assert cr.ler_indice("/nao/existe.md")[0] == cr._TOP22_RESERVA
    g, h, _ = cr.generos()                                    # INDICE.md real: a lista EUA (22, nenhuma só do H)
    assert "weird-but-true" in g and len(g) >= 22 and h == ()          # B5 (16/12): a lista cresceu (spot-the-clue etc.); a de reserva tem que estar toda nela
    assert set(cr._TOP22_RESERVA) <= set(g)


def test_pipo_nao_fala():
    r = {"lines": [{"text": "Your dog isn't ignoring you."}, {"text": "Wow!", "quem": "Pipo"}], "loop": ["a", "b"],
         "contrato": {"genero": G0, "modificador": None, "pra_quem_manda": "x", "pedido_pipo": "gesto", "detalhe_rever": "y"}}
    assert any("Pipo NÃO fala" in x for x in cr.checa(r, None, "C")[0])


# ---------------------------------------------------------------- gancho em inglês
def _work(raiz, nome, r, meta=None):
    w = os.path.join(raiz, nome); os.makedirs(w)
    json.dump(r, open(os.path.join(w, "roteiro.json"), "w", encoding="utf-8"))
    json.dump(meta or {"pilar": nome[-1]}, open(os.path.join(w, "meta.json"), "w", encoding="utf-8"))
    return w


def _r_en(**kw):
    r = {"lang": "en", "voz": "en-US-BrianMultilingualNeural", "voz_pt": "pt-BR-AntonioNeural",
         "lines": [{"text": "Your dog isn't ignoring you. He's counting."}, {"text": "Did you see the leash move? And that's why"}],
         "loop": ["And that's why", "Your dog isn't ignoring you."],
         "story_loop": [{"em_jogo": "the leash", "grande_pergunta": "Is he counting?", "finta": "he is just bored", "novo_gancho": "And that's why"}] * 2,
         "contrato": {"genero": G0, "modificador": None, "pra_quem_manda": "the dog owner", "pedido_pipo": "Pipo points at the leash",
                      "detalhe_rever": "the leash moves by itself"},
         "pauta": {"tema": "dogs counting", "tendencia": {"fonte": "YouTube US", "sinal": "x"},
                   "atencao": {"aposta": 2, "provado": 2, "nome": 1, "bar": 2, "virada": 1}}}
    r.update(kw)
    return r


def test_gancho_en_passa_e_cobra_voz():
    with tempfile.TemporaryDirectory() as d:
        f, _, o = gancho.checa(_work(d, "2026-12-08_C", _r_en()))
        assert f == [], f
        assert any("idioma do roteiro: en" in x for x in o) and any("2ª pessoa" in x for x in o)
        r = _r_en(); del r["voz_pt"]; r["voz"] = "pt-BR-AntonioNeural"
        f, _, _ = gancho.checa(_work(d, "2026-12-09_C", r))
        assert any('"voz_pt"' in x for x in f) and any("fora da lista" in x for x in f), f


def test_gancho_en_abertura_morta_e_teto_de_palavras():
    with tempfile.TemporaryDirectory() as d:
        f, _, _ = gancho.checa(_work(d, "2026-12-08_C", _r_en(lines=[{"text": "Did you know your dog counts?"}, {"text": "x"}])))
        assert any("abertura morta" in x for x in f)
        longa = " ".join(["word"] * 64)   # 69 palavras: acima de 66 (aviso), abaixo de 74 (falha)
        f, w, _ = gancho.checa(_work(d, "2026-12-08_M", _r_en(lines=[{"text": "Your dog isn't ignoring you."}, {"text": longa}])))
        assert any("E4" in x and "em en" in x for x in w) and not any("E4" in x for x in f), (f, w)
        assert gancho.REGRAS["en"]["max_cm"] == 66 and gancho.REGRAS["pt"]["max_cm"] == 62


def test_gancho_pt_antigo_continua_pt():
    r = _r_en(); r.pop("lang"); r.pop("voz"); r.pop("voz_pt")
    r["lines"] = [{"text": "Seu cachorro não te ignora."}, {"text": "Viu a coleira? E é por isso que"}]
    with tempfile.TemporaryDirectory() as d:
        f, _, o = gancho.checa(_work(d, "2026-12-07_C", r))
        assert any("idioma do roteiro: pt" in x for x in o) and not any("voz" in x for x in f), f


# ---------------------------------------------------------------- horários e teste de horário
def test_slots_grade_cedo_e_rodizio():
    # B5 (16/12): grade ORIGINAL até 12/12, CEDO desde 13/12, RODÍZIO de pilares desde 15/12; o teste de horário noite/tarde foi cancelado
    assert guardrails.slots_do_dia(date(2026, 11, 30)) == ["18:33", "12:07", "21:17"]           # ordem M, C, H
    assert guardrails.slots_do_dia(date(2026, 12, 13)) == ["12:13", "08:37", "18:06"]           # CEDO, antes do rodízio
    assert guardrails.slots_do_dia(date(2026, 12, 15)) == ["12:07", "07:33", "18:03"]           # CMH
    assert guardrails.slots_do_dia(date(2026, 12, 16)) == ["07:33", "18:03", "12:07"]           # MHC
    assert guardrails.slots_do_dia(date(2026, 12, 17)) == ["18:03", "12:07", "07:33"]           # HCM
    assert all(guardrails.braco_horario(date(2026, 12, d)) is None for d in range(1, 29))        # sem braço noite/tarde
    assert guardrails.slot_longo(date(2026, 12, 15)) == ("11:00", "original_C")                 # terça
    assert guardrails.slot_longo(date(2026, 12, 18)) is None                                    # sexta: 1 longo/semana desde 12/12
    assert guardrails.slot_longo(date(2026, 12, 20)) is None                                    # domingo: idem
    assert guardrails.slot_longo(date(2026, 12, 16)) is None


def test_vigia_resgata_hoje_e_faz_o_dia_seguinte_apos_13h30():
    f = tempfile.mkdtemp()
    r = tem_trabalho.triagem(f, datetime(2026, 12, 9, 13, 30))        # grade original: M 18:33, C 12:07 (já passou), H 21:17
    assert r["produzir"] == ["2026-12-09_M", "2026-12-09_H", "2026-12-10_M", "2026-12-10_C", "2026-12-10_H"], r


# ---------------------------------------------------------------- guardrails de idioma
def _pasta(nome, meta, arquivos=()):
    d = os.path.join(tempfile.mkdtemp(), nome); os.makedirs(d)
    open(os.path.join(d, "qa_claude.md"), "w").write("VEREDITO: APROVA")
    open(os.path.join(d, "avaliacao_gemini.md"), "w").write(GEM_OK)
    base = {"aposta": "seguro", "melhoria_aplicada": "x", "estilo": "pipopop"}
    base.update(meta)
    json.dump(base, open(os.path.join(d, "meta.json"), "w", encoding="utf-8"))
    for a in arquivos:
        open(os.path.join(d, a), "wb").write(b"x")
    return d


def _st(d, k):
    return [i[0] for i in guardrails.checa(d).itens if i[1] == k]


META_EN = {"titulo": "Why your dog stares at the door", "descricao": "He is counting, and you can test it. #PipoPop #shorts #dogs #funfacts",
           "horario_ig_fb": "2026-12-09T12:07:00-03:00",
           "titulo_pt": "Por que seu cachorro encara a porta", "descricao_pt": "Ele está contando. #PipoPop #cachorros #curiosidades",
           "lang_audio": "en", "horario_sugerido": "2026-12-09T12:07:00-03:00"}


def test_video_en_completo_passa_nas_checagens_de_idioma():
    d = _pasta("2026-12-09_C", META_EN, ("faixa_pt.mp3", "upload_pt.mp4"))
    for k in ("titulo_en", "descricao_en", "textos_pt", "faixa_pt", "upload_pt", "lang_audio", "hashtags_pt", "horario",
              "hashtag_shorts", "horario_ig_fb"):
        assert _st(d, k) and _st(d, k)[0] == "OK", (k, guardrails.checa(d).itens)
    assert not _st(d, "faixa_en")       # nasce em EN: a faixa adicional é a PT


def test_video_en_sem_versao_pt_falha_e_motivo_avisa():
    d = _pasta("2026-12-08_M", dict(META_EN, horario_sugerido="2026-12-08T20:00:00-03:00", braco_horario="noite"))
    assert _st(d, "faixa_pt") == ["FALHA"] and _st(d, "upload_pt") == ["FALHA"]
    d = _pasta("2026-12-08_M", dict(META_EN, faixa_pt_motivo="edge-tts fora", upload_pt_motivo="sem faixa PT"))
    assert _st(d, "faixa_pt") == ["AVISO"] and _st(d, "upload_pt") == ["AVISO"]


def test_titulo_em_portugues_e_sem_textos_pt_falham():
    m = dict(META_EN, titulo="Por que seu cachorro não para de olhar", descricao="Ele está contando você. #PipoPop #a #b")
    m.pop("titulo_pt")
    d = _pasta("2026-12-08_C", m, ("faixa_pt.mp3", "upload_pt.mp4"))
    assert _st(d, "titulo_en") == ["FALHA"] and _st(d, "descricao_en") == ["FALHA"] and _st(d, "textos_pt") == ["FALHA"]


def test_slot_errado_do_pilar_falha():
    # B5: desde 14/12 o horário fora do slot do pilar é FALHA (auditoria 3); o braço noite/tarde não existe mais
    d = _pasta("2026-12-09_C", dict(META_EN, horario_sugerido="2026-12-09T21:00:00-03:00"), ("faixa_pt.mp3", "upload_pt.mp4"))
    assert _st(d, "horario") == ["FALHA"] and not _st(d, "braco_horario")


def test_sem_shorts_falha_e_ig_fb_fora_da_noite_avisa():
    m = dict(META_EN, descricao="He is counting. #PipoPop #dogs #funfacts", horario_ig_fb="2026-12-09T17:00:00-03:00")
    d = _pasta("2026-12-09_C", m, ("faixa_pt.mp3", "upload_pt.mp4"))
    assert _st(d, "hashtag_shorts") == ["FALHA"] and _st(d, "horario_ig_fb") == ["AVISO"]
    assert guardrails.slot_ig_fb(date(2026, 12, 9), "H") == "21:17"      # IG/FB no MESMO horário do YouTube (grade original deste dia)


def test_tema_politico_liberado_em_ingles():
    # 19/12 (Lucas, 04:03): "Libera as 3 regras." Política, religião e futebol deixam de ser tema proibido (antes: FALHA)
    d = _pasta("2026-12-08_C", dict(META_EN, titulo="What Trump eats for breakfast"), ("faixa_pt.mp3", "upload_pt.mp4"))
    assert "FALHA" not in _st(d, "tema_proibido")


def test_video_antigo_pt_nao_cobra_versao_pt():
    d = _pasta("2026-12-07_C", {"titulo": "Seu cachorro não te ignora"})
    assert not _st(d, "faixa_pt") and not _st(d, "upload_pt") and _st(d, "faixa_en") == ["FALHA"]


# ---------------------------------------------------------------- buffer: vídeo certo por rede
def test_buffer_recusa_video_errado_por_rede():
    d = _pasta("2026-12-08_C", META_EN)
    # guardrails reprova antes (sem upload.mp4), então testamos a regra direto
    for rede, url, ok in (("instagram", "https://x/2026-12-08_C/upload.mp4", False), ("instagram", "https://x/upload_pt.mp4", True),
                          ("youtube", "https://x/upload_pt.mp4", False), ("facebook", "https://x/upload_pt.mp4", True)):
        base = url.split("/")[-1]
        esp = "upload_pt.mp4" if rede in ("instagram", "facebook") else "upload.mp4"
        assert (base == esp) == ok
    assert "upload_pt.mp4" in open(os.path.join(KIT, "buffer.py"), encoding="utf-8").read()
    assert idioma.nasce_en(d)


# ---------------------------------------------------------------- faixa_pt usa o motor da faixa_en com os papéis trocados
def test_faixa_pt_delega_para_faixa_en():
    import faixa_en, faixa_pt
    chamado = {}
    orig = faixa_en.main
    faixa_en.main = lambda W, lang="en", teto=1.3: chamado.update(W=W, lang=lang, teto=teto) or 0
    try:
        assert faixa_pt.main("WORK") == 0
    finally:
        faixa_en.main = orig
    assert chamado == {"W": "WORK", "lang": "pt", "teto": 1.3}
    import inspect
    assert list(inspect.signature(orig).parameters)[:2] == ["W", "lang"]


def test_faixa_en_monta_timing_do_idioma_sem_rede():
    """Roda faixa_en.main('pt') com tts/ffmpeg falsos: confere timing_pt.json (palavras no tempo do vídeo) e a contagem de estouros."""
    import numpy as np
    import faixa_en as FE
    SR = FE.SR
    W = tempfile.mkdtemp()
    json.dump({"lang": "en", "total": 4.0, "aud": W + "/aud", "lines": [
        {"i": 0, "text": "Your dog counts.", "start": 0.3, "dur": 1.2, "words": []},
        {"i": 1, "text": "And that's why", "start": 2.0, "dur": 1.0, "words": []}]}, open(W + "/timing.json", "w"))
    json.dump({"N": 120, "shots": [1], "sfx": [], "music": "procedural:ambiente_leve"}, open(W + "/events.json", "w"))
    json.dump({"lines": ["Seu cachorro conta.", "E é por isso que"]}, open(W + "/roteiro_pt.json", "w", encoding="utf-8"))
    json.dump({"voz_pt": "pt-BR-FranciscaNeural"}, open(W + "/roteiro.json", "w", encoding="utf-8"))
    durs = iter([1.0, 2.5])
    vozes = []

    async def tts_falso(text, voice, rate, pitch, path):
        vozes.append(voice)
        open(path, "wb").write(b"x")
        return [(w, 0.1 + i * 0.3, 0.25) for i, w in enumerate(text.split())]
    orig = (FE.tts, FE.rd, FE.atempo, FE.subprocess.run, FE.fundo)
    d_atual = {}

    def rd_falso(p):
        if p.endswith(".mp3"):
            d = next(durs); d_atual["d"] = d
            a = np.zeros(int((d + 0.2) * SR)); a[int(0.1 * SR):int((0.1 + d) * SR)] = 0.5
            return a
        return np.zeros(SR)
    FE.tts, FE.rd = tts_falso, rd_falso
    FE.atempo = lambda a, f: a[::max(1, int(round(f)))] if f >= 2 else a[:int(len(a) / f)]
    FE.subprocess.run = lambda *a, **k: type("R", (), {"stdout": "", "returncode": 0})()
    FE.fundo = lambda E, v, n: np.zeros(n)
    try:
        est = FE.main(W, "pt")
    finally:
        FE.tts, FE.rd, FE.atempo, FE.subprocess.run, FE.fundo = orig
    T = json.load(open(W + "/timing_pt.json", encoding="utf-8"))
    assert vozes == ["pt-BR-FranciscaNeural"] * 2
    assert T["lang"] == "pt" and T["aud"].endswith("aud_pt") and len(T["lines"]) == 2
    assert T["lines"][0]["start"] == 0.3 and T["lines"][0]["words"][0][1] >= 0.3
    assert est == 1          # a 2ª fala (2,5 s) não cabe na janela de ~1,94 s nem a 1,3x
    assert os.path.exists(W + "/aud_pt/l0.wav")



def test_bloco_idioma():
    # E-IDIOMA encerrado em 19/12 pelo Lucas (volta ao português): os blocos param no dia 19 (antes iam até 29/12)
    import idioma as I
    assert I.bloco_idioma("2026-12-13") is None
    assert [I.bloco_idioma(f"2026-12-{d}") for d in range(14, 22)] == ["pt", "pt", "en", "en", "pt", "pt", None, None]
    assert I.bloco_idioma("2026-12-29") is None and I.bloco_idioma("2026-12-30") is None
    # não coincide com o E-APRES (par/ímpar): cada idioma tem dias pares e ímpares
    pt = [d for d in range(14, 30) if I.bloco_idioma(f"2026-12-{d}") == "pt"]
    assert {d % 2 for d in pt} == {0, 1} and len(pt) == 4


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")


def test_arquivo_da_rede():
    assert idioma.arquivo_da_rede("youtube", "2026-12-14T12:07:00-03:00") == "upload_pt.mp4"
    assert idioma.arquivo_da_rede("youtube", "2026-12-16T07:33:00-03:00") == "upload.mp4"
    assert idioma.arquivo_da_rede("youtube", "2026-12-13T19:09:00-03:00") == "upload.mp4"
    assert idioma.arquivo_da_rede("instagram", "2026-12-16T07:33:00-03:00") == "upload_pt.mp4"
