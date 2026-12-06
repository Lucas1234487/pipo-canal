"""cenas.json do 2026-12-06_H ("Esse Papai Noel saiu do lugar"): estilo neon_cinema, UMA sala de Natal do comeco ao fim (so a luz do pisca-pisca), molde C com lugar-guarda-chuva.
Fundo e objetos: kit2d/estilos/neon_lugares.py. Posicoes em px de MUNDO (1080x1920). ESCALA: 326 px = 1 m. Mesma pessoa = mesma altura em TODAS as cenas.
Uso: python3 gen_cenas.py [--alturas]  (grava cenas.json ao lado)"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _p in (os.path.join(HERE, "..", "..", "kit2d"), "/home/claude/pipo-canal/kit2d"):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0

# ---- TABELA DE ALTURAS (px de mundo; 1 m = 326 px). Humano: altura = 672 * escala. Objetos: altura desenhada no kit2d/estilos/neon_lugares.py (escala 1,0 no cenas.json).
ESC_BIA = 0.78                                           # Bia 1,65 m = 538 px (sentada ~485 px)
ESC_PIPO = 0.20                                          # Pipo espiga: 0,34 * 1920 * 0,20 = ~131 px (~1/4 da Bia)
ESC_GATO = 0.22                                          # gato (bicho gato, ~420 px de altura total a 1,0): ~92 px = 0,28 m
ALT = dict(bia=672 * ESC_BIA, papai_noel=622, arvore=652, sofa_encosto=293, sofa_assento=150, rack=190, abajur=489, gato=round(420 * ESC_GATO), pipo=round(0.34 * 1920 * ESC_PIPO),
           relogio_diametro=168, caminha=40, pote=20, gorro=56, bota=150, janela=470)
if __name__ == "__main__" and "--alturas" in sys.argv:
    print({k: round(v) for k, v in ALT.items()}); sys.exit()

import estilos.neon_cinema
from estilos import neon_lugares as NL

MC.LUGARES["sala_neon"] = dict(
    cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1340,
    descricao="sala de Natal a noite", superficies={"piso": 0, "sofa": 0})
m = Molde("sala_neon", TM)
m.BASE.update({k: v[0] for k, v in NL.BASE_SOMBRA.items()})
L, tw, lin = m.lin, m.tw, m.lin

# ---- posicoes fixas da sala (mundo)
SOFA_X, SOFA_Y = 200, 1345
ARV_X, ARV_Y = NL.ARV_X, NL.ARV_Y
RACK_X = 640
CAMINHA = (95, 1500)
POTES = (690, 1515)
GATO = (365, 1388)
PIPO_X, PIPO_Y = 190, 1512
CHAO_B = 1440                                            # pes de Bia e do Papai Noel (mesmo plano do tapete)
NOEL_X = [740, 640, 555, 480]                            # 4 passos, 100 px cada (~0,3 m desenhado), nunca visto andando
BIA_SENTADA = 130
GORRO_X = 660
PEG_X = 745


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, plano="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("camada", "meio")                      # tudo da sala e' "meio": a luz do pisca-pisca e o apagao entram por cima (pos_camada)
    kw.setdefault("sobre", "piso")
    return m.obj(c, id, tipo, sx, sy, s * c.z, plano=plano, **kw)


def P(c, id, tipo, wx, wy, s=1.0, motivo="preso na parede", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("camada", "meio")
    return m.obj(c, id, tipo, sx, sy, s * c.z, parede=True, flutua=motivo, plano="fundo", **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def cam_em(z, wx, wy):
    return m.cam(z, round(wx / PX, 4), round(wy / PY, 4))


def bia(c, wx=BIA_SENTADA, wy=CHAO_B, expr="neutro", acoes=None, pose="sentado", **kw):
    d = dict(idade="adulto", corpo="curvilineo", cabelo="longo", cabelo_cor="castanho_escuro", pele="media", roupa="#E0457B", calca="#2B3A67", sapato="#F2F2F2",
             expressao=expr, olhar="dir", pose=pose, assento=False)
    d.update(kw)
    sx, sy = at(c, wx, wy)
    return m.humano(c, "bia", sx, sy, ESC_BIA * c.z, acoes=acoes or [], sobre="piso", sombra_larg=1.3, **d)


def pipo(c, wx=PIPO_X, wy=PIPO_Y, s=ESC_PIPO, acoes=None, forma=None, olhar="dir", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", acessorio="oculos_3d", **kw)


def gato(c, expr="neutro", pose="parado", olhar="dir", wx=GATO[0], wy=GATO[1], acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("camada", "meio")
    return m.obj(c, "gato", "bicho", sx, sy, ESC_GATO * c.z, plano="fundo", sobre="piso", especie="gato", vista="frente", cor="#9AA3B8", cor2="#F2F2F8",
                 expressao=expr, pose=pose, olhar=olhar, acoes=acoes or [], **kw)


def sala(c, noel_i=None, min_=41, esc=None, noel=True, extras_f=(), chaves=True, arvore_off=False, noel_acoes=None, gato_el=None, abajur_el=None):
    """Fundo da sala: sofa, rack, relogio, arvore, Papai Noel (passo i), caminha e potes. Tudo no piso do mesmo tapete."""
    fr = [P(c, "relogio", "nl_relogio", 620, 700, 1.0, "relogio preso na parede", min=min_),
          O(c, "sofa", "nl_sofa", SOFA_X, SOFA_Y, 1.0),
          O(c, "rack", "nl_rack", RACK_X, 1345, 1.0, chaves=1 if chaves else 0),
          O(c, "arvore", "nl_arvore", ARV_X, ARV_Y, 1.0, escuro=esc or [], desligado=arvore_off)]
    fr += [O(c, "caminha", "nl_caminha", CAMINHA[0], CAMINHA[1], 1.0)]
    if noel and noel_i is not None:
        fr += [O(c, "noel", "nl_noel", NOEL_X[noel_i], CHAO_B, 1.06, acoes=noel_acoes or [], sombra_larg=1.2)]
    return fr + list(extras_f)


def titulo_cena(n, min_):
    return dict(titulo=f"CENA {n}", subtitulo=f"23:{min_:02d}")


def monta_cena(em, c, liga, fundo, personagem, n, min_, textos=(), escuro=None, tudo_escuro=False, modo=None, **kw):
    ex = dict(titulo_cena(n, min_))
    if escuro:
        ex["escuro"] = escuro
    if tudo_escuro:
        ex["tudo_escuro"] = True
    if modo:
        ex["modo"] = modo
    ex.update(kw)
    return m.cena(em, c, liga, fundo=fundo, personagem=personagem, frente=[], textos=list(textos), lugar="sala: sala de Natal a noite, so a luz do pisca-pisca da arvore", **ex)


# ------------------------------------------------------------------ cena 1 (QUADRO 0): Bia assustada, Papai Noel de 1,80 m no tapete, marca dos pes onde ele estava
T_SAIU = tw(0, "saiu")
c = cam_em(1.35, 440, 1075)
b = bia(c, 190, CHAO_B, "surpreso", pose="em_pe", olhar="dir", segura="celular", tela="apagada", acoes=[dict(em=0.0, faz="treme", dur=1.0, forca=0.006)])
pe = pipo(c, PIPO_X + 70, PIPO_Y, acoes=[dict(em=0.0, faz="treme", dur=1.0, forca=0.01)])
fr = sala(c, 3, 50) + [O(c, "pegadas", "nl_pegadas", PEG_X, 1455, 1.0, parede=False, sobre="piso", flutua="marca desenhada no tapete (pelo amassado)", sombra=False), gato(c, "assustado", "agachado")]
monta_cena(0, c, "Seu Papai Noel de enfeite não sai do lugar. Esse saiu. (quadro 0: Bia assustada olha o Papai Noel de 1,80 m; marca dos pés onde ele estava; Pipo no tapete ao lado da caminha)",
           fr, [b, pe], 1, 50,
           textos=[T(c, "t0", "ESSE SAIU DO LUGAR", 0.58, 0.285, 0.0, tam=62, cor="#FF2BD6", sai=0.35)],
           acoes=[dict(em=0.0, faz="soco", forca=0.05)])

# ------------------------------------------------------------------ cena 2: Bia agachada poe racao; chaves no rack; gato olhando para o canto
c = cam_em(1.35, 380, 1110)
b = bia(c, 590, CHAO_B + 20, "neutro", pose="em_pe", olhar="baixo")
pe = pipo(c, PIPO_X, PIPO_Y)
fr = sala(c, 0, 41, noel=False) + [O(c, "potes", "nl_potes", POTES[0], POTES[1], 1.0, sombra_larg=1.2), gato(c, "assustado", "agachado")]
monta_cena(round(lin(1) - 0.04, 2), c, "A Bia cuidava do gato da vizinha, que viajou no Natal (Bia de pé põe ração nos potes; chaves da vizinha com chaveiro de avião no rack; o gato não vem comer, olha para o canto)",
           fr, [b, pe], 2, 41)

# ------------------------------------------------------------------ cena 3: plano aberto, Papai Noel inteiro ao lado da arvore (1,80 m, mais alto que a Bia)
c = cam_em(1.1, 540, 950)
b = bia(c, BIA_SENTADA, CHAO_B, "nervoso", olhar="dir", acoes=[dict(em=round(tw(2, "Papai") - 0.1, 2), faz="expressao", para="surpreso")])
pe = pipo(c, PIPO_X, PIPO_Y)
noel_a = [dict(em=round(lin(2) - 0.04, 2), faz="entra", jeito="pop", som="pop", dur=0.4)]
fr = sala(c, 0, 41, noel_acoes=noel_a) + [O(c, "potes", "nl_potes", POTES[0], POTES[1], 1.0, sombra_larg=1.2), gato(c, "assustado", "agachado")]
monta_cena(round(lin(2) - 0.04, 2), c, "Na sala, do lado da árvore, tinha um Papai Noel do tamanho de gente (plano aberto: árvore de 2,0 m, Papai Noel de 1,80 m no tapete, Bia sentada no sofá)",
           fr, [b, pe], 3, 41)

# ------------------------------------------------------------------ cena 4: nivel do chao, gato chiando para as botas
c = cam_em(1.75, 600, 1150)
b = bia(c, BIA_SENTADA, CHAO_B, "nervoso", olhar="dir")
pe = pipo(c, 450, 1535, olhar="dir", acoes=[dict(em=tw(3, "chiando"), faz="treme", dur=0.8, forca=0.012)])
fr = sala(c, 0, 42) + [gato(c, "assustado", "agachado", acoes=[dict(em=tw(3, "chiando"), faz="treme", dur=0.9, forca=0.012)])]
monta_cena(round(lin(3) - 0.04, 2), c, "O gato passou a noite embaixo do sofá, chiando pra ele (nível do chão: o gato arrepiado olha as botas ao fundo; a Pipo no chão ao lado)",
           fr, [b, pe], 4, 42, textos=[T(c, "fff", "FFF", 0.30, 0.46, tw(3, "chiando"), tam=64, cor="#00E5FF", sai=tw(3, "chiando") + 1.1)])

# ------------------------------------------------------------------ cena 5, 6, 7: tres piscadas, a cada uma ele esta um passo mais perto (nunca visto andando)
Tp = [round(lin(4) - 0.04, 2), 16.5, 17.6]
Tfim = [16.5, 17.6, round(lin(5) - 0.04, 2)]
for k in range(3):
    c = cam_em(1.1, 540, 950)
    esc = []
    if k > 0:
        esc.append([Tp[k], round(Tp[k] + 0.30, 2)])           # inicio: ainda escuro (ele ja esta no novo lugar)
    esc.append([round(Tfim[k] - 0.34, 2) if k < 2 else round(Tfim[k] - 0.34, 2), round(Tfim[k], 2)])
    b = bia(c, BIA_SENTADA, CHAO_B, "nervoso", olhar="dir")
    pe = pipo(c, PIPO_X, PIPO_Y)
    fr = sala(c, k, 43 + k, esc=esc) + [O(c, "potes", "nl_potes", POTES[0], POTES[1], 1.0, sombra_larg=1.2), gato(c, "assustado", "agachado")]
    monta_cena(Tp[k], c, f"O pisca-pisca apagava, acendia, e o Papai Noel estava um passo mais perto (piscada {k + 1}: ele está {NOEL_X[k]} px, um passo mais perto do sofá; nunca visto andando)",
               fr, [b, pe], 5 + k, 43 + k, escuro=esc)

# ------------------------------------------------------------------ cena 8: Bia ri de nervoso e digita
c = cam_em(1.6, 330, 1104)
esc = [[round(lin(5) - 0.04, 2), round(lin(5) + 0.30, 2)]]
b = bia(c, BIA_SENTADA, CHAO_B, "gargalhada", olhar="celular", segura="celular", tela="msgs", acoes=[dict(em=tw(5, "nervoso"), faz="expressao", para="nervoso")])
pe = pipo(c, PIPO_X, PIPO_Y)
fr = sala(c, 3, 47, esc=esc) + [O(c, "potes", "nl_potes", POTES[0], POTES[1], 1.0, sombra_larg=1.2), gato(c, "assustado", "agachado")]
monta_cena(round(lin(5) - 0.04, 2), c, "Ela riu de nervoso e mandou mensagem pra vizinha (Bia sentada no sofá, a luz da tela no rosto; Papai Noel atrás, mais perto)",
           fr, [b, pe], 8, 47, escuro=esc)

# ------------------------------------------------------------------ cena 9: a mensagem
c = cam_em(1.5, 330, 1085)
b = bia(c, BIA_SENTADA, CHAO_B, "nervoso", olhar="celular", segura="celular", tela="msgs")
pe = pipo(c, PIPO_X, PIPO_Y)
zp = P(c, "zap", "nl_zap", 250, 925, 0.78, "tela do celular em destaque (cartão de conversa)", msg="Posso cobrir o Papai Noel? Ele fica me encarando.", p=0.0,
       acoes=[dict(em=tw(6, "Posso"), faz="muda", prop="p", para=1.0, dur=0.4)])
fr = sala(c, 3, 49) + [gato(c, "assustado", "agachado"), zp]
monta_cena(round(lin(6) - 0.04, 2), c, "Posso cobrir o Papai Noel? Ele fica me encarando. (a mensagem no celular dela; Papai Noel ao fundo, mais perto)", fr, [b, pe], 9, 49)

# ------------------------------------------------------------------ cena 10: a resposta demora (relogio 23:52 -> 23:53)
c = cam_em(1.6, 400, 1040)
t_min = round(lin(7) + 0.7, 2)
b = bia(c, BIA_SENTADA + 40, CHAO_B, "nervoso", olhar="dir", segura="celular", tela="msgs", acoes=[dict(em=t_min, faz="expressao", para="surpreso")])
pe = pipo(c, PIPO_X, PIPO_Y)
fr = [P(c, "relogio", "nl_relogio", 620, 700, 1.0, "relogio preso na parede", min=52.0, acoes=[dict(em=t_min, faz="muda", prop="min", para=53.0, dur=0.5, curva="suave")]),
      O(c, "sofa", "nl_sofa", SOFA_X, SOFA_Y, 1.0), O(c, "rack", "nl_rack", RACK_X, 1345, 1.0, chaves=1),
      O(c, "arvore", "nl_arvore", ARV_X, ARV_Y, 1.0), O(c, "caminha", "nl_caminha", CAMINHA[0], CAMINHA[1], 1.0), gato(c, "assustado", "agachado"),
      O(c, "noel", "nl_noel", NOEL_X[3], CHAO_B, 1.06, sombra_larg=1.2)]
monta_cena(round(lin(7) - 0.04, 2), c, "A resposta demorou um minuto inteiro. (close da Bia com o relógio de parede ao fundo: 23:52 passa para 23:53)", fr, [b, pe], 10, 52)

# ------------------------------------------------------------------ cena 11: a resposta (Pipo infla e estoura em "nao tem")
c = cam_em(1.5, 330, 1085)
T_NAO, T_QUE = tw(8, "não"), tw(8, "Que")
b = bia(c, BIA_SENTADA, CHAO_B, "surpreso", olhar="celular", segura="celular", tela="msgs")
pe = pipo(c, PIPO_X + 20, PIPO_Y, acoes=[dict(em=T_QUE, faz="escala", para=round(ESC_PIPO * 1.45, 4), dur=T_NAO - T_QUE, curva="suave"),
                                       dict(em=T_QUE, faz="treme", dur=T_NAO - T_QUE, forca=0.02), dict(em=T_NAO, faz="estoura", som="estouro")])
zp = P(c, "zap", "nl_zap", 250, 925, 0.78, "tela do celular em destaque (cartão de conversa)", msg="Posso cobrir o Papai Noel? Ele fica me encarando.", resp="Que Papai Noel? A gente não tem Papai Noel.", p=1.0)
fr = sala(c, 3, 53) + [gato(c, "assustado", "agachado"), zp]
monta_cena(round(lin(8) - 0.04, 2), c, "Que Papai Noel? A gente não tem Papai Noel. (a resposta no celular; a Pipo no chão infla e estoura em 'não tem'; flash neon magenta)", fr, [b, pe], 11, 53,
           acoes=[dict(em=round(T_NAO, 2), faz="flash", cor="#FF2BD6")])

# ------------------------------------------------------------------ cena 12: o canto vazio, so o gorro e a marca dos pes
c = cam_em(1.15, 540, 973)
b = bia(c, 260, CHAO_B, "surpreso", pose="em_pe", olhar="dir")
pe = pipo(c, PIPO_X, PIPO_Y, forma="pipoca")
fr = sala(c, None, 55, noel=False) + [O(c, "gorro", "nl_gorro", GORRO_X, 1452, 1.0), O(c, "pegadas", "nl_pegadas", PEG_X, 1455, 1.0, flutua="marca desenhada no tapete (pelo amassado)", sombra=False), gato(c, "assustado", "agachado")]
monta_cena(round(lin(9) - 0.04, 2), c, "Ela olhou pro canto. Só tinha o gorro, caído no tapete. (o canto vazio: só o gorro e a marca dos pés; Bia de pé, imóvel; pipoca da Pipo no chão)", fr, [b, pe], 12, 55)

# ------------------------------------------------------------------ cena 13: o pisca-pisca apaga de novo (tudo escuro, so o contorno neon)
c = cam_em(1.15, 540, 973)
b = bia(c, 260, CHAO_B, "surpreso", pose="em_pe", olhar="dir")
pe = pipo(c, PIPO_X, PIPO_Y, forma="pipoca")
fr = sala(c, None, 58, noel=False, esc=[[0, 99]]) + [O(c, "gorro", "nl_gorro", GORRO_X, 1452, 1.0), gato(c, "assustado", "agachado")]
monta_cena(round(lin(10) - 0.04, 2), c, "O pisca-pisca apagou de novo. (tudo escuro, só o brilho fraco do contorno; relógio 23:58; silêncio)", fr, [b, pe], 13, 58, tudo_escuro=True)

# ------------------------------------------------------------------ cena 14: a virada; Bia com medo (opaca, mesmo tamanho), gato nitido logo atras dela, bota pequena com sombra
c = cam_em(1.45, 470, 1010)
b = bia(c, 470, CHAO_B, "surpreso", pose="em_pe", olhar="dir", camada="topo")
pe = pipo(c, 270, 1530, forma="pipoca", olhar="dir")
bt = O(c, "bota", "nl_bota", 640, 1450, 0.5, camada="topo")
ga = gato(c, "assustado", "agachado", olhar="dir", wx=540, wy=1405, camada="topo", acoes=[dict(em=tw(11, "trás"), faz="treme", dur=1.4, forca=0.014)])
fr = [x for x in sala(c, None, 58, noel=False, esc=[[0, 99]]) if x["id"] not in ("relogio", "gato")] + [ga]
sx_, sy_ = at(c, 625, 1385)
monta_cena(round(lin(11) - 0.04, 2), c, "E o gato, que chiava pro canto, agora chiava pra trás dela. (a Bia de medo, o gato arrepiado logo atrás dela chiando; uma bota preta pequena entra no último fio de luz, sem corpo)",
           fr, [b, pe, bt], 14, 58, tudo_escuro=True,
           textos=[T(c, "fff2", "FFF", round(sx_, 3), round(sy_, 3), tw(11, "chiava", 2), tam=60, cor="#FF2BD6")])

# ------------------------------------------------------------------ cena 15: FECHO, abajur aceso, pisca-pisca desligado
CORTE = round(lin(12) - 0.04, 2)
c = cam_em(1.15, 560, 975)
pe = pipo(c, 560, 1420, s=ESC_PIPO, forma="pipoca", olhar="dir",
          acoes=[dict(em=tw(12, "Curte"), faz="pula", altura=0.02, som=None), dict(em=tw(12, "luz"), faz="pula", altura=0.03, som="pop")])
fr = sala(c, None, 59, noel=False, arvore_off=True) + [O(c, "gorro", "nl_gorro", GORRO_X, 1452, 1.0), gato(c, "neutro", "parado"), O(c, "abajur", "nl_abajur", 800, 1400, 1.0, acesa=1.0)]
monta_cena(CORTE, c, "Curte e segue, que a Pipo vai deixar a luz acesa. (abajur de chão aceso, pisca-pisca desligado; a Pipo no tapete ao lado do gorro; o gato sai de baixo do sofá)", fr, [pe], 15, 59, modo="abajur",
           textos=[T(c, "tf", "VOCÊ FICAVA NA SALA?", 0.5, 0.82, round(FIM - 1.5, 2), tam=68, cor="#FF2BD6")])

sfx = [["whoosh", tw(3, "chiando"), 0.25], ["zumbido", 16.2, 0.4], ["zumbido", 17.5, 0.4], ["zumbido", 19.3, 0.4], ["thump", 16.5, 0.5], ["thump", 17.6, 0.5],
       ["pop", round(lin(2), 2), 0.4], ["ding", tw(6, "Posso"), 0.35], ["ding", round(lin(8) - 0.0, 2), 0.35],
       ["impacto2", round(T_NAO, 2), 0.9], ["zumbido", round(lin(10) + 0.5, 2), 0.5], ["whoosh", tw(11, "chiava", 2), 0.3], ["coracao", round(lin(7) + 0.2, 2), 0.6],
       ["riser", round(lin(7) + 0.9, 2), 0.35], ["pop", tw(12, "luz"), 0.5]]
cfg = m.monta(sfx=sfx, musica="procedural:ambiente_misterio", silencios=[[round(lin(7) + 1.5, 2), round(T_NAO - 0.02, 2)]], whoosh_nos_cortes=False, estilo="neon_cinema", cauda=0.08)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
