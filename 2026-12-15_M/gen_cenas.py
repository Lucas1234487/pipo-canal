"""cenas.json do 2026-12-15_M (lista de Natal 'delulu' x regra dos 4 presentes), estilo aquarela, lugar `cozinha_inverno` (kit2d/estilos/aquarela_lugares.py).
Derivado de decupagem.json T1..T7, reancorado no timing.json EN real. Adereços novos do kit (com teste): kit2d/estilos/aquarela_lista.py
(geladeira_aq, lista_aq, caixas4_aq, guardanapo_aq). Posicoes em px de MUNDO (1080x1920); at() projeta pela camera da cena.
atalho: a cozinha da biblioteca nao tem armarios altos nem lustre (so porta, janela com neve e bancada), a geladeira e' adereco; mae e pai ficam ATRAS da mesa
(mesa na frente cobre as pernas), mesa mais a esquerda (x 400) e geladeira em x 880 para caberem no zoom 1,3; T2 e' a lista em close sobre a cozinha (sem as maos da mae)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar

AQ = carregar("aquarela")
import decupagem as D
TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
FIM = TM["total"]
PX, PY = 1080.0, 1920.0
MC.LUGARES["cozinha_inv"] = dict(cenario="chapado", luz="noite", paleta="mostarda", extras={}, chao_y=1620,
                                 descricao="cozinha de inverno em aquarela", superficies={"piso": 0, "mesa": 1424})
m = Molde("cozinha_inv", TM)
m.BASE.update({k: v[0] for k, v in AQ.BASE_SOMBRA.items()})
tw = m.tw
LUG = "cozinha_inverno: cozinha de aquarela a noite, janela com neve, mesa de madeira"

B = [0.0] + [round(m.lin(i) - 0.04, 2) for i in range(1, 7)] + [FIM]
T1, T2, T3, T4, T5, T6, T7, FIM_ = B

E_H = D.escala_motor(1.0, "frente", "humano")
E_PIPO = D.escala_motor(0.244, "frente", "pipo")
MESA_X, MESA_Y, MESA_E = 400, 1620, 0.456
TAMPO_Y = MESA_Y - 196            # y de MUNDO do tampo (centro)
BEIRA = (MESA_X + 264, MESA_Y - 150)   # quina da frente, a direita
GEL = (880, 1585)
MAE_X, PAI_X, FEET = 290, 560, 1575
MAE = dict(idade="adulto", corpo="medio", cabelo="coque", cabelo_cor="castanho", pele="clara", roupa="#5E7A4A", calca="#2F2F3A", sapato="#3A2B2B", manga="longa")
PAI = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="media", roupa="#8E2C3A", calca="#3F5F8F", sapato="#2B2B2B", manga="longa")
PIPO_P = (435, TAMPO_Y + 26)
COL = "#FFD23F"


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, e=1.0, lay="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, e * c.z, plano=lay, parede=True, flutua="apoiado: " + id, sombra=False, **kw)


def hum(c, id, perfil, wx, wy, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, E_H * c.z, acoes=acoes or [], sobre="piso", permite_sobre_rosto=True, **dict(perfil, **kw))


def mae(c, acoes=None, **kw):
    return hum(c, "mae", MAE, MAE_X, FEET, acoes, **kw)


def pai(c, acoes=None, x=PAI_X, **kw):
    return hum(c, "pai", PAI, x, FEET, acoes, **kw)


def pipo(c, pos=PIPO_P, forma=None, olhar="esq", acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw.setdefault("acessorio", "boina_pintor")
    return m.pipo(c, sx, sy, E_PIPO * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


def mao(wx, wy, pes_x, e=E_H):
    return [round((wx - pes_x) / e), round((wy - (FEET - 338 * e)) / e)]


def mesa(c):
    return O(c, "mesa", "mesa_cozinha", MESA_X, MESA_Y, MESA_E, item="nada")


def gel(c):
    return O(c, "geladeira", "geladeira_aq", GEL[0], GEL[1], 0.95, lay="fundo")


def lista(c, id="lista", **kw):
    kw.setdefault("modo", "longa"); kw.setdefault("queda", 130); kw.setdefault("comprimento", 150)
    return O(c, id, "lista_aq", BEIRA[0], BEIRA[1], 1.0, **kw)


def caixas(c, n=4, acoes=None, x=520, e=0.55, **kw):
    return O(c, "caixas4", "caixas4_aq", x, TAMPO_Y + 24, e, n=n, acoes=acoes or [], **kw)


def T(c, id, s, em, sy=0.12, tam=72, sai=None, cor=COL, **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, 0.5, sy, em, tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy
    return d


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=0.5, y=0.55)
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    for d in (de, pa):
        d["y"] = 0.55 if i not in (4,) else d["y"]
        d["x"] = 0.5 if i not in (4,) else d["x"]
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    tr = TR[i]
    t0 = B[i]; d = round(B[i + 1] - t0, 2)
    ac = []
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac = [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:    # o texto acompanha a camera (fica no mesmo lugar da tela)
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(0.5, e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None)
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG, acoes=ac, **kw)


PULA = lambda t, alt=0.012: dict(em=round(t, 2), faz="pula", altura=alt, som=None)

# ---------------- T1 (quadro 0)
c, pa, de = cam_de(0)
t_list = tw(0, "list")
pers = [mae(c, pose="sentado", expressao="surpreso", olhar="baixo", mao_d=mao(BEIRA[0] - 120, TAMPO_Y + 4, MAE_X)),
        pai(c, pose="em_pe", expressao="nervoso", olhar="esq", acoes=[dict(em=0.3, faz="treme", dur=0.4, forca=0.004)])]
fr = [mesa(c), lista(c, livro=0.0, desenrola=1.0, acoes=[dict(em=0.0, faz="entra", jeito="pop", som=None)]),
      pipo(c, olhar="esq", sobrancelha=-0.2, boca="reta")]
cena(0, c, pa, de, [gel(c)], pers, fr, [T(c, "t_lista", {"en": "THE DELULU LIST", "pt": "A LISTA DELULU"}, 0.2)])

# ---------------- T2: close na lista
c, pa, de = cam_de(1)
c = m.cam(1.3, 0.5, 0.55)
t_ph, t_pf, t_el, t_bb = tw(1, "eight-hundred-dollar"), tw(1, "Designer"), tw(1, "Eleven"), tw(1, "Barbies")
DET = (540, 1180)
det = O(c, "lista_det", "lista_aq", *DET, 0.78, modo="detalhe", celular=0.0, perfume=0.0, bonecas=0,
        acoes=[dict(em=t_ph - 0.1, faz="muda", prop="celular", para=1.0, dur=0.3, som="pop", volume=0.35),
               dict(em=t_pf - 0.1, faz="muda", prop="perfume", para=1.0, dur=0.3, som="pop", volume=0.35),
               dict(em=t_el, faz="muda", prop="bonecas", para=11, dur=t_bb + 0.1 - t_el, curva="linear")])
tx = [T(c, "t_cel", {"en": "PHONE: $800", "pt": "CELULAR: US$ 800"}, T2 + 0.1, tam=66, sai=round(t_pf - 0.2, 2)),
      T(c, "t_cel_sub", {"en": "~ R$ 4,600", "pt": "~ R$ 4.600"}, T2 + 0.1, sy=0.17, tam=40, cor="#FFFFFF", sai=round(t_pf - 0.2, 2)),
      T(c, "t_per", {"en": "DESIGNER PERFUME", "pt": "PERFUME DE GRIFE"}, round(t_pf - 0.1, 2), tam=60, sai=round(t_el - 0.3, 2)),
      T(c, "t_bar", {"en": "BARBIES x11", "pt": "BARBIES x11"}, round(t_el - 0.05, 2), tam=66)]
pp = pipo(c, (190, 1480), olhar="dir", sobrancelha=0.5, acoes=[dict(em=round(T2 + 0.6, 2), faz="muda", prop="inclina", para=-6, dur=0.3)])
cena(1, c, pa, de, [gel(c)], [], [mesa(c), det, pp], tx)

# ---------------- T3: guardanapo + enrola a lista
c, pa, de = cam_de(2)
t_buy = tw(2, "buy")
pers = [mae(c, pose="sentado", expressao="envergonhado", olhar="dir", mao_d=mao(BEIRA[0] - 120, TAMPO_Y + 4, MAE_X)),
        pai(c, pose="em_pe", expressao="nervoso", olhar="baixo", acoes=[dict(em=round(T3 + 0.2, 2), faz="treme", dur=0.4, forca=0.003)])]
li = lista(c, desenrola=1.0, acoes=[dict(em=round(T3 + 0.3, 2), faz="muda", prop="desenrola", para=0.25, dur=1.6, curva="suave", som="whoosh", volume=0.2)])
nap = O(c, "guardanapo", "guardanapo_aq", 520, TAMPO_Y + 4, 0.8, escreve=0.0, inclina=-6,
        acoes=[dict(em=round(T3 + 0.2, 2), faz="muda", prop="escreve", para=1.0, dur=1.2, curva="linear")])
tx = [T(c, "t_tot", {"en": "TOTAL: $2,030", "pt": "TOTAL: US$ 2.030"}, round(T3 + 0.3, 2), sy=0.12, tam=66),
      T(c, "t_tot_sub", {"en": "~ R$ 11,700", "pt": "~ R$ 11.700"}, round(T3 + 0.3, 2), sy=0.17, tam=40, cor="#FFFFFF")]
pp = pipo(c, (330, TAMPO_Y + 26), olhar="dir", sobrancelha=0.2, boca="reta", acoes=[dict(em=round(t_buy, 2), faz="muda", prop="inclina", para=-5, dur=0.4)])
cena(2, c, pa, de, [gel(c)], pers, [mesa(c), li, nap, pp], tx)

# ---------------- T4: 'But': a lista dobrada em quatro; Pipo estoura
c, pa, de = cam_de(3)
t_but = tw(3, "But")
pers = [mae(c, pose="sentado", expressao="feliz", olhar="baixo", mao_d=mao(MESA_X + 90, TAMPO_Y + 4, MAE_X))]
dob = O(c, "lista_dobrada", "lista_aq", MESA_X + 100, TAMPO_Y + 24, 1.0, modo="dobrada",
        acoes=[dict(em=round(T4 + 0.1, 2), faz="entra", jeito="pop", som="pop")])
pp = pipo(c, (MESA_X + 10, TAMPO_Y + 26), olhar="dir", sobrancelha=1.2, boca="o",
          acoes=[dict(em=round(T4, 2), faz="treme", dur=round(t_but + 0.1 - T4, 2), forca=0.008), dict(em=round(t_but + 0.1, 2), faz="estoura", som="estouro")])
cena(3, c, pa, de, [gel(c)], pers, [mesa(c), dob, pp], [T(c, "t_regra", {"en": "THE 4-GIFT RULE", "pt": "A REGRA DOS 4 PRESENTES"}, T4 + 0.4, tam=64)])

# ---------------- T5: as 4 caixinhas, uma por palavra
c, pa, de = cam_de(4)
pa.update(x=0.62, y=0.62); de.update(x=0.54, y=0.55)
c = m.cam(de['zoom'], de['x'], de['y'])
tws = [tw(4, "want"), tw(4, "need"), tw(4, "wear"), tw(4, "read")]
cx_ac = [dict(em=round(tw_ - 0.25, 2), faz="muda", prop="n", para=float(i + 1), dur=0.28, curva="rapido", som="madeira", volume=0.3) for i, tw_ in enumerate(tws)]
li = lista(c, livro=0.0, acoes=[dict(em=round(tws[3], 2), faz="muda", prop="livro", para=1.0, dur=0.4)])
CX0 = 560
pp_ac = [PULA(tw_ + 0.05, 0.014) for tw_ in tws]
pp = pipo(c, (CX0 - 120, TAMPO_Y + 26), forma="pipoca", olhar="dir", boca="sorriso", sobrancelha=0.2, acoes=pp_ac)
cena(4, c, pa, de, [gel(c)], [], [mesa(c), li, caixas(c, n=0.0, x=CX0, acoes=cx_ac), pp], [T(c, "t_4", {"en": "WANT · NEED · WEAR · READ", "pt": "QUER · PRECISA · VESTIR · LER"}, T5 + 0.2, tam=54)])

# ---------------- T6: vira conversa
c, pa, de = cam_de(5)
pers = [mae(c, pose="sentado", expressao="feliz", olhar="dir", mao_d=mao(MESA_X + 90, TAMPO_Y + 4, MAE_X),
            acoes=[dict(em=round(T6 + 0.2, 2), faz="muda", prop="mao_d", para=mao(MESA_X + 92, TAMPO_Y + 6, MAE_X), dur=0.5)]),
        pai(c, x=560, pose="sentado", expressao="feliz", olhar="esq")]
ab = O(c, "lista_aberta", "lista_aq", MESA_X + 100, TAMPO_Y + 28, 1.0, modo="aberta", circulo=0.0,
       acoes=[dict(em=round(T6 + 0.3, 2), faz="muda", prop="circulo", para=1.0, dur=0.8, curva="linear")])
pp = pipo(c, (MESA_X - 20, TAMPO_Y + 26), forma="pipoca", olhar="dir", boca="sorriso",
          acoes=[PULA(T6 + 1.2 + 0.3 * k, 0.012) for k in range(4)])
cena(5, c, pa, de, [gel(c)], pers, [mesa(c), ab, caixas(c, n=4, x=640, e=0.45), pp], [])

# ---------------- T7: quadro 0 + hmm + assinatura
c, pa, de = cam_de(6)
t_perg = round(FIM - 1.5, 2)
pers = [mae(c, pose="sentado", expressao="surpreso", olhar="baixo", mao_d=mao(BEIRA[0] - 120, TAMPO_Y + 4, MAE_X)),
        pai(c, pose="em_pe", expressao="nervoso", olhar="esq")]
fr = [mesa(c), lista(c, livro=0.0), caixas(c, n=4, x=560, e=0.45),
      pipo(c, forma="pipoca", olhar="esq", boca="reta", aponta_para=[0.0, -0.4],
           acoes=[dict(em=round(T7 + 0.1, 2), faz="muda", prop="inclina", para=-6, dur=0.2),
                  dict(em=round(FIM - 1.0, 2), faz="pula", altura=0.03, som=None), dict(em=round(FIM - 0.8, 2), faz="pisca", dur=0.3),
                  dict(em=round(FIM - 0.7, 2), faz="estoura", som="estouro")])]
cena(6, c, pa, de, [gel(c)], pers, fr, [T(c, "t_final", {"en": "Four gifts: fair or too strict?", "pt": "Quatro presentes: justo ou rígido demais?"}, t_perg, tam=52)])

# ---------------- monta
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), toc=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3),
         ding=(A + "pop-sounds/pop4.ogg", 0.3), hmm_pipo=(A + "80-cc0-creature-sfx/cute_03.ogg", 0.3), caneta_riscando=(A + "100-cc0-sfx-2/sfx100v2_items_01.ogg", 0.25),
         papel_desenrolando=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), papel_enrolando=(A + "air-whoosh/whoosh_1passada.ogg", 0.2),
         corte_seco=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.25))
sfx = [[S[s["som"]][0], round(B[i] + s["em"], 2), S[s["som"]][1]] for i, t in enumerate(TR) for s in t["sfx"] if s["som"] in S]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="aquarela", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
