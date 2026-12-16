"""cenas.json do 2026-12-17_H (NORAD Tracks Santa: a ligacao errada de 1955), mapa_antigo, lugares escritorio (sala de defesa) e sala (mesa de casa).
Derivado de decupagem.json T1..T16 = cenas 0..15, REANCORADO nas linhas do timing.json EN real (49,83 s). Posicoes em px de MUNDO (1080x1920); at() projeta pela camera da cena.
atalho: sem headset no motor (voluntarios atendem com o fone_preto na orelha); coronel de 3/4 = olhar de lado, quepe = `bone`; 'jornais' T11 = jornal_antigo girando; 'lapis' T6 = tracado do
numero feito no proprio jornal; radar/tel/trenó/recorte/icones/linha = kit2d/central_h.py (novo, com teste). Quando melhorar: headset e pose de costas no humano2."""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path[:0] = [os.path.join(REPO, "kit2d")]; sys.path.append(os.path.join(REPO, "kit"))
from moldes import C as MC
import biblioteca  # kit2d/biblioteca (antes do kit/decupagem, que poe kit/ na frente do path)
from moldes.C import Molde
from estilos import carregar
import estilos.investigacao_lugares as IL
import decupagem as D

QI = carregar("mapa_antigo")
TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
TR = DEC["trechos"]
FIM = round(TM["total"], 2)
PX, PY = 1080.0, 1920.0
MC.LUGARES["norad"] = dict(cenario="chapado", luz="noite", paleta="noite", extras={}, chao_y=IL.CH_SALA,
                           descricao="sala de defesa aerea 1955 em papel", superficies={"piso": 0, "mesa40": 1300, "mesa": 1255, "arquivo": 722})
m = Molde("norad", TM)
m.BASE.update({k: v[0] for k, v in IL.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin
L_ESC = "escritorio: sala de defesa aerea dos anos 1950 (mapa de guerra pregado, arquivos de gavetas, escrivaninha de metal, luz de abajur)"
L_SALA = "sala: mesa de cozinha de casa a noite (abajur, jornal aberto)"

# ---- cortes reancorados (linha i da fala = trecho i+1)
B = [0.0] + [round(TM["lines"][i]["start"] - 0.04, 2) for i in range(1, 16)] + [FIM]
EH = D.escala_motor(1.0, "frente", "humano"); EF = D.escala_motor(0.75, "meio", "humano")
PE = D.escala_motor(0.30, "frente", "pipo")
MED = (1.3, 0.5, 0.55)
DESK = (470, 1560)
TAMPO = 1300
PIPO_P = (860, 1655)


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, k=1.0, lay="fundo", sobre="piso", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", True)
    return m.obj(c, id, tipo, sx, sy, k * c.z, plano=lay, sobre=sobre, **kw)


def W1(c, id, tipo, wx, wy, k=1.0, lay="fundo", motivo="pendurado/preso/segurado", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, k * c.z, plano=lay, parede=True, flutua=motivo, **kw)


def hum(c, id, wx, wy, perfil, esc=None, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, (esc or EH) * c.z, acoes=acoes or [], sobre="piso", **dict(perfil, **kw))


def pipo(c, wx=PIPO_P[0], wy=PIPO_P[1], acoes=None, forma=None, olhar="esq", sobre="piso", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra_larg", 2.3)
    kw.setdefault("acessorio", "chapeu_detetive")
    return m.pipo(c, sx, sy, PE * c.z, acoes=acoes or [], forma=forma, olhar=olhar, sobre=sobre, **kw)


def T(c, id, s, em, sy=0.125, tam=60, sai=None, **kw):
    kw.setdefault("som", None)
    d = m.texto(c, id, s, 0.5, sy, round(em, 2), tam=tam, cor="#FFD23F", sai=sai, **kw)
    d["_sy"] = sy
    return d


def pula(t, alt=0.03): return dict(em=round(t, 2), faz="pula", altura=alt)
def muda(t, prop, para, dur=0.3): return dict(em=round(t, 2), faz="muda", prop=prop, para=para, dur=dur)


SOLD = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#5B6B7F", calca="#3E4B5E", sapato="#2B2B2B", manga="curta")
CORO = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="grisalho", pele="media", roupa="#2E3A4F", calca="#232C3D", sapato="#1E1E24", manga="longa", bone="#2E3A4F", gravata=True)
VOLA = dict(idade="adulto", corpo="medio", cabelo="coque", cabelo_cor="ruivo", pele="clara", roupa="#B5452B", calca="#4A4650", sapato="#3A2E2E", manga="longa")
VOLB = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="preto", pele="escura", roupa="#2E8B57", calca="#3A3A44", sapato="#2B2B2B", manga="curta")

# ---- geometria do mapa de guerra (mundo): retangulo 300..770 x 290..700; Polo Norte do trenó = mar claro abaixo-esquerda das ilhas
TRENO0 = (445, 640)
ROTA = [(380, 520), (470, 450), (560, 500), (640, 430), (700, 470)]


def cam_de(i, de, pa=None):
    c = m.cam(*de)
    if pa is None:
        return c, None
    return c, pa


def cena(i, de, pa, fundo, pers, frente, tx, lugar=L_ESC, **kw):
    """de/pa = (zoom, cx, cy); os textos acompanham a camera (ficam parados na tela)."""
    c = m.cam(*de)
    return c


def monta_cena(i, c, pa, fundo, pers, frente, tx, lugar=L_ESC, **kw):
    t0 = B[i]; d = round(B[i + 1] - t0, 2)
    ac = []
    if pa and tuple(pa) != (c.z, c.cx, c.cy):
        ac = [dict(em=t0, faz="zoom", para=pa[0], dur=d), dict(em=t0, faz="pan", para=[pa[1], pa[2]], dur=d)]
        c2 = m.cam(*pa)
        for e in tx:
            e.setdefault("acoes", []).append(dict(em=t0, faz="move", para=[round(v, 4) for v in c2.mundo(0.5, e["_sy"])], dur=d))
    for e in tx:
        e.pop("_sy", None)
    leg = TR[i]["legenda"]
    m.cena(t0, c, f"{TR[i]['id']} {TR[i]['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=lugar, acoes=ac, **kw)


# ---- pecas comuns
def mapa_treno(c, ang=None, pos=None, acoes=None, id="treno"):
    x, y = pos or TRENO0
    return W1(c, id, "treno_pin", x, y, 1.6, lay="fundo", motivo="alfinete preso no mapa da parede", acoes=acoes or [])


def mesa(c, cartoes=0.0, k=1.0, x=DESK[0], y=DESK[1], **kw):
    return O(c, "mesa", "escrivaninha_40", x, y, k, lay="frente", cartoes=cartoes, **kw)


def tel(c, fone=1.0, toca=0.0, x=300, **kw):
    return O(c, "tel", "telefone_preto", x, TAMPO + 2, 0.8, lay="frente", sobre="mesa40", sombra=False, fone=fone, toca=toca, **kw)


def fone_orelha(c, id, wx, wy, onda=0.0, rot=-62, k=0.7, acoes=None):
    return W1(c, id, "fone_preto", wx, wy, k, lay="frente", motivo="fone na mao/orelha de quem atende", onda=onda, inclina=rot, acoes=acoes or [])


def radar(c, x=215, y=1300):
    return O(c, "radar", "radar", x, y, 0.8, lay="fundo")


# =========================================================== T1 (QUADRO 0 = T16)
CE = MED
c, pa = m.cam(*CE), None
def sala_soldado(c, expr="surpreso", fone_x=410, onda=1.0, pipo_kw=None, sx=360, ac_s=None):
    pers = [hum(c, "soldado", sx, 1500, SOLD, pose="sentado", expressao=expr, olhar="baixo", acoes=ac_s or []),
            pipo(c, **dict(dict(olhar="esq", sobrancelha=-0.3, boca="reta"), **(pipo_kw or {})))]
    fr = [mesa(c), tel(c, fone=0.0), fone_orelha(c, "fone", fone_x, 1190, onda=onda, rot=-10, k=0.8)]
    return pers, fr
pers, fr = sala_soldado(c)
fundo = [mapa_treno(c), radar(c)]
tx = [T(c, "t1", {"en": "ARE YOU SANTA?", "pt": "É O PAPAI NOEL?"}, 0.1, tam=64, som="pop2")]
monta_cena(0, c, pa, fundo, pers, fr, tx)

# =========================================================== T2 centro de defesa aerea
c = m.cam(1.3, 0.5, 0.55); pa = (1.1, 0.5, 0.52)
pers, fr = sala_soldado(c, expr="surpreso", onda=0.0)
fundo = [mapa_treno(c), radar(c)]
tx = [T(c, "t2", {"en": "AIR DEFENSE · 1955", "pt": "DEFESA AÉREA · 1955"}, B[1] + 0.1, tam=58, som="pop2")]
monta_cena(1, c, pa, fundo, pers, fr, tx)

# =========================================================== T3 o coronel pega o fone
c = m.cam(*MED); pa = None
pers = [hum(c, "soldado", 230, 1500, SOLD, pose="em_pe", expressao="nervoso", olhar="dir"),
        hum(c, "coronel", 520, 1500, CORO, pose="sentado", expressao="neutro", olhar="esq"),
        pipo(c, 860, 1655, olhar="esq", sobrancelha=1.2, boca="o", acoes=[dict(em=round(B[2] + 0.2, 2), faz="treme", dur=0.6, forca=0.008)])]
fr = [mesa(c), tel(c, fone=0.0), fone_orelha(c, "fone", 380, 1200, onda=0.6, rot=-10, k=0.8, acoes=[dict(em=round(B[2] + 0.15, 2), faz="move", para=list(at(c, 470, 1160)), dur=0.5, curva="suave")] if False else [])]
monta_cena(2, c, pa, [mapa_treno(c)], pers, fr, [])

# =========================================================== T4 acha que e' trote
c = m.cam(*MED); pa = (1.5, 0.52, 0.55)
t_pr = tw(3, "prank")
pers = [hum(c, "coronel", 520, 1500, CORO, pose="sentado", expressao="bravo", olhar="esq"),
        pipo(c, 800, 1655, olhar="esq", sobrancelha=0.6, boca="reta", acoes=[muda(B[3] + 0.5, "inclina", -6, 0.3), muda(B[3] + 1.4, "inclina", 6, 0.3)])]
fr = [mesa(c), tel(c, fone=0.0), fone_orelha(c, "fone", 560, 1030, rot=20, k=0.8)]
tx = [T(c, "t4", {"en": "PRANK?", "pt": "TROTE?"}, t_pr, tam=76, som="pop2")]
monta_cena(3, c, pa, [mapa_treno(c)], pers, fr, tx)

# =========================================================== T5 a crianca e' de verdade (recorte da casa)
c = m.cam(*MED); pa = None
pers = [hum(c, "coronel", 400, 1500, CORO, pose="sentado", expressao="feliz", olhar="dir"),
        pipo(c, 860, 1655, olhar="esq", sobrancelha=0.8, boca="sorriso", acoes=[muda(B[4] + 0.4, "inclina", -8, 0.3)])]
fr = [mesa(c), tel(c, fone=0.0), fone_orelha(c, "fone", 440, 1030, rot=20, k=0.8),
      W1(c, "recorte", "recorte_casa", 800, 1060, 1.0, lay="frente", motivo="balao-recorte da casa da crianca", acoes=[dict(em=round(B[4] + 0.1, 2), faz="entra", jeito="pop", som="pop")])]
monta_cena(4, c, pa, [mapa_treno(c)], pers, fr, [])

# =========================================================== T6 o anuncio da Sears (mesa de casa)
c = m.cam(1.5, 0.5, 0.6); pa = (1.8, 0.5, 0.62)
fundo = []
fr = [O(c, "mesa_casa", "mesa_longa", 540, 1500, 1.0, lay="frente", sombra=False),
      W1(c, "jornal", "jornal_antigo", 520, 1190, 1.0, lay="frente", motivo="jornal aberto sobre a mesa", manchete={"en": "CALL SANTA", "pt": "LIGUE PRO PAPAI NOEL"}, inclina=-3,
         acoes=[dict(em=B[5], faz="entra", jeito="pop", som=None)])]
pers = [pipo(c, 800, 1255, olhar="esq", sobrancelha=0.8, boca="sorriso", sobre="mesa", acoes=[muda(B[5] + 0.8, "inclina", -10, 0.3)])]
tx = [T(c, "t6", {"en": "CALL SANTA!", "pt": "LIGUE PRO PAPAI NOEL!"}, tw(5, "Santa") - 0.8 if False else B[5] + 0.3, tam=64, som="pop2")]
monta_cena(5, c, pa, fundo, pers, fr, tx, lugar=L_SALA)

# =========================================================== T7 um numero errado tocou aqui
c = m.cam(1.15, 0.42, 0.55); pa = (1.15, 0.58, 0.55)
t_w = tw(6, "wrong")
pers = [hum(c, "coronel", 520, 1500, CORO, pose="sentado", expressao="neutro", olhar="esq"),
        pipo(c, 860, 1655, olhar="esq", sobrancelha=0.5, boca="reta", acoes=[muda(B[6] + 1.2, "inclina", 8, 0.3)])]
fr = [mesa(c), tel(c, fone=1.0, toca=1.0),
      W1(c, "linha", "linha_telefone", 160, 1080, 1.0, lay="frente", motivo="linha pontilhada do jornal ate o telefone", u=0.0, acoes=[muda(B[6] + 0.1, "u", 1.0, 0.9)])]
tx = [T(c, "t7", {"en": "WRONG NUMBER", "pt": "NÚMERO ERRADO"}, t_w, tam=64, som="pop2")]
monta_cena(6, c, pa, [mapa_treno(c)], pers, fr, tx)

# =========================================================== T8 o que um coronel faz?
c = m.cam(*MED); pa = (1.6, 0.54, 0.58)
pers = [hum(c, "coronel", 520, 1500, CORO, pose="sentado", expressao="neutro", olhar="esq"),
        pipo(c, 800, 1655, olhar="esq", sobrancelha=0.8, boca="o", acoes=[])]
fr = [mesa(c), tel(c, fone=0.0), fone_orelha(c, "fone", 560, 1030, rot=20, k=0.8)]
monta_cena(7, c, pa, [mapa_treno(c)], pers, fr, [])

# =========================================================== T9 ele entra na brincadeira
c = m.cam(*MED); pa = None
pers = [hum(c, "coronel", 520, 1500, CORO, pose="sentado", expressao="feliz", olhar="esq"),
        pipo(c, 860, 1655, olhar="esq", sobrancelha=1.2, boca="sorriso", acoes=[pula(B[8] + 0.3, 0.02)])]
fr = [mesa(c), tel(c, fone=0.0), fone_orelha(c, "fone", 560, 1030, rot=20, k=0.8)]
monta_cena(8, c, pa, [mapa_treno(c)], pers, fr, [])

# =========================================================== T10 na vespera, a base avisa os jornais: rastreando o trenó
c = m.cam(1.3, 0.5, 0.5); pa = (1.45, 0.56, 0.46)
t_tr = tw(9, "tracking")
seg = [TRENO0] + ROTA
tm_ = [round(B[9] + 0.4 + k * (B[10] - B[9] - 1.0) / (len(seg) - 1), 2) for k in range(len(seg))]
mov = [dict(em=tm_[k], faz="move", para=[round(seg[k + 1][0] / PX, 4), round(seg[k + 1][1] / PY, 4)], dur=round(tm_[k + 1] - tm_[k] if k + 1 < len(tm_) else 0.7, 2), curva="suave")
       for k in range(len(seg) - 1)]
fundo = [mapa_treno(c, acoes=mov)]
pers = [pipo(c, 725, TAMPO, olhar="esq", sobrancelha=1.0, boca="sorriso", sobre="mesa40", aponta_para=[-0.5, -0.9])]
fr = [mesa(c, cartoes=0.0)]
tx = [T(c, "t10", {"en": "TRACKING SANTA'S SLEIGH", "pt": "RASTREANDO O TRENÓ"}, t_tr, tam=54, som="pop2")]
monta_cena(9, c, pa, fundo, pers, fr, tx)

# =========================================================== T11 manchetes pelo pais
c = m.cam(1.15, 0.5, 0.55); pa = None
fundo = [mapa_treno(c)]
pers = [pipo(c, 860, 1655, olhar="cima", sobrancelha=1.0, boca="sorriso", acoes=[pula(B[10] + 0.5, 0.03)])]
fr = [mesa(c)]
for k in range(4):
    sx0 = 220 + 190 * k
    fr.append(W1(c, f"jornal{k}", "jornal_antigo", sx0, 1000, 0.55, lay="frente", motivo="jornais voando", manchete={"en": "SANTA!", "pt": "PAPAI NOEL!"},
                 inclina=-14 + 9 * k, acoes=[dict(em=round(B[10] + 0.1 * k, 2), faz="entra", jeito="pop", som=None)]))
monta_cena(10, c, pa, fundo, pers, fr, [])

# =========================================================== T12 no ano seguinte, de novo
c = m.cam(*MED); pa = None
t_n = tw(11, "next")
mov = []
for r in range(2):
    base = B[11] + 0.2 + r * 1.6
    for k in range(len(ROTA) - 1):
        mov.append(dict(em=round(base + k * 0.4, 2), faz="move", para=[round(ROTA[k + 1][0] / PX, 4), round(ROTA[k + 1][1] / PY, 4)], dur=0.4, curva="linear"))
    mov.append(dict(em=round(base + 1.55, 2), faz="move", para=[round(ROTA[0][0] / PX, 4), round(ROTA[0][1] / PY, 4)], dur=0.05, curva="linear"))
fundo = [mapa_treno(c, pos=ROTA[0], acoes=mov)]
fr = [mesa(c)]
for k, ano in enumerate(("1956", "1957", "1958")):
    t_a = round(B[11] + 0.2 + k * 1.2, 2)
    fr.append(W1(c, f"cal{ano}", "calendario", 540, 1040, 0.5, lay="fundo", motivo="folhas de calendario de parede", titulo=ano, cor="#B5452B",
                 acoes=[dict(em=t_a, faz="entra", jeito="pop", som=None)] + ([dict(em=round(t_a + 1.1, 2), faz="sai", jeito="pop")] if k < 2 else [])))
pers = [pipo(c, 860, 1655, olhar="cima", sobrancelha=0.4, boca="o", acoes=[muda(B[11] + 1.5, "inclina", -8, 0.3), muda(B[11] + 3.0, "inclina", 8, 0.3)])]
monta_cena(11, c, pa, fundo, pers, fr, [])

# =========================================================== T13 hoje: a sala acesa, 70 anos depois (Pipo estoura)
c = m.cam(1.3, 0.5, 0.52); pa = (1.1, 0.5, 0.52)
t_ny = tw(12, "NORAD") - 0.3
fundo = [mapa_treno(c, pos=TRENO0)]
pers = [hum(c, "voluntaria", 250, 1470, VOLA, esc=EF, pose="sentado", expressao="feliz", olhar="camera"),
        hum(c, "voluntario", 760, 1470, VOLB, esc=EF, pose="sentado", expressao="feliz", olhar="camera"),
        pipo(c, 860, 1655, olhar="camera", sobrancelha=1.2, boca="o",
             acoes=[dict(em=round(t_ny - 0.9, 2), faz="treme", dur=0.8, forca=0.008), dict(em=round(t_ny, 2), faz="estoura", som="estouro")])]
fr = [O(c, "mesa_a", "escrivaninha_40", 240, 1560, 0.75, lay="frente"), O(c, "mesa_b", "escrivaninha_40", 750, 1560, 0.75, lay="frente")]
tx = [T(c, "t13", {"en": "70 YEARS", "pt": "70 ANOS"}, B[12] + 0.3, tam=72, som="pop2")]
monta_cena(12, c, pa, fundo, pers, fr, tx, brilho=1.12)

# =========================================================== T14 380.000 ligacoes
c = m.cam(1.1, 0.46, 0.52); pa = (1.1, 0.54, 0.52)
t_n3 = tw(13, "three")
fundo = [mapa_treno(c, pos=TRENO0)]
pers = [hum(c, "voluntaria", 250, 1470, VOLA, esc=EF, pose="sentado", expressao="gargalhada", olhar="camera"),
        hum(c, "voluntario", 760, 1470, VOLB, esc=EF, pose="sentado", expressao="gargalhada", olhar="camera"),
        pipo(c, 860, 1655, forma="pipoca", olhar="cima", sobrancelha=1.0, boca="sorriso", acoes=[pula(B[13] + 0.5, 0.04), pula(B[13] + 1.4, 0.04), pula(B[13] + 2.3, 0.04)])]
fr = [O(c, "mesa_a", "escrivaninha_40", 240, 1560, 0.75, lay="frente"), O(c, "mesa_b", "escrivaninha_40", 750, 1560, 0.75, lay="frente"),
      W1(c, "icones", "icones_toque", 520, 1050, 1.3, lay="frente", motivo="icones de telefone tocando"),
      fone_orelha(c, "fone_a", 300, 1090, rot=-62, k=0.55), fone_orelha(c, "fone_b", 700, 1090, rot=62, k=0.55)]
tx = [T(c, "t14", {"en": "380,000 CALLS", "pt": "380 MIL LIGAÇÕES"}, t_n3 - 0.2, tam=64, som="pop2")]
monta_cena(13, c, pa, fundo, pers, fr, tx, brilho=1.12)

# =========================================================== T15 tudo porque um coronel nao desligou
c = m.cam(*MED); pa = None
pers = [hum(c, "coronel", 520, 1500, CORO, pose="sentado", expressao="feliz", olhar="esq"),
        pipo(c, 860, 1655, forma="pipoca", olhar="esq", sobrancelha=0.8, boca="sorriso", acoes=[])]
fr = [mesa(c), tel(c, fone=0.0), fone_orelha(c, "fone", 560, 1030, rot=20, k=0.8)]
monta_cena(14, c, pa, [mapa_treno(c)], pers, fr, [])

# =========================================================== T16 = QUADRO 0 (loop) + assinatura
c = m.cam(*MED); pa = None
t_ask = tw(15, "ask")
pers, fr = sala_soldado(c, expr="surpreso", fone_x=410, onda=0.0,
                        pipo_kw=dict(forma="pipoca", olhar="camera", boca="reta", aponta_para=[-0.3, -0.3],
                                     acoes=[muda(B[15] + 0.3, "sobrancelha", 1.0, 0.2),
                                            dict(em=round(FIM - 1.0, 2), faz="pula", altura=0.03, som=None), dict(em=round(FIM - 0.8, 2), faz="pisca", dur=0.3),
                                            dict(em=round(FIM - 0.7, 2), faz="estoura", som="estouro")]))
fr[1] = tel(c, fone=1.0, toca=0.0)
fr = [fr[0], fr[1]]
fundo = [mapa_treno(c), radar(c)]
tx = [T(c, "t16", {"en": "Spot the sleigh in frame one?", "pt": "Viu o trenó no 1º quadro?"}, t_ask + 0.1, tam=52, som="pop2")]
monta_cena(15, c, pa, fundo, pers, fr, tx)

# =========================================================== monta
A = "assets/sfx/"
S = dict(whoosh=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.35), carimbo=(A + "100-cc0-sfx-2/sfx100v2_hit_01.ogg", 0.3),
         tum=(A + "escritorio-cc0/tum.wav", 0.3), pagina=(A + "escritorio-cc0/folha.wav", 0.3), risco=(A + "escritorio-cc0/riscar.wav", 0.3),
         telefone_tocando=(A + "earshot/telefone_tocando.wav", 0.35), radar_ping=(A + "earshot/radar_ping.wav", 0.25), sino_treno=(A + "earshot/sino_treno.wav", 0.25),
         maquina_escrever=(A + "earshot/maquina_escrever.wav", 0.25), riser=(A + "memes/riser.ogg", 0.25), ding=(A + "3-pop-sounds/pop3.ogg", 0.3))
sfx = []
for i, t in enumerate(TR):
    for s in t["sfx"]:
        if s["som"] in S:
            off = round(s["em"] - t["inicio"], 2)
            sfx.append([S[s["som"]][0], round(min(B[i] + off, FIM - 0.3), 2), S[s["som"]][1]])
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="mapa_antigo", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
