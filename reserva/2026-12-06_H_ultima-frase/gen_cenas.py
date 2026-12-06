"""cenas.json do 2026-12-06_H ("a ultima frase da mae dele"): estilo aquarela, A COZINHA DA MAE como ancora (5 climas) + rua da escola + apartamento (kit2d/estilos/aquarela_lugares.py).
Molde C com o lugar "cozinha_aq" (chao 1500). Tiago em 5 idades (camisa verde-azulada, cabelo preto -> arrepiado -> barba -> branco+oculos+bengala) e a mae (avental vermelho, coque; castanho -> grisalho -> branco).
Posicoes em px de MUNDO (1080x1920). O fundo vem de cena["lugar"] ("cozinha_fria: ...", primeira palavra antes dos ':')."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "..", "kit2d"), "/home/claude/pipo-canal/kit2d"):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde

WORK = os.environ.get("WORK_H", HERE)
TM = json.load(open(f"{WORK}/timing.json"))
PX, PY = 1080.0, 1920.0
FIM = TM["total"]

MC.LUGARES["cozinha_aq"] = dict(cenario="cozinha", luz="dia", paleta="mostarda", extras={}, chao_y=1500,
                                descricao="cozinha da mae em aquarela", superficies={"piso": 0, "parapeito": 930, "mesa": 1560, "bancada": 800})
m = Molde("cozinha_aq", TM)
m.BASE.update({k: 0 for k in ("mesa_cozinha", "cadeira_casaco", "bengala_aq", "mochila_aq", "caminhao_aq", "sofa_aq")})
tw, lin, lfim = m.tw, m.lin, m.lfim


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sobre", "piso")
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def P(c, id, tipo, wx, wy, s=1.0, motivo="preso na parede", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, parede=True, flutua=motivo, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def cam(z=1.0, cx=0.5, cy=0.5):
    return m.cam(z, cx, cy)


def cam_em(z, wx, wy):
    return m.cam(z, round(wx / PX, 4), round(wy / PY, 4))


# ---------------------------------------------------------------- elenco
TIAGO = dict(roupa="#2F8F83", calca="#5B4636", sapato="#2B2B2B", cabelo_cor="preto")
IDADE = {
    7: dict(idade="crianca", cabelo="curto"),
    16: dict(idade="adulto", corpo="magro", cabelo="arrepiado", sobrancelha="grossa"),
    30: dict(idade="adulto", corpo="medio", cabelo="curto", barba=True),
    60: dict(idade="idoso", cabelo="curto", cabelo_cor="branco", barba=True, oculos=True),
    65: dict(idade="idoso", cabelo="curto", cabelo_cor="branco", barba=True, oculos=True),
}
MAE = dict(cabelo="coque", avental="#B8433E", roupa="#E8B84A", calca="#6B4F7A", sapato="#4A3A3A", corpo="curvilineo")
IDADE_MAE = {
    35: dict(idade="adulto", cabelo_cor="castanho_escuro"),
    40: dict(idade="adulto", cabelo_cor="#6E5448"),
    55: dict(idade="adulto", cabelo_cor="#9A8F8C"),
    85: dict(idade="idoso", cabelo_cor="branco"),
    90: dict(idade="idoso", cabelo_cor="branco", oculos=True),
}


def tiago(c, idade, wx, wy, s, expr="neutro", acoes=None, id="tiago", **kw):
    d = dict(TIAGO); d.update(IDADE[idade]); d.update(expressao=expr, olhar="camera"); d.update(kw)
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, s * c.z, acoes=acoes or [], sobre="piso", **d)


def mae(c, idade, wx, wy, s, expr="feliz", acoes=None, id="mae", **kw):
    d = dict(MAE); d.update(IDADE_MAE[idade]); d.update(expressao=expr, olhar="camera"); d.update(kw)
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, s * c.z, acoes=acoes or [], sobre="piso", **d)


def amigo(c, wx, wy, s, expr="feliz", acoes=None, **kw):
    d = dict(idade="crianca", cabelo="cacheado", cabelo_cor="castanho", roupa="#F2C14E", calca="#3F5D8F", sapato="#F2F2F2", expressao=expr, olhar="camera")
    d.update(kw)
    sx, sy = at(c, wx, wy)
    return m.humano(c, "amigo", sx, sy, s * c.z, acoes=acoes or [], sobre="piso", **d)


def pipo(c, wx, wy, s=0.4, sobre="piso", acoes=None, forma=None, olhar="esq", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def mv(el, em, wx, wy, dur=0.6, humano=True):
    """Acao de andar ate (wx, wy dos pes) em coordenadas de MUNDO (so para o humano/objeto sem camera)."""
    e = el["escala"]
    y = round(wy / PY - (338 * e / PY if humano else 0), 4)
    el["acoes"].append(dict(em=em, faz="move", para=[round(wx / PX, 4), y], dur=dur, curva="suave"))
    return el


JAN = (960, 930)              # parapeito da janela da cozinha (Pipo testemunha)


def pipo_jan(c, s=0.38, x=None, **kw):
    xx = min(x or JAN[0], ((0.84 - 0.5) / c.z + c.cx) * PX)          # dentro do quadro (sem corte na borda) mesmo com zoom
    return pipo(c, xx, JAN[1], s, sobre="parapeito", olhar="esq", **kw)


def mesa(c, wx=540, item="nada", s=1.25, base=1820, **kw):
    return O(c, "mesa", "mesa_cozinha", wx, base, s, plano="frente", sobre="piso", item=item, **kw)


def bengala_do(c, wx, wy, s, id="bengala", plano="meio"):
    """Bengala ao lado do Tiago idoso (mão esquerda dele = wx + 150*s)."""
    return O(c, id, "bengala_aq", wx + 150 * s, wy + 6, 0.85 * s, plano=plano)


K_FRIA = "cozinha_fria: cozinha da mae de dia, tons frios (medo da bronca), janela nublada, balcao com pia e fogao, ladrilho no chao"
K_DIA = "cozinha_dia: a mesma cozinha da mae de dia, luz normal, sol na janela"
K_NOITE = "cozinha_noite: a mesma cozinha da mae a noite, relogio de parede, luz amarela do teto, janela escura com lua"
K_QUENTE = "cozinha_quente: a mesma cozinha da mae, luz dourada de fim de tarde"
K_INV = "cozinha_inverno: a mesma cozinha da mae num dia de inverno, neve na janela, luz amarela"
RUA = "rua_escola: portao da escola, muro de tijolo, calcada e rua, dia de sol"
RUA_M = "rua_mudanca: a mesma rua da escola, dia nublado, caminhao de mudanca"
APTO = "apto: apartamento do Tiago adulto, janela com a cidade, estante, sofa, calendario"

# ================================================================ cena 0: quadro 0 (0 a 3,09 s)
def quadro0(c, texto=None, loop=False):
    kid = tiago(c, 7, 580, 1450, 1.45, "surpreso", pose="maos_nas_orelhas", acoes=[dict(em=0.0, faz="treme", dur=1.5, forca=0.007)])
    fundo = [mesa(c, 600, "leite")]
    pers = [kid, mae(c, 35, 200, 1330, 0.85, "neutro", acoes=[dict(em=0.0, faz="treme", dur=2.6, forca=0.003)]), pipo_jan(c, acoes=[dict(em=0.0, faz="treme", dur=1.4, forca=0.012)])]
    textos = [T(c, "t0", texto, 0.5, 0.115, 0.0, tam=88, cor="#FFD23F", sai=0.3 if not loop else None)] if texto else []
    return fundo, pers, textos


c = cam()
f, p, tx = quadro0(c, "ERA UMA BRONCA")
m.cena(0, c, "Ele ouviu a última frase da mãe (quadro 0: Tiago menino de 7 anos tapando as orelhas, assustado, atrás da mesa com a caneca de leite; a mãe no fogão)", fundo=f, personagem=p, textos=tx,
       lugar=K_FRIA, acoes=[dict(em=0.0, faz="soco", forca=0.05)])

# ================================================================ cena 1a/1b: "E nao era um eu te amo. Era uma bronca."
c = cam_em(1.35, 580, 1250)
kid = tiago(c, 7, 580, 1450, 1.45, "triste", pose="maos_nas_orelhas")
m.cena(round(lin(1) - 0.03, 2), c, "E não era um eu te amo (close do menino de mãos nas orelhas, olhar triste, ainda sem o balão)", fundo=[mesa(c, 600, "leite")],
       personagem=[kid, pipo_jan(c, acoes=[dict(em=lin(1), faz="pula", altura=0.02, som="pop")])], lugar=K_FRIA)
t_era = tw(1, "era", 2)
c = cam_em(1.35, 580, 1250)
kid = tiago(c, 7, 580, 1450, 1.45, "nervoso", pose="maos_nas_orelhas", acoes=[dict(em=t_era, faz="treme", dur=0.8, forca=0.01)])
bal = P(c, "balao", "balao_aq", 880, 800, 0.85, "balão de voz da mãe, sai da cabeça dele", forma="bronca", plano="frente", acoes=[dict(em=t_era + 0.25, faz="entra", jeito="pop", som="pop2", volume=0.5)])
m.cena(round(t_era - 0.1, 2), c, "Era uma bronca (o balão de voz vermelho rabiscado, sem palavras, sai ao lado do menino)", fundo=[mesa(c, 600, "leite"), bal],
       personagem=[kid, pipo_jan(c)], lugar=K_FRIA, acoes=[dict(em=t_era + 0.25, faz="soco", forca=0.04)])

# ================================================================ cena 2: Tiago tinha 7 anos
c = cam()
kid = tiago(c, 7, 420, 1250, 1.2, "neutro", acoes=[dict(em=lin(2), faz="pula", altura=0.012)])
fundo = [O(c, "mochila", "mochila_aq", 760, 1700, 1.0, plano="frente")]
m.cena(round(lin(2) - 0.04, 2), c, "O Tiago tinha sete anos (de pé no ladrilho, pé com sombra; a mochila no chão em primeiro plano; texto 7 ANOS)", fundo=fundo,
       personagem=[kid, mae(c, 35, 250, 1320, 0.8, "feliz"), pipo_jan(c)],
       textos=[T(c, "t7", "7 ANOS", 0.5, 0.115, tw(2, "sete"), tam=96, cor="#FFD23F", som="pop2", sai=lfim(2) - 0.1)], lugar=K_DIA)

# ================================================================ cena 3: melhor amigo
c = cam()
kid = tiago(c, 7, 340, 1400, 1.2, "feliz", olhar="dir", acoes=[dict(em=tw(3, "ouviu"), faz="expressao", para="surpreso"), dict(em=tw(3, "amanhã"), faz="expressao", para="triste")])
am = amigo(c, 760, 1400, 1.2, "feliz", pose="acenando", acoes=[dict(em=lin(3), faz="pula", altura=0.012)])
bal = P(c, "eco", "balao_aq", 330, 700, 0.9, "balão-eco da frase do amigo, sobre a cabeça do Tiago", forma="eco", acoes=[dict(em=tw(3, "ouviu") + 0.1, faz="entra", jeito="pop", som="pop", volume=0.5)])
fr = [O(c, "mochila", "mochila_aq", 140, 1700, 1.0, plano="frente")]
m.cena(round(lin(3) - 0.04, 2), c, "Do melhor amigo, ele ouviu: te vejo amanhã (portão da escola: o amigo de camisa amarela acena, balão-eco azul sobre o Tiago; muro e calçada com sombra)",
       fundo=[bal] + fr, personagem=[kid, am, pipo(c, 560, 1640, 0.4, olhar="esq")], lugar=RUA)

# ================================================================ cena 4a/4b: mudou de cidade
c = cam()
cam_ = O(c, "caminhao", "caminhao_aq", 590, 1640, 1.0, plano="fundo")
kid = tiago(c, 7, 160, 1440, 1.2, "neutro", pose="acenando")
m.cena(round(lin(4) - 0.04, 2), c, "No outro dia, o amigo mudou de cidade (a mesma rua, dia nublado: o caminhão de mudança com o amigo na janela; Tiago na calçada)", fundo=[cam_],
       personagem=[kid, pipo(c, 975, 1640, 0.36, olhar="esq")], lugar=RUA_M)
t_mud = tw(4, "mudou")
c = cam()
cam_ = O(c, "caminhao", "caminhao_aq", 590, 1640, 1.0, plano="fundo")
cam_["acoes"].append(dict(em=t_mud, faz="move", para=[-0.45, round(1640 / PY, 4)], dur=1.9, curva="suave", som="whoosh", volume=0.3))
kid = tiago(c, 7, 540, 1440, 1.25, "triste", pose="acenando", acoes=[dict(em=t_mud, faz="expressao", para="chorando")])
m.cena(round(t_mud - 0.05, 2), c, "o amigo mudou de cidade (o caminhão vai embora para a esquerda; o menino fica na calçada, a mão parada no ar)", fundo=[cam_],
       personagem=[kid, pipo(c, 975, 1640, 0.36, olhar="esq")], lugar=RUA_M)

# ================================================================ cena 5a/5b: o grito
c = cam()
mae5 = mae(c, 35, 270, 1330, 0.85, "feliz", acoes=[dict(em=lin(5), faz="pula", altura=0.008)])
kid = tiago(c, 7, 560, 1480, 1.3, "triste", pose="maos_nas_orelhas")
m.cena(round(lin(5) - 0.04, 2), c, "Da mãe, ele ouviu o próprio nome (volta à cozinha da mãe: ela sorri mexendo a panela; o menino encolhido atrás da mesa)", fundo=[mesa(c, 600, "leite")],
       personagem=[mae5, kid, pipo_jan(c)], lugar=K_FRIA)
t_gr = tw(5, "grito")
c = cam()
kid = tiago(c, 7, 540, 1500, 1.4, "surpreso", pose="maos_nas_orelhas", acoes=[dict(em=t_gr, faz="treme", dur=1.8, forca=0.01)])
bal = P(c, "nome", "balao_aq", 830, 700, 1.1, "balão TIAGO! tremendo sobre a cabeça dele", forma="nome", plano="frente", acoes=[dict(em=t_gr, faz="entra", jeito="pop", som="impacto2", volume=0.5)])
m.cena(round(t_gr - 0.12, 2), c, "num grito bravo (o balão vermelho TIAGO! treme na cabeça dele; a mãe sorri ao fundo sem ouvir)", fundo=[mesa(c, 600, "leite"), bal],
       personagem=[mae(c, 35, 250, 1330, 0.85, "feliz"), kid, pipo_jan(c)], lugar=K_FRIA, acoes=[dict(em=t_gr, faz="soco", forca=0.05)])

# ================================================================ cena 6: decidiu
c = cam()
kid = tiago(c, 7, 300, 1420, 1.35, "esforco", acoes=[dict(em=tw(6, "nunca"), faz="expressao", para="bravo")])
pr = P(c, "prato", "prato_aq", 380, 1040, 0.9, "prato nas mãos do menino")
m.cena(round(lin(6) - 0.04, 2), c, "Então ele decidiu: nunca ia dar motivo pra bronca (o menino leva o prato até a pia, cara determinada; paleta fria)", fundo=[pr],
       personagem=[kid, pipo_jan(c)], frente=[mesa(c, 760, "nada", 0.8)], lugar=K_FRIA)

# ================================================================ cena 7: 16 anos, 21:55
c = cam()
t16 = tiago(c, 16, 300, 1380, 1.0, "nervoso", acoes=[dict(em=lin(7), faz="pula", altura=0.01)])
rel = P(c, "relogio", "relogio_aq", 565, 300, 0.95, "relógio de parede", hora=21.92)
m.cena(round(lin(7) - 0.04, 2), c, "Aos dezesseis, chegava antes da hora (a cozinha da mãe à noite, relógio 21:55; Tiago de 16 anos, mais alto, cabelo arrepiado, entra; a mãe surpresa na mesa)", fundo=[rel],
       personagem=[t16, mae(c, 40, 700, 1340, 0.9, "surpreso", pose="sentado", acoes=[dict(em=tw(7, "chegava"), faz="expressao", para="feliz")]), pipo_jan(c)],
       frente=[mesa(c, 780, "nada")],
       textos=[T(c, "t16", "16 ANOS", 0.5, 0.115, tw(7, "dezesseis"), tam=90, cor="#FFD23F", som="pop2", sai=lfim(7) - 0.1)], lugar=K_NOITE)

# ================================================================ cena 8a/8b: 30 anos
c = cam()
t30 = tiago(c, 30, 700, 1330, 0.95, "feliz", segura="celular", olhar="celular", tela="msgs", n=1, acoes=[dict(em=lin(8), faz="pula", altura=0.01)])
cal = P(c, "cal", "calendario_aq", 200, 560, 0.9, "calendário de parede", texto="DOM")
m.cena(round(lin(8) - 0.04, 2), c, "Aos trinta, ligava todo domingo (Tiago de 30 anos, barba curta, no apartamento dele com o telefone; calendário DOM na parede)", fundo=[cal],
       personagem=[t30, pipo(c, 160, 1650, 0.4, olhar="dir")], frente=[O(c, "sofa", "sofa_aq", 540, 1990, 0.9, plano="frente")],
       textos=[T(c, "t30", "30 ANOS", 0.5, 0.115, tw(8, "trinta"), tam=90, cor="#FFD23F", som="pop2", sai=lfim(8) - 0.1)], lugar=APTO)
t_lig = tw(8, "ligava")
c = cam()
cal = P(c, "cal", "calendario_aq", 560, 330, 0.8, "calendário de parede da cozinha", texto="DOM")
m.cena(round(t_lig - 0.04, 2), c, "ligava todo domingo (a mãe na MESMA cozinha atende o telefone sorrindo; calendário DOM)", fundo=[cal],
       personagem=[mae(c, 55, 600, 1500, 0.95, "feliz", segura="celular", olhar="celular", tela="msgs", n=1, acoes=[dict(em=t_lig, faz="pula", altura=0.01, som="pop", volume=0.4)]), pipo_jan(c)],
       frente=[mesa(c, 250, "nada", 0.8)], lugar=K_DIA)

# ================================================================ cena 9a/9b: 60 anos, louça
c = cam()
t60 = tiago(c, 60, 150, 1340, 0.85, "neutro", acoes=[dict(em=lin(9), faz="pula", altura=0.008)])
beng = O(c, "bengala", "bengala_aq", 300, 1345, 1.0, plano="meio")
m.cena(round(lin(9) - 0.04, 2), c, "Aos sessenta, de cabelo branco e bengala (Tiago de 60: cabelo branco ralo, óculos, bengala encostada na pia; a mãe idosa sentada na mesa em primeiro plano)", fundo=[beng],
       personagem=[t60, mae(c, 85, 700, 1340, 0.9, "feliz", pose="sentado"), pipo_jan(c)], frente=[mesa(c, 760, "nada")],
       textos=[T(c, "t60", "60 ANOS", 0.5, 0.115, tw(9, "sessenta"), tam=90, cor="#FFD23F", som="pop2", sai=lin(9) + 1.7)], lugar=K_QUENTE)
t_lav = tw(9, "lavava")
c = cam_em(1.3, 430, 1250)
t60 = tiago(c, 60, 150, 1340, 0.85, "feliz")
beng = O(c, "bengala", "bengala_aq", 300, 1345, 1.0, plano="meio")
m.cena(round(t_lav - 0.05, 2), c, "lavava a louça sem ela pedir (close na pia: o Tiago lava a louça, a bengala encostada; a mãe observa da mesa)", fundo=[beng],
       personagem=[t60, mae(c, 85, 700, 1340, 0.9, "feliz", pose="sentado")], frente=[mesa(c, 700, "nada")], lugar=K_QUENTE)

# ================================================================ cena 10: ela ria
c = cam_em(1.15, 480, 1300)
beng = O(c, "bengala", "bengala_aq", 300, 1345, 1.0, plano="meio")
m.cena(round(lin(10) - 0.04, 2), c, "Ela ria: esse menino nunca me deu trabalho (a mãe idosa ri com a xícara; ele sorri sem jeito)", fundo=[beng],
       personagem=[tiago(c, 60, 150, 1340, 0.85, "envergonhado"), mae(c, 85, 640, 1340, 0.9, "gargalhada", pose="sentado", acoes=[dict(em=tw(10, "ria"), faz="pula", altura=0.012, som="pop", volume=0.4)]), pipo_jan(c, x=930)],
       frente=[mesa(c, 780, "leite")], lugar=K_QUENTE)

# ================================================================ cena 11: inverno, 90 anos, casaco plantado
c = cam()
t_v = tw(11, "noventa")
cad = O(c, "cadeira", "cadeira_casaco", 130, 1800, 1.0, plano="frente", casaco=True)
m.cena(round(lin(11) - 0.04, 2), c, "Até que, num inverno, ela fez noventa anos (cozinha no inverno, neve na janela, bolo com vela 90 na mesa; o casaco marrom no encosto da cadeira em primeiro plano)",
       fundo=[bengala_do(c, 300, 1350, 0.8)], personagem=[mae(c, 90, 700, 1340, 0.9, "feliz", pose="sentado"), tiago(c, 65, 300, 1350, 0.8, "feliz"),
       pipo_jan(c, acoes=[dict(em=t_v, faz="pula", altura=0.02, som="pop")])], frente=[mesa(c, 700, "bolo"), cad], lugar=K_INV)

# ================================================================ cena 12: beijo e saindo
c = cam()
t65 = tiago(c, 65, 420, 1390, 0.85, "feliz")
bg = bengala_do(c, 420, 1390, 0.85)
mv(t65, tw(12, "foi"), 565, 1235, 1.0)
bg["acoes"].append(dict(em=tw(12, "foi"), faz="move", para=[round((565 + 150 * 0.85 * 0.85) / PX, 4), round(1241 / PY, 4)], dur=1.0, curva="suave"))
cad = O(c, "cadeira", "cadeira_casaco", 130, 1800, 1.0, plano="frente", casaco=True)
m.cena(round(lin(12) - 0.04, 2), c, "Ele deu um beijo nela e foi saindo (o Tiago de bengala beija a testa da mãe e caminha para a porta; o casaco FICA na cadeira em primeiro plano)", fundo=[bg],
       personagem=[mae(c, 90, 700, 1340, 0.9, "feliz", pose="sentado"), t65, pipo_jan(c)], frente=[mesa(c, 700, "bolo"), cad], lugar=K_INV)

# ================================================================ cena 13: "Tiago!" (corte seco)
c = cam_em(1.3, 540, 1100)
t65 = tiago(c, 65, 540, 1360, 0.95, "surpreso", acoes=[dict(em=lin(13), faz="treme", dur=0.6, forca=0.01)])
bal = P(c, "nome", "balao_aq", 540, 600, 1.5, "balão TIAGO! que ecoa o da infância", forma="nome", acoes=[dict(em=lin(13), faz="entra", jeito="pop", som="impacto", volume=0.7)])
kid = tiago(c, 7, 220, 1000, 0.45, "surpreso", id="menino", pose="maos_nas_orelhas", acoes=[dict(em=lin(13), faz="entra", jeito="pop"), dict(em=lin(13) + 0.55, faz="sai", jeito="pop")])
m.cena(round(lin(13) - 0.02, 2), c, "Tiago! (corte seco: ele congela na porta de costas para a mãe; o balão vermelho de quando tinha 7 anos ecoa, com o menino em flash)", fundo=[bal, bengala_do(c, 540, 1360, 0.95)],
       personagem=[t65, kid], frente=[O(c, "cadeira", "cadeira_casaco", 70, 1800, 1.0, plano="frente", casaco=True)], lugar=K_INV, acoes=[dict(em=lin(13), faz="soco", forca=0.06, som="impacto", volume=0.5)])

# ================================================================ cena 14: close do rosto velho
c = cam_em(1.8, 600, 1050)
m.cena(round(lin(14) - 0.04, 2), c, "O mesmo grito bravo de quando ele tinha sete anos (close do rosto velho, olhos marejados, a mão aperta a bengala; a música some)", fundo=[bengala_do(c, 540, 1360, 0.95)],
       personagem=[tiago(c, 65, 540, 1360, 0.95, "chorando"), pipo_jan(c, x=720)], frente=[], lugar=K_INV)

# ================================================================ cena 15: ele virou devagar
c = cam_em(1.1, 540, 1200)
m.cena(round(lin(15) - 0.04, 2), c, "Ele virou devagar (plano médio na porta; ele se vira, câmera na altura dos olhos)", fundo=[bengala_do(c, 540, 1360, 0.95)],
       personagem=[tiago(c, 65, 540, 1360, 0.95, "triste", acoes=[dict(em=lin(15) + 0.2, faz="expressao", para="surpreso")]), pipo_jan(c)], lugar=K_INV)

# ================================================================ cena 16: VIRADA: Você esqueceu o casaco!
c = cam()
cas = P(c, "casaco", "casaco_aq", 450, 1250, 0.7, "casaco esticado nas mãos da mãe", plano="frente")
pip = pipo_jan(c, s=0.4, forma=None, acoes=[dict(em=tw(16, "casaco") + 0.05, faz="estoura", som="estouro", volume=1.0)])
m.cena(round(lin(16) - 0.04, 2), c, "Você esqueceu o casaco! (VIRADA: a mãe de pé segura o casaco esticado, cara de bronca de mãe; a Pipo na janela estoura em pipoca; paleta vira quente)",
       fundo=[bengala_do(c, 200, 1370, 0.85)], personagem=[mae(c, 90, 650, 1400, 0.95, "bravo", pose="apontando", aponta_para=[-0.2, 0]), tiago(c, 65, 200, 1370, 0.85, "surpreso"), pip],
       frente=[cas], lugar=K_QUENTE, acoes=[dict(em=lin(16), faz="soco", forca=0.07, som="impacto", volume=0.6)])

# ================================================================ cena 17a/17b: ela põe o casaco
c = cam()
t65 = tiago(c, 65, 330, 1400, 0.95, "feliz", jaqueta="#8A5A3A")
m.cena(round(lin(17) - 0.04, 2), c, "A bronca que ele temeu a vida inteira era ela cuidando dele (ela põe o casaco nos ombros dele; luz quente)", fundo=[],
       personagem=[t65, mae(c, 90, 620, 1400, 0.95, "feliz"), pipo_jan(c, forma="pipoca")], lugar=K_QUENTE)
t_cd = tw(17, "cuidando")
c = cam_em(1.25, 540, 1100)
bal = P(c, "cora", "balao_aq", 540, 640, 1.2, "o balão vermelho da infância virou coração de cachecol", forma="coracao", acoes=[dict(em=t_cd, faz="entra", jeito="pop", som="pop2", volume=0.5)])
m.cena(round(t_cd - 0.1, 2), c, "cuidando dele (o balão vermelho da infância vira um coração de cachecol; luz quente da janela)", fundo=[bal],
       personagem=[tiago(c, 65, 330, 1400, 0.95, "feliz", jaqueta="#8A5A3A"), mae(c, 90, 620, 1400, 0.95, "feliz"), pipo_jan(c, forma="pipoca")], lugar=K_QUENTE)

# ================================================================ cena 18: jantar
c = cam_em(1.12, 540, 1200)
m.cena(round(lin(18) - 0.04, 2), c, "Ele vestiu o casaco e ficou pra jantar (os dois à mesa da mesma cozinha, sopa e vela 90; ele de casaco)", fundo=[],
       personagem=[mae(c, 90, 640, 1340, 0.9, "feliz", pose="sentado"), tiago(c, 65, 250, 1340, 0.9, "feliz", pose="sentado", jaqueta="#8A5A3A"), pipo_jan(c, forma="pipoca")],
       frente=[mesa(c, 540, "sopa")], lugar=K_QUENTE)

# ================================================================ cena 19a/19b: manda pra sua mãe
c = cam()
m.cena(round(lin(19) - 0.04, 2), c, "Manda pra sua mãe (texto na tela; cozinha quente, os dois sorrindo à mesa)", fundo=[],
       personagem=[mae(c, 90, 640, 1340, 0.9, "gargalhada", pose="sentado"), tiago(c, 65, 250, 1340, 0.9, "feliz", pose="sentado", jaqueta="#8A5A3A"), pipo_jan(c, forma="pipoca")],
       frente=[mesa(c, 540, "sopa")],
       textos=[T(c, "mm", "MANDA PRA SUA MÃE", 0.5, 0.115, tw(19, "manda"), tam=76, cor="#FFD23F", som="pop2")], lugar=K_QUENTE)
t_br = tw(19, "bronca")
c = cam_em(1.12, 540, 1200)
m.cena(round(t_br - 0.05, 2), c, "A bronca dela também é amor (close nos dois à mesa)", fundo=[],
       personagem=[mae(c, 90, 640, 1340, 0.9, "feliz", pose="sentado"), tiago(c, 65, 250, 1340, 0.9, "feliz", pose="sentado", jaqueta="#8A5A3A"), pipo_jan(c, forma="pipoca")],
       frente=[mesa(c, 540, "sopa")],
       textos=[T(c, "mm", "MANDA PRA SUA MÃE", 0.5, 0.115, 0.0, tam=76, cor="#FFD23F", som=None)], lugar=K_QUENTE)

# ================================================================ cena 20: fecho da Pipo
c = cam()
CAS = P(c, "casaco", "casaco_aq", 590, 1100, 1.5, "casaco gigante dependurado (a Pipo some dentro)", plano="frente", permite_sobre_rosto=True)
pip = pipo(c, 120, 1700, 0.5, forma="pipoca", olhar="dir", acoes=[dict(em=lin(20), faz="pula", altura=0.015, som="pop")])
pip["acoes"].append(dict(em=tw(20, "grita"), faz="move", para=[round(590 / PX, 4), round((1700 - 200 * 0.5) / PY, 4)], dur=0.7, curva="suave"))
pip["acoes"].append(dict(em=tw(20, "grita") + 0.75, faz="sai", jeito="pop", som="pop", volume=0.4))
pip2 = pipo(c, 590, 800, 0.5, forma="pipoca", olhar="dir", flutua="dentro do casaco gigante, só a cabeça sai pela gola",
            acoes=[dict(em=tw(20, "segue"), faz="entra", jeito="pop", som="pop2", volume=0.6), dict(em=tw(20, "segue") + 0.5, faz="pula", altura=0.02)])
pip2["id"] = "pipo2"
m.cena(round(lin(20) - 0.04, 2), c, "FECHO: Pipo-pipoca tenta vestir o casaco marrom gigante na cozinha, some dentro dele e reaparece pela gola (CURTE + SEGUE)", fundo=[],
       personagem=[pip, pip2], frente=[CAS], textos=[T(c, "cs", "CURTE + SEGUE", 0.5, 0.115, tw(20, "curte"), tam=84, cor="#FFD23F", som="pop2")], lugar=K_QUENTE)

A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
sfx = [[W_, round(lin(i) - 0.18, 2), 0.2] for i in (1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 17, 18, 20)]
sfx.append(["assets/musica/adventure-intro-title-cinematic-epic/Intro%20Title%20V2%20preview.mp3", round(lin(16) - 0.03, 2), 0.5])
sfx.append(["/home/claude/pipo-canal/fila/2026-12-06_H/aud/grito_mae.wav", round(tw(5, "grito") + 0.02, 2), 0.7])
cfg = m.monta(sfx=sfx, musica=None, silencios=[[round(lin(16) - 1.05, 2), round(lin(16) - 0.02, 2)]], whoosh_nos_cortes=False, estilo="aquarela", cauda=0.08)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, WORK)
print("cenas.json ok:", len(m.cenas), "cenas")
