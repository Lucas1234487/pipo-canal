"""Adereços do M 2026-12-13 (véspera x manhã de Natal): cartaz de barra horizontal (`cartaz_barra`: enche até `valor` com linha tracejada de 50%),
cartaz de 5 casinhas (`cartaz_casas`: `acende` 0..1 liga a primeira, com papel de presente voando e lua no telhado) e cartão-postal
da Alemanha (`cartao_postal`: sala à noite, vovó de cabelo branco, família e árvore; carimbo DEUTSCHLAND; nada religioso).
Cada desenho recebe (ctx, st, t, pal, seed) no centro do elemento e devolve {"corpo": caixa}. Teste: kit2d/testes/natal_cartaz/teste_natal_cartaz.py"""
import math
from estilo import INK, BRANCO, hexc, forma, traco, texto, pts_elipse, pts_ret, clamp

PAPEL, VERM, AMAR, VERDE = hexc("#FFF4DC"), hexc("#E8452C"), hexc("#FFC21A"), hexc("#2E7D4F")


def _papel(ctx, w, h, seed, fita=True):
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 14), PAPEL, seed=seed + 1, sombreado=0.05)
    if fita:
        forma(ctx, pts_ret(-46, -h / 2 - 14, 92, 30, 6), hexc("#E8D3A0"), sombra=False, lw=3, seed=seed + 2, amp=0.4)


def desenha_cartaz_barra(ctx, st, t, pal, seed):
    """Cartaz 520 x 360: barra horizontal que enche até `valor` (0..1 do cartaz = 100%; 0,43 = 43%), linha vermelha tracejada em 50%."""
    w, h = 520, 360
    _papel(ctx, w, h, seed)
    x0, x1, yb, hb = -210, 210, -10, 110
    v = clamp(st.get("valor", 0.43))
    forma(ctx, pts_ret(x0, yb, x1 - x0, hb, 12), hexc("#E4E7EF"), sombra=False, lw=5, seed=seed + 3, amp=0.5)
    if v > 0.01:
        forma(ctx, pts_ret(x0, yb, (x1 - x0) * v, hb, 12), AMAR, sombra=False, lw=5, seed=seed + 4, amp=0.5)
        ctx.save(); ctx.translate(x0 + 44, yb + hb / 2)       # solzinho na ponta da barra
        for k in range(8):
            a = k * math.pi / 4
            traco(ctx, [(math.cos(a) * 22, math.sin(a) * 22), (math.cos(a) * 34, math.sin(a) * 34)], lw=6, cor=VERM, seed=seed + 10 + k, amp=0.1)
        forma(ctx, pts_elipse(0, 0, 17, 17, 14), VERM, sombra=False, lw=4, seed=seed + 5, amp=0.3)
        ctx.restore()
    xm = x0 + (x1 - x0) * 0.5
    for k in range(7):                                         # linha tracejada de 50%
        y0 = yb - 40 + k * 26
        traco(ctx, [(xm, y0), (xm, y0 + 14)], lw=7, cor=VERM, seed=seed + 20 + k, amp=0.1)
    texto(ctx, "50%", xm, yb - 62, 44, cor=VERM, contorno=None, sombra=False)
    pct = st.get("rotulo", "43%")
    texto(ctx, pct, 0, 140, 90, cor=INK, contorno=None, sombra=False, max_w=300)
    return {"corpo": (-w / 2, -h / 2 - 20, w / 2, h / 2)}


def _casa(ctx, cx, cy, acesa, seed):
    cor = hexc("#FFD76A") if acesa else hexc("#C9D3E6")
    forma(ctx, pts_ret(cx - 38, cy - 20, 76, 62, 6), cor, sombra=False, lw=5, seed=seed, amp=0.5)
    forma(ctx, [(cx - 50, cy - 18), (cx + 50, cy - 18), (cx, cy - 66)], VERM if acesa else hexc("#8A93A8"), sombra=False, lw=5, seed=seed + 1, amp=0.5)
    forma(ctx, pts_ret(cx - 9, cy + 8, 18, 34, 3), hexc("#8A4B2A"), sombra=False, lw=4, seed=seed + 2, amp=0.3)


def desenha_cartaz_casas(ctx, st, t, pal, seed):
    """Cartaz 560 x 300: 5 casinhas de papel em fila; `acende` (0..1) acende a primeira (lua no telhado, papel de presente voando)."""
    w, h = 560, 300
    _papel(ctx, w, h, seed)
    ac = clamp(st.get("acende", 0.0))
    for i in range(5):
        _casa(ctx, -208 + i * 104, 30, i == 0 and ac > 0.3, seed + 10 + i * 3)
    if ac > 0.3:
        lua = (-208, -62)
        forma(ctx, pts_elipse(lua[0], lua[1] - 8, 17, 17, 14), AMAR, sombra=False, lw=4, seed=seed + 40, amp=0.3)
        forma(ctx, pts_elipse(lua[0] + 8, lua[1] - 12, 15, 15, 14), PAPEL, sombra=False, lw=0, seed=seed + 41, amp=0.1)
        for k in range(3):                                      # papel de presente voando
            u = (t * 0.9 + k * 0.33) % 1.0
            px, py = -208 + 30 + u * 60 + k * 14, -80 - u * 70
            ctx.save(); ctx.translate(px, py); ctx.rotate(u * 5 + k)
            forma(ctx, pts_ret(-12, -9, 24, 18, 3), [VERM, VERDE, AMAR][k], sombra=False, lw=3, seed=seed + 50 + k, amp=0.2)
            ctx.restore()
    return {"corpo": (-w / 2, -h / 2 - 20, w / 2, h / 2)}


def desenha_cartao_postal(ctx, st, t, pal, seed):
    """Cartão-postal 440 x 330 colado (fita): sala alemã à noite, árvore, vovó de cabelo branco e família, carimbo DEUTSCHLAND."""
    w, h = 440, 330
    ctx.save(); ctx.rotate(math.radians(-3))
    _papel(ctx, w, h, seed)
    ix, iy, iw, ih = -w / 2 + 22, -h / 2 + 22, w - 44, h - 84
    forma(ctx, pts_ret(ix, iy, iw, ih, 6), hexc("#26335E"), sombra=False, lw=4, seed=seed + 3, amp=0.4)
    forma(ctx, pts_ret(ix, iy + ih - 46, iw, 46, 4), hexc("#7A4B2A"), sombra=False, lw=3, seed=seed + 4, amp=0.3)       # piso
    forma(ctx, [(ix + 70, iy + ih - 40), (ix + 30, iy + ih - 40), (ix + 50, iy + 36)], VERDE, sombra=False, lw=4, seed=seed + 5, amp=0.4)   # árvore
    for k, (dx, dy) in enumerate(((46, 60), (36, 100), (58, 118))):
        ctx.arc(ix + dx, iy + dy, 5, 0, math.tau); ctx.set_source_rgb(*AMAR); ctx.fill()
    for k, (cx, cor, cab, r) in enumerate(((ix + 150, "#C8323C", "#FFFFFF", 22), (ix + 215, "#3E7A4A", "#6B4A2A", 20), (ix + 270, "#8FB8DE", "#2B2B2B", 14))):
        base = iy + ih - 20
        forma(ctx, pts_elipse(cx, base - r * 1.9, r * 0.95, r * 1.5, 14), hexc(cor), sombra=False, lw=3, seed=seed + 6 + k, amp=0.3)
        forma(ctx, pts_elipse(cx, base - r * 3.7, r * 0.8, r * 0.8, 12), hexc("#F6C9A0"), sombra=False, lw=3, seed=seed + 9 + k, amp=0.3)
        forma(ctx, pts_elipse(cx, base - r * 4.1, r * 0.85, r * 0.6, 12), hexc(cab), sombra=False, lw=3, seed=seed + 12 + k, amp=0.3)
    ctx.restore()
    ctx.save(); ctx.translate(0, h / 2 - 30); ctx.rotate(math.radians(-6))
    texto(ctx, st.get("carimbo", "DEUTSCHLAND"), 0, 8, 38, cor=VERM, contorno=None, sombra=False, max_w=330)
    ctx.restore()
    return {"corpo": (-w / 2, -h / 2 - 20, w / 2, h / 2)}


def desenha_etiqueta_lua(ctx, st, t, pal, seed):
    """Presente vermelho meio rasgado com etiqueta de LUA amarela bem visível (detalhe de rever do M 13/12). Base em y +60."""
    forma(ctx, pts_ret(-60, -30, 120, 90, 6), hexc("#D8352A"), sombra=False, lw=5, seed=seed + 1, amp=0.4, sombreado=0.1)
    forma(ctx, pts_ret(-10, -30, 20, 90, 3), AMAR, sombra=False, lw=3, seed=seed + 2, amp=0.2)
    forma(ctx, [(-60, -30), (-30, -64), (10, -30)], hexc("#F4E6C4"), sombra=False, lw=4, seed=seed + 3, amp=0.5)      # papel rasgado pendurado
    forma(ctx, pts_ret(-72, -56, 58, 22, 4), hexc("#F4E6C4"), sombra=False, lw=3, seed=seed + 4, amp=0.5)
    forma(ctx, pts_elipse(28, 20, 24, 24, 16), hexc("#FFF4DC"), sombra=False, lw=4, seed=seed + 5, amp=0.3)           # etiqueta
    forma(ctx, pts_elipse(28, 20, 15, 15, 14), AMAR, sombra=False, lw=0, seed=seed + 6, amp=0.2)
    forma(ctx, pts_elipse(34, 15, 13, 13, 14), hexc("#FFF4DC"), sombra=False, lw=0, seed=seed + 7, amp=0.1)
    return {"corpo": (-72, -64, 60, 60)}


def desenha_caneca_sol(ctx, st, t, pal, seed):
    """Caneca branca com SOL amarelo (time da manhã) e vapor. Base em y +70."""
    forma(ctx, pts_elipse(62, 4, 28, 32, 14), BRANCO, sombra=False, lw=7, seed=seed + 1, amp=0.4)
    forma(ctx, [(-54, -60), (54, -60), (48, 70), (-48, 70)], BRANCO, sombra=False, lw=7, seed=seed + 2, amp=0.5, sombreado=0.1)
    forma(ctx, pts_elipse(0, 6, 22, 22, 14), AMAR, sombra=False, lw=4, seed=seed + 3, amp=0.3)
    for k in range(8):
        a = k * math.pi / 4
        traco(ctx, [(math.cos(a) * 28, 6 + math.sin(a) * 28), (math.cos(a) * 38, 6 + math.sin(a) * 38)], lw=5, cor=hexc("#E8A800"), seed=seed + 10 + k, amp=0.1)
    for k in range(3):
        pts = [(-20 + k * 20 + math.sin(t * 2.2 + k + u * 4) * 8, -80 - u * 90) for u in (0, 0.33, 0.66, 1)]
        traco(ctx, pts, lw=6, cor=(1, 1, 1), alpha=0.6, seed=seed + 20 + k, amp=0.3)
    return {"corpo": (-60, -180, 92, 72)}


def desenha_mesa_ceia(ctx, st, t, pal, seed):
    """A mesa da ceia da sala_natal (a `frente` do cenário: toalha, peru, panetone) como OBJETO de fundo, para a mãe ficar NA FRENTE dela
    (decupagem: mesa atrás da mãe; a frente do cenário cobria o rosto). Use com `"frente": false` na cena. Origem: centro da tela (540, 960)."""
    import cenarios2
    S = cenarios2.Estado("sala_natal", pal, t, {"luz": "noite"}, seed)
    ctx.save(); ctx.translate(-540, -960)
    cenarios2.frente_sala_natal(ctx, S)
    ctx.restore()
    return {"corpo": (-20, 130, 560, 380)}


DESENHOS_NATAL_CARTAZ = {"mesa_ceia_m": desenha_mesa_ceia, "etiqueta_lua": desenha_etiqueta_lua, "caneca_sol": desenha_caneca_sol, "cartaz_barra": desenha_cartaz_barra, "cartaz_casas": desenha_cartaz_casas, "cartao_postal": desenha_cartao_postal}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_NATAL_CARTAZ)
    BASE.update({"etiqueta_lua": (60, 80), "caneca_sol": (70, 70)})
