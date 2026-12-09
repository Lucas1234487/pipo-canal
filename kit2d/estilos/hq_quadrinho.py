"""Estilo hq_quadrinho: pagina de HQ com paineis separados por sarjeta (entram em sequencia), contorno preto grosso, reticula de
pontos (Ben-Day) em diagonal, linhas de acao e onomatopeia em explosao. A Pipo e' o modelo de sempre, so ganha o capuz de heroi.
Lugares (cena["lugar"]): cidade (padrao), campo, noite, quarto."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, mix
from estilo import INK, pts_elipse, path_suave, texto

PALETA = ["#FFE14A", "#E63946", "#2A6FDB", "#FFFFFF", "#1A1A1A", "#7FD1F5", "#F7EFD8", "#FF8FB1"]
FONTE = ("Bangers", 700)
TRILHA = "procedural:ambiente_quadrinho"
SFX = {"pow": "procedural:tapa", "crash": "procedural:tum", "whoosh": "procedural:whoosh", "pop": "procedural:pop", "ding": "procedural:ding",
       "boing": "procedural:boing", "thump": "procedural:thump", "pagina": "procedural:pagina_pop", "entra": "procedural:pagina_pop",
       "painel": "procedural:click", "revela": "procedural:riser", "risco": "procedural:riscar"}
ACESSORIO_PIPO = "capuz_heroi"
PREVIA = {"lugar": "cidade", "objeto": {"tipo": "hidrante_hq", "x": 0.80, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["painel", 0.05, 0.5], ["painel", 0.3, 0.5], ["pow", 1.9, 0.6]]}

GUT = 34   # sarjeta
# paineis (x0, y0, x1, y1): topo (cenario), meio grande (acao), base (onomatopeia/legenda)
P_A = (50, 90, 1030, 560)
P_B = (50, 560 + GUT, 1030, 1560)
P_C = (50, 1560 + GUT, 1030, 1860)


def _entrada(t, i):
    """0->1: o painel i desliza e aparece em sequencia (a cada 0,22 s)."""
    k = max(0.0, min(1.0, (t - 0.1 - 0.22 * i) / 0.3))
    return 1 - (1 - k) ** 3


def _pontos(ctx, x0, y0, x1, y1, cor, r_max, passo=22, grad=(0.0, 1.0), vertical=True):
    """Reticula Ben-Day diagonal (45 graus) com pontos que crescem ao longo do painel (gradiente de tom)."""
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    ctx.set_source_rgba(*cor)
    j = 0
    y = y0 - passo
    while y < y1 + passo:
        x = x0 - passo + (passo / 2 if j % 2 else 0)
        while x < x1 + passo:
            k = (y - y0) / max(1, y1 - y0) if vertical else (x - x0) / max(1, x1 - x0)
            r = r_max * (grad[0] + (grad[1] - grad[0]) * k)
            if r > 0.6:
                ctx.move_to(x + r, y); ctx.arc(x, y, r, 0, math.tau)
            x += passo
        y += passo / 2; j += 1
    ctx.fill(); ctx.restore()


def _raios(ctx, cx, cy, x0, y0, x1, y1, cor, n=34, t=0):
    """Linhas de acao radiais saindo do centro (cunhas finas)."""
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    R = 1800
    for i in range(n):
        a = i * math.tau / n + 0.05 * math.sin(t * 2)
        w = 0.035 + 0.02 * ((i * 7) % 3)
        ctx.move_to(cx, cy); ctx.line_to(cx + R * math.cos(a - w), cy + R * math.sin(a - w)); ctx.line_to(cx + R * math.cos(a + w), cy + R * math.sin(a + w)); ctx.close_path()
    ctx.set_source_rgba(*cor); ctx.fill(); ctx.restore()


def _predios(ctx, x0, base, cor, cor_jan, seed, escala=1.0):
    x = x0
    for i in range(14):
        w = (120 + (i * 53 + seed * 17) % 90) * escala; h = (180 + (i * 97 + seed * 31) % 260) * escala
        ctx.rectangle(x, base - h, w, h); ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve()
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        for jy in range(int(h // 70)):
            for jx in range(int(w // 46)):
                ctx.rectangle(x + 14 + jx * 40, base - h + 18 + jy * 62, 20, 32)
                ctx.set_source_rgb(*hexc(cor_jan if (i + jx + jy) % 3 == 0 else "#CFE8F5")); ctx.fill()
        x += w + 6


def _paineis_base(ctx, t, i, caixa, fn):
    """Desenha um painel: recorte animado de entrada, conteudo, contorno grosso e sombra dura na sarjeta."""
    x0, y0, x1, y1 = caixa
    k = _entrada(t, i)
    if k <= 0:
        return
    dx = (-1 if i % 2 == 0 else 1) * (1 - k) * 220
    ctx.save(); ctx.translate(dx, 0); ctx.set_source_rgba(*INK, 0.35 * k)
    ctx.rectangle(x0 + 12, y0 + 12, x1 - x0, y1 - y0); ctx.fill()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.save(); ctx.clip()
    fn(ctx, x0, y0, x1, y1)
    ctx.restore()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_join(cairo.LINE_JOIN_MITER); ctx.stroke()
    ctx.restore()


def _tipo(lugar):
    return {"campo": "campo", "floresta": "campo", "praia": "campo", "noite": "noite", "quarto": "quarto"}.get(lugar, "cidade")


def _ceu(tipo):
    return {"cidade": ("#7FD1F5", "#FFE9A8"), "campo": ("#8FD9F7", "#FFF3B8"), "noite": ("#2B2A6B", "#6A4FA8"), "quarto": ("#FFD98A", "#FFB3C1")}[tipo]


def fundo(ctx, t, cena):
    if str(cena.get("lugar") or "").startswith("cozinha"):   # M 09/12: cozinha brasileira de Natal (estilos/hq_cozinha.py)
        import estilos.hq_cozinha as HC
        return HC.fundo(ctx, t, cena)
    tipo = _tipo(cena.get("lugar") or "cidade")
    # pagina de papel de HQ (creme amarelado) com a sarjeta visivel
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source_rgb(*hexc("#F7EFD8")); ctx.fill()
    c0, c1 = _ceu(tipo)

    def painel_a(ctx, x0, y0, x1, y1):   # cenario aberto: ceu chapado + reticula + silhueta do lugar
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*hexc(c0)); ctx.fill()
        _pontos(ctx, x0, y0, x1, y1, (1, 1, 1, 0.55), 9, 24, (1.0, 0.0))
        if tipo in ("cidade", "noite"):
            _predios(ctx, x0 - 20, y1, "#4A5A8C" if tipo == "noite" else "#E9724A", "#FFE14A", 2, 0.9)
        elif tipo == "campo":
            ctx.arc(x1 - 190, y0 + 150, 80, 0, math.tau); ctx.set_source_rgb(*hexc("#FFD43B")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            path_suave(ctx, K.colina(x0 - 40, x1 + 40, y1 + 20, y1 - 150, 0.6), True); ctx.set_source_rgb(*hexc("#55B96B")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        else:   # quarto: janela com ceu
            ctx.rectangle(x0 + 120, y0 + 60, 300, 300); ctx.set_source_rgb(*hexc("#9ADBF5")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
            ctx.move_to(x0 + 270, y0 + 60); ctx.line_to(x0 + 270, y0 + 360); ctx.move_to(x0 + 120, y0 + 210); ctx.line_to(x0 + 420, y0 + 210); ctx.stroke()

    def painel_b(ctx, x0, y0, x1, y1):   # acao: fundo cor lisa + raios + chao do lugar em CHAO_Y
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*hexc(c1)); ctx.fill()
        _raios(ctx, W * 0.42, 820, x0, y0, x1, CHAO_Y, (1, 1, 1, 0.55), 30, t)
        _pontos(ctx, x0, y0, x1, CHAO_Y, (0.9, 0.35, 0.25, 0.28), 8, 26, (0.0, 1.0))
        if tipo in ("cidade", "noite"):
            _predios(ctx, x0 + 30, CHAO_Y - 40, "#7A86B8" if tipo == "noite" else "#F2A65A", "#FFE14A", 5, 0.75)
        elif tipo == "quarto":
            ctx.rectangle(x0, y0 + 460, x1 - x0, 14); ctx.set_source_rgb(*hexc("#E07A5F")); ctx.fill()
        ch = {"cidade": "#8A8F9E", "noite": "#3E4268", "campo": "#5CBF6E", "quarto": "#D9A066"}[tipo]
        ctx.rectangle(x0, CHAO_Y, x1 - x0, y1 - CHAO_Y); ctx.set_source_rgb(*hexc(ch)); ctx.fill()
        _pontos(ctx, x0, CHAO_Y, x1, y1, (0, 0, 0, 0.30), 9, 20, (1.0, 0.05))
        ctx.move_to(x0, CHAO_Y); ctx.line_to(x1, CHAO_Y); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        if tipo in ("cidade", "noite"):   # faixa tracejada da rua
            for k in range(7):
                ctx.rectangle(x0 + 30 + k * 150, CHAO_Y + 150, 80, 14); ctx.set_source_rgb(*hexc("#FFF3B0")); ctx.fill()

    def painel_c(ctx, x0, y0, x1, y1):   # quadro de fechamento: fundo vermelho com reticula + explosao POW + legenda
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*hexc("#FFD43B")); ctx.fill()
        _pontos(ctx, x0, y0, x1, y1, (0.9, 0.2, 0.2, 0.8), 11, 24, (0.2, 1.0), vertical=False)
        cx, cy = x0 + 700, (y0 + y1) / 2
        k = 1.0 + 0.04 * math.sin(t * 6)
        pts = []
        for i in range(24):
            r = (120 if i % 2 == 0 else 62) * k
            a = i * math.tau / 24
            pts.append((cx + 1.9 * r * math.cos(a), cy + 0.85 * r * math.sin(a)))
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
        ctx.set_source_rgb(*hexc("#FFFFFF")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        texto(ctx, "POW!", cx, cy + 4, 120, cor=hexc("#E63946"), contorno=INK, lw=10)
        ctx.rectangle(x0 + 30, y0 + 28, 250, 62); ctx.set_source_rgb(*hexc("#FFF3B0")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        texto(ctx, "ENQUANTO ISSO...", x0 + 155, y0 + 60, 25, cor=INK, contorno=None, lw=0, sombra=False)

    _paineis_base(ctx, t, 0, P_A, painel_a); _paineis_base(ctx, t, 1, P_B, painel_b); _paineis_base(ctx, t, 2, P_C, painel_c)


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.12, (0.2, 0.1, 0.0))
    elif camada == "primeiro_plano":
        # reticula escura na beira inferior do painel B (sombra de chao, so no piso, nada cobre a Pipo)
        ctx.save(); ctx.rectangle(P_B[0], H * 0.78, P_B[2] - P_B[0], P_B[3] - H * 0.78); ctx.clip()
        _pontos(ctx, P_B[0], H * 0.78, P_B[2], P_B[3], (0, 0, 0, 0.22), 8, 20, (0.0, 1.0))
        ctx.restore()
        ctx.rectangle(P_B[0], P_B[3] - 6, P_B[2] - P_B[0], 6); ctx.set_source_rgb(*INK); ctx.fill()


# ---------------- objeto da previa: hidrante vermelho com tampas e sombra em reticula, apoiado na calcada
def hidrante_hq(ctx, st, t, pal, seed):
    ctx.save()
    ctx.save(); ctx.scale(1, 0.22); ctx.translate(26, 8)   # sombra no chao (elipse achatada) com reticula
    ctx.arc(0, 0, 130, 0, math.tau); ctx.set_source_rgba(0, 0, 0, 0.30); ctx.fill(); ctx.restore()
    ctx.rectangle(-86, -22, 172, 22); ctx.set_source_rgb(*hexc("#8D1E2C")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()   # base
    corpo = [(-62, -22), (-62, -190), (-70, -200), (-70, -226), (-40, -270), (40, -270), (70, -226), (70, -200), (62, -190), (62, -22)]
    ctx.move_to(*corpo[0]); [ctx.line_to(*p) for p in corpo[1:]]; ctx.close_path()
    ctx.set_source_rgb(*hexc("#E63946")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.save(); ctx.move_to(*corpo[0]); [ctx.line_to(*p) for p in corpo[1:]]; ctx.close_path(); ctx.clip()
    _pontos(ctx, 8, -280, 80, -22, (0.4, 0.05, 0.1, 0.55), 6, 14, (0.0, 1.0), vertical=False)   # sombra em reticula do lado direito
    ctx.restore()
    for s in (-1, 1):   # bocas laterais com tampa
        ctx.rectangle(s * 62 if s > 0 else -108, -150, 46, 52); ctx.set_source_rgb(*hexc("#C42B38")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.arc(s * 110, -124, 18, 0, math.tau); ctx.set_source_rgb(*hexc("#F2C94C")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(-84, -214, 168, 20); ctx.set_source_rgb(*hexc("#F2C94C")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()   # faixa dourada
    ctx.arc(0, -270, 20, math.pi, 0); ctx.set_source_rgb(*hexc("#F2C94C")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()   # tampa de cima
    ctx.arc(-24, -170, 9, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    ctx.restore()
    return {"corpo": (-110, -295, 110, 0)}


OBJETOS = {"hidrante_hq": hidrante_hq}
BASE_SOMBRA = {"hidrante_hq": (0, 100)}


# objetos e lugar `cozinha` do M 09/12 (golpe da tabela do Pix)
import estilos.hq_cozinha as _HC
OBJETOS.update(_HC.OBJETOS)
BASE_SOMBRA.update(_HC.BASE_SOMBRA)
