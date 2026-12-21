"""Adereços do C 2026-12-22 (Spot the clue ep. 2, parte 2: a solução do caso 'A bola de vidro da vovó'), pequenos, sobre as peças de kit2d/pista_h.py:
`balao_alibi` (balão de pensamento com o álibi da parte 1 dentro; `quem` 'davi' = pia com prato e espuma, 'katia' = presente sendo embrulhado na cama; `lado` -1/1 = rabinho de bolinhas para a esquerda/direita; centro do balão),
`interrogacao` (um '?' grande de contorno grosso; `alt` 0..1 = altura do quique (0 = no chão, achata um pouco), centro; animar `alt` com muda),
`ponta_asa` (ponta da asa do pintinho entrando pelo canto de baixo da tela, cobrindo parte de quem está embaixo; `lado` -1/1 = de que lado entra; `u` 0..1 quanto entra; base em y 0, ~230 de largura),
`fila_padaria` (fachada da padaria à noite com toldo, porta acesa e `n` silhuetas em fila na calçada; `u` 0..1 = a fila some de uma vez (cada uma encolhe e vira fumaça); base em y 0, ~520 de largura),
`circulo_marca` (anel amarelo de lupa que bate em volta de um número; `u` 0..1 desenha/bate; centro; `rx`, `ry`).
atalho: desenhos de 1 forma + 2 tons, sem animação interna (a fila some por `u`, o '?' quica por `alt`). Quando melhorar: fila com pessoas diferentes (bolsa, boné) e o toldo balançando.
Teste: kit2d/testes/pista_c/teste_pista_c.py"""
import math
from estilo import INK, BRANCO, hexc, forma, traco, texto, pts_elipse, pts_ret, clamp

NUV = hexc("#F7F3FF")
AMARELO = hexc("#FFD23F")


def _bola(ctx, cx, cy, r, cor, lw, seed):
    forma(ctx, pts_elipse(cx, cy, r, r, 16), cor, sombra=False, lw=lw, seed=seed, amp=0.4, sombreado=0.1)


def _nuvem(ctx, w, h, seed):
    for k in range(10):
        a = 2 * math.pi * k / 10
        _bola(ctx, math.cos(a) * w * 0.4, math.sin(a) * h * 0.4, h * 0.2, NUV, 6, seed + k)
    forma(ctx, pts_elipse(0, 0, w * 0.45, h * 0.44, 26), NUV, sombra=False, lw=0, seed=seed + 20, amp=0.2, contorno=None)


def desenha_balao_alibi(ctx, st, t, pal, seed):
    """Balão de pensamento ~330 x 260 (centro). Dentro, o álibi da parte 1, em miniatura."""
    lado = -1 if float(st.get("lado", -1)) < 0 else 1
    w, h = 330, 250
    for k, (bx, by, r) in enumerate(((0.30, 0.62, 18), (0.38, 0.78, 12), (0.43, 0.9, 8))):
        _bola(ctx, lado * w * bx, h * by, r, NUV, 4, seed + 30 + k)
    _nuvem(ctx, w, h, seed)
    quem = st.get("quem", "davi")
    if quem == "davi":      # pia com prato ensaboado, torneira e bolhas
        forma(ctx, pts_ret(-100, 20, 200, 62, 10), hexc("#9FB4C8"), sombra=False, lw=5, seed=seed + 50, sombreado=0.1)       # pia
        forma(ctx, pts_ret(-84, 30, 168, 22, 8), hexc("#DDF1F7"), sombra=False, lw=3, seed=seed + 51)                       # agua
        forma(ctx, pts_elipse(0, 8, 56, 14, 18), BRANCO, sombra=False, lw=4, seed=seed + 52)                                 # prato
        forma(ctx, pts_elipse(0, 4, 36, 7, 14), hexc("#E8EEF5"), sombra=False, lw=0, seed=seed + 53, contorno=None)
        traco(ctx, [(70, 20), (70, -50), (40, -66), (20, -62)], lw=9, cor=hexc("#8FA4AE"), seed=seed + 54, amp=0.3)           # torneira
        for k, (x, y, r) in enumerate(((-52, -14, 12), (-70, -36, 8), (-30, -34, 9), (48, -4, 7), (-8, -52, 6))):
            forma(ctx, pts_elipse(x, y, r, r, 12), hexc("#EAF8FF"), sombra=False, lw=3, seed=seed + 60 + k, amp=0.2)       # bolhas
    else:                   # katia: cama com presente roxo sendo embrulhado e rolo de papel
        forma(ctx, pts_ret(-110, 30, 220, 56, 10), hexc("#B8C4E8"), sombra=False, lw=5, seed=seed + 50, sombreado=0.1)       # cama
        forma(ctx, pts_ret(-110, 8, 44, 40, 10), hexc("#F7F0DD"), sombra=False, lw=4, seed=seed + 51)                        # travesseiro
        forma(ctx, pts_ret(-30, -30, 90, 62, 6), hexc("#7A4FC8"), sombra=False, lw=5, seed=seed + 52, sombreado=0.1)         # presente
        forma(ctx, pts_ret(-4, -30, 14, 62, 3), AMARELO, sombra=False, lw=3, seed=seed + 53)                                 # fita
        forma(ctx, pts_elipse(-10, -38, 14, 9, 12), AMARELO, sombra=False, lw=3, seed=seed + 54)
        forma(ctx, pts_elipse(10, -38, 14, 9, 12), AMARELO, sombra=False, lw=3, seed=seed + 55)
        forma(ctx, pts_ret(78, -36, 34, 66, 8), hexc("#7A4FC8"), sombra=False, lw=4, seed=seed + 56)                         # rolo de papel
        forma(ctx, pts_elipse(95, -36, 17, 6, 12), hexc("#E6D5FF"), sombra=False, lw=3, seed=seed + 57)
        for k, (x, y) in enumerate(((-14, -2), (30, -10), (40, 14))):
            forma(ctx, pts_elipse(x, y, 4, 4, 8), hexc("#FFE08A"), sombra=False, lw=0, seed=seed + 70 + k, contorno=None)
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2 + 30)}


def desenha_interrogacao(ctx, st, t, pal, seed):
    """'?' grande amarelo de contorno grosso. `alt` 0 = no chao (achatado), 1 = no alto (esticado). Base visual em y ~ +110."""
    alt = clamp(float(st.get("alt", 0.0)), 0.0, 1.5)
    ctx.save()
    sq = 1.0 + 0.12 * alt - (0.18 if alt < 0.05 else 0.0)
    ctx.translate(0, 100 * (1 - sq)); ctx.scale(1.0 / sq ** 0.5, sq)
    texto(ctx, "?", 0, 0, 230, cor=AMARELO, contorno=INK, lw=14, sombra=False)
    ctx.restore()
    return {"corpo": (-80, -130, 80, 130)}


def desenha_ponta_asa(ctx, st, t, pal, seed):
    """Ponta da asa amarela do pintinho entrando de lado (`lado` -1 entra pela esquerda, 1 pela direita), 3 penas arredondadas. Base y 0."""
    u = clamp(float(st.get("u", 1.0)))
    lado = -1 if float(st.get("lado", 1)) < 0 else 1
    if u < 0.02:
        return {"corpo": (0, 0, 1, 1)}
    ctx.save(); ctx.scale(lado, 1); ctx.translate((1 - u) * 160, 0)
    cor, cor_e = hexc("#FFD84A"), hexc("#E8B93A")
    for k, (x, y, rx, ry, rot) in enumerate(((-6, -34, 120, 40, -0.10), (-26, -88, 112, 38, -0.28), (-50, -140, 98, 34, -0.46))):
        ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
        forma(ctx, pts_elipse(0, 0, rx, ry, 22), cor, sombra=False, lw=6, seed=seed + k, sombreado=0.12, amp=0.4)
        traco(ctx, [(-rx * 0.5, 0), (rx * 0.35, 0)], lw=4, cor=cor_e, seed=seed + 10 + k, amp=0.2)
        ctx.restore()
    ctx.restore()
    return {"corpo": (-130, -180, 130, 4)}


def desenha_fila_padaria(ctx, st, t, pal, seed):
    """Fachada de padaria a noite + fila de silhuetas na calçada. Base y 0 (calçada), ~520 de largura, ~460 de altura."""
    u = clamp(float(st.get("u", 0.0))); n = int(st.get("n", 4))
    forma(ctx, pts_ret(-250, -330, 500, 330, 6), hexc("#6A4A57"), sombra=False, lw=6, seed=seed, sombreado=0.08)               # parede
    forma(ctx, pts_ret(-62, -250, 124, 250, 6), hexc("#FFD98A"), sombra=False, lw=6, seed=seed + 1)                             # porta acesa
    traco(ctx, [(0, -250), (0, 0)], lw=5, seed=seed + 2, amp=0)
    forma(ctx, pts_ret(-200, -250, 110, 120, 6), hexc("#FFE9B0"), sombra=False, lw=5, seed=seed + 3)                            # vitrine
    traco(ctx, [(-145, -250), (-145, -130)], lw=4, seed=seed + 4, amp=0)
    forma(ctx, [(-270, -330), (270, -330), (240, -392), (-240, -392)], hexc("#C8323A"), sombra=False, lw=6, seed=seed + 5)         # toldo
    for k in range(6):
        x0 = -270 + 90 * k
        if k % 2 == 0:
            forma(ctx, [(x0, -330), (x0 + 90, -330), ((x0 + 90) * 0.889, -392), (x0 * 0.889, -392)], BRANCO, sombra=False, lw=0, seed=seed + 6 + k, contorno=None, amp=0.0)
    forma(ctx, pts_ret(-110, -460, 220, 56, 10), hexc("#F7F0DD"), sombra=False, lw=5, seed=seed + 20)                           # placa
    texto(ctx, "PADARIA", 0, -432, 36, cor=hexc("#7A3B1E"), contorno=None, sombra=False, max_w=200)
    for k in range(n):                                                                                                           # fila: silhuetas a direita da porta
        a = clamp(u * 1.6 - (k * 0.12), 0.0, 1.0)
        if a >= 1.0:
            continue
        s = 1.0 - 0.8 * a
        x = 300 + k * 64
        ctx.save(); ctx.translate(x, 0); ctx.scale(s, s)
        cor = hexc("#2A2236")
        forma(ctx, pts_ret(-22, -118, 44, 118, 14), cor, sombra=False, lw=4, seed=seed + 40 + k, amp=0.3)
        forma(ctx, pts_elipse(0, -150, 24, 26, 14), cor, sombra=False, lw=4, seed=seed + 50 + k, amp=0.3)
        ctx.restore()
        if 0 < a:      # fumacinha que fica onde a silhueta estava
            ctx.save(); ctx.translate(x, -60 - 70 * a); ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - a))
            ctx.arc(0, 0, 18 + 26 * a, 0, 2 * math.pi); ctx.fill(); ctx.restore()
    return {"corpo": (-270, -470, 300 + 64 * n, 6)}


def desenha_circulo_marca(ctx, st, t, pal, seed):
    """Anel amarelo de lupa em volta de um número. `rx`,`ry` (padrão 260 x 120). `u` 0 -> 1: desenha o anel e 'bate' (passa de 1,12 e assenta)."""
    u = clamp(float(st.get("u", 1.0)))
    if u < 0.02:
        return {"corpo": (0, 0, 1, 1)}
    rx, ry = float(st.get("rx", 260)), float(st.get("ry", 120))
    k = 1.0 + (0.10 * math.sin(u * math.pi) if u < 1 else 0.0)
    n = 40; m = max(3, int(n * min(u * 1.4, 1.0)))
    pts = [(rx * k * math.cos(-math.pi / 2 + 2 * math.pi * i / n), ry * k * math.sin(-math.pi / 2 + 2 * math.pi * i / n)) for i in range(m + 1)]
    traco(ctx, pts, lw=22, cor=INK, seed=seed, amp=1.2)
    traco(ctx, pts, lw=12, cor=AMARELO, seed=seed, amp=1.2)
    return {"corpo": (-rx * 1.1, -ry * 1.1, rx * 1.1, ry * 1.1)}


DESENHOS_PISTA_C = {"balao_alibi": desenha_balao_alibi, "interrogacao": desenha_interrogacao, "ponta_asa": desenha_ponta_asa,
                    "fila_padaria": desenha_fila_padaria, "circulo_marca": desenha_circulo_marca}
BASE_SOMBRA = {"ponta_asa": (0, 110), "fila_padaria": (0, 200)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_PISTA_C)
    BASE.update(BASE_SOMBRA)
