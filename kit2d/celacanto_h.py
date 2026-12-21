"""Adereços do H 2026-12-22 (celacanto: "Extinto há 66 milhões de anos. Pescaram um vivo."), estilo isometrico_lofi, lugar `museu`. Origem = centro da base (y 0) salvo dito.
  celacanto        peixe azul-acinzentado #4A6FA5 de pintinhas brancas, ~300 px de comprimento (de lado), 4 nadadeiras grossas "feito pernas" e cauda com um lobo no meio.
                   `cor` "azul" | "marrom" (o da Indonésia: #6B4A2E, pintinhas douradas), `flip` 1 olha p/ a direita, -1 p/ a esquerda, `pisca` 0/1, `ondula` 0..1 (cauda e nadadeiras),
                   `olhar` -1..1 (pupila), `base` 0/1 (montado numa base de madeira com plaquinha de latão, inteiro e brilhante). Sem boca aberta, sem corte.
  aquario_vitrine  tanque de vidro baixo de museu, base de madeira, plaquinha `placa` (padrão "CELACANTO · EXTINTO?"); ~380 x 260. `n` 1..3 peixes (o 2º azul entra com `u2` 0..1,
                   o 3º, marrom, com `u3` 0..1), `pisca` 0/1, `ondula` 0..1, `olhar` -1..1, `fundo` 0..1 (água funda: raios de luz e pedras escuras), `bolhas` 0..1
  placa_fossil     laje de pedra cinza (rachada) com o contorno do mesmo peixe em relevo e plaquinha `placa` ("FÓSSIL"); fica em cima do pedestal_museu (~170 px, origem = centro da base)
  carrinho_mao     carrinho de mão de madeira de uma roda, ~330 x 190. `peixe` "rede" (peixe coberto pela rede molhada, só a cauda azul sai pela ponta da roda) | "aberto" (rede dobrada ao lado,
                   peixe inteiro de lado) | "vazio"; `rede` 0..1 (0 = rede cobrindo, 1 = rede subiu escorrendo e sumiu), `gotas` 0..1
  desenho_lapis    folha de papel com o peixe a lápis (~120 x 150, origem = centro). `u` 0..1 (o traço aparece), `envelope` 0..1 (a folha dobrada vira envelope fechado)
  mesinha_madeira  mesinha de madeira com gaveta e bloco de notas (~150 x 125; tampo a 112 px; `bloco` 0/1), para o telefone_preto e a folha
  trilha_farelo    pegadas de farelo de pipoca (3 bolinhas + palma, creme/dourado) de (`de` dx,dy) até a origem; `n` pegadas (14), `alfa` 0..1; sem destaque de propósito
Elenco: presets `marjorie_1938` e `smith_1939` em kit2d/elenco.py (vestido verde-musgo + cloche; terno cinza + óculos redondos + chapéu de feltro).
atalho: peixe é um desenho de lado com ondulação por seno (sem esqueleto); a rede é uma malha de linhas, não um tecido. Quando melhorar: rede que cai de verdade ao cobrir/descobrir.
Teste: kit2d/testes/celacanto_h/teste_celacanto_h.py"""
import math
import cairo
from estilo import INK, BRANCO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp

AZUL, AZUL_L = hexc("#4A6FA5"), hexc("#6C8FC4")
MARROM, MARROM_L = hexc("#6B4A2E"), hexc("#8A6444")
MADEIRA, MADEIRA_E = hexc("#9A6B3E"), hexc("#6E4A28")
PINTAS = [(-78, -22, 4), (-50, -34, 3.5), (-30, -8, 4.5), (-8, -30, 3.5), (14, -12, 4), (34, -32, 3.5), (52, -6, 4), (70, -24, 3.2), (-62, 6, 3.5), (-14, 10, 3.5), (28, 12, 3.5),
          (84, -6, 3), (-92, -6, 3), (6, -44, 3), (-40, 18, 3)]


def _bez(p0, p1, p2, p3, n=10):
    out = []
    for i in range(n):
        u = i / n; a = (1 - u) ** 3; b = 3 * u * (1 - u) ** 2; c = 3 * u * u * (1 - u); d = u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _halo(ctx, x, y, r, rgb, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()


def _el(ctx, x, y, rx, ry, cor, a=1.0, lw=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*cor, a)
    if lw:
        ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()


def _poli(ctx, pts, cor, a=1.0, lw=0):
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
    ctx.set_source_rgba(*cor, a)
    if lw:
        ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    else:
        ctx.fill()


# ------------------------------------------------------------------ o peixe (de lado, focinho para a direita, origem = centro do corpo)
def _peixe(ctx, t, seed, cor=AZUL, cor_l=AZUL_L, pinta=BRANCO, pisca=0, ondula=1.0, olhar=0.0, fase=0.0):
    w = ondula * math.sin(t * 2.2 + fase)
    # cauda (3 lobos: o do meio e' o "lobo extra"), gira no pedunculo
    ctx.save(); ctx.translate(-112, -4); ctx.rotate(0.10 * w)
    cauda = [(6, -12), (-24, -34), (-52, -52), (-46, -26), (-70, -14), (-48, -4), (-72, 4), (-46, 8), (-52, 30), (-52, 54), (-22, 36), (6, 14)]
    forma(ctx, cauda, escurece(cor, 0.08), sombra=False, lw=5, seed=seed + 1, amp=0.3, sombreado=0.12)
    ctx.restore()
    # nadadeiras dorsais
    forma(ctx, [(-8, -50), (6, -86), (20, -84), (40, -52)], escurece(cor, 0.1), sombra=False, lw=5, seed=seed + 2, amp=0.3)
    forma(ctx, [(-74, -36), (-70, -68), (-60, -72), (-42, -46)], escurece(cor, 0.1), sombra=False, lw=5, seed=seed + 3, amp=0.3)
    # as 4 nadadeiras "feito pernas": haste grossa + leque na ponta (as de tras ficam mais escuras)
    for (x0, y0, ang, comp, tras) in ((56, 36, 1.15, 52, 1), (-30, 38, 1.35, 50, 1), (46, 38, 0.95, 58, 0), (-42, 38, 1.5, 54, 0)):
        a = ang + 0.22 * math.sin(t * 2.0 + x0 * 0.05 + fase) * ondula
        x1, y1 = x0 - comp * math.cos(a) * 0.6, y0 + comp * math.sin(a)
        c = escurece(cor, 0.22) if tras else cor
        traco(ctx, [(x0, y0), (x1, y1)], lw=24, cor=INK, seed=seed + 6, amp=0)
        traco(ctx, [(x0, y0), (x1, y1)], lw=15, cor=c, seed=seed + 6, amp=0)
        forma(ctx, [(x1 - 18, y1 - 4), (x1 + 2, y1 - 10), (x1 + 20, y1 + 6), (x1 + 8, y1 + 22), (x1 - 14, y1 + 18)], c, sombra=False, lw=4, seed=seed + 9 + int(x0), amp=0.3)
    # corpo
    pts = _bez((152, 6), (146, -30), (90, -58), (20, -56)) + _bez((20, -56), (-40, -54), (-88, -34), (-114, -14)) + _bez((-114, -14), (-112, 10), (-90, 34), (-30, 46)) \
        + _bez((-30, 46), (30, 54), (130, 46), (152, 6))
    forma(ctx, pts, cor, sombra=False, lw=6, seed=seed + 20, amp=0.3, sombreado=0.1)
    ctx.save(); ctx.new_path()
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.clip()
    _poli(ctx, [(-120, 14), (160, 8), (160, 60), (-120, 60)], cor_l, 0.5)                    # barriga mais clara
    for (x, y, r) in PINTAS:
        _el(ctx, x, y, r, r * 0.9, pinta, 0.95)
    ctx.restore()
    traco(ctx, [(96, -40), (88, -10), (96, 24)], lw=4, cor=escurece(cor, 0.35), seed=seed + 21, amp=0.2)     # guelra
    # olho (sem boca aberta: so uma linha fechada)
    ex, ey = 122, -14
    if pisca > 0.5:
        traco(ctx, [(ex - 11, ey), (ex, ey + 4), (ex + 11, ey)], lw=5, seed=seed + 22, amp=0.1)
    else:
        _el(ctx, ex, ey, 12, 12, BRANCO, 1.0, lw=4); _el(ctx, ex + 3 * olhar, ey + 1, 6, 6, hexc("#14131C"), 1.0); _el(ctx, ex + 4 * olhar - 2, ey - 2, 2, 2, BRANCO, 1.0)
    traco(ctx, [(150, 12), (130, 18), (112, 16)], lw=4, cor=escurece(cor, 0.5), seed=seed + 23, amp=0.1)       # boca fechada
    return {"corpo": (-190, -90, 160, 70)}


def desenha_celacanto(ctx, st, t, pal, seed):
    cor, cor_l, pinta = (MARROM, MARROM_L, hexc("#E8C468")) if st.get("cor") == "marrom" else (AZUL, AZUL_L, BRANCO)
    flip = -1 if float(st.get("flip", 1)) < 0 else 1
    base = bool(st.get("base"))
    ctx.save()
    if base:        # peixe montado na base de madeira, inteiro e brilhante
        forma(ctx, pts_ret(-120, -30, 240, 30, 6), MADEIRA, sombra=False, lw=5, seed=seed + 40, amp=0.3, sombreado=0.1)
        forma(ctx, pts_ret(-134, -8, 268, 10, 4), MADEIRA_E, sombra=False, lw=4, seed=seed + 41, amp=0.2)
        forma(ctx, pts_ret(-30, -24, 60, 18, 3), hexc("#D9B45A"), sombra=False, lw=3, seed=seed + 42, amp=0.2)
        for k in range(2):
            traco(ctx, [(-72 + k * 130, -30), (-72 + k * 130, -80)], lw=7, cor=hexc("#B9BEC9"), seed=seed + 43 + k, amp=0.1)
        ctx.translate(0, -136)
    else:
        ctx.translate(0, -50)
    if flip < 0:
        ctx.scale(-1, 1)
    b = _peixe(ctx, t, seed, cor, cor_l, pinta, st.get("pisca", 0), float(st.get("ondula", 1.0)), float(st.get("olhar", 0.0)))
    if base:
        _halo(ctx, 30, -30, 120, (1, 1, 1), 0.10)
    ctx.restore()
    return {"corpo": (-190, -190 if base else -110, 170, 4)}


# ------------------------------------------------------------------ aquario-vitrine
def desenha_aquario_vitrine(ctx, st, t, pal, seed):
    W2, HT, HB = 186, 200, 38                                    # meia largura interna, altura do vidro, altura da base
    fundo = clamp(st.get("fundo", 0.0))
    n = int(st.get("n", 1))
    # base de madeira + plaquinha
    forma(ctx, pts_ret(-W2 - 14, -HB, 2 * W2 + 28, HB, 6), MADEIRA, sombra=False, lw=5, seed=seed + 1, amp=0.3, sombreado=0.12)
    forma(ctx, pts_ret(-W2 - 20, -HB - 10, 2 * W2 + 40, 14, 5), MADEIRA_E, sombra=False, lw=4, seed=seed + 2, amp=0.2)
    placa = st.get("placa", "CELACANTO · EXTINTO?")
    forma(ctx, pts_ret(-150, -HB + 7, 300, 24, 5), hexc("#EFE3C6"), sombra=False, lw=3, seed=seed + 3, amp=0.2)
    texto(ctx, placa, 0, -HB + 19, 17, cor=hexc("#3A2A18"), contorno=None, sombra=False, max_w=288)
    # agua
    top = -HB - HT
    ctx.save(); ctx.rectangle(-W2, top, 2 * W2, HT); ctx.clip()
    g = cairo.LinearGradient(0, top, 0, -HB)
    c0 = mix(hexc("#3C7DB0"), hexc("#0E2A55"), fundo * 0.8); c1 = mix(hexc("#1D4F86"), hexc("#06142E"), fundo * 0.9)
    g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *c1)
    ctx.set_source(g); ctx.paint()
    if fundo > 0.02:                       # raios de luz de cima
        for k in range(4):
            x = -130 + k * 88 + 12 * math.sin(t * 0.7 + k)
            _poli(ctx, [(x - 10, top), (x + 14, top), (x + 70, -HB), (x + 10, -HB)], (1, 0.95, 0.75), 0.09 * fundo)
    for k in range(9):                      # areia/pedras do fundo
        xs = -W2 + 22 + k * 40
        if fundo > 0.5:
            _el(ctx, xs, -HB - 8, 26 + (k % 3) * 6, 14 + (k % 2) * 6, hexc("#2A2A36"), 1.0, lw=4)
            _el(ctx, xs - 6, -HB - 14, 8, 4, hexc("#55556A"), 0.7)
        else:
            _el(ctx, xs, -HB - 6, 24, 9, hexc("#C9AE7A"), 1.0)
    for sx, h in ((-W2 + 30, 76), (W2 - 34, 60)):     # algas
        for j in range(3):
            xx = sx + (j - 1) * 12
            traco(ctx, [(xx, -HB - 4), (xx + 8 * math.sin(t * 1.3 + j + sx), -HB - h * 0.5), (xx - 4 * math.sin(t * 1.1 + j), -HB - h)], lw=7, cor=hexc("#2F8A5A" if fundo < 0.5 else "#1A5A44"), seed=seed + 7 + j, amp=0)
    # peixes
    ond, olh, pis = float(st.get("ondula", 1.0)), float(st.get("olhar", 0.0)), st.get("pisca", 0)
    cy = -HB - HT * 0.5 + 6 * math.sin(t * 0.9)
    if n <= 1:
        ctx.save(); ctx.translate(-14, cy + 8); ctx.scale(0.88, 0.88)
        _peixe(ctx, t, seed + 30, AZUL, AZUL_L, BRANCO, pis, ond, olh)
        ctx.restore()
    else:
        ctx.save(); ctx.translate(-82, cy - 38); ctx.scale(0.52, 0.52); _peixe(ctx, t, seed + 30, AZUL, AZUL_L, BRANCO, pis, ond, olh); ctx.restore()
        u2 = clamp(st.get("u2", 1.0)); ease = 1 - (1 - u2) ** 2
        ctx.save(); ctx.translate(90 + (1 - ease) * 300, cy + 6 + 6 * math.sin(t * 1.1)); ctx.scale(-0.50, 0.50)
        _peixe(ctx, t, seed + 31, AZUL, AZUL_L, BRANCO, 0, ond, 0, fase=1.4); ctx.restore()
        if n >= 3:
            u3 = clamp(st.get("u3", 1.0)); e3 = 1 - (1 - u3) ** 2
            ctx.save(); ctx.translate(-30 - (1 - e3) * 330, cy + 64 + 5 * math.sin(t * 1.2)); ctx.scale(0.50, 0.50)
            _peixe(ctx, t, seed + 32, MARROM, MARROM_L, hexc("#E8C468"), 0, ond, 0, fase=2.6); ctx.restore()
    # bolhas
    bol = clamp(st.get("bolhas", 0.4))
    for k in range(int(3 + 7 * bol)):
        u = (t * 0.35 + k * 0.173) % 1.0
        bx = -W2 + 40 + (k * 61) % (2 * W2 - 80) + 6 * math.sin(t * 2 + k)
        _el(ctx, bx, -HB - 10 - u * (HT - 20), 4 + (k % 3) * 2, 4 + (k % 3) * 2, (0.85, 0.95, 1.0), 0.55 * (1 - u * 0.5))
    ctx.restore()
    # vidro: moldura fina, reflexo e tampa
    ctx.rectangle(-W2, top, 2 * W2, HT); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    _poli(ctx, [(-W2 + 10, top + 8), (-W2 + 46, top + 8), (-W2 + 12, top + 90)], (1, 1, 1), 0.16)
    _poli(ctx, [(-W2 + 56, top + 8), (-W2 + 66, top + 8), (-W2 + 28, top + 96)], (1, 1, 1), 0.10)
    forma(ctx, pts_ret(-W2 - 8, top - 12, 2 * W2 + 16, 14, 4), hexc("#B9BEC9"), sombra=False, lw=4, seed=seed + 12, amp=0.2)
    return {"corpo": (-W2 - 20, top - 14, W2 + 20, 4)}


# ------------------------------------------------------------------ placa de pedra com o fossil
def desenha_placa_fossil(ctx, st, t, pal, seed):
    PED, PED_E, PED_L = hexc("#9A9AA0"), hexc("#6E6E78"), hexc("#B6B6BC")
    # laje fina em perspectiva isometrica (losango achatado) apoiada no topo do pedestal
    top = [(-74, -26), (0, -63), (74, -26), (0, 11)]
    _poli(ctx, [(-74, -26), (0, 11), (0, 25), (-74, -12)], PED_E, 1.0, 4)
    _poli(ctx, [(0, 11), (74, -26), (74, -12), (0, 25)], escurece(PED_E, 0.15), 1.0, 4)
    _poli(ctx, top, PED, 1.0, 5)
    ctx.save(); ctx.new_path(); ctx.move_to(*top[0]); [ctx.line_to(*p) for p in top[1:]]; ctx.close_path(); ctx.clip()
    # o peixe do fossil: o mesmo desenho, em relevo (contorno + pintinhas fundas) projetado no plano da laje
    ctx.save(); ctx.translate(0, -26); ctx.transform(cairo.Matrix(0.34, 0.17, -0.34, 0.17, 0, 0))
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = _bez((152, 6), (146, -30), (90, -58), (20, -56)) + _bez((20, -56), (-40, -54), (-88, -34), (-114, -14)) + _bez((-114, -14), (-112, 10), (-90, 34), (-30, 46)) \
        + _bez((-30, 46), (30, 54), (130, 46), (152, 6))
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
    ctx.set_source_rgb(*PED_L); ctx.fill_preserve(); ctx.set_source_rgb(*PED_E); ctx.set_line_width(9); ctx.stroke()
    _poli(ctx, [(-112, -10), (-168, -50), (-176, -20), (-190, -8), (-174, 6), (-170, 32), (-112, 14)], PED_L, 1.0, 0)
    ctx.move_to(-112, -10); ctx.line_to(-168, -50); ctx.line_to(-176, -20); ctx.line_to(-190, -8); ctx.line_to(-174, 6); ctx.line_to(-170, 32); ctx.line_to(-112, 14)
    ctx.set_source_rgb(*PED_E); ctx.set_line_width(8); ctx.stroke()
    for k in range(7):                                           # costelas/escamas do fossil
        traco(ctx, [(-70 + k * 26, -40), (-74 + k * 26, 26)], lw=5, cor=PED_E, seed=seed + k, amp=0)
    for (x, y, r) in PINTAS[:8]:
        ctx.arc(x, y, r * 1.6, 0, 2 * math.pi); ctx.set_source_rgb(*PED_E); ctx.fill()
    ctx.arc(122, -14, 9, 0, 2 * math.pi); ctx.set_source_rgb(*PED_E); ctx.fill()
    ctx.restore()
    traco(ctx, [(-40, -42), (-20, -30), (-34, -16)], lw=3, cor=PED_E, seed=seed + 9, amp=0)     # rachadura
    traco(ctx, [(30, -14), (46, -26), (38, -36)], lw=3, cor=PED_E, seed=seed + 10, amp=0)
    ctx.restore()
    _poli(ctx, top, (1, 1, 1), 0.0, 5)
    # plaquinha 'FÓSSIL' encostada na frente (`placa` vazia = sem plaquinha: o pedestal_museu ja traz a dele)
    if st.get("placa", "FÓSSIL"):
        ctx.save(); ctx.translate(0, 30)
        forma(ctx, pts_ret(-46, -14, 92, 28, 4), hexc("#EFE3C6"), sombra=False, lw=3, seed=seed + 11, amp=0.2)
        texto(ctx, st.get("placa", "FÓSSIL"), 0, 0, 17, cor=hexc("#3A2A18"), contorno=None, sombra=False, max_w=84)
        ctx.restore()
    return {"corpo": (-80, -70, 80, 46)}


# ------------------------------------------------------------------ carrinho de mao com rede
def _rede_malha(ctx, pts, seed, a=1.0, gotas=0.0, t=0.0):
    """Malha numa area (poligono suave): preenchimento verde translucido + linhas em losango + borda."""
    ctx.save()
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.clip_preserve()
    ctx.set_source_rgba(*hexc("#6F8F58"), 0.78 * a); ctx.fill_preserve()
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    ctx.new_path()
    for k in range(-8, 16):
        x = min(xs) + k * 22
        ctx.move_to(x, min(ys)); ctx.line_to(x + (max(ys) - min(ys)) * 0.9, max(ys))
        ctx.move_to(x + (max(ys) - min(ys)) * 0.9, min(ys)); ctx.line_to(x, max(ys))
    ctx.set_source_rgba(*hexc("#2F4A28"), 0.9 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    if gotas > 0.02:
        for k in range(7):
            u = (t * 1.1 + k * 0.17) % 1.0
            gx = min(xs) + (k + 0.5) * (max(xs) - min(xs)) / 7
            gy = max(ys) + 6 + u * 120 * gotas
            _poli(ctx, [(gx, gy - 9), (gx + 5, gy + 3), (gx - 5, gy + 3)], (0.6, 0.82, 1.0), 0.85 * a * (1 - u * 0.6))
            _el(ctx, gx, gy + 3, 5, 5, (0.6, 0.82, 1.0), 0.85 * a * (1 - u * 0.6))


def desenha_carrinho_mao(ctx, st, t, pal, seed):
    modo = st.get("peixe", "rede")
    r = clamp(st.get("rede", 0.0))
    # roda a esquerda (frente), pes das alças a direita
    _el(ctx, -110, -34, 36, 36, hexc("#2B2E3A"), 1.0, lw=5); _el(ctx, -110, -34, 14, 14, hexc("#C9CED8"), 1.0, lw=3)
    for sx in (-1, 1):                     # pernas
        traco(ctx, [(70 + sx * 12, -62), (84 + sx * 18, 0)], lw=11, cor=INK, seed=seed + 1, amp=0)
        traco(ctx, [(70 + sx * 12, -62), (84 + sx * 18, 0)], lw=6, cor=MADEIRA_E, seed=seed + 1, amp=0)
    # alças
    traco(ctx, [(-10, -76), (150, -108)], lw=16, cor=INK, seed=seed + 2, amp=0)
    traco(ctx, [(-10, -76), (150, -108)], lw=9, cor=MADEIRA, seed=seed + 2, amp=0)
    # caixa de madeira
    caixa = [(-150, -128), (110, -128), (82, -48), (-120, -48)]
    forma(ctx, caixa, MADEIRA, sombra=False, lw=6, seed=seed + 3, amp=0.3, sombreado=0.1)
    for k in range(3):
        traco(ctx, [(-138 + k * 8, -112 + k * 24), (98 - k * 8 - 4, -112 + k * 24)], lw=3, cor=MADEIRA_E, seed=seed + 4 + k, amp=0)
    if modo in ("rede", "aberto"):
        # peixe dentro (a "ponta" com a cauda para fora fica no lado da roda)
        ctx.save(); ctx.translate(-20, -122); ctx.scale(0.8, 0.8); ctx.rotate(0.03)
        _peixe(ctx, t, seed + 50, AZUL, AZUL_L, BRANCO, 0, 0.35)
        ctx.restore()
        # a frente da caixa cobre a barriga do peixe
        forma(ctx, [(-150, -86), (100, -86), (82, -48), (-120, -48)], MADEIRA, sombra=False, lw=6, seed=seed + 8, amp=0.3, sombreado=0.1)
        for k in range(2):
            traco(ctx, [(-134 + k * 6, -74 + k * 20), (88 - k * 6, -74 + k * 20)], lw=3, cor=MADEIRA_E, seed=seed + 9 + k, amp=0)
    if modo == "rede" and r < 0.98:
        a = 1 - clamp((r - 0.55) / 0.45)
        dy = -r * 230
        _rede_malha(ctx, [(-96, -160 + dy), (0, -186 + dy * 1.05), (116, -164 + dy), (122, -84 + dy * 0.8), (0, -66 + dy * 0.7), (-106, -80 + dy * 0.8)], seed + 60, a, 1.0 if 0.02 < r < 0.98 else 0.0, t)
    if modo == "aberto":                     # rede dobrada na beira
        _rede_malha(ctx, [(-90, -52), (-30, -66), (30, -56), (60, -34), (-10, -22), (-80, -28)], seed + 61, 1.0)
    return {"corpo": (-190, -190, 170, 4)}


# ------------------------------------------------------------------ folha com desenho a lapis / envelope
def desenha_desenho_lapis(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 1.0)); env = clamp(st.get("envelope", 0.0))
    ctx.save()
    if env < 0.5:
        ctx.rotate(-0.06)
        forma(ctx, pts_ret(-60, -78, 120, 156, 3), hexc("#FBF5E4"), sombra=False, lw=4, seed=seed + 1, amp=0.2)
        ctx.save(); ctx.translate(0, -2); ctx.scale(0.34, 0.34)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        pts = _bez((152, 6), (146, -30), (90, -58), (20, -56)) + _bez((20, -56), (-40, -54), (-88, -34), (-114, -14)) + _bez((-114, -14), (-112, 10), (-90, 34), (-30, 46)) \
            + _bez((-30, 46), (30, 54), (130, 46), (152, 6))
        k = max(2, int(len(pts) * u))
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[:k]]
        ctx.set_source_rgba(0.28, 0.28, 0.32, 0.9); ctx.set_line_width(7); ctx.stroke()
        if u > 0.5:
            for (x, y, f) in ((56, 36, 1.15), (-30, 38, 1.35), (46, 38, 0.95), (-42, 38, 1.5)):
                ctx.move_to(x, y); ctx.line_to(x - 20, y + 40 * math.sin(f)); ctx.set_line_width(7); ctx.stroke()
            ctx.move_to(-112, -4); ctx.line_to(-160, -40); ctx.line_to(-166, 0); ctx.line_to(-160, 36); ctx.close_path(); ctx.set_line_width(7); ctx.stroke()
            ctx.arc(122, -14, 8, 0, 2 * math.pi); ctx.fill()
        ctx.restore()
        for j in range(3):                                         # linhas de anotacao
            traco(ctx, [(-44, 36 + j * 11), (30 - j * 12, 36 + j * 11)], lw=2.5, cor=(0.45, 0.45, 0.5), seed=seed + 5 + j, amp=0)
    if env > 0.05:
        ctx.restore(); ctx.save()
        k = clamp((env - 0.3) / 0.7)
        forma(ctx, pts_ret(-70, -46, 140, 96, 4), hexc("#E8D9B5"), sombra=False, lw=4, seed=seed + 20, amp=0.2)
        traco(ctx, [(-70, -46), (0, 8 * k + 0), (70, -46)], lw=3, cor=hexc("#B59C6A"), seed=seed + 21, amp=0)
        forma(ctx, [(-70, -46), (70, -46), (0, -46 + 52 * k)], hexc("#EFE3C6"), sombra=False, lw=4, seed=seed + 22, amp=0.2)
        _el(ctx, 0, -46 + 52 * k, 9, 9, hexc("#C0362C"), 1.0, lw=3)
    ctx.restore()
    return {"corpo": (-70, -80, 70, 52)}


# ------------------------------------------------------------------ trilha de farelo
def desenha_trilha_farelo(ctx, st, t, pal, seed):
    de = st.get("de", [-420, -210])
    n = int(st.get("n", 14)); a = clamp(st.get("alfa", 1.0))
    CRE, DOU = hexc("#FFF3C4"), hexc("#E8B64A")
    for k in range(n):
        u = k / max(1, n - 1)
        x, y = de[0] * (1 - u), de[1] * (1 - u)
        lado = 1 if k % 2 else -1
        ctx.save(); ctx.translate(x, y + lado * 7)
        ctx.rotate(math.atan2(-de[1], -de[0]) * 0.5 - 0.1)
        _el(ctx, 0, 0, 9, 6, DOU, 0.9 * a); _el(ctx, -1, -1, 7, 4.5, CRE, 0.95 * a)
        for j in range(3):
            _el(ctx, 11, -5 + j * 5, 3.2, 2.8, CRE, 0.95 * a)
        ctx.restore()
    return {"corpo": (min(de[0], 0) - 20, min(de[1], 0) - 20, max(de[0], 0) + 20, max(de[1], 0) + 20)}


# ------------------------------------------------------------------ mesinha de madeira do telefone
def desenha_mesinha_madeira(ctx, st, t, pal, seed):
    """Mesinha de madeira com gaveta (~150 x 120): o tampo fica a 112 px do chao; bloco de notas em cima (`bloco` 0/1)."""
    for sx in (-1, 1):
        forma(ctx, [(sx * 58 - 7, -104), (sx * 58 + 7, -104), (sx * 62 + 5, 0), (sx * 62 - 5, 0)], MADEIRA_E, sombra=False, lw=4, seed=seed + 1 + sx, amp=0.2)
    forma(ctx, pts_ret(-72, -112, 144, 12, 3), MADEIRA, sombra=False, lw=5, seed=seed + 3, amp=0.2, sombreado=0.1)
    forma(ctx, pts_ret(-60, -100, 120, 34, 3), MADEIRA_E, sombra=False, lw=4, seed=seed + 4, amp=0.2)
    forma(ctx, pts_ret(-10, -88, 20, 8, 3), hexc("#D9B45A"), sombra=False, lw=2, seed=seed + 5, amp=0.1)
    if st.get("bloco", 1):
        forma(ctx, [(30, -113), (62, -113), (62, -124), (30, -124)], hexc("#FBF5E4"), sombra=False, lw=3, seed=seed + 6, amp=0.1)
    return {"corpo": (-76, -126, 76, 2)}


DESENHOS_CELACANTO_H = {"mesinha_madeira": desenha_mesinha_madeira, "celacanto": desenha_celacanto, "aquario_vitrine": desenha_aquario_vitrine, "placa_fossil": desenha_placa_fossil, "carrinho_mao": desenha_carrinho_mao,
                        "desenho_lapis": desenha_desenho_lapis, "trilha_farelo": desenha_trilha_farelo}
BASE_SOMBRA = {"trilha_farelo": (0, 1), "mesinha_madeira": (0, 120), "celacanto": (0, 300), "aquario_vitrine": (0, 380), "placa_fossil": (0, 160), "carrinho_mao": (0, 300), "desenho_lapis": (0, 120)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_CELACANTO_H)
    BASE.update(BASE_SOMBRA)
