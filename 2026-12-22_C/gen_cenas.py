"""cenas.json do 2026-12-22_C (Spot the clue ep. 2, parte 2: a solução de 'A bola de vidro da vovó'), estilo pipopop (motor misto), sala_natal + 1 s de rua (inserto da padaria).
Derivado de decupagem.json T1..T9, REANCORADO no timing.json PT real (cada trecho começa 0,15 s antes da fala; T1 em 0); o T7 se divide em rua (1,0 s) + sala. Mesmas posições de mundo
da parte 1 (fila/2026-12-21_H/gen_cenas.py) para o espectador reconhecer a sala; peças da parte 1 (kit2d/pista_h.py) + peças novas de kit2d/pista_c.py.
atalhos (anotados no bilhete.md): (1) a Pipo e a asa em leque ficam ao lado do pintinho (a asa é um objeto, não a asa dele), e andam juntos; (2) no zoom do cupom (T6) a Pipo é um elemento de mundo
posto no canto da vista final (o chão sai do quadro a 3,2x); (3) saco de gelo do T6 25 px mais à esquerda (a câmera do mundo não passa de x 0,844 a 3,2x); (4) sem gotas escorrendo no cupom.
Quando melhorar: gotas no zoom do cupom, pintinho com asa de verdade, Pipo ancorada à tela."""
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
L = TM["lines"]
B = [0.0] + [round(L[i]["start"] - 0.15, 2) for i in range(1, len(L))] + [round(TM["total"] + 0.1, 2)]
FIM = B[-1]
MC.LUGARES["sala_natal"] = dict(cenario="sala_natal", luz="noite", paleta="noite", extras={}, chao_y=1480,
                                descricao="sala de Natal de casa a noite (arvore com luzes, janela com lua, presentes, mesa da ceia com peru em primeiro plano)",
                                superficies={"mesa": 1110, "piso": 0})
m = Molde("sala_natal", TM)
m.usa_decupagem(DEC)
PX, PY = 1080.0, 1920.0
E_H = 0.72                                       # netos (decupagem 1,0 plano meio = 0,6; subidos p/ nao virar so cabeca atras da mesa)
E_V = D.escala_motor(0.95, "frente", "humano")   # vovó (0,76)
E_P = 0.34                                       # Pipo NA TELA (>= 0,28, legivel), igual em todas as cenas (o molde divide pelo zoom)
E_PT = 0.85                                      # pintinho 'enorme' (~2x a Pipo)
NET_Y = 1300                                     # pes dos netos atras da mesa (as pernas somem na toalha)

VOVO = dict(preset="vovo_turbo", oculos=True, oculos_tipo="redondo", faixa=None, manga="longa", roupa="#2747C9", avental="#C8323A", calca="#4A3A5C", sapato="#2B2B2B")
BRUNA = dict(idade="adulto", corpo="curvilineo", cabelo="coque", cabelo_cor="castanho", pele="clara", roupa="#F2C14E", calca="#3F6FC8", sapato="#2B2B2B", manga="regata")
DAVI = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="escura", roupa="#E8792A", calca="#7A7F8C", sapato="#2B2B2B", manga="curta")
KATIA = dict(idade="adulto", corpo="curvilineo", cabelo="franja_reta", cabelo_cor="preto", pele="media", oculos=True, oculos_tipo="redondo", roupa="#7A4FC8", calca="#2B2B33", sapato="#2B2B2B", manga="curta")
COR = {"A": "#F2C14E", "B": "#E8792A", "C": "#7A4FC8"}
LUPA = dict(segura="lupa", lupa_lado=-1, forma="pipoca", acessorio="chapeu_detetive")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sobre", "piso")
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def F(c, id, tipo, wx, wy, s=1.0, plano="frente", motivo="pendurado / sobre a mesa", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, parede=True, flutua=motivo, **kw)


def hum(c, id, perfil, wx, wy=NET_Y, e=E_H, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, e * c.z, acoes=acoes or [], sobre="piso", **dict(perfil, **kw))


def pipo(c, wx, wy, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    kw = dict(LUPA, **kw)
    kw.setdefault("sombra_larg", 2.0)
    kw.setdefault("acessorio", "chapeu_detetive+rolhas_espuma")
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes or [], sobre="piso", **kw)


def pintinho(c, wx, wy, acoes=None, s=E_PT, **kw):
    sx, sy = at(c, wx, wy)
    kw = dict(dict(especie="galinha", vista="frente", expressao="neutro", olhar="esq", cor="#FFD84A", cor2="#FFE88A"), **kw)
    return m.obj(c, "pintinho", "bicho", sx, sy, s * c.z, plano="frente", sobre="piso", acoes=acoes or [], **kw)


def T(c, id, s, em, sy=0.13, tam=60, sai=None, cor="#FFD23F", sx=0.5, mov=None, **kw):
    d = m.texto(c, id, s, sx, sy, round(em, 2), tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy; d["_sx"] = sx
    return d


def muda(t, prop, para, dur=0.3): return dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)
def pula(t, alt=0.02): return dict(em=round(t, 2), faz="pula", altura=alt)
def entra(t, jeito="pop", som=None): return dict(em=round(t, 2), faz="entra", jeito=jeito, som=som)


def cam_de(i, fix=None):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    if fix:
        de, pa = dict(fix[0]), dict(fix[1] if len(fix) > 1 else fix[0])
    for q in (de, pa):
        q["x"] = round(min(max(q["x"], 0.5 / q["zoom"]), 1 - 0.5 / q["zoom"]), 3)
        q["y"] = round(min(max(q["y"], 0.5 / q["zoom"]), 1 - 0.5 / q["zoom"]), 3)
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, curva=None, **kw):
    tr = TR[i]; t0 = kw.pop("t0", B[i]); d = round(kw.pop("t1", B[i + 1]) - t0, 2)
    ac = list(kw.pop("acoes", [])); zd = kw.pop("zdur", d)
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        cv = dict(curva=curva) if curva else {}
        ac += [dict(em=t0, faz="zoom", para=pa["zoom"], dur=zd, **cv), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=zd, **cv)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            if "_sx" in e:
                e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(e["_sx"], e["_sy"])], dur=zd, **cv))
    for e in tx:
        e.pop("_sy", None); e.pop("_sx", None)
    kw.setdefault("deriva", 0.0)
    m.cena(t0, c, f"{tr['id']} {tr['fala']}" + kw.pop("liga", ""), fundo=fundo, personagem=pers, frente=frente, textos=tx, acoes=ac or None, **kw)




def mv(el, t, dx, dy, dur=0.6, curva="suave"):
    """Anda o elemento (dx, dy) px de MUNDO a partir do instante t."""
    x, y = el["x"], el["y"]
    el.setdefault("acoes", []).append(dict(em=round(t, 2), faz="move", para=[round(x + dx / PX, 4), round(y + dy / PY, 4)], dur=dur, curva=curva))
    el["x"], el["y"] = x, y
    return el


def hop(t, n=3, gap=0.22, alt=0.012):
    return [pula(t + k * gap, alt) for k in range(n)]


# ---------------------------------------------------------------- pecas da sala (posicoes de MUNDO, as mesmas da parte 1)
X_VOVO, Y_VOVO = 285, 1660
X_PRES, Y_PRES = 170, 1500
X_CACOS, Y_CACOS = 285, 1555
X_PANO, Y_PANO = 520, 1600
X_SACO, Y_SACO = 950, 1112
X_REL, Y_REL = 395, 620
NX = (590, 725, 860)
S_OBJ = 0.85
PT_X, PT_Y = 690, 1810               # pintinho gigante; a asa em leque com a Pipo embaixo fica 235 px a direita
G_DX = 235


def netos(c, ac=None, bruna=None, davi=None, katia=None):
    ac = ac or {}
    out = []
    for q, nome, perfil, wx, extra in (("A", "bruna", BRUNA, NX[0], bruna), ("B", "davi", DAVI, NX[1], davi), ("C", "katia", KATIA, NX[2], katia)):
        kw = dict(pose="em_pe", expressao="neutro", olhar="esq"); kw.update(extra or {})
        out.append(hum(c, nome, perfil, wx, acoes=ac.get(q), **kw))
    return out


def vovo(c, wx=X_VOVO, wy=Y_VOVO, **kw):
    return hum(c, "vovo", VOVO, wx, wy, e=E_V, **kw)


def abc(c, t, y=0.385, so=None):
    out = []
    for q, wx in zip("ABC", NX):
        if so and q not in so:
            continue
        sx, _ = at(c, wx, 0)
        out.append(T(c, f"tag_{q}", q, t, sy=y, tam=60, sx=sx, cor=COR[q], som=None))
    return out


def mesa_ceia(c, coberto=True):
    out = [O(c, "panetone", "panetone", 600, 1114, 0.95, plano="frente", sobre="mesa", sombra=False),
           O(c, "peru", "peru_assado", 745, 1114, 1.05, plano="frente", sobre="mesa", sombra=False)]
    if coberto:
        out.append(O(c, "pano_cobre", "pano_cobre", 745, 1114, 1.0, plano="frente", sobre="mesa", sombra=False))
    return out


def ventilador(c):
    return O(c, "ventilador", "ventilador_mesa", 462, 1452, 0.62, plano="fundo")


def pres(c): return O(c, "presente_katia", "presente_etiqueta", X_PRES, Y_PRES, S_OBJ, plano="frente", etiqueta="DA KÁTIA")
def pano(c): return O(c, "pano_davi", "cadeira_pano", X_PANO, Y_PANO, S_OBJ, plano="frente")
def cacos(c): return O(c, "cacos", "cacos", X_CACOS, Y_CACOS, 1.0, plano="fundo")
def saco(c, wx=X_SACO, s=S_OBJ, tam=35, **kw): return O(c, "saco_gelo", "saco_gelo", wx, Y_SACO, s, plano="frente", sobre="mesa", cupom="20:14", tam_cupom=tam, **kw)
def rel(c, h, m_): return F(c, "relogio", "relogio_hora", X_REL, Y_REL, 0.8, plano="fundo", motivo="relogio de parede", h=h, m=m_)


def grupo(c, px=PT_X, py=PT_Y, acoes_p=None, acoes_pt=None, acoes_asa=None, u=1.0, olhar_pt="dir", pipo_kw=None):
    """pintinho gigante + (asa em leque com a Pipo embaixo, so a cabeca e a lupa para fora). Devolve (pintinho, pipo, asa)."""
    pt = pintinho(c, px, py, olhar=olhar_pt, acoes=acoes_pt)
    pi = pipo(c, px + G_DX, py + 20, acoes=acoes_p, **dict(dict(olhar="esq", sobrancelha=0.7, boca="reta"), **(pipo_kw or {})))
    asa = O(c, "asa", "asa_leque", px + G_DX, py + 40, 1.0, plano="frente", u=u, acoes=acoes_asa)
    return pt, pi, asa


def anda(grp, t, dx, dur=0.9):
    """o pintinho anda dx px levando a Pipo debaixo da asa (3 elementos juntos) + saltinhos."""
    for e in grp:
        mv(e, t, dx, 0, dur)
    grp[0]["acoes"] += hop(t + 0.05, 3, dur / 3.2, 0.012)
    return grp


# ================================================================ T1 quadro 0 (21h05): vovo brava, netos A/B/C, cacos, pano, presente, saco no fundo; Pipo sai da asa
i = 0
c, pa, de = m.cam(1.0, 0.5, 0.5), dict(zoom=1.0, x=0.5, y=0.5), dict(zoom=1.0, x=0.5, y=0.5)


def quadro0(c, i, final=False, extra_pers=None, **gk):
    pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="bravo", olhar="camera")] + netos(c)
    pt, pi, asa = grupo(c, **gk)
    fr = [cacos(c), ventilador(c), rel(c, 9, 5), pres(c), pano(c), *mesa_ceia(c, True), saco(c)]
    return pers, pt, pi, asa, fr


pers, pt, pi, asa, fr = quadro0(c, i, acoes_pt=[muda(B[i] + 1.6, "olhar", "esq", 0.4)],
                                acoes_p=[muda(B[i] + 0.8, "sobrancelha", 0.4, 0.3), muda(B[i] + 1.2, "olhar", "dir", 0.3)])
tx = [T(c, "t1_0", {"pt": "QUEM QUEBROU A BOLA DA VOVÓ?", "en": "WHO BROKE GRANDMA'S ORNAMENT?"}, B[i] + 0.1, sy=0.12, tam=54)] + abc(c, B[i] + 0.1)
cena(i, c, pa, de, [], pers + [pt, pi], fr + [asa], tx)

# ================================================================ T2 zoom no pano do Davi (B); a Pipo aponta a lupa e o pintinho a leva ate la
i = 1
c = m.cam(1.0, 0.5, 0.5); de = dict(zoom=1.0, x=0.5, y=0.5); pa = dict(zoom=1.2, x=0.56, y=0.6)
grp = grupo(c, acoes_p=[muda(B[i] + 0.3, "olhar", "esq", 0.2)])
anda(list(grp), B[i] + 0.5, -330, 1.1)
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="bravo", olhar="dir")] + netos(c, davi=dict(olhar="camera")) + [grp[0], grp[1]]
fr = [cacos(c), ventilador(c), rel(c, 9, 5), pres(c), pano(c), *mesa_ceia(c, True), saco(c), grp[2]]
tx = [T(c, "t2_0", {"pt": "B · O PANO DO DAVI", "en": "B · DAVI'S DISH TOWEL"}, B[i] + 0.1, sy=0.13, tam=54, cor=COR["B"])]
cena(i, c, pa, de, [], pers, fr, tx)

# ================================================================ T3 mesmo zoom, mesma duracao, no presente da Katia (C)
i = 2
c = m.cam(1.0, 0.5, 0.5); de = dict(zoom=1.0, x=0.5, y=0.5); pa = dict(zoom=1.2, x=0.44, y=0.6)
grp = grupo(c, acoes_p=[muda(B[i] + 0.3, "olhar", "esq", 0.2)])
anda(list(grp), B[i] + 0.5, -330, 1.1)
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="bravo", olhar="dir")] + netos(c, katia=dict(olhar="camera")) + [grp[0], grp[1]]
fr = [cacos(c), ventilador(c), rel(c, 9, 5), pres(c), pano(c), *mesa_ceia(c, True), saco(c), grp[2]]
tx = [T(c, "t3_0", {"pt": "C · O PRESENTE DA KÁTIA", "en": "C · KÁTIA'S GIFT"}, B[i] + 0.1, sy=0.13, tam=54, cor=COR["C"])]
cena(i, c, pa, de, [], pers, fr, tx)

# ================================================================ T4 os alibis em baloes de pensamento + '?' que quica
i = 3
c = m.cam(1.0, 0.5, 0.5); de = dict(zoom=1.0, x=0.5, y=0.5); pa = de
t_lou, t_emb, t_sala = m.tw(3, "louça"), m.tw(3, "embrulha"), m.tw(3, "sala")
bd = F(c, "balao_davi", "balao_alibi", 640, 640, 0.9, plano="frente", motivo="balao de pensamento", quem="davi", lado=1,
       acoes=[entra(t_lou - 0.45, "pop", "pop3")])
bk = F(c, "balao_katia", "balao_alibi", 900, 640, 0.9, plano="frente", motivo="balao de pensamento", quem="katia", lado=-1,
       acoes=[entra(t_emb - 0.35, "pop", "pop3")])
qm = F(c, "interrogacao", "interrogacao", 770, 400, 1.3, plano="frente", motivo="? que cai e quica", acoes=[entra(t_sala - 0.5, "pop", None)])
for k, (dt, dy, du) in enumerate(((0.0, 250, 0.28), (0.28, -90, 0.2), (0.48, 90, 0.18), (0.66, -35, 0.12), (0.78, 35, 0.1))):
    mv(qm, t_sala - 0.45 + dt, 0, dy, du, "suave")
grp = grupo(c, acoes_p=[muda(t_sala + 0.1, "palpebra", 0.45, 0.2)] + [pula(t_sala + 0.2 + 0.3 * k, 0.015) for k in range(2)])
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="bravo", olhar="dir")] + netos(c) + [grp[0], grp[1]]
pf = pano(c); pf["acoes"] = [dict(em=round(t_lou, 2), faz="pisca", dur=0.5)]
pr = pres(c); pr["acoes"] = [dict(em=round(t_emb, 2), faz="pisca", dur=0.5)]
fr = [cacos(c), ventilador(c), rel(c, 9, 5), pr, pf, *mesa_ceia(c, True), saco(c), bd, bk, qm, grp[2]]
cena(i, c, pa, de, [], pers, fr, [])

# ================================================================ T5 QUEBRA: 20h, a bola inteira; pano e presente ja la; ponta da mesa vazia
i = 4
c = m.cam(1.15, 0.5, 0.58); de = dict(zoom=1.15, x=0.5, y=0.58); pa = de
pers = [vovo(c, 345, 1640, pose="em_pe", expressao="feliz", olhar="cima")] + [
    pintinho(c, 660, 1800, olhar="esq", acoes=[muda(B[i] + 1.0, "olhar", "dir", 0.3)]),
    pipo(c, 660 + G_DX, 1822, olhar="esq", sobrancelha=0.9, boca="o", acoes=[muda(B[i] + 0.7, "sobrancelha", 0.2, 0.3), muda(B[i] + 0.7, "boca", "reta", 0.2)])]
fr = [*mesa_ceia(c, False), F(c, "bola", "bola_vidro", 170, 1190, 0.55, plano="fundo", motivo="bola pendurada no galho"), rel(c, 8, 0), pres(c), pano(c),
      O(c, "asa", "asa_leque", 660 + G_DX, 1840, 1.0, plano="frente", u=1.0)]
tx = [T(c, "t5_0", {"pt": "20H · A BOLA AINDA INTEIRA", "en": "8 PM · ORNAMENT STILL WHOLE"}, B[i] + 0.1, sy=0.13, tam=50)]
cena(i, c, pa, de, [], pers, fr, tx)

# ================================================================ T6 CENA GRANDIOSA: zoom no cupom 20:14 (3,2x), anel de lupa, a Pipo estica o pescoco da asa e treme
i = 5
X_SACO6 = 905
de = dict(zoom=1.3, x=0.6, y=0.52); pa = dict(zoom=3.2, x=0.844, y=0.5)
c = m.cam(de["zoom"], de["x"], de["y"])
t_c = m.tw(5, "catorze")
cx_cup, cy_cup = X_SACO6 + 27, Y_SACO - 155      # centro do '20:14' no mundo (cupom a 9 graus, no no do saco)
pers = []     # sem netos nem vovo: o zoom do cupom fica limpo (a legenda e o titulo nao cobrem rosto)
# a Pipo + ponta da asa: elementos de mundo no canto da vista FINAL (canto de baixo a direita a 3,2x), nascem perto do fim do zoom
c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
px6, py6 = 1000, 1285
pi6 = m.pipo(c, *at(c, px6, py6), 0.17 * c.z, sobre="piso", **dict(LUPA, acessorio="chapeu_detetive+rolhas_espuma", olhar="esq", sobrancelha=1.0, boca="o", sombra_larg=2.0,
             acoes=[entra(B[i] + 1.0, "pop", None), dict(em=round(t_c - 0.1, 2), faz="treme", dur=0.9, forca=0.02), muda(t_c, "boca", "o", 0.1)]))
pa6 = F(c, "ponta_asa", "ponta_asa", 1075, 1290, 0.42, plano="frente", motivo="ponta da asa do pintinho", lado=1, u=1.0, acoes=[entra(B[i] + 0.9, "pop", "pop3")])
cm = F(c, "marca_lupa", "circulo_marca", cx_cup, cy_cup, 0.3125, plano="frente", motivo="anel de lupa", rx=190, ry=110, u=0.0, rot=9,
       acoes=[muda(t_c - 0.15, "u", 1.0, 0.4)])
fr = [cacos(c), ventilador(c), rel(c, 9, 5), pres(c), pano(c), *mesa_ceia(c, True), saco(c, X_SACO6, 1.0, 40), cm, pi6, pa6]
tx = [T(c2, "t6_0", {"pt": "CUPOM: 20:14", "en": "RECEIPT: 8:14 PM"}, t_c - 0.2, sy=0.13, tam=54, sx=0.5, som=None)]
tx[0].pop("_sx"); tx[0].pop("_sy")
cena(i, c, pa, de, [], pers, fr, tx, zdur=1.6)

# ================================================================ T7a inserto da rua (1 s): a fila da padaria some e a Bruna sai com o saco
i = 6
t7 = B[i]; t7s = round(t7 + 1.0, 2)
de = dict(zoom=1.0, x=0.5, y=0.5); pa = de
c = m.cam(1.0, 0.5, 0.5)
fp = m.obj(c, "fila_padaria", "fila_padaria", 0.28, 0.745, 1.15, plano="fundo", sobre="piso", n=4, u=0.0, acoes=[muda(t7 + 0.12, "u", 1.0, 0.5, "rapido")] if False else [])
fp["acoes"] = [dict(em=round(t7 + 0.12, 2), faz="muda", prop="u", para=1.0, dur=0.45, curva="rapido")]
br = m.humano(c, "bruna", 0.46, 0.80, 0.85, sobre="piso", **dict(BRUNA, expressao="neutro", olhar="dir", pose="em_pe",
              acoes=[dict(em=round(t7 + 0.45, 2), faz="move", para=[0.74, c.mundo(0.28, 0.80)[1]], dur=0.5)]))
sg = m.obj(c, "saco_gelo_cheio", "saco_gelo", 0.58, 0.80, 0.7, plano="frente", sobre="piso", acoes=[dict(em=round(t7 + 0.45, 2), faz="move", para=[c.mundo(0.88, 0)[0], c.mundo(0, 0.80)[1] - 0.045], dur=0.5)])
cena(i, c, pa, de, [fp], [br], [sg], [], cenario="rua", luz="noite", lugar="rua a noite (porta da padaria, o alibi A da parte 1)", t0=t7, t1=t7s, liga=" (inserto rua)")

# ================================================================ T7b volta a sala: cartao A acende; Bruna baixa os olhos e junta as maos
t_b = m.tw(6, "Bruna")
c = m.cam(1.0, 0.5, 0.5); de = dict(zoom=1.0, x=0.5, y=0.5); pa = de
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="neutro", olhar="dir",
             acoes=[muda(t_b + 1.0, "expressao", "neutro", 0.2)])] + netos(c,
    bruna=dict(expressao="neutro", olhar="esq"),
    ac={"A": [muda(t_b + 0.4, "olhar", "baixo", 0.3), muda(t_b + 0.4, "expressao", "envergonhado", 0.3)],
        "B": [muda(t_b + 1.3, "expressao", "feliz", 0.4)], "C": [muda(t_b + 1.3, "expressao", "feliz", 0.4)]})
grp = grupo(c, acoes_p=[muda(t7s + 0.4, "olhar", "esq", 0.2)])
fr = [cacos(c), ventilador(c), rel(c, 9, 5), pres(c), pano(c), *mesa_ceia(c, True), saco(c), grp[2]]
tx = [T(c, "t7_0", {"pt": "A · BRUNA: \"FILA ATÉ QUASE NOVE\"", "en": "A · BRUNA: \"IN LINE TILL NEARLY NINE\""}, t_b - 0.2, sy=0.12, tam=40, cor=COR["A"]),
      *abc(c, t_b - 0.2, so="A")]
a_card = [e for e in tx if e["id"] == "tag_A"][0]
a_card.setdefault("acoes", []).append(dict(em=round(t_b + 0.1, 2), faz="pisca", dur=0.5))
cena(i, c, pa, de, [], pers + [grp[0], grp[1]], fr, tx, t0=t7s, t1=B[i + 1], liga=" (sala)")

# ================================================================ T8 a vovo libera a ceia: tira o pano do peru; o pintinho corre para a mesa com a Pipo debaixo da asa
i = 7
c = m.cam(1.15, 0.5, 0.55); de = dict(zoom=1.15, x=0.5, y=0.55); pa = de
c = m.cam(1.15, 0.5, 0.55)
grp = grupo(c, acoes_p=[muda(B[i] + 0.5, "sobrancelha", 0.3, 0.2)])
anda(list(grp), B[i] + 0.7, -40, 0.9)
mesa = mesa_ceia(c, True)
pc = [e for e in mesa if e["id"] == "pano_cobre"][0]
pc["acoes"] = [dict(em=round(B[i] + 0.55, 2), faz="move", para=[round(pc["x"] - 0.03, 4), round(pc["y"] + 0.03, 4)], dur=0.4, curva="rapido"),
               dict(em=round(B[i] + 0.55, 2), faz="gira", para=-12, dur=0.4), dict(em=round(B[i] + 0.7, 2), faz="sai", jeito="aparece", dur=0.3)]
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="neutro", olhar="dir",
             acoes=[muda(B[i] + 0.25, "pose", "em_pe", 0.2), muda(B[i] + 0.25, "expressao", "feliz", 0.3), muda(B[i] + 0.3, "olhar", "dir", 0.2)])] + netos(c,
    ac={"A": [muda(B[i] + 0.4, "expressao", "feliz", 0.3)], "B": [pula(B[i] + 0.9, 0.01)], "C": [pula(B[i] + 1.0, 0.01)]}) + [grp[0], grp[1]]
fr = [cacos(c), ventilador(c), rel(c, 9, 5), pres(c), pano(c), *mesa, saco(c), grp[2]]
cena(i, c, pa, de, [], pers, fr, [])

# ================================================================ T9 fecho: volta ao quadro 0 + F7 + 'Viu o cupom?' + assinatura (pula + pisca + estouro) no ULTIMO segundo
i = 8
c = m.cam(1.0, 0.5, 0.5); de = dict(zoom=1.0, x=0.5, y=0.5); pa = de
t_s = round(FIM - 1.0, 2)
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="bravo", olhar="camera")] + netos(c)
pt = pintinho(c, PT_X, PT_Y, olhar="dir", expressao="feliz", acoes=[dict(em=round(t_s + 0.3, 2), faz="pisca", dur=0.3)])
pi = pipo(c, PT_X + G_DX, PT_Y + 20, olhar="esq", sobrancelha=1.0, boca="reta",
          acoes=[muda(B[i] + 0.2, "olhar", "esq", 0.2), pula(t_s, 0.05), dict(em=round(t_s + 0.2, 2), faz="pisca", dur=0.3), pula(t_s + 0.5, 0.02)])
asa = O(c, "asa", "asa_leque", PT_X + G_DX, PT_Y + 40, 1.0, plano="frente", u=1.0)
chuva = F(c, "chuva_pipoca", "pipoca_chuva", 960, 1700, 1.5, motivo="chuva de pipoca do estouro", u=0.0, acoes=[muda(t_s, "u", 1.0, 0.9)])
fr = [cacos(c), ventilador(c), rel(c, 9, 5), pres(c), pano(c), *mesa_ceia(c, True), saco(c), asa]
tf = round(FIM - 1.6, 2)
tx = [T(c, "t9_f7a", {"pt": "PRÓXIMA SEGUNDA:", "en": "NEXT MONDAY:"}, tf, sy=0.105, tam=48, cor="#FFFFFF", som=None),
      T(c, "t9_f7b", {"pt": "RAIO NÃO CAI DUAS VEZES NO MESMO LUGAR?", "en": "LIGHTNING NEVER STRIKES TWICE?"}, tf, sy=0.14, tam=38, cor="#FFFFFF", som=None),
      T(c, "t9_q", {"pt": "Viu o cupom no fundo?", "en": "Did you spot the receipt?"}, B[i] + 0.15, sy=0.337, tam=40, cor="#FFD23F", som=None, sx=0.72)] + abc(c, B[i] + 0.05)
cena(i, c, pa, de, [chuva], pers + [pt, pi], fr, tx, acoes=[dict(em=t_s, faz="flash"), dict(em=t_s, faz="treme", dur=0.4, forca=0.015)])

# ================================================================ sons e saida
A = "assets/sfx/"
S = dict(vidro=(A + "100-cc0-sfx-2/sfx100v2_glass_01.ogg", 0.18), whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.16), plim=(A + "earshot/plim.wav", 0.2),
         quique=(A + "3-pop-sounds/pop3.ogg", 0.18), carimbo=(A + "earshot/carimbo_thump.wav", 0.32), estouro=(A + "3-pop-sounds/pop2.ogg", 0.4))
NOMES = {"vidro_tilintar_leve": "vidro", "whoosh_leve": "whoosh", "plim": "plim", "quique": "quique", "carimbo": "carimbo", "estouro": "estouro"}
sfx = []
for k, t in enumerate(TR):
    for s in t["sfx"]:
        n = NOMES.get(s["som"])
        if not n:
            continue
        em = round(FIM - 1.0, 2) if n == "estouro" else round(B[k] + (s["em"] - t["inicio"]), 2)
        if n == "carimbo":
            em = round(m.tw(5, "catorze") - 0.15, 2)
        if n == "quique":
            em = round(m.tw(3, "sala") - 0.45 + 0.28, 2)
        if n == "plim":
            em = round(m.tw(3, "louça") - 0.45, 2) if k == 3 else round(m.tw(6, "Bruna") + 0.1, 2)
        sfx.append([S[n][0], round(min(em, FIM - 0.3), 2), S[n][1]])
sfx.append([S["whoosh"][0], round(B[6] + 0.55, 2), 0.1])    # a fila some
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
for _e in m.cenas:
    for _x in _e["elementos"]:
        _x.pop("_y0", None)
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas], "FIM", FIM)
