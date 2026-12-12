"""Teste do aquarela_solsticio: cada lugar novo desenha um quadro 1080x1920 sem erro e cada objeto novo devolve uma caixa. Uso: python3 teste.py"""
import os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "kit2d"))
import cairo
import estilos.aquarela as A
from estilos import aquarela_solsticio as SO

for lugar, fn in SO.FUNDOS.items():
    assert A.LA.tipo(lugar) == lugar, lugar
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); ctx = cairo.Context(s)
    fn(ctx, 1.0, {"lugar": lugar})
    assert A.LA.frente(ctx, 1.0, {"lugar": lugar}) is True
for nome, fn in SO.OBJETOS.items():
    assert nome in A.OBJETOS, nome
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1400, 1400); ctx = cairo.Context(s); ctx.translate(700, 1000)
    r = fn(ctx, {"foco": 12, "lua": 1, "rasga": 0.5, "corda": 1, "toca": 1, "texto": "SOLSTICE = DARKEST EVENING"}, 0.5, None, 1)
    assert r and "corpo" in r, nome
print("PASSOU aquarela_solsticio:", len(SO.FUNDOS), "lugares,", len(SO.OBJETOS), "objetos")
