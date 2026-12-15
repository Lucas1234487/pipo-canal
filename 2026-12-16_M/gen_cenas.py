"""cenas.json do 2026-12-16_M (presente repassado: grosseria ou esperteza?), estilo isometrico_lofi, lugar unico `sala` (sala de Natal, noite; kit2d/estilos/lofi_lugares.py).
Derivado de decupagem.json T1..T7, reancorado no timing.json EN real. Posicoes em px de MUNDO (1080x1920); at() projeta pela camera da cena.
Adereços novos do kit (com teste): kit2d/estilos/lofi_presente.py (vela_pote, etiqueta_presente, envelope_cash, poltrona_lofi, mesa_centro, caneca_best).
atalho: a sala da biblioteca ja traz arvore (fundo, direita), sofa e lareira; a arvore da decupagem (x 0,14) e' a do fundo (x ~0,79) e a poltrona fica em frente a ela; quando
a decupagem pede 'mesinha' e 'poltrona' sao adereços do kit. GB=1 gera o gancho B (T1_B da decupagem, falas em timing_b.json)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path.append(os.path.join(REPO, "kit2d")); sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
from moldes.C import Molde
from estilos.isometrico_lofi import iso
from estilos import lofi_lugares as LL
import decupagem as D

GB = os.environ.get("GB") == "1"
TM = json.load(open(f"{HERE}/timing{'_b' if GB else ''}.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = [dict(t) for t in DEC["trechos"]]
if GB:
    t1b = dict(DEC["gancho_b"]["T1_B"])
    TR[0] = t1b
FIM = TM["total"]
PX, PY = 1080.0, 1920.0
MC.LUGARES["sala_lofi"] = dict(cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1500, descricao="sala de Natal isometrica lofi", superficies={"piso": 0, "mesa": 0})
m = Molde("sala_lofi", TM)
m.BASE.update({k: v[0] for k, v in LL.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin
LUG = "sala: sala de Natal isometrica a noite (arvore com pisca-pisca, tapete, lareira, janela com cortina, sofa) com mesinha e poltrona"

# ---- inicio de cada trecho = inicio da fala - 0,04 (como a decupagem reancorada)
B = [0.0] + [round(lin(i) - 0.04, 2) for i in range(1, 7)] + [round(FIM, 2)]
T1, T2, T3, T4, T5, T6, T7, FIM_ = B

E_H = D.escala_motor(1.0, "frente", "humano")
E_PIPO = D.escala_motor(0.244, "frente", "pipo")
JESS = dict(idade="adulto", corpo="medio", cabelo="longo", cabelo_cor="castanho", pele="media", roupa="#E0A526", calca="#3F5F8F", sapato="#F2F2F2")
CAROL = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="grisalho", pele="clara", roupa="#8E2C3A", calca="#2B2B38", sapato="#2B2B2B")
TIO = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="clara", roupa="#2B4C7E", calca="#2B2B38", sapato="#2B2B2B")
PRIMO = dict(idade="adulto", corpo="magro", cabelo="curto", cabelo_cor="loiro", pele="media", roupa="#8A8F98", calca="#2B2B38", sapato="#F2F2F2")

# posicoes de MUNDO (px): pes / base
JESS_P = (300, 1520)
MESA_P = (560, 1590)            # base da mesinha; tampo em y = 1590 - 150
TAMPO = MESA_P[1] - 150
PIPO_P = (MESA_P[0], TAMPO + 6)
CHAIR_P = (840, 1500)
CAROL_P = (840, 1500)
TIO_P, PRIMO_P = (780, 1380), (600, 1380)


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, e=1.0, lay="frente", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, e * c.z, plano=lay, parede=True, flutua="apoiado no piso/mesa: " + id, **kw)


def hum(c, id, perfil, pos, acoes=None, esc=1.0, **kw):
    sx, sy = at(c, *pos)
    return m.humano(c, id, sx, sy, E_H * esc * c.z, acoes=acoes or [], sobre="piso", permite_sobre_rosto=True, **dict(perfil, **kw))


def pipo(c, pos=PIPO_P, forma=None, olhar="esq", acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw.setdefault("acessorio", "coroa_papelao")
    kw.setdefault("sombra_larg", 1.4)
    return m.pipo(c, sx, sy, E_PIPO * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="mesa", **kw)


def T(c, id, s, em, sy=0.12, tam=66, sai=None, cor="#FFD23F", **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, 0.5, sy, em, tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy
    return d


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=0.5, y=0.55)
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    t0, t1 = B[i], B[i + 1]
    d = round(t1 - t0, 2)
    ac = []
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac = [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:    # o texto acompanha a camera (fica no mesmo lugar da tela)
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(0.5, e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None)
    m.cena(t0, c, f"{TR[i]['id']} {TR[i]['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG, acoes=ac, **kw)


PULA = lambda t, alt=0.012: dict(em=round(t, 2), faz="pula", altura=alt, som=None)


def mao(pos, wx, wy, esc=1.0, sentado=False):
    """Mao do humano (pes em pos) no ponto de MUNDO (wx, wy): coordenadas locais do motor (sentado: o corpo desce ~58 px de mundo)."""
    e = E_H * esc
    return [round((wx - pos[0]) / e), round((wy - (pos[1] - 338 * e)) / e - (72 if sentado else 0))]


def pill(c, id, s, em, sy=0.12, tam=62, sai=None, fundo=None, cor="#FFFFFF"):
    d = T(c, id, s, em, sy=sy, tam=tam, sai=sai, cor=cor)
    if fundo:
        d["fundo"] = fundo
    return d


def poltrona(c):
    return O(c, "poltrona", "poltrona_lofi", CHAIR_P[0], CHAIR_P[1] + 30, 0.95, lay="fundo")


def mesa(c):
    return O(c, "mesinha", "mesa_centro", MESA_P[0], MESA_P[1], 1.0, lay="frente")


def jess(c, acoes=None, segura=True, **kw):
    kw.setdefault("pose", "sentado")
    if segura:
        kw.setdefault("mao_d", mao(JESS_P, VELA_J[0] + 48, VELA_J[1] + 55, sentado=True))
        kw.setdefault("mao_e", mao(JESS_P, VELA_J[0] - 48, VELA_J[1] + 55, sentado=True))
    return hum(c, "jess", JESS, JESS_P, acoes, **kw)


def carol(c, pose="sentado", acoes=None, pos=CAROL_P, **kw):
    return hum(c, "carol", CAROL, pos, acoes, pose=pose, **kw)


def caneca(c, pos=CAROL_P, wx=-120, wy=-40, **kw):
    """Caneca na mao de Carol sentada (mao_e na tela ~ (pos.x + wx, ...))."""
    return O(c, "caneca", "caneca_best", pos[0] - 125, pos[1] - 165, 0.55, lay="frente", **kw)


CANE_E = [-150, 10]     # mao esquerda (da tela) de Carol, local
VELA_J = (JESS_P[0] + 150, JESS_P[1] - 190)           # vela nas maos da Jess (mundo)


def vela(c, wx=VELA_J[0], wy=VELA_J[1], laco=1.0, acoes=None, etiqueta=True, e=0.55):
    return O(c, "vela", "vela_pote", wx, wy + 100 * e, e, lay="frente", laco=laco, etiqueta=etiqueta, acoes=acoes or [])


def base_scene(i, c, pa, de, pers, fr, tx, fundo_extra=(), **kw):
    cena(i, c, pa, de, [poltrona(c)] + list(fundo_extra), pers, [mesa(c)] + list(fr), tx, **kw)


# ---------------- T1 (quadro 0)
c, pa, de = cam_de(0)
if not GB:
    pers = [jess(c, expressao="chocado", olhar="baixo", acoes=[dict(em=0.3, faz="treme", dur=0.4, forca=0.004)]),
            carol(c, expressao="feliz", olhar="esq", mao_e=CANE_E),
            pipo(c, olhar="esq", sobrancelha=-0.2, boca="reta")]
    base_scene(0, c, pa, de, pers, [vela(c), caneca(c)], [T(c, "t_regift", {"en": "WHO REGIFTED THIS?", "pt": "QUEM REPASSOU ISSO?"}, 0.2)])
else:
    pers = [jess(c, expressao="desconfiado", olhar="dir"), carol(c, expressao="feliz", olhar="esq", mao_e=CANE_E),
            pipo(c, olhar="esq", sobrancelha=-0.3, boca="reta", acoes=[dict(em=0.3, faz="muda", prop="inclina", para=-8, dur=0.4)])]
    et = O(c, "etiqueta", "etiqueta_presente", JESS_P[0] + 190, JESS_P[1] - 520, 0.62, lay="frente", nomes=["To: Carol", "To: Mike"], para="To: Jess", inclina=-5)
    base_scene(0, c, pa, de, pers, [et, vela(c, JESS_P[0] - 60, JESS_P[1] - 220, etiqueta=False), caneca(c)], [T(c, "t_whose", {"en": "WHOSE GIFT IS THIS?", "pt": "DE QUEM ERA ISSO?"}, 0.2)])

# ---------------- T2: a vela passa de mao em mao, laco cada vez maior
c, pa, de = cam_de(1)
TIO_M, PRI_M = (TIO_P[0] - 150, TIO_P[1] - 250), (PRIMO_P[0] - 150, PRIMO_P[1] - 250)
def mw(c, x, y):
    return [round(v, 4) for v in c.mundo(*at(c, x, y))]
t_new = tw(1, "New")
pers = [hum(c, "tio", TIO, TIO_P, pose="em_pe", expressao="sorriso", olhar="esq", mao_e=mao(TIO_P, TIO_M[0], TIO_M[1])),
        hum(c, "primo", PRIMO, PRIMO_P, pose="em_pe", expressao="neutro", olhar="esq", mao_e=mao(PRIMO_P, PRI_M[0], PRI_M[1])),
        jess(c, expressao="confuso", olhar="dir", segura=False),
        pipo(c, olhar="esq", sobrancelha=0.3, boca="reta", acoes=[dict(em=round(T2 + 0.5, 2), faz="muda", prop="inclina", para=-6, dur=0.3)])]
v2 = vela(c, TIO_M[0], TIO_M[1], laco=1.0, acoes=[
    dict(em=round(T2 + 0.35, 2), faz="move", para=mw(c, PRI_M[0], PRI_M[1] + 55), dur=0.55, curva="suave"),
    dict(em=round(T2 + 0.9, 2), faz="muda", prop="laco", para=1.7, dur=0.25),
    dict(em=round(T2 + 1.45, 2), faz="move", para=mw(c, VELA_J[0], VELA_J[1] + 55), dur=0.55, curva="suave"),
    dict(em=round(T2 + 2.0, 2), faz="muda", prop="laco", para=2.5, dur=0.25)], e=0.5)
base_scene(1, c, pa, de, pers, [v2], [])

# ---------------- T3: a tia levanta e ergue o dedo; tres carimbos
c, pa, de = cam_de(2)
tr_, tk_, ch_ = tw(2, "rude"), tw(2, "Tacky"), tw(2, "Cheap")
pers = [carol(c, pose="apontando", aponta_para=[0.15, -0.9], expressao="indignado", olhar="camera", pos=(CAROL_P[0] - 60, CAROL_P[1] - 20),
              acoes=[dict(em=round(t_, 2), faz="treme", dur=0.3, forca=0.004) for t_ in (tr_, tk_, ch_)]),
        pipo(c, olhar="dir", sobrancelha=0.2, boca="reta", acoes=[dict(em=round(tk_ - 0.2, 2), faz="muda", prop="inclina", para=-5, dur=0.4)])]
tx = [pill(c, "s_rude", {"en": "RUDE", "pt": "FEIO"}, round(tr_ - 0.05, 2), sy=0.10, tam=56, cor="#FFFFFF"),
      pill(c, "s_tacky", {"en": "TACKY", "pt": "BREGA"}, round(tk_ - 0.05, 2), sy=0.17, tam=56, cor="#FFFFFF"),
      pill(c, "s_cheap", {"en": "CHEAP", "pt": "MÃO DE VACA"}, round(ch_ - 0.05, 2), sy=0.24, tam=56, cor="#FFFFFF")]
for d_ in tx:
    d_["extra"] = None
base_scene(2, c, pa, de, pers, [], tx)

# ---------------- T4: 'But': a sala levanta a mao; Pipo estoura em 'forty-two'
c, pa, de = cam_de(3)
t_42 = tw(3, "forty-two")
mao_l = lambda: dict(pose="acenando")
pers = [hum(c, "tio", TIO, TIO_P, pose="acenando", expressao="culpado", olhar="camera"),
        hum(c, "primo", PRIMO, PRIMO_P, pose="acenando", expressao="sorriso", olhar="camera"),
        jess(c, expressao="envergonhado", olhar="camera", mao_d=[100, -300]),
        carol(c, expressao="envergonhado", olhar="baixo", pose="acenando", pos=(CAROL_P[0] + 50, CAROL_P[1])),
        pipo(c, olhar="dir", sobrancelha=1.2, boca="o",
             acoes=[dict(em=round(t_42 - 0.7, 2), faz="treme", dur=0.65, forca=0.008), dict(em=round(t_42 + 0.05, 2), faz="estoura", som="estouro")])]
base_scene(3, c, pa, de, pers, [vela(c, JESS_P[0] + 110, JESS_P[1] - 110, laco=2.5)], [T(c, "t_42", {"en": "42% PLAN TO REGIFT", "pt": "42% VÃO REPASSAR"}, round(T4 + 0.35, 2), tam=62)])

# ---------------- T5: envelope vazio 'CASH?'
c, pa, de = cam_de(4)
ENV_J = (JESS_P[0] + 150, JESS_P[1] - 300)
pers = [jess(c, expressao="sem_graca", olhar="dir", segura=False, mao_d=mao(JESS_P, ENV_J[0] + 40, ENV_J[1] + 40, sentado=True), mao_e=mao(JESS_P, ENV_J[0] - 40, ENV_J[1] + 40, sentado=True)),
        carol(c, expressao="constrangido", olhar="esq", mao_e=CANE_E),
        pipo(c, forma="pipoca", olhar="esq", boca="o", sobrancelha=0.8, acoes=[dict(em=round(T5 + 0.5, 2), faz="treme", dur=0.4, forca=0.006)])]
env = O(c, "envelope", "envelope_cash", ENV_J[0], ENV_J[1], 0.5, lay="frente")
base_scene(4, c, pa, de, pers, [env, caneca(c)], [T(c, "t_67", {"en": "67%: ASKING FOR CASH = RUDE", "pt": "67%: PEDIR DINHEIRO = FEIO"}, round(T5 + 0.3, 2), tam=50)])

# ---------------- T6: a etiqueta 'To: Carol' riscada na camera; Carol esconde o rosto
c, pa, de = cam_de(5)
de.update(zoom=1.35, x=0.42, y=0.6); pa.update(zoom=1.6, x=0.62, y=0.6)
c = m.cam(de["zoom"], de["x"], de["y"])
TAG_J = (JESS_P[0] + 150, JESS_P[1] - 470)
pers = [jess(c, expressao="desconfiado", olhar="dir", segura=False, mao_d=mao(JESS_P, TAG_J[0] + 5, TAG_J[1] + 175, sentado=True), mao_e=mao(JESS_P, VELA_J[0] - 90, VELA_J[1] + 55, sentado=True)),
        carol(c, expressao="flagrado", olhar="baixo", mao_e=CANE_E, acoes=[dict(em=round(T6 + 1.6, 2), faz="muda", prop="expressao", para="envergonhado", dur=0.3)]),
        pipo(c, forma="pipoca", olhar="dir", boca="o", sobrancelha=1.0)]
et = O(c, "etiqueta", "etiqueta_presente", TAG_J[0], TAG_J[1], 0.6, lay="frente", nomes=["To: Carol"], para="", inclina=-5,
       acoes=[dict(em=round(T6 + 0.2, 2), faz="entra", jeito="pop", som=None)])
cn = caneca(c, permite_sobre_rosto=True, acoes=[dict(em=round(T6 + 1.5, 2), faz="move", para=mw(c, CAROL_P[0] - 40, CAROL_P[1] - 330), dur=0.6, curva="suave")])
base_scene(5, c, pa, de, pers, [et, cn, vela(c, VELA_J[0], VELA_J[1] + 30, e=0.5)], [])

# ---------------- T7: quadro 0 + Pipo pesa etiqueta x envelope + assinatura
c, pa, de = cam_de(6)
pers = [jess(c, expressao="chocado", olhar="baixo"),
        carol(c, expressao="feliz", olhar="esq", mao_e=CANE_E),
        pipo(c, forma="pipoca", olhar="esq", boca="reta", aponta_para=[0.0, -0.4],
             acoes=[dict(em=round(T7 + 0.1, 2), faz="muda", prop="inclina", para=-6, dur=0.2),
                    dict(em=round(FIM - 1.0, 2), faz="pula", altura=0.03, som=None), dict(em=round(FIM - 0.8, 2), faz="pisca", dur=0.3),
                    dict(em=round(FIM - 0.7, 2), faz="estoura", som="estouro")])]
PP = (PIPO_P[0], PIPO_P[1] - 150)
etq = O(c, "etq_pipo", "etiqueta_presente", PP[0] - 70, PP[1], 0.2, lay="frente", nomes=["To: Carol"], para="",
        acoes=[dict(em=round(T7 + 0.3, 2), faz="move", para=mw(c, PP[0] - 70, PP[1] - 30), dur=0.5, curva="suave"), dict(em=round(T7 + 0.9, 2), faz="move", para=mw(c, PP[0] - 70, PP[1] + 20), dur=0.5, curva="suave")])
env2 = O(c, "env_pipo", "envelope_cash", PP[0] + 70, PP[1], 0.2, lay="frente",
         acoes=[dict(em=round(T7 + 0.3, 2), faz="move", para=mw(c, PP[0] + 70, PP[1] + 20), dur=0.5, curva="suave"), dict(em=round(T7 + 0.9, 2), faz="move", para=mw(c, PP[0] + 70, PP[1] - 30), dur=0.5, curva="suave")])
base_scene(6, c, pa, de, pers, [vela(c), caneca(c), etq, env2], [T(c, "t_final", {"en": "Regifting: smart or rude?", "pt": "Repassar presente: esperteza ou grosseria?"}, round(T7, 2), tam=50)])

# ---------------- monta
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), toc=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3),
         ding=(A + "pop-sounds/pop4.ogg", 0.3), hmm_pipo=(A + "80-cc0-creature-sfx/cute_03.ogg", 0.3), carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.4),
         papel_rasgando=(A + "air-whoosh/whoosh_1passada.ogg", 0.15), grilo=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.15))
sfx = [[S[s["som"]][0], round(B[i] + s["em"], 2), S[s["som"]][1]] for i, t in enumerate(TR) for s in t.get("sfx", []) if s["som"] in S]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="isometrico_lofi", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
