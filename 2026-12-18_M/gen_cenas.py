"""cenas.json do 2026-12-18_M (arvore de Natal: dia 26 x Dia de Reis x fevereiro), estilo hq_quadrinho em TELA CHEIA (fundo_estilo False: sem paineis nem sarjeta),
lugar unico `sala_natal` com a opcao `sala_eua` (kit2d/cenarios2.py: sem arvore pintada, presentes, ventilador nem mesa), dia. Derivado de decupagem.json T1..T7,
REANCORADO no timing.json EN real (27,85 s; a decupagem estimava 25,6): fronteiras dos trechos = inicio das falas; texto/sfx nas palavras.
Adereços novos em kit2d/arvore_m.py (com teste): calendario_fev, vassoura, agulhas, placar_enquete, pergaminho_12, balao_hq, sofa_manta.
atalhos: (1) cabo de guerra = maos (mao_e/mao_d) nos galhos e no tronco, sem pose de puxar do motor; (2) tio 'deitado no sofa' = pose sentado no sofa de fundo (o `deitado` do motor e' de cama);
(3) balao medieval = desenho simples (mesa + ramos + folha FEB 2). Quando melhorar: pose `puxando` no humano2 e sala_natal com sofa proprio."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path += [os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")]
from moldes import C as MC
from moldes.C import Molde
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
MC.LUGARES["sala_eua"] = dict(cenario="sala_natal", luz="dia", paleta="pessego", extras=dict(sala_eua=True), chao_y=1400,
                              descricao="sala de Natal americana numa manha de 26/12 (janela, festao, relogio, calendario de parede, porta da frente aberta com neve)",
                              superficies={"piso": 0, "tapete": 0})
m = Molde("sala_eua", TM)
tw = m.tw
LUG = "sala_natal: sala de uma casa americana na manha de 26/12 (janela com cortina, festao no alto, calendario na parede, porta da frente aberta com neve la fora, tapete)"
PX, PY = 1080.0, 1920.0
FIM = round(TM["total"], 2)
B = [0.0] + [m.lin(i) - 0.05 for i in range(1, 7)] + [FIM]
B = [round(x, 2) for x in B]
E_H = D.escala_motor(1.0, "frente", "humano")
E_V = D.escala_motor(0.95, "frente", "humano")
E_P = D.escala_motor(0.244, "frente", "pipo")
GY = 1560                      # pes dos adultos
PIPO_Y = 1650
PAI = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="media", roupa="#2B3A67", calca="#2B3A67", sapato="#7A4B2A", estampa="listras", cabelo_extra=None)
PAI.pop("cabelo_extra")
VO = dict(idade="idoso", corpo="medio", cabelo="coque", cabelo_cor="branco", pele="clara", roupa="#8E2C3A", calca="#9AA3B5", sapato="#4A3A3A", manga="longa")
TIO = dict(idade="adulto", corpo="forte", cabelo="curto", cabelo_cor="preto", pele="morena", roupa="#2F7D4F", calca="#9AA3B5", sapato="#F2F2F2", estampa="natal", manga="longa")
ARV_S = 1.0
ARV_ALT = 500
ARV_H = (104 + 0.96 * ARV_ALT) / 2            # meia altura (base-centro) da arvore solta a escala 1


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def mw(c, wx, wy):
    return [round(v, 4) for v in c.mundo(*at(c, wx, wy))]


def W_(c, id, tipo, wx, wy, s=1.0, plano="fundo", acoes=None, **kw):
    """objeto 'solto' (parede=True): (wx, wy) = CENTRO em px de mundo."""
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, s * c.z, acoes=acoes or [], plano=plano, parede=True, flutua="objeto solto / na parede", **kw)


def hum(c, id, perfil, wx, wy, e, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, e * c.z, acoes=acoes or [], permite_sobre_rosto=True, **dict(perfil, **kw))


def pipo(c, wx=540, wy=PIPO_Y, forma=None, olhar="dir", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("acessorio", "capuz_heroi")
    kw.setdefault("sombra_larg", 1.4)
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=None, **kw)


def pill(c, tr, i, k, em, sy=0.13, tam=62, fundo="#E63946"):
    x = tr["texto_tela"][k]
    ex = {"fundo": fundo}
    if x.get("sub"):
        ex["sub"] = x["sub"]
    e = m.texto(c, f"t{i}_{k}", x["texto"], 0.5, sy, round(em, 2), tam=tam, cor="#FFFFFF", extra=ex, som=None)
    e["_sx"], e["_sy"] = 0.5, sy
    return e


def cam_de(i, cy=None):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=0.5, y=0.5)
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    if cy is not None:
        de["y"] = pa["y"] = cy
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    tr = TR[i]; t0 = B[i]; d = round(B[i + 1] - t0, 2)
    ac = []
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac = [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(e["_sx"], e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sx", None); e.pop("_sy", None)
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG, acoes=ac or None, fundo_estilo=False, **kw)


def pula(t, alt=0.012): return dict(em=round(t, 2), faz="pula", altura=alt, som=None)


def porta(c, x=900, abre=0.9, acoes=None):
    return W_(c, "porta", "porta", x, 1400 - 380, 1.0, plano="fundo", abre=abre, dentro="#DCEBFA", acoes=acoes)


def calendario(c, x=215, y=860):
    return W_(c, "calendario", "calendario_fev", x, y, 0.9, plano="fundo", mes={"en": "FEB", "pt": "FEV"})


def arvore(c, wx=560, rot=-18, s=ARV_S, acoes=None, luzes=1.0, wy=None):
    return W_(c, "arvore", "arvore_natal", wx, (GY - ARV_H * s) if wy is None else wy, s, plano="fundo", altura=ARV_ALT, luzes=luzes, rot=rot, acoes=acoes)


def agulhas_marca(c, x=380, y=GY + 10):
    return W_(c, "marca_base", "agulhas", x, y, 0.5, plano="fundo", n=14, u=0.5)


# ---------------------------------------------------------------- T1 (quadro 0): cabo de guerra pela arvore
i = 0; t0 = B[i]
c, pa, de = cam_de(i)
fundo = [calendario(c), porta(c), arvore(c, 540, -22, acoes=[dict(em=0.2, faz="treme", dur=0.6, forca=0.004)])]
pers = [hum(c, "vo", VO, 300, GY, E_V, pose="em_pe", expressao="surpreso", olhar="dir", mao_e=[215, -290], mao_d=[185, -320], acoes=[dict(em=0.3, faz="treme", dur=0.5, forca=0.003)]),
        hum(c, "pai", PAI, 790, GY, E_H, pose="em_pe", expressao="esforco", olhar="esq", mao_e=[-150, -40], mao_d=[-170, -80], acoes=[dict(em=0.3, faz="treme", dur=0.5, forca=0.004)]),
        pipo(c, 520, PIPO_Y, olhar="dir", sobrancelha=-0.4, boca="reta", acoes=[dict(em=0.6, faz="muda", prop="inclina", para=-6, dur=0.4)])]
cena(i, c, pa, de, fundo, pers, [], [pill(c, TR[i], i, 0, 0.1, sy=0.14, tam=64, fundo="#E63946")])

# ---------------------------------------------------------------- T2: time 26 varre as agulhas
i = 1; t0 = B[i]
c, pa, de = cam_de(i)
fundo = [calendario(c), porta(c), W_(c, "canto_vazio", "agulhas", 330, GY + 6, 0.55, plano="fundo", n=0, u=0.35),
         W_(c, "agulhas", "agulhas", 700, GY + 8, 0.8, plano="fundo", n=40, u=1.0,
            acoes=[dict(em=round(t0 + 0.5, 2), faz="muda", prop="u", para=0.0, dur=1.6), dict(em=round(t0 + 0.5, 2), faz="move", para=mw(c, 900, GY + 8), dur=1.6)])]
vass = W_(c, "vassoura", "vassoura", 760, GY - 150, 0.8, plano="frente", rot=-22,
          acoes=[dict(em=round(t0 + 0.4, 2), faz="muda", prop="rot", para=-8, dur=0.35), dict(em=round(t0 + 0.8, 2), faz="muda", prop="rot", para=-30, dur=0.35),
                 dict(em=round(t0 + 1.2, 2), faz="muda", prop="rot", para=-8, dur=0.35), dict(em=round(t0 + 1.6, 2), faz="muda", prop="rot", para=-30, dur=0.35)])
pers = [hum(c, "pai", PAI, 700, GY, E_H, pose="em_pe", expressao="feliz", olhar="dir", mao_e=[90, -20], mao_d=[80, -60]),
        pipo(c, 330, PIPO_Y, olhar="dir", sobrancelha=0.4, boca="reta", acoes=[dict(em=round(t0 + 0.8, 2), faz="muda", prop="inclina", para=6, dur=0.4)])]
cena(i, c, pa, de, fundo, pers, [vass], [pill(c, TR[i], i, 0, t0 + 0.1, sy=0.14)])

# ---------------------------------------------------------------- T3: so 16%: POW, Pipo estoura em 'sixteen'
i = 2; t0 = B[i]
t_16 = tw(2, "sixteen")
c, pa, de = cam_de(i)
fundo = [porta(c, 960), W_(c, "placar", "placar_enquete", 470, 930, 0.62, plano="fundo", titulo={"en": "POLL", "pt": "ENQUETE"}, v1=0.0, v2=0.0, v3=0.0, pct1="", pct2="", pct3="", **{"pow": 0.0},
                          rot1={"en": "DEC 26", "pt": "DIA 26"}, rot2={"en": "JAN 6", "pt": "DIA 6"}, rot3={"en": "FEB 2", "pt": "FEV 2"},
                          acoes=[dict(em=round(t_16 - 0.1, 2), faz="entra", jeito="pop", som=None),
                                 dict(em=round(t_16 - 0.1, 2), faz="muda", prop="v1", para=0.14, dur=0.5), dict(em=round(t_16 - 0.1, 2), faz="muda", prop="pow", para=1.0, dur=0.3)])]
fundo[1]["pct1"] = "16%"
pers = [hum(c, "pai", PAI, 790, GY, E_H, pose="em_pe", expressao="surpreso", olhar="esq", mao_e=[-70, 40], mao_d=[-60, 0]),
        pipo(c, 330, PIPO_Y, olhar="dir", sobrancelha=1.2, boca="o",
             acoes=[dict(em=round(t_16 - 0.7, 2), faz="treme", dur=0.65, forca=0.008), dict(em=round(t_16 + 0.25, 2), faz="estoura", som="estouro")])]
vass = W_(c, "vassoura", "vassoura", 690, GY - 170, 0.8, plano="frente", rot=-6)
cena(i, c, pa, de, fundo, pers, [vass], [pill(c, TR[i], i, 0, t_16 - 0.1, sy=0.13, tam=64, fundo="#7A3FA0")])

# ---------------------------------------------------------------- T4: 61% Dia de Reis; a vo arrasta a arvore de volta: BAD LUCK
i = 3; t0 = B[i]
t_bad = tw(3, "bad")
c, pa, de = cam_de(i)
fundo = [calendario(c, y=780), W_(c, "placar", "placar_enquete", 760, 900, 0.6, plano="fundo", titulo={"en": "POLL", "pt": "ENQUETE"}, v1=0.14, v2=0.0, v3=0.0, pct1="16%", pct2="", pct3="",
                          rot1={"en": "DEC 26", "pt": "DIA 26"}, rot2={"en": "JAN 6", "pt": "DIA 6"}, rot3={"en": "FEB 2", "pt": "FEV 2"},
                          acoes=[dict(em=round(t0 + 0.2, 2), faz="muda", prop="v2", para=0.85, dur=0.9), dict(em=round(t0 + 0.9, 2), faz="muda", prop="pct2", para="61%", dur=0.01)]),
         arvore(c, 590, -4, acoes=[dict(em=round(t0 + 0.2, 2), faz="treme", dur=1.5, forca=0.002)])]
bal = W_(c, "balao_bad", "balao_hq", 300, 880, 0.7, plano="frente", modo="fala", conteudo="espelho", texto={"en": "BAD LUCK!", "pt": "DÁ AZAR!"},
         acoes=[dict(em=round(t_bad - 0.1, 2), faz="entra", jeito="pop", som=None)])
bal["alpha"] = 1.0
pers = [hum(c, "vo", VO, 330, GY, E_V, pose="apontando", aponta_para=[0.5, -1.0], expressao="feliz", olhar="camera", acoes=[pula(t_bad, 0.01)]),
        pipo(c, 740, PIPO_Y, forma="pipoca", olhar="esq", acoes=[pula(t0 + 0.6, 0.02), pula(t0 + 1.8, 0.02)])]
cena(i, c, pa, de, fundo, pers, [bal], [pill(c, TR[i], i, 0, t0 + 0.2, sy=0.14, fundo="#2A6FDB")])

# ---------------------------------------------------------------- T5: doze dias desde 567
i = 4; t0 = B[i]
c, pa, de = cam_de(i)
t_12 = tw(4, "twelve")
fundo = [arvore(c, 200, 0, s=0.9, wy=GY - ARV_H * 0.9), porta(c, 920, abre=0.5),
         W_(c, "pergaminho", "pergaminho_12", 540, 760, 0.8, plano="fundo", u=0.0, selo="567",
            acoes=[dict(em=round(t0 + 0.2, 2), faz="muda", prop="u", para=1.0, dur=1.1)])]
pers = [hum(c, "vo", VO, 800, GY, E_V, pose="apontando", aponta_para=[-0.6, -0.8], expressao="feliz", olhar="esq"),
        pipo(c, 520, PIPO_Y, forma="pipoca", olhar="cima", acoes=[pula(t_12, 0.02), pula(t_12 + 0.35, 0.02)])]
cena(i, c, pa, de, fundo, pers, [], [pill(c, TR[i], i, 0, t0 + 0.2, sy=0.14, fundo="#1F3A6B")])

# ---------------------------------------------------------------- T6: fevereiro: tio no sofa sorri, balao medieval
i = 5; t0 = B[i]
t_med = tw(5, "medieval")
c, pa, de = cam_de(i, cy=0.6)
fundo = [W_(c, "calendario", "calendario_fev", 250, 990, 1.1, plano="fundo", mes={"en": "FEB", "pt": "FEV"}),
         W_(c, "sofa", "sofa_manta", 520, GY + 10, 0.85, plano="fundo"),
         W_(c, "balao_med", "balao_hq", 560, 790, 0.8, plano="fundo", modo="pensa", conteudo="salao", texto={"en": "FEB 2", "pt": "FEV 2"},
            acoes=[dict(em=round(t_med - 0.1, 2), faz="entra", jeito="pop", som=None)])]
pers = [hum(c, "tio", TIO, 520, GY - 70, E_H, pose="sentado", assento=False, expressao="charmoso", olhar="camera", acoes=[dict(em=round(t_med, 2), faz="muda", prop="expressao", para="feliz", dur=0.1)]),
        pipo(c, 320, PIPO_Y, forma="pipoca", olhar="cima", boca="o", aponta_para=[0.0, -1.0], acoes=[pula(t0 + 0.9, 0.02)])]
cena(i, c, pa, de, fundo, pers, [], [pill(c, TR[i], i, 0, tw(5, "February"), sy=0.14, tam=40, fundo="#E3A82B")])

# ---------------------------------------------------------------- T7: volta ao quadro 0; Pipo 'hmm', pula, pisca, estouro
i = 6; t0 = B[i]
tp = round(TR[6]['sfx'][1]['em'] - 0.25, 2)     # estouro visual = sfx do estouro da decupagem (26,9 s)
c, pa, de = cam_de(i)
fundo = [calendario(c), porta(c), arvore(c, 540, -22)]
pers = [hum(c, "vo", VO, 300, GY, E_V, pose="em_pe", expressao="surpreso", olhar="dir", mao_e=[215, -290], mao_d=[185, -320]),
        hum(c, "pai", PAI, 790, GY, E_H, pose="em_pe", expressao="esforco", olhar="esq", mao_e=[-150, -40], mao_d=[-170, -80]),
        pipo(c, 520, PIPO_Y, forma="pipoca", olhar="esq", boca="reta", sobrancelha=0.8,
             acoes=[dict(em=round(t0 + 0.6, 2), faz="olha", para="dir"), dict(em=round(t0 + 1.2, 2), faz="olha", para="camera"), dict(em=round(t0 + 1.6, 2), faz="gira", para=-8, dur=0.2),
                    dict(em=round(t0 + 1.8, 2), faz="gira", para=8, dur=0.2), dict(em=round(t0 + 2.0, 2), faz="gira", para=0, dur=0.2),
                    pula(tp, 0.03), dict(em=round(tp + 0.2, 2), faz="pisca", dur=0.3), dict(em=round(tp + 0.25, 2), faz="estoura", som="estouro")])]
cena(i, c, pa, de, fundo, pers, [], [pill(c, TR[i], i, 0, TR[6]["texto_tela"][0]["em"], sy=0.14, tam=46, fundo="#1F3A6B")])

A = "assets/sfx/"
S = dict(corte=(A + "a-slide-pop-sound/slidepop_0.mp3", 0.25), whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), swoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2),
         vassoura=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.25), pow=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.4), plim=(A + "pop-sounds/pop4.ogg", 0.3),
         papel_desenrola=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), hmm=(A + "80-cc0-creature-sfx/cute_03.ogg", 0.3))
OLD = [0.0, 4.55, 6.75, 9.75, 14.15, 18.25, 22.65]


def abs_t(i, em):
    if B[i] - 0.6 <= em <= B[i + 1]:      # decupagem ja em tempos REAIS (retemporizada 18/12)
        return round(max(em, B[i]), 2)
    rel = em - OLD[i] if em >= OLD[i] - 0.05 else em
    return round(B[i] + max(0.0, rel), 2)


sfx = [[S[s["som"]][0], abs_t(i, s["em"]), S[s["som"]][1]] for i, t in enumerate(TR) for s in t["sfx"] if s["som"] in S]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1, estilo="hq_quadrinho")
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas], "FIM", FIM)
