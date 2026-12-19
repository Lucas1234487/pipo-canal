"""cenas.json do 2026-12-20_H (May Pierstorff, 1914: despachada pelo correio), estilo infografico_vintage, lugar unico `deposito` vestido de agencia de correio.
Derivado de decupagem.json T1..T17 = cenas 0..16, REANCORADO nas linhas do timing.json PT real. Posicoes em px de MUNDO (1080x1920); at() projeta pela camera da cena.
Camera: o x/y da decupagem e' de TELA; aqui cy = y - 0.09 (o conteudo desce na tela e a faixa da legenda y~0,32 fica sobre a parede).
atalho: o motor nao tem humano DE COSTAS: pai/mae/May saem pequenos, de chapeu/gorro, olhando de lado para o balconista (nunca de frente para a camera); escaninhos = as estantes do
`deposito`; balanca do T10 so uma (a Pipo pula no balcao, nao num 2o prato). Quando melhorar: pose de costas no humano2.
Adereços novos: kit2d/correio_h.py (balanca_prato, saco_correio, carimbo_borracha, folha_selos, selo, cartaz_papel), com teste."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
import biblioteca  # noqa: F401
from moldes.C import Molde
import estilos.infografico_vintage  # noqa: F401
from estilos import infografico_lugares as LG
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
FIM = round(TM["total"], 2)
PX, PY = 1080.0, 1920.0

MC.LUGARES["agencia1914"] = dict(cenario="quarto", luz="dia", paleta="mostarda", extras={}, chao_y=1245,
                                 descricao="agencia de correio 1914 em cartaz vintage", superficies={"balcao": 1127, "piso": 0})
m = Molde("agencia1914", TM)
m.BASE.update({k: v[0] for k, v in LG.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin
LUG = "deposito: agencia de correio de 1914 (escaninhos de cartas ate o teto, lampada amarela, balcao de madeira, porta de vidro, cartazes na parede)"

# ---- cortes reancorados (linha i da fala = trecho i+1)
B = [0.0] + [round(TM["lines"][i]["start"] - 0.04, 2) for i in range(1, 17)] + [FIM]


ORIG_INI = [0.0, 4.98, 8.35, 11.36, 14.0, 18.1, 22.93, 24.9, 26.55, 29.93, 32.94, 35.22, 41.5, 47.42, 49.34, 52.35, 58.28]   # inicios ESTIMADOS da decupagem (os "em" abaixo vem deles)


def rel(i, em):
    """tempo ABSOLUTO de um 'em' da decupagem (relativo ao trecho i): offset desde o inicio do trecho, no corte real."""
    return round(max(B[i] + 0.1, B[i] + (em - ORIG_INI[i])), 2)


E_BAL = 0.8      # balconista (esc 1.0 frente)
E_PAI = 0.6      # pai e mae (esc 1.0 meio)
E_MAY = 0.48     # May (esc 0.6 frente)
E_PIPO = 0.247   # Pipo (esc 0.30)
CHAO_BAL, CHAO_PAIS, CHAO_MAY, CHAO_PIPO_F = 1340, 1330, 1500, 1520
TAMPO = 1127
BAL_X, BALC_X, BALC_W = 650, 790, 760
PIPO_X = 800


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def cam(z, x, y):
    return m.cam(z, x, round(y - 0.09, 4))


def O(c, id, tipo, wx, wy, k=1.0, lay="frente", sobre=None, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", True)
    return m.obj(c, id, tipo, sx, sy, k * c.z, plano=lay, sobre=sobre, **kw)


def W1(c, id, tipo, wx, wy, k=1.0, lay="fundo", motivo="preso na parede", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, k * c.z, plano=lay, parede=True, flutua=motivo, **kw)


def hum(c, id, wx, wy, perfil, esc, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, esc * c.z, acoes=acoes or [], sobre="piso", **dict(perfil, **kw))


def pipo(c, wx, wy, acoes=None, forma=None, olhar="esq", sobre="balcao", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra_larg", 2.3)
    return m.pipo(c, sx, sy, E_PIPO * c.z, acoes=acoes or [], forma=forma, olhar=olhar, sobre=sobre, **kw)


def T(c, id, s, em, sy=0.13, tam=60, **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, 0.5, sy, round(em, 2), tam=tam, cor="#FFD23F", **kw)
    d["_sy"] = sy
    return d


def pula(t, alt=0.03): return dict(em=round(t, 2), faz="pula", altura=alt)
def muda(t, prop, para, dur=0.3): return dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)


BAL = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#6B4A2B", calca="#3A3A3A", sapato="#2B2B2B", manga="longa", bone="#3E6B4F")
PAI = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="media", roupa="#5A5A5A", calca="#33333A", sapato="#2B2B2B", manga="longa", bone="#4A4A4A")
MAE = dict(idade="adulto", corpo="curvilineo", cabelo="coque", cabelo_cor="castanho_escuro", pele="clara", vestido="#7A2E3A", manga="longa", sapato="#2B2B2B", bone="#7A2E3A")
MAY = dict(idade="crianca", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#2B3A67", calca="#2B3A67", sapato="#2B2B2B", manga="longa", bone="#E8DCB8")


def monta_cena(i, c, pa, fundo, pers, frente, tx, **kw):
    t0 = B[i]; d = round(B[i + 1] - t0, 2)
    ac = list(kw.pop("acoes", []))
    if pa and tuple(pa) != (c.z, c.cx, c.cy):
        ac += [dict(em=t0, faz="zoom", para=pa[0], dur=d), dict(em=t0, faz="pan", para=[pa[1], pa[2]], dur=d)]
        c2 = m.cam(*pa)
        for e in tx:
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(0.5, e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None)
    m.cena(t0, c, f"{TR[i]['id']} {TR[i]['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG, acoes=ac, titulo="", numero="", carimbo="", sub="", **kw)


# ---- pecas comuns
def balcao(c):
    return O(c, "balcao", "vi_balcao", BALC_X, 1412, 1.0, lay="frente", w=BALC_W)


def balconista(c, pose="em_pe", expr="neutro", olhar="esq", x=BAL_X, acoes=None, **kw):
    return hum(c, "balconista", x, CHAO_BAL, BAL, E_BAL, pose=pose, expressao=expr, olhar=olhar, acoes=acoes, **kw)


def familia(c, pai=True, mae=False, may=True, may_x=310, may_acoes=None, mae_x=200):
    pers, fr = [], []
    if pai:
        pers.append(hum(c, "pai", 170, CHAO_PAIS, PAI, E_PAI, pose="em_pe", expressao="neutro", olhar="dir"))
    if mae:
        pers.append(hum(c, "mae", mae_x, CHAO_PAIS, MAE, E_PAI, pose="em_pe", expressao="neutro", olhar="dir"))
    if may:
        fr.append(hum(c, "may", may_x, CHAO_MAY, MAY, E_MAY, pose="em_pe", expressao="neutro", olhar="dir", acoes=may_acoes or []))
    return pers, fr


def selos_pipo(c, n, wx, wy, em=None):
    """n selos colados na Pipo (corpo ~ (wx, wy))."""
    pos = [(-34, -60), (34, -56), (-4, -30), (30, -30), (-30, -34), (6, -24)][:n]
    out = []
    for k, (dx, dy) in enumerate(pos):
        ac = [dict(em=round(em + 0.15 * k, 2), faz="entra", jeito="pop", som=None)] if em is not None else []
        out.append(W1(c, f"selo_p{k}", "selo", wx + dx, wy + dy, 0.7, lay="frente", motivo="selo colado na Pipo", cor=["#C8422F", "#2C4F7C", "#3E8E55", "#D9A82B"][k % 4], acoes=ac))
    return out


def carimbo_testa(c, wx, wy, k=1.0, em=None):
    ac = [dict(em=round(em, 2), faz="entra", jeito="pop", som=None)] if em is not None else []
    return W1(c, "carimbo_testa", "cartaz_papel", wx, wy, k, lay="frente", motivo="carimbo DEVOLVER AO REMETENTE na testa da Pipo",
              w=96, h=24, papel="#F7E9E4", carimbo="DEVOLVER AO REMETENTE", tam_carimbo=11, acoes=ac)


def saco(c, x=860, caido=0.0, em=None, **kw):
    ac = [muda(em, "caido", 1.0, 0.35)] if em is not None else []
    return O(c, "saco", "saco_correio", x, CHAO_PIPO_F, 0.9, lay="fundo", caido=caido, acoes=ac, **kw)


# ---- cartazes de parede (centro em mundo)
POSTER = (330, 640)


def cartaz(c, id, wx, wy, k=1.0, **kw):
    return W1(c, id, "cartaz_papel", wx, wy, k, lay="fundo", **kw)


GAN = [dict(em=0.0, faz="pula", altura=0.0)]  # placeholder (nao usado)

# =========================================================== T1  (QUADRO 0)
i = 0
c = cam(1.3, 0.5, 0.55); pa = None
pers, fr = familia(c)
pers = [balconista(c, "em_pe", "surpreso", "esq", acoes=[dict(em=0.0, faz="treme", dur=1.0, forca=0.006)])] + pers
fr = [balcao(c), W1(c, "folha_alto", "folha_selos", 600, 760, 0.8, lay="frente", motivo="folha de selos erguida pelo balconista"),
      O(c, "carimbo_balcao", "carimbo_borracha", 470, TAMPO, 0.35, lay="frente", sobre="balcao")] + fr
fr.append(pipo(c, PIPO_X, TAMPO, olhar="esq", sobrancelha=-0.3, boca="reta"))
tx = [T(c, "t1", {"pt": "PELO CORREIO PRA VÓ", "en": "MAILED TO GRANDMA"}, rel(i, 0.1), tam=60, som="pop2")]
monta_cena(i, c, pa, [], pers, fr, tx, brilho=1.0)

# =========================================================== T2 (CENA GRANDIOSA: congela e vira gravura, carimbo FAKE?)
i = 1
c = cam(1.3, 0.5, 0.55); pa = (1.15, 0.5, 0.5)
pers = [balconista(c, "em_pe", "surpreso", "esq")]
fr = [balcao(c)]
_, fam = familia(c, pai=False)
fr += fam
fr.append(pipo(c, PIPO_X, TAMPO, olhar="esq", sobrancelha=0.8, boca="sorriso", pose=None) if False else pipo(c, PIPO_X, TAMPO, olhar="esq", sobrancelha=0.8, boca="reta", acoes=[muda(B[i] + 1.2, "inclina", -6, 0.3), muda(B[i] + 2.0, "inclina", 6, 0.3)]))
t_fake = rel(i, 5.38)
fr.append(W1(c, "carimbo_fake", "carimbo", 540, 400, 0.8, lay="frente", motivo="carimbo FAKE? batido sobre a cena", texto="FAKE?", tam=120, inclina=-12,
             acoes=[dict(em=t_fake, faz="entra", jeito="pop", som=None)]))
ac = [dict(em=t_fake, faz="congela", dur=0.5), dict(em=t_fake, faz="treme", dur=0.5, forca=0.02), dict(em=t_fake, faz="flash"),
      dict(em=t_fake, faz="brilho", para=1.25, dur=0.4), dict(em=round(t_fake + 0.6, 2), faz="brilho", para=1.0, dur=0.8)]
tx = [T(c, "t2", {"pt": "FAKE?", "en": "FAKE?"}, t_fake, sy=0.13, tam=90, som="pop2")]
monta_cena(i, c, pa, [], pers, fr, tx, acoes=ac)

# =========================================================== T3 que agencia pesa crianca (balanca vazia)
i = 2
c = cam(1.3, 0.5, 0.55); pa = (1.3, 0.45, 0.55)
pers = [balconista(c, "em_pe", "nervoso", "camera")]
fr = [balcao(c), O(c, "balanca", "balanca_prato", 520, TAMPO, 1.0, lay="frente", sobre="balcao", u=0.0),
      pipo(c, PIPO_X, TAMPO, olhar="baixo", sobrancelha=0.6, boca="o", acoes=[muda(rel(i, 9.6), "inclina", -8, 0.3)])]
monta_cena(i, c, pa, [], pers, fr, [], acoes=[])

# =========================================================== T4 todo post inventado (cartoes em leque; Pipo cola selo na cabeca)
i = 3
c = cam(1.3, 0.5, 0.55); pa = None
pers = [balconista(c, "em_pe", "bravo", "baixo")]
cart = [O(c, f"cartao{k}", "cartaz_papel", 340 + 55 * k, TAMPO - 56 - 3 * k, 0.3, lay="frente", sobre=None, sombra=False, w=200, h=260, titulo="?", tam=90, inclina=0,
          acoes=[dict(em=round(rel(i, 11.46) + 0.12 * k, 2), faz="entra", jeito="pop", som=None)]) if False else
        W1(c, f"cartao{k}", "cartaz_papel", 500 + 55 * k, TAMPO - 52, 0.3, lay="frente", motivo="cartao impresso em leque sobre o balcao", w=200, h=260, titulo="?", tam=110, carimbo="",
           acoes=[dict(em=round(rel(i, 11.46) + 0.12 * k, 2), faz="entra", jeito="pop", som=None)]) for k in range(4)]
fr = [balcao(c)] + cart + [pipo(c, PIPO_X, TAMPO, olhar="esq", sobrancelha=0.2, boca="reta", acoes=[])]
fr += selos_pipo(c, 1, PIPO_X, TAMPO, em=rel(i, 12.2))
monta_cena(i, c, pa, [], pers, fr, [])

# =========================================================== T5 checadores: falso, em grande parte
i = 4
c = cam(1.3, 0.5, 0.55); pa = None
t_c = rel(i, 14.5)
pers = [balconista(c, "em_pe", "neutro", "baixo", acoes=[pula(t_c - 0.1, 0.01)])]
fr = [balcao(c), W1(c, "cartao_checado", "cartaz_papel", 540, TAMPO - 52, 0.4, lay="frente", motivo="cartao com o post e o carimbo", w=280, h=360, titulo="PODIA MANDAR CRIANCA", tam=30,
                    carimbo="FALSO", tam_carimbo=50, acoes=[dict(em=B[i] + 0.1, faz="entra", jeito="pop", som=None)])]
fr.append(pipo(c, PIPO_X, TAMPO, olhar="baixo", sobrancelha=0.8, boca="sorriso"))
fr += selos_pipo(c, 5, PIPO_X, TAMPO)
fund = [saco(c)]
tx = [T(c, "t5", {"pt": "FALSO, EM GRANDE PARTE", "en": "MOSTLY FALSE"}, t_c, sy=0.42, tam=56, som="pop2")]
monta_cena(i, c, pa, fund, pers, fr, tx)

# =========================================================== T6 historiadora (recorte); Pipo anda ate o saco
i = 5
c = cam(1.3, 0.5, 0.55); pa = None
pers = [balconista(c, "em_pe", "nervoso", "baixo")]
fr = [balcao(c), W1(c, "recorte", "cartaz_papel", 580, TAMPO - 140, 0.5, lay="frente", motivo="recorte de jornal com historiadora desenhada", w=260, h=320, titulo="HISTORIADORA", tam=26,
                    sub="", carimbo="", acoes=[dict(em=B[i] + 0.1, faz="entra", jeito="pop", som=None)])]
fr.append(pipo(c, 700, CHAO_PIPO_F, sobre="piso", olhar="dir", sobrancelha=0.5, boca="sorriso",
               acoes=[dict(em=rel(i, 18.4), faz="move", para=[round((840 - 0) / PX, 4), round((CHAO_PIPO_F - 285 * E_PIPO) / PY - 0.0, 4)], dur=3.0, curva="suave")]) if False else
          pipo(c, 760, CHAO_PIPO_F, sobre="piso", olhar="dir", sobrancelha=0.5, boca="sorriso", acoes=[pula(rel(i, 19.0), 0.01), pula(rel(i, 20.4), 0.01), pula(rel(i, 21.8), 0.01)]))
fr += selos_pipo(c, 5, 760, CHAO_PIPO_F)
fund = [saco(c)]
monta_cena(i, c, pa, fund, pers, fr, [])

# =========================================================== T7 lenda de internet (Pipo com um pe no saco)
i = 6
c = cam(1.3, 0.5, 0.55); pa = None
t_l = rel(i, 23.13)
pers = [balconista(c, "em_pe", "feliz", "baixo")]
fr = [balcao(c)]
fund = [saco(c), cartaz(c, "cartaz_lenda", 330, 640, 0.9, w=330, h=200, titulo="LEGEND", tam=70, carimbo="", acoes=[dict(em=t_l - 0.1, faz="entra", jeito="pop", som=None)])]
fr.append(pipo(c, 810, CHAO_PIPO_F, sobre="piso", olhar="dir", sobrancelha=1.0, boca="sorriso", acoes=[pula(t_l + 0.5, 0.02)]))
fr += selos_pipo(c, 5, 810, CHAO_PIPO_F)
tx = [T(c, "t7", {"pt": "LENDA", "en": "LEGEND"}, t_l, tam=64, som="pop2")]
monta_cena(i, c, pa, fund, pers, fr, tx)

# =========================================================== T8 (CENA GRANDIOSA / VIRADA): o carimbo gigante, Pipo estoura, chuva de selos
i = 7
c = cam(1.3, 0.6, 0.6); pa = (1.3, 0.64, 0.6)
t_c = rel(i, 25.1); t_e = rel(i, 25.35)
pers = [balconista(c, "em_pe", "bravo", "dir", acoes=[muda(t_c - 0.2, "pose", "em_pe", 0.1)])]
fr = [balcao(c)]
fund = [saco(c, caido=0.0, em=t_c)]
fr.append(O(c, "carimbo_gigante", "carimbo_borracha", 860, 1000, 1.0, lay="frente", sobre=None, sombra=False,
            acoes=[dict(em=B[i] + 0.0, faz="move", para=[round(860 / PX, 4), round((1000 - 190) / PY, 4)], dur=0.0), dict(em=round(t_c - 0.7, 2), faz="move", para=[round(860 / PX, 4), round(1010 / PY, 4)], dur=0.7, curva="suave"),
                   dict(em=round(t_e + 0.1, 2), faz="sai", jeito="pop")]) if False else
          W1(c, "carimbo_gigante", "carimbo_borracha", 860, 760, 1.0, lay="frente", motivo="carimbo de mao gigante descendo sobre a Pipo",
             acoes=[dict(em=round(t_c - 0.8, 2), faz="move", para=[round(860 / PX, 4), round(1250 / PY, 4)], dur=0.8, curva="suave"), dict(em=round(t_e + 0.15, 2), faz="sai", jeito="pop")]))
fr.append(pipo(c, 840, CHAO_PIPO_F, sobre="piso", olhar="camera", sobrancelha=1.2, boca="o",
               acoes=[dict(em=round(t_c, 2), faz="treme", dur=0.5, forca=0.012), dict(em=t_e, faz="estoura", som="estouro")]))
fr += selos_pipo(c, 5, 840, CHAO_PIPO_F)
# chuva de selos (confete) depois do estouro
for k in range(10):
    x0 = 700 + 45 * k; dx = (-1) ** k * (60 + 10 * k)
    fr.append(W1(c, f"conf{k}", "selo", 840, 1300, 0.9, lay="frente", motivo="selo-confete do estouro", cor=["#C8422F", "#2C4F7C", "#3E8E55", "#D9A82B"][k % 4], inclina=20 * k,
                 acoes=[dict(em=t_e, faz="entra", jeito="pop", som=None), dict(em=round(t_e + 0.02, 2), faz="move", para=[round(min(max(x0 + dx, 200), 1000) / PX, 4), round((900 + 40 * (k % 4)) / PY, 4)], dur=0.5, curva="suave"),
                        dict(em=round(t_e + 0.55, 2), faz="move", para=[round(min(max(x0 + dx * 1.2, 150), 1050) / PX, 4), round((1400 + 30 * (k % 3)) / PY, 4)], dur=1.0, curva="suave"),
                        dict(em=round(t_e + 1.4, 2), faz="sai", jeito="pop")]))
fr.append(carimbo_testa(c, 840, CHAO_PIPO_F - 135, em=round(t_e + 0.2, 2)))
tx = [T(c, "t8", {"pt": "DEVOLVER AO REMETENTE", "en": "RETURN TO SENDER"}, t_c + 0.05, sy=0.53, tam=52, som="pop2")]
ac = [dict(em=t_c, faz="soco", forca=0.05), dict(em=t_e, faz="flash"), dict(em=t_e, faz="brilho", para=1.3, dur=0.3), dict(em=round(t_e + 0.5, 2), faz="brilho", para=1.0, dur=1.0)]
monta_cena(i, c, pa, fund, pers, fr, tx, acoes=ac)

# =========================================================== T9 Fevereiro de 1914, May entra de maos dadas com a mae
i = 8
c = cam(1.15, 0.35, 0.55); pa = (1.3, 0.5, 0.55)
pers, fr = familia(c, pai=False, mae=True, may=True, mae_x=250, may_x=190,
                   may_acoes=[dict(em=B[i] + 0.2, faz="move", para=[round(355 / PX, 4), round((CHAO_MAY - 338 * E_MAY) / PY, 4)], dur=2.5, curva="suave")])
pers = [balconista(c, "em_pe", "neutro", "esq")] + pers
fr = [balcao(c)] + fr
fund = [saco(c, x=860, caido=1.0)]
fr.append(pipo(c, 800, CHAO_PIPO_F, sobre="piso", forma="pipoca", olhar="esq", sobrancelha=0.8, boca="o", acoes=[muda(rel(i, 28.5), "inclina", -8, 0.3)]))
fr.append(carimbo_testa(c, 800, CHAO_PIPO_F - 135))
tx = [T(c, "t9", {"pt": "19 FEV 1914 · IDAHO, EUA", "en": "FEB 19, 1914 · IDAHO"}, rel(i, 26.75), tam=48, som="pop2")]
monta_cena(i, c, pa, fund, pers, fr, tx)

# =========================================================== T10 limite 23 kg (caixote de macas na balanca)
i = 9
c = cam(1.3, 0.5, 0.55); pa = None
t_k = rel(i, 30.23)
pers = [balconista(c, "em_pe", "neutro", "esq")]
fr = [balcao(c), O(c, "balanca", "balanca_prato", 520, TAMPO, 1.0, lay="frente", sobre="balcao", caixote=True, u=0.0, acoes=[muda(t_k, "u", 0.55, 0.8)]),
      pipo(c, PIPO_X, TAMPO, forma="pipoca", olhar="esq", sobrancelha=0.6, boca="sorriso", acoes=[pula(t_k + 0.8, 0.03)]), carimbo_testa(c, PIPO_X, TAMPO - 135)]
tx = [T(c, "t10", {"pt": "LIMITE: 23 KG", "en": "LIMIT: 50 LB"}, t_k, tam=60, som="pop2")]
monta_cena(i, c, pa, [], pers, fr, tx)

# =========================================================== T11 nenhuma regra falava de crianca (livro de regras)
i = 10
c = cam(1.3, 0.5, 0.55); pa = None
pers = [balconista(c, "em_pe", "nervoso", "baixo")]
fr = [balcao(c), O(c, "livro", "livro", 540, TAMPO, 0.4, lay="frente", sobre="balcao"),
      pipo(c, PIPO_X, TAMPO, forma="pipoca", olhar="esq", sobrancelha=0.8, boca="o", acoes=[muda(rel(i, 33.2), "inclina", -8, 0.3)]), carimbo_testa(c, PIPO_X, TAMPO - 135)]
monta_cena(i, c, pa, [], pers, fr, [])

# =========================================================== T12 53 centavos em selos no casaco; mais barato que o trem
i = 11
c = cam(1.8, 0.4, 0.67); pa = None; CM = 1380
t_s = rel(i, 35.52)
fr = [hum(c, "may", 430, CM, MAY, E_MAY, pose="em_pe", expressao="neutro", olhar="dir")]
for k in range(8):
    fr.append(W1(c, f"selo_c{k}", "selo", 400 + 18 * (k % 4), CM - 105 + 20 * (k // 4), 0.35, lay="frente", motivo="selo colado no casaco da May", cor=["#C8422F", "#2C4F7C", "#3E8E55", "#D9A82B"][k % 4],
                 acoes=[dict(em=round(t_s + 0.12 * k, 2), faz="entra", jeito="pop", som=None)]))
fr.append(W1(c, "bilhete_trem", "cartaz_papel", 640, 1150, 0.4, lay="frente", motivo="bilhete de trem que esmaece", w=220, h=120, titulo="TREM $$$", tam=40,
             acoes=[dict(em=rel(i, 39.0), faz="sai", jeito="pop")]))
fr.append(pipo(c, 600, CM - 20, sobre="piso", forma="pipoca", olhar="esq", sobrancelha=1.0, boca="o", acoes=[pula(t_s + 0.6, 0.03)]))
fr.append(carimbo_testa(c, 600, CM - 20 - 120))
tx = [T(c, "t12", {"pt": "53 CENTAVOS EM SELOS", "en": "53 CENTS IN STAMPS"}, t_s, sy=0.40, tam=46, som="pop2")]
monta_cena(i, c, pa, [], [], fr, tx)

# =========================================================== T13 (CENA GRANDIOSA) cartaz do vagao ganha vida: 117 km
i = 12
c = cam(1.3, 0.5, 0.55); pa = (1.3, 0.5, 0.5)
t_v = rel(i, 41.8)
pers = [balconista(c, "em_pe", "feliz", "esq", x=660)]
fund = [cartaz(c, "cartaz_vagao", 400, 720, 1.0, w=420, h=500, titulo="CORREIO FERROVIARIO", tam=34, modo="vagao", sub="73 MILHAS", u=0.0,
               acoes=[muda(B[i] + 0.4, "u", 1.0, 5.0)])]
fr = [balcao(c), pipo(c, PIPO_X, TAMPO, forma="pipoca", olhar="dir", sobrancelha=0.8, boca="sorriso",
                      acoes=[muda(B[i] + 0.5, "inclina", -8, 0.4), muda(B[i] + 1.2, "inclina", 8, 0.4), muda(B[i] + 1.9, "inclina", -8, 0.4), muda(B[i] + 2.6, "inclina", 8, 0.4)]),
      carimbo_testa(c, PIPO_X, TAMPO - 135)]
tx = [T(c, "t13", {"pt": "117 KM", "en": "73 MILES"}, t_v, tam=76, som="pop2")]
ac = [dict(em=B[i], faz="brilho", para=1.15, dur=0.6), dict(em=round(B[i] + 0.6, 2), faz="treme", dur=1.5, forca=0.004)]
monta_cena(i, c, pa, fund, pers, fr, tx, acoes=ac)

# =========================================================== T14 "Ai o correio proibiu, ne?" (aviso em branco no quadro)
i = 13
c = cam(1.3, 0.5, 0.55); pa = None
pers = [balconista(c, "em_pe", "bravo", "camera", x=BAL_X)]
fund = [cartaz(c, "quadro_avisos", 330, 700, 0.9, w=330, h=420, titulo="AVISOS", tam=40, modo="quadro")]
fr = [balcao(c), pipo(c, PIPO_X, TAMPO, forma="pipoca", olhar="esq", sobrancelha=0.8, boca="sorriso", acoes=[muda(rel(i, 48.0), "inclina", -8, 0.3), muda(rel(i, 48.6), "inclina", 8, 0.3)]),
      carimbo_testa(c, PIPO_X, TAMPO - 135)]
monta_cena(i, c, pa, fund, pers, fr, [])

# =========================================================== T15 o chefe proibiu mandar gente (carimbo NO HUMANS IN THE MAIL)
i = 14
c = cam(1.3, 0.5, 0.55); pa = None
t_p = rel(i, 49.64)
pers = [balconista(c, "em_pe", "neutro", "esq")]
fund = [cartaz(c, "quadro_avisos", 330, 700, 0.9, w=330, h=420, titulo="AVISOS", tam=40, modo="quadro", carimbo="PROIBIDO GENTE NO CORREIO", tam_carimbo=24,
                acoes=[])]
fr = [balcao(c), pipo(c, PIPO_X, TAMPO, forma="pipoca", olhar="esq", sobrancelha=-0.2, boca="o", acoes=[muda(t_p + 0.5, "inclina", 8, 0.3)]), carimbo_testa(c, PIPO_X, TAMPO - 135)]
tx = [T(c, "t15", {"pt": "PROIBIDO MANDAR GENTE", "en": "NO HUMANS IN THE MAIL"}, t_p, tam=52, som="pop2")]
monta_cena(i, c, pa, fund, pers, fr, tx)

# =========================================================== T16 outra menina, Florida -> Virginia, 15 centavos
i = 15
c = cam(1.3, 0.45, 0.55); pa = None
t_m = rel(i, 52.75)
pers = [balconista(c, "em_pe", "surpreso", "esq", x=660)]
fund = [cartaz(c, "mapa_costa", 400, 700, 1.0, w=420, h=500, titulo="COSTA LESTE", tam=34, modo="mapa", u=0.0, acoes=[muda(t_m, "u", 1.0, 3.0)])]
fr = [balcao(c), pipo(c, PIPO_X, TAMPO, forma="pipoca", olhar="esq", sobrancelha=1.2, boca="o", acoes=[dict(em=t_m, faz="treme", dur=1.5, forca=0.01)]), carimbo_testa(c, PIPO_X, TAMPO - 135)]
tx = [T(c, "t16", {"pt": "FLÓRIDA → VIRGÍNIA · 15 CENTAVOS", "en": "FLORIDA → VIRGINIA · 15 CENTS"}, t_m, tam=44, som="pop2")]
monta_cena(i, c, pa, fund, pers, fr, tx)

# =========================================================== T17 = QUADRO 0 (loop) + assinatura: Pipo toca o carimbo, aponta o casaco, estoura
i = 16
c = cam(1.3, 0.5, 0.55); pa = None
t_ask = rel(i, 60.67)
pers, fr = familia(c)
pers = [balconista(c, "em_pe", "surpreso", "esq")] + pers
fr = [balcao(c), W1(c, "folha_alto", "folha_selos", 600, 760, 0.8, lay="frente", motivo="folha de selos erguida pelo balconista"),
      O(c, "carimbo_balcao", "carimbo_borracha", 470, TAMPO, 0.35, lay="frente", sobre="balcao")] + fr
fr.append(pipo(c, 800, CHAO_PIPO_F, sobre="piso", forma="pipoca", olhar="camera", sobrancelha=1.0, boca="sorriso", aponta_para=[-0.9, -0.3],
               acoes=[muda(rel(i, 59.2), "sobrancelha", 1.2, 0.2), muda(rel(i, 59.6), "inclina", -8, 0.3),
                      dict(em=round(FIM - 1.0, 2), faz="pula", altura=0.03, som=None), dict(em=round(FIM - 0.8, 2), faz="pisca", dur=0.3), dict(em=round(FIM - 0.7, 2), faz="estoura", som="estouro")]))
fr.append(carimbo_testa(c, 800, CHAO_PIPO_F - 135))
tx = [T(c, "t17", {"pt": "Viu os selos no 1º quadro?", "en": "Spot the stamps in frame one?"}, t_ask, tam=52, som="pop2")]
monta_cena(i, c, pa, [], pers, fr, tx)

# =========================================================== monta
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_01.ogg", 0.3),
         papel=(A + "escritorio-cc0/folha.wav", 0.3), pagina=(A + "escritorio-cc0/folha.wav", 0.3), risco_caneta=(A + "escritorio-cc0/riscar.wav", 0.3),
         desenrola=(A + "escritorio-cc0/folha.wav", 0.3), selo=(A + "3-pop-sounds/pop3.ogg", 0.25), passinhos=(A + "escritorio-cc0/tum.wav", 0.15),
         rangido_balanca=(A + "escritorio-cc0/tum.wav", 0.25), martelinho=(A + "escritorio-cc0/tum.wav", 0.25),
         sino_porta=(A + "earshot/sino_porta.wav", 0.25), trem_apito_longe=(A + "earshot/trem_apito.wav", 0.12), trem=(A + "earshot/trem.wav", 0.15))
sfx = []
for k, t in enumerate(TR):
    for s in t["sfx"]:
        if s["som"] in S:
            sfx.append([S[s["som"]][0], round(min(rel(k, s["em"]) if s["em"] > ORIG_INI[k] + 0.05 else B[k] + 0.05, FIM - 0.3), 2), S[s["som"]][1]])
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="infografico_vintage", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
