"""cenas.json do 2026-12-12_M (amigo secreto), papel_recortado, sala 'verao'. Derivado de decupagem.json (T1..T11, reancorado).
Posicoes em px de MUNDO; Pipo no posto fixo em fracao de TELA."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/claude/pipo-canal"
sys.path += [os.path.join(REPO, "kit2d"), os.path.join(REPO, "kit")]
from moldes import C as MC
from moldes.C import Molde
import decupagem as D
from elenco import ELENCO
from estilos import papel_natal as PN

TM = json.load(open(f"{HERE}/timing.json"))
DEC = json.load(open(f"{HERE}/decupagem.json"))
T = DEC["trechos"]
MC.LUGARES["sala_amigo"] = dict(cenario="sala", luz="dia", paleta="pessego", extras={}, chao_y=1400,
                                descricao="sala: verao", superficies={"piso": 0})
m = Molde("sala_amigo", TM)
m.BASE.update({k: v[1] for k, v in PN.BASE_SOMBRA.items()})
LUG = "sala: verao (sala de papel: janela de ceu azul com sol, lareira apagada com meias, festao, tapete)"

ESC = {k: D.escala_motor(e, p, "humano") for k, (e, p) in dict(tia=(1.0, "frente"), tio=(1.0, "meio"), vovo=(0.92, "meio"), crianca=(0.62, "frente")).items()}
ESC["tio"] = round(ESC["tia"] * 0.9, 4)      # o tio vira orador no T11: quase a mesma altura da tia nos dois lugares
ESC["vovo"] = round(ESC["tia"] * 0.80, 4)
ESC["crianca"] = round(ESC["tia"] * 0.66, 4)
LOOK = {}
for k, p in dict(tia="tia_do_zap", tio="tiozao_do_churrasco", vovo="vovo_turbo", crianca="crianca_terrivel").items():
    LOOK[k] = {a: b for a, b in ELENCO[p].items() if a not in ("segura", "olhar", "pose", "expressao")}
POS = dict(tia=(570, 1590), tio=(320, 1390), vovo=(825, 1400), crianca=(800, 1625))


def at(c, wx, wy):
    return 0.5 + (wx / 1080 - c.cx) * c.z, 0.5 + (wy / 1920 - c.cy) * c.z


def hum(c, who, pose="em_pe", expr="feliz", olhar="camera", pos=None, acoes=None, **kw):
    sx, sy = at(c, *(pos or POS[who]))
    return m.humano(c, who, sx, sy, ESC[who] * c.z, acoes=acoes or [], sobre="piso", pose=pose, expressao=expr, olhar=olhar,
                    permite_sobre_rosto=True, **dict(LOOK[who], **kw))


def obj(c, id, tipo, wx, wy, e, lay="frente", acoes=None, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, e * c.z, acoes=acoes or [], plano=lay, parede=True, flutua="na mao / pendurado", sombra=False, **kw)


def local(who, dx, dy, pos=None):
    """ponto local do humano (origem = meio do corpo) -> mundo."""
    px, py = pos or POS[who]
    e = ESC[who]
    return px + dx * e, py - (338 - dy) * e


def gift(c, who, dx, dy, pos=None, cor="#C8323C", laco="#F2C14E", e=0.8, acoes=None, id="presente"):
    wx, wy = local(who, dx, dy, pos)
    return obj(c, id, "presente_papel", wx, wy, e, cor=cor, cor_laco=laco, acoes=acoes, permite_sobre_rosto=False)


def respira(t0, t1, per=1.1, f=0.45):
    return [dict(em=round(t0 + 0.15 + i * per, 2), faz="squash", dur=f) for i in range(int((t1 - t0 - 0.2) / per) + 1)]


def dorme(c, who, t0, t1, forte=False, pos=None, **kw):
    return hum(c, who, "em_pe", "cansado", "baixo", pos=pos, rot=-11, palpebra=0.92, boca="o" if forte else "reta",
               acoes=respira(t0, t1, 0.75 if forte else 1.15), **kw)


def zzz(c, t, wx=455, wy=960):
    sx, sy = at(c, wx, wy)
    a = m.texto(c, "zzz", {"en": "Zzz", "pt": "Zzz"}, sx, sy, t, tam=60, cor="#FFFFFF", extra={"fundo": "#1F3A6B"}, som=None)
    x, y = a["x"], a["y"]
    a["acoes"] += [dict(em=round(t + 0.5, 2), faz="move", para=[round(x + 0.02, 4), round(y - 0.025, 4)], dur=1.2)]
    return a


def pipo(c, forma=None, olhar="dir", acoes=None, dy=0.0, **kw):
    kw.setdefault("sombra_larg", 2.0)
    return m.pipo(c, 0.14, 0.91 + dy, D.escala_motor(0.30, "frente", "pipo") * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre="piso", **kw)


def pulos(t0, t1, per=0.6, alt=0.01):
    return [dict(em=round(t0 + i * per, 2), faz="pula", altura=alt, som=None) for i in range(max(1, int((t1 - t0) / per)))]


def pilula(c, tr, i, k=0, tam=66, sy=0.14, sx=0.5, fundo="#C8322B"):
    x = tr["texto_tela"][k]
    return m.texto(c, f"t{i}_{k}", x["texto"], sx, sy, round(tr["inicio"] + x["em"], 2), tam=tam, cor="#FFFFFF", extra={"fundo": fundo}, som=None)


def arvore(c):
    return obj(c, "arvore", "arvore_papel", 975, 1310, 0.95, lay="fundo")


PIPO_POP = dict(forma="pipoca")
for i, tr in enumerate(T, 1):
    a, b = tr["inicio"], tr["fim"]
    cm = tr["camera"]
    c = m.cam(cm["de"]["zoom"], cm["de"]["x"], cm["de"]["y"])
    fundo, pers, frente, tx = [arvore(c)], [], [], []
    tio = lambda forte=False: dorme(c, "tio", a, b, forte)
    kid = lambda pose="em_pe", expr="feliz", olhar="esq", **kw: hum(c, "crianca", pose, expr, olhar, **kw)
    vo = lambda pose="em_pe", expr="feliz", olhar="esq", **kw: hum(c, "vovo", pose, expr, olhar, **kw)
    if i == 1:
        pers = [vo(), tio(), hum(c, "tia", expr="surpreso", boca="o", sobrancelha=1.0, mao_d=[48, 20], mao_e=[-48, 20],
                acoes=[dict(em=0.9, faz="pula", altura=0.012, som=None), dict(em=1.9, faz="squash", dur=0.3)]), kid()]
        frente = [gift(c, "tia", 0, 55, e=0.95), pipo(c, sobrancelha=1.1, boca="o", acoes=[dict(em=0.5, faz="pula", altura=0.014, som=None)])]
        tx = [pilula(c, tr, i, 0), zzz(c, 0.3)]
    elif i == 2:
        fx, fy = 540, 800
        fundo += [obj(c, "varal", "varal_papel", fx, fy, 1.0, lay="fundo", acoes=[dict(em=round(a + 0.1, 2), faz="entra", jeito="cai")])]
        pers = [vo(), tio(), hum(c, "tia", "apontando", "feliz", mao_d=[130, -110], mao_e=[-105, -110], vai_e=[34, 0, 2.2]), kid()]
        frente = [gift(c, "tia", 135, -100), pipo(c, olhar="camera", acoes=[dict(em=round(a + 0.2 + 0.3 * k, 2), faz="gira", para=(-9 if k % 2 else 9), dur=0.25) for k in range(4)] + [dict(em=b - 0.2, faz="gira", para=0, dur=0.15)])]
        tx = [pilula(c, tr, i, 0, tam=76, fundo="#1F7A4D")]
    elif i == 3:
        pers = [vo(expr="surpreso", acoes=[dict(em=a + 0.3, faz="pula", altura=0.008, som=None)]), tio(),
                hum(c, "tia", "em_pe", "feliz", "dir", mao_d=[112, -105], mao_e=[-70, 20], acoes=pulos(a + 0.25, b, 0.7, 0.007)),
                kid(expr="surpreso", acoes=[dict(em=a + 0.55, faz="pula", altura=0.012, som=None)])]
        frente = [obj(c, "copo", "copo_colher_papel", *local("tia", 122, -75), 0.75), gift(c, "tia", -78, 55, e=0.72),
                  pipo(c, sobrancelha=1.1, boca="o", acoes=pulos(a + 0.3, b, 0.9, 0.022))]
    elif i == 4:
        pers = [vo(), tio(), hum(c, "tia", "apontando", "gargalhada", mao_d=[135, -90], vai_d=[10, 22, 1.4], mao_e=[-70, 20]), kid()]
        frente = [gift(c, "tia", -78, 55, e=0.72), pipo(c, boca="sorriso", acoes=pulos(a + 0.1, b, 0.35, 0.014))]
    elif i == 5:
        pers = [vo(), tio(), hum(c, "tia", "em_pe", "feliz", mao_d=[14, -112], mao_e=[-70, 20], boca="o", sobrancelha=1.1,
                acoes=[dict(em=a + 0.6, faz="squash", dur=0.3)]), kid(expr="surpreso")]
        frente = [gift(c, "tia", -78, 55, e=0.72), pipo(c, olhar="camera", aponta_para=[-0.55, -0.55], boca="reta",
                  acoes=[dict(em=a + 0.7, faz="pula", altura=0.01, som=None)])]
        tx = [pilula(c, tr, i, 0, tam=58, fundo="#1F3A6B")]
    elif i == 6:
        pers = [vo(expr="cansado", boca="o", palpebra=0.6, acoes=[dict(em=a + 1.1, faz="squash", dur=0.6)]), tio(True),
                hum(c, "tia", "em_pe", "cansado", mao_d=[85, -128], mao_e=[40, -115], rot=7, palpebra=0.75, boca="o", acoes=respira(a, b, 0.8, 0.4)), kid()]
        frente = [gift(c, "tia", -100, 60, e=0.65), pipo(c, olhar="camera", aponta_para=[0.15, -1.0], acoes=[dict(em=a + 1.1, faz="pula", altura=0.014, som=None)])]
        tx = [zzz(c, round(a + 0.2, 2))]
    elif i == 7:
        pers = [vo("bracos_cruzados", "bravo", "esq", acoes=[dict(em=a + 0.15, faz="treme", dur=0.5, forca=0.006)]), tio(),
                hum(c, "tia", "em_pe", "gargalhada", "dir", mao_d=[40, 40], mao_e=[-70, 20], acoes=pulos(a + 0.2, b, 0.45, 0.007)),
                kid("apontando", "gargalhada", "dir", aponta_para=[0.25, -1.0], acoes=pulos(a + 0.1, b, 0.5, 0.012))]
        frente = [gift(c, "tia", -78, 55, e=0.72), pipo(c, boca="o", sobrancelha=1.1, acoes=[dict(em=a + 0.8, faz="pula", altura=0.014, som=None)])]
        sx, sy = at(c, 800, 870)
        tx = [pilula(c, tr, i, 0, sx=sx, sy=sy, tam=58, fundo="#7A3FA0")]
    elif i == 8:
        pers = [vo("bracos_cruzados", "bravo", "camera"), tio(),
                hum(c, "tia", "em_pe", "gargalhada", "dir", mao_e=[-70, 20], acoes=[dict(em=round(a + 0.2 + 0.28 * k, 2), faz="gira", para=(-5 if k % 2 else 5), dur=0.22) for k in range(5)]),
                kid("apontando", "feliz", "esq", aponta_para=[-1.0, 0.05], acoes=pulos(a + 0.2, b, 0.5, 0.01))]
        frente = [gift(c, "tia", -78, 55, e=0.72), pipo(c, olhar="dir", boca="triste", sobrancelha=1.2, aponta_para=[-0.35, -1.0],
                  acoes=[dict(em=a + 0.5, faz="gira", para=-24, dur=0.3), dict(em=a + 0.8, faz="treme", dur=0.9, forca=0.008)])]
        tx = [pilula(c, tr, i, 0, sx=0.3, tam=70, fundo="#E8742C")]
    elif i == 9:
        t_pega = round(a + 0.9, 2)
        p0, p1 = POS["tia"], (535, 1590)
        s0, s1 = at(c, *p0), at(c, *p1)
        tia = hum(c, "tia", "em_pe", "feliz", "esq", mao_e=[-125, -20], mao_d=[50, 40])
        tia["acoes"] = [dict(em=round(a + 0.1, 2), faz="move", para=[round(tia["x"] - 35 / 1080, 4), tia["y"]], dur=0.8)]
        pers = [vo("comemorando", "feliz"), hum(c, "tio", "em_pe", "cansado", "baixo", palpebra=0.92, rot=-11, mao_d=[48, 20], mao_e=[-48, 20],
                acoes=[dict(em=t_pega, faz="muda", prop="rot", para=0, dur=0.12), dict(em=t_pega, faz="muda", prop="palpebra", para=0.0, dur=0.1),
                       dict(em=t_pega, faz="expressao", para="surpreso"), dict(em=t_pega, faz="olha", para="camera"), dict(em=t_pega, faz="pula", altura=0.025, som=None)]),
                tia, kid("comemorando", "gargalhada", acoes=pulos(t_pega, b, 0.45, 0.016))]
        g0 = gift(c, "tia", -78, 55, e=0.8)
        gx, gy = local("tio", 0, 55)
        sx, sy = at(c, gx, gy)
        wx, wy = c.mundo(sx, sy)
        g0["acoes"] = [dict(em=round(a + 0.25, 2), faz="move", para=[round(wx, 4), round(wy, 4)], dur=0.65)]
        frente = [obj(c, "confete", "confete_papel", 330, 930, 0.7, u=0.0, acoes=[dict(em=t_pega, faz="muda", prop="u", para=1.0, dur=1.1)]),
                  g0, pipo(c, sobrancelha=1.2, boca="o", acoes=[dict(em=t_pega, faz="estoura", som="estouro")])]
    elif i == 10:
        pers = [vo("comemorando", "feliz"), hum(c, "tio", "em_pe", "nervoso", "camera", mao_d=[48, 20], mao_e=[-48, 20], boca="o",
                acoes=[dict(em=a + 0.3, faz="treme", dur=1.2, forca=0.006)]),
                hum(c, "tia", "comemorando", "gargalhada", "esq", pos=(540, 1590), acoes=pulos(a + 0.1, b, 0.45, 0.009)), kid("comemorando", "gargalhada", acoes=pulos(a + 0.3, b, 0.55, 0.012))]
        frente = [gift(c, "tio", 0, 55), pipo(c, forma="pipoca", boca="sorriso", acoes=pulos(a + 0.1, b, 0.35, 0.016))]
        sx, sy = 0.52, 0.15
        x = tr["texto_tela"][0]
        tx = [m.texto(c, "t_vez", x["texto"], sx, sy, round(a + x["em"], 2), tam=70, cor="#FFFFFF", extra={"fundo": "#1F3A6B"}, jeito="pop", som=None)]
    else:
        TIO_C, TIA_L = POS["tia"], POS["tio"]
        ESC["tio"], ESC["tia"] = ESC["tia"], round(ESC["tia"] * 0.9, 4)   # QA: quem fala na frente nao pode ser menor que quem esta atras
        ronco = round(a + 1.7, 2)
        pers = [vo(), dorme(c, "tia", a + 0.9, b, pos=TIA_L),
                hum(c, "tio", "apontando", "surpreso", pos=TIO_C, boca="o", mao_d=[135, -100], vai_d=[8, 24, 1.3], mao_e=[-45, 30],
                    acoes=pulos(a + 0.2, b, 1.0, 0.008)), kid()]
        frente = [gift(c, "tio", -50, 62, pos=TIO_C, cor="#2B5FC0", laco="#3FA55F"),
                  pipo(c, forma="pipoca", olhar="camera", aponta_para=[0.5, -0.8],
                       acoes=[dict(em=ronco, faz="olha", para="camera"), dict(em=ronco, faz="squash", dur=0.55), dict(em=ronco + 0.65, faz="squash", dur=0.55),
                              dict(em=ronco, faz="sobrancelha", para=1.2), dict(em=a + 0.5, faz="gira", para=-8, dur=0.3)])]
        tx = [pilula(c, tr, i, 0, tam=50, fundo="#1F3A6B"), zzz(c, round(a + 1.0, 2), wx=((0.36 - 0.5) / c.z + c.cx) * 1080, wy=((0.40 - 0.5) / c.z + c.cy) * 1920)]
    d = float(b - a)
    c2 = m.cam(cm["para"]["zoom"], cm["para"]["x"], cm["para"]["y"])
    for e in tx:                # a pilula acompanha a camera (fica no mesmo ponto da tela)
        if e["id"] == "zzz":
            continue
        sx, sy = at(c, e["x"] * 1080, e["y"] * 1920)
        e["acoes"].append(dict(em=a, faz="move", para=[round(v, 4) for v in c2.mundo(sx, sy)], dur=round(d, 2)))
    m.cena(a, c, f"{tr['id']} {tr['fala']}", fundo=fundo, personagem=pers, frente=frente, textos=tx, lugar=LUG,
           acoes=[dict(em=a, faz="zoom", para=cm["para"]["zoom"], dur=round(d, 2)), dict(em=a, faz="pan", para=[cm["para"]["x"], cm["para"]["y"]], dur=round(d, 2))])

A = "assets/sfx/"
S = dict(entra=(A + "air-whoosh/whoosh_1passada.ogg", 0.2), papel=(A + "a-slide-pop-sound/slidepop_0.mp3", 0.25), ding=(A + "100-cc0-sfx-2/sfx100v2_glass_02.ogg", 0.3),
         risco=(A + "100-cc0-sfx-2/sfx100v2_switch_01.ogg", 0.3), boing=(A + "a-slide-pop-sound/slidepop_0.mp3", 0.2), pop=(A + "3-pop-sounds/pop2.ogg", 0.4),
         hmm_pipo=(A + "80-cc0-creature-sfx/cute_03.ogg", 0.3))
sfx = [[S[s["som"]][0], round(t["inicio"] + s["em"], 2), S[s["som"]][1]] for t in T for s in t["sfx"] if s["som"] != "pop"]
sfx.append([A + "80-cc0-creature-sfx/snore.ogg", 9.9, 0.12])
cfg = m.monta(sfx=sfx, musica=None, silencios=[], whoosh_nos_cortes=False, cauda=0.1, estilo="papel_recortado")
for e in m.valida(aviso=True) or []:
    print("VALIDA:", e)
m.salva(cfg, HERE)
print("cenas.json ok:", len(m.cenas), [x["em"] for x in m.cenas])
