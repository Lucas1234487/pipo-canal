"""Adereços do H 2026-12-16 (Trégua de Natal de 1914: 'jogo' ou pelada?), estilo misto, tudo chapado e SEM arma, SEM corpo, SEM sangue.
`bola_couro` (bola de couro antiga; origem = base), `bone_chao` (boné de lã ou quepe redondo caído na geada; `tipo` "la"|"quepe"; origem = base),
`lanterna_chao` (lanterna acesa; origem = base), `fileira_luzes` (linha baixa de terra com arvorezinhas de velas e lanternas; `acesas` 0..1 acende uma a uma; origem = base da linha),
`soldados_miudos` (silhuetas pequenas e desarmadas: `busto` True = só cabeças e ombros cantando; `n`; `corre` 0..1 faz o bolo de gente correr; origem = base),
`foto_sepia` (foto antiga de soldados cabeceando uma bola num campo de sol; `moldura` porta-retrato; `giro` 0..1 vira a foto e mostra o verso com um carimbo sem texto; origem = centro),
`jornal_antigo` (jornal amarelado; `manchete` {en,pt}; origem = centro), `cartas_barbante` (maço de cartas amarradas; `aberta` 0..1 abre uma; origem = centro),
`guardanapo_placar` (guardanapo com o placar à caneta; `placar` texto, `interroga` True põe o '?'; origem = centro), `barra_choco` e `lata_cigarros` (presentes da trégua; origem = centro).
Cada desenho recebe (ctx, st, t, pal, seed) e devolve {"corpo": caixa}. Teste: kit2d/testes/tregua_h/teste_tregua_h.py"""
import math
import random
import cairo
from estilo import INK, hexc, texto, clamp, escurece

CREME, CREME_D = hexc("#F4EBDC"), hexc("#E3D6C0")
MARINHO, MARINHO2 = hexc("#1E2A4A"), hexc("#31426F")
AMBAR, AMBAR_L = hexc("#F5A623"), hexc("#FFD663")
TERRA, TERRA_D = hexc("#6B5240"), hexc("#4A382B")
GEADA = hexc("#F2F7F8")
VERDE_ESC = hexc("#238579")
SEPIA, SEPIA_D, SEPIA_L = hexc("#B98B5A"), hexc("#7A5636"), hexc("#E6CFA6")


def _poli(ctx, pts, cor, lw=4, fecha=True, contorno=True, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if fecha:
        ctx.close_path()
    ctx.set_source_rgba(*cor, a)
    if contorno:
        ctx.fill_preserve(); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_width(lw); ctx.set_source_rgb(*INK); ctx.stroke()
    else:
        ctx.fill()


def _rr(ctx, x, y, w, h, r, cor, lw=4, contorno=True, a=1.0):
    r = max(0, min(r, w / 2, h / 2))
    ctx.new_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    ctx.set_source_rgba(*cor, a)
    if contorno:
        ctx.fill_preserve(); ctx.set_line_width(lw); ctx.set_source_rgb(*INK); ctx.stroke()
    else:
        ctx.fill()


def _circ(ctx, x, y, r, cor, lw=4, contorno=True, a=1.0):
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source_rgba(*cor, a)
    if contorno:
        ctx.fill_preserve(); ctx.set_line_width(lw); ctx.set_source_rgb(*INK); ctx.stroke()
    else:
        ctx.fill()


def _elip(ctx, x, y, rx, ry, cor, lw=4, contorno=True, a=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*cor, a)
    if contorno:
        ctx.fill_preserve(); ctx.save(); ctx.set_line_width(lw); ctx.set_source_rgb(*INK); ctx.stroke(); ctx.restore()
    else:
        ctx.fill()


def _linha(ctx, pts, lw=3, cor=INK, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*cor, a); ctx.stroke()


def _brilho(ctx, x, y, r, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *AMBAR_L, a); g.add_color_stop_rgba(0.5, *AMBAR, a * 0.35); g.add_color_stop_rgba(1, *AMBAR, 0)
    ctx.save(); ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill(); ctx.restore()


# ------------------------------------------------------------------ bola de couro (origem = base)
def _bola(ctx, cx, cy, r):
    _circ(ctx, cx, cy, r, hexc("#A8693A"), lw=4)
    _circ(ctx, cx - r * 0.3, cy - r * 0.3, r * 0.22, hexc("#C98B58"), contorno=False, a=0.8)
    ctx.save(); ctx.new_path(); ctx.arc(cx, cy, r - 2, 0, 2 * math.pi); ctx.clip()
    for k in (-1, 0, 1):                                       # gomos costurados
        _linha(ctx, [(cx + k * r * 0.52 - r * 0.1, cy - r), (cx + k * r * 0.62, cy), (cx + k * r * 0.52 - r * 0.1, cy + r)], lw=3, cor=hexc("#5A3720"))
    _linha(ctx, [(cx - r, cy), (cx, cy + r * 0.12), (cx + r, cy)], lw=3, cor=hexc("#5A3720"), a=0.8)
    ctx.restore()


def desenha_bola_couro(ctx, st, t, pal, seed):
    """Bola de couro antiga (diâmetro 76). `gira` (graus) roda as costuras."""
    r = 38
    ctx.save(); ctx.translate(0, -r); ctx.rotate(math.radians(st.get("gira", 0.0)))
    _bola(ctx, 0, 0, r)
    ctx.restore()
    return {"corpo": (-r, -2 * r, r, 0)}


# ------------------------------------------------------------------ boné de lã / quepe caído (origem = base)
def desenha_bone_chao(ctx, st, t, pal, seed):
    """Boné de lã marrom (`modelo`="la") ou quepe cinza redondo com faixa vermelha (`modelo`="quepe"), caído na geada (96 x 52)."""
    if st.get("modelo", "la") == "quepe":
        cor = hexc(st.get("cor", "#4A5560"))
        _elip(ctx, 0, -14, 52, 14, escurece(cor, 0.25), lw=4)                              # a copa vista de cima
        _poli(ctx, [(-50, -14), (-44, -40), (-20, -52), (20, -52), (44, -40), (50, -14), (30, -4), (-30, -4)], cor, lw=4)
        _poli(ctx, [(-49, -18), (49, -18), (50, -10), (-50, -10)], hexc("#C0504D"), lw=3)  # faixa vermelha
        _elip(ctx, 0, -48, 24, 5, escurece(cor, 0.1), contorno=False, a=0.8)
    else:
        cor = hexc(st.get("cor", "#8A6A47"))
        _poli(ctx, [(-46, 0), (-44, -26), (-24, -46), (6, -50), (34, -40), (46, -20), (48, 0)], cor, lw=4)
        _rr(ctx, -50, -16, 100, 18, 8, escurece(cor, 0.2), lw=4)                          # barra dobrada
        for k in range(-3, 4):
            _linha(ctx, [(k * 13, -14), (k * 13 + 2, 0)], lw=2, cor=escurece(cor, 0.4), a=0.7)
        _circ(ctx, 6, -52, 9, hexc("#E8D9A8"), lw=3)                                       # pompom
    return {"corpo": (-52, -56, 52, 4)}


# ------------------------------------------------------------------ lanterna (origem = base)
def desenha_lanterna_chao(ctx, st, t, pal, seed):
    """Lanterna acesa de vidro e ferro, 54 x 100, com halo âmbar que respira (`halo` 0..1)."""
    a = clamp(st.get("halo", 1.0)) * (0.8 + 0.2 * math.sin(t * 5 + seed))
    _brilho(ctx, 0, -50, 120, 0.55 * a)
    _rr(ctx, -22, -10, 44, 10, 3, MARINHO2, lw=3)
    _rr(ctx, -18, -78, 36, 68, 8, hexc("#FFE9A8"), lw=4)
    _circ(ctx, 0, -42, 11 + 1.5 * math.sin(t * 9 + seed), AMBAR, contorno=False)
    _linha(ctx, [(-18, -44), (18, -44)], lw=3, cor=MARINHO2)
    _poli(ctx, [(-24, -78), (24, -78), (14, -92), (-14, -92)], MARINHO2, lw=3)
    ctx.new_path(); ctx.arc(0, -96, 12, math.pi, 2 * math.pi); ctx.set_line_width(4); ctx.set_source_rgb(*INK); ctx.stroke()
    return {"corpo": (-26, -104, 26, 0)}


# ------------------------------------------------------------------ fileira de luzes (origem = base da linha de terra, centro)
def _arvorezinha(ctx, x, y, h, acesa, t, k):
    _rr(ctx, x - 4, y - h * 0.2, 8, h * 0.2, 2, TERRA_D, lw=2)
    for j in range(3):
        w = h * (0.34 - 0.07 * j); yb = y - h * (0.16 + 0.27 * j); yt = yb - h * 0.34
        _poli(ctx, [(x - w, yb), (x + w, yb), (x, yt)], VERDE_ESC if j % 2 == 0 else escurece(VERDE_ESC, 0.1), lw=3)
    if acesa > 0:
        for j, (dx, dy) in enumerate(((-0.14, 0.3), (0.12, 0.52), (-0.06, 0.74), (0.1, 0.18))):
            vx, vy = x + dx * h, y - dy * h
            _brilho(ctx, vx, vy - 6, 38, 0.55 * acesa)
            _elip(ctx, vx, vy - 5 - 1.2 * math.sin(t * 8 + k + j), 3.2, 6, AMBAR_L, contorno=False, a=acesa)


def _lantern_mini(ctx, x, y, h, acesa, t, k):
    _linha(ctx, [(x, y - h), (x, y - h * 1.5)], lw=3, cor=TERRA_D)
    _rr(ctx, x - h * 0.2, y - h, h * 0.4, h * 0.8, 4, hexc("#FFE9A8") if acesa > 0.5 else CREME_D, lw=3)
    if acesa > 0:
        _brilho(ctx, x, y - h * 0.6, 56, 0.6 * acesa)
        _circ(ctx, x, y - h * 0.58, h * 0.1 + 1.2 * math.sin(t * 7 + k), AMBAR, contorno=False, a=acesa)
    _rr(ctx, x - h * 0.25, y - h * 0.22, h * 0.5, 8, 2, MARINHO2, lw=2)


def desenha_fileira_luzes(ctx, st, t, pal, seed):
    """Linha baixa de terra (monte suave, geada em cima, SEM trincheira, sem arame) com arvorezinhas de velas e lanternas.
    `largura` (px, padrão 1500), `n` luzes (padrão 9), `acesas` 0..1 (quantas já acesas, uma a uma), `altura` das luzes (padrão 130)."""
    larg = st.get("largura", 1500); n = int(st.get("n", 9)); ac = clamp(st.get("acesas", 1.0)) * n; h = st.get("altura", 130)
    x0 = -larg / 2
    pts = [(x0, 8)]
    for i in range(0, 21):                                             # topo ondulado e baixo (um morrinho, não uma vala)
        u = i / 20; pts.append((x0 + larg * u, -26 - 14 * math.sin(u * 9.0 + 1.0) - 8 * math.sin(u * 23.0)))
    pts.append((x0 + larg, 8))
    ctx.save()
    _poli(ctx, pts, TERRA, lw=0, contorno=False)
    ctx.restore()
    _poli(ctx, [(x0, 8), (x0 + larg, 8), (x0 + larg, 30), (x0, 30)], TERRA_D, lw=0, contorno=False)
    for i in range(0, 21):                                             # geada na crista
        u = i / 20; ctx.save(); _elip(ctx, x0 + larg * u, -30 - 14 * math.sin(u * 9.0 + 1.0) - 8 * math.sin(u * 23.0), 40, 9, GEADA, contorno=False, a=0.9); ctx.restore()
    for k in range(n):
        u = (k + 0.5) / n; x = x0 + larg * u; y = -26 - 14 * math.sin(u * 9.0 + 1.0) - 8 * math.sin(u * 23.0) + 8
        a = clamp(ac - k)
        if k % 2 == 0:
            _arvorezinha(ctx, x, y, h * (0.9 + 0.2 * ((k * 7) % 3) / 2), a, t, k)
        else:
            _lantern_mini(ctx, x, y, h * 0.55, a, t, k)
    return {"corpo": (x0, -h * 1.6, x0 + larg, 30)}


# ------------------------------------------------------------------ soldados miúdos (silhuetas, sem arma; origem = base, centro)
def _soldado(ctx, x, y, h, cor, quepe, busto, cabeca_alta=0.0, passo=0.0, boca=False):
    corpo_h = h * 0.58
    if not busto:
        for s in (-1, 1):                                              # pernas
            ang = passo * s
            _linha(ctx, [(x + s * h * 0.07, y - h * 0.42), (x + s * h * 0.07 + math.sin(ang) * h * 0.12, y)], lw=max(4, h * 0.09), cor=escurece(cor, 0.25))
    _poli(ctx, [(x - h * 0.2, y - h * 0.42), (x - h * 0.17, y - h * 0.42 - corpo_h * 0.8), (x + h * 0.17, y - h * 0.42 - corpo_h * 0.8), (x + h * 0.2, y - h * 0.42)] if not busto else
          [(x - h * 0.3, y), (x - h * 0.26, y - h * 0.5), (x + h * 0.26, y - h * 0.5), (x + h * 0.3, y)], cor, lw=2.5)
    cy = (y - h * 0.42 - corpo_h * 0.8 - h * 0.1) if not busto else y - h * 0.62
    cy -= cabeca_alta
    _circ(ctx, x, cy, h * 0.12, hexc("#E3B58B"), lw=2.5)
    if boca:
        _elip(ctx, x, cy + h * 0.045, h * 0.04, h * 0.05, hexc("#7A2F2F"), contorno=False)
    _poli(ctx, [(x - h * 0.14, cy - h * 0.02), (x - h * 0.12, cy - h * 0.12), (x + h * 0.12, cy - h * 0.12), (x + h * 0.14, cy - h * 0.02)], quepe, lw=2.5)


def desenha_soldados_miudos(ctx, st, t, pal, seed):
    """Silhuetas pequenas e DESARMADAS de soldados dos dois lados (cáqui e cinza-azulado). `busto`: só cabeças e ombros (cantando, tom marinho);
    `n` (padrão 12), `largura` (padrão 520), `altura` de cada um (padrão 120), `corre` 0..1 (o bolo corre: pernas e saltinhos)."""
    n = int(st.get("n", 12)); larg = st.get("largura", 520); h = st.get("altura", 120); corre = clamp(st.get("corre", 0.0)); busto = bool(st.get("busto", False))
    r = random.Random(11 + seed % 5)
    cores = [(hexc("#8A7A4A"), hexc("#6B5A38")), (hexc("#5A6A7A"), hexc("#4A5560"))]
    itens = []
    for k in range(n):
        u = (k + r.random() * 0.6) / n
        x = (u - 0.5) * larg + r.uniform(-18, 18)
        fila = (k * 5) % 3
        itens.append((fila, x, r.randint(0, 1)))
    for fila, x, lado in sorted(itens, key=lambda q: q[0]):
        y = -fila * 18 + 6 * math.sin(t * 9 * (1 if corre else 0) + x) * corre
        cor, quepe = cores[lado]
        if busto:
            cor = escurece(MARINHO2, 0.1 + 0.06 * fila)
        hh = h * (1.0 - 0.07 * fila)
        _soldado(ctx, x + corre * 10 * math.sin(t * 3 + x), y - abs(math.sin(t * 9 + x * 0.1)) * 8 * corre, hh, cor, quepe, busto,
                 passo=math.sin(t * 10 + x) * 0.9 * corre, boca=busto and math.sin(t * 6 + x) > 0)
    return {"corpo": (-larg / 2 - 60, -h * 1.3, larg / 2 + 60, 12)}


# ------------------------------------------------------------------ foto sépia (origem = centro)
def _cena_foto(ctx, w, h):
    ctx.save(); _rr(ctx, -w / 2, -h / 2, w, h, 4, SEPIA_L, contorno=False)
    ctx.new_path(); ctx.rectangle(-w / 2, -h / 2, w, h); ctx.clip()
    _circ(ctx, w * 0.3, -h * 0.28, h * 0.12, hexc("#F3E7C6"), contorno=False)                       # sol de rachar
    _poli(ctx, [(-w / 2, h * 0.1), (w / 2, h * 0.1), (w / 2, h / 2), (-w / 2, h / 2)], SEPIA, lw=0, contorno=False)   # chão de poeira
    _elip(ctx, -w * 0.3, h * 0.1, w * 0.3, h * 0.07, SEPIA_D, contorno=False, a=0.5)                  # morro ao fundo
    for k, (dx, dy, c) in enumerate(((-0.22, 0.22, SEPIA_D), (-0.04, 0.18, hexc("#5A3E26")), (0.2, 0.24, SEPIA_D), (0.34, 0.16, hexc("#5A3E26")))):
        x, y = w * dx, h * dy
        _poli(ctx, [(x - 9, y + 26), (x - 7, y - 10), (x + 7, y - 10), (x + 9, y + 26)], c, lw=0, contorno=False)
        _circ(ctx, x, y - 18, 8, c, contorno=False)
    _circ(ctx, w * 0.06, -h * 0.02, 6, hexc("#3A2616"), contorno=False)                              # a bola no ar
    ctx.restore()


def desenha_foto_sepia(ctx, st, t, pal, seed):
    """Foto antiga em sépia (300 x 230): soldados cabeceando uma bola num campo de sol e poeira. `moldura` True = porta-retrato de madeira em pé;
    `giro` 0..1 gira a foto (cos) e, depois de 0,5, mostra o VERSO de papel com um carimbo vermelho SEM texto (o texto vai na tela)."""
    giro = clamp(st.get("giro", 0.0)); w, h = 300, 230
    kx = abs(math.cos(giro * math.pi)) if giro > 0 else 1.0
    verso = giro > 0.5
    ctx.save(); ctx.translate(0, 0); ctx.scale(max(0.04, kx), 1)
    if st.get("moldura", False) and not verso:
        _rr(ctx, -w / 2 - 22, -h / 2 - 22, w + 44, h + 44, 10, hexc("#8A5C32"), lw=5)
        _rr(ctx, -w / 2 - 6, -h / 2 - 6, w + 12, h + 12, 4, CREME, lw=3)
        _cena_foto(ctx, w, h)
        _rr(ctx, -w / 2, -h / 2, w, h, 4, SEPIA_L, lw=3, contorno=True, a=0.0)
    elif not verso:
        _rr(ctx, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 4, hexc("#FFF8EC"), lw=4)
        _cena_foto(ctx, w, h)
    else:
        _rr(ctx, -w / 2 - 14, -h / 2 - 14, w + 28, h + 28, 4, hexc("#EAD9B5"), lw=4)
        for k in range(4):
            _linha(ctx, [(-w * 0.4, -h * 0.3 + k * 26), (-w * 0.05 + 20 * (k % 2), -h * 0.3 + k * 26 + 3)], lw=3, cor=SEPIA_D, a=0.55)
        ctx.save(); ctx.translate(w * 0.12, h * 0.12); ctx.rotate(math.radians(-8))
        _rr(ctx, -92, -34, 184, 68, 6, hexc("#C0504D"), lw=0, contorno=False, a=0.25)
        ctx.new_path(); ctx.rectangle(-92, -34, 184, 68); ctx.set_source_rgba(*hexc("#C0504D"), 0.9); ctx.set_line_width(6); ctx.stroke()
        ctx.new_path(); ctx.rectangle(-80, -22, 160, 44); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()
    ctx.restore()
    return {"corpo": (-w / 2 - 24, -h / 2 - 24, w / 2 + 24, h / 2 + 24)}


# ------------------------------------------------------------------ jornal antigo (origem = centro)
def desenha_jornal_antigo(ctx, st, t, pal, seed):
    """Jornal amarelado dobrado ao meio (360 x 270) com título, colunas de linhas ilegíveis e `manchete` ({en,pt} ou texto) em letras grandes."""
    w, h = 360, 270
    m = st.get("manchete") or ""
    m = m if isinstance(m, str) else m.get("en", "")
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", -3)))
    _rr(ctx, -w / 2, -h / 2, w, h, 6, hexc("#E9D9A6"), lw=4)
    _linha(ctx, [(-w / 2 + 14, -h / 2 + 50), (w / 2 - 14, -h / 2 + 50)], lw=3, a=0.8)
    _rr(ctx, -w * 0.3, -h / 2 + 12, w * 0.6, 22, 3, hexc("#3A3A46"), lw=0, contorno=False, a=0.85)
    if m:
        texto(ctx, m, 0, -h / 2 + 90, 34, cor=hexc("#2B2530"), contorno=None, sombra=False, max_w=w - 36)
    for col in range(2):
        for k in range(6):
            x0 = -w / 2 + 18 + col * (w / 2 - 6)
            _linha(ctx, [(x0, -h / 2 + 118 + k * 22), (x0 + w / 2 - 40 - (k % 3) * 14, -h / 2 + 118 + k * 22)], lw=4, cor=hexc("#6B5B3A"), a=0.55)
    _linha(ctx, [(0, -h / 2 + 4), (0, h / 2 - 4)], lw=2, cor=hexc("#B8A06A"), a=0.8)
    ctx.restore()
    return {"corpo": (-w / 2 - 10, -h / 2 - 10, w / 2 + 10, h / 2 + 10)}


# ------------------------------------------------------------------ cartas amarradas (origem = centro)
def desenha_cartas_barbante(ctx, st, t, pal, seed):
    """Maço de cartas antigas amarrado com barbante (260 x 170). `aberta` 0..1: uma carta sobe e abre mostrando linhas de letra à mão (ilegível)."""
    ab = clamp(st.get("aberta", 0.0))
    for k, (dx, dy, rot) in enumerate(((-8, 8, -5), (6, 2, 3), (0, -4, -1))):
        ctx.save(); ctx.translate(dx, dy); ctx.rotate(math.radians(rot)); _rr(ctx, -120, -70, 240, 140, 6, hexc("#EFE2BE") if k % 2 else hexc("#E6D6AB"), lw=4); ctx.restore()
    _rr(ctx, -128, -76, 256, 152, 8, hexc("#EAD9B5"), lw=4, a=0.0)
    for x in (-30, 14):                                                 # barbante cruzando o maço
        _linha(ctx, [(x, -78), (x, 78)], lw=5, cor=hexc("#A07840"))
    _linha(ctx, [(-124, 0), (124, 0)], lw=5, cor=hexc("#A07840"))
    _elip(ctx, -8, 0, 11, 8, hexc("#C0504D"), lw=3)                      # selo
    if ab > 0.01:
        ctx.save(); ctx.translate(30, -70 * ab - 10); ctx.rotate(math.radians(-6 * ab)); ctx.scale(0.95, 0.3 + 0.7 * ab)
        _rr(ctx, -100, -70, 200, 140, 6, hexc("#FFF8EC"), lw=4)
        for k in range(6):
            _linha(ctx, [(-80, -44 + k * 18), (70 - (k % 3) * 18, -44 + k * 18 + 2)], lw=3, cor=hexc("#3A3A66"), a=0.7)
        ctx.restore()
    return {"corpo": (-130, -160, 140, 80)}


# ------------------------------------------------------------------ guardanapo (origem = centro)
def desenha_guardanapo_placar(ctx, st, t, pal, seed):
    """Guardanapo de papel dobrado (150 x 120) com o `placar` à caneta (padrão '3-2'); `interroga` True acrescenta um '?' desenhado ao lado."""
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", -6)))
    _poli(ctx, [(-75, -52), (70, -58), (78, 52), (-70, 58)], hexc("#FFFDF6"), lw=4)
    _linha(ctx, [(-72, 0), (74, -3)], lw=2, cor=hexc("#D9D2C0"))
    if st.get("placar", "3-2"):
        texto(ctx, st.get("placar", "3-2"), -6, 6, 44, cor=hexc("#26357A"), contorno=None, sombra=False)
    if st.get("interroga"):
        texto(ctx, "?", 52, 6, 52, cor=hexc("#C0504D"), contorno=None, sombra=False)
    ctx.restore()
    return {"corpo": (-86, -66, 86, 66)}


def desenha_barra_choco(ctx, st, t, pal, seed):
    """Barra de chocolate em papel de embrulho marrom com tira dourada (96 x 44)."""
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", -10)))
    _rr(ctx, -48, -22, 96, 44, 5, hexc("#6A3E24"), lw=4)
    _rr(ctx, -16, -22, 32, 44, 0, hexc("#E8C34A"), lw=3)
    for k in (-1, 1):
        _linha(ctx, [(k * 34, -14), (k * 34, 14)], lw=2, cor=hexc("#3A2216"), a=0.8)
    ctx.restore()
    return {"corpo": (-52, -30, 52, 30)}


def desenha_lata_cigarros(ctx, st, t, pal, seed):
    """Lata achatada de cigarros (84 x 52), cor de aço com tampa e uma tira vermelha, sem marca nem texto."""
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", 8)))
    _rr(ctx, -42, -26, 84, 52, 6, hexc("#9AA3B8"), lw=4)
    _rr(ctx, -42, -26, 84, 14, 6, hexc("#C9CEDB"), lw=3)
    _rr(ctx, -30, -4, 60, 12, 3, hexc("#C0504D"), lw=2.5)
    ctx.restore()
    return {"corpo": (-48, -34, 48, 34)}


def desenha_toco_geada(ctx, st, t, pal, seed):
    """Toco de árvore com geada em cima (170 x 110; origem = base): lateral marrom, topo com anéis e um tufo de geada."""
    _poli(ctx, [(-70, 0), (-62, -80), (62, -80), (70, 0)], hexc("#8A6A47"), lw=4)
    _elip(ctx, 0, -80, 62, 20, hexc("#C9A878"), lw=4)
    _elip(ctx, 0, -80, 36, 11, hexc("#B08A58"), contorno=False, a=0.8)
    _elip(ctx, -12, -90, 40, 12, GEADA, contorno=False, a=0.95)
    for k in (-40, -10, 22, 46):
        _linha(ctx, [(k, -70), (k + 3, -8)], lw=3, cor=hexc("#5A3E26"), a=0.55)
    return {"corpo": (-72, -104, 72, 2)}


DESENHOS_TREGUA = {"toco_geada": desenha_toco_geada, "bola_couro": desenha_bola_couro, "bone_chao": desenha_bone_chao, "lanterna_chao": desenha_lanterna_chao, "fileira_luzes": desenha_fileira_luzes,
                   "soldados_miudos": desenha_soldados_miudos, "foto_sepia": desenha_foto_sepia, "jornal_antigo": desenha_jornal_antigo,
                   "cartas_barbante": desenha_cartas_barbante, "guardanapo_placar": desenha_guardanapo_placar, "barra_choco": desenha_barra_choco,
                   "lata_cigarros": desenha_lata_cigarros}
# apoio (y local da base, meia-largura da sombra de contato)
BASE_SOMBRA = {"toco_geada": (0, 70), "bola_couro": (0, 40), "bone_chao": (0, 52), "lanterna_chao": (0, 30), "fileira_luzes": (30, 10), "soldados_miudos": (12, 10)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_TREGUA)
    BASE.update(BASE_SOMBRA)
