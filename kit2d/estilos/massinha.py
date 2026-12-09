"""Estilo massinha: stop-motion de massinha sobre cenario de feltro. Formas arredondadas com gradiente de volume, brilho (highlight) e marcas de dedo,
contorno mais escuro da propria cor; o cenario "ferve" a 12 quadros/s (a massa treme e pula de proposito, como animacao feita de dois em dois quadros);
feltro com fibras no ceu e no chao. A Pipo e' o modelo de sempre, de pe na mesa de feltro (sombra de contato), com chapeu de festa de massinha.
Lugares (cena["lugar"]): campo (padrao: morros, sol e nuvens de massa) | noite (lua e estrelas de massa) | cidade (casinhas de massa)."""
import math, random
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, escurece, clareia
from estilo import pts_elipse, path_suave

PALETA = ["#8EC9E8", "#6FB25E", "#F2B134", "#E4572E", "#F4F0E6", "#7B5EA7", "#F28DB2", "#4A9BD9"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_massinha"
SFX = {"pop": "procedural:pop", "squish": "procedural:squish", "boing": "procedural:boing", "tum": "procedural:tum", "click": "procedural:click",
       "pagina": "procedural:pagina_pop", "revela": "procedural:whoosh"}
ACESSORIO_PIPO = "chapeu_massinha"
PREVIA = {"lugar": "campo", "objeto": {"tipo": "boneco_massinha", "x": 0.78, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["squish", 0.3, 0.5], ["pop", 1.8, 0.5]]}
FPS_MASSA = 12


def _q(t):
    return int(math.floor(t * FPS_MASSA))


def _ferve(pts, q, seed, amp=3.0):
    r = random.Random(seed * 977 + q * 7919)
    return [(x + r.uniform(-amp, amp), y + r.uniform(-amp, amp)) for x, y in pts]


def massa(ctx, pts, cor, seed=1, q=0, amp=2.5, off=(10, 14), alpha=0.32, dedos=3, brilho=True):
    """Peca de massinha: sombra, cor com volume (luz de cima-esquerda), brilho, marcas de dedo e contorno escuro. pts em curva suave fechada."""
    cor = hexc(cor) if isinstance(cor, str) else cor
    p = _ferve(pts, q, seed, amp) if amp else pts
    K.sombra_projetada(ctx, p, off, alpha)
    xs, ys = [a for a, _ in p], [b for _, b in p]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; rr = max(x1 - x0, y1 - y0) / 2
    ctx.save(); path_suave(ctx, p, True); ctx.set_source_rgb(*cor); ctx.fill_preserve(); ctx.clip()
    g = cairo.RadialGradient(cx - rr * 0.35, cy - rr * 0.4, rr * 0.05, cx, cy, rr * 1.1)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.28); g.add_color_stop_rgba(0.45, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0.1, 0.03, 0.08, 0.36)
    ctx.set_source(g); ctx.paint()
    r = random.Random(seed * 31)
    for _ in range(dedos):    # marcas de dedo: arcos concentricos curtos
        fx, fy = r.uniform(x0 + (x1 - x0) * .2, x1 - (x1 - x0) * .2), r.uniform(y0 + (y1 - y0) * .25, y1 - (y1 - y0) * .2); a0 = r.uniform(0, math.tau)
        for k in range(3):
            ctx.arc(fx, fy, 6 + k * 5, a0, a0 + 2.4); ctx.set_source_rgba(*escurece(cor, 0.35), 0.35); ctx.set_line_width(1.8); ctx.stroke()
    ctx.restore()
    if brilho:
        ctx.save(); ctx.translate(cx - rr * 0.38, cy - rr * 0.42); ctx.rotate(-0.6); ctx.scale(1, 0.5)
        ctx.arc(0, 0, max(8, rr * 0.2), 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.38); ctx.fill(); ctx.restore()
    path_suave(ctx, p, True); ctx.set_source_rgba(*escurece(cor, 0.4), 0.9); ctx.set_line_width(3.5); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    return p


def feltro(ctx, cor_a, cor_b, y0, y1, forca=1.6):
    """Faixa de feltro: cor com gradiente leve + fibras (grao forte)."""
    K.gradiente_v(ctx, y0, y1, cor_a, cor_b)
    ctx.save(); ctx.rectangle(-MARG, y0, W + 2 * MARG, y1 - y0); ctx.clip(); K.aplica_grao(ctx, forca, tom="feltro"); ctx.restore()


def _blob(cx, cy, rx, ry, n=14, irreg=0.07, seed=1):
    r = random.Random(seed)
    return [(cx + math.cos(i * math.tau / n) * rx * (1 + r.uniform(-irreg, irreg)), cy + math.sin(i * math.tau / n) * ry * (1 + r.uniform(-irreg, irreg))) for i in range(n)]


def _capsula(x0, y0, x1, y1, w):
    a = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(a) * w / 2, math.cos(a) * w / 2; ex, ey = math.cos(a) * w / 2, math.sin(a) * w / 2
    return [(x0 - ex, y0 - ey), (x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 + ex, y1 + ey), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)]


def fundo(ctx, t, cena):
    lugar = (cena.get("lugar") or "campo"); q = _q(t)
    if MT.tipo(lugar):          # trigo (H 09/12, Guerra dos Emus): massinha_trigo.py
        return MT.FUNDOS["trigo"][0](ctx, t, cena)
    lugar = lugar if lugar in ("noite", "cidade") else "campo"
    ceu = {"noite": ("#2E3A78", "#3E4C94"), "cidade": ("#8EC9E8", "#B9E0F0")}.get(lugar, ("#7FC4E6", "#A9DCEF"))
    feltro(ctx, ceu[0], ceu[1], -MARG, CHAO_Y)
    if lugar == "noite":
        for i, (x, y) in enumerate(((140, 220), (420, 330), (700, 170), (930, 420), (250, 520), (820, 640))):
            s = 20 + (i % 3) * 6
            massa(ctx, [(x + math.cos(a * math.pi / 4 - math.pi / 2) * (s if a % 2 == 0 else s * 0.45), y + math.sin(a * math.pi / 4 - math.pi / 2) * (s if a % 2 == 0 else s * 0.45)) for a in range(8)],
                  "#F6E27A", 40 + i, q, amp=1.8, off=(4, 6), dedos=0, brilho=False)
        massa(ctx, _blob(820, 300, 100, 100, seed=3), "#F4F0E6", 5, q, dedos=4)
    else:
        for i in range(10):    # raios do sol: tirinhas de massa
            a = i * math.tau / 10 + 0.2
            massa(ctx, _capsula(820 + math.cos(a) * 125, 320 + math.sin(a) * 125, 820 + math.cos(a) * 190, 320 + math.sin(a) * 190, 30), "#F2B134", 60 + i, q, amp=1.5, off=(5, 7), dedos=0, brilho=False)
        massa(ctx, _blob(820, 320, 105, 105, seed=2), "#F7C948", 2, q, dedos=4)
        for i, (x, y, s) in enumerate(((220, 280, 1.0), (560, 470, 0.75))):
            x = (x + 30 * math.floor(t * 2) / 2) % (W + 400) - 200
            for dx, dy, rx, ry in ((-70, 14, 70, 48), (0, -16, 80, 62), (74, 16, 66, 46)):
                massa(ctx, _blob(x + dx * s, y + dy * s, rx * s, ry * s, seed=10 + i), "#F4F0E6", 11 + i, q, amp=1.6, off=(6, 9), dedos=2)
    if lugar == "cidade":
        for i, (x, w, h, c) in enumerate(((60, 230, 330, "#E4572E"), (330, 260, 440, "#7B5EA7"), (640, 230, 360, "#F28DB2"), (900, 210, 300, "#4A9BD9"))):
            b = CHAO_Y - 20
            massa(ctx, [(x, b), (x, b - h + 30), (x + w / 2, b - h - 26), (x + w, b - h + 30), (x + w, b)], c, 70 + i, q, amp=2.2, off=(8, 10), dedos=3)
            for jy in range(int(h // 110)):
                for jx in range(max(1, int(w // 100))):
                    massa(ctx, _blob(x + 52 + jx * 88, b - h + 90 + jy * 100, 24, 28, 10, seed=90 + jx), "#FFE9A8", 100 + i + jx + jy, q, amp=1.2, off=(2, 3), dedos=0, brilho=False)
    else:
        massa(ctx, [(-MARG, CHAO_Y + 40), (-MARG, CHAO_Y - 150), (160, CHAO_Y - 280), (480, CHAO_Y - 130), (760, CHAO_Y - 240), (W + MARG, CHAO_Y - 110), (W + MARG, CHAO_Y + 40)],
              "#8CCB6F" if lugar == "campo" else "#3C5A9A", 20, q, amp=3, off=(0, -8), dedos=5, brilho=False)
        massa(ctx, [(-MARG, CHAO_Y + 40), (-MARG, CHAO_Y - 70), (300, CHAO_Y - 150), (700, CHAO_Y - 60), (W + MARG, CHAO_Y - 130), (W + MARG, CHAO_Y + 40)],
              "#6FB25E" if lugar == "campo" else "#2F4A82", 21, q, amp=3, off=(0, -8), dedos=4, brilho=False)
    # mesa de feltro (chao): faixa com borda de massa de tira
    feltro(ctx, "#5FA856" if lugar != "noite" else "#2B3D70", "#4B9446" if lugar != "noite" else "#1E2C58", CHAO_Y, H + MARG, 1.9)
    ctx.rectangle(-MARG, CHAO_Y, W + 2 * MARG, 6); ctx.set_source_rgba(0.1, 0.2, 0.08, 0.35); ctx.fill()
    if lugar != "noite":     # florzinhas de massa no chao (atras da Pipo)
        for i, x in enumerate((90, 330, 600, 930)):
            y = CHAO_Y + 60 + (i * 47) % 70
            massa(ctx, _capsula(x, y, x, y - 70, 12), "#3F8F3A", 120 + i, q, amp=1.0, off=(4, 5), dedos=0, brilho=False)
            for a in range(5):
                massa(ctx, _blob(x + math.cos(a * 1.2566) * 20, y - 78 + math.sin(a * 1.2566) * 20, 16, 16, 9, seed=130 + a), ["#E4572E", "#F28DB2", "#F4F0E6"][i % 3], 140 + a + i, q, amp=1.0, off=(2, 3), dedos=0, brilho=False)
            massa(ctx, _blob(x, y - 78, 12, 12, 9, seed=150), "#F7C948", 160 + i, q, amp=0.8, off=(1, 2), dedos=0, brilho=False)


def pos_camada(ctx, t, camada, cena=None):
    if MT.tipo((cena or {}).get("lugar")):
        return MT.FUNDOS["trigo"][1](ctx, t, camada, cena)
    if camada == "fundo":
        K.vinheta(ctx, 0.26, (0.05, 0.05, 0.1))
    elif camada == "primeiro_plano":    # fileira de bolinhas de massa verde na frente (tapa o pe de quem esta atras e da profundidade)
        q = _q(t); topo = H * 0.90
        pts = [(-MARG, H + MARG), (-MARG, topo + 30)]
        for i in range(12):
            x = -MARG + i * 150; pts += [(x + 20, topo - 10 - (i % 3) * 8), (x + 75, topo - 34 - (i % 2) * 12), (x + 130, topo - 6)]
        pts += [(W + MARG, topo + 30), (W + MARG, H + MARG)]
        massa(ctx, pts, "#4F9E48", 33, q, amp=2, off=(0, -10), alpha=0.3, dedos=6, brilho=False)


# ---------------- objeto da previa: boneco de massinha (bolota laranja com olhos de plastico e bracinho), assentado na mesa de feltro com sombra de contato
def boneco_massinha(ctx, st, t, pal, seed):
    q = _q(t)
    ctx.save(); ctx.translate(0, 110)
    K.elipse_sombra(ctx, 6, 6, 120, 18, 0.5)
    sq = 1 + 0.04 * (1 if q % 2 == 0 else -1)           # "respira" em passos de 12 quadros/s
    ctx.save(); ctx.scale(1 / sq, sq)
    massa(ctx, _blob(0, -92, 92, 98, 16, 0.05, seed=7), "#E4572E", 7, q, amp=1.6, off=(9, 12), dedos=4)
    massa(ctx, _capsula(80, -84, 138, -126, 28), "#E4572E", 8, q, amp=1.0, off=(5, 6), dedos=1, brilho=False)       # bracinho
    massa(ctx, _blob(-38, -112, 14, 12, 8, seed=2), "#F7C948", 12, q, amp=0.8, off=(2, 3), dedos=0, brilho=False)       # chifrinho de massa
    ctx.restore()
    for ex in (-30, 30):     # olhos de plastico (googly): branco com pupila que escorrega
        ctx.arc(ex, -112 + (3 if q % 2 else 0), 24, 0, math.tau); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgba(0.1, 0.05, 0.08, 0.9); ctx.set_line_width(3); ctx.stroke()
        ctx.arc(ex + (5 if ex > 0 else -4), -104 + (3 if q % 2 else 0), 10, 0, math.tau); ctx.set_source_rgb(0.08, 0.04, 0.08); ctx.fill()
    ctx.move_to(-24, -64); ctx.curve_to(-8, -48, 12, -48, 28, -66); ctx.set_source_rgba(0.35, 0.08, 0.05, 0.95); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    return {"corpo": (-110, -210, 140, 115)}


OBJETOS = {"boneco_massinha": boneco_massinha}
BASE_SOMBRA = {"boneco_massinha": (110, 130)}
from estilos import massinha_trigo as MT   # noqa: E402  (depois das definicoes: o modulo usa massinha.massa/_blob na hora de desenhar)
OBJETOS.update(MT.OBJETOS)
BASE_SOMBRA.update(MT.BASE_SOMBRA)
