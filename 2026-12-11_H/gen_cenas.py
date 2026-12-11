"""cenas.json do 2026-12-11_H (os seis meninos de Tonga em 'Ata, 1965-66; mapa_antigo + kit2d/estilos/mapa_ata.py).
Derivado de decupagem.json T1..T19 = cenas 0..18 (inicio/fim reancorados no timing.json EN real).
Posicoes da decupagem sao de TELA no enquadramento inicial de cada trecho; aqui viram px de MUNDO pela camera do trecho."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar
import decupagem as D

EST = carregar("mapa_antigo")
TM = json.load(open(f"{HERE}/timing.json"))
L = TM["lines"]
MC.LUGARES["ata"] = dict(cenario="chapado", luz="dia", paleta="mostarda", extras={"deriva": 0.0}, chao_y=840,
                         descricao="ilha 'Ata no mapa antigo", superficies={"piso": 0})
m = Molde("ata", TM)
tw = m.tw


def ini(i):
    return round(L[i]["start"] - 0.04, 2)


# cortes (reancorados)
T = [0.0, ini(1), ini(2), ini(3), round(tw(3, "to") - 0.04, 2), ini(4), ini(5), ini(6), round(tw(6, "one") - 0.04, 2), ini(7), ini(8),
     round(tw(8, "Six") - 0.04, 2), ini(9), ini(10), ini(11), ini(12), round(tw(12, "sees") - 0.04, 2), round(tw(13, "One") - 0.1, 2), ini(14), round(TM["total"], 2)]

PE = D.escala_motor(0.3, "frente", "pipo")                          # Pipo (mundo)
EH = {p: D.escala_motor(0.92, p) for p in ("frente", "meio", "fundo")}  # adolescente
EW = D.escala_motor(1.0, "frente")                                  # capitao

L_PEN = "ata:penhasco (topo do penhasco de 'Ata: capim seco, fogueira, manchas queimadas, borda caindo no mar)"
L_COSTA = "ata:costa (pedras na linha d'agua sob o paredao de 'Ata)"
L_HORTA = "ata:horta (fundo da cratera: bananeiras, troncos ocos, galinheiro)"
L_MAPA = "mapa: mar de pergaminho com ilhas, rosa dos ventos e rota pontilhada"

# ------------------------------------------------------------------ elenco (um modelo base; muda cor, cabelo, camiseta)
BASE = dict(idade="adulto", corpo="magro", tronco_reto=True, pele="morena", sapato="#9E603A", bermuda=True, cabelo_cor="preto")
MEN = {
    "m1": dict(BASE, cabelo="ondulado", roupa="#EADBB8", calca="#4A6A8A", manga="regata"),
    "m2": dict(BASE, cabelo="curto", roupa="#6B7F3A", calca="#C9B48A"),
    "m3": dict(BASE, cabelo="cacheado", roupa="#B5452B", calca="#6B4A2B"),
    "m4": dict(BASE, cabelo="raspado", roupa="#7C9A8E", calca="#E8DCBA"),
    "m5": dict(BASE, cabelo="arrepiado", roupa="#D8A84A", calca="#2A3A55", manga="regata"),
    "m6": dict(BASE, cabelo="black_power", roupa="#F2EAD6", calca="#3E5A3A"),
}
WARNER = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="media", roupa="#A9C4D6", calca="#B8A472", sapato="#4A3626", manga="curta",
              bone="#2B3A67", bronzeado=True, bermuda=True)


# ------------------------------------------------------------------ helpers
def mu(c, sx, sy):
    x, y = c.mundo(sx, sy)
    return x * 1080, y * 1920


def at(c, wx, wy):
    return 0.5 + (wx / 1080 - c.cx) * c.z, 0.5 + (wy / 1920 - c.cy) * c.z


def fr(wx, wy):
    return [round(wx / 1080, 4), round(wy / 1920, 4)]


def O(c, id, tipo, wx, wy, k=1.0, topo=False, acoes=None, **kw):
    """Objeto: origem em (wx, wy) de MUNDO; topo=True = desenhado na frente dos personagens."""
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, "ata_" + tipo, sx, sy, k * c.z, acoes=acoes or [], plano="frente" if topo else "fundo", parede=True,
                 flutua="peca desenhada no mapa", sombra=False, **kw)


def hum(c, id, wx, wy, plano="frente", acoes=None, quem=None, esc=None, **kw):
    """Humano com os pes em (wx, wy) de MUNDO; devolve o elemento (e._e = escala de mundo)."""
    sx, sy = at(c, wx, wy)
    e = esc or EH[plano]
    cfg = dict(MEN.get(quem or id, {}))
    cfg.update(kw)
    return m.humano(c, id, sx, sy, e * c.z, acoes=acoes or [], sobre="piso", **cfg)


def loc(el, wx, wy):
    """Ponto de MUNDO -> coordenadas locais do humano (para mao_d / mao_e)."""
    e = el["escala"]
    return [round((wx - el["x"] * 1080) / e), round((wy - el["y"] * 1920) / e)]


def pipo(c, wx, wy, acoes=None, forma=None, olhar="dir", id="pipo", acessorio="canotier", **kw):
    sx, sy = at(c, wx, wy)
    el = m.pipo(c, sx, sy, PE * c.z, acoes=acoes or [], forma=forma, olhar=olhar, sobre="piso", acessorio=acessorio, **kw)
    if id != "pipo":
        el["id"] = id; m.meta[-1]["id"] = id
    return el


def pw(el, lx, ly):
    """Ponto local da Pipo -> mundo."""
    return el["x"] * 1080 + lx * el["escala"], el["y"] * 1920 + ly * el["escala"]


def mover(c, wx, wy, em, dur, curva="suave"):
    return dict(em=round(em, 2), faz="move", para=fr(wx, wy), dur=round(dur, 2), curva=curva)


def muda(prop, para, em, dur=0.3, **kw):
    return dict(em=round(em, 2), faz="muda", prop=prop, para=para, dur=round(dur, 2), **kw)


def pula(em, alt=40, som=None):
    d = dict(em=round(em, 2), faz="pula", altura=alt)
    if som:
        d["som"] = som
    return d


def some(em):
    return dict(em=round(em, 2), faz="sai", jeito="aparece", dur=0.02)


def surge(em):
    return dict(em=round(em, 2), faz="entra", jeito="aparece", dur=0.02)


def tam(s, mx=64):
    n = max(len(l) for x in s.values() for l in x.split("\n"))
    return int(min(mx, 900 / (0.52 * n)))


def tx(c, id, s, sx, sy, em, c1=None, k=0, dur=None, sai=None, **kw):
    """Texto em posicao de TELA; c1 = camera final do trecho: o texto acompanha a camera e fica parado na tela."""
    kw.setdefault("som", None)
    kw.setdefault("cor", "#FFD23F")
    kw.setdefault("tam", tam(s))
    el = m.texto(c, id, s, sx, sy, round(em, 2), **kw)
    if sai is not None:
        el["acoes"][0].update(jeito="aparece", dur=0.02)
        el["acoes"].append(some(sai))
    if c1 is not None:
        x, y = c1.mundo(sx, sy)
        el["acoes"].append(dict(em=T[k], faz="move", para=[x, y], dur=round(dur, 2), curva="suave"))
        if c1.z != c.z:
            el["acoes"].append(dict(em=T[k], faz="escala", para=round(c.z / c1.z, 4), dur=round(dur, 2), curva="suave"))
    return el


def selo(c, id, s, em, **kw):
    """Carimbo de data no canto do mapa."""
    kw.setdefault("tam", 44)
    kw.setdefault("cor", "#FFF3E0")
    sx = kw.pop("sx", 0.76); sy = kw.pop("sy", 0.385)
    return tx(c, id, s, sx, sy, em, **kw)


def contador(c, pref, lista, t0, t1, **kw):
    """Contador que corre: um texto por numero."""
    out = []
    passo = (t1 - t0) / len(lista)
    for i, n in enumerate(lista):
        s = {"en": f"{pref['en']} {n}", "pt": f"{pref['pt']} {n}"}
        out.append(selo(c, f"cont{i}", s, t0 + i * passo, sai=(t0 + (i + 1) * passo) if i + 1 < len(lista) else 1e3, **kw))
    return out


def camacoes(k, c0, c1, d=None):
    d = d or (T[k + 1] - T[k])
    a = []
    if c1.z != c0.z:
        a.append(dict(em=T[k], faz="zoom", para=c1.z, dur=round(d, 2)))
    if (c1.cx, c1.cy) != (c0.cx, c0.cy):
        a.append(dict(em=T[k], faz="pan", para=[c1.cx, c1.cy], dur=round(d, 2)))
    return a


def cena(k, c, lugar, liga, els, acoes=None, **kw):
    kw.setdefault("deriva", 0.0)
    d = m.cena(T[k], c, liga, [], els, [], [], lugar=lugar, acoes=acoes, **kw)
    d["cenario"] = "chapado"
    return d


def dur(k):
    return T[k + 1] - T[k]


# ------------------------------------------------------------------ penhasco do quadro 0 (T1 = T19 = loop)
def quadro0(c, t0):
    fogo = (640, 1492)
    els = [O(c, "barco", "barco_longe", 842, 1048, 0.95),
           O(c, "manchas_queimadas", "manchas", 706, 1403, 1.0, pts=[[0, 0, 1.0], [100, -55, 0.8], [75, 40, 0.8], [-6, 152, 0.8]]),
           hum(c, "m3", *mu(c, 0.13, 0.80), "meio", [mover(c, mu(c, 0.19, 0.80)[0], mu(c, 0.19, 0.80)[1], t0, 2.6)], pose="correndo", passo=True,
               expressao="feliz", olhar="dir")]
    p3 = els[-1]
    p3["mao_d"] = [175, -300]; p3["vai_d"] = [22, 0, 2.6]; p3["mao_tipo"] = "aberta"
    wx, wy = mu(c, 0.40, 0.88)
    m1 = hum(c, "m1", wx, wy, "frente", pose="em_pe", expressao="surpreso", olhar="dir",
             mao_e=[-185, -285], mao_d=[185, -285], vai_e=[26, 6, 2.2], vai_d=[-26, 6, 2.2], mao_tipo="aberta")
    cy = m1["y"] * 1920; cx = m1["x"] * 1080
    els += [m1, O(c, "lagrima", "lagrima", cx - 62 * m1["escala"], cy - 190 * m1["escala"], 0.7, topo=True, permite_sobre_rosto=True),
            O(c, "fogueira", "fogueira", fogo[0], fogo[1], 0.78, topo=True, chama=1.0)]
    return els


# T1
c = m.cam(1.3, 0.5, 0.5)
rx, ry = mu(c, 0.84, 0.88)
els = quadro0(c, 0.0)
els += [O(c, "pedra", "pedra", rx, ry, 0.85, topo=True),
        pipo(c, rx, ry, [pula(0.5, 55), pula(1.7, 45), pula(2.9, 55)], olhar="cima", sobrancelha=1.0, boca="o", palpebra=0.0),
        tx(c, "t_lord", {"en": "NO LORD OF THE FLIES", "pt": "NINGUÉM VIROU BICHO"}, 0.5, 0.155, 0.0),
        selo(c, "s66", {"en": "SEPT 1966", "pt": "SET 1966"}, 0.0, tam=46)]
cena(0, c, L_PEN, "T1 You think stranded kids turn on each other. Not these. (quadro 0: o menino acena chocado para o barco; fogueira e manchas queimadas atras)", els, tom="dourado")

# T2 mapa: partida de Tonga
c = m.cam(1.3, 0.35, 0.5); c1 = m.cam(1.3, 0.6, 0.5); d = dur(1)
a, b = mu(c, 0.26, 0.565), mu(c1, 0.54, 0.505)
px, py = mu(c, 0.80, 0.92)
t_boat = T[1] + 0.35
els = [O(c, "tonga", "ilhota_tonga", *mu(c, 0.22, 0.625), 0.95),
       O(c, "barquinho", "barquinho6", a[0], a[1], 0.92, acoes=[mover(c, b[0], b[1], t_boat, d - 0.4)]),
       pipo(c, px, py, olhar="dir", sobrancelha=0.7, boca="sorriso", palpebra=0.0, maos=[[-160, 150], [205, -90]], vai_maos=[22, 0, 2.4]),
       tx(c, "t_tonga", {"en": "TONGA · 1965 · 6 BOYS", "pt": "TONGA · 1965 · 6 MENINOS"}, 0.5, 0.155, T[1] + 0.3, c1=c1, k=1, dur=d),
       selo(c, "s65", {"en": "JUNE 1965", "pt": "JUN 1965"}, T[1], c1=c1, k=1, dur=d, tam=46)]
cena(1, c, L_MAPA, "T2 Tonga, 1965. Six schoolboys take a small boat out to sea. (rota nasce em Tonga com o barquinho de seis cabecinhas; Pipo acena da areia)",
     els, acoes=camacoes(1, c, c1), rotas=[[[a, ((a[0] + b[0]) / 2, a[1] - 40), b], t_boat, d - 0.4]])

# T3 tempestade
c = m.cam(1.3, 0.5, 0.5)
bx, by = mu(c, 0.52, 0.54)
tv, tl = tw(2, "sail"), tw(2, "rudder")
px, py = mu(c, 0.80, 0.92)
els = [O(c, "barquinho", "barquinho6", bx, by, 1.15, gira=1.0, acoes=[muda("vela", 0.0, tv, 0.04), muda("leme", 0.0, tl + 0.1, 0.04)]),
       O(c, "vela", "pano", bx + 20, by - 150, 1.2, topo=True, qual="vela", acoes=[some(T[2]), surge(tv), mover(c, *mu(c, 0.97, 0.30), tv, 0.7, "linear")]),
       O(c, "leme", "pano", bx - 120, by, 1.0, topo=True, qual="leme", acoes=[some(T[2]), surge(tl + 0.1), mover(c, *mu(c, 0.03, 0.62), tl + 0.1, 0.5, "linear")]),
       pipo(c, px, py, olhar="esq", sobrancelha=1.2, boca="triste", palpebra=0.0, maos=[[-172, -205], [172, -205]], vai_maos=[6, 0, 6])]
cena(2, c, L_MAPA, "T3 But a storm takes the sail, then the rudder. (tracos de tinta; a vela e o leme voam; Pipo segura o chapeu)", els, tom="tempestade",
     acoes=[dict(em=tv, faz="treme", forca=12, dur=0.5)])

# T4 deriva
c = m.cam(1.3, 0.5, 0.5)
a, b = mu(c, 0.42, 0.53), mu(c, 0.60, 0.50)
px, py = mu(c, 0.80, 0.92)
d = dur(3)
leque = pipo(c, px, py, olhar="esq", sobrancelha=0.1, boca="triste", palpebra=0.5, acessorio=None, maos=[[-165, 150], [205, 40]], vai_maos=[0, 40, 2.6])
hx, hy = pw(leque, 215, 10)
els = [O(c, "astro", "astro", *mu(c, 0.17, 0.39), 0.9),
       O(c, "barquinho", "barquinho6", a[0], a[1], 1.0, vela=0.0, leme=0.0, acoes=[mover(c, b[0], b[1], T[3], d, "linear")]),
       leque,
       O(c, "chapeu_leque", "chapeu_mao", hx, hy, PE * 0.8, topo=True, bal=[50, 2.6]),
       tx(c, "t_8d", {"en": "8 DAYS ADRIFT", "pt": "8 DIAS À DERIVA"}, 0.5, 0.155, T[3] + 0.2)]
els += contador(c, {"en": "DAY", "pt": "DIA"}, list(range(1, 9)), T[3], T[4] - 0.15, tam=52)
zz = [mu(c, 0.12, 0.60), mu(c, 0.22, 0.52), mu(c, 0.30, 0.58), mu(c, 0.38, 0.51), mu(c, 0.47, 0.56), mu(c, 0.56, 0.50), b]
cena(3, c, L_MAPA, "T4 So they drift eight days (barquinho sem vela em zigue-zague; contador de dias; Pipo se abana com o chapeu)", els, rotas=[[zz, T[3], d]])

# T5 ilha aparece
c = m.cam(1.3, 0.6, 0.48); c1 = m.cam(1.8, 0.66, 0.5); d = dur(4)
ix, iy = mu(c, 0.69, 0.525)
a, b = mu(c, 0.44, 0.585), mu(c, 0.545, 0.57)
px, py = mu(c, 0.795, 0.855)
els = [O(c, "ilha_ata", "ilha_alta", ix, iy, 0.82, u=0.0, acoes=[muda("u", 1.0, T[4], 0.7), muda("x_", 1.0, tw(3, "nobody"), 0.3, som="x")]),
       O(c, "barquinho", "barquinho6", a[0], a[1], 0.72, vela=0.0, leme=0.0, acoes=[mover(c, b[0], b[1], T[4], d)]),
       pipo(c, px, py, olhar="esq", sobrancelha=0.9, boca="o", palpebra=0.0, aponta_para=[-0.55, -1.0]),
       tx(c, "t_ata", {"en": "'ATA · NOBODY LIVES HERE", "pt": "'ATA · NINGUÉM MORA AQUI"}, 0.5, 0.155, tw(3, "island"), c1=c1, k=4, dur=d, tam=60)]
cena(4, c, L_MAPA, "T5 to Ata: an island where nobody lives (a ilha sobe do mapa com um X; o zoom fecha nela; Pipo aponta)", els, acoes=camacoes(4, c, c1), limpo=True)

# T6 costa: seis sem adulto
c = m.cam(1.0, 0.5, 0.5); c1 = m.cam(1.15, 0.5, 0.55); d = dur(5)
W_ = lambda x, y: (x * 1080, y * 1920)
t_week = tw(4, "week")
m5x, m5y = W_(0.13, 0.79)
hips = m5y - 154 * EH["meio"]
els = [O(c, "pedra_m5", "pedra", m5x, hips + 6, 0.7),
       hum(c, "m6", *W_(0.50, 0.725), "meio", pose="em_pe", expressao="nervoso", olhar="cima"),
       hum(c, "m5", m5x, m5y, "meio", pose="sentado", assento=False, expressao="cansado", olhar="baixo"),
       hum(c, "m4", *W_(0.71, 0.80), "meio", pose="em_pe", expressao="triste", olhar="dir"),
       hum(c, "m3", *W_(0.59, 0.805), "meio", pose="bracos_cruzados", expressao="nervoso", olhar="cima"),
       hum(c, "m2", *W_(0.43, 0.86), "frente", pose="em_pe", expressao="nervoso", olhar="cima", mao_d=[45, -300], mao_tipo="aberta"),
       hum(c, "m1", *W_(0.275, 0.885), "frente", pose="em_pe", expressao="triste", olhar="cima"),
       O(c, "pedra_pipo", "pedra", *W_(0.86, 0.915), 1.0, topo=True, cor="#6F6252")]
els += [pipo(c, *W_(0.86, 0.915), [pula(t_week, 70)], olhar="esq", sobrancelha=0.9, boca="reta", palpebra=0.15),
        selo(c, "s8", {"en": "DAY 8", "pt": "DIA 8"}, T[5], c1=c1, k=5, dur=d, tam=50)]
els[-2]["acoes"] += [dict(em=T[5] + 1.0, faz="olha", para="dir"), dict(em=T[5] + 2.2, faz="olha", para="esq"), dict(em=t_week - 0.3, faz="olha", para="camera"),
                     dict(em=t_week - 0.1, faz="sobrancelha", para=1.2)]
cena(5, c, L_COSTA, "T6 No grown-ups. No way home. Could you last a week? (os seis pequenos diante do paredao; Pipo olha para os lados)", els,
     acoes=camacoes(5, c, c1), tom="nublado")

# T7 horta: chuva, galinhas, horta
c = m.cam(1.3, 0.46, 0.5); c1 = m.cam(1.3, 0.54, 0.5); d = dur(6)
t_rain, t_chk, t_gard = tw(5, "rain"), tw(5, "wild"), tw(5, "plant")
tronco = (455, 1500)
px, py = mu(c, 0.22, 0.925)
m4a, m4b = (590, 1512), (668, 1512)
els = [O(c, "chuva", "chuva", 540, 1500, 1.0, acoes=[muda("u", 0.0, t_gard, 0.6)])]
for i, x in enumerate((835, 925, 1015)):
    els.append(O(c, f"banan{i}", "bananeira", x, 1400 + 6 * (i % 2), 1.0, alt=200 - 12 * (i % 2)))
m5 = hum(c, "m5", 790, 1465, "meio", ajoelhado=1, pose="em_pe", expressao="pensativo", olhar="baixo")
m5["mao_e"] = loc(m5, 842, 1420); m5["mao_d"] = loc(m5, 880, 1412); m5["vai_d"] = [0, 14, 1.6]
els += [m5, O(c, "pernas5", "pernas_joelho", 790, 1465, EH["meio"], topo=True, calca=MEN["m5"]["calca"]),
        O(c, "muda", "muda", 862, 1470, 0.9, topo=True),
        O(c, "troncos", "troncos", tronco[0], tronco[1], 0.85, topo=True, u=0.1, acoes=[muda("u", 1.0, t_rain, 2.2), muda("pingos", 0.0, t_gard, 0.6)])]
m4 = hum(c, "m4", m4a[0], m4a[1], "frente", [mover(c, m4b[0], m4b[1], t_chk - 0.4, 1.6, "linear")], pose="correndo", passo=True, expressao="gargalhada", olhar="dir")
m4["mao_d"] = [175, 120]; m4["mao_e"] = [30, 150]; m4["vai_d"] = [0, 30, 3]; m4["mao_tipo"] = "aberta"
els.append(m4)
for i, (x, y, cor) in enumerate(((640, 1590, "#F4EBD0"), (735, 1555, "#C98A4B"), (815, 1610, "#F4EBD0"))):
    els.append(O(c, f"galinha{i}", "galinha", x - 40, y, 0.8, topo=True, cor=cor, acoes=[mover(c, x + 70, y, t_chk - 0.3 + i * 0.1, 1.7, "linear")]))
pp = pipo(c, px, py, olhar="cima", sobrancelha=0.5, boca="o", palpebra=0.0)
mouth = pw(pp, 0, -22)
els.append(pp)
for i in range(3):
    t0 = t_rain + 0.1 + i * 0.75
    els.append(O(c, f"gota{i}", "gota", mouth[0], mouth[1] - 300, 0.55, topo=True, permite_sobre_rosto=True,
                 acoes=[some(T[6]), surge(t0), mover(c, mouth[0], mouth[1], t0, 0.5, "linear"), some(t0 + 0.52)]))
els += contador(c, {"en": "MONTH", "pt": "MÊS"}, [1, 2, 3], T[6], T[6] + 3.4, tam=48)
for el in els[-3:]:
    x, y = c1.mundo(0.76, 0.385)
    el["acoes"].append(dict(em=T[6], faz="move", para=[x, y], dur=round(d, 2), curva="suave"))
cena(6, c, L_HORTA, "T7 So they catch rain in hollow tree trunks, find wild chickens, and plant a garden. (agua enchendo os troncos; galinhas; mudas de bananeira)",
     els, acoes=camacoes(6, c, c1), tom="chuva", sol_em=t_gard)

# T8 / T9 o fogo
c = m.cam(1.8, 0.525, 0.577)
fogo = (640, 1492)
px, py = mu(c, 0.87, 0.915)


def esfrega(k, expr):
    m1 = hum(c, "m1", 505, 1536, "frente", ajoelhado=1, pose="em_pe", expressao=expr, olhar="dir")
    m1["mao_e"] = loc(m1, 566, 1420); m1["mao_d"] = loc(m1, 592, 1412)
    m1["vai_e"] = [24, 0, 5]; m1["vai_d"] = [24, 0, 5]; m1["mao_tipo"] = "punho"
    ex, ey = m1["x"] * 1080, m1["y"] * 1920
    return m1, [O(c, "pernas1", "pernas_joelho", 505, 1536, EH["frente"], topo=True, calca=MEN["m1"]["calca"]),
                O(c, "suor", "lagrima", ex - 95 * EH["frente"], ey - 140 * EH["frente"], 0.65, topo=True, permite_sobre_rosto=True)]


m1, extra = esfrega(7, "esforco")
els = [O(c, "manchas_queimadas", "manchas", 706, 1403, 1.0, u=0.0),
       O(c, "fogueira", "fogueira", fogo[0], fogo[1], 0.62, chama=0.0, falha=1.0), m1] + extra + \
      [O(c, "gravetos", "gravetos", 598, 1470, 0.66, topo=True, hz=5.0, amp=26),
       pipo(c, px, py, olhar="esq", sobrancelha=1.1, boca="triste", palpebra=0.0, maos=[[-105, -45], [105, -45]], vai_maos=[3, 0, 7])]
cena(7, c, L_PEN, "T8 But fire takes forever (close: o menino esfrega dois gravetos, so fumacinha; Pipo ansiosa)", els, tom="rosa")

t_catch = tw(6, "catches")
m1, extra = esfrega(8, "esforco")
m1["acoes"] += [dict(em=t_catch + 0.1, faz="expressao", para="feliz")]
els = [O(c, "manchas_queimadas", "manchas", 706, 1403, 1.0, u=0.0),
       O(c, "fogueira", "fogueira", fogo[0], fogo[1], 0.62, chama=0.0, falha=1.0, acoes=[muda("chama", 0.8, t_catch, 0.5, som="tesouro")]), m1] + extra + \
      [O(c, "gravetos", "gravetos", 598, 1470, 0.66, topo=True, hz=5.0, amp=26, acoes=[muda("brasa", 1.0, t_catch - 0.9, 0.7), muda("amp", 6, t_catch + 0.2, 0.2)]),
       pipo(c, px, py, [pula(t_catch + 0.15, 55), pula(t_catch + 0.6, 40)], olhar="esq", sobrancelha=1.2, boca="o", palpebra=0.0, maos=[[-190, -40], [190, -40]], vai_maos=[10, 18, 4])]
cena(8, c, L_PEN, "T9 one boy rubs two sticks until it finally catches (a primeira chama; Pipo vibra)", els, tom="rosa")

# T10 fogo aceso por mais de um ano
c = m.cam(1.3, 0.5, 0.5)
d = dur(9); per = d / 3.0
rx, ry = mu(c, 0.84, 0.88)
m1 = hum(c, "m1", *mu(c, 0.40, 0.88), "frente", pose="em_pe", expressao="feliz", olhar="dir")
lx, ly = 555, 1410
m1["mao_e"] = loc(m1, lx - 45, ly + 8); m1["mao_d"] = loc(m1, lx + 30, ly + 2); m1["vai_d"] = [0, 22, 1.2]; m1["vai_e"] = [0, 22, 1.2]
m6x, m6y = mu(c, 0.19, 0.80)
m6 = hum(c, "m6", m6x, m6y, "meio", [mover(c, m6x + 60, m6y, T[9], d)], pose="em_pe", passo=True, expressao="neutro", olhar="dir")
m6["mao_e"] = [-70, 40]; m6["mao_d"] = [90, 40]; m6["mao_tipo"] = "segura"
els = [O(c, "manchas_queimadas", "manchas", 706, 1403, 1.0, u=0.0, pts=[[0, 0, 1.0], [100, -55, 0.8], [75, 40, 0.8], [-6, 152, 0.8]],
         acoes=[muda("u", 1.0, T[9] + 0.5, d - 1.0)]),
       m6, O(c, "lenha6", "lenha", m6x + 4, m6y - 118, 0.65, topo=True, acoes=[mover(c, m6x + 64, m6y - 118, T[9], d)]),
       m1, O(c, "fogueira", "fogueira", 640, 1492, 0.8, topo=True, chama=1.0),
       O(c, "lenha1", "lenha", lx, ly + 8, 0.7, topo=True, n=2),
       O(c, "pedra", "pedra", rx, ry, 0.85, topo=True)]
pp = pipo(c, rx, ry, olhar="esq", sobrancelha=0.2, boca="reta", palpebra=0.1)
brilho = []
for i in range(3):
    t0 = T[9] + i * per
    pp["acoes"] += [dict(em=round(t0 + per * 0.32, 2), faz="palpebra", para=1.0, dur=0.15), dict(em=round(t0 + per * 0.72, 2), faz="palpebra", para=0.1, dur=0.15)]
    brilho += [dict(em=round(t0 + per * 0.25, 2), faz="brilho", para=0.62, dur=round(per * 0.22, 2)), dict(em=round(t0 + per * 0.68, 2), faz="brilho", para=1.0, dur=round(per * 0.22, 2))]
els += [pp, tx(c, "t_fire", {"en": "FIRE: LIT FOR 1+ YEAR", "pt": "FOGO ACESO 1+ ANO"}, 0.5, 0.155, T[9] + 0.2)]
els += contador(c, {"en": "MONTH", "pt": "MÊS"}, list(range(4, 14)), T[9], T[10] - 0.5, tam=48)
cena(9, c, L_PEN, "T10 So they keep it burning. For over a year. (dia e noite; as manchas pretas surgem; Pipo cochila e acorda)", els, acoes=brilho, ciclo=[T[9], per], tom="dourado")


# ------------------------------------------------------------------ a briga
def horta_fundo(c):
    return [O(c, f"banan{i}", "bananeira", x, 1330 + 6 * (i % 2), 1.0, alt=190 - 12 * (i % 2)) for i, x in enumerate((760, 860, 955))] + \
           [O(c, "troncos", "troncos", 205, 1330, 0.6, u=1.0, pingos=0.0)]


c = m.cam(1.3, 0.5, 0.5)
t_each = tw(8, "danger")
bx, by = 540, 1262
m2 = hum(c, "m2", *mu(c, 0.31, 0.88), "frente", pose="em_pe", expressao="bravo", olhar="dir", rot=6)
m3 = hum(c, "m3", *mu(c, 0.69, 0.88), "frente", pose="em_pe", expressao="bravo", olhar="esq", rot=-6)
m2["mao_d"] = loc(m2, bx - 55, by + 6); m3["mao_e"] = loc(m3, bx + 55, by + 6)
m2["vai_d"] = [26, 0, 3]; m3["vai_e"] = [26, 0, 3]; m2["mao_e"] = [-140, 70]; m3["mao_d"] = [140, 70]
px, py = mu(c, 0.87, 0.93)
pp = pipo(c, px, py, olhar="esq", sobrancelha=0.9, boca="o", palpebra=0.0, acessorio=None, maos=[[-175, -130], [175, -130]])
hx, hy = pw(pp, 0, -150)
t_peek = T[10] + 1.5
els = horta_fundo(c) + [m2, m3, O(c, "banana", "banana", bx, by, 0.85, topo=True, acoes=[mover(c, bx - 12, by, T[10] + 0.3, 0.3), mover(c, bx + 14, by, T[10] + 0.9, 0.3),
                                                                                        mover(c, bx, by, T[10] + 1.5, 0.3)]),
                        pp, O(c, "chapeu_olhos", "chapeu_mao", hx, hy, PE, topo=True, permite_sobre_rosto=True,
                              acoes=[mover(c, hx, hy - 30, t_peek, 0.25)])]
cena(10, c, L_HORTA, "T11 But the real danger is each other (dois nariz com nariz puxando uma banana; Pipo tapa os olhos com o chapeu e espia)", els)

c = m.cam(1.3, 0.5, 0.55); c1 = m.cam(1.0, 0.5, 0.5)
P_ = lambda sx, sy: mu(c, sx, sy)
m1 = hum(c, "m1", *P_(0.13, 0.86), "frente", pose="bracos_cruzados", expressao="bravo", olhar="dir")
m2 = hum(c, "m2", *P_(0.31, 0.865), "frente", pose="em_pe", expressao="bravo", olhar="dir")
m3 = hum(c, "m3", *P_(0.50, 0.86), "frente", pose="em_pe", expressao="bravo", olhar="esq")
bx = (m2["x"] + m3["x"]) * 540; by = m2["y"] * 1920 - 8
m2["mao_d"] = loc(m2, bx - 38, by + 4); m3["mao_e"] = loc(m3, bx + 38, by + 4); m2["vai_d"] = [18, 0, 3]; m3["vai_e"] = [18, 0, 3]
m5x, m5y = P_(0.80, 0.80)
els = horta_fundo(c) + [
    hum(c, "m6", *P_(0.405, 0.665), "meio", pose="maos_na_cabeca", expressao="nervoso", olhar="camera"),
    O(c, "tronco5", "tronco_seco", m5x, m5y, EH["meio"]),
    hum(c, "m5", m5x, m5y, "meio", pose="sentado", assento=False, expressao="cansado", olhar="camera"),
    hum(c, "m4", *P_(0.675, 0.765), "meio", pose="em_pe", expressao="pensativo", olhar="esq"),
    m3, m2, m1, O(c, "banana", "banana", bx, by, 0.55, topo=True)]
px, py = P_(0.87, 0.925)
els.append(pipo(c, px, py, [pula(tw(8, "zero"), 30)], olhar="camera", sobrancelha=0.3, boca="reta", palpebra=0.2, maos=[[-80, 120], [80, 120]]))
cena(11, c, L_HORTA, "T12 Six teens, one rock, zero privacy (o zoom abre: seis apertados na cratera; Pipo espremida olha para a camera)", els, acoes=camacoes(11, c, c1))

# T13 a regra
c = m.cam(1.3, 0.5, 0.5)
t_go, t_then, t_come, t_say, t_sorry = tw(9, "go"), tw(9, "then"), tw(9, "come"), tw(9, "say"), tw(9, "sorry")
ix, iy = 540, 1140
ty = 1185
ida, volta = t_go - 0.35, t_come
els = [O(c, "ilha_ata", "ilha_cima", ix, iy, 0.8, u=0.0, acoes=[muda("u", 1.0, ida, t_then - ida, curva="linear")])]
for id_, cor, x0, x1, dr in (("token_m2", "#6B7F3A", 500, 335, 1), ("token_m3", "#B5452B", 590, 755, -1)):
    els.append(O(c, id_, "boneco", x0, ty, 0.95, topo=True, cor=cor, dir=dr, anda=0.0,
                 acoes=[muda("anda", 1.0, ida, 0.1), muda("dir", -dr, ida, 0.05), mover(c, x1, ty, ida, t_then - ida, "suave"), muda("anda", 0.0, t_then, 0.1),
                        muda("dir", dr, t_come - 0.05, 0.05), muda("anda", 1.0, volta, 0.1), mover(c, x0, ty, volta, t_say - volta), muda("anda", 0.0, t_say, 0.1)]))
rx, ry = mu(c, 0.19, 0.80)
els.append(O(c, "relogio", "relogio", rx, ry, 0.85, topo=True, acoes=[muda("horas", 4.0, t_then - 0.9, t_come - t_then + 0.9, curva="linear")]))
px, py = mu(c, 0.855, 0.92)
p1 = pipo(c, px, py, [some(t_sorry)], olhar="esq", sobrancelha=0.7, boca="reta", palpebra=0.0)
p2 = pipo(c, px, py, [some(T[12]), surge(t_sorry), pula(t_sorry + 0.1, 45)], id="pipo_palmas", olhar="esq", sobrancelha=0.9, boca="sorriso", palpebra=0.0,
          maos=[[-62, 45], [62, 45]], vai_maos=[34, 0, 3.4])
els += [p1, p2, tx(c, "t_rule", {"en": "FIGHT = SPLIT UP,\nTHEN SORRY", "pt": "BRIGOU = SEPARA,\nDEPOIS DESCULPA"}, 0.5, 0.17, T[12] + 0.4, tam=60)]
cena(12, c, L_MAPA, "T13 So the rule: two boys fight, they go to opposite ends, then come back and say sorry. (ilha vista de cima; duas trilhas; relogio; aperto de maos)",
     els, areia=1420, limpo=True)

# T14 a queda
c = m.cam(1.3, 0.45, 0.5); c1 = m.cam(1.3, 0.60, 0.5); d = dur(13)
t_falls = tw(10, "falls")
fx, fy = 640, 1492
m2 = hum(c, "m2", 705, 1496, "frente", pose="em_pe", passo=True, expressao="feliz", olhar="dir")
m2["flutua"] = "queda fora de quadro"; m2["sombra"] = False
m2["acoes"] += [mover(c, 925, 1520, T[13] + 0.2, t_falls - T[13] - 0.2, "linear"), dict(em=t_falls, faz="expressao", para="nervoso"), dict(em=t_falls, faz="pose", para="maos_na_cabeca"),
                dict(em=t_falls, faz="gira", para=28, dur=0.35), mover(c, 1010, 1640, t_falls, 0.3, "linear"), mover(c, 1040, 2500, t_falls + 0.3, 0.45, "linear"),
                some(t_falls + 0.8)]
m4a, m1a = mu(c, 0.21, 0.80), (500, 1524)
m4 = hum(c, "m4", m4a[0], m4a[1], "meio", [mover(c, 560, m4a[1], t_falls + 0.25, 1.4)], pose="correndo", passo=True, expressao="neutro", olhar="dir")
m4["acoes"] += [dict(em=t_falls + 0.05, faz="expressao", para="nervoso")]
m1 = hum(c, "m1", m1a[0], m1a[1], "frente", [mover(c, 750, 1524, t_falls + 0.3, 1.5)], pose="correndo", passo=True, expressao="neutro", olhar="dir")
m1["acoes"] += [dict(em=t_falls + 0.05, faz="expressao", para="surpreso")]
px, py = mu(c, 0.335, 0.925)
pp = pipo(c, px, py, olhar="dir", sobrancelha=1.1, boca="o", palpebra=0.1)
boca = pipo(c, px, py, [some(T[13]), surge(t_falls + 0.1), pula(t_falls + 0.15, 35)], id="pipo_susto", olhar="dir", sobrancelha=1.2, boca="o", palpebra=0.0,
            maos=[[-40, -28], [40, -28]])
pp["acoes"].append(some(t_falls + 0.1))
els = [O(c, "manchas_queimadas", "manchas", 706, 1403, 1.0), O(c, "fogueira", "fogueira", 640, 1380, 0.55, chama=0.8),
       m4, m1, m2, O(c, "poeira", "poeira", 950, 1540, 1.0, topo=True, u=0.0, acoes=[muda("u", 1.0, t_falls + 0.15, 1.2, curva="linear")]),
       pp, boca]
cena(13, c, L_PEN, "T14 But one day, a boy falls from a cliff and breaks his leg. (escorrega na borda e sai do quadro por baixo; so poeira)", els,
     acoes=camacoes(13, c, c1, min(d, t_falls - T[13] + 0.6)), tom="rosa")

# T15 a tala
c = m.cam(1.3, 0.5, 0.5)
t_splint, t_leaves = tw(11, "splint"), tw(11, "leaves")
m2x, m2y = 545, 1498
m2 = hum(c, "m2", m2x, m2y, "frente", ajoelhado=1, pose="em_pe", expressao="triste", olhar="camera", permite_sobre_rosto=True)
m2["mao_e"] = [-150, 110]; m2["mao_d"] = [130, 130]
m2["acoes"] += [dict(em=t_leaves + 0.2, faz="expressao", para="feliz")]
m1 = hum(c, "m1", 292, 1530, "frente", ajoelhado=1, pose="em_pe", expressao="pensativo", olhar="dir")
m1["mao_e"] = loc(m1, 375, 1425); m1["mao_d"] = loc(m1, 425, 1405); m1["vai_d"] = [14, 8, 2.2]
m3 = hum(c, "m3", 710, 1458, "meio", pose="em_pe", expressao="pensativo", olhar="esq")
m3["mao_e"] = [-170, 20]; m3["mao_d"] = [60, 30]; m3["mao_tipo"] = "segura"
m3x, m3y, e3 = m3["x"] * 1080, m3["y"] * 1920, m3["escala"]
px, py = mu(c, 0.875, 0.925)
pp = pipo(c, px, py, olhar="esq", sobrancelha=0.6, boca="sorriso", palpebra=0.1, aponta_para=[-1.0, -0.15])
lx, ly = pw(pp, -278, 28)
joinha = hum(c, "m2_joinha", m2x, m2y, "frente", quem="m2", ajoelhado=1, pose="em_pe", expressao="feliz", olhar="camera", mao_e=[-150, 110], mao_d=[165, -40], mao_tipo="aponta", permite_sobre_rosto=True)
m2["acoes"].append(some(t_leaves + 0.3)); joinha["acoes"] = [some(T[14]), surge(t_leaves + 0.3)]
els = horta_fundo(c) + [
    O(c, "tronco2", "tronco_seco", m2x, m2y, EH["frente"]), m3,
    O(c, "folha_a", "folha", m3x - 60 * e3, m3y + 70 * e3, 0.65, topo=True, ang=-0.5), O(c, "folha_b", "folha", m3x + 20 * e3, m3y + 35 * e3, 0.6, topo=True, ang=0.4),
    m2, joinha, m1,
    O(c, "pernas1", "pernas_joelho", 292, 1530, EH["frente"], topo=True, calca=MEN["m1"]["calca"]),
    O(c, "tala", "pernas_tala", m2x, m2y, EH["frente"], topo=True, esp=-1, u=0.0, calca=MEN["m2"]["calca"], acoes=[muda("u", 1.0, t_splint - 0.3, 1.0, som="pergaminho")]),
    pp, O(c, "folha_pipo", "folha", lx, ly, 0.5, topo=True, ang=-0.9)]
cena(14, c, L_HORTA, "T15 So the others carry him up and splint it with sticks and leaves. (gravetos e folhas amarrados na perna; polegar para cima; Pipo estende uma folha)", els)

# T16 o barco de pesca no mapa
c = m.cam(1.3, 0.5, 0.5)
t_cap = tw(12, "captain")
a, b = mu(c, 0.86, 0.585), mu(c, 0.665, 0.55)
ix, iy = mu(c, 0.38, 0.53)
px, py = mu(c, 0.86, 0.92)
pp = pipo(c, px, py, olhar="esq", sobrancelha=0.9, boca="o", palpebra=0.0)
pp["acoes"].append(dict(em=round(t_cap - 0.4, 2), faz="escala", para=round(PE * 1.28, 4), dur=round(T[16] - t_cap + 0.3, 2), curva="suave"))
els = [O(c, "ilha_ata", "ilha_alta", ix, iy, 0.75, fumo=1.0),
       O(c, "barco_mapa", "barco_mapa", a[0], a[1], 0.9, acoes=[mover(c, b[0], b[1], T[15] + 0.2, dur(15) - 0.5)]),
       pp, selo(c, "s15", {"en": "MONTH 15\nSEPT 1966", "pt": "MÊS 15\nSET 1966"}, T[15] + 1.6, tam=46, sy=0.395)]
cena(15, c, L_MAPA, "T16 And that fire? Fifteen months in, a fishing captain (fumaca na ilha; o barco de pesca chega pela rota; Pipo comeca a inchar)",
     els, rotas=[[[mu(c, 0.99, 0.62), a, b], T[15] - 0.6, dur(15)]], limpo=True)

# T17 PICO: o capitao ve as manchas
c = m.cam(1.3, 0.5, 0.5)
t_burn = tw(12, "burned")
wx, wy = mu(c, 0.70, 0.80)
W = hum(c, "warner", wx, wy, "frente", esc=EW, pose="em_pe", expressao="surpreso", olhar="esq", **WARNER)
W["mao_e"] = [-62, -205]; W["mao_d"] = [62, -205]; W["mao_tipo"] = "segura"
px, py = mu(c, 0.15, 0.92)
pp = pipo(c, px, py, [dict(em=round(t_burn, 2), faz="estoura", som="estouro")], olhar="dir", sobrancelha=1.2, boca="o", palpebra=0.0)
els = [O(c, "manchas_queimadas", "manchas", 452, 806, 0.9, anel=0.0, raio=140, acoes=[muda("anel", 1.0, t_burn - 0.2, 0.35, som="x")]),
       O(c, "cabine", "barco_deck", wx, wy, 1.0, parte="cabine"), O(c, "casco", "barco_deck", wx, wy, 1.0, parte="casco"), W,
       O(c, "binoculo", "binoculo", wx, wy - 270 * EW + 0 - 232 * EW + 268 * EW, 0.8, topo=True, permite_sobre_rosto=True),
       O(c, "pedra_pipo", "pedra", px, py, 0.9, topo=True, cor="#6F6252"),
       pp, tx(c, "t_burn", {"en": "BURNED PATCHES = PEOPLE", "pt": "MANCHA QUEIMADA = GENTE"}, 0.5, 0.155, t_burn)]
# binoculo na altura dos olhos
for el in els:
    if el["id"] == "binoculo":
        el["y"] = round((W["y"] * 1920 - 228 * EW) / 1920, 4)
cena(16, c, L_COSTA, "T17 sees burned patches on the cliffs (binoculo; anel nas manchas do alto; Pipo INCHA e ESTOURA)", els, tom="dourado",
     acoes=[dict(em=round(t_burn, 2), faz="treme", forca=10, dur=0.35)])

# T18 o resgate
c = m.cam(1.3, 0.5, 0.5)
t_all = tw(13, "All")
d = dur(17)
W = hum(c, "warner", wx, wy, "frente", esc=EW, pose="em_pe", expressao="feliz", olhar="esq", rot=-12, **WARNER)
W["mao_e"] = [-215, 150]; W["mao_d"] = [70, 150]; W["mao_tipo"] = "aberta"
els = [O(c, "manchas_queimadas", "manchas", 452, 830, 0.6)]
for i, (id_, x) in enumerate((("m2", 0.17), ("m3", 0.27), ("m4", 0.375), ("m5", 0.48), ("m6", 0.585))):
    hx = mu(c, x, 0.5)[0]
    h = hum(c, id_, hx, 808 + 8 * (i % 2), "fundo", [pula(T[17] + 0.2 + i * 0.22, 24), pula(t_all + i * 0.1, 30)], pose="em_pe", expressao="feliz", olhar="dir")
    h["mao_d"] = [150, -330]; h["vai_d"] = [45, 0, 2.2 + 0.15 * i]; h["mao_tipo"] = "aberta"
    # entram so depois que a legenda do trecho anterior (no alto) sai da tela
    h["acoes"] += [some(T[17]), surge(T[17] + 0.18)]
    els.append(h)
s0, s1 = mu(c, 0.30, 0.5)[0], mu(c, 0.47, 0.5)[0]
cy_ = 1590
m1 = hum(c, "m1", s0, cy_ + 338 * EH["frente"], "frente", [mover(c, s1, cy_ + 338 * EH["frente"], T[17], 2.6)], pose="em_pe", expressao="esforco", olhar="dir", camada="topo")
m1["mao_d"] = [95, -330]; m1["mao_e"] = [-205, -120]; m1["vai_e"] = [40, 50, 1.4]; m1["flutua"] = "nadando"; m1["sombra"] = False
m1["acoes"] += [dict(em=round(t_all - 0.6, 2), faz="expressao", para="feliz")]
px, py = mu(c, 0.12, 0.92)
els += [O(c, "cabine", "barco_deck", wx, wy, 1.0, parte="cabine"), W, O(c, "casco", "barco_deck", wx, wy, 1.0, parte="casco", topo=True),
        m1, O(c, "agua", "agua", 560, 1566, 1.0, topo=True, w=800, alt=620),
        O(c, "pedra_pipo", "pedra", px, py, 0.9, topo=True, cor="#6F6252"),
        pipo(c, px, py, [pula(T[17] + 0.3, 60), pula(T[17] + 1.4, 50), pula(t_all, 70), pula(t_all + 0.6, 50)], forma="pipoca", olhar="dir", sobrancelha=0.9, boca="sorriso", palpebra=0.0),
        tx(c, "t_alive", {"en": "ALL 6 ALIVE · SEPT 11, 1966", "pt": "OS 6 VIVOS · 11/09/1966"}, 0.5, 0.15, t_all, som="tesouro")]
cena(17, c, L_COSTA, "T18 One boy swims out to his boat. All six are alive. (um menino nada ate o barco; cinco acenam do alto; o capitao estende a mao)", els, tom="dourado")

# T19 = quadro 0 (loop): pipoca bate o pe na mancha queimada
c = m.cam(1.3, 0.5, 0.5)
rx, ry = mu(c, 0.84, 0.88)
mx, my = 752, 1568
els = quadro0(c, T[18])
pp = pipo(c, rx, ry, [mover(c, mx, my - 200 * PE, T[18] + 0.15, 0.3), pula(T[18] + 0.15, 70), pula(T[18] + 0.75, 40, "madeira"), pula(T[18] + 1.25, 40, "madeira")],
          forma="pipoca", olhar="camera", sobrancelha=1.2, boca="sorriso_torto", palpebra=0.0)
els += [O(c, "pedra", "pedra", rx, ry, 0.85, topo=True), O(c, "poeira", "poeira", mx, my, 0.6, topo=True, u=0.0,
        acoes=[muda("u", 0.98, T[18] + 1.1, 0.5, curva="linear")]), pp,
        tx(c, "t_final", {"en": "Did you spot what\nthe captain saw?", "pt": "Viu o que o\ncapitão viu?"}, 0.5, 0.17, T[18] + 0.4, tam=60),
        selo(c, "s66", {"en": "SEPT 1966", "pt": "SET 1966"}, T[18], tam=46)]
cena(18, c, L_PEN, "T19 Surprised? Because (volta ao quadro 0; Pipo pipoca pisa numa mancha queimada e ergue a sobrancelha; pergunta na tela; corte seco para T1)", els, tom="dourado")

m.cenas[0]["cenario"] = "rua"      # gancho.py recusa 'chapado'; o fundo vem do estilo

# ------------------------------------------------------------------ monta
for cn in m.cenas:                      # "move" de humano e escrito em px dos PES; o motor move o CENTRO
    for el in cn["elementos"]:
        if el["tipo"] == "humano":
            for a in el["acoes"]:
                if a.get("faz") == "move":
                    a["para"] = [a["para"][0], round(a["para"][1] - 338 * el["escala"] / 1920, 4)]
sfx = [["pergaminho", 0.05, 0.3], ["mar", 0.0, 0.3], ["tinta", T[1] + 0.3, 0.35], ["whoosh", T[2], 0.3], ["rangido", tw(2, "rudder"), 0.35],
       ["tinta", T[3] + 0.3, 0.3], ["mar", T[5], 0.3], ["mar", T[6], 0.2], ["pop", tw(5, "wild"), 0.35], ["madeira", T[7] + 0.2, 0.4], ["madeira", T[8] + 0.2, 0.4],
       ["madeira", T[9] + 0.5, 0.3], ["pergaminho", T[9] + 1.6, 0.25], ["x", T[10] + 0.3, 0.3], ["pop", T[11] + 0.6, 0.3], ["tinta", tw(9, "go"), 0.35],
       ["tesouro", tw(9, "sorry"), 0.3], ["x", tw(10, "falls") + 0.2, 0.35], ["mar", T[15], 0.3], ["tinta", T[15] + 1.6, 0.3], ["mar", T[17], 0.3], ["pop", T[18] + 0.45, 0.3]]
sfx = [[n, round(t, 2), v] for n, t, v in sfx]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="mapa_antigo", cauda=0.0)
erros = m.valida(aviso=True) or []
for e in erros:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas; cortes:", T)
