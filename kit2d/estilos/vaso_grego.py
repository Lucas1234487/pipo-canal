"""Estilo vaso_grego: terracota chapada, figuras negras com incisao, friso de grega (meandro) em cima e embaixo, colunas joni­cas.
Tudo em 2 cores (preto-engobe e terracota) + toques raros de branco/purpura. A Pipo e' o modelo de sempre, no chao, com elmo grego.
Lugares (cena["lugar"]): templo (padrao) | mar | olimpo."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, mix, escurece, clareia, elipse_sombra
from estilo import pts_elipse, path_suave

PRETO, TERRA, TERRA_ESC, BRANCO, PURP = "#1E1511", "#C8693A", "#A9522B", "#F1E3C8", "#7A2E4F"
PALETA = [PRETO, TERRA, TERRA_ESC, BRANCO, PURP, "#E08A55"]
FONTE = ("Cinzel", 700)
TRILHA = "procedural:ambiente_grego"
SFX = {"cerâmica": "procedural:click", "vento": "procedural:whoosh", "ding": "procedural:ding", "pop": "procedural:pop",
       "trovao": "procedural:thump", "tum": "procedural:tum", "riscar": "procedural:riscar", "ondas": "procedural:ondas"}
ACESSORIO_PIPO = "elmo_grego"
PREVIA = {"lugar": "templo", "objeto": {"tipo": "anfora", "x": 0.80, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["cerâmica", 0.3, 0.4], ["vento", 2.0, 0.3]]}


def _fill(ctx, cor, alpha=1.0):
    ctx.set_source_rgba(*hexc(cor), alpha); ctx.fill()


def _ret(ctx, x0, y0, x1, y1):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)


def meandro(ctx, x0, x1, y, h, cor=PRETO, lw=None):
    """Friso de grega (chave grega) em faixa de altura h, de x0 a x1."""
    lw = lw or h / 7
    u = h
    ctx.save(); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_SQUARE); ctx.set_line_join(cairo.LINE_JOIN_MITER)
    ctx.set_source_rgb(*hexc(cor))
    x = x0
    while x < x1:
        # uma volta da chave: espiral quadrada
        ctx.move_to(x, y + h); ctx.line_to(x, y); ctx.line_to(x + u, y); ctx.line_to(x + u, y + h * 0.66)
        ctx.line_to(x + u * 0.33, y + h * 0.66); ctx.line_to(x + u * 0.33, y + h * 0.33); ctx.line_to(x + u * 0.66, y + h * 0.33)
        ctx.stroke()
        ctx.move_to(x + u, y + h); ctx.line_to(x + u * 1.33, y + h); ctx.line_to(x + u * 1.33, y); ctx.stroke()
        x += u * 1.33
    ctx.restore()


def _faixa(ctx, y0, y1):
    """Faixa preta com friso de grega em terracota por cima, larga de lado a lado."""
    _ret(ctx, -MARG, y0, W + MARG, y1); _fill(ctx, PRETO)
    meandro(ctx, -MARG + 6, W + MARG, y0 + (y1 - y0) * 0.16, (y1 - y0) * 0.68, TERRA, lw=(y1 - y0) / 11)


def _coluna(ctx, x, base, topo, larg):
    """Coluna jonica: base, fuste com caneluras, capitel com duas volutas. Silhueta preta + incisao terracota."""
    fx0, fx1 = x - larg / 2, x + larg / 2
    ctx.save(); ctx.translate(10, 4); _ret(ctx, fx0 - 14, topo, fx1 + 14, base); _fill(ctx, "#000000", 0.18); ctx.restore()
    _ret(ctx, fx0 - 18, base - 30, fx1 + 18, base); _fill(ctx, PRETO)
    _ret(ctx, fx0 - 10, base - 52, fx1 + 10, base - 28); _fill(ctx, PRETO)
    _ret(ctx, fx0, topo + 60, fx1, base - 50); _fill(ctx, PRETO)
    ctx.set_source_rgb(*hexc(TERRA)); ctx.set_line_width(3)
    for k in range(1, 5):   # caneluras incisas
        xx = fx0 + larg * k / 5
        ctx.move_to(xx, topo + 76); ctx.line_to(xx, base - 62); ctx.stroke()
    _ret(ctx, fx0 - 24, topo + 40, fx1 + 24, topo + 62); _fill(ctx, PRETO)       # abaco
    _ret(ctx, fx0 - 34, topo + 12, fx1 + 34, topo + 40); _fill(ctx, PRETO)
    for s in (-1, 1):   # volutas
        cx = x + s * (larg / 2 + 22)
        ctx.arc(cx, topo + 40, 22, 0, math.tau); _fill(ctx, PRETO)
        ctx.arc(cx, topo + 40, 13, 0, math.tau); ctx.set_source_rgb(*hexc(TERRA)); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(fx0 - 34, topo + 12); ctx.line_to(fx1 + 34, topo + 12); ctx.set_source_rgb(*hexc(TERRA)); ctx.set_line_width(3); ctx.stroke()


def _cipreste(ctx, x, base, h):
    ctx.save(); ctx.translate(x, base)
    ctx.move_to(0, 0); ctx.curve_to(-h * 0.2, -h * 0.35, -h * 0.12, -h * 0.8, 0, -h); ctx.curve_to(h * 0.12, -h * 0.8, h * 0.2, -h * 0.35, 0, 0)
    _fill(ctx, PRETO)
    ctx.set_source_rgb(*hexc(TERRA)); ctx.set_line_width(3)
    for k in range(1, 6):
        ctx.move_to(0, -h * 0.15 * k); ctx.line_to(h * 0.05 * (1 if k % 2 else -1) * (6 - k) / 3, -h * 0.15 * k - h * 0.1); ctx.stroke()
    ctx.restore()


def _ondas(ctx, t, y, cor=PRETO):
    ctx.set_source_rgb(*hexc(cor)); ctx.set_line_width(5)
    for k in range(3):
        yy = y + k * 44
        ctx.move_to(-MARG, yy)
        for i in range(0, 30):
            x0 = -MARG + i * 60 + (t * 30 * (1 + k * 0.4)) % 60
            ctx.curve_to(x0 + 15, yy - 22, x0 + 45, yy - 22, x0 + 60, yy)
        ctx.stroke()


def fundo(ctx, t, cena):
    lugar = (cena.get("lugar") or "templo")
    if lugar in ("praia", "mar", "porto", "navio"):
        lugar = "mar"
    elif lugar in ("ceu", "montanha", "olimpo"):
        lugar = "olimpo"
    else:
        lugar = "templo"
    K.gradiente_v(ctx, -MARG, H + MARG, "#D2763F", "#BE5F32")
    # fundo todo e' o "campo" do vaso; borda pintada em volta
    ctx.save(); _ret(ctx, -MARG, -MARG, W + MARG, H + MARG); ctx.clip(); K.aplica_grao(ctx, 0.5); ctx.restore()
    _faixa(ctx, 0, 92)                                     # friso de cima
    ctx.save(); _ret(ctx, -MARG, 92, W + MARG, 112); _fill(ctx, PRETO); ctx.restore()
    if lugar == "templo":
        # frontao triangular do templo ao fundo + 3 colunas
        ctx.move_to(60, 330); ctx.line_to(540, 170); ctx.line_to(1020, 330); ctx.close_path(); _fill(ctx, PRETO)
        ctx.move_to(150, 318); ctx.line_to(540, 200); ctx.line_to(930, 318); ctx.close_path()
        ctx.set_source_rgb(*hexc(TERRA)); ctx.set_line_width(4); ctx.stroke()
        _ret(ctx, 40, 330, 1040, 372); _fill(ctx, PRETO)
        meandro(ctx, 48, 1030, 336, 30, TERRA, lw=4)
        for cx in (150, 540, 930):
            _coluna(ctx, cx, CHAO_Y, 372, 70)
        _cipreste(ctx, 340, CHAO_Y, 520); _cipreste(ctx, 760, CHAO_Y, 460)
    elif lugar == "mar":
        # sol redondo preto com raios incisos + mar de ondas em voluta
        ctx.arc(780, 420, 120, 0, math.tau); _fill(ctx, PRETO)
        ctx.set_source_rgb(*hexc(TERRA)); ctx.set_line_width(4)
        for i in range(14):
            a = i * math.tau / 14 + t * 0.05
            ctx.move_to(780 + math.cos(a) * 140, 420 + math.sin(a) * 140); ctx.line_to(780 + math.cos(a) * 190, 420 + math.sin(a) * 190); ctx.stroke()
        ctx.set_line_width(5); ctx.arc(780, 420, 96, 0, math.tau); ctx.stroke()
        _ondas(ctx, t, CHAO_Y - 150)
    else:
        # olimpo: nuvens de voluta e raios de Zeus
        for (x, y, s) in ((260, 380, 1.0), (760, 520, 0.8)):
            ctx.save(); ctx.translate(x + 20 * math.sin(t * 0.4 + x), y); ctx.scale(s, s)
            for (dx, dy, r) in ((-80, 10, 50), (-20, -20, 62), (50, 0, 54), (110, 14, 40)):
                ctx.arc(dx, dy, r, 0, math.tau); _fill(ctx, PRETO)
            ctx.set_source_rgb(*hexc(TERRA)); ctx.set_line_width(3)
            for (dx, dy, r) in ((-20, -20, 34), (50, 4, 30)):
                ctx.arc(dx, dy, r, math.pi * 0.2, math.pi * 1.6); ctx.stroke()
            ctx.restore()
        ctx.move_to(640, 150); ctx.line_to(590, 300); ctx.line_to(640, 300); ctx.line_to(570, 470); ctx.line_to(700, 290); ctx.line_to(650, 290); ctx.line_to(700, 150); ctx.close_path()
        _fill(ctx, PRETO)
        _coluna(ctx, 130, CHAO_Y, 420, 64); _coluna(ctx, 950, CHAO_Y, 420, 64)
    # chao: bloco preto com friso de grega em terracota (a "base" do vaso) e terra
    K.gradiente_v(ctx, CHAO_Y, H + MARG, "#B0562D", "#92431F")
    _ret(ctx, -MARG, CHAO_Y, W + MARG, CHAO_Y + 22); _fill(ctx, PRETO)
    for k in range(3):   # pedrinhas incisas no chao
        for i in range(7):
            x = (i * 167 + k * 90) % W; y = CHAO_Y + 70 + k * 120 + (i * 37) % 40
            ctx.arc(x, y, 5 + i % 3, 0, math.tau); _fill(ctx, PRETO, 0.55)
    _faixa(ctx, H - 104, H)                                # friso de baixo


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.28, (0.12, 0.04, 0.02))
    elif camada == "primeiro_plano":
        ctx.save(); _ret(ctx, -MARG, H - 130, W + MARG, H + MARG); ctx.clip(); K.vinheta(ctx, 0.2, (0.12, 0.04, 0.02)); ctx.restore()


# ---------------- objeto da previa: anfora grega (silhueta preta, friso de grega, figura incisa), apoiada no chao
def anfora(ctx, st, t, pal, seed):
    ctx.save()
    corpo = [(-60, -300), (-50, -250), (-130, -190), (-150, -100), (-110, -20), (-80, 0), (80, 0), (110, -20), (150, -100), (130, -190), (50, -250), (60, -300)]
    ctx.save(); ctx.translate(12, 6); path_suave(ctx, corpo, True); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.fill(); ctx.restore()
    for s in (-1, 1):   # alcas
        ctx.move_to(s * 52, -290); ctx.curve_to(s * 150, -300, s * 150, -210, s * 78, -226)
        ctx.set_source_rgb(*hexc(PRETO)); ctx.set_line_width(20); ctx.stroke()
    # gargalo + boca
    _ret(ctx, -78, -330, 78, -308); _fill(ctx, PRETO)
    path_suave(ctx, corpo, True); ctx.set_source_rgb(*hexc("#D98650")); ctx.fill_preserve(); ctx.set_source_rgb(*hexc(PRETO)); ctx.set_line_width(7); ctx.stroke()
    ctx.save(); path_suave(ctx, corpo, True); ctx.clip()
    ctx.rectangle(-170, -214, 340, 14); ctx.set_source_rgb(*hexc(PRETO)); ctx.fill()
    ctx.rectangle(-170, -46, 340, 14); ctx.fill()
    meandro(ctx, -170, 170, -178, 40, PRETO, lw=5)
    # cena: figura de perfil com lanca (silhueta preta com incisao)
    ctx.set_source_rgb(*hexc(PRETO))
    ctx.arc(-10, -138, 15, 0, math.tau); ctx.fill()                       # cabeca de perfil
    ctx.move_to(-10, -138); ctx.line_to(8, -132); ctx.line_to(-6, -128); ctx.fill()  # nariz
    ctx.move_to(-24, -122); ctx.line_to(10, -122); ctx.line_to(18, -66); ctx.line_to(-26, -66); ctx.close_path(); ctx.fill()  # tunica
    ctx.set_line_width(9); ctx.move_to(-10, -66); ctx.line_to(-14, -38); ctx.move_to(4, -66); ctx.line_to(14, -38); ctx.stroke()
    ctx.set_line_width(4); ctx.move_to(40, -150); ctx.line_to(40, -36); ctx.stroke()                         # lanca
    ctx.move_to(40, -160); ctx.line_to(34, -146); ctx.line_to(46, -146); ctx.close_path(); ctx.fill()
    ctx.set_source_rgb(*hexc(TERRA)); ctx.set_line_width(2.4)                                               # incisao
    ctx.move_to(-20, -112); ctx.line_to(8, -112); ctx.move_to(-22, -98); ctx.line_to(12, -98); ctx.move_to(-12, -140); ctx.line_to(-4, -140); ctx.stroke()
    ctx.restore()
    ctx.restore()
    return {"corpo": (-160, -335, 160, 0)}


OBJETOS = {"anfora": anfora}
BASE_SOMBRA = {"anfora": (0, 150)}
