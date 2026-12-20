"""cenas.json do 2026-12-21_C (Mito ou verdade? ep. 1: o verao e a distancia do Sol), estilo misto, lugar praia (biblioteca fixa, Molde C), narracao PT.
Derivado de decupagem.json T1..T10 = cenas 0..9, REANCORADO no timing.json PT real (inicio/fim/em ja reescritos na decupagem). Posicoes da decupagem = fracao da TELA no quadro 0
(camera base); aqui viram posicao de MUNDO pela camera base e valem em todas as cenas (camera anda, o mundo fica).
atalhos: (1) o tio senta na ancora 'cadeira' do cenario (x 760, assento 1270), no lugar do x 0,69 y 0,76 da decupagem; (2) sol_perto, globo_neve, isopor, neve_cai, orbita_areia, bola_terra, fumaca_areia = kit2d/verao_c.py (novo, com teste);
(3) pintinho = bicho galinha amarelo, 1 estagio de tamanho por trecho (ids do cast); (4) Pipo nao agacha: fica de pe ao lado do pintinho com a fita ao lado dele; (5) 'camera mergulha no globo' = zoom 1,3 -> 1,7 no globo grande (nao ha interior separado);
(6) o graveto nao aparece: a orbita surge riscada na areia (u 0->1). Quando melhorar: graveto na mao do tio, Pipo agachada."""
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
MC.LUGARES["praia"] = dict(cenario="praia", luz="dia", paleta="mostarda", extras={}, chao_y=1560,
                           descricao="praia de dezembro (sol, mar teal, areia clara, guarda-sol coral, cadeira de praia do tio)",
                           superficies={"areia": 1560, "chao": 1560, "piso": 1560, "mesa": 0, "areia_isopor": 1390, "isopor_topo": 1332})
m = Molde("praia", TM)
m.usa_decupagem(DEC)
PX, PY = 1080.0, 1920.0
CZ, CX0, CY0 = 1.3, 0.56, 0.49           # camera base (quadro 0)
E_H = D.escala_motor(1.0, "frente", "humano")
E_P = D.escala_motor(0.30, "frente", "pipo")   # atalho: Pipo 0,30 em todos os trechos (decupagem 0,244: pequena demais para ler a cara); pintinho cresce na mesma proporcao (x1,23)
AMAR = "#FFD23F"


def W(sx, sy):
    """fracao de tela do quadro 0 -> mundo (px)."""
    return ((sx - 0.5) / CZ + CX0) * PX, ((sy - 0.5) / CZ + CY0) * PY


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def F(c, id, tipo, wx, wy, s=1.0, plano="frente", motivo="solto no ar", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, parede=True, flutua=motivo, **kw)


def T(c, id, s, em, sy=0.13, tam=60, sai=None, cor=AMAR, sx=0.5, **kw):
    d = m.texto(c, id, s, sx, sy, round(em, 2), tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy; d["_sx"] = sx
    return d


def pula(t, alt=0.02): return dict(em=round(t, 2), faz="pula", altura=alt)
def muda(t, prop, para, dur=0.3): return dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)
def entra(t, jeito="pop", som=None): return dict(em=round(t, 2), faz="entra", jeito=jeito, som=som)


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    if i == 5:   # atalho: o mergulho para em zoom 1,7 mais a direita (a Pipo, em x 0,93, fica na tela; com 2,2 ela saia)
        de = dict(zoom=1.3, x=CX0, y=CY0); pa = dict(zoom=1.4, x=0.64, y=0.52)
    if i == 6:
        de = dict(zoom=1.4, x=0.64, y=0.52)
    for q in (de, pa):   # atalho: camera base deslocada (-0,04; -0,06) para a cadeira cair em x 0,69 y 0,72 e a Pipo nao ficar na borda
        if q["zoom"] <= 1.5:
            q["x"] = round(q["x"] - 0.04, 3); q["y"] = round(q["y"] - 0.06, 3)
        q["x"] = round(min(max(q["x"], 0.5 / q["zoom"]), 1 - 0.5 / q["zoom"]), 3)
        q["y"] = round(min(max(q["y"], 0.5 / q["zoom"]), 1 - 0.5 / q["zoom"]), 3)
    if i in (2, 7):   # atalho: o pan so desce (0,04); com x andando a Pipo saia da tela
        pa = dict(de, y=round(de["y"] + 0.04, 3))
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    tr = TR[i]; t0 = B[i]; d = round(B[i + 1] - t0, 2)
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


def monta_textos(c, i, pula_k=()):
    out = []
    for k, t in enumerate(TR[i]["texto_tela"]):
        if k in pula_k:
            continue
        s = dict(t["texto"]); n = max(len(s["pt"]), 1)
        if n > 30:    # quebra em linhas curtas (cabe na largura)
            for l in ("pt", "en"):
                ls, cur = [], ""
                for x in s[l].split(" "):
                    if cur and len(cur + " " + x) > 18:
                        ls.append(cur); cur = x
                    else:
                        cur = (cur + " " + x).strip()
                s[l] = "\n".join(ls + [cur])
        sx = 0.5 if t["posicao"]["x"] == "centro" else min(t["posicao"]["x"], 0.72)
        out.append(T(c, f"t{i + 1}_{k}", s, t["em"], sy=t["posicao"]["y"], sx=sx, tam=40 if n > 30 else (44 if n > 22 else (52 if n > 14 else 60))))
    return out


# ---------------------------------------------------------------- elenco e adereços (posições de mundo pela tela do quadro 0)
X_PIPO, Y_PIPO = W(0.86, 0.93)    # atalho: x 0,86 (decupagem 0,93 cortava a Pipo na borda); pintinho e fita andam -0,07 junto
XI, YI = W(0.5, 0.80)           # isopor
PIN = {"joelho": (0.095, 0.733), "cintura": (0.141, 0.720), "ombro": (0.204, 0.702), "cabeca": (0.268, 0.685), "igual": (0.315, 0.671), "grande": (0.44, 0.636)}
YPIN = W(0.5, 0.97)[1]
TIO = dict(idade="adulto", corpo="gordo", cabelo="careca", cabelo_cor="castanho", pele="#E8795F", barba="bigode", roupa="#F28C28", calca="#2B3A67", sapato="#2B3A67", manga="curta", oculos=False)


def tio(c, **kw):
    kw = dict(dict(pose="sentado", expressao="surpreso", olhar="cima"), **kw)
    return m.ancorado(c, "tio", "humano", "cadeira", **dict(TIO, **kw))


def pipo(c, olhar="esq", forma=None, acoes=None, **kw):
    sx, sy = at(c, X_PIPO, Y_PIPO)
    kw.setdefault("sombra_larg", 1.6)
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes or [], forma=forma, olhar=olhar, sobre="areia", **kw)


def pintinho(c, est, acoes=None, expressao="feliz", **kw):
    e, fx = PIN[est]
    wx, _ = W(fx, 0.97)
    return O(c, f"pintinho_{est if est != 'igual' else 'igual'}", "bicho", wx, YPIN, e, plano="frente", especie="galinha", vista="frente", cor="#FFD84A", cor2="#FFE98A",
             expressao=expressao, olhar="dir", acoes=acoes or [], sobre="areia", **kw)


def fita(c, est, u=1.0, acoes=None, k=1.0):
    e, fx = PIN[est]
    wx, _ = W(fx - 0.075, 0.95)
    s = (e * 420 + 24) / 262 * k
    return O(c, "fita", "fita_metrica", wx, YPIN - 6, s, plano="frente", u=u, altura=240, acoes=acoes or [], sobre="areia")


def isopor(c, globo=1, **kw):
    return O(c, "isopor", "isopor", XI, YI + 6, 0.45, plano="frente", globo=globo, sobre="areia_isopor", **kw)


def sol(c, s=0.8, u=0.0, **kw):
    wx, wy = W(0.62, 0.30)
    return F(c, "sol_perto", "sol_perto", wx, wy, s, plano="fundo", motivo="sol enorme da teoria do tio", u=u, **kw)


def carimbo(c, txt, em, acoes=None):
    mx, my = c.mundo(0.19, 0.14)     # preso na TELA (segue a camera, como os textos)
    d = F(c, "carimbo_mito", "carimbo", mx * PX, my * PY, 0.17, motivo="carimbo da serie", texto=txt, cor="#E8352A", tam=110, inclina=-8, acoes=[entra(em, "carimba", "carimbo")] + (acoes or []))
    d["_sx"] = 0.19; d["_sy"] = 0.14
    return d


def orbita(c, wx_o=None, ov=1.0, u=1.0, acoes=None):
    wx, wy = W(0.40, 0.90)
    return O(c, "orbita_areia", "orbita_areia", wx + 40, wy + 20, 0.6, plano="fundo", parede=True, ov=ov, u=u, acoes=acoes or [], motivo=None) if False else \
        F(c, "orbita_areia", "orbita_areia", wx + 40, wy + 10, 0.6, plano="fundo", motivo="orbita riscada na areia", ov=ov, u=u, acoes=acoes or [])


def terra(c, fx, fy, s=0.9, **kw):
    wx, wy = W(fx, fy)
    return O(c, "bola_terra", "bola_terra", wx, wy, s, plano="frente", sobre="areia", **kw)


# ================================================================ T1 quadro 0
i = 0
c, pa, de = cam_de(i)
P = pipo(c, olhar="esq", sobrancelha=-0.4, boca="reta")
pers = [tio(c, expressao="surpreso", aponta_para=[0.5, -1.0]), P]
fr = [pintinho(c, "joelho"), fita(c, "joelho"), isopor(c)]
tx = monta_textos(c, i)
cena(i, c, pa, de, [sol(c)], pers, fr, monta_textos(c, i, pula_k=(0,)) + [carimbo(c, "MITO?", 0.0)])

# ================================================================ T2 areia pega fogo
i = 1
c, pa, de = cam_de(i)
t0 = B[i]
P = pipo(c, olhar="esq", sobrancelha=0.3, boca="o", acoes=[pula(t0 + 0.5, 0.025), pula(t0 + 0.9, 0.025), pula(t0 + 1.3, 0.025)])
wx, wy = W(0.69, 0.80)
pers = [tio(c, expressao="nervoso", aponta_para=[0.5, -1.0], acoes=[dict(em=round(t0 + 0.6, 2), faz="treme", dur=0.6, forca=0.006)]), P]
fr = [pintinho(c, "cintura", expressao="neutro"), fita(c, "cintura"), isopor(c),
      O(c, "fumaca_areia", "fumaca_areia", wx - 20, wy + 40, 1.3, plano="frente", sobre="areia", sombra=False, acoes=[entra(t0 + 0.3, "pop", None)])]
cena(i, c, pa, de, [sol(c)], pers, fr, monta_textos(c, i, pula_k=(0,)) + [carimbo(c, "MITO?", t0)])

# ================================================================ T3 orbita
i = 2
c, pa, de = cam_de(i)
t0 = B[i]
P = pipo(c, olhar="esq", sobrancelha=0.8, boca="reta")
pers = [tio(c, expressao="feliz", olhar="baixo", aponta_para=[-0.9, 0.6]), P]
wxb, wyb = W(0.33, 0.88)
fr = [pintinho(c, "ombro"), fita(c, "ombro"), isopor(c), terra(c, 0.31, 0.89, 0.8, acoes=[entra(t0 + 0.9, "pop", "pop")])]
cena(i, c, pa, de, [orbita(c, u=0.0, acoes=[muda(t0 + 0.2, "u", 1.0, 0.8)])], pers, fr, monta_textos(c, i, pula_k=(0,)) + [carimbo(c, "MITO?", t0)])

# ================================================================ T4 grandiosa 1: janeiro mais perto
i = 3
c, pa, de = cam_de(i)
t0 = B[i]
P = pipo(c, olhar="cima", sobrancelha=1.0, boca="o", acoes=[muda(t0 + 0.5, "sobrancelha", 1.2, 0.3)])
pers = [tio(c, expressao="feliz", pose="comemorando", acoes=[]), P]
sp = sol(c, 0.8, 0.0, acoes=[dict(em=round(t0 + 0.05, 2), faz="muda", prop="u", para=1.0, dur=1.2), dict(em=round(t0 + 0.05, 2), faz="move", para=[round(v, 4) for v in c.mundo(*[0.55, 0.36])], dur=1.4)])
ob = orbita(c)
tt = terra(c, 0.31, 0.89, 0.8, acoes=[dict(em=round(t0 + 0.3, 2), faz="move", para=[round(v, 4) for v in c.mundo(*at(c, *W(0.45, 0.89)))], dur=0.9)]) if False else terra(c, 0.31, 0.89, 0.8)
fr = [pintinho(c, "cabeca"), fita(c, "cabeca"), isopor(c), tt]
cena(i, c, pa, de, [ob, sp], pers, fr, monta_textos(c, i, pula_k=(0,)) + [carimbo(c, "MITO?", t0)], brilho=1.0,
     acoes=[dict(em=round(t0 + 0.4, 2), faz="brilho", para=1.15, dur=0.6), dict(em=round(t0 + 2.0, 2), faz="brilho", para=1.0, dur=0.6)])

# ================================================================ T5 ponto pro tio
i = 4
c, pa, de = cam_de(i)
t0 = B[i]
P = pipo(c, olhar="esq", sobrancelha=0.2, boca="sorriso_torto", palpebra=0.3, aponta_para=[1, -0.9])
pers = [tio(c, expressao="feliz", pose="sentado", olhar="camera"), P]
fr = [pintinho(c, "igual"), fita(c, "igual"), isopor(c)]
cena(i, c, pa, de, [sol(c)], pers, fr, monta_textos(c, i, pula_k=(0,)) + [carimbo(c, "MITO?", t0, acoes=[dict(em=round(t0 + 0.25, 2), faz="treme", dur=0.4, forca=0.01)])])

# ================================================================ T6 grandiosa 2a: globo de neve (mergulho)
i = 5
c, pa, de = cam_de(i)
t0 = B[i]
P = pipo(c, olhar="esq", sobrancelha=1.1, boca="o", acoes=[dict(em=round(t0 + 0.4, 2), faz="treme", dur=0.9, forca=0.008)])
gx, gy = XI, YI + 6 - 128 * 0.45
gl = O(c, "globo_neve_grande", "globo_neve", gx, gy, 1.1, plano="frente", sobre="isopor_topo", acoes=[entra(t0 + 0.05, "pop", "pop")], sombra=False)
fr = [isopor(c, globo=0), gl]
cena(i, c, pa, de, [], [P], fr, monta_textos(c, i), acoes=[dict(em=t0, faz="flash")])

# ================================================================ T7 grandiosa 2b: globo estoura, neve na praia, Pipo estoura
i = 6
c, pa, de = cam_de(i)
t0 = B[i]
P = pipo(c, olhar="cima", forma="pipoca", sobrancelha=1.1, boca="o", acoes=[pula(t0 + 0.1, 0.05), pula(t0 + 0.45, 0.025)])
pers = [tio(c, expressao="surpreso", pose="sentado", aponta_para=None, olhar="cima", acoes=[dict(em=round(t0 + 0.2, 2), faz="treme", dur=0.4, forca=0.01)]), P]
ft = fita(c, "grande", u=0.25, acoes=[muda(t0 + 0.4, "u", 1.0, 0.7)], k=0.8)
neve = F(c, "neve", "neve_cai", *W(0.5, 0.5), 1.0, plano="frente", motivo="neve do globo estourado", u=0.0, acoes=[muda(t0 + 0.05, "u", 1.0, 0.5)])
chuva = F(c, "chuva_pipoca", "pipoca_chuva", X_PIPO - 20, Y_PIPO - 190, 1.6, motivo="chuva de pipoca do estouro", u=0.0, acoes=[muda(t0 + 0.1, "u", 1.0, 1.2)])
fr = [pintinho(c, "grande", expressao="feliz"), ft, isopor(c, globo=0), neve, chuva]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i, pula_k=(0,)) + [carimbo(c, "MITO", t0 + 0.05)],
     acoes=[dict(em=round(t0 + 0.05, 2), faz="flash"), dict(em=round(t0 + 0.1, 2), faz="treme", dur=0.5, forca=0.02), dict(em=round(t0 + 0.1, 2), faz="brilho", para=1.2, dur=0.2), dict(em=round(t0 + 0.6, 2), faz="brilho", para=1.0, dur=0.6)])

# ================================================================ T8 so uns 3%
i = 7
c, pa, de = cam_de(i)
t0 = B[i]
P = pipo(c, olhar="cima", forma="pipoca", sobrancelha=0.6, boca="reta")
pers = [tio(c, expressao="neutro", olhar="baixo", aponta_para=[-0.9, 0.6]), P]
neve = F(c, "neve", "neve_cai", *W(0.5, 0.5), 1.0, plano="frente", motivo="neve ainda caindo", u=0.5, acoes=[muda(t0 + 0.6, "u", 0.0, 1.5)])
fr = [pintinho(c, "grande"), isopor(c, globo=0), terra(c, 0.33, 0.885, 0.8), neve]
cena(i, c, pa, de, [orbita(c, ov=1.0, acoes=[muda(t0 + 0.4, "ov", 0.12, 1.0)])], pers, fr, monta_textos(c, i, pula_k=(0,)) + [carimbo(c, "MITO", t0)])

# ================================================================ T9 inclinacao
i = 8
c, pa, de = cam_de(i)
t0 = B[i]
P = pipo(c, olhar="esq", forma="pipoca", sobrancelha=0.2, boca="sorriso")
pers = [tio(c, expressao="neutro", olhar="baixo", aponta_para=None, acoes=[dict(em=round(t0 + 1.4, 2), faz="pula", altura=0.0)]), P]
fr = [pintinho(c, "grande", expressao="feliz"), isopor(c, globo=0),
      terra(c, 0.42, 0.88, 1.0, palito=70, incl=0, luz=0, acoes=[muda(t0 + 0.4, "incl", 24, 0.5), muda(t0 + 0.9, "luz", 1, 0.2)])]
cena(i, c, pa, de, [], pers, fr, monta_textos(c, i, pula_k=(0,)) + [carimbo(c, "MITO", t0)], acoes=[dict(em=round(t0 + 1.0, 2), faz="brilho", para=1.1, dur=0.4), dict(em=round(t0 + 1.6, 2), faz="brilho", para=1.0, dur=0.5)])

# ================================================================ T10 fecho: volta ao quadro 0, assinatura
i = 9
c, pa, de = cam_de(i)
t0 = B[i]; t_s = round(FIM - 1.0, 2)
P = pipo(c, olhar="camera", sobrancelha=1.0, boca="sorriso_torto", aponta_para=[-1.0, -0.4], acoes=[dict(em=round(t_s + 0.2, 2), faz="pisca", dur=0.3)])
P["acoes"].append(pula(t_s, 0.03))
pers = [tio(c, expressao="feliz", olhar="cima", aponta_para=[0.5, -1.0]), P]
fr = [pintinho(c, "grande"), isopor(c, globo=1)]
tx = monta_textos(c, i, pula_k=(0,))
cena(i, c, pa, de, [sol(c)], pers, fr, tx + [carimbo(c, "MITO?", t0)])

# ================================================================ sons e saida
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_01.ogg", 0.3),
         impacto=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.3), ding=(A + "3-pop-sounds/pop3.ogg", 0.25), brilho=(A + "3-pop-sounds/pop3.ogg", 0.2),
         risco_areia=(A + "air-whoosh/whoosh_1passada.ogg", 0.12), corte_seco=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), vidro_plim=(A + "3-pop-sounds/pop3.ogg", 0.3),
         chiado=(A + "air-whoosh/whoosh_1passada.ogg", 0.1), vento_frio=(A + "air-whoosh/whoosh_1passada.ogg", 0.1), estouro=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.35))
sfx = [[S[s["som"]][0], round(min(s["em"], FIM - 0.3), 2), S[s["som"]][1]] for t in TR for s in t["sfx"] if s["som"] in S]
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
