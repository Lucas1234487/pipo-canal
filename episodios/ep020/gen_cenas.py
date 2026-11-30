"""Gera cenas.json do ep020 (C, pernilongo). Tempos vêm do timing.json; textos em coordenadas de TELA viram coordenadas de mundo pela câmera da cena."""
import json, sys
WORK = "/home/claude/2026-11-30_C"
TM = json.load(open(f"{WORK}/timing.json"))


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


def lfim(i):
    l = TM["lines"][i]
    return round(l["start"] + l["dur"], 2)


# ---------------------------------------------------------------- câmera por cena
class Cam:
    def __init__(self, z=1.0, cx=0.5, cy=0.5):
        self.z, self.cx, self.cy = z, cx, cy

    def mundo(self, sx, sy):
        return round(self.cx + (sx - 0.5) / self.z, 4), round(self.cy + (sy - 0.5) / self.z, 4)

    def d(self):
        return dict(zoom=self.z, cx=self.cx, cy=self.cy)


def texto(cam, id, s, sx, sy, em, tam=66, cor="#FFD23F", sai=None, som="pop2", jeito="pop", extra=None):
    x, y = cam.mundo(sx, sy)
    acoes = [dict(em=em, faz="entra", jeito=jeito, som=som)]
    if sai:
        acoes.append(dict(em=sai, faz="sai", jeito="pop"))
    d = dict(id=id, tipo="texto", x=x, y=y, texto=s, tam=round(tam / cam.z), cor=cor, acoes=acoes, pode_sobrepor=True)
    if extra:
        d.update(extra)
    return d


def mq(id, x, y, esc, **kw):
    acoes = kw.pop("acoes", [])
    d = dict(id=id, tipo="pernilongo", x=x, y=y, escala=esc, acoes=acoes)
    d.update(kw)
    if not d.get("pousado"):
        d["flutua"] = "voo do pernilongo"
    return d


def pipo_y(esc):
    return round((1080 - 285 * esc) / 1920, 4)


PIPO_X, PIPO_E = 0.75, 0.42
def pipoca_y(esc):
    return round((1080 - 200 * esc) / 1920, 4)


def pipo(acoes, forma=None, olhar="esq", x=PIPO_X, esc=PIPO_E, **kw):
    d = dict(id="pipo", tipo="pipo", x=x, y=pipo_y(esc), escala=esc, olhar=olhar, acoes=acoes)
    if forma:
        d["forma"] = forma
        d["y"] = pipoca_y(esc)
    d.update(kw)
    return d


def pessoa_deitada(expr="surpreso", pal=None, acoes=None, **kw):
    d = dict(id="eu", tipo="humano", x=0.40, y=0.466, escala=0.75, pose="deitado", expressao=expr, camada="meio", acoes=acoes or [])
    d.update(kw)
    return d


def lencol(altura=290, acoes=None, x=0.53, larg=440, base=1350, **kw):
    d = dict(id="lenc", tipo="lencol", x=x, y=round(base / 1920, 4), largura=larg, altura=altura, cor="#8FA8F2", camada="meio", acoes=acoes or [])
    d.update(kw)
    return d


def cena(em, cam, lugar, liga, elementos, hora="2:47", acoes=None, **kw):
    d = dict(em=em, cenario="quarto", luz="noite", paleta="noite", quarto_v2=True, hora_despertador=hora, lugar=lugar, liga_com=liga, deriva=0.0 if cam.z == 1.0 else 0.0)
    d.update(cam.d())
    d["elementos"] = elementos
    if acoes:
        d["acoes"] = acoes
    d.update(kw)
    return d


QUARTO = "quarto à noite (cama, abajur, janela com lua, criado-mudo com despertador, vaso com flor no parapeito)"
cenas = []

# ---------------------------------------------------------------- S0: quadro 1 (0 - 2.5)
c = Cam(1.0, 0.5, 0.5)
cenas.append(cena(0, c, QUARTO + ": plano aberto", "Esse zumbido no seu ouvido não é ataque", [
    pessoa_deitada("surpreso", acoes=[dict(em=0.01, faz="expressao", para="surpreso")]),
    lencol(),
    pipo([dict(em=0.3, faz="olha", para="esq"), dict(em=tw(0, "zumbido"), faz="sobrancelha", para=1.1),
          dict(em=tw(0, "ataque"), faz="pula", altura=22), dict(em=tw(0, "ataque") + 0.5, faz="squash", forca=0.1)]),
    mq("mq", 0.45, 0.45, 0.95, ondas=True, expressao="decidida", espelha=True,
       acoes=[dict(em=0.0, faz="move", para=[0.30, 0.46], dur=1.3, curva="suave")]),
    texto(c, "t1", "ZZZZ = CANTADA?", 0.5, 0.165, 0.0, tam=70, som="pop"),
]))

# ---------------------------------------------------------------- S1: close no ouvido: "É uma cantada." (2.5 - 4.41)
c = Cam(1.5, 0.36, 0.55)
t_ca = tw(0, "cantada")
cenas.append(cena(2.5, c, QUARTO + ": close na orelha", "É uma cantada", [
    pessoa_deitada("surpreso", acoes=[dict(em=t_ca, faz="expressao", para="envergonhado")]),
    lencol(),
    mq("mq", 0.30, 0.46, 0.95, ondas=True, expressao="decidida", espelha=True,
       acoes=[dict(em=t_ca - 0.1, faz="muda", prop="expressao", para="feliz"), dict(em=t_ca, faz="soco", forca=0.12)]),
    dict(id="cor", tipo="coracao", flutua="ícone explicativo", x=0.36, y=0.40, escala=0.5, acoes=[dict(em=t_ca + 0.05, faz="entra", jeito="pop", som="fofo"), dict(em=t_ca + 0.05, faz="pula", altura=14)], pode_sobrepor=True),
    texto(c, "t1", "É UMA CANTADA", 0.5, 0.165, tw(0, "É", 2), tam=72, som="pop"),
]))

# ---------------------------------------------------------------- S2: close na cabeceira: asa batendo (4.41 - 7.96)
c = Cam(1.35, 0.57, 0.5)
t_cent = tw(1, "centenas")
cenas.append(cena(lin(1), c, QUARTO + ": close na cabeceira", "O som é a asa dele batendo centenas de vezes por segundo", [
    pessoa_deitada("surpreso"),
    lencol(),
    pipo([dict(em=lin(1) + 0.1, faz="olha", para="esq"), dict(em=tw(1, "asa"), faz="pula", altura=16),
          dict(em=t_cent, faz="sobrancelha", para=1.15), dict(em=tw(1, "segundo"), faz="pula", altura=24)]),
    mq("mq", 0.52, round((868 - 128 * 0.85) / 1920, 4), 0.85, pousado=True, batida=0.2, expressao="neutro",
       acoes=[dict(em=lin(1), faz="entra", jeito="aparece", dur=0.2),
              dict(em=tw(1, "batendo"), faz="muda", prop="batida", para=1.0, dur=0.3),
              dict(em=tw(1, "batendo"), faz="muda", prop="ondas", para=1, dur=0.01)]),
    texto(c, "t1", "ASA BATENDO...", 0.5, 0.165, lin(1) + 0.15, tam=66, sai=5.9, som="pop"),
    dict(id="cont", tipo="contador", x=c.mundo(0.5, 0.185)[0], y=c.mundo(0.5, 0.185)[1], valor=0, sufixo=" x", tam=round(120 / c.z), casas=0,
         acoes=[dict(em=6.05, faz="entra", jeito="pop", som="pop2"), dict(em=6.08, faz="conta", para=500, dur=1.1, som="tique")], pode_sobrepor=True),
    texto(c, "t2", "POR SEGUNDO", 0.5, 0.27, tw(1, "por"), tam=56, cor="#FFFFFF", som="pop"),
]))

# ---------------------------------------------------------------- S3: janela: macho e fêmea afinando (7.96 - 12.0)
c = Cam(1.2, 0.62, 0.50)
SILL = 616
def sill_y(esc):
    return round((SILL - 128 * esc) / 1920, 4)
t_macho, t_femea, t_mudam, t_afinar, t_dueto = tw(2, "Macho"), tw(2, "fêmea"), tw(2, "mudam"), tw(2, "afinar"), tw(2, "dueto")
cenas.append(cena(lin(2), c, QUARTO + ": plano da janela, macho e fêmea no parapeito", "Macho e fêmea mudam o tom do zumbido até afinar", [
    pipo([dict(em=lin(2), faz="olha", para="esq"), dict(em=t_macho, faz="pula", altura=18), dict(em=t_mudam, faz="sobrancelha", para=1.1),
          dict(em=t_afinar, faz="squash", forca=0.12), dict(em=t_dueto, faz="pula", altura=24)]),
    mq("macho", 0.72, sill_y(0.5), 0.5, pousado=True, sexo="macho", batida=0.8, expressao="feliz", ondas=True,
       acoes=[dict(em=t_macho, faz="entra", jeito="pop", som="pop3")]),
    mq("femea", 0.88, sill_y(0.5), 0.5, pousado=True, lacinho=True, batida=0.8, expressao="feliz", espelha=True, ondas=True,
       acoes=[dict(em=t_femea, faz="entra", jeito="pop", som="pop3")]),
    dict(id="notas", tipo="notas", flutua="notas musicais do dueto", x=0.80, y=0.255, escala=0.5, u=0.0,
         acoes=[dict(em=t_mudam, faz="entra", jeito="pop", som="pop"), dict(em=t_mudam + 0.1, faz="muda", prop="u", para=1.0, dur=t_afinar + 0.55 - t_mudam, curva="suave"),
                dict(em=t_afinar + 0.6, faz="soco", forca=0.2, som="certo", volume=0.6)], pode_sobrepor=True),
    texto(c, "t1", "AFINAM O TOM", 0.5, 0.165, t_mudam - 0.1, tam=68, som="pop"),
]))

# ---------------------------------------------------------------- S4: o enxame (12.0 - 14.86)
c = Cam(1.6, 0.68, 0.31)
t_casal, t_meio, t_enx = tw(3, "casal"), tw(3, "meio"), tw(3, "enxame")
enx = []
import random
R = random.Random(20)
for k in range(9):
    x0, y0 = 0.67 + R.random() * 0.2, 0.15 + R.random() * 0.12
    x1, y1 = 0.67 + R.random() * 0.2, 0.15 + R.random() * 0.12
    enx.append(mq(f"en{k}", x0, y0, 0.12, expressao="neutro", espelha=bool(k % 2), batida=1.0,
                  acoes=[dict(em=lin(3) + 0.1 + k * 0.05, faz="entra", jeito="pop"), dict(em=lin(3) + 0.3, faz="move", para=[x1, y1], dur=2.4, curva="suave")]))
cenas.append(cena(lin(3), c, QUARTO + ": enxame do lado de fora da janela", "É assim que o casal se acha no meio do enxame", [
    mq("macho", 0.72, sill_y(0.5), 0.5, pousado=True, sexo="macho", batida=0.8, expressao="feliz"),
    mq("femea", 0.88, sill_y(0.5), 0.5, pousado=True, lacinho=True, batida=0.8, expressao="feliz", espelha=True),
] + enx + [
    dict(id="cor", tipo="coracao", flutua="ícone explicativo", x=0.80, y=0.255, escala=0.5, acoes=[dict(em=t_casal, faz="entra", jeito="pop", som="fofo"), dict(em=t_casal + 0.05, faz="pula", altura=12)], pode_sobrepor=True),
    texto(c, "t1", "NO MEIO DO ENXAME", 0.5, 0.165, t_meio - 0.1, tam=66, som="pop"),
]))

# ---------------------------------------------------------------- S5: só a fêmea pica + ESTOURO (14.86 - 17.46)
c = Cam(1.0, 0.5, 0.5)
t_pica, t_fem2 = tw(4, "pica"), tw(4, "fêmea")
cenas.append(cena(lin(4), c, QUARTO + ": plano aberto, macho na flor do vaso da janela", "Mas quem pica é só a fêmea", [
    pessoa_deitada("cansado", palpebra=1.0),
    lencol(),
    pipo([dict(em=lin(4), faz="olha", para="esq"), dict(em=t_pica, faz="sobrancelha", para=1.2), dict(em=t_fem2 - 0.35, faz="treme", dur=0.35, forca=5),
          dict(em=t_fem2, faz="estoura", som="estouro", volume=1.0), dict(em=t_fem2, faz="move", para=[PIPO_X, pipoca_y(PIPO_E)], dur=0.05), dict(em=t_fem2 + 0.5, faz="pula", altura=26)], olhar="esq"),
    mq("macho", 0.65, 0.215, 0.3, pousado=True, sexo="macho", bebe=True, tromba=60, batida=0.3, expressao="feliz"),
    mq("femea", 0.45, 0.40, 0.75, lacinho=True, expressao="decidida", ondas=True, espelha=True,
       acoes=[dict(em=t_fem2, faz="entra", jeito="pop", som="pop2"), dict(em=t_fem2, faz="move", para=[0.40, 0.44], dur=1.2)]),
    texto(c, "t1", "SÓ A FÊMEA PICA", 0.5, 0.165, t_pica, tam=70, som="pop"),
], acoes=[dict(em=t_fem2, faz="flash", dur=0.22), dict(em=t_fem2, faz="soco", forca=0.10), dict(em=t_fem2, faz="treme", dur=0.3, forca=14)]))


# ---------------------------------------------------------------- S6: ela precisa de sangue pra fazer os ovos (17.46 - 19.93)
c = Cam(1.3, 0.60, 0.45)
t_ela, t_sangue, t_ovos = tw(4, "Ela"), tw(4, "sangue"), tw(4, "ovos")
cenas.append(cena(t_ela, c, QUARTO + ": close na fêmea sobre a cama", "Ela precisa de sangue pra fazer os ovos", [
    pipo([dict(em=t_ela, faz="olha", para="esq"), dict(em=t_sangue, faz="pula", altura=22), dict(em=t_ovos, faz="pula", altura=26)], forma="pipoca", esc=0.42),
    mq("femea", 0.42, 0.34, 1.0, lacinho=True, expressao="decidida", espelha=True, ondas=False,
       acoes=[dict(em=t_ela, faz="move", para=[0.40, 0.36], dur=2.0, curva="suave"), dict(em=t_sangue, faz="soco", forca=0.1)]),
    dict(id="gota", tipo="gota", flutua="ícone explicativo", x=0.205, y=0.425, escala=0.75, acoes=[dict(em=t_sangue, faz="entra", jeito="pop", som="pop3"), dict(em=t_sangue + 0.1, faz="pula", altura=10)], pode_sobrepor=True),
    dict(id="seta", tipo="seta", flutua="ícone explicativo", x=0.27, y=0.445, vetor=[150, -20], progresso=0.0, cor="#FFD23F",
         acoes=[dict(em=t_ovos - 0.55, faz="muda", prop="progresso", para=1.0, dur=0.5)], pode_sobrepor=True),
    dict(id="ovos", tipo="ovos", x=0.50, y=round((860 - 78 * 0.75) / 1920, 4), escala=0.75, acoes=[dict(em=t_ovos, faz="entra", jeito="pop", som="pop2"), dict(em=t_ovos + 0.05, faz="squash", forca=0.15)], pode_sobrepor=True),
    texto(c, "t1", "SANGUE = OVOS", 0.5, 0.165, t_sangue - 0.1, tam=70, som="pop"),
], hora="2:47"))

# ---------------------------------------------------------------- S7a: ela te acha pelo gás carbônico (19.93 - 22.9)
c = Cam(1.45, 0.36, 0.56)
t_gas, t_resp = tw(5, "gás"), tw(5, "respiração")
t_7b = 22.95
cenas.append(cena(lin(5), c, QUARTO + ": pessoa dormindo de boca aberta, nuvem de ar até a orelha", "E ela te acha pelo gás carbônico da sua respiração", [
    pessoa_deitada("cansado", palpebra=1.0),
    lencol(),
    dict(id="ar", tipo="nuvem_ar", flutua="ar da respiração", x=0.27, y=0.575, escala=0.55, vetor=[-10, -150], rotulo="CO2", ritmo=1.4, vida=1.7, camada="topo",
         acoes=[dict(em=t_gas - 0.1, faz="entra", jeito="aparece", dur=0.25, som="whoosh", volume=0.25)], pode_sobrepor=True),
    mq("femea", 0.62, 0.34, 0.6, lacinho=True, expressao="decidida", ondas=True, espelha=True,
       acoes=[dict(em=lin(5) + 0.1, faz="entra", jeito="pop", som="pop3"), dict(em=lin(5) + 0.4, faz="move", para=[0.35, 0.43], dur=t_7b - lin(5) - 0.5, curva="suave")]),
    texto(c, "t1", "CO2 DA SUA RESPIRAÇÃO", 0.5, 0.165, t_gas, tam=62, som="pop"),
]))

# ---------------------------------------------------------------- S7b: bem do lado da orelha (22.95 - 24.67)
c = Cam(1.9, 0.30, 0.52)
t_bem, t_ore = tw(5, "bem"), tw(5, "orelha")
cenas.append(cena(t_7b, c, QUARTO + ": close na orelha, a fêmea chega", "bem do lado da orelha", [
    pessoa_deitada("cansado", palpebra=1.0, acoes=[dict(em=t_ore, faz="muda", prop="palpebra", para=0.0, dur=0.1), dict(em=t_ore, faz="expressao", para="surpreso")]),
    lencol(),
    dict(id="ar", tipo="nuvem_ar", flutua="ar da respiração", x=0.27, y=0.575, escala=0.55, vetor=[-10, -150], rotulo="CO2", ritmo=1.4, vida=1.7, camada="topo", pode_sobrepor=True),
    mq("femea", 0.36, 0.45, 0.8, lacinho=True, expressao="decidida", ondas=True, espelha=True,
       acoes=[dict(em=t_7b, faz="move", para=[0.30, 0.485], dur=1.5, curva="suave"), dict(em=t_ore, faz="soco", forca=0.12)]),
    texto(c, "t1", "BEM NA ORELHA", 0.5, 0.165, t_bem, tam=68, som="pop"),
]))

# ---------------------------------------------------------------- S8a: madrugada, relógio 3:00 (24.67 - 27.55)
c = Cam(1.8, 0.72, 0.58)
t_mad = tw(6, "madrugada")
t_8b = tw(6, "ela")
cenas.append(cena(lin(6), c, QUARTO + ": close no criado-mudo, despertador marcando 3:00", "o que zumbe no seu ouvido de madrugada", [
    pipo([dict(em=lin(6), faz="olha", para="dir"), dict(em=tw(6, "zumbe"), faz="sobrancelha", para=1.1), dict(em=t_mad, faz="pula", altura=26), dict(em=t_mad + 0.5, faz="olha", para="dir")], forma="pipoca", esc=0.42),
    texto(c, "t1", "3:00 DA MANHÃ", 0.31, 0.20, t_mad - 0.1, tam=62, som="pop", extra={}),
], hora="3:00", acoes=[dict(em=t_mad, faz="soco", forca=0.07)]))

# ---------------------------------------------------------------- S8b: é ela, com fome (27.55 - 29.68)
c = Cam(1.0, 0.5, 0.5)
t_fome, t_com = tw(6, "fome"), tw(6, "Com")
cenas.append(cena(t_8b - 0.05, c, QUARTO + ": pessoa puxa o lençol até o nariz, a fêmea com guardanapo e garfo", "é ela. Com fome", [
    dict(id="eu", tipo="humano", ancora="cama", pose="sentado", assento=False, expressao="nervoso", acoes=[dict(em=t_com, faz="expressao", para="surpreso")]),
    lencol(240, x=0.37, larg=520, base=1330, acoes=[dict(em=t_8b + 0.2, faz="muda", prop="altura", para=400, dur=0.9, curva="suave", som="slide", volume=0.4)]),
    pipo([dict(em=t_8b, faz="olha", para="esq"), dict(em=t_com, faz="squash", forca=0.12), dict(em=t_fome, faz="pula", altura=22)], forma="pipoca"),
    mq("femea", 0.66, 0.35, 0.85, lacinho=True, guardanapo=True, garfo=True, expressao="decidida", ondas=True, espelha=True,
       acoes=[dict(em=t_8b - 0.05, faz="entra", jeito="pop", som="pop3"), dict(em=t_8b, faz="move", para=[0.62, 0.38], dur=2.0)]),
    texto(c, "t1", "COM FOME!", 0.5, 0.165, t_com, tam=84, som="pop"),
], hora="3:00"))

# ---------------------------------------------------------------- S9: tapa na própria orelha (29.68 - 32.87)
c = Cam(1.2, 0.55, 0.50)
t_dando, t_tapa = tw(7, "dando"), tw(7, "tapa")
cenas.append(cena(lin(7), c, QUARTO + ": pessoa sentada na cama dá tapa na própria orelha", "Manda pra quem passa a noite dando tapa na própria orelha", [
    dict(id="eu", tipo="humano", ancora="cama", pose="sentado", assento=False, expressao="cansado",
         acoes=[dict(em=t_dando, faz="pose", para="acenando"), dict(em=t_tapa, faz="expressao", para="bravo")]),
    lencol(150, x=0.37, larg=520, base=1330),
    pipo([dict(em=lin(7), faz="olha", para="esq"), dict(em=tw(7, "noite"), faz="squash", forca=0.1), dict(em=t_tapa, faz="pula", altura=24), dict(em=tw(7, "orelha"), faz="pula", altura=18)], forma="pipoca"),
    mq("femea", 0.62, 0.35, 0.6, lacinho=True, expressao="decidida", ondas=True, espelha=True,
       acoes=[dict(em=t_tapa + 0.05, faz="muda", prop="expressao", para="assustado"), dict(em=t_tapa + 0.12, faz="move", para=[1.2, 0.18], dur=0.9, curva="rapido")]),
    dict(id="est", tipo="estrelas", flutua="estrelinhas do tapa", x=0.475, y=0.42, escala=0.85, acoes=[dict(em=t_tapa, faz="entra", jeito="pop", som="pop2"), dict(em=t_tapa + 0.75, faz="sai", jeito="pop")], pode_sobrepor=True),
    texto(c, "t1", "MARCA QUEM FAZ ISSO", 0.5, 0.165, lin(7) + 0.05, tam=62, sai=t_tapa - 0.05, som="pop"),
    texto(c, "t2", "TAPA!", 0.5, 0.165, t_tapa, tam=112, cor="#FF5A3C", som="pop2"),
], acoes=[dict(em=t_tapa, faz="soco", forca=0.1), dict(em=t_tapa, faz="treme", dur=0.3, forca=16)]))

# ---------------------------------------------------------------- S10: final, ventilador x chinelo (32.87 - fim)
c = Cam(1.0, 0.5, 0.5)
t_ea, t_vent, t_ou, t_chi = tw(8, "E"), tw(8, "ventilador"), tw(8, "ou"), tw(8, "chinelo")
cenas.append(cena(lin(8), c, QUARTO + ": final, ventilador de chão à esquerda e mão com chinelo à direita", "E aí: ventilador ou chinelo?", [
    dict(id="eu", tipo="humano", ancora="cama", pose="sentado", assento=False, expressao="nervoso", acoes=[dict(em=t_chi, faz="expressao", para="surpreso")]),
    lencol(210, x=0.37, larg=520, base=1330),
    pipo([dict(em=lin(8), faz="olha", para="dir"), dict(em=t_vent, faz="pula", altura=24), dict(em=t_chi, faz="pula", altura=28), dict(em=t_chi + 0.5, faz="squash", forca=0.12)],
         forma="pipoca"),
    dict(id="vent", tipo="ventilador_chao", x=0.20, y=round((1470 - 372 * 0.8) / 1920, 4), escala=0.8, camada="topo",
         acoes=[dict(em=lin(8) + 0.05, faz="entra", jeito="desliza_esq", dur=0.45, som="whoosh", volume=0.3)]),
    dict(id="chi", tipo="chinelo", x=0.50, y=0.30, escala=0.8, rot=-60, alcance=1.6, bate=True, camada="topo",
         acoes=[dict(em=t_ou, faz="entra", jeito="desliza_dir", dur=0.4, som="whoosh", volume=0.3), dict(em=t_chi, faz="gira", para=-75, dur=0.2), dict(em=t_chi + 0.25, faz="gira", para=-60, dur=0.2)]),
    dict(id="b1", tipo="botao", icone="ventilador", rotulo="VENTILADOR", tam=36, x=0.27, y=0.165, largura=470, altura=150, cor="#2B7BE4", pode_sobrepor=True,
         acoes=[dict(em=t_vent, faz="entra", jeito="pop", som="pop2")]),
    dict(id="b2", tipo="botao", icone="chinelo", rotulo="CHINELO", tam=40, x=0.76, y=0.165, largura=420, altura=150, cor="#2FA84F", pode_sobrepor=True,
         acoes=[dict(em=t_chi, faz="entra", jeito="pop", som="pop2")]),
    dict(id="vs", tipo="texto", x=0.515, y=0.165, texto="x", tam=56, cor="#FFD23F", acoes=[dict(em=t_ou, faz="entra", jeito="pop", som="pop")], pode_sobrepor=True),
], hora="3:00"))

CFG = dict(paleta="noite", musica="misterio", musica_inicio=0, whoosh_nos_cortes=False, cauda=0.08, silencios=[], sombra_contato=True, cenas=cenas)
Z = "assets/sfx/pernilongo-cc0/"
t_f2 = tw(4, "fêmea")
CFG["silencios"] = [[round(t_f2 - 0.32, 2), round(t_f2 + 0.45, 2)]]
CFG["sfx"] = [
    [Z + "zumbido_chega.wav", 0.0, 0.22], [Z + "zumbido.wav", 2.45, 0.14], [Z + "zumbido.wav", 5.0, 0.16],
    [Z + "zumbido_duo.wav", 9.5, 0.20],
    ["assets/sfx/memes/riser.ogg", round(t_f2 - 1.9, 2), 0.6], ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", round(t_f2 - 0.07, 2), 1.1],
    ["assets/sfx/3-pop-sounds/pop2.ogg", round(t_f2 - 0.07, 2), 2.0],
    [Z + "zumbido_chega.wav", 20.9, 0.15], [Z + "zumbido.wav", 23.1, 0.22],
    ["assets/sfx/100-cc0-sfx-2/sfx100v2_switch_01.ogg", 26.7, 0.5], ["assets/sfx/100-cc0-sfx-2/sfx100v2_switch_01.ogg", 27.15, 0.5],
    ["assets/sfx/80-cc0-creature-sfx/eat_04.ogg", 28.95, 0.3],
    [Z + "tapa.wav", t_tapa, 0.9], ["assets/sfx/80-cc0-creature-sfx/ooh.ogg", t_tapa + 0.05, 0.25],
    ["assets/sfx/memes/boing.ogg", t_chi, 0.5],
]
json.dump(CFG, open(f"{WORK}/cenas.json", "w"), ensure_ascii=False, indent=1)
print("cenas.json:", len(cenas), "cenas")
