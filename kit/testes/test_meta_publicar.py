"""D1 (18/12): kit/meta_publicar.py com HTTP simulado, sem rede. Rodar: python -I kit/testes/test_meta_publicar.py"""
import json, os, sys, tempfile
from datetime import datetime

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import meta_publicar as mp  # noqa: E402

os.environ["PIPO_IG_USER_ID"] = "IG1"
AGORA = datetime.fromisoformat("2026-12-19T19:00:00-03:00")


def pasta(ag=None, horario="2026-12-19T18:06:00-03:00", videos=("upload_pt.mp4", "upload_pt_yt.mp4")):
    d = tempfile.mkdtemp()
    meta = {"titulo_pt": "Foi a Coca-Cola?", "descricao_pt": "Papai Noel de vermelho. #PipoPop", "comentario_fixado_pt": "E você, sabia?",
            "titulo": "EN", "descricao": "EN desc", "horario_ig_fb": horario}
    json.dump(meta, open(os.path.join(d, "meta.json"), "w"))
    if ag is not None:
        json.dump(ag, open(os.path.join(d, "agendado.json"), "w"))
    for v in videos:
        open(os.path.join(d, v), "wb").write(b"mp4" * 10)
    return d


class Graph:
    def __init__(s, status=("IN_PROGRESS", "FINISHED"), cont=(200, {"id": "C9", "uri": "https://rupload.facebook.com/ig-api-upload/C9"}),
                 pub=(200, {"id": "M77"})):
        s.status, s.cont, s.pub, s.chamadas = list(status), cont, pub, []
    def __call__(s, metodo, caminho, dados=None, tok=None):
        s.chamadas.append((metodo, caminho, dados))
        if caminho == "/IG1/media":
            return s.cont
        if caminho == "/C9":
            return 200, {"status_code": s.status.pop(0)}
        if caminho == "/IG1/media_publish":
            return s.pub
        return 404, {}


def rup_ok(uri, corpo, tok=None):
    rup_ok.visto = (uri, len(corpo)); return 200, {"success": True}


def test_plano_usa_video_com_cama_e_textos_pt():
    ok, p = mp.plano(pasta({"ig_fb": {"publicado": False, "horario": "2026-12-19T18:06:00-03:00"}}), AGORA)
    assert ok and p["video"] == "upload_pt_yt.mp4" and p["legenda"].startswith("Foi a Coca-Cola?") and "EN" not in p["legenda"]
    assert p["comentario"] == "E você, sabia?"
    ok, p = mp.plano(pasta(videos=("upload_pt.mp4",)), AGORA)
    assert ok and p["video"] == "upload_pt.mp4"


def test_recusa_antes_da_hora_e_atraso_grande():
    ok, m = mp.plano(pasta(horario="2026-12-19T20:00:00-03:00"), AGORA)
    assert not ok and "não agenda" in m
    assert mp.plano(pasta(horario="2026-12-19T20:00:00-03:00"), AGORA, ja=True)[0]
    ok, m = mp.plano(pasta(horario="2026-12-16T18:06:00-03:00"), AGORA)
    assert not ok and "48 h" in m


def test_nunca_publica_duas_vezes():
    for ag in ({"ig_fb": {"publicado": True}},
               {"ig_fb": {"publicado": False, "via": "buffer_fallback", "ids": {"instagram": "b1", "facebook": "b2"}}},
               {"ig_fb": {"instagram": "1798", "instagram_via": "api_meta, sem música"}},
               {"ig_fb": {"instagram": "programado no Business Suite"}},
               {"ig": "x"}):
        ok, m = mp.plano(pasta(ag), AGORA)
        assert not ok, ag


def test_publica_registra_e_deixa_comentario_pendente():
    d = pasta({"ig_fb": {"publicado": False, "horario": "2026-12-19T18:06:00-03:00"}})
    ok, p = mp.plano(d, AGORA)
    g, dormidas = Graph(), []
    ok, mid = mp.publicar(d, p, http=g, rup=rup_ok, dormir=dormidas.append)
    assert ok and mid == "M77" and dormidas == [10]
    cria = g.chamadas[0]
    assert cria[1] == "/IG1/media" and cria[2]["media_type"] == "REELS" and cria[2]["upload_type"] == "resumable"
    assert g.chamadas[-1] == ("POST", "/IG1/media_publish", {"creation_id": "C9"}) and rup_ok.visto[1] == 30
    pend = os.path.join(tempfile.mkdtemp(), "p.json"); json.dump([], open(pend, "w"))
    mp.registrar(d, p, mid, AGORA, pend)
    ag = json.load(open(os.path.join(d, "agendado.json")))
    assert ag["ig_fb"]["instagram"] == "M77" and ag["ig_fb"]["instagram_via"].startswith("api_meta") and ag["ig_fb"]["publicado"] is False   # FB segue para a janela
    L = json.load(open(pend))
    assert L[0]["media_id"] == "M77" and L[0]["feito"] is False and L[0]["comentario"] == "E você, sabia?"
    assert not mp.plano(d, AGORA)[0]   # depois de registrar, não publica de novo


def test_erros_nao_publicam():
    d = pasta(); ok, p = mp.plano(d, AGORA)
    g = Graph(cont=(400, {"error": {"code": 10, "message": "Application does not have permission"}}))
    ok, e = mp.publicar(d, p, http=g, rup=rup_ok, dormir=lambda s: None)
    assert not ok and e.startswith("contêiner: 10") and len(g.chamadas) == 1
    g = Graph(status=("ERROR",))
    ok, e = mp.publicar(d, p, http=g, rup=rup_ok, dormir=lambda s: None)
    assert not ok and "processamento" in e and not any(c[1].endswith("media_publish") for c in g.chamadas)
    g = Graph(status=("IN_PROGRESS",) * 100)
    ok, e = mp.publicar(d, p, http=g, rup=rup_ok, dormir=lambda s: None, espera_max=30)
    assert not ok and "demorou" in e
    ok, e = mp.publicar(d, p, http=Graph(), rup=lambda u, c, t=None: (500, {"error": {"code": 1, "message": "x"}}), dormir=lambda s: None)
    assert not ok and e.startswith("upload")


def test_pendentes_em_ordem_de_horario():
    raiz = tempfile.mkdtemp()
    for nome, h in (("2026-12-19_H", "2026-12-19T12:13:00-03:00"), ("2026-12-19_C", "2026-12-19T18:06:00-03:00"), ("2026-12-19_M", "2026-12-19T08:37:00-03:00")):
        d = pasta(horario=h); os.rename(d, os.path.join(raiz, nome))
    os.makedirs(os.path.join(raiz, "_lixo"))
    assert [n for n, _, _ in mp.pendentes(raiz, AGORA)] == ["2026-12-19_M", "2026-12-19_H", "2026-12-19_C"]


if __name__ == "__main__":
    for k, f in list(globals().items()):
        if k.startswith("test_"):
            f()
    print("ok")
