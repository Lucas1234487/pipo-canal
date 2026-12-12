"""Lugares e objetos de AQUARELA do C de 13/12 (o solsticio nao tem o por do sol mais cedo): a saida do escritorio para a rua (saida_noite = noite fechada as 4:28 pm,
saida_rebobina = o ceu volta da noite ao entardecer em ~3,4 s, saida_dia = meio-dia de inverno), o skyline de Nova York ao entardecer (skyline_nyc: so ceu + rua; os predios
sao o objeto `skyline_aq`, para o sol passar ATRAS deles) e o quarto as 7 da manha (quarto_manha). Escolha: a PRIMEIRA palavra de cena["lugar"] antes dos ":".
Coordenadas de MUNDO 1080x1920. Rua: pes dos personagens ~y 1620; parede do escritorio a esquerda (x 0-290) e a direita (x 840-1080); vao da porta x 290-840.
Objetos: origem na BASE (BASE_SOMBRA) salvo calendario_dez, cartaz_aq, sol_aq, carimbo_dia, janela_quarto (centro)."""
import math
import cairo
from estilos.comum import hexc, mix, escurece
from estilo import path_suave
from estilos.aquarela import mancha, _espalha
from estilos import aquarela_lugares as LA
from estilos.aquarela_lugares import lav, ret, traco, contorno, respingos, _elipse, _texto, vapor

LUGARES = ("saida_noite", "saida_rebobina", "saida_dia", "skyline_nyc", "quarto_manha")
REBOBINA_S = 2.8          # duracao do ceu voltando no trecho T3 (6,61 a 9,49 s no timing real)


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else None


def _c01(v, d=0.0):
    try:
        return max(0.0, min(1.0, float(v)))
    except (TypeError, ValueError):
        return d


def _grad_ceu(ctx, y0, y1, topo, base, a=0.9):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *hexc(topo), a); g.add_color_stop_rgba(1, *hexc(base), a)
    ctx.rectangle(30, y0, 1020, y1 - y0); ctx.set_source(g); ctx.fill()


def _ceu(ctx, f, k, estrelas=True):
    """f: 0 = noite fechada, 1 = entardecer laranja-lilas."""
    top = mix(hexc("#16204F"), hexc("#6A5FB0"), f); bas = mix(hexc("#33437F"), hexc("#F2A56E"), f)
    g = cairo.LinearGradient(0, 40, 0, 1060)
    g.add_color_stop_rgba(0, *top, 0.95); g.add_color_stop_rgba(1, *bas, 0.95)
    path_suave(ctx, LA._sub([(30, 40), (1050, 34), (1052, 1070), (26, 1076)]), True); ctx.set_source(g); ctx.fill()
    mancha(ctx, 540, 900, 520, 170, mix(hexc("#5568A8"), hexc("#FFD08A"), f), 3101, 0.5, k)
    mancha(ctx, 250, 520, 220, 60, mix(hexc("#2C3A78"), hexc("#E9A0B8"), f), 3102, 0.4, k)
    mancha(ctx, 820, 380, 200, 55, mix(hexc("#2C3A78"), hexc("#C58FD0"), f), 3103, 0.4, k)
    if estrelas and f < 0.7:
        for i in range(16):
            x = (i * 227 + 70) % 1000 + 40; y = (i * 131) % 520 + 90
            a = 0.8 * (1 - f / 0.7)
            ctx.set_source_rgba(1, 0.97, 0.8, a); ctx.set_line_width(3); ctx.move_to(x - 8, y); ctx.line_to(x + 8, y); ctx.move_to(x, y - 8); ctx.line_to(x, y + 8); ctx.stroke()


def _predios(ctx, f, k, dia=False):
    """Fileira de predios baixos ao longe (y 760-1100), com janelas acesas conforme a luz."""
    cores = ("#7C86B8", "#9A86B0", "#6F7CAE", "#8E8CC0", "#A08AA8")
    for i, (x, w, h) in enumerate(((30, 150, 250), (190, 130, 360), (330, 170, 280), (510, 120, 400), (640, 190, 300), (840, 140, 350), (990, 90, 260))):
        c = mix(hexc(cores[i % 5]), hexc("#D9B7A8" if not dia else "#B8C8D8"), 0.5 * f + (0.35 if dia else 0))
        lav(ctx, ret(x, 1100 - h, x + w, 1100), c, 3120 + i, 0.8, k, amp=3)
        cont(ctx, ret(x, 1100 - h, x + w, 1100), 4, 3140 + i, 0.8)
        for j in range(int(h // 70)):
            for q in range(int(w // 50)):
                acesa = (i * 7 + j * 3 + q * 5) % 3 != 0
                if not dia and acesa:
                    _elipse(ctx, x + 22 + q * 44, 1100 - h + 34 + j * 66, 9, 12, "#FFD66B", 0.9 - 0.45 * f)
                else:
                    ctx.set_source_rgba(*NANQ, 0.35); ctx.rectangle(x + 14 + q * 44, 1100 - h + 22 + j * 66, 16, 24); ctx.stroke()


NANQ = LA.NANQ


def cont(ctx, pts, lw=4.2, seed=1, alpha=0.9):
    """contorno() com o poligono subdividido: a curva suave nao estoura nos cantos de retangulos grandes."""
    LA.contorno(ctx, LA._sub(pts, 40), lw, seed, alpha)


def _poste_luz(ctx, x, base, f, seed, k):
    traco(ctx, [(x, base), (x - 2, base - 360)], 7, seed, 0.85, False)
    traco(ctx, [(x - 2, base - 360), (x + 40, base - 380)], 6, seed + 1, 0.85, False)
    ac = 1.0 - 0.8 * f
    mancha(ctx, x + 46, base - 372, 90 + 40 * ac, 90 + 40 * ac, "#FFE08A", seed + 2, 0.45 * ac + 0.1, k, grao=False)
    _elipse(ctx, x + 46, base - 372, 18, 12, "#FFF1B0", 0.95)


def _rua(ctx, f, k, dia=False):
    """Calcada (y 1100-1720) e rua (1720+): o vao da porta fica em x 290-840."""
    lav(ctx, [(26, 1100), (1054, 1096), (1056, 1760), (24, 1766)], mix(hexc("#BDB9C8"), hexc("#E0D6CC"), 0.6 * f + (0.5 if dia else 0)), 3200, 0.85, k, amp=6, grad=0.25)
    for i in range(1, 6):
        traco(ctx, [(540 + (i - 3) * 190, 1104), (540 + (i - 3) * 300, 1760)], 2.6, 3210 + i, 0.3, True)
    for j in (1300, 1480):
        traco(ctx, [(26, j), (540, j + 2), (1054, j)], 2.6, 3220 + j, 0.3, True)
    lav(ctx, ret(22, 1766, 1058, 1800), "#8F8CA0", 3230, 0.9, k, amp=3); traco(ctx, [(22, 1766), (1058, 1764)], 5, 3231)
    lav(ctx, [(20, 1800), (1060, 1800), (1062, 1910), (18, 1912)], mix(hexc("#4A4F72"), hexc("#8F94A6"), 0.5 * f + (0.5 if dia else 0)), 3232, 0.85, k, amp=8)


def _moldura_porta(ctx, k, f):
    """Parede do escritorio dos dois lados do vao e batentes (primeiro plano da composicao)."""
    cor = mix(hexc("#B7A89A"), hexc("#E8D9C4"), 0.6)
    for i, (x0, x1) in enumerate(((0, 290), (790, 1080))):
        lav(ctx, [(x0 - 4, 30), (x1 + 4, 30), (x1 + 4, 1800), (x0 - 4, 1800)], cor, 3300 + i, 0.97, k, amp=3, borda=0.4, grad=0.15)
        mancha(ctx, (x0 + x1) / 2, 1000, 120, 700, "#F4D9A0", 3302 + i, 0.25, k, grao=False)       # luz quente de dentro
    for x in (290, 790):
        traco(ctx, [(x, 40), (x + 2, 1800)], 9, 3310 + x, 0.9, False)
        traco(ctx, [(x + (10 if x == 290 else -10), 40), (x + (10 if x == 290 else -10), 1796)], 4, 3311 + x, 0.5, False)
    traco(ctx, [(290, 40), (840, 36)], 9, 3320, 0.9, False)
    lav(ctx, ret(0, 1790, 1080, 1830), "#8F7C6A", 3321, 0.8, k, amp=3, borda=0.5)             # soleira
    lav(ctx, [(300, 1790), (830, 1790), (850, 1830), (280, 1830)], "#6F6A7E", 3322, 0.7, k, amp=2)  # tapete de entrada


def saida(ctx, t, cena, fase):
    k = _espalha(t, 0.0, 1.2)
    A_ = LA.A
    A_._papel(ctx)
    if fase == "noite":
        f, dia = 0.0, False
    elif fase == "dia":
        f, dia = 1.0, True
    else:
        u = min(1.0, max(0.0, t / REBOBINA_S)); f, dia = u * u * (3 - 2 * u), False
    if dia:
        _grad_ceu(ctx, 40, 1070, "#8EC5EE", "#E4F1F6")
        mancha(ctx, 700, 330, 150, 150, "#FFF3B8", 3105, 0.8, k, grao=False)
        mancha(ctx, 280, 480, 200, 55, "#FFFFFF", 3106, 0.6, k, grao=False)
    else:
        _ceu(ctx, f, k)
    _predios(ctx, f, k, dia)
    for i, x in enumerate((420, 700)):
        _poste_luz(ctx, x, 1130, f if not dia else 1.0, 3400 + i * 5, k)
    _rua(ctx, f, k, dia)
    _moldura_porta(ctx, k, f)
    respingos(ctx, 3500, 12, (320, 60, 820, 700), ["#B9A3E0", "#F2A7B8", "#9CCBE8"])


def skyline_nyc(ctx, t, cena):
    """So ceu de entardecer + rua. Os predios e o sol sao objetos (skyline_aq e sol_aq) para o sol cair ATRAS deles."""
    k = _espalha(t, 0.0, 1.2)
    LA.A._papel(ctx)
    g = cairo.LinearGradient(0, 40, 0, 1260)
    g.add_color_stop_rgba(0, *hexc("#7566B8"), 0.95); g.add_color_stop_rgba(0.55, *hexc("#E996A8"), 0.95); g.add_color_stop_rgba(1, *hexc("#FFC47A"), 0.95)
    path_suave(ctx, LA._sub([(30, 40), (1050, 34), (1052, 1270), (26, 1276)]), True); ctx.set_source(g); ctx.fill()
    mancha(ctx, 250, 520, 230, 55, "#F4B6C6", 3601, 0.45, k); mancha(ctx, 820, 700, 250, 60, "#FFD79A", 3602, 0.45, k)
    mancha(ctx, 540, 1150, 520, 120, "#FFE0A0", 3603, 0.5, k)
    lav(ctx, [(26, 1250), (1054, 1246), (1056, 1760), (24, 1766)], "#BDB5C4", 3610, 0.85, k, amp=6, grad=0.25)
    for i in range(1, 6):
        traco(ctx, [(540 + (i - 3) * 190, 1254), (540 + (i - 3) * 300, 1760)], 2.6, 3620 + i, 0.3, True)
    lav(ctx, ret(22, 1766, 1058, 1800), "#8F8CA0", 3630, 0.9, k, amp=3); traco(ctx, [(22, 1766), (1058, 1764)], 5, 3631)
    lav(ctx, [(20, 1800), (1060, 1800), (1062, 1910), (18, 1912)], "#6C6D8C", 3632, 0.85, k, amp=8)
    respingos(ctx, 3640, 12, (40, 60, 1040, 800), ["#B9A3E0", "#F2A7B8", "#FFD79A"])


def quarto_manha(ctx, t, cena):
    """Quarto as 7 da manha, janela ainda noite: parede lilas-escura, piso de madeira, abajur desligado."""
    k = _espalha(t, 0.0, 1.2)
    LA.A._papel(ctx)
    lav(ctx, [(30, 40), (1050, 34), (1052, 1330), (26, 1336)], "#8F8CBF", 3701, 0.85, k, amp=8, grad=0.28)
    mancha(ctx, 300, 700, 300, 380, "#A59FD0", 3702, 0.4, k)
    lav(ctx, [(26, 1330), (1054, 1326), (1056, 1908), (24, 1912)], "#B98E6E", 3703, 0.85, k, amp=8, grad=0.28)
    for i in range(1, 8):
        y = 1340 + 570 * (i / 8.0) ** 1.4; traco(ctx, [(26, y), (540, y + 3), (1054, y)], 2.8, 3710 + i, 0.35, True)
    lav(ctx, ret(26, 1318, 1054, 1352), "#6F5A5A", 3720, 0.6, k, borda=0.3, amp=2)                 # rodape
    traco(ctx, [(26, 1330), (540, 1326), (1054, 1330)], 5, 3721)
    # abajur desligado no canto direito (apagado, cinza)
    traco(ctx, [(930, 1330), (930, 1130)], 6, 3730, 0.8, False)
    lav(ctx, [(880, 1130), (980, 1130), (1000, 1010), (860, 1010)], "#9A96B0", 3731, 0.8, k, amp=2, borda=0.8)
    cont(ctx, [(880, 1130), (980, 1130), (1000, 1010), (860, 1010)], 4, 3732)
    respingos(ctx, 3740, 10, (40, 60, 1040, 1100), ["#C0B3E6", "#9CCBE8", "#F2A7B8"])


FUNDOS = {"saida_noite": lambda ctx, t, c: saida(ctx, t, c, "noite"), "saida_rebobina": lambda ctx, t, c: saida(ctx, t, c, "rebobina"),
          "saida_dia": lambda ctx, t, c: saida(ctx, t, c, "dia"), "skyline_nyc": skyline_nyc, "quarto_manha": quarto_manha}


def frente(ctx, t, cena):
    tg = tipo((cena or {}).get("lugar"))
    if not tg:
        return False
    k = _espalha(t, 0.3, 1.0)
    mancha(ctx, 150, 1885, 280, 60, "#6C6D8C", 3800, 0.5, k, grao=False); mancha(ctx, 920, 1890, 260, 55, "#6C6D8C", 3801, 0.5, k, grao=False)
    respingos(ctx, 3802, 6, (20, 1840, 1060, 1900), ["#4A4F72", "#9CA0B8"])
    return True


# ====================================================================== OBJETOS
def desenha_calendario_dez(ctx, st, t, pal, seed):
    """Calendario de parede de DEZEMBRO (centro; 220 x 270). O 8 vem circulado em vermelho; `foco` (8..21, 0 = sem) e um anel de nanquim que desliza
    (o feixe da lanterna); `lua` 0..1 e o rabisco de lua ao lado do 21."""
    k = _espalha(t, 0.0, 0.6)
    lav(ctx, ret(-110, -135, 110, 135), "#FFFDF6", seed + 1, 0.98, k, borda=1, amp=2, grao=False)
    lav(ctx, ret(-110, -135, 110, -80), "#D95A4F", seed + 2, 0.97, k, borda=1, amp=2, grao=False)
    cont(ctx, ret(-110, -135, 110, 135), 5, seed + 3)
    _texto(ctx, str(st.get("mes", "DEC")), 0, -92, 40, "#FFFFFF")
    pos = {}
    for d in range(1, 32):
        i = d - 1 + 1                     # dezembro comeca numa terca (grade de 7 colunas)
        col, lin = i % 7, i // 7
        x, y = -84 + col * 28, -48 + lin * 30
        pos[d] = (x, y)
        _texto(ctx, str(d), x, y + 7, 17, "#4A4660", 0.85)
    x8, y8 = pos[8]
    ctx.save(); ctx.translate(x8, y8); ctx.scale(17, 15); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore()
    ctx.set_source_rgba(0.85, 0.15, 0.12, 0.95); ctx.set_line_width(5); ctx.stroke()
    fo = float(st.get("foco", 0.0))
    if fo >= 1:
        a = max(8.0, min(21.0, fo)); d0 = int(math.floor(a)); d1 = min(31, d0 + 1); u = a - d0
        px = pos[d0][0] + (pos[d1][0] - pos[d0][0]) * u; py = pos[d0][1] + (pos[d1][1] - pos[d0][1]) * u
        mancha(ctx, px, py, 26, 22, "#FFE27A", seed + 5, 0.7, 1.0, grao=False)
        ctx.save(); ctx.translate(px, py); ctx.scale(19, 16); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore()
        ctx.set_source_rgba(*NANQ, 0.9); ctx.set_line_width(3.5); ctx.stroke()
    lu = _c01(st.get("lua", 0.0))
    if lu > 0.02:
        x21, y21 = pos[21]
        ctx.save(); ctx.translate(x21 + 2, y21 + 38); ctx.scale(lu, lu)
        ctx.arc(0, 0, 14, 0.5, 5.8); ctx.arc_negative(7, -3, 11, 5.5, 0.7); ctx.close_path()
        ctx.set_source_rgba(0.98, 0.84, 0.35, 0.95); ctx.fill_preserve(); ctx.set_source_rgba(*NANQ, 0.9); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
    for x in (-60, 60):
        _elipse(ctx, x, -135, 8, 8, "#6B6A86", 1)
    return {"corpo": (-110, -142, 110, 135)}


def _tam_cabe(ctx, s, larg, maxi):
    """Maior corpo de fonte (ate `maxi`) em que a linha `s` cabe em `larg` px."""
    ctx.save(); ctx.select_font_face("Fredoka", 0, 1); ctx.set_font_size(100)
    w = ctx.text_extents(s).x_advance; ctx.restore()
    return max(12, min(maxi, int(100 * larg / max(w, 1))))


def desenha_cartaz_aq(ctx, st, t, pal, seed):
    """Cartaz de papel preso na parede (centro; 230 x 300): `texto` = frase do mito (en/pt). `rasga` 0..1: o cartaz se parte em duas metades que caem."""
    k = _espalha(t, 0.0, 0.6); r = _c01(st.get("rasga", 0.0))
    txt = str(st.get("texto", "SOLSTICE = DARKEST EVENING"))
    linhas = [txt.replace(" = ", " =\n").split("\n")[0], txt.replace(" = ", " =\n").split("\n")[1]] if " = " in txt else [txt]   # 2 linhas: "SOLSTICE =" / "DARKEST EVENING"
    if r < 0.02:
        pts = ret(-115, -150, 115, 150)
        lav(ctx, pts, "#F5E6B8", seed + 1, 0.98, k, borda=1, amp=2, grao=False); cont(ctx, pts, 5, seed + 2)
        for i, ln in enumerate(linhas):
            _texto(ctx, ln, 0, -30 + i * 60, _tam_cabe(ctx, ln, 190, 44), "#4A2B2B")
        _elipse(ctx, 0, -138, 9, 9, "#D95A4F")
        ctx.set_source_rgba(0.85, 0.2, 0.15, 0.9); ctx.set_line_width(7); ctx.move_to(-70, 108); ctx.line_to(70, 70); ctx.stroke()
    else:
        for s in (-1, 1):                                                     # duas metades abrindo e caindo
            ctx.save(); ctx.translate(s * (14 + 70 * r), 140 * r * r); ctx.rotate(s * 0.55 * r)
            pts = [(-115 if s < 0 else 0, -150), (0 if s < 0 else 115, -150), (6 if s < 0 else 115, 150), (-115 if s < 0 else -6, 150)]
            if s < 0:
                pts = [(-115, -150), (4, -150 + 12), (-6, 0), (8, 150), (-115, 150)]
            else:
                pts = [(4, -138), (115, -150), (115, 150), (8, 150), (-6, 0)]
            lav(ctx, pts, "#F5E6B8", seed + 3 + s, 0.98, 1.0, borda=1, amp=1.5, grao=False); cont(ctx, pts, 5, seed + 5 + s)
            _texto(ctx, linhas[0] if s < 0 else linhas[-1], s * 10, -30 if s < 0 else 30, min(_tam_cabe(ctx, linhas[0] if s < 0 else linhas[-1], 190, 44), 30), "#4A2B2B", 0.9)
            ctx.restore()
    return {"corpo": (-115, -150, 115, 150)}


def desenha_xicara_aq(ctx, st, t, pal, seed):
    """Copo de cafe fumegando (origem: base; 70 x 100)."""
    k = _espalha(t, 0.0, 0.5)
    pts = [(-30, -100), (30, -100), (24, 0), (-24, 0)]
    lav(ctx, pts, "#F2F0E6", seed + 1, 0.98, k, amp=1.5, borda=1, grao=False); cont(ctx, pts, 4, seed + 2)
    lav(ctx, [(-28, -78), (28, -78), (26, -40), (-26, -40)], "#B8643E", seed + 3, 0.95, k, amp=1, borda=0.6, grao=False)
    lav(ctx, ret(-34, -112, 34, -98), "#6B4A38", seed + 4, 0.95, k, amp=1, borda=0.8, grao=False)
    vapor(ctx, 0, -118, t, seed, n=3, alt=90, a=0.7)
    return {"corpo": (-34, -210, 34, 0)}


def desenha_relogio_poste(ctx, st, t, pal, seed):
    """Relogio de rua num poste (origem: base; 150 x 520): `hora` decimal (4.467 = 4:28). O ponteiro dos minutos corre ate o valor."""
    k = _espalha(t, 0.0, 0.6); hr = float(st.get("hora", 4.467)) % 12; mi = (hr % 1) * 60
    traco(ctx, [(0, 0), (0, -380)], 11, seed + 1, 0.9, False)
    lav(ctx, ret(-26, -30, 26, 0), "#59607C", seed + 2, 0.9, k, amp=1.5, borda=0.8, grao=False)
    ctx.save(); ctx.translate(0, -460)
    mancha(ctx, 0, 0, 82, 82, "#F7F2E4", seed + 3, 0.98, k, grao=False)
    ctx.set_source_rgba(*NANQ, 0.95); ctx.set_line_width(8); ctx.arc(0, 0, 80, 0, math.tau); ctx.stroke()
    for i in range(12):
        a = i * math.tau / 12; ctx.move_to(math.sin(a) * 62, -math.cos(a) * 62); ctx.line_to(math.sin(a) * 72, -math.cos(a) * 72); ctx.set_line_width(5); ctx.stroke()
    ah, am = (hr + mi / 60) * math.tau / 12, mi * math.tau / 60
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(0, 0); ctx.line_to(math.sin(ah) * 40, -math.cos(ah) * 40); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(math.sin(am) * 62, -math.cos(am) * 62); ctx.set_line_width(6); ctx.stroke()
    _elipse(ctx, 0, 0, 8, 8, "#B8433E")
    ctx.restore()
    return {"corpo": (-85, -545, 85, 0)}


def desenha_sol_aq(ctx, st, t, pal, seed):
    """Sol de aquarela (centro; ~260 de diametro com halo). `corda` 1 = corda ate o ponto (`alvo_dx`, `alvo_dy`) em px de mundo, relativo ao centro do sol."""
    k = _espalha(t, 0.0, 0.8)
    mancha(ctx, 0, 0, 190, 190, "#FFD27A", seed + 1, 0.4, k, grao=False)
    mancha(ctx, 0, 0, 110, 110, "#FFB347", seed + 2, 0.9, k, grao=False)
    mancha(ctx, -18, -20, 50, 50, "#FFE9A8", seed + 3, 0.8, k, grao=False)
    if float(st.get("corda", 0.0)) > 0.5:
        dx, dy = float(st.get("alvo_dx", 0.0)), float(st.get("alvo_dy", 300.0))
        ctx.set_source_rgba(0.45, 0.3, 0.2, 0.95); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(0, 100); ctx.curve_to(dx * 0.1, 100 + dy * 0.4, dx * 0.9, 100 + dy * 0.6, dx, dy); ctx.stroke()
    return {"corpo": (-130, -130, 130, 130)}


def desenha_skyline_aq(ctx, st, t, pal, seed):
    """Skyline de Nova York ao entardecer (origem: base, centro; 1300 de largura, ~720 de altura), em silhueta de aquarela com janelas acesas.
    Tem o Empire State (agulha) e o recorte de dois predios em degrau."""
    k = _espalha(t, 0.0, 0.8)
    pr = (("#6F6AA8", -650, 120, 300), ("#7D6FA6", -520, 110, 420), ("#6A6AA2", -420, 150, 330), ("#7A6CA0", -280, 100, 480), ("#6F6AA8", -190, 130, 380),
          ("#76689F", 190, 130, 440), ("#6C6AA6", 300, 120, 340), ("#7D6FA6", 400, 150, 500), ("#6A6AA2", 540, 110, 360))
    for i, (c, x, w, h) in enumerate(pr):
        lav(ctx, ret(x, -h, x + w, 0), c, seed + 10 + i, 0.92, k, amp=2, borda=0.8)
        cont(ctx, ret(x, -h, x + w, 0), 4, seed + 30 + i, 0.8)
        for j in range(int(h // 64)):
            for q in range(int(w // 42)):
                if (i + j * 3 + q * 2) % 3:
                    _elipse(ctx, x + 22 + q * 40, -h + 34 + j * 60, 7, 10, "#FFD66B", 0.8)
    # Empire State: base larga, degraus e agulha
    esb = [(-90, 0), (-90, -380), (-70, -380), (-70, -520), (-48, -520), (-48, -620), (-28, -620), (-28, -700), (-8, -700), (-5, -800), (5, -800), (8, -700), (28, -700),
           (28, -620), (48, -620), (48, -520), (70, -520), (70, -380), (90, -380), (90, 0)]
    lav(ctx, esb, "#5C5896", seed + 60, 0.95, k, amp=1.5, borda=0.9); cont(ctx, esb, 4.5, seed + 61, 0.85)
    for j in range(12):
        _elipse(ctx, -34 + (j % 2) * 40, -60 - j * 38, 6, 9, "#FFD66B", 0.8)
    return {"corpo": (-650, -800, 650, 0)}


def desenha_carimbo_dia(ctx, st, t, pal, seed):
    """Carimbo redondo de dia do mes (centro; ~150): `dia` = texto (8, 10, 12)."""
    k = _espalha(t, 0.0, 0.3)
    ctx.set_source_rgba(0.72, 0.18, 0.2, 0.9); ctx.set_line_width(8); ctx.arc(0, 0, 62, 0, math.tau); ctx.stroke()
    ctx.set_line_width(3); ctx.arc(0, 0, 50, 0, math.tau); ctx.stroke()
    _texto(ctx, str(st.get("dia", "8")), 0, 20, 62, "#B02F33", 0.92)
    return {"corpo": (-70, -70, 70, 70)}


def desenha_janela_quarto(ctx, st, t, pal, seed):
    """Janela grande do quarto (centro; 440 x 600): ceu ainda noite as 7h (azul-marinho com estrelas), cortina aberta."""
    k = _espalha(t, 0.0, 0.6)
    lav(ctx, ret(-220, -300, 220, 300), "#1B2557", seed + 1, 0.97, k, borda=0.6, amp=2, grao=False)
    mancha(ctx, 0, 220, 200, 70, "#3A4A8C", seed + 2, 0.7, k, grao=False)
    for i in range(7):
        x = -170 + (i * 97) % 340; y = -250 + (i * 61) % 360
        ctx.set_source_rgba(1, 0.97, 0.8, 0.85); ctx.set_line_width(3); ctx.move_to(x - 7, y); ctx.line_to(x + 7, y); ctx.move_to(x, y - 7); ctx.line_to(x, y + 7); ctx.stroke()
    cont(ctx, ret(-220, -300, 220, 300), 7, seed + 3); traco(ctx, [(0, -300), (2, 300)], 5, seed + 4, 0.9, False); traco(ctx, [(-220, 0), (220, 2)], 5, seed + 5, 0.9, False)
    for s in (-1, 1):                                                          # cortinas
        lav(ctx, [(s * 220, -310), (s * 150, -310), (s * 130, 0), (s * 160, 310), (s * 235, 310)], "#C48FA8", seed + 6 + s, 0.92, k, amp=3, borda=0.9)
    lav(ctx, ret(-250, 300, 250, 332), "#E9DECB", seed + 9, 0.95, k, amp=2, borda=0.9)
    return {"corpo": (-250, -310, 250, 332)}


def desenha_cama_aq(ctx, st, t, pal, seed):
    """Cama de solteiro vista de frente (origem: base, centro; 560 x 330): cabeceira, colchao e travesseiro; o cobertor e o `cobertor_aq` por cima de quem dorme."""
    k = _espalha(t, 0.0, 0.6)
    lav(ctx, ret(-290, -330, 290, -120), "#8A5A44", seed + 1, 0.95, k, amp=2, borda=0.9); cont(ctx, ret(-290, -330, 290, -120), 5, seed + 2)
    lav(ctx, ret(-280, -170, 280, -30), "#F1ECF4", seed + 3, 0.97, k, amp=2, borda=0.9); cont(ctx, ret(-280, -170, 280, -30), 5, seed + 4)
    lav(ctx, ret(-280, -30, 280, 0), "#6F4A38", seed + 5, 0.95, k, amp=2, borda=0.9)
    lav(ctx, [(-200, -205), (-60, -205), (-50, -160), (-210, -160)], "#FFFFFF", seed + 6, 0.98, k, amp=2, borda=1); cont(ctx, [(-200, -205), (-60, -205), (-50, -160), (-210, -160)], 4, seed + 7)
    return {"corpo": (-290, -330, 290, 0)}


def desenha_cobertor_aq(ctx, st, t, pal, seed):
    """Cobertor por cima de quem dorme (origem: base, centro; 480 x 150), desenhado NA FRENTE da Dana deitada."""
    k = _espalha(t, 0.0, 0.6)
    pts = [(-230, 0), (-240, -100), (-130, -140), (60, -120), (220, -110), (240, 0)]
    lav(ctx, pts, "#E58A7E", seed + 1, 0.97, k, amp=2, borda=1); cont(ctx, pts, 5, seed + 2)
    for i in range(4):
        traco(ctx, [(-190 + i * 110, -20), (-170 + i * 110, -110)], 3, seed + 3 + i, 0.3, False)
    return {"corpo": (-240, -140, 240, 0)}


def desenha_despertador_aq(ctx, st, t, pal, seed):
    """Despertador (origem: base; 110 x 130) em cima da mesinha: tocando (`toca` 1 = treme e mostra sininhos)."""
    k = _espalha(t, 0.0, 0.5); tr = math.sin(t * 38) * 4 * float(st.get("toca", 0.0))
    ctx.save(); ctx.translate(tr, 0)
    mancha(ctx, 0, -62, 52, 52, "#F7F2E4", seed + 1, 0.98, k, grao=False)
    ctx.set_source_rgba(*NANQ, 0.95); ctx.set_line_width(6); ctx.arc(0, -62, 50, 0, math.tau); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(6)
    ctx.move_to(0, -62); ctx.line_to(0, -92); ctx.stroke(); ctx.move_to(0, -62); ctx.line_to(22, -50); ctx.stroke()
    _elipse(ctx, -34, -116, 17, 13, "#D95A4F"); _elipse(ctx, 34, -116, 17, 13, "#D95A4F")
    traco(ctx, [(-26, 0), (-36, 12)], 5, seed + 2, 0.9, False); traco(ctx, [(26, 0), (36, 12)], 5, seed + 3, 0.9, False)
    ctx.restore()
    if float(st.get("toca", 0.0)) > 0.5:
        for s in (-1, 1):
            for j in range(3):
                traco(ctx, [(s * (66 + j * 14), -88 - j * 12), (s * (80 + j * 14), -100 - j * 14)], 4, seed + 10 + j, 0.7, False)
    return {"corpo": (-70, -140, 70, 14)}


def desenha_mesinha_aq(ctx, st, t, pal, seed):
    """Mesinha de cabeceira (origem: base; 220 x 240)."""
    k = _espalha(t, 0.0, 0.5)
    lav(ctx, ret(-110, -240, 110, -215), "#9C6E50", seed + 1, 0.97, k, amp=1.5, borda=0.9)
    lav(ctx, ret(-96, -215, 96, 0), "#B98A68", seed + 2, 0.97, k, amp=2, borda=0.9); cont(ctx, ret(-96, -215, 96, 0), 4.5, seed + 3)
    traco(ctx, [(-86, -110), (86, -110)], 4, seed + 4, 0.7, False); _elipse(ctx, 0, -160, 8, 8, "#6B4A38")
    return {"corpo": (-110, -240, 110, 0)}


OBJETOS = {k[8:]: LA._opaco(v) for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA = {"xicara_aq": (0, 0), "relogio_poste": (0, 0), "skyline_aq": (0, 0), "cama_aq": (0, 0), "cobertor_aq": (0, 0), "despertador_aq": (0, 0), "mesinha_aq": (0, 0)}
