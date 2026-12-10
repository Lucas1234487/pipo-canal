"""cenas.json (16:9) do longo 2026-12-11_LH (Agatha Christie, 1926). Uma cena por fala (82), no trecho/capitulo da decupagem_capNN.json;
cenario, camera (medio z1,0 / close z1,35), texto de tela e reacao da Pipo seguem a decupagem; elementos seguem o shot de cada fala.
Estilo livro_popup + pecas de kit2d/popup_1926.py. Coordenadas abaixo em fracao da TELA 16:9."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(f"{HERE}/timing.json"))
R = json.load(open(f"{HERE}/roteiro.json"))
L = TM["lines"]; N = len(R["lines"]); assert len(L) == N

# ---------- trecho de cada fala (pela fala citada na decupagem)
full = ""; pos = []
for l in R["lines"]:
    pos.append(len(full)); full += l["text"] + " "
TR = []; p = 0
for n in range(6):
    for t in json.load(open(f"{HERE}/decupagem_cap{n:02d}.json"))["trechos"]:
        i = full.find(t["fala"], p)
        if i < 0:
            i = full.find(t["fala"][:18], p)
        assert i >= 0, t["id"]
        p = i + 1; TR.append((i, t["id"], n))
def trecho(k):
    return [x for x in TR if x[0] <= pos[k] + 3][-1]

LUG = {"hotel": ("castelo", "livro_popup/castelo (saguao do Swan Hydro)", 0.40, 0.92),
       "vila": ("vila", "livro_popup/vila (Sunningdale e banca de jornal)", 0.40, 1.0),
       "noite": ("vila", "livro_popup/vila a noite", 0.40, 0.68),
       "morro": ("floresta", "livro_popup/floresta (Newlands Corner)", 0.40, 1.0),
       "mesa": ("vila", "livro_popup/vila (mesa do arquivo do caso)", 0.40, 0.82)}

class Cam:
    def __init__(self, z): self.z, self.cx, self.cy = z, 0.5, 0.40
    def mundo(self, sx, sy):
        return round(self.cx + (sx - 0.5) / self.z, 4), round(self.cy + (sy - 0.5) * (607.5 / 1920) / self.z, 4)

def esc(c, larg, nativo):          # larg = fracao da largura da tela
    return round(larg * 1080 / c.z / nativo, 4)

BASE = {"carro_1926": 0, "banjo_1926": 76}
def O(id, tipo, nativo, sx, sy, larg, centro=False, camada="topo", acoes=None, t=None, **kw):
    def f(c, em, dur):
        e = esc(c, larg, nativo); x, y = c.mundo(sx, sy)
        if not centro:
            y = round(y - BASE.get(tipo, 0) * e / 1920, 4)
        d = dict(id=id, tipo=tipo, x=x, y=y, escala=e, camada=camada, sombra=False, acoes=[])
        if centro:
            d.update(parede=True, flutua="peca de papel presa no livro")
        for a in (acoes or []):
            a = dict(a); a["em"] = round(em + a["em"] * (dur if a.pop("rel", False) else 1), 2)
            if a["faz"] == "move":
                a["para"] = list(c.mundo(*a["para"])); a["dur"] = round(a.get("dur", dur), 2)
            d["acoes"].append(a)
        d.update(kw)
        return d
    return f

EL = lambda **kw: kw
def mv(x, y, em=0.0, dur=None, curva="suave"):
    d = dict(faz="move", para=(x, y), em=em, curva=curva)
    if dur: d["dur"] = dur
    return d
def muda(prop, para, em, dur=0.5, **kw): return dict(faz="muda", prop=prop, para=para, em=em, dur=dur, **kw)

# ---------- elenco (desenhos genericos)
def _h(roupa, calca=None, cab="castanho", pele="clara", **kw):
    d = dict(idade="adulto", cabelo="curto", cabelo_cor=cab, pele=pele, roupa=roupa, sapato="#2B1D16", manga="longa")
    if calca: d["calca"] = calca
    d.update(kw); return d
CAST = {
 "agatha": _h("#F4EBD0", vestido="#F4EBD0", cloche="#7A2E3A", colar="#F7F3E8"),
 "archie": _h("#4A4A55", "#4A4A55", "castanho_escuro", bone="#26242C", gravata="#2B3A67"),
 "filha": dict(_h("#E2B13C", vestido="#E2B13C", cab="loiro"), idade="crianca"),
 "policial": _h("#1F2A4A", "#1F2A4A", bone="#1F2A4A", barba="bigode"),
 "policial2": _h("#1F2A4A", "#1F2A4A", "preto", "media", bone="#1F2A4A"),
 "sayers": _h("#4F6B3A", vestido="#4F6B3A", cloche="#5A4A3A", oculos=True),
 "banjoista": _h("#2B2530", "#2B2530", "preto", gravata="#C0504D"),
 "hospede": _h("#8E6FA8", vestido="#8E6FA8", cab="ruivo", cabelo="coque", colar="#F7F3E8"),
 "hospede2": _h("#3F7A52", "#33333F", "preto", "escura", gravata="#E2B13C"),
 "medico": _h("#5A3826", "#3A3A46", "grisalho", gravata="#2B3A67", oculos=True),
 "medico2": _h("#4A4A55", "#33333F", "grisalho", "media", barba="bigode"),
 "reporter": _h("#8A6A4A", "#5A4A3A", bone="#8A5A3A", gravata="#C0504D"),
 "reporter2": _h("#4F7E9E", "#33333F", "loiro", bone="#33333F"),
 "deputado": _h("#26242C", "#26242C", "grisalho", gravata="#F7F3E8", barba="bigode"),
 "mallowan": _h("#C9A97A", "#6A5440", "castanho_escuro", bone="#8A5A3A"),
 "homem": _h("#6E7F8E", "#3A3A46", "preto"), "homem2": _h("#9A6A4A", "#4A3A2A", "loiro"),
}
def H(id, sx, quem=None, h=None, pes=None, pose="em_pe", exp="neutro", olhar="camera", acoes=None, camada="meio", **kw):
    cfg = dict(CAST[quem or id]); cfg.update(kw)
    def f(c, em, dur):
        close = c.z > 1.2
        hh = h or (0.78 if close else 0.64); fy = pes or (1.05 if close else 0.94)
        if cfg["idade"] == "crianca": hh *= 0.6; fy -= 0.09
        e = round(hh * 607.5 / 672 / c.z, 4); x, yb = c.mundo(sx, fy)
        d = dict(id=id, tipo="humano", x=x, y=round(yb - 338 * e / 1920, 4), escala=e, camada=camada, pose=pose, expressao=exp, olhar=olhar, acoes=[])
        for a in (acoes or []):
            a = dict(a); a["em"] = round(em + a["em"], 2)
            if a["faz"] == "move":
                wx, wy = c.mundo(*a["para"]); a["para"] = [wx, round(wy - 338 * e / 1920, 4)]; a["dur"] = round(a.get("dur", dur), 2)
            d["acoes"].append(a)
        d.update(cfg)
        return d
    return f

def CAO(sx, anda=None, pes=0.81):
    def f(c, em, dur):
        e = round(0.30 * 607.5 / 400 / c.z, 4); x, yb = c.mundo(sx, pes)
        d = dict(id="cao", tipo="bicho", especie="cachorro", vista="perfil", x=x, y=round(yb - 205 * e / 1920, 4), escala=e, camada="topo", acoes=[])
        if anda:
            wx, wy = c.mundo(anda, pes)
            d["acoes"] = [dict(em=round(em + 0.2, 2), faz="move", para=[wx, round(wy - 205 * e / 1920, 4)], dur=round(dur - 0.3, 2), curva="linear")]
        return d
    return f

# ---------- pecas prontas
def carro(sx, w=0.42, sy=0.93, **kw): return O("carro", "carro_1926", 540, sx, sy, w, **kw)
def jornal(sx, sy, w, man=("MISSING", "SUMIDA"), id="jornal", **kw): return O(id, "jornal_1926", 310, sx, sy, w, manchete={"en": man[0], "pt": man[1]}, **kw)
def pilha(sx, w=0.24, sy=0.92, **kw): return O("pilha", "pilha_jornais_1926", 340, sx, sy, w, manchete={"en": "MISSING", "pt": "SUMIDA"}, **kw)
def retrato(sx, nome, w=0.17, sy=0.82, sobe=True, id="retrato", **kw):
    ac = [muda("u", 1.0, 0.5)] if sobe else []
    return O(id, "retrato_nome", 230, sx, sy, w, nome=nome, u=0.0 if sobe else 1.0, acoes=ac, **kw)
def registro(sx, sy, w, nome="Mrs Teresa|Neele", destaque=1, **kw): return O("registro", "registro_hotel", 352, sx, sy, w, nome=nome, destaque=destaque, **kw)
def placa(sx, sy, w, nome, cor="#2B3A67", id="placa", **kw): return O(id, "placa_1926", 360, sx, sy, w, nome=nome, cor=cor, **kw)
def balcao(sx, w=0.30, sy=0.92): return O("balcao", "balcao_hotel", 300, sx, sy, w, w=300, camada="meio")
def piano(sx, w=0.34, sy=0.90): return O("piano", "piano_1926", 430, sx, sy, w, camada="meio")
def folha(sx, num, sy=0.62, w=0.12, **kw): return O("folha", "folha_dia11", 170, sx, sy, w, numero=num, **kw)
def interrog(sx, sy, w=0.11, id="duvida", **kw): return O(id, "interrogacao_papel", 160, sx, sy, w, centro=True, permite_sobre_rosto=False, **kw)
def rota(sx=0.5, sy=0.62, w=0.52, em=0.3, dur=2.6, ini=0.0):
    return O("rota", "rota_norte", 540, sx, sy, w, centro=True, camada="meio", u=ini, acoes=[muda("u", 1.0, em, dur, curva="linear")])
def nota(i, sx, sy): return O(f"nota{i}", "nota_musical", 104, sx, sy, 0.055, centro=True, acoes=[dict(faz="entra", jeito="aparece", em=0.4 * i, dur=0.2)])
def mesa(sx=0.46, sy=0.95, w=0.76): return O("mesa", "mesa_1926", 900, sx, sy, w, camada="meio")
def pasta(sx=0.46, w=0.40, sy=0.82, **kw):
    kw.setdefault("rotulo", {"en": "CASE FILE", "pt": "ARQUIVO"})
    return O("pasta", "arquivo_caso", 460, sx, sy, w, **kw)
ABAS = dict(a={"en": "MEMORY|LOSS", "pt": "PERDA DE|MEMÓRIA"}, b={"en": "PUBLICITY|STUNT", "pt": "GOLPE|PUBLICITÁRIO"}, c={"en": "REVENGE", "pt": "VINGANÇA"})
def cartas(sx=0.46, w=0.40, sy=0.82, **kw): return O("cartas", "carta_1926", 520, sx, sy, w, **kw)
def banjo(sx, sy, w=0.14, **kw): return O("banjo_i", "banjo_1926", 270, sx, sy, w, centro=True, **kw)
def fila_busca(n=6, passo=True, h=0.30, pes=0.74, anda=0.05):
    out = []
    for i in range(n):
        x = 0.10 + i * 0.80 / (n - 1)
        q = ("homem", "reporter", "sayers", "homem2", "reporter2", "hospede2")[i % 6]
        out.append(H(f"busca{i}", x, q, h=h, pes=pes, exp="pensativo", olhar="baixo", passo=passo,
                     acoes=[dict(faz="move", para=(x + anda, pes), em=0.1, curva="linear")]))
    return out

def P(x=0.89, boca="reta", sob=0.5, olhar="esq", ped=True, y=0.74, **kw):
    return dict(x=x, boca=boca, sob=sob, olhar=olhar, ped=ped, y=y, **kw)

DET = {"en": "MISSING", "pt": "SUMIDA"}
# ---------- uma entrada por fala: (lugar, close, [elementos], pipo, [textos (en, pt, palavra|None)])
S = []
def s(lug, close, els, pipo=None, txt=()):
    S.append((lug, close, els, pipo, list(txt)))

def sentada(x, **kw):
    kw.setdefault("olhar", "baixo"); kw.setdefault("exp", "feliz")
    return H("agatha", x, pose="em_pe", mao_d=[60, 70], mao_e=[-60, 70], **kw)

# cap 0
s("hotel", 0, [piano(0.14, 0.24), sentada(0.42), jornal(0.42, 0.86, 0.19)], P(boca="o", sob=1.0), [("MISSING? NOT QUITE", "SUMIDA? NEM TANTO", None)])
s("hotel", 0, [balcao(0.45, 0.36), registro(0.45, 0.63, 0.30, "Mrs T. Neele"), H("hospede", 0.16, olhar="dir")], P(sob=1.1, olhar="camera"))
s("morro", 0, [carro(0.46, 0.46, farois=True)], None, [("DEC 4, 1926", "4/12/1926", None)])
s("mesa", 0, [mesa(), pasta(u=0.0, acoes=[muda("u", 3.0, 0.8, 2.0)], **ABAS)], P(boca="sorriso_torto", sob=0.8))
s("mesa", 1, [mesa(), pasta(0.46, 0.46, u=0.0, acoes=[muda("u", 3.0, 0.2, 2.4)], **ABAS)], None, [("MEMORY LOSS · STUNT · REVENGE", "PERDA DE MEMÓRIA · GOLPE · VINGANÇA", None)])
# cap 1
s("vila", 0, [H("agatha", 0.34, exp="pensativo"), folha(0.66, "26", 0.80, 0.18)])
s("vila", 0, [H("agatha", 0.26, exp="feliz", olhar="dir"), H("filha", 0.44, exp="feliz"), H("archie", 0.68, olhar="esq")])
s("vila", 1, [retrato(0.50, {"en": "MOTHER", "pt": "MÃE"}, 0.24, 0.84)], None, [("APRIL 1926", "ABRIL DE 1926", None)])
s("noite", 1, [H("agatha", 0.45, exp="triste", olhar="baixo")])
s("vila", 0, [H("archie", 0.28, olhar="esq", exp="pensativo", acoes=[dict(faz="move", para=(0.22, 0.94), em=1.0, dur=2.5)]), retrato(0.62, "NANCY NEELE", 0.20, 0.84)], None, [("NANCY NEELE", "NANCY NEELE", "Nancy")])
s("vila", 1, [placa(0.48, 0.70, 0.34, "NEELE", "#C0504D")], P(boca="reta", sob=1.0))
s("noite", 0, [H("agatha", 0.30, exp="triste", olhar="dir"), H("archie", 0.55, olhar="dir", exp="bravo", passo=True, acoes=[dict(faz="move", para=(0.80, 0.94), em=1.2, curva="linear")])], None, [("FRIDAY, DEC 3", "SEXTA, 3/12", None)])
s("noite", 0, [carro(0.64, 0.40, farois=False), H("agatha", 0.18, olhar="dir", passo=True, acoes=[dict(faz="move", para=(0.36, 0.94), em=1.5, curva="linear")]), H("filha", 0.09, olhar="dir", exp="feliz")])
s("noite", 1, [mesa(), cartas(0.46, 0.46, acoes=[])], None, [("3 LETTERS", "3 CARTAS", None)])
s("noite", 1, [mesa(), cartas(0.46, 0.46, brilho_carta=1)])
s("noite", 0, [carro(0.30, 0.42, farois=True, motorista=True, motor=True, acoes=[mv(1.35, 0.93, 0.6)])])
s("morro", 0, [carro(0.60, 0.40, farois=True), H("policial", 0.10, olhar="dir", exp="surpreso", passo=True, acoes=[dict(faz="move", para=(0.26, 0.94), em=0.5, dur=3.0)])], None, [("15 MILES AWAY", "24 KM DALI", None)])
s("morro", 1, [carro(0.46, 0.56, 1.0, farois=True)], P(x=0.86, boca="o", sob=1.0, y=0.74), [("LIGHTS ON · NO DRIVER", "FARÓIS ACESOS · SEM MOTORISTA", None)])
s("morro", 1, [carro(0.46, 0.62, 0.95, farois=True, casaco=True)])
s("morro", 1, [H("policial", 0.46, pose="maos_na_cabeca", exp="pensativo")])
s("morro", 0, [H("agatha", 0.20, olhar="dir", exp="surpreso", passo=True, acoes=[dict(faz="move", para=(0.74, 0.94), em=0.3, curva="linear")]), interrog(0.88, 0.30)])
s("morro", 0, [H("policial", 0.18, olhar="dir", passo=True, acoes=[dict(faz="move", para=(0.40, 0.94), em=0.2, curva="linear")]), H("policial2", 0.40, olhar="dir", passo=True, acoes=[dict(faz="move", para=(0.64, 0.94), em=0.2, curva="linear")])])
s("vila", 0, [pilha(0.50, 0.30, acoes=[dict(faz="entra", jeito="pop", em=0.4)]), H("reporter", 0.18, pose="acenando", exp="feliz")])
# cap 2
voa = [jornal(0.46, 0.80, 0.18, id=f"voa{i}", rot=r, acoes=[mv(x, y, 0.2 + 0.4 * i, 1.0)]) for i, (x, y, r) in enumerate(((0.18, 0.55, -0.2), (0.50, 0.46, 0.12), (0.80, 0.60, 0.22)))]
s("vila", 0, voa + [pilha(0.46, 0.26, 0.94)], None, [("FRONT PAGE NEWS", "CAPA DE JORNAL", None)])
s("vila", 1, [jornal(0.46, 0.76, 0.46, ("£100 REWARD", "RECOMPENSA £100"))], None, [("£100 REWARD", "100 LIBRAS DE RECOMPENSA", "pounds")])
s("vila", 0, [H("archie", 0.46, exp="pensativo"), interrog(0.26, 0.42, 0.09, "q1"), interrog(0.66, 0.34, 0.11, "q2"), interrog(0.78, 0.58, 0.08, "q3")])
s("vila", 1, [jornal(0.46, 0.78, 0.44, ("FOUL PLAY?", "CRIME?")), placa(0.52, 0.64, 0.28, {"en": "WRONG", "pt": "ERRADO"}, "#C0504D", acoes=[dict(faz="entra", jeito="pop", em=0.6, rel=True)])])
s("vila", 0, [H("reporter", 0.20, pose="acenando", exp="feliz")] + [jornal(x, 0.78, 0.18, m, id=f"m{i}", acoes=[dict(faz="entra", jeito="pop", em=0.8 * i)]) for i, (x, m) in enumerate(((0.42, ("ACCIDENT?", "ACIDENTE?")), (0.62, ("FOUL PLAY?", "CRIME?")), (0.82, ("STUNT?", "GOLPE?"))))])
s("morro", 0, fila_busca(5))
s("morro", 0, [folha(0.50, "12", 0.52, 0.16)] + fila_busca(6, pes=0.92, h=0.34), None, [("DEC 12", "12/12", None)])
s("morro", 0, fila_busca(6, pes=0.70, h=0.24, anda=0.08) + [H(f"f{i}", x, q, h=0.42, pes=0.96, passo=True, exp="pensativo", olhar="baixo", camada="topo", acoes=[dict(faz="move", para=(x + 0.07, 0.96), em=0.1, curva="linear")]) for i, (x, q) in enumerate(((0.16, "homem"), (0.44, "sayers"), (0.70, "homem2")))], P(x=0.90, boca="reta", sob=0.3), [("15,000 VOLUNTEERS", "15 MIL VOLUNTÁRIOS", "thousand")])
s("morro", 1, [CAO(0.24, 0.52)], P(x=0.74, ped=False, y=0.80, boca="o", sob=0.9, olhar="esq"))
s("morro", 0, [H("sayers", 0.32, olhar="dir", exp="pensativo", mao_d=[100, 40]), H("policial", 0.66, olhar="esq", exp="pensativo"), rota(0.49, 0.60, 0.17, 0.4, 2.5)])
s("morro", 0, fila_busca(7, pes=0.80, h=0.34, anda=0.12))
s("morro", 1, [jornal(0.30, 0.30, 0.10, id="folhinha", rot=0.5, acoes=[mv(0.55, 0.92, 0.1)])])
s("mesa", 0, [mesa(), carro(0.22, 0.20, 0.82), placa(0.46, 0.82, 0.22, {"en": "LIGHTS ON", "pt": "FARÓIS"}), placa(0.68, 0.82, 0.22, "15,000", "#4F9E5B", id="placa2")], P(boca="triste", sob=0.1))
s("morro", 0, [interrog(0.50, 0.45, 0.18, acoes=[mv(0.50, 0.32, 0.2)])])
s("morro", 1, [interrog(0.48, 0.55, 0.18, rot=0.0), rota(0.62, 0.50, 0.36, 1.0, 2.0)])
s("hotel", 0, [rota(0.46, 0.55, 0.56, 0.3, 3.5), placa(0.78, 0.93, 0.22, "HARROGATE")], None, [("200+ MILES NORTH", "320+ KM AO NORTE", "miles")])
s("hotel", 1, [sentada(0.46), jornal(0.46, 0.90, 0.28)])
# cap 3
s("hotel", 0, [placa(0.48, 0.38, 0.40, "SWAN HYDRO"), balcao(0.48, 0.34), H("hospede2", 0.16, olhar="dir", exp="feliz"), H("hospede", 0.82, olhar="esq", exp="feliz")])
s("hotel", 1, [registro(0.46, 0.84, 0.50)], None, [("MRS TERESA NEELE", "SRA. TERESA NEELE", "Teresa")])
s("hotel", 0, [H("agatha", 0.30, exp="feliz", olhar="dir"), H("hospede", 0.55, olhar="esq", exp="feliz"), H("hospede2", 0.76, olhar="esq")], None, [('"FROM CAPE TOWN"', '"DA CIDADE DO CABO"', "Cape")])
s("hotel", 0, [balcao(0.62, 0.30), H("agatha", 0.10, olhar="dir", exp="feliz", passo=True, acoes=[dict(faz="move", para=(0.44, 0.94), em=0.2, curva="linear")]), H("hospede", 0.80, olhar="esq", pose="acenando", exp="feliz")])
s("hotel", 0, [piano(0.62, 0.38), H("agatha", 0.28, exp="feliz", pose="comemorando"), nota(0, 0.42, 0.32), nota(1, 0.56, 0.26), nota(2, 0.70, 0.34)], P(boca="sorriso_torto", sob=0.9))
s("hotel", 1, [sentada(0.46, exp="pensativo"), jornal(0.46, 0.90, 0.30)])
s("hotel", 0, [H("hospede", 0.20, olhar="dir", exp="surpreso"), H("agatha", 0.52, exp="feliz"), H("hospede2", 0.82, olhar="esq", exp="surpreso"), jornal(0.20, 0.80, 0.14)])
s("hotel", 0, [mesa(0.48, 0.97, 0.50), H("hospede2", 0.18, olhar="dir", exp="feliz"), H("agatha", 0.48, exp="feliz"), H("hospede", 0.78, olhar="esq", exp="feliz")])
s("hotel", 1, [H("hospede", 0.46, exp="pensativo", pose="apontando")], P(boca="reta", sob=0.8))
s("hotel", 1, [H("banjoista", 0.44, exp="surpreso", olhar="dir", mao_e=[-150, 55], mao_d=[40, 95]), banjo(0.45, 0.76, 0.19)])
s("morro", 0, [H("hospede2", 0.58, olhar="dir", exp="pensativo"), H("policial", 0.80, olhar="esq"), placa(0.69, 0.27, 0.16, {"en": "POLICE", "pt": "POLÍCIA"})] + [H(f"busca{i}", 0.08 + 0.11 * i, q, h=0.30, pes=0.80, passo=True, olhar="baixo", acoes=[dict(faz="move", para=(0.12 + 0.11 * i, 0.80), em=0.1, curva="linear")]) for i, q in enumerate(("homem", "sayers", "homem2", "reporter"))])
s("mesa", 1, [mesa(), pasta(0.48, 0.50, a="HOTEL", b={"en": "GUEST", "pt": "HÓSPEDE"}, c={"en": "REGISTER", "pt": "REGISTRO"}, u=0.0, acoes=[muda("u", 3.0, 0.2, 2.0)])])
s("hotel", 1, [registro(0.46, 0.84, 0.55)])
s("hotel", 1, [registro(0.31, 0.82, 0.36), retrato(0.66, "NANCY NEELE", 0.20, 0.84)], P(x=0.89, boca="o", sob=1.2, infla=True))
# cap 4
s("hotel", 0, [rota(0.50, 0.55, 0.50, 0.1, 2.0), H("archie", 0.14, olhar="dir", passo=True, acoes=[dict(faz="move", para=(0.34, 0.94), em=0.5, curva="linear")])], None, [("DAY 11", "DIA 11", None)])
s("hotel", 0, [H("archie", 0.42, exp="pensativo", pose="bracos_cruzados"), balcao(0.74, 0.24)])
s("hotel", 0, [H("agatha", 0.28, exp="neutro", olhar="dir"), H("archie", 0.68, olhar="esq", exp="surpreso")])
s("hotel", 1, [H("agatha", 0.30, olhar="dir"), H("archie", 0.62, olhar="esq", exp="triste", pose="apontando"), interrog(0.30, 0.20, 0.08)])
s("hotel", 0, [H("agatha", 0.24, olhar="dir"), H("archie", 0.46, olhar="esq", exp="pensativo"), mesa(0.35, 0.98, 0.42), H("reporter", 0.72, olhar="esq"), H("reporter2", 0.88, olhar="esq")])
s("vila", 1, [O("pilha", "pilha_jornais_1926", 340, 0.46, 0.96, 0.36, manchete={"en": "FOUND!", "pt": "ACHADA!"}, acoes=[dict(faz="entra", jeito="pop", em=0.4)])])
s("hotel", 0, [H("archie", 0.36, olhar="dir", exp="triste"), H("reporter", 0.66, olhar="esq", mao_d=[60, 60])])
s("hotel", 0, [H("medico", 0.34, olhar="dir", exp="pensativo"), H("medico2", 0.64, olhar="esq", exp="pensativo"), O("pran", "prancheta_1926", 84, 0.34, 0.70, 0.07, centro=True), O("pran2", "prancheta_1926", 84, 0.64, 0.70, 0.07, centro=True)], None, [("LOSS OF MEMORY?", "PERDA DE MEMÓRIA?", None)])
s("mesa", 1, [mesa(), pasta(0.46, 0.46, rotulo={"en": "CASE CLOSED?", "pt": "CASO ENCERRADO?"}, a=ABAS["a"], u=1.0, acoes=[muda("u", 0.2, 0.5, 1.5)])], P(boca="reta", sob=0.1))
s("noite", 1, [mesa(), cartas(0.46, 0.50, acoes=[dict(faz="entra", jeito="pop", em=0.4)])])
s("noite", 1, [mesa(), cartas(0.46, 0.52, aberta=0, texto="DEAR|...")])
s("noite", 1, [mesa(), cartas(0.46, 0.58, aberta=1, texto="YORKSHIRE|...|SPA")])
s("hotel", 1, [cartas(0.30, 0.34, 0.86, aberta=1, texto="YORKSHIRE|SPA"), placa(0.64, 0.62, 0.30, "SWAN HYDRO")], P(x=0.89, boca="o", sob=1.2, estoura="found"), [("YORKSHIRE · SPA", "YORKSHIRE · SPA", "Yorkshire")])
s("vila", 0, [H("policial", 0.46, exp="neutro", pose="em_pe", olhar="baixo", mao_d=[50, 90]), mesa(0.46, 0.97, 0.46), cartas(0.46, 0.16, 0.82, n=1)])
s("morro", 0, [carro(0.74, 0.24, 0.93, farois=True), rota(0.40, 0.55, 0.52, 0.3, 3.0)])
s("hotel", 0, [registro(0.31, 0.82, 0.34), retrato(0.66, "NANCY NEELE", 0.18, 0.84, sobe=False)])
s("mesa", 0, [mesa(), cartas(0.22, 0.22, 0.82, n=1), registro(0.47, 0.82, 0.24), O("pran", "prancheta_1926", 84, 0.69, 0.73, 0.09, centro=True)], P(boca="sorriso_torto", sob=0.7))
# cap 5
s("mesa", 1, [mesa(), pasta(0.46, 0.50, **ABAS)])
s("mesa", 1, [mesa(), pasta(0.34, 0.40, incl=0, **ABAS), cartas(0.68, 0.18, 0.82, n=1, aberta=0, texto="YORKSHIRE|SPA")])
s("vila", 0, [H("deputado", 0.46, pose="apontando", exp="bravo"), balcao(0.46, 0.20, 0.97), jornal(0.70, 0.66, 0.14, ("HOAX!", "FARSA!"))])
s("mesa", 1, [mesa(), O("branco", "livro_branco", 500, 0.46, 0.84, 0.46), placa(0.80, 0.50, 0.18, {"en": "STUNT?", "pt": "GOLPE?"}, "#C0504D")], None, [("NOT A WORD", "NEM UMA PALAVRA", "skips")])
s("mesa", 1, [mesa(), pasta(0.32, 0.38, incl=2, **ABAS), registro(0.70, 0.82, 0.24)])
s("vila", 1, [retrato(0.32, "ARCHIE", 0.20, 0.84, sobe=False, id="r1"), retrato(0.62, "NANCY NEELE", 0.20, 0.84, sobe=False, id="r2"), folha(0.47, "28", 0.46, 0.10, ano="1928")], None, [("1928", "1928", None)])
s("mesa", 0, [mesa(), pasta(0.46, 0.44, incl=9, **ABAS)])
s("mesa", 0, [mesa(), pasta(0.34, 0.36, a=ABAS["a"], u=1.0), cartas(0.68, 0.18, 0.82, n=1, aberta=0, texto="YORKSHIRE|SPA")])
s("vila", 0, [H("agatha", 0.24, exp="feliz", olhar="dir", passo=True, acoes=[dict(faz="move", para=(0.38, 0.94), em=0.3, curva="linear")]), H("mallowan", 0.44, exp="feliz", passo=True, acoes=[dict(faz="move", para=(0.58, 0.94), em=0.3, curva="linear")]), pilha(0.80, 0.18)], None, [("1930", "1930", "thirty")])
s("hotel", 1, [piano(0.16, 0.26), jornal(0.46, 0.84, 0.24), mesa(0.46, 0.99, 0.46)], P(boca="sorriso_torto", sob=1.0, lupa=True))
s("mesa", 0, [mesa(), pasta(0.30, 0.34, u=0.0)], P(x=0.60, ped=False, y=0.80, boca="sorriso_torto", sob=0.9, olhar="dir", lupa=True), [("NEXT: THE MAN WHO SOLD THE EIFFEL TOWER", "A SEGUIR: O HOMEM QUE VENDEU A TORRE EIFFEL", None)])
assert len(S) == N, (len(S), N)

def tw(i, w):
    for x, st, d in L[i]["words"]:
        if x.strip(".,:;!?\"'").lower() == w.lower():
            return round(st, 2)
    return round(L[i]["start"] + L[i]["dur"] * 0.5, 2)

INI = [0.0] + [round(l["start"] - 0.1, 2) for l in L[1:]]
FIM = INI[1:] + [round(TM["total"], 2)]
cenas = []; sfx = []; ant = None; estourada = False
for i, (lug, close, els, pp, txt) in enumerate(S):
    tid, cap = trecho(i)[1:]
    nome, desc, cy, brilho = LUG[lug]
    c = Cam(1.35 if close else 1.0); c.cy = cy
    em, dur = INI[i], FIM[i] - INI[i]
    E = [f(c, em, dur) for f in els]
    if pp:
        forma = "pipoca" if estourada else None
        if pp["ped"]:
            E.append(O("pedestal", "pedestal_1926", 200, pp["x"], 0.985, 0.095)(c, em, dur))
        py = pp["y"]
        e = round(0.21 * 607.5 / 653 / c.z, 4); x, yb = c.mundo(pp["x"], py)
        pe = dict(id="pipo", tipo="pipo", x=x, y=round(yb - (200 if forma else 285) * e / 1920, 4), escala=e, olhar=pp["olhar"], camada="topo",
                  acessorio="chapeu_detetive", sobrancelha=pp["sob"], boca=pp["boca"], sombra_larg=2.3, acoes=[])
        if forma:
            pe["forma"] = forma
        if pp.get("infla"):
            pe["acoes"].append(dict(em=round(em + dur * 0.45, 2), faz="escala", para=round(e * 1.18, 4), dur=round(dur * 0.4, 2), curva="suave"))
        if pp.get("estoura"):
            tf = tw(i, pp["estoura"]); ts = tw(i, "spa")
            pe["acoes"] += [dict(em=round(ts, 2), faz="escala", para=round(e * 1.3, 4), dur=round(max(0.3, tf - ts), 2), curva="suave"), dict(em=round(tf + 0.05, 2), faz="estoura", som="estouro")]
            estourada = True
            sfx.append(["pop", round(tf + 0.05, 2), 0.35])
        E.append(pe)
        if pp.get("lupa"):
            E.append(O("lupa", "lupa_1926", 110, pp["x"] - 0.065, py - 0.05, 0.055, centro=True, acoes=[dict(faz="entra", jeito="pop", em=0.5, rel=True)])(c, em, dur))
    for k, (en, pt, w) in enumerate(txt):
        x, y = c.mundo(0.5, 0.14)
        t0 = round((tw(i, w) - 0.15) if w else em + 0.2, 2)
        n = max(len(en), len(pt))
        tam = min(46, int(1650 / (0.55 * n * 1.778)))
        E.append(dict(id=f"txt{k}", tipo="texto", x=x, y=y, texto={"en": en, "pt": pt}, tam=round(tam / c.z), cor="#FFD23F", pode_sobrepor=True,
                      acoes=[dict(em=t0, faz="entra", jeito="pop")]))
        sfx.append(["pop", t0, 0.18])
    mudou = lug != ant
    d = dict(em=em, cenario="chapado" if i else "rua", luz="dia", paleta="mostarda", lugar=nome, liga_com=R["lines"][i].get("shot", "")[:140], mundo="coluna", cap=cap, trecho=tid,
             zoom=c.z, cx=0.5, cy=c.cy, deriva=0.0, texto_pagina="", popup_t=round(em, 2) if mudou else -3.0, brilho=brilho, elementos=E)
    d["lugar"] = nome
    if i % 2 == 0 and not (pp and pp.get("estoura")):     # zoom lento alternado (LN2: sempre ha movimento)
        d["acoes"] = [dict(em=em, faz="zoom", para=round(c.z * 1.06, 3), dur=round(dur, 2))]
    cenas.append(d)
    if mudou:
        sfx.append(["pagina", em, 0.28])
    elif i % 3 == 0:
        sfx.append(["papel", round(em + 0.05, 2), 0.2])
    ant = lug
cfg = dict(formato="16:9", estilo="livro_popup", paleta="mostarda", musica=None, musica_inicio=0, whoosh_nos_cortes=False, volume_whoosh=0.12, cauda=0.0,
           silencios=[], sombra_contato=True, cenas=cenas, sfx=sfx)
json.dump(cfg, open(f"{HERE}/cenas.json", "w"), ensure_ascii=False)
print("cenas.json ok:", len(cenas), "cenas", round(TM["total"], 1), "s")

# 10/12 correção do QA-Claude: mala e carteira ao lado do carro quando a fala as cita
import json as _j, os as _o
_p=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'cenas.json');_d=_j.load(open(_p))
for _c in _d['cenas']:
    for _e in _c['elementos']:
        if _e['tipo']=='carro_1926' and _e.get('casaco'): _e['mala']=True
_j.dump(_d,open(_p,'w'),ensure_ascii=False)
