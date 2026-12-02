"""Gera cenas.json do ep025 (C, efeito festa de coquetel) com o MOLDE do pilar C (kit2d/moldes/C.py): UMA festa de firma (lugar `festa_firma`) do começo ao fim.
Copiado do gen_cenas.py de 2026-12-01_C (sala de vó): trocam o lugar, os objetos, os textos e os tempos. Posições em px de MUNDO (1080x1920; y = apoio)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.C import Molde

WORK = HERE
TM = json.load(open(f"{WORK}/timing.json"))
m = Molde("festa_firma", TM)
tw, lin = m.tw, m.lin
PX, PY = 1080.0, 1920.0


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def T(c, id, s, sx, sy, em, **kw):
    return m.texto(c, id, s, sx, sy, em, **kw)


CHAO = 1540            # pés das pessoas (atrás da mesa do bufê, cujo fundo do tampo é y 1625)
MESA = 1706            # superfície do bufê
PELE = dict(pele="media")


def pessoa(c, id, wx, s=0.85, expr="neutro", acoes=None, wy=CHAO, **kw):
    d = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho_escuro", pele="media", roupa="#2F8F5B", calca="#2B3A67", expressao=expr)
    d.update(kw)
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, s * c.z, acoes=acoes or [], **d)


def marcos(c, wx=330, s=0.85, expr="neutro", acoes=None, **kw):
    d = dict(roupa="#2F8F5B", calca="#2B3A67", cabelo_cor="castanho_escuro", olhar="esq")
    d.update(kw)
    return pessoa(c, "marcos", wx, s, expr, acoes, **d)


def colega(c, id, wx, kind, s=0.85, expr="feliz", acoes=None, **kw):
    cfg = {"a": dict(cabelo="coque", cabelo_cor="preto", corpo="curvilineo", roupa="#E83E7C", calca="#3A3F55", pele="clara", olhar="dir"),
           "b": dict(cabelo="curto", cabelo_cor="loiro", roupa="#2A7DE1", calca="#3A3F55", pele="clara", olhar="esq"),
           "c": dict(cabelo="coque", cabelo_cor="ruivo", corpo="curvilineo", roupa="#FFC21A", calca="#2B2840", pele="escura", olhar="esq"),
           "d": dict(cabelo="curto", cabelo_cor="preto", roupa="#8E4FD6", calca="#2B3A67", pele="escura", olhar="dir")}[kind]
    cfg.update(kw)
    return pessoa(c, id, wx, s, expr, acoes, **cfg)


def pipo(c, wx, wy=MESA + 4, s=0.42, acoes=None, forma=None, olhar="esq"):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="mesa", sombra_larg=1.5)


def bufe(c, trav=True, refri=True, copo=True, presente=True, treme=0.0, trav_x=720, refri_x=150, copo_x=520, pres_x=930, trav_s=1.0):
    f = []
    if trav:
        f.append(O(c, "trav", "travessa", trav_x, MESA + 34, trav_s, plano="frente", sobre="mesa", treme=treme))
    if refri:
        f.append(O(c, "refri", "refri", refri_x, MESA + 40, 0.9, plano="frente", sobre="mesa", treme=treme))
    if copo:
        f.append(O(c, "copo", "copo", copo_x, MESA + 46, 0.8, plano="frente", sobre="mesa"))
    if presente:
        f.append(O(c, "pres", "presente", pres_x, MESA + 50, 0.9, plano="frente", sobre="mesa", cor="#2A7DE1"))
        f.append(O(c, "pres2", "presente", pres_x - 120, MESA + 54, 0.7, plano="frente", sobre="mesa", cor="#16A57A", fita="#FFFFFF"))
    return f


def caixa(c, wx=95):
    return O(c, "cx", "caixa_som", wx, CHAO + 8, 0.9)


def baloes(c, id, wx, wy, s, n=7, u=1.0, acoes=None):
    return O(c, id, "baloes_fala", wx, wy, s, parede=True, n=n, u=u, acoes=acoes or [], flutua="balões de fala desenhados (o barulho)")


def medidor(c, wx, wy, valor, s=0.8, acoes=None):
    return O(c, "med", "medidor_decibel", wx, wy, s, parede=True, valor=valor, acoes=acoes or [], flutua="medidor de decibel pendurado na parede")


def fitinha(c, id, wx, wy, vetor, u=1.0, acoes=None, s=1.0, ondas=True):
    return O(c, id, "fitinha_nome", wx, wy, s, parede=True, vetor=vetor, u=u, ondas=ondas, acoes=acoes or [], flutua="fitinha de som desenhada")


# ----- tempos
t_voce = tw(0, "você"); t_virou = tw(0, "virou")
dir_ = tw(5, "menos")

# =========================================================== S0 (0 - você): QUADRO 0, conflito sem som
c = m.cam(1.0, 0.5, 0.5)
t_fest = tw(0, "festa"); t_nome = tw(0, "nome")
m.cena(0, c, "Cochicharam seu nome do outro lado da festa (a fitinha MARCOS atravessa o barulho)", [
    caixa(c, 80),
    baloes(c, "b1", 160, 760, 0.62, 5), baloes(c, "b2", 560, 700, 0.55, 5), baloes(c, "b3", 360, 520, 0.5, 4),
    medidor(c, 940, 470, 0.65)], (
    [colega(c, "ca", 120, "a", expr="feliz", acoes=[dict(em=0.2, faz="expressao", para="charmoso")]),
     marcos(c, 335, acoes=[dict(em=0.01, faz="expressao", para="neutro"), dict(em=t_nome + 0.9, faz="expressao", para="surpreso"), dict(em=t_nome + 0.9, faz="soco", forca=0.06)]),
     colega(c, "cb", 570, "b", expr="feliz"),
     colega(c, "cc", 905, "c", expr="charmoso"), colega(c, "cd", 730, "d", expr="feliz", olhar="dir"),
     pipo(c, 600, acoes=[dict(em=0.3, faz="olha", para="dir"), dict(em=t_virou, faz="pula", altura=14)], olhar="dir")]),
    frente=bufe(c, treme=0.0) + [
        O(c, "mb", "mao_boca", 872, 1108, 0.9, parede=True, lado=-1, flutua="mão em concha na boca (cochicho)"),
        fitinha(c, "fit", 855, 1100, [-740, -50], u=0.0, acoes=[dict(em=t_nome - 0.2, faz="muda", prop="u", para=1.0, dur=1.2, curva="suave", som="whoosh", volume=0.25)])],
    textos=[T(c, "t1", "COMO ELE OUVIU ISSO?", 0.5, 0.125, 0.0, tam=60, som="pop")])

# =========================================================== S0b (você - virou): a cabeça vira
c = m.cam(1.35, 0.42, 0.56)
m.cena(t_voce, c, "e você virou: a fitinha entra na orelha dele e a cabeça vira", [
    caixa(c, 60), baloes(c, "b1", 200, 760, 0.62, 5), medidor(c, 840, 470, 0.7)], (
    [marcos(c, 335, acoes=[dict(em=t_voce, faz="muda", prop="olhar", para="dir"), dict(em=t_voce, faz="expressao", para="surpreso"), dict(em=t_voce, faz="soco", forca=0.08)],
            olhar="esq"),
     colega(c, "ca", 120, "a", expr="feliz"), colega(c, "cb", 570, "b", expr="feliz"), colega(c, "cc", 905, "c", expr="charmoso"),
     pipo(c, 610, acoes=[dict(em=t_voce, faz="olha", para="esq"), dict(em=t_virou, faz="pula", altura=14)], olhar="dir")]),
    frente=bufe(c) + [
        O(c, "vel", "onda_vento", 230, 1010, 0.7, parede=True, comp=120, n=3, cor="#FFFFFF", flutua="linhas de movimento da cabeça virando"),
        fitinha(c, "fit", 905, 1096, [-560, -40], u=1.0, ondas=False)],
    textos=[T(c, "t1", "COMO ELE OUVIU ISSO?", 0.5, 0.125, 0.0, tam=60, som=None)])

# =========================================================== S1 (No meio do barulhão): o barulho desenhado
c = m.cam(1.0, 0.5, 0.5)
t_bar = tw(1, "barulhão"); t_meio = tw(1, "meio")
m.cena(lin(1), c, "No meio do barulhão: balões de fala empilhados, caixa de som, brinde e medidor de decibel subindo", [
    caixa(c, 85), baloes(c, "b1", 150, 800, 0.8, 9, u=0.3, acoes=[dict(em=t_meio, faz="muda", prop="u", para=1.0, dur=1.0)]),
    baloes(c, "b2", 560, 720, 0.78, 9, u=0.3, acoes=[dict(em=t_meio + 0.2, faz="muda", prop="u", para=1.0, dur=1.0)]),
    baloes(c, "b3", 900, 800, 0.7, 7, u=0.3, acoes=[dict(em=t_meio + 0.4, faz="muda", prop="u", para=1.0, dur=1.0)]),
    medidor(c, 330, 330, 0.15, 1.0, acoes=[dict(em=lin(1), faz="muda", prop="valor", para=0.97, dur=1.1)])], (
    [marcos(c, 520, 0.62, acoes=[dict(em=0.0, faz="muda", prop="olhar", para="dir")], olhar="dir", wy=1440),
     colega(c, "ca", 300, "a", 0.7, "feliz", wy=1440), colega(c, "cc", 850, "c", 0.7, "feliz", wy=1440), colega(c, "cd", 700, "d", 0.7, "surpreso", wy=1440),
     pipo(c, 120, acoes=[dict(em=t_bar, faz="treme", dur=0.4, forca=3)], olhar="dir")]),
    frente=bufe(c, treme=1.0, trav_x=620, refri_x=260, copo_x=430, pres_x=900),
    textos=[T(c, "t1", "BARULHÃO!", 0.5, 0.125, t_bar, tam=70, som="pop2")])

# =========================================================== S2 (porteiro na orelha)
c = m.cam(1.1, 0.5, 0.56)
t_cer = tw(2, "cérebro"); t_port = tw(2, "porteiro"); t_or = tw(2, "orelha")
m.cena(lin(2), c, "É que o cérebro deixa um porteiro na orelha (balão: cabeça de lado, portinha na orelha, porteiro de guarda)", [
    caixa(c, 80),
    O(c, "bal", "portaria_cerebro", 470, 470, 0.68, parede=True, flutua="balão de pensamento desenhado", acoes=[dict(em=t_cer - 0.1, faz="entra", jeito="pop", som="pop2")])], (
    [marcos(c, 335, 0.85, "neutro", acoes=[dict(em=t_port, faz="expressao", para="nervoso")], olhar="dir"),
     colega(c, "ca", 120, "a", expr="feliz"), colega(c, "cc", 905, "c", expr="feliz"),
     pipo(c, 640, acoes=[dict(em=t_cer, faz="olha", para="esq"), dict(em=t_port, faz="pula", altura=14), dict(em=t_or, faz="sobrancelha", para=1.2)], olhar="esq")]),
    frente=bufe(c, trav_x=800, pres_x=940, copo_x=470),
    textos=[T(c, "t1", "PORTEIRO DO CÉREBRO", 0.5, 0.31, t_port - 0.1, tam=52, som="pop")])

# =========================================================== S3a (barra quase tudo)
c = m.cam(1.1, 0.5, 0.56)
t_barra = tw(3, "barra"); t_tudo = tw(3, "tudo"); t_nome2 = tw(3, "nome"); t_entrar = tw(3, "entrar"); t_deixa = tw(3, "deixa")
m.cena(lin(3), c, "Ele barra quase tudo: balão de fala, nota e brinde levam carimbo X do porteiro", [
    caixa(c, 80),
    O(c, "bal", "portaria_cerebro", 470, 470, 0.68, parede=True, u=0.0, entra=0.0, flutua="balão de pensamento desenhado",
      acoes=[dict(em=t_barra - 0.1, faz="muda", prop="u", para=1.0, dur=1.7, curva="linear", som="carimbo", volume=0.3)])], (
    [marcos(c, 335, 0.85, "neutro", olhar="dir"), colega(c, "ca", 120, "a", expr="feliz"), colega(c, "cc", 905, "c", expr="feliz"),
     pipo(c, 640, acoes=[dict(em=lin(3), faz="olha", para="esq"), dict(em=t_barra, faz="pula", altura=14), dict(em=t_tudo, faz="sobrancelha", para=1.2)], olhar="esq")]),
    frente=bufe(c, trav_x=800, pres_x=940, copo_x=300),
    textos=[T(c, "t1", "BARRA QUASE TUDO", 0.5, 0.31, t_barra - 0.05, tam=52, som="pop")])

# =========================================================== S3b (seu nome, ele deixa entrar)
m.cena(t_nome2, c, "Seu nome, ele deixa entrar: a cordinha cai e a fitinha MARCOS passa pela portinha da orelha", [
    caixa(c, 80),
    O(c, "bal", "portaria_cerebro", 470, 470, 0.68, parede=True, u=1.0, entra=0.0, flutua="balão de pensamento desenhado",
      acoes=[dict(em=t_deixa - 0.1, faz="muda", prop="entra", para=1.0, dur=1.2, curva="suave", som="tique", volume=0.35)])], (
    [marcos(c, 335, 0.85, "neutro", acoes=[dict(em=t_entrar, faz="expressao", para="surpreso")], olhar="dir"),
     colega(c, "ca", 120, "a", expr="feliz"), colega(c, "cc", 905, "c", expr="feliz"),
     pipo(c, 640, acoes=[dict(em=t_nome2, faz="olha", para="esq"), dict(em=t_entrar, faz="pula", altura=18)], olhar="esq")]),
    frente=bufe(c, trav_x=800, pres_x=940, copo_x=300),
    textos=[T(c, "t1", "O NOME ENTRA", 0.5, 0.31, t_nome2, tam=52, som="pop")])

# =========================================================== S4a (teste de fone) em 2 planos: corte aos ~14,3 s
t_teste = tw(4, "teste"); t_fone = tw(4, "fone"); t_ign = tw(4, "ignorar")
T_CORTE = 14.3


def s4a(em, c, primeira):
    u0 = 0.0 if (primeira or t_ign > T_CORTE) else 1.0
    ac = [dict(em=t_ign, faz="muda", prop="u", para=1.0, dur=1.0, curva="suave", som="whoosh" if primeira else None, volume=0.25)] if u0 == 0.0 else []
    m.cena(em, c, "Num teste, as pessoas tinham que ignorar uma voz no fone: Marcos com fone grande, conchas PRESTA ATENÇÃO / IGNORA", [
        caixa(c, 70)], (
        [marcos(c, 400, 0.95, "neutro", fone="#E8352A", olhar="camera"),
         colega(c, "ca", 120, "a", 0.8, "feliz"), colega(c, "cc", 905, "c", 0.8, "feliz"),
         pipo(c, 760 if primeira else 690, acoes=[dict(em=t_teste, faz="olha", para="esq"), dict(em=t_fone, faz="pula", altura=14)], olhar="esq")]),
        frente=bufe(c, trav_x=640, refri_x=170, copo_x=900, pres_x=1000) + [
            fitinha(c, "fit", 478, 1008, [160, -20], u=u0, ondas=False, acoes=ac)],
        textos=[T(c, "t1", "PRESTA ATENÇÃO", 0.21, 0.45, t_teste if primeira else 0.0, tam=34, som="pop" if primeira else None, cor="#FFFFFF"),
                T(c, "t2", "IGNORA", 0.76, 0.45, (t_ign - 0.2) if (primeira and u0 == 0.0) else 0.0, tam=40, som="pop" if primeira else None, cor="#FFD23F"),
                T(c, "t3", "TESTE COM FONE", 0.5, 0.125, t_teste if primeira else 0.0, tam=58, som=None)])


s4a(lin(4), m.cam(1.15, 0.45, 0.56), True)
s4a(T_CORTE, m.cam(1.4, 0.40, 0.62), False)

# =========================================================== S4b (1 em cada 3): bonequinhos grandes na mesa
c = m.cam(1.25, 0.5, 0.64)
t_terco = tw(4, "terço"); t_um = tw(4, "Um")
FX = [270, 490, 710]
bon = [pessoa(c, f"bn{k}", FX[k], 0.72, "neutro", wy=MESA + 4, sombra_larg=1.0, camada="topo", cabelo=["curto", "coque", "curto"][k],
              cabelo_cor=["preto", "loiro", "ruivo"][k], roupa=["#2A7DE1", "#E83E7C", "#FFC21A"][k], olhar="camera",
              acoes=([dict(em=t_terco + 0.05, faz="pula", altura=30), dict(em=t_terco + 0.05, faz="expressao", para="surpreso")] if k == 1 else [])) for k in range(3)]
m.cena(t_um, c, "Um terço escutou o próprio nome: 3 bonequinhos de pé na mesa do bufê entre os salgados, 1 levanta a mão com !", [], (
    bon + [pipo(c, 870, s=0.38, forma=None, acoes=[dict(em=t_um, faz="olha", para="esq")], olhar="esq")]),
    frente=[O(c, "trav", "travessa", 160, MESA + 40, 0.9, plano="frente", sobre="mesa"), O(c, "refri", "refri", 940, MESA + 44, 0.8, plano="frente", sobre="mesa"),
            O(c, "copo", "copo", 620, MESA + 48, 0.7, plano="frente", sobre="mesa"),
            O(c, "ex", "plaquinha", 490, MESA - 560, 0.5, parede=True, flutua="'!' acima do bonequinho que ouviu", texto="!", tam=70, cor="#FFD23F",
              acoes=[dict(em=t_terco + 0.05, faz="entra", jeito="pop", som="pop2")])],
    textos=[T(c, "t1", "1/3 OUVIU O NOME", 0.5, 0.125, t_um, tam=62, som="pop"), T(c, "t2", "1 EM CADA 3", 0.5, 0.30, t_terco, tam=56, cor="#FFFFFF", som="pop2")])

# =========================================================== S5a (memória de trabalho: duas mesinhas)
c = m.cam(1.0, 0.5, 0.5)
t_det = tw(5, "detalhe"); t_mem = tw(5, "memória")
AX, BX = 300, 740
m.cena(lin(5), c, "O detalhe: duas pessoas lado a lado, cada uma com a mesinha de trabalho no balão (a pequena lotada, a grande arrumada)", [
    caixa(c, 60),
    O(c, "balA", "balao_pens", AX + 20, 520, 0.55, parede=True, largura=700, altura=520, flutua="balão de pensamento desenhado", acoes=[dict(em=t_det, faz="entra", jeito="pop", som="pop2")]),
    O(c, "balB", "balao_pens", BX + 20, 520, 0.55, parede=True, largura=700, altura=520, flutua="balão de pensamento desenhado", acoes=[dict(em=t_det + 0.25, faz="entra", jeito="pop", som="pop2")]),
    O(c, "mesA", "mesinha_trabalho", AX + 10, 540, 0.8, parede=True, tam="p", caos=1.0, flutua="mesinha de trabalho desenhada no balão", acoes=[dict(em=t_det, faz="entra", jeito="pop")]),
    O(c, "mesB", "mesinha_trabalho", BX + 10, 540, 0.8, parede=True, tam="g", caos=0.0, flutua="mesinha de trabalho desenhada no balão", acoes=[dict(em=t_det + 0.25, faz="entra", jeito="pop")])], (
    [pessoa(c, "pa", AX, 0.85, "nervoso", cabelo="coque", cabelo_cor="preto", corpo="curvilineo", roupa="#E83E7C", olhar="camera"),
     pessoa(c, "pb", BX, 0.85, "feliz", cabelo="curto", cabelo_cor="loiro", roupa="#2A7DE1", olhar="camera"),
     pipo(c, 540, acoes=[dict(em=t_det, faz="olha", para="esq"), dict(em=tw(5, "mais"), faz="treme", dur=0.5, forca=4)], olhar="esq")]),
    frente=bufe(c, trav_x=720, refri_x=150, copo_x=470, pres_x=930),
    textos=[T(c, "t1", "MEMÓRIA DE TRABALHO", 0.5, 0.125, t_mem - 0.1, tam=56, som="pop")])

# =========================================================== S5b (estouro em "menos")
m.cena(dir_, c, "a Pipo ESTOURA em 'menos': confete e a paleta da festa esquenta; ela vira pipoca sentada na borda da travessa", [
    caixa(c, 60),
    O(c, "balA", "balao_pens", AX + 20, 520, 0.55, parede=True, largura=700, altura=520, flutua="balão de pensamento desenhado"),
    O(c, "balB", "balao_pens", BX + 20, 520, 0.55, parede=True, largura=700, altura=520, flutua="balão de pensamento desenhado"),
    O(c, "mesA", "mesinha_trabalho", AX + 10, 540, 0.8, parede=True, tam="p", caos=1.0, flutua="mesinha de trabalho desenhada no balão"),
    O(c, "mesB", "mesinha_trabalho", BX + 10, 540, 0.8, parede=True, tam="g", caos=0.0, flutua="mesinha de trabalho desenhada no balão")], (
    [pessoa(c, "pa", AX, 0.85, "nervoso", cabelo="coque", cabelo_cor="preto", corpo="curvilineo", roupa="#E83E7C", olhar="camera"),
     pessoa(c, "pb", BX, 0.85, "feliz", cabelo="curto", cabelo_cor="loiro", roupa="#2A7DE1", olhar="camera"),
     pipo(c, 480, forma="pipoca", s=0.46, acoes=[dict(em=dir_, faz="estoura", som="estouro", volume=1.0), dict(em=dir_ + 0.5, faz="pula", altura=22)], olhar="esq")]),
    frente=bufe(c, trav_x=720, refri_x=150, copo_x=470, pres_x=930),
    textos=[T(c, "t1", "MEMÓRIA DE TRABALHO", 0.5, 0.125, dir_ - 0.3, tam=56, som=None)],
    paleta="rosa", acoes=[dict(em=dir_, faz="flash", dur=0.22), dict(em=dir_, faz="soco", forca=0.10), dict(em=dir_, faz="treme", dur=0.3, forca=14)])

# =========================================================== S6 (65% contra 20%)
c = m.cam(1.0, 0.5, 0.5)
t_ses = tw(6, "Sessenta"); t_cont = tw(6, "contra"); t_vin = tw(6, "vinte")
m.cena(lin(6), c, "Sessenta e cinco por cento, contra vinte: a fitinha chega nas duas; a da mesinha pequena vira (65%), a da grande segue conversando (20%)", [
    caixa(c, 60),
    O(c, "balA", "balao_pens", AX + 20, 520, 0.5, parede=True, largura=700, altura=520, flutua="balão de pensamento desenhado"),
    O(c, "balB", "balao_pens", BX + 20, 520, 0.5, parede=True, largura=700, altura=520, flutua="balão de pensamento desenhado"),
    O(c, "mesA", "mesinha_trabalho", AX + 10, 535, 0.72, parede=True, tam="p", caos=1.0, flutua="mesinha de trabalho desenhada no balão"),
    O(c, "mesB", "mesinha_trabalho", BX + 10, 535, 0.72, parede=True, tam="g", caos=0.0, flutua="mesinha de trabalho desenhada no balão"),
    ], (
    [pessoa(c, "pa", AX, 0.85, "surpreso", cabelo="coque", cabelo_cor="preto", corpo="curvilineo", roupa="#E83E7C", olhar="dir",
            acoes=[dict(em=t_ses, faz="muda", prop="olhar", para="esq"), dict(em=t_ses, faz="soco", forca=0.08)]),
     pessoa(c, "pb", BX, 0.85, "feliz", cabelo="curto", cabelo_cor="loiro", roupa="#2A7DE1", olhar="camera"),
     pipo(c, 530, forma="pipoca", s=0.40, acoes=[dict(em=t_ses, faz="olha", para="esq"), dict(em=t_vin, faz="olha", para="dir")], olhar="esq")]),
    frente=bufe(c, trav_x=720, refri_x=150, copo_x=470, pres_x=930) + [
        O(c, "pl1", "plaquinha", AX - 90, MESA + 10, 1.25, plano="frente", sobre="mesa", texto="65%", tam=64, cor="#FFD23F", acoes=[dict(em=t_ses, faz="entra", jeito="pop", som="pop2")]),
        O(c, "pl2", "plaquinha", BX + 90, MESA + 10, 1.25, plano="frente", sobre="mesa", texto="20%", tam=64, cor="#CFEFFF", acoes=[dict(em=t_vin - 0.1, faz="entra", jeito="pop", som="pop2")]),
        fitinha(c, "fit", 905, 1000, [-520, -45], u=0.0, acoes=[dict(em=t_ses - 0.3, faz="muda", prop="u", para=1.0, dur=0.9, curva="suave", som="whoosh", volume=0.25)])],
    textos=[T(c, "t1", "65% x 20%", 0.5, 0.125, t_ses, tam=78, som="pop"),
            T(c, "t2", "Conway, Cowan e Bunting, 2001", 0.5, 0.195, t_ses + 0.2, tam=30, cor="#FFFFFF", som=None)])

# =========================================================== S7a (não é superpoder)
c = m.cam(1.2, 0.4, 0.55)
t_ouseja = tw(7, "seja"); t_sup = tw(7, "superpoder")
m.cena(lin(7), c, "Virar pro seu nome não é superpoder: a capa de herói nas costas dele cai murcha no chão", [
    caixa(c, 60),
    O(c, "capa", "capa_heroi", 300, CHAO + 22, 1.15, u=0.0, flutua="capa de herói no ar que cai murcha (queda)", acoes=[dict(em=t_sup - 0.1, faz="muda", prop="u", para=1.0, dur=0.9, curva="suave", som="queda", volume=0.3)])], (
    [marcos(c, 400, 0.88, "neutro", acoes=[dict(em=t_sup, faz="expressao", para="nervoso")], olhar="esq"),
     colega(c, "cc", 800, "c", 0.85, "feliz"),
     pipo(c, 700, forma="pipoca", s=0.46, acoes=[dict(em=t_ouseja, faz="olha", para="esq"), dict(em=t_sup, faz="pula", altura=16)], olhar="esq")]),
    frente=bufe(c, trav_x=640, refri_x=120, copo_x=330, pres_x=990),
    textos=[T(c, "t1", "NÃO É SUPERPODER", 0.5, 0.125, tw(7, "virar"), tam=56, som="pop")])

# =========================================================== S7b (foco vazando)
c = m.cam(1.1, 0.5, 0.56)
t_foco = tw(7, "foco"); t_vaz = tw(7, "vazando")
m.cena(tw(7, "É", 2), c, "É o foco vazando: o balão-pensamento com a mesinha dele pingando papéis pela orelha que virou", [
    caixa(c, 80),
    O(c, "bal", "balao_pens", 450, 470, 0.7, parede=True, largura=700, altura=520, flutua="balão de pensamento desenhado", acoes=[dict(em=t_foco - 0.1, faz="entra", jeito="pop", som="pop2")]),
    O(c, "mes", "mesinha_trabalho", 450, 495, 0.95, parede=True, tam="p", caos=1.0, escorre=0.0, flutua="mesinha de trabalho desenhada no balão",
      acoes=[dict(em=t_foco, faz="muda", prop="escorre", para=1.0, dur=1.0, curva="suave", som="slide", volume=0.3)])], (
    [marcos(c, 335, 0.85, "assustado", olhar="dir"), colega(c, "ca", 120, "a", expr="feliz"), colega(c, "cc", 905, "c", expr="feliz"),
     pipo(c, 520, forma="pipoca", s=0.46, acoes=[dict(em=t_foco, faz="olha", para="esq"), dict(em=t_vaz, faz="pula", altura=18)], olhar="esq")]),
    frente=bufe(c, trav_x=800, pres_x=940, copo_x=640),
    textos=[T(c, "t1", "FOCO VAZANDO", 0.5, 0.31, t_foco - 0.05, tam=60, cor="#FF5A3C", som="pop2")])

# =========================================================== S8 FINAL LIMPO em 2 planos (zoom lento + tremor), bufê na frente, Marcos com chão
t_man = tw(8, "Manda"); t_vira = tw(8, "vira"); t_hora = tw(8, "hora")
T_F2 = 33.0
for em, zz, cxx, cyy, prim in ((lin(8), 1.25, 0.36, 0.60, True), (T_F2, 1.3, 0.34, 0.64, False)):
    c = m.cam(zz, cxx, cyy)
    m.cena(em, c, "FINAL LIMPO: Marcos de cabeça virada com a fitinha MARCOS entrando na orelha, a festa desfocada atrás e o bufê na frente; a Pipo parada na mesa", [], (
        [marcos(c, 330, 0.9, "surpreso", olhar="dir", rot=-7, acoes=[dict(em=em, faz="treme", dur=2.0, forca=2)]),
         pipo(c, 600, s=0.34, forma="pipoca", acoes=[dict(em=t_vira, faz="olha", para="esq")], olhar="esq")]),
        frente=bufe(c, trav_x=700, refri_x=130, copo_x=500, pres_x=930) + [fitinha(c, "fit", 640, 1000, [-400, 30], u=1.0, ondas=False)],
        textos=[T(c, "t1", "VOCÊ VIRA NA HORA?", 0.5, 0.125, lin(8) + 0.3 if prim else 0.0, tam=62, cor="#FFD23F", som="pop2" if prim else None)],
        desfoque=0.3, escuro=0.25, **({} if prim else {}))

for e in m.valida(aviso=True):
    print("VALIDA:", e)

E = "assets/sfx/escritorio-cc0/"
SF = "assets/sfx/100-cc0-sfx-2/"
sfx = [
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", t_voce - 0.1, 0.35], ["assets/sfx/80-cc0-creature-sfx/cute_03.ogg", t_voce, 0.3],
    ["assets/sfx/memes/ohh.ogg", tw(1, "meio"), 0.12], [SF + "sfx100v2_door_02.ogg", tw(2, "porteiro"), 0.3],
    [SF + "sfx100v2_hit_02.ogg", tw(3, "quase"), 0.3], ["assets/sfx/memes/certo.ogg", tw(3, "deixa"), 0.4],
    ["assets/sfx/3-pop-sounds/3pops.ogg", tw(4, "Um"), 0.35], ["assets/sfx/memes/boing.ogg", tw(4, "terço"), 0.3],
    ["assets/sfx/memes/riser.ogg", round(dir_ - 1.9, 2), 0.3],
    ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", round(dir_ - 0.07, 2), 1.0],
    ["assets/sfx/3-pop-sounds/pop2.ogg", round(dir_ - 0.07, 2), 2.0], ["assets/sfx/pop-effect-sounds/p_4.ogg", round(dir_ - 0.07, 2), 1.4],
    ["assets/sfx/memes/dundun.ogg", tw(6, "contra"), 0.25], ["assets/sfx/memes/apito_desce.ogg", tw(7, "superpoder"), 0.3],
    [E + "msg.wav", tw(8, "Manda"), 0.4], ["assets/sfx/80-cc0-creature-sfx/cute_02.ogg", tw(8, "vira"), 0.3],
]
CFG = m.monta(sfx=sfx, musica="viagem", silencios=[[round(dir_ - 0.32, 2), round(dir_ + 0.45, 2)]])
m.salva(CFG, WORK)
_p = f"{WORK}/cenas.json"; _d = json.load(open(_p))
for _c in _d["cenas"]:
    if _c["em"] >= lin(8) - 0.01:
        _c["deriva"] = 0.05   # zoom lento no final (movimento)
json.dump(_d, open(_p, "w"), ensure_ascii=False, indent=1)
print("cenas:", len(m.cenas))
