"""Adereços de AQUARELA do M de 15/12 (lista de Natal 'delulu' x regra dos 4 presentes), no lugar `cozinha_inverno` (aquarela_lugares.py):
geladeira_aq (base, centro; 230 x 560), lista_aq (modos longa | rolo | aberta | dobrada | detalhe), caixas4_aq (4 caixinhas embrulhadas, base centro) e guardanapo_aq (centro).
Sem logo de marca: celular e bonecas são rabiscos genéricos. Origem: ver a docstring de cada desenho."""
import math
import cairo
from estilos.comum import hexc
from estilos.aquarela import _espalha
from estilos import aquarela_lugares as LA
from estilos.aquarela_lugares import lav, ret, traco, contorno, _elipse, _sombra, _texto

PAPEL, LINHA = "#FFF8E6", "#9FB6D8"
LETRA = "#2F3E6B"


def _c01(v, d=0.0):
    try:
        return max(0.0, min(1.0, float(v)))
    except (TypeError, ValueError):
        return d


def desenha_geladeira_aq(ctx, st, t, pal, seed):
    """Geladeira creme com ímãs e um desenho de criança (origem: chão, centro; 230 x 560)."""
    k = _espalha(t, 0.0, 0.5); _sombra(ctx, 0, -2, 150, 16, 0.3)
    corpo = ret(-115, -560, 115, 0)
    lav(ctx, corpo, "#F1E6CC", seed + 1, 0.99, k, amp=1.6, borda=1); contorno(ctx, corpo, 5, seed + 2)
    traco(ctx, [(-115, -360), (115, -360)], 4.4, seed + 3, 0.9, False)
    for y0, y1 in ((-520, -400), (-330, -250)):
        traco(ctx, [(88, y0), (88, y1)], 7, seed + 4 + y0, 0.9, False)
    for i, (x, y, c) in enumerate(((-70, -500, "#D6342C"), (-20, -470, "#3F8F52"), (60, -510, "#E0A526"))):
        _elipse(ctx, x, y, 11, 11, c, 1); ctx.set_source_rgba(0.17, 0.16, 0.22, 0.9); ctx.set_line_width(2.4); ctx.arc(x, y, 11, 0, math.tau); ctx.stroke()
    d = ret(-62, -490, 22, -405)                                       # desenho de criança preso por ímã
    lav(ctx, d, "#FFFDF4", seed + 9, 0.99, k, amp=1, borda=1, grao=False); contorno(ctx, d, 3, seed + 10)
    traco(ctx, [(-50, -430), (-30, -460), (-10, -430), (-50, -430)], 3, seed + 11, 0.8, False)
    return {"corpo": (-118, -564, 118, 0)}


def _linhas(ctx, x0, x1, ys, seed, a=0.9, lw=2.6, cor=LETRA):
    """Garatujas de letra de criança: ondinhas curtas de tamanho variável."""
    for j, y in enumerate(ys):
        x = x0
        while x < x1 - 14:
            w = 18 + ((j * 7 + int(x)) % 5) * 7
            w = min(w, x1 - x)
            ctx.set_source_rgba(*hexc(cor), a); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(x, y); ctx.curve_to(x + w * 0.3, y - 6, x + w * 0.6, y + 5, x + w, y - 1); ctx.stroke()
            x += w + 9


def _bonequinha(ctx, x, y, s, seed, cor="#E58A7E"):
    ctx.set_source_rgba(*hexc(LETRA), 0.95); ctx.set_line_width(2.4 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(x, y - 17 * s, 5.5 * s, 0, math.tau); ctx.stroke()
    ctx.move_to(x, y - 11 * s); ctx.line_to(x - 7 * s, y + 8 * s); ctx.line_to(x + 7 * s, y + 8 * s); ctx.close_path(); ctx.stroke()
    ctx.move_to(x - 4 * s, y + 8 * s); ctx.line_to(x - 4 * s, y + 17 * s); ctx.move_to(x + 4 * s, y + 8 * s); ctx.line_to(x + 4 * s, y + 17 * s); ctx.stroke()
    _elipse(ctx, x, y - 17 * s, 4.2 * s, 4.2 * s, cor, 0.7)


def _marca(ctx, x0, y0, x1, y1, a):
    """Marca-texto amarelo (translúcido) sobre uma linha."""
    if a > 0.02:
        ctx.set_source_rgba(1.0, 0.86, 0.2, 0.55 * a); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.fill()


def desenha_lista_aq(ctx, st, t, pal, seed):
    """Lista de Natal em folha pautada com letra de criança. `modo`:
    - "longa" (origem: a quina do tampo da mesa): sobra do tampo, cai pela lateral e corre pelo chão ate a geladeira; `desenrola` 0..1 (comprimento no chao),
      `queda` px da lateral (pe-direito da mesa), `livro` 0..1 (a ultima linha 'a book?' acende), `comprimento` px no chao.
    - "rolo" (origem: base, centro): a lista enrolada em tubo deitado (80 x 60).
    - "aberta" (origem: base, centro; 300 x 70): folha aberta sobre o tampo; `circulo` 0..1 circula a linha do celular a caneta.
    - "dobrada" (origem: base, centro; 120 x 56): folha dobrada em quatro.
    - "detalhe" (origem: centro; 620 x 760): a lista em close, com `celular`, `perfume` (0..1) e `bonecas` (0..11) rabiscados e marcados com marca-texto."""
    modo = st.get("modo", "longa"); k = _espalha(t, 0.0, 0.5)
    if modo == "rolo":
        _sombra(ctx, 0, -2, 60, 8, 0.3)
        r = ret(-46, -52, 46, -4)
        lav(ctx, r, PAPEL, seed + 1, 0.99, k, amp=1.2, borda=1, grao=False); contorno(ctx, r, 3.6, seed + 2)
        _elipse(ctx, 46, -28, 14, 24, "#EFE2BE", 1); ctx.set_source_rgba(0.17, 0.16, 0.22, 0.9); ctx.set_line_width(3)
        ctx.save(); ctx.translate(46, -28); ctx.scale(14, 24); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore(); ctx.stroke()
        _linhas(ctx, -38, 30, (-38, -22, -12), seed, 0.5, 2)
        return {"corpo": (-52, -56, 62, 0)}
    if modo == "dobrada":
        _sombra(ctx, 0, -2, 64, 8, 0.3)
        r = ret(-56, -52, 56, -4)
        lav(ctx, r, PAPEL, seed + 1, 0.99, k, amp=1.2, borda=1, grao=False); contorno(ctx, r, 3.8, seed + 2)
        traco(ctx, [(0, -52), (0, -4)], 2.4, seed + 3, 0.7, False); traco(ctx, [(-56, -28), (56, -28)], 2.4, seed + 4, 0.7, False)
        _linhas(ctx, -48, -6, (-40, -16), seed, 0.6, 2)
        return {"corpo": (-60, -56, 60, 0)}
    if modo == "aberta":
        _sombra(ctx, 0, -2, 170, 10, 0.28)
        p = [(-150, -8), (150, -8), (170, -66), (-130, -66)]
        lav(ctx, p, PAPEL, seed + 1, 0.99, k, amp=1.2, borda=1, grao=False); contorno(ctx, p, 3.8, seed + 2)
        for i, y in enumerate((-52, -40, -28, -16)):
            traco(ctx, [(-140 + (-52 - y) * -0.5, y), (160 + (y + 8) * -0.5, y)], 1.8, seed + 5 + i, 0.5, False)
        _linhas(ctx, -110, 120, (-54, -42, -30, -18), seed, 0.8, 2.4)
        c = _c01(st.get("circulo"))
        if c > 0.02:
            ctx.set_source_rgba(*hexc("#D6342C"), 0.95); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.save(); ctx.translate(-30, -54); ctx.scale(70, 15); ctx.arc(0, 0, 1, -1.2, -1.2 + math.tau * c); ctx.restore(); ctx.stroke()
        return {"corpo": (-150, -70, 172, 0)}
    if modo == "detalhe":
        folha = [(-300, -370), (300, -380), (310, 370), (-295, 380)]
        _sombra(ctx, 0, 380, 330, 26, 0.3)
        lav(ctx, folha, PAPEL, seed + 1, 0.99, k, amp=2.4, borda=1, grao=False); contorno(ctx, folha, 5, seed + 2)
        for i in range(12):
            y = -318 + i * 58
            traco(ctx, [(-290, y), (300, y - 3)], 2.0, seed + 5 + i, 0.5, False)
        traco(ctx, [(-236, -372), (-236, 376)], 2.4, seed + 30, 0.45, False)
        _texto(ctx, "MY LIST", -20, -338, 40, LETRA, 0.95)
        cel, per, nb = _c01(st.get("celular")), _c01(st.get("perfume")), max(0, min(11, int(st.get("bonecas", 0))))
        _linhas(ctx, -210, 250, (-290,), seed + 40, 0.8)
        # celular genérico
        _marca(ctx, -226, -262 + 4, 270, -196, cel)
        if cel > 0.02:
            ctx.set_source_rgba(*hexc(LETRA), 0.95); ctx.set_line_width(4)
            ctx.rectangle(-180, -258, 56, 56); ctx.stroke(); _elipse(ctx, -152, -216, 5, 5, LETRA, 0.9)
            _texto(ctx, "1  PHONE", 80, -222, 34, LETRA, 0.95)
        _linhas(ctx, -210, 250, (-170,), seed + 41, 0.7)
        # perfume
        _marca(ctx, -226, -150 - 4, 270, -84, per)
        if per > 0.02:
            ctx.set_source_rgba(*hexc(LETRA), 0.95); ctx.set_line_width(4)
            ctx.rectangle(-176, -118, 44, 34); ctx.stroke(); ctx.rectangle(-162, -134, 16, 16); ctx.stroke()
            _elipse(ctx, -154, -100, 8, 8, "#E58A7E", 0.7)
            _texto(ctx, "1  PERFUME", 80, -108, 34, LETRA, 0.95)
        _linhas(ctx, -210, 250, (-50,), seed + 42, 0.7)
        # bonecas
        _marca(ctx, -226, -30, 270, 200, _c01(nb / 4.0))
        for i in range(nb):
            x = -190 + (i % 6) * 82; y = 50 + (i // 6) * 100
            _bonequinha(ctx, x, y, 1.15, seed + i, ["#E58A7E", "#9CCBE8", "#F2C14E"][i % 3])
        if nb:
            _texto(ctx, "11 DOLLS" if nb >= 11 else "DOLLS", 40, 250, 36, LETRA, 0.95)
        _linhas(ctx, -210, 250, (310,), seed + 43, 0.7)
        return {"corpo": (-310, -380, 312, 382)}
    # longa
    L = float(st.get("comprimento", 380)) * _c01(st.get("desenrola", 1.0), 1.0)
    D = float(st.get("queda", 196))
    # sobra no tampo (a mae segura o topo)
    tampo = [(-170, -6), (0, -6), (0, 6), (-170, 6)]
    lav(ctx, [(-170, -10), (4, -10), (4, 4), (-176, 4)], PAPEL, seed + 1, 0.99, 1.0, amp=1, borda=1, grao=False)
    if L > 6:
        queda = [(-4, 0), (62, 0), (62, D), (-4, D)]
        lav(ctx, queda, PAPEL, seed + 3, 0.99, 1.0, amp=1.4, borda=1, grao=False); contorno(ctx, queda, 4, seed + 4)
        for i in range(1, 4):
            traco(ctx, [(0, D * i / 4.0), (60, D * i / 4.0 - 2)], 1.8, seed + 8 + i, 0.5, False)
        _linhas(ctx, 6, 56, (D * 0.25, D * 0.5, D * 0.75), seed, 0.75, 2.2)
        chao = [(-4, D), (62, D), (L + 62, D + 44), (L - 6, D + 44)]
        lav(ctx, chao, PAPEL, seed + 5, 0.99, 1.0, amp=1.4, borda=1, grao=False); contorno(ctx, chao, 4, seed + 6)
        for i in range(1, 5):
            xx = L * i / 5.0
            traco(ctx, [(xx, D + 2), (xx + 6, D + 42)], 1.8, seed + 20 + i, 0.4, False)
        _linhas(ctx, 40, L - 30, (D + 14, D + 28), seed + 3, 0.6, 2)
        # a ultima linha, minuscula: 'a book?' (detalhe de rever)
        lv = _c01(st.get("livro"))
        if lv > 0.02:
            _marca(ctx, L - 74, D + 24, L + 14, D + 40, lv)
        _texto(ctx, "a book?", L - 30, D + 36, 17, "#C0392B", 1.0)
    return {"corpo": (-176, -10, L + 66, D + 46)}


def desenha_caixas4_aq(ctx, st, t, pal, seed):
    """4 caixinhas embrulhadas lado a lado (origem: base, centro; ~380 x 90) com etiquetas. `n` 0..4 (cada caixa cai em seu tempo: n=1.5 mostra a 1a pousada e a 2a no ar),
    `tags` lista de 4 textos (padrão WANT NEED WEAR READ), `pulso` 0..1 destaca a caixa `foco`."""
    n = float(st.get("n", 4)); tags = st.get("tags") or ["WANT", "NEED", "WEAR", "READ"]
    cores = ("#D6342C", "#3F8F52", "#3F6FC8", "#E0A526")
    _sombra(ctx, 0, -1, 210, 12, 0.25)
    for i in range(4):
        f = max(0.0, min(1.0, n - i))
        if f <= 0.01:
            continue
        x = -150 + i * 100
        off = (1.0 - f) ** 2 * -260
        ctx.save(); ctx.translate(x, off)
        cx = ret(-42, -84, 42, 0)
        lav(ctx, cx, cores[i], seed + i * 7 + 1, 0.95, 1.0, amp=1.4, borda=1, grao=False); contorno(ctx, cx, 4, seed + i * 7 + 2)
        ctx.set_source_rgba(1, 0.96, 0.82, 0.95); ctx.rectangle(-7, -84, 14, 84); ctx.fill()
        ctx.rectangle(-42, -48, 84, 12); ctx.fill()
        traco(ctx, [(-7, -84), (-7, 0)], 2.2, seed + i * 7 + 3, 0.6, False); traco(ctx, [(7, -84), (7, 0)], 2.2, seed + i * 7 + 4, 0.6, False)
        traco(ctx, [(0, -84), (-20, -108), (-6, -112), (0, -84)], 3.4, seed + i * 7 + 5, 0.9, False)
        traco(ctx, [(0, -84), (20, -108), (6, -112), (0, -84)], 3.4, seed + i * 7 + 6, 0.9, False)
        et = ret(-36, -30, 36, -8)
        lav(ctx, et, "#FFF8E6", seed + i * 7 + 7, 0.99, 1.0, amp=0.8, borda=1, grao=False); contorno(ctx, et, 2.6, seed + i * 7 + 8)
        _texto(ctx, str(tags[i]), 0, -14, 15, LETRA, 1.0)
        ctx.restore()
    return {"corpo": (-196, -116, 196, 0)}


def desenha_guardanapo_aq(ctx, st, t, pal, seed):
    """Guardanapo com a conta rabiscada (origem: centro; 150 x 120). `escreve` 0..1 mostra as contas aparecendo."""
    k = _espalha(t, 0.0, 0.4); e = _c01(st.get("escreve", 1.0), 1.0)
    p = [(-72, -50), (66, -58), (76, 52), (-66, 60)]
    lav(ctx, p, "#FFFDF4", seed + 1, 0.99, k, amp=1.2, borda=1, grao=False); contorno(ctx, p, 3.6, seed + 2)
    n = int(round(e * 4))
    for i, s in enumerate(("800", "+160", "+220", "+850")[:n]):
        _texto(ctx, s, -8, -28 + i * 22, 20, LETRA, 0.95)
    if e > 0.99:
        traco(ctx, [(-50, 38), (46, 36)], 3, seed + 3, 0.9, False)
    return {"corpo": (-76, -60, 78, 62)}


OBJETOS = {k[8:]: LA._opaco(v) for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA = {k: (0, 0) for k in OBJETOS}
