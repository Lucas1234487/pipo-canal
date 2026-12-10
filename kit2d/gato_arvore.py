"""Gato na árvore de Natal (M 2026-12-10): olhinhos verdes entre os galhos (detalhe de rever), rabo para fora, bolinhas que caem,
galhos na frente da gata, patinhas em primeiro plano e a sala vista do alto. Origem de cada objeto: centro (sala_de_cima, olhos, rabo, bolinha) ou base (galhos)."""
import math
from estilo import INK, BRANCO, hexc, escurece, forma, traco, pts_elipse, pts_ret

VERDE, LARANJA, LISTRA = hexc("#1F8A4C"), hexc("#F29A3A"), hexc("#C2621B")


def desenha_olhos_verdes(ctx, st, t, pal, seed):
    """Dois olhos verdes brilhando numa sombra entre os galhos."""
    ctx.save(); ctx.scale(1, 0.7); ctx.arc(0, 0, 66, 0, math.tau); ctx.set_source_rgba(0.03, 0.14, 0.08, 0.82); ctx.fill(); ctx.restore()
    pisca = 0.12 if (t % 3.4) > 3.28 else 1.0
    for sx in (-1, 1):
        for r, a in ((34, 0.18), (26, 0.3)):
            ctx.arc(sx * 30, 0, r, 0, math.tau); ctx.set_source_rgba(0.75, 1.0, 0.35, a * pisca); ctx.fill()
        ctx.save(); ctx.translate(sx * 30, 0); ctx.scale(1, pisca)
        ctx.arc(0, 0, 19, 0, math.tau); ctx.set_source_rgb(*hexc("#C6F24A")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.scale(0.32, 1); ctx.arc(0, 0, 14, 0, math.tau); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.restore()
        ctx.arc(sx * 30 - 6, -7, 4, 0, math.tau); ctx.set_source_rgba(1, 1, 1, pisca); ctx.fill()
    return {"corpo": (-74, -52, 74, 52)}


def desenha_rabo_gato(ctx, st, t, pal, seed):
    """Rabo laranja listrado saindo para a direita (a raiz fica em 0,0, dentro dos galhos)."""
    w = math.sin(t * 5.2)
    pts = [(0, 0), (70, 20), (125, 0 + 14 * w), (150 + 18 * w, -55), (130 + 40 * w, -105)]
    traco(ctx, pts, lw=52, seed=seed)
    traco(ctx, pts, lw=38, cor=LARANJA, seed=seed, amp=0)
    for i in (1, 2, 3):
        x, y = pts[i]
        ctx.arc(x, y, 17, 0, math.tau); ctx.set_source_rgb(*LISTRA); ctx.fill()
    return {"corpo": (-20, -130, 195, 50)}


def desenha_bolinha(ctx, st, t, pal, seed):
    cor = hexc(st.get("cor", "#E0383E"))
    forma(ctx, pts_elipse(0, 0, 34, 34, 16), cor, sombra=False, lw=5, seed=seed, amp=0.3, sombreado=0.16)
    forma(ctx, pts_ret(-10, -46, 20, 14, 3), hexc("#E8C34A"), sombra=False, lw=3, seed=seed + 1, amp=0.2)
    ctx.arc(-12, -12, 7, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
    return {"corpo": (-36, -48, 36, 36)}


def desenha_galhos_frente(ctx, st, t, pal, seed):
    """Tufo de galhos que cobre as patas da gata (base em y 0)."""
    larg = st.get("largura", 150)
    for k, (dx, h, w) in enumerate(((-0.55, 56, 0.6), (0.55, 56, 0.6), (0.0, 70, 0.75))):
        cx, ww = dx * larg, w * larg
        forma(ctx, [(cx - ww, 20), (cx - ww * 0.45, -h * 0.35), (cx, -h * 0.6), (cx + ww * 0.45, -h * 0.35), (cx + ww, 20), (cx, 4)],
              escurece(VERDE, 0.04 * k), sombra=False, lw=5, seed=seed + k)
    return {"corpo": (-larg * 1.15, -70, larg * 1.15, 24)}


def desenha_patas_galho(ctx, st, t, pal, seed):
    """Primeiro plano do ponto de vista da gata: galhos e duas patinhas na borda de baixo (centro em y 0)."""
    for k, (x, y, w) in enumerate(((-420, 40, 280), (420, 60, 290), (-180, 110, 300), (200, 100, 300), (0, 150, 380))):
        forma(ctx, [(x - w, y + 220), (x - w * 0.5, y - 30), (x - w * 0.15, y + 10), (x, y - 90), (x + w * 0.18, y + 5), (x + w * 0.55, y - 35), (x + w, y + 220)],
              escurece(VERDE, 0.05 * k), sombra=False, lw=6, seed=seed + k)
    b = math.sin(t * 2.4) * 4
    for sx in (-1, 1):
        forma(ctx, pts_elipse(sx * 120, 30 + b * sx, 80, 66, 18), LARANJA, sombra=False, lw=7, seed=seed + 20 + sx)
        for k in (-1, 0, 1):
            traco(ctx, [(sx * 120 + k * 30, -30 + b * sx), (sx * 120 + k * 28, -2 + b * sx)], lw=6, seed=seed + 30 + k)
        traco(ctx, [(sx * 120 - 45, 55 + b * sx), (sx * 120 + 45, 55 + b * sx)], lw=12, cor=LISTRA, seed=seed + 40 + sx)
    return {"corpo": (-540, -90, 540, 250)}


def desenha_sala_de_cima(ctx, st, t, pal, seed):
    """A sala vista do alto (o que a gata vê): tacos, tapete, sofá, mesinha e presentes. Centro do quadro em (0,0), 1080x1920."""
    ctx.rectangle(-700, -1100, 1400, 2200); ctx.set_source_rgb(*hexc("#8A5530")); ctx.fill()
    for k in range(-7, 8):
        x = k * 120
        traco(ctx, [(x, -1100), (x, 1100)], lw=4, alpha=0.35, seed=seed + k + 20, amp=0)
        for j in range(-4, 5):
            y = j * 300 + (150 if k % 2 else 0)
            traco(ctx, [(x, y), (x + 120, y)], lw=4, alpha=0.35, seed=seed + 50 + j, amp=0)
    forma(ctx, pts_elipse(20, 150, 470, 520, 40), hexc("#B8333F"), sombra=False, lw=7, seed=seed + 1)
    forma(ctx, pts_elipse(20, 150, 380, 430, 40), hexc("#E8C07A"), sombra=False, lw=5, seed=seed + 2)
    # sofá visto de cima (à esquerda)
    forma(ctx, pts_ret(-500, -150, 330, 640, 60), hexc("#2F6F8F"), seed=seed + 3)
    forma(ctx, pts_ret(-480, -130, 90, 600, 34), hexc("#255A75"), sombra=False, lw=5, seed=seed + 4)
    for k in range(2):
        forma(ctx, pts_ret(-370, -80 + k * 250, 180, 235, 30), hexc("#3A86AA"), sombra=False, lw=5, seed=seed + 5 + k)
    forma(ctx, pts_ret(-340, -50, 120, 120, 24), hexc("#F2C14E"), sombra=False, lw=5, seed=seed + 8)
    # presentes vistos de cima
    for k, (x, y, w, c, laco) in enumerate(((250, 300, 190, "#2F7D4F", "#F6EAD0"), (290, -140, 150, "#E0383E", "#FFD23F"), (-60, 520, 140, "#6B5CC4", "#F6EAD0"))):
        forma(ctx, pts_ret(x, y, w, w, 10), hexc(c), seed=seed + 10 + k)
        ctx.rectangle(x + w / 2 - 12, y, 24, w); ctx.rectangle(x, y + w / 2 - 12, w, 24); ctx.set_source_rgb(*hexc(laco)); ctx.fill()
        for sx in (-1, 1):
            forma(ctx, pts_elipse(x + w / 2 + sx * 26, y + w / 2, 26, 18, 12), hexc(laco), sombra=False, lw=4, seed=seed + 15 + k + sx)
    # bolinhas caídas
    for k, (x, y, c) in enumerate(((-90, 330, "#E0383E"), (130, 560, "#4FB8FF"), (210, 30, "#FFD23F"))):
        forma(ctx, pts_elipse(x, y, 28, 28, 14), hexc(c), sombra=True, lw=4, seed=seed + 30 + k)
    return {"corpo": (-540, -960, 540, 960)}


def registra(B, BASE):
    B.DESENHOS.update({"olhos_verdes": desenha_olhos_verdes, "rabo_gato": desenha_rabo_gato, "bolinha": desenha_bolinha,
                       "galhos_frente": desenha_galhos_frente, "patas_galho": desenha_patas_galho, "sala_de_cima": desenha_sala_de_cima})
    BASE.update({"galhos_frente": (0, 100)})
