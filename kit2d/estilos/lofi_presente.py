"""isometrico_lofi: M 2026-12-16 (presente repassado, "Your family regifts. Nobody admits it."). Adereços da sala de Natal:
vela_pote (vela de canela em pote com laço que cresce: `laco` 1..2.6, `etiqueta` True mostra a etiquetinha riscada), etiqueta_presente
(`nomes` riscados + `para` escrito), envelope_cash (envelope aberto e vazio, 'CASH?'), poltrona_lofi (veludo verde), mesa_centro
(mesinha de madeira com papel de presente amassado) e caneca_best ('BEST AUNT', com vapor). Origem = centro da base; cada desenho
devolve {"corpo": caixa}. Teste: kit2d/testes/lofi_presente/teste_lofi_presente.py"""
import math
import cairo
from estilos.comum import hexc, escurece, clareia
from estilos.lofi_lugares import _rgb, _el, _ret, _texto, _halo
from estilos.isometrico_lofi import poli

TINTA = "#2A1236"


def _rr(ctx, x, y, w, h, r, cor, a=1.0):
    ctx.new_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); ctx.close_path()
    ctx.set_source_rgba(*_rgb(cor), a); ctx.fill()


def _laco(ctx, x, y, s, cor="#C0362C"):
    """Laço de fita (duas asas + nó) centrado em (x, y), tamanho s."""
    esc = escurece(_rgb(cor), 0.25)
    for lado in (-1, 1):
        ctx.new_path(); ctx.move_to(x, y)
        ctx.curve_to(x + lado * 1.3 * s, y - 1.1 * s, x + lado * 1.7 * s, y + 0.5 * s, x, y); ctx.set_source_rgb(*_rgb(cor)); ctx.fill()
        ctx.new_path(); ctx.move_to(x, y)
        ctx.curve_to(x + lado * 0.9 * s, y - 0.6 * s, x + lado * 1.0 * s, y + 0.2 * s, x, y); ctx.set_source_rgb(*esc); ctx.fill()
    for lado in (-1, 1):                      # pontas da fita
        poli(ctx, [(x, y), (x + lado * 0.5 * s, y + 1.4 * s), (x + lado * 0.1 * s, y + 1.1 * s), (x - lado * 0.1 * s, y + 0.2 * s)], cor)
    _el(ctx, x, y, 0.38 * s, 0.38 * s, cor); _el(ctx, x - 0.08 * s, y - 0.08 * s, 0.14 * s, 0.14 * s, "#FFFFFF", 0.35)


def _riscado(ctx, x0, x1, y, cor="#B8222E"):
    ctx.set_source_rgb(*_rgb(cor)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x0, y + 3); ctx.line_to(x1, y - 3); ctx.stroke()


def desenha_vela_pote(ctx, st, t, pal, seed):
    """Vela de canela em pote (altura ~230): corpo creme com faixa de canela, tampa de madeira, laço no pescoço (`laco`), etiquetinha (`etiqueta`)."""
    k = float(st.get("laco", 1.0))
    ctx.save(); ctx.scale(1, 0.34); _el(ctx, 8, 0, 112, 60, "#0A0820", 0.30); ctx.restore()      # sombra de contato
    _rr(ctx, -92, -190, 184, 190, 26, "#E8C9A0"); _rr(ctx, 14, -190, 78, 190, 26, "#D3AE82")      # corpo (2 tons)
    _rr(ctx, -92, -150, 184, 62, 4, "#A8582E"); _rr(ctx, 20, -150, 72, 62, 4, "#8E4824")          # faixa de canela
    for i in range(3):                                                                          # paus de canela desenhados na faixa
        _rr(ctx, -62 + i * 46, -140, 20, 42, 9, "#7A3A1C")
    _rr(ctx, -100, -228, 200, 48, 10, "#8A5A30"); _rr(ctx, 10, -228, 90, 48, 10, "#6F4524")      # tampa de madeira
    ctx.set_source_rgba(1, 1, 1, 0.18); ctx.rectangle(-84, -184, 14, 150); ctx.fill()
    _laco(ctx, 0, -170, 34 * k)
    ctx.set_source_rgb(*_rgb("#C0362C")); ctx.set_line_width(8); ctx.move_to(-92, -174); ctx.line_to(92, -174); ctx.stroke()
    if st.get("etiqueta", True):                                                                # etiquetinha pendurada: nome riscado
        x, y = 58 * min(k, 1.6), -150
        ctx.set_source_rgb(*_rgb("#8A6A40")); ctx.set_line_width(3); ctx.move_to(x, -172); ctx.line_to(x + 8, y - 4); ctx.stroke()
        ctx.save(); ctx.translate(x + 8, y + 22); ctx.rotate(0.12)
        _rr(ctx, -34, -22, 68, 44, 5, "#FFF4DC"); _el(ctx, 0, -17, 3, 3, "#8A6A40")
        _riscado(ctx, -26, 26, 4, "#B8222E"); ctx.set_source_rgb(*_rgb(TINTA)); ctx.set_line_width(3); ctx.move_to(-24, 4); ctx.line_to(-6, 2); ctx.stroke()
        ctx.restore()
    return {"corpo": (-100, -270, 200, 270)}


def desenha_etiqueta_presente(ctx, st, t, pal, seed):
    """Etiqueta de presente grande e legivel (210 x 300): `nomes` (lista) riscados com caneta vermelha e `para` (ultimo nome, escrito limpo)."""
    nomes = st.get("nomes", ["To: Carol"]); para = st.get("para", "")
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", -6)))
    ctx.set_source_rgb(*_rgb("#8A6A40")); ctx.set_line_width(5); ctx.move_to(0, -170); ctx.curve_to(26, -230, -30, -250, -8, -300); ctx.stroke()      # barbante
    poli(ctx, [(-100, -140), (-60, -170), (60, -170), (100, -140), (100, 130), (-100, 130)], "#FFF4DC", linha="#8A6A40")
    poli(ctx, [(60, -170), (100, -140), (100, 130), (70, 130)], "#E6D2A8", alpha=0.45)
    _el(ctx, 0, -138, 11, 11, "#2A1236", 0.9); _el(ctx, 0, -138, 6, 6, "#8A6A40")
    y = -70
    for n in nomes:
        _texto(ctx, n, 0, y + 12, 30, "#2A1236"); _riscado(ctx, -80, 80, y + 2); y += 62
    if para:
        _texto(ctx, para, 0, y + 14, 34, "#2A1236", peso=1)
    ctx.restore()
    return {"corpo": (-110, -300, 220, 440)}


def desenha_envelope_cash(ctx, st, t, pal, seed):
    """Envelope aberto e vazio com 'CASH?' (280 x 190); aba levantada mostrando o forro."""
    ctx.save(); ctx.rotate(math.radians(st.get("inclina", -5)))
    _rr(ctx, -140, -70, 280, 180, 8, "#F6EBD0")
    poli(ctx, [(-140, -70), (0, 28), (140, -70)], "#E8D8B0", alpha=0.0)
    poli(ctx, [(-134, -62), (0, 22), (134, -62), (134, -64), (-134, -64)], "#DCC89A")           # forro visivel (vazio)
    poli(ctx, [(-140, -70), (0, -168), (140, -70)], "#E9D9B4", linha="#B79A60")             # aba levantada
    poli(ctx, [(-140, 110), (-140, -70), (0, 30)], "#EADCB8"); poli(ctx, [(140, 110), (140, -70), (0, 30)], "#E2D1A6")
    _texto(ctx, "CASH?", 0, 70, 56, "#2F6F5E", peso=1)
    ctx.restore()
    return {"corpo": (-150, -170, 300, 290)}


def desenha_poltrona_lofi(ctx, st, t, pal, seed):
    """Poltrona de veludo verde (360 x 330): encosto alto, assento e dois bracos, 3 tons."""
    ctx.save(); ctx.scale(1, 0.34); _el(ctx, 10, 0, 190, 70, "#0A0820", 0.30); ctx.restore()
    for pts, c in (([(-150, -120), (-130, -300), (130, -300), (150, -120), (150, -40), (-150, -40)], "#2F7A56"),):
        poli(ctx, pts, c)
    poli(ctx, [(10, -300), (130, -300), (150, -120), (150, -40), (10, -40)], "#26654A")
    _rr(ctx, -150, -150, 70, 130, 22, "#3A8A68"); _rr(ctx, 80, -150, 70, 130, 22, "#2C7054")        # bracos
    _rr(ctx, -112, -120, 224, 70, 18, "#46A07F"); poli(ctx, [(0, -120), (112, -120), (112, -64), (0, -50)], "#388F6E", alpha=0.7)  # almofada do assento
    for x in (-124, 124):                                                                         # pes
        _rr(ctx, x - 9, -22, 18, 26, 4, "#6F4524")
    ctx.set_source_rgba(1, 1, 1, 0.14); ctx.rectangle(-120, -284, 18, 150); ctx.fill()
    return {"corpo": (-160, -310, 320, 330)}


def desenha_mesa_centro(ctx, st, t, pal, seed):
    """Mesinha de centro de madeira (440 x 190): tampo com papel de presente amassado; apoio em y=0 (o tampo fica em y=-130)."""
    ctx.save(); ctx.scale(1, 0.30); _el(ctx, 8, 0, 250, 80, "#0A0820", 0.30); ctx.restore()
    for x in (-190, 170):                                                                         # pernas
        _rr(ctx, x, -126, 22, 126, 5, "#7A4A2A")
    _rr(ctx, -230, -150, 460, 38, 10, "#9C6A3E"); _rr(ctx, 0, -150, 230, 38, 10, "#85582F")       # tampo
    ctx.set_source_rgba(1, 1, 1, 0.16); ctx.rectangle(-220, -148, 440, 6); ctx.fill()
    for (x, y, r, c) in ((-150, -166, 22, "#C0362C"), (-118, -160, 16, "#2F6F5E"), (150, -164, 20, "#E9B872")):  # bolas de papel amassado
        _el(ctx, x, y, r, r * 0.8, c); _el(ctx, x - r * 0.3, y - r * 0.3, r * 0.35, r * 0.25, "#FFFFFF", 0.35)
    return {"corpo": (-240, -190, 480, 190)}


def desenha_caneca_best(ctx, st, t, pal, seed):
    """Caneca 'BEST AUNT' (120 x 120) com vapor; origem = centro da base."""
    _rr(ctx, -52, -110, 104, 110, 16, "#F6EBD0"); _rr(ctx, 6, -110, 46, 110, 16, "#E2D1A6")
    ctx.set_source_rgb(*_rgb("#E2D1A6")); ctx.set_line_width(14); ctx.move_to(52, -84); ctx.curve_to(96, -90, 96, -30, 50, -28); ctx.stroke()
    _el(ctx, 0, -108, 50, 11, "#7A4A2E")
    _texto(ctx, "BEST", 0, -66, 24, "#8E2C3A", peso=1); _texto(ctx, "AUNT", 0, -36, 24, "#8E2C3A", peso=1)
    for k in range(3):
        ph = (t * 0.7 + k * 0.33) % 1
        ctx.move_to(-14 + k * 14, -122 - ph * 60); ctx.curve_to(-26 + k * 14, -146 - ph * 60, 0 + k * 14, -160 - ph * 60, -10 + k * 14, -184 - ph * 60)
        ctx.set_source_rgba(1, 1, 1, 0.5 * (1 - ph)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    return {"corpo": (-56, -190, 150, 190)}


OBJETOS_NOVOS = {k[8:]: v for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA_NOVOS = {"vela_pote": (0, 0), "etiqueta_presente": (0, 0), "envelope_cash": (0, 0), "poltrona_lofi": (0, 20), "mesa_centro": (0, 0), "caneca_best": (0, 0)}
