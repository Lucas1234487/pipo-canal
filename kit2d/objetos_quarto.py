"""Objetos desenhados do quarto à noite (ep020): ventilador de chão, mão com chinelo, vaso com flor, ovinhos, nuvem de respiração (CO2),
despertador digital, notas musicais que se encontram, coração e lençol que sobe. Tudo em forma + 2 tons + brilho (regra visual 4).
Cada desenho recebe (ctx, st, t, pal, seed) já no centro do elemento e devolve {"corpo": caixa local}. Propriedades em kit2d/CENAS.md."""
import math
import cairo
from estilo import (INK, BRANCO, AMARELO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, path_suave, jitter, clamp,
                    ease_out_back)


def _brilho_elipse(ctx, cx, cy, rx, ry, a=0.5):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.5); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, a); ctx.fill()


# ============================================================ ventilador de chão
# origem no centro da grade; pés (base) em y = +BASE_VENT
BASE_VENT = 372


def desenha_ventilador_chao(ctx, st, t, pal, seed):
    cor = hexc(st.get("cor", "#4A86E8"))
    lig = st.get("ligado", True)
    R = 150
    so_grade = st.get("so_grade")
    # base e haste
    if not so_grade: forma(ctx, pts_elipse(0, BASE_VENT - 18, 128, 30, 22), escurece(cor, 0.18), sombra=False, lw=6, seed=seed + 1, amp=0.8)
    if not so_grade: forma(ctx, pts_elipse(0, BASE_VENT - 30, 96, 20, 22), cor, sombra=False, lw=0, seed=seed + 2, amp=0.2)
    if not so_grade: forma(ctx, pts_ret(-17, R + 40, 34, BASE_VENT - R - 62, 10), mix(cor, (0.7, 0.7, 0.78), 0.55), sombra=False, lw=6, seed=seed + 3, amp=0.6)
    if not so_grade: forma(ctx, pts_ret(-14, R + 90, 28, 32, 8), escurece(cor, 0.1), sombra=False, lw=5, seed=seed + 4, amp=0.4)
    # cesto de trás (aro)
    ctx.arc(0, 0, R + 6, 0, 2 * math.pi); ctx.set_source_rgb(*mix(cor, (1, 1, 1), 0.12)); ctx.fill_preserve()
    ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.arc(0, 0, R - 8, 0, 2 * math.pi); ctx.set_source_rgba(0.85, 0.93, 1.0, 0.35); ctx.fill()
    # pás
    vel = 22.0 if lig else 0.0
    ang = t * vel + seed
    for k in range(3):
        a = ang + k * 2 * math.pi / 3
        pts = [(0, 0), (math.cos(a - 0.25) * R * 0.78, math.sin(a - 0.25) * R * 0.78), (math.cos(a + 0.02) * R * 0.86, math.sin(a + 0.02) * R * 0.86),
               (math.cos(a + 0.38) * R * 0.5, math.sin(a + 0.38) * R * 0.5)]
        forma(ctx, pts, hexc("#DDEBFF"), sombra=False, lw=5, seed=seed + 10 + k, amp=0.3, sombreado=0.0)
    if lig:   # borrão de rotação
        ctx.arc(0, 0, R * 0.84, 0, 2 * math.pi); ctx.set_source_rgba(0.9, 0.96, 1.0, 0.42); ctx.fill()
        for j in range(3):
            ctx.arc(0, 0, R * (0.35 + 0.18 * j), ang * 2 + j, ang * 2 + j + 1.4); ctx.set_line_width(5); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.stroke()
    forma(ctx, pts_elipse(0, 0, 32, 32, 16), escurece(cor, 0.1), sombra=False, lw=6, seed=seed + 20, amp=0.3)
    _brilho_elipse(ctx, -9, -10, 10, 5, 0.6)
    # grade da frente: raios e anéis
    ctx.set_source_rgba(*INK, 0.85); ctx.set_line_width(3.5)
    for k in range(10):
        a = k * math.pi / 5
        ctx.move_to(math.cos(a) * 34, math.sin(a) * 34); ctx.line_to(math.cos(a) * (R - 4), math.sin(a) * (R - 4))
    ctx.stroke()
    for rr in (R * 0.42, R * 0.72):
        ctx.arc(0, 0, rr, 0, 2 * math.pi); ctx.stroke()
    ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_line_width(9); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.arc(0, 0, R, math.pi * 1.1, math.pi * 1.5); ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.stroke()
    # ventinho (linhas de ar) saindo para o lado da frente (direita da tela; `espelha` vira)
    if lig and st.get("vento", True) and not so_grade:
        for k in range(4):
            u = (t * 1.1 + k * 0.27) % 1.0
            yy = -R * 0.65 + k * R * 0.43
            x0 = R + 20 + u * 150
            ctx.move_to(x0, yy); ctx.curve_to(x0 + 28, yy - 12, x0 + 54, yy + 12, x0 + 86, yy)
            ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(0.9, 0.97, 1.0, 0.85 * (1 - u)); ctx.stroke()
    return {"corpo": (-R - 10, -R - 10, R + 260 if lig else R + 10, BASE_VENT + 6)}


# ============================================================ mão com chinelo
# origem no meio do chinelo; o antebraço vem de baixo à direita
def _chinelo(ctx, cor_sola, cor_tira, seed):
    sola = [(0, -150), (46, -128), (66, -70), (58, 10), (44, 78), (10, 118), (-30, 112), (-56, 58), (-58, -20), (-52, -96), (-28, -140)]
    forma(ctx, [(x + 8, y + 10) for x, y in sola], escurece(cor_sola, 0.45), sombra=False, lw=0, seed=seed + 1, amp=0.4)   # espessura da sola
    forma(ctx, sola, cor_sola, sombra=False, lw=6.5, seed=seed + 2, amp=0.7, sombreado=0.10)
    ctx.save(); path_suave(ctx, jitter(sola, 0.7, seed + 2)); ctx.clip()
    g = cairo.LinearGradient(-60, -150, 60, 118)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.38); g.add_color_stop_rgba(0.45, 1, 1, 1, 0.0); g.add_color_stop_rgba(1, 0, 0, 0.1, 0.28)
    ctx.set_source(g); ctx.paint()
    for k in range(5):   # textura da palmilha
        ctx.arc(-18 + (k % 2) * 30, -60 + k * 34, 4, 0, 2 * math.pi)
    ctx.set_source_rgba(*INK, 0.18); ctx.fill()
    ctx.restore()
    # tiras em Y: pino entre o dedão e os outros e duas tiras para as laterais
    pino = (2, -66)
    for (x1, y1) in ((-50, -2), (52, -4)):
        ctx.move_to(*pino); ctx.curve_to(pino[0] + (x1 - pino[0]) * 0.3, pino[1] + 26, x1 * 0.8, y1 - 24, x1, y1)
        ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*INK); ctx.stroke_preserve()
        ctx.set_line_width(15); ctx.set_source_rgb(*cor_tira); ctx.stroke()
    forma(ctx, pts_elipse(pino[0], pino[1], 15, 15, 12), escurece(cor_tira, 0.15), sombra=False, lw=5, seed=seed + 5, amp=0.3)


def desenha_chinelo_mao(ctx, st, t, pal, seed):
    """Mão segurando um chinelo (de pijama). `alcance` (1) alonga o braço, que vem de baixo à direita; `cor`/`cor_tira`: sola e tiras; `manga`; `pele`."""
    pele = hexc({"clara": "#F6C9A0", "media": "#D9935F", "morena": "#A8683D", "escura": "#6E4227"}.get(st.get("pele", "media"), st.get("pele", "#D9935F")))
    manga = hexc(st.get("manga", "#3C7BE0"))
    cor_sola = hexc(st.get("cor", "#2FB36A"))
    cor_tira = hexc(st.get("cor_tira", "#FFE14D"))
    alc = st.get("alcance", 1.0)
    mao = (28, 158)
    base = (170 * alc, 400 * alc)
    lerp = lambda k: (mao[0] + (base[0] - mao[0]) * k, mao[1] + (base[1] - mao[1]) * k)
    # antebraço
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(*mao); ctx.line_to(*base); ctx.set_line_width(96); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.move_to(*mao); ctx.line_to(*base); ctx.set_line_width(80); ctx.set_source_rgb(*pele); ctx.stroke()
    # manga do pijama (da metade do braço até o fim) com punho mais escuro
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    p0, p1 = lerp(0.5), base
    ctx.move_to(*p0); ctx.line_to(*p1); ctx.set_line_width(110); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.move_to(*p0); ctx.line_to(*p1); ctx.set_line_width(94); ctx.set_source_rgb(*manga); ctx.stroke()
    q0 = lerp(0.5); q1 = lerp(0.58)
    ctx.move_to(*q0); ctx.line_to(*q1); ctx.set_line_width(100); ctx.set_source_rgb(*escurece(manga, 0.3)); ctx.stroke()
    ctx.restore()
    # chinelo e dedos por cima (ampliados em torno da mão para ficarem maiores que ela)
    ctx.save(); ctx.translate(10, 118); ctx.scale(1.3, 1.3); ctx.translate(-10, -118)
    _chinelo(ctx, cor_sola, cor_tira, seed)
    for k in range(4):   # dedos em torno do calcanhar
        forma(ctx, pts_elipse(-34 + k * 22, 126 + (k % 2) * 4, 15, 22, 12), pele, sombra=False, lw=5, seed=seed + 12 + k, amp=0.3)
    forma(ctx, pts_elipse(40, 140, 18, 26, 12), pele, sombra=False, lw=5, seed=seed + 20, amp=0.3)    # polegar
    ctx.restore()
    if st.get("bate"):   # linhas de movimento de "pronto pra bater"
        for k in range(3):
            u = (t * 3 + k * 0.33) % 1.0
            ctx.move_to(-100 - u * 40, -120 + k * 34); ctx.line_to(-150 - u * 40, -120 + k * 34)
            ctx.set_line_width(8); ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - u)); ctx.stroke()
    return {"corpo": (-110, -230, base[0] + 70, base[1] + 60)}


# ============================================================ vaso com flor
BASE_VASO = 86


def desenha_flor_vaso(ctx, st, t, pal, seed):
    terra = hexc(st.get("cor", "#C8663A"))
    petala = hexc(st.get("cor_flor", "#FF7AA8"))
    bal = math.sin(t * 1.6 + seed) * 3
    # caule e folhas
    forma(ctx, [(-8, -8), (8, -8), (10 + bal * 0.4, -150), (-6 + bal * 0.4, -150)], hexc("#3DAA3A"), sombra=False, lw=5, seed=seed + 1, amp=0.4)
    for sx, yy in ((-1, -60), (1, -96)):
        forma(ctx, [(0, yy), (sx * 56, yy - 34), (sx * 92, yy - 10), (sx * 50, yy + 14)], hexc("#46B84A"), sombra=False, lw=5, seed=seed + 4 + sx, amp=0.4)
        traco(ctx, [(0, yy), (sx * 60, yy - 12)], lw=3, cor=escurece(hexc("#46B84A"), 0.3), seed=seed + 6, amp=0.2)
    # flor
    fx, fy = 2 + bal * 0.5, -168
    for k in range(7):
        a = k * 2 * math.pi / 7 + 0.2
        forma(ctx, pts_elipse(fx + math.cos(a) * 36, fy + math.sin(a) * 36, 26, 17, 14), petala, sombra=False, lw=5, seed=seed + 10 + k, amp=0.3)
    forma(ctx, pts_elipse(fx, fy, 24, 24, 14), AMARELO, sombra=False, lw=5, seed=seed + 20, amp=0.3)
    _brilho_elipse(ctx, fx - 7, fy - 8, 8, 4, 0.7)
    if st.get("brilha"):   # néctar: gotinha brilhando
        k = 0.5 + 0.5 * math.sin(t * 6)
        ctx.arc(fx + 4, fy - 4, 6 + 3 * k, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.95, 0.6, 0.6 + 0.3 * k); ctx.fill()
    # vaso (2 tons + brilho)
    vp = [(-58, 0), (58, 0), (46, BASE_VASO), (-46, BASE_VASO)]
    forma(ctx, vp, terra, sombra=False, lw=6, seed=seed + 30, amp=0.5, sombreado=0.12)
    forma(ctx, pts_ret(-66, -16, 132, 30, 10), clareia(terra, 0.12), sombra=False, lw=6, seed=seed + 31, amp=0.4)
    traco(ctx, [(-34, 24), (-26, 70)], lw=7, cor=(1, 1, 1), alpha=0.35, seed=seed + 32, amp=0.2)
    return {"corpo": (-96, -216, 100, BASE_VASO + 4)}


# ============================================================ ovinhos
def desenha_ovos(ctx, st, t, pal, seed):
    n = int(st.get("qtd", 7))
    pos = [(-62, 18), (-20, 26), (22, 22), (62, 14), (-40, -18), (4, -14), (46, -22), (-4, -52)][:n]
    pulso = 1 + 0.04 * math.sin(t * 4)
    # ninho de gotinhas de água embaixo
    forma(ctx, pts_elipse(0, 56, 112, 20, 20), hexc("#3FA9E8"), sombra=False, lw=5, seed=seed + 1, amp=0.8, sombreado=0.1)
    for k, (x, y) in enumerate(pos):
        s = pulso if k % 2 else 2 - pulso
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
        forma(ctx, pts_elipse(0, 0, 21, 28, 16), hexc("#FFF2D2"), sombra=False, lw=5, seed=seed + 10 + k, amp=0.4, sombreado=0.1)
        _brilho_elipse(ctx, -7, -10, 5, 8, 0.8)
        ctx.restore()
    return {"corpo": (-130, -92, 130, 80)}


# ============================================================ nuvem de respiração (CO2)
def desenha_nuvem_ar(ctx, st, t, pal, seed):
    vx, vy = (st.get("vetor") or [200, -80])[:2]
    ritmo = st.get("ritmo", 1.3)
    vida = st.get("vida", 1.9)
    cor = hexc(st.get("cor", "#CFEFFF"))
    n = max(2, int(vida * ritmo) + 1)
    for k in range(n):
        u = ((t / vida) + k / n) % 1.0
        e = u * u * (3 - 2 * u)
        px, py = vx * e + math.sin(u * 6 + k) * 10, vy * e - math.sin(u * math.pi) * 40
        r = 26 + 34 * u
        a = min(1.0, 0.15 + 1.4 * math.sin(min(u, 0.999) * math.pi)) * 0.92
        ctx.save(); ctx.translate(px, py)
        bolas = ((0, 0, r), (-r * 0.8, r * 0.2, r * 0.7), (r * 0.8, r * 0.15, r * 0.75), (-r * 0.1, -r * 0.55, r * 0.7))
        ctx.push_group()
        for lw_, c_ in ((9, INK), (0, cor)):      # contorno unido (1ª passada) e miolo (2ª)
            for dx, dy, rr in bolas:
                ctx.new_sub_path(); ctx.arc(dx, dy, rr + lw_ / 2, 0, 2 * math.pi)
            ctx.set_source_rgb(*c_); ctx.fill()
        ctx.new_sub_path(); ctx.arc(-r * 0.25, -r * 0.2, r * 0.22, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
        if st.get("rotulo") and 0.12 < u < 0.85:
            ctx.new_path(); texto(ctx, st["rotulo"], 0, 0, max(30, r * 0.9), cor=INK, contorno=None, sombra=False)
        ctx.restore()
    xs = (0, vx); ys = (0, vy)
    return {"corpo": (min(xs) - 90, min(ys) - 120, max(xs) + 90, max(ys) + 90)}


# ============================================================ despertador digital
BASE_DESP = 96


def desenha_despertador(ctx, st, t, pal, seed):
    hora = st.get("hora", "3:00")
    cor = hexc(st.get("cor", "#D9453B"))
    # pés e sininhos
    for sx in (-1, 1):
        forma(ctx, pts_elipse(sx * 82, BASE_DESP - 6, 18, 12, 10), INK, sombra=False, lw=0, seed=seed + 1, amp=0.2)
        forma(ctx, pts_elipse(sx * 78, -102, 46, 30, 16), clareia(cor, 0.25), sombra=False, lw=5, seed=seed + 2 + sx, amp=0.4)
    traco(ctx, [(0, -112), (0, -90)], lw=7, seed=seed + 4, amp=0.2)
    forma(ctx, pts_ret(-120, -96, 240, 190, 40), cor, sombra=False, lw=6.5, seed=seed + 5, amp=0.6, sombreado=0.08)
    forma(ctx, pts_ret(-96, -62, 192, 104, 16), hexc("#1A1220"), sombra=False, lw=5, seed=seed + 6, amp=0.4)
    on = int(t * 2) % 2 == 0
    tw = texto(ctx, hora, 0, -10, 84, cor=hexc("#FF5A4A"), contorno=None, sombra=False)
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    g = cairo.RadialGradient(0, -10, 10, 0, -10, 110); g.add_color_stop_rgba(0, 1, 0.3, 0.2, 0.25); g.add_color_stop_rgba(1, 1, 0.3, 0.2, 0)
    ctx.set_source(g); ctx.arc(0, -10, 110, 0, 2 * math.pi); ctx.fill(); ctx.restore()
    _brilho_elipse(ctx, -78, -78, 24, 8, 0.5)
    for sx in (-1, 1):   # botõezinhos
        forma(ctx, pts_elipse(sx * 44, 70, 14, 9, 10), escurece(cor, 0.3), sombra=False, lw=4, seed=seed + 8 + sx, amp=0.2)
    return {"corpo": (-124, -140, 124, BASE_DESP)}


# ============================================================ notas musicais que se encontram
def _nota(ctx, x, y, esc, cor, giro=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(giro); ctx.scale(esc, esc)
    ctx.save(); ctx.rotate(-0.4); ctx.scale(1.25, 0.9); ctx.arc(0, 0, 24, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgb(*cor); ctx.fill_preserve(); ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.move_to(26, -4); ctx.line_to(26, -112); ctx.set_line_width(14); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.move_to(26, -4); ctx.line_to(26, -112); ctx.set_line_width(7); ctx.set_source_rgb(*cor); ctx.stroke()
    ctx.move_to(26, -112); ctx.curve_to(58, -96, 70, -70, 54, -42); ctx.set_line_width(14); ctx.set_source_rgb(*INK); ctx.stroke_preserve()
    ctx.set_line_width(7); ctx.set_source_rgb(*cor); ctx.stroke()
    _brilho_elipse(ctx, -8, -8, 7, 4, 0.6)
    ctx.restore()


def desenha_notas(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 0.0))
    L = st.get("afasta", 170)
    e = u * u * (3 - 2 * u)
    ca, cb = hexc(st.get("cor_a", "#FF5A8A")), hexc(st.get("cor_b", "#38A8FF"))
    if u < 0.97:
        bob = math.sin(t * 5) * 7
        _nota(ctx, -L * (1 - e), bob, 1.0, ca, -0.12)
        _nota(ctx, L * (1 - e), -bob, 1.0, cb, 0.12)
    else:   # uma nota só, dourada, com brilho
        k = 1 + 0.12 * math.sin(t * 9)
        ctx.save(); ctx.scale(k, k)
        for j in range(8):
            a = j * math.pi / 4 + t
            ctx.move_to(math.cos(a) * 80, -50 + math.sin(a) * 80); ctx.line_to(math.cos(a) * 118, -50 + math.sin(a) * 118)
        ctx.set_line_width(8); ctx.set_source_rgba(1, 0.95, 0.5, 0.9); ctx.stroke()
        _nota(ctx, 0, 0, 1.25, hexc("#FFC21A"))
        ctx.restore()
    return {"corpo": (-L - 60, -160, L + 90, 50)}


# ============================================================ coração
def desenha_coracao(ctx, st, t, pal, seed):
    r = 70 * (1 + 0.08 * math.sin(t * 7))
    cor = hexc(st.get("cor", "#FF3D6E"))
    ctx.move_to(0, r * 0.9)
    ctx.curve_to(-r * 1.5, -r * 0.1, -r * 0.8, -r * 1.2, 0, -r * 0.4)
    ctx.curve_to(r * 0.8, -r * 1.2, r * 1.5, -r * 0.1, 0, r * 0.9)
    ctx.close_path(); ctx.set_source_rgb(*cor); ctx.fill_preserve(); ctx.set_line_width(7); ctx.set_source_rgb(*INK); ctx.stroke()
    _brilho_elipse(ctx, -r * 0.5, -r * 0.35, r * 0.2, r * 0.1, 0.75)
    return {"corpo": (-r * 1.6, -r * 1.3, r * 1.6, r)}


# ============================================================ lençol que sobe
def desenha_lencol(ctx, st, t, pal, seed):
    """Origem no centro da BASE. `altura` (px) = quanto o lençol já subiu (anime com `muda`); `largura`; `cor`. Topo reto com dobra (bainha) e dobras no pano."""
    larg = st.get("largura", 760)
    alt = max(8.0, st.get("altura", 160))
    cor = hexc(st.get("cor", "#8FA8F2"))
    ond = math.sin(t * 2.1) * 3
    pts = [(-larg / 2, 0), (larg / 2, 0), (larg / 2 - 4, -alt * 0.6), (larg * 0.34, -alt + ond), (-larg * 0.34, -alt - ond), (-larg / 2 + 4, -alt * 0.6)]
    forma(ctx, pts, cor, sombra=False, lw=6.5, seed=seed + 1, amp=0.8, sombreado=0.08)
    ctx.save(); path_suave(ctx, jitter(pts, 0.8, seed + 1)); ctx.clip()
    for k in range(-3, 4):   # dobras
        x = k * larg * 0.13
        ctx.move_to(x, -alt * 0.1); ctx.curve_to(x - 12, -alt * 0.5, x + 10, -alt * 0.8, x + 4, -alt * 0.9)
    ctx.set_line_width(4); ctx.set_source_rgba(*INK, 0.22); ctx.stroke()
    ctx.rectangle(-larg / 2, -alt - 6, larg, min(alt, 46) + 6); ctx.set_source_rgb(*clareia(cor, 0.35)); ctx.fill()           # bainha clara
    ctx.move_to(-larg / 2, -alt + min(alt, 46)); ctx.line_to(larg / 2, -alt + min(alt, 46)); ctx.set_line_width(4); ctx.set_source_rgba(*INK, 0.35); ctx.stroke()
    g = cairo.LinearGradient(0, -alt, 0, 0)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.3); g.add_color_stop_rgba(0.4, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0.1, 0.22)
    ctx.set_source(g); ctx.paint(); ctx.restore()
    path_suave(ctx, jitter(pts, 0.8, seed + 1)); ctx.set_line_width(6.5); ctx.set_source_rgb(*INK); ctx.stroke()
    return {"corpo": (-larg / 2, -alt - 10, larg / 2, 4)}


def desenha_gota(ctx, st, t, pal, seed):
    """Gotinha vermelha de desenho (o 'sangue' do pernilongo, sem gore): corpo de gota, 2 tons, brilho."""
    r = 40 * (1 + 0.05 * math.sin(t * 6))
    cor = hexc(st.get("cor", "#E0293D"))
    pts = [(0, -r * 1.9), (r * 0.55, -r * 0.7), (r * 1.0, r * 0.25), (r * 0.7, r * 0.9), (0, r * 1.15), (-r * 0.7, r * 0.9), (-r * 1.0, r * 0.25), (-r * 0.55, -r * 0.7)]
    forma(ctx, pts, cor, sombra=False, lw=6, seed=seed + 1, amp=0.4, sombreado=0.12)
    _brilho_elipse(ctx, -r * 0.35, r * 0.1, r * 0.16, r * 0.34, 0.8)
    return {"corpo": (-r * 1.1, -r * 2.0, r * 1.1, r * 1.2)}


def _estrela(ctx, x, y, r, cor, giro):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45
        a = giro + i * math.pi / 5 - math.pi / 2
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path()
    ctx.set_source_rgb(*cor); ctx.fill_preserve(); ctx.set_line_width(5); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgb(*INK); ctx.stroke()


def desenha_estrelas(ctx, st, t, pal, seed):
    """Estrelinhas do tapa: giram e pulsam em volta do centro."""
    n = int(st.get("qtd", 5)); R = st.get("raio", 90)
    for k in range(n):
        a = k * 2 * math.pi / n + t * 2.2
        r = R * (1 + 0.1 * math.sin(t * 9 + k))
        _estrela(ctx, math.cos(a) * r, math.sin(a) * r * 0.8, 20 + 7 * ((k + int(t * 8)) % 3 == 0), AMARELO if k % 2 else hexc("#FFF2A8"), t * 3 + k)
    return {"corpo": (-R - 40, -R - 40, R + 40, R + 40)}


def desenha_botao(ctx, st, t, pal, seed):
    """Botão de escolha desenhado: pílula colorida + ícone desenhado (ventilador ou chinelo) + rótulo pequeno. `icone`, `rotulo`, `cor`, `largura`."""
    L = st.get("largura", 420); Hh = st.get("altura", 150)
    cor = hexc(st.get("cor", "#2B7BE4"))
    forma(ctx, pts_ret(-L / 2, -Hh / 2, L, Hh, Hh / 2), cor, sombra=True, lw=6, seed=seed + 1, amp=0.6, sombreado=0.08, sombra_off=(8, 10))
    ctx.save(); ctx.translate(-L / 2 + 78, 0)
    if st.get("icone") == "chinelo":
        ctx.scale(0.36, 0.36); ctx.rotate(0.5); _chinelo(ctx, hexc("#FFD23F"), hexc("#E5322D"), seed + 3)
    else:
        ctx.scale(0.27, 0.27); desenha_ventilador_chao(ctx, {"so_grade": True, "ligado": True, "cor": "#FFFFFF"}, t, pal, seed + 4)
    ctx.restore()
    b = texto(ctx, st.get("rotulo", ""), 52, 0, st.get("tam", 38), cor=BRANCO, max_w=L - 190)
    return {"corpo": (-L / 2, -Hh / 2, L / 2, Hh / 2)}


DESENHOS_QUARTO = {
    "botao": desenha_botao,
    "estrelas": desenha_estrelas, "gota": desenha_gota,
    "ventilador_chao": desenha_ventilador_chao, "chinelo": desenha_chinelo_mao, "flor_vaso": desenha_flor_vaso, "ovos": desenha_ovos,
    "nuvem_ar": desenha_nuvem_ar, "despertador": desenha_despertador, "notas": desenha_notas, "coracao": desenha_coracao, "lencol": desenha_lencol,
}
