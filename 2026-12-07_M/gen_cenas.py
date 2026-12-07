"""cenas.json do 2026-12-08_M (picles de Natal "alemao"): estilo papel_recortado, 2 lugares (sala de Natal americana -> loja de variedades 1880 -> sala de novo).
Derivado de decupagem.json: trecho T1..T9 = cena(s) com os mesmos inicio/fim, REANCORADOS nas palavras do timing.json EN real.
Posicoes em px de MUNDO (1080x1920); at() projeta para a tela pela camera da cena. Alturas: regua da decupagem (kit/decupagem.altura_px)."""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import papel_natal as PN
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0

MC.LUGARES["papel_natal"] = dict(
    cenario="sala_natal", luz="dia", paleta="noite", extras={}, chao_y=1146,
    descricao="sala de Natal em papel recortado",
    superficies={"galho": 1066, "peitoril": 976, "prateleira": 760, "piso": 0})
m = Molde("papel_natal", TM)
m.BASE.update({k: v[0] for k, v in PN.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin

SALA = "sala: sala de estar americana de Natal em papel recortado, arvore decorada com pisca-pisca, lareira com meias, janela com neve, tapete"
LOJA = "loja: rua nevada dos anos 1880, fachada de tijolo da loja de variedades (placa 5 & 10), vitrine iluminada, lampiao a gas, peitoril"


# ------------------------------------------------------------------ geometria
def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def S_obj(c, esc, plano, nativo):
    """escala NA TELA de um objeto desenhado com altura nativa `nativo` px, para a altura da regua (escala x plano x zoom)."""
    return D.altura_px(esc, plano, c.z) / nativo


def O(c, id, tipo, wx, wy, esc, plano, nativo, lay="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sobre", "piso")
    kw.setdefault("sombra", True)
    return m.obj(c, id, tipo, sx, sy, S_obj(c, esc, plano, nativo), plano=lay, **kw)


def Pd(c, id, tipo, wx, wy, esc, plano, nativo, motivo, lay="fundo", **kw):
    """Objeto SEM apoio no chao (pendurado/segurado/na prateleira): base em (wx, wy), `flutua` declara o motivo."""
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, S_obj(c, esc, plano, nativo), plano=lay, parede=True, flutua=motivo, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def humano(c, id, wx, wy, esc, acoes=None, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, D.escala_motor(esc, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, wx, wy, esc=0.244, plano="frente", sobre="piso", acoes=None, forma=None, olhar="dir", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, D.escala_motor(esc, plano, "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


JONAS = dict(idade="adulto", corpo="magro", cabelo="curto", cabelo_cor="caramelo", pele="clara", roupa="#2B3A67", calca="#5A5A5A", sapato="#4A3A2A", toalha="#E0A526")
DANA = dict(idade="adulto", corpo="curvilineo", cabelo="longo", cabelo_cor="castanho", pele="clara", roupa="#C8323C", calca="#3B5A8C", sapato="#F6EAD0", estampa="rena")
MIA = dict(idade="crianca", cabelo="longo", cabelo_cor="castanho", pele="clara", roupa="#3E7A4A", calca="#B8333F", sapato="#8A5A30")
BEN = dict(idade="crianca", cabelo="curto", cabelo_cor="loiro", pele="clara", roupa="#8FB8DE", calca="#6FA0D0", sapato="#F6EAD0")

# posicoes de mundo (px) do quadro 0 (sala): as MESMAS em T1, T4, T5, T8, T9 (continuidade e loop)
ARV = (590, 1403)
JON = (473, 1462)
DAN = (790, 1462)
PIP = (222, 1500)
PICLES_ESC = (594, 1030)         # base do picles escondido atras do ombro do Jonas
ESC_ARV, ESC_PICLES = 1.3, 0.10  # picles um pouco maior que a regua (0,07) para o detalhe de rever ser legivel
CZ = 1.3
C0 = dict(z=CZ, cx=0.5, cy=0.5)


def cam0():
    return m.cam(CZ, 0.5, 0.5)


def arvore(c, id="arvore", wx=ARV[0], wy=ARV[1], luz=1.0, **kw):
    return O(c, id, "arvore_papel", wx, wy, ESC_ARV, "meio", 600, luz=luz, sombra=True, **kw)


def picles_esc(c, brilho=0.0, **kw):
    return Pd(c, "picles_escondido", "picles_vidro", PICLES_ESC[0], PICLES_ESC[1], ESC_PICLES, "meio", 120, "enfeite pendurado no galho da arvore", escondido=1, brilho=brilho, **kw)


def quadro_sala(c, jonas_acoes=None, dana_acoes=None, pipo_acoes=None, texto=None, final=False, jpose=None, dpose=None):
    """O QUADRO 0 (T1, T9, loop): Jonas surpreso com a mao no queixo olhando a arvore; o picles escondido atras do ombro dele; Dana orgulhosa de bracos abertos;
    Pipo espiando atras do presente (so a cabeca e o chapeu aparecem)."""
    fundo = [O(c, "lareira_pres", "presente_papel", 120, 1500, 0.10, "meio", 110, cor="#2B3A67", cor_laco="#F2C14E") if False else None]
    fundo = [arvore(c), picles_esc(c)]
    pers = [humano(c, "dana", DAN[0], DAN[1], 1.0, dana_acoes or [], pose=dpose or "comemorando", expressao="feliz", olhar="esq", **DANA),
            humano(c, "jonas", JON[0], JON[1], 1.0, jonas_acoes or [], pose=jpose or "em_pe", expressao="surpreso", olhar="dir", mao_d=[40, -128], mao_tipo="aberta", **JONAS),
            pipo(c, PIP[0], PIP[1], olhar="dir", acoes=pipo_acoes or [], sobrancelha=0.9)]
    frente = [O(c, "presente_t1", "presente_papel", 262, 1536, 0.16, "frente", 110, cor="#C8323C", cor_laco="#F6EAD0", lay="frente", sombra=True)]
    return fundo, pers, frente


# ------------------------------------------------------------------ marcos de tempo (palavras reais do timing EN)
T1_FIM = round(lin(1) - 0.04, 2)                  # 2,17: "You hide it"
T2_FIM = round(tw(1, "and") - 0.06, 2)            # 3,60: "and whoever finds it first"
T3_FIM = round(lin(2) - 0.04, 2)                  # 6,32: "An old German custom"
T4_FIM = round(tw(2, "But") - 0.04, 2)            # 8,34: "But nine in ten"
T5_FIM = round(lin(3) - 0.04, 2)                  # 10,98: "Back in the 1880s"
T6_FIM = round(tw(3, "fruit") - 0.05, 2)          # 15,26: "fruit, nuts, and a pickle"
T7_FIM = round(lin(4) - 0.04, 2)                  # 17,46: "Most likely"
T8_FIM = round(tw(4, "backstory") + 0.55, 2)      # ~20,4: o gesto final da Pipo precisa de ~1,3 s antes do corte seco
T9_INI = T8_FIM

# ------------------------------------------------------------------ T1 (0 a 2,17): QUADRO 0
c = cam0()
f, p, fr = quadro_sala(c, jonas_acoes=[dict(em=0.0, faz="treme", dur=0.5, forca=0.004)],
                       pipo_acoes=[dict(em=0.0, faz="pula", altura=0.012, som=None)])
tx = [T(c, "t_nao", {"en": "IT'S NOT\nGERMAN", "pt": "NÃO É\nALEMÃO"}, 0.5, 0.15, 0.0, tam=86, cor="#FFD23F", sai=0.3)]
m.cena(0, c, "T1 Your Christmas pickle isn't German (QUADRO 0: Jonas surpreso olhando a arvore, o picles verde escondido atras do ombro dele, Dana orgulhosa, Pipo espiando atras do presente)",
       fundo=f, personagem=p, frente=fr, textos=tx, lugar=SALA, acoes=[dict(em=0.0, faz="soco", forca=0.04)])

# ------------------------------------------------------------------ T2 (2,17 a 3,60): criancas procurando no galho
c = m.cam(CZ, 0.5, 0.62)
t_hide, t_tree = tw(1, "hide"), tw(1, "tree")
fundo = [arvore(c, wx=590, wy=1403, luz=1.0),
         O(c, "pres_a", "presente_papel", 250, 1490, 0.15, "meio", 110, cor="#2B3A67", cor_laco="#F2C14E"),
         O(c, "pres_b", "presente_papel", 905, 1490, 0.17, "meio", 110, cor="#2F7D4F", cor_laco="#F6EAD0")]
pers = [humano(c, "mia", 420, 1425, 0.62, [dict(em=t_hide, faz="pula", altura=0.01, som=None)], pose="apontando", aponta_para=[0.5, -1.0], expressao="feliz", olhar="dir", **MIA),
        humano(c, "ben", 720, 1440, 0.55, [], pose="em_pe", ajoelhado=0.0, expressao="feliz", olhar="cima", **BEN),
        pipo(c, 662, 1066, sobre="galho", olhar="esq", plano="meio", acoes=[dict(em=T1_FIM, faz="move", para=list(at(c, 662, 1066 - 0)), dur=0.01),
                                                                        dict(em=t_tree, faz="pula", altura=0.015, som=None)])]
# Pipo "sobe de galho em galho": nada de efeito exotico, so entra pelo lado
pers[2]["acoes"] = [dict(em=T1_FIM, faz="entra", jeito="pop", som="pop", dur=0.3), dict(em=t_tree, faz="pula", altura=0.015, som=None)]
m.cena(T1_FIM, c, "T2 You hide it in the tree (manha de Natal, Mia na ponta dos pes afasta um galho, Ben agachado olha de baixo, Pipo num galho do lado direito)",
       fundo=fundo, personagem=pers, lugar=SALA, acoes=[dict(em=T1_FIM, faz="pan", para=[0.55, 0.62], dur=T2_FIM - T1_FIM)])

# ------------------------------------------------------------------ T3 (3,60 a 6,32): Mia acha o picles, o presente pula
c = m.cam(1.5, 0.5, 0.66)
t_finds, t_gift = tw(1, "finds"), tw(1, "gift")
MIA_W = (400, 1400)
mia = humano(c, "mia", MIA_W[0], MIA_W[1], 0.62, [dict(em=t_finds, faz="pula", altura=0.02, som="pop2")], pose="em_pe", mao_d=[112, -16], mao_tipo="aberta", expressao="gargalhada", olhar="camera", **MIA)
# a mao erguida: picles no alto, ao lado da cabeca (a mao fica em ~ (+80, -380) locais)
e_m = D.escala_motor(0.62, "frente", "humano")
mao = (MIA_W[0] + 112 * e_m, MIA_W[1] - 338 * e_m - 16 * e_m)
fundo = [arvore(c, wx=660, wy=1403, luz=1.0)]
pers = [humano(c, "ben", 700, 1410, 0.55, [], plano="meio", pose="em_pe", expressao="triste", olhar="esq", **BEN),
        mia,
        pipo(c, 800, 1440, olhar="esq", acoes=[dict(em=t_gift, faz="pula", altura=0.02, som="pop"), dict(em=t_gift + 0.35, faz="pula", altura=0.02, som=None)])]
frente = [Pd(c, "picles_mia", "picles_vidro", mao[0], mao[1] + 62, 0.11, "frente", 120, "segurado na mao da Mia", brilho=0.9, gira=1,
             acoes=[dict(em=t_finds - 0.05, faz="entra", jeito="pop", som="pop")]),
          O(c, "presente_extra", "presente_papel", 560, 1450, 0.19, "frente", 110, cor="#E3B53C", cor_laco="#2F7D4F", lay="frente",
            acoes=[dict(em=t_gift - 0.15, faz="entra", jeito="pop", som="pop", dur=0.35)])]
tx = [T(c, "t_extra", {"en": "FIRST TO FIND IT\n= EXTRA GIFT", "pt": "QUEM ACHAR\n= PRESENTE EXTRA"}, 0.5, 0.15, tw(1, "first"), tam=54, cor="#FFD23F", som="pop2")]
m.cena(T2_FIM, c, "T3 and whoever finds it first gets an extra gift (Mia ergue o picles de vidro como trofeu, o presente dourado pula do chao, Ben frustrado, Pipo bate palmas no chao)",
       fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=SALA)

# ------------------------------------------------------------------ T4 (6,32 a 8,34): "An old German custom, right?"
c = cam0()
t_old, t_right = tw(2, "old"), tw(2, "right")
f, p, fr = quadro_sala(c, jonas_acoes=[dict(em=t_old, faz="expressao", para="neutro"), dict(em=t_right, faz="expressao", para="envergonhado")],
                       dana_acoes=[dict(em=t_old, faz="pula", altura=0.012, som=None)],
                       pipo_acoes=[dict(em=T3_FIM, faz="escala", para=round(D.escala_motor(0.244, "frente", "pipo") * 1.0 / c.z * c.z * 1.0, 4), dur=0.01)])
# Dana aponta o picles na arvore, peito estufado; Pipo comeca a inflar (escala sobe ate o estouro)
p[0]["pose"] = "apontando"; p[0]["aponta_para"] = [-1.0, -0.35]
p[2]["acoes"] = [dict(em=t_old, faz="escala", para=round(p[2]["escala"] * 1.55, 4), dur=T4_FIM - t_old, curva="suave"), dict(em=t_right, faz="treme", dur=T4_FIM - t_right, forca=0.01)]
p[2]["expressao"] = "desconfiada" if False else None
p[2].pop("expressao", None)
fr = fr + [O(c, "bandeirinha", "bandeirinha_papel", 960, 1470, 0.12, "frente", 190, lay="frente", acoes=[])]
m.cena(T3_FIM, c, "T4 An old German custom, right? (sala do quadro 0: Dana aponta o picles na arvore orgulhosa e agita a bandeirinha, Jonas educado sem graca, Pipo comeca a inflar no canto)",
       fundo=f, personagem=p, frente=fr, lugar=SALA)

# ------------------------------------------------------------------ T5 (8,34 a 10,98): But nine in ten Germans...
c = m.cam(CZ, 0.5, 0.5)
t_but, t_nine, t_germ = tw(2, "But"), tw(2, "nine"), tw(2, "Germans")
fundo = [O(c, "painel_dez", "painel_dez", 540, 900, 0.55 * 1.0, "fundo", 220, sombra=False, sobre="piso",
           acoes=[dict(em=t_nine, faz="entra", jeito="cai", som="papel")]) if False else None]
fundo = [Pd(c, "painel_dez", "painel_dez", 540, 960, 0.48, "meio", 220, "faixa de papel que desce como cortina (pendurada no teto)",
            acoes=[dict(em=t_nine, faz="entra", jeito="cai", som="papel")]),
         arvore(c, luz=1.0)]
fundo[1]["acoes"] = []
pers = [humano(c, "dana", DAN[0], DAN[1], 1.0, [dict(em=t_but, faz="expressao", para="surpreso")], pose="maos_na_cabeca", expressao="surpreso", olhar="dir", **DANA),
        humano(c, "jonas", JON[0], JON[1], 1.0, [dict(em=t_germ, faz="pula", altura=0.012, som=None)], pose="em_pe", expressao="neutro", olhar="camera", **JONAS),
        pipo(c, PIP[0], PIP[1], olhar="camera", forma=None, acoes=[dict(em=t_but, faz="estoura", som="estouro"), dict(em=t_but + 0.1, faz="pula", altura=0.03, som=None)])]
pers[2]["escala"] = round(pers[2]["escala"] * 1.55, 4)
frente = [O(c, "confete", "confete_papel", PIP[0] + 40, PIP[1] - 120, 1.0, "frente", 400, sombra=False, sobre="piso",
            acoes=[dict(em=t_but, faz="muda", prop="u", para=1.0, dur=1.1, curva="rapido")], u=0.0),
          O(c, "bandeirinha", "bandeirinha_papel", 940, 1500, 0.12, "frente", 190, lay="frente", acoes=[dict(em=t_but, faz="treme", dur=0.4, forca=0.01)])]
tx = [T(c, "t_9em10", {"en": "9 IN 10 GERMANS\nNEVER HEARD OF IT", "pt": "9 EM 10 ALEMÃES\nNUNCA OUVIRAM FALAR"}, 0.5, 0.13, t_nine + 0.1, tam=54, cor="#FFD23F", som="pop2")]
m.cena(T4_FIM, c, "T5 But nine in ten Germans have never heard of it (a Pipo ESTOURA e vira pipoca, o painel de papel desce com 10 bonequinhos, Jonas da de ombros, Dana choca)",
       fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=SALA, acoes=[dict(em=t_but, faz="flash", cor="#FFD58A")])

# ------------------------------------------------------------------ T6 (10,98 a 15,26): loja de variedades 1880
c = m.cam(1.15, 0.47, 0.43)
t_back, t_1880, t_amer, t_glass, t_orn = tw(3, "Back"), tw(3, "1880s"), tw(3, "American"), tw(3, "glass"), tw(3, "ornaments")
fundo = [O(c, "vitrine", "vitrine_papel", 540, 880, 0.9, "meio", 560, sombra=False, sobre="prateleira"),
         Pd(c, "o_maca", "enfeite_vidro", 410, 858, 0.12, "meio", 112, "enfeite de vidro apoiado na prateleira", qual="maca", acende=0.0, sobre="prateleira"),
         Pd(c, "o_pera", "enfeite_vidro", 540, 858, 0.12, "meio", 112, "enfeite de vidro apoiado na prateleira", qual="pera", acende=0.0),
         Pd(c, "o_noz", "enfeite_vidro", 670, 858, 0.12, "meio", 112, "enfeite de vidro apoiado na prateleira", qual="noz", acende=0.0),
         O(c, "caixote", "caixote_papel", 880, 1030, 0.3, "frente", 130, lay="frente")]
for e, tt in zip(fundo[1:4], (t_amer, t_glass, t_orn)):
    e["acoes"] = [dict(em=tt, faz="muda", prop="acende", para=1.0, dur=0.25), dict(em=tt + 0.8, faz="muda", prop="acende", para=0.0, dur=0.4)]
pers = [pipo(c, 270, 976, sobre="peitoril", olhar="dir", acoes=[dict(em=T5_FIM, faz="entra", jeito="pop", som="pop", dur=0.3), dict(em=t_amer, faz="pula", altura=0.02, som=None)])]
tx = [T(c, "t_1880", {"en": "1880s: GLASS ORNAMENTS\nFROM GERMANY", "pt": "ANOS 1880: ENFEITES DE\nVIDRO DA ALEMANHA"}, 0.5, 0.115, t_1880 + 0.1, tam=46, cor="#FFD23F", som="pop2"),
      T(c, "t_carimbo", {"en": "GERMANY", "pt": "ALEMANHA"}, *at(c, 880, 950), t_amer, tam=34, cor="#7A1F2E", som=None, extra={"rot": -6})]
m.cena(T5_FIM, c, "T6 Back in the 1880s, American stores sold German glass ornaments (rua nevada de loja 5 & 10, vitrine com maca, pera e noz de vidro, caixote GERMANY, Pipo no peitoril)",
       fundo=fundo, personagem=pers, textos=tx, lugar=LOJA, acoes=[dict(em=T5_FIM, faz="pan", para=[0.53, 0.43], dur=T6_FIM - T5_FIM)])

# ------------------------------------------------------------------ T7 (15,26 a 17,46): dentro da vitrine, de perto
c = m.cam(1.7, 0.5, 0.47)
t_fruit, t_nuts, t_a, t_pick = tw(3, "fruit"), tw(3, "nuts"), tw(3, "and"), tw(3, "pickle")
fundo = [O(c, "vitrine", "vitrine_papel", 540, 880, 0.9, "meio", 560, sombra=False, sobre="prateleira"),
         Pd(c, "o_maca", "enfeite_vidro", 410, 858, 0.2, "meio", 112, "enfeite de vidro apoiado na prateleira", qual="maca", acende=0.0, sobre="prateleira",
            acoes=[dict(em=t_fruit, faz="muda", prop="acende", para=1.0, dur=0.2, som="pop2"), dict(em=t_nuts - 0.1, faz="muda", prop="acende", para=0.2, dur=0.3)]),
         Pd(c, "o_noz", "enfeite_vidro", 540, 858, 0.2, "meio", 112, "enfeite de vidro apoiado na prateleira", qual="noz", acende=0.0, sobre="prateleira",
            acoes=[dict(em=t_nuts, faz="muda", prop="acende", para=1.0, dur=0.2, som="pop2"), dict(em=t_a, faz="muda", prop="acende", para=0.2, dur=0.3)]),
         Pd(c, "o_picles", "enfeite_vidro", 780, 858, 0.2, "meio", 112, "enfeite de vidro apoiado na prateleira", qual="picles", acende=0.0, sobre="prateleira",
            acoes=[dict(em=t_pick - 0.05, faz="move", para=list(c.mundo(*at(c, 670, 858))), dur=0.55, curva="suave"), dict(em=t_pick, faz="muda", prop="acende", para=1.0, dur=0.3, som="pop2")])]
pers = [pipo(c, 350, 976, sobre="peitoril", olhar="dir", forma="pipoca", lay="frente", acoes=[dict(em=t_pick, faz="pula", altura=0.02, som=None)])]
m.cena(T6_FIM, c, "T7 fruit, nuts, and a pickle (de perto na vitrine: a maca e a noz acendem, o picles desliza para o centro e brilha, Pipo pipoca no peitoril esticando a mao)",
       fundo=fundo, personagem=pers, lugar=LOJA, acoes=[dict(em=T6_FIM, faz="zoom", para=1.85, dur=T7_FIM - T6_FIM)])

# ------------------------------------------------------------------ T8 (17,46 a ~20,4): "Most likely, a German-American gave it the backstory."
c = cam0()
t_most, t_back2 = tw(4, "Most"), tw(4, "backstory")
f, p, fr = quadro_sala(c, jonas_acoes=[dict(em=t_most, faz="expressao", para="feliz")],
                       dana_acoes=[dict(em=t_back2, faz="expressao", para="envergonhado")],
                       pipo_acoes=[dict(em=T7_FIM, faz="entra", jeito="pop", som="pop", dur=0.3)])
p[0]["pose"] = "em_pe"; p[1]["pose"] = "em_pe"; p[1].pop("mao_d", None); p[1].pop("mao_tipo", None)
p[0]["expressao"] = "feliz"; p[1]["expressao"] = "gargalhada"; p[1]["olhar"] = "esq"
p[2]["forma"] = "pipoca"
fr = [e for e in fr if e["id"] != "presente_t1"]
fr = [O(c, "presente_t1", "presente_papel", 262, 1536, 0.16, "frente", 110, cor="#C8323C", cor_laco="#F6EAD0", lay="frente")] + \
     [Pd(c, "livro_lenda", "livro_papel", 925, 1215, 0.2, "frente", 150, "livrinho que a Dana segura",
         acoes=[dict(em=t_back2, faz="muda", prop="u", para=1.0, dur=0.3, som="papel")], u=0.0)]
m.cena(T7_FIM, c, "T8 Most likely, a German-American gave it the backstory (sala do quadro 0, mesmo enquadramento: Dana fecha o livrinho da lenda e aparece o carimbo, Jonas ri, Pipo pipoca entra pelo canto)",
       fundo=f, personagem=p, frente=fr, lugar=SALA)

# ------------------------------------------------------------------ T9 (~20,4 a fim): And that's why -> loop no quadro 0
c = cam0()
t_and, t_why = tw(4, "And"), tw(4, "why")
f, p, fr = quadro_sala(c, jonas_acoes=[dict(em=T9_INI, faz="expressao", para="surpreso")], dana_acoes=[dict(em=T9_INI, faz="expressao", para="feliz")])
SORT = (300, 1500)
p[2] = pipo(c, 330, 1500, olhar="dir", acoes=[dict(em=t_and + 0.1, faz="pula", altura=0.04, som=None), dict(em=t_why, faz="pula", altura=0.015, som=None)])
fr = [e for e in fr if e["id"] != "presente_t1"]
gx, gy = 270, 1255
fr = [O(c, "presente_t1", "presente_papel", 262, 1536, 0.16, "frente", 110, cor="#C8323C", cor_laco="#F6EAD0", lay="frente"),
      Pd(c, "galho_baixo", "galho_papel", gx, gy, 0.25, "frente", 110, "galho de arvore saindo do canto do quadro"),
      Pd(c, "picles_pipo", "picles_vidro", gx - 10, gy + 4, 0.10, "frente", 120, "pendurado no galho / na mao da Pipo",
         acoes=[dict(em=t_and + 0.2, faz="move", para=list(c.mundo(*at(c, gx + 10, gy + 150))), dur=0.28, curva="rapido", som="tique"),
                dict(em=t_and + 0.55, faz="move", para=list(c.mundo(*at(c, 330, 1400))), dur=0.3, curva="suave")])]
tx = [T(c, "t_final", {"en": "Did you spot the pickle\nin the first shot?", "pt": "Você achou o picles\nno primeiro quadro?"}, 0.5, 0.125, T9_INI + 0.02, tam=52, cor="#FFD23F", som="pop2")]
m.cena(T9_INI, c, "T9 And that's why (corte seco para o quadro 0 igual: Jonas e Dana nas poses do T1; a Pipo pendura o picles no galho baixo, ele escorrega, ela pega no ar, da de ombros e sorri; pergunta na tela)",
       fundo=f, personagem=p, frente=fr, textos=tx, lugar=SALA)

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
cortes = [T1_FIM, T3_FIM, T5_FIM, T6_FIM, T7_FIM]
sfx = [[W_, round(t_ - 0.12, 2), 0.22] for t_ in cortes]
sfx += [[A + "pop-sounds/pop3.ogg", round(T4_FIM + 0.05, 2), 0.3], [A + "75-cc0-breaking-falling-hit-sfx/bfh1_hit_03.ogg", round(T9_INI, 2), 0.35]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="papel_recortado", cauda=0.08)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
