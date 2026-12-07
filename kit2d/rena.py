"""RENA (bicho especie "rena", C 2026-12-08, "olho de rena: dourado no verao, azul no inverno"): derivada do CAVALO de bicho.py (mesmo esqueleto de perfil: corpo oval,
4 pernas com casco, pescoco que sai do peito, orelha atras da cabeca), mas rechonchuda, de pescoco/peito CLARO e peludo, focinho largo e GALHADA.
Escala 1 = ~475 px de altura com a galhada (pes em y +205 local, como os outros bichos; topo da galhada em y ~ -270; corpo ~330 px de comprimento).
Cores: pelo cinza-marrom #8C7A66, pescoco/peito/focinho claros #E8DCC8, casco escuro, galhada osso #D8C9AA (ou veludo marrom-claro).
Vistas: `perfil` (olhando para a direita; `espelha` vira) e `frente` (cabeca e peito de frente, olhos grandes para a camera).
Propriedades: `pose` parado | andando (ou `anda`: true / `move`), `expressao` (neutro, desconfiado, julgando, assustado, feliz), `olhar`,
`veludo` 0 a 1 (galhada de verao, grossa e felpuda; 0 = osso limpo), `azul` 0 a 1 (cor do olho: 0 dourado #E8B43A, 1 azul #3A7BD5; anime com muda),
`olho_cor` ("#RRGGBB": forca uma cor), `brilho` 0 a 1 (halo do reflexo do tapetum nos olhos: o olho "acende" na luz), `pupila_aberta` 0 a 1 (0,3 = fenda de dia; 1 = pupila enorme),
`cabeca_baixa` 0 a 1 (focinho no chao, cheirando o liquen). Design proprio. Catalogo de poses: POSES (python3 kit2d/poses.py kit2d/rena.py)."""
import math
import cairo
from estilo import INK, hexc, mix, escurece, clareia, traco, clamp

DOURADO = "#E8B43A"
AZUL = "#3A7BD5"
OSSO = "#D8C9AA"
VELUDO = "#B39B7C"


def _b():
    import bicho as B
    return B


def cor_olho(st):
    if st.get("olho_cor"):
        return hexc(st["olho_cor"])
    k = clamp(float(st.get("azul", 0.0)))
    return mix(hexc(DOURADO), hexc(AZUL), k)


def _olho(ctx, B, x, y, rx, ry, P, st, look, lid, sd, feliz=False):
    """Olho de rena: esclera clara pequena, iris GRANDE colorido (dourado/azul), pupila (aberta 0..1), reflexo e halo do tapetum (`brilho`)."""
    iris = cor_olho(st); br = clamp(float(st.get("brilho", 0.0)))
    if br > 0.02:                      # halo: o olho acende na luz (fica ATRAS do olho)
        g = cairo.RadialGradient(x, y, min(rx, ry) * 0.5, x, y, max(rx, ry) * 3.0)
        g.add_color_stop_rgba(0, *iris, 0.60 * br); g.add_color_stop_rgba(1, *iris, 0.0)
        ctx.set_source(g); ctx.arc(x, y, max(rx, ry) * 3.0, 0, math.tau); ctx.fill()
    ctx.save(); ctx.translate(x, y)
    if feliz:                           # olho fechado de alegria (^)
        traco(ctx, [(-rx * 0.85, ry * 0.3), (0, -ry * 0.5), (rx * 0.85, ry * 0.3)], lw=max(6, min(rx, ry) * 0.34), seed=sd)
        ctx.restore(); return
    pts = B.EL(0, 0, rx, ry, 20)
    B.F(ctx, pts, hexc("#F4F0E6"), sd, lw=4.5, amp=0.5)
    ctx.save(); B.path_suave(ctx, B.jitter(pts, 0.5, sd)); ctx.clip()
    r = min(rx, ry)
    px, py = look[0] * (rx - r * 0.6) * 0.8, look[1] * (ry - r * 0.6) * 0.7
    ir = r * 0.86
    ctx.save(); ctx.translate(px, py); ctx.scale(1.0, 1.0)
    ctx.arc(0, 0, ir, 0, math.tau); ctx.set_source_rgb(*iris); ctx.fill_preserve()
    ctx.set_source_rgb(*escurece(iris, 0.35)); ctx.set_line_width(max(2.5, r * 0.12)); ctx.stroke()
    ctx.arc(-ir * 0.12, ir * 0.12, ir * 0.62, 0, math.tau); ctx.set_source_rgba(*clareia(iris, 0.35), 0.55); ctx.fill()    # brilho do miolo
    pa = clamp(float(st.get("pupila_aberta", 0.35)))
    pr = ir * (0.28 + 0.5 * pa)
    ctx.arc(0, 0, pr, 0, math.tau); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(-ir * 0.28, -ir * 0.3, ir * 0.17, 0, math.tau); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()
    yl = -ry + 2 * ry * lid
    if lid > 0.01:
        ctx.rectangle(-rx - 6, -ry - 6, 2 * rx + 12, yl + ry + 6); ctx.set_source_rgb(*P["olho_pal"]); ctx.fill()
    ctx.restore()
    lwo = max(3.5, min(5.0, r * 0.2))
    if 0.01 < lid < 0.99:
        dx = rx * math.sqrt(max(0, 1 - (yl / ry) ** 2))
        traco(ctx, [(-dx, yl), (0, yl + 1.5), (dx, yl)], lw=lwo, seed=sd + 1, amp=0.5)
    elif lid >= 0.99:
        traco(ctx, [(-rx, 0), (0, 3), (rx, 0)], lw=lwo, seed=sd + 1, amp=0.5)
    B.path_suave(ctx, B.jitter(pts, 0.5, sd)); ctx.set_line_width(lwo); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.restore()


def _galhada(ctx, B, ox, oy, esc, vel, sd, cor, perto=True, frente=False):
    """Uma haste da galhada saindo de (ox, oy): haste principal curvada para tras e depois para a frente, 3 pontas e a ponta-de-testa. `esc` espelha em x (frente)."""
    lw = 15 if vel < 0.5 else 22
    lw2 = 10 if vel < 0.5 else 16
    c = cor if vel < 0.5 else mix(hexc(VELUDO), cor, 0.0)
    pts = [(0, 0), (-20, -48), (-40, -98), (-24, -140), (14, -156)]
    ctx.save(); ctx.translate(ox, oy); ctx.scale(esc, 1)
    B.tubo(ctx, pts, c, lw, sd)
    B.tubo(ctx, [(-22, -52), (6, -64), (30, -60)], c, lw2, sd + 1)                  # ponta-de-testa (para a frente)
    B.tubo(ctx, [(-40, -98), (-74, -118), (-90, -146)], c, lw2, sd + 2)             # ponta de tras
    B.tubo(ctx, [(-32, -120), (-6, -138), (14, -176)], c, lw2, sd + 3)              # ponta de cima
    B.tubo(ctx, [(14, -156), (40, -150), (52, -128)], c, lw2 - 2, sd + 4)           # gancho da ponta
    if vel >= 0.5:                                                                  # veludo: pontas arredondadas e mais claras
        for (x, y) in ((52, -128), (14, -176), (-90, -146), (30, -60)):
            B.F(ctx, B.EL(x, y, 14, 14, 10), mix(hexc(VELUDO), (1, 1, 1), 0.25), sd + 9, lw=4)
    ctx.restore()


def _perna(ctx, B, x, y0, comp, sw, cor, S, sd):
    B._perna_perfil(ctx, x, y0, comp, sw, cor, S, sd, "rena")


def perfil(ctx, S, P, st):
    B = _b(); sd = P["seed"]; t = P["t"]
    cor, cor2 = S["cor"], S["cor2"]; esc = escurece(cor, 0.2)
    vel = clamp(float(st.get("veludo", 0.0)))
    cab = clamp(float(st.get("cabeca_baixa", 0.0)))
    osso = hexc(OSSO)
    ctx.translate(P["treme"], 0)
    bob = 3.0 * math.sin(P["passo"] * 2) if P["passo"] is not None else 0.0
    ctx.translate(0, bob)
    # ---- pernas do lado de la, rabo, corpo
    y0, comp = 78, 127
    pern = (-128, -92, 74, 108)
    for i in (1, 2):
        _perna(ctx, B, pern[i] + 14, y0, comp, B._passo(P, i * 1.7 + math.pi, 0.30), esc, S, sd + 120 + i)
    B.F(ctx, B.EL(-176, 4, 20, 26, 12, 0.5), cor2, sd + 130)                              # rabinho claro e curto
    B.F(ctx, B.EL(-24, 24, 158, 80, 28, -0.03), cor, sd + 140, sombra=True, sb=0.14)
    B.F(ctx, B.EL(0, 62, 128, 34, 18), cor2, sd + 141, lw=0)                              # barriga clara
    for i in (0, 3):
        _perna(ctx, B, pern[i], y0, comp, B._passo(P, i * 1.7, 0.30), cor, S, sd + 124 + i)
    # ---- galhada de LA (atras da cabeca) + pescoco claro e peludo + cabeca
    piv = (122, -6)
    ang = 0.85 * cab
    hx, hy = 214, -88
    ctx.save(); ctx.translate(*piv); ctx.rotate(ang); ctx.translate(-piv[0], -piv[1])
    _galhada(ctx, B, hx - 38, hy - 34, 1, vel, sd + 200, escurece(osso, 0.18) if vel < 0.5 else hexc(VELUDO), perto=False)
    nk = B.EL((piv[0] + hx) / 2 - 8, (piv[1] + hy) / 2 + 6, 56, math.hypot(hx - piv[0], hy - piv[1]) / 2 + 34, 22, math.atan2(hy - piv[1], hx - piv[0]) - math.pi / 2)
    B.F(ctx, nk, cor, sd + 150, sb=0.1)
    # peito/pescoco CLARO: franja peluda (pontas) na frente do pescoco e no peito
    fr = [(104, -70), (150, -62), (168, -30), (150, -8), (170, 22), (150, 56), (122, 96), (96, 70), (70, 60), (56, 20), (64, -20), (84, -50)]
    B.F(ctx, fr, cor2, sd + 151, sb=0.08, amp=2.2)
    for i in range(5):
        B.traco(ctx, [(150 - i * 3, -20 + i * 18), (166 - i * 3, -10 + i * 18)], lw=3.5, seed=sd + 160 + i, amp=0.4, alpha=0.55)
    # orelha de la
    ctx.save(); ctx.translate(hx - 40, hy - 40); ctx.rotate(-0.55 + P["orelha"])
    B.F(ctx, B.EL(-12, -20, 14, 36, 14), escurece(cor, 0.1), sd + 170); ctx.restore()
    # cabeca: craniano + focinho largo claro + nariz escuro
    hp = B.EL(hx, hy, 56, 44, 26, 0.4)
    B.F(ctx, hp, cor, sd + 175, sombra=True, sb=0.1)
    mx, my = hx + 58, hy + 26
    B.F(ctx, B.EL(mx, my, 44, 33, 18, 0.5), cor2, sd + 176, sb=0.08)
    B.F(ctx, B.EL(mx + 24, my - 6, 14, 12, 10, 0.4), hexc("#3A3030"), sd + 177, lw=4)
    B.F(ctx, B.EL(mx + 20, my - 10, 4, 3, 8), hexc("#8E8AA0"), sd + 178, lw=0)
    B.boca(ctx, P["expr"], mx - 4, my + 22, 0.55, sd + 195)
    # galhada de PERTO (na frente da orelha, saindo do alto da cabeca)
    _galhada(ctx, B, hx - 14, hy - 40, 1, vel, sd + 210, osso if vel < 0.5 else hexc(VELUDO))
    # olho
    lk = P["look"] if P["olhar"] not in ("camera", "frente") else (0.55, 0.0)
    _olho(ctx, B, hx + 14, hy - 8, 23, 23, P, st, lk, P["lid"], sd + 191, feliz=P["feliz"])
    ctx.restore()
    return {"corpo": (-205, -285, 300, 215), "rosto": (hx - 40, hy - 52, hx + 108, hy + 58)}


def frente(ctx, S, P, st):
    B = _b(); sd = P["seed"]; t = P["t"]
    cor, cor2 = S["cor"], S["cor2"]; esc = escurece(cor, 0.2)
    vel = clamp(float(st.get("veludo", 0.0)))
    osso = hexc(OSSO)
    c_g = osso if vel < 0.5 else hexc(VELUDO)
    # pernas da frente (curtas, so aparecem de frente), peito claro e corpo
    for x in (-52, 52):
        B.tubo(ctx, [(x, 120), (x, 196)], cor, 36, sd + 120 + x)
        B.F(ctx, [(x - 22, 188), (x + 22, 188), (x + 24, 208), (x - 24, 208)], S["casco"], sd + 122 + x, lw=4.5)
    B.F(ctx, B.EL(0, 104, 112, 112, 26), cor, sd + 130, sombra=True, sb=0.14)
    B.F(ctx, [(-70, 30), (-34, 14), (0, 40), (34, 14), (70, 30), (84, 100), (50, 150), (0, 176), (-50, 150), (-84, 100)], cor2, sd + 131, sb=0.08, amp=2.4)    # peito claro peludo
    # galhada (duas hastes, uma de cada lado, atras da cabeca)
    for lado, k in ((-1, 0), (1, 1)):
        _galhada(ctx, B, lado * 40, -108, lado, vel, sd + 200 + k * 20, c_g)
    # orelhas
    for lado in (-1, 1):
        ctx.save(); ctx.translate(lado * 76, -96); ctx.rotate(lado * (0.9 + P["orelha"]))
        B.F(ctx, B.EL(0, -24, 16, 40, 14), cor, sd + 170 + lado); B.F(ctx, B.EL(0, -22, 8, 28, 12), cor2, sd + 172 + lado, lw=0)
        ctx.restore()
    B.F(ctx, B.EL(0, -24, 74, 90, 28), cor, sd + 175, sombra=True, sb=0.12)
    B.F(ctx, [(-44, -6), (-52, 40), (-34, 72), (0, 82), (34, 72), (52, 40), (44, -6), (0, 6)], cor2, sd + 176, sb=0.08, amp=1.6)     # focinho largo claro
    B.F(ctx, B.EL(0, 52, 30, 20, 14), hexc("#3A3030"), sd + 177, lw=4)
    B.F(ctx, B.EL(-6, 46, 6, 4, 8), hexc("#8E8AA0"), sd + 178, lw=0)
    B.boca(ctx, P["expr"], 0, 74, 0.6, sd + 195)
    lk = P["look"]
    for dx, k in ((-34, 0), (34, 1)):
        _olho(ctx, B, dx, -32, 20, 21, P, st, lk, P["lid"], sd + 190 + k, feliz=P["feliz"])
    return {"corpo": (-120, -270, 120, 215), "rosto": (-76, -110, 76, 90)}


def desenha(ctx, S, P, st, vista):
    if vista == "perfil":
        return perfil(ctx, S, P, st)
    if vista == "frente":
        return frente(ctx, S, P, st)
    raise SystemExit("bicho rena: so as vistas perfil e frente")


POSES = []
for _v in ("perfil", "frente"):
    for _ex in ("neutro", "assustado", "feliz"):
        POSES.append((f"{_v} parado {_ex}", dict(especie="rena", vista=_v, pose="parado", expressao=_ex)))
    POSES.append((f"{_v} veludo dourado", dict(especie="rena", vista=_v, pose="parado", veludo=1.0, azul=0.0, brilho=1.0)))
    POSES.append((f"{_v} osso azul pupila", dict(especie="rena", vista=_v, pose="parado", veludo=0.0, azul=1.0, brilho=1.0, pupila_aberta=1.0)))
for _i, _t in enumerate((0.0, 0.17, 0.33, 0.5, 0.67, 0.83, 1.0, 1.17)):
    POSES.append((f"perfil andando fase{_i}", dict(especie="rena", vista="perfil", pose="parado", anda=True, _t=_t)))
POSES.append(("perfil cabeca baixa", dict(especie="rena", vista="perfil", pose="parado", cabeca_baixa=1.0)))
POSES.append(("perfil cabeca baixa anda", dict(especie="rena", vista="perfil", pose="parado", cabeca_baixa=0.7, anda=True, _t=0.4)))
