"""cenas.json do 2026-12-08_H (Amundsen e o suor que congela, papel_recortado + lugar novo `polo` de kit2d/estilos/papel_polo.py):
polo (platô, variantes dia/noite/amanhecer/outubro/nublado/polo) + painel da academia (rua) + painel dourado do Artico.
Derivado de decupagem.json: T1..T14 = cenas com os mesmos cortes por fala, REANCORADOS no timing.json EN real.
Posicoes de elementos = TELA da camera de cada trecho (como a decupagem); alturas: regua da decupagem (kit/decupagem.altura_px)."""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar
import estilos.papel_polo as PP
import decupagem as D

PR = carregar("papel_recortado")
TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]

MC.LUGARES["polo"] = dict(cenario="chapado", luz="dia", paleta="mostarda", extras={}, chao_y=1152,
                          descricao="platô polar de papel recortado", superficies={"piso": 0})
m = Molde("polo", TM)
m.BASE.update({k: v[0] for k, v in PR.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin


def LUG(v, extra=""):
    return f"polo: {v} - platô polar de papel recortado, camadas branco e azul-gelo, sastrugi em festão, horizonte baixo {extra}".strip()


L_RUA = "rua: rua americana de inverno de papel recortado, janeiro, neve, poste aceso, porta de academia sem logo"


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    kw.setdefault("tam", 66)
    kw.setdefault("cor", "#FFD23F")
    return m.texto(c, id, s, sx, sy, em, **kw)


def tc(c0, c1, k, em):
    """Camera de ancoragem dos textos numa cena com camera em movimento (os textos sao do MUNDO): interpolada a meio caminho entre a entrada do texto e o fim da cena."""
    if c1 is None:
        return c0
    f = max(0.0, min(1.0, ((em + FIMS[k]) / 2 - INI[k]) / (FIMS[k] - INI[k])))
    return m.cam(round(c0.z + (c1.z - c0.z) * f, 4), round(c0.cx + (c1.cx - c0.cx) * f, 4), round(c0.cy + (c1.cy - c0.cy) * f, 4))


def hum(c, id, sx, sy, esc, plano="frente", acoes=None, **kw):
    return m.humano(c, id, sx, sy, D.escala_motor(esc, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, sx, sy, plano="frente", acoes=None, forma=None, olhar="esq", **kw):
    kw.setdefault("sombra_larg", 2.3)
    kw.setdefault("acessorio", "gorro_lofi")
    return m.pipo(c, sx, sy, D.escala_motor(0.244, plano, "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


def obj(c, id, tipo, sx, sy, esc, nativo, plano="frente", lay=None, **kw):
    """Objeto apoiado: `esc` = escala da decupagem (regua; 1,0 = adulto 537,6 px), `nativo` = altura do desenho em px."""
    alt = D.altura_px(esc, plano)
    kw.setdefault("sombra", True)
    return m.obj(c, id, tipo, sx, sy, alt / nativo * c.z, plano=lay or ("frente" if plano == "frente" else "fundo"), sobre="piso", **kw)


def flut(c, id, tipo, sx, sy, esc, nativo, plano="frente", motivo="pendurado/no ar", lay="frente", **kw):
    alt = D.altura_px(esc, plano)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, alt / nativo * c.z, plano=lay, parede=True, flutua=motivo, **kw)


def cao(c, id, sx, sy, pose="sentado", plano="meio", esc=0.3, acoes=None, cor="#9AA3AF", cor2="#F1F4F8", **kw):
    alt = D.altura_px(esc, plano)
    return m.obj(c, id, "bicho", sx, sy, alt / 250.0 * c.z, plano="fundo", sobre="piso", especie="cachorro", pose=pose, cor=cor, cor2=cor2, acoes=acoes or [], **kw)


def treme(t0, t1, passo=0.2, forca=0.008):
    return [dict(em=round(t0 + i * passo, 2), faz="treme", dur=0.16, forca=forca) for i in range(int(max(0, t1 - t0) / passo))]


# ------------------------------------------------------------------ elenco (roupas da decupagem)
EXP = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#5E6F8C", calca="#3A4254", sapato="#2B2B3A", manga="longa", barba="cheia")
EXP_R = dict(EXP, roupa="#B98A5A")
AMU = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#B98A5A", calca="#6B5440", sapato="#2B2B3A", manga="longa", barba="cavanhaque", nariz="adunco")
AMUJ = dict(idade="adulto", cabelo="curto", cabelo_cor="loiro", pele="clara", roupa="#3B3F55", calca="#2B2F40", sapato="#2B2B3A", manga="longa")
NET = dict(idade="adulto", cabelo="curto", cabelo_cor="preto", pele="media", roupa="#A9774A", calca="#7A5A3A", sapato="#4A3626", manga="longa")
ACAD = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho_escuro" if False else "castanho", pele="morena", roupa="#8A8F98", calca="#2B3350", sapato="#E8E8EE", manga="longa")

# ------------------------------------------------------------------ marcos (tempos reais do timing EN)
B = [0.0] + [round(lin(i) - 0.04, 2) for i in range(1, 13)]
B.insert(11, round(tw(10, "but") - 0.04, 2))      # T11 | T12 dentro da linha 10
# B: [0, T2, T3, T4, T5, T6, T7, T8, T9, T10, T11, T12(but), T13, T14]
T2I, T3I, T4I, T5I, T6I, T7I, T8I, T9I, T10I, T11I, T12I, T13I, T14I = B[1:14]
INI = [0.0, T2I, T3I, T4I, T5I, T6I, T7I, T8I, T9I, T10I, T11I, T12I, T13I, T14I]
FIMS = INI[1:] + [FIM]


def dur(k):
    return round(FIMS[k] - INI[k], 2)


# ------------------------------------------------------------------ T1 (QUADRO 0): cachecol com crosta, Amundsen limpo ao fundo
def quadro0(c, t0, exp_acoes=None, pipo_acoes=None, ptxt=True):
    caes = [cao(c, f"cao{i}", 0.865 + 0.07 * i, 0.80, "sentado", "meio") for i in range(2)]
    fundo = [obj(c, "treno", "treno", 0.70, 0.86, 0.32, 190, "frente", lay="fundo")]
    am = hum(c, "amundsen", 0.14, 0.80, 1.0, "meio", [], pose="em_pe", expressao="neutro", olhar="esq", **AMU)
    ex = hum(c, "explorador", 0.42, 0.86, 1.0, "frente", exp_acoes or [], pose="em_pe", expressao="surpreso", olhar="baixo", mao_e=(-38, 10), mao_d=(38, 10), mao_tipo="segura", **EXP)
    es = D.escala_motor(1.0, "frente", "humano") * c.z
    sc = flut(c, "cachecol", "cachecol_gelo", 0.42, 0.86 - 440 * es / 1920, 0.15, 120, "frente", "cachecol no pescoço do explorador", gelo=1.0, lay="frente")
    pp = pipo(c, 0.70, 0.745, "frente", pipo_acoes or [], olhar="esq", sobrancelha=0.9, boca="o", flutua="em cima da lona do trenó")
    return fundo + caes + [am], [ex], [sc, pp]


CZ1 = 1.3
c = m.cam(CZ1, 0.5, 0.5)
fundo, pers, fr = quadro0(c, 0, exp_acoes=treme(0.3, 3.4, 0.4, 0.004), pipo_acoes=treme(0.2, 3.4, 0.22, 0.01))
tx = [T(c, "t_frio", {"en": "NOT THE COLD", "pt": "NÃO É O FRIO"}, 0.5, 0.15, 0.0, tam=70),
      T(c, "t_data", {"en": "DEC 14, 1911", "pt": "14/12/1911"}, 0.26, 0.41, 0.0, tam=44, cor="#FFFFFF")]
m.cena(0, c, "T1 The cold won't get you out here. Your sweat will. (QUADRO 0: explorador de parka cinza-azulada puxa o cachecol vermelho e ve a CROSTA BRANCA de suor congelado sob o queixo; Amundsen de parka de rena limpa ao fundo; trenó e caes; Pipo tremendo na lona)",
       fundo=fundo, personagem=pers, frente=fr, textos=tx, lugar=LUG("dia", "(sol baixo à esquerda)"))

# ------------------------------------------------------------------ T2: esquiando, 4 trenós, 52 cães (pan)
c = m.cam(1.0, 0.4, 0.5)
t_52 = tw(1, "fifty-two")
caes = [cao(c, f"cao{i}", 0.27 + 0.05 * i, 0.74, "parado", "meio", anda=True) for i in range(5)]
fundo = [flut(c, "treno_f1", "treno", 0.80, 0.62, 0.32, 190, "fundo", "trenó distante no horizonte", lay="fundo", sombra=False),
         flut(c, "treno_f2", "treno", 0.92, 0.615, 0.32, 190, "fundo", "trenó distante no horizonte", lay="fundo", sombra=False),
         flut(c, "treno_f3", "treno", 1.04, 0.61, 0.32, 190, "fundo", "trenó distante no horizonte", lay="fundo", sombra=False)] + caes
am = hum(c, "amundsen", 0.10, 0.86, 1.0, "frente", [dict(em=T2I, faz="move", para=list(c.mundo(0.15, 0.86)), dur=dur(1), curva="linear")], pose="apontando", aponta_para=[-0.9, -0.05], expressao="neutro", olhar="esq", **AMU)
ex = hum(c, "explorador", 0.80, 0.86, 1.0, "frente", [dict(em=T2I, faz="move", para=list(c.mundo(0.88, 0.86)), dur=dur(1), curva="linear")], pose="correndo", expressao="esforco", olhar="esq", **EXP)
tr = obj(c, "treno", "treno", 0.66, 0.78, 0.32, 190, "meio", lay="fundo")
pp = pipo(c, 0.66, 0.675, "frente", [], olhar="camera", sobrancelha=0.9, boca="sorriso", flutua="sentada no trenó do meio")
tx = [T(tc(c, m.cam(1.0, 0.6, 0.5), 1, T2I + 0.3), "t_52", {"en": "52 DOGS · 4 SLEDS", "pt": "52 CÃES · 4 TRENÓS"}, 0.5, 0.15, T2I + 0.3, tam=60, som="pop2")]
m.cena(T2I, c, "T2 So it's nineteen eleven, you're skiing to the South Pole with Amundsen: four sleds, fifty-two dogs. (platô: Amundsen na frente apontando o sul, o explorador esquia atras, cães puxando o trenó, 3 trenós pequenos no horizonte; Pipo no trenó segurando o gorro)",
       fundo=fundo + [tr], personagem=[am, ex], frente=[pp], textos=tx, lugar=LUG("dia", "(céu azul-gelo)"),
       acoes=[dict(em=T2I, faz="pan", para=[0.6, 0.5], dur=dur(1))])

# ------------------------------------------------------------------ T3: noite de setembro, -60 F, termometro cai
c = m.cam(1.3, 0.5, 0.57)
t_below = tw(2, "below"); t_frost = tw(2, "frostbitten")
fundo = [cao(c, "cao0", 0.20, 0.80, "sentado", "frente", 0.3, acoes=treme(T3I, T4I, 0.22, 0.006)), cao(c, "cao1", 0.30, 0.82, "sentado", "frente", 0.3, acoes=treme(T3I + 0.1, T4I, 0.22, 0.006)),
         obj(c, "termo", "termometro", 0.82, 0.8, 0.5, 320, "frente", lay="fundo", nivel=1.0, acoes=[dict(em=tw(2, "sixty") - 0.2, faz="muda", prop="nivel", para=0.04, dur=1.6, curva="suave")])]
ex = hum(c, "explorador", 0.5, 0.86, 1.0, "frente", treme(T3I, T4I, 0.2, 0.006), pose="bracos_cruzados", expressao="esforco", olhar="baixo", **EXP)
pp = pipo(c, 0.80, 0.92, "frente", treme(T3I, T4I, 0.18, 0.012), olhar="esq", sobrancelha=0.9, boca="o")
C3 = m.cam(1.4, 0.5, 0.6)
tx = [T(tc(c, C3, 2, tw(2, "sixty")), "t_60", {"en": "-60°F", "pt": "-51°C"}, 0.5, 0.16, tw(2, "sixty"), tam=84, som="pop2", extra={"sub": {"en": "-51°C", "pt": ""}}),
      T(tc(c, C3, 2, T3I), "t_set", {"en": "SEPT 1911", "pt": "SET 1911"}, 0.26, 0.41, T3I, tam=44, cor="#FFFFFF")]
m.cena(T3I, c, "T3 But it's his second try. In September it hit sixty below, and his men got frostbitten feet. (noite de setembro azul-escuro, tiras de neve ao vento; o explorador esfrega as botas tremendo, cães enrolados; termômetro de papel com o mercúrio caindo; Pipo abraçada ao termômetro)",
       fundo=fundo, personagem=[ex], frente=[pp], textos=tx, lugar=LUG("noite", "(neve soprando, sem lua)"),
       acoes=[dict(em=T3I, faz="zoom", para=1.4, dur=dur(2)), dict(em=T3I, faz="pan", para=[0.5, 0.6], dur=dur(2))])

# ------------------------------------------------------------------ T4: amanhecer, voltam para a cabana, calendario SET->OUT
c = m.cam(1.0, 0.6, 0.5)
fundo = [obj(c, "cabana", "cabana", 0.18, 0.62, 0.6, 200, "fundo", lay="fundo", sombra=False),
         cao(c, "cao0", 0.40, 0.80, "parado", "meio", anda=True), cao(c, "cao1", 0.34, 0.80, "parado", "meio", anda=True),
         obj(c, "treno", "treno", 0.55, 0.80, 0.32, 190, "meio", lay="fundo")]
cal = flut(c, "calendario", "calendario_polo", 0.82, 0.62, 0.465, 340, "frente", "calendário de papel no ar", u=0.0,
           acoes=[dict(em=T4I + 0.5, faz="muda", prop="u", para=1.0, dur=1.7, curva="suave")])
pp = pipo(c, 0.70, 0.92, "frente", [dict(em=T4I + 1.4, faz="muda", prop="olhar", para="dir", dur=0.2)], olhar="esq", sobrancelha=0.4, boca="sorriso")
m.cena(T4I, c, "T4 So they turned back and waited for spring. (amanhecer frio lilás: trenó e cães voltam para a cabana ao fundo, fumaça na chaminé; calendário de papel com as folhas voando SET -> OUT; Pipo acena tchau)",
       fundo=fundo, personagem=[], frente=[cal, pp], lugar=LUG("amanhecer", "(céu lilás-claro)"),
       acoes=[dict(em=T4I, faz="pan", para=[0.4, 0.5], dur=dur(3))], personagem_vazio="o trecho é de paisagem: o rosto humano esta nos trechos vizinhos")

# ------------------------------------------------------------------ T5: outubro, empurrando o trenó
c = m.cam(1.3, 0.45, 0.55)
t_warm = tw(4, "warm")
fundo = [obj(c, "treno", "treno", 0.68, 0.86, 0.32, 190, "frente", lay="fundo")]
ex = hum(c, "explorador", 0.42, 0.86, 1.0, "frente", [dict(em=T5I, faz="muda", prop="expressao", para="esforco", dur=0.3)], pose="em_pe", expressao="esforco", olhar="dir", inclina=0.22, **EXP)
pp = pipo(c, 0.88, 0.92, "frente", [dict(em=T5I + 1.5, faz="muda", prop="inclina", para=10, dur=0.5)], olhar="esq", sobrancelha=0.4, boca="o")
C5 = m.cam(1.3, 0.55, 0.55)
tx = [T(tc(c, C5, 4, T5I), "t_h1", {"en": "OCT 1911 · HOUR 1", "pt": "OUT 1911 · HORA 1"}, 0.26, 0.41, T5I, tam=44, cor="#FFFFFF", sai=T5I + 2.6),
      T(tc(c, C5, 4, T5I + 2.6), "t_h3", {"en": "HOUR 3", "pt": "HORA 3"}, 0.26, 0.41, T5I + 2.6, tam=44, cor="#FFFFFF")]
m.cena(T5I, c, "T5 Now it's October. You ski, you push the sled, and you start to feel warm. (outubro, sol alto: o explorador empurra o trenó com o ombro, bochechas rosadas; Pipo empurra do outro lado e fica rosa)",
       fundo=fundo, personagem=[ex], frente=[pp], textos=tx, lugar=LUG("outubro", "(subida suave, sol mais alto)"),
       acoes=[dict(em=T5I, faz="pan", para=[0.55, 0.55], dur=dur(4))])

# ------------------------------------------------------------------ T6: warm = sweat (close, zoom)
c = m.cam(1.5, 0.45, 0.55)
ex = hum(c, "explorador", 0.42, 0.9, 1.0, "frente", [dict(em=T6I + 0.3, faz="muda", prop="suor", para=True, dur=0.1)], pose="mao_na_cintura", expressao="ofegante", olhar="camera", **EXP)
pp = pipo(c, 0.85, 0.94, "frente", [dict(em=T6I + 1.2, faz="muda", prop="olhar", para="esq", dur=0.2)], olhar="esq", sobrancelha=0.3, boca="triste")
C6 = m.cam(1.65, 0.45, 0.56)
tx = [T(tc(c, C6, 5, T6I + 0.4), "t_warm", {"en": "WARM = SWEAT", "pt": "CALOR = SUOR"}, 0.5, 0.16, T6I + 0.4, tam=70, som="pop2"),
      T(tc(c, C6, 5, T6I), "t_h4", {"en": "HOUR 4", "pt": "HORA 4"}, 0.26, 0.41, T6I, tam=44, cor="#FFFFFF")]
m.cena(T6I, c, "T6 But warm is the trap. Warm means sweat, and sweat soaks your clothes from the inside. (close: o explorador ofegante, suado, mão na lombar; Pipo cheira o pé dele e recua tapando o nariz)",
       fundo=[], personagem=[ex], frente=[pp], textos=tx, lugar=LUG("outubro", "(dia claro)"),
       acoes=[dict(em=T6I, faz="zoom", para=1.65, dur=dur(5)), dict(em=T6I, faz="pan", para=[0.45, 0.56], dur=dur(5))])

# ------------------------------------------------------------------ T7: nuvem cobre o sol, a camada molhada congela
c = m.cam(1.8, 0.45, 0.6)
t_freeze = tw(6, "freeze")
fundo = [obj(c, "treno", "treno", 0.8, 0.86, 0.32, 190, "frente", lay="fundo")]
ex = hum(c, "explorador", 0.42, 0.9, 1.0, "frente", treme(T7I, T8I, 0.2, 0.006), pose="bracos_cruzados", expressao="nervoso", olhar="baixo", **EXP)
es = D.escala_motor(1.0, "frente", "humano") * c.z
sc = flut(c, "cachecol", "cachecol_gelo", 0.42, 0.9 - 440 * es / 1920, 0.15, 120, "frente", "cachecol no pescoço", gelo=0.0,
          acoes=[dict(em=T7I + 0.4, faz="muda", prop="gelo", para=1.0, dur=2.2, curva="suave")])
pp = pipo(c, 0.8, 0.70, "frente", [dict(em=T7I + 0.6, faz="muda", prop="olhar", para="cima", dur=0.3)], olhar="esq", sobrancelha=1.0, boca="o", flutua="em cima do trenó")
tx = [T(c, "t_frz", {"en": "FREEZING ON YOUR SKIN", "pt": "CONGELANDO NA PELE"}, 0.5, 0.15, T7I + 0.3, tam=52, som="pop2")]
m.cena(T7I, c, "T7 So the second you stop, that wet layer starts to freeze. (nuvem cobre o sol, luz azul e fria; o explorador parado, ombros subindo, cachecol com crosta de gelo crescendo; Pipo no trenó olhando para cima)",
       fundo=fundo, personagem=[ex], frente=[sc, pp], textos=tx, lugar=LUG("nublado", "(nuvem cobre o sol, luz azul fria)"))

# ------------------------------------------------------------------ T8: painel da academia, Chicago em janeiro
c = m.cam(1.3, 0.5, 0.5)
t_hund = tw(7, "hundred")
fundo = [obj(c, "porta", "porta_academia", 0.25, 0.86, 1.25, 670, "frente", lay="fundo", sombra=False)]
ca = hum(c, "cara_academia", 0.55, 0.86, 1.0, "frente", [dict(em=T8I + 0.7, faz="muda", prop="expressao", para="surpreso", dur=0.2)] + treme(T8I + 0.8, T9I, 0.2, 0.007),
         pose="bracos_cruzados", expressao="neutro", olhar="camera", **ACAD)
pp = pipo(c, 0.88, 0.92, "frente", treme(T8I + 0.8, T9I, 0.2, 0.012), olhar="esq", sobrancelha=0.9, boca="sorriso")
tx = [T(c, "t_x100", {"en": "x100", "pt": "x100"}, 0.5, 0.15, T8I + 1.6, tam=84, som="pop2")]
m.cena(T8I, c, "T8 Like leaving the gym in a soaked hoodie in a Chicago January. Times a hundred. (painel: rua americana de inverno em papel, porta de academia aberta com luz quente; o rapaz de moletom ensopado sai e congela no meio do passo, ombros até as orelhas; Pipo ri e treme na calçada)",
       fundo=fundo, personagem=[ca], frente=[pp], textos=tx, lugar=L_RUA, cenario_painel="rua")

# ------------------------------------------------------------------ T9: molhado = sem protecao
c = m.cam(1.3, 0.5, 0.5)
t_noth = tw(8, "nothing")
ex = hum(c, "explorador", 0.42, 0.86, 1.0, "frente", treme(T9I, T10I, 0.22, 0.005), pose="bracos_cruzados", expressao="triste", olhar="dir", **EXP)
med = flut(c, "medidor", "medidor_polo", 0.66, 0.5, 0.3, 170, "frente", "medidor de calor de papel no ar ao lado do peito", nivel=1.0,
           acoes=[dict(em=T9I + 0.4, faz="muda", prop="nivel", para=0.0, dur=T10I - T9I - 0.9, curva="suave")])
pp = pipo(c, 0.82, 0.92, "frente", [dict(em=T9I + 0.5, faz="muda", prop="inclina", para=-6, dur=1.5)], olhar="esq", sobrancelha=0.1, boca="triste")
tx = [T(c, "t_wet", {"en": "WET = NO INSULATION", "pt": "MOLHADO = SEM PROTEÇÃO"}, 0.5, 0.15, T9I + 0.2, tam=54, som="pop2")]
m.cena(T9I, c, "T9 Because wet clothes lose heat almost like wearing nothing. (luz azul fria: o explorador abraça o próprio corpo, triste; medidor de calor de papel ao lado do peito com o ponteiro caindo até VAZIO; Pipo murcha)",
       fundo=[], personagem=[ex], frente=[med, pp], textos=tx, lugar=LUG("polo", "(luz azul e fria)"))

# ------------------------------------------------------------------ T10: memória no Ártico (painel dourado)
c = m.cam(1.3, 0.5, 0.55)
net = hum(c, "netsilik", 0.30, 0.86, 1.0, "frente", [], pose="mao_na_cintura", expressao="feliz", olhar="dir", **NET)
amj = hum(c, "amundsen_jovem", 0.65, 0.86, 1.0, "frente", [], pose="em_pe", expressao="surpreso", olhar="esq", **AMUJ)
pp = pipo(c, 0.90, 0.92, "frente", [], olhar="esq", sobrancelha=0.5, boca="sorriso", segura="lapis")
m.cena(T10I, c, "T10 But Amundsen had learned a trick from the Netsilik Inuit, years earlier. (painel de lembrança com borda dourada, luz dourada, casas de neve ao fundo: o homem netsilik mostra a parka FOLGADA abrindo a gola; o jovem Amundsen anota num caderninho; Pipo anota também)",
       fundo=[], personagem=[net, amj], frente=[pp], lugar=LUG("artico", "(painel de lembrança, luz dourada)"))

# ------------------------------------------------------------------ T11: pele de rena folgada, Pipo infla
c = m.cam(1.3, 0.45, 0.55)
t_hold = tw(10, "holds")
ex = hum(c, "explorador", 0.42, 0.86, 1.0, "frente", [], pose="comemorando", expressao="feliz", olhar="camera", **EXP_R)
PIPO_E = D.escala_motor(0.244, "frente", "pipo")
pp = pipo(c, 0.82, 0.92, "frente", [dict(em=T11I, faz="escala", para=round(PIPO_E * c.z * 1.25 / c.z, 4), dur=T12I - T11I, curva="suave")], olhar="esq", sobrancelha=1.0, boca="o")
m.cena(T11I, c, "T11 Loose reindeer fur. It holds the heat in, (sol volta, luz quente: o explorador veste a parka de pele de rena folgada, braços abertos, começa a sorrir; Pipo INFLA, prestes a estourar)",
       fundo=[], personagem=[ex], frente=[pp], lugar=LUG("outubro", "(sol volta a sair, luz quente)"),
       acoes=[dict(em=T11I, faz="zoom", para=1.5, dur=dur(10)), dict(em=T11I, faz="pan", para=[0.5, 0.58], dur=dur(10))])

# ------------------------------------------------------------------ T12: PICO: estoura em "lets the sweat out"
c = m.cam(1.5, 0.5, 0.58)
t_lets = tw(10, "lets"); t_out = tw(10, "out")
ex = hum(c, "explorador", 0.42, 0.86, 1.0, "frente", [], pose="em_pe", mao_d=(34, -6), mao_tipo="segura", expressao="feliz", olhar="baixo", **EXP_R)
es = D.escala_motor(1.0, "frente", "humano") * c.z
vap = flut(c, "vapor", "vapor_gola", 0.42, 0.86 - 420 * es / 1920, 0.4, 260, "frente", "vapor saindo pela gola", u=0.0,
           acoes=[dict(em=t_lets - 0.3, faz="muda", prop="u", para=1.0, dur=0.6)])
pp = pipo(c, 0.82, 0.92, "frente", [dict(em=t_lets + 0.1, faz="estoura", som="estouro")], olhar="camera", sobrancelha=1.2, boca="o")
tx = [T(c, "t_out", {"en": "LOOSE FUR LETS IT OUT", "pt": "PELE FOLGADA DEIXA SAIR"}, 0.5, 0.15, T12I + 0.2, tam=48, som="pop2")]
m.cena(T12I, c, "T12 but it lets the sweat out before it freezes. (PICO: o explorador abre a gola e sopros de vapor saem e viram cristais no ar, longe da pele; a Pipo ESTOURA espiga -> pipoca com confete de neve)",
       fundo=[], personagem=[ex], frente=[vap, pp], textos=tx, lugar=LUG("outubro", "(luz quente, confete de neve de papel)"))

# ------------------------------------------------------------------ T13: bandeira no Polo Sul
c = m.cam(1.0, 0.5, 0.5)
t_flag = tw(11, "flag")
fundo = [obj(c, "barraca", "barraca", 0.62, 0.78, 0.55, 300, "meio", lay="fundo"),
         cao(c, "cao0", 0.80, 0.82, "sentado", "meio"), cao(c, "cao1", 0.88, 0.82, "sentado", "meio")]
am = hum(c, "amundsen", 0.27, 0.86, 1.0, "frente", [], pose="em_pe", expressao="feliz", olhar="dir", mao_e=(105, 10), mao_d=(112, 60), mao_tipo="segura", **AMU)
ex = hum(c, "explorador", 0.52, 0.86, 1.0, "frente", [], pose="comemorando", expressao="gargalhada", olhar="dir", **EXP_R)
bd = obj(c, "bandeira", "bandeira", 0.38, 0.84, 0.9, 520, "frente", lay="fundo", sombra=False, ondula=1.0)
pp = pipo(c, 0.78, 0.93, "frente", [dict(em=T13I + 0.4 + i * 0.7, faz="pula", altura=0.035, som=None) for i in range(6)], forma="pipoca", olhar="esq", sobrancelha=1.0, boca="sorriso")
C13 = m.cam(1.2, 0.5, 0.55)
tx = [T(tc(c, C13, 12, T13I + 0.6), "t_dec", {"en": "DEC 14, 1911 · 3 PM", "pt": "14/12/1911 · 15h"}, 0.5, 0.17, T13I + 0.6, tam=54, som="pop2")]
m.cena(T13I, c, "T13 So on December fourteenth, nineteen eleven, at three p.m., his team planted a flag at the South Pole. (platô liso, barraca e bandeira: Amundsen finca o mastro, o explorador de braços para o alto, cães deitados; Pipo pipoca pulando de alegria)",
       fundo=fundo + [bd], personagem=[am, ex], frente=[pp], textos=tx, lugar=LUG("polo", "(plano e liso, tarde clara, sol baixo)"),
       acoes=[dict(em=T13I, faz="zoom", para=1.2, dur=dur(12)), dict(em=T13I, faz="pan", para=[0.5, 0.55], dur=dur(12))])

# ------------------------------------------------------------------ T14 = QUADRO 0 de novo (loop): pergunta na tela
c = m.cam(CZ1, 0.5, 0.5)
fundo, pers, fr = quadro0(c, T14I, pipo_acoes=[dict(em=T14I + 0.3, faz="muda", prop="boca", para="o", dur=0.1)])
pp = fr[1]
pp["forma"] = "pipoca"
fr[1]["sobrancelha"] = 0.6
tx = [T(c, "t_final", {"en": "How long would you last?", "pt": "Quanto tempo você aguentaria?"}, 0.5, 0.15, T14I + 0.2, tam=54, som="pop2")]
m.cena(T14I, c, "T14 How long would you last? Hint: (volta ao quadro 0 igual: explorador olhando o cachecol com crosta, Amundsen limpo, trenó e cães; a Pipo pipoca na lona afrouxa o pescoço e dá de ombros; pergunta na tela; corte seco para o T1)",
       fundo=fundo, personagem=pers, frente=fr, textos=tx, lugar=LUG("dia", "(sol baixo à esquerda, igual ao T1)"))

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
cortes = INI[1:]
sfx = [[W_, round(t_ - 0.12, 2), 0.18] for t_ in cortes]
sfx += [[A + "pop-sounds/pop3.ogg", round(t_, 2), 0.22] for t_ in (0.0, T2I + 0.3, T6I + 0.4, T7I + 0.3, T9I + 0.2, T12I + 0.2, T13I + 0.6, T14I + 0.2)]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="papel_recortado", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
