"""Adereços do M 2026-12-22 (Rojão no seu quintal: direito seu ou multa?), estilo isometrico_lofi, lugar `quintal`. Origem = centro da base (y 0) salvo dito.
  bateria_fogos   caixa de papelão vermelha com 5 tubinhos e pavio (~150 px). `faisca` 0/1 (faísca correndo no pavio), `dispara` 0..1 (sobem faíscas e fumaça dos tubos),
                  `fumaca` 0..1 (fumaça parada no ar), `apagada` 0/1 (tubos pretos e sem pavio)
  caixa_luz       caixa AZUL de fogos de vista ("só luz") com estrelinha na tampa (~110 px). `aberta` 0..1 levanta a tampa e solta brilho prateado
  leques_fogos    céu: rojões sobem e abrem leques de cor com balão POW (~900 x 760, origem no centro). `u` 0..1 (0 = rojões subindo, 1 = leques abertos), `alfa` 0..1, `pow` 0..1 (balões)
  chuva_prata     cortina de estrelinhas prateadas caindo, SEM balão (~900 x 900, origem no centro). `alfa` 0..1
  carimbo_multa   carimbo de borracha gigante com MULTA sobre um papel de auto de infração no chão (origem = centro do papel). `h` = altura do carimbo em px (0 = batido),
                  `marca` 0..1 (a tinta MULTA aparece no papel), `papel` 0/1
  mesinha_plastico mesinha branca de plástico de quintal (tampo redondo + 3 pernas), origem = chão sob o tampo; tampo a 150 px. `tampo` mostra a altura em `corpo`
  tampa_panela    tampa de alumínio com puxador (peça separada da `panela` do predio_h; origem = centro da boca, apoiada em y 0). Gire/mova com as ações do elemento
  abafador        abafador de ruído preto (arco + 2 conchas), origem = centro do arco; `pescoco` 1 vira o U do pescoço (conchas no peito). Nos ouvidos use `fone` do humano
acessório da Pipo (kit2d/estilos/acessorios.py): `rolhas_espuma`.
atalho: tudo é desenho simples sem animação interna além dos parâmetros. Quando melhorar: rojão de verdade subindo da bateria (hoje só o leque no céu).
Teste: kit2d/testes/fogos_m/teste_fogos_m.py"""
import math
import cairo
from estilo import INK, BRANCO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp
from escrivaninha import _brilho

VERM, VERM_E = hexc("#D63A2F"), hexc("#9E241C")
AZUL, AZUL_E = hexc("#2F6FD6"), hexc("#1E4797")
ALU, ALU_E = hexc("#C9CED8"), hexc("#8D93A3")
PRATA = hexc("#E4ECF8")
CORES_LEQUE = ("#FF4D5A", "#FFC83D", "#4ADE80", "#6EC6FF", "#FF8AD8")


def _halo(ctx, x, y, r, rgb, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(1, *rgb, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.fill()


def _estrela4(ctx, x, y, r, cor, a=1.0, rot=0.0):
    """Estrela de 5 pontas cheia (estrelinha da tampa da caixa)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        ang = -math.pi / 2 + k * math.pi / 5
        (ctx.move_to if k == 0 else ctx.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    ctx.close_path(); ctx.set_source_rgba(*cor, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(3); ctx.stroke(); ctx.restore()


def _sparkle(ctx, x, y, r, cor, a=1.0):
    """Estrelinha de 4 pontas (losango fino em cruz)."""
    ctx.move_to(x, y - r); ctx.curve_to(x + r * 0.12, y - r * 0.12, x + r * 0.12, y - r * 0.12, x + r, y)
    ctx.curve_to(x + r * 0.12, y + r * 0.12, x + r * 0.12, y + r * 0.12, x, y + r)
    ctx.curve_to(x - r * 0.12, y + r * 0.12, x - r * 0.12, y + r * 0.12, x - r, y)
    ctx.curve_to(x - r * 0.12, y - r * 0.12, x - r * 0.12, y - r * 0.12, x, y - r)
    ctx.set_source_rgba(*cor, a); ctx.fill()


# ------------------------------------------------------------------ bateria
def desenha_bateria_fogos(ctx, st, t, pal, seed):
    apagada = bool(st.get("apagada"))
    caixa = hexc("#4A3A3A") if apagada else VERM
    forma(ctx, pts_ret(-78, -70, 156, 70, 6), caixa, sombra=False, lw=5, seed=seed, amp=0.4, sombreado=0.14)
    forma(ctx, pts_ret(-78, -70, 156, 16, 4), escurece(caixa, 0.25), sombra=False, lw=4, seed=seed + 1, amp=0.3)
    forma(ctx, pts_ret(-44, -52, 88, 30, 6), hexc("#FFD23F"), sombra=False, lw=4, seed=seed + 2, amp=0.3)     # etiqueta amarela
    texto(ctx, "BUM", 0, -37, 22, cor=hexc("#7A1A12"), contorno=None, sombra=False)
    for k in range(5):
        x = -60 + k * 30
        forma(ctx, pts_ret(x - 11, -112, 22, 46, 4), hexc("#2B2B38") if apagada else hexc("#3A3550"), sombra=False, lw=4, seed=seed + 5 + k, amp=0.3)
        forma(ctx, pts_elipse(x, -112, 11, 5, 12), hexc("#14131C") if apagada else (VERM if k % 2 else hexc("#FFD23F")), sombra=False, lw=3, seed=seed + 12 + k, amp=0.2)
    if not apagada:                                                 # pavio: sai do canto direito, curva e cai no chão
        pav = [(78, -34), (98, -30), (112, -14), (126, -4), (146, 0)]
        traco(ctx, pav, lw=5, cor=hexc("#3A2A18"), seed=seed + 20, amp=0.4)
        if st.get("faisca"):
            fx, fy = 146 + 3 * math.sin(t * 20), 0
            _halo(ctx, fx, fy - 4, 26, (1.0, 0.8, 0.3), 0.7)
            for j in range(7):
                a = t * 17 + j * 0.9
                ctx.move_to(fx, fy - 4); ctx.line_to(fx + (12 + 8 * ((j * 3) % 3)) * math.cos(a), fy - 4 + (12 + 8 * ((j * 3) % 3)) * math.sin(a))
                ctx.set_source_rgba(1, 0.9, 0.4, 0.95); ctx.set_line_width(3); ctx.stroke()
            ctx.arc(fx, fy - 4, 6, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.98, 0.7); ctx.fill()
    d = clamp(st.get("dispara", 0.0))
    if d > 0.02:
        for k in range(5):
            x = -60 + k * 30
            for j in range(6):
                u = (t * 1.6 + j / 6 + k * 0.13) % 1.0
                yy = -118 - u * 150 * d
                ctx.arc(x + 14 * math.sin(u * 7 + k + j), yy, 5 * (1 - u * 0.6), 0, 2 * math.pi)
                ctx.set_source_rgba(*hexc(CORES_LEQUE[(k + j) % 5]), (1 - u) * d); ctx.fill()
    fu = clamp(st.get("fumaca", 0.0))
    if fu > 0.02:
        for k in range(6):
            u = (t * 0.25 + k / 6) % 1.0
            ctx.arc(-50 + k * 20 + 14 * math.sin(u * 5 + k), -124 - u * 120, 20 + u * 22, 0, 2 * math.pi)
            ctx.set_source_rgba(0.82, 0.82, 0.88, 0.5 * fu * (1 - u * 0.7)); ctx.fill()
    return {"corpo": (-84, -125, 160, 6)}


# ------------------------------------------------------------------ caixa de luz
def desenha_caixa_luz(ctx, st, t, pal, seed):
    ab = clamp(st.get("aberta", 0.0))
    forma(ctx, pts_ret(-55, -52, 110, 52, 5), AZUL, sombra=False, lw=5, seed=seed, amp=0.4, sombreado=0.14)
    forma(ctx, pts_ret(-55, -52, 110, 12, 3), AZUL_E, sombra=False, lw=4, seed=seed + 1, amp=0.3)
    if ab > 0.05:
        _halo(ctx, 0, -60, 120, PRATA, 0.55 * ab)
        for k in range(6):
            u = (t * 0.9 + k / 6) % 1.0
            _sparkle(ctx, -40 + k * 16 + 6 * math.sin(t * 3 + k), -60 - u * 120 * ab, 6 + 3 * (k % 2), PRATA, (1 - u) * ab)
    ctx.save(); ctx.translate(-55, -52); ctx.rotate(-math.radians(110) * ab)                 # tampa: dobradiça no canto de trás
    forma(ctx, pts_ret(0, -18, 110, 18, 4), hexc("#3C82F0"), sombra=False, lw=5, seed=seed + 2, amp=0.3)
    _estrela4(ctx, 55, -9, 12, hexc("#FFE066"))
    ctx.restore()
    return {"corpo": (-60, -140 if ab > 0.05 else -72, 60, 4)}


# ------------------------------------------------------------------ leques no céu
BURSTS = ((-250, -120, 230, 0, 0.0), (210, -230, 250, 1, 0.12), (-20, 60, 200, 2, 0.24), (300, 90, 170, 3, 0.34), (-330, -300, 160, 4, 0.40))


def _balao_pow(ctx, x, y, k, rot):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k)
    pts = []
    for i in range(20):
        r = 78 if i % 2 == 0 else 46
        a = i * math.pi / 10
        pts.append((r * math.cos(a), r * 0.8 * math.sin(a)))
    forma(ctx, pts, hexc("#FFE066"), sombra=False, lw=6, seed=77, amp=0.6)
    forma(ctx, pts_elipse(0, 0, 42, 28, 16), hexc("#FFF6C8"), sombra=False, lw=0, seed=78, amp=0.2)
    texto(ctx, "POW", 0, 4, 38, cor=hexc("#D63A2F"), contorno=INK, sombra=False)
    ctx.restore()


def desenha_leques_fogos(ctx, st, t, pal, seed):
    u, al, pw = clamp(st.get("u", 1.0)), clamp(st.get("alfa", 1.0)), clamp(st.get("pow", 1.0))
    if al < 0.02:
        return {"corpo": (-450, -380, 450, 380)}
    ctx.push_group()
    for (bx, by, R, ci, off) in BURSTS:
        sob = clamp(u / 0.30)          # rojão subindo
        ab = clamp((u - 0.28 - off * 0.5) / 0.45)
        if ab <= 0:
            if sob > 0:                 # rastro do rojão
                y0 = 380; y1 = by + 40
                yy = y0 + (y1 - y0) * sob
                traco(ctx, [(bx, yy + 70), (bx + 4 * math.sin(t * 9), yy)], lw=6, cor=(1, 0.9, 0.6), seed=seed + ci, amp=0.5, alpha=0.9)
                ctx.arc(bx, yy, 8, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.98, 0.8); ctx.fill()
            continue
        cor1, cor2 = hexc(CORES_LEQUE[ci % 5]), hexc(CORES_LEQUE[(ci + 2) % 5])
        r = R * (0.25 + 0.75 * math.sqrt(ab)) * (1 + 0.03 * math.sin(t * 5 + ci))
        _halo(ctx, bx, by, r * 1.5, cor1, 0.42)
        n = 16
        for j in range(n):
            a = j * 2 * math.pi / n + ci * 0.2
            cor = cor1 if j % 2 == 0 else cor2
            r0, r1 = r * 0.30, r * (0.92 if j % 2 == 0 else 0.7)
            ctx.move_to(bx + r0 * math.cos(a), by + r0 * math.sin(a)); ctx.line_to(bx + r1 * math.cos(a), by + r1 * math.sin(a))
            ctx.set_source_rgba(*INK, 0.0); ctx.set_source_rgba(*cor, 0.95); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            ctx.arc(bx + r1 * math.cos(a), by + r1 * math.sin(a), 9 + 3 * math.sin(t * 8 + j), 0, 2 * math.pi); ctx.set_source_rgb(1, 0.97, 0.85); ctx.fill()
            ctx.arc(bx + r * 1.05 * math.cos(a + 0.2), by + r * 1.05 * math.sin(a + 0.2), 4, 0, 2 * math.pi); ctx.set_source_rgba(*cor, 0.9); ctx.fill()
        ctx.arc(bx, by, r * 0.12, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.98, 0.85); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(al)
    if pw > 0.02 and u > 0.35:
        k = min(1.0, (u - 0.35) / 0.2) * pw
        _balao_pow(ctx, -250, -330, 0.95 * k, -0.18)
        _balao_pow(ctx, 330, -120, 0.75 * k, 0.15)
    return {"corpo": (-450, -380, 450, 380)}


# ------------------------------------------------------------------ chuva prateada
def desenha_chuva_prata(ctx, st, t, pal, seed):
    al = clamp(st.get("alfa", 1.0))
    W, H = 900, 900
    ctx.save(); ctx.rectangle(-W / 2, -H / 2, W, H); ctx.clip()
    for c in range(9):                                          # cortina: faixas suaves
        x = -W / 2 + c * W / 8
        g = cairo.LinearGradient(0, -H / 2, 0, H / 2)
        g.add_color_stop_rgba(0, *PRATA, 0.0); g.add_color_stop_rgba(0.5, *PRATA, 0.10 * al); g.add_color_stop_rgba(1, *PRATA, 0.0)
        ctx.rectangle(x - 30, -H / 2, 60, H); ctx.set_source(g); ctx.fill()
    for k in range(70):
        fx = ((k * 0.6180339) % 1.0)
        v = 120 + (k % 5) * 38
        y = -H / 2 + ((t * v + k * 71) % (H + 60)) - 30
        x = -W / 2 + fx * W + 12 * math.sin(t * 1.7 + k)
        tw = 0.55 + 0.45 * math.sin(t * 6 + k * 1.3)
        r = 7 + (k % 4) * 3
        traco(ctx, [(x, y - 40 - (k % 3) * 14), (x, y - 6)], lw=3, cor=PRATA, seed=seed + k, amp=0.1, alpha=0.35 * al)
        _halo(ctx, x, y, r * 2.4, PRATA, 0.35 * al * tw)
        _sparkle(ctx, x, y, r, (1, 1, 1), al * (0.6 + 0.4 * tw))
    ctx.restore()
    return {"corpo": (-W / 2, -H / 2, W / 2, H / 2)}


# ------------------------------------------------------------------ carimbo MULTA + auto
def desenha_carimbo_multa(ctx, st, t, pal, seed):
    h = max(0.0, float(st.get("h", 0.0)))
    marca = clamp(st.get("marca", 0.0))
    if st.get("papel", 1):
        pap = [(-170, -30), (130, -50), (170, 28), (-130, 48)]
        ctx.save(); ctx.translate(8, 8); ctx.move_to(*pap[0]); [ctx.line_to(*p) for p in pap[1:]]; ctx.close_path(); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
        forma(ctx, pap, hexc("#F7F2E4"), sombra=False, lw=5, seed=seed, amp=0.4)
        for k in range(3):
            traco(ctx, [(-120 + k * 6, -14 + k * 22), (90 + k * 6, -30 + k * 22)], lw=3, cor=hexc("#9AA0B2"), seed=seed + 3 + k, amp=0.3)
        if marca > 0.02:
            ctx.save(); ctx.translate(0, 4); ctx.rotate(math.radians(-8)); ctx.scale(1, 0.8)
            forma(ctx, pts_ret(-110, -34, 220, 68, 8), (1, 1, 1), sombra=False, lw=0, seed=seed + 9, amp=0.1)
            ctx.set_source_rgba(*hexc("#D63A2F"), 0.9 * marca); ctx.set_line_width(7); ctx.rectangle(-108, -32, 216, 64); ctx.stroke()
            texto(ctx, "MULTA", 0, 14, 56, cor=hexc("#D63A2F"), contorno=None, sombra=False)
            ctx.restore()
    if h > 0.5 or not marca:
        ctx.save(); ctx.translate(0, -h)
        forma(ctx, pts_ret(-96, -76, 192, 76, 8), hexc("#D63A2F"), sombra=False, lw=6, seed=seed + 20, amp=0.4, sombreado=0.14)
        forma(ctx, pts_ret(-84, -66, 168, 56, 6), hexc("#FFF4E0"), sombra=False, lw=4, seed=seed + 21, amp=0.3)
        texto(ctx, "MULTA", 0, -24, 44, cor=hexc("#D63A2F"), contorno=None, sombra=False)
        forma(ctx, pts_ret(-22, -150, 44, 76, 8), hexc("#8A5C32"), sombra=False, lw=6, seed=seed + 22, amp=0.4)       # cabo
        forma(ctx, pts_elipse(0, -158, 40, 18, 16), hexc("#A87440"), sombra=False, lw=6, seed=seed + 23, amp=0.4)
        ctx.restore()
    return {"corpo": (-175, -170 - h, 175, 50)}


# ------------------------------------------------------------------ mesinha, tampa, abafador
def desenha_mesinha_plastico(ctx, st, t, pal, seed):
    esc = hexc("#C7CBD6")
    for sx, w in ((-92, -14), (92, 14), (0, 0)):
        forma(ctx, [(sx - 9, -150), (sx + 9, -150), (sx + w * 0.4 + 7, 0), (sx + w * 0.4 - 7, 0)], hexc("#E8ECF4"), sombra=False, lw=4, seed=seed + 3 + int(sx), amp=0.3)
    forma(ctx, pts_elipse(0, -150, 126, 36, 26), hexc("#F4F6FB"), sombra=False, lw=5, seed=seed, amp=0.4, sombreado=0.1)
    forma(ctx, pts_elipse(0, -153, 104, 26, 22), hexc("#FFFFFF"), sombra=False, lw=3, seed=seed + 1, amp=0.3)
    ctx.arc(0, -150, 4, 0, 2 * math.pi); ctx.set_source_rgb(*esc); ctx.fill()
    return {"corpo": (-130, -190, 130, 4)}


def desenha_tampa_panela(ctx, st, t, pal, seed):
    forma(ctx, [(-66, 0), (-60, -16), (-30, -28), (30, -28), (60, -16), (66, 0)], ALU, sombra=False, lw=5, seed=seed, amp=0.4, sombreado=0.14)
    forma(ctx, pts_elipse(0, 0, 66, 10, 20), ALU_E, sombra=False, lw=5, seed=seed + 1, amp=0.3)
    forma(ctx, pts_ret(-9, -44, 18, 18, 6), hexc("#3A3550"), sombra=False, lw=4, seed=seed + 2, amp=0.2)
    _brilho(ctx, -30, -20, 5, 14, 0.5, 0.2)
    return {"corpo": (-68, -46, 68, 10)}


def desenha_abafador(ctx, st, t, pal, seed):
    cor = hexc("#2B2233")
    ctx.save()
    if st.get("pescoco"):   # pendurado no pescoco: cabo em U por baixo e as conchas para cima, no peito
        ctx.scale(1, -1)
    traco(ctx, [(-44, 10), (-52, -20), (-24, -40), (24, -40), (52, -20), (44, 10)], lw=16, cor=INK, seed=seed, amp=0.3)
    traco(ctx, [(-44, 10), (-52, -20), (-24, -40), (24, -40), (52, -20), (44, 10)], lw=9, cor=cor, seed=seed, amp=0.3)
    for sx in (-1, 1):
        forma(ctx, pts_ret(sx * 46 - 18, -6, 36, 52, 14), cor, sombra=False, lw=5, seed=seed + 3 + sx, amp=0.4)
        forma(ctx, pts_ret(sx * 46 - 9 + sx * -3, 2, 14, 34, 6), hexc("#5A4C6A"), sombra=False, lw=0, seed=seed + 6 + sx, amp=0.3)
    ctx.restore()
    return {"corpo": (-70, -48, 70, 50)}


DESENHOS_FOGOS_M = {"bateria_fogos": desenha_bateria_fogos, "caixa_luz": desenha_caixa_luz, "leques_fogos": desenha_leques_fogos, "chuva_prata": desenha_chuva_prata,
                    "carimbo_multa": desenha_carimbo_multa, "mesinha_plastico": desenha_mesinha_plastico, "tampa_panela": desenha_tampa_panela, "abafador": desenha_abafador}
BASE_SOMBRA = {"bateria_fogos": (0, 160), "caixa_luz": (0, 110), "carimbo_multa": (30, 340), "mesinha_plastico": (0, 260), "tampa_panela": (6, 130)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_FOGOS_M)
    BASE.update(BASE_SOMBRA)
