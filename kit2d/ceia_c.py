"""Adereços do C 2026-12-20 (mito do peru que dá sono): `frango_assado` (frango dourado deitado na travessa, base em y 0; `murcho` 0..1 não se usa),
`parmesao` (cunha de queijo com furinhos; `brilho` 0/1 põe 4 faíscas), `taca_vinho` (taça com vinho tinto pela metade; base em y 0),
`peru_assado` (peru dourado na travessa; `murcho` 0..1), `panetone` (com forminha), `lua_sono` (lua crescente com touca de dormir e 'z'; centro), `peru_murcho` não existe: o peru da mesa é do cenário.
atalho: desenhos simples de 1 forma + 2 tons, sem animação interna. Quando melhorar: frango com asa que mexe.
Teste: kit2d/testes/ceia_c/teste_ceia_c.py"""
import math
from estilo import INK, BRANCO, hexc, forma, traco, texto, pts_elipse, pts_ret

DOURADO, DOURADO_E, QUEIJO, QUEIJO_E, VINHO = hexc("#E8A33D"), hexc("#B8701F"), hexc("#F5D36B"), hexc("#D9A82B"), hexc("#8E1B3A")


def desenha_frango_assado(ctx, st, t, pal, seed):
    forma(ctx, pts_elipse(0, -4, 120, 22, 24), hexc("#E9EEF5"), sombra=False, lw=5, seed=seed)                        # travessa
    forma(ctx, pts_elipse(0, -44, 92, 46, 26), DOURADO, sombra=False, lw=6, seed=seed + 1, sombreado=0.15)              # corpo
    forma(ctx, pts_elipse(-28, -62, 34, 20, 16), hexc("#F2BE62"), sombra=False, lw=3, seed=seed + 2, amp=0.5)           # peito
    for sx in (-1, 1):                                                                                                  # coxinhas para cima
        forma(ctx, pts_elipse(sx * 78, -72, 20, 30, 14), DOURADO_E, sombra=False, lw=5, seed=seed + 3 + sx)
        forma(ctx, pts_elipse(sx * 88, -98, 9, 9, 10), BRANCO, sombra=False, lw=3, seed=seed + 6 + sx, amp=0.3)
    return {"corpo": (-124, -108, 124, 20)}


def desenha_parmesao(ctx, st, t, pal, seed):
    forma(ctx, [(-90, 0), (90, 0), (90, -60), (-60, -92)], QUEIJO, sombra=False, lw=6, seed=seed, sombreado=0.12)
    forma(ctx, [(-90, 0), (90, 0), (90, -60), (-90, -50)], QUEIJO_E, sombra=False, lw=4, seed=seed + 1, amp=0.4)
    for k, (x, y) in enumerate(((-40, -64), (10, -50), (50, -30), (-10, -20))):
        forma(ctx, pts_elipse(x, y, 9, 7, 10), hexc("#C58F1E"), sombra=False, lw=3, seed=seed + 2 + k, amp=0.3)
    if st.get("brilho"):
        for k, (x, y) in enumerate(((-96, -86), (100, -80), (40, -112), (-30, -118))):
            r = 9 + 5 * math.sin(t * 8 + k)
            traco(ctx, [(x - r, y), (x + r, y)], lw=5, cor=hexc("#FFF6C0"), seed=seed + k, amp=0)
            traco(ctx, [(x, y - r), (x, y + r)], lw=5, cor=hexc("#FFF6C0"), seed=seed + k + 9, amp=0)
    return {"corpo": (-94, -120, 104, 4)}


def desenha_taca_vinho(ctx, st, t, pal, seed):
    forma(ctx, pts_elipse(0, -6, 46, 9, 16), hexc("#DCE6F0"), sombra=False, lw=5, seed=seed)
    traco(ctx, [(0, -8), (0, -96)], lw=8, cor=INK, seed=seed + 1, amp=0)
    traco(ctx, [(0, -8), (0, -96)], lw=3, cor=hexc("#DCE6F0"), seed=seed + 1, amp=0)
    forma(ctx, [(-44, -176), (44, -176), (36, -120), (0, -96), (-36, -120)], hexc("#EAF3FA"), sombra=False, lw=6, seed=seed + 2, amp=0.5)
    forma(ctx, [(-39, -138), (39, -138), (35, -120), (0, -98), (-35, -120)], VINHO, sombra=False, lw=3, seed=seed + 3, amp=0.3)
    return {"corpo": (-50, -180, 50, 4)}


def desenha_lua_sono(ctx, st, t, pal, seed):
    forma(ctx, pts_elipse(0, 0, 70, 70, 28), hexc("#FFE9A8"), sombra=False, lw=6, seed=seed, sombreado=0.12)
    forma(ctx, pts_elipse(30, -8, 58, 62, 28), hexc("#13264A"), sombra=False, lw=0, seed=seed + 1, contorno=None, amp=0.2)
    forma(ctx, [(-58, -34), (10, -92), (46, -30)], hexc("#C8322E"), sombra=False, lw=5, seed=seed + 2)                   # touca
    forma(ctx, pts_elipse(46, -30, 11, 11, 10), BRANCO, sombra=False, lw=3, seed=seed + 3, amp=0.3)
    traco(ctx, [(-36, 6), (-22, 12)], lw=4, seed=seed + 4, amp=0.2)                                                       # olho dormindo
    texto(ctx, "z", 74, -52 - 6 * math.sin(t * 3), 34, cor=BRANCO, sombra=False)
    return {"corpo": (-76, -94, 90, 74)}


def desenha_peru_assado(ctx, st, t, pal, seed):
    """Peru assado na travessa (cobre o peru 'bolha' do cenario sala_natal). `murcho` 0..1 abaixa o peito (ofendido). Base y 0, ~280 px de largura."""
    k = 1.0 - 0.22 * max(0.0, min(1.0, st.get("murcho", 0.0)))
    forma(ctx, pts_elipse(0, -6, 138, 26, 26), hexc("#E9EEF5"), sombra=False, lw=5, seed=seed)
    forma(ctx, pts_elipse(0, -6 - 56 * k, 104, 56 * k, 28), hexc("#C8782B"), sombra=False, lw=6, seed=seed + 1, sombreado=0.15)
    forma(ctx, pts_elipse(-26, -6 - 72 * k, 46, 24 * k, 18), hexc("#E3A04A"), sombra=False, lw=3, seed=seed + 2, amp=0.5)
    for sx in (-1, 1):
        forma(ctx, pts_elipse(sx * 92, -6 - 58 * k, 22, 34 * k, 14), DOURADO_E, sombra=False, lw=5, seed=seed + 3 + sx)
        forma(ctx, pts_elipse(sx * 100, -6 - 94 * k, 10, 10, 10), BRANCO, sombra=False, lw=3, seed=seed + 6 + sx, amp=0.3)
    for j, x in enumerate((-70, -20, 36, 80)):
        forma(ctx, pts_elipse(x, -4, 14, 9, 10), hexc("#3E8E55"), sombra=False, lw=3, seed=seed + 10 + j, amp=0.3)   # ervas na borda da travessa
    return {"corpo": (-142, -130, 142, 22)}


def desenha_panetone(ctx, st, t, pal, seed):
    """Panetone com forminha de papel e frutas cristalizadas (cobre o 'bloco' amarelo do cenario). Base y 0."""
    forma(ctx, [(-46, 0), (46, 0), (40, -34), (-40, -34)], hexc("#C8322E"), sombra=False, lw=5, seed=seed)
    forma(ctx, pts_elipse(0, -50, 50, 40, 24), hexc("#E9B24E"), sombra=False, lw=6, seed=seed + 1, sombreado=0.12)
    for j, (x, y) in enumerate(((-22, -58), (8, -70), (26, -48), (-6, -44))):
        forma(ctx, pts_elipse(x, y, 6, 5, 8), hexc("#8E1B3A") if j % 2 else hexc("#3E8E55"), sombra=False, lw=2, seed=seed + 2 + j, amp=0.2)
    return {"corpo": (-50, -92, 50, 2)}



FRUTAS = ("#3E8E55", "#C8322E", "#F2C14E", "#E8801F", "#8E1B3A")


def desenha_torre_doce(ctx, st, t, pal, seed):
    """M 21/12 (panetone): TORRE de montinho. `doce` "fruta" (cubinhos verde/vermelho/amarelo, cristalizados) ou 'gota' (gotas de chocolate); `h` 0..1 = quantas das 8 fileiras
    (3 peças cada, a de baixo mais larga) ja subiram; `topo`: 1 poe a gota de chocolate escondida no meio da torre de frutas. Base em y 0, ~34 px por peça."""
    h = max(0.0, min(1.0, float(st.get("h", 1.0)))) * 8
    gota = st.get("doce") == "gota"
    for r in range(int(math.ceil(h - 1e-6))):
        k = min(1.0, h - r)                                  # a fileira que ainda sobe aparece pela metade
        n = 3 if r % 2 == 0 else 2
        for j in range(n):
            x = (j - (n - 1) / 2) * 38 + (4 if r % 2 else -3)
            y = -18 - r * 30 * k
            q = seed + r * 7 + j
            if gota:
                forma(ctx, [(x - 15, y + 12), (x - 12, y - 4), (x, y - 16), (x + 12, y - 4), (x + 15, y + 12), (x, y + 16)], hexc("#5A2E18"), sombra=False, lw=3, seed=q, amp=0.3)
                traco(ctx, [(x - 6, y - 4), (x - 1, y - 9)], lw=3, cor=hexc("#9A6A48"), seed=q + 1, amp=0)
            else:
                cor = hexc("#3E2418") if (st.get("topo") and r == 3 and j == 1) else hexc(FRUTAS[(r * 2 + j) % 3 if r % 2 == 0 else 3 - (j % 2)])
                forma(ctx, pts_ret(x, y, 17, 14, 4), cor, sombra=False, lw=3, seed=q, amp=0.3)
                traco(ctx, [(x - 9, y - 6), (x - 2, y - 8)], lw=3, cor=hexc("#FFFFFF"), alpha=0.5, seed=q + 1, amp=0)
    return {"corpo": (-70, -8 - 30 * 8, 70, 4)}


DESENHOS_CEIA_C = {"peru_assado": desenha_peru_assado, "panetone": desenha_panetone, "frango_assado": desenha_frango_assado, "parmesao": desenha_parmesao, "taca_vinho": desenha_taca_vinho, "lua_sono": desenha_lua_sono, "torre_doce": desenha_torre_doce}
BASE_SOMBRA = {"peru_assado": (0, 140), "panetone": (0, 50), "frango_assado": (0, 124), "parmesao": (0, 94), "taca_vinho": (0, 50), "torre_doce": (0, 60)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_CEIA_C)
    BASE.update(BASE_SOMBRA)
