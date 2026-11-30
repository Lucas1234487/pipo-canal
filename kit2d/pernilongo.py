"""Pernilongo desenhado (kit2d, ep020): corpo listrado em 2 tons + brilho, 6 pernas finas, tromba, antenas, asas translúcidas com
borrão de batida e, opcionalmente, lacinho (fêmea), guardanapo e garfo, ondinhas de som.
Visto de perfil olhando para a direita (`espelha: true` vira). Com escala 1 mede ~330 px de comprimento; o chão (pés) fica em y = +CHAO.
Propriedades (todas animáveis com `muda`): pousado (true: pés no chão; false: voa balançando), sexo ("femea" | "macho"), lacinho (true/"#hex"),
batida 0 a 1 (quanto as asas borram; padrão 1 voando, 0,25 pousado), ondas (true: ondinhas de som saindo), tromba (graus, 0 = reta, 28 = para baixo),
bebe (true: tromba pulsando, tomando néctar), expressao (neutro, decidida, feliz, assustado), guardanapo (true), garfo (true), cor/cor2 (listras)."""
import math
import cairo
from estilo import (INK, BRANCO, hexc, mix, escurece, clareia, forma, traco, pts_elipse, jitter, path_suave, clamp)

CHAO = 128.0          # y local dos pés quando pousado
ROSA_LACO = "#FF4F8B"


def _rot(pts, a, ox=0.0, oy=0.0):
    c, s = math.cos(a), math.sin(a)
    return [(ox + x * c - y * s, oy + x * s + y * c) for x, y in pts]


def _asa(ctx, base, ang, comp, larg, alpha, seed, contorno=True):
    """Asa em forma de folha saindo de `base`, apontando para trás (esquerda) e para cima, girada por `ang` (rad)."""
    pts = [(0, 0), (-comp * 0.28, -larg * 0.62), (-comp * 0.72, -larg * 0.5), (-comp, -larg * 0.05), (-comp * 0.7, larg * 0.28), (-comp * 0.25, larg * 0.22)]
    p = _rot(pts, ang, *base)
    path_suave(ctx, p)
    ctx.set_source_rgba(0.86, 0.95, 1.0, alpha); ctx.fill_preserve()
    if contorno:
        ctx.set_line_width(3.5); ctx.set_source_rgba(*INK, 0.75); ctx.stroke()
    else:
        ctx.new_path()
    if contorno:   # nervura
        q = _rot([(0, 0), (-comp * 0.55, -larg * 0.2), (-comp * 0.9, -larg * 0.05)], ang, *base)
        ctx.move_to(*q[0]); ctx.curve_to(*q[1], *q[1], *q[2]); ctx.set_line_width(2.5); ctx.set_source_rgba(*INK, 0.35); ctx.stroke()


def _perna(ctx, raiz, pe, joelho_alt, lado, seed, cor=INK, lw=6.5):
    """Perna fina de 3 segmentos: raiz -> joelho (alto) -> pé."""
    jx = raiz[0] + (pe[0] - raiz[0]) * 0.35 + lado * 30
    jy = min(raiz[1], pe[1]) - joelho_alt
    pts = [raiz, (jx, jy), pe]
    ctx.move_to(*pts[0]); ctx.line_to(*pts[1]); ctx.line_to(*pts[2])
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgb(*cor); ctx.stroke()
    # anelzinho claro na canela (perna listrada)
    mx, my = (jx + pe[0]) / 2, (jy + pe[1]) / 2
    ctx.move_to(jx + (pe[0] - jx) * 0.3, jy + (pe[1] - jy) * 0.3); ctx.line_to(jx + (pe[0] - jx) * 0.5, jy + (pe[1] - jy) * 0.5)
    ctx.set_line_width(lw * 0.55); ctx.set_source_rgb(0.95, 0.9, 0.78); ctx.stroke()
    return pts


def desenha_pernilongo(ctx, st, t, pal, seed):
    pousado = st.get("pousado", False)
    macho = st.get("sexo", "femea") in ("macho", "m")
    cor = hexc(st.get("cor", "#3B2F4A"))
    cor2 = hexc(st.get("cor2", "#EFE3C2"))
    batida = st.get("batida", 0.25 if pousado else 1.0)
    exp = st.get("expressao", "neutro")
    ph = seed * 0.37
    # voo: flutua e inclina um pouco; pousado: respira
    bob = 0.0 if pousado else math.sin(t * 3.4 + ph) * 8 + math.sin(t * 7.1 + ph) * 2
    ctx.save()
    ctx.translate(0, bob)
    if not pousado:
        ctx.rotate(math.radians(math.sin(t * 2.3 + ph) * 3.5))
    else:
        ctx.translate(0, math.sin(t * 2.2 + ph) * 1.2)
    fem = 1.0 if not macho else 0.82
    tx, ty = 30, -14                    # tórax
    # --- asa de trás (mais apagada), antes do corpo
    f = 2 * math.pi * 13.3
    amp = (0.10 + 0.38 * batida) if not pousado else (0.07 + 0.2 * batida)
    ang_base = -0.40
    osc = math.sin(t * f + ph)
    for k, (dx, al, esc) in enumerate(((-14, 0.30, 0.9),)):
        if batida > 0.3:
            for j in (-1, 0, 1):
                _asa(ctx, (tx + dx, ty - 32), ang_base + osc * amp + j * amp * 0.9, 215 * esc, 64 * esc, 0.12, seed, contorno=False)
        _asa(ctx, (tx + dx, ty - 32), ang_base + osc * amp, 215 * esc, 64 * esc, al, seed)
    # --- pernas de trás para a frente (3 pares; as do lado oposto mais escuras)
    pe_y = CHAO - bob if pousado else None
    raizes = [(tx - 22, ty + 28), (tx + 4, ty + 34), (tx + 32, ty + 30)]
    for i, (rx_, ry_) in enumerate(raizes):
        for lado in (-1, 1):
            if pousado:
                pe = (rx_ + lado * 62 + (i - 1) * 40 + (-24 if lado < 0 else 20), CHAO - bob)
                alt = 78 - i * 8
            else:
                bal = math.sin(t * 5 + i * 1.3 + lado) * 10
                pe = (rx_ - 70 + lado * 26 + i * 26, ry_ + 118 + bal + (i * 6))
                alt = -10
            c = cor if lado > 0 else escurece(cor, 0.25)
            if pousado:
                _perna(ctx, (rx_, ry_), pe, alt, lado, seed + i * 3 + lado, c)
            else:
                # voando: pernas penduradas e balançando, joelho para baixo/atrás
                jx, jy = rx_ - 34 + lado * 12 + i * 14, ry_ + 52
                ctx.move_to(rx_, ry_); ctx.line_to(jx, jy); ctx.line_to(*pe)
                ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                ctx.set_source_rgb(*c); ctx.stroke()
    # perna da frente que segura o garfo (se houver)
    # --- abdômen (listrado em 2 tons)
    ab_cx, ab_cy = -88, 12 + (10 if pousado else 0)
    rxa, rya = 98 * fem, 31 * (1.0 if macho else 1.12)
    inc = 0.18 if pousado else 0.10
    ab = _rot(pts_elipse(0, 0, rxa, rya, 28), inc, ab_cx, ab_cy)
    # ponta do abdômen mais fina
    forma(ctx, ab, cor, sombra=False, lw=5.5, seed=seed + 4, amp=0.8)
    ctx.save(); path_suave(ctx, jitter(ab, 0.8, seed + 4)); ctx.clip()
    ctx.save(); ctx.translate(ab_cx, ab_cy); ctx.rotate(inc)
    for k in range(-3, 4):                      # listras claras (cor2)
        x0 = k * 30 - 6
        ctx.rectangle(x0, -rya - 4, 13, 2 * rya + 8)
    ctx.set_source_rgb(*cor2); ctx.fill()
    # brilho (faixa de luz no dorso) e sombra de baixo (2º tom)
    g = cairo.LinearGradient(0, -rya, 0, rya)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.38); g.add_color_stop_rgba(0.35, 1, 1, 1, 0.0); g.add_color_stop_rgba(0.62, 0, 0, 0, 0.0); g.add_color_stop_rgba(1, 0.05, 0, 0.12, 0.38)
    ctx.set_source(g); ctx.rectangle(-rxa - 4, -rya - 4, 2 * rxa + 8, 2 * rya + 8); ctx.fill()
    ctx.restore(); ctx.restore()
    path_suave(ctx, jitter(ab, 0.8, seed + 4)); ctx.set_line_width(5.5); ctx.set_source_rgb(*INK); ctx.stroke()
    # --- tórax (2 tons + brilho)
    forma(ctx, pts_elipse(tx, ty, 52, 46, 24), cor, sombra=False, lw=5.5, seed=seed + 5, amp=0.8)
    ctx.save(); path_suave(ctx, pts_elipse(tx, ty, 52, 46, 24)); ctx.clip()
    ctx.set_source_rgb(*cor2)
    ctx.rectangle(tx - 6, ty - 50, 12, 100); ctx.fill()                     # listra central do tórax (lira)
    g = cairo.RadialGradient(tx - 14, ty - 22, 4, tx - 14, ty - 22, 46)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.55); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(g); ctx.paint()
    ctx.restore()
    path_suave(ctx, pts_elipse(tx, ty, 52, 46, 24)); ctx.set_line_width(5.5); ctx.set_source_rgb(*INK); ctx.stroke()
    # --- asa da frente
    if batida > 0.3:
        for j in (-1, 0, 1):
            _asa(ctx, (tx + 6, ty - 38), ang_base + osc * amp + j * amp * 0.9 + 0.05, 235, 72, 0.14, seed, contorno=False)
    _asa(ctx, (tx + 6, ty - 38), ang_base + osc * amp + 0.05, 235, 72, 0.42, seed + 1)
    # --- cabeça
    hx, hy = 104, -8
    # antenas
    for k, sx in enumerate((0, 1)):
        a0 = (hx + 8, hy - 26)
        a1 = (hx + 40 + sx * 12, hy - 78 - sx * 8 + math.sin(t * 4 + k) * 3)
        a2 = (hx + 78 + sx * 16, hy - 70 - sx * 18 + math.sin(t * 4 + k) * 4)
        if macho:   # antena plumosa (peninha de pelos)
            traco(ctx, [a0, a1, a2], lw=5, seed=seed + 20 + k, amp=0.3)
            for u in range(1, 9):
                px = a0[0] + (a2[0] - a0[0]) * u / 9; py = a0[1] + (a2[1] - a0[1]) * u / 9 - math.sin(u / 9 * math.pi) * 14
                for sgn in (-1, 1):
                    ctx.move_to(px, py); ctx.line_to(px + sgn * 5 - 4, py + sgn * 20 - 8)
            ctx.set_line_width(2.6); ctx.set_source_rgb(*INK); ctx.stroke()
        else:
            traco(ctx, [a0, a1, a2], lw=5, seed=seed + 20 + k, amp=0.3)
    forma(ctx, pts_elipse(hx, hy, 33, 31, 20), escurece(cor, 0.05), sombra=False, lw=5.5, seed=seed + 6, amp=0.7)
    ctx.save(); path_suave(ctx, pts_elipse(hx, hy, 33, 31, 20)); ctx.clip()
    g = cairo.RadialGradient(hx - 10, hy - 14, 2, hx - 10, hy - 14, 34)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.4); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    ctx.set_source(g); ctx.paint(); ctx.restore()
    path_suave(ctx, pts_elipse(hx, hy, 33, 31, 20)); ctx.set_line_width(5.5); ctx.set_source_rgb(*INK); ctx.stroke()
    # olho grande de desenho
    ex, ey = hx + 10, hy - 6
    piscou = 1.0 if (t * 1.0 + ph) % 3.1 < 0.12 else 0.0
    forma(ctx, pts_elipse(ex, ey, 17, 19 * (1 - 0.85 * piscou), 18), (1, 1, 1), sombra=False, lw=4.5, seed=seed + 7, amp=0.4)
    if not piscou:
        pr = 8 if exp != "assustado" else 5
        px = ex + 5 + (3 if exp == "decidida" else 0)
        ctx.arc(px, ey + 1, pr, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(px - 2.5, ey - 2.5, 2.4, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if exp == "decidida":   # sobrancelha baixa para o nariz: "vou picar"
        traco(ctx, [(ex - 18, ey - 24), (ex + 18, ey - 10)], lw=6, seed=seed + 8, amp=0.2)
    elif exp == "feliz":
        traco(ctx, [(ex - 16, ey - 20), (ex, ey - 26), (ex + 16, ey - 20)], lw=5, seed=seed + 8, amp=0.2)
    elif exp == "assustado":
        traco(ctx, [(ex - 16, ey - 28), (ex, ey - 32), (ex + 16, ey - 28)], lw=5, seed=seed + 8, amp=0.2)
    # bochecha-grão e sorrisinho pequeno
    ctx.arc(hx - 4, hy + 14, 6, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.4, 0.5, 0.55); ctx.fill()
    # tromba (probóscide): fina e longa; "bebe" = pulsa para dentro e para fora
    ang_t = math.radians(st.get("tromba", 24 if not pousado else 18))
    ln = 100 + (math.sin(t * 9) * 8 if st.get("bebe") else 0)
    if macho and not st.get("bebe"):
        ln = 80
    bx0, by0 = hx + 28, hy + 6
    bx1, by1 = bx0 + ln * math.cos(ang_t), by0 + ln * math.sin(ang_t)
    tr = [(bx0, by0 - 5), (bx1, by1 - 1.5), (bx1 + 3, by1 + 1.5), (bx0, by0 + 5)]
    ctx.move_to(*tr[0]); [ctx.line_to(*p) for p in tr[1:]]; ctx.close_path()
    ctx.set_source_rgb(*escurece(cor, 0.35)); ctx.fill_preserve(); ctx.set_line_width(3.5); ctx.set_source_rgb(*INK); ctx.stroke()
    # lacinho da fêmea
    if st.get("lacinho"):
        lc = hexc(st["lacinho"]) if isinstance(st["lacinho"], str) else hexc(ROSA_LACO)
        ctx.save(); ctx.translate(hx - 14, hy - 32); ctx.rotate(-0.25)
        for d in (-1, 1):
            forma(ctx, [(0, 0), (d * 30, -20), (d * 34, 18)], lc, sombra=False, lw=4.5, seed=seed + 40 + d, amp=0.5)
        forma(ctx, pts_elipse(0, 0, 8, 8, 10), escurece(lc, 0.2), sombra=False, lw=4.5, seed=seed + 45, amp=0.4)
        ctx.restore()
    # guardanapo no pescoço (fome!)
    if st.get("guardanapo"):
        gp = [(hx - 34, hy + 22), (hx + 26, hy + 24), (hx + 16, hy + 92), (hx - 20, hy + 88)]
        ctx.save(); ctx.translate(0, 0)
        forma(ctx, gp, BRANCO, sombra=False, lw=4.5, seed=seed + 50, amp=0.5)
        traco(ctx, [(hx - 16, hy + 40), (hx + 10, hy + 42)], lw=3, cor=(0.85, 0.2, 0.25), seed=seed + 51, amp=0.2)
        traco(ctx, [(hx - 14, hy + 54), (hx + 8, hy + 56)], lw=3, cor=(0.85, 0.2, 0.25), seed=seed + 52, amp=0.2)
        ctx.restore()
    # garfo na perna da frente
    if st.get("garfo"):
        gx, gy = tx + 120, ty + 104 + math.sin(t * 4) * 3
        traco(ctx, [(tx + 34, ty + 30), (tx + 96, ty + 40), (gx, gy)], lw=6, seed=seed + 60, amp=0.2)
        ctx.save(); ctx.translate(gx, gy); ctx.rotate(-0.25)
        ctx.move_to(0, 0); ctx.line_to(0, -40); ctx.set_line_width(6); ctx.set_source_rgb(*INK); ctx.stroke()
        ctx.move_to(0, 0); ctx.line_to(0, -40); ctx.set_line_width(3); ctx.set_source_rgb(0.86, 0.88, 0.92); ctx.stroke()
        for dx in (-9, 0, 9):
            ctx.move_to(dx, -36); ctx.line_to(dx, -64); ctx.set_line_width(5.5); ctx.set_source_rgb(*INK); ctx.stroke()
            ctx.move_to(dx, -36); ctx.line_to(dx, -64); ctx.set_line_width(2.6); ctx.set_source_rgb(0.86, 0.88, 0.92); ctx.stroke()
        ctx.move_to(-9, -38); ctx.line_to(9, -38); ctx.set_line_width(5.5); ctx.set_source_rgb(*INK); ctx.stroke()
        ctx.restore()
    # ondinhas de som saindo do corpo
    if st.get("ondas"):
        for k in range(3):
            u = ((t * 1.4 + k / 3) % 1.0)
            r = 90 + u * 120
            a = (1 - u) * 0.85
            ctx.save(); ctx.translate(tx - 8, ty)
            ctx.arc(0, 0, r, -0.9, 0.9); ctx.set_line_width(7); ctx.set_source_rgba(1, 0.95, 0.55, a); ctx.stroke()
            ctx.arc(0, 0, r, math.pi - 0.9, math.pi + 0.9); ctx.stroke()
            ctx.restore()
    ctx.restore()
    return {"corpo": (-196, -118 + bob, 200, (CHAO + 8) + (0 if pousado else 40) + bob)}
