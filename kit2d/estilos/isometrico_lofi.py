"""Estilo isometrico_lofi: quarto em isometrico 2:1 (como casinha de jogo cortada), cada bloco com 3 tons (topo claro, esquerda media,
direita escura), noite, luz quente de luminaria, janela com chuva e cidade ao longe. A Pipo e' o modelo de sempre, de pe no chao do quarto,
com gorro de la. Grade do quarto: iso(gx, gy, z), gx e gy em 0..1 (0,0 = canto de tras, (1,1) = ponta da frente), z em pixels de altura.
Lugares (cena["lugar"], 1a palavra antes dos ":"): quarto (padrao) | madrugada (mais escuro) | museu | rua | vitrine | sala (lofi_lugares.py)."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc, mix, escurece, clareia
from estilo import pts_elipse, path_suave

BX, BY, HW, HH, PAREDE = 540, 1020, 620, 310, 760        # canto de tras do chao, meia-largura e meia-altura do losango, altura das paredes
PALETA = ["#1B1840", "#3B2F6B", "#E9B872", "#C98A5B", "#8C6BB1", "#F1E3C8", "#FFD58A", "#5A4A8A"]
FONTE = ("Fredoka", 600)
TRILHA = "procedural:ambiente_lofi"
SFX = {"chuva": "procedural:zumbido", "ding": "procedural:ding", "click": "procedural:click", "pop": "procedural:pop", "tum": "procedural:tum",
       "pagina": "procedural:pagina_pop", "vento": "procedural:whoosh", "madeira": "procedural:rangido"}
ACESSORIO_PIPO = "gorro_lofi"
PREVIA = {"lugar": "quarto", "objeto": {"tipo": "lofi_mesinha", "x": 0.80, "y": 0.74, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["click", 0.3, 0.4], ["pop", 2.2, 0.3]]}


def iso(gx, gy, z=0):
    return (BX + (gx - gy) * HW, BY + (gx + gy) * HH - z)


def poli(ctx, pts, cor, alpha=1.0, linha=None):
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
    ctx.set_source_rgba(*hexc(cor), alpha)
    if linha:
        ctx.fill_preserve(); ctx.set_source_rgba(*hexc(linha), 0.9); ctx.set_line_width(2); ctx.stroke()
    else:
        ctx.fill()


def tons(base, luz=1.0):
    """3 tons de um bloco: topo claro, esquerda media, direita escura."""
    return clareia(hexc(base), 0.22), hexc(base), escurece(hexc(base), 0.28)


def caixa(ctx, gx, gy, gw, gd, z0, h, base, luz=1.0):
    """Bloco isometrico com 3 tons. gx,gy = canto de tras; gw (ao longo de gx), gd (ao longo de gy); z0 base, h altura."""
    top, esq, dir_ = tons(base, luz)
    x1, y1 = gx + gw, gy + gd
    for pts, c in (([iso(gx, y1, z0), iso(x1, y1, z0), iso(x1, y1, z0 + h), iso(gx, y1, z0 + h)], esq),          # face da frente-esquerda (gy maximo)
                   ([iso(x1, gy, z0), iso(x1, y1, z0), iso(x1, y1, z0 + h), iso(x1, gy, z0 + h)], dir_),         # face da frente-direita (gx maximo)
                   ([iso(gx, gy, z0 + h), iso(x1, gy, z0 + h), iso(x1, y1, z0 + h), iso(gx, y1, z0 + h)], top)):
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source_rgb(*c); ctx.fill()


def sombra_chao(ctx, gx, gy, gw, gd, a=0.28):
    x1, y1 = gx + gw, gy + gd
    ctx.save(); ctx.translate(14, 8)
    poli(ctx, [iso(gx, gy), iso(x1, gy), iso(x1, y1), iso(gx, y1)], "#0A0820", a); ctx.restore()


def _janela(ctx, t, noite):
    # janela na parede esquerda (plano gx=0): gy 0.22..0.62, z 330..640
    g0, g1, z0, z1 = 0.22, 0.62, 330, 660
    moldura = [iso(0, g0 - 0.03, z0 - 22), iso(0, g1 + 0.03, z0 - 22), iso(0, g1 + 0.03, z1 + 22), iso(0, g0 - 0.03, z1 + 22)]
    poli(ctx, moldura, "#C9B79C")
    vid = [iso(0, g0, z0), iso(0, g1, z0), iso(0, g1, z1), iso(0, g0, z1)]
    ctx.save(); ctx.move_to(*vid[0]); [ctx.line_to(*p) for p in vid[1:]]; ctx.close_path(); ctx.clip()
    g = cairo.LinearGradient(0, vid[3][1], 0, vid[0][1]); g.add_color_stop_rgb(0, *hexc("#2A2F6B")); g.add_color_stop_rgb(1, *hexc("#7A5A9A"))
    ctx.set_source(g); ctx.paint()
    for i in range(7):   # cidade distante, desfocada, janelinhas acesas
        a, b = g0 + 0.02 + i * 0.058, g0 + 0.02 + i * 0.058 + 0.05
        hh = 60 + (i * 53) % 110
        poli(ctx, [iso(0, a, z0), iso(0, b, z0), iso(0, b, z0 + hh), iso(0, a, z0 + hh)], "#241F55", 0.9)
        for k in range(int(hh // 34)):
            if (i + k) % 2 == 0:
                p = iso(0, a + 0.012, z0 + 12 + k * 34)
                ctx.rectangle(p[0], p[1] - 14, 10, 14); ctx.set_source_rgba(1, 0.85, 0.5, 0.75); ctx.fill()
    for i in range(26):   # chuva correndo no vidro (diagonal curta)
        gy = g0 + ((i * 0.0371 + 0.013) % 1) * (g1 - g0)
        z = z1 - ((t * 260 * (0.8 + (i % 4) * 0.2) + i * 97) % (z1 - z0 + 120)) + 60
        a, b = iso(0, gy, z), iso(0, gy - 0.006, z - 56)
        ctx.move_to(*a); ctx.line_to(*b); ctx.set_source_rgba(0.75, 0.85, 1, 0.5); ctx.set_line_width(3); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for i in range(9):   # gotas paradas
        gy = g0 + ((i * 0.1371 + 0.05) % 1) * (g1 - g0); p = iso(0, gy, z0 + 30 + (i * 71) % 260)
        ctx.arc(p[0], p[1], 4, 0, math.tau); ctx.set_source_rgba(0.85, 0.92, 1, 0.55); ctx.fill()
    ctx.restore()
    for pts in ([iso(0, (g0 + g1) / 2 - 0.006, z0), iso(0, (g0 + g1) / 2 + 0.006, z0), iso(0, (g0 + g1) / 2 + 0.006, z1), iso(0, (g0 + g1) / 2 - 0.006, z1)],
                [iso(0, g0, (z0 + z1) / 2 - 6), iso(0, g1, (z0 + z1) / 2 - 6), iso(0, g1, (z0 + z1) / 2 + 6), iso(0, g0, (z0 + z1) / 2 + 6)]):
        poli(ctx, pts, "#C9B79C")                          # travessas
    caixa_peitoril = [iso(0, g0 - 0.04, z0 - 22), iso(0.05, g0 - 0.04, z0 - 22), iso(0.05, g1 + 0.04, z0 - 22), iso(0, g1 + 0.04, z0 - 22)]
    poli(ctx, caixa_peitoril, "#E2D3B8")


def _luminaria(ctx, t, gx, gy, z0):
    """Luminaria de mesa com halo quente."""
    cx, cy = iso(gx, gy, z0)
    ctx.save(); ctx.translate(cx, cy)
    ctx.move_to(0, 0); ctx.curve_to(0, -40, 40, -80, 50, -160); ctx.set_source_rgb(*hexc("#3A2F55")); ctx.set_line_width(9); ctx.stroke()
    poli(ctx, [(-34, 0), (34, 0), (22, -10), (-22, -10)], "#2C2347")
    poli(ctx, [(20, -168), (80, -168), (96, -128), (6, -128)], "#E9A24F")        # cupula
    ctx.move_to(6, -128); ctx.line_to(96, -128); ctx.set_source_rgb(*hexc("#FFE3A0")); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def _halo(ctx, x, y, r, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, 1, 0.82, 0.45, a); g.add_color_stop_rgba(0.5, 1, 0.7, 0.35, a * 0.4); g.add_color_stop_rgba(1, 1, 0.65, 0.3, 0)
    ctx.set_source(g); ctx.rectangle(x - r, y - r, 2 * r, 2 * r); ctx.fill()


def fundo(ctx, t, cena):
    lugar = (cena.get("lugar") or "quarto")
    tag = LL.tipo(lugar)
    if tag in LL.FUNDOS:          # museu | rua | vitrine | sala (M 06/12): lofi_lugares.py
        return LL.FUNDOS[tag](ctx, t, cena)
    mad = lugar == "madrugada"
    K.gradiente_v(ctx, -MARG, H + MARG, "#15123A" if mad else "#1F1B4F", "#0E0C28")
    for i in range(24):   # estrelinhas / luzes ao longe acima do quarto
        x = (i * 211 + 37) % W; y = (i * 97) % 260 + 30
        ctx.arc(x, y, 2 + i % 2, 0, math.tau); ctx.set_source_rgba(1, 0.95, 0.8, 0.35 + 0.25 * math.sin(t * 1.5 + i)); ctx.fill()
    LL.mesa(ctx, t)                      # mesa de madeira embaixo do diorama (enche o terco de baixo)
    # base do diorama (espessura do piso)
    L, R, F = iso(0, 1), iso(1, 0), iso(1, 1)
    poli(ctx, [L, F, (F[0], F[1] + 70), (L[0], L[1] + 70)], "#4A3A6E")      # lateral esquerda
    poli(ctx, [F, R, (R[0], R[1] + 70), (F[0], F[1] + 70)], "#33284F")      # lateral direita
    # paredes
    parede_e = "#5A4A8A"; parede_d = "#473A74"
    poli(ctx, [iso(0, 0), iso(0, 1), iso(0, 1, PAREDE), iso(0, 0, PAREDE)], parede_e)
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 0, PAREDE), iso(0, 0, PAREDE)], parede_d)
    poli(ctx, [iso(0, 0, PAREDE), iso(0, 1, PAREDE), iso(0, 1, PAREDE + 22), iso(0, 0, PAREDE + 22)], "#7A6AAA")   # espessura do topo
    poli(ctx, [iso(0, 0, PAREDE), iso(1, 0, PAREDE), iso(1, 0, PAREDE + 22), iso(0, 0, PAREDE + 22)], "#6A5A9A")
    # piso de madeira em losango com tabuas (linhas na direcao gx)
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 1), iso(0, 1)], "#9A6A4A" if not mad else "#7C5440")
    for k in range(1, 8):
        a, b = iso(0, k / 8), iso(1, k / 8); ctx.move_to(*a); ctx.line_to(*b); ctx.set_source_rgba(0.2, 0.1, 0.12, 0.35); ctx.set_line_width(3); ctx.stroke()
    # tapete redondo (elipse isometrica) no centro
    cx, cy = iso(0.5, 0.52)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.5); ctx.arc(0, 0, 330, 0, math.tau); ctx.set_source_rgb(*hexc("#C9695B")); ctx.fill()
    ctx.arc(0, 0, 250, 0, math.tau); ctx.set_source_rgb(*hexc("#E8A07A")); ctx.fill(); ctx.arc(0, 0, 150, 0, math.tau); ctx.set_source_rgb(*hexc("#F1D3A8")); ctx.fill(); ctx.restore()
    # luz do dia/janela: faixa fria no piso saindo da janela
    poli(ctx, [iso(0, 0.22), iso(0.28, 0.14), iso(0.28, 0.6), iso(0, 0.62)], "#9FB4FF", 0.10)
    _janela(ctx, t, True)
    # poster na parede direita (gy=0) e prateleira
    poli(ctx, [iso(0.52, 0, 360), iso(0.78, 0, 360), iso(0.78, 0, 620), iso(0.52, 0, 620)], "#F1E3C8")
    poli(ctx, [iso(0.545, 0, 385), iso(0.755, 0, 385), iso(0.755, 0, 595), iso(0.545, 0, 595)], "#E08A55")
    cx, cy = iso(0.65, 0, 490); ctx.arc(cx, cy, 44, 0, math.tau); ctx.set_source_rgb(*hexc("#FFE3A0")); ctx.fill()
    poli(ctx, [iso(0.545, 0, 385), iso(0.65, 0, 440), iso(0.755, 0, 385)], "#6A4A8A")
    poli(ctx, [iso(0.16, 0, 480), iso(0.40, 0, 480), iso(0.40, 0.06, 480), iso(0.16, 0.06, 480)], "#C9A06A")   # prateleira
    for i, c in enumerate(("#E9B872", "#8C6BB1", "#6FA8A0", "#C9695B")):
        gx0 = 0.18 + i * 0.05
        caixa(ctx, gx0, 0.005, 0.04, 0.05, 480, 70 + (i * 17) % 30, c)
    # cama (junto a parede direita, gy 0..0.3)
    sombra_chao(ctx, 0.34, 0, 0.54, 0.30)
    caixa(ctx, 0.34, 0, 0.54, 0.30, 0, 70, "#6A4A3A")                       # estrado
    caixa(ctx, 0.34, 0, 0.54, 0.30, 70, 52, "#E8D9C0")                      # colchao
    caixa(ctx, 0.34, 0.0, 0.54, 0.30, 122, 6, "#8C6BB1")                    # coberta fina
    caixa(ctx, 0.74, 0.04, 0.12, 0.22, 128, 26, "#F1E3C8")                  # travesseiro
    caixa(ctx, 0.34, 0.0, 0.03, 0.30, 70, 180, "#6A4A3A")                    # cabeceira... (lado esquerdo)
    # escrivaninha na parede esquerda (gx 0..0.20, gy 0.64..1.0) com computador e luminaria
    sombra_chao(ctx, 0, 0.64, 0.22, 0.34)
    for gy in (0.65, 0.97):
        caixa(ctx, 0.0, gy, 0.03, 0.025, 0, 240, "#5A3F32")
    caixa(ctx, 0.0, 0.64, 0.22, 0.36, 240, 24, "#C98A5B")
    caixa(ctx, 0.01, 0.74, 0.03, 0.14, 264, 90, "#2A2447")                  # monitor fino
    caixa(ctx, 0.016, 0.755, 0.006, 0.11, 280, 60, "#FFD58A" if not mad else "#9FD0FF")
    _luminaria(ctx, t, 0.12, 0.90, 264)
    # planta no canto da frente-direita da parede de tras
    sombra_chao(ctx, 0.9, 0.02, 0.08, 0.08)
    caixa(ctx, 0.9, 0.02, 0.07, 0.07, 0, 54, "#C9695B")
    cx, cy = iso(0.935, 0.055, 54)
    for a in range(-3, 4):
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.radians(a * 22 + 4 * math.sin(t + a)))
        ctx.move_to(0, 0); ctx.curve_to(-18, -50, -10, -90, 0, -130); ctx.curve_to(10, -90, 18, -50, 0, 0); ctx.set_source_rgb(*hexc("#4FAF7A" if a % 2 else "#3A9A68")); ctx.fill(); ctx.restore()


def pos_camada(ctx, t, camada, cena=None):
    tag = LL.tipo((cena or {}).get("lugar"))
    if tag in LL.FUNDOS:
        return LL.pos_camada(ctx, t, camada, cena, tag)
    if camada == "fundo":
        # luz quente da luminaria (halo) sobre mesa e piso + vinheta escura
        lx, ly = iso(0.14, 0.9, 400)
        _halo(ctx, lx, ly, 460, 0.28 + 0.03 * math.sin(t * 2.3))
        px, py = iso(0.22, 0.88, 0)
        ctx.save(); ctx.translate(px, py); ctx.scale(1, 0.5); _halo(ctx, 0, 0, 380, 0.25); ctx.restore()
        K.vinheta(ctx, 0.5, (0.02, 0.0, 0.08))
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.88, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.35, (0.02, 0.0, 0.08)); ctx.restore()


# ---------------- objeto da previa: mesinha de cabeceira isometrica com caneca fumegando e livro, apoiada no chao
def lofi_mesinha(ctx, st, t, pal, seed):
    ctx.save()
    def bloco(x0, y0, w, d, z0, h, base):   # mini-caixa isometrica local (2:1), x0,y0 em px de grade (eixo direita-baixo / esquerda-baixo)
        top, esq, dir_ = tons(base)
        p = lambda a, b, z: ((a - b) * 1.0, (a + b) * 0.5 - z)
        a1, b1 = x0 + w, y0 + d
        for pts, c in (([p(x0, b1, z0), p(a1, b1, z0), p(a1, b1, z0 + h), p(x0, b1, z0 + h)], esq),
                       ([p(a1, y0, z0), p(a1, b1, z0), p(a1, b1, z0 + h), p(a1, y0, z0 + h)], dir_),
                       ([p(x0, y0, z0 + h), p(a1, y0, z0 + h), p(a1, b1, z0 + h), p(x0, b1, z0 + h)], top)):
            ctx.move_to(*pts[0]); [ctx.line_to(*q) for q in pts[1:]]; ctx.close_path(); ctx.set_source_rgb(*c); ctx.fill()
    # sombra no chao
    ctx.save(); ctx.translate(14, 10); ctx.scale(1, 0.5); ctx.rotate(math.radians(45)); ctx.rectangle(-70, -70, 140, 140)
    ctx.restore()
    bloco(-80, -80, 160, 160, 0, 170, "#C98A5B")         # mesa (tampo em y=-170)
    # livro em cima
    bloco(-60, -10, 70, 54, 170, 14, "#8C6BB1")
    bloco(-58, -8, 66, 50, 184, 8, "#F1E3C8")
    # caneca (cilindro) em cima
    cx, cy = 28, -190
    ctx.arc(cx + 3, cy + 52, 34, 0, math.tau); ctx.set_source_rgba(0, 0, 0, 0)
    ctx.move_to(cx - 32, cy + 4); ctx.line_to(cx - 32, cy + 56); ctx.curve_to(cx - 32, cy + 80, cx + 32, cy + 80, cx + 32, cy + 56); ctx.line_to(cx + 32, cy + 4)
    ctx.close_path(); ctx.set_source_rgb(*hexc("#F1E3C8")); ctx.fill()
    ctx.move_to(cx + 32, cy + 20); ctx.curve_to(cx + 64, cy + 16, cx + 64, cy + 56, cx + 30, cy + 54); ctx.set_source_rgb(*hexc("#F1E3C8")); ctx.set_line_width(9); ctx.stroke()
    ctx.save(); ctx.translate(cx, cy + 4); ctx.scale(1, 0.5); ctx.arc(0, 0, 32, 0, math.tau); ctx.set_source_rgb(*hexc("#E2D3B8")); ctx.fill()
    ctx.arc(0, 0, 25, 0, math.tau); ctx.set_source_rgb(*hexc("#7A4A2E")); ctx.fill(); ctx.restore()
    for k in range(3):   # vapor
        ph = (t * 0.7 + k * 0.33) % 1
        ctx.move_to(cx - 10 + k * 10, cy - 6 - ph * 90)
        ctx.curve_to(cx - 22 + k * 10, cy - 30 - ph * 90, cx + 4 + k * 10, cy - 50 - ph * 90, cx - 6 + k * 10, cy - 76 - ph * 90)
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ph)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.restore()
    return {"corpo": (-170, -330, 170, 90)}


OBJETOS = {"lofi_mesinha": lofi_mesinha}
BASE_SOMBRA = {"lofi_mesinha": (80, 160)}
from estilos import lofi_lugares as LL      # noqa: E402 (depois das funcoes que ele importa)
OBJETOS.update(LL.OBJETOS)
BASE_SOMBRA.update(LL.BASE_SOMBRA)
