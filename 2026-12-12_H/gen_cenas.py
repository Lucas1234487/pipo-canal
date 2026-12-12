"""cenas.json do 2026-12-12_H (clue-01 parte 1; estilo clue_neve). Deriva de decupagem.json T1..T12 (tempos reancorados no timing.json EN)."""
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


def cozinha(c, vovo_expr, vovo_pose, tess_treme=True):
    """Composição do quadro 0 (T1, T8, T9, T12)."""
    c.hum("marco", 0.18, 0.66, eh(1.0), expressao="feliz", olhar="camera", pose="em_pe", **MARCO)
    c.hum("tess", 0.5, 0.66, eh(0.97), acoes=[{"em": round(c.t0 + k, 2), "faz": "treme", "dur": 0.35, "forca": 7} for k in (0.4, 1.6, 2.8) if c.t0 + k < c.t1],
          expressao="nervoso", olhar="baixo", pose="bracos_cruzados", **TESS)
    c.hum("eli", 0.82, 0.66, eh(1.02), expressao="neutro", olhar="camera", pose="em_pe", **ELI)
    v = c.hum("grandma", 0.36, 0.872, eh(0.95, "frente"), expressao=vovo_expr, olhar="baixo", pose=vovo_pose, **VOVO)
    c.obj("prato", "torta", 0.514, 690 / H, 0.95, cheia=False)          # no parapeito da janelinha
    return v


def abc(c):
    for q, sx, cor in (("A", 0.18, "#2EAD6B"), ("B", 0.5, "#F28C28"), ("C", 0.82, "#3A7BE0")):
        c.txt("tag_" + q, q, q, 0.405, 60, cor="#FFFFFF", sx=sx, fundo=cor)


C = []
# T1: quadro 0
c = Cena(0, "cozinha_caso", para=(1.05, 0.5, 0.5)); C.append(c)
cozinha(c, "surpreso", "maos_na_cabeca")
abc(c)
pipo_lupa(c, sobrancelha=1.0)
c.txt("titulo", "WHO ATE\nGRANDMA'S PIE?", "QUEM COMEU A\nTORTA DA VOVÓ?", 0.155, 88)


def janela(c, hora, cheia, **vov):
    """Mesmo enquadramento e mesmo push-in (1,00 -> 1,05) em T2, T3 e T10."""
    c.hum("grandma", 0.14, 0.73, eh(0.95, "meio"), **vov, **VOVO)
    c.obj("relogio", "relogio_caso", 0.135, 0.33, 1.05, hora=hora)
    c.obj("torta", "torta", 0.5, 0.621, 1.0, cheia=cheia)


# T2: janela 20h
c = Cena(1, "janela", para=(1.05, 0.5, 0.5), neve_ate=round(T[1] + 1.3, 2)); C.append(c)
janela(c, 8, True, expressao="feliz", olhar="dir", pose="apontando", aponta_para=[1, 0.35])
c.pipo(0.9, 0.712, palpebra=1.0, olhar="esq", boca="sorriso")
c.txt("tarja", "CHRISTMAS EVE · 8–9 PM\nSNOW STOPS 8:00", "VÉSPERA DE NATAL · 20H–21H\nA NEVE PARA ÀS 20H", 0.135, 52, em=round(T[1] + 0.1, 2))

# T3: 21h, a mesma janela, prato vazio no parapeito
c = Cena(2, "janela", para=(1.05, 0.5, 0.5)); C.append(c)
janela(c, 9, False, expressao="surpreso", olhar="dir", pose="maos_na_cabeca")
c.pipo(0.9, 0.712, olhar="esq", sobrancelha=1.2, boca="o")

# T4: mural com '?'
c = Cena(3, "mural_caso"); C.append(c)
pipo_lupa(c, sobrancelha=0.9, boca="reta")


def depo(i, q, titulo_en, titulo_pt, som=None):
    c = Cena(i, "polaroide", z=1.2, cx=0.5, cy=0.55, para=(1.3, 0.5, 0.55), quem=q); C.append(c)
    a, b = c.m(0.095, 0.265), c.m(0.905, 0.79)
    c.d["rect"] = [round(a[0] * W), round(a[1] * H), round(b[0] * W), round(b[1] * H)]
    c.d["chao"] = round(c.m(0.5, 0.72)[1] * H)
    c.txt("titulo", titulo_en, titulo_pt, 0.2, 68, cor="#FFFFFF", em=round(T[i] + 0.1, 2), som=som, fundo={"A": "#1F7A4A", "B": "#B85F10", "C": "#2456A8"}[q])
    return c


# T5: A
c = depo(4, "A", "A · MARCO, on snow duty", "A · MARCO, cuida da neve", som="pop2")
e = eh(1.0)
x, y = c.m(0.47, 0.72)
c.add(dict(id="pa", tipo="pa_depo", x=x, y=round(y - 338 * e / H, 4), escala=e))     # antes dele: a mão fecha sobre o cabo
c.hum("marco", 0.47, 0.72, e, expressao="feliz", olhar="camera", pose="em_pe", mao_d=[150, 45], **MARCO)
c.pipo(0.9, 0.95, olhar="esq")
# T6: B
c = depo(5, "B", "B · TESS, wrapping gifts", "B · TESS, embrulha presentes")
c.hum("tess", 0.45, 0.72, eh(0.97), acoes=[{"em": round(T[5] + k, 2), "faz": "treme", "dur": 0.4, "forca": 8} for k in (1.0, 2.6, 3.4)],
      expressao="nervoso", olhar="dir", pose="em_pe", **TESS)
c.obj("caixas", "caixas_presente", 0.66, 0.72, 0.9)
c.pipo(0.9, 0.95, olhar="esq", palpebra=0.75, sobrancelha=1.0)
# T7: C
c = depo(6, "C", "C · ELI, fixing the lights", "C · ELI, conserta o pisca-pisca")
c.hum("eli", 0.46, 0.72, eh(1.02), expressao="triste", olhar="dir", pose="apontando", aponta_para=[1, 0.6], **ELI)
c.obj("pisca", "pisca_embolado", 0.66, 0.66, 1.0)
c.pipo(0.9, 0.95, olhar="esq", boca="sorriso")

# T8: então foi a Tess?
c = Cena(7, "cozinha_caso", para=(1.18, 0.53, 0.56)); C.append(c)
cozinha(c, "bravo", "bracos_cruzados")
c.obj("fio", "fio_vermelho", 0.08, 0.345, 1.0, camada="topo", dx=400, dy=375, progresso=0.0,
      acoes=[{"em": round(T[7] + 0.3, 2), "faz": "muda", "prop": "progresso", "para": 1.0, "dur": 0.5, "som": "dundun"}])
pipo_lupa(c, sx=0.86, sobrancelha=1.0, palpebra=0.7)

# T9: a vovó olha pela janela
c = Cena(8, "cozinha_caso"); C.append(c)
v = cozinha(c, "neutro", "em_pe")
v["olhar"] = "esq"
v["acoes"] = [{"em": round(T[8] + 1.4, 2), "faz": "move", "para": [0.62, round(v["y"] - 0.05, 4)], "dur": 1.5}]
pipo_lupa(c)

# T10: janela 21h, mesmas peças
ts = next(w[1] for w in L[9]["words"][::-1] if w[0].lower().startswith("same"))
c = Cena(9, "janela", para=(1.05, 0.5, 0.5)); C.append(c)
janela(c, 9, False, expressao="neutro", olhar="dir", pose="em_pe")
c.pipo(0.9, 0.712, olhar="esq", acoes=[{"em": round(ts, 2), "faz": "estoura", "som": "estouro"}])
c.txt("hora", "9:00 PM", "21:00", 0.132, 96, em=round(T[9] + 0.1, 2))

# T11: mural cheio
c = Cena(10, "mural_caso", cheio=True); C.append(c)
pipo_lupa(c, forma="pipoca", olhar="camera")

# T12: volta ao quadro 0
c = Cena(11, "cozinha_caso"); C.append(c)
cozinha(c, "surpreso", "maos_na_cabeca")
abc(c)
pipo_lupa(c, forma="pipoca", olhar="camera", sobrancelha=1.2)
c.txt("pergunta", "Who's lying?", "Quem está mentindo?", 0.115, 100)
c.txt("faixa", "Answer in part 2", "Resposta na parte 2", 0.19, 52, cor="#FFFFFF", fundo="#C0392B", em=round(T[11] + 0.2, 2))

cfg = dict(estilo="clue_neve", paleta="noite", whoosh_nos_cortes=False, cauda=0.08, sombra_contato=True, cenas=[c.d for c in C],
           sfx=[["impacto", 0.0, 0.6], ["whoosh", round(T[1] + 0.2, 2), 0.25], ["tique", T[2], 0.8], ["alfinete", round(T[3] + 0.2, 2), 0.7],
                ["foto", T[4], 0.7], ["linha", T[5], 0.8], ["tique", T[6], 0.9]])
json.dump(cfg, open(f"{HERE}/cenas.json", "w"), ensure_ascii=False, indent=1)
print(f"{len(C)} cenas, {FIM}s", T)
