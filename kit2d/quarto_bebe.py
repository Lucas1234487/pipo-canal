"""Quarto do bebê (interior do apto 303, à noite) do pilar H (ep027, 2026-12-02_H, o caramelo e o forro): cenário `quarto_bebe` + objetos desenhados (forma + 2 tons + brilho).
Cenário: forro de gesso branco no alto (nada pendurado), parede verde-água, rodapé, berço branco encostado na parede, janela com cortina e lua, cômoda com abajur de lua (luz quente pintada), tapete e chão de tábuas.
Superfícies (y de mundo): piso 0 (chão y 1300), comoda 1010. O lugar onde o carrinho ficava: tapete, x ~540 (CARRINHO_X).
Objetos (BASE_SOMBRA = y local do apoio):
  carrinho (moisés de carrinho: capota verde-oliva, alça preta, touca amarela do bebê dormindo; `dir` 1/-1 (frente), `alca` px de alça preta saindo da frente, `roda` rad (rodas giram); 300 px = 80 cm),
  forro_cai (origem no ponto do forro acima do carrinho: `rach` 0-1 rachadura que cresce, `fio` 0-1 fiapo de pó, `queda` 0-1 placas de gesso caem e se espalham no chão (QUARTO VAZIO), `po` 0-1 nuvem de pó, `marcas` 0-1 marcas das rodas no tapete),
  bebe_colo (bebê de touca amarela dormindo enrolado numa manta, `acordado` 0-1: abre os olhos e estende a mãozinha), abaixo_assinado (quadro de cortiça com folha e assinaturas), moldura_rec (moldura de gravação de celular: REC vermelho que pisca, cantos),
  tela_enquete (celular em pé com enquete: `titulo`, `sim` 0-1, `nao`), gravura_gelert (gravura de livro antigo: castelo, cão deitado ao lado de um berço de madeira, homem de capa de costas, lápide GELERT), cracha_sindico (crachá desenhado)."""
import math
import cairo
from estilo import (MISTO, W, H, INK, BRANCO, AMARELO, VERMELHO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp)
from escrivaninha import _brilho, _poly

CHAO_Q = 1300
CARRINHO_X = 540
BASE_SOMBRA = {"carrinho": (130, 175), "tela_enquete": (250, 100)}
REAL_CM = {"carrinho": (310, 80)}


def R(ctx, x, y, w, h, cor, lw=5, seed=1, r=6, **kw):
    forma(ctx, pts_ret(x, y, w, h, r), cor, sombra=False, lw=lw, seed=seed, amp=0.4, **kw)


def E(ctx, cx, cy, rx, ry, cor, lw=5, seed=1, **kw):
    forma(ctx, pts_elipse(cx, cy, rx, ry, 20), cor, sombra=False, lw=lw, seed=seed, amp=0.4, **kw)


def _glow(ctx, x, y, r, rgb, a):
    g = cairo.RadialGradient(x, y, 6, x, y, r); g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()


# ============================================================ cenário
def fundo_quarto(ctx, S):
    y0 = CHAO_Q
    ctx.set_source_rgb(*hexc("#4F8F8A")); ctx.paint()                                       # parede verde-água (à noite)
    for k in range(-1, 6):                                                                   # listras sutis da parede
        ctx.rectangle(k * 230 + 40, 170, 90, y0 - 170)
    ctx.set_source_rgba(*hexc("#6FB0A8"), 0.28); ctx.fill()
    _poly(ctx, [(-20, -10), (W + 20, -10), (W + 20, 300), (-20, 300)], hexc("#EEEBE2"), 0); ctx.new_path()               # FORRO de gesso (só ele no alto), em perspectiva
    for k in range(-2, 5):                                                                    # emendas das placas do forro convergindo para o fundo
        traco(ctx, [(540 + (k * 300 - 540) * 0.45, 300), (k * 300 + 150 - 100, -10)], lw=3, alpha=0.22, seed=S.seed + 60 + k, amp=0.4)
    traco(ctx, [(-10, 150), (W + 10, 150)], lw=3, alpha=0.2, seed=S.seed + 61, amp=0.4)
    g = cairo.LinearGradient(0, 0, 0, 300); g.add_color_stop_rgba(0, 0.1, 0.1, 0.25, 0.38); g.add_color_stop_rgba(1, 0.1, 0.1, 0.25, 0.05)
    ctx.rectangle(0, 0, W, 300); ctx.set_source(g); ctx.fill()
    traco(ctx, [(-10, 300), (W + 10, 300)], lw=6, seed=S.seed + 3, amp=0.6)
    R(ctx, -20, y0 - 34, W + 40, 34, hexc("#F2EFE6"), lw=0, seed=S.seed + 4, r=2)         # rodapé
    traco(ctx, [(-10, y0 - 34), (W + 10, y0 - 34)], lw=5, seed=S.seed + 5, amp=0.6)
    import cenarios2 as C2
    C2._chao_perspectiva(ctx, S, y0, hexc("#B98A5E"))
    # janela com lua e cortina
    R(ctx, 596, 330, 220, 400, hexc("#F2EFE6"), seed=S.seed + 6, r=8)
    R(ctx, 614, 348, 184, 364, hexc("#1D2748"), lw=4, seed=S.seed + 7, r=4)
    E(ctx, 730, 420, 26, 26, hexc("#FFF3B8"), lw=3, seed=S.seed + 8); E(ctx, 742, 412, 22, 22, hexc("#1D2748"), lw=0, seed=S.seed + 9)
    for k in range(7):
        ctx.arc(630 + (k * 53) % 150, 380 + (k * 71) % 280, 2.5, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 0.85, 0.8); ctx.fill()
    traco(ctx, [(706, 348), (706, 712)], lw=5, seed=S.seed + 10, amp=0.3); traco(ctx, [(614, 530), (798, 530)], lw=5, seed=S.seed + 11, amp=0.3)
    traco(ctx, [(560, 312), (850, 312)], lw=10, cor=INK, seed=S.seed + 14, amp=0.2); traco(ctx, [(560, 312), (850, 312)], lw=5, cor=hexc("#C9A066"), seed=S.seed + 15, amp=0.2)   # varão
    E(ctx, 556, 312, 12, 12, hexc("#C9A066"), lw=4, seed=S.seed + 16); E(ctx, 854, 312, 12, 12, hexc("#C9A066"), lw=4, seed=S.seed + 17)
    for x0_, x1_ in ((592, 656), (756, 820)):                                               # cortinas presas ao varão, caindo em linha reta até quase a cômoda
        _poly(ctx, [(x0_, 318), (x1_, 318), (x1_ + 6, 900), (x0_ - 6, 900)], hexc("#F2A99A"), 5)
        for k in range(1, 4):
            traco(ctx, [(x0_ + k * (x1_ - x0_) / 4, 322), (x0_ + k * (x1_ - x0_) / 4 + 2, 892)], lw=3, cor=hexc("#C9786A"), alpha=0.7, seed=S.seed + 18 + k, amp=0.3)
    # berço branco encostado na parede (esquerda), apoiado no chão
    for x in (60, 440):
        R(ctx, x - 14, 1180, 28, 120, hexc("#E9E4D8"), lw=4, seed=S.seed + int(x), r=4)
    R(ctx, 56, 1030, 400, 54, hexc("#9CC3E6"), lw=4, seed=S.seed + 14, r=10)               # colchão com manta
    R(ctx, 56, 820, 400, 30, hexc("#F7F3EA"), seed=S.seed + 15, r=8)
    R(ctx, 56, 1100, 400, 30, hexc("#F7F3EA"), seed=S.seed + 16, r=8)
    for k in range(11):
        R(ctx, 70 + k * 38, 850, 16, 250, hexc("#F7F3EA"), lw=4, seed=S.seed + 20 + k, r=6)
    R(ctx, 40, 740, 40, 430, hexc("#F7F3EA"), seed=S.seed + 17, r=8); R(ctx, 436, 740, 40, 430, hexc("#F7F3EA"), seed=S.seed + 18, r=8)
    # cômoda (direita) com abajur de lua em cima
    R(ctx, 770, 1010, 300, 290, hexc("#D9B27C"), seed=S.seed + 30, r=6)
    for j in range(3):
        R(ctx, 790, 1030 + j * 86, 260, 72, hexc("#E6C694"), lw=4, seed=S.seed + 31 + j, r=6); E(ctx, 920, 1066 + j * 86, 9, 9, hexc("#8A5A33"), lw=3, seed=S.seed + 35 + j)
    R(ctx, 756, 990, 328, 28, hexc("#C79A62"), seed=S.seed + 38, r=6)
    R(ctx, 906, 940, 24, 52, hexc("#EDE6D6"), lw=4, seed=S.seed + 40, r=4)
    E(ctx, 918, 890, 44, 44, hexc("#FFE9A8"), lw=5, seed=S.seed + 41); E(ctx, 932, 882, 38, 38, hexc("#FFF6D6"), lw=0, seed=S.seed + 42)   # lua de abajur
    _glow(ctx, 918, 890, 520, (1.0, 0.82, 0.45), 0.34)
    # tapete oval onde ficava o carrinho
    forma(ctx, pts_elipse(540, 1440, 340, 74, 28), hexc("#F2C9A0"), sombra=False, lw=5, seed=S.seed + 50, amp=0.5)
    forma(ctx, pts_elipse(540, 1440, 270, 52, 28), hexc("#EAB07F"), sombra=False, lw=0, seed=S.seed + 51, amp=0.4)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, 0.03, 0.05, 0.2, 0.45); g.add_color_stop_rgba(0.6, 0.03, 0.05, 0.2, 0.22); g.add_color_stop_rgba(1, 0.03, 0.05, 0.2, 0.10)
    ctx.rectangle(0, 0, W, H); ctx.set_source(g); ctx.fill()                               # noite
    _glow(ctx, 918, 890, 460, (1.0, 0.8, 0.4), 0.30)                                         # a luz do abajur por cima da noite


# ============================================================ objetos
def desenha_carrinho(ctx, st, t, pal, seed):
    """Moisés de carrinho de bebê (80 cm de comprimento, 95 cm com a alça): chassi, 2 rodas, moisés creme, capota verde-oliva, alça preta, bebê de touca amarela dormindo. Base em y +130."""
    d = 1 if st.get("dir", 1) >= 0 else -1
    ctx.save(); ctx.scale(d, 1)
    rot = st.get("roda", 0.0)
    PRETO = hexc("#2B2630"); OLIVA = hexc("#6B7A3A"); CREME = hexc("#EADDBC")
    traco(ctx, [(-120, 78), (-30, 20), (60, 20), (130, 78)], lw=14, cor=INK, seed=seed + 1, amp=0.2)
    traco(ctx, [(-120, 78), (-30, 20), (60, 20), (130, 78)], lw=8, cor=hexc("#C9CED8"), seed=seed + 2, amp=0.2)
    for x in (-118, 126):
        E(ctx, x, 90, 40, 40, hexc("#2B2E3A"), lw=6, seed=seed + 3 + int(x))
        E(ctx, x, 90, 18, 18, hexc("#C9CED8"), lw=4, seed=seed + 5 + int(x))
        ctx.save(); ctx.translate(x, 90); ctx.rotate(rot)
        traco(ctx, [(-16, 0), (16, 0)], lw=4, cor=INK, seed=seed + 9, amp=0.1); traco(ctx, [(0, -16), (0, 16)], lw=4, cor=INK, seed=seed + 10, amp=0.1)
        ctx.restore()
    # moisés (casco) com bebê
    forma(ctx, [(-160, -34), (150, -34), (136, 36), (100, 56), (-100, 56), (-146, 36)], CREME, sombra=False, lw=6, seed=seed + 12, amp=0.5, sombreado=0.12)
    traco(ctx, [(-150, -8), (140, -8)], lw=4, cor=hexc("#B9A57C"), alpha=0.8, seed=seed + 13, amp=0.3)
    E(ctx, 18, -44, 118, 26, hexc("#F4F0E4"), lw=5, seed=seed + 14)                           # manta
    E(ctx, 52, -52, 30, 28, hexc("#F2C9A0"), lw=4, seed=seed + 15)                              # rostinho
    forma(ctx, [(22, -52), (36, -86), (66, -90), (86, -62), (76, -52)], hexc("#FFD23F"), sombra=False, lw=5, seed=seed + 16, amp=0.3, sombreado=0.12)   # touca amarela
    traco(ctx, [(42, -50), (50, -46)], lw=3, seed=seed + 17, amp=0.1); traco(ctx, [(60, -50), (68, -46)], lw=3, seed=seed + 18, amp=0.1)       # olhinhos fechados
    ctx.arc(46, -40, 5, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.5, 0.5, 0.5); ctx.fill()
    # capota verde-oliva (atrás, sobre a cabeceira) e alça preta
    forma(ctx, [(-160, -34), (-150, -120), (-96, -150), (-36, -116), (-24, -34)], OLIVA, sombra=False, lw=6, seed=seed + 20, amp=0.5, sombreado=0.14)
    traco(ctx, [(-134, -40), (-124, -110)], lw=3, cor=escurece(OLIVA, 0.3), alpha=0.7, seed=seed + 21, amp=0.2); traco(ctx, [(-90, -40), (-84, -130)], lw=3, cor=escurece(OLIVA, 0.3), alpha=0.7, seed=seed + 22, amp=0.2)
    traco(ctx, [(-150, -20), (-186, -120), (-190, -236)], lw=14, cor=INK, seed=seed + 23, amp=0.2)   # alça de empurrar (preta, no fundo)
    traco(ctx, [(-150, -20), (-186, -120), (-190, -236)], lw=8, cor=PRETO, seed=seed + 24, amp=0.2)
    traco(ctx, [(-214, -236), (-166, -236)], lw=14, cor=INK, seed=seed + 25, amp=0.2); traco(ctx, [(-214, -236), (-166, -236)], lw=9, cor=PRETO, seed=seed + 26, amp=0.2)
    L = st.get("alca", 0)
    if L > 0:                                                                                      # alça preta que o cachorro segura (sai da frente)
        traco(ctx, [(146, 8), (146 + L * 0.5, 22), (146 + L, 10)], lw=15, cor=INK, seed=seed + 27, amp=0.2)
        traco(ctx, [(146, 8), (146 + L * 0.5, 22), (146 + L, 10)], lw=9, cor=PRETO, seed=seed + 28, amp=0.2)
    _brilho(ctx, -100, -118, 14, 5, 0.3, -0.5)
    ctx.restore()
    return {"corpo": (-230, -240, 230, 130)}


def _placa(ctx, pts, cor, seed):
    _poly(ctx, pts, cor, 5)
    c = (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
    traco(ctx, [(pts[0][0] * 0.7 + c[0] * 0.3, pts[0][1] * 0.7 + c[1] * 0.3), (c[0], c[1] + 6)], lw=3, alpha=0.4, seed=seed, amp=0.3)


def desenha_forro_cai(ctx, st, t, pal, seed):
    """Forro de gesso (origem = ponto do forro acima do carrinho; y local 0 = y 60 do mundo (meio do forro), +1240 = chão do quarto). `rach` 0-1 rachadura cresce, `fio` pó em fio, `queda` placas caindo, `po` nuvem, `marcas` rodas no tapete."""
    rach = clamp(st.get("rach", 0.0)); fio = clamp(st.get("fio", 0.0)); q = clamp(st.get("queda", 0.0)); po = clamp(st.get("po", 0.0)); mk = clamp(st.get("marcas", 0.0))
    CH = 1240                                                                                       # chão do quarto em y local (1300 - 60)
    pts = [(0, -20), (-18, 14), (14, 46), (-26, 90), (8, 130), (-12, 170), (20, 204), (-8, 242), (40, 280), (30, 320), (78, 352)]
    if mk > 0.02:                                                                                   # marcas das rodas no tapete (carrinho já saiu)
        for dx in (-60, 70):
            traco(ctx, [(dx - 70, CH + 140), (dx + 70, CH + 140)], lw=9, cor=hexc("#8E5E3A"), alpha=0.45 * mk, seed=seed + 5 + int(dx), amp=0.4)
    if q < 0.02 and rach > 0.02:
        n = max(2, int(len(pts) * rach))
        traco(ctx, pts[:n] if rach < 0.999 else pts, lw=7 if rach > 0.5 else 5, cor=hexc("#2A2342"), seed=seed + 1, amp=0.8)
        if rach > 0.55:
            traco(ctx, [(-18, 34), (-70, 46), (-120, 90)], lw=4, cor=hexc("#2A2342"), seed=seed + 2, amp=0.8)
            traco(ctx, [(8, 150), (60, 170), (100, 210)], lw=4, cor=hexc("#2A2342"), seed=seed + 3, amp=0.8)
        if rach > 0.8:
            traco(ctx, [(-26, 110), (-86, 140), (-150, 150)], lw=4, cor=hexc("#2A2342"), seed=seed + 4, amp=0.8)
    if fio > 0.02 and q < 0.02:                                                                      # fiapo de pó caindo da rachadura sobre o lugar do carrinho
        for k in range(14):
            u = (t * 0.8 + k / 14.0) % 1.0
            y = 40 + u * 700
            ctx.arc(14 + math.sin(k * 3 + t * 2) * 6, y, 2.4 + k % 3, 0, 2 * math.pi); ctx.set_source_rgba(0.97, 0.96, 0.92, 0.85 * fio * (1 - u * 0.7)); ctx.fill()
    if q > 0.01:                                                                                     # buraco no forro e placas caindo (QUARTO VAZIO)
        R(ctx, -190, -40, 400, 330 * min(1.0, q * 3 + 0.1), hexc("#2A2342"), lw=0, seed=seed + 9, r=6)
        for k, (px, w, dl) in enumerate(((-90, 210, 0.0), (70, 240, 0.06), (-10, 190, 0.12), (150, 200, 0.18), (-150, 170, 0.24), (20, 230, 0.3))):
            u = clamp((q - dl) / (0.85 - dl)); alvo = 1370 + (k % 3) * 24
            y = 40 + (alvo - 40) * (u * u); x = px * (0.35 + 0.65 * u)
            ctx.save(); ctx.translate(x, y); ctx.rotate((0.9 * (1 - u) + 0.18) * (1 if k % 2 else -1))
            _placa(ctx, [(-w / 2, -26), (w / 2, -34), (w / 2 + 16, 28), (-w / 2 + 12, 32)], hexc("#F4F1EA") if k % 2 else hexc("#E7E3D8"), seed + 20 + k)
            ctx.restore()
        for k in range(14):                                                                           # pedaços miúdos de gesso caindo
            u = clamp((q - 0.05 - k * 0.03) / 0.7); ctx.arc(-200 + (k * 61) % 400, 40 + 1330 * u * u, 7 + k % 5, 0, 2 * math.pi); ctx.set_source_rgba(0.96, 0.95, 0.9, 1.0 if u < 1 else 0); ctx.fill()
        if q > 0.7:
            for k in range(10):                                                                       # entulho sobre o tapete (onde o carrinho ficava)
                bx = -170 + k * 38; by = 1380 + (k % 3) * 14 - (8 if 2 < k < 7 else 0)
                _placa(ctx, [(bx - 34, by - 22), (bx + 30, by - 28), (bx + 38, by + 18), (bx - 26, by + 22)], hexc("#EEEAE0") if k % 2 else hexc("#DCD8CC"), seed + 40 + k)
    if po > 0.02:
        for k in range(12):
            a = k * 0.9; cy = (CH - 60 - (k % 5) * 160) * (0.6 + 0.4 * po) + 100
            _glow(ctx, math.sin(a * 3) * 150 * po, cy, 140 + 120 * po + (k % 3) * 30, (0.95, 0.94, 0.9), 0.5 * po)
    return {"corpo": (-300, -10, 300, CH + 60)}


def desenha_bebe_colo(ctx, st, t, pal, seed):
    """Bebê de ~6 meses de touca amarela enrolado numa manta (cabe no colo, ~55 cm). `acordado` 0-1: abre os olhos, estende a mãozinha. Centro na origem (~200 x 160)."""
    ac = clamp(st.get("acordado", 0.0))
    forma(ctx, [(-96, 14), (-70, -40), (20, -50), (90, -20), (96, 30), (40, 56), (-60, 52)], hexc("#F4F0E4"), sombra=False, lw=6, seed=seed + 1, amp=0.5, sombreado=0.12)
    traco(ctx, [(-50, 10), (40, 18)], lw=4, cor=hexc("#CBBF9F"), alpha=0.7, seed=seed + 2, amp=0.3)
    E(ctx, 52, -44, 38, 36, hexc("#F2C9A0"), lw=5, seed=seed + 3)
    forma(ctx, [(16, -48), (28, -88), (62, -96), (90, -66), (86, -50)], hexc("#FFD23F"), sombra=False, lw=5, seed=seed + 4, amp=0.3, sombreado=0.12)
    E(ctx, 52, -86, 7, 7, hexc("#FFD23F"), lw=3, seed=seed + 5)
    if ac < 0.4:
        traco(ctx, [(36, -42), (46, -38)], lw=3.5, seed=seed + 6, amp=0.1); traco(ctx, [(62, -42), (72, -38)], lw=3.5, seed=seed + 7, amp=0.1)
    else:
        for x in (42, 68):
            E(ctx, x, -42, 8, 9, BRANCO, lw=3, seed=seed + int(x)); ctx.arc(x + 1, -41, 3.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        E(ctx, 56, -26, 7, 4, hexc("#E58A8A"), lw=3, seed=seed + 8)
    ctx.arc(30, -30, 6, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.5, 0.5, 0.5); ctx.fill()
    if ac > 0.5:
        traco(ctx, [(60, 0), (110 + 20 * ac, -30), (130 + 30 * ac, -64)], lw=14, cor=INK, seed=seed + 9, amp=0.2)
        traco(ctx, [(60, 0), (110 + 20 * ac, -30), (130 + 30 * ac, -64)], lw=8, cor=hexc("#F2C9A0"), seed=seed + 10, amp=0.2)
        E(ctx, 130 + 30 * ac, -68, 12, 12, hexc("#F2C9A0"), lw=4, seed=seed + 11)
    return {"corpo": (-100, -100, 160, 60)}


def desenha_abaixo_assinado(ctx, st, t, pal, seed):
    """Quadro de cortiça com a folha do abaixo-assinado (texto à mão, 9 assinaturas rabiscadas) presa por tachinhas. Centro na origem; ~420 x 380."""
    R(ctx, -210, -190, 420, 380, hexc("#8A5A33"), seed=seed + 1, r=8)
    R(ctx, -194, -174, 388, 348, hexc("#D9A066"), lw=4, seed=seed + 2, r=6)
    for k in range(34):
        ctx.arc(-180 + (k * 97) % 360, -160 + (k * 53) % 320, 3, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#B07C4A"), 0.7); ctx.fill()
    ctx.save(); ctx.rotate(-0.03)
    R(ctx, -130, -160, 260, 320, hexc("#FFFDF4"), lw=4, seed=seed + 3, r=3, sombreado=0.04) if False else R(ctx, -130, -160, 260, 320, hexc("#FFFDF4"), lw=4, seed=seed + 3, r=3)
    texto(ctx, "FORA CÃO DO 303", 0, -110, 30, cor=hexc("#C0392B"), contorno=None, sombra=False, max_w=230)
    for k in range(9):
        y = -66 + k * 24
        traco(ctx, [(-100, y), (-60, y - 8), (-30, y + 4), (0, y - 4)], lw=3, cor=hexc("#2A2342"), seed=seed + 10 + k, amp=1.4)
        traco(ctx, [(20, y), (60, y + 6), (96, y - 4)], lw=2.5, cor=hexc("#4A4E8A"), seed=seed + 30 + k, amp=1.2)
    ctx.restore()
    for x, y in ((-100, -150), (100, -150)):
        E(ctx, x, y, 8, 8, hexc("#E5392E"), lw=3, seed=seed + int(x))
    return {"corpo": (-210, -190, 210, 190)}


def desenha_moldura_rec(ctx, st, t, pal, seed):
    """Moldura de gravação de celular (tela cheia 1080 x 1920 centrada na origem): cantos, REC vermelho que pisca, relógio da gravação, grade fraca."""
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        traco(ctx, [(sx * 460, sy * 700 - sy * 90), (sx * 460, sy * 700), (sx * 460 - sx * 90, sy * 700)], lw=8, cor=BRANCO, seed=seed + int(sx * 3 + sy), amp=0.1, alpha=0.9)
    on = (int(t * 2) % 2) == 0
    ctx.arc(-380, -770, 17, 0, 2 * math.pi); ctx.set_source_rgba(0.9, 0.1, 0.1, 1.0 if on else 0.25); ctx.fill()
    texto(ctx, "REC", -330, -754, 38, cor=BRANCO, contorno=INK, ancora="l", sombra=False)
    mm = int(t) % 60
    texto(ctx, f"00:{mm:02d}", 340, -754, 36, cor=BRANCO, contorno=INK, ancora="r", sombra=False)
    ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(3)
    for k in (1, 2):
        ctx.move_to(-460 + k * 307, -700); ctx.line_to(-460 + k * 307, 700); ctx.move_to(-460, -700 + k * 467); ctx.line_to(460, -700 + k * 467)
    ctx.stroke()
    return {"corpo": (-540, -960, 540, 960)}


def desenha_tela_enquete(ctx, st, t, pal, seed):
    """Celular em pé (15 x 7 cm de tela) com a ENQUETE do grupo: `titulo`, barras SIM (verde) e NÃO (vermelha) que enchem (`sim` 0-1, `nao` 0-1). Base em y +250."""
    R(ctx, -150, -250, 300, 500, hexc("#2B2630"), seed=seed + 1, r=30)
    R(ctx, -134, -226, 268, 452, hexc("#F5F7FB"), lw=3, seed=seed + 2, r=16)
    R(ctx, -134, -226, 268, 52, hexc("#3E9E9E"), lw=0, seed=seed + 3, r=12)
    texto(ctx, st.get("grupo", "CONDOMÍNIO"), 0, -190, 26, cor=BRANCO, contorno=None, sombra=False, max_w=220)
    texto(ctx, st.get("titulo", "EXPULSAR O CÃO?"), 0, -128, 30, cor=INK, contorno=None, sombra=False, max_w=244)
    for i, (rot_, v, cor) in enumerate((("SIM", clamp(st.get("sim", 0.0)), "#E5392E"), ("NÃO", clamp(st.get("nao", 0.0)), "#58B368"))):
        y = -60 + i * 100
        R(ctx, -116, y, 232, 54, hexc("#E4E7EF"), lw=3, seed=seed + 5 + i, r=10)
        if v > 0.01:
            R(ctx, -116, y, 232 * v, 54, hexc(cor), lw=3, seed=seed + 8 + i, r=10)
        texto(ctx, rot_, -90, y + 38, 30, cor=INK, contorno=None, sombra=False, ancora="l")
        texto(ctx, f"{int(v * 100)}%", 104, y + 38, 26, cor=INK, contorno=None, sombra=False, ancora="r")
    return {"corpo": (-150, -250, 150, 250)}


def desenha_gravura_gelert(ctx, st, t, pal, seed):
    """Gravura de livro antigo em pergaminho (~900 x 1100 centrada na origem): castelo galês ao fundo, cão grande deitado ao lado de um berço de madeira, homem de capa de costas e lápide 'GELERT'. Sem violência."""
    # misto: gravura em creme e marinho, chapada (sem a vinheta em gradiente)
    _G = {"P1": hexc("#F4EBDC" if MISTO else "#E9D8A8"), "TI": hexc("#1E2A4A" if MISTO else "#4A3524"), "P2": hexc("#F4EBDC" if MISTO else "#F2E4BA"), "CO": hexc("#E3D6C0" if MISTO else "#C9B27A"), "CA": hexc("#D2C3A8" if MISTO else "#B9A06A"), "CH": hexc("#E3D6C0" if MISTO else "#D8C58F"), "BE": hexc("#D2C3A8" if MISTO else "#8A6B3A"), "CAO": hexc("#31426F" if MISTO else "#7A6A4A"), "HO": hexc("#26355C" if MISTO else "#6B5B3A"), "CB": hexc("#3B4D80" if MISTO else "#8A7A5A"), "LA": hexc("#D2C3A8" if MISTO else "#9A9486")}
    PERG, TINTA = _G["P1"], _G["TI"]
    R(ctx, -450, -560, 900, 1120, PERG, seed=seed + 1, r=14)
    R(ctx, -420, -530, 840, 1060, _G["P2"], lw=3, seed=seed + 2, r=10)
    if not MISTO:
        g = cairo.RadialGradient(0, 0, 200, 0, 0, 640); g.add_color_stop_rgba(0, 0.6, 0.45, 0.2, 0.0); g.add_color_stop_rgba(1, 0.45, 0.3, 0.1, 0.35)
        ctx.rectangle(-450, -560, 900, 1120); ctx.set_source(g); ctx.fill()
    # castelo (silhueta de gravura) e colina
    forma(ctx, [(-420, 80), (-250, -60), (-60, -20), (160, -100), (420, 40), (420, 120), (-420, 120)], _G["CO"], sombra=False, lw=4, seed=seed + 3, amp=1.0, contorno=TINTA)
    for x, h_ in ((-210, 250), (-90, 330), (30, 280), (120, 220)):
        R(ctx, x - 40, -200 - h_ + 200, 80, h_, _G["CA"], lw=4, seed=seed + int(x), r=2)
        for k in range(4):
            R(ctx, x - 36 + k * 20, -200 - h_ + 188, 14, 20, _G["CA"], lw=3, seed=seed + 60 + k + int(x), r=1)
        R(ctx, x - 9, -120 - h_ + 330, 18, 36, TINTA, lw=2, seed=seed + 70 + int(x), r=8)
    for k in range(22):                                                                              # hachuras de gravura
        traco(ctx, [(-400 + k * 38, 140), (-380 + k * 38, 170)], lw=2.5, cor=TINTA, alpha=0.5, seed=seed + 90 + k, amp=0.4)
    # chão e figuras: berço de madeira, cão deitado (silhueta), homem de capa de costas, lápide
    forma(ctx, [(-420, 260), (420, 250), (420, 520), (-420, 520)], _G["CH"], sombra=False, lw=0, seed=seed + 100, amp=0.8)
    forma(ctx, [(-260, 430), (-60, 400), (-30, 470), (-250, 490)], _G["BE"], sombra=False, lw=5, seed=seed + 101, amp=0.5, contorno=TINTA)                 # berço
    traco(ctx, [(-250, 400), (-250, 360), (-40, 350), (-30, 400)], lw=5, cor=TINTA, seed=seed + 102, amp=0.5)
    forma(ctx, [(-10, 450), (40, 380), (120, 360), (200, 380), (260, 440), (230, 480), (40, 490)], _G["CAO"], sombra=False, lw=5, seed=seed + 103, amp=0.8, contorno=TINTA)   # cão deitado
    forma(ctx, [(200, 380), (260, 360), (300, 400), (270, 440)], _G["CAO"], sombra=False, lw=5, seed=seed + 104, amp=0.5, contorno=TINTA)
    forma(ctx, [(300, 100), (360, 80), (400, 120), (410, 300), (310, 310)], _G["HO"], sombra=False, lw=5, seed=seed + 105, amp=0.8, contorno=TINTA)        # homem de capa de costas
    E(ctx, 350, 60, 28, 30, _G["CB"], lw=5, seed=seed + 106, contorno=TINTA)
    forma(ctx, [(-380, 560), (-380, 470), (-340, 440), (-300, 470), (-300, 560)], _G["LA"], sombra=False, lw=5, seed=seed + 107, amp=0.4, contorno=TINTA)  # lápide
    texto(ctx, "GELERT", -340, 546, 34, cor=TINTA, contorno=None, sombra=False, max_w=84)
    return {"corpo": (-450, -560, 450, 560)}


def desenha_cracha_sindico(ctx, st, t, pal, seed):
    """Crachá de plástico 'SÍNDICO' com cordão (pendurado na coleira). Centro na origem; ~120 x 90 px."""
    traco(ctx, [(-24, -60), (-6, -32)], lw=5, cor=INK, seed=seed + 1, amp=0.1); traco(ctx, [(24, -60), (6, -32)], lw=5, cor=INK, seed=seed + 2, amp=0.1)
    R(ctx, -56, -32, 112, 76, hexc("#FFFDF4"), lw=5, seed=seed + 3, r=8)
    R(ctx, -56, -32, 112, 24, hexc("#3E7CB1"), lw=0, seed=seed + 4, r=6)
    texto(ctx, "SÍNDICO", 0, 30, 26, cor=INK, contorno=None, sombra=False, max_w=100)
    return {"corpo": (-56, -60, 56, 44)}


DESENHOS_QUARTO_BEBE = {"carrinho": desenha_carrinho, "forro_cai": desenha_forro_cai, "bebe_colo": desenha_bebe_colo, "abaixo_assinado": desenha_abaixo_assinado,
                        "moldura_rec": desenha_moldura_rec, "tela_enquete": desenha_tela_enquete, "gravura_gelert": desenha_gravura_gelert, "cracha_sindico": desenha_cracha_sindico}


def registra(C2):
    C2.CENARIOS["quarto_bebe"] = dict(fundo=fundo_quarto, ancoras={"chao": {"x": 540, "chao": CHAO_Q, "escala": 1.0}})
    C2.ASSENTOS["quarto_bebe"] = set()
    C2.HALOS["quarto_bebe"] = []
