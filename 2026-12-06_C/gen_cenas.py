"""cenas.json do 2026-12-06_C ("o raptor do filme era do tamanho de um peru"): estilo maquete, UMA cozinha de dezembro do começo ao fim (molde C, lugar cozinha_maquete).
Bicho PRÓPRIO (kit2d/raptor_peru.py); objetos em kit2d/cozinha_raptor.py. Posições em px de MUNDO (y = apoio)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "..", "kit2d"), "/home/claude/pipo-canal/kit2d"):
    sys.path.append(_p)
from moldes.C import Molde

WORK = HERE
TM = json.load(open(f"{WORK}/timing.json"))
m = Molde("cozinha_maquete", TM)
PX, PY = 1080.0, 1920.0
FIM = TM["total"]
CORTE_LOOP = 15.35
BAL_Y = 1474       # tampo da balança
CHAO = 1500


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def P(c, id, tipo, wx, wy, s=1.0, motivo="preso/segurado", **kw):
    return O(c, id, tipo, wx, wy, s, parede=True, flutua=motivo, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def rapaz(c, expr, acoes=None, wx=300, **kw):
    d = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho_escuro", pele="media", roupa="#C0453A", calca="#2B3A67",
             expressao=expr, olhar="camera")
    d.update(kw)
    sx, sy = at(c, wx, CHAO)
    return m.humano(c, "rapaz", sx, sy, 1.1 * c.z, acoes=acoes or [], **d)


def pipo(c, wx, wy, s=0.42, sobre=None, acoes=None, forma=None, olhar="esq", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def bicho(c, wx, wy, s, sobre=None, **kw):
    """Raptor-peru com os PÉS em (wx, wy). Sombra de contato automática."""
    return O(c, kw.pop("id", "bicho"), "bicho", wx, wy, s, plano="fundo", sobre=sobre, especie="raptor_peru", vista="perfil", **kw)


def sombra(c, wx, s, acoes=None, alpha=0.55):
    """Sombra gigante na parede: silhueta do bicho (feet y 1050 na parede), flutua por motivo."""
    cy = 1050 - 205 * s
    return P(c, "sombra", "bicho", wx, cy, s, "sombra projetada na parede", especie="raptor_peru", vista="perfil", silhueta=True, abre=1.0, alpha=alpha,
             acoes=acoes or [], sombra=False, plano="fundo")


def quadro0(c, texto=None, em_texto=0.0, loop=False):
    """QUADRO 0: rapaz assustado na porta da cozinha com o balde de pipoca; sombra de garra na parede; Pipo no balcão tremendo."""
    pulsa = [dict(em=0.0, faz="escala", para=round(1.8 / c.z * 1.0, 4), dur=1.0, curva="suave"), dict(em=1.0, faz="escala", para=round(2.0 / c.z, 4), dur=1.0, curva="suave")]
    fundo = [sombra(c, 640, 1.8, acoes=[] if loop else [dict(em=0.0, faz="treme", dur=2.8, forca=0.01)])]
    pers = [rapaz(c, "surpreso", acoes=[dict(em=0.0, faz="treme", dur=2.6 if not loop else 1.5, forca=0.012)], wx=300),
            pipo(c, 560, 788, 0.40, sobre="bancada", acoes=[dict(em=0.0, faz="treme", dur=2.8, forca=0.02)], olhar="dir", boca="o")]
    frente = [P(c, "balde", "balde_pipoca", 300, 1150, 0.8, "abraçado pelo rapaz", camada="topo")]
    textos = [T(c, "t0", texto, 0.5, 0.115, em_texto, tam=84, cor="#FFD23F", sai=0.3 if not loop else None)] if texto else []
    return fundo, pers, frente, textos


cam = lambda z=1.0, cx=0.5, cy=0.6: m.cam(z, cx, cy)
L = m.lin
LUG = lambda s: f"a mesma cozinha, {s}"

# ---------------------------------------------------------------- cena 0: quadro 0
c = cam()
f, p, fr, tx = quadro0(c, "NÃO ERA GIGANTE")
m.cena(0, c, "O raptor que te assustou no cinema (balde de pipoca, sombra de garra na parede)", fundo=f, personagem=p, frente=fr, textos=tx,
       lugar="cozinha de casa à noite em dezembro, porta da sala ao fundo com a luz azul da TV",
       acoes=[dict(em=0.0, faz="soco", forca=0.05)])

# ---------------------------------------------------------------- cena 1: do tamanho de um peru, quinze quilos
c = cam(1.2, 0.47, 0.66)
f = [sombra(c, 640, 1.8, alpha=0.55, acoes=[dict(em=L(1), faz="escala", para=round(0.5 / c.z, 4), dur=0.9, curva="suave"),
                                              dict(em=L(1) + 0.4, faz="muda", prop="alpha", para=0.0, dur=0.45)]),
     O(c, "bal", "balanca_chao", 330, CHAO, 1.0, kg=0, acoes=[dict(em="quinze", faz="muda", prop="kg", para=15, dur=0.45, som="tique")]),
     bicho(c, 330, BAL_Y, 0.85, sobre="balanca", acoes=[dict(em="tamanho", faz="entra", jeito="cai", som="queda")]),
     O(c, "peru", "peru_ceia", 810, CHAO, 0.9, acoes=[dict(em="peru", faz="squash", forca=0.1, som="pop")]),
     O(c, "fita", "fita_metrica", 560, CHAO, 1.0, u=0.0, altura=330, acoes=[dict(em="peru", faz="muda", prop="u", para=1.0, dur=0.9, som="whoosh", volume=0.4)])]
p = [pipo(c, 660, CHAO, 0.42, acoes=[dict(em="tamanho", faz="pula", altura=0.03)], olhar="esq", boca="sorriso")]
m.cena(L(1), c, "do tamanho de um peru, uns quinze quilos (bicho na balança de chão, peru da ceia ao lado, fita métrica)", fundo=f, personagem=p,
       lugar=LUG("chão perto da geladeira, balança de chão, peru da ceia na assadeira sobre o banquinho e fita métrica"))

# ---------------------------------------------------------------- cena 2a: o do filme foi feito com base num primo americano
c = cam(1.4, 0.72, 0.70)
f = [bicho(c, 640, CHAO, 0.8, expressao="julgando", olhar="dir", pose="ofendido"),
     P(c, "desenho", "desenho_crianca", 905, 880, 0.9, "desenho preso com ímã na porta da geladeira", u=0.0, camada="meio", plano="fundo",
       acoes=[dict(em="parque", faz="entra", jeito="pop", som="carimbo")])]
p = [pipo(c, 905, CHAO, 0.42, acoes=[dict(em="dinossauros", faz="pula", altura=0.03)], olhar="dir", pose="apontando", aponta_para=[90, -330])]
m.cena(L(2), c, "o do Parque dos Dinossauros foi feito com base num primo americano (desenho na geladeira, bicho ofendido)", fundo=f, personagem=p,
       lugar=LUG("porta da geladeira com o desenho de criança preso por ímã"))
# ---------------------------------------------------------------- cena 2b: primo bem maior
c = cam(1.5, 0.72, 0.70)
f = [bicho(c, 640, CHAO, 0.8, expressao="julgando", olhar="dir", pose="ofendido"),
     P(c, "desenho", "desenho_crianca", 905, 880, 0.9, "desenho preso com ímã na porta da geladeira", u=0.0, camada="meio", plano="fundo",
       acoes=[dict(em="primo", faz="muda", prop="u", para=1.0, dur=1.0, som="boing", volume=0.5), dict(em="primo", faz="treme", dur=0.4, forca=0.01)])]
p = [pipo(c, 905, CHAO, 0.42, olhar="dir", pose="apontando", aponta_para=[90, -330])]
m.cena("primo", c, "um primo americano bem maior (o primo cresce no papel)", fundo=f, personagem=p, lugar=LUG("porta da geladeira, o primo grande cresce no desenho"))

# ---------------------------------------------------------------- cena 3a: tinha penas
c = cam(1.25, 0.45, 0.70)
f = [bicho(c, 430, CHAO, 0.95, expressao="neutro", pena=0.0, acoes=[dict(em="penas", faz="muda", prop="pena", para=1.0, dur=0.6, som="pop2")])]
e0 = round(0.42, 3)
p = [pipo(c, 780, CHAO, 0.34, olhar="esq", acoes=[dict(em="penas", faz="escala", para=round(0.34 * 1.4 / c.z, 4), dur=1.2, curva="suave"),
                                                     dict(em="penas", faz="treme", dur=0.7, forca=0.02)])]
m.cena(L(3), c, "e o de verdade tinha penas (pena sai do braço do bicho; a Pipo infla)", fundo=f, personagem=p,
       lugar=LUG("chão perto da balança, o bicho de braço à mostra"))
# ---------------------------------------------------------------- cena 3b: as marcas no osso do braço; a Pipo estoura
c = cam(1.6, 0.55, 0.80)
f = [bicho(c, 430, CHAO, 0.95, braco=0.0, pena=1.0, raiox=0.0, expressao="neutro",
           acoes=[dict(em="marcas", faz="muda", prop="raiox", para=1.0, dur=0.5, som="pop")]),
     P(c, "lupa", "lupa_m", 690, 1290, 0.9, "lupa segurada pela Pipo", acoes=[dict(em="osso", faz="entra", jeito="pop", som="tique")], camada="topo")]
p = [pipo(c, 800, CHAO, 0.34 * 1.4, olhar="esq", acoes=[dict(em=L(3), faz="treme", dur=2.4, forca=0.025), dict(em="braco", faz="estoura", som="estouro")])]
tp = [P(c, "chuva", "pipoca_chuva", 560, 1340, 1.0, "pipoca caindo", u=0.0, camada="topo", acoes=[dict(em="braco", faz="muda", prop="u", para=1.0, dur=0.55)])]
m.cena("marcas", c, "as marcas delas estão no osso do braço (raio-x com 6 bolinhas, lupa, a Pipo estoura e vira pipoca-pena)", fundo=f, personagem=p, frente=tp,
       lugar=LUG("chão perto da balança, a lupa sobre o osso do braço do bicho"))

# ---------------------------------------------------------------- cena 4: era um peru de garra
c = cam(1.1, 0.54, 0.68)
f = [bicho(c, 440, CHAO, 0.85, pose="ciscando", expressao="feliz"),
     O(c, "peru", "peru_ceia", 920, CHAO, 0.85),
     O(c, "pc", "pipoca_chao", 610, CHAO, 1.0)]
p = [rapaz(c, "gargalhada", wx=130, acoes=[dict(em="peru", faz="pula", altura=0.015)]),
     pipo(c, 780, CHAO, 0.4, forma="pipoca", olhar="esq", acoes=[dict(em="garra", faz="pula", altura=0.03, som="pop")])]
m.cena(L(4), c, "era um peru de garra (bicho e peru da ceia lado a lado, o bicho cisca a pipoca, o rapaz ri)", fundo=f, personagem=p,
       lugar=LUG("o bicho e o peru da ceia lado a lado no chão perto do banquinho, o rapaz aliviado"))

# ---------------------------------------------------------------- cena 5: corte seco para o quadro 0 igual (loop)
c = cam()
f, p, fr, tx = quadro0(c, "VOCÊ ENCARAVA UM?", 0.0, loop=True)
m.cena(CORTE_LOOP, c, "e é por isso que: corte seco para o quadro 0 (rapaz assustado, sombra na parede), emenda na primeira fala", fundo=f, personagem=p, frente=fr, textos=tx,
       lugar="cozinha de casa à noite em dezembro, porta da sala ao fundo com a luz azul da TV",
       acoes=[dict(em=CORTE_LOOP, faz="soco", forca=0.05, som="impacto", volume=0.6)])

cfg = m.monta(musica=None, silencios=[], whoosh_nos_cortes=False, estilo="maquete", cauda=0.08)
m.valida()
m.salva(cfg, WORK)
print("cenas.json ok:", len(m.cenas), "cenas")
