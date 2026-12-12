"""cenas.json do 2026-12-13_C (solsticio x por do sol mais cedo), estilo aquarela. Derivado de decupagem.json (T1..T8), reancorado no timing.json EN real.
Elementos novos: kit2d/estilos/aquarela_solsticio.py (saida_noite/rebobina/dia, skyline_nyc, quarto_manha + objetos). Posicoes em px de MUNDO (1080x1920)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar
import decupagem as D

AQ = carregar("aquarela")
TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0
MC.LUGARES["solsticio"] = dict(cenario="chapado", luz="noite", paleta="mostarda", extras={}, chao_y=1650,
                               descricao="aquarela: saida do escritorio", superficies={"piso": 0})
m = Molde("solsticio", TM)
m.BASE.update({k: v[0] for k, v in AQ.BASE_SOMBRA.items()})
tw = m.tw

T2 = round(m.lin(1) - 0.04, 2); T3 = round(m.lin(2) - 0.04, 2); T4 = round(m.lin(3) - 0.04, 2); T5 = round(m.lin(4) - 0.04, 2)
T6 = round(m.lin(5) - 0.04, 2); T7 = round(m.lin(6) - 0.04, 2); T8 = round(m.lin(7) - 0.04, 2)

E_DANA = D.escala_motor(1.0, "frente", "humano")
E_PIPO = D.escala_motor(0.30, "frente", "pipo")
DANA = dict(idade="adulto", corpo="medio", cabelo="coque", cabelo_cor="castanho", pele="media", roupa="#B5452F", calca="#2B3A67", sapato="#3A2E52", manga="longa")
DANA_P = (423, 1617)
PIPO_P = (700, 1650)
LAMPA = (PIPO_P[0] - 12, PIPO_P[1] - 62 * E_PIPO * 1.3 / 1.3 * 3.2)     # lanterna na testa da espiga (mundo)
CAL = (245, 1056, 0.85)                                                  # calendario: x, y, escala
CART = (706, 1290, 0.62)                                                 # cartaz: centro em x<=0,78 da tela (zoom 1,3-1,4), 2 linhas dentro do papel
RUA = "saida_noite: saida do escritorio para a rua, noite as 4:28 pm"


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, e=1.0, lay="fundo", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, e * c.z, plano=lay, parede=True, flutua="apoiado: " + id, sombra=False, **kw)


def T(c, id, s, sx, sy, em, tam=64, cor="#FFD23F", **kw):
    kw.setdefault("som", "pop2")
    d = m.texto(c, id, s, sx, sy, em, tam=tam, cor=cor, **kw)
    return d


def mao(wx, wy, pes, e=E_DANA):
    return [round((wx - pes[0]) / e), round((wy - (pes[1] - 338 * e)) / e)]


def dana(c, wx=DANA_P[0], wy=DANA_P[1], acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    d = dict(DANA); d.update(kw)
    return m.humano(c, "dana", sx, sy, E_DANA * c.z, acoes=acoes or [], sobre="piso", **d)


def pipo(c, wx, wy, forma=None, olhar="esq", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("acessorio", "lanterna_cabeca")
    return m.pipo(c, sx, sy, E_PIPO * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


def calendario(c, acoes=None, **kw):
    kw.setdefault("mes", {"en": "DEC", "pt": "DEZ"})
    return O(c, "calendario", "calendario_dez", CAL[0], CAL[1], CAL[2], acoes=acoes or [], **kw)


def cartaz(c, acoes=None, **kw):
    return O(c, "cartaz", "cartaz_aq", CART[0], CART[1], CART[2], acoes=acoes or [],
             texto={"en": "SOLSTICE = DARKEST EVENING", "pt": "SOLSTÍCIO = TARDE MAIS ESCURA"}, **kw)


def cafe(c, hx, hy):
    return O(c, "cafe", "xicara_aq", hx, hy, 0.55, lay="frente")


def feixe(c, dx, dy, forca=1.0, acoes=None, larg=60):
    return O(c, "feixe", "feixe_lanterna", LAMPA[0], LAMPA[1], 1.0, lay="fundo", dx=dx, dy=dy, larg=larg, forca=forca, lampada=False, acoes=acoes or [])


HAND = (478, 1372)
PIPO_COM_CAFE = mao(*HAND, DANA_P)

# ------------------------------------------------------------------ T1 (quadro 0)
t_click = round(0.6, 2)
c = m.cam(1.3, 0.5, 0.55)
p = [dana(c, mao_d=PIPO_COM_CAFE, expressao="surpreso", olhar="dir")]
fr = [cafe(c, *HAND),
      pipo(c, *PIPO_P, olhar="esq", boca="o", sobrancelha=1.0, acoes=[dict(em=t_click, faz="pula", altura=0.015, som=None)])]
fu = [calendario(c), cartaz(c), feixe(c, -300, -60, forca=0.0, acoes=[dict(em=t_click, faz="muda", prop="forca", para=1.0, dur=0.12)])]
tx = [T(c, "t1", {"en": "THE DARKEST EVENING?", "pt": "A TARDE MAIS ESCURA?"}, 0.5, 0.13, 0.0, som=None)]
tx[0]["acoes"] = []
tx[0]["acoes"] = [dict(em=0.0, faz="entra", jeito="pop")]
m.cena(0, c, "T1 You think the solstice has the earliest sunset", fundo=fu, personagem=p, frente=fr, textos=tx, lugar=RUA,
       acoes=[dict(em=0.0, faz="zoom", para=1.4, dur=round(T2 - 0.05, 2))])   # push-in lento 1,3 -> 1,4 (QA 13/12)
m.cenas[-1]["_leg"] = "T1"

# ------------------------------------------------------------------ T2: pan para o calendario, o feixe leva o olho do 8 ao 21
c = m.cam(1.5, 0.4, 0.55)
cal0 = (CAL[0] - 56 * CAL[2], CAL[1] - 18 * CAL[2]); cal1 = (CAL[0] - 84 * CAL[2], CAL[1] + 42 * CAL[2])
tb = round(T2 + 0.3, 2)
p = [dana(c, pose="apontando", mao_d=mao(cal1[0] + 40, cal1[1] + 10, DANA_P), expressao="feliz", olhar="esq")]
fr = [pipo(c, *PIPO_P, olhar="esq", boca="sorriso", sobrancelha=0.4)]
fu = [calendario(c, acoes=[dict(em=tb, faz="muda", prop="foco", para=21.0, dur=1.1, curva="linear"), dict(em=tb + 1.15, faz="muda", prop="lua", para=1.0, dur=0.35, som="pop", volume=0.35)], foco=8.0),
      cartaz(c),
      feixe(c, cal0[0] - LAMPA[0], cal0[1] - LAMPA[1],
            acoes=[dict(em=tb, faz="muda", prop="dx", para=cal1[0] - LAMPA[0], dur=1.1, curva="linear"), dict(em=tb, faz="muda", prop="dy", para=cal1[1] - LAMPA[1], dur=1.1, curva="linear")])]
tx = [T(c, "t2", {"en": "DEC 21 = SHORTEST DAY", "pt": "21/12 = DIA MAIS CURTO"}, 0.5, 0.13, round(T2 + 0.1, 2))]
m.cena(T2, c, "T2 So the shortest day goes dark first", fundo=fu, personagem=p, frente=fr, textos=tx, lugar="saida_noite: o feixe da lanterna no calendario")
m.cenas[-1]["acoes"] = [dict(em=T2, faz="zoom", para=1.3, dur=0.1)] if False else []

# ------------------------------------------------------------------ T3: o ceu e as folhas voltam; a Pipo estoura
c = m.cam(1.3, 0.5, 0.55)
t_wk = tw(2, "week")
p = [dana(c, mao_d=PIPO_COM_CAFE, expressao="surpreso", olhar="dir", acoes=[dict(em=T3 + 0.2, faz="expressao", para="surpreso", dur=0.2)])]
fr = [cafe(c, *HAND),
      pipo(c, *PIPO_P, olhar="esq", boca="o", sobrancelha=1.1,
           acoes=[dict(em=round(t_wk - T3 + 0.1, 2) if False else round(t_wk + 0.05 - 0.0, 2), faz="estoura", som="estouro")])]
fu = [calendario(c, foco=21.0, lua=1.0, acoes=[dict(em=T3 + 0.2, faz="muda", prop="foco", para=8.0, dur=1.6, curva="linear", som="pagina", volume=0.5),
                                               dict(em=T3 + 0.2, faz="muda", prop="lua", para=0.0, dur=0.4)]), cartaz(c)]
tx = [T(c, "t3", {"en": "EARLIEST SUNSET: LAST WEEK", "pt": "PÔR DO SOL MAIS CEDO: SEMANA PASSADA"}, 0.5, 0.13, round(T3 + 0.2, 2), tam=56, som=None)]
m.cena(T3, c, "T3 But in most of the U.S., it came last week", fundo=fu, personagem=p, frente=fr, textos=tx, lugar="saida_rebobina: o ceu volta da noite ao entardecer")

# ------------------------------------------------------------------ T4: skyline de NY, relogio 4:28
SOL = (690, 1120)
RELOGIO = (780, 1720)
DANA4 = (330, 1728)
PIPO4 = (930, 1760)
c = m.cam(1.0, 0.5, 0.5)
ce = m.cam(1.12, 0.55, 0.5)
sol = lambda cc, acoes=None, **kw: O(cc, "sol", "sol_aq", SOL[0], SOL[1], 1.0, lay="fundo", acoes=acoes or [], **kw)
sky = lambda cc: O(cc, "skyline", "skyline_aq", 540, 1330, 1.0, lay="fundo")
rel = lambda cc, hora=4.467, acoes=None: O(cc, "relogio", "relogio_poste", RELOGIO[0], RELOGIO[1], 0.9, lay="fundo", hora=hora, acoes=acoes or [])
p = [dana(c, DANA4[0], DANA4[1], expressao="surpreso", olhar="cima", pose="em_pe")]
fr = [pipo(c, *PIPO4, forma="pipoca", olhar="esq", boca="sorriso", sobrancelha=0.7, aponta_para=[-0.9, -0.5], acoes=[dict(em=tw(3, "December"), faz="pula", altura=0.02, som=None)])]
tx = [T(c, "t4", {"en": "NYC: 4:28 PM, ~DEC 8", "pt": "NOVA YORK: 16h28, ~8/12"}, 0.5, 0.13, round(T4 + 0.1, 2), tam=56, extra={"sub": {"en": "", "pt": ""}})]
m.cena(T4, c, "T4 New York's bottomed out around December eighth", fundo=[sol(c), sky(c), rel(c)], personagem=p, frente=fr, textos=tx, lugar="skyline_nyc: skyline de Nova York ao entardecer",
       acoes=[dict(em=T4, faz="zoom", para=1.12, dur=2.4), dict(em=T4, faz="pan", para=[0.55, 0.5], dur=2.4)])

# ------------------------------------------------------------------ T5: carimbos 8, 10, 12; o sol sobe um fio, o relogio passa para 4:29
c = m.cam(1.12, 0.55, 0.5)
dur5 = T6 - T5
stamps = []
for i, d_ in enumerate((8, 10, 12)):
    ti = round(T5 + 0.1 + i * (dur5 - 0.2) / 3, 2)
    stamps.append(O(c, f"carimbo{d_}", "carimbo_dia", 260, 800, 1.1, lay="fundo", dia=str(d_),
                    acoes=[dict(em=ti, faz="entra", jeito="pop", dur=0.2, som="pop2", volume=0.3), dict(em=round(ti + (dur5 - 0.2) / 3 - 0.08, 2), faz="sai", jeito="pop")]))
sun_up = [dict(em=round(T5 + 0.1 + i * (dur5 - 0.2) / 3, 2), faz="move", para=[round(c.mundo(*at(c, SOL[0], SOL[1] - 14 * (i + 1)))[0], 4), round(c.mundo(*at(c, SOL[0], SOL[1] - 14 * (i + 1)))[1], 4)], dur=0.3) for i in range(3)]
p = [dana(c, DANA4[0], DANA4[1], expressao="feliz", olhar="cima", pose="em_pe")]
fr = [pipo(c, *PIPO4, forma="pipoca", olhar="esq", boca="sorriso", sobrancelha=0.5, aponta_para=[-0.9, -0.5], acoes=[dict(em=T5 + 0.3 + i * 0.5, faz="pula", altura=0.03, som=None) for i in range(3)])]
m.cena(T5, c, "T5 So it's already creeping later", fundo=[sol(c, acoes=sun_up), sky(c), rel(c, acoes=[dict(em=T5 + 0.2, faz="muda", prop="hora", para=4.483, dur=1.0)])] + stamps,
       personagem=p, frente=fr, lugar="skyline_nyc: skyline de Nova York ao entardecer")

# ------------------------------------------------------------------ T6: quarto as 7h, Dana na cama, despertador
c = m.cam(1.0, 0.5, 0.55)
BED = (560, 1650)
t_jan = tw(5, "January")
p = [dana(c, BED[0] - 30, BED[1] - 60, pose="deitado", expressao="neutro", olhar="camera", acoes=[dict(em=T6 + 0.5, faz="expressao", para="surpreso", dur=0.2)])]
fu = [O(c, "janela", "janela_quarto", 560, 770, 1.0, lay="fundo"), O(c, "cama", "cama_aq", BED[0], BED[1], 1.0, lay="fundo"),
      O(c, "mesinha", "mesinha_aq", 180, 1650, 1.0, lay="fundo"),
      O(c, "despertador", "despertador_aq", 180, 1415, 0.9, lay="fundo", toca=1.0, acoes=[dict(em=T6 + 2.2, faz="muda", prop="toca", para=0.0, dur=0.1)])]
fr = [O(c, "cobertor", "cobertor_aq", BED[0] - 10, BED[1] - 10, 1.0, lay="frente"),
      pipo(c, 900, 1720, forma="pipoca", olhar="esq", boca="o", sobrancelha=0.2, acoes=[dict(em=T6 + 0.8, faz="pula", altura=0.02, som=None)])]
tx = [T(c, "t6", {"en": "LATEST SUNRISE: ~JAN 5", "pt": "NASCER MAIS TARDE: ~5/1"}, 0.5, 0.13, round(T6 + 0.1, 2), tam=56, som=None)]
m.cena(T6, c, "T6 But sunrise keeps sliding later until early January", fundo=fu, personagem=p, frente=fr, textos=tx, lugar="quarto_manha: quarto as 7 da manha, janela ainda noite",
       acoes=[dict(em=T6, faz="zoom", para=1.1, dur=round(T7 - T6 - 0.05, 2))])   # push-in lento 1,0 -> 1,1 (QA 13/12)

# ------------------------------------------------------------------ T7: meio-dia, o sol escorrega e a Pipo puxa
c = m.cam(1.0, 0.5, 0.5)
SOL7 = (520, 380)
PIPO7 = (720, 1740)
cab = (PIPO7[0] - SOL7[0], PIPO7[1] - 70 - SOL7[1])
t_dr = tw(6, "drifts")
sx_, sy_ = c.mundo(*at(c, SOL7[0] + 170, SOL7[1]))
sx0_, sy0_ = c.mundo(*at(c, SOL7[0], SOL7[1]))
sol7 = O(c, "sol", "sol_aq", SOL7[0], SOL7[1], 1.0, lay="fundo", corda=1.0, alvo_dx=cab[0], alvo_dy=cab[1],
         acoes=[dict(em=t_dr, faz="move", para=[round(sx_, 4), round(sy_, 4)], dur=0.9),
                dict(em=t_dr, faz="muda", prop="alvo_dx", para=cab[0] - 170, dur=0.9),
                dict(em=round(t_dr + 1.0, 2), faz="move", para=[round(sx0_, 4), round(sy0_, 4)], dur=0.5),
                dict(em=round(t_dr + 1.0, 2), faz="muda", prop="alvo_dx", para=cab[0], dur=0.5)])
rel7 = O(c, "relogio", "relogio_poste", 345, 1720, 0.9, lay="fundo", hora=12.0)
p = [dana(c, 486, 1766, expressao="surpreso", olhar="cima", pose="em_pe")]
fr = [pipo(c, *PIPO7, forma="pipoca", olhar="esq", boca="o", sobrancelha=0.8, mao_fechada=True, aponta_para=[-0.2, -0.95],
           acoes=[dict(em=round(t_dr + 1.0, 2), faz="pula", altura=0.03, som=None), dict(em=round(t_dr + 1.55, 2), faz="pula", altura=0.04, som=None)])]
tx = [T(c, "t7", {"en": "SUN'S NOON vs CLOCK NOON", "pt": "MEIO-DIA DO SOL x DO RELÓGIO"}, 0.5, 0.13, round(T7 + 0.1, 2), tam=54, som=None)]
m.cena(T7, c, "T7 because the Sun's noon drifts later on your clock", fundo=[sol7, rel7], personagem=p, frente=fr, textos=tx, lugar="saida_dia: meio-dia de inverno, ceu claro")

# ------------------------------------------------------------------ T8: volta ao quadro 0, a Pipo rasga o cartaz
c = m.cam(1.3, 0.5, 0.55)
t_rasga = round(T8 + 1.6, 2); t_perg = round(FIM - 1.55, 2)
p = [dana(c, mao_d=PIPO_COM_CAFE, expressao="surpreso", olhar="dir")]
pp = pipo(c, 770, 1650, olhar="dir", boca="sorriso_torto", sobrancelha=0.1, aponta_para=[0.8, -0.6], acoes=[dict(em=t_rasga, faz="pula", altura=0.02, som=None)])
fr = [cafe(c, *HAND), pp]
fu = [calendario(c), cartaz(c, acoes=[dict(em=t_rasga, faz="muda", prop="rasga", para=1.0, dur=0.6, curva="linear", som="papel", volume=0.6)], rasga=0.0),
      feixe(c, -300, -60, forca=1.0)]
tx = [T(c, "t8", {"en": "Who taught you this one?", "pt": "Quem te ensinou essa?"}, 0.5, 0.13, t_perg)]
m.cena(T8, c, "T8 So if you're still bracing for the darkest evening", fundo=fu, personagem=p, frente=fr, textos=tx, lugar=RUA)

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
# O3 (QA 13/12): whoosh so nos cortes T2 e T4 (4,19 e 9,37 s); nos outros, som do objeto que entra
sfx = [[A + "air-whoosh/whoosh_1passada.ogg", round(t_ - 0.12, 2), 0.2] for t_ in (T2, T4)]
sfx += [["procedural:folha", round(T3 - 0.12, 2), 0.5],                          # T3: folhas do calendario voltando
        [A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", round(T5 - 0.12, 2), 0.5],  # T5: tique do relogio
        [A + "earshot/despertador_toca.wav", round(T6 - 0.12, 2), 0.35],         # T6: despertador
        [A + "memes/boing.ogg", round(T7 - 0.12, 2), 0.3]]                       # T7: o sol preso na corda "boing"
sfx += [[A + "pop-sounds/pop3.ogg", t_click, 0.25]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="aquarela", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas; cortes", T2, T3, T4, T5, T6, T7, T8, "fim", FIM)

# ------------------------------------------------------------------ reancora a decupagem no timing real
dp = f"{HERE}/decupagem.json"
dc = json.load(open(dp))
cortes = [0.0, T2, T3, T4, T5, T6, T7, T8, round(FIM, 2)]
for i, tr in enumerate(dc["trechos"]):
    tr["inicio"], tr["fim"] = cortes[i], cortes[i + 1]
dc["duracao_s"] = round(FIM, 2)
json.dump(dc, open(dp, "w"), ensure_ascii=False, indent=1)
