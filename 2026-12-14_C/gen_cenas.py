"""cenas.json do 2026-12-14_C (clue-01 parte 2, a solução). Mesmas peças da parte 1; deriva de decupagem.json T1..T7."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
import decupagem as D

W, H = 1080, 1920
TM = json.load(open(f"{HERE}/timing.json"))
L = TM["lines"]
T = [0.0] + [round(L[i]["start"] - 0.04, 2) for i in range(1, len(L))] + [round(TM["total"], 2)]   # 1 trecho por fala
FIM = T[-1]

E_P = D.escala_motor(0.32, "frente", "pipo")
def eh(esc, plano="meio"):
    return D.escala_motor(esc, plano)


class Cena:
    def __init__(s, i, lugar, z=1.0, cx=0.5, cy=0.5, para=None, **kw):
        s.i, s.t0, s.t1 = i, T[i], T[i + 1]
        s.z, s.cx, s.cy = z, cx, cy
        s.d = dict(em=s.t0, cenario="chapado", lugar=lugar, zoom=z, cx=cx, cy=cy, deriva=0.0, elementos=[], liga_com=L[i]["text"] if "text" in L[i] else lugar, **kw)
        if para:
            z2, cx2, cy2 = para
            dur = round(s.t1 - s.t0, 2)
            s.d["acoes"] = [{"em": s.t0, "faz": "zoom", "para": z2, "dur": dur}, {"em": s.t0, "faz": "pan", "para": [cx2, cy2], "dur": dur}]

    def m(s, sx, sy):
        return round(s.cx + (sx - 0.5) / s.z, 4), round(s.cy + (sy - 0.5) / s.z, 4)

    def add(s, el, camada="meio"):
        el.setdefault("camada", camada)
        s.d["elementos"].append(el)
        return el

    def hum(s, id, sx, sy, e, acoes=None, **kw):
        x, y = s.m(sx, sy)
        return s.add(dict(id=id, tipo="humano", x=x, y=round(y - 338 * e / H, 4), escala=e, acoes=acoes or [], **kw))

    def obj(s, id, tipo, sx, sy, e=1.0, camada="meio", **kw):
        x, y = s.m(sx, sy)
        return s.add(dict(id=id, tipo=tipo, x=x, y=y, escala=e, **kw), camada)

    def pipo(s, sx, sy, acoes=None, forma=None, e=E_P, **kw):
        x, y = s.m(sx, sy)
        d = dict(id="pipo", tipo="pipo", x=x, y=round(y - (200 if forma else 285) * e / H, 4), escala=e, acoes=acoes or [], **kw)
        if forma:
            d["forma"] = forma
        return s.add(d, "topo")

    def txt(s, id, en, pt, sy, tam, cor="#FFD23F", sx=0.5, em=None, som="pop2", **kw):
        x, y = s.m(sx, sy)
        d = dict(id=id, tipo="texto", x=x, y=y, texto={"en": en, "pt": pt}, tam=round(tam / s.z), cor=cor, pode_sobrepor=True,
                 max_w=round(940 / s.z), **kw)
        if em is not None:
            d["acoes"] = [{"em": em, "faz": "entra", "jeito": "pop", **({"som": som} if som else {})}]
        return s.add(d, "topo")


VOVO = dict(preset="vovo_turbo", oculos=False, faixa=None, manga="longa", roupa="#C8323A", avental="#F4EBDC", calca="#4A3A5C")
MARCO = dict(preset="gala", brilho=False, roupa="#2E6B4A", calca="#5A3B22")
TESS = dict(preset="influencer", segura=None, brilho=None, roupa="#E0A526", calca="#3F6FC8", manga="longa")
ELI = dict(preset="crush_ele", jaqueta=None, aura=None, brilho=None, roupa="#2747C9", calca="#6B7080")


LUPA = dict(segura="lupa", lupa_lado=-1)


def pipo_lupa(c, forma=None, sx=0.9, **kw):
    """Pipo no chão à direita com a lupa na mão."""
    c.pipo(sx, 0.95, forma=forma, olhar=kw.pop("olhar", "esq"), **LUPA, **kw)



C = []
Z4 = (2.2, 0.75, 0.42)     # zoom na pá com o capuz


def acao_zoom(c, z, cx, cy, dur):
    c.d["acoes"] = [{"em": c.t0, "faz": "zoom", "para": z, "dur": dur}, {"em": c.t0, "faz": "pan", "para": [cx, cy], "dur": dur}]


def pipo_w(c, x, y, e, forma=None, acoes=None, **kw):
    """Pipo com a lupa; (x, y) = pés em px de mundo."""
    d = dict(id="pipo", tipo="pipo", x=round(x / W, 4), y=round((y - (200 if forma else 285) * e) / H, 4), escala=round(e, 4),
             acoes=acoes or [], **LUPA, **kw)
    if forma:
        d["forma"] = forma
    return c.add(d, "topo")


def janela9(c, vovo=True, relogio=True):
    """A mesma janela da parte 1 às 21h: prato vazio só no parapeito; nada de neve caindo."""
    if vovo:
        c.hum("grandma", 0.14, 0.73, eh(0.95, "meio"), expressao="feliz", olhar="camera", pose="em_pe", **VOVO)
    if relogio:
        c.obj("relogio", "relogio_caso", 0.135, 0.33, 1.05, hora=9)
    c.d["elementos"].append(dict(id="torta", tipo="torta", x=0.5, y=0.621, escala=1.0, cheia=False, camada="meio"))


# T1: quadro 0 (o círculo sai da B e pula para a A)
c = Cena(0, "janela", para=(1.05, 0.5, 0.5)); C.append(c)
janela9(c)
TX = {"A": 0.3, "B": 0.5, "C": 0.7}
for q, cor in (("A", "#2EAD6B"), ("B", "#F28C28"), ("C", "#3A7BE0")):
    c.txt("tag_" + q, q, q, 0.672, 62, cor="#FFFFFF", sx=TX[q], fundo=cor)
c.txt("conflito", "YOU BLAMED TESS?", "CULPOU A TESS?", 0.116, 88)
bx, by = c.m(TX["B"], 0.672); ax, ay = c.m(TX["A"], 0.672)
c.add(dict(id="circulo", tipo="anel", x=bx, y=by, raio=64, escala=1.0, pode_sobrepor=True,
           acoes=[{"em": 1.4, "faz": "move", "para": [ax, ay], "dur": 0.3, "som": "whoosh"}]), "topo")
pipo_w(c, 930, 1367, E_P, olhar="esq", sobrancelha=1.0, palpebra=0.8, boca="sorriso")

# T2: a câmera entra pela janela
c = Cena(1, "janela"); C.append(c)
acao_zoom(c, 1.6, 0.6, 0.42, round(T[2] - T[1], 2))
janela9(c, vovo=False)
pipo_w(c, 908, 1350, E_P / 1.4, olhar="esq")

# T3: neve lisa, sem pegada (o foco da lupa varre)
c = Cena(2, "janela", z=1.6, cx=0.6, cy=0.42); C.append(c)
acao_zoom(c, 1.65, 0.6, 0.42, round(T[3] - T[2], 2))
janela9(c, vovo=False, relogio=False)
c.add(dict(id="foco", tipo="anel", luz=True, raio=88, x=430 / W, y=990 / H, escala=1.0, pode_sobrepor=True,
           acoes=[{"em": round(T[2] + 0.5, 2), "faz": "move", "para": [700 / W, 900 / H], "dur": 1.3},
                  {"em": round(T[2] + 2.0, 2), "faz": "move", "para": [480 / W, 1100 / H], "dur": 1.5}]), "meio")
pipo_w(c, 908, 1350, E_P / 1.4, olhar="esq", sobrancelha=1.1)
x, y = c.m(0.5, 0.118)
c.txt("faixa", "SNOW STOPPED 8:00\n0 FOOTPRINTS", "NEVE PAROU ÀS 20H\n0 PEGADAS", 0.15, 58, cor="#FFFFFF", fundo="#C0392B",
      em=round(T[2] + 0.2, 2), som="pop2")

# T4: a pá com o chapeuzinho de neve
c = Cena(3, "janela", z=1.65, cx=0.6, cy=0.42); C.append(c)
acao_zoom(c, Z4[0], Z4[1], Z4[2], 1.3)
c.d["acoes"] += [{"em": round(T[3] + 1.3, 2), "faz": "zoom", "para": 2.3, "dur": round(T[4] - T[3] - 1.3, 2)}]
janela9(c, vovo=False, relogio=False)
pipo_w(c, 908, 1350, E_P / 1.4, olhar="cima", sobrancelha=1.2, boca="o",
       acoes=[{"em": T[3], "faz": "move", "para": [1000 / W, round((1178 - 285 * E_P / 2.3) / H, 4)], "dur": 1.1},
              {"em": T[3], "faz": "escala", "para": round(E_P / 2.3, 4), "dur": 1.1},
              {"em": round(T[3] + 1.3, 2), "faz": "estoura", "som": "estouro"}])

# T5: lembrança 20h30, Marco na mesa com a torta
c = Cena(4, "cozinha_caso", z=1.3, cx=0.5, cy=0.56, para=(1.4, 0.5, 0.56), sepia=True); C.append(c)
e = eh(1.0)
mx, my = 450, 1290
c.add(dict(id="marco", tipo="humano", x=mx / W, y=round((my - 338 * e) / H, 4), escala=e, expressao="feliz", olhar="dir", pose="em_pe",
           mao_d=[118, 20], acoes=[{"em": round(T[4] + k, 2), "faz": "mastiga", "dur": 0.6} for k in (0.6, 2.0)], **MARCO))
c.add(dict(id="mesa", tipo="mesa_caso", x=600 / W, y=1370 / H, escala=1.0, alt=270, meia=230))
c.add(dict(id="torta", tipo="torta", x=640 / W, y=1100 / H, escala=1.15, cheia=True, comida=True))
pipo_w(c, 830, 1400, E_P / 1.15, forma="pipoca", olhar="esq", sobrancelha=0.2, palpebra=0.6, boca="reta")
c.txt("nome", "A · MARCO\n8:30 PM", "A · MARCO\n20H30", 0.148, 72, cor="#FFFFFF", fundo="#1F7A4A", em=round(T[4] + 0.1, 2), som=None)

# T6: a mesma polaroide da Tess: era o presente da vovó
c = Cena(5, "polaroide", z=1.2, cx=0.5, cy=0.55, para=(1.34, 0.52, 0.56), quem="B"); C.append(c)
a, b = c.m(0.095, 0.265), c.m(0.905, 0.79)
c.d["rect"] = [round(a[0] * W), round(a[1] * H), round(b[0] * W), round(b[1] * H)]
c.d["chao"] = round(c.m(0.5, 0.72)[1] * H)
c.txt("titulo", "B · TESS", "B · TESS", 0.17, 68, cor="#FFFFFF", em=round(T[5] + 0.1, 2), som=None, fundo="#B85F10")
c.hum("tess", 0.38, 0.72, eh(0.97), expressao="feliz", olhar="dir", pose="apontando", aponta_para=[1, 0.6], **TESS)
c.obj("caixa", "caixa_forma", 0.68, 0.72, 0.95)
c.txt("etiqueta", "FOR GRANDMA", "PRA VOVÓ", 0.56, 46, cor="#FFF6E6", sx=0.68, fundo="#1E1A22", em=round(T[5] + 2.0, 2), som="pop2")
c.pipo(0.88, 0.95, forma="pipoca", olhar="esq", boca="sorriso", palpebra=0.7, **LUPA)

# T7: volta ao quadro 0; Pipo no parapeito bate a lupa no vidro, na direção do capuz
c = Cena(6, "janela"); C.append(c)
janela9(c)
px, py = 975, 1236
yy = round((py - 200 * E_P) / H, 4)
tap = []
for k in (0.3, 0.75):
    tap += [{"em": round(T[6] + k, 2), "faz": "move", "para": [(px - 40) / W, yy - 0.012], "dur": 0.12, "som": "tique"},
            {"em": round(T[6] + k + 0.14, 2), "faz": "move", "para": [px / W, yy], "dur": 0.14}]
pipo_w(c, px, py, E_P, forma="pipoca", olhar="camera", sobrancelha=1.4, acoes=tap)
c.txt("pergunta", "Did you spot\nthe shovel?", "Viu a pá?", 0.112, 76)

cfg = dict(estilo="clue_neve", paleta="noite", whoosh_nos_cortes=False, cauda=0.0, sombra_contato=True, cenas=[c.d for c in C],
           sfx=[["whoosh", round(T[1] + 0.1, 2), 0.25], ["linha", T[5], 0.8], ["whoosh", T[4], 0.5]])
json.dump(cfg, open(f"{HERE}/cenas.json", "w"), ensure_ascii=False, indent=1)
print(f"{len(C)} cenas, {FIM}s", T)
