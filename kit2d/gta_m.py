"""Objetos do 2026-12-05_M (GTA VI, só texto: nada de logo, arte ou personagem do jogo). Origem no centro, salvo apoio indicado na BASE.
controle (gamepad genérico), mala (`x` 0 a 1 = X vermelho), folha_dia (`dia`, `mes`, `ano` numérico: a folha vira na fração), monte_notas (`nivel` 0 a 1,
`larg`, `alt`; apoio em y 0), pilha_notas (`alt`, `nivel`; apoio em y 0), tv_grande (`modo`: selecao | cidade; `u` 0 a 1 revela), luz_tv (clarão azul da TV).
Tela de celular extra: `sumido` (conversa sem resposta)."""
import math, random
import cairo
import cozinha_m as _CM
from estilo import INK, BRANCO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp

NOTA, NOTA_E, NOTA_C, OURO = hexc("#5DBB63"), hexc("#2F7D45"), hexc("#B8E6A8"), hexc("#FFC93C")


def desenha_controle(ctx, st, t, pal, seed):
    cor = hexc(st.get("cor", "#E9ECF5"))
    pts = [(-62, -34), (-20, -40), (20, -40), (62, -34), (90, -8), (98, 40), (80, 58), (58, 46), (36, 18), (-36, 18), (-58, 46), (-80, 58), (-98, 40), (-90, -8)]
    forma(ctx, pts, cor, sombra=True, sombra_off=(5, 7), lw=6, seed=seed, amp=0.5, sombreado=0.14)
    for dx, dy, w, h in ((-52, -8, 34, 11), (-52, -8, 11, 34)):
        ctx.rectangle(dx - w / 2, dy - h / 2, w, h); ctx.set_source_rgb(*INK); ctx.fill()
    for k, (dx, dy) in enumerate(((52, -22), (66, -8), (52, 6), (38, -8))):
        ctx.new_path(); ctx.arc(dx, dy, 7.5, 0, 2 * math.pi); ctx.set_source_rgb(*hexc(("#FFC21A", "#E5392E", "#2F6FE4", "#3DAA3A")[k])); ctx.fill()
    for dx in (-18, 18):
        ctx.new_path(); ctx.arc(dx, 4, 12, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#3A3450")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    traco(ctx, [(-50, -30), (20, -33)], lw=4, cor=BRANCO, alpha=0.8, seed=seed + 1, amp=0.2)
    return {"corpo": (-100, -42, 100, 60)}


def desenha_mala(ctx, st, t, pal, seed):
    """Mala de viagem em pé (apoio em y 0)."""
    cor = hexc(st.get("cor", "#F2A03D"))
    traco(ctx, [(-44, -262), (-40, -312), (40, -312), (44, -262)], lw=16, cor=INK, seed=seed, amp=0.3)
    forma(ctx, pts_ret(-135, -270, 270, 252, 34), cor, sombra=True, lw=7, seed=seed + 1, sombreado=0.14)
    for x in (-72, 72):
        forma(ctx, pts_ret(x - 15, -270, 30, 252, 5), escurece(cor, 0.28), sombra=False, lw=4, seed=seed + 2, amp=0.3)
    for x in (-90, 90):
        forma(ctx, pts_elipse(x, -10, 20, 14, 12), hexc("#3A3450"), sombra=False, lw=5, seed=seed + 3)
    forma(ctx, pts_elipse(4, -170, 34, 34, 18), hexc("#38D1C6"), sombra=False, lw=4, seed=seed + 4)
    forma(ctx, [(-14, -166), (4, -194), (24, -166)], BRANCO, sombra=False, lw=3, seed=seed + 5, amp=0.2)
    traco(ctx, [(-112, -246), (-112, -90)], lw=7, cor=BRANCO, alpha=0.55, seed=seed + 6, amp=0.2)
    u = clamp(st.get("x_u", 0.0))
    if u > 0:
        for k, (a, b) in enumerate((((-150, -300), (150, 0)), ((150, -300), (-150, 0)))):
            v = clamp(u * 2 - k)
            if v > 0:
                p = [a, (a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v)]
                traco(ctx, p, lw=42, cor=INK, seed=seed + 8 + k, amp=0.3); traco(ctx, p, lw=28, cor=hexc("#FF3B4E"), seed=seed + 8 + k, amp=0.3)
    return {"corpo": (-150, -320, 150, 0)}


def _pagina(ctx, st, seed, ano):
    forma(ctx, pts_ret(-180, -190, 360, 400, 20), BRANCO, sombra=False, lw=7, seed=seed, amp=0.5)
    forma(ctx, pts_ret(-180, -190, 360, 104, 20), hexc("#E8452C"), sombra=False, lw=7, seed=seed + 1, amp=0.5)
    texto(ctx, st.get("mes", "NOVEMBRO"), 0, -138, 56, cor=BRANCO, max_w=320)
    texto(ctx, str(st.get("dia", "19")), 0, 22, 200, cor=INK, contorno=None, sombra=False, max_w=320)
    texto(ctx, str(ano), 0, 160, 76, cor=hexc("#2F3F8F"), contorno=None, sombra=False, max_w=300)


def desenha_folha_dia(ctx, st, t, pal, seed):
    ano = float(st.get("ano", 2026))
    traco(ctx, [(-110, -196), (0, -250), (110, -196)], lw=6, seed=seed + 4, amp=0.3)
    forma(ctx, pts_elipse(0, -250, 11, 11, 10), hexc("#8A8FA8"), sombra=False, lw=4, seed=seed + 5)
    forma(ctx, pts_ret(-166, -170, 360, 400, 20), hexc("#C9CEDF"), sombra=True, lw=6, seed=seed + 3, amp=0.4)
    base, fr = int(ano), ano - int(ano)
    _pagina(ctx, st, seed, base + 1 if fr > 0.02 else base)
    if fr > 0.02:                      # a folha de cima voa para o lado
        ctx.save(); ctx.translate(-180, -190); ctx.rotate(-fr * 1.1); ctx.translate(180 - fr * 160, 190 + fr * 60); ctx.scale(1 - 0.55 * fr, 1 - 0.2 * fr)
        _pagina(ctx, st, seed + 20, base); ctx.restore()
    for x in (-110, 110):
        forma(ctx, pts_ret(x - 9, -212, 18, 46, 8), hexc("#B9BED0"), sombra=False, lw=4, seed=seed + 6)
    return {"corpo": (-182, -262, 196, 232)}


def _nota(ctx, x, y, ang, k, seed):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(k, k)
    forma(ctx, pts_ret(-62, -30, 124, 60, 7), NOTA, sombra=False, lw=4.5, seed=seed, amp=0.3)
    ctx.rectangle(-50, -20, 100, 40); ctx.set_source_rgb(*NOTA_C); ctx.set_line_width(3); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 18, 0, 2 * math.pi); ctx.set_source_rgb(*NOTA_C); ctx.fill()
    texto(ctx, "$", 0, 0, 30, cor=NOTA_E, contorno=None, sombra=False)
    ctx.restore()


def _moeda(ctx, x, y, r, seed):
    forma(ctx, pts_elipse(x, y, r, r * 0.72, 16), OURO, sombra=False, lw=4.5, seed=seed, amp=0.3, sombreado=0.15)
    ctx.new_path(); ctx.arc(x, y, r * 0.42, 0, 2 * math.pi); ctx.set_source_rgb(*escurece(OURO, 0.25)); ctx.set_line_width(3); ctx.stroke()


def desenha_monte_notas(ctx, st, t, pal, seed):
    n, lg, al = clamp(st.get("nivel", 1.0)), st.get("larg", 560), st.get("alt", 480)
    h = al * (0.25 + 0.75 * n)
    rnd = random.Random(int(st.get("semente", 7)))
    massa = [(-lg / 2, 0)] + [(lg / 2 * math.cos(a), -h * 0.86 * math.sin(a) ** 0.8) for a in [math.pi - i * math.pi / 14 for i in range(1, 14)]] + [(lg / 2, 0)]
    forma(ctx, massa, NOTA_E, sombra=True, lw=6, seed=seed, amp=1.0)
    itens = []
    for i in range(120):
        u, v = rnd.uniform(-1, 1), rnd.random()
        itens.append((u * lg / 2 * 0.92, -v * al * 0.93 * max(0.0, 1 - abs(u) ** 1.8), rnd.uniform(-0.7, 0.7), rnd.random()))
    for i, (x, y, ang, q) in enumerate(sorted(itens, key=lambda p: p[1])):
        if -y > h * 0.9:
            continue
        if q < 0.2:
            _moeda(ctx, x, y - 8, 30, seed + i)
        else:
            _nota(ctx, x, y - 16, ang, 0.9, seed + i)
    for k in range(7):
        _moeda(ctx, -lg / 2 + 20 + k * (lg - 40) / 6, -8 - (k % 2) * 12, 32, seed + 200 + k)
    for k in range(4):                 # brilhos
        a = 0.5 + 0.5 * math.sin(t * 6 + k * 1.7)
        x, y = (-0.3, 0.22, -0.08, 0.34)[k] * lg, -(0.5, 0.42, 0.8, 0.2)[k] * h
        for dx, dy in ((18, 0), (0, 18)):
            traco(ctx, [(x - dx * a, y - dy * a), (x + dx * a, y + dy * a)], lw=6, cor=BRANCO, seed=seed + k, amp=0.1)
    return {"corpo": (-lg / 2 - 20, -h, lg / 2 + 20, 20)}


def desenha_pilha_notas(ctx, st, t, pal, seed):
    h = st.get("alt", 500) * clamp(st.get("nivel", 1.0))
    n = max(1, int(round(h / 28)))
    passo = h / n
    for i in range(n):
        y = -(i + 1) * passo
        dx = math.sin(i * 2.3 + seed) * 7
        forma(ctx, pts_ret(-90 + dx, y, 180, passo + 2, 5), NOTA if i % 2 else mix(NOTA, NOTA_C, 0.35), sombra=False, lw=4, seed=seed + i, amp=0.2)
        ctx.rectangle(-22 + dx, y + 2, 44, max(2, passo - 2)); ctx.set_source_rgb(*hexc("#F4E3B0")); ctx.fill()
    forma(ctx, [(-90, -h), (-64, -h - 30), (112, -h - 30), (90, -h)], NOTA_C, sombra=False, lw=4, seed=seed + 90, amp=0.2)
    texto(ctx, "$", 12, -h - 15, 30, cor=NOTA_E, contorno=None, sombra=False)
    return {"corpo": (-100, -h - 32, 114, 0)}


def _palmeira(ctx, x, y, h, t, seed):
    cor = hexc("#2A1546")
    topo = (x + 14 + math.sin(t * 1.6 + seed) * 4, y - h)
    traco(ctx, [(x, y), (x + 4, y - h * 0.55), topo], lw=15, cor=cor, seed=seed, amp=0.3)
    for k, a in enumerate((-2.9, -2.35, -1.6, -0.8, -0.25)):
        px, py = topo[0] + math.cos(a) * h * 0.42, topo[1] + math.sin(a) * h * 0.24 + 14
        forma(ctx, [topo, ((topo[0] + px) / 2, (topo[1] + py) / 2 - 22), (px, py + 18), ((topo[0] + px) / 2, (topo[1] + py) / 2 + 4)], cor, sombra=False, lw=3, seed=seed + k, amp=0.3)


def desenha_tv_grande(ctx, st, t, pal, seed):
    """TV de 680 x 440 (tela 644 x 404) na parede."""
    forma(ctx, pts_ret(-340, -220, 680, 440, 22), hexc("#17132B"), sombra=True, lw=7, seed=seed, amp=0.4)
    ctx.save(); ctx.rectangle(-322, -202, 644, 404); ctx.clip()
    u = clamp(st.get("u", 1.0))
    if st.get("modo") == "selecao":
        g = cairo.LinearGradient(0, -202, 0, 202); g.add_color_stop_rgb(0, *hexc("#3B2A86")); g.add_color_stop_rgb(1, *hexc("#1B1446"))
        ctx.set_source(g); ctx.paint()
        forma(ctx, pts_ret(-292, -174, 262, 348, 20), hexc("#FFB84D"), sombra=False, lw=7, seed=seed + 1, amp=0.3)
        s = hexc("#2A1B4E")     # silhueta GENÉRICA: cabelo chanel e ombros, sem rosto nem traço de ninguém
        forma(ctx, [(-268, 174), (-258, 96), (-214, 56), (-108, 56), (-64, 96), (-54, 174)], s, sombra=False, lw=0, seed=seed + 2, amp=0.2)
        forma(ctx, [(-236, 34), (-240, -62), (-212, -112), (-161, -128), (-110, -112), (-82, -62), (-86, 34), (-122, 30), (-200, 30)], s, sombra=False, lw=0, seed=seed + 3, amp=0.2)
        ctx.rectangle(-182, 20, 42, 50); ctx.set_source_rgb(*s); ctx.fill()
        pts = []
        r = 56 * (1 + 0.1 * math.sin(t * 7))
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            q = r if k % 2 == 0 else r * 0.45
            pts.append((-58 + math.cos(a) * q, -140 + math.sin(a) * q))
        forma(ctx, pts, hexc("#FFE04A"), sombra=False, lw=6, seed=seed + 4, amp=0.2)
        texto(ctx, "LUCIA", 142, -66, 100, cor=hexc("#FFD23F"), max_w=300)
        if u > 0.02:
            ctx.save(); ctx.translate(142, 54); k = 0.5 + 0.5 * u; ctx.scale(k, k)
            texto(ctx, "1ª DA", 0, -22, 70, cor=BRANCO, max_w=300)
            texto(ctx, "ERA 3D", 0, 62, 84, cor=hexc("#38D1C6"), max_w=300)
            ctx.restore()
    else:
        g = cairo.LinearGradient(0, -202, 0, 130)
        for p, c in ((0, "#5B2A8C"), (0.5, "#F25C9A"), (1, "#FFB65C")):
            g.add_color_stop_rgb(p, *hexc(c))
        ctx.set_source(g); ctx.paint()
        ctx.new_path(); ctx.arc(40, 70, 108, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFE58A")); ctx.fill()
        for k, (x, w, h) in enumerate(((-322, 74, 150), (-240, 60, 220), (-172, 84, 118), (-80, 56, 180), (116, 66, 160), (190, 54, 236), (252, 72, 130))):
            forma(ctx, pts_ret(x, 118 - h, w, h, 5), hexc("#4A2470"), sombra=False, lw=3, seed=seed + 10 + k, amp=0.2)
            for r_ in range(int(h // 34)):
                for c_ in range(int(w // 24)):
                    if (r_ * 5 + c_ * 3 + k) % 3 == 0:
                        ctx.rectangle(x + 9 + c_ * 22, 128 - h + r_ * 32, 9, 13); ctx.set_source_rgb(*hexc("#FFD98A")); ctx.fill()
        ctx.rectangle(-322, 116, 644, 90); ctx.set_source_rgb(*hexc("#35508F")); ctx.fill()
        for k in range(14):
            x = -310 + (k * 97 + t * 40) % 620
            traco(ctx, [(x, 132 + (k % 4) * 18), (x + 40, 132 + (k % 4) * 18)], lw=5, cor=hexc("#FF9AC0"), seed=seed + k, amp=0.2)
        _palmeira(ctx, -262, 190, 270, t, seed + 40); _palmeira(ctx, 262, 190, 300, t, seed + 50)
        if u > 0.02:
            ctx.save(); ctx.translate(0, -122); k = 0.5 + 0.5 * u; ctx.scale(k, k)
            forma(ctx, pts_ret(-220, -54, 440, 108, 24), hexc("#17132B"), sombra=True, lw=6, seed=seed + 60, amp=0.3)
            texto(ctx, "VICE CITY", 0, 0, 78, cor=hexc("#38D1C6"), max_w=400)
            ctx.restore()
    ctx.restore()
    forma(ctx, [(-300, -200), (-230, -200), (-300, -90)], BRANCO, sombra=False, lw=0, seed=seed + 70, amp=0.1) if False else None
    ctx.new_path(); ctx.move_to(-300, -202); ctx.line_to(-220, -202); ctx.line_to(-322, -40); ctx.line_to(-322, -160); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.10); ctx.fill()
    return {"corpo": (-342, -222, 342, 222)}


def desenha_luz_tv(ctx, st, t, pal, seed):
    """Clarão azul piscante da TV (somado por cima de quem joga)."""
    r = st.get("raio", 300)
    f = 0.75 + 0.15 * math.sin(t * 11) + 0.10 * math.sin(t * 23 + 1)
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    g = cairo.RadialGradient(0, 0, 10, 0, 0, r)
    g.add_color_stop_rgba(0, 0.25, 0.55, 1.0, 0.30 * f); g.add_color_stop_rgba(1, 0.25, 0.55, 1.0, 0)
    ctx.set_source(g); ctx.new_path(); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.fill(); ctx.restore()
    return {"corpo": (-10, -10, 10, 10)}


def _tela_sumido(ctx, st, t, w, h, seed, sx0, sy0, sw, sh):
    ctx.set_source_rgb(*hexc("#EAF0F6")); ctx.paint()
    ctx.rectangle(sx0, sy0, sw, 24); ctx.set_source_rgb(*hexc("#2F6FE4")); ctx.fill()
    texto(ctx, "AMIGO", 0, sy0 + 12, 13, cor=BRANCO, contorno=None, sombra=False)
    for k, (tx, y, h, tam) in enumerate((("oi?", 30, 44, 34), ("cadê você?", 80, 24, 13), ("tá vivo??", 108, 24, 13))):
        forma(ctx, pts_ret(sx0 + 10, sy0 + y, sw - 15, h, 9), hexc("#CDEFC0"), sombra=False, lw=2, seed=seed + k, amp=0.2)
        texto(ctx, tx, sx0 + 10 + (sw - 15) / 2, sy0 + y + h / 2 + 1, tam, cor=INK, contorno=None, sombra=False, max_w=sw - 22)


def fundo_sala_noite(ctx, S):
    """Cenário `sala_noite_m` (misto): a sala de sofá à NOITE com parede cheia (janela com lua e cidade, quadro, prateleira, abajur), para close nunca ter fundo liso."""
    import misto_cen as M
    M.parede(ctx, hexc("#4B3A78"))
    for k in range(-1, 13):
        M.ret(ctx, k * 96 + 20, 0, 40, 1250, hexc("#44346D"))
    # janela com lua e prédios
    M.ret(ctx, 150, 560, 250, 320, hexc("#F4EBDC"), r=14); M.ret(ctx, 164, 574, 222, 292, hexc("#16204A"), r=8)
    M.circ(ctx, 330, 640, 30, hexc("#FFF1B8")); M.circ(ctx, 344, 630, 27, hexc("#16204A"))
    M.pontinhos(ctx, S, hexc("#FFFFFF"), n=7, area=(180, 590, 180, 110))
    for k, (x, w, h) in enumerate(((164, 60, 120), (224, 50, 170), (274, 66, 100), (340, 46, 140))):
        M.ret(ctx, x, 866 - h, w, h, hexc("#0E1536"))
        for j in range(int(h // 40)):
            M.ret(ctx, x + 12 + (j + k) % 2 * 18, 878 - h + j * 38, 11, 15, hexc("#FFD36A"))
    M.ret(ctx, 271, 574, 8, 292, hexc("#F4EBDC")); M.ret(ctx, 140, 878, 270, 18, hexc("#E3D6C0"), r=6)
    # quadro e prateleira
    M.ret(ctx, 670, 700, 190, 140, hexc("#F5C033"), r=10); M.ret(ctx, 684, 714, 162, 112, hexc("#9ED8CE"), r=6)
    M.circ(ctx, 806, 748, 20, hexc("#F05D4E")); M.poli(ctx, [(684, 826), (736, 752), (788, 826)], hexc("#238579")); M.poli(ctx, [(750, 826), (806, 776), (846, 826)], hexc("#2A9D8F"))
    M.ret(ctx, 640, 620, 260, 18, hexc("#D9A066"), r=6)
    for k, c in enumerate(("#F05D4E", "#F5C033", "#9ED8CE", "#FF8AB8")):
        M.ret(ctx, 662 + k * 30, 620 - 66 - (k % 2) * 14, 24, 66 + (k % 2) * 14, hexc(c), r=4)
    M.ret(ctx, 826, 580, 40, 40, hexc("#CF4638"), r=6)
    for dx, dy in ((-18, -22), (0, -38), (18, -20)):
        M.elip(ctx, 846 + dx, 580 + dy, 14, 26, hexc("#2A9D8F"))
    # abajur de pé com luz quente
    ctx.save(); g = cairo.RadialGradient(975, 930, 20, 975, 930, 380); g.add_color_stop_rgba(0, 1.0, 0.75, 0.4, 0.45); g.add_color_stop_rgba(1, 1.0, 0.75, 0.4, 0)
    ctx.set_source(g); ctx.rectangle(560, 520, 560, 760); ctx.fill(); ctx.restore()
    M.ret(ctx, 969, 950, 12, 330, hexc("#D2C3A8")); M.poli(ctx, [(905, 975), (1045, 975), (1018, 870), (932, 870)], hexc("#FFD663"))
    M.chao(ctx, 1250, hexc("#8A5A44"), hexc("#E3D6C0"))
    for k in range(7):
        M.ret(ctx, -40, 1300 + k * k * 14 + k * 30, 1160, 5, hexc("#764A38"))
    SX0, SX1, ENC, ASS, BRACO, BASE = 150, 870, 870, 1285, 1165, 1440
    M.elip(ctx, 520, 1640, 470, 150, hexc("#E8795A")); M.elip(ctx, 520, 1640, 390, 118, hexc("#F4D9A0"))
    M.ret(ctx, SX0 + 40, ENC, SX1 - SX0 - 80, ASS - ENC + 40, M.TEAL, r=48)
    for x in (SX0 + 110, SX0 + 370):
        M.ret(ctx, x, ENC + 34, 240, 300, hexc("#31AC9D"), r=44)
    M.ret(ctx, SX0 + 60, ASS - 20, SX1 - SX0 - 120, BASE - ASS - 40, M.TEAL_D, r=26)
    M.ret(ctx, SX0 + 60, ASS - 20, SX1 - SX0 - 120, 70, M.TEAL, r=26)
    M.ret(ctx, (SX0 + SX1) / 2 - 3, ASS - 14, 6, 58, M.TEAL_D)
    for xa in (SX0 - 10, SX1 - 110):
        M.ret(ctx, xa, BRACO, 120, BASE - BRACO - 30, M.TEAL_D, r=40); M.ret(ctx, xa, BRACO, 120, 56, M.TEAL, r=28)
    for xa in (SX0 + 20, SX1 - 50):
        M.ret(ctx, xa, BASE - 34, 30, 40, M.NAVY, r=6)


def registra(B, BASE, C2):
    import misto_cen
    C2.CENARIOS["sala_noite_m"] = dict(fundo=fundo_sala_noite, frente=misto_cen.frente_sala_sofa, ancoras={})
    C2.ASSENTOS["sala_noite_m"] = set(); C2.HALOS["sala_noite_m"] = []
    misto_cen.CENAS["sala_noite_m"] = (fundo_sala_noite, misto_cen.frente_sala_sofa)
    B.DESENHOS.update({"controle": desenha_controle, "mala": desenha_mala, "folha_dia": desenha_folha_dia, "monte_notas": desenha_monte_notas,
                       "pilha_notas": desenha_pilha_notas, "tv_grande": desenha_tv_grande, "luz_tv": desenha_luz_tv})
    BASE.update({"mala": (0, 150), "monte_notas": (0, 320), "pilha_notas": (0, 120)})
    orig = _CM.tela

    def tela(ctx, st, t, w, h, seed):
        if st.get("tela") != "sumido":
            return orig(ctx, st, t, w, h, seed)
        sx0, sy0, sw, sh = -w / 2 + 6, -h / 2 + 9, w - 12, h - 18
        ctx.save(); ctx.rectangle(sx0, sy0, sw, sh); ctx.clip()
        _tela_sumido(ctx, st, t, w, h, seed, sx0, sy0, sw, sh)
        ctx.restore()
    _CM.tela = tela
