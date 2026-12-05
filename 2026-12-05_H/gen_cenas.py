"""cenas.json do H 05/12 ("Qual o seu nome?"). MOLDE H; cenários e objetos em kit2d/pulseiras_h.py. Uso: python3 gen_cenas.py [WORK]."""
import json, os, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = sys.argv[1] if len(sys.argv) > 1 else HERE
REPO = os.environ.get("PIPO_REPO") or (os.path.dirname(os.path.dirname(HERE)) if os.path.isdir(os.path.join(os.path.dirname(os.path.dirname(HERE)), "kit2d")) else "/home/claude/pipo-canal")
sys.path.insert(0, os.path.join(REPO, "kit2d"))
import render2d
from moldes import H as MH
from moldes.C import erros_rosto_pixel

TM = json.load(open(f"{WORK}/timing.json"))
HEAVY = "/tmp/claude-0/heavy"
os.makedirs(HEAVY, exist_ok=True)

LUGS = {
    "ponte": dict(cenario="ph_ponte", luz="dia", paleta="uva", chao=1300, descricao="passarela de estação de cidade brasileira ao entardecer (trilhos e trem metropolitano, morro com casinhas, prédios, postes; guarda-corpo em 1º plano)", sup={"piso": 0}),
    "quarto": dict(cenario="ph_quarto", luz="noite", paleta="noite", chao=1400, descricao="quarto dele (janela com a cidade, cabeceira, criado-mudo, cama com coberta em 1º plano)", sup={"piso": 0, "criado": 1085}),
    "mesa": dict(cenario="ph_mesa", luz="dia", paleta="mostarda", chao=1000, descricao="mesa dele vista de cima (caderno, caneca, caneta)", sup={"piso": 0}),
}
for k, v in LUGS.items():
    MH.LUG[k] = v
    MH.PH.CHAO[k] = v["chao"]
    MH._C.LUGARES["pred_" + k] = dict(cenario=v["cenario"], luz=v["luz"], paleta=v["paleta"], extras={}, chao_y=v["chao"], descricao=v["descricao"], superficies=v["sup"])


def lin(i):
    return round(TM["lines"][i]["start"], 2)


def tw(i, palavra):
    for w, s, d in TM["lines"][i]["words"]:
        if w.strip(".,:;!?").lower() == palavra.lower():
            return round(s, 2)
    raise SystemExit(f"palavra {palavra} (linha {i}) não achada")


total = TM["total"]
m = MH.MoldeH(TM)
AM, BR, AZ, RS = "#FFD23F", "#FFF8EC", "#7FD4FF", "#FF8CC6"
CZ, CR = "#2FB8FF", "#FF4FA8"
ELE = dict(idade="adulto", corpo="medio", pele="media", cabelo="curto", cabelo_cor="#2B1D16", roupa="#F4EBDC", jaqueta="#E9A23B", manga="longa", calca="#2B3A55", sapato="#F4EBDC", assento=False, sem_riscos=True)
ELA = dict(idade="adulto", corpo="medio", pele="#A9683F", cabelo="cacheado", cabelo_cor="#3A2014", roupa="#F4EBDC", jaqueta="#2A9D8F", manga="longa", calca="#4A5A8A", sapato="#C8452F", assento=False, sem_riscos=True)
MAE = dict(idade="adulto", corpo="medio", pele="media", cabelo="coque", cabelo_cor="#5A3A22", roupa="#7A5BC0", manga="longa", calca="#33384A", assento=False, sem_riscos=True)


def E(id, tipo, wx, wy, s=1.0, camada="topo", acoes=None, **kw):
    """Efeito/objeto solto (fora da checagem de apoio do molde): coordenadas de MUNDO."""
    return dict(id=id, tipo=tipo, x=round(wx / 1080, 4), y=round(wy / 1920, 4), escala=s, camada=camada, acoes=acoes or [],
                respira=False, sombra=False, pode_sobrepor=True, permite_sobre_rosto=True, **kw)


def muda(em, prop, para, dur=0.4, **kw):
    return dict(em=round(em, 3), faz="muda", prop=prop, para=para, dur=round(dur, 3), **kw)


def mover(em, wx, wy, dur, curva="suave"):
    return dict(em=round(em, 3), faz="move", para=[round(wx / 1080, 4), round(wy / 1920, 4)], dur=round(dur, 3), curva=curva)


def expr(em, e):
    return dict(em=round(em, 3), faz="expressao", para=e)


def olha(em, d):
    return dict(em=round(em, 3), faz="olha", para=d)


def pula(em, a=14):
    return dict(em=round(em, 3), faz="pula", altura=a)


def entra(em, jeito="pop", dur=None):
    d = dict(em=round(em, 3), faz="entra", jeito=jeito)
    if dur:
        d["dur"] = dur
    return d


def cena(em, fim, lugar, z, wx, wy, liga, els=(), textos=(), fundo=(), push=0.06, exc=None, acoes=None, **kw):
    """textos = (id, texto, sy, em, tam, cor)."""
    c = m.camw(z, wx, wy)
    ac = list(acoes or [])
    if push:
        ac.append(dict(em=round(em, 3), faz="zoom", para=round(z * (1 + push), 4), dur=round(fim - em, 3), curva="linear"))
    pers = [e(c) if callable(e) else e for e in els]
    tx = [m.T(c, i, s, 0.5, sy, round(max(em, t), 2), tam=tam, cor=cor, som=None) for i, s, sy, t, tam, cor in textos]
    m.cena(round(em, 3), lugar, c, liga, list(fundo), pers, [], tx, excecao=exc, acoes=ac, deriva=0.0, **kw)


def ele(wx, s=1.2, lugar="ponte", dy=60, expressao="neutro", acoes=None, mao_e=(-150, -50), **kw):
    d = dict(ELE, expressao=expressao, pulseira=CZ, pulseira_lado=-1)
    if mao_e:
        d.update(mao_e=list(mao_e))
    d.update(kw)
    return lambda c: m.pessoa(c, "ele", wx, lugar, s, dy, acoes, **d)


def ela(wx, s=1.2, lugar="ponte", dy=60, expressao="triste", acoes=None, mao_d=(150, -50), id="ela", **kw):
    d = dict(ELA, expressao=expressao, pulseira=CR, pulseira_lado=1)
    if mao_d:
        d.update(mao_d=list(mao_d))
    d.update(kw)
    return lambda c: m.pessoa(c, id, wx, lugar, s, dy, acoes, **d)


def visao(wx, wy, R=270, s=0.7, expressao="feliz", acoes=None, cor=CR, quem=ELA, olhar="camera", **kw):
    """Ela dentro do halo rosa (visão): halo + figura pequena, flutuando de propósito."""
    d = dict(quem, id="vis", tipo="humano", x=round(wx / 1080, 4), y=round((wy + 20) / 1920, 4), escala=s, camada="topo", expressao=expressao, olhar=olhar,
             acoes=acoes or [], flutua="visão dentro do halo", sombra=False, pode_sobrepor=True, permite_sobre_rosto=True)
    if quem is ELA:
        d.update(pulseira=CR, pulseira_lado=1, mao_d=[120, -40])
    d.update(kw)
    return [E("halo", "ph_halo", wx, wy, 1.0, cor=cor, raio=R), d]


def bolha(id, tipo, wx, wy, em, cor, R=135, s=1.0, **kw):
    return [E(id + "h", "ph_halo", wx, wy, 1.0, acoes=[entra(em)], cor=cor, raio=R), E(id, tipo, wx, wy, s, acoes=[entra(em)], **kw)]


def pipo(wx, wy, s, lugar="ponte", acoes=None, olhar="dir", **kw):
    return lambda c: m.pipo_em(c, wx, wy, s, acoes=acoes, olhar=olhar, **kw)


def braco(id, wx, wy, lado, cor, ang=0.22, s=1.0, acoes=None, k=1.0, **kw):
    manga, pele = ("#E9A23B", "#D99A6C") if cor == CZ else ("#2A9D8F", "#A9683F")
    return E(id, "ph_braco", wx, wy, s, acoes=acoes, lado=lado, cor=cor, ang=ang, manga_cor=manga, pele_cor=pele, k=k, **kw)


Z0, X0, Y0 = 1.15, 540, 960


def quadro0(**kw):
    return ele(540, expressao="surpreso", olhar="camera", **kw)


FAR = lambda wy=1130, s=0.55, **kw: E("mult", "ph_multidao", 540, wy, s, camada="meio", **kw)

# L0 quadro 0
cena(0.0, lin(1), "ponte", Z0, X0, Y0, "'Qual o seu nome?': ele assustado na ponte, pulseira azul acesa no pulso",
     [quadro0(acoes=[olha(0.75, "dir"), pula(tw(0, "nome"), 10)])], [("t0", "QUEM É ELA?", 0.13, 0.0, 92, AM)], push=0.05)
for el_ in m.cenas[0]["elementos"]:
    if el_["id"] == "t0":
        el_["acoes"] = []                      # o texto já está no quadro 0
# L1 ela na frente dele
t = tw(1, "nome") - 0.05
cena(lin(1), t, "ponte", 1.12, 540, 960, "Ele não lembrava o nome dela: a moça diante dele, pulseira rosa, chorando",
     [ele(300, expressao="nervoso", olhar="dir"), ela(790, olhar="esq"), E("lag", "ph_lagrima", 790, 690, 1.0, abre=42)])
cena(t, lin(2), "ponte", 1.7, 760, 790, "o nome dela: close no rosto dela com lágrima",
     [ela(790, olhar="esq"), E("lag", "ph_lagrima", 790, 690, 1.0, abre=42)], [("t1", "O NOME DELA?", 0.14, t, 82, RS)], push=0.08)
# L2 os dois pulsos
cena(lin(2), lin(3), "ponte", 1.0, 540, 960, "Só sabia que ela tinha a outra pulseira: os dois pulsos, azul e rosa",
     [braco("ba", 290, 640, -1, CZ, 0.16, 1.0, [mover(lin(2), 360, 640, 1.4)]),
      braco("br", 790, 940, 1, CR, 0.16, 1.0, [entra(tw(2, "outra") - 0.25, "esquerda" if False else "pop"), mover(tw(2, "outra"), 720, 930, 1.0)])],
     [("t1", "A OUTRA PULSEIRA", 0.13, tw(2, "outra"), 72, BR)], exc="close dos pulsos")
# L3 21:00
t = tw(3, "toda") - 0.1
cena(lin(3), t, "quarto", 1.12, 600, 920, "A dele era azul: ele na cama olhando a pulseira azul, despertador no criado",
     [ele(460, lugar="quarto", expressao="neutro", olhar="esq", mao_e=(-130, -90), pk=0.35, acoes=[muda(tw(3, "azul") - 0.1, "pk", 1.3, 0.3)]),
      lambda c: m.O(c, "rel", "ph_relogio", 905, 1085, 0.75, sobre="criado", hora="20:59")])
cena(t, lin(4), "quarto", 1.2, 640, 920, "acendia toda noite às nove em ponto: 21:00, a luz azul pulsa no rosto",
     [ele(460, lugar="quarto", expressao="surpreso", olhar="esq", mao_e=(-110, -120), pk=1.4),
      E("clar", "ph_halo", 340, 800, 0.01),
      lambda c: m.O(c, "rel", "ph_relogio", 905, 1085, 0.95, sobre="criado", hora="21:00", acoes=[pula(tw(3, "nove"), 26), pula(tw(3, "ponto"), 18)])],
     [("t1", "21:00", 0.13, tw(3, "nove"), 118, AZ)])
# L4 do outro lado
cena(lin(4), lin(5), "quarto", 1.0, 540, 960, "Por um minuto ele ouvia uma garota do outro lado: ele no quarto azul, ela num halo rosa",
     [ele(290, 1.15, "quarto", expressao="surpreso", olhar="dir", mao_e=(-90, -140), acoes=[expr(tw(4, "garota"), "feliz")])] +
     visao(790, 580, 255, 0.72, "feliz", olhar="esq", acoes=[expr(tw(4, "outro"), "gargalhada")]),
     [("t1", "1 MINUTO", 0.12, tw(4, "minuto"), 90, BR)], push=0.07)
# L5 o que ela contava
els = visao(540, 760, 300, 0.82, "feliz", acoes=[expr(tw(5, "prova"), "surpreso"), expr(tw(5, "chuva"), "neutro")])
els += bolha("dog", "ph_caozinho", 215, 420, tw(5, "cachorro"), "#F5A623", 150, 1.05)
els += bolha("prova", "ph_prova", 865, 420, tw(5, "prova"), "#7A5BC0", 150, 1.05)
els += bolha("chuva", "ph_nuvem", 860, 1010, tw(5, "chuva"), "#2F7DD8", 140, 1.0)
cena(lin(5), lin(6), "quarto", 1.0, 540, 960, "Ela falava do cachorro, da prova, da chuva: os três desenhados ao redor dela", els, push=0.05, exc="visão dela (halo)", noite=True)
# L6 o que ele contava
els = [ele(540, 1.18, "quarto", expressao="feliz", olhar="camera", mao_e=(-140, -30), acoes=[olha(tw(6, "ônibus"), "esq"), expr(tw(6, "medo"), "nervoso")])]
els += bolha("bus", "ph_onibus", 210, 470, tw(6, "ônibus"), "#2F7DD8", 165, 1.05)
els += [dict(x, acoes=[entra(tw(6, "mãe"))]) for x in visao(880, 470, 160, 0.46, "feliz", cor="#F5A623", quem=MAE)]
els += bolha("lamp", "ph_abajur", 880, 950, tw(6, "medo"), "#7A5BC0", 125, 1.0)
cena(lin(6), lin(7), "quarto", 1.0, 540, 960, "Ele falava do ônibus lotado, da mãe, do medo de escuro: ônibus, mãe e abajur", els, push=0.05)
# L7 um mês
cena(lin(7), lin(8), "quarto", 1.15, 560, 900, "Em um mês ele já não dormia sem aquele minuto: abraçado ao pulso, o calendário passando",
     [ele(430, lugar="quarto", expressao="apaixonado", mao_e=(25, -55), mao_d=[-35, -35], acoes=[expr(tw(7, "dormia"), "cansado")]),
      lambda c: m.O(c, "rel", "ph_relogio", 905, 1085, 0.8, sobre="criado", hora="21:00"),
      E("cal", "calendario", 810, 560, 0.52, titulo="1 MÊS", comidos=0, acoes=[muda(lin(7) + 0.1, "comidos", 30, 2.2, curva="linear")])], push=0.08)
# L8 manhã
t = tw(8, "nome") - 0.15
coca = dict(mao_d=[80, -300], vai_d=[16, 6, 3.0], mao_e=(-120, 40))
cena(lin(8), t, "quarto", 1.12, 540, 920, "Mas de manhã: o quarto claro, ele coçando a cabeça",
     [ele(440, lugar="quarto", expressao="neutro", olhar="dir", pk=0.15, **coca)], [("t1", "DE MANHÃ...", 0.13, lin(8), 82, BR)], dia=True)
cena(t, lin(9), "quarto", 1.12, 600, 880, "o nome dela sumia da cabeça: o rabisco rosa do nome se desfaz em partículas",
     [ele(430, lugar="quarto", expressao="nervoso", olhar="cima", pk=0.15, **coca),
      E("nome", "ph_nome", 790, 520, 0.95, acoes=[muda(tw(8, "sumia") - 0.1, "some", 1.0, 1.35, curva="linear")])], dia=True)
# L9 caderno
t = tw(9, "e") - 0.1
cena(lin(9), t, "mesa", 1.0, 540, 960, "Ele escrevia no caderno: a mão escrevendo a página",
     [E("cad", "ph_caderno", 520, 760, 1.25, escrito=0.05, acoes=[muda(lin(9), "escrito", 1.0, t - lin(9), curva="linear")]),
      E("can", "ph_caneta", 480, 560, 1.0, acoes=[mover(lin(9), 620, 900, t - lin(9), "linear")])], exc="close do caderno")
cena(t, lin(10), "mesa", 1.18, 540, 800, "e a tinta apagava: os traços evaporando da página (sem nome legível)",
     [E("cad", "ph_caderno", 540, 780, 1.25, acoes=[muda(tw(9, "tinta") - 0.1, "some", 1.0, lin(10) - tw(9, "tinta"), curva="linear")])],
     [("t1", "APAGOU", 0.13, tw(9, "apagava"), 96, BR)], exc="close do caderno", push=0.08)
# L10 marcaram
t = tw(10, "pra") - 0.1
cena(lin(10), t, "ponte", 1.05, 540, 940, "marcaram sexta na ponte da estação: placa com o desenho da ponte e SEXTA",
     [FAR(), E("placa", "ph_placa", 540, 560, 1.0, camada="meio", pe=610, acoes=[entra(tw(10, "sexta") - 0.15)]), ele(540, 0.9, dy=150, expressao="feliz", olhar="cima", mao_e=(-140, -150))],
     push=0.07, noite=True)
cena(t, lin(11), "ponte", 1.0, 540, 960, "pra juntar as pulseiras: azul e rosa brilhando, uma indo na direção da outra",
     [braco("ba", 170, 560, -1, CZ, -0.22, 0.95, [mover(t, 285, 640, lin(11) - t)]),
      braco("br", 910, 1020, 1, CR, -0.22, 0.95, [mover(t, 795, 940, lin(11) - t)])],
     [("t1", "SEXTA", 0.16, t, 110, AM)], exc="close dos pulsos", noite=True)
# L11 o aviso
cena(lin(11), lin(12), "quarto", 1.0, 540, 960, "Ela avisou: se a gente se tocar pode dar errado: ela preocupada no halo rosa",
     visao(540, 640, 380, 1.12, "nervoso", acoes=[expr(tw(11, "errado") - 0.2, "triste")]),
     [("t1", "SE TOCAR...", 0.17, tw(11, "se"), 66, RS)], push=0.12, exc="visão dela (halo)", noite=True)
# L12 ele ri
cena(lin(12), lin(13), "quarto", 1.45, 470, 840, "Ele riu: eu nunca ia esquecer você: ele sorrindo confiante, pulseira azul",
     [ele(460, lugar="quarto", expressao="gargalhada", mao_e=(-110, -80), acoes=[expr(tw(12, "eu") - 0.05, "charmoso")])],
     [("t1", "NUNCA", 0.17, tw(12, "nunca"), 100, AZ)], push=0.1)
# L13 multidão
t = tw(13, "no") - 0.1
cena(lin(13), t, "ponte", 1.0, 540, 960, "Na sexta ele viu um brilho rosa: o ponto rosa no meio da gente",
     [FAR(1120, 0.55, n=9), E("mult2", "ph_multidao", 760, 1230, 0.75, camada="meio", n=4, sem=9),
      E("pt", "ph_brilho_rosa", 760, 940, 0.55, acoes=[entra(tw(13, "brilho") - 0.1), muda(tw(13, "brilho"), "escala", 0.9, 1.0)]),
      ele(250, 1.15, expressao="surpreso", olhar="dir", mao_e=(-130, 20))],
     [("t1", "SEXTA-FEIRA", 0.12, lin(13), 80, BR)])
cena(t, lin(14), "ponte", 1.15, 560, 920, "no meio da multidão: ela vem vindo, a pulseira rosa acesa",
     [FAR(1130, 0.6, n=9), E("mult2", "ph_multidao", 540, 1240, 0.8, camada="meio", n=6, sem=9),
      ele(300, 1.15, expressao="feliz", olhar="dir", mao_e=(-130, 20)),
      ela(790, 0.85, dy=20, expressao="surpreso", olhar="esq", mao_d=(-30, -90), acoes=[dict(em=round(t, 2), faz="escala", para=round(1.1 / 1.15 * 1.15 / 1.15, 3), dur=0.01)] if False else [expr(tw(13, "multidão") + 0.2, "feliz")])], push=0.12)
# L14 braços sobem
t = tw(14, "o") - 0.15
cena(lin(14), t, "ponte", 1.15, 540, 930, "Os dois levantaram: frente a frente, os braços subindo",
     [ele(350, expressao="nervoso", olhar="dir", mao_e=[-120, 90], acoes=[muda(tw(14, "levantaram") - 0.1, "mao_e", [92, -68], 0.5)]),
      ela(730, expressao="nervoso", olhar="esq", mao_d=[120, 90], acoes=[muda(tw(14, "levantaram") - 0.1, "mao_d", [-92, -68], 0.5)])])
cena(t, lin(15), "ponte", 1.0, 540, 960, "o braço tremendo: as duas pulseiras a um palmo, faíscas azuis e rosas",
     [braco("ba", 250, 900, -1, CZ, 0.55, 0.9, [mover(t, 330, 850, lin(15) - t)], treme_k=1.0),
      braco("br", 830, 900, 1, CR, 0.55, 0.9, [mover(t, 750, 850, lin(15) - t)], treme_k=1.0),
      E("fa", "ph_faiscas", 540, 860, 1.0, k=0.3, acoes=[muda(t, "k", 1.0, lin(15) - t)])], exc="close dos pulsos", noite=True)
# L15 CLÍMAX
TOQUE = round(tw(15, "tocaram") + 0.38, 2)
LUZ = tw(15, "luz")
ENCOSTA = round(TOQUE - 0.47, 2)
# pulsos cruzados em X: o cruzamento fica logo acima das pulseiras, que se tocam pelas pontas de baixo; pulseiras por cima dos dois braços
BA, BR_ = (476, 844), (604, 844)
WA, WB = (BA[0] + 37.6, BA[1] - 25.8), (BR_[0] - 37.6, BR_[1] - 25.8)


def chega(x0, y0, fim):
    return [mover(lin(15), x0, y0, 0.05), mover(lin(15) + 0.05, fim[0], fim[1], ENCOSTA - lin(15) - 0.05)]


para = [muda(ENCOSTA, "treme_k", 0.0, 0.05)]
ba = braco("ba", WA[0] - 90, WA[1] + 40, -1, CZ, 0.6, 0.95, chega(WA[0] - 90, WA[1] + 40, WA) + para, treme_k=0.6, sem_aro=True)
br = braco("br", WB[0] + 90, WB[1] + 40, 1, CR, 0.6, 0.95, chega(WB[0] + 90, WB[1] + 40, WB) + para, treme_k=0.6, sem_aro=True)
aa = E("aa", "ph_aro", BA[0] - 90, BA[1] + 40, 1.0, acoes=chega(BA[0] - 90, BA[1] + 40, BA), cor=CZ, ang=-0.6)
ar = E("ar", "ph_aro", BR_[0] + 90, BR_[1] + 40, 1.0, acoes=chega(BR_[0] + 90, BR_[1] + 40, BR_), cor=CR, ang=0.6)
cena(lin(15), TOQUE, "ponte", 1.15, 540, 880, "As pulseiras se tocaram: pulsos cruzados, a azul e a rosa encostadas, as duas inteiras",
     [ba, br, aa, ar, E("fa", "ph_faiscas", 540, 905, 0.45, k=0.0, acoes=[muda(ENCOSTA, "k", 0.8, 0.15)])], push=0.1, exc="close do toque", noite=True)
ba2 = braco("ba", WA[0], WA[1], -1, CZ, 0.6, 0.95, sem_aro=True)
br2 = braco("br", WB[0], WB[1], 1, CR, 0.6, 0.95, sem_aro=True)
cena(TOQUE, lin(16), "ponte", 1.3, 540, 860, "e tudo virou luz: anel de luz, azul e rosa se misturando em roxo e dourado, flash",
     [ba2, br2, E("aa", "ph_aro", BA[0], BA[1], 1.0, cor=CZ, ang=-0.6, k=1.0), E("ar", "ph_aro", BR_[0], BR_[1], 1.0, cor=CR, ang=0.6, k=1.0),
      E("cl", "ph_clarao", 540, 880, 1.0, boom=0.02, flash=0.85,
        acoes=[muda(TOQUE, "flash", 0.0, 0.28), muda(TOQUE, "boom", 1.0, lin(16) - TOQUE - 0.1, curva="linear"), muda(lin(16) - 0.42, "flash", 1.0, 0.4)])],
     push=0.0, exc="clímax", noite=True, acoes=[dict(em=TOQUE, faz="soco", forca=0.1), dict(em=TOQUE, faz="zoom", para=1.0, dur=round(lin(16) - TOQUE, 3), curva="suave")])
# L16 abriu os olhos
t = tw(16, "chorando") - 0.12
cena(lin(16), t, "ponte", Z0, X0, Y0, "Quando abriu os olhos, tinha uma moça: mesma composição do começo, agora com ela na frente",
     [ele(350, expressao="surpreso", olhar="camera", acoes=[olha(tw(16, "moça") - 0.2, "dir")]), ela(800, olhar="esq", acoes=[entra(tw(16, "moça") - 0.15, "aparece", 0.35)]),
      E("veu", "ph_veu", 540, 960, 1.0, k=1.0, acoes=[muda(lin(16), "k", 0.0, 0.8)])], push=0.04)
cena(t, lin(17), "ponte", 1.75, 760, 790, "chorando na frente dele: close no choro dela",
     [ela(790, expressao="chorando"), E("lag", "ph_lagrima", 790, 695, 1.0, abre=48)], push=0.08)
# L17 o caderno (VIRADA)
t = tw(17, "não") - 0.1
cena(lin(17), t, "mesa", 1.0, 540, 960, "No caderno, uma frase escrita quarenta vezes: as páginas se enchendo",
     [E("cad", "ph_caderno40", 540, 770, 1.0, n=3, acoes=[muda(lin(17), "n", 40, t - lin(17) - 0.15, curva="linear")])],
     [("t1", "40 VEZES", 0.13, tw(17, "quarenta"), 104, AM)], push=0.07, exc="close do caderno", noite=True)
estouro = tw(17, "nela") + 0.1
cena(t, lin(18), "mesa", 1.78, 322, 645, "não encosta nela: a câmera chega na frase repetida; Pipo estoura",
     [E("cad", "ph_caderno40", 540, 770, 1.0, n=40),
      pipo(472, 1090, 0.36, "mesa", [dict(em=estouro, faz="estoura", som="estouro", volume=0.55), pula(estouro + 0.3, 30)], olhar="cima", boca="o")],
     [("t1", "NÃO ENCOSTA NELA", 0.16, t, 76, "#FF6B6B")], push=0.06, exc="close do caderno", acoes=[dict(em=estouro, faz="flash", dur=0.15)])
# L18 acende de novo -> loop
VOLTA = round(tw(18, "ele") - 0.1, 2)
PERG = round(total - 1.5, 2)
cena(lin(18), VOLTA, "ponte", 1.5, 480, 850, "A pulseira dele acendeu de novo: ele olha o pulso apagado, que acende",
     [ele(540, expressao="triste", olhar="esq", pk=0.05, mao_e=(-130, -60), acoes=[muda(tw(18, "acendeu") - 0.1, "pk", 1.5, 0.3), expr(tw(18, "acendeu"), "surpreso")])],
     push=0.08)
cena(VOLTA, total + 0.08, "ponte", Z0 * 1.05, X0, Y0, "e ele perguntou: volta ao enquadramento do começo (loop)",
     [quadro0()], [("t2", "VOCÊ ENCOSTARIA?", 0.13, PERG, 78, AM)], push=0.0,
     acoes=[dict(em=VOLTA, faz="zoom", para=Z0, dur=round(total - VOLTA, 3), curva="suave")])
# texto da pergunta já na cena anterior se ela começar antes do corte
if PERG < VOLTA:
    c_ant = m.cenas[-2]
    c = m.camw(1.5, 480, 850)
    c_ant["elementos"].append(m.texto(c, "t2", "VOCÊ ENCOSTARIA?", 0.5, 0.13, PERG, tam=78, cor=AM, som=None))
    m.meta[-1].update(cena=len(m.cenas) - 2, cam=(1.5, c.cx, c.cy))

# ---------------------------------------------------------------- som
SR = 48000
L = int(round((total + 0.6) * SR))


def le(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.int16).astype(float) / 32768


def grava(nome, x):
    p = f"{HEAVY}/ph_{nome}.wav"
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    return p


mus = np.zeros(L)


def trecho(arq, t0, t1, g):
    x = le(os.path.join(REPO, "assets/musica", arq))
    n = int((t1 - t0) * SR)
    x = np.tile(x, int(np.ceil(n / len(x))))[:n]
    x = x / (np.sqrt(np.mean(x ** 2)) + 1e-9) * 0.14 * g
    f = int(0.4 * SR)
    x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    i = int(t0 * SR)
    mus[i:i + n] += x[:max(0, L - i)]


trecho("a-mystery-travel/mystery_travel.mp3", 0.0, lin(13), 0.9)
trecho("cc0-mystery/mystery%20exploration.mp3", lin(13) - 0.1, TOQUE - 0.3, 1.1)
trecho("adventure-intro-title-cinematic-epic/Adventure%20Theme%20Intro.wav", TOQUE, lin(16) + 0.2, 1.0)
trecho("a-mystery-travel/mystery_travel.mp3", lin(16) + 0.1, total + 0.6, 0.9)
MUS = grava("trilha", np.clip(mus, -0.95, 0.95))


def tg(d):
    return np.arange(int(d * SR)) / SR


def sino(nome, freqs, d, dec, atraso=0.07):
    t_ = tg(d)
    x = np.zeros(len(t_))
    for i, f in enumerate(freqs):
        u = np.maximum(0, t_ - i * atraso)
        x += (t_ >= i * atraso) * (np.sin(2 * np.pi * f * u) + 0.3 * np.sin(2 * np.pi * f * 2.01 * u)) * np.exp(-u * dec) * np.minimum(1, u / 0.005)
    return grava(nome, 0.8 * x / (np.abs(x).max() + 1e-9))


def sobe(d=1.2):
    t_ = tg(d)
    return grava("sobe", 0.5 * np.sin(2 * np.pi * (180 * t_ + 330 * t_ ** 2)) * (t_ / d) ** 2 + 0.2 * np.sin(2 * np.pi * (720 * t_ + 600 * t_ ** 2)) * (t_ / d) ** 3)


def boom():
    t_ = tg(1.6)
    return grava("boom", 0.8 * np.sin(2 * np.pi * (70 * t_ - 14 * t_ ** 2)) * np.exp(-t_ * 2.6) * np.minimum(1, t_ / 0.005))


def bip():
    t_ = tg(0.5)
    return grava("bip", 0.4 * np.sin(2 * np.pi * 1760 * t_) * (((t_ % 0.18) < 0.08) & (t_ < 0.36)))


AZUL_S = sino("azul", (880, 1318, 1760), 1.2, 3.5)
ROSA_S = sino("rosa", (1108, 1480, 2217), 1.2, 3.5)
LUZ_S = sino("luz", (523, 659, 784, 1046, 1318, 1568, 2093), 2.2, 1.7, 0.05)
SOBE, BOOM, BIP = sobe(), boom(), bip()
S = "assets/sfx/100-cc0-sfx-2/sfx100v2_"
WH = "assets/sfx/air-whoosh/whoosh_1passada.ogg"
POP = "assets/sfx/pop-sounds/pop%d.ogg"
sfx = [[AZUL_S, 0.0, 0.45], [ROSA_S, tw(1, "dela") - 0.2, 0.25], [AZUL_S, lin(2), 0.3], [ROSA_S, tw(2, "outra"), 0.35], [AZUL_S, tw(3, "azul"), 0.3], [BIP, tw(3, "nove"), 0.3],
       [ROSA_S, lin(4) + 0.1, 0.25], [POP % 1, tw(5, "cachorro"), 0.3], [POP % 4, tw(5, "prova"), 0.3], ["assets/sfx/100-cc0-sfx-2/sfx100v2_loop_water_02.ogg", tw(5, "chuva"), 0.1],
       [POP % 2, tw(6, "ônibus"), 0.3], [POP % 7, tw(6, "mãe"), 0.3], [POP % 1, tw(6, "medo"), 0.3], [BIP, lin(7), 0.15], [WH, lin(8) - 0.1, 0.25],
       [ROSA_S, tw(8, "sumia"), 0.2], [S + "switch_01.ogg", lin(9) + 0.2, 0.2], [WH, tw(9, "apagava") - 0.1, 0.2], [POP % 4, tw(10, "sexta") - 0.1, 0.3],
       [AZUL_S, tw(10, "juntar"), 0.25], [ROSA_S, tw(10, "pulseiras"), 0.25], [ROSA_S, tw(13, "brilho") - 0.1, 0.35], [WH, tw(14, "levantaram") - 0.1, 0.25],
       [SOBE, TOQUE - 1.2, 0.35], [BOOM, TOQUE, 0.7], [LUZ_S, TOQUE, 0.55], [WH, TOQUE - 0.05, 0.5], [LUZ_S, LUZ + 0.1, 0.25],
       [S + "wood_hit_03.ogg", lin(17), 0.3], [BOOM, tw(17, "não") - 0.1, 0.35], [AZUL_S, tw(18, "acendeu") - 0.1, 0.5]]
cfg = m.monta(sfx=[[a, round(b, 3), c] for a, b, c in sfx], musica=MUS, silencios=[[round(TOQUE - 0.5, 2), round(TOQUE - 0.02, 2)], [round(lin(17) - 0.1, 2), round(lin(17) + 0.7, 2)]],
              cauda=0.08, musica_ganho=1.5)
m.salva(cfg, WORK)
print("cenas:", len(m.cenas), "dur:", total, "toque:", TOQUE)
ems = [c["em"] for c in m.cenas] + [total]
print("planos > 3s:", [(round(x, 2), round(y - x, 2)) for x, y in zip(ems, ems[1:]) if y - x > 3])
for e in m.valida(aviso=True):
    if "nada ocupa o terço" not in e:
        print("MOLDE:", e)
