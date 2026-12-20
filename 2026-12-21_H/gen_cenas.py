"""cenas.json do 2026-12-21_H (Spot the clue ep. 2, parte 1: a bola de vidro da vovó), estilo pipopop (motor misto), lugares da biblioteca fixa: sala_natal (principal), rua, cozinha, quarto.
Derivado de decupagem.json T1..T12 = cenas 0..11, REANCORADO no timing.json PT real: cada trecho começa 0,15 s antes da fala (T1 em 0) e vai até o começo do próximo;
os 3 álibis (T6, T7, T8) têm a MESMA duração (5,96 s: as pausas das falas A e B foram alongadas no roteiro) e a MESMA câmera.
Posições em px de MUNDO (1080x1920) com o helper at(); y = apoio (pés/base).
atalhos (anotados também no bilhete.md): (1) 'de joelhos' = o motor não tem pose ajoelhada: vovó em pé de mãos na cabeça; (2) pan do T9 limitado pelo mundo (a câmera não sai do mundo, sem borda vazia):
zoom 1,5 e cx 0,34 -> 0,66, objetos reposicionados para caber; (3) saco de gelo na mão da Bruna: ao lado do corpo (sem pose de segurar); (4) asa do pintinho = objeto asa_leque (cúpula de penas); (5) cenários rua/cozinha/quarto sem
'padaria' nem pia: são os da biblioteca; (6) tique de relógio, 'hmm', gole: sons da biblioteca de pops (sem sample próprio).
Quando melhorar: pose ajoelhada, padaria na rua, pintinho com asa que abre."""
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
    tr = TR[i]; t0 = B[i]; d = round(B[i + 1] - t0, 2)
    ac = list(kw.pop("acoes", []))
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        cv = dict(curva=curva) if curva else {}
        ac += [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d, **cv), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d, **cv)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            if "_sx" in e:
                e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(e["_sx"], e["_sy"])], dur=d, **cv))
    for e in tx:
        e.pop("_sy", None); e.pop("_sx", None)
    kw.setdefault("deriva", 0.0)
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, acoes=ac or None, **kw)


# ---------------------------------------------------------------- pecas da sala (posicoes de MUNDO, iguais em todas as cenas da sala)
X_VOVO, Y_VOVO = 300, 1640           # vovo ao pe da arvore
X_PRES, Y_PRES = 170, 1500           # presente da Katia
X_CACOS, Y_CACOS = 285, 1520
X_PANO, Y_PANO = 520, 1600           # cadeira com o pano de prato (ao lado da arvore, na frente da mesa)
X_SACO, Y_SACO = 950, 1112           # saco de gelo, ponta direita da mesa (tampo em y 1110)
X_REL, Y_REL = 395, 620              # relogio de parede (entre a arvore e a janela)
NX = (590, 725, 860)                 # netos A, B, C atras da mesa
S_OBJ = 0.85


def netos(c, ac=None, bruna=None, davi=None, katia=None):
    ac = ac or {}
    return [hum(c, "bruna", BRUNA, NX[0], pose="em_pe", expressao="neutro", olhar="esq", acoes=ac.get("A"), **(bruna or {})),
            hum(c, "davi", DAVI, NX[1], pose="em_pe", expressao="neutro", olhar="esq", acoes=ac.get("B"), **(davi or {})),
            hum(c, "katia", KATIA, NX[2], pose="em_pe", expressao="neutro", olhar="esq", acoes=ac.get("C"), **(katia or {}))]


def vovo(c, wx=X_VOVO, wy=Y_VOVO, **kw):
    return hum(c, "vovo", VOVO, wx, wy, e=E_V, **kw)


def abc(c, i, y=0.385, em=None):
    em = B[i] + 0.1 if em is None else em
    out = []
    for q, wx in zip("ABC", NX):
        sx, _ = at(c, wx, 0)
        out.append(T(c, f"tag_{q}", q, em, sy=y, tam=60, sx=sx, cor=COR[q], som=None))
    return out


def mesa_ceia(c, coberto=False):
    out = [O(c, "panetone", "panetone", 600, 1114, 0.95, plano="frente", sobre="mesa", sombra=False)]
    if coberto:
        out.append(O(c, "peru", "peru_assado", 745, 1114, 1.05, plano="frente", sobre="mesa", sombra=False))
        out.append(O(c, "pano_cobre", "pano_cobre", 745, 1114, 1.0, plano="frente", sobre="mesa", sombra=False))
    else:
        out.append(O(c, "peru", "peru_assado", 745, 1114, 1.05, plano="frente", sobre="mesa", sombra=False))
    return out


def ventilador(c):
    return O(c, "ventilador", "ventilador_mesa", 462, 1452, 0.62, plano="fundo")


def sala_quadro0(i, fala_ac=None):
    """quadro 0 (T1 e T12): vovó diante dos cacos, ventilador, 3 netos, Pipo e pintinho."""
    c, pa, de = cam_de(i)
    return c, pa, de


# ================================================================ T1 quadro 0
i = 0
c, pa, de = cam_de(i)
pers = [vovo(c, 285, 1660, pose="maos_na_cabeca", expressao="surpreso", olhar="baixo")] + netos(c) + [
    pintinho(c, 700, 1790, olhar="dir", acoes=[muda(B[i] + 1.6, "olhar", "esq", 0.4)]),
    pipo(c, 930, 1830, olhar="esq", sobrancelha=0.8, boca="reta")]
fr = [O(c, "cacos", "cacos", X_CACOS, 1555, 1.0, plano="fundo"), ventilador(c), *mesa_ceia(c)]
tx = [T(c, "t1_0", {"pt": "QUEM QUEBROU A BOLA DA VOVÓ?", "en": "WHO BROKE GRANDMA'S ORNAMENT?"}, B[i] + 0.1, sy=0.12, tam=54)] + abc(c, i)
cena(i, c, pa, de, [], pers, fr, tx)

# ================================================================ T2 20h: a bola inteira, presente e pano ja la (o saco NAO)
i = 1
c, pa, de = cam_de(i, [dict(zoom=1.3, x=0.42, y=0.6)])
pers = [vovo(c, 345, 1640, pose="em_pe", expressao="feliz", olhar="cima"),
        pintinho(c, 700, 1790, olhar="esq"),
        pipo(c, 700, 1830, olhar="esq", sobrancelha=0.4, boca="reta")]
fr = [*mesa_ceia(c), F(c, "bola", "bola_vidro", 170, 1190, 0.55, plano="fundo", motivo="bola pendurada no galho"),
      F(c, "relogio", "relogio_hora", X_REL, Y_REL, 0.8, plano="fundo", motivo="relogio de parede", h=8, m=0),
      O(c, "presente_katia", "presente_etiqueta", X_PRES, Y_PRES, S_OBJ, plano="frente", etiqueta="DA KÁTIA"),
      O(c, "pano_davi", "cadeira_pano", X_PANO, Y_PANO, S_OBJ, plano="frente")]
tx = [T(c, "t2_0", {"pt": "VÉSPERA DE NATAL · 20H", "en": "CHRISTMAS EVE · 8 PM"}, B[i] + 0.1, sy=0.13, tam=54)]
cena(i, c, pa, de, [], pers, fr, tx)

# ================================================================ T3 21h: so cacos
i = 2
c, pa, de = cam_de(i, [dict(zoom=1.5, x=0.3, y=0.7)])
pers = [vovo(c, 440, 1700, pose="maos_na_cabeca", expressao="surpreso", olhar="baixo"),
        pipo(c, 120, 1760, olhar="dir", sobrancelha=0.6, boca="o", acoes=[muda(B[i] + 0.7, "palpebra", 0.42, 0.2)])]
fr = [O(c, "cacos", "cacos", X_CACOS, 1555, 1.0, plano="fundo"), *mesa_ceia(c)]
cena(i, c, pa, de, [], pers, fr, [])

# ================================================================ T4 a vovo cobre o peru
i = 3
c, pa, de = cam_de(i, [dict(zoom=1.3, x=0.6, y=0.6)])
pers = [vovo(c, 400, 1640, pose="bracos_cruzados", expressao="bravo", olhar="dir"),
        pintinho(c, 700, 1800, olhar="dir"),
        pipo(c, 960, 1830, olhar="esq", sobrancelha=0.5, boca="reta")]
fr = [*mesa_ceia(c, True)]
cena(i, c, pa, de, [], pers, fr, [])

# ================================================================ T5 os 3 netos com A/B/C, Pipo passa a lupa
i = 4
c, pa, de = cam_de(i)
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="neutro", olhar="dir")] + netos(c) + [
    pintinho(c, 560, 1800, olhar="dir"),
    pipo(c, 800, 1830, olhar="esq", sobrancelha=0.4, boca="reta")]
fr = [*mesa_ceia(c, True)]
cena(i, c, pa, de, [], pers, fr, abc(c, i, em=B[i] + 0.1))

# ================================================================ T6, T7, T8: os 3 alibis (MESMA camera, MESMA duracao, MESMO gesto da Pipo)
ALIBI_CAM = [dict(zoom=1.3, x=0.5, y=0.55)]


def alibi(i, q, perfil, nome, fundo_objs, frente_objs, texto, lugar_cenario, luz="noite", pers_extra=None, sy=0.80, **hkw):
    c, pa, de = cam_de(i, ALIBI_CAM)
    t0 = B[i]
    hs = m.humano(c, nome, 0.45, sy, E_H * c.z, sobre="piso", **dict(perfil, **hkw))
    pi = m.pipo(c, 0.88, 0.96, E_P, sobre="piso", **dict(LUPA, olhar="esq", sobrancelha=0.8, boca="reta", sombra_larg=2.0, acoes=[
        entra(t0 + 0.3, "pop", None), muda(t0 + 0.9, "palpebra", 0.42, 0.2), pula(t0 + 1.1, 0.02)]))
    pt = m.obj(c, "pintinho", "bicho", 0.72, 0.80, E_PT, plano="frente", sobre="piso", especie="galinha", vista="frente", expressao="neutro", olhar="esq",
               cor="#FFD84A", cor2="#FFE88A", acoes=[entra(t0 + 0.4, "pop", None)])
    fr = list(frente_objs(c))
    tx = [m.texto(c, f"t{i + 1}_0", texto["pt"], 0.5, 0.17, round(t0 + 0.15, 2), tam=48, cor=COR[q], som=None)]
    tx[0]["_sy"] = 0.17; tx[0]["_sx"] = 0.5
    cena(i, c, pa, de, fundo_objs(c), [hs, pt, pi], fr, tx, cenario=lugar_cenario, luz=luz, lugar=f"{lugar_cenario} a noite (alibi {q})")


def so(c):
    return []


# T6: Bruna na rua, saco de gelo CHEIO (sem cupom) ao lado do corpo
alibi(5, "A", BRUNA, "bruna", so, lambda c: [m.obj(c, "saco_gelo_cheio", "saco_gelo", 0.60, 0.80, 0.9, plano="frente", sobre="piso")],
      {"pt": "A · BRUNA, foi à padaria"}, "rua", expressao="neutro", olhar="camera", pose="em_pe")
# T7: Davi na cozinha, ensaboando, pano no ombro
alibi(6, "B", DAVI, "davi", so, lambda c: [m.obj(c, "pano_ombro", "pano_ombro", 0.53, 0.50, 0.9, plano="frente", parede=True, flutua="no ombro do Davi", sombra=False)],
      {"pt": "B · DAVI, na louça"}, "cozinha", sy=0.70, expressao="neutro", olhar="baixo", pose="em_pe")
# T8: Katia no quarto, embrulhando
alibi(7, "C", KATIA, "katia", so, lambda c: [m.obj(c, "embrulho", "embrulho", 0.62, 0.80, 0.9, plano="frente", sobre="piso")],
      {"pt": "C · KÁTIA, nos presentes"}, "quarto", expressao="neutro", olhar="baixo", pose="em_pe")

# ================================================================ T9 21h05: PAN constante pelos 3 objetos (mesmo tamanho; sem zoom, brilho ou som)
i = 8
c, pa, de = cam_de(i, [dict(zoom=1.4, x=0.36, y=0.55), dict(zoom=1.4, x=0.64, y=0.55)])
pers = [pipo(c, 600, 1700, olhar="esq", sobrancelha=0.4, boca="reta")] + netos(c)
fr = [F(c, "relogio", "relogio_hora", X_REL, Y_REL, 0.8, plano="fundo", motivo="relogio de parede", h=9, m=5),
      O(c, "cacos", "cacos", X_CACOS, 1555, 1.0, plano="fundo"),
      O(c, "presente_katia", "presente_etiqueta", X_PRES, Y_PRES, S_OBJ, plano="frente", etiqueta="DA KÁTIA"),
      O(c, "pano_davi", "cadeira_pano", X_PANO, Y_PANO, S_OBJ, plano="frente"),
      *mesa_ceia(c, True),
      O(c, "saco_gelo", "saco_gelo", X_SACO, Y_SACO, S_OBJ, plano="frente", sobre="mesa", cupom="20:14", tam_cupom=35)]
tx = [T(c, "t9_0", {"pt": "21H05", "en": "9:05 PM"}, B[i] + 0.1, sy=0.13, tam=54, som=None)]
cena(i, c, pa, de, [], pers, fr, tx, curva="linear")

# ================================================================ T10 geral: a vovo de pe, o pintinho olha a Pipo
i = 9
c, pa, de = cam_de(i)
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="neutro", olhar="dir")] + netos(c) + [
    pintinho(c, 700, 1790, olhar="esq", acoes=[muda(B[i] + 1.0, "olhar", "esq", 0.3)]),
    pipo(c, 930, 1830, olhar="esq", sobrancelha=0.9, boca="o",
         acoes=[dict(em=round(B[i] + 1.6, 2), faz="move", para=[round(c.mundo(*at(c, 1010, 1830))[0], 4), round(c.mundo(*at(c, 1010, 1830))[1], 4)], dur=0.6)])]
cena(i, c, pa, de, [], pers, [*mesa_ceia(c, True)], [])

# ================================================================ T11 'Entao: Bruna, Davi ou Katia?' (a asa cobre a Pipo)
i = 10
c, pa, de = cam_de(i)
asa = O(c, "asa", "asa_leque", 925, 1850, 1.0, plano="frente", u=0.0, acoes=[muda(B[i] + 0.9, "u", 1.0, 0.45)])
pers = [vovo(c, 285, 1660, pose="bracos_cruzados", expressao="neutro", olhar="dir")] + netos(c) + [
    pintinho(c, 690, 1810, olhar="dir", acoes=[muda(B[i] + 1.9, "expressao", "feliz", 0.3)]),
    pipo(c, 925, 1830, olhar="esq", sobrancelha=0.9, boca="o", acoes=[muda(B[i] + 1.6, "boca", "reta", 0.2)])]
cena(i, c, pa, de, [], pers, [*mesa_ceia(c, True), asa], [])

# ================================================================ T12 fecho: volta ao quadro 0 + cartoes + assinatura (pula + pisca + estouro) no ULTIMO segundo
i = 11
c, pa, de = cam_de(i)
t_s = round(FIM - 1.0, 2)
asa = O(c, "asa", "asa_leque", 925, 1850, 1.0, plano="frente", u=1.0)
pers = [vovo(c, 285, 1660, pose="maos_na_cabeca", expressao="surpreso", olhar="baixo")] + netos(c) + [
    pintinho(c, 690, 1810, olhar="dir", expressao="feliz", acoes=[dict(em=round(t_s + 0.3, 2), faz="pisca", dur=0.3)]),
    pipo(c, 925, 1830, olhar="esq", sobrancelha=1.0, boca="reta",
         acoes=[pula(t_s, 0.04), dict(em=round(t_s + 0.2, 2), faz="pisca", dur=0.3), pula(t_s + 0.45, 0.02)])]
chuva = F(c, "chuva_pipoca", "pipoca_chuva", 960, 1700, 1.5, motivo="chuva de pipoca do estouro", u=0.0, acoes=[muda(t_s, "u", 1.0, 0.9)])
fr = [O(c, "cacos", "cacos", X_CACOS, 1555, 1.0, plano="fundo"), ventilador(c), *mesa_ceia(c, True), asa]
tx = [T(c, "t12_q", {"pt": "Quem está mentindo?", "en": "Who's lying?"}, B[i] + 0.1, sy=0.105, tam=60),
      T(c, "t12_r", {"pt": "RESPOSTA AMANHÃ", "en": "ANSWER TOMORROW"}, B[i] + 0.3, sy=0.285, tam=44, cor="#FFFFFF", som=None)] + abc(c, i, y=0.385, em=B[i] + 0.2)
cena(i, c, pa, de, [chuva], pers, fr, tx,
     acoes=[dict(em=t_s, faz="flash"), dict(em=t_s, faz="treme", dur=0.4, forca=0.015)])

# ================================================================ sons e saida
A = "assets/sfx/"
S = dict(vidro=(A + "100-cc0-sfx-2/sfx100v2_glass_01.ogg", 0.18), hmm=(A + "3-pop-sounds/pop3.ogg", 0.16), whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.16),
         gole=(A + "3-pop-sounds/pop3.ogg", 0.14), penas=(A + "air-whoosh/whoosh_1passada.ogg", 0.08), estouro=(A + "3-pop-sounds/pop2.ogg", 0.4))
NOMES = {"vidro_tilintar_leve": "vidro", "hmm_pipo": "hmm", "pano_whoosh": "whoosh", "gole_pipo": "gole", "penas_whoosh_macio": "penas", "estouro": "estouro"}
sfx = []
for k, t in enumerate(TR):
    for s in t["sfx"]:
        n = NOMES.get(s["som"])
        if not n:
            continue
        # hmm dos 3 alibis: sempre 1,2 s depois do corte do trecho (identico nos 3); os demais ancorados no trecho
        em = B[k] + 1.2 if n == "hmm" else (round(FIM - 1.0, 2) if n == "estouro" else round(B[k] + (s["em"] - t["inicio"]), 2))
        sfx.append([S[n][0], round(min(em, FIM - 0.3), 2), S[n][1]])
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
for _e in m.cenas:
    for _x in _e["elementos"]:
        _x.pop("_y0", None)
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas], "FIM", FIM)
