"""Lugares e objetos do estilo infografico_vintage (C 2026-12-06, Marie Curie): sala de leitura, barracao-laboratorio, deposito de arquivos, tudo como ilustracao de cartaz
de 1950 (papel creme, vermelho/azul desbotados, retícula, moldura dupla, faixa de titulo, numero gigante, carimbo, deslocamento de impressao).
Escolha: a primeira palavra de cena["lugar"] antes dos ":" ("leitura: ..."). Campos da cena: titulo, numero, carimbo, apaga (t absoluto em que a luz do barracao se apaga).
ESCALA DO MUNDO: 326 px = 1 m (adulto 1,65 m = 538 px = humano escala 0,80). Todo objeto abaixo ja e' desenhado no tamanho real, com escala 1,0 no cenas.json.
Objetos: origem no CENTRO da pegada no chao (BASE_SOMBRA y=0); a sombra de contato e' automatica."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc
import estilos.infografico_vintage as V
from estilos.infografico_vintage import _txt, _poly, _reticula, CREME, VERM, AZUL, MOST, VERDE, TINTA

LUGARES = ("leitura", "barracao", "deposito")
PXM = 326.0
GLOW = "#7FE8CF"
MADEIRA, MADEIRA_ESC, CINZA, CINZA_ESC = "#B98B5A", "#8F6540", "#B9BEB4", "#8C938F"


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else "leitura"


def R(ctx, x, y, w, h, cor, a=1.0, ln=3.0, sombra=False):
    if sombra:
        ctx.rectangle(x + 6, y + 6, w, h); ctx.set_source_rgba(*hexc(TINTA), 0.14); ctx.fill()
    ctx.rectangle(x, y, w, h); ctx.set_source_rgba(*hexc(cor), a)
    if ln:
        ctx.fill_preserve(); ctx.set_source_rgba(*hexc(TINTA), 0.85); ctx.set_line_width(ln); ctx.stroke()
    else:
        ctx.fill()


def E(ctx, x, y, rx, ry, cor, a=1.0, ln=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore()
    ctx.set_source_rgba(*hexc(cor), a)
    if ln:
        ctx.fill_preserve(); ctx.set_source_rgba(*hexc(TINTA), 0.85); ctx.set_line_width(ln); ctx.stroke()
    else:
        ctx.fill()


def brilho(ctx, x, y, r, a=0.5, cor=GLOW):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *hexc(cor), a); g.add_color_stop_rgba(1, *hexc(cor), 0.0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, math.tau); ctx.fill()


def trevo(ctx, x, y, r, cor=TINTA, a=1.0):
    """Simbolo de radiacao de cartaz."""
    ctx.save(); ctx.translate(x, y)
    for k in range(3):
        a0 = k * 2 * math.pi / 3 - math.pi / 2 - math.pi / 6
        ctx.move_to(0, 0); ctx.arc(0, 0, r, a0, a0 + math.pi / 3); ctx.close_path(); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()
    ctx.arc(0, 0, r * 0.17, 0, math.tau); ctx.set_source_rgba(*hexc(cor), a); ctx.fill(); ctx.restore()


# ------------------------------------------------------------------ moldura comum
def moldura(ctx, t, cena, chao, cor_piso, parede_cor="#EFE3C2"):
    K.gradiente_v(ctx, -MARG, H + MARG, "#F3E9CC", "#E8D8AE")
    R(ctx, 60, 300, 960, chao - 300, parede_cor, 0.55, 0)                                  # painel de parede
    _reticula(ctx, 90, 330, 300, 30, VERM, 0.20); _reticula(ctx, W - 80, 800, 280, 30, AZUL, 0.18)
    _txt(ctx, str(cena.get("numero", "")), 540, 640, 330, AZUL, alpha=0.17)                 # numero gigante desbotado atras
    # piso (plataforma do cartaz) com listras de impressao
    _poly(ctx, [(-MARG, chao), (W + MARG, chao), (W + MARG, H + MARG), (-MARG, H + MARG)], cor_piso, 0.95)
    _poly(ctx, [(-MARG, chao), (W + MARG, chao), (W + MARG, chao + 16), (-MARG, chao + 16)], CREME, 0.35)
    ctx.rectangle(-MARG, chao, W + 2 * MARG, 6); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.fill()
    for k in range(1, 9):
        y = chao + 16 + (k ** 1.35) * 26
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(*hexc(CREME), 0.2); ctx.set_line_width(3 + k * 0.6); ctx.stroke()


def fita_e_bordas(ctx, cena):
    """Faixa de titulo vermelha com pontas em V, fios duplos de moldura, legenda de cartaz e carimbo no piso (por cima de parede e piso, por baixo dos objetos)."""
    _poly(ctx, [(60, 130), (1020, 130), (1000, 190), (1020, 250), (60, 250), (80, 190)], VERM, 0.93, TINTA, 4)
    _poly(ctx, [(60, 130), (1020, 130), (1020, 140), (60, 140)], CREME, 0.35)
    tt = str(cena.get("titulo", "MARIE CURIE")).upper()
    _txt(ctx, tt, 540, 192, min(92, int(92 * 15 / max(len(tt), 1))), CREME)
    _txt(ctx, str(cena.get("sub", "CURIOSIDADE EM NÚMEROS  -  EDIÇÃO ESPECIAL")), 540, 292, 28, AZUL, alpha=0.85)
    ctx.rectangle(34, 34, W - 68, H - 68); ctx.set_source_rgba(*hexc(AZUL), 0.85); ctx.set_line_width(7); ctx.stroke()
    ctx.rectangle(52, 52, W - 104, H - 104); ctx.set_source_rgba(*hexc(VERM), 0.75); ctx.set_line_width(3); ctx.stroke()


def carimbo_piso(ctx, cena, y):
    ctx.save(); ctx.translate(780, y); ctx.rotate(-0.12)
    sel = str(cena.get("carimbo", "ARQUIVO")).upper()
    if not sel:
        ctx.restore(); return
    ctx.rectangle(-230, -52, 460, 104); ctx.set_source_rgba(*hexc("#E8D5B0"), 0.8); ctx.set_line_width(8); ctx.stroke()
    _txt(ctx, sel, 0, 2, min(62, int(62 * 11 / max(len(sel), 1))), "#E8D5B0", alpha=0.85); ctx.restore()
    n = str(cena.get("numero", ""))
    if n:      # numero enorme impresso no piso (cartaz): enche o terco de baixo
        _txt(ctx, n, 330, y + 170, min(250, int(250 * 4.5 / max(len(n), 1))), CREME, alpha=0.42)


def estante(ctx, x, y0, w, h, prateleiras, seed=0, cor=MADEIRA_ESC, livros=True):
    """Estante em elevacao: de y0 (topo) a y0+h; livros em lombadas de cores de cartaz."""
    R(ctx, x, y0, w, h, cor, 1.0, 4, sombra=True)
    cores = [VERM, AZUL, MOST, VERDE, "#A33B2A", "#243447", CREME]
    ph = h / prateleiras
    for p in range(prateleiras):
        yb = y0 + (p + 1) * ph - 8
        R(ctx, x + 8, y0 + p * ph + 8, w - 16, ph - 8, "#5E4330", 0.55, 0)
        if livros:
            xx = x + 14; k = 0
            while xx < x + w - 30:
                lw = 16 + ((seed + p * 7 + k * 5) % 4) * 6; lh = ph * (0.55 + (((seed + p * 3 + k * 11) % 5) * 0.07))
                if xx + lw > x + w - 14:
                    break
                R(ctx, xx, yb - lh, lw, lh, cores[(seed + p + k * 3) % len(cores)], 0.92, 2.2)
                xx += lw + 2; k += 1
        R(ctx, x + 4, yb, w - 8, 8, MADEIRA, 1.0, 2.5)


# ------------------------------------------------------------------ FUNDOS
def fundo_leitura(ctx, t, cena):
    chao = 1235
    moldura(ctx, t, cena, chao, AZUL)
    estante(ctx, 70, 360, 270, 875, 5, 1)                  # 2,7 m de estante (mais alta que a moça: 538 px)
    estante(ctx, 740, 360, 270, 875, 5, 4)
    # janela alta em arco (noite), no meio
    ctx.save(); ctx.new_path(); ctx.move_to(385, 900); ctx.line_to(385, 560); ctx.arc(540, 560, 155, math.pi, 0); ctx.line_to(695, 900); ctx.close_path()
    ctx.set_source_rgba(*hexc("#1F3550")); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(7); ctx.stroke(); ctx.clip()
    for i in range(14):
        x = 400 + (i * 53) % 280; y = 420 + (i * 71) % 400
        ctx.arc(x, y, 2 + i % 2, 0, math.tau); ctx.set_source_rgba(*hexc(CREME), 0.5 + 0.4 * math.sin(t * 2 + i)); ctx.fill()
    E(ctx, 610, 520, 38, 38, "#F4E9C0"); E(ctx, 624, 510, 32, 32, "#1F3550")                     # lua crescente
    ctx.restore()
    ctx.move_to(540, 405); ctx.line_to(540, 900); ctx.move_to(385, 700); ctx.line_to(695, 700)
    ctx.set_source_rgba(*hexc(TINTA), 0.85); ctx.set_line_width(6); ctx.stroke()
    R(ctx, 372, 900, 336, 20, CREME, 1.0, 3.5)
    # luz do abajur espalhando no piso
    fita_e_bordas(ctx, cena)
    carimbo_piso(ctx, cena, 1560)


def fundo_barracao(ctx, t, cena):
    chao = 1240
    moldura(ctx, t, cena, chao, "#8B5A44", "#D9C49A")
    for x in range(60, 1020, 80):                            # tabuas verticais
        ctx.move_to(x, 300); ctx.line_to(x, chao); ctx.set_source_rgba(*hexc(MADEIRA_ESC), 0.55); ctx.set_line_width(4); ctx.stroke()
    # janela de vidro com luz do dia que se apaga em cena["apaga"]
    ap = cena.get("apaga")
    luz = 1.0 if ap is None else max(0.0, min(1.0, 1 - (t - ap) / 0.45))
    R(ctx, 90, 430, 270, 380, mix_(luz), 1.0, 6, sombra=True)
    for xx in (225,):
        ctx.move_to(xx, 430); ctx.line_to(xx, 810); ctx.move_to(90, 620); ctx.line_to(360, 620); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(6); ctx.stroke()
    if luz > 0.05:
        _poly(ctx, [(90, 810), (360, 810), (560, 1240), (-20, 1240)], "#FFF2C0", 0.18 * luz)
    # prateleira de frascos silhuetas (parede da direita)
    R(ctx, 640, 520, 330, 16, MADEIRA_ESC, 1.0, 3)
    R(ctx, 640, 700, 330, 16, MADEIRA_ESC, 1.0, 3)
    for i in range(7):
        for y0 in (520, 700):
            x = 662 + i * 45
            R(ctx, x, y0 - 62, 24, 62, "#7E9AA8", 0.85, 2.5); R(ctx, x + 6, y0 - 76, 12, 16, "#7E9AA8", 0.85, 2.5)
            if luz < 0.7:
                brilho(ctx, x + 12, y0 - 34, 36, 0.55 * (1 - luz)); R(ctx, x + 3, y0 - 48, 18, 40, GLOW, 0.8 * (1 - luz), 0)
    if luz < 0.7:       # escurece o barracao e deixa o brilho aparecer
        ctx.rectangle(60, 300, 960, chao - 300); ctx.set_source_rgba(0.04, 0.07, 0.14, 0.45 * (1 - luz)); ctx.fill()
    fita_e_bordas(ctx, cena)
    carimbo_piso(ctx, cena, 1560)


def mix_(l):
    a = hexc("#7DB4D6"); b = hexc("#1B2A44")
    return "#%02X%02X%02X" % tuple(int(255 * (b[i] + (a[i] - b[i]) * l)) for i in range(3))


def fundo_deposito(ctx, t, cena):
    chao = 1245
    moldura(ctx, t, cena, chao, "#2B4A66", "#E4DDC6")
    for k, x in enumerate((70, 400, 730)):                    # tres estantes de metal ate o teto (3,0 m)
        for xx in (x, x + 262):
            R(ctx, xx, 330, 18, chao - 330, CINZA_ESC, 1.0, 3)
        for j in range(6):
            y = 400 + j * 140
            R(ctx, x, y + 108, 280, 12, CINZA, 1.0, 3)
            for q in range(3):
                if (k + j + q) % 4 != 3:
                    R(ctx, x + 22 + q * 82, y + 28, 70, 80, [CREME, "#D9C9A0", "#C9B98E"][(k + q + j) % 3], 1.0, 2.8)
                    R(ctx, x + 38 + q * 82, y + 50, 38, 20, VERM if (j + q) % 3 == 0 else AZUL, 0.55, 0)
    # lampada pendurada
    ctx.move_to(540, 300); ctx.line_to(540, 360); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(4); ctx.stroke()
    brilho(ctx, 540, 400, 140, 0.35 + 0.05 * math.sin(t * 5), "#FFE9A8"); E(ctx, 540, 392, 34, 22, MOST, 1.0, 3)
    fita_e_bordas(ctx, cena)
    carimbo_piso(ctx, cena, 1560)


FUNDOS = {"leitura": fundo_leitura, "barracao": fundo_barracao, "deposito": fundo_deposito}


def pos_camada(ctx, t, camada, cena, tag):
    if camada == "fundo":
        ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.clip(); K.aplica_grao(ctx, 1.0); ctx.restore()
        K.vinheta(ctx, 0.30, (0.35, 0.22, 0.05))
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.955, W + 2 * MARG, H); ctx.clip(); V._poly(ctx, [(-MARG, H * 0.955), (W + MARG, H * 0.955), (W + MARG, H + MARG), (-MARG, H + MARG)], VERM, 0.95)
        K.aplica_grao(ctx, 0.8); ctx.restore()


# ------------------------------------------------------------------ OBJETOS (origem: centro da pegada no chao, y=0)
def mesa_leitura(ctx, st, t, pal, seed):
    w = st.get("w", 640); h = 245                           # 0,75 m
    R(ctx, -w / 2 + 28, -h + 40, 26, h - 40, MADEIRA_ESC, 1.0, 3); R(ctx, w / 2 - 54, -h + 40, 26, h - 40, MADEIRA_ESC, 1.0, 3)
    R(ctx, -w / 2 + 10, -h + 34, w - 20, 40, MADEIRA, 1.0, 3.5)                               # gaveta/avental
    R(ctx, -40, -h + 44, 80, 20, MADEIRA_ESC, 1.0, 2.5); E(ctx, 0, -h + 54, 6, 6, MOST, 1.0, 2)
    R(ctx, -w / 2, -h, w, 36, "#C99C68", 1.0, 4, sombra=True)                                  # tampo
    R(ctx, -w / 2, -h, w, 8, CREME, 0.45, 0)
    return {"corpo": (-w / 2, -h, w / 2, 0)}


def bancada(ctx, st, t, pal, seed):
    w = st.get("w", 760); h = 290                           # 0,89 m
    for sx in (-1, 1):
        R(ctx, sx * (w / 2 - 70) - 30, -h + 40, 60, h - 40, MADEIRA_ESC, 1.0, 3.5)
    R(ctx, -w / 2 + 70, -h + 150, w - 140, 14, MADEIRA_ESC, 1.0, 3)                           # travessa
    R(ctx, -w / 2 + 10, -h + 36, w - 20, 70, MADEIRA, 1.0, 3.5)
    for k in range(3):
        R(ctx, -w / 2 + 40 + k * (w - 80) / 3, -h + 46, (w - 80) / 3 - 14, 50, MADEIRA_ESC, 0.7, 2.5)
        E(ctx, -w / 2 + 40 + k * (w - 80) / 3 + (w - 80) / 6 - 7, -h + 71, 6, 6, MOST, 1.0, 2)
    R(ctx, -w / 2, -h, w, 38, "#C99C68", 1.0, 4, sombra=True); R(ctx, -w / 2, -h, w, 8, CREME, 0.4, 0)
    return {"corpo": (-w / 2, -h, w / 2, 0)}


def balcao(ctx, st, t, pal, seed):
    w = st.get("w", 700); h = 300                           # 0,92 m
    R(ctx, -w / 2 + 8, -h + 30, w - 16, h - 30, CINZA, 1.0, 4, sombra=True)
    for k in range(4):
        R(ctx, -w / 2 + 28 + k * (w - 56) / 4, -h + 60, (w - 56) / 4 - 14, h - 100, CINZA_ESC, 0.5, 2.5)
        R(ctx, -w / 2 + 28 + k * (w - 56) / 4 + 22, -h + 80, 50, 20, CREME, 1.0, 2);
    R(ctx, -w / 2, -h, w, 34, "#6E7F8E", 1.0, 4); R(ctx, -w / 2, -h, w, 7, CREME, 0.4, 0)
    return {"corpo": (-w / 2, -h, w / 2, 0)}


def lixeira(ctx, st, t, pal, seed):
    w, h = 92, 112                                           # 0,34 m (ate o joelho)
    _poly(ctx, [(-w / 2, -h), (w / 2, -h), (w / 2 - 10, 0), (-w / 2 + 10, 0)], "#7E8F9A", 1.0, TINTA, 3.5)
    for k in range(1, 5):
        ctx.move_to(-w / 2 + 6 + k * 3, -h + 8); ctx.line_to(-w / 2 + 14 + k * 3, -6); ctx.set_source_rgba(*hexc(TINTA), 0.3); ctx.set_line_width(2.5); ctx.stroke()
    E(ctx, 0, -h, w / 2, 9, "#4E5C66", 1.0, 3)
    for k, (dx, dy, c) in enumerate(((-18, -26, CREME), (8, -34, "#E8D5B0"), (22, -20, CREME))):    # papeis amassados saindo
        E(ctx, dx, -h + dy, 15, 13, c, 1.0, 2.5)
    return {"corpo": (-w / 2, -h - 30, w / 2, 0)}


def frasco(ctx, st, t, pal, seed):
    b = float(st.get("brilho", 0.0)); h = 40                # 12 cm
    if b > 0.02:
        brilho(ctx, 0, -h * 0.45, 60 * (0.6 + b), 0.5 * b)
    R(ctx, -13, -h, 26, h, "#9FC4D4", 0.9, 2.5); R(ctx, -7, -h - 12, 14, 12, "#9FC4D4", 0.9, 2.5); R(ctx, -9, -h - 16, 18, 6, MADEIRA_ESC, 1.0, 2)
    R(ctx, -10, -h * 0.55, 20, h * 0.5, GLOW if b > 0.02 else "#6C8FA0", 0.55 + 0.4 * b, 0)
    return {"corpo": (-14, -h - 16, 14, 0)}


def caderno_aberto(ctx, st, t, pal, seed):
    """Caderno antigo aberto, deitado na bancada (A4 aberto: 0,42 m; aqui 1,25x para ler no celular)."""
    b = float(st.get("brilho", 0.0)); w = 175
    if b > 0.02:
        brilho(ctx, 0, -12, 150, 0.55 * b)
    _poly(ctx, [(-w / 2, -6), (0, -2), (w / 2, -6), (w / 2 + 4, -22), (0, -26), (-w / 2 - 4, -22)], "#3B2F2A", 1.0, TINTA, 3)
    _poly(ctx, [(-w / 2 + 4, -18), (-3, -22), (-3, -6), (-w / 2 + 6, -9)], "#EFE3C4", 1.0, TINTA, 2)
    _poly(ctx, [(3, -22), (w / 2 - 4, -18), (w / 2 - 6, -9), (3, -6)], "#EFE3C4", 1.0, TINTA, 2)
    for side in (-1, 1):
        for k in range(3):
            y = -16 + k * 3.4
            ctx.move_to(side * 10, y - 1 * side * 0); ctx.line_to(side * (w / 2 - 14), y - 2.5); ctx.set_source_rgba(*hexc("#3B3A55"), 0.7); ctx.set_line_width(1.6); ctx.stroke()
    if b > 0.02:
        for k in range(10):
            x = -w / 2 + 14 + k * (w - 28) / 9
            brilho(ctx, x, -14, 12, 0.6 * b)
    for k in range(int(st.get("pontos", 0))):   # pontinhos entrando nas paginas
        ph = (t * 0.9 + k * 0.17) % 1; x = -50 + k * 22
        E(ctx, x, -60 + 54 * ph, 3.5, 3.5, GLOW, 1 - 0.3 * ph)
    return {"corpo": (-w / 2, -30, w / 2, 0)}


def caderno_espiral(ctx, st, t, pal, seed):
    """Caderno espiral de escola na mao (1,3x), base y=0 = parte de baixo. flutua declarado no cenas.json (na mao)."""
    w, h = 82, 112
    R(ctx, -w / 2, -h, w, h, "#4F86B8", 1.0, 3.5, sombra=True); R(ctx, -w / 2 + 8, -h + 14, w - 16, 34, CREME, 1.0, 2.5)
    ctx.move_to(-w / 2 + 14, -h + 30); ctx.line_to(w / 2 - 14, -h + 30); ctx.set_source_rgba(*hexc(TINTA), 0.6); ctx.set_line_width(2.5); ctx.stroke()
    for k in range(7):
        E(ctx, -w / 2 + 6, -h + 10 + k * 15, 5, 5, "#E8E8E8", 1.0, 1.8)
    return {"corpo": (-w / 2, -h, w / 2, 0)}


def caixa_arq(ctx, st, t, pal, seed):
    """Caixa de arquivo cinza do tamanho de caixa de sapato grande (0,42 x 0,23 m)."""
    w, h = 138, 76
    aberta = float(st.get("aberta", 1.0)); b = float(st.get("brilho", 0.0))
    R(ctx, -w / 2, -h, w, h, CINZA, 1.0, 3.5, sombra=True); R(ctx, -w / 2, -h, w, 12, CINZA_ESC, 1.0, 3)
    if aberta > 0.5:
        if b > 0.02:
            brilho(ctx, 0, -h - 10, 130, 0.5 * b)
        _poly(ctx, [(-w / 2 + 8, -h), (w / 2 - 8, -h), (w / 2 - 14, -h - 62), (-w / 2 + 14, -h - 62)], "#3B2F2A", 1.0, TINTA, 3)   # caderno antigo de pe dentro
        if b > 0.02:
            brilho(ctx, 0, -h - 40, 46, 0.7 * b)
        R(ctx, -w / 2 - 4, -h - 10, w + 8, 12, CINZA_ESC, 1.0, 3)       # aba da frente da caixa por cima
        R(ctx, -w / 2, -h, w, h, CINZA, 0.0, 0)
        R(ctx, -w / 2, -h + 2, w, h - 2, CINZA, 1.0, 3.5); R(ctx, -w / 2, -h, w, 12, CINZA_ESC, 1.0, 3)
    else:
        R(ctx, -w / 2 - 5, -h - 14, w + 10, 16, CINZA_ESC, 1.0, 3.5)       # tampa
    R(ctx, -32, -h + 24, 64, 28, CREME, 1.0, 2.5)
    _txt(ctx, str(st.get("etiqueta", "")), 0, -h + 38, 15, TINTA)
    if st.get("trinco"):
        R(ctx, -9, -h - 20, 18, 26, MOST, 1.0, 2.5); E(ctx, 0, -h - 4, 4, 4, TINTA)
    return {"corpo": (-w / 2, -h - 70, w / 2, 0)}


def medidor(ctx, st, t, pal, seed):
    """Contador Geiger de mesa (0,2 x 0,17 m, 1,2x): ponteiro tremendo e luz piscando."""
    w, h = 78, 62
    R(ctx, -w / 2, -h, w, h, "#6F7F6A", 1.0, 3.5, sombra=True)
    ctx.save(); ctx.rectangle(-w / 2 + 8, -h + 8, w - 16, 30); ctx.set_source_rgba(*hexc(CREME)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(2.5); ctx.stroke(); ctx.clip()
    ang = -2.35 + 0.8 * abs(math.sin(t * 11)) + 0.25 * math.sin(t * 37)
    ctx.move_to(0, -h + 38); ctx.line_to(math.cos(ang) * 30, -h + 38 + math.sin(ang) * 30); ctx.set_source_rgba(*hexc(VERM)); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    pisca = 0.5 + 0.5 * math.sin(t * 14)
    E(ctx, -w / 2 + 16, -12, 6, 6, VERM, 0.4 + 0.6 * pisca, 2)
    trevo(ctx, w / 2 - 18, -14, 9, TINTA, 0.8)
    return {"corpo": (-w / 2, -h, w / 2, 0)}


def ampulheta(ctx, st, t, pal, seed):
    """Ampulheta do tamanho de garrafa de 2 litros (0,32 m). p = quanto da areia ja caiu (0 a 1; fica quase parada)."""
    h, r = 104, 24; p = float(st.get("p", 0.06))
    R(ctx, -r - 8, -h, 2 * r + 16, 10, MADEIRA_ESC, 1.0, 3); R(ctx, -r - 8, -10, 2 * r + 16, 10, MADEIRA_ESC, 1.0, 3)
    _poly(ctx, [(-r, -h + 10), (r, -h + 10), (3, -h / 2), (r, -10), (-r, -10), (-3, -h / 2)], "#CFE3EA", 0.55, TINTA, 3)
    topo = (1 - p) * 36
    _poly(ctx, [(-r + 4 + (36 - topo) * 0.3, -h + 12 + (36 - topo)), (r - 4 - (36 - topo) * 0.3, -h + 12 + (36 - topo)), (2, -h / 2 - 2), (-2, -h / 2 - 2)], MOST, 0.95)
    _poly(ctx, [(-r + 6, -12), (r - 6, -12), (0, -12 - p * 34 - 4)], MOST, 0.95)
    ctx.move_to(0, -h / 2); ctx.line_to(0, -14); ctx.set_source_rgba(*hexc(MOST), 0.9); ctx.set_line_width(2); ctx.stroke()
    return {"corpo": (-r - 8, -h, r + 8, 0)}


def abajur_verde(ctx, st, t, pal, seed):
    h = 92                                                   # 0,28 m
    brilho(ctx, 0, -h + 18, 150, 0.30, "#FFE9A8")
    E(ctx, 0, -6, 26, 7, MADEIRA_ESC, 1.0, 3); R(ctx, -4, -h + 30, 8, h - 34, MOST, 1.0, 2)
    _poly(ctx, [(-34, -h + 36), (34, -h + 36), (22, -h), (-22, -h)], "#3E7D5E", 1.0, TINTA, 3.5)
    return {"corpo": (-34, -h, 34, 0)}


def carrinho_arq(ctx, st, t, pal, seed):
    w, h = 200, 292                                          # 0,90 m (cintura do adulto)
    for sx in (-1, 1):
        E(ctx, sx * 70, -14, 15, 15, "#2F3A44", 1.0, 3)
    R(ctx, -w / 2, -h, w, 12, CINZA_ESC, 1.0, 3)
    for sx in (-1, 1):
        R(ctx, sx * (w / 2 - 8) - 6, -h, 12, h - 28, CINZA_ESC, 1.0, 3)
    for j in range(3):
        y = -h + 14 + j * 84
        R(ctx, -w / 2 + 8, y + 70, w - 16, 8, CINZA, 1.0, 3)
        R(ctx, -w / 2 + 20, y + 20, 70, 50, "#D9C9A0", 1.0, 2.5); R(ctx, 10, y + 30, 54, 40, CREME, 1.0, 2.5)
    return {"corpo": (-w / 2, -h - 4, w / 2, 0)}


def formulario(ctx, st, t, pal, seed):
    """Formulario sobre o balcao (A4 em escala 1,3x) com carimbo PEDIDO ESPECIAL que bate em p de 0 a 1."""
    w, h = 96, 14; p = float(st.get("p", 0.0))
    _poly(ctx, [(-w / 2, 0), (w / 2, 0), (w / 2 + 10, -h), (-w / 2 + 10, -h)], CREME, 1.0, TINTA, 2.5)
    for k in range(3):
        ctx.move_to(-w / 2 + 18 + k * 2, -3 - k * 3.6); ctx.line_to(w / 2 - 10 + k * 2, -3 - k * 3.6); ctx.set_source_rgba(*hexc(TINTA), 0.45); ctx.set_line_width(1.6); ctx.stroke()
    if p > 0.02:
        ctx.save(); ctx.translate(6, -8); ctx.scale(0.5 + 0.5 * min(1, p * 1.6), 0.3 + 0.25 * min(1, p * 1.6)); ctx.rotate(-0.12)
        ctx.rectangle(-40, -13, 80, 26); ctx.set_source_rgba(*hexc(VERM), 0.9); ctx.set_line_width(3.5); ctx.stroke()
        _txt(ctx, "ARQUIVADO", 0, 0, 12, VERM, alpha=0.95); ctx.restore()
    return {"corpo": (-w / 2, -h - 4, w / 2 + 10, 0)}


def cartaz_parede(ctx, st, t, pal, seed):
    """Cartaz vintage '1.600 ANOS = METADE': contador (n) e barra (p) animaveis. Centro do cartaz = origem (preso na parede)."""
    w, h = 270, 350; p = float(st.get("p", 0.0)); n = int(st.get("n", 0))
    R(ctx, -w / 2, -h / 2, w, h, CREME, 1.0, 5, sombra=True); R(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, "#F6EDD2", 1.0, 2.5)
    R(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, 48, VERM, 1.0, 2.5); _txt(ctx, "RÁDIO-226", 0, -h / 2 + 36, 30, CREME)
    trevo(ctx, 0, -h / 2 + 108, 32, VERM, 0.9)
    _txt(ctx, f"{n:,}".replace(",", "."), 0, -4, 84, AZUL); _txt(ctx, "ANOS", 0, 54, 44, AZUL)
    R(ctx, -w / 2 + 26, 90, w - 52, 28, CREME, 1.0, 3); R(ctx, -w / 2 + 26, 90, (w - 52) * (1 - 0.5 * p), 28, VERM, 0.9, 3)
    ctx.move_to(0, 84); ctx.line_to(0, 124); ctx.set_source_rgba(*hexc(TINTA), 0.9); ctx.set_line_width(3); ctx.stroke()
    _txt(ctx, "= METADE", 0, 150, 30, TINTA)
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


def calendario(ctx, st, t, pal, seed):
    w, h = 200, 250; ano = int(st.get("ano", 2026))
    R(ctx, -w / 2, -h / 2, w, h, CREME, 1.0, 5, sombra=True); R(ctx, -w / 2, -h / 2, w, 62, VERM, 1.0, 4)
    _txt(ctx, "ANO", 0, -h / 2 + 32, 30, CREME); _txt(ctx, str(ano), 0, 6, 74, AZUL)
    for k in range(3):
        for j in range(5):
            R(ctx, -70 + j * 30, 52 + k * 30, 22, 22, "#E8DCC0", 1.0, 1.5)
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


def medalha(ctx, st, t, pal, seed):
    r = 62; b = 0.5 + 0.5 * math.sin(t * 6 + seed)
    _poly(ctx, [(-24, -r - 56), (24, -r - 56), (14, -r + 4), (-14, -r + 4)], VERM, 1.0, TINTA, 3)
    E(ctx, 0, 0, r, r, MOST, 1.0, 5); E(ctx, 0, 0, r * 0.76, r * 0.76, "#F0C45A", 1.0, 3)
    _txt(ctx, str(st.get("topo", "FISICA")), 0, -12, 21, TINTA); _txt(ctx, str(st.get("ano", "1903")), 0, 18, 32, VERM)
    if st.get("brilha"):
        for k in range(4):
            a = t * 2 + k * math.pi / 2; x, y = math.cos(a) * r * 1.05, math.sin(a) * r * 1.05
            _poly(ctx, [(x, y - 14), (x + 4, y), (x, y + 14), (x - 4, y)], CREME, 0.5 + 0.5 * b)
    return {"corpo": (-r, -r - 56, r, r)}


OBJETOS = {"vi_mesa": mesa_leitura, "vi_bancada": bancada, "vi_balcao": balcao, "vi_lixeira": lixeira, "vi_frasco": frasco, "vi_caderno_aberto": caderno_aberto,
           "vi_caderno_espiral": caderno_espiral, "vi_caixa": caixa_arq, "vi_medidor": medidor, "vi_ampulheta": ampulheta, "vi_abajur": abajur_verde,
           "vi_carrinho": carrinho_arq, "vi_formulario": formulario, "vi_cartaz": cartaz_parede, "vi_calendario": calendario, "vi_medalha": medalha}
BASE_SOMBRA = {"vi_mesa": (0, 320), "vi_bancada": (0, 380), "vi_balcao": (0, 350), "vi_lixeira": (0, 46), "vi_frasco": (0, 14), "vi_caderno_aberto": (0, 88),
               "vi_caderno_espiral": (0, 41), "vi_caixa": (0, 69), "vi_medidor": (0, 39), "vi_ampulheta": (0, 32), "vi_abajur": (0, 26), "vi_carrinho": (0, 100),
               "vi_formulario": (0, 48)}
