"""Cachorro vira-lata CARAMELO (bicho especie "cachorro", ep027 H 2026-12-02, Paçoca): ~50 cm na cernelha (escala 1 = ~192 px de lombo; pessoa 175 cm = 672 px), orelha esquerda dobrada,
coleira vermelha com plaquinha dourada. Traço da casa (forma + 2 tons + brilho). Pés em y +205 local (BASE_SOMBRA do bicho).
Vistas: perfil (olhando para a direita; `espelha` vira) e frente (sentado de frente). Propriedades: pose parado | sentado (perfil), `alta` 0 a 1 (cabeça erguida para o alto),
`late` (boca abre e fecha no ritmo do latido), `puxa` (patas de trás firmes, corpo para trás), `inclina` (rad), `alca` (px: alça preta presa na boca, sai para a frente), `po` 0 a 1 (pó branco de gesso no lombo),
`rabo_vel` (balanço do rabo), `olhar`. Anda sozinho com `anda: true` ou com `move`."""
import math
from estilo import INK, BRANCO, hexc, escurece, clareia, traco, clamp


def _h():
    import bicho as B
    return B


def _po(ctx, pts_el, po, sd):
    """Pó branco: elipses translúcidas + pintinhas sobre o lombo."""
    if po < 0.03:
        return
    for k, (cx, cy, rx, ry) in enumerate(pts_el):
        ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(0.97, 0.97, 0.95, 0.62 * po); ctx.fill()
    for k in range(int(26 * po)):
        cx, cy, rx, ry = pts_el[k % len(pts_el)]
        a = (k * 2.399 + sd) % (2 * math.pi); r = 0.5 + (k * 37 % 10) / 20
        ctx.arc(cx + math.cos(a) * rx * r, cy + math.sin(a) * ry * r, 2.6 + k % 3, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.8 * po); ctx.fill()


def _coleira_tag(ctx, B, x, y, sd, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    B.F(ctx, B.EL(0, 0, 13, 13, 14), hexc("#F2C14E"), sd + 7, lw=4)
    B.F(ctx, B.EL(-3, -3, 4, 3, 8), hexc("#FFF1B0"), sd + 8, lw=0)
    ctx.restore()


def perfil(ctx, S, P, st):
    B = _h(); sd = P["seed"]; t = P["t"]
    cor, cor2 = S["cor"], S["cor2"]; esc = escurece(cor, 0.22); ESC2 = escurece(cor, 0.12)
    sent = st.get("pose") == "sentado"
    alta = clamp(st.get("alta", 0.0)); puxa = bool(st.get("puxa")); po = clamp(st.get("po", 0.0))
    late = (0.5 + 0.5 * math.sin(t * 13)) if st.get("late") else 0.0
    inc = st.get("inclina", -0.17 if puxa else 0.0)
    rabo = 0.5 * math.sin(t * st.get("rabo_vel", 5.0) + sd) if not puxa else 0.12 * math.sin(t * 9)
    vermelho = hexc("#D93A3A")
    if sent:
        ang_corpo = -0.95
        pivo = (-92, 190)
    else:
        ang_corpo = inc; pivo = (-92, 205)
    # ---------- pernas do lado de lá, depois pernas de cá (não giram com o corpo quando sentado)
    def perna(x, y0, comp, sw, c, tras=False, dobra=0.0):
        if not sent and abs(ang_corpo) > 1e-6:       # corpo inclinado: o topo da perna sobe/desce com ele (senão a pata fica solta); o pé continua no chão
            dx, dy = x - pivo[0], 100 - pivo[1]; ca, sa = math.cos(ang_corpo), math.sin(ang_corpo)
            x, ytop = pivo[0] + dx * ca - dy * sa, pivo[1] + dx * sa + dy * ca + 25
            comp += y0 - ytop; y0 = ytop
        ctx.save(); ctx.translate(x, y0); ctx.rotate(sw)
        B.tubo(ctx, [(0, 0), (0, comp - 8)], c, 34 if tras else 30, sd + int(x))
        B.F(ctx, B.EL(10, comp, 27, 12, 12), c if c != cor else cor2, sd + int(x) + 3, lw=4.5)
        ctx.restore()
    if not sent:
        for x, tras in ((-82, True), (92, False)):
            sw = B._passo(P, (0 if tras else math.pi) + math.pi, 0.34) if not puxa else (0.10 if tras else -0.30)
            perna(x + 12, 125, 80, sw, esc, tras)
    # ---------- rabo
    ctx.save(); ctx.translate(*pivo); ctx.rotate(ang_corpo); ctx.translate(-pivo[0], -pivo[1])
    if sent:
        B.tubo(ctx, [(-112, 140), (-150, 150), (-176, 168 + 6 * rabo)], cor, 20, sd + 160)
    else:
        B.tubo(ctx, [(-118, 66), (-158, 30 + 6 * rabo), (-170 + 14 * rabo, -22), (-150 + 26 * rabo, -52)], cor, 22, sd + 160)
    # ---------- corpo
    if sent:
        B.F(ctx, B.EL(-8, 100, 118, 64, 28, 0.05), cor, sd + 140, sombra=True, sb=0.14)
        B.F(ctx, B.EL(-92, 130, 56, 62, 20), cor, sd + 141, lw=5)
        B.F(ctx, B.EL(40, 130, 78, 40, 16, 0.2), cor2, sd + 142, lw=0)
    else:
        B.F(ctx, B.EL(0, 88, 130, 60, 28, -0.02), cor, sd + 140, sombra=True, sb=0.14)
        B.F(ctx, B.EL(-92, 92, 52, 58, 20), cor, sd + 141, lw=0)
        B.F(ctx, B.EL(40, 124, 92, 26, 16), cor2, sd + 142, lw=0)
    _po(ctx, [(-8, 48, 100, 18), (-70, 62, 40, 16), (70, 56, 40, 14)], po, sd)
    # ---------- pescoço + cabeça (erguem com `alta`)
    piv = (104, 36)
    ctx.save(); ctx.translate(*piv); ctx.rotate(-0.55 * alta - (0.22 if sent else 0)); ctx.translate(-piv[0], -piv[1])
    hx, hy = 160, -10
    B.F(ctx, B.EL(112, 18, 36, 64, 20, 0.5), cor, sd + 150, sb=0.1)
    B.F(ctx, [(hx - 28, hy - 34), (hx - 6, hy - 106), (hx + 28, hy - 44)], ESC2, sd + 151)             # orelha de lá (em pé)
    B.F(ctx, B.EL(hx, hy, 54, 48, 26), cor, sd + 175, sombra=True, sb=0.1)
    # coleira vermelha + plaquinha
    B.tubo(ctx, [(hx - 46, hy + 22), (hx - 20, hy + 46), (hx + 4, hy + 50)], vermelho, 17, sd + 177)
    _coleira_tag(ctx, B, hx - 18, hy + 64, sd)
    sx_, sy_ = hx + 58, hy + 18
    B.F(ctx, B.EL(sx_, sy_ - 4, 42, 27, 18, 0.1), cor2, sd + 176, sb=0.08)                             # focinho
    if late > 0.05:                                                                                    # mandíbula aberta com língua
        ab = 8 + 24 * late
        B.F(ctx, B.EL(sx_ - 4, sy_ + 20 + ab * 0.4, 36, 12 + ab * 0.3, 14, 0.1 + 0.2 * late), hexc("#8E2F3E"), sd + 179, lw=4.5)
        B.F(ctx, B.EL(sx_ + 2, sy_ + 24 + ab * 0.45, 18, 7 + ab * 0.12, 10, 0.2), hexc("#FF8FA3"), sd + 180, lw=0)
    else:
        B.traco(ctx, [(sx_ + 6, sy_ + 14), (sx_ + 30, sy_ + 16), (sx_ + 44, sy_ + 8)], lw=4, seed=sd + 181, amp=0.2) if hasattr(B, "traco") else None
    B.F(ctx, B.EL(sx_ + 40, sy_ - 18, 14, 11, 12, 0.3), hexc("#2B2233"), sd + 177, lw=4)                # nariz
    B.F(ctx, B.EL(sx_ + 36, sy_ - 22, 4, 2.5, 8), hexc("#8E8AA0"), sd + 178, lw=0)
    ext = P["expr"]
    B.olho(ctx, hx + 22, hy - 12, 15, 17, P["look"] if P["olhar"] not in ("camera", "frente") else (0.5, 0.0), P["lid"], cor, sd + 191, pupila=P["pupila"] if ext == "assustado" else 0.5, feliz=P["feliz"])
    B.sobrancelhas(ctx, [(hx + 22, hy - 12, 15, 17, 1)], ext, sd + 3)
    ctx.save(); ctx.translate(hx - 22, hy - 26); ctx.rotate(0.15 + 0.1 * math.sin(t * 2 + sd))     # orelha dobrada (esquerda): cai pendurada com a dobra
    B.F(ctx, [(-16, -10), (22, -18), (30, 14), (14, 56), (-14, 62), (-30, 20)], esc, sd + 182)
    B.traco(ctx, [(-14, -4), (20, -8)], lw=3, seed=sd + 183, amp=0.2, alpha=0.5) if hasattr(B, "traco") else None
    ctx.restore()
    if st.get("alca"):                                                                                   # alça preta presa na boca (sai para a frente, levemente caída)
        L = st["alca"]
        B.tubo(ctx, [(sx_ + 6, sy_ + 14), (sx_ + L * 0.5, sy_ + 18 + 6), (sx_ + L, sy_ + 4)], hexc("#2B2630"), 11, sd + 185)
    ctx.restore()                                                                                         # fim cabeça
    ctx.restore()                                                                                         # fim corpo
    # ---------- pernas de cá
    if sent:
        for x in (-40, -56):                                                                                # peito do corpo girado (ang -0,95): as patas saem de DENTRO dele (antes ficavam soltas em x 96 e 66)
            B.tubo(ctx, [(x, 30), (x, 196)], cor if x == -40 else esc, 30, sd + 190 + x)
            B.F(ctx, B.EL(x + 10, 203, 26, 11, 12), cor2, sd + 192 + x, lw=4.5)
        B.F(ctx, B.EL(-70, 188, 50, 20, 14, 0.0), cor, sd + 195, lw=4.5)                                   # pata de trás deitada
    else:
        for x, tras in ((-82, True), (92, False)):
            sw = B._passo(P, 0 if tras else math.pi, 0.34) if not puxa else (-0.05 if tras else 0.34)
            perna(x - 8, 125, 80, sw, cor, tras)
    return {"corpo": (-190, -110, 290, 216), "rosto": (100, -70, 270, 70)}


def frente(ctx, S, P, st):
    B = _h(); sd = P["seed"]; t = P["t"]
    cor, cor2 = S["cor"], S["cor2"]; esc = escurece(cor, 0.22)
    late = (0.5 + 0.5 * math.sin(t * 13)) if st.get("late") else 0.0
    po = clamp(st.get("po", 0.0)); vermelho = hexc("#D93A3A"); ext = P["expr"]
    # corpo sentado de frente
    B.F(ctx, B.EL(-62, 184, 44, 26, 14), esc, sd + 120, lw=4.5); B.F(ctx, B.EL(62, 184, 44, 26, 14), esc, sd + 121, lw=4.5)
    B.F(ctx, B.EL(0, 122, 74, 88, 24), cor, sd + 122, sombra=True, sb=0.12)
    B.F(ctx, B.EL(0, 134, 40, 60, 18), cor2, sd + 123, lw=0)
    for x in (-34, 34):
        B.tubo(ctx, [(x, 140), (x, 192)], cor, 30, sd + 124 + x)
        B.F(ctx, B.EL(x, 203, 25, 12, 12), cor2, sd + 126 + x, lw=4.5)
    _po(ctx, [(0, 70, 56, 20)], po, sd)
    B.F(ctx, [(-50, -62), (-84, -142), (-10, -80)], esc, sd + 127)                                      # orelha em pé (direita do cão = esquerda da tela)
    B.F(ctx, B.EL(0, -18, 74, 66, 28), cor, sd + 128, sombra=True, sb=0.1)
    B.tubo(ctx, [(-52, 56), (0, 66), (52, 56)], vermelho, 20, sd + 129)                                   # coleira
    _coleira_tag(ctx, B, 0, 90, sd)
    B.F(ctx, B.EL(0, 12, 40, 30, 18), cor2, sd + 130, sb=0.08)                                           # focinho
    if late > 0.05:
        ab = 6 + 22 * late
        B.F(ctx, B.EL(0, 34 + ab * 0.5, 26, 8 + ab * 0.5, 14), hexc("#8E2F3E"), sd + 131, lw=4.5)
        B.F(ctx, B.EL(0, 34 + ab * 0.8, 13, 6 + ab * 0.2, 10), hexc("#FF8FA3"), sd + 132, lw=0)
    else:
        B.traco(ctx, [(-22, 28), (-10, 34), (0, 28), (10, 34), (22, 28)], lw=4, seed=sd + 133, amp=0.2)
    B.F(ctx, B.EL(0, -2, 17, 12, 12), hexc("#2B2233"), sd + 134, lw=4)
    B.F(ctx, B.EL(-5, -5, 5, 3, 8), hexc("#8E8AA0"), sd + 135, lw=0)
    lk = P["look"]
    for dx, k in ((-30, 0), (30, 1)):
        B.olho(ctx, dx, -34, 17, 19, lk, P["lid"], cor, sd + 140 + k, pupila=P["pupila"] if ext == "assustado" else 0.5, feliz=P["feliz"])
    B.sobrancelhas(ctx, [(-30, -34, 17, 19, -1), (30, -34, 17, 19, 1)], ext, sd + 3)
    ctx.save(); ctx.translate(58, -60); ctx.rotate(0.1)                                                   # orelha ESQUERDA dobrada (direita da tela), caída
    B.F(ctx, [(-20, -14), (26, -10), (50, 30), (38, 80), (6, 84), (-12, 30)], esc, sd + 150)
    B.traco(ctx, [(-14, -6), (30, -2)], lw=3, seed=sd + 151, amp=0.2, alpha=0.5)
    ctx.restore()
    return {"corpo": (-110, -150, 110, 216), "rosto": (-76, -86, 76, 50)}


def desenha(ctx, S, P, st, vista):
    if vista == "perfil":
        return perfil(ctx, S, P, st)
    if vista == "frente":
        return frente(ctx, S, P, st)
    raise SystemExit("bicho cachorro: só as vistas perfil e frente")
