"""Estilo fliperama_8bit: tela de fliperama em pixel art. O cenario e' desenhado numa grade grossa (1 pixel = 8 px da tela) sem suavizar
(antialias desligado + ampliacao vizinho-mais-proximo), paleta roxa/ciano/amarelo, piso xadrez em perspectiva, estrelas piscando, placar no topo
(fonte de bitmap 5x5), aviso "LEVEL UP" piscando e "PRESS START" no rodape. Scanlines e vinheta de tubo CRT so' no fundo: nunca recolorem a Pipo.
A animacao do cenario anda a 8 quadros/s. A Pipo e' o modelo de sempre, de pe no piso xadrez (sombra de contato), com bone arcade.
cenas.json: cena["placar"] (padrao "SCORE 0420"), cena["aviso"] (padrao "LEVEL UP", "" desliga), cena["recorde"] (padrao "HI 9999").
Lugares (cena["lugar"]): fliperama (padrao, gabinetes ao fundo) | cidade (skyline em pixels)."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc
from estilo import pts_elipse

PALETA = ["#1B1033", "#321A5C", "#5B2A8C", "#00E5FF", "#FFE14D", "#FF3B6B", "#7CFF6B", "#F4F0FF"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_8bit"
SFX = {"click": "procedural:click", "moeda": "procedural:ding", "pop": "procedural:pop", "boing": "procedural:boing", "level": "procedural:riser",
       "game_over": "procedural:thump", "pagina": "procedural:pagina_pop", "revela": "procedural:whoosh"}
ACESSORIO_PIPO = "bone_arcade"
PREVIA = {"lugar": "fliperama", "objeto": {"tipo": "joystick_pixel", "x": 0.78, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["moeda", 0.3, 0.4], ["level", 1.6, 0.3]]}
PX = 8
SW, SH = W + 2 * MARG, H + 2 * MARG
C = {k: hexc(v) for k, v in dict(bg0="#1B1033", bg1="#261447", bg2="#321A5C", bg3="#3E2170", pur="#5B2A8C", pur2="#3A1A66", cy="#00E5FF", am="#FFE14D",
                                 ro="#FF3B6B", vd="#7CFF6B", br="#F4F0FF", ink="#0B0618", cz="#8A8AA8", cz2="#5A5A78").items()}

FONTE_BITS = {
    "A": ".###.#...#######...##...#", "C": ".#####....#....#.....####", "E": "######....####.#....#####", "G": ".#####....#..###...#.####",
    "H": "#...##...#######...##...#", "I": "#####..#....#....#..#####", "L": "#....#....#....#....#####", "M": "#...###.###.#.##...##...#",
    "O": ".###.#...##...##...#.###.", "P": "####.#...#####.#....#....", "R": "####.#...#####.#..#.#...#", "S": ".#####.....###.....#####.",
    "U": "#...##...##...##...#.###.", "V": "#...##...##...#.#.#...#..", "T": "#####..#....#....#....#..", "N": "#...###..###.###..###...#",
    "D": "####.#...##...##...#####.", "Y": "#...#.#.#...#....#....#..", "B": "####.#...#####.#...#####.", "-": "..........#####..........",
    "0": ".###.#..###.#.###..#.###.", "1": "..#...##....#....#...###.", "2": ".###.#...#..##..#...#####", "3": "####.....#.###.....#####.",
    "4": "#..#.#..#.#####...#....#.", "5": "#####.....####.....#####.", "6": ".###.#....####.#...#.###.", "7": "#####....#...#...#....#..",
    "8": ".###.#...#.###.#...#.###.", "9": ".###.#...#.####....#.###.", " ": "." * 25, "!": "..#....#....#.........#..",
}
# glifos "A".."Z" faltantes caem em quadrado cheio ate' serem usados; todo texto do estilo usa so' as letras acima


def _bloco(c, x, y, w, h, cor):
    c.rectangle(x, y, w, h); c.set_source_rgb(*cor); c.fill()


def _pxtxt(c, s, x, y, cor, tam=1, sombra=True, ancora="l"):
    """Texto de bitmap 5x5 em coordenadas de mundo (cada ponto = PX*tam). x,y = canto superior esquerdo (ou direito/centro)."""
    b = PX * tam; larg = len(s) * 6 * b - b
    if ancora == "c":
        x -= larg / 2
    elif ancora == "r":
        x -= larg
    x = round((x + MARG) / PX) * PX - MARG; y = round((y + MARG) / PX) * PX - MARG
    for sh, cc in ((1, C["ink"]), (0, cor)) if sombra else ((0, cor),):
        for i, ch in enumerate(s):
            bits = FONTE_BITS.get(ch.upper(), FONTE_BITS[" "])
            for k, v in enumerate(bits):
                if v == "#":
                    _bloco(c, x + i * 6 * b + (k % 5) * b + sh * b * 0.9, y + (k // 5) * b + sh * b * 0.9, b, b, cc)


def _px(ctx, fn, x0=-MARG, y0=-MARG, w=SW, h=SH):
    """Renderiza fn(c) numa grade grossa (1 ponto = PX px) com antialias desligado e cola ampliado sem suavizar."""
    gw, gh = int(math.ceil(w / PX)), int(math.ceil(h / PX))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, gw, gh)
    c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_NONE); c.scale(1 / PX, 1 / PX); c.translate(-x0, -y0)
    fn(c); s.flush()
    ctx.save(); ctx.translate(x0, y0); ctx.scale(PX, PX)
    ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_NEAREST); ctx.paint(); ctx.restore()


def _quad(c, pts, cor):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source_rgb(*cor); c.fill()


def _gabinete(c, x, base, w, h, cor, t, i):
    """Gabinete de fliperama visto de frente, em pe no chao: corpo, tela piscando, painel com joystick e botoes, luminoso no topo."""
    _quad(c, [(x, base), (x, base - h), (x + w, base - h), (x + w, base)], cor)
    _quad(c, [(x + w, base), (x + w, base - h), (x + w + 16, base - h + 16), (x + w + 16, base)], C["ink"])                 # lateral em sombra
    _bloco(c, x + 16, base - h + 16, w - 32, 40, C["am"] if int(t * 2 + i) % 2 == 0 else C["ro"])                           # luminoso do topo
    tela = [C["cy"], C["vd"], C["ro"]][(int(t * 4) + i) % 3]
    _bloco(c, x + 24, base - h + 80, w - 48, h * 0.34, C["ink"]); _bloco(c, x + 32, base - h + 88, w - 64, h * 0.34 - 16, tela)
    _bloco(c, x + 56, base - h + 120, 24, 24, C["ink"]); _bloco(c, x + w - 96, base - h + 150, 24, 24, C["ink"])           # "sprites" na tela
    py = base - h * 0.34
    _bloco(c, x + 12, py, w - 24, 24, C["pur2"])
    _bloco(c, x + 32, py - 24, 16, 24, C["cz"]); _bloco(c, x + 24, py - 40, 32, 16, C["ro"])
    _bloco(c, x + w - 72, py - 8, 16, 16, C["am"]); _bloco(c, x + w - 48, py - 8, 16, 16, C["cy"])


def _fundo_pix(c, t, cena, lugar):
    q = math.floor(t * 8) / 8
    for k, y in enumerate((-MARG, 300, 620, 900)):                                                        # ceu em faixas (sem gradiente suave)
        _bloco(c, -MARG, y, SW, (CHAO_Y if k == 3 else [300, 620, 900][k]) - y + (0 if k == 3 else 0), (C["bg0"], C["bg1"], C["bg2"], C["bg3"])[k])
    for i in range(46):                                                                                    # estrelas piscando
        x, y = (i * 211 + 40) % W, (i * 137 + 20) % 860
        if (int(q * 2) + i) % 5:
            _bloco(c, x, y, PX * (2 if i % 7 == 0 else 1), PX * (2 if i % 7 == 0 else 1), C["br"] if i % 3 else C["cy"])
    c.arc(860, 330, 80, 0, math.tau); c.set_source_rgb(*C["br"]); c.fill(); c.arc(884, 310, 62, 0, math.tau); c.set_source_rgb(*C["bg1"]); c.fill()    # lua em crescente
    if lugar == "cidade":
        x, i = -20, 0
        while x < W + 20:
            w = 120 + (i * 37) % 80; h = 300 + (i * 91) % 300
            _bloco(c, x, CHAO_Y - h, w, h, C["pur2"]); _bloco(c, x, CHAO_Y - h, w, 8, C["pur"])
            for jy in range(int(h // 72)):
                for jx in range(int(w // 48)):
                    if (i + jx + jy) % 3:
                        _bloco(c, x + 16 + jx * 40, CHAO_Y - h + 32 + jy * 64, 16, 24, C["am"] if (i + jx * 2 + jy) % 4 else C["cy"])
            x += w + 8; i += 1
    else:
        for i, (x, w, h, cor) in enumerate(((10, 220, 560, C["pur"]), (300, 240, 640, C["pur2"]), (600, 220, 540, C["pur"]), (880, 220, 600, C["pur2"]))):
            _gabinete(c, x, CHAO_Y, w, h, cor, q, i)
    # piso xadrez em perspectiva (linhas convergindo para o centro do horizonte)
    _quad(c, [(-MARG, CHAO_Y), (W + MARG, CHAO_Y), (W + MARG, H + MARG), (-MARG, H + MARG)], C["pur2"])
    N = 9
    ys = [CHAO_Y + (H - CHAO_Y + MARG) * (r / N) ** 1.7 for r in range(N + 1)]
    for r in range(N):
        y0, y1 = ys[r], ys[r + 1]
        w0, w1 = 70 + (y0 - CHAO_Y) * 0.55, 70 + (y1 - CHAO_Y) * 0.55
        for k in range(-14, 15):
            if (k + r) % 2:
                _quad(c, [(540 + (k - 0.5) * w0, y0), (540 + (k + 0.5) * w0, y0), (540 + (k + 0.5) * w1, y1), (540 + (k - 0.5) * w1, y1)], C["pur"])
    _bloco(c, -MARG, CHAO_Y, SW, 8, C["cy"])                                                              # linha de neon na borda do piso
    # HUD
    _pxtxt(c, str(cena.get("placar", "SCORE 0420")).upper(), 70, 90, C["br"], 1)
    _pxtxt(c, str(cena.get("recorde", "HI 9999")).upper(), W - 70, 90, C["am"], 1, ancora="r")
    aviso = str(cena.get("aviso", "LEVEL UP")).upper()
    if aviso and int(t * 2.5) % 2 == 0:
        _pxtxt(c, aviso, 540, 220, C["vd"], 2, ancora="c")


def fundo(ctx, t, cena):
    lugar = (cena.get("lugar") or "fliperama")
    lugar = "cidade" if lugar in ("cidade", "rua", "noite") else "fliperama"
    _px(ctx, lambda c: _fundo_pix(c, t, cena, lugar))


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":     # tubo CRT: scanlines + vinheta azulada + leve faixa de brilho que desce (so no fundo: a Pipo fica com as cores dela)
        ctx.save(); ctx.rectangle(-MARG, -MARG, SW, SH); ctx.clip()
        for y in range(-MARG, H + MARG, 6):
            ctx.rectangle(-MARG, y, SW, 2)
        ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill()
        yb = (t * 260) % (H + 400) - 200
        g = cairo.LinearGradient(0, yb, 0, yb + 200); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(0.5, 1, 1, 1, 0.06); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.rectangle(-MARG, yb, SW, 200); ctx.set_source(g); ctx.fill(); ctx.restore()
        K.vinheta(ctx, 0.5, (0.0, 0.02, 0.12))
    elif camada == "primeiro_plano":   # barra de rodape de pixels: CREDIT e PRESS START piscando (na frente de tudo)
        def f(c):
            _bloco(c, -MARG, 1752, SW, 400, C["ink"]); _bloco(c, -MARG, 1752, SW, 8, C["cy"])
            _pxtxt(c, "CREDIT 01", 70, 1800, C["br"], 1)
            if int(t * 2) % 2 == 0:
                _pxtxt(c, "PRESS START", 540, 1860, C["am"], 1, ancora="c")
        _px(ctx, f, -MARG, 1720, SW, H + MARG - 1720)


# ---------------- objeto da previa: joystick de fliperama em pixel art (base, haste, bola vermelha e 2 botoes) pousado no piso, com sombra de contato
def joystick_pixel(ctx, st, t, pal, seed):
    def f(c):
        sx, sy = 150, 118
        for k in range(5):      # sombra de contato em pixels (elipse achatada)
            _bloco(c, -sx + 8 * k + 8, 100 + k * 0 + 6, 2 * sx - 16 * k - 16, 14 if k < 4 else 8, (0.05, 0.02, 0.12)) if k == 0 else None
        _bloco(c, -128, 104, 256, 16, (0.07, 0.03, 0.16))
        _quad(c, [(-136, 48), (136, 48), (150, 100), (-150, 100)], C["pur2"])                          # frente do painel
        _quad(c, [(-120, -8), (120, -8), (136, 48), (-136, 48)], C["ro"])                              # topo do painel
        _quad(c, [(-120, -8), (120, -8), (120, 0), (-120, 0)], hexc("#FF8FAA"))
        _bloco(c, -136, 96, 286, 8, C["ink"])
        _bloco(c, -80, -64, 16, 56, C["cz"]); _bloco(c, -96, -112, 48, 48, C["am"]); _bloco(c, -88, -120, 32, 8, C["am"]); _bloco(c, -88, -104, 16, 16, C["br"])   # haste e bola
        _bloco(c, 24, 8, 40, 24, C["cy"]); _bloco(c, 80, 8, 40, 24, C["vd"]); _bloco(c, 24, 4, 40, 4, C["br"]); _bloco(c, 80, 4, 40, 4, C["br"])
    ctx.save(); ctx.translate(0, 0)
    _px(ctx, f, -176, -136, 352, 270)
    ctx.restore()
    return {"corpo": (-150, -120, 150, 120)}


OBJETOS = {"joystick_pixel": joystick_pixel}
BASE_SOMBRA = {"joystick_pixel": (112, 160)}
