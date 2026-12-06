"""Folha de modelos do H 06/12: tudo na MESMA escala (326 px = 1 m) em fila vertical de referencia, com regua de metros. Uso: python3 folha_modelos.py <saida.jpg>"""
import sys, os, math
sys.path.insert(0, "/home/claude/pipo-canal/kit2d")
import cairo
import estilos.neon_cinema
from estilos import neon_lugares as NL, acessorios as ACC
import biblioteca as B, bicho
from PIL import Image
S = 0.62                     # reducao da folha (1 m = 326*S px)
Wd, Hd = 2100, 1060
GY = 900
out = sys.argv[1] if len(sys.argv) > 1 else "folha_modelos.png"
sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, Wd, Hd); ctx = cairo.Context(sf)
ctx.set_source_rgb(0.06, 0.03, 0.12); ctx.paint()
ctx.select_font_face("Inter", 0, 1)
def txt(s, x, y, sz=18, cor=(0.8, 0.95, 1)):
    ctx.set_font_size(sz); ctx.set_source_rgb(*cor); ctx.move_to(x, y); ctx.show_text(s)
txt("FOLHA DE MODELOS H 06/12 (escala unica: 326 px = 1 m; Bia 1,65 m < Papai Noel 1,80 m < arvore 2,0 m; gato 0,28 m; Pipo ~1/4 da Bia)", 20, 30, 20, (1, 0.4, 0.9))
ctx.set_line_width(1)
for i in range(0, 23):               # regua de 10 em 10 cm
    y = GY - i * 0.1 * 326 * S
    ctx.set_source_rgba(0, 0.9, 1, 0.9 if i % 10 == 0 else 0.25); ctx.move_to(20, y); ctx.line_to(Wd - 20, y if i % 10 == 0 else y); ctx.set_dash([4, 6] if i % 10 else []); ctx.stroke()
    if i % 5 == 0:
        txt(f"{i / 10:.1f} m", 22, y - 3, 14)
ctx.set_dash([])
ctx.set_source_rgba(1, 0.17, 0.84, 1); ctx.move_to(20, GY); ctx.line_to(Wd - 20, GY); ctx.set_line_width(3); ctx.stroke()
_n = [0]
def item(fn, x, base_local, esc, label, sub=""):
    _n[0] += 1; off = 0 if _n[0] % 2 else 44
    ctx.save(); ctx.translate(x, GY - base_local * esc * S); ctx.scale(esc * S, esc * S)
    fn(ctx); ctx.restore()
    txt(label, x - 50, GY + 24 + off, 15); txt(sub, x - 50, GY + 42 + off, 13, (0.7, 0.7, 0.8))
hum = dict(idade="adulto", corpo="curvilineo", cabelo="longo", cabelo_cor="castanho_escuro", pele="media", roupa="#E0457B", calca="#2B3A67", sapato="#F2F2F2", expressao="surpreso", olhar="camera")
item(lambda c: B.desenha_humano(c, dict(hum, pose="em_pe"), 0.5, 1), 150, 338, 0.80, "Bia em pe", "1,65 m = 538 px")
item(lambda c: B.desenha_humano(c, dict(hum, pose="sentado", assento=False), 0.5, 1), 330, 338, 0.80, "Bia sentada", "sem banco")
item(lambda c: NL.noel(c, {}, 1.0, None, 1), 520, 0, 1.0, "Papai Noel", "1,80 m = 587 px")
item(lambda c: NL.arvore(c, {}, 1.0, None, 1), 740, 0, 1.0, "Arvore", "2,0 m = 652 px")
item(lambda c: NL.sofa(c, {}, 1.0, None, 1), 1000, 0, 1.0, "Sofa", "encosto 0,9 m; vao 60 px")
item(lambda c: NL.abajur(c, {}, 1.0, None, 1), 1260, 0, 1.0, "Abajur de chao", "1,5 m")
item(lambda c: NL.rack(c, {"chaves": 1}, 1.0, None, 1), 1450, 0, 1.0, "Rack + chaves", "0,58 m")
G = dict(especie="gato", vista="frente", cor="#9AA3B8", cor2="#F2F2F8", olhar="dir")
item(lambda c: bicho.desenha_bicho(c, dict(G, expressao="neutro", pose="parado"), 0.5, None, 1), 1730, 205, 0.22, "Gato parado", "0,28 m = 92 px")
item(lambda c: bicho.desenha_bicho(c, dict(G, expressao="assustado", pose="agachado"), 0.5, None, 1), 1830, 205, 0.22, "Gato chiando", "agachado")
def pipo_(c, forma=None):
    st = dict(forma=forma) if forma else {}
    B.desenha_pipo(c, st, 0.5, 1); ACC.desenhar(c, "oculos_3d", ACC.ancora_pipo(st, 0.5), 1.0)
item(lambda c: pipo_(c), 1930, 285, 0.20, "Pipo espiga", "131 px, oculos 3D")
item(lambda c: pipo_(c, "pipoca"), 2030, 205, 0.20, "Pipoca", "")
item(lambda c: NL.bota(c, {}, 1.0, None, 1), 1590, 0, 1.0, "Bota", "")
item(lambda c: NL.gorro(c, {}, 1.0, None, 1), 1660, 0, 1.0, "Gorro", "")
item(lambda c: NL.caminha(c, {}, 1.0, None, 1), 1340, 0, 1.0, "Caminha", "0,5 m")
sf.write_to_png(out + ".png"); Image.open(out + ".png").convert("RGB").save(out, quality=88); os.remove(out + ".png")
print("folha:", out)
