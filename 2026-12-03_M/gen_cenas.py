"""cenas.json do 2026-12-03_M (uva-passa no arroz) com o MOLDE do pilar M: UMA cozinha à noite, em LOOP (os últimos quadros repetem o quadro 0).
Mundo em px de 1080x1920; sobreposições (balão, passa voando) em TELA."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
import moldes.M as MM
from moldes.M import MoldeM, PISO_MAE
MM.PISO_FRENTE = 1522     # Pipo um pouco mais à frente no piso: rosto inteiro abaixo da faixa da legenda

TM = json.load(open(f"{HERE}/timing.json"))
m = MoldeM(TM)
tw, lin = m.tw, m.lin
AX, VX, TRX, PRX, S_ = 430, 800, 665, 492, 1.15
TOPO = 0.598


def loc(pessoa_x, wx, wy):
    """Mundo -> coordenadas locais do humano (alvo da mão)."""
    return [round((wx - pessoa_x) / S_), round((wy - (PISO_MAE - 338 * S_)) / S_)]


def humano(c, id, wx, expr, acoes=None, **kw):
    sx, sy = m.at(c, wx, PISO_MAE)
    return m.humano(c, id, sx, sy, S_ * c.z, acoes=acoes or [], sobre="piso_atras", expressao=expr, **kw)


def adulto(c, expr, acoes=None, wx=AX, **kw):
    kw.setdefault("mao_e", loc(wx, wx - 88, 1070))     # a outra mão apoiada no balcão
    return humano(c, "adulto", wx, expr, acoes, idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="media", roupa="#E0653A", **kw)


def vo(c, expr, acoes=None, wx=VX, **kw):
    return humano(c, "vo", wx, expr, acoes, idade="idoso", corpo="medio", cabelo="coque", cabelo_cor="grisalho", pele="media", roupa="#8E4FD6", avental=True, **kw)


def ov(c, id, tipo, sx, sy, s, motivo, **kw):
    return m.obj(c, id, tipo, sx, sy, s, plano="frente", parede=True, flutua=motivo, **kw)


def pisca(c):
    return m.O(c, "pisca", "pisca_fio", 610, 520, 0.8, parede=True, flutua="fio pendurado na parede")


def travessa(c, **kw):
    return m.O(c, "trav", "travessa_arroz", TRX, 1106, 0.9, plano="frente", sobre="balcao", **kw)


def prato(c, n=0, wx=PRX, **kw):
    return m.O(c, "prato", "prato_monte", wx, 1110, 0.85, plano="frente", sobre="balcao", n=n, **kw)


def pipo(c, wx, acoes=None, forma=None, s=0.5, **kw):
    kw.setdefault("olhar", "camera"); kw.setdefault("boca", "o")
    return m.pipo_piso(c, wx, s, acoes=acoes or [], forma=forma, palpebra=0.05, sobrancelha=1.0, **{k: v for k, v in kw.items()})


def T(c, id, s, sy, em, tam, cor="#FFD23F", sx=0.5, som="pop2", fixo=False):
    el = m.T(c, id, s, sx, sy, em, tam=tam, cor=cor, som=None if fixo else som)
    if fixo:
        el["acoes"] = []
    return el


def cam0():
    return m.cam_balcao(1.55, 610 / 1080, topo=TOPO)


def abertura(em, acoes_ad=(), acoes_pipo=(), acoes_cam=None, liga=""):
    """Composição do quadro 0 (usada também nos últimos quadros, para o loop)."""
    c = cam0()
    m.cena(em, c, liga, [pisca(c)], [
        adulto(c, "bravo", list(acoes_ad), mao_d=[loc(AX, 550, 940), loc(AX, 550, 940)], k_d=0.0, item_d="garfo", olhar="camera"),
        vo(c, "feliz", mao_e=loc(VX, 700, 965), item_e="colher", vai_e=[7, 0, 0.9], olhar="esq"),
        pipo(c, 800, list(acoes_pipo), segura="passa")],
        frente=[travessa(c), prato(c, 0)],
        textos=[T(c, "t0", "NÃO É PIRRAÇA", 0.115, 0, 100, cor="#FF5A6E", fixo=True)], acoes=acoes_cam)


# ---- S0 (quadro 0)
t_nao, t_passa, t_irr = tw(0, "não"), tw(0, "passa"), tw(0, "irritar")
abertura(0, liga="Sua vó não pôs passa no arroz pra te irritar (adulto indignado com a passa no garfo; a vó com a colher na travessa)",
         acoes_ad=[dict(em=t_passa, faz="muda", prop="k_d", para=1.0, dur=0.25), dict(em=t_irr, faz="expressao", para="surpreso"), dict(em=t_irr, faz="treme", dur=0.35, forca=5)],
         acoes_pipo=[dict(em=t_nao, faz="squash", forca=0.12), dict(em=t_irr, faz="squash", forca=0.14)],
         acoes_cam=[dict(em=t_passa, faz="soco", forca=0.02)])

# ---- S1 (Ela pôs fartura): close na vó despejando
t_f = tw(1, "fartura")
c = m.cam_balcao(1.9, 690 / 1080, topo=0.66)
m.cena(lin(1) - 0.08, c, "Ela pôs fartura (a vó vira uma tigela cheia de passas na travessa)", [pisca(c)], [
    vo(c, "feliz", [dict(em=t_f, faz="expressao", para="apaixonado")], wx=765, mao_e=loc(765, 668, 915), item_e="tigela", vai_e=[0, 5, 2.2], olhar="camera"),
    m.pipo(c, m.at(c, 850, 0)[0], 0.975, 0.4 * c.z, acoes=[dict(em=t_f, faz="pula", altura=14)], olhar="esq", sobre="piso_frente", sombra_larg=1.4, palpebra=0.05, sobrancelha=1.0, boca="sorriso", segura="passa")],
    frente=[travessa(c, chuva=1, brilho_f=0, acoes=[dict(em=t_f, faz="muda", prop="brilho_f", para=1.0, dur=0.1, som="pop", volume=0.3)])],
    textos=[T(c, "t1", "É FARTURA", 0.112, t_f - 0.25, 100)])


# ---- S2 (Roma): balão em cima da cozinha; Pipo carrega um cacho
def balao(c, fase, acoes=None, **kw):
    return ov(c, "balao", "balao_roma", 0.5, 0.325, 0.93, "balão de lembrança saindo da travessa", fase=fase, acoes=acoes or [], **kw)


t_sec, t_uva, t_ver, t_pra, t_comer, t_inv = tw(2, "secavam"), tw(2, "uva"), tw(2, "verão"), tw(2, "pra"), tw(2, "comer"), tw(2, "inverno")
c = m.cam_balcao(1.4, 0.5, topo=0.64)
m.cena(lin(2) - 0.08, c, "Na Roma antiga, secavam uva no verão (balão: cachos secando ao sol, coluna romana; Pipo carrega um cacho)", [], [
    pipo(c, 360, [dict(em=lin(2), faz="move", para=[0.5 + (470 / 1080 - 0.5) * 1.0, m.pipo_piso(c, 470, 0.55)["y"]], dur=1.8), dict(em=t_ver, faz="pula", altura=16)], s=0.55, segura="cacho", boca="sorriso")],
    frente=[balao(c, "verao", [dict(em=t_sec, faz="muda", prop="seca", para=1.0, dur=1.2, curva="linear")], seca=0.0), travessa(c)],
    textos=[T(c, "t1", "ROMA ANTIGA", 0.115, lin(2), 84), T(c, "t2", "VERÃO: SECA A UVA", 0.545, t_sec, 62, cor="#FFFFFF")])
c = m.cam_balcao(1.4, 0.5, topo=0.64)
m.cena(t_pra - 0.05, c, "pra ter o que comer no inverno (balão: neve na janela e potes de passas guardados)", [], [
    pipo(c, 470, [dict(em=t_comer, faz="pula", altura=22), dict(em=t_inv, faz="treme", dur=0.5, forca=7)], s=0.55, segura="cacho")],
    frente=[balao(c, "inverno"), travessa(c)],
    textos=[T(c, "t1", "ROMA ANTIGA", 0.115, t_pra - 0.05, 84, fixo=True), T(c, "t2", "INVERNO: TEM COMIDA", 0.545, t_comer, 62, cor="#BFE3FF")])

# ---- S3 (aqui não falta): mesa romana farta; Pipo estoura
t_mesa, t_aqui, t_n, t_falta = tw(3, "mesa"), tw(3, "aqui"), tw(3, "não"), tw(3, "falta")
c = m.cam_balcao(1.4, 0.5, topo=0.64)
m.cena(lin(3) - 0.08, c, "Passa na mesa queria dizer: aqui não falta (balão: mesa romana cheia com pote de passas; Pipo estoura)", [], [
    pipo(c, 540, [dict(em=t_mesa, faz="pula", altura=16), dict(em=t_n, faz="estoura", som="estouro", volume=0.5), dict(em=t_falta + 0.3, faz="pula", altura=26)], s=0.55, boca="sorriso")],
    frente=[balao(c, "mesa"), travessa(c)],
    textos=[T(c, "t1", "PASSA NA MESA =", 0.115, t_mesa, 76), T(c, "t2", "AQUI NÃO FALTA", 0.545, t_aqui, 80, cor="#52E0A1")],
    acoes=[dict(em=t_n, faz="soco", forca=0.07)])

# ---- S4a (O inverno ficou lá): calor na cozinha; o inverno vira um balãozinho lá no alto
t_ficou, t_la = tw(4, "ficou"), tw(4, "lá")
c = m.cam_balcao(1.4, 0.5, topo=0.632)


def calor(c, abanando=True, **kw):
    return adulto(c, "nervoso", mao_d=loc(420, 565, 925), item_d="abanador", suor=True, wx=420, **kw)


def folhinha(c, acoes=None):
    return m.O(c, "folha", "folhinha", 775, 700, 0.95, parede=True, flutua="pendurada na parede", acoes=acoes or [])


def vent(c):
    return m.O(c, "vent", "ventilador_mesa", 835, 1106, 0.9, plano="frente", sobre="balcao")


m.cena(lin(4) - 0.1, c, "O inverno ficou lá (o inverno de Roma encolhe e fica para trás; na cozinha, ventilador, calor e DEZEMBRO)", [pisca(c), folhinha(c)],
       [calor(c), pipo(c, 760, [dict(em=t_la, faz="pula", altura=18)], forma="pipoca", boca="sorriso", olhar="esq")],
       frente=[travessa(c), vent(c),
               ov(c, "balao", "balao_roma", 0.18, 0.095, 0.28, "lembrança de Roma indo embora", fase="inverno",
                  acoes=[dict(em=t_ficou - 0.1, faz="escala", para=round(0.001 / c.z, 4), dur=0.9), dict(em=t_ficou - 0.1, faz="move", para=list(c.mundo(0.06, 0.05)), dur=0.9, som="apito_desce", volume=0.25)])],
       textos=[T(c, "t1", "O INVERNO FICOU LÁ", 0.19, lin(4), 70, cor="#BFE3FF")])

# ---- S4b (a passa veio parar no seu calor de dezembro): a passa viaja até a travessa
t_a, t_veio, t_parar, t_calor, t_dez = tw(4, "A"), tw(4, "veio"), tw(4, "parar"), tw(4, "calor"), tw(4, "dezembro")
c = m.cam_balcao(1.4, 0.5, topo=0.632)
dest = m.at(c, TRX, 1030)
voa = ov(c, "voa", "passa_solta", 0.1, 0.16, 1.5, "a passa viajando do passado até a travessa", rastro=1,
         acoes=[dict(em=t_veio - 0.2, faz="move", para=list(c.mundo(0.52, 0.2)), dur=0.55),
                dict(em=t_parar + 0.15, faz="move", para=list(c.mundo(*dest)), dur=0.6, som="pop", volume=0.3),
                dict(em=t_calor, faz="muda", prop="rastro", para=0.0, dur=0.05)])
m.cena(t_a - 0.08, c, "A passa veio parar no seu calor de dezembro (a passa cai na travessa; calendário DEZEMBRO, ventilador ligado, adulto suando)", [pisca(c), folhinha(c)],
       [calor(c, acoes=[dict(em=t_calor, faz="expressao", para="assustado")]), pipo(c, 760, [dict(em=t_dez, faz="pula", altura=20)], forma="pipoca", olhar="esq")],
       frente=[travessa(c), vent(c), voa],
       textos=[T(c, "t1", "NO CALOR DE DEZEMBRO", 0.165, t_calor, 70, cor="#FF8A5E"),
               T(c, "fonte", "Fontes: TudoGostoso e Diário do Pará", 0.105, t_a - 0.08, 34, cor="#C9D2FF", fixo=True)],
       acoes=[dict(em=t_dez, faz="soco", forca=0.02)])

# ---- S5 (antes de catar uma por uma, lembra): mesmo enquadramento do quadro 0
t_antes, t_catar, t_uma, t_por, t_uma2, t_lembra = tw(5, "antes"), tw(5, "catar"), tw(5, "uma"), tw(5, "por"), tw(5, "uma", 2), tw(5, "lembra")
c = cam0()
caminho = [loc(AX, 560, 962), loc(AX, 500, 975), loc(AX, 545, 940)]   # travessa -> montinho -> mão parada no ar
mv = []
n_ac = []
t = lin(5) + 0.05
for k, (ida, volta) in enumerate(((lin(5) + 0.15, t_antes), (t_antes + 0.28, t_catar), (t_catar + 0.25, t_uma), (t_uma + 0.2, t_por), (t_por + 0.2, t_uma2))):
    mv += [dict(em=ida, faz="muda", prop="k_d", para=1.0, dur=0.18), dict(em=volta + 0.05, faz="muda", prop="k_d", para=0.0, dur=0.15)]
    n_ac.append(dict(em=ida + 0.18, faz="muda", prop="n", para=float(k + 2), dur=0.02, som="pop", volume=0.2))
mv += [dict(em=t_lembra - 0.2, faz="muda", prop="k_d", para=2.0, dur=0.3), dict(em=t_lembra, faz="expressao", para="surpreso")]
m.cena(lin(5) - 0.1, c, "Então, antes de catar uma por uma, lembra (o adulto faz montinho de passas no canto do prato e para a mão no ar; a vó olha)", [pisca(c)], [
    adulto(c, "nervoso", mv, mao_d=caminho, k_d=0.0, item_d="passa", olhar="esq"),
    vo(c, "neutro", [dict(em=t_lembra, faz="expressao", para="feliz")], mao_e=loc(VX, 700, 965), item_e="colher", olhar="esq"),
    pipo(c, 800, [dict(em=t_uma2, faz="pula", altura=16)], forma="pipoca", olhar="esq")],
    frente=[travessa(c), prato(c, 1, acoes=n_ac)],
    textos=[T(c, "t1", "CATANDO UMA POR UMA", 0.112, t_catar, 64, cor="#FFFFFF"),
            T(c, "t2", "TIME PASSA OU SEM?", 0.185, 16.8, 76)])

# ---- LOOP: os últimos quadros são o quadro 0
FIM = round(TM["total"], 3)
abertura(FIM - 0.13, liga="emenda no quadro 0: Sua vó não pôs passa no arroz pra te irritar")

A = "assets/sfx/"
sfx = [
    [A + "3-pop-sounds/pop2.ogg", t_passa, 0.35],
    [A + "air-whoosh/whoosh_1passada.ogg", lin(2) - 0.15, 0.25], [A + "air-whoosh/whoosh_1passada.ogg", t_pra - 0.1, 0.2],
    [A + "memes/certo.ogg", t_falta + 0.15, 0.25],
    [A + "3-pop-sounds/pop3.ogg", t_parar + 0.75, 0.4],
    [A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", t_a - 0.08, 0.5],
]
CFG = m.monta(sfx=sfx, musica="percussao", silencios=[], musica_ganho=1.2, cauda=0.0)
for e in m.valida(aviso=True):
    print("VALIDA:", e)
m.salva(CFG, HERE)
print("cenas:", len(m.cenas))
