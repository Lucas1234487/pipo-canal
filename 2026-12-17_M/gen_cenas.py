"""cenas.json do 2026-12-17_M (Elf on the Shelf: fofo ou vigilancia), papel_recortado, lugar `sala` (biblioteca fixa, Molde C). Derivado de decupagem.json T1..T7,
reancorado no timing.json EN real (a decupagem foi retemporizada 0-22,14 s; texto de tela/sfx em segundos ABSOLUTOS da decupagem original, mapeados por trecho).
Posicoes em px de MUNDO (1080x1920); y = apoio (pes/base). A decupagem usa fracao de TELA aproximada; aqui o mundo e' recalculado para a camera.
atalhos: (1) objetos novos pequenos em kit2d/estilos/papel_elfo.py (elfo, binoculo, bandeja, mesa, estante, mapa, relogio, sofa, risco, bloquinho) com teste em kit2d/testes/papel_elfo;
(2) elfo ~108 px (0,2 do adulto, decupagem 0,12): legivel a 720 px; (3) mae agachada = pose em_pe com `ajoelhado`; 'corredor' = parede da sala atras da estante;
(4) noite do T2 = `brilho` da cena (sem lampada desenhada). Quando melhorar: corredor e porta no cenario `sala` do papel_natal."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
from moldes.C import Molde
import decupagem as D
from estilos import papel_natal as PN

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
B = [t["inicio"] for t in TR] + [TR[-1]["fim"]]
OLD = [0.0, 3.4, 6.7, 10.0, 13.3, 16.6, 20.6, 23.0]          # inicios da decupagem ORIGINAL (para ler em/sfx absolutos)
FIM = B[-1]
LUG = "sala: sala de Natal americana de papel, manha de dezembro (janela com neve, lareira com meias, festao), estante alta, mesa de centro e sofa"
MC.LUGARES["sala_elfo"] = dict(cenario="sala", luz="dia", paleta="pessego", extras={}, chao_y=1250, descricao=LUG,
                               superficies={"piso": 0, "mesa": 1415, "estante": 791, "sofa": 0})
m = Molde("sala_elfo", TM)
m.BASE.update({k: v[0] for k, v in PN.BASE_SOMBRA.items()})
from estilos import papel_recortado as PR
m.BASE.update({k: v[0] for k, v in PR.BASE_SOMBRA.items()})
PX, PY = 1080.0, 1920.0
E_MAYA = D.escala_motor(0.62, "frente", "humano")
E_MAE_F = D.escala_motor(1.0, "frente", "humano")
E_MAE_M = D.escala_motor(1.0, "meio", "humano")
E_P = D.escala_motor(0.244, "frente", "pipo")
MESA_S, MESA_X, MESA_Y = 1.29, 340, 1660
MESA_TOPO = MESA_Y - 190 * MESA_S            # 1415
EST_X, EST_Y, EST_S = 720, 1440, 0.86        # estante alta (meio): base, escala de mundo; topo = 1440 - 760*0.86
EST_TOPO = EST_Y - 760 * EST_S
ELFO_S = 1.0
MAYA_X, FEET = 640, 1650
MAYA = dict(idade="crianca", cabelo="rabo_de_cavalo", cabelo_cor="castanho", pele="clara", roupa="#8FD3E8", calca="#8FD3E8", sapato="#EB5757", estampa="estrelas")
MAE = dict(idade="adulto", corpo="medio", cabelo="coque", cabelo_cor="castanho", pele="media", roupa="#5B4B8A", calca="#5B4B8A", sapato="#F4EBD0", manga="longa")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="fundo", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def F(c, id, tipo, wx, wy, s=1.0, plano="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, parede=True, flutua="parede / mao / solto no ar", **kw)


def hum(c, id, perfil, wx, wy, e, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, e * c.z, acoes=acoes or [], permite_sobre_rosto=True, **dict(perfil, **kw))


def pipo(c, wx=270, wy=MESA_TOPO + 6, forma=None, olhar="dir", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("acessorio", "chapeu_papel")
    kw.setdefault("sombra_larg", 1.6)
    return m.pipo(c, sx, sy, E_P * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=("mesa" if wy < 1600 else "piso"), **kw)


def abs_t(i, em):
    """em/sfx da decupagem: absolutos na decupagem original (>= inicio original - 0.05) ou relativos; devolve o tempo no video retemporizado."""
    rel = em - OLD[i] if em >= OLD[i] - 0.05 else em
    return round(B[i] + max(0.0, rel), 2)


def cam_de(i):
    cm = TR[i]["camera"]
    de = dict(cm["de"]) if "de" in cm else dict(zoom=cm["zoom"], x=cm.get("x", 0.5), y=cm.get("y", 0.5))
    pa = dict(cm["para"]) if "para" in cm else dict(de)
    return m.cam(de["zoom"], de["x"], de["y"]), pa, de


def T(c, i, k=0, sy=0.15, sx=0.5, tam=62, fundo="#C8322B", sai=None):
    x = TR[i]["texto_tela"][k]
    d = m.texto(c, f"t{i}_{k}", x["texto"], sx, sy, abs_t(i, x["em"]), tam=tam, cor="#FFFFFF", extra={"fundo": fundo}, sai=sai, som=None)
    d["_sy"] = sy; d["_sx"] = sx
    return d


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
    m.cena(t0, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG, acoes=ac or None, **kw)


def pula(t, alt=0.012): return dict(em=round(t, 2), faz="pula", altura=alt, som=None)


def estante(c, binoculo=True, bloco=False, acoes=None, com_elfo=True):
    out = [O(c, "estante", "estante_papel", EST_X, EST_Y, EST_S, plano="fundo")]
    if com_elfo:
        out.append(O(c, "elfo", "elfo_papel", EST_X - 10, EST_TOPO + 4, ELFO_S, plano="fundo", binoculo=binoculo, acoes=acoes or [], sombra=False, sobre="estante"))
    if bloco:
        out.append(F(c, "bloquinho", "bloquinho_papel", EST_X + 44, EST_TOPO - 78, 0.8, plano="fundo"))
    return out


def mesa(c, anjo=1.0, com_elfo=False):
    out = [O(c, "mesa_centro", "mesa_centro_papel", MESA_X, MESA_Y, MESA_S, plano="fundo"),
           F(c, "bandeja", "bandeja_farinha", MESA_X + 80, MESA_TOPO - 12, 1.0, plano="fundo", anjo=anjo)]
    return out


def mae_manga(c, wx, wy, e, dx=-52, dy=-140):
    """risco de farinha na manga: ponto local do corpo (origem = pes), fixo no mundo (so no T1/T6 em que ela anda/fica parada)."""
    return F(c, "risco", "risco_farinha", wx + dx * e * 1.0, wy + dy * e * 1.0 - 120 * e, 0.9 * e / E_MAE_F, plano="frente")


# ---- T1: quadro 0 (o mesmo do T7): Maya olha o elfo, Pipo desconfiada na mesa, mae passa ao fundo com farinha na manga
i = 0
c, pa, de = cam_de(i)
mx0, mx1 = 975, 905
mae1 = hum(c, "mae", MAE, mx0, 1320, E_MAE_M, pose="em_pe", expressao="cansado", olhar="baixo", boca="o", palpebra=0.7,
           acoes=[dict(em=round(B[i] + 0.3, 2), faz="move", para=[round(mx1 / PX, 4), round(1320 / PY - 338 * E_MAE_M / PY, 4)], dur=2.2)])
fundo = estante(c)
pers = [mae1,
        hum(c, "maya", MAYA, MAYA_X, FEET, E_MAYA, pose="em_pe", expressao="assustado", olhar="cima"),
        pipo(c, olhar="dir", sobrancelha=-0.4, boca="reta", acoes=[dict(em=round(B[i] + 0.6, 2), faz="muda", prop="inclina", para=-6, dur=0.4)])]
frente = []
fundo += mesa(c)
cena(i, c, pa, de, fundo, pers, frente, [T(c, i, 0, sy=0.13)])

# ---- T2: 3 da manha: mae agachada poe o elfo na farinha (a manga fica branca)
i = 1
c, pa, de = cam_de(i)
t0 = B[i]
fundo = [F(c, "relogio", "relogio_papel", 560, 760, 0.9, hora=3, min=0)] + estante(c, com_elfo=False)
pers = [hum(c, "mae", MAE, 700, 1760, E_MAE_F, pose="em_pe", expressao="feliz", olhar="baixo", rot=-16, mao_e=[-150, -20], mao_d=[-165, -60],
            acoes=[dict(em=round(t0 + 1.0, 2), faz="pula", altura=0.004, som=None)]),
        pipo(c, 215, 1706, olhar="dir", sobrancelha=-0.3, boca="reta", acoes=[dict(em=round(t0 + 0.5, 2), faz="muda", prop="inclina", para=5, dur=0.4)])]
frente = [O(c, "mesa_centro", "mesa_centro_papel", MESA_X, MESA_Y, MESA_S, plano="fundo"),
          F(c, "bandeja", "bandeja_farinha", MESA_X + 80, MESA_TOPO - 12, 1.0, plano="fundo",
            anjo=0.0, acoes=[dict(em=round(t0 + 1.2, 2), faz="muda", prop="anjo", para=1.0, dur=1.0)]),
          F(c, "elfo_anjo", "elfo_papel", MESA_X + 80, MESA_TOPO - 36, 1.4, plano="frente", deitado=True,
            acoes=[dict(em=round(t0 + 0.2, 2), faz="entra", jeito="cai")]),
          O(c, "caixa_presente", "presente_papel", 70, 1700, 1.0, plano="fundo", cor="#2F7D4F", cor_laco="#F6EAD0")]
cena(i, c, pa, de, fundo, pers, frente, [T(c, i, 0, sy=0.17, fundo="#1F3A6B")], brilho=0.62)

# ---- T3: 53% e 'creepy': zoom no binoculo e na Pipo que estoura
i = 2
c, pa, de = cam_de(i)
t0 = B[i]
t_cr = round(t0 + 1.45, 2)       # 'creepy' em ~6,92 s
fundo = estante(c)
pers = [pipo(c, 480, 1425, olhar="cima", sobrancelha=1.2, boca="o",
             acoes=[dict(em=round(t_cr - 0.7, 2), faz="treme", dur=0.65, forca=0.008), dict(em=t_cr, faz="estoura", som="estouro")])]
frente = []
cena(i, c, pa, de, fundo, pers, frente, [T(c, i, 0, sy=0.15, tam=34, fundo="#7A3FA0")])

# ---- T4: o mapa dos EUA (31 x 15), a Pipo (pipoca) pula
i = 3
c, pa, de = cam_de(i)
t0 = B[i]
fundo = [F(c, "mapa_eua", "mapa_eua_papel", 540, 760, 1.5, u=0.0,
           acoes=[dict(em=round(t0 + 0.25, 2), faz="muda", prop="u", para=0.62, dur=1.6), dict(em=round(t0 + 2.75, 2), faz="muda", prop="u", para=0.92, dur=1.0),
                  dict(em=round(t0 + 3.9, 2), faz="muda", prop="u", para=1.0, dur=0.1)]),
         O(c, "sofa", "sofa_papel", 540, 1560, 0.95, plano="fundo")]
pers = [pipo(c, 300, 1650, forma="pipoca", olhar="dir", boca="o", acoes=[pula(t0 + 0.4, 0.02), pula(t0 + 1.3, 0.02), pula(t0 + 2.4, 0.02), pula(t0 + 3.2, 0.02)])]
cena(i, c, pa, de, fundo, pers, [], [T(c, i, 0, sy=0.12, tam=50, fundo="#7A3FA0")])

# ---- T5: 'surveillance': elfo com bloquinho, Maya comportada, Pipo ceptica
i = 4
c, pa, de = cam_de(i)
t0 = B[i]
fundo = estante(c, bloco=True)
pers = [hum(c, "maya", MAYA, MAYA_X - 40, FEET, E_MAYA, pose="em_pe", expressao="neutro", olhar="cima", mao_d=[-18, 30], mao_e=[18, 30],
            acoes=[dict(em=round(t0 + 0.3, 2), faz="move", para=[round((MAYA_X + 70) / PX, 4), round(FEET / PY - 338 * E_MAYA / PY, 4)], dur=2.6)]),
        pipo(c, forma="pipoca", olhar="dir", sobrancelha=1.0, boca="reta", acoes=[dict(em=round(t0 + 1.0, 2), faz="muda", prop="inclina", para=-6, dur=0.3)])]
cena(i, c, pa, de, fundo + mesa(c), pers, [], [T(c, i, 0, sy=0.13, tam=66, fundo="#1F3A6B")])

# ---- T6: 'magic': Maya corre e aponta rindo; mae na porta com cafe e a manga com farinha
i = 5
c, pa, de = cam_de(i)
t0 = B[i]
fundo = estante(c)
mx, my = 905, 1320
pers = [hum(c, "mae", MAE, mx, my, E_MAE_M, pose="em_pe", expressao="feliz", olhar="esq", mao_d=[40, -40]),
        hum(c, "maya", MAYA, MAYA_X - 200, FEET, E_MAYA, pose="apontando", expressao="gargalhada", olhar="cima", aponta_para=[0.5, -1.0],
            acoes=[dict(em=t0, faz="move", para=[round((MAYA_X + 20) / PX, 4), round(FEET / PY - 338 * E_MAYA / PY, 4)], dur=1.0)] + [pula(t0 + 1.2 + 0.5 * k, 0.012) for k in range(5)]),
        pipo(c, forma="pipoca", olhar="dir", boca="sorriso", acoes=[pula(t0 + 0.2 + 0.45 * k, 0.018) for k in range(8)])]
fundo += mesa(c)
frente = [F(c, "caneca", "caneca", mx - 70, my - 175 * E_MAE_M * 1.0, 0.5, plano="fundo")]
cena(i, c, pa, de, fundo, pers, frente, [T(c, i, 0, sy=0.13, tam=66, fundo="#E3A82B")])

# ---- T7: volta ao quadro 0: Pipo com binoculo, olha a camera, da de ombros; pula + pisca + estouro
i = 6
c, pa, de = cam_de(i)
t0 = B[i]
tp = round(FIM - 0.9, 2)
fundo = estante(c)
pers = [hum(c, "maya", MAYA, MAYA_X, FEET, E_MAYA, pose="em_pe", expressao="assustado", olhar="cima"),
        pipo(c, forma="pipoca", olhar="dir", boca="reta", sobrancelha=0.8,
             acoes=[dict(em=round(t0 + 0.9, 2), faz="olha", para="camera"), dict(em=round(t0 + 1.5, 2), faz="gira", para=-8, dur=0.2), dict(em=round(t0 + 1.7, 2), faz="gira", para=8, dur=0.2),
                    dict(em=round(t0 + 1.9, 2), faz="gira", para=0, dur=0.2), pula(tp, 0.03), dict(em=round(tp + 0.2, 2), faz="pisca", dur=0.3), dict(em=round(tp + 0.25, 2), faz="estoura", som="estouro")])]
bin_ = F(c, "binoculo", "binoculo_papel", 300, MESA_TOPO - 100, 1.0, plano="frente",
         acoes=[dict(em=round(t0 + 0.2, 2), faz="move", para=[round(c.mundo(*at(c, 295, MESA_TOPO - 125))[0], 4), round(c.mundo(*at(c, 295, MESA_TOPO - 125))[1], 4)], dur=0.6),
                dict(em=round(t0 + 0.9, 2), faz="sai", jeito="pop")])
cena(i, c, pa, de, fundo + mesa(c), pers, [bin_], [T(c, i, 0, sy=0.13, tam=56, fundo="#1F3A6B")])

A = "assets/sfx/"
S = dict(corte=(A + "a-slide-pop-sound/slidepop_0.mp3", 0.25), papel=(A + "a-slide-pop-sound/slidepop_0.mp3", 0.25), tique_relogio=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3),
         revela=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), risco=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3), entra=(A + "air-whoosh/whoosh_1passada.ogg", 0.2),
         hmm=(A + "80-cc0-creature-sfx/cute_03.ogg", 0.3))
sfx = [[S[s["som"]][0], abs_t(i, s["em"]), S[s["som"]][1]] for i, t in enumerate(TR) for s in t["sfx"] if s["som"] in S]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1, estilo="papel_recortado")
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
