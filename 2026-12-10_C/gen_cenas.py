"""cenas.json do 2026-12-10_C (ilusao do confete nos enfeites), estilo infografico_vintage. Derivado de decupagem.json (T1..T7),
reancorado no timing.json EN real. Elemento novo: kit2d/estilos/enfeites_listrados.py (bolas, suporte, seta, cerebro).
Cartaz: camera 1,0 parada (tela = mundo). Leitura: camera 1,3 parada, coordenadas dadas em TELA e convertidas para o mundo."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(f"{HERE}/timing.json"))
W, H = 1080.0, 1920.0
FIM = TM["total"]
L = TM["lines"]


def tw(i, p, n=1):
    k = 0
    for w, s, d in L[i]["words"]:
        if w.strip(".,:;!?").lower() == p.lower():
            k += 1
            if k == n:
                return round(s, 2)
    raise SystemExit(f"palavra {p} (linha {i}) nao achada")


INI = [0.0] + [round(L[i]["start"] - 0.04, 2) for i in (1, 2, 3, 4, 5)] + [round(tw(5, "and") - 0.08, 2)]
T1, T2, T3, T4, T5, T6, T7 = INI
VERM, VERDE, AZUL = "#E0283C", "#22A04A", "#2C5BD8"
PILULA = "#2F5D7C"


def el(id, tipo, x, y, escala=1.0, camada="topo", acoes=None, **kw):
    d = dict(id=id, tipo=tipo, x=round(x, 4), y=round(y, 4), escala=round(escala, 4), camada=camada, acoes=acoes or [])
    d.update(kw)
    return d


def texto(id, s, x, y, em, tam=76, fundo=PILULA, jeito="pop", som=None, z=1.0, cx=0.5, cy=0.5):
    a = dict(em=em, faz="entra", jeito=jeito)
    if som:
        a["som"] = som
    acoes = [] if em <= 0.01 else [a]          # texto do quadro 0 ja nasce visivel
    return dict(id=id, tipo="texto", x=round(cx + (x - 0.5) / z, 4), y=round(cy + (y - 0.5) / z, 4), texto=s, tam=round(tam / z), cor="#FFFFFF",
                fundo=fundo, acoes=acoes, pode_sobrepor=True)


# ------------------------------------------------------------------ LEITURA (T1 e T7)
Z, CX, CY = 1.3, 0.515, 0.505


def mundo(sx, sy):
    return CX + (sx - 0.5) / Z, CY + (sy - 0.5) / Z


def px(wx, wy):
    return wx / W, wy / H


MESA_BASE = 1440.0
TAMPO = MESA_BASE - 245
LEITURA = dict(cenario="quarto", luz="dia", paleta="mostarda", zoom=Z, cx=CX, cy=CY, deriva=0.0, titulo="", numero="", carimbo="", sub="",
               lugar="leitura: sala de leitura de cartaz de 1950, estantes, janela com lua, mesa de madeira com abajur verde")
MOCA = dict(idade="adulto", corpo="curvilineo", cabelo="coque", cabelo_cor="castanho_escuro", pele="media", roupa="#C9A23A", calca="#3B5B8C",
            sapato="#2B2B38", oculos=True)
MX, FEET, ESC_M = 450.0, 1410.0, 0.92
HX, HY = 650.0, 975.0        # enfeite vermelho na mao erguida (mundo)


def moca(expr="surpreso", boca="o"):
    return el("leitora", "humano", MX / W, (FEET - 338 * ESC_M) / H, ESC_M, "meio", pose="acenando", expressao=expr, olhar="dir", **MOCA)


def mesa_e_coisas(com_liso=True):
    e = [el("mesa", "vi_mesa", 540 / W, MESA_BASE / H, 1.0, w=800),
         el("suporte", "el_suporte", 310 / W, (TAMPO + 8) / H, 1.0, r=54, sombra=False),
         el("abajur", "vi_abajur", 800 / W, (TAMPO + 8) / H, 1.35)]
    if com_liso:
        e.append(el("enfeite_liso", "el_enfeite", 690 / W, (TAMPO - 40) / H, 1.0, r=48, flutua="deitado no tampo", sombra=False))
    return e


def vermelho():
    return el("enfeite_vermelho", "el_enfeite", HX / W, HY / H, 1.0, r=74, cor_listra=VERM, cordao=0, flutua="na mao da leitora", sombra=False)


def pipo_mesa(sx_w, forma=None, **kw):
    esc = 0.30
    d = el("pipo", "pipo", sx_w / W, (TAMPO + 10 - (200 if forma else 285) * esc) / H, esc, olhar=kw.pop("olhar", "esq"), **kw)
    if forma:
        d["forma"] = forma
    return d


c1 = dict(LEITURA, em=T1, liga_com="T1 You see red, green and blue (quadro 0: leitora segura o enfeite que parece vermelho; verde e azul no suporte; o 4o, bege liso, ao pe do abajur)",
          elementos=[moca(), *mesa_e_coisas(), vermelho(), pipo_mesa(905, sobrancelha=1.1, boca="o"),
                     texto("t_one", {"en": "ONLY ONE COLOR?", "pt": "SÓ UMA COR?"}, 0.5, 0.16, 0.0, tam=84, fundo="#A33B2A", z=Z, cx=CX, cy=CY)])

c7 = dict(LEITURA, em=T7, liga_com="T7 and even knowing that (volta ao quadro 0: Pipo pipoca ergue o bege liso ao lado do vermelho e da de ombros)",
          elementos=[moca(), *mesa_e_coisas(com_liso=False), vermelho(),
                     el("enfeite_liso", "el_enfeite", 805 / W, (HY + 128) / H, 1.0, r=68, flutua="erguido pela Pipo ao lado do vermelho", sombra=False),
                     pipo_mesa(885, forma="pipoca", olhar="camera", sobrancelha=0.4, boca="reta",
                               acoes=[dict(em=T7 + 0.35, faz="muda", prop="palpebra", para=0.55, dur=0.2),
                                      dict(em=T7 + 0.7, faz="pula", altura=0.012, som=None)]),
                     texto("t_final", {"en": "Still seeing three colors?", "pt": "Ainda vê três cores?"}, 0.5, 0.16, T7 + 0.05, tam=68, z=Z, cx=CX, cy=CY)])

# ------------------------------------------------------------------ CARTAZ (T2..T6): camera parada
TIT = {"en": "THE COLOR TEST", "pt": "TESTE DAS CORES"}
CARTAZ = dict(cenario="quarto", luz="dia", paleta="mostarda", zoom=1.0, cx=0.5, cy=0.5, deriva=0.0, limpo=True, chao=1480, titulo=TIT, sub="",
              lugar="cartaz: papel creme, faixa de titulo e moldura dupla")
BY, R = 1040.0, 134
XS = (0.215, 0.5, 0.785)
PY = 1660.0           # pes da Pipo no cartaz
PE = 0.55


def bolas(saida0=0.0, acoes=None):
    out = []
    for nome, x, cor in zip(("vermelho", "verde", "azul"), XS, (VERM, VERDE, AZUL)):
        out.append(el(f"enfeite_{nome}", "el_enfeite", x, BY / H, 1.0, r=R, cor_listra=cor, cordao=BY - R * 1.4 - 258, saida=saida0,
                      acoes=[dict(a) for a in (acoes or [])], flutua="pendurado na faixa do cartaz", sombra=False))
    return out


def pipo_c(x, forma="pipoca", acoes=None, olhar="cima", **kw):
    d = el("pipo", "pipo", x, (PY - (200 if forma else 285) * PE) / H, PE, olhar=olhar, acoes=acoes or [], **kw)
    if forma:
        d["forma"] = forma
    return d


# T2: Pipo pula embaixo de cada bola; rotulos
tq = [tw(1, "three"), tw(1, "paint") - 0.2, tw(1, "right") - 0.45]
tq = [round(max(T2 + 0.3, tq[0] - 0.45), 2), round(tq[1], 2), round(tq[2], 2)]
ac = [dict(em=tq[0], faz="pula", altura=0.035, som=None),
      dict(em=round(tq[1] - 0.3, 2), faz="move", para=[0.5, (PY - 285 * PE) / H], dur=0.3),
      dict(em=tq[1], faz="pula", altura=0.035, som=None),
      dict(em=round(tq[2] - 0.3, 2), faz="move", para=[0.785, (PY - 285 * PE) / H], dur=0.3),
      dict(em=tq[2], faz="pula", altura=0.035, som=None)]
rot = [texto("t_red", {"en": "RED?", "pt": "VERMELHO?"}, XS[0], 0.645, tq[0], tam=58, fundo="#A33B2A"),
       texto("t_green", {"en": "GREEN?", "pt": "VERDE?"}, XS[1], 0.645, tq[1], tam=58, fundo="#1E7A3C"),
       texto("t_blue", {"en": "BLUE?", "pt": "AZUL?"}, XS[2], 0.645, tq[2], tam=58, fundo="#23479F")]
c2 = dict(CARTAZ, em=T2, liga_com="T2 So check them: as 3 bolas listradas grandes; Pipo toca embaixo de cada uma; RED? GREEN? BLUE?",
          elementos=[*bolas(), pipo_c(XS[0], forma=None, acoes=ac, sobrancelha=0.8, boca="o"), *rot])

# T3: listras saem; Pipo estoura
t_pull = tw(2, "stripes")
sai = [dict(em=t_pull, faz="muda", prop="saida", para=1.0, dur=1.0, curva="suave")]
t_pop = tw(2, "plain")
c3 = dict(CARTAZ, em=T3, liga_com="T3 pull the thin stripes off: as listras deslizam para fora e as 3 bolas ficam do mesmo bege; Pipo estoura; SAME BEIGE",
          elementos=[*bolas(acoes=sai),
                     pipo_c(0.785, forma=None, olhar="cima", sobrancelha=1.1, boca="o",
                            acoes=[dict(em=round(t_pull - 0.15, 2), faz="treme", dur=0.8, forca=0.01), dict(em=t_pop, faz="estoura")]),
                     texto("t_same", {"en": "SAME BEIGE", "pt": "MESMO BEGE"}, 0.5, 0.645, tw(2, "same") + 0.1, tam=88, fundo="#A33B2A")])

# T4: uma bola grande meio listrada, seta e cerebro
t_leak = tw(3, "leaks") - 0.3
t_brain = tw(3, "brain") - 0.1
c4 = dict(CARTAZ, em=T4, liga_com="T4 Each stripe leaks its color: bola grande metade listrada, seta na metade listrada, cerebro misturando as duas amostras",
          elementos=[el("enfeite_demo", "el_enfeite", 0.4, 1050 / H, 1.0, r=235, cor_listra=VERM, metade=True, cordao=1050 - 235 * 1.4 - 258,
                        flutua="pendurado na faixa do cartaz", sombra=False),
                     el("seta", "el_seta", 0.69, 810 / H, 1.3, acoes=[dict(em=t_leak, faz="entra", jeito="pop", som=None)], flutua="seta de cartaz", sombra=False),
                     el("cerebro", "el_cerebro", 0.5, 1560 / H, 1.35, acoes=[dict(em=t_brain, faz="entra", jeito="pop", som=None)], flutua="icone de cartaz", sombra=False),
                     pipo_c(0.87, olhar="esq", sobrancelha=1.1, boca="reta")])
# a seta aponta para a ESQUERDA/BAIXO: espelhada ela aponta para a direita; a bola listrada fica a esquerda do seu centro
c4["elementos"][1].update(x=round(0.165, 4), y=round(800 / H, 4), espelha=True)

# T5: titulo
c5 = dict(CARTAZ, em=T5, liga_com="T5 confetti illusion: as 3 bolas lisas, CONFETTI ILLUSION e Munker, 1970",
          elementos=[*bolas(saida0=1.0), pipo_c(0.85, olhar="camera", sobrancelha=0.4, boca="sorriso",
                                                 acoes=[dict(em=tw(4, "confetti"), faz="pula", altura=0.03, som=None)]),
                     texto("t_conf", {"en": "CONFETTI ILLUSION", "pt": "ILUSÃO DO CONFETE"}, 0.5, 0.645, tw(4, "confetti") - 0.2, tam=76, fundo="#A33B2A"),
                     texto("t_munker", {"en": "Munker, 1970", "pt": "Munker, 1970"}, 0.5, 0.70, tw(4, "illusion"), tam=48)])

# T6: listras voltam
t_back = tw(5, "stripes")
volta = [dict(em=t_back - 0.15, faz="muda", prop="saida", para=0.0, dur=0.65, curva="suave")]
c6 = dict(CARTAZ, em=T6, liga_com="T6 Put the stripes back on: as listras entram deslizando e as 3 cores voltam",
          elementos=[*bolas(saida0=1.0, acoes=volta),
                     pipo_c(0.785, olhar="cima", sobrancelha=0.9, boca="sorriso", acoes=[dict(em=t_back, faz="pula", altura=0.03, som=None)])])

SFX = [["carimbo", 0.05, 0.5], ["click", tq[0], 0.5], ["click", tq[1], 0.5], ["click", tq[2], 0.5], ["revela", t_pull, 0.45],
       ["pop", t_pop, 0.55], ["carimbo", tw(2, "same") + 0.1, 0.45], ["click", t_leak, 0.45], ["ding", t_brain, 0.45],
       ["carimbo", tw(4, "confetti") - 0.2, 0.45], ["revela", t_back - 0.15, 0.4], ["pop", T7 + 0.7, 0.35]]
cfg = dict(paleta="mostarda", musica=None, musica_inicio=0, whoosh_nos_cortes=False, volume_whoosh=0.12, cauda=0.08, silencios=[],
           sombra_contato=True, estilo="infografico_vintage", cenas=[c1, c2, c3, c4, c5, c6, c7], sfx=SFX)
json.dump(cfg, open(f"{HERE}/cenas.json", "w"), ensure_ascii=False, indent=1)

# decupagem reancorada nos tempos reais
D = json.load(open(f"{HERE}/decupagem.json"))
fims = INI[1:] + [FIM]
for t, a, b in zip(D["trechos"], INI, fims):
    velho_a, velho_b = t["inicio"], t["fim"]
    f = lambda em: round(a + max(0.0, min(1.0, (em - velho_a) / (velho_b - velho_a))) * (b - a), 2)
    for it in t.get("texto_tela", []) + t.get("sfx", []):
        it["em"] = f(it["em"])
    t["inicio"], t["fim"] = a, round(b, 2)
D["duracao_s"] = round(FIM, 2)
json.dump(D, open(f"{HERE}/decupagem.json", "w"), ensure_ascii=False, indent=1)
print("ok", INI, FIM)

# 10/12 correção do QA-Claude: painel de listras atrás das bolas (ilusão do confete) e bola bege ao lado da vermelha no fim
import json as _j, os as _o
_p=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'cenas.json');_d=_j.load(open(_p));_C=_d['cenas']
for _i,_c in enumerate(_C):
    _els=[e for e in _c['elementos'] if e['id']!='painel']
    _ref=next((e for e in _els if e['id'] in ('enfeite_demo','enfeite_vermelho')),None)
    _lib=_c.get('lugar','').startswith('leitura')
    _pn={'id':'painel','tipo':'el_painel','x':0.515 if _lib else 0.5,'y':0.555 if _lib else _ref['y'],'escala':1.0,'camada':'meio',
         'w':760 if _lib else 1100,'h':400 if _lib else (580 if _ref['id']=='enfeite_demo' else 400),'sombra':False,
         'saida':_ref.get('saida',0.0),'acoes':[a for a in _ref.get('acoes',[]) if a.get('faz')=='muda'],'flutua':'cartaz de teste preso na parede'}
    _c['elementos']=[_pn]+_els
    for _e in _els:
        if _i==len(_C)-1 and _e['id']=='enfeite_liso': _e.update(x=0.785,y=0.55,r=62)
        if _i==len(_C)-1 and _e['id']=='pipo': _e['x']=0.862
        if _e['id']=='t_green': _e['y']=0.69
_j.dump(_d,open(_p,'w'),ensure_ascii=False)
for _c in _C:
    if _c.get('lugar','').startswith('leitura'): _c['elementos']=[e for e in _c['elementos'] if e['id']!='abajur']
_j.dump(_d,open(_p,'w'),ensure_ascii=False)
