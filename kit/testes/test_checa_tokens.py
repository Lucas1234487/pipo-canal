"""B3 (backlog 15/12): kit/checa_tokens.py com HTTP simulado. Rodar: python -I kit/testes/test_checa_tokens.py"""
import json, os, sys, tempfile, time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import checa_tokens as ct  # noqa: E402


def _dir(yt=None, meta=None, idade_dias=0):
    d = tempfile.mkdtemp()
    if yt is not None:
        p = os.path.join(d, "yt_token.json"); json.dump(yt, open(p, "w"))
        os.utime(p, (time.time() - idade_dias * 86400,) * 2)
    if meta is not None:
        open(os.path.join(d, "meta_token"), "w").write(meta)
    return d


YT = {"refresh_token": "r", "client_id": "c", "client_secret": "s"}


def test_youtube_ok_vencido_e_velho():
    assert ct.roda(_dir(yt=YT), lambda u, d=None: (200, {"access_token": "a"}))[0][1] == "ok"
    r = ct.roda(_dir(yt=YT), lambda u, d=None: (400, {"error": "invalid_grant"}))[0]
    assert r[1] == "falha" and "invalid_grant" in r[2] and "refazer o login" in r[2]
    r = ct.roda(_dir(yt=YT, idade_dias=6.5), lambda u, d=None: (200, {"access_token": "a"}))[0]
    assert r[1] == "aviso" and "7" in r[2]
    assert ct.roda(_dir(yt={"refresh_token": "r"}), lambda u, d=None: (200, {}))[0][1] == "falha"


def test_youtube_escopo_analytics():
    com = lambda u, d=None: (200, {"access_token": "a", "scope": "x https://www.googleapis.com/auth/yt-analytics.readonly"})
    sem = lambda u, d=None: (200, {"access_token": "a", "scope": "https://www.googleapis.com/auth/youtube.force-ssl"})
    assert ct.roda(_dir(yt=YT), com)[0][1] == "ok"
    r = ct.roda(_dir(yt=YT), sem)[0]
    assert r[1] == "falha" and "yt-analytics.readonly" in r[2] and ct.codigo([("youtube",) + r[1:]]) == 1


def test_meta_valido_vencido_e_perto():
    agora = 1_800_000_000
    ok = lambda u, d=None: (200, {"data": {"is_valid": True, "expires_at": agora + 40 * 86400}})
    perto = lambda u, d=None: (200, {"data": {"is_valid": True, "expires_at": agora + 1 * 86400}})
    ruim = lambda u, d=None: (400, {"data": {"is_valid": False, "error": {"message": "Session has expired"}}})
    assert ct.roda(_dir(meta="tok"), ok, agora)[0][1] == "ok"
    assert ct.roda(_dir(meta="tok"), perto, agora)[0][1] == "aviso"
    r = ct.roda(_dir(meta="tok"), ruim, agora)[0]
    assert r[1] == "falha" and "expired" in r[2]


def test_codigo_de_saida_e_sem_token_no_pc():
    assert ct.codigo(ct.roda(_dir())) == 2                                              # sem arquivos: não se aplica
    assert ct.codigo([("youtube", "ok", "x"), ("meta", "ok", "y")]) == 0
    assert ct.codigo([("youtube", "falha", "x")]) == 1
    assert ct.codigo([("meta", "aviso", "Meta: token vence em 1.0 dias")]) == 1
    assert ct.codigo([("youtube", "aviso", "sem rede para testar")]) == 0               # sem rede não acorda o Lucas


def test_nunca_imprime_o_token():
    res = ct.roda(_dir(meta="SEGREDO123"), lambda u, d=None: (400, {"data": {"is_valid": False, "error": {"message": "x"}}}))
    assert "SEGREDO123" not in json.dumps(res)


if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"):
            v(); print("ok", k)
