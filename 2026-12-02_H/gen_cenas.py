"""cenas.json do ep027 (H, o caramelo do 303 / Gelert num condomínio) com o MOLDE H + lugar `quarto_bebe` (kit2d/quarto_bebe.py) e o cachorro Paçoca (kit2d/cachorro.py).
Uso: python3 gen_cenas.py [WORK]  (WORK tem o timing.json; saída: WORK/cenas.json). Coordenadas de MUNDO (px de 1080x1920) pelas câmeras.
SEGURANÇA: bebê só aparece dormindo, seguro (no carrinho já no corredor / no colo); o teto cai com o quarto VAZIO."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = sys.argv[1] if len(sys.argv) > 1 else HERE
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.H import MoldeH
import predio_h as PH
TM = json.load(open(f"{WORK}/timing.json"))
m = MoldeH(TM); tw, lin = m.tw, m.lin
CC, CH, CS, CP, CQ = (PH.CHAO[k] for k in ("corredor", "hall", "salao", "portaria", "quarto_bebe"))
# ---- elenco fixo (figurino igual do início ao fim)
CARLA = dict(idade="adulto", corpo="curvilineo", pele="media", cabelo="coque", cabelo_cor="castanho_escuro", roupa="#9CC9F0", calca="#9CC9F0", manga="longa", sapato="#FFFFFF")
SIND = dict(idade="adulto", corpo="forte", pele="clara", cabelo="curto", cabelo_cor="grisalho", barba="bigode", roupa="#8A5A33", estampa="xadrez", calca="#8A5A33", manga="longa")
V_SENHORA = dict(idade="idoso", corpo="magro", pele="clara", cabelo="cacheado", cabelo_cor="rosa", roupa="#F2A0C0", calca="#F2A0C0", oculos=False)
V_RAPAZ = dict(idade="adulto", corpo="magro", pele="escura", cabelo="curto", cabelo_cor="preto", roupa="#8D93A3", calca="#8D93A3", manga="longa")
V_HOMEM = dict(idade="adulto", corpo="medio", pele="morena", cabelo="curto", cabelo_cor="castanho_escuro", roupa="#E88A3E", calca="#3A3F55")
V_MULHER = dict(idade="adulto", corpo="curvilineo", pele="clara", cabelo="rabo_de_cavalo", cabelo_cor="ruivo", roupa="#58B368", calca="#3A3F55")
def tx(c, id, s, sy, em, cor="#FFD23F", tam=76, sx=0.5, som="pop"): return m.T(c, id, s, sx, sy, em, tam=tam, cor=cor, som=som)
def fr(wx, wy): return round(wx / 1080.0, 4), round(wy / 1920.0, 4)
def pt(c, lugar, sx, sy=0.90, acoes=None, sobre="piso", **kw):
    sx = min(max(sx, 0.24), 0.76) if kw.get("forma") else min(max(sx, 0.2), 0.78)
    return m.pipo_tela(c, sx, sy, 0.55, sobre, acoes or [], **kw)
def p303(c, abre=1.0, **kw): return m.porta(c, "303", 250, abre=abre, olho=0.0, interior="escuro", **kw)
def car(c, wx, alca=0, acoes=None, id="car", wy=CC + 50, **kw): return m.O(c, id, "carrinho", wx, wy, 1.0, plano="fundo", sobre="piso", dir=1, alca=alca, acoes=acoes or [], **kw)
def cao(c, wx, id="cao", dy=60, acoes=None, **kw): return m.cao(c, id, wx, "corredor", 1.0, dy, acoes, **kw)
def cmov(wx0, wx1, t0, dur, base=130, s=1.0, wy=CC + 50, tipo_base=None):
    """ação `move` de um objeto que anda em x (centro y fixo): converte base->centro."""
    return dict(em=t0, faz="move", para=fr(wx1, wy - base * s), dur=dur, curva="linear")
SAP = lambda c: m.O(c, "sap", "sapateira", 880, CC + 110, 1.0, plano="fundo", sobre="piso")
def corredor(em, z, cx, cy, liga, fundo=(), pers=(), frente=(), tex=(), pip=True, pipsx=0.9, pipsy=0.90, **kw):
    c = m.camw(z, cx, cy)
    f = [x(c) for x in fundo]; p = [x(c) for x in pers]; fe = [x(c) for x in frente]
    if pip:
        p.append(pt(c, "corredor", pipsx, pipsy, olhar="esq")) if pip is True else p.append(pip(c))
    return m.cena(em, "corredor", c, liga, f, p, fe, [t(c) for t in tex], **kw), c

# ===================== L0 (0,15-5,3) QUADRO 0: perigo/mistério sem som (carrinho sendo puxado, porta 303 escancarada, 3:00)
T0 = 0.0
def q0(em, z, cx, cy, liga, x0, x1, t0, dur, tex=(), cam_ac=None, pip=True, alca=44):
    c = m.camw(z, cx, cy)
    f = [p303(c), SAP(c), car(c, x0, 0, [cmov(x0, x1, t0, dur)])]
    p = [cao(c, x0 + 380, acoes=[cmov(x0 + 380, x1 + 380, t0, dur)], vista="perfil", espelha=True, puxa=True, alca=66, olhar="esq")]
    if pip:
        p.append(m.pipo_em(c, 880, CC + 110 - 212, 0.5, "sapateira", olhar="esq", acoes=[dict(em=0.9, faz="squash", forca=0.1)]))
    return m.cena(em, "corredor", c, liga, f, p, [], [t(c) for t in tex], excecao="quadro 0: o perigo/mistério é o cachorro e o carrinho vazio de gente; ninguém acordou ainda", **({"acoes": cam_ac} if cam_ac else {})), c
q0(0, 1.15, 560, 1090, "Três da manhã, o caramelo arrasta o carrinho do bebê (porta 303 escancarada, escuro, abajur de lua; carrinho com touca amarela; relógio 3:00)", 300, 400, 0.0, 2.0,
   tex=[lambda c: tx(c, "t0", "3:00 DA MANHÃ", 0.115, 0.0, tam=70)], cam_ac=[dict(em=0.2, faz="pan", para=(0.55, 0.585), dur=1.6)])
q0(2.0, 1.9, 700, 1260, "close da pata do caramelo derrapando no granito enquanto puxa a alça preta do carrinho", 400, 470, 2.0, 1.4, pip=False,
   cam_ac=[dict(em=2.0, faz="treme", forca=3, dur=1.2)], tex=[])
q0(3.35, 1.3, 600, 1230, "o caramelo do trezentos e três arrasta o carrinho pro corredor (pan acompanha)", 470, 560, 3.35, 1.8, pip=False,
   cam_ac=[dict(em=3.35, faz="pan", para=(0.60, 0.64), dur=1.8)])

# ===================== L1 (5,5-8,1) uma semana latindo toda noite; grupo do prédio
c = m.camw(1.05, 540, 1010)
m.cena(lin(1), "portaria", c, "Fazia uma semana que ele latia toda noite (janelas do prédio acendendo uma a uma, noite)", [], [pt(c, "portaria", 0.18, 0.92, olhar="dir")], [], [tx(c, "t1", "TODA NOITE", 0.115, lin(1)), tx(c, "t1b", "SEG · QUA · SEX", 0.2, tw(1, "toda"), tam=56, cor="#FFFFFF")],
       excecao="fachada à noite: as janelas acendem a cada latido, sem pessoa na rua")
c = m.camw(1.5, 560, 1000)
m.cena(tw(1, "toda") - 0.1, "corredor", c, "grupo CONDOMÍNIO pipocando: 'ESSE CACHORRO DE NOVO', 'ninguém dorme' (rapaz de moletom com o celular iluminando o rosto)",
       [lambda: None][0:0] or [], [m.pessoa(c, "rapaz", 440, "corredor", 1.0, dy=60, expressao="bravo", segura="celular", olhar="celular", tela="grupo", titulo="CONDOMÍNIO", **V_RAPAZ), pt(c, "corredor", 0.86, 0.92, olhar="esq")], [], [tx(c, "t2", "NINGUÉM DORME", 0.115, tw(1, "noite") - 0.1, cor="#FFFFFF")])

# ===================== L2 (8,15-10,4) SEMENTE do plot: ele late pro mesmo canto do teto; a rachadura
def quarto(em, z, cx, cy, liga, forro, cao_kw=None, cao_x=830, cam_ac=None, tex=(), carrinho=False, fundo_extra=(), excecao="quarto do bebê VAZIO de propósito: só o cachorro e o forro (nenhuma pessoa aqui)", pers_extra=()):
    c = m.camw(z, cx, cy)
    f = [m.forro(c, "forro", 540, **forro)] + [x(c) for x in fundo_extra]
    if carrinho:
        f.append(m.O(c, "car", "carrinho", CARRINHO_X, CQ + 60, 1.0, plano="fundo", sobre="piso", dir=1))
    p = ([m.cao(c, "cao", cao_x, "quarto_bebe", 1.0, 60, vista="perfil", **cao_kw)] if cao_kw else []) + [x(c) for x in pers_extra]
    return m.cena(em, "quarto_bebe", c, liga, f, p, [], [t(c) for t in tex], excecao=excecao, **({"acoes": cam_ac} if cam_ac else {})), c
CARRINHO_X = 540
quarto(lin(2), 1.0, 540, 1000, "Sempre pro mesmo canto do teto (quarto: Paçoca sentado no tapete late com a cabeça erguida; a câmera sobe até o forro com a rachadura fina e o fiapo de pó; carrinho ao lado do berço)",
       dict(rach=0.45, fio=1.0), cao_kw=dict(pose="sentado", alta=1.0, late=True, espelha=False), cao_x=700, carrinho=True,
       cam_ac=[dict(em=lin(2) + 0.1, faz="pan", para=(0.52, 0.30), dur=1.35), dict(em=lin(2) + 0.1, faz="zoom", para=1.5, dur=1.35)],
       tex=[lambda c: tx(c, "t3", "MESMO CANTO DO TETO", 0.8, tw(2, "mesmo"), tam=60, cor="#FFFFFF", sx=0.5)] if False else [])
quarto(tw(2, "teto") - 0.3, 2.4, 540, 400, "close da rachadura fina no forro, com um fiapo de pó (o 'crec' que ninguém nota)", dict(rach=0.6, fio=1.0),
       cam_ac=[dict(em=tw(2, "teto"), faz="treme", forca=2, dur=0.5)], tex=[lambda c: tx(c, "t3", "A RACHADURA", 0.115, tw(2, "teto") - 0.2, tam=84)])

# ===================== L3 (10,4-13,9) o grupo decide: abaixo-assinado no salão
def salao(em, z, cx, cy, liga, pessoas, frente=(), tex=(), pipx=0.88, **kw):
    c = m.camw(z, cx, cy)
    f = [m.O(c, "quadro", "abaixo_assinado", 860, 820, 1.0, parede=True, flutua="quadro de cortiça pendurado na parede")]
    return m.cena(em, "salao", c, liga, f, [p(c) for p in pessoas] + [pt(c, "salao", pipx, 0.92, olhar="esq")], [f_(c) for f_ in frente], [t(c) for t in tex], **kw), c
salao(lin(3), 1.0, 540, 1000, "O grupo do prédio já tinha decidido: esse cachorro vai embora (síndico de roupão xadrez ao lado do quadro de cortiça com o abaixo-assinado 'FORA CÃO DO 303', 9 assinaturas; vizinhos no celular)",
      [lambda c: m.pessoa(c, "sind", 520, "salao", 1.0, dy=40, expressao="bravo", segura="celular", olhar="celular", tela="grupo", titulo="CONDOMÍNIO", **SIND),
       lambda c: m.pessoa(c, "v1", 150, "salao", 1.0, dy=90, expressao="neutro", segura="celular", olhar="celular", tela="msgs", **V_HOMEM)],
      frente=[lambda c: m.O(c, "pasta", "tigela", 330, 1706, 1.0, plano="frente", sobre="mesa", cor="#E88A3E")], tex=[lambda c: tx(c, "t4", "9 ASSINATURAS", 0.115, lin(3) + 0.3)])
c = m.camw(2.0, 560, 880)
m.cena(tw(3, "cachorro") - 0.2, "salao", c, "close do dedo do síndico apertando 'enviar' no grupo: esse cachorro vai embora",
       [m.O(c, "quadro", "abaixo_assinado", 860, 820, 1.0, parede=True, flutua="quadro de cortiça pendurado na parede")],
       [m.pessoa(c, "sind", 520, "salao", 1.0, dy=40, expressao="bravo", segura="celular", olhar="celular", tela="grupo", titulo="CONDOMÍNIO", envio=0.0, acoes=[dict(em=tw(3, "embora"), faz="muda", prop="envio", para=1.0, dur=0.5, curva="linear")], **SIND), pt(c, "salao", 0.86, 0.93, olhar="esq")],
       [], [tx(c, "t5", "ELE VAI EMBORA", 0.115, tw(3, "cachorro"), cor="#FFFFFF")])

# ===================== L4 (14,1-18,2) portas abrindo, todo mundo de celular; ninguém olha pra cima
t4 = lin(4); tp = tw(4, "portas")
def quatro_portas(em, z, cx, cy, liga, cam_ac=None, tex=(), pip=True):
    c = m.camw(z, cx, cy); s = 0.85
    xs = [120, 400, 680, 960]; viz = [V_SENHORA, V_RAPAZ, V_HOMEM, V_MULHER]; ids = ["301", "302", "304", "305"]
    f = [m.porta(c, ids[i], xs[i], abre=0.0, olho=0.0, s=s, acoes=[dict(em=tp + 0.35 * i, faz="muda", prop="abre", para=1.0, dur=0.5, curva="suave")]) for i in range(4)]
    p = [m.pessoa(c, f"v{i}", xs[i] + (40 if i % 2 else -30), "corredor", s * (1.12 if i == 0 else 1.0), dy=70, expressao="surpreso" if i == 0 else "neutro", segura="celular", olhar="celular", tela="msgs",
                  acoes=[dict(em=tp + 0.35 * i, faz="entra", jeito="pop")], **viz[i]) for i in range(4)]
    p.append(m.cao(c, "cao", 560, "corredor", 0.85, 5, vista="frente", late=True, olhar="dir"))
    p.append(pt(c, "corredor", 0.1, 0.92, olhar="dir") if pip else None)
    p = [x for x in p if x]
    return m.cena(em, "corredor", c, liga, f, p, [], [t(c) for t in tex], **({"acoes": cam_ac} if cam_ac else {})), c
quatro_portas(t4, 1.0, 540, 1000, "Agora as portas abrem, travelling mostrando 4 vizinhos de pijama (301 a 305) com o rosto azulado pela tela; Paçoca no meio late para a porta 303",
              cam_ac=[dict(em=t4, faz="pan", para=(0.58, 0.52), dur=2.0)], tex=[lambda c: tx(c, "t6", "4 PORTAS ABREM", 0.115, tp, tam=64)])
def rosto_celular(em, liga, quem, wx, expr, tex, z=1.7, ac=None):
    c = m.camw(z, wx + 40, 1000)
    return m.cena(em, "corredor", c, liga, [m.porta(c, "304", 300, abre=1.0, olho=0.0)], [m.pessoa(c, "v", wx, "corredor", 1.0, dy=60, expressao=expr, segura="celular", olhar="celular", tela="msgs", **quem), m.cao(c, "cao", 760, "corredor", 1.0, 150, vista="frente", late=True)],
                  [], [tx(c, "t7", tex, 0.115, em, cor="#FFFFFF")], excecao=None)
rosto_celular(tw(4, "Todo") - 0.1, "Todo mundo de celular na mão (close: rosto azulado pela tela, ninguém olha para o teto)", V_RAPAZ, 520, "neutro", "TODO MUNDO FILMA")

# ===================== L5 (18,3-21,5) 'Ele roubou o bebê! Filma, filma!'
t5 = lin(5)
c = m.camw(1.2, 560, 1080)
m.cena(t5, "corredor", c, "POV da tela do celular da vizinha: moldura REC, tremido, enquadrando Paçoca e o carrinho do bebê no corredor (bebê dormindo)",
       [p303(c), car(c, 420, 40)], [m.cao(c, "cao", 760, "corredor", 1.0, 60, vista="perfil", espelha=True, puxa=True, olhar="esq", late=True), m.pessoa(c, "sen", 920, "corredor", 1.0, dy=60, expressao="surpreso", segura="celular", olhar="celular", tela="msgs", **V_SENHORA)],
       [m.O(c, "rec", "moldura_rec", 540, 960, 1.0, plano="frente", parede=True, flutua="moldura da tela de gravação do celular")], [tx(c, "t8", "ELE ROUBOU O BEBÊ?!", 0.115, tw(5, "roubou") - 0.1, tam=76)],
       acoes=[dict(em=t5, faz="treme", forca=4, dur=2.0)])
c = m.camw(1.6, 800, 1010)
m.cena(tw(5, "Filma") - 0.1, "corredor", c, "A senhora de bobes rosa grita 'filma, filma!' (plano médio dela; Pipo se encolhe na sapateira)", [SAP(c)],
       [m.pessoa(c, "sen", 700, "corredor", 1.0, dy=60, expressao="bravo", pose="apontando", aponta_para=[-1, -0.3], **V_SENHORA), m.pipo_em(c, 880, CC + 110 - 212, 0.5, "sapateira", olhar="esq", acoes=[dict(em=tw(5, "Filma"), faz="squash", forca=0.2)])], [],
       [tx(c, "t9", "FILMA, FILMA!", 0.115, tw(5, "Filma"), tam=88)])

# ===================== L6 (21,6-23,9) Carla chega correndo e segura a coleira
t6 = lin(6)
c = m.camw(1.1, 520, 1020)
m.cena(t6, "corredor", c, "A Carla chega correndo e segura a coleira (pijama azul-claro, coque bagunçado, chinelo branco; sai pela porta 303; carrinho com o bebê dormindo)",
       [p303(c), car(c, 520, 40)], [m.pessoa(c, "carla", 560, "corredor", 1.0, dy=70, expressao="nervoso", pose="correndo", acoes=[dict(em=t6, faz="entra", jeito="aparece")], **CARLA),
                                    m.cao(c, "cao", 800, "corredor", 1.0, 60, vista="perfil", espelha=True, olhar="esq", late=True, alca=0), pt(c, "corredor", 0.92, 0.92, olhar="esq")], [],
       [tx(c, "t10", "A CARLA CORRE", 0.115, t6, tam=84)])
c = m.camw(2.0, 650, 1010)
m.cena(tw(6, "segura") - 0.2, "corredor", c, "close: a mão da Carla na coleira vermelha, a plaquinha dourada balançando (Paçoca sentado na sapateira, de frente)",
       [m.O(c, "sap2", "sapateira", 780, CC + 110, 1.0, plano="fundo", sobre="piso")],
       [m.pessoa(c, "carla", 500, "corredor", 1.0, dy=70, expressao="bravo", pose="apontando", aponta_para=[1, 0.56], **CARLA), m.cao(c, "cao", 780, "corredor", 1.0, -110, vista="frente", olhar="esq", late=True, sobre="sapateira")],
       [], [tx(c, "t11", "SEGURA A COLEIRA", 0.115, tw(6, "segura"), cor="#FFFFFF", tam=76)])

# ===================== L7 (24,0-26,2) 'Amanhã você sai daqui' + o cachorro olha para dentro
c = m.camw(2.4, 560, 930)
m.cena(lin(7), "corredor", c, "Amanhã você sai daqui, Paçoca (close no rosto da Carla, olhos marejados, brava)", [p303(c, abre=1.0)],
       [m.pessoa(c, "carla", 560, "corredor", 1.0, dy=70, expressao="chorando", **CARLA)], [], [tx(c, "t12", "AMANHÃ VOCÊ SAI", 0.115, lin(7), tam=80)])
c = m.camw(1.9, 420, 1040)
m.cena(tw(7, "Paçoca") - 0.3, "corredor", c, "contraplano: Paçoca de orelha dobrada NÃO olha pra Carla, olha por cima do ombro dela, pra dentro do apartamento (porta 303 aberta)", [p303(c, abre=1.0)],
       [m.pessoa(c, "carla", 760, "corredor", 1.0, dy=70, expressao="triste", **CARLA), m.cao(c, "cao", 470, "corredor", 1.0, 100, vista="perfil", espelha=True, alta=0.3, olhar="esq")], [], [])

# ===================== L8 (26,5-28,6) síndico marca a votação; enquete SIM enchendo
c = m.camw(1.3, 560, 1020)
m.cena(lin(8), "corredor", c, "O síndico marca a votação no grupo (o de roupão xadrez, na porta do apto dele do outro lado do corredor, digitando)",
       [m.porta(c, "301", 840, abre=0.0)], [m.pessoa(c, "sind", 600, "corredor", 1.0, dy=70, expressao="charmoso", segura="celular", olhar="celular", tela="grupo", titulo="CONDOMÍNIO", **SIND), pt(c, "corredor", 0.14, 0.92, olhar="dir")], [], [tx(c, "t13", "VOTAÇÃO MARCADA", 0.115, lin(8))])
c = m.camw(1.0, 540, 1000)
m.cena(tw(8, "votação") - 0.1, "corredor", c, "celular com a enquete 'EXPULSAR O CÃO? SIM / NÃO' e o SIM enchendo com barrinhas", [],
       [m.pessoa(c, "sind", 220, "corredor", 1.0, dy=70, expressao="charmoso", **SIND)],
       [m.O(c, "enq", "tela_enquete", 700, 1450, 1.4, plano="frente", sobre="piso", acoes=[dict(em=tw(8, "votação") + 0.1, faz="muda", prop="sim", para=0.92, dur=1.3, curva="linear"), dict(em=tw(8, "votação") + 0.3, faz="muda", prop="nao", para=0.08, dur=1.0, curva="linear")])], [])

# ===================== L9 (28,6-33,5) E o Paçoca? não olha pra ninguém, olha pra porta aberta (plongée: só ele olha pra cima)
t9 = lin(9)
def gp(em, z, cx, cy, liga, cam_ac, tex=(), dog_alta=0.0, **kw):
    c = m.camw(z, cx, cy); xs = [120, 400, 680, 960]; s = 0.85
    f = [m.porta(c, "301", xs[0], abre=0.0, s=s), m.porta(c, "302", xs[1], abre=0.0, s=s), p303(c, abre=1.0) if False else m.porta(c, "303", xs[2], abre=1.0, olho=0.0, s=s, interior="escuro"), m.porta(c, "305", xs[3], abre=0.0, s=s)]
    p = [m.pessoa(c, f"v{i}", [90, 330, 770, 990][i], "corredor", s, dy=80, expressao="neutro", segura="celular", olhar="celular", tela="msgs", **[V_SENHORA, V_RAPAZ, V_HOMEM, V_MULHER][i]) for i in range(4)]
    p.append(m.cao(c, "cao", 560, "corredor", 0.9, 150, vista="perfil", alta=dog_alta, late=False, espelha=False, olhar="cima"))
    return m.cena(em, "corredor", c, liga, f, p, [], [t(c) for t in tex], acoes=cam_ac, **kw), c
gp(t9, 1.0, 540, 1000, "E o Paçoca? (plano geral do corredor: todos os rostos pra baixo nos celulares, só o Paçoca de cabeça erguida)", None, tex=[lambda c: tx(c, "t14", "PRA BAIXO", 0.115, t9, tam=70, cor="#FFFFFF")], dog_alta=0.9)
c = m.camw(2.0, 620, 1290)
m.cena(tw(9, "Não") - 0.1, "corredor", c, "Não olha pra ninguém (close do Paçoca rosnando baixinho, olhos na porta 303)", [m.porta(c, "303", 250, abre=1.0, interior="escuro")],
       [m.cao(c, "cao", 620, "corredor", 1.0, 120, vista="perfil", espelha=True, alta=0.5, olhar="esq"), pt(c, "corredor", 0.9, 0.93, olhar="esq")], [], [], excecao="close do cachorro: todos os humanos estão fora do quadro (ninguém olha pra ele)")
c = m.camw(1.5, 340, 1180)
m.cena(tw(9, "Olha") - 0.2, "corredor", c, "Olha pra porta aberta (zoom lento passando pelo Paçoca até a porta 303 escura e, no fundo, o abajur de lua)", [m.porta(c, "303", 250, abre=1.0, interior="escuro")],
       [m.cao(c, "cao", 560, "corredor", 1.0, 120, vista="perfil", espelha=True, alta=0.2, olhar="esq")], [], [tx(c, "t15", "OLHA!", 0.115, tw(9, "Olha"), tam=60)],
       acoes=[], excecao="close do cachorro: ele olha pra dentro da porta, sem humano no quadro")

# ===================== L10 (33,7-35,6) estalo: a rachadura corre pelo gesso, pó em fio sobre o lugar VAZIO
t10 = lin(10); te = tw(10, "estalo")
quarto(t10, 1.0, 540, 1000, "Lá dentro, um estalo (quarto vazio, o carrinho já fora; a rachadura corre em zigue-zague e o pó cai em fio sobre as marquinhas das rodas no tapete)",
       dict(rach=0.45, fio=1.0, marcas=1.0), cao_kw=None,
       cam_ac=[dict(em=t10, faz="zoom", para=1.7, dur=1.8), dict(em=t10, faz="pan", para=(0.5, 0.42), dur=1.8)], tex=[])
c = m.camw(1.0, 540, 1000)
m.cena(te - 0.05, "quarto_bebe", c, "o estalo seco: a rachadura corre pelo forro do mesmo canto (câmera parada, depois push-in curto)", [m.forro(c, "forro", 540, rach=1.0, fio=1.0, marcas=1.0,
       acoes=[dict(em=te - 0.05, faz="muda", prop="rach", para=1.0, dur=0.6, curva="linear")])], [], [], [], excecao="quarto vazio: o carrinho já saiu, só a rachadura (suspense)",
       acoes=[dict(em=te + 0.9, faz="zoom", para=1.25, dur=0.8)])

# ===================== L11 (36,0-40,6) VIRADA: o teto cai com o quarto VAZIO; Pipo estoura em 'cai'; todos baixam os celulares
t11 = lin(11); tc = tw(11, "cai")
forro_ac = [dict(em=tc - 0.35, faz="muda", prop="queda", para=1.0, dur=1.4, curva="linear"), dict(em=tc - 0.2, faz="muda", prop="po", para=1.0, dur=1.6, curva="suave")]
c = m.camw(1.0, 540, 1000)
m.cena(t11, "quarto_bebe", c, "O teto do quarto cai inteiro (placas de gesso e nuvem de pó sobre o tapete e a lateral do berço VAZIO; ninguém embaixo, sem sangue)",
       [m.forro(c, "forro", 540, rach=1.0, marcas=1.0, acoes=forro_ac)], [], [], [tx(c, "t16", "O TETO CAI", 0.115, tc - 0.3, tam=76, som="pop2")],
       excecao="quarto vazio: o carrinho já saiu, o teto cai sobre o tapete vazio", acoes=[dict(em=tc - 0.35, faz="flash", dur=0.25), dict(em=tc - 0.35, faz="soco", forca=0.09), dict(em=tc + 0.2, faz="treme", forca=6, dur=0.9)])
te2 = round(tc + 0.4, 2)
c = m.camw(1.0, 540, 1000)
m.cena(te2, "corredor", c, "corredor: todos baixam os celulares ao mesmo tempo e olham pra porta 303, a nuvem de pó saindo devagar; Pipo estoura",
       [p303(c), SAP(c)], [m.pessoa(c, "v0", 380, "corredor", 0.9, dy=80, expressao="surpreso", **V_SENHORA), m.pessoa(c, "v1", 650, "corredor", 0.9, dy=80, expressao="surpreso", **V_RAPAZ),
        m.pessoa(c, "carla", 840, "corredor", 1.0, dy=70, expressao="surpreso", **CARLA), m.cao(c, "cao", 540, "corredor", 1.0, 150, vista="perfil", espelha=True, po=1.0, alta=0.2, olhar="esq"),
        m.pipo_em(c, 880, CC + 110 - 212, 0.5, "sapateira", olhar="esq", acoes=[dict(em=te2, faz="estoura", som="estouro", volume=0.7), dict(em=te2 + 0.5, faz="pula", altura=22)])], [],
       [tx(c, "t17", "TODOS BAIXAM O CELULAR", 0.115, te2 + 0.1, tam=66, cor="#FFFFFF")], acoes=[dict(em=te2, faz="flash", dur=0.2), dict(em=te2, faz="soco", forca=0.06)])
c = m.camw(1.0, 540, 1000)
tl = tw(11, "lugar") - 0.2
quarto(tw(11, "Em") - 0.2, 1.0, 540, 1000, "Em cima do lugar onde o carrinho ficava (quarto: o monte de gesso sobre o tapete vazio, marquinhas das rodas, poeira assentando)", dict(rach=1.0, queda=1.0, po=0.5, marcas=1.0),
       cam_ac=None, tex=[lambda c: tx(c, "t18", "LUGAR VAZIO", 0.115, tw(11, "Em"), tam=60, cor="#FFFFFF")])
c = m.camw(2.0, 840, 1010)
m.cena(tw(11, "ficava") - 0.2, "corredor", c, "close da Carla soltando a coleira e levando a mão à boca; depois ela abraça o Paçoca, com pó branco no lombo", [],
       [m.pessoa(c, "carla", 840, "corredor", 1.0, dy=70, expressao="chorando", pose="mao_na_cintura", **CARLA), m.cao(c, "cao", 620, "corredor", 1.0, 150, vista="frente", po=1.0, olhar="dir")], [], [])

# ===================== L12 (42,1-46,0) uma semana latindo pro teto; ninguém olhou pra cima
t12 = lin(12)
quarto(t12, 2.0, 540, 330, "Uma semana latindo pro teto (câmera lenta: a rachadura do forro em destaque, agora aberta)", dict(rach=1.0, fio=0.0, queda=0.0), tex=[lambda c: tx(c, "t19", "UMA SEMANA", 0.115, t12, tam=60)],
       cam_ac=[dict(em=t12, faz="zoom", para=2.4, dur=2.2)]) if False else None
quarto(t12, 1.0, 540, 1000, "Uma semana latindo pro teto (o buraco do forro aberto, o quarto vazio; Paçoca sentado latindo pra cima, como toda noite)", dict(rach=1.0, queda=1.0, po=0.25, marcas=1.0), cao_kw=dict(pose="sentado", alta=1.0, late=True, po=1.0), cao_x=720,
       cam_ac=None, tex=[lambda c: tx(c, "t19", "UMA SEMANA", 0.115, t12, tam=60)], excecao="o quarto vazio e o cachorro latindo pro teto", pers_extra=())
c = m.camw(1.3, 540, 1100)
tn = tw(12, "Ninguém")
m.cena(tn - 0.1, "corredor", c, "Ninguém olhou pra cima (contra-plongée: os vizinhos olhando PELA PRIMEIRA VEZ pro alto, sem a luz do celular no rosto; Pipo pipoca no braço do carrinho)",
       [car(c, 330, 0), SAP(c)], [m.pessoa(c, "v0", 560, "corredor", 1.0, dy=70, expressao="surpreso", olhar="cima", **V_SENHORA), m.pessoa(c, "v1", 800, "corredor", 1.0, dy=70, expressao="surpreso", olhar="cima", **V_RAPAZ),
                                  m.pipo_tela(c, 0.2, 0.93, 0.5, "piso", [], forma="pipoca", olhar="cima")], [],
       [tx(c, "t20", "NINGUÉM OLHOU PRA CIMA", 0.115, tn, tam=66, cor="#FFFFFF")])

# ===================== L13 (46,3-50,2) frase-síntese: tem barulho que é bagunça e tem barulho que é aviso
t13 = lin(13)
def final_cena(em, liga, z, cx, cy, tex=(), acordado=0.0, cam_ac=None, abana=False):
    c = m.camw(z, cx, cy); X = 470
    f = [m.porta(c, "303", 880, abre=1.0, interior="escuro", s=0.9)]
    p = [m.pessoa(c, "carla", X, "corredor", 1.0, dy=90, expressao="feliz" if acordado else "triste", pose="sentado", assento=True, olhar="camera", **CARLA),
         m.pessoa(c, "v0", 150, "corredor", 0.9, dy=70, expressao="neutro", **V_SENHORA), m.pessoa(c, "v1", 790, "corredor", 0.9, dy=70, expressao="neutro", **V_RAPAZ),
         m.cao(c, "cao", 700, "corredor", 1.0, 150, vista="perfil", espelha=True, pose="sentado", po=1.0, rabo_vel=9 if abana else 3.0, olhar="esq")]
    fe = [m.O(c, "bebe", "bebe_colo", X + 10, 960, 1.0, plano="frente", parede=True, flutua="bebê dormindo no colo da Carla (segura, no corredor)", acordado=acordado)]
    return m.cena(em, "corredor", c, liga, f, p, fe, [t(c) for t in tex], **({"acoes": cam_ac} if cam_ac else {})), c
final_cena(t13, "Tem barulho que é bagunça, e tem barulho que é aviso (Carla sentada no corredor com o bebê dormindo no colo, Paçoca ao lado com pó no lombo; vizinhos de celular abaixado)", 1.2, 520, 1010,
           tex=[lambda c: tx(c, "t21", "BAGUNÇA OU AVISO?", 0.115, tw(13, "bagunça"), tam=76)], cam_ac=[dict(em=t13, faz="pan", para=(0.5, 0.53), dur=3.5)])

# ===================== L14 (50,4-54,8) a lenda de Gelert (gravura), sem violência
c = m.camw(1.0, 540, 1000); t14 = lin(14); tgb = tw(14, "um")
GX = "gravura de livro: ilustração em pergaminho"
m.cena(t14, "corredor", c, "A lenda conta que, no País de Gales (gravura de livro antigo: castelo galês e o príncipe de capa, de costas; a gravura se aproxima)", [],
       [], [m.O(c, "grav", "gravura_gelert", 540, 960, 1.0, plano="frente", parede=True, flutua=GX, acoes=[dict(em=t14, faz="escala", para=1.25, dur=2.4)])], [tx(c, "t22", "lenda de Gelert", 0.115, t14, tam=64, cor="#4A3524")],
       excecao="gravura de livro antigo (transição ilustrada da lenda), sem personagem do mundo", acoes=[])
m.cena(tgb, "corredor", c, "um príncipe não esperou o cachorro explicar (corte: o cão deitado ao lado do berço de madeira e a lápide GELERT, em close, com movimento lento)", [],
       [], [m.O(c, "grav", "gravura_gelert", 654, 124, 1.9, plano="frente", parede=True, flutua=GX, acoes=[dict(em=tgb, faz="escala", para=2.3, dur=2.0), dict(em=tgb, faz="move", para=fr(700, 60), dur=2.0)])], [tx(c, "t22b", "o cão ficou calado", 0.115, tgb, tam=60, cor="#4A3524")],
       excecao="gravura de livro antigo (transição ilustrada da lenda), sem personagem do mundo", acoes=[])

# ===================== L15 (55,0-56,5) Aqui deu tempo
t15 = lin(15)
final_cena(t15, "Aqui, deu tempo (close do Paçoca abanando o rabo, Carla beijando a cabeça dele; o bebê acorda e segura a orelha dobrada)", 1.6, 600, 1060, tex=[lambda c: tx(c, "t23", "AQUI, DEU TEMPO", 0.115, t15, tam=84)],
           acordado=1.0, abana=True, cam_ac=[dict(em=t15, faz="pan", para=(0.56, 0.55), dur=1.4)])

# ===================== L16 (56,8-60,0) o Paçoca vira síndico
t16 = lin(16); tp2 = tw(16, "síndico")
c = m.camw(1.2, 560, 1020)
m.cena(t16, "hall", c, "Na votação do dia seguinte, o Paçoca virou síndico (hall de dia: Paçoca sentado no balcão de mármore com o crachá 'SÍNDICO' na coleira; o síndico de roupão xadrez de braços cruzados, emburrado; escaninhos ao fundo)",
       [m.O(c, "esc", "escaninhos", 420, 760, 1.0, parede=True, flutua="pendurado na parede")],
       [m.pessoa(c, "sind", 220, "hall", 1.0, dy=60, expressao="bravo", pose="bracos_cruzados", **SIND), m.pipo_em(c, 480, 1640, 0.5, "prateleira", forma="pipoca", olhar="esq") if False else pt(c, "hall", 0.86, 0.93, forma="pipoca", olhar="esq")],
       [m.O(c, "cao", "bicho", 360, 1560, 0.9, plano="frente", sobre="prateleira", especie="cachorro", vista="frente", po=0.0, late=False, olhar="camera"), m.O(c, "crach", "cracha_sindico", 360, 1500, 0.8, plano="frente", parede=True, flutua="pendurado na coleira")],
       [tx(c, "t24", "PAÇOCA: SÍNDICO", 0.115, tw(16, "Paçoca"), tam=84)])
c = m.camw(1.0, 540, 1000)
m.cena(tp2 - 0.1, "hall", c, "enquete do grupo: 'SÍNDICO: PAÇOCA 100%' (a tela do celular com a barra cheia)", [],
       [m.pessoa(c, "sind", 220, "hall", 1.0, dy=60, expressao="bravo", pose="bracos_cruzados", **SIND), pt(c, "hall", 0.86, 0.93, forma="pipoca", olhar="esq")],
       [m.O(c, "enq", "tela_enquete", 700, 1620, 1.2, plano="frente", sobre="prateleira", titulo="SÍNDICO: PAÇOCA?", sim=0.0, nao=0.0, acoes=[dict(em=tp2, faz="muda", prop="nao", para=1.0, dur=0.9, curva="linear")])], [])

# ===================== L17 (60,3-62,9) final: manda pra quem tem um caramelo que late demais
t17 = lin(17); tq = tw(17, "caramelo")
c = m.camw(1.0, 540, 1000)
m.cena(t17, "portaria", c, "Manda pra quem tem um caramelo que late demais (portaria ao amanhecer: Paçoca na calçada em frente à porta de vidro, de cabeça erguida olhando pro alto do prédio; Carla de pijama atrás)",
       [], [m.pessoa(c, "carla", 780, "portaria", 1.0, dy=70, expressao="feliz", **CARLA), m.cao(c, "cao", 400, "portaria", 1.0, 120, vista="perfil", pose="sentado", alta=0.9, po=1.0, rabo_vel=8.0), pt(c, "portaria", 0.1, 0.93, forma="pipoca", olhar="dir")], [],
       [tx(c, "t25", "manda pra quem tem um caramelo", 0.115, t17, tam=60)])
c = m.camw(1.6, 560, 1000)
m.cena(tq - 0.1, "portaria", c, "celular com o contato 'DONO DO CARAMELO' e a seta de enviar (fecho limpo)", [],
       [m.pessoa(c, "carla", 520, "portaria", 1.0, dy=70, expressao="feliz", segura="celular", olhar="celular", tela="amigo", envio=0.0, acoes=[dict(em=tq + 0.3, faz="muda", prop="envio", para=1.0, dur=1.2, curva="linear")], **CARLA),
        pt(c, "portaria", 0.8, 0.93, forma="pipoca", olhar="esq")], [], [tx(c, "t26", "DONO DO CARAMELO", 0.115, tq, tam=72, cor="#FFFFFF")])

# ===================== som (cues do roteiro: pulso/rodinhas -> plim -> latido -> quase silêncio -> estalo -> estrondo -> piano -> tema)
SF = "assets/sfx/100-cc0-sfx-2/sfx100v2_"; BF = "assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_"; CR = "assets/sfx/80-cc0-creature-sfx/"; PP = "assets/sfx/3-pop-sounds/"
sfx = [["assets/sfx/heartbeat-sounds/heartbeat_slow_0.wav", 0.0, 0.5], [SF + "footstep_wood_01.ogg", 0.4, 0.45], [SF + "metal_01.ogg", 0.9, 0.3], [SF + "footstep_wood_02.ogg", 1.5, 0.45],
       [CR + "breath.ogg", 2.1, 0.5], [SF + "footstep_wood_03.ogg", 2.6, 0.45], [SF + "metal_02.ogg", 3.1, 0.3], [SF + "footstep_wood_04.ogg", 3.7, 0.45],
       [CR + "barking_01.ogg", lin(1) + 0.3, 0.35], ["assets/sfx/escritorio-cc0/msg.wav", lin(1) + 1.2, 0.3], ["assets/sfx/escritorio-cc0/msg.wav", lin(1) + 1.6, 0.3],
       [CR + "barking_02.ogg", lin(2) + 0.1, 0.45], [BF + "wood_breaking_01.ogg", tw(2, "teto"), 0.18],
       [SF + "wood_hit_01.ogg", lin(3) + 0.5, 0.3], ["assets/sfx/escritorio-cc0/msg.wav", tw(3, "embora"), 0.45],
       [SF + "door_03.ogg", tp, 0.4], [SF + "door_02.ogg", tp + 0.35, 0.4], [SF + "door_03.ogg", tp + 0.7, 0.4], [SF + "door_02.ogg", tp + 1.05, 0.4], [SF + "misc_05.ogg", tw(4, "Todo"), 0.25],
       [SF + "switch_01.ogg", t5 + 0.1, 0.3], [CR + "barking_01.ogg", tw(5, "roubou"), 0.3], ["assets/sfx/memes/grilo.ogg", tw(5, "Filma") - 0.9, 0.35],
       [SF + "footstep_wood_01.ogg", t6 + 0.1, 0.4], [SF + "footstep_wood_02.ogg", t6 + 0.4, 0.4], [SF + "footstep_wood_01.ogg", t6 + 0.7, 0.4], [SF + "footstep_wood_02.ogg", t6 + 1.0, 0.4],
       [PP + "pop2.ogg", lin(8) + 0.5, 0.4], [PP + "pop1.ogg", tw(8, "votação") + 0.2, 0.35], [PP + "pop2.ogg", tw(8, "votação") + 0.6, 0.35], [PP + "pop3.ogg", tw(8, "votação") + 1.0, 0.35],
       [CR + "breath.ogg", tw(9, "Não"), 0.6], [CR + "grunt_02.ogg", tw(9, "Não") + 0.6, 0.35],
       [BF + "wood_breaking_02.ogg", te - 0.05, 0.9], ["assets/sfx/deep-bone-crackbreak-sfx/Deep Break 3.wav", te, 0.55],
       ["assets/sfx/memes/riser.ogg", round(tc - 1.5, 2), 0.35], [BF + "rock_falling_03.ogg", round(tc - 0.35, 2), 1.0], [BF + "hit_07.ogg", round(tc - 0.3, 2), 0.9], ["assets/sfx/deep-bone-crackbreak-sfx/Deep Break 7.wav", round(tc - 0.3, 2), 0.8],
       [BF + "rock_falling_06.ogg", round(tc + 0.15, 2), 0.6], [PP + "pop2.ogg", te2, 1.0], ["assets/sfx/rain-long-thunder/thunder-1.ogg", round(tc - 0.3, 2), 0.0],
       [CR + "barking_02.ogg", t12 + 0.2, 0.4], [CR + "cute_03.ogg", t15 + 0.6, 0.4], [CR + "barking_01.ogg", tw(16, "síndico") + 0.6, 0.5], [PP + "pop3.ogg", tp2, 0.4],
       [PP + "pop1.ogg", tq + 0.3, 0.4], ["assets/sfx/escritorio-cc0/msg.wav", tq + 1.3, 0.4]]
sfx = [s for s in sfx if os.path.exists(os.path.join(HERE, "..", "..", s[0] if isinstance(s[0], str) else s[0][0]))]
CFG = m.monta(sfx=sfx, musica="misterio", musica_inicio=0, silencios=[[round(lin(10) - 0.6, 2), round(tc - 0.35, 2)]], musica_ganho=1.4, volume_whoosh=0.0)
for e in m.valida(aviso=True): print("VALIDA:", e)
m.salva(CFG, WORK); print("cenas:", len(m.cenas))
