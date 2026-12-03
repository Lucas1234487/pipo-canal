"""Objetos do "e se o oxigênio sumisse" (ep028, 2026-12-03_C): forma + 2 tons + brilho, nunca bloco com palavra.
Origem no centro (chao_racha e aviao_janela usam px de mundo a partir do ponto do elemento). Cada desenho recebe (ctx, st, t, pal, seed) e devolve {"corpo": caixa}.
  pulmoes (`xis` 0..1: X vermelho), cronometro (`valor` 5..0), ondas_ouvido (`vao` px entre as orelhas, `u` 0..1 aperta), manometro_5 (`cai` 0..1: um dos 5 gomos cai),
  garrafa_pet (`estufa` 0..1: garrafa fechada estufa quando a pressão de fora cai), aviao_janela (`u` 0..1 sobe; recortado no vidro de `larg` x `alt`),
  orelha_grande (`xis` 0..1), pedra_o (pedra soltando bolinhas O; `u`), chao_racha (`u` 0..1: o piso racha e vira pó; origem no meio do rodapé), corte_chao (corte aberto abaixo do piso, origem na linha do piso; `u` marca 12 de 26 grãos com O), homem_agarrado (cama tombada com o homem agarrado na borda)."""
import math
import cairo
from estilo import INK, BRANCO, AMARELO, VERMELHO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp

AZUL = hexc("#6FC3E8"); PELE = hexc("#D9935F"); PELE_E = hexc("#B8743F"); ROCHA = hexc("#8C7A6B"); MAD = hexc("#9A5F34")


def _brilho(ctx, cx, cy, rx, ry, a=0.55):
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.6); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, a); ctx.fill()


def _xis(ctx, r, u, seed):
    if u <= 0:
        return
    for k, sg in enumerate((1, -1)):
        v = clamp(u * 2 - k)
        if v <= 0:
            continue
        a, b = (-r * sg, -r), (-r * sg + 2 * r * sg * v, -r + 2 * r * v)
        traco(ctx, [a, b], lw=52, cor=INK, seed=seed + k, amp=0.4)
        traco(ctx, [a, b], lw=34, cor=VERMELHO, seed=seed + k, amp=0.4)


def _grao(ctx, x, y, r, seed, marcado=True):
    """Grão de rocha irregular; marcado = azul com a LETRA O (sem anel nem ponto)."""
    pts = [(x + math.cos(2 * math.pi * k / 7) * r * (0.78 + 0.34 * (((seed * 31 + k * 17) % 11) / 10)),
            y + math.sin(2 * math.pi * k / 7) * r * (0.78 + 0.34 * (((seed * 13 + k * 29) % 11) / 10))) for k in range(7)]
    ctx.move_to(*pts[0])
    for p_ in pts[1:]:
        ctx.line_to(*p_)
    ctx.close_path()
    ctx.set_source_rgb(*(AZUL if marcado else clareia(ROCHA, 0.22))); ctx.fill_preserve()
    ctx.set_line_width(5); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgb(*INK); ctx.stroke()
    if marcado:
        ctx.save(); ctx.translate(x, y); ctx.scale(r * 0.34, r * 0.52); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()   # letra O: oval alta, traço fino
        ctx.set_line_width(max(2.0, r * 0.14)); ctx.set_source_rgb(*INK); ctx.stroke()


def desenha_pulmoes(ctx, st, t, pal, seed):
    r = 1 + 0.03 * math.sin(t * 3)
    ctx.save(); ctx.scale(r, r)
    traco(ctx, [(0, -150), (0, -40), (-40, 0)], lw=30, cor=INK, seed=seed); traco(ctx, [(0, -40), (40, 0)], lw=30, cor=INK, seed=seed + 1)
    traco(ctx, [(0, -150), (0, -40), (-40, 0)], lw=18, cor=hexc("#F2A0AE"), seed=seed); traco(ctx, [(0, -40), (40, 0)], lw=18, cor=hexc("#F2A0AE"), seed=seed + 1)
    for sg in (-1, 1):
        p = [(sg * 30, -80), (sg * 80, -100), (sg * 130, -40), (sg * 148, 60), (sg * 130, 126), (sg * 70, 112), (sg * 28, 132), (sg * 22, 30)]
        forma(ctx, p, hexc("#F2788C"), sombra=True, lw=7, seed=seed + 2 + sg, sombreado=0.12)
        traco(ctx, [(sg * 34, 0), (sg * 78, 30), (sg * 108, 70)], lw=6, cor=hexc("#C4485E"), seed=seed + 5)
        traco(ctx, [(sg * 70, 26), (sg * 100, 14)], lw=5, cor=hexc("#C4485E"), seed=seed + 6)
        _brilho(ctx, sg * 80, -50, 26, 12)
    ctx.restore()
    _xis(ctx, 120, st.get("xis", 0.0), seed + 20)
    return {"corpo": (-160, -160, 160, 140)}


def desenha_cronometro(ctx, st, t, pal, seed):
    v = float(st.get("valor", 5))
    forma(ctx, pts_ret(-30, -226, 60, 50, 12), hexc("#C9CFDA"), sombra=False, lw=6, seed=seed)
    forma(ctx, pts_ret(-52, -250, 104, 34, 14), VERMELHO, sombra=False, lw=6, seed=seed + 1)
    forma(ctx, pts_elipse(0, 0, 184, 184, 40), hexc("#C9CFDA"), sombra=True, lw=8, seed=seed + 2, sombreado=0.14)
    forma(ctx, pts_elipse(0, 0, 148, 148, 36), BRANCO, sombra=False, lw=6, seed=seed + 3)
    frac = clamp(v / 5.0)
    ctx.move_to(0, 0); ctx.arc(0, 0, 138, -math.pi / 2, -math.pi / 2 + 2 * math.pi * frac); ctx.close_path()
    ctx.set_source_rgba(*AMARELO, 0.75); ctx.fill()
    for k in range(12):
        a = k * math.pi / 6
        traco(ctx, [(math.cos(a) * 122, math.sin(a) * 122), (math.cos(a) * 140, math.sin(a) * 140)], lw=6, seed=seed + 4 + k, amp=0.2)
    texto(ctx, str(max(0, int(math.ceil(v - 0.01)))), 0, 0, 190, cor=INK, contorno=BRANCO, sombra=False)
    _brilho(ctx, -80, -105, 42, 16)
    return {"corpo": (-190, -255, 190, 190)}


def desenha_ondas_ouvido(ctx, st, t, pal, seed):
    vao = st.get("vao", 200) / 2; u = clamp(st.get("u", 1.0))
    for sg in (-1, 1):
        for k in range(3):
            f = (t * 1.8 + k / 3.0) % 1.0
            rr = 110 - 72 * f
            cx = sg * vao
            a0, a1 = (-0.8, 0.8) if sg > 0 else (math.pi - 0.8, math.pi + 0.8)
            for lw, c in ((15, INK), (8, AMARELO)):
                ctx.new_sub_path(); ctx.arc(cx, 0, rr, a0, a1); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.set_source_rgba(*c, u * min(1.0, f * 2.5)); ctx.stroke()
    return {"corpo": (-vao - 120, -90, vao + 120, 90)}


def desenha_manometro_5(ctx, st, t, pal, seed):
    cai = clamp(st.get("cai", 0.0))
    forma(ctx, pts_elipse(0, 0, 232, 232, 44), hexc("#C9CFDA"), sombra=True, lw=8, seed=seed, sombreado=0.14)
    forma(ctx, pts_elipse(0, 0, 196, 196, 40), BRANCO, sombra=False, lw=6, seed=seed + 1)
    passo = 2 * math.pi / 5
    for k in range(5):
        a0 = -math.pi / 2 + k * passo; a1 = a0 + passo
        pts = [(0, 0)] + [(math.cos(a0 + passo * j / 8) * 178, math.sin(a0 + passo * j / 8) * 178) for j in range(9)]
        ctx.save()
        if k == 0:
            am = (a0 + a1) / 2
            ctx.translate(math.cos(am) * 200 * cai, math.sin(am) * 200 * cai + 150 * cai * cai); ctx.rotate(0.6 * cai)
        forma(ctx, pts, mix(AZUL, VERMELHO, cai) if k == 0 else AZUL, sombra=False, lw=7, seed=seed + 3 + k, amp=0.2)
        ctx.restore()
    ang = -math.pi / 2 + passo * 0.0 + passo * cai
    traco(ctx, [(0, 0), (math.cos(ang) * 150, math.sin(ang) * 150)], lw=16, cor=INK, seed=seed + 20, amp=0.2)
    forma(ctx, pts_elipse(0, 0, 26, 26, 14), VERMELHO, sombra=False, lw=6, seed=seed + 21)
    _brilho(ctx, -120, -140, 52, 18)
    return {"corpo": (-240, -300, 240, 240)}


def desenha_garrafa_pet(ctx, st, t, pal, seed):
    e = clamp(st.get("estufa", 0.0)); w = 46 + 22 * e + (math.sin(t * 40) * 3 * e)
    p = [(-18, -128), (18, -128), (22, -96), (w, -60), (w + 10 * e, 20), (w, 92), (34, 112), (-34, 112), (-w, 92), (-w - 10 * e, 20), (-w, -60), (-22, -96)]
    forma(ctx, p, hexc("#A9E2F5"), sombra=True, lw=6, seed=seed, sombreado=0.10)
    forma(ctx, pts_ret(-22, -152, 44, 28, 8), VERMELHO, sombra=False, lw=5, seed=seed + 1)
    forma(ctx, pts_ret(-w + 4, -14, 2 * w - 8, 52, 8), AMARELO, sombra=False, lw=4, seed=seed + 2)
    _brilho(ctx, -w * 0.5, -48, 22, 9, 0.8)
    if e > 0.3:
        for sg in (-1, 1):
            for k in range(3):
                traco(ctx, [(sg * (w + 20), -40 + k * 40), (sg * (w + 48), -52 + k * 52)], lw=7, cor=BRANCO, seed=seed + 5 + k)
    return {"corpo": (-w - 50, -155, w + 50, 115)}


def desenha_aviao_janela(ctx, st, t, pal, seed):
    u = st.get("u", 0.0); lw_, al = st.get("larg", 300), st.get("alt", 340)
    ctx.save()
    gx, gy = lw_ / 2, al / 2
    meio_y = -gy + al * 0.48
    for rx0, rx1 in ((-gx, -7), (7, gx)):                       # só os 4 vidros: as travessas ficam na frente
        for ry0, ry1 in ((-gy, meio_y - 7), (meio_y + 7, gy)):
            ctx.rectangle(rx0, ry0, rx1 - rx0, ry1 - ry0)
    ctx.clip()
    x = -lw_ * 0.55 + lw_ * 1.0 * u; y = al * 0.30 - al * 0.50 * u
    ctx.translate(x, y); ctx.rotate(-0.42)
    for k, dy in enumerate((-8, 16)):
        traco(ctx, [(-90, dy), (-260, dy + 4)], lw=9, cor=BRANCO, seed=seed + k, alpha=0.6)
    forma(ctx, [(-10, 0), (-60, 70), (-34, 74), (42, 6)], hexc("#9FB4CC"), sombra=False, lw=5, seed=seed + 3)
    forma(ctx, [(-72, -4), (-104, -52), (-78, -52), (-40, -8)], VERMELHO, sombra=False, lw=5, seed=seed + 4)
    forma(ctx, pts_ret(-92, -24, 192, 48, 24), BRANCO, sombra=False, lw=6, seed=seed + 5, sombreado=0.08)
    forma(ctx, [(0, -14), (-44, -66), (-20, -68), (40, -16)], hexc("#C9D6E6"), sombra=False, lw=5, seed=seed + 6)
    for k in range(5):
        ctx.arc(-40 + k * 24, -4, 6, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#2A7DE1")); ctx.fill()
    ctx.restore()
    if st.get("vaso"):      # redesenha o vaso de dentro por cima do avião (posição relativa ao centro da janela), com a luz da noite
        import objetos_quarto as OQ
        vx, vy = st["vaso"]
        ctx.save(); ctx.translate(vx, vy - OQ.BASE_VASO * 0.7); ctx.scale(0.7, 0.7)
        ctx.push_group()
        OQ.desenha_flor_vaso(ctx, {"brilha": True}, t, pal, 91)
        pat = ctx.pop_group(); ctx.set_source(pat); ctx.paint()
        ctx.set_operator(cairo.OPERATOR_MULTIPLY); ctx.set_source_rgb(*mix((0.40, 0.44, 0.74), (1, 1, 1), 0.25)); ctx.mask(pat)
        ctx.restore()
    return {"corpo": (-lw_ / 2, -al / 2, lw_ / 2, al / 2)}


def desenha_orelha_grande(ctx, st, t, pal, seed):
    p = [(-20, -210), (80, -196), (138, -120), (134, -20), (84, 60), (60, 150), (4, 204), (-60, 188), (-72, 124), (-40, 100), (-98, 20), (-116, -90), (-82, -176)]
    forma(ctx, p, PELE, sombra=True, lw=9, seed=seed, sombreado=0.12)
    traco(ctx, [(-50, 20), (-76, -60), (-48, -136), (20, -164), (84, -120), (88, -44), (40, 20), (22, 80), (-6, 112)], lw=14, cor=PELE_E, seed=seed + 1)
    forma(ctx, pts_elipse(-22, 30, 34, 46, 16), escurece(PELE_E, 0.35), sombra=False, lw=6, seed=seed + 2)
    _brilho(ctx, 40, -170, 40, 14)
    _xis(ctx, 170, st.get("xis", 0.0), seed + 20)
    return {"corpo": (-180, -215, 180, 210)}


def desenha_pedra_o(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 0.0))
    p = [(-130, 60), (-112, -20), (-52, -66), (30, -74), (100, -34), (134, 40), (110, 66), (-100, 70)]
    forma(ctx, p, ROCHA, sombra=True, lw=8, seed=seed, sombreado=0.18)
    traco(ctx, [(-50, -60), (-20, -10), (-40, 30)], lw=6, seed=seed + 1); traco(ctx, [(40, -66), (60, -10), (110, 14)], lw=6, seed=seed + 2)
    _brilho(ctx, -66, -30, 34, 12, 0.4)
    for k, (x, y) in enumerate(((-90, -150), (6, -200), (96, -140))):
        v = clamp(u * 1.8 - k * 0.3)
        if v > 0:
            _grao(ctx, x * v, -30 + (y + 30) * v + math.sin(t * 4 + k) * 6, 44 * v, seed + 5 + k)
    return {"corpo": (-140, -240, 140, 75)}


def desenha_chao_racha(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 0.0))
    if u <= 0:
        return {"corpo": None}
    buraco = [(-60, 30), (30, 110), (150, 70), (170, 170), (390, 190), (250, 260), (420, 390), (190, 340), (130, 500), (20, 360), (-170, 450),
              (-150, 300), (-380, 330), (-210, 220), (-370, 90), (-140, 130)]
    pts = [(x * u, 220 + (y - 220) * u) for x, y in buraco]

    def poli(ps, fecha=True):
        ctx.move_to(*ps[0])
        for p_ in ps[1:]:
            ctx.line_to(*p_)
        if fecha:
            ctx.close_path()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    poli(pts); ctx.set_line_width(34); ctx.set_source_rgb(*hexc("#E8A45C")); ctx.stroke_preserve()    # borda quebrada clara
    ctx.set_source_rgb(*hexc("#0B0612")); ctx.fill_preserve(); ctx.set_line_width(9); ctx.set_source_rgb(*INK); ctx.stroke()
    for k, (x, y) in enumerate(pts[::2]):     # rachaduras retas em zigue-zague saindo do buraco
        dx, dy = x * 0.55, (y - 220) * 0.55 + 20
        zz = [(x, y), (x + dx * 0.4 + 26, y + dy * 0.3), (x + dx * 0.6 - 20, y + dy * 0.75), (x + dx, y + dy)]
        for lw, c in ((18, hexc("#E8A45C")), (9, hexc("#0B0612"))):
            poli(zz, False); ctx.set_line_width(lw); ctx.set_source_rgb(*c); ctx.stroke()
    for k in range(11):     # pó subindo
        a = (k * 137) % 100 / 100.0
        x = -480 + k * 94; f = (t * 0.9 + a) % 1.0
        ctx.new_sub_path(); ctx.arc(x + math.sin(t * 2 + k) * 14, 260 - 230 * f + a * 120, (26 + 28 * a) * (0.5 + f) * u, 0, 2 * math.pi)
        ctx.set_source_rgba(0.92, 0.78, 0.60, 0.75 * (1 - f) * u); ctx.fill()
    for k, (x, y, r) in enumerate(((-300, 130, -0.4), (300, 100, 0.5), (60, 270, -0.2), (-110, 190, 0.9), (260, 330, 0.3))):   # tábuas soltas
        ctx.save(); ctx.translate(x, y - 50 * u + math.sin(t * 6 + k) * 10); ctx.rotate(r * u)
        forma(ctx, pts_ret(-70, -20, 140, 40, 6), hexc("#C9834A"), sombra=True, lw=6, seed=seed + 30 + k)
        ctx.restore()
    return {"corpo": (-500, -60, 500, 540)}


# (x, y, raio) dos grãos, espalhados sem grade; origem = meio da linha do piso. 26 grãos, 12 com O (46%).
GRAOS = [(-420, 150, 62), (-255, 120, 44), (-95, 178, 70), (90, 125, 48), (255, 190, 60), (425, 128, 50), (-350, 300, 46), (-190, 335, 64),
         (10, 305, 42), (150, 340, 68), (390, 315, 58), (-450, 460, 50), (-290, 480, 70), (-90, 455, 54), (70, 500, 62), (260, 450, 44),
         (430, 495, 66), (-400, 640, 66), (-200, 625, 46), (-30, 655, 68), (180, 620, 52), (350, 660, 60), (-300, 790, 54), (-90, 810, 48),
         (110, 785, 66), (320, 820, 50)]
COM_O = (0, 2, 4, 7, 9, 12, 14, 16, 17, 19, 21, 24)


def desenha_corte_chao(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 0.0))
    topo = [(-600, 40), (-470, 62), (-350, 36), (-220, 66), (-60, 42), (80, 70), (230, 40), (370, 64), (480, 38), (600, 56)]
    ctx.move_to(*topo[0])
    for p_ in topo[1:]:
        ctx.line_to(*p_)
    ctx.line_to(600, 1300); ctx.line_to(-600, 1300); ctx.close_path()
    ctx.set_source_rgb(*escurece(ROCHA, 0.28)); ctx.fill_preserve(); ctx.set_line_width(9); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.rectangle(-600, -6, 1200, 52); ctx.set_source_rgb(*hexc("#C9834A")); ctx.fill_preserve(); ctx.set_line_width(8); ctx.set_source_rgb(*INK); ctx.stroke()
    for k in range(-3, 4):                                    # tábuas do piso
        traco(ctx, [(k * 170 + 40, -2), (k * 170 + 40, 42)], lw=6, seed=seed + 2 + k)
    for k, (x, y) in enumerate(((-300, 220), (240, 260), (-130, 570), (300, 730), (-430, 740), (60, 215))):   # veios irregulares
        traco(ctx, [(x - 60, y), (x - 14, y + 18), (x + 22, y - 8), (x + 70, y + 10)], lw=6, cor=INK, seed=seed + 12 + k, alpha=0.4)
    for i, (x, y, r) in enumerate(GRAOS):
        marc = i in COM_O and u * len(COM_O) > COM_O.index(i)
        _grao(ctx, x, y + (math.sin(t * 5 + i) * 5 if marc else 0), r, seed + 20 + i, marc)
    return {"corpo": (-540, -10, 540, 900)}


def desenha_homem_agarrado(ctx, st, t, pal, seed):
    """Cama tombada para a direita; o homem de bruços no colchão, DUAS mãos fechadas por cima da borda (cabeceira) e as pernas penduradas no vazio."""
    import biblioteca
    pele, roupa, calca = hexc("#A8683D"), hexc("#2F8F5B"), hexc("#5B6AA8")
    inc = math.radians(12)
    coberta = hexc(st.get("coberta", "#2A55C0"))

    def rot(x, y):
        return (x * math.cos(inc) - y * math.sin(inc), x * math.sin(inc) + y * math.cos(inc))

    def membro(pts, larg, cor):
        for lw, c in ((larg + 14, INK), (larg, cor)):
            ctx.move_to(*pts[0])
            for p_ in pts[1:]:
                ctx.line_to(*p_)
            ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgb(*c); ctx.stroke()

    ctx.save(); ctx.rotate(inc)
    forma(ctx, pts_ret(-430, -10, 620, 200, 40), coberta, sombra=True, sombreado=0.06, lw=8, seed=seed)
    forma(ctx, pts_ret(-430, -10, 620, 62, 28), clareia(coberta, 0.35), sombra=False, lw=6, seed=seed + 1)
    forma(ctx, pts_ret(-475, -150, 90, 360, 24), escurece(coberta, 0.35), sombra=True, lw=8, seed=seed + 2)     # cabeceira (a borda em que ele se segura)
    ctx.restore()
    bal = math.sin(t * 9) * 26
    quadril, ombro = rot(175, 0), rot(-60, -22)
    for k, (dx, fase) in enumerate(((10, 1), (92, -1))):          # pernas penduradas fora da cama
        joelho = (quadril[0] + 40 + dx * 0.7 + bal * fase * 0.5, quadril[1] + 120)
        pe = (joelho[0] - 12 + bal * fase, joelho[1] + 150)
        membro([quadril, joelho, pe], 62, calca)
        forma(ctx, pts_elipse(pe[0] + 18, pe[1] + 24, 48, 28, 14), hexc("#E8E0D0"), sombra=False, lw=6, seed=seed + 4 + k)
    mao1, mao2 = rot(-462, -156), rot(-394, -150)
    membro([(ombro[0] - 30, ombro[1] - 20), (-230, -130), mao2], 44, pele)              # braço de trás
    membro([ombro, quadril], 150, roupa)                                                # tronco deitado no colchão
    s = st.get("cabeca_s", 1.08)
    ctx.save(); ctx.translate(-105, -112); ctx.rotate(math.radians(-8)); ctx.scale(s, s); ctx.translate(0, 238)
    ctx.new_path(); ctx.save(); ctx.translate(0, -250); ctx.scale(128, 124); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.clip()
    biblioteca.desenha_humano(ctx, dict(idade="adulto", cabelo="curto", cabelo_cor="preto", pele="morena", roupa="#2F8F5B", calca="#5B6AA8",
                                     expressao="surpreso", olhar="camera", _t=t), t, seed)
    ctx.restore()
    membro([(ombro[0] - 20, ombro[1] + 40), (-250, 20), mao1], 48, pele)               # braço da frente
    membro([(ombro[0] - 20, ombro[1] + 40), (ombro[0] - 110, ombro[1] + 38)], 62, roupa)
    for k, (mx, my) in enumerate((mao1, mao2)):                                          # punhos fechados por cima da borda
        ctx.save(); ctx.translate(mx, my); ctx.rotate(inc)
        forma(ctx, pts_ret(-36, -30, 72, 54, 24), pele, sombra=False, lw=7, seed=seed + 8 + k, amp=0.3)
        for j in range(4):
            forma(ctx, pts_ret(-34 + j * 17, -4, 17, 44, 8), pele, sombra=False, lw=5, seed=seed + 12 + j + k * 4, amp=0.2)
        ctx.restore()
    return {"corpo": (-520, -260, 420, 460)}


DESENHOS_OXIGENIO = {"pulmoes": desenha_pulmoes, "cronometro": desenha_cronometro, "ondas_ouvido": desenha_ondas_ouvido, "manometro_5": desenha_manometro_5,
                     "garrafa_pet": desenha_garrafa_pet, "aviao_janela": desenha_aviao_janela, "orelha_grande": desenha_orelha_grande, "pedra_o": desenha_pedra_o,
                     "chao_racha": desenha_chao_racha, "homem_agarrado": desenha_homem_agarrado, "corte_chao": desenha_corte_chao}
BASE_SOMBRA = {"garrafa_pet": (112, 60), "pedra_o": (68, 140)}
