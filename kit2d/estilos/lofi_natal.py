"""Lugares e objetos do isometrico_lofi para o M 2026-12-08 ("Natal no calor ou na neve"): quintal (noite), duas_casas (varanda com neve | quintal ao sol),
praca (dia, Natal no verao) e cozinha (meia-noite, forno aceso). Mesmo padrao do lofi_lugares.py (iso 2:1, 3 tons, mesa embaixo do diorama).
Bandeiras no texto de cena["lugar"] (depois dos ":"): "esq_aceso" / "dir_aceso" na duas_casas (o lado apagado fica esmaecido)."""
import math
import cairo
from estilos.comum import W, H, MARG, hexc, escurece, clareia
from estilos import comum as K
from estilos.isometrico_lofi import iso, poli, caixa, sombra_chao, PAREDE, HW, HH
from estilos.lofi_lugares import (_rgb, _el, _ret, _texto, _quad, _halo, _ceu, mesa, _concha, _piso_xadrez, plano, bloco, sombra_obj, _p)

LUGARES_NOVOS = ("quintal", "duas_casas", "praca", "cozinha")


def _flag(cena, nome):
    return nome in ((cena or {}).get("lugar") or "").lower()


def _fios_luz(ctx, t, lado, u0, u1, z, queda=60, acesas=True):
    with plano(ctx, lado, u0, u1, z) as wd:
        ctx.set_source_rgb(*_rgb("#2A2447")); ctx.set_line_width(5)
        ctx.move_to(0, 0); _quad(ctx, wd / 2, queda * 2, wd, 0); ctx.stroke()
        for k in range(1, 14):
            s = k / 14; x = wd * s; y = 2 * s * (1 - s) * queda * 2 * 0.5 * 2 / 2 * 1.0
            on = acesas and (k + int(t * 4)) % 2 == 0
            cor = ("#FF6B5E", "#FFD58A", "#7CE0B8", "#8AB4FF")[k % 4]
            if acesas:
                _halo(ctx, x, y + 8, 22, 0.38 if on else 0.10, _rgb(cor))
            _el(ctx, x, y + 8, 5, 5, cor if acesas else "#6A6A7A", 1.0 if on or not acesas else 0.45)


def _relogio(ctx, cx, cy, r, h, m, digital=True, pt=False):
    _el(ctx, cx, cy, r + 5, r + 5, "#5A3F32"); _el(ctx, cx, cy, r, r, "#FFF4DC")
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to(cx + (r - 6) * math.sin(a), cy - (r - 6) * math.cos(a)); ctx.line_to(cx + (r - 1) * math.sin(a), cy - (r - 1) * math.cos(a))
        ctx.set_source_rgb(*_rgb("#2A2447")); ctx.set_line_width(2); ctx.stroke()
    ah = (h % 12 + m / 60) * math.pi / 6; am = m * math.pi / 30
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(cx, cy); ctx.line_to(cx + r * 0.5 * math.sin(ah), cy - r * 0.5 * math.cos(ah)); ctx.set_source_rgb(*_rgb("#2A2447")); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(cx, cy); ctx.line_to(cx + r * 0.78 * math.sin(am), cy - r * 0.78 * math.cos(am)); ctx.set_line_width(3); ctx.stroke()
    _el(ctx, cx, cy, 4, 4, "#C0362C")
    if digital:
        _ret(ctx, cx - r * 1.05, cy + r + 10, r * 2.1, r * 0.7, "#1A1535", r=4)
        if pt:   # 22/12: relogio em PT (24 h, sem AM/PM): 23:58
            _texto(ctx, f"{h:02d}:{m:02d}", cx, cy + r + 10 + r * 0.52, r * 0.46, "#FFD58A")
        else:
            _texto(ctx, f"{h if h <= 12 else h - 12}:{m:02d} {'AM' if h == 12 and m < 30 and False else 'PM'}", cx, cy + r + 10 + r * 0.52, r * 0.46, "#FFD58A")


def _arvorinha(ctx, cx, base_y, alt, neve=True):
    ctx.set_source_rgb(*_rgb("#6A4A3A")); ctx.rectangle(cx - alt * 0.06, base_y - alt * 0.12, alt * 0.12, alt * 0.12); ctx.fill()
    for k, (hw, y0, y1, cor) in enumerate(((0.34, 0.12, 0.5, "#2F6F5E"), (0.26, 0.40, 0.76, "#3A8A70"), (0.17, 0.68, 1.0, "#46A07F"))):
        poli(ctx, [(cx - hw * alt, base_y - y0 * alt), (cx + hw * alt, base_y - y0 * alt), (cx, base_y - y1 * alt)], cor)
        if neve:
            for j in range(5):
                _el(ctx, cx + (j - 2) * hw * alt * 0.38 * (1 - (y0 + (y1 - y0) * 0.5) * 0.4), base_y - (y0 + (y1 - y0) * (0.18 + 0.15 * (j % 3))) * alt, alt * 0.07, alt * 0.045, "#FFFFFF")
    _el(ctx, cx, base_y - alt, alt * 0.05, alt * 0.05, "#FFD58A")


def _palmeira(ctx, t, x, y, alt=420):
    ctx.set_source_rgb(*_rgb("#8A5A3A")); ctx.set_line_width(20)
    ctx.move_to(x, y); ctx.curve_to(x + 10, y - alt * 0.4, x - 16, y - alt * 0.7, x + 6, y - alt); ctx.stroke()
    for a in range(-3, 4):
        ctx.save(); ctx.translate(x + 6, y - alt); ctx.rotate(math.radians(a * 26 + 3 * math.sin(t * 1.4 + a)))
        ctx.move_to(0, 0); ctx.curve_to(-26, -70, -22, -130, 0, -170); ctx.curve_to(22, -130, 26, -70, 0, 0)
        ctx.set_source_rgb(*_rgb("#3A9A68" if a % 2 else "#4FAF7A")); ctx.fill(); ctx.restore()
    _el(ctx, x + 6, y - alt + 8, 11, 11, "#6A4A2A")


def _neve_caindo(ctx, t, x0, x1, y0, y1, n=46):
    for i in range(n):
        fx = ((i * 0.6180339) % 1.0)
        x = x0 + fx * (x1 - x0) + 14 * math.sin(t * 1.3 + i)
        y = y0 + ((t * (70 + (i % 5) * 18) + i * 53) % (y1 - y0))
        _el(ctx, x, y, 4 + i % 3, 4 + i % 3, "#FFFFFF", 0.85)


def _chao_tri(ctx, tri, cor):
    poli(ctx, tri, cor)


# ---------------------------------------------------------------- QUINTAL (noite)
def fundo_quintal(ctx, t, cena):
    _ceu(ctx, t, "#16143F", "#0E0C28")
    mesa(ctx, t)
    _concha(ctx, "#4A5A7A", "#E9B77A", "#33284F", "#2A2147", "#5A6A8A", "#F0C890")
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 1), iso(0, 1)], "#2F6B4A")
    for k in range(1, 9):                                   # faixas de grama
        ctx.move_to(*iso(0, k / 9)); ctx.line_to(*iso(1, k / 9)); ctx.set_source_rgba(0.05, 0.15, 0.1, 0.35); ctx.set_line_width(3); ctx.stroke()
    poli(ctx, [iso(0.40, 0.0), iso(0.60, 0.0), iso(0.60, 0.52), iso(0.40, 0.52)], "#B9A488", 0.9)    # caminho de pedra ate a porta
    # cerca (parede esquerda)
    with plano(ctx, "e", 0.0, 1.0, 0) as wd:
        _ret(ctx, 0, -PAREDE, wd, PAREDE, "#3A4A68")
        for k in range(24):
            _ret(ctx, k * wd / 24 + 2, -320, wd / 24 - 4, 320, "#8A6A48" if k % 2 else "#7A5A3A")
        _ret(ctx, 0, -250, wd, 14, "#5A3F32"); _ret(ctx, 0, -120, wd, 14, "#5A3F32")
    # parede da casa (direita)
    with plano(ctx, "d", 0.0, 1.0, 0) as wd:
        _ret(ctx, 0, -PAREDE, wd, PAREDE, "#E9B77A")
        for k in range(1, 6):
            _ret(ctx, 0, -PAREDE + k * 120, wd, 4, "#C99A62", 0.55)
        _ret(ctx, 0, -PAREDE, wd, 26, "#B84A3A")                      # beiral / telhado
        _ret(ctx, wd * 0.08, -440, wd * 0.20, 440, "#3E7A8A"); _ret(ctx, wd * 0.08 + 10, -430, wd * 0.20 - 20, 430, "#4E8A9A")
        _el(ctx, wd * 0.08 + wd * 0.16, -210, 6, 6, "#FFD58A")
        # janela da cozinha (o detalhe de rever: relogio 11:58 PM + arvorezinha com neve falsa)
        jx, jw, jy, jh = wd * 0.40, wd * 0.46, -640, 300
        _ret(ctx, jx - 14, jy - 14, jw + 28, jh + 28, "#F6EAD0")
        g = cairo.LinearGradient(0, jy, 0, jy + jh); g.add_color_stop_rgb(0, *_rgb("#FFE9A8")); g.add_color_stop_rgb(1, *_rgb("#FFC66E"))
        ctx.rectangle(jx, jy, jw, jh); ctx.set_source(g); ctx.fill()
        _ret(ctx, jx + jw * 0.34, jy + 120, jw * 0.62, 12, "#C99A62", 0.6)    # prateleira
        _relogio(ctx, jx + jw * 0.20, jy + 92, 44, 23 if _flag(cena, "relogio_24h") else 11, 58, pt=_flag(cena, "relogio_24h"))   # lugar "quintal relogio_24h" = 23:58 (PT, 22/12)
        _arvorinha(ctx, jx + jw * 0.74, jy + jh - 8, 168, True)
        _ret(ctx, jx - 20, jy + jh + 10, jw + 40, 16, "#E2D3B8")             # peitoril
    _halo(ctx, iso(0.66, 0.02, 420)[0], iso(0.66, 0.02, 420)[1], 480, 0.30)
    poli(ctx, [iso(0.56, 0.0), iso(0.96, 0.0), iso(0.99, 0.40), iso(0.52, 0.40)], "#FFD58A", 0.12)
    _fios_luz(ctx, t, "d", 0.0, 1.0, 700, 70)
    _fios_luz(ctx, t, "e", 0.0, 1.0, 700, 70)
    _palmeira(ctx, t, *iso(0.16, 0.30), 430)
    # grilos / vagalumes
    for i in range(10):
        x = (i * 173 + 90) % W; y = 1150 + (i * 91) % 380
        _el(ctx, x, y + 10 * math.sin(t * 1.6 + i), 4, 4, "#E6FF8A", 0.35 + 0.35 * math.sin(t * 3 + i))


# ---------------------------------------------------------------- DUAS CASAS (esquerda: varanda com neve | direita: quintal ao sol)
def fundo_duas_casas(ctx, t, cena):
    e_on, d_on = _flag(cena, "esq_aceso"), _flag(cena, "dir_aceso")
    # ceu em duas metades
    for (x0, x1, on, c_on, c_off) in ((-MARG, W / 2, e_on, ("#3A4A86", "#8AA0D0"), ("#16143F", "#0E0C28")), (W / 2, W + MARG, d_on, ("#5AB8F5", "#CDEBFF"), ("#16143F", "#0E0C28"))):
        ctx.save(); ctx.rectangle(x0, -MARG, x1 - x0, H + 2 * MARG); ctx.clip(); K.gradiente_v(ctx, -MARG, H + MARG, *(c_on if on else c_off)); ctx.restore()
    if d_on:
        sx, sy = 880, 150
        _halo(ctx, sx, sy, 300, 0.45, (1, 0.9, 0.5)); _el(ctx, sx, sy, 62, 62, "#FFE066")
        for k in range(12):
            a = k * math.pi / 6 + t * 0.3
            ctx.move_to(sx + 80 * math.cos(a), sy + 80 * math.sin(a)); ctx.line_to(sx + 108 * math.cos(a), sy + 108 * math.sin(a))
            ctx.set_source_rgb(*_rgb("#FFE066")); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    mesa(ctx, t)
    _concha(ctx, "#C9D6EA", "#F2B35A", "#5A6A8A", "#33284F", "#E8F0FF", "#FFD58A")
    # pisos: esquerdo (neve) e direito (grama), separados pela diagonal gx = gy
    poli(ctx, [iso(0, 0), iso(0, 1), iso(1, 1)], "#E6EEF9")
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 1)], "#4FA36A" if d_on else "#2F6B4A")
    for k in range(1, 9):
        ctx.move_to(*iso(k / 9, k / 9 + 0.0));
    ctx.set_source_rgba(0.3, 0.4, 0.6, 0.18); ctx.set_line_width(3)
    for k in range(1, 8):                                    # sulcos na neve
        ctx.move_to(*iso(0, k / 8)); ctx.line_to(*iso(k / 8, k / 8 + (1 - k / 8) * 0.0)); ctx.stroke()
    ctx.set_source_rgba(0.05, 0.2, 0.1, 0.25)
    for k in range(1, 8):                                    # faixas de grama
        ctx.move_to(*iso(k / 8, k / 8)); ctx.line_to(*iso(k / 8, 0)); ctx.stroke()
    poli(ctx, [iso(0.0, 0.0), iso(0.07, 0.07), iso(0.5, 0.5), iso(0.43, 0.5)], "#FFFFFF", 0.0)
    # casa americana (parede esquerda "e")
    with plano(ctx, "e", 0.04, 0.96, 0) as wd:
        _ret(ctx, 0, -PAREDE, wd, PAREDE, "#C9D6EA")
        for k in range(1, 12):
            _ret(ctx, 0, -PAREDE + k * 62, wd, 3, "#9FB0CC", 0.7)
        _ret(ctx, 0, -PAREDE, wd, 30, "#8A93B0")
        # janela com luz quente
        _ret(ctx, wd * 0.08, -560, 150, 200, "#F6EAD0"); _ret(ctx, wd * 0.08 + 10, -550, 130, 180, "#FFC66E"); _ret(ctx, wd * 0.08 + 70, -550, 6, 180, "#F6EAD0")
        # porta com guirlanda
        _ret(ctx, wd * 0.52, -420, 140, 420, "#A8283A"); _ret(ctx, wd * 0.52 + 12, -400, 116, 160, "#C0485A")
        _el(ctx, wd * 0.52 + 70, -300, 32, 32, "#2F6F5E"); _el(ctx, wd * 0.52 + 70, -300, 17, 17, "#C9D6EA"); _el(ctx, wd * 0.52 + 70, -268, 9, 9, "#E8453C")
        # telhadinho da varanda coberto de neve
        _ret(ctx, wd * 0.46, -470, 260, 34, "#7A5A3A"); _ret(ctx, wd * 0.46 - 8, -498, 276, 34, "#FFFFFF", r=14)
        _ret(ctx, wd * 0.46 + 6, -436, 12, 436, "#7A5A3A"); _ret(ctx, wd * 0.46 + 242, -436, 12, 436, "#7A5A3A")
        _ret(ctx, 0, -PAREDE - 26, wd, 32, "#FFFFFF", r=12)
    # casa brasileira (parede direita "d")
    with plano(ctx, "d", 0.04, 0.96, 0) as wd:
        _ret(ctx, 0, -PAREDE, wd, PAREDE, "#F2B35A"); _ret(ctx, 0, -PAREDE, wd, 28, "#C0562C")
        _ret(ctx, wd * 0.10, -420, 130, 420, "#3E8A7A")
        _ret(ctx, wd * 0.46, -560, 200, 190, "#F6EAD0"); _ret(ctx, wd * 0.46 + 10, -550, 180, 170, "#FFE9A8" if d_on else "#8AA0C0")
        _ret(ctx, wd * 0.46 + 94, -550, 6, 170, "#F6EAD0")
        _ret(ctx, wd * 0.72, -300, 150, 300, "#D9684A") if False else None
    if d_on:
        _palmeira(ctx, t, *iso(0.86, 0.22), 440)
        for k in range(5):                                    # ondas de calor
            x = 560 + k * 100; ph = (t * 1.2 + k * 0.3) % 1
            ctx.move_to(x, 1330 - ph * 40); ctx.curve_to(x + 22, 1300 - ph * 40, x - 22, 1270 - ph * 40, x, 1240 - ph * 40)
            ctx.set_source_rgba(1, 0.95, 0.7, 0.35 * (1 - ph)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    else:
        _palmeira(ctx, t, *iso(0.86, 0.22), 440)
    if e_on:
        _neve_caindo(ctx, t, -20, 560, 230, 1560)
        _halo(ctx, iso(0.0, 0.50, 300)[0], iso(0.0, 0.50, 300)[1], 420, 0.22)
    # esmaece o lado apagado
    ctx.save()
    if e_on and not d_on:
        ctx.rectangle(W / 2, -MARG, W / 2 + MARG, H + 2 * MARG)
    elif d_on and not e_on:
        ctx.rectangle(-MARG, -MARG, W / 2 + MARG, H + 2 * MARG)
    else:
        ctx.rectangle(0, 0, 0, 0)
    ctx.clip(); ctx.set_source_rgba(0.04, 0.03, 0.16, 0.58); ctx.paint(); ctx.restore()


# ---------------------------------------------------------------- PRACA (dia, verao)
def fundo_praca(ctx, t, cena):
    K.gradiente_v(ctx, -MARG, H + MARG, "#5AB8F5", "#CDEBFF")
    _halo(ctx, 860, 170, 340, 0.5, (1, 0.92, 0.55)); _el(ctx, 860, 170, 58, 58, "#FFE066")
    for k, (x, y, s) in enumerate(((220, 260, 1.0), (620, 180, 0.8), (440, 380, 0.7))):   # nuvens
        for dx, dy, r in ((0, 0, 52), (50, 10, 40), (-48, 14, 36)):
            _el(ctx, x + dx * s + 10 * math.sin(t * 0.3 + k), y + dy * s, r * s, r * s * 0.7, "#FFFFFF", 0.85)
    mesa(ctx, t)
    _concha(ctx, "#F2B8A0", "#9FD3C7", "#C9A06A", "#9A7A4A", "#F6D0C0", "#C0E6DE")
    for lado, cor, cj in (("e", "#F2B8A0", "#FFFFFF"), ("d", "#9FD3C7", "#FFFFFF")):
        for k, (u0, u1) in enumerate(((0.02, 0.48), (0.52, 0.98))):
            with plano(ctx, lado, u0, u1, 0) as wd:
                base = ("#F2B8A0", "#F7D774")[k] if lado == "e" else ("#9FD3C7", "#F0A58A")[k]
                _ret(ctx, 0, -PAREDE, wd, PAREDE, base)
                for j in range(3):
                    _ret(ctx, wd * (0.12 + j * 0.30), -640, 62, 100, "#FFFFFF"); _ret(ctx, wd * (0.12 + j * 0.30) + 6, -634, 50, 88, "#7FB8D8")
                    _ret(ctx, wd * (0.12 + j * 0.30) - 14, -640, 14, 100, "#3E8A7A"); _ret(ctx, wd * (0.12 + j * 0.30) + 62, -640, 14, 100, "#3E8A7A")
                for j in range(2):
                    _ret(ctx, wd * (0.18 + j * 0.45), -330, 90, 250, "#FFFFFF"); _ret(ctx, wd * (0.18 + j * 0.45) + 6, -324, 78, 238, "#7FB8D8")
                _ret(ctx, 0, -PAREDE, wd, 24, "#C0562C")
    poli(ctx, [iso(0, 0), iso(1, 0), iso(1, 1), iso(0, 1)], "#E7D3A8")
    _piso_xadrez(ctx, "#E7D3A8", "#D9C190", 8, 0.12)
    poli(ctx, [iso(0.38, 0.38), iso(0.62, 0.38), iso(0.62, 0.62), iso(0.38, 0.62)], "#C9A06A", 0.0)
    _fios_luz(ctx, t, "d", 0.02, 0.98, 700, 60)
    _fios_luz(ctx, t, "e", 0.02, 0.98, 700, 60)
    _palmeira(ctx, t, *iso(0.10, 0.62), 440)
    _palmeira(ctx, t, *iso(0.92, 0.14), 460)
    for k in range(6):                                        # ondas de calor
        x = 120 + k * 170; ph = (t * 1.1 + k * 0.27) % 1
        ctx.move_to(x, 1450 - ph * 50); ctx.curve_to(x + 24, 1420 - ph * 50, x - 24, 1390 - ph * 50, x, 1360 - ph * 50)
        ctx.set_source_rgba(1, 1, 0.9, 0.38 * (1 - ph)); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


# ---------------------------------------------------------------- COZINHA (meia-noite, forno aceso)
def fundo_cozinha(ctx, t, cena):
    _ceu(ctx, t, "#16143F", "#0E0C28")
    mesa(ctx, t)
    _concha(ctx, "#E0B25C", "#F0D79A", "#4A3A6E", "#33284F", "#F0C878", "#F6E3B0")
    _piso_xadrez(ctx, "#C9763F", "#B5632F", 8, 0.18)
    # janela na parede esquerda (noite)
    with plano(ctx, "e", 0.20, 0.62, 330) as wd:
        _ret(ctx, -12, -340, wd + 24, 340, "#F6EAD0"); _ret(ctx, 0, -330, wd, 330, "#1A1F55")
        for k in range(9):
            _el(ctx, 20 + (k * 53) % int(wd - 30), -300 + (k * 37) % 120, 4, 4, "#FFF4DC", 0.8)
        _ret(ctx, wd / 2 - 3, -330, 6, 330, "#F6EAD0")
    # parede direita: bancada com forno aceso, ventilador, azulejos
    with plano(ctx, "d", 0.04, 0.40, 0) as wd:
        _ret(ctx, 0, -300, wd, 300, "#F0F0F0"); _ret(ctx, -8, -312, wd + 16, 16, "#9A7A4A")
        _ret(ctx, wd * 0.12, -240, wd * 0.76, 190, "#2A2447"); _ret(ctx, wd * 0.16, -226, wd * 0.68, 162, "#FF8A2E")
        fl = 0.5 + 0.5 * math.sin(t * 7)
        _halo(ctx, wd / 2, -150, 260, 0.45 + 0.1 * fl, (1, 0.55, 0.2))
        for k in range(4):
            _el(ctx, wd * (0.2 + k * 0.2), -280, 9, 9, "#2A2447")
    with plano(ctx, "d", 0.40, 0.98, 0) as wd:
        for r_ in range(6):
            for c_ in range(8):
                _ret(ctx, c_ * wd / 8 + 2, -PAREDE * 0.55 + r_ * 70 + 2, wd / 8 - 4, 66, "#FFF4DC" if (r_ + c_) % 2 else "#E6F0F8", 0.9)
    # ventilador de parede girando (parede direita)
    fx, fy = iso(0.86, 0.0, 520)
    _el(ctx, fx, fy, 58, 58, "#C0C0D0", 0.35)
    for k in range(3):
        a = t * 14 + k * 2 * math.pi / 3
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(a); ctx.move_to(0, 0); ctx.curve_to(-18, -40, 18, -70, 0, -86); ctx.curve_to(26, -60, 14, -20, 0, 0)
        ctx.set_source_rgba(*_rgb("#8A8AAA"), 0.85); ctx.fill(); ctx.restore()
    _el(ctx, fx, fy, 11, 11, "#2A2447")
    # mesa de jantar posta (gx .42-.78, gy .10-.34, tampo a 190)
    sombra_chao(ctx, 0.42, 0.10, 0.36, 0.24)
    for (gx, gy) in ((0.43, 0.11), (0.75, 0.11), (0.43, 0.31), (0.75, 0.31)):
        caixa(ctx, gx, gy, 0.025, 0.025, 0, 190, "#6A4A3A")
    caixa(ctx, 0.42, 0.10, 0.36, 0.24, 190, 22, "#B8222E")           # toalha vermelha
    caixa(ctx, 0.42, 0.10, 0.36, 0.24, 212, 3, "#F6EAD0")
    for (gx, gy) in ((0.46, 0.20), (0.52, 0.28), (0.66, 0.28), (0.72, 0.20)):   # pratos
        cx, cy = iso(gx, gy, 216)
        _el(ctx, cx, cy, 30, 14, "#FFFFFF"); _el(ctx, cx, cy, 20, 9, "#E8E0D0")
    # luz laranja do forno no piso
    lx, ly = iso(0.18, 0.12, 150)
    poli(ctx, [iso(0.05, 0.0), iso(0.40, 0.0), iso(0.46, 0.55), iso(0.0, 0.55)], "#FF8A2E", 0.10)


def pos_camada(ctx, t, camada, cena, tag):
    if camada == "fundo":
        if tag == "cozinha":
            lx, ly = iso(0.22, 0.1, 150); _halo(ctx, lx, ly, 460, 0.28 + 0.04 * math.sin(t * 6), (1, 0.55, 0.25))
            lx, ly = iso(0.5, 0.4, 500); _halo(ctx, lx, ly, 560, 0.18)
        elif tag == "quintal":
            K.vinheta(ctx, 0.5, (0.02, 0.0, 0.08))
        if tag in ("cozinha", "duas_casas") and False:
            pass
        if tag in ("quintal", "cozinha"):
            K.vinheta(ctx, 0.5, (0.02, 0.0, 0.08))
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.9, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.35, (0.02, 0.0, 0.08)); ctx.restore()


FUNDOS_NOVOS = {"quintal": fundo_quintal, "duas_casas": fundo_duas_casas, "praca": fundo_praca, "cozinha": fundo_cozinha}


# ---------------------------------------------------------------- OBJETOS (origem no centro da pegada)
def desenha_piscina_plastico(ctx, st, t, pal, seed):
    """Piscininha de plastico azul com agua e boia de patinho (altura ~110 px, largura ~230)."""
    sombra_obj(ctx, 220, 150, 0.30)
    rx, ry, h = 118, 50, 100
    _el(ctx, 0, -h * 0.0 - 0, rx, ry, "#2E6FB0")
    ctx.save()
    ctx.move_to(-rx, 0); ctx.line_to(-rx, -h); ctx.curve_to(-rx, -h - ry * 1.33, rx, -h - ry * 1.33, rx, -h); ctx.line_to(rx, 0)
    ctx.curve_to(rx, ry * 1.33, -rx, ry * 1.33, -rx, 0); ctx.close_path(); ctx.set_source_rgb(*_rgb("#4A9AE0")); ctx.fill(); ctx.restore()
    _el(ctx, 0, -h, rx, ry, "#8FD0FF"); _el(ctx, 0, -h, rx - 14, ry - 12, "#5FB8F0")
    for k in range(3):
        _el(ctx, -40 + k * 40 + 6 * math.sin(t * 2 + k), -h + 4 * math.sin(t * 2.4 + k), 14, 4, "#FFFFFF", 0.35)
    ctx.save(); ctx.translate(46, -h - 8 + 3 * math.sin(t * 2))
    _el(ctx, 0, 6, 30, 18, "#FFD23F"); _el(ctx, 20, -16, 14, 14, "#FFD23F"); poli(ctx, [(30, -14), (46, -10), (30, -6)], "#FF8A2E"); _el(ctx, 24, -20, 3, 3, "#2A2447")
    ctx.restore()
    return {"corpo": (-rx, -h - ry, 2 * rx, h + ry)}


def desenha_arvore_neve(ctx, st, t, pal, seed):
    """Arvorezinha de Natal coberta de neve falsa de algodao (altura ~330)."""
    sombra_obj(ctx, 130, 110, 0.28)
    ctx.set_source_rgb(*_rgb("#6A4A3A")); ctx.rectangle(-18, -50, 36, 50); ctx.fill()
    for (hw, y1, y0, cor) in ((130, -40, -150, "#2F6F5E"), (100, -120, -240, "#3A8A70"), (66, -210, -315, "#46A07F")):
        poli(ctx, [(-hw, y1), (hw, y1), (0, y0)], cor)
    for k in range(16):
        x = ((k * 67) % 180) - 90; y = -50 - ((k * 41) % 250)
        w = 1 - (-y - 50) / 300
        _el(ctx, x * max(w, 0.2) * 0.9, y, 20, 12, "#FFFFFF", 0.95)
    for k in range(7):
        x = ((k * 59) % 140) - 70; y = -70 - ((k * 53) % 200)
        _el(ctx, x * (1 - (-y) / 330), y, 7, 7, ("#E8453C", "#FFD58A", "#8AB4FF")[k % 3])
    _el(ctx, 0, -322, 11, 11, "#FFD58A")
    return {"corpo": (-130, -330, 260, 330)}


def desenha_peru(ctx, st, t, pal, seed):
    """Peru assado soltando vapor na travessa (origem no centro da base da travessa)."""
    _el(ctx, 0, 0, 100, 30, "#F6EAD0"); _el(ctx, 0, -4, 86, 22, "#E8DCC0")
    _el(ctx, 0, -34, 66, 44, "#B8682E"); _el(ctx, -10, -46, 44, 22, "#D88A44", 0.8)
    for sgn in (-1, 1):
        _el(ctx, sgn * 70, -22, 24, 14, "#A85A28"); _el(ctx, sgn * 88, -20, 8, 8, "#F6EAD0")
    for k in range(4):
        ph = (t * 0.8 + k * 0.25) % 1
        ctx.move_to(-30 + k * 20, -66 - ph * 100); ctx.curve_to(-44 + k * 20, -96 - ph * 100, -16 + k * 20, -116 - ph * 100, -30 + k * 20, -146 - ph * 100)
        ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - ph)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    return {"corpo": (-100, -80, 200, 80)}


def desenha_porta_iso(ctx, st, t, pal, seed):
    """Portinha solta (`tipo`: neve = azul com neve e flocos; sol = amarela com sol e raio de luz)."""
    neve = st.get("tipo_porta", "neve") == "neve"
    sombra_obj(ctx, 130, 70, 0.30)
    w, h = 118, 240
    _ret(ctx, -w / 2 - 10, -h - 10, w + 20, h + 10, "#F6EAD0", r=6)
    _ret(ctx, -w / 2, -h, w, h, "#3B6FB0" if neve else "#F2C14E", r=4)
    _ret(ctx, -w / 2 + 14, -h + 16, w - 28, 80, "#2F5A96" if neve else "#E0A526", r=3)
    _el(ctx, w / 2 - 20, -h / 2, 7, 7, "#F6EAD0")
    if neve:
        _ret(ctx, -w / 2 - 12, -h - 22, w + 24, 26, "#FFFFFF", r=12)
        for i in range(14):
            x = -w / 2 - 20 + ((i * 41) % (w + 40)); y = -h - 60 + ((t * (60 + i % 4 * 14) + i * 37) % (h + 80))
            _el(ctx, x, y, 4, 4, "#FFFFFF", 0.9)
    else:
        _el(ctx, 0, -h * 0.62, 24, 24, "#FFF2A8")
        for k in range(10):
            a = k * math.tau / 10 + t * 0.4
            ctx.move_to(32 * math.cos(a), -h * 0.62 + 32 * math.sin(a)); ctx.line_to(46 * math.cos(a), -h * 0.62 + 46 * math.sin(a))
            ctx.set_source_rgb(*_rgb("#FFF2A8")); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        _halo(ctx, 0, -h * 0.5, 160, 0.30, (1, 0.85, 0.4))
    return {"corpo": (-w / 2, -h, w, h)}


def desenha_termometro_rua(ctx, st, t, pal, seed):
    """Termometro digital de poste: `u` (0..1) sobe de 88 a 104 F; mostrador pisca em vermelho."""
    u = min(1.0, max(0.0, float(st.get("u", 0.0))))
    sombra_obj(ctx, 60, 60, 0.28)
    ctx.set_source_rgb(*_rgb("#4A4668")); ctx.set_line_width(16); ctx.move_to(0, 0); ctx.line_to(0, -420); ctx.stroke()
    _ret(ctx, -90, -520, 180, 112, "#1A1535", r=10); _ret(ctx, -82, -512, 164, 96, "#2A0A12", r=7)
    piscando = u > 0.6 and int(t * 4) % 2 == 0
    _f = 88 + 16 * u
    _txt = f"{int(round((_f - 32) * 5 / 9))}°C" if st.get("rotulo") == "C" else f"{int(round(_f))}°F"
    _texto(ctx, _txt, 0, -440, 64, "#FF4A3A" if (u > 0.5 and not piscando) else ("#FFB0A0" if piscando else "#FFD23F"))
    ctx.set_source_rgb(*_rgb("#4A4668")); ctx.rectangle(-8, -420, 16, 20); ctx.fill()
    return {"corpo": (-90, -520, 180, 520)}


def desenha_guarda_sois(ctx, st, t, pal, seed):
    """Dois guarda-sois de praia listrados abertos e uma cadeira (origem no meio da pegada)."""
    sombra_obj(ctx, 300, 120, 0.26)
    for (x, cor, inc) in ((-80, "#E8453C", -0.10), (90, "#2E8FD0", 0.08)):
        ctx.save(); ctx.translate(x, 0); ctx.rotate(inc)
        ctx.set_source_rgb(*_rgb("#8A6A48")); ctx.set_line_width(9); ctx.move_to(0, 0); ctx.line_to(0, -330); ctx.stroke()
        for k in range(6):
            a0 = math.pi + k * math.pi / 6; a1 = a0 + math.pi / 6
            ctx.move_to(0, -330); ctx.line_to(135 * math.cos(a0), -330 + 70 * math.sin(a0)); ctx.line_to(135 * math.cos(a1), -330 + 70 * math.sin(a1)); ctx.close_path()
            ctx.set_source_rgb(*_rgb(cor if k % 2 else "#FFFFFF")); ctx.fill()
        ctx.restore()
    poli(ctx, [(-30, -10), (30, -10), (46, -80), (-14, -90)], "#F2C14E"); ctx.set_source_rgb(*_rgb("#8A6A48")); ctx.set_line_width(6)
    ctx.move_to(-14, -10); ctx.line_to(-24, 0); ctx.move_to(30, -10); ctx.line_to(40, 0); ctx.stroke()
    return {"corpo": (-215, -400, 430, 400)}


def desenha_arvore_praca(ctx, st, t, pal, seed):
    """Arvore de Natal enorme da praca, decorada com bolas vermelhas, luzinhas e estrela (altura ~620)."""
    sombra_obj(ctx, 260, 200, 0.28)
    ctx.set_source_rgb(*_rgb("#6A4A3A")); ctx.rectangle(-26, -90, 52, 90); ctx.fill()
    for k, (hw, y1, y0, cor) in enumerate(((230, -70, -290, "#2F6F5E"), (180, -230, -440, "#3A8A70"), (120, -380, -590, "#46A07F"))):
        poli(ctx, [(-hw, y1), (hw, y1), (0, y0)], cor)
        poli(ctx, [(0, y1), (hw, y1), (0, y0)], escurece(_rgb(cor), 0.25))
    for k in range(20):
        px = (((k * 61) % 100) - 50) * 3.0 * (1 - ((k * 37) % 100) / 130); py = -100 - ((k * 53) % 100) * 4.6
        on = (k + int(t * 3)) % 2 == 0
        if k % 2:
            _el(ctx, px, py, 13, 13, "#E8453C")
        else:
            cor = ("#FFD58A", "#7CE0B8", "#8AB4FF")[k % 3]
            _halo(ctx, px, py, 20, 0.28 if on else 0.05, _rgb(cor)); _el(ctx, px, py, 6, 6, cor, 1.0 if on else 0.5)
    ctx.save(); ctx.translate(0, -604)
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2; a2 = a + math.pi / 5
        ctx.line_to(34 * math.cos(a), 34 * math.sin(a)); ctx.line_to(15 * math.cos(a2), 15 * math.sin(a2))
    ctx.close_path(); ctx.set_source_rgb(*_rgb("#FFE066")); ctx.fill(); ctx.restore()
    return {"corpo": (-230, -620, 460, 620)}


def desenha_relogio_parede(ctx, st, t, pal, seed):
    """Relogio de parede: `hora`, `min` (padrao 11:59), com mostrador digital embaixo."""
    _relogio(ctx, 0, 0, 52, int(st.get("hora", 11)), int(st.get("min", 59)), True)
    return {"corpo": (-60, -60, 120, 150)}


def desenha_leque_papel(ctx, st, t, pal, seed):
    ctx.save(); ctx.rotate(0.3 * math.sin(t * 8))
    for k in range(5):
        a = -0.8 + k * 0.4
        ctx.move_to(0, 0); ctx.line_to(60 * math.sin(a), -60 * math.cos(a)); ctx.set_source_rgb(*_rgb("#C0362C")); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()
    return {"corpo": (-60, -60, 120, 60)}


OBJETOS_NOVOS = {k[8:]: v for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA_NOVOS = {"piscina_plastico": (0, 120), "arvore_neve": (0, 130), "peru": (0, 100), "porta_iso": (0, 70), "termometro_rua": (0, 60), "guarda_sois": (0, 215),
                     "arvore_praca": (0, 230), "relogio_parede": (0, 40), "leque_papel": (0, 40)}
