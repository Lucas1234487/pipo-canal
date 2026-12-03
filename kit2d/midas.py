"""Rei Midas (H 03/12): cenários chapados do palácio (salão, jardim, jantar), objetos que viram ouro e os acessórios do elenco.
Cenários: midas_salao (opções da cena: `ouro` 0..1, `passaro` "vivo"/"ouro"/false, `janela` false), midas_jardim, midas_jantar (mesa em primeiro plano).
Elementos (`mi_*`): origem no ponto dado por x,y; `ouro` 0..1 = quanto já virou ouro (sobe de baixo para cima; na mão, da ponta dos dedos para o pulso).
  mi_braco  braço + mão grande (`pts`: [ombro, cotovelo, pulso] em px de mundo; `ang` graus da mão; `r` tamanho; `manga`; `de`/`u`: pulso anda de `de` até o pulso)
  mi_menina_costas, mi_rosa, mi_maca, mi_coluna, mi_bau, mi_vaso, mi_arvore, mi_deus, mi_porta, mi_pao, mi_cartela, mi_brilhos, mi_pedestal
Acessórios do humano (humano2): coroa, manto, tunica, ajoelhado, sem_braco, mao_ouro, mao_tipo, passo, item_d/item_e = "moeda" | "pao" | "taca"."""
import math, random
import cairo
from estilo import W, H, INK, hexc, mix, texto

OURO, OURO_E, OURO_L = hexc("#F5C033"), hexc("#D99A16"), hexc("#FFE58A")
NAVY, NAVY2, NAVY3 = hexc("#1E2A4A"), hexc("#26355C"), hexc("#31426F")
CREAM, CORAL, CORAL_E, TEAL, TEAL_E, TEAL_L = [hexc(c) for c in ("#F4EBDC", "#F05D4E", "#CF4638", "#2A9D8F", "#238579", "#9ED8CE")]
LILAS, LILAS_E = hexc("#B58CE8"), hexc("#9670CE")
PELE = hexc("#E09E7C")
MANTO = hexc("#B23A48")


def cl(v, a=0.0, b=1.0):
    return max(a, min(b, v))


# ---------------------------------------------------------------- primitivas
def _pol(ctx, pts):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def _fill(ctx, cor, lw=0, a=1.0):
    ctx.set_source_rgba(*cor, a)
    if lw:
        ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    else:
        ctx.fill()


def ret(ctx, x, y, w, h, cor, r=0, lw=0, a=1.0):
    ctx.new_path()
    if r:
        r = min(r, w / 2, h / 2)
        ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()
    else:
        ctx.rectangle(x, y, w, h)
    _fill(ctx, cor, lw, a)


def elip(ctx, x, y, rx, ry, cor, lw=0, a=1.0, rot=0.0):
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(max(.1, rx), max(.1, ry)); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    _fill(ctx, cor, lw, a)


def poli(ctx, pts, cor, lw=0, a=1.0):
    _pol(ctx, pts); _fill(ctx, cor, lw, a)


def linha(ctx, pts, lw, cor, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgba(*cor, a); ctx.stroke()


def brilho4(ctx, x, y, s, a=1.0, cor=(1, 0.98, 0.85)):
    if s <= 1 or a <= 0.02:
        return
    pts = [(x + math.cos(j * math.pi / 4) * (s if j % 2 == 0 else s * .24), y + math.sin(j * math.pi / 4) * (s if j % 2 == 0 else s * .24)) for j in range(8)]
    poli(ctx, pts, cor, 0, a)


def _sobe_ouro(ctx, k, y_base, y_topo, desenha):
    """desenha(False) normal e, por cima, desenha(True) recortado de baixo para cima até a fração k; linha brilhante na frente do ouro."""
    desenha(False)
    k = cl(k)
    if k <= 0.001:
        return
    y = y_base - (y_base - y_topo) * k
    ctx.save(); ctx.new_path(); ctx.rectangle(-2000, y, 4000, 4000); ctx.clip(); desenha(True); ctx.restore()
    if k < 0.98:
        for i in range(3):
            brilho4(ctx, -50 + i * 50, y + (i % 2) * 8, 18)


# ================================================================ cenários
def _ceu_janela(ctx, cx, y0, w, h):
    ctx.new_path(); ctx.arc(cx, y0 + w / 2, w / 2, math.pi, 2 * math.pi); ctx.line_to(cx + w / 2, y0 + h); ctx.line_to(cx - w / 2, y0 + h); ctx.close_path()


def passaro(ctx, x, y, s, ouro, t):
    """Passarinho no peitoril (pés em y). Vivo: pula e mexe o rabo; de ouro: parado."""
    ctx.save(); ctx.translate(x, y - (0 if ouro else abs(math.sin(t * 5)) * 14 * (math.sin(t * 1.7) > 0))); ctx.scale(s, s)
    c, c2, bico = (OURO, OURO_E, OURO_E) if ouro else (CORAL, CORAL_E, OURO)
    for dx in (-10, 12):
        linha(ctx, [(dx, -18), (dx, 0)], 7, INK)
    rabo = 0 if ouro else math.sin(t * 9) * 12
    poli(ctx, [(-34, -46), (-82, -66 + rabo), (-76, -36 + rabo), (-30, -28)], c2, 5)
    elip(ctx, 0, -42, 44, 30, c, 5)
    elip(ctx, 30, -70, 26, 25, c, 5)
    poli(ctx, [(52, -76), (80, -66), (52, -60)], bico, 4)
    elip(ctx, 38, -75, 5, 6, INK)
    asa = 0 if ouro else math.sin(t * 11) * 0.25
    elip(ctx, -8, -44, 28, 15, c2, 4, rot=-0.2 + asa)
    if ouro:
        brilho4(ctx, -14, -62, 16)
    ctx.restore()


def fundo_salao(ctx, S):
    o = cl(float(S.opts.get("ouro", 0.0))); t = S.tv
    m = lambda a, b: mix(a, b, o)
    ctx.set_source_rgb(*m(hexc("#BFE3DA"), hexc("#F7D77A"))); ctx.paint()
    elip(ctx, 560, 700, 520, 520, m(hexc("#D3EEE7"), hexc("#FBE596")))
    ret(ctx, -300, 120, W + 600, 46, m(CREAM, OURO))
    for x in range(-260, W + 300, 90):                       # frisos
        elip(ctx, x, 168, 30, 20, m(CREAM, OURO))
    if S.opts.get("janela", True) is not False:
        jx = S.opts.get("jx", 300)
        _ceu_janela(ctx, jx, 250, 270, 400); _fill(ctx, m(hexc("#7FCBE6"), hexc("#FFF0B0")))
        elip(ctx, jx - 50, 380, 52, 24, CREAM); elip(ctx, jx - 12, 368, 36, 28, CREAM)
        _ceu_janela(ctx, jx, 250, 270, 400); ctx.set_line_width(24); ctx.set_source_rgb(*m(CREAM, OURO_E)); ctx.stroke()
        ret(ctx, jx - 165, 640, 330, 34, m(CREAM, OURO_E), r=8, lw=4)
        bal = 0.0 if o >= 0.6 else math.sin(t * 2.4) * 28
        for sx in (-1, 1):                                    # cortinas
            x0 = jx + sx * 158
            poli(ctx, [(x0 - sx * 4, 235), (x0 + sx * 42, 235), (x0 + sx * 56 + bal * .3, 640), (x0 + sx * 30 + bal, 700), (x0 - sx * 40 + bal, 690),
                       (x0 - sx * 8 + bal * .5, 470), (x0 - sx * 46, 262)], m(CORAL, OURO), 4)
            linha(ctx, [(x0 + sx * 14, 270), (x0 + sx * 22 + bal * .6, 660)], 6, m(CORAL_E, OURO_E))
        linha(ctx, [(jx - 215, 235), (jx + 215, 235)], 16, m(NAVY2, OURO_E))
        p = S.opts.get("passaro", "vivo")
        if p:
            passaro(ctx, jx + 20, 640, 1.15, p == "ouro", t)
    for x in S.opts.get("colunas", (40, 1040)):
        ret(ctx, x - 62, 250, 124, 1150, m(TEAL, OURO), lw=4)
        for dx in (-30, 6):
            ret(ctx, x + dx, 270, 18, 1110, m(TEAL_E, OURO_E))
        ret(ctx, x - 96, 196, 192, 60, m(CREAM, OURO_L), r=18, lw=4)
        ret(ctx, x - 86, 1370, 172, 56, m(CREAM, OURO_L), r=12, lw=4)
    if S.opts.get("tocha", True) is not False:
        tx = S.opts.get("tx", 800)
        chama(ctx, tx, 520, t, o >= 0.6)
    ret(ctx, -300, 1370, W + 600, 900, m(hexc("#E3D6C0"), hexc("#E6B23A")))
    ret(ctx, -300, 1370, W + 600, 20, m(hexc("#D2C3A8"), OURO_E))
    poli(ctx, [(330, 1390), (750, 1390), (1020, 2200), (60, 2200)], m(CORAL, OURO))
    for sx in (-1, 1):
        linha(ctx, [(540 + sx * 180, 1396), (540 + sx * 420, 2100)], 14, m(OURO, OURO_L))
    if o > 0.5:
        r = random.Random(5)
        for i in range(9):
            x, y = r.uniform(90, 990), r.uniform(220, 1100)
            brilho4(ctx, x, y, 20 * max(0, math.sin(t * 2.2 + i * 2.1)), 0.9)


def chama(ctx, x, y, t, ouro):
    ret(ctx, x - 16, y + 40, 32, 150, OURO_E if ouro else NAVY2, r=10, lw=4)
    poli(ctx, [(x - 46, y + 20), (x + 46, y + 20), (x + 26, y + 66), (x - 26, y + 66)], OURO if ouro else NAVY3, 4)
    d = 0 if ouro else math.sin(t * 13) * 9
    h = 0 if ouro else math.sin(t * 9 + 1) * 12
    for k, c in ((1.0, OURO if ouro else CORAL), (0.55, OURO_L if ouro else OURO)):
        ctx.new_path(); ctx.move_to(x - 40 * k, y + 22)
        ctx.curve_to(x - 56 * k, y - 40 * k, x - 4, y - 50 * k, x + d * k, y - (100 + h) * k)
        ctx.curve_to(x + 12, y - 52 * k, x + 58 * k, y - 38 * k, x + 40 * k, y + 22); ctx.close_path()
        _fill(ctx, c, 4)


def fundo_jardim(ctx, S):
    t = S.tv
    ctx.set_source_rgb(*hexc("#A9DEEB")); ctx.paint()
    elip(ctx, 880, 260, 90, 90, OURO_L)
    for k, (x, y) in enumerate(((200, 300), (620, 200))):
        dx = (t * 14 + k * 60) % 120 - 60
        for ox, oy, r in ((-50, 10, 40), (0, -8, 56), (52, 12, 38)):
            elip(ctx, x + ox + dx, y + oy, r, r * .8, CREAM)
    ret(ctx, 300, 700, 480, 450, CREAM)                      # palácio ao fundo
    for x in (270, 750):
        ret(ctx, x, 600, 60, 550, CREAM)
        poli(ctx, [(x - 12, 604), (x + 30, 510), (x + 72, 604)], CORAL)
    poli(ctx, [(290, 704), (540, 590), (790, 704)], CORAL)
    for x in range(360, 760, 100):
        ret(ctx, x, 780, 44, 300, TEAL_L, r=20)
    for x in range(-60, W + 120, 170):                       # sebe
        elip(ctx, x, 1150 + (x // 170 % 2) * 24, 130, 120, TEAL)
    ret(ctx, -300, 1170, W + 600, 200, TEAL)
    ret(ctx, -300, 1290, W + 600, 1000, hexc("#7DBE69"))
    ret(ctx, -300, 1290, W + 600, 18, hexc("#68A857"))
    r = random.Random(3)
    for i in range(14):
        x, y = r.uniform(30, 1050), r.uniform(1340, 1850)
        for a in range(5):
            elip(ctx, x + 13 * math.cos(a * 1.26), y + 9 * math.sin(a * 1.26), 9, 7, (CREAM, CORAL, OURO)[i % 3])
        elip(ctx, x, y, 7, 6, OURO_E)


def fundo_jantar(ctx, S):
    t = S.tv
    ctx.set_source_rgb(*NAVY); ctx.paint()
    elip(ctx, 540, 760, 480, 480, NAVY2)
    _ceu_janela(ctx, 540, 200, 230, 330); _fill(ctx, NAVY3)
    elip(ctx, 575, 300, 40, 40, OURO_L); elip(ctx, 592, 288, 36, 36, NAVY3)
    for x in (130, 950):
        elip(ctx, x, 500, 150 + 8 * math.sin(t * 9 + x), 170, CORAL, a=0.28)
        chama(ctx, x, 520, t + x, False)
    ret(ctx, -300, 1500, W + 600, 700, NAVY3)


def frente_jantar(ctx, S):
    ret(ctx, 20, 1215, 1040, 62, hexc("#8A5A3A"), r=14, lw=5)
    poli(ctx, [(60, 1275), (1020, 1275), (1050, 1950), (30, 1950)], CORAL, 5)
    for x in range(130, 1000, 170):
        linha(ctx, [(x, 1330), (x - 10, 1900)], 10, CORAL_E)
    ret(ctx, 60, 1275, 960, 38, OURO, lw=4)
    elip(ctx, 540, 1225, 190, 30, CREAM, 4)                  # prato
    for x, cor in ((150, TEAL), (900, OURO)):                 # jarra e fruteira
        poli(ctx, [(x - 46, 1090), (x + 46, 1090), (x + 62, 1180), (x + 38, 1222), (x - 38, 1222), (x - 62, 1180)], cor, 5)
        ret(ctx, x - 34, 1066, 68, 28, cor, r=8, lw=5)


# ================================================================ mão e braço
def _mao_partes(r, tipo):
    """(cápsulas [(p0, p1, largura)], palma (cx, cy, rx, ry)) no sistema da mão: +x = dedos."""
    if tipo == "aponta":
        caps = [((r * .8, -r * .34), (r * 2.15, -r * .38), r * .36), ((r * .8, 0), (r * 1.18, r * .02), r * .36),
                ((r * .75, r * .30), (r * 1.08, r * .34), r * .34), ((r * .65, r * .55), (r * .92, r * .6), r * .30)]
    else:
        caps = [((r * .8, -r * .50), (r * 1.80, -r * .70), r * .33), ((r * .85, -r * .15), (r * 2.02, -r * .20), r * .35),
                ((r * .85, r * .22), (r * 1.95, r * .28), r * .34), ((r * .75, r * .55), (r * 1.62, r * .72), r * .30)]
    caps.append(((r * .35, -r * .55), (r * .95, -r * 1.14), r * .38))      # polegar
    return caps, (r * .55, 0, r * .72, r * .68)


def mao(ctx, x, y, ang, r, tipo="aberta", ouro=0.0, pele=PELE):
    """Mão grande numa silhueta única (contorno por fora de tudo, preenchimento depois); o ouro sobe da ponta dos dedos para o pulso."""
    caps, pal = _mao_partes(r, tipo)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    if math.cos(ang) < 0:
        ctx.scale(1, -1)                                       # polegar sempre para cima
    for p0, p1, w in caps:
        linha(ctx, [p0, p1], w + 11, INK)
    elip(ctx, pal[0], pal[1], pal[2] + 5.5, pal[3] + 5.5, INK)

    def enche(cor, sombra):
        for p0, p1, w in caps:
            linha(ctx, [p0, p1], w, cor)
        elip(ctx, pal[0], pal[1], pal[2], pal[3], cor)
        for k, (p0, p1, w) in enumerate(caps[:4]):             # separação dos dedos
            if k:
                q = caps[k - 1]
                linha(ctx, [((p0[0] + q[0][0]) / 2 + r * .2, (p0[1] + q[0][1]) / 2), ((p1[0] + q[1][0]) / 2 - r * .18, (p1[1] + q[1][1]) / 2)], 4, INK, 0.55)
        linha(ctx, [(r * .42, -r * .42), (r * .82, -r * .1), (r * .8, r * .25)], 5, sombra, 0.9)
    enche(pele, mix(pele, INK, 0.2))
    k = cl(ouro)
    if k > 0.001:
        xlim = r * 2.3 - k * r * 2.5
        ctx.save(); ctx.new_path(); ctx.move_to(r * 3, -r * 2)
        for i in range(9):
            yy = -r * 2 + i * r * .5
            ctx.line_to(xlim + (r * .14 if i % 2 else -r * .04), yy)
        ctx.line_to(r * 3, r * 2); ctx.close_path(); ctx.clip()
        enche(OURO, OURO_E)
        linha(ctx, [(r * .95, -r * .22), (r * 1.7, -r * .28)], r * .08, OURO_L)
        elip(ctx, r * .5, -r * .3, r * .2, r * .12, OURO_L)
        ctx.restore()
        if k < 0.98:
            for i, yy in enumerate((-r * .5, r * .05, r * .5)):
                brilho4(ctx, max(0, xlim), yy, r * (.18 + .06 * i))
    ctx.restore()


def desenha_braco(ctx, st, t, pal, seed):
    ox, oy = st["x"] * W, st["y"] * H
    pts = [list(p) for p in st["pts"]]
    if st.get("de"):                                           # o pulso (e um pouco do cotovelo) chega ao lugar: u 0 -> 1
        u = cl(st.get("u", 1.0)); dx, dy = st["de"][0] - pts[2][0], st["de"][1] - pts[2][1]
        pts[2] = [pts[2][0] + dx * (1 - u), pts[2][1] + dy * (1 - u)]
        pts[1] = [pts[1][0] + dx * (1 - u) * .5, pts[1][1] + dy * (1 - u) * .5]
    P = [(p[0] - ox, p[1] - oy) for p in pts]
    r = st.get("r", 90); w = st.get("larg", r * .95)
    cor = hexc(st.get("manga", "#1F7A70"))
    pele = hexc(st.get("pele_m", "#E09E7C"))
    S_, E_, Wr = P
    ang = math.radians(st["ang"]) if st.get("ang") is not None else math.atan2(Wr[1] - E_[1], Wr[0] - E_[0])
    linha(ctx, [S_, E_, Wr], w + 11, INK)
    linha(ctx, [S_, E_, Wr], w, cor)
    linha(ctx, [(S_[0] + 8, S_[1] + 6), (E_[0] + 6, E_[1] + 4)], w * .16, mix(cor, INK, 0.22))
    mao(ctx, Wr[0], Wr[1], ang, r, st.get("tipo_mao", "aberta"), st.get("ouro", 0.0), pele)
    d = math.atan2(Wr[1] - E_[1], Wr[0] - E_[0])               # punho dourado da manga
    ctx.save(); ctx.translate(Wr[0], Wr[1]); ctx.rotate(d)
    ret(ctx, -w * .32, -w * .58, w * .34, w * 1.16, OURO, r=10, lw=5)
    ctx.restore()
    xs = [p[0] for p in P] + [Wr[0] + math.cos(ang) * r * 2.1]; ys = [p[1] for p in P] + [Wr[1] + math.sin(ang) * r * 2.1]
    return {"corpo": (min(xs) - w / 2, min(ys) - w / 2, max(xs) + w / 2, max(ys) + w / 2)}


# ================================================================ a filha de costas (quadro 0)
def desenha_menina_costas(ctx, st, t, pal, seed):
    """Menina de lilás vista de costas, braços abertos. Origem no centro da cabeça; cabeça r ~140."""
    cab, cab_e, cab_l = hexc("#4A2E2A"), hexc("#35201D"), hexc("#6E4636")
    for sx in (-1, 1):                                          # braços abertos (saem de dentro do vestido)
        sh = (sx * 92 + 10, 215); cot = (sx * 215 + 10, 300); mo = (sx * (320 if sx > 0 else 300) + 10, 318 if sx > 0 else 300)
        linha(ctx, [sh, cot, mo], 71, INK); linha(ctx, [sh, cot, mo], 60, PELE)
        mao(ctx, mo[0] - sx * 8, mo[1], math.atan2(mo[1] - cot[1], mo[0] - cot[0]), 40, "aberta", 0.0)
        linha(ctx, [sh, ((sh[0] + cot[0]) / 2, (sh[1] + cot[1]) / 2)], 90, INK); linha(ctx, [sh, ((sh[0] + cot[0]) / 2, (sh[1] + cot[1]) / 2)], 79, LILAS)
    ctx.new_path(); ctx.move_to(-118, 215); ctx.curve_to(-100, 140, 120, 140, 138, 215)
    ctx.curve_to(122, 330, 100, 380, 112, 440); ctx.curve_to(190, 620, 240, 900, 260, 1300); ctx.line_to(-240, 1300)
    ctx.curve_to(-220, 900, -170, 620, -92, 440); ctx.curve_to(-80, 380, -102, 330, -118, 215); ctx.close_path()
    _fill(ctx, LILAS, 7)
    ret(ctx, -98, 420, 214, 40, LILAS_E, r=14, lw=5)
    for x in (-60, 20, 100):
        linha(ctx, [(x * .6, 480), (x * 1.6, 1000)], 9, LILAS_E)
    ret(ctx, -34, 90, 68, 80, PELE, r=24, lw=5)                # nuca
    for sx in (-1, 1):
        elip(ctx, sx * 134, 22, 24, 32, PELE, 5)
    ctx.new_path(); ctx.move_to(-136, -20)                     # cabelo comprido
    ctx.curve_to(-150, -190, 150, -190, 136, -20); ctx.curve_to(140, 90, 150, 180, 116, 262)
    ctx.curve_to(80, 232, 60, 290, 22, 250); ctx.curve_to(-16, 296, -50, 232, -84, 268); ctx.curve_to(-108, 240, -122, 250, -124, 236)
    ctx.curve_to(-150, 150, -140, 70, -136, -20); ctx.close_path(); _fill(ctx, cab, 7)
    for x0, x1 in ((-70, -62), (-12, -2), (52, 62)):
        ctx.new_path(); ctx.move_to(x0 * .6, -70); ctx.curve_to(x0, 40, x1 + 14, 100, x1, 220); ctx.set_line_width(9); ctx.set_source_rgb(*cab_e); ctx.stroke()
    ctx.new_path(); ctx.arc(0, -8, 106, math.radians(212), math.radians(262)); ctx.set_line_width(15); ctx.set_source_rgb(*cab_l); ctx.stroke()
    for sx in (-1, 1):                                          # laço lilás
        poli(ctx, [(0, -52), (sx * 62, -88), (sx * 66, -24)], LILAS, 5)
    elip(ctx, 0, -52, 18, 18, LILAS_E, 5)
    return {"corpo": (-330, -145, 340, 700)}


# ================================================================ objetos que viram ouro
def desenha_rosa(ctx, st, t, pal, seed):
    """Rosa num vaso fino; origem na base do vaso; ~560 px de altura."""
    def d(g):
        haste, petala, petala2, vaso = (OURO_E, OURO, OURO_E, OURO) if g else (TEAL_E, hexc("#E4374F"), hexc("#B82440"), TEAL_L)
        linha(ctx, [(0, -150), (8, -300), (0, -420)], 30, INK); linha(ctx, [(0, -150), (8, -300), (0, -420)], 18, haste)
        elip(ctx, 66, -270, 66, 28, haste, 5, rot=-0.5); elip(ctx, -62, -330, 60, 26, haste, 5, rot=0.55)
        elip(ctx, 0, -448, 112, 92, petala, 6)
        for sx in (-1, 1):
            elip(ctx, sx * 64, -470, 60, 72, petala, 6, rot=sx * 0.45)
        elip(ctx, 0, -482, 70, 56, petala2, 6)
        ctx.new_path(); ctx.arc(0, -484, 36, 0.3, 5.2); ctx.set_line_width(9); ctx.set_source_rgb(*petala); ctx.stroke()
        ctx.new_path(); ctx.arc(4, -482, 14, 2.4, 7.0); ctx.stroke()
        ctx.new_path(); ctx.move_to(-108, -440); ctx.curve_to(-80, -340, 80, -340, 108, -440); ctx.curve_to(50, -410, -50, -410, -108, -440); _fill(ctx, petala, 6)
        poli(ctx, [(-58, -190), (58, -190), (80, -60), (50, 0), (-50, 0), (-80, -60)], vaso, 6)
        ret(ctx, -66, -204, 132, 30, vaso, r=10, lw=6)
        if g:
            linha(ctx, [(-50, -140), (-58, -66)], 12, OURO_L); brilho4(ctx, 70, -520, 34); brilho4(ctx, -84, -420, 22)
    _sobe_ouro(ctx, st.get("ouro", 0), 0, -545, d)
    return {"corpo": (-130, -545, 130, 0)}


def desenha_maca(ctx, st, t, pal, seed):
    """Maçã grande; origem na base; ~300 px."""
    def d(g):
        c, c2, folha = (OURO, OURO_E, OURO_E) if g else (hexc("#E4374F"), hexc("#B82440"), TEAL)
        ctx.new_path(); ctx.move_to(0, -240)
        ctx.curve_to(90, -300, 175, -220, 158, -120); ctx.curve_to(145, -20, 70, 14, 0, -12); ctx.curve_to(-70, 14, -145, -20, -158, -120)
        ctx.curve_to(-175, -220, -90, -300, 0, -240); ctx.close_path(); _fill(ctx, c, 7)
        linha(ctx, [(96, -90), (60, -42)], 18, c2)
        linha(ctx, [(0, -236), (10, -300)], 20, INK); linha(ctx, [(0, -236), (10, -300)], 9, OURO_E if g else hexc("#7A4A2A"))
        elip(ctx, 58, -286, 52, 24, folha, 5, rot=-0.45)
        elip(ctx, -86, -180, 26, 40, OURO_L if g else hexc("#FF9AA2"), rot=0.6)
        if g:
            brilho4(ctx, 110, -230, 36); brilho4(ctx, -120, -70, 24)
    _sobe_ouro(ctx, st.get("ouro", 0), 10, -312, d)
    return {"corpo": (-165, -312, 165, 5)}


def desenha_coluna(ctx, st, t, pal, seed):
    """Coluna grande do palácio; origem na base; 1200 x 260."""
    def d(g):
        c, c2, cap = (OURO, OURO_E, OURO_L) if g else (TEAL, TEAL_E, CREAM)
        ret(ctx, -110, -1100, 220, 1050, c, lw=7)
        for x in (-66, -8, 50):
            ret(ctx, x, -1070, 26, 990, c2, r=13)
        ret(ctx, -165, -1180, 330, 90, cap, r=28, lw=7)
        ret(ctx, -145, -78, 290, 80, cap, r=18, lw=7)
        if g:
            ret(ctx, -94, -1050, 14, 950, OURO_L, r=7)
            for x, y, s in ((-140, -900, 40), (150, -620, 30), (-130, -300, 26)):
                brilho4(ctx, x, y, s)
    _sobe_ouro(ctx, st.get("ouro", 0), 0, -1180, d)
    return {"corpo": (-165, -1180, 165, 0)}


def desenha_pedestal(ctx, st, t, pal, seed):
    """Mesinha/pedestal onde ficam rosa e maçã; origem no tampo."""
    ret(ctx, -60, 20, 120, 640, CREAM, r=10, lw=6)
    for x in (-28, 10):
        ret(ctx, x, 70, 16, 560, hexc("#E3D6C0"), r=8)
    ret(ctx, -190, -6, 380, 56, CORAL, r=20, lw=6)
    return {"corpo": (-190, -6, 190, 660)}


def desenha_bau(ctx, st, t, pal, seed):
    """Baú aberto cheio de moedas; origem na base; ~440 x 330."""
    mad, mad_e = hexc("#8A5A3A"), hexc("#6B4128")
    ctx.new_path(); ctx.move_to(-200, -190); ctx.curve_to(-200, -390, 200, -390, 200, -190); ctx.close_path(); _fill(ctx, mad_e, 7)   # tampa aberta
    ctx.new_path(); ctx.move_to(-168, -196); ctx.curve_to(-168, -340, 168, -340, 168, -196); ctx.close_path(); _fill(ctx, NAVY2, 4)
    r = random.Random(4)
    for i in range(46):
        x = r.uniform(-165, 165); y = -170 - r.random() * (80 - abs(x) * .35)
        elip(ctx, x, y, 28, 18, OURO if i % 3 else OURO_L, 4)
    ret(ctx, -210, -180, 420, 180, mad, r=20, lw=7)
    for x in (-150, 120):
        ret(ctx, x, -180, 34, 180, OURO_E, lw=5)
    ret(ctx, -34, -170, 68, 76, OURO, r=14, lw=5); elip(ctx, 0, -138, 10, 12, INK)
    for i in range(3):
        brilho4(ctx, -110 + i * 110, -240 - (i % 2) * 20, 24 * max(0, math.sin(t * 3 + i * 2)))
    return {"corpo": (-210, -345, 210, 0)}


def desenha_vaso(ctx, st, t, pal, seed):
    """Vaso grande do salão (a Pipo se esconde atrás); origem na base; ~230 x 270."""
    c = hexc(st.get("cor", "#F05D4E"))
    c2 = mix(c, INK, 0.2)
    ctx.new_path(); ctx.move_to(-70, -220); ctx.curve_to(-150, -170, -130, -50, -70, 0); ctx.line_to(70, 0); ctx.curve_to(130, -50, 150, -170, 70, -220); ctx.close_path()
    _fill(ctx, c, 7)
    ret(ctx, -92, -254, 184, 40, c, r=14, lw=7)
    ret(ctx, -106, -132, 212, 28, c2)
    for x in (-60, 0, 60):
        elip(ctx, x, -118, 10, 10, OURO)
    return {"corpo": (-120, -254, 120, 0)}


def desenha_arvore(ctx, st, t, pal, seed):
    """Árvore do jardim; origem na base. `roxo` 0..1 = brilho roxo atrás."""
    k = cl(st.get("roxo", 0))
    if k > 0.01:
        for rr, a in ((330, .25), (240, .35), (160, .5)):
            elip(ctx, 20, -470, rr * (0.9 + 0.1 * math.sin(t * 5)) * k, rr * 1.2 * k, hexc("#A45BE0"), a=a * k)
    ret(ctx, -34, -330, 68, 335, hexc("#7A4A33"), r=14, lw=6)
    for x, y, r in ((-80, -420, 105), (85, -430, 110), (0, -540, 130)):
        elip(ctx, x, y, r + 6, r + 6, INK)
    for x, y, r in ((-80, -420, 105), (85, -430, 110), (0, -540, 130)):
        elip(ctx, x, y, r, r, TEAL_E)
    elip(ctx, -30, -580, 52, 34, TEAL, rot=-0.4)
    if k > 0.3:
        for i in range(6):
            a = t * 1.5 + i * 1.05
            brilho4(ctx, 230 * math.cos(a), -460 + 250 * math.sin(a), 24 * k, 1, hexc("#E8C9FF"))
    return {"corpo": (-200, -680, 200, 0)}


def desenha_deus(ctx, st, t, pal, seed):
    """O deus do vinho: silhueta alta de manto roxo, coroa de folhas, olhos acesos, mão aberta estendida para a esquerda. Origem nos pés; ~1000 px."""
    c, c2 = hexc("#4B2A78"), hexc("#3A1F61")
    for rr, a in ((430, .16), (330, .22), (230, .3)):
        elip(ctx, 0, -560, rr * (1 + .03 * math.sin(t * 3)), rr * 1.45, hexc("#B67CF0"), a=a)
    ctx.new_path(); ctx.move_to(-110, -690); ctx.curve_to(-60, -740, 60, -740, 110, -690)
    ctx.curve_to(150, -520, 140, -300, 210, 0); ctx.line_to(-200, 0); ctx.curve_to(-130, -300, -150, -520, -110, -690); ctx.close_path(); _fill(ctx, c, 7)
    for x0, x1 in ((-40, -90), (30, 40), (80, 140)):
        linha(ctx, [(x0, -560), (x1, -30)], 18, c2)
    S_, E_, Wr = (-90, -650), (-190, -500), (-290, -540 + math.sin(t * 2.2) * 8)
    linha(ctx, [S_, E_, Wr], 92, INK); linha(ctx, [S_, E_, Wr], 80, c)
    mao(ctx, Wr[0], Wr[1], math.radians(192), 52, "aberta", 0.0, hexc("#C79AF2"))
    ret(ctx, -34, -770, 68, 60, hexc("#7E52B5"), r=18, lw=5)
    elip(ctx, 0, -832, 80, 92, hexc("#7E52B5"), 7)
    ctx.new_path(); ctx.arc(0, -840, 86, math.pi * .92, math.pi * 2.08); ctx.set_line_width(34); ctx.set_source_rgb(*c2); ctx.stroke()
    for sx in (-1, 1):
        elip(ctx, sx * 30, -832, 15, 9, OURO_L)
    ctx.new_path(); ctx.arc(0, -805, 28, 0.5, math.pi - 0.5); ctx.set_line_width(7); ctx.set_source_rgb(*OURO_L); ctx.stroke()
    for i in range(9):                                          # coroa de folhas
        a = math.pi * (1.02 + i * 0.12)
        elip(ctx, 92 * math.cos(a), -845 + 92 * math.sin(a), 34, 15, TEAL if i % 2 else TEAL_L, 4, rot=a + 1.0)
    brilho4(ctx, Wr[0] - 70, Wr[1] - 80, 46 + 10 * math.sin(t * 6))
    for i in range(5):
        u = (t * 0.5 + i / 5) % 1
        brilho4(ctx, Wr[0] - 70 + 60 * math.sin(i * 2.1), Wr[1] - 60 - u * 200, 20 * (1 - u), 1, OURO_L)
    return {"corpo": (-340, -940, 210, 0)}


def desenha_porta(ctx, st, t, pal, seed):
    """Porta dupla grande; origem na soleira; 620 x 1050. `abre` 0..1 (luz entra)."""
    a = cl(st.get("abre", 0))
    ctx.new_path(); ctx.move_to(-330, 0); ctx.line_to(-330, -740); ctx.curve_to(-330, -1140, 330, -1140, 330, -740); ctx.line_to(330, 0); ctx.close_path(); _fill(ctx, OURO_E, 8)

    def vao():
        ctx.new_path(); ctx.move_to(-285, 0); ctx.line_to(-285, -730); ctx.curve_to(-285, -1080, 285, -1080, 285, -730); ctx.line_to(285, 0); ctx.close_path()
    vao(); _fill(ctx, hexc("#FFF6D6"), 6)
    ctx.save(); vao(); ctx.clip()
    ret(ctx, -300, -230, 600, 240, hexc("#BFE3DA"))
    for sx in (-1, 1):
        w = 285 * (1 - 0.86 * a)
        x0 = -285 if sx < 0 else 285 - w
        ret(ctx, x0, -1100, w, 1105, OURO, lw=7)
        if w > 80:
            for y in (-820, -520, -240):
                ret(ctx, x0 + w * .15, y, w * .7, 210, OURO_E, r=16, lw=4)
        elip(ctx, x0 + (w - 26 if sx < 0 else 26), -420, 15, 15, OURO_L, 4)
    ctx.restore()
    if a > 0.05:
        poli(ctx, [(-250, 0), (250, 0), (520, 520), (-520, 520)], hexc("#FFF6D6"), 0, 0.45 * a)
    return {"corpo": (-330, -1040, 330, 0)}


def desenha_brilhos(ctx, st, t, pal, seed):
    """Faíscas em volta de um ponto: `raio`, `qtd`, `k` 0..1 (intensidade). `per` = período total do vídeo (para o loop fechar)."""
    r = random.Random(seed % 97 if not st.get("semente") else st["semente"]); k = cl(st.get("k", 1)); R = st.get("raio", 180)
    per = st.get("per")
    for i in range(st.get("qtd", 8)):
        a, d = r.random() * 6.283, R * (0.35 + 0.65 * r.random())
        fase = (2 * math.pi * round(per * 0.9) * t / per) if per else t * 5.6
        s = (14 + 26 * r.random()) * (0.55 + 0.45 * math.sin(fase + i * 1.9)) * k
        brilho4(ctx, d * math.cos(a), d * math.sin(a) * .8, s)
    return {"corpo": (-R, -R, R, R)}


def desenha_cartela(ctx, st, t, pal, seed):
    """Cartela pequena de capítulo: `cap` (CAPÍTULO 1) e `sub` (O PEDIDO)."""
    w, h = 520, 168
    ret(ctx, -w / 2, -h / 2, w, h, NAVY, r=36)
    ret(ctx, -w / 2 + 10, -h / 2 + 10, w - 20, h - 20, NAVY, r=28)
    ctx.set_source_rgb(*OURO); ctx.set_line_width(6); ctx.stroke()
    ctx.new_path()
    ret(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, NAVY, r=28)
    b1 = texto(ctx, st.get("cap", "CAPÍTULO 1"), 0, -28, 54, cor=OURO, contorno=None, sombra=False, max_w=w - 60)
    b2 = texto(ctx, st.get("sub", ""), 0, 36, 50, cor=CREAM, contorno=None, sombra=False, max_w=w - 60)
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2), "texto": (-w / 2, -h / 2, w / 2, h / 2)}


# ================================================================ na mão do humano (item_d / item_e) e acessórios
def _pao(ctx, g):
    c, c2 = (OURO, OURO_E) if g else (hexc("#D9974F"), hexc("#B8742F"))
    elip(ctx, 0, 0, 74, 46, c, 5)
    for x in (-34, 0, 34):
        linha(ctx, [(x - 12, -24), (x + 10, -2)], 10, c2)
    if g:
        elip(ctx, -34, -22, 20, 8, OURO_L); brilho4(ctx, 52, -40, 28); brilho4(ctx, -66, 18, 18)


def _taca(ctx, g):
    copo, agua = (OURO, OURO_L) if g else (hexc("#E8F6FB"), hexc("#58BEEA"))
    base = OURO if g else hexc("#C9CED8")
    ret(ctx, -9, -8, 18, 54, base, r=6, lw=4)
    elip(ctx, 0, 46, 40, 11, base, 4)
    ctx.new_path(); ctx.move_to(-48, -94); ctx.curve_to(-48, -20, -26, -4, 0, -4); ctx.curve_to(26, -4, 48, -20, 48, -94); ctx.close_path(); _fill(ctx, copo, 5)
    ctx.save(); ctx.new_path(); ctx.move_to(-44, -72); ctx.curve_to(-42, -20, -24, -9, 0, -9); ctx.curve_to(24, -9, 42, -20, 44, -72); ctx.close_path(); _fill(ctx, agua); ctx.restore()
    elip(ctx, 0, -94, 48, 12, agua if g else copo, 5)
    if g:
        brilho4(ctx, 44, -112, 30); brilho4(ctx, -52, -40, 18)


def desenha_pao(ctx, st, t, pal, seed):
    _sobe_ouro(ctx, st.get("ouro", 0), 48, -48, lambda g: _pao(ctx, g))
    return {"corpo": (-74, -46, 74, 46)}


ITENS = ("moeda", "pao", "taca")


def item(ctx, nome, x, y, st, pele, r, seed):
    """Objeto na MÃO do humano: desenhado no pulso e os dedos por cima (a mão fica visivelmente no objeto). `item_ouro` 0..1."""
    ctx.save(); ctx.translate(x, y)
    k = cl(st.get("item_ouro", 0))
    if nome == "moeda":
        elip(ctx, 0, -r - 20, 34, 34, OURO, 5); elip(ctx, 0, -r - 20, 20, 20, OURO_E); brilho4(ctx, 22, -r - 44, 20)
        dedos = [(-6, -r + 4), (10, -r + 8)]
    elif nome == "pao":
        ctx.translate(-6, -14); ctx.rotate(-0.15)
        _sobe_ouro(ctx, k, 48, -48, lambda g: _pao(ctx, g))
        dedos = [(-8, 36), (16, 34), (40, 28)]
    else:
        ctx.translate(0, -6)
        _sobe_ouro(ctx, k, 50, -108, lambda g: _taca(ctx, g))
        dedos = [(-4, 6), (-4, 21), (-4, 36)]
    pm = mix(pele, OURO, cl(st.get("mao_ouro", 0)))
    for dx, dy in dedos:
        elip(ctx, dx, dy, r * .55, 9, pm, 3.5, rot=0.1)
    ctx.restore()


def manto_tras(ctx, P, cor, t):
    ow, sy, chao = P["ow"], P["sy"], P["chao"]
    b = math.sin(t * 2.0) * 7
    ctx.new_path(); ctx.move_to(-ow * .9, sy - 2)
    ctx.curve_to(-ow * 1.5, sy + 70, -ow * 1.45, chao - 220, -ow * 1.7 + b, chao + 4)
    ctx.curve_to(-ow * .6, chao - 26, ow * .6, chao + 26, ow * 1.7 + b, chao + 4)
    ctx.curve_to(ow * 1.45, chao - 220, ow * 1.5, sy + 70, ow * .9, sy - 2); ctx.close_path(); _fill(ctx, cor, 6)
    for sx in (-1, 1):
        linha(ctx, [(sx * ow * 1.18, sy + 130), (sx * ow * 1.38 + b, chao - 40)], 10, mix(cor, INK, 0.22))


def tunica(ctx, P, cor, ate, joelhos=0.0):
    cw, hw, sy, hy = P["cw"], P["hw"], P["sy"], P["hy"]
    meio = (sy + hy) / 2
    larg = hw * 1.45
    k_ = cl(joelhos)
    larg *= 1 + 0.22 * k_                                   # de joelhos: o pano abre um pouco ao tocar o chão
    ctx.new_path(); ctx.move_to(-cw * 1.04, meio + 18); ctx.line_to(cw * 1.04, meio + 18)
    ctx.curve_to(hw * 1.15, hy, hw * 1.2, hy + 40, larg, ate); ctx.line_to(-larg, ate)
    ctx.curve_to(-hw * 1.2, hy + 40, -hw * 1.15, hy, -cw * 1.04, meio + 18); ctx.close_path(); _fill(ctx, cor, 5)
    for k in (-0.45, 0.1, 0.55):
        linha(ctx, [(k * hw * .7, hy + 14), (k * larg, ate - 22 - 50 * k_)], 6, mix(cor, INK, 0.2))
    ret(ctx, -larg, ate - 26, larg * 2, 24, OURO, r=8, lw=4)
    if k_ > 0.3:                                            # dois joelhos dobrados sob o pano, apoiados no chão
        q = (k_ - 0.3) / 0.7
        for sx in (-1, 1):
            x0, x1 = sx * 5, sx * hw * 1.12
            y = ate - 2
            ctx.new_path(); ctx.move_to(x0, y - 44 * q)
            ctx.curve_to(x0 + sx * hw * .18, y - 82 * q, x1 - sx * hw * .12, y - 82 * q, x1, y - 34 * q)
            ctx.curve_to(x1 + sx * 14, y + 4, x1 - sx * 18, y + 14 * q, x1 - sx * 40, y + 12 * q)
            ctx.line_to(x0 + sx * 22, y + 12 * q); ctx.curve_to(x0, y + 10 * q, x0, y - 12, x0, y - 44 * q); ctx.close_path()
            _fill(ctx, mix(cor, (1, 1, 1), 0.07), 5)
            linha(ctx, [(x0 + sx * 24, y - 6), ((x0 + x1) / 2, y - 14 * q), (x1 - sx * 26, y - 8)], 6, mix(cor, INK, 0.25))
    ret(ctx, -cw * 1.08, meio + 8, cw * 2.16, 24, OURO, r=8, lw=4)


def saia_menina(ctx, P, cor, t):
    """Saia simples em A para criança (a saia midi do adulto fica ondulada demais no corpo curto)."""
    cw, hw, sy, hy, chao = P["cw"], P["hw"], P["sy"], P["hy"], P["chao"]
    meio = (sy + hy) / 2 + 10
    yb = hy + (chao - hy) * 0.6
    b = math.sin(t * 5) * 5
    ctx.new_path(); ctx.move_to(-cw * .98, meio); ctx.line_to(cw * .98, meio)
    ctx.curve_to(hw * 1.2, hy, hw * 1.45 + b, yb - 40, hw * 1.7 + b, yb)
    ctx.curve_to(hw * .6, yb + 20, -hw * .6, yb + 20, -hw * 1.7 + b, yb)
    ctx.curve_to(-hw * 1.45 + b, yb - 40, -hw * 1.2, hy, -cw * .98, meio); ctx.close_path(); _fill(ctx, cor, 5)
    for k in (-.5, .1, .6):
        linha(ctx, [(k * hw * .7, hy), (k * hw * 1.6 + b, yb - 8)], 5, mix(cor, INK, 0.2))
    ret(ctx, -cw * 1.02, meio - 8, cw * 2.04, 18, mix(cor, INK, 0.18), r=7, lw=4)


def gola_manto(ctx, P):
    ow, sy, nw = P["ow"], P["sy"], P["nw"]
    ctx.new_path(); ctx.move_to(-ow * 1.0, sy + 20); ctx.curve_to(-ow * .7, sy - 22, -nw - 10, sy - 20, -nw - 4, sy - 8)
    ctx.curve_to(-nw * .4, sy + 52, nw * .4, sy + 52, nw + 4, sy - 8)
    ctx.curve_to(nw + 10, sy - 20, ow * .7, sy - 22, ow * 1.0, sy + 20)
    ctx.curve_to(ow * .6, sy + 36, nw, sy + 78, 0, sy + 80); ctx.curve_to(-nw, sy + 78, -ow * .6, sy + 36, -ow * 1.0, sy + 20); ctx.close_path()
    _fill(ctx, CREAM, 5)
    for x, y in ((-ow * .7, sy + 10), (-ow * .36, sy + 38), (ow * .36, sy + 38), (ow * .7, sy + 10)):
        elip(ctx, x, y, 5, 10, NAVY)
    elip(ctx, 0, sy + 66, 17, 17, OURO, 5)


def coroa(ctx, P):
    rx, ry, hc = P["rx"], P["ry"], P["hc"]
    y = hc - ry * 0.88
    w = rx * 0.82
    poli(ctx, [(-w, y), (-w * 1.12, y - 80), (-w * .52, y - 42), (0, y - 104), (w * .52, y - 42), (w * 1.12, y - 80), (w, y)], OURO, 6)
    ret(ctx, -w - 4, y - 14, 2 * w + 8, 28, OURO_E, r=10, lw=5)
    for x, yy in ((-w * 1.12, y - 80), (0, y - 104), (w * 1.12, y - 80)):
        elip(ctx, x, yy, 10, 10, OURO_L, 4)
    for x, c in ((-w * .5, CORAL), (0, TEAL_L), (w * .5, CORAL)):
        elip(ctx, x, y, 9, 8, c, 3)


DESENHOS = {"mi_braco": desenha_braco, "mi_menina_costas": desenha_menina_costas, "mi_rosa": desenha_rosa, "mi_maca": desenha_maca,
            "mi_coluna": desenha_coluna, "mi_pedestal": desenha_pedestal, "mi_bau": desenha_bau, "mi_vaso": desenha_vaso, "mi_arvore": desenha_arvore,
            "mi_deus": desenha_deus, "mi_porta": desenha_porta, "mi_brilhos": desenha_brilhos, "mi_cartela": desenha_cartela, "mi_pao": desenha_pao}
BASE_SOMBRA = {"mi_bau": (0, 230), "mi_vaso": (0, 130), "mi_deus": (0, 220)}
CENARIOS = {"midas_salao": (fundo_salao, None), "midas_jardim": (fundo_jardim, None), "midas_jantar": (fundo_jantar, frente_jantar)}


def registra(B, C2, base_sombra):
    import misto_cen
    B.DESENHOS.update(DESENHOS)
    base_sombra.update(BASE_SOMBRA)
    for nome, (f, fr) in CENARIOS.items():
        d = dict(fundo=f, ancoras={})
        if fr:
            d["frente"] = fr
        C2.CENARIOS[nome] = d
        C2.ASSENTOS[nome] = set()
        C2.HALOS[nome] = []
        misto_cen.CENAS[nome] = (f, fr)
