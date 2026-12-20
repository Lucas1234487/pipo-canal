"""cenas.json do 2026-12-21_M (polemica do panetone: frutas x gotas; arco 'O pintinho cresce' 2/3), estilo misto, lugar sala_natal (biblioteca fixa, Molde C), narracao PT.
Derivado de decupagem.json T1..T7 = cenas 0..6, REANCORADO no timing.json PT real. Mesmo layout do 2026-12-20_C. Posicoes em px de MUNDO (1080x1920); y = apoio.
atalhos: (1) prima (x 600) e tio (x 890) sentam ATRAS da mesa; Pipo e pintinho em cima da mesa na ponta direita; (2) 'pinca' = garfo do ceia_m com uma frutinha espetada (item_d);
(3) frutinhas/gotas = as passas do prato_monte (ceia_m), sem cubinhos coloridos nem GOTA propria; (4) torres = prato_monte escalado (sem pilha de verdade); (5) a gota escondida no montinho
de frutas = uma passa a mais, sem destaque; (6) Pipo ja e pipoca no T6/T7 (forma pipoca)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
import biblioteca  # noqa: F401
from moldes.C import Molde
import render2d  # noqa: F401
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
B = [t["inicio"] for t in TR] + [TR[-1]["fim"]]
FIM = B[-1]
MC.LUGARES["sala_natal"] = dict(cenario="sala_natal", luz="noite", paleta="noite", extras={}, chao_y=1480,
                                descricao="sala de Natal de casa a noite (arvore com luzes, janela com lua, presentes, mesa da ceia)",
                                superficies={"mesa": 1110, "piso": 0, "pilha": 0, "bracos": 0})
m = Molde("sala_natal", TM)
m.usa_decupagem(DEC)
tw = m.tw
PX, PY = 1080.0, 1920.0
E_H = D.escala_motor(1.0, "frente", "humano")
E_P = D.escala_motor(0.30, "frente", "pipo")
E_PT = 0.19          # pintinho (bicho galinha), maior que a Pipo
TAMPO = 1116
SEAT = 1370
X_PRIMA, X_TIO, X_PIPO, X_PT = 610, 905, 1010, 945
AMAR = "#FFD23F"
TIO = dict(idade="adulto", corpo="gordo", cabelo="calvo" if False else "careca", cabelo_cor="grisalho", pele="clara", barba="bigode", roupa="#1F6B45", calca="#3A3A3A", sapato="#2B2B2B", manga="longa")
PRIMA = dict(idade="adulto", corpo="curvilineo", cabelo="coque", cabelo_cor="castanho_escuro", pele="morena", roupa="#C8322E", calca="#3A3A3A", sapato="#2B2B2B", manga="longa")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def hum(c, id, perfil, wx, wy=SEAT, e=E_H, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, e * c.z, acoes=acoes or [], sobre="piso", **dict(perfil, **kw))


def tio(c, **kw): return hum(c, "tio", TIO, X_TIO, **dict(dict(pose="sentado", expressao="neutro", olhar="esq"), **kw))
def prima(c, **kw): return hum(c, "prima", PRIMA, X_PRIMA, **dict(dict(pose="sentado", expressao="neutro", olhar="dir"), **kw))


def pipo(c, wx=X_PIPO, wy=TAMPO, forma=None, olhar="esq", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra_larg", 2.3)
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes or [], forma=forma, olhar=olhar, sobre="mesa", **kw)


def pintinho(c, wx=X_PT, wy=TAMPO, acoes=None, sobre=None, **kw):
    kw.setdefault("cor", "#FFD84A"); kw.setdefault("cor2", "#F2BE3A")
    sobre = sobre or ("piso" if wy > 1300 else "mesa")
    sx, sy = at(c, wx, wy)
    kw = dict(dict(especie="galinha", vista="frente", expressao="feliz", olhar="esq"), **kw)
    return m.obj(c, "pintinho", "bicho", sx, sy, E_PT * c.z, plano="frente", acoes=acoes or [], sobre=sobre, **kw)


def T(c, id, s, em, sy=0.13, tam=60, sai=None, cor=AMAR, sx=0.5, **kw):
    d = m.texto(c, id, s, sx, sy, round(em, 2), tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy; d["_sx"] = sx
    return d


def cam_de(i):
    """cameras da decupagem, mais fechadas (a Pipo em escala legivel) e deslocadas para a ponta direita da mesa (a mesa do cenario so existe em x 520-1100)."""
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    for q in (de, pa):
        if q["zoom"] >= 1.2:
            q["zoom"] = round(q["zoom"] * 1.27, 3); q["x"] = 0.70; q["y"] = 0.46 if q["zoom"] < 1.7 else 0.47
        else:
            q["zoom"] = 1.3; q["x"] = 0.62; q["y"] = 0.5
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, pers, frente, tx, **kw):
    tr = TR[i]; t0 = B[i]; d = round(B[i + 1] - t0, 2)
    frente = mesa_ceia(c) + list(frente)
    ac = list(kw.pop("acoes", []))
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac += [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            if "_sx" in e:
                e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(e["_sx"], e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None); e.pop("_sx", None)
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=[], personagem=pers, frente=frente, textos=tx, acoes=ac or None, **kw)


def pula(t, alt=0.02): return dict(em=round(t, 2), faz="pula", altura=alt)
def muda(t, prop, para, dur=0.3): return dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)
def entra(t, jeito="pop", som=None): return dict(em=round(t, 2), faz="entra", jeito=jeito, som=som)


def pt_tela(i, k=0, sy=None, tam=None, **kw):
    t = TR[i]["texto_tela"][k]
    return T(CUR, f"t{i + 1}_{k}", t["texto"], t["em"], sy=sy or t["posicao"]["y"], tam=tam or (54 if len(t["texto"]["pt"]) > 16 else 60), **kw)


def sub_tela(i, sy=0.19):
    t = TR[i]["texto_tela"][0]["sub"]
    return T(CUR, f"s{i + 1}", t, TR[i]["texto_tela"][0]["em"] + 0.2, sy=sy, tam=34, cor="#FFFFFF")


def prato_tio(c, wx=X_TIO - 20, s=0.9, n=9, **kw): return O(c, "prato_tio", "prato_monte", wx, TAMPO + 4, s, plano="frente", sobre="mesa", n=n, **kw)
def prato_prima(c, wx=728, s=0.9, n=7, **kw): return O(c, "prato_prima", "prato_monte", wx, TAMPO + 4, s, plano="frente", sobre="mesa", n=n, **kw)


GARFO = dict(item_d="garfo")
CUR = None
X_PL_PRIMA, X_PL_TIO = 728, 835     # pratos (e torres) entre os dois, no tampo
X_PAN = 565                         # panetone na ponta esquerda da mesa (fica fora dos rostos)


def mesa_ceia(c):
    return [O(c, "peru_tapa", "panetone", 770, 1114, 1.55, plano="frente", sobre="mesa", sombra=False),
            O(c, "panetone", "panetone", 600, 1114, 1.0, plano="frente", sobre="mesa", sombra=False)]


def torre(c, id, tipo, wx, h0=1.0, s=0.8, acoes=None, **kw):
    return O(c, id, "torre_doce", wx, TAMPO + 2, s, plano="frente", sobre="mesa", doce=tipo, h=h0, acoes=acoes or [], sombra=False, **kw)


def cam_x(i, x=None):
    c, pa, de = cam_de(i)
    return c, pa, de


# ================================================================ T1 quadro 0
i = 0
c, pa, de = cam_de(i); CUR = c
P = pipo(c, olhar="esq", sobrancelha=-0.4, boca="reta")
pers = [prima(c, expressao="bravo", olhar="dir"), tio(c, expressao="neutro", olhar="baixo", **GARFO), P]
fr = [prato_prima(c, X_PL_PRIMA, 0.7, 7), prato_tio(c, X_PL_TIO, 0.7, 9), pintinho(c, acoes=[pula(1.0, 0.015), pula(2.6, 0.015)])]
cena(i, c, pa, de, pers, fr, [pt_tela(i, 0, sai=3.8)])

# ================================================================ T2 cena grandiosa 1: montanha de joias do tio
i = 1
c, pa, de = cam_de(i); CUR = c
t0 = B[i]
P = pipo(c, olhar="esq", sobrancelha=0.4, boca="reta", acoes=[dict(em=round(t0 + 1.2, 2), faz="treme", dur=0.3, forca=0.006)])
pers = [prima(c, expressao="bravo", olhar="dir", pose="bracos_cruzados"), tio(c, expressao="feliz", olhar="baixo", **GARFO), P]
mont = torre(c, "montanha", "fruta", X_PL_TIO, 0.12, 0.8, topo=1, acoes=[dict(em=round(t0 + 0.3, 2), faz="muda", prop="h", para=1.0, dur=0.9)])
fr = [prato_prima(c, X_PL_PRIMA, 0.7, 7), prato_tio(c, X_PL_TIO, 0.7, 9), mont, pintinho(c, acoes=[pula(t0 + 1.3, 0.02)])]
cena(i, c, pa, de, pers, fr, [pt_tela(i, 0, sai=round(B[i + 1] - 0.1, 2))],
     acoes=[dict(em=round(t0 + 0.3, 2), faz="brilho", para=1.15, dur=0.5), dict(em=round(t0 + 1.7, 2), faz="brilho", para=1.0, dur=0.5)])

# ================================================================ T3 prima rebate; Pipo oferece o grao
i = 2
c, pa, de = cam_de(i); CUR = c
t0 = B[i]
P = pipo(c, olhar="esq", sobrancelha=0.6, boca="reta")
pers = [prima(c, expressao="feliz", olhar="cima", pose="apontando"), tio(c, expressao="surpreso", olhar="esq", pose="sentado"), P]
fr = [prato_prima(c, X_PL_PRIMA, 0.7, 7), prato_tio(c, X_PL_TIO, 0.7, 9), pintinho(c, olhar="dir", acoes=[muda(t0 + 1.4, "olhar", "esq", 0.1)])]
cena(i, c, pa, de, pers, fr, [pt_tela(i, 0, sai=round(B[i + 1] - 0.1, 2))])

# ================================================================ T4 abre: as torres sobem (cena grandiosa 2)
i = 3
c, pa, de = cam_de(i); CUR = c
t0 = B[i]
P = pipo(c, olhar="esq", sobrancelha=0.8, boca="o", acoes=[dict(em=round(B[i + 1] - 1.0, 2), faz="treme", dur=1.0, forca=0.01)])
pers = [prima(c, expressao="surpreso", olhar="cima"), tio(c, expressao="surpreso", olhar="cima", pose="sentado"), P]
tf = torre(c, "torre_frutas", "fruta", X_PL_TIO, 0.12, 0.8, acoes=[dict(em=round(t0 + 0.4, 2), faz="muda", prop="h", para=1.0, dur=1.6)])
tg = torre(c, "torre_gotas", "gota", X_PL_PRIMA, 0.12, 0.8, acoes=[dict(em=round(t0 + 0.4, 2), faz="muda", prop="h", para=0.9, dur=1.6)])
PT = pintinho(c, wx=X_PT, wy=TAMPO, acoes=[dict(em=round(t0 + 0.3, 2), faz="move", para=list(c.mundo(*at(c, 1000, 1430))), dur=0.5)])
fr = [prato_prima(c, X_PL_PRIMA, 0.7, 2), prato_tio(c, X_PL_TIO, 0.7, 2), tf, tg, PT]
cena(i, c, pa, de, pers, fr, [], acoes=[dict(em=round(t0 + 0.05, 2), faz="flash")])

# ================================================================ T5 estouro + numeros
i = 4
c, pa, de = cam_de(i); CUR = c
t0 = B[i]; t_e = round(tw(3, "empate") - 0.1, 2)
P = pipo(c, olhar="esq", sobrancelha=1.0, boca="o", acoes=[pula(t_e, 0.05)])
pers = [prima(c, expressao="surpreso", olhar="cima"), tio(c, expressao="surpreso", olhar="cima", pose="sentado"), P]
fr = [prato_prima(c, X_PL_PRIMA, 0.7, 2), prato_tio(c, X_PL_TIO, 0.7, 2), torre(c, "torre_frutas", "fruta", X_PL_TIO, 1.0, 0.8), torre(c, "torre_gotas", "gota", X_PL_PRIMA, 0.9, 0.8),
      pintinho(c, wx=1000, wy=1430)]
tx = [pt_tela(i, 0, sai=round(B[i + 1] - 0.1, 2), tam=48), sub_tela(i)]
cena(i, c, pa, de, pers, fr, tx, acoes=[dict(em=t_e, faz="treme", dur=0.5, forca=0.02), dict(em=t_e, faz="flash"), dict(em=t_e, faz="brilho", para=1.2, dur=0.2), dict(em=round(t_e + 0.5, 2), faz="brilho", para=1.0, dur=0.6)])

# ================================================================ T6 troca de pratos
i = 5
c, pa, de = cam_de(i); CUR = c
t0 = B[i]
P = pipo(c, forma="pipoca", olhar="esq", sobrancelha=0.2, boca="reta")
pers = [prima(c, expressao="feliz", olhar="esq", pose="apontando"), tio(c, expressao="neutro", olhar="esq", pose="sentado"), P]
tf = torre(c, "torre_frutas", "fruta", X_PL_TIO, 1.0, 0.8, acoes=[dict(em=round(t0 + 0.1, 2), faz="muda", prop="h", para=0.0, dur=0.6)])
tg = torre(c, "torre_gotas", "gota", X_PL_PRIMA, 0.9, 0.8, acoes=[dict(em=round(t0 + 0.1, 2), faz="muda", prop="h", para=0.0, dur=0.6)])
pt = prato_tio(c, X_PL_TIO, 0.7, 9, acoes=[dict(em=round(t0 + 1.2, 2), faz="move", para=list(c.mundo(*at(c, X_PL_PRIMA, TAMPO + 4))), dur=0.6)])
pp = prato_prima(c, X_PL_PRIMA, 0.7, 7, acoes=[dict(em=round(t0 + 1.2, 2), faz="move", para=list(c.mundo(*at(c, X_PL_TIO, TAMPO + 4))), dur=0.6)])
fr = [tf, tg, pt, pp, pintinho(c, wx=1000, wy=1430, olhar="esq")]
cena(i, c, pa, de, pers, fr, [pt_tela(i, 0, sai=round(B[i + 1] - 0.1, 2))])

# ================================================================ T7 fecho: volta ao quadro 0 + assinatura
i = 6
c, pa, de = cam_de(i); CUR = c
t0 = B[i]; t_s = round(FIM - 1.0, 2)
P = pipo(c, forma="pipoca", olhar="camera", sobrancelha=1.0, boca="reta", acoes=[pula(t_s, 0.03), dict(em=round(t_s + 0.2, 2), faz="pisca", dur=0.3)])
pers = [prima(c, expressao="bravo", olhar="dir"), tio(c, expressao="neutro", olhar="baixo", **GARFO), P]
fr = [prato_prima(c, X_PL_PRIMA, 0.7, 7), prato_tio(c, X_PL_TIO, 0.7, 9), pintinho(c, olhar="dir")]
cena(i, c, pa, de, pers, fr, [pt_tela(i, 0, tam=50)])

# ================================================================ sons e saida
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), plim=(A + "3-pop-sounds/pop2.ogg", 0.3), ooh=(A + "3-pop-sounds/pop3.ogg", 0.2),
         impacto=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.3))
sfx = [[S[s["som"]][0], round(min(s["em"], FIM - 0.3), 2), S[s["som"]][1]] for t in TR for s in t["sfx"] if s["som"] in S]
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
