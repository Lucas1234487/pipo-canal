"""Ícones soltos do PipoPop 2D ("tipo": "icone", ep015): qual = curtir | churrasqueira | macaco | arvore | lupa.
curtir: joinha pulsando (anime com `escala`). churrasqueira: grelha com brasa, chamas, espeto de carne e fumaça (sem marca).
macaco: silhueta de macaco num galho (gancho da parte 3). arvore: Y de parentesco (nó de baixo em 0,0 e braços para cima, `rotulo` no nó)."""
import math
import cairo
from estilo import INK, LW, BRANCO, hexc, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret


def _F(ctx, pts, cor, seed, **k):
    forma(ctx, pts, cor, seed=seed, **k)


def _curtir(ctx, st, t, pal, seed):
    cor = hexc(st.get("cor", "#FFC21A"))
    pul = 1 + 0.08 * math.sin(t * 7)
    ctx.save(); ctx.scale(pul, pul)
    _F(ctx, [(-120, -10), (-60, -10), (-60, 110), (-120, 110)], hexc("#2A7DE1"), seed + 1, lw=6, amp=0.6)   # punho da manga
    forma(ctx, [(-50, -4), (10, -70), (30, -150), (70, -150), (84, -100), (70, -36), (150, -36), (166, 10), (150, 100), (130, 114), (-50, 114)], cor, seed=seed + 2, lw=6, amp=0.8, sombreado=0.1)
    for k in range(3):
        traco(ctx, [(60, 20 + k * 30), (140, 20 + k * 30)], lw=5, cor=escurece(cor, 0.35), seed=seed + 5 + k, amp=0.4, alpha=0.8)
    ctx.restore()
    return {"corpo": (-130, -160, 175, 120), "texto": None}


def _churrasqueira(ctx, st, t, pal, seed):
    # chamas atrás/abaixo da grelha
    for i in range(7):
        x = -190 + i * 63
        h = 70 + 34 * math.sin(t * 9 + i * 1.7) + 14 * math.sin(t * 17 + i)
        ctx.move_to(x - 26, 0); ctx.curve_to(x - 22, -h * 0.5, x + 6, -h * 0.55, x, -h)
        ctx.curve_to(x + 20, -h * 0.5, x + 34, -h * 0.3, x + 26, 0); ctx.close_path()
        ctx.set_source_rgb(*hexc("#FF8A1F")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(x - 10, 0); ctx.curve_to(x - 8, -h * 0.3, x + 2, -h * 0.35, x, -h * 0.55)
        ctx.curve_to(x + 12, -h * 0.3, x + 14, -h * 0.15, x + 10, 0); ctx.close_path(); ctx.set_source_rgb(*hexc("#FFD21F")); ctx.fill()
    # espeto com carne
    ctx.save(); ctx.translate(0, -112); ctx.rotate(-0.05)
    traco(ctx, [(-260, 0), (260, 0)], lw=9, cor=hexc("#C9CED8"), seed=seed + 1, amp=0.4)
    for k, x in enumerate((-120, -30, 60, 150)):
        forma(ctx, pts_elipse(x, 0, 42, 38, 14), hexc("#B5382A") if k % 2 == 0 else hexc("#D9574B"), seed=seed + 4 + k, lw=5, amp=1.0, sombra=False)
        traco(ctx, [(x - 22, -10), (x + 20, 8)], lw=6, cor=hexc("#F6D6B8"), seed=seed + 9 + k, amp=0.4, alpha=0.8)
    ctx.restore()
    # corpo da churrasqueira
    forma(ctx, [(-250, 0), (250, 0), (206, 150), (-206, 150)], hexc("#3A3440"), seed=seed + 20, lw=6, amp=0.8, sombreado=0.1)
    for k in range(5):
        traco(ctx, [(-200 + k * 6, 30 + k * 24), (200 - k * 6, 30 + k * 24)], lw=7, cor=hexc("#5A5360"), seed=seed + 21 + k, amp=0.4)
    # fumaça
    for i in range(4):
        u = (t * 0.4 + i / 4) % 1.0
        ctx.arc(-120 + i * 80 + 20 * math.sin(u * 6 + i), -160 - u * 220, 22 + u * 30, 0, 2 * math.pi)
        ctx.set_source_rgba(0.85, 0.85, 0.88, 0.6 * (1 - u)); ctx.fill()
    return {"corpo": (-260, -420, 260, 150), "texto": None}


def _macaco(ctx, st, t, pal, seed):
    esc = hexc("#1B1330")
    bal = math.sin(t * 1.6) * 0.04
    traco(ctx, [(-260, -60), (-100, -48), (80, -70), (260, -40)], lw=34, cor=hexc("#6B4A32"), seed=seed + 1, amp=0.6)
    for k, (x, y) in enumerate(((-200, -100), (150, -120), (230, -80))):
        _F(ctx, pts_elipse(x, y, 60, 26, 14), hexc("#35A24A"), seed + 2 + k, lw=4, sombra=False, amp=0.8)
    ctx.save(); ctx.translate(0, -50); ctx.rotate(bal)
    traco(ctx, [(60, 40), (130, 90), (150, 20), (110, -20)], lw=18, cor=esc, seed=seed + 10, amp=0.4)   # rabo
    forma(ctx, pts_elipse(0, -20, 62, 80, 18), esc, seed=seed + 11, lw=5, amp=0.8, sombra=False)           # corpo
    for sg in (-1, 1):
        traco(ctx, [(sg * 50, -50), (sg * 96, -20), (sg * 120, -90)], lw=20, cor=esc, seed=seed + 12 + sg, amp=0.4)
    forma(ctx, pts_elipse(0, -130, 50, 48, 16), esc, seed=seed + 14, lw=5, amp=0.8, sombra=False)
    for sg in (-1, 1):
        forma(ctx, pts_elipse(sg * 56, -130, 20, 22, 10), esc, seed=seed + 15 + sg, lw=5, amp=0.6, sombra=False)
    forma(ctx, pts_elipse(0, -118, 32, 30, 14), hexc("#3A2D55"), seed=seed + 18, lw=0, amp=0.4, sombra=False)
    for sg in (-1, 1):
        ctx.arc(sg * 16, -138, 6, 0, 2 * math.pi); ctx.set_source_rgb(1, 0.85, 0.2); ctx.fill()
    ctx.restore()
    return {"corpo": (-270, -260, 270, 60), "texto": None}


def _arvore(ctx, st, t, pal, seed):
    cor = hexc(st.get("cor", "#FFF8EC"))
    dx, dy = st.get("dx", 200), st.get("dy", 230)
    for sg in (-1, 1):
        traco(ctx, [(0, 0), (sg * dx * 0.2, -dy * 0.35), (sg * dx, -dy)], lw=18, cor=INK, seed=seed + 1 + sg, amp=0.5)
        traco(ctx, [(0, 0), (sg * dx * 0.2, -dy * 0.35), (sg * dx, -dy)], lw=9, cor=cor, seed=seed + 3 + sg, amp=0.5)
    r = 44 + 4 * math.sin(t * 4)
    forma(ctx, pts_elipse(0, 0, r, r, 18), hexc("#FFC21A"), seed=seed + 7, lw=6, amp=0.6)
    tb = texto(ctx, st.get("rotulo", "PRIMOS"), 0, 0, 30, cor=INK, contorno=(1, 0.97, 0.9), sombra=False, max_w=r * 1.7) if st.get("rotulo") else None
    return {"corpo": (-dx - 60, -dy - 60, dx + 60, 50), "texto": tb}


def _lupa(ctx, st, t, pal, seed):
    ang = 0.1 * math.sin(t * 2.4)
    ctx.save(); ctx.rotate(ang)
    traco(ctx, [(60, 60), (140, 150)], lw=26, cor=hexc("#8A4B2A"), seed=seed + 1, amp=0)
    ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.set_source_rgba(0.75, 0.92, 1.0, 0.3); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke()
    ctx.arc(0, 0, 100, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFC21A")); ctx.set_line_width(10); ctx.stroke()
    traco(ctx, [(-52, -40), (-26, -66)], lw=11, cor=BRANCO, amp=0)
    ctx.restore()
    return {"corpo": (-120, -120, 160, 170), "texto": None}


def _galho(ctx, st, t, pal, seed):
    """Galho grosso com folhas balançando (ep019); `largura` (px, 620). Centro no meio do galho."""
    w = st.get("largura", 620) / 2
    bal = math.sin(t * 1.8) * 6
    traco(ctx, [(-w, 8), (-w * 0.3, -6), (w * 0.4, 6), (w, -8)], lw=40, cor=INK, seed=seed + 1, amp=0.6)
    traco(ctx, [(-w, 8), (-w * 0.3, -6), (w * 0.4, 6), (w, -8)], lw=28, cor=hexc("#7A4B2C"), seed=seed + 2, amp=0.6)
    traco(ctx, [(-w * 0.8, -4), (-w * 0.2, -14), (w * 0.5, -6)], lw=6, cor=hexc("#9A6338"), seed=seed + 3, amp=0.4, alpha=0.8)
    for k, fx in enumerate((-0.82, -0.45, 0.1, 0.55, 0.92)):
        x = fx * w; y = -10 if k % 2 == 0 else 14
        sg = -1 if k % 2 == 0 else 1
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.radians(bal * (1 + 0.3 * k) * 0.8))
        _F(ctx, pts_elipse(0, sg * 34, 24, 52, 14), hexc("#35A24A" if k % 2 else "#2E8F42"), seed + 5 + k, lw=4, sombra=False, amp=0.6)
        traco(ctx, [(0, sg * 8), (0, sg * 70)], lw=4, cor=hexc("#1F6B30"), seed=seed + 9 + k, amp=0.2, alpha=0.8)
        ctx.restore()
    return {"corpo": (-w - 20, -90, w + 20, 90), "texto": None}


def _inseto(ctx, st, t, pal, seed):
    """Besouro/mosquinha voando (ep019): asas batendo, corpo pequeno (~110 px)."""
    bz = math.sin(t * 38)
    ctx.save(); ctx.translate(3 * math.sin(t * 9), 4 * math.sin(t * 13))
    for sg in (-1, 1):
        ctx.save(); ctx.translate(sg * 8, -14); ctx.rotate(sg * (0.55 + 0.4 * bz))
        _F(ctx, pts_elipse(sg * 24, -16, 20, 40, 12), (0.85, 0.95, 1.0), seed + 1 + sg, lw=3, sombra=False, amp=0.4)
        ctx.restore()
    _F(ctx, pts_elipse(0, 8, 28, 36, 14), hexc(st.get("cor", "#E8452C")), seed + 4, lw=5, sombra=False, amp=0.6)
    traco(ctx, [(0, -20), (0, 40)], lw=4, cor=INK, seed=seed + 5, amp=0.2, alpha=0.7)
    for sx, sy in ((-11, 6), (11, 16), (-9, 24)):
        ctx.arc(sx, sy, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    _F(ctx, pts_elipse(0, -26, 17, 15, 12), INK, seed + 6, lw=3, sombra=False, amp=0.3)
    for sg in (-1, 1):
        ctx.arc(sg * 7, -28, 4, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        traco(ctx, [(sg * 6, -38), (sg * 16, -54)], lw=3, cor=INK, seed=seed + 7 + sg, amp=0.2)
    ctx.restore()
    return {"corpo": (-50, -70, 50, 58), "texto": None}

# ---------------- ep019 (29/11/2026): cafe, agulha, livro, alvo, leque, selfie, msg
def _cafe(ctx, st, t, pal, seed):
    """Café errando o copo: origem (0,0) = tampo do balcão. `desvio` (px, 210): quanto o fio de café cai ao lado do copo; `poca` 0 a 1 (poça no balcão)."""
    desvio = float(st.get("desvio", 210)); poca = float(st.get("poca", 0.0))
    cx = 120; sx = cx - desvio
    # poça
    if poca > 0.01:
        r = 20 + 150 * poca
        forma(ctx, pts_elipse(sx, 10, r, 20 + 12 * poca, 20), hexc("#5A3420"), seed=seed + 1, lw=5, amp=1.2, sombra=False)
    # copo (branco, alça)
    traco(ctx, [(cx + 76, -96), (cx + 128, -90), (cx + 128, -38), (cx + 70, -30)], lw=26, cor=INK, seed=seed + 2, amp=0.4)
    traco(ctx, [(cx + 76, -96), (cx + 128, -90), (cx + 128, -38), (cx + 70, -30)], lw=12, cor=hexc("#FFF8EC"), seed=seed + 3, amp=0.4)
    forma(ctx, [(cx - 84, -150), (cx + 84, -150), (cx + 64, -6), (cx - 64, -6)], hexc("#FFF8EC"), seed=seed + 4, lw=6, amp=0.8, sombreado=0.08)
    forma(ctx, [(cx - 78, -138), (cx + 78, -138), (cx + 74, -120), (cx - 74, -120)], hexc("#2A9D8F"), seed=seed + 5, lw=0, amp=0.3, sombra=False)
    # jarra de café inclinada, pingando no ar sobre o ponto errado
    ctx.save(); ctx.translate(sx - 70, -430); ctx.rotate(0.45 + 0.04 * math.sin(t * 7))
    forma(ctx, [(-70, -90), (70, -90), (86, 90), (-86, 90)], hexc("#3A2A22"), seed=seed + 6, lw=6, amp=0.8, sombreado=0.1)
    forma(ctx, [(-58, -10), (58, -10), (74, 82), (-74, 82)], hexc("#7A4A2C"), seed=seed + 7, lw=0, amp=0.5, sombra=False)
    forma(ctx, [(-74, -96), (74, -96), (66, -122), (-66, -122)], hexc("#C9CED8"), seed=seed + 8, lw=5, amp=0.5, sombra=False)
    traco(ctx, [(70, -50), (122, -40), (116, 30), (80, 40)], lw=16, cor=INK, seed=seed + 9, amp=0.3)
    ctx.restore()
    # fio de café
    top = -362
    for k in range(7):
        u = (t * 2.6 + k / 7) % 1.0
        y = top + u * (-top - 4)
        forma(ctx, pts_elipse(sx + 3 * math.sin(k + t * 9), y, 11, 24, 10), hexc("#6A3E22"), seed=seed + 20 + k, lw=3, amp=0.3, sombra=False)
    traco(ctx, [(sx, top), (sx, -8)], lw=10, cor=hexc("#6A3E22"), seed=seed + 12, amp=0.3)
    return {"corpo": (-260, -520, 320, 40), "texto": None}


def _agulha(ctx, st, t, pal, seed):
    """Agulha vertical gigante (buraco em (0,-170)) e a linha tentando entrar. `acerta` 0 a 1: 0 = a ponta da linha balança e erra; 1 = passa no buraco."""
    ac = max(0.0, min(1.0, float(st.get("acerta", 0.0))))
    ex, ey = 0, -170
    cor = hexc(st.get("cor_linha", "#E8352A"))
    # corpo da agulha
    forma(ctx, [(-18, -250), (18, -250), (12, 250), (0, 330), (-12, 250)], hexc("#C9CED8"), seed=seed + 1, lw=6, amp=0.5, sombreado=0.1)
    ctx.save(); path = pts_elipse(ex, ey, 24, 62, 18); forma(ctx, path, hexc("#2B2540"), seed=seed + 2, lw=6, amp=0.4, sombra=False); ctx.restore()
    # ponta da linha
    wob = 1 - ac
    tx = ex + wob * (190 * math.sin(t * 2.7) + 60 * math.sin(t * 5.3))
    ty = ey + wob * (70 * math.sin(t * 3.9 + 1.0)) - ac * 8
    base = (-320, 300)
    pts = [base, (-300 + 40 * math.sin(t * 2), 40), (tx - 120 * (1 - ac) - 60 * ac, ty + 140 * (1 - ac) + 40 * ac), (tx - 26 * ac, ty)]
    traco(ctx, pts, lw=18, cor=INK, seed=seed + 3, amp=0.5)
    traco(ctx, pts, lw=9, cor=cor, seed=seed + 4, amp=0.5)
    if ac > 0.5:   # sai do outro lado do buraco
        traco(ctx, [(ex + 6, ey - 4), (ex + 70, ey + 26 + 10 * math.sin(t * 3))], lw=18, cor=INK, seed=seed + 5, amp=0.3)
        traco(ctx, [(ex + 6, ey - 4), (ex + 70, ey + 26 + 10 * math.sin(t * 3))], lw=9, cor=cor, seed=seed + 6, amp=0.3)
    return {"corpo": (-330, -260, 330, 340), "texto": None}


def _livro(ctx, st, t, pal, seed):
    """Livro aberto com linhas de texto; as páginas respiram."""
    f = 1 + 0.02 * math.sin(t * 3)
    for sg in (-1, 1):
        forma(ctx, [(0, -150), (sg * 250 * f, -170), (sg * 260 * f, 150), (0, 170)], hexc("#FFF8EC"), seed=seed + 1 + sg, lw=6, amp=0.8, sombreado=0.06)
        for k in range(6):
            y = -110 + k * 44
            traco(ctx, [(sg * 36, y + 4), (sg * 220 * f, y - 6)], lw=8, cor=hexc("#8A7F9C"), seed=seed + 5 + k * 3 + sg, amp=0.4, alpha=0.9)
    traco(ctx, [(0, -150), (0, 170)], lw=8, seed=seed + 20, amp=0.3)
    forma(ctx, [(-270, 160), (270, 160), (250, 196), (-250, 196)], hexc("#2A7DE1"), seed=seed + 21, lw=6, amp=0.5, sombra=False)
    return {"corpo": (-280, -180, 280, 200), "texto": None}


def _alvo(ctx, st, t, pal, seed):
    """Alvo de dardos; `acerta` 0 a 1: o dardo entra no centro (com 0 ele balança fora)."""
    ac = max(0.0, min(1.0, float(st.get("acerta", 0.0))))
    for r, c in ((170, "#FFF8EC"), (130, "#E8352A"), (90, "#FFF8EC"), (50, "#E8352A"), (20, "#FFC21A")):
        forma(ctx, pts_elipse(0, 0, r, r, 28), hexc(c), seed=seed + r, lw=5, amp=0.5, sombra=(r == 170))
    dx = (1 - ac) * (120 + 40 * math.sin(t * 3)); dy = (1 - ac) * (-90 + 20 * math.sin(t * 4))
    traco(ctx, [(dx + 150, dy - 130), (dx, dy)], lw=14, cor=INK, seed=seed + 1, amp=0.2)
    traco(ctx, [(dx + 150, dy - 130), (dx + 6, dy - 4)], lw=7, cor=hexc("#2A7DE1"), seed=seed + 2, amp=0.2)
    forma(ctx, [(dx + 140, dy - 120), (dx + 200, dy - 150), (dx + 176, dy - 96)], hexc("#FFC21A"), seed=seed + 3, lw=4, amp=0.3, sombra=False)
    return {"corpo": (-190, -190, 220, 190), "texto": None}


def _leque(ctx, st, t, pal, seed):
    """Leque de visão: setor translúcido saindo do centro. `campo` (graus, 360 = em volta), `raio` (px, 420), `orient` (graus; 0 = para cima, 90 = direita), `cor`."""
    campo = max(10.0, min(360.0, float(st.get("campo", 360))))
    R = float(st.get("raio", 420)) * (1 + 0.025 * math.sin(t * 4))
    cor = hexc(st.get("cor", "#FFD84A"))
    ori = math.radians(float(st.get("orient", 0)) - 90)
    a0, a1 = ori - math.radians(campo) / 2, ori + math.radians(campo) / 2
    if campo >= 359:
        ctx.arc(0, 0, R, 0, 2 * math.pi)
    else:
        ctx.move_to(0, 0); ctx.arc(0, 0, R, a0, a1); ctx.close_path()
    ctx.set_source_rgba(*cor, 0.30); ctx.fill_preserve()
    ctx.save(); ctx.set_dash([22, 16], (t * 60) % 38); ctx.set_line_width(8); ctx.set_source_rgba(*INK, 0.85); ctx.stroke(); ctx.restore()
    if campo >= 359:
        ctx.arc(0, 0, R, 0, 2 * math.pi); ctx.set_dash([22, 16], (t * 60) % 38); ctx.set_line_width(4); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.stroke(); ctx.set_dash([])
    return {"corpo": (-R, -R, R, R), "texto": None}


def _selfie(ctx, st, t, pal, seed):
    """Tela de celular genérico num selfie falhado: só aparece uma orelha. `orelha` 0 a 1 (aparece com pop)."""
    o = max(0.0, min(1.0, float(st.get("orelha", 1.0))))
    forma(ctx, pts_ret(-240, -430, 480, 860, 44), hexc("#1B1330"), seed=seed + 1, lw=7, amp=0.5)
    forma(ctx, pts_ret(-212, -400, 424, 790, 30), hexc("#CFE9F5"), seed=seed + 2, lw=4, amp=0.3, sombra=False)
    ctx.save(); ctx.rectangle(-212, -400, 424, 790); ctx.clip()
    g = cairo.LinearGradient(0, -400, 0, 390); g.add_color_stop_rgb(0, *hexc("#8FD3F0")); g.add_color_stop_rgb(1, *hexc("#FFE3A8"))
    ctx.set_source(g); ctx.paint()
    pele = hexc("#C98A5A")
    forma(ctx, [(-300, 390), (-260, 120), (-100, 40), (120, 40), (260, 120), (300, 390)], hexc("#2A7DE1"), seed=seed + 3, lw=6, amp=0.8, sombra=False)   # ombro
    forma(ctx, pts_elipse(-40, -80, 170, 210, 24), hexc("#2B2236"), seed=seed + 4, lw=6, amp=0.8, sombra=False)       # cabelo (de costas)
    if o > 0.01:
        sc = 0.3 + 0.7 * o
        ctx.save(); ctx.translate(120, -80); ctx.scale(sc, sc)
        forma(ctx, pts_elipse(0, 0, 64, 96, 20), pele, seed=seed + 5, lw=6, amp=0.8, sombra=False)
        traco(ctx, [(-8, -56), (22, -40), (24, 30), (-4, 56)], lw=9, cor=escurece(pele, 0.35), seed=seed + 6, amp=0.5)
        traco(ctx, [(-22, -20), (4, -10), (6, 22)], lw=7, cor=escurece(pele, 0.35), seed=seed + 7, amp=0.5)
        ctx.restore()
    ctx.restore()
    ctx.arc(0, 440, 38, 0, 2 * math.pi); ctx.set_source_rgb(*BRANCO); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    return {"corpo": (-250, -440, 250, 480), "texto": None}


def _msg(ctx, st, t, pal, seed):
    """Celular genérico com conversa 'MÃE' + coração e botão de enviar; `envia` 0 a 1 (o balão do vídeo sobe e voa)."""
    env = max(0.0, min(1.0, float(st.get("envia", 0.0))))
    forma(ctx, pts_ret(-250, -440, 500, 880, 46), hexc("#1B1330"), seed=seed + 1, lw=7, amp=0.5)
    forma(ctx, pts_ret(-222, -408, 444, 816, 30), hexc("#FFF8EC"), seed=seed + 2, lw=4, amp=0.3, sombra=False)
    forma(ctx, [(-222, -408), (222, -408), (222, -290), (-222, -290)], hexc("#E8452C"), seed=seed + 3, lw=0, amp=0.3, sombra=False)
    tb = texto(ctx, "MÃE", -40, -350, 76, cor=BRANCO, contorno=INK, sombra=False)
    ctx.save(); ctx.translate(100, -350 + 4 * math.sin(t * 6)); sc = 1 + 0.08 * math.sin(t * 6); ctx.scale(sc, sc)
    ctx.move_to(0, 26); ctx.curve_to(-52, -10, -30, -54, 0, -26); ctx.curve_to(30, -54, 52, -10, 0, 26); ctx.close_path()
    ctx.set_source_rgb(*hexc("#FF3D6E")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke(); ctx.restore()
    # balão com o vídeo
    by = 20 - 360 * env
    al = 1 - max(0.0, (env - 0.8) / 0.2)
    ctx.save(); ctx.translate(0, by); 
    forma(ctx, pts_ret(-170, -90, 340, 180, 30), hexc("#2A7DE1"), seed=seed + 4, lw=6, amp=0.6, sombra=False)
    ctx.arc(0, 0, 44, 0, 2 * math.pi); ctx.set_source_rgb(*BRANCO); ctx.fill()
    ctx.move_to(-14, -26); ctx.line_to(30, 0); ctx.line_to(-14, 26); ctx.close_path(); ctx.set_source_rgb(*hexc("#2A7DE1")); ctx.fill()
    ctx.restore()
    # botão enviar
    ctx.arc(120, 330, 56, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#3DAA3A")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(100, 352); ctx.line_to(100, 308); ctx.line_to(150, 330); ctx.close_path(); ctx.set_source_rgb(*BRANCO); ctx.fill()
    return {"corpo": (-260, -450, 260, 450), "texto": tb}


QUAIS = {"cafe": _cafe, "agulha": _agulha, "livro": _livro, "alvo": _alvo, "leque": _leque, "selfie": _selfie, "msg": _msg, "galho": _galho, "inseto": _inseto, "lupa": _lupa, "curtir": _curtir, "churrasqueira": _churrasqueira, "macaco": _macaco, "arvore": _arvore}


def desenha_icone(ctx, st, t, pal, seed):
    q = st.get("qual", "curtir")
    if q not in QUAIS:
        raise SystemExit(f"icone: qual '{q}' não existe. Use: {', '.join(QUAIS)}")
    return QUAIS[q](ctx, st, t, pal, seed)
