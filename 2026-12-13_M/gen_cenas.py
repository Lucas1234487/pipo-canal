"""cenas.json do 2026-12-13_M (Natal: abrir presente na vespera x manha), estilo pipopop, lugar unico sala_natal (noite).
Derivado de decupagem.json T1..T7, reancorado no timing.json EN real. Posicoes em px de MUNDO (1080x1920); at() projeta pela camera da cena.
Adereços novos (kit2d/natal_cartaz.py, com teste): cartaz_barra, cartaz_casas, cartao_postal, etiqueta_lua, caneca_sol."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path += [os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")]
from moldes import C as MC
from moldes.C import Molde
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
MC.LUGARES["sala_natal_m"] = dict(cenario="sala_natal", luz="noite", paleta="noite", extras={}, chao_y=1400,
                                  descricao="sala de Natal a noite (arvore piscando, presentes, festao, ventilador, mesa da ceia)", superficies={"piso": 0})
m = Molde("sala_natal_m", TM)
tw = m.tw
LUG = "sala_natal: sala de Natal a noite (arvore piscando, presentes, festao, ventilador, mesa da ceia com peru)"
PX, PY = 1080.0, 1920.0

E_KID = D.escala_motor(0.62, "frente", "humano")
E_MAE = D.escala_motor(1.0, "frente", "humano")
E_PIPO = D.escala_motor(0.244, "frente", "pipo")
KID_P, MAE_P = (453, 1651), (790, 1728)   # atalho: mae em x 0,73 (decupagem 0,80) para a caneca nao sair do quadro
PIPO_P = (330, 1786)
PIPO_R = (600, 1560)         # a Pipo desce para o tapete e fica visivel nas cameras com pan (atalho: fora do 0,16 da decupagem, que sairia do quadro)
KID = dict(idade="crianca", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#9CC7FF", calca="#9CC7FF", sapato="#E8452C")
MAE = dict(idade="adulto", corpo="medio", cabelo="coque", cabelo_cor="castanho", pele="clara", roupa="#2E7D4F", calca="#2E7D4F", sapato="#F2E3C0")
B = [t["inicio"] for t in TR] + [TR[-1]["fim"]]
T1, T2, T3, T4, T5, T6, T7, FIM = B
t_trad = tw(4, "tradition")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def kid(c, pos=KID_P, acoes=None, **kw):
    sx, sy = at(c, *pos)
    return m.humano(c, "crianca", sx, sy, E_KID * c.z, acoes=acoes or [], sobre="piso", permite_sobre_rosto=True, **dict(KID, **kw))


def mae(c, pos=MAE_P, acoes=None, **kw):
    sx, sy = at(c, *pos)
    return m.humano(c, "mae", sx, sy, E_MAE * c.z, acoes=acoes or [], sobre="piso", permite_sobre_rosto=True, **dict(MAE, **kw))


def pipo(c, pos=PIPO_P, forma=None, olhar="dir", acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw.setdefault("sombra_larg", 2.0)
    kw.setdefault("acessorio", "gorro_lofi")
    return m.pipo(c, sx, sy, E_PIPO * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


def obj(c, id, tipo, wx, wy, e, lay="frente", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, e * c.z, acoes=acoes or [], plano=lay, parede=True, flutua="na mao / pendurado", sombra=False, **kw)


def local(pos, esc, dx, dy):
    return pos[0] + dx * esc, pos[1] - (338 - dy) * esc


def mug(c, dx=118, dy=-62, acoes=None, e=0.55):
    return obj(c, "caneca", "caneca_sol", *local(MAE_P, E_MAE, dx, dy), e, acoes=acoes)


def presente(c, wx, wy, e=0.8, acoes=None):
    return obj(c, "presente_lua", "etiqueta_lua", wx, wy, e, acoes=acoes)


def pilula(c, tr, k, sy=0.12, tam=66, fundo="#1F3A6B"):
    x = tr["texto_tela"][k]
    return m.texto(c, f"{tr['id']}_{k}", x["texto"], 0.5, sy, round(tr["inicio"] + x["em"], 2), tam=tam, cor="#FFFFFF", extra={"fundo": fundo}, som=None)


def cam_de(tr):
    cm = tr["camera"]
    de = cm["de"] if "de" in cm else dict(zoom=cm["zoom"], x=0.5, y=0.62)
    pa = cm["para"] if "para" in cm else de
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def mesa(c):
    return obj(c, "mesa_ceia", "mesa_ceia_m", 540, 960, 1.0, lay="fundo")


def cena(i, c, pa, de, fundo, pers, frente, tx):
    tr = TR[i]
    fundo = [mesa(c)] + list(fundo)
    d = round(tr["fim"] - tr["inicio"], 2)
    for e in tx:                       # a pilula acompanha a camera
        sx, sy = at(c, *c.mundo(e["x"], e["y"]) if False else (e["x"] * PX, e["y"] * PY))
    ac = []
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac = [dict(em=tr["inicio"], faz="zoom", para=pa["zoom"], dur=d), dict(em=tr["inicio"], faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            e["acoes"].append(dict(em=tr["inicio"], faz="move", para=[round(v, 4) for v in c2.mundo(e["sx_"], e["sy_"])], dur=d))
    for e in tx:
        e.pop("sx_", None); e.pop("sy_", None)
    m.cena(tr["inicio"], c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG, acoes=ac)
    if tr["id"] == "T5":
        m.cenas[-1]["legenda"] = {"y": 0.42}
    m.cenas[-1]["frente"] = False   # a mesa da ceia vira objeto de fundo (a frente do cenario cobria o rosto da mae)


def txt(c, tr, k=0, **kw):
    e = pilula(c, tr, k, **kw)
    e["sx_"], e["sy_"] = e_sxy = (0.5, kw.get("sy", 0.12))
    return e


PULA = lambda t, alt=0.012: dict(em=round(t, 2), faz="pula", altura=alt, som=None)
KID_PRES = (KID_P[0] + 80 * E_KID, KID_P[1] - 170 * E_KID)   # presente ao lado do corpo, na altura da cintura (corpo inteiro visivel)

# ---------------------------------------------------------------- T1 (quadro 0)
c, pa, de = cam_de(TR[0])
pers = [kid(c, pose="em_pe", expressao="surpreso", olhar="dir", boca="o", acoes=[dict(em=0.2, faz="treme", dur=0.4, forca=0.004)]),
        mae(c, pose="em_pe", expressao="surpreso", olhar="esq", mao_d=[118, -62], acoes=[dict(em=0.25, faz="squash", dur=0.3)]),
        pipo(c, olhar="dir", sobrancelha=0.0, boca="reta", acoes=[PULA(0.25, 0.008)])]
fr = [presente(c, *KID_PRES), mug(c)]
cena(0, c, pa, de, [], pers, fr, [txt(c, TR[0], 0)])

# ---------------------------------------------------------------- T2: espera a manha, devolve o presente
c, pa, de = cam_de(TR[1])
t_m = tw(1, "morning")
pers = [kid(c, pose="sentado", assento=False, expressao="triste", olhar="dir", acoes=[dict(em=round(T2 + 0.2, 2), faz="pose", para="sentado")]),
        mae(c, pose="em_pe", expressao="feliz", olhar="esq", mao_d=[118, -62], mao_e=[-50, -10], acoes=[PULA(t_m, 0.01)]),
        pipo(c, olhar="dir", sobrancelha=0.7, boca="sorriso", acoes=[PULA(T2 + 0.6, 0.012), PULA(T2 + 1.2, 0.012), PULA(T2 + 1.8, 0.012),
             dict(em=round(T2 + 0.3, 2), faz="move", para=[round(v, 4) for v in c.mundo(*at(c, 580, 1786))], dur=1.2)])]
fr = [obj(c, "presente_lua", "etiqueta_lua", *local(MAE_P, E_MAE, -50, 40), 0.7,
          acoes=[dict(em=round(T2 + 0.3, 2), faz="move", para=[round(v, 4) for v in c.mundo(*at(c, *local(MAE_P, E_MAE, -50, 40)))], dur=0.01)]),
       mug(c, acoes=[dict(em=round(t_m, 2), faz="pula", altura=0.01, som=None)])]
fr[0]["acoes"] = []
cena(1, c, pa, de, [], pers, fr, [txt(c, TR[1], 0)])

# ---------------------------------------------------------------- T3: o cartaz da barra: nem metade
c, pa, de = cam_de(TR[2])
t_half = tw(2, "half")
CZ = (780, 1090)
fu = [obj(c, "cartaz", "cartaz_barra", CZ[0], CZ[1], 0.55, lay="fundo", valor=0.0, rotulo="43%",
          acoes=[dict(em=round(T3 + 0.05, 2), faz="muda", prop="valor", para=0.43, dur=0.9, curva="suave")])]
pers = [kid(c, pose="sentado", assento=False, expressao="surpreso", olhar="dir", acoes=[dict(em=round(T3 + 0.8, 2), faz="expressao", para="feliz")]),
        mae(c, pose="em_pe", expressao="surpreso", olhar="dir", mao_d=[118, -62], mao_e=[-50, -10], acoes=[dict(em=round(t_half, 2), faz="squash", dur=0.4)]),
        pipo(c, pos=PIPO_R, olhar="dir", sobrancelha=1.0, boca="o", acoes=[PULA(T3 + 0.4, 0.01)])]
fr = [obj(c, "presente_lua", "etiqueta_lua", *local(MAE_P, E_MAE, -50, 40), 0.7), mug(c, acoes=[dict(em=round(t_half, 2), faz="treme", dur=0.5, forca=0.008)])]
cena(2, c, pa, de, fu, pers, fr, [txt(c, TR[2], 0)])

# ---------------------------------------------------------------- T4: 5 casinhas, so 1 acende
c, pa, de = cam_de(TR[3])
t_one = tw(3, "one")
fu = [obj(c, "cartaz", "cartaz_casas", CZ[0], CZ[1], 0.58, lay="fundo", acende=0.0,
          acoes=[dict(em=round(t_one, 2), faz="muda", prop="acende", para=1.0, dur=0.3, som="pop2", volume=0.3)])]
pers = [kid(c, pose="apontando", aponta_para=[0.9, -0.5], expressao="feliz", olhar="dir", acoes=[PULA(t_one, 0.02)]),
        mae(c, pose="em_pe", expressao="nervoso", olhar="esq", mao_d=[118, -62], mao_e=[-50, -10]),
        pipo(c, pos=PIPO_R, olhar="dir", sobrancelha=1.0, boca="reta", acoes=[PULA(t_one + 0.1 * k, 0.008) for k in range(5)])]
fr = [obj(c, "presente_lua", "etiqueta_lua", *local(MAE_P, E_MAE, -50, 40), 0.7), mug(c)]
cena(3, c, pa, de, fu, pers, fr, [txt(c, TR[3], 0)])

# ---------------------------------------------------------------- T5: Alemanha, a Pipo estoura
c, pa, de = cam_de(TR[4])
fu = [obj(c, "cartao_postal", "cartao_postal", 594, 560 + 115, 0.85, lay="fundo")]
pers = [kid(c, pose="comemorando", expressao="feliz", olhar="camera", acoes=[PULA(T5 + 0.5, 0.018)]),
        mae(c, pose="em_pe", expressao="surpreso", olhar="esq", boca="o", mao_d=[118, -62], mao_e=[-50, -10], acoes=[dict(em=round(T5 + 0.8, 2), faz="squash", dur=0.4)]),
        pipo(c, pos=PIPO_R, olhar="dir", sobrancelha=1.2, boca="o",
             acoes=[dict(em=round(t_trad - 1.2, 2), faz="treme", dur=1.15, forca=0.008), dict(em=round(t_trad, 2), faz="estoura", som="estouro")])]
fr = [obj(c, "presente_lua", "etiqueta_lua", *local(MAE_P, E_MAE, -50, 40), 0.7), mug(c)]
cena(4, c, pa, de, fu, pers, fr, [txt(c, TR[4], 0)])

# ---------------------------------------------------------------- T6: volta ao quadro 0; a Pipo anda ate o tapete
c, pa, de = cam_de(TR[5])
p1 = (648, 1820)
pp = pipo(c, pos=PIPO_R, forma="pipoca", olhar="dir", boca="sorriso")
pp["acoes"] = [dict(em=round(T6 + 0.05, 2), faz="move", para=[round(v, 4) for v in c.mundo(*at(c, *p1))], dur=round(T7 - T6 - 0.1, 2))]
pers = [kid(c, pose="em_pe", expressao="surpreso", olhar="dir", boca="o"),
        mae(c, pose="em_pe", expressao="surpreso", olhar="esq", mao_d=[118, -62]), pp]
cena(5, c, pa, de, [], pers, [presente(c, *KID_PRES), mug(c)], [])

# ---------------------------------------------------------------- T7: quadro 0 + Pipo: hmm, pula, pisca, estouro
c, pa, de = cam_de(TR[6])
pers = [kid(c, pose="em_pe", expressao="surpreso", olhar="dir", boca="o"),
        mae(c, pose="em_pe", expressao="surpreso", olhar="esq", mao_d=[118, -62]),
        pipo(c, pos=(648, 1820), forma="pipoca", olhar="camera", boca="reta", aponta_para=[0.0, -0.4],
             acoes=[dict(em=round(T7 + 0.55, 2), faz="pula", altura=0.03, som=None), dict(em=round(T7 + 0.75, 2), faz="pisca", dur=0.3),
                    dict(em=round(T7 + 0.75, 2), faz="estoura", som="estouro")])]
cena(6, c, pa, de, [], pers, [presente(c, *KID_PRES), mug(c)], [txt(c, TR[6], 0, tam=46)])

# ---------------------------------------------------------------- monta
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), papel_rasgando=(A + "a-slide-pop-sound/slidepop_0.mp3", 0.25),
         susto=(A + "3-pop-sounds/pop3.ogg", 0.3), barra_enchendo=(A + "a-slide-pop-sound/slidepop_0.mp3", 0.2),
         freio_disco=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3), pop=(A + "3-pop-sounds/pop2.ogg", 0.35),
         hmm_pipo=(A + "80-cc0-creature-sfx/cute_03.ogg", 0.3))
sfx = [[S[s["som"]][0], round(t["inicio"] + s["em"], 2), S[s["som"]][1]] for t in TR for s in t["sfx"] if s["som"] in S]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
