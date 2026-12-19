"""cenas.json do 2026-12-20_C (mito do peru que da sono -> prato cheio; fecho do arco 'A carta da Pipo' 3/3), estilo misto, lugar sala_natal (biblioteca fixa, Molde C), narracao PT.
Derivado de decupagem.json T1..T10 = cenas 0..9, REANCORADO no timing.json PT real (inicio/fim/em ja reescritos na decupagem). Posicoes em px de MUNDO (1080x1920); y = apoio (pes/base).
atalhos: (1) o cenario sala_natal so tem mesa no x 520-1100 (tampo y 1110): tia/tio sentam ATRAS dela em x 640/880 (a decupagem dizia tia em x 0,38) e a Pipo fica em cima da mesa na ponta direita;
(2) peru e panetone sao os do cenario (vapor = textos 'Z' dourados); (3) frango/parmesao/taca/lua = kit2d/ceia_c.py (novo, com teste); carta = cartaz_papel; (4) pintinho = bicho galinha escala ~0,06;
(5) 'camera lenta' do estouro = congela + treme + flash (o motor nao tem slow-mo); (6) lasquinha de peru no prato do tio = so o monte (prato_monte) + texto 'O PRATO CHEIO'.
Quando melhorar: prato-montanha proprio com lasquinha."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
import biblioteca  # noqa: F401
from moldes.C import Molde
import render2d  # noqa: F401  (registra os tipos)
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
B = [t["inicio"] for t in TR] + [TR[-1]["fim"]]
FIM = B[-1]
MC.LUGARES["sala_natal"] = dict(cenario="sala_natal", luz="noite", paleta="noite", extras={}, chao_y=1480,
                                descricao="sala de Natal de casa a noite (arvore com luzes, janela com lua, presentes, mesa da ceia com peru em primeiro plano)",
                                superficies={"mesa": 1110, "piso": 0, "pilha": 0, "bracos": 0})
m = Molde("sala_natal", TM)
m.usa_decupagem(DEC)
tw = m.tw
PX, PY = 1080.0, 1920.0
E_H = D.escala_motor(1.0, "frente", "humano")
E_P = D.escala_motor(0.26, "frente", "pipo")
E_PT = 0.12          # pintinho: bicho galinha ~0,06 da tela (decupagem) -> escala do motor do bicho
TAMPO = 1116         # onde a Pipo e os adereços pisam na mesa
SEAT = 1370          # 'pes' dos sentados (as pernas somem atras da mesa)
X_TIA, X_TIO, X_PIPO = 600, 890, 1005
AMAR = "#FFD23F"
TIO = dict(idade="adulto", corpo="gordo", cabelo="careca", cabelo_cor="castanho", pele="clara", barba="bigode", roupa="#C8322E", calca="#3A3A3A", sapato="#2B2B2B", manga="longa")
TIA = dict(idade="adulto", corpo="curvilineo", cabelo="coque", cabelo_cor="castanho_escuro", pele="media", roupa="#1F5E3B", calca="#3A3A3A", sapato="#2B2B2B", manga="longa")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def F(c, id, tipo, wx, wy, s=1.0, plano="frente", motivo="solto no ar / preso", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, parede=True, flutua=motivo, **kw)


def hum(c, id, perfil, wx, wy=SEAT, e=E_H, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, e * c.z, acoes=acoes or [], sobre="piso", **dict(perfil, **kw))


def tio(c, wx=X_TIO, wy=SEAT, **kw):
    kw = dict(dict(pose="sentado", expressao="dormindo", olhar="cima"), **kw)
    return hum(c, "tio", TIO, wx, wy, **kw)


def tia(c, wx=X_TIA, **kw): return hum(c, "tia", TIA, wx, SEAT, **kw)


def pipo(c, wx=X_PIPO, wy=TAMPO, forma="pipoca", olhar="esq", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra_larg", 2.3)
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes or [], forma=forma, olhar=olhar, sobre="mesa", **kw)


def carimbo_testa(c, wx=X_PIPO, wy=TAMPO - 135, k=1.0, **kw):
    return F(c, "carimbo_testa", "cartaz_papel", wx, wy, k, motivo="carimbo DEVOLVER AO REMETENTE na testa da Pipo", w=96, h=24, papel="#F7E9E4",
             carimbo="DEVOLVER AO REMETENTE", tam_carimbo=11, **kw)


def T(c, id, s, em, sy=0.13, tam=60, sai=None, cor=AMAR, sx=0.5, **kw):
    d = m.texto(c, id, s, sx, sy, round(em, 2), tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy; d["_sx"] = sx
    return d


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    for q in (de, pa):   # atalho: camera 0,03 mais a direita (a mesa do cenario termina em x 1100 e a Pipo fica na ponta)
        q["x"] = round(q["x"] + (0.03 if q["zoom"] > 1.05 else 0.0), 3)
        q["y"] = round(q["y"] - (0.08 if q["zoom"] > 1.05 else 0.0), 3)
        q["x"] = round(min(max(q["x"], 0.5 / q["zoom"]), 1 - 0.5 / q["zoom"]), 3)   # a camera nao sai do mundo (a decupagem pedia x 0,88 com zoom 1,8: borda vazia)   # atalho: o conteudo desce na tela (como no H): sem isso o 1/3 de baixo fica vazio
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def mesa_ceia(c, i):
    """peru e panetone bonitos por cima das 'bolhas' do cenario (atalho: o cenario nao muda)."""
    return [O(c, "peru", "peru_assado", 745, 1114, 1.05, plano="frente", sobre="mesa", murcho=1.0 if i == 6 else 0.0, sombra=False),
            O(c, "panetone", "panetone", 600, 1114, 0.95, plano="frente", sobre="mesa", sombra=False)]


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    tr = TR[i]; t0 = B[i]; d = round(B[i + 1] - t0, 2)
    frente = mesa_ceia(c, i) + list(frente)
    ac = list(kw.pop("acoes", []))
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac += [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            if "_sx" in e:
                e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(e["_sx"], e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None); e.pop("_sx", None)
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, acoes=ac or None, **kw)


def pula(t, alt=0.02): return dict(em=round(t, 2), faz="pula", altura=alt)
def muda(t, prop, para, dur=0.3): return dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)
def entra(t, jeito="pop", som=None): return dict(em=round(t, 2), faz="entra", jeito=jeito, som=som)


def tx_de(i, k=0, **kw):
    t = TR[i]["texto_tela"][k]
    return T(None, "", "", 0) if False else t


SEM_PILULA = {2, 5, 6}   # T3, T6, T7: o texto ja esta na etiqueta da cena (duplicar poluiria)


def monta_textos(c, i):
    out = []
    for k, t in enumerate(TR[i]["texto_tela"]):
        if i in SEM_PILULA or (i == 9 and k == 0):   # T10 k=0: 'EU QUERO UM AMIGO' ja esta escrito na carta
            continue
        t = dict(t, texto=dict(t["texto"], pt=t["texto"]["pt"].replace("→ ", "")))
        out.append(T(c, f"t{i + 1}_{k}", t["texto"], t["em"], sy=t["posicao"]["y"], tam=54 if len(t["texto"]["pt"]) > 16 else 60))
    return out


def prato_tio(c, wx=X_TIO - 10, wy=TAMPO, s=0.9): return O(c, "prato_tio", "prato_monte", wx, wy, s, plano="frente", sobre="mesa", n=9)
def prato_pipo(c, wx=X_PIPO - 6, wy=TAMPO, s=1.1): return O(c, "prato_pipo", "prato_monte", wx, wy, s, plano="frente", sobre="mesa", n=4)




DY, ANG = 0.007, 0       # Pipo dormindo: afunda ~13 px no prato (atalho: sem tombar, o 'gira' do elemento roda em volta dos pes e solta o carimbo)


def par(c, afunda=False, wx=X_PIPO, **kw):
    """Pipo + carimbo da testa juntos (o carimbo acompanha todo movimento dela)."""
    p = pipo(c, wx, **kw); cr = carimbo_testa(c, wx)
    for el in (p, cr):
        el["_y0"] = el["y"]
        if afunda:
            el["y"] = round(el["y"] + DY, 4); el["rot"] = ANG
    return p, cr


def move_par(p, cr, t, afunda, dur=0.5):
    for el in (p, cr):
        el["acoes"] += [dict(em=round(t, 2), faz="move", para=[el["x"], round(el["_y0"] + (DY if afunda else 0), 4)], dur=dur), dict(em=round(t, 2), faz="gira", para=ANG if afunda else 0, dur=dur)]


def pula_par(p, cr, t, alt=0.04):
    for el in (p, cr):
        el["acoes"].append(pula(t, alt))

SONO = dict(expressao="cansado", palpebra=1.0, olhar="frente")   # tio roncando: olho fechado, boca aberta


def zzz(c, k, t0, de_sx, de_sy, para_sx, para_sy, dur=1.3, tam=64):
    """um 'Z' dourado do vapor do peru que sobe e vai ate a cabeca do tio (cena grandiosa 1)."""
    d = m.texto(c, f"zz{k}", "Z" if k % 2 == 0 else "z", de_sx, de_sy, round(t0 + 0.15 * k, 2), tam=tam - 6 * (k % 3), cor="#FFE08A", sai=round(t0 + 0.15 * k + dur, 2), som=None)
    d["acoes"].insert(1, dict(em=round(t0 + 0.15 * k, 2), faz="move", para=[round(v, 4) for v in c.mundo(para_sx, para_sy)], dur=dur))
    return d


def etiqueta(c, id, txt, wx, wy, em, k=0.7, w=250):
    return F(c, id, "cartaz_papel", wx, wy, k, motivo="etiqueta de papel espetada", w=w, h=70, titulo=txt, tam=30, papel="#FFF1C9", acoes=[entra(em, "pop", "pop")])


def selos_caixa(c, wx, wy, s=1.0):
    return [F(c, f"selo_c{k}", "selo", wx + dx * s, wy + dy * s, 0.8 * s, motivo="selo colado na caixa", cor=["#C8422F", "#2C4F7C", "#3E8E55", "#D9A82B"][k % 4])
            for k, (dx, dy) in enumerate(((-60, -20), (-10, 30), (45, -25), (60, 35), (-55, 45)))]


def caixa(c, wx, wy, s=0.6, aba=0.0, **kw):
    return O(c, "caixa", "caixa_papelao", wx, wy, s, plano="frente", sobre="mesa", aba=aba, **kw)


def pintinho(c, wx, wy, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, "pintinho", "bicho", sx, sy, E_PT * c.z, plano="frente", especie="galinha", vista="frente", expressao="feliz", olhar="esq", acoes=acoes or [], sobre="mesa", **kw)


def prato_tio(c, wx=X_TIO + 38, wy=TAMPO, s=1.0): return O(c, "prato_tio", "prato_monte", wx, wy, s, plano="frente", sobre="mesa", n=9)
def prato_pipo(c, wx=X_PIPO - 38, wy=TAMPO, s=0.8, n=4): return O(c, "prato_pipo", "prato_monte", wx, wy, s, plano="frente", sobre="mesa", n=n, permite_sobre_rosto=True)   # de proposito: ela dorme de cara no prato


# ================================================================ T1 quadro 0
i = 0
c, pa, de = cam_de(i)
P, CR = par(c, olhar="esq", sobrancelha=-0.4, boca="reta")
pers = [tio(c, **SONO), tia(c, pose="apontando", expressao="surpreso", olhar="esq"), P]
fr = [prato_tio(c), prato_pipo(c), CR]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i))

# ================================================================ T2 cena grandiosa 1: rio de Zzz
i = 1
c, pa, de = cam_de(i)
t0 = B[i] + 0.4
P, CR = par(c, olhar="esq", sobrancelha=0.4, boca="reta", palpebra=0.15)
pers = [tio(c, **SONO), tia(c, pose="apontando", expressao="feliz", olhar="esq"), P]
fr = [prato_tio(c), prato_pipo(c, n=3), CR]
zs = [zzz(c, k, t0, 0.62 + 0.03 * k, 0.5 - 0.02 * k, 0.78 + 0.03 * k, 0.33 + 0.015 * k) for k in range(6)]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i) + zs, brilho=1.0, acoes=[dict(em=round(t0, 2), faz="brilho", para=1.15, dur=0.5), dict(em=round(t0 + 1.8, 2), faz="brilho", para=1.0, dur=0.6)])

# ================================================================ T3 close: etiqueta TRIPTOFANO
i = 2
c, pa, de = cam_de(i)
P, CR = par(c, olhar="esq", sobrancelha=0.8, boca="o")
pers = [tio(c, **SONO), tia(c, pose="sentado", expressao="neutro", olhar="esq"), P]
fr = [prato_tio(c), prato_pipo(c, n=3), CR, etiqueta(c, "etiqueta_tripto", "TRIPTOFANO", 780, 1215, B[i] + 0.3, 0.9, 260)]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i))

# ================================================================ T4 melatonina: lua com touca, Pipo pescando
i = 3
c, pa, de = cam_de(i)
P, CR = par(c, olhar="esq", sobrancelha=0.0, boca="reta", palpebra=0.0, acoes=[muda(B[i] + 0.8, "palpebra", 0.42, 0.8)])
move_par(P, CR, B[i] + 1.6, True, 0.4); move_par(P, CR, B[i] + 2.0, False, 0.3); move_par(P, CR, B[i] + 2.4, True, 0.4)   # pescando: cai e volta
pers = [tio(c, **SONO), tia(c, pose="apontando", expressao="surpreso", olhar="esq"), P]
fr = [prato_tio(c), prato_pipo(c, n=2), CR,
      F(c, "lua_melatonina", "lua_sono", 760, 760, 0.8, motivo="lua sonolenta sobre a mesa", acoes=[entra(B[i] + 0.2, "pop", "pop")])]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i))

# ================================================================ T5 caso encerrado
i = 4
c, pa, de = cam_de(i)
P, CR = par(c, olhar="esq", sobrancelha=0.2, boca="sorriso", palpebra=0.42)
pers = [tio(c, **SONO), tia(c, pose="comemorando", expressao="feliz", olhar="esq"), P]
fr = [prato_tio(c), prato_pipo(c, n=1), CR,
      F(c, "carimbo_caso", "carimbo", 735, 1045, 0.24, motivo="carimbo CASO ENCERRADO batido na toalha", texto="CASO ENCERRADO", cor="#E8352A", tam=110, inclina=-8,
        acoes=[entra(B[i] + 0.15, "carimba", "carimbo")])]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i))

# ================================================================ T6 cena grandiosa 2: frango + estouro
i = 5
c, pa, de = cam_de(i)
t_e = round(tw(5, "tanto") - 0.1, 2)
P, CR = par(c, olhar="esq", sobrancelha=1.0, boca="o", palpebra=0.42, acoes=[muda(B[i] + 0.7, "palpebra", 0.0, 0.2), dict(em=round(t_e - 0.6, 2), faz="treme", dur=0.6, forca=0.01)])
CR["acoes"].append(dict(em=round(t_e - 0.6, 2), faz="treme", dur=0.6, forca=0.01))
pula_par(P, CR, t_e, 0.05); pula_par(P, CR, t_e + 0.35, 0.025)
move_par(P, CR, t_e + 0.8, True, 0.5); P["acoes"].append(muda(t_e + 0.8, "palpebra", 1.0, 0.3))
pers = [tio(c, **SONO), tia(c, pose="sentado", expressao="surpreso", olhar="esq"), P]
chuva = F(c, "chuva_pipoca", "pipoca_chuva", X_PIPO - 20, TAMPO - 120, 1.6, motivo="chuva de pipoca do estouro", u=0.0, acoes=[muda(t_e, "u", 1.0, 1.4)])
fr = [prato_tio(c), prato_pipo(c, n=0), CR,
      O(c, "frango", "frango_assado", 590, TAMPO, 0.75, plano="frente", sobre="mesa", acoes=[dict(em=round(B[i] + 0.05, 2), faz="entra", jeito="pop", som="pop")]),
      etiqueta(c, "etiqueta_frango", "FRANGO: QUASE IGUAL", 650, 1215, B[i] + 0.3, 0.8, 330), chuva]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i), acoes=[dict(em=B[i], faz="flash"), dict(em=t_e, faz="treme", dur=0.5, forca=0.02), dict(em=t_e, faz="flash"), dict(em=t_e, faz="brilho", para=1.2, dur=0.2), dict(em=round(t_e + 0.5, 2), faz="brilho", para=1.0, dur=0.6)])

# ================================================================ T7 parmesao, caixa dando tranco
i = 6
c, pa, de = cam_de(i)
P, CR = par(c, True, olhar="esq", boca="reta", palpebra=1.0)
pers = [tio(c, **SONO), tia(c, pose="mao_na_cintura", expressao="nervoso", olhar="esq"), P]
fr = [prato_pipo(c, n=0), CR, O(c, "frango", "frango_assado", 590, TAMPO, 0.75, plano="frente", sobre="mesa"),
      O(c, "parmesao", "parmesao", 760, TAMPO, 0.55, plano="frente", sobre="mesa", brilho=1, acoes=[entra(B[i] + 0.05, "pop", "pop")]),
      etiqueta(c, "etiqueta_parm", "PARMESÃO: MAIS", 760, 1215, B[i] + 0.2, 0.8, 300),
      caixa(c, 900, TAMPO, 0.4, acoes=[dict(em=round(B[i] + 0.8, 2), faz="treme", dur=0.4, forca=0.01)])] + selos_caixa(c, 900, 1060, 0.4)
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i))

# ================================================================ T8 close no prato cheio
i = 7
c, pa, de = cam_de(i)
P, CR = par(c, True, olhar="esq", boca="reta", palpebra=1.0)
pers = [tio(c, **SONO), P]
fr = [CR, prato_tio(c, X_TIO - 40, TAMPO, 1.3), O(c, "taca", "taca_vinho", X_TIO + 70, TAMPO, 0.8, plano="frente", sobre="mesa"), prato_pipo(c, n=0)]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i))

# ================================================================ T9 caixa abre, pintinho sai
i = 8
c, pa, de = cam_de(i)
P, CR = par(c, True, X_PIPO, olhar="dir", boca="o", sobrancelha=1.0, palpebra=1.0)
move_par(P, CR, B[i] + 0.3, False, 0.3); P["acoes"] += [muda(B[i] + 0.3, "palpebra", 0.0, 0.2), pula(B[i] + 0.4, 0.03)]
pers = [P, tio(c, **SONO)]
fr = [prato_pipo(c, X_PIPO - 38, n=0), caixa(c, 880, TAMPO, 0.4, aba=0.0, acoes=[muda(B[i] + 1.0, "aba", 1.0, 0.5)]), CR] + selos_caixa(c, 880, 1060, 0.4)
fr.append(pintinho(c, 880, TAMPO - 40, acoes=[entra(B[i] + 1.5, "pop", "pop")]))
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i))

# ================================================================ T10 fecho: carta, pintinho aninhado, assinatura
i = 9
c, pa, de = cam_de(i)
t_s = round(FIM - 1.0, 2)
P, CR = par(c, olhar="camera", sobrancelha=1.0, boca="sorriso", acoes=[dict(em=round(B[i] + 0.2, 2), faz="treme", dur=0.3, forca=0.006), dict(em=round(t_s + 0.2, 2), faz="pisca", dur=0.3)])
pula_par(P, CR, t_s, 0.03)
pers = [tio(c, **SONO), tia(c, pose="apontando", expressao="surpreso", olhar="esq"), P]
fr = [prato_tio(c), CR, caixa(c, 880, TAMPO, 0.4, aba=1.0)] + selos_caixa(c, 880, 1060, 0.4) + [
    F(c, "carta", "cartaz_papel", 760, 700, 0.8, motivo="carta dobrada do ep. 1 que cai da caixa e desdobra", w=260, h=170, titulo="EU QUERO UM AMIGO", tam=30, papel="#FFF1C9",
      acoes=[entra(B[i] + 0.15, "pop", "pop")]),
    pintinho(c, X_PIPO - 75, TAMPO - 4, acoes=[entra(B[i] + 0.3, "pop", None)])]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i))

# ================================================================ sons e saida
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), slide=(A + "air-whoosh/whoosh_1passada.ogg", 0.15), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), pop2=(A + "3-pop-sounds/pop2.ogg", 0.3),
         carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_01.ogg", 0.3), impacto=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.3), madeira=(A + "100-cc0-sfx-2/sfx100v2_items_01.ogg", 0.2),
         porta=(A + "100-cc0-sfx-2/sfx100v2_items_02.ogg", 0.2), ooh=(A + "3-pop-sounds/pop3.ogg", 0.2), fofo=(A + "3-pop-sounds/pop3.ogg", 0.25))
sfx = [[S[s["som"]][0], round(min(s["em"], FIM - 0.3), 2), S[s["som"]][1]] for t in TR for s in t["sfx"] if s["som"] in S]
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
for _e in m.cenas:
    for _x in _e['elementos']:
        _x.pop('_y0', None)
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
