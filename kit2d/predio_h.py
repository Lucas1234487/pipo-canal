"""Prédio do pilar H (ep024, 2026-12-01_H, sopa de pedra no prédio): cenários `corredor`, `hall`, `elevador`, `salao`, `portaria` + objetos desenhados
(forma + 2 tons + brilho), nunca bloco com texto. Escala real: pessoa 175 cm = 672 px (3,84 px/cm) com escala 1; REAL_CM diz o tamanho real de cada objeto.
Objetos (origem no centro; BASE_SOMBRA = y local do apoio):
  porta_apto (num, abre 0-1, olho 0-1 escurece o olho mágico, luz: faixa de luz embaixo, 2 m x 70 cm; dentro: sala da 702 com mesa de 2 lugares e UM prato)
  capacho, panfletos, sapateira, panela (agua, fervendo, pedra, vapor, cheia), pedra, concha, saleiro, saquinho_cenoura, legumes (qual: batata, cebola, couve, linguica),
  tigela, prato_sopa (vapor), fogao (chama 0-1), escaninhos (lurdes 0-1), painel_elevador, bengala, pia (torneira com agua), carro_rua, pano_prato, papel_lurdes
Cenários: corredor (parede com rodapé, granito em perspectiva, arandelas), hall (escaninhos na parede, elevador, prateleira de mármore), elevador (cabine por dentro),
salao (azulejo, mesa comprida com toalha na FRENTE, bancada com pia), portaria (fachada, guarita, calçada, meio-fio, rua)."""
import math
import cairo
from estilo import (MISTO, W, H, INK, BRANCO, AMARELO, VERMELHO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp)
from escrivaninha import _brilho, _poly

CHAO = {"corredor": 1280, "hall": 1300, "elevador": 1330, "salao": 1290, "portaria": 1330, "quarto_bebe": 1300}
PX_CM = 672 / 175.0
REAL_CM = {"carrinho": (310, 80), "panela": (120, 31), "pedra": (40, 10), "concha": (135, 35), "saleiro": (46, 12), "prato_sopa": (92, 24), "tigela": (58, 15),
           "saquinho_cenoura": (96, 25), "porta_apto": (760, 198), "bengala": (330, 86)}      # tipo: (px local da maior medida, cm reais)
BASE_SOMBRA = {"porta_apto": (380, 2), "capacho": (14, 120), "panfletos": (8, 80), "sapateira": (110, 130), "panela": (44, 70), "pedra": (14, 22), 
               "saleiro": (24, 22), "saquinho_cenoura": (30, 46), "legumes": (22, 50), "tigela": (22, 30), "prato_sopa": (10, 50), "fogao": (230, 170),
                "bengala": (166, 12),  "carro_rua": (96, 270), }
MAD, MAD_E = hexc("#9A6A3E"), hexc("#6B4526")
ALU, ALU_E = hexc("#C9CED8"), hexc("#8D93A3")


def R(ctx, x, y, w, h, cor, lw=5, seed=1, r=6, sombra=False, **kw):
    forma(ctx, pts_ret(x, y, w, h, r), cor, sombra=sombra, lw=lw, seed=seed, amp=0.4, **kw)


def E(ctx, cx, cy, rx, ry, cor, lw=5, seed=1, **kw):
    forma(ctx, pts_elipse(cx, cy, rx, ry, 20), cor, sombra=False, lw=lw, seed=seed, amp=0.4, **kw)


def _granito(ctx, S, y0, cor, seed):
    import cenarios2 as C2
    C2._chao_perspectiva(ctx, S, y0, cor)
    for k in range(90):                                   # pintinhas de granito
        x = (k * 389 + seed * 17) % 1080; y = y0 + 30 + (k * 211 + seed) % (H - y0 - 30)
        ctx.arc(x, y, 3 + k % 4, 0, 2 * math.pi); ctx.set_source_rgba(*(escurece(cor, 0.5) if k % 2 else clareia(cor, 0.4)), 0.35); ctx.fill()
    g = cairo.LinearGradient(0, y0, 0, y0 + 220); g.add_color_stop_rgba(0, 0.05, 0.02, 0.1, 0.30); g.add_color_stop_rgba(1, 0.05, 0.02, 0.1, 0)
    ctx.rectangle(0, y0, W, 220); ctx.set_source(g); ctx.fill()


def _arandela(ctx, x, y, seed):
    R(ctx, x - 22, y - 12, 44, 70, hexc("#CBA46A"), seed=seed, r=14)
    g = cairo.RadialGradient(x, y + 20, 8, x, y + 20, 260); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.45); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.set_source(g); ctx.arc(x, y + 20, 260, 0, 2 * math.pi); ctx.fill()
    R(ctx, x - 14, y, 28, 50, hexc("#FFE9A8"), lw=3, seed=seed + 1, r=10)


# ============================================================ cenários
def fundo_corredor(ctx, S):
    y0 = CHAO["corredor"]
    ctx.set_source_rgb(*hexc("#D9C7A4")); ctx.paint()
    R(ctx, -20, 0, W + 40, 120, hexc("#EDE6D6"), lw=0, seed=S.seed + 2, r=2)                # forro (faixa do teto, sem nada pendurado)
    traco(ctx, [(-10, 120), (W + 10, 120)], lw=5, seed=S.seed + 3, amp=0.6)
    R(ctx, -20, y0 - 330, W + 40, 330, hexc("#B7A27D"), lw=0, seed=S.seed + 4, r=2)         # barra (lambri) escura embaixo
    traco(ctx, [(-10, y0 - 330), (W + 10, y0 - 330)], lw=6, seed=S.seed + 5, amp=0.6)
    R(ctx, -20, y0 - 34, W + 40, 34, hexc("#8C7A57"), lw=0, seed=S.seed + 6, r=2)           # rodapé
    traco(ctx, [(-10, y0 - 34), (W + 10, y0 - 34)], lw=5, seed=S.seed + 7, amp=0.6)
    _granito(ctx, S, y0, hexc("#8E8A93"), S.seed)
    for k, x in enumerate((360, 800)):
        _arandela(ctx, x, 470, S.seed + 30 + k)


def fundo_hall(ctx, S):
    y0 = CHAO["hall"]
    ctx.set_source_rgb(*hexc("#E3D5B8")); ctx.paint()
    R(ctx, -20, 0, W + 40, 130, hexc("#F0EADB"), lw=0, seed=S.seed + 2, r=2)
    traco(ctx, [(-10, 130), (W + 10, 130)], lw=5, seed=S.seed + 3, amp=0.6)
    for k in range(-1, 6):                                                                   # faixas de revestimento da parede
        ctx.rectangle(k * 230 + 30, 130, 80, y0 - 130)
    ctx.set_source_rgba(*hexc("#D4C29B"), 0.5); ctx.fill()
    _granito(ctx, S, y0, hexc("#A7A2AC"), S.seed)
    R(ctx, -20, y0 - 34, W + 40, 34, hexc("#8C7A57"), lw=0, seed=S.seed + 6, r=2)
    # elevador (porta de aço fechada, à direita) com setinha de chamada
    R(ctx, 700, 520, 310, y0 - 520, hexc("#6E7380"), seed=S.seed + 8, r=6)
    R(ctx, 722, 546, 128, y0 - 560, ALU, seed=S.seed + 9, r=4)
    R(ctx, 862, 546, 128, y0 - 560, clareia(ALU, 0.1), seed=S.seed + 10, r=4)
    traco(ctx, [(856, 548), (856, y0 - 16)], lw=5, seed=S.seed + 11, amp=0.4)
    R(ctx, 800, 440, 110, 56, INK, seed=S.seed + 12, r=8)
    texto(ctx, "3", 855, 482, 40, cor=hexc("#FF6B5B"), contorno=None, sombra=False)
    R(ctx, 1020, 860, 36, 82, hexc("#444A57"), seed=S.seed + 13, r=8)
    ctx.arc(1038, 886, 8, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFD23F")); ctx.fill()


def frente_hall(ctx, S):
    """Primeiro plano: prateleira de mármore (tampo em perspectiva) onde a Pipo se senta e apoia."""
    tc = S.tc
    _poly(ctx, [(60, 1560), (700, 1560), (730, 1650), (30, 1650)], tc(hexc("#EFEAF2")), 6, (0, 8))
    _poly(ctx, [(30, 1650), (730, 1650), (730, 1700), (30, 1700)], tc(hexc("#B9B1C4")), 6)
    for x in (80, 680):
        _poly(ctx, [(x - 24, 1700), (x + 24, 1700), (x + 18, H + 20), (x - 18, H + 20)], tc(hexc("#8D93A3")), 5)


def fundo_elevador(ctx, S):
    y0 = CHAO["elevador"]
    ctx.set_source_rgb(*hexc("#B9BFCB")); ctx.paint()
    for k in range(-1, 9):
        ctx.rectangle(k * 150 + 40, 100, 70, y0 - 100)
    ctx.set_source_rgba(*hexc("#D5DAE3"), 0.65); ctx.fill()
    R(ctx, -20, 0, W + 40, 100, hexc("#E8EAF0"), lw=0, seed=S.seed + 2, r=2)
    traco(ctx, [(-10, 100), (W + 10, 100)], lw=5, seed=S.seed + 3, amp=0.6)
    traco(ctx, [(-10, y0 - 330), (W + 10, y0 - 330)], lw=7, cor=hexc("#8D93A3"), seed=S.seed + 4, amp=0.5)   # corrimão de aço
    R(ctx, -20, y0 - 30, W + 40, 30, hexc("#7C8190"), lw=0, seed=S.seed + 5, r=2)
    import cenarios2 as C2
    forma(ctx, [(-20, y0), (W + 20, y0), (W + 20, H + 20), (-20, H + 20)], hexc("#7A6F8A"), sombra=False, seed=S.seed + 7)
    for k in range(-6, 7):
        traco(ctx, [(W / 2 + (k * 80) * 0.7, y0), (W / 2 + k * 190, H + 20)], lw=3, alpha=0.25, seed=S.seed + 20 + k, amp=0.3)


def fundo_salao(ctx, S):
    y0 = CHAO["salao"]
    ctx.set_source_rgb(*hexc("#F1D9B0")); ctx.paint()
    R(ctx, -20, 0, W + 40, 110, hexc("#F4EFE6"), lw=0, seed=S.seed + 2, r=2)
    for k in range(0, 8):                                                               # bandeirinhas de festa presas na parede (faixa alta, baixa e fina)
        x = 60 + k * 140
        forma(ctx, [(x - 26, 130), (x + 26, 130), (x, 190)], [hexc("#E85A5A"), hexc("#F2C14E"), hexc("#3E9E9E"), hexc("#8E4FD6")][k % 4], sombra=False, lw=3, seed=S.seed + 40 + k, amp=0.3)
    traco(ctx, [(-10, 128), (W + 10, 128)], lw=3, seed=S.seed + 3, amp=0.5)
    # azulejo atrás do fogão e da pia
    for x0, x1 in ((330, 650), (760, 1060)):
        R(ctx, x0, 600, x1 - x0, y0 - 600 - 300, hexc("#FFFFFF"), lw=5, seed=S.seed + int(x0), r=4)
        for i in range(int((x1 - x0) / 60)):
            for j in range(3):
                ctx.rectangle(x0 + i * 60 + 2, 604 + j * 60, 56, 56)
        ctx.set_source_rgba(*hexc("#7FB6D9"), 0.35); ctx.set_line_width(3); ctx.stroke()
    R(ctx, -20, y0 - 34, W + 40, 34, hexc("#A57B4E"), lw=0, seed=S.seed + 6, r=2)
    import cenarios2 as C2
    C2._chao_perspectiva(ctx, S, y0, hexc("#C9B79A"))
    # porta do salão (esquerda, na parede, base no chão)
    R(ctx, 40, y0 - 760, 270, 760, hexc("#9A6A3E"), seed=S.seed + 9, r=6)
    R(ctx, 70, y0 - 720, 210, 300, hexc("#B07C4A"), lw=4, seed=S.seed + 10, r=4)
    R(ctx, 70, y0 - 390, 210, 330, hexc("#B07C4A"), lw=4, seed=S.seed + 11, r=4)
    E(ctx, 270, y0 - 340, 12, 12, hexc("#E8C46A"), lw=3, seed=S.seed + 12)
    # bancada com pia à direita (apoiada no chão)
    R(ctx, 760, y0 - 300, 300, 300, hexc("#8C7A57"), seed=S.seed + 13, r=4)
    R(ctx, 744, y0 - 330, 332, 40, hexc("#E7E1D6"), seed=S.seed + 14, r=6)
    R(ctx, 810, y0 - 326, 140, 26, hexc("#9AA3B2"), lw=4, seed=S.seed + 15, r=8)
    R(ctx, 770, y0 - 560, 280, 30, hexc("#7A5A3A"), lw=0, seed=S.seed + 16, r=2) if False else None


def frente_salao(ctx, S):
    """Primeiro plano: mesa comprida de festa com toalha (tampo em perspectiva) que tapa os pés de quem está atrás."""
    tc = S.tc
    _poly(ctx, [(80, 1640), (1000, 1640), (1100, 1780), (-20, 1780)], tc(hexc("#FFF6E6")), 6, (0, 8))
    _poly(ctx, [(-20, 1780), (1100, 1780), (1100, H + 30), (-20, H + 30)], tc(hexc("#F2E3C6")), 6)
    for k in range(7):
        x = -20 + k * 190
        _poly(ctx, [(x, 1780), (x + 60, 1780), (x + 48, H + 30), (x + 12, H + 30)], tc(hexc("#D9C7A0")), 3)
    ctx.save(); ctx.move_to(80, 1640); ctx.line_to(1000, 1640); ctx.line_to(1100, 1780); ctx.line_to(-20, 1780); ctx.close_path(); ctx.clip()
    g = cairo.LinearGradient(0, 1640, 0, 1780); g.add_color_stop_rgba(0, 0.5, 0.35, 0.1, 0.22); g.add_color_stop_rgba(1, 1, 1, 0.9, 0.1)
    ctx.set_source(g); ctx.paint(); ctx.restore()


def fundo_portaria(ctx, S):
    y0 = CHAO["portaria"]
    ctx.set_source_rgb(*hexc("#1E2540")); ctx.paint()
    for i in range(36):                                                                  # estrelas pequenas no céu (bem acima, longe do prédio)
        ctx.arc((i * 137) % 1080, 40 + (i * 53) % 240, 2 + i % 3, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.85, 0.7); ctx.fill()
    R(ctx, -20, 220, 1120, y0 - 220 - 250, hexc("#C9B8A3"), seed=S.seed + 2, r=2)       # fachada do prédio
    for r_ in range(3):
        for c_ in range(5):
            R(ctx, 70 + c_ * 200, 280 + r_ * 220, 110, 130, hexc("#FFD98A") if (r_ + c_) % 2 else hexc("#4A5578"), lw=4, seed=S.seed + 20 + r_ * 5 + c_, r=4)
    R(ctx, 20, y0 - 470, 560, 470, hexc("#8E96A6"), seed=S.seed + 5, r=6)                # portaria: moldura
    R(ctx, 56, y0 - 430, 230, 430, hexc("#FFE7B0"), lw=4, seed=S.seed + 6, r=4)          # porta de vidro acesa
    R(ctx, 306, y0 - 430, 230, 430, hexc("#FFE7B0"), lw=4, seed=S.seed + 7, r=4)
    traco(ctx, [(296, y0 - 430), (296, y0 - 10)], lw=5, seed=S.seed + 8, amp=0.4)
    R(ctx, 620, y0 - 330, 420, 330, hexc("#7C8190"), seed=S.seed + 9, r=6)                # guarita ao lado
    R(ctx, 646, y0 - 304, 368, 190, hexc("#FFE7B0"), lw=4, seed=S.seed + 10, r=4)
    R(ctx, 646, y0 - 110, 368, 110, hexc("#5E6475"), lw=4, seed=S.seed + 11, r=4)
    # calçada com meio-fio e rua com faixa
    forma(ctx, [(-20, y0), (W + 20, y0), (W + 20, y0 + 270), (-20, y0 + 270)], hexc("#A39EB0"), sombra=False, seed=S.seed + 12)
    for k in range(9):
        traco(ctx, [(k * 140, y0), (k * 140 - 30, y0 + 270)], lw=3, alpha=0.3, seed=S.seed + 30 + k, amp=0.3)
    R(ctx, -20, y0 + 270, W + 40, 44, hexc("#D6D2DC"), seed=S.seed + 13, r=2, lw=5)      # meio-fio
    forma(ctx, [(-20, y0 + 314), (W + 20, y0 + 314), (W + 20, H + 20), (-20, H + 20)], hexc("#3D3F4E"), sombra=False, seed=S.seed + 14)
    for k in range(4):
        R(ctx, 40 + k * 280, 1760, 150, 22, hexc("#EDE6D6"), lw=0, seed=S.seed + 40 + k, r=3)


CENARIOS_H = dict(corredor=(fundo_corredor, None), hall=(fundo_hall, frente_hall), elevador=(fundo_elevador, None), salao=(fundo_salao, frente_salao), portaria=(fundo_portaria, None))


# ============================================================ objetos
def desenha_porta_apto(ctx, st, t, pal, seed):
    """Porta de apartamento (270 x 760 = 70 cm x 2 m): `num`, `abre` 0 a 1 (dobradiça à esquerda), `olho` 0 a 1 (olho mágico escurece), `luz` (faixa de luz embaixo). Base em y +380."""
    num = str(st.get("num", "702")); ab = clamp(st.get("abre", 0.0))
    MAD = hexc("#F05D4E") if MISTO else globals()["MAD"]                                             # misto: porta coral chapada, batente marinho, sem brilho
    _poly(ctx, [(-158, -404), (158, -404), (158, 380), (-158, 380)], hexc("#26355C") if MISTO else hexc("#7C5A3A"), 6)            # batente
    if ab > 0.02 and st.get("interior") == "escuro":                                                 # dentro: apartamento às escuras, só a luz do abajur de lua
        R(ctx, -135, -380, 270, 760, hexc("#1B2238"), lw=0, seed=seed + 2, r=2)
        R(ctx, -135, 200, 270, 180, hexc("#3A2E3A"), lw=0, seed=seed + 3, r=2)
        if not MISTO:
            g = cairo.RadialGradient(70, 40, 6, 70, 40, 280); g.add_color_stop_rgba(0, 1, 0.85, 0.45, 0.75); g.add_color_stop_rgba(1, 1, 0.85, 0.45, 0)
            ctx.set_source(g); ctx.rectangle(-135, -380, 270, 760); ctx.fill()
        E(ctx, 80, 30, 26, 26, hexc("#FFE9A8"), lw=4, seed=seed + 4)
    elif ab > 0.02:                                                                                  # dentro: sala pequena e quente
        R(ctx, -135, -380, 270, 760, hexc("#F4C97A"), lw=0, seed=seed + 2, r=2)
        R(ctx, -135, 200, 270, 180, hexc("#B07C4A"), lw=0, seed=seed + 3, r=2)
        if not MISTO:
            g = cairo.RadialGradient(10, -200, 10, 10, -200, 360); g.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.55); g.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
            ctx.set_source(g); ctx.rectangle(-135, -380, 270, 760); ctx.fill()
        R(ctx, -50, 150, 150, 14, hexc("#7A4A2A"), lw=4, seed=seed + 4, r=3)                         # mesa de dois lugares com UM prato
        for x in (-34, 84):
            R(ctx, x - 5, 164, 10, 216, hexc("#7A4A2A"), lw=3, seed=seed + 5, r=2)
        E(ctx, 26, 140, 30, 8, hexc("#F5F7FB"), lw=3, seed=seed + 6)
        for x in (-70, 118):
            R(ctx, x - 14, 200, 28, 18, hexc("#B5523B"), lw=3, seed=seed + 7, r=3); R(ctx, x - 10, 218, 6, 162, hexc("#6B3A22"), lw=3, seed=seed + 8, r=2)
        R(ctx, -110, -300, 90, 110, hexc("#FFF0D0"), lw=4, seed=seed + 9, r=4); E(ctx, -65, -262, 16, 16, hexc("#E7B58B"), lw=3, seed=seed + 10)   # retrato na parede
    fol = 270 * (1 - 0.82 * ab)
    x0 = -135
    pts = [(x0, -380), (x0 + fol, -380 + (0 if ab < 0.02 else 24 * ab)), (x0 + fol, 380 - (0 if ab < 0.02 else 24 * ab)), (x0, 380)]
    _poly(ctx, pts, MAD, 6)
    if ab < 0.5:
        k = 1 - ab * 2
        _poly(ctx, [(x0 + 26, -350), (x0 + fol - 26, -350), (x0 + fol - 26, -50), (x0 + 26, -50)], escurece(MAD, 0.1), 4) if k > 0.5 else None
        _poly(ctx, [(x0 + 26, -30), (x0 + fol - 26, -30), (x0 + fol - 26, 330), (x0 + 26, 330)], escurece(MAD, 0.1), 4) if k > 0.5 else None
        if k > 0.3:                                                                                   # placa com o número (metal), olho mágico, maçaneta
            R(ctx, -66, -150, 132, 66, hexc("#E8C46A"), lw=5, seed=seed + 14, r=8)
            texto(ctx, num, 0, -102, 46, cor=INK, contorno=None, sombra=False, max_w=118)
            ctx.arc(0, -216, 15, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#B9C0CF")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.arc(0, -216, 8, 0, 2 * math.pi); ctx.set_source_rgba(0.1, 0.12, 0.2, 0.25 + 0.7 * clamp(st.get("olho", 0.0))); ctx.fill()
            E(ctx, 96, 20, 14, 14, hexc("#E8C46A"), lw=4, seed=seed + 15); R(ctx, 70, 14, 30, 12, hexc("#E8C46A"), lw=3, seed=seed + 16, r=5)
            if not MISTO:
                _brilho(ctx, -96, -100, 6, 120, 0.25, 0.1)
    if st.get("luz") and ab < 0.1 and MISTO:                                                          # misto: faixa de luz chapada
        ctx.rectangle(-132, 356, 264, 24); ctx.set_source_rgb(*hexc("#F5C033")); ctx.fill()
    elif st.get("luz") and ab < 0.1:                                                                    # luz amarela por baixo da porta
        g = cairo.LinearGradient(0, 380, 0, 330); g.add_color_stop_rgba(0, 1, 0.85, 0.35, 0.95); g.add_color_stop_rgba(1, 1, 0.85, 0.35, 0)
        ctx.set_source(g); ctx.rectangle(-132, 330, 264, 50); ctx.fill()
    return {"corpo": (-158, -404, 158, 380)}


def desenha_capacho(ctx, st, t, pal, seed):
    """Capacho gasto de entrada (no chão, em perspectiva). Base em y +14."""
    forma(ctx, [(-120, -8), (120, -8), (140, 14), (-140, 14)], hexc("#8A6B4A"), sombra=False, lw=5, seed=seed + 1, amp=0.4)
    for k in range(7):
        traco(ctx, [(-100 + k * 33, -2), (-108 + k * 36, 10)], lw=3, cor=hexc("#5E4630"), alpha=0.7, seed=seed + 4 + k, amp=0.3)
    return {"corpo": (-140, -8, 140, 14)}


def desenha_panfletos(ctx, st, t, pal, seed):
    """Panfletos amontoados no chão encostados na porta. Base em y +8."""
    for k, (x, y, c) in enumerate(((-50, -2, "#FFE066"), (-10, -8, "#7FD6A8"), (30, -4, "#FF9AA8"), (60, 0, "#9AC8FF"))):
        forma(ctx, [(x - 34, y - 14), (x + 30, y - 18), (x + 40, y + 8), (x - 26, y + 10)], hexc(c), sombra=False, lw=3, seed=seed + k, amp=0.5)
        traco(ctx, [(x - 20, y - 6), (x + 24, y - 8)], lw=2, alpha=0.5, seed=seed + 9 + k, amp=0.2)
    return {"corpo": (-90, -30, 100, 10)}


def desenha_sapateira(ctx, st, t, pal, seed):
    """Sapateira de madeira encostada na parede (60 cm de largura, 1 m de altura) com tênis nas prateleiras. Base em y +110."""
    R(ctx, -110, -110, 220, 220, MAD, seed=seed + 1, r=6)
    for y in (-40, 30):
        R(ctx, -100, y, 200, 12, MAD_E, lw=3, seed=seed + 2 + int(y), r=3)
    for k, (x, c) in enumerate(((-60, "#E5392E"), (0, "#3E9E9E"), (60, "#F2C14E"))):
        forma(ctx, [(x - 28, -40), (x + 20, -52), (x + 36, -40), (x + 34, -28), (x - 28, -28)], hexc(c), sombra=False, lw=4, seed=seed + 10 + k, amp=0.4)
    R(ctx, -90, 120 - 14, 20, 14, MAD_E, lw=3, seed=seed + 30, r=2); R(ctx, 70, 120 - 14, 20, 14, MAD_E, lw=3, seed=seed + 31, r=2)
    return {"corpo": (-110, -110, 110, 110)}


def desenha_panela(ctx, st, t, pal, seed):
    """Panela grande de alumínio (31 cm): corpo, duas alças, tampa opcional. `agua` 0-1 (nível), `fervendo`, `pedra` (pedra visível no fundo), `vapor`, `cheia`. Base em y +44."""
    ag = clamp(st.get("agua", 0.0)); fe = clamp(st.get("fervendo", 0.0))
    forma(ctx, [(-60, -34), (60, -34), (62, 40), (50, 46), (-50, 46), (-62, 40)], ALU, sombra=False, lw=5, seed=seed + 1, amp=0.4, sombreado=0.14)
    for sx in (-1, 1):
        R(ctx, sx * 62 - (9 if sx > 0 else 21) + (0 if sx > 0 else 0), -18, 30 if False else 30, 12, ALU_E, lw=4, seed=seed + 3 + sx, r=5)
    E(ctx, 0, -34, 60, 13, hexc("#707687"), lw=5, seed=seed + 5)                                     # boca da panela (dentro)
    if ag > 0.02 or st.get("pedra"):
        E(ctx, 0, -34 + (1 - ag) * 4, 52, 9.5, hexc("#9FD4F0") if ag > 0.02 else hexc("#4A4E5C"), lw=0, seed=seed + 6)
    if st.get("pedra"):
        forma(ctx, pts_elipse(6, -33, 17, 7, 14), hexc("#8D8F99"), sombra=False, lw=3, seed=seed + 7, amp=0.3)
    if fe > 0.05:
        for k in range(5):
            r_ = 3 + (k % 3); ctx.arc(-34 + k * 17 + math.sin(t * 8 + k) * 3, -36 - abs(math.sin(t * 6 + k * 1.3)) * 8 * fe, r_, 0, 2 * math.pi)
            ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    if st.get("vapor"):
        for k in range(3):
            u = (t * 0.6 + k / 3) % 1.0
            ctx.arc(-24 + k * 24 + math.sin(u * 6 + k) * 8, -50 - u * 120, 12 + u * 14, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.35 * (1 - u)); ctx.fill()
    _brilho(ctx, -38, 4, 5, 26, 0.5, 0.05)
    return {"corpo": (-90, -60, 90, 46)}


def desenha_pedra(ctx, st, t, pal, seed):
    """Pedra cinza lisa do tamanho de um punho (10 cm). Base em y +14. `molhada` 0-1 deixa brilhante."""
    forma(ctx, [(-20, 8), (-18, -8), (-4, -14), (14, -10), (20, 4), (10, 14), (-12, 14)], hexc("#8E919C"), sombra=False, lw=4, seed=seed + 1, amp=0.3, sombreado=0.18)
    _brilho(ctx, -6, -5, 8, 3.5, 0.35 + 0.4 * clamp(st.get("molhada", 0.0)), -0.4)
    return {"corpo": (-20, -14, 20, 14)}


def desenha_concha(ctx, st, t, pal, seed):
    """Concha de madeira (35 cm, cabo longo). Origem na colher; o cabo sobe para a direita. Base 0 (apoiada na mão ou na panela)."""
    traco(ctx, [(0, 0), (60, -34), (112, -66)], lw=11, cor=hexc("#6B4526"), seed=seed + 1, amp=0.2)
    traco(ctx, [(0, 0), (60, -34), (112, -66)], lw=6, cor=hexc("#B07C4A"), seed=seed + 2, amp=0.2)
    forma(ctx, pts_elipse(-6, 6, 22, 16, 14), hexc("#B07C4A"), sombra=False, lw=5, seed=seed + 3, amp=0.3, sombreado=0.2)
    E(ctx, -6, 2, 15, 8, hexc("#D9A066") if not st.get("sopa") else hexc("#E8A24A"), lw=0, seed=seed + 4)
    return {"corpo": (-30, -70, 114, 24)}


def desenha_saleiro(ctx, st, t, pal, seed):
    """Saleiro de cozinha de vidro com tampa vermelha (12 cm). Base em y +24."""
    R(ctx, -14, -12, 28, 36, hexc("#EAF4FA"), lw=4, seed=seed + 1, r=8)
    R(ctx, -11, 10, 22, 12, hexc("#FFFFFF"), lw=0, seed=seed + 2, r=3)
    R(ctx, -15, -26, 30, 16, hexc("#E5392E"), lw=4, seed=seed + 3, r=6)
    for dx in (-5, 0, 5):
        ctx.arc(dx, -19, 1.8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    _brilho(ctx, -7, 2, 2.5, 10, 0.6, 0.05)
    return {"corpo": (-16, -28, 16, 24)}


def desenha_saquinho_cenoura(ctx, st, t, pal, seed):
    """Saquinho de pano com 3 cenouras (laranja, rama verde), 25 cm. Base em y +30."""
    for k, dx in enumerate((-18, 0, 18)):
        forma(ctx, [(dx - 8, -2), (dx + 8, -2), (dx + 2, 24), (dx - 2, 24)], hexc("#F28C28"), sombra=False, lw=3, seed=seed + k, amp=0.3)
        for j in (-1, 0, 1):
            traco(ctx, [(dx, -2), (dx + j * 10, -22 - abs(j) * 4)], lw=4, cor=hexc("#3E9E4F"), seed=seed + 5 + k * 3 + j, amp=0.3)
    forma(ctx, [(-40, 4), (40, 4), (44, 30), (-44, 30)], hexc("#E8D7B0"), sombra=False, lw=4, seed=seed + 20, amp=0.4)
    return {"corpo": (-44, -30, 44, 30)}


def desenha_legumes(ctx, st, t, pal, seed):
    """Legume desenhado (`qual`: batata, cebola, couve, linguica). Base em y +22."""
    q = st.get("qual", "batata")
    if q == "batata":
        forma(ctx, pts_elipse(0, 4, 24, 17, 14), hexc("#C9A066"), sombra=False, lw=4, seed=seed + 1, amp=0.4, sombreado=0.14)
        for dx, dy in ((-8, 0), (6, 6), (10, -4)):
            ctx.arc(dx, dy, 2, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#8A6B3A")); ctx.fill()
    elif q == "cebola":
        forma(ctx, [(-22, 6), (-12, -10), (0, -20), (12, -10), (22, 6), (10, 20), (-10, 20)], hexc("#D9A8E8"), sombra=False, lw=4, seed=seed + 2, amp=0.3, sombreado=0.14)
        traco(ctx, [(0, -20), (2, -34)], lw=4, cor=hexc("#C9A066"), seed=seed + 3, amp=0.2)
        for dx in (-9, 0, 9):
            traco(ctx, [(dx * 0.4, -16), (dx, 16)], lw=2, alpha=0.5, seed=seed + 4, amp=0.2)
    elif q == "couve":
        for k in range(6):
            a = -math.pi + k * math.pi / 5
            forma(ctx, [(0, 20), (36 * math.cos(a) - 8, 16 + 44 * math.sin(a)), (36 * math.cos(a) + 8, 16 + 44 * math.sin(a))], hexc("#3E9E4F") if k % 2 else hexc("#58B368"), sombra=False, lw=3, seed=seed + 5 + k, amp=0.3)
        forma(ctx, [(-10, 22), (10, 22), (7, 4), (-7, 4)], hexc("#2F7F3E"), sombra=False, lw=3, seed=seed + 12, amp=0.3)
    else:
        forma(ctx, [(-34, 10), (-22, -6), (22, -6), (34, 10), (22, 22), (-22, 22)], hexc("#C0504A"), sombra=False, lw=4, seed=seed + 6, amp=0.3, sombreado=0.14)
        for dx in (-14, 0, 14):
            traco(ctx, [(dx, 0), (dx + 2, 16)], lw=2, cor=hexc("#E8A09A"), alpha=0.7, seed=seed + 7, amp=0.2)
    return {"corpo": (-40, -36, 40, 24)}


def desenha_tigela(ctx, st, t, pal, seed):
    """Tigela de louça (15 cm), `cor`, com ou sem `sopa`. Base em y +22."""
    cor = hexc(st.get("cor", "#6FA8DC"))
    forma(ctx, [(-30, -8), (30, -8), (24, 18), (14, 22), (-14, 22), (-24, 18)], cor, sombra=False, lw=4, seed=seed + 1, amp=0.3, sombreado=0.14)
    E(ctx, 0, -8, 30, 7, hexc("#E8A24A") if st.get("sopa") else escurece(cor, 0.25), lw=4, seed=seed + 2)
    _brilho(ctx, -16, 5, 3, 9, 0.5, 0.1)
    return {"corpo": (-30, -16, 30, 22)}


def desenha_prato_sopa(ctx, st, t, pal, seed):
    """Prato fundo de louça branca com sopa fumegante (24 cm). Base em y +10; `vapor`."""
    E(ctx, 0, 0, 46, 10, hexc("#F5F7FB"), lw=4, seed=seed + 1)
    E(ctx, 0, -2, 34, 6.5, hexc("#E8A24A"), lw=3, seed=seed + 2)
    for dx, dy in ((-12, -3), (8, -4), (14, -1)):
        ctx.arc(dx, dy, 2.4, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#F28C28")); ctx.fill()
    if st.get("vapor", True):
        for k in range(3):
            u = (t * 0.7 + k / 3) % 1.0
            ctx.arc(-14 + k * 14 + math.sin(u * 6 + k) * 6, -12 - u * 70, 8 + u * 9, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.45 * (1 - u)); ctx.fill()
    return {"corpo": (-46, -20, 46, 10)}


def desenha_fogao(ctx, st, t, pal, seed):
    """Fogão de duas bocas em cima de um balcão (1 m de altura), encostado na parede; `chama` 0-1 acende a boca da esquerda. Base em y +230."""
    R(ctx, -150, -60, 300, 290, hexc("#E7E4EC"), seed=seed + 1, r=6)
    R(ctx, -134, 60, 268, 150, hexc("#B9B7C2"), lw=4, seed=seed + 2, r=6)                            # porta do forno
    R(ctx, -100, 76, 200, 16, hexc("#8D93A3"), lw=3, seed=seed + 3, r=6)
    R(ctx, -150, -80, 300, 40, hexc("#4A4E5C"), seed=seed + 4, r=8)                                  # tampo
    for x in (-70, 70):
        E(ctx, x, -82, 46, 10, hexc("#2B2E3A"), lw=4, seed=seed + 5 + int(x))
    for x in (-100, -50, 50, 100):
        E(ctx, x, 20, 11, 11, hexc("#2B2E3A"), lw=3, seed=seed + 9 + int(x))
    if st.get("chama", 0) > 0.05:
        for k in range(8):
            a = k * math.pi / 4
            forma(ctx, [(-70 + 30 * math.cos(a), -84 + 6 * math.sin(a)), (-70 + 40 * math.cos(a + 0.2), -92 + 7 * math.sin(a)), (-70 + 20 * math.cos(a), -98)], hexc("#4DA3FF"), sombra=False, lw=0, seed=seed + 20 + k, amp=0.2)
    return {"corpo": (-150, -100, 150, 230)}


def desenha_escaninhos(ctx, st, t, pal, seed):
    """Parede de escaninhos de correio: 4 colunas x 7 andares (101 a 704), cada caixinha só com o número. `lurdes` 0-1: papelzinho 'Lurdes' à mão no 702. Centro na origem; ~560 x 700 px."""
    placa, caixa, fenda = ((hexc("#26355C"), hexc("#F4EBDC"), hexc("#9ED8CE")) if MISTO          # misto: placa marinho, caixinhas creme, fenda teal clara
                           else (hexc("#6E7380"), hexc("#B9BFCB"), hexc("#8D93A3")))
    R(ctx, -290, -360, 580, 720, placa, seed=seed + 1, r=8)
    for r_ in range(7):
        for c_ in range(4):
            x = -272 + c_ * 140; y = 330 - (r_ + 1) * 96
            n = f"{r_ + 1}0{c_ + 1}"
            R(ctx, x, y, 128, 84, caixa, lw=3, seed=seed + 10 + r_ * 4 + c_, r=4)
            R(ctx, x + 6, y + 6, 116, 42, fenda, lw=2, seed=seed + 50 + r_ * 4 + c_, r=3)
            texto(ctx, n, x + 64, y + 72, 22, cor=INK, contorno=None, sombra=False, max_w=70)
            if n == "702" and st.get("lurdes", 0) > 0.05:
                ctx.save(); ctx.translate(x + 64, y + 28); ctx.rotate(-0.06)
                R(ctx, -50, -20, 100, 40, hexc("#FFF6C8"), lw=3, seed=seed + 99, r=3, sombra=True, sombra_off=(3, 4))
                texto(ctx, "Lurdes", 0, 8, 26, cor=hexc("#2A2342"), contorno=None, sombra=False, max_w=92)
                ctx.restore()
    return {"corpo": (-290, -360, 290, 360)}


def desenha_painel_elevador(ctx, st, t, pal, seed):
    """Painel de botões do elevador (andares 1 a 7) numa placa de aço. `andar` aceso. Centro na origem; ~120 x 360 px."""
    R(ctx, -60, -180, 120, 360, hexc("#26355C") if MISTO else hexc("#8D93A3"), seed=seed + 1, r=10)
    R(ctx, -40, -164, 80, 40, INK, lw=3, seed=seed + 2, r=6)
    texto(ctx, str(st.get("andar", 3)), 0, -134, 30, cor=hexc("#FF6B5B"), contorno=None, sombra=False)
    for i in range(7):
        x = -22 + (i % 2) * 44; y = -92 + (i // 2) * 62
        E(ctx, x, y, 17, 17, hexc("#FFD23F") if (i + 1) == st.get("andar", 3) else hexc("#F4EBDC" if MISTO else "#E8EAF0"), lw=3, seed=seed + 5 + i)
        texto(ctx, str(7 - i if False else i + 1), x, y + 8, 20, cor=INK, contorno=None, sombra=False)
    return {"corpo": (-60, -180, 60, 180)}


def desenha_bengala(ctx, st, t, pal, seed):
    """Bengala de madeira com cabo curvo (86 cm). Base em y +166 (ponteira no chão)."""
    traco(ctx, [(0, 160), (0, -120)], lw=12, cor=INK, seed=seed + 1, amp=0.1)
    traco(ctx, [(0, 160), (0, -120)], lw=7, cor=hexc("#B07C4A"), seed=seed + 2, amp=0.1)
    ctx.arc(14, -120, 14, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    ctx.arc(14, -120, 14, math.pi, 2 * math.pi); ctx.set_source_rgb(*hexc("#B07C4A")); ctx.set_line_width(7); ctx.stroke()
    R(ctx, -5, 152, 10, 14, hexc("#444A57"), lw=3, seed=seed + 3, r=3)
    return {"corpo": (-10, -140, 30, 166)}


def desenha_pia(ctx, st, t, pal, seed):
    """Torneira de pia de salão com jato d'água (`agua` 0-1) e a bacia. Origem no bico da torneira; ~100 x 120 px."""
    traco(ctx, [(0, 70), (0, -10), (30, -34), (62, -30), (66, -8)], lw=12, cor=INK, seed=seed + 1, amp=0.2)
    traco(ctx, [(0, 70), (0, -10), (30, -34), (62, -30), (66, -8)], lw=7, cor=hexc("#C9CED8"), seed=seed + 2, amp=0.2)
    if st.get("agua", 1) > 0.05:
        for k in range(5):
            u = (t * 3 + k / 5) % 1.0
            ctx.arc(66 + math.sin(k) * 2, -4 + u * 70, 4, 0, 2 * math.pi); ctx.set_source_rgba(0.6, 0.85, 1, 0.9 * (1 - u * 0.5)); ctx.fill()
        R(ctx, 62, -6, 8, 74, hexc("#B7E1FF"), lw=0, seed=seed + 4, r=3)
    return {"corpo": (-10, -40, 80, 70)}


def desenha_carro_rua(ctx, st, t, pal, seed):
    """Carro popular estacionado NA rua (4,2 m x 1,5 m), visto de lado, rodas apoiadas na rua. Base em y +96; ~540 px de comprimento."""
    cor = hexc(st.get("cor", "#E85A5A"))
    forma(ctx, [(-270, 60), (-270, 0), (-200, -20), (-120, -90), (80, -90), (170, -20), (260, -4), (270, 60)], cor, sombra=False, lw=6, seed=seed + 1, amp=0.5, sombreado=0.12)
    forma(ctx, [(-110, -80), (-60, -80), (-60, -24), (-186, -24)], hexc("#BFE4F5"), sombra=False, lw=4, seed=seed + 2, amp=0.3)
    forma(ctx, [(-40, -80), (74, -80), (150, -24), (-40, -24)], hexc("#BFE4F5"), sombra=False, lw=4, seed=seed + 3, amp=0.3)
    for x in (-150, 150):
        E(ctx, x, 62, 44, 44, hexc("#2B2E3A"), lw=5, seed=seed + 4 + int(x)); E(ctx, x, 62, 20, 20, hexc("#C9CED8"), lw=3, seed=seed + 7 + int(x))
    R(ctx, 236, 6, 30, 22, hexc("#FFE7B0"), lw=3, seed=seed + 12, r=6)
    return {"corpo": (-270, -90, 270, 106)}


def desenha_pano_prato(ctx, st, t, pal, seed):
    """Pano de prato xadrez pendurado na bancada (sobre a bancada). Centro na origem; ~90 x 70."""
    R(ctx, -45, -35, 90, 70, hexc("#FFFFFF"), lw=4, seed=seed + 1, r=4)
    for i in range(4):
        ctx.rectangle(-45 + i * 24, -35, 12, 70)
    ctx.set_source_rgba(*hexc("#E5392E"), 0.55); ctx.fill()
    return {"corpo": (-45, -35, 45, 35)}


def desenha_papel_lurdes(ctx, st, t, pal, seed):
    return {"corpo": (0, 0, 1, 1)}


def desenha_bolso(ctx, st, t, pal, seed):
    """Bolso de camisa DESENHADO (remendo com costura) para guardar a pedra: `pedra` 0-1 = quanto da pedra já está dentro (1 = só a ponta aparece). Centro na origem; ~130 x 130 px."""
    k = clamp(st.get("pedra", 0.0))
    if k > 0.05:
        forma(ctx, [(-24, -34 - (1 - k) * 22), (4, -42 - (1 - k) * 22), (30, -24 - (1 - k) * 22), (26, -6), (-22, -6)], hexc("#8E919C"), sombra=False, lw=4, seed=seed + 1, amp=0.3, sombreado=0.18)
        _brilho(ctx, -4, -22 - (1 - k) * 22, 8, 3.5, 0.4, -0.4)
    forma(ctx, [(-52, -12), (52, -12), (52, 46), (0, 64), (-52, 46)], hexc("#2F6A9E"), sombra=False, lw=5, seed=seed + 2, amp=0.3, sombreado=0.1)
    traco(ctx, [(-44, -3), (44, -3)], lw=3, cor=hexc("#9CC3E6"), alpha=0.8, seed=seed + 3, amp=0.2)
    traco(ctx, [(-44, -3), (-44, 42), (0, 56), (44, 42), (44, -3)], lw=2.5, cor=hexc("#9CC3E6"), alpha=0.7, seed=seed + 4, amp=0.2)
    return {"corpo": (-52, -40, 52, 64)}


DESENHOS_PREDIO_H = {"porta_apto": desenha_porta_apto, "capacho": desenha_capacho, "panfletos": desenha_panfletos, "sapateira": desenha_sapateira, "panela": desenha_panela,
                     "pedra": desenha_pedra, "concha": desenha_concha, "saleiro": desenha_saleiro, "saquinho_cenoura": desenha_saquinho_cenoura, "legumes": desenha_legumes,
                     "tigela": desenha_tigela, "prato_sopa": desenha_prato_sopa, "fogao": desenha_fogao, "escaninhos": desenha_escaninhos, "painel_elevador": desenha_painel_elevador,
                     "bengala": desenha_bengala, "pia": desenha_pia, "carro_rua": desenha_carro_rua, "pano_prato": desenha_pano_prato, "bolso": desenha_bolso}


def registra(C2):
    for nome, (f, fr) in CENARIOS_H.items():
        d = dict(fundo=f, ancoras={"chao": {"x": 540, "chao": CHAO[nome], "escala": 1.0}})
        if fr:
            d["frente"] = fr
        C2.CENARIOS[nome] = d
        C2.ASSENTOS[nome] = set()
        C2.HALOS[nome] = []


def registra_quarto(C2):
    """Quarto do bebê (ep027): cenário `quarto_bebe` + carrinho, forro_cai, bebe_colo... (kit2d/quarto_bebe.py)."""
    import quarto_bebe
    DESENHOS_PREDIO_H.update(quarto_bebe.DESENHOS_QUARTO_BEBE)
    quarto_bebe.registra(C2)
