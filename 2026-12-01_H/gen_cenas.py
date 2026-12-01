"""cenas.json do ep024 (H, sopa de pedra no prédio) com o MOLDE H (kit2d/moldes/H.py). Coordenadas de MUNDO (px de 1080x1920) pelas câmeras."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.H import MoldeH
import predio_h as PH
TM = json.load(open(f"{HERE}/timing.json"))
m = MoldeH(TM); tw, lin = m.tw, m.lin
CC, CH, CE, CS, CP = (PH.CHAO[k] for k in ("corredor", "hall", "elevador", "salao", "portaria"))
HOMEM = dict(idade="adulto", corpo="medio", pele="media", cabelo="curto", cabelo_cor="castanho_escuro", roupa="#3E7CB1", calca="#2B2440", mochila=True, barba=True)
S301 = dict(idade="idoso", corpo="forte", pele="clara", roupa="#C9C27A", calca="#7B8A9E", sapato="#5E4630", cabelo_cor="grisalho")
BIA = dict(idade="adulto", corpo="curvilineo", cabelo="longo", cabelo_cor="castanho_escuro", roupa="#6B6F7A", pele="media")
LURDES = dict(idade="idoso", corpo="magro", cabelo="coque", cabelo_cor="grisalho", roupa="#8E4FD6", pele="clara", oculos=False)
TIAGO = dict(idade="adulto", corpo="magro", pele="escura", cabelo="curto", cabelo_cor="preto", roupa="#E88A3E", calca="#3A3F55")
MARA = dict(idade="adulto", corpo="curvilineo", pele="clara", cabelo="coque", cabelo_cor="ruivo", roupa="#58B368", calca="#2B2440")
CLEO = dict(idade="idoso", corpo="magro", pele="morena", cabelo="curto", cabelo_cor="grisalho", oculos=True, roupa="#E85A5A", calca="#5E4630")
def K(i): return ["#E85A5A", "#3E9E9E", "#F2C14E", "#8E4FD6", "#58B368", "#E88A3E"][i % 6]
def pipo(c, wx, wy, sobre, acoes=None, **kw): return m.pipo_em(c, wx, wy, 0.5, sobre, acoes or [], **kw)
def panela(c, id, wx, wy, sobre=None, **kw): return m.O(c, id, "panela", wx, wy, 1.0, plano="frente" if sobre else "fundo", sobre=sobre, **kw)
def tx(c, id, s, sy, em, cor="#FFD23F", tam=76, sx=0.5, som="pop"): return m.T(c, id, s, sx, sy, em, tam=tam, cor=cor, som=som)
def pt(c, lugar, sx, sy=0.88, acoes=None, sobre=None, **kw):
    """Pipo em coordenadas de TELA (sx, sy dos pés), escala de tela 0,55: nunca na borda nem sob a legenda (y 0,60-0,68)."""
    if sobre is None:
        wy = (c.cy + (sy - 0.5) / c.z) * 1920
        sobre = "mesa" if lugar == "salao" and 1560 <= wy <= 1840 else "prateleira" if lugar == "hall" and 1460 <= wy <= 1740 else "piso"
    return m.pipo_tela(c, sx, sy, 0.55, sobre, acoes or [], **kw)

# ===== L0 corredor do 7º andar: QUADRO 0 (porta 702 fechada com placa, olho mágico escuro, luz embaixo, panfletos + homem com panela e pedra)
KN = [0.2, 0.6, 1.0, 2.6, 3.0, 3.4]            # batidas na porta 701 (gesto + som)
HX0, HY0, PX0, PY0 = 306, 868, 790, 1150        # mão que bate (mundo) e panela na outra mão
def corr(em, z, cxw, cyw, liga, pip_x=0.86, tex=None, pipo_ac=None, hx=632, bates=()):
    c = m.camw(z, cxw, cyw)
    bat = [dict(em=t_, faz="treme", forca=5, dur=0.25) for t_ in bates]
    f = [m.porta(c, "702", 840, olho=1.0, luz=True), m.O(c, "capacho", "capacho", 840, CC + 40, 1.0, plano="fundo", sobre="piso"),
         m.O(c, "pan", "panfletos", 840, CC + 18, 1.0, plano="fundo", sobre="piso"), m.porta(c, "701", 330, olho=0.0, acoes=bat),
         m.O(c, "sap", "sapateira", 100, CC + 110, 1.0, plano="fundo", sobre="piso")]
    p = [m.pessoa(c, "homem", hx, "corredor", 1.0, acoes=[dict(em=t_, faz="pula", altura=7) for t_ in bates], expressao="neutro", pose="apontando", aponta_para=[-1, -0.12], **HOMEM), pt(c, "corredor", pip_x, 0.88, pipo_ac, olhar="esq")]
    ac = []
    for t_ in bates:                                                         # a pedra vai e volta na porta: recua, bate
        ac += [dict(em=t_ - 0.16, faz="move", para=(round((HX0 + 30) / 1080.0, 4), round(HY0 / 1920.0, 4)), dur=0.14), dict(em=t_, faz="move", para=(round((HX0 - 8) / 1080.0, 4), round(HY0 / 1920.0, 4)), dur=0.08),
               dict(em=t_ + 0.1, faz="move", para=(round(HX0 / 1080.0, 4), round(HY0 / 1920.0, 4)), dur=0.15)]
    fr = [m.O(c, "pan1", "panela", PX0, PY0, 1.0, plano="frente", parede=True, flutua="carregada na mão"),
          m.O(c, "ped", "pedra", HX0, HY0, 2.2, plano="frente", parede=True, flutua="segurada na mão (punho)", acoes=ac)]
    return m.cena(em, "corredor", c, liga, f, p, fr, [tx(c, "t0", tex, 0.115, em, tam=70)] if tex else [])
corr(0, 1.0, 540, 1040, "Ele bateu em todas as portas do prédio com uma panela vazia e uma pedra (porta 702 fechada com placa, panfletos, luz por baixo; homem batendo na 701 com a pedra, panela na outra mão)",
     pipo_ac=[dict(em=1.0, faz="olha", para="dir")], tex="NINGUÉM ABRE A 702", bates=[k for k in KN if k < 2.2])
corr(2.3, 1.3, 470, 1000, "panela vazia e uma pedra (close: ele continua batendo com a pedra na 701)", pip_x=0.88, bates=[k for k in KN if k >= 2.3])

# ===== L1 elevador + hall
c = m.camw(1.0, 540, 1000)
ELEV = [TIAGO, MARA, CLEO, BIA]
hum = [m.pessoa(c, f"m{i}", 220 + i * 210, "elevador", 1.0, dy=40 + (i % 2) * 20, expressao="neutro", segura="celular", olhar="celular", tela="msgs", **dict(ELEV[i], roupa=K(i + 1))) for i in range(4)]
m.cena(lin(1), "elevador", c, "Ninguém ali sabia o nome de ninguém (4 moradores no elevador, cada um no celular)", [m.O(c, "painel", "painel_elevador", 950, 900, 1.0, parede=True)], hum + [pt(c, "elevador", 0.5, 0.90)], [], [tx(c, "t1", "NINGUÉM SE OLHA", 0.115, lin(1))])
c = m.camw(1.0, 540, 1000)
m.cena(tw(1, "nome") - 0.2, "hall", c, "escaninhos de correio só com número (101 a 704, nenhum nome)", [m.O(c, "esc", "escaninhos", 420, 760, 1.0, parede=True, flutua="pendurado na parede")],
       [m.pessoa(c, "m", 840, "hall", 1.0, expressao="neutro", segura="celular", olhar="celular", tela="msgs", **HOMEM), pt(c, "hall", 0.3, 0.88, [dict(em=5.5, faz="olha", para="esq")])], [], [tx(c, "t1", "SÓ NÚMERO", 0.115, 5.6)])

# ===== L2 corredor 702 (porta nunca abre)
def c702(em, z, liga, tex):
    c = m.camw(z, 760, 960 if z < 1.2 else 1000)
    return m.cena(em, "corredor", c, liga, [m.porta(c, "702", 840, olho=1.0, luz=True), m.O(c, "capacho", "capacho", 840, CC + 40, 1.0, plano="fundo", sobre="piso"), m.O(c, "pan", "panfletos", 840, CC + 18, 1.0, plano="fundo", sobre="piso")],
                  [m.pessoa(c, "homem", 520, "corredor", 1.0, expressao="neutro", **HOMEM), pt(c, "corredor", 0.86, 0.88, [dict(em=lin(2), faz="olha", para="esq")], boca="triste", olhar="esq")], [], tex)
c702(lin(2), 1.0, "E a porta do setecentos e dois nunca abria (porta 702 fechada, capacho, panfletos, luz por baixo; Pipo triste)", [tx(m.camw(1.0, 760, 960), "t1", "NUNCA ABRIA", 0.115, lin(2))])

# ===== SALÃO (geometria corrigida): fogão encostado na parede AO LADO do homem, base no mesmo chão dos pés; panela na boca da esquerda
SB = CS + 60                    # chão dos pés = base do fogão
SXF = 800                       # fogão (x do centro; 650 a 950)
PXB, PYB = SXF - 70, SB - 308   # panela (base) na boca da esquerda, sobre o tampo
HM = 418                        # homem ao lado do fogão, braço estendido sobre a panela
def mao(hx, ow, feet, vy=0.5):
    """Mão de quem aponta com o braço para a direita (aponta_para [1, vy]): (x, y) de mundo."""
    n = (1 + vy * vy) ** 0.5
    return hx + 0.88 * ow + 216 / n, feet - 426 + 216 * vy / n
def fogao(c): return m.O(c, "fogao", "fogao", SXF, SB, 1.0, plano="fundo", sobre="piso", chama=1.0)
def panela(c, pedra=True, agua=1.0, ferv=1.0): return m.O(c, "panela", "panela", PXB, PYB, 1.0, plano="frente", sobre="fogao", agua=agua, fervendo=ferv, pedra=pedra, vapor=True)
def mexe(t0, t1, per=0.5, amp=9):
    ac, t, k = [], t0, 1
    while t < t1:
        ac.append(dict(em=round(t, 2), faz="gira", para=amp * k, dur=round(per * 0.9, 2))); k = -k; t += per
    return ac
def concha(c, mex): return m.O(c, "concha", "concha", PXB - 56, PYB - 67, 1.0, plano="frente", parede=True, flutua="na mão, mexendo a sopa", acoes=mex)
def homem_fogao(c, expr="neutro", acoes=None, **kw):
    return m.pessoa(c, "homem", HM, "salao", 1.0, dy=60, acoes=acoes or [], expressao=expr, pose="apontando", aponta_para=[1, 0.05], **dict(HOMEM, **kw))
def salao(em, liga, z=1.0, cx=540, cy=1000, pedra=True, ac_h=None, tex=(), pessoas=(), pip=None, expr="neutro", mex=None, extra=(), ferv=1.0, agua=1.0):
    c = m.camw(z, cx, cy)
    fr = [panela(c, pedra, agua, ferv)] + ([concha(c, mex)] if mex is not None else []) + [e(c) for e in extra]
    p = [homem_fogao(c, expr, ac_h)] + [q(c) for q in pessoas] + [pip(c) if pip else pt(c, "salao", 0.86 if z <= 1.1 else 0.84, 0.88, [dict(em=em, faz="olha", para="esq")], olhar="esq")]
    return m.cena(em, "salao", c, liga, [fogao(c)], p, fr, [t(c) for t in tex]), c

# ===== L3 salão: pedra sobre a panela, solta na água, ferve (3 planos: aberto -> close da panela)
ta3 = lin(3) + 1.0; tf = tw(3, "ferver")
def pedra_mao(c): return m.O(c, "ped", "pedra", PXB, PYB - 112, 2.0, plano="frente", parede=True, flutua="segurada na mão sobre a panela",
                              acoes=[dict(em=ta3, faz="move", para=(round(PXB / 1080.0, 4), round((PYB - 40) / 1920.0, 4)), dur=0.3), dict(em=ta3 + 0.3, faz="sai", jeito="alpha", dur=0.05)])
salao(lin(3), "No salão de festas, ele põe a pedra pra ferver (fogão aceso AO LADO dele; a mão sobre a panela solta a pedra na água)", pedra=False, agua=0.9, ferv=0.2, extra=[pedra_mao],
      tex=[lambda c: tx(c, "t1", "PEDRA NA PANELA", 0.115, lin(3))])
salao(tf - 0.2, "...pra ferver (close da panela fervendo com a pedra no fundo; ele mexe com a concha)", z=1.7, cx=640, cy=1000, mex=mexe(tf - 0.2, lin(4)), expr="charmoso")

# ===== L4 sopa de pedra / 301 chega
t301 = tw(4, "trezentos")
salao(lin(4), "Sopa de pedra, ele diz (ele mexe a panela e olha pra câmera)", mex=mexe(lin(4), t301 - 0.1), expr="charmoso", tex=[lambda c: tx(c, "t1", "SOPA DE PEDRA", 0.115, lin(4))])
salao(t301 - 0.1, "O trezentos e um desce pra ver o golpe (301 na porta do salão, desconfiado, crachá 301)", mex=mexe(t301, lin(5)),
      pessoas=[lambda c: m.pessoa(c, "v301", 190, "salao", 1.0, dy=60, expressao="bravo", pose="bracos_cruzados", cracha="301", acoes=[dict(em=t301, faz="entra", jeito="pop")], **S301)],
      tex=[lambda c: tx(c, "t1", "301 DESCONFIA", 0.115, t301)])

# ===== L5 prova: close, mexe, falta sal
salao(lin(5), "Tá quase boa. Só falta um pouquinho de sal (close nele mexendo a sopa e provando)", z=1.35, cx=600, cy=1010, mex=mexe(lin(5), lin(6)), expr="charmoso",
      ac_h=[dict(em=tw(5, "sal"), faz="expressao", para="nervoso")], tex=[lambda c: tx(c, "t1", "FALTA SAL", 0.115, tw(5, "sal"))])

# ===== L6 301 traz o sal -> JORGE; L7 504 traz cenoura -> BIA (o vizinho estende o item na direção dele)
def gente(em, liga, quem, ow, item, t_nome, nome, num, tex):
    hxv = 150
    def viz(c): return m.pessoa(c, "viz", hxv, "salao", 1.0, dy=60, expressao="feliz", pose="apontando", aponta_para=[1, 0.5], cracha=num, acoes=[dict(em=t_nome, faz="muda", prop="cracha", para=nome)], **quem)
    mx, my = mao(hxv, ow, SB)
    def it(c): return m.O(c, "item", item, mx - 6, my - 14, 1.2, plano="frente", parede=True, flutua="na mão estendida")
    return salao(em, liga, pessoas=[viz], extra=[it], expr="feliz", tex=[lambda c: tx(c, "t1", tex, 0.115, em)], mex=mexe(em, em + 2.6))
gente(lin(6), "O trezentos e um traz o sal. Prazer, Jorge (saleiro de tampa vermelha; o crachá 301 vira JORGE)", S301, 136, "saleiro", tw(6, "Jorge"), "JORGE", "301", "TRAZ O SAL")
gente(lin(7), "A quinhentos e quatro traz cenoura. Bia (saquinho com 3 cenouras; o crachá 504 vira BIA)", BIA, 90, "saquinho_cenoura", tw(7, "Bia"), "BIA", "504", "TRAZ CENOURA")

# ===== L8 salão enchendo: 5 vizinhos DIFERENTES em duas fileiras, crachás inteiros (nenhum tapa o do outro) e legíveis
def enche(em, liga, k, tex=None):
    c = m.camw(1.0, 540, 1000)
    V = [("JORGE", S301, 355, 40), ("MARA", MARA, 725, 40), ("BIA", BIA, 170, 150), ("TIAGO", TIAGO, 540, 150), ("CLEO", CLEO, 910, 150)]   # fundo primeiro: a fileira da frente tapa só o corpo, nunca o crachá do fundo
    pp = []
    for i, (n, q, x, dy) in enumerate(V):
        pp.append(m.pessoa(c, f"g{i}", x, "salao", 1.0, dy=dy, expressao="feliz", cracha=n if i in (0, 2) or i < k else str(100 * (i + 2) + i + 1),
                           acoes=[dict(em=em + 0.3 + i * 0.35, faz="muda", prop="cracha", para=n)] if i not in (0, 2) and i < k else [], **q))
    pp.append(pt(c, "salao", 0.86, 0.90, [dict(em=em, faz="pula", altura=10)], olhar="esq"))
    fr = [m.O(c, "lg0", "legumes", 300, 1700, 1.0, plano="frente", sobre="mesa", qual="batata"), m.O(c, "lg1", "legumes", 480, 1706, 1.0, plano="frente", sobre="mesa", qual="cebola"),
          m.O(c, "lg2", "legumes", 650, 1700, 1.0, plano="frente", sobre="mesa", qual="couve"), m.O(c, "lg3", "legumes", 820, 1706, 1.0, plano="frente", sobre="mesa", qual="linguica"),
          m.O(c, "tg0", "tigela", 140, 1706, 1.0, plano="frente", sobre="mesa", cor="#6FA8DC"), m.O(c, "tg1", "tigela", 560, 1730, 1.0, plano="frente", sobre="mesa", cor="#E88A3E", sopa=True)]
    return m.cena(em, "salao", c, liga, [], pp, fr, tex(c))
enche(lin(8), "Batata, cebola, couve (moradores diferentes trazendo legumes; crachás de número viram nomes)", 3, lambda c: [tx(c, "t1", "VIRA NOME", 0.115, lin(8), som="pop2")])
enche(tw(8, "Gente"), "Gente que dividia elevador há dez anos, se apresentando de concha na mão (5 moradores em duas fileiras, nomes legíveis)", 5, lambda c: [tx(c, "t1", "10 ANOS NO ELEVADOR", 0.115, tw(8, "Gente"), tam=66)])

# ===== L9 ele enche o prato (prato apoiado na outra boca do fogão), Pipo repara
t9 = lin(9)
salao(t9, "Mas ele não toma uma colher (ele enche um prato fundo no fogão; Pipo arregala os olhos)", z=1.5, cx=560, cy=1040, mex=mexe(t9, lin(10)), ferv=0.3, expr="neutro",
      extra=[lambda c: m.O(c, "prato", "prato_sopa", SXF + 70, PYB, 1.0, plano="frente", sobre="fogao")],
      pip=lambda c: pt(c, "salao", 0.86, 0.90, [dict(em=t9, faz="olha", para="esq"), dict(em=t9 + 0.2, faz="squash", forca=0.12)], boca="o", olhar="esq"),
      tex=[lambda c: tx(c, "t1", "NÃO TOMA NADA", 0.115, t9)])

# ===== L10 sobe pro 702 com o prato NA MÃO (braço estendido, prato sobre a palma; anda junto com ele)
def corr_porta(c): return [m.porta(c, "702", 840, olho=1.0, luz=True), m.O(c, "capacho", "capacho", 840, CC + 40, 1.0, plano="fundo", sobre="piso"), m.O(c, "pan", "panfletos", 840, CC + 18, 1.0, plano="fundo", sobre="piso")]
CF = CC + 60                    # pés no corredor
c = m.camw(1.0, 640, 960); h0, h1 = 140, 580; mx0, my0 = mao(h0, 110, CF); mx1, _ = mao(h1, 110, CF)
m.cena(lin(10), "corredor", c, "Enche o primeiro prato e sobe pro setecentos e dois (o homem anda no corredor do 7º com o prato na mão estendida; porta 702 e panfletos)", corr_porta(c),
       [m.pessoa(c, "homem", h0, "corredor", 1.0, pose="apontando", aponta_para=[1, 0.5], acoes=[dict(em=lin(10) + 0.2, faz="move", para=(round(h1 / 1080.0, 4), round((CF - 338) / 1920.0, 4)), dur=2.4)], **HOMEM), pt(c, "corredor", 0.86, 0.88, olhar="esq")],
       [m.O(c, "prato", "prato_sopa", mx0, my0 - 14, 1.3, plano="frente", parede=True, flutua="carregado na palma da mão estendida", acoes=[dict(em=lin(10) + 0.2, faz="move", para=(round(mx1 / 1080.0, 4), round((my0 - 14) / 1920.0, 4)), dur=2.4)])],
       [tx(c, "t1", "O PRIMEIRO PRATO", 0.115, lin(10))])

# ===== L11 a porta abre: Pipo estoura (aberto), depois CLOSE de Dona Lurdes vendo UM prato (olhos brilham -> sorriso)
ta = tw(11, "abre"); HP = 480; px_, py_ = mao(HP, 110, CF)
def prato_porta(c): return m.O(c, "prato", "prato_sopa", px_, py_ - 14, 1.3, plano="frente", parede=True, flutua="carregado na palma da mão estendida")
def lurdes_cena(em, liga, z, cx, cy, expr, acs=(), pip=None, tex=(), cam_acoes=None, ent=False, porta_luz=False):
    c = m.camw(z, cx, cy)
    f = [m.porta(c, "702", 840, abre=1.0 if not ent else 0.0, olho=0.0, luz=porta_luz, acoes=[dict(em=ta, faz="muda", prop="abre", para=1.0, dur=0.9, curva="suave")] if ent else []), m.O(c, "capacho", "capacho", 840, CC + 40, 1.0, plano="fundo", sobre="piso")]
    p = [m.pessoa(c, "lurdes", 840, "corredor", 1.0, dy=20, expressao=expr, acoes=list(acs) + ([dict(em=ta, faz="entra", jeito="aparece")] if ent else []), **LURDES),
         m.pessoa(c, "homem", HP, "corredor", 1.0, expressao="surpreso" if ent else "feliz", pose="apontando", aponta_para=[1, 0.5], **HOMEM), pip(c)]
    fr = [m.O(c, "bengala", "bengala", 930, CC + 20, 1.0, plano="frente", sobre="piso"), prato_porta(c)]
    return m.cena(em, "corredor", c, liga, f, p, fr, [t(c) for t in tex], **({"acoes": cam_acoes} if cam_acoes else {}))
lurdes_cena(lin(11), "A porta abre (porta 702 abre, Dona Lurdes de bengala aparece; o homem estende o prato; Pipo estoura)", 1.2, 760, 980, "surpreso", ent=True, porta_luz=True,
            pip=lambda c: pt(c, "corredor", 0.80, 0.90, [dict(em=ta - 0.05, faz="estoura", som="estouro", volume=0.6), dict(em=ta + 0.4, faz="pula", altura=24)], olhar="esq"),
            tex=[lambda c: tx(c, "t1", "A PORTA ABRE", 0.115, ta, tam=92, som="pop2")], cam_acoes=[dict(em=ta - 0.05, faz="flash", dur=0.25), dict(em=ta - 0.05, faz="soco", forca=0.07)])
tcl = ta + 0.55
lurdes_cena(tcl, "CLOSE de Dona Lurdes vendo UM prato na porta: os olhos brilham, a emoção sobe, vira sorriso (Pipo pipoca)", 2.0, 800, 960, "surpreso",
            acs=[dict(em=tcl + 0.25, faz="expressao", para="triste"), dict(em=tcl + 0.85, faz="expressao", para="feliz")],
            pip=lambda c: pt(c, "corredor", 0.80, 0.90, forma="pipoca", olhar="esq"), tex=[lambda c: tx(c, "t1", "UM PRATO SÓ", 0.115, tcl, tam=84)])
t2 = lin(12)
lurdes_cena(t2, "Dona Lurdes, oitenta anos (close nela com o homem e o prato)", 1.5, 820, 1000, "feliz", pip=lambda c: pt(c, "corredor", 0.80, 0.90, forma="pipoca", olhar="esq"),
            tex=[lambda c: tx(c, "t1", "DONA LURDES, 80", 0.115, t2, cor="#FFFFFF", tam=72)])
t2b = tw(12, "sozinha")
lurdes_cena(t2b, "morava sozinha ali desde que o prédio nasceu (plano aberto: ela na porta aberta, o homem com o prato)", 1.0, 760, 1000, "triste", acs=[dict(em=tw(12, "prédio"), faz="expressao", para="feliz")],
            pip=lambda c: pt(c, "corredor", 0.80, 0.90, forma="pipoca", olhar="esq"), tex=[lambda c: tx(c, "t1", "SOZINHA", 0.115, t2b, cor="#FFFFFF", tam=72)])

# ===== L13 "o prédio inteiro aprendeu o nome dela": 1) caixa de correio (702 = Lurdes), 2) salão com Lurdes e os vizinhos
t13 = lin(13); t13b = tw(13, "aprendeu") - 0.1
c = m.camw(1.0, 540, 1000)
m.cena(t13, "hall", c, "Naquela noite, o escaninho 702 agora com um papelzinho 'Lurdes' (hall; o protagonista olha; Pipo pipoca na prateleira)", [m.O(c, "esc", "escaninhos", 420, 760, 1.0, parede=True, flutua="pendurado na parede", lurdes=1.0)],
       [m.pessoa(c, "homem", 850, "hall", 1.0, expressao="feliz", **HOMEM), pt(c, "hall", 0.3, 0.88, forma="pipoca")], [], [tx(c, "t1", "702 = LURDES", 0.115, t13, cor="#FFD23F")])
c = m.camw(1.0, 540, 1000)
pp = [m.pessoa(c, "lurdes", 540, "salao", 1.0, dy=150, expressao="feliz", cracha="LURDES", **LURDES), m.pessoa(c, "homem", 170, "salao", 1.0, dy=150, expressao="feliz", **HOMEM),
      m.pessoa(c, "mara", 910, "salao", 1.0, dy=150, expressao="feliz", cracha="MARA", **MARA), m.pessoa(c, "jorge", 355, "salao", 1.0, dy=40, expressao="feliz", cracha="JORGE", **S301),
      m.pessoa(c, "bia", 725, "salao", 1.0, dy=40, expressao="feliz", cracha="BIA", **BIA), pt(c, "salao", 0.80, 0.90, forma="pipoca", olhar="esq")]
m.cena(t13b, "salao", c, "o prédio inteiro aprendeu o nome dela (Dona Lurdes na cabeceira da festa com crachá LURDES, Jorge, Bia, Mara e o homem em volta)", [], pp,
       [m.O(c, "prato", "prato_sopa", 540, 1706, 1.0, plano="frente", sobre="mesa"), m.O(c, "tg", "tigela", 300, 1710, 1.0, plano="frente", sobre="mesa", cor="#E88A3E", sopa=True)], [tx(c, "t1", "O NOME DELA", 0.115, t13b, cor="#FFFFFF")])

# ===== L14 lava a pedra e guarda no BOLSO desenhado da camisa; depois close (pedra pra fora do bolso)
t14 = lin(14); tg = tw(14, "guardou"); tn = tw(14, "Nunca")
BX, BY = 630 - 48, 930                      # bolso no peito (do lado esquerdo da tela)
def pia_cena(em, z, cx, cy, pipo_sx, pipo_sy, tex, liga, pedra_obj=True, sai=True):
    c = m.camw(z, cx, cy)
    mx, my = mao(630, 110, CS - 10 + 0, 0.1)
    ped = [m.O(c, "pedra", "pedra", mx, my + 6, 2.0, plano="frente", parede=True, flutua="na mão debaixo da torneira", molhada=1.0,
               acoes=[dict(em=tg, faz="move", para=(round(BX / 1080.0, 4), round((BY - 26) / 1920.0, 4)), dur=0.6), dict(em=tg + 0.6, faz="sai", jeito="alpha", dur=0.05)])] if pedra_obj else []
    bolso = m.O(c, "bolso", "bolso", BX, BY, 0.85, plano="frente", parede=True, flutua="remendo costurado na camisa", pedra=0.0 if pedra_obj else 1.0,
                acoes=[dict(em=tg + 0.6, faz="muda", prop="pedra", para=1.0, dur=0.3)] if pedra_obj else [])
    return m.cena(em, "salao", c, liga, [m.O(c, "torn", "pia", 880, 880, 1.0, parede=True, flutua="presa na bancada")],
                  [m.pessoa(c, "homem", 630, "salao", 1.0, dy=-10, expressao="charmoso", pose="apontando", aponta_para=[1, 0.1], **HOMEM), m.pipo_tela(c, pipo_sx, pipo_sy, 0.55, "bancada", [], forma="pipoca", olhar="esq")],
                  ped + [bolso, m.O(c, "pano", "pano_prato", 960, 930, 1.0, plano="frente", parede=True, flutua="pendurado na bancada")] if False else ped + [bolso], [tx(c, "t1", tex, 0.115, em)])
pia_cena(t14, 1.3, 820, 1000, 0.80, 0.473, "LAVOU A PEDRA", "Ele lavou a pedra e guardou no bolso (pia do salão, pedra molhada na mão; a pedra vai pro bolso desenhado da camisa)")
pia_cena(tn, 1.8, 760, 880, 0.80, 0.575, "NÃO FOI A PEDRA", "Nunca foi a pedra que deu o gosto (close nele com a ponta da pedra no bolso)", pedra_obj=False)

# ===== L15 portaria + celular com o grupo
c = m.camw(1.0, 540, 1000); t15 = lin(15); tm = tw(15, "Manda")
m.cena(t15, "portaria", c, "Dizem que um frade português fez igual (o homem sai pela portaria à noite; carro estacionado na rua; lenda da sopa de pedra)",
       [m.O(c, "carro", "carro_rua", 800, 1800, 1.0, plano="fundo", sobre="rua")],
       [m.pessoa(c, "homem", 540, "portaria", 1.0, dy=60, expressao="charmoso", **HOMEM), pt(c, "portaria", 0.20, 0.90, forma="pipoca")], [], [tx(c, "t1", "lenda da sopa de pedra", 0.115, t15, cor="#FFFFFF", tam=64)])
c = m.camw(1.0, 540, 1000)
m.cena(tm - 0.05, "portaria", c, "Manda pro grupo do seu prédio (celular com o grupo CONDOMÍNIO e a seta de enviar)", [],
       [m.pessoa(c, "homem", 400, "portaria", 1.0, dy=60, expressao="feliz", segura="celular", olhar="celular", tela="grupo", titulo="CONDOMÍNIO", envio=0.0, acoes=[dict(em=tm + 0.2, faz="muda", prop="envio", para=1.0, dur=1.2, curva="linear")], **HOMEM),
        pt(c, "portaria", 0.78, 0.90, forma="pipoca", olhar="esq")], [], [tx(c, "t1", "MANDA NO GRUPO DO PRÉDIO", 0.115, tm, tam=64)])

SF = "assets/sfx/100-cc0-sfx-2/"; MU = "assets/musica/"
tv = 0
sfx = [["assets/sfx/memes/riser.ogg", 0, 0.0], [SF + "sfx100v2_wood_hit_01.ogg", 0.2, 0.7], [SF + "sfx100v2_wood_hit_02.ogg", 0.6, 0.7], [SF + "sfx100v2_wood_hit_01.ogg", 1.0, 0.7], [SF + "sfx100v2_wood_hit_02.ogg", 2.6, 0.7], [SF + "sfx100v2_wood_hit_01.ogg", 3.0, 0.7], [SF + "sfx100v2_wood_hit_02.ogg", 3.4, 0.7],
       ["assets/sfx/escritorio-cc0/msg.wav", lin(1) + 0.5, 0.35], [SF + "sfx100v2_door_03.ogg", lin(2) + 0.2, 0.3],
       ["assets/sfx/fire-crackling/fire-1_0.ogg", lin(3) + 0.1, 0.4], [SF + "sfx100v2_switch_01.ogg", lin(3), 0.6],
       ["assets/sfx/3-pop-sounds/pop2.ogg", tw(6, "Jorge"), 0.5], ["assets/sfx/3-pop-sounds/pop3.ogg", tw(7, "Bia"), 0.5], ["assets/sfx/3-pop-sounds/pop1.ogg", lin(8), 0.4],
       ["assets/sfx/3-pop-sounds/pop2.ogg", tw(8, "Gente"), 0.4], ["assets/sfx/3-pop-sounds/pop3.ogg", tw(8, "Gente") + 1.2, 0.4],
       [SF + "sfx100v2_footstep_01.ogg", lin(10) + 0.5, 0.35], [SF + "sfx100v2_footstep_02.ogg", lin(10) + 1.0, 0.35], [SF + "sfx100v2_footstep_01.ogg", lin(10) + 1.5, 0.35], [SF + "sfx100v2_footstep_02.ogg", lin(10) + 2.0, 0.35],
       ["assets/sfx/memes/riser.ogg", round(ta - 1.8, 2), 0.55], [SF + "sfx100v2_door_02.ogg", ta, 0.7], ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", round(ta - 0.05, 2), 0.8],
       ["assets/sfx/3-pop-sounds/pop2.ogg", round(ta - 0.05, 2), 1.0],
       [["assets/musica/adventure-intro-title-cinematic-epic/Adventure%20Theme%20Intro.wav", 13.0, 20.0, 0.8], round(ta - 0.05, 2), 0.16],
       [SF + "sfx100v2_loop_water_01.ogg", lin(14), 0.3], ["assets/sfx/3-pop-sounds/pop1.ogg", t15, 0.3], ["assets/sfx/3-pop-sounds/pop3.ogg", ta3 + 0.3, 0.55], ["assets/sfx/3-pop-sounds/pop2.ogg", tg + 0.6, 0.4], ["assets/sfx/escritorio-cc0/msg.wav", tm + 0.2, 0.45]]
CFG = m.monta(sfx=sfx, musica="misterio", musica_inicio=0, silencios=[[round(lin(9) - 0.1, 2), round(ta - 0.1, 2)]], musica_ganho=1.6, volume_whoosh=0.0)
for e in m.valida(aviso=True): print("VALIDA:", e)
m.salva(CFG, HERE); print("cenas:", len(m.cenas))
