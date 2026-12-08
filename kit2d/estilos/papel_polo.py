"""Lugar `polo` e objetos de PAPEL RECORTADO para o H de 08/12 (Amundsen e o suor que congela): platô polar de papel branco e azul-gelo com sastrugi
(cristas de neve em festão), mais uma rua de inverno (painel da academia, T8) e o painel dourado do Ártico (T10).
Escolha do lugar: cena["lugar"] = "polo: <variante> ..." ou "rua: ...". Variantes do polo (1ª palavra depois dos ":"): dia | noite | amanhecer | outubro | nublado | artico | polo.
Registrado em papel_recortado.py (PP.tipo / PP.FUNDOS / PP.OBJETOS / PP.BASE_SOMBRA), no mesmo molde do papel_natal.py.
Objetos: origem no CENTRO da base (BASE_SOMBRA y=0) salvo os `parede=True` (centro); altura nativa em px de mundo (escala 1,0) na docstring.
Sem texto desenhado nos objetos (texto vai por elemento `texto` {en, pt})."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, CHAO_Y, papel, festao, colina, hexc, mix, escurece, clareia
from estilo import pts_elipse

LUGARES = ("polo", "rua")
_R = ("dia", "noite", "amanhecer", "outubro", "nublado", "artico", "polo")


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else None


def variante(cena):
    """Variante do polo: 1ª palavra depois dos ':' do lugar (padrao dia)."""
    lg = ((cena or {}).get("lugar") or "").lower()
    if ":" not in lg:
        return "dia"
    pal = lg.split(":", 1)[1].strip().replace("-", " ").split()
    return pal[0].strip(".,;()") if pal and pal[0].strip(".,;()") in _R else "dia"


def R(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def P(ctx, pts, cor, seed=1, off=(6, 8), alpha=0.26, amp=0, suave=False, **kw):
    return papel(ctx, pts, cor, seed, off=off, alpha=alpha, amp=amp, suave=suave, **kw)


# ----------------------------------------------------------------------------- paletas do polo
PAL = {
    #           ceu topo   ceu horizonte  cume 1     cume 2     chao 1     chao 2     chao 3     chao 4     sombra
    "dia":       ("#7DBEE6", "#E4F3FA", "#C9DDEC", "#DCEAF4", "#F7FBFE", "#E3EFF8", "#CFE3F1", "#BBD6EA", 0.30),
    "outubro":   ("#62B8EC", "#DDF1FB", "#D2E4F1", "#E4F0F8", "#FFFFFF", "#EAF4FB", "#D5E8F4", "#C2DCEE", 0.26),
    "noite":     ("#0E1535", "#2A3A72", "#26356A", "#34467F", "#3F5290", "#34457F", "#2B3A6E", "#22305E", 0.35),
    "amanhecer": ("#A89AD6", "#F8D9CC", "#BDB0DC", "#D2C6E6", "#EAE4F4", "#D9D5EC", "#C8C9E6", "#B7BCE0", 0.28),
    "nublado":   ("#7C8EA6", "#BCC9D6", "#A9B8C8", "#BCC9D6", "#DCE5EE", "#CBD7E3", "#B9C8D8", "#A8B9CC", 0.30),
    "artico":    ("#F2B95F", "#FBE3AA", "#F0C985", "#F6D9A0", "#FFF6E0", "#FBEBCB", "#F2DDB4", "#E8CF9F", 0.26),
    "polo":      ("#86C6EA", "#E8F5FB", "#CFE1EF", "#E1EDF6", "#FFFFFF", "#F1F7FC", "#E2EEF8", "#D2E5F3", 0.22),
}


def _ceu(ctx, t, c0, c1):
    K.gradiente_v(ctx, -MARG, CHAO_Y + 4, c0, c1)
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CHAO_Y + MARG); ctx.clip(); K.aplica_grao(ctx, 0.55); ctx.restore()


def _sol(ctx, t, x, y, r, cor="#FFE9A8", meio=False):
    ctx.save(); ctx.translate(x, y)
    if meio:                                         # nasce atras do horizonte (amanhecer): recorta acima do chao
        ctx.rectangle(-400, -400, 800, 400 + (CHAO_Y - y) - 4); ctx.clip()
    ctx.rotate(t * 0.10)
    raios = []
    for i in range(14):
        a0, a1 = i * math.tau / 14, (i + 0.5) * math.tau / 14
        raios += [(math.cos(a0) * r * 1.65, math.sin(a0) * r * 1.65), (math.cos(a1) * r * 1.15, math.sin(a1) * r * 1.15)]
    P(ctx, raios, mix(hexc(cor), hexc("#FFB347"), 0.3), 3, off=(5, 8), alpha=0.18)
    P(ctx, pts_elipse(0, 0, r, r, 26), cor, 4, off=(4, 6), alpha=0.22, amp=0.6, suave=True)
    ctx.restore()


def _nuvem(ctx, x, y, s, cor="#FFFFFF", seed=1):
    pts = [(-110, 20), (-120, -10), (-80, -34), (-62, -66), (-14, -80), (30, -62), (62, -74), (104, -44), (122, -8), (112, 22)]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    P(ctx, pts, cor, seed, off=(8, 12), alpha=0.2, amp=1.0, suave=True)
    ctx.restore()


def _cumes(ctx, c1, c2, noite=False):
    """Duas cordilheiras de papel no horizonte (gelo): recortes triangulares."""
    P(ctx, colina(-MARG, W + MARG, CHAO_Y + 10, CHAO_Y - 150, 0.7), c1, 21, off=(0, -6), alpha=0.18, amp=2, suave=True)
    pts = [(-MARG, CHAO_Y + 10)]
    xs = [(-120, 70), (40, 160), (170, 90), (330, 190), (520, 110), (700, 210), (880, 100), (1010, 170), (1200, 80)]
    for x, h in xs:
        pts += [(x, CHAO_Y - h)]
    pts += [(W + MARG, CHAO_Y + 10)]
    P(ctx, pts, c2, 22, off=(0, -5), alpha=0.16, amp=0)


def _chao(ctx, v, p, sastrugi=True):
    """Chao em camadas de festao (sastrugi): do horizonte para frente, cada camada mais clara/azul."""
    P(ctx, R(-MARG, CHAO_Y - 4, W + MARG, H + MARG), p[4], 30, off=(0, 0), alpha=0, grao=0.5, borda=False)
    if not sastrugi:
        for i, (y, rr) in enumerate(((CHAO_Y + 150, 14), (CHAO_Y + 420, 18))):
            P(ctx, festao(-MARG, W + MARG, y, rr, n=9, base=H + MARG), p[5 + i], 40 + i, off=(0, -8), alpha=p[8], amp=1.2)
        return
    cam = ((CHAO_Y + 70, 26, 9, p[5]), (CHAO_Y + 210, 34, 8, p[6]), (CHAO_Y + 400, 40, 7, p[7]), (CHAO_Y + 640, 48, 6, p[5]),
           (CHAO_Y + 880, 56, 5, p[6]))
    for i, (y, rr, n, cor) in enumerate(cam):
        P(ctx, festao(-MARG, W + MARG, y, rr, n=n + i % 2, base=H + MARG), cor, 40 + i, off=(0, -10), alpha=p[8], amp=1.6)


def _tiras_vento(ctx, t, n=14, y0=0, y1=None, alpha=0.8, vel=260, cor=(1, 1, 1)):
    """Neve soprando em tiras de papel finas, da direita para a esquerda."""
    y1 = y1 or H
    for i in range(n):
        x = W + 160 - ((i * 211 + t * (vel + 40 * (i % 4))) % (W + 420))
        y = y0 + ((i * 137 + 60 * math.sin(t * 1.3 + i)) % (y1 - y0))
        w = 80 + (i * 29) % 70
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.06)
        ctx.rectangle(0, 0, w, 5); ctx.set_source_rgba(*cor, alpha * (0.5 + 0.5 * ((i % 3) / 2))); ctx.fill()
        ctx.restore()


def _estrelas(ctx, t):
    for i in range(18):
        x = (i * 211 + 90) % W; y = (i * 137) % int(CHAO_Y * 0.55) + 70
        s = 7 + (i % 3) * 3 + 2 * math.sin(t * 2 + i)
        pts = [(x + math.cos(a * math.pi / 4 - math.pi / 2) * (s if a % 2 == 0 else s * 0.4), y + math.sin(a * math.pi / 4 - math.pi / 2) * (s if a % 2 == 0 else s * 0.4)) for a in range(8)]
        P(ctx, pts, "#E9EEFF", i, off=(1, 2), alpha=0.2)


def _igloo(ctx, x, y, r, cor="#FFFFFF", seed=1):
    dome = [(x + math.cos(math.pi + a * math.pi / 12) * r, y - math.sin(a * math.pi / 12) * r * 0.78) for a in range(13)]
    P(ctx, dome + [(x + r, y), (x - r, y)], cor, seed, off=(6, 8), alpha=0.22, amp=0.6, suave=True)
    for k in range(3):                                   # fiadas de blocos
        yy = y - (k + 1) * r * 0.2
        ctx.move_to(x - r * (0.92 - 0.2 * k), yy); ctx.line_to(x + r * (0.92 - 0.2 * k), yy); ctx.set_source_rgba(0.45, 0.55, 0.7, 0.35); ctx.set_line_width(2.4); ctx.stroke()
    P(ctx, [(x - r * 0.2, y), (x - r * 0.2, y - r * 0.32), (x + r * 0.2, y - r * 0.32), (x + r * 0.2, y)], "#8B6B4A", seed + 1, off=(2, 3), alpha=0.2, borda=False)


def fundo_polo(ctx, t, cena):
    v = variante(cena)
    p = PAL[v]
    _ceu(ctx, t, p[0], p[1])
    if v == "noite":
        _estrelas(ctx, t)
    elif v == "dia":
        ctx.save(); ctx.translate(210, CHAO_Y - 210); _sol(ctx, t, 0, 0, 64); ctx.restore()      # sol baixo a esquerda
        for i, (x, y, s) in enumerate(((560, 330, 0.9), (940, 520, 0.7))):
            _nuvem(ctx, (x + t * 9) % (W + 360) - 180, y, s, "#FFFFFF", 10 + i)
    elif v == "outubro":
        _sol(ctx, t, 810, 430, 90)
        for i, (x, y, s) in enumerate(((180, 520, 0.8), (620, 300, 0.7))):
            _nuvem(ctx, (x + t * 12) % (W + 360) - 180, y, s, "#FFFFFF", 10 + i)
    elif v == "amanhecer":
        _sol(ctx, t, 300, CHAO_Y - 4, 90, "#FFD9A6", meio=True)
        for i, (x, y, s) in enumerate(((700, 420, 1.0), (140, 600, 0.7))):
            _nuvem(ctx, (x + t * 7) % (W + 360) - 180, y, s, "#F6D6E6", 10 + i)
    elif v == "nublado":
        for i, (x, y, s) in enumerate(((140, 260, 2.0), (520, 360, 2.4), (940, 250, 2.1), (300, 560, 1.7), (800, 640, 1.8))):
            _nuvem(ctx, (x + t * 8) % (W + 520) - 260, y, s, "#9FB0C4" if i % 2 else "#B7C4D2", 10 + i)
    elif v == "polo":
        _sol(ctx, t, 780, 520, 70)
    _cumes(ctx, p[2], p[3], v == "noite")
    if v == "artico":
        for i, (x, r) in enumerate(((220, 120), (460, 80), (820, 140))):
            _igloo(ctx, x, CHAO_Y + 22 + (i % 2) * 14, r, "#FFFFFF", 50 + i)
    _chao(ctx, v, p, sastrugi=v != "polo")
    if v in ("noite", "nublado", "amanhecer"):
        _tiras_vento(ctx, t, 16 if v == "noite" else 8, 0, H, 0.85 if v == "noite" else 0.6, 420 if v == "noite" else 200)
    ctx.save(); ctx.rectangle(-MARG, CHAO_Y, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.14, (0.05, 0.1, 0.25)); ctx.restore()


def pos_polo(ctx, t, camada, cena=None):
    v = variante(cena)
    if camada == "fundo":
        if v == "noite":
            K.vinheta(ctx, 0.30, (0.0, 0.02, 0.12))
        else:
            K.vinheta(ctx, 0.16, (0.05, 0.1, 0.25))
    elif camada == "primeiro_plano":
        if v == "artico":
            _moldura(ctx, cena, "#D9A441", "#FFF3D0")
        elif v in ("noite", "nublado"):                                  # neve soprando por cima do chao, na frente
            _tiras_vento(ctx, t + 3.1, 7, int(H * 0.72), H, 0.55, 520 if v == "noite" else 260)
        else:
            topo = H * 0.965
            P(ctx, festao(-MARG, W + MARG, topo, 30, n=11, base=H + MARG), PAL[v][6] if v in PAL else "#CFE3F1", 33, off=(0, -8), alpha=0.22, amp=1.4)


def _moldura(ctx, cena, cor, cor2):
    """Moldura de painel de papel (lembranca/inset): borda ao redor do QUADRO VISIVEL da camera estatica da cena (zoom, cx, cy)."""
    z = float((cena or {}).get("zoom", 1.0) or 1.0); cx = float((cena or {}).get("cx", 0.5)); cy = float((cena or {}).get("cy", 0.5))
    hw, hh = W / (2 * z), H / (2 * z)
    x0, y0, x1, y1 = cx * W - hw, cy * H - hh, cx * W + hw, cy * H + hh
    b = 34 / z; i = 12 / z
    P(ctx, R(x0 - 40, y0 - 40, x1 + 40, y0 + b), cor, 61, off=(0, 5), alpha=0.3)
    P(ctx, R(x0 - 40, y1 - b, x1 + 40, y1 + 40), cor, 62, off=(0, -5), alpha=0.3)
    P(ctx, R(x0 - 40, y0 - 40, x0 + b, y1 + 40), cor, 63, off=(5, 0), alpha=0.3)
    P(ctx, R(x1 - b, y0 - 40, x1 + 40, y1 + 40), cor, 64, off=(-5, 0), alpha=0.3)
    ctx.rectangle(x0 + b, y0 + b, x1 - x0 - 2 * b, y1 - y0 - 2 * b); ctx.set_source_rgba(*hexc(cor2), 0.9); ctx.set_line_width(max(2.0, i * 0.4)); ctx.stroke()


# ----------------------------------------------------------------------------- rua americana de inverno (painel T8)
def fundo_rua(ctx, t, cena):
    K.gradiente_v(ctx, -MARG, CHAO_Y, "#4B5C8C", "#E7B79C")
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CHAO_Y + MARG); ctx.clip(); K.aplica_grao(ctx, 0.55); ctx.restore()
    cores = ["#8E5B4A", "#6F7FA6", "#B5805A", "#5F6E8F", "#A06A52", "#7B8AB0"]
    x = -60; i = 0
    base = CHAO_Y + 40
    while x < W + 80:
        w = 150 + (i * 53) % 90; h = 420 + (i * 97) % 360
        P(ctx, R(x, base - h, x + w, base), cores[i % 6], 20 + i, off=(9, 8), alpha=0.28)
        P(ctx, festao(x - 4, x + w + 4, base - h, 14, n=3, base=base - h + 8), "#FFFFFF", 90 + i, off=(0, -4), alpha=0.16, amp=1.0)   # neve no telhado
        for jy in range(int(h // 100)):
            for jx in range(int(w // 62)):
                wx, wy = x + 20 + jx * 50, base - h + 40 + jy * 90
                acesa = (i + jx + jy) % 3 != 1
                P(ctx, R(wx, wy, wx + 32, wy + 46), "#FFD27A" if acesa else "#2F3B5E", 40 + i + jx, off=(2, 3), alpha=0.2, borda=False)
        x += w + 16; i += 1
    # calcada e rua com neve
    P(ctx, R(-MARG, CHAO_Y + 36, W + MARG, H + MARG), "#EEF3F8", 30, off=(0, 0), alpha=0, grao=0.5, borda=False)
    P(ctx, festao(-MARG, W + MARG, CHAO_Y + 110, 20, n=10, base=H + MARG), "#DDE7F1", 31, off=(0, -8), alpha=0.26, amp=1.4)
    P(ctx, R(-MARG, CHAO_Y + 640, W + MARG, H + MARG), "#B8C4D4", 32, off=(0, -8), alpha=0.26)        # meio-fio e rua
    # poste aceso
    px = 880
    P(ctx, R(px - 8, CHAO_Y - 380, px + 8, CHAO_Y + 70), "#2B3350", 70, off=(5, 6), alpha=0.25)
    P(ctx, R(px - 60, CHAO_Y - 392, px + 8, CHAO_Y - 376), "#2B3350", 71, off=(3, 4), alpha=0.25)
    g = cairo.RadialGradient(px - 52, CHAO_Y - 360, 4, px - 52, CHAO_Y - 360, 190)
    g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.55); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.set_source(g); ctx.arc(px - 52, CHAO_Y - 360, 190, 0, math.tau); ctx.fill()
    P(ctx, pts_elipse(px - 52, CHAO_Y - 362, 22, 18, 12), "#FFE9A8", 72, off=(1, 2), alpha=0.15, borda=False, suave=True)
    _neve_caindo(ctx, t)


def _neve_caindo(ctx, t, n=26):
    for i in range(n):
        k = 1 + i % 3
        x = (i * 97 + 31 * math.sin(t * 0.8 + i)) % W
        y = (i * 131 + t * 70 * k * 0.6) % H
        ctx.arc(x, y, 3 + k, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()


def pos_rua(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.22, (0.05, 0.05, 0.2))
    elif camada == "primeiro_plano":
        _moldura(ctx, cena, "#5A6C9E", "#DCE6F8")


FUNDOS = {"polo": (fundo_polo, pos_polo), "rua": (fundo_rua, pos_rua)}


# ============================================================================ OBJETOS
def treno(ctx, st, t, pal, seed):
    """Trenó de madeira carregado (caixas e lona), de lado, FRENTE para a ESQUERDA. Origem: base central. Altura nativa ~190, largura ~430."""
    ctx.save(); ctx.rotate(K.balanco(t, seed, 0.4, 0.8) * 0.2)
    for sx in (-1, 1):                                   # patins: tiras curvas com a ponta virada para cima na frente
        pts = [(-215, -62), (-200, -34), (-176, -10), (-140, -2), (190, -2), (206, -6), (206, -14), (190, -12), (-130, -12), (-168, -22), (-190, -44), (-204, -64)]
        P(ctx, pts if sx == 1 else [(x, y - 0) for x, y in pts], "#6B4527", seed + sx, off=(4, 5), alpha=0.26, amp=0.4, suave=False)
        break
    for x in (-150, -60, 40, 140):                       # montantes
        P(ctx, R(x - 7, -48, x + 7, -10), "#6B4527", seed + int(x), off=(2, 3), alpha=0.2, borda=False)
    P(ctx, R(-200, -66, 200, -46), "#8E5E34", seed + 3, off=(5, 6), alpha=0.28)                    # estrado
    for x in range(-160, 200, 80):
        ctx.move_to(x, -66); ctx.line_to(x, -46); ctx.set_source_rgba(0.2, 0.1, 0.05, 0.3); ctx.set_line_width(2.2); ctx.stroke()
    P(ctx, R(-170, -126, -66, -66), "#B88A58", seed + 4, off=(4, 5), alpha=0.26)                   # caixas
    P(ctx, R(-60, -108, 40, -66), "#A47A4B", seed + 5, off=(4, 5), alpha=0.26)
    for (x0, y0, x1, y1) in ((-170, -126, -66, -66), (-60, -108, 40, -66)):
        ctx.move_to(x0, (y0 + y1) / 2); ctx.line_to(x1, (y0 + y1) / 2); ctx.move_to((x0 + x1) / 2, y0); ctx.line_to((x0 + x1) / 2, y1)
        ctx.set_source_rgba(0.25, 0.12, 0.05, 0.35); ctx.set_line_width(2.4); ctx.stroke()
    lona = [(30, -66), (50, -126), (100, -178), (160, -168), (196, -120), (200, -66)]              # lona sobre a carga
    P(ctx, lona, "#D9CBA3", seed + 6, off=(5, 7), alpha=0.26, amp=0.6, suave=True)
    for a, b in (((70, -150), (100, -70)), ((130, -172), (150, -68))):
        ctx.move_to(*a); ctx.line_to(*b); ctx.set_source_rgba(0.35, 0.25, 0.15, 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-215, -62); ctx.curve_to(-250, -50, -270, -20, -300, -8)                           # corda de tracao (para os caes)
    ctx.set_source_rgba(0.35, 0.25, 0.15, 0.8); ctx.set_line_width(3.2); ctx.stroke()
    ctx.restore()
    return {"corpo": (-300, -180, 210, 0)}


def termometro(ctx, st, t, pal, seed):
    """Termometro de papel fincado na neve. `nivel` 0 a 1 (mercurio, 1 = cheio). Origem: base. Altura nativa ~320, largura ~110."""
    n = max(0.0, min(1.0, float(st.get("nivel", 1.0))))
    P(ctx, [(-34, 0), (-16, -24), (16, -24), (34, 0)], "#FFFFFF", seed, off=(4, 5), alpha=0.2, amp=0.5)          # montinho de neve
    P(ctx, R(-9, -40, 9, -8), "#6B4527", seed + 1, off=(3, 4), alpha=0.22, borda=False)                           # estaca
    corpo = [(-26, -300), (26, -300), (26, -120), (26, -60), (-26, -60), (-26, -120)]
    P(ctx, corpo, "#F7F3E3", seed + 2, off=(6, 7), alpha=0.28, amp=0.3)
    tubo = R(-8, -270, 8, -92)
    P(ctx, tubo, "#E6E1CC", seed + 3, off=(0, 0), alpha=0, borda=False)
    topo = -92 - (270 - 92) * n
    P(ctx, R(-5.5, topo, 5.5, -90), "#D9453A", seed + 4, off=(0, 0), alpha=0, borda=False)
    P(ctx, pts_elipse(0, -76, 17, 17, 16), "#D9453A", seed + 5, off=(2, 3), alpha=0.2, borda=False, suave=True)
    for i in range(10):                                                          # tracos da escala (sem numeros)
        y = -270 + i * 18
        ctx.move_to(12, y); ctx.line_to(22 if i % 3 == 0 else 18, y); ctx.set_source_rgba(0.2, 0.2, 0.3, 0.7); ctx.set_line_width(2.2); ctx.stroke()
    return {"corpo": (-40, -305, 40, 0)}


def barraca(ctx, st, t, pal, seed):
    """Barraca conica de lona clara, montada, com a abertura escura. Origem: base. Altura nativa ~300, largura ~330."""
    P(ctx, [(-150, 0), (-8, -300), (8, -300), (150, 0)], "#EAE0C8", seed, off=(8, 8), alpha=0.28, amp=0.5)
    P(ctx, [(0, -300), (150, 0), (40, 0)], "#D3C7A8", seed + 1, off=(0, 0), alpha=0, borda=False)               # lado na sombra
    P(ctx, [(-34, 0), (-8, -150), (14, -150), (40, 0)], "#3A2F3F", seed + 2, off=(0, 0), alpha=0, borda=False)  # entrada
    P(ctx, R(-3, -340, 3, -296), "#6B4527", seed + 3, off=(2, 2), alpha=0.2, borda=False)
    for x0, x1 in ((-150, -230), (150, 230)):                                                                   # cordas
        ctx.move_to(x0 * 0.4, -170); ctx.line_to(x1, 4); ctx.set_source_rgba(0.35, 0.25, 0.15, 0.7); ctx.set_line_width(2.4); ctx.stroke()
        P(ctx, R(x1 - 6, -4, x1 + 6, 8), "#6B4527", seed + 7, off=(1, 2), alpha=0.2, borda=False)
    return {"corpo": (-230, -340, 230, 0)}


def bandeira(ctx, st, t, pal, seed):
    """Mastro com bandeira vermelha de cruz azul-e-branca (a norueguesa), ondulando ao vento. Origem: base do mastro. Altura nativa ~520.
    `ondula` 0 a 1 (amplitude)."""
    on = max(0.0, min(1.0, float(st.get("ondula", 1.0))))
    P(ctx, R(-5, -520, 5, 0), "#6B4527", seed, off=(5, 5), alpha=0.25, borda=False)
    P(ctx, pts_elipse(0, -522, 9, 9, 10), "#D9A441", seed + 1, off=(2, 3), alpha=0.2, borda=False, suave=True)
    P(ctx, [(-30, 0), (-12, -26), (12, -26), (30, 0)], "#FFFFFF", seed + 2, off=(4, 4), alpha=0.2, amp=0.4)
    n = 10; Wf, Hf = 220, 140
    def Y(i):
        return math.sin(t * 3.2 - i * 0.7) * 9 * on * (i / n)
    def faixa(u0, u1, v0, v1, cor, s):
        pts = [(8 + Wf * (i / n) * (u1 - u0) + Wf * u0 * 1.0, -500 + Hf * v0 + Y(i + u0 * n)) for i in range(0, n + 1)]
        top = [(8 + Wf * (u0 + (u1 - u0) * i / n), -500 + Hf * v0 + Y(n * (u0 + (u1 - u0) * i / n))) for i in range(n + 1)]
        bot = [(8 + Wf * (u0 + (u1 - u0) * i / n), -500 + Hf * v1 + Y(n * (u0 + (u1 - u0) * i / n))) for i in range(n, -1, -1)]
        P(ctx, top + bot, cor, seed + s, off=(0, 0), alpha=0, borda=False)
    P(ctx, [(8 + Wf * i / n, -500 + Y(i)) for i in range(n + 1)] + [(8 + Wf * i / n, -500 + Hf + Y(i)) for i in range(n, -1, -1)],
      "#C8323C", seed + 3, off=(6, 8), alpha=0.25, amp=0)
    faixa(0.22, 0.46, 0.0, 1.0, "#FFFFFF", 4); faixa(0.0, 1.0, 0.36, 0.64, "#FFFFFF", 5)
    faixa(0.27, 0.41, 0.0, 1.0, "#2C4A8F", 6); faixa(0.0, 1.0, 0.43, 0.57, "#2C4A8F", 7)
    return {"corpo": (-40, -540, 250, 0)}


def cabana(ctx, st, t, pal, seed):
    """Cabana de madeira pequena (a base, Framheim) com chamine e fumaca. Origem: base. Altura nativa ~200, largura ~290."""
    P(ctx, R(-140, -110, 140, 0), "#9C6B40", seed, off=(7, 7), alpha=0.26, amp=0.4)
    for y in (-85, -60, -35, -12):
        ctx.move_to(-140, y); ctx.line_to(140, y); ctx.set_source_rgba(0.25, 0.12, 0.05, 0.28); ctx.set_line_width(2.2); ctx.stroke()
    P(ctx, [(-160, -104), (0, -190), (160, -104)], "#F4F8FC", seed + 1, off=(6, 8), alpha=0.26, amp=0.5)       # telhado com neve
    P(ctx, R(70, -200, 100, -140), "#7A4E2D", seed + 2, off=(3, 4), alpha=0.22, borda=False)
    P(ctx, R(-100, -90, -50, -48), "#FFD27A", seed + 3, off=(2, 3), alpha=0.2, borda=False)                  # janela acesa
    P(ctx, R(30, -84, 80, 0), "#5A3A22", seed + 4, off=(2, 3), alpha=0.2, borda=False)
    for i in range(4):                                                                                       # fumaca
        u = ((t * 0.35 + i / 4) % 1.0)
        P(ctx, pts_elipse(85 + 22 * math.sin(u * 5 + i), -206 - 90 * u, 12 + 14 * u, 12 + 14 * u, 12), "#E9EEF6", seed + 10 + i, off=(2, 3), alpha=0.12 * (1 - u), borda=False, suave=True)
    return {"corpo": (-165, -300, 165, 0)}


def calendario_polo(ctx, st, t, pal, seed):
    """Calendario de papel no ar (centro; `parede=True`). `u` 0 a 1: as folhas se soltam e voam (mes SET azul -> OUT laranja). Altura nativa ~340, largura ~270."""
    u = max(0.0, min(1.0, float(st.get("u", 0.0))))
    P(ctx, R(-130, -170, 130, 170), "#FFFFFF", seed, off=(8, 10), alpha=0.28, amp=0.5)
    cab = mix(hexc("#3C6FB6"), hexc("#E9802B"), 1.0 if u > 0.55 else 0.0)
    P(ctx, R(-130, -170, 130, -106), cab, seed + 1, off=(0, 0), alpha=0, borda=False)
    for x in (-80, 0, 80):
        P(ctx, pts_elipse(x, -170, 9, 9, 10), "#2B3350", seed + 2, off=(1, 2), alpha=0.2, borda=False, suave=True)
    for r in range(4):
        for c in range(5):
            P(ctx, R(-104 + c * 44, -86 + r * 46, -80 + c * 44, -66 + r * 46), "#D5DFEA", seed + 5 + r * 5 + c, off=(0, 0), alpha=0, borda=False)
    for i in range(5):                                           # folhas voando
        k = max(0.0, min(1.0, (u * 1.3 - i * 0.12)))
        if k <= 0 or k >= 1:
            continue
        ctx.save(); ctx.translate(-30 + 140 * k + i * 12, -60 - 240 * k + 70 * math.sin(k * 6 + i)); ctx.rotate(k * 5 + i)
        P(ctx, R(-40, -30, 40, 30), "#FFFFFF", seed + 40 + i, off=(3, 4), alpha=0.18 * (1 - k), amp=0.4)
        ctx.restore()
    return {"corpo": (-135, -175, 135, 175)}


def medidor_polo(ctx, st, t, pal, seed):
    """Medidor redondo de calor (centro; `parede=True`). `nivel` 1 a 0 (ponteiro cai ate VAZIO). Diametro nativo ~170."""
    n = max(0.0, min(1.0, float(st.get("nivel", 1.0))))
    P(ctx, pts_elipse(0, 0, 84, 84, 28), "#FFFFFF", seed, off=(5, 7), alpha=0.28, amp=0, suave=True)
    P(ctx, pts_elipse(0, 0, 70, 70, 28), "#EEF3F8", seed + 1, off=(0, 0), alpha=0, borda=False, suave=True)
    for i in range(11):
        a = math.radians(210 - i * 24)
        r0, r1 = 52, 64
        ctx.move_to(math.cos(a) * r0, -math.sin(a) * r0); ctx.line_to(math.cos(a) * r1, -math.sin(a) * r1)
        ctx.set_source_rgba(*((0.85, 0.27, 0.23) if i >= 9 else (0.2, 0.25, 0.4)), 0.9); ctx.set_line_width(3.2); ctx.stroke()
    a = math.radians(210 - 240 * (1 - n))
    ctx.move_to(0, 0); ctx.line_to(math.cos(a) * 52, -math.sin(a) * 52); ctx.set_source_rgba(0.85, 0.27, 0.23, 1); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    P(ctx, pts_elipse(0, 0, 8, 8, 10), "#2B3350", seed + 2, off=(1, 2), alpha=0.2, borda=False, suave=True)
    return {"corpo": (-90, -90, 90, 90)}


def porta_academia(ctx, st, t, pal, seed):
    """Porta de vidro de academia ABERTA, luz quente dentro, sem logo (so um haltere de simbolo). Origem: base central. Altura nativa ~670, largura ~330."""
    P(ctx, R(-165, -670, 165, 0), "#3A4560", seed, off=(8, 8), alpha=0.28)
    P(ctx, R(-135, -630, 135, 0), "#FFD58A", seed + 1, off=(0, 0), alpha=0, borda=False)
    g = cairo.LinearGradient(0, -630, 0, 0); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.0); g.add_color_stop_rgba(1, 1, 0.95, 0.75, 0.6)
    ctx.rectangle(-135, -630, 270, 630); ctx.set_source(g); ctx.fill()
    for x in (-60, 20):                                                         # esteiras ao fundo (silhuetas)
        P(ctx, R(x, -150, x + 60, -20), "#8E6A4A", seed + 2 + int(x), off=(2, 3), alpha=0.18, borda=False)
    P(ctx, [(-135, -630), (-210, -600), (-210, -10), (-135, 0)], "#BFE4F2", seed + 4, off=(5, 6), alpha=0.25)     # folha da porta aberta
    P(ctx, R(-200, -590, -150, -330), "#E7F6FB", seed + 5, off=(0, 0), alpha=0, borda=False)
    for (x0, x1) in ((-70, 10), (30, 110)):                                     # simbolo: haltere
        pass
    P(ctx, R(-50, -700, 50, -682), "#2B3350", seed + 6, off=(2, 3), alpha=0.2, borda=False)
    P(ctx, R(-74, -712, -50, -670), "#2B3350", seed + 7, off=(2, 3), alpha=0.2, borda=False)
    P(ctx, R(50, -712, 74, -670), "#2B3350", seed + 8, off=(2, 3), alpha=0.2, borda=False)
    P(ctx, R(-165, -2, 165, 12), "#C9D4E2", seed + 9, off=(0, 0), alpha=0, borda=False)                          # degrau
    return {"corpo": (-215, -715, 170, 0)}


def cachecol_gelo(ctx, st, t, pal, seed):
    """Cachecol de la vermelho enrolado no pescoco (centro do pescoco; `parede=True`), com CROSTA de suor congelado sob o queixo e na ponta. `gelo` 0 a 1.
    Largura nativa ~190, altura ~120; a ponta cai para o lado esquerdo do desenhador."""
    g = max(0.0, min(1.0, float(st.get("gelo", 1.0))))
    P(ctx, [(-92, -22), (-60, -42), (0, -48), (60, -42), (92, -22), (84, 18), (40, 34), (0, 38), (-40, 34), (-84, 18)], "#C8323C", seed, off=(3, 5), alpha=0.25, amp=0.6, suave=True)
    for x in (-60, -20, 20, 60):
        ctx.move_to(x, -44 + abs(x) * 0.1); ctx.line_to(x - 6, 30); ctx.set_source_rgba(0.45, 0.08, 0.12, 0.45); ctx.set_line_width(3); ctx.stroke()
    P(ctx, [(-70, 16), (-50, 14), (-36, 90), (-70, 98)], "#B52B36", seed + 1, off=(3, 5), alpha=0.25, amp=0.4)
    if g > 0.05:
        for i in range(11):                                       # cristais de gelo (papel azul-claro/branco), mais fortes sob o queixo
            x = -80 + i * 16; y = 18 + 8 * math.sin(i * 1.7)
            h = (14 + 10 * ((i * 5) % 3)) * g
            P(ctx, [(x - 8, y - 6), (x, y + h), (x + 8, y - 6)], "#EAF6FF" if i % 2 else "#CBE6F8", seed + 10 + i, off=(1, 2), alpha=0.15, borda=False)
        P(ctx, [(-86, -8), (-40, -24), (60, -24), (88, -6), (60, 10), (-40, 12)], "#F3FAFF", seed + 30, off=(0, 0), alpha=0, borda=False)
        ctx.save(); ctx.translate(0, -8); ctx.scale(1, 0.18)
        ctx.arc(0, 0, 80 * g, 0, math.tau); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.0); ctx.fill()
    return {"corpo": (-100, -50, 100, 100)}


def vapor_gola(ctx, st, t, pal, seed):
    """Sopros de vapor/cristais NO AR saindo da gola (centro da gola; `parede=True`). `u` 0 a 1 (intensidade). Altura nativa ~200."""
    u = max(0.0, min(1.0, float(st.get("u", 1.0))))
    for i in range(6):
        k = (t * 0.5 + i / 6) % 1.0
        x = 70 + 46 * k + (i - 2.5) * 9 + 8 * math.sin(k * 5 + i); y = -150 * k
        r = (10 + 20 * k) * (0.4 + 0.6 * u)
        P(ctx, pts_elipse(x, y, r, r, 12), "#F4FAFF", seed + i, off=(1, 2), alpha=0.1 * (1 - k), borda=False, suave=True)
        if k > 0.5:                                              # vira cristal no ar
            P(ctx, [(x, y - 10), (x + 6, y), (x, y + 10), (x - 6, y)], "#CBE6F8", seed + 20 + i, off=(0, 0), alpha=0, borda=False)
    return {"corpo": (-80, -260, 80, 10)}


OBJETOS = {"treno": treno, "termometro": termometro, "barraca": barraca, "bandeira": bandeira, "cabana": cabana, "calendario_polo": calendario_polo,
           "medidor_polo": medidor_polo, "porta_academia": porta_academia, "cachecol_gelo": cachecol_gelo, "vapor_gola": vapor_gola}
BASE_SOMBRA = {"treno": (0, 200), "termometro": (0, 40), "barraca": (0, 150), "bandeira": (0, 40), "cabana": (0, 140), "porta_academia": (0, 160)}
