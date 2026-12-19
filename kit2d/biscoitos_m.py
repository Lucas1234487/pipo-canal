"""Adereços do M 2026-12-20 (Papai Noel: magia ou mentira?): `prato_biscoitos` (prato branco com biscoitos redondos de gotas de chocolate; `n` 0..6 = quantos restam;
base em y +22) e `luz_lado` (retângulo de luz translúcida, com neve opcional) e `farelo_trilha` (fileira de pontinhos dourados de farelo; `n` pontos, `larg` comprimento em px do motor, `incl` inclinação (dy/dx), `acesa` 0..1 acende em brilho; origem no centro).
atalho: biscoito = elipse + 3 gotas, sem animação interna (o `gira` do elemento já roda o prato). Quando melhorar: farelo que cai do biscoito.
Teste: kit2d/testes/biscoitos_m/teste_biscoitos_m.py"""
import math
from estilo import BRANCO, hexc, forma, pts_elipse

BISC, BISC_E, GOTA, FARELO = hexc("#D9A45B"), hexc("#B8782F"), hexc("#4A2A1A"), hexc("#F2C14E")
POS = ((-40, -2), (-8, 2), (26, -2), (-24, -14), (10, -16), (-6, -28))


def desenha_prato_biscoitos(ctx, st, t, pal, seed):
    forma(ctx, pts_elipse(0, 4, 92, 24, 24), BRANCO, sombra=False, lw=5, seed=seed, amp=0.5)
    forma(ctx, pts_elipse(0, 1, 66, 14, 24), hexc("#E8EEF8"), sombra=False, lw=3, seed=seed + 1, amp=0.3)
    n = int(round(max(0, min(6, st.get("n", 6)))))
    for k in range(n):
        x, y = POS[k]
        forma(ctx, pts_elipse(x, y, 19, 14, 14), BISC, sombra=False, lw=3.5, seed=seed + 10 + k, amp=0.3, sombreado=0.12)
        for j, (dx, dy) in enumerate(((-6, -3), (5, 2), (-1, 5))):
            forma(ctx, pts_elipse(x + dx, y + dy, 3, 2.4, 8), GOTA, sombra=False, lw=1.5, seed=seed + 40 + k * 3 + j, amp=0.1)
    return {"corpo": (-96, -40, 96, 30)}


def desenha_farelo_trilha(ctx, st, t, pal, seed):
    n = max(2, int(st.get("n", 9)))
    larg = float(st.get("larg", 700))
    acesa = max(0.0, min(1.0, st.get("acesa", 0.0)))
    for k in range(n):
        f = k / (n - 1)
        x = -larg / 2 + larg * f
        y = 14 * math.sin(f * 9 + seed) + (k % 2) * 6 + st.get("incl", 0.0) * x
        if acesa > 0:
            pul = 0.6 + 0.4 * math.sin(t * 6 + k * 0.9)
            ctx.arc(x, y, 20, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.82, 0.3, 0.30 * acesa * pul); ctx.fill()
        r = 5 + (k * 7) % 4
        forma(ctx, pts_elipse(x, y, r, r * 0.8, 8), FARELO, sombra=False, lw=2, seed=seed + k, amp=0.1)
    return {"corpo": (-larg / 2 - 10, -24, larg / 2 + 10, 30)}


def desenha_luz_lado(ctx, st, t, pal, seed):
    """Luz translúcida de um lado da sala (sem contorno): `largura`, `altura`, `cor` (#hex), `alfa` (0..1), `neve` 0/1 (flocos caindo DENTRO do retângulo). Origem no centro."""
    import cairo
    w, h = st.get("largura", 500), st.get("altura", 1400)
    cor = hexc(st.get("cor", "#FFD58A")); a = max(0.0, min(1.0, st.get("alfa", 0.3)))
    g = cairo.LinearGradient(0, -h / 2, 0, h / 2)
    g.add_color_stop_rgba(0, *cor, a * 0.25); g.add_color_stop_rgba(0.5, *cor, a); g.add_color_stop_rgba(1, *cor, a * 0.7)
    ctx.rectangle(-w / 2, -h / 2, w, h); ctx.set_source(g); ctx.fill()
    if st.get("neve"):
        for k in range(46):
            f = (t * (0.18 + 0.1 * ((k * 7) % 5) / 5) + (k * 0.6180339) % 1.0) % 1.0
            x = -w / 2 + ((k * 137) % 1000) / 1000.0 * w + 18 * math.sin(t * 2 + k)
            y = -h / 2 + f * h
            r = 4 + (k % 4) * 1.6
            ctx.arc(x, y, r * 2.4, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.16); ctx.fill()
            ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.fill()
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


DESENHOS_BISCOITOS = {"prato_biscoitos": desenha_prato_biscoitos, "farelo_trilha": desenha_farelo_trilha, "luz_lado": desenha_luz_lado}
BASE_SOMBRA = {"prato_biscoitos": (24, 96)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_BISCOITOS)
    BASE.update(BASE_SOMBRA)
