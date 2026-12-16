"""Adereços do H 2026-12-17 (NORAD Tracks Santa, 1955): sala de defesa aérea no mapa_antigo. Tudo chapado, sem texto desenhado, sem marca real.
`telefone_preto` (aparelho de mesa preto dos anos 50, 150 x 90; `fone` 1 = fone no gancho, 0 = fora; `toca` 0..1 faz o aparelho pular; origem = base),
`fone_preto` (só o fone, 150 x 46, para a mão ou a orelha; `onda` 0..1 = rabisco amarelo de voz; origem = centro),
`treno_pin` (trenó minúsculo com alfinete vermelho, 60 x 44; origem = centro), `radar` (tela de radar redonda verde com varredura, 190 x 220; origem = base),
`recorte_casa` (balão-recorte: mãozinha num telefone de casa + árvore de Natal, SEM rosto, 330 x 300; origem = centro),
`icones_toque` (telefones tocando que estouram, 340 x 180, `k` 0..1 espalha; origem = centro), `linha_telefone` (linha pontilhada; `u` 0..1 quanto já foi desenhada, 520 de largura; origem = ponta esquerda).
Cada desenho recebe (ctx, st, t, pal, seed) e devolve {"corpo": caixa}. Teste: kit2d/testes/central_h/teste_central_h.py"""
import math
import cairo
from estilo import INK, hexc, texto, clamp
from tregua_h import _poli, _rr, _circ, _elip, _linha

PRETO, PRETO_L = hexc("#26262E"), hexc("#44444F")
AMA = hexc("#FFD23F")
VERDE, VERDE_L = hexc("#1F5A3A"), hexc("#7CFFB0")


def desenha_telefone_preto(ctx, st, t, pal, seed):
    fone = st.get("fone", 1.0) >= 0.5
    dy = -abs(math.sin(t * 22)) * 7 * clamp(st.get("toca", 0.0))
    ctx.save(); ctx.translate(0, dy)
    _rr(ctx, -66, -42, 132, 42, 14, PRETO, lw=4)                                  # corpo
    _rr(ctx, -52, -64, 104, 28, 10, PRETO_L, lw=4)                                # tampa do disco
    _circ(ctx, 0, -50, 20, hexc("#E8E2D0"), lw=4)                                 # disco
    for k in range(8):
        a = math.radians(-60 + k * 46); _circ(ctx, math.cos(a) * 13, -50 + math.sin(a) * 13, 3, PRETO, contorno=False)
    if fone:                                                                      # fone no gancho
        _linha(ctx, [(-34, -66), (-34, -84)], lw=6); _linha(ctx, [(34, -66), (34, -84)], lw=6)
        _rr(ctx, -62, -102, 124, 24, 12, PRETO, lw=4)
        _circ(ctx, -56, -90, 15, PRETO_L, lw=4); _circ(ctx, 56, -90, 15, PRETO_L, lw=4)
    ctx.restore()
    return {"corpo": (-68, -110, 68, 2)}


def desenha_fone_preto(ctx, st, t, pal, seed):
    _linha(ctx, [(-60, 18), (-40, 36), (-10, 34)], lw=4, cor=hexc("#6B5240"))      # fio
    _rr(ctx, -62, -14, 124, 26, 13, PRETO, lw=4)
    _circ(ctx, -58, 0, 17, PRETO_L, lw=4); _circ(ctx, 58, 0, 17, PRETO_L, lw=4)
    o = clamp(st.get("onda", 0.0))
    if o > 0.01:
        pts = [(70 + k * 9, -30 - 12 * math.sin(k * 1.3 + t * 14)) for k in range(9)]
        _linha(ctx, pts, lw=6, cor=AMA, a=o)
    return {"corpo": (-80, -34, 80, 40)}


def desenha_treno_pin(ctx, st, t, pal, seed):
    _linha(ctx, [(-24, 10), (22, 10)], lw=5, cor=hexc("#8A5A2B"))                   # patins
    _poli(ctx, [(-22, 8), (-26, -8), (22, -8), (26, 8)], hexc("#C0392B"), lw=4)       # corpo
    _poli(ctx, [(10, -8), (22, -22), (30, -8)], hexc("#E8C34A"), lw=3)                # costas/encosto
    _circ(ctx, -2, -17, 6, hexc("#F4EBDC"), lw=3)                                    # saco
    _circ(ctx, 0, -34, 9, hexc("#C0392B"), lw=4); _circ(ctx, -3, -37, 3, hexc("#FFB8A8"), contorno=False)   # alfinete
    return {"corpo": (-32, -46, 34, 16)}


def desenha_radar(ctx, st, t, pal, seed):
    _rr(ctx, -60, -36, 120, 36, 6, hexc("#4B5A55"), lw=4)                              # pedestal
    _circ(ctx, 0, -120, 92, hexc("#33413C"), lw=5)
    _circ(ctx, 0, -120, 76, VERDE, lw=4)
    for r in (25, 50, 74):
        ctx.new_path(); ctx.arc(0, -120, r, 0, 2 * math.pi); ctx.set_source_rgba(*VERDE_L, 0.45); ctx.set_line_width(2.5); ctx.stroke()
    a = (t * 2.2) % (2 * math.pi)
    for k in range(10):                                                              # rastro da varredura
        b = a - k * 0.07
        ctx.new_path(); ctx.move_to(0, -120); ctx.line_to(math.cos(b) * 74, -120 + math.sin(b) * 74)
        ctx.set_source_rgba(*VERDE_L, 0.55 * (1 - k / 10)); ctx.set_line_width(4); ctx.stroke()
    for (x, y) in ((-30, -150), (26, -96)):
        _circ(ctx, x, y, 5, VERDE_L, contorno=False, a=0.5 + 0.5 * math.sin(t * 4 + x))
    return {"corpo": (-96, -216, 96, 2)}


def desenha_recorte_casa(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, math.sin(t * 2) * 3)
    _elip(ctx, 0, 0, 160, 138, hexc("#FFF4DC"), lw=6)
    _circ(ctx, -120, 124, 14, hexc("#FFF4DC"), lw=5); _circ(ctx, -146, 148, 8, hexc("#FFF4DC"), lw=4)   # rabinho do balão
    _poli(ctx, [(70, 80), (100, -30), (130, 80)], hexc("#2E8B57"), lw=4); _poli(ctx, [(76, 20), (100, -70), (124, 20)], hexc("#2E8B57"), lw=4)
    _circ(ctx, 100, -76, 7, AMA, lw=3)
    for (x, y, c_) in ((88, 40, "#C0392B"), (112, 10, "#2F6FB0"), (96, -20, "#E8C34A")):
        _circ(ctx, x, y, 5, hexc(c_), lw=2)
    _rr(ctx, -90, 40, 110, 46, 12, PRETO, lw=4)                                       # telefone de casa
    _rr(ctx, -100, 18, 90, 20, 10, PRETO_L, lw=4)
    _elip(ctx, -34, 14, 26, 18, hexc("#F2C9A0"), lw=4)                                # mãozinha (sem rosto)
    for k in range(3):
        _elip(ctx, -50 + k * 14, 4, 6, 11, hexc("#F2C9A0"), lw=3)
    ctx.restore()
    return {"corpo": (-166, -140, 166, 160)}


def desenha_icones_toque(ctx, st, t, pal, seed):
    k = clamp(st.get("k", 1.0))
    for i, (dx, dy, ph) in enumerate(((-120, 20, 0.0), (0, -30, 0.3), (120, 10, 0.6), (-60, -60, 0.15), (70, 50, 0.45), (-150, -30, 0.75), (150, -50, 0.9))):
        u = (t * 1.1 + ph) % 1.0
        s = 0.55 + 0.45 * math.sin(u * math.pi)
        x, y = dx * (0.4 + 0.6 * k), dy * (0.4 + 0.6 * k) - u * 30
        ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(math.radians(math.sin(t * 20 + i) * 10))
        _rr(ctx, -26, -18, 52, 36, 10, PRETO, lw=4); _circ(ctx, 0, -2, 9, hexc("#E8E2D0"), lw=3)
        _rr(ctx, -28, -26, 56, 12, 6, hexc("#C0392B") if i % 2 else AMA, lw=3)
        ctx.restore()
    return {"corpo": (-190, -100, 190, 90)}


def desenha_linha_telefone(ctx, st, t, pal, seed):
    u = clamp(st.get("u", 1.0)); n = int(26 * u)
    for k in range(n):
        f = k / 25.0
        x = f * 520; y = -math.sin(f * math.pi) * 160
        _circ(ctx, x, y, 7, AMA if k % 2 else hexc("#C0392B"), lw=2)
    return {"corpo": (-10, -180, 530, 14)}


DESENHOS_CENTRAL = {"telefone_preto": desenha_telefone_preto, "fone_preto": desenha_fone_preto, "treno_pin": desenha_treno_pin, "radar": desenha_radar,
                    "recorte_casa": desenha_recorte_casa, "icones_toque": desenha_icones_toque, "linha_telefone": desenha_linha_telefone}
BASE_SOMBRA = {"telefone_preto": (0, 70), "radar": (0, 60)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_CENTRAL)
    BASE.update(BASE_SOMBRA)
