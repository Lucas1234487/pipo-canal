"""cenas.json do 2026-12-07_H (Manuscrito Voynich, mapa_antigo): mesa de cartografo -> mapa-mural da viagem Praga-Italia-Yale -> livraria de mapas 1912 -> sala de mapas anos 1940.
Derivado de decupagem.json: T1..T13 = cenas com os mesmos inicio/fim, REANCORADOS nas palavras do timing.json EN real.
Posicoes em px de MUNDO (1080x1920); at() projeta para a tela pela camera da cena. Alturas de gente e Pipo: regua da decupagem (kit/decupagem.altura_px)."""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos import carregar
import estilos.investigacao_lugares as IL
import decupagem as D

QI = carregar("mapa_antigo")
TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0

MC.LUGARES["voynich"] = dict(cenario="chapado", luz="noite", paleta="noite", extras={}, chao_y=IL.CH_SALA,
                             descricao="sala de livros raros em papel recortado", superficies={"piso": 0, "mesa": 1262, "prateleira": 1650, "mesa40": 1300})
m = Molde("voynich", TM)
m.BASE.update({k: v[0] for k, v in IL.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin

L_SALA = "sala: sala de livros raros a noite (paineis de pedra acesos por tras, mesa longa de madeira, abajur de chao)"
L_QUADRO = "quadro: parede de cortica de investigacao com paginas presas, barbante vermelho e prateleira"
L_LIVRARIA = "livraria: livraria antiga de 1912, estantes ate o teto lotadas de livros velhos, caixote de palha, luz quente"
L_ESCRIT = "escritorio: escritorio de criptografia do exercito dos EUA nos anos 1940, bandeira, arquivos, escrivaninha, maquina de escrever"


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, k=1.0, lay="fundo", sobre="piso", **kw):
    """Objeto apoiado (base em wx, wy), escala MUNDO k (1 = tamanho nativo do desenho)."""
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", True)
    return m.obj(c, id, tipo, sx, sy, k * c.z, plano=lay, sobre=sobre, **kw)


def W1(c, id, tipo, wx, wy, k=1.0, lay="fundo", motivo="pendurado/preso/segurado", **kw):
    """Objeto sem apoio no chao (preso no quadro, na parede, na mao de alguem): `flutua` declara o motivo."""
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, k * c.z, plano=lay, parede=True, flutua=motivo, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def humano(c, id, wx, wy, esc, acoes=None, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, D.escala_motor(esc, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, wx, wy, esc=0.244, plano="frente", acoes=None, forma=None, olhar="dir", sobre="piso", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra_larg", 2.3)                     # sombra de contato PROPRIA da Pipo (elipse larga sob os pes) em todos os trechos
    kw.setdefault("acessorio", "chapeu_detetive")       # do cast da decupagem (o estilo mapa_antigo traria o tricornio de pirata)
    return m.pipo(c, sx, sy, D.escala_motor(esc, plano, "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


PIPO_E = D.escala_motor(0.244, "frente", "pipo")

# ------------------------------------------------------------------ elenco (roupas da decupagem)
PESQ = dict(idade="adulto", cabelo="coque", cabelo_cor="castanho", pele="clara", roupa="#C9A227", calca="#2E3440", sapato="#3A2E2E", manga="longa", oculos=True)
PESQ_H = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho_escuro", pele="media", roupa="#2B3A67", calca="#6B6F76", sapato="#3A2E2E", manga="longa", barba="rala")
VOY = dict(idade="adulto", cabelo="curto", cabelo_cor="preto", pele="clara", roupa="#7A5A36", calca="#4A3626", sapato="#2B2530", manga="longa", barba="bigodao", bone="#3B2A1D", gravata=True)
CLI1 = dict(idade="adulto", cabelo="longo", cabelo_cor="loiro", pele="clara", roupa="#2F5D50", calca="#2F5D50", sapato="#3A2E2E", manga="longa")
CLI2 = dict(idade="adulto", cabelo="curto", cabelo_cor="grisalho", pele="media", roupa="#8A8F96", calca="#6B6F76", sapato="#3A2E2E", manga="longa", bone="#2B3A67")
FRIED = dict(idade="adulto", cabelo="curto", cabelo_cor="grisalho", pele="clara", roupa="#8A8F96", calca="#6B6F76", sapato="#2B2530", manga="longa", barba="bigode", oculos=True, gravata=True)
DEC1 = dict(idade="adulto", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#F4F1E8", calca="#2B3A67", sapato="#3A2E2E", manga="curta", gravata=True)
DEC2 = dict(idade="adulto", cabelo="rabo", cabelo_cor="ruivo", pele="clara", roupa="#4B6B3A", calca="#4A4650", sapato="#3A2E2E", manga="longa")

# ------------------------------------------------------------------ geometria da sala de leitura (mundo)
MESA = (460, 1500)                       # base da mesa longa (frente); tampo em y 1255
BOOKP = (460, 1262)                      # livro sobre o tampo
LAMP = (765, 1590)
PIP_S = (825, 1655)                      # Pipo no chao ao pe do abajur
PESQ_X, PESQ_Y = 300, 1450

# ------------------------------------------------------------------ marcos (palavras reais do timing EN)
T1_FIM, T2_FIM, T3_FIM = 2.92, 5.05, round(lin(2) - 0.04, 2)
T4_FIM = round(lin(3) - 0.04, 2); T5_FIM = round(lin(4) - 0.04, 2); T6_FIM = round(lin(5) - 0.04, 2); T7_FIM = round(lin(6) - 0.04, 2)
T8_FIM = round(lin(7) - 0.04, 2); T9_FIM = round(tw(7, "a") - 0.05, 2); T10_FIM = round(lin(8) - 0.04, 2); T11_FIM = round(lin(9) - 0.04, 2)
T12_FIM = round(lin(10) - 0.04, 2)

PALCO_SALA = dict(lugar=L_SALA)


def cenario_sala(c, pesq_pose="apontando", pesq_expr="surpreso", livro=None, extra_front=(), pip=None, lamp=True, pesq_x=PESQ_X, aponta=(0.62, 0.55), pesq_kw=None):
    """Base da sala (T1 e T13 identicas): fundo = abajur; personagem = pesquisadora; frente = mesa + livro."""
    fundo = [O(c, "abajur", "abajur_chao", LAMP[0], LAMP[1], 1.0, lay="fundo")] if lamp else []
    kw = dict(pose=pesq_pose, expressao=pesq_expr, olhar="baixo")
    if pesq_pose == "apontando":
        kw["aponta_para"] = list(aponta)
    kw.update(pesq_kw or {})
    p = [humano(c, "pesquisadora", pesq_x, PESQ_Y, 1.0, [], **kw, **PESQ)]
    fr = [O(c, "mesa", "mesa_longa", MESA[0], MESA[1], 1.0, lay="frente"),
          livro or O(c, "livro", "livro_voy", BOOKP[0], BOOKP[1], 1.0, lay="frente", sobre="mesa", sombra=False)]
    return fundo, p, list(fr) + list(extra_front)


# ------------------------------------------------------------------ T1 (QUADRO 0 = T13): pesquisadora pasma, mancha na margem, Pipo espia de baixo
CZ1, CX1, CY1 = 1.4, 0.5, 0.62
c = m.cam(CZ1, CX1, CY1)
fundo, p, fr = cenario_sala(c, pesq_expr="surpreso")
p.append(pipo(c, PIP_S[0], PIP_S[1], segura="lupa", olhar="esq", sobrancelha=0.9, acoes=[dict(em=0.4, faz="muda", prop="inclina", para=14, dur=0.4)]))
tx = [T(c, "t_nao", {"en": "NOT THIS ONE", "pt": "ESTE, NÃO"}, 0.5, 0.14, 0.0, tam=76, cor="#FFD23F")]
m.cena(0, c, "T1 You can read every book in here. Not this one. (QUADRO 0: pesquisadora pasma de dedo parado no livro; a mancha d'agua da margem de cima para seca no vinco; Pipo detetive espia de baixo, ao pe do abajur)",
       fundo=fundo, personagem=p, frente=fr, textos=tx, lugar=L_SALA, cenario="sala de livros raros")

# ------------------------------------------------------------------ T2: zoom no livro, regua 9 IN
c = m.cam(1.4, 0.52, 0.60)
fundo, p, fr = cenario_sala(c, pesq_expr="neutro", aponta=(0.6, 0.6))
p[0]["olhar"] = "baixo"
fr.insert(2, O(c, "regua", "regua", BOOKP[0] + 20, 1270 + 14, 0.9, lay="frente", sobre="mesa", sombra=False))
p.append(pipo(c, PIP_S[0], PIP_S[1], segura="lupa", olhar="esq", sobrancelha=0.9, acoes=[]))
ce = m.cam(1.55, 0.5, 0.63)
tx = [T(ce, "t_9in", {"en": "9 IN TALL", "pt": "23 cm DE ALTURA"}, 0.5, 0.14, tw(1, "nine-inch"), tam=70, cor="#FFD23F", som="pop2", extra={"sub": {"en": "23 cm", "pt": ""}})]
m.cena(T1_FIM, c, "T2 So you lean in: a nine-inch book (zoom no livro aberto: planta de raizes demais; regua de 9 polegadas ao lado; Pipo escaneia a escrita com a lupa)",
       fundo=fundo, personagem=p, frente=fr, textos=tx, lugar=L_SALA,
       acoes=[dict(em=T1_FIM, faz="zoom", para=1.55, dur=T2_FIM - T1_FIM), dict(em=T1_FIM, faz="pan", para=[0.5, 0.63], dur=T2_FIM - T1_FIM)])

# ------------------------------------------------------------------ T3: folha dobravel (estrelas, raizes), pan
c = m.cam(1.5, 0.45, 0.58)
t_stars = tw(1, "star")
fundo = [O(c, "abajur", "abajur_chao", LAMP[0], LAMP[1], 1.0, lay="fundo")]
p = [humano(c, "pesquisadora", 250, PESQ_Y, 1.0, [], pose="apontando", aponta_para=[0.9, -0.1], expressao="feliz", olhar="camera", **PESQ),
     pipo(c, 800, 1655, segura="lupa", olhar="esq", sobrancelha=1.0, acoes=[])]
fr = [O(c, "mesa", "mesa_longa", MESA[0], MESA[1], 1.0, lay="frente"),
      W1(c, "folha", "folha_dobravel", 470, 1070, 0.95, lay="fundo", motivo="folha dobravel aberta, segurada pela pesquisadora")]
m.cena(T2_FIM, c, "T3 of plants botanists still argue over, star charts, and an alphabet from nowhere (a pesquisadora abre a folha dobravel: mapa circular de estrelas, raiz com raizes demais, escrita curva; Pipo olha pela lupa)",
       fundo=fundo, personagem=p, frente=fr, lugar=L_SALA, acoes=[dict(em=T2_FIM, faz="pan", para=[0.48, 0.58], dur=T3_FIM - T2_FIM)])

# ------------------------------------------------------------------ T4: quadro, datacao por carbono
c = m.cam(1.3, 0.5, 0.62)
t_early = tw(2, "early"); t_carbon = tw(2, "Carbon")
TIRA = (350, 800); CARD = (720, 720)
shelf = 1650
p = [humano(c, "pesquisadora", 290, 1650, 1.0, [dict(em=t_early - 0.6, faz="muda", prop="aponta_para", para=[0.5, -0.9], dur=0.3)], pose="apontando", aponta_para=[0.2, -0.9], expressao="neutro", olhar="cima", **PESQ),
     pipo(c, 800, shelf, segura="lupa", olhar="esq", sobrancelha=0.7, acoes=[dict(em=t_early, faz="pula", altura=0.04, som=None)])]
fr = [W1(c, "tira", "tira_pergaminho", TIRA[0], TIRA[1], 1.25, lay="fundo", motivo="tira de pergaminho presa no quadro de cortica"),
      W1(c, "barbante", "barbante", TIRA[0] + 130, TIRA[1] - 46, 1.0, lay="fundo", motivo="barbante vermelho preso com alfinetes no quadro", u=0.0, dx=CARD[0] - 110 - (TIRA[0] + 130), dy=CARD[1] - 66 - (TIRA[1] - 46), sag=40,
         acoes=[dict(em=t_carbon, faz="muda", prop="u", para=1.0, dur=t_early - t_carbon - 0.1, curva="suave")]),
      W1(c, "cartao", "cartao_data", CARD[0], CARD[1], 1.25, lay="fundo", motivo="cartao preso no quadro com alfinete",
         acoes=[dict(em=t_carbon, faz="entra", jeito="pop", dur=0.3, som="pop")])]
tx = [T(c, "t_1400", {"en": "EARLY 1400s", "pt": "COMEÇO DOS\nANOS 1400"}, 0.5, 0.115, t_early, tam=68, cor="#FFD23F", som="pop2")]
m.cena(T3_FIM, c, "T4 But the parchment isn't new. Carbon dating puts it in the early fourteen hundreds. (quadro de cortica: tira de pergaminho com etiqueta 14C, barbante vermelho ate o cartao; a pesquisadora prende o cartao, Pipo na prateleira)",
       fundo=[], personagem=p, frente=fr, textos=tx, lugar=L_QUADRO)

# ------------------------------------------------------------------ T5: livraria 1912
c = m.cam(1.2, 0.5, 0.62)
t_bought = tw(3, "bought"); t_1912 = tw(3, "nineteen")
fundo = [humano(c, "cliente1", 245, 1350, 1.0, [], plano="frente", pose="maos_na_cabeca", expressao="nervoso", olhar="dir", **CLI1),
         humano(c, "cliente2", 880, 1350, 1.0, [], plano="fundo", pose="bracos_cruzados", expressao="neutro", olhar="esq", **CLI2)]
p = [humano(c, "voynich", 440, 1500, 1.0, [], pose="em_pe", expressao="feliz", olhar="camera", mao_e=(-60, 62), mao_d=(60, 62), mao_tipo="segura", **VOY),
     pipo(c, 890, 1655, segura="lupa", olhar="esq", sobrancelha=1.0, acoes=[dict(em=t_bought, faz="pula", altura=0.04, som=None)])]
fr = [O(c, "caixote", "caixote_palha", 700, 1560, 1.0, lay="fundo"),
      W1(c, "livro", "livro_voy", 440, 1300, 1.0, lay="frente", modo="fechado", motivo="livro grosso fechado nas duas maos do livreiro (maos sob a capa)")]
tx = [T(c, "t_1912", {"en": "BOUGHT: 1912", "pt": "COMPRADO: 1912"}, 0.5, 0.14, t_1912, tam=72, cor="#FFD23F", som="pop2")]
m.cena(T4_FIM, c, "T5 So when a book dealer named Wilfrid Voynich bought it in nineteen twelve, the guessing began. (livraria de 1912: o livreiro de bigode e chapeu ergue o livro, a clientela coca a cabeca, Pipo aponta para o livro)",
       fundo=fundo, personagem=p, frente=fr, textos=tx, lugar=L_LIVRARIA,
       acoes=[dict(em=T4_FIM, faz="zoom", para=1.35, dur=T5_FIM - T4_FIM)])

# ------------------------------------------------------------------ T6: Friedman, 1940
c = m.cam(1.2, 0.5, 0.62)
t_crack = tw(4, "cracked")
ESCR = (470, 1560)
fundo = [W1(c, "bandeira", "bandeira_us", 850, 520, 1.0, lay="fundo", motivo="bandeira pendurada na parede"),
         W1(c, "maquina_quadro", "quadro_maquina", 200, 560, 1.0, lay="fundo", motivo="quadro pendurado na parede")]
p = [humano(c, "friedman", 450, 1500, 0.98, [], pose="sentado", expressao="feliz", olhar="baixo", **FRIED),
     pipo(c, 860, 1655, olhar="esq", sobrancelha=0.8, segura="lapis", lapis_lado=-1, acoes=[])]
fr = [O(c, "escrivaninha", "escrivaninha_40", ESCR[0], ESCR[1], 1.0, lay="frente", cartoes=0.0),
      O(c, "livro", "livro_voy", 440, 1300, 0.55, lay="frente", sobre="mesa40", sombra=False)]
tx = [T(c, "t_purple", {"en": "CRACKED JAPAN'S\nPURPLE CODE", "pt": "QUEBROU O CÓDIGO\nPÚRPURA"}, 0.5, 0.115, t_crack, tam=56, cor="#FFD23F", som="pop2")]
m.cena(T5_FIM, c, "T6 So America sent its best: William Friedman, whose team cracked Japan's Purple code before Pearl Harbor. (escritorio de criptografia anos 1940: Friedman confiante abre o livro; quadro da maquina de cifra com carimbo de visto; bandeira; Pipo ao lado)",
       fundo=fundo, personagem=p, frente=fr, textos=tx, lugar=L_ESCRIT)

# ------------------------------------------------------------------ T7: anos de fracasso
c = m.cam(1.2, 0.5, 0.62)
t_fail = tw(5, "failed")
fundo = [W1(c, "relogio", "relogio_giratorio", 800, 520, 1.1, lay="fundo", motivo="relogio de parede", vel=7.0),
         O(c, "cartoes_chao", "cartoes_perf", 620, 1625, 1.0, lay="fundo"),
         humano(c, "decifrador1", 175, 1370, 0.95, [], plano="meio", pose="em_pe", expressao="cansado", olhar="baixo", **DEC1),
         humano(c, "decifrador2", 880, 1370, 0.95, [], plano="meio", pose="maos_na_cabeca", expressao="triste", olhar="baixo", **DEC2)]
p = [humano(c, "friedman", 450, 1500, 0.98, [dict(em=t_fail, faz="muda", prop="expressao", para="cansado", dur=0.2)], pose="sentado", expressao="triste", olhar="baixo", **FRIED),
     pipo(c, 860, 1655, olhar="esq", sobrancelha=0.2, boca="triste", acoes=[])]
fr = [O(c, "escrivaninha", "escrivaninha_40", ESCR[0], ESCR[1], 1.0, lay="frente", cartoes=1.0)]
m.cena(T6_FIM, c, "T7 He worked on it for years. He failed. So did everyone after him. (mesmo escritorio, noite: Friedman exausto, cartoes perfurados por toda parte, relogio girando, dois decifradores suspiram; Pipo murcha)",
       fundo=fundo, personagem=p, frente=fr, lugar=L_ESCRIT, brilho=0.82)

# ------------------------------------------------------------------ T8: SOLUTION carimbado NEVER PROVEN
c = m.cam(1.3, 0.5, 0.58)
t_never = tw(6, "Never"); t_sol = tw(6, "solution"); t_far = tw(6, "far")
p = [pipo(c, 540, shelf, olhar="cima", sobrancelha=1.0,
          acoes=[dict(em=t_sol + 0.2, faz="pula", altura=0.03, som=None), dict(em=t_far + 0.1, faz="pula", altura=0.03, som=None), dict(em=t_never + 0.1, faz="pula", altura=0.04, som=None)])]
fr = [W1(c, "folhas", "folhas_solucao", 540, 930, 1.25, lay="fundo", u=0.0, motivo="folhas presas no quadro de cortica",
         acoes=[dict(em=t_sol + 0.1, faz="muda", prop="u", para=1.0, dur=t_never + 0.5 - t_sol, curva="linear", som="carimbo")])]
tx = [T(c, "t_never", {"en": "NEVER PROVEN", "pt": "NUNCA PROVADO"}, 0.5, 0.115, t_never, tam=76, cor="#FFD23F", som="pop2")]
m.cena(T7_FIM, c, "T8 Every solution so far? Never proven. (quadro: folhas SOLUTION presas, cada uma recebe um carimbo vermelho uma apos a outra; Pipo encolhe a cada carimbo)",
       fundo=[], personagem=p, frente=fr, textos=tx, lugar=L_QUADRO)

# ------------------------------------------------------------------ T9: olhar a encadernacao (lombada)
c = m.cam(1.2, 0.5, 0.60)
BX9 = 460
p = [humano(c, "pesquisadora", 300, PESQ_Y, 1.0, [], pose="apontando", aponta_para=[0.8, 0.45], expressao="neutro", olhar="baixo", **PESQ),
     humano(c, "pesquisador", 690, 1400, 0.95, [], plano="meio", pose="em_pe", expressao="neutro", olhar="baixo", **PESQ_H),
     pipo(c, 825, 1655, segura="lupa", olhar="esq", sobrancelha=0.9, acoes=[])]
fundo = [O(c, "abajur", "abajur_chao", LAMP[0], LAMP[1], 1.0, lay="fundo")]
fr = [O(c, "mesa", "mesa_longa", MESA[0], MESA[1], 1.0, lay="frente"),
      O(c, "livro", "livro_voy", BX9, 1262, 1.0, lay="frente", sobre="mesa", sombra=False, modo="lombada"),
      O(c, "notebook", "notebook", 720, 1262, 1.0, lay="frente", sobre="mesa", sombra=False)]
m.cena(T8_FIM, c, "T9 But this October, two researchers looked at the binding instead (mesma sala: os dois pesquisadores olham a lombada costurada do livro de lado; Pipo mira a lupa na lombada)",
       fundo=fundo, personagem=p, frente=fr, lugar=L_SALA, acoes=[dict(em=T8_FIM, faz="zoom", para=1.4, dur=T9_FIM - T8_FIM)])

# ------------------------------------------------------------------ T10: a mancha pula de pagina
c = m.cam(1.4, 0.5, 0.62)
t_stain = tw(7, "stain"); t_draw = tw(7, "drawings")
fundo = [O(c, "abajur", "abajur_chao", LAMP[0], LAMP[1], 1.0, lay="fundo")]
p = [humano(c, "pesquisadora", 300, PESQ_Y, 1.0, [], pose="apontando", aponta_para=[0.8, 0.5], expressao="surpreso", olhar="baixo", **PESQ),
     humano(c, "pesquisador", 690, 1400, 0.95, [], plano="meio", pose="apontando", aponta_para=[-0.5, 0.6], expressao="surpreso", olhar="baixo", **PESQ_H),
     pipo(c, 825, 1655, segura="lupa", olhar="cima", sobrancelha=1.1, boca="o", acoes=[dict(em=t_stain, faz="pula", altura=0.04, som=None)])]
fr = [O(c, "mesa", "mesa_longa", MESA[0], MESA[1], 1.0, lay="frente"),
      O(c, "livro", "livro_voy", BOOKP[0], 1262, 1.0, lay="frente", sobre="mesa", sombra=False, modo="duas")]
m.cena(T9_FIM, c, "T10 a water stain that doesn't line up, and drawings that continue pages later. (o livro aberto em duas paginas distantes: a mancha pula de uma para a outra e a folha cortada continua; barbante vermelho liga as duas)",
       fundo=fundo, personagem=p, frente=fr, lugar=L_SALA, acoes=[dict(em=T9_FIM, faz="zoom", para=1.5, dur=T10_FIM - T9_FIM), dict(em=T9_FIM, faz="pan", para=[0.5, 0.64], dur=T10_FIM - T9_FIM)])

# ------------------------------------------------------------------ T11: PICO: paginas reembaralham, Pipo estoura em "wrong order"
c = m.cam(1.1, 0.5, 0.55)
t_hund = tw(8, "hundreds", 1); t_wrong = tw(8, "wrong"); t_order = tw(8, "order")
p = [pipo(c, 540, shelf, olhar="cima", sobrancelha=1.0,
          acoes=[dict(em=t_hund - 1.2, faz="escala", para=round(PIPO_E * 1.45, 4), dur=1.2, curva="suave"),
                 dict(em=t_wrong, faz="estoura", som="estouro")])]
fr = [W1(c, "paginas", "paginas_voando", 540, 930, 1.15, lay="fundo", u=0.0, motivo="paginas presas no quadro que se soltam e voltam",
         acoes=[dict(em=T10_FIM + 0.3, faz="muda", prop="u", para=1.0, dur=t_order + 0.2 - T10_FIM - 0.3, curva="linear")])]
ce = m.cam(1.2, 0.5, 0.58)
tx = [T(ce, "t_wrong", {"en": "WRONG ORDER", "pt": "FORA DE ORDEM"}, 0.5, 0.12, t_wrong, tam=84, cor="#FFD23F", som="pop2")]
m.cena(T10_FIM, c, "T11 Their answer: someone in the fourteen hundreds bound the book in the wrong order. (PICO: no quadro as paginas se soltam, giram e voltam em outra ordem; a Pipo infla em 'fourteen hundreds' e ESTOURA em 'wrong order': espiga -> pipoca)",
       fundo=[], personagem=p, frente=fr, textos=tx, lugar=L_QUADRO, acoes=[dict(em=T10_FIM, faz="zoom", para=1.2, dur=T11_FIM - T10_FIM)])

# ------------------------------------------------------------------ T12: 600 anos embaralhado
c = m.cam(1.1, 0.46, 0.62)
t_shuf = tw(9, "shuffled")
fundo = [humano(c, "pesquisadora", 130, 1400, 0.98, [], plano="meio", pose="mao_na_cintura", expressao="neutro", olhar="dir", **PESQ),
         humano(c, "pesquisador", 440, 1400, 0.98, [], plano="meio", pose="bracos_cruzados", expressao="neutro", olhar="dir", **PESQ_H)]
p = [pipo(c, 640, 1690, segura="lupa", forma="pipoca", olhar="baixo", sobrancelha=0.5, acoes=[dict(em=T11_FIM, faz="move", para=list(c.mundo(*at(c, 840, 1690))), dur=T12_FIM - T11_FIM - 0.2, curva="linear")])]
fr = [O(c, "mesa", "mesa_longa", 250, 1500, 1.0, lay="frente"),
      O(c, "paginas", "paginas_chao", 600, 1715, 1.0, lay="fundo", sombra=False)]
tx = [T(c, "t_600", {"en": "600 YEARS\nSHUFFLED", "pt": "600 ANOS\nEMBARALHADO"}, 0.5, 0.135, t_shuf, tam=74, cor="#FFD23F", som="pop2")]
m.cena(T11_FIM, c, "T12 So maybe nobody could read it because we've been reading it shuffled for six hundred years. (sala: os dois pesquisadores pensativos; uma fileira longa de paginas soltas no chao; Pipo pipoca anda por elas e troca duas de lugar)",
       fundo=fundo, personagem=p, frente=fr, textos=tx, lugar=L_SALA)

# ------------------------------------------------------------------ T13 = QUADRO 0 de novo (loop): Pipo alinha a mancha contra o abajur e da de ombros
# (camera entra na Pipo e as paginas ficam GRANDES para o deslize ate a mancha casar ler bem; o texto e' posicionado pela camera final)
c = m.cam(CZ1, CX1, CY1)
t_yet = tw(10, "yet"); t_until = tw(10, "Until")
Z13, FX13, FY13 = 2.8, 0.745, 0.835
ce = m.cam(Z13, FX13, FY13)
fundo, p, fr = cenario_sala(c, pesq_expr="surpreso")
sl0 = T12_FIM + 1.0
pp = pipo(c, PIP_S[0], PIP_S[1], olhar="esq", sobrancelha=0.9, forma="pipoca", segura="paginas", u=0.0, paginas_k=3.6, paginas_y=-520, paginas_mao=216, paginas_dy=193,
          acoes=[dict(em=sl0, faz="muda", prop="u", para=1.0, dur=max(1.0, t_yet - sl0 + 0.1), curva="suave"), dict(em=t_yet + 0.2, faz="muda", prop="olhar", para="camera", dur=0.1), dict(em=t_until + 0.15, faz="pula", altura=0.025, som=None)])
fr = list(fr) + [pp]                       # a Pipo desenhada por cima da mesa (as paginas nao ficam atras da perna)
tx = [T(ce, "t_final", {"en": "Did you spot the stain\nin the first shot?", "pt": "Você viu a mancha\nno primeiro quadro?"}, 0.5, 0.125, t_yet, tam=54, cor="#FFD23F", som="pop2")]
m.cena(T12_FIM, c, "T13 Which page comes first? Nobody knows yet. Until then, (volta ao quadro 0 igual: pesquisadora pasma, mancha no livro; a camera entra na Pipo e ela desliza duas paginas grandes contra a luz ate a mancha casar e da de ombros para a camera; pergunta na tela; corte seco para o quadro 0)",
       fundo=fundo, personagem=p, frente=fr, textos=tx, lugar=L_SALA, cenario="sala de livros raros",
       acoes=[dict(em=T12_FIM + 0.15, faz="zoom", para=Z13, dur=0.2), dict(em=T12_FIM + 0.15, faz="pan", para=[FX13, FY13], dur=0.2)])

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
cortes = [T3_FIM, T4_FIM, T5_FIM, T7_FIM, T8_FIM, T10_FIM, T11_FIM]
sfx = [[W_, round(t_ - 0.12, 2), 0.2] for t_ in cortes]
sfx += [[A + "100-cc0-sfx-2/sfx100v2_hit_02.ogg", round(t_sol + 0.1 + (t_never + 0.5 - t_sol) * k / 4, 2), 0.28] for k in range(0, 4)]
sfx += [[A + "pop-sounds/pop3.ogg", round(t_early, 2), 0.22], [A + "pop-sounds/pop3.ogg", round(t_yet, 2), 0.25]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="mapa_antigo", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
