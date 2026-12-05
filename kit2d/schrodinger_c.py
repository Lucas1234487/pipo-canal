"""Objetos do "o gato de Schrödinger nunca existiu" (2026-12-05_C) na sala de vó: forma + 2 tons + brilho.
  caixa_papelao (`parte` fundo/frente: o gato fica entre as duas; `aba` 0..1 fecha a tampa; base +110), retrato (caricatura de físico de óculos numa
  prateleira, plaqueta 1935; `ri` 0..1 gargalhada; base +175), atomo (num suporte de latão; `decidido` 0 pisca entre duas cores, 1 parado; `alt` do suporte;
  base +150), puf (nuvem de desenho; `u` 0..1), balao_caixa (balão de pensamento com caixa e gato), regua (régua de madeira da origem até `vetor`)."""
import math
from estilo import INK, BRANCO, AMARELO, hexc, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp, mix

PAPEL, PAPEL_E, PAPEL_C = hexc("#C98F52"), hexc("#9F6A36"), hexc("#E3B27A")
MAD, MAD_E = hexc("#9A5F34"), hexc("#6E4023")
LATAO, LATAO_C = hexc("#D9A52E"), hexc("#F7D774")


def _el(ctx, x, y, rx, ry, cor, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*cor, a); ctx.fill()


def _poli(ctx, pts, cor, lw=6, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*cor, a)
    if lw:
        ctx.fill_preserve(); ctx.set_line_join(1); ctx.set_line_width(lw); ctx.set_source_rgba(*INK, a); ctx.stroke()
    else:
        ctx.fill()


def desenha_caixa_papelao(ctx, st, t, pal, seed):
    parte = st.get("parte", "frente"); aba = clamp(st.get("aba", 0.0))
    if parte == "fundo":
        _poli(ctx, [(-160, -55), (160, -55), (150, 40), (-150, 40)], escurece(PAPEL_E, 0.28))       # interior
        _poli(ctx, [(-160, -55), (160, -55), (176, -128), (-176, -128)], PAPEL_C if aba < 0.05 else PAPEL, a=1.0 - aba)   # aba de trás em pé
        return {"corpo": (-180, -130, 180, 40)}
    _poli(ctx, [(-168, -38), (168, -38), (156, 110), (-156, 110)], PAPEL)                           # parede da frente
    _poli(ctx, [(96, -35), (165, -35), (154, 107), (88, 107)], PAPEL_E, 0)
    _poli(ctx, [(-22, -36), (22, -36), (22, 24), (-22, 24)], hexc("#EAD3A8"), 0, 0.95)               # fita adesiva
    traco(ctx, [(-134, 70), (-134, 36)], lw=8, cor=PAPEL_E, seed=seed + 1)                            # setinha "este lado pra cima"
    traco(ctx, [(-148, 50), (-134, 34), (-120, 50)], lw=8, cor=PAPEL_E, seed=seed + 2)
    _el(ctx, -126, -18, 26, 6, BRANCO, 0.35)
    for sx in (-1, 1):                                                                               # abas laterais: caem para fora ou fecham por cima
        k = aba
        p0, p1 = (sx * 168, -38), (sx * 160, -66)
        fora = [(sx * 232, 6), (sx * 224, -24)]
        dentro = [(sx * 2, -40), (sx * 2, -68)]
        a, b = [(fora[i][0] + (dentro[i][0] - fora[i][0]) * k, fora[i][1] + (dentro[i][1] - fora[i][1]) * k - 150 * math.sin(math.pi * k)) for i in (0, 1)]
        _poli(ctx, [p0, a, b, p1], PAPEL_C)
    return {"corpo": (-232, -70, 232, 110)}


def desenha_retrato(ctx, st, t, pal, seed):
    ri = clamp(st.get("ri", 0.0)); dy = math.sin(t * 17) * 5 * ri
    _poli(ctx, [(-165, 152), (165, 152), (158, 175), (-158, 175)], MAD)                               # prateleira
    forma(ctx, pts_ret(-122, -170, 244, 324, 16), LATAO, seed=seed + 1, sombreado=0.12)             # moldura
    forma(ctx, pts_ret(-100, -148, 200, 280, 8), hexc("#EFE0C0"), sombra=False, lw=5, seed=seed + 2)
    ctx.save(); ctx.rectangle(-98, -146, 196, 276); ctx.clip()
    ctx.translate(0, dy); ctx.rotate(math.sin(t * 8.5) * 0.06 * ri)
    forma(ctx, [(-88, 140), (-72, 52), (0, 34), (72, 52), (88, 140)], hexc("#3E4A66"), sombra=False, lw=5, seed=seed + 3)   # paletó
    _poli(ctx, [(-28, 42), (28, 42), (0, 96)], BRANCO, 4)
    _poli(ctx, [(-20, 50), (0, 60), (20, 50), (20, 72), (0, 62), (-20, 72)], hexc("#C0392B"), 3)      # gravata borboleta
    forma(ctx, pts_elipse(0, -42, 66, 82, 22), hexc("#F0C39C"), sombra=False, lw=5, seed=seed + 4)  # rosto
    for sx in (-1, 1):
        _el(ctx, sx * 68, -38, 13, 20, hexc("#E4AE86"))
    forma(ctx, [(-68, -52), (-72, -112), (-26, -136), (40, -132), (72, -98), (68, -52), (50, -94), (4, -108), (-46, -92)], hexc("#7A5A44"), sombra=False, lw=5, seed=seed + 5)
    for sx in (-1, 1):                                                                              # óculos redondos
        _el(ctx, sx * 30, -46, 26, 26, hexc("#CFEBF5"), 0.9)
        ctx.new_path(); ctx.arc(sx * 30, -46, 27, 0, 2 * math.pi); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
        if ri > 0.5:
            traco(ctx, [(sx * 30 - 12, -42), (sx * 30, -54), (sx * 30 + 12, -42)], lw=6, seed=seed + 6)
        else:
            _el(ctx, sx * 30, -45, 7, 8, INK)
        _el(ctx, sx * 40, -58, 6, 4, BRANCO, 0.9)
    traco(ctx, [(-5, -48), (5, -48)], lw=6, seed=seed + 7)
    traco(ctx, [(0, -30), (9, -12), (-2, -9)], lw=5, seed=seed + 8)
    if ri > 0.3:
        ab = 12 + 9 * abs(math.sin(t * 15))
        forma(ctx, [(-30, 8), (30, 8), (16, 10 + ab), (0, 14 + ab), (-16, 10 + ab)], hexc("#7C1F25"), sombra=False, lw=4, seed=seed + 9)
        _poli(ctx, [(-22, 10), (22, 10), (20, 15), (-20, 15)], BRANCO, 0)
    else:
        traco(ctx, [(-24, 12), (0, 19), (24, 10)], lw=6, seed=seed + 9)
    ctx.restore()
    forma(ctx, pts_ret(-62, 106, 124, 46, 8), LATAO_C, sombra=False, lw=5, seed=seed + 10)         # plaqueta
    texto(ctx, "1935", 0, 131, 36, cor=INK, contorno=None, sombra=False, max_w=110)
    traco(ctx, [(-111, -140), (-111, 40)], lw=7, cor=BRANCO, alpha=0.55, seed=seed + 11)
    return {"corpo": (-165, -170, 165, 175)}


def desenha_atomo(ctx, st, t, pal, seed):
    dec = clamp(st.get("decidido", 0.0)); alt = st.get("alt", 250)
    a, b = hexc("#FF5FA2"), hexc("#35D6C8")
    cor = b if dec > 0.5 or int(t * 6) % 2 else a
    cy = 150 - alt
    # suporte de latão apoiado no tampo
    forma(ctx, pts_elipse(0, 138, 86, 20, 18), LATAO, sombra=False, lw=5, seed=seed + 1)
    forma(ctx, pts_ret(-11, cy + 88, 22, 140 - cy - 88, 6), LATAO, sombra=False, lw=5, seed=seed + 2)
    forma(ctx, [(-44, cy + 74), (44, cy + 74), (20, cy + 102), (-20, cy + 102)], LATAO_C, sombra=False, lw=5, seed=seed + 3)
    _el(ctx, -30, 134, 24, 5, BRANCO, 0.5)
    _el(ctx, 0, cy, 128, 128, cor, 0.22)
    giro = t * (4.0 if dec < 0.5 else 0.8)
    for k in range(3):
        ang = k * math.pi / 3 + 0.2
        ctx.save(); ctx.translate(0, cy); ctx.rotate(ang)
        ctx.save(); ctx.scale(112, 40); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_line_width(11); ctx.set_source_rgb(*INK); ctx.stroke_preserve(); ctx.set_line_width(5); ctx.set_source_rgb(*BRANCO); ctx.stroke()
        ex, ey = 112 * math.cos(giro + k * 2.1), 40 * math.sin(giro + k * 2.1)
        _el(ctx, ex, ey, 17, 17, INK); _el(ctx, ex, ey, 12, 12, cor)
        ctx.restore()
    _el(ctx, 0, cy, 48, 48, INK); _el(ctx, 0, cy, 42, 42, cor); _el(ctx, 8, cy + 8, 30, 30, escurece(cor, 0.12), 0.6); _el(ctx, -15, cy - 16, 13, 9, BRANCO, 0.9)
    return {"corpo": (-128, cy - 128, 128, 160)}


def desenha_puf(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 0.0))
    if u <= 0.01 or u >= 0.99:
        return {"corpo": (-10, -10, 10, 10)}
    al = 1.0 if u < 0.65 else (0.99 - u) / 0.34
    r = 60 + 120 * min(1.0, u * 1.8)
    pts = [(math.cos(k * math.pi / 4) * r * 0.72, math.sin(k * math.pi / 4) * r * 0.5) for k in range(8)]
    for x, y in pts:
        _el(ctx, x, y, r * 0.45 + 6, r * 0.42 + 6, INK, al)
    for x, y in pts:
        _el(ctx, x, y, r * 0.45, r * 0.42, BRANCO, al)
    _el(ctx, 0, 0, r * 0.8, r * 0.56, BRANCO, al)
    _el(ctx, r * 0.2, r * 0.2, r * 0.45, r * 0.28, hexc("#D6DDEB"), al)
    for k in range(6):
        an = k * math.pi / 3 + 0.4
        traco(ctx, [(math.cos(an) * r * 1.25, math.sin(an) * r * 0.9), (math.cos(an) * r * 1.55, math.sin(an) * r * 1.15)], lw=9, cor=AMARELO, alpha=al, seed=seed + k)
    return {"corpo": (-r * 1.2, -r, r * 1.2, r)}


def desenha_balao_caixa(ctx, st, t, pal, seed):
    for k, (x, y, r) in enumerate(((-262, -172, 20), (-222, -128, 32))):
        _el(ctx, x, y, r + 6, r + 6, INK); _el(ctx, x, y, r, r, BRANCO)
    lobos = [(-150, -60, 90), (-50, -110, 100), (70, -105, 95), (160, -45, 90), (140, 55, 85), (20, 80, 105), (-110, 55, 90), (0, -10, 150)]
    for x, y, r in lobos:
        _el(ctx, x, y, r + 7, r + 7, INK)
    for x, y, r in lobos:
        _el(ctx, x, y, r, r, hexc("#F6F3FF"))
    _el(ctx, 40, 70, 120, 55, hexc("#DAD4F2"), 0.7)
    bob = math.sin(t * 3) * 4
    _poli(ctx, [(-120, 0), (120, 0), (108, -34), (-108, -34)], escurece(PAPEL_E, 0.25))
    LAR, LAR_E = hexc("#F2903A"), hexc("#C9661F")
    for sx in (-1, 1):                                                                               # orelhas
        _poli(ctx, [(sx * 58, -52 + bob), (sx * 56, -122 + bob), (sx * 12, -84 + bob)], LAR)
        _poli(ctx, [(sx * 48, -66 + bob), (sx * 47, -102 + bob), (sx * 26, -82 + bob)], hexc("#FFB7C5"), 0)
    _el(ctx, 0, -40 + bob, 70, 56, INK); _el(ctx, 0, -40 + bob, 64, 50, LAR)
    for x in (-18, 0, 18):
        traco(ctx, [(x, -84 + bob), (x, -68 + bob)], lw=7, cor=LAR_E, seed=seed + x)
    for sx in (-1, 1):                                                                               # olhos fechados de feliz
        traco(ctx, [(sx * 38, -38 + bob), (sx * 27, -50 + bob), (sx * 16, -38 + bob)], lw=6, seed=seed + sx)
    _el(ctx, 0, -24 + bob, 8, 6, hexc("#E85A7A"))
    traco(ctx, [(-14, -14 + bob), (-6, -8 + bob), (0, -16 + bob), (6, -8 + bob), (14, -14 + bob)], lw=5, seed=seed + 3)
    _poli(ctx, [(-125, -10), (125, -10), (114, 92), (-114, 92)], PAPEL)
    _poli(ctx, [(70, -7), (122, -7), (112, 89), (66, 89)], PAPEL_E, 0)
    for sx in (-1, 1):
        _poli(ctx, [(sx * 125, -10), (sx * 172, 18), (sx * 166, -6), (sx * 118, -32)], PAPEL_C)
    _el(ctx, -80, 8, 26, 6, BRANCO, 0.4)
    return {"corpo": (-272, -215, 250, 190)}


def desenha_regua(ctx, st, t, pal, seed):
    vx, vy = st.get("vetor", [-200, -200])
    n = math.hypot(vx, vy) or 1; px, py = -vy / n * 15, vx / n * 15
    _poli(ctx, [(px, py), (vx + px, vy + py), (vx - px, vy - py), (-px, -py)], hexc("#F2C14E"))
    for k in range(1, int(n // 28)):
        f = k * 28 / n; m = 1.0 if k % 2 == 0 else 0.5
        traco(ctx, [(vx * f - px, vy * f - py), (vx * f - px + px * m, vy * f - py + py * m)], lw=4, cor=MAD_E, seed=seed + k, amp=0)
    traco(ctx, [(vx * 0.05 + px * 0.4, vy * 0.05 + py * 0.4), (vx * 0.9 + px * 0.4, vy * 0.9 + py * 0.4)], lw=4, cor=BRANCO, alpha=0.7, seed=seed, amp=0)
    return {"corpo": (min(0, vx) - 16, min(0, vy) - 16, max(0, vx) + 16, max(0, vy) + 16)}


DESENHOS = {k[8:]: v for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA = {"caixa_papelao": (110, 200), "retrato": (175, 120), "atomo": (150, 95)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS)
    BASE.update(BASE_SOMBRA)
