"""cenas.json do 2026-12-09_M (golpe da tabela do Pix de Natal): estilo hq_quadrinho, lugar novo `cozinha` (kit2d/estilos/hq_cozinha.py).
Derivado de decupagem.json: T1..T10 = cenas com os mesmos cortes por fala, REANCORADOS no timing.json EN real (22,87 s).
Posicoes em px de MUNDO (1080x1920; piso da cozinha em y 1302..1560); alturas: regua da decupagem (kit/decupagem.altura_px)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
import estilos.hq_quadrinho as HQ
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY, H_ = 1080.0, 1920.0, 1920.0

MC.LUGARES["cozinha_hq"] = dict(cenario="cozinha", luz="noite", paleta="mostarda", extras={}, chao_y=1300,
                                descricao="cozinha brasileira em HQ", superficies={"piso": 0})
m = Molde("cozinha_hq", TM)
m.BASE.update({k: v[0] for k, v in HQ.BASE_SOMBRA.items()})
m.BASE.update({"arvore_natal": 0})
tw, lin = m.tw, m.lin
LUG = "cozinha: cozinha brasileira em HQ (hq_quadrinho), noite de dezembro, luz amarela, janela escura, luzinhas de Natal, azulejo e piso de madeira"

# ---- marcos (palavras reais do timing EN)
INI = [0.0, round(tw(0, "It's") - 0.1, 2), round(lin(1) - 0.04, 2), round(tw(1, "send") - 0.12, 2), round(lin(2) - 0.04, 2),
       round(tw(2, "and") - 0.1, 2), round(lin(3) - 0.04, 2), round(tw(3, "Next") - 0.12, 2), round(lin(4) - 0.04, 2), round(tw(4, "And") - 0.12, 2)]
FIMS = INI[1:] + [FIM]
T1I, T2I, T3I, T4I, T5I, T6I, T7I, T8I, T9I, T10I = INI


def dur(k):
    return round(FIMS[k] - INI[k], 2)


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    kw.setdefault("tam", 74)
    kw.setdefault("cor", "#FFFFFF")
    kw.setdefault("fundo", "#D7263D")
    ex = dict(kw.pop("extra", None) or {})
    ex["fundo"] = kw.pop("fundo")
    return m.texto(c, id, s, sx, sy, em, extra=ex, **kw)


MAE = dict(idade="adulto", corpo="curvilineo", cabelo="coque", cabelo_cor="castanho", pele="media", roupa="#3FB8A8", calca="#2B3A67", sapato="#2B2B38", avental="#D7263D")


def mae(c, wx, expr, pose, acoes=None, wy=1500, **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, "mae", sx, sy, D.escala_motor(1.0, "frente", "humano") * c.z, acoes=acoes or [], sobre="piso", pose=pose, expressao=expr, olhar=kw.pop("olhar", "camera"), **MAE, **kw)


def pipo(c, wx, wy=1535, forma=None, acoes=None, olhar="esq", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra_larg", 2.2)
    kw.setdefault("acessorio", "chapeu_detetive")
    return m.pipo(c, sx, sy, D.escala_motor(0.244, "frente", "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


def obj(c, id, tipo, wx, wy, esc, plano, nativo, lay="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sobre", "piso"); kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, D.altura_px(esc, plano, c.z) / nativo, plano=lay, **kw)


def flut(c, id, tipo, wx, wy, esc, plano, nativo, motivo, lay="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, D.altura_px(esc, plano, c.z) / nativo, plano=lay, parede=True, flutua=motivo, **kw)


def treme(t0, t1, passo=0.25, forca=0.008):
    return [dict(em=round(t0 + i * passo, 2), faz="treme", dur=0.18, forca=forca) for i in range(int(max(0, t1 - t0) / passo))]


# posicoes de mundo (camera padrao 1,3 em 0,5/0,5)
MX = 457          # mae
FX, FY = 742, 1385  # geladeira
PXV = 850         # Pipo (ao lado da geladeira)
ARV = (150, 1385)


def fundo_coz(c, cadeado=0.0, arvore=True):
    f = []
    if arvore:
        f.append(obj(c, "arvore_natal", "arvore_natal", ARV[0], ARV[1] + 40, 0.9, "fundo", 560, lay="fundo", altura=560, luzes=1.0, sombra=False))
    f.append(obj(c, "geladeira", "geladeira_hq", FX, FY, 1.1, "meio", 640, lay="fundo", u_cadeado=cadeado))
    return f


# ------------------------------------------------------------------ T1 (QUADRO 0): mae euforica, notas voando, geladeira com cartaz e cadeadinho
c = m.cam(1.3, 0.5, 0.5)
ced = flut(c, "cedulas", "cedulas_hq", MX, 800, 0.26, "frente", 170, "notas voando acima das maos dela", lay="frente",
           acoes=[dict(em=0.0, faz="move", para=list(c.mundo(*at(c, MX, 740))), dur=T2I, curva="suave")])
mm = mae(c, MX, "gargalhada", "comemorando", [dict(em=0.2 + i * 0.4, faz="pula", altura=0.012) for i in range(4)])
pp = pipo(c, PXV, olhar="esq", sobrancelha=0.2, boca="reta", acoes=[dict(em=0.9, faz="muda", prop="olhar", para="esq", dur=0.2)])
tx = [T(c, "t_deu", {"en": "IT REALLY WORKED?!", "pt": "DEU MESMO CERTO?!"}, 0.5, 0.15, 0.0, tam=66)]
m.cena(0.0, c, "T1 Your mom's money really multiplied. (QUADRO 0: mae euforica de punhos para cima na cozinha, 3 notas voando; geladeira com o cartaz da tabela e o cadeadinho na ultima linha; arvorezinha acesa; Pipo detetive desconfiada no piso)",
       fundo=fundo_coz(c), personagem=[mm], frente=[ced, pp], textos=tx, lugar=LUG)

# ------------------------------------------------------------------ T2: zoom no rosto da mae, Pipo cruza os bracos
c = m.cam(1.3, 0.55, 0.55)
mm = mae(c, MX, "feliz", "comemorando", [dict(em=T2I + 0.1 + i * 0.4, faz="pula", altura=0.008) for i in range(4)])
pp = pipo(c, PXV, olhar="esq", sobrancelha=0.1, boca="reta", acoes=[dict(em=T2I + 0.6, faz="muda", prop="inclina", para=-4, dur=0.3), dict(em=T2I + 1.0, faz="muda", prop="inclina", para=4, dur=0.3)])
m.cena(T2I, c, "T2 It's not luck, it's a trap. (zoom lento no rosto da mae sorridente; Pipo seria, balanca a cabeca 'nao')",
       fundo=fundo_coz(c, arvore=False), personagem=[mm], frente=[pp], lugar=LUG,
       acoes=[dict(em=T2I, faz="zoom", para=1.5, dur=dur(1)), dict(em=T2I, faz="pan", para=[0.56, 0.5], dur=dur(1))])

# ------------------------------------------------------------------ T3: post gigante da tabela flutuando
c = m.cam(1.0, 0.5, 0.5)
post = flut(c, "post_tabela", "cartaz_post", 560, 1030, 0.65, "meio", 460, "post gigante flutuando como outdoor de HQ", lay="fundo",
            acoes=[dict(em=T3I, faz="entra", jeito="pop", som=None)])
mm = mae(c, 291, "apaixonado", "em_pe", [dict(em=T3I + 0.4, faz="muda", prop="inclina", para=8, dur=0.5)], olhar="dir")
pp = pipo(c, 905, olhar="esq", sobrancelha=1.1, boca="reta")
tx = []
m.cena(T3I, c, "T3 So a Christmas Pix table goes around Brazil: (geral: post/cartaz gigante da tabela flutua como outdoor; a mae olha de olhos brilhando, Pipo levanta uma sobrancelha)",
       fundo=[post], personagem=[mm], frente=[pp], textos=tx, lugar=LUG,
       acoes=[dict(em=T3I, faz="zoom", para=1.1, dur=dur(2))])

# ------------------------------------------------------------------ T4: send 10 -> get 100
c = m.cam(1.3, 0.5, 0.5)
post = flut(c, "post_tabela", "cartaz_post", 560, 1030, 0.65, "meio", 460, "post gigante flutuando como outdoor de HQ", lay="fundo")
mm = mae(c, 291, "charmoso", "em_pe", olhar="dir")
pp = pipo(c, 905, olhar="esq", sobrancelha=0.2, boca="triste", acoes=[dict(em=T4I + 0.8, faz="muda", prop="olhar", para="dir", dur=0.2)])
tx = [T(c, "t_10", {"en": "SEND 10, GET 100", "pt": "MANDA R$10, RECEBE R$100"}, 0.5, 0.15, tw(1, "send"), tam=64,
        extra={"sub": {"en": "in reais (R$)", "pt": ""}})]
m.cena(T4I, c, "T4 send ten, get a hundred. (a mae com a mao no queixo, tentada, olhando o post; Pipo olha da mae para o post, aflita)",
       fundo=[post], personagem=[mm], frente=[pp], textos=tx, lugar=LUG)

# ------------------------------------------------------------------ T5: Pix e' o app de pagamento instantaneo; ela manda a moeda 10
c = m.cam(1.3, 0.5, 0.5)
t_pix = tw(2, "Pix")
moeda = flut(c, "moeda_10", "moeda_hq", MX + 90, 1040, 0.3, "frente", 200, "moeda de HQ saindo da mao dela", lay="frente", texto="10",
             acoes=[dict(em=T5I, faz="entra", jeito="pop", som=None), dict(em=tw(2, "instant-payment") + 0.1, faz="move", para=list(c.mundo(*at(c, 1500, 800))), dur=0.7, curva="rapido")])
mm = mae(c, 350, "feliz", "apontando", aponta_para=[0.5, -0.12], olhar="dir")
pp = pipo(c, PXV + 10, olhar="esq", sobrancelha=0.9, boca="o", acoes=[dict(em=T5I + 1.2, faz="muda", prop="olhar", para="dir", dur=0.2)])
tx = [T(c, "t_pix", {"en": "PIX = BRAZIL'S\nINSTANT-PAYMENT SYSTEM", "pt": "PIX CAIU NA HORA"}, 0.5, 0.15, t_pix - 0.1, tam=58)]
m.cena(T5I, c, "T5 Pix is Brazil's instant-payment system, (a mae de braco estendido envia a moeda '10' que voa para fora; Pipo acompanha com a cabeca)",
       fundo=fundo_coz(c, arvore=False), personagem=[mm], frente=[moeda, pp], textos=tx, lugar=LUG)

# ------------------------------------------------------------------ T6: and the hundred really lands
c = m.cam(1.3, 0.5, 0.5)
t_h = tw(2, "hundred")
moeda = flut(c, "moeda_100", "moeda_hq", 1500, 800, 0.38, "frente", 200, "moeda maior de HQ chegando de fora da tela", lay="frente", texto="100", brilha=True,
             acoes=[dict(em=t_h - 0.35, faz="move", para=list(c.mundo(*at(c, 300, 790))), dur=0.5, curva="rapido")])
mm = mae(c, 410, "gargalhada", "comemorando", [dict(em=t_h + 0.2 + i * 0.35, faz="pula", altura=0.014) for i in range(5)], olhar="cima")
pp = pipo(c, PXV, olhar="esq", sobrancelha=0.9, boca="o",
          acoes=[dict(em=T6I + 0.2 + i * 0.28, faz="soco", forca=0.04 + 0.025 * i) for i in range(5)])
m.cena(T6I, c, "T6 and the hundred really lands. (a moeda maior '100' brilha chegando na mao dela; a mae dança de alegria; Pipo estufa)",
       fundo=fundo_coz(c, arvore=False), personagem=[mm], frente=[moeda, pp], lugar=LUG)

# ------------------------------------------------------------------ T7: bait -> anzol puxa a moeda; Pipo estoura em pipoca
c = m.cam(1.3, 0.55, 0.55)
t_b = tw(3, "bait")
anzol = flut(c, "anzol", "anzol_hq", 700, 1000, 0.55, "frente", 260, "anzol com a moeda '100' puxado por uma linha", lay="frente", texto="100", linha=2400,
             acoes=[dict(em=t_b - 0.1, faz="move", para=list(c.mundo(*at(c, 700, -500))), dur=0.8, curva="rapido")])
mm = mae(c, 330, "nervoso", "em_pe", [dict(em=t_b + 0.1, faz="muda", prop="expressao", para="surpreso", dur=0.2)], olhar="cima")
pp = pipo(c, PXV - 20, olhar="cima", sobrancelha=1.1, boca="o", acoes=[dict(em=t_b, faz="estoura")])
tx = [T(c, "t_bait", {"en": "BAIT!", "pt": "ISCA!"}, 0.7, 0.35, t_b, tam=90, som="pop2", fundo="#FFE14A", cor="#D7263D")]
m.cena(T7I, c, "T7 But that payout is bait. (close: um anzol puxa a moeda '100' para cima por uma linha; a mae confusa de bracos parados; Pipo estoura em pipoca no pico)",
       fundo=fundo_coz(c, arvore=False), personagem=[mm], frente=[anzol, pp], textos=tx, lugar=LUG,
       acoes=[dict(em=T7I, faz="zoom", para=1.5, dur=dur(6)), dict(em=T7I, faz="pan", para=[0.55, 0.55], dur=dur(6))])

# ------------------------------------------------------------------ T8: manda mil e a porta de aco cai
c = m.cam(1.3, 0.5, 0.5)
t_k = tw(3, "blocked")
t_th = tw(3, "thousand")
porta = obj(c, "porta_aco", "porta_aco_hq", 760, 1385, 1.25, "meio", 540, lay="fundo",
            acoes=[dict(em=t_k - 0.5, faz="entra", jeito="pop", som=None)])
porta["alpha"] = 0.0
porta["acoes"] = [dict(em=t_k - 0.01, faz="muda", prop="alpha", para=1.0, dur=0.12), dict(em=t_k, faz="treme", dur=0.45, forca=18)]
pilha = obj(c, "pilha_1000", "pilha_notas_hq", 420, 1500, 0.5, "frente", 270, lay="frente", texto="1K", sombra=True,
            acoes=[dict(em=t_th - 0.2, faz="move", para=list(c.mundo(*at(c, 640, 1500))), dur=0.9, curva="suave")])
mm = mae(c, 290, "feliz", "em_pe", [dict(em=t_th + 0.2, faz="muda", prop="expressao", para="neutro", dur=0.2),
                                     dict(em=t_k, faz="muda", prop="pose", para="maos_na_cabeca", dur=0.1), dict(em=t_k, faz="muda", prop="expressao", para="surpreso", dur=0.1)], olhar="dir")
pp = pipo(c, 875, forma="pipoca", olhar="esq", sobrancelha=1.1, boca="o", acoes=[dict(em=t_k, faz="treme", dur=0.5, forca=0.012)])
tx = [T(c, "t_blk", {"en": "BLOCKED!", "pt": "BLOQUEADA!"}, 0.7, 0.33, t_k, tam=90, som="pop2", fundo="#FFE14A", cor="#D7263D")]
m.cena(T8I, c, "T8 Next she sends a thousand, and gets blocked. (porta de aco de cofre com cadeado gigante fecha com tudo; a mae de maos na cabeca; pilha de notas '1K' voa para a porta; Pipo pipoca tapa os olhos)",
       fundo=[porta], personagem=[mm], frente=[pilha, pp], textos=tx, lugar=LUG)

# ------------------------------------------------------------------ T9: o sinal; o cadeado da geladeira brilha, Pipo aponta
c = m.cam(1.3, 0.45, 0.55)
mm = mae(c, 457, "neutro", "em_pe", olhar="dir")
pp = pipo(c, 800, forma="pipoca", olhar="esq", sobrancelha=0.4, boca="sorriso", acoes=[dict(em=T9I + 0.2, faz="muda", prop="pose", para="apontando", dur=0.2)], aponta_para=[-0.9, -0.55])
cad = [dict(em=T9I + 0.3, faz="muda", prop="u_cadeado", para=1.0, dur=0.5)]
fr = fundo_coz(c, cadeado=0.0)
fr[1]["acoes"] = cad
CT9 = m.cam(1.35, 0.55, 0.55)
tx = [T(CT9, "t_sinal", {"en": "MULTIPLIES IN\nMINUTES = SCAM", "pt": "MULTIPLICA EM\nMINUTOS = GOLPE"}, 0.5, 0.15, T9I + 0.15, tam=60)]
m.cena(T9I, c, "T9 So the sign: money that multiplies in minutes. (a mae em pe, mao no peito, aliviada mas pensativa; o cadeadinho do cartaz na geladeira brilha; Pipo pipoca aponta o cadeado)",
       fundo=fr, personagem=[mm], frente=[pp], textos=tx, lugar=LUG,
       acoes=[dict(em=T9I, faz="zoom", para=1.4, dur=dur(8)), dict(em=T9I, faz="pan", para=[0.65, 0.55], dur=dur(8))])

# ------------------------------------------------------------------ T10: loop = quadro 0; Pipo varre o post e toca o chapeu
c = m.cam(1.3, 0.5, 0.5)
ced = flut(c, "cedulas", "cedulas_hq", MX, 800, 0.26, "frente", 170, "notas voando acima das maos dela", lay="frente")
mm = mae(c, MX, "gargalhada", "comemorando", [dict(em=T10I + 0.2, faz="pula", altura=0.012)])
pp = pipo(c, PXV, forma="pipoca", olhar="camera", sobrancelha=0.5, boca="sorriso",
          acoes=[dict(em=T10I + 0.3, faz="pula", altura=0.03, som=None)])
tx = [T(c, "t_final", {"en": "Would your mom spot it?", "pt": "Sua mãe perceberia?"}, 0.5, 0.15, tw(4, "And") - 0.02, tam=56)]
m.cena(T10I, c, "T10 And that's why (volta ao quadro 0: mesma cozinha e enquadramento, a mae ja de punhos para cima; Pipo pipoca aliviada olha a camera; pergunta na tela)",
       fundo=fundo_coz(c), personagem=[mm], frente=[ced, pp], textos=tx, lugar=LUG)

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
sfx = [["painel", 0.0, 0.5], ["ding", 0.3, 0.4], ["thump", T2I + 0.7, 0.5], ["whoosh", T3I, 0.4], ["pagina", T3I + 0.06, 0.4], ["painel", T4I, 0.4],
       ["whoosh", T5I + 1.2, 0.4], ["ding", tw(2, "hundred"), 0.45], ["pop", tw(3, "bait"), 0.5], ["pow", tw(3, "bait") + 0.05, 0.5],
       ["whoosh", tw(3, "thousand") - 0.2, 0.4], ["crash", tw(3, "blocked"), 0.6], ["revela", T9I, 0.4], ["whoosh", T10I, 0.4], ["pop", T10I + 0.7, 0.4]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="hq_quadrinho", cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas", INI)
