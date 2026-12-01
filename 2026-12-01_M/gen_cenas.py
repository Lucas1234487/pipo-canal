"""Gera cenas.json do ep023 (M, golpe da voz clonada) com o MOLDE do pilar M (kit2d/moldes/M.py): UMA cozinha de adulto à noite do começo ao fim.
Posições do cenário em coordenadas de MUNDO (px de 1080x1920); objetos de sobreposição (onda com rosto, dado, contador, balões) em coordenadas de TELA."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit2d"))
from moldes.M import MoldeM

WORK = HERE
TM = json.load(open(f"{WORK}/timing.json"))
m = MoldeM(TM)
tw, lin = m.tw, m.lin

MX = 540                      # onde a mãe pisa (mundo, x)
RELOGIO = (960, 600)          # relógio do cenário (o desenho `relogio_cozinha` cobre ele)
FACE = (0.80, 0.31)           # centro do rosto do estranho na tela
PIPO_X = 720                  # Pipo em pé no balcão (mundo, x)


def ov(c, id, tipo, sx, sy, s, motivo, **kw):
    """Objeto de sobreposição (centro em coordenadas de TELA), por cima de tudo."""
    return m.obj(c, id, tipo, sx, sy, s, plano="frente", parede=True, flutua=motivo, **kw)


def rosto(c, u=1.0, fumaca=0.0, acoes=None, sx=FACE[0], sy=FACE[1], s=1.3):
    return ov(c, "face", "onda_rosto", sx, sy, s, "onda sonora desenhada que sai do celular", u=u, fumaca=fumaca, acoes=acoes or [])


def contador(c, v0, v1, t0, dur, em_entra=None):
    ac = [dict(em=t0, faz="muda", prop="valor", para=v1, dur=dur, curva="linear")]
    if em_entra is not None:
        ac.insert(0, dict(em=em_entra, faz="entra", jeito="pop", som="pop2", volume=0.3))
    return ov(c, "cont", "contador", 0.835, 0.125, 1.0, "contador desenhado preso à tela (ícone)", valor=v0, acoes=ac)


def relogio(c, giro=0.0, acoes=None, hora0=200):
    return m.O(c, "rel", "relogio_cozinha", RELOGIO[0], RELOGIO[1], 1.0, parede=True, giro=giro, hora0=hora0, acoes=acoes or [], flutua="pendurado na parede")


def cel_balcao(c, wx, tela, s=0.9, id="cel", **kw):
    return m.O(c, id, "celular_pe", wx, 1100 + 6, s, plano="frente", sobre="balcao", tela=tela, **kw)


def PANO(c, wx=400):
    """Bule de chá em cima do balcão (primeiro plano, com sombra de contato)."""
    return m.O(c, "bule", "bule", wx, 1100 + 8, 0.8, plano="frente", sobre="balcao")


def pipo(c, acoes=None, forma="pipoca", wx=PIPO_X, s=0.5, olhar="esq", boca="o"):
    """Pipo no piso, na frente do armário do balcão, de olhos arregalados (palpebra 0, sobrancelha alta); `boca` o (susto) ou sorriso."""
    return m.pipo_piso(c, wx, s, acoes=acoes or [], forma=forma, olhar=olhar, palpebra=0.0, sobrancelha=1.2, boca=boca)


def ima(c, em=None):
    return m.O(c, "ima", "ima_palavra", 195, 585, 1.0, parede=True, flutua="preso na geladeira por ímã",
               acoes=[dict(em=em, faz="entra", jeito="pop", som="pop", volume=0.3)] if em is not None else [])


# =========================================================== S0 (0 - 2.55): QUADRO 0, conflito que funciona MUDO
c = m.cam_balcao(1.6, 0.5)
t_pix, t_so = tw(0, "Pix"), tw(0, "Só")
m.cena(0, c, "Essa é a voz da sua filha pedindo Pix (celular tocando FILHA; da onda sonora sai o rosto de um estranho)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "surpreso", acoes=[dict(em=0.01, faz="expressao", para="surpreso"), dict(em=t_pix, faz="expressao", para="assustado")]),
     pipo(c, forma=None, acoes=[dict(em=0.3, faz="olha", para="esq"), dict(em=t_pix, faz="treme", dur=0.4, forca=4)])]),
    frente=[rosto(c, acoes=[dict(em=0.02, faz="entra", jeito="pop", som=None)]),
            PANO(c)],
    textos=[m.T(c, "t1", "NÃO É ELA", 0.5, 0.115, 0.02, tam=100, cor="#FF5A6E", som="pop2")])

# =========================================================== S0b (2.55 - 3.92): "Só que não é ela" (mais perto)
c = m.cam_balcao(1.6, 0.5)
t_nao, t_ela = tw(0, "não"), tw(0, "ela")
m.cena(2.55, c, "Só que não é ela (o rosto do estranho na onda sorri)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "assustado", acoes=[dict(em=t_ela, faz="expressao", para="surpreso")]),
     pipo(c, forma=None, acoes=[dict(em=2.6, faz="olha", para="esq"), dict(em=t_nao, faz="pula", altura=10)])]),
    frente=[rosto(c, sx=0.82, sy=0.30, s=1.2)],
    textos=[m.T(c, "t1", "VOZ FALSA", 0.5, 0.115, 2.6, tam=100, cor="#FF5A6E", som="pop2")])

# =========================================================== S1a (3.92 - 6.39): "Pesquisadores clonaram uma voz usando só..." (Pipo treme)
c = m.cam_balcao(1.6, 0.5)
t_clo, t_tres, t_seg = tw(1, "clonaram"), tw(1, "três"), tw(1, "segundos")
m.cena(lin(1), c, "Pesquisadores clonaram uma voz (a onda copia o rosto)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "surpreso", acoes=[dict(em=t_clo, faz="expressao", para="nervoso")]),
     pipo(c, forma=None, acoes=[dict(em=lin(1), faz="olha", para="esq"), dict(em=t_tres - 0.7, faz="treme", dur=0.7, forca=6)])]),
    frente=[rosto(c), PANO(c)],
    textos=[m.T(c, "t1", "VOZ CLONADA", 0.5, 0.115, t_clo, tam=92, cor="#FFD23F", som="pop")])

# =========================================================== S1b (6.39 - 7.92): PIPO ESTOURA em "três segundos"; dado GRANDE
c = m.cam_balcao(1.6, 0.5)
t_aud = tw(1, "áudio")
m.cena(t_tres - 0.07, c, "três segundos de áudio (dado grande: 3 SEGUNDOS pra clonar uma voz, fonte McAfee)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "surpreso", acoes=[dict(em=t_tres + 0.1, faz="expressao", para="surpreso")]),
     pipo(c, forma=None, acoes=[dict(em=t_tres - 0.07, faz="estoura", som="estouro", volume=0.6), dict(em=t_tres + 0.5, faz="pula", altura=22)])]),
    frente=[ov(c, "aud", "faixa_audio", 0.80, 0.40, 0.5, "barras de áudio desenhadas", ate=0.0, vetor=[0, -200],
               acoes=[dict(em=t_tres + 0.15, faz="muda", prop="ate", para=1.0, dur=1.1, curva="linear")]),
            PANO(c)],
    textos=m.dado(c, "d", "3 SEGUNDOS", "pra clonar uma voz", "fonte: McAfee Labs, 2023 (85%)", t_tres - 0.05, sy=0.115, tam=138),
    acoes=[dict(em=t_tres - 0.07, faz="flash", dur=0.22), dict(em=t_tres - 0.07, faz="soco", forca=0.08)])

# =========================================================== S2a (7.92 - 9.3): story no celular (close na mão, balcão embaixo)
c = m.cam_balcao(2.2, 0.38, topo=0.84)
t_vid, t_story = tw(2, "vídeo"), tw(2, "story")
m.cena(lin(2), c, "Um vídeo curto no story (a filha cantando parabéns na tela do celular da mãe)", [], (
    [m.mae(c, MX, 1.2, "surpreso", tela="story", acoes=[dict(em=t_story, faz="expressao", para="nervoso")])]),
    frente=[PANO(c)],
    textos=[m.T(c, "t1", "VÍDEO CURTO NO STORY", 0.5, 0.115, t_vid, tam=70, som="pop")])

# =========================================================== S2b (9.3 - 10.49): a tesoura recorta 3 s e a onda voa pro rosto do estranho
c = m.cam_balcao(1.6, 0.5)
t_pode, t_bas = tw(2, "pode"), tw(2, "bastar")
m.cena(9.3, c, "já pode bastar (a tesoura recorta 3 s do áudio do story e o trecho voa pro estranho)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "nervoso", tela="story", acoes=[dict(em=t_bas, faz="expressao", para="assustado")]),
     pipo(c, acoes=[dict(em=9.4, faz="olha", para="esq"), dict(em=t_bas, faz="squash", forca=0.12)])]),
    frente=[rosto(c, sx=0.80, sy=0.26, s=1.0),
            ov(c, "aud", "faixa_audio", 0.80, 0.44, 0.5, "barras de áudio desenhadas", ate=1.0, tesoura=0.0, voa=0.0, vetor=[170, -250],
               acoes=[dict(em=9.35, faz="muda", prop="tesoura", para=1.0, dur=0.5, curva="linear"), dict(em=t_pode + 0.1, faz="muda", prop="voa", para=1.0, dur=0.6, curva="suave")]),
            PANO(c)],
    textos=[m.T(c, "t1", "JÁ PODE BASTAR", 0.5, 0.115, t_pode, tam=84, cor="#FF5A6E", som="pop2")])

# =========================================================== S3a (10.49 - 11.95): "vem sempre com pressa" (mensagens empilhando, relógio acelerando)
c = m.cam_balcao(1.6, 0.66)
MX3 = 713
t_pre, t_mae = tw(3, "pressa"), tw(3, "mãe")
m.cena(lin(3), c, "E vem sempre com pressa (mensagens empilhando no celular; relógio de parede da cozinha acelerando)", [relogio(c, giro=0.7, hora0=60)], (
    [m.mae(c, MX3, 1.2, "nervoso", tela="msgs", n=0.0, acoes=[dict(em=lin(3) + 0.1, faz="muda", prop="n", para=3.0, dur=1.3, curva="linear")]),
     pipo(c, acoes=[dict(em=lin(3), faz="olha", para="esq"), dict(em=t_pre, faz="treme", dur=0.4, forca=5)], wx=891)]),
    frente=[PANO(c)],
    textos=[m.T(c, "t1", "PRESSA = GOLPE", 0.45, 0.115, t_pre, tam=88, cor="#FF5A6E", som="pop2")])

# =========================================================== S3b (11.95 - 13.71): "mãe, é urgente, não liga" (balões grandes empilhando)
c = m.cam_balcao(1.6, 0.66)
t_urg, t_nao2, t_liga = tw(3, "urgente"), tw(3, "não"), tw(3, "liga")
bal = [ov(c, "b1", "balao_msg", 0.83, 0.35, 0.95, "balão de mensagem desenhado", texto="URGENTE!", tam=56, cor_texto="#E5392E", lado="d",
          acoes=[dict(em=t_urg - 0.1, faz="entra", jeito="pop", som="pop", volume=0.3)]),
       ov(c, "b2", "balao_msg", 0.83, 0.43, 0.95, "balão de mensagem desenhado", texto="NÃO LIGA", tam=56, cor_texto="#E5392E", lado="d",
          acoes=[dict(em=t_nao2 - 0.05, faz="entra", jeito="pop", som="pop", volume=0.3)]),
       ov(c, "b3", "balao_msg", 0.83, 0.51, 0.95, "balão de mensagem desenhado", texto="manda o Pix", tam=50, cor="#FFE0E0", cor_texto="#C2185B", lado="d",
          acoes=[dict(em=t_liga + 0.1, faz="entra", jeito="pop", som="pop", volume=0.3)])]
m.cena(11.95, c, "mãe, é urgente, não liga (balões URGENTE, NÃO LIGA, manda o Pix; relógio acelerando)", [relogio(c, giro=1.4, hora0=120)], (
    [m.mae(c, MX3, 1.2, "assustado", tela="msgs", n=3.0, acoes=[dict(em=t_liga, faz="expressao", para="nervoso")]),
     pipo(c, acoes=[dict(em=12.0, faz="olha", para="esq"), dict(em=t_urg, faz="pula", altura=14)], wx=891)]),
    frente=bal + [PANO(c)],
    textos=[m.T(c, "t1", "PRESSA = GOLPE", 0.45, 0.115, 11.95, tam=88, cor="#FF5A6E", som=None)])

# =========================================================== S4a (13.71 - 14.9): "Então, nos próximos..." (a mãe respira)
c = m.cam_balcao(1.6, 0.5)
t_prox, t_dez = tw(4, "próximos"), tw(4, "dez")
m.cena(lin(4), c, "Então, nos próximos dez segundos (a mãe respira fundo, celular ainda tocando)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "nervoso", tela="chamada", acoes=[dict(em=t_prox, faz="expressao", para="neutro")]),
     pipo(c, acoes=[dict(em=lin(4), faz="olha", para="esq"), dict(em=t_prox, faz="squash", forca=0.1)])]),
    frente=[PANO(c)],
    textos=[])

# =========================================================== S4b (14.9 - 16.47): contador 10 GRANDE, celular apoiado no balcão, Pipo faz "calma"
c = m.cam_balcao(1.6, 0.5)
t_faz = tw(4, "faz")
V = lambda t: round(10 - (t - t_dez) * 1.25, 2)       # o contador desce junto com os passos até 0 em "não é ela"
m.cena(t_dez - 0.05, c, "nos próximos dez segundos, faz isso (contador 10 grande; celular apoiado no balcão)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "neutro", segura=False, acoes=[dict(em=t_dez, faz="expressao", para="neutro")]),
     pipo(c, acoes=[dict(em=t_dez, faz="olha", para="esq"), dict(em=t_faz, faz="pula", altura=14)], wx=PIPO_X)]),
    frente=[contador(c, 10, V(lin(5)), t_dez, lin(5) - t_dez, em_entra=t_dez - 0.05),
            cel_balcao(c, 560, "chamada", 0.9),
            PANO(c)],
    textos=[])

# =========================================================== S5a (16.47 - 17.45): "Desliga." (botão vermelho)
c = m.cam_balcao(1.6, 0.5)
t_des, t_lig = tw(5, "Desliga"), tw(5, "Liga")
m.cena(lin(5), c, "Desliga (a mãe aperta o botão vermelho do celular)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "neutro", tela="chamada", toque=0.0, acoes=[dict(em=t_des + 0.2, faz="muda", prop="toque", para=1.0, dur=0.25), dict(em=t_des, faz="expressao", para="bravo")]),
     pipo(c, acoes=[dict(em=lin(5), faz="olha", para="esq"), dict(em=t_des + 0.2, faz="pula", altura=14)], wx=PIPO_X)]),
    frente=[contador(c, V(lin(5)), V(t_lig), lin(5), t_lig - lin(5)),
            PANO(c)],
    textos=[m.T(c, "t1", "1. DESLIGA", 0.34, 0.115, t_des, tam=70, cor="#FFFFFF", som="pop")])

# =========================================================== S5b (17.45 - 19.92): "Liga você, pro número salvo na agenda"
c = m.cam_balcao(1.6, 0.5)
t_num, t_age = tw(5, "número"), tw(5, "agenda")
m.cena(t_lig - 0.04, c, "Liga você, pro número salvo na agenda (abre a agenda e toca em FILHA, número salvo com foto)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "neutro", tela="agenda", toque=0.0, acoes=[dict(em=t_age, faz="muda", prop="toque", para=1.0, dur=0.3), dict(em=t_num, faz="expressao", para="charmoso")]),
     pipo(c, acoes=[dict(em=t_lig, faz="olha", para="esq"), dict(em=t_num, faz="pula", altura=14)], wx=PIPO_X)]),
    frente=[contador(c, V(t_lig), V(lin(6)), t_lig, lin(6) - t_lig),
            PANO(c)],
    textos=[m.T(c, "t1", "1. DESLIGA", 0.34, 0.115, t_lig - 0.04, tam=70, cor="#9AA4D6", som=None),
            m.T(c, "t2", "2. LIGA PRO SALVO", 0.40, 0.19, t_lig, tam=62, cor="#FFD23F", som="pop2")])

# =========================================================== S6a (19.92 - 21.84): "E pergunta a palavra da família"
c = m.cam_balcao(1.6, 0.5)
t_perg, t_pal, t_fam = tw(6, "pergunta"), tw(6, "palavra"), tw(6, "família")
m.cena(lin(6), c, "E pergunta a palavra da família (balão QUAL É A PALAVRA? e o rosto do estranho na onda sonora)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "charmoso", tela="chamada", acoes=[dict(em=t_pal, faz="expressao", para="neutro")]),
     pipo(c, acoes=[dict(em=lin(6), faz="olha", para="esq"), dict(em=t_pal, faz="pula", altura=14)], wx=PIPO_X)]),
    frente=[rosto(c, sx=0.78, sy=0.25, s=1.05),
            ov(c, "perg", "balao_msg", 0.76, 0.45, 0.95, "balão de pergunta desenhado", texto="QUAL É A PALAVRA?", tam=40, cor="#FFF3C4", cor_texto="#2A2342", lado="e",
               acoes=[dict(em=t_pal - 0.1, faz="entra", jeito="pop", som="pop", volume=0.3)]),
            contador(c, V(lin(6)), V(tw(6, "Quem")), lin(6), tw(6, "Quem") - lin(6)),
            PANO(c)],
    textos=[])

# =========================================================== S6b (21.84 - 23.47): o rosto se desfaz em fumaça; a filha de verdade na tela
c = m.cam_balcao(1.6, 0.5)
t_qu, t_sabe, t_nao3, t_ela3 = tw(6, "Quem"), tw(6, "sabe"), tw(6, "não", 2), tw(6, "ela", 1)
m.cena(t_qu - 0.04, c, "Quem não sabe, não é ela (o rosto do estranho vira fumaça; a filha verdadeira, em casa, na tela)", [relogio(c)], (
    [m.mae(c, MX, 1.2, "neutro", tela="chamada", acoes=[dict(em=t_ela3 - 0.05, faz="muda", prop="tela", para="filha"), dict(em=t_ela3, faz="expressao", para="feliz")]),
     pipo(c, acoes=[dict(em=t_qu, faz="olha", para="esq"), dict(em=t_ela3, faz="pula", altura=24)], wx=PIPO_X, boca="sorriso")]),
    frente=[rosto(c, sx=0.78, sy=0.27, s=1.05, acoes=[dict(em=t_nao3 - 0.1, faz="muda", prop="fumaca", para=1.0, dur=0.7, curva="suave", som="apito_desce", volume=0.3)]),
            contador(c, V(t_qu), 0, t_qu, V(t_qu) / 1.25),
            PANO(c)],
    textos=[m.T(c, "t1", "QUEM NÃO SABE,", 0.34, 0.115, t_qu, tam=64, cor="#FFFFFF", som="pop"),
            m.T(c, "t2", "ELA ESTÁ EM CASA", 0.42, 0.18, t_nao3 - 0.1, tam=62, cor="#52E0A1", som="pop2")])

# =========================================================== S7a (23.47 - 25.1): "Sua família já tem uma?" (o ímã na geladeira)
c = m.cam_balcao(1.55, 0.40)
MX7 = 516
t_fam2, t_tem = tw(7, "família"), tw(7, "tem")
m.cena(lin(7), c, "Sua família já tem uma? (ímã na geladeira: PALAVRA DA FAMÍLIA com as letras escondidas)", [ima(c, lin(7) + 0.1)], (
    [m.mae(c, MX7, 1.2, "charmoso", segura=False, acoes=[dict(em=t_tem, faz="expressao", para="feliz")])]),
    frente=[PANO(c, 380)],
    textos=[m.T(c, "t1", "SUA FAMÍLIA JÁ TEM?", 0.5, 0.115, t_fam2, tam=68, cor="#FFD23F", som="pop")])

# =========================================================== S7b (25.1 - fim): FINAL, grupo FAMÍLIA, vídeo sendo enviado (Pipo, celular e ímã)
c = m.cam_balcao(1.55, 0.40)
t_man, t_grp, t_hoje = tw(7, "Manda"), tw(7, "grupo"), tw(7, "hoje")
m.cena(t_man - 0.05, c, "Manda esse vídeo no grupo e combina hoje (celular apoiado no balcão com o grupo FAMÍLIA e o vídeo sendo enviado; ímã PALAVRA DA FAMÍLIA)", [ima(c)], (
    [pipo(c, acoes=[dict(em=t_man, faz="olha", para="esq"), dict(em=t_hoje, faz="pula", altura=18)], wx=635, s=0.55)]),
    frente=[cel_balcao(c, 470, "grupo", 1.3, envio=0.0, acoes=[dict(em=t_man + 0.2, faz="muda", prop="envio", para=1.0, dur=1.2, curva="linear")]), PANO(c, 360)],
    textos=[m.T(c, "t1", "MANDA NO GRUPO", 0.55, 0.115, t_man, tam=84, cor="#FFD23F", som="pop2"),
            m.T(c, "t2", "DA FAMÍLIA", 0.55, 0.19, t_grp, tam=84, cor="#FFFFFF", som="pop")])


t_tres = tw(1, "três")
SF = "assets/sfx/100-cc0-sfx-2/"
sfx = [
    ["assets/sfx/memes/toque.wav", 0.0, 0.22],                                                   # quadro 0: toque de celular baixo sob a voz
    ["assets/sfx/memes/glitch.ogg", tw(0, "não"), 0.6],                                         # "não é ela": a voz do rosto falha
    ["assets/sfx/memes/glitch.ogg", tw(1, "clonaram"), 0.5],
    ["assets/sfx/memes/riser.ogg", round(t_tres - 1.6, 2), 0.7],
    ["assets/sfx/75-cc0-breaking-falling-hit-sfx/bfh1_hit_07.ogg", round(t_tres - 0.07, 2), 0.35],
    ["assets/sfx/3-pop-sounds/pop2.ogg", round(t_tres - 0.07, 2), 0.6],
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", 9.35, 0.2],                                      # tesoura
    [SF + "sfx100v2_metal_hit_01.ogg", 9.45, 0.9],
    ["assets/sfx/air-whoosh/whoosh_1passada.ogg", round(t_pode + 0.1, 2), 0.25],                  # o trecho voa pro estranho
    ["assets/sfx/escritorio-cc0/msg.wav", lin(3) + 0.15, 0.4], ["assets/sfx/escritorio-cc0/msg.wav", lin(3) + 0.55, 0.4], ["assets/sfx/escritorio-cc0/msg.wav", lin(3) + 0.95, 0.4],
    ["assets/sfx/escritorio-cc0/msg.wav", t_urg, 0.4], ["assets/sfx/escritorio-cc0/msg.wav", t_nao2, 0.4], ["assets/sfx/escritorio-cc0/msg.wav", t_liga + 0.1, 0.4],
    ["assets/sfx/memes/dundun.ogg", lin(4) - 0.05, 0.5],
    [SF + "sfx100v2_switch_01.ogg", t_des + 0.2, 1.0],                                           # botão vermelho
    ["assets/sfx/escritorio-cc0/tum.wav", t_age, 0.25],                                            # toque em FILHA
    ["assets/sfx/memes/certo.ogg", t_ela3, 0.35],                                                 # filha de verdade
    ["assets/sfx/80-cc0-creature-sfx/cute_02.ogg", t_ela3 + 0.05, 0.3],
    ["assets/sfx/escritorio-cc0/msg.wav", t_man + 0.2, 0.45], ["assets/sfx/air-whoosh/whoosh_1passada.ogg", t_man + 1.2, 0.25],   # vídeo enviado
    ["assets/sfx/3-pop-sounds/pop3.ogg", t_hoje, 0.35],
    [["assets/musica/cinematic-percussion-loop/Cinematic%20percussion%20loop%202.wav", 0, 12.0, 0.4], 13.6, 0.05],   # a trilha vira tom firme quando a mãe age
    [["assets/musica/cinematic-percussion-loop/Cinematic%20percussion%20loop%202.wav", 0, 2.4, 0.6], 25.6, 0.05],
]
CFG = m.monta(sfx=sfx, musica="misterio", silencios=[[round(t_tres - 0.32, 2), round(t_tres + 0.2, 2)], [round(lin(4) - 0.1, 2), 60]], musica_ganho=1.8)
for e in m.valida(aviso=True):
    print("VALIDA:", e)
m.salva(CFG, WORK)
print("cenas:", len(m.cenas))
