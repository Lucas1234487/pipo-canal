"""Lugares e objetos novos do estilo isometrico_lofi (M 2026-12-06, "seu carrinho e' um museu"): museu, rua de lojas, vitrine, sala de Natal, mais a mesa de
madeira onde o diorama "esta apoiado" (enche o terco de baixo) e os objetos desenhados em projecao isometrica 2:1 com 3 tons (topo claro, esquerda media, direita escura).
Escolha do lugar: a PRIMEIRA palavra de cena["lugar"] antes dos ":" ("museu: salao com ...") ou "quarto" (padrao). Objetos: origem no CENTRO da pegada no chao
(BASE_SOMBRA y=0); cada objeto desenha a propria sombra isometrica no chao. Objetos de parede usam `lado` ("d" = parede gy=0, "e" = parede gx=0) e ficam achatados no plano."""
import math
from contextlib import contextmanager
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc, mix, escurece, clareia
import estilos.isometrico_lofi as I
from estilos.isometrico_lofi import iso, poli, caixa, sombra_chao, tons, BX, BY, HW, HH, PAREDE

LUGARES = ("quarto", "museu", "rua", "vitrine", "sala", "quintal", "duas_casas", "praca", "cozinha", "escada")


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else "quarto"


def _rgb(c):
    return hexc(c) if isinstance(c, str) else c


def _quad(ctx, cx, cy, x1, y1):
    x0, y0 = ctx.get_current_point()
    ctx.curve_to(x0 + 2 / 3 * (cx - x0), y0 + 2 / 3 * (cy - y0), x1 + 2 / 3 * (cx - x1), y1 + 2 / 3 * (cy - y1), x1, y1)


def _fonte(ctx, tam, peso=1):
    ctx.select_font_face("Fredoka", 0, peso); ctx.set_font_size(tam)


def _texto(ctx, s, x, y, tam, cor, a=1.0, centro=True, peso=1):
    ctx.save(); _fonte(ctx, tam, peso)
    e = ctx.text_extents(s)
    ctx.move_to(x - (e.width / 2 + e.x_bearing if centro else 0), y)
    ctx.set_source_rgba(*_rgb(cor), a); ctx.show_text(s); ctx.restore()


def _el(ctx, x, y, rx, ry, cor, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore()
    ctx.set_source_rgba(*_rgb(cor), a); ctx.fill()


def _ret(ctx, x, y, w, h, cor, a=1.0, r=0):
    if r:
        ctx.new_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    else:
        ctx.rectangle(x, y, w, h)
    ctx.set_source_rgba(*_rgb(cor), a); ctx.fill()


@contextmanager
def plano(ctx, lado, u0, u1, z=0):
    """Plano da parede: origem no canto ESQUERDO-de-baixo (na tela) do retangulo u0..u1 a altura z; x para a direita (px), y para BAIXO (alturas sao negativas).
    lado "d": parede gy=0 (u = gx); lado "e": parede gx=0 (u = gy; o canto esquerdo da tela e' u1). Devolve a largura em px."""
    if lado == "d":
        x, y = iso(u0, 0, z); sl = 0.5
    else:
        x, y = iso(0, u1, z); sl = -0.5
    ctx.save(); ctx.translate(x, y); ctx.transform(cairo.Matrix(1, sl, 0, 1, 0, 0))
    yield (u1 - u0) * HW
    ctx.restore()


# ---------------------------------------------------------------- objetos isometricos locais (origem no centro da pegada)
def _p(a, b, z):
    return ((a - b), (a + b) * 0.5 - z)


def bloco(ctx, a0, b0, w, d, z0, h, base, alpha=1.0, linha=None):
    top, esq, dir_ = tons(base)
    a1, b1 = a0 + w, b0 + d
    for pts, c in (([_p(a0, b1, z0), _p(a1, b1, z0), _p(a1, b1, z0 + h), _p(a0, b1, z0 + h)], esq),
                   ([_p(a1, b0, z0), _p(a1, b1, z0), _p(a1, b1, z0 + h), _p(a1, b0, z0 + h)], dir_),
                   ([_p(a0, b0, z0 + h), _p(a1, b0, z0 + h), _p(a1, b1, z0 + h), _p(a0, b1, z0 + h)], top)):
        ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path(); ctx.set_source_rgba(*c, alpha); ctx.fill()
    if linha:
        ctx.set_source_rgba(*_rgb(linha), 0.9); ctx.set_line_width(2)
        for a, b in (((a0, b1), (a1, b1)), ((a1, b0), (a1, b1)), ((a0, b1), (a0, b1))):
            ctx.move_to(*_p(a[0], a[1], z0 + h)); ctx.line_to(*_p(b[0], b[1], z0 + h)); ctx.stroke()


def sombra_obj(ctx, w, d, a=0.32, dx=16, dy=9):
    ctx.save(); ctx.translate(dx, dy)
    pts = [_p(-w / 2, -d / 2, 0), _p(w / 2, -d / 2, 0), _p(w / 2, d / 2, 0), _p(-w / 2, d / 2, 0)]
    poli(ctx, pts, "#0A0820", a); ctx.restore()


def _halo(ctx, x, y, r, a, cor=(1, 0.82, 0.45)):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *cor, a); g.add_color_stop_rgba(0.5, *cor, a * 0.35); g.add_color_stop_rgba(1, *cor, 0)
    ctx.set_source(g); ctx.rectangle(x - r, y - r, 2 * r, 2 * r); ctx.fill()


# ---- itens (desenhados a partir do apoio (0,0) em tela, 2D de frente com 3 tons)
def _tenis(ctx, cor="#F1E3C8", cor2="#E8845A", esc=1.0):
    ctx.save(); ctx.scale(esc, esc)
    ctx.move_to(-70, 0); ctx.line_to(-70, -52); ctx.curve_to(-62, -64, -40, -60, -30, -70); ctx.curve_to(-20, -84, 4, -78, 14, -52)
    ctx.curve_to(30, -34, 70, -30, 74, -8); ctx.curve_to(76, 0, 74, 4, 70, 4); ctx.line_to(-70, 4); ctx.close_path()
    ctx.set_source_rgb(*clareia(_rgb(cor), 0.05)); ctx.fill_preserve(); ctx.set_source_rgb(*escurece(_rgb(cor), 0.5)); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-70, 4); ctx.line_to(-70, -10); ctx.line_to(74, -10); ctx.curve_to(76, -4, 74, 4, 70, 4); ctx.close_path()   # sola
    ctx.set_source_rgb(*_rgb("#FFF4DC")); ctx.fill_preserve(); ctx.set_source_rgb(*escurece(_rgb(cor), 0.5)); ctx.stroke()
    ctx.move_to(-66, -24); ctx.curve_to(-30, -30, -10, -22, 10, -40); ctx.curve_to(20, -30, 40, -24, 60, -22); ctx.line_to(60, -12); ctx.line_to(-66, -12); ctx.close_path()
    ctx.set_source_rgb(*_rgb(cor2)); ctx.fill()                                                  # faixa colorida
    for k in range(3):                                                                           # cadarco
        ctx.move_to(-18 + k * 14, -66 + k * 6); ctx.line_to(-8 + k * 14, -58 + k * 6); ctx.set_source_rgb(*_rgb("#2A2447")); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def _airfryer(ctx, esc=1.0):
    ctx.save(); ctx.scale(esc, esc)
    ctx.move_to(-46, 0); ctx.line_to(-50, -84); ctx.curve_to(-50, -126, 50, -126, 50, -84); ctx.line_to(46, 0); ctx.close_path()
    g = cairo.LinearGradient(-50, 0, 50, 0); g.add_color_stop_rgb(0, *clareia(_rgb("#3F4A63"), 0.12)); g.add_color_stop_rgb(0.55, *_rgb("#3F4A63")); g.add_color_stop_rgb(1, *escurece(_rgb("#3F4A63"), 0.3))
    ctx.set_source(g); ctx.fill()
    _ret(ctx, -34, -78, 68, 12, "#1E2438", r=4); _ret(ctx, -26, -52, 52, 30, "#16233A", r=6)
    for k in range(3):
        _el(ctx, -14 + k * 14, -37, 4, 4, "#FFD58A" if k == 1 else "#7CFFB0")
    ctx.move_to(50, -70); ctx.curve_to(78, -70, 78, -40, 48, -40); ctx.set_source_rgb(*_rgb("#1E2438")); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def _luminaria_item(ctx, esc=1.0):
    ctx.save(); ctx.scale(esc, esc)
    poli(ctx, [(-30, 0), (30, 0), (20, -10), (-20, -10)], "#2C2347")
    ctx.move_to(0, -10); ctx.line_to(0, -96); ctx.set_source_rgb(*_rgb("#C9A06A")); ctx.set_line_width(8); ctx.stroke()
    poli(ctx, [(-18, -150), (18, -150), (50, -96), (-50, -96)], "#E9A24F")
    poli(ctx, [(-18, -150), (0, -150), (0, -96), (-50, -96)], "#F4C47A")
    ctx.restore()


def _teia(ctx, x, y, r=34):
    ctx.save(); ctx.translate(x, y); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(1.6)
    for k in range(5):
        a = math.radians(95 + k * 20); ctx.move_to(0, 0); ctx.line_to(r * math.cos(a), r * math.sin(a))
    for rr in (0.35, 0.65, 1.0):
        for k in range(4):
            a0, a1 = math.radians(95 + k * 20), math.radians(115 + k * 20)
            ctx.move_to(rr * r * math.cos(a0), rr * r * math.sin(a0)); ctx.line_to(rr * r * 0.93 * math.cos((a0 + a1) / 2) * 1.0, rr * r * 0.93 * math.sin((a0 + a1) / 2)); ctx.line_to(rr * r * math.cos(a1), rr * r * math.sin(a1))
    ctx.stroke(); ctx.restore()


def _caixa_item(ctx, a, b, w, d, z0, h, base, fita="#FFD58A"):
    bloco(ctx, a, b, w, d, z0, h, base)
    # fita no meio do topo
    top = [_p(a + w / 2 - 5, b, z0 + h), _p(a + w / 2 + 5, b, z0 + h), _p(a + w / 2 + 5, b + d, z0 + h), _p(a + w / 2 - 5, b + d, z0 + h)]
    poli(ctx, top, fita)


# ---------------------------------------------------------------- objetos
def desenha_carrinho_super(ctx, st, t, pal, seed):
    """Carrinho de supermercado transbordando (itens em 3 tons) com a placa do contador `n` na alca. 360 px de largura, origem no centro da pegada."""
    n = st.get("n", 47); cheio = st.get("itens", 1.0)
    w, d = 150, 100
    sombra_obj(ctx, w + 30, d + 20, 0.35)
    # rodas e chassi
    for (a, b) in ((-w / 2 + 14, -d / 2 + 10), (w / 2 - 14, -d / 2 + 10), (-w / 2 + 14, d / 2 - 10), (w / 2 - 14, d / 2 - 10)):
        x, y = _p(a, b, 14); _el(ctx, x, y, 14, 14, "#1E2438"); _el(ctx, x, y, 6, 6, "#7A8099")
    bloco(ctx, -w / 2 + 4, -d / 2 + 4, w - 8, d - 8, 22, 10, "#8A93AD")
    # itens de tras (altos), cesto, itens da frente
    itens = [(-w / 2 + 14, -d / 2 + 12, 50, 40, 10, 150, "#E8A07A"), (-w / 2 + 8, 8, 46, 38, 10, 110, "#8C6BB1"), (8, -d / 2 + 14, 46, 40, 10, 170, "#6FA8A0"),
             (-w / 2 + 64, -d / 2 + 4, 40, 36, 10, 118, "#C9695B"), (w / 2 - 56, 6, 46, 34, 10, 96, "#FFD58A"), (-10, 10, 40, 34, 10, 84, "#F1E3C8"),
             (-w / 2 + 10, -d / 2 + 2, 36, 34, 150, 44, "#4FAF7A"), (w / 2 - 70, -d / 2 + 8, 40, 36, 130, 54, "#5A7AD0"), (-28, -8, 36, 32, 110, 60, "#E9B872")]
    nvis = max(0, min(len(itens), int(round(cheio * len(itens)))))
    zb = 104
    por_prof = sorted(range(nvis), key=lambda i: itens[i][0] + itens[i][1] + itens[i][4] * 0.01)
    # cesto: parte de tras (interior escuro)
    top, esq, dir_ = tons("#7A8BB5")
    a0, b0, a1, b1 = -w / 2, -d / 2, w / 2, d / 2
    poli(ctx, [_p(a0, b0, zb), _p(a1, b0, zb), _p(a1, b1, zb), _p(a0, b1, zb)], "#1E2438")                              # fundo escuro do cesto (visto de cima)
    poli(ctx, [_p(a0, b0, zb), _p(a1, b0, zb), _p(a1, b0, zb + 110), _p(a0, b0, zb + 110)], "#5A6A92")                  # parede de tras direita
    poli(ctx, [_p(a0, b0, zb), _p(a0, b1, zb), _p(a0, b1, zb + 110), _p(a0, b0, zb + 110)], "#4F5E84")                  # parede de tras esquerda
    for i in por_prof:
        a, b, ww, dd, zz, hh, cor = itens[i]
        if cor == "#4FAF7A":      # camiseta dobrada com manga: bloco macio
            bloco(ctx, a, b, ww, dd, zb + zz, hh, cor)
        else:
            _caixa_item(ctx, a, b, ww, dd, zb + zz, hh, cor)
    if cheio > 0.3:               # tenis e' item do cesto, saindo pela borda
        ctx.save(); x, y = _p(14, -4, zb + 70); ctx.translate(x, y); ctx.rotate(-0.25); _tenis(ctx, "#F1E3C8", "#E8845A", 0.42); ctx.restore()
    # frente do cesto (faces com malha)
    for pts, c in (([_p(a0, b1, zb), _p(a1, b1, zb), _p(a1, b1, zb + 110), _p(a0, b1, zb + 110)], esq),
                   ([_p(a1, b0, zb), _p(a1, b1, zb), _p(a1, b1, zb + 110), _p(a1, b0, zb + 110)], dir_)):
        ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path(); ctx.set_source_rgba(*c, 0.93); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.38); ctx.set_line_width(2)
    for k in range(1, 7):                         # malha (face esquerda-frente e direita-frente)
        f = k / 7
        ctx.move_to(*_p(a0 + f * w, b1, zb)); ctx.line_to(*_p(a0 + f * w, b1, zb + 110)); ctx.stroke()
        ctx.move_to(*_p(a1, b0 + f * d, zb)); ctx.line_to(*_p(a1, b0 + f * d, zb + 110)); ctx.stroke()
    for k in (1, 2):
        ctx.move_to(*_p(a0, b1, zb + k * 37)); ctx.line_to(*_p(a1, b1, zb + k * 37)); ctx.line_to(*_p(a1, b0, zb + k * 37)); ctx.stroke()
    ctx.set_source_rgb(*_rgb("#C9D2E8")); ctx.set_line_width(5)                                                         # borda de cima
    ctx.move_to(*_p(a0, b0, zb + 110)); ctx.line_to(*_p(a0, b1, zb + 110)); ctx.line_to(*_p(a1, b1, zb + 110)); ctx.line_to(*_p(a1, b0, zb + 110)); ctx.stroke()
    # alca (no fundo-esquerdo) e placa do contador
    ctx.set_source_rgb(*_rgb("#C9D2E8")); ctx.set_line_width(7)
    ctx.move_to(*_p(a0, b0 + 6, zb + 110)); ctx.line_to(*_p(a0 - 16, b0 + 6, zb + 190)); ctx.line_to(*_p(a0 - 16, b1 - 6, zb + 190)); ctx.line_to(*_p(a0, b1 - 6, zb + 110)); ctx.stroke()
    ctx.set_source_rgb(*_rgb("#16233A")); ctx.set_line_width(10); ctx.move_to(*_p(a0 - 16, b0 + 6, zb + 190)); ctx.line_to(*_p(a0 - 16, b1 - 6, zb + 190)); ctx.stroke()
    cx, cy = _p(a0 - 16, 0, zb + 238)
    ctx.save(); ctx.translate(cx - 6, cy - 18)
    poli(ctx, [(-58, -30), (62, -30), (62, 38), (-58, 38)], "#1E2438"); poli(ctx, [(-52, -24), (56, -24), (56, 32), (-52, 32)], "#16233A")
    _texto(ctx, f"{round(n)}", 2, 22, 62, "#FFD58A"); ctx.restore()
    return {"corpo": (-190, -330, 190, 40)}


def _pedestal_base(ctx, w, h, base="#E8D9C0"):
    sombra_obj(ctx, w + 20, w + 20, 0.30)
    bloco(ctx, -w / 2, -w / 2, w, w, 0, h, base)
    bloco(ctx, -w / 2 - 6, -w / 2 - 6, w + 12, w + 12, h, 12, "#F4E9D4")


def desenha_pedestal_museu(ctx, st, t, pal, seed):
    """Pedestal de museu com um item do carrinho em cima, plaquinha na frente (`item`: airfryer | tenis | luminaria; `placa`, `placa2`; `teia`)."""
    w, h = 84, 128
    _pedestal_base(ctx, w, h)
    topo = _p(0, 0, h + 12)
    ctx.save(); ctx.translate(*topo)
    it = st.get("item", "airfryer")
    if it == "airfryer":
        _airfryer(ctx, 0.9)
    elif it == "tenis":
        _tenis(ctx, "#F1E3C8", "#E8845A", 0.85)
    else:
        _luminaria_item(ctx, 0.95)
    if st.get("teia"):
        _teia(ctx, -20, -108, 38); _teia(ctx, 34, -70, 22)
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(1.5); ctx.move_to(30, -12); ctx.line_to(36, -48); ctx.stroke()
    ctx.restore()
    # plaquinha na face esquerda-frente (plano que sobe para a direita)
    x, y = _p(-w / 2 + 8, w / 2, h - 16)
    ctx.save(); ctx.translate(x, y); ctx.transform(cairo.Matrix(1, 0.5, 0, 1, 0, 0))
    _ret(ctx, 0, -2, w - 16, 46, "#2A2447", r=4); _ret(ctx, 3, 1, w - 22, 40, "#F1E3C8", r=3)
    _texto(ctx, st.get("placa", "ITEM"), (w - 16) / 2, 19, 13 if len(st.get("placa", "")) < 9 else 11, "#2A2447")
    _texto(ctx, st.get("placa2", ""), (w - 16) / 2, 36, 12, "#8C5A3A", peso=1)
    ctx.restore()
    return {"corpo": (-w, -h - 140, w, 40)}


def desenha_tenis_etiqueta(ctx, st, t, pal, seed):
    """Tenis na prateleira da vitrine (plano da parede direita) com etiqueta pendurada: `u` 0..1 vira a etiqueta (numero menor -> numero MAIOR em vermelho com seta)."""
    u = st.get("u", 0.0)
    ctx.save(); ctx.transform(cairo.Matrix(1, 0.5, 0, 1, 0, 0))
    _el(ctx, 0, 6, 92, 11, "#0A0820", 0.30)
    _tenis(ctx, "#F1E3C8", "#E8845A", 1.15)
    # fio + etiqueta pendurados no cadarco
    ctx.set_source_rgb(*_rgb("#F1E3C8")); ctx.set_line_width(2); ctx.move_to(-6, -84); ctx.line_to(46, -112); ctx.stroke()
    ctx.save(); ctx.translate(46, -112)
    ang = 0.18 * math.sin(t * 2.0)
    ctx.rotate(ang + 0.1)
    flip = abs(math.cos(math.pi * min(1.0, max(0.0, u))))        # vira de lado a meio caminho
    ctx.scale(max(0.06, flip), 1.0)
    maior = u > 0.5
    poli(ctx, [(-36, 0), (36, 0), (36, 80), (0, 94), (-36, 80)], "#FFF4DC" if not maior else "#FFE0D8")
    _el(ctx, 0, 12, 5, 5, "#2A2447")
    _texto(ctx, "189" if maior else "129", 0, 56, 30, "#C0362C" if maior else "#2A2447")
    if maior:
        poli(ctx, [(-12, 74), (12, 74), (0, 66)], "#C0362C")
    ctx.restore(); ctx.restore()
    return {"corpo": (-100, -190, 110, 20)}


def desenha_letreiro_loja(ctx, st, t, pal, seed):
    """Letreiro de loja num plano de parede (`lado` d/e): `nome` (ate 2 linhas separadas por |), `cor` do painel, `acesa` 0..1 (apagado: escuro; aceso: halo e letra clara). Centro do painel em (0,0)."""
    w, h = st.get("w", 270), st.get("h", 96)
    ac = max(0.0, min(1.0, st.get("acesa", 1.0)))
    pisca = 1.0 if ac < 0.99 else 0.88 + 0.12 * math.sin(t * 9.0 + seed)
    sl = 0.5 if st.get("lado", "d") == "d" else -0.5
    cor = _rgb(st.get("cor", "#2F6F8F"))
    ctx.save(); ctx.transform(cairo.Matrix(1, sl, 0, 1, 0, 0))
    if ac > 0.02:
        _halo(ctx, 0, 0, w * 0.9, 0.55 * ac * pisca, (1, 0.9, 0.55))
    ctx.translate(-w / 2, -h / 2)
    _ret(ctx, -6, -6, w + 12, h + 12, "#1A1535", r=14)
    base = mix(escurece(cor, 0.55), cor, ac)
    _ret(ctx, 0, 0, w, h, base, r=10)
    _ret(ctx, 6, 6, w - 12, 10, (1, 1, 1), 0.10 + 0.18 * ac, r=4)
    linhas = st.get("nome", "LOJA").split("|")
    tam = st.get("tam", 38 if len(linhas) == 1 else 33)
    for k, ln in enumerate(linhas):
        y = h / 2 + tam * 0.36 + (k - (len(linhas) - 1) / 2) * tam * 1.05
        _texto(ctx, ln, w / 2, y, tam, mix((0.55, 0.55, 0.65), (1.0, 0.97, 0.86), ac), 1.0)
    ctx.restore()
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


def desenha_outdoor_1212(ctx, st, t, pal, seed):
    """Outdoor "12.12" que pisca, em dois postes, apoiado no chao. Origem no centro da pegada."""
    sombra_obj(ctx, 150, 40, 0.30)
    for a in (-52, 52):
        x, y = _p(a, 0, 0)
        ctx.set_source_rgb(*_rgb("#3A2F55")); ctx.set_line_width(14); ctx.move_to(x, y); ctx.line_to(x, y - 240); ctx.stroke()
    pisca = 0.5 + 0.5 * math.sin(t * 7.0)
    ctx.save(); ctx.translate(0, -340)
    _halo(ctx, 0, 0, 320, 0.30 + 0.25 * pisca, (1, 0.8, 0.4))
    _ret(ctx, -190, -92, 380, 184, "#1A1535", r=16); _ret(ctx, -178, -80, 356, 160, "#E8453C", r=10)
    _ret(ctx, -178, -80, 356, 36, (1, 1, 1), 0.14, r=10)
    _texto(ctx, "12.12", 0, 36, 128, mix((1, 0.9, 0.55), (1, 1, 1), pisca), 1.0)
    for k in range(13):         # lampadas em volta
        x = -176 + k * 29.3
        on = ((k + int(t * 6)) % 2 == 0)
        for y in (-92, 92):
            _el(ctx, x, y, 6, 6, "#FFE9A8" if on else "#8A6A3A")
    ctx.restore()
    return {"corpo": (-190, -440, 190, 30)}


def desenha_poste_calendario(ctx, st, t, pal, seed):
    """Poste de rua com lampada acesa e a folhinha de calendario (SAB 12) presa com fita. Origem no centro do pe do poste."""
    sombra_obj(ctx, 50, 50, 0.30)
    ctx.set_source_rgb(*_rgb("#2F2850")); ctx.set_line_width(14); ctx.move_to(0, 0); ctx.line_to(0, -430); ctx.stroke()
    ctx.move_to(0, -430); ctx.curve_to(0, -470, 44, -478, 66, -470); ctx.set_line_width(10); ctx.stroke()
    _halo(ctx, 70, -452, 240, 0.36 + 0.04 * math.sin(t * 3 + seed))
    poli(ctx, [(50, -472), (92, -472), (84, -452), (58, -452)], "#FFE3A0")
    ctx.save(); ctx.translate(0, -230); ctx.rotate(0.05 + 0.02 * math.sin(t * 1.7))
    _ret(ctx, -52, -64, 104, 132, "#FFF4DC", r=5); _ret(ctx, -52, -64, 104, 30, "#C0362C", r=5)
    _texto(ctx, "SÁB", 0, -41, 26, "#FFFFFF"); _texto(ctx, "12", 0, 40, 76, "#2A2447")
    _ret(ctx, -16, -74, 32, 14, "#FFD58A", 0.85)
    ctx.restore()
    return {"corpo": (-60, -480, 100, 30)}


def desenha_caixa_entrega(ctx, st, t, pal, seed):
    """Caixa de entrega de papelao com fita e etiqueta (`chao`: false tira a sombra, para a caixa nos bracos)."""
    w, d, h = 110, 90, 86
    if st.get("chao", True):
        sombra_obj(ctx, w + 14, d + 14, 0.34)
    bloco(ctx, -w / 2, -d / 2, w, d, 0, h, "#C9985E")
    top = [_p(-6, -d / 2, h), _p(6, -d / 2, h), _p(6, d / 2, h), _p(-6, d / 2, h)]
    poli(ctx, top, "#F1D9A8")
    fr = [_p(-6, d / 2, 0), _p(6, d / 2, 0), _p(6, d / 2, h), _p(-6, d / 2, h)]
    poli(ctx, fr, "#E8C98A")
    # etiqueta na face esquerda-frente
    x, y = _p(-w / 2 + 12, d / 2, h - 18)
    ctx.save(); ctx.translate(x, y); ctx.transform(cairo.Matrix(1, 0.5, 0, 1, 0, 0))
    _ret(ctx, 0, 0, 34, 30, "#FFFFFF", r=2)
    for k in range(3):
        _ret(ctx, 4, 5 + k * 7, 26 - k * 5, 3, "#2A2447")
    ctx.restore()
    # laco
    lx, ly = _p(0, 0, h + 4)
    _el(ctx, lx - 12, ly - 8, 11, 8, "#E8453C"); _el(ctx, lx + 12, ly - 8, 11, 8, "#E8453C"); _el(ctx, lx, ly - 4, 5, 5, "#A8281F")
    return {"corpo": (-w, -h - 24, w, 40)}


def desenha_item_caixa(ctx, st, t, pal, seed):
    """Caixinha de compra que cai no carrinho (`cor`)."""
    cor = st.get("cor", "#E9B872")
    _caixa_item(ctx, -22, -18, 44, 36, 0, 40, cor)
    return {"corpo": (-40, -70, 40, 20)}


def desenha_cordao_veludo(ctx, st, t, pal, seed):
    """Poste de latao com cordao de veludo ate o proximo poste (`vao` px de pegada, vazio = so o poste). Origem no pe do primeiro poste."""
    sombra_obj(ctx, 40, 40, 0.28)
    for k in (0, 1):
        a = k * st.get("vao", 0)
        x, y = _p(a, 0, 0)
        ctx.set_source_rgb(*_rgb("#C9A06A")); ctx.set_line_width(9); ctx.move_to(x, y); ctx.line_to(x, y - 120); ctx.stroke()
        _el(ctx, x, y - 4, 24, 9, "#9A7A44"); _el(ctx, x, y - 128, 11, 11, "#E9C98A")
        if not st.get("vao"):
            break
    if st.get("vao"):
        x0, y0 = _p(0, 0, 112); x1, y1 = _p(st["vao"], 0, 112)
        ctx.set_source_rgb(*_rgb("#B8222E")); ctx.set_line_width(11); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x0, y0); ctx.curve_to(x0 + (x1 - x0) * 0.3, y0 + 46, x0 + (x1 - x0) * 0.7, y1 + 46, x1, y1); ctx.stroke()
    return {"corpo": (-30, -140, 30, 20)}


OBJETOS = {k[8:]: v for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA = {"carrinho_super": (0, 150), "pedestal_museu": (0, 70), "outdoor_1212": (0, 90), "poste_calendario": (0, 20), "caixa_entrega": (0, 70), "item_caixa": (0, 30),
               "cordao_veludo": (0, 20), "tenis_etiqueta": (0, 90), "letreiro_loja": (0, 1)}


# ---------------------------------------------------------------- cenarios
def mesa(ctx, t):
    """Mesa de madeira onde o diorama esta apoiado: enche o terco de baixo (sem faixa vazia) com veios, uma caneca fumegando e um vasinho."""
    y0 = 1500
    g = cairo.LinearGradient(0, y0, 0, H + MARG); g.add_color_stop_rgb(0, *_rgb("#4A3350")); g.add_color_stop_rgb(1, *_rgb("#2A1E3A"))
    ctx.rectangle(-MARG, y0, W + 2 * MARG, H + 2 * MARG - y0); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 0.85, 0.7, 0.07); ctx.set_line_width(3)
    for k in range(9):
        y = y0 + 60 + k * 52
        ctx.move_to(-MARG, y); ctx.curve_to(260, y - 14 + 8 * (k % 3), 700, y + 12 - 6 * (k % 2), W + MARG, y - 4); ctx.stroke()
    ctx.rectangle(-MARG, y0, W + 2 * MARG, 8); ctx.set_source_rgba(1, 0.8, 0.6, 0.10); ctx.fill()
    # sombra do diorama na mesa
    ctx.save(); ctx.translate(0, 0); ctx.scale(1, 1)
    L, R, F = iso(0, 1), iso(1, 0), iso(1, 1)
    poli(ctx, [(L[0] + 30, L[1] + 70), (F[0], F[1] + 70), (F[0], F[1] + 120), (L[0] + 40, L[1] + 130)], "#120C22", 0.35)
    poli(ctx, [(F[0], F[1] + 70), (R[0] - 30, R[1] + 70), (R[0] - 40, R[1] + 130), (F[0], F[1] + 120)], "#120C22", 0.30)
    ctx.restore()
    # caneca (esq) e vasinho (dir)
    cx, cy = 150, 1790
    _el(ctx, cx + 10, cy + 54, 66, 18, "#120C22", 0.35)
    ctx.move_to(cx - 44, cy - 20); ctx.line_to(cx - 44, cy + 36); ctx.curve_to(cx - 44, cy + 62, cx + 44, cy + 62, cx + 44, cy + 36); ctx.line_to(cx + 44, cy - 20); ctx.close_path()
    ctx.set_source_rgb(*_rgb("#F1E3C8")); ctx.fill()
    ctx.move_to(cx + 44, cy - 6); ctx.curve_to(cx + 80, cy - 10, cx + 80, cy + 34, cx + 42, cy + 32); ctx.set_source_rgb(*_rgb("#F1E3C8")); ctx.set_line_width(10); ctx.stroke()
    _el(ctx, cx, cy - 20, 44, 14, "#E2D3B8"); _el(ctx, cx, cy - 20, 36, 10, "#7A4A2E")
    for k in range(3):
        ph = (t * 0.6 + k * 0.33) % 1
        ctx.move_to(cx - 14 + k * 14, cy - 34 - ph * 80); ctx.curve_to(cx - 26 + k * 14, cy - 60 - ph * 80, cx + 2 + k * 14, cy - 80 - ph * 80, cx - 8 + k * 14, cy - 106 - ph * 80)
        ctx.set_source_rgba(1, 1, 1, 0.45 * (1 - ph)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    px, py = 940, 1800
    _el(ctx, px + 8, py + 44, 52, 14, "#120C22", 0.35)
    poli(ctx, [(px - 40, py - 14), (px + 40, py - 14), (px + 30, py + 44), (px - 30, py + 44)], "#C9695B")
    for a in range(-3, 4):
        ctx.save(); ctx.translate(px, py - 14); ctx.rotate(math.radians(a * 20 + 3 * math.sin(t * 1.3 + a)))
        ctx.move_to(0, 0); ctx.curve_to(-16, -40, -8, -76, 0, -104); ctx.curve_to(8, -76, 16, -40, 0, 0); ctx.set_source_rgb(*_rgb("#4FAF7A" if a % 2 else "#3A9A68")); ctx.fill(); ctx.restore()


def _concha(ctx, esq, dir_, lat_e, lat_d, topo_e="#7A6AAA", topo_d="#6A5A9A"):
    """Lateral do diorama + paredes com espessura (sem piso)."""
    L, R, F = iso(0, 1), iso(1, 0), iso(1, 1)
    poli(ctx, [L, F, (F[0], F[1] + 70), (L[0], L[1] + 70)], lat_e)
    poli(ctx, [F, R, (R[0], R[1] + 70), (F[0], F[1] + 70)], lat_d)
    poli(ctx, [iso(0, 0), iso(0, 1), iso(0, 1, PAREDE), iso(0, 0, PAREDE)], esq)
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 0, PAREDE), iso(0, 0, PAREDE)], dir_)
    poli(ctx, [iso(0, 0, PAREDE), iso(0, 1, PAREDE), iso(0, 1, PAREDE + 22), iso(0, 0, PAREDE + 22)], topo_e)
    poli(ctx, [iso(0, 0, PAREDE), iso(1, 0, PAREDE), iso(1, 0, PAREDE + 22), iso(0, 0, PAREDE + 22)], topo_d)


def _piso_xadrez(ctx, c1, c2, n=8, linha=0.22):
    for i in range(n):
        for j in range(n):
            a, b, a2, b2 = i / n, j / n, (i + 1) / n, (j + 1) / n
            poli(ctx, [iso(a, b), iso(a2, b), iso(a2, b2), iso(a, b2)], c1 if (i + j) % 2 == 0 else c2)
    ctx.set_source_rgba(0.1, 0.05, 0.1, linha); ctx.set_line_width(2)
    for k in range(n + 1):
        ctx.move_to(*iso(k / n, 0)); ctx.line_to(*iso(k / n, 1)); ctx.move_to(*iso(0, k / n)); ctx.line_to(*iso(1, k / n))
    ctx.stroke()


def _ceu(ctx, t, cor_a="#1F1B4F", cor_b="#0E0C28"):
    K.gradiente_v(ctx, -MARG, H + MARG, cor_a, cor_b)
    for i in range(24):
        x = (i * 211 + 37) % W; y = (i * 97) % 260 + 30
        ctx.arc(x, y, 2 + i % 2, 0, math.tau); ctx.set_source_rgba(1, 0.95, 0.8, 0.35 + 0.25 * math.sin(t * 1.5 + i)); ctx.fill()


def _moldura(ctx, w, h, quadro):
    _ret(ctx, 0, -h, w, h, "#D9B06A", r=4); _ret(ctx, 7, -h + 7, w - 14, h - 14, "#F1E3C8")
    ctx.save(); ctx.rectangle(12, -h + 12, w - 24, h - 24); ctx.clip(); ctx.translate(12, -h + 12); quadro(ctx, w - 24, h - 24); ctx.restore()


def fundo_museu(ctx, t, cena):
    _ceu(ctx, t, "#241C4F", "#0E0C28")
    mesa(ctx, t)
    _concha(ctx, "#7B3B55", "#6A304A", "#4A3A6E", "#33284F", "#9A5A75", "#8A4A65")
    # lambri
    for lado, a, b in (("d", 0, 1), ("e", 0, 1)):
        with plano(ctx, lado, a, b, 0) as wd:
            _ret(ctx, 0, -190, wd, 190, "#4A2A3A"); _ret(ctx, 0, -202, wd, 14, "#C9A06A")
            for k in range(1, 8):
                _ret(ctx, k * wd / 8 - 2, -190, 4, 190, "#2A1624", 0.45)
    _piso_xadrez(ctx, "#C9A06A", "#B27F52")
    # tapete vermelho no corredor central
    poli(ctx, [iso(0.14, 0.52), iso(0.86, 0.52), iso(0.86, 0.9), iso(0.14, 0.9)], "#8E2A3A", 0.55)
    # quadros na parede direita (gy=0): 3 molduras com pinturas
    def p1(c, w, h):
        _ret(c, 0, 0, w, h, "#F4C47A"); _ret(c, 0, h * 0.62, w, h * 0.38, "#6FA8A0"); _el(c, w * 0.7, h * 0.3, 18, 18, "#FFE3A0")
        poli(c, [(w * 0.30, h * 0.9), (w * 0.62, h * 0.52), (w * 0.82, h * 0.9)], "#8C6BB1")
        _el(c, w * 0.30, h * 0.62, 20, 8, "#C9695B")
    def p2(c, w, h):
        _ret(c, 0, 0, w, h, "#2A2F6B")
        for k in range(5):
            _el(c, w * (0.15 + 0.17 * k), h * (0.3 + 0.12 * (k % 2)), 14, 14, ("#FFD58A", "#E8845A", "#F1E3C8")[k % 3])
        _ret(c, w * 0.2, h * 0.64, w * 0.6, h * 0.12, "#C9695B"); _ret(c, w * 0.12, h * 0.8, w * 0.76, h * 0.1, "#F1E3C8")
    def p3(c, w, h):
        _ret(c, 0, 0, w, h, "#E8D9C0")
        _ret(c, w * 0.18, h * 0.46, w * 0.64, h * 0.30, "#C9695B", r=4)
        c.set_source_rgb(*_rgb("#2A2447")); c.set_line_width(5); c.move_to(w * 0.28, h * 0.46); c.curve_to(w * 0.32, h * 0.12, w * 0.68, h * 0.12, w * 0.72, h * 0.46); c.stroke()
        _el(c, w * 0.3, h * 0.82, 9, 9, "#2A2447"); _el(c, w * 0.7, h * 0.82, 9, 9, "#2A2447")
    for (u0, u1, f) in ((0.10, 0.30, p1), (0.40, 0.60, p2), (0.70, 0.90, p3)):
        with plano(ctx, "d", u0, u1, 330) as wd:
            _moldura(ctx, wd, 230, f)
    # luz dos spots sobre os quadros
    for u0, u1 in ((0.10, 0.30), (0.40, 0.60), (0.70, 0.90)):
        a = iso((u0 + u1) / 2, 0, 700)
        poli(ctx, [(a[0] - 8, a[1]), (a[0] + 8, a[1]), iso(u1 + 0.05, 0.0, 330), iso(u0 - 0.05, 0.0, 330)], "#FFE3A0", 0.10)
        _el(ctx, a[0], a[1], 14, 8, "#2A2447")
    # porta de entrada na parede esquerda (gx=0): vao com luz quente + placa SALA 47
    with plano(ctx, "e", 0.14, 0.40, 0) as wd:
        _ret(ctx, -8, -430, wd + 16, 430, "#C9A06A"); _ret(ctx, 0, -420, wd, 420, "#FFD58A")
        g = cairo.LinearGradient(0, -420, 0, 0); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 1); g.add_color_stop_rgba(1, 1, 0.75, 0.4, 1)
        ctx.rectangle(0, -420, wd, 420); ctx.set_source(g); ctx.fill()
        _ret(ctx, wd * 0.5 - 30, -330, 60, 330, "#FFF4DC", 0.5)
    with plano(ctx, "e", 0.52, 0.86, 380) as wd:
        _ret(ctx, 0, -110, wd, 110, "#2A2447", r=8); _ret(ctx, 6, -104, wd - 12, 98, "#E9B872", r=6)
        _texto(ctx, "SALA", wd * 0.28, -62, 30, "#2A2447"); _texto(ctx, "47", wd * 0.72, -44, 84, "#8E2A3A")
    # banco no canto
    sombra_chao(ctx, 0.62, 0.86, 0.30, 0.10)
    caixa(ctx, 0.62, 0.86, 0.30, 0.10, 0, 60, "#4A2A3A")
    caixa(ctx, 0.62, 0.86, 0.30, 0.10, 60, 14, "#8E2A3A")


def fundo_rua(ctx, t, cena):
    _ceu(ctx, t, "#14123A", "#0A0922")
    mesa(ctx, t)
    # lateral do diorama (calcada e asfalto em corte)
    _concha(ctx, "#4A3A6E", "#3E3060", "#4A3A6E", "#33284F", "#5A4A8A", "#4E4078")
    # fachadas esquerda e direita: dois predios de lojas em cada parede
    cores = {"e": ("#7A4A64", "#4A6A8A"), "d": ("#5A6A9A", "#8A5A5A")}
    for lado in ("e", "d"):
        for k, (u0, u1) in enumerate(((0.02, 0.48), (0.52, 0.98))):
            with plano(ctx, lado, u0, u1, 0) as wd:
                cor = cores[lado][k]
                _ret(ctx, 0, -PAREDE, wd, PAREDE, escurece(_rgb(cor), 0.15))
                _ret(ctx, 0, -PAREDE, wd, 20, clareia(_rgb(cor), 0.15))
                # andar de cima: 3 janelas acesas
                for j in range(3):
                    x = wd * (0.12 + j * 0.30); on = (j + k) % 2 == 0
                    _ret(ctx, x, -640, 62, 90, "#2A2447"); _ret(ctx, x + 5, -635, 52, 80, "#FFD58A" if on else "#3A3566")
                    _ret(ctx, x + 28, -635, 4, 80, "#2A2447", 0.6)
                # vitrine da loja (terreo)
                _ret(ctx, wd * 0.07, -330, wd * 0.58, 250, "#1A1535"); _ret(ctx, wd * 0.07 + 8, -322, wd * 0.58 - 16, 234, "#FFC66E", 0.9)
                _ret(ctx, wd * 0.07 + 8, -322, wd * 0.58 - 16, 40, "#FFFFFF", 0.14)
                for j in range(4):    # objetos na vitrine (silhuetas coloridas)
                    _ret(ctx, wd * 0.10 + j * wd * 0.13, -140 - (j % 2) * 40, 38, 52 + (j % 2) * 40, ("#E8845A", "#8C6BB1", "#6FA8A0", "#C9695B")[j % 4], 0.9, r=5)
                # porta
                _ret(ctx, wd * 0.72, -300, wd * 0.20, 300, "#3A2F55"); _ret(ctx, wd * 0.74, -290, wd * 0.16, 290, "#FFD58A", 0.55)
                # toldo listrado
                for j in range(8):
                    poli(ctx, [(wd * 0.04 + j * wd * 0.115, -350), (wd * 0.04 + (j + 1) * wd * 0.115, -350), (wd * 0.04 + (j + 1) * wd * 0.115 + 6, -398), (wd * 0.04 + j * wd * 0.115 + 6, -398)],
                         "#F1E3C8" if j % 2 else ("#C9695B" if lado == "e" else "#5A7AD0"))
                _ret(ctx, 0, -8, wd, 8, "#1A1535", 0.6)
    # calcada em L junto as paredes + rua
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 1), iso(0, 1)], "#3A3858")
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 0.13), iso(0, 0.13)], "#8A87A8"); poli(ctx, [iso(0, 0), iso(0.13, 0), iso(0.13, 1), iso(0, 1)], "#8A87A8")
    ctx.set_source_rgba(0.15, 0.1, 0.25, 0.4); ctx.set_line_width(2)
    for k in range(1, 10):                                   # juntas da calcada
        ctx.move_to(*iso(k / 10, 0)); ctx.line_to(*iso(k / 10, 0.13)); ctx.move_to(*iso(0, k / 10)); ctx.line_to(*iso(0.13, k / 10))
    ctx.stroke()
    poli(ctx, [iso(0.13, 0.13), iso(1, 0.13), iso(1, 0.145), iso(0.13, 0.145)], "#B9B6D0"); poli(ctx, [iso(0.13, 0.13), iso(0.145, 0.13), iso(0.145, 1), iso(0.13, 1)], "#B9B6D0")  # meio-fio
    poli(ctx, [iso(0.145, 0.145), iso(1, 0.145), iso(1, 1), iso(0.145, 1)], "#2E2C48")
    for k in range(5):                                       # faixa tracejada no meio da rua (eixo diagonal)
        a, b = 0.30 + k * 0.14, 0.30 + k * 0.14
        poli(ctx, [iso(a, b - 0.012), iso(a + 0.08, b - 0.012 + 0.0), iso(a + 0.08, b + 0.012), iso(a, b + 0.012)], "#FFE3A0", 0.55)
    # bokeh de luzes de natal: fio de luzes cruzando a rua de uma fachada a outra
    for (p0, p1, alt) in ((iso(0, 0.95, 560), iso(0.95, 0, 560), 90), (iso(0, 0.5, 600), iso(0.5, 0, 600), 60)):
        ctx.set_source_rgba(0.1, 0.08, 0.2, 0.9); ctx.set_line_width(3)
        ctx.move_to(*p0); _quad(ctx, (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 + alt * 2, *p1); ctx.stroke()
        for k in range(1, 15):
            s = k / 15; x = (1 - s) ** 2 * p0[0] + 2 * s * (1 - s) * ((p0[0] + p1[0]) / 2) + s * s * p1[0]
            y = (1 - s) ** 2 * p0[1] + 2 * s * (1 - s) * ((p0[1] + p1[1]) / 2 + alt * 2) + s * s * p1[1]
            on = (k + int(t * 4)) % 3 != 0
            cor = ("#FF6B5E", "#FFD58A", "#7CE0B8", "#8AB4FF")[k % 4]
            _halo(ctx, x, y + 6, 26, 0.35 if on else 0.08, _rgb(cor)); _el(ctx, x, y + 6, 5, 5, cor, 1.0 if on else 0.35)


def fundo_vitrine(ctx, t, cena):
    _ceu(ctx, t, "#1B1740", "#0D0B26")
    mesa(ctx, t)
    _concha(ctx, "#4A3A6E", "#3E3060", "#4A3A6E", "#33284F", "#5A4A8A", "#4E4078")
    # parede esquerda: tijolinho com porta da loja e neon
    with plano(ctx, "e", 0, 1, 0) as wd:
        _ret(ctx, 0, -PAREDE, wd, PAREDE, "#6A3F4F")
        ctx.set_source_rgba(0.1, 0.03, 0.08, 0.35); ctx.set_line_width(2)
        for r in range(0, 12):
            y = -PAREDE + r * 66
            ctx.move_to(0, y); ctx.line_to(wd, y)
            for c in range(0, 12):
                x = c * 70 + (35 if r % 2 else 0); ctx.move_to(x, y); ctx.line_to(x, y + 66)
        ctx.stroke()
        _ret(ctx, wd * 0.58, -330, wd * 0.30, 330, "#2A2447"); _ret(ctx, wd * 0.60, -318, wd * 0.26, 318, "#FFC66E", 0.75)
        _ret(ctx, wd * 0.08, -520, wd * 0.46, 70, "#16101E", r=10)
        _halo(ctx, wd * 0.31, -485, 190, 0.35, (1, 0.45, 0.6))
        _texto(ctx, "TÊNIS & CIA", wd * 0.36, -462, 36, "#FF8FB0")
    # parede direita (gy=0): janela da vitrine, de ponta a ponta
    with plano(ctx, "d", 0.04, 0.96, 0) as wd:
        _ret(ctx, -10, -690, wd + 20, 600, "#C9B79C", r=10)
        _ret(ctx, 0, -680, wd, 580, "#1A1230")
        g = cairo.LinearGradient(0, -680, 0, -100); g.add_color_stop_rgb(0, *_rgb("#3A2A55")); g.add_color_stop_rgb(1, *_rgb("#52386A"))
        ctx.rectangle(0, -680, wd, 580); ctx.set_source(g); ctx.fill()
        for (y, nome) in ((-300, "b"), (-480, "a")):       # prateleiras
            _ret(ctx, 20, y, wd - 40, 14, "#C9A06A"); _ret(ctx, 20, y + 14, wd - 40, 8, "#8A6A40")
        # tenis variados nas prateleiras (siluetas coloridas)
        for k, (cor, cor2) in enumerate((("#8C6BB1", "#F1E3C8"), ("#6FA8A0", "#FFD58A"), ("#E8845A", "#F1E3C8"), ("#5A7AD0", "#FFD58A"), ("#C9695B", "#F1E3C8"))):
            for (y, off) in ((-480, 0), (-300, 1)):
                if (k + off) % 2 == 0 and not (y == -300 and k in (2, 3)):
                    ctx.save(); ctx.translate(90 + k * (wd - 180) / 4, y); _tenis(ctx, cor, cor2, 0.55); ctx.restore()
        # spots de luz
        for u in (0.25, 0.5, 0.75):
            _halo(ctx, wd * u, -300, 150, 0.30)
            poli(ctx, [(wd * u - 8, -680), (wd * u + 8, -680), (wd * u + 90, -300), (wd * u - 90, -300)], "#FFE3A0", 0.10)
        # divisoria da janela e vidro com reflexos
        _ret(ctx, wd / 2 - 5, -680, 10, 580, "#C9B79C")
        ctx.save(); ctx.rectangle(0, -680, wd, 580); ctx.clip()
        for k in range(4):
            x = 60 + k * wd / 3.2
            poli(ctx, [(x, -680), (x + 60, -680), (x - 120, -100), (x - 180, -100)], "#FFFFFF", 0.06)
        ctx.restore()
        _ret(ctx, 0, -100, wd, 100, "#4A3A6E")
    # calcada
    _piso_xadrez(ctx, "#6A6890", "#5A5880", 8, 0.28)
    ctx.set_source_rgba(0.1, 0.1, 0.2, 0.0)
    # luz da vitrine caindo no chao
    poli(ctx, [iso(0.04, 0), iso(0.96, 0), iso(0.96, 0.55), iso(0.04, 0.55)], "#FFE3A0", 0.10)


def fundo_sala(ctx, t, cena):
    _ceu(ctx, t, "#1F1B4F", "#0E0C28")
    mesa(ctx, t)
    _concha(ctx, "#8A4B5A", "#74404F", "#4A3A6E", "#33284F", "#A05A6A", "#8A4A5A")
    # piso de tabuas
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 1), iso(0, 1)], "#A9744F")
    for k in range(1, 8):
        ctx.move_to(*iso(0, k / 8)); ctx.line_to(*iso(1, k / 8)); ctx.set_source_rgba(0.2, 0.1, 0.12, 0.35); ctx.set_line_width(3); ctx.stroke()
    # tapete verde em losango
    poli(ctx, [iso(0.18, 0.40), iso(0.82, 0.40), iso(0.82, 0.92), iso(0.18, 0.92)], "#2F6F5E")
    poli(ctx, [iso(0.22, 0.44), iso(0.78, 0.44), iso(0.78, 0.88), iso(0.22, 0.88)], "#CFE0C8")
    poli(ctx, [iso(0.26, 0.48), iso(0.74, 0.48), iso(0.74, 0.84), iso(0.26, 0.84)], "#C9695B")
    # janela (parede esquerda) com cortina vermelha
    with plano(ctx, "e", 0.20, 0.62, 330) as wd:
        _ret(ctx, -12, -340, wd + 24, 340, "#E2D3B8"); _ret(ctx, 0, -330, wd, 330, "#26306B")
        for k in range(8):
            _ret(ctx, 12 + k * wd / 8, -330 + 60 + (k * 37) % 90, 26, 130 - (k * 37) % 90, "#1A1F55")
            _ret(ctx, 20 + k * wd / 8, -250 + (k * 53) % 60, 8, 10, "#FFD58A")
        _ret(ctx, wd / 2 - 3, -330, 6, 330, "#E2D3B8")
        poli(ctx, [(-14, -346), (50, -346), (30, 0), (-14, 0)], "#B8222E"); poli(ctx, [(wd + 14, -346), (wd - 50, -346), (wd - 30, 0), (wd + 14, 0)], "#B8222E")
    # lareira na parede direita com meias
    with plano(ctx, "d", 0.06, 0.40, 0) as wd:
        _ret(ctx, 0, -300, wd, 300, "#E8D9C0"); _ret(ctx, -14, -330, wd + 28, 30, "#C9A06A")
        _ret(ctx, wd * 0.18, -220, wd * 0.64, 220, "#1A1230")
        fl = 0.5 + 0.5 * math.sin(t * 9)
        _halo(ctx, wd / 2, -80, 200, 0.4 + 0.1 * fl, (1, 0.55, 0.25))
        for k in range(3):
            ctx.move_to(wd * (0.3 + k * 0.2), -10); ctx.curve_to(wd * (0.26 + k * 0.2), -70, wd * (0.36 + k * 0.2), -100 - 20 * fl, wd * (0.3 + k * 0.2), -130 - 18 * fl)
            ctx.curve_to(wd * (0.38 + k * 0.2), -90, wd * (0.42 + k * 0.2), -50, wd * (0.34 + k * 0.2), -10); ctx.set_source_rgb(*_rgb(("#E8453C", "#FFB347", "#FFD58A")[k])); ctx.fill()
        for k in range(3):
            x = wd * (0.2 + k * 0.3)
            poli(ctx, [(x - 14, -330), (x + 14, -330), (x + 14, -280), (x + 34, -262), (x + 22, -246), (x - 14, -262)], ("#C0362C", "#2F6F5E", "#C0362C")[k])
            _ret(ctx, x - 16, -334, 32, 10, "#F1E3C8")
    # poster/guirlanda de luzes no topo da parede direita
    for (u0, u1) in ((0.46, 0.98),):
        with plano(ctx, "d", u0, u1, 700) as wd:
            ctx.set_source_rgb(*_rgb("#2F6F5E")); ctx.set_line_width(10)
            ctx.move_to(0, 0); _quad(ctx, wd / 2, 60, wd, 0); ctx.stroke()
            for k in range(1, 12):
                s = k / 12; x = wd * s; y = 2 * s * (1 - s) * 60
                on = (k + int(t * 4)) % 2 == 0
                cor = ("#FF6B5E", "#FFD58A", "#7CE0B8", "#8AB4FF")[k % 4]
                _halo(ctx, x, y + 8, 22, 0.38 if on else 0.08, _rgb(cor)); _el(ctx, x, y + 8, 5, 5, cor, 1.0 if on else 0.4)
    # sofa na parede esquerda (gy 0.66..0.98) -- longe do tapete
    sombra_chao(ctx, 0.02, 0.66, 0.26, 0.32)
    caixa(ctx, 0.02, 0.66, 0.07, 0.32, 0, 190, "#3F7A6A")                  # encosto
    caixa(ctx, 0.02, 0.66, 0.26, 0.32, 0, 88, "#4F8F7A")                   # assento
    caixa(ctx, 0.02, 0.66, 0.26, 0.05, 88, 62, "#3F7A6A"); caixa(ctx, 0.02, 0.93, 0.26, 0.05, 88, 62, "#3F7A6A")   # bracos
    caixa(ctx, 0.12, 0.72, 0.10, 0.10, 88, 26, "#E9B872"); caixa(ctx, 0.12, 0.84, 0.10, 0.08, 88, 26, "#C9695B")
    # arvore de Natal no canto (3 tons) com enfeites e pisca-pisca
    base = iso(0.74, 0.24)
    _el(ctx, base[0] + 12, base[1] + 6, 120, 34, "#0A0820", 0.32)
    ctx.set_source_rgb(*_rgb("#6A4A3A")); ctx.rectangle(base[0] - 16, base[1] - 70, 32, 70); ctx.fill()
    _halo(ctx, base[0], base[1] - 300, 400, 0.20, (1, 0.8, 0.5))
    for k, (hw, y1, y0, cor) in enumerate(((190, -50, -250, "#2F6F5E"), (150, -190, -380, "#3A8A70"), (105, -320, -500, "#46A07F"))):
        x, y = base
        poli(ctx, [(x - hw, y + y1), (x + hw, y + y1), (x, y + y0)], cor)
        poli(ctx, [(x, y + y1), (x + hw, y + y1), (x, y + y0)], escurece(_rgb(cor), 0.25))
        poli(ctx, [(x - hw, y + y1), (x - hw * 0.45, y + y1), (x - hw * 0.1, y + y0 + 18), (x, y + y0)], clareia(_rgb(cor), 0.15), 0.9)
    x, y = base
    for k in range(18):          # luzinhas e bolas
        px = x + (((k * 61) % 100) - 50) * 1.3 * (1 - ((k * 37) % 100) / 120); py = y - 90 - ((k * 53) % 100) * 3.5
        on = (k + int(t * 3)) % 2 == 0
        cor = ("#FF6B5E", "#FFD58A", "#7CE0B8", "#8AB4FF")[k % 4]
        _halo(ctx, px, py, 22, 0.30 if on else 0.06, _rgb(cor)); _el(ctx, px, py, 7, 7, cor, 1.0 if on else 0.55)
    ctx.save(); ctx.translate(x, y - 506); ctx.rotate(t * 0.4)
    _halo(ctx, 0, 0, 70, 0.5)
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2; a2 = a + math.pi / 5
        ctx.line_to(30 * math.cos(a), 30 * math.sin(a)); ctx.line_to(13 * math.cos(a2), 13 * math.sin(a2))
    ctx.close_path(); ctx.set_source_rgb(*_rgb("#FFD58A")); ctx.fill(); ctx.restore()
    # presentes embaixo da arvore
    for (gx, gy, w, d, h, c) in ((0.66, 0.38, 0.10, 0.09, 55, "#C9695B"), (0.84, 0.30, 0.08, 0.10, 40, "#5A7AD0"), (0.60, 0.20, 0.07, 0.07, 36, "#E9B872")):
        sombra_chao(ctx, gx, gy, w, d, 0.25); caixa(ctx, gx, gy, w, d, 0, h, c)
        poli(ctx, [iso(gx + w / 2 - 0.008, gy, h), iso(gx + w / 2 + 0.008, gy, h), iso(gx + w / 2 + 0.008, gy + d, h), iso(gx + w / 2 - 0.008, gy + d, h)], "#FFE3A0")


FUNDOS = {"museu": fundo_museu, "rua": fundo_rua, "vitrine": fundo_vitrine, "sala": fundo_sala}


def pos_camada(ctx, t, camada, cena, tag):
    if tag == "escada":
        return LC.pos_camada(ctx, t, camada, cena, tag)
    if tag in ("quintal", "duas_casas", "praca", "cozinha"):
        return LN.pos_camada(ctx, t, camada, cena, tag)
    """Luz quente + vinheta por lugar. Nunca por cima da Pipo (so camada fundo e vinheta leve no primeiro plano)."""
    if camada == "fundo":
        if tag == "museu":
            lx, ly = iso(0.5, 0.2, 400); I._halo(ctx, lx, ly, 560, 0.20)
        elif tag == "rua":
            lx, ly = iso(0.1, 0.62, 380); I._halo(ctx, lx, ly, 380, 0.22 + 0.03 * math.sin(t * 2.3))
        elif tag == "vitrine":
            lx, ly = iso(0.5, 0.12, 300); I._halo(ctx, lx, ly, 560, 0.22)
        elif tag == "sala":
            lx, ly = iso(0.74, 0.3, 200); I._halo(ctx, lx, ly, 520, 0.22 + 0.03 * math.sin(t * 5))
        if not (tag == "museu" and cena.get("sem_vinheta")):
            K.vinheta(ctx, 0.5, (0.02, 0.0, 0.08))
    elif camada == "primeiro_plano":
        if tag == "museu" and cena.get("luz_museu") == "1938":      # H 22/12: luz ambar/sepia de verao de 1938 sobre o fundo e quem esta no plano do meio
            ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source_rgba(1.0, 0.62, 0.22, 0.30); ctx.fill(); ctx.restore()
            ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source_rgba(0.45, 0.25, 0.05, 0.10); ctx.fill(); ctx.restore()
        if not (tag == "museu" and cena.get("sem_vinheta")):
            ctx.save(); ctx.rectangle(-MARG, H * 0.9, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.35, (0.02, 0.0, 0.08)); ctx.restore()


# M 2026-12-08 (Natal no calor ou na neve): quintal, duas_casas, praca, cozinha (lofi_natal.py)
import estilos.lofi_natal as LN      # noqa: E402
FUNDOS.update(LN.FUNDOS_NOVOS)
OBJETOS.update(LN.OBJETOS_NOVOS)
BASE_SOMBRA.update(LN.BASE_SOMBRA_NOVOS)


# C 2026-12-11 (cranberry): lugar escada e objetos cr_* (lofi_cranberry.py)
import estilos.lofi_cranberry as LC      # noqa: E402
FUNDOS.update(LC.FUNDOS_NOVOS)
OBJETOS.update(LC.OBJETOS_NOVOS)


# M 2026-12-16 (presente repassado): vela_pote, etiqueta_presente, envelope_cash, poltrona_lofi, mesa_centro, caneca_best (lofi_presente.py)
import estilos.lofi_presente as LP      # noqa: E402
OBJETOS.update(LP.OBJETOS_NOVOS)
BASE_SOMBRA.update(LP.BASE_SOMBRA_NOVOS)
