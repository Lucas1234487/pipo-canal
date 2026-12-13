"""cenas.json do 2026-12-14_M (gorjeta de Natal do carteiro: US$ 20 na caixa x regra do USPS), estilo hq_quadrinho em TELA CHEIA (fundo_estilo False:
nada de paineis nem sarjeta, so o traco, o carimbo e as pilulas), lugar unico `rua` (kit2d/cenarios2.py), dia.
Derivado de decupagem.json T1..T8 reancorado no timing.json EN real. Posicoes em px de MUNDO (1080x1920); at() projeta pela camera da cena.
Adereços novos (kit2d/correio_m.py, com teste): caixa_correio, nota_20, cartao_cafe, cartao_visa.
atalho: o fundo e' a rua da biblioteca (predios e loja da casa), nao as fachadas teal/coral/amarelo da decupagem; cy da camera 0,58 (nao 0,5) para os pes
ficarem acima da legenda (y 0,76); vizinho em x 0,20 (nao 0,14) para nao sair do quadro com zoom 1,3."""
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
MC.LUGARES["rua_m"] = dict(cenario="rua", luz="dia", paleta="mostarda", extras={}, chao_y=1290,
                           descricao="rua de bairro em dezembro (predios, calcada, caixa de correio de poste)", superficies={"piso": 0, "caixa": 992})
m = Molde("rua_m", TM)
tw = m.tw
LUG = "rua: calcada de bairro de manha em dezembro (predios, loja, semaforo), caixa de correio de poste na calcada"
PX, PY = 1080.0, 1920.0
GY = 1296                      # y de MUNDO dos pes na calcada

E_H = D.escala_motor(1.0, "frente", "humano")
E_J = D.escala_motor(0.95, "frente", "humano")
E_PIPO = D.escala_motor(0.244, "frente", "pipo")
CX_, VX_, JX_, MBX = 690, 200, 880, 400          # carteiro, vizinho, vizinho jovem, caixa de correio
CART = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="media", roupa="#2B4C8C", calca="#1E3560", sapato="#2B2B38", bone="#2B4C8C")
VIZ = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="clara", roupa="#8E2C3A", calca="#8E2C3A", sapato="#E8D8C0")
JOV = dict(idade="adulto", corpo="magro", cabelo="curto", cabelo_cor="loiro", pele="clara", roupa="#E0A526", calca="#3F6FC8", sapato="#F2F2F2", fone=True)
B = [t["inicio"] for t in TR] + [TR[-1]["fim"]]
T1, T2, T3, T4, T5, T6, T7, T8, FIM = B
t_cash = tw(3, "cash")
t_dollar = tw(3, "dollar")
t_venmo = tw(4, "Venmo")
t_visa = tw(4, "Visa")
t_card = tw(5, "card", 1) if False else tw(5, "coffee")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def mw(c, wx, wy):
    return [round(v, 4) for v in c.mundo(*at(c, wx, wy))]


def hum(c, id, pos, E, perfil, acoes=None, **kw):
    sx, sy = at(c, *pos)
    return m.humano(c, id, sx, sy, E * c.z, acoes=acoes or [], sobre="piso", permite_sobre_rosto=True, **dict(perfil, **kw))


def carteiro(c, acoes=None, **kw):
    kw.setdefault("olhar", "esq")
    return hum(c, "carteiro", (CX_, GY), E_H, CART, acoes, **kw)


def vizinho(c, x=VX_, acoes=None, **kw):
    kw.setdefault("olhar", "dir")
    return hum(c, "vizinho", (x, GY), E_H, VIZ, acoes, **kw)


def pipo(c, pos, forma=None, olhar="dir", acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw.setdefault("sombra_larg", 1.4)
    kw.setdefault("acessorio", "gorro_lofi")
    return m.pipo(c, sx, sy, E_PIPO * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="caixa", **kw)


def obj(c, id, tipo, wx, wy, e, lay="frente", acoes=None, base=False, **kw):
    sx, sy = at(c, wx, wy)
    if base:
        return m.obj(c, id, tipo, sx, sy, e * c.z, acoes=acoes or [], plano=lay, sobre="piso", sombra=False, **kw)
    return m.obj(c, id, tipo, sx, sy, e * c.z, acoes=acoes or [], plano=lay, parede=True, flutua="na mao / preso a caixa", sombra=False, **kw)


MB_E = 0.7
MB_TOP = GY - 445 * MB_E          # y do topo da caixa de correio
PIPO_BOX = (MBX - 20, MB_TOP + 8)   # pes da Pipo no tampo


def caixa(c, **kw):
    kw.setdefault("cartao", True)
    return obj(c, "caixa_correio", "caixa_correio", MBX, GY, MB_E, lay="fundo", base=True, **kw)


def pilula(c, tr, k, sy=0.12, tam=62, fundo="#1F3A6B"):
    x = tr["texto_tela"][k]
    ex = {"fundo": fundo}
    if x.get("sub"):
        ex["sub"] = x["sub"]
    e = m.texto(c, f"{tr['id']}_{k}", x["texto"], 0.5, sy, round(tr["inicio"] + x["em"], 2), tam=tam, cor="#FFFFFF", extra=ex, som=None)
    e["sx_"], e["sy_"] = 0.5, sy
    return e


def cam_de(tr, cy=0.58, cx=None):
    cm = tr["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=0.5, y=0.5)
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    for d in (de, pa):
        d["y"] = cy if d["zoom"] >= 1.25 else 0.5
        d["x"] = d["x"] if cx is None else cx
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    tr = TR[i]
    d = round(tr["fim"] - tr["inicio"], 2)
    ac = []
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac = [dict(em=tr["inicio"], faz="zoom", para=pa["zoom"], dur=d), dict(em=tr["inicio"], faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:    # a pilula acompanha a camera (fica no mesmo lugar da tela)
            e.setdefault("acoes", []).append(dict(em=tr["inicio"], faz="move", para=[round(v, 4) for v in c2.mundo(e["sx_"], e["sy_"])], dur=d))
    for e in tx:
        pass
    m.cena(tr["inicio"], c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG, acoes=ac, fundo_estilo=False, **kw)
    for e in tx:
        e.pop("sx_", None); e.pop("sy_", None)


PULA = lambda t, alt=0.012: dict(em=round(t, 2), faz="pula", altura=alt, som=None)
# maos: coordenadas locais do humano (x p/ lado, y 0 = quadril, pes em +338)
def loc(pos, E, dx, dy):
    return pos[0] + dx * E, pos[1] - (338 - dy) * E


MAO_E = [-205, -70]     # braco esticado do carteiro para a esquerda da tela
NOTA_C = loc((CX_, GY), E_H, MAO_E[0] - 14, MAO_E[1])

# ---------------------------------------------------------------- T1 (quadro 0): carteiro com a nota esticada como batata quente
c, pa, de = cam_de(TR[0])
pers = [vizinho(c, acoes=[PULA(T1 + 0.5, 0.008)], pose="acenando", expressao="feliz"),
        carteiro(c, pose="em_pe", expressao="nervoso", mao_e=MAO_E, acoes=[dict(em=0.2, faz="treme", dur=0.5, forca=0.004)]),
        pipo(c, PIPO_BOX, olhar="dir", sobrancelha=0.0, boca="reta")]
fr = [obj(c, "nota_20", "nota_20", NOTA_C[0], NOTA_C[1], 0.6, suor=True, inclina=-18)]
cena(0, c, pa, de, [caixa(c)], pers, fr, [pilula(c, TR[0], 0)])

# ---------------------------------------------------------------- T2: rebobina; vizinho cola a nota; caixas do fundo soltam notas (1 em 4)
c, pa, de = cam_de(TR[1])
fu = [caixa(c, cartao=True)]
for k in range(4):
    x = 640 + k * 120
    fu.append(obj(c, f"cx{k}", "caixa_correio", x, GY - 40, 0.34, lay="fundo", base=True, cartao=False))
nota_f = obj(c, "nota_f", "nota_20", 640, GY - 40 - 445 * 0.34, 0.24, inclina=-10,
             acoes=[dict(em=round(T2 + 0.9, 2), faz="entra", jeito="pop", som=None)])
pers = [vizinho(c, x=MBX - 160, pose="apontando", aponta_para=[0.6, -0.1], expressao="feliz"),
        carteiro(c, pose="em_pe", expressao="neutro", olhar="esq"),
        pipo(c, PIPO_BOX, olhar="dir", sobrancelha=0.6, boca="reta", acoes=[dict(em=round(T2 + 0.8, 2), faz="muda", prop="inclina", para=-6, dur=0.3)])]
cena(1, c, pa, de, fu, pers, [nota_f], [pilula(c, TR[1], 0), pilula(c, TR[1], 1, sy=0.20)])

# ---------------------------------------------------------------- T3: vizinho jovem enfia nota na propria caixa
c, pa, de = cam_de(TR[2])
JC = (700, GY)
fu = [caixa(c, aberta=0.4, cartao=False)]
pers = [hum(c, "vizinho_jovem", (JX_ - 150, GY), E_J, JOV, [PULA(T3 + 0.6, 0.008)], pose="em_pe", expressao="nervoso", olhar="esq", mao_e=[-150, -20]),
        pipo(c, PIPO_BOX, olhar="dir", sobrancelha=0.2, boca="sorriso")]
fr = [obj(c, "nota_j", "nota_20", *loc((JX_ - 150, GY), E_J, -164, -20), 0.5, inclina=-12)]
cena(2, c, pa, de, fu, pers, fr, [pilula(c, TR[2], 0)])

# ---------------------------------------------------------------- T4: NO CASH; Pipo estoura em 'cash'
c, pa, de = cam_de(TR[3], cy=0.52)
nota = obj(c, "nota_20", "nota_20", NOTA_C[0], NOTA_C[1], 0.6, suor=True, inclina=-18)
stamp = m.obj(c, "carimbo_no", "carimbo", *at(c, NOTA_C[0] + 10, NOTA_C[1] - 30), 0.5 * c.z, plano="frente", parede=True, flutua="carimbo batendo na nota", sombra=False,
              texto={"en": "NO CASH", "pt": "SEM DINHEIRO"}, tam=64, inclina=-12,
              acoes=[dict(em=round(T4 + 0.25, 2), faz="entra", jeito="pop", som="carimbo")])
pers = [vizinho(c, pose="em_pe", expressao="surpreso", acoes=[]),
        carteiro(c, pose="em_pe", expressao="nervoso", mao_e=MAO_E),
        pipo(c, PIPO_BOX, olhar="dir", sobrancelha=1.2, boca="o",
             acoes=[dict(em=round(t_cash - 0.7, 2), faz="treme", dur=0.65, forca=0.008), dict(em=round(t_cash + 0.05, 2), faz="estoura", som="estouro")])]
cena(3, c, pa, de, [caixa(c)], pers, [nota, stamp], [pilula(c, TR[3], 0)])

# ---------------------------------------------------------------- T5: carteiro devolve a nota para a caixa; Pipo pipoca espia
c, pa, de = cam_de(TR[4])
nota = obj(c, "nota_20", "nota_20", NOTA_C[0], NOTA_C[1], 0.6, inclina=-18,
           acoes=[dict(em=round(T5 + 0.3, 2), faz="move", para=mw(c, MBX + 10, MB_TOP + 90), dur=0.7, curva="suave")])
pers = [vizinho(c, pose="em_pe", expressao="triste", olhar="dir"),
        carteiro(c, pose="em_pe", expressao="neutro", mao_e=MAO_E, acoes=[dict(em=round(T5 + 0.3, 2), faz="muda", prop="expressao", para="neutro", dur=0.1)]),
        pipo(c, PIPO_BOX, forma="pipoca", olhar="dir", sobrancelha=0.4, boca="o")]
cena(4, c, pa, de, [caixa(c, aberta=1.0)], pers, [nota], [])

# ---------------------------------------------------------------- T6: Venmo e Visa gift recebem carimbo NO; Pipo pipoca se abaixa
c, pa, de = cam_de(TR[5])
VZ = MBX - 170
cel = obj(c, "celular", "celular", VZ + 70, GY - 330, 0.2, tela="feed", acoes=[dict(em=round(T6, 2), faz="entra", jeito="pop", som=None),
          dict(em=round(t_visa - 0.15, 2), faz="sai", jeito="pop", som=None)])
visa = obj(c, "cartao_visa", "cartao_visa", VZ + 70, GY - 330, 0.7, acoes=[dict(em=round(t_visa - 0.15, 2), faz="entra", jeito="pop", som=None)])
st1 = m.obj(c, "no1", "carimbo", *at(c, VZ + 70, GY - 330), 0.4 * c.z, plano="frente", parede=True, flutua="carimbo sobre o celular", sombra=False,
            texto={"en": "NO", "pt": "NÃO"}, tam=80, inclina=-14, acoes=[dict(em=round(t_venmo + 0.1, 2), faz="entra", jeito="pop", som="carimbo"),
            dict(em=round(t_visa - 0.15, 2), faz="sai", jeito="pop", som=None)])
st2 = m.obj(c, "no2", "carimbo", *at(c, VZ + 70, GY - 330), 0.4 * c.z, plano="frente", parede=True, flutua="carimbo sobre o cartao", sombra=False,
            texto={"en": "NO", "pt": "NÃO"}, tam=80, inclina=10, acoes=[dict(em=round(t_visa + 0.35, 2), faz="entra", jeito="pop", som="carimbo")])
pers = [vizinho(c, x=VZ, pose="em_pe", expressao="envergonhado", mao_d=[160, -70]),
        carteiro(c, pose="bracos_cruzados", expressao="neutro", olhar="esq", acoes=[dict(em=round(T6 + 0.2, 2), faz="treme", dur=0.4, forca=0.004), dict(em=round(t_visa, 2), faz="treme", dur=0.4, forca=0.004)]),
        pipo(c, PIPO_BOX, forma="pipoca", olhar="esq", acoes=[PULA(t_venmo + 0.1, 0.008), PULA(t_visa + 0.35, 0.008)])]
cena(5, c, pa, de, [caixa(c)], pers, [cel, visa, st1, st2], [pilula(c, TR[5], 0, tam=54)])

# ---------------------------------------------------------------- T7: cartao de cafe: vizinho entrega, carteiro guarda no bolso; Pipo bate palminhas
c, pa, de = cam_de(TR[6])
CAF0 = (MBX + 70, MB_TOP + 105)
CAF1 = loc((VX_ + 120, GY), E_H, 160, -40)
CAF2 = loc((CX_, GY), E_H, -20, 70)
cafe = obj(c, "cartao_cafe", "cartao_cafe", CAF0[0], CAF0[1], 0.4, acoes=[
    dict(em=round(T7 + 0.4, 2), faz="move", para=mw(c, MBX + 160, GY - 190), dur=0.5, curva="suave"),
    dict(em=round(T7 + 1.5, 2), faz="move", para=mw(c, CX_ - 60, GY - 230), dur=0.5, curva="suave"),
    dict(em=round(T7 + 2.1, 2), faz="sai", jeito="pop", som=None)])
pers = [vizinho(c, x=MBX - 150, pose="apontando", aponta_para=[0.5, -0.1], expressao="feliz", acoes=[PULA(T7 + 0.4, 0.008)]),
        carteiro(c, pose="em_pe", expressao="feliz", olhar="esq", mao_e=[-170, -90], acoes=[dict(em=round(T7 + 1.8, 2), faz="muda", prop="mao_e", para=[-20, 30], dur=0.4)]),
        pipo(c, PIPO_BOX, forma="pipoca", olhar="dir", boca="sorriso", acoes=[PULA(T7 + 1.2 + 0.25 * k, 0.012) for k in range(4)])]
cena(6, c, pa, de, [caixa(c, cartao=False)], pers, [cafe], [pilula(c, TR[6], 0, tam=40)])

# ---------------------------------------------------------------- T8: quadro 0 + Pipo hmm, pula, pisca, estouro
c, pa, de = cam_de(TR[7])
pers = [vizinho(c, pose="acenando", expressao="feliz", acoes=[PULA(T8 + 0.5, 0.008)]),
        carteiro(c, pose="em_pe", expressao="nervoso", mao_e=MAO_E),
        pipo(c, PIPO_BOX, forma="pipoca", olhar="esq", boca="reta", aponta_para=[0.0, -0.4],
             acoes=[dict(em=round(T8 + 0.55, 2), faz="pula", altura=0.03, som=None), dict(em=round(T8 + 0.75, 2), faz="pisca", dur=0.3),
                    dict(em=round(T8 + 0.85, 2), faz="estoura", som="estouro")])]
fr = [obj(c, "nota_20", "nota_20", NOTA_C[0], NOTA_C[1], 0.6, suor=True, inclina=-18)]
cena(7, c, pa, de, [caixa(c, cartao=True)], pers, fr, [pilula(c, TR[7], 0, tam=46)])

# ---------------------------------------------------------------- monta
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), rebobina=(A + "a-slide-pop-sound/slidepop_0.mp3", 0.25), pop=(A + "3-pop-sounds/pop2.ogg", 0.35),
         tilim=(A + "pop-sounds/pop7.ogg", 0.3), carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.4), pop_pipo=(A + "3-pop-sounds/pop2.ogg", 0.35),
         toc=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3), ding=(A + "pop-sounds/pop4.ogg", 0.3), hmm_pipo=(A + "80-cc0-creature-sfx/cute_03.ogg", 0.3))
sfx = [[S[s["som"]][0], round(t["inicio"] + s["em"], 2), S[s["som"]][1]] for t in TR for s in t["sfx"] if s["som"] in S]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="hq_quadrinho", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
