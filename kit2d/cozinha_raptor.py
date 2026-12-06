"""Objetos do "o raptor do filme era do tamanho de um peru" (C 2026-12-06, estilo maquete, cozinha de dezembro). Forma + 2 tons + brilho, nunca bloco com palavra.
Origem no centro do objeto; BASE_SOMBRA = (y local do apoio, meia-largura).
  balanca_chao (`kg` número no visor; 300 px de largura), peru_ceia (peru cru na assadeira sobre um banquinho; 240 px de altura, apoio +120),
  fita_metrica (`u` 0..1 estica para cima, `altura` px; origem na caixinha), desenho_crianca (desenho preso na geladeira com ímã: bicho pequeno + primo grande
  genérico, seta, bandeirinha; `u` 0..1 o primo cresce; `rotulo`), lupa_m (lente em 0,0), balde_pipoca (listrado vermelho e branco, abraçado), pipoca_chuva (`u` 0..1: pipocas caem),
  pipoca_chao (pipocas soltas no chão)."""
import math
import cairo
from estilo import INK, BRANCO, hexc, mix, escurece, clareia, forma, traco, pts_elipse, pts_ret

CREME = hexc("#F6EBD3"); VERM = hexc("#D9433B"); AMAR = hexc("#F6C945"); MET = hexc("#C9D2E0"); MET2 = hexc("#97A4BC"); MAD = hexc("#B07A47")


def _el(ctx, x, y, rx, ry, cor, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(*cor, a); ctx.fill()


def _poli(ctx, pts, cor, a=1.0):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgba(*cor, a); ctx.fill()


def _texto(ctx, s, x, y, tam, cor, centro=True):
    ctx.save(); ctx.select_font_face("Fredoka", 0, 1); ctx.set_font_size(tam)
    e = ctx.text_extents(s)
    ctx.move_to(x - (e.width / 2 + e.x_bearing if centro else 0), y); ctx.set_source_rgba(*cor, 1); ctx.show_text(s); ctx.restore()


def desenha_balanca_chao(ctx, st, t, pal, seed):
    kg = st.get("kg", 15)
    _el(ctx, 0, 24, 178, 20, INK, 0.30)
    forma(ctx, pts_ret(-150, -4, 300, 26, 8), mix(MET2, INK, 0.1), sombra=False, lw=6, seed=seed)           # corpo (frente)
    forma(ctx, [(-146, -4), (146, -4), (124, -26), (-124, -26)], MET, sombra=False, lw=6, seed=seed + 1, sombreado=0.1)   # tampo visto de cima
    forma(ctx, pts_ret(-44, 1, 88, 17, 4), hexc("#16233A"), sombra=False, lw=3, seed=seed + 2)                 # visor
    _texto(ctx, f"{round(kg)}", -4, 15, 18, hexc("#7CFFB0")); _texto(ctx, "kg", 28, 15, 11, hexc("#7CFFB0"))
    _el(ctx, -90, -17, 30, 4, BRANCO, 0.55)
    return {"corpo": (-170, -30, 170, 26)}


def desenha_peru_ceia(ctx, st, t, pal, seed):
    _el(ctx, 0, 118, 138, 15, INK, 0.30)
    for sx in (-88, 88):                                                                                       # banquinho
        forma(ctx, [(sx - 9, 28), (sx + 9, 28), (sx + 12, 120), (sx - 12, 120)], hexc("#8A5A34"), sombra=False, lw=5, seed=seed + int(sx))
    forma(ctx, pts_ret(-118, 6, 236, 26, 8), hexc("#B98657"), sombra=False, lw=6, seed=seed + 1, sombreado=0.1)
    forma(ctx, pts_ret(-126, -26, 252, 34, 10), MET, sombra=False, lw=6, seed=seed + 2, sombreado=0.12)     # assadeira
    forma(ctx, pts_elipse(0, -64, 98, 56, 22), hexc("#E7B07F"), sombra=False, lw=6, seed=seed + 3, sombreado=0.16)   # peru cru
    _el(ctx, -16, -86, 56, 22, hexc("#F3CBA2"), 0.7)
    for sx in (-1, 1):                                                                                         # coxinhas
        forma(ctx, pts_elipse(sx * 78, -40, 24, 17, 12), hexc("#D99A68"), sombra=False, lw=5, seed=seed + 5 + sx)
        forma(ctx, pts_elipse(sx * 100, -34, 8, 8, 8), CREME, sombra=False, lw=4, seed=seed + 8 + sx)
    traco(ctx, [(-90, -52), (0, -34), (90, -52)], lw=5, cor=hexc("#C8553D"), seed=seed + 9, amp=0.4)           # barbante
    _el(ctx, 66, -118, 14, 10, hexc("#F5D44B"))                                                                # rodela de limão
    return {"corpo": (-130, -130, 130, 122)}


def desenha_fita_metrica(ctx, st, t, pal, seed):
    u = max(0.0, min(1.0, st.get("u", 1.0))); alt = st.get("altura", 240) * u
    _el(ctx, 0, 24, 44, 7, INK, 0.3)
    if alt > 4:
        forma(ctx, pts_ret(-13, -22 - alt, 26, alt, 2, 2), AMAR, sombra=False, lw=4, seed=seed + 1)
        for k in range(1, int(alt // 22) + 1):
            traco(ctx, [(-13, -22 - k * 22), (-2 if k % 5 else 7, -22 - k * 22)], lw=2.5, seed=seed + k, amp=0.1)
        forma(ctx, pts_ret(-18, -30 - alt, 36, 12, 3), VERM, sombra=False, lw=4, seed=seed + 2)                 # ponteira
    forma(ctx, pts_ret(-34, -22, 68, 46, 12), hexc("#F2B731"), sombra=False, lw=6, seed=seed, sombreado=0.14)
    _el(ctx, 0, 1, 11, 11, hexc("#1E2A4A")); _el(ctx, -14, -14, 14, 6, BRANCO, 0.5)
    return {"corpo": (-34, -34 - alt, 34, 24)}


def _raptor_mini(ctx, cor, claro, seed):
    """Raptor emplumado de perfil, olhando para a direita, pes em y 0 (silhueta de desenho de crianca): corpo oval, pescoco curto, focinho com dentes,
    braco com penas e garras, perna com a garra de foice e cauda rigida de penas."""
    esc = escurece(cor, 0.25)
    for k, (a_, l) in enumerate(((3.40, 120), (3.14, 150), (2.95, 120))):                                         # cauda: 3 penas rigidas
        x1, y1 = -34 + math.cos(a_) * l, -88 + math.sin(a_) * l * 0.5
        forma(ctx, pts_elipse((-34 + x1) / 2, (-88 + y1) / 2, l / 2, 11, 12), esc if k != 1 else cor, sombra=False, lw=5, seed=seed + k)
    forma(ctx, [(-8, -50), (14, -2), (30, -2), (20, -54)], esc, sombra=False, lw=5, seed=seed + 4)                    # perna de tras
    forma(ctx, pts_elipse(0, -96, 56, 38, 16), cor, sombra=False, lw=5, seed=seed + 5, sombreado=0.12)              # corpo
    forma(ctx, pts_elipse(14, -80, 34, 20, 12), claro, sombra=False, lw=0, seed=seed + 6)
    forma(ctx, [(22, -108), (44, -150), (66, -150), (56, -112)], cor, sombra=False, lw=5, seed=seed + 7)             # pescoco curto
    forma(ctx, [(40, -164), (92, -160), (112, -150), (108, -140), (52, -136), (38, -146)], cor, sombra=False, lw=5, seed=seed + 8)   # cabeca + focinho
    for k in range(4):
        forma(ctx, [(70 + k * 9, -141), (74 + k * 9, -141), (72 + k * 9, -131)], BRANCO, sombra=False, lw=2, seed=seed + 9 + k)
    _el(ctx, 56, -154, 4.5, 4.5, INK)
    for k, a_ in enumerate((0.3, 1.0, 1.7)):                                                                         # penas do braco
        forma(ctx, pts_elipse(34 + math.cos(a_) * 22, -86 + math.sin(a_) * 22, 22, 7, 10), claro if k % 2 else esc, sombra=False, lw=3.5, seed=seed + 14 + k)
    forma(ctx, [(46, -92), (72, -80), (80, -74), (66, -72)], garra_cor(), sombra=False, lw=3, seed=seed + 18)        # garras da mao
    forma(ctx, [(-4, -62), (22, -10), (34, -4), (40, 0), (12, 0), (4, -12), (-16, -56)], cor, sombra=False, lw=5, seed=seed + 19)   # perna da frente
    forma(ctx, [(30, -8), (52, -30), (60, -42), (52, -18), (38, 0)], garra_cor(), sombra=False, lw=3.5, seed=seed + 20)   # garra de foice


def garra_cor():
    return hexc("#FFF1D0")


def desenha_desenho_crianca(ctx, st, t, pal, seed):
    u = max(0.0, min(1.0, st.get("u", 0.0)))
    ctx.save(); ctx.rotate(math.radians(-3))
    _poli(ctx, [(-120, -150), (136, -146), (140, 176), (-116, 180)], INK, 0.22)
    forma(ctx, pts_ret(-130, -168, 260, 336, 4), hexc("#FFFDF4"), sombra=False, lw=5, seed=seed)
    # primo grande: raptor emplumado maior (silhueta generica de garras, pescoco curto, cauda rigida); cresce com u
    s = 0.62 + 0.40 * u
    ctx.save(); ctx.translate(34, 100); ctx.scale(s, s); _raptor_mini(ctx, hexc("#6F8FA0"), hexc("#E3EEF2"), seed + 1); ctx.restore()
    # bichinho (o pequeno): o mesmo desenho, bem menor
    ctx.save(); ctx.translate(-70, 108); ctx.scale(0.3, 0.3); _raptor_mini(ctx, hexc("#B9814A"), hexc("#F1DDB0"), seed + 6); ctx.restore()
    _texto(ctx, st.get("rotulo", "DEINONYCHUS"), 24, -122, 16, hexc("#C33B32"))
    traco(ctx, [(30, -112), (46, -92)], lw=5, cor=hexc("#C33B32"), seed=seed + 9, amp=0.3)
    forma(ctx, pts_ret(-110, -150, 52, 32, 2), hexc("#2B4C9B"), sombra=False, lw=3, seed=seed + 10)              # bandeirinha EUA
    for k in range(3):
        traco(ctx, [(-58, -144 + k * 11), (-110, -144 + k * 11)], lw=3.5, cor=hexc("#E5493E") if k % 2 == 0 else BRANCO, seed=seed + 11 + k, amp=0.1)
    ctx.restore()
    _el(ctx, 0, -166, 15, 15, hexc("#D9433B")); _el(ctx, -4, -171, 5, 4, BRANCO, 0.6)                          # ímã
    return {"corpo": (-136, -182, 144, 184)}


def desenha_lupa_m(ctx, st, t, pal, seed):
    forma(ctx, [(34, 40), (50, 28), (110, 96), (96, 110)], hexc("#7A4A2A"), sombra=False, lw=5, seed=seed)
    ctx.new_path(); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.set_source_rgba(0.82, 0.93, 1.0, 0.35); ctx.fill_preserve()
    ctx.set_source_rgba(*INK, 1); ctx.set_line_width(14); ctx.stroke()
    ctx.new_path(); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.set_source_rgba(*hexc("#E0B04A"), 1); ctx.set_line_width(7); ctx.stroke()
    _el(ctx, -18, -20, 14, 7, BRANCO, 0.7)
    return {"corpo": (-58, -58, 112, 112)}


def desenha_balde_pipoca(ctx, st, t, pal, seed):
    for k, (x, y, r) in enumerate(((-34, -92, 26), (0, -104, 28), (34, -92, 26), (-16, -80, 24), (20, -78, 25), (-46, -72, 20), (48, -70, 20))):
        _el(ctx, x, y, r, r * 0.9, hexc("#FFF4C8")); _el(ctx, x - 5, y - 6, r * 0.45, r * 0.35, hexc("#F6D87A"), 0.8)
    forma(ctx, [(-62, -68), (62, -68), (50, 90), (-50, 90)], BRANCO, sombra=False, lw=6, seed=seed, sombreado=0.1)
    for sx in (-40, -13, 13, 40):
        _poli(ctx, [(sx - 7, -66), (sx + 7, -66), (sx * 0.82 + 5, 88), (sx * 0.82 - 5, 88)], VERM)
    traco(ctx, [(-62, -68), (-50, 90), (50, 90), (62, -68), (-62, -68)], lw=6, seed=seed + 1, amp=0.6)
    return {"corpo": (-70, -130, 70, 92)}


def desenha_pipoca_chuva(ctx, st, t, pal, seed):
    u = max(0.0, min(1.0, st.get("u", 0.0)))
    for k in range(14):
        ph = (k * 0.173) % 1.0
        v = max(0.0, min(1.0, (u - ph * 0.45) / 0.55))
        if v <= 0:
            continue
        x = -120 + (k * 53) % 240; y = -170 + v * 190
        ctx.save(); ctx.translate(x, y); ctx.rotate(v * 5 + k)
        _el(ctx, 0, 0, 15, 13, hexc("#FFF4C8")); _el(ctx, -4, -4, 7, 5, hexc("#F6D87A"), 0.8)
        ctx.restore()
    return {"corpo": (-140, -190, 140, 30)}


def desenha_pipoca_chao(ctx, st, t, pal, seed):
    for k, (x, y, r) in enumerate(((-90, 0, 14), (-40, 8, 13), (10, -2, 15), (58, 7, 13), (104, -1, 14), (-12, 14, 12))):
        _el(ctx, x, y + 6, r * 1.1, r * 0.4, INK, 0.25); _el(ctx, x, y, r, r * 0.85, hexc("#FFF4C8")); _el(ctx, x - 3, y - 3, r * 0.4, r * 0.3, hexc("#F6D87A"), 0.8)
    return {"corpo": (-110, -20, 120, 24)}


DESENHOS = {k[8:]: v for k, v in list(globals().items()) if k.startswith("desenha_")}
BASE_SOMBRA = {"balanca_chao": (26, 175), "peru_ceia": (122, 135), "fita_metrica": (24, 40), "balde_pipoca": (90, 60), "pipoca_chao": (20, 100)}


def registra(B, BASE):
    B.DESENHOS.update(DESENHOS)
    BASE.update(BASE_SOMBRA)
