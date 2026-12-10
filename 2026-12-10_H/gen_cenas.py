"""cenas.json do 2026-12-10_H (sumico de Agatha Christie, 1926; livro_popup + carro_1926 de kit2d/popup_1926.py).
Derivado de decupagem.json T1..T12 = cenas 0..11, cortes nos tempos reais do timing.json EN (0,1 s antes da fala).
Desvios (ver bilhete): T2 motorista desenhada no proprio carro; T5 marido de lado (sem vista de costas); cameras de T7/T9 mais suaves."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar
import decupagem as D

EST = carregar("livro_popup")
TM = json.load(open(f"{HERE}/timing.json"))
L = TM["lines"]
MC.LUGARES["popup"] = dict(cenario="chapado", luz="dia", paleta="mostarda", extras={}, chao_y=840,
                           descricao="livro pop-up aberto", superficies={"piso": 0, "mesa": 0, "balcao": 0})
m = Molde("popup", TM)
m.BASE.update({k: v[0] for k, v in EST.BASE_SOMBRA.items()})
INI = [0.0] + [round(l["start"] - 0.1, 2) for l in L[1:]]
FIM = INI[1:] + [round(TM["total"], 2)]
tw = m.tw
H_ = 1920.0


def tam(s, mx=64):
    n = max(len(l) for x in s.values() for l in x.split("\n"))
    return int(min(mx, 905 / (0.52 * n)))


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    kw.setdefault("cor", "#FFD23F")
    kw.setdefault("tam", tam(s))
    return m.texto(c, id, s, sx, sy, em, **kw)


def hum(c, id, sx, sy, plano="frente", acoes=None, **kw):
    return m.humano(c, id, sx, sy, D.escala_motor(1.0, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, sx, sy, acoes=None, forma=None, olhar="dir", **kw):
    kw.setdefault("sombra_larg", 2.3)
    kw.setdefault("acessorio", "chapeu_detetive")
    kw.setdefault("sobre", "piso")
    return m.pipo(c, sx, sy, D.escala_motor(0.244, "frente", "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, **kw)


def ob(c, id, tipo, sx, sy, larg, nativo, plano="frente", **kw):
    """Objeto: larg = largura NA TELA (px a 1080); (sx, sy) = base."""
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, larg / nativo, plano=plano, sobre="piso", **kw)


def fl(c, id, tipo, sx, sy, larg, nativo, plano="frente", motivo="peca de papel presa no livro", **kw):
    """Objeto sem apoio no chao: (sx, sy) = CENTRO (origem do desenho)."""
    return m.obj(c, id, tipo, sx, sy, larg / nativo, plano=plano, parede=True, flutua=motivo, sombra=False, **kw)


def lupa(c, sx, sy, acoes=None):
    return fl(c, "lupa", "lupa_1926", sx, sy, 105, 110, motivo="na mao da Pipo", acoes=acoes or [], permite_sobre_rosto=False)


def mv(c, sx, sy, t0, dur, curva="linear"):
    """move de um objeto/elemento cuja origem fica em (sx, sy)."""
    wx, wy = c.mundo(sx, sy)
    return dict(em=round(t0, 2), faz="move", para=[wx, wy], dur=round(dur, 2), curva=curva)


def mvh(c, sx, sy, t0, dur, plano):
    wx, wy = c.mundo(sx, sy)
    return dict(em=round(t0, 2), faz="move", para=[wx, round(wy - 338 * D.escala_motor(1.0, plano, "humano") / H_, 4)], dur=round(dur, 2), curva="linear")


def camacoes(t0, c0, c1, d):
    a = []
    if c1.z != c0.z:
        a.append(dict(em=t0, faz="zoom", para=c1.z, dur=d))
    if (c1.cx, c1.cy) != (c0.cx, c0.cy):
        a.append(dict(em=t0, faz="pan", para=[c1.cx, c1.cy], dur=d))
    return a


def cena(k, c, lugar, liga, fundo=(), pers=(), frente=(), textos=(), sobe=False, **kw):
    d = m.cena(INI[k], c, liga, fundo, pers, frente, textos, lugar=lugar, **kw)
    d["texto_pagina"] = ""
    d["popup_t"] = round(INI[k], 2) if sobe else -3.0
    return d


# ------------------------------------------------------------------ elenco
AG = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#8A8F99", vestido="#8A8F99", sapato="#2B2233", manga="longa", colar="#F7F3E8", cloche="#2B3A67")
BJ = dict(idade="adulto", cabelo="curto", cabelo_cor="preto", pele="clara", roupa="#2B2530", calca="#2B2530", sapato="#1B1720", manga="longa", gravata="#C0504D")
PO = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#22345E", calca="#22345E", sapato="#1B1720", manga="longa", bone="#22345E", barba="bigode")
AR = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho_escuro", pele="clara", roupa="#7A4B3A", calca="#5A3426", sapato="#2B1D16", manga="longa", bone="#5A3426", gravata="#2B3A67")
JO = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="media", roupa="#4F9E5B", calca="#5A4A3A", sapato="#2B1D16", manga="longa", bone="#8A5A3A")
M1 = dict(idade="adulto", cabelo="curto", cabelo_cor="grisalho", pele="clara", roupa="#F4F4F0", calca="#3A3A46", sapato="#1B1720", manga="longa", gravata="#2B3A67")
M2 = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho_escuro", pele="media", roupa="#2B2B3A", calca="#2B2B3A", sapato="#1B1720", manga="longa", oculos=True, gravata="#C0504D")
V1 = dict(idade="adulto", cabelo="curto", cabelo_cor="loiro", pele="clara", roupa="#C9A97A", calca="#6A5440", sapato="#2B1D16", manga="longa", gravata="#C0504D")
V2 = dict(idade="adulto", cabelo="curto", cabelo_cor="preto", pele="escura", roupa="#3F7A52", calca="#33333F", sapato="#1B1720", manga="longa", bone="#33333F")
V3 = dict(idade="adulto", cabelo="coque", cabelo_cor="ruivo", pele="clara", roupa="#C0504D", vestido="#C0504D", sapato="#2B1D16", manga="longa", cloche="#7A2F33")


def bj_na_mao(c, sx, sy, plano="meio"):
    """banjo no peito de um humano com os pes em (sx, sy)."""
    s = D.escala_motor(1.0, plano) * c.z
    return fl(c, "banjo_i", "banjo_1926", sx - 14 * s / 1080, sy - (338 + 10) * s / H_, 235 * s / 0.78, 270, motivo="nas maos do banjoista")


def maos(**kw):
    return kw


# ------------------------------------------------------------------ saguao (quadro 0 e loop)
def saguao(c, t0, fim=False):
    fundo = [ob(c, "balcao", "balcao_hotel", 0.78, 0.71, 330, 300 * 1.0, "fundo", w=300),
             ob(c, "livro_hospedes", "registro_hotel", 0.775, 0.535, 330, 352, "fundo", nome="T. NEELE"),
             ob(c, "piano", "piano_1926", 0.215, 0.725, 400, 430, "fundo")]
    bj = hum(c, "banjo", 0.27, 0.815, "meio", pose="em_pe", expressao="surpreso", olhar="dir", mao_d=[80, 40], mao_e=[-40, 80], **BJ)
    ag = hum(c, "agatha", 0.545, 0.885, "frente", pose="sentado", expressao="charmoso", olhar="baixo", mao_d=[132, 138], mao_e=[-132, 138], **AG)
    bi = bj_na_mao(c, 0.27, 0.815)
    jn = ob(c, "jornal", "jornal_1926", 0.545, 0.842, 285, 310, manchete={"en": "MISSING", "pt": "SUMIDA"})
    return fundo, [bj, ag], [bi, jn]


# T1
c = m.cam(1.3, 0.5, 0.5)
f, p, fr = saguao(c, 0.0)
pp = pipo(c, 0.10, 0.915, olhar="dir", sobrancelha=0.8, boca="o")
cena(0, c, "castelo", "You'd think she vanished. She was actually reading about it. (quadro 0: ela le o proprio sumico; banjoista chocado; livro T. NEELE no balcao)",
     fundo=f, pers=p, frente=fr + [pp, lupa(c, 0.18, 0.855)], textos=[T(c, "t_miss", {"en": "MISSING? NOT QUITE", "pt": "SUMIDA? NEM TANTO"}, 0.5, 0.16, 0.0)])

# T2 vila a noite: carro sai
c = m.cam(1.0, 0.45, 0.5); C2 = m.cam(1.0, 0.55, 0.5)
car = ob(c, "carro", "carro_1926", 0.40, 0.85, 600, 540, farois=True, motorista=True, motor=True, sombra=True,
         acoes=[mv(c, 0.70, 0.85, INI[1] + 1.4, FIM[1] - INI[1] - 1.4, "suave")])
pp = pipo(c, 0.13, 0.93, olhar="dir", sobrancelha=0.6, boca="o")
cena(1, c, "vila", "December 1926: she drove away from home. (casinhas sobem; carro 1920 com farois sai a noite)", pers=[pp], frente=[car], sobe=True,
     textos=[T(c, "t_dec", {"en": "DEC 3, 1926", "pt": "3/12/1926"}, 0.5, 0.16, INI[1] + 0.25)], acoes=camacoes(INI[1], c, C2, FIM[1] - INI[1]), brilho=0.72)

# T3 encosta: carro vazio
c = m.cam(1.0, 0.5, 0.52); C3 = m.cam(1.18, 0.5, 0.57)
car = ob(c, "carro", "carro_1926", 0.60, 0.80, 500, 540, farois=True, casaco=True, sombra=True, rot=0.07)
mato = []
pol = hum(c, "policial", 0.19, 0.87, "frente", pose="maos_na_cabeca", expressao="pensativo", olhar="dir", **PO)
pp = pipo(c, 0.84, 0.91, olhar="esq", sobrancelha=1.0, boca="o")
cena(2, c, "floresta", "next morning her car turned up on a hillside, lights on, fur coat inside. (carro vazio na encosta; policial coca a cabeca)",
     fundo=mato, pers=[pol], frente=[car, pp], sobe=True,
     textos=[T(c, "t_lights", {"en": "LIGHTS ON\nNO DRIVER", "pt": "FARÓIS ACESOS\nSEM MOTORISTA"}, 0.5, 0.215, INI[2] + 0.4, tam=54)], acoes=camacoes(INI[2], c, C3, FIM[2] - INI[2]))

# T4 buscadores
c = m.cam(1.0, 0.5, 0.5)
pers, objs = [], []
for i, (nm, x, cfg) in enumerate((("voluntario1", 0.17, V1), ("voluntario2", 0.40, V2), ("voluntario3", 0.63, V3))):
    pers.append(hum(c, nm, x, 0.80 + 0.03 * (i == 1), "meio", [mvh(c, x + 0.09, 0.80 + 0.03 * (i == 1), INI[3], FIM[3] - INI[3], "meio")], pose="em_pe", passo=True,
                    expressao="pensativo", olhar="baixo", **cfg))
    objs.append(ob(c, f"beng{i}", "bengala", x + 0.085, 0.80 + 0.03 * (i == 1), 30, 90, acoes=[mv(c, x + 0.175, 0.80 + 0.03 * (i == 1), INI[3], FIM[3] - INI[3])]))
for i in range(5):      # fila ao fundo, menor, nos morros
    x = 0.10 + i * 0.18
    pers.insert(0, m.humano(c, f"longe{i}", x, 0.585, 0.26, acoes=[], sobre="piso", pose="em_pe", passo=True, expressao="neutro", olhar="baixo", **(V1, V2, V3, V1, V2)[i]))
pp = pipo(c, 0.88, 0.925, [dict(em=INI[3] + 0.2, faz="move", para=[c.mundo(0.80, 0.925)[0], round(c.mundo(0.80, 0.925)[1] - 285 * D.escala_motor(0.244, "frente", "pipo") / H_, 4)], dur=2.4, curva="linear")],
          olhar="dir", sobrancelha=0.3, boca="reta")
lp4 = lupa(c, 0.945, 0.885, [mv(c, 0.865, 0.885, INI[3] + 0.2, 2.4)])
cena(3, c, "floresta", "thousands of volunteers combed the hills for her. (fila de buscadores com bengala; Pipo com a lupa)", pers=pers,
     frente=objs + [pp, lp4], textos=[T(c, "t_thou", {"en": "THOUSANDS SEARCHING", "pt": "MILHARES PROCURANDO"}, 0.5, 0.17, INI[3] + 0.2)])

# T5 casa: marido e o porta-retrato
c = m.cam(1.3, 0.5, 0.5)
tn = tw(4, "Nancy")
arc = hum(c, "archie", 0.68, 0.885, "frente", [mvh(c, 0.76, 0.885, INI[4] + 1.8, 2.0, "frente")], pose="em_pe", expressao="pensativo", olhar="dir", **AR)
ret = ob(c, "retrato", "retrato_nome", 0.28, 0.79, 300, 230, sombra=False, nome="NANCY NEELE", u=0.0, alpha=1.0,
         acoes=[dict(em=round(tn - 0.5, 2), faz="muda", prop="u", para=1.0, dur=0.5)])
pp = pipo(c, 0.10, 0.92, olhar="dir", sobrancelha=0.0, boca="triste")
cena(4, c, "vila", "her husband Archie had asked for a divorce; he loved Nancy Neele. (marido de lado; porta-retrato NANCY NEELE levanta)",
     pers=[arc], frente=[ret, pp], textos=[T(c, "t_nancy", {"en": "NANCY NEELE", "pt": "NANCY NEELE"}, 0.5, 0.16, tn)], brilho=0.8)

# T6 banca: jornais voando
c = m.cam(1.3, 0.5, 0.5)
pilha = ob(c, "pilha_jornais", "pilha_jornais_1926", 0.42, 0.875, 330, 340, sombra=True, manchete={"en": "MISSING", "pt": "SUMIDA"})
voa = []
for i, (x0, y0, x1, y1, rt) in enumerate(((0.42, 0.72, 0.20, 0.50, -0.25), (0.42, 0.70, 0.52, 0.45, 0.14), (0.40, 0.72, 0.17, 0.66, 0.22))):
    voa.append(fl(c, f"voa{i}", "jornal_1926", x0, y0, 215, 310, motivo="jornal voando", manchete={"en": "MISSING", "pt": "SUMIDA"}, rot=rt,
                  acoes=[mv(c, x1, y1, INI[5] + 0.15 + i * 0.35, 0.9, "rapido")]))
jo = hum(c, "jornaleiro", 0.80, 0.885, "frente", pose="acenando", expressao="feliz", olhar="camera", **JO)
pp = pipo(c, 0.10, 0.92, olhar="dir", sobrancelha=1.1, boca="o")
cena(5, c, "vila", "her face made every front page. (jornais com o rosto voam e empilham)", pers=[jo], frente=[pilha] + voa + [pp],
     textos=[T(c, "t_front", {"en": "FRONT PAGE NEWS", "pt": "CAPA DE JORNAL"}, 0.5, 0.16, INI[5] + 0.2)])

# T7 hotel ao norte: rota, piano, jornal
c = m.cam(1.1, 0.48, 0.53); C7 = m.cam(1.2, 0.5, 0.55)
tr = tw(6, "read")
fundo = [fl(c, "rota", "rota_norte", 0.52, 0.45, 560, 540, "fundo", motivo="rota desenhada na pagina", u=0.0,
            acoes=[dict(em=round(INI[6] + 0.2, 2), faz="muda", prop="u", para=1.0, dur=2.2, curva="linear")]),
         ob(c, "balcao", "balcao_hotel", 0.80, 0.72, 300, 300, "fundo", w=300),
         ob(c, "livro_hospedes", "registro_hotel", 0.795, 0.56, 300, 352, "fundo", nome="T. NEELE"),
         ob(c, "piano", "piano_1926", 0.215, 0.76, 380, 430, "fundo")]
ag = hum(c, "agatha", 0.45, 0.885, "frente", [dict(em=round(tr - 0.2, 2), faz="muda", prop="olhar", para="baixo", dur=0.2)], pose="sentado", expressao="feliz", olhar="camera", **AG)
jn = ob(c, "jornal", "jornal_1926", 0.45, 0.845, 260, 310, manchete={"en": "MISSING", "pt": "SUMIDA"}, 
        acoes=[dict(em=round(tr - 0.2, 2), faz="entra", jeito="aparece", dur=0.25)])
notas = [fl(c, f"nota{i}", "nota_musical", x, y, 100, 104, motivo="nota musical no ar", alpha=1.0,
            acoes=[dict(em=round(tw(6, "sang") + 0.35 * i, 2), faz="entra", jeito="aparece", dur=0.2), dict(em=round(tr - 0.2, 2), faz="sai", jeito="aparece")])
         for i, (x, y) in enumerate(((0.30, 0.575), (0.61, 0.56)))]
pp = pipo(c, 0.90, 0.92, olhar="esq", sobrancelha=0.8, boca="reta")
cena(6, c, "castelo", "200 miles north, in a Harrogate spa hotel, a cheerful guest sang at the piano and read every story. (rota ate o alfinete; ela canta e depois le o jornal)",
     fundo=fundo, pers=[ag], frente=[jn, pp] + notas, sobe=True,
     textos=[T(c, "t_north", {"en": "200+ MILES NORTH", "pt": "320+ KM AO NORTE"}, 0.5, 0.17, tw(6, "two"), extra=dict(sub={"en": "320+ km", "pt": ""}), tam=60)],
     acoes=camacoes(INI[6], c, C7, FIM[6] - INI[6]))

# T8 dia 11: o banjoista
c = m.cam(1.3, 0.5, 0.5)
tr = tw(7, "recognized")
bj = hum(c, "banjo", 0.69, 0.885, "frente", [dict(em=tr, faz="muda", prop="expressao", para="surpreso", dur=0.2), dict(em=tr, faz="muda", prop="olhar", para="esq", dur=0.2)],
         pose="em_pe", expressao="pensativo", olhar="baixo", mao_e=[-150, 55], mao_d=[40, 95], **BJ)
jb = fl(c, "jornal_b", "jornal_1926", 0.555, 0.775, 190, 310, motivo="na mao do banjoista", manchete={"en": "MISSING", "pt": "SUMIDA"})
ag = hum(c, "agatha", 0.24, 0.885, "frente", pose="sentado", expressao="charmoso", olhar="baixo", mao_d=[132, 138], mao_e=[-132, 138], **AG)
jn = ob(c, "jornal", "jornal_1926", 0.24, 0.842, 260, 310, manchete={"en": "MISSING", "pt": "SUMIDA"})
bi = ob(c, "banjo_i", "banjo_1926", 0.915, 0.885, 190, 270)
cal = fl(c, "calendario", "folha_dia11", 0.85, 0.54, 190, 170, motivo="folha de calendario caindo", acoes=[mv(c, 0.85, 0.58, INI[7] + 0.4, 0.8, "suave")])
pp = pipo(c, 0.43, 0.945, olhar="dir", sobrancelha=1.2, boca="o")
cena(7, c, "castelo", "on day eleven, the hotel's banjo player recognized her. (banjoista compara o jornal com a mulher; folha DIA 11)",
     pers=[bj, ag], frente=[jn, jb, bi, cal, pp], textos=[T(c, "t_day", {"en": "DAY 11", "pt": "DIA 11"}, 0.5, 0.17, tw(7, "eleven"))])

# T9 PICO: o registro
c = m.cam(1.3, 0.5, 0.5); C9 = m.cam(1.4, 0.52, 0.52)
tt, tn, ts = tw(8, "Teresa"), tw(8, "Neele"), tw(8, "Same")
PE = D.escala_motor(0.244, "frente", "pipo")
fundo = [ob(c, "balcao", "balcao_hotel", 0.64, 0.85, 500, 300, "fundo", w=300),
         ob(c, "livro_hospedes", "registro_hotel", 0.64, 0.612, 520, 352, "fundo", nome="Mrs Teresa|Neele", destaque=False,
            acoes=[dict(em=round(tt, 2), faz="muda", prop="destaque", para=1, dur=0.1)])]
ret = ob(c, "retrato", "retrato_nome", 0.21, 0.74, 250, 230, nome="NANCY NEELE", u=0.0, sombra=False,
         acoes=[dict(em=round(ts - 0.15, 2), faz="muda", prop="u", para=1.0, dur=0.5)])
pp = pipo(c, 0.20, 0.915, [dict(em=round(tt, 2), faz="escala", para=round(PE * 1.3, 4), dur=round(tn - tt, 2), curva="suave"),
                           dict(em=round(tn + 0.05, 2), faz="estoura", som="estouro")], olhar="dir", sobrancelha=1.2, boca="o")
cena(8, c, "castelo", "the name she signed in with: Teresa Neele. Same last name as her husband's love. (PICO: registro em destaque, retrato NANCY NEELE levanta; Pipo infla e estoura)",
     fundo=fundo, pers=[], frente=[ret, pp], textos=[T(c, "t_teresa", {"en": "MRS TERESA NEELE", "pt": "SRA. TERESA NEELE"}, 0.5, 0.17, tt)],
     acoes=camacoes(INI[8], c, C9, FIM[8] - INI[8]))

# T10 medicos
c = m.cam(1.3, 0.5, 0.5)
td = tw(9, "Doctors")
ac = [dict(em=td, faz="muda", prop="expressao", para="feliz", dur=0.2)]
d1 = hum(c, "medico1", 0.64, 0.885, "frente", ac, pose="em_pe", expressao="pensativo", olhar="esq", mao_d=[40, 80], mao_e=[-40, 80], **M1)
d2 = hum(c, "medico2", 0.85, 0.885, "frente", ac, pose="em_pe", expressao="pensativo", olhar="esq", mao_d=[40, 80], mao_e=[-40, 80], **M2)
pr = [fl(c, f"pran{i}", "prancheta_1926", x, 0.80, 90, 84, motivo="na mao do medico") for i, x in enumerate((0.64, 0.85))]
ag = hum(c, "agatha", 0.23, 0.885, "frente", pose="sentado", expressao="pensativo", olhar="camera", **AG)
it = fl(c, "duvida", "interrogacao_papel", 0.23, 0.45, 170, 160, motivo="ponto de interrogacao de papel flutua", permite_sobre_rosto=False)
pp = pipo(c, 0.445, 0.945, forma="pipoca", olhar="esq", sobrancelha=0.4, boca="reta")
cena(9, c, "castelo", "her family said she'd lost her memory; doctors agreed. (dois medicos concordam; ? de papel sobre ela)",
     pers=[d1, d2, ag], frente=pr + [it, pp], textos=[T(c, "t_mem", {"en": "LOSS OF MEMORY?", "pt": "PERDA DE MEMÓRIA?"}, 0.5, 0.17, INI[9] + 0.3)])

# T11 autobiografia em branco
c = m.cam(1.3, 0.5, 0.5)
lv = ob(c, "autobiografia", "livro_branco", 0.46, 0.855, 700, 500, sombra=True)
pp = pipo(c, 0.88, 0.93, forma="pipoca", olhar="esq", sobrancelha=1.0, boca="o")
cena(10, c, "castelo", "her autobiography skips those eleven days completely. (livro abre na pagina 1926 em branco)", pers=[pp], frente=[lv],
     textos=[T(c, "t_word", {"en": "NOT A WORD", "pt": "NEM UMA PALAVRA"}, 0.5, 0.17, tw(10, "skips"))])

# T12 = quadro 0 (loop): Pipo aponta o registro e pergunta
c = m.cam(1.3, 0.5, 0.5)
f, p, fr = saguao(c, INI[11])
tq = round(TM["total"] - 1.7, 2)
def pulo(c, sx, sy, t0):
    wx, wy = c.mundo(sx, sy)
    y0 = round(wy - 200 * D.escala_motor(0.244, "frente", "pipo") / H_, 4)
    return [dict(em=round(t0, 2), faz="move", para=[wx, round(y0 - 0.012, 4)], dur=0.12), dict(em=round(t0 + 0.13, 2), faz="move", para=[wx, y0], dur=0.12)]


pp = pipo(c, 0.885, 0.93, pulo(c, 0.885, 0.93, tq) + pulo(c, 0.885, 0.93, tq + 0.45), forma="pipoca", olhar="camera", sobrancelha=0.9, boca="sorriso_torto")
lp = lupa(c, 0.80, 0.735, [mv(c, 0.805, 0.70, INI[11] + 0.6, 0.4), mv(c, 0.80, 0.715, tq, 0.15), mv(c, 0.805, 0.70, tq + 0.2, 0.15), mv(c, 0.80, 0.715, tq + 0.45, 0.15), mv(c, 0.805, 0.70, tq + 0.65, 0.15)])
cena(11, c, "castelo", "why did she go? nobody knows. (volta ao quadro 0; Pipo pipoca aponta o registro e olha para a camera; pergunta na tela)",
     fundo=f, pers=p, frente=fr + [pp, lp], textos=[T(c, "t_final", {"en": "Did you spot the name\non the register?", "pt": "Você viu o nome\nno livro de hóspedes?"}, 0.5, 0.16, tq - 0.1, tam=58)])

m.cenas[0]["cenario"] = "rua"      # gancho.py recusa 'chapado'; o fundo vem do estilo

# ------------------------------------------------------------------ monta
sfx = [["pagina", round(INI[k], 2), 0.30] for k in (0, 1, 2, 4, 5, 10)]
sfx += [["levanta", round(INI[k], 2), 0.25] for k in (3, 6)]
sfx += [["levanta", round(INI[1] + 1.4, 2), 0.22], ["papel", round(tw(4, "Nancy") - 0.5, 2), 0.3], ["papel", round(INI[5] + 0.5, 2), 0.3], ["ding", round(tw(6, "Harrogate") + 0.6, 2), 0.22],
        ["toc", round(tw(7, "eleven"), 2), 0.35], ["revela", round(tw(8, "Teresa") - 0.4, 2), 0.25], ["pop", round(tw(8, "Neele") + 0.05, 2), 0.35],
        ["papel", round(INI[9] + 0.2, 2), 0.3], ["pop", round(INI[11] + 0.1, 2), 0.2], ["toc", round(tq, 2), 0.4], ["toc", round(tq + 0.45, 2), 0.4]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="livro_popup", cauda=0.0)
erros = m.valida(aviso=True) or []
for e in erros:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
# 10/12 correção do QA-Claude: banjo na mão do banjoísta, jornal solto fora, lupa sai da Pipo e chega ao nome no livro
import json as _j, os as _o
_p=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'cenas.json');_d=_j.load(open(_p))
for _c in _d['cenas']:
    _ids={e['id'] for e in _c['elementos']}
    if 'calendario' in _ids:
        _c['elementos']=[e for e in _c['elementos'] if e['id']!='jornal_b']
        for _e in _c['elementos']:
            if _e['id']=='banjo_i': _e.update(x=0.638,y=0.634,escala=0.67)
    if 't_final' in _ids:
        for _e in _c['elementos']:
            if _e['id']=='lupa':
                _t0=_e['acoes'][0]['em']
                _e.update(x=0.745,y=0.775,acoes=[{'em':_t0,'faz':'move','para':[0.772,0.568],'dur':0.6}]+[{'em':a['em'],'faz':'move','para':[0.772,0.568+(0.012 if i%2==0 else 0)],'dur':0.15,'curva':'linear'} for i,a in enumerate(_e['acoes'][1:])])
_j.dump(_d,open(_p,'w'),ensure_ascii=False)
