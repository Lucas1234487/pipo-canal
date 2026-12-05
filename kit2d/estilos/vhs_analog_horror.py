"""Estilo vhs_analog_horror: gravacao de fita VHS encontrada. Cores lavadas e frias, ruido animado, scanlines, faixas de tracking e
deslocamento de canais RGB nas bordas dos objetos; HUD de camera (PLAY, REC, data/hora) nos cantos e a tarja de ruido da fita na base.
So arrepio leve (sem gore). A Pipo e' o modelo de sempre: os efeitos de fita ficam no fundo e nos cantos, nunca por cima dela;
ela so ganha a lanterna de cabeca.
Lugares (cena["lugar"]): quarto (padrao), corredor, floresta. cena["data"] = texto do carimbo de data (padrao "NOV 14 1998")."""
import math
import cairo
import numpy as np
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, mix, escurece, clareia, elipse_sombra, gradiente_v
from estilo import pts_elipse, path_suave, INK

PALETA = ["#1D2A2E", "#3E5558", "#7E9A94", "#B9C7BF", "#6B4A3A", "#A33B3B", "#2B3A63", "#E8F0E4"]
FONTE = ("DejaVu Sans Mono", 700)
TRILHA = "procedural:ambiente_vhs"
SFX = {"ruido": "procedural:zumbido", "tracking": "procedural:riscar", "fita": "procedural:folha", "clique": "procedural:click",
       "susto": "procedural:thump", "revela": "procedural:riser", "rangido": "procedural:rangido", "vento": "procedural:whoosh"}
ACESSORIO_PIPO = "lanterna_cabeca"
PREVIA = {"lugar": "quarto", "objeto": {"tipo": "vhs_tv", "x": 0.78, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.38, "y": 0.50, "escala": 0.9}, "sfx": [["clique", 0.2, 0.5], ["ruido", 0.5, 0.25], ["tracking", 2.2, 0.3]]}
_c = {}


def _ruido(forca=1.0):
    """Padrao de ruido de TV (pontos claros/escuros, translucido), repetido e cacheado."""
    k = forca
    if k in _c:
        return _c[k][0]
    r = np.random.default_rng(11)
    tam = 256
    a = np.clip(r.random((tam, tam)) ** 3 * 0.9, 0, 1) * forca
    v = np.where(r.random((tam, tam)) > 0.5, 255, 20)
    buf = np.zeros((tam, tam, 4), np.uint8)
    buf[..., 0] = buf[..., 1] = buf[..., 2] = (v * a).astype(np.uint8)
    buf[..., 3] = (a * 255).astype(np.uint8)
    dados = bytearray(buf.tobytes())
    surf = cairo.ImageSurface.create_for_data(dados, cairo.FORMAT_ARGB32, tam, tam, tam * 4)
    p = cairo.SurfacePattern(surf); p.set_extend(cairo.EXTEND_REPEAT)
    _c[k] = (p, dados, surf)
    return p


def ruido(ctx, t, forca=0.5, x=-MARG, y=-MARG, w=W + 2 * MARG, h=H + 2 * MARG):
    """Ruido animado: o padrao pula de lugar a cada quadro."""
    q = int(t * 30)
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.translate((q * 97) % 256, (q * 53) % 256)
    ctx.set_source(_ruido(forca)); ctx.rectangle(x - 256, y - 256, w + 512, h + 512); ctx.fill()
    ctx.restore()


def scanlines(ctx, y0, y1, a=0.16, passo=6):
    ctx.save(); ctx.rectangle(-MARG, y0, W + 2 * MARG, y1 - y0); ctx.clip()
    y = y0
    while y < y1:
        ctx.rectangle(-MARG, y, W + 2 * MARG, passo / 2.2); y += passo
    ctx.set_source_rgba(0, 0, 0, a); ctx.fill(); ctx.restore()


def _cam(ctx, pts, suave):
    if suave:
        path_suave(ctx, pts, True)
    else:
        ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path()


def franja(ctx, pts, dx=5, a=0.45, lw=3, suave=False):
    """Deslocamento de canais RGB na borda de uma forma: fio vermelho para um lado e ciano para o outro."""
    for sx, c in ((-dx, (1, 0.15, 0.2)), (dx, (0.1, 0.9, 1))):
        ctx.save(); ctx.translate(sx, 0); _cam(ctx, pts, suave); ctx.set_source_rgba(*c, a); ctx.set_line_width(lw); ctx.stroke(); ctx.restore()


def _poly(ctx, pts, cor, suave=False):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgb(*hexc(cor)); ctx.fill()


def _rect(ctx, x, y, w, h, cor, a=1.0):
    ctx.rectangle(x, y, w, h); ctx.set_source_rgba(*hexc(cor), a); ctx.fill()


def _janela(ctx, x, y, w, h, t):
    _rect(ctx, x - 14, y - 14, w + 28, h + 28, "#10181A")
    gradiente_v(ctx, y, y + h, "#2A3F5A", "#4C6680", x, x + w)
    ctx.save(); ctx.arc(x + w * 0.7, y + h * 0.28, 46, 0, math.tau); ctx.set_source_rgba(0.9, 0.95, 0.85, 0.85); ctx.fill(); ctx.restore()
    _rect(ctx, x + w / 2 - 6, y, 12, h, "#10181A"); _rect(ctx, x, y + h * 0.55, w, 12, "#10181A")
    franja(ctx, [(x, y), (x + w, y), (x + w, y + h), (x, y + h)], 6, 0.35, 3)
    for k in range(4):   # cortina em tiras
        pass


def _quarto(ctx, t):
    gradiente_v(ctx, -MARG, CHAO_Y, "#3A4B4C", "#2A393A")
    for i in range(-2, 16):   # papel de parede listrado
        _rect(ctx, i * 90, -MARG, 34, CHAO_Y + MARG, "#445758", 0.55)
    _janela(ctx, 130, 330, 360, 520, t)
    # cama de solteiro ao fundo a direita: colchao, travesseiro, cabeceira
    _rect(ctx, 600, CHAO_Y - 300, 500, 300, "#4A3A33"); _rect(ctx, 600, CHAO_Y - 170, 500, 110, "#5E6F73")
    ctx.save(); ctx.translate(690, CHAO_Y - 190); path_suave(ctx, pts_elipse(0, 0, 90, 34, 18), True); ctx.set_source_rgb(*hexc("#B9C7BF")); ctx.fill(); ctx.restore()
    _rect(ctx, 600, CHAO_Y - 60, 500, 60, "#2B211D")
    # quadro torto na parede
    ctx.save(); ctx.translate(820, 420); ctx.rotate(0.12)
    _rect(ctx, -90, -110, 180, 220, "#1B1511"); _rect(ctx, -74, -94, 148, 188, "#6E7D76")
    ctx.arc(0, -20, 34, 0, math.tau); ctx.set_source_rgb(*hexc("#2B3A3A")); ctx.fill(); _rect(ctx, -52, 20, 104, 62, "#2B3A3A")
    ctx.restore()
    _rect(ctx, -MARG, CHAO_Y - 46, W + 2 * MARG, 46, "#202C2D")   # rodape
    gradiente_v(ctx, CHAO_Y, H + MARG, "#3A2D26", "#1C1512")
    for k in range(1, 7):
        y = CHAO_Y + k * (H - CHAO_Y) / 6.5
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(3); ctx.stroke()


def _corredor(ctx, t):
    gradiente_v(ctx, -MARG, CHAO_Y, "#46595A", "#2F4143")
    for i in range(3):   # portas fechadas, uma entreaberta com luz fria
        x = 90 + i * 340
        _rect(ctx, x, CHAO_Y - 640, 250, 640, "#241C18"); _rect(ctx, x + 20, CHAO_Y - 620, 210, 270, "#33261F"); _rect(ctx, x + 20, CHAO_Y - 320, 210, 300, "#33261F")
        ctx.arc(x + 215, CHAO_Y - 300, 11, 0, math.tau); ctx.set_source_rgb(*hexc("#B9A36A")); ctx.fill()
        if i == 1:
            _poly(ctx, [(x + 250, CHAO_Y - 640), (x + 330, CHAO_Y - 600), (x + 330, CHAO_Y), (x + 250, CHAO_Y)], "#0B0F10")
            _rect(ctx, x + 252, CHAO_Y - 640, 14, 640, "#C8E0E4", 0.8)
    _rect(ctx, -MARG, CHAO_Y - 46, W + 2 * MARG, 46, "#1B2526")
    ctx.save(); ctx.translate(540, 300)   # lampada de teto piscando
    pisca = 0.35 + 0.65 * (math.sin(t * 17) * math.sin(t * 5.3) > -0.4)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 260); g.add_color_stop_rgba(0, 0.9, 1, 0.9, 0.45 * pisca); g.add_color_stop_rgba(1, 0.9, 1, 0.9, 0)
    ctx.set_source(g); ctx.arc(0, 0, 260, 0, math.tau); ctx.fill(); _rect(ctx, -60, -8, 120, 16, "#D8E8DA", pisca); ctx.restore()
    gradiente_v(ctx, CHAO_Y, H + MARG, "#3B4547", "#161C1D")
    for k in range(-6, 8):   # ladrilhos em fuga
        ctx.move_to(540 + k * 40, CHAO_Y); ctx.line_to(540 + k * 340, H + MARG); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3); ctx.stroke()


def _floresta(ctx, t):
    gradiente_v(ctx, -MARG, CHAO_Y, "#1C2A3A", "#4B6272")
    ctx.arc(780, 330, 90, 0, math.tau); ctx.set_source_rgba(0.92, 0.96, 0.9, 0.9); ctx.fill()
    for camada, (cor, alt, n) in enumerate((("#2A3E3F", 700, 7), ("#1B2B2C", 900, 5))):   # troncos em 2 profundidades
        for i in range(n):
            x = (i * 190 + camada * 90 + 40) % (W + 100)
            larg = 60 + camada * 40
            _rect(ctx, x, CHAO_Y - alt, larg, alt + 30, cor)
            ctx.save(); ctx.translate(x + larg / 2, CHAO_Y - alt)   # copa em triangulo (pinheiro)
            _poly(ctx, [(-150 - camada * 40, 40), (0, -220), (150 + camada * 40, 40)], cor); ctx.restore()
    g = cairo.LinearGradient(0, CHAO_Y - 260, 0, CHAO_Y + 40)   # nevoa
    g.add_color_stop_rgba(0, 0.7, 0.8, 0.8, 0); g.add_color_stop_rgba(1, 0.7, 0.8, 0.8, 0.55)
    ctx.rectangle(-MARG, CHAO_Y - 260, W + 2 * MARG, 300); ctx.set_source(g); ctx.fill()
    gradiente_v(ctx, CHAO_Y, H + MARG, "#26332C", "#0F1613")


def fundo(ctx, t, cena):
    lugar = cena.get("lugar") or "quarto"
    {"corredor": _corredor, "floresta": _floresta}.get(lugar, _quarto)(ctx, t)
    # lavagem fria (cores lavadas), tracking na parede e ruido: tudo ATRAS da Pipo
    _rect(ctx, -MARG, -MARG, W + 2 * MARG, H + 2 * MARG, "#8FA9A6", 0.10)
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.clip()
    for k in range(3):   # faixas de tracking que sobem pela imagem (estatica horizontal)
        y = ((t * (140 + 90 * k) + k * 700) % (H + 400)) - 200
        ctx.rectangle(-MARG, y, W + 2 * MARG, 6 + 10 * k); ctx.set_source_rgba(0.9, 0.95, 0.95, 0.10 + 0.05 * k); ctx.fill()
    ctx.restore()


def pos_camada(ctx, t, camada, cena=None):
    cena = cena or {}
    if camada == "fundo":
        ruido(ctx, t, 0.35)
        scanlines(ctx, 0, H, 0.13)
        K.vinheta(ctx, 0.55, (0, 0, 0.02))
    elif camada == "primeiro_plano":
        # tarja de ruido da fita (head switching) na base + HUD nos cantos: nada disso passa pela Pipo (ela fica acima de y 0,88)
        base = H - 120
        ctx.save(); ctx.rectangle(-MARG, base, W + 2 * MARG, 120 + MARG); ctx.clip()
        _rect(ctx, -MARG, base, W + 2 * MARG, 200, "#101616", 0.55)
        ruido(ctx, t + 3, 0.9, -MARG, base, W + 2 * MARG, 200)
        ctx.restore()
        ctx.select_font_face("DejaVu Sans Mono", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        def tx(s, x, y, tam, cor=(0.92, 0.98, 0.95), a="l"):
            ctx.set_font_size(tam); w = ctx.text_extents(s)[4]; x0 = x if a == "l" else x - w
            for dx, c in ((-3, (1, 0.1, 0.2)), (3, (0.1, 0.9, 1))):   # canais RGB deslocados
                ctx.move_to(x0 + dx, y); ctx.set_source_rgba(*c, 0.5); ctx.show_text(s)
            ctx.move_to(x0 + 2, y + 2); ctx.set_source_rgba(0, 0, 0, 0.6); ctx.show_text(s)
            ctx.move_to(x0, y); ctx.set_source_rgb(*cor); ctx.show_text(s)
        tx("PLAY ▶", 70, 120, 54)
        if int(t * 1.6) % 2 == 0:
            ctx.arc(W - 330, 100, 17, 0, math.tau); ctx.set_source_rgb(0.9, 0.1, 0.12); ctx.fill()
        tx("REC", W - 290, 120, 54, (0.95, 0.4, 0.4))
        seg = int(t) + 12 * 60
        tx(cena.get("data", "NOV 14 1998"), 70, H - 170, 50)
        tx("%02d:%02d:%02d AM" % (3, seg // 60 % 60, seg % 60), W - 70, H - 170, 50, a="r")
        scanlines(ctx, base, H, 0.18)


# ---------------- objeto de primeiro plano da previa: TV de tubo com chiado, apoiada no chao, com antena e fita VHS ao lado
def vhs_tv(ctx, st, t, pal, seed):
    ctx.save()
    # pes e corpo (caixa de madeira escura, frente abaulada)
    for sx in (-120, 120):
        _rect(ctx, sx - 16, -22, 32, 22, "#150F0C")
    corpo = [(-170, -22), (-176, -250), (-150, -290), (150, -290), (176, -250), (170, -22)]
    ctx.save(); ctx.translate(10, 8); _cam(ctx, corpo, False); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.fill(); ctx.restore()
    _poly(ctx, corpo, "#2E241E")
    _cam(ctx, corpo, False); ctx.set_source_rgb(*hexc("#2E241E")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    tela = [(-132, -64), (-136, -230), (-110, -262), (110, -262), (136, -230), (132, -64)]
    ctx.save(); _cam(ctx, tela, False); ctx.clip()
    gradiente_v(ctx, -270, -60, "#6B8F8A", "#9DB7B0", -140, 140)
    ruido(ctx, t, 1.0, -140, -270, 280, 220)
    for k in range(7):   # barras de cor desbotadas
        _rect(ctx, -132 + k * 38, -262, 38, 90, ["#C9C9B8", "#C9C060", "#5FB5B5", "#5FB070", "#B060B0", "#B04848", "#4856B0"][k], 0.55)
    yb = -250 + (t * 120) % 190
    _rect(ctx, -140, yb, 280, 14, "#E8F0E4", 0.5)     # faixa de tracking na tela
    scanlines(ctx, -270, -60, 0.2, 5)
    ctx.restore()
    franja(ctx, tela, 4, 0.5, 3)
    g = cairo.RadialGradient(0, -160, 0, 0, -160, 230)   # luz da tela no chao/volta
    g.add_color_stop_rgba(0, 0.7, 0.95, 0.9, 0.18); g.add_color_stop_rgba(1, 0.7, 0.95, 0.9, 0)
    ctx.set_source(g); ctx.arc(0, -160, 230, 0, math.tau); ctx.fill()
    ctx.arc(150, -40, 9, 0, math.tau); ctx.set_source_rgb(*hexc("#B9A36A")); ctx.fill()   # botoes
    ctx.arc(150, -70, 9, 0, math.tau); ctx.fill()
    for s in (-1, 1):   # antena de coelho
        ctx.move_to(0, -290); ctx.line_to(s * 90, -400); ctx.set_source_rgb(*hexc("#B9C7BF")); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    _rect(ctx, -26, -300, 52, 12, "#1B1511")
    # fita VHS caida ao lado da TV (apoiada no chao)
    ctx.save(); ctx.translate(-260, -4)
    _rect(ctx, -62, -66, 124, 66, "#14110F")
    _rect(ctx, -54, -58, 108, 30, "#D8D2BC")
    for sx in (-26, 26):
        ctx.arc(sx, -43, 11, 0, math.tau); ctx.set_source_rgb(*hexc("#14110F")); ctx.fill()
    _rect(ctx, -54, -24, 108, 14, "#A33B3B")
    ctx.restore()
    ctx.restore()
    return {"corpo": (-300, -400, 190, 0)}


OBJETOS = {"vhs_tv": vhs_tv}
BASE_SOMBRA = {"vhs_tv": (0, 230)}
