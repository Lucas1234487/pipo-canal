"""Adereços do M 2026-12-14 (gorjeta de Natal do carteiro): `caixa_correio` (caixa de poste azul-marinho com portinhola e bandeirinha; `aberta` 0..1,
`cartao` True deixa o cartãozinho de café espiando sob a bandeirinha, `nota` True põe a nota de 20 dentro), `nota_20` (nota de US$ 20 verde;
`suor` True gota de suor), `cartao_cafe` (cartão-presente com copinho marrom) e `cartao_visa` (cartão genérico escrito 'VISA GIFT', sem logo real).
Origem: caixa_correio = pé do poste (y 0); os outros = centro. Cada desenho recebe (ctx, st, t, pal, seed) e devolve {"corpo": caixa}.
Teste: kit2d/testes/correio_m/teste_correio_m.py"""
import math
from estilo import INK, BRANCO, hexc, forma, traco, texto, pts_elipse, pts_ret, clamp

MARINHO, VERM, AMAR, VERDE, MARROM = hexc("#23396B"), hexc("#E8452C"), hexc("#FFC21A"), hexc("#3E8E55"), hexc("#7A4B2A")


def _cartao_cafe(ctx, seed, w=150, h=96):
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 10), hexc("#FFF4DC"), sombra=False, lw=4, seed=seed, amp=0.4)
    forma(ctx, pts_ret(-w / 2, -h / 2, w, 24, 8), hexc("#2E7D4F"), sombra=False, lw=3, seed=seed + 1, amp=0.3)
    forma(ctx, [(-22, -10), (22, -10), (16, 28), (-16, 28)], MARROM, sombra=False, lw=4, seed=seed + 2, amp=0.3)          # copinho
    forma(ctx, pts_ret(-26, -16, 52, 10, 4), hexc("#F4E6C4"), sombra=False, lw=3, seed=seed + 3, amp=0.2)
    traco(ctx, [(-8, -24), (-4, -34), (-8, -42)], lw=4, cor=hexc("#9AA3B8"), seed=seed + 4, amp=0.3)
    traco(ctx, [(8, -24), (12, -34), (8, -42)], lw=4, cor=hexc("#9AA3B8"), seed=seed + 5, amp=0.3)


def _nota(ctx, seed, w=200, h=96):
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 8), hexc("#8FD19E"), sombra=False, lw=4, seed=seed, amp=0.4, sombreado=0.06)
    forma(ctx, pts_ret(-w / 2 + 10, -h / 2 + 10, w - 20, h - 20, 6), hexc("#B9E6BF"), sombra=False, lw=2, seed=seed + 1, amp=0.2)
    forma(ctx, pts_elipse(0, 0, 26, 30, 16), hexc("#8FD19E"), sombra=False, lw=3, seed=seed + 2, amp=0.2)
    texto(ctx, "20", 0, 12, 40, cor=hexc("#1F5A33"), contorno=None, sombra=False)
    texto(ctx, "$20", -w / 2 + 34, -h / 2 + 26, 24, cor=hexc("#1F5A33"), contorno=None, sombra=False)
    texto(ctx, "$20", w / 2 - 34, h / 2 - 12, 24, cor=hexc("#1F5A33"), contorno=None, sombra=False)


def desenha_nota_20(ctx, st, t, pal, seed):
    """Nota de US$ 20 (200 x 96). `suor`: gota de suor caindo ao lado."""
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", -6)))
    _nota(ctx, seed)
    ctx.restore()
    if st.get("suor"):
        u = (t * 0.8) % 1.0
        forma(ctx, [(122, -30 + u * 40), (112, -4 + u * 40), (132, -4 + u * 40)], hexc("#7FD1F5"), sombra=False, lw=3, seed=seed + 9, amp=0.2)
    return {"corpo": (-110, -56, 110, 56)}


def desenha_cartao_cafe(ctx, st, t, pal, seed):
    """Cartão-presente de café (150 x 96): copinho marrom com vapor."""
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", 4)))
    _cartao_cafe(ctx, seed)
    ctx.restore()
    return {"corpo": (-80, -60, 80, 56)}


def desenha_cartao_visa(ctx, st, t, pal, seed):
    """Cartão-presente genérico (150 x 96) escrito VISA GIFT em letras azuis e amarelas, sem o desenho da marca real."""
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", -5)))
    forma(ctx, pts_ret(-75, -48, 150, 96, 10), hexc("#2B4FB0"), sombra=False, lw=4, seed=seed, amp=0.4)
    forma(ctx, pts_ret(-75, -20, 150, 20, 2), hexc("#1B2F6E"), sombra=False, lw=0, seed=seed + 1, amp=0.1)
    texto(ctx, "VISA GIFT", 0, 22, 30, cor=hexc("#FFD23F"), contorno=None, sombra=False, max_w=130)
    forma(ctx, pts_ret(-58, -38, 26, 18, 3), hexc("#D9B24A"), sombra=False, lw=2, seed=seed + 2, amp=0.2)
    ctx.restore()
    return {"corpo": (-82, -56, 82, 56)}


def desenha_caixa_correio(ctx, st, t, pal, seed):
    """Caixa de correio de poste (pé em y 0): poste de madeira, caixa azul-marinho 230 x 150 em y -420..-270, portinhola que abre (`aberta` 0..1),
    bandeirinha vermelha; `cartao` = cartãozinho de café espiando sob a bandeirinha; `nota` = nota de 20 saindo da boca da caixa."""
    ab = clamp(st.get("aberta", 1.0))
    forma(ctx, pts_ret(-14, -290, 28, 290, 4), hexc("#9A6A3A"), sombra=False, lw=5, seed=seed + 1, amp=0.4)               # poste
    forma(ctx, pts_ret(-60, -26, 120, 26, 6), hexc("#8A5C32"), sombra=False, lw=5, seed=seed + 2, amp=0.4)               # base
    forma(ctx, pts_ret(-115, -440, 230, 160, 40, 4), MARINHO, sombra=False, lw=6, seed=seed + 3, amp=0.5, sombreado=0.1)  # corpo
    forma(ctx, pts_ret(-115, -300, 230, 20, 6), hexc("#1A2B52"), sombra=False, lw=0, seed=seed + 4, amp=0.1)
    # boca da caixa (lado esquerdo visto de frente): escura quando a portinhola abre
    forma(ctx, pts_ret(-100, -420, 130, 120, 20), hexc("#0F1A33"), sombra=False, lw=4, seed=seed + 5, amp=0.3)
    if st.get("nota", False):
        ctx.save(); ctx.translate(-34, -362); ctx.rotate(math.radians(-8)); ctx.scale(0.62, 0.62); _nota(ctx, seed + 30); ctx.restore()
    ctx.save(); ctx.translate(-100, -420)                                                                              # portinhola presa embaixo
    forma(ctx, pts_ret(0, 0, 130, 120, 20), hexc("#2F4A8A"), sombra=False, lw=5, seed=seed + 6, amp=0.4)
    ctx.restore()
    if ab > 0.02:   # portinhola aberta: abate para frente (desenhada achatada em baixo)
        ctx.save(); ctx.translate(-100, -300); ctx.scale(1.0, 0.18 + 0.18 * ab)
        forma(ctx, pts_ret(0, 0, 130, 70, 10), hexc("#2F4A8A"), sombra=False, lw=6, seed=seed + 7, amp=0.4)
        ctx.restore()
    forma(ctx, pts_elipse(-35, -360, 8, 8, 10), AMAR, sombra=False, lw=3, seed=seed + 8, amp=0.2)                       # maçaneta
    # bandeirinha no lado direito
    forma(ctx, pts_ret(104, -410, 12, 110, 3), hexc("#C9CEDB"), sombra=False, lw=4, seed=seed + 9, amp=0.3)
    forma(ctx, pts_ret(112, -412, 62, 40, 4), VERM, sombra=False, lw=4, seed=seed + 10, amp=0.3)
    if st.get("cartao", True):
        ctx.save(); ctx.translate(142, -354); ctx.rotate(math.radians(10)); ctx.scale(0.5, 0.5); _cartao_cafe(ctx, seed + 40); ctx.restore()
        forma(ctx, pts_ret(112, -412, 62, 20, 4), VERM, sombra=False, lw=4, seed=seed + 11, amp=0.3)                    # bandeirinha por cima do cartão
    return {"corpo": (-120, -445, 180, 0)}


DESENHOS_CORREIO = {"caixa_correio": desenha_caixa_correio, "nota_20": desenha_nota_20, "cartao_cafe": desenha_cartao_cafe, "cartao_visa": desenha_cartao_visa}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_CORREIO)
    BASE.update({"caixa_correio": (0, 90)})
