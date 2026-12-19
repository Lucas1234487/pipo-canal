"""cenas.json do 2026-12-20_M (Papai Noel: magia ou mentira?; epilogo do arco 'A carta da Pipo'), estilo isometrico_lofi, lugar unico `sala` (biblioteca fixa), narracao PT.
Derivado de decupagem.json T1..T7 = cenas 0..6, REANCORADO no timing.json PT real (inicio = inicio da fala - 0,04; textos/sfx = offset da decupagem dentro do trecho).
Posicoes em px de MUNDO (1080x1920); y = apoio (pes/base). Pecas novas do kit (com teste): kit2d/biscoitos_m.py (prato_biscoitos, farelo_trilha, luz_lado).
atalhos: (1) 'luz dividida' do T2 = dois retangulos translucidos (luz_lado) atras dos personagens, nao a linha fina; (2) 'camera lenta' do estouro = congela + treme + flash;
(3) a 2a trilha de farelo sai pela borda de baixo (a sala lofi nao tem porta); (4) pintinho = bicho galinha escala ~0,06 (E_PT); (5) farelo na barba/meia = pontinhos soltos (farelo_trilha n=3).
Quando melhorar: biscoito que some com animacao; farelo preso na barba do humano."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
from moldes.C import Molde
from estilos.isometrico_lofi import iso  # noqa: F401
from estilos import lofi_lugares as LL
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = [dict(t) for t in DEC["trechos"]]
FIM = TM["total"]
PX, PY = 1080.0, 1920.0
MC.LUGARES["sala_lofi"] = dict(cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1500, descricao="sala de Natal isometrica lofi", superficies={"piso": 0, "mesa": 0, "sofa": 0})
m = Molde("sala_lofi", TM)
m.usa_decupagem(DEC)
m.BASE.update({k: v[0] for k, v in LL.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin
LUG = "sala: sala de Natal isometrica a noite (arvore com pisca-pisca, tapete, lareira com meias, janela com cortina, sofa) com mesinha e prato de biscoitos"

B = [0.0] + [round(lin(i) - 0.04, 2) for i in range(1, 7)] + [round(FIM, 2)]

E_H = D.escala_motor(1.0, "frente", "humano")
E_PIPO = D.escala_motor(0.244, "frente", "pipo")
E_PT = 0.12
PAI = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="media", roupa="#C8322E", calca="#2B2B38", sapato="#2B2B2B", manga="longa")
MAE = dict(idade="adulto", corpo="medio", cabelo="rabo", cabelo_cor="castanho_escuro", pele="clara", roupa="#2F6F5E", calca="#3F5F8F", sapato="#F2F2F2", manga="longa")
BARBA = dict(barba=True, cabelo_cor="branco")

MESA_P = (560, 1590)
TAMPO = MESA_P[1] - 150
PRATO_P = (MESA_P[0] + 10, TAMPO + 4)
PIPO_P = (190, 1450)
PINT_P = (285, 1440)
PAI_X, MAE_X, CH = 700, 880, 1500


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, e=1.0, lay="frente", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, e * c.z, plano=lay, parede=True, flutua="apoiado/solto: " + id, **kw)


def hum(c, id, perfil, pos, acoes=None, esc=1.0, **kw):
    sx, sy = at(c, *pos)
    return m.humano(c, id, sx, sy, E_H * esc * c.z, acoes=acoes or [], sobre="piso", **dict(perfil, **kw))


def pipo(c, pos=PIPO_P, acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw.setdefault("sombra_larg", 1.4)
    return m.pipo(c, sx, sy, E_PIPO * c.z, acoes=acoes or [], forma="pipoca", sobre="sofa" if pos[1] < 1500 else "piso", **dict(dict(olhar="dir"), **kw))


def carimbo(c, pos=PIPO_P, k=1.0, **kw):
    return O(c, "carimbo_testa", "cartaz_papel", pos[0], pos[1] - 100, k, w=96, h=24, papel="#F7E9E4", carimbo="DEVOLVER AO REMETENTE", tam_carimbo=11, **kw)


def pint(c, pos=PINT_P, acoes=None, **kw):
    sx, sy = at(c, *pos)
    return m.obj(c, "pintinho", "bicho", sx, sy, E_PT * c.z, plano="frente", especie="galinha", vista="frente", expressao=kw.pop("expressao", "feliz"), olhar=kw.pop("olhar", "dir"), acoes=acoes or [], parede=True, flutua="pintinho no sofa/chao", **kw)


def T(c, id, s, em, sy=0.13, tam=60, sai=None, cor="#FFD23F", **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, 0.5, sy, round(em, 2), tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy
    return d


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    for q in (de, pa):   # atalho: a camera da decupagem (y 0,6) e' do cenario ideal; aqui o chao esta em y~1500 do mundo: sobe a camera para os pes ficarem na tela
        q["y"] = round(q["y"] + 0.12, 3)
        q["x"] = round(min(max(q["x"], 0.5 / q["zoom"]), 1 - 0.5 / q["zoom"]), 3)
        q["y"] = round(min(max(q["y"], 0.5 / q["zoom"]), 1 - 0.5 / q["zoom"]), 3)
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    t0, t1 = B[i], B[i + 1]
    d = round(t1 - t0, 2)
    ac = list(kw.pop("acoes", []))
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac += [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(0.5, e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None)
    m.cena(t0, c, f"{TR[i]['id']} {TR[i]['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG, acoes=ac, **kw)


def txs(c, i, tam=60):
    """textos de tela do trecho i, com o 'em' reancorado (offset da decupagem dentro do trecho)."""
    out = []
    for k, t in enumerate(TR[i]["texto_tela"]):
        em = B[i] + max(0.0, t["em"] - TR[i]["inicio"])
        pt = t["texto"]["pt"]
        out.append(T(c, f"t{i + 1}_{k}", t["texto"], em, sy=t["posicao"]["y"], tam=tam if len(pt) < 20 else 50))
    return out


pula = lambda t, alt=0.02, **k: dict(em=round(t, 2), faz="pula", altura=alt, **k)
muda = lambda t, prop, para, dur=0.3: dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)
treme = lambda t, dur=0.4, f=0.004: dict(em=round(t, 2), faz="treme", dur=dur, forca=f)


def mao(pos, wx, wy, esc=1.0):
    e = E_H * esc
    return [round((wx - pos[0]) / e), round((wy - (pos[1] - 338 * e)) / e)]


def mesa(c): return O(c, "mesinha", "mesa_centro", MESA_P[0], MESA_P[1], 1.0, lay="frente")


def prato(c, n, **kw): return O(c, "prato", "prato_biscoitos", PRATO_P[0], PRATO_P[1] + 22 * 0.8, 0.8, lay="frente", n=n, **kw)


def presente(c, wx, wy, e=0.9, **kw): return O(c, "presente", "presente", wx, wy, e, lay="frente", cor="#C8322E", fita="#FFD21F", **kw)


def farelo_l(c, acesa=1.0, **kw):   # da mesinha ate a lareira (direita, atras)
    return O(c, "farelo_lareira", "farelo_trilha", 790, 1545, 1.0, lay="frente", n=9, larg=330, incl=-0.25, acesa=acesa, **kw)


def farelo_s(c, acesa=1.0, **kw):   # da mesinha saindo pela borda de baixo a esquerda
    return O(c, "farelo_saida", "farelo_trilha", 330, 1700, 1.0, lay="frente", n=9, larg=520, incl=0.35, acesa=acesa, **kw)


def pp(c, pos=PIPO_P, olhar="dir", acoes=None, **kw):
    """Pipo + carimbo juntos (o carimbo acompanha o movimento dela)."""
    P = pipo(c, pos, olhar=olhar, acoes=acoes, **kw)
    return P, carimbo(c, pos)


def pai(c, pos=(PAI_X, CH), **kw): return hum(c, "pai", dict(PAI, **BARBA), pos, **kw)
def mae(c, pos=(MAE_X, CH), **kw): return hum(c, "mae", MAE, pos, **kw)


# ============================================ T1 quadro 0
i = 0
c, pa, de = cam_de(i)
PAI0, MAE0 = (PAI_X - 20, CH), (MAE_X + 20, CH)
P, CR = pp(c, olhar="dir", sobrancelha=-0.4, boca="reta")
pers = [pai(c, PAI0, pose="em_pe", expressao="nervoso", olhar="camera", mao_d=mao(PAI0, PAI0[0] + 50, PAI0[1] - 330), mao_e=mao(PAI0, PAI0[0] - 50, PAI0[1] - 330), acoes=[treme(0.3)]),
        mae(c, MAE0, pose="bracos_cruzados", expressao="bravo", olhar="esq"), P, pint(c, olhar="esq")]
fr = [mesa(c), prato(c, 5), CR, presente(c, PAI0[0], PAI0[1] - 330, 0.55),
      O(c, "farelo_barba", "farelo_trilha", PAI0[0], PAI0[1] - 475, 1.0, lay="frente", n=4, larg=40),
      O(c, "meia_farelo", "farelo_trilha", 806, 1000, 1.0, lay="fundo", n=3, larg=30)]
cena(i, c, pa, de, [], pers, fr, txs(c, i))

# ============================================ T2 cena grandiosa 1: a luz corta a sala ao meio
i = 1
c, pa, de = cam_de(i)
t0 = B[i]
P, CR = pp(c, olhar="dir", sobrancelha=0.2, boca="reta", acoes=[muda(t0 + 0.9, "olhar", "esq", 0.1), muda(t0 + 1.6, "olhar", "dir", 0.1)])
dour = O(c, "luz_dourada", "luz_lado", 790, 1250, 1.0, lay="fundo", largura=560, altura=1500, cor="#FFD58A", alfa=0.30, neve=1, acoes=[dict(em=round(t0 + 0.1, 2), faz="entra", jeito="pop", som=None)])
azul = O(c, "luz_azul", "luz_lado", 250, 1250, 1.0, lay="fundo", largura=560, altura=1500, cor="#5A8CFF", alfa=0.28, acoes=[dict(em=round(t0 + 0.1, 2), faz="entra", jeito="pop", som=None)])
pers = [pai(c, (PAI_X + 90, CH), pose="apontando", aponta_para=[-0.9, -0.2], expressao="bravo", olhar="esq"),
        mae(c, (MAE_X - 500, CH), pose="apontando", aponta_para=[0.9, -0.2], expressao="bravo", olhar="dir"), P, pint(c, olhar="esq", acoes=[pula(t0 + 0.9, 0.012)])]
fr = [mesa(c), prato(c, 4), CR]
cena(i, c, pa, de, [dour, azul], pers, fr, txs(c, i, 54), acoes=[dict(em=round(t0 + 0.1, 2), faz="brilho", para=1.1, dur=0.4), dict(em=round(t0 + 1.2, 2), faz="brilho", para=1.0, dur=0.5)])

# ============================================ T3 lado azul: a mae ergue o dedo; o pai murcha
i = 2
c, pa, de = cam_de(i)
t0 = B[i]
P, CR = pp(c, olhar="dir", sobrancelha=0.3, boca="reta", acoes=[muda(t0 + 0.5, "inclina", -6, 0.3)])
pers = [mae(c, (MAE_X - 450, CH), pose="apontando", aponta_para=[0.15, -0.9], expressao="feliz", olhar="camera", acoes=[treme(t0 + 0.6)]),
        pai(c, (PAI_X + 90, CH), pose="em_pe", expressao="envergonhado", olhar="baixo", acoes=[muda(t0 + 0.5, "expressao", "triste", 0.3)]), P,
        pint(c, olhar="dir", acoes=[muda(t0 + 0.5, "inclina", -8, 0.3)])]
fr = [mesa(c), prato(c, 3), CR]
cena(i, c, pa, de, [], pers, fr, txs(c, i))

# ============================================ T4 lado dourado: o pai abre os bracos para a arvore
i = 3
c, pa, de = cam_de(i)
t0 = B[i]
P, CR = pp(c, olhar="dir", sobrancelha=-0.3, boca="reta", acoes=[muda(t0 + 1.2, "olhar", "esq", 0.1), muda(t0 + 2.4, "olhar", "dir", 0.1)])
pers = [pai(c, (PAI_X + 90, CH), pose="comemorando", expressao="feliz", olhar="dir"), mae(c, (MAE_X - 450, CH), pose="bracos_cruzados", expressao="bravo", olhar="esq"), P, pint(c, olhar="dir")]
fr = [mesa(c), prato(c, 2), CR]
cena(i, c, pa, de, [], pers, fr, txs(c, i))

# ============================================ T5 cena grandiosa 2: prato vazio, trilhas, estouro
i = 4
c, pa, de = cam_de(i)
t0 = B[i]
t_e = round(tw(4, "descobriu") - 0.1, 2)
PP2 = (PIPO_P[0] + 150, 1560)
P, CR = pp(c, PIPO_P, olhar="dir", sobrancelha=1.0, boca="o", acoes=[treme(t_e - 0.6, 0.6, 0.01), pula(t_e, 0.05), pula(t_e + 0.35, 0.025)])
CR["acoes"] += [treme(t_e - 0.6, 0.6, 0.01), pula(t_e, 0.05), pula(t_e + 0.35, 0.025)]
chuva = O(c, "chuva_pipoca", "pipoca_chuva", PIPO_P[0], PIPO_P[1] - 120, 1.6, lay="frente", u=0.0, permite_sobre_rosto=True, acoes=[muda(t_e, "u", 1.0, 1.4)])
pers = [pai(c, (PAI_X + 90, CH), pose="em_pe", expressao="surpreso", olhar="esq"), mae(c, (MAE_X - 450, CH), pose="em_pe", expressao="surpreso", olhar="esq"), P,
        pint(c, expressao="surpreso", olhar="dir", acoes=[pula(t_e + 0.1, 0.06), dict(em=round(t_e + 0.1, 2), faz="treme", dur=0.4, forca=0.01)])]
fr = [mesa(c), prato(c, 0, acoes=[dict(em=round(t0 + 0.1, 2), faz="gira", para=0.4, dur=1.2)]), CR, chuva]
tx = txs(c, i)
cena(i, c, pa, de, [farelo_l(c, acoes=[muda(t0 + 0.2, "acesa", 1.0, 0.6)]), farelo_s(c, acoes=[muda(t0 + 0.2, "acesa", 1.0, 0.6)])], pers, fr, tx,
     acoes=[dict(em=t0, faz="flash"), dict(em=t_e, faz="treme", dur=0.5, forca=0.02), dict(em=t_e, faz="flash"), dict(em=t_e, faz="brilho", para=1.25, dur=0.2), dict(em=round(t_e + 0.5, 2), faz="brilho", para=1.0, dur=0.6)])

# ============================================ T6 o pai tira a barba; sem vencedor
i = 5
c, pa, de = cam_de(i)
t0 = B[i]
P, CR = pp(c, (PIPO_P[0] + 150, 1560), olhar="dir", sobrancelha=0.4, boca="reta", acoes=[muda(t0 + 1.0, "olhar", "esq", 0.1), muda(t0 + 2.0, "olhar", "dir", 0.1)])
CR2 = carimbo(c, (PIPO_P[0] + 150, 1560))
pers = [pai(c, (PAI_X + 90, CH), pose="em_pe", expressao="envergonhado", olhar="baixo", acoes=[muda(t0 + 0.8, "barba", False, 0.1)]), mae(c, (MAE_X - 450, CH), pose="em_pe", expressao="neutro", olhar="esq"), P,
        pint(c, (PIPO_P[0] + 260, 1565), olhar="esq", expressao="neutro")]
fr = [mesa(c), prato(c, 0), CR2]
cena(i, c, pa, de, [farelo_l(c), farelo_s(c)], pers, fr, txs(c, i))

# ============================================ T7 volta ao quadro 0 + assinatura
i = 6
c, pa, de = cam_de(i)
t0 = B[i]
t_s = round(FIM - 1.0, 2)
P, CR = pp(c, olhar="camera", sobrancelha=1.0, boca="reta", acoes=[pula(t_s, 0.03), dict(em=round(t_s + 0.2, 2), faz="pisca", dur=0.3), dict(em=round(t_s + 0.3, 2), faz="estoura", som="estouro")])
CR["acoes"].append(pula(t_s, 0.03))
pers = [pai(c, PAI0, pose="em_pe", expressao="nervoso", olhar="camera", mao_d=mao(PAI0, PAI0[0] + 50, PAI0[1] - 330), mao_e=mao(PAI0, PAI0[0] - 50, PAI0[1] - 330)),
        mae(c, MAE0, pose="bracos_cruzados", expressao="bravo", olhar="esq"), P, pint(c, expressao="neutro", olhar="esq")]
fr = [mesa(c), prato(c, 0), CR, presente(c, PAI0[0], PAI0[1] - 330, 0.55),
      O(c, "farelo_barba", "farelo_trilha", PAI0[0], PAI0[1] - 475, 1.0, lay="frente", n=4, larg=40),
      O(c, "farelo_bico", "farelo_trilha", PINT_P[0] - 12, PINT_P[1] - 36, 0.5, lay="frente", n=3, larg=24)]
cena(i, c, pa, de, [farelo_l(c, 0.6), farelo_s(c, 0.6)], pers, fr, txs(c, i, 50))

# ============================================ sons e saida
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), slide=(A + "air-whoosh/whoosh_1passada.ogg", 0.15), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), tique=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3),
         impacto=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.3), ooh=(A + "3-pop-sounds/pop3.ogg", 0.2))
sfx = []
for i, t in enumerate(TR):
    for s in t.get("sfx", []):
        if s["som"] in S:
            sfx.append([S[s["som"]][0], round(min(B[i] + max(0.0, s["em"] - t["inicio"]), FIM - 0.3), 2), S[s["som"]][1]])
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="isometrico_lofi", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
