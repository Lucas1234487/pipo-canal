"""Cozinha de adulto do pilar M (ep023, 01/12/2026, golpe da voz clonada): objetos desenhados (forma + 2 tons + brilho), nunca blocos com texto.
O cenário é o `cozinha` do cenarios2 (geladeira, azulejo, janela, balcão em primeiro plano que tapa até o quadril).
Objetos (origem no centro; BASE = y local do apoio, registrado em render2d.BASE_SOMBRA):
  celular_pe (celular em pé no balcão, `tela`), onda_rosto (alto-falante em ondas desenhadas formando o ROSTO de um estranho de boné; `u`, `fumaca`),
  faixa_audio (barras de áudio; `ate` 0 a 1 enche 3 s, `tesoura` 0 a 1, `voa` 0 a 1 leva o trecho cortado por `vetor`), contador (anel + número grande, `valor` 10 a 0),
  relogio_cozinha (`giro` voltas/s), balao_msg (balão de conversa com `texto`), ima_palavra (ímã + bilhete na geladeira).
`tela` (humano com `segura: "celular"` e celular_pe): chamada | story | msgs (`n` 0 a 4) | agenda | filha | grupo (`envio` 0 a 1); `toque` 0 a 1 aperta o botão da vez.
O desenho da tela é chamado pelo humano2 dentro do celular que a pessoa segura (tela(ctx, st, t, w, h, seed))."""
import math
import cairo
from estilo import (W, H, INK, BRANCO, AMARELO, VERMELHO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp)
from escrivaninha import _brilho

BASE_SOMBRA = {"celular_pe": (88, 70), "bule": (64, 90), "ima_palavra": (0, 0), "balao_msg": (0, 0)}
PELE_F = "#F2B98E"


def _coracao(ctx, x, y, s, cor="#FF3B5C", lw=2.5):
    ctx.save(); ctx.translate(x, y); ctx.scale(s / 10.0, s / 10.0)
    ctx.move_to(0, 9); ctx.curve_to(-14, -1, -8, -12, 0, -5); ctx.curve_to(8, -12, 14, -1, 0, 9); ctx.close_path()
    ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw * 10.0 / s * s / 10.0 if False else lw * 10.0 / s); ctx.stroke()
    ctx.restore()


def _rosto(ctx, cx, cy, r, pele, cab, feliz=True, seed=1, lw=2.5, laco=False, boca_aberta=False):
    """Rostinho de desenho: cabelo atrás, rosto, olhos, bochechas, boca."""
    forma(ctx, pts_elipse(cx, cy - r * 0.1, r * 1.12, r * 1.15, 18), hexc(cab), sombra=False, lw=lw, seed=seed, amp=0.3)
    forma(ctx, pts_elipse(cx, cy, r, r * 1.02, 18), hexc(pele), sombra=False, lw=lw, seed=seed + 1, amp=0.3)
    forma(ctx, [(cx - r * 0.95, cy - r * 0.2), (cx - r * 0.5, cy - r * 0.95), (cx + r * 0.2, cy - r * 0.8), (cx + r * 0.95, cy - r * 0.15), (cx + r * 0.4, cy - r * 0.45), (cx - r * 0.4, cy - r * 0.4)],
          hexc(cab), sombra=False, lw=lw * 0.6, seed=seed + 2, amp=0.2)
    for sx in (-1, 1):
        ctx.arc(cx + sx * r * 0.38, cy + r * 0.05, r * 0.11, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.arc(cx + sx * r * 0.62, cy + r * 0.38, r * 0.15, 0, 2 * math.pi); ctx.set_source_rgba(1, 0.4, 0.45, 0.45); ctx.fill()
    if boca_aberta:
        forma(ctx, pts_elipse(cx, cy + r * 0.45, r * 0.26, r * 0.22, 10), hexc("#8A2A3A"), sombra=False, lw=lw * 0.8, seed=seed + 3, amp=0.1)
    else:
        ctx.arc(cx, cy + r * (0.28 if feliz else 0.62), r * 0.3, (0.15 if feliz else 1.15) * math.pi, (0.85 if feliz else 1.85) * math.pi)
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()
    if laco:
        forma(ctx, [(cx + r * 0.7, cy - r * 0.95), (cx + r * 1.15, cy - r * 1.25), (cx + r * 1.15, cy - r * 0.7)], hexc("#FF5A9E"), sombra=False, lw=lw * 0.7, seed=seed + 4, amp=0.1)


def _caixa(ctx, x, y, w, h, cor, r=8, lw=2.5, seed=1):
    forma(ctx, pts_ret(x, y, w, h, r), hexc(cor) if isinstance(cor, str) else cor, sombra=False, lw=lw, seed=seed, amp=0.25)


def tela(ctx, st, t, w, h, seed):
    """Conteúdo da tela do celular (coordenadas locais do celular, centro em 0,0; tamanho w x h)."""
    modo = st.get("tela")
    if not modo:
        return
    sx0, sy0, sw, sh = -w / 2 + 6, -h / 2 + 9, w - 12, h - 18
    ctx.save()
    ctx.rectangle(sx0, sy0, sw, sh); ctx.clip()
    toque = clamp(st.get("toque", 0.0))
    if modo == "chamada":
        g = cairo.LinearGradient(0, sy0, 0, sy0 + sh); g.add_color_stop_rgb(0, 0.12, 0.2, 0.5); g.add_color_stop_rgb(1, 0.05, 0.07, 0.22)
        ctx.set_source(g); ctx.paint()
        pul = (t * 1.6) % 1.0
        ctx.arc(0, -50, 16 + pul * 14, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.45 * (1 - pul)); ctx.set_line_width(2.5); ctx.stroke()
        _rosto(ctx, 0, -50, 14, PELE_F, "#4A2C1A", True, seed + 3, laco=True)
        texto(ctx, "FILHA", -6, -24, 19, cor=BRANCO, contorno=None, sombra=False, max_w=sw - 26)
        _coracao(ctx, 33, -24, 8 + 1.2 * math.sin(t * 8))
        texto(ctx, "chamando...", 0, -9, 9, cor=hexc("#BFD0FF"), contorno=None, sombra=False, max_w=sw - 8)
        for bx, cor in ((-18, "#E5392E"), (18, "#2EBD59")):
            r = 10 * (1.0 + (0.25 * toque if cor == "#E5392E" else 0))
            ctx.arc(bx, 57, r, 0, 2 * math.pi); ctx.set_source_rgb(*hexc(cor)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
            ctx.move_to(bx - 5, 57); ctx.line_to(bx + 5, 57); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(3); ctx.stroke()
    elif modo == "story":
        g = cairo.LinearGradient(0, sy0, 0, sy0 + sh); g.add_color_stop_rgb(0, 1, 0.62, 0.3); g.add_color_stop_rgb(1, 0.95, 0.35, 0.45)
        ctx.set_source(g); ctx.paint()
        ctx.rectangle(sx0 + 4, sy0 + 4, (sw - 8) * clamp(st.get("prog", 0.4)), 3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        _rosto(ctx, 0, -28, 22, PELE_F, "#4A2C1A", True, seed + 5, laco=True, boca_aberta=True)
        forma(ctx, [(-9, -52), (0, -72), (9, -52)], hexc("#FFD23F"), sombra=False, lw=2, seed=seed + 6, amp=0.1)
        for k in range(3):
            texto(ctx, "♪", -30 + k * 30, -18 + 5 * math.sin(t * 5 + k), 13, cor=BRANCO, contorno=None, sombra=False)
        _caixa(ctx, -16, 20, 32, 16, "#FFF3DC", 4, 2, seed + 7)
        _caixa(ctx, -16, 20, 32, 6, "#FF5A9E", 3, 2, seed + 8)
        _caixa(ctx, -2, 12, 4, 8, "#FFE97A", 1, 1.5, seed + 9)
        texto(ctx, "PARABÉNS!", 0, 60, 12, cor=BRANCO, contorno=INK, sombra=False, max_w=sw - 8)
    elif modo == "msgs":
        ctx.set_source_rgb(*hexc("#E4ECF2")); ctx.paint()
        ctx.rectangle(sx0, sy0, sw, 14); ctx.set_source_rgb(*hexc("#2EBD59")); ctx.fill()
        texto(ctx, "FILHA", 0, sy0 + 7, 9, cor=BRANCO, contorno=None, sombra=False)
        n = st.get("n", 0)
        for k, tx in enumerate(("URGENTE!", "NÃO LIGA", "manda o Pix")):
            u = clamp(n - k)
            if u <= 0:
                continue
            by = sy0 + 26 + k * 23
            ctx.save(); ctx.translate(0, by + 8); ctx.scale(0.4 + 0.6 * u, 0.4 + 0.6 * u)
            _caixa(ctx, -(sw - 10) / 2, -10, sw - 10, 20, "#FFFFFF" if k < 2 else "#FFE0E0", 8, 2, seed + k)
            texto(ctx, tx, 0, 0, 11, cor=hexc("#E5392E") if k < 2 else hexc("#C2185B"), contorno=None, sombra=False, max_w=sw - 24)
            ctx.restore()
    elif modo == "agenda":
        ctx.set_source_rgb(*BRANCO); ctx.paint()
        ctx.rectangle(sx0, sy0, sw, 14); ctx.set_source_rgb(*hexc("#3B5BDB")); ctx.fill()
        texto(ctx, "AGENDA", 0, sy0 + 7, 9, cor=BRANCO, contorno=None, sombra=False)
        for k, (nome, dest) in enumerate((("FILHA", 1), ("Ana", 0), ("Pedro", 0))):
            ry = sy0 + 18 + k * 34
            if dest:
                ctx.rectangle(sx0, ry - 2, sw, 31); ctx.set_source_rgb(*hexc("#FFE97A")); ctx.fill()
            _rosto(ctx, sx0 + 17, ry + 13, 10, PELE_F if dest else "#E0B48A", "#4A2C1A" if dest else "#777777", True, seed + k, lw=1.8, laco=bool(dest))
            texto(ctx, nome, sx0 + 32, ry + 11, 10.5, cor=INK, contorno=None, sombra=False, ancora="l")
            if dest:
                texto(ctx, "número salvo", sx0 + 34, ry + 25, 8, cor=hexc("#7A5A00"), contorno=None, sombra=False, ancora="l")
                r = 6.5 * (1 + 0.2 * toque)
                ctx.arc(sx0 + sw - 9, ry + 14, r, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#2EBD59")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(1.8); ctx.stroke()
    elif modo == "filha":
        g = cairo.LinearGradient(0, sy0, 0, sy0 + sh); g.add_color_stop_rgb(0, 0.99, 0.86, 0.55); g.add_color_stop_rgb(1, 0.97, 0.7, 0.45)
        ctx.set_source(g); ctx.paint()
        _caixa(ctx, sx0 - 4, 10, sw + 8, 60, "#8E4FD6", 12, 2, seed + 1)
        _caixa(ctx, sx0 + 4, -58, 22, 26, "#FFF3DC", 3, 2, seed + 2)
        _rosto(ctx, 0, -28, 24, PELE_F, "#4A2C1A", True, seed + 3, laco=True)
        _caixa(ctx, -22, -4, 44, 22, "#FFC21A", 10, 2, seed + 4)
        texto(ctx, "em casa", 0, 40, 10, cor=BRANCO, contorno=INK, sombra=False)
        ctx.arc(sx0 + 9, sy0 + 10, 4, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#E5392E")); ctx.fill()
    elif modo == "grupo":
        ctx.set_source_rgb(*hexc("#E9E2D0")); ctx.paint()
        ctx.rectangle(sx0, sy0, sw, 24); ctx.set_source_rgb(*hexc("#1F8A5B")); ctx.fill()
        for k in range(3):
            _rosto(ctx, sx0 + 12 + k * 13, sy0 + 12, 7, PELE_F, ("#4A2C1A", "#888888", "#C9763A")[k], True, seed + k, lw=1.5)
        texto(ctx, st.get("titulo", "FAMÍLIA"), sx0 + 52, sy0 + 12, 11, cor=BRANCO, contorno=None, sombra=False, ancora="l", max_w=40)
        _caixa(ctx, -sw / 2 + 8, -12, sw - 12, 62, "#DCF8C6", 8, 2, seed + 4)
        _caixa(ctx, -sw / 2 + 12, -8, sw - 20, 38, "#2A2342", 5, 2, seed + 5)
        forma(ctx, [(-8, 2), (8, 11), (-8, 20)], BRANCO, sombra=False, lw=2, seed=seed + 6, amp=0.1)
        env = clamp(st.get("envio", 1.0))
        ctx.rectangle(-sw / 2 + 12, 22, (sw - 20) * env, 5); ctx.set_source_rgb(*hexc("#FFC21A")); ctx.fill()
        texto(ctx, "✓✓" if env >= 1 else "...", sw / 2 - 18, 41, 11, cor=hexc("#2B7BFF") if env >= 1 else hexc("#777777"), contorno=None, sombra=False)
    ctx.restore()


def _corpo_celular(ctx, seed, cor="#3A2E52"):
    forma(ctx, pts_ret(-50, -80, 100, 160, 16), hexc(cor), sombra=True, lw=5, seed=seed + 1, sombra_off=(6, 8))
    ctx.rectangle(-44, -71, 88, 142); ctx.set_source_rgb(*hexc("#0D1330")); ctx.fill()


def desenha_celular_pe(ctx, st, t, pal, seed):
    """Celular em pé no balcão, encostado num apoio (triângulo de capinha). `tela`, `toque`, `envio`. Base em y +88."""
    forma(ctx, [(-30, 88), (30, 88), (0, 40)], hexc("#2A2140"), sombra=False, lw=4, seed=seed + 3, amp=0.3)
    _corpo_celular(ctx, seed)
    st2 = dict(st); st2.setdefault("tela", "chamada")
    tela(ctx, st2, t, 100, 160, seed)
    ctx.arc(0, -76, 2.5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    _brilho(ctx, -34, -52, 7, 20, 0.2, 0.2)
    return {"corpo": (-52, -82, 52, 90)}


def desenha_onda_rosto(ctx, st, t, pal, seed):
    """Alto-falante em ondas: anel de barras de áudio (onda sonora) com o ROSTO de um estranho de boné dentro; origem = centro do rosto (raio 118).
    `u` 0 a 1 (entra), `fumaca` 0 a 1 (o rosto se desfaz em fumaça), `ondas` (arcos que saem do celular, ficam para a ESQUERDA da origem)."""
    u = clamp(st.get("u", 1.0)); fu = clamp(st.get("fumaca", 0.0))
    if u <= 0.01:
        return {"corpo": (0, 0, 1, 1)}
    R = 118
    ctx.save(); ctx.scale(0.3 + 0.7 * u, 0.3 + 0.7 * u)
    a_rosto = 1 - fu
    if st.get("ondas", 1):
        for k in range(3):   # arcos desenhados saindo do celular
            ph = ((t * 1.3 + k * 0.33) % 1.0)
            rr = R + 16 + ph * 60
            ctx.arc(-R * 0.0, 0, rr, math.pi * 0.62, math.pi * 1.38)
            ctx.set_source_rgba(1, 0.82, 0.25, (1 - ph) * 0.9 * a_rosto); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    n = 36
    for i in range(n):   # anel de barras = onda sonora
        a = 2 * math.pi * i / n
        hh = 10 + 16 * abs(math.sin(i * 1.7 + t * 9)) * (1 - 0.7 * fu)
        x0, y0 = (R + 4) * math.cos(a), (R + 4) * math.sin(a)
        x1, y1 = (R + 4 + hh) * math.cos(a), (R + 4 + hh) * math.sin(a)
        ctx.move_to(x0, y0); ctx.line_to(x1, y1)
        ctx.set_source_rgba(*hexc("#FF4D6D"), 0.95 * a_rosto + 0.3 * fu); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.save()
    ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.clip()
    ctx.set_source_rgba(*hexc("#241B3F"), 1); ctx.paint()
    pele, bone = hexc("#D9A27A"), hexc("#2A5BD7")
    forma(ctx, pts_elipse(0, 14, 78, 88, 22), pele, sombra=False, lw=6, seed=seed + 1, amp=0.8, sombreado=0.12)
    for k in range(26):   # barba por fazer
        ctx.arc(-44 + (k * 37) % 88, 52 + (k * 13) % 34, 2.2, 0, 2 * math.pi); ctx.set_source_rgba(0.2, 0.12, 0.08, 0.6); ctx.fill()
    for sx in (-1, 1):   # olhos de lado, sobrancelhas franzidas
        forma(ctx, pts_elipse(sx * 30, 4, 15, 9, 12), BRANCO, sombra=False, lw=4, seed=seed + 2 + sx, amp=0.3)
        ctx.arc(sx * 30 + 5, 5, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        traco(ctx, [(sx * 48, -22 + (0 if sx > 0 else 10)), (sx * 12, -8 - (0 if sx > 0 else 6))], lw=8, cor=hexc("#2A1A12"), seed=seed + 5 + sx, amp=0.3)
    forma(ctx, [(-14, 24), (-4, 40), (-18, 42)], escurece(pele, 0.12), sombra=False, lw=4, seed=seed + 7, amp=0.2)   # nariz
    traco(ctx, [(-30, 66), (-6, 74), (26, 58)], lw=7, seed=seed + 8, amp=0.4)   # sorrisinho de lado
    forma(ctx, [(-96, -14), (-84, -64), (-30, -92), (30, -92), (84, -64), (96, -14), (60, -22), (0, -28), (-60, -22)], bone, sombra=False, lw=6, seed=seed + 9, amp=0.6, sombreado=0.1)   # boné
    forma(ctx, [(-70, -20), (-20, -14), (70, -16), (118, 0), (100, 10), (30, -2), (-70, -4)], escurece(bone, 0.18), sombra=False, lw=6, seed=seed + 10, amp=0.5)   # aba
    ctx.arc(0, -66, 7, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFC21A")); ctx.fill()
    ctx.restore()
    if fu > 0:   # o rosto vira fumaça
        ctx.rectangle(-R - 20, -R - 20, 2 * R + 40, 2 * R + 40)
        for k in range(14):
            a = k * 2.4; rr = 22 + (k % 4) * 14 + fu * 70
            px, py = (k % 5 - 2) * 38 * (0.5 + fu), -fu * 120 + (k % 3 - 1) * 40
            ctx.new_path(); ctx.arc(px, py, rr, 0, 2 * math.pi); ctx.set_source_rgba(0.85, 0.85, 0.92, 0.55 * (1 - fu * 0.8)); ctx.fill()
        ctx.save(); ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#241B3F"), fu * 0.85); ctx.fill(); ctx.restore()
    ctx.set_source_rgba(*INK, 0.9); ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()
    return {"corpo": (-R - 40, -R - 40, R + 40, R + 40)}


def _tesoura(ctx, x, y, abre, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sg in (-1, 1):
        a = sg * (0.08 + 0.34 * abre)
        ctx.save(); ctx.rotate(a)
        forma(ctx, [(-5, 0), (5, 0), (3, 88), (0, 100), (-3, 88)], hexc("#DCE3EC"), sombra=False, lw=4, seed=11 + sg, amp=0.2)
        ctx.restore()
        ctx.save(); ctx.rotate(-sg * 0.5)
        ctx.arc(sg * 16, -36, 16, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#E5392E")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    ctx.restore()


def desenha_faixa_audio(ctx, st, t, pal, seed):
    """Barras de áudio (30 barras, ~660 px). As primeiras `ate` (0 a 1) ficam amarelas = os 3 s. `tesoura` 0 a 1 passa cortando; `voa` 0 a 1 leva o trecho por `vetor` [dx, dy] px.
    Base (apoio) em y +60."""
    ate = clamp(st.get("ate", 1.0)); n = 30; bw = 22; gap = 22
    voa = clamp(st.get("voa", 0.0)); vx, vy = st.get("vetor", [0, -300])
    cut = int(round(n * 0.3))
    forma(ctx, pts_ret(-n * gap / 2 - 24, -62, n * gap + 48, 124, 26), hexc("#2A2342"), sombra=True, lw=6, seed=seed + 1, amp=0.5, sombra_off=(5, 7))
    for i in range(n):
        hh = 14 + 40 * abs(math.sin(i * 0.9 + 0.7) * math.cos(i * 0.31)) + 6 * math.sin(t * 7 + i)
        x = (i - (n - 1) / 2) * gap
        dentro = i < cut * ate
        ctx.save()
        if i < cut and voa > 0:
            ctx.translate(vx * voa, vy * voa); ctx.scale(1 - 0.35 * voa, 1 - 0.35 * voa)
        ctx.move_to(x, -hh); ctx.line_to(x, hh)
        ctx.set_source_rgb(*hexc("#FFD23F" if dentro else "#6B6590")); ctx.set_line_width(bw * 0.6); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.restore()
    lab = max(0.0, min(3.0, 3.0 * ate))
    texto(ctx, f"0:0{int(math.ceil(lab - 1e-6))}" if ate > 0 else "0:00", -n * gap / 2 + 30, -88, 36, cor=hexc("#FFD23F"), contorno=INK, ancora="l")
    tz = st.get("tesoura", 0.0)
    if tz > 0 and voa < 1:
        px = (cut - 0.5 - (n - 1) / 2) * gap
        _tesoura(ctx, px, -92 + 50 * (1 - tz), 0.5 + 0.5 * math.sin(t * 20) ** 2, 1.9)
    return {"corpo": (-n * gap / 2 - 30, -100, n * gap / 2 + 30, 70)}


def desenha_contador(ctx, st, t, pal, seed):
    """Contador regressivo: disco escuro com anel (fração valor/10) e o número GRANDE. `valor` 10 a 0 (anime com `muda`). Apoio na parede (centro)."""
    v = clamp(st.get("valor", 10), 0, 10)
    nn = int(math.floor(v + 0.5))
    R = 120
    ctx.arc(8, 10, R, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.3); ctx.fill()
    ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#241B3F")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    cor = "#FF4D6D" if nn <= 3 else ("#FFD23F" if nn <= 6 else "#52E0A1")
    ctx.arc(0, 0, R - 18, -math.pi / 2, -math.pi / 2 + 2 * math.pi * (v / 10.0)); ctx.set_source_rgb(*hexc(cor)); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    texto(ctx, str(nn), 0, 4, 150 if nn >= 10 else 170, cor=hexc(cor), contorno=INK, sombra=False, max_w=150)
    texto(ctx, "SEGUNDOS", 0, R - 50, 20, cor=BRANCO, contorno=None, sombra=False, max_w=130)
    return {"corpo": (-R - 8, -R - 8, R + 14, R + 14)}


def desenha_relogio_cozinha(ctx, st, t, pal, seed):
    """Relógio redondo de parede (cobre o do cenário em (960, 600)). `giro` voltas/s do ponteiro grande; `hora0` em graus."""
    R = 62
    ctx.arc(5, 7, R + 8, 0, 2 * math.pi); ctx.set_source_rgba(*INK, 0.28); ctx.fill()
    ctx.arc(0, 0, R + 8, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#C98A3C")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(0, 0, R - 2, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFF8E8")); ctx.fill()
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to((R - 14) * math.sin(a), -(R - 14) * math.cos(a)); ctx.line_to((R - 5) * math.sin(a), -(R - 5) * math.cos(a)); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    g = st.get("giro", 0.0); h0 = math.radians(st.get("hora0", 200))
    am = h0 + 2 * math.pi * g * t; ah = h0 / 12 + 2 * math.pi * g * t / 12
    for ang, comp, lw in ((ah, R * 0.5, 7), (am, R * 0.78, 5)):
        ctx.move_to(0, 0); ctx.line_to(comp * math.sin(ang), -comp * math.cos(ang)); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.arc(0, 0, 5, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#E5392E")); ctx.fill()
    _brilho(ctx, -R * 0.3, -R * 0.4, 14, 6, 0.5, -0.6)
    return {"corpo": (-R - 8, -R - 8, R + 8, R + 8)}


def desenha_balao_msg(ctx, st, t, pal, seed):
    """Balão de conversa grande com `texto` (cor `cor`, lado `lado` e/d da ponta). Origem = centro."""
    tx = st.get("texto", "?"); tam = st.get("tam", 54)
    wv = max(220, len(tx) * tam * 0.56 + 60); hv = tam + 54
    cor = st.get("cor", "#FFFFFF")
    sg = 1 if st.get("lado", "e") == "d" else -1
    forma(ctx, pts_ret(-wv / 2, -hv / 2, wv, hv, 34), hexc(cor), sombra=True, lw=6, seed=seed + 1, amp=0.6, sombreado=0.06, sombra_off=(6, 8))
    forma(ctx, [(sg * (wv / 2 - 60), hv / 2 - 4), (sg * (wv / 2 + 10), hv / 2 + 30), (sg * (wv / 2 - 20), hv / 2 - 4)], hexc(cor), sombra=False, lw=6, seed=seed + 2, amp=0.2)
    texto(ctx, tx, 0, 2, tam, cor=hexc(st.get("cor_texto", "#E5392E")), contorno=None, sombra=False, max_w=wv - 40)
    return {"corpo": (-wv / 2, -hv / 2, wv / 2, hv / 2 + 30)}


def desenha_ima_palavra(ctx, st, t, pal, seed):
    """Bilhete preso por ímã na geladeira: 'PALAVRA DA FAMÍLIA' e quatro quadradinhos escondendo as letras. Centro do bilhete na origem (~200 x 130 px)."""
    ctx.save(); ctx.rotate(-0.05)
    forma(ctx, pts_ret(-100, -66, 200, 132, 6), hexc("#FFF6C8"), sombra=True, lw=5, seed=seed + 1, amp=0.5, sombra_off=(5, 6))
    texto(ctx, "PALAVRA DA", 0, -38, 24, cor=INK, contorno=None, sombra=False, max_w=170)
    texto(ctx, "FAMÍLIA", 0, -12, 24, cor=INK, contorno=None, sombra=False, max_w=170)
    for k in range(4):
        forma(ctx, pts_ret(-62 + k * 33, 12, 26, 34, 5), hexc("#8E4FD6"), sombra=False, lw=3, seed=seed + 3 + k, amp=0.2)
        texto(ctx, "?", -49 + k * 33, 30, 24, cor=BRANCO, contorno=None, sombra=False)
    ctx.arc(0, -66, 13, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#E5392E")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    _brilho(ctx, -4, -71, 5, 3, 0.7, -0.5)
    ctx.restore()
    return {"corpo": (-104, -80, 104, 70)}


def desenha_bule(ctx, st, t, pal, seed):
    """Bule de chá no balcão (corpo redondo, bico, alça, tampa com botão). `cor`. Base em y +64."""
    cor = hexc(st.get("cor", "#E9D8A6"))
    forma(ctx, [(-70, 40), (-78, 10), (-60, -24), (0, -36), (60, -24), (74, 10), (66, 40), (40, 62), (-40, 62)], cor, sombra=False, lw=6, seed=seed + 1, amp=0.8, sombreado=0.14)
    forma(ctx, [(66, 8), (96, -18), (112, -20), (100, -4), (74, 30)], cor, sombra=False, lw=5, seed=seed + 2, amp=0.5)
    ctx.arc(-84, 8, 26, math.pi * 0.5, math.pi * 1.5); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    ctx.arc(-84, 8, 26, math.pi * 0.5, math.pi * 1.5); ctx.set_source_rgb(*cor); ctx.set_line_width(5); ctx.stroke()
    forma(ctx, pts_elipse(0, -38, 34, 11, 14), escurece(cor, 0.12), sombra=False, lw=5, seed=seed + 3, amp=0.4)
    ctx.arc(0, -54, 9, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#E5392E")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for k in range(3):   # florzinhas pintadas
        ctx.arc(-30 + k * 30, 14 + (k % 2) * 10, 7, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#E5392E"), 0.8); ctx.fill()
    _brilho(ctx, -34, -10, 14, 6, 0.55, -0.5)
    return {"corpo": (-110, -64, 112, 64)}


DESENHOS_COZINHA_M = {"bule": desenha_bule, "celular_pe": desenha_celular_pe, "onda_rosto": desenha_onda_rosto, "faixa_audio": desenha_faixa_audio, "contador": desenha_contador,
                      "relogio_cozinha": desenha_relogio_cozinha, "balao_msg": desenha_balao_msg, "ima_palavra": desenha_ima_palavra}


def registra(C2):
    """O cenário `cozinha` já existe no cenarios2; aqui só se acrescentam as âncoras do pilar M."""
    pass
