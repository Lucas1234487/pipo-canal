"""cenas.json do 2026-12-06_C ("o caderno da Marie Curie ainda e' radioativo"): estilo infografico_vintage, 3 lugares de cartaz (leitura, barracao, deposito), molde C com lugar-guarda-chuva.
Posicoes em px de MUNDO (1080x1920). ESCALA: 326 px = 1 m. ALTURAS (px) definidas aqui e usadas em TODAS as cenas (o motor desenha o humano com 672*escala px de altura)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "..", "kit2d"), "/home/claude/pipo-canal/kit2d"):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0

# ---- TABELA DE ALTURAS (px de mundo; 1 m = 326 px). Mesma pessoa = mesma escala em todas as cenas.
ESC_MOCA, ESC_MARIE, ESC_BIB = 0.80, 0.78, 0.82            # humano: altura = 672 * escala
ESC_PIPO = 0.20                                             # Pipo espiga: 0,34 * 1920 * escala = ~131 px
ALT = dict(moca=672 * ESC_MOCA, marie=672 * ESC_MARIE, bibliotecaria=672 * ESC_BIB, pipo=round(0.34 * 1920 * ESC_PIPO), mesa=245, bancada=290, balcao=300, carrinho=292,
           estante=875, caixa=76, caderno_espiral=112, caderno_aberto=26, frasco=40, lixeira=112, ampulheta=104, medidor=62, cartaz=350, calendario=250)
if __name__ == "__main__" and "--alturas" in sys.argv:
    print({k: round(v) for k, v in ALT.items()}); sys.exit()

MC.LUGARES["vintage_mundo"] = dict(
    cenario="quarto", luz="dia", paleta="mostarda", extras={}, chao_y=1236,
    descricao="mundo de cartaz vintage", superficies={"mesa": 1183, "bancada": 1128, "balcao": 1127, "carrinho": 1134})
m = Molde("vintage_mundo", TM)
import estilos.infografico_vintage
from estilos import infografico_lugares as LG
m.BASE.update({k: v[0] for k, v in LG.BASE_SOMBRA.items()})
L, tw, lin = m.lin, m.tw, m.lin


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def P(c, id, tipo, wx, wy, s=1.0, motivo="preso na parede", **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, parede=True, flutua=motivo, plano="fundo", **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def pessoa(c, id, wx, wy, esc, expr="neutro", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, esc * c.z, acoes=acoes or [], **kw)


def pipo(c, wx, wy, s=ESC_PIPO, sobre=None, acoes=None, forma=None, olhar="esq", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def cam(z=1.0, cx=0.5, cy=0.5):
    return m.cam(z, cx, cy)


def cam_em(z, wx, wy):
    return m.cam(z, round(wx / PX, 4), round(wy / PY, 4))


def moca(c, expr="surpreso", acoes=None, **kw):
    d = dict(idade="adulto", corpo="curvilineo", cabelo="longo", cabelo_cor="castanho_escuro", pele="media", roupa="#4F7FA3", calca="#2B3A67", sapato="#F2F2F2",
             expressao=expr, olhar="camera")
    d.update(kw)
    return pessoa(c, "moca", MOCA_X, 1332, ESC_MOCA, acoes=acoes, **d)


def marie(c, expr="neutro", acoes=None, x=360, **kw):
    d = dict(idade="adulto", corpo="curvilineo", cabelo="coque", cabelo_cor="castanho", pele="clara", vestido="#2E2B3B", manga="longa", sapato="#1F1B24", expressao=expr, olhar="dir")
    d.update(kw)
    return pessoa(c, "marie", x, 1332, ESC_MARIE, acoes=acoes, **d)


def biblio(c, expr="neutro", acoes=None, x=610, **kw):
    d = dict(idade="adulto", corpo="curvilineo", cabelo="curto", cabelo_cor="grisalho", pele="media", roupa="#5C6B7A", avental="#F7F7F2", calca="#2B2B38", sapato="#2B2B38",
             oculos=True, expressao=expr, olhar="esq")
    d.update(kw)
    return pessoa(c, "bibliotecaria", x, 1336, ESC_BIB, acoes=acoes, **d)


MOCA_X = 300
LEITURA = "leitura: sala de leitura da biblioteca nacional da França à noite, estantes altas, janela em arco com lua, mesa de madeira com abajur verde"
BARRACAO = "barracao: barracão-laboratório de Paris em 1900, paredes de tábua, janela, prateleira de frascos, bancada de madeira, medalhas FÍSICA 1903 e QUÍMICA 1911"
DEPOSITO = "deposito: depósito de arquivos da biblioteca, estantes de metal até o teto, balcão de consulta, carrinho de arquivo, formulário com carimbo ARQUIVADO"
MESA_X, MESA_Y = 575, 1412           # mesa de leitura: base no chao, tampo a 245 px
TOPO_MESA = 1183


def leitura_base(c, caixa_brilho=1.0, extras=(), pipo_el=None, loop=False, tremor=True):
    """Mesa de leitura (frente), com a caixa de arquivo aberta (caderno antigo brilhando), o medidor apitando e o abajur; lixeira no chao a esquerda."""
    fr = [O(c, "mesa", "vi_mesa", MESA_X, MESA_Y, w=640),
          O(c, "abajur", "vi_abajur", 880, TOPO_MESA, 1.0, sobre="mesa"),
          O(c, "caixa", "vi_caixa", 650, TOPO_MESA, 1.0, sobre="mesa", aberta=1, brilho=caixa_brilho, etiqueta="M. CURIE"),
          O(c, "medidor", "vi_medidor", 505, TOPO_MESA, 1.0, sobre="mesa"),
          O(c, "lixeira", "vi_lixeira", 120, 1405, 1.0)]
    return fr + list(extras) + ([pipo_el] if pipo_el else [])


def quadro0(c, titulo, loop=False, cal=False):
    """QUADRO 0: moça SURPRESA (mesma altura em todas as cenas) com o caderno da escola na mão sobre a lixeira; caixa aberta com caderno antigo brilhando; Pipo espiga NA MESA ao lado da caixa."""
    ac = [dict(em=0.0, faz="treme", dur=1.2 if loop else 1.6, forca=0.008)]
    mo = moca(c, "surpreso", acoes=ac, segura="celular", olhar="celular", tela="apagada")
    sx, sy = at(c, MOCA_X + 18, 1332 - 255)
    cad = m.obj(c, "caderno", "vi_caderno_espiral", sx, sy, 1.0 * c.z, plano="frente", parede=True, flutua="na mão da moça (ela segura o caderno da escola)", sombra=False,
                acoes=[dict(em=0.0, faz="treme", dur=1.2, forca=0.004)])
    pe = pipo(c, 790, TOPO_MESA, sobre="mesa", olhar="esq", acoes=[dict(em=0.0, faz="treme", dur=1.2, forca=0.012)], forma="pipoca" if loop else None)
    fr = leitura_base(c, 1.0, [cad], pe)
    tx = ([T(c, "t0", "VOCÊ ABRIRIA?", 0.5, 0.80, 0.0, tam=96, cor="#C8553D")] if loop else
          [T(c, "t0", titulo, 0.5, 0.215, 0.0, tam=80, cor="#FFD23F", sai=0.3)])
    return [], [mo], fr, tx


# ------------------------------------------------------------------ cena 0: quadro 0
T_DELA = tw(0, "dela")
c = cam_em(1.3, 560, 1150)
f, p, fr, tx = quadro0(c, "NO LIXO x RADIOATIVO")
m.cena(0, c, "Seu caderno da escola vai pro lixo (quadro 0: a moça surpresa com o caderno da escola sobre a lixeira; na mesa, a caixa com o caderno antigo brilhando e o medidor apitando)",
       fundo=f, personagem=p, frente=fr, textos=tx, lugar=LEITURA, titulo="NO LIXO x RADIOATIVO", numero="?", carimbo="ARQUIVO CURIE", acoes=[dict(em=0.0, faz="soco", forca=0.05)])

# ------------------------------------------------------------------ cena 0b: "O dela, não: ainda é radioativo" (aproxima a caixa que brilha)
c = cam_em(1.3, 570, 1130)
mo = moca(c, "surpreso", acoes=[dict(em=T_DELA, faz="expressao", para="nervoso")], segura="celular", olhar="celular", tela="apagada")
sx, sy = at(c, MOCA_X + 18, 1332 - 255)
cad = m.obj(c, "caderno", "vi_caderno_espiral", sx, sy, 1.0 * c.z, plano="frente", parede=True, flutua="na mão da moça (ela segura o caderno da escola)", sombra=False)
pe = pipo(c, 790, TOPO_MESA, sobre="mesa", olhar="esq", acoes=[dict(em=T_DELA, faz="pula", altura=0.02, som="pop")])
fr = leitura_base(c, 1.0, [cad], pe)
m.cena(round(T_DELA - 0.05, 2), c, "O dela, não: ainda é radioativo (aproxima da caixa: o caderno antigo brilha e o medidor aperta o ritmo)", personagem=[mo], frente=fr,
       lugar=LEITURA, titulo="O DELA, NAO", numero="100+", carimbo="RADIOATIVO",
       textos=[T(c, "tr", "AINDA RADIOATIVO", 0.5, 0.20, tw(0, "radioativo") - 0.05, tam=78, cor="#F1E6C8", som="pop2")])

# ------------------------------------------------------------------ cena 1a: barracao-laboratorio, Marie Curie + medalhas
T_NOBEL, T_CIEN, T_PO, T_BRILHA = tw(1, "Nobel"), tw(1, "ciências"), tw(1, "pó"), tw(1, "brilha")
BENCH = (545, 1402)
TOPO_B = 1128


def bancada_cena(c, brilho=0.0, b_em=None, frascos=True, extras=()):
    ac = lambda: [dict(em=b_em, faz="muda", prop="brilho", para=1.0, dur=0.5)] if b_em else []
    fr = [O(c, "bancada", "vi_bancada", BENCH[0], BENCH[1], w=760)]
    if frascos:
        fr += [O(c, "fr1", "vi_frasco", 330, TOPO_B, 1.0, sobre="bancada", brilho=brilho, acoes=ac()),
               O(c, "fr2", "vi_frasco", 372, TOPO_B, 1.0, sobre="bancada", brilho=brilho, acoes=ac()),
               O(c, "fr3", "vi_frasco", 700, TOPO_B, 1.0, sobre="bancada", brilho=brilho, acoes=ac()),
               O(c, "fr4", "vi_frasco", 745, TOPO_B, 1.0, sobre="bancada", brilho=brilho, acoes=ac())]
    return fr + list(extras)


def medalhas(c, brilha=False):
    return [P(c, "med1", "vi_medalha", 690, 900, 1.0, "medalha pendurada na parede", topo="FÍSICA", ano="1903", brilha=brilha,
              acoes=[dict(em=T_NOBEL, faz="entra", jeito="pop", som="pop")]),
            P(c, "med2", "vi_medalha", 870, 900, 1.0, "medalha pendurada na parede", topo="QUÍMICA", ano="1911", brilha=brilha,
              acoes=[dict(em=T_CIEN, faz="entra", jeito="pop", som="pop")])]


c = cam()
mar = marie(c, "neutro", acoes=[dict(em=T_NOBEL, faz="expressao", para="neutro")])
pe = pipo(c, 880, 1560, olhar="esq", acoes=[dict(em=lin(1), faz="entra", jeito="pop", som="pop", dur=0.4), dict(em=T_CIEN, faz="pula", altura=0.03, som=None)])
m.cena(round(lin(1) - 0.04, 2), c, "Marie Curie, Nobel em duas ciências (barracão-laboratório de 1900; Marie respeitosa atrás da bancada; medalhas FÍSICA 1903 e QUÍMICA 1911 na parede; Pipo no chão ao lado da bancada)",
       fundo=medalhas(c), personagem=[mar], frente=bancada_cena(c, 0.0, None) + [pe], lugar=BARRACAO, titulo="2 NOBEL = 2 CIÊNCIAS", numero="1903", carimbo="NOBEL 1903 E 1911")

# ------------------------------------------------------------------ cena 1b: "um pó que brilha no escuro": a luz da janela apaga e os frascos acendem
c = cam_em(1.3, 560, 1130)
mar = marie(c, "surpreso", acoes=[dict(em=T_BRILHA, faz="expressao", para="neutro")], olhar="esq")
pe = pipo(c, 880, 1560, olhar="esq", acoes=[dict(em=T_BRILHA, faz="pula", altura=0.04, som="pop")])
m.cena(round(T_PO - 0.1, 2), c, "um pó que brilha no escuro (a luz da janela se apaga e os frascos acendem como luzinhas; as medalhas cintilam)", fundo=medalhas(c, True), personagem=[mar],
       frente=bancada_cena(c, 0.0, T_BRILHA - 0.05) + [pe], lugar=BARRACAO, titulo="PÓ QUE BRILHA", numero="Ra", carimbo="RÁDIO", apaga=round(T_BRILHA - 0.05, 2))

# ------------------------------------------------------------------ cena 2: close da bancada, o brilho passa para o caderno
T_SEM, T_GRUD = tw(2, "pó"), tw(2, "grudou")
CAD_X = 545
c = cam_em(1.7, 545, 1100)
mar = marie(c, "neutro", acoes=[dict(em=T_SEM, faz="expressao", para="nervoso")], olhar="baixo", x=700)
cad = O(c, "caderno", "vi_caderno_aberto", CAD_X, TOPO_B, 1.0, sobre="bancada", brilho=0.0, pontos=0,
        acoes=[dict(em=T_GRUD - 0.3, faz="muda", prop="pontos", para=9, dur=0.1), dict(em=T_GRUD - 0.3, faz="muda", prop="brilho", para=1.0, dur=1.2)])
pe = pipo(c, 300, TOPO_B, 0.2, sobre="bancada", olhar="dir")
pe["acoes"] = [dict(em=T_GRUD, faz="treme", dur=0.8, forca=0.015), dict(em=T_GRUD, faz="pula", altura=0.015, som=None)]
fr = bancada_cena(c, 0.6, None, frascos=False) + [O(c, "fr1", "vi_frasco", 395, TOPO_B, 1.0, sobre="bancada", brilho=0.6), O(c, "fr2", "vi_frasco", 437, TOPO_B, 1.0, sobre="bancada", brilho=0.6), cad, pe]
m.cena(round(lin(2) - 0.04, 2), c, "O pó grudou no papel (close da bancada: pontinhos verde-azulados entram nas páginas do caderno; Pipo na bancada à esquerda dá um passo para trás)",
       fundo=[], personagem=[mar], frente=fr, lugar=BARRACAO, titulo="GRUDOU NO PAPEL", numero="Ra", carimbo="NO PAPEL", apaga=0.0)

# ------------------------------------------------------------------ cena 3: deposito, pedido especial
T_PED = tw(3, "guardados")
c = cam()
bib = biblio(c, "neutro", acoes=[dict(em=T_PED - 0.2, faz="expressao", para="neutro")])
mo = pessoa(c, "moca", -120, 1340, ESC_MOCA, roupa="#4F7FA3", calca="#2B3A67", sapato="#F2F2F2", idade="adulto", corpo="curvilineo", cabelo="longo", cabelo_cor="castanho_escuro", pele="media",
            expressao="neutro", olhar="dir", acoes=[dict(em=lin(3), faz="move", para=[round(240 / PX, 4), round((1340 - 338 * ESC_MOCA) / PY, 4)], dur=1.4, curva="suave")])
pe = pipo(c, 905, 1134, olhar="esq", sobre="carrinho", acoes=[dict(em=lin(3), faz="entra", jeito="pop", som="pop", dur=0.4), dict(em=T_PED, faz="pula", altura=0.03, som=None)])
fr = [O(c, "balcao", "vi_balcao", 480, 1412, w=700),
      O(c, "caixa", "vi_caixa", 330, 1127, 1.0, sobre="balcao", aberta=0, trinco=1, etiqueta="M. CURIE"),
      O(c, "form", "vi_formulario", 600, 1127, 1.0, sobre="balcao", p=0.0, acoes=[dict(em=T_PED, faz="muda", prop="p", para=1.0, dur=0.35, som="carimbo")]),
      O(c, "carrinho", "vi_carrinho", 905, 1426, 1.0), pe]
m.cena(round(lin(3) - 0.04, 2), c, "Hoje, os cadernos ficam guardados na biblioteca francesa (depósito de arquivos; bibliotecária de jaleco guarda a caixa; caixa cinza M. CURIE com trinco; a moça do quadro 0 entra e assina; Pipo no carrinho de arquivo)",
       fundo=[], personagem=[bib, mo], frente=fr, lugar=DEPOSITO, titulo="GUARDADO NA BnF", numero="BnF", carimbo="ARQUIVADO",
       acoes=[dict(em=T_PED, faz="flash", cor="#F1E6C8")])

# ------------------------------------------------------------------ cena 4: sala de leitura, 1.600 anos
T_MIL, T_SEIS, T_METADE = tw(4, "mil"), tw(4, "seiscentos"), tw(4, "metade")
CARTAZ = (875, 720)
ESTOURO = round(T_METADE, 2)
c = cam()
mo = moca(c, "neutro", olhar="camera", acoes=[dict(em=T_SEIS, faz="expressao", para="surpreso")])
cz = P(c, "cartaz", "vi_cartaz", CARTAZ[0], CARTAZ[1], 1.0, "cartaz preso na parede", p=0.0, n=0,
       acoes=[dict(em=lin(4), faz="muda", prop="n", para=1600, dur=T_METADE - lin(4) - 0.1, curva="suave"), dict(em=T_SEIS, faz="muda", prop="p", para=1.0, dur=T_METADE - T_SEIS)])
am = O(c, "ampulheta", "vi_ampulheta", 440, TOPO_MESA, 1.0, sobre="mesa", p=0.04, acoes=[dict(em=lin(4), faz="muda", prop="p", para=0.1, dur=3.0)])
pe = pipo(c, 740, TOPO_MESA, sobre="mesa", olhar="esq",
          acoes=[dict(em=T_MIL, faz="escala", para=round(ESC_PIPO * 1.45, 4), dur=T_SEIS - T_MIL + 0.4, curva="suave"), dict(em=T_MIL, faz="treme", dur=T_METADE - T_MIL, forca=0.02),
                 dict(em=T_METADE, faz="estoura", som="estouro")])
fr = [O(c, "mesa", "vi_mesa", MESA_X, MESA_Y, w=640), O(c, "abajur", "vi_abajur", 880, TOPO_MESA, 1.0, sobre="mesa"), am,
      O(c, "caixa", "vi_caixa", 600, TOPO_MESA, 1.0, sobre="mesa", aberta=1, brilho=1.0, etiqueta="M. CURIE"), O(c, "lixeira", "vi_lixeira", 120, 1405, 1.0), pe]
m.cena(round(lin(4) - 0.04, 2), c, "O rádio leva mil e seiscentos anos pra perder metade (a mesma sala; cartaz 1.600 ANOS = METADE com contador e barra; ampulheta quase parada; Pipo na mesa ao lado da ampulheta INFLA e ESTOURA em 'metade')",
       fundo=[cz], personagem=[mo], frente=fr, lugar=LEITURA, titulo="1.600 ANOS = METADE", numero="1.600", carimbo="RÁDIO-226",
       acoes=[dict(em=ESTOURO, faz="flash", cor="#FFD58A")])

# ------------------------------------------------------------------ cena 5: o calendario gira para 3026
T_ANOS = tw(5, "anos")
c = cam_em(1.3, 560, 1150)
mo = moca(c, "neutro", olhar="camera", acoes=[dict(em=lin(5), faz="expressao", para="surpreso")])
cal = P(c, "cal", "vi_calendario", 875, 640, 1.0, "calendário preso na parede", ano=2026, acoes=[dict(em=lin(5) + 0.4, faz="muda", prop="ano", para=3026, dur=1.4, curva="suave", som="tique")])
pe = pipo(c, 790, TOPO_MESA, sobre="mesa", forma="pipoca", olhar="esq", acoes=[dict(em=T_ANOS, faz="pula", altura=0.03, som=None)])
fr = leitura_base(c, 1.0, [], pe)
m.cena(round(lin(5) - 0.04, 2), c, "Daqui a mil anos, ainda vai valer (a mesma sala do quadro 0; o calendário gira de 2026 para 3026; o caderno continua brilhando e o medidor apitando)",
       fundo=[cal], personagem=[mo], frente=fr, lugar=LEITURA, titulo="2026 -> 3026", numero="3026", carimbo="AINDA VALE")

# ------------------------------------------------------------------ cena 6: corte seco para o quadro 0 igual (loop)
CORTE = round(FIM - 1.5, 2)
c = cam_em(1.3, 560, 1150)
f, p, fr, tx = quadro0(c, "NO LIXO x RADIOATIVO", loop=True)
m.cena(CORTE, c, "Seu caderno da escola vai pro lixo (corte seco para o quadro 0 igual; emenda na primeira fala; VOCÊ ABRIRIA? no último 1,5 s)", fundo=f, personagem=p, frente=fr, textos=tx,
       lugar=LEITURA, titulo="NO LIXO x RADIOATIVO", numero="?", carimbo="ARQUIVO CURIE", acoes=[dict(em=CORTE, faz="soco", forca=0.05, som="impacto", volume=0.5)])

sfx = [["pagina", lin(1) - 0.18, 0.4], ["pagina", lin(2) - 0.18, 0.35], ["pagina", lin(3) - 0.18, 0.4], ["pagina", lin(4) - 0.18, 0.35], ["pagina", lin(5) - 0.18, 0.35],
       ["click", T_NOBEL, 0.4], ["click", T_CIEN, 0.4], ["ding", T_BRILHA, 0.4], ["carimbo", T_PED + 0.1, 0.7]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="infografico_vintage", cauda=0.08)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
