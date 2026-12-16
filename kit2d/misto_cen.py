"""Cenários do estilo misto (03/12): versões chapadas e limpas de cada lugar, na estética do estilo4 aprovado.
Fundo de cor sólida, uma faixa de chão ou balcão, poucas formas grandes (um círculo atrás de quem fala), muito espaço vazio.
Sem gradiente, holofote, confete, textura nem tinta de luz. Formas de cenário sem contorno (o contorno marinho fica nos
personagens e objetos). As alturas de chão, assento e balcão e as âncoras são as mesmas dos cenários originais.
Só é usado quando estilo.MISTO; o estilo clássico não passa por aqui."""
import math
import random
from estilo import W, H, hexc, mix

CREAM, CREAM_D, CREAM_DD = hexc("#F4EBDC"), hexc("#E3D6C0"), hexc("#D2C3A8")
NAVY, NAVY2, NAVY3 = hexc("#1E2A4A"), hexc("#26355C"), hexc("#31426F")
TEAL, TEAL_D, TEAL_L = hexc("#2A9D8F"), hexc("#238579"), hexc("#9ED8CE")
YEL, YEL_D, YEL_L = hexc("#F5C033"), hexc("#DDA21F"), hexc("#FFD663")
CORAL, CORAL_D = hexc("#F05D4E"), hexc("#CF4638")


# ------------------------------------------------------------------ primitivas chapadas (sem contorno)
def ret(ctx, x, y, w, h, cor, r=0, a=1.0):
    ctx.new_path()
    if r <= 0:
        ctx.rectangle(x, y, w, h)
    else:
        r = min(r, w / 2, h / 2)
        ctx.new_sub_path()
        ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    ctx.set_source_rgba(*cor, a); ctx.fill()


def circ(ctx, x, y, r, cor, a=1.0):
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*cor, a); ctx.fill()


def elip(ctx, x, y, rx, ry, cor, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*cor, a); ctx.fill()


def poli(ctx, pts, cor, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*cor, a); ctx.fill()


def parede(ctx, cor):
    ctx.set_source_rgb(*cor); ctx.paint()


def chao(ctx, y0, cor, friso=None, friso_h=18):
    ret(ctx, -40, y0, W + 80, H - y0 + 80, cor)
    if friso:
        ret(ctx, -40, y0 - friso_h, W + 80, friso_h, friso)


def pontinhos(ctx, S, cor, n=6, area=(40, 160, W - 80, 520), a0=0.3):
    """Poucos pontinhos piscando (as 'estrelas' do estilo4), nunca confete."""
    r = random.Random(S.seed * 31 + 7)
    for i in range(n):
        x = area[0] + r.random() * area[2]; y = area[1] + r.random() * area[3]
        circ(ctx, x, y, r.choice((4, 5, 6)), cor, a0 + 0.22 * (1 + math.sin(S.tv * 3 + i)) / 2)


def foco(S, padrao=(540, 760)):
    """Onde está o personagem principal (para o círculo grande atrás dele): primeiro humano, pipo ou bicho da cena."""
    for e in S.opts.get("elementos", []) or []:
        if e.get("tipo") in ("humano", "pipo", "bicho") and isinstance(e.get("x"), (int, float)) and isinstance(e.get("y"), (int, float)):
            return e["x"] * W, e["y"] * H
    return padrao


# ------------------------------------------------------------------ chapado (fundo abstrato): cor sólida + uma forma grande
# O padrão pedido no roteiro vira um motivo chapado parecido (sem animação pesada, sem gradiente); sem padrão, o motivo sai da paleta.
MOTIVO_PADRAO = {"gradiente_vivo": "meia_lua", "raios_hq": "faixas", "bokeh": "bolas", "formas": "formas", "halftone": "pontos",
                 "ondas": "onda", "espiral": "anel", "luzes": "bolas", "papel_rasgado": "faixas", "grade_retro": "faixas",
                 "ceu": "meia_lua", "espaco": "anel", "cidade": "meia_lua"}
MOTIVOS = ("circulo", "meia_lua", "faixas", "anel", "formas", "onda", "bolas", "pontos")


def _motivo(opts):
    pad = opts.get("padrao")
    if pad in MOTIVO_PADRAO:
        return MOTIVO_PADRAO[pad]
    nome = opts.get("paleta") or "tomate"
    return MOTIVOS[sum(map(ord, nome)) % len(MOTIVOS)]


def chapado(ctx, pal, t, opts, seed=1):
    bg, bg2, d1, d2, d3 = pal
    parede(ctx, bg)
    vida = opts.get("vida", True) is not False
    tv = t if vida else 0.0
    fx, fy = None, None
    for e in opts.get("elementos", []) or []:
        if e.get("tipo") in ("humano", "pipo", "bicho") and isinstance(e.get("x"), (int, float)) and isinstance(e.get("y"), (int, float)):
            fx, fy = e["x"] * W, e["y"] * H
            break
    m = _motivo(opts)
    if m == "circulo":
        cx, cy = (fx, fy) if fx is not None else random.Random(seed).choice(((260, 1500), (820, 1450), (540, 1560)))
        circ(ctx, cx, cy, 400, bg2)
    elif m == "meia_lua":                                   # meia-lua grande nascendo do pé do quadro
        circ(ctx, fx if fx is not None else 540, H + 120, 760, bg2)
    elif m == "faixas":                                     # três faixas largas inclinadas, paradas
        ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate(-0.38)
        for k in (-1, 0, 1):
            ret(ctx, -1400, k * 620 - 130, 2800, 260, bg2)
        ctx.restore()
    elif m == "anel":                                       # anel grosso atrás do personagem
        cx, cy = (fx, fy) if fx is not None else (540, 900)
        ctx.new_path(); ctx.arc(cx, cy, 420, 0, 2 * math.pi); ctx.set_line_width(110); ctx.set_source_rgb(*bg2); ctx.stroke()
        circ(ctx, cx, cy, 250, bg2)
    elif m == "formas":                                     # círculo, quadrado arredondado e triângulo, grandes e quietos
        circ(ctx, 150, 330, 230, bg2)
        ctx.save(); ctx.translate(900, 1500); ctx.rotate(0.3 + 0.03 * math.sin(tv * 0.8))
        ret(ctx, -200, -200, 400, 400, bg2, r=60); ctx.restore()
        poli(ctx, [(820, 260), (1080 + 60, 120), (1100, 520)], d1, 0.9)
    elif m == "onda":                                       # faixa ondulada larga no terço de baixo
        y0 = 1380
        pts = [(x, y0 + 70 * math.sin(x / 170 + tv * 0.6)) for x in range(-40, W + 80, 40)]
        poli(ctx, pts + [(W + 40, H + 40), (-40, H + 40)], bg2)
    elif m == "bolas":                                      # poucas bolas grandes chapadas (o bokeh sem desfoque)
        r = random.Random(seed * 7 + 1)
        for k in range(4):
            circ(ctx, r.uniform(80, W - 80), r.uniform(200, H - 200), r.choice((140, 190, 240)), bg2)
    elif m == "pontos":                                     # grade larga de bolinhas
        for j, yy in enumerate(range(140, H, 150)):
            for xx in range(80 + (75 if j % 2 else 0), W, 150):
                circ(ctx, xx, yy, 14, bg2)
    if m != "pontos":
        r = random.Random(seed * 17 + 3)
        for i in range(5):
            x = 60 + r.random() * (W - 120); y = 140 + r.random() * 1500
            if fx is not None and math.hypot(x - fx, y - fy) < 440:
                continue
            circ(ctx, x, y, r.choice((5, 6, 7)), d3, 0.22 + 0.18 * (1 + math.sin(tv * 3 + i)) / 2)


# ------------------------------------------------------------------ festa da firma (C): marinho, bandeirinhas, mesa do bufê chapada
def _bandeirinhas(ctx, S, y=300, n=7, cai=60, x0=-20, x1=W + 20, tam=54, claro=False):
    """Um só cordão de bandeirinhas triangulares (claro=True: parede clara, cordão e cores que aparecem no creme)."""
    cores = (YEL, CORAL, TEAL, NAVY2) if claro else (YEL, CORAL, TEAL, CREAM)
    ctx.new_path(); ctx.set_line_width(4); ctx.set_source_rgba(*(NAVY if claro else CREAM), 0.45 if claro else 0.55)
    pts = [(x0 + (x1 - x0) * k / 40, y + cai * math.sin(math.pi * k / 40)) for k in range(41)]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.stroke()
    for k in range(n):
        u = (k + 0.5) / n
        xa = x0 + (x1 - x0) * u; ya = y + cai * math.sin(math.pi * u)
        bal = 0.05 * math.sin(S.tv * 2.2 + k)
        ctx.save(); ctx.translate(xa, ya); ctx.rotate(bal)
        poli(ctx, [(-tam / 2, 0), (tam / 2, 0), (0, tam * 1.15)], cores[k % len(cores)])
        ctx.restore()


def fundo_festa(ctx, S):
    y0 = 1420
    parede(ctx, NAVY)
    circ(ctx, 540, 860, 470, NAVY2)                         # círculo grande atrás do grupo
    _bandeirinhas(ctx, S, y=250, n=7, cai=70)
    pontinhos(ctx, S, CREAM, n=7, area=(40, 120, W - 80, 1100))
    chao(ctx, y0, NAVY3, friso=None)


def frente_festa(ctx, S):
    """Mesa do bufê baixa (tampo 1625 a 1790, onde ficam travessa, refri e copos), chapada: tampo creme e toalha coral."""
    x0b, x1b, yb = 130, 950, 1625
    x0f, x1f, yf = 30, 1050, 1790
    poli(ctx, [(x0f, yf), (x1f, yf), (x1f, H + 30), (x0f, H + 30)], CORAL)
    ret(ctx, x0f, yf, x1f - x0f, 22, CORAL_D)
    poli(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], CREAM)


# ------------------------------------------------------------------ sala com sofá (M): parede creme, sofá teal em formas simples
def fundo_sala_sofa(ctx, S):
    SX0, SX1, ENC, ASS, BRACO, BASE = 150, 870, 870, 1285, 1165, 1440
    y0 = 1250
    parede(ctx, CREAM)
    circ(ctx, 520, 900, 430, CREAM_D)                       # círculo grande atrás de quem senta
    chao(ctx, y0, CREAM_DD)
    # sofá: encosto, assento, braços e pés
    ret(ctx, SX0 + 40, ENC, SX1 - SX0 - 80, ASS - ENC + 40, TEAL, r=48)
    ret(ctx, SX0 + 60, ASS - 20, SX1 - SX0 - 120, BASE - ASS - 40, TEAL_D, r=26)
    ret(ctx, SX0 + 60, ASS - 20, SX1 - SX0 - 120, 70, TEAL, r=26)                   # almofada do assento
    ret(ctx, (SX0 + SX1) / 2 - 3, ASS - 14, 6, 58, TEAL_D)
    for xa in (SX0 - 10, SX1 - 110):
        ret(ctx, xa, BRACO, 120, BASE - BRACO - 30, TEAL_D, r=40)
        ret(ctx, xa, BRACO, 120, 56, TEAL, r=28)
    for xa in (SX0 + 20, SX1 - 50):
        ret(ctx, xa, BASE - 34, 30, 40, NAVY, r=6)
    elip(ctx, 520, 1640, 470, 150, CREAM_D)                                         # tapete chapado


def frente_sala_sofa(ctx, S):
    """Mesa de centro baixa (tampo 1640 a 1790), em amarelo chapado, sem brilho."""
    x0b, x1b, yb = 300, 800, 1640
    x0f, x1f, yf = 180, 920, 1790
    esp = 50
    for xa in (x0f + 50, x1f - 50):
        ret(ctx, xa - 18, yf + esp - 6, 36, H - yf, YEL_D)
    ret(ctx, x0f, yf, x1f - x0f, esp, YEL_D)
    poli(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], YEL)


# ------------------------------------------------------------------ prédio (H)
def fundo_corredor(ctx, S):
    y0 = 1280
    parede(ctx, CREAM)
    ret(ctx, -20, y0 - 330, W + 40, 330, CREAM_D)            # lambri
    ret(ctx, -20, y0 - 340, W + 40, 10, TEAL)
    chao(ctx, y0, TEAL, friso=TEAL_D, friso_h=16)
    for x in (360, 800):                                     # arandelas: meia-lua amarela num suporte marinho
        ret(ctx, x - 8, 470, 16, 46, NAVY, r=6)
        ctx.new_path(); ctx.arc(x, 470, 34, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(*YEL); ctx.fill()


def fundo_hall(ctx, S):
    y0 = 1300
    parede(ctx, CREAM)
    circ(ctx, 300, 820, 360, CREAM_D)
    chao(ctx, y0, TEAL, friso=TEAL_D, friso_h=16)
    # elevador: moldura marinho, duas folhas creme, visor com o andar
    ret(ctx, 700, 520, 310, y0 - 520, NAVY2, r=10)
    ret(ctx, 724, 548, 126, y0 - 548, TEAL_L, r=4)
    ret(ctx, 860, 548, 126, y0 - 548, TEAL_L, r=4)
    ret(ctx, 800, 440, 110, 56, NAVY, r=10)
    from estilo import texto
    texto(ctx, "3", 855, 470, 40, cor=CORAL, contorno=None, sombra=False)
    ret(ctx, 1024, 860, 30, 76, NAVY2, r=8)
    circ(ctx, 1039, 884, 8, YEL)


def frente_hall(ctx, S):
    """Bancada baixa onde a Pipo se senta (tampo 1560 a 1650), chapada."""
    poli(ctx, [(60, 1560), (700, 1560), (730, 1650), (30, 1650)], CREAM)
    ret(ctx, 30, 1650, 700, 44, CORAL_D)
    for x in (80, 680):
        ret(ctx, x - 18, 1694, 36, H - 1694 + 20, NAVY2)


def fundo_elevador(ctx, S):
    y0 = 1330
    parede(ctx, CREAM_D)
    for k in range(3):                                      # três painéis grandes
        ret(ctx, 70 + k * 330, 160, 280, y0 - 380, CREAM, r=18)
    ret(ctx, -20, y0 - 340, W + 40, 14, TEAL)               # corrimão
    chao(ctx, y0, NAVY2)


def fundo_salao(ctx, S):
    y0 = 1290
    parede(ctx, CREAM)
    circ(ctx, 540, 820, 420, CREAM_D)
    _bandeirinhas(ctx, S, y=150, n=6, cai=40, tam=46, claro=True)
    chao(ctx, y0, TEAL, friso=TEAL_D, friso_h=16)
    # porta do salão (esquerda)
    ret(ctx, 40, y0 - 760, 270, 760, CORAL, r=10)
    circ(ctx, 270, y0 - 340, 12, YEL)
    # bancada com pia à direita (tampo em y0 - 330 = 960, a superfície "bancada" do molde H)
    ret(ctx, 760, y0 - 300, 300, 300, TEAL_D)
    ret(ctx, 744, y0 - 330, 332, 40, CREAM_D, r=8)
    ret(ctx, 810, y0 - 322, 140, 18, NAVY2, r=9, a=0.5)


def frente_salao(ctx, S):
    """Mesa comprida de festa baixa (tampo 1640 a 1780) com toalha creme, chapada."""
    poli(ctx, [(-20, 1780), (1100, 1780), (1100, H + 30), (-20, H + 30)], YEL)
    poli(ctx, [(80, 1640), (1000, 1640), (1100, 1780), (-20, 1780)], CREAM)


def fundo_portaria(ctx, S):
    y0 = 1330
    parede(ctx, NAVY)
    pontinhos(ctx, S, CREAM, n=6, area=(40, 40, W - 80, 160))
    ret(ctx, -20, 220, W + 40, y0 - 220, NAVY2)              # fachada
    for r_ in range(3):
        for c_ in range(4):
            acesa = (r_ * 4 + c_) % 3 == 1
            ret(ctx, 90 + c_ * 250, 290 + r_ * 200, 140, 120, YEL if acesa else NAVY3, r=10)
    ret(ctx, 40, y0 - 440, 520, 440, NAVY3, r=10)            # portaria com a porta de vidro acesa
    ret(ctx, 70, y0 - 410, 220, 410, YEL_L, r=6)
    ret(ctx, 310, y0 - 410, 220, 410, YEL_L, r=6)
    chao(ctx, y0, NAVY3)
    ret(ctx, -20, y0 + 270, W + 40, 30, CREAM_D)             # meio-fio
    ret(ctx, -20, y0 + 300, W + 40, H, NAVY)                 # rua


def fundo_quarto_bebe(ctx, S):
    y0 = 1300
    parede(ctx, TEAL)
    ret(ctx, -20, -20, W + 40, 320, CREAM)                   # forro (de onde cai o pedaço)
    circ(ctx, 380, 900, 360, TEAL_D)
    chao(ctx, y0, CREAM_DD)
    # janela com lua
    ret(ctx, 600, 340, 210, 380, CREAM, r=14)
    ret(ctx, 618, 358, 174, 344, NAVY, r=8)
    circ(ctx, 730, 430, 28, YEL_L); circ(ctx, 744, 420, 24, NAVY)
    elip(ctx, 540, 1440, 340, 74, TEAL_D)                   # tapete onde fica o carrinho
    # berço (esquerda), mesma geometria do original: colunas 40 e 436, grade de 820 a 1130
    for x in (40, 436):
        ret(ctx, x, 740, 40, 560, CREAM, r=10)
    ret(ctx, 56, 820, 400, 30, CREAM, r=8)
    ret(ctx, 56, 1100, 400, 30, CREAM, r=8)
    ret(ctx, 56, 1030, 400, 54, TEAL_L, r=10)                # colchão com manta
    for k in range(11):
        ret(ctx, 70 + k * 38, 850, 16, 250, CREAM, r=6)
    # cômoda (direita), tampo em 990 a 1018, com o abajur de lua em cima
    ret(ctx, 770, 1010, 300, 290, CORAL, r=8)
    for jj in range(3):
        ret(ctx, 790, 1030 + jj * 86, 260, 72, CORAL_D, r=8)
        circ(ctx, 920, 1066 + jj * 86, 9, CREAM)
    ret(ctx, 756, 990, 328, 28, CREAM_D, r=8)
    ret(ctx, 906, 940, 24, 52, CREAM, r=6)
    circ(ctx, 918, 890, 44, YEL_L)


# ------------------------------------------------------------------ cozinha (M): parede chapada e balcão teal como no estilo4
def fundo_cozinha(ctx, S):
    parede(ctx, NAVY if S.luz == "noite" else CREAM)
    circ(ctx, 640, 640, 380, NAVY2 if S.luz == "noite" else CREAM_D)
    chao(ctx, 1430, CREAM_DD)
    # geladeira (esquerda, alta, de 380 a 1430): creme claro com puxadores marinho
    ret(ctx, 50, 380, 290, 1050, hexc("#FBF6EE"), r=34)
    ret(ctx, 50, 656, 290, 8, CREAM_DD)
    ret(ctx, 292, 460, 14, 140, NAVY, r=7); ret(ctx, 292, 720, 14, 200, NAVY, r=7)


def frente_cozinha(ctx, S):
    """Balcão teal (tampo creme em y 1080), como o do estilo4; portas em teal escuro."""
    ret(ctx, 330, 1078, W - 300, 34, CREAM_D)
    ret(ctx, 330, 1110, W - 300, H, TEAL)
    for k in range(4):
        x0 = 368 + k * 180
        ret(ctx, x0, 1150, 160, 270, TEAL_D, r=16)
        ret(ctx, x0 + 60, 1170, 40, 8, NAVY, r=4, a=0.3)


# ------------------------------------------------------------------ sala da vó: parede coral clara, porta à esquerda, mesa de centro baixa
def fundo_sala_vo(ctx, S):
    y0 = 1330
    parede(ctx, CREAM)
    circ(ctx, 640, 880, 400, CREAM_D)
    chao(ctx, y0, CREAM_DD)
    # porta aberta à esquerda (luz do corredor), base no chão
    ret(ctx, 0, y0 - 780, 300, 780, NAVY2, r=8)
    ret(ctx, 22, y0 - 758, 256, 758, YEL_L)
    poli(ctx, [(22, y0 - 758), (90, y0 - 730), (90, y0 - 20), (22, y0)], CORAL)
    elip(ctx, 500, 1560, 460, 110, CREAM_D)                  # tapete


def frente_sala_vo(ctx, S):
    x0b, x1b, yb = 300, 900, 1625
    x0f, x1f, yf = 190, 1010, 1790
    for xa in (x0f + 40, x1f - 40):
        ret(ctx, xa - 18, yf + 40, 36, H - yf, TEAL_D)
    ret(ctx, x0f, yf, x1f - x0f, 48, TEAL_D)
    poli(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], TEAL)
    elip(ctx, (x0b + x1b) / 2, (yb + yf) / 2 + 6, 190, 44, CREAM)   # toalhinha de crochê
    if S.opts.get("sepia"):                                 # lembrança: tom creme por cima de tudo (multiplica), sem sépia marrom
        import cairo
        k = max(0.0, min(1.0, float(S.opts["sepia"])))
        ctx.save(); ctx.set_operator(cairo.OPERATOR_MULTIPLY); ctx.set_source_rgba(*CREAM_DD, 0.45 * k)   # alfa < 0,5: a checagem de rosto coberto não conta como objeto; ctx.paint(); ctx.restore()


# ------------------------------------------------------------------ escrivaninha: parede sólida, encosto da cadeira, mesa grande na frente
def fundo_escrivaninha(ctx, S):
    parede(ctx, TEAL)
    circ(ctx, 760, 470, 330, TEAL_D)
    chao(ctx, 1150, CREAM_DD)
    ret(ctx, 90, 190, 300, 380, CREAM, r=14)                 # janela
    ret(ctx, 110, 210, 260, 340, hexc("#BFE3F0"), r=8)
    circ(ctx, 300, 290, 34, YEL)
    x = S.opts.get("cadeira_x", 400)                         # encosto da cadeira atrás de quem senta
    ret(ctx, x - 175, 590, 350, 560, NAVY2, r=100)
    ret(ctx, x - 145, 622, 290, 490, NAVY3, r=80)


def frente_escrivaninha(ctx, S):
    """Tampo grande em perspectiva (1170 a 1790), como no original, chapado em creme com a borda amarela."""
    x0b, x1b, yb = 24, W - 24, 1170
    x0f, x1f, yf = -60, W + 60, 1790
    esp = 56
    ret(ctx, x0f, yf, x1f - x0f, H - yf + 40, YEL_D)
    ret(ctx, x0f, yf, x1f - x0f, esp, YEL)
    ret(ctx, W / 2 - 70, yf + esp + 50, 140, 26, NAVY, r=13, a=0.35)
    poli(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], CREAM)


# ------------------------------------------------------------------ quarto: parede marinho (noite) ou creme, cama simples, janela
def _coberta_misto(ctx, S):
    ret(ctx, 10, 1090, 760, 260, CORAL, r=50)
    ret(ctx, 10, 1090, 760, 60, hexc("#F58A7E"), r=30)


def fundo_quarto(ctx, S):
    noite = S.ceu == "noite" or S.luz == "noite"
    parede(ctx, NAVY if noite else CREAM)
    circ(ctx, 400, 860, 420, NAVY2 if noite else CREAM_D)
    chao(ctx, 1380, NAVY3 if noite else CREAM_DD)
    ret(ctx, 660, 260, 290, 340, CREAM, r=14)                # janela
    ret(ctx, 678, 278, 254, 304, NAVY2 if noite else hexc("#BFE3F0"), r=8)
    if noite:
        circ(ctx, 860, 350, 32, YEL_L); circ(ctx, 876, 340, 28, NAVY2)
    ret(ctx, 30, 860, 720, 240, TEAL, r=50)                  # cabeceira
    ret(ctx, 70, 990, 280, 140, CREAM, r=60)                 # travesseiro
    _coberta_misto(ctx, S)
    nx, nw = (780, 260) if S.opts.get("quarto_v2") else (800, 220)
    ret(ctx, nx, 1080, nw, 300, TEAL_D, r=14)                 # criado-mudo
    if S.opts.get("quarto_v2"):
        import objetos_quarto as OQ
        ctx.save(); ctx.translate(972, 1080 - OQ.BASE_DESP * 0.5); ctx.scale(0.5, 0.5)
        OQ.desenha_despertador(ctx, {"hora": S.opts.get("hora_despertador", "2:47")}, S.tv, S.pal, S.seed + 91)
        ctx.restore()


def frente_quarto(ctx, S):
    if "cama" in S.ocup:
        _coberta_misto(ctx, S)


VERDE_P = hexc("#5BB86A")      # o verde da folha da Pipo (só para sinal de trânsito)
AREIA = hexc("#EFD9A8")        # entre o creme e o amarelo


def _ceu_liso(ctx, S, y1, cor_dia=CREAM, cor_noite=NAVY):
    noite = S.ceu == "noite" or S.luz == "noite"
    ret(ctx, -40, -40, W + 80, y1 + 40, cor_noite if noite else cor_dia)
    return noite


# ------------------------------------------------------------------ rua: céu liso, três prédios em blocos de cor, calçada e asfalto
CALCADA = 1270


def fundo_rua(ctx, S):
    noite = _ceu_liso(ctx, S, 1000)
    if noite:
        pontinhos(ctx, S, CREAM, n=6, area=(40, 60, W - 80, 220))
        circ(ctx, 860, 180, 46, YEL_L)
    else:
        circ(ctx, 860, 190, 70, YEL)
    for x0, topo, w, cor in ((0, 330, 360, TEAL), (360, 520, 380, CORAL), (740, 260, 360, YEL_D if not noite else NAVY3)):
        ret(ctx, x0 - 10, topo, w + 20, CALCADA - topo, cor)
        for jj in range(int((CALCADA - 260 - topo) // 150)):
            for c in range(2):
                wx, wy = x0 + 50 + c * (w - 100) / 2 + 10, topo + 50 + jj * 150
                acesa = noite and (jj + c) % 2 == 0
                ret(ctx, wx, wy, (w - 160) / 2, 90, YEL_L if acesa else (NAVY2 if noite else CREAM), r=10)
    ret(ctx, 400, 1000, 300, CALCADA - 1000, NAVY2, r=6)    # porta da loja
    ret(ctx, 430, 1030, 110, CALCADA - 1030, TEAL_L, r=6)
    ret(ctx, 0, CALCADA - 60, W, 140, CREAM_D)               # calçada
    ret(ctx, 0, CALCADA + 80, W, 30, CREAM_DD)               # meio-fio
    ret(ctx, 0, CALCADA + 110, W, H, NAVY2)                  # asfalto
    for k in range(5):
        ret(ctx, k * 260 + 40, 1660, 150, 22, CREAM, r=4)
    if S.opts.get("faixa"):
        for k in range(8):
            x0 = 40 + k * 140
            poli(ctx, [(x0, CALCADA + 130), (x0 + 96, CALCADA + 130), (x0 + 74, CALCADA + 235), (x0 - 22, CALCADA + 235)], CREAM)
    # semáforo (âncora em 960, 650)
    ret(ctx, 951, 650, 18, CALCADA + 40 - 650, NAVY)
    ret(ctx, 905, 520, 110, 260, NAVY, r=18)
    fixo = S.opts.get("sinal")
    if fixo in ("verde", "amarelo", "vermelho"):
        aceso = fixo
    else:
        u = S.tv % 7.0
        aceso = "verde" if u < 3 else ("amarelo" if u < 4.2 else "vermelho")
    for k, (nome, c) in enumerate((("vermelho", CORAL), ("amarelo", YEL), ("verde", VERDE_P))):
        circ(ctx, 960, 568 + k * 82, 30, c if nome == aceso else NAVY3)


def frente_rua(ctx, S):
    """Carro chapado passando no asfalto, baixo (na frente dos pés de quem está na calçada)."""
    cyc = 6.0
    u = ((S.tv + 1.0) % cyc) / 1.9 if S.vida else 0.55
    if u >= 1:
        return
    x = -400 + u * (W + 800)
    cor = (CORAL, TEAL, YEL)[int((S.tv + 1.0) // cyc) % 3]
    y = 1600
    ret(ctx, x - 230, y - 70, 460, 120, cor, r=40)
    ret(ctx, x - 140, y - 150, 260, 100, cor, r=40)
    ret(ctx, x - 118, y - 132, 100, 70, TEAL_L, r=14)
    ret(ctx, x + 2, y - 132, 100, 70, TEAL_L, r=14)
    for wx in (x - 140, x + 140):
        circ(ctx, wx, y + 50, 48, NAVY); circ(ctx, wx, y + 50, 18, CREAM_D)


# ------------------------------------------------------------------ praia: céu creme, sol amarelo, mar teal, areia, guarda-sol
def fundo_praia(ctx, S):
    hz = 820
    noite = _ceu_liso(ctx, S, hz)
    if noite:
        pontinhos(ctx, S, CREAM, n=7, area=(40, 60, W - 80, 500))
        circ(ctx, 800, 260, 60, YEL_L)
    else:
        circ(ctx, 800, 300, 95, YEL)
    ret(ctx, 0, hz, W, 420, NAVY2 if noite else TEAL)        # mar
    for k in range(3):
        y = hz + 70 + k * 110
        ret(ctx, 80 + k * 150, y, 240, 12, TEAL_D if not noite else NAVY3, r=6)
    praia_y = 1220 + math.sin(S.tv * 1.3) * 14
    pts = [(x, praia_y + math.sin(x / 90 + S.tv * 1.3) * 10) for x in range(-40, W + 80, 40)]
    poli(ctx, pts + [(W + 40, H + 40), (-40, H + 40)], AREIA)
    # guarda-sol (pé em 230, 1420)
    bal = math.sin(S.tv * 1.2) * 0.03
    ctx.save(); ctx.translate(230, 1420); ctx.rotate(-0.12 + bal)
    ret(ctx, -7, -580, 14, 580, NAVY, r=7)
    ctx.new_path(); ctx.arc(0, -560, 280, math.pi, 2 * math.pi); ctx.close_path(); ctx.set_source_rgb(*CORAL); ctx.fill()
    for k in (1, 3):
        a0, a1 = math.pi + k * math.pi / 5, math.pi + (k + 1) * math.pi / 5
        ctx.new_path(); ctx.move_to(0, -560); ctx.arc(0, -560, 280, a0, a1); ctx.close_path(); ctx.set_source_rgb(*CREAM); ctx.fill()
    ctx.restore()


def frente_praia(ctx, S):
    """Cadeira de praia só quando alguém senta nela (âncora "cadeira", assento 1270)."""
    if "cadeira" in S.ocup:
        poli(ctx, [(600, 1200), (900, 1200), (930, 1380), (580, 1380)], TEAL)
        for k in range(2):
            ret(ctx, 600, 1250 + k * 70, 310, 22, CREAM)
        for a, b in (((590, 1380), (620, 1460)), ((920, 1380), (890, 1460))):
            ctx.new_path(); ctx.move_to(*a); ctx.line_to(*b); ctx.set_line_width(12); ctx.set_source_rgb(*NAVY); ctx.stroke()


# ------------------------------------------------------------------ sala (cenarios2): parede creme, sofá teal, porta coral, janela
SALA_PORTA = (925, 1400 - 380)


def _sofa_sala(ctx, so_bracos=False):
    if not so_bracos:
        ret(ctx, 150, 900, 560, 270, TEAL_D, r=60)                         # encosto
        for k, cx in enumerate((250, 610)):
            ret(ctx, cx - 80, 960 + k * 10, 160, 150, YEL if k == 0 else CORAL, r=44)   # almofadas
        ret(ctx, 120, 1120, 620, 230, TEAL, r=46)                          # assento
        for fx in (150, 690):
            ret(ctx, fx, 1350, 34, 50, NAVY, r=6)
    for sx in (80, 640):
        ret(ctx, sx, 1010, 130, 350, TEAL_D, r=56)                         # braços
        ret(ctx, sx, 1010, 130, 60, TEAL, r=30)


def fundo_sala(ctx, S):
    parede(ctx, CREAM)
    circ(ctx, 430, 900, 430, CREAM_D)
    chao(ctx, 1400, CREAM_DD)
    elip(ctx, 440, 1560, 470, 90, CREAM_D)                   # tapete
    ret(ctx, 230, 260, 320, 380, CREAM_D, r=16)              # janela
    ret(ctx, 250, 280, 280, 340, NAVY2 if (S.ceu == "noite" or S.luz == "noite") else hexc("#BFE3F0"), r=10)
    cx, cy = SALA_PORTA
    ret(ctx, cx - 135 - 24, cy - 380 - 24, 270 + 48, 760 + 24, NAVY2, r=8)   # porta
    ret(ctx, cx - 135, cy - 380, 270, 760, CORAL, r=4)
    circ(ctx, cx + 100, cy, 13, YEL)
    _sofa_sala(ctx)


def frente_sala(ctx, S):
    if S.ocup & {"sofa_assento", "sofa_esq", "sofa_dir"}:
        _sofa_sala(ctx, so_bracos=True)                      # pernas por cima do assento, como no original
    if "porta" in S.ocup:
        cx, cy = SALA_PORTA
        ret(ctx, cx - 135 - 26, cy - 380 - 26, 34, 760 + 26, NAVY2, r=6)
        ret(ctx, cx + 135 - 8, cy - 380 - 26, 34, 760 + 26, NAVY2, r=6)
        ret(ctx, cx - 135 - 26, cy - 380 - 26, 270 + 52, 34, NAVY2, r=6)


# ------------------------------------------------------------------ sala de Natal: árvore em triângulos, presentes, mesa da ceia
def fundo_sala_natal(ctx, S):
    parede(ctx, NAVY)
    circ(ctx, 600, 760, 440, NAVY2)
    chao(ctx, 1400, NAVY3)
    ret(ctx, 470, 280, 260, 320, CREAM, r=14)                # janela com lua
    ret(ctx, 488, 298, 224, 284, NAVY2, r=8)
    circ(ctx, 640, 380, 30, YEL_L); circ(ctx, 655, 370, 26, NAVY2)
    # árvore (base 1400, x 230): três triângulos teal, tronco, estrela e poucas bolas
    ret(ctx, 205, 1300, 50, 100, CORAL_D, r=6)
    for k, (yb, yt, hw) in enumerate(((1320, 1020, 230), (1100, 820, 180), (890, 620, 130))):
        poli(ctx, [(230 - hw, yb), (230 + hw, yb), (230, yt)], TEAL if k % 2 == 0 else TEAL_D)
    estrela = [(230 + (42 if q % 2 == 0 else 18) * math.cos(-math.pi / 2 + q * math.pi / 5),
                600 + (42 if q % 2 == 0 else 18) * math.sin(-math.pi / 2 + q * math.pi / 5)) for q in range(10)]
    poli(ctx, estrela, YEL)
    for bx, by, c in ((170, 1230, YEL), (300, 1180, CORAL), (210, 1010, CREAM), (270, 860, CORAL), (180, 760, YEL)):
        circ(ctx, bx, by, 16 + 4 * math.sin(S.tv * 3 + bx), c)
    # presentes (base 1440)
    for x, w, h, c, l in ((60, 120, 100, CORAL, CREAM), (190, 100, 140, YEL, CORAL), (300, 140, 90, CREAM, TEAL)):
        ret(ctx, x, 1440 - h, w, h, c, r=8)
        ret(ctx, x + w / 2 - 8, 1440 - h, 16, h, l)


def frente_sala_natal(ctx, S):
    """Mesa da ceia (tampo 1110 a 1170, como o original): toalha coral, peru e panetone simples."""
    ret(ctx, 520, 1110, 600, 60, CREAM, r=10)
    poli(ctx, [(530, 1160), (1100, 1160), (1100, 1330), (530, 1330)], CORAL)
    elip(ctx, 780, 1092, 130, 30, CREAM)                     # travessa
    elip(ctx, 780, 1050, 100, 58, YEL_D)                     # peru
    ret(ctx, 590, 1030, 90, 80, YEL, r=28)                   # panetone


# ------------------------------------------------------------------ floresta: fundo teal, copas em círculos, troncos e galhos marinho
FLOR_Y = 900


def _floresta_geada(ctx, S):
    """Variante da orla do bosque com GEADA (H 16/12): opção `hora` = noite | amanhecer | dia (frio e nublado). Céu liso, copas e dois troncos finos ao fundo,
    chão branco de geada a partir de 1040; SEM troncos laterais (tela cheia, sem barras nas bordas). O lugar continua sendo a floresta."""
    hora = S.opts.get("hora", "noite")
    ceu, copa, tronco = {"noite": (NAVY, NAVY2, NAVY3), "amanhecer": (CREAM, CREAM_D, TEAL_L), "dia": (hexc("#DDE7EA"), hexc("#CBD9DE"), TEAL_L)}.get(hora, (NAVY, NAVY2, NAVY3))
    parede(ctx, ceu)
    for cx, cy, r in ((220, 150, 300), (780, 100, 340), (520, 400, 200)):
        circ(ctx, cx, cy, r, copa)
    if hora == "noite":
        pontinhos(ctx, S, CREAM, n=7, area=(40, 380, W - 80, 380))
    elif hora == "amanhecer":
        circ(ctx, 800, 1010, 150, YEL_L)
    for x in (300, 780):
        ret(ctx, x - 22, 420, 44, 660, tronco)
    ret(ctx, -40, 1040, W + 80, H, hexc("#F2F7F8") if hora != "noite" else hexc("#DCE8EE"))
    ret(ctx, -40, 1040, W + 80, 26, TEAL_L if hora == "noite" else hexc("#C9DDE3"), a=0.7)
    r = random.Random(23)
    for i in range(16):                                      # tufos de geada e brilhos no chão, poucos e chapados
        x, y = r.uniform(30, W - 30), r.uniform(1120, 1900)
        elip(ctx, x, y, r.uniform(24, 70), r.uniform(6, 14), hexc("#FFFFFF") if hora != "noite" else CREAM, a=0.55)


def fundo_floresta(ctx, S):
    if S.opts.get("geada"):
        return _floresta_geada(ctx, S)
    parede(ctx, TEAL)
    for cx, cy, r in ((220, 160, 300), (760, 120, 340), (520, 380, 220)):
        circ(ctx, cx, cy, r, TEAL_D)                         # copas lá no alto
    for x in (330, 760):                                     # dois troncos finos ao fundo
        ret(ctx, x - 26, 300, 52, H, TEAL_D)
    ret(ctx, -40, 1640, W + 80, H, TEAL_D)                    # chão da mata, bem lá embaixo
    for x, w in ((70, 190), (1010, 210)):                    # troncos grandes laterais
        poli(ctx, [(x - w / 2, -20), (x + w / 2, -20), (x + w / 2 + 30, H + 20), (x - w / 2 - 30, H + 20)], NAVY2)
    # galhos com o vão no meio (pés em 886 e 834)
    for i, (x0, x1, y0, y1) in enumerate(((60, 500, FLOR_Y, FLOR_Y - 8), (660, 1040, FLOR_Y - 60, FLOR_Y - 52))):
        ctx.new_path(); ctx.move_to(x0, y0 + 6); ctx.line_to(x1, y1); ctx.set_line_width(40); ctx.set_line_cap(1)
        ctx.set_source_rgb(*NAVY2); ctx.stroke()
        for k in range(3):
            fx = x0 + (x1 - x0) * (0.2 + 0.3 * k); bal = math.sin(S.tv * 1.8 + k + i) * 5
            elip(ctx, fx + bal, y0 + 50, 22, 42, TEAL_L)
    r = random.Random(11)                                    # poucas folhas caindo, chapadas
    if S.vida:
        for i in range(5):
            u = (S.tv * 0.09 + r.random()) % 1.0
            x = r.uniform(160, 920) + 40 * math.sin(S.tv * 0.9 + i); y = u * (H + 60) - 30
            ctx.save(); ctx.translate(x, y); ctx.rotate(S.tv * 1.1 + i); elip(ctx, 0, 0, 10, 20, YEL if i % 2 else TEAL_L); ctx.restore()


# ------------------------------------------------------------------ cretáceo: céu creme, vulcão coral, morro e chão teal, uma cica
CRETA_CHAO = 940


def fundo_cretaceo(ctx, S):
    hz = CRETA_CHAO
    noite = _ceu_liso(ctx, S, hz + 20)
    if noite:
        pontinhos(ctx, S, CREAM, n=7, area=(40, 60, W - 80, 400))
    else:
        circ(ctx, 220, 260, 80, YEL)
    elip(ctx, 150, hz, 330, 150, TEAL_L)                     # morro
    # vulcão e a fumaça em três bolas
    poli(ctx, [(420, hz + 10), (720, 540), (920, 540), (1240, hz + 10)], CORAL)
    poli(ctx, [(840, 540), (920, 540), (1240, hz + 10), (1000, hz + 10)], CORAL_D)
    poli(ctx, [(720, 540), (920, 540), (880, 590), (760, 590)], YEL)
    for k in range(3):
        u = (S.tv * 0.15 + k / 3) % 1.0
        circ(ctx, 820 + 30 * math.sin(u * 5 + k), 480 - u * 360, 50 + 40 * u, CREAM_DD if not noite else NAVY3, 1 - u * 0.6)
    ret(ctx, -40, hz, W + 80, H, TEAL)                        # chão
    # uma cica (tronco marinho, folhas teal escuro) à esquerda
    ret(ctx, 104, hz - 380, 32, 400, NAVY2, r=12)
    for k in range(5):
        a = math.pi + (k + 0.5) * math.pi / 5
        ctx.save(); ctx.translate(120, hz - 380); ctx.rotate(a + math.sin(S.tv + k) * 0.04)
        elip(ctx, 120, 0, 130, 26, TEAL_D); ctx.restore()



# ------------------------------------------------------------------ registro
CENAS = {
    "festa_firma": (fundo_festa, frente_festa),
    "festa": (fundo_festa, None),
    "sala_sofa": (fundo_sala_sofa, frente_sala_sofa),
    "corredor": (fundo_corredor, None),
    "hall": (fundo_hall, frente_hall),
    "elevador": (fundo_elevador, None),
    "salao": (fundo_salao, frente_salao),
    "portaria": (fundo_portaria, None),
    "quarto_bebe": (fundo_quarto_bebe, None),
    "cozinha": (fundo_cozinha, frente_cozinha),
    "sala_vo": (fundo_sala_vo, frente_sala_vo),
    "escrivaninha": (fundo_escrivaninha, frente_escrivaninha),
    "quarto": (fundo_quarto, frente_quarto),
    "rua": (fundo_rua, frente_rua),
    "praia": (fundo_praia, frente_praia),
    "sala": (fundo_sala, frente_sala),
    "sala_natal": (fundo_sala_natal, frente_sala_natal),
    "floresta": (fundo_floresta, None),
    "cretaceo": (fundo_cretaceo, None),
}


def tem(nome):
    return nome in CENAS
