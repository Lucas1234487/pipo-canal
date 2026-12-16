"""cenas.json do 2026-12-17_C (mito da poinsettia mortal -> ratos + 22 mil casos + boato de 1919), estilo misto, lugar sala_natal (biblioteca fixa, Molde C).
Derivado de decupagem.json T1..T9 = cenas 0..8, reancorado no timing.json EN real. Posicoes em px de MUNDO (1080x1920); y = apoio (pes/base).
atalhos: (1) a poinsettia e' o `flor_vaso` do kit com petalas vermelhas; (2) o cenario sala_natal do kit nao tem sofa, porta de garagem nem berco: bebe sentado no chao e gato no chao do lado oposto,
sem porta; a mesa da ceia faz de mesinha lateral (Pipo em cima); (3) sem sombra de caveira, sem foto da mae (a "mae da Linda" vira so a fala + texto), sem rato de desenho: a prancheta 'RATS' do kit mostra o grafico;
(4) pilha de pastas = pilha de `livro`; (5) Linda sem pose 'ponta dos pes': em_pe + move. Quando melhorar: caveira, foto, rato e pasta no kit."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
from moldes.C import Molde
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
B = [t["inicio"] for t in TR] + [TR[-1]["fim"]]
FIM = B[-1]
MC.LUGARES["sala_natal"] = dict(cenario="sala_natal", luz="noite", paleta="noite", extras={}, chao_y=1480,
                                descricao="sala de Natal de casa a noite (arvore com luzes, janela com lua, presentes, mesa lateral/ceia em primeiro plano)",
                                superficies={"mesa": 1110, "piso": 0, "pilha": 0, "bracos": 0})
m = Molde("sala_natal", TM)
m.usa_decupagem(DEC)
tw = m.tw
PX, PY = 1080.0, 1920.0
E_L = D.escala_motor(1.0, "frente", "humano")
E_B = D.escala_motor(0.40, "frente", "humano")
E_P = D.escala_motor(0.26, "frente", "pipo")
FEET = 1500          # pes da Linda e do bebe
MESA_Y = 1110        # tampo da mesa lateral
AMAR = "#FFD23F"

LINDA = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="ruivo", pele="clara", roupa="#1F5E3B", calca="#7A7F86", sapato="#3A2B2B")
BEBE = dict(idade="crianca", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#C8322E", calca="#C8322E", sapato="#FFFFFF")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def F(c, id, tipo, wx, wy, s=1.0, plano="frente", motivo="solto no ar / na parede", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, parede=True, flutua=motivo, **kw)


def hum(c, id, perfil, wx, e, wy=FEET, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, e * c.z, acoes=acoes or [], permite_sobre_rosto=True, **dict(perfil, **kw))


def linda(c, wx=430, **kw): return hum(c, "linda", LINDA, wx, E_L, **kw)


def bebe(c): return hum(c, "bebe", BEBE, 870, E_B, 1560, pose="sentado", expressao="neutro", olhar="esq")


def gato(c, wx=700, wy=1560, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, "gato", "bicho", sx, sy, 0.22 * c.z, plano="fundo", especie="gato", vista="frente", expressao="neutro", olhar="esq", **kw)


def pipo(c, wx=860, wy=MESA_Y + 6, forma=None, olhar="esq", acoes=None, sobre="mesa", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("acessorio", "gorro_lofi")
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def T(c, id, s, em, sy=0.15, tam=54, sai=None, cor=AMAR, sx=0.5, **kw):
    d = m.texto(c, id, s, sx, sy, em, tam=tam, cor=cor, sai=sai, **kw)
    d["_sy"] = sy; d["_sx"] = sx
    return d


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm["x"], y=cm["y"])
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def cena(i, c, pa, de, fundo, pers, frente, tx, **kw):
    tr = TR[i]; t0 = B[i]; d = round(B[i + 1] - t0, 2)
    ac = []
    if (pa["zoom"], pa["x"], pa["y"]) != (de["zoom"], de["x"], de["y"]):
        ac = [dict(em=t0, faz="zoom", para=pa["zoom"], dur=d), dict(em=t0, faz="pan", para=[pa["x"], pa["y"]], dur=d)]
        c2 = m.cam(pa["zoom"], pa["x"], pa["y"])
        for e in tx:
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(e["_sx"], e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None); e.pop("_sx", None)
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, acoes=ac or None, **kw)


def pula(t, alt=14): return dict(em=round(t, 2), faz="pula", altura=alt)


def mvh(wx, wy, t0, dur):
    return dict(em=round(t0, 2), faz="move", para=[round(wx / PX, 4), round(wy / PY - 338 * E_L / PY, 4)], dur=round(dur, 2))


def vaso(c, wx=450, wy=1400, s=0.7, acoes=None, rot=True):
    f = [O(c, "vaso", "flor_vaso", wx, wy, s, cor_flor="#D62828", acoes=acoes or [], sombra=False, sobre="bracos")]
    if rot:
        f.append(F(c, "etiqueta", "plaquinha", wx + 110 * s, wy - 50 * s, 0.55, texto="Decorative. Not for eating.", tam=30, motivo="etiqueta pendurada no vaso",
                   acoes=acoes or []))
    return f


# ---- T1 quadro 0: Linda apavorada com a poinsettia, bebe e gato longe, Pipo duvida
i = 0
c, pa, de = cam_de(i)
pers = [bebe(c), gato(c),
        linda(c, 430, pose="em_pe", expressao="surpreso", olhar="dir", acoes=[mvh(500, FEET, B[i] + 0.2, 2.2)]),
        pipo(c, 860, olhar="esq", sobrancelha=-0.4, boca="reta", acoes=[dict(em=round(B[i] + 0.6, 2), faz="muda", prop="inclina", para=-6, dur=0.4)])]
fr = vaso(c, 450, 1400, 0.7, acoes=[dict(em=B[i] + 0.2, faz="move", para=[round(520 / PX, 4), round((1400 - 86 * 0.7) / PY, 4)], dur=2.2)])
cena(i, c, pa, de, [], pers, fr, [T(c, "t1", {"en": "HIDE IT FROM BABY?", "pt": "ESCONDE DO BEBÊ?"}, 0.1)])

# ---- T2 zoom na folha: "1 LEAF = DEADLY?"
i = 1
c, pa, de = cam_de(i)
pers = [linda(c, 450, pose="em_pe", expressao="nervoso", olhar="dir"),
        pipo(c, 690, olhar="esq", sobrancelha=-0.2, boca="reta")]
fr = vaso(c, 470, 1400, 0.7, rot=False)
cena(i, c, pa, de, [], pers, fr, [T(c, "t2", {"en": "1 LEAF = DEADLY?", "pt": "1 FOLHA = FATAL?"}, round(B[i] + 0.1, 2))])

# ---- T3 "everyone knows": a etiqueta e a caixa
i = 2
c, pa, de = cam_de(i)
pers = [linda(c, 420, pose="em_pe", expressao="neutro", olhar="esq"),
        pipo(c, 730, olhar="esq", sobrancelha=0.3, boca="reta", acoes=[dict(em=round(B[i] + 0.8, 2), faz="muda", prop="inclina", para=-8, dur=0.4)])]
fr = [O(c, "caixa", "caixa_papelao", 300, 1560, 0.8)] + vaso(c, 450, 1400, 0.7, acoes=[dict(em=round(B[i] + 1.6, 2), faz="move", para=[round(300 / PX, 4), round((1500 - 86) / PY, 4)], dur=1.0)])
cena(i, c, pa, de, [], pers, fr, [T(c, "t3", {"en": "EVERYONE KNOWS", "pt": "TODO MUNDO SABE"}, round(B[i] + 0.1, 2))])

# ---- T4 ratos: prancheta entra; Pipo estoura em "Nothing"
i = 3
c, pa, de = cam_de(i)
t_n = tw(3, "Nothing")
pers = [linda(c, 400, pose="em_pe", expressao="surpreso", olhar="dir"),
        pipo(c, 860, olhar="esq", boca="o", sobrancelha=1.2,
             acoes=[dict(em=round(t_n - 0.55, 2), faz="treme", dur=0.5, forca=0.008), dict(em=round(t_n, 2), faz="estoura", som="estouro")])]
fr = [O(c, "caixa", "caixa_papelao", 300, 1560, 0.8), O(c, "vaso", "flor_vaso", 300, 1500, 0.7, cor_flor="#D62828", sombra=False),
      F(c, "prancheta", "prancheta", 620, 940, 0.7, titulo="RATS", progresso=1.0, motivo="pendurada na parede",
        acoes=[dict(em=round(B[i] + 0.1, 2), faz="entra", jeito="pop", som="pop")])]
cena(i, c, pa, de, [], pers, fr, [T(c, "t4", {"en": "HUGE DOSES: NOTHING", "pt": "DOSES ENORMES: NADA"}, round(B[i] + 0.2, 2), tam=50)])

# ---- T5 22 mil casos: pilha de pastas cresce
i = 4
c, pa, de = cam_de(i)
pers = [linda(c, 460, pose="bracos_cruzados", expressao="neutro", olhar="esq"),
        pipo(c, 860, forma="pipoca", olhar="esq", boca="sorriso", acoes=[pula(B[i] + 0.8, 0.02), pula(B[i] + 1.6, 0.02)])]
fr = [O(c, "caixa", "caixa_papelao", 330, 1560, 0.8)]
for k in range(7):
    fr.append(O(c, f"pasta{k}", "livro", 190 + (k % 2) * 14, 1580 - k * 46, 1.0, cor=["#E8C86A", "#7FB5A0", "#E88B7A", "#8FA3D8"][k % 4], sobre="pilha" if k else None,
                acoes=[dict(em=round(B[i] + 0.3 + k * 0.25, 2), faz="entra", jeito="pop", som="pop" if k == 0 else None)] if True else []))
cena(i, c, pa, de, [], pers, fr, [T(c, "t5", {"en": "22,000+ CASES", "pt": "+22 MIL CASOS"}, round(B[i] + 0.2, 2))])

# ---- T6 0 DEATHS: carimbo
i = 5
c, pa, de = cam_de(i)
t_z = tw(5, "Zero")
pers = [linda(c, 450, pose="em_pe", expressao="surpreso", olhar="frente", acoes=[dict(em=round(t_z + 0.1, 2), faz="pula", altura=8)]),
        pipo(c, 860, forma="pipoca", olhar="esq", boca="sorriso", acoes=[pula(B[i] + 0.9, 0.02), pula(B[i] + 1.2, 0.02)])]
fr = [O(c, "caixa", "caixa_papelao", 300, 1560, 0.8)]
for k in range(7):
    fr.append(O(c, f"pasta{k}", "livro", 190 + (k % 2) * 14, 1580 - k * 46, 1.0, cor=["#E8C86A", "#7FB5A0", "#E88B7A", "#8FA3D8"][k % 4], sobre="pilha" if k else None))
fr.append(F(c, "carimbo", "carimbo", 620, 1020, 0.6, texto="0 DEATHS", cor="#2A9D5C", tam=60, motivo="carimbo na parede",
            acoes=[dict(em=round(B[i] + 0.15, 2), faz="entra", jeito="carimba", som="carimbo")]))
cena(i, c, pa, de, [], pers, fr, [T(c, "t6", {"en": "0 DEATHS", "pt": "0 MORTES"}, round(B[i] + 0.15, 2))])

# ---- T7 boato de 1919
i = 6
c, pa, de = cam_de(i)
pers = [linda(c, 450, pose="mao_na_cintura", expressao="neutro", olhar="dir"),
        pipo(c, 720, forma="pipoca", olhar="esq", boca="reta", sobrancelha=0.3)]
fr = [O(c, "caixa", "caixa_papelao", 300, 1560, 0.8),
      F(c, "jornal", "jornal_antigo", 620, 880, 0.8, manchete="1919", motivo="jornal flutuando",
        acoes=[dict(em=round(B[i] + 0.1, 2), faz="entra", jeito="pop", som="pop")]),
      F(c, "interroga", "carimbo", 650, 950, 0.45, texto="?", cor="#C0392B", tam=90, motivo="carimbo no jornal",
        acoes=[dict(em=round(B[i] + 1.7, 2), faz="entra", jeito="carimba", som="carimbo")])]
cena(i, c, pa, de, [], pers, fr, [T(c, "t7", {"en": "1919: NEVER CONFIRMED", "pt": "1919: NUNCA CONFIRMADO"}, round(tw(6, "1919") - 0.1, 2), tam=48)])

# ---- T8 pior caso
i = 7
c, pa, de = cam_de(i)
pers = [linda(c, 430, pose="em_pe", expressao="feliz", olhar="dir"),
        pipo(c, 860, forma="pipoca", olhar="esq", boca="sorriso", sobrancelha=0.2, acoes=[pula(B[i] + 0.4, 0.015)])]
fr = [O(c, "caixa", "caixa_papelao", 300, 1560, 0.8), O(c, "vaso", "flor_vaso", 300, 1500, 0.7, cor_flor="#D62828", sombra=False)]
cena(i, c, pa, de, [], pers, fr, [T(c, "t8", {"en": "MILD IRRITATION", "pt": "IRRITAÇÃO LEVE"}, round(B[i] + 0.2, 2))])

# ---- T9 quadro 0 de novo + assinatura
i = 8
c, pa, de = cam_de(i)
pers = [bebe(c), gato(c),
        linda(c, 430, pose="em_pe", expressao="surpreso", olhar="dir"),
        pipo(c, 860, forma="pipoca", olhar="camera", boca="reta", sobrancelha=1.0,
             acoes=[dict(em=round(FIM - 1.0, 2), faz="pula", altura=0.03), dict(em=round(FIM - 0.8, 2), faz="pisca", dur=0.3),
                    dict(em=round(FIM - 0.7, 2), faz="estoura", som="estouro")])]
fr = vaso(c, 450, 1400, 0.7)
cena(i, c, pa, de, [], pers, fr, [T(c, "t9", {"en": "Who taught you this one?", "pt": "Quem te ensinou essa?"}, round(B[i] + 0.1, 2), tam=50)])

for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)

A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), corte_seco=(A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", 0.25),
         carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_01.ogg", 0.3), papel_empilhando=(A + "100-cc0-sfx-2/sfx100v2_items_01.ogg", 0.25),
         papel_caindo=(A + "100-cc0-sfx-2/sfx100v2_items_01.ogg", 0.25), tensao_curta=(A + "air-whoosh/whoosh_1passada.ogg", 0.12))
sfx = [[S[s["som"]][0], s["em"], S[s["som"]][1]] for t in TR for s in t["sfx"] if s["som"] in S]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
