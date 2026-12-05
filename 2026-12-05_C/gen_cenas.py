"""Gera cenas.json do 2026-12-05_C ("o gato de Schrödinger nunca existiu") com o MOLDE do pilar C: a sala de vó na noite de Natal do começo ao fim.
Copiado do gen_cenas.py de 2026-12-04_C / 12-01_C: trocam objetos (kit2d/schrodinger_c.py), textos e tempos. Posições em px de MUNDO (y = apoio)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "..", "kit2d"), "/home/claude/pipo-canal/kit2d"):
    sys.path.append(_p)
from moldes.C import Molde

WORK = HERE
TM = json.load(open(f"{WORK}/timing.json"))
if "Chrôdinguer" in TM["lines"][2]["text"]:          # a legenda sai de lines[].text: grafia correta na tela (as palavras/tempos ficam como na fala)
    TM["lines"][2]["text"] = TM["lines"][2]["text"].replace("Chrôdinguer", "Schrödinger")
    json.dump(TM, open(f"{WORK}/timing.json", "w"), ensure_ascii=False, indent=1)
m = Molde("sala_vo", TM)
tw, lin = m.tw, m.lin
PX, PY = 1080.0, 1920.0
TOTAL = TM["total"]


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def W_(c, wx, wy):
    return list(c.mundo(*at(c, wx, wy)))


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def P(c, id, tipo, wx, wy, s=1.0, motivo="pendurado na parede da sala", **kw):
    return O(c, id, tipo, wx, wy, s, parede=True, flutua=motivo, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def fixo(c, id, s, sx, sy, **kw):
    t = m.texto(c, id, s, sx, sy, 0.0, som=None, **kw)
    t["acoes"] = []
    return t


def moca(c, wx, wy=1560, s=1.0, expr="neutro", acoes=None, sobre="tapete", **kw):
    d = dict(idade="adulto", corpo="curvilineo", cabelo="sereia", cabelo_cor="castanho_escuro", pele="media", roupa="#2F8F5B", calca="#2B3A67",
             expressao=expr, olhar="camera")
    d.update(kw)
    sx, sy = at(c, wx, wy)
    return m.humano(c, "moca", sx, sy, s * c.z, acoes=acoes or [], sobre=sobre, **d)


def pipo(c, wx, wy, s=0.6, sobre="tapete", acoes=None, forma=None, olhar="esq", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def gato(c, wx, wy, s=0.62, expr="feliz", acoes=None, **kw):
    return O(c, "gato", "bicho", wx, wy, s, plano="fundo", sobre="tapete", especie="gato", vista="frente", pose="agachado", expressao=expr, acoes=acoes or [], **kw)


def sala(c, arvore=True, janela=True, retrato=False, rs=1.1, ra=None, pisca=True, estante=True):
    f = [P(c, "noite", "clima_parede", 540, 960, 1.0, "tom de noite na parede", cor="#2B2F6B", a=0.62)]
    if estante:
        f.append(O(c, "est", "estante", 455, 1372, 1.0))
    if janela:
        f.append(P(c, "jan", "janela_noite", 885, 470, 0.8))
    if retrato:
        f.append(P(c, "ret", "retrato", 455, 590 - 175 * rs, rs, "retrato na prateleira em cima da estante", ri=0.0, acoes=ra or []))
    if pisca:
        f.append(P(c, "pisca", "fio_luz", 540, 700 if not (retrato or janela) else 660, 1.0, "pisca-pisca preso na parede", cada=75, grossura=6,
                   pts=[[-540, -30], [-270, 30], [0, -30], [270, 30], [540, -30]]))
    if arvore:
        f.append(P(c, "arv", "arvore_natal", 940, 1390 - 321, 1.0, "árvore de Natal apoiada no chão", altura=560, luz="noite", camada="meio"))
    return f


_cena = m.cena


def cena(em, c, liga, fundo=(), personagem=(), frente=(), textos=(), **kw):
    kw.setdefault("luz", "noite")
    kw.setdefault("paleta", "uva")
    kw.setdefault("lugar", "sala de vó na noite de Natal: estante, janela com a noite, pisca-pisca, árvore, tapete de crochê e mesa de centro")
    _cena(em, c, liga, list(fundo), list(personagem), list(frente), list(textos), **kw)


m.cena = cena


def pres(c, wx, wy, s=1.7, acoes=None):
    return P(c, "pres", "presente", wx, wy, s, "presente seguro nas duas mãos da moça", cor="#E8452C", fita="#FFD21F", plano="frente", acoes=acoes or [])


TIT = "NÃO É DUAS COISAS"
GX, GS = 400, 1.12
GCY = 1560 - 338 * GS
PY0 = GCY + 78 * GS


def segura(**kw):
    d = dict(mao_e=[-82, 82], mao_d=[82, 82], vai_e=[0, 16, 4.0], vai_d=[0, 16, 4.0], mao_tipo="segura")
    d.update(kw)
    return d


def chacoalha(t0, dur):
    return [dict(em=round(t0, 2), faz="treme", dur=dur, forca=11)]


# ---------- QUADRO 0 e último quadro: MESMO enquadramento, mesma pose
def quadro0(em, liga, final=False):
    c = m.cam(1.2, 0.5, 0.66)
    h = moca(c, GX, 1560, GS, "nervoso", [dict(em=round(em + 0.75, 2), faz="sobrancelha", para=1.2)], **segura())
    pk = pres(c, GX, PY0, acoes=chacoalha(em + 0.02, 1.3))
    p = pipo(c, 662, 1490, 0.64, palpebra=0.05, boca="o", rot=-16, olhar="esq",
             acoes=[dict(em=round(em + 0.9, 2), faz="squash", forca=0.12)])
    if not final:
        tx = [fixo(c, "t1", TIT, 0.5, 0.115, tam=78)]
    else:
        tx = [fixo(c, "t1", TIT, 0.5, 0.115, tam=78), fixo(c, "t2", "VOCÊ ACHAVA QUE ERA SÉRIO?", 0.5, 0.745, tam=62, cor="#FFFFFF")]
        tx[1]["acoes"] = [dict(em=round(TOTAL - 0.2, 2), faz="sai", jeito="pop")]
    m.cena(em, c, liga, sala(c, janela=False) + [P(c, "jan0", "janela_noite", 885, 560, 0.75)], [h], [pk, p], textos=tx)


quadro0(0, "Seu presente fechado: a moça sacode o presente sobre a mesa de centro, confusa; a Pipo encosta o ouvido no pacote")

# ---------- S0b: "não é duas coisas ao mesmo tempo"
t = tw(0, "duas") + 0.18
c = m.cam(1.4, 0.46, 0.70)          # mais baixa: os pés da Pipo no piso aparecem acima da legenda
m.cena(t, c, "não é duas coisas ao mesmo tempo: close no pacote sacudido, dois pontos de interrogação, a Pipo escuta", sala(c, janela=False, arvore=False), [
    moca(c, GX, 1560, GS, "surpreso", [dict(em=tw(0, "tempo"), faz="expressao", para="nervoso")], olhar="baixo", **segura(vai_e=[14, 0, 5.0], vai_d=[14, 0, 5.0]))], [
    pres(c, GX, PY0, acoes=chacoalha(t, 1.3)),
    pipo(c, 645, 1520, 0.52, rot=-20, olhar="cima", acoes=[dict(em=tw(0, "mesmo"), faz="pula", altura=18)])],
    textos=[T(c, "t1", "MEIA?", 0.153, 0.17, tw(0, "coisas"), tam=76, cor="#FFFFFF"), T(c, "t2", "CANECA?", 0.76, 0.22, tw(0, "tempo"), tam=70)])

# ---------- S1: o gato da caixa nunca existiu
t = lin(1) - 0.1
c = m.cam(1.4, 0.48, 0.755)       # base da caixa acima da faixa da legenda: a sombra de contato aparece
BX, BY = 410, 1560
t_puf = tw(1, "existiu")
cb_ = O(c, "cx_f", "caixa_papelao", BX, BY, 1.0, sobre="tapete", parte="fundo", sombra_larg=1.3)
g = gato(c, BX, 1502, 0.66, acoes=[])
fim = [g["x"], g["y"]]
g["x"], g["y"] = W_(c, 215, g["y"] * PY - 90)
g["acoes"] = [dict(em=t, faz="move", para=fim, dur=0.45, curva="linear"), dict(em=t, faz="pula", altura=170), dict(em=t + 0.47, faz="squash", forca=0.22),
              dict(em=t_puf + 0.08, faz="sai", jeito="pop")]
frente_cx = O(c, "cx", "caixa_papelao", BX, BY, 1.0, sobre="tapete", parte="frente", aba=0.0,
              acoes=[dict(em=tw(1, "nunca"), faz="muda", prop="aba", para=0.45, dur=0.3), dict(em=t_puf + 0.2, faz="muda", prop="aba", para=0.0, dur=0.2)])
puf = P(c, "puf", "puf", BX, 1370, 1.0, "nuvem de desenho do sumiço", u=0.0, permite_sobre_rosto=True,
        acoes=[dict(em=t_puf - 0.05, faz="muda", prop="u", para=1.0, dur=0.5, curva="linear")])
m.cena(t, c, "E o gato da caixa nunca existiu: o gato pula na caixa, a Pipo mexe na aba, puf, caixa vazia", sala(c, janela=False, arvore=False, pisca=False), [
    cb_, g, frente_cx,
    pipo(c, 690, 1575, 0.62, rot=-8, braco_ang=170, olhar="esq",
         acoes=[dict(em=tw(1, "nunca"), faz="gira", para=-18, dur=0.3), dict(em=t_puf, faz="gira", para=10, dur=0.15), dict(em=t_puf, faz="pula", altura=45)])],
    [puf], textos=[T(c, "t1", "NUNCA EXISTIU", 0.5, 0.125, tw(1, "nunca"), tam=88)])


# ---------- S2a: 1935, o físico imaginou o gato
def retrato_pipo(em, c, liga, personagem, frente=(), textos=(), ra=None, **kw):
    m.cena(em, c, liga, sala(c, arvore=False, retrato=True, ra=ra, pisca=False) + [O(c, "pol_f", "poltrona", 720, 1500, 1.0, sobre="tapete", parte="tudo")],
           personagem, frente, textos=textos, **kw)


t = lin(2) + 0.08
c = m.cam(1.0, 0.5, 0.5)
t_nome = tw(2, "Chrôdinguer")
retrato_pipo(t, c, "Em 1935, Schrödinger: o retrato do físico na estante e a Pipo, no braço da poltrona, aponta com a régua", [
    moca(c, 170, 1530, 0.9, "neutro", [dict(em=t_nome, faz="expressao", para="surpreso")], pose="mao_na_cintura", olhar="dir"),
    pipo(c, 520, 1172, 0.6, sobre="poltrona", braco_ang=-110, mao_fechada=True, olhar="cima",
         acoes=[dict(em=t_nome, faz="pula", altura=16)])],
    frente=[P(c, "reg", "regua", 420, 945, 1.0, "régua na mão da Pipo", vetor=[14, -340], plano="frente",
              acoes=[dict(em=t_nome, faz="pula", altura=16)])],
    textos=[T(c, "t1", "SCHRÖDINGER, 1935", 0.5, 0.745, t_nome - 0.4, tam=70)])

# ---------- S2b: imaginou o gato pra provocar uma ideia
t = tw(2, "imaginou") - 0.08
c = m.cam(1.08, 0.52, 0.485)
retrato_pipo(t, c, "imaginou o gato pra provocar uma ideia: balão de pensamento do físico com a caixa e o gato", [
    pipo(c, 925, 1172, 0.46, sobre="poltrona", olhar="esq", boca="o",
         acoes=[dict(em=tw(2, "gato"), faz="pula", altura=20), dict(em=tw(2, "provocar"), faz="squash", forca=0.14)])],
    frente=[P(c, "bal", "balao_caixa", 600, 850, 0.95, "balão de pensamento do retrato", plano="frente",
              acoes=[dict(em=t + 0.1, faz="entra", jeito="pop"), dict(em=tw(2, "provocar"), faz="soco", forca=0.1)])],
    textos=[T(c, "t1", "SÓ NA IMAGINAÇÃO", 0.5, 0.745, tw(2, "gato"), tam=70)],
    ra=[dict(em=tw(2, "provocar"), faz="muda", prop="ri", para=0.45, dur=0.2)])

# ---------- S3: o átomo não decide nada até alguém olhar
t = lin(3) - 0.04
c = m.cam(1.2, 0.5, 0.70)
t_olha, t_al = tw(3, "olhar"), tw(3, "alguém")
at_ = O(c, "atomo", "atomo", 570, 1698, 1.0, plano="frente", sobre="mesa", alt=330, decidido=0.0, sombra_larg=1.9, sombra_dy=8,
        acoes=[dict(em=t_olha, faz="muda", prop="decidido", para=1.0, dur=0.05), dict(em=t_olha, faz="squash", forca=0.12)])
m.cena(t, c, "o átomo não decide nada até alguém olhar: o átomo pisca entre duas cores, ela olha e ele para numa só; a Pipo se assusta",
       sala(c, janela=False), [
    moca(c, 270, 1560, 1.05, "neutro", [dict(em=t_al, faz="olha", para="dir"), dict(em=t_al, faz="expressao", para="desconfiado"),
                                        dict(em=t_olha + 0.05, faz="expressao", para="surpreso")], pose="mao_na_cintura", olhar="camera")], [
    at_,
    pipo(c, 800, 1570, 0.64, braco_ang=190, olhar="esq",
         acoes=[dict(em=t_olha + 0.05, faz="pula", altura=70), dict(em=t_olha + 0.05, faz="gira", para=12, dur=0.15)])],
    textos=[T(c, "t1", "INDECISO?", 0.5, 0.115, tw(3, "decide"), tam=84, sai=t_al - 0.05),
            T(c, "t2", "OLHOU, DECIDIU", 0.5, 0.115, t_al, tam=76)], paleta="petroleo")


# ---------- S4a: se vale pro átomo...
def caixa_gato(c, wx, acoes_g=None, acoes_c=None, expr="feliz"):
    a = O(c, "cx_f", "caixa_papelao", wx, 1560, 1.0, sobre="tapete", parte="fundo", acoes=list(acoes_c or []))
    g = gato(c, wx, 1502, 0.66, expr, acoes_g, permite_sobre_rosto=True)
    f = O(c, "cx", "caixa_papelao", wx, 1560, 1.0, sobre="tapete", parte="frente", acoes=list(acoes_c or []))
    return [a, g, f]


t = lin(4) - 0.06
c = m.cam(1.35, 0.50, 0.72)
els = caixa_gato(c, 360)
for e in els:
    e["acoes"] = [dict(em=t + 0.2, faz="move", para=W_(c, 405, e["y"] * PY), dur=1.0)]
els[1]["acoes"].append(dict(em=t, faz="treme", dur=1.4, forca=3))
p = pipo(c, 640, 1575, 0.62, rot=-15, braco_ang=180, olhar="esq")
p["acoes"] = [dict(em=t + 0.2, faz="move", para=W_(c, 685, p["y"] * PY), dur=1.0), dict(em=tw(4, "átomo"), faz="squash", forca=0.12)]
m.cena(t, c, "Se vale pro átomo: a Pipo empurra a caixa com o gato ronronando", sala(c, janela=False, arvore=False, pisca=False), els + [p],
       textos=[T(c, "t1", "VALE PRO ÁTOMO?", 0.5, 0.125, tw(4, "vale"), tam=76), T(c, "t2", "prrr...", 0.22, 0.24, t + 0.3, tam=58, cor="#FFFFFF")])

# ---------- S4b: PICO: vale pro gato? a Pipo incha, treme e ESTOURA em "Ridículo"
t = tw(4, "vale", 2) - 0.1
T_EST = tw(4, "Ridículo")
t_g = tw(4, "gato")
c = m.cam(1.2, 0.54, 0.705)
p = pipo(c, 690, 1580, 0.70, olhar="camera", boca="o", palpebra=0.0, permite_sobre_rosto=True)
e0, y0 = p["escala"], p["y"]
e1 = round(e0 * 1.3, 4)
y1 = round((y0 * PY - 285 * (e1 - e0)) / PY, 4)
p["acoes"] = [dict(em=t_g, faz="escala", para=e1, dur=T_EST - t_g - 0.1, curva="linear"), dict(em=t_g, faz="move", para=[p["x"], y1], dur=T_EST - t_g - 0.1, curva="linear"),
              dict(em=t_g, faz="treme", dur=round(T_EST - t_g, 2), forca=9), dict(em=t_g + 0.5, faz="squash", forca=0.12),
              dict(em=T_EST, faz="estoura", som="estouro", volume=0.71), dict(em=T_EST + 0.45, faz="pula", altura=60)]
els = caixa_gato(c, 375, acoes_g=[dict(em=T_EST, faz="pula", altura=40), dict(em=T_EST, faz="expressao", para="assustado"), dict(em=T_EST + 0.4, faz="expressao", para="feliz")])
quente = P(c, "quente", "clima_parede", 540, 960, 1.0, "luz quente do estouro", cor="#F05D4E", a=0.0, acoes=[dict(em=T_EST, faz="muda", prop="a", para=0.85, dur=0.12)])
m.cena(t, c, "vale pro gato? Ridículo: a Pipo arregala o olho, incha, treme e estoura em pipoca", (lambda f: f[:1] + [quente] + f[1:])(sala(c, janela=False, arvore=False)), els + [p],
       textos=[T(c, "t1", "VALE PRO GATO?", 0.5, 0.115, t_g, tam=80, sai=T_EST - 0.05), T(c, "t2", "RIDÍCULO!", 0.5, 0.13, T_EST, tam=120)],
       paleta="tomate", acoes=[dict(em=T_EST, faz="flash", dur=0.2), dict(em=T_EST, faz="soco", forca=0.08), dict(em=T_EST, faz="treme", dur=0.45, forca=14)])

# ---------- S5: ele tava rindo da ideia
t = lin(5) - 0.05
t_rin = tw(5, "rindo")
c = m.cam(1.0, 0.5, 0.555)         # cena sobe um pouco: a Pipo-pipoca sentada na almofada fica acima da legenda
p = pipo(c, 720, 1312, 0.62, sobre="poltrona", forma="pipoca", olhar="camera", boca="sorriso", palpebra=0.3)
p["acoes"] = [dict(em=t, faz="gira", para=-28, dur=0.28), dict(em=t + 0.3, faz="gira", para=28, dur=0.35), dict(em=t + 0.68, faz="gira", para=-28, dur=0.35),
              dict(em=t + 1.06, faz="gira", para=18, dur=0.3), dict(em=t + 0.1, faz="treme", dur=1.5, forca=6), dict(em=t_rin, faz="pula", altura=40)]
m.cena(t, c, "Ele tava rindo da ideia: a Pipo-pipoca rola de rir na poltrona e o físico ri no retrato",
       sala(c, arvore=False, retrato=True, rs=1.2, ra=[dict(em=t + 0.1, faz="muda", prop="ri", para=1.0, dur=0.15), dict(em=t_rin, faz="soco", forca=0.08)], pisca=False)
       + [O(c, "pol_f", "poltrona", 720, 1500, 1.0, sobre="tapete", parte="tudo")],
       [moca(c, 170, 1530, 0.9, "feliz", [dict(em=t_rin, faz="pula", altura=22)], pose="acenando", olhar="dir"), p],
       textos=[T(c, "t1", "ERA DEBOCHE", 0.5, 0.745, t_rin, tam=74), T(c, "t2", "HA HA HA!", 0.76, 0.40, t + 0.2, tam=70, cor="#FFFFFF")], paleta="tomate")

# ---------- S6: LOOP: o mesmo quadro 0
T_LOOP = round(tw(5, "E") - 0.55, 2)
quadro0(T_LOOP, "E é por isso que (seu presente fechado...): o mesmo quadro 0, ela sacode o presente de novo", final=True)
m.valida()

SF = "assets/sfx/100-cc0-sfx-2/"
WH = "assets/sfx/air-whoosh/whoosh_1passada.ogg"
POP = "assets/sfx/pop-effect-sounds/p_4.ogg"
POP2 = "assets/sfx/3-pop-sounds/pop2.ogg"
sfx = [
    [POP2, 0.02, 0.5],
    [[SF + "sfx100v2_door_03.ogg", 0, 0.2, 0.05], 0.5, 0.2],            # o pacote sacode
    [POP2, round(tw(0, "coisas"), 2), 0.55], [POP, round(tw(0, "tempo"), 2), 0.55],
    [WH, round(lin(1) - 0.15, 2), 0.35],
    [["assets/sfx/80-cc0-creature-sfx/cute_03.ogg", 0, 0.6, 0.1], round(lin(1) + 0.38, 2), 0.35],
    [WH, round(t_puf - 0.08, 2), 0.5], [POP, round(t_puf, 2), 0.9],
    [WH, round(lin(2) - 0.12, 2), 0.3], [POP2, round(t_nome, 2), 0.6],
    [POP, round(tw(2, "imaginou"), 2), 0.6], ["assets/sfx/a-slide-pop-sound/slidepop_0.mp3", round(tw(2, "provocar"), 2), 0.3],
    [WH, round(lin(3) - 0.08, 2), 0.3], [POP2, round(tw(3, "decide"), 2), 0.4], ["assets/sfx/memes/certo.ogg", round(t_olha, 2), 0.45],
    [WH, round(lin(4) - 0.1, 2), 0.3], ["assets/sfx/80-cc0-creature-sfx/breath.ogg", round(lin(4) + 0.1, 2), 0.3],
    [["assets/sfx/memes/riser.ogg", 0, 1.1, 0.1], round(T_EST - 1.2, 2), 0.2],
    [["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", 0, 0.3, 0.1], round(T_EST, 2), 0.57],
    [POP, round(T_EST, 2), 0.85],
    [WH, round(lin(5) - 0.1, 2), 0.3], ["assets/sfx/memes/boing.ogg", round(t_rin, 2), 0.3],
    [WH, round(T_LOOP - 0.08, 2), 0.35], [POP2, round(T_LOOP + 0.05, 2), 0.6],
]
CFG = m.monta(sfx=sfx, musica="misterio", silencios=[[round(T_EST - 0.25, 2), round(T_EST, 2)]], musica_ganho=1.9)
m.salva(CFG, WORK)
print("cenas:", len(m.cenas), "T_EST", T_EST, "T_LOOP", T_LOOP, "TOTAL", TOTAL)
