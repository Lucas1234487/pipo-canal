"""cenas.json do 2026-12-11_M (Poinsettia Day), estilo aquarela. Derivado de decupagem.json (T1..T7), reancorado no timing.json EN.
Elementos novos: kit2d/estilos/aquarela_poinsettia.py. Posicoes em px de MUNDO (1080x1920): uma sala so, layout fixo, a camera muda."""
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
MC.LUGARES["apto_po"] = dict(cenario="chapado", luz="dia", paleta="mostarda", extras={}, chao_y=1128,
                             descricao="apto: sala em aquarela", superficies={"piso": 0, "tampo": 0})
m = Molde("apto_po", TM)
m.BASE.update({k: v[0] for k, v in AQ.BASE_SOMBRA.items()})
tw = m.tw
APTO = "apto: sala com janela da cidade com neve a direita, estante a esquerda, piso de madeira, tapete coral"

# cortes reancorados no timing real
T2 = round(m.lin(1) - 0.04, 2)
T3 = round(m.lin(2) - 0.04, 2)
T4 = round(tw(2, "It") - 0.04, 2)
T5 = round(m.lin(3) - 0.04, 2)
T6 = round(m.lin(4) - 0.04, 2)
T7 = round(m.lin(5) - 0.04, 2)

# ---- layout de MUNDO
JEN_FEET = 1491
MESA = (689, 1491)
TAMPO = 1270
PLANTA_E = 0.84                       # ~220 px de planta (bilhete: a regua 0,24 deixava o miolo ilegivel)
PIPO_CHAO = (860, 1595)
PIPO_TAMPO = (770, TAMPO)
E_JEN = D.escala_motor(1.0, "frente", "humano")
E_PIPO = D.escala_motor(0.30, "frente", "pipo")
CAIXA = (623, 1590)
JEN = dict(idade="adulto", corpo="medio", cabelo="coque", cabelo_cor="castanho", pele="clara", roupa="#2F6B4F", calca="#EFE3CC",
           sapato="#C8362E", manga="longa")


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, e=1.0, lay="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, e * c.z, plano=lay, parede=True, flutua="apoiado: " + id, sombra=False, **kw)


def T(c, id, s, sx, sy, em, tam=72, cor="#FFD23F", **kw):
    """Texto em posicao de TELA da camera c."""
    kw.setdefault("som", None)
    d = m.texto(c, id, s, sx, sy, em, tam=tam, cor=cor, **kw)
    if em <= 0.01:
        d["acoes"] = []
    return d


def mao(wx, wy, pes=(424, JEN_FEET), e=E_JEN):
    return [round((wx - pes[0]) / e), round((wy - (pes[1] - 338 * e)) / e)]


def jen(c, wx, wy=JEN_FEET, acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    d = dict(JEN); d.update(kw)
    return m.humano(c, "jen", sx, sy, E_JEN * c.z, acoes=acoes or [], sobre="piso", **d)


def pipo(c, wx, wy, forma=None, olhar="esq", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("acessorio", "boina_pintor")
    return m.pipo(c, sx, sy, E_PIPO * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


def neve(c):
    return O(c, "neve", "neve_aq", 780, 595, lay="fundo")


def mesa(c):
    return O(c, "mesinha", "mesa_lateral_aq", *MESA)


def planta(c, wx=MESA[0], wy=TAMPO, acoes=None, **kw):
    return O(c, "poinsettia", "poinsettia_aq", wx, wy, PLANTA_E, acoes=acoes or [], **kw)


def folhinha(c, acoes=None, e=0.9, **kw):
    return O(c, "calendario", "folhinha_aq", 262, 735, e, lay="fundo", mes={"en": "DEC", "pt": "DEZ"}, acoes=acoes or [], **kw)


# ------------------------------------------------------------------ T1 (quadro 0)
t_they = tw(0, "They're")
c = m.cam(1.3, 0.5, 0.5)
p = [jen(c, 424, expressao="feliz", olhar="dir", mao_d=mao(646, 1228),
         acoes=[dict(em=t_they, faz="expressao", para="surpreso", dur=0.2), dict(em=t_they, faz="olha", para="dir", dur=0.1)])]
fr = [mesa(c),
      planta(c, acoes=[dict(em=1.8, faz="muda", prop="nervura", para=1.0, dur=0.4, som="pop", volume=0.35)]),
      pipo(c, *PIPO_CHAO, olhar="cima", sobrancelha=0.7, boca="o")]
tx = [T(c, "t_petals", {"en": "THOSE AREN'T PETALS", "pt": "ISSO NÃO É PÉTALA"}, 0.5, 0.15, 0.0, tam=72)]
m.cena(0, c, "T1 You call those red things petals", fundo=[neve(c), folhinha(c)], personagem=p, frente=fr, textos=tx, lugar=APTO)

# ------------------------------------------------------------------ T2: close no miolo
t_those, t_yellow = tw(1, "Those"), tw(1, "yellow")
c = m.cam(1.3, 0.55, 0.60)
ce = m.cam(1.72, 0.575, 0.612)
PIPO_BORDA = (884, 1352)
p = [jen(c, 440, expressao="neutro", olhar="dir", sobrancelha=0.9, palpebra=0.5, mao_d=mao(570, 1262, pes=(440, JEN_FEET)),
         acoes=[dict(em=t_those, faz="expressao", para="surpreso", dur=0.2)])]
fr = [mesa(c),
      planta(c, acoes=[dict(em=t_those - 0.3, faz="muda", prop="brilho_miolo", para=1.0, dur=0.4)]),
      pipo(c, *PIPO_BORDA, olhar="esq", boca="o", sobrancelha=1.0, aponta_para=[-1, -0.12], mao_fechada=True,
           acoes=[dict(em=T2 + 0.15, faz="pula", altura=0.03, som=None)], flutua="pendurada na borda da mesinha", sombra=False)]
tx = [T(ce, "t_real", {"en": "REAL FLOWERS", "pt": "A FLOR DE VERDADE"}, 0.66, 0.70, t_those, tam=64, som="pop2")]
sx0, sy0 = ce.mundo(0.80, 0.665)
fx, fy = 738 / PX, 1196 / PY
seta = dict(id="seta", tipo="seta", x=sx0, y=sy0, vetor=[round((fx - sx0) * PX), round((fy - sy0) * PY)], curva=-0.35, cor="#FFD23F", camada="topo",
            acoes=[dict(em=t_those + 0.1, faz="entra", jeito="aparece", dur=0.2), dict(em=t_those + 0.1, faz="muda", prop="progresso", para=1.0, dur=0.5)], progresso=0.0)
m.cena(T2, c, "T2 So where's the flower? the yellow dots", fundo=[neve(c)], personagem=p, frente=fr + [seta], textos=tx, lugar=APTO,
       acoes=[dict(em=T2, faz="zoom", para=1.72, dur=1.3), dict(em=T2, faz="pan", para=[0.575, 0.612], dur=1.3)])

# ------------------------------------------------------------------ T3: comeca a crescer
c = m.cam(1.3, 0.5, 0.5)
t_mex, t_house = tw(2, "Mexico"), tw(2, "houseplant")
p = [jen(c, 400, expressao="neutro", olhar="dir",
         acoes=[dict(em=t_mex + 0.2, faz="expressao", para="surpreso", dur=0.2), dict(em=t_mex + 0.2, faz="move", para=[round(c.mundo(*at(c, 350, 0))[0], 4), round((JEN_FEET - 338 * E_JEN) / PY, 4)], dur=0.5),
                dict(em=t_mex + 0.2, faz="pose", para="maos_na_cabeca", dur=0.2)])]
fr = [mesa(c),
      planta(c, acoes=[dict(em=t_mex, faz="muda", prop="cresce", para=0.22, dur=T4 - t_mex, curva="rapido", som="whoosh", volume=0.4)]),
      pipo(c, *PIPO_CHAO, olhar="esq", boca="o", sobrancelha=1.1, acoes=[dict(em=t_mex + 0.2, faz="pula", altura=0.025, som=None)])]
m.cena(T3, c, "T3 But in Mexico it's no little houseplant", fundo=[neve(c), folhinha(c)], personagem=p, frente=fr, lugar=APTO)

# ------------------------------------------------------------------ T4: arbusto de mais de 3 m
c = m.cam(1.08, 0.5, 0.5)
t_over, t_ten = tw(2, "over"), tw(2, "ten")
JEN_CHAO = (290, 1590)
p = [jen(c, JEN_CHAO[0], JEN_CHAO[1], ajoelhado=1, expressao="surpreso", olhar="cima")]
pernas = O(c, "pernas", "pernas_chao_aq", JEN_CHAO[0], JEN_CHAO[1] - 80)
regua = O(c, "regua", "regua_aq", 962, JEN_FEET, 1.0, lay="frente", desenha=0.0, rotulo={"en": "10 FT", "pt": "3 M"},
          acoes=[dict(em=T4 + 0.5, faz="muda", prop="desenha", para=1.0, dur=t_ten - T4 - 0.4, curva="linear")])
fr = [pernas, regua, mesa(c),
      planta(c, cresce=0.22, acoes=[dict(em=T4, faz="muda", prop="cresce", para=1.0, dur=t_ten - T4 + 0.2, curva="rapido")]),
      pipo(c, 880, 1630, olhar="cima", boca="sorriso", sobrancelha=1.1,
           acoes=[dict(em=t_ten, faz="estoura", som="estouro"), dict(em=t_ten + 0.05, faz="pula", altura=0.045, som=None)])]
tx = [T(c, "t_ft", {"en": "10+ FT", "pt": "+ DE 3 M"}, 0.25, 0.31, t_over, tam=100, som="pop2"),
      T(c, "t_m", {"en": "3+ m", "pt": " "}, 0.25, 0.375, t_over + 0.15, tam=52, cor="#D8D8E8")]
m.cena(T4, c, "T4 It grows wild, over ten feet tall", fundo=[neve(c)], personagem=p, frente=fr, textos=tx, lugar=APTO)
# a camera abre: comeca no zoom 1,3 e recua ate 1,0
m.cenas[-1].update(zoom=1.3, cx=0.52, cy=0.53)
m.cenas[-1]["acoes"] = [dict(em=T4, faz="zoom", para=1.08, dur=0.9), dict(em=T4, faz="pan", para=[0.5, 0.5], dur=0.9)]

# ------------------------------------------------------------------ T5: encolhe e vai para o caixote
c = m.cam(1.3, 0.5, 0.5)
t_dip, t_ship = tw(3, "diplomat"), tw(3, "shipped")
t_cai = T5 + 0.55
p = [jen(c, 350, expressao="neutro", olhar="dir", acoes=[dict(em=t_dip, faz="expressao", para="feliz", dur=0.2), dict(em=T5 + 0.2, faz="olha", para="baixo", dur=0.2)])]
cx_, cy_ = CAIXA
alvo = c.mundo(*at(c, cx_, cy_ - 55))
pl = planta(c, cresce=0.55, acoes=[dict(em=T5, faz="muda", prop="cresce", para=0.0, dur=0.45), dict(em=t_cai, faz="move", para=list(alvo), dur=0.35),
                                    dict(em=t_cai, faz="pula", altura=0.05, som="pop", volume=0.4)])
caixa = O(c, "caixote", "caixote_aq", cx_, cy_, 1.0, carimbo={"en": "MEXICO", "pt": "MÉXICO"}, nome="JOEL POINSETT",
          acoes=[dict(em=T5 + 0.15, faz="entra", jeito="pop", dur=0.3, som="papel", volume=0.4), dict(em=t_cai + 0.35, faz="squash", dur=0.2)])
fr = [mesa(c), pl, caixa,
      pipo(c, 856, 1610, forma="pipoca", olhar="esq", boca="sorriso", sobrancelha=0.6, aponta_para=[-0.55, -0.85], mao_fechada=False)]
tx = [T(c, "t_mex", {"en": "FROM MEXICO, 1820s", "pt": "DO MÉXICO, ANOS 1820"}, 0.5, 0.15, t_ship, tam=62, som="pop2")]
m.cena(T5, c, "T5 an American diplomat shipped it north in the 1820s", fundo=[neve(c), folhinha(c)], personagem=p, frente=fr, textos=tx, lugar=APTO)

# ------------------------------------------------------------------ T6: calendario vira
t_dec = tw(4, "December")
c = m.cam(1.3, 0.5, 0.5)
ce = m.cam(1.45, 0.43, 0.47)
p = [jen(c, 460, expressao="neutro", olhar="esq", mao_d=mao(478, 1135, pes=(460, JEN_FEET)),
         acoes=[dict(em=t_dec + 0.2, faz="expressao", para="feliz", dur=0.25), dict(em=t_dec + 0.4, faz="pula", altura=0.006, som=None),
                dict(em=t_dec + 0.8, faz="pula", altura=0.006, som=None)])]
fr = [mesa(c), pipo(c, 632, 1505, forma="pipoca", olhar="esq", boca="sorriso", sobrancelha=0.9, aponta_para=[-0.75, -0.66],
           acoes=[dict(em=T6 + 0.3 + i * 0.75, faz="pula", altura=0.025, som=None) for i in range(5)])]
tx = [T(ce, "t_day", {"en": "DEC 12: POINSETTIA DAY", "pt": "12/12: DIA DA POINSÉTIA (EUA)"}, 0.5, 0.15, t_dec, tam=60, som="pop2")]
m.cena(T6, c, "T6 Congress gave it a day: December twelfth", fundo=[neve(c), folhinha(c, e=1.0, acoes=[dict(em=t_dec - 0.2, faz="muda", prop="vira", para=1.0, dur=0.45, curva="linear", som="pagina", volume=0.5)])],
       personagem=p, frente=fr, textos=tx, lugar=APTO,
       acoes=[dict(em=T6, faz="zoom", para=1.45, dur=2.0), dict(em=T6, faz="pan", para=[0.43, 0.47], dur=2.0)])

# ------------------------------------------------------------------ T7: volta ao quadro 0, Pipo toca o miolo
c = m.cam(1.3, 0.5, 0.5)
t_perg = round(FIM - 1.55, 2)
t_toca = round(T7 + 0.55, 2)
p = [jen(c, 424, expressao="feliz", olhar="dir", mao_d=mao(646, 1228))]
ini = c.mundo(*at(c, PIPO_CHAO[0], PIPO_CHAO[1] - 200 * E_PIPO))
pp = pipo(c, *PIPO_TAMPO, forma="pipoca", olhar="camera", boca="sorriso_torto", sobrancelha=0.1, aponta_para=[-0.72, -0.70])
fim_xy = [pp["x"], pp["y"]]
pp["x"], pp["y"] = ini
pp["acoes"] = [dict(em=T7, faz="move", para=fim_xy, dur=0.4), dict(em=T7, faz="pula", dur=0.4, altura=0.07, som=None),
               dict(em=t_toca, faz="sobrancelha", para=1.2, dur=0.2)]
fr = [mesa(c), planta(c, acoes=[dict(em=t_toca, faz="muda", prop="brilho_miolo", para=0.7, dur=0.25, som="toque", volume=0.5)]), pp]
tx = [T(c, "t_final", {"en": "Did you spot the real flower?", "pt": "Achou a flor de verdade?"}, 0.5, 0.15, t_perg, tam=63, som="pop2")]
m.cena(T7, c, "T7 Now look at yours again, because", fundo=[neve(c), folhinha(c, e=1.0, vira=1.0)], personagem=p, frente=fr, textos=tx, lugar=APTO)

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
sfx = [[A + "air-whoosh/whoosh_1passada.ogg", round(t_ - 0.12, 2), 0.2] for t_ in (T2, T3, T5, T6)]
sfx += [[A + "pop-sounds/pop3.ogg", t_yellow, 0.25], [A + "pop-sounds/pop3.ogg", round(T7 + 0.4, 2), 0.3]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="aquarela", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas; cortes", T2, T3, T4, T5, T6, T7, "fim", FIM)

# ------------------------------------------------------------------ reancora a decupagem no timing real
dp = f"{HERE}/decupagem.json"
dc = json.load(open(dp))
cortes = [0.0, T2, T3, T4, T5, T6, T7, round(FIM, 2)]
EM = {"T2": ([t_those], [round(T2 + 0.1, 2), t_yellow]), "T3": ([], [t_mex]), "T4": ([t_over], [T4, t_ten]), "T5": ([t_ship], [round(T5 + 0.15, 2), t_ship]),
      "T6": ([t_dec], [round(t_dec - 0.2, 2), t_dec]), "T7": ([t_perg], [t_toca])}
for i, tr in enumerate(dc["trechos"]):
    tr["inicio"], tr["fim"] = cortes[i], cortes[i + 1]
    txs, sfs = EM.get(tr["id"], ([], [0.0, 1.8]))
    if tr["id"] == "T1":
        txs, sfs = [0.0], [0.0, 1.8]
    for x, v in zip(tr.get("texto_tela", []), txs):
        x["em"] = v
    for x, v in zip(tr.get("sfx", []), sfs):
        x["em"] = v
dc["duracao_s"] = round(FIM, 2)
dc["trechos"][5]["legenda"] = "topo"
dc["trechos"][3]["legenda"] = {"y": 0.47, "motivo": "acima da cabeca da Jen em pe no corte seguinte (legenda PT sobra 1 s no T5)"}
json.dump(dc, open(dp, "w"), ensure_ascii=False, indent=1)
