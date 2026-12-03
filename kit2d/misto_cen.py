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


# ------------------------------------------------------------------ chapado (fundo abstrato): cor sólida + círculo grande
def chapado(ctx, pal, t, opts, seed=1):
    bg, bg2 = pal[0], pal[1]
    parede(ctx, bg)
    fx, fy = 540, 760
    for e in opts.get("elementos", []) or []:
        if e.get("tipo") in ("humano", "pipo", "bicho") and isinstance(e.get("x"), (int, float)) and isinstance(e.get("y"), (int, float)):
            fx, fy = e["x"] * W, e["y"] * H
            break
    else:
        fx, fy = random.Random(seed).choice(((260, 1500), (820, 1450), (540, 1560)))
    circ(ctx, fx, fy, 400, bg2)
    vida = opts.get("vida", True) is not False
    tv = t if vida else 0.0
    r = random.Random(seed * 17 + 3)
    for i in range(5):
        x = 60 + r.random() * (W - 120); y = 140 + r.random() * 1500
        if math.hypot(x - fx, y - fy) < 440:
            continue
        circ(ctx, x, y, r.choice((5, 6, 7)), pal[4], 0.22 + 0.18 * (1 + math.sin(tv * 3 + i)) / 2)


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
    ret(ctx, 724, 548, 126, y0 - 548, CREAM_D, r=4)
    ret(ctx, 860, 548, 126, y0 - 548, CREAM_D, r=4)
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
    # berço (esquerda): cabeceira e grades creme, encostado na parede
    bx0, bx1, top = 30, 360, 930
    ret(ctx, bx0, top, 26, y0 - top, CREAM, r=8); ret(ctx, bx1 - 26, top, 26, y0 - top, CREAM, r=8)
    ret(ctx, bx0, top + 20, bx1 - bx0, 18, CREAM, r=8)
    ret(ctx, bx0, y0 - 170, bx1 - bx0, 26, CREAM, r=8)
    for k in range(1, 7):
        ret(ctx, bx0 + k * (bx1 - bx0) / 7 - 5, top + 30, 10, y0 - 170 - top - 30, CREAM)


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
    # um quadro de família
    ret(ctx, 430, 330, 150, 180, CORAL, r=12)
    ret(ctx, 448, 348, 114, 144, CREAM, r=8)
    circ(ctx, 505, 400, 24, CORAL_D)
    elip(ctx, 500, 1560, 460, 110, CREAM_D)                  # tapete


def frente_sala_vo(ctx, S):
    x0b, x1b, yb = 300, 900, 1625
    x0f, x1f, yf = 190, 1010, 1790
    for xa in (x0f + 40, x1f - 40):
        ret(ctx, xa - 18, yf + 40, 36, H - yf, TEAL_D)
    ret(ctx, x0f, yf, x1f - x0f, 48, TEAL_D)
    poli(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], TEAL)
    elip(ctx, (x0b + x1b) / 2, (yb + yf) / 2 + 6, 190, 44, CREAM)   # toalhinha de crochê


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
}


def tem(nome):
    return nome in CENAS
