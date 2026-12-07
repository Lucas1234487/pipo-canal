"""Lugares e objetos do QUADRO DE INVESTIGACAO para o H de 07/12 (manuscrito Voynich): sala de livros raros a noite (paineis de pedra acesos), parede-quadro de cortica (pistas e barbante),
livraria de 1912 e escritorio de criptografia dos anos 1940. Escolha do lugar: a PRIMEIRA palavra de cena["lugar"] antes dos ":" (sala | quadro | livraria | escritorio).
Tudo e' papel/cortica com grao e sombra projetada (estilos/comum.papel). Objetos: origem no CENTRO da base (BASE_SOMBRA y=0), altura nativa em px de mundo com escala 1,0 em cada docstring;
os de parede/segurados (folha_dobravel, duas_paginas, lupa_inv, notebook, cartao_data, tira_pergaminho, folhas_solucao, paginas_voando, quadro_maquina, relogio_giratorio, bandeira_us) tem origem no CENTRO.
Sem texto desenhado nos objetos (texto de tela vai por elemento `texto` {en, pt}); etiquetas usam so simbolos (14C, carimbo de visto)."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, papel, hexc, mix, escurece, clareia
from estilo import pts_elipse, path_suave

LUGARES = ("sala", "quadro", "livraria", "escritorio")
CH_SALA = 1190        # linha parede/piso da sala de livros
CH_QUADRO = 1510      # piso na frente do quadro
CH_LIVRARIA = 1230
CH_ESCRIT = 1240
BQ = (70, 300, 1010, 1470)   # quadro de cortica (x0, y0, x1, y1) em px de mundo


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else None


def R(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def P(ctx, pts, cor, seed=1, off=(5, 7), alpha=0.28, amp=0, suave=False, **kw):
    return papel(ctx, pts, cor, seed, off=off, alpha=alpha, amp=amp, suave=suave, **kw)


def plano(ctx, pts, cor, grao=0.5):
    return papel(ctx, pts, cor, 1, off=(0, 0), alpha=0, amp=0, grao=grao, borda=False, suave=False)


def traco(ctx, pts, cor, lw=3, a=1.0, fechado=False):
    ctx.save(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if fechado:
        ctx.close_path()
    ctx.set_source_rgba(*hexc(cor), a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke(); ctx.restore()


def elip(ctx, x, y, rx, ry, cor, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore()
    ctx.set_source_rgba(*hexc(cor), a); ctx.fill()


def _tabuas(ctx, y0, base, cor_linha=(0.18, 0.08, 0.03), n=9, a=0.3):
    for k in range(n):
        y = y0 + (k + 0.4) ** 1.35 * 58
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(*cor_linha, a); ctx.set_line_width(3); ctx.stroke()
    for k in range(-6, 18):
        x = k * 150
        ctx.move_to(x, y0); ctx.line_to(540 + (x - 540) * 1.9, H + MARG); ctx.set_source_rgba(*cor_linha, a * 0.5); ctx.set_line_width(2.4); ctx.stroke()


# =========================================================================== FUNDOS
def fundo_sala(ctx, t, cena):
    CH = CH_SALA
    plano(ctx, R(-MARG, -MARG, W + MARG, CH), "#232B33")
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CH + MARG); ctx.clip()
    for r, y in enumerate(range(150, int(CH) - 20, 220)):                        # paineis de pedra acesos por tras (alabastro)
        for i, x in enumerate(range(-250, int(W + MARG), 250)):
            xx = x + (125 if r % 2 else 0)
            quente = 0.5 + 0.5 * math.sin(i * 1.7 + r * 2.3)
            cor = mix(hexc("#E7D2A2"), hexc("#CFC7B2"), quente)
            P(ctx, R(xx + 8, y + 8, xx + 242, y + 212), cor, 5 + i + r * 7, off=(0, 0), alpha=0.0, borda=False, grao=0.55)
            g = cairo.RadialGradient(xx + 125, y + 110, 6, xx + 125, y + 110, 150)
            g.add_color_stop_rgba(0, 1, 0.93, 0.62, 0.55); g.add_color_stop_rgba(1, 1, 0.93, 0.62, 0)
            ctx.rectangle(xx + 8, y + 8, 234, 204); ctx.set_source(g); ctx.fill()
            for k in range(3):                                                    # veios da pedra
                traco(ctx, [(xx + 20 + k * 60, y + 24 + k * 30), (xx + 80 + k * 40, y + 90 + k * 12), (xx + 130 + k * 30, y + 160)], "#8A6B3A", 2, 0.18)
    ctx.restore()
    P(ctx, R(-MARG, CH - 46, W + MARG, CH + 4), "#3B2A1D", 6, off=(0, -5), alpha=0.35)                  # rodape
    plano(ctx, R(-MARG, CH, W + MARG, H + MARG), "#6B4527", 0.7)
    _tabuas(ctx, CH + 6, "#6B4527")
    g = cairo.LinearGradient(0, CH, 0, CH + 360); g.add_color_stop_rgba(0, 1, 0.8, 0.45, 0.22); g.add_color_stop_rgba(1, 1, 0.8, 0.45, 0)   # reflexo do abajur no piso
    ctx.rectangle(-MARG, CH, W + 2 * MARG, 360); ctx.set_source(g); ctx.fill()


def pos_sala(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.45, (0.02, 0.02, 0.05))
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.88, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.3, (0.02, 0.02, 0.05)); ctx.restore()


def fundo_quadro(ctx, t, cena):
    import estilos.quadro_investigacao as Q
    CH = CH_QUADRO
    K.gradiente_v(ctx, -MARG, CH, "#1F2A2E", "#34464C")
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CH + MARG); ctx.clip()
    for i in range(-1, 14):
        ctx.rectangle(i * 90, -MARG, 44, CH + 2 * MARG); ctx.set_source_rgba(1, 1, 1, 0.045); ctx.fill()
    ctx.restore()
    x0, y0, x1, y1 = BQ
    P(ctx, R(x0 - 28, y0 - 28, x1 + 28, y1 + 28), "#5A3B22", 21, off=(14, 20), alpha=0.5, grao=0.3)
    Q._madeira(ctx, x0 - 28, y0 - 28, x1 + 28, y1 + 28, "#6B4A2B", 5, 5)
    cort = Q._cortica()
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    for ty in range(y0, y1, Q.BH):
        for tx in range(x0, x1, Q.BW):
            ctx.set_source_surface(cort, tx, ty); ctx.rectangle(tx, ty, Q.BW, Q.BH); ctx.fill()
    g = cairo.LinearGradient(0, y0, 0, y0 + 70); g.add_color_stop_rgba(0, 0, 0, 0, 0.35); g.add_color_stop_rgba(1, 0, 0, 0, 0); ctx.rectangle(x0, y0, x1 - x0, 70); ctx.set_source(g); ctx.fill()
    ctx.restore()
    # prateleira (apoio da Pipo) na base do quadro
    P(ctx, [(x0 - 50, y1 + 28), (x1 + 50, y1 + 28), (x1 + 70, y1 + 70), (x0 - 70, y1 + 70)], "#4A3626", 22, off=(10, 16), alpha=0.5, grao=0.3)
    # papeis antigos ja pregados (fundo do quadro): pequenos, para o quadro parecer em uso
    fix = [(150, 400, -4, "#F4EBD0"), (400, 380, 3, "#E9DCB4"), (660, 410, -3, "#F4EBD0"), (870, 400, 5, "#DCE6E0"), (170, 1330, 4, "#E9DCB4"), (860, 1340, -5, "#F4EBD0"), (560, 1350, 2, "#DCE6E0")]
    for i, (fx, fy, rot, cor) in enumerate(fix):
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(math.radians(rot))
        P(ctx, R(-70, -52, 70, 52), cor, 60 + i, off=(5, 7), alpha=0.3, grao=0.4)
        for j in range(4):
            traco(ctx, [(-52, -30 + j * 18), (52, -30 + j * 18 + (j % 2) * 3)], "#6B5A44", 3, 0.5)
        Q._pino(ctx, 0, -46, ["#C0392B", "#2F6FB0", "#E0B020", "#2E8B57"][i % 4], 10)
        ctx.restore()
    # chao de madeira
    P(ctx, R(-MARG, CH - 30, W + MARG, CH + 4), "#4A3626", 5, off=(0, -4), alpha=0.35)
    Q._madeira(ctx, -MARG, CH, W + MARG, H + MARG, "#8A5C35", 11)
    for k in range(1, 7):
        y = CH + (H - CH) * (k / 6.0) ** 1.5; ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(0.1, 0.04, 0.02, 0.35); ctx.set_line_width(3); ctx.stroke()
    g = cairo.RadialGradient(W * 0.5, y0 - 80, 40, W * 0.5, y0 + 260, 1000); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.26); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


def pos_quadro(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.4, (0.02, 0.02, 0.04))


def fundo_livraria(ctx, t, cena):
    CH = CH_LIVRARIA
    plano(ctx, R(-MARG, -MARG, W + MARG, CH), "#5B3A22")
    cores = ["#8E3B2E", "#2F5D50", "#C9A227", "#3C4E7A", "#6B2F55", "#A8642C", "#4B6B3A", "#D8C9A0", "#7A2E2E", "#2B3A67"]
    for r, y in enumerate(range(40, int(CH) - 30, 215)):                          # estantes ate o teto, lotadas
        P(ctx, R(-MARG, y + 186, W + MARG, y + 208), "#3B2415", 7 + r, off=(0, 5), alpha=0.35)
        x = -250; i = 0
        while x < W + MARG:
            w = 30 + (i * 37 + r * 11) % 26; h = 120 + (i * 53 + r * 29) % 62
            P(ctx, R(x, y + 186 - h, x + w, y + 186), cores[(i * 3 + r) % len(cores)], 100 + i + r * 40, off=(2, 3), alpha=0.2, grao=0.45)
            traco(ctx, [(x + 5, y + 186 - h + 18), (x + w - 5, y + 186 - h + 18)], "#F4E3A8", 3, 0.7)
            if i % 4 == 1:
                traco(ctx, [(x + 5, y + 186 - 40), (x + w - 5, y + 186 - 40)], "#F4E3A8", 3, 0.5)
            x += w + 3; i += 1
    plano(ctx, R(-MARG, CH, W + MARG, H + MARG), "#9A6A3E", 0.7)
    _tabuas(ctx, CH + 6, "#9A6A3E", a=0.28)
    g = cairo.RadialGradient(W * 0.5, 700, 60, W * 0.5, 800, 900); g.add_color_stop_rgba(0, 1, 0.82, 0.45, 0.30); g.add_color_stop_rgba(1, 1, 0.82, 0.45, 0)       # luz quente de 1912
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


def pos_livraria(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.35, (0.1, 0.05, 0.02))


def fundo_escritorio(ctx, t, cena):
    CH = CH_ESCRIT
    plano(ctx, R(-MARG, -MARG, W + MARG, CH), "#7C8F85")
    for x in range(-240, int(W + MARG), 160):                                      # listras de papel de parede
        plano(ctx, R(x, -MARG, x + 70, CH), "#738A7F", 0.4)
    P(ctx, R(-MARG, CH - 230, W + MARG, CH + 2), "#4F5E58", 8, off=(0, -6), alpha=0.25)      # lambri
    P(ctx, R(-MARG, CH - 244, W + MARG, CH - 226), "#B8B29A", 9, off=(0, 4), alpha=0.25)
    # janela com persiana e luz da lampada do teto
    P(ctx, R(380, 230, 700, 640), "#2B3340", 10, off=(8, 10), alpha=0.35)
    for k in range(9):
        plano(ctx, R(392, 244 + k * 43, 688, 244 + k * 43 + 32), "#C7BFA0", 0.5)
    # arquivos (armarios de gavetas)
    for i, x0 in enumerate((20, 760)):
        P(ctx, R(x0, CH - 560, x0 + 250, CH), "#5C6B6E", 12 + i, off=(6, 8), alpha=0.3)
        for g_ in range(4):
            P(ctx, R(x0 + 12, CH - 540 + g_ * 130, x0 + 238, CH - 424 + g_ * 130), "#6F8084", 20 + g_ + i * 5, off=(2, 3), alpha=0.2, grao=0.4)
            P(ctx, R(x0 + 100, CH - 500 + g_ * 130, x0 + 150, CH - 482 + g_ * 130), "#C9C3A8", 40 + g_, off=(1, 2), alpha=0.2, borda=False)
    plano(ctx, R(-MARG, CH, W + MARG, H + MARG), "#B9B29A", 0.6)
    for r in range(8):                                                             # piso de ladrilho xadrez em perspectiva
        y0 = CH + r ** 1.5 * 24; y1 = CH + (r + 1) ** 1.5 * 24
        for c_ in range(-8, 18):
            if (c_ + r) % 2:
                xa = 540 + (c_ * 120 - 540) * (1 + r * 0.22); xb = 540 + ((c_ + 1) * 120 - 540) * (1 + r * 0.22)
                ctx.rectangle(xa, y0, xb - xa, y1 - y0); ctx.set_source_rgba(0.3, 0.28, 0.22, 0.10); ctx.fill()
    g = cairo.RadialGradient(W * 0.5, 120, 40, W * 0.5, 600, 1000); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.28); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


def pos_escritorio(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.32, (0.05, 0.05, 0.05))


FUNDOS = {"sala": (fundo_sala, pos_sala), "quadro": (fundo_quadro, pos_quadro), "livraria": (fundo_livraria, pos_livraria), "escritorio": (fundo_escritorio, pos_escritorio)}


# =========================================================================== OBJETOS
def desenha_abajur_chao(ctx, st, t, pal, seed):
    """Abajur de chao aceso (luz quente). Altura nativa 560. Origem na base."""
    fl = 0.93 + 0.07 * math.sin(t * 7 + seed)
    g = cairo.RadialGradient(0, -440, 30, 0, -440, 360); g.add_color_stop_rgba(0, 1, 0.85, 0.45, 0.55 * fl); g.add_color_stop_rgba(1, 1, 0.85, 0.45, 0)
    ctx.rectangle(-380, -820, 760, 760); ctx.set_source(g); ctx.fill()
    P(ctx, pts_elipse(0, -8, 78, 16, 16), "#3B2A1D", seed + 1, off=(3, 4), alpha=0.3, suave=True)
    P(ctx, R(-9, -380, 9, -10), "#8A6B3A", seed + 2, off=(3, 3), alpha=0.25)
    P(ctx, [(-96, -376), (96, -376), (60, -520), (-60, -520)], "#F4D88A", seed + 3, off=(4, 5), alpha=0.25)
    P(ctx, [(-60, -520), (60, -520), (60, -530), (-60, -530)], "#C9A227", seed + 4, off=(0, 2), alpha=0.2, borda=False)
    return {"corpo": (-100, -535, 100, 0)}


def desenha_mesa_longa(ctx, st, t, pal, seed):
    """Mesa longa de madeira de sala de leitura, vista de frente com o tampo em perspectiva (superficie de apoio em y = -245). Largura 760, altura nativa 245. Origem na base."""
    P(ctx, [(-380, -245), (380, -245), (364, -272), (-364, -272)], "#C28D55", seed + 1, off=(0, -4), alpha=0.2, grao=0.5)                 # tampo (visto de cima)
    for k in range(5):
        traco(ctx, [(-360 + k * 8, -270 + k * 5), (360 - k * 8, -270 + k * 5)], "#8A5C35", 2, 0.35)
    P(ctx, R(-380, -245, 380, -216), "#8F5E34", seed + 2, off=(0, 8), alpha=0.35)                                                          # frente do tampo
    for sx_ in (-340, 316):
        P(ctx, R(sx_, -216, sx_ + 24, -8), "#6B4527", seed + 3 + int(sx_), off=(5, 4), alpha=0.3)
    P(ctx, R(-340, -150, 340, -126), "#7A4F2B", seed + 9, off=(0, 5), alpha=0.25)
    return {"corpo": (-385, -275, 385, 0)}


def _pagina_quad(lado, topo, base, gut=-4, ext=230):
    s = 1 if lado > 0 else -1
    return [(gut, base), (gut + s * ext, base - 8), (gut + s * (ext - 20), topo), (gut, topo - 6)]


def _planta(ctx, x, y, esc=1.0):
    traco(ctx, [(x, y), (x + 4, y - 60), (x - 2, y - 110)], "#3F7A3C", 4)
    for dx, dy, r in ((-26, -78, 22), (28, -96, 24), (-22, -112, 18), (6, -128, 20)):
        elip(ctx, x + dx, y + dy, r, r * 0.55, "#5FA05A", 0.9)
    for k in range(-3, 4):                                                                  # raizes demais
        traco(ctx, [(x + 2, y), (x + k * 14, y + 18), (x + k * 24 + (k % 2) * 6, y + 40)], "#8E5A2B", 3, 0.95)
    elip(ctx, x + 40, y - 120, 9, 9, "#C0392B", 0.9)


def _letras(ctx, x0, x1, y, cor="#5A3E2A", seed=0, a=0.85):
    x = x0
    while x < x1:
        w = 8 + (int(x) * 7 + seed) % 11
        traco(ctx, [(x, y), (x + w * 0.4, y - 8), (x + w * 0.7, y + 3), (x + w, y - 5)], cor, 2.4, a)
        x += w + 5


def _mancha(ctx, x, y, rx, ry, corte=None, a=0.8):
    """Mancha d'agua marrom (borda irregular, anel mais escuro de maré, gota). `corte` = x do vinco onde ela termina de vez (clip)."""
    ctx.save()
    if corte is not None:
        ctx.rectangle(corte, y - ry - 20, 400, ry * 2 + 40) if rx > 0 else ctx.rectangle(corte - 400, y - ry - 20, 400, ry * 2 + 40)
        ctx.clip()
    def blob(k, r0):
        return [(x + math.cos(i * math.tau / 28) * rx * k * (1 + 0.09 * math.sin(i * 1.9 + r0) + 0.05 * math.sin(i * 4.3)),
                 y + math.sin(i * math.tau / 28) * ry * k * (1 + 0.12 * math.sin(i * 2.3 + r0))) for i in range(28)]
    path_suave(ctx, blob(1.0, 0.0), True); ctx.set_source_rgba(*hexc("#B98543"), a * 0.85); ctx.fill_preserve()
    ctx.set_source_rgba(*hexc("#6B3E1B"), a); ctx.set_line_width(4); ctx.stroke()
    path_suave(ctx, blob(0.7, 1.3), True); ctx.set_source_rgba(*hexc("#D2A468"), a * 0.7); ctx.fill()
    ctx.restore()


def desenha_livro_voy(ctx, st, t, pal, seed):
    """Livro antigo. `modo`: aberto (padrao: planta e raizes a esquerda, escrita curva a direita, MANCHA D'AGUA na margem de cima da direita que PARA seca no vinco) |
    duas (duas paginas distantes com meia-mancha em cada e a folha cortada que continua; barbante vermelho liga os dois lados) | fechado (capa de velino) | lombada (de lado, costura a mostra).
    Largura nativa ~470, altura ~200. Origem na base (centro)."""
    modo = st.get("modo", "aberto")
    if modo == "fechado":   # livro GROSSO fechado, visto de frente com a lombada a esquerda: ~160 larg x 170 alt
        P(ctx, R(-84, -4, 92, 0), "#4A3626", seed + 1, off=(3, 4), alpha=0.3)                          # sombra/base
        P(ctx, R(-80, -170, -44, -2), "#6B4A2B", seed + 2, off=(3, 4), alpha=0.3, grao=0.7)            # lombada (couro escuro)
        for yb in (-140, -100, -60, -22):                                                               # nervuras da lombada
            P(ctx, R(-80, yb - 4, -44, yb + 4), "#3E2A18", seed + 3, off=(0, 0), alpha=0, borda=False)
        P(ctx, R(-44, -170, 82, -2), "#D8C9A0", seed + 4, off=(6, 7), alpha=0.3, grao=0.7)             # capa de velino gasta
        P(ctx, R(-44, -170, -34, -2), "#B7A678", seed + 5, off=(0, 0), alpha=0, borda=False)            # vinco da capa junto a lombada
        elip(ctx, 14, -118, 30, 22, "#C8B684", 0.55); elip(ctx, 52, -40, 18, 14, "#BCA970", 0.5)      # manchas de uso no velino
        traco(ctx, [(-24, -150), (68, -150)], "#8A7A52", 3); traco(ctx, [(-24, -26), (68, -26)], "#8A7A52", 3)
        elip(ctx, 20, -86, 13, 13, "#A8642C", 0.9); elip(ctx, 20, -86, 6, 6, "#C9A227", 0.9)
        P(ctx, R(82, -166, 94, -6), "#F2E6C2", seed + 6, off=(0, 0), alpha=0.2, grao=0.5)               # bloco de folhas a direita
        for yy in range(-158, -10, 12):
            traco(ctx, [(83, yy), (93, yy)], "#BFAE80", 1.6, 0.8)
        return {"corpo": (-84, -172, 96, 0)}
    if modo == "lombada":
        P(ctx, R(-150, -30, 150, 0), "#6B4A2B", seed + 1, off=(3, 4), alpha=0.3)
        P(ctx, R(-146, -190, 146, -30), "#C9B98A", seed + 2, off=(6, 7), alpha=0.3, grao=0.7)
        for k in range(5):                                                                    # nervuras e costura a mostra
            x = -110 + k * 55
            P(ctx, R(x - 6, -190, x + 6, -30), "#8A7A52", seed + 3 + k, off=(0, 0), alpha=0, borda=False)
            for j in range(4):
                traco(ctx, [(x - 22, -170 + j * 34), (x + 22, -154 + j * 34)], "#5A3E2A", 2.6, 0.9); traco(ctx, [(x - 22, -154 + j * 34), (x + 22, -170 + j * 34)], "#5A3E2A", 2.6, 0.9)
        return {"corpo": (-150, -192, 150, 0)}
    # --- aberto / duas: paginas inclinadas (livro apoiado em ~55 graus para o leitor ver)
    P(ctx, [(-246, 0), (246, 0), (246, -8), (-246, -14)], "#5A3E24", seed + 1, off=(4, 6), alpha=0.35)
    if modo == "duas":
        # pagina A (esquerda) e pagina B (distante, direita), vao no meio
        A_ = [(-230, -6), (-34, -10), (-34, -186), (-212, -176)]
        B_ = [(34, -10), (230, -6), (212, -176), (34, -186)]
        P(ctx, A_, "#EFE2BC", seed + 2, off=(3, 4), alpha=0.25, grao=0.7); P(ctx, B_, "#EFE2BC", seed + 3, off=(3, 4), alpha=0.25, grao=0.7)
        _letras(ctx, -200, -48, -92, seed=1); _letras(ctx, -200, -48, -66, seed=5); _letras(ctx, 52, 205, -92, seed=3); _letras(ctx, 52, 205, -66, seed=8)
        ctx.save(); ctx.rectangle(-230, -190, 196, 190); ctx.clip(); _mancha(ctx, -14, -158, 60, 20, a=0.85); ctx.restore()
        ctx.save(); ctx.rectangle(34, -190, 196, 190); ctx.clip(); _mancha(ctx, 54, -158, 60, 20, a=0.85); ctx.restore()
        # folha cortada na borda, continua na pagina distante
        ctx.save(); ctx.rectangle(-230, -190, 196, 190); ctx.clip(); elip(ctx, -22, -34, 32, 15, "#5FA05A", 0.95); ctx.restore()
        ctx.save(); ctx.rectangle(34, -190, 196, 190); ctx.clip(); elip(ctx, 46, -34, 32, 15, "#5FA05A", 0.95); ctx.restore()
        p0, p1 = (-26, -168), (46, -168)                                                       # barbante vermelho ligando as duas metades da mancha
        for dx, dy, cor, lw, al in ((3, 5, "#2A140A", 5, 0.35), (0, 0, "#C0392B", 4.5, 1.0)):
            ctx.move_to(p0[0] + dx, p0[1] + dy); ctx.curve_to(-26 + dx, -250 + dy, 46 + dx, -250 + dy, p1[0] + dx, p1[1] + dy)
            ctx.set_source_rgba(*hexc(cor), al); ctx.set_line_width(lw); ctx.stroke()
        for p in (p0, p1):
            elip(ctx, p[0], p[1], 9, 9, "#C0392B"); elip(ctx, p[0] - 3, p[1] - 3, 3, 3, "#F6B3A8")
        return {"corpo": (-250, -260, 250, 0)}
    L_ = [(-4, -6), (-232, -4), (-216, -178), (-4, -186)]; R_ = [(4, -6), (232, -4), (216, -178), (4, -186)]
    P(ctx, L_, "#EFE2BC", seed + 2, off=(3, 4), alpha=0.25, grao=0.7); P(ctx, R_, "#F2E6C2", seed + 3, off=(3, 4), alpha=0.25, grao=0.7)
    _planta(ctx, -118, -26)
    _letras(ctx, -204, -140, -168, seed=1, a=0.6); _letras(ctx, -90, -30, -150, seed=2, a=0.6)
    for k in range(5):
        _letras(ctx, 24, 200 - (k % 2) * 16, -118 + k * 24, seed=k * 3)
    if st.get("mancha", True):
        ctx.save(); ctx.move_to(*R_[0]); [ctx.line_to(*q) for q in R_[1:]]; ctx.close_path(); ctx.clip()
        _mancha(ctx, 4, -156, 88, 24, a=0.95); ctx.restore()                                                                          # termina seca no vinco
        traco(ctx, [(5, -184), (5, -130)], "#5A3A1A", 3.4, 0.9)
    traco(ctx, [(0, -190), (0, 0)], "#8A6B3A", 3, 0.7)
    return {"corpo": (-250, -192, 250, 0)}


def desenha_regua(ctx, st, t, pal, seed):
    """Regua de madeira deitada (com tracos de polegada). Largura 360, altura nativa 30. Origem na base."""
    P(ctx, [(-180, 0), (180, 0), (176, -26), (-176, -26)], "#D9B26B", seed + 1, off=(3, 5), alpha=0.3, grao=0.5)
    for k in range(10):
        traco(ctx, [(-160 + k * 36, -26), (-160 + k * 36, -14 if k % 2 else -8)], "#3B2A1D", 2.4)
    return {"corpo": (-182, -28, 182, 0)}


def desenha_folha_dobravel(ctx, st, t, pal, seed):
    """Folha dobravel aberta (mapa circular de estrelas, raiz de planta com raizes demais, linhas de escrita curva). Largura 300, altura 360. Origem no CENTRO."""
    P(ctx, R(-150, -180, 150, 180), "#F0E3BC", seed + 1, off=(6, 8), alpha=0.32, grao=0.7)
    traco(ctx, [(-50, -180), (-50, 180)], "#CDBB8A", 2, 0.7); traco(ctx, [(50, -180), (50, 180)], "#CDBB8A", 2, 0.7)
    cx, cy = 0, -40
    for r in (96, 70, 44):
        ctx.arc(cx, cy, r, 0, math.tau); ctx.set_source_rgba(*hexc("#3C6E8F"), 0.85); ctx.set_line_width(3); ctx.stroke()
    for k in range(12):
        a = k * math.pi / 6
        traco(ctx, [(cx + math.cos(a) * 44, cy + math.sin(a) * 44), (cx + math.cos(a) * 96, cy + math.sin(a) * 96)], "#3C6E8F", 2.2, 0.8)
        elip(ctx, cx + math.cos(a + 0.26) * 82, cy + math.sin(a + 0.26) * 82, 6, 6, "#E0B020", 0.95)
    elip(ctx, cx, cy, 14, 14, "#C0392B", 0.9)
    _planta(ctx, 0, 150)
    _letras(ctx, -130, -60, -170, seed=3, a=0.7); _letras(ctx, 60, 130, -170, seed=4, a=0.7)
    return {"corpo": (-152, -182, 152, 182)}


def desenha_lupa_inv(ctx, st, t, pal, seed):
    """Lupa (lente com brilho, cabo de madeira para baixo-esquerda). Lente de raio 34. Origem no CENTRO da lente."""
    traco(ctx, [(-24, 24), (-62, 62)], "#6B4527", 10, 1.0)
    elip(ctx, 0, 0, 38, 38, "#4A3626"); elip(ctx, 0, 0, 31, 31, "#CFE6F0", 0.75); elip(ctx, -9, -10, 9, 6, "#FFFFFF", 0.9)
    return {"corpo": (-70, -40, 40, 70)}


def desenha_tira_pergaminho(ctx, st, t, pal, seed):
    """Tira de pergaminho presa com alfinete e etiqueta de laboratorio com o simbolo 14C (carbono). Largura 270, altura 130. Origem no CENTRO."""
    P(ctx, R(-135, -45, 135, 45), "#E1CC95", seed + 1, off=(6, 8), alpha=0.35, grao=0.8)
    for k in range(3):
        _letras(ctx, -118, 100 - k * 18, -22 + k * 22, seed=k * 2, a=0.55)
    P(ctx, [(70, 20), (136, 20), (136, 78), (70, 78)], "#F7F3E8", seed + 2, off=(4, 5), alpha=0.3)
    elip(ctx, 128, 28, 4, 4, "#8A7A52")
    ctx.save(); ctx.translate(103, 50); ctx.set_source_rgb(*hexc("#2B2530")); ctx.select_font_face("Fredoka", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(26)
    xb, yb, tw, th, _, _ = ctx.text_extents("14C"); ctx.move_to(-tw / 2 - xb, th / 2 + yb * 0 - 4); ctx.show_text("14C"); ctx.restore()
    Q = __import__("estilos.quadro_investigacao", fromlist=["_pino"]); Q._pino(ctx, -100, -40, "#C0392B", 11)
    return {"corpo": (-140, -60, 140, 80)}


def desenha_cartao_data(ctx, st, t, pal, seed):
    """Cartao em branco preso ao quadro (o texto 'EARLY 1400s' vem por elemento texto). Largura 220, altura 130. Origem no CENTRO."""
    P(ctx, R(-110, -65, 110, 65), "#F7F3E8", seed + 1, off=(6, 8), alpha=0.35, grao=0.5)
    for k in range(2):
        traco(ctx, [(-86, -10 + k * 30), (86, -10 + k * 30)], "#CDBB8A", 2, 0.7)
    Q = __import__("estilos.quadro_investigacao", fromlist=["_pino"]); Q._pino(ctx, 0, -58, "#2F6FB0", 11)
    return {"corpo": (-112, -78, 112, 68)}


def desenha_caixote_palha(ctx, st, t, pal, seed):
    """Caixote de madeira aberto com palha saindo. Largura 330, altura nativa 190. Origem na base."""
    for k in range(9):
        traco(ctx, [(-120 + k * 30, -168), (-130 + k * 32, -226 + (k % 3) * 12)], "#E0B84A", 4, 0.95)
    P(ctx, R(-165, -190, 165, 0), "#A8742F", seed + 1, off=(7, 6), alpha=0.35, grao=0.6)
    for k in range(3):
        traco(ctx, [(-165, -150 + k * 62), (165, -150 + k * 62)], "#5A3E24", 4, 0.8)
    traco(ctx, [(-165, -190), (165, -190)], "#5A3E24", 6)
    return {"corpo": (-168, -230, 168, 0)}


def desenha_escrivaninha_40(ctx, st, t, pal, seed):
    """Escrivaninha de metal dos anos 1940 com maquina de escrever e papeis; `cartoes` (0 a 1): cartoes perfurados empilhados por cima. Largura 620, altura nativa 260 (tampo em y = -260). Origem na base."""
    P(ctx, [(-310, -260), (310, -260), (292, -288), (-292, -288)], "#8A9A8C", seed + 1, off=(0, -3), alpha=0.2)
    P(ctx, R(-310, -260, 310, -226), "#6E7F72", seed + 2, off=(0, 8), alpha=0.35)
    P(ctx, R(-300, -226, -170, -4), "#5C6B6E", seed + 3, off=(5, 5), alpha=0.3); P(ctx, R(170, -226, 300, -4), "#5C6B6E", seed + 4, off=(5, 5), alpha=0.3)
    for g_ in range(3):
        P(ctx, R(-286, -210 + g_ * 66, -184, -166 + g_ * 66), "#6F8084", seed + 6 + g_, off=(1, 2), alpha=0.2, borda=False); P(ctx, R(-250, -194 + g_ * 66, -220, -184 + g_ * 66), "#C9C3A8", seed + 10, off=(0, 1), alpha=0.1, borda=False)
    # maquina de escrever
    P(ctx, R(40, -330, 170, -288), "#2B3340", seed + 20, off=(4, 5), alpha=0.3)
    P(ctx, R(30, -352, 180, -330), "#C9C3A8", seed + 21, off=(3, 4), alpha=0.25)
    for r_ in range(3):
        for k in range(7):
            elip(ctx, 52 + k * 17, -318 + r_ * 8, 4, 3.5, "#D8D2B8", 0.9)
    P(ctx, R(70, -376, 150, -352), "#F4EBD0", seed + 22, off=(2, 3), alpha=0.2, borda=False)
    # papeis soltos
    P(ctx, [(-250, -290), (-150, -294), (-146, -262), (-254, -260)], "#F4EBD0", seed + 23, off=(3, 4), alpha=0.25)
    k = float(st.get("cartoes", 0.0))
    if k > 0:
        for i in range(int(2 + 6 * k)):
            ctx.save(); ctx.translate(-70 + (i * 37 % 150) - 40, -292 - (i % 4) * 6); ctx.rotate(math.radians(((i * 29) % 40) - 20))
            P(ctx, R(-34, -20, 34, 20), ["#F4E3A8", "#E9DCB4", "#DCE6C0"][i % 3], seed + 30 + i, off=(2, 3), alpha=0.25)
            for h in range(6):
                ctx.rectangle(-26 + h * 9, -10, 4, 7); ctx.rectangle(-26 + ((h * 5) % 6) * 9, 3, 4, 7)
            ctx.set_source_rgba(0.1, 0.07, 0.04, 0.8); ctx.fill(); ctx.restore()
    return {"corpo": (-312, -380, 312, 0)}


def desenha_quadro_maquina(ctx, st, t, pal, seed):
    """Quadro na parede com o desenho de uma maquina de cifra (rotores) e carimbo vermelho de visto. Largura 300, altura 240. Origem no CENTRO."""
    P(ctx, R(-150, -120, 150, 120), "#4A3626", seed + 1, off=(7, 9), alpha=0.35, grao=0.3)
    P(ctx, R(-132, -102, 132, 102), "#EFE6C8", seed + 2, off=(0, 0), alpha=0, borda=False, grao=0.6)
    P(ctx, R(-90, -10, 90, 60), "#4B5A5C", seed + 3, off=(3, 4), alpha=0.25)
    for k in range(4):
        elip(ctx, -60 + k * 40, -34, 17, 22, "#8A9A8C"); traco(ctx, [(-60 + k * 40, -52), (-60 + k * 40, -16)], "#2B3340", 2.4, 0.8)
    for r_ in range(2):
        for k in range(8):
            elip(ctx, -70 + k * 20, 14 + r_ * 16, 5, 5, "#D8D2B8", 0.95)
    ctx.save(); ctx.translate(72, 62); ctx.rotate(math.radians(-14)); ctx.arc(0, 0, 36, 0, math.tau); ctx.set_source_rgba(*hexc("#C0392B"), 0.9); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-17, 2); ctx.line_to(-5, 15); ctx.line_to(19, -14); ctx.set_line_width(9); ctx.stroke(); ctx.restore()
    return {"corpo": (-152, -122, 152, 122)}


def desenha_relogio_giratorio(ctx, st, t, pal, seed):
    """Relogio de parede com ponteiros girando rapido. Raio 75. Origem no CENTRO."""
    elip(ctx, 5, 7, 77, 77, "#000000", 0.25); elip(ctx, 0, 0, 77, 77, "#3B2A1D"); elip(ctx, 0, 0, 67, 67, "#F4EBD0")
    for k in range(12):
        a = k * math.pi / 6; traco(ctx, [(math.cos(a) * 56, math.sin(a) * 56), (math.cos(a) * 64, math.sin(a) * 64)], "#2B2530", 3)
    v = float(st.get("vel", 5.0)); am = t * v; ah = am / 12
    traco(ctx, [(0, 0), (math.sin(am) * 55, -math.cos(am) * 55)], "#2B2530", 4); traco(ctx, [(0, 0), (math.sin(ah) * 36, -math.cos(ah) * 36)], "#2B2530", 6)
    elip(ctx, 0, 0, 6, 6, "#C0392B")
    return {"corpo": (-80, -80, 80, 80)}


def desenha_bandeira_us(ctx, st, t, pal, seed):
    """Bandeira americana pendurada (listras, campo azul com estrelas pontilhadas) com leve balanco. Largura 300, altura 190. Origem no CENTRO."""
    ctx.save(); ctx.rotate(math.radians(1.2 * math.sin(t * 0.9)))
    traco(ctx, [(-160, -112), (160, -112)], "#6B4527", 7)
    P(ctx, R(-150, -100, 150, 90), "#F4F1E8", seed + 1, off=(6, 8), alpha=0.3, grao=0.5)
    for k in range(7):
        plano(ctx, R(-150, -100 + k * 29.2, 150, -100 + k * 29.2 + 14.6), "#B2362B", 0.4)
    P(ctx, R(-150, -100, -20, -6), "#2B3A67", seed + 2, off=(0, 0), alpha=0, borda=False)
    for r_ in range(4):
        for k in range(6):
            elip(ctx, -138 + k * 20 + (r_ % 2) * 10, -86 + r_ * 20, 3.6, 3.6, "#F4F1E8", 0.95)
    ctx.restore()
    return {"corpo": (-160, -114, 160, 92)}


def desenha_cartoes_perf(ctx, st, t, pal, seed):
    """Cartoes perfurados espalhados no chao. Largura 640, altura nativa 60. Origem na base."""
    for i in range(14):
        x = -290 + (i * 97) % 580; y = -10 - (i * 13) % 34
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(((i * 37) % 60) - 30)); ctx.scale(1, 0.4)
        P(ctx, R(-40, -24, 40, 24), ["#F4E3A8", "#E9DCB4", "#DCE6C0"][i % 3], seed + i, off=(2, 4), alpha=0.25)
        for h in range(6):
            ctx.rectangle(-30 + h * 10, -10, 5, 8); ctx.rectangle(-30 + ((h * 5) % 6) * 10, 4, 5, 8)
        ctx.set_source_rgba(0.1, 0.07, 0.04, 0.8); ctx.fill(); ctx.restore()
    return {"corpo": (-340, -60, 340, 0)}


def desenha_folhas_solucao(ctx, st, t, pal, seed):
    """Quatro folhas 'SOLUTION' presas no quadro (rabiscos); `u` 0 a 1: cada uma recebe um carimbo vermelho (circulo cortado) uma apos a outra. Largura 700, altura 280. Origem no CENTRO."""
    u = float(st.get("u", 1.0)); Q = __import__("estilos.quadro_investigacao", fromlist=["_pino"])
    pos = [(-255, -30, -4), (-85, 20, 3), (85, -25, -3), (255, 15, 4)]
    for i, (x, y, rot) in enumerate(pos):
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(rot))
        P(ctx, R(-78, -108, 78, 108), "#F4EBD0", seed + i, off=(6, 8), alpha=0.32, grao=0.5)
        traco(ctx, [(-50, -78), (50, -78)], "#2B2530", 5, 0.8)
        for k in range(5):
            _letras(ctx, -56, 52 - (k % 2) * 14, -44 + k * 22, "#6B5A44", seed=k + i, a=0.65)
        Q._pino(ctx, 0, -100, ["#C0392B", "#2F6FB0", "#E0B020", "#2E8B57"][i % 4], 11)
        k = max(0.0, min(1.0, u * 4 - i))
        if k > 0:
            s = 1 + 0.7 * (1 - k)
            ctx.save(); ctx.translate(0, 30); ctx.rotate(math.radians(-16)); ctx.scale(s, s)
            ctx.arc(0, 0, 52, 0, math.tau); ctx.set_source_rgba(*hexc("#C0392B"), 0.92 * k); ctx.set_line_width(9); ctx.stroke()
            ctx.move_to(-37, 37); ctx.line_to(37, -37); ctx.stroke(); ctx.restore()
        ctx.restore()
    return {"corpo": (-340, -140, 340, 140)}


def desenha_paginas_voando(ctx, st, t, pal, seed):
    """Paginas presas no quadro que se soltam, giram e voltam em OUTRA ordem (a ordem e' contada pelos pontos de cada pagina). `u` 0 a 1. Largura 760, altura 520. Origem no CENTRO."""
    u = float(st.get("u", 1.0)); Q = __import__("estilos.quadro_investigacao", fromlist=["_pino"])
    n = 6
    slots = [(-250 + (i % 3) * 250, -130 + (i // 3) * 260) for i in range(n)]
    ordem_ini = [0, 1, 2, 3, 4, 5]; ordem_fim = [3, 0, 5, 2, 4, 1]                   # pagina i vai para o slot ordem_fim[i]
    for i in range(n):
        a = slots[ordem_ini[i]]; b = slots[ordem_fim[i]]
        k = max(0.0, min(1.0, (u - 0.04 * i) / 0.7)); e = k * k * (3 - 2 * k)
        arco = math.sin(e * math.pi)
        x = a[0] + (b[0] - a[0]) * e; y = a[1] + (b[1] - a[1]) * e - 170 * arco
        rot = (math.radians(-4 + 8 * (i % 2)) * (1 - e)) + math.radians(540 * e * (1 if i % 2 else -1)) * 0 + math.radians(35 * math.sin(e * math.tau)) * (1 if i % 2 else -1)
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(1 + 0.12 * arco, 1 + 0.12 * arco)
        P(ctx, R(-84, -112, 84, 112), ["#F4EBD0", "#E9DCB4", "#DCE6E0"][i % 3], seed + i, off=(6 + 6 * arco, 8 + 8 * arco), alpha=0.32, grao=0.5)
        for kk in range(4):
            _letras(ctx, -60, 56 - (kk % 2) * 14, 8 + kk * 20, "#6B5A44", seed=kk + i, a=0.6)
        for d in range(i + 1):                                                            # pontos = numero da pagina (a ordem a olho)
            elip(ctx, -56 + d * 18, -88, 6, 6, "#C0392B", 0.95)
        if k >= 1.0:
            Q._pino(ctx, 0, -104, "#2F6FB0", 11)
        ctx.restore()
    return {"corpo": (-380, -300, 380, 260)}


def desenha_paginas_chao(ctx, st, t, pal, seed):
    """Fileira longa de paginas soltas deitadas (vistas em perspectiva) numa faixa; a Pipo anda por cima. Largura 1000, altura nativa 70. Origem na base."""
    for i in range(9):
        x = -450 + i * 112
        P(ctx, [(x - 46, -4), (x + 50, -4), (x + 42, -62), (x - 38, -62)], ["#F4EBD0", "#E9DCB4", "#DCE6E0"][i % 3], seed + i, off=(3, 4), alpha=0.28, grao=0.5)
        for kk in range(3):
            _letras(ctx, x - 30, x + 28, -44 + kk * 14, "#6B5A44", seed=kk + i, a=0.5)
        for d in range((i * 5) % 4 + 1):
            elip(ctx, x - 28 + d * 11, -54, 3, 2.4, "#C0392B", 0.95)
    return {"corpo": (-500, -66, 500, 0)}


def desenha_duas_paginas(ctx, st, t, pal, seed):
    """Duas paginas soltas erguidas contra a luz do abajur; `u` 0 a 1: a de tras desliza ate a mancha das duas se encontrar (aparece um brilho). Largura 150, altura 130. Origem no CENTRO."""
    u = float(st.get("u", 0.0)); e = u * u * (3 - 2 * u)
    if e > 0.95:
        g = cairo.RadialGradient(0, 0, 8, 0, 0, 110); g.add_color_stop_rgba(0, 1, 0.92, 0.5, 0.8); g.add_color_stop_rgba(1, 1, 0.92, 0.5, 0)
        ctx.arc(0, 0, 110, 0, math.tau); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.translate(-14, 0); ctx.rotate(math.radians(-5))
    P(ctx, R(-48, -62, 48, 62), "#F4EBD0", seed + 1, off=(3, 4), alpha=0.28, grao=0.5)
    ctx.save(); ctx.rectangle(-48, -62, 96, 124); ctx.clip(); _mancha(ctx, 48, -34, 40, 18, a=0.9); ctx.restore(); ctx.restore()
    ctx.save(); ctx.translate(34 - 8 * e, -62 * (1 - e) + 0); ctx.rotate(math.radians(6 * (1 - e)))
    P(ctx, R(-48, -62, 48, 62), "#EFE2BC", seed + 2, off=(3, 4), alpha=0.28, grao=0.5)
    ctx.save(); ctx.rectangle(-48, -62, 96, 124); ctx.clip(); _mancha(ctx, -48, -34 + 0, 40, 18, a=0.9); ctx.restore(); ctx.restore()
    return {"corpo": (-70, -130, 100, 70)}


def desenha_notebook(ctx, st, t, pal, seed):
    """Notebook aberto (tela com luz azulada e linhas de texto). Largura 130, altura 100. Origem na base."""
    P(ctx, [(-65, 0), (65, 0), (58, -12), (-58, -12)], "#8A9A8C", seed + 1, off=(2, 3), alpha=0.3)
    P(ctx, R(-56, -98, 56, -12), "#2B3340", seed + 2, off=(3, 4), alpha=0.3)
    plano(ctx, R(-48, -90, 48, -20), "#BFD9F2", 0.3)
    for k in range(4):
        traco(ctx, [(-38, -78 + k * 14), (30 - (k % 2) * 14, -78 + k * 14)], "#2F6FB0", 3, 0.7)
    return {"corpo": (-66, -100, 66, 0)}


def desenha_barbante(ctx, st, t, pal, seed):
    """Barbante vermelho esticado do alfinete na origem ate (`dx`, `dy`) em px de mundo; `u` 0 a 1 = quanto ja foi esticado; `sag` = barriga. Origem no CENTRO (ponto inicial)."""
    u = float(st.get("u", 1.0)); dx = float(st.get("dx", 300)); dy = float(st.get("dy", 0)); sag = float(st.get("sag", 40))
    Q = __import__("estilos.quadro_investigacao", fromlist=["_pino"])
    if u <= 0:
        return {"corpo": (-10, -10, 10, 10)}
    mx, my = dx / 2, dy / 2 + sag
    def pt(k):
        return ((1 - k) ** 2 * 0 + 2 * (1 - k) * k * mx + k * k * dx, (1 - k) ** 2 * 0 + 2 * (1 - k) * k * my + k * k * dy)
    for ox, oy, cor, lw, al in ((5, 8, "#1A0C06", 5, 0.35), (0, 0, "#C0392B", 4.5, 1.0)):
        ctx.move_to(ox, oy)
        for i in range(1, 29):
            q = pt(u * i / 28); ctx.line_to(q[0] + ox, q[1] + oy)
        ctx.set_source_rgba(*hexc(cor), al); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    Q._pino(ctx, 0, 0, "#C0392B", 11)
    if u >= 1.0:
        Q._pino(ctx, dx, dy, "#C0392B", 11)
    return {"corpo": (min(0, dx) - 12, min(0, dy) - 12, max(0, dx) + 12, max(0, dy) + sag + 12)}


OBJETOS = {k[8:]: v for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA = {"abajur_chao": (0, 90), "mesa_longa": (0, 330), "livro_voy": (0, 200), "regua": (0, 150), "caixote_palha": (0, 150), "escrivaninha_40": (0, 280),
               "cartoes_perf": (0, 300), "paginas_chao": (0, 450), "notebook": (0, 60),
               "folha_dobravel": (0, 0), "lupa_inv": (0, 0), "tira_pergaminho": (0, 0), "cartao_data": (0, 0), "quadro_maquina": (0, 0), "relogio_giratorio": (0, 0),
               "bandeira_us": (0, 0), "folhas_solucao": (0, 0), "paginas_voando": (0, 0), "duas_paginas": (0, 0), "barbante": (0, 0)}
