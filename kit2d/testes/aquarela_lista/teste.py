"""Os 4 adereços de aquarela_lista.py desenham sem erro em todos os modos (cairo) e devolvem caixa."""
import os, sys
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")]
import cairo
from estilos import carregar
carregar("aquarela")
from estilos import aquarela_lista as L
casos = [("geladeira_aq", {}), ("caixas4_aq", {"n": 2.5}), ("guardanapo_aq", {"escreve": 0.5})] + [("lista_aq", {"modo": m}) for m in ("longa", "rolo", "aberta", "dobrada", "detalhe")]
for nome, st in casos:
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1200, 1200); ctx = cairo.Context(s); ctx.translate(600, 700)
    cx = L.OBJETOS[nome](ctx, st, 1.0, {}, 7)
    assert cx and len(cx["corpo"]) == 4, nome
print("PASSOU aquarela_lista:", len(casos), "desenhos")
