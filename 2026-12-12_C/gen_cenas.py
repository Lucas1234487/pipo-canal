"""cenas.json do 2026-12-12_C (Geminidas), estilo isometrico_lofi, E-APRES (Pipo apresentadora no canto inferior esquerdo).
Derivado de decupagem.json (T1..T8), reancorado no timing.json EN real. Elementos novos: kit2d/estilos/lofi_geminidas.py.
Camera do motor SEMPRE zoom 1 (tela = mundo), para a Pipo ficar fixa na tela; os zooms/pans da decupagem sao feitos so no fundo."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import isometrico_lofi  # noqa: F401 (importar antes do lofi_lugares)
from estilos import lofi_lugares as LL  # noqa: F401
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0
MC.LUGARES["lofi_gem"] = dict(cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1600,
                              descricao="mundo isometrico lofi", superficies={"piso": 0})
m = Molde("lofi_gem", TM)
tw, lin = m.tw, m.lin

# ------------------------------------------------ tempos reais
T1 = 0.0
T2 = round(lin(1) - 0.04, 2)
T3 = round(lin(2) - 0.04, 2)
T4 = round(lin(3) - 0.04, 2)
T5 = round(lin(4) - 0.04, 2)
T6 = round(tw(4, "and") - 0.04, 2)
T7 = round(lin(5) - 0.04, 2)
T8 = round(lin(6) - 0.04, 2)
INI = [T1, T2, T3, T4, T5, T6, T7, T8]
FINS = INI[1:] + [round(FIM, 2)]

E_PIPO = D.escala_motor(0.244, "frente", "pipo") * 1.3     # tamanho de tela fixo (o do zoom 1,3 do quintal)
E_RILEY = D.escala_motor(1.0, "frente", "humano") * 1.3
POSTO = (151, 1690)                                        # pes da Pipo (decupagem x 0,14 y 0,88)
RILEY_P = (650, 1650)
CY_ESP = POSTO[1] - 285 * E_PIPO                           # centro da Pipo espiga
CY_POP = POSTO[1] - 197 * E_PIPO                           # centro da Pipo pipoca (pes no mesmo apoio)

RILEY = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="media", roupa="#C9B48A", jaqueta="#3B5A8C",
             calca="#2B3A67", sapato="#6A4A2A", manga="longa", gorro="#E0A33A")
QUINTAL = "gmquintal: quintal a noite com ceu aberto, cerca, casa com janela acesa, luzinhas e manta xadrez na grama"
ESPACO = "gmespaco: diorama do sistema solar interno sobre a mesa"
cam = m.cam(1.0, 0.5, 0.5)


def riley(c, expressao, olhar, md, me, acoes=None, mao_tipo="aberta", **kw):
    # coberto pela manta/colo de proposito (so as pernas)
    return m.humano(c, "riley", RILEY_P[0] / PX, RILEY_P[1] / PY, E_RILEY, acoes=acoes or [], sobre="piso", ajoelhado=1, pose="em_pe",
                    expressao=expressao, olhar=olhar, mao_d=md, mao_e=me, mao_tipo=mao_tipo, **dict(RILEY, **kw))


def pipo(c, forma=None, olhar="dir", acoes=None, x=POSTO[0], **kw):
    return m.pipo(c, x / PX, POSTO[1] / PY, E_PIPO, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


def mao_pipo(dx, dy, x=POSTO[0], pop=False):
    """Posicao de tela da mao direita da Pipo apontando em (dx, dy) (mesma conta do desenho: ombro + 150)."""
    n = (dx * dx + dy * dy) ** 0.5
    sx, sy, cy = (176, 10, CY_POP) if pop else (118, 52, CY_ESP)
    return round(x + (sx + dx / n * 168) * E_PIPO), round(cy + (sy + dy / n * 168) * E_PIPO)


def obj(c, id, tipo, **kw):
    return m.obj(c, id, tipo, 0.0, 0.0, 1.0, plano="frente", parede=True, flutua="desenhado em px de tela", sombra=False, **kw)


def T(c, id, s, sy, em, tam=76, extra=None, **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, 0.5, sy, em, tam=tam, extra=extra, **kw)
    if em <= 0.01:
        d["acoes"] = []
    return d


# ------------------------------------------------------------------ T1 (quadro 0)
PEDE_D, PEDE_E = [16, 22], [-16, 22]
joga = (0.9, -0.5)
H1 = mao_pipo(*joga)
pedra = obj(cam, "pedrinha", "gm_pedra", r=19, pontos=[[0.0, H1[0], H1[1] - 18], [0.35, H1[0], H1[1] - 18, 190], [1.15, H1[0], H1[1] - 18]], brilha=[1.2])
pers = [riley(cam, "surpreso", "cima", PEDE_D, PEDE_E, sem_riscos=True),
        pipo(cam, olhar="cima", sobrancelha=0.8, boca="o", aponta_para=list(joga), mao_fechada=True,
             acoes=[dict(em=0.3, faz="squash", forca=0.15), dict(em=1.15, faz="squash", forca=0.18), dict(em=1.35, faz="muda", prop="boca", para="sorriso", dur=0.1)])]
m.cena(0, cam, "T1 You're not wishing on comet dust (Riley sentado na manta faz o pedido; a estrela cadente cruza; Pipo no canto joga a pedrinha)",
       personagem=pers, frente=[pedra], textos=[T(cam, "t_wish", {"en": "WISHING ON A ROCK?", "pt": "PEDIDO PRA UMA ROCHA?"}, 0.15, 0.0, tam=74)],
       lugar=QUINTAL, gm=dict(riscos=[[-0.2, 0.9], [1.7, 0.8]]))

# ------------------------------------------------------------------ T2
pers = [riley(cam, "feliz", "cima", [150, -150], [-24, 60], mao_tipo="aponta"),
        pipo(cam, olhar="cima", sobrancelha=0.0, boca="reta", palpebra=0.5,
             acoes=[dict(em=T2 + 0.5, faz="squash", forca=0.2), dict(em=T2 + 1.2, faz="squash", forca=0.2),
                    dict(em=T2 + 1.7, faz="muda", prop="boca", para="o", dur=0.1), dict(em=T2 + 1.7, faz="muda", prop="palpebra", para=0.9, dur=0.25),
                    dict(em=T2 + 2.4, faz="muda", prop="boca", para="reta", dur=0.1), dict(em=T2 + 2.4, faz="muda", prop="palpebra", para=0.45, dur=0.2)])]
m.cena(T2, cam, "T2 Most meteor showers are crumbs of icy comets (cartao no ceu: cometa de gelo soltando farelos; Pipo boceja)",
       personagem=pers, textos=[T(cam, "t_most", {"en": "MOST SHOWERS = COMETS", "pt": "QUASE TODAS = COMETAS"}, 0.15, round(T2 + 0.1, 2), tam=66)],
       lugar=QUINTAL, gm=dict(cometa=[T2, T3]))

# ------------------------------------------------------------------ T3
H3 = mao_pipo(0.9, -0.35)
pedra = obj(cam, "pedrinha", "gm_pedra", r=19, pontos=[[T3, H3[0], H3[1] - 18]], brilha=[round(tw(2, "rock") + 0.1, 2)])
pers = [pipo(cam, olhar="dir", sobrancelha=1.2, boca="o", palpebra=0.0, aponta_para=[0.9, -0.35], mao_fechada=True,
             acoes=[dict(em=round(tw(2, "rock"), 2), faz="muda", prop="olhar", para="baixo", dur=0.15),
                    dict(em=round(tw(2, "over"), 2), faz="muda", prop="olhar", para="cima", dur=0.15)])]
m.cena(T3, cam, "T3 But these come from Phaethon, a rock (diorama: Sol, orbita de Mercurio; a rocha cinza sem cauda rola para dentro; Pipo compara com a pedrinha)",
       personagem=pers, frente=[pedra],
       textos=[T(cam, "t_pha", {"en": "GEMINIDS: 3200 PHAETHON", "pt": "GEMINÍDEAS: 3200 FAETONTE"}, 0.15, round(T3 + 0.3, 2), tam=60),
               T(cam, "t_ast", {"en": "asteroid... or rock comet?", "pt": "asteroide... ou cometa de rocha?"}, 0.215, round(T3 + 0.8, 2), tam=48, cor="#E4E0F0")],
       lugar=ESPACO, gm=dict(modo="entra", t0=T3, t1=T4, zoom=[1.0, 1.1, 0.5, 0.5, 0.5, 0.47]))

# ------------------------------------------------------------------ T4
pers = [pipo(cam, olhar="cima", sobrancelha=0.2, boca="triste", palpebra=0.55, aponta_para=[-0.5, -0.87], mao_fechada=True,
             acoes=[dict(em=T4 + 0.9, faz="treme", dur=1.2, forca=0.006)])]
m.cena(T4, cam, "T4 It dives closer to the Sun than Mercury (a rocha mergulha pela orbita longa, rente ao Sol, e fica em brasa; Pipo tapa os olhos)",
       personagem=pers, textos=[T(cam, "t_merc", {"en": "CLOSER THAN MERCURY", "pt": "MAIS PERTO QUE MERCÚRIO"}, 0.15, round(T4 + 0.2, 2), tam=68)],
       lugar=ESPACO, gm=dict(modo="mergulho", t0=T4, t1=T5, zoom=[1.1, 1.2, 0.5, 0.5, 0.47, 0.45], rot_merc={"en": "Mercury", "pt": "Mercúrio"}))

# ------------------------------------------------------------------ T5 (o estouro)
crack = round(tw(4, "cracks"), 2)
pers = [pipo(cam, olhar="dir", sobrancelha=1.3, boca="o", palpebra=0.0,
             acoes=[dict(em=crack, faz="estoura", som="estouro"), dict(em=crack, faz="pula", altura=0.03, som=None)])]
m.cena(T5, cam, "T5 so it cracks (close: rachaduras luminosas, farelo saindo; a Pipo estoura)",
       personagem=pers, lugar=ESPACO, gm=dict(modo="racha", t0=T5, t1=T6, tc=crack, zoom=[1.2, 1.6, 0.5, 0.55, 0.45, 0.47]))

# ------------------------------------------------------------------ T6
pers = [pipo(cam, forma="pipoca", olhar="dir", sobrancelha=1.0, boca="sorriso",
             acoes=[dict(em=round(T6 + k, 2), faz="pula", altura=0.014, som=None) for k in (0.4, 0.95, 1.5)])]
m.cena(T6, cam, "T6 and Earth plows through its grit every December (a Terra atravessa a faixa de farelo e solta faiscas; selo DEC)",
       personagem=pers, lugar=ESPACO, gm=dict(modo="terra", t0=T6, t1=T7, zoom=[1.3, 1.1, 0.55, 0.45, 0.47, 0.5], rot_mes={"en": "DEC", "pt": "DEZ"}))

# ------------------------------------------------------------------ T7
sobe = round(tw(5, "thin") - 0.2, 2)
pers = [riley(cam, "feliz", "esq", [40, 90], [-40, 90], mao_tipo="segura"),
        pipo(cam, forma="pipoca", olhar="cima", sobrancelha=0.6, boca="sorriso", aponta_para=[0.12, -1],
             acoes=[dict(em=round(tw(5, "early"), 2), faz="pula", altura=0.012, som=None)])]
manta = obj(cam, "manta_colo", "gm_manta", sobe=0.0, permite_sobre_rosto=True,
            acoes=[dict(em=sobe, faz="muda", prop="sobe", para=0.8, dur=0.7)])
m.cena(T7, cam, "T7 Sunday night it peaks, and the thin Moon sets early (mesmo quintal: a Lua fina desce atras da cerca, riscos comecam, Riley puxa a manta; Pipo aponta)",
       personagem=pers, frente=[manta], textos=[T(cam, "t_peak", {"en": "GEMINIDS PEAK:\nSUN NIGHT, DEC 13-14", "pt": "PICO DAS GEMINÍDEAS:\nDOMINGO À NOITE, 13-14/12"}, 0.15, round(T7 + 0.2, 2), tam=58)],
       lugar=QUINTAL, gm=dict(lua=[T7, T8], escuro=1, riscos=[[round(T7 + 2.0, 2), 0.7]],
                              riscos_extra=[[round(T7 + 1.4, 2), 0.6, 1000, 520, 760, 660], [round(T7 + 2.5, 2), 0.6, 640, 220, 400, 360]]))

# ------------------------------------------------------------------ T8 (loop: mesmo quadro do T1)
ergue = (0.62, -0.78)
H8a = mao_pipo(*ergue, pop=True)
H8 = mao_pipo(*ergue, x=259, pop=True)
pega = round(T8 + 0.7, 2)
pedra = obj(cam, "pedrinha", "gm_pedra", r=23, pontos=[[T8, H8a[0], H8a[1] - 20], [pega, H8[0], H8[1] - 20]], brilha=[pega, round(pega + 0.7, 2)])
x_m, _ = cam.mundo(259 / PX, 0.5)
pers = [riley(cam, "surpreso", "cima", PEDE_D, PEDE_E, sem_riscos=True),
        pipo(cam, forma="pipoca", olhar="camera", sobrancelha=0.4, boca="sorriso_torto", aponta_para=list(ergue), mao_fechada=True,
             acoes=[dict(em=T8, faz="move", para=[x_m, round(CY_POP / PY, 4)], dur=0.65, curva="linear"),
                    dict(em=T8, faz="pula", altura=0.012, som=None), dict(em=round(T8 + 0.35, 2), faz="pula", altura=0.012, som=None),
                    dict(em=round(T8 + 1.5, 2), faz="pula", altura=0.008, som=None), dict(em=round(T8 + 1.5, 2), faz="muda", prop="sobrancelha", para=1.3, dur=0.15)])]
m.cena(T8, cam, "T8 So when a streak flies by and you wish (quadro do T1; Pipo sai dois passos, ergue a pedrinha cinza e encolhe os ombros)",
       personagem=pers, frente=[pedra], textos=[T(cam, "t_fake", {"en": "Still think it's fake?", "pt": "Ainda acha que é mentira?"}, 0.15, round(T8 + 0.6, 2), tam=70)],
       lugar=QUINTAL, gm=dict(riscos=[[round(T8 + 0.15, 2), 0.9]]))

# a manta no colo vai em todas as cenas do quintal (T1, T2, T8: parada embaixo)
for i, cena in enumerate(m.cenas):
    if cena["lugar"] == QUINTAL and not any(e.get("tipo") == "gm_manta" for e in cena["elementos"]):
        j = next(k for k, e in enumerate(cena["elementos"]) if e.get("tipo") == "humano")
        cena["elementos"].insert(j + 1, dict(id="manta_colo", tipo="gm_manta", x=0.0, y=0.0, escala=1.0, camada="topo", sombra=False,
                                             flutua="no colo do Riley", permite_sobre_rosto=True, acoes=[]))

# ------------------------------------------------------------------ monta
G = "assets/sfx/earshot/grilos_noite.wav"
sfx = [["whoosh", 0.05, 0.4], [[G, 2.0, 3.0, 0.4], 0.0, 0.35], ["ding", 1.2, 0.22],
       [["assets/sfx/earshot/brilho.wav", 0, 0.78, 0.1], round(T2 + 0.4, 2), 0.35],
       ["whoosh", T3, 0.45], ["tum", round(T3 + 0.9, 2), 0.55], ["procedural:zumbido", round(T4 + 0.2, 2), 0.3],
       ["assets/sfx/earshot/rocha_racha.wav", round(crack - 0.15, 2), 1.0], ["tum", round(crack, 2), 0.5],
       [["assets/sfx/earshot/brilho.wav", 0, 0.78, 0.1], round(T6 + 0.6, 2), 0.35],
       [[G, 8.0, 3.0, 0.4], T7, 0.35], ["whoosh", round(T7 + 2.0, 2), 0.35],
       ["whoosh", round(T8 + 0.2, 2), 0.35], ["pop", round(pega + 0.05, 2), 0.35], ["boing", round(T8 + 1.5, 2), 0.22]]
cfg = m.monta(sfx=[[a, round(b, 2), v] for a, b, v in sfx], musica=None, silencios=[], whoosh_nos_cortes=False, estilo="isometrico_lofi", cauda=0.08)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok", INI, FIM)

# decupagem reancorada nos tempos reais (a partir dos tempos que estiverem nela)
Dc = json.load(open(f"{HERE}/decupagem.json"))
if abs(Dc.get("duracao_s", 0) - round(FIM, 2)) > 0.05:
    for t, a, b in zip(Dc["trechos"], INI, FINS):
        va, vb = t["inicio"], t["fim"]
        f = lambda em: round(a + max(0.0, min(1.0, (em - va) / (vb - va))) * (b - a), 2) if em >= va else round(a + min(em, b - a), 2)
        for it in t.get("texto_tela", []) + t.get("sfx", []):
            it["em"] = f(it["em"])
        t["inicio"], t["fim"] = a, round(b, 2)
    Dc["duracao_s"] = round(FIM, 2)
    Dc["nota_tempo"] = "Reancorado no timing.json EN real."
    json.dump(Dc, open(f"{HERE}/decupagem.json", "w"), ensure_ascii=False, indent=1)
