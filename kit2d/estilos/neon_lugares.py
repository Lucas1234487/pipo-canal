"""Lugar e objetos do estilo neon_cinema (H 2026-12-06, "Esse Papai Noel saiu do lugar"): UMA sala de Natal a noite, so com a luz do pisca-pisca da arvore.
Escolha: a primeira palavra de cena["lugar"] antes dos ":" ("sala: ..."). Campos da cena: titulo ("CENA 3"), subtitulo (a hora, "23:47"), escuro (lista [[t0,t1],...] de apagoes
em tempo absoluto: a sala fica quase preta, so o contorno neon), tudo_escuro (True = cena inteira no escuro), modo ("abajur" = pisca-pisca desligado, luz quente firme).
HUD do cinema (tira de filme, "CENA N", colunas de neon) desenhado em coordenadas de TELA (nao anda com a camera). Sala em coordenadas de mundo (1080 x 1920).
ESCALA: 326 px = 1 m (adulto 1,65 m = 538 px = humano escala 0,80; Papai Noel 1,80 m = 587 px). Objetos: origem no CENTRO da pegada no chao (y=0), y negativo para cima.
A luz colorida do pisca-pisca e o escurecimento entram em pos_camada('primeiro_plano') por cima de tudo que e' "meio": por isso objetos da sala usam camada 'meio'."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, MARG, hexc
import estilos.neon_cinema as N
from estilos.neon_cinema import _neon, _brilho, _soma, _texto_condensado, CIANO, MAGENTA, SW, SH, PITCH
from estilos.maquete import _para_pil, _para_surf

LUGARES = ("sala",)
CHAO = 1340                 # base da parede (linha do rodape)
ARV_X, ARV_Y = 905, 1350    # arvore: pegada
ARV_LUZ = (905, 1000)       # centro da luz do pisca-pisca
CORES_LUZ = [(1.0, 0.18, 0.28), (0.2, 1.0, 0.55), (0.0, 0.9, 1.0), (1.0, 0.17, 0.84), (1.0, 0.7, 0.2)]
_cache = {}


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return cab if cab in LUGARES else None


def _suave(x):
    return max(0.0, min(1.0, x))


def escuro_em(lista, t, tudo=False, borda=0.04):
    """0 (aceso) a 1 (apagado) em t; lista de [t0, t1] em tempo absoluto; borda curta (o pisca-pisca estala, nao esmaece)."""
    if tudo:
        return 1.0
    k = 0.0
    for a, b in (lista or []):
        k = max(k, _suave((t - a) / borda + 0.001) * _suave((b - t) / borda + 0.001))
    return k


# ------------------------------------------------------------------ primitivas
def poly(ctx, pts, cor, borda=None, lw=4, a=1.0):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgba(*hexc(cor), a)
    if borda:
        ctx.fill_preserve(); ctx.set_source_rgba(*hexc(borda), 0.95); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    else:
        ctx.fill()


def rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()


def caixa(ctx, x, y, w, h, cor, borda=None, lw=4, r=8, a=1.0):
    rr(ctx, x, y, w, h, r)
    ctx.set_source_rgba(*hexc(cor), a)
    if borda:
        ctx.fill_preserve(); ctx.set_source_rgba(*hexc(borda), 0.95); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()


def elip(ctx, x, y, rx, ry, cor, borda=None, lw=3, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, math.tau); ctx.restore()
    ctx.set_source_rgba(*hexc(cor), a)
    if borda:
        ctx.fill_preserve(); ctx.set_source_rgba(*hexc(borda), 0.95); ctx.set_line_width(lw); ctx.stroke()
    else:
        ctx.fill()


def luz_radial(ctx, x, y, r, cor, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *cor, a); g.add_color_stop_rgba(1, *cor, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, math.tau); ctx.fill()


def fio(ctx, pts, cor, lw, a=1.0):
    """Traco de neon fino (halo + nucleo) sem desfoque: barato para objetos que mexem."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgba(*cor, 0.30 * a); ctx.set_line_width(lw * 3); ctx.stroke_preserve()
    ctx.set_source_rgba(*cor, 0.9 * a); ctx.set_line_width(lw); ctx.stroke_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.6 * a); ctx.set_line_width(max(1.2, lw * 0.3)); ctx.stroke()


# ------------------------------------------------------------------ HUD de cinema (tela fixa) e sala (mundo)
def _hud(titulo, sub):
    k = ("hud", titulo, sub)
    if k in _cache:
        return _cache[k]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH)
    c = cairo.Context(s); c.set_source_rgb(0, 0, 0); c.paint(); c.translate(MARG, MARG)
    _texto_condensado(c, titulo, 540, 470, 230, 900); _neon(c, MAGENTA, 11)                 # "CENA N" em contorno
    _texto_condensado(c, sub, 540, 300, 84, 760); _neon(c, CIANO, 6)                        # a hora da noite
    for x in (40, W - 40):                                                                    # colunas de neon da moldura
        c.move_to(x, 250); c.line_to(x, H - 40); _neon(c, CIANO, 4, 0.55)
    s.flush()
    nit = _para_pil(s); bri = _brilho(nit)
    _cache[k] = (_para_surf(nit), _para_surf(bri))
    return _cache[k]


def _sala_glow():
    """Contornos neon da sala (janela, rodape, grade do chao, borda do tapete): estaticos, desfocados uma vez."""
    if "sala" in _cache:
        return _cache["sala"]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, SW, SH)
    c = cairo.Context(s); c.set_source_rgb(0, 0, 0); c.paint(); c.translate(MARG, MARG)
    c.save(); c.rectangle(-MARG, CHAO, SW, SH); c.clip()
    for i in range(-16, 17):                                                                 # grade do chao (linhas de fuga)
        c.move_to(540 + i * 14, CHAO); c.line_to(540 + i * 230, 2400); c.set_source_rgba(*MAGENTA, 0.50); c.set_line_width(3); c.stroke()
    for k in range(1, 14):
        y = CHAO + 20 * k ** 1.8
        c.move_to(-MARG, y); c.line_to(W + MARG, y); c.set_source_rgba(*MAGENTA, min(0.6, 0.15 + k * 0.05)); c.set_line_width(2 + k * 0.3); c.stroke()
    c.restore()
    c.move_to(-MARG, CHAO); c.line_to(W + MARG, CHAO); _neon(c, CIANO, 6)                      # rodape
    c.rectangle(110, 520, 290, 470); _neon(c, CIANO, 6)                                       # janela
    c.move_to(255, 520); c.line_to(255, 990); _neon(c, CIANO, 3, 0.8); c.move_to(110, 755); c.line_to(400, 755); _neon(c, CIANO, 3, 0.8)
    for x in (300, 780):                                                                      # molduras de parede (quadros)
        pass
    c.move_to(150, 1415); c.line_to(1000, 1415); c.line_to(1055, 1610); c.line_to(95, 1610); c.close_path(); _neon(c, MAGENTA, 6)   # borda do tapete
    s.flush()
    nit = _para_pil(s); bri = _brilho(nit)
    _cache["sala"] = (_para_surf(nit), _para_surf(bri))
    return _cache["sala"]


def fundo_sala(ctx, t, cena):
    titulo = str(cena.get("titulo") or "CENA 1").upper(); sub = str(cena.get("subtitulo") or "23:41").upper()
    g = cairo.LinearGradient(0, -MARG, 0, H + MARG)
    g.add_color_stop_rgb(0, *hexc("#07050F")); g.add_color_stop_rgb(CHAO / (H + 2 * MARG) + 0.1, *hexc("#1D0E3E")); g.add_color_stop_rgb(1, *hexc("#0A0618"))
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CHAO + MARG); ctx.set_source(g); ctx.fill()                  # parede
    for x in range(-MARG, W + MARG, 90):                                                                   # papel de parede: listras fundas
        ctx.rectangle(x, -MARG, 44, CHAO + MARG); ctx.set_source_rgba(0.5, 0.2, 0.8, 0.06); ctx.fill()
    g2 = cairo.LinearGradient(0, CHAO, 0, H + MARG); g2.add_color_stop_rgb(0, *hexc("#150A2C")); g2.add_color_stop_rgb(1, *hexc("#07040F"))
    ctx.rectangle(-MARG, CHAO, W + 2 * MARG, H + MARG - CHAO); ctx.set_source(g2); ctx.fill()               # piso
    # janela: noite com lua, vidro, cortina
    ctx.rectangle(110, 520, 290, 470); ctx.set_source_rgb(*hexc("#0E1A3A")); ctx.fill()
    luz_radial(ctx, 300, 640, 120, (0.8, 0.9, 1.0), 0.35); elip(ctx, 300, 640, 30, 30, "#E6F2FF", a=0.95)
    for (sx, sy) in ((160, 600), (210, 560), (350, 700), (170, 800), (350, 880)):
        elip(ctx, sx, sy, 3, 3, "#BFE6FF", a=0.8)
    poly(ctx, [(96, 505), (150, 505), (190, 1010), (96, 1010)], "#4A1442", "#FF2BD6", 3, 0.95)              # cortina esquerda
    poly(ctx, [(415, 505), (360, 505), (322, 1010), (415, 1010)], "#4A1442", "#FF2BD6", 3, 0.95)             # cortina direita
    # tapete
    poly(ctx, [(150, 1415), (1000, 1415), (1055, 1610), (95, 1610)], "#5A1B63", None)
    for k in (0.25, 0.5, 0.75):
        y = 1415 + 195 * k; x0 = 150 - 55 * k; x1 = 1000 + 55 * k
        ctx.move_to(x0 + 40, y); ctx.line_to(x1 - 40, y); ctx.set_source_rgba(*CIANO, 0.18); ctx.set_line_width(3); ctx.stroke()
    # brilhos neon (halo pulsando + nucleo)
    pulso = 0.78 + 0.22 * math.sin(t * 3.0)
    if math.sin(t * 13.0) * math.sin(t * 5.3) > 0.94:
        pulso *= 0.7
    esc = escuro_em(cena.get("escuro"), t, bool(cena.get("tudo_escuro")))
    (ns, nd), (bs, bd) = _sala_glow()
    _soma(ctx, bs, -MARG, -MARG, pulso * (1 - 0.35 * esc)); _soma(ctx, ns, -MARG, -MARG, 1.0 - 0.3 * esc)
    # HUD fixo na tela: tira de filme + CENA N + hora
    ctx.save(); ctx.identity_matrix()
    (hs, hd), (hbs, hbd) = _hud(titulo, sub)
    _soma(ctx, hbs, -MARG, -MARG, pulso); _soma(ctx, hs, -MARG, -MARG, 1.0)
    (ts, td), (tbs, tbd) = N._cache_tira()
    off = -MARG - ((t * 70) % PITCH)
    _soma(ctx, tbs, off, 40, pulso * 0.9); _soma(ctx, ts, off, 40, 1.0)
    ctx.restore()


def pos_camada_sala(ctx, t, camada, cena):
    if camada == "fundo":
        K.vinheta(ctx, 0.5, (0.0, 0.0, 0.04))
        return
    if camada != "primeiro_plano":
        return
    esc = escuro_em(cena.get("escuro"), t, bool(cena.get("tudo_escuro")))
    abajur = cena.get("modo") == "abajur"
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.clip()
    if abajur:                                           # luz quente firme do abajur de chao, sem piscar
        ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source_rgba(0.06, 0.02, 0.10, 0.18); ctx.fill()
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
        luz_radial(ctx, 700, 1130, 680, (1.0, 0.72, 0.38), 0.34); luz_radial(ctx, 700, 1000, 260, (1.0, 0.85, 0.55), 0.20)
        ctx.restore()
    else:
        a_esc = 0.38 + 0.34 * esc                       # penumbra normal; apagao quase preto
        ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source_rgba(0.02, 0.0, 0.08, a_esc); ctx.fill()
        if esc < 0.99:                                   # pisca-pisca aceso: poca de luz colorida que gira
            ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
            f = (1 - esc)
            for i in range(3):
                ci = int(t * 2.2 + i) % len(CORES_LUZ)
                c0 = CORES_LUZ[ci]; c1 = CORES_LUZ[(ci + 1) % len(CORES_LUZ)]; u = (t * 2.2 + i) % 1.0
                cor = tuple(c0[k] * (1 - u) + c1[k] * u for k in range(3))
                luz_radial(ctx, ARV_LUZ[0] - i * 210, ARV_LUZ[1] + 60 * i, 560, cor, 0.22 * f * (0.7 + 0.3 * math.sin(t * 7 + i)))
            ctx.restore()
        if esc > 0.05:                                   # no apagao so o contorno neon fica (fraco)
            (ns, nd), (bs, bd) = _sala_glow()
            _soma(ctx, bs, -MARG, -MARG, 0.5 * esc); _soma(ctx, ns, -MARG, -MARG, 0.35 * esc)
    ctx.restore()
    ctx.save(); ctx.identity_matrix(); N.pos_camada(ctx, t, "primeiro_plano", None); ctx.restore()      # poltronas do cinema em silhueta, fixas na tela


# ------------------------------------------------------------------ OBJETOS (origem: centro da pegada no chao, y=0; y negativo = para cima)
def arvore(ctx, st, t, pal, seed):
    """Arvore de Natal de 2,0 m (652 px) com pisca-pisca. st: escuro (lista de apagoes) | tudo_escuro | desligado."""
    esc = 1.0 if st.get("desligado") else escuro_em(st.get("escuro"), t, bool(st.get("tudo_escuro")))
    caixa(ctx, -34, -62, 68, 62, "#5A1A26", "#FF2BD6", 3, 6)                                     # vaso
    caixa(ctx, -16, -112, 32, 54, "#3A1F14", "#00E5FF", 2, 4)                                    # tronco
    cam = [(-170, -90, 9), (-140, -250, 12), (-105, -430, 14), (-70, -590, 12)]                  # camadas (largura meia, y base)
    pts_l = []
    for k, (hw, yb, _) in enumerate(((165, -110, 0), (135, -260, 0), (102, -420, 0), (68, -560, 0))):
        topo = yb - (210 if k < 3 else 92)
        poly(ctx, [(-hw, yb), (hw, yb), (hw * 0.12, topo), (-hw * 0.12, topo)], "#0B4638" if k % 2 == 0 else "#0F5642", "#3DFF8A", 3.5)
        pts_l.append((hw, yb, topo))
    # estrela
    ctx.save(); ctx.translate(0, -640)
    for a in range(10):
        r = 28 if a % 2 == 0 else 12
        (ctx.move_to if a == 0 else ctx.line_to)(math.cos(a * math.pi / 5 - math.pi / 2) * r, math.sin(a * math.pi / 5 - math.pi / 2) * r)
    ctx.close_path(); ctx.set_source_rgba(1, 0.76, 0.25, 1 - 0.75 * esc); ctx.fill(); ctx.restore()
    # bolinhas do pisca-pisca (posicoes fixas ao longo de cada camada)
    n = 0
    for k, (hw, yb, topo) in enumerate(pts_l):
        for j in range(7 if k < 3 else 4):
            u = (j + 0.5) / (7 if k < 3 else 4)
            x = (u - 0.5) * 2 * hw * (1 - 0.82 * 0.6 * (k == 3) ) * 0.8
            y = yb - 14 - ((u - 0.5) ** 2) * 40 * (-1) - (abs(u - 0.5) * 18)
            ci = (n + int(t * 2.0)) % len(CORES_LUZ)
            br = (0.55 + 0.45 * math.sin(t * 5 + n * 1.9)) * (1 - 0.92 * esc)
            cor = CORES_LUZ[ci]
            ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); luz_radial(ctx, x, y, 34, cor, 0.55 * br); ctx.restore()
            elip(ctx, x, y, 8, 8, "#2A2A2A" if esc > 0.5 else "#FFFFFF", None, a=1.0)
            ctx.set_source_rgba(*cor, 0.25 + 0.75 * br); ctx.arc(x, y, 8, 0, math.tau); ctx.fill()
            n += 1
    return {"corpo": (-170, -652, 170, 0)}


def sofa(ctx, st, t, pal, seed):
    """Sofa de 2 lugares: 520 px (1,6 m); encosto no topo a 293 px (0,9 m); assento a 150 px; 60 px de vao embaixo (o gato cabe)."""
    w = st.get("w", 520); h = w / 2
    ctx.save()
    caixa(ctx, -h + 20, -62, w - 40, 62, "#04020A", None)                                          # vao escuro embaixo
    for x in (-h + 24, h - 24 - 22):
        caixa(ctx, x, -62, 22, 62, "#12081F", "#FF2BD6", 2, 3)                                      # pes
    caixa(ctx, -h + 70, -293, w - 140, 150, "#2F1566", "#FF2BD6", 4, 22)                            # encosto
    for x in (-h + 78, 4):
        caixa(ctx, x, -270, (w - 164) / 2 - 4, 120, "#37197A", "#7A2BFF", 3, 18)                    # almofadas do encosto
    caixa(ctx, -h + 54, -150, w - 108, 92, "#3A1A80", "#FF2BD6", 4, 14)                             # assento
    for x in (-h + 62, 2):
        caixa(ctx, x, -150, (w - 124) / 2 - 2, 56, "#47209A", "#7A2BFF", 3, 14)                     # almofadas do assento
    for sx in (-1, 1):                                                                                # bracos
        caixa(ctx, (-h if sx < 0 else h - 70), -200, 70, 140, "#33176F", "#FF2BD6", 4, 20)
    ctx.restore()
    return {"corpo": (-h, -293, h, 0)}


def rack(ctx, st, t, pal, seed):
    """Rack baixo (0,58 m) com o molho de chaves e o chaveiro de aviao em cima."""
    w = st.get("w", 330); hh = 190
    caixa(ctx, -w / 2, -hh, w, hh - 26, "#2B1448", "#00E5FF", 4, 8)
    for sx in (-1, 1):
        caixa(ctx, sx * (w / 2 - 36) - 10, -26, 20, 26, "#12081F", "#00E5FF", 2, 3)
    ctx.move_to(-w / 2 + 14, -hh + 62); ctx.line_to(w / 2 - 14, -hh + 62); ctx.set_source_rgba(*CIANO, 0.5); ctx.set_line_width(2); ctx.stroke()
    caixa(ctx, -w / 2 + 28, -hh + 80, w / 2 - 44, 70, "#1B0B33", "#7A2BFF", 3, 6); caixa(ctx, 14, -hh + 80, w / 2 - 44, 70, "#1B0B33", "#7A2BFF", 3, 6)
    if st.get("chaves"):
        ctx.save(); ctx.translate(50, -hh - 2)
        elip(ctx, 0, -6, 24, 7, "#C9B26B", "#FFE08A", 2)                                             # argola de chaves
        poly(ctx, [(-30, -10), (-4, -10), (-4, -3), (-30, -3)], "#D9C27A", "#FFE08A", 1.5); poly(ctx, [(4, -10), (30, -10), (30, -3), (4, -3)], "#D9C27A", "#FFE08A", 1.5)
        poly(ctx, [(34, -8), (50, -4), (62, -14), (66, -12), (60, -2), (72, 4), (70, 8), (56, 4), (48, 8), (44, 4), (40, 0)], "#FF2BD6", "#FFB6EE", 1.5)   # chaveiro de aviao
        ctx.restore()
    return {"corpo": (-w / 2, -hh, w / 2, 0)}


def relogio(ctx, st, t, pal, seed):
    """Relogio de parede (centro = origem; use parede=True). st.min: minuto (float) da hora 23."""
    r = 84
    elip(ctx, 0, 0, r + 8, r + 8, "#0D0620", None); ctx.arc(0, 0, r + 8, 0, math.tau); ctx.set_source_rgba(*CIANO, 0.28); ctx.set_line_width(14); ctx.stroke()
    elip(ctx, 0, 0, r, r, "#150A2C", None)
    ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgba(*CIANO, 0.95); ctx.set_line_width(6); ctx.stroke(); ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(2); ctx.stroke()
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(math.sin(a) * (r - 18), -math.cos(a) * (r - 18)); ctx.line_to(math.sin(a) * (r - 6), -math.cos(a) * (r - 6))
        ctx.set_source_rgba(*MAGENTA, 0.95); ctx.set_line_width(5 if i % 3 == 0 else 3); ctx.stroke()
    m = float(st.get("min", 41)); hh = (23 + m / 60.0) % 12
    ah, am = hh * math.pi / 6, m * math.pi / 30
    fio(ctx, [(0, 0), (math.sin(ah) * (r * 0.5), -math.cos(ah) * (r * 0.5))], (1.0, 0.7, 0.2), 7)
    fio(ctx, [(0, 0), (math.sin(am) * (r * 0.78), -math.cos(am) * (r * 0.78))], (0.0, 0.9, 1.0), 5)
    elip(ctx, 0, 0, 7, 7, "#FFFFFF")
    return {"corpo": (-r, -r, r, r)}


def noel(ctx, st, t, pal, seed):
    """Papai Noel de tamanho real (1,80 m = 587 px), boneco de loja parado: sorriso fixo, olhos de vidro nos oculos redondos, bracos duros ao lado do corpo."""
    luz = CORES_LUZ[int(t * 2.2) % len(CORES_LUZ)]
    ver, ver2, bco, pre = "#8E1224", "#5E0A16", "#D9D6E2", "#0B0A10"
    for sx in (-1, 1):                                                                              # botas e calcas
        poly(ctx, [(sx * 6, -52), (sx * 62, -52), (sx * 66, -14), (sx * 84, -6), (sx * 84, 0), (sx * 4, 0)], pre, "#00E5FF", 2.5)
        caixa(ctx, sx * 34 - 30, -62, 60, 20, bco, None, 0, 8)                                       # punho de pelo da bota
        poly(ctx, [(sx * 4, -54), (sx * 64, -54), (sx * 60, -250), (sx * 4, -250)], ver, "#C0586A", 2.5)
    # bracos duros
    for sx in (-1, 1):
        fio_pts = [(sx * 84, -384), (sx * 120, -300), (sx * 134, -246)]
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.move_to(*fio_pts[0]); ctx.curve_to(sx * 108, -352, sx * 124, -300, sx * 134, -262)
        ctx.set_source_rgb(*hexc(ver2)); ctx.set_line_width(58); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc(ver)); ctx.set_line_width(50); ctx.stroke()
        elip(ctx, sx * 134, -258, 32, 14, bco, None); elip(ctx, sx * 137, -234, 21, 21, "#F4EFE6", "#FFFFFF", 2)     # punho e luva
    # casaco
    poly(ctx, [(-106, -232), (106, -232), (126, -296), (96, -396), (50, -412), (-50, -412), (-96, -396), (-126, -296)], ver, "#FF7A8C", 3)
    caixa(ctx, -112, -246, 224, 30, bco, None, 0, 14)                                                 # barra de pelo
    caixa(ctx, -11, -400, 22, 170, bco, None, 0, 8)                                                   # fio branco da frente
    caixa(ctx, -124, -292, 248, 26, pre, "#00E5FF", 2, 6); caixa(ctx, -20, -296, 40, 34, "#E8C24A", "#FFF0A0", 2.5, 4)    # cinto e fivela
    # cabeca
    elip(ctx, 0, -455, 64, 70, "#C9A7A0", "#E8D0D8", 3)
    pass       # bochechas
    poly(ctx, [(-66, -440), (-70, -400), (-44, -350), (0, -332), (44, -350), (70, -400), (66, -440), (36, -420), (0, -412), (-36, -420)], bco, "#FFFFFF", 2.5)   # barba
    elip(ctx, 0, -432, 36, 14, bco, "#FFFFFF", 2)                                                     # bigode
    ctx.move_to(-14, -396); ctx.line_to(14, -396); ctx.set_source_rgb(*hexc("#4A1020")); ctx.set_line_width(5); ctx.stroke()       # sorriso fixo
    elip(ctx, 0, -450, 13, 11, "#B98A8A", "#D8B0B0", 2)                                              # nariz
    for sx in (-1, 1):                                                                                # oculos redondos refletindo o pisca-pisca
        elip(ctx, sx * 29, -473, 23, 23, "#05050F", None, a=0.9)
        ctx.save(); ctx.arc(sx * 29, -473, 23, 0, math.tau); ctx.clip(); ctx.set_source_rgba(*luz, 0.22 + 0.15 * math.sin(t * 7)); ctx.rectangle(sx * 29 - 23, -496, 46, 24); ctx.fill(); ctx.restore()
        ctx.arc(sx * 29, -473, 23, 0, math.tau); ctx.set_source_rgb(*hexc("#6A6F7A")); ctx.set_line_width(4); ctx.stroke()
        elip(ctx, sx * 29, -471, 5, 5, "#000000")
        poly(ctx, [(sx * 6, -494), (sx * 52, -498), (sx * 50, -486), (sx * 6, -486)], bco, None, 0)  # sobrancelha branca
    ctx.move_to(-6, -473); ctx.line_to(6, -473); ctx.set_source_rgb(*hexc("#E8C24A")); ctx.set_line_width(4); ctx.stroke()
    # gorro
    ctx.move_to(-74, -512); ctx.curve_to(-60, -560, -10, -590, 46, -566); ctx.curve_to(70, -556, 80, -530, 74, -512); ctx.close_path()
    ctx.set_source_rgb(*hexc(ver)); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("#FF7A8C"), 0.95); ctx.set_line_width(3); ctx.stroke()
    caixa(ctx, -80, -532, 160, 30, bco, "#FFFFFF", 2, 14)
    elip(ctx, 56, -571, 17, 16, bco, "#FFFFFF", 2)
    return {"corpo": (-140, -587, 140, 0)}


def gorro(ctx, st, t, pal, seed):
    """Gorro vermelho caido no tapete (almofada pequena, ~0,34 m)."""
    elip(ctx, 0, -14, 56, 22, "#C4162A", "#FF7A8C", 3)
    ctx.move_to(-46, -20); ctx.curve_to(-30, -52, 20, -56, 54, -22); ctx.close_path(); ctx.set_source_rgb(*hexc("#B3121F")); ctx.fill_preserve(); ctx.set_source_rgba(*hexc("#FF7A8C"), 0.9); ctx.set_line_width(3); ctx.stroke()
    caixa(ctx, -62, -26, 124, 24, "#F4EFE6", "#FFFFFF", 2, 11)
    elip(ctx, 64, -12, 15, 14, "#F4EFE6", "#FFFFFF", 2)
    return {"corpo": (-66, -56, 80, 0)}


def pegadas(ctx, st, t, pal, seed):
    """Marca de dois pes no tapete (pelo amassado onde o Papai Noel estava)."""
    for sx in (-1, 1):
        ctx.save(); ctx.translate(sx * 40, -10); ctx.scale(1, 0.34)
        ctx.new_path(); ctx.arc(0, 0, 52, 0, math.tau); ctx.restore()
        ctx.set_source_rgba(0.05, 0.0, 0.1, 0.55); ctx.fill_preserve(); ctx.set_source_rgba(*MAGENTA, 0.6); ctx.set_line_width(3); ctx.stroke()
    return {"corpo": (-100, -30, 100, 6)}


def bota(ctx, st, t, pal, seed):
    """So a bota preta (com um palmo de calca vermelha) entrando no ultimo fio de luz; sem corpo, sem toque."""
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); luz_radial(ctx, -20, -70, 190, (1.0, 0.45, 0.8), 0.35); ctx.restore()
    poly(ctx, [(-32, -112), (32, -112), (30, -64), (36, -16), (60, -8), (60, 0), (-32, 0)], "#0B0A10", "#FF8ADF", 3)
    poly(ctx, [(-32, -112), (32, -112), (34, -150), (-34, -150)], "#C4162A", "#FF7A8C", 2.5)
    caixa(ctx, -40, -124, 80, 20, "#F4EFE6", None, 0, 8)
    fio(ctx, [(-28, -100), (-26, -30)], CIANO, 3, 0.9)
    return {"corpo": (-40, -150, 64, 0)}


def caminha(ctx, st, t, pal, seed):
    """Caminha do gato (0,5 m de largura): almofada fofa dentro de um aro."""
    elip(ctx, 0, -14, 88, 24, "#4A1442", "#FF2BD6", 3)
    elip(ctx, 0, -20, 66, 16, "#7A2BFF", None, a=0.9)
    ctx.arc(-70, -22, 20, 0, math.tau); ctx.set_source_rgba(*hexc("#4A1442"), 1); ctx.fill_preserve(); ctx.set_source_rgba(*MAGENTA, 0.9); ctx.set_line_width(3); ctx.stroke()
    return {"corpo": (-92, -40, 92, 0)}


def potes(ctx, st, t, pal, seed):
    """Dois potes (racao e agua), ~12 cm cada."""
    for x, cor, enc in ((-26, "#E8C24A", True), (28, "#00E5FF", False)):
        poly(ctx, [(x - 22, -20), (x + 22, -20), (x + 16, 0), (x - 16, 0)], "#2B1448", "#FF2BD6", 2.5)
        elip(ctx, x, -20, 22, 6, cor if enc else "#0A4A66", "#FFFFFF" if enc else "#BFF4FF", 1.5)
        if enc:
            for dx in (-10, 0, 9):
                elip(ctx, x + dx, -24, 5, 4, "#B8741A", None)
    return {"corpo": (-52, -30, 54, 0)}


def abajur(ctx, st, t, pal, seed):
    """Abajur de chao (1,5 m = 489 px): haste, base redonda e cupula; aceso = luz quente firme."""
    on = float(st.get("acesa", 1.0))
    elip(ctx, 0, -6, 52, 12, "#2B1448", "#00E5FF", 3)
    caixa(ctx, -4, -430, 8, 424, "#C9B26B", "#FFE08A", 1.5, 3)
    if on > 0.05:
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); luz_radial(ctx, 0, -440, 220, (1.0, 0.75, 0.4), 0.55 * on); ctx.restore()
    poly(ctx, [(-58, -420), (58, -420), (82, -489), (-82, -489)], "#FFC76B" if on > 0.5 else "#6B4A2A", "#FFE9B0", 3)
    return {"corpo": (-82, -489, 82, 0)}


def zap(ctx, st, t, pal, seed):
    """Cartao de conversa (a tela do celular em destaque, 'flutua' declarado no cenas.json). st: msg, resp, p (0-1 entrada), dig (0/1 'digitando...')."""
    w, h = 520, 330
    p = _suave(float(st.get("p", 1.0)))
    ctx.save(); ctx.translate(0, (1 - p) * 20)
    caixa(ctx, -w / 2, -h, w, h, "#0B0620", "#00E5FF", 5, 30)
    caixa(ctx, -w / 2, -h, w, 54, "#1E0F4A", None, 0, 28); elip(ctx, -w / 2 + 40, -h + 27, 15, 15, "#7A2BFF", "#FF2BD6", 2)
    ctx.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(24); ctx.set_source_rgb(*hexc("#BFF4FF")); ctx.move_to(-w / 2 + 68, -h + 35); ctx.show_text("Vizinha")

    def balao(txt, y, dono, a=1.0):
        ctx.set_font_size(27)
        linhas, cur = [], ""
        for pal_ in txt.split():
            if ctx.text_extents(cur + " " + pal_)[2] > w - 150 and cur:
                linhas.append(cur); cur = pal_
            else:
                cur = (cur + " " + pal_).strip()
        linhas.append(cur)
        bw = max(ctx.text_extents(l)[2] for l in linhas) + 40; bh = len(linhas) * 36 + 24
        x0 = (w / 2 - 22 - bw) if dono == "eu" else (-w / 2 + 22)
        caixa(ctx, x0, y, bw, bh, "#FF2BD6" if dono == "eu" else "#1E3A66", "#FFFFFF", 2, 20, a)
        ctx.set_source_rgba(1, 1, 1, a)
        for i, l in enumerate(linhas):
            ctx.move_to(x0 + 20, y + 40 + i * 36); ctx.show_text(l)
        return bh
    y = -h + 76
    if st.get("msg"):
        y += balao(str(st["msg"]), y, "eu", p) + 14
    if st.get("dig"):
        caixa(ctx, -w / 2 + 22, y, 110, 52, "#1E3A66", "#FFFFFF", 2, 22)
        for i in range(3):
            elip(ctx, -w / 2 + 50 + i * 28, y + 28 - 7 * max(0.0, math.sin(t * 8 - i * 0.9)), 7, 7, "#FFFFFF")
    if st.get("resp"):
        balao(str(st["resp"]), y, "ela")
    ctx.restore()
    return {"corpo": (-w / 2, -h, w / 2, 0)}


OBJETOS = {"nl_arvore": arvore, "nl_sofa": sofa, "nl_rack": rack, "nl_relogio": relogio, "nl_noel": noel, "nl_gorro": gorro, "nl_pegadas": pegadas, "nl_bota": bota,
           "nl_caminha": caminha, "nl_potes": potes, "nl_abajur": abajur, "nl_zap": zap}
BASE_SOMBRA = {"nl_arvore": (0, 150), "nl_sofa": (0, 270), "nl_rack": (0, 190), "nl_noel": (0, 130), "nl_gorro": (0, 62), "nl_bota": (0, 56), "nl_caminha": (0, 96), "nl_pegadas": (0, 10),
               "nl_potes": (0, 60), "nl_abajur": (0, 70)}
