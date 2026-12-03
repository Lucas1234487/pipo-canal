"""cenas.json do H 03/12 (Rei Midas em 2 capítulos, loop no abraço). Estilo misto; cenários e objetos em kit2d/midas.py.
Uso: python3 gen_cenas.py [WORK]   (WORK tem o timing.json; saída: WORK/cenas.json + cama de som em /tmp/claude-0/heavy/midas_*.wav)
LOOP: a 1ª e a última cena são a MESMA composição (função `loop`): mesmos ids na mesma ordem; a última termina no zoom e na posição da mão do quadro 0."""
import json, math, os, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
WORK = sys.argv[1] if len(sys.argv) > 1 else HERE
TM = json.load(open(f"{WORK}/timing.json"))
FPS = 30
N = int(math.ceil(TM["total"] * FPS))
PER = N / FPS                      # período do loop
TFIM = round((N - 1) / FPS, 4)     # instante do último quadro
HEAVY = "/tmp/claude-0/heavy"
os.makedirs(HEAVY, exist_ok=True)


def lin(i):
    return round(TM["lines"][i]["start"], 2)


def lfim(i):
    return round(TM["lines"][i]["start"] + TM["lines"][i]["dur"], 2)


def tw(i, palavra, n=1):
    k = 0
    for w, s, d in TM["lines"][i]["words"]:
        if w.strip(".,:;!?").lower() == palavra.lower():
            k += 1
            if k == n:
                return round(s, 2)
    raise SystemExit(f"palavra {palavra} (linha {i}) não achada")


# ---------------------------------------------------------------- elenco
REI = dict(idade="adulto", corpo="forte", pele="media", cabelo="curto", cabelo_cor="castanho", barba=True, tunica="#1F7A70", roupa="#1F7A70",
           calca="#26355C", sapato="#6B4128", manto="#B23A48", coroa=True, manga="longa")
FILHA = dict(idade="crianca", pele="media", cabelo="longo", cabelo_cor="castanho", vestido="#B58CE8", saia_simples=True, sapato="#7A4A9E")
VELHO = dict(idade="idoso", corpo="medio", pele="clara", cabelo="calvicie", cabelo_cor="branco", barba=True, tunica="#A9825A", roupa="#A9825A",
             calca="#6B4128", sapato="#6B4128", oculos=False, manga="longa")


def xy(wx, wy):
    return dict(x=round(wx / 1080, 4), y=round(wy / 1920, 4))


def H_(base, id, wx, wy, s, acoes=None, **kw):
    d = dict(base, id=id, tipo="humano", escala=s, acoes=acoes or [], **xy(wx, wy))
    d.update(kw)
    return d


def O(id, tipo, wx, wy, s=1.0, camada="meio", acoes=None, **kw):
    return dict(id=id, tipo=tipo, escala=s, camada=camada, acoes=acoes or [], **xy(wx, wy), **kw)


def muda(em, prop, para, dur=0.4, **kw):
    return dict(em=round(em, 3), faz="muda", prop=prop, para=para, dur=round(dur, 3), **kw)


def mover(em, wx, wy, dur, curva="suave"):
    return dict(em=em, faz="move", para=[round(wx / 1080, 4), round(wy / 1920, 4)], dur=dur, curva=curva)


def expr(em, e):
    return dict(em=em, faz="expressao", para=e)


def zoom(em, z, dur, curva="suave"):
    return dict(em=em, faz="zoom", para=z, dur=round(dur, 4), curva=curva)


def pan(em, wx, wy, dur, curva="suave"):
    return dict(em=em, faz="pan", para=[round(wx / 1080, 4), round(wy / 1920, 4)], dur=dur, curva=curva)


def braco(id, pts, ang, r=92, camada="meio", acoes=None, **kw):
    return dict(id=id, tipo="mi_braco", x=0.5, y=0.5, pts=pts, ang=ang, r=r, camada=camada, acoes=acoes or [], **kw)


def pipo(wx, pes, s, acoes=None, olhar="esq", **kw):
    return dict(id="pipo", tipo="pipo", escala=s, olhar=olhar, acoes=acoes or [], **xy(wx, pes - 285 * s), **kw)


CENAS = []


def cena(em, cenario, liga, lugar, els, z=1.0, cx=540, cy=960, acoes=None, deriva=0.0, **kw):
    c = dict(em=round(em, 3), cenario=cenario, paleta="noite", lugar=lugar, liga_com=liga, zoom=z, cx=round(cx / 1080, 4), cy=round(cy / 1920, 4),
             deriva=deriva, elementos=els, acoes=acoes or [])
    c.update(kw)
    CENAS.append(c)
    return c


SALAO = "salão do palácio (colunas, janela com passarinho e cortina, tocha, tapete)"
JARDIM = "jardim do palácio (sebe, árvore, palácio ao fundo, grama com flores)"
JANTAR = "sala de jantar à noite (janela com lua, duas tochas, mesa com toalha coral)"
DOURADO = dict(ouro=1.0, passaro="ouro")


# ---------------------------------------------------------------- QUADRO 0 / LOOP
def loop(em, fim):
    """Ombro da filha (de costas, braços abertos) e a mão dourada do rei a um palmo. fim=True: a mão chega ao lugar exato do quadro 0."""
    rei_x, rei_y, s = 830, 961, 1.7
    ombro = [rei_x - 120 * s, rei_y - 88 * s]
    pts = [[round(ombro[0] + 8), round(ombro[1] + 8)], [600, 905], [552, 968]]
    if fim:                                      # a mão chega de volta ao lugar do quadro 0
        br_ac, extra = [muda(em, "u", 1.0, TFIM - em)], dict(de=[612, 935], u=0.0)
    else:                                        # o dourado sobe pelos dedos
        br_ac, extra = [muda(0.25, "ouro", 0.92, 2.2, curva="linear")], dict(de=[612, 935], u=1.0)
    els = [
        H_(REI, "rei", rei_x, rei_y, s, expressao="surpreso", sem_piscar=True, sem_braco=-1, mao_d=[150, 55], mao_tipo="aberta", mao_ouro=1.0, respira=False, sombra=False),
        braco("braco", pts, 163, r=92, manga="#1F7A70", ouro=0.45, acoes=br_ac, **extra),
        O("filha", "mi_menina_costas", 180, 848, 1.0),
        O("faisca", "mi_brilhos", 385, 1020, 1.0, camada="topo", raio=140, qtd=9, per=PER, semente=11),
        # título pequeno do quadro 0 (guardrail quadro1), igual no fim para o loop; posição calculada para o zoom 1,10
        dict(id="gancho", tipo="texto", x=round(0.5 + (0.31 - 0.5) / 1.1, 4), y=round(0.5 + (0.17 - 0.5) / 1.1, 4), texto="NÃO TOCA\nNELA, REI!", tam=56,
             cor="#FFF8EC", acoes=[], pode_sobrepor=True),
    ]
    c = dict(vida=False, janela=True, jx=250, tocha=False, ouro=1.0, passaro=False, colunas=[40, 1040], permite_sobre_rosto=False)
    if fim:
        cena(em, "midas_salao", "E ele abriu os braços também: corta no meio e volta à mão dourada a um palmo da filha", SALAO + ", todo dourado", els,
             z=1.062, acoes=[zoom(em, 1.10, TFIM - em, "linear")], **c)
    else:
        cena(em, "midas_salao", "Tudo que ele toca vira ouro: a mão do rei, dourado subindo pelos dedos, a um palmo da filha", SALAO + ", todo dourado", els,
             z=1.10, acoes=[zoom(0.0, 1.22, lin(1) - 0.9, "linear"), dict(em=tw(0, "Tudo", 2), faz="soco", forca=0.05)], **c)


loop(0.0, False)

# ---------------------------------------------------------------- CAPÍTULO 1
t = lfim(0) + 0.02


def rei_moedas(expr_="cansado", vai=True):
    kw = dict(expressao=expr_, mao_d=[185, -105], item_d="moeda")
    if vai:
        kw["vai_d"] = [0, 16, 1.1]
    return H_(REI, "rei", 400, 1010, 1.45, **kw)


def bau(acoes=None):
    return O("bau", "mi_bau", 790, 1450, 0.95, acoes=acoes)


cartela1 = O("cap1", "mi_cartela", 540, 300, 1.0, camada="topo", cap="CAPÍTULO 1", sub="O PEDIDO",
             acoes=[dict(em=t, faz="entra", jeito="aparece", dur=0.2), dict(em=lin(1) - 0.05, faz="sai", jeito="some", dur=0.2)])
cena(t, "midas_salao", "Midas era o rei mais rico da Frígia: rei contando moedas ao lado do baú cheio", SALAO,
     [rei_moedas(), bau(), cartela1], acoes=[zoom(t, 1.07, 1.8)])
cena(tw(1, "mais") - 0.05, "midas_salao", "o rei mais rico: close no baú transbordando de moedas e na mão com a moeda", SALAO,
     [rei_moedas(), bau([dict(em=tw(1, "rico"), faz="squash", forca=0.08)]), O("br", "mi_brilhos", 790, 1180, 1.0, camada="topo", raio=190, qtd=10)],
     z=1.38, cx=640, cy=990, acoes=[zoom(tw(1, "mais"), 1.45, 1.6)])
cena(tw(1, "E") - 0.1, "midas_salao", "E achava pouco: rosto entediado do rei, moeda na mão", SALAO,
     [rei_moedas("cansado", False)], z=1.85, cx=480, cy=790, acoes=[zoom(tw(1, "E"), 2.0, 1.2)])

# ---------------------------------------------------------------- jardim: o velho
S_ = 1.25
VX, RX_, PY = 270, 790, 1075
PK, PS = (535, 1090), (535, 1030)           # onde as mãos se encontram: velho no chão / de pé


def loc(p, px, py, s, oy=0):
    return [round((p[0] - px) / s), round((p[1] - py) / s - oy)]


cena(lin(2) - 0.08, "midas_jardim", "Um dia, ajudou um velho perdido no jardim: o velho sentado na grama, o rei chegando", JARDIM,
     [H_(VELHO, "velho", VX, PY, S_, ajoelhado=1.0, expressao="triste"),
      H_(REI, "rei", 920, PY, S_, expressao="surpreso", acoes=[mover(lin(2), RX_, PY, 0.9, "linear")], passo=True)],
     acoes=[zoom(lin(2), 1.06, 1.4)])
t = tw(2, "ajudou") + 0.45
tl = tw(2, "perdido") + 0.05
cena(t, "midas_jardim", "o rei estende a mão e ajuda o velho a levantar", JARDIM,
     [H_(VELHO, "velho", VX, PY, S_, ajoelhado=1.0, expressao="neutro", mao_d=[loc(PK, VX, PY, S_, 120), loc(PS, VX, PY, S_, 0)], k_d=0.0,
         acoes=[muda(tl, "ajoelhado", 0.0, 0.4), muda(tl, "k_d", 1.0, 0.4), expr(tl + 0.5, "feliz")]),
      H_(REI, "rei", RX_, PY, S_, expressao="feliz", mao_e=[loc(PK, RX_, PY, S_), loc(PS, RX_, PY, S_)], k_e=0.0, acoes=[muda(tl, "k_e", 1.0, 0.4)])],
     z=1.12, cx=540, cy=940, acoes=[zoom(t, 1.18, 2.0)])
t = lin(2) + (tw(2, "O") - lin(2)) - 0.1
cena(t, "midas_jardim", "O velho era amigo de um deus: brilho roxo acende atrás da árvore", JARDIM,
     [O("arv", "mi_arvore", 905, 1370, 1.0, roxo=0.0, acoes=[muda(tw(2, "amigo"), "roxo", 1.0, 0.8)]),
      H_(VELHO, "velho", 190, 1090, 1.15, expressao="feliz"),
      H_(REI, "rei", 545, 1090, 1.1, expressao="neutro", acoes=[expr(tw(2, "deus") - 0.1, "surpreso")])],
     acoes=[zoom(t, 1.12, 1.6), pan(t, 580, 930, 1.6)])

# ---------------------------------------------------------------- o deus
cena(lin(3) - 0.08, "midas_jardim", "E o deus ofereceu um presente: figura alta de manto roxo e coroa de folhas estende a mão", JARDIM,
     [O("deus", "mi_deus", 800, 1470, 1.0, acoes=[dict(em=lin(3) - 0.08, faz="entra", jeito="aparece", dur=0.4)]),
      H_(REI, "rei", 250, 1080, 1.3, expressao="surpreso", mao_d=[150, 0], mao_tipo="aberta")],
     acoes=[zoom(lin(3), 1.08, 1.8)], brilho=0.88)
t = tw(3, "qualquer") - 0.1
cena(t, "midas_jardim", "qualquer desejo: close dos olhos arregalados do rei, faíscas roxas", JARDIM,
     [H_(REI, "rei", 470, 1000, 1.6, expressao="surpreso"),
      O("br", "mi_brilhos", 520, 560, 1.0, camada="topo", raio=360, qtd=12, semente=5)],
     z=1.45, cx=500, cy=740, acoes=[zoom(t, 1.65, 1.0)], brilho=0.88)

# ---------------------------------------------------------------- o pedido
cena(lin(4) - 0.08, "midas_salao", "Midas nem pensou: sorriso enorme", SALAO,
     [H_(REI, "rei", 540, 960, 1.8, expressao="surpreso", acoes=[expr(tw(4, "nem"), "gargalhada")])],
     z=1.2, cx=540, cy=820, acoes=[zoom(lin(4), 1.38, 1.8)])
t = tw(4, "Quero") - 0.12


def rei_desejo(ouro_em):
    return H_(REI, "rei", 540, 960, 1.8, expressao="feliz", mao_d=[[165, 105], [185, -45]], mao_e=[[-165, 105], [-185, -45]], k_d=0.0, k_e=0.0,
              mao_tipo="aberta", mao_ouro=0.0, acoes=[muda(t + 0.05, "k_d", 1.0, 0.4), muda(t + 0.05, "k_e", 1.0, 0.4), muda(ouro_em, "mao_ouro", 1.0, 0.8)])


cena(t, "midas_salao", "Quero que tudo que eu tocar vire ouro: as mãos sobem e o dourado toma conta delas", SALAO,
     [rei_desejo(tw(4, "tocar")), O("br1", "mi_brilhos", 207, 880, 1.0, camada="topo", raio=110, qtd=7, k=0.0, semente=2, acoes=[muda(tw(4, "tocar"), "k", 1.0, 0.5)]),
      O("br2", "mi_brilhos", 873, 880, 1.0, camada="topo", raio=110, qtd=7, k=0.0, semente=3, acoes=[muda(tw(4, "tocar"), "k", 1.0, 0.5)])],
     acoes=[zoom(t, 1.16, 1.8), dict(em=tw(4, "vire"), faz="flash", dur=0.2)])

# ---------------------------------------------------------------- três toques
def toque(em, liga, objeto, pts, ang, de, t_toca, t_ouro, extra=(), z=1.0, cx=540, cy=960, dur_ouro=0.5, obj_extra=None, r=96):
    br = braco("braco", pts, ang, r=r, camada="meio", manga="#1F7A70", tipo_mao="aponta", ouro=0.7, de=de, u=0.0,
               acoes=[muda(em, "u", 1.0, max(0.25, t_toca - em))])
    cena(em, "midas_salao", liga, SALAO, list(objeto) + [br] + list(extra), z=z, cx=cx, cy=cy,
         acoes=[zoom(em, z * 1.07, t_ouro - em + 1.0), dict(em=t_ouro, faz="soco", forca=0.05)], janela=False, tocha=False, passaro=False, ouro=0.0,
         colunas=[-300, 1380])


def vira(em, dur=0.5):
    return [muda(em, "ouro", 1.0, dur, curva="suave")]


t = lin(5) - 0.05
toque(t, "Tocou uma rosa. Ouro: o dedo encosta e a rosa vira ouro",
      [O("ped", "mi_pedestal", 660, 1200), O("rosa", "mi_rosa", 660, 1196, 1.15, ouro=0.0, acoes=vira(tw(5, "Ouro", 1), 0.55))],
      [[-260, 1130], [60, 900], [350, 668]], -10, [190, 780], tw(5, "rosa"), tw(5, "Ouro", 1),
      extra=[O("br", "mi_brilhos", 660, 640, 1.0, camada="topo", raio=230, qtd=10, k=0.0, acoes=[muda(tw(5, "Ouro", 1), "k", 1.0, 0.3)])])
t = round(tw(5, "Ouro", 1) + 0.95, 2)
toque(t, "Uma maçã. Ouro: o dedo encosta e a maçã vira ouro",
      [O("ped", "mi_pedestal", 650, 1150), O("maca", "mi_maca", 650, 1148, 1.3, ouro=0.0, acoes=vira(tw(5, "Ouro", 2), 0.55))],
      [[-260, 1100], [40, 950], [270, 850]], 8, [120, 780], tw(5, "maçã") + 0.15, tw(5, "Ouro", 2),
      extra=[O("br", "mi_brilhos", 650, 940, 1.0, camada="topo", raio=260, qtd=10, k=0.0, acoes=[muda(tw(5, "Ouro", 2), "k", 1.0, 0.3)])])
t = tw(5, "A") - 0.12
t_col = tw(5, "palácio")
cena(t, "midas_salao", "A coluna do palácio. Ouro: a mão encosta e a coluna doura de baixo para cima; a Pipo espia atrás do vaso, encantada", SALAO,
     [O("col", "mi_coluna", 430, 1440, 1.0, ouro=0.0, acoes=vira(t_col, tw(5, "Ouro", 3) - t_col + 0.25)),
      braco("braco", [[1320, 1060], [1000, 960], [722, 830]], 182, r=96, manga="#1F7A70", ouro=0.7, de=[920, 860], u=0.0, acoes=[muda(t, "u", 1.0, tw(5, "coluna") - t + 0.2)]),
      pipo(880, 1722, 0.62, olhar="esq", palpebra=0.0, boca="o", acoes=[dict(em=tw(5, "Ouro", 3), faz="pula", altura=22)]),
      O("vaso", "mi_vaso", 900, 1830, 1.0)],
     acoes=[zoom(t, 1.06, 2.0), dict(em=tw(5, "Ouro", 3), faz="soco", forca=0.05)], janela=False, tocha=False, passaro=False, colunas=[-300, 1380])

# ---------------------------------------------------------------- riu a tarde inteira
cena(lin(6) - 0.08, "midas_salao", "Ele riu a tarde inteira: rei gargalhando no salão meio dourado, o passarinho já é de ouro e parado", SALAO,
     [H_(REI, "rei", 640, 940, 1.5, expressao="gargalhada", pose="comemorando", mao_ouro=1.0)],
     acoes=[zoom(lin(6), 1.08, 0.7)], ouro=0.55, passaro="ouro")
cena(tw(6, "tarde") - 0.05, "midas_salao", "close na regra escondida: o passarinho da janela parado, todo de ouro", SALAO,
     [O("br", "mi_brilhos", 330, 570, 1.0, camada="topo", raio=140, qtd=6, semente=8)],
     z=2.0, cx=330, cy=610, acoes=[zoom(tw(6, "tarde"), 2.35, 1.1)], ouro=0.55, passaro="ouro")

# ---------------------------------------------------------------- o jantar (fim do cap. 1 na mordida) e CAPÍTULO 2: a fome
T1 = lfim(6) + 0.1
T2 = lfim(7) + 0.08
JX, JY, JS = 540, 1070, 1.62
PRATO = [62, 62]
BOCA = [34, -106]
cartela2 = O("cap2", "mi_cartela", 570, 345, 0.74, camada="topo", cap="CAPÍTULO 2", sub="A FOME",
             acoes=[dict(em=T2, faz="entra", jeito="aparece", dur=0.2), dict(em=lin(8) - 0.02, faz="sai", jeito="some", dur=0.2)])
cena(T1, "midas_jantar", "À noite: rei sentado à mesa com a comida, tochas acesas", JANTAR,
     [H_(REI, "rei", JX, JY, JS, expressao="feliz", mao_d=PRATO, mao_ouro=1.0, sombra=False),
      O("pao", "mi_pao", 560, 1178, 1.15, camada="topo")],
     acoes=[zoom(T1, 1.07, 1.6)])
t = tw(7, "pegou") - 0.08
cena(t, "midas_jantar", "pegou o pão: o pão sai do prato na mão dele até a boca", JANTAR,
     [H_(REI, "rei", JX, JY, JS, expressao="feliz", mao_d=[PRATO, BOCA], k_d=0.0, item_d="pao", mao_ouro=1.0, sombra=False,
         acoes=[muda(t + 0.2, "k_d", 1.0, 0.9)])],
     z=1.18, cx=540, cy=890, acoes=[zoom(t, 1.28, 1.4)])
t = tw(7, "O", 2) - 0.05
te = tw(7, "endureceu")
cena(t, "midas_jantar", "O pão endureceu na boca: o pão vira ouro, clank, susto", JANTAR,
     [H_(REI, "rei", JX, JY, JS, expressao="feliz", mao_d=BOCA, item_d="pao", item_ouro=0.0, mao_ouro=1.0, sombra=False,
         acoes=[muda(te, "item_ouro", 1.0, 0.45), expr(te + 0.2, "surpreso"), dict(em=te + 0.45, faz="treme", dur=0.35, forca=8)])],
     z=1.55, cx=550, cy=830, acoes=[zoom(t, 1.7, 1.6), dict(em=te + 0.35, faz="soco", forca=0.06)])
t = T2
td = tw(8, "Desceu")
TACA = [112, -86]
cena(t, "midas_jantar", "Bebeu água: a taça na mão dele, água azul chegando à boca", JANTAR,
     [H_(REI, "rei", JX, JY, JS, expressao="neutro", mao_d=[[150, 40], TACA], k_d=0.0, item_d="taca", item_ouro=0.0, mao_ouro=1.0, sombra=False,
         acoes=[muda(lin(8), "k_d", 1.0, 0.7)]), cartela2],
     z=1.3, cx=570, cy=870, acoes=[zoom(t, 1.4, 1.5)])
cena(td - 0.2, "midas_jantar", "Desceu metal: a taça e a água viram ouro sólido; ele engasga, assustado", JANTAR,
     [H_(REI, "rei", JX, JY, JS, expressao="neutro", mao_d=TACA, item_d="taca", item_ouro=0.0, mao_ouro=1.0, sombra=False,
         acoes=[muda(td - 0.1, "item_ouro", 1.0, 0.45), expr(td + 0.35, "nervoso"), dict(em=td + 0.4, faz="treme", dur=0.5, forca=10)])],
     z=1.65, cx=600, cy=810, acoes=[zoom(td - 0.2, 1.8, 1.2)])

# ---------------------------------------------------------------- tudo parado
t = lin(9) - 0.08
cena(t, "midas_salao", "O palácio inteiro brilhava: salão todo dourado e parado (cortina, passarinho, fogo); o rei anda sozinho e a Pipo olha", SALAO,
     [H_(REI, "rei", 760, 1000, 1.05, expressao="triste", mao_ouro=1.0, acoes=[mover(t, 600, 1000, tw(9, "E") - t, "linear")], passo=True),
      pipo(215, 1722, 0.62, olhar="dir"), O("vaso", "mi_vaso", 140, 1835, 0.95, cor="#F5C033")],
     z=1.04, acoes=[zoom(t, 1.0, tw(9, "E") - t, "linear")], vida=False, **DOURADO)
t = tw(9, "E") - 0.08
cena(t, "midas_salao", "E ninguém mais se mexia: ele chega perto e a Pipo recua", SALAO,
     [H_(REI, "rei", 640, 1000, 1.15, expressao="triste", mao_ouro=1.0, mao_e=[-190, 40], mao_tipo="aberta", acoes=[mover(t, 540, 1000, 1.0)]),
      pipo(340, 1735, 0.66, olhar="dir", palpebra=0.0, boca="o", sobrancelha=1.1, acoes=[mover(tw(9, "mais"), 215, 1735 - 285 * 0.66, 0.35), dict(em=tw(9, "mais"), faz="pula", altura=26)]),
      O("vaso", "mi_vaso", 100, 1850, 0.95, cor="#F5C033")],
     z=1.0, acoes=[zoom(t, 1.07, 1.7)], vida=False, **DOURADO)

# ---------------------------------------------------------------- a filha
t = lin(10) - 0.06
ta = tw(10, "abriu") - 0.3


def filha(id, wx, wy, s, acoes=None, **kw):
    kw.setdefault("expressao", "gargalhada")
    return H_(FILHA, id, wx, wy, s, mao_d=[185, 62], mao_e=[-185, 62], mao_tipo="aberta", vai_d=[0, 14, 2.4], vai_e=[0, 14, 2.4], passo=True, acoes=acoes, **kw)


porta_kw = dict(janela=False, tocha=False, vida=False, passaro=False, ouro=1.0, colunas=[40, 1040])
cena(t, "midas_salao", "Aí a porta abriu: a porta grande se abre e entra luz", SALAO + " com a porta grande",
     [O("porta", "mi_porta", 540, 1380, 1.0, abre=0.0, acoes=[muda(ta, "abre", 1.0, 0.7)]),
      filha("filha", 540, 1090, 0.85, acoes=[dict(em=ta + 0.45, faz="entra", jeito="aparece", dur=0.3)])],
     z=1.1, cx=540, cy=1100, acoes=[zoom(t, 1.18, 1.9)], **porta_kw)
t = tw(10, "Era") - 0.08
cena(t, "midas_salao", "Era a filha dele, correndo: a única coisa colorida e em movimento vem na direção da câmera", SALAO + " com a porta grande",
     [O("porta", "mi_porta", 540, 1380, 1.0, abre=1.0),
      filha("filha", 540, 1000, 1.25, acoes=[dict(em=t, faz="escala", para=2.0, dur=1.7, curva="linear"), mover(t, 540, 900, 1.7, "linear")])],
     z=1.06, acoes=[zoom(t, 1.14, 1.7)], **porta_kw)
t = tw(10, "de") - 0.08
cena(t, "midas_salao", "de braços abertos: close do sorriso dela, braços abertos", SALAO + " com a porta grande",
     [O("porta", "mi_porta", 540, 1380, 1.0, abre=1.0),
      filha("filha", 540, 880, 2.1, acoes=[dict(em=t, faz="escala", para=2.45, dur=1.3, curva="linear"), mover(t, 540, 860, 1.3, "linear")])],
     acoes=[zoom(t, 1.08, 1.3)], **porta_kw)

# ---------------------------------------------------------------- contraplano e corte para o quadro 0
t = lin(11) - 0.06
ab = tw(11, "abriu")


def rei_joelhos(k0, expr_, acoes):
    return H_(REI, "rei", 540, 850, 1.55, ajoelhado=1.0, expressao=expr_, mao_d=[[125, 108], [235, 55], [300, -66]], mao_e=[[-125, 108], [-235, 55], [-300, -66]], k_d=k0, k_e=k0,
              mao_tipo="aberta", mao_ouro=1.0, acoes=acoes)


cena(t, "midas_salao", "E ele, sem pensar: de joelhos, olhos abertos e aflitos, as mãos douradas baixas e separadas", SALAO + ", todo dourado",
     [rei_joelhos(0.0, "nervoso", [])], z=1.3, cx=540, cy=800, acoes=[zoom(t, 1.42, ab - t)], **porta_kw)
TL = tw(11, "braços") + 0.04
cena(ab - 0.06, "midas_salao", "abriu os braços: os braços de ouro se abrem (corte no meio do movimento)", SALAO + ", todo dourado",
     [rei_joelhos(0.0, "nervoso", [expr(ab + 0.22, "charmoso"), muda(ab - 0.04, "k_d", 2.0, 0.56, curva="linear"), muda(ab - 0.04, "k_e", 2.0, 0.56, curva="linear")])],
     z=1.1, cx=540, cy=800, acoes=[zoom(ab, 1.0, TL - ab, "linear")], **porta_kw)
loop(TL, True)


# ---------------------------------------------------------------- som: cama que fecha em loop + efeitos (CC0 de assets/ e tons nossos)
SR = 48000
L = int(round(PER * SR))


def le(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.int16).astype(float) / 32768


def grava(nome, x):
    p = f"{HEAVY}/midas_{nome}.wav"
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    return p


mus = le(os.path.join(REPO, "assets/musica/cc0-mystery/mystery%20exploration.mp3"))
X = int(1.5 * SR)
mus = np.tile(mus, int(np.ceil((L + X) / len(mus))))[:L + X]
cama = mus[:L].copy()
rampa = np.linspace(0, 1, X)
cama[:X] = mus[:X] * np.sin(rampa * np.pi / 2) + mus[L:L + X] * np.cos(rampa * np.pi / 2)   # emenda circular: o fim continua no começo
cama *= 0.85 / (np.abs(cama).max() + 1e-9)
# pulso grave (com harmônicos para o celular ouvir), nº inteiro de batidas no loop
nb = int(round(PER / 1.15))
bate = np.arange(int(0.3 * SR)) / SR
b = (np.sin(2 * np.pi * 82 * bate) + 0.6 * np.sin(2 * np.pi * 164 * bate) + 0.35 * np.sin(2 * np.pi * 328 * bate)) * np.exp(-bate * 15) * np.minimum(1, bate / 0.008)
pulso = np.zeros(L)
for k in range(nb):
    for off, g in ((0.0, 1.0), (0.2, 0.55)):
        i = int((k * PER / nb + off + 0.02) * SR)
        idx = (np.arange(len(b)) + i) % L
        pulso[idx] += b * g
cama_p = grava("cama", cama + 0.45 * pulso)


def tlim(nome, freqs, dur=0.7, g=0.8):
    t_ = np.arange(int(dur * SR)) / SR
    x = sum(np.sin(2 * np.pi * f * t_) * np.exp(-t_ * (5 + 2 * i)) / (1 + 0.5 * i) for i, f in enumerate(freqs))
    return grava(nome, g * x / np.abs(x).max() * np.minimum(1, t_ / 0.003))


TL1 = tlim("tlim", (1568, 2349, 3951))
CLANK = tlim("clank", (523, 1245, 1661, 2790), 0.6, 0.95)
tz = np.arange(int((lin(10) - lin(9)) * SR)) / SR
zum = (np.sin(2 * np.pi * 110 * tz) + 0.5 * np.sin(2 * np.pi * 221 * tz) + 0.3 * np.sin(2 * np.pi * 333 * tz)) * (0.8 + 0.2 * np.sin(2 * np.pi * 1.3 * tz))
zum *= np.minimum(1, tz / 0.4) * np.minimum(1, (tz[-1] - tz) / 0.4)
ZUM = grava("zumbido", 0.4 * zum)

SF = "assets/sfx/100-cc0-sfx-2/sfx100v2_"
sfx = [
    [TL1, 0.02, 0.35], [SF + "metal_02.ogg", 0.05, 0.2], [TL1, tw(0, "Tudo", 2), 0.4],
    ["assets/sfx/pop-sounds/pop1.ogg", lfim(0) + 0.03, 0.4],
    [SF + "metal_01.ogg", tw(1, "rico"), 0.22], [SF + "metal_03.ogg", tw(1, "pouco"), 0.18],
    [SF + "footstep_wood_01.ogg", lin(2) + 0.15, 0.25], [SF + "footstep_wood_02.ogg", lin(2) + 0.55, 0.25],
    [TL1, tw(2, "amigo"), 0.15], ["assets/sfx/air-whoosh/whoosh_1passada.ogg", lin(3) - 0.1, 0.25], [TL1, tw(3, "desejo"), 0.22],
    [TL1, tw(4, "vire"), 0.4], [TL1, tw(4, "ouro"), 0.3],
    [TL1, tw(5, "Ouro", 1), 0.5], [TL1, tw(5, "Ouro", 2), 0.5], [TL1, tw(5, "Ouro", 3), 0.55],
    ["assets/sfx/pop-sounds/pop4.ogg", tw(5, "Ouro", 3) + 0.1, 0.3],
    ["assets/sfx/pop-sounds/pop1.ogg", T2, 0.4], [CLANK, tw(7, "endureceu") + 0.1, 0.55], [CLANK, tw(8, "Desceu") + 0.05, 0.45],
    [ZUM, lin(9), 0.28], ["assets/sfx/pop-sounds/pop7.ogg", tw(9, "mais"), 0.3],
    [SF + "door_01.ogg", tw(10, "abriu") - 0.3, 0.55],
] + [[SF + f"footstep_wood_0{1 + k % 4}.ogg", round(tw(10, "Era") + 0.28 * k, 2), 0.28 + 0.02 * k] for k in range(10)] + [
    [TL1, TL, 0.3], [cama_p, 0.0, 0.13],
]
silencio = grava("mudo", np.zeros(SR))          # a trilha entra como efeito (cama_p), sem ducking nas bordas: o loop não dá tranco
CFG = dict(paleta="noite", musica=silencio, whoosh_nos_cortes=False, cauda=0.0, sfx=[[s[0], round(s[1], 3), s[2]] for s in sfx], cenas=CENAS)
json.dump(CFG, open(f"{WORK}/cenas.json", "w"), ensure_ascii=False, indent=1)
print("cenas:", len(CENAS), "N:", N, "dur:", round(PER, 2))
print("cortes:", [c["em"] for c in CENAS])
