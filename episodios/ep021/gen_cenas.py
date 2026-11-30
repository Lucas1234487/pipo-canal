"""Gera cenas.json do ep021 (M, promessa de ano novo funciona). Tempos vêm do timing.json; elementos de mesa e textos são posicionados em coordenadas de TELA
e convertidos para o mundo pela câmera da cena. O que é da parede (calendário) fica em coordenadas de mundo."""
import json
WORK = "/home/claude/2026-11-30_M"
TM = json.load(open(f"{WORK}/timing.json"))
H = 1920.0


def tw(linha, palavra, n=1):
    k = 0
    for w, s, d in TM["lines"][linha]["words"]:
        if w.strip(".,:;!?").lower() == palavra.lower():
            k += 1
            if k == n:
                return round(s, 2)
    raise SystemExit(f"palavra {palavra} (linha {linha}) não achada")


def lin(i):
    return round(TM["lines"][i]["start"], 2)


class Cam:
    def __init__(self, z=1.0, cx=0.5, cy=0.5):
        self.z, self.cx, self.cy = z, cx, cy

    def mundo(self, sx, sy):
        return round(self.cx + (sx - 0.5) / self.z, 4), round(self.cy + (sy - 0.5) / self.z, 4)

    def d(self):
        return dict(zoom=self.z, cx=self.cx, cy=self.cy, deriva=0.0)


def texto(cam, id, s, sx, sy, em, tam=62, cor="#FFD23F", sai=None, som="pop2", jeito="pop", extra=None, dur=None):
    x, y = cam.mundo(sx, sy)
    a = dict(em=em, faz="entra", jeito=jeito)
    if som:
        a["som"] = som
    if dur:
        a["dur"] = dur
    acoes = [a]
    if sai:
        acoes.append(dict(em=sai, faz="sai", jeito="pop"))
    d = dict(id=id, tipo="texto", x=x, y=y, texto=s, tam=round(tam / cam.z), cor=cor, acoes=acoes, pode_sobrepor=True)
    if extra:
        d.update(extra)
    return d


def obj(cam, id, tipo, sx, sy, s, acoes=None, camada="topo", **kw):
    """Objeto de mesa em coordenadas de tela: (sx, sy) centro, s = escala NA TELA."""
    x, y = cam.mundo(sx, sy)
    d = dict(id=id, tipo=tipo, x=x, y=y, escala=round(s / cam.z, 4), camada=camada, acoes=acoes or [])
    d.update(kw)
    return d


def pipo(cam, sx, sy_pes, s, acoes=None, forma=None, olhar="esq", **kw):
    """Pipo com os PÉS em (sx, sy_pes) da tela e escala s na tela."""
    x, yb = cam.mundo(sx, sy_pes)
    e = round(s / cam.z, 4)
    y = round(yb - (200 if forma else 285) * e / H, 4)
    d = dict(id="pipo", tipo="pipo", x=x, y=y, escala=e, olhar=olhar, camada="topo", acoes=acoes or [])
    if forma:
        d["forma"] = forma
    d.update(kw)
    return d


def ela(expr="neutro", acoes=None, **kw):
    d = dict(id="ela", tipo="humano", ancora="cadeira", escala=1.2, pose="sentado", assento=False, cabelo="coque", cabelo_cor="castanho_escuro",
             roupa="#2F6FE4", pele="media", expressao=expr, acoes=acoes or [])
    d.update(kw)
    return d


def cal(mes=0.0, acoes=None, **kw):
    d = dict(id="cal", tipo="calendario_parede", x=0.74, y=0.365, escala=1.0, mes=mes, riscado=29, acoes=acoes or [])
    d.update(kw)
    return d


def cena(em, cam, pal, lugar, liga, elementos, acoes=None, cenario="escrivaninha", **kw):
    d = dict(em=em, cenario=cenario, paleta=pal, luz="dia", lugar=lugar, liga_com=liga)
    d.update(cam.d())
    d["elementos"] = elementos
    if acoes:
        d["acoes"] = acoes
    d.update(kw)
    return d


def pulos(ts, alt=18):
    return [dict(em=round(t, 2), faz="pula", altura=alt) for t in ts]


ESCRIV = "escrivaninha de primeiro plano com a moça sentada atrás, calendário de parede e janela de dia"
ITENS = ["ACADEMIA", "DIETA", "CURSO", "LER MAIS"]
cenas = []
T_NOV, T_ANO, T_EU = tw(0, "dezembro"), tw(0, "ano"), tw(0, "começo")
T_FAL = tw(0, "falou")

# ---------------------------------------------------------------- S0 (0 - 2.3): quadro 1 sem som
c = Cam(1.0, 0.5, 0.5)
cenas.append(cena(0, c, "pessego", ESCRIV + ": plano aberto", "Amanhã começa dezembro (a folha de novembro vira) e o tênis parado na mesa", [
    cal(0.0, acoes=[dict(em=0.02, faz="muda", prop="mes", para=1.0, dur=0.9), dict(em=0.9, faz="muda", prop="marca", para=[1, 1], dur=0.01)]),
    ela("envergonhado", acoes=[dict(em=T_NOV, faz="expressao", para="triste")]),
    obj(c, "te", "tenis", 0.22, 0.80, 0.72, acoes=[dict(em=0.45, faz="pula", altura=14), dict(em=0.52, faz="squash", forca=0.08)], poeira=1.0),
    obj(c, "cad", "caderno", 0.55, 0.835, 0.5, modo="lista", itens=ITENS, riscos=0),
    obj(c, "ca", "caneca", 0.89, 0.80, 0.55),
    pipo(c, 0.76, 0.93, 0.52, acoes=[dict(em=0.3, faz="olha", para="esq")] + pulos([T_NOV, tw(0, "falou")], 16)),
    texto(c, "t1", "ANO QUE VEM EU COMEÇO", 0.5, 0.152, 0.0, tam=58, som=None, dur=0.2),
]))

# ---------------------------------------------------------------- S1 (2.3 - 4.39): close nela falando
c = Cam(1.7, 0.37, 0.552)
cenas.append(cena(2.3, c, "pessego", ESCRIV + ": close no rosto dela", "você já falou: ano que vem eu começo", [
    ela("neutro", acoes=[dict(em=T_ANO, faz="expressao", para="charmoso"), dict(em=T_EU, faz="expressao", para="feliz")], olhar="camera"),
    obj(c, "cad", "caderno", 0.56, 0.86, 1.0, modo="lista", itens=ITENS, riscos=0),
    obj(c, "ca", "caneca", 0.15, 0.84, 1.0, acoes=[dict(em=2.4, faz="pula", altura=10)]),
    obj(c, "cn", "caneta", 0.80, 0.93, 1.1, rot=-8),
    texto(c, "t1", "VOCÊ JÁ FALOU...", 0.5, 0.165, 2.32, tam=62, cor="#FFFFFF", sai=T_ANO - 0.05, som="pop"),
    texto(c, "t2", "ANO QUE VEM", 0.5, 0.165, T_ANO, tam=64, som="pop2"),
    texto(c, "t3", "EU COMEÇO", 0.5, 0.245, tw(0, "eu"), tam=76, cor="#FFFFFF", som="pop", extra=dict(rot=-3)),
]))

# ---------------------------------------------------------------- S2a (4.39 - 6.3): academia, dieta, curso entram na mesa
c = Cam(1.3, 0.5, 0.60)
t_ac, t_di, t_cu = tw(1, "academia"), tw(1, "dieta"), tw(1, "curso")
cenas.append(cena(lin(1), c, "menta", ESCRIV + ": mesa com tênis, prato de salada e livro", "Academia, dieta, curso", [
    ela("cansado", olhar="baixo"),
    obj(c, "te", "tenis", 0.2, 0.545, 0.9, poeira=0.9, acoes=[dict(em=t_ac, faz="entra", jeito="cai", dur=0.4, som="pop3")]),
    obj(c, "pr", "prato_salada", 0.5, 0.545, 0.85, acoes=[dict(em=t_di, faz="entra", jeito="cai", dur=0.4, som="pop3")]),
    obj(c, "li", "livro", 0.8, 0.545, 0.8, acoes=[dict(em=t_cu, faz="entra", jeito="cai", dur=0.4, som="pop3")]),
    obj(c, "cad", "caderno", 0.27, 0.86, 0.7, modo="lista", itens=ITENS, riscos=0),
    pipo(c, 0.76, 0.93, 0.56, acoes=[dict(em=lin(1), faz="olha", para="esq")] + pulos([t_ac, t_di, t_cu], 20)),
]))

# ---------------------------------------------------------------- S2b (6.3 - 8.03): empurrado pra janeiro
c = Cam(1.0, 0.5, 0.5)
t_emp, t_jan = tw(1, "empurrado"), tw(1, "janeiro")
t0 = 6.3
cenas.append(cena(t0, c, "menta", ESCRIV + ": os três objetos escorregam pela mesa até a folha de janeiro", "tudo empurrado pra janeiro", [
    cal(1.0, acoes=[dict(em=t_jan, faz="muda", prop="mes", para=2.0, dur=0.6), dict(em=t_jan + 0.7, faz="muda", prop="marca", para=[2, 1], dur=0.01)]),
    ela("cansado", olhar="dir", acoes=[dict(em=t_jan, faz="expressao", para="surpreso")]),
    obj(c, "te", "tenis", 0.22, 0.80, 0.6, acoes=[dict(em=t_emp, faz="move", para=list(c.mundo(0.78, 0.66)), dur=1.0), dict(em=t_emp, faz="escala", para=0.3, dur=1.0),
                                                  dict(em=t_jan + 0.2, faz="sai", jeito="pop")], poeira=0.9),
    obj(c, "pr", "prato_salada", 0.45, 0.81, 0.6, acoes=[dict(em=t_emp + 0.1, faz="move", para=list(c.mundo(0.84, 0.66)), dur=1.0), dict(em=t_emp + 0.1, faz="escala", para=0.3, dur=1.0),
                                                        dict(em=t_jan + 0.3, faz="sai", jeito="pop")]),
    obj(c, "li", "livro", 0.68, 0.80, 0.55, acoes=[dict(em=t_emp + 0.2, faz="move", para=list(c.mundo(0.90, 0.66)), dur=1.0), dict(em=t_emp + 0.2, faz="escala", para=0.28, dur=1.0),
                                                  dict(em=t_jan + 0.4, faz="sai", jeito="pop")]),
    dict(id="se", tipo="seta", x=c.mundo(0.36, 0.73)[0], y=c.mundo(0.36, 0.73)[1], vetor=[330, -90], curva=0.18, cor="#FFD23F", camada="topo", flutua="seta explicativa",
         acoes=[dict(em=t_emp, faz="muda", prop="progresso", para=1.0, dur=0.7)], progresso=0.0, pode_sobrepor=True),
    pipo(c, 0.50, 0.93, 0.52, acoes=[dict(em=t_emp, faz="move", para=[c.mundo(0.72, 0.93)[0], round(c.mundo(0.5, 0.93)[1] - 285 * 0.52 / H, 4)], dur=1.0, curva="suave")] + pulos([t_emp + 0.05, tw(1, "pra")], 14), olhar="dir"),
    texto(c, "t1", "TUDO PRA JANEIRO", 0.5, 0.152, t_emp, tam=56, som="pop2"),
]))

# ---------------------------------------------------------------- S3 (8.03 - 10.96): lista de promessas riscada, NINGUÉM CUMPRE?
c = Cam(1.3, 0.5, 0.55)
t_nin, t_cum, t_pro = tw(2, "ninguém"), tw(2, "cumpre"), tw(2, "promessa")
t0 = lin(2)
# a mão escreve de item em item: tempos dos 4 riscos
rs = [round(t_pro + 0.15 + k * 0.55, 2) for k in range(4)]
cx_c, cy_c = 0.28, 0.80   # canto superior esquerdo da lista na tela (primeiro item)
def tip(k):   # ponta da caneta no item k
    return list(c.mundo(0.265 + 0.012 * k, 0.800 + 0.0305 * k))
hand_acoes = [dict(em=rs[0], faz="entra", jeito="aparece", dur=0.2)]
for k in range(4):
    hand_acoes.append(dict(em=rs[k], faz="move", para=tip(k), dur=0.2))
hand_acoes.append(dict(em=rs[3] + 0.6, faz="sai", jeito="aparece", dur=0.2))
cenas.append(cena(t0, c, "ceu", ESCRIV + ": caderno de promessas com os itens riscados", "a fama é que promessa de ano novo ninguém cumpre", [
    ela("neutro", acoes=[dict(em=t_nin, faz="expressao", para="triste")], olhar="baixo"),
    obj(c, "cad", "caderno", 0.5, 0.875, 1.1, modo="lista", itens=ITENS, riscos=0, titulo="PROMESSAS 2026",
        acoes=[dict(em=rs[0], faz="muda", prop="riscos", para=4.0, dur=2.1, curva="linear")]),
    dict(id="mao", tipo="mao_escreve", x=tip(0)[0], y=tip(0)[1], escala=round(1.0 / c.z, 4), camada="topo", manga="#2F6FE4", ombro=[-32, -540], flutua="mão que escreve (braço da moça)",
         acoes=hand_acoes, _vis=0, alpha=0),
    texto(c, "t1", "NINGUÉM CUMPRE?", 0.5, 0.17, t_nin, tam=68, cor="#FFFFFF", som="carimbo", jeito="pop", extra=dict(fundo="#E8352A", rot=-3)),
    obj(c, "ca", "caneca", 0.9, 0.80, 0.9),
]))

# ---------------------------------------------------------------- S4a (10.96 - 13.0): prancheta do estudo
c = Cam(1.3, 0.5, 0.60)
t_es, t_ac2 = tw(3, "estudo"), tw(3, "acompanhou")
cenas.append(cena(lin(3), c, "menta", ESCRIV + ": prancheta da pesquisa em cima da mesa", "um estudo nos Estados Unidos acompanhou essa gente", [
    ela("neutro", olhar="dir", acoes=[dict(em=t_es, faz="expressao", para="surpreso")]),
    obj(c, "pn", "prancheta", 0.64, 0.45, 0.95, progresso=0.0, acoes=[dict(em=t_es - 0.1, faz="entra", jeito="pop", som="slide"),
                                                                           dict(em=t_ac2, faz="muda", prop="progresso", para=1.0, dur=1.1)]),
    obj(c, "cad", "caderno", 0.30, 0.87, 0.7, modo="lista", itens=ITENS, riscos=4),
    obj(c, "ca", "caneca", 0.9, 0.82, 0.9),
    pipo(c, 0.6, 0.93, 0.6, acoes=[dict(em=lin(3), faz="olha", para="esq")] + pulos([t_es, tw(3, "unidos"), t_ac2], 18)),
    texto(c, "t1", "ESTUDO NOS EUA", 0.5, 0.152, t_es, tam=60, som="pop2"),
]))

# ---------------------------------------------------------------- S4b (13.0 - 15.21): calendário passando 6 folhas
c = Cam(1.45, 0.72, 0.43)
t_ge, t_se, t_me = tw(3, "gente"), tw(3, "seis"), tw(3, "meses")
t_fl = 13.3
cenas.append(cena(13.0, c, "ceu", ESCRIV + ": close no calendário de parede passando seis folhas", "por seis meses", [
    cal(2.0, riscado=0, acoes=[dict(em=t_fl, faz="muda", prop="mes", para=8.0, dur=1.8, curva="linear")]),
    texto(c, "t1", "ESTUDO: 6 MESES", 0.5, 0.152, t_se - 0.1, tam=60, som="pop2", extra=dict(fundo="#E8352A")),
    pipo(c, 0.22, 0.95, 0.62, acoes=[dict(em=13.0, faz="olha", para="dir")] + pulos([t_se, t_me], 18), olhar="dir"),
    obj(c, "ca", "caneca", 0.82, 0.90, 0.95),
    obj(c, "li", "livro", 0.55, 0.92, 0.8),
]))

# ---------------------------------------------------------------- S5a (15.21 - 17.0): o estouro
c = Cam(1.25, 0.62, 0.58)
t_me2 = tw(4, "metade")
t_qua = tw(4, "quase")
t_boom = t_me2
cenas.append(cena(lin(4), c, "pessego", ESCRIV + ": Pipo na mesa estoura e vira pipoca; 46% no mural", "Quase metade de quem prometeu ainda tava firme", [
    cal(1.0, riscado=0, acoes=[dict(em=t_boom, faz="muda", prop="marca", para=[1, 1], dur=0.01)]),
    ela("nervoso", olhar="dir", acoes=[dict(em=t_boom, faz="expressao", para="surpreso"), dict(em=t_boom + 0.6, faz="expressao", para="feliz")]),
    obj(c, "cad", "caderno", 0.27, 0.87, 0.7, modo="promessa", escrita=0.0),
    pipo(c, 0.64, 0.94, 0.66, acoes=[dict(em=lin(4), faz="olha", para="esq"), dict(em=tw(4, "quase"), faz="sobrancelha", para=1.1),
                                      dict(em=t_boom, faz="estoura"), dict(em=t_boom + 0.45, faz="pula", altura=26), dict(em=t_boom + 1.0, faz="pula", altura=18)]),
    dict(id="n46", tipo="contador", x=c.mundo(0.30, 0.20)[0], y=c.mundo(0.30, 0.20)[1], valor=0, sufixo="%", tam=round(170 / c.z), casas=0,
         acoes=[dict(em=t_boom + 0.1, faz="entra", jeito="pop", som="pop2"), dict(em=t_boom + 0.12, faz="conta", para=46, dur=1.0, som="tique")], pode_sobrepor=True, flutua="número flutuante de tela"),
    texto(c, "t1", "FIRMES!", 0.55, 0.50, tw(4, "firme") - 0.05, tam=76, cor="#FFD23F", som="pop", extra=dict(rot=-5)),
], acoes=[dict(em=t_boom, faz="reacao", estilo="ohh", alvo="pipo", som=False, dur=0.9, forca=0.9), dict(em=t_boom, faz="flash", dur=0.16)]))

# ---------------------------------------------------------------- S5b (17.0 - 17.98): moça correndo de tênis
t0 = 17.0
c = Cam(1.3, 0.5, 0.62)
cenas.append(cena(t0, c, "ceu", "rua de dia com calçada: ela corre de tênis e a Pipo pipoca torce na calçada", "ainda tava firme", [
    dict(id="ela", tipo="humano", ancora="calcada_esq", pose="correndo", cabelo="coque", cabelo_cor="castanho_escuro", roupa="#2F6FE4", pele="media", sapato="#FFD21F", expressao="esforco",
         acoes=[dict(em=t0, faz="move", para="calcada", dur=0.95, curva="linear")] + pulos([t0 + 0.1, t0 + 0.35, t0 + 0.6, t0 + 0.85], 12), escala=0.8),
    dict(id="pipo", tipo="pipo", forma="pipoca", olhar="esq", x=0.72, y=round((1280 - 200 * 0.46) / H, 4), escala=0.46, camada="topo",
         acoes=[dict(em=t0 + 0.05, faz="pula", altura=22), dict(em=t0 + 0.55, faz="pula", altura=22)]),
    texto(c, "t1", "46% FIRMES", 0.5, 0.16, t0 + 0.05, tam=70, cor="#FFFFFF", som="pop", extra=dict(fundo="#16A57A")),
], cenario="rua"))

# ---------------------------------------------------------------- S6a (17.98 - 19.55): quem só queria mudar um dia (sofá)
t0 = lin(5)
c = Cam(1.0, 0.5, 0.5)
t_qur, t_dia = tw(5, "queria"), tw(5, "dia")
cenas.append(cena(t0, c, "rosa", "sala com sofá de dia: o cara com o controle remoto", "quem só queria mudar um dia", [
    dict(id="cara", tipo="humano", ancora="sofa_assento", pose="sentado", preset="estagiario", fone=False, mochila=False, roupa="#2A7DE1", expressao="cansado", olhar="dir", escala=0.9,
         acoes=[dict(em=t_dia, faz="expressao", para="feliz")]),
    dict(id="ctl", tipo="controle", x=0.52, y=0.60, escala=0.5, rot=-30, camada="topo", acoes=[dict(em=t0 + 0.4, faz="pula", altura=8)]),
    dict(id="pipo", tipo="pipo", forma="pipoca", x=0.20, y=round((1090 - 200 * 0.55) / H, 4), escala=0.55, olhar="dir", camada="topo",
         acoes=[dict(em=t0, faz="olha", para="dir")] + pulos([tw(5, "só"), t_qur, t_dia], 14)),
    texto(c, "t1", "SÓ QUERIA MUDAR", 0.5, 0.17, t0 + 0.05, tam=66, som="pop2"),
    texto(c, "t2", "UM DIA...", 0.5, 0.245, tw(5, "um"), tam=76, cor="#FFFFFF", som="pop"),
], cenario="sala"))

# ---------------------------------------------------------------- S6b (19.55 - 20.94): quadro na parede com as barras 46% x 4%
t0 = 19.55
t_qua2, t_cem = tw(5, "quatro"), tw(5, "cem")
c = Cam(1.0, 0.5, 0.5)
cenas.append(cena(t0, c, "cobalto", ESCRIV + ": quadro na parede com as duas barras (46% e 4%)", "quatro em cada cem", [
    dict(id="qb", tipo="quadro_barras", x=0.66, y=0.30, escala=0.95, camada="meio", c1=0.0, c2=0.0, acoes=[
        dict(em=t0, faz="entra", jeito="pop", som="pop"), dict(em=t0 + 0.1, faz="muda", prop="c1", para=1.0, dur=0.8), dict(em=t_qua2, faz="muda", prop="c2", para=1.0, dur=0.4)]),
    ela("feliz", olhar="dir", acoes=[dict(em=t_qua2, faz="expressao", para="surpreso")]),
    pipo(c, 0.70, 0.93, 0.52, forma="pipoca", acoes=[dict(em=t0, faz="olha", para="dir")] + pulos([t_qua2, t_cem], 16), olhar="dir"),
    obj(c, "cad", "caderno", 0.27, 0.86, 0.7, modo="promessa", escrita=0.0),
    texto(c, "t1", "4 EM CADA 100", 0.33, 0.152, t_qua2, tam=56, som="pop2"),
]))

# ---------------------------------------------------------------- S7a (20.94 - 23.0): pode prometer: ela escreve
t0 = lin(6)
c = Cam(1.3, 0.5, 0.55)
t_pod, t_pre, t_sim = tw(6, "pode"), tw(6, "prometer"), tw(6, "sim")
t_wr = round(t_pre + 0.1, 2)
def tip2(u):   # ponta da caneta ao longo da linha "MINHA PROMESSA: ____" (esquerda -> direita)
    return list(c.mundo(0.24 + 0.16 * u, 0.835))
cenas.append(cena(t0, c, "pessego", ESCRIV + ": ela escreve a promessa no caderno e o calendário marca hoje", "Então pode prometer, sim", [
    cal(0.0, riscado=29, acoes=[dict(em=t_pre, faz="muda", prop="marca", para=[0, 30], dur=0.01)]),
    ela("feliz", olhar="baixo", acoes=[dict(em=t_pod, faz="expressao", para="charmoso")]),
    obj(c, "cad", "caderno", 0.33, 0.875, 0.95, modo="promessa", escrita=0.0, acoes=[dict(em=t_wr, faz="muda", prop="escrita", para=1.0, dur=1.3, curva="linear")]),
    dict(id="mao", tipo="mao_escreve", x=tip2(0)[0], y=tip2(0)[1], escala=round(1.0 / c.z, 4), camada="topo", manga="#2F6FE4", ombro=[-32, -540], flutua="mão que escreve (braço da moça)",
         acoes=[dict(em=t_wr, faz="move", para=tip2(1), dur=1.3, curva="linear")], _vis=1),
    pipo(c, 0.74, 0.90, 0.6, forma="pipoca", acoes=[dict(em=t0, faz="olha", para="esq")] + [dict(em=round(t_pre + k * 0.45, 2), faz="pula", altura=16) for k in range(4)]),
    texto(c, "t1", "PODE PROMETER!", 0.34, 0.165, t_pre - 0.05, tam=56, som="pop2", cor="#FFD23F"),
]))

# ---------------------------------------------------------------- S7b (23.0 - 24.42): hoje, não segunda
t0 = 23.0
c = Cam(1.45, 0.72, 0.43)
t_nao, t_seg = tw(6, "não"), tw(6, "segunda")
cenas.append(cena(t0, c, "ceu", ESCRIV + ": close no calendário com o dia de hoje circulado", "Só não deixa pra segunda", [
    cal(0.0, riscado=29, marca=[0, 30], acoes=[]),
    texto(c, "t1", "NÃO DEIXA PRA SEGUNDA", 0.5, 0.152, t_nao - 0.05, tam=54, som="pop2"),
    texto(c, "t2", "HOJE!", 0.22, 0.52, t_seg, tam=70, cor="#FFFFFF", som="carimbo", jeito="pop", extra=dict(fundo="#E8352A", rot=-8)),
    pipo(c, 0.25, 0.95, 0.62, forma="pipoca", acoes=[dict(em=t0, faz="olha", para="dir")] + pulos([t_nao, t_seg], 18), olhar="dir"),
    obj(c, "ca", "caneca", 0.82, 0.90, 0.95),
    obj(c, "cn", "caneta", 0.56, 0.93, 1.1, rot=6),
]))

# ---------------------------------------------------------------- S8a (24.42 - 26.6): manda pro amigo
t0 = lin(7)
c = Cam(1.35, 0.5, 0.55)
t_mand, t_ami, t_seg2 = tw(7, "manda"), tw(7, "amigo"), tw(7, "segunda")
cenas.append(cena(t0, c, "menta", ESCRIV + ": celular com o grupo AMIGOS em cima da mesa", "Manda pro amigo do segunda eu começo", [
    ela("charmoso", olhar="baixo", acoes=[dict(em=t_ami, faz="expressao", para="feliz")]),
    obj(c, "ce", "celular_amigos", 0.52, 0.85, 1.05, rot=-8, bolhas=0, vibra=False,
        acoes=[dict(em=t_ami, faz="muda", prop="bolhas", para=1.0, dur=0.25), dict(em=t_seg2, faz="muda", prop="bolhas", para=2.0, dur=0.25),
               dict(em=tw(7, "começo"), faz="muda", prop="bolhas", para=3.0, dur=0.25), dict(em=t_ami, faz="soco", forca=0.06)]),
    pipo(c, 0.22, 0.92, 0.6, forma="pipoca", acoes=[dict(em=t0, faz="olha", para="dir")] + pulos([t_mand, t_ami, t_seg2], 16), olhar="dir"),
    obj(c, "ca", "caneca", 0.90, 0.86, 0.9),
    texto(c, "t1", "MANDA PRO AMIGO", 0.5, 0.165, t_mand, tam=62, som="pop2"),
    texto(c, "t2", "DO SEGUNDA EU COMEÇO", 0.5, 0.235, t_seg2 - 0.05, tam=48, cor="#FFFFFF", som="pop"),
]))

# ---------------------------------------------------------------- S8b (26.6 - fim): final, mesma escrivaninha
t0 = 26.6
c = Cam(1.25, 0.5, 0.56)
t_con, t_qual, t_prom = tw(7, "conta"), tw(7, "qual"), tw(7, "promessa")
cenas.append(cena(t0, c, "pessego", ESCRIV + ": final, caderno aberto MINHA PROMESSA e o celular AMIGOS", "E conta aqui: qual vai ser a sua promessa?", [
    ela("feliz", olhar="baixo", acoes=[dict(em=t_qual, faz="expressao", para="charmoso")]),
    obj(c, "cad", "caderno", 0.33, 0.86, 0.9, modo="promessa", escrita=0.0, acoes=[dict(em=t_prom, faz="muda", prop="escrita", para=0.45, dur=0.5, curva="linear")]),
    obj(c, "cn", "caneta", 0.36, 0.955, 1.0, rot=-6),
    obj(c, "ce", "celular_amigos", 0.90, 0.84, 0.85, rot=8, bolhas=3, vibra=False, acoes=[dict(em=t_con, faz="muda", prop="bolhas", para=4.0, dur=0.25), dict(em=t_con, faz="soco", forca=0.06)]),
    pipo(c, 0.66, 0.91, 0.58, forma="pipoca", acoes=[dict(em=t0, faz="olha", para="esq")] + pulos([t_con, t_qual, tw(7, "vai"), t_prom], 16), olhar="esq"),
    texto(c, "t1", "QUAL VAI SER", 0.5, 0.165, t_qual, tam=66, som="pop2"),
    texto(c, "t2", "A SUA PROMESSA?", 0.5, 0.24, tw(7, "sua"), tam=70, cor="#FFFFFF", som="pop"),
]))

# ---------------------------------------------------------------- topo, som
t_mt = t_me2
MUS = "/home/claude/2026-11-30_M/som/aventura_nivelada.wav"
CFG = dict(paleta="pessego", musica=MUS, musica_inicio=0, whoosh_nos_cortes=True, volume_whoosh=0.12, cauda=0.08, sombra_contato=True, cenas=cenas)
CFG["silencios"] = [[round(t_mt - 0.33, 2), round(t_mt + 0.05, 2)]]
E = "assets/sfx/escritorio-cc0/"
sfx = [
    [E + "folha.wav", 0.05, 0.8],                                              # folha do calendário vira (quadro 1)
    [E + "tum.wav", 0.47, 0.8],                                                # tênis pesado pousa
    [E + "tum.wav", t_ac, 0.5], [E + "msg.wav", t_di, 0.3], ["assets/sfx/100-cc0-sfx-2/sfx100v2_wood_hit_02.ogg", t_cu, 0.3],
    [E + "folha.wav", t_jan, 0.12],
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", t_emp, 0.15],
    [E + "riscar.wav", rs[0], 0.2], [E + "riscar.wav", rs[1], 0.2], [E + "riscar.wav", rs[2], 0.2], [E + "riscar.wav", rs[3], 0.2],
    ["assets/sfx/100-cc0-sfx-2/sfx100v2_hit_02.ogg", t_nin, 0.25],
    ["assets/sfx/a-slide-pop-sound/slidepop_0.mp3", t_es - 0.1, 0.3],
]
for k in range(6):                                                              # seis folhas passando
    sfx.append([E + "folha.wav", round(t_fl + k * 0.3, 2), 0.15])
sfx += [
    ["assets/sfx/memes/riser.ogg", round(t_mt - 1.9, 2), 0.15],
    ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", 15.40, 1.0],
    ["assets/sfx/3-pop-sounds/pop2.ogg", 15.40, 2.0],
    ["assets/sfx/pop-effect-sounds/p_4.ogg", 15.40, 1.5],
]
for k in range(4):                                                              # passos da corrida
    sfx.append(["assets/sfx/100-cc0-sfx-2/sfx100v2_footstep_wood_01.ogg", round(17.1 + k * 0.22, 2), 0.2])
sfx += [
    ["assets/sfx/100-cc0-sfx-2/sfx100v2_switch_01.ogg", 18.6, 0.3],
    ["assets/sfx/memes/boing.ogg", t_qua2, 0.2],
    [E + "riscar.wav", t_wr, 0.2], [E + "riscar.wav", round(t_wr + 0.5, 2), 0.2],
    [E + "msg.wav", t_ami, 0.5], [E + "msg.wav", t_seg2, 0.5], [E + "msg.wav", tw(7, "começo"), 0.5], [E + "msg.wav", t_con, 0.5],
    [E + "riscar.wav", t_prom, 0.2],
]
CFG["sfx"] = sfx
json.dump(CFG, open(f"{WORK}/cenas.json", "w"), ensure_ascii=False, indent=1)
print("cenas:", len(cenas), "estouro:", t_mt)
