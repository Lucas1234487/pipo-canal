"""Gera cenas.json do ep026 (M, retrospectiva musical / 30 anos e meio) com o MOLDE do pilar M (kit2d/moldes/M.py) no lugar novo `sala_sofa`:
UMA sala de apartamento à noite do começo ao fim, adulto SENTADO no sofá em plano médio, Pipo SEMPRE apoiada (braço do sofá) com sombra grande.
Posições do cenário em coordenadas de MUNDO (px de 1080x1920); objetos de sobreposição (janelas dos vizinhos, grade de gente, balão de lembrança) em coordenadas de TELA."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.M import MoldeM

WORK = HERE
TM = json.load(open(f"{WORK}/timing.json"))
m = MoldeM(TM, "sala_sofa")
tw, lin, lfim = m.tw, m.lin, m.lfim

HX = 520                 # onde o homem senta (mundo, x)
PX = 790                 # Pipo no braço direito do sofá
MESA = 1715              # superfície da mesa de centro


def par(c, id, tipo, wx, wy, s=1.0, motivo="preso na parede", **kw):
    """Objeto de parede (centro em mundo)."""
    return m.O(c, id, tipo, wx, wy, s, parede=True, flutua=motivo, **kw)


def ov(c, id, tipo, sx, sy, s, motivo, **kw):
    """Sobreposição desenhada (centro em coordenadas de TELA), por cima de tudo."""
    return m.obj(c, id, tipo, sx, sy, s, plano="frente", parede=True, flutua=motivo, **kw)


def tv(c, vel=36.0, acoes=None, modo="capas"):
    return par(c, "tv", "tv_sala", 790, 700, 1.0, "TV presa na parede", modo=modo, vel=vel, acoes=acoes or [])


def homem(c, expr, acoes=None, **kw):
    return m.homem(c, HX, 1.0, expr, acoes, **kw)


def pipo(c, acoes=None, forma=None, boca="o", wx=PX, **kw):
    return m.pipo_sofa(c, wx, acoes=acoes or [], forma=forma, olhar="esq", palpebra=0.0, sobrancelha=1.2, boca=boca, **kw)


def mesa(c, id, tipo, wx, s=1.0, **kw):
    return m.O(c, id, tipo, wx, MESA + 6, s, plano="frente", sobre="mesa", **kw)


def alm(c, wx=690, s=0.6, afunda=0.0, acoes=None, **kw):
    return m.O(c, "alm", "almofada", wx, 1285, s, sobre="assento", afunda=afunda, acoes=acoes or [], **kw)


def cel_alm(c, tela, s=1.5, wx=690, acoes=None, **kw):
    """Celular apoiado na almofada (a capinha é o apoio), grande no close."""
    return m.O(c, "cel", "celular_pe", wx, 1285 - 0.6 * 48, s, plano="frente", sobre="almofada", tela=tela, acoes=acoes or [], **kw)


C0 = m.cam_sala(1.55, 0.56, 0.62)       # plano médio do homem (rosto em y ~0,33)
C_A = m.cam_sala(1.3, 0.5, 0.55)       # um pouco mais aberto, rosto em ~0,45: sobra o terço de cima para dado e infográfico

# =========================================================== S0a (0 - 2.45): QUADRO 0, conflito que funciona MUDO
c = C0
m.cena(0, c, "Sua retrospectiva do ano chegou (celular com a MAIS OUVIDA: capa de disco velha, empoeirada, etiqueta 2014; o homem, envergonhado; a Pipo de olho arregalado)", [tv(c)], (
    [homem(c, "envergonhado", segura="celular", olhar="celular", tela="retro",
           acoes=[dict(em=0.01, faz="expressao", para="envergonhado"), dict(em=tw(0, "chegou"), faz="expressao", para="nervoso")]),
     pipo(c, acoes=[dict(em=0.3, faz="olha", para="esq"), dict(em=tw(0, "chegou"), faz="treme", dur=0.4, forca=4)], boca="o")]),
    frente=[alm(c), mesa(c, "fone", "fone", 430, 1.0), mesa(c, "cx", "caixinha", 760, 0.9)],
    textos=[m.T(c, "t1", "A MESMA MÚSICA DE NOVO?", 0.5, 0.13, 0.02, tam=64, cor="#FF5A6E", som="pop2")])

# =========================================================== S0b (2.45 - 3.85): a mais ouvida (close na tela com a capa velha)
c = m.cam_sala(1.9, 0.58, 0.60)
m.cena(2.45, c, "e a mais ouvida é a mesma (close no celular: capa de disco velha e empoeirada, etiqueta 2014)", [tv(c)], (
    [homem(c, "envergonhado", segura="celular", olhar="celular", tela="retro", acoes=[dict(em=tw(0, "mais"), faz="expressao", para="triste")]),
     pipo(c, acoes=[dict(em=2.5, faz="olha", para="esq"), dict(em=tw(0, "mesma"), faz="squash", forca=0.1)])]),
    frente=[alm(c), mesa(c, "fone", "fone", 430, 1.0)],
    textos=[m.T(c, "t1", "SUA MAIS OUVIDA DO ANO", 0.5, 0.13, tw(0, "mais"), tam=64, cor="#FFFFFF", som="pop")])

# =========================================================== S0c (3.85 - 5.0): época da escola (o disco de verdade, empoeirado, na mesa)
c = m.cam_sala(1.4, 0.5, 0.66)
m.cena(3.85, c, "da época da escola (o disco de vinil velho, empoeirado, com teia de aranha e etiqueta 2014, na mesa de centro)", [tv(c)], (
    [homem(c, "triste", acoes=[dict(em=tw(0, "época"), faz="expressao", para="cansado")]),
     pipo(c, acoes=[dict(em=3.9, faz="olha", para="esq"), dict(em=tw(0, "escola"), faz="pula", altura=10)])]),
    frente=[mesa(c, "lp", "lp", 540, 0.48, poeira=1.0, cor="#2F6FE4"), mesa(c, "fone", "fone", 290, 0.9), mesa(c, "cx", "caixinha", 790, 0.9)],
    textos=[m.T(c, "t1", "ÉPOCA DA ESCOLA", 0.5, 0.13, tw(0, "época"), tam=96, cor="#FFD23F", som="pop")])

# =========================================================== S1 (5.045 - 6.88): Calma, não é só você (os vizinhos com capas velhas)
c = m.cam_sala(1.2, 0.5, 0.56)
m.cena(lin(1), c, "Calma, não é só você (nas janelas do prédio em frente, vizinhos com celulares de capa velha: 2009, 2012, 2016)", [tv(c)], (
    [homem(c, "feliz", acoes=[dict(em=lin(1), faz="expressao", para="feliz")]),
     pipo(c, acoes=[dict(em=lin(1), faz="olha", para="esq"), dict(em=tw(1, "não") + 0.2, faz="pula", altura=14)], boca="sorriso")]),
    frente=[ov(c, "viz", "vizinhos", 0.5, 0.115, 0.9, "janelas do prédio em frente desenhadas", u=0.0,
               acoes=[dict(em=tw(1, "Calma"), faz="muda", prop="u", para=3.0, dur=1.3, curva="linear")]),
            mesa(c, "fone", "fone", 430, 1.0), mesa(c, "cx", "caixinha", 760, 0.9)],
    textos=[m.T(c, "t1", "NÃO É SÓ VOCÊ", 0.5, 0.26, tw(1, "não"), tam=100, cor="#FFD23F", som="pop2")])

# =========================================================== S2a (6.884 - 9.0): pesquisa com mil pessoas (close no celular sobre a almofada: a régua de idade)
t_pq = tw(2, "pesquisa")
c = m.cam_sala(1.7, 0.64, 0.68)
RG = [dict(em=t_pq, faz="muda", prop="ponteiro", para=0.9, dur=tw(3, "Trinta") - t_pq - 0.1, curva="linear")]
m.cena(lin(2), c, "Uma pesquisa com mil pessoas no Reino Unido (close no celular sobre a almofada: a régua de idade de 15 a 50 anos, o ponteiro correndo)", [tv(c)], (
    [homem(c, "neutro", acoes=[dict(em=t_pq, faz="expressao", para="surpreso")]),
     pipo(c, acoes=[dict(em=lin(2), faz="olha", para="esq"), dict(em=tw(2, "mil"), faz="treme", dur=0.6, forca=3)])]),
    frente=[alm(c), cel_alm(c, "regua", 1.2, ponteiro=0.0, acoes=RG), mesa(c, "fone", "fone", 560, 1.0)],
    textos=[m.T(c, "t1", "1.000 PESSOAS", 0.36, 0.115, tw(2, "mil") - 0.1, tam=80, cor="#FFFFFF", som="pop"),
            m.T(c, "t2", "NO REINO UNIDO", 0.36, 0.175, tw(2, "Reino") - 0.1, tam=60, cor="#C9D2FF", som="pop")])

# =========================================================== S2b (9.0 - 11.97): a idade em que a gente para de descobrir música nova (a câmera se afasta, o ponteiro corre, a Pipo treme)
t_ida = tw(2, "idade")
c = m.cam_sala(1.5, 0.58, 0.66)
m.cena(t_ida - 0.4, c, "a idade em que a gente para de descobrir música nova (o ponteiro da régua corre; a Pipo treme, vai estourar)", [tv(c)], (
    [homem(c, "surpreso", acoes=[dict(em=t_ida, faz="expressao", para="nervoso")]),
     pipo(c, acoes=[dict(em=t_ida - 0.4, faz="olha", para="esq"), dict(em=tw(2, "descobrir"), faz="treme", dur=1.4, forca=7)])]),
    frente=[alm(c), cel_alm(c, "regua", 1.2, ponteiro=0.62, acoes=[dict(em=t_ida - 0.4, faz="muda", prop="ponteiro", para=0.93, dur=tw(3, "Trinta") - t_ida + 0.3, curva="linear")]),
            mesa(c, "fone", "fone", 600, 1.0), mesa(c, "cx", "caixinha", 300, 0.9)],
    textos=[m.T(c, "t1", "QUE IDADE É ESSA?", 0.5, 0.12, t_ida, tam=92, cor="#FFD23F", som="pop2")])

# =========================================================== S3 (11.968 - 14.25): "Trinta anos e meio." PIPO ESTOURA; dado grande
t_30 = tw(3, "Trinta")
c = C_A
fim_dado = tw(4, "vinte") - 0.55
m.cena(lin(3), c, "Trinta anos e meio (dado: 30 ANOS E MEIO, a idade em que paramos de buscar música nova; fonte Deezer 2018)", [tv(c)], (
    [homem(c, "surpreso", acoes=[dict(em=t_30 + 0.1, faz="expressao", para="surpreso")]),
     pipo(c, forma=None, acoes=[dict(em=t_30 - 0.02, faz="estoura", som="estouro", volume=0.6), dict(em=t_30 + 0.5, faz="pula", altura=18)], boca="o")]),
    frente=[alm(c), cel_alm(c, "regua", 1.2, ponteiro=1.0), mesa(c, "fone", "fone", 600, 1.0), mesa(c, "cx", "caixinha", 300, 0.9),
            ov(c, "dtarja", "bloco", 0.5, 0.272, 1.0, "tarja escura desenhada atrás da fonte", largura=980, altura=84, raio=30, cor="#14183A",
               acoes=[dict(em=t_30 + 0.35, faz="entra", jeito="pop")])],
    textos=[m.T(c, "dn", "30 ANOS E MEIO", 0.5, 0.112, t_30 - 0.02, tam=104, cor="#FFD23F", som="pop2"),
            m.T(c, "dr1", "idade em que paramos de", 0.5, 0.18, t_30 + 0.15, tam=52, cor="#FFFFFF", som="pop"),
            m.T(c, "dr2", "buscar música nova", 0.5, 0.223, t_30 + 0.25, tam=52, cor="#FFFFFF", som=None),
            m.T(c, "df", "Deezer, 1.000 pessoas no Reino Unido (2018)", 0.5, 0.272, t_30 + 0.4, tam=44, cor="#FFFFFF", som=None)],
    acoes=[dict(em=t_30 - 0.02, faz="flash", dur=0.22), dict(em=t_30 - 0.02, faz="soco", forca=0.08)])

# =========================================================== S4a (14.25 - 16.1): o pico é perto dos vinte e quatro
t_v = tw(4, "vinte")
c = m.cam_sala(1.4, 0.56, 0.58)
m.cena(14.25, c, "O pico é perto dos vinte e quatro (selo 24 = PICO; o homem lembra, de olhos brilhando)", [tv(c, 70.0)], (
    [homem(c, "feliz", acoes=[dict(em=t_v, faz="expressao", para="apaixonado")]),
     pipo(c, forma="pipoca", acoes=[dict(em=14.3, faz="olha", para="esq"), dict(em=t_v, faz="pula", altura=14)], boca="sorriso")]),
    frente=[alm(c), mesa(c, "fone", "fone", 430, 1.0), mesa(c, "cx", "caixinha", 760, 0.9, toca=1.0)],
    textos=[m.T(c, "t1", "24 = PICO", 0.5, 0.12, t_v - 0.1, tam=130, cor="#52E0A1", som="pop2")])

# =========================================================== S4b (16.1 - 17.65): depois vêm o trabalho (notebook com planilha entra na mesa)
t_dep, t_trab = tw(4, "Depois"), tw(4, "trabalho")
c = m.cam_sala(1.4, 0.56, 0.60)
m.cena(t_dep - 0.1, c, "Depois vêm o trabalho (o notebook com a planilha entra na mesa de centro; o homem afunda no sofá, cansado)", [tv(c, 40.0)], (
    [homem(c, "cansado", acoes=[dict(em=t_trab, faz="expressao", para="cansado")]),
     pipo(c, forma="pipoca", acoes=[dict(em=t_dep, faz="olha", para="esq"), dict(em=t_trab, faz="squash", forca=0.12)], boca="o")]),
    frente=[alm(c), mesa(c, "nb", "notebook", 540, 1.25, linhas=0.0, acoes=[dict(em=t_trab - 0.25, faz="entra", jeito="pop", som="pop", volume=0.3),
                                                                              dict(em=t_trab, faz="muda", prop="linhas", para=1.0, dur=1.2, curva="linear")]),
            mesa(c, "fone", "fone", 270, 0.9)],
    textos=[m.T(c, "t1", "TRABALHO", 0.5, 0.12, t_trab - 0.1, tam=110, cor="#FF8A2A", som="pop2")])

# =========================================================== S4c (17.65 - 19.65): os filhos e opção demais (criança no tapete + a TV com mosaico infinito de capas)
t_fil, t_op = tw(4, "filhos"), tw(4, "opção")
c = m.cam_sala(1.3, 0.56, 0.62)
KX = 330
m.cena(t_fil - 0.1, c, "os filhos e opção demais pra escolher (criança no sofá ao lado dele, brinquedos espalhados no tapete; a TV mostra um mosaico infinito de capas rolando)", [
    tv(c, 40.0, acoes=[dict(em=t_op, faz="muda", prop="vel", para=190.0, dur=0.8, curva="suave")]),
    m.O(c, "brq", "brinquedos", KX + 40, 1560, 0.7, sobre="tapete")], (
    [homem(c, "cansado", acoes=[dict(em=t_op, faz="expressao", para="nervoso")]),
     m.crianca(c, 345, s_mundo=0.6, expr="feliz", sentada=True, acoes=[dict(em=t_fil, faz="entra", jeito="pop", som="pop", volume=0.3), dict(em=t_fil + 0.4, faz="pula", altura=10)]),
     pipo(c, forma="pipoca", acoes=[dict(em=t_fil, faz="olha", para="esq"), dict(em=t_op, faz="treme", dur=0.5, forca=4)], boca="o")]),
    frente=[alm(c), mesa(c, "nb", "notebook", 560, 1.1, linhas=1.0), mesa(c, "fone", "fone", 800, 0.9)],
    textos=[m.T(c, "t1", "FILHOS", 0.3, 0.12, t_fil, tam=110, cor="#FF5A9E", som="pop2"),
            m.T(c, "t2", "OPÇÃO DEMAIS", 0.36, 0.20, t_op, tam=80, cor="#FFFFFF", som="pop")])

# =========================================================== S5a (19.65 - 22.4): volta pro que já conhece (fone, olhos fechados, lembrança da escola)
t_vol = tw(5, "volta")
c = m.cam_sala(1.4, 0.56, 0.60)
m.cena(lin(5), c, "Aí a gente volta pro que já conhece (o homem coloca o fone e sorri; no balão, ele adolescente no pátio da escola dividindo um fone de fio com o amigo)", [tv(c, 30.0)], (
    [homem(c, "neutro", acoes=[dict(em=t_vol, faz="muda", prop="fone", para="#2B2233"), dict(em=t_vol + 0.1, faz="expressao", para="feliz")]),
     m.crianca(c, 345, s_mundo=0.6, expr="feliz", sentada=True, acoes=[]),
     pipo(c, forma="pipoca", acoes=[dict(em=lin(5), faz="olha", para="esq"), dict(em=tw(5, "conhece"), faz="squash", forca=0.1)], boca="sorriso")]),
    frente=[alm(c), ov(c, "lem", "lembranca", 0.27, 0.15, 0.8, "balão de lembrança desenhado", u=0.0,
                       acoes=[dict(em=t_vol, faz="muda", prop="u", para=1.0, dur=0.6, curva="rapido"), dict(em=t_vol, faz="entra", jeito="pop", som="pop", volume=0.3)]),
            mesa(c, "cx", "caixinha", 760, 0.9, toca=1.0)],
    textos=[m.T(c, "t1", "VOLTA PRO QUE JÁ CONHECE", 0.5, 0.255, tw(5, "conhece") - 0.4, tam=58, cor="#FFD23F", som="pop")])

# =========================================================== S5b (22.4 - 24.05): música velha é colo (close no abraço: homem, criança e Pipo)
t_col = tw(5, "colo")
c = m.cam_sala(1.6, 0.54, 0.64)
m.cena(tw(5, "Música") - 0.1, c, "Música velha é colo (o homem de fone sorri de olhos fechados, a criança encosta nele e a Pipo, encostada no braço do sofá, com carinho)", [tv(c, 20.0)], (
    [homem(c, "feliz", fone="#2B2233", acoes=[dict(em=t_col, faz="expressao", para="apaixonado")]),
     m.crianca(c, 365, s_mundo=0.6, expr="feliz", sentada=True, acoes=[]),
     pipo(c, forma="pipoca", acoes=[dict(em=t_col, faz="squash", forca=0.1)], boca="sorriso", wx=PX - 10)]),
    frente=[alm(c), mesa(c, "lp", "lp", 640, 0.55, poeira=0.35, cor="#2F6FE4"), mesa(c, "cx", "caixinha", 320, 0.9, toca=1.0)],
    textos=[m.T(c, "t1", "MÚSICA VELHA É COLO", 0.5, 0.12, tw(5, "Música"), tam=78, cor="#FFD23F", som="pop2")])

# =========================================================== S6a (24.05 - 25.75): seis em cada dez (a grade de 10 bonequinhos, 6 acendem com fone)
t_seis, t_dez = tw(6, "Seis"), tw(6, "dez")
c = C_A
m.cena(lin(6), c, "Seis em cada dez sentem que estão presos (grade de 10 bonequinhos, 6 acendem com fone e um cadeado)", [tv(c, 30.0)], (
    [homem(c, "feliz", fone="#2B2233", acoes=[dict(em=t_seis, faz="expressao", para="charmoso")]),
     pipo(c, forma="pipoca", acoes=[dict(em=lin(6), faz="olha", para="esq")], boca="sorriso")]),
    frente=[alm(c), ov(c, "gg", "grade_gente", 0.5, 0.26, 0.95, "infográfico desenhado de 10 bonequinhos", acesos=0.0,
                       acoes=[dict(em=t_seis, faz="muda", prop="acesos", para=6.0, dur=tw(6, "dizem") - t_seis, curva="linear")]),
            mesa(c, "fone", "fone", 600, 1.0), mesa(c, "cx", "caixinha", 300, 0.9, toca=1.0)],
    textos=[m.T(c, "t1", "6 EM CADA 10", 0.5, 0.125, t_seis, tam=128, cor="#FFD23F", som="pop2")])

# =========================================================== S6b (25.75 - 27.63): presos nas mesmas músicas (o homem ri e aponta pra si)
t_pre = tw(6, "presos")
c = C_A
m.cena(t_pre - 0.15, c, "presos nas mesmas músicas (o homem ri de si mesmo; o cadeado na grade)", [tv(c, 30.0)], (
    [homem(c, "gargalhada", fone="#2B2233", acoes=[dict(em=t_pre, faz="expressao", para="gargalhada")]),
     pipo(c, forma="pipoca", acoes=[dict(em=t_pre, faz="pula", altura=14)], boca="sorriso")]),
    frente=[alm(c), ov(c, "gg", "grade_gente", 0.5, 0.26, 0.95, "infográfico desenhado de 10 bonequinhos", acesos=6.0),
            mesa(c, "fone", "fone", 600, 1.0), mesa(c, "cx", "caixinha", 300, 0.9, toca=1.0)],
    textos=[m.T(c, "t1", "PRESOS NAS MESMAS", 0.5, 0.125, t_pre - 0.15, tam=82, cor="#FFFFFF", som="pop")])

# =========================================================== S7a (27.63 - 29.5): comenta a sua mais repetida
t_com, t_man = tw(7, "Comenta"), tw(7, "manda")
c = m.cam_sala(1.5, 0.56, 0.62)
m.cena(lin(7), c, "Comenta a sua mais repetida (o homem pensa na música, celular na mão)", [tv(c, 30.0, modo="azul")], (
    [homem(c, "charmoso", fone="#2B2233", segura="celular", olhar="celular", tela="retro", acoes=[dict(em=tw(7, "repetida"), faz="expressao", para="charmoso")]),
     pipo(c, forma="pipoca", acoes=[dict(em=lin(7), faz="olha", para="esq"), dict(em=tw(7, "mais"), faz="pula", altura=12)], boca="sorriso")]),
    frente=[alm(c), mesa(c, "fone", "fone", 430, 1.0), mesa(c, "cx", "caixinha", 760, 0.9, toca=1.0)],
    textos=[])

# =========================================================== S7b (29.5 - fim): FINAL LIMPO: celular na almofada com o AMIGO DA ESCOLA e este vídeo sendo enviado
c = m.cam_sala(1.5, 0.62, 0.64)
m.cena(t_man - 0.1, c, "manda pro amigo que parou no tempo (celular apoiado na almofada com a conversa AMIGO DA ESCOLA e o vídeo sendo enviado; a Pipo no braço do sofá aponta pro celular)", [tv(c, 30.0, modo="azul")], (
    [homem(c, "feliz", fone="#2B2233", acoes=[]),
     pipo(c, forma="pipoca", acoes=[dict(em=t_man, faz="olha", para="esq"), dict(em=tw(7, "tempo"), faz="pula", altura=16)], boca="sorriso")]),
    frente=[alm(c), cel_alm(c, "amigo", 1.3, envio=0.0, acoes=[dict(em=t_man + 0.2, faz="muda", prop="envio", para=1.0, dur=1.3, curva="linear")]),
            mesa(c, "fone", "fone", 560, 1.0)],
    textos=[m.T(c, "t1", "QUAL A SUA MAIS REPETIDA?", 0.5, 0.115, t_man, tam=56, cor="#FFD23F", som=None)])

SF = "assets/sfx/100-cc0-sfx-2/"
sfx = [
    ["assets/sfx/memes/toque.wav", 0.0, 0.2],                                                    # quadro 0: notificação de celular baixa sob a voz
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", 2.45, 0.15],
    ["assets/sfx/escritorio-cc0/tum.wav", 3.9, 0.22],                                             # o disco velho na mesa
    ["assets/sfx/memes/certo.ogg", lin(1) + 0.1, 0.2],
    ["assets/sfx/escritorio-cc0/msg.wav", tw(1, "Calma") + 0.4, 0.3], ["assets/sfx/escritorio-cc0/msg.wav", tw(1, "Calma") + 0.8, 0.3], ["assets/sfx/escritorio-cc0/msg.wav", tw(1, "Calma") + 1.2, 0.3],
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", lin(2) - 0.05, 0.15],
    ["assets/sfx/memes/riser.ogg", round(t_30 - 1.6, 2), 0.7],                                    # riser antes do estouro
    ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", round(t_30 - 0.02, 2), 0.3],
    ["assets/sfx/3-pop-sounds/pop2.ogg", round(t_30 - 0.02, 2), 0.5],
    ["assets/sfx/escritorio-cc0/msg.wav", t_trab, 0.3],
    ["assets/sfx/3-pop-sounds/pop3.ogg", t_fil, 0.3],
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", t_op, 0.18],
    ["assets/sfx/80-cc0-creature-sfx/cute_02.ogg", t_col, 0.3],
    ["assets/sfx/memes/certo.ogg", t_seis + 0.9, 0.25],
    ["assets/sfx/escritorio-cc0/msg.wav", t_man + 0.2, 0.4], ["assets/sfx/air-whoosh/whoosh_1passada.ogg", t_man + 1.3, 0.2],
    ["assets/sfx/3-pop-sounds/pop3.ogg", tw(7, "tempo"), 0.3],
    [["assets/musica/cinematic-percussion-loop/Cinematic%20percussion%20loop%202.wav", 0, 3.0, 0.5], tw(5, "Música") - 0.1, 0.05],   # trilha vira tom firme/quente no colo
]
CFG = m.monta(sfx=sfx, musica="viagem", silencios=[[round(t_30 - 0.32, 2), round(t_30 + 0.2, 2)]], musica_ganho=2.0)
for e in m.valida(aviso=True):
    print("VALIDA:", e)
m.salva(CFG, WORK)
print("cenas:", len(m.cenas))
