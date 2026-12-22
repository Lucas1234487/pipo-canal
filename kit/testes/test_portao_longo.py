"""Portão do longo (09/12): guardrails.checa_longo, gancho.checa_longo, licenças ligadas, dados.py (lang_audio/tema/compilados). Os shorts ficam como estão
(test_guardas.py e os demais continuam passando). Rodar: python -m pytest -q kit/testes"""
import json, os, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
sys.path.insert(0, AQUI)
import guardrails as G  # noqa: E402
import gancho as GA  # noqa: E402
import test_longo as TL  # noqa: E402  constrói capitulos.json/decupagem_capNN.json válidos


def _video(path, w, h, seg, fps=1):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x203040:s={w}x{h}:r={fps}:d={seg}", "-f", "lavfi", "-i", f"sine=f=220:d={seg}",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "40", "-g", "30", "-c:a", "aac", "-b:a", "48k", "-shortest", path], check=True)


def _pasta(nome="2026-12-11_LH", dur=500, res=(1920, 1080), com_midia=False, licencas=None):
    d = os.path.join(tempfile.mkdtemp(prefix="lh_"), nome); os.makedirs(d)
    TL._grava(d, _ind_h())
    _video(os.path.join(d, "upload.mp4"), res[0], res[1], dur)
    shutil.copy(os.path.join(d, "upload.mp4"), os.path.join(d, "upload_pt.mp4"))
    meta = {"titulo": "How a Sailor Beat the Ice: the Real Story", "descricao": "The story of ... \n#PipoPop #history #storytime",
            "hashtags": ["#PipoPop", "#history", "#storytime"], "comentario_fixado": "Which chapter surprised you most?", "melhoria_aplicada": "longo 16:9",
            "formato": "longo", "lang_audio": "en", "horario_sugerido": "2026-12-15T11:00:00-03:00", "titulo_pt": "Como um marinheiro venceu o gelo", "descricao_pt": "A história...\n#PipoPop #historia #conto",
            "estilo": "x"}
    json.dump(meta, open(os.path.join(d, "meta.json"), "w", encoding="utf-8"))
    open(os.path.join(d, "fatos.md"), "w").write("\n".join(f"- fato https://exemplo.org/{i}" for i in range(4)))   # 22/12: 4 links (2 por fato no roteiro)
    open(os.path.join(d, "qa_claude.md"), "w").write("APROVA")
    return d


def _ind_h():
    ind = TL._indice(); ind["tipo"] = "oH"; ind["genero"] = "true-story-long" if False else ind["genero"]
    return ind


def _itens(R):
    return {(s, k): m for s, k, m in R.itens}


def test_eh_longo():
    assert G.eh_longo("fila/2026-12-11_LH") and G.eh_longo("fila/2026-12-09_LC") and G.eh_longo("fila/2026-12-14_LK")
    assert not G.eh_longo("fila/2026-12-09_H") and not G.eh_longo("fila/2026-12-09_M")
    assert GA.eh_longo("fila/2026-12-11_LH") and not GA.eh_longo("fila/2026-12-08_C")


def test_longo_correto_passa_no_portao():
    d = _pasta("2026-12-15_LC")
    json.dump({"total": 480.0, "lines": [{"text": "x", "start": 0.2, "dur": 470.0}]}, open(os.path.join(d, "timing.json"), "w"))
    open(os.path.join(d, "faixa_pt.mp3"), "wb").write(b"x")
    R = G.checa(d)
    assert R.passou, [(s_, k, m) for s_, k, m in R.itens if s_ == "FALHA"]


def test_longo_fora_da_grade_e_curto_demais_falham():
    d = _pasta("2026-12-15_LC", dur=100)
    R = G.checa(d)
    it = _itens(R)
    assert ("FALHA", "duracao:upload.mp4") in it and not R.passou        # 100 s: um longo tem 8 a 12 min
    assert ("OK", "resolucao:upload.mp4") in it                          # 1920x1080
    assert ("OK", "horario") in it                                       # terça 15/12 11:00 = slot do longo (B5: desde 12/12 só terça 11:00)


def test_resolucao_vertical_reprova_longo_original():
    d = _pasta(res=(1080, 1920), dur=500)
    assert ("FALHA", "resolucao:upload.mp4") in _itens(G.checa(d))


def test_horario_errado_reprova():
    d = _pasta()
    m = json.load(open(os.path.join(d, "meta.json"))); m["horario_sugerido"] = "2026-12-11T20:00:00-03:00"
    json.dump(m, open(os.path.join(d, "meta.json"), "w"))
    assert ("FALHA", "horario") in _itens(G.checa(d))


def test_midia_sem_licenca_reprova_e_com_licenca_passa():
    d = _pasta()
    # a decupagem usa mídia pronta com licenca_id: sem licencas.json é FALHA
    p = os.path.join(d, "decupagem_cap01.json"); dj = json.load(open(p))
    dj["trechos"][0]["elementos"].append({"id": "foto1", "tipo": "objeto", "escala": 1.0, "plano": "fundo", "camada": 1, "posicao": {"x": "centro", "y": "meio"},
                                          "midia": "foto.jpg", "licenca_id": "L1"})
    json.dump(dj, open(p, "w"))
    assert ("FALHA", "licencas") in _itens(G.checa(d))
    lic = [{"id": "L1", "arquivo": "foto.jpg", "fonte_url": "https://commons.wikimedia.org/wiki/File:X.jpg", "autor": "A", "licenca": "CC-BY-4.0",
            "licenca_url": "https://creativecommons.org/licenses/by/4.0/", "onde_usa": "cap 1", "credito": "Foto: A, CC BY 4.0"}]
    json.dump(lic, open(os.path.join(d, "licencas.json"), "w"))
    it = _itens(G.checa(d))
    assert ("OK", "licencas") in it
    assert ("FALHA", "licencas_credito") in it            # CC BY: a descrição precisa do bloco Credits:
    m = json.load(open(os.path.join(d, "meta.json"))); m["descricao"] += "\nCredits:\n- Foto: A, CC BY 4.0"; json.dump(m, open(os.path.join(d, "meta.json"), "w"))
    assert ("FALHA", "licencas_credito") not in _itens(G.checa(d))
    lic[0]["licenca"] = "CC-BY-NC-4.0"; json.dump(lic, open(os.path.join(d, "licencas.json"), "w"))
    assert ("FALHA", "licencas") in _itens(G.checa(d))      # NC recusada


def test_short_continua_sendo_checado_como_short():
    # pasta de short (nome _C, sem capitulos.json) NÃO cai no portão do longo
    d = os.path.join(tempfile.mkdtemp(), "2026-12-09_C"); os.makedirs(d)
    R = G.checa(d)
    chaves = {k for _, k, _ in R.itens}
    assert "arquivo:avaliacao_gemini.md" in chaves and "arquivo:capitulos.json" not in chaves


def test_gancho_longo_checa_roteiro():
    d = _pasta()
    r = {"lang": "en", "voz": "en-US-AndrewMultilingualNeural", "voz_pt": "pt-BR-AntonioNeural",
         "contrato_longo": {"tipo": "oH", "genero": "true-story-long", "capitulos_ligados": True, "short_origem": None, "narrador": "en-US-AndrewMultilingualNeural",
                            "proximo_longo": "The map that lied", "loop_grande": "Did he make it home?", "promessa_0_10": "He walked out alive"},
         "pauta": {"tema": "x", "tendencia": {"fonte": "y", "sinal": "z"}, "atencao": {}},
         "lines": [{"text": "In 1911 a man walked out of the ice alive."}, {"text": " ".join(["word"] * 1400)}]}
    json.dump(r, open(os.path.join(d, "roteiro.json"), "w"))
    f, a, o = GA.checa(d)
    assert not any("palavras na fala" in x for x in f), f
    r["lines"][1]["text"] = "short"
    json.dump(r, open(os.path.join(d, "roteiro.json"), "w"))
    f, a, o = GA.checa(d)
    assert any("palavras na fala" in x for x in f)
    r["lines"][0]["text"] = "Did you know that something happened."
    r["lines"][1]["text"] = " ".join(["word"] * 1400)
    json.dump(r, open(os.path.join(d, "roteiro.json"), "w"))
    assert any("abertura morta" in x for x in GA.checa(d)[0])
    r["lines"].append({"text": "Subscribe for more"}); json.dump(r, open(os.path.join(d, "roteiro.json"), "w"))
    assert any("pedido" in x or "fecho morto" in x for x in GA.checa(d)[0])


def test_dados_colunas_tema_lang_audio_compilados():
    import dados
    d = _pasta()
    json.dump({"lang": "en", "tema": "Antarctica 1911", "lines": []}, open(os.path.join(d, "roteiro.json"), "w"))
    c = dados.caracteristicas(d)
    assert c["lang_audio"] == "en" and c["tema"] == "Antarctica 1911" and c["formato"] == "longo" and c["tipo_longo"] == "LH" and c["capitulos"] == 6
    # short antigo: formato short, sem tipo_longo
    s = os.path.join(tempfile.mkdtemp(), "2026-12-07_C"); os.makedirs(s)
    json.dump({"lang": "en", "pauta": {"tema": "Reindeer"}}, open(os.path.join(s, "roteiro.json"), "w"))
    c2 = dados.caracteristicas(s)
    assert c2["formato"] == "short" and c2["tipo_longo"] is None and c2["tema"] == "Reindeer" and c2["lang_audio"] == "en"


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")
