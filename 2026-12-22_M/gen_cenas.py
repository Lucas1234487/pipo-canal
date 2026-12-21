"""cenas.json do 2026-12-22_M (Rojao no seu quintal: direito seu ou multa?; arco 'Rumo ao Reveillon' 1/3), estilo isometrico_lofi, lugar unico `quintal` (lofi_natal.fundo_quintal), narracao PT.
Derivado de decupagem.json T1..T8 = cenas 0..7, REANCORADO no timing.json PT real. Posicoes em px de MUNDO (1080x1920); iso(gx, gy, z) = projecao 2:1 do estilo.
Pecas novas do kit: kit2d/fogos_m.py (bateria_fogos, caixa_luz, leques_fogos, chuva_prata, carimbo_multa, mesinha_plastico, tampa_panela, abafador), acessorio rolhas_espuma, relogio 23:58 (lugar 'quintal relogio_24h').
atalhos: ver bilhete.md."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
from moldes.C import Molde
from estilos.isometrico_lofi import iso  # noqa: F401
from estilos import lofi_lugares as LL
import render2d  # noqa: F401  (registra as pecas novas)
import fogos_m as FM
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = [dict(t) for t in DEC["trechos"]]
FIM = TM["total"]
PX, PY = 1080.0, 1920.0
MC.LUGARES["quintal_lofi"] = dict(cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1000, descricao="quintal isometrico lofi a noite", superficies={"piso": 0, "mesinha": 0})
m = Molde("quintal_lofi", TM)
m.usa_decupagem(DEC)
m.BASE.update({k: v[0] for k, v in LL.BASE_SOMBRA.items()})
m.BASE.update({k: v[0] for k, v in FM.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin
LUG = "quintal: quintal brasileiro isometrico a noite, varal de luzinhas, palmeira, janela da cozinha com relogio 23:58 relogio_24h"

# ---- marcos de tempo reais (timing PT)
B = [0.0, round(lin(1) - 0.04, 2), round(lin(2) - 0.04, 2), round(lin(3) - 0.04, 2), round(tw(3, "multa") - 0.12, 2), round(lin(4) - 0.04, 2), round(lin(5) - 0.04, 2), round(tw(5, "Fica") - 0.04, 2), round(FIM, 2)]
T_MULTA = round(tw(3, "multa") - 0.1, 2)

E_H = D.escala_motor(1.0, "frente", "humano")
E_P = D.escala_motor(0.30, "frente", "pipo")
E_PT = 0.15
E_CAO = 0.30

VIZ = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="morena", barba=True, roupa="#F4F1EA", calca="#2B3A67", sapato="#EDEDED", manga="curta")
MOCO = dict(idade="adulto", corpo="magro", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#5FB8A8", calca="#8A8F99", sapato="#2B2B2B", manga="longa")

# ---- lugares de mundo
P_VIZ = iso(0.44, 0.78)
P_BAT = (P_VIZ[0] - 200, P_VIZ[1] + 20)
P_CX = (P_VIZ[0] + 130, P_VIZ[1] + 30)
P_MOCO = iso(0.22, 0.10)
P_MESA = iso(0.78, 0.17)
TAMPO = 150


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, e=1.0, lay="frente", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, e * c.z, plano=lay, **kw)


def hum(c, id, perfil, pos, acoes=None, esc=1.0, **kw):
    sx, sy = at(c, *pos)
    return m.humano(c, id, sx, sy, E_H * esc * c.z, acoes=acoes or [], sobre="piso", **dict(perfil, **kw))


def pipo(c, pos, acoes=None, sobre="piso", **kw):
    sx, sy = at(c, *pos)
    kw.setdefault("sombra_larg", 1.2)
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes or [], forma="pipoca", sobre=sobre, **dict(dict(olhar="esq"), **kw))


def pint(c, pos, acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw = dict(dict(especie="galinha", vista="frente", expressao="neutro", olhar="esq", cor="#FFD84A", cor2="#F2BE3A"), **kw)
    return m.obj(c, "pintinho", "bicho", sx, sy, E_PT * c.z, plano="frente", acoes=acoes or [], sobre="piso", **kw)


def cao(c, pos, acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw = dict(dict(especie="cachorro", vista="frente", expressao="desconfiado", olhar="esq"), **kw)
    return m.obj(c, "cachorro", "bicho", sx, sy, E_CAO * c.z, plano="frente", acoes=acoes or [], sobre="piso", **kw)


def T(c, id, s, em, sy=0.13, tam=60, sai=None, cor="#FFD23F", **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, 0.5, sy, round(em, 2), tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy
    return d


pula = lambda t, alt=0.02, **k: dict(em=round(t, 2), faz="pula", altura=alt, **k)
muda = lambda t, prop, para, dur=0.3: dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)
treme = lambda t, dur=0.4, f=0.004: dict(em=round(t, 2), faz="treme", dur=dur, forca=f)


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    return de, pa


def cena(i, de, pa, fundo, pers, frente, textos, acoes=None, **kw):
    t0, t1 = B[i], B[i + 1]
    d = round(t1 - t0, 2)
    c = m.cam(de["zoom"], de["x"], de["y"])
    ac = list(acoes or [])
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac += [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in textos:   # texto fixo na tela: acompanha a camera
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(0.5, e["_sy"])], dur=d))
    for e in textos:
        pass
    m.cena(t0, c, f"{TR[i]['id']} {TR[i]['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=[{k: v for k, v in e.items() if k != '_sy'} for e in textos], lugar=LUG, acoes=ac or None, **kw)


def cm(i):
    de, pa = cam_de(i)
    return m.cam(de["zoom"], de["x"], de["y"]), de, pa


# ---- posicoes (mundo)
P_VIZ = iso(0.55, 0.70)
P_BAT = (P_VIZ[0] - 165, P_VIZ[1] + 42)
P_CX = (P_VIZ[0] + 150, P_VIZ[1] + 42)
P_MOCO = iso(0.24, 0.15)
P_CAO = (P_MOCO[0] + 30, P_MOCO[1] + 78)
P_MESA = iso(0.68, 0.22)
X_PIPO, X_PAN = P_MESA[0] - 40, P_MESA[0] + 55
Y_TOP = P_MESA[1] - 146            # tampo da mesinha
P_PT = (P_MESA[0] - 105, P_MESA[1] + 58)
E_PT = 0.50
E_PAN = 1.0
E_ABA = 0.85
LEQ_P = (380, 560)
CH_P = (P_VIZ[0] + 60, 700)
CAM1 = dict(zoom=1.3, x=0.52, y=0.45)
CAM0 = dict(zoom=1.0, x=0.5, y=0.5)


def mesa(c): return O(c, "mesinha", "mesinha_plastico", P_MESA[0], P_MESA[1], 1.0, lay="fundo")


def tampa(c, wx=None, wy=None, acoes=None, **kw):
    return O(c, "tampa", "tampa_panela", wx if wx is not None else X_PAN, wy if wy is not None else Y_TOP - 84 * E_PAN, E_PAN, lay="frente", acoes=acoes or [], permite_sobre_rosto=True, **kw)


def panela(c): return O(c, "panela", "panela", X_PAN, Y_TOP + 4, E_PAN, lay="frente", permite_sobre_rosto=True)


def bateria(c, **kw): return O(c, "bateria", "bateria_fogos", P_BAT[0], P_BAT[1], 0.9, lay="frente", **kw)
def caixa(c, **kw): return O(c, "caixa_luz", "caixa_luz", P_CX[0], P_CX[1], 0.9, lay="frente", **kw)


def aba_pescoco(c, acoes=None):
    return O(c, "abafador", "abafador", P_MOCO[0] + 14, P_MOCO[1] - 300, E_ABA, lay="frente", parede=True, pescoco=1, acoes=acoes or [], permite_sobre_rosto=True)


def moco(c, expr="desconfiado", olhar="esq", fone=False, acoes=None, **kw):
    return hum(c, "moco", MOCO, P_MOCO, acoes=acoes, pose="sentado", expressao=expr, olhar=olhar, fone=("#2B2233" if fone else False), **kw)


def viz(c, expr="feliz", pose="em_pe", olhar="camera", acoes=None, **kw):
    return hum(c, "vizinho", VIZ, P_VIZ, acoes=acoes, pose=pose, expressao=expr, olhar=olhar, **kw)


def pipo_(c, wx=X_PIPO, wy=None, acoes=None, acess="nenhum", **kw):
    return pipo(c, (wx, wy if wy is not None else Y_TOP + 2), acoes=acoes, acessorio=acess, **kw)


QUEBRA = {"MULTA DE R$ 2.000. ATÉ NO QUINTAL.": "MULTA DE R$ 2.000.\nATÉ NO QUINTAL.",
          "1 EM 5 QUER PROIBIR TUDO. 1 EM 5 NÃO QUER REGRA.": "1 EM 5 QUER PROIBIR TUDO.\n1 EM 5 NÃO QUER REGRA.",
          "VIRADA COM ESTOURO OU SÓ COM LUZ?": "VIRADA COM ESTOURO\nOU SÓ COM LUZ?",
          "R$ 2,000 FINE. EVEN IN YOUR YARD.": "R$ 2,000 FINE.\nEVEN IN YOUR YARD.", "1 IN 5 WANT A TOTAL BAN. 1 IN 5 WANT NO RULES.": "1 IN 5 WANT A TOTAL BAN.\n1 IN 5 WANT NO RULES.",
          "NEW YEAR'S WITH A BANG, OR JUST LIGHTS?": "NEW YEAR'S WITH A BANG,\nOR JUST LIGHTS?"}


def tela(c, i, k, em=None, sai=None, tam=None, sy=0.13, sub_sy=0.195):
    """texto de tela do trecho i (PT em destaque); linha unica quebrada em 2 quando longa; a base (sub) vira um 2o texto pequeno abaixo."""
    t = TR[i]["texto_tela"][k]
    tx = {l: QUEBRA.get(v, v) for l, v in t["texto"].items()}
    em = em if em is not None else B[i] + 0.05
    d = T(c, f"t{i + 1}_{k}", tx, em, sy=sy, tam=tam or (56 if "\n" not in tx["pt"] and len(tx["pt"]) < 24 else (50 if "\n" in tx["pt"] else 46)), sai=sai)
    out = [d]
    if t.get("sub"):
        out.append(T(c, f"s{i + 1}_{k}", t["sub"], em + 0.25, sy=sub_sy if "\n" in tx["pt"] else 0.17, tam=30, sai=sai, cor="#FFFFFF"))
    return out


PIPO_IN = Y_TOP - 50                 # pes da Pipo dentro da panela (so a cabeca passa da borda)
E_PIPO_FORMA = 200


def pmv(wx, wy):
    """destino (coords do motor) de um `move` da Pipo pipoca com os pes em (wx, wy) de mundo."""
    return [round(wx / PX, 4), round(wy / PY - E_PIPO_FORMA * E_P / PY, 4)]


def omv(tipo, wx, wy, e=1.0):
    return [round(wx / PX, 4), round((wy - m.BASE[tipo] * e) / PY, 4)]


def mover(t, para, dur=0.3): return dict(em=round(t, 2), faz="move", para=para, dur=dur)
def rota(t, graus, dur=0.3): return muda(t, "rot", graus, dur)


def txt(i, k, em, sai=None, **kw): return tela(CUR, i, k, em, sai, **kw)


def mk(i):
    global CUR
    c = m.cam(CAM[i][0]["zoom"], CAM[i][0]["x"], CAM[i][0]["y"])
    CUR = c
    return c


CAM = {0: (CAM1, CAM1), 1: (CAM1, CAM0), 2: (CAM0, CAM1), 3: (CAM1, CAM1), 4: (CAM1, CAM1), 5: (CAM1, CAM0), 6: (CAM0, dict(zoom=1.3, x=0.58, y=0.45)), 7: (CAM1, CAM1)}
CUR = None
LEQ0 = lambda c, **kw: O(c, "leques", "leques_fogos", LEQ_P[0], LEQ_P[1], 1.0, lay="fundo", parede=True, **kw)
CHU0 = lambda c, **kw: O(c, "chuva", "chuva_prata", LEQ_P[0] + 120, LEQ_P[1] + 150, 1.0, lay="fundo", parede=True, **kw)


def carim(c, h, marca, acoes=None): return O(c, "carimbo", "carimbo_multa", P_VIZ[0] - 70, P_VIZ[1] + 80, 0.8, lay="frente", h=h, marca=marca, acoes=acoes or [], permite_sobre_rosto=True)


def fim_cena(i): return round(B[i + 1] - 0.1, 2)


# ================================================================ T1 quadro 0
i = 0; c = mk(i)
pers = [moco(c, olhar="esq"), cao(c, P_CAO, olhar="esq"), viz(c, "feliz", "apontando", aponta_para=[-0.45, 0.85], acoes=[treme(0.2, 0.3, 0.002)]),
        pipo_(c, olhar="esq", sobrancelha=-0.5, boca="reta"), panela(c), tampa(c), pint(c, P_PT, olhar="esq")]
cena(i, *CAM[i], [mesa(c)], pers, [bateria(c, faisca=1), caixa(c), aba_pescoco(c)], txt(i, 0, 0.1, fim_cena(i)))

# ================================================================ T2 cena grandiosa 1: a bateria dispara
i = 1; c = mk(i); t0 = B[i]
leq = LEQ0(c, u=0.0, alfa=1.0, pow=1.0, acoes=[muda(t0 + 0.05, "u", 1.0, 1.4)])
P = pipo_(c, olhar="esq", sobrancelha=1.0, boca="o", acoes=[pula(t0 + 0.4, 0.03), mover(t0 + 0.4, pmv(X_PAN, PIPO_IN), 0.3)])
tp = tampa(c, acoes=[mover(t0 + 0.3, omv("tampa_panela", X_PAN, Y_TOP - 84 * E_PAN - 70, E_PAN), 0.2), rota(t0 + 0.3, -18, 0.2),
                     mover(t0 + 0.75, omv("tampa_panela", X_PAN, Y_TOP - 84 * E_PAN, E_PAN), 0.12), rota(t0 + 0.75, 0, 0.12)])
pers = [moco(c, "calmo", "esq", fone=True), cao(c, P_CAO, olhar="esq", acoes=[muda(t0 + 0.3, "expressao", "assustado", 0.2)]),
        viz(c, "feliz", "comemorando", acoes=[treme(0.5, 1.5, 0.002)]), P, panela(c), tp, pint(c, P_PT, olhar="esq")]
cena(i, *CAM[i], [leq, mesa(c)], pers, [bateria(c, dispara=1, fumaca=0.6), caixa(c)], txt(i, 0, t0 + 0.1, fim_cena(i)))

# ================================================================ T3 janela
i = 2; c = mk(i); t0 = B[i]
leq = LEQ0(c, u=1.0, alfa=0.45, pow=0.0, acoes=[muda(t0 + 0.1, "alfa", 0.0, 1.8)])
tp = tampa(c, X_PAN, Y_TOP - 84 * E_PAN, acoes=[mover(t0 + 0.9, omv("tampa_panela", X_PAN + 16, Y_TOP - 84 * E_PAN - 12, E_PAN), 0.3), rota(t0 + 0.9, 14, 0.3)])
P = pipo_(c, X_PAN, PIPO_IN, olhar="esq", sobrancelha=0.3, boca="reta")
pt = pint(c, P_PT, olhar="dir", acoes=[mover(t0 + 0.2, [round(X_PAN / PX - 0.07, 4), round((Y_TOP + 150) / PY - 0.0, 4)], 0.6)])
pers = [moco(c, "calmo", "esq", fone=True), cao(c, P_CAO, olhar="esq", expressao="assustado"),
        viz(c, "feliz", "apontando", aponta_para=[0.8, -0.55], olhar="camera"), P, panela(c), tp, pt]
cena(i, *CAM[i], [leq, mesa(c)], pers, [bateria(c, dispara=0.4, fumaca=0.8), caixa(c)], txt(i, 0, t0 + 0.1, fim_cena(i)))

# ================================================================ T4 'Só que, na capital paulista, isso dá': o carimbo desce
i = 3; c = mk(i); t0 = B[i]
tp = tampa(c, X_PAN + 16, Y_TOP - 84 * E_PAN - 12, rot=14, acoes=[treme(t0 + 0.3, T_MULTA - t0 - 0.3, 0.004)])
P = pipo_(c, X_PAN, PIPO_IN, olhar="esq", sobrancelha=1.0, boca="o", acoes=[treme(t0 + 0.3, T_MULTA - t0 - 0.3, 0.006)])
cr = carim(c, 1100, 0, acoes=[muda(t0 + 0.2, "h", 0.0, T_MULTA - t0 - 0.25)])
pers = [moco(c, "surpreso", "dir", fone=True), cao(c, P_CAO, olhar="dir", expressao="neutro"), viz(c, "surpreso", "em_pe", olhar="camera", acoes=[]), P, panela(c), tp,
        pint(c, (X_PAN - 5, Y_TOP + 150), olhar="dir")]
cena(i, *CAM[i], [mesa(c)], pers, [bateria(c, dispara=0, fumaca=1.0), caixa(c), cr], [], acoes=[dict(em=round(t0 + 0.05, 2), faz="whoosh")] if False else None)

# ================================================================ T5 'multa': estouro da Pipo
i = 4; c = mk(i); t0 = B[i]; te = T_MULTA
cr = carim(c, 0, 0, acoes=[muda(te, "marca", 1.0, 0.1)])
tp = tampa(c, X_PAN + 16, Y_TOP - 84 * E_PAN - 12, rot=14, acoes=[mover(te, omv("tampa_panela", X_PAN - 20, Y_TOP - 520, E_PAN), 0.35), rota(te, 540, 0.35),
                                                              mover(te + 0.45, omv("tampa_panela", X_PAN - 95, Y_TOP - 6, E_PAN), 0.3), rota(te + 0.45, 720, 0.3)])
P = pipo_(c, X_PAN, PIPO_IN, olhar="camera", sobrancelha=1.2, boca="o", acoes=[mover(te, pmv(X_PIPO, Y_TOP + 2), 0.25), pula(te, 0.06), dict(em=te + 0.3, faz="treme", dur=1.0, forca=0.01)])
pers = [moco(c, "surpreso", "dir", fone=True), cao(c, P_CAO, olhar="dir", expressao="assustado"),
        viz(c, "surpreso", "em_pe", olhar="camera"), P, panela(c), tp, pint(c, (X_PAN - 5, Y_TOP + 150), olhar="dir", expressao="assustado", acoes=[pula(te + 0.05, 0.02)])]
tl = txt(i, 0, t0 + 0.05, fim_cena(i))
cena(i, *CAM[i], [mesa(c)], pers, [bateria(c, apagada=1), caixa(c), cr], tl,
     acoes=[dict(em=te, faz="treme", dur=0.5, forca=0.02), dict(em=te, faz="flash"), dict(em=te, faz="brilho", para=1.2, dur=0.2), dict(em=round(te + 0.5, 2), faz="brilho", para=1.0, dur=0.6)])

# ================================================================ T6 cena grandiosa 2: a chuva prateada
i = 5; c = mk(i); t0 = B[i]
chu = CHU0(c, alfa=0.0, acoes=[muda(t0 + 0.5, "alfa", 1.0, 0.9)])
cx = caixa(c, aberta=0.0, acoes=[muda(t0 + 0.35, "aberta", 1.0, 0.4)])
P = pipo_(c, X_PIPO + 10, Y_TOP + 2, olhar="cima", acess="rolhas_espuma", sobrancelha=1.0, boca="o")
tp = tampa(c, X_PAN - 95, Y_TOP - 6, rot=720)
pers = [moco(c, "feliz", "cima"), cao(c, P_CAO, olhar="cima", expressao="neutro"), viz(c, "feliz", "em_pe", olhar="cima", acoes=[mover(t0 + 0.2, [round(P_VIZ[0] / PX, 4) + 0.025, round((P_VIZ[1] - 338 * E_H) / PY, 4) + 0.0], 0.0)] if False else []),
        P, panela(c), tp, pint(c, P_PT, olhar="cima", expressao="feliz")]
tl = txt(i, 0, t0 + 0.05, fim_cena(i))
cena(i, *CAM[i], [chu, mesa(c)], pers, [bateria(c, apagada=1), cx, aba_pescoco(c)], tl, acoes=[dict(em=round(t0 + 0.4, 2), faz="brilho", para=1.1, dur=0.5)])

# ================================================================ T7 do outro lado: cachorro e autista
i = 6; c = mk(i); t0 = B[i]
chu = CHU0(c, alfa=0.9)
P = pipo_(c, X_PIPO + 10, Y_TOP + 2, olhar="esq", acess="rolhas_espuma", sobrancelha=0.5, boca="reta", acoes=[muda(t0 + 1.6, "olhar", "cima", 0.1)])
pers = [moco(c, "feliz", "cima"), cao(c, P_CAO, olhar="cima", expressao="desconfiado"), viz(c, "feliz", "em_pe", olhar="cima"), P, panela(c), tampa(c, X_PAN - 95, Y_TOP - 6, rot=720),
        pint(c, P_PT, olhar="esq", expressao="neutro")]
tl = txt(i, 0, t0 + 0.1, fim_cena(i))
cena(i, *CAM[i], [chu, mesa(c)], pers, [bateria(c, apagada=1), caixa(c, aberta=1.0), aba_pescoco(c)], tl)

# ================================================================ T8 volta ao quadro 0 + assinatura
i = 7; c = mk(i); t0 = B[i]; t_s = round(FIM - 1.0, 2)
P = pipo_(c, olhar="camera", acess="rolhas_espuma", sobrancelha=1.0, boca="reta", acoes=[muda(t0 + 0.3, "aponta_para", [0.0, -1.0], 0.2), pula(t_s, 0.03), dict(em=round(t_s + 0.2, 2), faz="pisca", dur=0.3),
                                                                                  dict(em=round(t_s + 0.3, 2), faz="estoura", som="estouro")])
pers = [moco(c, olhar="esq"), cao(c, P_CAO, olhar="esq"), viz(c, "feliz", "apontando", aponta_para=[-0.45, 0.85]), P, panela(c), tampa(c), pint(c, P_PT, olhar="dir")]
tl = txt(i, 0, t0 + 0.05, None)
cena(i, *CAM[i], [mesa(c)], pers, [bateria(c, faisca=1), caixa(c), aba_pescoco(c)], tl)

# ================================================================ sons e saida
A = "assets/sfx/"
ES = A + "earshot/"
S = dict(pavio_chiado=(ES + "pavio_chiado.wav", 0.35), pow_baixo=(ES + "pow_baixo.wav", 0.30), clang=(ES + "tampa_clang.wav", 0.35), carimbo=(ES + "carimbo_thump.wav", 0.5),
         brilho=(ES + "brilho_cintila.wav", 0.35), toc=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3), whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2),
         estouro=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.4))
sfx = [[S["pavio_chiado"][0], 0.05, S["pavio_chiado"][1]],
       [S["pow_baixo"][0], round(B[1] + 0.35, 2), S["pow_baixo"][1]], [S["pow_baixo"][0], round(B[1] + 1.2, 2), S["pow_baixo"][1] * 0.8],
       [S["clang"][0], round(B[1] + 0.75, 2), S["clang"][1]], [S["toc"][0], round(B[2] + 1.15, 2), S["toc"][1]],
       [S["whoosh"][0], round(B[3] + 0.2, 2), S["whoosh"][1]], [S["carimbo"][0], T_MULTA, S["carimbo"][1]], [S["estouro"][0], round(T_MULTA + 0.02, 2), S["estouro"][1]],
       [S["clang"][0], round(T_MULTA + 0.8, 2), S["clang"][1] * 0.7],
       [S["brilho"][0], round(B[5] + 0.45, 2), S["brilho"][1]], [S["estouro"][0], round(FIM - 0.55, 2), 0.3]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="isometrico_lofi", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
