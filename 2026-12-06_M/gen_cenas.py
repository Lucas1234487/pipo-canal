"""cenas.json do 2026-12-06_M ("seu carrinho nao e' lista, e' um museu"): estilo isometrico_lofi, UM MUNDO isometrico em 5 lugares (quarto -> museu -> rua de lojas ->
vitrine -> sala de Natal -> quarto). Molde C com um lugar-guarda-chuva ("lofi_mundo"); o fundo de cada cena vem de cena["lugar"] ("<tag>: descricao").
Posicoes em px de MUNDO (1080x1920); iso(gx, gy, z) e' a projecao 2:1 do estilo."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "..", "kit2d"), "/home/claude/pipo-canal/kit2d"):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos.isometrico_lofi import iso
from estilos import lofi_lugares as LL

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0

MC.LUGARES["lofi_mundo"] = dict(
    cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1000,
    descricao="mundo isometrico lofi",
    superficies={"piso": 0, "cama": 1165, "caixa": 1207, "sofa": 1226})
m = Molde("lofi_mundo", TM)
m.BASE.update({k: v[0] for k, v in LL.BASE_SOMBRA.items()})
L, tw, lin = m.lin, m.tw, m.lin


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sobre", "piso")
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def P(c, id, tipo, wx, wy, s=1.0, motivo="preso na parede", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, parede=True, flutua=motivo, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def moca(c, wx, wy, s=0.8, expr="neutro", acoes=None, **kw):
    d = dict(idade="adulto", corpo="curvilineo", cabelo="longo", cabelo_cor="castanho_escuro", pele="media", roupa="#2FA59A", calca="#2B3A67", sapato="#F2F2F2",
             expressao=expr, olhar="camera")
    d.update(kw)
    sx, sy = at(c, wx, wy)
    return m.humano(c, "moca", sx, sy, s * c.z, acoes=acoes or [], sobre="piso", **d)


def pipo(c, wx, wy, s=0.45, sobre="piso", acoes=None, forma=None, olhar="esq", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def cam(z=1.0, cx=0.5, cy=0.5):
    return m.cam(z, cx, cy)


def cam_em(z, wx, wy):
    """Camera centrada num ponto de mundo."""
    return m.cam(z, round(wx / PX, 4), round(wy / PY, 4))


# ------------------------------------------------------------------ lugar: quarto (o do quadro 0)
Q_MOCA = iso(0.30, 0.80)        # ~ (319, 1397)
Q_CARRO = iso(0.60, 0.62)       # ~ (527, 1396)
Q_CAMA = iso(0.62, 0.27, 128)   # topo do colchao na borda da frente: Pipo sentada
QUARTO = "quarto: quarto a noite, cama e janela com chuva e luz de rua, abajur aceso, tapete, escrivaninha"


def quadro0(c, texto=None, loop=False):
    """QUADRO 0: moca (~35% da altura) SURPRESA com o celular ao lado do carrinho transbordando (contador 47); Pipo espiga sentada na beira da cama."""
    fundo = [O(c, "carrinho", "carrinho_super", Q_CARRO[0], Q_CARRO[1], 1.25, n=47, sombra=False,
               acoes=[] if loop else [dict(em=0.0, faz="treme", dur=0.4, forca=0.004)])]
    pers = [moca(c, Q_MOCA[0], Q_MOCA[1], 0.88, "surpreso", acoes=[dict(em=0.0, faz="treme", dur=1.6 if not loop else 1.2, forca=0.008)], segura="celular", olhar="celular", tela="msgs", n=3),
            pipo(c, Q_CAMA[0], Q_CAMA[1], 0.42, sobre="cama", olhar="esq", acoes=[dict(em=0.0, faz="treme", dur=1.2, forca=0.012)])]
    textos = [T(c, "t0", texto, 0.5, 0.115, 0.0, tam=88, cor="#FFD23F", sai=0.3 if not loop else None)] if texto else []
    return fundo, pers, textos


# ------------------------------------------------------------------ cena 0: quadro 0 (0 a 3,0 s)
c = cam()
f, p, tx = quadro0(c, "NÃO É LISTA")
m.cena(0, c, "Seu carrinho não é lista de compras (quadro 0: a moça surpresa ao lado do carrinho de supermercado transbordando, contador 47)", fundo=f, personagem=p, textos=tx,
       lugar=QUARTO, acoes=[dict(em=0.0, faz="soco", forca=0.05)])

# ------------------------------------------------------------------ cena 0b: "É um museu" (3,0 s): aproxima o carrinho, placa MUSEU
t_e = tw(0, "É", 2)
c = cam_em(1.35, 500, 1250)
fundo = [O(c, "carrinho", "carrinho_super", Q_CARRO[0], Q_CARRO[1], 1.25, n=47, sombra=False)]
pers = [moca(c, Q_MOCA[0], Q_MOCA[1], 0.88, "surpreso", acoes=[dict(em=t_e, faz="expressao", para="envergonhado")], segura="celular", olhar="celular", tela="msgs", n=3),
        pipo(c, Q_CAMA[0], Q_CAMA[1], 0.42, sobre="cama", olhar="esq", acoes=[dict(em=t_e, faz="pula", altura=0.02, som="pop")])]
m.cena(round(t_e - 0.02, 2), c, "É um museu (aproxima do carrinho cheio; o título MUSEU entra)", fundo=fundo, personagem=pers,
       textos=[T(c, "tm", "MUSEU", 0.6, 0.105, tw(0, "museu") - 0.05, tam=120, cor="#FFD23F", som="pop2")], lugar=QUARTO)

# ------------------------------------------------------------------ cena 1: museu (3,94 s)
MUSEU = "museu: salao de museu, piso de madeira, quadros na parede, cordao de veludo, placa SALA 47, pedestais com os itens do carrinho"
P_A, P_B, P_C = iso(0.30, 0.10), iso(0.58, 0.10), iso(0.86, 0.10)
c = cam()
fundo = [O(c, "pA", "pedestal_museu", P_A[0], P_A[1], 1.0, item="airfryer", placa="AIR FRYER", placa2="desde março", teia=True,
           acoes=[dict(em="Quarenta", faz="entra", jeito="pop", som="pop")]),
         O(c, "pB", "pedestal_museu", P_B[0], P_B[1], 1.0, item="tenis", placa="TÊNIS", placa2="desde abril",
           acoes=[dict(em="itens", faz="entra", jeito="pop", som="pop")]),
         O(c, "pC", "pedestal_museu", P_C[0], P_C[1], 1.0, item="luminaria", placa="LUMINÁRIA", placa2="desde sempre", teia=True,
           acoes=[dict(em="esperando", faz="entra", jeito="pop", som="pop")]),
         O(c, "cordao", "cordao_veludo", iso(0.38, 0.50)[0], iso(0.38, 0.50)[1], 1.0, vao=335),
         ]
for e in fundo:       # as acoes usam a palavra da fala como ancora: troca "Quarenta" etc. pelo tempo exato
    for a in e["acoes"]:
        if isinstance(a.get("em"), str):
            a["em"] = tw(1, a["em"])
fundo[3]["acoes"] = []
pers = [moca(c, 230, 1440, 0.74, "envergonhado", acoes=[dict(em=tw(1, "esperando"), faz="expressao", para="nervoso")], olhar="camera"),
        pipo(c, 470, 1200, 0.42, acoes=[dict(em=lin(1), faz="entra", jeito="pop", som="pop", dur=0.4), dict(em=tw(1, "itens"), faz="pula", altura=0.025, som=None)], olhar="dir")]
m.cena(lin(1) - 0.04, c, "Quarenta e sete itens, todos esperando baixar (pedestais com plaquinha 'desde março'; a Pipo guia entra pela porta do salão; teia num item)", fundo=fundo, personagem=pers,
       lugar=MUSEU)

# ------------------------------------------------------------------ cena 2: rua de lojas (6,82 s), 4 cortes
RUA = "rua: rua de lojas a noite, fachadas com luzinhas de Natal, outdoor 12.12, calendario SAB 12 no poste"
NOMES = [("SHOPEE", "e", 0.75, "#2F6F8F", "Shopee", 9.25), ("MERCADO|LIVRE", "e", 0.25, "#8A5AA0", "Livre", 10.4), ("AMAZON", "d", 0.25, "#3F7A6A", "Amazon", 10.98),
         ("MAGALU", "d", 0.75, "#B0553E", "Magalu", 11.66)]
T_PISCA = tw(2, "piscando")


def sinais(c, acesos):
    """Os 4 letreiros (so o nome, sem logo). `acesos`: quais estao acesos desde o inicio da cena; os outros acendem na palavra da fala."""
    els = []
    for k, (nome, lado, u, cor, palavra, _) in enumerate(NOMES):
        x, y = iso(0, u, 480) if lado == "e" else iso(u, 0, 480)
        t_ac = tw(2, "Mercado") if nome.startswith("MERCADO") else tw(2, palavra)
        ac = []
        if k in acesos:
            ac = [dict(em=T_PISCA, faz="muda", prop="acesa", para=0.55, dur=0.18), dict(em=T_PISCA + 0.25, faz="muda", prop="acesa", para=1.0, dur=0.18)]
        els.append(P(c, f"loja{k}", "letreiro_loja", x, y, 1.0, "letreiro preso na fachada", nome=nome, lado=lado, cor=cor, w=250 if "|" in nome else 230, h=104 if "|" in nome else 92,
                     acesa=1.0 if k in acesos else 0.0,
                     acoes=([] if k in acesos else [dict(em=t_ac, faz="muda", prop="acesa", para=1.0, dur=0.25, som="tique" if True else None)]) + ac))
    return els


OUT = iso(0.34, 0.36)
POSTE = iso(0.09, 0.58)
# 2a: 6,82 a 9,15, rua larga: outdoor 12.12, calendario SAB 12
c = cam()
fundo = sinais(c, acesos=[]) + [O(c, "out", "outdoor_1212", OUT[0], OUT[1], 1.0), O(c, "poste", "poste_calendario", POSTE[0], POSTE[1], 1.0)]
pers = [moca(c, 560, 1450, 0.74, "surpreso", acoes=[dict(em=tw(2, "doze"), faz="treme", dur=1.0, forca=0.01)], segura="celular", olhar="celular", tela="msgs", n=3),
        pipo(c, 831, 1215, 0.4, olhar="esq", acoes=[dict(em=tw(2, "sábado"), faz="pula", altura=0.03, som="pop")])]
m.cena(lin(2) - 0.04, c, "Aí chega o doze do doze, sábado (rua de lojas à noite, outdoor 12.12 piscando, folhinha SÁB 12 no poste)", fundo=fundo, personagem=pers, lugar=RUA)
# 2b: 9,15 a 10,9, parede esquerda: Shopee e Mercado Livre acendem
t2b = tw(2, "Shopee") - 0.1
c = cam_em(1.55, 250, 1070)
fundo = sinais(c, acesos=[])
pers = [pipo(c, 250, 1235, 0.4, olhar="cima", acoes=[dict(em=tw(2, "Shopee"), faz="pula", altura=0.03, som="pop"), dict(em=tw(2, "Mercado"), faz="pula", altura=0.03, som="pop")])]
m.cena(round(t2b, 2), c, "Shopee, Mercado Livre (as duas fachadas da esquerda acendem uma a uma, só o nome em letra simples)", fundo=fundo, personagem=pers, lugar=RUA)
# 2c: 10,9 a 12,25, parede direita: Amazon e Magalu
t2c = tw(2, "Amazon") - 0.1
c = cam_em(1.55, 830, 1070)
fundo = sinais(c, acesos=[0, 1])
pers = [pipo(c, 700, 1235, 0.4, olhar="dir", acoes=[dict(em=tw(2, "Amazon"), faz="pula", altura=0.03, som="pop"), dict(em=tw(2, "Magalu"), faz="pula", altura=0.03, som="pop")])]
m.cena(round(t2c, 2), c, "Amazon, Magalu (as duas fachadas da direita acendem)", fundo=fundo, personagem=pers, lugar=RUA)
# 2d: 12,25 a 13,55, rua larga: todo app piscando
t2d = tw(2, "todo") - 0.06
c = cam()
fundo = sinais(c, acesos=[0, 1, 2, 3]) + [O(c, "out", "outdoor_1212", OUT[0], OUT[1], 1.0), O(c, "poste", "poste_calendario", POSTE[0], POSTE[1], 1.0)]
pers = [moca(c, 560, 1450, 0.74, "nervoso", acoes=[dict(em=t2d, faz="treme", dur=1.2, forca=0.014)], segura="celular", olhar="celular", tela="msgs", n=3),
        pipo(c, 831, 1215, 0.4, olhar="esq", acoes=[dict(em=T_PISCA, faz="treme", dur=1.0, forca=0.02)])]
m.cena(round(t2d, 2), c, "todo app piscando (todas as fachadas piscam, a moça com o celular vibrando)", fundo=fundo, personagem=pers, lugar=RUA)

# ------------------------------------------------------------------ cena 3: vitrine de tenis (13,55 s)
VITRINE = "vitrine: vitrine de loja de tenis, prateleira com spot de luz, vidro, calcada na frente"
SH = iso(0.30, 0, 300)         # tenis na prateleira do meio
VPIPO = iso(0.62, 0.07)
T_MARCO, T_CARO, T_MAIS = tw(3, "março"), tw(3, "caro"), tw(3, "mais")
c = cam_em(1.3, 800, 1030)
fundo = [P(c, "tenis", "tenis_etiqueta", SH[0], SH[1], 1.1, "apoiado na prateleira da vitrine", u=0.0, acoes=[dict(em=tw(3, "tênis"), faz="squash", forca=0.08, som="pop")])]
pers = [moca(c, 560, 1438, 0.72, "neutro", acoes=[dict(em=T_MARCO, faz="expressao", para="surpreso")]),
        pipo(c, VPIPO[0], VPIPO[1], 0.45, olhar="esq", acoes=[dict(em=lin(3), faz="entra", jeito="pop", som="pop", dur=0.4),
                                                             dict(em=T_MARCO, faz="escala", para=round(0.45 * 1.5 / c.z / 1.0, 4), dur=1.0, curva="suave"),
                                                             dict(em=T_MARCO, faz="treme", dur=1.0, forca=0.012)])]
m.cena(round(lin(3) - 0.04, 2), c, "E aquele tênis que você viu em março? (vitrine de tênis; o tênis na prateleira com etiqueta; a Pipo encosta o nariz no vidro e INFLA em 'março')", fundo=fundo, personagem=pers, lugar=VITRINE)

t3b = round(T_MAIS - 0.12, 2)
c = cam_em(1.4, 830, 1010)
fundo = [P(c, "tenis", "tenis_etiqueta", SH[0], SH[1], 1.1, "apoiado na prateleira da vitrine", u=0.0,
           acoes=[dict(em=T_MAIS, faz="muda", prop="u", para=1.0, dur=0.55, som="tique", volume=0.5)])]
pers = [moca(c, 560, 1438, 0.72, "surpreso", acoes=[dict(em=T_CARO, faz="expressao", para="gargalhada")]),
        pipo(c, VPIPO[0], VPIPO[1], 0.45 * 1.5, olhar="esq",
             acoes=[dict(em=t3b, faz="treme", dur=T_CARO - t3b, forca=0.02), dict(em=T_CARO, faz="estoura", som="estouro")])]
m.cena(t3b, c, "Tá mais caro (a etiqueta vira para o número maior, a Pipo estoura e vira pipoca no vidro)", fundo=fundo, personagem=pers, lugar=VITRINE,
       acoes=[dict(em=T_CARO, faz="flash", cor="#FFD58A")])

# ------------------------------------------------------------------ cena 4: sala de Natal (17,21 s)
SALA = "sala: sala com arvore de Natal acesa, lareira com meias, tapete e sofa"
CX = iso(0.60, 0.50)
T_NATAL, T_PORQUE, T_COMPRA = tw(4, "Natal"), tw(4, "porque"), tw(4, "compra")
c = cam()
CX = iso(0.62, 0.26); CXP = (CX[0], CX[1])
PIPO_Y_CHAO = 1470
e_p = 0.4
pipo_topo = (CXP[0], CXP[1] - 86)
fundo = [P(c, "caixa_mao", "caixa_entrega", 440, 1215, 0.9, "nos bracos da moça", chao=False, plano="frente", acoes=[dict(em=T_PORQUE, faz="sai", jeito="pop")]),
         O(c, "caixa", "caixa_entrega", CXP[0], CXP[1], 1.0, acoes=[dict(em=T_PORQUE, faz="entra", jeito="cai", som="queda")])]
pers = [moca(c, 440, 1460, 0.78, "gargalhada", acoes=[dict(em=T_COMPRA, faz="pula", altura=0.012), dict(em=T_NATAL, faz="expressao", para="envergonhado")], segura=None, olhar="camera"),
        pipo(c, 150, 1226, e_p, sobre="sofa", forma="pipoca", olhar="dir", acoes=[dict(em=T_NATAL, faz="move", para=[round(pipo_topo[0] / PX, 4), round((pipo_topo[1] - 200 * e_p) / PY, 4)], dur=0.35),
                                                                             dict(em=T_NATAL, faz="pula", altura=0.04, som="pop")])]
m.cena(round(lin(4) - 0.04, 2), c, "Você compra mesmo assim, porque agora é Natal (sala com árvore; a moça põe a caixa de entrega debaixo da árvore, rindo de culpa; a pipoca Pipo pula na caixa)",
       fundo=fundo, personagem=pers, lugar=SALA)

# ------------------------------------------------------------------ cena 5: volta ao quarto, o carrinho enche de novo (19,99 s)
CORTE = round(FIM - 1.5, 2)
c = cam()
t_enche, t_novo = tw(5, "enche"), tw(5, "novo")
topo = (Q_CARRO[0], Q_CARRO[1] - 130 * 1.25)
fundo = [O(c, "carrinho", "carrinho_super", Q_CARRO[0], Q_CARRO[1], 1.25, n=46, sombra=False,
           acoes=[dict(em=tw(5, "carrinho"), faz="muda", prop="n", para=48, dur=0.6, som="tique", volume=0.4),
                  dict(em=t_enche, faz="muda", prop="n", para=52, dur=0.8, som="tique", volume=0.4), dict(em=t_enche, faz="treme", dur=1.0, forca=0.006)]),
         O(c, "ic1", "item_caixa", topo[0] - 40, topo[1], 1.2, cor="#E9B872", sobre="piso", flutua="caindo no carrinho", acoes=[dict(em=t_enche, faz="entra", jeito="cai", som="queda")]),
         O(c, "ic2", "item_caixa", topo[0] + 30, topo[1] - 10, 1.2, cor="#5A7AD0", sobre="piso", flutua="caindo no carrinho", acoes=[dict(em=t_enche + 0.4, faz="entra", jeito="cai", som="queda")]),
         O(c, "ic3", "item_caixa", topo[0] - 6, topo[1] - 30, 1.2, cor="#C9695B", sobre="piso", flutua="caindo no carrinho", acoes=[dict(em=t_novo, faz="entra", jeito="cai", som="queda")])]
pers = [moca(c, Q_MOCA[0], Q_MOCA[1], 0.88, "envergonhado", acoes=[dict(em=t_enche, faz="expressao", para="surpreso"), dict(em=t_enche, faz="treme", dur=1.0, forca=0.01)], segura="celular", olhar="celular", tela="msgs", n=3),
        pipo(c, Q_CAMA[0], Q_CAMA[1], 0.42, sobre="cama", forma="pipoca", olhar="esq", acoes=[dict(em=t_novo, faz="pula", altura=0.02)])]
m.cena(round(lin(5) - 0.04, 2), c, "E o carrinho enche de novo (o mesmo quarto do quadro 0; o contador sobe 46, 48, 52; caixinhas caem no carrinho)", fundo=fundo, personagem=pers, lugar=QUARTO)

# ------------------------------------------------------------------ cena 6: corte seco para o quadro 0 igual (loop), pergunta no ultimo 1,5 s
c = cam()
f, p, tx = quadro0(c, "QUANTOS ITENS NO SEU?", loop=True)
m.cena(CORTE, c, "É por isso que (corte seco para o quadro 0 igual: a moça surpresa ao lado do carrinho cheio, contador 47; emenda na primeira fala)", fundo=f, personagem=p, textos=tx, lugar=QUARTO,
       acoes=[dict(em=CORTE, faz="soco", forca=0.05, som="impacto", volume=0.5)])

A = "assets/sfx/"
W = A + "air-whoosh/whoosh_1passada.ogg"
sfx = [[W, lin(1) - 0.18, 0.22], [W, lin(2) - 0.18, 0.22], [W, lin(3) - 0.18, 0.22], [W, lin(4) - 0.18, 0.22], [W, lin(5) - 0.18, 0.22], [W, CORTE - 0.12, 0.2]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="isometrico_lofi", cauda=0.08)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
