"""EMU (bicho especie "emu", H 2026-12-09, a Grande Guerra dos Emus de 1932): desenho PROPRIO do emu australiano, derivado do esqueleto do raptor_peru.py
(perfil olhando para a direita; `espelha` vira; tracos da casa: forma + 2 tons + brilho), mas ave de verdade: corpo de penas desgrenhadas tipo esfregao, pescoco longo e fino azul-acinzentado,
cabeca pequena de bico curto, olhos grandes, pernas longas cinza de 3 dedos. SEM bracos, SEM garra de foice, SEM papada.
Escala 1 = ~400 px de altura (cabeca em y ~ -190, pes em y +205 local, como os outros bichos).
Propriedades: `pose` parado | bicando (cabeca ao chao, bicada) | olhando (pescoco curvo, cabeca inclinada) | corre (inclinado para frente, passada rapida),
`anda` (passo normal), `expressao` (neutro, desconfiado, julgando, assustado, feliz), `olhar`, `cor` (penas), `cor2` (penas claras), `peito` 0 a 1 (peito estufado, cabeca erguida),
`silhueta`: true (sombra escura). Catalogo para o teste de poses: POSES (python3 kit2d/poses.py kit2d/emu.py)."""
import math
from estilo import INK, hexc, mix, escurece, clareia, traco, clamp

SIL = "#1B1330"
CORES = dict(pescoco="#8FA3B5", bico="#4A4640", perna="#8E8A84", pena_escuro="#5A4C3E")


def _b():
    import bicho as B
    return B


def _tufo(ctx, B, x, y, ang, comp, larg, cor, sd, lw=5):
    """Mecha de penas: elipse alongada saindo de (x, y) na direcao `ang` (rad); a ponta fica mais fina."""
    cx, cy = x + math.cos(ang) * comp / 2, y + math.sin(ang) * comp / 2
    B.F(ctx, B.EL(cx, cy, comp / 2, larg / 2, 12, ang), cor, sd, lw=lw, amp=1.1)


def _perna(ctx, B, hx, hy, sw, lev, cor, sd):
    """Perna longa e fina: quadril (hx, hy) -> joelho -> tornozelo; o pe de 3 dedos pousa em y ~205. `sw` = balanco (rad), `lev` = pe levantado (px)."""
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(sw)
    joelho = (10, 48); torn = (-4, 98 - lev)
    B.tubo(ctx, [(0, 0), joelho, torn], cor, 14, sd)
    ctx.restore()
    # posicao do tornozelo no mundo local (apos a rotacao do balanco)
    c, s = math.cos(sw), math.sin(sw)
    ax, ay = hx + torn[0] * c - torn[1] * s, hy + torn[0] * s + torn[1] * c
    solo = ay + 7
    B.F(ctx, [(ax - 9, ay - 3), (ax + 52, solo - 4), (ax + 58, solo + 3), (ax + 30, solo + 6), (ax - 9, solo + 4)], cor, sd + 1, lw=5, amp=0.6)
    for dx in (18, 36):
        traco(ctx, [(ax + dx, solo - 4), (ax + dx + 2, solo + 4)], lw=3, seed=sd + 3, amp=0.3, alpha=0.5)


def desenha_emu(ctx, S, P, st):
    B = _b()
    t = P["t"]; sd = P["seed"]; sil = bool(st.get("silhueta")); expr = P["expr"]
    pose = st.get("pose", "parado")
    pen = hexc(SIL) if sil else S["cor"]
    pen2 = hexc(SIL) if sil else S["cor2"]
    pen3 = hexc(SIL) if sil else hexc(CORES["pena_escuro"])
    pesc = hexc(SIL) if sil else hexc(CORES["pescoco"])
    bico = hexc(SIL) if sil else hexc(CORES["bico"])
    perna = hexc(SIL) if sil else hexc(CORES["perna"])
    corre = pose == "corre"
    anda = P["passo"] is not None
    ph = sd * 0.37
    passo = (t * 12.0 + ph) if corre else (P["passo"] if anda else 0.0)
    mov = corre or anda
    peito = clamp(float(st.get("peito", 0.0)))
    bob = (-9 * abs(math.sin(passo)) if corre else (-5 * abs(math.sin(passo)) if anda else 2.4 * math.sin(t * 2.0 + sd)))
    sw = (math.sin(passo) * (0.62 if corre else 0.4)) if mov else 0.0
    bica = 0.0
    if pose == "bicando":
        u = ((t + ph) % 0.9) / 0.9
        bica = 0.72 + 0.28 * (math.sin(math.pi * u / 0.35) if u < 0.35 else 0.0)
    inc = 0.14 if corre else 0.0           # inclinacao do tronco para frente na corrida

    ctx.save()
    ctx.translate(0, 100); ctx.rotate(inc); ctx.translate(0, -100)

    # ---------------- perna de tras (mais escura) e da frente
    _perna(ctx, B, -22, 100 + bob, -sw, max(0.0, 20 * math.sin(passo + math.pi)) if mov else 0.0, escurece(perna, 0.2), sd + 20)

    # ---------------- cauda/rabo de penas caindo para tras
    for i, (ang, comp, cor) in enumerate(((math.pi - 0.45, 120, pen3), (math.pi - 0.25, 140, pen), (math.pi - 0.05, 110, pen3))):
        _tufo(ctx, B, -100, 24 + bob + i * 8, ang + 0.05 * math.sin(t * 2.0 + i + sd), comp, 54 - i * 6, cor, sd + 30 + i)

    # ---------------- corpo desgrenhado tipo esfregao: oval + mechas em volta
    cx0, cy0 = -8, 34 + bob
    corpo = B.EL(cx0, cy0, 124 + 6 * peito, 82 + 6 * peito, 26, -0.1)
    B.F(ctx, corpo, pen, sd + 40, sombra=True, sb=0.14, lw=6)
    ctx.save()
    from estilo import path_suave, jitter
    path_suave(ctx, jitter(corpo, 1.4, sd + 40)); ctx.clip()
    B.F(ctx, B.EL(36, 70 + bob, 92, 54, 20, -0.3), pen2, sd + 41, lw=0)                           # peito/barriga mais claro
    if not sil:
        for fila, (yy, n) in enumerate(((0, 6), (36, 7), (72, 6))):                                # escamas de pena
            for j in range(n):
                xx = -112 + j * 38 + (fila % 2) * 19
                ctx.new_path(); ctx.arc(xx, yy + bob + 10, 18, 0.12 * math.pi, 0.88 * math.pi)
                ctx.set_source_rgba(*pen3, 0.75); ctx.set_line_width(4); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()
    traco(ctx, corpo + [corpo[0]], lw=6, seed=sd + 40, amp=1.4)
    # mechas soltas na borda de baixo e de cima (a "saia" desgrenhada)
    for i in range(8):
        x = -100 + i * 26
        yb_ = cy0 + 82 * math.sqrt(max(0.05, 1 - ((x - cx0) / 124.0) ** 2)) - 14
        ang = math.pi / 2 + 0.28 * math.sin(t * 2.4 + i * 0.8 + sd) + (0.25 if i % 2 else -0.15)
        _tufo(ctx, B, x, yb_, ang, 44 + (i % 3) * 10, 22, pen3 if i % 2 else pen, sd + 50 + i, lw=4.5)
    for i in range(5):
        x = -70 + i * 38
        _tufo(ctx, B, x, -34 + bob + abs(i - 2) * 6, -math.pi / 2 + 0.3 * math.sin(t * 1.8 + i + sd) - 0.25, 36, 20, pen if i % 2 else pen2, sd + 70 + i, lw=4.5)

    # ---------------- perna da frente (por cima do corpo)
    _perna(ctx, B, 26, 100 + bob, sw, max(0.0, 20 * math.sin(passo)) if mov else 0.0, perna, sd + 22)

    # ---------------- pescoco longo e fino + cabeca pequena
    base = (62, -4 + bob)
    if pose == "bicando":
        hx, hy = 156 + 8 * bica, 120 + 70 * bica + bob * 0.4
        ptos = [base, (104, -40 + 40 * bica), (136, 40 + 90 * bica), (hx - 20, hy - 26)]
    elif pose == "olhando":
        hx, hy = 138 + 6 * math.sin(t * 1.3 + sd), -166 + bob * 0.6
        ptos = [base, (112, -48), (92, -122), (hx - 18, hy + 30)]
    elif corre:
        hx, hy = 188, -112 + bob * 0.7
        ptos = [base, (108, -44), (150, -86), (hx - 24, hy + 18)]
    else:
        up = 14 * peito
        hx, hy = 130 + 4 * math.sin(t * 1.5 + sd) + 6 * peito, -176 - up + bob * 0.6
        ptos = [base, (96, -58 - 6 * peito), (80 + 6 * peito, -124 - up), (hx - 12, hy + 32)]
    B.tubo(ctx, ptos, pesc, 26, sd + 80)
    if not sil:
        traco(ctx, [(p[0] + 6, p[1] + 2) for p in ptos[1:]], lw=8, cor=clareia(pesc, 0.25), seed=sd + 81, amp=0.5, alpha=0.7)
    # gola de penas na base do pescoco
    B.F(ctx, B.EL(66, -2 + bob, 38, 30, 14, -0.5), pen, sd + 82, lw=5, amp=1.0)
    ctx.save(); ctx.translate(hx, hy)
    if pose == "bicando":
        ctx.rotate(0.95)
    elif pose == "olhando":
        ctx.rotate(0.38)
    elif corre:
        ctx.rotate(0.12)
    # topete de 3 fios finos
    for k, (dx, dy, a_) in enumerate(((-8, -16, -2.2), (0, -19, -1.75), (9, -16, -1.35))):
        traco(ctx, [(dx, dy), (dx + math.cos(a_) * 24, dy + math.sin(a_) * 24 + 4 * math.sin(t * 4 + k))], lw=5, cor=pen3, seed=sd + 84 + k, amp=0.5)
    B.F(ctx, B.EL(0, 0, 33, 24, 20, -0.05), pesc, sd + 90, sombra=True, sb=0.1, lw=5.5)
    # bico curto e baixo (duas pecas, abre um pouco ao bicar)
    ab = 5 if pose != "bicando" else 5 + 6 * math.sin(t * 9 + sd) ** 2
    B.F(ctx, [(16, -9), (58, -2), (62, 5), (18, 6)], bico, sd + 91, lw=4.5, amp=0.5)
    B.F(ctx, [(16, 6), (56, 6 + ab * 0.3), (50, 15 + ab), (16, 15)], escurece(bico, 0.12), sd + 92, lw=4.5, amp=0.5)
    if sil:
        B.F(ctx, B.EL(10, -6, 7, 8, 10), hexc("#FFD23F"), sd + 93, lw=0)
    else:
        look = P["look"]
        lid = P["lid"]
        ex, ey = 8, -6
        B.olho(ctx, ex, ey, 14, 15, look, lid, pesc, sd + 94, pupila=0.5, feliz=P["feliz"], anel=(None if P["feliz"] else hexc("#E9A93A")))
        if expr in ("julgando", "desconfiado", "assustado", "feliz"):
            B.sobrancelhas(ctx, [(ex, ey, 14, 15, 1)], expr, sd + 95)
    ctx.restore()
    ctx.restore()
    if sil:
        return {"corpo": (-300, -200, 260, 212)}
    return {"corpo": (-300, -200, 260, 212), "rosto": (hx - 34, hy - 34, hx + 70, hy + 30)}


def desenha(ctx, S, P, st, vista):
    if vista != "perfil":
        raise SystemExit("bicho emu: so a vista perfil")
    return desenha_emu(ctx, S, P, st)


POSES = []
for _p in ("parado", "bicando", "olhando", "corre"):
    for _t in (0.3, 1.1):
        POSES.append((f"{_p} t{_t}", dict(especie="emu", vista="perfil", pose=_p, expressao=("julgando" if _p == "olhando" else "neutro"), _t=_t)))
for _i, _t in enumerate((0.0, 0.17, 0.33, 0.5, 0.67, 0.83, 1.0, 1.17)):
    POSES.append((f"andando f{_i}", dict(especie="emu", vista="perfil", pose="parado", anda=True, _t=_t)))
    POSES.append((f"corre f{_i}", dict(especie="emu", vista="perfil", pose="corre", _t=_t)))
for _e in ("assustado", "feliz", "desconfiado", "julgando"):
    POSES.append((f"expr {_e}", dict(especie="emu", vista="perfil", expressao=_e)))
POSES += [("peito estufado", dict(especie="emu", vista="perfil", peito=1.0, expressao="feliz")),
          ("silhueta", dict(especie="emu", vista="perfil", silhueta=True))]
