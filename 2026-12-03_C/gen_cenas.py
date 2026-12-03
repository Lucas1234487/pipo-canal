"""Gera cenas.json do ep028 (C, "e se o oxigênio sumisse") com o MOLDE do pilar C: UM quarto à noite (lugar `quarto_noite`) do começo ao fim.
Copiado do gen_cenas.py de 2026-12-02_C: trocam o lugar, os objetos (kit2d/oxigenio.py), os textos e os tempos. Posições em px de MUNDO (1080x1920; y = apoio).
Rodar com PIPO_ESTILO=classico (experimento E4)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.C import Molde

WORK = HERE
TM = json.load(open(f"{WORK}/timing.json"))
m = Molde("quarto_noite", TM)
tw, lin = m.tw, m.lin
PX, PY = 1080.0, 1920.0


def at(c, wx, wy):
    return 0.5 + (wx / PX - c.cx) * c.z, 0.5 + (wy / PY - c.cy) * c.z


def O(c, id, tipo, wx, wy, s=1.0, **kw):
    sx, sy = at(c, wx, wy)
    return m.obj(c, id, tipo, sx, sy, s * c.z, **kw)


def T(c, id, s, sx, sy, em, **kw):
    return m.texto(c, id, s, sx, sy, em, **kw)


def fixo(c, id, s, sx, sy, **kw):
    """Texto já na tela desde o 1º quadro da cena (sem animação de entrada): quadro 0 e loop."""
    t = m.texto(c, id, s, sx, sy, 0.0, som=None, **kw)
    t["acoes"] = []
    return t


def homem(c, wx, wy=1500, s=1.1, expr="neutro", acoes=None, **kw):
    d = dict(idade="adulto", cabelo="curto", cabelo_cor="preto", pele="morena", roupa="#2F8F5B", calca="#5B6AA8", sapato="#E8E0D0",
             expressao=expr, olhar="camera")
    d.update(kw)
    sx, sy = at(c, wx, wy)
    return m.humano(c, "homem", sx, sy, s * c.z, acoes=acoes or [], **d)


def pipo(c, wx, wy=1080, s=0.36, acoes=None, forma=None, olhar="esq", sobre="criado", **kw):
    sx, sy = at(c, wx, wy)
    return m.pipo(c, sx, sy, s * c.z, acoes=acoes, forma=forma, olhar=olhar, sobre=sobre, **kw)


HX, PIPX = 420, 835
TIT = "NÃO É O PULMÃO"


def quadro_loop(em, liga, final=False):
    """Quadro 0 e último quadro: MESMO enquadramento, mesma pose, chão inteiro."""
    c = m.cam(1.0, 0.5, 0.5)
    if not final:
        ac = [dict(em=tw(0, "oxigênio"), faz="soco", forca=0.07), dict(em=tw(0, "sumir"), faz="treme", dur=0.4, forca=6)]
        h = homem(c, HX, expr="surpreso", pose="maos_nas_orelhas", acoes=ac)
        p = pipo(c, PIPX, acoes=[dict(em=0.5, faz="olha", para="esq"), dict(em=tw(0, "sumir"), faz="pula", altura=22)])
        textos = [fixo(c, "t1", TIT, 0.5, 0.125, tam=74)]
    else:
        t_p = tw(5, "porque")
        h = homem(c, HX, expr="neutro", pose="em_pe",
                  acoes=[dict(em=tw(5, "só"), faz="expressao", para="nervoso"), dict(em=t_p - 0.45, faz="pose", para="maos_nas_orelhas"),
                         dict(em=t_p - 0.3, faz="expressao", para="surpreso")])
        p = pipo(c, PIPX, acoes=[dict(em=tw(5, "ser"), faz="pula", altura=22)])
        textos = [fixo(c, "t1", TIT, 0.5, 0.125, tam=74),
                  T(c, "t2", "ACREDITOU NO VÍDEO?", 0.5, 0.215, tw(5, "Torça"), tam=62, cor="#FFFFFF", sai=22.0, som="pop2")]
    m.cena(em, c, liga, [], [h, p], textos=textos)


# ---------- S0: QUADRO 0
quadro_loop(0, "Se o oxigênio sumir: homem no quarto à noite, assustado, mãos nas orelhas; a Pipo no criado olha")

# ---------- S0b: o pulmão não é o problema
c = m.cam(1.2, 0.48, 0.5)
t_pul = tw(0, "pulmão")
m.cena(tw(0, "seu"), c, "seu problema não é o pulmão: pulmões desenhados na parede levam um X", [
    O(c, "pul", "pulmoes", 775, 690, 0.95, parede=True, flutua="desenho de pulmões imaginado, na parede", xis=0.0,
      acoes=[dict(em=tw(0, "problema"), faz="entra", jeito="pop", som="pop2"),
             dict(em=t_pul, faz="muda", prop="xis", para=1.0, dur=0.35, som="carimbo", volume=0.35)])],
    [homem(c, 370, expr="nervoso", pose="maos_nas_orelhas", acoes=[dict(em=t_pul, faz="expressao", para="surpreso")]),
     pipo(c, 850, acoes=[dict(em=t_pul, faz="pula", altura=20)])],
    textos=[fixo(c, "t1", TIT, 0.5, 0.125, tam=74)])


# ---------- S1a / S1b: prende o ar, cronômetro 5-4-3
def s1(em, z, cx, cy, v0, v1, t0, dur, liga, txt, expr, pip_ac, crx=665, crs=0.78):
    c = m.cam(z, cx, cy)
    m.cena(em, c, liga, [
        O(c, "cro", "cronometro", crx, 660, crs, parede=True, valor=v0, flutua="cronômetro grande pendurado na parede",
          acoes=[dict(em=t0, faz="muda", prop="valor", para=v1, dur=dur, curva="linear"), dict(em=t0, faz="squash"),
                 dict(em=t0 + dur * 0.5, faz="pula", altura=20, som="tique", volume=0.35)])],
        [homem(c, 330, expr=expr, bochecha_cheia=True, acoes=[dict(em=t0 + 0.55, faz="soco", forca=0.05)]),
         pipo(c, 650, wy=1108, s=0.34, sobre="cama", acoes=pip_ac)],
        textos=[T(c, "t1", txt, 0.5, 0.125, t0, tam=64, som="pop")])


s1(lin(1), 1.4, 0.43, 0.48, 5.0, 4.0, lin(1) + 0.05, 1.45, "Cinco segundos sem ar: ele de bochecha cheia, cronômetro 5-4-3 na parede", "5 SEGUNDOS SEM AR", "neutro",
   [dict(em=tw(1, "segundos"), faz="pula", altura=18)])
s1(tw(1, "tranquilo"), 1.6, 0.43, 0.50, 4.0, 2.6, tw(1, "tranquilo"), 1.2, "tranquilo: ele calmo, prendendo o ar", "TRANQUILO", "feliz",
   [dict(em=tw(1, "tranquilo") + 0.2, faz="treme", dur=0.6, forca=5)], crx=630, crs=0.68)

# ---------- S1c: quem reclama é o ouvido
c = m.cam(1.8, 0.40, 0.50)
t_ouv = tw(1, "ouvido")
m.cena(tw(1, "Quem"), c, "Quem reclama é o ouvido: close, mãos nas orelhas, ondas apertando; a Pipo imita", [], [
    homem(c, HX, expr="neutro", pose="maos_nas_orelhas", acoes=[dict(em=t_ouv, faz="expressao", para="nervoso"), dict(em=t_ouv, faz="soco", forca=0.07),
                                                              dict(em=t_ouv, faz="treme", dur=0.4, forca=5)]),
    pipo(c, 640, wy=1108, s=0.27, sobre="cama", acoes=[dict(em=t_ouv, faz="treme", dur=0.6, forca=5)])],
    frente=[O(c, "ond", "ondas_ouvido", HX, 880, 0.82, parede=True, vao=330, u=0.0, flutua="ondas de pressão nas orelhas", permite_sobre_rosto=True,
              acoes=[dict(em=tw(1, "reclama"), faz="muda", prop="u", para=1.0, dur=0.3, som="slide", volume=0.25)]),
            O(c, "ond2", "ondas_ouvido", 640, 995, 0.4, parede=True, vao=150, u=0.0, flutua="ondas de pressão nos lados da Pipo",
              acoes=[dict(em=t_ouv, faz="muda", prop="u", para=1.0, dur=0.3)])],
    textos=[T(c, "t1", "É O OUVIDO!", 0.5, 0.125, t_ouv - 0.1, tam=76, som="pop2")])

# ---------- S2a: o ar perde um quinto da pressão
c = m.cam(1.05, 0.5, 0.5)
t_q = tw(2, "quinto")
m.cena(lin(2), c, "o ar perde um quinto da pressão: manômetro desenhado perde 1 de 5 gomos; a garrafa fechada no criado estufa", [
    O(c, "man", "manometro_5", 720, 610, 0.82, parede=True, cai=0.0, flutua="manômetro pendurado na parede",
      acoes=[dict(em=lin(2), faz="entra", jeito="pop", som="pop2"), dict(em=t_q, faz="muda", prop="cai", para=1.0, dur=0.7, som="queda", volume=0.3)])],
    [homem(c, 300, s=1.05, expr="neutro", olhar="dir", acoes=[dict(em=t_q + 0.1, faz="expressao", para="surpreso"), dict(em=tw(2, "pressão"), faz="pose", para="maos_nas_orelhas")]),
     pipo(c, 955, s=0.30, acoes=[dict(em=t_q, faz="pula", altura=18)])],
    frente=[O(c, "gar", "garrafa_pet", 805, 1085, 0.9, plano="frente", sobre="criado", estufa=0.0,
              acoes=[dict(em=t_q, faz="muda", prop="estufa", para=1.0, dur=0.9), dict(em=tw(2, "pressão"), faz="treme", dur=0.4, forca=5)])],
    textos=[T(c, "t1", "-1/5 DE PRESSÃO", 0.5, 0.125, t_q, tam=70, som="pop")])

# ---------- S2b: tipo avião de repente
c = m.cam(1.2, 0.54, 0.43)
t_av = tw(2, "tipo")
m.cena(t_av, c, "tipo avião de repente: um avião sobe do lado de fora da janela e ele olha, mãos nas orelhas", [
    O(c, "av", "aviao_janela", 800, 430, 1.0, parede=True, larg=292, alt=332, u=0.05, vaso=[-100, 186], flutua="avião voando, visto pela janela",
      acoes=[dict(em=t_av, faz="muda", prop="u", para=1.0, dur=1.4, curva="linear", som="whoosh", volume=0.35)])],
    [homem(c, 370, wy=1420, s=0.98, expr="surpreso", olhar="dir", pose="maos_nas_orelhas", acoes=[dict(em=tw(2, "repente"), faz="treme", dur=0.5, forca=6)]),
     pipo(c, 860, s=0.32, acoes=[dict(em=tw(2, "avião"), faz="pula", altura=18)])],
    textos=[T(c, "t1", "-1/5 DE PRESSÃO", 0.5, 0.103, 0.0, tam=56, som=None)])

# ---------- S3a: deve tampar, não explodir
c = m.cam(1.1, 0.5, 0.5)
t_nao = tw(3, "não")
m.cena(lin(3), c, "Deve tampar, não explodir: orelha desenhada grande, EXPLODE? riscado com X", [
    O(c, "balore", "balao_pens", 745, 690, 0.72, parede=True, largura=700, altura=640, flutua="balão de pensamento desenhado", acoes=[dict(em=lin(3), faz="entra", jeito="pop")]),
    O(c, "ore", "orelha_grande", 745, 690, 0.80, parede=True, xis=0.0, flutua="desenho de orelha em destaque na parede",
      acoes=[dict(em=lin(3), faz="entra", jeito="pop", som="pop2"), dict(em=tw(3, "tampar"), faz="squash"),
             dict(em=t_nao - 0.12, faz="muda", prop="xis", para=1.0, dur=0.2, som="carimbo", volume=0.35)])],
    [homem(c, 300, s=1.05, expr="nervoso", olhar="dir", acoes=[dict(em=t_nao + 0.1, faz="expressao", para="feliz")]),
     pipo(c, 870, acoes=[dict(em=tw(3, "tampar"), faz="pula", altura=14)])],
    textos=[T(c, "t1", "EXPLODE?", 0.5, 0.125, lin(3) + 0.05, tam=80, som="pop")])

# ---------- S3b: boceja e destampa
c = m.cam(1.6, 0.42, 0.51)
t_exp = tw(3, "explodir")
T_PLOC = round(t_exp + 0.55, 2)
m.cena(t_exp, c, "ele boceja e destampa: PLOC (a Pipo ainda não estoura)", [], [
    homem(c, HX, expr="surpreso", palpebra=0.9, acoes=[dict(em=T_PLOC, faz="palpebra", para=0.3), dict(em=T_PLOC, faz="expressao", para="feliz"), dict(em=T_PLOC, faz="soco", forca=0.07)]),
    pipo(c, 665, wy=1108, s=0.28, sobre="cama", acoes=[dict(em=T_PLOC, faz="pula", altura=20)])],
    textos=[T(c, "t1", "NÃO EXPLODE", 0.5, 0.125, t_exp, tam=70, som=None),
            T(c, "t2", "PLOC!", 0.76, 0.30, T_PLOC, tam=84, cor="#FFFFFF", som=None)])

# ---------- S4a: se sumir até o oxigênio das pedras
c = m.cam(1.0, 0.5, 0.5)
t_se = tw(4, "sumir"); t_ped = tw(4, "pedras")
m.cena(lin(4), c, "até o oxigênio das pedras: uma pedra no chão do quarto solta bolinhas de O que vão embora", [], [
    homem(c, 330, s=1.05, expr="neutro", olhar="dir", acoes=[dict(em=t_se, faz="expressao", para="nervoso"), dict(em=t_ped, faz="expressao", para="surpreso")]),
    pipo(c, PIPX, acoes=[dict(em=t_se, faz="pula", altura=14), dict(em=t_ped, faz="treme", dur=0.6, forca=4)])],
    frente=[O(c, "ped", "pedra_o", 760, 1510, 1.25, plano="frente", u=0.0,
              acoes=[dict(em=t_se - 0.1, faz="entra", jeito="pop", som="pop2"), dict(em=tw(4, "oxigênio"), faz="muda", prop="u", para=1.0, dur=1.2, som="slide", volume=0.25)])],
    textos=[T(c, "t1", "E NAS PEDRAS?", 0.5, 0.125, t_se, tam=70, som="pop")])

# ---------- S4b: ESTOURO, o chão vai junto
c = m.cam(1.0, 0.5, 0.5)
t_ch = tw(4, "chão")
m.cena(t_ch - 0.04, c, "aí o chão vai junto: o piso racha, a cama tomba, ele fica agarrado na borda com as pernas penduradas e a Pipo estoura", [
    O(c, "rac", "chao_racha", 640, 1380, 1.0, parede=True, u=0.15, flutua="o piso do quarto se desfazendo",
      acoes=[dict(em=t_ch, faz="muda", prop="u", para=1.0, dur=0.7, curva="rapido")]),
    O(c, "agar", "homem_agarrado", 520, 1090, 1.0, parede=True, flutua="o chão cede: ele se segura na borda da cama tombada",
      acoes=[dict(em=t_ch, faz="treme", dur=1.0, forca=7)])],
    [pipo(c, PIPX + 40, forma="pipoca", s=0.40, acoes=[dict(em=t_ch, faz="estoura", som="estouro", volume=1.0), dict(em=t_ch + 0.45, faz="pula", altura=30)])],
    textos=[T(c, "t1", "E O CHÃO?", 0.5, 0.125, t_ch, tam=96, som="pop2")],
    paleta="tomate", sem_cama=True,
    acoes=[dict(em=t_ch, faz="flash", dur=0.22), dict(em=t_ch, faz="soco", forca=0.07), dict(em=t_ch, faz="treme", dur=0.7, forca=14)])

# ---------- S5a: quase metade dele é oxigênio
c = m.cam(1.0, 0.5, 0.5)
t_met = tw(5, "metade"); t_ox = tw(5, "oxigênio")
PISO = 840
m.L["superficies"]["piso_corte"] = PISO      # linha do piso no corte
m.cena(lin(5), c, "Quase metade dele é oxigênio: corte aberto abaixo do piso, rocha irregular com ~46% dos grãos marcados O", [], [
    homem(c, 270, wy=PISO, s=0.65, sobre="piso_corte", expr="surpreso", olhar="dir", acoes=[dict(em=t_ox, faz="expressao", para="nervoso"), dict(em=t_ox, faz="pula", altura=16)]),
    pipo(c, 790, wy=PISO, s=0.30, forma="pipoca", sobre="piso_corte", acoes=[dict(em=t_met, faz="olha", para="esq"), dict(em=t_ox, faz="treme", dur=0.5, forca=5)])],
    frente=[O(c, "cor", "corte_chao", 540, PISO, 1.0, parede=True, u=0.0, camada="meio", flutua="corte do chão (diagrama), ocupa a parte de baixo do quadro",
              acoes=[dict(em=t_met, faz="muda", prop="u", para=1.0, dur=1.2, curva="linear", som="tique", volume=0.35)])],
    textos=[T(c, "t1", "O CHÃO POR DENTRO", 0.5, 0.105, lin(5), tam=62, som="pop"),
            T(c, "t2", "QUASE METADE É OXIGÊNIO", 0.5, 0.165, t_met, tam=56, cor="#FFFFFF", som=None)])

# ---------- S5b: LOOP (mesmo enquadramento do quadro 0)
quadro_loop(tw(5, "Torça") - 0.05, "Torça pra ser só o do ar, porque: o quarto volta inteiro e ele leva as mãos às orelhas (emenda no quadro 0)", final=True)

# o corte é desenhado primeiro (atrás de quem está de pé no piso)
_e = m.cenas[-2]["elementos"]
_c = next(x for x in _e if x["id"] == "cor"); _c["camada"] = "meio"; _e.remove(_c); _e.insert(0, _c)
m.valida()

t_sil = round(t_ch - 0.34, 2)
SF = "assets/sfx/100-cc0-sfx-2/"
sfx = [
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", round(tw(0, "seu") - 0.1, 2), 0.3],
    ["assets/sfx/3-pop-sounds/pop2.ogg", T_PLOC, 0.8],
    ["assets/sfx/memes/riser.ogg", round(t_ch - 1.9, 2), 0.25],
    ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", round(t_ch - 0.04, 2), 0.9],
    ["assets/sfx/pop-effect-sounds/p_4.ogg", round(t_ch - 0.04, 2), 1.2],
    ["assets/sfx/memes/dundun.ogg", tw(5, "oxigênio"), 0.18],
]
CFG = m.monta(sfx=sfx, musica="misterio", silencios=[[t_sil, round(t_ch - 0.02, 2)]])
m.salva(CFG, WORK)
print("cenas:", len(m.cenas))
