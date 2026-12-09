"""cenas.json do 2026-12-09_C (Voyager 1 a um dia-luz): estilo espaco_3d, lugar novo `quarto` + `espaco` (estilos/espaco_quarto.py).
Derivado de decupagem.json: T1..T7 reancorados no timing.json EN real (22,24 s). Posicoes em px de MUNDO (1080x1920)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0

MC.LUGARES["quarto_espaco"] = dict(cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1400,
                                   descricao="quarto a noite", superficies={"piso": 0, "peitoril": 1180})
m = Molde("quarto_espaco", TM)
m.BASE.update({"cama_q": 0})
tw, lin = m.tw, m.lin
LQ = "quarto: quarto a noite (espaco_3d), parede azul-escura, janela grande de estrelas a direita, cama a esquerda, peitoril largo"
LE = "espaco: espaco profundo (espaco_3d), estrelas e nebulosa, sem chao"

INI = [0.0, round(lin(1) - 0.04, 2), round(lin(2) - 0.04, 2), round(lin(3) - 0.04, 2), round(lin(4) - 0.04, 2), round(lin(5) - 0.04, 2), round(tw(5, "Every") - 0.1, 2)]
FIMS = INI[1:] + [FIM]
T1I, T2I, T3I, T4I, T5I, T6I, T7I = INI


def dur(k):
    return round(FIMS[k] - INI[k], 2)


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    kw.setdefault("tam", 70)
    kw.setdefault("cor", "#FFFFFF")
    return m.texto(c, id, s, sx, sy, em, **kw)


SAM = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="media", roupa="#4A5A7A", calca="#23305A", sapato="#FFFFFF")


def sam(c, expr, acoes=None, wx=430, wy=1470):
    sx, sy = at(c, wx, wy)
    return m.humano(c, "sam", sx, sy, D.escala_motor(1.2, "meio", "humano") * c.z, acoes=acoes or [], sobre="piso", pose="sentado", expressao=expr, olhar="celular", segura="celular", **SAM)


def pipo(c, wx, wy, kp=1.4, forma=None, acoes=None, olhar="esq", sobre=None, flutua=None, **kw):
    sx, sy = at(c, wx, wy)
    if flutua:
        kw["flutua"] = flutua; kw["sombra"] = False
    return m.pipo(c, sx, sy, D.escala_motor(0.244 * kp, "meio", "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def obj(c, id, tipo, wx, wy, altura, nativo, lay="fundo", motivo="objeto no espaco", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, altura / nativo, plano=lay, parede=True, flutua=motivo, **kw)


def mv(c, t0, wx, wy, d, curva="suave"):
    return dict(em=round(t0, 2), faz="move", para=list(c.mundo(*at(c, wx, wy))), dur=round(d, 2), curva=curva)


def quarto_fundo(c, disco=True):
    f = []
    f.append(obj(c, "cama", "cama_q", 330, 1480, 0, 330, lay="fundo", motivo="") if False else None)
    return [x for x in f if x]


def cama(c):
    sx, sy = at(c, 300, 1480)
    return m.obj(c, "cama", "cama_q", sx, sy, 1.15, plano="fundo", sobre="piso", sombra=False)


def disco_parede(c):
    return obj(c, "disco_parede", "disco_dourado", 230, 930, 200, 150, motivo="disco pendurado na parede")


# ------------------------------------------------------------------ T1 (QUADRO 0): Sam impaciente no celular, Pipo no peitoril
c = m.cam(1.3, 0.5, 0.55)
s1 = sam(c, "bravo", [dict(em=0.3 + i * 0.5, faz="pula", altura=0.006) for i in range(6)])
p1 = pipo(c, 765, 1180, olhar="esq", sobre="peitoril", sobrancelha=0.9, boca="reta", pose="apontando", aponta_para=[-0.2, 0.5])
tx = [T(c, "t_slow", {"en": "NO REPLY YET? SLOW?", "pt": "SEM RESPOSTA? DEMORA?"}, 0.5, 0.14, 0.0, tam=64)]
m.cena(0.0, c, "T1 You think your friend replies slow. (QUADRO 0: quarto a noite, Sam sentado na cama impaciente no celular, disco dourado na parede, Pipo de capacete no peitril de bracos no ar)",
       fundo=[cama(c), disco_parede(c)], personagem=[s1], frente=[p1], textos=tx, lugar=LQ)

# ------------------------------------------------------------------ T2: Terra -> Lua em 1 s
c = m.cam(1.4, 0.5, 0.47)
t0 = tw(1, "light"); t1 = tw(1, "Moon")
terra = obj(c, "terra", "terra_q", 230, 700, 420, 200, motivo="Terra no espaco")
lua = obj(c, "lua", "lua_q", 830, 1060, 250, 200, motivo="Lua no espaco")
fx = obj(c, "feixe", "feixe", 300, 760, 60, 60, lay="frente", motivo="ponto de luz", rastro=300, acoes=[mv(c, t0 - 0.05, 780, 1010, t1 - t0 + 0.25, "linear")])
p2 = pipo(c, 640, 1620, olhar="dir", flutua="Pipo flutua no vacuo", sobrancelha=0.6, boca="o", pose="apontando", aponta_para=[0.6, -0.5])
tx = [T(c, "t_moon", "MOON: 1 SEC", 0.5, 0.5, t1 - 0.1, tam=110)]
tx[0]["texto"] = {"en": "MOON: 1 SEC", "pt": "LUA: 1 s"}
m.cena(T2I, c, "T2 light hits the Moon in about a second. (espaco: Terra pequena, feixe de luz cruza ate a Lua; Pipo flutua e aponta)",
       fundo=[terra, lua], personagem=[p2], frente=[fx], textos=tx, lugar=LE,
       acoes=[dict(em=T2I, faz="zoom", para=1.0, dur=dur(1)), dict(em=T2I, faz="pan", para=[0.5, 0.5], dur=dur(1))])

# ------------------------------------------------------------------ T3: Sol, 8 min (feixe lento, despertador)
c = m.cam(1.0, 0.5, 0.5)
t0 = tw(2, "Sun"); t1 = tw(2, "minutes")
sol = obj(c, "sol", "sol_q", 30, 780, 1100, 240, motivo="Sol enorme cortado pela borda")
fx = obj(c, "feixe", "feixe", 300, 820, 56, 60, lay="frente", motivo="ponto de luz lento", rastro=180, acoes=[mv(c, t0, 760, 820, FIMS[2] - t0, "linear")])
des = obj(c, "despertador", "despertador", 540, 1390, 200, 150, lay="frente", motivo="despertador no espaco", hora="8:00")
p3 = pipo(c, 850, 1650, olhar="esq", flutua="Pipo flutua no vacuo", sobrancelha=0.1, boca="reta")
tx = [T(c, "t_sun", {"en": "SUN: 8 MIN", "pt": "SOL: 8 min"}, 0.6, 0.5, tw(2, "About") - 0.1, tam=96)]
m.cena(T3I, c, "T3 The Sun? About eight minutes. (Sol enorme a esquerda, feixe lento, despertador; Pipo entediada)",
       fundo=[sol], personagem=[p3], frente=[fx, des], textos=tx, lugar=LE,
       acoes=[dict(em=T3I, faz="pan", para=[0.55, 0.5], dur=dur(2))])

# ------------------------------------------------------------------ T4: Voyager 1: zoom-out, sonda chega, Pipo estoura
c = m.cam(1.3, 0.45, 0.5)
tl = tw(3, "light-day")
sol = obj(c, "sol", "sol_q", 170, 760, 90, 240, motivo="Sol vira ponto")
son = obj(c, "sonda", "sonda", 1300, 820, 320, 300, motivo="sonda no espaco", acoes=[mv(c, T4I, 800, 820, tl - T4I + 0.3, "suave")])
p4 = pipo(c, 330, 1600, olhar="dir", flutua="Pipo flutua no vacuo", sobrancelha=1.1, boca="o",
          acoes=[dict(em=tw(3, "Voyager") + 0.2, faz="pula", altura=0.03), dict(em=tl, faz="estoura")])
tx = [T(c, "t_ld", {"en": "1 LIGHT-DAY", "pt": "1 DIA-LUZ"}, 0.5, 0.58, tl - 0.1, tam=120)]
m.cena(T4I, c, "T4 But Voyager 1 just passed one light-day away. (zoom-out, Sol vira ponto, sonda com o disco dourado entra; Pipo pula de susto e estoura em pipoca)",
       fundo=[sol, son], personagem=[p4], textos=tx, lugar=LE,
       acoes=[dict(em=T4I, faz="zoom", para=0.85, dur=dur(3)), dict(em=T4I, faz="pan", para=[0.5, 0.5], dur=dur(3))])

# ------------------------------------------------------------------ T5: regua Terra -> sonda, balao 'hi' viaja
c = m.cam(1.0, 0.5, 0.5)
tH = tw(4, "hello")
terra = obj(c, "terra", "terra_q", 140, 1150, 90, 200, motivo="Terra = pontinho")
reg = obj(c, "regua", "regua", 140, 1150, 20, 60, motivo="regua tracejada", larg=800)
son = obj(c, "sonda", "sonda", 930, 1150, 220, 300, motivo="sonda distante")
bal = obj(c, "balao_hi", "balao_msg", 180, 1060, 170, 130, lay="frente", motivo="balao viajando", texto="hi", tam=54, lado="e", acoes=[mv(c, tH, 880, 1060, FIMS[4] - tH + 0.1, "linear")])
des = obj(c, "despertador", "despertador", 540, 1420, 180, 150, lay="frente", motivo="despertador no espaco", hora="24H")
p5 = pipo(c, 230, 1700, forma="pipoca", olhar="dir", flutua="Pipo flutua no vacuo", sobrancelha=0.9, boca="o")
tx = [T(c, "t_mi", {"en": "16.1 BILLION MILES", "pt": "25,9 BILHÕES DE km"}, 0.5, 0.4, tw(4, "Sixteen") - 0.1, tam=62, extra={"sub": {"en": "25.9 billion km", "pt": ""}})]
m.cena(T5I, c, "T5 Sixteen billion miles. A hello takes a whole day. (regua Terra-sonda atravessa a tela; balao 'hi' viaja; despertador 24H; Pipo pipoca olha o balao)",
       fundo=[terra, reg, son], personagem=[p5], frente=[bal, des], textos=tx, lugar=LE)

# ------------------------------------------------------------------ T6: resposta volta (+24 H)
c = m.cam(1.0, 0.5, 0.5)
terra = obj(c, "terra", "terra_q", 140, 1150, 90, 200, motivo="Terra = pontinho")
reg = obj(c, "regua", "regua", 140, 1150, 20, 60, motivo="regua tracejada", larg=800)
son = obj(c, "sonda", "sonda", 930, 1150, 220, 300, motivo="sonda distante")
bal = obj(c, "balao_resposta", "balao_msg", 880, 1060, 170, 130, lay="frente", motivo="balao de resposta voltando", texto="...", tam=54, lado="d", acoes=[mv(c, T6I, 180, 1060, T7I - T6I, "linear")])
des = obj(c, "despertador", "despertador", 540, 1420, 180, 150, lay="frente", motivo="despertador no espaco", hora="24H")
p6 = pipo(c, 230, 1700, forma="pipoca", olhar="dir", flutua="Pipo flutua no vacuo", sobrancelha=0.7, boca="reta")
tx = [T(c, "t_24", {"en": "+24 H", "pt": "+24 h"}, 0.5, 0.45, T6I + 0.3, tam=84)]
m.cena(T6I, c, "T6 and a whole day to answer. (balao de resposta '...' volta pela regua; +24 H; Pipo pipoca)",
       fundo=[terra, reg, son], personagem=[p6], frente=[bal, des], textos=tx, lugar=LE)

# ------------------------------------------------------------------ T7: loop, volta ao quarto
c = m.cam(1.3, 0.5, 0.55)
s7 = sam(c, "bravo", [dict(em=T7I + 0.3 + i * 0.5, faz="pula", altura=0.006) for i in range(3)])
p7 = pipo(c, 765, 1180, forma="pipoca", olhar="camera", sobre="peitoril", sobrancelha=0.4, boca="sorriso", pose="apontando", aponta_para=[-0.2, 0.5],
          acoes=[dict(em=T7I + 0.5, faz="pula", altura=0.02, som=None)])
tx = [T(c, "t_fim", {"en": "Still think they reply slow?", "pt": "Ainda acha que ele demora?"}, 0.5, 0.14, T7I + 0.1, tam=56)]
m.cena(T7I, c, "T7 So when (volta ao quadro 0: mesmo quarto e enquadramento; Pipo pipoca no peitoril olha a camera e bate no pulso; pergunta na tela)",
       fundo=[cama(c), disco_parede(c)], personagem=[s7], frente=[p7], textos=tx, lugar=LQ)

sfx = [["whoosh", T2I + 1.2, 0.35], ["ding", tw(1, "Moon"), 0.4], ["whoosh", T3I + 0.3, 0.3], ["riser", tw(3, "just"), 0.4], ["pop", tw(3, "light-day"), 0.5],
       ["ding", tw(4, "hello"), 0.4], ["whoosh", T6I, 0.3], ["whoosh", T7I, 0.35], ["pop", T7I + 0.5, 0.4]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="espaco_3d", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas", INI)
