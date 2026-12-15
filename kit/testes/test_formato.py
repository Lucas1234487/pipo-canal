"""Motor 16:9 (09/12; docs/sistema/longos/motor_16x9.md): formato.py, câmera mundo != tela, zonas, render por capítulo.
Os shorts (9:16) ficam como sempre: o teste de regressão renderiza uma cena em 9:16 num subprocesso e confere o tamanho e o events.json sem campos novos.
Rodar: python -m pytest -q kit/testes   (os testes que desenham precisam de pycairo e são pulados sem ele)"""
import json, os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
KIT2D = os.path.join(AQUI, "..", "..", "kit2d")
RENDER = os.path.join(KIT2D, "render2d.py")


def _formato(env_fmt):
    """Importa kit2d/formato.py num processo novo com PIPO_FORMATO = env_fmt e devolve (FORMATO, TW, TH, ky coluna, escala coluna, escala largo)."""
    cod = ("import sys; sys.path.insert(0, %r); import formato as F; import json; "
           "print(json.dumps([F.FORMATO, F.TW, F.TH, round(F.ky('coluna'), 4), round(F.escala_base('coluna'), 4), round(F.escala_base('largo'), 4)]))" % KIT2D)
    env = dict(os.environ)
    env.pop("PIPO_FORMATO", None)
    if env_fmt:
        env["PIPO_FORMATO"] = env_fmt
    return json.loads(subprocess.run([sys.executable, "-I", "-c", cod], capture_output=True, text=True, env=env, check=True).stdout)


def test_padrao_e_9x16_identico_ao_motor_antigo():
    f = _formato(None)
    assert f == ["9:16", 1080, 1920, 1.0, 1.0, 1.0]       # tela = mundo, escala de base 1, ky 1: nada muda nos shorts


def test_16x9_tela_e_escalas():
    f = _formato("16:9")
    assert f[:3] == ["16:9", 1920, 1080]
    assert abs(f[4] - 1920 / 1080) < 1e-3                 # coluna 1080 -> tela 1920: 1,778
    assert abs(f[5] - 0.5625) < 1e-3                      # mundo largo 3413x1920 -> 1920x1080: 0,5625
    assert abs(f[3] - 1920 * (1920 / 1080) / 1080) < 1e-3  # 3,16: a coluna mostra só 607 de 1920 px na vertical


def test_mundo_da_cena():
    sys.path.insert(0, KIT2D)
    import importlib, formato as F
    os.environ["PIPO_FORMATO"] = "16:9"; F._recalcula()
    try:
        assert F.mundo_da_cena({}) == "coluna"
        assert F.mundo_da_cena({"fundo_foto": "x.jpg"}) == "largo"
        assert F.mundo_da_cena({"fundo_foto": "x.jpg", "mundo": "coluna"}) == "coluna"
        assert F.mundo_dims("largo") == (3413, 1920)
        try:
            F.mundo_da_cena({"mundo": "xyz"}); assert False
        except SystemExit:
            pass
        os.environ["PIPO_FORMATO"] = "9:16"; F._recalcula()
        assert F.mundo_da_cena({"fundo_foto": "x.jpg"}) == "coluna"     # no short a foto continua na coluna
    finally:
        os.environ.pop("PIPO_FORMATO", None); F._recalcula()


def test_zonas_do_16x9():
    sys.path.insert(0, KIT2D)
    import formato as F
    z = F.ZONAS["16:9"]
    assert z["legenda"] == {"y0": 0.80, "y1": 0.93, "fonte": 64, "larg": 0.70}
    assert z["texto"]["x0"] == 0.05 and z["texto"]["y1"] == 0.78 and z["pilula_y"] == 0.10
    assert F.ZONAS["9:16"]["legenda"]["y0"] == 0.60


def _tem_cairo():
    try:
        import cairo, numpy, PIL  # noqa: F401
        return True
    except ImportError:
        return False


def _work(formato, extra=None):
    """WORK mínimo: 2 cenas (humano num cenário existente + foto), narração falsa de 4 s."""
    from PIL import Image
    w = tempfile.mkdtemp(prefix="fmt_")
    Image.new("RGB", (1600, 900), (40, 90, 160)).save(os.path.join(w, "foto.jpg"))
    cfg = {"paleta": "noite", "cenas": [
        {"em": 0, "cenario": "chapado", "zoom": 1.2, "cx": 0.5, "cy": 0.5, "elementos": [{"id": "p", "tipo": "pipo", "x": 0.5, "y": 0.6, "escala": 0.4, "acoes": []}]},
        {"em": 2.0, "fundo_foto": os.path.join(w, "foto.jpg"), "elementos": [{"id": "p", "tipo": "pipo", "x": 0.5, "y": 0.7, "escala": 0.5, "acoes": []}]}]}
    if formato:
        cfg["formato"] = formato
    json.dump(cfg, open(os.path.join(w, "cenas.json"), "w"))
    json.dump({"lines": [{"i": 0, "text": "oi", "start": 0.1, "dur": 3.0, "words": [["oi", 0.1, 0.3]]}], "total": 4.0, "aud": w, "voz": "x", "lang": "en"},
              open(os.path.join(w, "timing.json"), "w"))
    return w


def _render(w, *args):
    env = dict(os.environ, PIPO_JOBS="1", PIPO_LANG="en"); env.pop("PIPO_FORMATO", None)
    return subprocess.run([sys.executable, RENDER, w] + list(args), capture_output=True, text=True, env=env, timeout=240)


def test_render_16x9_tamanho_e_trecho_retomavel():
    if not _tem_cairo():
        return
    from PIL import Image
    w = _work("16:9")
    r = _render(w, "--de", "0", "--ate", "1")
    assert r.returncode == 0, r.stderr[-400:]
    assert Image.open(os.path.join(w, "frames", "f0001.png")).size == (1920, 1080)
    n1 = len(os.listdir(os.path.join(w, "frames")))
    r2 = _render(w, "--de", "0", "--ate", "1")           # retomável: não refaz o que existe
    assert "0 quadros novos" in r2.stdout
    assert _render(w, "--fecha").returncode != 0         # faltam quadros: recusa
    r3 = _render(w, "--de", "1", "--ate", "5")
    assert r3.returncode == 0, r3.stderr[-400:]
    r4 = _render(w, "--fecha")
    assert r4.returncode == 0, r4.stdout[-400:] + r4.stderr[-400:]
    ev = json.load(open(os.path.join(w, "events.json")))
    assert ev["formato"] == "16:9" and ev["tela"] == [1920, 1080]
    assert os.path.exists(os.path.join(w, "qa_scene.json"))
    assert len(os.listdir(os.path.join(w, "frames"))) > n1


def test_render_9x16_nao_muda():
    if not _tem_cairo():
        return
    from PIL import Image
    w = _work(None)
    r = _render(w, "--quadros", "1,70")
    assert r.returncode == 0, r.stderr[-400:]
    assert Image.open(os.path.join(w, "prev", "p0001.png")).size == (1080, 1920)
    assert Image.open(os.path.join(w, "prev", "p0070.png")).size == (1080, 1920)
    r = _render(w)       # render inteiro: events.json sem os campos novos
    assert r.returncode == 0, r.stderr[-400:]
    ev = json.load(open(os.path.join(w, "events.json")))
    assert "formato" not in ev and "tela" not in ev


def test_foto_nitida_16x9_sem_desfoque():
    """fundo_foto com "nitida": a foto inteira, sem camada desfocada (longo: o preparo 1920x1080 ja esta na imagem)."""
    if not _tem_cairo():
        return
    from PIL import Image
    w = _work("16:9")
    im = Image.new("RGB", (1920, 1080), (0, 0, 0))
    for x in range(0, 1920, 16):                           # listras de 8 px: o desfoque (raio ~17 px) as apagaria
        for y in range(900, 1080):
            for k in range(8):
                im.putpixel((x + k, y), (255, 255, 255))
    im.save(os.path.join(w, "foto.jpg"), quality=98)
    cfg = json.load(open(os.path.join(w, "cenas.json")))
    cfg["cenas"][1].update(nitida=True, parallax=False, vinheta=0, estilo="real")
    cfg["cenas"][1]["elementos"] = []
    json.dump(cfg, open(os.path.join(w, "cenas.json"), "w"))
    assert _render(w, "--quadros", "100").returncode == 0
    q = Image.open(os.path.join(w, "prev", "p0100.png")).convert("L").crop((600, 1040, 1300, 1075))
    px = list(q.getdata())
    assert max(px) - min(px) > 150, "listras borradas: a foto saiu desfocada"


def test_qa_acusa_camera_fora_do_mundo_no_16x9():
    if not _tem_cairo():
        return
    w = _work("16:9")
    cfg = json.load(open(os.path.join(w, "cenas.json")))
    cfg["cenas"][0]["zoom"] = 0.8                          # coluna com zoom < 1: laterais vazias
    json.dump(cfg, open(os.path.join(w, "cenas.json"), "w"))
    assert _render(w).returncode == 0
    qa = json.load(open(os.path.join(w, "qa_scene.json")))
    assert any(i["tipo"] == "camera_fora_do_mundo" for i in qa["issues"])


if __name__ == "__main__":
    fs = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for f in fs:
        f(); print("ok", f.__name__)
    print(len(fs), "testes ok")
