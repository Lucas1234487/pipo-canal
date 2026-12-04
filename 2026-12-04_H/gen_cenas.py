"""cenas.json do H 04/12 (Mary Celeste). Estilo misto; cenários e objetos em kit2d/navio.py.
Uso: python3 gen_cenas.py [WORK]. Gera também as 2 ilustrações (PNG) e a trilha em /tmp/claude-0/heavy/nv_*."""
import copy, json, os, subprocess, sys, wave
import numpy as np
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
WORK = sys.argv[1] if len(sys.argv) > 1 else HERE
sys.path.insert(0, os.path.join(REPO, "kit2d"))
import render2d

TM = json.load(open(f"{WORK}/timing.json"))
HEAVY = "/tmp/claude-0/heavy"
os.makedirs(HEAVY, exist_ok=True)


def lin(i):
    return round(TM["lines"][i]["start"], 2)


def tw(i, palavra, n=1):
    k = 0
    for w, s, d in TM["lines"][i]["words"]:
        if w.strip(".,:;!?").lower() == palavra.lower():
            k += 1
            if k == n:
                return round(s, 2)
    raise SystemExit(f"palavra {palavra} (linha {i}) não achada")


# ---------------------------------------------------------------- elenco
DEVEAU = dict(idade="adulto", corpo="medio", pele="media", cabelo="curto", cabelo_cor="castanho", barba=True, sem_riscos=True, roupa="#E9DCC0", jaqueta="#B08A56", manga="longa", calca="#2B3A55", sapato="#2B1D16")
WRIGHT = dict(idade="adulto", corpo="medio", tronco_reto=True, sem_blush=True, sem_riscos=True, pele="clara", cabelo="curto", cabelo_cor="ruivo", roupa="#E9DCC0", jaqueta="#2A8A7E", manga="longa", calca="#5A4234", sapato="#2B1D16")
DOYLE = dict(idade="adulto", corpo="medio", pele="clara", cabelo="curto", cabelo_cor="castanho_escuro", barba="bigode", roupa="#F4EBDC", jaqueta="#7A3040", manga="longa", calca="#33384A", sapato="#2B1D16")


def xy(wx, wy):
    return dict(x=round(wx / 1080, 4), y=round(wy / 1920, 4))


def H(base, id, wx, pes, s=1.2, acoes=None, **kw):
    d = dict(base, id=id, tipo="humano", escala=s, acoes=acoes or [], **xy(wx, pes - 338 * s))
    d.update(kw)
    return d


def O(id, tipo, wx, wy, s=1.0, camada="topo", acoes=None, **kw):
    return dict(id=id, tipo=tipo, escala=s, camada=camada, acoes=acoes or [], **xy(wx, wy), **kw)


def pipo(wx, pes, s=0.42, acoes=None, olhar="dir", forma=None, **kw):
    d = dict(id="pipo", tipo="pipo", escala=s, olhar=olhar, camada="topo", acoes=acoes or [], **xy(wx, pes - (200 if forma else 285) * s), **kw)
    if forma:
        d["forma"] = forma
    return d


def costas(id, wx, pes, s, **kw):
    return O(id, "nv_costas", wx, pes, s, camada="meio", **kw)


def muda(em, prop, para, dur=0.4, **kw):
    return dict(em=round(em, 3), faz="muda", prop=prop, para=para, dur=round(dur, 3), **kw)


def mover(em, wx, wy, dur, curva="suave"):
    return dict(em=round(em, 3), faz="move", para=[round(wx / 1080, 4), round(wy / 1920, 4)], dur=round(dur, 3), curva=curva)


def expr(em, e):
    return dict(em=round(em, 3), faz="expressao", para=e)


def pula(em, a=20):
    return dict(em=round(em, 3), faz="pula", altura=a)


def zoom(em, z, dur, curva="linear"):
    return dict(em=round(em, 3), faz="zoom", para=z, dur=round(dur, 3), curva=curva)


CENAS = []


def cena(em, cenario, liga, lugar, els, z=1.0, cx=540, cy=960, ate=None, push=0.05, acoes=None, textos=(), **kw):
    """textos = (id, texto, sx, sy, em, tam, cor): posição em fração da TELA (convertida pela câmera da cena)."""
    for id_, s, sx, sy, tem, tam, cor in textos:
        k = 1 + (push if ate else 0) * 0.8                    # compensa o avanço da câmera: o texto não sai da zona segura
        wx, wy = cx + (sx - 0.5) / k * 1080 / z, cy + (sy - 0.5) / k * 1920 / z
        els = els + [dict(id=id_, tipo="texto", texto=s, tam=round(tam / z), cor=cor, camada="topo", pode_sobrepor=True,
                          acoes=[] if tem <= 0 else [dict(em=round(tem, 2), faz="entra", jeito="pop")], **xy(wx, wy))]
    ac = list(acoes or [])
    if ate and push:
        ac.append(zoom(em, round(z * (1 + push), 3), ate - em))
    c = dict(em=round(em, 3), cenario=cenario, paleta="noite", lugar=lugar, liga_com=liga, zoom=z, cx=round(cx / 1080, 4), cy=round(cy / 1920, 4),
             deriva=0.0, elementos=els, acoes=ac)
    c.update(kw)
    CENAS.append(c)
    return c


CONV = "convés do veleiro de 1872, mar cinza desfocado ao fundo, 1º plano de barril, corda ou escotilha"
CONVO = "convés do veleiro na versão do mito: dourado demais, velas inteiras, bote no lugar; 1º plano de barril e corda"
CAB = "cabine do capitão (vigia redonda, porta, prateleira de mapas, mesa)"
PORAO = "porão do navio visto pela escotilha (barris, tábuas, luz de cima)"
ESC = "escritório de 1884 (janela com chuva, estante, lampião a óleo, escrivaninha alta)"
MESA = "mesa do escritor de 1884 vista de cima (manuscrito, tinteiro, lampião, papéis)"
AM, BR = "#FFD23F", "#FFF8EC"


def primeiro(wx=140, wy=1850, s=1.05):
    return O("fg", "nv_primeiro", wx, wy, s)


def deveau(expr_="surpreso", wx=540, pes=1440, s=1.2, acoes=None, **kw):
    return H(DEVEAU, "deveau", wx, pes, s, acoes, expressao=expr_, **kw)


# ---------------------------------------------------------------- ilustrações (o quadro 0 que vira papel, e o esboço do convés real)
def png(nome, els, ouro):
    cfg = dict(paleta="noite", sombra_contato=True, cenas=[dict(em=0.0, cenario="nv_conves", paleta="noite", zoom=1.0, cx=0.5, cy=0.5, deriva=0.0, ouro=ouro,
                                                             vida=False, elementos=els)])
    f = render2d.Filme(None, cfg=copy.deepcopy(cfg), timing=TM)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920)
    ctx = cairo.Context(surf); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    f.desenha_cena(ctx, f.cenas[0], 1.0, 1.0)
    p = f"{HEAVY}/nv_{nome}.png"
    surf.write_to_png(p)
    return p


IMG_OURO = png("ouro", [deveau("surpreso", olhar="dir", respira=False), primeiro()], True)
IMG_REAL = png("real", [primeiro()], False)

# ---------------------------------------------------------------- L0 quadro 0
t = tw(0, "E") - 0.05
cena(0.0, "nv_conves", "Esse marinheiro subiu num navio perfeito: Deveau assustado no convés dourado e vazio", CONVO,
     [deveau("surpreso", olhar="dir", acoes=[dict(em=1.45, faz="olha", para="esq"), pula(1.8, 12)]), primeiro()],
     ate=t, push=0.07, ouro=True, textos=[("t0", "PERFEITO. E VAZIO.", 0.5, 0.13, 0.0, 78, AM)])
cena(t, "nv_conves", "E não achou ninguém: close no rosto assustado olhando o convés vazio", CONVO,
     [deveau("nervoso", olhar="esq", acoes=[dict(em=tw(0, "ninguém"), faz="olha", para="dir")])],
     z=1.5, cx=540, cy=880, ate=lin(1), push=0.1, ouro=True, textos=[("t0", "NINGUÉM", 0.5, 0.14, tw(0, "ninguém"), 90, BR)])


# ---------------------------------------------------------------- L1 cabine perfeita
def wright_porta(expr_="nervoso", acoes=None, **kw):
    return H(WRIGHT, "wright", 815, 1300, 1.08, acoes, expressao=expr_, **kw)


def mesa(posta=1, wy=1470):
    return O("mesa", "nv_mesa_cabine", 540, wy, 1.0, posta=posta)


def pip_mapa(acoes=None, **kw):
    return pipo(375, 1008, 0.44, acoes, sombrancelha=1.0, **kw)


t1, t2 = tw(1, "mesa") - 0.1, tw(1, "botes") - 0.1
cena(lin(1), "nv_cabine", "Você conhece a história: cabine arrumada demais, Wright nervoso na porta, Pipo na prateleira de mapas", CAB,
     [wright_porta(olhar="esq"), pip_mapa([dict(em=lin(1) + 0.7, faz="olha", para="esq"), dict(em=lin(1) + 1.2, faz="olha", para="dir")], olhar="dir"), mesa()],
     ate=t1, ouro=True, textos=[("t1", "VOCÊ CONHECE...", 0.5, 0.13, lin(1), 68, BR)])
cena(t1, "nv_cabine", "mesa posta, chá morno: close nas xícaras fumegando e no prato; Pipo desconfiada", CAB,
     [pip_mapa([pula(tw(1, "chá"), 14)], palpebra=0.45), mesa()],
     z=1.45, cx=490, cy=1330, ate=t2, ouro=True, textos=[("t1", "CHÁ MORNO?", 0.5, 0.80, tw(1, "chá"), 82, AM)])
cena(t2, "nv_cabine", "botes no lugar: pela vigia, os dois botes pendurados certinhos", CAB,
     [O("br", "mi_brilhos", 262, 520, 1.0, raio=210, qtd=9)],
     z=2.0, cx=270, cy=640, ate=lin(2), push=0.08, ouro=True, textos=[("t1", "BOTES NO LUGAR", 0.5, 0.77, t2, 70, AM)])

# ---------------------------------------------------------------- L2 dez pessoas
t = tw(2, "no") - 0.05


CW = dict(roupa="#2A8A7E", cabelo_cor="#C8531F", pele_cor="#F7B6A2", calca="#5A4234")


def dois_costas(a=(400, 690), pes=1230, s=0.72):
    return [costas("c1", a[0], pes, s, calca="#2B3A55"), costas("c2", a[1], pes + 20, s * 0.96, **CW)]


cena(lin(2), "nv_conves", "Dez pessoas sumiram: dois marinheiros pequenos de costas olhando o mar sem fim; corrimão molhado na frente", CONV,
     dois_costas() + [O("rail", "nv_corrimao", 540, 1500, 1.0), O("cad", "nv_caderno", 300, 1505, 1.0, n=10)],
     ate=t, textos=[("t1", "MARY CELESTE", 0.5, 0.11, lin(2), 72, BR), ("t2", "achado em 4/12/1872", 0.5, 0.17, lin(2) + 0.2, 52, AM)])
cena(t, "nv_conves", "no meio do mar: o diário de bordo no corrimão com dez riscos", CONV,
     [O("rail", "nv_corrimao", 540, 1500, 1.0), O("cad", "nv_caderno", 300, 1505, 1.0, n=0, acoes=[muda(t, "n", 10, 0.8, curva="linear")]),
     pipo(540, 1498, 0.36, [pula(t + 0.5, 18)], olhar="esq", forma=None, boca="triste")],
     z=1.75, cx=360, cy=1370, ate=lin(3), ouro=False, textos=[("t1", "10 PESSOAS", 0.5, 0.2, t, 86, AM)])

# ---------------------------------------------------------------- L3 a luz falha
t0, fim = lin(3), lin(4)
a, b = tw(3, "marinheiro") + 0.2, tw(3, "verdade")
cortes = [(t0, True), (a, False), (a + 0.14, True), (b, False), (b + 0.12, True), (b + 0.24, False), (b + 0.34, True)]
for k, (em, ouro) in enumerate(cortes):
    ex = "neutro" if em < a else "triste"
    zz = 1.7 + 0.12 * (em - t0) / (fim - t0)
    cena(em, "nv_conves", "Só que o marinheiro de verdade contou outra coisa: close de Deveau franzindo a testa; a luz dourada falha", CONVO if ouro else CONV,
         [deveau(ex, olhar="camera")], z=zz, cx=540, cy=850, ate=(cortes[k + 1][0] if k + 1 < len(cortes) else fim), push=0.02, ouro=ouro, rasgada=False, botes=1)


# ---------------------------------------------------------------- L4 água / vela / escotilha
def wright_agua(expr_="nervoso", acoes=None, **kw):
    return H(WRIGHT, "wright", 540, 1560, 1.25, acoes, expressao=expr_, **kw)


t_v, t_e = tw(4, "Vela") - 0.08, tw(4, "Escotilha") - 0.08
cena(lin(4), "nv_porao", "Água até a cintura no porão: Wright de pé na água, olhando em volta", PORAO,
     [wright_agua(olhar="dir", acoes=[dict(em=tw(4, "cintura"), faz="olha", para="esq")])],
     ate=t_v, push=0.12, agua=True, nivel=1295, textos=[("t1", "ÁGUA NO PORÃO", 0.5, 0.13, lin(4), 76, BR)])
cena(t_v, "nv_conves", "Vela rasgada: a vela em tiras batendo no vento", CONV, [], z=1.55, cx=740, cy=520, ate=t_e, push=0.1)
cena(t_e, "nv_conves", "Escotilha aberta: a tampa caída no tábuado, Wright olhando para ela", CONV,
     [H(WRIGHT, "wright", 810, 1330, 0.95, expressao="surpreso", olhar="esq"),
      O("esc", "nv_escotilha", 420, 1600, 1.15, acoes=[dict(em=t_e + 0.1, faz="treme", dur=0.3, forca=6)]), O("fg", "nv_barril", 30, 1900, 1.0)],
     ate=lin(5))

# ---------------------------------------------------------------- L5 comida e carga
t = tw(5, "a", 1) - 0.05
bate = tw(5, "carga")
cena(lin(5), "nv_porao", "Comida pra meses: caixote cheio de sacos e latas no porão", PORAO,
     [wright_agua("surpreso", wx=300, olhar="dir") if False else H(WRIGHT, "wright", 270, 1540, 1.15, expressao="surpreso", olhar="dir"),
      O("cx", "nv_caixote", 760, 1560, 1.05), O("br", "nv_barril", 1010, 1500, 0.9, camada="meio")],
     ate=t, textos=[("t1", "COMIDA PRA MESES", 0.5, 0.13, lin(5), 70, AM)])
cena(t, "nv_porao", "e a carga inteirinha: Wright bate num barril cheio, fileiras de barris intactos", PORAO,
     [H(WRIGHT, "wright", 330, 1540, 1.15, expressao="neutro", olhar="dir", pose="apontando", aponta_para=[1, 0.25], acoes=[pula(bate, 8), pula(bate + 0.35, 8)]),
      O("b1", "nv_barril", 660, 1560, 1.3, toca=0.0, acoes=[muda(bate, "toca", 1.0, 0.1), muda(bate + 0.2, "toca", 0.0, 0.1), muda(bate + 0.35, "toca", 1.0, 0.1), muda(bate + 0.6, "toca", 0.0, 0.2)]),
      O("b2", "nv_barril", 940, 1510, 1.15, camada="meio")],
     z=1.08, cx=570, cy=980, ate=lin(6), textos=[("t1", "CARGA INTEIRA", 0.5, 0.13, t, 76, BR)])

# ---------------------------------------------------------------- L6 o bote
t = tw(6, "o") - 0.08


def olhando():
    return [H(DEVEAU, "deveau", 215, 1330, 0.92, expressao="surpreso", olhar="dir"), H(WRIGHT, "wright", 880, 1330, 0.92, expressao="nervoso", olhar="esq")]


cena(lin(6), "nv_conves", "Faltava uma coisa só: os dois marinheiros se olham por cima do berço vazio do bote", CONV,
     olhando() + [O("sup", "nv_suporte", 540, 1420, 0.8), O("bar", "nv_barril", 150, 1890, 1.1), pipo(150, 1593, 0.42, boca="o", palpebra=0.0, acoes=[pula(tw(6, "só"), 16)])],
     ate=t, textos=[("t1", "FALTAVA UMA COISA", 0.5, 0.13, lin(6), 68, BR)])
cena(t, "nv_conves", "o único bote do navio: close no suporte vazio e no cabo cortado pendendo", CONV,
     [O("sup", "nv_suporte", 540, 1420, 0.8)],
     z=1.55, cx=610, cy=1180, ate=lin(7), push=0.09, textos=[("t1", "O ÚNICO BOTE", 0.5, 0.22, tw(6, "bote"), 84, AM)])

# ---------------------------------------------------------------- L7 cabine real
t = tw(7, "o") - 0.12
cena(lin(7), "nv_cabine", "E quem ajudou a deixar o navio perfeito: Deveau intrigado diante do armário de instrumentos vazio, goteira", CAB,
     [H(DEVEAU, "deveau", 815, 1300, 1.08, expressao="neutro", olhar="esq", acoes=[expr(tw(7, "deixar"), "bravo")]), O("arm", "nv_armario", 330, 1230, 0.85, camada="meio")],
     ate=t, textos=[("t1", "E A FAMA?", 0.5, 0.13, lin(7), 70, BR)])
cena(t, "nv_cabine", "o navio perfeito?: armário de instrumentos aberto e vazio (só o molde do sextante e do cronômetro)", CAB,
     [O("arm", "nv_armario", 330, 1230, 0.85, camada="meio")],
     z=1.7, cx=320, cy=1160, ate=lin(8), push=0.1, textos=[("t1", "SEM SEXTANTE", 0.5, 0.17, t, 72, BR)])

# ---------------------------------------------------------------- L8 A VIRADA: o convés dourado era papel
z0 = lin(8) + 0.12
te = max(tw(8, "escritor"), round(z0 + 0.55, 2))
PX, PY, PS = 540, 830, 0.62


def papel(u=1.0, acoes=None, img=IMG_OURO, **kw):
    kw.setdefault("px", PX); kw.setdefault("py", PY); kw.setdefault("ps", PS)
    return O("papel", "nv_papel", 0, 0, 1.0, img=img, u=u, respira=False, sombra=False, pode_sobrepor=True, permite_sobre_rosto=True, acoes=acoes, **kw)


def surge(em):
    return [dict(em=round(em, 2), faz="entra", jeito="aparece", dur=0.3)]


nib = (732, 806)
dd = min(1.8, lin(9) - z0 - 0.85)
desenha = [muda(z0 + 0.65, "bote", 1.0, dd, curva="linear")]
vai = [mover(z0 + 0.65 + k * dd / 7, nib[0] - 75 + 25 * k, nib[1] + (28 if k % 2 else -4), dd / 7) for k in range(7)]
cena(lin(8), "nv_mesa", "Um escritor, onze anos depois: a câmera recua e o convés dourado vira ilustração numa folha; a mão desenha o último bote; Pipo estoura", MESA,
     [papel(0.0, [muda(z0, "u", 1.0, 0.85, curva="suave")] + desenha, bote=0.0),
      O("tin", "nv_tinteiro", 470, 1790, 0.95, apoio=True, acoes=surge(z0 + 0.35)),
      O("lamp", "nv_lampiao", 110, 1800, 0.75, apoio=True, acoes=surge(z0 + 0.35)),
      O("mao", "nv_mao", nib[0] - 75, nib[1], 1.0, permite_sobre_rosto=True, acoes=surge(z0 + 0.55) + vai),
      pipo(285, 1790, 0.42, surge(z0 + 0.4) + [dict(em=te, faz="estoura", som="estouro", volume=0.55), pula(te + 0.45, 40)], boca="o")],
     acoes=[dict(em=te, faz="flash", dur=0.18), dict(em=te, faz="soco", forca=0.06)],
     textos=[("t1", "VIROU CONTO", 0.5, 0.11, te, 92, AM), ("t2", "1884", 0.5, 0.77, tw(8, "onze"), 92, BR)])


# ---------------------------------------------------------------- L9 o escritor
def escritor(wx=620, pes=1530, s=1.2, expr_="neutro", escreve=True, acoes=None, **kw):
    if escreve:
        kw.update(mao_d=[50, 118], mao_e=[-120, 100], vai_d=[5, 0, 1.6])
    return H(DOYLE, "doyle", wx, pes, s, acoes, expressao=expr_, **kw)


def mesa_escr(u_ac=None, wx=560):
    return [O("tab", "nv_tabua", wx, 1600, 1.0, h=300, w=620), O("folha", "nv_folha", wx + 20, 1298, 1.15, u=0.15, acoes=u_ac or []),
            O("tin", "nv_tinteiro", wx + 250, 1296, 0.55),
            O("pena", "nv_escreve", 680, 1264, 1.1, pode_sobrepor=True, respira=False)]


t = tw(9, "fingindo") - 0.08
cena(lin(9), "nv_escritorio", "Um jovem escreveu um conto: o jovem escritor de bigode escrevendo rápido; lampião na frente; Pipo lendo", ESC,
     [escritor(olhar="esq")] + mesa_escr([muda(lin(9), "u", 0.6, t - lin(9), curva="linear")]) +
     [O("lamp", "nv_lampiao", 130, 1880, 1.25), pipo(300, 760, 0.36, forma="pipoca", acoes=[pula(tw(9, "conto"), 22)])],
     cy=1090, ate=t, janela="chuva", textos=[("t1", "UM JOVEM ESCRITOR", 0.5, 0.13, lin(9), 68, BR)])
cena(t, "nv_escritorio", "fingindo ser o único sobrevivente: close na folha 'Depoimento' sendo escrita; Pipo lê por cima", ESC,
     [escritor(expr_="charmoso", olhar="esq")] + mesa_escr([muda(t, "u", 1.0, lin(10) - t, curva="linear")]) +
     [pipo(320, 760, 0.36, forma="pipoca", acoes=[pula(tw(9, "sobrevivente"), 26)])],
     z=1.55, cx=550, cy=1180, ate=lin(10), textos=[("t1", "\"EU SOBREVIVI\"", 0.5, 0.78, t, 78, AM)])

# ---------------------------------------------------------------- L10 põe os botes e deixa o navio quase intacto
t = tw(10, "navio") - 0.1
n2 = [mover(lin(10) + 0.1 + k * 0.28, 660 + 24 * k, 806 + (30 if k % 2 else -6), 0.28) for k in range(7)]
cena(lin(10), "nv_mesa", "Pôs os botes no lugar: na ilustração, a mão desenha o bote pendurado", MESA,
     [papel(1.0, [muda(lin(10) + 0.1, "bote", 1.0, 1.6, curva="linear")], bote=0.0), O("mao", "nv_mao", 657, 806, 1.0, permite_sobre_rosto=True, acoes=n2)],
     z=1.5, cx=640, cy=880, ate=t, push=0.07, textos=[("t1", "OS BOTES NO LUGAR", 0.5, 0.80, lin(10), 68, AM)])
cena(t, "nv_conves", "o navio quase intacto: corte seco para o convés real, mesmos turcos sem bote e vela rasgada", CONV,
     [H(DEVEAU, "deveau", 640, 1400, 1.0, expressao="triste", olhar="esq")], z=1.4, cx=430, cy=900, ate=lin(11),
     textos=[("t1", "NA VERDADE...", 0.5, 0.14, t, 80, BR)])

# ---------------------------------------------------------------- L11 muita gente leu
t = tw(11, "como") - 0.05


def rev():
    return [O("tab", "nv_tabua", 480, 1720, 1.0, h=330, w=720), O("rev", "nv_revistas", 480, 1360, 1.0, img=IMG_OURO)]


cena(lin(11), "nv_escritorio", "Muita gente leu: pilha de revistas impressas, a de cima aberta na ilustração do navio dourado", ESC,
     rev() + [pipo(840, 1800, 0.5, [pula(lin(11) + 0.4, 20)], olhar="esq", forma="pipoca")],
     z=1.15, cx=540, cy=1090, ate=t, janela="rua")
cena(t, "nv_escritorio", "como se fosse verdade: pela janela, o jornaleiro de costas segurando a mesma revista", ESC, [],
     z=2.3, cx=820, cy=720, ate=lin(12), push=0.09, janela="rua")


# ---------------------------------------------------------------- L12 Conan Doyle
def sala_doyle(expr_acoes, pip_ac=None):
    return [O("chap", "nv_chapeu", 215, 1490, 1.08, camada="meio"), escritor(600, 1520, 1.22, "neutro", False, expr_acoes, olhar="camera", mao_d=[57, 126]),
            O("tab", "nv_tabua", 640, 1640, 1.0, h=340, w=560), O("cach", "nv_cachimbo", 835, 1292, 1.0), O("folha", "nv_folha", 600, 1298, 1.05),
            O("pena", "nv_escreve", 672, 1262, 1.1, pode_sobrepor=True, respira=False),
            pipo(250, 1750, 0.46, pip_ac, forma="pipoca")]


t = tw(12, "Depois") - 0.1
cena(lin(12), "nv_escritorio", "O jovem era Arthur Conan Doyle: o escritor olha para a câmera com sorriso de canto", ESC,
     sala_doyle([expr(tw(12, "Arthur"), "charmoso"), pula(tw(12, "Doyle"), 8)], [pula(tw(12, "Doyle"), 24)]),
     z=1.12, cx=540, cy=1100, ate=t, push=0.09, estante=False, textos=[("t1", "ARTHUR CONAN DOYLE", 0.5, 0.13, tw(12, "Arthur"), 66, AM)])
cena(t, "nv_escritorio", "Depois criou o Sherlock Holmes: atrás dele o chapéu de caçador no cabide e o cachimbo na mesa; Pipo arregala os olhos", ESC,
     sala_doyle([expr(t, "charmoso")], [pula(tw(12, "Sherlock"), 40), pula(tw(12, "Holmes"), 24)]),
     cy=1100, ate=lin(13), push=0.06, estante=False, textos=[("t1", "O MESMO AUTOR", 0.5, 0.13, tw(12, "Sherlock"), 80, BR)],
     acoes=[dict(em=tw(12, "Sherlock"), faz="soco", forca=0.05)])

# ---------------------------------------------------------------- L13 hipótese
t = tw(13, "que") - 0.05


cena(lin(13), "nv_costado", "Uma hipótese: em tom azulado, visto de fora: adultos de costas descem pela escada presa na amurada para o bote no mar", CONV,
     [], ate=t, textos=[("t1", "HIPÓTESE", 0.5, 0.13, 0, 96, AM)])
cena(t, "nv_costado", "acharam que o navio ia afundar e correram pro bote: o bote no mar ao lado do casco", CONV,
     [], z=1.3, cx=540, cy=1085, ate=lin(14), push=0.08, textos=[("t1", "HIPÓTESE", 0.5, 0.15, 0, 96, AM)])

# ---------------------------------------------------------------- L14 o navio ficou
t = tw(14, "Das") - 0.08


def vazio(pip_ac=None):
    return [costas("c1", 400, 1400, 1.0), costas("c2", 730, 1385, 0.94, **CW), primeiro(),
            pipo(150, 1585, 0.42, pip_ac, forma="pipoca")]


cena(lin(14), "nv_conves", "O navio ficou: mesmo enquadramento do começo, agora real e frio; os dois de costas olhando o mar; Pipo no barril", CONV,
     vazio(), ate=t, push=0.07, textos=[("t1", "O NAVIO FICOU", 0.5, 0.13, lin(14), 78, BR)])
cena(t, "nv_conves", "das dez pessoas nunca se achou nada: aproxima nos dois de costas e no mar vazio", CONV, vazio(),
     z=1.18, cx=440, cy=930, ate=lin(15), push=0.07, textos=[("t1", "NUNCA ACHARAM", 0.5, 0.13, tw(14, "nunca"), 78, AM)])

# ---------------------------------------------------------------- L15 manda / você subiria
tv = tw(15, "Você") - 0.05
total = TM["total"]


def duas(pip_ac=None, apaga=False):
    return [O("f1", "nv_foto", 300, 740, 1.0, img=IMG_OURO, tam=0.37, giro=-0.07, pode_sobrepor=True, permite_sobre_rosto=True),
            O("f2", "nv_foto", 780, 780, 1.0, img=IMG_REAL, tam=0.37, giro=0.06, pode_sobrepor=True),
            O("lamp", "nv_lampiao", 950, 1900, 0.75, apoio=True, aceso=1.0, acoes=[muda(total - 0.55, "aceso", 0.0, 0.3)] if apaga else []),
            pipo(205, 1750, 0.5, pip_ac, forma="pipoca")]


cena(lin(15), "nv_mesa", "Manda pra quem jura que conhece: na mesa à noite, a ilustração dourada e o esboço do convés real lado a lado", MESA,
     duas([pula(tw(15, "jura"), 26), pula(tw(15, "história"), 20)]), ate=tv, push=0.07, noite=True,
     textos=[("t1", "MANDA PRA QUEM JURA", 0.5, 0.13, lin(15), 66, BR)])
cena(tv, "nv_mesa", "Você subiria nele?: as duas versões, o lampião apaga na última palavra", MESA,
     duas([pula(tw(15, "subiria"), 28)], True) + [O("esc", "nv_flash", 540, 960, 1.0, cor="#0B0F22", k=0.0, pode_sobrepor=True, permite_sobre_rosto=True,
                                                    respira=False, acoes=[muda(total - 0.45, "k", 0.45, 0.35)])],
     z=1.06, ate=total, push=0.05, noite=True, textos=[("t1", "SUBIRIA?", 0.5, 0.13, tv, 100, AM), ("t2", "SIM  /  NÃO", 0.5, 0.80, tw(15, "subiria"), 84, BR)])

# ---------------------------------------------------------------- som: trilha em 3 climas + efeitos (CC0 de assets/ e tons gerados)
SR = 48000
L = int(round((total + 0.6) * SR))


def le(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.int16).astype(float) / 32768


def grava(nome, x):
    p = f"{HEAVY}/nv_{nome}.wav"
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    return p


def trecho(arq, t0, t1, g, ini=0.0):
    x = le(os.path.join(REPO, "assets/musica", arq))[int(ini * SR):]
    n = int((t1 - t0) * SR)
    x = np.tile(x, int(np.ceil(n / len(x))))[:n]
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.14 * g
    f = int(0.4 * SR)
    x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    i = int(t0 * SR)
    mus[i:i + n] += x[:max(0, L - i)]


mus = np.zeros(L)
trecho("cc0-mystery/mystery%20exploration.mp3", 0.0, lin(8), 1.0)                                    # tensão
trecho("adventure-intro-title-cinematic-epic/Adventure%20Theme%20Intro.wav", te, lin(13), 0.85)       # virada
trecho("a-mystery-travel/mystery_travel.mp3", lin(13) - 0.1, total + 0.6, 1.0)                        # final
MUS = grava("trilha", np.clip(mus, -0.95, 0.95))
rng = np.random.default_rng(4)


def tgrid(d):
    return np.arange(int(d * SR)) / SR


def banda(x, a, b):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < a) | (f > b)] = 0
    y = np.fft.irfft(X, len(x))
    return y / (np.abs(y).max() + 1e-9)


def vento(d):
    t_ = tgrid(d)
    return grava("vento", 0.7 * banda(rng.standard_normal(len(t_)), 220, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.5 * t_)) * np.minimum(1, np.minimum(t_ / 0.4, (d - t_) / 0.4)))


def risco(d=0.9):
    t_ = tgrid(d)
    return grava("pena", 0.7 * banda(rng.standard_normal(len(t_)), 2200, 6500) * np.maximum(0, np.sin(2 * np.pi * 6.5 * t_)) ** 2)


def pulso():
    t_ = tgrid(0.9)
    x = np.zeros(len(t_))
    for off, g in ((0.0, 1.0), (0.28, 0.6)):
        u = np.maximum(0, t_ - off)
        x += g * (t_ >= off) * (np.sin(2 * np.pi * 90 * u) + 0.7 * np.sin(2 * np.pi * 180 * u) + 0.4 * np.sin(2 * np.pi * 360 * u)) * np.exp(-u * 13)
    return grava("pulso", 0.55 * x)


def gota():
    t_ = tgrid(0.25)
    return grava("gota", 0.8 * np.sin(2 * np.pi * (700 * t_ + 1700 * t_ ** 2)) * np.exp(-t_ * 18) * np.minimum(1, t_ / 0.004))


def zum():
    t_ = tgrid(0.35)
    return grava("zum", 0.5 * (np.sign(np.sin(2 * np.pi * 120 * t_)) * 0.3 + np.sin(2 * np.pi * 480 * t_) * 0.4) * (rng.random(len(t_)) > 0.15) * np.minimum(1, np.minimum(t_ / 0.01, (0.35 - t_) / 0.05)))


def tom(nome, freqs, d, dec):
    t_ = tgrid(d)
    x = sum(np.sin(2 * np.pi * f * t_) for f in freqs)
    return grava(nome, 0.7 * x / len(freqs) * np.exp(-t_ * dec) * np.minimum(1, t_ / 0.01))


VENTO, PENA, PULSO, GOTA, ZUM = vento(2.4), risco(), pulso(), gota(), zum()
REVELA = tom("revela", (294, 370, 440, 587), 1.8, 2.2)
FINAL = tom("final", (147, 220, 294, 349), 1.4, 2.5)
S = "assets/sfx/100-cc0-sfx-2/sfx100v2_"
WH = "assets/sfx/air-whoosh/whoosh_1passada.ogg"
POP = "assets/sfx/pop-sounds/pop%d.ogg"
sfx = [
    [S + "wood_01.ogg", 0.0, 0.45], [PULSO, 0.0, 0.6], [VENTO, 0.0, 0.16], [S + "wood_01.ogg", 1.7, 0.16], [PULSO, tw(0, "ninguém") - 0.1, 0.3],
    [POP % 1, tw(1, "mesa") - 0.1, 0.25]] + [[S + "switch_01.ogg", round(lin(1) + 0.15 + 0.62 * k, 2), 0.16] for k in range(6)] + [
    [POP % 4, tw(1, "botes") - 0.1, 0.25], [VENTO, lin(2), 0.2], [PULSO, lin(2) - 0.15, 0.35],
    [ZUM, a - 0.02, 0.35], [ZUM, b - 0.02, 0.35],
    [S + "loop_water_01.ogg", lin(4), 0.22], [S + "loop_water_02.ogg", lin(5), 0.07], [WH, t_v, 0.3], [VENTO, t_v, 0.2], [S + "wood_hit_01.ogg", t_e, 0.3],
    [S + "wood_hit_02.ogg", tw(5, "carga"), 0.35], [S + "wood_hit_02.ogg", tw(5, "carga") + 0.35, 0.3], [POP % 2, lin(5), 0.25],
    [S + "wood_hit_03.ogg", lin(6) - 0.1, 0.22], [S + "wood_hit_01.ogg", tw(6, "bote") + 0.5, 0.3],
    [GOTA, lin(7) - 0.05, 0.35], [GOTA, lin(7) + 0.85, 0.25], [GOTA, lin(7) + 1.75, 0.25], [PULSO, lin(8) - 0.35, 0.55],
    [WH, z0 - 0.05, 0.6], ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", te, 0.3], [PENA, z0 + 0.9, 0.2],
    [PENA, lin(9) + 0.4, 0.14], [PENA, tw(9, "fingindo"), 0.14], [S + "loop_water_02.ogg", lin(9), 0.05],
    [PENA, lin(10), 0.2], [S + "wood_hit_03.ogg", tw(10, "navio") - 0.1, 0.4],
    [WH, lin(11) - 0.1, 0.22], [POP % 7, tw(11, "como") - 0.05, 0.25],
    [REVELA, tw(12, "Arthur") - 0.05, 0.22], [REVELA, tw(12, "Sherlock"), 0.22], [POP % 1, tw(12, "Depois") - 0.1, 0.25],
    [S + "loop_water_01.ogg", lin(13), 0.1], [VENTO, lin(14), 0.2], [PULSO, tw(14, "Das") - 0.15, 0.3],
    [POP % 2, lin(15), 0.25], [POP % 4, tv, 0.3], [FINAL, tw(15, "nele"), 0.4],
]
CFG = dict(paleta="noite", musica=MUS, musica_ganho=1.5, whoosh_nos_cortes=False, sombra_contato=True, cauda=0.35,
           silencios=[[round(a - 0.05, 2), round(b + 0.4, 2)], [round(lin(8) - 0.1, 2), round(te - 0.05, 2)]],
           sfx=[[s[0], round(s[1], 3), s[2]] for s in sfx], cenas=CENAS)
json.dump(CFG, open(f"{WORK}/cenas.json", "w"), ensure_ascii=False, indent=1)
print("cenas:", len(CENAS), "dur:", total)
ems = [c["em"] for c in CENAS] + [total]
print("planos > 3s:", [(round(x, 2), round(y - x, 2)) for x, y in zip(ems, ems[1:]) if y - x > 3])

sys.path.insert(0, os.path.join(REPO, "kit2d"))
from moldes.C import erros_rosto_pixel
for e in erros_rosto_pixel(CENAS, TM, "noite", True):
    print("ROSTO:", e)
