"""Festa de firma do pilar C (ep025, 2026-12-02_C, efeito festa de coquetel): cenário `festa_firma` (base: `festa` do cenarios2, sem o bolo no fundo) + objetos desenhados
(forma + 2 tons + brilho), nunca blocos com texto. A FRENTE é a mesa do bufê com toalha (tampo em perspectiva, tapa os pés de quem está atrás); a mesa é a superfície `mesa`/`balcao`.
Objetos (origem no centro; BASE = y local do apoio, registrado em render2d.BASE_SOMBRA):
  travessa (coxinhas; `treme`), refri (garrafa 2 L; `treme`), copo (refri com bolhas), presente (amigo secreto), caixa_som (alto-falante com notas),
  baloes_fala (pilha de balões de fala com rabisco/notas; `u` 0 a 1 enche), medidor_decibel (parede; `valor` 0 a 1, ponteiro treme),
  fitinha_nome (fita fina de som com a etiqueta MARCOS, a única palavra; `vetor` [dx,dy], `u` 0 a 1, `ondas`), balao_pens (nuvem de pensamento; `largura`, `altura`),
  portaria_cerebro (cabeça com portinha na ORELHA, PORTEIRO de terno com prancheta e cordinha de veludo; `u` 0 a 1 = fila de sons barrada com carimbo X, `entra` 0 a 1 = a fitinha passa),
  mesinha_trabalho (`caos` 0 a 1, `tam` p/g, `escorre` 0 a 1: papéis pingando), capa_heroi (`u` 0 = no ar nas costas, 1 = murcha no chão), mao_boca (mão cochichando).
Cada desenho recebe (ctx, st, t, pal, seed) e devolve {"corpo": caixa}."""
import math
import cairo
import cenarios2 as C2m
from estilo import (W, H, INK, BRANCO, AMARELO, VERMELHO, VERDE, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp, ease_out_back)
from escrivaninha import _poly, _brilho

BASE_SOMBRA = {"travessa": (40, 150), "refri": (112, 44), "copo": (50, 36), "presente": (52, 62), "caixa_som": (130, 90), "capa_heroi": (22, 120)}
CHAO_Y = 1420
PELE = hexc("#F2B98E"); PELE_E = hexc("#D99A70")
MAD, MAD_E = hexc("#B8743F"), hexc("#8A4B2A")


def _bola(ctx, cx, cy, r, cor, lw=5, seed=1, brilho=0.55):
    forma(ctx, pts_elipse(cx, cy, r, r, 16), cor, sombra=False, lw=lw, seed=seed, amp=0.4, sombreado=0.12)
    if brilho:
        _brilho(ctx, cx - r * 0.3, cy - r * 0.35, r * 0.28, r * 0.14, brilho, -0.6)


def _nota(ctx, x, y, s, cor, seed):
    _bola(ctx, x, y, 11 * s, cor, 4, seed, 0.4)
    traco(ctx, [(x + 10 * s, y), (x + 10 * s, y - 46 * s), (x + 30 * s, y - 36 * s)], lw=6, cor=INK, seed=seed + 1, amp=0.2)


# ============================================================ cenário
def _fundo_festa_firma(ctx, S):
    """O `festa` do cenarios2 (bandeirinhas, balões, globo e feixes de luz) SEM o bolo no fundo, com ladrilho no chão e luz de teto."""
    bg, bg2, a1, a2, a3 = S.pal
    ctx.set_source_rgb(*bg); ctx.paint()
    C2m._papel_parede(ctx, S, bg2, passo=110, tipo="bolinhas")
    C2m._rodape(ctx, S, CHAO_Y, bg)
    C2m._ret(ctx, 0, CHAO_Y, W, H, escurece(bg, 0.45))
    for k in range(7):          # ladrilho do chão em perspectiva
        xa = 540 + (k - 3) * 150
        traco(ctx, [(xa, CHAO_Y + 10), (540 + (k - 3) * 420, H)], lw=3, cor=escurece(bg, 0.7), alpha=0.45, seed=S.seed + 760 + k, amp=0.2)
    for k, y in enumerate((1480, 1560, 1670)):
        traco(ctx, [(0, y), (W, y)], lw=3, cor=escurece(bg, 0.7), alpha=0.4, seed=S.seed + 770 + k, amp=0.2)
    for k in range(2):          # bandeirinhas
        pts = C2m._fio((-20, 170 + k * 130), (W + 20, 230 + k * 120), 12, cai=60)
        traco(ctx, [(-20, 170 + k * 130)] + pts + [(W + 20, 230 + k * 120)], lw=4, seed=S.seed + 700 + k)
        for i, (x, y) in enumerate(pts):
            bal = math.sin(S.tv * 3 + i + k) * 4
            C2m.forma(ctx, [(x - 32, y), (x + 32, y), (x + bal, y + 70)], [a1, a2, a3, VERDE, AMARELO][(i + k) % 5], sombra=False, lw=4, seed=S.seed + 702 + i + k * 20)
    for k, (x, y, c) in enumerate(((90, 520, a1), (190, 610, a3), (110, 760, AMARELO), (980, 470, a2), (900, 600, VERDE))):   # balões de gás
        dy = math.sin(S.tv * 1.4 + k) * 18; dx = math.sin(S.tv * 0.9 + k * 2) * 8
        traco(ctx, [(x + dx, y + dy + 80), (x + dx * 0.5 + 10, y + 250), (x, y + 420)], lw=3, seed=S.seed + 710 + k, amp=0)
        C2m.forma(ctx, pts_elipse(x + dx, y + dy, 66, 80, 18), c, seed=S.seed + 715 + k, sombreado=0.12)
        ctx.arc(x + dx - 22, y + dy - 30, 12, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
    traco(ctx, [(540, -10), (540, 60)], lw=6, seed=S.seed + 720)       # globo espelhado
    C2m.forma(ctx, pts_elipse(540, 115, 60, 60, 18), C2m.CINZA, seed=S.seed + 721)
    ctx.save(); ctx.arc(540, 115, 58, 0, 2 * math.pi); ctx.clip()
    for k in range(-4, 5):
        xx = 540 + ((k * 24 + S.tv * 40) % 216) - 108
        ctx.move_to(xx, 50); ctx.line_to(xx, 180)
    for k in range(-2, 3):
        ctx.move_to(470, 115 + k * 24); ctx.line_to(610, 115 + k * 24)
    ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(2); ctx.stroke(); ctx.restore()

    def feixes(ctx):
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
        for k, c in enumerate((C2m.CORES_LUZ[0], C2m.CORES_LUZ[3], C2m.CORES_LUZ[2], C2m.CORES_LUZ[4])):
            a = S.tv * 0.9 + k * math.pi / 2
            ang = math.pi / 2 + math.sin(a) * 0.9
            x1, y1 = 540 + math.cos(ang - 0.09) * 2200, 115 + math.sin(ang - 0.09) * 2200
            x2, y2 = 540 + math.cos(ang + 0.09) * 2200, 115 + math.sin(ang + 0.09) * 2200
            ctx.move_to(540, 115); ctx.line_to(x1, y1); ctx.line_to(x2, y2); ctx.close_path()
            ctx.set_source_rgba(*c, 0.14); ctx.fill()
        ctx.restore()
    S.apos.append(feixes)


def fundo_festa_firma(ctx, S):
    """Opção da cena `desfoque` (0 a 1, em px de raio = 26 x valor) e `escuro` (0 a 1): a festa ao fundo desfocada e escurecida (final limpo, só o personagem nítido)."""
    d = S.opts.get("desfoque", 0) or 0
    if not d:
        return _fundo_festa_firma(ctx, S)
    import numpy as np
    from PIL import Image, ImageFilter
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c2 = cairo.Context(sf)
    _fundo_festa_firma(c2, S)
    sf.flush()
    arr = np.frombuffer(sf.get_data(), np.uint8).reshape(H, sf.get_stride() // 4, 4)[:, :W].copy()
    im = Image.fromarray(arr[..., [2, 1, 0]], "RGB").filter(ImageFilter.GaussianBlur(26 * d))
    k = 1.0 - 0.55 * (S.opts.get("escuro", 0.6) or 0)
    out = (np.asarray(im, dtype=np.float32) * k).clip(0, 255).astype(np.uint8)
    bgra = np.zeros((H, W, 4), np.uint8); bgra[..., 0] = out[..., 2]; bgra[..., 1] = out[..., 1]; bgra[..., 2] = out[..., 0]; bgra[..., 3] = 255
    s2 = cairo.ImageSurface.create_for_data(bytearray(bgra.tobytes()), cairo.FORMAT_ARGB32, W, H)
    ctx.set_source_surface(s2, 0, 0); ctx.paint()


def frente_festa_firma(ctx, S):
    """Primeiro plano: mesa do bufê com toalha (tampo em perspectiva y 1625 a 1790; a toalha cai até o pé do quadro). Depois o confete do `festa`."""
    tc = S.tc
    x0b, x1b, yb = 130, 950, 1625
    x0f, x1f, yf = 30, 1050, 1790
    pano = hexc("#D93A3A"); pano_e = hexc("#A82828")
    _poly(ctx, [(x0f, yf), (x1f, yf), (x1f - 6, H + 30), (x0f + 6, H + 30)], tc(pano), 6, (0, 10))       # toalha caída na frente
    for k in range(1, 9):
        xa = x0f + (x1f - x0f) * k / 9
        traco(ctx, [(xa, yf + 12), (xa + math.sin(k) * 6, H)], lw=4, cor=tc(pano_e), alpha=0.7, seed=S.seed + 780 + k, amp=0.5)
    for k in range(0, 9):       # barrado em zigue-zague
        xa = x0f + (x1f - x0f) * k / 9
        _poly(ctx, [(xa, yf), (xa + 56, yf), (xa + 28, yf + 46)], tc(BRANCO), 4)
    _poly(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], tc(hexc("#F4F0E6")), 6)                      # tampo (toalha branca)
    ctx.save(); ctx.move_to(x0b, yb); ctx.line_to(x1b, yb); ctx.line_to(x1f, yf); ctx.line_to(x0f, yf); ctx.close_path(); ctx.clip()
    g = cairo.LinearGradient(0, yb, 0, yf)
    g.add_color_stop_rgba(0, 0.35, 0.2, 0.3, 0.30); g.add_color_stop_rgba(1, 1, 1, 0.9, 0.18)
    ctx.set_source(g); ctx.paint()
    for k in range(-6, 7):      # listra xadrez vermelha suave
        ctx.move_to(540 + k * 70, yb); ctx.line_to(540 + k * 105, yf)
    ctx.set_source_rgba(*pano, 0.28); ctx.set_line_width(26); ctx.stroke()
    ctx.restore()
    traco(ctx, [(x0f + 12, yf - 5), (x1f - 12, yf - 5)], lw=8, cor=(1, 1, 1), alpha=0.5, seed=S.seed + 13, amp=0.3)
    C2m.frente_festa(ctx, S)


ANCORAS_FESTA_FIRMA = {
    "centro": {"x": 450, "chao": 1540, "escala": 0.85}, "esq": {"x": 280, "chao": 1540, "escala": 0.85}, "globo": {"x": 540, "y": 115},
    "mesa_bufe": {"x": 540, "y": 1706},
}


# ============================================================ objetos do bufê
def desenha_travessa(ctx, st, t, pal, seed):
    """Travessa de coxinhas empilhadas (pirâmide). `treme` 0 a 1 vibra com o som. Base em y +40."""
    tr = st.get("treme", 0) * math.sin(t * 40) * 4
    forma(ctx, pts_elipse(0, 20, 150, 26, 22), hexc("#C9CFDA"), seed=seed + 1, sombreado=0.1)
    forma(ctx, pts_elipse(0, 14, 126, 18, 22), hexc("#EDF0F6"), sombra=False, lw=3, seed=seed + 2)
    for lin_, (n, y, dx) in enumerate(((5, 4, 52), (4, -34, 52), (3, -72, 52), (2, -108, 52))):
        for k in range(n):
            x = (k - (n - 1) / 2) * dx + (tr if lin_ % 2 else -tr)
            cor = hexc("#E9A23B") if (k + lin_) % 2 else hexc("#D9892A")
            forma(ctx, [(x - 24, y + 6), (x - 20, y - 16), (x - 8, y - 38), (x, y - 44), (x + 8, y - 38), (x + 20, y - 16), (x + 24, y + 6), (x, y + 14)], cor, sombra=False, lw=4,
                  seed=seed + 10 + lin_ * 7 + k, amp=0.4, sombreado=0.14)
            _brilho(ctx, x - 8, y - 16, 5, 11, 0.45, 0.4)
    return {"corpo": (-155, -160, 155, 44)}


def desenha_refri(ctx, st, t, pal, seed):
    """Garrafa de refri de 2 L (rótulo vermelho sem texto, líquido escuro, tampa). `treme`. Base em y +112."""
    tr = st.get("treme", 0) * math.sin(t * 38) * 3
    ctx.save(); ctx.translate(tr, 0)
    forma(ctx, [(-34, 112), (-38, -30), (-24, -70), (-14, -84), (-14, -112), (14, -112), (14, -84), (24, -70), (38, -30), (34, 112)], hexc("#7A3418"), sombra=False, lw=5, seed=seed + 1, amp=0.4, sombreado=0.12)
    forma(ctx, pts_ret(-37, -20, 74, 84, 10), hexc("#E8352A"), sombra=False, lw=4, seed=seed + 2, amp=0.3)
    ctx.arc(0, 22, 17, 0, 2 * math.pi); ctx.set_source_rgb(*BRANCO); ctx.fill()
    forma(ctx, pts_ret(-17, -128, 34, 20, 6), hexc("#F2B705"), sombra=False, lw=4, seed=seed + 3, amp=0.2)
    _brilho(ctx, -22, -50, 5, 28, 0.5, 0.08)
    ctx.restore()
    return {"corpo": (-40, -130, 40, 114)}


def desenha_copo(ctx, st, t, pal, seed):
    """Copo de plástico com refri e bolhas. Base em y +50."""
    cor = hexc(st.get("cor", "#7A3418"))
    forma(ctx, [(-36, -64), (36, -64), (28, 50), (-28, 50)], hexc("#E8EEF8"), sombra=False, lw=5, seed=seed + 1, amp=0.3)
    forma(ctx, [(-33, -38), (33, -38), (26, 46), (-26, 46)], cor, sombra=False, lw=0, seed=seed + 2, amp=0.2, sombreado=0.12)
    for k in range(4):
        ctx.arc(-14 + k * 10, 30 - ((t * 25 + k * 17) % 60), 3.5, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()
    _brilho(ctx, -20, -44, 4, 14, 0.5, 0.12)
    return {"corpo": (-38, -66, 38, 52)}


def desenha_presente(ctx, st, t, pal, seed):
    """Presente de amigo secreto (caixa, tampa, laço, fita). `cor`. Base em y +52."""
    cor = hexc(st.get("cor", "#2A7DE1")); fita = hexc(st.get("fita", "#FFD21F"))
    forma(ctx, pts_ret(-52, -20, 104, 72, 6), cor, sombra=False, lw=5, seed=seed + 1, amp=0.3, sombreado=0.14)
    forma(ctx, pts_ret(-58, -40, 116, 28, 6), clareia(cor, 0.18), sombra=False, lw=5, seed=seed + 2, amp=0.3)
    forma(ctx, pts_ret(-9, -40, 18, 92, 3), fita, sombra=False, lw=3, seed=seed + 3, amp=0.2)
    forma(ctx, [(0, -42), (-30, -70), (-14, -78), (0, -48)], fita, sombra=False, lw=4, seed=seed + 4, amp=0.2)
    forma(ctx, [(0, -42), (30, -70), (14, -78), (0, -48)], fita, sombra=False, lw=4, seed=seed + 5, amp=0.2)
    _brilho(ctx, -34, -2, 5, 16, 0.4, 0.1)
    return {"corpo": (-60, -80, 60, 54)}


def desenha_caixa_som(ctx, st, t, pal, seed):
    """Caixa de som no chão (2 alto-falantes que pulsam) com notas musicais subindo. Base em y +130."""
    p = 1 + 0.06 * math.sin(t * 14)
    forma(ctx, pts_ret(-72, -130, 144, 260, 14), hexc("#2B2840"), seed=seed + 1, sombreado=0.12)
    for (cy, r) in ((-58, 36), (46, 46)):
        _bola(ctx, 0, cy, r * p, hexc("#4A4666"), 5, seed + int(cy), 0.3)
        _bola(ctx, 0, cy, r * 0.42 * p, hexc("#8F8AB5"), 4, seed + int(cy) + 1, 0.3)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1.0
        _nota(ctx, 70 + k * 34 + math.sin(t * 3 + k) * 8, -150 - ph * 140, 0.9, [hexc("#FFD21F"), hexc("#38D1C6"), hexc("#FF5FD2")][k], seed + 20 + k)
    return {"corpo": (-74, -150, 150, 132)}


# ============================================================ o barulho (parede e primeiro plano)
def _bolha_fala(ctx, x, y, w, h, seed, cor, conteudo, rab=1):
    forma(ctx, pts_elipse(x, y, w / 2, h / 2, 22), cor, sombra=False, lw=5, seed=seed, amp=0.5, sombreado=0.08)
    forma(ctx, [(x - rab * w * 0.12, y + h * 0.4), (x - rab * w * 0.30, y + h * 0.72), (x + rab * w * 0.05, y + h * 0.42)], cor, sombra=False, lw=4, seed=seed + 1, amp=0.2)
    ctx.arc(x, y + h * 0.36, w * 0.18, 0, 0)       # (sem efeito, mantém o ctx limpo)
    if conteudo == "rabisco":
        traco(ctx, [(x - w * 0.3, y - h * 0.12), (x - w * 0.15, y - h * 0.22), (x, y - h * 0.1), (x + w * 0.15, y - h * 0.22), (x + w * 0.3, y - h * 0.1)], lw=5, seed=seed + 2, amp=0.4)
        traco(ctx, [(x - w * 0.3, y + h * 0.12), (x - w * 0.1, y + h * 0.04), (x + w * 0.1, y + h * 0.16), (x + w * 0.3, y + h * 0.06)], lw=5, seed=seed + 3, amp=0.4)
    else:
        _nota(ctx, x - w * 0.08, y + h * 0.12, w / 150, hexc("#E83E7C"), seed + 4)


def desenha_baloes_fala(ctx, st, t, pal, seed):
    """Pilha de balões de fala cheios de rabisco e notas (o barulho DESENHADO). `n` (até 9), `u` 0 a 1 (quantos já apareceram)."""
    n = st.get("n", 7); u = st.get("u", 1.0)
    pos = [(0, 90, 220, 120, "rabisco"), (-150, 20, 170, 96, "nota"), (150, 0, 190, 104, "rabisco"), (-30, -70, 210, 112, "rabisco"), (-170, -110, 150, 90, "rabisco"),
           (140, -130, 160, 92, "nota"), (-10, -200, 190, 104, "rabisco"), (-150, -240, 150, 86, "nota"), (130, -270, 170, 96, "rabisco")]
    cores = [BRANCO, hexc("#FFE9A8"), hexc("#CFEFFF"), hexc("#FFD0E1")]
    vis = int(math.ceil(clamp(u) * n))
    for k in range(min(vis, n, len(pos))):
        x, y, w, h, c = pos[k]
        y += math.sin(t * 3 + k) * 3
        _bolha_fala(ctx, x, y, w, h, seed + k * 5, cores[k % 4], c, 1 if k % 2 else -1)
    return {"corpo": (-260, -320, 260, 160)}


def desenha_medidor_decibel(ctx, st, t, pal, seed):
    """Medidor de decibel de parede (mostrador de meia-lua verde/amarelo/vermelho, ponteiro). `valor` 0 a 1; perto do vermelho o ponteiro treme."""
    v = clamp(st.get("valor", 0.5))
    forma(ctx, pts_ret(-120, -105, 240, 190, 30), hexc("#2B2840"), seed=seed + 1, sombreado=0.1)
    forma(ctx, pts_ret(-100, -88, 200, 150, 22), hexc("#F4F0E6"), sombra=False, lw=4, seed=seed + 2, amp=0.3)
    for k, (a0, a1, c) in enumerate(((0.0, 0.5, "#3DAA3A"), (0.5, 0.78, "#FFC21A"), (0.78, 1.0, "#E8352A"))):
        ctx.arc(0, 40, 72, math.pi * (1 + a0), math.pi * (1 + a1)); ctx.set_source_rgb(*hexc(c)); ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.stroke()
    ang = math.pi * (1 + v) + (math.sin(t * 45) * 0.05 * v ** 2)
    traco(ctx, [(0, 40), (math.cos(ang) * 78, 40 + math.sin(ang) * 78)], lw=8, cor=INK, seed=seed + 3, amp=0.2)
    _bola(ctx, 0, 40, 11, INK, 3, seed + 4, 0.0)
    for k in range(5):          # tracinhos da escala
        a = math.pi * (1 + k / 4)
        traco(ctx, [(math.cos(a) * 84, 40 + math.sin(a) * 84), (math.cos(a) * 96, 40 + math.sin(a) * 96)], lw=4, cor=INK, seed=seed + 8 + k, amp=0.1)
    _brilho(ctx, -60, -52, 20, 6, 0.4, -0.3)
    return {"corpo": (-122, -108, 122, 90)}


# ============================================================ a fitinha com o nome
def desenha_fitinha_nome(ctx, st, t, pal, seed):
    """Fitinha fina de som (onda) saindo da boca de quem cochicha até a orelha de quem ouve, com a etiqueta MARCOS na ponta (a única palavra do vídeo).
    A origem é a boca. `vetor` [dx,dy] px até a orelha; `u` 0 a 1 quanto da fita já foi; `ondas` desenha as marquinhas de cochicho na saída."""
    dx, dy = st.get("vetor", [-400, 0]); u = clamp(st.get("u", 1.0)); n = 44
    cor = hexc(st.get("cor", "#FFD21F"))
    L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
    pts = []
    for i in range(int(n * u) + 1):
        f = i / n
        arc = -90 * math.sin(math.pi * f) * (1 if dx < 0 else -1) * 0.4 - 70 * math.sin(math.pi * f)
        w = math.sin(f * 22 - t * 14) * 11 * min(1, f * 6)
        pts.append((dx * f + nx * w, dy * f + ny * w + arc))
    if len(pts) > 1:
        traco(ctx, pts, lw=22, cor=INK, seed=seed + 1, amp=0.2)
        traco(ctx, pts, lw=12, cor=cor, seed=seed + 2, amp=0.2)
        traco(ctx, pts, lw=3, cor=clareia(cor, 0.7), seed=seed + 3, amp=0.2, alpha=0.8)
    if st.get("ondas", True):
        for k in range(3):
            ctx.arc(0, 0, 30 + k * 18, math.pi * (0.8 if dx < 0 else -0.2), math.pi * (1.2 if dx < 0 else 0.2) if dx < 0 else math.pi * 0.2)
            ctx.set_source_rgba(*INK, 0.7 - k * 0.15); ctx.set_line_width(5); ctx.stroke()
    px, py = pts[int(len(pts) * st.get("etiqueta", 0.55))]       # a etiqueta MARCOS viaja no meio da fita (na ponta ela cobriria o rosto de quem ouve)
    if u > 0.12:
        forma(ctx, pts_ret(px - 112, py - 30, 224, 60, 16), BRANCO, seed=seed + 4, sombreado=0.1)
        texto(ctx, st.get("rotulo", "MARCOS"), px, py + 1, 40, cor=INK, contorno=None, sombra=False, max_w=200)
    return {"corpo": (min(0, dx) - 130, min(0, dy) - 190, max(0, dx) + 130, max(0, dy) + 60)}


def desenha_mao_boca(ctx, st, t, pal, seed):
    """Mão em concha na boca (cochicho) com 3 tracinhos de som. A origem é a boca; `lado` -1 abre para a esquerda."""
    s = st.get("lado", -1)
    forma(ctx, [(s * 6, 22), (s * 6, -24), (s * 34, -34), (s * 56, -20), (s * 56, 22), (s * 30, 34)], PELE, sombra=False, lw=5, seed=seed + 1, amp=0.4, sombreado=0.12)
    for k in range(3):
        traco(ctx, [(s * 40, -16 + k * 14), (s * 40, -16 + k * 14)], lw=3, cor=PELE_E, seed=seed + 2 + k, amp=0.1)
    return {"corpo": (-70, -40, 70, 40)}


# ============================================================ balão do cérebro com porteiro
def _nuvem(ctx, w, h, seed, cor=None):
    cor = cor or hexc("#F7F3FF")
    for k in range(10):
        a = 2 * math.pi * k / 10
        _bola(ctx, math.cos(a) * w * 0.4, math.sin(a) * h * 0.4, h * 0.2, cor, 5, seed + k, 0.0)
    forma(ctx, pts_elipse(0, 0, w * 0.45, h * 0.44, 26), cor, sombra=False, lw=0, seed=seed + 20, amp=0.2)


def desenha_balao_pens(ctx, st, t, pal, seed):
    """Nuvem de pensamento com rabinho de bolinhas descendo para a esquerda. `largura`, `altura`."""
    w = st.get("largura", 700); h = st.get("altura", 520)
    for k, (bx, by, r) in enumerate(((-w * 0.30, h * 0.58, 22), (-w * 0.38, h * 0.74, 14), (-w * 0.43, h * 0.86, 9))):
        _bola(ctx, bx, by, r, hexc("#F7F3FF"), 4, seed + 30 + k, 0.3)
    _nuvem(ctx, w, h, seed)
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2 + 150)}


def _porteiro(ctx, x, yb, s, braco, seed):
    """Porteiro de festa de terno preto, gravata-borboleta, óculos escuros, prancheta. Pés em (x, yb). `braco` 0 = mão baixa, 1 = mão espalmada (pare)."""
    ctx.save(); ctx.translate(x, yb); ctx.scale(s, s)
    for sx in (-1, 1):
        forma(ctx, pts_ret(sx * 22 - 13, -70, 26, 70, 6), hexc("#1B1A26"), sombra=False, lw=5, seed=seed + 1 + sx, amp=0.3)
        forma(ctx, pts_ret(sx * 22 - 20, -12, 40, 14, 6), INK, sombra=False, lw=4, seed=seed + 4 + sx, amp=0.2)
    forma(ctx, [(-50, -64), (-44, -190), (-24, -214), (24, -214), (44, -190), (50, -64)], hexc("#2B2840"), sombra=False, lw=6, seed=seed + 7, amp=0.4, sombreado=0.14)
    forma(ctx, [(-20, -214), (20, -214), (0, -150)], BRANCO, sombra=False, lw=4, seed=seed + 8, amp=0.2)
    forma(ctx, [(-16, -204), (0, -196), (-16, -184)], hexc("#E8352A"), sombra=False, lw=3, seed=seed + 9, amp=0.1)
    forma(ctx, [(16, -204), (0, -196), (16, -184)], hexc("#E8352A"), sombra=False, lw=3, seed=seed + 10, amp=0.1)
    _bola(ctx, 0, -250, 34, PELE, 5, seed + 11, 0.4)
    forma(ctx, [(-34, -258), (-26, -286), (0, -294), (26, -286), (34, -258), (14, -272), (-14, -272)], hexc("#1B1A26"), sombra=False, lw=4, seed=seed + 12, amp=0.2)
    forma(ctx, pts_ret(-30, -262, 60, 16, 6), INK, sombra=False, lw=3, seed=seed + 13, amp=0.1)
    traco(ctx, [(-8, -232), (8, -232)], lw=4, seed=seed + 14, amp=0.1)
    # prancheta no braço esquerdo da tela
    forma(ctx, pts_ret(-96, -168, 56, 76, 6), MAD, sombra=False, lw=4, seed=seed + 15, amp=0.2)
    forma(ctx, pts_ret(-90, -158, 44, 60, 3), BRANCO, sombra=False, lw=3, seed=seed + 16, amp=0.1)
    for k in range(4):
        traco(ctx, [(-86, -148 + k * 12), (-54, -148 + k * 12)], lw=3, cor=hexc("#7A7A90"), seed=seed + 17 + k, amp=0.1)
    # braço direito da tela: baixo ou mão espalmada
    if braco > 0.5:
        forma(ctx, [(44, -190), (64, -196), (90, -234), (80, -244), (52, -218)], hexc("#2B2840"), sombra=False, lw=4, seed=seed + 21, amp=0.2)
        _bola(ctx, 88, -250, 17, PELE, 4, seed + 22, 0.3)
    else:
        forma(ctx, [(44, -190), (64, -190), (68, -120), (52, -118)], hexc("#2B2840"), sombra=False, lw=4, seed=seed + 21, amp=0.2)
        _bola(ctx, 60, -108, 13, PELE, 4, seed + 22, 0.3)
    ctx.restore()


def desenha_portaria_cerebro(ctx, st, t, pal, seed):
    """Balão de pensamento: a cabeça de lado com uma PORTINHA dourada na orelha e o PORTEIRO de guarda (cordinha de veludo vermelha na frente).
    `u` 0 a 1: a fila de sons (balão de fala, nota, brinde) chega e cada um leva o carimbo X (barrado). `entra` 0 a 1: a fitinha MARCOS passa, a cordinha cai e ela entra na orelha."""
    u = clamp(st.get("u", 0.0)); ent = clamp(st.get("entra", 0.0))
    _nuvem(ctx, 860, 640, seed)
    for k, (bx, by, r) in enumerate(((-330, 360, 24), (-380, 430, 15), (-410, 480, 9))):
        _bola(ctx, bx, by, r, hexc("#F7F3FF"), 4, seed + 40 + k, 0.3)
    # cabeça de lado (olhando para a esquerda, a orelha no meio)
    forma(ctx, pts_elipse(210, -30, 150, 170, 26), PELE, seed=seed + 50, sombreado=0.1)
    forma(ctx, [(70, -80), (90, -170), (200, -210), (330, -160), (350, -60), (300, -120), (200, -140), (110, -110)], hexc("#3A2A2A"), sombra=False, lw=5, seed=seed + 51, amp=0.3)
    forma(ctx, [(70, 20), (40, 40), (66, 56)], PELE, sombra=False, lw=5, seed=seed + 52, amp=0.2)
    traco(ctx, [(110, 120), (170, 134)], lw=5, seed=seed + 53, amp=0.2)
    ctx.arc(120, -20, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    forma(ctx, pts_elipse(236, -6, 42, 68, 16), PELE_E, sombra=False, lw=5, seed=seed + 54, amp=0.3, sombreado=0.1)     # orelha
    forma(ctx, [(220, 26), (220, -22), (236, -42), (252, -22), (252, 26)], hexc("#7A4B24"), sombra=False, lw=4, seed=seed + 55, amp=0.2)   # portinha
    _bola(ctx, 245, 6, 4, AMARELO, 2, seed + 56, 0.0)
    # porteiro à esquerda da orelha, cordinha na frente dele
    _porteiro(ctx, 150, 250, 0.62, 1 if ent < 0.2 else 0, seed + 60)
    pa, pb = (60, 250), (-110, 250)
    for (px, aberto) in ((pa[0], False), (pb[0], False)):
        forma(ctx, pts_elipse(px, 246, 26, 8, 12), hexc("#2B2840"), sombra=False, lw=3, seed=seed + 70, amp=0.2)
        traco(ctx, [(px, 246), (px, 150)], lw=11, cor=INK, seed=seed + 71, amp=0.1); traco(ctx, [(px, 246), (px, 150)], lw=5, cor=hexc("#C9CFDA"), seed=seed + 72, amp=0.1)
        _bola(ctx, px, 142, 12, AMARELO, 4, seed + 73, 0.5)
    sag = 36 + ent * 80
    rope = [(pa[0], 150), ((pa[0] + pb[0]) / 2, 150 + sag), (pb[0], 150)] if ent < 0.3 else [(pa[0], 150), (pa[0] - 20, 150 + sag * 0.9), (pa[0] - 36, 246)]
    traco(ctx, rope, lw=16, cor=INK, seed=seed + 74, amp=0.2); traco(ctx, rope, lw=9, cor=hexc("#C8202E"), seed=seed + 75, amp=0.2)
    # fila de sons (balão de fala, nota, brinde) à esquerda; cada um leva o carimbo X
    sons = [(-190, 90), (-290, 90), (-390, 90)]
    for k, (sx, sy) in enumerate(sons):
        barrado = u > 0.12 + 0.22 * k
        bump = -14 * math.sin(clamp((u - 0.12 - 0.22 * k) * 6) * math.pi) if barrado else 0
        x = sx + bump
        if k == 0:
            _bolha_fala(ctx, x, sy, 112, 64, seed + 80, BRANCO, "rabisco", 1)
        elif k == 1:
            _bola(ctx, x, sy, 40, hexc("#FFE9A8"), 5, seed + 81, 0.4); _nota(ctx, x - 4, sy + 12, 1.0, hexc("#E83E7C"), seed + 82)
        else:
            for sg in (-1, 1):
                forma(ctx, [(x + sg * 8 - 18, sy - 34), (x + sg * 8 + 18, sy - 34), (x + sg * 8 + 10, sy + 20), (x + sg * 8 - 10, sy + 20)], hexc("#E8EEF8"), sombra=False, lw=4, seed=seed + 83 + sg, amp=0.2)
            for a in range(5):
                traco(ctx, [(x, sy - 52), (x + math.cos(a * 1.26) * 20, sy - 52 + math.sin(a * 1.26) * -22)], lw=3, cor=AMARELO, seed=seed + 90 + a, amp=0.1)
        if barrado:
            traco(ctx, [(x - 34, sy - 34), (x + 34, sy + 34)], lw=16, cor=INK, seed=seed + 100 + k, amp=0.1); traco(ctx, [(x - 34, sy - 34), (x + 34, sy + 34)], lw=8, cor=VERMELHO, seed=seed + 101 + k, amp=0.1)
            traco(ctx, [(x + 34, sy - 34), (x - 34, sy + 34)], lw=16, cor=INK, seed=seed + 102 + k, amp=0.1); traco(ctx, [(x + 34, sy - 34), (x - 34, sy + 34)], lw=8, cor=VERMELHO, seed=seed + 103 + k, amp=0.1)
    if ent > 0:
        p = clamp(ent); x = -300 + p * 530; y = 90 - 12 * math.sin(p * math.pi)
        ctx.save()
        if p > 0.9:
            ctx.push_group()
        forma(ctx, pts_ret(x - 100, y - 28, 200, 56, 14), BRANCO, seed=seed + 110, sombreado=0.1)
        texto(ctx, "MARCOS", x, y + 1, 36, cor=INK, contorno=None, sombra=False, max_w=184)
        traco(ctx, [(x - 200, y), (x - 100, y)], lw=14, cor=AMARELO, seed=seed + 111, amp=0.2)
        if p > 0.9:
            ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp((1 - p) * 10))
        ctx.restore()
    return {"corpo": (-430, -320, 430, 320)}


# ============================================================ memória de trabalho, capa
def desenha_mesinha_trabalho(ctx, st, t, pal, seed):
    """Mesinha de trabalho na cabeça (cabe no balão). `tam` "p" (pequena e lotada, papéis caindo) ou "g" (grande e arrumada). `caos` 0 a 1; `escorre` 0 a 1: papéis pingando pela borda."""
    g = st.get("tam", "p") == "g"; caos = clamp(st.get("caos", 0.0 if g else 1.0)); esc = clamp(st.get("escorre", 0.0))
    w = 300 if g else 150
    forma(ctx, pts_ret(-w / 2, 0, w, 24, 8), MAD, seed=seed + 1, sombreado=0.1)
    for sx in (-1, 1):
        forma(ctx, pts_ret(sx * (w / 2 - 18) - 7, 22, 14, 70, 3), MAD_E, sombra=False, lw=4, seed=seed + 2 + sx, amp=0.2)
    if g:
        forma(ctx, pts_ret(-120, -66, 130, 66, 6), hexc("#3A3F55"), sombra=False, lw=4, seed=seed + 5, amp=0.2)     # notebook
        forma(ctx, pts_ret(-110, -58, 110, 50, 3), hexc("#9AD0F5"), sombra=False, lw=3, seed=seed + 6, amp=0.1)
        for k in range(3):
            forma(ctx, pts_ret(40 + k * 4, -14 - k * 10, 76, 12, 2), BRANCO, sombra=False, lw=3, seed=seed + 8 + k, amp=0.1)
        _bola(ctx, 120, -24, 20, hexc("#3DAA3A"), 4, seed + 12, 0.3)
    else:
        n = 6 if caos > 0.5 else 3
        for k in range(n):
            ctx.save(); ctx.translate(-50 + k * 20, -18 - k * 12 + math.sin(t * 5 + k) * 3); ctx.rotate(-0.5 + k * 0.22)
            forma(ctx, pts_ret(-28, -20, 56, 40, 3), BRANCO, sombra=False, lw=3, seed=seed + 20 + k, amp=0.2)
            traco(ctx, [(-18, -8), (14, -8)], lw=2.5, cor=hexc("#7A7A90"), seed=seed + 30 + k, amp=0.1)
            ctx.restore()
    if esc > 0:
        for k in range(5):
            ph = (t * 0.7 + k * 0.23) % 1.0
            ctx.save(); ctx.translate(-w / 2 + 14 + k * (w / 5), 24 + esc * (ph * 150)); ctx.rotate(math.sin(t * 6 + k) * 0.6)
            forma(ctx, pts_ret(-14, -10, 28, 20, 2), BRANCO, sombra=False, lw=3, seed=seed + 40 + k, amp=0.1)
            ctx.restore()
    return {"corpo": (-w / 2 - 10, -90, w / 2 + 10, 94)}


def desenha_capa_heroi(ctx, st, t, pal, seed):
    """Capa de super-herói vermelha com a estrela amarela. `u` 0 = aberta no ar atrás das costas, 1 = murcha amontoada no chão (cai e desmancha). Base em y +22."""
    u = clamp(st.get("u", 1.0)); alt = 1 - 0.8 * u; sw = 1 + 0.5 * u
    cor = hexc("#D92F3F")
    ctx.save(); ctx.translate(0, 22); ctx.scale(sw, alt)
    pts = [(-70, 0), (-84, -110), (-60, -230), (-30, -270), (30, -270), (60, -230), (84, -110), (70, 0), (40, -20), (10, 4), (-20, -22), (-44, 2)]
    forma(ctx, pts, cor, sombra=False, lw=5 / max(alt, 0.4), seed=seed + 1, amp=0.8, sombreado=0.16)
    ctx.restore()
    ctx.save(); ctx.translate(-8 * u, 22 - 150 * alt); ctx.rotate(0.35 * u)
    pe = []
    for k in range(10):
        r = 34 if k % 2 == 0 else 15; a = -math.pi / 2 + k * math.pi / 5
        pe.append((math.cos(a) * r, math.sin(a) * r))
    forma(ctx, pe, AMARELO, sombra=False, lw=4, seed=seed + 2, amp=0.2)
    ctx.restore()
    if u > 0.6:
        traco(ctx, [(-60, 6), (-20, -8), (20, 4), (60, -6)], lw=4, cor=escurece(cor, 0.4), seed=seed + 3, amp=0.5, alpha=0.8)
    return {"corpo": (-100, -260, 100, 26)}


DESENHOS_FESTA_FIRMA = {
    "travessa": desenha_travessa, "refri": desenha_refri, "copo": desenha_copo, "presente": desenha_presente, "caixa_som": desenha_caixa_som, "baloes_fala": desenha_baloes_fala,
    "medidor_decibel": desenha_medidor_decibel, "fitinha_nome": desenha_fitinha_nome, "mao_boca": desenha_mao_boca, "balao_pens": desenha_balao_pens,
    "portaria_cerebro": desenha_portaria_cerebro, "mesinha_trabalho": desenha_mesinha_trabalho, "capa_heroi": desenha_capa_heroi,
}


def registra(C2):
    C2.CENARIOS["festa_firma"] = dict(fundo=fundo_festa_firma, frente=frente_festa_firma, luz="noite", ancoras=ANCORAS_FESTA_FIRMA)
    C2.ASSENTOS["festa_firma"] = set()
    C2.HALOS["festa_firma"] = [(540, 115)]
