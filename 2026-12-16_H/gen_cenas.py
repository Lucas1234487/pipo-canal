"""cenas.json do 2026-12-16_H (Tregua de Natal de 1914: 'jogo' ou pelada?), estilo misto, lugares da biblioteca: floresta (com geada: opcao `geada`, `hora`), sala_natal e escrivaninha.
Derivado de decupagem.json T1..T16 = cenas 0..15, REANCORADO no timing.json EN real (corte 0,1 s antes de cada fala). Posicoes em px de MUNDO (1080x1920); y = apoio (pes/base).
Sem arma, sem combate, sem corpo, sem cruz. Adereços novos pequenos em kit2d/tregua_h.py (teste em kit2d/testes/tregua_h).
atalhos: (1) o motor nao tem as poses 'chutando', 'pulando_bola', 'aperto_de_mao', 'oferecendo', 'sentado_garfo_erguido': viram correndo/comemorando/em_pe com mao_d/mao_e e o garfo do kit;
(2) Jake fica de pe atras da mesa da ceia (tampo na altura do quadril) em vez de sentado; (3) Pipo anda por pulinhos e movimento, sem pose de 'andando'; (4) cantores e multidao sao silhuetas
(soldados_miudos) e o 'coro_distante'/'torcida' ficam sem som; (5) abajur da escrivaninha omitido. Quando melhorar: poses de chute e aperto de mao no humano2; som de coro no kit."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
from moldes.C import Molde
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
B = [t["inicio"] for t in TR] + [TR[-1]["fim"]]
FIM = B[-1]
MC.LUGARES["tregua"] = dict(cenario="floresta", luz="noite", paleta="noite", extras={}, chao_y=1000,
                            descricao="orla do bosque com geada (floresta), sala de Natal (sala_natal) e escrivaninha da biblioteca (misto_cen)",
                            superficies={"piso": 0, "mesa": 0, "tampo": 0})
m = Molde("tregua", TM)
m.usa_decupagem(DEC)
tw = m.tw
PX, PY = 1080.0, 1920.0
E_H = D.escala_motor(1.0, "frente", "humano")
E_P = D.escala_motor(0.27, "frente", "pipo")
FEET, PFEET = 1690, 1785           # pes dos soldados e da Pipo na geada (0,88 e 0,93 da altura)
MESA_Y = 1130                      # tampo da mesa da ceia (sala_natal)
AMAR = "#FFD23F"                   # texto amarelo sobre noite/sala; CORAL sobre dia claro
CORAL = "#F05D4E"

TOM = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#8A7A4A", calca="#5A4A38", sapato="#2B1D16", manga="longa", bone="#8A6A47")
FRI = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="loiro", pele="clara", roupa="#5A6A7A", calca="#3A4048", sapato="#1B1720", manga="longa", bone="#4A5560")
JAK = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#B8323A", calca="#2B3A67", sapato="#2B1D16", manga="longa")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="fundo", **kw):
    """Objeto apoiado (base em wx, wy), escala MUNDO s."""
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def F(c, id, tipo, wx, wy, s=1.0, plano="frente", motivo="solto no ar / na mesa", **kw):
    """Objeto sem apoio no chao: (wx, wy) = CENTRO do desenho."""
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, parede=True, flutua=motivo, **kw)


def mao(wx, wy, fx, fy):
    """Ponto de mundo -> coordenada local da mao (origem no quadril do humano, escala E_H)."""
    return [round((wx - fx) / E_H), round((wy - (fy - 338 * E_H)) / E_H)]


def hum(c, id, perfil, wx, wy=FEET, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, E_H * c.z, acoes=acoes or [], permite_sobre_rosto=True, **dict(perfil, **kw))


def pipo(c, wx, wy=PFEET, forma=None, olhar="dir", acoes=None, sobre="piso", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("acessorio", "gorro_lofi")
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def T(c, id, s, em, sy=0.15, tam=54, sai=None, cor=AMAR, sx=0.5, **kw):
    d = m.texto(c, id, s, sx, sy, em, tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy; d["_sx"] = sx
    return d


def cam_de(i, de, pa=None):
    de = dict(zip(("zoom", "x", "y"), de)); pa = dict(zip(("zoom", "x", "y"), pa)) if pa else dict(de)
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, lugar, fundo, pers, frente, tx, **kw):
    tr = TR[i]; t0 = B[i]; d = round(B[i + 1] - t0, 2)
    ac = []
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac = [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(e["_sx"], e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None); e.pop("_sx", None)
    kw.update(LUG[lugar])
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, acoes=ac or None, **kw)


LUG = {
    "noite": dict(cenario="floresta", luz="noite", geada=True, hora="noite"),
    "amanhecer": dict(cenario="floresta", luz="dia", geada=True, hora="amanhecer"),
    "dia": dict(cenario="floresta", luz="dia", geada=True, hora="dia"),
    "sala": dict(cenario="sala_natal", luz="noite"),
    "mesa": dict(cenario="escrivaninha", luz="dia"),
}


def pula(t, alt=14): return dict(em=round(t, 2), faz="pula", altura=alt)


def mvh(wx, wy, t0, dur):
    """move de humano: x,y do desenho = pes (wx, wy) em fracao do mundo, y do quadril = pes - 338 * escala."""
    return dict(em=round(t0, 2), faz="move", para=[round(wx / PX, 4), round(wy / PY - 338 * E_H / PY, 4)], dur=round(dur, 2))


def mvp(wx, wy, t0, dur, forma=False):
    return dict(em=round(t0, 2), faz="move", para=[round(wx / PX, 4), round(wy / PY - (200 if forma else 285) * E_P / PY, 4)], dur=round(dur, 2))


def mvo(wx, wy, t0, dur):
    """move de objeto com base y local 0 (bola, bone, lanterna) ou de objeto solto (centro)."""
    return dict(em=round(t0, 2), faz="move", para=[round(wx / PX, 4), round(wy / PY, 4)], dur=round(dur, 2))


def luzes(c, id="luzes", acesas=1.0, cy=1075, n=11, acoes=None, **kw):
    return O(c, id, "fileira_luzes", 540, cy, 1.0, "fundo", largura=1500, n=n, acesas=acesas, altura=150, sombra=False, acoes=acoes or [], **kw)


def bola(c, id, wx, wy, s=1.0, ar=False, acoes=None, **kw):
    if ar:
        return F(c, id, "bola_couro", wx, wy - 38 * s, s, motivo="no ar, chutada", acoes=acoes or [], **kw)
    return O(c, id, "bola_couro", wx, wy, s, "frente", acoes=acoes or [], sombra=True, **kw)


def travas(c):
    return [O(c, "bone_a", "bone_chao", 410, 1800, 0.95, "frente", modelo="la", sombra=False),
            O(c, "bone_b", "bone_chao", 670, 1800, 0.95, "frente", modelo="quepe", sombra=False)]


# ---- T1 quadro 0: Tommy e Fritz na bola, Pipo espia atras do toco
i = 0
c, pa, de = cam_de(i, (1.3, 0.5, 0.62), (1.4, 0.5, 0.64))
fundo = [luzes(c)]
pers = [hum(c, "tommy", TOM, 330, pose="correndo", expressao="gargalhada", olhar="dir", acoes=[pula(B[i] + 0.1, 30)]),
        hum(c, "fritz", FRI, 750, pose="comemorando", expressao="gargalhada", olhar="esq", acoes=[pula(B[i] + 0.2, 20)]),
        pipo(c, 290, 1790, olhar="dir", sobrancelha=-0.3, boca="reta", acoes=[dict(em=round(B[i] + 0.4, 2), faz="muda", prop="inclina", para=-6, dur=0.4)])]
fr = [O(c, "toco", "toco_geada", 185, 1800, 1.05, "frente", sombra=True)] + travas(c) + [bola(c, "bola", 540, 1560, 1.0, ar=True)]
cena(i, c, pa, de, "noite", fundo, pers, fr, [T(c, "t1", {"en": "A MATCH IN A WAR?", "pt": "UM JOGO NA GUERRA?"}, 0.1)])

# ---- T2 Jake e o guardanapo 3-2 na ceia de hoje
i = 1
c, pa, de = cam_de(i, (1.3, 0.62, 0.6))
JX, JY = 700, 1400
pers = [hum(c, "jake", JAK, JX, JY, pose="em_pe", expressao="charmoso", olhar="camera", mao_d=mao(JX + 120, 960, JX, JY), item_d="garfo",
            acoes=[dict(em=round(tw(i, "swear"), 2), faz="pula", altura=6)]),
        pipo(c, 990, MESA_Y + 6, olhar="esq", sobrancelha=-0.4, boca="reta", sobre="mesa", acoes=[dict(em=round(B[i] + 1.0, 2), faz="muda", prop="inclina", para=-5, dur=0.4)])]
fr = [F(c, "guardanapo", "guardanapo_placar", 560, MESA_Y - 40, 0.75, placar="3-2", motivo="guardanapo apoiado na mesa")]
cena(i, c, pa, de, "sala", [], pers, fr, [T(c, "t2", "3-2", round(B[i] + 1.2, 2), sy=0.36, sx=0.30, tam=62)])

# ---- T3 vespera de Natal: as luzes acendem uma a uma, soldados cantam atras da linha de terra
i = 2
c, pa, de = cam_de(i, (1.2, 0.45, 0.55), (1.2, 0.55, 0.55))
fundo = [O(c, "cantores", "soldados_miudos", 540, 1090, 1.0, "fundo", busto=True, n=11, largura=900, altura=190, sombra=False),
         luzes(c, "luzes", acesas=0.0, acoes=[dict(em=round(tw(i, "Eve"), 2), faz="muda", prop="acesas", para=1.0, dur=3.4)])]
pers = [pipo(c, 200, 1790, olhar="dir", sobrancelha=0.5, boca="o", acoes=[dict(em=round(B[i] + 0.8, 2), faz="muda", prop="inclina", para=-8, dur=0.5)])]
cena(i, c, pa, de, "noite", fundo, pers, [], [T(c, "t3", {"en": "CHRISTMAS EVE, 1914", "pt": "VÉSPERA DE NATAL, 1914"}, round(B[i] + 0.2, 2), tam=50)])

# ---- T4 manha: os dois lados saem para a geada
i = 3
c, pa, de = cam_de(i, (1.0, 0.5, 0.5))
t_w = tw(i, "walk")
fundo = [luzes(c, "luzes", acesas=1.0)]
pers = [hum(c, "tommy", TOM, 300, pose="acenando", expressao="gargalhada", olhar="dir",
            acoes=[dict(em=round(tw(i, "Next") - 0.1, 2), faz="pose", para="em_pe"), dict(em=round(tw(i, "Next") - 0.1, 2), faz="expressao", para="feliz"), mvh(450, FEET, t_w, 1.5)]),
        hum(c, "fritz", FRI, 790, pose="em_pe", expressao="feliz", olhar="esq", acoes=[mvh(640, FEET, t_w, 1.5)]),
        pipo(c, 130, 1790, olhar="dir", sobrancelha=0.2, boca="reta", acoes=[mvp(220, 1790, t_w, 1.5), pula(t_w + 0.4, 0.012), pula(t_w + 1.0, 0.012)])]
cena(i, c, pa, de, "amanhecer", fundo, pers, [], [])

# ---- T5 aperto de mao e a bola
i = 4
c, pa, de = cam_de(i, (1.1, 0.5, 0.56), (1.3, 0.5, 0.62))
t_h = tw(i, "handshakes")
REP = [105, 150]
pers = [hum(c, "tommy", TOM, 440, pose="em_pe", expressao="feliz", olhar="dir", mao_d=[REP, mao(545, FEET - 300, 440, FEET)], k_d=0.0, acoes=[dict(em=round(t_h, 2), faz="muda", prop="k_d", para=1.0, dur=0.4)]),
        hum(c, "fritz", FRI, 650, pose="em_pe", expressao="feliz", olhar="esq", mao_e=[[-105, 150], mao(545, FEET - 300, 650, FEET)], k_e=0.0, acoes=[dict(em=round(t_h, 2), faz="muda", prop="k_e", para=1.0, dur=0.4)]),
        pipo(c, 210, 1790, olhar="dir", sobrancelha=0.5, boca="reta", acoes=[mvp(270, 1790, B[i] + 1.4, 1.0), dict(em=round(B[i] + 2.4, 2), faz="muda", prop="inclina", para=-8, dur=0.4)])]
fr = [bola(c, "bola", 900, 1740, 1.0, acoes=[mvo(545, 1740, tw(i, "ball") - 0.3, 1.1)])]
cena(i, c, pa, de, "amanhecer", [luzes(c, "luzes")], pers, fr, [])

# ---- T6 a foto famosa (porta-retrato) na ceia
i = 5
c, pa, de = cam_de(i, (1.3, 0.62, 0.6))
pers = [hum(c, "jake", JAK, JX, JY, pose="apontando", expressao="charmoso", olhar="camera", aponta_para=[-1.0, 0.25],
            acoes=[dict(em=round(tw(i, "proof"), 2), faz="pula", altura=8)]),
        pipo(c, 990, MESA_Y + 6, olhar="esq", sobrancelha=0.3, boca="reta", sobre="mesa", acoes=[mvp(930, MESA_Y + 6, tw(i, "photo"), 0.6), dict(em=round(tw(i, "photo"), 2), faz="muda", prop="inclina", para=-8, dur=0.4)])]
fr = [F(c, "foto_famosa", "foto_sepia", 520, MESA_Y - 78, 0.52, moldura=True, motivo="porta-retrato em pe na mesa",
        acoes=[dict(em=round(tw(i, "proof"), 2), faz="entra", jeito="pop", som="pop")]),
      F(c, "guardanapo", "guardanapo_placar", 380, MESA_Y - 38, 0.6, placar="3-2", motivo="guardanapo apoiado na mesa")]
cena(i, c, pa, de, "sala", [], pers, fr, [T(c, "t6", {"en": "THE FAMOUS PHOTO", "pt": "A FOTO FAMOSA"}, round(tw(i, "famous") - 0.1, 2))])

# ---- T7 o jornal com o placar
i = 6
c, pa, de = cam_de(i, (1.3, 0.62, 0.6))
pers = [hum(c, "jake", JAK, JX, JY, pose="apontando", expressao="charmoso", olhar="camera", aponta_para=[-1.0, 0.25],
            acoes=[dict(em=round(tw(i, "Three"), 2), faz="pula", altura=8)]),
        pipo(c, 930, MESA_Y + 6, olhar="esq", sobrancelha=0.5, boca="o", sobre="mesa", acoes=[dict(em=round(tw(i, "printed"), 2), faz="muda", prop="inclina", para=-10, dur=0.4)])]
fr = [F(c, "jornal", "jornal_antigo", 520, MESA_Y - 80, 0.5, manchete={"en": "LOST 3-2", "pt": "PERDERAM DE 3 X 2"}, motivo="jornal dobrado na mesa",
        acoes=[dict(em=round(tw(i, "newspaper"), 2), faz="entra", jeito="pop", som="pop")]),
      F(c, "guardanapo", "guardanapo_placar", 380, MESA_Y - 38, 0.6, placar="3-2", motivo="guardanapo apoiado na mesa")]
cena(i, c, pa, de, "sala", [], pers, fr, [T(c, "t7", {"en": "LOST 3-2", "pt": "PERDERAM DE 3 X 2"}, round(tw(i, "score") - 0.1, 2), sy=0.58, sx=0.30)])

# ---- T8 caso encerrado, Jake recosta; Pipo meio passo atras
i = 7
c, pa, de = cam_de(i, (1.3, 0.62, 0.6), (1.4, 0.64, 0.6))
pers = [hum(c, "jake", JAK, JX, JY, pose="bracos_cruzados", expressao="charmoso", olhar="camera"),
        pipo(c, 930, MESA_Y + 6, olhar="esq", sobrancelha=-0.4, boca="reta", sobre="mesa", acoes=[mvp(985, MESA_Y + 6, tw(i, "closed"), 0.5)])]
fr = [F(c, "foto_famosa", "foto_sepia", 520, MESA_Y - 78, 0.52, moldura=True, motivo="porta-retrato em pe na mesa"),
      F(c, "jornal", "jornal_antigo", 380, MESA_Y - 50, 0.38, manchete={"en": "LOST 3-2", "pt": "PERDERAM DE 3 X 2"}, motivo="jornal dobrado na mesa")]
cena(i, c, pa, de, "sala", [], pers, fr, [])

# ---- T9 a mesma foto, virada: GREECE, 1915
i = 8
c, pa, de = cam_de(i, (1.3, 0.5, 0.6))
t_g = tw(i, "Greece")
pers = [pipo(c, 900, 1590, olhar="esq", boca="o", sobrancelha=1.0, sobre="tampo", acoes=[dict(em=round(tw(i, "taken"), 2), faz="treme", dur=1.5, forca=0.006)])]
fr = [F(c, "foto_famosa", "foto_sepia", 520, 1400, 0.85, moldura=False, giro=0.0, motivo="foto virando no ar sobre a mesa",
        acoes=[dict(em=round(tw(i, "photo") + 0.3, 2), faz="muda", prop="giro", para=1.0, dur=1.1),
               dict(em=round(tw(i, "photo") + 0.3, 2), faz="move", para=[round(520 / PX, 4), round(1360 / PY, 4)], dur=0.5)])]
cena(i, c, pa, de, "mesa", [], pers, fr, [T(c, "t9", {"en": "GREECE, 1915", "pt": "GRÉCIA, 1915"}, round(t_g - 0.05, 2), sy=0.62, tam=60, cor=CORAL)], cadeira_x=300)

# ---- T10 as cartas de quem estava la
i = 9
c, pa, de = cam_de(i, (1.3, 0.5, 0.6))
pers = [pipo(c, 900, 1590, olhar="esq", boca="reta", sobrancelha=0.5, sobre="tampo", acoes=[dict(em=round(tw(i, "men") + 0.2, 2), faz="muda", prop="inclina", para=-9, dur=0.4)])]
fr = [F(c, "cartas", "cartas_barbante", 500, 1430, 0.95, aberta=0.0, motivo="cartas sobre a mesa", acoes=[dict(em=round(tw(i, "actually"), 2), faz="muda", prop="aberta", para=1.0, dur=0.9)]),
      F(c, "foto_famosa", "foto_sepia", 330, 1560, 0.4, moldura=False, giro=1.0, motivo="foto virada sobre a mesa")]
cena(i, c, pa, de, "mesa", [], pers, fr, [], cadeira_x=300)

# ---- T11 chocolate, cigarros, enterro lado a lado (so as maos e a cabeca baixa; sem corpo, sem cruz)
i = 10
c, pa, de = cam_de(i, (1.3, 0.5, 0.62))
t_d = tw(i, "Burying")
pers = [hum(c, "tommy", TOM, 400, pose="em_pe", expressao="feliz", olhar="dir", mao_d=mao(500, FEET - 340, 400, FEET), acoes=[dict(em=round(t_d, 2), faz="expressao", para="triste")]),
        hum(c, "fritz", FRI, 680, pose="em_pe", expressao="feliz", olhar="esq", mao_e=mao(580, FEET - 340, 680, FEET), acoes=[dict(em=round(t_d, 2), faz="expressao", para="triste")]),
        pipo(c, 190, 1790, olhar="dir", boca="reta", sobrancelha=-0.2, acoes=[dict(em=round(t_d, 2), faz="muda", prop="inclina", para=-5, dur=0.5)])]
fr = [F(c, "choco", "barra_choco", 508, FEET - 345, 0.9, motivo="na mao do Tommy"), F(c, "lata", "lata_cigarros", 574, FEET - 345, 0.8, motivo="na mao do Fritz"),
      O(c, "lanterna", "lanterna_chao", 540, 1790, 0.9, "frente", sombra=True)]
cena(i, c, pa, de, "dia", [luzes(c, "luzes", acesas=0.0)], pers, fr, [])

# ---- T12 e o futebol? uns toques soltos: sem juiz, sem placar
i = 11
c, pa, de = cam_de(i, (1.3, 0.45, 0.62), (1.3, 0.55, 0.62))
t_n = tw(i, "no")
pers = [hum(c, "tommy", TOM, 380, pose="correndo", expressao="feliz", olhar="dir", acoes=[pula(B[i] + 0.4, 16), pula(B[i] + 2.2, 16)]),
        hum(c, "fritz", FRI, 700, pose="correndo", expressao="feliz", olhar="esq", acoes=[mvh(640, FEET, B[i] + 0.5, 1.8), pula(B[i] + 2.6, 16)]),
        pipo(c, 240, 1790, olhar="dir", boca="sorriso", sobrancelha=0.4, acoes=[pula(B[i] + 0.6, 0.02), pula(B[i] + 1.6, 0.02), pula(B[i] + 2.6, 0.02)])]
fr = [bola(c, "bola", 520, 1730, 1.0, acoes=[mvo(600, 1730, B[i] + 0.4, 0.9), dict(em=round(B[i] + 0.5, 2), faz="pula", altura=0.03), mvo(470, 1730, B[i] + 1.9, 1.0)])]
tx = [T(c, "t12", {"en": "\"NO REFEREE, NO SCORE\"", "pt": "\"SEM JUIZ, SEM PLACAR\""}, round(t_n - 0.1, 2), sy=0.14, cor=CORAL),
      T(c, "t12s", {"en": "Ernie Williams, who was there", "pt": "Ernie Williams, que estava lá"}, round(t_n, 2), sy=0.2, tam=34, cor=CORAL)]
cena(i, c, pa, de, "dia", [luzes(c, "luzes", acesas=0.0)], pers, fr, tx)

# ---- T13 um bolo de gente atras de UMA bola
i = 12
c, pa, de = cam_de(i, (1.2, 0.5, 0.58), (1.05, 0.5, 0.52))
fundo = [luzes(c, "luzes", acesas=0.0), O(c, "multidao", "soldados_miudos", 540, 1500, 1.0, "fundo", n=13, largura=480, altura=170, corre=1.0, sombra=False)]
pers = [pipo(c, 220, 1790, olhar="dir", boca="sorriso", sobrancelha=0.4, acoes=[mvp(330, 1790, B[i] + 0.2, 2.0), pula(B[i] + 0.6, 0.02), pula(B[i] + 1.4, 0.02)])]
fr = [bola(c, "bola", 560, 1560, 0.8, acoes=[mvo(520, 1560, B[i] + 0.3, 2.0)])]
cena(i, c, pa, de, "dia", fundo, pers, fr, [])

# ---- T14 a trégua foi real; o grande jogo? Pipo estoura
i = 13
c, pa, de = cam_de(i, (1.05, 0.5, 0.52), (1.3, 0.52, 0.61))
t_m = tw(i, "match")
fundo = [luzes(c, "luzes", acesas=0.0), O(c, "multidao", "soldados_miudos", 540, 1420, 1.0, "fundo", n=13, largura=480, altura=170, corre=0.0, sombra=False)]
pers = [pipo(c, 650, 1790, olhar="esq", boca="o", sobrancelha=1.0,
             acoes=[dict(em=round(t_m - 0.55, 2), faz="treme", dur=0.5, forca=0.008), dict(em=round(t_m, 2), faz="estoura", som="estouro")])]
fr = [bola(c, "bola", 450, 1786, 1.0)]
cena(i, c, pa, de, "dia", fundo, pers, fr, [T(c, "t14", {"en": "TRUCE: REAL · MATCH: ?", "pt": "TRÉGUA: REAL · JOGO: ?"}, round(tw(i, "truce") - 0.1, 2), tam=48, cor=CORAL)])

# ---- T15 o 3-2 do amigo ganha um '?'
i = 14
c, pa, de = cam_de(i, (1.3, 0.62, 0.6))
pers = [hum(c, "jake", JAK, JX, JY, pose="em_pe", expressao="envergonhado", olhar="baixo", mao_d=mao(JX + 100, 1010, JX, JY), item_d="garfo",
            acoes=[dict(em=round(tw(i, "Nobody"), 2), faz="expressao", para="neutro")]),
        pipo(c, 960, MESA_Y + 6, forma="pipoca", olhar="esq", boca="sorriso", sobrancelha=0.6, sobre="mesa", acoes=[pula(tw(i, "Nobody") + 0.9, 0.012)])]
fr = [F(c, "guardanapo", "guardanapo_placar", 520, MESA_Y - 40, 0.8, placar="3-2", interroga=False, motivo="guardanapo apoiado na mesa",
        acoes=[dict(em=round(tw(i, "Nobody"), 2), faz="muda", prop="interroga", para=1, dur=0.1)])]
cena(i, c, pa, de, "sala", [], pers, fr, [T(c, "t15", "3-2?", round(tw(i, "Nobody") + 0.1, 2), sy=0.62, sx=0.30, tam=62)])

# ---- T16 quadro 0 + assinatura: Pipo (pipoca) com o pe na bola
i = 15
c, pa, de = cam_de(i, (1.4, 0.5, 0.64), (1.3, 0.5, 0.62))
fundo = [luzes(c)]
pers = [hum(c, "tommy", TOM, 330, pose="correndo", expressao="gargalhada", olhar="dir"),
        hum(c, "fritz", FRI, 750, pose="comemorando", expressao="gargalhada", olhar="esq"),
        pipo(c, 600, 1790, forma="pipoca", olhar="camera", boca="reta", sobrancelha=1.0,
             acoes=[dict(em=round(B[i] + 0.1, 2), faz="muda", prop="sobrancelha", para=1.0, dur=0.2),
                    dict(em=round(FIM - 1.0, 2), faz="pula", altura=0.03), dict(em=round(FIM - 0.8, 2), faz="pisca", dur=0.3),
                    dict(em=round(FIM - 0.7, 2), faz="estoura", som="estouro")])]
fr = travas(c) + [bola(c, "bola", 540, 1792, 1.0)]
cena(i, c, pa, de, "noite", fundo, pers, fr, [T(c, "t16", {"en": "Match or kickabout?", "pt": "Jogo ou pelada?"}, round(B[i] + 1.4, 2), tam=56)])

for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)

A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), chute_bola=(A + "100-cc0-sfx-2/sfx100v2_hit_03.ogg", 0.22),
         carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_01.ogg", 0.3), papel_desdobra=(A + "100-cc0-sfx-2/sfx100v2_items_01.ogg", 0.25),
         batida_mesa=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.3), passos_geada=(A + "100-cc0-sfx-2/sfx100v2_footstep_wet_01.ogg", 0.2),
         bola_quica=(A + "3-pop-sounds/pop2.ogg", 0.2))
sfx = [[S[s["som"]][0], round(B[i] + s["em"], 2), S[s["som"]][1]] for i, t in enumerate(TR) for s in t["sfx"] if s["som"] in S and B[i] + s["em"] < B[i + 1]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
