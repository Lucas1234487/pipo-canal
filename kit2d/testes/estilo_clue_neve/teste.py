"""clue_neve: a vista da janela (a pista) tem de ser idêntica às 20h e às 21h depois que a neve para; antes disso caem flocos."""
import os, sys
import cairo
sys.path[:0] = [os.path.join(os.path.dirname(__file__), "..", ".."), os.path.join(os.path.dirname(__file__), "..", "..", "..", "kit")]
import estilos

M = estilos.carregar("clue_neve")


def quadro(t, **cena):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s)
    M.fundo(c, t, dict(lugar="janela", **cena)); s.flush()
    return bytes(s.get_data())


assert quadro(5.0, neve_ate=4.0) == quadro(37.0), "a janela das 20h difere da das 21h"
assert quadro(3.0, neve_ate=4.0) != quadro(3.0), "sem flocos antes de a neve parar"
assert {"torta", "relogio_caso", "lupa_caso"} <= set(M.OBJETOS)
print("ok clue_neve")
