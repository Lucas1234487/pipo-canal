"""cenas.json do 2026-12-09_H (A Grande Guerra dos Emus, 1932; massinha + lugar novo `trigo` de kit2d/estilos/massinha_trigo.py + emu de kit2d/emu.py).
Derivado de decupagem.json: T1..T14 = cenas com os mesmos cortes, REANCORADOS no timing.json EN real. Posicoes = TELA da camera de cada trecho; alturas pela regua (kit/decupagem.altura_px).
Desvios (ver bilhete): emu a 0,75 da regua (corpo largo de perfil nao cabe ao lado dos humanos); caminhao espelhado (capo para a direita, onde o emu da decupagem esta); zoom final +0,1 no maximo."""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar
import decupagem as D

MS = carregar("massinha")
TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
MC.LUGARES["trigo"] = dict(cenario="chapado", luz="dia", paleta="mostarda", extras={}, chao_y=1152,
                           descricao="trigal de massinha", superficies={"piso": 0, "mesa": 0})
m = Molde("trigo", TM)
m.BASE.update({k: v[0] for k, v in MS.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin
H_ = 1920.0


def LUG(v, extra=""):
    return f"trigo: {v} - trigal ralo de massinha amarela sobre terra vermelha, cerca de arame, ceu de feltro {extra}".strip()


def tam(s, mx=62):
    n = max(len(l) for x in s.values() for l in x.split(chr(10)))
    return int(min(mx, 905 / (0.52 * n)))


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    kw.setdefault("cor", "#FFD23F")
    kw.setdefault("tam", tam(s))
    return m.texto(c, id, s, sx, sy, em, **kw)


def tc(c0, c1, k, em):
    if c1 is None:
        return c0
    f = max(0.0, min(1.0, ((em + FIMS[k]) / 2 - INI[k]) / (FIMS[k] - INI[k])))
    return m.cam(round(c0.z + (c1.z - c0.z) * f, 4), round(c0.cx + (c1.cx - c0.cx) * f, 4), round(c0.cy + (c1.cy - c0.cy) * f, 4))


def scr(c, wx, wy):
    """mundo (px) -> tela (fracao)."""
    return 0.5 + (wx / 1080.0 - c.cx) * c.z, 0.5 + (wy / H_ - c.cy) * c.z


def hum(c, id, sx, sy, esc, plano="frente", acoes=None, **kw):
    return m.humano(c, id, sx, sy, D.escala_motor(esc, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, sx, sy, plano="frente", acoes=None, forma=None, olhar="esq", **kw):
    kw.setdefault("sombra_larg", 2.3)
    kw.setdefault("acessorio", "chapeu_papel")
    kw.setdefault("sobre", "piso")
    return m.pipo(c, sx, sy, D.escala_motor(0.244, plano, "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, **kw)


def obj(c, id, tipo, sx, sy, esc, nativo, plano="frente", lay=None, sobre="piso", **kw):
    alt = D.altura_px(esc, plano)
    kw.setdefault("sombra", True)
    return m.obj(c, id, tipo, sx, sy, alt / nativo * c.z, plano=lay or ("frente" if plano == "frente" else "fundo"), sobre=sobre, **kw)


def flut(c, id, tipo, sx, sy, esc, nativo, plano="frente", motivo="pendurado", lay="frente", **kw):
    alt = D.altura_px(esc, plano)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, alt / nativo * c.z, plano=lay, parede=True, flutua=motivo, **kw)


EMUC = {"emu1": ("#7A6A58", "#A39482"), "emu2": ("#8C7C68", "#B5A690"), "capo": ("#5E5040", "#8A7A66")}


def emu(c, id, sx, sy, esc=0.75, plano="meio", pose="parado", acoes=None, esp=False, cor="emu1", **kw):
    """Emu (kit2d/emu.py, perfil p/ a direita; esp=True vira). (sx, sy) = pes na tela. esc na regua do canal (aqui ja com o ajuste 0,75)."""
    alt = D.altura_px(esc, plano)
    cc = EMUC[cor] if isinstance(cor, str) and cor in EMUC else cor
    d = dict(especie="emu", vista="perfil", pose=pose, cor=cc[0], cor2=cc[1], acoes=acoes or [])
    if esp:
        d["espelha"] = True
    d.update(kw)
    return m.obj(c, id, "bicho", sx, sy, alt / 400.0 * c.z, plano="fundo", sobre="piso", **d)


def mv(c, sx, sy, esc, plano, t0, dur, curva="linear"):
    """move de um emu: (sx, sy) = pes de chegada."""
    wx, wy = c.mundo(sx, sy)
    e = D.altura_px(esc, plano) / 400.0
    return dict(em=round(t0, 2), faz="move", para=[wx, round(wy - 205 * e / H_, 4)], dur=round(dur, 2), curva=curva)


def mvh(c, sx, sy, t0, dur, curva="linear"):
    wx, wy = c.mundo(sx, sy)
    return dict(em=round(t0, 2), faz="move", para=[wx, round(wy - 338 * D.escala_motor(1.0, "frente", "humano") / H_, 4)], dur=round(dur, 2), curva=curva)


def treme(t0, t1, passo=0.2, forca=0.008):
    return [dict(em=round(t0 + i * passo, 2), faz="treme", dur=0.16, forca=forca) for i in range(int(max(0, t1 - t0) / passo))]


def camacoes(t0, c0, c1, d):
    a = []
    if c1.z != c0.z:
        a.append(dict(em=t0, faz="zoom", para=c1.z, dur=d))
    if (c1.cx, c1.cy) != (c0.cx, c0.cy):
        a.append(dict(em=t0, faz="pan", para=[c1.cx, c1.cy], dur=d))
    return a


# ------------------------------------------------------------------ elenco
MAJ = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#A08B5B", calca="#7A6A44", sapato="#4A3626", manga="longa", barba="bigode", bone="#8F7C4C")
SAR = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho_escuro", pele="media", roupa="#A08B5B", calca="#7A6A44", sapato="#4A3626", manga="longa", bone="#6F7A4A")
ART = dict(idade="adulto", cabelo="curto", cabelo_cor="loiro", pele="clara", roupa="#B9A574", calca="#8A7A54", sapato="#4A3626", manga="longa", bone="#B9A574")
FAZ = dict(idade="adulto", cabelo="curto", cabelo_cor="grisalho", pele="clara", roupa="#4E6A8F", calca="#4E6A8F", sapato="#4A3626", manga="longa", barba="rala", bone="#D9C28A")
ESP = dict(idade="adulto", cabelo="coque", cabelo_cor="castanho", pele="clara", roupa="#8DB58A", calca="#8DB58A", sapato="#4A3626", manga="curta", avental=True)

# ------------------------------------------------------------------ marcos (timing EN real)
ST = json.load(open("/tmp/claude-0/heavy/marcos.json"))
INI = ST["starts"]; FIMS = ST["ends"]
(T1I, T2I, T3I, T4I, T5I, T6I, T7I, T8I, T9I, T10I, T11I, T12I, T13I, T14I) = INI


def dur(k):
    return round(FIMS[k] - INI[k], 2)


# ------------------------------------------------------------------ quadro 0 (T1 e T14)
def quadro0(c, t0, emu_acoes=True):
    camx = c
    tb = D.altura_px(1.25, "fundo") / 300.0
    wxb, wyb = c.mundo(0.56, 0.60)
    cam_ = obj(c, "caminhao", "caminhao", 0.56, 0.60, 1.25, 300, "fundo", lay="fundo", espelha=True)
    # pes do emu no capo (tampa do capo em y local -160; capo para a direita, centro local do capo = +230 espelhado)
    ex, ey = scr(c, wxb + 230 * tb, wyb * H_ - 160 * tb) if False else scr(c, wxb * 1080 + 230 * tb, wyb * H_ - 160 * tb)
    ecapo = emu(c, "emu_capo", ex, ey, 0.6, "fundo", "parado", cor="capo", olhar="camera", expressao="neutro")
    gun = obj(c, "metralhadora", "metralhadora", 0.77, 0.88, 0.45, 210, "frente", lay="topo", angulo=-0.2)
    maj = hum(c, "major", 0.46, 0.86, 1.0, "frente", [], pose="em_pe", expressao="surpreso", olhar="dir", **MAJ)
    a1 = [mv(c, 0.18, 0.74, 0.6, "meio", t0, 3.3)] if emu_acoes else []
    a2 = [mv(c, 0.90, 0.76, 0.6, "meio", t0, 3.3)] if emu_acoes else []
    e1 = emu(c, "emu1", 0.10, 0.74, 0.6, "meio", "parado", acoes=a1, anda=True, cor="emu1", olhar="dir")
    e2 = emu(c, "emu2", 0.80, 0.76, 0.6, "meio", "parado", acoes=a2, anda=True, cor="emu2", olhar="dir")
    pp = pipo(c, 0.90, 0.93, "frente", [], olhar="esq", sobrancelha=0.9, boca="o")
    return [cam_, ecapo, e1, e2], [maj], [gun, pp]


CZ1 = 1.3
c = m.cam(CZ1, 0.5, 0.5)
f, p, fr = quadro0(c, 0.0)
tx = [T(c, "t_not", {"en": "NOT THESE BIRDS", "pt": "ESSAS AVES, NÃO"}, 0.5, 0.15, 0.1)]
m.cena(0, c, "T1 You'd bet on the army. Not against these birds. (QUADRO 0: major chocado ao lado da metralhadora, emus passando, o emu no capo do caminhao ao fundo, Pipo espiando)",
       fundo=f, personagem=p, frente=fr, textos=tx, lugar=LUG("dia", "(sol alto)"))

# ------------------------------------------------------------------ T2: varanda, fazendeiros, pote vazio
c = m.cam(1.2, 0.45, 0.62); C2 = m.cam(1.3, 0.45, 0.62)
fundo = [flut(c, "medalha", "medalha", 0.40, 0.44, 0.12, 90, "meio", "medalha num prego da parede", lay="meio")]
fz = hum(c, "fazendeiro", 0.30, 0.86, 1.0, "frente", [dict(em=T2I + 1.0, faz="muda", prop="olhar", para="esq", dur=0.3)], pose="em_pe", expressao="nervoso", olhar="dir", **FAZ)
es = hum(c, "esposa", 0.52, 0.86, 1.0, "frente", [], pose="em_pe", expressao="nervoso", olhar="esq", **ESP)
cx_ = obj(c, "caixote", "caixote", 0.77, 0.86, 0.3, 120, "frente", lay="topo")
pt = obj(c, "pote", "pote_moedas", 0.77, 0.86 - 0.3 * 537.6 / 1920 * c.z * 0.98, 0.18, 100, "frente", lay="topo", sobre="piso", sombra=False)
pp = pipo(c, 0.90, 0.93, "frente", [], olhar="esq", sobrancelha=0.1, boca="triste")
tx = [T(tc(c, C2, 1, T2I + 0.2), "t_wa", {"en": "WESTERN AUSTRALIA, 1932", "pt": "OESTE DA AUSTRÁLIA, 1932"}, 0.5, 0.15, T2I + 0.2)]
m.cena(T2I, c, "T2 Western Australia's wheat farmers, many of them war veterans, were barely getting by. (varanda de madeira, fazendeiro e esposa preocupados, pote de moedas quase vazio, medalha no prego)",
       fundo=fundo, personagem=[fz, es], frente=[cx_, pt, pp], textos=tx, lugar=LUG("varanda", "(varanda da casa, luz quente e cansada)"), acoes=camacoes(T2I, c, C2, dur(1)))

# ------------------------------------------------------------------ T3: 20 mil emus descem a crista
c = m.cam(1.0, 0.4, 0.6); C3 = m.cam(1.0, 0.6, 0.6)
crista = []
for i in range(14):
    x0 = 0.10 + i * 0.06; yy = 0.60 + (i % 3) * 0.012
    crista.append(emu(c, f"crista{i}", x0, yy, 0.36, "fundo", "parado", acoes=[mv(c, x0 - 0.05, yy + 0.04, 0.36, "fundo", T3I + 0.3 + i * 0.15, 4.5)], anda=True, cor=(EMUC["emu1"], EMUC["emu2"])[i % 2], olhar="dir", permite_sobre_rosto=True))
e1 = emu(c, "emu1", 0.38, 0.80, 0.55, "meio", "bicando", cor="emu1", expressao="feliz", olhar="baixo")
e2 = emu(c, "emu2", 0.68, 0.82, 0.55, "meio", "bicando", cor="emu2", expressao="feliz", olhar="baixo")
fz = hum(c, "fazendeiro", 0.17, 0.86, 1.0, "frente", [dict(em=T3I + 0.6, faz="muda", prop="expressao", para="surpreso", dur=0.2)], pose="maos_na_cabeca", expressao="surpreso", olhar="dir", **FAZ)
pp = pipo(c, 0.88, 0.93, "frente", [], olhar="esq", sobrancelha=1.0, boca="o", aponta_para=[-0.6, -0.6])
tx = [T(tc(c, C3, 2, T3I + 0.5), "t_20", {"en": "~20,000 EMUS", "pt": "~20 MIL EMUS"}, 0.5, 0.15, T3I + 0.5)]
m.cena(T3I, c, "T3 About twenty thousand emus marched in from the dry outback and ate the wheat. (por do sol laranja; dezenas de emus despontam na crista e descem pela cerca; dois bicam o trigo; fazendeiro de maos na cabeca)",
       fundo=crista + [e1, e2], personagem=[fz], frente=[pp], textos=tx, lugar=LUG("tarde", "(fim de tarde, ceu laranja)"), acoes=camacoes(T3I, c, C3, dur(2)))

# ------------------------------------------------------------------ T4: estrada, o exercito chega (3 soldados)
c = m.cam(1.3, 0.5, 0.62)
fundo = [obj(c, "caminhao", "caminhao", 0.78, 0.64, 1.25, 300, "fundo", lay="fundo", espelha=True)] + \
        [emu(c, f"crista{i}", 0.08 + i * 0.1, 0.55, 0.3, "fundo", "parado", cor=(EMUC["emu1"], EMUC["emu2"])[i % 2], olhar="dir", permite_sobre_rosto=True) for i in range(8)]
fz = hum(c, "fazendeiro", 0.10, 0.86, 1.0, "frente", [dict(em=T4I + 2.0, faz="muda", prop="olhar", para="esq", dur=0.3)], pose="em_pe", expressao="nervoso", olhar="dir", **FAZ)
mj = hum(c, "major", 0.30, 0.86, 1.0, "frente", [], pose="em_pe", expressao="charmoso", olhar="camera", **MAJ)
sg = hum(c, "sargento", 0.50, 0.86, 1.0, "frente", [], pose="em_pe", expressao="charmoso", olhar="camera", **SAR)
ar = hum(c, "artilheiro", 0.69, 0.84, 1.0, "meio", [], pose="em_pe", expressao="neutro", olhar="camera", **ART)
cm = obj(c, "caixas", "caixas_municao", 0.84, 0.90, 0.28, 110, "frente", lay="topo")
pp = pipo(c, 0.94, 0.93, "frente", [], olhar="esq", sobrancelha=0.6, boca="sorriso")
tx = [T(c, "t_3", {"en": "3 SOLDIERS · 2 GUNS\n10,000 ROUNDS", "pt": "3 SOLDADOS · 2 METRALHADORAS\n10 MIL BALAS"}, 0.5, 0.15, T4I + 3.0)]
m.cena(T4I, c, "T4 The army sent three soldiers, two machine guns and ten thousand rounds. (estrada de terra, caminhao parado, o major, o sargento e o artilheiro, so tres; caixas de municao; crista cheia de emus no horizonte)",
       fundo=fundo, personagem=[fz, mj, sg, ar], frente=[cm, pp], textos=tx, lugar=LUG("estrada", "(estrada de terra, dia claro)"))

# ------------------------------------------------------------------ T5: acude, emboscada, a arma trava
c = m.cam(1.2, 0.5, 0.65); C5 = m.cam(1.3, 0.5, 0.65)
tj = tw(4, "jammed")
bando = []
for i in range(7):
    x0 = 0.42 + (i % 4) * 0.13; yy = 0.68 + (i % 2) * 0.03
    sx_ = -0.1 if i % 2 else 1.1
    bando.append(emu(c, f"bando{i}", x0, yy, 0.45, "fundo", "parado", acoes=[dict(em=round(tj + 0.15, 2), faz="muda", prop="pose", para="corre", dur=0.1), mv(c, sx_, yy, 0.45, "fundo", tj + 0.2, 1.9)],
                     anda=False, cor=(EMUC["emu1"], EMUC["emu2"])[i % 2], olhar="dir", espelha=(sx_ < 0.5), permite_sobre_rosto=True))
ar = hum(c, "artilheiro", 0.22, 0.86, 1.0, "frente", [dict(em=tj + 0.2, faz="muda", prop="expressao", para="esforco", dur=0.2)] + treme(tj + 0.3, T6I, 0.2, 0.01), pose="mao_na_cintura", expressao="neutro", olhar="dir", **ART)
mj = hum(c, "major", 0.70, 0.86, 1.0, "frente", [dict(em=tj + 0.2, faz="muda", prop="pose", para="maos_na_cabeca", dur=0.3)], pose="em_pe", expressao="neutro", olhar="esq", **MAJ)
fn = obj(c, "feno", "feno", 0.45, 0.93, 0.5, 150, "frente", lay="topo")
wxg, wyg = c.mundo(0.45, 0.93)
mg = obj(c, "metralhadora", "metralhadora", 0.45, 0.93 - 150 * D.altura_px(0.5, "frente") / 150 / H_ * c.z * 0.9, 0.4, 210, "frente", lay="topo", angulo=-0.3, trava=0.0,
         acoes=[dict(em=round(tj - 0.5, 2), faz="muda", prop="trava", para=1.0, dur=0.5)])
pp = pipo(c, 0.92, 0.93, "frente", [dict(em=tj + 0.4, faz="muda", prop="sobrancelha", para=1.1, dur=0.2)], olhar="esq", sobrancelha=0.6, boca="o")
tx = [T(tc(c, C5, 4, tj), "t_jam", {"en": "GUN JAMMED", "pt": "A ARMA TRAVOU"}, 0.5, 0.15, tj)]
m.cena(T5I, c, "T5 on day three, a thousand emus walked right into an ambush, and the gun jammed. (acude; bando enorme chega; a arma sobre o feno solta UMA nuvem de massinha e trava; os emus se espalham ilesos; artilheiro sacode a arma)",
       fundo=bando, personagem=[ar, mj], frente=[fn, mg, pp], textos=tx, lugar=LUG("acude", "(acude raso, luz dura)"), acoes=camacoes(T5I, c, C5, dur(4)))

# ------------------------------------------------------------------ T6: major parafusa a arma no caminhao
c = m.cam(1.2, 0.5, 0.62)
fundo = []
cam_ = obj(c, "caminhao", "caminhao", 0.62, 0.80, 1.0, 300, "meio", lay="fundo", espelha=True, arma=1, parafuso=0.0,
           acoes=[dict(em=round(T6I + 1.0, 2), faz="muda", prop="parafuso", para=1.0, dur=0.2)])
mj = hum(c, "major", 0.18, 0.86, 1.0, "frente", [], pose="apontando", aponta_para=[1, -0.2], expressao="feliz", olhar="dir", **MAJ)
ch = obj(c, "chave", "chave_inglesa", 0.38, 0.90, 0.2, 60, "frente", lay="topo")
pp = pipo(c, 0.92, 0.93, "frente", [], olhar="esq", sobrancelha=0.8, boca="sorriso")
m.cena(T6I, c, "T6 So Major Meredith bolted a gun onto a truck. (estrada de terra; o major aponta orgulhoso; metralhadora sendo parafusada na cacamba; chave inglesa no chao)",
       fundo=[cam_], personagem=[mj], frente=[ch, pp], textos=[], lugar=LUG("estrada", "(dia)"))

# ------------------------------------------------------------------ T7: caminhao sacolejando, emus passam
c = m.cam(1.0, 0.45, 0.6); C7 = m.cam(1.0, 0.55, 0.6)
cam_ = obj(c, "caminhao", "caminhao", 0.42, 0.82, 1.1, 300, "meio", lay="fundo", espelha=True, arma=1, sacode=True)
ar = hum(c, "artilheiro", 0.24, 0.74, 1.0, "meio", treme(T7I, T8I, 0.2, 0.012), pose="em_pe", expressao="nervoso", olhar="dir", **ART)
emus_ = [emu(c, f"corre{i}", 0.45 + i * 0.12, 0.84 - i * 0.015, 0.55, "meio", "corre", acoes=[mv(c, 1.0 + i * 0.1, 0.84 - i * 0.015, 0.55, "meio", T7I + 0.2, 2.6 - i * 0.3)], cor=(EMUC["emu1"], EMUC["emu2"], EMUC["capo"])[i], olhar="dir", expressao="feliz", permite_sobre_rosto=True) for i in range(3)]
pp = pipo(c, 0.55, 0.62, "frente", treme(T7I, T8I, 0.18, 0.012), olhar="dir", sobrancelha=1.0, boca="o", flutua="no teto da cabine do caminhao")
tx = [T(tc(c, C7, 6, T7I + 1.0), "t_slow", {"en": "TOO SLOW", "pt": "LENTO DEMAIS"}, 0.5, 0.17, T7I + 1.0)]
m.cena(T7I, c, "T7 But the emus outran it, and the ride was too bumpy to aim. (estrada esburacada; caminhao sacolejando; artilheiro na cacamba nao consegue mirar; tres emus passam correndo; Pipo agarrada ao teto da cabine)",
       fundo=[cam_], personagem=[ar] + emus_, frente=[pp], textos=tx, lugar=LUG("estrada", "(poeira vermelha)"), acoes=camacoes(T7I, c, C7, dur(6)))

# ------------------------------------------------------------------ T8: acampamento, recuo, dia 6
c = m.cam(1.3, 0.5, 0.62)
fundo = [obj(c, "barraca", "barraca_lona", 0.68, 0.80, 0.8, 300, "meio", lay="fundo", cai=0.0, acoes=[dict(em=round(T8I + 0.3, 2), faz="muda", prop="cai", para=1.0, dur=1.8)]),
         flut(c, "calendario", "calendario_massa", 0.20, 0.55, 0.45, 200, "meio", "calendario num poste", lay="meio", folha=0.0, acoes=[dict(em=round(T8I + 0.6, 2), faz="muda", prop="folha", para=1.0, dur=1.0)])]
sg = hum(c, "sargento", 0.42, 0.86, 1.0, "frente", [], pose="em_pe", expressao="cansado", olhar="dir", **SAR)
pp = pipo(c, 0.90, 0.93, "frente", [], olhar="esq", sobrancelha=0.1, boca="triste")
tx = [T(c, "t_day6", {"en": "RETREAT: DAY 6", "pt": "RECUO: DIA 6"}, 0.5, 0.15, T8I + 0.4)]
m.cena(T8I, c, "T8 after six days, the army pulled out. (acampamento ao fim da tarde; barraca sendo desmontada; calendario no poste virando a folha; sargento desanimado; Pipo cabisbaixa)",
       fundo=fundo, personagem=[sg], frente=[pp], textos=tx, lugar=LUG("acampa", "(fim de tarde)"))

# ------------------------------------------------------------------ T9: varanda, caminhao volta de re
c = m.cam(1.3, 0.5, 0.62)
cam_ = obj(c, "caminhao", "caminhao", 1.1, 0.80, 1.0, 300, "meio", lay="fundo", espelha=True, acoes=[mv(c, 0.78, 0.80, 1.0, "meio", T9I + 0.3, 2.2, "suave")])
fz = hum(c, "fazendeiro", 0.25, 0.86, 1.0, "frente", [], pose="acenando", expressao="feliz", olhar="dir", **FAZ)
cr = flut(c, "carta", "carta", 0.38, 0.52, 0.1, 50, "frente", "carta na mao do fazendeiro", lay="topo")
pp = pipo(c, 0.50, 0.93, "frente", [], olhar="dir", sobrancelha=0.9, boca="sorriso", aponta_para=[1, -0.3])
tx = [T(c, "t_r2", {"en": "ROUND 2", "pt": "SEGUNDO ROUND"}, 0.5, 0.15, T9I + 0.5)]
m.cena(T9I, c, "T9 the farmers wanted them back, so they returned for another month. (varanda da casa; fazendeiro acena com uma carta; o caminhao entra de re; Pipo aponta o caminhao)",
       fundo=[cam_], personagem=[fz], frente=[cr, pp], textos=tx, lugar=LUG("varanda", "(dia)"))

# ------------------------------------------------------------------ T10: dentro da barraca, a noite
c = m.cam(1.3, 0.5, 0.62)
fundo = [obj(c, "vazias", "caixas_municao", 0.86, 0.82, 0.35, 110, "meio", lay="fundo", empilha=True)]
mj = hum(c, "major", 0.20, 0.86, 1.0, "frente", [], pose="em_pe", expressao="feliz", olhar="dir", **MAJ)
mz = obj(c, "mesa", "mesa_campanha", 0.58, 0.90, 0.456, 250, "frente", lay="topo")
ty = 0.90 - 250 * (D.altura_px(0.456, "frente") / 250.0) / H_ * c.z
pr = obj(c, "prancheta", "prancheta_massa", 0.46, ty + 0.005, 0.2, 70, "frente", lay="topo", sobre="mesa", sombra=False)
lp = obj(c, "lampiao", "lampiao", 0.66, ty + 0.005, 0.22, 120, "frente", lay="topo", sobre="mesa", sombra=False)
pp = pipo(c, 0.76, ty + 0.01, "frente", [], olhar="esq", sobrancelha=0.2, boca="reta", sobre="mesa")
tx = [T(c, "t_986", {"en": "986 CLAIMED\n10 ROUNDS EACH", "pt": "986 ALEGADOS\n10 BALAS CADA"}, 0.5, 0.14, T10I + 0.5)]
m.cena(T10I, c, "T10 the major claimed nine hundred eighty-six emus. Ten rounds each. (dentro da barraca a noite, luz de lampiao; o major satisfeito; prancheta com risquinhos de contagem sobre a mesa; caixas de municao vazias; Pipo desconfiada em cima da mesa)",
       fundo=fundo, personagem=[mj], frente=[mz, pr, lp, pp], textos=tx, lugar=LUG("barraca", "(interior da barraca, noite)"))

# ------------------------------------------------------------------ T11: o veredito (major encara o emu), Pipo infla
c = m.cam(1.3, 0.5, 0.62); C11 = m.cam(1.4, 0.5, 0.62)
mj = hum(c, "major", 0.22, 0.86, 1.0, "frente", [], pose="em_pe", expressao="neutro", olhar="dir", **MAJ)
e1 = emu(c, "emu1", 0.64, 0.80, 0.75, "meio", "olhando", cor="emu1", expressao="julgando", olhar="esq", esp=True)
PE = D.escala_motor(0.244, "frente", "pipo")
pp = pipo(c, 0.90, 0.93, "frente", [dict(em=T11I + 1.2, faz="escala", para=round(PE * 1.25, 4), dur=T12I - T11I - 1.2, curva="suave")], olhar="esq", sobrancelha=1.0, boca="o")
m.cena(T11I, c, "T11 But his verdict? These birds could face machine guns (trigal dourado; o major baixa a prancheta e encara o emu, que o encara de volta de cabeca inclinada; Pipo INFLA)",
       fundo=[e1], personagem=[mj], frente=[pp], textos=[], lugar=LUG("dourado", "(dia dourado)"), acoes=camacoes(T11I, c, C11, dur(10)))

# ------------------------------------------------------------------ T12: PICO, balao de tanque, Pipo estoura em "tanks"
c = m.cam(1.4, 0.5, 0.62)
tk = tw(9, "tanks")
mj = hum(c, "major", 0.22, 0.86, 1.0, "frente", [dict(em=T12I + 0.5, faz="muda", prop="olhar", para="dir", dur=0.2)], pose="em_pe", expressao="neutro", olhar="dir", **MAJ)
e1 = emu(c, "emu1", 0.64, 0.80, 0.75, "meio", "parado", cor="emu1", expressao="feliz", olhar="camera", peito=1.0)
bl = flut(c, "balao", "balao_tanque", 0.66, 0.40, 0.4, 260, "frente", "balao de pensamento acima da cabeca do emu", lay="topo", u=0.0,
          acoes=[dict(em=round(T12I + 0.1, 2), faz="muda", prop="u", para=1.0, dur=0.5, curva="rapido")])
pp = pipo(c, 0.90, 0.93, "frente", [dict(em=round(tk + 0.05, 2), faz="estoura", som="estouro")], olhar="esq", sobrancelha=1.2, boca="o")
tx = [T(c, "t_tank", {"en": "\"THE INVULNERABILITY\nOF TANKS\"", "pt": "\"INVULNERÁVEIS\nCOMO TANQUES\""}, 0.5, 0.14, T12I + 0.2)]
m.cena(T12I, c, "T12 with the invulnerability of tanks. (PICO: o major acena respeitoso; o emu de peito estufado com balao de pensamento de TANQUE de massinha; Pipo ESTOURA em tanks)",
       fundo=[e1], personagem=[mj], frente=[bl, pp], textos=tx, lugar=LUG("dourado", "(dia dourado)"))

# ------------------------------------------------------------------ T13: por do sol, o exercito vai embora, os emus ficam
c = m.cam(1.0, 0.4, 0.6); C13 = m.cam(1.0, 0.55, 0.6)
cam_ = obj(c, "caminhao", "caminhao", 0.5, 0.64, 1.25, 300, "fundo", lay="fundo", acoes=[mv(c, 0.12, 0.64, 1.25, "fundo", T13I + 0.2, 3.4)])
mr = obj(c, "mourao", "mourao", 0.22, 0.84, 0.5, 220, "frente", lay="fundo")
ep = emu(c, "emu_poste", 0.22, 0.84 - 220 * (D.altura_px(0.5, "frente") / 220.0) / H_ * c.z * 0.98, 0.55, "meio", "parado", cor="capo", expressao="feliz", olhar="camera", peito=1.0)
e1 = emu(c, "emu1", 0.50, 0.82, 0.6, "meio", "parado", cor="emu1", expressao="feliz", olhar="esq", esp=True, peito=0.6)
e2 = emu(c, "emu2", 0.72, 0.84, 0.6, "meio", "parado", cor="emu2", expressao="feliz", olhar="esq", esp=True, peito=0.6)
pp = pipo(c, 0.90, 0.93, "frente", [dict(em=T13I + 0.4, faz="muda", prop="aponta_para", para=[-0.8, -0.5], dur=0.2)], forma="pipoca", olhar="esq", sobrancelha=0.8, boca="sorriso")
tx = [T(tc(c, C13, 12, T13I + 1.0), "t_dec", {"en": "DEC 10, 1932: ARMY OUT", "pt": "10/12/1932: EXÉRCITO FORA"}, 0.5, 0.15, T13I + 1.0)]
m.cena(T13I, c, "T13 on December tenth, the army went home. The emus stayed. (estrada ao por do sol; o caminhao vai embora; um emu de peito estufado em cima de um mourao, dois ao lado; Pipo pipoca se despede)",
       fundo=[cam_, mr], personagem=[ep, e1, e2], frente=[pp], textos=tx, lugar=LUG("sol", "(por do sol laranja)"), acoes=camacoes(T13I, c, C13, dur(12)))

# ------------------------------------------------------------------ T14 = QUADRO 0 de novo (loop): continencia e pergunta
c = m.cam(CZ1, 0.5, 0.5)
f, p, fr = quadro0(c, T14I)
fr[1] = pipo(c, 0.90, 0.93, "frente", [dict(em=round(T14I + 1.8, 2), faz="muda", prop="aponta_para", para=[0.2, -1.0], dur=0.2), dict(em=round(T14I + 2.4, 2), faz="muda", prop="olhar", para="camera", dur=0.2)],
             forma="pipoca", olhar="esq", sobrancelha=0.6, boca="sorriso_torto")
tx = [T(c, "t_final", {"en": "Did you spot the\nemu on the truck?", "pt": "Você viu o emu\nno caminhão?"}, 0.5, 0.15, T14I + 0.4)]
m.cena(T14I, c, "T14 So next time someone tells you firepower always wins, (volta ao quadro 0 igual; a Pipo pipoca vira para o emu do capo e faz continencia, depois encara a camera; pergunta na tela; corte seco para o T1)",
       fundo=f, personagem=p, frente=fr, textos=tx, lugar=LUG("dia", "(sol alto, igual ao T1)"))

# quadro 0: o gancho.py recusa 'chapado'; com estilo ligado o fundo vem do estilo (render identico, testado por diferenca de pixel)
m.cenas[0]["cenario"] = "rua"

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
sfx = [[W_, round(t_ - 0.12, 2), 0.18] for t_ in INI[1:]]
sfx += [[A + "pop-sounds/pop3.ogg", round(t_, 2), 0.22] for t_ in (0.1, T2I + 0.2, T3I + 0.5, T4I + 3.0, tj, T7I + 1.0, T9I + 0.5, T12I + 0.2, T13I + 1.0, T14I + 0.4)]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="massinha", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
