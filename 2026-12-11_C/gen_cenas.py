"""cenas.json do 2026-12-11_C (cranberry quica), estilo isometrico_lofi. Derivado de decupagem.json (T1..T7), reancorado no
timing.json EN real. Elementos novos: kit2d/estilos/lofi_cranberry.py (lugar escada + objetos cr_*). Posicoes em px de MUNDO."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import isometrico_lofi  # noqa: F401 (importar antes do lofi_lugares)
from estilos import lofi_lugares as LL
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0
MC.LUGARES["lofi_cranberry"] = dict(cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1000,
                                    descricao="mundo isometrico lofi", superficies={"piso": 0, "mesa": 0, "escada": 0})
m = Molde("lofi_cranberry", TM)
m.BASE.update({k: v[0] for k, v in LL.BASE_SOMBRA.items()})
tw = m.tw

INI = [0.0] + [round(m.lin(i) - 0.04, 2) for i in (1, 2, 3, 4, 5, 6)]
T1, T2, T3, T4, T5, T6, T7 = INI


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def cam(z, wx, wy):
    return m.cam(z, wx / PX, wy / PY)


def O(c, id, tipo, wx, wy, e=1.0, lay="fundo", **kw):
    """Objeto com o apoio em (wx, wy) de mundo; e = escala de mundo do desenho."""
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, e * c.z, plano=lay, parede=True, flutua="apoiado em " + id, sombra=False, **kw)


def T(c, id, s, sy, em, tam=76, **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, 0.5, sy, em, tam=tam, **kw)
    if em <= 0.01:
        d["acoes"] = []
    return d


def humano(c, id, wx, wy, plano="frente", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, D.escala_motor(1.0, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, wx, wy, forma=None, olhar="esq", acoes=None, sobre="piso", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, D.escala_motor(0.244, "frente", "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


MAYA = dict(idade="adulto", corpo="medio", cabelo="coque", cabelo_cor="castanho", pele="media", roupa="#2F6B4F", calca="#3B5A8C",
            sapato="#4A3A2A", avental="#FFF1D6", manga="longa")
WEBB = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#E8D6B0", calca="#5A4636",
            sapato="#3A2A20", jaqueta="#6B4526", chapeu_aba="#4A3524", barba="curta", perna_pau=-1, manga="longa")
COZ = "cozinha: cozinha a meia-noite, forno aceso, mesa com toalha vermelha"
ESC = "escada: escada de sotao de casa de fazenda de Nova Jersey, 1840, lampiao"

# cozinha (T1, T2, T7): mesmo enquadramento (zoom 1.3)
MAYA_P, PIPO_P, TIGELA = (545, 1520), (880, 1462), (898, 1056)
M_E = 0.8                                            # escala de motor do adulto (frente)


def mao(wx, wy, pes=MAYA_P, e=M_E):
    """Mundo -> coordenada local do humano (alvo de mao_d)."""
    return [round((wx - pes[0]) / e), round((wy - (pes[1] - 338 * e)) / e)]


def cozinha_cam():
    return cam(1.3, 677, 998)


# ------------------------------------------------------------------ T1 (quadro 0)
c = cozinha_cam()
fr = [O(c, "tigela", "cr_tigela", *TIGELA, 1.0)]
pers = [humano(c, "maya", *MAYA_P, expressao="surpreso", olhar="dir", mao_d=mao(700, 1170), mao_tipo="aberta", **MAYA),
        pipo(c, *PIPO_P, olhar="cima", sobrancelha=1.2, boca="o",
             acoes=[dict(em=0.05, faz="squash", forca=0.25), dict(em=0.7, faz="squash", forca=0.2), dict(em=tw(0, "drop"), faz="pula", altura=0.012, som=None)])]
quique = O(c, "cranberry_quique", "cr_quique", 690, 1500, 1.0, lay="frente", r=24,
           pontos=[[-0.1, -25, 250], [0.3, -5, 445], [0.75, 8, 0, 260], [1.55, 25, 0, 170], [2.25, 40, 0, 100], [2.83, 52, 0]])
m.cena(0, c, "T1 You don't squeeze a cranberry. You drop it (quadro 0: o cranberry quica do piso e passa pelo nariz da Maya; na tigela, um escuro e amassado)",
       fundo=fr, personagem=pers, frente=[quique], textos=[T(c, "t_drop", {"en": "SQUEEZE OR DROP?", "pt": "APERTAR OU SOLTAR?"}, 0.15, 0.0, tam=74)], lugar=COZ)

# ------------------------------------------------------------------ T2
c = cozinha_cam()
imp = [round(tw(1, "fresh") - 0.45, 2), round(tw(1, "ones") - 0.15, 2), round(tw(1, "like") - 0.12, 2), round(tw(1, "ball") + 0.05, 2)]
solta = round(imp[0] - 0.45, 2)
fr = [O(c, "tigela", "cr_tigela", *TIGELA, 1.0)]
pers = [humano(c, "maya", *MAYA_P, expressao="feliz", olhar="dir", mao_d=mao(690, 1185), mao_tipo="segura", **MAYA),
        pipo(c, *PIPO_P, olhar="esq", sobrancelha=0.9, boca="sorriso",
             acoes=[dict(em=i, faz="pula", altura=0.018, som=None) for i in imp[:3]])]
quique = O(c, "cranberry_fresco", "cr_quique", 700, 1500, 1.0, lay="frente", r=24,
           pontos=[[T2, 0, 312], [solta, 0, 312], [imp[0], 10, 0, 230], [imp[1], 40, 0, 150], [imp[2], 62, 0, 75], [imp[3], 78, 0, 22], [imp[3] + 0.25, 84, 0]])
m.cena(T2, c, "T2 So drop one: fresh ones bounce like a ball (Maya solta um vermelho da mao e ele quica tres vezes no ladrilho; Pipo acompanha)",
       fundo=fr, personagem=pers, frente=[quique], lugar=COZ)

# ------------------------------------------------------------------ T3 (close no piso)
c = cam(1.62, 880, 1260)
thud = round(tw(2, "thud"), 2)
pers = [pipo(c, 905, 1462, olhar="esq", sobrancelha=0.5, boca="triste", palpebra=0.45,
             acoes=[dict(em=round(thud + 0.15, 2), faz="muda", prop="aponta_para", para=[-1, 0.55], dur=0.01),
                    dict(em=round(thud + 0.4, 2), faz="treme", dur=0.35, forca=0.008)])]
mole = O(c, "cranberry_mole", "cr_baga", 842, 690, 1.0, lay="frente", r=26, mole=True, achata=0.0,
         acoes=[dict(em=round(thud - 0.66, 2), faz="move", para=[round(c.mundo(*at(c, 842, 1468))[0], 4), round(1468 / PY, 4)], dur=0.66, curva="linear"),
                dict(em=thud, faz="muda", prop="achata", para=1.0, dur=0.08)])
m.cena(T3, c, "T3 A soft one just goes thud (close no ladrilho: um escuro e murcho cai, achata e fica; a Pipo cutuca com nojo)",
       personagem=pers, frente=[mole], textos=[T(c, "t_fresh", {"en": "FRESH = BOUNCE", "pt": "FRESCO = QUICA"}, 0.17, round(tw(2, "goes"), 2), tam=84)], lugar=COZ,
       acoes=[dict(em=T3, faz="zoom", para=1.8, dur=T4 - T3)])

# ------------------------------------------------------------------ T4 (corte no tampo da mesa)
c = cam(1.8, 780, 950)
luz = [round(tw(3, "four"), 2), round(tw(3, "tiny"), 2), round(tw(3, "pockets"), 2), round(tw(3, "air"), 2)]
pop = round(luz[3] + 0.12, 2)
gig = O(c, "cranberry_corte", "cr_gigante", 738, 1088, 1.0, lay="frente", r=108, luz=luz)
pers = [pipo(c, 908, 1088, sobre="mesa", olhar="esq", sobrancelha=1.2, boca="o", palpebra=0.0, acoes=[dict(em=pop, faz="estoura", som="estouro")])]
m.cena(T4, c, "T4 But why? Inside, four tiny pockets of air (meio cranberry gigante na mesa, 4 bolsas acendem uma a uma; a Pipo estoura)",
       personagem=pers, frente=[gig], textos=[T(c, "t_pockets", {"en": "4 AIR POCKETS", "pt": "4 BOLSAS DE AR"}, 0.17, luz[0], tam=88)], lugar=COZ)

# ------------------------------------------------------------------ T5 (escada)
W_PES, W_E = (240, 770), 0.6
BARRIL, PIPO_E = (385, 772), (968, 1712)
c = cam(1.0, 540, 902)
dump = round(tw(4, "dumped"), 2)
webb = lambda expr, md: humano(c, "webb", *W_PES, plano="meio", expressao=expr, olhar="dir", mao_d=md, mao_tipo="segura", **WEBB)
barril = O(c, "barril", "cr_barril", *BARRIL, 1.0, lay="frente", tomba=0.0, acoes=[dict(em=round(dump - 0.15, 2), faz="muda", prop="tomba", para=1.0, dur=0.4)])
casc = O(c, "cranberries_caindo", "cr_cascata", 540, 1000, 1.0, lay="frente", t0=round(dump + 0.1, 2), n=11, passo=0.12, atraso_moles=0.6)
pers = [webb("esforco", mao(335, 640, W_PES, W_E)), pipo(c, *PIPO_E, forma="pipoca", olhar="cima", sobrancelha=0.9, boca="o")]
m.cena(T5, c, "T5 a farmer with a wooden leg dumped his berries down the stairs (Webb de perna de pau tomba o barril no alto; as frutas descem; Pipo embaixo)",
       personagem=pers, frente=[barril, casc], textos=[T(c, "t_nj", {"en": "NEW JERSEY, 1800s", "pt": "NOVA JERSEY, SÉC. 19"}, 0.13, T5 + 0.3, tam=68)], lugar=ESC,
       acoes=[dict(em=T5, faz="pan", para=[0.5, 0.497], dur=T6 - T5)])

# ------------------------------------------------------------------ T6
c = cam(1.0, 540, 998)
pega = round(T6 + 1.55, 2)
barril = O(c, "barril", "cr_barril", *BARRIL, 1.0, lay="frente", tomba=1.0)
moles = O(c, "cranberries_moles", "cr_cascata", 540, 1000, 1.0, lay="frente", t0=-9.0, n=0)
firmes = O(c, "cranberries_firmes", "cr_cascata", 540, 1000, 1.0, lay="frente", t0=round(T6 - 0.25, 2), n=9, passo=0.14, atraso_moles=99, pega=[pega, 905, 1668])
pers = [webb("surpreso", mao(335, 660, W_PES, W_E)),
        pipo(c, *PIPO_E, forma="pipoca", olhar="esq", sobrancelha=0.4, boca="sorriso", aponta_para=[-1, -0.25],
             acoes=[dict(em=pega, faz="pula", altura=0.006, som=None)])]
m.cena(T6, c, "T6 and only the firm ones bounced to the bottom (os vermelhos pulam degrau a degrau ate o chao, os moles ficam no alto; a Pipo apanha um)",
       personagem=pers, frente=[barril, moles, firmes], lugar=ESC)

# ------------------------------------------------------------------ T7
c = cozinha_cam()
BOOKS, POT = (722, 1092), (826, 1128)
t_sauce = tw(6, "sauce")
t_fim = round(tw(6, "tonight") - 0.05, 2)
tig = O(c, "tigela", "cr_tigela", *TIGELA, 1.0, estragado=False)
livros = O(c, "livros", "cr_livros", *BOOKS, 1.0, lay="frente")
panela = O(c, "panela", "cr_panela", *POT, 1.0, lay="frente")
desp = O(c, "cranberries_despejo", "cr_despejo", 540, 1000, 1.0, lay="frente", t0=round(T7 + 0.05, 2), n=16, passo=0.22,
         rota=[[672, 968], [677, 991], [722, 1021], [777, 1054], [826, 1064]])
pers = [humano(c, "maya", *MAYA_P, expressao="feliz", olhar="dir", mao_d=mao(668, 985), mao_tipo="segura", **MAYA),
        pipo(c, *PIPO_P, forma="pipoca", olhar="camera", sobrancelha=0.3, boca="reta", aponta_para=[-1, -0.55], mao_fechada=True,
             acoes=[dict(em=t_fim, faz="muda", prop="sobrancelha", para=1.2, dur=0.2), dict(em=t_fim, faz="muda", prop="boca", para="triste", dur=0.1),
                    dict(em=t_fim, faz="treme", dur=0.4, forca=0.006), dict(em=round(t_sauce - 0.1, 2), faz="muda", prop="palpebra", para=0.45, dur=0.2)])]
dud = O(c, "cranberry_estragado", "cr_baga", 823, 1394, 1.0, lay="frente", r=19, mole=True, achata=0.2)
m.cena(T7, c, "T7 Packers still sort by bounce. So tonight, before the sauce (cranberries descem os livros ate a panela; a Pipo segura o escuro da tigela, careta, sobrancelha)",
       fundo=[tig], personagem=pers, frente=[livros, panela, desp, dud],
       textos=[T(c, "t_dud", {"en": "Spot the dud\nin the bowl?", "pt": "Viu o estragado\nna tigela?"}, 0.16, t_fim, tam=70)], lugar=COZ)

# ------------------------------------------------------------------ monta
sfx = [["boing", 0.75, 0.45], ["boing", 1.55, 0.3], ["boing", 2.25, 0.18]]
sfx += [["boing", imp[0], 0.45], ["boing", imp[1], 0.35], ["boing", imp[2], 0.28]]
sfx += [["tum", thud, 0.8], ["ding", luz[0], 0.3], ["ding", luz[3], 0.4], ["madeira", round(dump - 0.15, 2), 0.5],
        ["click", dump + 0.4, 0.4], ["click", dump + 0.7, 0.35], ["boing", T6 + 0.3, 0.25], ["click", T6 + 0.6, 0.4], ["click", T6 + 0.95, 0.4], ["pop", pega, 0.5],
        ["click", T7 + 0.3, 0.35], ["click", T7 + 0.75, 0.35], ["click", T7 + 1.2, 0.35], ["pop", t_fim, 0.45]]
cfg = m.monta(sfx=[[a, round(b, 2), v] for a, b, v in sfx], musica=None, silencios=[], whoosh_nos_cortes=False, estilo="isometrico_lofi", cauda=0.08)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok", INI, FIM)

# decupagem reancorada nos tempos reais (so na 1a vez: usa a copia dos tempos estimados)
Dc = json.load(open(f"{HERE}/decupagem.json"))
if abs(Dc.get("duracao_s", 0) - round(FIM, 2)) > 0.05:
    fims = INI[1:] + [FIM]
    for t, a, b in zip(Dc["trechos"], INI, fims):
        va, vb = t["inicio"], t["fim"]
        f = lambda em: round(a + max(0.0, min(1.0, (em - va) / (vb - va))) * (b - a), 2)
        for it in t.get("texto_tela", []) + t.get("sfx", []):
            it["em"] = f(it["em"])
        t["inicio"], t["fim"] = a, round(b, 2)
    Dc["duracao_s"] = round(FIM, 2)
    Dc["nota_tempo"] = "Reancorado no timing.json EN real."
    json.dump(Dc, open(f"{HERE}/decupagem.json", "w"), ensure_ascii=False, indent=1)
