"""cenas.json do 2026-12-08_C (olho de rena, aquarela): curral de renas no Artico (inverno -> verao -> noite) e corte do olho.
Derivado de decupagem.json: T1..T9 = cenas com os mesmos inicio/fim, REANCORADOS nas palavras do timing.json EN real.
Posicoes em px de MUNDO (1080x1920); at() projeta para a tela pela camera da cena. Alturas: regua da decupagem (kit/decupagem.altura_px)."""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar
import decupagem as D

AQ = carregar("aquarela")
TM = json.load(open(f"{HERE}/timing.json"))
PX, PY = 1080.0, 1920.0

MC.LUGARES["curral"] = dict(cenario="chapado", luz="noite", paleta="noite", extras={}, chao_y=1100,
                            descricao="curral de renas no Artico noruegues em aquarela", superficies={"piso": 0})
m = Molde("curral", TM)
m.BASE.update({k: v[0] for k, v in AQ.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin

L_INV = "curral_inverno: curral de renas no Artico noruegues em aquarela, cerca de madeira, betulas, neve, colinas, crepusculo azul de inverno"
L_VER = "curral_verao: o MESMO curral no verao, grama verde, betulas com folha, sol da meia-noite dourado no horizonte"
L_NOI = "curral_noite: o mesmo curral de neve a noite, noite azul fechada, neve caindo"
L_OLHO = "olho_corte: corte do olho da rena em aquarela, olho gigante sobre uma faixa de neve, noite azul"


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def S_obj(c, esc, plano, nativo):
    return D.altura_px(esc, plano, c.z) / nativo


def O(c, id, tipo, wx, wy, esc, plano, nativo, lay="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sobre", "piso"); kw.setdefault("sombra", True)
    return m.obj(c, id, tipo, sx, sy, S_obj(c, esc, plano, nativo), plano=lay, **kw)


def Pd(c, id, tipo, wx, wy, esc, plano, nativo, motivo, lay="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, S_obj(c, esc, plano, nativo), plano=lay, parede=True, flutua=motivo, **kw)


def W1(c, id, tipo, wx, wy, k=1.0, lay="fundo", parede=True, motivo="luz/ilustracao (sem apoio)", **kw):
    """Objeto desenhado em escala de MUNDO k (1 = tamanho nativo do desenho, em px de mundo); parede=True = sem apoio (flutua declarado)."""
    sx, sy = at(c, wx, wy)
    if parede:
        kw.setdefault("sombra", False)
        return m.obj(c, id, tipo, sx, sy, k * c.z, plano=lay, parede=True, flutua=motivo, **kw)
    kw.setdefault("sobre", "piso")
    return m.obj(c, id, tipo, sx, sy, k * c.z, plano=lay, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def humano(c, id, wx, wy, esc, acoes=None, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, D.escala_motor(esc, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, wx, wy, esc=0.244, plano="frente", acoes=None, forma=None, olhar="dir", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("acessorio", "lanterna_cabeca")
    return m.pipo(c, sx, sy, D.escala_motor(esc, plano, "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


RENA_H = 490.0       # altura nativa da rena (pes ao topo da galhada), escala de bicho 1
RENA_ESC = 0.70      # regua da decupagem pedia 0,85; 0,70 para o focinho nao tocar o Nils no quadro 0 (bilhete ao Diretor)


def rena(c, wx, wy, acoes=None, vista="perfil", esc=RENA_ESC, **kw):
    sx, sy = at(c, wx, wy)
    s = D.altura_px(esc, "frente", c.z) / RENA_H
    if vista == "perfil":
        kw.setdefault("espelha", True)
    return m.obj(c, "rena", "bicho", sx, sy, s, acoes=acoes or [], plano="fundo", especie="rena", vista=vista, sobre="piso", sombra=True, **kw)


NILS_INV = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#A8432E", calca="#2E3440", sapato="#3A2E2E", manga="longa", bone="#7A7A80")
NILS_VER = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#5E7A4A", calca="#2E3440", sapato="#3A2E2E", manga="curta")

NILS = (410, 1480)
REN = (800, 1480)
PIP = (215, 1500)
LAMP = (NILS[0] + 52, 972)                       # lanterna de cabeca do Nils (mundo)
EYE = (REN[0] - 228 * D.altura_px(RENA_ESC, "frente", 1.0) / RENA_H, REN[1] - 301 * D.altura_px(RENA_ESC, "frente", 1.0) / RENA_H)   # olho da rena (perfil espelhado)
CZ = 1.2


def lamp_feixe(c, forca=1.0, acoes=None, alvo=EYE, larg=70, lay="frente"):
    return W1(c, "feixe_lanterna", "feixe_lanterna", LAMP[0], LAMP[1], 1.0, lay, motivo="luz da lanterna de cabeca (e luz, sem apoio)",
              permite_sobre_rosto=True, dx=alvo[0] - LAMP[0], dy=alvo[1] - LAMP[1], larg=larg, forca=forca, acoes=acoes or [])


def lamp_nils(c, forca=1.0):
    """So a lampadinha na frente do gorro do Nils (o feixe fica atras dele)."""
    return W1(c, "lanterna_nils", "feixe_lanterna", LAMP[0] + 6, LAMP[1] + 8, 1.0, "frente", motivo="lanterna presa no gorro do Nils", dx=0, dy=0, forca=forca)


def monte(c, lay="frente", wx=PIP[0], dy=0):
    return O(c, "monte_neve", "monte_neve", wx, PIP[1] + 4 + dy, 0.115, "frente", 120, lay=lay, sombra=False)


# ------------------------------------------------------------------ marcos (palavras reais do timing EN)
T1_FIM = round(lin(1) - 0.04, 2)                 # 3,02
T2_FIM = round(lin(2) - 0.04, 2)                 # 6,25
T3_FIM = round(tw(2, "they") - 0.04, 2)          # 8,68
T4_FIM = round(lin(3) - 0.04, 2)                 # 9,87
T5_FIM = round(tw(3, "pressure") - 0.05, 2)      # 12,17
T6_FIM = round(lin(4) - 0.04, 2)                 # 14,95
T7_FIM = round(tw(4, "Pipo") - 0.05, 2)          # 17,52
T8_FIM = round(tw(4, "Turns") - 0.35, 2)         # 18,93 (o gesto final precisa de ~1,1 s + cauda antes do corte seco)
T9_INI = T8_FIM
PIP_E = D.escala_motor(0.244, "frente", "pipo")

# ------------------------------------------------------------------ T1 (QUADRO 0)
def quadro0(c, final=False):
    f = []
    p = [humano(c, "nils", NILS[0], NILS[1], 1.0, [], pose="em_pe", expressao="surpreso", olhar="dir", **NILS_INV),
         rena(c, REN[0], REN[1], [], azul=1.0, brilho=1.0, pupila_aberta=0.8, olhar="esq")]
    return f, p


CY0 = 0.643      # quadros 0/T9: camera mais baixa -> Nils e rena sobem na tela, a legenda (y 0,64) deixa de cobrir pescoco/focinho/mao; Pipo e monte descem no mundo (DY0) para ficar abaixo da legenda
DY0 = 170
c = m.cam(CZ, 0.5, CY0)
f, p = quadro0(c)
p.append(pipo(c, PIP[0], PIP[1] + DY0, olhar="dir", sobrancelha=0.9, acoes=[dict(em=0.35, faz="muda", prop="inclina", para=16, dur=0.4)]))
fr = [monte(c, dy=DY0)]
tx = [T(c, "t_inverno", {"en": "WINTER EYES\nRIGHT NOW", "pt": "OLHO DE INVERNO\nAGORA"}, 0.5, 0.14, 0.0, tam=70, cor="#FFD23F", sai=0.3)]
m.cena(0, c, "T1 Your eyes stay one color. Reindeer eyes don't. (QUADRO 0: Nils surpreso, lanterna acesa, os olhos da rena ja AZUIS no feixe; Pipo espiga espia atras do monte de neve)",
       fundo=[lamp_feixe(c, lay="fundo")], personagem=p, frente=fr + [lamp_nils(c)], textos=tx, lugar=L_INV, cenario="curral nevado")

# ------------------------------------------------------------------ T2: verao dourado
c = m.cam(CZ, 0.47, 0.56)
t_glow = tw(1, "glow")
p = [humano(c, "nils", NILS[0], NILS[1], 1.0, [], pose="em_pe", expressao="feliz", olhar="dir", **NILS_VER),
     rena(c, REN[0], REN[1], [], azul=0.0, brilho=1.0, veludo=1.0, pupila_aberta=0.2, olhar="camera"),
     pipo(c, PIP[0], PIP[1], olhar="cima", palpebra=0.5, acoes=[dict(em=T1_FIM + 0.4, faz="muda", prop="boca", para="triste", dur=0.1)])]
tx = [T(c, "t_verao", {"en": "SUMMER: GOLD", "pt": "VERÃO: DOURADO"}, 0.5, 0.14, t_glow, tam=72, cor="#FFD23F", som="pop2")]
m.cena(T1_FIM, c, "T2 So in summer, under the midnight sun, they glow gold (o MESMO curral no verao; olhos DOURADOS, galhada de veludo; Nils de camiseta; Pipo aperta os olhos, lanterna inutil)",
       personagem=p, textos=tx, lugar=L_VER, acoes=[dict(em=T1_FIM, faz="pan", para=[0.53, 0.56], dur=T2_FIM - T1_FIM)])

# ------------------------------------------------------------------ T3: onda azul, olhos dourado -> azul, Pipo infla
c = m.cam(CZ, 0.5, 0.6)
t_ws = tw(2, "winter"); t_dark = tw(2, "darkness")
OND_E = 0.7
onda = W1(c, "onda_aquarela", "onda_aquarela", 1.9 * PX, 1100, OND_E, "frente", motivo="mancha de tinta que atravessa a tela (efeito)", alfa=0.55)
onda["acoes"] = [dict(em=T2_FIM + 0.2, faz="move", para=[-1.0, round(1100 / PY, 4)], dur=T3_FIM - T2_FIM - 0.2, curva="suave")]
p = [humano(c, "nils", NILS[0], NILS[1], 1.0, [], pose="bracos_cruzados", expressao="nervoso", olhar="dir", **NILS_INV),
     rena(c, REN[0], REN[1], [dict(em=t_ws + 0.5, faz="muda", prop="azul", para=1.0, dur=1.4, curva="suave")], azul=0.0, brilho=1.0, pupila_aberta=0.3, olhar="esq"),
     pipo(c, PIP[0], PIP[1], olhar="dir", sobrancelha=0.9, acoes=[dict(em=T2_FIM, faz="escala", para=round(PIP_E * 1.0, 4) * 1.0 * 0 + round(PIP_E / c.z * c.z * 1.15 / 1.0, 4), dur=T3_FIM - T2_FIM, curva="suave")])]
m.cena(T2_FIM, c, "T3 But in winter, after months of darkness (volta ao inverno, noite; a mancha azul varre o quadro e os olhos da rena passam do dourado ao azul; Pipo nervosa, inflando)",
       fundo=[lamp_feixe(c, lay="fundo")], personagem=p, frente=[lamp_nils(c), onda], lugar=L_NOI, acoes=[dict(em=T2_FIM, faz="zoom", para=1.35, dur=T3_FIM - T2_FIM)])

# ------------------------------------------------------------------ T4: close na rena, a Pipo estoura em "deep blue"
c = m.cam(1.5, 0.56, 0.72)
t_deep, t_blue = tw(2, "deep"), tw(2, "blue")
RX, RY = 700, 1480
pe = D.escala_motor(0.244, "frente", "pipo")
p = [rena(c, RX, RY, [], vista="frente", esc=0.78, azul=1.0, olho_cor="#2B5FC9", brilho=1.0, pupila_aberta=0.9, olhar="camera"),
     pipo(c, 360, 1800, olhar="dir", sobrancelha=1.0, acoes=[dict(em=t_deep, faz="estoura", som="estouro"), dict(em=t_deep + 0.05, faz="pula", altura=0.05, som=None)])]
p[1]["escala"] = round(p[1]["escala"] * 1.15, 4)
ce = m.cam(1.75, 0.56, 0.72)      # texto ancorado na camera FINAL do zoom (senao sobe para fora da tela)
tx = [T(ce, "t_azul", {"en": "WINTER: BLUE", "pt": "INVERNO: AZUL"}, 0.5, 0.13, t_blue + 0.15, tam=56, cor="#FFD23F", som="pop2")]
m.cena(T3_FIM, c, "T4 they turn deep blue. (close na cabeca da rena de frente, olhos azul-escuros brilhando; a Pipo ESTOURA em 'deep blue' e vira pipoca, na neve do canto)",
       personagem=p, textos=tx, lugar=L_NOI, acoes=[dict(em=T3_FIM, faz="zoom", para=1.75, dur=T4_FIM - T3_FIM)])

# ------------------------------------------------------------------ T5 / T6: dentro do olho
OX, OY, OS = 600, 1445, 1.2           # origem (base) e escala do olho gigante: globo centro y ~1000
c = m.cam(1.0, 0.5, 0.5)
t_wide, t_press = tw(3, "wide"), tw(3, "pressure")
fundo = [W1(c, "faixa_neve", "faixa_neve", 540, 1583, 1.0, parede=False, sombra=False),
         W1(c, "luas", "luas", 880, 330, 0.5, motivo="luas no ceu (nada de apoio)",
            acoes=[dict(em=T4_FIM, faz="move", para=[round(0.62, 3), round(330 / PY, 4)], dur=T5_FIM - T4_FIM + 1.5, curva="linear")]),
         W1(c, "olho_gigante", "olho_gigante", OX, OY, OS, motivo="olho em corte (ilustracao apoiada na faixa de neve)", abre=0.15,
            acoes=[dict(em=t_wide, faz="muda", prop="abre", para=1.0, dur=0.9, curva="suave")]),
         W1(c, "espelho_tapetum", "espelho_tapetum", OX, OY, OS, motivo="camada do fundo do olho (ilustracao do corte)", aperta=0.0)]
fr = [W1(c, "feixe_lanterna", "feixe_lanterna", 215, 1370, 1.0, "frente", motivo="luz da lanterna da Pipo (e luz)", dx=120, dy=-300, larg=55, forca=0.85)]
p = [pipo(c, 215, 1480, forma="pipoca", olhar="cima", sobrancelha=1.1, acoes=[])]
m.cena(T4_FIM, c, "T5 The pupils stay wide open so long (corte do olho gigante, pupila abre e fica TRAVADA aberta; 3 luas passam; Pipo embaixo, na neve, ilumina o olho)",
       fundo=fundo, personagem=p, frente=fr, lugar=L_OLHO, acoes=[dict(em=T4_FIM, faz="zoom", para=1.1, dur=T5_FIM - T4_FIM)])

c = m.cam(1.1, 0.5, 0.5)
t_sq, t_mir = tw(3, "squeezes"), tw(3, "mirror")
fundo = [W1(c, "faixa_neve", "faixa_neve", 540, 1583, 1.0, parede=False, sombra=False),
         W1(c, "olho_gigante", "olho_gigante", OX, OY, OS, motivo="olho em corte (ilustracao apoiada na faixa de neve)", abre=1.0),
         W1(c, "espelho_tapetum", "espelho_tapetum", OX, OY, OS, motivo="camada do fundo do olho (ilustracao do corte)", aperta=0.0,
            acoes=[dict(em=t_mir + 0.1, faz="muda", prop="aperta", para=1.0, dur=1.1, curva="suave", som="pop2")])]
fr = [W1(c, "setas_pressao", "setas_pressao", OX, 1000 + 0, 1.0, "frente", motivo="setas graficas de pressao (nada de apoio)",
         acoes=[dict(em=t_sq, faz="entra", jeito="pop", som="pop", dur=0.3)])]
p = [pipo(c, 215, 1480, forma="pipoca", olhar="dir", boca="o", acoes=[dict(em=t_mir + 0.5, faz="pula", altura=0.03, som=None)])]
ce = m.cam(1.3, 0.5, 0.5)
tx = [T(ce, "t_aperta", {"en": "PRESSURE SQUEEZES\nTHE MIRROR", "pt": "A PRESSÃO\nAPERTA O ESPELHO"}, 0.5, 0.14, t_sq, tam=54, cor="#FFD23F", som="pop2")]
m.cena(T5_FIM, c, "T6 pressure builds and squeezes the mirror behind the eye (as setas apertam; o espelho de fibras passa de dourado espacado a azul apertado)",
       fundo=fundo, personagem=p, frente=fr, textos=tx, lugar=L_OLHO, acoes=[dict(em=T5_FIM, faz="zoom", para=1.3, dur=T6_FIM - T5_FIM)])

# T7
c = m.cam(CZ, 0.5, 0.56)
LIQ = (500, 1500)
t_blue7 = tw(4, "Blue")
p = [humano(c, "nils", NILS[0], NILS[1], 1.0, [], pose="em_pe", expressao="nervoso", olhar="baixo", **NILS_INV),
     rena(c, REN[0], REN[1], [dict(em=T6_FIM, faz="move", para=list(c.mundo(*at(c, 760, REN[1]))), dur=T7_FIM - T6_FIM - 0.2, curva="suave"),
                              dict(em=T7_FIM - 1.0, faz="muda", prop="cabeca_baixa", para=0.8, dur=0.7)],
          azul=1.0, brilho=1.0, pupila_aberta=0.9, olhar="esq", expressao="feliz", anda=True),
     pipo(c, PIP[0] + 12, PIP[1] + 40, forma="pipoca", olhar="dir", acoes=[])]
fr = [monte(c, lay="fundo", wx=PIP[0] - 20),
      O(c, "liquen", "liquen", LIQ[0], LIQ[1], 0.04, "frente", 70, lay="fundo", sombra=False),
      lamp_feixe(c, forca=0.0, lay="fundo")]
fr[1]["escala"] = round(fr[1]["escala"] * 2.2, 4)
m.cena(T6_FIM, c, "T7 Blue bounces more light around in the dark. (volta ao curral; noite quase preta, a lanterna do Nils APAGADA, so os olhos azuis da rena brilham; ela anda ate o liquen)",
       fundo=[fr[2], fr[0], fr[1]], personagem=p, frente=[lamp_nils(c, 0.0)], lugar=L_NOI, brilho=0.7,
       )

# ------------------------------------------------------------------ T8: Pipo tentou a noite toda (a poca congelada)
c = m.cam(1.6, 0.34, 0.76)
POC = (360, 1540)
t_pt = tw(4, "Pipo"); t_night = tw(4, "night")
pisca = [dict(em=T7_FIM + 0.3, faz="muda", prop="palpebra", para=1.0, dur=0.1), dict(em=T7_FIM + 0.5, faz="muda", prop="palpebra", para=0.0, dur=0.1),
         dict(em=T7_FIM + 0.85, faz="muda", prop="palpebra", para=1.0, dur=0.1), dict(em=T7_FIM + 1.05, faz="muda", prop="palpebra", para=0.0, dur=0.1)]
fundo = [monte(c, lay="fundo"),
         O(c, "poca_congelada", "poca_congelada", POC[0], POC[1], 0.05, "frente", 50, lay="fundo", sombra=False),
         W1(c, "feixe_lanterna", "feixe_lanterna", 215, 1420, 1.0, "fundo", motivo="luz da lanterna da Pipo (e luz)", dx=130, dy=120, larg=40, forca=0.9)]
fundo[1]["escala"] = round(fundo[1]["escala"] * 2.2, 4)
p = [pipo(c, 215, 1520, forma="pipoca", olhar="dir", sobrancelha=0.2, boca="reta", acoes=pisca)]
m.cena(T7_FIM, c, "T8 Pipo tried it all night. (zoom ate a Pipo na beira da poca congelada: pisca forte duas vezes, o reflexo nao muda; Nils e rena seguem onde estavam)",
       fundo=fundo, personagem=p, lugar=L_NOI, acoes=[dict(em=T7_FIM, faz="zoom", para=1.9, dur=T8_FIM - T7_FIM)])

# T9
c = m.cam(CZ, 0.5, CY0)
f, p = quadro0(c)
p[0]["olhar"] = "dir"
p.append(pipo(c, 235, 1545 + DY0, forma="pipoca", olhar="camera", sobrancelha=1.1, boca="sorriso_torto", pose="apontando", aponta_para=[1, -0.45], acoes=[]))
fr = [monte(c, lay="fundo", dy=DY0),
      O(c, "poca_congelada", "poca_congelada", 345, 1555 + DY0, 0.05, "frente", 50, lay="fundo", sombra=False),
      lamp_feixe(c, lay="fundo")]
fr[1]["escala"] = round(fr[1]["escala"] * 2.2, 4)
tx = [T(c, "t_final", {"en": "What color were its eyes\nin the first shot?", "pt": "De que cor estava o olho dela\nno primeiro quadro?"}, 0.5, 0.125, T9_INI + 0.02, tam=50, cor="#FFD23F", som="pop2")]
m.cena(T9_INI, c, "T9 Turns out (corte seco para o quadro 0 igual: Nils surpreso, rena de olhos azuis no feixe; Pipo pipoca aponta os olhos da rena e ergue a sobrancelha; pergunta na tela)",
       fundo=[fr[2], fr[0], fr[1]], personagem=p, frente=[lamp_nils(c)], textos=tx, lugar=L_INV, cenario="curral nevado")

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
cortes = [T1_FIM, T2_FIM, T3_FIM, T4_FIM, T6_FIM, T7_FIM]
sfx = [[W_, round(t_ - 0.12, 2), 0.22] for t_ in cortes]
sfx += [[A + "pop-sounds/pop3.ogg", round(tw(1, "glow"), 2), 0.25], [A + "75-cc0-breaking-falling-hit-sfx/bfh1_hit_03.ogg", round(T9_INI, 2), 0.3]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="aquarela", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
