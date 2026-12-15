"""cenas.json do 2026-12-16_C (mito 'bomba de acucar' -> teste as cegas), estilo misto, lugar festa_firma (biblioteca fixa, Molde C).
Derivado de decupagem.json T1..T8, reancorado no timing.json EN real. Posicoes em px de MUNDO (1080x1920); y = apoio.
atalho: o bolo e' o de fuba do kit (sala_vo) com toalhinha, a fatia faltando e' o `fatia`; silhuetas de criancas do T7 viram so os baloes/notas da festa; Dana 'mao na boca' = expressao surpreso
(o motor nao tem a pose); prancheta = objeto do kit ao lado do Marcus (nao na mao); rotulo do copo = plaquinha pequena. Quando melhorar: pose mao_na_boca e copo com rotulo no kit."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes.C import Molde
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
B = [t["inicio"] for t in TR] + [TR[-1]["fim"]]
FIM = B[-1]
m = Molde("festa_firma", TM)
tw = m.tw
PX, PY = 1080.0, 1920.0
E_D = D.escala_motor(1.0, "frente", "humano"); E_M = D.escala_motor(1.02, "frente", "humano")
E_L = D.escala_motor(0.6, "frente", "humano"); E_P = D.escala_motor(0.28, "frente", "pipo")
CHAO = 1540; MESA = 1706
COL = "#FFD23F"
DANA = dict(idade="adulto", corpo="medio", cabelo="coque", cabelo_cor="castanho", pele="clara", roupa="#F26B5B", calca="#2B3A67", sapato="#3A2B2B")
MARC = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="media", roupa="#2EA39A", calca="#C9B68A", sapato="#2B2B2B", oculos=True)
LEO = dict(idade="crianca", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#F2C14E", calca="#1F2D5A", sapato="#2B2B2B")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def hum(c, id, perfil, wx, e, wy=CHAO, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, e * c.z, acoes=acoes or [], permite_sobre_rosto=True, **dict(perfil, **kw))


def dana(c, wx=610, wy=CHAO, **kw): return hum(c, "dana", DANA, wx, E_D, wy, **kw)
def marcus(c, wx=330, **kw): return hum(c, "marcus", MARC, wx, E_M, CHAO, **kw)
def leo(c, wx=300, wy=CHAO, **kw): return hum(c, "leo", LEO, wx, E_L, wy, **kw)


def pipo(c, wx=860, wy=MESA + 4, forma=None, olhar="esq", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="mesa", **kw)


def T(c, id, s, em, sy=0.12, tam=66, sai=None, **kw):
    d = m.texto(c, id, s, 0.5, sy, em, tam=tam, cor=COL, sai=sai, **kw)
    d["_sy"] = sy
    return d


def mesa_itens(c, bolo=True, copo=True, rotulo=True, placa=False, trav=True, refri=True):
    f = []
    if trav: f.append(O(c, "trav", "travessa", 240, MESA + 34, 0.8, plano="frente", sobre="mesa"))
    if refri: f.append(O(c, "refri", "refri", 120, MESA + 40, 0.8, plano="frente", sobre="mesa"))
    if copo: f.append(O(c, "copo_suco", "copo", 470, MESA + 46, 0.7, plano="frente", sobre="mesa"))
    if copo and rotulo: f.append(O(c, "rot_suco", "plaquinha", 470, MESA + 66, 0.2, plano="frente", sobre="mesa", texto="SUGAR-FREE", tam=26))
    if bolo: f.append(O(c, "bolo", "bolo", 725, MESA + 46, 0.62, plano="frente", sobre="mesa", fatia=True, vapor=False))
    if placa: f.append(O(c, "placa", "plaquinha", 770, MESA - 10, 0.34, plano="frente", sobre="mesa", texto="SUGAR RUSH", tam=26, cor="#FFD23F"))
    return f


def baloes_fundo(c):
    return []


CAMS = {1: dict(de=(1.2, 0.45, 0.5), pa=(1.2, 0.55, 0.5)), 4: dict(de=(1.5, 0.5, 0.6), pa=(1.8, 0.5, 0.62)), 6: dict(de=(1.2, 0.46, 0.5), pa=(1.2, 0.56, 0.5))}   # decupagem pedia zoom 1.0 com pan: saia do mundo (barra lateral); zoom 1.2 cabe


def cam_de(i):
    if i in CAMS:
        de = dict(zip(("zoom", "x", "y"), CAMS[i]["de"])); pa = dict(zip(("zoom", "x", "y"), CAMS[i]["pa"]))
        return m.cam(de["zoom"], de["x"], de["y"]), pa, de
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    tr = TR[i]; t0 = B[i]; d = round(B[i + 1] - t0, 2)
    ac = []
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac = [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(0.5, e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None)
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, **kw)


def pula(t, alt=14): return dict(em=round(t, 2), faz="pula", altura=alt)


# ---- T1 quadro 0
c, pa, de = cam_de(0)
pers = [leo(c, 300, 1250, pose="comemorando", expressao="feliz", olhar="frente", acoes=[dict(em=0.05, faz="pula", altura=40)], sobre="balao"),
        dana(c, 610, pose="em_pe", expressao="surpreso", olhar="esq", acoes=[dict(em=0.05, faz="soco", forca=0.05)]),
        pipo(c, 860, olhar="esq", sobrancelha=-0.2, boca="reta")]
cena(0, c, pa, de, [], pers, mesa_itens(c, placa=False), [T(c, "t1", {"en": "SUGAR RUSH: THE CAKE DID IT", "pt": "BOMBA DE AÇÚCAR: FOI O BOLO"}, 0.1, tam=54)])

# ---- T2 Leo corre
c, pa, de = cam_de(1)
pers = [leo(c, 230, CHAO + 20, pose="correndo", expressao="feliz", olhar="dir",
            acoes=[dict(em=B[1], faz="move", para=list(m.cam(1.0, 0.5, 0.55).mundo(*at(m.cam(1.0, 0.5, 0.55), 520, CHAO + 20))), dur=round(B[2] - B[1] - 0.2, 2))]),
        dana(c, 700, pose="em_pe", expressao="surpreso", olhar="esq"),
        pipo(c, 860, olhar="esq", sobrancelha=0.5, acoes=[dict(em=round(B[1] + 0.5, 2), faz="muda", prop="inclina", para=-6, dur=0.3)])]
cena(1, c, pa, de, [], pers, mesa_itens(c), [T(c, "t2", {"en": "1 SLICE", "pt": "1 FATIA"}, 0.2)])

# ---- T3 pais concordam
c, pa, de = cam_de(2)
pers = [marcus(c, 330, pose="bracos_cruzados", expressao="neutro", olhar="frente", acoes=[dict(em=round(B[2] + 0.5, 2), faz="pula", altura=6)]),
        dana(c, 610, pose="bracos_cruzados", expressao="neutro", olhar="frente"),
        pipo(c, 860, olhar="esq", sobrancelha=0.2, boca="reta", acoes=[dict(em=round(B[2] + 0.4, 2), faz="muda", prop="inclina", para=-5, dur=0.4)])]
cena(2, c, pa, de, [], pers, mesa_itens(c), [])

# ---- T4 teste as cegas; Pipo estoura
c, pa, de = cam_de(3)
t_st = tw(3, "sugar"); t_same = tw(3, "same")
pers = [marcus(c, 320, pose="em_pe", expressao="neutro", olhar="frente"),
        dana(c, 640, pose="em_pe", expressao="surpreso", olhar="esq"),
        pipo(c, 860, olhar="esq", boca="o", sobrancelha=1.2,
             acoes=[dict(em=round(B[3] + 0.1, 2), faz="treme", dur=0.5, forca=0.008), dict(em=round(B[3] + 0.65, 2), faz="estoura", som="estouro")])]
fr = mesa_itens(c, bolo=True, copo=False, rotulo=False, trav=False, refri=False) + [
    O(c, "prancheta", "prancheta", 450, MESA - 30, 0.34, plano="frente", sobre="mesa", titulo="BLIND TEST", progresso=0.0,
      acoes=[dict(em=B[3] + 0.1, faz="entra", jeito="pop", som="pop")]),
    O(c, "copoA", "copo", 560, MESA + 46, 0.7, plano="frente", sobre="mesa", cor="#E8C86A"),
    O(c, "copoB", "copo", 620, MESA + 46, 0.7, plano="frente", sobre="mesa", cor="#E8C86A")]
tx = [T(c, "t4a", {"en": "BLIND TEST: SUGAR OR FAKE?", "pt": "TESTE ÀS CEGAS: AÇÚCAR OU FALSO?"}, 0.1, tam=50, sai=round(t_same - 0.15, 2)),
      T(c, "t4b", {"en": "NO DIFFERENCE", "pt": "NENHUMA DIFERENÇA"}, round(t_same, 2), tam=64)]
cena(3, c, pa, de, [], pers, fr, tx)

# ---- T5 close: copo SUGAR -> FAKE
c, pa, de = cam_de(4)
t_fake = tw(4, "fake")
DX = 540
mao = lambda wx, wy: [round((wx - DX) / E_D), round((wy - (1560 - 338 * E_D)) / E_D)]
pers = [dana(c, DX, 1560, pose="em_pe", expressao="feliz", olhar="frente", mao_d=mao(DX + 120, 1330)),
        pipo(c, 670, 1640, forma="pipoca", olhar="esq", boca="sorriso", acoes=[pula(B[4] + 0.6, 0.02), pula(t_fake, 0.02)])]
fr = [O(c, "copoS", "copo", DX + 120, 1300, 1.0, plano="frente", parede=True),
      O(c, "rotS", "plaquinha", DX + 120, 1310, 0.4, plano="frente", parede=True, texto="SUGAR", tam=30, acoes=[dict(em=round(t_fake - 0.15, 2), faz="sai", jeito="pop", som=None)]),
      O(c, "rotF", "plaquinha", DX + 120, 1310, 0.4, plano="frente", parede=True, texto="FAKE", tam=30, cor="#FF8A7A", acoes=[dict(em=round(t_fake - 0.15, 2), faz="entra", jeito="pop", som="pop")])]
cena(4, c, pa, de, [], pers, fr, [T(c, "t5", {"en": "IT WAS FAKE", "pt": "ERA FALSO"}, round(t_fake, 2))])

# ---- T6 Dana ve o Leo calmo
c, pa, de = cam_de(5)
pers = [leo(c, 300, pose="em_pe", expressao="neutro", olhar="frente"),
        dana(c, 640, pose="em_pe", expressao="nervoso", olhar="esq"),
        pipo(c, 860, forma="pipoca", olhar="esq", boca="sorriso", acoes=[pula(B[5] + 0.6, 0.012), pula(B[5] + 0.9, 0.012)])]
fr = mesa_itens(c) + [O(c, "pens", "balao_pens", 640, 760, 0.42, parede=True, largura=520, altura=380, plano="frente",
                        acoes=[dict(em=round(B[5] + 0.3, 2), faz="entra", jeito="pop", som="pop")])]
fr.append(m.humano(c, "leo_torn", *at(c, 640, 840), 0.16 * c.z, sobre="balao", permite_sobre_rosto=True, camada="topo",
                   **dict(LEO, pose="comemorando", expressao="gargalhada", olhar="frente", acoes=[dict(em=round(B[5] + 0.4, 2), faz="pula", altura=10), dict(em=round(B[5] + 0.7, 2), faz="treme", dur=1.0, forca=3)])))
fr.append(O(c, "torn", "onda_vento", 590, 790, 0.5, parede=True, plano="frente", comp=90, n=3, cor="#9AA3C7"))
cena(5, c, pa, de, [], pers, fr, [])

# ---- T7 a festa
c, pa, de = cam_de(6)
pers = [leo(c, 380, pose="correndo", expressao="feliz", olhar="dir", acoes=[dict(em=B[6], faz="pula", altura=8)]),
        dana(c, 700, pose="em_pe", expressao="feliz", olhar="frente"),
        pipo(c, 860, forma="pipoca", olhar="esq", boca="sorriso", acoes=[pula(B[6] + 0.8 + 0.3 * k, 0.014) for k in range(4)])]
fr = mesa_itens(c, trav=True)
fundo = [O(c, "cx", "caixa_som", 95, CHAO + 8, 0.9)]
cena(6, c, pa, de, fundo, pers, fr, [T(c, "t7", {"en": "IT'S THE PARTY", "pt": "É A FESTA"}, round(tw(6, "party"), 2))])

# ---- T8 quadro 0 + assinatura
c, pa, de = cam_de(7)
pers = [leo(c, 300, 1250, pose="comemorando", expressao="feliz", olhar="frente", acoes=[dict(em=B[7], faz="pula", altura=40)], sobre="balao"),
        dana(c, 610, pose="em_pe", expressao="surpreso", olhar="esq"),
        pipo(c, 860, forma="pipoca", olhar="camera", boca="reta", aponta_para=[-0.3, 0.1],
             acoes=[dict(em=round(B[7] + 0.1, 2), faz="muda", prop="sobrancelha", para=1.0, dur=0.2),
                    dict(em=round(FIM - 1.0, 2), faz="pula", altura=0.03, som=None), dict(em=round(FIM - 0.8, 2), faz="pisca", dur=0.3),
                    dict(em=round(FIM - 0.7, 2), faz="estoura", som="estouro")])]
cena(7, c, pa, de, [], pers, mesa_itens(c, placa=True), [T(c, "t8", {"en": "Who taught you this one?", "pt": "Quem te ensinou essa?"}, round(B[7] + 0.3, 2), tam=56)])

for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)

A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), corte_seco=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.25),
         carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_01.ogg", 0.3), papel_rasgando=(A + "100-cc0-sfx-2/sfx100v2_items_01.ogg", 0.25))
sfx = [[S[s["som"]][0], round(B[i] + s["em"], 2), S[s["som"]][1]] for i, t in enumerate(TR) for s in t["sfx"] if s["som"] in S]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
