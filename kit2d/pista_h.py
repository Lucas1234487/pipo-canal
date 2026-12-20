"""Adereços do H 2026-12-21 (spot the clue ep. 2 'A bola de vidro da vovó'): `bola_vidro` (bola de enfeite dourada INTEIRA pendurada; centro = a bola),
`cacos` (cacos dourados no tapete + ganchinho; base y 0), `saco_gelo` (saco plástico com cubos, nó no topo; `cupom` = texto da hora impressa no papelzinho preso no nó, None = sem cupom;
`tam_cupom` = corpo da letra em px locais), `cadeira_pano` (cadeira de madeira com pano de prato listrado de laranja no encosto), `pano_ombro` (o mesmo pano dobrado, para o ombro),
`presente_etiqueta` (caixa roxa de estrelinhas com laço e etiqueta `etiqueta`), `embrulho` (caixa sendo embrulhada + rolo de papel e fita), `relogio_hora` (relógio de parede; `h`, `m`; centro).
Tudo de 1 forma + 2 tons, sem animação interna; o cupom e a etiqueta são desenhados NO objeto (nunca texto de tela) e não têm destaque.
atalho: o saco de gelo é um desenho simples (cubos = quadradinhos), o pano é um retângulo com listras. Quando melhorar: reflexo do plástico.
Teste: kit2d/testes/pista_h/teste_pista_h.py"""
import math
from estilo import INK, BRANCO, hexc, forma, traco, texto, pts_elipse, pts_ret

OURO, OURO_E, OURO_L = hexc("#E8B43A"), hexc("#B8821C"), hexc("#FFE8A0")
LARANJA, ROXO, CREME = hexc("#E8792A"), hexc("#7A4FC8"), hexc("#F7F0DD")
MAD, MAD_E = hexc("#B98B5A"), hexc("#8A6238")


def desenha_bola_vidro(ctx, st, t, pal, seed):
    traco(ctx, [(0, -128), (0, -64)], lw=4, cor=hexc("#C8CDD8"), seed=seed, amp=0)                           # fio
    forma(ctx, pts_ret(-12, -78, 24, 18, 4), hexc("#9AA0AC"), sombra=False, lw=4, seed=seed + 1)             # chapeuzinho
    forma(ctx, pts_elipse(0, 0, 62, 62, 28), OURO, sombra=False, lw=6, seed=seed + 2, sombreado=0.12)
    for k, (x, y) in enumerate(((-22, -22), (18, -4), (-8, 24), (26, 28), (-34, 12))):                       # purpurina
        forma(ctx, pts_elipse(x, y, 5, 5, 8), OURO_L, sombra=False, lw=2, seed=seed + 3 + k, amp=0.2)
    forma(ctx, pts_elipse(-26, -28, 12, 7, 10), BRANCO, sombra=False, lw=0, seed=seed + 9, contorno=None, amp=0.1)
    return {"corpo": (-66, -130, 66, 64)}


def desenha_cacos(ctx, st, t, pal, seed):
    for k, (x, y, w, h) in enumerate(((-78, -4, 44, 22), (-30, -10, 52, 28), (24, -4, 40, 20), (62, -2, 30, 14), (-6, -26, 34, 18), (-52, -22, 22, 12))):
        forma(ctx, [(x - w / 2, y), (x, y - h), (x + w / 2, y - h * 0.2), (x + w * 0.3, y + 4)], OURO if k % 2 == 0 else OURO_E, sombra=False, lw=4, seed=seed + k, amp=0.3)
        traco(ctx, [(x - w * 0.2, y - h * 0.5), (x + w * 0.05, y - h * 0.7)], lw=3, cor=OURO_L, seed=seed + 20 + k, amp=0)
    forma(ctx, pts_ret(78, -26, 18, 14, 4), hexc("#9AA0AC"), sombra=False, lw=4, seed=seed + 30)             # ganchinho solto
    return {"corpo": (-100, -44, 100, 6)}


def desenha_saco_gelo(ctx, st, t, pal, seed):
    """Saco de gelo (base y 0, ~190 x 230). Papelzinho com a hora impressa preso no nó (só se `cupom`)."""
    forma(ctx, [(-86, 0), (-96, -120), (-70, -190), (-22, -214), (22, -214), (70, -190), (96, -120), (86, 0)], hexc("#DDF1F7"), sombra=False, lw=6, seed=seed, sombreado=0.1)
    for k, (x, y) in enumerate(((-52, -30), (4, -34), (54, -26), (-26, -78), (30, -84), (-56, -118), (6, -128), (56, -112), (-20, -164), (28, -166))):
        forma(ctx, pts_ret(x - 20, y - 20, 40, 40, 8), hexc("#F4FBFE"), sombra=False, lw=3, seed=seed + 2 + k, amp=0.4)
        traco(ctx, [(x - 10, y - 10), (x - 2, y - 12)], lw=3, cor=hexc("#9FD3E3"), seed=seed + 20 + k, amp=0)
    forma(ctx, [(-24, -208), (24, -208), (14, -232), (-14, -232)], hexc("#DDF1F7"), sombra=False, lw=5, seed=seed + 40)    # nó
    traco(ctx, [(-22, -214), (22, -214)], lw=6, cor=hexc("#8FA4AE"), seed=seed + 41, amp=0)
    if st.get("cupom"):
        ctx.save(); ctx.translate(34, -196); ctx.rotate(math.radians(9))
        forma(ctx, pts_ret(-46, -4, 92, 82, 3), hexc("#FFFFFF"), sombra=False, lw=3, seed=seed + 50, amp=0.2)
        traco(ctx, [(-34, 8), (34, 8)], lw=3, cor=hexc("#8A8F99"), seed=seed + 51, amp=0)
        tc = st.get("tam_cupom", 40)
        texto(ctx, st["cupom"], 0, 42, tc, cor=hexc("#2B2B33"), contorno=None, sombra=False, max_w=84)
        traco(ctx, [(-34, 70), (34, 70)], lw=3, cor=hexc("#8A8F99"), seed=seed + 52, amp=0)
        ctx.restore()
    return {"corpo": (-100, -240, 100, 4)}


def _pano(ctx, w, h, seed, rot=0.0):
    ctx.save(); ctx.rotate(rot)
    forma(ctx, pts_ret(-w / 2, 0, w, h, 6), hexc("#FFF4E6"), sombra=False, lw=5, seed=seed, amp=0.3)
    for k in range(4):
        y = 14 + k * (h - 30) / 3
        traco(ctx, [(-w / 2 + 4, y), (w / 2 - 4, y)], lw=9, cor=LARANJA, seed=seed + 1 + k, amp=0)
    ctx.restore()


def desenha_cadeira_pano(ctx, st, t, pal, seed):
    """Cadeira de madeira vista de frente com o pano de prato no encosto. Base y 0, ~170 x 330."""
    for x in (-62, 62):
        forma(ctx, pts_ret(x - 8, -130, 16, 130, 4), MAD_E, sombra=False, lw=5, seed=seed + x)               # pernas
    forma(ctx, pts_ret(-78, -156, 156, 30, 8), MAD, sombra=False, lw=5, seed=seed + 1)                       # assento
    for x in (-62, 62):
        forma(ctx, pts_ret(x - 8, -330, 16, 180, 4), MAD_E, sombra=False, lw=5, seed=seed + 2 + x)           # hastes do encosto
    forma(ctx, pts_ret(-70, -330, 140, 26, 8), MAD, sombra=False, lw=5, seed=seed + 3)                       # travessa de cima
    ctx.save(); ctx.translate(-4, -322)
    _pano(ctx, 70, 120, seed + 10, 0.05)
    ctx.restore()
    return {"corpo": (-80, -336, 80, 4)}


def desenha_pano_ombro(ctx, st, t, pal, seed):
    ctx.save(); ctx.translate(0, -60)
    _pano(ctx, 56, 110, seed, -0.12)
    ctx.restore()
    return {"corpo": (-34, -64, 34, 54)}


def desenha_presente_etiqueta(ctx, st, t, pal, seed):
    """Presente embrulhado em papel roxo de estrelinhas com laço; etiqueta `etiqueta` na frente. Base y 0, ~170 x 150."""
    forma(ctx, pts_ret(-85, -120, 170, 120, 8), ROXO, sombra=False, lw=6, seed=seed, sombreado=0.1)
    for k, (x, y) in enumerate(((-60, -92), (-20, -50), (24, -98), (56, -60), (-48, -22), (6, -20), (62, -24))):
        forma(ctx, [(x, y - 7), (x + 3, y - 2), (x + 8, y - 2), (x + 4, y + 2), (x + 6, y + 8), (x, y + 4), (x - 6, y + 8), (x - 4, y + 2), (x - 8, y - 2), (x - 3, y - 2)],
              hexc("#FFE08A"), sombra=False, lw=0, seed=seed + 3 + k, contorno=None, amp=0.1)
    forma(ctx, pts_ret(-9, -120, 18, 120, 3), hexc("#FFD23F"), sombra=False, lw=4, seed=seed + 20)           # fita
    forma(ctx, pts_elipse(-18, -132, 20, 13, 12), hexc("#FFD23F"), sombra=False, lw=4, seed=seed + 21)       # laço
    forma(ctx, pts_elipse(18, -132, 20, 13, 12), hexc("#FFD23F"), sombra=False, lw=4, seed=seed + 22)
    if st.get("etiqueta"):
        ctx.save(); ctx.translate(34, -36); ctx.rotate(math.radians(-6))
        forma(ctx, pts_ret(-44, -15, 88, 30, 4), hexc("#FFF1C9"), sombra=False, lw=3, seed=seed + 30, amp=0.2)
        texto(ctx, st["etiqueta"], 0, 0, 20, cor=hexc("#2B2118"), contorno=None, sombra=False, max_w=80)
        ctx.restore()
    return {"corpo": (-90, -150, 90, 4)}


def desenha_embrulho(ctx, st, t, pal, seed):
    """Caixa sendo embrulhada: folha de papel roxo por cima, rolo e fita ao lado. Base y 0, ~260 x 140."""
    forma(ctx, pts_ret(-70, -90, 120, 90, 6), hexc("#C9A66B"), sombra=False, lw=6, seed=seed)
    forma(ctx, [(-76, -70), (40, -96), (60, -40), (-70, -8)], ROXO, sombra=False, lw=5, seed=seed + 1, sombreado=0.1)
    for k, (x, y) in enumerate(((-40, -58), (-4, -64), (22, -48), (-30, -26))):
        forma(ctx, pts_elipse(x, y, 5, 5, 8), hexc("#FFE08A"), sombra=False, lw=0, seed=seed + 3 + k, contorno=None, amp=0.1)
    forma(ctx, pts_ret(78, -100, 54, 100, 10), ROXO, sombra=False, lw=6, seed=seed + 10, sombreado=0.1)       # rolo de papel
    forma(ctx, pts_elipse(105, -100, 27, 9, 14), hexc("#E6D5FF"), sombra=False, lw=4, seed=seed + 11)
    forma(ctx, pts_elipse(-92, -16, 18, 16, 14), hexc("#FFD23F"), sombra=False, lw=5, seed=seed + 12)         # fita adesiva
    forma(ctx, pts_elipse(-92, -16, 7, 7, 10), hexc("#F7F0DD"), sombra=False, lw=3, seed=seed + 13)
    return {"corpo": (-110, -112, 134, 4)}


def desenha_relogio_hora(ctx, st, t, pal, seed):
    """Relógio de parede redondo (centro). `h` hora (0-12), `m` minuto."""
    r = 62
    forma(ctx, pts_elipse(0, 0, r, r, 30), hexc("#FFF3DC"), sombra=False, lw=7, seed=seed, sombreado=0.08)
    for k in range(12):
        a = k * math.pi / 6
        traco(ctx, [(math.sin(a) * r * 0.78, -math.cos(a) * r * 0.78), (math.sin(a) * r * 0.9, -math.cos(a) * r * 0.9)], lw=4, seed=seed + k, amp=0)
    h, m = float(st.get("h", 8)), float(st.get("m", 0))
    am = m / 60 * 2 * math.pi; ah = ((h % 12) + m / 60) / 12 * 2 * math.pi
    for a, ln, lw in ((ah, 0.46, 8), (am, 0.7, 5)):
        traco(ctx, [(0, 0), (math.sin(a) * r * ln, -math.cos(a) * r * ln)], lw=lw, seed=seed + 30, amp=0)
    forma(ctx, pts_elipse(0, 0, 6, 6, 10), INK, sombra=False, lw=2, seed=seed + 31)
    return {"corpo": (-r, -r, r, r)}


def desenha_asa_leque(ctx, st, t, pal, seed):
    """Asa do pintinho gigante aberta em leque (cúpula de penas) que cobre quem está embaixo. `u` 0..1 = quanto abriu. Base y 0, ~330 de largura, ~190 de altura quando aberta."""
    u = max(0.0, min(1.0, float(st.get("u", 1.0))))
    if u < 0.02:
        return {"corpo": (0, 0, 1, 1)}
    W, H = 105 * u + 15, 95 * u
    pts = [(-W + 2 * W * k / 20, -H * math.sin(math.pi * k / 20) ** 0.8) for k in range(21)]
    forma(ctx, pts + [(W, 0), (-W, 0)], hexc("#FFD84A"), sombra=False, lw=6, seed=seed, sombreado=0.12)
    for k in range(-3, 4):
        x = k * W / 3.6
        traco(ctx, [(x * 0.9, -4), (x, -H * (0.78 - 0.05 * abs(k)))], lw=5, cor=hexc("#E8B93A"), seed=seed + 10 + k, amp=0.3)
    for k in range(-4, 5):
        x = k * W / 4.2
        forma(ctx, pts_elipse(x, -6, W / 9, 14, 10), hexc("#FFE88A"), sombra=False, lw=4, seed=seed + 30 + k, amp=0.3)   # bordinha de penas
    return {"corpo": (-W, -H, W, 6)}


def desenha_pano_cobre(ctx, st, t, pal, seed):
    """Pano de mesa branco jogado sobre o peru (monte com dobras). Base y 0, ~290 de largura."""
    pts = [(-140 + 280 * k / 20, -118 * math.sin(math.pi * k / 20) ** 0.7) for k in range(21)]
    forma(ctx, pts + [(140, 4), (-140, 4)], hexc("#F7F3EA"), sombra=False, lw=6, seed=seed, sombreado=0.14)
    for k, x in enumerate((-80, -30, 30, 85)):
        traco(ctx, [(x, -8), (x * 0.8, -80 + 8 * abs(k - 1.5))], lw=4, cor=hexc("#CFC8B8"), seed=seed + k, amp=0.3)
    return {"corpo": (-142, -120, 142, 6)}


DESENHOS_PISTA_H = {"pano_cobre": desenha_pano_cobre, "asa_leque": desenha_asa_leque, "bola_vidro": desenha_bola_vidro, "cacos": desenha_cacos, "saco_gelo": desenha_saco_gelo, "cadeira_pano": desenha_cadeira_pano,
                    "pano_ombro": desenha_pano_ombro, "presente_etiqueta": desenha_presente_etiqueta, "embrulho": desenha_embrulho, "relogio_hora": desenha_relogio_hora}
BASE_SOMBRA = {"pano_cobre": (0, 140), "asa_leque": (0, 160), "cacos": (0, 100), "saco_gelo": (0, 96), "cadeira_pano": (0, 80), "presente_etiqueta": (0, 90), "embrulho": (0, 110)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS_PISTA_H)
    BASE.update(BASE_SOMBRA)
