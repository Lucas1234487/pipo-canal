"""Lugares e objetos de PAPEL RECORTADO para o M de 08/12 (picles de Natal): sala de Natal americana e fachada de loja de variedades dos anos 1880.
Escolha do lugar: a PRIMEIRA palavra de cena["lugar"] antes dos ":" ("sala: ..."). Tudo e' papel colorido com grao e sombra projetada (estilos/comum.papel).
Objetos: origem no CENTRO da base (BASE_SOMBRA y=0); altura nativa em px de mundo com escala 1,0 indicada em cada docstring.
Sem texto desenhado nos objetos (vai por elemento `texto` {en, pt}); placas usam so simbolos ("5 & 10")."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, CHAO_Y, papel, festao, hexc, mix, escurece, clareia
from estilo import pts_elipse

LUGARES = ("sala", "loja")
_R = {"suave": False}


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else None


def R(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def P(ctx, pts, cor, seed=1, off=(6, 8), alpha=0.28, amp=0, suave=False, **kw):
    return papel(ctx, pts, cor, seed, off=off, alpha=alpha, amp=amp, suave=suave, **kw)


def plano_chapado(ctx, pts, cor, grao=0.5):
    """Papel sem sombra nem borda (fundo grande)."""
    return papel(ctx, pts, cor, 1, off=(0, 0), alpha=0, amp=0, grao=grao, borda=False, suave=False)


def _estrela(ctx, x, y, r, cor, seed=1, pontas=5):
    pts = []
    for i in range(pontas * 2):
        a = -math.pi / 2 + i * math.pi / pontas
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    P(ctx, pts, cor, seed, off=(3, 4), alpha=0.25)


def _luz(ctx, x, y, r, cor, t, fase, base=0.55):
    k = base + (1 - base) * (0.5 + 0.5 * math.sin(t * 5.0 + fase))
    g = cairo.RadialGradient(x, y, 0, x, y, r * 3.4)
    c = hexc(cor)
    g.add_color_stop_rgba(0, *c, 0.55 * k); g.add_color_stop_rgba(1, *c, 0)
    ctx.set_source(g); ctx.arc(x, y, r * 3.4, 0, math.tau); ctx.fill()
    P(ctx, pts_elipse(x, y, r, r, 12), mix(c, (1, 1, 1), 0.25 * k), fase, off=(1, 2), alpha=0.2, borda=False, suave=True)


# =========================================================================== FUNDOS
def _neve(ctx, t, x0, y0, x1, y1, n=16, vel=55):
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    for i in range(n):
        k = 1 + i % 3
        x = x0 + ((i * 97 + 31 * math.sin(t * 0.8 + i)) % (x1 - x0))
        y = y0 + ((i * 131 + t * vel * k * 0.6) % (y1 - y0))
        ctx.arc(x, y, 3 + k, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    ctx.restore()


def _meia(ctx, x, y, cor, cano, seed):
    """Meia de Natal pendurada pelo topo em (x, y)."""
    P(ctx, [(x - 26, y), (x + 26, y), (x + 26, y + 90), (x + 66, y + 130), (x + 40, y + 168), (x - 26, y + 128)], cor, seed, off=(5, 7))
    P(ctx, R(x - 32, y - 8, x + 32, y + 26), cano, seed + 1, off=(3, 5))


def fundo_sala(ctx, t, cena):
    CH = CHAO_Y
    plano_chapado(ctx, R(-MARG, -MARG, W + MARG, CH), "#F1E2C2")
    for x in range(-240, int(W + MARG), 150):                        # listras de papel de parede
        plano_chapado(ctx, R(x, -MARG, x + 70, CH - 200), "#EBD6AE", 0.4)
    P(ctx, R(-MARG, CH - 215, W + MARG, CH + 2), "#4C6C8F", 3, off=(0, -6), alpha=0.22)            # lambri verde
    for x in range(-200, int(W + MARG), 190):
        P(ctx, R(x + 18, CH - 190, x + 150, CH - 36), "#5B7BA0", 4 + x // 190, off=(3, 4), alpha=0.18)
    P(ctx, R(-MARG, CH - 236, W + MARG, CH - 212), "#F6EAD0", 5, off=(0, 5), alpha=0.25)           # moldura
    # piso de tabuas + tapete
    plano_chapado(ctx, R(-MARG, CH, W + MARG, H + MARG), "#C48A55", 0.7)
    for k in range(0, 9):
        y = CH + (k + 0.4) ** 1.35 * 62
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(0.25, 0.12, 0.05, 0.22); ctx.set_line_width(3); ctx.stroke()
    P(ctx, pts_elipse(560, 1520, 560, 150, 44), "#B8333F", 6, off=(0, 6), alpha=0.3, suave=True)
    P(ctx, pts_elipse(560, 1520, 470, 118, 44), "#F0DFB5", 7, off=(0, 3), alpha=0.18, suave=True, borda=False)
    P(ctx, pts_elipse(560, 1520, 380, 90, 44), "#2F7D4F", 8, off=(0, 3), alpha=0.18, suave=True, borda=False)
    # lareira (esquerda): painel de tijolo, mantel, abertura com fogo, 3 meias
    P(ctx, R(10, 560, 380, CH), "#B5533C", 9, off=(9, 8), alpha=0.3)
    ctx.save(); ctx.rectangle(10, 560, 370, CH - 560); ctx.clip()
    for ly in range(590, int(CH), 46):
        for lx in range(-30, 380, 74):
            xx = lx + (37 if (ly // 46) % 2 else 0)
            ctx.rectangle(xx, ly, 70, 42); ctx.set_source_rgba(0.35, 0.1, 0.05, 0.28); ctx.set_line_width(2.5); ctx.stroke()
    ctx.restore()
    P(ctx, R(-20, 520, 410, 566), "#7A4B2A", 10, off=(0, 9), alpha=0.32)
    P(ctx, R(70, 830, 320, CH), "#2A1A14", 11, off=(0, 0), alpha=0.1, borda=False)
    for i, (fx, fh, cor) in enumerate(((150, 150, "#E8452C"), (200, 190, "#F2994A"), (250, 140, "#E8452C"), (200, 110, "#F7D84A"))):
        w_ = math.sin(t * 7 + i * 1.7) * 9
        P(ctx, [(fx - 32, CH - 6), (fx - 20 + w_, CH - fh * 0.6), (fx + w_ * 1.4, CH - fh), (fx + 20 + w_, CH - fh * 0.6), (fx + 32, CH - 6)], cor, 12 + i, off=(0, 0), alpha=0.1, borda=False, suave=True)
    P(ctx, R(100, CH - 26, 300, CH - 4), "#5A3520", 13, off=(0, 4), alpha=0.3)
    for k, (mx, c, cano) in enumerate(((95, "#C8323C", "#FFFFFF"), (190, "#2F7D4F", "#F6EAD0"), (285, "#F2C14E", "#C8323C"))):
        _meia(ctx, mx, 566, c, cano, 14 + k)
    # janela com neve (direita)
    P(ctx, R(720, 430, 1010, 860), "#FFFFFF", 15, off=(9, 10), alpha=0.3)
    plano_chapado(ctx, R(740, 450, 990, 840), "#BFE0F0")
    ctx.save(); ctx.rectangle(740, 450, 250, 390); ctx.clip()
    P(ctx, [(740, 840), (740, 760), (800, 700), (880, 740), (940, 690), (990, 740), (990, 840)], "#FFFFFF", 16, off=(0, -4), alpha=0.1, borda=False)
    for px, ph in ((775, 150), (905, 190), (960, 120)):
        P(ctx, [(px - 34, 790), (px, 790 - ph), (px + 34, 790)], "#3F8A5A", 17 + px, off=(3, 3), alpha=0.18, borda=False)
    ctx.restore()
    _neve(ctx, t, 740, 450, 990, 840, 22, 70)
    P(ctx, R(860, 450, 870, 840), "#FFFFFF", 18, off=(2, 2), alpha=0.2, borda=False); P(ctx, R(740, 630, 990, 640), "#FFFFFF", 18, off=(2, 2), alpha=0.2, borda=False)
    P(ctx, R(700, 858, 1030, 884), "#FFFFFF", 19, off=(0, 6), alpha=0.28)
    P(ctx, [(716, 430), (770, 430), (790, 520), (772, 700), (716, 850)], "#C8323C", 20, off=(5, 5), alpha=0.25, suave=False)    # cortina
    P(ctx, [(1014, 430), (960, 430), (940, 520), (958, 700), (1014, 850)], "#C8323C", 21, off=(-5, 5), alpha=0.25, suave=False)
    # festao de pinheiro com luzes pelo alto da parede
    for k in range(-1, 4):
        x0 = -40 + k * 420
        pts = [(x0 + i * 30, 300 + 70 * math.sin(i / 14 * math.pi)) for i in range(15)]
        for i, (px, py) in enumerate(pts):
            P(ctx, [(px - 22, py), (px, py - 20), (px + 22, py), (px, py + 36)], "#2F8D4B" if i % 2 else "#3FA55F", 30 + i + k * 15, off=(2, 4), alpha=0.18, borda=False)
        for i in (3, 7, 11):
            _luz(ctx, pts[i][0], pts[i][1] + 22, 8, ("#F2C14E", "#EB5757", "#7FD3FF")[i % 3], t, i + k, 0.45)


def pos_sala(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.22)
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.9, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.3); ctx.restore()


LOJA_DY = -120          # a loja desenha a fachada com o chao em 1152 e sobe 120 px: o chao da calcada fica em 1032 (ceu em cima para o texto de tela)
LOJA_CHAO = CHAO_Y + LOJA_DY


def fundo_loja(ctx, t, cena):
    CH = CHAO_Y
    K.gradiente_v(ctx, -MARG, LOJA_CHAO, "#8C9DBD", "#E8CDA0")                                   # fim de tarde de inverno, tom sepia leve
    ctx.save(); ctx.translate(0, LOJA_DY)
    for i, (x, y, s) in enumerate(((140, 260, 1.0), (620, 180, 0.8), (950, 340, 0.9))):
        ctx.save(); ctx.translate((x + t * 8 * (1 + i)) % (W + 400) - 200, y); ctx.scale(s, s)
        P(ctx, [(-110, 20), (-120, -10), (-80, -34), (-62, -66), (-14, -80), (30, -62), (62, -74), (104, -44), (122, -8), (112, 22)], "#F4E7D4", 40 + i, off=(6, 8), alpha=0.12, amp=0, suave=True)
        ctx.restore()
    P(ctx, R(-MARG, 350, W + MARG, CH), "#9B4A32", 41, off=(0, 0), alpha=0.1, borda=False)               # fachada de tijolo
    for ly in range(360, int(CH), 44):
        for lx in range(-200, int(W + MARG), 96):
            xx = lx + (48 if (ly // 44) % 2 else 0)
            ctx.rectangle(xx, ly, 92, 40); ctx.set_source_rgba(0.3, 0.1, 0.06, 0.22); ctx.set_line_width(2.4); ctx.stroke()
    P(ctx, R(-MARG, 330, W + MARG, 372), "#6B2F22", 42, off=(0, 8), alpha=0.3)                            # cornija
    P(ctx, R(280, 392, 800, 510), "#F4E7D4", 43, off=(7, 9), alpha=0.3)                                  # placa
    P(ctx, R(296, 406, 784, 496), "#2F5D4A", 44, off=(0, 0), alpha=0.1, borda=False)
    _estrela(ctx, 380, 452, 26, "#F2C14E", 45); _estrela(ctx, 700, 452, 26, "#F2C14E", 46)
    ctx.save(); ctx.select_font_face("Fredoka", 0, 1); ctx.set_font_size(78)
    ex = ctx.text_extents("5 & 10")
    ctx.move_to(540 - ex.width / 2 - ex.x_bearing, 478); ctx.set_source_rgb(*hexc("#F4E7D4")); ctx.show_text("5 & 10"); ctx.restore()
    # toldo listrado
    for k in range(9):
        x = 190 + k * 78
        P(ctx, [(x, 560), (x + 78, 560), (x + 90, 640), (x - 12, 640)], "#C8323C" if k % 2 == 0 else "#F6EAD0", 47 + k, off=(0, 8), alpha=0.22)
    # vitrine (vidro com luz quente por dentro) e porta
    P(ctx, R(230, 660, 850, 1090), "#3B2418", 48, off=(8, 10), alpha=0.3)
    g = cairo.LinearGradient(0, 680, 0, 1080); g.add_color_stop_rgb(0, *hexc("#FFD58A")); g.add_color_stop_rgb(1, *hexc("#F2A95A"))
    ctx.rectangle(250, 680, 580, 390); ctx.set_source(g); ctx.fill()
    P(ctx, R(890, 640, 1080 + MARG, CH), "#3B2418", 49, off=(8, 8), alpha=0.28)
    P(ctx, R(912, 670, 1080 + MARG, CH - 20), "#2F5D4A", 50, off=(0, 0), alpha=0.1, borda=False)
    ctx.arc(930, 940, 11, 0, math.tau); ctx.set_source_rgb(*hexc("#F2C14E")); ctx.fill()
    # lampiao a gas (esquerda)
    P(ctx, R(70, 640, 92, CH), "#2A2430", 51, off=(5, 3), alpha=0.28)
    P(ctx, [(36, 640), (126, 640), (110, 570), (52, 570)], "#2A2430", 52, off=(4, 4), alpha=0.25)
    g2 = cairo.RadialGradient(81, 608, 0, 81, 608, 150); g2.add_color_stop_rgba(0, 1, 0.82, 0.4, 0.65); g2.add_color_stop_rgba(1, 1, 0.82, 0.4, 0)
    ctx.set_source(g2); ctx.arc(81, 608, 150, 0, math.tau); ctx.fill()
    P(ctx, [(52, 640), (110, 640), (101, 580), (61, 580)], "#FFE08A", 53, off=(0, 0), alpha=0.1, borda=False)
    P(ctx, R(215, 1090, 865, 1122), "#C9C3B8", 55, off=(0, 8), alpha=0.3)                               # peitoril de pedra da vitrine
    ctx.restore()
    CH = LOJA_CHAO
    # rua nevada
    plano_chapado(ctx, R(-MARG, CH, W + MARG, H + MARG), "#DCE6F0", 0.7)
    P(ctx, festao(-MARG, W + MARG, CH + 6, 26, n=22, base=CH + 60), "#F6FAFF", 54, off=(0, -5), alpha=0.18, borda=False)
    P(ctx, R(-MARG, CH + 70, W + MARG, CH + 118), "#B9C3D2", 56, off=(0, 8), alpha=0.3)                  # meio-fio de pedra
    plano_chapado(ctx, R(-MARG, CH + 126, W + MARG, H + MARG), "#9FAABD", 0.8)                            # rua de paralelepipedos
    for rw in range(0, 13):
        y = CH + 150 + rw * 62
        for cx_ in range(-300, int(W + MARG), 96):
            xx = cx_ + (48 if rw % 2 else 0)
            P(ctx, pts_elipse(xx, y, 40, 22, 10), "#AFBACB" if (rw + cx_ // 96) % 3 else "#A2AEC0", 60 + rw, off=(0, 3), alpha=0.18, borda=False, suave=True)
    _neve(ctx, t, -MARG + 100, 0, W + MARG - 100, int(H), 30, 85)


def pos_loja(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.3, (0.12, 0.06, 0.02))
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.9, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.3); ctx.restore()


FUNDOS = {"sala": (fundo_sala, pos_sala), "loja": (fundo_loja, pos_loja)}


# =========================================================================== OBJETOS (origem = centro da base)
def _bola(ctx, x, y, r, cor, seed):
    P(ctx, pts_elipse(x, y, r, r, 14), cor, seed, off=(2, 3), alpha=0.25, suave=True)
    P(ctx, pts_elipse(x - r * 0.3, y - r * 0.3, r * 0.22, r * 0.22, 8), "#FFFFFF", seed + 1, off=(0, 0), alpha=0, borda=False, suave=True)


def arvore_papel(ctx, st, t, pal, seed):
    """Arvore de Natal de papel: 4 camadas de pinheiro, bolas vermelhas e douradas, pisca-pisca, estrela. Altura nativa 600 px (largura 400)."""
    luz = st.get("luz", 1.0)
    P(ctx, R(-26, -46, 26, 0), "#6B4326", seed, off=(5, 4), alpha=0.3)
    tiers = ((-40, 190, 200, "#2F7D4F"), (-170, 150, 168, "#3B8F5E"), (-290, 125, 138, "#2F7D4F"), (-390, 100, 108, "#3B8F5E"))
    for i, (yb, h, hw, cor) in enumerate(tiers):
        base = yb + 4
        pts = [(-hw, base), (-hw * 0.8, base - 24), (-hw * 0.55, base - 8), (-hw * 0.3, base - 30), (0, base - 6), (hw * 0.3, base - 30), (hw * 0.55, base - 8), (hw * 0.8, base - 24), (hw, base),
               (hw * 0.5, base - h * 0.6), (0, base - h - 30), (-hw * 0.5, base - h * 0.6)]
        P(ctx, pts, cor, seed + 3 + i, off=(5, 8), alpha=0.28)
    cores = ["#C8323C", "#F2C14E", "#C8323C", "#F2C14E", "#EB5757", "#F7E8B0"]
    pos = ((-120, -70), (80, -90), (150, -60), (-60, -190), (60, -200), (-100, -160), (0, -300), (-50, -320), (50, -310), (0, -400), (-20, -230), (20, -150), (-150, -45))
    for i, (bx, by) in enumerate(pos):
        _bola(ctx, bx, by, 15 if by > -250 else 12, cores[i % len(cores)], seed + 20 + i)
    if luz > 0:
        for i, (lx, ly) in enumerate(((-150, -100), (-70, -130), (120, -120), (30, -170), (-100, -250), (90, -250), (-30, -350), (40, -360), (-12, -430), (130, -50))):
            _luz(ctx, lx, ly, 7, ("#F2C14E", "#FFFFFF", "#7FD3FF", "#EB5757")[i % 4], t, i * 1.3, 0.5 if luz > 0.5 else 0.2)
    _estrela(ctx, 0, -556, 38, "#F7D84A", seed + 70)
    return {"corpo": (-200, -600, 200, 0)}


def presente_papel(ctx, st, t, pal, seed):
    """Caixa de presente de papel com laco. Altura nativa 110 px (largura 130). cor, cor_laco."""
    cor = st.get("cor", "#C8323C"); laco = st.get("cor_laco", "#F6EAD0")
    P(ctx, R(-65, -92, 65, 0), cor, seed, off=(6, 6), alpha=0.28)
    P(ctx, R(-12, -92, 12, 0), laco, seed + 1, off=(0, 0), alpha=0.1, borda=False)
    P(ctx, R(-65, -52, 65, -34), laco, seed + 2, off=(0, 0), alpha=0.1, borda=False)
    P(ctx, [(0, -92), (-44, -126), (-52, -96), (-10, -90)], laco, seed + 3, off=(3, 4), alpha=0.25, suave=True)
    P(ctx, [(0, -92), (44, -126), (52, -96), (10, -90)], laco, seed + 4, off=(3, 4), alpha=0.25, suave=True)
    return {"corpo": (-65, -126, 65, 0)}


def _picles(ctx, x, y, s, seed, brilho=0.0, t=0.0):
    """Picles de vidro verde deitado/pendurado, centrado em (x, y), altura 100*s."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if brilho > 0:
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 130); g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.55 * brilho); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
        ctx.set_source(g); ctx.arc(0, 0, 130, 0, math.tau); ctx.fill()
    P(ctx, R(-9, -66, 9, -50), "#C9A227", seed, off=(2, 3), alpha=0.25)                      # tampinha dourada
    P(ctx, [(0, -50), (22, -40), (30, -6), (22, 38), (0, 54), (-22, 38), (-30, -6), (-22, -40)], "#5BC24A", seed + 1, off=(4, 6), alpha=0.28, suave=True)
    for dy in (-30, -12, 8, 28):
        P(ctx, pts_elipse(-8 + (dy % 3) * 6, dy, 5, 4, 8), "#3E9F37", seed + 3 + dy, off=(0, 0), alpha=0, borda=False, suave=True)   # carocos
    P(ctx, [(-14, -38), (-8, -40), (-8, 30), (-15, 24)], "#E4FFC9", seed + 2, off=(0, 0), alpha=0, borda=False)                     # brilho do vidro
    ctx.restore()


def picles_vidro(ctx, st, t, pal, seed):
    """Enfeite de vidro em forma de picles. Altura nativa 120 px. escondido=1: dois tufos de galho de papel cobrem metade; brilho 0-1; gira=1: balanca."""
    esc = st.get("escondido", 0)
    ctx.save()
    if st.get("gira"):
        ctx.rotate(math.sin(t * 6) * 0.18)
    _picles(ctx, 0, -60, 1.0, seed, st.get("brilho", 0.0), t)
    ctx.restore()
    if esc:
        for k, (dx, dy, rot) in enumerate(((-18, -34, -0.5), (12, -92, 0.45))):
            ctx.save(); ctx.translate(dx, dy); ctx.rotate(rot)
            for j in range(3):
                P(ctx, [(-8 - j * 4, 0), (-4, -22 - j * 8), (14 + j * 5, -4 - j * 2), (6, 10)], "#2F7D4F" if j % 2 else "#3B8F5E", seed + 40 + k * 4 + j, off=(2, 3), alpha=0.25, suave=True)
            ctx.restore()
    return {"corpo": (-34, -122, 34, 0)}


def enfeite_vidro(ctx, st, t, pal, seed):
    """Enfeite de vidro na prateleira: qual = maca | pera | noz | picles. Altura nativa 110 px. acende 0-1 (halo)."""
    qual = st.get("qual", "maca"); ac = st.get("acende", 0.0)
    if ac > 0:
        g = cairo.RadialGradient(0, -52, 0, 0, -52, 120); g.add_color_stop_rgba(0, 1, 0.95, 0.6, 0.6 * ac); g.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
        ctx.set_source(g); ctx.arc(0, -52, 120, 0, math.tau); ctx.fill()
    if qual == "picles":
        _picles(ctx, 0, -60, 1.0, seed, ac, t)
    elif qual == "maca":
        P(ctx, R(-6, -108, 6, -92), "#C9A227", seed, off=(2, 2), alpha=0.25)
        P(ctx, pts_elipse(0, -50, 46, 44, 20), "#C8323C", seed + 1, off=(4, 6), alpha=0.28, suave=True)
        P(ctx, [(-8, -92), (22, -112), (30, -96), (6, -88)], "#3FA55F", seed + 2, off=(2, 3), alpha=0.25, suave=True)
        P(ctx, pts_elipse(-18, -66, 9, 14, 8), "#F8A3A8", seed + 3, off=(0, 0), alpha=0, borda=False, suave=True)
    elif qual == "pera":
        P(ctx, R(-5, -112, 5, -96), "#C9A227", seed, off=(2, 2), alpha=0.25)
        P(ctx, [(0, -98), (18, -80), (26, -40), (46, -14), (30, 0), (-30, 0), (-46, -14), (-26, -40), (-18, -80)], "#C5D84A", seed + 1, off=(4, 6), alpha=0.28, suave=True)
        P(ctx, pts_elipse(-14, -44, 6, 14, 8), "#F4F7B0", seed + 3, off=(0, 0), alpha=0, borda=False, suave=True)
    else:   # noz dourada
        P(ctx, R(-5, -100, 5, -84), "#C9A227", seed, off=(2, 2), alpha=0.25)
        P(ctx, pts_elipse(0, -44, 42, 42, 16), "#D9A441", seed + 1, off=(4, 6), alpha=0.28, suave=True)
        ctx.move_to(0, -84); ctx.curve_to(10, -64, -10, -30, 0, -4); ctx.set_source_rgba(0.45, 0.28, 0.08, 0.6); ctx.set_line_width(4); ctx.stroke()
        P(ctx, pts_elipse(-16, -58, 8, 12, 8), "#F7E2A0", seed + 3, off=(0, 0), alpha=0, borda=False, suave=True)
    return {"corpo": (-50, -112, 50, 0)}


def galho_papel(ctx, st, t, pal, seed):
    """Ponta de galho baixo de pinheiro, entrando pela esquerda. Altura nativa 110, largura 260. Base = ponta de baixo do galho."""
    for i in range(5):
        x = -240 + i * 52
        P(ctx, [(x, -30 + i * 6), (x + 36, -86 + i * 5), (x + 70, -34 + i * 4), (x + 38, 6 + i * 3)], "#2F7D4F" if i % 2 else "#3B8F5E", seed + i, off=(4, 6), alpha=0.28, suave=True)
    P(ctx, R(-260, -42, 40, -26), "#6B4326", seed + 9, off=(3, 5), alpha=0.28)
    return {"corpo": (-260, -90, 60, 10)}


def bandeirinha_papel(ctx, st, t, pal, seed):
    """Bandeirinha de papel torta num palito (preto, vermelho, dourado em faixas). Altura nativa 190."""
    P(ctx, R(-3, -190, 3, 0), "#6B4326", seed, off=(2, 2), alpha=0.22)
    ctx.save(); ctx.translate(3, -186); ctx.rotate(math.sin(t * 5) * 0.08 + 0.1)
    for k, c in enumerate(("#1E1E24", "#C8323C", "#F2C14E")):
        P(ctx, [(0, k * 24), (82, k * 24 + math.sin(t * 5 + k) * 4), (82, k * 24 + 24 + math.sin(t * 5 + k) * 4), (0, k * 24 + 24)], c, seed + k, off=(3, 4), alpha=0.2, borda=False)
    ctx.restore()
    return {"corpo": (-10, -196, 90, 0)}


def _bonequinho(ctx, x, y, s, cor, braco, seed, joinha=False):
    P(ctx, [(x - 16 * s, y), (x + 16 * s, y), (x + 22 * s, y - 70 * s), (x - 22 * s, y - 70 * s)], cor, seed, off=(2, 3), alpha=0.22, borda=False)
    P(ctx, pts_elipse(x, y - 92 * s, 18 * s, 18 * s, 10), "#F6C9A0", seed + 1, off=(2, 3), alpha=0.22, borda=False, suave=True)
    if joinha:
        P(ctx, [(x + 22 * s, y - 62 * s), (x + 44 * s, y - 96 * s), (x + 54 * s, y - 90 * s), (x + 32 * s, y - 56 * s)], cor, seed + 2, off=(1, 2), alpha=0.2, borda=False)
        P(ctx, pts_elipse(x + 50 * s, y - 102 * s, 8 * s, 10 * s, 8), "#F6C9A0", seed + 3, off=(1, 1), alpha=0.2, borda=False, suave=True)
    else:
        for sd in (-1, 1):
            P(ctx, [(x + sd * 18 * s, y - 64 * s), (x + sd * 36 * s, y - 84 * s), (x + sd * 42 * s, y - 76 * s), (x + sd * 24 * s, y - 56 * s)], cor, seed + 4 + sd, off=(1, 2), alpha=0.2, borda=False)
        ctx.save(); ctx.select_font_face("Fredoka", 0, 1); ctx.set_font_size(30 * s)
        ctx.move_to(x - 8 * s, y - 118 * s); ctx.set_source_rgb(*hexc("#C8323C")); ctx.show_text("?"); ctx.restore()


def painel_dez(ctx, st, t, pal, seed):
    """Faixa de papel com 10 bonequinhos recortados: 9 dao de ombros com '?', o ultimo faz joinha. Largura 860, altura nativa 220 (base na borda de baixo)."""
    P(ctx, R(-430, -220, 430, 0), "#F6EAD0", seed, off=(8, 10), alpha=0.3)
    P(ctx, R(-418, -208, 418, -12), "#BFE0F0", seed + 1, off=(0, 0), alpha=0.1, borda=False)
    cores = ["#C8323C", "#2B3A67", "#2F7D4F", "#F2994A", "#7A4B9A", "#3B8F5E", "#C8323C", "#2B3A67", "#F2994A", "#2F7D4F"]
    for i in range(10):
        x = -380 + i * 84
        sb = math.sin(t * 3 + i) * 3 if i < 9 else 0
        _bonequinho(ctx, x, -22 + sb, 0.95, cores[i], True, seed + 10 + i * 5, joinha=(i == 9))
    return {"corpo": (-430, -220, 430, 0)}


def confete_papel(ctx, st, t, pal, seed):
    """Estouro de pipoca e confete de papel saindo do ponto (0, 0). u = 0..1 (anime com muda). Raio 420."""
    u = max(0.0, min(1.0, st.get("u", 0.0)))
    if u <= 0:
        return {"corpo": (-1, -1, 1, 1)}
    cores = ["#C8323C", "#F2C14E", "#3FA55F", "#7FD3FF", "#F7E8B0", "#EB5757"]
    for i in range(34):
        a = i * 2.399 + 0.6
        d = (60 + (i * 37) % 300) * (1 - (1 - u) ** 2)
        x = math.cos(a) * d; y = math.sin(a) * d * 0.8 - 40 * math.sin(u * math.pi) + 260 * u * u
        al = max(0, 1 - max(0, (u - 0.75) / 0.25))
        ctx.save(); ctx.translate(x, y); ctx.rotate(a * 3 + u * 9)
        if i % 3 == 0:
            ctx.set_source_rgba(*hexc("#FFF3C4"), al); ctx.arc(0, 0, 13, 0, math.tau); ctx.fill()
            ctx.set_source_rgba(*hexc("#F2C14E"), al); ctx.arc(-4, 2, 7, 0, math.tau); ctx.fill()
        else:
            ctx.set_source_rgba(*hexc(cores[i % 6]), al); ctx.rectangle(-9, -5, 18, 10); ctx.fill()
        ctx.restore()
    return {"corpo": (-420, -420, 420, 420)}


def caixote_papel(ctx, st, t, pal, seed):
    """Caixote de madeira aberto com palha saindo. Altura nativa 130 (largura 220). O carimbo e' um elemento `texto` por cima."""
    for i in range(6):
        P(ctx, [(-100 + i * 36, -128), (-80 + i * 36, -160 + (i * 7) % 20), (-60 + i * 36, -126)], "#E8D28A", seed + i, off=(1, 2), alpha=0.2, borda=False, suave=True)
    P(ctx, R(-110, -126, 110, 0), "#B07A45", seed, off=(7, 8), alpha=0.3)
    for y in (-84, -42):
        P(ctx, R(-110, y, 110, y + 4), "#8A5A30", seed + 1, off=(0, 0), alpha=0.1, borda=False)
    P(ctx, R(-110, -134, 110, -118), "#8A5A30", seed + 2, off=(2, 4), alpha=0.25)
    return {"corpo": (-110, -160, 110, 0)}


def vitrine_papel(ctx, st, t, pal, seed):
    """Prateleira de madeira iluminada com apoios (apoia enfeites na parte de cima): largura 620, altura nativa 40; os enfeites sao elementos proprios."""
    P(ctx, R(-310, -22, 310, 0), "#7A4B2A", seed, off=(0, 8), alpha=0.32)
    for sx in (-250, 250):
        P(ctx, [(sx - 14, 0), (sx + 14, 0), (sx, 56)], "#5A3520", seed + 1, off=(2, 3), alpha=0.25)
    return {"corpo": (-310, -22, 310, 56)}


def livro_papel(ctx, st, t, pal, seed):
    """Livrinho fechado de capa vinho com bretzel dourado; u 0-1: vira e mostra o carimbo redondo azul e vermelho com estrelas na contracapa. Altura nativa 150 (largura 112)."""
    u = max(0.0, min(1.0, st.get("u", 0.0)))
    if u < 0.5:
        P(ctx, R(-56, -150, 56, 0), "#7A1F2E", seed, off=(5, 6), alpha=0.3)
        P(ctx, R(-56, -150, -42, 0), "#5A1420", seed + 1, off=(0, 0), alpha=0.1, borda=False)
        P(ctx, pts_elipse(6, -76, 26, 20, 14), "#F2C14E", seed + 2, off=(2, 3), alpha=0.25, suave=True)
        P(ctx, pts_elipse(6, -76, 12, 8, 10), "#7A1F2E", seed + 3, off=(0, 0), alpha=0, borda=False, suave=True)
    else:
        P(ctx, R(-56, -150, 56, 0), "#F6EAD0", seed + 4, off=(5, 6), alpha=0.3)
        P(ctx, pts_elipse(0, -76, 38, 38, 20), "#2B3A67", seed + 5, off=(2, 3), alpha=0.25, suave=True)
        P(ctx, pts_elipse(0, -76, 28, 28, 20), "#C8323C", seed + 6, off=(0, 0), alpha=0, borda=False, suave=True)
        _estrela(ctx, 0, -76, 18, "#FFFFFF", seed + 7)
    return {"corpo": (-56, -150, 56, 0)}


OBJETOS = {"arvore_papel": arvore_papel, "presente_papel": presente_papel, "picles_vidro": picles_vidro, "enfeite_vidro": enfeite_vidro, "galho_papel": galho_papel,
           "bandeirinha_papel": bandeirinha_papel, "painel_dez": painel_dez, "confete_papel": confete_papel, "caixote_papel": caixote_papel,
           "vitrine_papel": vitrine_papel, "livro_papel": livro_papel}
BASE_SOMBRA = {"arvore_papel": (0, 190), "presente_papel": (0, 66), "picles_vidro": (0, 28), "enfeite_vidro": (0, 36), "galho_papel": (0, 0),
               "bandeirinha_papel": (0, 14), "painel_dez": (0, 0), "confete_papel": (0, 0), "caixote_papel": (0, 112), "vitrine_papel": (0, 0), "livro_papel": (0, 50)}
