"""Gera cenas.json do 2026-12-04_C ("por que seu gato não faz barulho", mito do Gleipnir) com o MOLDE do pilar C: UMA cozinha à noite (lugar `cozinha_noite`,
registrado pelo moldes/M) do começo ao fim. Copiado do gen_cenas.py de 2026-12-03_C: trocam o lugar, os objetos (kit2d/cozinha_c.py), os textos e os tempos.
Posições em px de MUNDO (1080x1920; y = apoio). Estilo padrão (misto)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.C import Molde
import moldes.M                       # registra o lugar cozinha_noite

WORK = HERE
TM = json.load(open(f"{WORK}/timing.json"))
m = Molde("cozinha_noite", TM)
tw, lin = m.tw, m.lin
PX, PY = 1080.0, 1920.0
BAL = 1100                            # tampo do balcão
TOTAL = TM["total"]


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def cb(z, cx, topo):
    """Câmera com o tampo do balcão em y `topo` da tela."""
    return m.cam(z, cx, round(BAL / PY - (topo - 0.5) / z, 4))


def W_(c, wx, wy):
    return list(c.mundo(*at(c, wx, wy)))


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def P(c, id, tipo, wx, wy, s=1.0, motivo="pendurado na parede da cozinha", **kw):
    if tipo in ("gaveta", "fita_puxada", "fita_magica", "ondinhas", "clang", "onda_passos", "raiz_pedra", "barba_tufo", "peixe_bafo", "chao_cozinha"):
        kw.setdefault("plano", "frente")            # por cima do balcão
    return O(c, id, tipo, wx, wy, s, parede=True, flutua=motivo, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def fixo(c, id, s, sx, sy, **kw):
    t = m.texto(c, id, s, sx, sy, 0.0, som=None, **kw)
    t["acoes"] = []
    return t


CANECA = dict(mao_d=[128, -36], item_d="caneca")


def mulher(c, wx, expr="neutro", acoes=None, caneca=True, peito=False, s=1.2, **kw):
    d = dict(idade="adulto", corpo="curvilineo", cabelo="coque", cabelo_cor="castanho_escuro", pele="morena", roupa="#F5C033", expressao=expr, olhar="camera")
    if caneca:
        d.update(CANECA)
    if peito:
        d.update(mao_e=[-18, -62], mao_tipo="aberta")
        if not caneca:
            d.pop("item_d", None)
    d.update(kw)
    sx, sy = at(c, wx, 1390)
    return m.humano(c, "mulher", sx, sy, s * c.z, acoes=acoes or [], sobre="piso_atras", **d)


def pipo(c, wx, wy=BAL - 4, s=0.34, acoes=None, forma=None, olhar="esq", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="balcao", **kw)


def gato(c, wx, wy=BAL - 2, s=0.68, acoes=None, expr="neutro", **kw):
    return O(c, "gato", "bicho", wx, wy, s, plano="frente", sobre="balcao", especie="gato", expressao=expr, acoes=acoes or [], **kw)


def parede(c, janela=True, cor=None, a=0.55):
    f = [P(c, "gel", "geladeira_aberta", 195, 905, 1.0, "interior da geladeira aberta, apoiada no chão")]
    if cor:
        f.insert(0, P(c, "clima", "clima_parede", 540, 960, 1.0, "luz colorida na parede", cor=cor, a=a))
    if janela:
        f.append(P(c, "jan", "janela_noite", 865, 500, 0.92))
    return f


_cena = m.cena


def cena(em, c, liga, fundo=(), personagem=(), frente=(), textos=(), **kw):
    ch = P(c, "chao", "chao_cozinha", 540, 1600, 1.0, "piso da cozinha na frente do armário")
    _cena(em, c, liga, list(fundo), list(personagem), [ch] + list(frente), list(textos), **kw)


m.cena = cena


MX, GX, PIPX = 478, 750, 935
TIT = "NÃO É NINJA"


# ---------- QUADRO 0 e último quadro: MESMO enquadramento, mesma pose
def susto(em, liga, final=False):
    c = cb(1.2, 0.52, 0.575)
    t = em
    eg = []
    if not final:
        am = [dict(em=0.0, faz="pula", altura=55), dict(em=0.05, faz="treme", dur=0.4, forca=6), dict(em=tw(0, "ninja"), faz="soco", forca=0.06),
              dict(em=tw(0, "ninja") + 0.45, faz="olha", para="dir")]
        g = gato(c, GX, acoes=[dict(em=0.05, faz="squash", forca=0.22), dict(em=tw(0, "ninja"), faz="pula", altura=24)])
        pa = [dict(em=0.02, faz="pula", altura=30), dict(em=tw(0, "ninja"), faz="pula", altura=22)]
        tx = [fixo(c, "t1", TIT, 0.5, 0.125, tam=84)]
    else:
        am = [dict(em=t + 0.17, faz="pula", altura=55), dict(em=t + 0.2, faz="treme", dur=0.4, forca=6)]
        g = gato(c, GX)
        fim = [g["x"], g["y"]]
        g["x"], g["y"] = W_(c, 1230, 800)
        g["acoes"] = [dict(em=t, faz="move", para=fim, dur=0.2, curva="linear"), dict(em=t, faz="pula", altura=120),
                      dict(em=t + 0.46, faz="squash", forca=0.2)]
        pa = [dict(em=t + 0.19, faz="pula", altura=30)]
        tx = [fixo(c, "t1", TIT, 0.5, 0.125, tam=84),
              fixo(c, "t2", "SEU GATO JÁ TE ASSUSTOU?", 0.5, 0.20, tam=58, cor="#FFFFFF")]
        tx[1]["acoes"] = [dict(em=round(TOTAL - 0.25, 2), faz="sai", jeito="pop")]
    h = mulher(c, MX, "surpreso", am, peito=True)
    p = pipo(c, PIPX, acoes=pa, palpebra=0.0, boca="o")
    m.cena(em, c, liga, parede(c), [h, p], [g], textos=tx)


susto(0, "Seu gato não é ninja: o gato brota na bancada sem som e ela pula com a caneca na mão, luz da geladeira aberta")

# ---------- S0b: roubaram o barulho
t = tw(0, "Roubaram") - 0.08
c = cb(1.5, 0.64, 0.585)
m.cena(t, c, "Roubaram o barulho dele: close no gato, as ondinhas de som em volta somem", parede(c), [
    mulher(c, 480, "nervoso", [dict(em=tw(0, "barulho"), faz="expressao", para="surpreso")], olhar="dir")], [
    gato(c, 770, s=0.78, acoes=[dict(em=tw(0, "dele"), faz="squash", forca=0.15), dict(em=tw(0, "dele"), faz="olha", para="esq")]),
    P(c, "ond", "ondinhas", 770, 800, 1.5, "ondas de som imaginadas em volta do gato", u=0.0, permite_sobre_rosto=True,
      acoes=[dict(em=tw(0, "barulho"), faz="muda", prop="u", para=1.0, dur=0.8, curva="linear")]),
    pipo(c, 905, s=0.22, palpebra=0.0, camada="topo", acoes=[dict(em=tw(0, "barulho"), faz="pula", altura=20)])],
    textos=[T(c, "t1", "ROUBARAM!", 0.5, 0.125, tw(0, "Roubaram"), tam=90)])

# ---------- S1a: o gato anda sem som
t = lin(1) - 0.1
c = cb(1.3, 0.56, 0.57)
g = gato(c, 520, s=0.7, vista="perfil", anda=True)
g["acoes"] = [dict(em=t, faz="move", para=W_(c, 790, g["y"] * PY), dur=1.45, curva="linear")]
patas = []
for k, (px, dt) in enumerate(((510, 0.15), (620, 0.6), (730, 1.05))):
    patas.append(P(c, f"om{k}", "ondinhas", px, BAL - 4, 0.62, "som das patas que some", u=0.0,
                   acoes=[dict(em=t + dt, faz="entra", jeito="pop"), dict(em=t + dt + 0.1, faz="muda", prop="u", para=1.0, dur=0.55, curva="linear")]))
m.cena(t, c, "Por isso ele brota do seu lado: o gato anda na bancada e o som das patas some", parede(c), [
    mulher(c, 400, "neutro", [dict(em=tw(1, "brota"), faz="expressao", para="surpreso")], olhar="dir")], [g] + patas,
    textos=[T(c, "t1", "ZERO BARULHO", 0.5, 0.125, tw(1, "brota"), tam=80)], paleta="petroleo")

# ---------- S1b: a Pipo imita na ponta dos pés e esbarra na colher (CLANG na pausa depois de "pula")
t = tw(1, "lado") + 0.3
T_CL = round(tw(1, "pula") + 0.36, 2)
c = cb(1.3, 0.63, 0.57)
p = pipo(c, 480, s=0.32, olhar="dir", palpebra=0.1, braco_ang=55)
alvo = W_(c, 590, p["y"] * PY - 18)             # na ponta dos pés, inclinada para a colher
p["acoes"] = [dict(em=t, faz="move", para=alvo, dur=T_CL - t, curva="linear"), dict(em=t, faz="pula", altura=26), dict(em=t + 0.4, faz="pula", altura=26),
              dict(em=T_CL, faz="treme", dur=0.4, forca=8),
              dict(em=T_CL - 0.4, faz="gira", para=13, dur=0.35), dict(em=T_CL - 0.4, faz="muda", prop="braco_ang", para=20, dur=0.35),
              dict(em=T_CL, faz="muda", prop="braco_ang", para=-20, dur=0.12), dict(em=T_CL, faz="gira", para=-8, dur=0.14)]
col = O(c, "col", "colher", 745, BAL, 1.0, plano="frente", sobre="balcao")
col["acoes"] = [dict(em=T_CL, faz="move", para=W_(c, 745, 975), dur=0.18), dict(em=T_CL, faz="gira", para=150, dur=0.4)]
m.cena(t, c, "e você pula: a Pipo vai na ponta dos pés atrás do gato e derruba a colher, CLANG; a mulher ri de nervoso, mão no peito", parede(c), [
    mulher(c, 420, "nervoso", [dict(em=T_CL, faz="expressao", para="surpreso"), dict(em=T_CL + 0.22, faz="expressao", para="feliz"), dict(em=T_CL, faz="pula", altura=40)], peito=True)], [
    gato(c, 968, s=0.5, vista="perfil", acoes=[dict(em=T_CL, faz="pula", altura=50), dict(em=T_CL, faz="expressao", para="assustado")]),
    P(c, "cl", "clang", 745, 975, 0.62, "explosão de som da colher", u=0.0, acoes=[dict(em=T_CL, faz="muda", prop="u", para=1.0, dur=0.25)]),
    col,
    p],
    textos=[T(c, "t1", "CLANG!", 0.64, 0.17, T_CL, tam=110, cor="#FFD23F")])


# ---------- S2a: os vikings contavam
def lobo(c, wx, wy, s, u0=0.2, acoes=None, a=0.9):
    return P(c, "lobo", "sombra_lobo", wx, wy, s, "sombra do lobo projetada na parede", u=u0, a=a, acoes=acoes or [])


t = lin(2) + 0.18               # segura o CLANG mais um pouco
c = m.cam(1.0, 0.5, 0.5)
m.cena(t, c, "Os vikings contavam: a cozinha esfria e a sombra de um lobo enorme cresce na parede", [
    parede(c, False, "#0E6B73")[0], lobo(c, 800, 600, 0.95, acoes=[dict(em=t, faz="entra", jeito="pop"), dict(em=tw(2, "contavam"), faz="muda", prop="u", para=1.0, dur=0.4)]),
    parede(c, False)[0]], [
    mulher(c, 430, "neutro", [dict(em=tw(2, "contavam"), faz="expressao", para="surpreso"), dict(em=tw(2, "contavam"), faz="olha", para="dir")]),
    pipo(c, 900, olhar="cima", acoes=[dict(em=tw(2, "vikings"), faz="pula", altura=22)])], [],
    textos=[T(c, "t1", "OS VIKINGS CONTAVAM", 0.5, 0.12, tw(2, "vikings"), tam=66)], paleta="petroleo")

# ---------- S2b: o lobo Fênrir
t = tw(2, "pra") - 0.08
c = cb(1.3, 0.62, 0.575)
m.cena(t, c, "pra prender o lobo Fênrir: close na sombra do lobo, olhos acesos; ela se encolhe", [
    parede(c, False, "#0E6B73", 0.7)[0], lobo(c, 765, 640, 1.0, 0.3, [dict(em=tw(2, "lobo"), faz="muda", prop="u", para=1.0, dur=0.3),
                                                                  dict(em=tw(2, "Fênrir"), faz="soco", forca=0.12),
                                                                  dict(em=tw(2, "Fênrir") + 0.1, faz="treme", dur=0.5, forca=9)])], [
    mulher(c, 430, "nervoso", [dict(em=tw(2, "Fênrir"), faz="expressao", para="surpreso"), dict(em=tw(2, "Fênrir"), faz="pula", altura=30)], olhar="dir", peito=True),
    pipo(c, 800, s=0.24, olhar="cima", acoes=[dict(em=tw(2, "Fênrir"), faz="treme", dur=0.6, forca=6)])], [],
    textos=[T(c, "t1", "O LOBO FÊNRIR", 0.5, 0.11, tw(2, "lobo"), tam=76)], paleta="petroleo")

# ---------- S2c: os anões e a fita
t = tw(2, "anões") - 0.1
c = cb(1.5, 0.64, 0.46)
t_fita = tw(2, "fita")
T_PUXA = tw(2, "fizeram")
m.cena(t, c, "anões fizeram uma fita mágica: a Pipo puxa da gaveta uma fita fina e brilhante", [
    parede(c, False, "#0E6B73")[0]], [
    pipo(c, 590, s=0.42, olhar="dir", braco_ang=35, mao_fechada=True, rot=10,
         acoes=[dict(em=T_PUXA, faz="gira", para=-14, dur=0.5), dict(em=T_PUXA, faz="muda", prop="braco_ang", para=-35, dur=0.5),
                dict(em=T_PUXA, faz="squash", forca=0.14), dict(em=t_fita + 0.35, faz="treme", dur=0.4, forca=5)])], [
    P(c, "gav", "gaveta", 800, 1205, 1.05, "gaveta puxada do armário do balcão",
      acoes=[dict(em=t, faz="entra", jeito="pop"), dict(em=tw(2, "fizeram"), faz="squash", forca=0.18)]),
    P(c, "fita", "fita_puxada", 800, 1170, 1.0, "fita mágica puxada da gaveta pela Pipo", u=0.0, k=0.0, p0=[-118, -117], p1=[-113, -235],
      acoes=[dict(em=t + 0.15, faz="muda", prop="u", para=1.0, dur=0.3, curva="linear"), dict(em=T_PUXA, faz="muda", prop="k", para=1.0, dur=0.5)])],
    textos=[T(c, "t1", "FITA MÁGICA", 0.5, 0.115, t_fita, tam=84)], paleta="petroleo")


# ---------- S3: um ingrediente por vez na panela (splash na pausa depois de cada um)
def ingrediente(em, c, tipo, titulo, t_nome, t_cai, liga, esc, olhar_pipo="dir", clima="#0E6B73"):
    ing = P(c, "ing", tipo, 710, 770, esc, "ingrediente jogado pela Pipo no ar")
    meio, cheio = [ing["x"], ing["y"]], ing["escala"]
    ing["x"], ing["y"] = W_(c, 540, 925)               # começa pequeno na mão da Pipo
    ing["escala"] = round(cheio * 0.38, 4)
    sai = em + 0.18                                    # solta o ingrediente
    ing["acoes"] = [dict(em=sai, faz="move", para=meio, dur=0.24), dict(em=sai, faz="escala", para=cheio, dur=0.24), dict(em=sai + 0.3, faz="treme", dur=0.3, forca=4),
                    dict(em=t_cai - 0.2, faz="move", para=W_(c, 810, 960), dur=0.22, curva="linear"), dict(em=t_cai - 0.2, faz="escala", para=cheio * 0.45, dur=0.22),
                    dict(em=t_cai + 0.02, faz="sai", jeito="pop")]
    m.cena(em, c, liga, [parede(c, False, clima)[0]], [
        pipo(c, 440, s=0.38, olhar=olhar_pipo, braco_ang=-80, mao_fechada=True, rot=-13,
             acoes=[dict(em=sai, faz="gira", para=15, dur=0.16), dict(em=sai, faz="muda", prop="braco_ang", para=-20, dur=0.16),
                    dict(em=sai, faz="pula", altura=22), dict(em=t_cai - 0.25, faz="squash", forca=0.2)])], [
        O(c, "pan", "panelao", 810, BAL, 1.15, plano="frente", sobre="balcao", splash=0.0,
          acoes=[dict(em=t_cai, faz="muda", prop="splash", para=1.0, dur=0.4, curva="linear"), dict(em=t_cai, faz="squash", forca=0.15)]),
        ing],
        textos=[T(c, "t1", titulo, 0.5, 0.115, t_nome, tam=76)], paleta="petroleo")


ingrediente(lin(3) - 0.1, cb(1.45, 0.62, 0.575), "raiz_pedra", "RAIZ DE MONTANHA", tw(3, "raiz"), round(tw(3, "montanha") + 0.53, 2),
            "com raiz de montanha: a Pipo joga uma pedra com raízes na panela", 1.2)
ingrediente(round(tw(3, "barba") - 0.14, 2), cb(1.65, 0.62, 0.575), "barba_tufo", "BARBA DE MULHER", tw(3, "barba"), round(tw(3, "mulher") + 0.38, 2),
            "barba de mulher: um tufo de barba vai para a panela", 1.15, clima="#3B2F6B")
ingrediente(round(tw(3, "bafo") - 0.12, 2), cb(1.5, 0.60, 0.575), "peixe_bafo", "BAFO DE PEIXE", tw(3, "bafo"), round(tw(3, "peixe") + 0.4, 2),
            "bafo de peixe: um peixe soltando uma bolha de bafo vai para a panela", 1.1, clima="#2A9D8F")

# ---------- S4: PICO: o som dos passos é pescado das patas, cai na panela e a PIPO ESTOURA
t = lin(4) - 0.08
T_EST = round(tw(4, "gato") + 0.43, 2)
c = cb(1.4, 0.60, 0.575)
t_pa = tw(4, "passos")
onda = P(c, "onda", "onda_passos", 640, 1040, 0.85, "o som dos passos pescado das patas", u=0.0)
onda["acoes"] = [dict(em=tw(4, "som"), faz="entra", jeito="pop"), dict(em=t_pa, faz="move", para=W_(c, 650, 740), dur=0.3),
                 dict(em=t_pa + 0.45, faz="move", para=W_(c, 855, 960), dur=0.3, curva="linear"), dict(em=t_pa + 0.7, faz="sai", jeito="pop")]
fita = P(c, "fita", "fita_magica", 855, 1040, 0.95, "fita saindo da panela", u=0.0, alt=360, dx=10,
         acoes=[dict(em=T_EST + 0.2, faz="muda", prop="u", para=1.0, dur=0.55, curva="linear")])
m.cena(t, c, "e o som dos passos do gato: a Pipo segura o gato, pesca a ondinha de som das patas, ela cai na panela e a Pipo estoura", [
    parede(c, False, "#0E6B73")[0],
    P(c, "quente", "clima_parede", 540, 960, 1.0, "luz quente do estouro", cor="#F05D4E", a=0.0, acoes=[dict(em=T_EST, faz="muda", prop="a", para=0.8, dur=0.12)])], [
    pipo(c, 520, s=0.52, olhar="dir", permite_sobre_rosto=True,
         acoes=[dict(em=t_pa, faz="pula", altura=22), dict(em=T_EST, faz="estoura", som="estouro", volume=0.9), dict(em=T_EST + 0.45, faz="pula", altura=30)])], [
    gato(c, 590, s=0.48, permite_sobre_rosto=True, acoes=[dict(em=t, faz="squash", forca=0.15), dict(em=T_EST, faz="expressao", para="assustado"), dict(em=T_EST, faz="pula", altura=60)]),
    O(c, "pan", "panelao", 855, BAL, 1.0, plano="frente", sobre="balcao", splash=0.0, brilho=0.0,
      acoes=[dict(em=t_pa + 0.72, faz="muda", prop="splash", para=1.0, dur=0.35, curva="linear"), dict(em=T_EST, faz="muda", prop="brilho", para=1.0, dur=0.2)]),
    fita, onda],
    textos=[T(c, "t1", "OS PASSOS DO GATO", 0.5, 0.115, tw(4, "som"), tam=72)],
    paleta="tomate", acoes=[dict(em=T_EST, faz="flash", dur=0.2), dict(em=T_EST, faz="soco", forca=0.07), dict(em=T_EST, faz="treme", dur=0.45, forca=12)])

# ---------- S4b: gastaram tudo: a fita brilha em cima da panela vazia
t = tw(5, "tudo") - 0.12
c = cb(1.6, 0.66, 0.575)
m.cena(t, c, "Gastaram tudo: a fita pronta sai brilhando da panela; a Pipo-pipoca e o gato olham", [
    parede(c, False, "#F05D4E", 0.8)[0]], [
    pipo(c, 600, s=0.36, forma="pipoca", olhar="dir", acoes=[dict(em=t, faz="pula", altura=30)])], [
    O(c, "pan", "panelao", 835, BAL, 1.05, plano="frente", sobre="balcao", brilho=1.0),
    P(c, "fita", "fita_magica", 835, 1030, 1.0, "fita pronta subindo da panela", u=0.8, alt=360, dx=10,
      acoes=[dict(em=t, faz="muda", prop="u", para=1.0, dur=0.4), dict(em=t + 0.1, faz="soco", forca=0.1)])],
    textos=[T(c, "t1", "GASTARAM TUDO", 0.5, 0.115, t, tam=82)], paleta="tomate")

# ---------- S5a: ninguém devolveu: a fita voa pela janela rumo à sombra do lobo
t = lin(5) + 1.55
c = m.cam(1.0, 0.5, 0.5)
fv = P(c, "fita", "fita_magica", 700, 1000, 0.75, "fita voando pela janela até o lobo", u=1.0, alt=300, dx=90)
fv["acoes"] = [dict(em=t, faz="move", para=W_(c, 850, 590), dur=0.6, curva="linear"), dict(em=t, faz="gira", para=0.45, dur=0.6),
               dict(em=t + 0.3, faz="escala", para=0.3, dur=0.4), dict(em=t + 0.68, faz="sai", jeito="pop")]
m.cena(t, c, "Ninguém devolveu: a fita voa pela janela rumo à sombra do lobo lá fora e não volta", [
    parede(c, False)[0],
    P(c, "jan", "janela_noite", 840, 520, 1.45),
    P(c, "lobo", "sombra_lobo", 862, 520, 0.58, "sombra do lobo lá fora, na janela", u=0.4,
      acoes=[dict(em=t + 0.6, faz="muda", prop="u", para=1.0, dur=0.2), dict(em=t + 0.66, faz="soco", forca=0.15)])], [
    mulher(c, 430, "surpreso", [dict(em=t + 0.4, faz="expressao", para="nervoso")], olhar="dir"),
    pipo(c, 975, forma="pipoca", s=0.32, olhar="cima", acoes=[dict(em=t + 0.3, faz="pula", altura=24)])], [fv],
    textos=[T(c, "t1", "NUNCA DEVOLVERAM", 0.5, 0.12, tw(5, "Ninguém"), tam=74)])

# ---------- S5b: volta ao quadro 0 (calma, caneca, sem gato); a pergunta entra no último 1,5 s
t = tw(5, "devolveu") + 0.33
c = cb(1.2, 0.52, 0.575)
T_SALTO = round(tw(5, "Então") - 0.4, 2)
m.cena(t, c, "a cozinha volta como no começo: ela toma café, sem gato", parede(c), [
    mulher(c, MX, "feliz", [dict(em=t + 0.2, faz="expressao", para="neutro")]),
    pipo(c, PIPX, forma="pipoca", palpebra=0.0, boca="o", acoes=[dict(em=t + 0.1, faz="pula", altura=20)])], [],
    textos=[fixo(c, "t1", TIT, 0.5, 0.125, tam=84),
            T(c, "t2", "SEU GATO JÁ TE ASSUSTOU?", 0.5, 0.20, round(TOTAL - 1.5, 2), tam=58, cor="#FFFFFF")])

# ---------- S5c: LOOP: o gato salta de novo e ela dá o mesmo pulo; termina igual ao quadro 0
susto(T_SALTO, "Então não (é ninja): o gato salta de novo na bancada sem som e ela dá o mesmo pulo do quadro 0", final=True)
m.valida()

SF = "assets/sfx/100-cc0-sfx-2/"
WH = "assets/sfx/air-whoosh/whoosh_1passada.ogg"
POP = "assets/sfx/pop-effect-sounds/p_4.ogg"
sfx = [
    [["assets/sfx/3-pop-sounds/pop2.ogg", 0, 0.2, 0.05], 0.02, 0.45],     # o gato "brota" no quadro 0
    [WH, 1.58, 0.35],                                               # pausa antes de "Roubaram"
    ["assets/sfx/3-pop-sounds/pop2.ogg", 3.62, 0.6],
    [[SF + "sfx100v2_metal_hit_02.ogg", 0, 0.42, 0.12], T_CL, 0.75],   # CLANG da colher
    [WH, 7.5, 0.25],
    [WH, 8.95, 0.22],
    [["assets/sfx/80-cc0-creature-sfx/roar_02.ogg", 0.05, 0.24, 0.07], 8.91, 0.22],   # rosnado do lobo na pausa antes de "anões"
    [WH, 10.8, 0.25],
    [POP, round(tw(3, "montanha") + 0.53, 2), 0.9],
    [POP, round(tw(3, "mulher") + 0.38, 2), 0.9],
    ["assets/sfx/3-pop-sounds/pop2.ogg", round(tw(3, "peixe") + 0.4, 2), 0.8],
    [["assets/sfx/memes/riser.ogg", 0, 1.1, 0.1], round(T_EST - 1.15, 2), 0.14],
    [["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", 0, 0.3, 0.1], T_EST, 0.7],
    [WH, 17.6, 0.35],
    ["assets/sfx/3-pop-sounds/pop2.ogg", round(T_SALTO + 0.16, 2), 0.75],
]
CFG = m.monta(sfx=sfx, musica="misterio", silencios=[[round(T_EST - 0.25, 2), T_EST]], musica_ganho=1.9)
m.salva(CFG, WORK)
print("cenas:", len(m.cenas), "T_EST", T_EST, "T_CL", T_CL, "salto", T_SALTO)
