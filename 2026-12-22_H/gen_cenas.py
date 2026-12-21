"""cenas.json do 2026-12-22_H (Extinto ha 66 milhoes de anos. Pescaram um vivo; arco 'Rumo ao Reveillon' 2/3), estilo isometrico_lofi, lugar unico `museu` (lofi_lugares.fundo_museu), narracao PT.
Derivado de decupagem.json T1..T13 = cenas 0..12, REANCORADO no timing.json PT real (47,5 s; a estimativa era 58). Posicoes em px de MUNDO (1080x1920); iso(gx, gy, z) = projecao 2:1 do estilo.
Pecas novas do kit: kit2d/celacanto_h.py (celacanto, aquario_vitrine, placa_fossil, carrinho_mao, desenho_lapis, trilha_farelo, mesinha_madeira), presets marjorie_1938 e smith_1939 (elenco.py),
`luz_museu`/`sem_vinheta` do lugar museu (lofi_lugares.pos_camada). Tudo que nao e' texto vai na camada "meio" para a luz ambar de 1938 pegar em tudo.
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
import celacanto_h as CH
from elenco import ELENCO

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = [dict(t) for t in DEC["trechos"]]
FIM = TM["total"]
PX, PY = 1080.0, 1920.0
MC.LUGARES["museu_lofi"] = dict(cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1000, descricao="museu isometrico lofi", superficies={"piso": 0})
m = Molde("museu_lofi", TM)
m.usa_decupagem(DEC)
m.BASE.update({k: v[0] for k, v in LL.BASE_SOMBRA.items()})
m.BASE.update({k: v[0] for k, v in CH.BASE_SOMBRA.items()})
m.BASE["telefone_preto"] = 0; m.BASE["fone_preto"] = 0; m.BASE["carro_rua"] = 96; m.BASE["termometro_rua"] = 0
tw, lin = m.tw, m.lin

# ---- marcos de tempo reais (timing PT): cada trecho comeca 0,04 s antes da fala
B = [0.0] + [round(lin(i) - 0.04, 2) for i in range(1, 13)] + [round(FIM, 2)]
T_NUNCA = round(tw(9, "nunca") + 0.05, 2)             # o estouro da Pipo em 'Só que ele NUNCA esteve extinto'
T_CURADORA = round(tw(2, "curadora") - 0.1, 2)
T_METRO = round(tw(3, "metro") - 0.1, 2)
T_SMITH = round(tw(6, "professor") - 0.05, 2)
T_FEV = round(lin(8) + 0.1, 2)
T_1952 = round(lin(11) + 1.62, 2)                     # 'em 1952' (palavra dupla no timing): 41.62 - 39.86
T_1997 = round(lin(11) + 4.22, 2)
T_FOSSIL = round(tw(10, "fóssil") - 0.1, 2)
T_ELE = round(tw(10, "Ele") - 0.1, 2)

E_H = 0.62          # humanos (decupagem 1,0 plano frente = 0,8)
E_P = 0.34          # Pipo (>= 0,28: legivel no terco de baixo)
E_PT = 0.50         # pintinho gigante
E_PED = 1.30        # pedestal_museu
E_AQ = 0.80
E_CAR = 0.85

# ---- lugares de mundo (pes / base)
P_PED = iso(0.44, 0.46)                       # ~ (528, 1299)
TOPO_PED_Y = P_PED[1] - 150 * E_PED           # tampo do pedestal
P_AQ = (335, 1470)
P_CAR = (780, 1470)
P_MARJ = (870, 1440)
P_TEL = (800, 1350)
P_MARJ_TEL = (690, 1410)
P_PT0 = (700, 1130)
P_PIPO_ATRAS = (P_AQ[0] + 228, P_AQ[1] - 4)                    # atras do aquario
P_PIPO_TOPO = (P_PED[0] + 34, TOPO_PED_Y + 4)
P_PORTA = (405, 1130)
Y_TOPO_MESA = P_TEL[1] - 112

MARJ = dict(ELENCO["marjorie_1938"])
SMITH = dict(ELENCO["smith_1939"])


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, e=1.0, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    kw.setdefault("camada", "meio")
    return m.obj(c, id, tipo, sx, sy, e * c.z, plano="frente", **kw)


def hum(c, id, perfil, pos, acoes=None, esc=1.0, **kw):
    sx, sy = at(c, *pos)
    return m.humano(c, id, sx, sy, E_H * esc * c.z, acoes=acoes or [], sobre="piso", **dict(perfil, **kw))


def pipo(c, pos, acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw.setdefault("sombra_larg", 1.2)
    kw.setdefault("acessorio", "rolhas_espuma")
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes or [], forma="pipoca", sobre="piso", camada=kw.pop("camada", "meio"), **dict(dict(olhar="esq"), **kw))


def pint(c, pos, acoes=None, **kw):
    sx, sy = at(c, *pos)
    kw = dict(dict(especie="galinha", vista="frente", expressao="neutro", olhar="esq", cor="#FFD84A", cor2="#F2BE3A"), **kw)
    return m.obj(c, "pintinho", "bicho", sx, sy, E_PT * c.z, plano="frente", acoes=acoes or [], sobre="piso", camada="meio", **kw)


QUEBRA = {"CAPITÃO HENDRIK GOOSEN, ao telefone": "CAPITÃO HENDRIK GOOSEN,\nao telefone", "CAPTAIN HENDRIK GOOSEN, on the phone": "CAPTAIN HENDRIK GOOSEN,\non the phone",
          "MARJORIE COURTENAY-LATIMER, a curadora": "MARJORIE COURTENAY-LATIMER,\na curadora", "MARJORIE COURTENAY-LATIMER, the curator": "MARJORIE COURTENAY-LATIMER,\nthe curator",
          "J.L.B. SMITH, o professor de peixes": "J.L.B. SMITH,\no professor de peixes", "J.L.B. SMITH, the fish professor": "J.L.B. SMITH,\nthe fish professor",
          "FÓSSIL MAIS RECENTE: 66 MILHÕES DE ANOS. ELE: VIVO.": "FÓSSIL MAIS RECENTE:\n66 MILHÕES DE ANOS.\nELE: VIVO.", "LATEST FOSSIL: 66 MILLION YEARS OLD. HIM: ALIVE.": "LATEST FOSSIL:\n66 MILLION YEARS OLD.\nHIM: ALIVE.",
          "1997 · INDONÉSIA · OUTRA ESPÉCIE": "1997 · INDONÉSIA\nOUTRA ESPÉCIE", "1997 · INDONESIA · ANOTHER SPECIES": "1997 · INDONESIA\nANOTHER SPECIES",
          "QUE OUTRO \"EXTINTO\" SÓ ESTÁ ESCONDIDO?": "QUE OUTRO \"EXTINTO\"\nSÓ ESTÁ ESCONDIDO?", "WHAT ELSE IS \"EXTINCT\"... JUST HIDING?": "WHAT ELSE IS \"EXTINCT\"...\nJUST HIDING?",
          "EXTINTO HÁ 66 MILHÕES DE ANOS?": "EXTINTO HÁ 66 MILHÕES\nDE ANOS?", "EXTINCT FOR 66 MILLION YEARS?": "EXTINCT FOR 66 MILLION\nYEARS?",
          "FEV. 1939: É UM CELACANTO": "FEV. 1939:\nÉ UM CELACANTO", "FEB 1939: IT'S A COELACANTH": "FEB 1939:\nIT'S A COELACANTH"}


def T(c, id, s, em, sx=0.5, sy=0.13, tam=56, sai=None, cor="#FFD23F", **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, sx, sy, round(em, 2), tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy; d["_sx"] = sx
    return d


def tela(c, i, k, em=None, sai=None, tam=None, sx=None, sy=None, cor="#FFD23F"):
    t = TR[i]["texto_tela"][k]
    tx = {l: QUEBRA.get(v, v) for l, v in t["texto"].items()}
    nl = tx["pt"].count("\n") + 1
    pos = t["posicao"]
    sx = sx if sx is not None else (0.5 if not isinstance(pos["x"], float) else pos["x"])
    sy = sy if sy is not None else pos["y"]
    tam = tam or (54 if nl == 1 else 48)
    return T(c, f"t{i + 1}_{k}", tx, em if em is not None else B[i] + 0.1, sx=sx, sy=sy, tam=tam, sai=sai, cor=cor)


pula = lambda t, alt=0.02, **k: dict(em=round(t, 2), faz="pula", altura=alt, **k)
muda = lambda t, prop, para, dur=0.3: dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)
treme = lambda t, dur=0.4, f=0.004: dict(em=round(t, 2), faz="treme", dur=dur, forca=f)
E_PIPO_FORMA = 200


def pmv(wx, wy):
    """destino (coords do motor) de um `move` da Pipo pipoca com os pes em (wx, wy) de mundo."""
    return [round(wx / PX, 4), round(wy / PY - E_PIPO_FORMA * E_P / PY, 4)]


def omv(tipo, wx, wy, e=1.0):
    return [round(wx / PX, 4), round((wy - m.BASE[tipo] * e) / PY, 4)]


def hmv(wx, wy):
    """destino (coords do motor) de um `move` de humano com os pes em (wx, wy) de mundo (origem do humano = 338 px acima dos pes, na escala)."""
    return [round(wx / PX, 4), round((wy - 338 * E_H) / PY, 4)]


def pmvo(wx, wy):
    """idem para o pintinho (bicho)."""
    return omv("bicho", wx, wy, E_PT)


def mover(t, para, dur=0.3): return dict(em=round(t, 2), faz="move", para=para, dur=dur)


DY = {i: -0.05 for i in range(13)}
DY.update({9: 0.0, 10: 0.0})
DX = {0: 0.035, 12: 0.035}


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    de["y"] = round(de["y"] + DY[i], 3); pa["y"] = round(pa["y"] + DY[i], 3)
    de["x"] = round(de["x"] + DX.get(i, 0), 3); pa["x"] = round(pa["x"] + DX.get(i, 0), 3)
    return de, pa


CAMS = {}


def cena(i, fundo, pers, frente, textos, acoes=None, luz="hoje", cam_over=None, **kw):
    de, pa = cam_over or cam_de(i)
    t0, t1 = B[i], B[i + 1]
    d = round(t1 - t0, 2)
    c = CAMS[i]
    ac = list(acoes or [])
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac += [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in textos:   # texto fixo na tela: acompanha a camera
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(e["_sx"], e["_sy"])], dur=d))
    m.cena(t0, c, f"{TR[i]['id']} {TR[i]['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=[{k: v for k, v in e.items() if k not in ('_sy', '_sx')} for e in textos],
           lugar="museu: salao com lambri, piso xadrez, tapete vermelho, quadros, porta de luz quente e placa SALA 47", acoes=ac or None, luz_museu=luz, sem_vinheta=True, **kw)


def mk(i, cam_over=None):
    de, pa = cam_over or cam_de(i)
    c = m.cam(de["zoom"], de["x"], de["y"])
    CAMS[i] = c
    return c


# ---- adereços (mesmo lugar em todas as cenas)
def pedestal(c): return O(c, "pedestal", "pedestal_museu", P_PED[0], P_PED[1], E_PED, item="nenhum", placa="FÓSSIL", placa2="")
def placa(c): return O(c, "placa", "placa_fossil", P_PED[0] + 2, TOPO_PED_Y + 38, 0.78 * E_PED, placa="")
def aquario(c, **kw): return O(c, "aquario", "aquario_vitrine", P_AQ[0], P_AQ[1], E_AQ, camada="topo", **kw)
def carrinho(c, x=None, y=None, **kw): return O(c, "carrinho", "carrinho_mao", x if x is not None else P_CAR[0], y if y is not None else P_CAR[1], E_CAR, camada="topo", **kw)
def trilha(c, **kw): return O(c, "farelo", "trilha_farelo", P_AQ[0] + 50, P_AQ[1] + 6, 1.0, de=[P_PORTA[0] - P_AQ[0] - 30, P_PORTA[1] - P_AQ[1] - 20], n=16, **kw)
def mesa_tel(c): return O(c, "mesinha", "mesinha_madeira", P_TEL[0], P_TEL[1], 1.0)
def telefone(c, fone=1.0, **kw): return O(c, "telefone", "telefone_preto", P_TEL[0] - 4, Y_TOPO_MESA + 6, 0.95, fone=fone, **kw)
def termo(c): return O(c, "termometro", "termometro_rua", 905, 1330, 0.5, u=1.0, rotulo="C", parede=False)


def marj(c, pos=None, expr="surpreso", pose="em_pe", olhar="camera", acoes=None, **kw):
    return hum(c, "marjorie", MARJ, pos or P_MARJ, acoes=acoes, pose=pose, expressao=expr, olhar=olhar, **kw)


def smith(c, pos, expr="neutro", pose="em_pe", olhar="camera", acoes=None, **kw):
    return hum(c, "smith", SMITH, pos, acoes=acoes, pose=pose, expressao=expr, olhar=olhar, **kw)


def fim_cena(i): return round(B[i + 1] - 0.1, 2)


# ================================================================ T1 quadro 0 (hoje)
i = 0; c = mk(i)
pers = [pint(c, P_PT0, olhar="esq", expressao="neutro", acoes=[mover(0.3, pmvo(P_PT0[0] - 50, P_PT0[1]), 3.5)]),
        marj(c, expr="surpreso", pose="maos_na_cabeca", olhar="esq"),
        pipo(c, P_PIPO_ATRAS, olhar="dir", sobrancelha=-0.5, boca="reta", acoes=[muda(2.0, "olhar", "esq", 0.2)])]
cena(i, [pedestal(c), placa(c), trilha(c)], pers, [carrinho(c, peixe="rede", rede=0.0), aquario(c, n=1, pisca=0)], [tela(c, i, 0, 0.0, fim_cena(i))], luz="hoje")

# ================================================================ T2 1938: a rede sobe
i = 1; c = mk(i); t0 = B[i]
pers = [pint(c, (P_PT0[0] - 40, P_PT0[1] + 14), olhar="esq", expressao="neutro"),
        marj(c, (P_MARJ[0] + 20, P_MARJ[1]), expr="surpreso", pose="em_pe", olhar="esq", acoes=[mover(t0 + 0.6, [round((P_MARJ[0] + 55) / PX, 4), round((P_MARJ[1]) / PY - 0.0, 4)], 0.5)] if False else []),
        pipo(c, P_PIPO_ATRAS, olhar="dir", sobrancelha=1.0, boca="o", acoes=[mover(t0 + 0.2, pmv(P_PIPO_ATRAS[0] - 10, P_PIPO_ATRAS[1] + 4), 0.2)])]
car = carrinho(c, peixe="rede", rede=0.0, acoes=[muda(t0 + 0.35, "rede", 1.0, 1.8), muda(t0 + 0.35, "gotas", 1.0, 0.1)])
cena(i, [pedestal(c), placa(c), trilha(c)], pers, [car, aquario(c, n=1)], [], luz="1938")

# ================================================================ T3 1938: o capitao liga
i = 2; c = mk(i); t0 = B[i]
fo = O(c, "fone", "fone_preto", P_MARJ_TEL[0] + 52, 1410 - 345, 0.7, rot=75, permite_sobre_rosto=True, acoes=[])
pers = [pint(c, (400, 1200), olhar="dir", expressao="neutro", acoes=[mover(t0 + 0.3, pmvo(440, 1215), 5.5)]),
        marj(c, P_MARJ_TEL, expr="neutro", pose="em_pe", olhar="dir"),
        pipo(c, P_PIPO_ATRAS, olhar="dir", sobrancelha=0.2, boca="reta", acoes=[mover(t0 + 3.4, pmv(*P_PIPO_TOPO), 0.8), pula(t0 + 3.4, 0.05)])]
tx = [tela(c, i, 0, t0 + 0.1, fim_cena(i)), tela(c, i, 1, t0 + 0.5, T_CURADORA - 0.1, sx=0.62, sy=0.345, tam=34), tela(c, i, 2, T_CURADORA, fim_cena(i), sx=0.62, sy=0.345, tam=34)]
cena(i, [pedestal(c), placa(c), mesa_tel(c), trilha(c)], pers, [telefone(c, fone=0.0, toca=1.0), fo, aquario(c, n=1)], tx, luz="1938")

# ================================================================ T4 1938: o peixe azul de 1,5 m
i = 3; c = mk(i, ({"zoom": 1.3, "x": 0.55, "y": 0.66}, {"zoom": 1.6, "x": 0.58, "y": 0.66})); t0 = B[i]
pers = [marj(c, P_MARJ, expr="feliz", pose="apontando", olhar="esq", aponta_para=[-0.5, 0.55]),
        pipo(c, P_PIPO_TOPO, olhar="dir", sobrancelha=0.8, boca="o", acoes=[muda(t0 + 0.4, "olhar", "esq", 0.2)])]
cena(i, [pedestal(c), placa(c)], pers, [carrinho(c, peixe="aberto", rede=0.0), aquario(c, n=1)], [tela(c, i, 0, T_METRO, fim_cena(i), sx=0.5, sy=0.52, tam=64)], luz="1938",
     cam_over=({"zoom": 1.3, "x": 0.55, "y": 0.66}, {"zoom": 1.6, "x": 0.58, "y": 0.66}))

# ================================================================ T5 1938: era verao
i = 4; c = mk(i); t0 = B[i]
fo = O(c, "fone", "fone_preto", P_MARJ_TEL[0] + 52, 1410 - 345, 0.7, rot=75, permite_sobre_rosto=True,
       acoes=[mover(t0 + 0.9, [round((P_MARJ_TEL[0] + 100) / PX, 4), round((1410 - 330 - m.BASE["fone_preto"] * 0.7) / PY, 4)], 0.3)])
pers = [pint(c, (400, 1200), olhar="dir", expressao="neutro"),
        marj(c, P_MARJ_TEL, expr="nervoso", pose="em_pe", olhar="dir", acoes=[muda(t0 + 1.6, "pose", "maos_na_cabeca", 0.3)]),
        pipo(c, P_PIPO_TOPO, olhar="dir", sobrancelha=0.2, boca="reta")]
cena(i, [pedestal(c), placa(c), mesa_tel(c), termo(c)], pers, [carrinho(c, 520, 1520, peixe="rede", rede=0.0), telefone(c, fone=0.0), fo, aquario(c, n=1)], [], luz="1938",
     acoes=[dict(em=B[i] + 0.4, faz="brilho", para=1.08, dur=1.5)])

# ================================================================ T6 1938: o taxi
i = 5; c = mk(i); t0 = B[i]
tx_ = O(c, "taxi", "carro_rua", 300, 1225, 0.7, cor="#1E1E24", camada="meio")
pers = [marj(c, (P_CAR[0] + 150, P_CAR[1] - 20), expr="neutro", pose="correndo", olhar="esq", passo=True,
             acoes=[mover(t0 + 0.4, hmv(450, 1310), 3.2)]),
        pipo(c, P_PIPO_TOPO, olhar="esq", sobrancelha=0.6, boca="reta")]
car = carrinho(c, P_CAR[0], P_CAR[1], peixe="rede", rede=0.0, acoes=[mover(t0 + 0.4, omv("carrinho_mao", 360, 1280, 0.85), 3.2)])
cena(i, [pedestal(c), placa(c), tx_, trilha(c)], pers, [car, aquario(c, n=1)], [], luz="1938")

# ================================================================ T7 1938: o desenho
i = 6; c = mk(i); t0 = B[i]
des = O(c, "desenho", "desenho_lapis", P_TEL[0] - 6, Y_TOPO_MESA - 8, 0.8, u=0.0, envelope=0.0,
        acoes=[muda(t0 + 0.2, "u", 1.0, 1.0), muda(t0 + 1.6, "envelope", 1.0, 0.5)])
pers = [marj(c, P_MARJ_TEL, expr="neutro", pose="em_pe", olhar="dir"),
        smith(c, (400, 1280), expr="surpreso", olhar="camera", passo=True, acoes=[mover(t0 + 0.2, hmv(420, 1430), 2.3)]),
        pipo(c, P_PIPO_TOPO, olhar="esq", sobrancelha=0.8, boca="reta")]
tx = [tela(c, i, 0, T_SMITH, fim_cena(i), sx=0.38, sy=0.20, tam=40)]
cena(i, [pedestal(c), placa(c), mesa_tel(c), trilha(c)], pers, [telefone(c, fone=1.0), des, aquario(c, n=1, olhar=0.0, acoes=[muda(t0 + 1.0, "olhar", 1.0, 0.6)])], tx, luz="1938")

# ================================================================ T8 1938: ele desconfiou
i = 7; c = mk(i); t0 = B[i]
des = O(c, "desenho", "desenho_lapis", 612, 1340 - 250, 0.8, u=1.0, envelope=0.0, camada="meio")
pers = [smith(c, (705, 1385), expr="surpreso", pose="apontando", olhar="esq", aponta_para=[-0.6, -0.2]),
        pipo(c, P_PIPO_TOPO, olhar="dir", sobrancelha=1.0, boca="o")]
cena(i, [pedestal(c), placa(c)], pers, [des, aquario(c, n=1)], [], luz="1938", acoes=[dict(em=round(tw(7, "dinossauros") - 0.1, 2), faz="brilho", para=1.1, dur=0.4)])

# ================================================================ T9 1938->39: era um celacanto
i = 8; c = mk(i); t0 = B[i]
pm = O(c, "peixe_montado", "celacanto", 775, 1495, 0.5, base=1, ondula=0.0, camada="topo")
pers = [smith(c, (665, 1470), expr="feliz", pose="comemorando", olhar="esq"),
        marj(c, (870, 1445), expr="feliz", pose="em_pe", olhar="esq"),
        pipo(c, P_PIPO_TOPO, olhar="esq", sobrancelha=0.3, boca="reta")]
cena(i, [pedestal(c), placa(c)], pers, [pm, aquario(c, n=1)], [tela(c, i, 0, T_FEV, fim_cena(i), sy=0.13)], luz="1938")

# ================================================================ T10 hoje: nunca esteve extinto
i = 9; c = mk(i); t0 = B[i]
pers = [pipo(c, P_PIPO_TOPO, olhar="esq", sobrancelha=1.0, boca="reta",
             acoes=[treme(T_NUNCA - 0.5, 0.5, 0.004), dict(em=round(T_NUNCA, 2), faz="estoura", som="estouro"), dict(em=round(T_NUNCA - 0.3, 2), faz="pisca", dur=0.25)])]
cena(i, [pedestal(c), placa(c), trilha(c)], pers, [aquario(c, n=1, pisca=0, acoes=[muda(t0 + 0.3, "olhar", 1.0, 0.3), muda(t0 + 0.5, "pisca", 1.0, 0.01), muda(t0 + 0.75, "pisca", 0.0, 0.01), muda(t0 + 0.9, "bolhas", 1.0, 0.1)])],
     [], luz="hoje", acoes=[dict(em=T_NUNCA, faz="treme", dur=0.4, forca=0.015), dict(em=T_NUNCA, faz="flash")])

# ================================================================ T11 hoje: fossil de 66 milhoes x vivo
i = 10; c = mk(i); t0 = B[i]
pers = [pipo(c, (P_AQ[0] + 228, P_AQ[1] - 6), olhar="esq", sobrancelha=0.9, boca="o")]
tx = [tela(c, i, 0, T_FOSSIL, fim_cena(i), sx=0.5, sy=0.14, tam=46)]
cena(i, [pedestal(c), placa(c)], pers, [aquario(c, n=1, fundo=0.0, acoes=[muda(T_ELE, "fundo", 1.0, 2.0), muda(t0, "bolhas", 1.0, 0.2)])], tx, luz="hoje")

# ================================================================ T12 hoje: e nao era o unico
i = 11; c = mk(i); t0 = B[i]
pt = pint(c, (440, 1185), olhar="esq", expressao="neutro", acoes=[mover(t0 + 0.3, pmvo(P_AQ[0] + 30, 1310), 6.5)])
pers = [pt, pipo(c, P_PIPO_ATRAS, olhar="dir", sobrancelha=0.6, boca="reta")]
tx = [tela(c, i, 0, T_1952, T_1997 - 0.1, sx=0.5, sy=0.13), tela(c, i, 1, T_1997, fim_cena(i), sx=0.5, sy=0.13)]
cena(i, [pedestal(c), placa(c), trilha(c)], pers, [aquario(c, n=3, u2=0.0, u3=0.0, acoes=[muda(T_1952, "u2", 1.0, 1.4), muda(T_1997, "u3", 1.0, 1.4)])], tx, luz="hoje")

# ================================================================ T13 volta ao quadro 0 + assinatura
i = 12; c = mk(i); t0 = B[i]; t_s = round(FIM - 1.0, 2)
P_ASS = (800, 1560)
pers = [pint(c, (P_AQ[0] + 30, 1310), olhar="esq", expressao="feliz"),
        marj(c, expr="surpreso", pose="maos_na_cabeca", olhar="esq")]
PIPO13 = [pipo(c, P_PIPO_ATRAS, camada="topo", olhar="camera", sobrancelha=1.0, boca="reta",
             acoes=[muda(t0 + 0.15, "olhar", "cima", 0.1), muda(t0 + 0.8, "aponta_para", [-1.0, 0.0], 0.25), muda(t0 + 0.8, "olhar", "esq", 0.1), muda(t_s - 0.5, "aponta_para", [0.0, 0.0], 0.1),
                    mover(t_s - 0.45, pmv(*P_ASS), 0.3), pula(t_s, 0.03), dict(em=round(t_s + 0.2, 2), faz="pisca", dur=0.3), dict(em=round(t_s + 0.3, 2), faz="estoura", som="estouro")])]
cena(i, [pedestal(c), placa(c), trilha(c)], pers, [carrinho(c, peixe="rede", rede=0.0), aquario(c, n=1)] + PIPO13, [tela(c, i, 0, t0 + 0.2, None)], luz="hoje")

# ================================================================ sons e saida
A = "assets/sfx/"
ES = A + "earshot/"
sfx = [[ES + "agua_escorrendo.wav", round(B[1] + 0.3, 2), 0.35], [A + "air-whoosh/whoosh_1passada.ogg", round(B[1] + 0.2, 2), 0.2],
       [ES + "telefone_tocando.wav", round(B[2] + 0.05, 2), 0.35],
       [A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", round(B[4] + 0.9, 2), 0.3],
       [ES + "buzina_antiga.wav", round(B[5] + 0.7, 2), 0.3], [A + "air-whoosh/whoosh_1passada.ogg", round(B[5] + 1.2, 2), 0.2],
       [ES + "plim.wav", round(tw(7, "dinossauros") - 0.3, 2), 0.3],
       [ES + "bolhas.wav", round(B[9] + 0.3, 2), 0.3], [A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", T_NUNCA + 0.02, 0.4],
       [ES + "bolhas.wav", round(B[10] + 2.0, 2), 0.25], [A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", round(FIM - 0.55, 2), 0.3]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="isometrico_lofi", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
# reancora a decupagem no timing real (a legenda por trecho do compose le inicio/fim daqui)
for k, t in enumerate(DEC["trechos"]):
    t["inicio"], t["fim"] = B[k], B[k + 1]
    for tt in t.get("texto_tela", []):
        for e in m.cenas[k]["elementos"]:
            if e.get("tipo") == "texto" and isinstance(e.get("texto"), dict) and e["texto"].get("pt", "").replace("\n", " ") == tt["texto"]["pt"]:
                tt["em"] = e["acoes"][0]["em"]
    for sf in t.get("sfx", []):
        pass
DEC["duracao_s"] = round(FIM, 2)
json.dump(DEC, open(f"{HERE}/decupagem.json", "w"), ensure_ascii=False, indent=1)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
