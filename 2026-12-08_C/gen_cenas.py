"""cenas.json do 2026-12-08_C (voce nao consegue fazer cocegas em si mesmo, aquarela): apto (sala) com sofa_aq, estante com robozinho, mesinha, balao com cerebro.
Derivado de decupagem.json: T1..T6 = cenas com os mesmos cortes por fala, REANCORADOS no timing.json EN real (20,84 s).
Posicoes em px de MUNDO (1080x1920); at() projeta para a tela pela camera da cena. Alturas: regua da decupagem (kit/decupagem.altura_px) salvo onde o bilhete diz."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar
import decupagem as D

AQ = carregar("aquarela")
TM = json.load(open(f"{HERE}/timing.json"))
PX, PY = 1080.0, 1920.0

MC.LUGARES["apto_cg"] = dict(cenario="chapado", luz="dia", paleta="mostarda", extras={}, chao_y=1128,
                             descricao="apto em aquarela: sala com estante, janela da cidade, tapete coral",
                             superficies={"piso": 0, "tampo": 0})
m = Molde("apto_cg", TM)
m.BASE.update({k: v[0] for k, v in AQ.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin

APTO = "apto: sala com janela da cidade a direita, estante a esquerda, piso de madeira, tapete coral, fim de tarde"


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def W1(c, id, tipo, wx, wy, alt, nativo, lay="fundo", **kw):
    """Objeto com `alt` px de MUNDO de altura (regua da decupagem ou bilhete); nativo = altura do desenho em px."""
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, alt / nativo * c.z, plano=lay, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def humano(c, id, wx, wy, esc, acoes=None, plano="meio", **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, D.escala_motor(esc, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, wx, wy, esc=0.244, plano="frente", acoes=None, forma=None, olhar="esq", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("acessorio", "boina_pintor")
    return m.pipo(c, sx, sy, D.escala_motor(esc, plano, "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


JAKE = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#D9A441", calca="#3A4F7A", sapato="#2B2B3A", capuz=True)

# ---- layout de MUNDO (px)
SOFA = (540, 1840)           # base do sofa (centro)
SOFA_H = 238                 # altura em px de mundo (bilhete: a regua pedia 333, que estoura a tela; 238 deixa os dois bracos no quadro)
JAKE_P = (520, 1715)         # pes (ponto de apoio) do Jake sentado atras do sofa
PIPO_P = (898, 1660)         # pes da Pipo no topo do braco direito do sofa
MESA = (400, 1890)           # base da mesinha
MESA_H = 120
ROBO_ESTANTE = (225, 1122)   # baia de baixo da estante (base do robozinho)
ROBO_MESA = (410, 1890 - 113)    # tampo da mesinha
ROBO_H_E, ROBO_H_M = 62, 130     # alturas em px de mundo: estante (fundo) e mesa (frente)
BAL = (440, 1130)            # balao do cerebro (centro)

CZ1 = 1.3
CY1 = 0.615


def sofa(c, lay="frente"):
    return W1(c, "sofa", "sofa_aq", SOFA[0], SOFA[1], SOFA_H, 330, lay, sobre="piso", sombra=False)


def robo_estante(c, acoes=None, **kw):
    return W1(c, "robo", "robo_cocega", ROBO_ESTANTE[0], ROBO_ESTANTE[1], ROBO_H_E, 170, "fundo", sobre="piso", sombra=False, pena=0.0, acoes=acoes or [], **kw)


def pipo_sofa(c, acoes=None, **kw):
    kw.setdefault("olhar", "esq")
    return pipo(c, PIPO_P[0], PIPO_P[1], acoes=acoes, **kw)


# ------------------------------------------------------------------ marcos (palavras reais do timing EN)
T1_FIM = round(lin(1) - 0.04, 2)       # 3,73
T2_FIM = round(lin(2) - 0.04, 2)       # 6,98
T3_FIM = round(lin(3) - 0.04, 2)       # 10,16
T4_FIM = round(lin(4) - 0.04, 2)       # 13,89
T5_FIM = round(lin(5) - 0.04, 2)       # 17,65
FIM = TM["total"]
tickle = []
for i in range(14):                      # dedos do Jake nas costelas: tremor curto repetido
    tickle.append(dict(em=round(0.3 + i * 0.26, 2), faz="treme", dur=0.2, forca=0.006))

# ------------------------------------------------------------------ T1 (QUADRO 0)
def quadro0(c, jake_expr="neutro", jake_acoes=None, pipo_acoes=None, final=False):
    p = [humano(c, "jake", JAKE_P[0], JAKE_P[1], 1.0, jake_acoes or [], pose="sentado", expressao=jake_expr, olhar="baixo", **JAKE)]
    fr = [sofa(c), pipo_sofa(c, pipo_acoes or [])]
    return p, fr


c = m.cam(CZ1, 0.5, CY1)
p, fr = quadro0(c, jake_acoes=tickle,
                pipo_acoes=[dict(em=0.4 + i * 0.3, faz="treme", dur=0.2, forca=0.006) for i in range(10)])
tx = [T(c, "t_pele", {"en": "NOT YOUR SKIN", "pt": "NÃO É A PELE"}, 0.5, 0.15, 0.0, tam=70, cor="#FFD23F", sai=0.3)]
m.cena(0, c, "T1 You can't tickle yourself (QUADRO 0: Jake de moletom mostarda no sofa, dedos nas costelas, cara de nada; Pipo no braco do sofa imitando; robozinho com pena na estante)",
       fundo=[robo_estante(c)], personagem=p, frente=fr, textos=tx, lugar=APTO)

# ------------------------------------------------------------------ T2: try it right now
c = m.cam(CZ1, 0.5, CY1)
ce = m.cam(1.5, 0.55, 0.6)
t_nothing = tw(1, "Nothing")
tickle2 = [dict(em=T1_FIM + i * 0.2, faz="treme", dur=0.15, forca=0.01) for i in range(int((t_nothing - T1_FIM) / 0.2))]
tickle2 += [dict(em=t_nothing, faz="olha", para="camera", dur=0.2), dict(em=t_nothing, faz="expressao", para="neutro", dur=0.2)]
p, fr = quadro0(c, jake_acoes=tickle2,
                pipo_acoes=[dict(em=T1_FIM + i * 0.2, faz="treme", dur=0.15, forca=0.012) for i in range(int((t_nothing - T1_FIM) / 0.2))]
                + [dict(em=t_nothing, faz="olha", para="camera", dur=0.2)])
tx = [T(ce, "t_testa", {"en": "TRY IT NOW", "pt": "TESTA AGORA"}, 0.5, 0.15, T1_FIM + 0.2, tam=70, cor="#FFD23F", som="pop2")]
m.cena(T1_FIM, c, "T2 So try it right now (mesma sala, camera fecha no Jake: ele tenta mais rapido, para e olha para a camera, deadpan; Pipo tenta e encolhe os ombros)",
       fundo=[robo_estante(c, acoes=[dict(em=T1_FIM, faz="muda", prop="pena", para=0.0, dur=0.1)])], personagem=p, frente=fr, textos=tx, lugar=APTO,
       acoes=[dict(em=T1_FIM, faz="zoom", para=1.5, dur=T2_FIM - T1_FIM), dict(em=T1_FIM, faz="pan", para=[0.55, 0.6], dur=T2_FIM - T1_FIM)])

# ------------------------------------------------------------------ T3: cerebelo cancela
c = m.cam(1.5, 0.55, 0.6)
t_cb, t_touch, t_canc = tw(2, "cerebellum"), tw(2, "touch"), tw(2, "cancels")
p = [humano(c, "jake", JAKE_P[0], JAKE_P[1], 1.0, [dict(em=T2_FIM, faz="olha", para="cima", dur=0.3), dict(em=T2_FIM, faz="expressao", para="neutro", dur=0.2)],
            pose="sentado", expressao="neutro", olhar="camera", **JAKE)]
bal = W1(c, "cerebro", "cerebro_aq", BAL[0], BAL[1], 300, 460, "frente", parede=True, flutua="balao de pensamento (nada de apoio)", cerebelo=0.0, seta=0.0, carimbo=0.0,
         acoes=[dict(em=T2_FIM, faz="entra", jeito="pop", som="pop", dur=0.3, volume=0.5),
                dict(em=t_cb, faz="muda", prop="cerebelo", para=1.0, dur=0.5),
                dict(em=t_touch, faz="muda", prop="seta", para=1.0, dur=0.8, curva="rapido"),
                dict(em=t_canc, faz="muda", prop="carimbo", para=1.0, dur=0.25, curva="rapido")])
fr = [sofa(c), pipo_sofa(c, [dict(em=t_canc + 0.2, faz="pula", altura=0.012, som=None)], olhar="esq")]
tx = [T(c, "t_cerebelo", {"en": "CEREBELLUM: CANCELED", "pt": "CEREBELO: CANCELADO"}, 0.5, 0.15, t_cb + 0.1, tam=58, cor="#FFD23F", som="pop2")]
m.cena(T2_FIM, c, "T3 Your cerebellum sees the touch coming and cancels it (balao de pensamento com cerebro: o cerebelo acende, a seta 'toque chegando' bate no carimbo vermelho)",
       fundo=[], personagem=p, frente=[bal] + fr, textos=tx, lugar=APTO)

# ------------------------------------------------------------------ T4: o robo de cocegas na mesinha
c = m.cam(1.5, 0.55, 0.6)
ce = m.cam(1.6, 0.56, 0.66)
t_lon, t_delay, t_rob = tw(3, "London"), tw(3, "delay"), tw(3, "robot")


def mesa_e_robo(c, alav=0.0, pena=0.0, acoes_robo=None):
    mesa = W1(c, "mesinha", "mesinha_aq", MESA[0], MESA[1], MESA_H, 130, "frente", sobre="piso", sombra=False)
    robo = W1(c, "robo", "robo_cocega", ROBO_MESA[0], ROBO_MESA[1], ROBO_H_M, 170, "frente", sobre="piso", sombra=False, alavanca=alav, pena=pena, acoes=acoes_robo or [])
    return mesa, robo


mesa, robo = mesa_e_robo(c, acoes_robo=[dict(em=t_lon, faz="entra", jeito="pop", som="pop", dur=0.25, volume=0.4),
                                         dict(em=t_delay, faz="muda", prop="alavanca", para=1.0, dur=0.25, curva="rapido", som="tique", volume=0.4),
                                         dict(em=t_delay + 0.55, faz="muda", prop="pena", para=0.45, dur=0.5)])
rel = W1(c, "relogio", "relogio_aq", ROBO_MESA[0] - 150, 1890 - 113 - 35, 70, 200, "frente", parede=True, flutua="relogio de mesa sobre o tampo (circulo apoiado)", sombra=False, hora=10.0,
         acoes=[dict(em=t_delay, faz="muda", prop="hora", para=10.06, dur=0.8, curva="linear")])
p = [humano(c, "jake", JAKE_P[0], JAKE_P[1], 1.0, [dict(em=T3_FIM, faz="olha", para="esq", dur=0.3), dict(em=T3_FIM, faz="expressao", para="neutro", dur=0.2)],
            pose="sentado", expressao="neutro", olhar="esq", **JAKE)]
fr = [sofa(c), mesa, robo, rel, pipo_sofa(c, [], olhar="esq")]
tx = [T(ce, "t_delay", {"en": "+0.2 SEC DELAY", "pt": "+0,2 s DE ATRASO"}, 0.5, 0.15, t_delay, tam=64, cor="#FFD23F", som="pop2")]
m.cena(T3_FIM, c, "T4 But London scientists added a tiny delay with a tickle robot (o MESMO robozinho agora na mesinha; alavanca puxada, a pena atrasa; relogio de ponteiro tic)",
       fundo=[], personagem=p, frente=fr, textos=tx, lugar=APTO,
       acoes=[dict(em=T3_FIM, faz="zoom", para=1.6, dur=T4_FIM - T3_FIM), dict(em=T3_FIM, faz="pan", para=[0.56, 0.66], dur=T4_FIM - T3_FIM)])

# ------------------------------------------------------------------ T5: pena encosta, Jake ri, Pipo estoura
c = m.cam(1.6, 0.56, 0.66)
t_late, t_again, t_tick = tw(4, "late"), tw(4, "again"), tw(4, "ticklish")
mesa, robo = mesa_e_robo(c, alav=1.0, pena=0.45, acoes_robo=[dict(em=T4_FIM, faz="muda", prop="pena", para=1.0, dur=0.45)])
rel = W1(c, "relogio", "relogio_aq", ROBO_MESA[0] - 150, 1890 - 113 - 35, 70, 200, "frente", parede=True, flutua="relogio de mesa sobre o tampo (circulo apoiado)", sombra=False, hora=10.06)
p = [humano(c, "jake", JAKE_P[0], JAKE_P[1], 1.0, [dict(em=T4_FIM + 0.45, faz="expressao", para="gargalhada", dur=0.2), dict(em=T4_FIM + 0.45, faz="treme", dur=2.2, forca=0.01),
                                                    dict(em=T4_FIM + 0.45, faz="olha", para="cima", dur=0.3)],
            pose="sentado", expressao="neutro", olhar="esq", **JAKE)]
fr = [sofa(c), mesa, robo, rel, pipo_sofa(c, [dict(em=t_tick, faz="estoura", som="estouro"), dict(em=t_tick + 0.05, faz="pula", altura=0.05, som=None)], olhar="esq")]
m.cena(T4_FIM, c, "T5 A fifth of a second late, and their own touch got ticklish again (a pena toca atrasada; Jake DOBRA de rir; Pipo infla e ESTOURA em pipoca em 'ticklish')",
       personagem=p, frente=fr, lugar=APTO,
       acoes=[dict(em=T4_FIM, faz="zoom", para=1.3, dur=T5_FIM - T4_FIM), dict(em=T4_FIM, faz="pan", para=[0.5, 0.615], dur=T5_FIM - T4_FIM)])

# ------------------------------------------------------------------ T6: volta ao quadro 0 (loop), Pipo pipoca tenta e encolhe os ombros
c = m.cam(CZ1, 0.5, CY1)
t_fin = round(FIM - 1.75, 2)
pop = [dict(em=0.9, faz="treme", dur=0.4, forca=0.01), dict(em=1.6, faz="pula", altura=0.015, som=None), dict(em=2.1, faz="olha", para="camera", dur=0.2)]
pop = [dict(a, em=round(T5_FIM + a["em"], 2)) for a in pop]
p, fr = quadro0(c, jake_acoes=[dict(em=T5_FIM + 0.0, faz="treme", dur=0.4, forca=0.006)] + [dict(em=round(T5_FIM + 0.4 + i * 0.26, 2), faz="treme", dur=0.2, forca=0.006) for i in range(9)],
                pipo_acoes=pop)
for e in fr:
    if e.get("tipo") == "pipo":
        e["forma"] = "pipoca"
        e["y"] = round(e["y"] + (285 - 200) * e["escala"] / PY, 4)
tx = [T(c, "t_final", {"en": "Did it work on you?", "pt": "Funcionou em você?"}, 0.5, 0.15, t_fin, tam=70, cor="#FFD23F", som="pop2")]
m.cena(T5_FIM, c, "T6 A friend's touch is never on schedule, and that's why (corte seco para o quadro 0: Jake de dedos nas costelas, robo de volta na estante; Pipo pipoca tenta, nada, encolhe os ombros; pergunta na tela)",
       fundo=[robo_estante(c)], personagem=p, frente=fr, textos=tx, lugar=APTO)

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
cortes = [T1_FIM, T2_FIM, T3_FIM, T4_FIM, T5_FIM]
sfx = [[W_, round(t_ - 0.12, 2), 0.22] for t_ in cortes]
sfx += [[A + "pop-sounds/pop3.ogg", round(tw(2, "cerebellum"), 2), 0.25], [A + "pop-sounds/pop3.ogg", round(tw(4, "ticklish") + 0.6, 2), 0.25]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="aquarela", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
