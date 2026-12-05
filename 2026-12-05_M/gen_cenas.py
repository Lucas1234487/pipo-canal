"""cenas.json do 2026-12-05_M (GTA VI) com o MOLDE do pilar M no lugar `sala_sofa`: UMA sala à noite, em LOOP (o fim volta ao quadro 0).
Dois amigos: quem ficou sem resposta (laranja) e o sumido (fone, controle, luz da TV). GTA VI só por texto; silhueta genérica."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for K in (os.path.join(HERE, "..", "..", "kit2d"), "/home/claude/pipo-canal/kit2d"):
    sys.path.append(K)
from moldes.M import MoldeM

TM = json.load(open(f"{HERE}/timing.json"))
m = MoldeM(TM, "sala_sofa")
m.L = dict(m.L, luz="noite", cenario="sala_noite_m")
tw, lin = m.tw, m.lin
FIM = round(TM["total"], 3)
PES = 1585      # onde quem está em pé pisa (mundo y)


def T(c, id, s, sy, em, tam, cor="#FFD23F", sx=0.5, som="pop2", fixo=False):
    el = m.T(c, id, s, sx, sy, em, tam=tam, cor=cor, som=None if fixo else som)
    if fixo:
        el["acoes"] = []
    return el


def parede(c, id, tipo, wx, wy, s=1.0, plano="fundo", motivo="na parede", **kw):
    return m.O(c, id, tipo, wx, wy, s, parede=True, flutua=motivo, plano=plano, **kw)


def ana(c, wx, expr, acoes=None, **kw):
    """Quem ficou sem resposta, sentado."""
    kw.setdefault("olhar", "camera")
    return m.homem(c, wx, 1.0, expr, acoes=acoes, id="homem", **kw)


def sumido(c, wx, expr, acoes=None, **kw):
    kw.setdefault("olhar", "camera")
    kw.setdefault("mao_e", [-48, 62]); kw.setdefault("mao_d", [48, 62])
    return m.homem(c, wx, 1.0, expr, acoes=acoes, id="amigo", roupa="#3D8F6E", calca="#33304F", cabelo="cacheado", cabelo_cor="preto", pele="escura", fone="#FF5A6E", **kw)


def em_pe(c, wx, expr, pose="em_pe", acoes=None, **kw):
    kw.setdefault("olhar", "camera")
    sx, sy = m.at(c, wx, PES)
    el = m.humano(c, "homem", sx, sy, c.z, acoes=acoes or [], sobre="tapete", pose=pose, idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho_escuro",
                  pele="media", roupa="#E0653A", calca="#2B3A67", sapato="#F2F2F2", expressao=expr, **kw)
    m.meta[-1].update(quem="adulto", s_mundo=1.0, face_wy=PES - 574)
    return el


def pipo(c, wx=815, wy=1157, s=0.46, sobre="braco_dir", acoes=None, forma=None, olhar="camera", **kw):
    kw.setdefault("boca", "o")
    return m.pipo_sofa(c, wx, wy, s, sobre=sobre, acoes=acoes, forma=forma, olhar=olhar, palpebra=0.05, sobrancelha=1.0, **kw)


def almofada(c, wx=680, wy=1288, s=1.0, afunda=0.0, **kw):
    return m.O(c, "almofada", "almofada", wx, wy, s, sobre="assento", afunda=afunda, **kw)


def controle(c, wx, dy=1214, acoes=None):
    return parede(c, "controle", "controle", wx, dy, 0.95, plano="frente", motivo="nas duas mãos do amigo", permite_sobre_rosto=True,
                  acoes=acoes or [dict(em=0.2 + 0.0, faz="treme", dur=30.0, forca=3)])


# ================= S0: quadro 0 (também fecha o loop)
def quadro0(em, liga, textos, acoes_h=(), acoes_p=(), acoes_cam=None):
    c = m.cam_sala(1.4, 0.5, 0.60)
    m.cena(em, c, liga, [almofada(c, 680, 1290, 1.1)],
           [ana(c, 400, "surpreso", list(acoes_h), segura="celular", tela="sumido", mao_e=[-60, 22], mao_d=[60, 22], _sombra_dx=165, sombra_larg=0.8, olhar="camera")],
           frente=[pipo(c, olhar="esq", acoes=list(acoes_p))], textos=textos(c), acoes=acoes_cam)


quadro0(0, "Seu amigo sumiu (rapaz surpreso com o celular sem resposta ao lado da almofada vazia dele)",
        lambda c: [T(c, "t0", "SEU AMIGO SUMIU?", 0.13, 0, 96, fixo=True)],
        acoes_h=[dict(em=tw(0, "sumiu"), faz="treme", dur=0.35, forca=8)], acoes_p=[dict(em=tw(0, "sumiu"), faz="pula", altura=22)],
        acoes_cam=[dict(em=tw(0, "sumiu"), faz="soco", forca=0.05)])
# S0b: close na conversa sem resposta
c = m.cam(2.1, 0.52, 0.575)
m.cena(1.35, c, "sumiu (close: a conversa com AMIGO sem resposta, ao lado da almofada vazia)", [almofada(c, 665, 1290, 1.0)],
       [ana(c, 420, "triste", [dict(em=1.7, faz="olha", para="dir")], segura="celular", tela="sumido", mao_e=[-60, 22], mao_d=[60, 22], _sombra_dx=165, sombra_larg=0.8)],
       textos=[T(c, "t0b", "SEM RESPOSTA", 0.12, 1.35, 82, cor="#FFFFFF", som="pop")], acoes=[dict(em=1.4, faz="zoom", para=2.2, dur=0.7)])

# S1a: "Só que não é viagem"
t_nao, t_via = tw(0, "não"), tw(0, "viagem")
c = m.cam_sala(1.4, 0.5, 0.60)
m.cena(lin(0) + 1.85, c, "Só que não é viagem (mala de viagem levando um X vermelho)", [almofada(c, 700, 1290, 1.0)],
       [em_pe(c, 360, "surpreso", "maos_na_cabeca", [dict(em=t_via, faz="pose", para="bracos_cruzados"), dict(em=t_via, faz="expressao", para="bravo")])],
       frente=[m.O(c, "mala", "mala", 690, 1690, 1.0, sobre="tapete", plano="frente", acoes=[dict(em=t_nao, faz="squash", forca=0.15), dict(em=t_via, faz="muda", prop="x_u", para=1.0, dur=0.35)]),
               pipo(c)],
       textos=[T(c, "t1", "NÃO É VIAGEM", 0.12, t_nao - 0.1, 86)])

# S1b: "é GTA seis" (o sumido jogando no escuro)
t_e, t_seis = tw(0, "é", 2), tw(0, "seis")
c = m.cam(1.9, 0.5, 0.592)
m.cena(t_e - 0.08, c, "é GTA seis (o amigo de fone no escuro, controle na mão, só a luz da TV no rosto)", [almofada(c, 710, 1300, 0.9)],
       [sumido(c, 505, "surpreso", [dict(em=t_seis, faz="expressao", para="feliz"), dict(em=t_seis, faz="pula", altura=24)], olhar="camera")],
       frente=[controle(c, 505), parede(c, "luz", "luz_tv", 505, 1010, 1.0, plano="frente", motivo="luz", permite_sobre_rosto=True, raio=330)],
       textos=[T(c, "t1", "É GTA VI", 0.152, t_e, 120)], acoes=[dict(em=t_e, faz="zoom", para=2.05, dur=1.0)], brilho=0.5)

# S2: "Saiu em dezenove de novembro"
t_saiu, t_dez, t_novm = tw(1, "Saiu"), tw(1, "dezenove"), tw(1, "novembro")
c = m.cam_sala(1.3, 0.5, 0.55)


def cal(c, ano, acoes):
    return parede(c, "cal", "folha_dia", 625, 760, 0.9, motivo="pendurada na parede", ano=ano, mes="NOVEMBRO", dia="19", acoes=acoes)


def pipo_vira(c, acoes=None):
    return pipo(c, acoes=acoes, olhar="esq", maos=[[-150, 20], [120, 60]], vai_maos=[30, -26, 2.2])


m.cena(lin(1) - 0.08, c, "Saiu em dezenove de novembro (calendário na parede em 19 de novembro de 2026)",
       [cal(c, 2026, [dict(em=t_dez, faz="squash", forca=0.15)])],
       [em_pe(c, 290, "feliz", "apontando", aponta_para=[1, -0.75], acoes=[dict(em=t_novm, faz="pula", altura=18)])],
       frente=[pipo_vira(c, [dict(em=t_dez, faz="pula", altura=20)])],
       textos=[T(c, "t1", "SAIU!", 0.112, t_saiu, 86)], acoes=[dict(em=t_dez, faz="zoom", para=1.32, dur=0.9)])

# S2b: "treze anos depois do cinco"
t_treze, t_anos, t_dep, t_cinco = tw(1, "treze"), tw(1, "anos"), tw(1, "depois"), tw(1, "cinco")
c = m.cam_sala(1.4, 0.52, 0.527)
m.cena(t_treze - 0.1, c, "treze anos depois do cinco (as folhas voam e o ano vai de 2013 a 2026; a Pipo vira as folhas)",
       [cal(c, 2013, [dict(em=t_treze, faz="muda", prop="ano", para=2026, dur=t_cinco - t_treze + 0.1, curva="linear")])],
       [em_pe(c, 290, "surpreso", "maos_na_cabeca")],
       frente=[pipo_vira(c), {"id": "voa", "tipo": "fluxo", "x": 0.5, "y": 0.5, "de": list(c.mundo(*m.at(c, 625, 600))), "para": list(c.mundo(*m.at(c, 120, 900))), "ritmo": 8, "vida": 0.8, "escala": 0.6, "camada": "topo"}],
       textos=[T(c, "t1", "13 ANOS DEPOIS", 0.11, t_treze, 102)])


# S3: dinheiro
def dinheiro(em, liga, z, cx, cy, h_expr, textos, acoes_m, acoes_p, acoes_h=(), acoes=None, nivel=0.15):
    c = m.cam(z, cx, cy)
    base = dict(larg=600, nivel=nivel)
    m.cena(em, c, liga, [],
           [ana(c, 330, h_expr, list(acoes_h), mao_e=[-132, -225], mao_d=[132, -225])],
           frente=[m.O(c, "monte_t", "monte_notas", 660, 1700, 1.0, sobre="mesa", plano="frente", alt=520, acoes=list(acoes_m), **base),
                   pipo(c, 665, 1420, 0.52, sobre="assento", acoes=list(acoes_p), flutua="apoiada dentro do monte de dinheiro"),
                   m.O(c, "monte_f", "monte_notas", 650, 1725, 1.0, sobre="mesa", plano="frente", alt=345, semente=11, acoes=list(acoes_m), **base)],
           textos=textos(c), acoes=acoes)


t_prim, t_vend, t_tres, t_bi, t_diz, t_rock = tw(2, "primeiro"), tw(2, "vendeu"), tw(2, "três"), tw(2, "bilhões"), tw(2, "diz"), tw(2, "Rockstar")
cresce = [dict(em=lin(2), faz="muda", prop="nivel", para=1.0, dur=t_bi - lin(2), curva="linear")]
dinheiro(lin(2) - 0.08, "No primeiro dia, vendeu mais de 3,7 bilhões de dólares (monte de notas e moedas cresce na mesa e soterra a Pipo)", 1.3, 0.5, 0.62, "surpreso",
         lambda c: [T(c, "d1", "US$ 3,79 BI", 0.125, t_vend, 130), T(c, "d2", "EM 1 DIA", 0.195, t_tres + 0.25, 84, cor="#FFFFFF")],
         cresce, [dict(em=t_tres, faz="pula", altura=60), dict(em=t_bi, faz="treme", dur=0.4, forca=8)], acoes=[dict(em=t_tres, faz="soco", forca=0.05)])
dinheiro(t_diz - 0.1, "diz a Rockstar (close na Pipo dentro do monte; fonte do número na tela)", 1.5, 0.52, 0.615, "feliz",
         lambda c: [T(c, "d1", "DIZ A ROCKSTAR", 0.11, t_diz, 80, cor="#FFFFFF"), T(c, "d2", "estimativa da própria empresa", 0.175, t_rock, 46, cor="#C9D2FF", som=None)],
         [], [dict(em=t_rock, faz="pula", altura=30)], nivel=1.0)

# S4: comparação
t_quase, t_cx, t_est, t_ant = tw(3, "Quase"), tw(3, "cinco"), tw(3, "estreia"), tw(3, "anterior")
c = m.cam_sala(1.3, 0.5, 0.62)
sx = lambda wx: m.at(c, wx, 0)[0]
m.cena(lin(3) - 0.08, c, "Quase cinco vezes a estreia do anterior (pilha de 800 milhões de 2013 baixinha ao lado da pilha de 3,79 bilhões de 2026)", [],
       [em_pe(c, 260, "surpreso", "apontando", aponta_para=[1, 0.12], olhar="dir", acoes=[dict(em=t_ant, faz="olha", para="camera")])],
       frente=[m.O(c, "p13", "pilha_notas", 495, 1715, 1.0, sobre="mesa", plano="frente", alt=118),
               m.O(c, "p26", "pilha_notas", 760, 1715, 1.0, sobre="mesa", plano="frente", alt=560, nivel=0.21,
                   acoes=[dict(em=lin(3), faz="muda", prop="nivel", para=1.0, dur=t_cx - lin(3) + 0.25)])],
       textos=[T(c, "q", "QUASE 5x", 0.115, t_quase, 132),
               T(c, "a1", "2026", 0.335, t_cx, 70, cor="#FFFFFF", sx=sx(765), som="pop"), T(c, "a2", "US$ 3,79 bi", 0.39, t_cx, 62, sx=sx(765), som=None),
               T(c, "b1", "2013", 0.515, t_est, 64, cor="#FFFFFF", sx=sx(500), som="pop"), T(c, "b2", "US$ 800 mi", 0.567, t_est, 58, sx=sx(500), som=None)],
       acoes=[dict(em=t_cx, faz="soco", forca=0.04)])


# S5/S6: o sumido na frente da TV
def na_tv(em, liga, modo, expr, u_em, h_acoes, h_kw, p_acoes, textos=(), acoes=None, u0=0.0, brilho=0.85):
    c = m.cam(1.3, 0.5, 0.535)
    tv = parede(c, "tv", "tv_grande", 540, 590, 1.0, modo=modo, u=u0, acoes=[dict(em=u_em, faz="muda", prop="u", para=1.0, dur=0.3), dict(em=u_em, faz="squash", forca=0.06)])
    kw = dict(h_kw)
    fr = [pipo(c, acoes=list(p_acoes), olhar="esq")]
    if kw.pop("com_controle", False):
        fr.append(controle(c, 430, dy=1116))
        kw.update(mao_e=[-54, -30], mao_d=[54, -30])
    else:                                   # mãos para o alto: o controle fica apoiado no braço do sofá
        fr.append(parede(c, "controle", "controle", 235, 1120, 0.85, plano="frente", motivo="apoiado no braço do sofá"))
    m.cena(em, c, liga, [tv, almofada(c, 660, 1295, 0.8)], [sumido(c, 430, expr, list(h_acoes), **kw)], frente=fr, textos=[f(c) for f in textos], acoes=acoes, brilho=brilho)


t_luc, t_prota, t_mulher, t_fase = tw(4, "Lúcia"), tw(4, "protagonista"), tw(4, "mulher"), tw(4, "fase")
na_tv(lin(4) - 0.08, "Lúcia é a primeira protagonista mulher (cartão de seleção na TV com silhueta genérica e estrela)", "selecao", "surpreso", t_prota,
      [dict(em=t_mulher, faz="expressao", para="feliz")], dict(com_controle=True), [dict(em=t_luc, faz="pula", altura=18), dict(em=t_fase, faz="pula", altura=18)],
      acoes=[dict(em=t_fase, faz="zoom", para=1.36, dur=0.8)])
t_cid, t_miami, t_inv = tw(5, "cidade"), tw(5, "Miami"), tw(5, "inventada")
na_tv(lin(5) - 0.08, "a cidade é uma Miami inventada (na TV: prédios, palmeiras, pôr do sol rosa e a placa VICE CITY; o amigo levanta os braços)", "cidade", "feliz", t_miami,
      [dict(em=t_miami, faz="pula", altura=22)], dict(mao_e=[-170, -150], mao_d=[170, -150]), [dict(em=t_inv, faz="pula", altura=24)],
      acoes=[dict(em=t_cid, faz="zoom", para=1.35, dur=1.2)])

# S7: volta ao quadro 0 com a pergunta no último 1,5 s
t_volta = round(FIM - 1.5, 2)
quadro0(t_volta, "É por isso que (volta o quadro 0: seu amigo sumiu)",
        lambda c: [T(c, "f1", "SEU AMIGO", 0.095, t_volta, 96, cor="#FFFFFF", fixo=True), T(c, "f2", "SUMIU TAMBÉM?", 0.175, t_volta, 92, fixo=True)])

A = "assets/sfx/"
W = A + "air-whoosh/whoosh_1passada.ogg"
sfx = [[W, lin(1) - 0.2, 0.25], [W, lin(2) - 0.2, 0.25], [W, lin(4) - 0.2, 0.22], [W, t_volta - 0.15, 0.22],
       [A + "3-pop-sounds/pop3.ogg", 1.33, 0.3], [A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", t_e - 0.1, 0.4], [A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", lin(3) - 0.1, 0.35]]
CFG = m.monta(sfx=sfx, musica="percussao", silencios=[], musica_ganho=1.2, cauda=0.0)
for cn in m.cenas:
    cn.setdefault("brilho", 0.92)
for e in m.valida(aviso=True):
    print("VALIDA:", e)
m.salva(CFG, HERE)
print("cenas:", len(m.cenas), [round(c["em"], 2) for c in m.cenas], FIM)
