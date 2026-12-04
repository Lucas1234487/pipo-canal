"""Natal do pilar M (2026-12-04_M, nó do pisca-pisca): árvore pelada, caixa de enfeites, bolo de pisca-pisca, fio de luz em caminho livre,
folha de mês e as COISAS NA MÃO da Pipo (humano usa mao_d/mao_e). Pipo: `maos` = [[x,y],[x,y]] (esq, dir, coordenadas locais),
`vai_maos` = [dx, dy, hz] (as mãos vão e voltam em oposição) e `na_mao` = fio | barbante | caixa | caixa_no | papelao."""
import math, random
import cairo
from estilo import INK, BRANCO, hexc, mix, escurece, forma, traco, texto, pts_elipse, pts_ret, clamp

VERDE_FIO, VERDE_L = hexc("#1F7A3A"), hexc("#5FBF6A")
CORES = [hexc(c) for c in ("#FF4D5E", "#FFD23F", "#4FB8FF", "#4FE08A", "#FF7AD9")]
PAPELAO, PAPELAO_D, BARB = hexc("#C9955A"), hexc("#9C6D39"), hexc("#F3E3B8")


def _spline(pts, passo=10.0):
    """Catmull-Rom amostrado a cada ~`passo` px."""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = [pts[0]]
    for i in range(1, len(p) - 2):
        a, b, c, d = p[i - 1], p[i], p[i + 1], p[i + 2]
        n = max(2, int(math.dist(b, c) / passo))
        for k in range(1, n + 1):
            u = k / n
            out.append(tuple(0.5 * (2 * b[j] + (c[j] - a[j]) * u + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * u * u + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * u ** 3) for j in (0, 1)))
    return out


def _linha(c, pts, lw, cor):
    c.new_path(); c.move_to(*pts[0])
    for q in pts[1:]:
        c.line_to(*q)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_line_width(lw); c.set_source_rgb(*cor); c.stroke()


def fio(c, pts, w=9.0):
    """Fio verde com contorno e brilho."""
    _linha(c, pts, w + 5, INK); _linha(c, pts, w, VERDE_FIO)
    _linha(c, [(x - 1, y - w * 0.22) for x, y in pts], max(1.5, w * 0.22), VERDE_L)


def lampada(c, x, y, ang, cor, on, k=1.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(k, k)
    if on:
        g = cairo.RadialGradient(0, 22, 3, 0, 22, 36)
        g.add_color_stop_rgba(0, *cor, 0.75); g.add_color_stop_rgba(1, *cor, 0)
        c.new_path(); c.arc(0, 22, 36, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.rectangle(-6, 2, 12, 11); c.set_source_rgb(*escurece(VERDE_FIO, 0.35)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.new_path(); c.move_to(-8, 13); c.curve_to(-15, 26, -7, 38, 0, 44); c.curve_to(7, 38, 15, 26, 8, 13); c.close_path()
    c.set_source_rgb(*(cor if on else escurece(cor, 0.25))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3.5); c.stroke()
    c.new_path(); c.arc(-4, 22, 3.2, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
    c.restore()


def lampadas_no_fio(c, pts, t, cada=70.0, k=1.0, ini=30.0, seed=0):
    acc, prox, i = 0.0, ini, seed
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b)
        while d > 0 and acc + d >= prox:
            u = (prox - acc) / d
            x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            lado = 1 if i % 2 else -1
            ang = math.atan2(b[1] - a[1], b[0] - a[0]) + (0 if lado > 0 else math.pi) + 0.35 * math.sin(i * 2.3)
            lampada(c, x, y, ang, CORES[i % len(CORES)], (int(t * 3.2) + i) % 3 != 0, k)
            i += 1; prox += cada
        acc += d


def emaranhado(x, y, r, seed, voltas):
    """Laçadas irregulares (tamanho, centro, giro e amassado sorteados), que se cruzam como fio embolado."""
    rnd = random.Random(seed)
    laços = []
    for v in range(voltas):
        cx, cy = x + rnd.uniform(-0.38, 0.38) * r, y + rnd.uniform(-0.30, 0.30) * r
        rx, ry = r * rnd.uniform(0.38, 0.72), r * rnd.uniform(0.20, 0.50)
        g = rnd.uniform(0, math.pi)
        pts = []
        for j in range(8):
            a = j / 7 * 2 * math.pi * 1.04 + v
            q = rnd.uniform(0.7, 1.25)
            px, py = math.cos(a) * rx * q, math.sin(a) * ry * q
            pts.append((cx + px * math.cos(g) - py * math.sin(g), cy + px * math.sin(g) + py * math.cos(g)))
        laços.append(_spline(pts, 7))
    return laços


def bolo(c, x, y, r, t, seed=3, lamp=11, k=1.0):
    """Bolo de pisca-pisca de verdade: laços irregulares do fio verde, lâmpadas presas neles e pontas penduradas."""
    g = cairo.RadialGradient(x, y, r * 0.2, x, y, r * 1.15)
    g.add_color_stop_rgba(0, 1.0, 0.95, 0.75, 0.55); g.add_color_stop_rgba(1, 1.0, 0.95, 0.75, 0)
    c.new_path(); c.arc(x, y, r * 1.15, 0, 2 * math.pi); c.set_source(g); c.fill()
    w = max(4.5, r * 0.065)
    laços = emaranhado(x, y, r, seed, 9)
    rnd = random.Random(seed + 77)
    for i, pts in enumerate(laços):
        fio(c, pts, w)
        if i in (3, 6, 8):          # lâmpadas entre as laçadas: umas ficam presas por baixo das de cima
            for _ in range(lamp // 3):
                j = rnd.randrange(2, len(pts) - 2)
                (ax, ay), (bx, by) = pts[j - 1], pts[j + 1]
                lampada(c, pts[j][0], pts[j][1], math.atan2(by - ay, bx - ax) + rnd.choice((0, math.pi)), CORES[rnd.randrange(5)], (int(t * 3.2) + j) % 3 != 0, k)
    for sx in (-1, 1):             # pontas soltas penduradas
        pts = _spline([(x + sx * r * 0.3, y + r * 0.1), (x + sx * r * 0.85, y + r * 0.35), (x + sx * r * 0.72, y + r * 0.8), (x + sx * r * 0.95, y + r * 1.0)], 7)
        fio(c, pts, w)
        lampada(c, pts[-1][0], pts[-1][1], -0.3 * sx, CORES[1 + sx], True, k)


def desenha_fio_luz(ctx, st, t, pal, seed):
    """Fio em caminho livre: `pts` em px relativos ao elemento. `cada` (lâmpadas), `nos` = [[i_ponto, raio]], `bolos` = [[x, y, r]]."""
    pts = _spline([tuple(p) for p in st["pts"]], 9)
    fio(ctx, pts, st.get("grossura", 9))
    lampadas_no_fio(ctx, pts, t, st.get("cada", 80), st.get("k", 0.9))
    for x, y, r in st.get("bolos", []):
        bolo(ctx, x, y, r, t, seed=int(abs(x)) + 5, lamp=8, k=0.85)
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return {"corpo": (min(xs), min(ys), max(xs), max(ys) + 30)}


def desenha_bolo_luz(ctx, st, t, pal, seed):
    """Bolo de pisca-pisca embolado (centro). `raio`."""
    r = st.get("raio", 120)
    bolo(ctx, 0, 0, r, t)
    return {"corpo": (-r, -r, r, r)}


def desenha_arvore_pelada(ctx, st, t, pal, seed):
    """Árvore de Natal ainda sem enfeite, no vaso. Base em y 0, ~720 px."""
    v, vd = hexc("#2F8A4A"), hexc("#1E6334")
    forma(ctx, [(-70, -110), (70, -110), (52, 0), (-52, 0)], hexc("#C8452E"), sombra=False, lw=6, seed=seed, sombreado=0.14)
    forma(ctx, pts_ret(-26, -190, 52, 90, 8), hexc("#7A4A25"), sombra=False, lw=5, seed=seed + 1)
    for j, (y0, larg, alt) in enumerate(((-170, 190, 250), (-320, 155, 230), (-460, 118, 210), (-580, 80, 160))):
        pts = [(0, y0 - alt)]
        pts += [(larg * 0.42, y0 - alt * 0.55), (larg * 0.3, y0 - alt * 0.52), (larg * 0.75, y0 - alt * 0.22), (larg * 0.58, y0 - alt * 0.18), (larg, y0)]
        pts += [(larg * 0.5, y0 - 18), (0, y0 + 6), (-larg * 0.5, y0 - 18), (-larg, y0)]
        pts += [(-larg * 0.58, y0 - alt * 0.18), (-larg * 0.75, y0 - alt * 0.22), (-larg * 0.3, y0 - alt * 0.52), (-larg * 0.42, y0 - alt * 0.55)]
        forma(ctx, pts, v, sombra=False, lw=6, seed=seed + 3 + j, amp=1.0, sombreado=0.16, cor_sombreado=vd)
        for k in range(5):
            x, y = (k - 2) * larg * 0.3, y0 - 34 - (k % 2) * 26
            traco(ctx, [(x - 14, y - 14), (x, y), (x + 14, y - 14)], lw=4, cor=vd, seed=seed + k)
    return {"corpo": (-190, -740, 190, 0)}


def _bola_enfeite(c, x, y, r, cor, seed):
    forma(c, pts_elipse(x, y, r, r, 16), cor, sombra=False, lw=4, seed=seed, amp=0.3, sombreado=0.16)
    c.rectangle(x - 7, y - r - 10, 14, 11); c.set_source_rgb(*hexc("#E8C34A")); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(3); c.stroke()
    c.new_path(); c.arc(x - r * 0.35, y - r * 0.35, r * 0.2, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.85); c.fill()


def desenha_caixa_enfeites(ctx, st, t, pal, seed):
    """Caixa de papelão aberta (abas), bolas de Natal, estrela e uma ponta de fio saindo. Base em y 0."""
    forma(ctx, [(-150, -150), (150, -150), (130, -196), (-130, -196)], PAPELAO_D, sombra=False, lw=6, seed=seed)
    for k, (x, y, r) in enumerate(((-85, -168, 36), (-20, -182, 32), (92, -164, 34))):
        _bola_enfeite(ctx, x, y, r, CORES[(k * 2) % 5], seed + 10 + k)
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        q = 40 if k % 2 == 0 else 18
        pts.append((40 + math.cos(a) * q, -192 + math.sin(a) * q))
    ctx.new_path(); ctx.move_to(*pts[0])
    for q_ in pts[1:]:
        ctx.line_to(*q_)
    ctx.close_path(); ctx.set_source_rgb(*hexc("#FFD23F")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    forma(ctx, [(-150, -150), (150, -150), (140, 0), (-140, 0)], PAPELAO, sombra=False, lw=6, seed=seed + 1, sombreado=0.12)
    for sx in (-1, 1):
        forma(ctx, [(sx * 150, -150), (sx * 216, -112), (sx * 196, -78), (sx * 138, -118)], PAPELAO, sombra=False, lw=5, seed=seed + 2 + sx)
    forma(ctx, pts_ret(-26, -148, 52, 62, 6), hexc("#E9D3A5"), sombra=False, lw=4, seed=seed + 5)
    arv = [(0, -138), (18, -108), (8, -108), (22, -94), (-22, -94), (-8, -108), (-18, -108)]
    forma(ctx, arv, hexc("#2F8A4A"), sombra=False, lw=3, seed=seed + 6, amp=0.2)
    return {"corpo": (-216, -230, 216, 0)}


def desenha_folha_mes(ctx, st, t, pal, seed):
    """Folha de calendário pendurada: `mes` e árvore/guardado (centro)."""
    forma(ctx, pts_ret(-120, -130, 240, 260, 18), BRANCO, sombra=False, lw=6, seed=seed)
    forma(ctx, pts_ret(-120, -130, 240, 80, 18), hexc("#E8452C"), sombra=False, lw=6, seed=seed + 1)
    texto(ctx, st.get("mes", "JANEIRO"), 0, -88, 46, cor=BRANCO, max_w=220)
    for j in range(3):
        for i in range(5):
            ctx.rectangle(-95 + i * 40, -20 + j * 40, 24, 22)
    ctx.set_source_rgb(*hexc("#C9CFE0")); ctx.fill()
    traco(ctx, [(-20, 62), (-4, 78), (34, 30)], lw=10, cor=hexc("#2FA84F"), seed=seed + 2)
    for x in (-60, 60):
        ctx.new_path(); ctx.arc(x, -130, 11, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    return {"corpo": (-120, -140, 120, 130)}


def desenha_mesinha(ctx, st, t, pal, seed):
    """Mesa lateral dos closes: y 0 = onde a Pipo pisa; os pés descem até o chão (y `alt`)."""
    alt = st.get("alt", 285)
    y, yd = hexc("#E9B233"), hexc("#B9841C")
    g = cairo.RadialGradient(0, 0, 10, 0, 0, 200)
    g.add_color_stop_rgba(0, 0.1, 0.05, 0.1, 0.4); g.add_color_stop_rgba(1, 0.1, 0.05, 0.1, 0)
    ctx.save(); ctx.translate(0, alt); ctx.scale(1.1, 0.14); ctx.new_path(); ctx.arc(0, 0, 200, 0, 2 * math.pi); ctx.set_source(g); ctx.fill(); ctx.restore()
    for x in (-150, 150):
        forma(ctx, pts_ret(x - 16, 40, 32, alt - 40, 8), yd, sombra=False, lw=5, seed=seed + 3)
    forma(ctx, [(-165, -34), (165, -34), (195, 30), (-195, 30)], y, sombra=False, lw=6, seed=seed)
    forma(ctx, pts_ret(-195, 30, 390, 36, 8), yd, sombra=False, lw=6, seed=seed + 1)
    return {"corpo": (-195, -34, 195, alt)}


# ============================================================ coisas na mão da Pipo
def _barbante(c, pts, w=6.0):
    _linha(c, pts, w + 4, INK); _linha(c, pts, w, BARB)


def _tampa(c, st, t, aberta):
    """Caixa de sapato (centro 0,0; 230 x 150)."""
    cor, cd = hexc("#E8693A"), hexc("#B4461F")
    if aberta:
        forma(c, [(-118, -40), (118, -40), (96, -78), (-96, -78)], hexc("#5A3418"), sombra=False, lw=5, seed=21)
        forma(c, [(-112, -76), (112, -76), (128, -150), (-100, -160)], cor, sombra=False, lw=5, seed=22, sombreado=0.12)
        forma(c, pts_ret(-115, -40, 230, 112, 12), cor, sombra=False, lw=6, seed=23, sombreado=0.12, cor_sombreado=cd)
    else:
        forma(c, pts_ret(-115, -62, 230, 138, 12), cor, sombra=False, lw=6, seed=23, sombreado=0.12, cor_sombreado=cd)
        forma(c, pts_ret(-124, -78, 248, 40, 10), mix(cor, BRANCO, 0.18), sombra=False, lw=6, seed=24)


def _relogio10(c, x, y, seg):
    forma(c, pts_elipse(x, y, 46, 46, 22), BRANCO, sombra=False, lw=6, seed=31, amp=0.3)
    c.new_path(); c.move_to(x, y); c.arc(x, y, 38, -math.pi / 2, -math.pi / 2 + 2 * math.pi * clamp(seg / 10.0, 0.001, 1)); c.close_path()
    c.set_source_rgb(*hexc("#FFB52E")); c.fill()
    texto(c, "%ds" % int(seg + 0.02), x, y + 15, 40, cor=BRANCO)


def pipo_segura(c, st, cor, ombro, mao_r, dy, tubo, luva):
    t = st.get("_t", 0.0)
    ox, oy = ombro
    vx, vy, hz = st.get("vai_maos") or [0, 0, 0]
    osc = math.sin(t * hz * 2 * math.pi)
    L, R = st["maos"]
    L = (L[0] + vx * osc, L[1] + vy * osc); R = (R[0] - vx * osc, R[1] - vy * osc)
    obj = st.get("na_mao")
    cy = (st["maos"][0][1] + st["maos"][1][1]) / 2
    if obj == "caixa":              # caixa de sapato girando: as mãos seguram as laterais e acompanham o giro
        ang = st.get("giro", 0.0) * 2 * math.pi
        bal = math.sin(ang) * 0.45
        L = (-128 * math.cos(bal), cy - 128 * math.sin(bal)); R = (128 * math.cos(bal), cy + 128 * math.sin(bal))
        c.save(); c.translate(0, cy); c.rotate(ang); _tampa(c, st, t, False); c.restore()
        if "seg" in st:
            _relogio10(c, 0, cy, st["seg"])
        for k in range(3):          # riscos de giro
            a0 = ang * 1.3 + k * 2.1
            c.new_path(); c.arc(0, cy, 168, a0, a0 + 0.7); c.set_line_width(8); c.set_source_rgba(1, 1, 1, 0.8); c.stroke()
        if "seg" in st:
            forma(c, pts_ret(-92, cy + 92, 184, 52, 16), hexc("#16122B"), sombra=False, lw=5, seed=41)
            texto(c, "VOLTAS %d" % int(st.get("giro", 0.0) + 0.02), 0, cy + 131, 36, cor=hexc("#FFD23F"), max_w=170)
    elif obj == "barbante":         # caixa aberta embaixo, o barbante comprido descendo das mãos para dentro
        c.save(); c.translate(0, cy + 100); _tampa(c, st, t, True); c.restore()
        cai = st.get("cai", 0.0)
        a = (L[0], L[1] + cai * 90); b = (R[0], R[1] + cai * 90)
        _barbante(c, _spline([(-50, cy + 62), a, (-22, a[1] + 24), (24, b[1] + 6), b, (50, cy + 62)], 8))
        c.save(); c.translate(0, cy + 100); forma(c, pts_ret(-115, -34, 230, 106, 12), hexc("#E8693A"), sombra=False, lw=6, seed=23, sombreado=0.12); c.restore()
    elif obj == "caixa_no":         # caixa aberta e o barbante saindo com NÓ, mostrado entre as duas mãos
        c.save(); c.translate(0, cy + 108); _tampa(c, st, t, True); c.restore()
        c.save(); c.translate(0, cy + 108); forma(c, pts_ret(-115, -34, 230, 106, 12), hexc("#E8693A"), sombra=False, lw=6, seed=23, sombreado=0.12)
        _relogio10(c, 0, 20, st.get("seg", 10)); c.restore()
        laços = emaranhado(0, cy - 2, 78, 12, 7)
        _barbante(c, _spline([(-60, cy + 76), L, (-70, cy + 26), laços[0][0]], 8), 7)
        _barbante(c, _spline([laços[-1][-1], (72, cy - 14), R, (66, cy + 76)], 8), 7)
        for pts in laços:
            _barbante(c, pts, 6)
    elif obj == "fio":              # puxando o pisca-pisca: trecho esticado entre as mãos, nó no meio, ponta saindo para `rabo`
        meio = ((L[0] + R[0]) / 2, (L[1] + R[1]) / 2 + 34)
        rabo = st.get("rabo", [-230, 190])
        pts = _spline([tuple(rabo), ((rabo[0] + L[0]) / 2, max(rabo[1], L[1]) - 10), L, meio, R, (R[0] + 30, R[1] + 70)], 8)
        fio(c, pts, 9); lampadas_no_fio(c, pts, t, 62, 0.85, 20)
        n = st.get("nos", 1.0)
        if n > 0.05:
            bolo(c, meio[0], meio[1] + 8, 30 + 38 * min(n, 1.6), t, seed=9, lamp=6, k=0.75)
    elif obj == "papelao":          # enrolando no papelão: retângulo com dois cortes; as voltas aparecem; a mão direita dá a volta
        v = st.get("enrolado", 0.0)
        a = v * 2 * math.pi * 9
        R = (R[0] + math.cos(a) * 14, cy + math.sin(a) * 52)
        card = [(-120, cy - 62), (-18, cy - 62), (0, cy - 38), (18, cy - 62), (120, cy - 62), (120, cy + 62), (18, cy + 62), (0, cy + 38), (-18, cy + 62), (-120, cy + 62)]
        c.new_path(); c.move_to(*card[0])
        for q in card[1:]:
            c.line_to(*q)
        c.close_path(); c.set_source_rgb(*PAPELAO); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
        for k in range(9):
            _linha(c, [(-108 + k * 24, cy - 50), (-108 + k * 24, cy + 50)], 2, PAPELAO_D)
        n = int(v * 9)
        for k in range(n):
            x = -86 + k * 21
            pts = [(x, cy - 66), (x + 8, cy), (x + 16, cy + 66)]
            fio(c, pts, 8)
            if k % 2 == 0:
                lampada(c, x + 8, cy + (-26 if k % 4 == 0 else 20), -0.5, CORES[k % 5], (int(t * 3.2) + k) % 3 != 0, 0.8)
        solto = _spline([(-86 + max(0, n - 1) * 21, cy + 40), (R[0], R[1]), (R[0] + 46, R[1] + 70), (R[0] + 10, cy + 190)], 8)
        fio(c, solto, 8); lampadas_no_fio(c, solto, t, 58, 0.75, 30)
    elbow = lambda s, h: ((s * ox + h[0]) / 2 + s * 34, (oy + h[1]) / 2 + 40)
    for s, h in ((-1, L), (1, R)):
        tubo(c, [(s * ox, oy), elbow(s, h), h], 28, cor)
        luva(c, h[0], h[1], mao_r * 0.95, -s * 1.4)


def registra(B, BASE):
    B.DESENHOS.update({"fio_luz": desenha_fio_luz, "bolo_luz": desenha_bolo_luz, "arvore_pelada": desenha_arvore_pelada,
                       "caixa_enfeites": desenha_caixa_enfeites, "folha_mes": desenha_folha_mes,
                       "mesinha": desenha_mesinha})
    BASE.update({"arvore_pelada": (0, 130), "caixa_enfeites": (0, 200)})
