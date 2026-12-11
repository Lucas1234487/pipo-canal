"""Estilo mapa_antigo: pergaminho envelhecido (sepia, manchas, dobras, bordas queimadas), mar em tracejado de tinta, ilhas, montanhas, rosa dos ventos,
monstro marinho na margem, rota pontilhada que se desenha com um barquinho navegando e o X do destino. A Pipo (mesmo modelo de sempre, com tricornio de pirata)
fica em pe na ilha da parte de baixo do mapa, com sombra no chao de areia; o bau do tesouro fica apoiado na areia.
cena: "lugar": mar (padrao) | terra ; "rota": [[x, y], ...] em fracao da tela (opcional) ; "rota_t": quando a rota comeca (padrao 0.4) ; "rota_dur" (padrao 2.8 s)."""
import math, random
import cairo
import numpy as np
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, mix, escurece, clareia
from estilo import texto, pts_elipse, path_suave, clamp, ease_out_back
from estilos import mapa_ata as AT           # ilha 'Ata (H 11/12)
from estilos import mapa_lugares as ML      # sala (mesa de cartografo) | quadro (mapa da viagem) | livraria | escritorio (H 07/12, Voynich)

PALETA = ["#E8D3A0", "#C9A468", "#3B2A1A", "#B5452B", "#7C9A8E", "#D8C48A", "#6B4A2B", "#2A1A0D"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_aventura"
SFX = {"tinta": "procedural:riscar", "mar": "procedural:ondas", "madeira": "assets/sfx/100-cc0-sfx-2/sfx100v2_wood_hit_01.ogg", "rangido": "procedural:rangido",
       "pergaminho": "procedural:folha", "tesouro": "procedural:ding", "x": "procedural:thump", "monstro": "assets/sfx/cc0-deep-monster-roar/monster_roar.wav"}
ACESSORIO_PIPO = "chapeu_pirata"
PREVIA = {"lugar": "mar", "objeto": {"tipo": "mapa_bau", "x": 0.77, "y": 0.80, "escala": 1.0}, "pipo": {"x": 0.36, "y": 0.50, "escala": 0.9}, "cena": {"rota_dur": 1.6},
          "sfx": [["tinta", 0.4, 0.35], ["mar", 0.0, 0.3], ["x", 2.9, 0.4]]}
TINTA = hexc("#3B2A1A")
ROTA_PADRAO = [(0.12, 0.50), (0.28, 0.40), (0.45, 0.46), (0.58, 0.32), (0.72, 0.26), (0.80, 0.40)]
_c = {}


def _pergaminho():
    if "p" in _c:
        return _c["p"][0]
    r = np.random.default_rng(5)
    w, h = 540, 960                       # meia resolucao, esticada 2x (mancha suave)
    y, x = np.mgrid[0:h, 0:w]
    base = np.zeros((h, w, 3)) + np.array([232, 211, 160])
    g = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h * 0.45) / (h / 2)) ** 2)
    base *= (1 - 0.22 * np.clip(g - 0.35, 0, 1.2))[..., None]
    for _ in range(26):                   # manchas de umidade/cafe
        cx, cy, rr = r.uniform(0, w), r.uniform(0, h), r.uniform(25, 90)
        d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / rr
        m = np.clip(1 - d, 0, 1) ** 1.5 * r.uniform(0.05, 0.18)
        ring = np.exp(-((d - 0.95) ** 2) / 0.01) * r.uniform(0.04, 0.12)
        base -= (m + ring)[..., None] * np.array([70, 100, 150])
    base += r.normal(0, 4, (h, w, 1))
    img = np.clip(base, 0, 255)
    buf = np.zeros((h, w, 4), np.uint8); buf[..., 0], buf[..., 1], buf[..., 2], buf[..., 3] = img[..., 2], img[..., 1], img[..., 0], 255
    dados = bytearray(buf.tobytes())
    surf = cairo.ImageSurface.create_for_data(dados, cairo.FORMAT_ARGB32, w, h, w * 4)
    _c["p"] = (surf, dados)
    return surf


def _tinta(ctx, pts, lw=3.5, alpha=0.9, fecha=False, suave=True):
    if suave:
        path_suave(ctx, pts, fecha)
    else:
        ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        if fecha:
            ctx.close_path()
    ctx.set_source_rgba(*TINTA, alpha); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()


def _ilha(ctx, cx, cy, rx, ry, seed, cor="#D8C48A"):
    r = random.Random(seed)
    pts = [(cx + math.cos(a) * rx * r.uniform(0.75, 1.15), cy + math.sin(a) * ry * r.uniform(0.7, 1.15)) for a in [i * math.tau / 11 for i in range(11)]]
    K.sombra_projetada(ctx, pts, (4, 5), 0.18, passos=2)
    path_suave(ctx, pts, True); ctx.set_source_rgba(*hexc(cor), 0.95); ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.9); ctx.set_line_width(3.5); ctx.stroke()
    for k in (1.18, 1.38):   # contorno de ondas em volta (hachura de costa)
        path_suave(ctx, [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in pts], True); ctx.set_source_rgba(*TINTA, 0.28); ctx.set_line_width(2); ctx.stroke()
    for i in range(3):       # montanhinhas e arvores
        mx, my = cx + r.uniform(-rx * .4, rx * .4), cy + r.uniform(-ry * .3, ry * .3)
        _tinta(ctx, [(mx - 20, my + 12), (mx, my - 22), (mx + 20, my + 12)], 3, 0.85, suave=False)
        _tinta(ctx, [(mx - 8, my - 4), (mx + 4, my + 8)], 2, 0.5, suave=False)


def _rosa(ctx, x, y, R, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(2) * math.sin(t * 0.5))
    for i in range(16):      # 16 pontas (cartas portulanas): 4 grandes, 4 medias, 8 pequenas
        a = i * math.tau / 16 - math.pi / 2
        L = R if i % 4 == 0 else (R * 0.7 if i % 2 == 0 else R * 0.45)
        w = 0.12 if i % 4 == 0 else 0.09
        pts = [(0, 0), (math.cos(a - w) * L * 0.35, math.sin(a - w) * L * 0.35), (math.cos(a) * L, math.sin(a) * L), (math.cos(a + w) * L * 0.35, math.sin(a + w) * L * 0.35)]
        ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path()
        ctx.set_source_rgba(*(hexc("#B5452B") if i % 4 == 0 else hexc("#E8D3A0")), 0.95); ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.9); ctx.set_line_width(2.5); ctx.stroke()
    ctx.arc(0, 0, R * 0.52, 0, math.tau); ctx.set_source_rgba(*TINTA, 0.8); ctx.set_line_width(2.5); ctx.stroke()
    ctx.arc(0, 0, R * 0.58, 0, math.tau); ctx.set_line_width(1.5); ctx.stroke()
    texto(ctx, "N", 0, -R - 34, 44, cor=hexc("#3B2A1A"), contorno=None, sombra=False)
    ctx.restore()


def _monstro(ctx, x, y, t, s=1.0):
    """Monstro marinho de mapa antigo: cabeca de serpente, dois arcos do dorso e tentaculos ondulando."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for i, dx in enumerate((-90, 0, 90)):    # arcos do dorso saindo da agua
        _tinta(ctx, [(dx - 34, 20), (dx - 20, -24 + 4 * math.sin(t * 1.5 + i)), (dx + 20, -24 + 4 * math.sin(t * 1.5 + i)), (dx + 34, 20)], 4)
        _tinta(ctx, [(dx - 22, 6), (dx, -10), (dx + 22, 6)], 2, 0.5)
    pescoco = [(-150, 20), (-176, -40), (-168, -120), (-132, -160 + 6 * math.sin(t * 2))]
    _tinta(ctx, pescoco, 6)
    hx, hy = pescoco[-1]
    ctx.save(); ctx.translate(hx, hy); path_suave(ctx, [(-34, 10), (-30, -14), (4, -22), (40, -6), (36, 12), (6, 18)], True)
    ctx.set_source_rgba(*hexc("#7C9A8E"), 0.9); ctx.fill_preserve(); ctx.set_source_rgba(*TINTA, 0.95); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(2, -8, 5, 0, math.tau); ctx.set_source_rgba(*TINTA, 1); ctx.fill(); _tinta(ctx, [(-34, 6), (-52, 2), (-40, 12)], 3, 0.9); ctx.restore()
    for k in range(3):                       # tentaculos
        tx = 120 + k * 36
        _tinta(ctx, [(tx, 20), (tx + 18 * math.sin(t * 2 + k), -30), (tx - 10 + 22 * math.sin(t * 2 + k + 1), -78), (tx + 14, -110 + 10 * math.sin(t * 2 + k))], 4)
    for i in range(3):
        _tinta(ctx, [(-220 + i * 150, 40), (-190 + i * 150, 34), (-160 + i * 150, 40)], 2.5, 0.55)    # ondinhas
    ctx.restore()


def _barco(ctx, x, y, ang, t):
    """Galeao pequeno (casco, mastro, vela quadrada, bandeira) navegando; origem na linha d'agua."""
    ctx.save(); ctx.translate(x, y + 2 * math.sin(t * 3)); ctx.rotate(math.radians(4) * math.sin(t * 2.2))
    K.elipse_sombra(ctx, 4, 12, 62, 8, 0.28)
    casco = [(-58, -16), (58, -22), (44, 14), (-40, 14)]
    path_suave(ctx, casco, True); ctx.set_source_rgb(*hexc("#7A4B26")); ctx.fill_preserve(); ctx.set_source_rgb(*TINTA); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(0, -18); ctx.line_to(0, -118); ctx.set_source_rgb(*TINTA); ctx.set_line_width(5); ctx.stroke()
    vela = [(-40, -108), (40, -108), (44 + 6 * math.sin(t * 2), -44), (-44, -44)]
    path_suave(ctx, vela, True); ctx.set_source_rgb(*hexc("#F4EBD0")); ctx.fill_preserve(); ctx.set_source_rgb(*TINTA); ctx.set_line_width(3.5); ctx.stroke()
    _tinta(ctx, [(-20, -100), (0, -52), (20, -100)], 2.5, 0.7, suave=False)
    ctx.move_to(0, -118); ctx.line_to(26, -112 + 3 * math.sin(t * 5)); ctx.line_to(0, -104); ctx.close_path(); ctx.set_source_rgb(*hexc("#B5452B")); ctx.fill()
    for k in (-1, 1):
        _tinta(ctx, [(k * 66, 18), (k * 80, 12), (k * 96, 18)], 2.5, 0.5)
    ctx.restore()


def _x(ctx, x, y, k):
    if k <= 0:
        return
    s = 38 * ease_out_back(clamp(k), 2.0)
    ctx.set_source_rgb(*hexc("#B5452B")); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - s, y - s); ctx.line_to(x + s, y + s); ctx.move_to(x + s, y - s); ctx.line_to(x - s, y + s); ctx.stroke()


def fundo(ctx, t, cena):
    lugar = cena.get("lugar") or "mar"
    if AT.nosso(lugar):
        return AT.fundo(ctx, t, cena)
    if ML.tipo(lugar):
        return ML.fundo(ctx, t, cena)
    ctx.save(); ctx.translate(-MARG, -MARG); ctx.scale((W + 2 * MARG) / 540, (H + 2 * MARG) / 960); ctx.set_source_surface(_pergaminho(), 0, 0); ctx.paint(); ctx.restore()
    # mar (tracejado de ondas) acima da areia; "terra" troca o mar por relevo de mapa
    r = random.Random(9)
    if lugar != "terra":
        for j in range(26):
            y = 90 + j * 40
            if y > CHAO_Y - 30:
                break
            for i in range(10):
                x = (i * 130 + (j % 2) * 65 + r.uniform(-20, 20)) % W
                ox = 6 * math.sin(t * 0.8 + i + j)
                _tinta(ctx, [(x - 26 + ox, y), (x - 10 + ox, y - 8), (x + 10 + ox, y + 6), (x + 26 + ox, y - 2)], 2.2, 0.32)
        _ilha(ctx, 250, 300, 90, 60, 1); _ilha(ctx, 560, 560, 70, 46, 2); _ilha(ctx, 880, 470, 100, 62, 3)
        _monstro(ctx, 830, 800, t, 0.8)
    else:
        for i in range(34):
            x, y = r.uniform(60, W - 60), r.uniform(120, CHAO_Y - 80)
            _tinta(ctx, [(x - 22, y + 12), (x, y - 22), (x + 22, y + 12)], 3, 0.7, suave=False)
        _tinta(ctx, [(80, 300), (300, 380), (460, 560), (700, 640), (1000, 800)], 5, 0.5)    # rio
    _rosa(ctx, 850, 250, 130, t)
    # rota pontilhada + barquinho + X
    pts = [(fx * W, fy * (CHAO_Y - 60) + 70) for fx, fy in cena.get("rota", ROTA_PADRAO)]
    t0, dur = cena.get("rota_t", 0.4), cena.get("rota_dur", 2.8)
    u = clamp((t - t0) / dur)
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]; tot = sum(seg); alvo = u * tot
    desenhado = [pts[0]]; acc = 0; cabeca = pts[0]; ang = 0
    for i, s in enumerate(seg):
        if acc + s <= alvo:
            desenhado.append(pts[i + 1]); acc += s; cabeca = pts[i + 1]
        else:
            f = (alvo - acc) / s; cabeca = (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f); desenhado.append(cabeca); break
    if len(desenhado) > 1:
        ctx.save(); ctx.set_dash([1, 18]); path_suave(ctx, desenhado, False); ctx.set_source_rgba(*hexc("#B5452B"), 0.95); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.restore()
    _x(ctx, pts[-1][0], pts[-1][1], (u - 0.97) / 0.03 if u > 0.97 else 0)
    if 0 < u < 1 or True:
        _barco(ctx, cabeca[0], cabeca[1], ang, t)
    # costa: areia da ilha onde a Pipo pisa (apoio), com contorno de tinta e hachura
    costa = [(-MARG, CHAO_Y + 4)] + [(x, CHAO_Y + 4 + 14 * math.sin(x / 90 + 1) + 6 * math.sin(x / 31)) for x in range(-200, W + 300, 60)] + [(W + MARG, CHAO_Y + 4), (W + MARG, H + MARG), (-MARG, H + MARG)]
    K.sombra_projetada(ctx, costa, (0, -8), 0.18, passos=2, suave=False)
    path_suave(ctx, costa[1:-3], False)
    ctx.line_to(W + MARG, H + MARG); ctx.line_to(-MARG, H + MARG); ctx.close_path()
    ctx.set_source_rgb(*hexc("#E0CB93")); ctx.fill()
    ctx.save(); ctx.rectangle(-MARG, CHAO_Y, W + 2 * MARG, H); ctx.clip(); K.aplica_grao(ctx, 0.5)
    for k in range(420):   # pontilhado de areia
        ctx.arc(r.uniform(0, W), r.uniform(CHAO_Y + 25, H), r.uniform(1, 2.4), 0, math.tau); ctx.set_source_rgba(*TINTA, 0.22); ctx.fill()
    ctx.restore()
    for kk, a in ((0, 0.9), (14, 0.32), (28, 0.18)):   # linha da costa + ondas
        path_suave(ctx, [(p[0], p[1] - kk) for p in costa[1:-3]], False); ctx.set_source_rgba(*TINTA, a); ctx.set_line_width(4 if kk == 0 else 2.2); ctx.stroke()
    for i in range(5):     # tufos de mato (tinta) no chao
        x = 90 + i * 210; y = CHAO_Y + 90 + (i * 47) % 120
        for d in (-12, 0, 12):
            _tinta(ctx, [(x + d, y), (x + d * 1.6, y - 22 - abs(d))], 3, 0.8, suave=False)


def pos_camada(ctx, t, camada, cena=None):
    if AT.nosso((cena or {}).get("lugar")):
        return AT.pos_camada(ctx, t, camada, cena)
    if ML.tipo((cena or {}).get("lugar")):
        return ML.pos_camada(ctx, t, camada, cena)
    if camada == "fundo":
        # bordas queimadas: moldura irregular escura + vinheta marrom
        r = random.Random(4)
        for (x0, y0, x1, y1, ny) in ((-MARG, -MARG, W + MARG, 0, 1), (-MARG, H, W + MARG, H + MARG, -1), (-MARG, -MARG, 0, H + MARG, 2), (W, -MARG, W + MARG, H + MARG, -2)):
            pass
        K.vinheta(ctx, 0.55, (0.17, 0.09, 0.03))
        for lado in range(4):
            pts = []
            n = 28
            for i in range(n + 1):
                f = i / n; d = 26 + 22 * math.sin(f * 17 + lado) + r.uniform(0, 14)
                pts.append([(f * W, d), (f * W, H - d), (d, f * H), (W - d, f * H)][lado])
            ext = [(pts[0][0] if lado < 2 else (-MARG if lado == 2 else W + MARG), -MARG if lado == 0 else (H + MARG if lado == 1 else pts[0][1]))]
            ext2 = [(pts[-1][0] if lado < 2 else (-MARG if lado == 2 else W + MARG), -MARG if lado == 0 else (H + MARG if lado == 1 else pts[-1][1]))]
            ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]
            ctx.line_to(*ext2[0]); ctx.line_to(*ext[0]); ctx.close_path(); ctx.set_source_rgba(0.16, 0.09, 0.04, 0.88); ctx.fill()
    elif camada == "primeiro_plano":    # duna de areia na frente com contorno de tinta (o bau fica apoiado nela)
        topo = H * 0.745
        pts = [(x, topo + 12 * math.sin(x / 120) + 5 * math.sin(x / 40)) for x in range(-300, W + 360, 60)]
        pol = [(pts[0][0], H + MARG)] + pts + [(pts[-1][0], H + MARG)]
        K.sombra_projetada(ctx, pol, (0, -6), 0.2, passos=2, suave=False)
        path_suave(ctx, pts, False); ctx.line_to(W + MARG, H + MARG); ctx.line_to(-MARG, H + MARG); ctx.close_path(); ctx.set_source_rgb(*hexc("#D6BF84")); ctx.fill()
        ctx.save(); ctx.rectangle(-MARG, topo, W + 2 * MARG, H); ctx.clip(); K.aplica_grao(ctx, 0.5)
        r = random.Random(12)
        for k in range(300):
            ctx.arc(r.uniform(0, W), r.uniform(topo + 10, H), r.uniform(1, 2.4), 0, math.tau); ctx.set_source_rgba(*TINTA, 0.2); ctx.fill()
        ctx.restore()
        path_suave(ctx, pts, False); ctx.set_source_rgba(*TINTA, 0.85); ctx.set_line_width(4); ctx.stroke()
        K.vinheta(ctx, 0.3, (0.17, 0.09, 0.03))


def mapa_bau(ctx, st, t, pal, seed):
    """Bau de tesouro fechado (madeira, cintas de ferro, fechadura e brilho de ouro), apoiado na areia (origem = base)."""
    madeira, ferro, ouro = hexc("#8A5530"), hexc("#4A4650"), hexc("#E2B13C")
    corpo = [(-120, 0), (-120, -110), (120, -110), (120, 0)]
    tampa = [(-124, -110), (-110, -170), (-50, -196), (50, -196), (110, -170), (124, -110)]
    for pts in (corpo, tampa):
        K.papel(ctx, pts, madeira, seed, off=(9, 8), alpha=0.3, amp=0, suave=False, grao=0.4)
    for x in (-84, 0, 84):           # tabuas
        ctx.move_to(x, -108); ctx.line_to(x, 0); ctx.set_source_rgba(*TINTA, 0.45); ctx.set_line_width(2.5); ctx.stroke()
    for x in (-96, 96):              # cintas de ferro
        K.papel(ctx, [(x - 10, 0), (x - 10, -170), (x + 10, -170), (x + 10, 0)], ferro, seed + 1, off=(2, 2), alpha=0.2, amp=0, suave=False, borda=False)
    K.papel(ctx, [(-124, -116), (124, -116), (124, -104), (-124, -104)], ferro, seed + 2, off=(2, 3), alpha=0.25, amp=0, suave=False, borda=False)
    K.papel(ctx, [(-18, -128), (18, -128), (18, -84), (-18, -84)], ouro, seed + 3, off=(2, 3), alpha=0.25, amp=0, suave=False)   # fechadura
    ctx.arc(0, -108, 5, 0, math.tau); ctx.set_source_rgb(*TINTA); ctx.fill()
    a = 0.5 + 0.5 * math.sin(t * 4)      # brilho de ouro
    ctx.save(); ctx.translate(86, -150); ctx.set_source_rgba(1, 0.95, 0.6, 0.35 + 0.4 * a)
    for ang in (0, math.pi / 2):
        ctx.save(); ctx.rotate(ang); ctx.move_to(-16, 0); ctx.line_to(0, -3); ctx.line_to(16, 0); ctx.line_to(0, 3); ctx.close_path(); ctx.fill(); ctx.restore()
    ctx.restore()
    return {"corpo": (-130, -200, 130, 0)}


OBJETOS = {"mapa_bau": mapa_bau}
BASE_SOMBRA = {"mapa_bau": (0, 140)}
OBJETOS.update(ML.OBJETOS)
OBJETOS.update(AT.OBJETOS)
BASE_SOMBRA.update(ML.BASE_SOMBRA)
