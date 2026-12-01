"""Gera cenas.json do ep022 (C, cheiro de casa de vó) com o MOLDE do pilar C (kit2d/moldes/C.py): UMA sala de vó do começo ao fim.
Posições em coordenadas de MUNDO (fração de 1080x1920; y = apoio no chão ou na mesa); `P()` converte para a tela pela câmera da cena."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.C import Molde

WORK = HERE
TM = json.load(open(f"{WORK}/timing.json"))
m = Molde("sala_vo", TM)
tw, lin = m.tw, m.lin
PX, PY = 1080.0, 1920.0


def at(c, wx, wy):
    """mundo (px) -> tela (fração) pela câmera da cena."""
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    """Objeto com o APOIO em (wx, wy) em px de mundo; s = escala de mundo."""
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def T(c, id, s, sx, sy, em, **kw):
    return m.texto(c, id, s, sx, sy, em, **kw)


def pulos(ts, alt=16):
    return [dict(em=round(t, 2), faz="pula", altura=alt) for t in ts]


# posições fixas da sala (mundo, px)
EST = (455, 1372); ARM = (900, 1372); REL = (940, 330); POL = (720, 1500)
BRACO_E = (515, 1172)           # topo do braço esquerdo da poltrona (Pipo apoiada)
TAPETE_Y = 1500
MESA_Y = 1700                   # tampo da mesa de centro (superfície "mesa")


def fundo_sala(c, solta=0.0, naf=1.0, giro=0.0, solta_acoes=None, naf_acoes=None, rel_acoes=None, rel=True, hora0=-60):
    f = [O(c, "est", "estante", *EST, solta=solta, acoes=solta_acoes or []),
         O(c, "arm", "armario", *ARM, naftalina=naf, acoes=naf_acoes or [])]
    if rel:
        f.append(O(c, "rel", "relogio_parede", REL[0], REL[1] + 8, 1.0, parede=True, giro=giro, hora0=hora0, acoes=rel_acoes or [], flutua="pendurado na parede"))
    f.append(O(c, "pol_f", "poltrona", *POL, parte="fundo"))
    return f


def vo(c, expr="feliz", acoes=None, tric=True, celular=False, **kw):
    """Vó sentada na poltrona (humano idoso), tricô no colo; a parte da frente da poltrona vem por cima."""
    d = dict(pose="sentado", assento=False, idade="idoso", corpo="curvilineo", cabelo="coque", cabelo_cor="branco", roupa="#8E4FD6", expressao=expr)
    if celular:
        d.update(segura="celular", olhar="celular")
    d.update(kw)
    els = [m.ancorado(c, "vo", "humano", "poltrona", s=0.8 * c.z, acoes=acoes or [], **d)]
    if tric and not celular:
        els.append(O(c, "tri", "trico", 720, 1215, 0.9, parede=True, camada="meio", flutua="agulhas nas mãos da vó"))
    els.append(O(c, "pol_t", "poltrona", *POL, parte="frente"))
    return els


def neto(c, wx, wy_pes, s=0.85, expr="neutro", acoes=None, **kw):
    d = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho_escuro", pele="media", roupa="#2F8F5B", calca="#2B3A67", mochila="#E8452C", expressao=expr)
    d.update(kw)
    sx, sy = at(c, wx, wy_pes)
    return m.humano(c, "neto", sx, sy, s * c.z, acoes=acoes or [], **d)


def gato(c, wx=170, wy=1610, s=0.5, pose="agachado", expr="neutro", acoes=None):
    return O(c, "gato", "bicho", wx, wy, s, especie="gato", vista="frente", pose=pose, expressao=expr, camada="meio", acoes=acoes or [], plano="fundo")


def mesa(c, bolo=True, novelo=True, bolo_x=640, nov_x=330, nov_acoes=None, pantufa=False):
    f = []
    if bolo:
        f.append(O(c, "bolo", "bolo", bolo_x, MESA_Y + 30, 1.0, plano="frente", sobre="mesa"))
    if novelo:
        f.append(O(c, "nov", "novelo", nov_x, MESA_Y + 36, 0.9, plano="frente", sobre="mesa", acoes=nov_acoes or [], rola=0, fio=90))
    if pantufa:
        f.append(O(c, "pan", "pantufa", 640, 1560, 0.5, plano="fundo", camada="meio"))
    return f


def pipo_braco(c, acoes=None, forma=None, s=0.42, olhar="esq", dx=0):
    sx, sy = at(c, BRACO_E[0] + dx, BRACO_E[1])
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="poltrona", sombra_larg=1.5)


def medidor(c, id, wx, wy, valor, s=0.6, acoes=None, ang=0, **kw):
    return O(c, id, "medidor_nariz", wx, wy, s, parede=True, valor=valor, rabo_ang=ang, acoes=acoes or [], flutua="medidor desenhado (ícone)", **kw)


# =========================================================== S0 (0 - 2.4): QUADRO 0, conflito sem som
c = m.cam(1.0, 0.5, 0.5)
t_unica, t_cheiro = tw(0, "única"), tw(0, "cheiro")
m.cena(0, c, "Sua vó é a única que não sente o cheiro da casa dela", fundo_sala(c), (
    [m.ancorado(c, "neto", "humano", "porta", s=0.8, idade="adulto", cabelo="curto", cabelo_cor="castanho_escuro", pele="media", roupa="#2F8F5B",
                calca="#2B3A67", mochila="#E8452C", expressao="surpreso", rot=-7,
                acoes=[dict(em=0.01, faz="expressao", para="surpreso"), dict(em=t_cheiro, faz="expressao", para="nervoso")])]
    + vo(c, "feliz", acoes=[dict(em=t_unica, faz="expressao", para="charmoso")]) + [gato(c)]
    + [pipo_braco(c, acoes=[dict(em=0.3, faz="olha", para="esq"), dict(em=t_unica, faz="pula", altura=16), dict(em=tw(0, "sente"), faz="sobrancelha", para=1.1)])]),
    frente=([O(c, "fit", "fitas_cheiro", 640, 960, 1.0, parede=True, plano="frente", vetor=[-470, 0], icones=["livro", "naftalina", "bolo"], n=4, flutua="onda de cheiro (desenho)"),
             medidor(c, "med", 840, 760, 0, 0.62, ang=-25)] + mesa(c)),
    textos=[T(c, "t1", "SÓ ELA NÃO SENTE", 0.46, 0.135, 0.0, tam=62, som="pop")])

# =========================================================== S1 (2.4 - 4.8): close na vó, medidor 0% e o balão do cérebro
c = m.cam(1.4, 0.6, 0.62)
t_che, t_cer = tw(1, "Cheiro"), tw(1, "cérebro")
m.cena(2.4, c, "o cérebro dela parou de avisar o cheiro (nariz em 0%)", fundo_sala(c, rel=False),
       vo(c, "feliz") + [pipo_braco(c, acoes=[dict(em=2.6, faz="olha", para="esq"), dict(em=t_che, faz="pula", altura=14)])],
       frente=[medidor(c, "med", 650, 940, 0, 0.62, ang=-60),
               O(c, "bal", "balao_cerebro", 470, 640, 0.8, parede=True, largura=520, altura=430, sino=1, mute=0, flutua="balão de pensamento (ícone)",
                 acoes=[dict(em=t_che - 0.05, faz="entra", jeito="pop", som="pop2")])] + mesa(c, bolo=True, novelo=True),
       textos=[T(c, "t1", "NARIZ: 0%", 0.5, 0.14, 2.45, tam=70, som="pop")])

# =========================================================== S2 (4.8 - 6.19): o sininho é desligado (mute), novelo rola
def centro(c_wx, wy_base, tipo, s):
    """centro do objeto em fração de mundo (para a ação `move`)."""
    return [round(c_wx / PX, 4), round((wy_base - m.BASE[tipo] * s) / PY, 4)]


c = m.cam(1.45, 0.5, 0.58)
t_para, t_avis = tw(1, "para"), tw(1, "avisar")
m.cena(4.8, c, "o cérebro desliga o sininho do cheiro (mute) e ela segue tricotando", fundo_sala(c, rel=False),
       vo(c, "feliz") + [pipo_braco(c, acoes=[dict(em=4.9, faz="olha", para="esq"), dict(em=t_para, faz="sobrancelha", para=1.2), dict(em=t_avis, faz="squash", forca=0.1)])],
       frente=[O(c, "bal", "balao_cerebro", 440, 770, 0.8, parede=True, largura=520, altura=430, sino=1, mute=0, flutua="balão de pensamento (ícone)",
                 acoes=[dict(em=t_para - 0.1, faz="muda", prop="mute", para=1.0, dur=0.7, som="apito_desce", volume=0.35)]),
               medidor(c, "med", 650, 940, 0, 0.55, ang=-60)]
       + mesa(c, nov_x=360, nov_acoes=[dict(em=4.8, faz="muda", prop="rola", para=360, dur=1.4, curva="linear"),
                                      dict(em=4.8, faz="move", para=centro(470, MESA_Y + 36, "novelo", 0.9), dur=1.4)]),
       textos=[T(c, "t1", "PAROU DE AVISAR", 0.5, 0.14, t_para - 0.1, tam=66, som="pop")])

# =========================================================== S3 (6.19 - 8.31): neto no tapete leva tudo na cara
c = m.cam(1.15, 0.45, 0.58)
t_leva, t_tudo, t_cara = tw(2, "leva"), tw(2, "tudo"), tw(2, "cara")
m.cena(lin(2), c, "Você entra e leva tudo na cara (nariz em 100%)", fundo_sala(c), (
    [neto(c, 330, TAPETE_Y, 0.85, "neutro", acoes=[dict(em=t_leva, faz="expressao", para="surpreso"), dict(em=t_tudo, faz="soco", forca=0.08)])]
    + vo(c, "feliz") + [gato(c, 150, 1700, 0.5, "agachado", "neutro", acoes=[dict(em=t_tudo, faz="muda", prop="pose", para="parado"), dict(em=t_tudo, faz="expressao", para="assustado")]),
                        pipo_braco(c, acoes=[dict(em=lin(2), faz="olha", para="esq"), dict(em=t_cara, faz="pula", altura=22)])]),
    frente=[O(c, "fit", "fitas_cheiro", 640, 1000, 1.0, parede=True, plano="frente", vetor=[-300, -10], icones=["livro", "bolo", "naftalina"], n=4, flutua="onda de cheiro (desenho)"),
            medidor(c, "med", 330, 640, 0, 0.7, ang=0, acoes=[dict(em=t_tudo, faz="muda", prop="valor", para=100, dur=0.35), dict(em=t_tudo, faz="soco", forca=0.1, som="pop2")])]
    + mesa(c),
    textos=[T(c, "t1", "100%", 0.5, 0.14, t_tudo, tam=96, som="pop2")])

# =========================================================== S4 (8.31 - 10.2): estante de livros velhos
c = m.cam(1.5, 0.36, 0.6)
t_liv, t_est = tw(3, "livros"), tw(3, "estante")
m.cena(lin(3), c, "Os livros velhos da estante", fundo_sala(c),
       vo(c, "feliz") + [pipo_braco(c, acoes=[dict(em=lin(3) + 0.1, faz="olha", para="esq"), dict(em=t_liv, faz="pula", altura=16), dict(em=t_est, faz="sobrancelha", para=1.2)])],
       frente=mesa(c),
       textos=[T(c, "t1", "LIVROS VELHOS", 0.5, 0.14, t_liv - 0.05, tam=68, som="pop")])

# =========================================================== S5 (10.2 - 12.62): livro se desmancha e solta baunilha
c = m.cam(1.7, 0.40, 0.56)
t_des, t_sol, t_bau = tw(3, "desmanchando"), tw(3, "soltam"), tw(3, "baunilha")
m.cena(10.2, c, "um livro velho solta fitinha de cheiro com fava de baunilha", fundo_sala(c, solta=0.0, solta_acoes=[dict(em=t_des, faz="muda", prop="solta", para=1.0, dur=0.7, som="slide", volume=0.35)]),
       vo(c, "feliz") + [pipo_braco(c, acoes=[dict(em=10.3, faz="olha", para="esq"), dict(em=t_sol, faz="pula", altura=20), dict(em=t_bau, faz="squash", forca=0.12)])],
       frente=[O(c, "fit", "fitas_cheiro", 420, 1010, 1.0, parede=True, plano="frente", vetor=[150, -300], icones=["baunilha"], n=3, u=0.0, largura=18, flutua="fitinha de cheiro (desenho)",
                 acoes=[dict(em=t_sol, faz="muda", prop="u", para=1.0, dur=0.8, curva="suave")]),
               O(c, "fav", "fava_baunilha", 640, 560, 0.9, parede=True, flutua="fava de baunilha (ícone)", acoes=[dict(em=t_bau, faz="entra", jeito="pop", som="pop3"), dict(em=t_bau, faz="pula", altura=12)])]
       + mesa(c),
       textos=[T(c, "t1", "PAPEL VELHO = BAUNILHA", 0.5, 0.14, t_sol - 0.1, tam=56, som="pop")])

# =========================================================== S6a (12.62 - 14.1): armário com naftalina
SHELF = (ARM[0] + 112, ARM[1] - 392 + 16 + 190 - 4)      # topo da prateleira do armário (mundo, px)
c = m.cam(1.45, 0.78, 0.6)
t_naf, t_arm, t_vira = tw(4, "naftalina"), tw(4, "armário"), tw(4, "vira")
sx, sy = at(c, *SHELF)
m.cena(lin(4), c, "a naftalina do armário", fundo_sala(c, naf=1.0, naf_acoes=[dict(em=t_vira, faz="muda", prop="naftalina", para=0.7, dur=0.24)]),
       vo(c, "feliz") + [m.pipo(c, sx, sy, 0.38 * c.z, acoes=[dict(em=lin(4), faz="olha", para="esq"), dict(em=t_naf, faz="pula", altura=14), dict(em=t_arm, faz="sobrancelha", para=1.2)], sobre="armario")],
       frente=mesa(c),
       textos=[T(c, "t1", "NAFTALINA NO ARMÁRIO", 0.5, 0.14, t_naf, tam=58, som="pop")])

# =========================================================== S6b (14.1 - 15.5): bolinhas viram gás sem poça
c = m.cam(2.3, 0.84, 0.54)
t_gas, t_der = tw(4, "gás"), tw(4, "derreter")
sx, sy = at(c, *SHELF)
m.cena(14.1, c, "bolinhas encolhem e viram fumaça direto, sem poça", fundo_sala(c, naf=0.7, naf_acoes=[dict(em=14.1, faz="muda", prop="naftalina", para=0.0, dur=1.3, curva="linear")]),
       [m.pipo(c, sx, sy, 0.38 * c.z, acoes=[dict(em=14.1, faz="olha", para="esq"), dict(em=t_gas, faz="treme", dur=0.3, forca=4), dict(em=t_der, faz="pula", altura=14)], sobre="armario")],
       frente=[], textos=[T(c, "t1", "SÓLIDO > GÁS", 0.5, 0.14, t_gas - 0.1, tam=70, som="pop")])

# =========================================================== S7 (15.53 - 17.55): neto fungando, Pipo treme e ESTOURA em "direto"
c = m.cam(1.25, 0.42, 0.58)
t_unico, t_dir = tw(5, "único"), tw(5, "direto")
m.cena(lin(5), c, "o cheiro é o único sentido que vai direto pro cérebro (a onda chega no neto)", fundo_sala(c), (
    [neto(c, 330, TAPETE_Y, 0.85, "surpreso", acoes=[dict(em=t_unico, faz="expressao", para="apaixonado")])] + vo(c, "feliz")
    + [gato(c, 150, 1700, 0.5, "parado", "neutro"),
       pipo_braco(c, acoes=[dict(em=lin(5), faz="olha", para="esq"), dict(em=t_dir - 0.55, faz="treme", dur=0.55, forca=5),
                            dict(em=t_dir, faz="estoura", som="estouro", volume=1.0), dict(em=t_dir + 0.5, faz="pula", altura=24)])]),
    frente=[O(c, "fit", "fitas_cheiro", 640, 1000, 1.0, parede=True, plano="frente", vetor=[-300, -10], icones=["livro", "bolo", "naftalina"], n=4, flutua="onda de cheiro (desenho)"),
            medidor(c, "med", 330, 640, 100, 0.7)] + mesa(c),
    textos=[T(c, "t1", "O ÚNICO SENTIDO", 0.40, 0.14, t_unico - 0.1, tam=56, sai=t_dir - 0.1, som="pop"),
            T(c, "t2", "ATALHO DIRETO!", 0.5, 0.14, t_dir, tam=84, cor="#FF5A3C", som="pop2")],
    acoes=[dict(em=t_dir, faz="flash", dur=0.22), dict(em=t_dir, faz="soco", forca=0.10), dict(em=t_dir, faz="treme", dur=0.3, forca=14)])

# =========================================================== S8 / S9: balão do cérebro sobre o neto (sentidos na fila x cheiro furando a fila)
BX, BY = 400, 560                                   # centro do balão (mundo, px)
GS = 0.78                                           # escala do guichê e dos sentidos
GX, GY = BX + 120, BY + 120                         # ponta direita do balcão; base em GY + 150*GS


def cerebro(c, t_in, porta=0.0, porta_acoes=None, senha=True, sentido_acoes=None, fita_u=1.0, fita_acoes=None, fita_icones=("livro", "bolo", "naftalina")):
    base = GY + 150 * GS
    f = [O(c, "bal", "balao_cerebro", BX, BY, 1.0, parede=True, largura=860, altura=640, fundo_balao=True, flutua="balão de pensamento (ícone)", plano="frente",
           acoes=[dict(em=t_in, faz="entra", jeito="pop", som="pop2")] if t_in is not None else []),
         O(c, "gui", "guiche", GX, base, GS, plano="frente", sobre="balao", porta=porta, acoes=porta_acoes or [])]
    for k, q in enumerate(("olho", "ouvido", "mao")):
        f.append(O(c, f"s{k}", "sentido", GX - 266 * GS - 40 - k * 80, base - 10, GS, plano="frente", sobre="balao", qual=q, senha=senha, acoes=(sentido_acoes or (lambda k: []))(k)))
    f.append(O(c, "fit", "fitas_cheiro", GX - 266 * GS - 190, GY + 20, 0.8, parede=True, plano="frente", vetor=[560, -10], icones=list(fita_icones), n=3, u=fita_u, largura=16,
               flutua="fita de cheiro furando a fila (desenho)", acoes=fita_acoes or []))
    return f


c = m.cam(1.0, 0.5, 0.5)
t_par, t_emo = tw(5, "parte"), tw(5, "emoção")
m.cena(17.55, c, "dentro do cérebro: sentidos na fila da RECEPÇÃO e o cheiro entrando direto na porta EMOÇÃO E MEMÓRIA", fundo_sala(c), (
    [neto(c, 330, TAPETE_Y + 20, 0.85, "surpreso", acoes=[dict(em=t_par, faz="expressao", para="apaixonado")])] + vo(c, "feliz")
    + [pipo_braco(c, forma="pipoca", s=0.46, acoes=[dict(em=17.6, faz="olha", para="esq"), dict(em=t_par, faz="pula", altura=18), dict(em=t_emo, faz="pula", altura=18)])]),
    frente=cerebro(c, 17.6, porta_acoes=[dict(em=t_emo - 0.05, faz="muda", prop="porta", para=1.0, dur=0.4, som="tique", volume=0.5)],
                   sentido_acoes=lambda k: [dict(em=17.7 + k * 0.1, faz="pula", altura=8)],
                   fita_u=0.0, fita_acoes=[dict(em=t_par - 0.5, faz="muda", prop="u", para=1.0, dur=1.0, curva="suave")]) + mesa(c),
    textos=[T(c, "t1", "A FILA DOS SENTIDOS", 0.38, 0.105, 17.6, tam=54, sai=t_emo - 0.1, som="pop"), T(c, "t2", "DIRETO PRA EMOÇÃO", 0.38, 0.105, t_emo - 0.05, tam=54, som="pop")])

c = m.cam(1.4, 0.42, 0.30)
t_sem, t_peg, t_sen = tw(6, "Sem"), tw(6, "pegar"), tw(6, "senha")
m.cena(lin(6), c, "olho, ouvido e mão segurando a senha, indignados; a fita de cheiro passa assobiando", fundo_sala(c), (
    [neto(c, 330, TAPETE_Y + 20, 0.85, "apaixonado")] + vo(c, "feliz")
    + [pipo_braco(c, forma="pipoca", s=0.46, acoes=[dict(em=lin(6), faz="olha", para="esq"), dict(em=t_sen, faz="pula", altura=14)])]),
    frente=cerebro(c, None, porta=1.0,
                   sentido_acoes=lambda k: [dict(em=t_sen + k * 0.08, faz="treme", dur=0.4, forca=4), dict(em=t_sen + k * 0.08, faz="pula", altura=8, som="tique", volume=0.3)],
                   fita_acoes=[dict(em=t_sem, faz="entra", jeito="desliza_esq", dur=0.3, som="whoosh", volume=0.3)], fita_icones=("livro", "bolo")),
    textos=[T(c, "t1", "SEM SENHA", 0.5, 0.105, t_peg, tam=84, cor="#FF5A3C", som="pop2")])


# =========================================================== S10 (21.35 - 24.0): lembrança de infância (sépia, relógio para trás)
def sentado(c, id, wx, w_assento, s, acoes=None, camada="meio", **kw):
    """Humano sentado numa superfície (quadril em w_assento, px de mundo); s = escala de mundo."""
    x, y = c.mundo(*at(c, wx, w_assento - 140 * s))
    d = dict(id=id, tipo="humano", x=x, y=y, escala=round(s, 4), pose="sentado", assento=False, camada=camada, acoes=acoes or [])
    d.update(kw)
    return m._reg(d, plano="personagem", ancorado=True)


c = m.cam(1.0, 0.5, 0.60)
t_inf = tw(7, "infância")
m.cena(lin(7), c, "volta à sala de vó em sépia: o neto e ele pequeno no colo da vó, relógio girando para trás", fundo_sala(c, giro=-0.7), (
    [neto(c, 330, TAPETE_Y, 0.85, "feliz")] + vo(c, "feliz", tric=False)
    + [sentado(c, "peq", 735, 1262, 0.5, idade="crianca", cabelo="curto", cabelo_cor="castanho_escuro", roupa="#FFC21A", expressao="feliz", alpha=0.62, camada="topo",
               flutua="lembrança transparente sobre o colo da vó"),
       pipo_braco(c, acoes=[dict(em=lin(7), faz="olha", para="esq"), dict(em=t_inf, faz="pula", altura=16)])]),
    frente=mesa(c),
    textos=[T(c, "t1", "LÁ DA INFÂNCIA", 0.5, 0.105, t_inf - 0.05, tam=66, som="pop")], sepia=1.0)

# =========================================================== S11a (24.03 - 26.0): neto no braço da poltrona, vó sorrindo
c = m.cam(1.15, 0.58, 0.58)
t_casa = tw(8, "casa")
m.cena(lin(8), c, "neto em pé no tapete ao lado da poltrona da vó; medidores 0% e 100%", fundo_sala(c), (
    vo(c, "feliz", tric=False)
    + [neto(c, 430, TAPETE_Y, 0.85, "apaixonado"),
       gato(c, 290, 1700, 0.5, "agachado", "feliz")]),
    frente=mesa(c) + [medidor(c, "med1", 640, 760, 0, 0.55, ang=-40), medidor(c, "med2", 960, 880, 100, 0.55, ang=40)],
    textos=[T(c, "t1", "CASA DE VÓ", 0.5, 0.14, t_casa - 0.05, tam=76, som="pop")])

# =========================================================== S11b (26.0 - 27.6): fitas em coração, "você pequeno"
c = m.cam(1.45, 0.66, 0.56)
t_voce, t_peq = tw(8, "você"), tw(8, "pequeno")
m.cena(26.0, c, "fitas de cheiro em volta formando um coração: cheiro de você pequeno", fundo_sala(c, rel=False), (
    vo(c, "feliz", tric=False)
    + [neto(c, 430, TAPETE_Y, 0.85, "feliz"),
       O(c, "gato2", "bicho", 745, 1262, 0.34, especie="gato", vista="frente", pose="agachado", expressao="feliz", camada="topo", plano="frente", sobre="colo")]),
    frente=[O(c, "cor", "coracao", 825, 700, 1.3, parede=True, plano="frente", flutua="coração de fitas (ícone)", acoes=[dict(em=t_voce, faz="entra", jeito="pop", som="fofo"), dict(em=t_peq, faz="pula", altura=12)]),
            O(c, "fit", "fitas_cheiro", 490, 820, 0.7, parede=True, plano="frente", vetor=[260, -110], icones=["bolo", "livro"], n=3, largura=14, flutua="fita de cheiro (desenho)")] + mesa(c),
    textos=[T(c, "t1", "CHEIRO DE VOCÊ PEQUENO", 0.5, 0.14, t_voce - 0.05, tam=54, som="pop")])

# =========================================================== S12 (27.6 - 28.9): e ela nem sabe
c = m.cam(1.6, 0.62, 0.6)
t_ela, t_nem, t_sabe = tw(8, "ela", 2) if False else tw(8, "ela"), tw(8, "nem"), tw(8, "sabe")
m.cena(27.62, c, "a vó sorri sem entender; o medidor dela segue 0% e o dele 100%", fundo_sala(c, rel=False), (
    vo(c, "charmoso", acoes=[dict(em=t_sabe, faz="expressao", para="feliz")], tric=False)
    + [neto(c, 430, TAPETE_Y, 0.85, "apaixonado")]),
    frente=[medidor(c, "med1", 640, 840, 0, 0.6, ang=-40), medidor(c, "med2", 970, 900, 100, 0.55, ang=40)] + mesa(c),
    textos=[T(c, "t1", "E ELA NEM SABE", 0.5, 0.14, t_ela - 0.05, tam=70, som="pop")])

# =========================================================== S13 (28.98 - 30.6): manda pra ela (vó com o celular)
c = m.cam(1.35, 0.62, 0.6)
t_man, t_ela2 = tw(9, "Manda"), tw(9, "ela")
m.cena(lin(9), c, "vó segurando o celular com o vídeo e um ? sobre a cabeça", fundo_sala(c, rel=False), (
    vo(c, "surpreso", celular=True, acoes=[dict(em=t_ela2, faz="expressao", para="charmoso")])
    + [pipo_braco(c, forma="pipoca", s=0.46, acoes=[dict(em=lin(9), faz="olha", para="esq"), dict(em=t_man, faz="pula", altura=16), dict(em=t_ela2, faz="pula", altura=18)])]),
    frente=mesa(c) + [],
    textos=[T(c, "t1", "MANDA PRA ELA", 0.5, 0.14, t_man, tam=76, som="pop"),
            T(c, "t2", "?", 0.64, 0.30, t_ela2, tam=130, cor="#FFFFFF", som="pop2", extra=dict(flutua="ponto de interrogação sobre a vó"))])

# =========================================================== S14 (30.66 - fim): final com as três opções DESENHADAS na mesa
c = m.cam(1.0, 0.5, 0.5)
t_con, t_qual, t_che2 = tw(9, "conta"), tw(9, "qual"), tw(9, "cheiro", 2) if False else tw(9, "cheiro")
FB = MESA_Y + 38
m.cena(30.66, c, "final na mesma sala: vó com o celular e, na mesa de centro, bolo, café e naftalina com plaquinhas", fundo_sala(c, rel=False), (
    vo(c, "charmoso", celular=True, acoes=[dict(em=t_qual, faz="expressao", para="feliz")])
    + [pipo_braco(c, forma="pipoca", s=0.46, acoes=[dict(em=30.7, faz="olha", para="esq"), dict(em=t_qual, faz="pula", altura=16)])]),
    frente=[O(c, "p1", "plaquinha", 350, MESA_Y - 16, 0.85, plano="frente", sobre="mesa", texto="BOLO?", tam=46, acoes=[dict(em=t_qual, faz="entra", jeito="pop", som="pop")]),
            O(c, "p2", "plaquinha", 590, MESA_Y - 16, 0.85, plano="frente", sobre="mesa", texto="CAFÉ?", tam=46, acoes=[dict(em=t_qual + 0.35, faz="entra", jeito="pop", som="pop")]),
            O(c, "p3", "plaquinha", 840, MESA_Y - 16, 0.85, plano="frente", sobre="mesa", texto="NAFTALINA?", tam=30, acoes=[dict(em=t_qual + 0.7, faz="entra", jeito="pop", som="pop")]),
            O(c, "o1", "bolo", 350, FB + 40, 0.8, plano="frente", sobre="mesa", vapor=False),
            O(c, "o2", "caneca", 590, FB + 12, 1.0, plano="frente", sobre="mesa", cor="#E8452C"),
            O(c, "o3", "bolinha_naftalina", 840, FB + 8, 1.6, plano="frente", sobre="mesa")],
    textos=[T(c, "t1", "QUAL O CHEIRO DA", 0.5, 0.105, t_qual, tam=60, som="pop"), T(c, "t2", "CASA DA SUA VÓ?", 0.5, 0.165, tw(9, "casa"), tam=66, cor="#FFFFFF", som="pop")])

for e in m.valida(aviso=True): print('VALIDA:',e)
t_dir = tw(5, "direto")
E = "assets/sfx/escritorio-cc0/"
SF = "assets/sfx/100-cc0-sfx-2/"
sfx = [
    [SF + "sfx100v2_door_02.ogg", 0.02, 0.5], ["assets/sfx/air-whoosh/whoosh_1passada.ogg", 0.05, 0.3],            # porta abre e a onda de cheiro chega
    [E + "tum.wav", 0.9, 0.3], ["assets/sfx/80-cc0-creature-sfx/breath.ogg", 3.0, 0.25],                           # agulhas e respiração
    ["assets/sfx/memes/apito_desce.ogg", tw(1, "para") - 0.1, 0.3], [E + "folha.wav", 5.2, 0.15],
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", tw(2, "leva"), 0.35], ["assets/sfx/80-cc0-creature-sfx/cute_03.ogg", tw(2, "tudo"), 0.4],
    [E + "folha.wav", tw(3, "desmanchando"), 0.35], ["assets/sfx/a-slide-pop-sound/slidepop_0.mp3", tw(3, "soltam"), 0.3],
    [SF + "sfx100v2_door_03.ogg", lin(4), 0.35], ["assets/sfx/air-whoosh/whoosh_1passada.ogg", tw(4, "vira"), 0.2],
    ["assets/sfx/memes/riser.ogg", round(t_dir - 1.9, 2), 0.3],
    ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", round(t_dir - 0.07, 2), 1.0],
    ["assets/sfx/3-pop-sounds/pop2.ogg", round(t_dir - 0.07, 2), 2.0], ["assets/sfx/pop-effect-sounds/p_4.ogg", round(t_dir - 0.07, 2), 1.4],
    ["assets/sfx/memes/certo.ogg", tw(6, "senha"), 0.5],
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", 21.4, 0.3], [E + "tum.wav", 23.3, 0.2],
    ["assets/sfx/80-cc0-creature-sfx/cute_02.ogg", tw(8, "pequeno"), 0.35], ["assets/sfx/memes/ohh.ogg", tw(8, "sabe"), 0.2],
    [E + "msg.wav", tw(9, "Manda"), 0.5], ["assets/sfx/memes/boing.ogg", tw(9, "qual"), 0.3],
]
CFG = m.monta(sfx=sfx, musica="viagem", silencios=[[round(t_dir - 0.32, 2), round(t_dir + 0.45, 2)]])
m.salva(CFG, WORK)
print("cenas:", len(m.cenas))
