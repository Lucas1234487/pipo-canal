"""Lugar `trigo` e objetos de MASSINHA para o H de 09/12 (a Grande Guerra dos Emus, 1932): trigal ralo de massinha amarela sobre terra vermelha, cerca de arame com mouroes,
ceu azul de feltro. Registrado em massinha.py (MS.fundo / MS.pos_camada / OBJETOS / BASE_SOMBRA), no mesmo molde do papel_polo.py.
Escolha do lugar: cena["lugar"] = "trigo: <variante> ..." (1a palavra depois dos ":"): dia | dourado | tarde | sol | estrada | acampa | varanda | acude | barraca.
Objetos: origem no CENTRO da base (BASE_SOMBRA y=0) salvo os `parede=True` (centro). Alturas nativas (px de mundo, escala 1,0) na docstring. Sem texto desenhado nos objetos.
Nada de ave ferida: tiros = nuvens de massinha."""
import math, random
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, escurece, clareia

VARS = ("dia", "dourado", "tarde", "sol", "estrada", "acampa", "varanda", "acude", "barraca")


def _MS():
    from estilos import massinha as MS
    return MS


def tipo(lugar):
    cab = (lugar or "").lower().split(":")[0].strip()
    return "trigo" if cab == "trigo" else None


def variante(cena):
    lg = ((cena or {}).get("lugar") or "").lower()
    if ":" not in lg:
        return "dia"
    pal = lg.split(":", 1)[1].strip().replace("-", " ").split()
    v = pal[0].strip(".,;()") if pal else "dia"
    return v if v in VARS else "dia"


def rr(x0, y0, x1, y1, r=18):
    """Retangulo de cantos arredondados em pontos (para massa)."""
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    return [(x0 + r, y0), (x1 - r, y0), (x1, y0 + r), (x1, y1 - r), (x1 - r, y1), (x0 + r, y1), (x0, y1 - r), (x0, y0 + r)]


# ceu topo, ceu horizonte, morro, trigo, terra 1, terra 2
PAL = {
    "dia":      ("#6EB8E6", "#BFE3F2", "#C9A15A", "#E3C45A", "#B5502D", "#9C4326"),
    "dourado":  ("#8CC8EA", "#F3E6B4", "#D3A850", "#F0C93E", "#B8552E", "#A04727"),
    "tarde":    ("#F08A3E", "#F9C77A", "#B8803E", "#D9A840", "#A84A2A", "#8C3C22"),
    "sol":      ("#E8603A", "#F8B05A", "#9A5A36", "#C98F3A", "#9A4226", "#7D331E"),
    "estrada":  ("#6EB8E6", "#BFE3F2", "#C9A15A", "#DDBE58", "#C0623A", "#A94D2C"),
    "acampa":   ("#F08A3E", "#F9C77A", "#B8803E", "#D9A840", "#A84A2A", "#8C3C22"),
    "varanda":  ("#7DC0E6", "#CDE8F3", "#C9A15A", "#CFB04E", "#9A5F3A", "#7F4B2C"),
    "acude":    ("#6EB8E6", "#BFE3F2", "#C9A15A", "#DDBE58", "#B5502D", "#9C4326"),
    "barraca":  ("#2A2236", "#3A2F46", "#3A3040", "#3A3040", "#4A3A2E", "#3A2E24"),
}


def _q(t):
    return int(math.floor(t * 12))


def _espiga(ctx, x, y, h, cor, q, seed, inc=0.0):
    """Haste de trigo de massinha: haste fina + espiga com graos."""
    r = random.Random(seed * 131 + q * 17)
    jx = r.uniform(-1.4, 1.4)
    tx, ty = x + inc * h + jx, y - h
    ctx.move_to(x, y); ctx.curve_to(x, y - h * 0.5, tx - inc * h * 0.3, ty + h * 0.3, tx, ty)
    ctx.set_source_rgba(*escurece(cor, 0.25), 0.95); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    for k in range(4):
        gy = ty - 6 - k * 13
        for sx in (-1, 1):
            ctx.save(); ctx.translate(tx + sx * 6, gy); ctx.rotate(sx * 0.5); ctx.scale(1, 1.9)
            ctx.arc(0, 0, 6, 0, math.tau); ctx.set_source_rgb(*cor); ctx.fill_preserve()
            ctx.set_source_rgba(*escurece(cor, 0.4), 0.9); ctx.set_line_width(2); ctx.stroke(); ctx.restore()


def _campo_trigo(ctx, t, y0, y1, cor, seed, n, h0, h1, q, ralo=1.0):
    r = random.Random(seed)
    for i in range(n):
        x = r.uniform(-MARG, W + MARG); y = r.uniform(y0, y1)
        k = (y - y0) / max(1.0, (y1 - y0))
        _espiga(ctx, x, y, h0 + (h1 - h0) * k, cor, q, seed + i, inc=0.05 * math.sin(t * 1.3 + i))


def _cerca(ctx, y, q, esc=1.0):
    """Cerca de arame: mouroes de madeira + 3 fios."""
    MS = _MS()
    for fio in (-64, -42, -20):
        ctx.move_to(-MARG, y + fio * esc); ctx.curve_to(W * 0.3, y + fio * esc + 4, W * 0.7, y + fio * esc - 4, W + MARG, y + fio * esc)
        ctx.set_source_rgba(0.18, 0.14, 0.12, 0.85); ctx.set_line_width(3); ctx.stroke()
    for i in range(8):
        x = -120 + i * 190
        MS.massa(ctx, rr(x - 10, y - 86 * esc, x + 10, y + 6, 6), "#8B5E3C", 300 + i, q, amp=1.0, off=(4, 5), dedos=0, brilho=False)


def _morros(ctx, cor, q, topo):
    MS = _MS()
    MS.massa(ctx, [(-MARG, CHAO_Y + 40), (-MARG, topo + 60), (200, topo - 10), (520, topo + 40), (820, topo - 30), (W + MARG, topo + 30), (W + MARG, CHAO_Y + 40)],
             cor, 41, q, amp=3, off=(0, -8), dedos=4, brilho=False)


def fundo(ctx, t, cena):
    MS = _MS()
    v = variante(cena); q = _q(t); p = PAL[v]
    if v == "barraca":
        return _fundo_barraca(ctx, t, q)
    MS.feltro(ctx, p[0], p[1], -MARG, CHAO_Y)
    # sol / nuvens
    if v in ("tarde", "acampa", "sol"):
        sy = CHAO_Y - 90 if v == "sol" else 330
        MS.massa(ctx, MS._blob(780, sy, 130 if v == "sol" else 100, 130 if v == "sol" else 100, seed=2), "#FFD76A", 2, q, dedos=4)
    else:
        for i in range(8):
            a = i * math.tau / 8 + 0.2
            MS.massa(ctx, MS._capsula(840 + math.cos(a) * 120, 260 + math.sin(a) * 120, 840 + math.cos(a) * 180, 260 + math.sin(a) * 180, 28), "#F2B134", 60 + i, q, amp=1.5, off=(5, 7), dedos=0, brilho=False)
        MS.massa(ctx, MS._blob(840, 260, 100, 100, seed=2), "#F7C948", 2, q, dedos=4)
        for i, (x, y, s) in enumerate(((200, 330, 1.0), (600, 480, 0.7))):
            x = (x + 24 * math.floor(t * 2) / 2) % (W + 400) - 200
            for dx, dy, rx, ry in ((-70, 14, 70, 48), (0, -16, 80, 62), (74, 16, 66, 46)):
                MS.massa(ctx, MS._blob(x + dx * s, y + dy * s, rx * s, ry * s, seed=10 + i), "#F4F0E6", 11 + i, q, amp=1.6, off=(6, 9), dedos=2)
    if v == "varanda":
        return _fundo_varanda(ctx, t, q, p)
    _morros(ctx, p[2], q, CHAO_Y - 170)
    # faixa de trigo ralo (amarelo) sobre terra
    MS.feltro(ctx, p[3], escurece(hexc(p[3]), 0.12) and p[3], CHAO_Y - 60, CHAO_Y + 150, 1.9)
    _campo_trigo(ctx, t, CHAO_Y - 50, CHAO_Y + 140, hexc(p[3]), 5, 46, 34, 64, q)
    _cerca(ctx, CHAO_Y + 4, q)
    # terra vermelha (chao)
    MS.feltro(ctx, p[4], p[5], CHAO_Y + 150, H + MARG, 2.0)
    ctx.rectangle(-MARG, CHAO_Y + 150, W + 2 * MARG, 5); ctx.set_source_rgba(0.1, 0.04, 0.02, 0.3); ctx.fill()
    if v in ("estrada", "acampa"):    # estrada: faixa clara em perspectiva
        MS.massa(ctx, [(-MARG, CHAO_Y + 330), (W * 0.35, CHAO_Y + 170), (W * 0.65, CHAO_Y + 170), (W + MARG, CHAO_Y + 330), (W + MARG, H + MARG), (-MARG, H + MARG)],
                 "#D58A5A" if v == "estrada" else "#C47A4E", 52, q, amp=2.2, off=(0, -6), dedos=5, brilho=False)
        for i in range(5):
            MS.massa(ctx, MS._blob(120 + i * 230, CHAO_Y + 520 + (i % 2) * 120, 26, 12, 8, seed=60 + i), "#B5683F", 70 + i, q, amp=1, off=(2, 3), dedos=0, brilho=False)
    if v == "acude":
        MS.massa(ctx, MS._blob(560, CHAO_Y + 300, 330, 80, 18, 0.05, seed=9), "#4A9BD9", 9, q, amp=2, off=(0, -5), dedos=3, brilho=False)
        MS.massa(ctx, MS._blob(520, CHAO_Y + 290, 140, 22, 12, 0.05, seed=10), "#8CCBF0", 10, q, amp=1.4, off=(0, 0), dedos=0, brilho=False)
    # tufos ralos de trigo no chao da frente (atras da Pipo)
    _campo_trigo(ctx, t, CHAO_Y + 220, CHAO_Y + 700, hexc(p[3]), 8, 9, 48, 90, q)


def _fundo_varanda(ctx, t, q, p):
    MS = _MS()
    MS.feltro(ctx, p[3], p[3], CHAO_Y - 60, CHAO_Y + 150, 1.9)
    _campo_trigo(ctx, t, CHAO_Y - 50, CHAO_Y + 140, hexc(p[3]), 5, 40, 34, 60, q)
    # parede de tabuas da casa (com janela aberta para o trigal a direita)
    top = 380
    MS.feltro(ctx, "#B98A5A", "#A57647", top, CHAO_Y + 150, 1.9)
    for i in range(10):
        y = top + i * 96
        ctx.rectangle(-MARG, y, W + 2 * MARG, 4); ctx.set_source_rgba(0.2, 0.1, 0.05, 0.35); ctx.fill()
    jx0, jx1, jy0, jy1 = 700, 1010, 560, 960
    ctx.rectangle(jx0, jy0, jx1 - jx0, jy1 - jy0); ctx.set_source_rgb(*hexc(p[1])); ctx.fill()
    _campo_trigo(ctx, t, jy1 - 120, jy1 - 10, hexc(p[3]), 21, 7, 24, 44, q)
    ctx.rectangle(jx0, jy0, jx1 - jx0, jy1 - jy0); ctx.set_source_rgba(0.9, 0.85, 0.7, 1); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to((jx0 + jx1) / 2, jy0); ctx.line_to((jx0 + jx1) / 2, jy1); ctx.set_line_width(10); ctx.stroke()
    # piso de tabuas de madeira
    MS.feltro(ctx, p[4], p[5], CHAO_Y + 150, H + MARG, 2.0)
    for i in range(8):
        y = CHAO_Y + 150 + i * 110
        ctx.rectangle(-MARG, y, W + 2 * MARG, 4); ctx.set_source_rgba(0.1, 0.05, 0.02, 0.4); ctx.fill()
    ctx.rectangle(-MARG, CHAO_Y + 146, W + 2 * MARG, 10); ctx.set_source_rgba(0.35, 0.2, 0.1, 1); ctx.fill()


def _fundo_barraca(ctx, t, q):
    MS = _MS()
    MS.feltro(ctx, "#8A7A52", "#A08B5B", -MARG, CHAO_Y + 150, 1.8)
    # lona: mastro central + abas em perspectiva
    ctx.move_to(W / 2, -MARG); ctx.line_to(-MARG, CHAO_Y - 300); ctx.line_to(-MARG, -MARG); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.18, 0.35); ctx.fill()
    ctx.move_to(W / 2, -MARG); ctx.line_to(W + MARG, CHAO_Y - 300); ctx.line_to(W + MARG, -MARG); ctx.close_path(); ctx.set_source_rgba(0.35, 0.3, 0.18, 0.35); ctx.fill()
    for i in range(7):
        ctx.move_to(W / 2, -MARG); ctx.line_to(-MARG + i * 220, CHAO_Y + 150); ctx.set_source_rgba(0.2, 0.15, 0.08, 0.25); ctx.set_line_width(3); ctx.stroke()
    MS.feltro(ctx, "#6B5238", "#573F2A", CHAO_Y + 150, H + MARG, 2.0)
    # brilho quente do lampiao (a luz escurece as bordas)
    g = cairo.RadialGradient(W * 0.62, CHAO_Y - 80, 40, W * 0.62, CHAO_Y - 80, 900)
    g.add_color_stop_rgba(0, 1, 0.82, 0.4, 0.55); g.add_color_stop_rgba(0.5, 1, 0.6, 0.2, 0.12); g.add_color_stop_rgba(1, 0.05, 0.03, 0.1, 0.55)
    ctx.set_source(g); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.fill()


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.22, (0.05, 0.03, 0.02))


FUNDOS = {"trigo": (fundo, pos_camada)}


# ============================================================================ objetos (massinha)
def _m(ctx, pts, cor, seed, t, **kw):
    kw.setdefault("amp", 1.4); kw.setdefault("off", (6, 8)); kw.setdefault("dedos", 1); kw.setdefault("brilho", False)
    return _MS().massa(ctx, pts, cor, seed, _q(t), **kw)


def _roda(ctx, x, y, r, t, seed, gira=0.0):
    _m(ctx, _MS()._blob(x, y, r, r, 16, 0.03, seed=seed), "#2E2A2A", seed, t, off=(4, 5), dedos=0)
    _m(ctx, _MS()._blob(x, y, r * 0.5, r * 0.5, 12, 0.02, seed=seed + 1), "#9AA0A6", seed + 1, t, off=(0, 0), dedos=0)
    for k in range(4):
        a = gira + k * math.pi / 2
        ctx.move_to(x, y); ctx.line_to(x + math.cos(a) * r * 0.45, y + math.sin(a) * r * 0.45); ctx.set_source_rgba(0.2, 0.2, 0.2, 0.9); ctx.set_line_width(4); ctx.stroke()


def caminhao(ctx, st, t, pal, seed):
    """Caminhao do exercito 1932 de lado, capo para a ESQUERDA, cabine, cacamba com lona. Origem: base (chao entre as rodas). Altura nativa ~300, largura ~620.
    `arma` 0/1 (metralhadora na cacamba), `parafuso` 0/1 (brilho de chave), `emu_topo`: nao usado (o emu e um elemento)."""
    saco = 3 * math.sin(t * 22) if st.get("sacode") else 0
    ctx.save(); ctx.translate(0, saco)
    _m(ctx, rr(-300, -130, -120, -60, 20), "#8F7C4C", seed + 1, t)                                # capo (comprido)
    _m(ctx, rr(-310, -160, -150, -120, 14), "#A08B5B", seed + 2, t, off=(3, 4))                     # tampa do capo (topo plano para o emu)
    _m(ctx, rr(-340, -120, -300, -70, 12), "#6E6040", seed + 3, t, off=(2, 3), dedos=0)             # grade do radiador
    _m(ctx, rr(-130, -240, -10, -60, 18), "#A08B5B", seed + 4, t)                                     # cabine
    _m(ctx, rr(-110, -222, -36, -150, 12), "#BFE3F2", seed + 5, t, off=(0, 0), dedos=0)             # vidro
    _m(ctx, rr(-6, -140, 290, -64, 12), "#8F7C4C", seed + 6, t)                                      # cacamba
    for xx in (60, 140, 220):
        ctx.move_to(xx, -138); ctx.line_to(xx, -68); ctx.set_source_rgba(0.2, 0.15, 0.08, 0.35); ctx.set_line_width(3); ctx.stroke()
    g = (t * 3) % math.tau if st.get("sacode") else 0.0
    for x in (-230, 190):
        _roda(ctx, x, -34, 48, t, seed + (10 if x < 0 else 20), gira=g)
    if st.get("arma"):
        _m(ctx, rr(100, -176, 150, -136, 8), "#4A4A4A", seed + 30, t, off=(3, 4), dedos=0)
        _m(ctx, rr(144, -190, 230, -170, 6), "#3A3A3A", seed + 31, t, off=(2, 3), dedos=0)
        if st.get("parafuso", 0) > 0.5:
            _m(ctx, MS_blob(100, -176, 18), "#E9E9E9", seed + 32, t, off=(0, 0), dedos=0)
    ctx.restore()
    return {"corpo": (-340, -240, 292, 14)}


def MS_blob(x, y, r):
    return _MS()._blob(x, y, r, r, 10, 0.05, seed=3)


def metralhadora(ctx, st, t, pal, seed):
    """Metralhadora de tripe de massinha: cano para o CEU (angulo 0) ou inclinado. `trava` 0 a 1: nuvem de massinha + mola saltando. Origem: base. Altura nativa ~210, largura ~150."""
    for sx in (-1, 0, 1):
        _m(ctx, _MS()._capsula(0, -78, sx * 56, -4, 12), "#4A4A4A", seed + sx, t, off=(3, 4), dedos=0)
    _m(ctx, rr(-26, -118, 26, -74, 10), "#5A5A5A", seed + 5, t, off=(4, 5), dedos=0)
    ctx.save(); ctx.translate(0, -100); ctx.rotate(st.get("angulo", -0.35))
    _m(ctx, rr(-6, -118, 8, 4, 4), "#3A3A3A", seed + 6, t, off=(2, 3), dedos=0)
    ctx.restore()
    n = float(st.get("trava", 0.0))
    if n > 0.02:
        r = 22 + 30 * n
        _m(ctx, _MS()._blob(10, -170 - 36 * n, r, r * 0.8, 14, 0.12, seed=4), "#F4F0E6", seed + 8, t, off=(5, 6), dedos=2)
        _m(ctx, _MS()._blob(-30, -150 - 20 * n, r * 0.6, r * 0.5, 12, 0.12, seed=5), "#D9D5CB", seed + 9, t, off=(3, 4), dedos=0)
        ctx.move_to(40, -108)                                                                  # mola saltando
        for k in range(5):
            ctx.line_to(40 + (-1) ** k * 12, -108 - 8 * (k + 1) * n)
        ctx.set_source_rgba(0.75, 0.75, 0.8, 1); ctx.set_line_width(4); ctx.stroke()
    return {"corpo": (-70, -200, 70, 6)}


def caixote(ctx, st, t, pal, seed):
    """Caixote de madeira. Origem: base. Altura nativa ~120, largura ~150."""
    _m(ctx, rr(-72, -118, 72, 0, 8), "#A87A4A", seed, t)
    for yy in (-80, -40):
        ctx.move_to(-72, yy); ctx.line_to(72, yy); ctx.set_source_rgba(0.25, 0.14, 0.06, 0.5); ctx.set_line_width(3); ctx.stroke()
    return {"corpo": (-74, -120, 74, 0)}


def pote_moedas(ctx, st, t, pal, seed):
    """Pote de vidro quase vazio com duas moedas. Origem: base. Altura nativa ~100, largura ~70."""
    _m(ctx, rr(-32, -96, 32, 0, 14), "#CDEBF0", seed, t, off=(4, 5), alpha=0.28)
    _m(ctx, rr(-26, -108, 26, -92, 6), "#9AA0A6", seed + 1, t, off=(2, 3), dedos=0)
    for i, (x, y) in enumerate(((-8, -8), (10, -12))):
        _m(ctx, _MS()._blob(x, y, 11, 6, 10, 0.03, seed=i), "#F7C948", seed + 2 + i, t, off=(1, 2), dedos=0)
    return {"corpo": (-34, -110, 34, 0)}


def medalha(ctx, st, t, pal, seed):
    """Medalha da 1a Guerra pendurada num prego (parede=True, centro). `balanca` automatico. Altura nativa ~90."""
    ctx.save(); ctx.translate(0, -36); ctx.rotate(0.06 * math.sin(t * 1.6)); ctx.translate(0, 36)
    ctx.move_to(0, -44); ctx.line_to(-14, -4); ctx.line_to(14, -4); ctx.close_path(); ctx.set_source_rgb(*hexc("#B8312E")); ctx.fill()
    _m(ctx, _MS()._blob(0, 22, 22, 22, 14, 0.03, seed=2), "#E8B93A", seed, t, off=(3, 4), dedos=0, brilho=True)
    ctx.restore()
    _m(ctx, _MS()._blob(0, -46, 6, 6, 8, 0.03, seed=3), "#5A5A5A", seed + 1, t, off=(1, 2), dedos=0)
    return {"corpo": (-26, -50, 26, 46)}


def caixas_municao(ctx, st, t, pal, seed):
    """Duas caixas de municao de lona verde-oliva (`vazias` 1 = abertas e vazias). Origem: base. Altura nativa ~110, largura ~230."""
    for i, (x, w, h) in enumerate(((-52, 96, 72), (58, 90, 100) if st.get("empilha") else (58, 90, 72))):
        _m(ctx, rr(x - w / 2, -h, x + w / 2, 0, 8), "#6F7A4A", seed + i, t)
        ctx.move_to(x - w / 2, -h * 0.55); ctx.line_to(x + w / 2, -h * 0.55); ctx.set_source_rgba(0.15, 0.2, 0.08, 0.5); ctx.set_line_width(3); ctx.stroke()
        _m(ctx, rr(x - 10, -h - 8, x + 10, -h + 6, 3), "#C8B060", seed + 5 + i, t, off=(0, 0), dedos=0)
    return {"corpo": (-102, -112, 104, 0)}


def feno(ctx, st, t, pal, seed):
    """Fardo de feno retangular amarrado. Origem: base. Altura nativa ~150, largura ~260."""
    _m(ctx, rr(-130, -150, 130, 0, 22), "#D9B64E", seed, t, dedos=4)
    for x in (-70, 70):
        ctx.move_to(x, -150); ctx.line_to(x, 0); ctx.set_source_rgba(0.3, 0.2, 0.08, 0.7); ctx.set_line_width(4); ctx.stroke()
    r = random.Random(seed)
    for i in range(14):
        x = r.uniform(-120, 120); y = r.uniform(-140, -10)
        ctx.move_to(x, y); ctx.line_to(x + r.uniform(-16, 16), y + r.uniform(-6, 6)); ctx.set_source_rgba(0.55, 0.4, 0.1, 0.6); ctx.set_line_width(3); ctx.stroke()
    return {"corpo": (-132, -152, 132, 0)}


def chave_inglesa(ctx, st, t, pal, seed):
    """Chave inglesa grande de massinha no chao. Origem: base. Altura nativa ~60, largura ~190."""
    _m(ctx, _MS()._capsula(-70, -22, 40, -22, 22), "#9AA0A6", seed, t, off=(4, 5), dedos=0)
    _m(ctx, rr(30, -54, 96, -4, 10), "#9AA0A6", seed + 1, t, off=(3, 4), dedos=0)
    ctx.rectangle(60, -40, 30, 22); ctx.set_source_rgba(0.1, 0.1, 0.1, 0.6); ctx.fill()
    return {"corpo": (-80, -56, 98, 0)}


def barraca(ctx, st, t, pal, seed):
    """Barraca de lona caqui (triangulo). `cai` 0 a 1: lona desmontando (um lado desaba). Origem: base. Altura nativa ~300, largura ~420."""
    n = float(st.get("cai", 0.0))
    ctx.save()
    topo = -300 + 170 * n
    _m(ctx, [(-190, 0), (-12 + 60 * n, topo), (12 + 60 * n, topo), (190, 0)], "#BDA56A", seed, t, off=(8, 8), dedos=3, amp=1.8)
    _m(ctx, [(10 + 60 * n, topo), (190, 0), (60, 0)], "#A58F58", seed + 1, t, off=(0, 0), dedos=0, alpha=0)
    _m(ctx, [(-34, 0), (-8 + 40 * n, -150 + 100 * n), (14 + 40 * n, -150 + 100 * n), (40, 0)], "#3A2F3F", seed + 2, t, off=(0, 0), dedos=0, alpha=0)
    ctx.restore()
    return {"corpo": (-200, -310, 200, 0)}


def calendario(ctx, st, t, pal, seed):
    """Calendario de folhas num poste (parede=True, centro). `folha` 0 a 1 (uma folha virando). Altura nativa ~200."""
    _m(ctx, rr(-4, -10, 4, 150, 2), "#8B5E3C", seed, t, off=(3, 4), dedos=0)
    _m(ctx, rr(-52, -100, 52, 20, 8), "#F4F0E6", seed + 1, t)
    _m(ctx, rr(-52, -100, 52, -66, 8), "#E4572E", seed + 2, t, off=(0, 0), dedos=0)
    f = float(st.get("folha", 0.0))
    for i in range(6):
        x = -34 + (i % 3) * 34; y = -46 + (i // 3) * 30
        ctx.move_to(x - 8, y); ctx.line_to(x + 8, y); ctx.set_source_rgba(0.25, 0.1, 0.1, 0.7); ctx.set_line_width(4); ctx.stroke()
    ctx.save(); ctx.translate(52, -100); ctx.rotate(0.9 * f); ctx.translate(-52, 100)
    if f > 0.02:
        _m(ctx, rr(-30, -100, 52, 10, 6), "#FFFFFF", seed + 3, t, off=(2, 3), dedos=0)
    ctx.restore()
    return {"corpo": (-54, -102, 54, 150)}


def mesa(ctx, st, t, pal, seed):
    """Mesa de campanha de madeira. Origem: base. Altura nativa ~250 (tampo em y -250), largura ~420."""
    _m(ctx, rr(-210, -256, 210, -226, 8), "#A87A4A", seed, t)
    for x in (-180, 180):
        _m(ctx, rr(x - 14, -226, x + 14, 0, 6), "#8B5E3C", seed + 1 + (x > 0), t, off=(4, 5), dedos=0)
    return {"corpo": (-212, -258, 212, 0)}


def prancheta(ctx, st, t, pal, seed):
    """Prancheta com risquinhos de contagem (sem desenho de ave). `marcas` 0..1. Origem: base (deitada na mesa). Altura nativa ~70, largura ~170."""
    _m(ctx, rr(-80, -70, 80, 0, 8), "#C9A06A", seed, t)
    _m(ctx, rr(-66, -62, 66, -8, 4), "#F4F0E6", seed + 1, t, off=(0, 0), dedos=0)
    n = int(24 * float(st.get("marcas", 1.0)))
    for i in range(n):
        x = -52 + (i % 12) * 9; y = -52 + (i // 12) * 22
        ctx.move_to(x, y); ctx.line_to(x, y + 16); ctx.set_source_rgba(0.1, 0.1, 0.15, 0.9); ctx.set_line_width(3); ctx.stroke()
    return {"corpo": (-82, -72, 82, 0)}


def lampiao(ctx, st, t, pal, seed):
    """Lampiao aceso (halo quente tremulo). Origem: base. Altura nativa ~120, largura ~70."""
    f = 0.85 + 0.15 * math.sin(t * 13)
    g = cairo.RadialGradient(0, -70, 6, 0, -70, 150 * f)
    g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.7); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    ctx.set_source(g); ctx.arc(0, -70, 150 * f, 0, math.tau); ctx.fill()
    _m(ctx, rr(-26, -22, 26, 0, 6), "#5A5A5A", seed, t, off=(3, 4), dedos=0)
    _m(ctx, rr(-22, -90, 22, -22, 14), "#FFE9A8", seed + 1, t, off=(0, 0), dedos=0, alpha=0)
    _m(ctx, rr(-24, -118, 24, -92, 8), "#5A5A5A", seed + 2, t, off=(2, 3), dedos=0)
    return {"corpo": (-30, -120, 30, 0)}


def mourao(ctx, st, t, pal, seed):
    """Mourao de cerca (poste de madeira com fio). Origem: base. Altura nativa ~220, largura ~40."""
    _m(ctx, rr(-18, -220, 18, 0, 8), "#8B5E3C", seed, t, off=(5, 6), dedos=2)
    for yy in (-190, -150, -110):
        ctx.move_to(-60, yy + 4); ctx.line_to(-18, yy); ctx.move_to(18, yy); ctx.line_to(60, yy + 4)
        ctx.set_source_rgba(0.18, 0.14, 0.12, 0.85); ctx.set_line_width(3); ctx.stroke()
    return {"corpo": (-20, -222, 20, 0)}


def balao_tanque(ctx, st, t, pal, seed):
    """Balao de pensamento com um TANQUE de massinha dentro (parede=True, centro). `u` 0 a 1 (cresce). Altura nativa ~260."""
    u = float(st.get("u", 1.0)); ctx.save(); ctx.scale(max(0.05, u), max(0.05, u))
    _m(ctx, _MS()._blob(0, -40, 130, 90, 18, 0.05, seed=2), "#FFFFFF", seed, t, off=(6, 8), dedos=0)
    for i, (x, y, r) in enumerate(((-60, 70, 20), (-90, 112, 12))):
        _m(ctx, _MS()._blob(x, y, r, r, 10, 0.04, seed=3 + i), "#FFFFFF", seed + 1 + i, t, off=(3, 4), dedos=0)
    _m(ctx, rr(-80, -40, 70, 8, 12), "#6F7A4A", seed + 4, t, off=(2, 3), dedos=0)           # casco
    _m(ctx, rr(-40, -74, 36, -38, 10), "#7F8A56", seed + 5, t, off=(2, 3), dedos=0)          # torre
    _m(ctx, rr(30, -64, 104, -54, 4), "#4A5030", seed + 6, t, off=(1, 1), dedos=0)           # canhao
    for x in (-64, -32, 0, 32, 58):
        _m(ctx, _MS()._blob(x, 10, 12, 12, 10, 0.03, seed=7), "#3A3A3A", seed + 7, t, off=(1, 2), dedos=0)
    ctx.restore()
    return {"corpo": (-136, -134, 136, 126)}


def carta(ctx, st, t, pal, seed):
    """Carta (envelope) de massinha na mao (parede=True, centro). Altura nativa ~50."""
    _m(ctx, rr(-34, -22, 34, 22, 4), "#F4F0E6", seed, t, off=(3, 4), dedos=0)
    ctx.move_to(-34, -22); ctx.line_to(0, 4); ctx.line_to(34, -22); ctx.set_source_rgba(0.35, 0.25, 0.15, 0.7); ctx.set_line_width(3); ctx.stroke()
    return {"corpo": (-36, -24, 36, 24)}


def nuvem_massa(ctx, st, t, pal, seed):
    """Nuvem/poeira de massinha (parede=True, centro). `u` 0..1 tamanho. Altura nativa ~120."""
    u = float(st.get("u", 1.0)); cor = st.get("cor", "#F4F0E6")
    for i, (dx, dy, r) in enumerate(((-30, 4, 34), (8, -14, 42), (44, 6, 30))):
        _m(ctx, _MS()._blob(dx * u, dy * u, r * u, r * 0.8 * u, 12, 0.1, seed=i + 1), cor, seed + i, t, off=(4, 5), dedos=1)
    return {"corpo": (-70, -60, 80, 40)}


OBJETOS = {"caminhao": caminhao, "metralhadora": metralhadora, "caixote": caixote, "pote_moedas": pote_moedas, "medalha": medalha, "caixas_municao": caixas_municao,
           "feno": feno, "chave_inglesa": chave_inglesa, "barraca_lona": barraca, "calendario_massa": calendario, "mesa_campanha": mesa, "prancheta_massa": prancheta,
           "lampiao": lampiao, "mourao": mourao, "balao_tanque": balao_tanque, "carta": carta, "nuvem_massa": nuvem_massa}
BASE_SOMBRA = {"caminhao": (0, 300), "metralhadora": (0, 70), "caixote": (0, 74), "pote_moedas": (0, 34), "caixas_municao": (0, 104), "feno": (0, 130),
               "chave_inglesa": (0, 90), "barraca_lona": (0, 190), "mesa_campanha": (0, 210), "prancheta_massa": (0, 80), "lampiao": (0, 28), "mourao": (0, 20)}
