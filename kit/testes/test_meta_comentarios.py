"""B6 (backlog 15/12): kit/meta_comentarios.py com HTTP simulado. Rodar: python -I kit/testes/test_meta_comentarios.py"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import meta_comentarios as mc  # noqa: E402


class Fake:
    def __init__(s, resp=(200, {"id": "c1"})): s.resp, s.chamadas = resp, []
    def __call__(s, metodo, caminho, dados=None, tok=None):
        s.chamadas.append((metodo, caminho, dados)); return s.resp


def test_comentar_e_responder_usam_o_endpoint_certo():
    h = Fake()
    assert mc.comentar("instagram", "M1", "E aí?", h) == (True, "c1") and h.chamadas[-1][:2] == ("POST", "/M1/comments")
    mc.responder("instagram", "C1", "valeu", h); assert h.chamadas[-1][1] == "/C1/replies"
    mc.responder("facebook", "C2", "valeu", h); assert h.chamadas[-1][1] == "/C2/comments"
    assert mc.listar("instagram", "M1", Fake((200, {"data": [{"id": "1"}]})))[1] == [{"id": "1"}]


def test_erro_da_api_nao_vaza_e_texto_vazio_nao_chama():
    h = Fake((400, {"error": {"code": 190, "message": "Error validating access token: Session has expired"}}))
    ok, e = mc.comentar("facebook", "P1", "oi", h)
    assert not ok and e.startswith("190")
    h2 = Fake(); assert mc.comentar("instagram", "M1", "  ", h2)[0] is False and not h2.chamadas


def test_pendentes_so_com_id_e_marca_feito():
    L = [{"rede": "instagram", "comentario": "a", "feito": False, "media_id": "M1"},
         {"rede": "facebook", "comentario": "b", "feito": False},                          # sem id: Chrome
         {"rede": "youtube", "comentario": "c", "feito": False, "media_id": "Y"},          # outra rede
         {"rede": "instagram", "comentario": "d", "feito": True, "media_id": "M2"},        # já feito
         {"rede": "instagram", "comentario": "e", "feito": False, "media_id": "M3", "descartado": "antigo"}]
    h = Fake()
    assert mc.aplicar_pendentes(L, h, aplicar=False) == ([0], [1], []) and not h.chamadas   # simulação não chama a API
    f, s, e = mc.aplicar_pendentes(L, h, aplicar=True)
    assert f == [0] and L[0]["feito"] is True and L[0]["via"] == "api_meta" and L[0]["comentario_id"] == "c1" and len(h.chamadas) == 1
    L2 = [{"rede": "facebook", "comentario": "x", "feito": False, "post_id": "P"}]
    f, s, e = mc.aplicar_pendentes(L2, Fake((400, {"error": {"code": 200, "message": "perm"}})), aplicar=True)
    assert not f and e and L2[0]["feito"] is False


if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"):
            v(); print("ok", k)
