"""Estilo maquete: diorama de brinquedo sobre uma mesa de madeira, vista de cima (tilt-shift): faixa de foco no meio, topo e base desfocados
em gradiente, saturacao e contraste um pouco acima, luz quente de cima-esquerda com sombras macias, carrinho andando "em passos" (8 quadros/s).
Casinhas, arvores-pirulito e estrada sobre base de feltro verde. A Pipo e' o modelo de sempre, de pe na grama da maquete, com capacete de obra.
O fundo estatico e' desenhado e desfocado UMA vez (cache por processo); so o carrinho se move.
Lugares (cena["lugar"]): cidade (padrao) | campo (celeiro, mais arvores, lago). Qualquer outro lugar usa cidade."""
import math
import cairo
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc, mix, escurece, clareia
from estilo import pts_elipse

PALETA = ["#E8D6BA", "#B98657", "#6DB35E", "#D9534F", "#F2B84B", "#5B8DB8", "#F4EBD8", "#5B4B3A"]
FONTE = ("Fredoka", 600)
TRILHA = "procedural:ambiente_maquete"
SFX = {"click": "procedural:click", "pop": "procedural:pop", "tum": "procedural:tum", "madeira": "procedural:rangido",
       "carrinho": "procedural:zumbido", "ding": "procedural:ding", "pagina": "procedural:pagina_pop"}
ACESSORIO_PIPO = "capacete_obra"
PREVIA = {"lugar": "cidade", "objeto": {"tipo": "maquete_carrinho", "x": 0.80, "y": 0.74, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["click", 0.3, 0.5], ["tum", 2.2, 0.4]]}

SW, SH = W + 2 * MARG, H + 2 * MARG
_cache = {}


def _para_pil(surf):
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(surf.get_height(), surf.get_stride() // 4, 4)[:, :surf.get_width()]
    return Image.fromarray(np.ascontiguousarray(a[..., [2, 1, 0]]), "RGB")


def _para_surf(im):
    a = np.asarray(im.convert("RGB"))
    buf = np.zeros((im.height, im.width, 4), np.uint8)
    buf[..., 0], buf[..., 1], buf[..., 2], buf[..., 3] = a[..., 2], a[..., 1], a[..., 0], 255
    dados = bytearray(buf.tobytes())
    return cairo.ImageSurface.create_for_data(dados, cairo.FORMAT_ARGB32, im.width, im.height, im.width * 4), dados


def _poli(ctx, pts, cor, a=1.0):
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()


def _sombra_mole(ctx, x, y, rx, ry, a=0.35):
    K.elipse_sombra(ctx, x, y, rx, ry, a)


def _casa(ctx, x, y0, w, h, rh, cor, telhado, esc=1.0, porta="#8A5A34"):
    """Casinha de brinquedo: parede da frente, lateral escura a direita (luz vem da esquerda), telhado de duas aguas. y0 = base."""
    w, h, rh = w * esc, h * esc, rh * esc; d = w * 0.55
    # sombra no gramado (para a direita, curta e macia)
    _poli(ctx, [(x, y0), (x + w + d * 1.1, y0 - d * 0.3), (x + w + d * 1.1 + 40, y0 + 16), (x + 10, y0 + 18)], "#1F3A1A", 0.30)
    _poli(ctx, [(x + w, y0), (x + w + d, y0 - d * 0.35), (x + w + d, y0 - h - d * 0.35), (x + w, y0 - h)], escurece(hexc(cor), 0.30) and "#%02x%02x%02x" % tuple(int(c * 255) for c in escurece(hexc(cor), 0.28)))
    _poli(ctx, [(x, y0), (x + w, y0), (x + w, y0 - h), (x, y0 - h)], cor)
    ap = (x + w / 2, y0 - h - rh)
    esc_t = "#%02x%02x%02x" % tuple(int(c * 255) for c in escurece(hexc(telhado), 0.22))
    _poli(ctx, [(x + w / 2, y0 - h - rh), (x + w / 2 + d, y0 - h - rh - d * 0.35), (x + w + d + 18, y0 - h - d * 0.35), (x + w + 18, y0 - h)], esc_t)
    _poli(ctx, [(x - 18, y0 - h), (x + w + 18, y0 - h), ap], telhado)
    _poli(ctx, [(x - 18, y0 - h), (x + w + 18, y0 - h), (x + w + 18, y0 - h + 12), (x - 18, y0 - h + 12)], "#00000030"[:7], 0.18)
    pw = w * 0.22
    _poli(ctx, [(x + w * 0.39, y0), (x + w * 0.39 + pw, y0), (x + w * 0.39 + pw, y0 - h * 0.42), (x + w * 0.39, y0 - h * 0.42)], porta)
    for jx in (0.1, 0.7):
        jw = w * 0.2; jy = y0 - h * 0.78
        _poli(ctx, [(x + w * jx, jy), (x + w * jx + jw, jy), (x + w * jx + jw, jy + h * 0.28), (x + w * jx, jy + h * 0.28)], "#FFF2B8")
        ctx.set_source_rgba(0.35, 0.22, 0.12, 0.8); ctx.set_line_width(3)
        ctx.move_to(x + w * jx + jw / 2, jy); ctx.line_to(x + w * jx + jw / 2, jy + h * 0.28); ctx.stroke()
    _poli(ctx, [(x + w * 0.74, y0 - h - rh * 0.55), (x + w * 0.74 + w * 0.12, y0 - h - rh * 0.55 - 6), (x + w * 0.86, y0 - h - rh * 1.2), (x + w * 0.74, y0 - h - rh * 1.1)], "#9A5B4A")   # chamine


def _arvore(ctx, x, y0, esc=1.0, cor="#3E9A55"):
    _sombra_mole(ctx, x + 40 * esc, y0 + 4, 70 * esc, 18 * esc, 0.38)
    _poli(ctx, [(x - 9 * esc, y0), (x + 9 * esc, y0), (x + 7 * esc, y0 - 90 * esc), (x - 7 * esc, y0 - 90 * esc)], "#7A4E2B")
    ctx.arc(x, y0 - 150 * esc, 72 * esc, 0, math.tau); ctx.set_source_rgb(*hexc(cor)); ctx.fill()
    ctx.arc(x - 20 * esc, y0 - 170 * esc, 40 * esc, 0, math.tau); ctx.set_source_rgb(*clareia(hexc(cor), 0.22)); ctx.fill()
    ctx.arc(x + 30 * esc, y0 - 120 * esc, 40 * esc, 0, math.tau); ctx.set_source_rgb(*escurece(hexc(cor), 0.18)); ctx.fill()
    ctx.arc(x - 20 * esc, y0 - 170 * esc, 40 * esc, 0, math.tau); ctx.set_source_rgb(*clareia(hexc(cor), 0.22)); ctx.fill()


def _xb(y, lado):   # x da borda esquerda/direita da base de feltro na altura y (perspectiva)
    return 90 + (y - 900) * (-120 / 740) if lado == 0 else 990 + (y - 900) * (120 / 740)


def _estrada(ctx, y0, y1, cor="#565B68"):
    _poli(ctx, [(_xb(y0, 0), y0), (_xb(y0, 1), y0), (_xb(y1, 1), y1), (_xb(y1, 0), y1)], cor)
    _poli(ctx, [(_xb(y0, 0), y0), (_xb(y0, 1), y0), (_xb(y0, 1), y0 + 7), (_xb(y0, 0), y0 + 7)], "#D8D2C4")           # meio-fio
    ym = (y0 + y1) / 2; k = int((_xb(ym, 1) - _xb(ym, 0)) // 120)
    for i in range(k + 1):
        x = _xb(ym, 0) + 20 + i * 120
        _poli(ctx, [(x, ym - 4), (x + 60, ym - 4), (x + 60, ym + 4), (x, ym + 4)], "#F2EBD0")


def _desenha_estatico(ctx, lugar):
    campo = lugar in ("campo", "floresta", "fazenda")
    # parede ao fundo (desfocada): janela com luz e lampada
    K.gradiente_v(ctx, -MARG, 840, "#E9D8BC", "#CDB28A")
    ctx.rectangle(120, 80, 420, 470); ctx.set_source_rgb(*hexc("#F6F1E0")); ctx.fill()
    ctx.rectangle(140, 100, 380, 430); ctx.set_source_rgb(*hexc("#BFE0EF")); ctx.fill()
    ctx.set_source_rgb(*hexc("#F6F1E0")); ctx.rectangle(322, 100, 16, 430); ctx.fill(); ctx.rectangle(140, 305, 380, 16); ctx.fill()
    for i, (bx, by, br) in enumerate(((760, 200, 60), (900, 330, 40), (680, 440, 34), (980, 150, 30))):
        ctx.arc(bx, by, br, 0, math.tau); ctx.set_source_rgba(1, 0.93, 0.7, 0.55); ctx.fill()
    # mesa de madeira
    K.gradiente_v(ctx, 820, SH, "#BE8B5B", "#8F5E37")
    for i in range(14):
        y = 840 + i * 80 + (i * 37) % 30
        ctx.move_to(-MARG, y); ctx.curve_to(300, y - 10, 700, y + 12, W + MARG, y - 4); ctx.set_source_rgba(0.3, 0.16, 0.08, 0.25); ctx.set_line_width(3); ctx.stroke()
    # base da maquete: tampo de feltro verde + lateral de madeira
    _poli(ctx, [(70, 878), (1010, 878), (1010, 902), (70, 902)], "#6B4526")
    _sombra_mole(ctx, 540, 1780, 700, 40, 0.5)
    _poli(ctx, [(90, 900), (990, 900), (1110, 1640), (-30, 1640)], "#6DB35E")
    g = cairo.LinearGradient(0, 900, 0, 1640); g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(1, 1, 1, 0.6, 0.18)
    ctx.move_to(90, 900); ctx.line_to(990, 900); ctx.line_to(1110, 1640); ctx.line_to(-30, 1640); ctx.close_path(); ctx.set_source(g); ctx.fill()
    for i in range(40):    # tufos de feltro
        gx = 120 + (i * 211) % 820; gy = 930 + (i * 97) % 680
        ctx.move_to(gx, gy); ctx.line_to(gx + 6, gy - 14); ctx.line_to(gx + 12, gy); ctx.set_source_rgba(0.25, 0.5, 0.22, 0.45); ctx.fill()
    if campo:
        ctx.save(); ctx.translate(250, 1330); ctx.scale(1, 0.38); ctx.arc(0, 0, 190, 0, math.tau); ctx.set_source_rgb(*hexc("#8FCDE8")); ctx.fill()
        ctx.arc(-30, -20, 120, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill(); ctx.restore()   # lago ao lado
    _estrada(ctx, 1475, 1600)
    _estrada(ctx, 1010, 1075, "#5E6270")
    # fileira de tras: casinhas e arvores (da direita para a esquerda nao importa; ordem pelo y da base)
    if campo:
        _casa(ctx, 120, 975, 230, 170, 120, "#C94B3F", "#7A3B2E", 0.85, "#5A3A22")      # celeiro
        _casa(ctx, 640, 975, 170, 130, 100, "#F2B84B", "#C9694B", 0.8)
        for i, x in enumerate((420, 560, 920, 40)):
            _arvore(ctx, x, 985, 0.7, "#3E9A55" if i % 2 else "#4FA85F")
        for i, x in enumerate((140, 470, 820)):
            _arvore(ctx, x, 1085, 1.0, "#3E9A55" if i % 2 else "#58B069")
        for i in range(5):       # ovelhas/bolinhas de feno
            ctx.arc(640 + i * 70, 1118 + (i % 2) * 18, 20, 0, math.tau); ctx.set_source_rgb(*hexc("#F4EBD8")); ctx.fill()
    else:
        _casa(ctx, 90, 975, 170, 190, 110, "#6FA8D8", "#B84A3E", 0.8)
        _casa(ctx, 360, 975, 190, 230, 120, "#F2B84B", "#C9694B", 0.8)
        _casa(ctx, 700, 975, 170, 210, 110, "#E8928A", "#5B6FA8", 0.8)
        _arvore(ctx, 640, 990, 0.65)
        _casa(ctx, 60, 1090, 210, 250, 140, "#F4EBD8", "#B84A3E", 1.0)
        _casa(ctx, 770, 1090, 200, 230, 130, "#8BC48B", "#8A5A34", 1.0)
        _arvore(ctx, 560, 1100, 0.9, "#58B069")
        _arvore(ctx, 1010, 1010, 0.7)
    # borda frontal de madeira da base
    _poli(ctx, [(-30, 1640), (1110, 1640), (1130, 1735), (-50, 1735)], "#8A5A34")
    _poli(ctx, [(-30, 1640), (1110, 1640), (1112, 1654), (-32, 1654)], "#B98657")


def _tipo_lugar(lugar):
    l = (lugar or "cidade").lower()
    return "cozinha" if "cozinha" in l else ("campo" if l in ("campo", "floresta", "fazenda") else "cidade")


def _desenha_cozinha(ctx):
    """Cozinha de casa à noite em dezembro, diorama de brinquedo: parede creme com faixa de azulejo, porta ao fundo com a luz azul da TV, bancada e geladeira. Piso em perspectiva."""
    YF = 1080                                                              # linha parede/piso
    K.gradiente_v(ctx, -MARG, YF, "#EBD9B8", "#D8BE92")
    ctx.rectangle(-MARG, 700, SW, YF - 700); ctx.set_source_rgb(*hexc("#79B1AE")); ctx.fill()                 # faixa de azulejo
    for i in range(-6, 14):
        ctx.move_to(i * 100, 700); ctx.line_to(i * 100, YF); ctx.set_source_rgba(1, 1, 1, 0.22); ctx.set_line_width(3); ctx.stroke()
    ctx.rectangle(-MARG, 696, SW, 10); ctx.set_source_rgb(*hexc("#F4EBD8")); ctx.fill()
    # porta da sala (esquerda) com luz azul da TV
    _poli(ctx, [(70, 330), (340, 330), (340, YF), (70, YF)], "#6B4526")
    g = cairo.LinearGradient(0, 350, 0, YF); g.add_color_stop_rgb(0, 0.18, 0.30, 0.62); g.add_color_stop_rgb(1, 0.50, 0.70, 1.0)
    ctx.rectangle(92, 352, 226, YF - 352); ctx.set_source(g); ctx.fill()
    _poli(ctx, [(92, YF - 120), (318, YF - 150), (318, YF), (92, YF)], "#1F2A4A", 0.85)                        # encosto do sofá
    _poli(ctx, [(92, 352), (130, 352), (130, YF)], "#FFFFFF", 0.10)
    # piso de ladrilho em perspectiva, continua ate o fim do quadro (sem faixa de mesa vazia na zona da legenda)
    K.gradiente_v(ctx, YF, SH, "#E8D5B0", "#BE9A6A")
    ys = [YF]; k = 0
    while ys[-1] < SH - MARG + 40:
        ys.append(ys[-1] + 40 * (1.22 ** k)); k += 1
    for r in range(len(ys) - 1):
        for c in range(-12, 13):
            if (r + c) % 2:
                f0 = (ys[r] - 300) / (YF - 300.0); f1 = (ys[r + 1] - 300) / (YF - 300.0)
                _poli(ctx, [(540 + c * 120 * f0, ys[r]), (540 + (c + 1) * 120 * f0, ys[r]), (540 + (c + 1) * 120 * f1, ys[r + 1]), (540 + c * 120 * f1, ys[r + 1])], "#9E7A52", 0.30)
    _poli(ctx, [(-MARG, YF), (W + MARG, YF), (W + MARG, YF + 14), (-MARG, YF + 14)], "#7A5632", 0.55)            # rodape
    # luz azul que escapa da porta para o piso
    _poli(ctx, [(92, YF), (318, YF), (470, 1380), (-60, 1330)], "#7FB2FF", 0.20)
    # bancada com portas
    _sombra_mole(ctx, 535, YF + 22, 230, 20, 0.45)
    _poli(ctx, [(330, 814), (740, 814), (740, YF + 10), (330, YF + 10)], "#F4EBD8")
    for x0 in (345, 540):
        _poli(ctx, [(x0, 836), (x0 + 185, 836), (x0 + 185, YF - 14), (x0, YF - 14)], "#E4D2AE")
        ctx.arc(x0 + (160 if x0 < 500 else 25), 940, 8, 0, math.tau); ctx.set_source_rgb(*hexc("#8A5A34")); ctx.fill()
    _poli(ctx, [(352, 742), (716, 742), (752, 800), (318, 800)], "#C79A6A")                                      # tampo visto de cima
    _poli(ctx, [(318, 800), (752, 800), (752, 814), (318, 814)], "#8A5E3A")                                      # borda frontal
    _sombra_mole(ctx, 560, 788, 78, 11, 0.55)                                                                      # sombra de contato da Pipo no tampo
    # geladeira (direita)
    _sombra_mole(ctx, 905, YF + 24, 130, 18, 0.5)
    _poli(ctx, [(780, 380), (1030, 380), (1030, YF + 8), (780, YF + 8)], "#D5E6EC")
    _poli(ctx, [(780, 380), (810, 380), (810, YF + 8), (780, YF + 8)], "#FFFFFF", 0.35)
    _poli(ctx, [(1000, 380), (1030, 380), (1030, YF + 8), (1000, YF + 8)], "#7C93A0", 0.35)
    ctx.rectangle(780, 640, 250, 8); ctx.set_source_rgb(*hexc("#7C93A0")); ctx.fill()
    for y0, y1 in ((430, 590), (700, 900)):
        _poli(ctx, [(990, y0), (1002, y0), (1002, y1), (990, y1)], "#5E6C78")
    ctx.rectangle(780, 380, 250, 6); ctx.set_source_rgb(*hexc("#FFFFFF")); ctx.fill()


def _fundo_cache(lugar):
    if lugar in _cache:
        return _cache[lugar]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH)
    c = cairo.Context(s); c.translate(MARG, MARG)
    (_desenha_cozinha(c) if lugar == "cozinha" else _desenha_estatico(c, lugar)); s.flush()
    im = _para_pil(s)
    # tilt-shift: borrao em gradiente (foco entre y 880 e 1460), mais saturacao e contraste
    peq = im.resize((SW // 2, SH // 2), Image.BILINEAR)
    desf = peq.filter(ImageFilter.GaussianBlur(11)).resize((SW, SH), Image.BILINEAR)
    ys = np.arange(SH) - MARG
    m = np.clip((880 - ys) / 450.0, 0, 1) + np.clip((ys - 1460) / 260.0, 0, 1)
    mask = Image.fromarray((np.clip(m, 0, 1)[:, None] * np.ones((1, SW)) * 255).astype(np.uint8), "L")
    im = Image.composite(desf, im, mask)
    im = ImageEnhance.Color(im).enhance(1.22); im = ImageEnhance.Contrast(im).enhance(1.08)
    surf, dados = _para_surf(im)
    _cache[lugar] = (surf, dados)
    return _cache[lugar]


def _carrinho(ctx, esc=1.0, cor="#D9534F", t=0.0):
    """Carro de brinquedo visto de lado, rodas na base (y=0). Origem = centro da base."""
    ctx.save(); ctx.scale(esc, esc)
    K.elipse_sombra(ctx, 18, 4, 120, 18, 0.45)
    corpo = [(-110, -30), (-110, -62), (-70, -70), (-45, -118), (45, -118), (80, -70), (112, -62), (112, -30)]
    ctx.move_to(*corpo[0]); [ctx.line_to(*p) for p in corpo[1:]]; ctx.close_path()
    ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve(); ctx.set_source_rgba(0.2, 0.08, 0.06, 0.9); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-38, -108); ctx.line_to(-56, -72); ctx.line_to(72, -72); ctx.line_to(40, -108); ctx.close_path(); ctx.set_source_rgb(*hexc("#CFE9F5")); ctx.fill()
    ctx.move_to(8, -108); ctx.line_to(8, -72); ctx.set_source_rgb(*hexc(cor)); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-100, -50); ctx.line_to(104, -50); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); ctx.stroke()      # faixa
    ctx.arc(108, -48, 9, 0, math.tau); ctx.set_source_rgb(*hexc("#FFE98A")); ctx.fill()
    for wx in (-64, 68):
        ctx.arc(wx, -22, 26, 0, math.tau); ctx.set_source_rgb(*hexc("#2B2B33")); ctx.fill()
        ctx.arc(wx, -22, 11, 0, math.tau); ctx.set_source_rgb(*hexc("#D8D8E0")); ctx.fill()
    ctx.restore()


def fundo(ctx, t, cena):
    kind = _tipo_lugar(cena.get("lugar"))
    surf, _ = _fundo_cache(kind)
    ctx.set_source_surface(surf, -MARG, -MARG); ctx.paint()
    if kind == "cozinha":      # luz da TV da sala piscando na porta (quantizada: stop-motion)
        qf = math.floor(t * 10); v = 0.5 + 0.5 * math.sin(qf * 2.3) * math.cos(qf * 0.7)
        g = cairo.RadialGradient(205, 760, 20, 205, 760, 560); g.add_color_stop_rgba(0, 0.45, 0.65, 1.0, 0.14 + 0.12 * v); g.add_color_stop_rgba(1, 0.4, 0.6, 1.0, 0)
        ctx.rectangle(-MARG, -MARG, SW, SH); ctx.set_source(g); ctx.fill()
        return
    # carrinho amarelo na estrada de tras, andando em passos (8 quadros/s: efeito stop-motion de miniatura)
    q = math.floor(t * 8) / 8
    x = 160 + abs(((q * 90) % 1500) - 750) * 1.0 * (780 / 750)   # vai e volta so sobre a estrada
    ctx.save(); ctx.translate(x, 1066); _carrinho(ctx, 0.5, "#F2B84B"); ctx.restore()


_ts = {}


def _tilt_shift_tela(ctx):
    """Tilt-shift em TELA (06/12, QA: 'o estilo maquete nao aparece'): o que ja foi desenhado (cenario + personagens + objetos) ganha desfoque em faixa
    (nitido entre 24% e 60% da altura, borrando para o topo e a base), saturacao e contraste de brinquedo e um brilho quente de cima-esquerda."""
    tgt = ctx.get_target(); tgt.flush()
    w, h = tgt.get_width(), tgt.get_height()
    buf = tgt.get_data(); st = tgt.get_stride()
    a = np.ndarray((h, st // 4, 4), np.uint8, buf)[:, :w]
    if (w, h) not in _ts:
        y = (np.arange(h) / h)[:, None]
        m = np.clip((0.24 - y) / 0.20, 0, 1) + np.clip((y - 0.60) / 0.22, 0, 1)
        m = np.clip(m, 0, 1) * np.ones((1, w))
        xx = (np.arange(w) / w)[None, :]; yy = (np.arange(h) / h)[:, None]
        luz = np.clip(1 - np.hypot(xx - 0.15, (yy - 0.12) * 0.8) / 1.1, 0, 1) ** 1.5 * 22
        _ts[(w, h)] = (Image.fromarray((m * 255).astype(np.uint8), "L"), luz[..., None])
    mask, luz = _ts[(w, h)]
    im = Image.fromarray(np.ascontiguousarray(a[..., [2, 1, 0]]), "RGB")
    desf = im.resize((w // 3, h // 3), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3.2)).resize((w, h), Image.BILINEAR)
    im = Image.composite(desf, im, mask)
    im = ImageEnhance.Color(im).enhance(1.18); im = ImageEnhance.Contrast(im).enhance(1.07)
    out = np.clip(np.asarray(im).astype(np.float32) + luz * np.array([1.0, 0.8, 0.45], np.float32), 0, 255).astype(np.uint8)
    a[..., 0], a[..., 1], a[..., 2] = out[..., 2], out[..., 1], out[..., 0]
    a[..., 3] = 255
    tgt.mark_dirty()


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        g = cairo.RadialGradient(200, 300, 100, 200, 300, 1500)     # luz quente de cima, a esquerda
        g.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.22); g.add_color_stop_rgba(1, 1, 0.85, 0.55, 0)
        ctx.rectangle(-MARG, -MARG, SW, SH); ctx.set_source(g); ctx.fill()
        K.vinheta(ctx, 0.30, (0.12, 0.06, 0.02))
    elif camada == "primeiro_plano":
        _tilt_shift_tela(ctx)
        ctx.save(); ctx.rectangle(-MARG, H * 0.90, SW, H); ctx.clip(); K.vinheta(ctx, 0.25, (0.12, 0.06, 0.02)); ctx.restore()


# ---------------- objeto da previa: carrinho de brinquedo vermelho na estrada da maquete (rodas na pista, sombra de contato)
def maquete_carrinho(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, 110)
    _carrinho(ctx, 1.25, "#D9534F", t)
    ctx.restore()
    return {"corpo": (-150, -60, 150, 115)}


OBJETOS = {"maquete_carrinho": maquete_carrinho}
BASE_SOMBRA = {"maquete_carrinho": (110, 140)}
