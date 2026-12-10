"""cenas.json do 2026-12-10_M (gato x arvore de Natal), estilo pipopop (cenario `sala` a noite + arvore_natal solta, que pode inclinar).
Derivado de decupagem.json (T1..T5), REANCORADO no timing.json EN real (20,55 s). Posicoes em px de MUNDO (1080x1920)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
for _p in (os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")):
    sys.path.append(_p)
from moldes import C as MC
from moldes.C import Molde
import decupagem as D

TM = json.load(open(f"{HERE}/timing.json"))
FIM = TM["total"]
PX, PY = 1080.0, 1920.0

MC.LUGARES["sala_gato"] = dict(cenario="sala", luz="noite", paleta="petroleo", extras={}, chao_y=1400,
                               descricao="sala de Natal a noite (pipopop): arvore enfeitada a esquerda, sofa, janela, presentes",
                               superficies={"piso": 0, "arvore": 0})
m = Molde("sala_gato", TM)
tw, lin = m.tw, m.lin
ALT = 720                       # altura (param) da arvore
ARV_BASE = (60 + 0.96 * ALT + 44) / 2
m.BASE["arvore_natal"] = ARV_BASE
LUG = "sala de Natal a noite: arvore enfeitada e torta a esquerda, sofa, janela, presentes, abajur"

T2I = round(lin(1) - 0.04, 2)
T3I = round(lin(2) - 0.04, 2)
T4I = round(lin(3) - 0.04, 2)
T5I = round(lin(4) - 0.04, 2)
T6I = round(lin(5) - 0.04, 2)
T7I = round(tw(5, "And") - 0.08, 2)

ARV = (330, 1490)               # base da arvore
CAT = (330, 1040)                # base da gata no topo
EYES = (330, 945)               # olhos entre os galhos
PIPO_W = (435, 1535)
DONO = (745, 1580)
ESC_DONO = 1.12


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def T(c, id, s, em, sy=0.15, tam=66, **kw):
    kw.setdefault("som", None)
    ex = {"fundo": kw.pop("fundo", "#C8322B")}
    return m.texto(c, id, s, 0.5, sy, em, tam=tam, cor=kw.pop("cor", "#FFFFFF"), extra=ex, **kw)


def obj(c, id, tipo, wx, wy, e, lay="fundo", acoes=None, **kw):
    """e = escala de MUNDO do objeto."""
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra", False)
    return m.obj(c, id, tipo, sx, sy, e * c.z, acoes=acoes, plano=lay, parede=True, flutua="enfeite preso na arvore / nas maos", **kw)


def arvore(c, rot=4.0, acoes=None):
    sx, sy = at(c, *ARV)
    return m.obj(c, "arvore", "arvore_natal", sx, sy, 1.0 * c.z, acoes=acoes or [], plano="fundo", sobre="piso", sombra=False,
                 altura=ALT, luzes=1.0, rot=rot, luz="noite")


def olhos(c, wy=EYES[1], wx=EYES[0], **kw):
    return obj(c, "olhos_verdes", "olhos_verdes", wx + 8, wy, 1.0, **kw)


def presentes(c):
    return [obj(c, "pres_a", "presente", 165, 1500, 0.8, cor="#E0383E"), obj(c, "pres_b", "presente", 560, 1465, 0.6, cor="#2F7D4F")]


DONO_KW = dict(idade="adulto", corpo="magro", cabelo="curto", cabelo_cor="castanho", pele="media", roupa="#C8452E", calca="#4A4F5C", sapato="#F6EAD0")
ESC_H = D.escala_motor(ESC_DONO, "frente", "humano")


def dono(c, wx=DONO[0], wy=DONO[1], pose="em_pe", expr="surpreso", olhar="esq", acoes=None, caixa=False, esc=None, **kw):
    sx, sy = at(c, wx, wy)
    if caixa:
        kw.update(mao_d=[112, -6], mao_e=[-112, -6])
    return m.humano(c, "dono", sx, sy, (esc or ESC_H) * c.z, acoes=acoes or [], sobre="piso", pose=pose, expressao=expr, olhar=olhar, **DONO_KW, **kw)


def caixa(c, wx=DONO[0], wy=DONO[1], acoes=None):
    return obj(c, "caixa_enfeites", "caixa_enfeites", wx, wy - 338 * ESC_H + 22 * ESC_H, 0.58, lay="frente", acoes=acoes)


def pipo(c, forma=None, olhar="esq", acoes=None, wx=PIPO_W[0], wy=PIPO_W[1], **kw):
    sx, sy = at(c, wx, wy)
    kw.setdefault("sombra_larg", 2.2)
    return m.pipo(c, sx, sy, D.escala_motor(0.34, "frente", "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


ABRACA = dict(pose="apontando", aponta_para=[-1.0, 0.05])


def balanca(t0, t1, a=2.0, b=8.0, per=0.55):
    """arvore balancando entre as inclinacoes a e b (graus)."""
    out, t, k = [], t0, 0
    while t < t1 - 0.2:
        out.append(dict(em=round(t, 2), faz="gira", para=b if k % 2 == 0 else a, dur=per))
        t += per; k += 1
    return out


def treme(t0, t1, passo=0.3, forca=0.005):
    return [dict(em=round(t0 + i * passo, 2), faz="treme", dur=0.18, forca=forca) for i in range(int(max(0, t1 - t0) / passo))]


# ------------------------------------------------------------------ T1 (quadro 0)
c = m.cam(1.3, 0.5, 0.5)
fundo = [arvore(c, rot=5.0, acoes=balanca(1.2, T2I, 5.0, 7.0, 0.5)), olhos(c)] + presentes(c)
pers = [dono(c, caixa=True, boca="o")]
fr = [caixa(c), pipo(c, olhar="esq", sobrancelha=1.0, boca="reta", acoes=treme(0.2, T2I), **ABRACA)]
m.cena(0.0, c, "T1 It's not your tree anymore. It's your cat's climbing wall. (QUADRO 0: dono parado com a caixa de enfeites, boca aberta, arvore torta, dois olhinhos verdes no topo, Pipo segurando o tronco)",
       fundo=fundo, personagem=pers, frente=fr, textos=[T(c, "t_torre", {"en": "TREE? OR TOWER?", "pt": "ÁRVORE? OU TORRE?"}, 0.0, tam=70)], lugar=LUG)

# ------------------------------------------------------------------ T2: close, bolinhas caem, rabo balanca
c = m.cam(1.3, 0.4, 0.55)
bolas = []
for i, (wx, wy, cor, t_) in enumerate((((255, 1130, "#E0383E", T2I + 0.35)), (430, 1230, "#4FB8FF", T2I + 1.15), (300, 1250, "#FFD23F", T2I + 1.95))):
    para = list(c.mundo(*at(c, wx + (-70 if i == 0 else 90 if i == 1 else -120), 1520 + 15 * i)))
    bolas.append(obj(c, f"bola{i}", "bolinha", wx, wy, 0.9, lay="frente", cor=cor, acoes=[dict(em=round(t_, 2), faz="move", para=para, dur=0.6, curva="entra", som=None)]))
rabo = obj(c, "rabo", "rabo_gato", 455, 1040, 1.0, lay="fundo")
fundo = [arvore(c, rot=4.0, acoes=balanca(T2I, T3I, 1.0, 7.0, 0.5)), olhos(c), rabo] + presentes(c)
pp = pipo(c, olhar="cima", sobrancelha=1.1, boca="o", acoes=[dict(em=T2I + 0.9, faz="pula", altura=0.012, som=None), dict(em=T2I + 2.0, faz="squash", dur=0.3)], **ABRACA)
tx = [T(m.cam(1.45, 0.35, 0.55), "t_13", {"en": "ALMOST 1 IN 3 CAT OWNERS", "pt": "QUASE 1 EM 3 DONOS DE GATO"}, round(T2I + 0.25, 2), sy=0.17, tam=50)]
m.cena(T2I, c, "T2 Almost one in three cat owners say theirs gets climbed. (zoom na arvore: rabo listrado saindo dos galhos, bolinhas caem, Pipo segura o tronco)",
       fundo=fundo, personagem=[pp], frente=bolas, textos=tx, lugar=LUG,
       acoes=[dict(em=T2I, faz="zoom", para=1.6, dur=round(T3I - T2I, 2)), dict(em=T2I, faz="pan", para=[0.32, 0.55], dur=round(T3I - T2I, 2))])

# ------------------------------------------------------------------ T3: revela a gata; Pipo estoura
c = m.cam(1.5, 0.35, 0.52)
t_tall = tw(2, "tallest")


def gata(c, em=None, expr="desconfiado", pose="parado", olhar="camera", acoes=None, wx=CAT[0], wy=CAT[1]):
    sx, sy = at(c, wx, wy)
    return m._reg(dict(id="gata", tipo="bicho", especie="gato", x=c.mundo(sx, sy)[0], y=round(wy / PY - 208 * 0.62 / PY, 4), escala=0.62,
                       expressao=expr, pose=pose, olhar=olhar, camada="meio", acoes=acoes or []), plano="personagem", ancorado=True)


seta = dict(id="seta_altura", tipo="seta", x=0.5, y=0.5, vetor=[0, -700], curva=0.0, progresso=0.0, cor="#FFD23F", camada="topo",
            acoes=[dict(em=t_tall, faz="muda", prop="progresso", para=1.0, dur=0.6)])
seta["x"], seta["y"] = round(590 / PX, 4), round(1460 / PY, 4)
m._reg(seta, plano="frente", parede=True, sx=0.55, sy=0.6, wy=1115)
fundo = [arvore(c, rot=3.0, acoes=balanca(T3I, T4I, 2.0, 10.0, 0.6))] + presentes(c)
g = gata(c, acoes=[dict(em=T3I, faz="entra", jeito="pop", som=None), dict(em=t_tall, faz="expressao", para="feliz")])
galho = obj(c, "galhos_gata", "galhos_frente", CAT[0] + 5, CAT[1] + 12, 0.9, lay="fundo")
d3 = dono(c, pose="maos_na_cabeca", expr="surpreso", wx=795)
cx_chao = obj(c, "caixa_chao", "caixa_enfeites", 905, 1625, 0.55, lay="frente", rot=-24, sombra=True)
pp = pipo(c, olhar="cima", sobrancelha=1.1, boca="o", acoes=[dict(em=t_tall, faz="estoura")], **ABRACA)
c_fim = m.cam(1.0, 0.5, 0.5)
tx = [T(c_fim, "t_alto", {"en": "TALLEST NEW THING", "pt": "A COISA NOVA MAIS ALTA"}, t_tall, tam=60, som=None)]
m.cena(T3I, c, "T3 But to her, it's not a toy. It's the tallest new thing around. (camera abre: a gata sentada no topo, orgulhosa; a arvore inclina; seta de altura; dono com as maos na cabeca; Pipo estoura em pipoca no 'tallest')",
       fundo=fundo + [g, galho, seta], personagem=[d3], frente=[cx_chao, pp], textos=tx, lugar=LUG,
       acoes=[dict(em=T3I, faz="zoom", para=1.0, dur=1.8), dict(em=T3I, faz="pan", para=[0.5, 0.5], dur=1.8)])

# ------------------------------------------------------------------ T4: visao da gata, do alto
c = m.cam(1.1, 0.5, 0.48)
cima = obj(c, "sala_de_cima", "sala_de_cima", 540, 960, 1.0)
d4 = dono(c, wx=700, wy=1330, pose="mao_na_cintura", expr="feliz", olhar="cima", esc=D.escala_motor(0.72, "frente", "humano"),
          acoes=[dict(em=T4I + 1.3, faz="expressao", para="desconfiado"), dict(em=T4I + 2.2, faz="expressao", para="gargalhada")])
patas = obj(c, "patas", "patas_galho", 540, 1710, 0.95, lay="frente")
m.cena(T4I, c, "T4 Vets say up high, cats see everything and feel safe. (ponto de vista da gata no topo: a sala vista do alto, sofa, presentes e o dono pequeno olhando para cima; patinhas e galhos em primeiro plano)",
       fundo=[cima], personagem=[d4], frente=[patas], textos=[T(c, "t_alt", {"en": "HEIGHT = SAFE", "pt": "ALTURA = SEGURANÇA"}, T4I + 0.25, tam=70)], lugar=LUG,
       acoes=[dict(em=T4I, faz="pan", para=[0.5, 0.52], dur=round(T5I - T4I, 2))], frente_cenario=False)
m.cenas[-1]["frente"] = False

# ------------------------------------------------------------------ T5a: o dono oferece o sofa; a gata ignora
c = m.cam(1.3, 0.5, 0.5)
fundo = [arvore(c, rot=4.0), None] + presentes(c)
g = gata(c, expr="feliz", olhar="dir", acoes=[dict(em=tw(4, "couch"), faz="muda", prop="olhar", para="camera", dur=0.2), dict(em=tw(4, "top") - 0.1, faz="pula", altura=0.012, som=None)])
fundo = [fundo[0], g, obj(c, "galhos_gata", "galhos_frente", CAT[0] + 5, CAT[1] + 12, 0.9)] + presentes(c)
d5 = dono(c, pose="apontando", expr="neutro", olhar="esq", aponta_para=[-1.0, 0.5], acoes=[dict(em=tw(4, "It's"), faz="expressao", para="envergonhado")])
pp = pipo(c, forma="pipoca", olhar="cima", sobrancelha=0.5, boca="reta", **ABRACA)
m.cena(T5I, c, "T5 So the best seat isn't the couch. It's the top. (dono aponta o sofa, a gata continua no topo ao lado da estrela; Pipo pipoca segurando o tronco)",
       fundo=fundo, personagem=[d5], frente=[pp], textos=[T(c, "t_best", {"en": "BEST SEAT IN THE HOUSE", "pt": "MELHOR LUGAR DA CASA"}, T5I + 0.25, tam=58)], lugar=LUG)

# ------------------------------------------------------------------ T5b: ela vigia a vista
c = m.cam(1.5, 0.42, 0.52)
g = gata(c, expr="desconfiado", olhar="esq", acoes=[dict(em=tw(5, "guarding") - 0.05, faz="muda", prop="olhar", para="dir", dur=0.2), dict(em=tw(5, "view"), faz="expressao", para="feliz")])
d6 = dono(c, expr="neutro", olhar="esq", acoes=[dict(em=tw(5, "guarding"), faz="expressao", para="feliz")], wx=640)
pp = pipo(c, forma="pipoca", olhar="cima", sobrancelha=0.4, boca="reta", **ABRACA)
m.cena(T6I, c, "T5 She's not wrecking Christmas. She's guarding the view. (mais perto: a gata no topo vigiando a sala, dono sorri)",
       fundo=[arvore(c, rot=4.0), g, obj(c, "galhos_gata", "galhos_frente", CAT[0] + 5, CAT[1] + 12, 0.9)] + presentes(c),
       personagem=[d6], frente=[pp], lugar=LUG, acoes=[dict(em=T6I, faz="zoom", para=1.62, dur=round(T7I - T6I, 2))])

# ------------------------------------------------------------------ T5c: volta ao enquadramento do quadro 0
c = m.cam(1.3, 0.5, 0.5)
t_why = tw(5, "why")
fundo = [arvore(c, rot=5.0), olhos(c)] + presentes(c)
pers = [dono(c, caixa=True, boca="o")]
pp = pipo(c, forma="pipoca", olhar="cima", sobrancelha=0.4, boca="triste", acoes=[dict(em=T7I + 0.1, faz="muda", prop="pose", para="em_pe", dur=0.15), dict(em=t_why - 0.15, faz="gira", para=-12, dur=0.3)], **ABRACA)
m.cena(T7I, c, "T5 And that's why (mesmo enquadramento do T1: gata sumiu entre os galhos, ficam os olhinhos verdes; dono de novo com a caixa; Pipo desiste, solta o tronco e inclina a cabeca para o topo; pergunta)",
       fundo=fundo, personagem=pers, frente=[caixa(c), pp], textos=[T(c, "t_final", {"en": "Is yours up there too?", "pt": "O seu também sobe?"}, T7I + 0.02, tam=60)], lugar=LUG)

for x in m.cenas:
    x["brilho"] = 0.84
# ------------------------------------------------------------------ monta
A = "assets/sfx/"
W_ = A + "air-whoosh/whoosh_1passada.ogg"
S2 = A + "100-cc0-sfx-2/sfx100v2_"
sfx = [[W_, 0.0, 0.25], [S2 + "wood_02.ogg", 1.2, 0.35]]
sfx += [[W_, round(t - 0.12, 2), 0.2] for t in (T2I, T3I, T4I, T5I, T7I)]
sfx += [[S2 + "glass_02.ogg", round(T2I + 0.9, 2), 0.25], [S2 + "glass_04.ogg", round(T2I + 1.7, 2), 0.25], [S2 + "glass_02.ogg", round(T2I + 2.5, 2), 0.25],
        [S2 + "wood_03.ogg", round(T3I + 0.3, 2), 0.35], [A + "pop-sounds/pop3.ogg", t_tall, 0.45],
        [A + "80-cc0-creature-sfx/snore.ogg", round(T4I + 0.9, 2), 0.12], [A + "80-cc0-creature-sfx/cute_03.ogg", round(t_why + 0.05, 2), 0.3]]
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1)
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), "cenas", [x["em"] for x in m.cenas])

# 10/12 (Diretor): estilo papel_recortado (rodar após gerar o cenas.json)
import json as _j, os as _o
_p=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'cenas.json');_d=_j.load(open(_p));_d['estilo']='papel_recortado'
for _c in _d['cenas']:
    if _c.get('lugar','').lower().startswith('sala') and not _c['lugar'].startswith('sala:'): _c['lugar']='sala: '+_c['lugar']
_j.dump(_d,open(_p,'w'),ensure_ascii=False)
# 10/12 correção do QA-Claude: árvore mais inclinada no gancho/loop e Pipo junto do tronco
_p=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),'cenas.json');_d=_j.load(open(_p))
for _i,_c in enumerate(_d['cenas']):
    for _e in _c['elementos']:
        if _e['id']=='pipo': _e['x']=0.36
        if _i in (0,len(_d['cenas'])-1):
            if _e['id']=='arvore':
                _e['rot']=11.0
                for _a in _e.get('acoes',[]):
                    if _a.get('faz')=='gira': _a['para']=_a['para']+6
            if _e['id']=='olhos_verdes': _e['x']=0.353
_j.dump(_d,open(_p,'w'),ensure_ascii=False)
