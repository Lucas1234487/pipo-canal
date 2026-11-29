import json, os
WORK = "/home/claude/2026-11-29_H"
T = json.load(open(f"{WORK}/timing.json"))
LINES = T["lines"]
def norm(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if c.isalnum() and unicodedata.category(c) != "Mn")
def w(l, palavra, k=0):
    n = [x for x in LINES[l]["words"] if norm(x[0]) == norm(palavra)]
    return round(n[k][1], 2)
def ls(l): return round(LINES[l]["start"], 2)
def le(l): return round(LINES[l]["start"] + LINES[l]["dur"], 2)

CREME = "#FFF8EC"
ANA = dict(tipo="humano", corpo="curvilineo", cabelo="coque", cabelo_cor="ruivo", roupa="#E8452C", calca="#2B2440")
MAE = dict(tipo="humano", idade="idoso", oculos=False, cabelo="coque", cabelo_cor="grisalho", avental=True, roupa="#C94F7C", pele="media")

def tx(id, x, y, texto, tam, em, fundo=None, cor=CREME, rot=0, som="pop2", jeito="pop", extra=None, sai=None, **k):
    d = dict(id=id, tipo="texto", x=x, y=y, texto=texto, tam=tam, cor=cor, acoes=[dict(em=em, faz="entra", jeito=jeito, **({"som": som} if som else {}))])
    if fundo: d["fundo"] = fundo
    if rot: d["rot"] = rot
    if sai: d["acoes"].append(dict(em=sai, faz="sai", jeito="pop"))
    d.update(k)
    return d

def pipo(x, y, esc=0.4, forma=None, acoes=None, **k):
    d = dict(id="pipo", tipo="pipo", x=x, y=y, escala=esc, acoes=acoes or [])
    if forma: d["forma"] = forma
    d.update(k)
    return d

cenas = []
def cena(em, **k):
    d = dict(em=em, **k); cenas.append(d); return d

# ---------------- L0: cozinha, café errando o copo
cont = lambda ent: dict(id="cont", tipo="contador", x=0.5, y=0.155, valor=3, prefixo="COPOS ERRADOS: ", tam=74, cor="#FFD84A",
                        acoes=([dict(em=-0.4, faz="entra", jeito="pop", som="pop2")] if ent else []))
c1 = ls(0)
cena(0, cenario="cozinha", paleta="cobalto", luz="dia", deriva=0, elementos=[
    dict(id="ana", **ANA, ancora="balcao", dx=0.12, escala=0.85, olhos_lado=1, expressao="neutro",
         acoes=[dict(em=1.45, faz="expressao", para="surpreso"), dict(em=1.5, faz="pula", altura=22)]),
    dict(id="cafe", tipo="icone", qual="cafe", x=0.36, y=0.5625, escala=0.9, desvio=210, poca=0.0, camada="topo",
         acoes=[dict(em=0.15, faz="muda", prop="poca", para=0.7, dur=1.6)]),
    cont(True),
    tx("t0", 0.62, 0.23, "OLHO DO LADO\n= DESASTRE", 60, 0.05, fundo="#E8452C", rot=-2),
    tx("pt", 0.76, 0.085, "PARTE 3", 56, -0.4, fundo="#1A0F24", som=None),
    pipo(0.91, 0.535, acoes=[dict(em=0.4, faz="olha", para="esq"), dict(em=1.5, faz="squash")]),
])
t = w(0, "tres")
cena(t - 0.25, cenario="cozinha", paleta="cobalto", luz="dia", deriva=0, elementos=[
    dict(id="ana", **ANA, ancora="balcao", dx=0.15, escala=0.8, olhos_lado=1, expressao="surpreso"),
    dict(id="cafe", tipo="icone", qual="cafe", x=0.38, y=0.5625, escala=1.15, desvio=210, poca=1.0, camada="topo"),
    cont(False),
    tx("t1", 0.62, 0.23, "ERROU O COPO\nDE NOVO", 60, t - 0.1, fundo="#1F5FD1", rot=2, som="pop3"),
    pipo(0.91, 0.535, acoes=[dict(em=t + 0.3, faz="sobrancelha", para=0.6)]),
])
# ---------------- L1: split pombo x humano
sp = lambda cor1, cor2: dict(id="sp", tipo="split", x=0.5, y=0.385, altura=780, meio="VS", tam_rotulo=56, paineis=[
    dict(cenario="chapado", padrao="nada", paleta=cor1, rotulo="LADO", foco=[0.5, 0.45], zoom=1.0, elementos=[
        dict(id="pb", tipo="bicho", especie="pombo", vista="frente", olhos="lado", x=0.5, y=0.45, escala=1.5)]),
    dict(cenario="chapado", padrao="nada", paleta=cor2, rotulo="FRENTE", foco=[0.5, 0.40], zoom=1.0, elementos=[
        dict(id="hu", **ANA, x=0.5, y=0.40, escala=1.35, expressao="neutro")])])
s1 = ls(1)
cena(s1, cenario="chapado", padrao="formas", paleta="menta", transicao="wipe_diagonal", deriva=0, elementos=[
    dict(**sp("rosa", "mostarda"), acoes=[dict(em=s1 + 0.05, faz="entra", jeito="pop", som="pop")]),
    tx("t2", 0.5, 0.12, "PARTE 3 DE 3\nA ÚLTIMA!", 56, w(1, "ultima") - 0.1, fundo="#E8452C", rot=-2),
    pipo(0.1, 0.535, acoes=[dict(em=s1 + 0.4, faz="olha", para="dir")]),
])
q = w(1, "por")
cena(q - 0.1, cenario="chapado", padrao="espiral", paleta="uva", deriva=0, elementos=[
    dict(**sp("rosa", "mostarda"), acoes=[dict(em=q + 0.2, faz="soco", som="impacto")]),
    dict(id="q", tipo="texto", x=0.5, y=0.38, texto="?", tam=620, cor="#FFD84A", pode_sobrepor=True,
         acoes=[dict(em=q + 0.05, faz="entra", jeito="pop", som="boing"), dict(em=q + 0.5, faz="squash", forca=0.15)]),
    tx("t3", 0.5, 0.12, "POR QUE NA FRENTE?", 56, q + 0.05, fundo="#1A0F24", som=None),
    pipo(0.9, 0.535, acoes=[dict(em=q + 0.3, faz="sobrancelha", para=1.0)]),
])
# ---------------- L2: floresta, primatas
s2 = ls(2)
MAC = dict(tipo="bicho", especie="macaco", vista="frente", ancora="galho_esq", escala=0.85)
cena(s2, cenario="floresta", luz="dia", transicao="mergulho", mergulho_em=[0.5, 0.45], deriva=0, elementos=[
    dict(id="mac", **MAC, acoes=[dict(em=w(2, "arvore"), faz="squash", som="fofo")]),
    tx("t4", 0.5, 0.115, "PRIMEIROS\nPRIMATAS", 66, w(2, "primeiros") - 0.05, fundo="#1F5FD1", rot=-2, som="pop2"),
    tx("t5", 0.5, 0.22, "NAS ÁRVORES", 56, w(2, "arvore") - 0.1, fundo="#2E9E4A", rot=2, som="pop3"),
    pipo(0.5, 0.56, acoes=[dict(em=s2 + 0.6, faz="olha", para="esq")]),
])
# ---------------- L3: hipótese, mira, pulo, inseto
s3 = ls(3)
hip = w(3, "hipotese")
mira = [659, 100]
cena(s3, cenario="floresta", luz="dia", deriva=0, elementos=[
    dict(id="mac", **MAC, acoes=[dict(em=w(3, "frente"), faz="muda", prop="mira", para=mira, som="tique")]),
    tx("t6", 0.5, 0.115, "HIPÓTESE", 84, hip - 0.1, fundo="#1F5FD1", rot=-2),
    tx("t7", 0.5, 0.215, "OLHO NA FRENTE\nCALCULA O PULO", 56, w(3, "frente") + 0.1, fundo="#E8452C", rot=1, som="pop3"),
    pipo(0.5, 0.56, acoes=[dict(em=hip, faz="sobrancelha", para=0.8)]),
])
pulo = w(3, "pulo"); gal = w(3, "galho"); peg = w(3, "pegar"); ins = w(3, "inseto")
cena(gal + 0.15, cenario="floresta", luz="dia", deriva=0, elementos=[
    dict(id="mac", **MAC, mira=mira, braco_dir=0.0, acoes=[
        dict(em=gal + 0.2, faz="muda", prop="mira", para=0, som="slide"),
        dict(em=gal + 0.22, faz="move", para=[850 / 1080, (1000 - 66 - 14 - 205 * 0.85 + 14) / 1920], dur=0.55, curva="suave"),
        dict(em=gal + 0.22, faz="pula", altura=170),
        dict(em=gal + 0.8, faz="squash", som="impacto"),
        dict(em=peg + 0.05, faz="muda", prop="braco_dir", para=1.0, dur=0.25),
        dict(em=ins, faz="squash", forca=0.25, som="mastiga"),
        dict(em=ins + 0.1, faz="muda", prop="braco_dir", para=0.0, dur=0.3)]),
    dict(id="ins", tipo="icone", qual="inseto", x=0.91, y=0.275, escala=0.9, acoes=[
        dict(em=-0.2, faz="entra", jeito="aparece", som="assets/sfx/80-cc0-creature-sfx/bug_01.ogg"), dict(em=ins, faz="sai", jeito="pop")]),
    tx("t8", 0.5, 0.115, "HIPÓTESE", 66, 0, fundo="#1F5FD1", rot=-2, som=None),
    tx("t9", 0.5, 0.2, "PEGOU!", 84, ins + 0.05, fundo="#3DAA3A", rot=3, som="certo"),
    pipo(0.5, 0.56, acoes=[dict(em=ins, faz="pula", altura=30)]),
])
# ---------------- L4: linha do tempo
s4 = ls(4)
cena(s4, cenario="chapado", padrao="gradiente_vivo", paleta="uva", transicao="zoom_blur", deriva=0, elementos=[
    dict(id="m", tipo="bicho", especie="macaco", vista="frente", x=0.24, y=0.40, escala=0.55, acoes=[dict(em=s4 + 0.1, faz="entra", jeito="pop", som="pop")]),
    dict(id="se", tipo="seta", x=0.5, y=0.38, vetor=[220, 0], progresso=0.0, cor="#FFD84A", acoes=[
        dict(em=w(4, "milhoes") + 0.2, faz="muda", prop="progresso", para=1.0, dur=0.6, som="whoosh")]),
    dict(id="h", **ANA, x=0.76, y=0.38, escala=0.55, expressao="neutro", acoes=[dict(em=w(4, "anos") + 0.1, faz="entra", jeito="pop", som="pop3")]),
    tx("t10", 0.5, 0.125, "MILHÕES DE ANOS\nDEPOIS", 60, w(4, "milhoes") - 0.05, fundo="#E8452C", rot=-2),
    pipo(0.1, 0.535),
])
s4b = w(4, "esse") - 0.05
cena(s4b, cenario="chapado", padrao="formas", paleta="menta", deriva=0, elementos=[
    dict(id="h", **ANA, x=0.5, y=0.40, escala=0.8, expressao="feliz"),
    dict(id="lv", tipo="icone", qual="livro", x=0.2, y=0.25, escala=0.42, acoes=[dict(em=w(4, "ler") - 0.05, faz="entra", jeito="pop", som="pop2")]),
    dict(id="al", tipo="icone", qual="alvo", x=0.8, y=0.25, escala=0.5, acoes=[dict(em=w(4, "mirar") - 0.05, faz="entra", jeito="pop", som="pop3"),
         dict(em=w(4, "mirar") + 0.25, faz="muda", prop="acerta", para=1.0, dur=0.2, som="impacto")], acerta=0.0),
    tx("t11", 0.5, 0.115, "ESSE OLHO SERVE PRA", 56, s4b + 0.1, fundo="#1F5FD1", rot=-1, som="pop"),
    tx("t12", 0.2, 0.39, "LER", 56, w(4, "ler"), fundo="#E8452C", rot=-4, som=None),
    tx("t13", 0.8, 0.39, "MIRAR", 56, w(4, "mirar"), fundo="#E8452C", rot=4, som=None),
    pipo(0.1, 0.535),
])
s4c = w(4, "enfiar") - 0.12
cena(s4c, cenario="chapado", padrao="raios_hq", paleta="laranja", deriva=0, elementos=[
    dict(id="ag", tipo="icone", qual="agulha", x=0.5, y=0.33, escala=0.8, acerta=0.0, acoes=[
        dict(em=w(4, "agulha") + 0.05, faz="muda", prop="acerta", para=1.0, dur=0.35, som="certo")]),
    tx("t14", 0.5, 0.115, "ENFIAR A LINHA", 66, s4c + 0.1, fundo="#2E9E4A", rot=-2),
    tx("t15", 0.5, 0.5, "ÓTIMO!", 70, w(4, "agulha") + 0.35, fundo="#1A0F24", rot=3, som="pop3"),
    pipo(0.9, 0.535),
])
# ---------------- L5: regra invertida
s5 = ls(5)
inv = w(5, "inverte")
cena(s5, cenario="chapado", padrao="raios_hq", paleta="rosa", transicao="flash_cor", deriva=0, elementos=[
    dict(id="ana", **ANA, x=0.5, y=0.46, escala=0.9, expressao="neutro", olhos_lado=0.0, acoes=[
        dict(em=inv, faz="muda", prop="olhos_lado", para=1.0, dur=0.6, curva="elastico"),
        dict(em=inv, faz="squash", forca=0.12, som="pop2"),
        dict(em=inv + 0.3, faz="squash", forca=0.12, som="pop3"),
        dict(em=inv, faz="escala", para=1.06, dur=1.4, curva="suave"),
        dict(em=inv + 0.6, faz="expressao", para="surpreso"),
        dict(em=inv + 0.7, faz="pula", altura=25)]),
    dict(id="car", tipo="carimbo", x=0.5, y=0.175, texto="REGRA INVERTIDA", tam=68, cor="#FFF8EC", inclina=-6, acoes=[
        dict(em=inv - 0.05, faz="entra", jeito="pop", som="carimbo"), dict(em=inv + 0.05, faz="soco")]),
    pipo(0.9, 0.535, acoes=[dict(em=inv, faz="squash")]),
], acoes=[dict(em=inv, faz="soco", forca=0.1)])
s5b = w(5, "tivesse") - 0.1
ol = w(5, "olho")
cena(s5b, cenario="chapado", padrao="gradiente_vivo", paleta="uva", deriva=0, elementos=[
    dict(id="ana", **ANA, x=0.5, y=0.47, escala=1.1, expressao="surpreso", olhos_lado=1.0, acoes=[
        dict(em=ol, faz="escala", para=1.2, dur=1.0, curva="suave"),
        dict(em=ol, faz="squash", forca=0.1),
        dict(em=ol + 0.4, faz="expressao", para="feliz")]),
    dict(id="car", tipo="carimbo", x=0.5, y=0.14, texto="REGRA INVERTIDA", tam=56, cor="#FFD84A", inclina=-4),
    tx("t16", 0.5, 0.235, "OLHO DO LADO?", 64, w(5, "gente"), fundo="#E8452C", rot=2, som="pop"),
    pipo(0.9, 0.535),
])
# ---------------- L6: rua, atravessa
s6 = ls(6)
x0, x1, x2 = 0.14, 0.52, 0.88
dur1 = w(6, "otimo") - 0.3 - s6
YR = round((1475 - 335 * 0.75) / 1920, 4)
def ana_rua(xi, xf, tin, dur, ent=False):
    return [dict(id="lq", tipo="icone", qual="leque", x=xi, y=0.515, campo=360, raio=300, orient=0, pode_sobrepor=True,
                 acoes=[dict(em=tin, faz="move", para=[xf, 0.515], dur=dur, curva="linear")]),
            dict(id="ana", **ANA, x=xi, y=YR, escala=0.75, olhos_lado=1, expressao="neutro",
                 acoes=[dict(em=tin, faz="move", para=[xf, YR], dur=dur, curva="linear")])]
cena(s6, cenario="rua", faixa=True, sinal="vermelho", luz="dia", paleta="menta", deriva=0, elementos=ana_rua(0.14, 0.52, s6 + 0.1, 2.3) + [
    tx("t17", 0.5, 0.115, "ATRAVESSA SEM\nVIRAR A CABEÇA", 56, w(6, "atravessa") - 0.05, fundo="#1F5FD1", rot=-2),
    tx("t18", 0.5, 0.235, "VISÃO: QUASE 360°", 56, w(6, "virar"), fundo="#1A0F24", rot=1, som="pop3"),
    pipo(0.9, 0.535, acoes=[dict(em=s6 + 0.5, faz="olha", para="esq")]),
])
ot = w(6, "otimo")
cena(ot - 0.7, cenario="rua", faixa=True, sinal="vermelho", luz="tarde", paleta="rosa", deriva=0, elementos=ana_rua(0.52, 0.86, ot - 0.6, le(6) - ot + 0.6) + [
    dict(id="otm", tipo="carimbo", x=0.5, y=0.2, texto="ÓTIMO!", tam=96, cor="#3DAA3A", inclina=-6, acoes=[dict(em=ot - 0.05, faz="entra", jeito="pop", som="certo")]),
    pipo(0.1, 0.535),
])
# ---------------- L7: agulha
s7 = ls(7)
ANA_PEQ = dict(**ANA, x=0.83, y=0.47, escala=0.5, olhos_lado=1)
imp = w(7, "impossivel")
cena(s7, cenario="chapado", padrao="gradiente_vivo", paleta="cobalto", transicao="wipe_diagonal", deriva=0, elementos=[
    dict(id="ag", tipo="icone", qual="agulha", x=0.38, y=0.33, escala=0.8, acerta=0.0),
    dict(id="ana", **{k: v for k, v in ANA_PEQ.items() if k != "tipo"}, tipo="humano", expressao="nervoso"),
    tx("t19", 0.5, 0.115, "ENFIAR A LINHA?", 66, w(7, "enfiar") - 0.05, fundo="#E8452C", rot=-2),
    pipo(0.1, 0.535),
])
cena(imp - 0.1, cenario="chapado", padrao="raios_hq", paleta="tomate", deriva=0, elementos=[
    dict(id="ag", tipo="icone", qual="agulha", x=0.38, y=0.33, escala=0.8, acerta=0.0),
    dict(id="ana", **{k: v for k, v in ANA_PEQ.items() if k != "tipo"}, tipo="humano", expressao="chorando"),
    dict(id="car", tipo="carimbo", x=0.5, y=0.17, texto="IMPOSSÍVEL", tam=90, cor="#FFF8EC", inclina=-5, acoes=[dict(em=imp - 0.02, faz="entra", jeito="pop", som="carimbo", volume=0.5)]),
    pipo(0.1, 0.535, acoes=[dict(em=imp, faz="treme", dur=0.3)]),
], acoes=[dict(em=imp, faz="treme", dur=0.3, forca=12)])
# ---------------- L8: selfie
s8 = ls(8)
so = w(8, "so"); orl = w(8, "orelha")
cena(s8, cenario="chapado", padrao="bokeh", paleta="rosa", deriva=0, elementos=[
    dict(id="sf", tipo="icone", qual="selfie", x=0.5, y=0.33, escala=0.62, orelha=0.0, acoes=[dict(em=s8 + 0.05, faz="entra", jeito="pop", som="pop")]),
    tx("t20", 0.5, 0.115, "SELFIE?", 84, w(8, "selfie") - 0.1, fundo="#E8452C", rot=-2),
    pipo(0.9, 0.535, acoes=[dict(em=s8 + 0.8, faz="sobrancelha", para=1.0)]),
])
cena(so - 0.1, cenario="chapado", padrao="bokeh", paleta="rosa", deriva=0, elementos=[
    dict(id="sf", tipo="icone", qual="selfie", x=0.5, y=0.33, escala=0.62, orelha=0.0, acoes=[
        dict(em=orl, faz="muda", prop="orelha", para=1.0, dur=0.3, curva="elastico", som="pop2"), dict(em=orl, faz="soco")]),
    tx("t21", 0.5, 0.135, "SÓ SAI UMA\nORELHA", 60, so, fundo="#1A0F24", rot=2, som="pop3"),
    pipo(0.9, 0.535, acoes=[dict(em=orl + 0.2, faz="olha", para="esq")]),
])
# ---------------- L9: quarto erro (contador 3 -> 4)
s9 = ls(9)
qt = w(9, "quarto")
cena(s9, cenario="cozinha", paleta="cobalto", luz="dia", transicao="wipe_diagonal", deriva=0, elementos=[
    dict(id="ana", **ANA, ancora="balcao", dx=0.15, escala=0.8, olhos_lado=1, expressao="neutro", acoes=[dict(em=qt - 0.1, faz="expressao", para="surpreso")]),
    dict(id="cafe", tipo="icone", qual="cafe", x=0.38, y=0.5625, escala=1.15, desvio=210, poca=0.6, camada="topo",
         acoes=[dict(em=s9 + 0.1, faz="muda", prop="poca", para=1.0, dur=1.2)]),
    dict(id="cont", tipo="contador", x=0.5, y=0.155, valor=3, prefixo="COPOS ERRADOS: ", tam=74, cor="#FFD84A", acoes=[
        dict(em=qt - 0.45, faz="conta", para=4, dur=0.3, som="tique"), dict(em=qt - 0.12, faz="soco", som="errado")]),
    tx("t22", 0.62, 0.23, "COPO DE CAFÉ", 56, w(9, "copo") - 0.05, fundo="#1F5FD1", rot=-2, som="pop2"),
    pipo(0.91, 0.535, acoes=[dict(em=qt, faz="squash")]),
])
# ---------------- L10: noite, liga pra mãe
s10 = ls(10)
cena(s10, cenario="sala", paleta="petroleo", luz="noite", chuva=True, chuva_forca=1.3, transicao="flash_cor", deriva=0, elementos=[
    dict(id="ana", **ANA, ancora="sofa_assento", escala=0.85, pose="sentado", assento=False, segura="celular", olhos_lado=1, expressao="triste",
         acoes=[dict(em=w(10, "cansada") - 0.1, faz="expressao", para="cansado")]),
    tx("t23", 0.5, 0.115, "NO FIM DO DIA", 66, w(10, "fim") - 0.1, fundo="#1A0F24", rot=-2, som="pop"),
    tx("t24", 0.5, 0.215, "LIGA PRA MÃE", 56, w(10, "liga") - 0.05, fundo="#2A7DE1", rot=2, som="pop3"),
    pipo(0.9, 0.535, boca="triste", acoes=[dict(em=s10 + 0.5, faz="olha", para="baixo")]),
])
# ---------------- L11: casa da mãe
s11 = ls(11)
cena(s11, cenario="cozinha", paleta="laranja", luz="tarde", transicao="flash_cor", deriva=0, elementos=[
    dict(id="mae", **MAE, ancora="balcao", escala=0.85, expressao="neutro", acoes=[dict(em=w(11, "ri") - 0.1, faz="expressao", para="gargalhada")]),
    tx("t25", 0.5, 0.135, "A MÃE RI", 84, w(11, "mae") - 0.05, fundo="#E8452C", rot=-2),
    pipo(0.1, 0.535, acoes=[dict(em=s11 + 0.5, faz="olha", para="dir")]),
])
m2 = w(11, "mae", 1) - 0.12
cena(m2, cenario="cozinha", paleta="rosa", luz="tarde", deriva=0, elementos=[
    dict(id="mae", **MAE, ancora="balcao", escala=0.85, expressao="feliz", pose="apontando", aponta_para=[200, -200]),
    tx("t26", 0.5, 0.135, "MÃE JÁ NASCE\nCOM OLHO DO LADO", 56, m2 + 0.1, fundo="#1F5FD1", rot=-2, som="pop3"),
    pipo(0.9, 0.535, acoes=[dict(em=m2 + 0.6, faz="sobrancelha", para=0.9)]),
])
ve = w(11, "ve") - 0.12
fog, por, voc = w(11, "fogao"), w(11, "porta"), w(11, "voce")
tud = w(11, "tudo")
cena(ve, cenario="cozinha", paleta="laranja", luz="tarde", deriva=0, elementos=[
    dict(id="lq", tipo="icone", qual="leque", x=0.5, y=0.4, campo=360, raio=430, pode_sobrepor=True,
         acoes=[dict(em=ve + 0.05, faz="entra", jeito="pop", som="whoosh")]),
    dict(id="pt", tipo="porta", x=0.14, y=0.4, largura=170, altura=360, cor="#8A5A3A", dentro="#FFE7B0", acoes=[
        dict(em=por, faz="muda", prop="abre", para=1.0, dur=0.5, som="porta")]),
    dict(id="mae", **MAE, x=0.5, y=0.45, escala=0.8, expressao="feliz", acoes=[
        dict(em=fog, faz="olha", para="dir"), dict(em=por, faz="olha", para="esq"), dict(em=voc, faz="olha", para="cima")]),
    dict(id="fq", tipo="bloco", camada="meio", x=0.5, y=0.145, largura=190, altura=230, cor="#FFF8EC", acoes=[dict(em=voc - 0.05, faz="entra", jeito="pop", som="pop2")]),
    dict(id="fa", **ANA, x=0.5, y=0.17, escala=0.2, expressao="feliz", olhos_lado=1, acoes=[dict(em=voc - 0.05, faz="entra", jeito="pop")]),
    tx("t27", 0.82, 0.33, "FOGÃO", 56, fog - 0.05, fundo="#E8452C", rot=3, som="pop3"),
    tx("t28", 0.17, 0.2, "PORTA", 56, por - 0.05, fundo="#1F5FD1", rot=-3, som="pop3"),
    tx("t29", 0.5, 0.25, "VOCÊ", 56, voc - 0.05, fundo="#2E9E4A", rot=2, som="pop3"),
    pipo(0.1, 0.57, acoes=[dict(em=ve + 0.5, faz="olha", para="dir")]),
])
# ESTOURO em 'tudo'
cena(tud - 0.06, cenario="chapado", padrao="raios_hq", paleta="laranja", transicao="flash_cor", deriva=0, elementos=[
    dict(id="lq", tipo="icone", qual="leque", x=0.5, y=0.43, campo=360, raio=470, pode_sobrepor=True, cor="#FFFFFF"),
    dict(id="mae", **MAE, x=0.5, y=0.45, escala=0.8, expressao="gargalhada"),
    dict(id="pipo", tipo="pipo", x=0.8, y=0.52, escala=0.6, acoes=[dict(em=tud, faz="estoura", som="estouro"), dict(em=tud + 0.4, faz="pula", altura=40)]),
    tx("t30", 0.5, 0.135, "TUDO AO\nMESMO TEMPO", 62, tud + 0.05, fundo="#E8452C", rot=-2, som="pop2"),
], acoes=[dict(em=tud, faz="flash"), dict(em=tud, faz="treme", dur=0.3, forca=14), dict(em=tud, faz="soco", forca=0.14)])
# ---------------- L12: caçador x quem cuida
s12 = ls(12)
cena(s12, cenario="chapado", padrao="formas", paleta="mostarda", transicao="zoom_blur", deriva=0, elementos=[
    dict(id="sp", tipo="split", x=0.5, y=0.37, altura=800, meio="VS", tam_rotulo=56, acoes=[dict(em=s12 + 0.05, faz="entra", jeito="pop", som="pop")], paineis=[
        dict(cenario="cretaceo", luz="tarde", rotulo="CAÇADOR", foco=[0.5, 0.42], zoom=1.3, elementos=[
            dict(id="lqr", tipo="icone", qual="leque", x=0.56, y=0.36, campo=45, raio=420, orient=90, cor="#E8452C", pode_sobrepor=True),
            dict(id="rex", tipo="bicho", especie="tiranossauro", vista="perfil", x=0.45, y=0.40, escala=1.0, expressao="neutro")]),
        dict(cenario="cozinha", luz="tarde", rotulo="QUEM CUIDA", foco=[0.574, 0.42], zoom=1.5, elementos=[
            dict(id="lqm", tipo="icone", qual="leque", x=0.574, y=0.42, campo=360, raio=330, cor="#FFD84A", pode_sobrepor=True),
            dict(id="mae", **MAE, x=0.574, y=0.45, escala=0.75, expressao="feliz")])]),
    pipo(0.1, 0.545, forma="pipoca", boca="sorriso"),
])
qc = w(12, "quem") - 0.1
cena(qc, cenario="cozinha", paleta="laranja", luz="tarde", deriva=0, elementos=[
    dict(id="lq", tipo="icone", qual="leque", x=0.5, y=0.4, campo=360, raio=430, pode_sobrepor=True),
    dict(id="mae", **MAE, x=0.5, y=0.45, escala=0.8, expressao="feliz"),
    tx("t31", 0.5, 0.115, "QUEM CUIDA\nOLHA EM VOLTA", 60, qc + 0.1, fundo="#2E9E4A", rot=-2, som="pop2"),
    pipo(0.9, 0.545, forma="pipoca", boca="sorriso", acoes=[dict(em=qc + 0.3, faz="pula", altura=30)]),
])
# ---------------- L13: foto de família + lição
s13 = ls(13)
cena(s13, cenario="chapado", padrao="gradiente_vivo", paleta="mostarda", transicao="flash_cor", deriva=0, elementos=[
    dict(id="fm", tipo="bloco", camada="meio", x=0.5, y=0.34, largura=940, altura=580, cor="#FFF8EC", rot=-1.5, acoes=[dict(em=s13 + 0.05, faz="entra", jeito="pop", som="slide")]),
    dict(id="pb", tipo="bicho", especie="pombo", vista="frente", olhos="lado", x=0.23, y=0.34, escala=0.62, acoes=[dict(em=s13 + 0.2, faz="entra", jeito="pop", som="pop2")]),
    dict(id="rx", tipo="bicho", especie="tiranossauro", vista="frente", x=0.5, y=0.33, escala=0.58, acoes=[dict(em=s13 + 0.55, faz="entra", jeito="pop", som="pop3")]),
    dict(id="an", **ANA, x=0.78, y=0.33, escala=0.46, olhos_lado=1, expressao="feliz", acoes=[dict(em=s13 + 0.9, faz="entra", jeito="pop", som="pop2")]),
    tx("t32", 0.5, 0.125, "CADA OLHO FICA DO\nJEITO QUE A VIDA PEDIU", 56, s13 + 0.1, fundo="#1A0F24", rot=-1, som="pop"),
    tx("t33", 0.33, 0.56, "FOTO DE FAMÍLIA", 56, w(13, "pediu") - 0.2, fundo="#E8452C", rot=2, som="pop3"),
    dict(id="lp", tipo="icone", qual="lupa", x=0.68, y=0.545, escala=0.5, rot=-8, acoes=[dict(em=s13 + 0.3, faz="entra", jeito="pop", som="pop")]),
    pipo(0.86, 0.54, esc=0.5, forma="pipoca", boca="sorriso"),
])
# ---------------- L14: manda pra mãe
s14 = ls(14)
mae_t = w(14, "mae")
cena(s14, cenario="chapado", padrao="formas", paleta="menta", transicao="wipe_diagonal", deriva=0, elementos=[
    dict(id="msg", tipo="icone", qual="msg", x=0.5, y=0.33, escala=0.6, envia=0.0, acoes=[
        dict(em=s14 + 0.05, faz="entra", jeito="pop", som="pop"),
        dict(em=mae_t, faz="muda", prop="envia", para=1.0, dur=0.8, som="whoosh")]),
    tx("t34", 0.5, 0.115, "MANDA PRA SUA MÃE", 56, w(14, "manda") - 0.05, fundo="#E8452C", rot=-2),
    pipo(0.88, 0.535, esc=0.5, forma="pipoca", boca="sorriso", aponta_para=[-150, -120]),
])
el = w(14, "ela") - 0.1
cena(el, cenario="chapado", padrao="gradiente_vivo", paleta="rosa", deriva=0, elementos=[
    dict(id="mae", **MAE, x=0.5, y=0.43, escala=1.0, expressao="feliz", acoes=[dict(em=w(14, "ve") + 0.05, faz="expressao", para="charmoso", som="fofo")]),
    tx("t35", 0.5, 0.115, "ELA VÊ TUDO", 84, el + 0.1, fundo="#1A0F24", rot=-2),
    pipo(0.9, 0.545, esc=0.5, forma="pipoca", boca="sorriso"),
])
# ---------------- L15: fim
s15 = ls(15)
cena(s15, cenario="chapado", padrao="gradiente_vivo", paleta="cobalto", transicao="flash_cor", deriva=0, elementos=[
    dict(id="hu", **ANA, x=0.27, y=0.28, escala=0.5, expressao="neutro", acoes=[dict(em=s15 + 0.1, faz="entra", jeito="pop", som="pop")]),
    dict(id="pbf", tipo="bicho", especie="pombo", vista="frente", olhos="lado", x=0.73, y=0.28, escala=0.55, acoes=[dict(em=s15 + 0.2, faz="entra", jeito="pop", som="pop2")]),
    dict(id="b1", tipo="bloco", x=0.27, y=0.43, largura=420, altura=170, cor="#1F5FD1", texto="NA FRENTE", tam=56, acoes=[dict(em=w(15, "frente") - 0.1, faz="entra", jeito="pop", som="pop2")]),
    dict(id="b2", tipo="bloco", x=0.73, y=0.43, largura=420, altura=170, cor="#E8452C", texto="DO LADO", tam=56, acoes=[dict(em=w(15, "lado") - 0.1, faz="entra", jeito="pop", som="pop3")]),
    tx("t36", 0.5, 0.115, "FIM DA SÉRIE", 76, s15 + 0.15, fundo="#1A0F24", rot=-2, som="pop2"),
    pipo(0.5, 0.545, esc=0.5, forma="pipoca", boca="sorriso", aponta_para=[-170, -60], acoes=[
        dict(em=w(15, "lado"), faz="muda", prop="aponta_para", para=[170, -60])]),
])

# ---------------- som (O3)
SF = "assets/sfx/"
AV = "assets/musica/adventure-intro-title-cinematic-epic/Adventure%20Theme%20Intro.wav"
tud_t = tud
sfx = []
# whoosh em cortes (menos no estouro)
for c in cenas[1:]:
    if abs(c["em"] - (tud - 0.06)) < 0.01: continue
    sfx.append([SF + "air-whoosh/whoosh_1passada.ogg", round(c["em"] - 0.1, 2), 0.2])
sfx += [
    [[SF + "100-cc0-sfx-2/sfx100v2_loop_water_01.ogg", 0, 1.8, 0.15], 0.2, 0.30],
    [[SF + "100-cc0-sfx-2/sfx100v2_loop_water_01.ogg", 0, 1.4, 0.15], s9 + 0.1, 0.30],
    [SF + "memes/errado.ogg", 1.5, 0.30],
    [SF + "memes/grilo.ogg", orl + 0.15, 0.55],
    [SF + "memes/errado.ogg", w(7, "agulha") + 0.3, 0.245],
    [SF + "memes/errado.ogg", 29.60, 0.15],
    [SF + "memes/ohh.ogg", imp + 0.3, 0.25],
    [[SF + "rain-long-thunder/rain-thunder.ogg", 3, 3.2, 0.3], s10 + 0.05, 0.45],
    [SF + "olhos-cc0/pombo.ogg", s1 + 0.3, 0.4],
    [SF + "olhos-cc0/pombo.ogg", s15 + 0.3, 0.4],
    [SF + "100-cc0-sfx-2/sfx100v2_footstep_01.ogg", s6 + 0.5, 0.3],
    [SF + "100-cc0-sfx-2/sfx100v2_footstep_02.ogg", s6 + 1.0, 0.3],
    [SF + "100-cc0-sfx-2/sfx100v2_footstep_01.ogg", s6 + 1.5, 0.3],
    [SF + "100-cc0-sfx-2/sfx100v2_footstep_02.ogg", s6 + 2.0, 0.3],
    [SF + "memes/riser.ogg", round(tud - 0.4 - 2.07, 2), 0.55],
    [SF + "75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", tud, 0.9],
    [SF + "3-pop-sounds/pop2.ogg", tud, 1.0],
    [SF + "air-whoosh/whoosh_1passada.ogg", tud, 0.35],
    [SF + "memes/risada.ogg", m2 + 0.2, 0.25],
    [[AV, 13.0, round(le(15) - tud + 0.3, 2), 0.5], tud, 0.105],
]
out = dict(paleta="cobalto", musica="misterio", musica_inicio=10, whoosh_nos_cortes=False, volume_whoosh=0.22,
           silencios=[[round(tud - 0.4, 2), round(le(15) + 3, 2)]], sfx=sfx, cauda=0.08, cenas=cenas)
json.dump(out, open(f"{WORK}/cenas.json", "w"), ensure_ascii=False, indent=1)
print("cenas", len(cenas), "estouro", tud)
