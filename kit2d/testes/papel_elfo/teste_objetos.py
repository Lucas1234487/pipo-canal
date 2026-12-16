"""Teste: os objetos do papel_elfo desenham sem erro (cairo) e devolvem a caixa 'corpo'; estao registrados no papel_recortado e tem base de sombra quando apoiados."""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, "..", ".."), os.path.join(AQUI, "..", "..", "estilos")]
import cairo
from estilos import papel_elfo as PE, papel_recortado as PR

for nome, fn in PE.OBJETOS.items():
    assert nome in PR.OBJETOS, nome
    for st in ({}, {"binoculo": True}, {"deitado": True}, {"u": 0.5, "anjo": 0.6}):
        sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
        ctx = cairo.Context(sf); ctx.translate(540, 1000)
        r = fn(ctx, st, 0.0, None, 7)
        assert r and "corpo" in r and r["corpo"][2] > r["corpo"][0], nome
for nome in ("elfo_papel", "bandeja_farinha", "mesa_centro_papel", "estante_papel", "sofa_papel"):
    assert nome in PR.BASE_SOMBRA, nome
print("OK papel_elfo:", len(PE.OBJETOS), "objetos")
