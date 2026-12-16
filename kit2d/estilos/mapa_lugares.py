"""Lugares do MAPA ANTIGO para o H de 07/12 (manuscrito Voynich): mesa de cartografo (sala), mapa da viagem Praga-Italia-Yale (quadro), livraria de mapas de 1912 e
sala de mapas dos anos 1940 (escritorio). A escolha e' pela PRIMEIRA palavra de cena["lugar"] antes dos ":" (sala | quadro | livraria | escritorio), como no investigacao_lugares.
Tudo sobre a textura de pergaminho do mapa_antigo (sepia, manchas, tinta marrom), contorno de ilha, hachura de mar, rosa dos ventos e rota pontilhada. Chao CLARO (areia/madeira velha)
para a sombra de contato da Pipo aparecer. Os objetos (livro, mesa, abajur, folhas...) sao os de investigacao_lugares (papel com grao e sombra projetada), reaproveitados.
`tarjas()`: faixa escura de couro atras de cada texto de tela (contraste do amarelo sobre o pergaminho claro)."""
import math, random, os
import cairo
from estilos import comum as K
from estilos import investigacao_lugares as IL
from estilos.comum import W, H, MARG, hexc, mix, escurece, clareia
from estilo import texto, medir, path_suave, clamp, ease_out_back, ease_in_out

LUGARES = IL.LUGARES
CH = {"sala": IL.CH_SALA, "quadro": IL.CH_QUADRO, "livraria": IL.CH_LIVRARIA, "escritorio": IL.CH_ESCRIT}
TINTA = hexc("#3B2A1A")
R, P, plano, traco, elip = IL.R, IL.P, IL.plano, IL.traco, IL.elip
_cache = {}


def tipo(lugar):
    return IL.tipo(lugar)


def _MA():
    import estilos.mapa_antigo as MA
    return MA


def _perg(ctx, x0=-MARG, y0=-MARG, x1=W + MARG, y1=H + MARG):
    """Pergaminho de fundo (a textura do mapa_antigo) esticado sobre o retangulo."""
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    ctx.translate(-MARG, -MARG); ctx.scale((W + 2 * MARG) / 540, (H + 2 * MARG) / 960); ctx.set_source_surface(_MA()._pergaminho(), 0, 0); ctx.paint(); ctx.restore()


def _veu(ctx, x0, y0, x1, y1, cor, a):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()


def _chao(ctx, y0, cor="#D3B27A", linhas="#5A3E24"):
    """Piso de tabuas claras de madeira velha (a Pipo e a sombra dela aparecem) em perspectiva."""
    _perg(ctx, -MARG, y0, W + MARG, H + MARG)
    _veu(ctx, -MARG, y0, W + MARG, H + MARG, cor, 0.62)
    IL._tabuas(ctx, y0 + 6, cor, cor_linha=hexc(linhas), a=0.34)
    g = cairo.LinearGradient(0, y0, 0, y0 + 90); g.add_color_stop_rgba(0, 0.15, 0.08, 0.03, 0.38); g.add_color_stop_rgba(1, 0.15, 0.08, 0.03, 0)   # sombra da parede no piso
    ctx.rectangle(-MARG, y0, W + 2 * MARG, 90); ctx.set_source(g); ctx.fill()


def _terras(ctx, x0, y0, x1, y1, seed, n=3, cor="#D8C48A"):
    """Ilhas de mapa (contorno de tinta, hachura de costa, montanhinhas) distribuidas no retangulo."""
    r = random.Random(seed); MA = _MA()
    for i in range(n):
        cx = r.uniform(x0 + (x1 - x0) * .2, x1 - (x1 - x0) * .2); cy = r.uniform(y0 + (y1 - y0) * .25, y1 - (y1 - y0) * .25)
        rx = (x1 - x0) * r.uniform(.12, .22); ry = (y1 - y0) * r.uniform(.12, .2)
        k = max(0.45, min(1.0, (x1 - x0) / 420)); ctx.save(); ctx.translate(cx, cy); ctx.scale(k, k)
        MA._ilha(ctx, 0, 0, rx / k, ry / k, seed * 7 + i, cor); ctx.restore()


def _ondas(ctx, x0, y0, x1, y1, seed, passo=34, a=0.3):
    r = random.Random(seed); MA = _MA()
    for j in range(int((y1 - y0) / passo)):
        y = y0 + 14 + j * passo
        for i in range(int((x1 - x0) / 96) + 1):
            x = x0 + 30 + i * 96 + (j % 2) * 48 + r.uniform(-8, 8)
            if x + 26 < x1:
                MA._tinta(ctx, [(x - 24, y), (x - 9, y - 7), (x + 9, y + 5), (x + 24, y - 2)], 2.2, a)


def mapa_pendurado(ctx, x0, y0, x1, y1, seed, moldura="#4A3626", rota=True, rosa=False, cor_folha="#E9D6A6"):
    """Mapa emoldurado na parede: folha de pergaminho, mar tracejado, ilhas, rota pontilhada com X, moldura de madeira com sombra projetada."""
    MA = _MA()
    P(ctx, R(x0 - 16, y0 - 16, x1 + 16, y1 + 16), moldura, seed, off=(8, 11), alpha=0.38, grao=0.3)
    plano(ctx, R(x0, y0, x1, y1), cor_folha, 0.8)
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    _ondas(ctx, x0, y0, x1, y1, seed, 30, 0.28); _terras(ctx, x0, y0, x1, y1, seed, 3)
    if rota:
        w, h = x1 - x0, y1 - y0
        pts = [(x0 + w * .16, y0 + h * .72), (x0 + w * .36, y0 + h * .46), (x0 + w * .58, y0 + h * .58), (x0 + w * .8, y0 + h * .3)]
        ctx.save(); ctx.set_dash([1, 15]); path_suave(ctx, pts, False); ctx.set_source_rgba(*hexc("#B5452B"), 0.95); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()
        MA._x(ctx, pts[-1][0], pts[-1][1], 0.55 * max(0.5, w / 420))
    if rosa:
        MA._rosa(ctx, x1 - (x1 - x0) * .22, y0 + (y1 - y0) * .24, min(x1 - x0, y1 - y0) * .16, 0)
    ctx.restore()
    for d, lw, a in ((8, 2.6, 0.8), (14, 1.4, 0.5)):                                    # filete duplo de mapa
        ctx.rectangle(x0 + d, y0 + d, x1 - x0 - 2 * d, y1 - y0 - 2 * d); ctx.set_source_rgba(*TINTA, a); ctx.set_line_width(lw); ctx.stroke()
    import estilos.quadro_investigacao as Q
    Q._pino(ctx, (x0 + x1) / 2, y0 - 8, "#B5452B", 10)


def _globo(ctx, x, y, r):
    """Globo de mesa: esfera de pergaminho com meridianos, aro de bronze e pe de madeira. (x, y) = onde o pe toca."""
    ctx.save(); ctx.translate(x, y)
    K.elipse_sombra(ctx, 0, 0, r * 0.9, r * 0.16, 0.38)
    P(ctx, [(-r * .42, 0), (r * .42, 0), (r * .24, -r * .3), (-r * .24, -r * .3)], "#6B4527", 3, off=(3, 3), alpha=0.3)
    cy = -r * 1.42
    g = cairo.RadialGradient(-r * .35, cy - r * .35, r * .1, 0, cy, r)
    g.add_color_stop_rgb(0, *hexc("#F2E2B0")); g.add_color_stop_rgb(0.7, *hexc("#CBAF6E")); g.add_color_stop_rgb(1, *hexc("#8E6C3A"))
    ctx.arc(0, cy, r, 0, math.tau); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.save(); ctx.arc(0, cy, r, 0, math.tau); ctx.clip()
    for k in (-0.55, -0.15, 0.25, 0.62):
        ctx.save(); ctx.translate(0, cy); ctx.scale(abs(k) * 1.0 + 0.05, 1); ctx.arc(0, 0, r, 0, math.tau); ctx.restore(); ctx.set_source_rgba(*TINTA, 0.32); ctx.set_line_width(2); ctx.stroke()
    for k in (-0.5, 0, 0.5):
        ctx.move_to(-r, cy + k * r); ctx.curve_to(-r * .4, cy + k * r + 14, r * .4, cy + k * r + 14, r, cy + k * r); ctx.set_source_rgba(*TINTA, 0.32); ctx.set_line_width(2); ctx.stroke()
    for (dx, dy, rx, ry) in ((-.25, -.2, .3, .22), (.3, .15, .26, .3), (-.1, .45, .22, .14)):
        elip(ctx, dx * r, cy + dy * r, rx * r, ry * r, "#7C9A8E", 0.55)
    ctx.restore()
    ctx.arc(0, cy, r * 1.12, math.radians(120), math.radians(420)); ctx.set_source_rgb(*hexc("#B58A3A")); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def _rolos(ctx, x0, y0, n, seed, comp=150, dir_=1):
    """Pilha de rolos de mapa amarrados com fita vermelha (extremidades de cima)."""
    r = random.Random(seed)
    for i in range(n):
        y = y0 + i * 26
        P(ctx, R(x0, y - 11, x0 + comp, y + 11), r.choice(["#E3CC95", "#D8BC80", "#EBDAAA"]), seed + i, off=(3, 5), alpha=0.28, grao=0.5)
        elip(ctx, x0, y, 6, 11, "#8E6C3A"); traco(ctx, [(x0 + comp * .5, y - 11), (x0 + comp * .5, y + 11)], "#B5452B", 5, 0.95)


# =========================================================================== FUNDOS (cada um e' desenhado UMA vez e guardado)
def _novo():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W + 2 * MARG, H + 2 * MARG); c = cairo.Context(s); c.translate(MARG, MARG)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    return s, c


def _blit(ctx, s):
    ctx.save(); ctx.set_source_surface(s, -MARG, -MARG); ctx.paint(); ctx.restore()


def _pagina_sala(ctx):
    c = CH["sala"]
    _perg(ctx, -MARG, -MARG, W + MARG, c)
    _veu(ctx, -MARG, -MARG, W + MARG, c, "#D9BF86", 0.30)
    for x in range(-200, int(W + MARG), 210):                                         # tiras verticais do papel de parede velho
        _veu(ctx, x, -MARG, x + 6, c, "#6B4A2B", 0.10)
    P(ctx, R(-MARG, c - 250, W + MARG, c + 2), "#7A5530", 8, off=(0, -7), alpha=0.3, grao=0.4)         # lambri de madeira
    for x in range(-200, int(W + MARG), 150):
        traco(ctx, [(x, c - 246), (x, c - 4)], "#4A3220", 3, 0.35)
    P(ctx, R(-MARG, c - 262, W + MARG, c - 240), "#4A3626", 9, off=(0, 4), alpha=0.3)                 # friso
    mapa_pendurado(ctx, 640, 330, 1010, 700, 21, rosa=True)                                         # mapas pendurados
    mapa_pendurado(ctx, 60, 360, 330, 600, 22, cor_folha="#E3CE9A")
    mapa_pendurado(ctx, 380, 420, 560, 600, 23, cor_folha="#EAD9AA", rota=False)
    MA = _MA(); MA._rosa(ctx, 300, 860, 92, 0)                                                       # rosa dos ventos pintada na parede
    _rolos(ctx, 640, 770, 3, 31, 330)                                                                # prateleira de rolos
    P(ctx, R(620, 856, 1010, 876), "#4A3626", 32, off=(0, 6), alpha=0.3)
    _globo(ctx, 960, 856, 52)
    _chao(ctx, c, "#C79F66")
    g = cairo.RadialGradient(780, 1000, 40, 780, 1000, 760); g.add_color_stop_rgba(0, 1, 0.84, 0.46, 0.34); g.add_color_stop_rgba(1, 1, 0.84, 0.46, 0)    # luz do abajur
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


def _pagina_quadro(ctx):
    c = CH["quadro"]; MA = _MA()
    x0, y0, x1, y1 = IL.BQ
    plano(ctx, R(-MARG, -MARG, W + MARG, c), "#5B4029", 0.5)                                          # parede escura de madeira (o mapa-mural e' a cara do quadro)
    import estilos.quadro_investigacao as Q
    Q._madeira(ctx, -MARG, -MARG, W + MARG, c, "#5B4029", 14, 6)
    for i in range(-1, 14):
        _veu(ctx, i * 90, -MARG, i * 90 + 5, c, "#1E120A", 0.35)
    # mapa-mural: pergaminho preso em dois rolos de madeira com cordas
    for dx in (-1, 1):
        traco(ctx, [(540 + dx * 330, 40), (540 + dx * 330, y0 - 38)], "#2A1A0D", 4, 0.85)
    elip(ctx, 540, 24, 8, 8, "#2A1A0D")
    P(ctx, R(x0 - 14, y0, x1 + 14, y1), "#3A2514", 21, off=(14, 20), alpha=0.5, grao=0.3)
    plano(ctx, R(x0, y0, x1, y1), "#D8C08A", 0.8)
    _veu(ctx, x0, y0, x1, y1, "#BDB78F", 0.30)
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    # ilhas do mapa da viagem (sem texto, so icones): Praga e Italia a direita, Yale a esquerda, o oceano no meio com monstro marinho e rosa dos ventos
    _ondas(ctx, x0, y0, x1, y1, 5, 38, 0.32)
    def ilha_(cx, cy, rx, ry, sd):
        MA._ilha(ctx, cx, cy, rx, ry, sd, "#DCC590")
    ilha_(820, 520, 130, 92, 11)                                                                      # Boemia (Praga)
    ilha_(210, 780, 150, 190, 12)                                                                     # Yale (America)
    ilha_(230, 1210, 120, 110, 13)
    bota = [(700, 760), (800, 730), (900, 780), (930, 860), (860, 900), (880, 990), (930, 1080), (880, 1110), (800, 1030), (780, 920), (720, 860)]   # a bota da Italia
    K.sombra_projetada(ctx, bota, (5, 6), 0.20, passos=2)
    path_suave(ctx, bota, True); ctx.set_source_rgba(*hexc("#DCC590"), 0.97); ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.9); ctx.set_line_width(4); ctx.stroke()
    for kk in (1.0,):
        for (mx, my) in ((780, 800), (860, 860), (830, 980)):
            MA._tinta(ctx, [(mx - 20, my + 12), (mx, my - 20), (mx + 20, my + 12)], 3, 0.8, suave=False)
    MA._monstro(ctx, 520, 1230, 0.0, 0.6)
    MA._rosa(ctx, 880, 1300, 74, 0)
    # icones das cidades: torre de Praga, cupula de Roma, predio de Yale (tinta)
    MA._tinta(ctx, [(800, 500), (800, 470), (812, 470), (812, 455), (824, 470), (836, 470), (836, 500)], 3, 0.9, suave=False)
    MA._tinta(ctx, [(786, 800), (786, 780), (800, 764), (814, 780), (814, 800)], 3, 0.9, suave=False)
    MA._tinta(ctx, [(160, 740), (160, 700), (200, 680), (240, 700), (240, 740)], 3, 0.9, suave=False)
    ctx.restore()
    for d, lw, a in ((10, 3.2, 0.85), (18, 1.6, 0.5)):
        ctx.rectangle(x0 + d, y0 + d, x1 - x0 - 2 * d, y1 - y0 - 2 * d); ctx.set_source_rgba(*TINTA, a); ctx.set_line_width(lw); ctx.stroke()
    for yy in (y0 - 4, y1 + 4):                                                                      # rolos de madeira
        P(ctx, R(x0 - 40, yy - 16, x1 + 40, yy + 16), "#6B4527", 22 + int(yy), off=(6, 9), alpha=0.4, grao=0.35)
        for xx in (x0 - 44, x1 + 44):
            elip(ctx, xx, yy, 18, 20, "#8E6C3A"); elip(ctx, xx, yy, 8, 9, "#3A2514")
    # chao claro de madeira velha (a Pipo fica no chao; sombra aparece)
    P(ctx, R(-MARG, c - 24, W + MARG, c + 6), "#3A2514", 5, off=(0, -4), alpha=0.35)
    _chao(ctx, c, "#C79F66")
    g = cairo.RadialGradient(W * 0.5, y0 - 80, 40, W * 0.5, y0 + 260, 1000); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.22); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


def _pagina_livraria(ctx):
    c = CH["livraria"]
    _perg(ctx, -MARG, -MARG, W + MARG, c)
    _veu(ctx, -MARG, -MARG, W + MARG, c, "#7A5530", 0.78)
    cores = ["#8E3B2E", "#2F5D50", "#C9A227", "#7A4B26", "#6B2F55", "#A8642C", "#4B6B3A", "#D8C9A0", "#7A2E2E", "#5B6E5A", "#B58A3A"]
    for rr, y in enumerate(range(40, int(c) - 30, 215)):                                         # estantes ate o teto: livros e rolos de mapa
        P(ctx, R(-MARG, y + 186, W + MARG, y + 208), "#3B2415", 7 + rr, off=(0, 5), alpha=0.35)
        x = -250; i = 0
        while x < W + MARG:
            if (i + rr * 3) % 9 == 4:                                                               # rolo de mapa na vertical (tubo com fita)
                P(ctx, R(x, y + 186 - 150, x + 34, y + 186), "#E3CC95", 300 + i + rr * 40, off=(2, 3), alpha=0.2, grao=0.6)
                elip(ctx, x + 17, y + 186 - 150, 17, 5, "#C9A468"); traco(ctx, [(x, y + 186 - 90), (x + 34, y + 186 - 90)], "#B5452B", 5, 0.95)
                x += 38; i += 1; continue
            w = 30 + (i * 37 + rr * 11) % 26; h = 120 + (i * 53 + rr * 29) % 62
            P(ctx, R(x, y + 186 - h, x + w, y + 186), cores[(i * 3 + rr) % len(cores)], 100 + i + rr * 40, off=(2, 3), alpha=0.2, grao=0.45)
            traco(ctx, [(x + 5, y + 186 - h + 18), (x + w - 5, y + 186 - h + 18)], "#F4E3A8", 3, 0.7)
            x += w + 3; i += 1
    mapa_pendurado(ctx, 90, 470, 440, 780, 41, rota=True)                                            # mapas pendurados entre as estantes
    mapa_pendurado(ctx, 650, 470, 990, 780, 42, rosa=True, cor_folha="#E3CE9A")
    _globo(ctx, 70, 1150, 70)
    _chao(ctx, c, "#C9A268")
    g = cairo.RadialGradient(W * 0.5, 700, 60, W * 0.5, 800, 900); g.add_color_stop_rgba(0, 1, 0.82, 0.45, 0.30); g.add_color_stop_rgba(1, 1, 0.82, 0.45, 0)
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


def _pagina_escritorio(ctx):
    c = CH["escritorio"]; MA = _MA()
    _perg(ctx, -MARG, -MARG, W + MARG, c)
    _veu(ctx, -MARG, -MARG, W + MARG, c, "#B7B58A", 0.50)
    for x in range(-240, int(W + MARG), 160):
        _veu(ctx, x, -MARG, x + 70, c, "#8E8A5E", 0.10)
    P(ctx, R(-MARG, c - 230, W + MARG, c + 2), "#7A5530", 8, off=(0, -6), alpha=0.25, grao=0.4)
    P(ctx, R(-MARG, c - 244, W + MARG, c - 226), "#4A3626", 9, off=(0, 4), alpha=0.25)
    # mapa-mundi de guerra pregado: Pacifico, rota pontilhada e alfinetes (sem texto)
    x0, y0, x1, y1 = 300, 290, 770, 700
    P(ctx, R(x0 - 10, y0 - 10, x1 + 10, y1 + 10), "#E3CE9A", 50, off=(9, 12), alpha=0.38, grao=0.7)
    plano(ctx, R(x0, y0, x1, y1), "#DFC88F", 0.8)
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    _veu(ctx, x0, y0, x1, y1, "#B7B88F", 0.25); _ondas(ctx, x0, y0, x1, y1, 9, 32, 0.28)
    r = random.Random(9)
    for (cx, cy, rx, ry, sd) in ((380, 400, 70, 100, 1), (700, 560, 90, 70, 2), (610, 360, 60, 40, 3), (520, 620, 50, 36, 4)):
        MA._ilha(ctx, cx, cy, rx, ry, sd * 9)
    pts = [(380, 520), (470, 450), (560, 500), (640, 430), (700, 470)]
    ctx.save(); ctx.set_dash([1, 15]); path_suave(ctx, pts, False); ctx.set_source_rgba(*hexc("#B5452B"), 0.95); ctx.set_line_width(7); ctx.stroke(); ctx.restore()
    MA._x(ctx, 700, 470, 0.6)
    ctx.restore()
    ctx.rectangle(x0 + 9, y0 + 9, x1 - x0 - 18, y1 - y0 - 18); ctx.set_source_rgba(*TINTA, 0.7); ctx.set_line_width(2.4); ctx.stroke()
    import estilos.quadro_investigacao as Q
    for (px, py, cor) in ((x0 + 8, y0 + 8, "#B5452B"), (x1 - 8, y0 + 8, "#2F6FB0"), (x0 + 8, y1 - 8, "#E0B020"), (x1 - 8, y1 - 8, "#2E8B57")):
        Q._pino(ctx, px, py, cor, 10)
    # arquivos de mapas (gavetas largas de madeira)
    for i, xx in enumerate((10, 770)):
        P(ctx, R(xx, c - 520, xx + 270, c), "#7A5530", 12 + i, off=(6, 8), alpha=0.3, grao=0.4)
        for g_ in range(4):
            P(ctx, R(xx + 12, c - 502 + g_ * 124, xx + 258, c - 400 + g_ * 124), "#8F6636", 20 + g_ + i * 5, off=(2, 3), alpha=0.2, grao=0.4)
            P(ctx, R(xx + 100, c - 462 + g_ * 124, xx + 170, c - 446 + g_ * 124), "#C9A468", 40 + g_, off=(1, 2), alpha=0.2, borda=False)
    _rolos(ctx, 790, c - 600, 2, 61, 220)
    _chao(ctx, c, "#C0A270")
    g = cairo.RadialGradient(W * 0.5, 120, 40, W * 0.5, 600, 1000); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.26); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source(g); ctx.fill()


PAGINAS = {"sala": _pagina_sala, "quadro": _pagina_quadro, "livraria": _pagina_livraria, "escritorio": _pagina_escritorio}


def _fundo(nome):
    if nome not in _cache:
        s, c = _novo(); PAGINAS[nome](c); s.flush(); _cache[nome] = s
    return _cache[nome]


def _dinamico_quadro(ctx, t, cena):
    """A rota Praga -> Italia -> Yale se desenha no mapa-mural (em ciclo) e o galeao navega por ela."""
    MA = _MA()
    pts = [(818, 508), (800, 640), (792, 810), (650, 960), (480, 900), (340, 800), (210, 760)]       # Praga (norte da Europa) -> Italia -> oceano -> Yale (costa da America)
    t0 = cena.get("_t0", 0.0); u = clamp(((t - t0) % 9.0) / 5.5)
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; alvo = u * sum(seg)
    des = [pts[0]]; acc = 0; cab = pts[0]
    for i, s in enumerate(seg):
        if acc + s <= alvo:
            des.append(pts[i + 1]); acc += s; cab = pts[i + 1]
        else:
            f = (alvo - acc) / s; cab = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f); des.append(cab); break
    if len(des) > 1:
        ctx.save(); ctx.set_dash([1, 16]); path_suave(ctx, des, False); ctx.set_source_rgba(*hexc("#B5452B"), 0.95); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()
    import estilos.quadro_investigacao as Q
    for (px, py) in (pts[0], pts[2], pts[-1]):
        Q._pino(ctx, px, py, "#B5452B", 12)
    MA._x(ctx, pts[-1][0], pts[-1][1] - 40, (u - 0.9) / 0.1 if u > 0.9 else 0)
    if 0.02 < u < 0.99 and 740 > cab[0] > 300 and cab[1] > 880:
        MA._barco(ctx, cab[0], cab[1], 0, t)


def fundo(ctx, t, cena):
    nome = tipo(cena.get("lugar"))
    _blit(ctx, _fundo(nome))
    if nome == "quadro":
        ctx.save(); ctx.rectangle(IL.BQ[0], IL.BQ[1], IL.BQ[2] - IL.BQ[0], IL.BQ[3] - IL.BQ[1]); ctx.clip(); _dinamico_quadro(ctx, t, cena); ctx.restore()


# =========================================================================== camadas por cima / titulos
def pos_texto(el, t):
    """Centro (x, y; fracao do mundo) do texto em t, seguindo as acoes `move` (o texto que acompanha a camera leva a tarja junto)."""
    x, y = el["x"], el["y"]
    for a in sorted((a for a in el.get("acoes", []) if a.get("faz") == "move" and not isinstance(a.get("para"), str)), key=lambda a: a.get("em", 0)):
        t0 = a.get("em", 0.0); d = max(1e-3, a.get("dur") or 0.5)
        if t < t0:
            break
        u = ease_in_out(clamp((t - t0) / d))
        x, y = x + (a["para"][0] - x) * u, y + (a["para"][1] - y) * u
    return x, y


def tarjas(ctx, t, cena):
    """Faixa escura de couro com filete de pergaminho atras de cada texto de tela (o amarelo precisa de fundo escuro sobre o pergaminho claro)."""
    for el in (cena or {}).get("elementos", []):
        if el.get("tipo") != "texto":
            continue
        ents = [a.get("em", 0.0) for a in el.get("acoes", []) if a.get("faz") == "entra"]
        em = min(ents) if ents else 0.0
        sai = [a.get("em") for a in el.get("acoes", []) if a.get("faz") == "sai"]
        if t < em or (sai and t > min(sai)):
            continue
        s = el.get("texto", "")
        if isinstance(s, dict):
            s = s.get(os.environ.get("PIPO_LANG", "en"), "") or next(iter(s.values()), "")
        tam = float(el.get("tam", 66)); lin = str(s).split("\n")
        mx = el.get("max_w", 860)
        w = max(min(medir(ctx, ln, tam), mx) for ln in lin)
        sub = el.get("sub")
        if sub and len(lin) == 1:
            w += 18 + medir(ctx, sub, tam * 0.5)
        h = len(lin) * tam * 1.15 + tam * 0.3
        k = ease_out_back(clamp((t - em) / 0.2), 1.6)
        px_, py_ = pos_texto(el, t); cx, cy = px_ * W, py_ * H
        pw, ph = (w + tam * 1.1) / 2 * k, h / 2 * k
        rr = min(ph, tam * 0.45)
        def caminho(a, b):
            ctx.new_path(); ctx.arc(cx + pw - rr, cy - ph + rr, rr, -math.pi / 2, 0); ctx.arc(cx + pw - rr, cy + ph - rr, rr, 0, math.pi / 2)
            ctx.arc(cx - pw + rr, cy + ph - rr, rr, math.pi / 2, math.pi); ctx.arc(cx - pw + rr, cy - ph + rr, rr, math.pi, 1.5 * math.pi); ctx.close_path()
        ctx.save(); ctx.translate(7, 10); caminho(0, 0); ctx.set_source_rgba(0.08, 0.04, 0.02, 0.35); ctx.fill(); ctx.restore()
        caminho(0, 0); ctx.set_source_rgba(*hexc("#2A1A0D"), 0.93); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("#C9A468"), 0.95); ctx.set_line_width(4); ctx.stroke()
        ctx.save(); ctx.translate(0, 0)
        pw2, ph2, rr2 = pw - 9, ph - 9, max(2, rr - 9)
        ctx.new_path(); ctx.arc(cx + pw2 - rr2, cy - ph2 + rr2, rr2, -math.pi / 2, 0); ctx.arc(cx + pw2 - rr2, cy + ph2 - rr2, rr2, 0, math.pi / 2)
        ctx.arc(cx - pw2 + rr2, cy + ph2 - rr2, rr2, math.pi / 2, math.pi); ctx.arc(cx - pw2 + rr2, cy - ph2 + rr2, rr2, math.pi, 1.5 * math.pi); ctx.close_path()
        ctx.set_source_rgba(*hexc("#C9A468"), 0.45); ctx.set_line_width(1.6); ctx.stroke(); ctx.restore()


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.42, (0.17, 0.09, 0.03))
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.9, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.28, (0.17, 0.09, 0.03)); ctx.restore()
        tarjas(ctx, t, cena)


def _recolor(fn, mapa):
    """Mesmo desenho de investigacao_lugares com as cores trocadas (peca de madeira no lugar de metal)."""
    def g(ctx, st, t, pal, seed):
        orig = IL.P
        IL.P = lambda c, pts, cor, *a, **k: orig(c, pts, mapa.get(cor, cor), *a, **k)
        try:
            return fn(ctx, st, t, pal, seed)
        finally:
            IL.P = orig
    return g


def abajur_chao(ctx, st, t, pal, seed):
    """Abajur de chao de latao com tripe (luz quente de vela, sem 'buraco' escuro no chao). Altura nativa 560. Origem na base."""
    fl = 0.93 + 0.07 * math.sin(t * 7 + seed)
    g = cairo.RadialGradient(0, -440, 30, 0, -440, 360); g.add_color_stop_rgba(0, 1, 0.85, 0.45, 0.55 * fl); g.add_color_stop_rgba(1, 1, 0.85, 0.45, 0)
    ctx.rectangle(-380, -820, 760, 760); ctx.set_source(g); ctx.fill()
    K.elipse_sombra(ctx, 0, 4, 78, 13, 0.4)
    for sx in (-1, 1):                                                         # pernas do tripe
        traco(ctx, [(sx * 6, -150), (sx * 56, -6)], "#3B2A1A", 12, 1.0); traco(ctx, [(sx * 6, -150), (sx * 56, -6)], "#B58A3A", 7, 1.0)
    traco(ctx, [(0, -150), (0, -4)], "#3B2A1A", 12, 1.0); traco(ctx, [(0, -150), (0, -4)], "#B58A3A", 7, 1.0)
    traco(ctx, [(0, -380), (0, -140)], "#3B2A1A", 14, 1.0); traco(ctx, [(0, -380), (0, -140)], "#B58A3A", 8, 1.0)
    elip(ctx, 0, -150, 16, 16, "#B58A3A")
    P(ctx, [(-96, -376), (96, -376), (60, -520), (-60, -520)], "#F4D88A", seed + 3, off=(4, 5), alpha=0.25)
    P(ctx, [(-60, -520), (60, -520), (60, -530), (-60, -530)], "#8E6C3A", seed + 4, off=(0, 2), alpha=0.2, borda=False)
    traco(ctx, [(-96, -376), (96, -376)], "#8E6C3A", 5)
    return {"corpo": (-100, -535, 100, 0)}


def duas_paginas(ctx, st, t, pal, seed):
    """Duas paginas de pergaminho lado a lado (como o livro aberto). A mancha d'agua atravessa a dobra: na da esquerda ela termina na borda; na da direita, `u` 0 a 1 = a pagina
    DESLIZA (sobe/desce e se aproxima) ate as duas metades casarem numa mancha so (brilho no fim). Largura 200, altura 124. Origem no CENTRO."""
    u = float(st.get("u", 0.0)); e = u * u * (3 - 2 * u)
    ctx.save()
    if e > 0.93:                                                                           # halo atras das paginas quando a mancha casa
        g = cairo.RadialGradient(0, -20, 30, 0, -20, 170); g.add_color_stop_rgba(0, 1, 0.92, 0.5, 0.75); g.add_color_stop_rgba(1, 1, 0.92, 0.5, 0)
        ctx.arc(0, -20, 170, 0, math.tau); ctx.set_source(g); ctx.fill()
    def pagina(cx, cy, cor, sd, lado, rot=0.0):
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.radians(rot))
        P(ctx, R(-50, -62, 50, 62), cor, sd, off=(3, 4), alpha=0.3, grao=0.55)
        for kk in range(4):                                                                  # linhas de escrita
            IL._letras(ctx, -40, 38, -30 + kk * 16 + (30 if kk > 1 else 0), "#6B5A44", seed=kk + sd, a=0.55)
        ctx.save(); ctx.rectangle(-50, -62, 100, 124); ctx.clip()
        mx = 50 * lado                                                                  # a mancha comeca na dobra (borda interna da pagina)
        path_suave(ctx, [(mx + math.cos(i * math.tau / 24) * 46 * (1 + 0.1 * math.sin(i * 1.9 + 1)), -34 + math.sin(i * math.tau / 24) * 22 * (1 + 0.12 * math.sin(i * 2.3))) for i in range(24)], True)
        ctx.set_source_rgba(*hexc("#B98543"), 0.95); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("#5A2E10"), 1.0); ctx.set_line_width(2.6); ctx.stroke()
        path_suave(ctx, [(mx + math.cos(i * math.tau / 24) * 28, -34 + math.sin(i * math.tau / 24) * 12) for i in range(24)], True); ctx.set_source_rgba(*hexc("#D9AE72"), 0.8); ctx.fill()
        ctx.restore(); ctx.restore()
    pagina(-50, 0, "#F0E3BC", seed + 1, 1)                                                       # esquerda (fica): mancha na borda direita
    pagina(50 + 22 * (1 - e), -78 * (1 - e), "#EBDDB2", seed + 2, -1, 5 * (1 - e))             # direita (desliza): mancha na borda esquerda
    traco(ctx, [(0, -62), (0, 62)], "#8A6B3A", 2.4, 0.55)
    if e > 0.93:
        for ang in (0, math.pi / 2):                                                       # brilho so na mancha (por cima, pequeno): a pagina continua legivel
            ctx.save(); ctx.translate(0, -34); ctx.rotate(ang + 0.4); ctx.move_to(-34, 0); ctx.line_to(0, -3); ctx.line_to(34, 0); ctx.line_to(0, 3); ctx.close_path(); ctx.set_source_rgba(1, 0.98, 0.7, 0.9); ctx.fill(); ctx.restore()
    ctx.restore()
    return {"corpo": (-110, -142, 130, 66)}


OBJETOS = dict(IL.OBJETOS)
OBJETOS["abajur_chao"] = abajur_chao
OBJETOS["duas_paginas"] = duas_paginas
OBJETOS["escrivaninha_40"] = _recolor(IL.OBJETOS["escrivaninha_40"], {"#8A9A8C": "#C49A5F", "#6E7F72": "#8A5C35", "#5C6B6E": "#6B4527", "#6F8084": "#7A4F2B", "#2B3340": "#3B2A1D"})
BASE_SOMBRA = dict(IL.BASE_SOMBRA)
