"""cenas.json do 2026-12-08_M (Natal no calor ou na neve): estilo isometrico_lofi, mundo isometrico em 5 lugares (quintal -> duas_casas -> praca -> cozinha -> quintal).
Derivado de decupagem.json: trecho T1..T9 = cena com os mesmos inicio/fim, REANCORADOS no timing.json EN real (20,82 s).
Posicoes em px de MUNDO (1080x1920); iso(gx, gy, z) e' a projecao 2:1 do estilo. Alturas: regua da decupagem (kit/decupagem.altura_px)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
from estilos.isometrico_lofi import iso
from estilos import lofi_lugares as LL
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY, H_ = 1080.0, 1920.0, 1920.0

MC.LUGARES["lofi_natal"] = dict(
    cenario="quarto", luz="noite", paleta="noite", extras={}, chao_y=1000,
    descricao="mundo isometrico lofi",
    superficies={"piso": 0})
m = Molde("lofi_natal", TM)
m.BASE.update({k: v[0] for k, v in LL.BASE_SOMBRA.items()})
tw, lin = m.tw, m.lin


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def S_obj(c, esc, plano, nativo):
    return D.altura_px(esc, plano, c.z) / nativo


def O(c, id, tipo, wx, wy, esc, plano, nativo, lay="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sobre", "piso")
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, S_obj(c, esc, plano, nativo), plano=lay, **kw)


def Pd(c, id, tipo, wx, wy, esc, plano, nativo, motivo, lay="fundo", **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, S_obj(c, esc, plano, nativo), plano=lay, parede=True, flutua=motivo, **kw)


def T(c, id, s, sx, sy, em, **kw):
    kw.setdefault("som", None)
    return m.texto(c, id, s, sx, sy, em, **kw)


def humano(c, id, wx, wy, esc, acoes=None, plano="frente", **kw):
    sx, sy = at(c, wx, wy)
    return m.humano(c, id, sx, sy, D.escala_motor(esc, plano, "humano") * c.z, acoes=acoes or [], sobre="piso", **kw)


def pipo(c, wx, wy, esc=0.244, plano="frente", sobre="piso", acoes=None, forma=None, olhar="dir", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, D.escala_motor(esc, plano, "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


def pmv(c, wx, wy, forma=None):
    """Destino (coords do motor) de um 'move' da Pipo com os pes em (wx, wy) de mundo."""
    sx, sy = at(c, wx, wy)
    x, yb = c.mundo(sx, sy)
    e = D.escala_motor(0.244, "frente", "pipo")
    return [x, round(yb - (200 if forma else 285) * e / H_, 4)]


def cam(z=1.0, cx=0.5, cy=0.5):
    return m.cam(z, cx, cy)


TOM = dict(idade="adulto", corpo="medio", cabelo="curto", cabelo_cor="castanho", pele="clara", roupa="#2BB3C0", calca="#C9B48A", sapato="#8A5A30")
TOM_FRIO = dict(TOM, roupa="#3B5A8C", calca="#2B3A67", sapato="#4A3A2A", bone="#3B5A8C", toalha="#E8453C")
LUCIA = dict(idade="idoso", corpo="curvilineo", cabelo="curto", cabelo_cor="grisalho", pele="media", vestido="#F2C14E", roupa="#F2C14E", calca="#F2C14E", sapato="#F6EAD0")
RAFA = dict(idade="crianca", cabelo="curto", cabelo_cor="castanho", pele="media", roupa="#3E7A4A", calca="#2B3A67", sapato="#F2F2F2", bone="#C8323C")

# ---- posicoes de mundo (px)
Q_TOM = iso(0.50, 0.56)
Q_POOL = iso(0.22, 0.74)
Q_PIPO = (Q_POOL[0] + 12, Q_POOL[1] - 40)           # atras da piscininha: so a cabeca e o gorro acima da borda
Q_PIPO2 = (Q_POOL[0] + 150, Q_POOL[1] + 30)          # T2: ao lado da piscininha
QUINTAL = "quintal: quintal brasileiro isometrico a noite, varal de luzinhas, coqueiro, janela da cozinha iluminada com relogio 11:58 PM e arvorezinha de neve falsa"
DUAS = "duas_casas: duas casinhas isometricas lado a lado, varanda americana com neve | quintal brasileiro"
PRACA = "praca: praca de cidade brasileira em dezembro, sol forte, fachadas coloridas, palmeiras, bandeirinhas"
COZ = "cozinha: cozinha e sala de jantar a meia-noite, mesa posta, forno aceso laranja, ventilador girando"

# ---- marcos de tempo (palavras reais do timing EN)
T1_FIM = round(tw(0, "It's") - 0.04, 2)
T2_FIM = round(lin(1) - 0.04, 2)
T3_FIM = round(tw(1, "or") - 0.04, 2)
T4_FIM = round(lin(2) - 0.04, 2)
T5_FIM = round(tw(2, "and") - 0.04, 2)
T6_FIM = round(lin(3) - 0.04, 2)
T7_FIM = round(tw(3, "fake") - 0.04, 2)
T8_FIM = round(lin(4) - 0.04, 2)
T9_INI = T8_FIM


def quintal(c, tom_acoes=None, tom_pose="comemorando", tom_expr="feliz", pipo_pos=Q_PIPO, pipo_acoes=None, pipo_olhar="dir", pose_pipo_sobrancelha=None):
    pool = O(c, "piscina", "piscina_plastico", Q_POOL[0], Q_POOL[1], 0.13, "frente", 100, lay="frente", sombra=False)
    pers = [humano(c, "tom", Q_TOM[0], Q_TOM[1], 1.0, tom_acoes or [], pose=tom_pose, expressao=tom_expr, olhar="camera", **TOM),
            pipo(c, pipo_pos[0], pipo_pos[1], olhar=pipo_olhar, acoes=pipo_acoes or [])]
    return [], pers, [pool]


# ------------------------------------------------------------------ T1 (0 a 1,93): QUADRO 0
c = cam(1.3, 0.5, 0.5)
f, p, fr = quintal(c, tom_acoes=[dict(em=0.0, faz="treme", dur=0.5, forca=0.004)], pipo_acoes=[dict(em=0.0, faz="pula", altura=0.012, som=None)])
tx = [T(c, "t_neve_sol", {"en": "SNOW OR SUN?", "pt": "NEVE OU SOL?"}, 0.5, 0.15, 0.0, tam=86, cor="#FFD23F", sai=0.3)]
m.cena(0, c, "T1 You'd pick the hot Christmas (QUADRO 0: turista Tom encantado de bracos abertos no quintal a noite; a janela da cozinha mostra o relogio 11:58 PM e a arvorezinha com neve falsa; Pipo espia atras da piscininha)",
       fundo=f, personagem=p, frente=fr, textos=tx, lugar=QUINTAL, acoes=[dict(em=0.0, faz="soco", forca=0.04)])

# ------------------------------------------------------------------ T2 (1,93 a 3,20): It's not the easy one
c = m.cam(1.3, 0.5, 0.45)
t_not, t_easy = tw(0, "not"), tw(0, "easy")
f, p, fr = quintal(c, tom_acoes=[dict(em=t_not, faz="pose", para="em_pe"), dict(em=t_easy, faz="expressao", para="envergonhado")], tom_pose="comemorando",
                   pipo_acoes=[dict(em=T1_FIM, faz="move", para=pmv(c, *Q_PIPO2), dur=0.35), dict(em=t_easy, faz="pula", altura=0.015, som="fofo")], pipo_olhar="dir")
m.cena(T1_FIM, c, "T2 It's not the easy one (mesmo quintal: Tom abana a camiseta, a Pipo sai de tras da piscininha e levanta a sobrancelha)",
       fundo=f, personagem=p, frente=fr, lugar=QUINTAL, acoes=[dict(em=T1_FIM, faz="zoom", para=1.36, dur=T2_FIM - T1_FIM)])

# ------------------------------------------------------------------ T3 (3,20 a 5,75): varanda com neve a 14F
c = cam(1.12, 0.47, 0.5)
t_porch, t_four = tw(1, "porch"), tw(1, "fourteen")
E_TOM, E_PIPO = iso(0.20, 0.60), iso(0.12, 0.80)
pers = [humano(c, "tom", E_TOM[0], E_TOM[1], 1.0, [dict(em=T2_FIM, faz="treme", dur=T3_FIM - T2_FIM, forca=0.006)], pose="bracos_cruzados", expressao="nervoso", olhar="camera", **TOM_FRIO),
        pipo(c, E_PIPO[0], E_PIPO[1], olhar="dir", acoes=[dict(em=T2_FIM, faz="treme", dur=T3_FIM - T2_FIM, forca=0.014), dict(em=t_porch, faz="pula", altura=0.015, som=None)])]
tx = [T(c, "t_14f", {"en": "14°F", "pt": "-10°C"}, 0.3, 0.14, t_four, tam=96, cor="#CFE6FF", som="pop2", extra={"sub": {"en": "-10°C", "pt": ""}})]
m.cena(T2_FIM, c, "T3 A snowy porch at fourteen degrees (duas casinhas: a da esquerda, com neve caindo e a janela quente, acesa; Tom de casaco e gorro treme; Pipo treme no chao de neve)",
       personagem=pers, textos=tx, lugar=DUAS + " esq_aceso", acoes=[dict(em=T2_FIM, faz="pan", para=[0.48, 0.5], dur=T3_FIM - T2_FIM), dict(em=T2_FIM, faz="whoosh") if False else dict(em=T2_FIM, faz="treme", dur=0.2, forca=0.01)])

# ------------------------------------------------------------------ T4 (5,75 a 8,36): quintal ensolarado a 104F
c = cam(1.12, 0.5, 0.5)
t_sunny, t_hundred = tw(1, "sunny"), tw(1, "hundred")
D_TOM, D_PIPO0, D_PIPO = iso(0.58, 0.30), iso(0.12, 0.80), iso(0.90, 0.38)
pers = [humano(c, "tom", D_TOM[0], D_TOM[1], 1.0, [dict(em=T3_FIM, faz="expressao", para="feliz")], pose="comemorando", expressao="feliz", olhar="camera", **TOM),
        pipo(c, D_PIPO0[0], D_PIPO0[1], olhar="dir", acoes=[dict(em=T3_FIM, faz="move", para=pmv(c, *D_PIPO), dur=0.6, curva="rapido", som="slide"), dict(em=t_hundred, faz="pula", altura=0.015, som=None)])]
tx = [T(c, "t_104f", {"en": "104°F", "pt": "40°C"}, 0.72, 0.14, t_hundred - 0.1, tam=96, cor="#FFE066", som="pop2", extra={"sub": {"en": "40°C", "pt": ""}})]
m.cena(T3_FIM, c, "T4 or a sunny backyard at a hundred and four (a casa do sol acende ensolarada; Tom de bermuda de novo, bracos abertos; a Pipo pula da neve para o sol e para ao lado direito dele)",
       personagem=pers, textos=tx, lugar=DUAS + " dir_aceso", acoes=[dict(em=T3_FIM, faz="pan", para=[0.54, 0.5], dur=T4_FIM - T3_FIM)])

# ------------------------------------------------------------------ T5 (8,36 a 10,86): Brasil, Natal no verao
c = cam(1.15, 0.47, 0.5)
t_brazil, t_xmas = tw(2, "Brazil"), tw(2, "Christmas")
PR_ARV, PR_GS, PR_RAFA, PR_PIPO = iso(0.20, 0.30), iso(0.78, 0.30), iso(0.60, 0.56), iso(0.28, 0.86)
fundo = [O(c, "arvore_praca", "arvore_praca", PR_ARV[0], PR_ARV[1], 2.2, "meio", 620),
         O(c, "guarda_sois", "guarda_sois", PR_GS[0], PR_GS[1], 0.9, "meio", 400)]
pers = [humano(c, "rafa", PR_RAFA[0], PR_RAFA[1], 0.6, [dict(em=T4_FIM, faz="pula", altura=0.01, som=None)], pose="em_pe", expressao="feliz", olhar="camera", **RAFA),
        pipo(c, PR_PIPO[0], PR_PIPO[1], olhar="dir", acoes=[dict(em=T4_FIM, faz="entra", jeito="pop", som="pop", dur=0.3), dict(em=t_xmas, faz="pula", altura=0.015, som=None)], sobrancelha=0.9)]
tx = [T(c, "t_brasil", {"en": "BRAZIL: CHRISTMAS\nIN SUMMER", "pt": "BRASIL: NATAL\nNO VERÃO"}, 0.5, 0.15, t_brazil + 0.1, tam=64, cor="#FFFFFF", som="pop2")]
m.cena(T4_FIM, c, "T5 In Brazil, Christmas lands in summer (praca ensolarada: arvore de Natal enorme ao lado de guarda-sois e cadeira de praia; Rafa de regata e gorro de Papai Noel; Pipo se abana)",
       fundo=fundo, personagem=pers, textos=tx, lugar=PRACA, acoes=[dict(em=T4_FIM, faz="pan", para=[0.53, 0.5], dur=T5_FIM - T4_FIM)])

# ------------------------------------------------------------------ T6 (10,86 a 12,96): termometro 104F
c = m.cam(1.0, 0.5, 0.5)
t_rio, t_hit, t_hund = tw(2, "Rio"), tw(2, "hit"), tw(2, "hundred")
PR_TERM, PR_RAFA2 = iso(0.62, 0.50), iso(0.88, 0.52)
fundo = [O(c, "arvore_praca", "arvore_praca", PR_ARV[0], PR_ARV[1], 2.2, "meio", 620),
         O(c, "termometro", "termometro_rua", PR_TERM[0], PR_TERM[1], 1.2, "meio", 520, u=0.0, rotulo={"en": "F", "pt": "C"},
           acoes=[dict(em=t_rio, faz="muda", prop="u", para=1.0, dur=T6_FIM - t_rio - 0.1, curva="suave")])]
pers = [humano(c, "rafa", PR_RAFA2[0], PR_RAFA2[1], 0.6, [dict(em=t_hit, faz="expressao", para="surpreso")], pose="em_pe", expressao="feliz", olhar="camera", **RAFA),
        pipo(c, PR_PIPO[0], PR_PIPO[1], olhar="dir", acoes=[dict(em=t_hit, faz="treme", dur=1.0, forca=0.008), dict(em=t_hund, faz="pula", altura=0.012, som=None)])]
m.cena(T5_FIM, c, "T6 and Rio can hit a hundred and four (mesma praca: termometro de poste sobe ate 104 F piscando; Rafa surpreso com o picole; a Pipo sua e ajeita o gorro)",
       fundo=fundo, personagem=pers, lugar=PRACA, acoes=[dict(em=T5_FIM, faz="zoom", para=1.25, dur=T6_FIM - T5_FIM)])

# ------------------------------------------------------------------ cozinha (T7, T8)
K_TOM, K_LUC, K_ARV, K_PIPO = iso(0.44, 0.56), iso(0.98, 0.48), iso(0.16, 0.55), iso(0.14, 0.74)
K_TABLE, K_CLOCK = iso(0.60, 0.22, 216), iso(0.62, 0.0, 520)


def cozinha(c, hora, minu, tom_acoes, luc_acoes, pipo_acoes, pipo_forma=None, tom_expr="envergonhado", luc_pose="em_pe", extra_fundo=(), clock_acoes=None):
    fundo = [O(c, "arvore_neve", "arvore_neve", K_ARV[0], K_ARV[1], 0.9, "meio", 330),
             Pd(c, "relogio", "relogio_parede", K_CLOCK[0], K_CLOCK[1], 0.3, "meio", 170, "relogio pendurado na parede", hora=hora, min=minu, acoes=clock_acoes or [])] + list(extra_fundo)
    pers = [humano(c, "lucia", K_LUC[0], K_LUC[1], 0.95, luc_acoes, pose=luc_pose, expressao="feliz", olhar="camera", **LUCIA),
            humano(c, "tom", K_TOM[0], K_TOM[1], 1.0, tom_acoes, pose="em_pe", expressao=tom_expr, olhar="camera", **TOM),
            pipo(c, K_PIPO[0], K_PIPO[1], olhar="dir", forma=pipo_forma, acoes=pipo_acoes)]
    return fundo, pers


# ------------------------------------------------------------------ T7 (12,96 a 15,06): But they still do the winter version
c = cam(1.3, 0.46, 0.55)
t_still, t_winter = tw(3, "still"), tw(3, "winter")
f, p = cozinha(c, 11, 59, [dict(em=T6_FIM, faz="expressao", para="nervoso")], [dict(em=t_still, faz="pula", altura=0.01, som=None)],
               [dict(em=T6_FIM, faz="entra", jeito="pop", som="pop", dur=0.3)], clock_acoes=[])
p[2]["acoes"].append(dict(em=t_still, faz="escala", para=round(p[2]["escala"] * 1.5, 4), dur=T7_FIM - t_still, curva="suave"))
m.cena(T6_FIM, c, "T7 But they still do the winter version (a cozinha da janela do T1: forno aceso, mesa posta, ventilador, arvorezinha com neve falsa; Dona Lucia orgulhosa, Tom abanando o sorriso derretendo; Pipo comeca a inflar ao pe da arvorezinha)",
       fundo=f, personagem=p, lugar=COZ, acoes=[dict(em=T6_FIM, faz="pan", para=[0.47, 0.55], dur=T7_FIM - T6_FIM)])

# ------------------------------------------------------------------ T8 (15,06 a 18,05): neve falsa, peru quente a meia-noite, ESTOURO
c = cam(1.3, 0.46, 0.58)
t_fake, t_hot, t_turkey, t_mid = tw(3, "fake"), tw(3, "hot"), tw(3, "turkey"), tw(3, "midnight")
peru = Pd(c, "peru", "peru", K_TABLE[0], K_TABLE[1], 0.2, "frente", 110, "peru apoiado na travessa sobre a mesa", lay="frente",
          acoes=[dict(em=T7_FIM, faz="entra", jeito="pop", som="pop2", dur=0.3)])
f, p = cozinha(c, 11, 59, [dict(em=t_hot, faz="expressao", para="ofegante"), dict(em=t_turkey, faz="treme", dur=0.5, forca=0.006)],
               [dict(em=t_fake, faz="expressao", para="feliz"), dict(em=t_hot, faz="pula", altura=0.012, som=None)],
               [dict(em=t_fake, faz="treme", dur=t_turkey - t_fake, forca=0.012), dict(em=t_turkey, faz="estoura", som="estouro")],
               tom_expr="envergonhado", clock_acoes=[dict(em=t_mid, faz="muda", prop="hora", para=12.0, dur=0.05), dict(em=t_mid, faz="muda", prop="min", para=0.0, dur=0.05)])
p[2]["escala"] = round(p[2]["escala"] * 1.5, 4)
tx = [T(c, "t_neve_peru", {"en": "FAKE SNOW + HOT\nTURKEY AT MIDNIGHT", "pt": "NEVE FALSA + PERU\nÀ MEIA-NOITE"}, 0.5, 0.11, t_turkey + 0.15, tam=56, cor="#FFD23F", som="pop2")]
m.cena(T7_FIM, c, "T8 fake snow on the tree, hot roast turkey at midnight (mesma cozinha: o peru assado solta vapor na mesa, o relogio bate 12:00, Tom suado de sorriso congelado; a Pipo ESTOURA em 'turkey' e vira pipoca)",
       fundo=f, personagem=p, frente=[peru], textos=tx, lugar=COZ,
       acoes=[dict(em=T7_FIM, faz="zoom", para=1.15, dur=T8_FIM - T7_FIM), dict(em=t_turkey, faz="flash", cor="#FFB060")])

# ------------------------------------------------------------------ T9 (18,05 a 20,82): de volta ao quintal, as duas portinhas
c = cam(1.3, 0.5, 0.5)
t_swe, t_mid2, t_think = tw(4, "Sweating"), tw(4, "midnight"), tw(4, "think")
Y9 = iso(0.30, 0.92)[1]
P_NEVE, P_PIPO, P_SOL = (190, Y9), (295, Y9), (392, Y9)
pool = O(c, "piscina", "piscina_plastico", Q_POOL[0], Q_POOL[1], 0.13, "frente", 100, lay="fundo", sombra=False)
portas = [O(c, "porta_neve", "porta_iso", P_NEVE[0], P_NEVE[1], 0.38, "frente", 250, lay="frente", tipo_porta="neve",
            acoes=[dict(em=T9_INI, faz="entra", jeito="pop", som="pop", dur=0.3)]),
          O(c, "porta_sol", "porta_iso", P_SOL[0], P_SOL[1], 0.38, "frente", 250, lay="frente", tipo_porta="sol",
            acoes=[dict(em=T9_INI + 0.1, faz="entra", jeito="pop", som="pop", dur=0.3)])]
pers = [humano(c, "tom", Q_TOM[0], Q_TOM[1], 1.0,
               [dict(em=T9_INI, faz="expressao", para="ofegante"), dict(em=round(FIM - 0.55, 2), faz="pose", para="comemorando"), dict(em=round(FIM - 0.55, 2), faz="expressao", para="feliz")],
               pose="em_pe", expressao="ofegante", olhar="camera", **TOM),
        pipo(c, P_PIPO[0], P_PIPO[1], olhar="esq", forma="pipoca",
             acoes=[dict(em=T9_INI, faz="pula", altura=0.02, som=None), dict(em=t_mid2, faz="olha", para="esq"), dict(em=t_think - 0.1, faz="olha", para="dir"), dict(em=round(FIM - 1.2, 2), faz="olha", para="camera"),
                    dict(em=round(FIM - 1.1, 2), faz="pula", altura=0.015, som="fofo")])]
tx = [T(c, "t_pergunta", {"en": "Which one would you pick?", "pt": "Qual você escolheria?"}, 0.5, 0.15, round(FIM - 1.5, 2), tam=60, cor="#FFD23F", som="pop2")]
m.cena(T9_INI, c, "T9 Sweating over a turkey at midnight, and you still think (corte seco para o quintal do quadro 0: Tom suado e depois de bracos abertos de novo; a Pipo pipoca entre as duas portinhas, bracos cruzados, olha uma porta e a outra, 'hmm'; pergunta so na tela)",
       fundo=[pool], personagem=pers, frente=portas, textos=tx, lugar=QUINTAL)

# ------------------------------------------------------------------ monta
A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
cortes = [T2_FIM, T3_FIM, T4_FIM, T5_FIM, T6_FIM, T7_FIM, T8_FIM]
sfx = [[W_, round(t_ - 0.12, 2), 0.22] for t_ in cortes]
sfx += [[A + "memes/grilo.ogg", 0.1, 0.12], [A + "memes/gongo.ogg", round(t_mid + 0.2, 2), 0.25], [A + "75-cc0-breaking-falling-hit-sfx/bfh1_hit_03.ogg", round(T9_INI, 2), 0.3]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, estilo="isometrico_lofi", cauda=0.08)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas")
