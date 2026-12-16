"""B2 (backlog 15/12): arquivo e textos por rede e dia do E-IDIOMA; fallback do IG/FB com a cama.
Rodar: python -I kit/testes/test_buffer_idioma.py
"""
import os, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import idioma  # noqa: E402

META = {"titulo": "EN title", "titulo_pt": "Título PT", "descricao": "EN desc", "descricao_pt": "Desc PT",
        "comentario_fixado": "EN pin", "comentario_fixado_pt": "Fixado PT", "comentario_fixado_pt_yt": "Fixado PT yt"}
PT, EN = "2026-12-14T12:07:00-03:00", "2026-12-16T12:07:00-03:00"      # blocos de 2 dias: 14-15 PT, 16-17 EN


def _pasta(com_yt=True):
    d = tempfile.mkdtemp()
    for n in ("upload.mp4", "upload_pt.mp4") + (("upload_pt_yt.mp4",) if com_yt else ()):
        open(os.path.join(d, n), "wb").write(b"x")
    return d


def test_arquivo_por_rede_e_dia():
    d = _pasta()
    assert idioma.arquivo_da_rede("youtube", EN, d) == "upload.mp4"
    assert idioma.arquivo_da_rede("youtube", PT, d) == "upload_pt_yt.mp4"          # dia PT: PT COM a cama
    assert idioma.arquivo_da_rede("youtube", PT, _pasta(False)) == "upload_pt.mp4"  # sem o arquivo com cama: o de sempre
    assert idioma.arquivo_da_rede("instagram", EN, d) == "upload_pt.mp4"            # E-MUSICA: IG/FB sem cama
    assert idioma.arquivo_da_rede("facebook", PT, d) == "upload_pt.mp4"
    assert idioma.arquivo_da_rede("instagram", EN, d, fallback=True) == "upload_pt_yt.mp4"   # fallback: PT COM a cama
    assert idioma.arquivo_da_rede("facebook", EN, _pasta(False), fallback=True) == "upload_pt.mp4"
    assert idioma.arquivo_da_rede("youtube", EN) == "upload.mp4" and idioma.arquivo_da_rede("instagram", EN) == "upload_pt.mp4"


def test_textos_por_rede_e_dia():
    assert idioma.textos_da_rede(META, "youtube", EN) == ("EN title", "EN desc", "EN pin")
    assert idioma.textos_da_rede(META, "youtube", PT) == ("Título PT", "Desc PT", "Fixado PT yt")
    assert idioma.textos_da_rede(META, "instagram", EN) == ("Título PT", "Desc PT", "Fixado PT")
    assert idioma.textos_da_rede({"titulo": "T", "descricao": "D"}, "instagram", EN)[:2] == ("T", "D")   # sem _pt: cai no EN


if __name__ == "__main__":
    for k, v in list(globals().items()):
        if k.startswith("test_"):
            v(); print("ok", k)
