"""cenas.json do 2026-12-04_M (o nó do pisca-pisca) com o MOLDE do pilar M no lugar `sala_sofa`: UMA sala à noite em dezembro, árvore pelada,
caixa de enfeites no chão, em LOOP (o último quadro é o quadro 0). Mundo em px de 1080x1920."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.M import MoldeM

TM = json.load(open(f"{HERE}/timing.json"))
m = MoldeM(TM, "sala_sofa")
m.L = dict(m.L, luz="noite")            # sala À NOITE
tw, lin = m.tw, m.lin
FIM = round(TM["total"], 3)
HX, PX, PY = 465, 725, 1728          # adulto em pé no tapete; Pipo em pé na mesa de centro
PES = 1612                           # onde o adulto pisa (mundo y), corpo inteiro à mostra
OY = PES - 338                       # origem (mundo y) do humano em pé em escala 1


def loc(wx, wy):
    return [wx - HX, wy - OY]


def T(c, id, s, sy, em, tam, cor="#FFD23F", sx=0.5, som="pop2", fixo=False):
    el = m.T(c, id, s, sx, sy, em, tam=tam, cor=cor, som=None if fixo else som)
    if fixo:
        el["acoes"] = []
    return el


def fio(c, id, pts, motivo="preso na mão, na caixa e deitado no chão", plano="frente", **kw):
    """Fio de luz por pontos de MUNDO."""
    ox, oy = 540, 960
    return m.O(c, id, "fio_luz", ox, oy, 1.0, parede=True, flutua=motivo, plano=plano, pts=[[x - ox, y - oy] for x, y in pts], **kw)


def arvore(c):
    return m.O(c, "arvore", "arvore_pelada", 810, 1600, 0.86, sobre="tapete")


def caixa(c, wx=262, wy=1822, s=0.78, **kw):
    return m.O(c, "caixa", "caixa_enfeites", wx, wy, s, plano="frente", **kw)


def bolo(c, acoes=None, raio=108):
    return m.O(c, "bolo", "bolo_luz", 250, 972, 1.0, parede=True, flutua="seguro na mão do adulto", plano="frente", raio=raio, acoes=acoes or [])


def adulto(c, expr, acoes=None, **kw):
    kw.setdefault("olhar", "camera")
    sx, sy = m.at(c, HX, PES)
    el = m.humano(c, "homem", sx, sy, c.z, acoes=acoes or [], sobre="tapete", pose="em_pe", idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho_escuro",
                  pele="media", roupa="#E0653A", calca="#2B3A67", sapato="#F2F2F2", expressao=expr, mao_e=loc(266, 1045), **kw)
    m.meta[-1].update(quem="adulto", s_mundo=1.0, face_wy=PES - 574)
    return el


def pipo_mesa(c, acoes=None, forma=None, **kw):
    kw.setdefault("olhar", "camera"); kw.setdefault("boca", "o")
    return m.pipo_sofa(c, PX, PY, 0.55, sobre="mesa", acoes=acoes, forma=forma, palpebra=0.05, sobrancelha=1.0, **kw)


PUXA = dict(maos=[[-170, 105], [120, 70]], vai_maos=[48, -14, 1.8], na_mao="fio", rabo=[-820, 150])
FIO_CAIXA = [(258, 1050), (180, 1150), (150, 1350), (190, 1540), (160, 1650), (255, 1690)]


def cam0():
    return m.cam_sala(1.4, 0.5, 0.60)


def abertura(em, liga, c=None, forma=None, texto0=True, textos=(), acoes_ad=(), acoes_pipo=(), acoes_cam=None, expr="surpreso", nos=0.8, pipo_kw=None):
    """Composição do quadro 0 (usada também no fim, para o loop)."""
    c = c or cam0()
    m.cena(em, c, liga, [arvore(c)], [adulto(c, expr, list(acoes_ad))],
           frente=[fio(c, "fio", FIO_CAIXA), caixa(c), bolo(c), pipo_mesa(c, list(acoes_pipo), forma=forma, nos=nos, **dict(PUXA, **(pipo_kw or {})))],
           textos=([T(c, "t0", "NINGUÉM MEXEU NELE", 0.128, 0, 76, cor="#FF5A6E", fixo=True)] if texto0 else []) + list(textos), acoes=acoes_cam)


# ---------- close na Pipo sentada no sofá (sem o adulto): fio e caixa no chão embaixo
def cam_pipo(z=2.0, cx=0.5, sy=0.66):
    return m.cam(z, cx, round(1285 / 1920 - (sy - 0.5) / z, 4))


def pipo_close(c, acoes=None, forma=None, s=0.68, **kw):
    kw.setdefault("olhar", "camera"); kw.setdefault("boca", "o")
    return m.pipo_sofa(c, 540, 1285, s, sobre="assento", acoes=acoes, forma=forma, palpebra=0.05, sobrancelha=1.0, **kw)


def chao(c, wx=330, wy=1580, s=0.5):
    return [fio(c, "fiochao", [(250, 1275), (330, 1300), (300, 1400), (420, 1470), (560, 1440), (700, 1510), (830, 1470)], motivo="deitado no sofá e no chão", plano="fundo", cada=66),
            caixa(c, wx, wy, s, sobre="piso")]


def close(em, liga, pipo, textos=(), z=2.0, sy=0.66, acoes=None, extra=()):
    c = cam_pipo(z, 0.5, sy)
    fundo = chao(c)
    arv = m.O(c, "arvore", "arvore_pelada", 722, 1500, 0.55, sobre="piso")
    mesa = m.O(c, "mesinha", "mesinha", 540, 1285, 1.0, parede=True, flutua="mesa com os pés no chão", plano="fundo", alt=285)
    m.cena(em, c, liga, [arv, fundo[0], mesa, fundo[1]] + list(extra), [pipo(c)], textos=[f(c) for f in textos], acoes=acoes)


# ---- S0 (quadro 0): "Ninguém mexeu no seu pisca-pisca."
t_mex, t_ele, t_no, t_soz = tw(0, "mexeu"), tw(0, "Ele"), tw(0, "nó"), tw(0, "sozinho")
abertura(0, "Ninguém mexeu no seu pisca-pisca (adulto com o bolo de fio na mão, Pipo puxando a ponta que sai da caixa)",
         acoes_ad=[dict(em=t_mex, faz="treme", dur=0.35, forca=6)], acoes_pipo=[dict(em=t_mex, faz="squash", forca=0.12)],
         acoes_cam=[dict(em=1.3, faz="soco", forca=0.03)])
# S0b: close no nó
c = m.cam(2.0, 0.34, 0.55)
m.cena(t_ele - 0.12, c, "Ele deu o nó sozinho (close no bolo com o nó, cara do adulto)", [], [adulto(c, "bravo", [dict(em=t_soz, faz="expressao", para="surpreso")], olhar="esq")],
       frente=[fio(c, "fio", FIO_CAIXA), caixa(c, 215, 1500, 0.55, sobre="piso"), bolo(c, [dict(em=t_no, faz="squash", forca=0.18), dict(em=t_soz, faz="treme", dur=0.5, forca=7)])],
       textos=[T(c, "t1", "ELE DEU O NÓ", 0.125, t_no - 0.15, 78)],
       acoes=[dict(em=t_no, faz="zoom", para=2.14, dur=1.1)])

# ---- S1a: "Você guardou ele esticadinho em janeiro."
t_g, t_est, t_jan = tw(1, "guardou"), tw(1, "esticadinho"), tw(1, "janeiro")
ESTICA = dict(na_mao="fio", nos=0.0, rabo=[-215, 150])
close(lin(1) - 0.08, "Você guardou ele esticadinho em janeiro (Pipo estica o fio retinho; folha de JANEIRO na parede)",
      lambda c: pipo_close(c, [dict(em=t_est, faz="muda", prop="maos", para=[[-185, 95], [185, 95]], dur=0.4), dict(em=t_jan, faz="pula", altura=18)],
                           maos=[[-185, 95], [185, 95]], vai_maos=[16, 0, 0.9], boca="sorriso", **ESTICA),
      textos=[lambda c: T(c, "t1", "GUARDOU CERTINHO", 0.128, t_g, 68)],
      extra=[], z=1.9)
cn = m.cenas[-1]
c = cam_pipo(1.9)
cn["elementos"].insert(0, m.O(c, "mes", "folha_mes", 735, 890, 0.62, parede=True, flutua="pendurada na parede", mes="JANEIRO", acoes=[dict(em=t_jan - 0.1, faz="squash", forca=0.16)]))
cn["acoes"] = [dict(em=t_est, faz="zoom", para=2.04, dur=1.3)]

# ---- S1b: "Hoje abriu a caixa: um bolo."
t_hoje, t_abriu, t_cx, t_um, t_bolo = tw(1, "Hoje"), tw(1, "abriu"), tw(1, "caixa"), tw(1, "um"), tw(1, "bolo")
abertura(t_hoje - 0.12, "Hoje abriu a caixa: um bolo (Pipo puxa o fio da caixa e vem cada vez mais nó; adulto suspira olhando para a câmera)", texto0=False, expr="triste", nos=0.1,
         acoes_ad=[dict(em=t_um, faz="expressao", para="bravo")],
         acoes_pipo=[dict(em=t_abriu, faz="muda", prop="nos", para=1.6, dur=t_bolo - t_abriu + 0.2, curva="linear"), dict(em=t_bolo, faz="treme", dur=0.45, forca=8)],
         textos=[T(cam0(), "t2", "HOJE: UM BOLO", 0.132, t_cx, 92)], acoes_cam=[dict(em=t_um, faz="zoom", para=1.5, dur=0.7)])

# ---- S2a: "Dois cientistas testaram isso com barbante, não com pisca-pisca,"
t_dois, t_test, t_barb, t_nao, t_numa, t_caixa = tw(2, "Dois"), tw(2, "testaram"), tw(2, "barbante"), tw(2, "não"), tw(2, "numa"), tw(2, "caixa")
BAR = dict(maos=[[-95, 30], [95, 30]], vai_maos=[10, 8, 1.3], na_mao="barbante", cai=0.0)
close(lin(2) - 0.08, "Dois cientistas testaram isso com barbante, não com pisca-pisca (Pipo solta um barbante dentro de uma caixa de sapato)",
      lambda c: pipo_close(c, [dict(em=t_barb, faz="muda", prop="cai", para=1.0, dur=t_numa - t_barb - 0.15), dict(em=t_nao, faz="pula", altura=14)], olhar="camera", s=0.6, **BAR),
      textos=[lambda c: T(c, "fonte", "Raymer e Smith, PNAS 2007", 0.105, t_dois, 44, cor="#FFFFFF", som="pop"),
              lambda c: T(c, "t1", "BARBANTE", 0.145, t_barb, 78), lambda c: T(c, "t2", "NÃO PISCA-PISCA", 0.2, t_nao, 60, cor="#FF5A6E")],
      acoes=[dict(em=t_test, faz="zoom", para=2.08, dur=1.8)])

# ---- S2b: "numa caixa girando."
GIRA = dict(maos=[[-128, 105], [128, 105]], na_mao="caixa", giro=0.0)
fim_giro = lin(3) - 0.08
close(t_numa - 0.1, "numa caixa girando (Pipo gira a caixa fechada com as duas mãos; contador de voltas)",
      lambda c: pipo_close(c, [dict(em=t_numa, faz="muda", prop="giro", para=3.0, dur=fim_giro - t_numa, curva="linear")], **GIRA),
      textos=[lambda c: T(c, "t1", "NUMA CAIXA GIRANDO", 0.13, t_caixa, 74)], z=2.2)

# ---- S3a: "Em dez segundos,"
t_dez, t_seg, t_met, t_comp, t_saiu, t_no3 = tw(3, "dez"), tw(3, "segundos"), tw(3, "metade"), tw(3, "compridos"), tw(3, "saiu"), tw(3, "nó")
close(lin(3) - 0.08, "Em dez segundos (a caixa gira com o relógio de 10 s correndo)",
      lambda c: pipo_close(c, [dict(em=lin(3), faz="muda", prop=p, para=10.0, dur=t_met - lin(3) - 0.22, curva="linear") for p in ("giro", "seg")],
                           seg=0.0, **dict(GIRA, giro=0.0)),
      textos=[lambda c: T(c, "t1", "EM 10 SEGUNDOS", 0.13, t_dez, 90, cor="#FFFFFF")], z=2.2, sy=0.59, acoes=[dict(em=t_dez, faz="zoom", para=2.3, dur=1.0)])

# ---- S3b: "metade dos fios compridos saiu com nó." (Pipo abre a caixa e estoura)
t_pop = TM["lines"][3]["words"][-1][1] + 0.21          # logo no fim da palavra "nó"
ABRE = dict(maos=[[-130, 120], [130, 120]], na_mao="caixa_no", seg=10)
close(t_met - 0.1, "metade dos fios compridos saiu com nó (Pipo abre a caixa, o barbante sai com nó e ela ESTOURA em pipoca)",
      lambda c: pipo_close(c, [dict(em=t_met, faz="muda", prop="maos", para=[[-150, 55], [150, 55]], dur=0.5), dict(em=t_pop, faz="estoura", som="estouro", volume=0.45)], s=0.68, **ABRE),
      textos=[lambda c: T(c, "t1", "METADE COM NÓ", 0.125, t_met, 100), lambda c: T(c, "ig", "Ig Nobel 2008", 0.19, t_saiu, 46, cor="#FFFFFF", som=None)],
      z=2.05, acoes=[dict(em=t_pop, faz="soco", forca=0.06)])

# ---- S4: "Fio comprido dá muito mais nó."  o fio atravessa a sala até a árvore, com os nós à vista
t_fio, t_m2 = tw(4, "Fio"), tw(4, "muito")
LONGO = [(600, 1690), (475, 1700), (330, 1660), (225, 1530), (175, 1420), (250, 1240), (360, 1330), (560, 1560), (650, 1470), (690, 1300), (780, 1130), (850, 1000), (800, 920)]
NOS = [(LONGO[1], 82), ((255, 1530), 72)]


def estica(em, liga, pts, bolos, textos, zoom, expr):
    c = m.cam_sala(zoom, 0.5, 0.60)
    m.cena(em, c, liga, [arvore(c)], [adulto(c, expr, olhar="camera", mao_d=loc(590, 1075))],
           frente=[fio(c, "longo", pts, motivo="esticado no chão até a árvore"), bolo(c, raio=84), fio(c, "desce", FIO_CAIXA), caixa(c, 215, 1822, 0.62),
                   pipo_mesa(c, [dict(em=em + 0.15, faz="pula", altura=14)], forma="pipoca", maos=[[-175, 100], [60, 120]], vai_maos=[40, 0, 2.0], na_mao="fio", nos=0.0, rabo=[-300, 60]),
                   ] + [m.O(c, "no%d" % i, "bolo_luz", x, y, 1.0, parede=True, flutua="nó deitado no chão", plano="frente", raio=r,
                            acoes=[dict(em=em + 0.05 + 0.12 * i, faz="squash", forca=0.2)]) for i, ((x, y), r) in enumerate(bolos)],
           textos=textos(c), acoes=[dict(em=em + 0.1, faz="zoom", para=zoom + 0.06, dur=0.9)])


estica(lin(4) - 0.08, "Fio comprido (Pipo estica o pisca-pisca pelo chão da sala até a árvore)", LONGO, [],
       lambda c: [T(c, "t1", "FIO COMPRIDO", 0.12, t_fio, 80)], 1.38, "surpreso")
estica(t_m2 - 0.08, "muito mais nó (o fio comprido aparece cheio de nós no chão; adulto frustrado)", LONGO, NOS,
       lambda c: [T(c, "t1", "MAIS NÓ", 0.14, t_m2, 112, cor="#FF5A6E")], 1.38, "bravo")

# ---- S5a: "Enrola num papelão."
t_enr, t_pap, t_senao, t_ano, t_de, t_novo = tw(5, "Enrola"), tw(5, "papelão"), tw(5, "Senão"), tw(5, "ano"), tw(5, "de"), tw(5, "novo")
ROLO = dict(maos=[[-132, 100], [132, 100]], na_mao="papelao")
close(lin(5) - 0.08, "Enrola num papelão (Pipo enrola o pisca-pisca num papelão com dois cortes nas pontas)",
      lambda c: pipo_close(c, [dict(em=lin(5), faz="muda", prop="enrolado", para=0.7, dur=t_senao - lin(5), curva="linear")], forma="pipoca", s=0.62, boca="sorriso", enrolado=0.05, **ROLO),
      textos=[lambda c: T(c, "t1", "ENROLA NO PAPELÃO", 0.13, t_enr, 76, cor="#52E0A1")], z=2.0)
# ---- S5b: "Senão, no ano que vem," (câmera fecha: tensão)
t_manda = FIM - 1.5
close(t_senao - 0.08, "Senão, no ano que vem (a câmera fecha no papelão quase cheio)",
      lambda c: pipo_close(c, [dict(em=t_senao, faz="muda", prop="enrolado", para=1.0, dur=max(0.4, t_manda - t_senao - 0.1), curva="linear")], forma="pipoca", s=0.62, enrolado=0.7, **ROLO),
      textos=[lambda c: T(c, "t1", "SENÃO...", 0.14, t_senao, 100, cor="#FF5A6E")], z=2.25, acoes=[dict(em=t_senao, faz="zoom", para=2.4, dur=1.0)])

# ---- S6: "de novo:" volta ao enquadramento do quadro 0, com o pedido de envio no último 1,5 s
abertura(t_manda, "de novo: o mesmo bolo na mão (volta o quadro 0) e MANDA PRA QUEM MONTA A ÁRVORE", texto0=False,
         textos=[T(cam0(), "m1", "MANDA PRA QUEM", 0.11, t_manda, 80, cor="#FFFFFF", som=None), T(cam0(), "m2", "MONTA A ÁRVORE", 0.175, t_manda, 84, som=None)],
         acoes_ad=[dict(em=t_novo, faz="treme", dur=0.3, forca=6)])
A = "assets/sfx/"
sfx = [
    [A + "air-whoosh/whoosh_1passada.ogg", lin(1) - 0.2, 0.25], [A + "air-whoosh/whoosh_1passada.ogg", t_hoje - 0.2, 0.2],
    [A + "air-whoosh/whoosh_1passada.ogg", lin(2) - 0.2, 0.25], [A + "air-whoosh/whoosh_1passada.ogg", lin(4) - 0.2, 0.25],
    [A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", lin(3) - 0.12, 0.4],
    [A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", lin(5) - 0.12, 0.4],
    [A + "3-pop-sounds/pop3.ogg", lin(1) - 0.05, 0.3],
]
for cn_ in m.cenas:
    cn_["brilho"] = 0.78          # noite: a sala escurece, textos não
CFG = m.monta(sfx=sfx, musica="percussao", silencios=[], musica_ganho=1.2, cauda=0.0)
for e in m.valida(aviso=True):
    print("VALIDA:", e)
m.salva(CFG, HERE)
print("cenas:", len(m.cenas), [round(c["em"], 2) for c in m.cenas], FIM)
