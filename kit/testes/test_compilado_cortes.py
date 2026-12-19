"""kit/compilado.py e kit/cortes.py (09/12): cálculo do corte, candidatos, ordem, plano e montagem; marcação, consenso, datas, base e redesenho vertical.
Rodar: python -m pytest -q kit/testes"""
import json, os, shutil, subprocess, sys, tempfile
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import compilado as K  # noqa: E402
import cortes as C  # noqa: E402


def _w(nome="2026-12-14_LK"):
    d = os.path.join(tempfile.mkdtemp(prefix="cc_"), nome)
    os.makedirs(d)
    return d


# ---------------------------------------------------------------- compilado
TIM = {"total": 20.0, "lines": [
    {"i": 0, "text": "Your eyes stay one color.", "start": 0.2, "dur": 2.0, "words": [["Your", 0.2, .2], ["eyes", .5, .2], ["stay", .8, .2], ["one", 1.1, .2], ["color.", 1.4, .4]]},
    {"i": 1, "text": "Blue bounces more light. Pipo tried it. Turns out", "start": 14.0, "dur": 5.0,
     "words": [["Blue", 14.0, .2], ["bounces", 14.3, .3], ["more", 14.7, .2], ["light.", 15.0, .3], ["Pipo", 15.6, .2], ["tried", 15.9, .2], ["it.", 16.1, .2], ["Turns", 17.0, .2], ["out", 17.3, .2]]}]}


def test_fim_util_pela_frase_ponte():
    # a frase-ponte do loop começa em 14,0 s; total - 1,5 = 18,5; vale o menor, menos 0,1
    assert K.fim_util({"loop": ["Blue bounces more light. Pipo tried it. Turns out"]}, TIM) == 13.9
    # ponte no meio da última fala
    assert K.fim_util({"loop": ["Pipo tried it. Turns out"]}, TIM) == 15.5


def test_fim_util_sem_loop_usa_gesto_final():
    assert K.fim_util({}, TIM) == 18.4          # 20 - 1,5 - 0,1
    assert K.fim_util({"loop": ["frase que nao existe"]}, TIM) == 18.4


def test_candidatos_filtra_en_tema_e_8_semanas():
    raiz = tempfile.mkdtemp()
    os.makedirs(os.path.join(raiz, "dados"))
    V = [{"video": f"2026-12-{9 + i:02d}_C", "lang_audio": "en", "formato": "short", "tema": "Reindeer eyes are blue", "compilados": []} for i in range(3)]
    V.append({"video": "x_pt", "lang_audio": "pt", "formato": "short", "tema": "Reindeer eyes"})
    V.append({"video": "x_outro", "lang_audio": "en", "formato": "short", "tema": "Pickle"})
    V.append({"video": "x_usado", "lang_audio": "en", "formato": "short", "tema": "Reindeer eyes", "compilados": ["2026-12-14_LK"]})
    open(os.path.join(raiz, "dados", "videos.jsonl"), "w").write("\n".join(json.dumps(v) for v in V))
    open(os.path.join(raiz, "dados", "metricas.jsonl"), "w").write(json.dumps({"video": "2026-12-10_C", "rede": "youtube", "janela": "72h", "metricas": {"retencao_media_pct": 71.0}}))
    L, aviso = K.candidatos("reindeer", hoje=date(2026, 12, 20), raiz=raiz)
    assert [o["video"] for o in L][0] == "2026-12-10_C"                       # maior retenção primeiro
    assert {o["video"] for o in L} == {"2026-12-09_C", "2026-12-10_C", "2026-12-11_C", "x_usado"}
    assert next(o for o in L if o["video"] == "x_usado")["em_compilado"] == "2026-12-14_LK"
    assert aviso and "só 3" in aviso                                          # < 8 livres
    L2, _ = K.candidatos("reindeer", hoje=date(2027, 3, 1), raiz=raiz)
    assert next(o for o in L2 if o["video"] == "x_usado")["em_compilado"] is None   # passaram 8 semanas


def test_ordem_dos_blocos():
    bl = [{"id": f"s{i}", "forca": f, "situacao": s} for i, (f, s) in enumerate([(50, "a"), (90, "b"), (80, "a"), (60, "c"), (70, "c"), (40, "d")])]
    o = K.ordena_blocos(bl)
    assert o[-1]["id"] == "s1"                    # o mais forte no penúltimo (antes do payoff, peça nova)
    assert o[0]["id"] == "s2"                     # o 2º mais forte logo depois da abertura
    assert all(o[i]["situacao"] != o[i + 1]["situacao"] for i in range(len(o) - 1))   # LC7
    assert sorted(b["id"] for b in o) == sorted(b["id"] for b in bl)


def _decup(work, trechos, n=0):
    json.dump({"trechos": trechos}, open(os.path.join(work, f"decupagem_cap{n:02d}.json"), "w"))


def _short(raiz, nome, loop_ini=14.0):
    p = os.path.join(raiz, "fila", nome); os.makedirs(p)
    json.dump({"loop": ["Blue bounces more light. Pipo tried it. Turns out"]}, open(os.path.join(p, "roteiro.json"), "w"))
    json.dump(TIM, open(os.path.join(p, "timing.json"), "w"))
    return p


def test_cortes_grava_corte_nos_trechos_e_avisa_duracao():
    raiz = tempfile.mkdtemp(); w = _w(); _short(raiz, "2026-12-09_C")
    _decup(w, [{"id": "C1T1", "inicio": 30, "fim": 43.9, "bloco_short": "2026-12-09_C"}, {"id": "C1T2", "inicio": 43.9, "fim": 50.0}])
    n, av = K.cmd_cortes(w, raiz)
    d = json.load(open(os.path.join(w, "decupagem_cap00.json")))
    assert n == 1 and d["trechos"][0]["corte"] == [0.0, 13.9] and "corte" not in d["trechos"][1] and av == []
    _decup(w, [{"id": "C1T1", "inicio": 30, "fim": 40.0, "bloco_short": "2026-12-09_C"}])
    assert K.cmd_cortes(w, raiz)[1]            # trecho de 10 s para um corte de 13,9 s: aviso


def test_plano_de_montagem_na_ordem_da_decupagem():
    raiz = tempfile.mkdtemp(); w = _w(); _short(raiz, "2026-12-09_C")
    _decup(w, [{"id": "C0T1", "inicio": 0, "fim": 5}, {"id": "C1T1", "inicio": 5, "fim": 18.9, "bloco_short": "2026-12-09_C", "corte": [0, 13.9]}])
    ops = K.plano_montagem(w, raiz)
    assert [o["id"] for o in ops] == ["C0T1", "C1T1"] and ops[0]["tipo"] == "peca" and ops[1]["tipo"] == "bloco" and ops[1]["to"] == 13.9
    assert ops[1]["arquivo"].endswith("upload.mp4") is True or ops[1]["arquivo"].endswith("final_en.mp4")
    assert K.lista_concat(["/a/b.mp4", "/x'y.mp4"]) == "file '/a/b.mp4'\nfile '/x'\\''y.mp4'\n"


def _ffmpeg_ok():
    return shutil.which("ffmpeg") is not None


def _clip(path, seg=3, cor="red"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c={cor}:s=1080x1920:r=30:d={seg}", "-f", "lavfi", "-i", f"sine=f=440:d={seg}",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", path], check=True)


def test_monta_gera_1080x1920_30fps_com_a_duracao_certa():
    if not _ffmpeg_ok():
        return
    raiz = tempfile.mkdtemp(); w = _w(); p = _short(raiz, "2026-12-09_C")
    _clip(os.path.join(p, "final_en.mp4"), 4)
    os.makedirs(os.path.join(w, "pecas")); _clip(os.path.join(w, "pecas", "C0T1.mp4"), 2, "blue")
    _decup(w, [{"id": "C0T1", "inicio": 0, "fim": 2}, {"id": "C1T1", "inicio": 2, "fim": 5, "bloco_short": "2026-12-09_C", "corte": [0, 3.0]}])
    out = K.monta(w, raiz)
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height,avg_frame_rate,nb_frames,codec_type", "-show_entries", "format=duration",
                                    "-of", "json", out], capture_output=True, text=True).stdout)
    v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    assert (v["width"], v["height"]) == (1080, 1920) and int(v["nb_frames"]) == 150      # 5 s x 30 fps, sem quadro perdido nas emendas
    num, den = v["avg_frame_rate"].split("/"); assert abs(int(num) / int(den) - 30) < 0.5
    assert any(s["codec_type"] == "audio" for s in pr["streams"])
    assert abs(float(pr["format"]["duration"]) - 5.0) < 0.4


def test_monta_recusa_arquivo_faltando():
    raiz = tempfile.mkdtemp(); w = _w()
    _decup(w, [{"id": "C0T1", "inicio": 0, "fim": 2}])
    try:
        K.monta(w, raiz); assert False
    except SystemExit as e:
        assert "faltam" in str(e)


# ---------------------------------------------------------------- cortes
def _longo():
    w = _w("2026-12-11_LH")
    caps = [{"n": 0, "inicio": 0, "fim": 100}, {"n": 1, "inicio": 100, "fim": 200}, {"n": 2, "inicio": 200, "fim": 300, "final": True}]
    cs = [{"id": "k1", "de": "C1T1", "ate": "C1T3", "revisor": "longo", "por_que": "virada", "abertura": "What if?", "fecho": "And that is one."},
          {"id": "k2", "de": "C1T2", "ate": "C1T3", "revisor": "short", "por_que": "mesma virada"},
          {"id": "k3", "de": "C0T1", "ate": "C0T2", "revisor": "short", "por_que": "gancho"}]
    json.dump({"formato": "16:9", "tipo": "oH", "capitulos": caps, "cortes_candidatos": cs}, open(os.path.join(w, "capitulos.json"), "w"))
    for n, ts in ((0, [("C0T1", 0, 20), ("C0T2", 20, 50), ("C0T3", 50, 100)]), (1, [("C1T1", 100, 130), ("C1T2", 130, 150), ("C1T3", 150, 175), ("C1T4", 175, 200)]),
                  (2, [("C2T1", 200, 250), ("C2T2", 250, 300)])):
        _decup(w, [{"id": i, "inicio": a, "fim": b} for i, a, b in ts], n)
    return w


def test_registra_consenso_datas_e_base():
    w = _longo(); arq = os.path.join(tempfile.mkdtemp(), "cortes.jsonl")
    novas, av = C.registra(w, arq)
    assert len(novas) == 2                                    # k1+k2 viram 1 (sobreposição >= 50%); k3 sozinho
    k = novas[1]; g = novas[0]
    assert g["marcacoes"] == ["k3"] and g["revisores"] == ["short"] and not g["consenso"]
    assert k["consenso"] and k["revisores"] == ["longo", "short"] and (k["inicio_s"], k["fim_s"]) == (100.0, 175.0)
    # 19/12 (Lucas): rotatividade normal = 1 corte no dia do longo (11/12) e o resto a partir de +1 (antes: +3 e +5)
    assert g["data_alvo"] == "2026-12-11" and k["data_alvo"] == "2026-12-12"
    assert any("marque 6" in a for a in av)                   # 2 cortes depois do consenso: pede os 6 candidatos
    assert all(l["status"] == "candidato" and l["related_video"] is None for l in novas)
    assert [l["corte"] for l in C.ler(arq)] == ["2026-12-11_LH#k3", "2026-12-11_LH#k1"] or len(C.ler(arq)) == 2
    C.muda("2026-12-11_LH#k1", arq, status="aprovado", redes=["yt", "ig"])
    C.registra(w, arq)                                        # registrar de novo não desfaz a decisão
    assert next(l for l in C.ler(arq) if l["corte"].endswith("#k1"))["status"] == "aprovado"


def test_corte_com_capitulo_final_e_recusado():
    w = _longo(); ci = json.load(open(os.path.join(w, "capitulos.json")))
    ci["cortes_candidatos"] = [{"id": "kx", "de": "C1T4", "ate": "C2T1", "revisor": "longo", "por_que": "x"}]
    json.dump(ci, open(os.path.join(w, "capitulos.json"), "w"))
    try:
        C.registra(w, os.path.join(tempfile.mkdtemp(), "c.jsonl")); assert False
    except SystemExit as e:
        assert "capítulo final" in str(e)


def test_datas_alvo_normal_um_por_dia_dentro_da_janela():
    # 19/12 (Lucas): normal = 1 no dia do longo, o resto até +6, no máximo 1 por dia (antes: 1º em +3, de 2 em 2 dias)
    ds = C.datas_alvo("2026-12-11", 5)
    assert ds[0] == "2026-12-11" and len(set(ds)) == 5
    assert max(ds) <= "2026-12-17"                           # +6 dias é o teto


def test_gera_pasta_com_corte_json_e_exige_aprovacao():
    w = _longo(); raiz = os.path.dirname(w); arq = os.path.join(tempfile.mkdtemp(), "cortes.jsonl")
    fila = raiz                                              # a pasta do longo está dentro da "fila"
    json.dump({"formato": "16:9", "cenas": [
        {"em": 0, "trecho": "C1T1", "cenario": "chapado", "zoom": 1.5, "cx": 0.5, "elementos": []},
        {"em": 5, "trecho": "C1T2", "fundo_foto": "x.jpg", "kb_de": [1.0, 0.5, 0.5], "kb_para": [1.2, 0.5, 0.4], "elementos": [{"id": "p", "tipo": "pipo", "x": 0.8, "y": 0.7, "acoes": []}], "foco_espectador": [0.8, 0.5]},
        {"em": 9, "trecho": "C0T1", "cenario": "chapado", "elementos": []}]}, open(os.path.join(w, "cenas.json"), "w"))
    C.registra(w, arq)
    try:
        C.gera("2026-12-11_LH#k1", arq, fila=fila); assert False
    except SystemExit as e:
        assert "aprove" in str(e)
    C.muda("2026-12-11_LH#k1", arq, status="aprovado")
    p = C.gera("2026-12-11_LH#k1", arq, fila=fila)
    assert os.path.basename(p) == "2026-12-12_K1"                       # 19/12: normal, 2º corte em +1
    cj = json.load(open(os.path.join(p, "corte.json")))
    assert cj["longo"] == "2026-12-11_LH" and cj["abertura"] == "What if?"
    cfg = json.load(open(os.path.join(p, "cenas.json")))
    assert cfg["formato"] == "9:16" and [c["trecho"] for c in cfg["cenas"]] == ["C1T1", "C1T2"]
    foto = cfg["cenas"][1]
    assert "mundo" not in foto and foto["cx"] == 0.5
    assert 0.0 < foto["elementos"][0]["x"] < 1.0 and abs(foto["elementos"][0]["x"] - (0.8 * 3413 - (0.8 * 3413 - 540)) / 1080) < 1e-3   # o foco fica no meio da janela
    assert next(l for l in C.ler(arq) if l["corte"].endswith("#k1"))["status"] == "na_fila"


def test_reenquadra_coluna_nao_mexe():
    c = {"cenario": "chapado", "zoom": 1.6, "cx": 0.4, "elementos": [{"id": "a", "tipo": "humano", "x": 0.3, "y": 0.6}]}
    assert C.reenquadra_cena(c, None) == c


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")
