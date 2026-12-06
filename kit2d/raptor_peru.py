"""RAPTOR-PERU (bicho especie "raptor_peru", C 2026-12-06, "o raptor do filme era do tamanho de um peru"): desenho PRÓPRIO do Velociraptor de verdade,
um peru emplumado marrom de pescoço fino, focinho comprido, papada vermelha, braços com penas e UMA garra de foice no pé. Nunca o raptor do filme.
Escala 1 = ~1,2 m de comprimento (cauda incluída ~560 px; pés em y +205 local, como os outros bichos; cabeça em y -150).
Vista: so `perfil` (olhando para a direita; `espelha` vira). Propriedades: `pose` parado | ciscando (cabeça no chão, pé raspando) | ofendido (queixo erguido, olhar de lado),
`anda`, `expressao` (neutro, desconfiado, julgando, assustado, feliz), `olhar`, `abre` 0 a 1 (boca aberta), `braco` 0 a 1 (braço para frente e para cima),
`raiox` 0 a 1 (desenho de raio-x preso no antebraço com fita: osso com 6 bolinhas), `pena` 0 a 1 (uma pena longa sai do antebraço),
`silhueta`: true (sombra escura de parede, olho amarelo aceso, garras da mão abertas; sem rosto para as checagens).
Traço da casa (forma + 2 tons + brilho). Catálogo para o teste de poses: POSES (python3 kit2d/poses.py kit2d/raptor_peru.py)."""
import math
from estilo import INK, BRANCO, hexc, mix, escurece, clareia, traco, clamp

SIL = "#1B1330"
CORES = dict(marrom="#9B6B3D", escuro="#6E4426", creme="#F1DDB0", ferrugem="#C0592F", garra="#FFF1D0", pe="#E3A64F", papada="#E8352A",
             focinho="#D8B684", fita="#F6D45A", raiox="#12304F", osso="#EAF4FF")


def _b():
    import bicho as B
    return B


def _c(nome, sil):
    return hexc(SIL) if sil else hexc(CORES[nome])


def _pena(ctx, B, x, y, ang, comp, larg, cor, ponta, sd, sil, lw=5):
    """Pena longa: elipse alongada saindo de (x, y) na direção `ang` (rad), ponta clara, haste fina."""
    cx, cy = x + math.cos(ang) * comp / 2, y + math.sin(ang) * comp / 2
    B.F(ctx, B.EL(cx, cy, comp / 2, larg / 2, 14, ang), cor, sd, lw=lw, amp=0.9)
    if not sil:
        tx, ty = x + math.cos(ang) * comp * 0.86, y + math.sin(ang) * comp * 0.86
        B.F(ctx, B.EL(tx, ty, comp * 0.14, larg * 0.36, 10, ang), ponta, sd + 1, lw=0, amp=0.5)
        traco(ctx, [(x, y), (x + math.cos(ang) * comp * 0.92, y + math.sin(ang) * comp * 0.92)], lw=3, seed=sd + 2, amp=0.4, alpha=0.55)


def _perna(ctx, B, hx, hy, ang, cor, cor_pe, garra, sd, sil, perto=True, levanta=0.0):
    """Uma perna: coxa emplumada (bolotão), canela fina, pé de 3 dedos no chão (y +205) e a garra de foice levantada."""
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(ang)
    k = (24, 52); a = (-6, 100)                      # joelho e tornozelo relativos ao quadril (pés em y +205 com ang 0 e quadril em y ~105)
    B.tubo(ctx, [(0, 0), k, a], cor_pe if not sil else cor, 17, sd)
    B.F(ctx, B.EL(10, 30, 40, 46, 16, -0.25), cor, sd + 1, lw=5, amp=1.0)               # coxa de penas
    ctx.restore()


def _pe(ctx, B, ax, ay, cor_pe, garra, sd, sil):
    """Pé e garra de foice no tornozelo (ax, ay): ay deve ficar perto de 190 para o dedo pousar em y ~205."""
    solo = ay + 14
    B.F(ctx, [(ax - 12, ay - 6), (ax + 62, solo - 6), (ax + 66, solo + 3), (ax + 40, solo + 5), (ax - 12, solo + 3)], cor_pe, sd, lw=5, amp=0.6)
    for dx in (22, 44):
        traco(ctx, [(ax + dx, solo - 5), (ax + dx + 2, solo + 4)], lw=3, seed=sd + 3, amp=0.3, alpha=0.5)
    B.F(ctx, [(ax + 4, ay - 4), (ax + 30, ay - 40), (ax + 46, ay - 54), (ax + 40, ay - 28), (ax + 22, ay + 2)], garra, sd + 2, lw=4.5, amp=0.5)   # foice


def desenha_raptor_peru(ctx, S, P, st):
    B = _b()
    t = P["t"]; sd = P["seed"]; sil = bool(st.get("silhueta")); expr = P["expr"]
    pose = st.get("pose", "parado")
    marrom, escuro, creme, ferr = (_c(n, sil) for n in ("marrom", "escuro", "creme", "ferrugem"))
    garra = _c("garra", sil); pe = _c("pe", sil); papada = _c("papada", sil); focinho = _c("focinho", sil)
    anda = P["passo"] is not None
    passo = P["passo"] or 0.0
    cisca = pose == "ciscando"
    ofendido = pose == "ofendido"
    bob = (-5 * abs(math.sin(passo)) if anda else 2.6 * math.sin(t * 2.2 + sd))
    bica = 0.0
    if cisca:
        bica = 0.5 + 0.5 * math.sin(t * 7.5 + sd)
        bica = 0.35 + 0.65 * bica
    abre = clamp(float(st.get("abre", 0.0)))
    braco = clamp(float(st.get("braco", 0.0)))
    raiox = clamp(float(st.get("raiox", 0.0)))
    pena_u = clamp(float(st.get("pena", 0.0)))
    sw = math.sin(passo) * 0.42 if anda else 0.0

    # ---------------- cauda: leque rígido de penas para trás (atrás do corpo)
    for i, (ang, comp, cor, ponta) in enumerate(((math.pi + 0.20, 215, escuro, creme), (math.pi - 0.12, 250, ferr, creme), (math.pi + 0.05, 290, marrom, creme),
                                                 (math.pi - 0.02, 235, ferr, creme))):
        sway = 0.035 * math.sin(t * 2.0 + i * 0.9 + sd)
        _pena(ctx, B, -88, 6 + bob, ang + sway, comp, 36 - i * 3, cor, ponta, sd + 10 + i, sil, lw=5)

    # ---------------- perna de trás (mais longe, mais escura) + pé
    hx0, hy0 = -26, 98 + bob
    _perna(ctx, B, hx0 + 18, hy0, -sw, escurece(marrom, 0.18), escurece(pe, 0.2), garra, sd + 20, sil)
    ax_, ay_ = hx0 + 18 + 18, 190.0
    ctx.save(); ctx.translate(hx0 + 18, hy0); ctx.rotate(-sw); ctx.translate(-(hx0 + 18), -hy0)
    _pe(ctx, B, ax_ - 10, ay_ - bob * 0 - (4 if anda else 0), escurece(pe, 0.22), garra, sd + 22, sil)
    ctx.restore()

    # ---------------- corpo de peru: oval marrom, barriga creme, fileiras de penas em escama
    corpo = B.EL(-8, 36 + bob, 124, 84, 28, -0.12)
    B.F(ctx, corpo, marrom, sd + 30, sombra=True, sb=0.14, lw=6)
    ctx.save()
    from estilo import path_suave, jitter
    path_suave(ctx, jitter(corpo, 1.4, sd + 30)); ctx.clip()
    B.F(ctx, B.EL(48, 74 + bob, 84, 56, 20, -0.35), creme, sd + 31, lw=0)                         # peito/barriga
    if not sil:
        for fila, (yy, n) in enumerate(((10, 6), (44, 7), (78, 6))):                                # escamas de pena
            for j in range(n):
                xx = -105 + j * 36 + (fila % 2) * 18
                ctx.new_path(); ctx.arc(xx, yy + bob, 17, 0.15 * math.pi, 0.85 * math.pi)
                ctx.set_source_rgba(*escuro, 0.8); ctx.set_line_width(4); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    traco(ctx, corpo + [corpo[0]], lw=6, seed=sd + 30, amp=1.4)

    # ---------------- perna da frente (por cima do corpo)
    _perna(ctx, B, hx0 + 48, hy0 + 2, sw, marrom, pe, garra, sd + 40, sil)
    ctx.save(); ctx.translate(hx0 + 48, hy0 + 2); ctx.rotate(sw); ctx.translate(-(hx0 + 48), -(hy0 + 2))
    _pe(ctx, B, hx0 + 48 + 18, 192.0 - (6 if anda and math.cos(passo) > 0.3 else 0), pe, garra, sd + 42, sil)
    ctx.restore()

    # ---------------- pescoço fino em S + cabeça de focinho comprido
    hxc, hyc = 138.0, -150.0 + bob * 0.6
    if ofendido:
        hxc, hyc = 130.0, -166.0 + bob * 0.6
    if cisca:
        hxc, hyc = 138 + 40 * bica, -150 + 235 * bica
    ptos = [(62, -6 + bob), (86 + 6 * bica, -58 + 40 * bica + bob * 0.5), (hxc - 18, hyc + 36 * (1 - bica) + 8 * bica)]
    B.tubo(ctx, ptos, marrom, 34, sd + 50)
    if not sil:
        traco(ctx, [(p[0] + 8, p[1] + 2) for p in ptos[1:]], lw=10, cor=creme, seed=sd + 51, amp=0.5, alpha=0.8)
    ctx.save(); ctx.translate(hxc, hyc)
    if cisca:
        ctx.rotate(0.9 * bica)
    elif ofendido:
        ctx.rotate(-0.22)
    # papada vermelha de peru (atrás do queixo) e crista de 3 penas
    wob = 3 * math.sin(t * 5 + sd)
    B.F(ctx, [(18, 18), (34, 16), (40 + wob, 44), (28 + wob, 54), (16, 36)], papada, sd + 52, lw=4.5, amp=0.5)
    for k, (dx, dy, a_) in enumerate(((-12, -22, -2.2), (-2, -26, -1.8), (8, -24, -1.45))):
        _pena(ctx, B, dx, dy, a_, 34 - k * 3, 11, ferr if k != 1 else escuro, creme, sd + 55 + k, sil, lw=4)
    # cabeça e focinho
    B.F(ctx, B.EL(0, 0, 40, 30, 22, -0.08), marrom, sd + 60, sombra=True, sb=0.1, lw=5.5)
    # mandíbula de baixo (abre)
    ctx.save(); ctx.translate(24, 14); ctx.rotate(0.5 * abre)
    B.F(ctx, [(-16, -4), (58, -2), (66, 8), (50, 14), (-12, 16)], focinho, sd + 61, lw=4.5, amp=0.5)
    ctx.restore()
    if abre > 0.05:
        B.F(ctx, [(26, 6), (70, 4), (78 - 8 * abre, 10 + 36 * abre * 0.4), (26, 12 + 26 * abre)], _c("papada", sil) if sil else escurece(hexc("#E8352A"), 0.5), sd + 62, lw=0)
    B.F(ctx, [(10, -18), (66, -14), (96, -2), (92, 8), (60, 12), (14, 14)], focinho, sd + 63, lw=5, amp=0.6)       # focinho longo
    if not sil:
        for k in range(4):                                                                                     # dentinhos
            dx = 46 + k * 11
            B.F(ctx, [(dx, 10), (dx + 5, 10), (dx + 2.5, 18 + 24 * abre * 0.4)], hexc("#FFFFFF"), sd + 64 + k, lw=2.5, amp=0.2)
        ctx.arc(80, -8, 3.2, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()                             # narina
    # olho grande de desenho (peru-raptor simpático)
    if sil:
        B.F(ctx, B.EL(14, -8, 8, 9, 10), hexc("#FFD23F"), sd + 66, lw=0)
    else:
        look = P["look"] if not ofendido else (0.9, 0.2)
        lid = P["lid"] if not ofendido else 0.5
        ex, ey = 12, -8
        B.olho(ctx, ex, ey, 14, 15, look, lid, marrom, sd + 67, pupila=0.5, feliz=P["feliz"])
        if expr in ("julgando", "desconfiado", "assustado", "feliz") or ofendido:
            B.sobrancelhas(ctx, [(ex, ey, 14, 15, 1)], "julgando" if ofendido else expr, sd + 68)
    ctx.restore()

    # ---------------- braço com penas (antebraço com fileira de penas; garras da mão)
    sx_, sy_ = 66.0, 6.0 + bob
    elbow = (sx_ + 28 + 14 * braco, sy_ + 36 - 52 * braco)
    wrist = (sx_ + 98 + 20 * braco, sy_ + 30 - 70 * braco + 4 * math.sin(t * 3 + sd))
    B.tubo(ctx, [(sx_, sy_), elbow, wrist], marrom, 17, sd + 70)
    # penas penduradas no antebraço (de trás para a frente do osso)
    n = 6
    for i in range(n):
        u = i / (n - 1)
        px = elbow[0] + (wrist[0] - elbow[0]) * u; py = elbow[1] + (wrist[1] - elbow[1]) * u
        ang = math.pi / 2 + 0.55 - 0.18 * u + 0.05 * math.sin(t * 3 + i)
        _pena(ctx, B, px, py, ang, 92 - 8 * abs(u - 0.4) * 4, 20, ferr if i % 2 == 0 else marrom, creme, sd + 72 + i, sil, lw=4.5)
    # mão: 3 garras curvas
    for k, a_ in enumerate((-0.5, 0.05, 0.6)):
        B.F(ctx, [(wrist[0], wrist[1] - 4), (wrist[0] + 30 * math.cos(a_ - 0.2), wrist[1] + 30 * math.sin(a_ - 0.2) - 6),
                  (wrist[0] + 36 * math.cos(a_), wrist[1] + 36 * math.sin(a_)), (wrist[0] + 8, wrist[1] + 6)], garra, sd + 80 + k, lw=3.5, amp=0.3)
    # pena longa que sai do osso
    if pena_u > 0.02:
        mx, my = (elbow[0] + wrist[0]) / 2, (elbow[1] + wrist[1]) / 2
        _pena(ctx, B, mx, my - 4, -1.15 + 0.06 * math.sin(t * 4), 150 * pena_u, 26 * (0.4 + 0.6 * pena_u), ferr, creme, sd + 90, sil, lw=5)
    # desenho de raio-x preso no antebraço com fita
    if raiox > 0.02:
        ctx.save(); ctx.translate(wrist[0] + 10, wrist[1] + 6); ctx.scale(0.2 + 0.5 * raiox, 0.2 + 0.5 * raiox); ctx.rotate(-0.05)
        B.F(ctx, [(-88, -92), (88, -92), (88, 8), (-88, 8)], hexc(CORES["raiox"]), sd + 91, lw=5, amp=0.5)
        B.F(ctx, B.EL(0, -42, 72, 11, 14), hexc(CORES["osso"]), sd + 92, lw=3, amp=0.3)                      # osso (ulna)
        for j in range(6):
            B.F(ctx, B.EL(-50 + j * 20, -50, 6.2, 6.2, 8), hexc("#FFD23F"), sd + 93 + j, lw=2.5, amp=0.1)   # as 6 marcas de pena
        for sx in (-70, 70):
            B.F(ctx, [(sx - 20, -100), (sx + 20, -100), (sx + 20, -80), (sx - 20, -80)], hexc(CORES["fita"]), sd + 99, lw=2.5, amp=0.2)
        ctx.restore()
    if sil:
        return {"corpo": (-340, -190, 260, 212)}
    return {"corpo": (-340, -190, 260, 212), "rosto": (hxc - 30, hyc - 34, hxc + 100, hyc + 30)}


def desenha(ctx, S, P, st, vista):
    if vista != "perfil":
        raise SystemExit("bicho raptor_peru: só a vista perfil")
    return desenha_raptor_peru(ctx, S, P, st)


POSES = []
for _p in ("parado", "ciscando", "ofendido"):
    for _t in (0.3, 1.1):
        POSES.append((f"{_p} t{_t}", dict(especie="raptor_peru", vista="perfil", pose=_p, expressao=("julgando" if _p == "ofendido" else "neutro"), _t=_t)))
for _i, _t in enumerate((0.0, 0.17, 0.33, 0.5, 0.67, 0.83, 1.0, 1.17)):
    POSES.append((f"andando f{_i}", dict(especie="raptor_peru", vista="perfil", pose="parado", anda=True, _t=_t)))
for _e in ("assustado", "feliz", "desconfiado", "julgando"):
    POSES.append((f"expr {_e}", dict(especie="raptor_peru", vista="perfil", expressao=_e)))
POSES += [("boca aberta", dict(especie="raptor_peru", vista="perfil", abre=1.0)),
          ("braco 1 + raiox + pena", dict(especie="raptor_peru", vista="perfil", braco=1.0, raiox=1.0, pena=1.0)),
          ("raiox meio", dict(especie="raptor_peru", vista="perfil", raiox=0.5, pena=0.4)),
          ("raiox 1", dict(especie="raptor_peru", vista="perfil", raiox=1.0)),
          ("silhueta", dict(especie="raptor_peru", vista="perfil", silhueta=True, abre=1.0)),
          ("silhueta ciscando", dict(especie="raptor_peru", vista="perfil", silhueta=True, pose="ciscando"))]
