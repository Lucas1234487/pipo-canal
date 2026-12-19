"""Adereços do H 2026-12-20 (May Pierstorff, encomenda postal de 1914): `balanca_prato` (balança de prato; `u` 0..1 ponteiro, `caixote` True põe caixote de maçãs),
`saco_correio` (saco de lona com estêncil; `texto`, `caido` 0..1 deita o saco), `carimbo_borracha` (carimbo de mão grande, base no chão do desenho; `tinta` cor),
`folha_selos` (folha 3x4 de selos), `selo` (1 selo serrilhado), `cartaz_papel` (papel de parede/cartaz com `titulo`, `sub`, `modo` = texto | vagao | mapa | quadro,
`u` 0..1 = rota que se desenha, `carimbo` = texto carimbado em vermelho). Origem: balanca/saco/carimbo = centro da base (y 0); folha/selo/cartaz = centro.
atalho: cada um é um desenho simples de cartaz vintage; sem animação interna além de `u` e `caido`. Quando melhorar: vapor/neve do vagão como partículas.
Teste: kit2d/testes/correio_h/teste_correio_h.py"""
import math
from estilo import INK, BRANCO, hexc, forma, traco, texto, pts_elipse, pts_ret, clamp

PAPEL, VERM, AZUL, MARROM, LONA = hexc("#F2E6C4"), hexc("#C8422F"), hexc("#2C4F7C"), hexc("#8A5C32"), hexc("#C9B48A")


def desenha_balanca_prato(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 0.0))
    forma(ctx, pts_ret(-80, -16, 160, 16, 5), hexc("#4A4F57"), sombra=False, lw=5, seed=seed)
    forma(ctx, pts_ret(-18, -160, 36, 146, 6), hexc("#6B727C"), sombra=False, lw=5, seed=seed + 1)
    forma(ctx, pts_elipse(0, -180, 46, 46, 22), BRANCO, sombra=False, lw=5, seed=seed + 2)                 # mostrador
    ang = math.radians(-120 + 240 * u)
    traco(ctx, [(0, -180), (36 * math.sin(ang), -180 - 36 * math.cos(ang))], lw=5, cor=VERM, seed=seed + 3, amp=0.3)
    forma(ctx, pts_ret(-6, -238, 12, 14, 3), hexc("#6B727C"), sombra=False, lw=4, seed=seed + 4)
    forma(ctx, pts_elipse(0, -246, 92, 14, 22), hexc("#B8BEC6"), sombra=False, lw=5, seed=seed + 5)       # prato
    topo = -258
    if st.get("caixote"):
        for k, x in enumerate((-34, -12, 12, 34)):                                                          # maçãs aparecendo acima do caixote
            forma(ctx, pts_elipse(x, -322, 14, 14, 12), VERM if k % 2 == 0 else hexc("#7DB04A"), sombra=False, lw=4, seed=seed + 7 + k)
        forma(ctx, pts_ret(-56, -312, 112, 56, 3), hexc("#B98B5A"), sombra=False, lw=5, seed=seed + 6)
        for x in (-28, 0, 28):
            traco(ctx, [(x, -310), (x, -258)], lw=3, seed=seed + 12 + x, amp=0.2)
        texto(ctx, "MAÇÃS", 0, -274, 20, cor=hexc("#3A2A18"), contorno=None, sombra=False)
        topo = -340
    return {"corpo": (-92, topo, 92, 0)}


def desenha_saco_correio(ctx, st, t, pal, seed):
    k = clamp(st.get("caido", 0.0))
    ctx.save(); ctx.translate(0, -8 * k); ctx.rotate(math.radians(78) * k)
    forma(ctx, [(-72, 0), (-82, -150), (-62, -196), (62, -196), (82, -150), (72, 0)], LONA, sombra=False, lw=6, seed=seed, sombreado=0.12)
    if st.get("aberto", 1.0) > 0.5:
        forma(ctx, pts_elipse(0, -196, 62, 16, 18), hexc("#6B5A3A"), sombra=False, lw=5, seed=seed + 1)
    traco(ctx, [(-66, -170), (66, -170)], lw=5, cor=hexc("#6B5A3A"), seed=seed + 2, amp=0.5)
    texto(ctx, st.get("texto", "POLO NORTE"), 0, -92, 26, cor=hexc("#3A2A18"), contorno=None, sombra=False, max_w=120)
    ctx.restore()
    return {"corpo": (-100, -210, 100, 4)}


def desenha_carimbo_borracha(ctx, st, t, pal, seed):
    tinta = hexc(st.get("tinta", "#C8422F"))
    forma(ctx, pts_ret(-62, -40, 124, 40, 8), tinta, sombra=False, lw=6, seed=seed)
    forma(ctx, pts_ret(-70, -80, 140, 42, 8), hexc("#B98B5A"), sombra=False, lw=6, seed=seed + 1, sombreado=0.1)
    forma(ctx, pts_ret(-14, -150, 28, 72, 6), hexc("#8A5C32"), sombra=False, lw=6, seed=seed + 2)
    forma(ctx, pts_elipse(0, -164, 38, 26, 18), hexc("#8A5C32"), sombra=False, lw=6, seed=seed + 3, sombreado=0.12)
    return {"corpo": (-76, -192, 76, 2)}


def _selo(ctx, x, y, w, h, cor, seed):
    forma(ctx, pts_ret(x, y, w, h, 3), PAPEL, sombra=False, lw=3, seed=seed, amp=0.3)
    forma(ctx, pts_ret(x + w * 0.14, y + h * 0.14, w * 0.72, h * 0.72, 2), cor, sombra=False, lw=2, seed=seed + 1, amp=0.2)


def desenha_folha_selos(ctx, st, t, pal, seed):
    cores = [VERM, AZUL, hexc("#3E8E55"), hexc("#D9A82B")]
    forma(ctx, pts_ret(-62, -80, 124, 160, 4), hexc("#E9DDB8"), sombra=False, lw=5, seed=seed)
    for r in range(4):
        for c in range(3):
            _selo(ctx, -52 + c * 35, -70 + r * 38, 32, 35, cores[(r + c) % 4], seed + 3 * r + c)
    return {"corpo": (-66, -84, 66, 84)}


def desenha_selo(ctx, st, t, pal, seed):
    _selo(ctx, -20, -24, 40, 48, hexc(st.get("cor", "#C8422F")), seed)
    return {"corpo": (-22, -26, 22, 26)}


def desenha_cartaz_papel(ctx, st, t, pal, seed):
    w, h = st.get("w", 300), st.get("h", 360)
    u = clamp(st.get("u", 1.0)); modo = st.get("modo", "texto")
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 6), st.get("papel") and hexc(st["papel"]) or PAPEL, sombra=False, lw=6, seed=seed, sombreado=0.08)
    if st.get("titulo"):
        texto(ctx, st["titulo"], 0, -h / 2 + 46, st.get("tam", 38), cor=hexc("#2B2118"), contorno=None, sombra=False, max_w=w - 30)
    if modo == "vagao":
        forma(ctx, pts_ret(-w / 2 + 24, -h / 2 + 80, w - 48, h * 0.42, 6), hexc("#6F8CA8"), sombra=False, lw=5, seed=seed + 1)
        for i in range(14):
            traco(ctx, [(-w / 2 + 40 + (i * 53 + int(t * 40)) % (w - 80), -h / 2 + 100 + (i * 37 + int(t * 60)) % int(h * 0.36))] * 2, lw=5, cor=BRANCO, seed=seed + i, amp=0)
        yb = h / 2 - 50
        pts = [(-w / 2 + 30, yb), (-w / 2 + 30 + (w - 60) * 0.35, yb - 14), (-w / 2 + 30 + (w - 60) * 0.7, yb + 6), (w / 2 - 30, yb - 8)]
        for i in range(0, 11, 2):
            a = i / 10
            traco(ctx, [(pts[0][0] + (pts[3][0] - pts[0][0]) * a, yb), (pts[0][0] + (pts[3][0] - pts[0][0]) * (a + 0.05), yb)], lw=5, cor=hexc("#D9A82B") if a <= u else hexc("#6B5A3A"), seed=seed + 20 + i, amp=0.3)
        tx = pts[0][0] + (pts[3][0] - pts[0][0]) * u
        forma(ctx, pts_ret(tx - 22, yb - 24, 44, 22, 4), INK, sombra=False, lw=4, seed=seed + 40)
        texto(ctx, st.get("sub", ""), 0, h / 2 - 12, 24, cor=hexc("#2B2118"), contorno=None, sombra=False, max_w=w - 20)
    elif modo == "mapa":
        pts = [(w * 0.16, h * 0.30), (w * 0.10, h * 0.12), (-w * 0.02, -h * 0.04), (-w * 0.04, -h * 0.20), (w * 0.14, -h * 0.30)]
        forma(ctx, [(-w * 0.1, -h * 0.34), (w * 0.34, -h * 0.34), (w * 0.3, h * 0.2), (w * 0.1, h * 0.38), (w * 0.22, h * 0.42), (-w * 0.1, h * 0.1)], hexc("#D8C79A"), sombra=False, lw=4, seed=seed + 2)
        n = max(1, int(u * (len(pts) - 1) * 8))
        seg = []
        for k in range(n + 1):
            f = k / 8.0; i = min(int(f), len(pts) - 2); a = f - i
            seg.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * a, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * a))
        for k in range(0, len(seg) - 1, 2):
            traco(ctx, [seg[k], seg[k + 1]], lw=6, cor=VERM, seed=seed + 50 + k, amp=0.3)
    elif modo == "quadro":
        forma(ctx, pts_ret(-w / 2 + 14, -h / 2 + 76, w - 28, h - 92, 4), hexc("#C79A62"), sombra=False, lw=5, seed=seed + 3)
    if st.get("carimbo"):
        ctx.save(); ctx.rotate(math.radians(-9))
        texto(ctx, st["carimbo"], 0, 14, st.get("tam_carimbo", 34), cor=VERM, contorno=None, sombra=False, max_w=w - 30)
        ctx.restore()
    return {"corpo": (-w / 2 - 4, -h / 2 - 4, w / 2 + 4, h / 2 + 4)}


DESENHOS_CORREIO_H = {"balanca_prato": desenha_balanca_prato, "saco_correio": desenha_saco_correio, "carimbo_borracha": desenha_carimbo_borracha,
                      "folha_selos": desenha_folha_selos, "selo": desenha_selo, "cartaz_papel": desenha_cartaz_papel}
BASE_SOMBRA = {"balanca_prato": (0, 92), "saco_correio": (0, 100), "carimbo_borracha": (0, 76)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_CORREIO_H)
    BASE.update(BASE_SOMBRA)
