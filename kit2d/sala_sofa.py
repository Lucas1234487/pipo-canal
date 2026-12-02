"""Sala de sofá do pilar M (ep026, 2026-12-02_M, retrospectiva musical): cenário `sala_sofa` + objetos desenhados (forma + 2 tons + brilho), nunca blocos com texto.
Cenário (noite, luz de abajur + brilho azul da TV, sem tinta de luz global: as luzes são pintadas aqui): parede ameixa com janela (prédio em frente), prateleira de discos e caixa de som,
TV na parede, abajur de pé; SOFÁ inteiro no fundo (encosto, almofadas do encosto, assento em 2 almofadas, braços com TOPO onde a Pipo se apoia, pezinhos); chão de tábuas em perspectiva
com tapete; FRENTE = mesa de centro (tampo em perspectiva, tapa a canela de quem senta e o chão).
Superfícies (y de mundo, px de 1080x1920): braco_esq / braco_dir 1165, assento 1285, mesa 1715, piso 1530, tapete 1600. Chão do lugar: y 1250.
Objetos (origem no centro; BASE = y local do apoio, registrado em render2d.BASE_SOMBRA; cada desenho recebe (ctx, st, t, pal, seed) e devolve {"corpo": caixa}):
  almofada (lisa, deitada; `afunda` 0 a 1 faz o AFUNDAMENTO onde alguém senta; `cor`), fone (fone de ouvido com fio; `fio`), caixinha (caixa de som bluetooth com ondinhas; `toca`),
  lp (disco de vinil na capa de papel, em pé; `cor`; `poeira` 0 a 1 = capa velha com teia de aranha e etiqueta 2014), notebook (planilha desenhada na tela; `linhas`),
  brinquedos (cubos, bola e carrinho espalhados), tv_sala (TV na parede; `modo`: capas = mosaico infinito de capas rolando | azul; `vel`), vizinhos (3 janelas do prédio em frente com celulares de capa
  velha, cada um com o ano 2009 / 2012 / 2016; `u` 0 a 3 acende uma a uma), grade_gente (10 bonequinhos; `acesos` 0 a 10, cadeado), lembranca (balão de lembrança: dois adolescentes dividindo um fone de fio no pátio).
Telas do celular (celular_pe e o celular na mão, via cozinha_m.tela estendida aqui): `retro` (pódio da retrospectiva com a CAPA empoeirada, teia e etiqueta 2014), `regua` (régua de idade 15 a 50
com ponteiro; `ponteiro` 0 a 1, trava em 30,5), `amigo` (conversa com a foto do amigo; `envio` 0 a 1).
"""
import math
import cairo
from estilo import (W, H, INK, BRANCO, AMARELO, VERMELHO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp, ease_in_out)
from escrivaninha import _poly, _brilho
import cozinha_m as _CM

CHAO_Y = 1250
BASE_SOMBRA = {"almofada": (46, 128), "fone": (24, 70), "caixinha": (70, 60), "lp": (150, 100), "notebook": (28, 150), "brinquedos": (40, 190)}

PAREDE, PAREDE2 = hexc("#4A3070"), hexc("#3E285F")
SOFA, SOFA_E, SOFA_C = hexc("#2F9E8F"), hexc("#1F6F66"), hexc("#55C4B2")
MAD, MAD_E, MAD_C = hexc("#B8743F"), hexc("#8A4B2A"), hexc("#D9A066")
CORAL = hexc("#FF6B5A")

# geometria do sofá (mundo)
SX0, SX1 = 150, 870          # largura
ENC_TOPO = 870               # topo do encosto
ASSENTO_Y = 1285             # topo das almofadas do assento
BRACO_TOPO = 1165            # y onde se apoia no braço
SOFA_BASE = 1440             # onde os pezinhos tocam o chão


def _ell(ctx, cx, cy, rx, ry, cor, lw=6, seed=1, sombra=False):
    forma(ctx, pts_elipse(cx, cy, rx, ry, 22), cor, sombra=sombra, lw=lw, seed=seed, amp=0.5)


def _bola(ctx, cx, cy, r, cor, lw=5, seed=1, brilho=0.55):
    forma(ctx, pts_elipse(cx, cy, r, r, 16), cor, sombra=False, lw=lw, seed=seed, amp=0.4, sombreado=0.12)
    if brilho:
        _brilho(ctx, cx - r * 0.3, cy - r * 0.35, r * 0.28, r * 0.14, brilho, -0.6)


def _sombra_chao(ctx, cx, cy, rx, ry, al=0.38):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, 0.03, 0, 0.08, al); g.add_color_stop_rgba(0.6, 0.03, 0, 0.08, al * 0.7); g.add_color_stop_rgba(1, 0.03, 0, 0.08, 0)
    ctx.set_source(g); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.fill(); ctx.restore()


# ============================================================ cenário
CAPAS = ["#E8452C", "#2F6FE4", "#FFC21A", "#3DAA3A", "#8E4FD6", "#FF5A9E", "#38D1C6", "#FF8A2A"]


def _capa_mini(ctx, x, y, w, k, seed):
    """Capa de álbum miúda (quadrado de cor com um desenho simples: disco, sol, triângulos, listras)."""
    c = hexc(CAPAS[k % len(CAPAS)])
    forma(ctx, pts_ret(x, y, w, w, 3), c, sombra=False, lw=3, seed=seed, amp=0.2)
    m = k % 4
    if m == 0:
        _bola(ctx, x + w / 2, y + w / 2, w * 0.28, clareia(c, 0.55), lw=2.5, seed=seed + 1, brilho=0)
    elif m == 1:
        forma(ctx, [(x + w * 0.2, y + w * 0.8), (x + w * 0.5, y + w * 0.2), (x + w * 0.8, y + w * 0.8)], escurece(c, 0.4), sombra=False, lw=2.5, seed=seed + 1, amp=0.2)
    elif m == 2:
        for j in range(3):
            traco(ctx, [(x + w * 0.15, y + w * (0.3 + 0.2 * j)), (x + w * 0.85, y + w * (0.3 + 0.2 * j))], lw=4, cor=clareia(c, 0.5), seed=seed + 2 + j, amp=0.2)
    else:
        _bola(ctx, x + w * 0.35, y + w * 0.65, w * 0.2, escurece(c, 0.4), lw=2.5, seed=seed + 1, brilho=0)
        _bola(ctx, x + w * 0.7, y + w * 0.35, w * 0.14, clareia(c, 0.6), lw=2.5, seed=seed + 2, brilho=0)


def _janela(ctx, S):
    x, y, w, h = 60, 360, 250, 380
    forma(ctx, pts_ret(x - 14, y - 14, w + 28, h + 28, 8), MAD_E, seed=S.seed + 30)
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgb(0, *hexc("#0F0E2C")); g.add_color_stop_rgb(1, *hexc("#2B2766"))
    ctx.set_source(g); ctx.paint()
    for k, (bx, bw, bh) in enumerate(((0, 70, 150), (70, 60, 220), (125, 80, 130), (200, 60, 190))):   # prédios em frente
        forma(ctx, pts_ret(x + bx, y + h - bh, bw, bh, 2), hexc("#1B1944"), sombra=False, lw=3, seed=S.seed + 40 + k, amp=0.3)
        for r in range(int(bh // 44)):
            for c in range(max(1, int(bw // 28))):
                if (r * 7 + c * 3 + k) % 3:
                    ctx.rectangle(x + bx + 8 + c * 24, y + h - bh + 10 + r * 40, 12, 18); ctx.set_source_rgba(1.0, 0.82, 0.4, 0.8); ctx.fill()
    ctx.arc(x + w - 56, y + 60, 22, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFF3C4")); ctx.fill()
    ctx.restore()
    traco(ctx, [(x + w / 2, y), (x + w / 2, y + h)], lw=7, cor=MAD_E, seed=S.seed + 31, amp=0.3)
    traco(ctx, [(x, y + h / 2), (x + w, y + h / 2)], lw=7, cor=MAD_E, seed=S.seed + 32, amp=0.3)
    forma(ctx, pts_ret(x - 24, y + h + 8, w + 48, 22, 6), MAD, sombra=False, lw=5, seed=S.seed + 33, amp=0.3)   # peitoril
    forma(ctx, [(x - 26, y - 20), (x + 56, y - 20), (x + 30, y + h * 0.9), (x - 26, y + h * 0.9)], hexc("#E8693A"), sombra=False, lw=5, seed=S.seed + 34, amp=0.5, sombreado=0.12)   # cortina
    forma(ctx, [(x + w + 26, y - 20), (x + w - 56, y - 20), (x + w - 30, y + h * 0.9), (x + w + 26, y + h * 0.9)], hexc("#E8693A"), sombra=False, lw=5, seed=S.seed + 35, amp=0.5, sombreado=0.12)


def _prateleira(ctx, S):
    """Prateleira flutuante com discos (capas), caixinha de som e planta."""
    x0, x1, yb = 340, 600, 660
    forma(ctx, pts_ret(x0, yb, x1 - x0, 20, 5), MAD, sombra=True, lw=6, seed=S.seed + 50, amp=0.3)
    for xs in (x0 + 24, x1 - 24):
        _poly(ctx, [(xs - 8, yb + 20), (xs + 8, yb + 20), (xs + 8, yb + 48), (xs - 8, yb + 48)], MAD_E, 4)
    for k in range(5):     # discos em pé, levemente inclinados
        c = hexc(CAPAS[(k * 3 + 1) % len(CAPAS)]); xk = x0 + 14 + k * 24
        forma(ctx, [(xk, yb), (xk + 20, yb), (xk + 20 + (k - 2) * 2, yb - 112), (xk + (k - 2) * 2, yb - 112)], c, sombra=False, lw=4, seed=S.seed + 55 + k, amp=0.3, sombreado=0.1)
        traco(ctx, [(xk + 4, yb - 90), (xk + 16, yb - 90)], lw=3, cor=clareia(c, 0.5), seed=S.seed + 60 + k, amp=0.2)
    sx = x0 + 160                                                  # caixinha de som
    forma(ctx, pts_ret(sx, yb - 62, 56, 62, 14), hexc("#2B2440"), sombra=True, lw=5, seed=S.seed + 66, amp=0.3)
    for j in range(3):
        ctx.arc(sx + 28, yb - 40 + j * 12, 2.6, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#8A7FB0")); ctx.fill()
    _brilho(ctx, sx + 12, yb - 50, 4, 14, 0.4, 0.1)
    px_ = x1 - 40                                                  # planta
    forma(ctx, [(px_ - 20, yb), (px_ + 20, yb), (px_ + 14, yb - 36), (px_ - 14, yb - 36)], hexc("#C9503A"), sombra=False, lw=4, seed=S.seed + 70, amp=0.3)
    for k, ang in enumerate((-0.7, -0.25, 0.15, 0.6)):
        forma(ctx, [(px_, yb - 34), (px_ + math.sin(ang) * 70 - 10, yb - 34 - math.cos(ang) * 70), (px_ + math.sin(ang) * 70 + 10, yb - 34 - math.cos(ang) * 70 + 6)],
              hexc("#3DAA3A"), sombra=False, lw=4, seed=S.seed + 72 + k, amp=0.3)


def _abajur(ctx, S):
    x, yb = 975, 1330
    _sombra_chao(ctx, x, yb + 6, 60, 12, 0.4)
    forma(ctx, pts_ret(x - 6, 930, 12, yb - 930, 4), hexc("#C8CDD8"), sombra=False, lw=4, seed=S.seed + 80, amp=0.2)
    forma(ctx, pts_elipse(x, yb - 6, 46, 12, 14), hexc("#C8CDD8"), sombra=False, lw=4, seed=S.seed + 81, amp=0.2)
    forma(ctx, [(x - 66, 960), (x + 66, 960), (x + 44, 870), (x - 44, 870)], hexc("#FFD98A"), sombra=False, lw=5, seed=S.seed + 82, amp=0.3, sombreado=0.1)


def _tv_moldura(ctx, S):
    """TV na parede: só a moldura e o suporte; a tela é o objeto `tv_sala`."""
    pass


def _sofa(ctx, S):
    sd = S.seed
    _sombra_chao(ctx, 510, SOFA_BASE + 4, 420, 26, 0.5)
    for xp in (SX0 + 44, SX1 - 44):                                           # pezinhos
        forma(ctx, pts_ret(xp - 14, SOFA_BASE - 36, 28, 40, 6), MAD_E, sombra=False, lw=4, seed=sd + 90, amp=0.3)
    forma(ctx, pts_ret(SX0 + 40, 880, SX1 - SX0 - 80, 420, 60), SOFA_E, seed=sd + 91, sombreado=0.08)           # encosto (atrás)
    for k, (xa, wa) in enumerate(((SX0 + 120, 250), (SX0 + 380, 250))):                                          # almofadas do encosto
        forma(ctx, pts_ret(xa, 900, wa, 300, 46), SOFA_C if k == 0 else mix(SOFA_C, SOFA, 0.3), sombra=False, lw=5, seed=sd + 92 + k, amp=0.4, sombreado=0.1)
        traco(ctx, [(xa + 28, 940), (xa + 28, 1130)], lw=4, cor=clareia(SOFA_C, 0.5), alpha=0.6, seed=sd + 94 + k, amp=0.3)
    forma(ctx, pts_ret(SX0 + 90, 1240, SX1 - SX0 - 180, 200, 24), SOFA, seed=sd + 96, sombreado=0.1)           # frente do assento
    for k, xa in enumerate((SX0 + 120, SX0 + 380)):                                                              # 2 almofadas do assento
        forma(ctx, pts_ret(xa, ASSENTO_Y - 40, 250, 120, 38), SOFA_C, sombra=False, lw=5, seed=sd + 97 + k, amp=0.4, sombreado=0.12)
        _brilho(ctx, xa + 70, ASSENTO_Y - 28, 60, 6, 0.45, 0.0)
    traco(ctx, [(SX0 + 370, ASSENTO_Y - 40), (SX0 + 370, ASSENTO_Y + 80)], lw=4, cor=INK, alpha=0.5, seed=sd + 99, amp=0.3)
    for k, (xa, lado) in enumerate(((SX0, -1), (SX1 - 120, 1))):                                                  # braços com topo
        forma(ctx, pts_ret(xa, BRACO_TOPO - 30, 120, SOFA_BASE - BRACO_TOPO + 20, 38), SOFA, seed=sd + 100 + k, sombreado=0.1)
        forma(ctx, pts_ret(xa + 6, BRACO_TOPO - 44, 108, 56, 26), SOFA_C, sombra=False, lw=5, seed=sd + 102 + k, amp=0.3, sombreado=0.06)   # topo do braço (onde apoia)
        _brilho(ctx, xa + 40, BRACO_TOPO - 36, 30, 5, 0.5, 0.0)
        traco(ctx, [(xa + 14, BRACO_TOPO + 30), (xa + 14, SOFA_BASE - 40)], lw=4, cor=SOFA_E, alpha=0.7, seed=sd + 104 + k, amp=0.3)


def fundo_sala_sofa(ctx, S):
    import cenarios2 as C2
    sd = S.seed
    ctx.set_source_rgb(*PAREDE); ctx.paint()
    for k in range(-1, 12):                                    # faixas suaves de papel de parede
        ctx.rectangle(k * 110 + 30, 0, 50, CHAO_Y)
    ctx.set_source_rgba(*PAREDE2, 0.55); ctx.fill()
    C2._rodape(ctx, S, CHAO_Y, PAREDE)
    C2._chao_perspectiva(ctx, S, CHAO_Y, hexc("#7A4A30"))
    _ell(ctx, 520, 1640, 520, 190, hexc("#E8693A"), seed=sd + 5)                      # tapete (sob a mesa de centro e os pés)
    _ell(ctx, 520, 1640, 440, 150, hexc("#F4D9A0"), lw=4, seed=sd + 6)
    _ell(ctx, 520, 1640, 350, 112, hexc("#2F7F9E"), lw=4, seed=sd + 7)
    _janela(ctx, S)
    _prateleira(ctx, S)
    _abajur(ctx, S)
    _sofa(ctx, S)

    def luzes(ctx):                                            # depois do resto: brilho quente do abajur e azul da TV
        ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
        g = cairo.RadialGradient(975, 900, 20, 975, 900, 420); g.add_color_stop_rgba(0, 1.0, 0.72, 0.36, 0.30); g.add_color_stop_rgba(1, 1.0, 0.72, 0.36, 0)
        ctx.set_source(g); ctx.rectangle(450, 400, 630, 900); ctx.fill()
        g = cairo.RadialGradient(790, 640, 30, 790, 640, 420); g.add_color_stop_rgba(0, 0.3, 0.55, 1.0, 0.20); g.add_color_stop_rgba(1, 0.3, 0.55, 1.0, 0)
        ctx.set_source(g); ctx.rectangle(380, 280, 700, 800); ctx.fill()
        ctx.restore()
    S.apos.append(luzes)


def frente_sala_sofa(ctx, S):
    """Primeiro plano: mesa de centro (tampo em perspectiva, 2 tons, brilho na borda) que tapa o chão e a canela de quem está no sofá."""
    tc = S.tc
    x0b, x1b, yb = 300, 800, 1640
    x0f, x1f, yf = 180, 920, 1790
    esp = 54
    for xa in (x0f + 40, x1f - 40):
        _poly(ctx, [(xa - 30, yf + esp - 8), (xa + 30, yf + esp - 8), (xa + 20, H + 30), (xa - 20, H + 30)], tc(MAD_E), 6, (8, 6))
        _poly(ctx, [(xa - 30, yf + esp - 8), (xa - 12, yf + esp - 8), (xa - 8, H + 30), (xa - 20, H + 30)], tc(hexc("#A8683D")), 0)
    _poly(ctx, [(x0f, yf), (x1f, yf), (x1f, yf + esp), (x0f, yf + esp)], tc(hexc("#9C5A30")), 6, (0, 10))
    _poly(ctx, [(x0f, yf + esp - 14), (x1f, yf + esp - 14), (x1f, yf + esp), (x0f, yf + esp)], tc(hexc("#7C4424")), 0)
    _poly(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], tc(hexc("#C98A4B")), 6)
    ctx.save(); ctx.move_to(x0b, yb); ctx.line_to(x1b, yb); ctx.line_to(x1f, yf); ctx.line_to(x0f, yf); ctx.close_path(); ctx.clip()
    g = cairo.LinearGradient(0, yb, 0, yf)
    g.add_color_stop_rgba(0, 0.4, 0.2, 0.05, 0.30); g.add_color_stop_rgba(1, 1, 1, 0.9, 0.14)
    ctx.set_source(g); ctx.paint(); ctx.restore()
    traco(ctx, [(x0f + 10, yf - 5), (x1f - 10, yf - 5)], lw=8, cor=(1, 1, 1), alpha=0.5, seed=S.seed + 13, amp=0.3)


ANCORAS_SALA_SOFA = {
    "sofa_assento": {"x": 520, "assento": 1285, "escala": 1.0},
    "braco_dir": {"x": 810, "y": BRACO_TOPO},
    "braco_esq": {"x": 210, "y": BRACO_TOPO},
    "mesa_centro": {"x": 540, "y": 1700},
}


# ============================================================ objetos
def desenha_almofada(ctx, st, t, pal, seed):
    """Almofada lisa deitada (`cor`, `afunda` 0 a 1: o amassado onde alguém senta, com sombra). Base em y +46."""
    cor = hexc(st.get("cor", "#FF6B5A")); a = clamp(st.get("afunda", 0.0))
    esc, cl = escurece(cor, 0.25), clareia(cor, 0.3)
    forma(ctx, [(-128, 20), (-112, -34), (0, -52 + 10 * a), (112, -34), (128, 20), (110, 46), (0, 52), (-110, 46)], cor, seed=seed + 1, sombreado=0.12, amp=0.6)
    forma(ctx, pts_elipse(0, -22 + 6 * a, 92, 22, 20), cl, sombra=False, lw=0, seed=seed + 2, amp=0.3)
    if a > 0.02:
        ctx.save(); ctx.translate(0, -16); ctx.scale(70 * (0.6 + 0.4 * a), 18 * (0.5 + 0.5 * a))
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, *esc, 0.65 * a); g.add_color_stop_rgba(1, *esc, 0.0)
        ctx.set_source(g); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.fill(); ctx.restore()
        for sg in (-1, 1):
            traco(ctx, [(sg * 38, -30), (sg * 50, -18 + 6 * a), (sg * 42, -6)], lw=3, cor=esc, alpha=0.7 * a, seed=seed + 5 + sg, amp=0.2)
    for sg in (-1, 1):
        forma(ctx, [(sg * 124, 16), (sg * 142, 30), (sg * 118, 40)], esc, sombra=False, lw=3, seed=seed + 8 + sg, amp=0.2)
    traco(ctx, [(-90, 40), (0, 46), (90, 40)], lw=4, cor=esc, alpha=0.6, seed=seed + 9, amp=0.3)
    _brilho(ctx, -60, -34, 26, 4, 0.5, -0.1)
    return {"corpo": (-136, -54, 136, 52)}


def desenha_fone(ctx, st, t, pal, seed):
    """Fone de ouvido com fio enrolado (`cor`, `fio`: comprimento do fio solto). Em cima de uma superfície. Base em y +24."""
    cor = hexc(st.get("cor", "#2B2440"))
    traco(ctx, [(-50, -6), (-50, -52), (-20, -76), (20, -76), (50, -52), (50, -6)], lw=14, cor=hexc("#C8CDD8"), seed=seed + 1, amp=0.2)
    traco(ctx, [(-50, -6), (-50, -52), (-20, -76), (20, -76), (50, -52), (50, -6)], lw=6, cor=cor, seed=seed + 2, amp=0.2)
    for sg in (-1, 1):
        forma(ctx, pts_elipse(sg * 52, 2, 22, 26, 14), cor, sombra=True, lw=5, seed=seed + 3 + sg, amp=0.3, sombra_off=(4, 5))
        forma(ctx, pts_elipse(sg * 52, 2, 12, 16, 12), hexc("#FF6B5A"), sombra=False, lw=3, seed=seed + 5 + sg, amp=0.2)
        _brilho(ctx, sg * 52 - 6, -8, 6, 10, 0.45, 0.2)
    fio = st.get("fio", 60)
    if fio > 5:
        traco(ctx, [(-70, 18), (-100, 22), (-124, 12), (-110, 4), (-136, 18), (-160, 22), (-150 - fio * 0.2, 22)], lw=4, cor=cor, seed=seed + 8, amp=0.3)
    return {"corpo": (-80, -86, 80, 28)}


def desenha_caixinha(ctx, st, t, pal, seed):
    """Caixa de som bluetooth cilíndrica com grade e ondinhas (`toca` 0 a 1). Base em y +70."""
    forma(ctx, pts_ret(-46, -70, 92, 140, 30), hexc("#2B2440"), seed=seed + 1, sombreado=0.1)
    forma(ctx, pts_ret(-36, -52, 72, 96, 22), hexc("#4A4272"), sombra=False, lw=3, seed=seed + 2, amp=0.2)
    for r in range(4):
        for c in range(3):
            ctx.arc(-20 + c * 20, -34 + r * 20, 3.2, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#B7AEE8")); ctx.fill()
    ctx.arc(0, 56, 5, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#38D1C6")); ctx.fill()
    _brilho(ctx, -34, -40, 5, 28, 0.3, 0.1)
    k = clamp(st.get("toca", 0.0))
    if k > 0.02:
        for j in range(3):
            u = ((t * 1.3 + j * 0.33) % 1.0)
            ctx.arc(0, -10, 60 + u * 60, -0.9, 0.9); ctx.set_source_rgba(1, 1, 1, 0.55 * (1 - u) * k); ctx.set_line_width(5); ctx.stroke()
            ctx.arc(0, -10, 60 + u * 60, math.pi - 0.9, math.pi + 0.9); ctx.stroke()
    return {"corpo": (-48, -72, 48, 72)}


def desenha_lp(ctx, st, t, pal, seed):
    """Disco de vinil saindo da capa de papel, em pé. `cor` da capa; `poeira` 0 a 1: capa velha (amarelada, manchas), teia de aranha e etiqueta 2014. Base em y +150."""
    cor = hexc(st.get("cor", "#2F6FE4")); p = clamp(st.get("poeira", 0.0))
    cor = mix(cor, hexc("#B49A6A"), 0.55 * p)
    forma(ctx, pts_elipse(46, -6, 118, 118, 28), hexc("#1B1530"), sombra=False, lw=5, seed=seed + 1, amp=0.4)
    for r in (96, 76, 56):
        ctx.arc(46, -6, r, 0, 2 * math.pi); ctx.set_source_rgba(0.5, 0.45, 0.7, 0.35); ctx.set_line_width(2.5); ctx.stroke()
    _bola(ctx, 46, -6, 34, hexc("#FFC21A"), lw=4, seed=seed + 2, brilho=0.4)
    forma(ctx, pts_ret(-120, -130, 240, 280, 6), cor, seed=seed + 3, sombreado=0.12, amp=0.5)
    _bola(ctx, -4, -40, 70, clareia(cor, 0.5), lw=4, seed=seed + 4, brilho=0)
    forma(ctx, [(-70, 110), (-4, -10), (62, 110)], escurece(cor, 0.35), sombra=False, lw=4, seed=seed + 5, amp=0.3)
    _bola(ctx, -4, -40, 26, hexc("#FFC21A"), lw=3, seed=seed + 6, brilho=0.3)
    if p > 0.02:
        for k in range(14):                                     # poeira: pintinhas cinza-claras e manchas
            a = k * 2.399; r = 40 + (k * 37 % 80)
            ctx.arc(-4 + math.cos(a) * r * 1.2, 10 + math.sin(a) * r * 0.9, 4 + k % 4, 0, 2 * math.pi); ctx.set_source_rgba(0.85, 0.84, 0.8, 0.55 * p); ctx.fill()
        ctx.rectangle(-120, 60, 240, 90); ctx.set_source_rgba(0.82, 0.8, 0.74, 0.30 * p); ctx.fill()
        cx, cy = -112, -122                                     # teia de aranha no canto
        for a in (0.1, 0.45, 0.8, 1.15, 1.5):
            traco(ctx, [(cx, cy), (cx + math.cos(a) * 110, cy + math.sin(a) * 110)], lw=2.5, cor=(0.95, 0.95, 0.98), alpha=0.9 * p, seed=seed + 10, amp=0.1)
        for r in (30, 56, 84):
            pts = [(cx + math.cos(a) * r, cy + math.sin(a) * r) for a in (0.1, 0.45, 0.8, 1.15, 1.5)]
            traco(ctx, pts, lw=2.5, cor=(0.95, 0.95, 0.98), alpha=0.9 * p, seed=seed + 11, amp=0.2)
        forma(ctx, pts_ret(-100, 96, 96, 38, 5), hexc("#FFF3DC"), sombra=False, lw=4, seed=seed + 12, amp=0.2)   # etiqueta
        texto(ctx, "2014", -52, 115, 30, cor=INK, contorno=None, sombra=False, max_w=84)
    _brilho(ctx, -96, -110, 6, 60, 0.28, 0.0)
    return {"corpo": (-122, -132, 166, 152)}


def desenha_notebook(ctx, st, t, pal, seed):
    """Notebook aberto de frente com a PLANILHA desenhada na tela (grade, barras; `linhas` 0 a 1 preenche). Base em y +28."""
    forma(ctx, [(-130, 28), (130, 28), (150, 4), (-150, 4)], hexc("#B7BDCC"), sombra=True, lw=5, seed=seed + 1, amp=0.3, sombra_off=(5, 6))
    forma(ctx, pts_ret(-120, -122, 240, 128, 8), hexc("#2B2440"), sombra=False, lw=5, seed=seed + 2, amp=0.3)
    ctx.rectangle(-108, -112, 216, 108); ctx.set_source_rgb(*hexc("#F4F6FA")); ctx.fill()
    for r in range(6):
        ctx.rectangle(-108, -112 + r * 18, 216, 1.6); ctx.set_source_rgba(0.45, 0.5, 0.6, 0.7); ctx.fill()
    for c in range(6):
        ctx.rectangle(-108 + c * 36, -112, 1.6, 108); ctx.set_source_rgba(0.45, 0.5, 0.6, 0.7); ctx.fill()
    ctx.rectangle(-108, -112, 216, 18); ctx.set_source_rgb(*hexc("#1F8A5B")); ctx.fill()
    k = clamp(st.get("linhas", 1.0))
    for r in range(1, 6):
        for c in range(6):
            if (r * 6 + c) / 36 <= k:
                ctx.rectangle(-104 + c * 36, -110 + r * 18 + 6, 12 + (r * c) % 14, 5); ctx.set_source_rgba(0.2, 0.3, 0.5, 0.8); ctx.fill()
    forma(ctx, pts_ret(-124, -34, 248, 10, 4), hexc("#9AA3B5"), sombra=False, lw=0, seed=seed + 3, amp=0.1)
    _brilho(ctx, -80, 14, 70, 3, 0.5, 0.0)
    return {"corpo": (-150, -124, 150, 30)}


def desenha_brinquedos(ctx, st, t, pal, seed):
    """Brinquedos espalhados no tapete: cubos coloridos (sem letras), bola e carrinho. Base em y +40."""
    for k, (x, y, c) in enumerate(((-130, 6, "#E8452C"), (-62, 14, "#2F6FE4"), (6, 2, "#FFC21A"))):
        cor = hexc(c)
        forma(ctx, pts_ret(x - 28, y - 56, 56, 56, 6), cor, sombra=True, lw=4, seed=seed + k, amp=0.3, sombreado=0.1, sombra_off=(4, 5))
        forma(ctx, [(x - 28, y - 56), (x - 14, y - 70), (x + 42, y - 70), (x + 28, y - 56)], clareia(cor, 0.35), sombra=False, lw=3, seed=seed + 5 + k, amp=0.2)
        _brilho(ctx, x - 14, y - 40, 4, 12, 0.5, 0.0)
    _bola(ctx, 80, -10, 34, hexc("#FF5A9E"), lw=4, seed=seed + 9, brilho=0.6)
    traco(ctx, [(52, -12), (80, -34), (108, -12)], lw=3, cor=(1, 1, 1), alpha=0.7, seed=seed + 10, amp=0.2)
    forma(ctx, [(120, 14), (200, 14), (196, -14), (176, -30), (146, -30), (132, -14), (120, -8)], hexc("#38D1C6"), sombra=False, lw=4, seed=seed + 11, amp=0.2, sombreado=0.12)
    for xr in (140, 184):
        _bola(ctx, xr, 18, 12, hexc("#2B2440"), lw=3, seed=seed + 12, brilho=0)
    return {"corpo": (-160, -72, 214, 32)}


def desenha_tv_sala(ctx, st, t, pal, seed):
    """TV de parede 16:9 (origem no centro, 300x190). `modo`: capas (mosaico infinito de capas de álbum rolando, `vel`) | azul (brilho azul parado). `u` 0 a 1 liga."""
    w, h = 300, 190
    forma(ctx, pts_ret(-w / 2 - 12, -h / 2 - 12, w + 24, h + 24, 10), hexc("#16122B"), seed=seed + 1, sombreado=0.05)
    ctx.save(); ctx.rectangle(-w / 2, -h / 2, w, h); ctx.clip()
    g = cairo.LinearGradient(0, -h / 2, 0, h / 2); g.add_color_stop_rgb(0, 0.10, 0.2, 0.55); g.add_color_stop_rgb(1, 0.03, 0.06, 0.25)
    ctx.set_source(g); ctx.paint()
    if st.get("modo", "capas") == "capas":
        vel = st.get("vel", 70.0); cw = 62; gap = 8
        off = (t * vel) % (cw + gap)
        for r in range(-1, 4):
            for c in range(7):
                _capa_mini(ctx, -w / 2 + c * (cw + gap) - 4, -h / 2 + r * (cw + gap) - off + 6, cw, (r * 3 + c * 5 + int((t * vel) // (cw + gap)) * 3) % 9, seed + r * 9 + c)
    ctx.restore()
    ctx.save(); ctx.rectangle(-w / 2, -h / 2, w, h); ctx.clip()
    ctx.move_to(-w / 2, -h / 2); ctx.line_to(-w / 2 + 110, -h / 2); ctx.line_to(-w / 2 + 30, h / 2); ctx.line_to(-w / 2, h / 2); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.10); ctx.fill(); ctx.restore()
    traco(ctx, [(-40, h / 2 + 14), (40, h / 2 + 14)], lw=8, cor=hexc("#16122B"), seed=seed + 3, amp=0.1)
    return {"corpo": (-w / 2 - 12, -h / 2 - 12, w / 2 + 12, h / 2 + 12)}


def desenha_vizinhos(ctx, st, t, pal, seed):
    """3 janelas acesas do prédio em frente, cada uma com uma pessoa de celular na mão e a CAPA velha (ano 2009, 2012, 2016). `u` 0 a 3 acende uma a uma. Origem = centro do conjunto (larguras 3 x 150)."""
    u = clamp(st.get("u", 3.0), 0, 3)
    anos = ("2009", "2012", "2016"); cap = ("#E8452C", "#2F6FE4", "#3DAA3A"); pele = ("#F2B98E", "#D99A70", "#E8B58A")
    for k in range(3):
        a = clamp(u - k); x = (k - 1) * 170
        s = 0.55 + 0.45 * ease_in_out(a)
        ctx.save(); ctx.translate(x, 0); ctx.scale(s, s); ctx.save()
        forma(ctx, pts_ret(-72, -92, 144, 184, 8), hexc("#2B2766"), seed=seed + k, sombreado=0.05)
        if a > 0.05:
            ctx.rectangle(-62, -82, 124, 164); ctx.set_source_rgba(1.0, 0.85, 0.5, 0.9 * a); ctx.fill()
            _bola(ctx, -8, 8, 24, hexc(pele[k]), lw=3, seed=seed + 5 + k, brilho=0)
            forma(ctx, [(-42, 82), (-36, 40), (-8, 30), (20, 40), (26, 82)], hexc(("#3F8F5A", "#E0653A", "#8E4FD6")[k]), sombra=False, lw=3, seed=seed + 9 + k, amp=0.2)
            forma(ctx, pts_ret(14, 14, 36, 54, 5), hexc(cap[k]), sombra=False, lw=3, seed=seed + 12 + k, amp=0.2)
            ctx.rectangle(20, 22, 24, 22); ctx.set_source_rgba(0.95, 0.9, 0.8, 0.9); ctx.fill()
            texto(ctx, anos[k], 0, -62, 34, cor=INK, contorno=None, sombra=False, max_w=100)
        ctx.restore(); ctx.restore()
    return {"corpo": (-250, -95, 250, 95)}


def desenha_grade_gente(ctx, st, t, pal, seed):
    """Grade de 10 bonequinhos (5 x 2); `acesos` 0 a 10 liga os fones (amarelo); ao acender o 6º aparece o cadeado. Origem = centro."""
    n = st.get("acesos", 0.0)
    forma(ctx, pts_ret(-310, -125, 620, 290, 26), hexc("#1B1740"), sombra=False, lw=5, seed=seed + 90, amp=0.3, sombreado=0.0)   # painel atrás (a grade lê sobre a prateleira e a TV)
    for i in range(10):
        r, c = divmod(i, 5); x = (c - 2) * 112; y = (r - 0.5) * 150
        on = clamp(n - i)
        cor = mix(hexc("#8A7FB0"), hexc("#FFC21A"), on)
        _bola(ctx, x, y - 22, 20, cor, lw=4, seed=seed + i, brilho=0.4)
        forma(ctx, [(x - 26, y + 40), (x - 20, y + 2), (x + 20, y + 2), (x + 26, y + 40)], cor, sombra=False, lw=4, seed=seed + 20 + i, amp=0.3, sombreado=0.1)
        if on > 0.3:
            traco(ctx, [(x - 24, y - 24), (x - 24, y - 48), (x, y - 56), (x + 24, y - 48), (x + 24, y - 24)], lw=5, cor=INK, seed=seed + 40 + i, amp=0.2)
            for sg in (-1, 1):
                forma(ctx, pts_elipse(x + sg * 24, y - 22, 7, 10, 10), hexc("#FF6B5A"), sombra=False, lw=3, seed=seed + 60 + i, amp=0.1)
    if n >= 5.5:
        kk = clamp(n - 5.5, 0, 1)
        forma(ctx, pts_ret(-22, 112, 44, 34, 6), hexc("#C8CDD8"), sombra=False, lw=4, seed=seed + 80, amp=0.2)
        ctx.arc(0, 110, 14, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(0, 130, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    return {"corpo": (-300, -120, 300, 150)}


def desenha_lembranca(ctx, st, t, pal, seed):
    """Balão de lembrança com dois adolescentes no pátio da escola dividindo um fone de fio (`u` 0 a 1 enche). Origem = centro (300x240)."""
    u = clamp(st.get("u", 1.0))
    ctx.save(); ctx.scale(0.4 + 0.6 * ease_in_out(u), 0.4 + 0.6 * ease_in_out(u))
    forma(ctx, pts_elipse(0, 0, 160, 120, 30), hexc("#FFF3DC"), seed=seed + 1, sombreado=0.05)
    ctx.save(); ctx.arc(0, 0, 146, 0, 2 * math.pi)
    ctx.restore()
    ctx.save(); ctx.new_path(); ctx.save(); ctx.translate(0, 0); ctx.scale(1, 0.78); ctx.arc(0, 0, 146, 0, 2 * math.pi); ctx.restore(); ctx.clip()
    g = cairo.LinearGradient(0, -110, 0, 110); g.add_color_stop_rgb(0, *hexc("#7CC8FF")); g.add_color_stop_rgb(1, *hexc("#D2F0FF"))
    ctx.set_source(g); ctx.paint()
    forma(ctx, pts_ret(-150, 50, 300, 80, 2), hexc("#6BBF6A"), sombra=False, lw=3, seed=seed + 2, amp=0.2)
    forma(ctx, pts_ret(-150, -10, 120, 70, 2), hexc("#E8B63A"), sombra=False, lw=3, seed=seed + 3, amp=0.2)
    for j in range(3):
        ctx.rectangle(-132 + j * 36, 6, 22, 26); ctx.set_source_rgb(*hexc("#7CC8FF")); ctx.fill()
    for k, (x, cc, cb) in enumerate(((-34, "#F2B98E", "#E8452C"), (40, "#D99A70", "#2F6FE4"))):
        _bola(ctx, x, 6, 22, hexc(cc), lw=4, seed=seed + 5 + k, brilho=0)
        forma(ctx, [(x - 28, 100), (x - 22, 36), (x + 22, 36), (x + 28, 100)], hexc(cb), sombra=False, lw=4, seed=seed + 8 + k, amp=0.3)
    traco(ctx, [(-34 + 16, 12), (0, 56), (40 - 16, 12)], lw=3, cor=INK, seed=seed + 12, amp=0.3)
    ctx.restore()
    forma(ctx, pts_elipse(-24, 128, 14, 10, 8), hexc("#FFF3DC"), sombra=False, lw=4, seed=seed + 13, amp=0.2)
    forma(ctx, pts_elipse(-40, 150, 8, 6, 8), hexc("#FFF3DC"), sombra=False, lw=3, seed=seed + 14, amp=0.2)
    ctx.restore()
    return {"corpo": (-166, -124, 166, 160)}


DESENHOS_SALA_SOFA = {"almofada": desenha_almofada, "fone": desenha_fone, "caixinha": desenha_caixinha, "lp": desenha_lp, "notebook": desenha_notebook, "brinquedos": desenha_brinquedos,
                      "tv_sala": desenha_tv_sala, "vizinhos": desenha_vizinhos, "grade_gente": desenha_grade_gente, "lembranca": desenha_lembranca}


# ============================================================ telas do celular (estende cozinha_m.tela)
def _tela_retro(ctx, st, t, w, h, seed, sx0, sy0, sw, sh):
    g = cairo.LinearGradient(0, sy0, 0, sy0 + sh); g.add_color_stop_rgb(0, 0.22, 0.12, 0.45); g.add_color_stop_rgb(1, 0.08, 0.05, 0.2)
    ctx.set_source(g); ctx.paint()
    cx, cy, cw = 0, sy0 + sh * 0.40, sw * 0.80
    forma(ctx, pts_ret(cx - cw / 2, cy - cw / 2, cw, cw, 4), hexc("#B49A6A"), sombra=False, lw=2.5, seed=seed + 1, amp=0.2)
    _bola(ctx, cx, cy, cw * 0.30, hexc("#E8D9A8"), lw=2, seed=seed + 2, brilho=0)
    _bola(ctx, cx, cy, cw * 0.09, hexc("#FFC21A"), lw=2, seed=seed + 3, brilho=0)
    for k in range(7):
        a = k * 2.399; r = 4 + (k * 13 % 30)
        ctx.arc(cx + math.cos(a) * r * 1.7, cy + math.sin(a) * r * 1.4, 2 + k % 2, 0, 2 * math.pi); ctx.set_source_rgba(0.9, 0.9, 0.86, 0.7); ctx.fill()
    for a in (0.15, 0.6, 1.05, 1.5):
        traco(ctx, [(cx - cw / 2, cy - cw / 2), (cx - cw / 2 + math.cos(a) * cw * 0.5, cy - cw / 2 + math.sin(a) * cw * 0.5)], lw=1.4, cor=(0.97, 0.97, 1), alpha=0.9, seed=seed + 5, amp=0.1)
    forma(ctx, pts_ret(cx - cw * 0.5, cy + cw * 0.26, cw * 0.42, 14, 2), hexc("#FFF3DC"), sombra=False, lw=1.5, seed=seed + 6, amp=0.1)
    texto(ctx, "2014", cx - cw * 0.29, cy + cw * 0.26 + 7, 11, cor=INK, contorno=None, sombra=False, max_w=cw * 0.4)
    texto(ctx, "#1", 0, sy0 + 20, 22, cor=hexc("#FFC21A"), contorno=None, sombra=False)
    for k in range(5):     # barrinhas de áudio
        ctx.rectangle(-sw * 0.3 + k * sw * 0.15, sy0 + sh - 18 - (6 + (k * 7) % 11) * (0.6 + 0.4 * math.sin(t * 6 + k)), sw * 0.08, (6 + (k * 7) % 11) * (0.6 + 0.4 * math.sin(t * 6 + k)))
        ctx.set_source_rgb(*hexc("#38D1C6")); ctx.fill()


def _tela_regua(ctx, st, t, w, h, seed, sx0, sy0, sw, sh):
    g = cairo.LinearGradient(0, sy0, 0, sy0 + sh); g.add_color_stop_rgb(0, 0.10, 0.2, 0.5); g.add_color_stop_rgb(1, 0.04, 0.06, 0.22)
    ctx.set_source(g); ctx.paint()
    p = clamp(st.get("ponteiro", 1.0))
    x0, x1, y = sx0 + 8, sx0 + sw - 8, sy0 + sh * 0.58
    ctx.rectangle(x0, y - 7, x1 - x0, 14); ctx.set_source_rgb(*hexc("#252248")); ctx.fill()
    ctx.rectangle(x0, y - 7, (x1 - x0) * p * (30.5 - 15) / 35 / (30.5 - 15) * 35, 14) if False else None
    for age in range(15, 51, 5):
        xx = x0 + (x1 - x0) * (age - 15) / 35
        ctx.rectangle(xx - 1, y - 14, 2, 10); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
        if age in (15, 30, 50):
            texto(ctx, str(age), min(max(xx, x0 + 10), x1 - 10), y + 22, 15, cor=BRANCO, contorno=None, sombra=False)
    age_p = 15 + (30.5 - 15) * p
    xp = x0 + (x1 - x0) * (age_p - 15) / 35
    ctx.rectangle(x0, y - 7, xp - x0, 14); ctx.set_source_rgb(*hexc("#FFC21A")); ctx.fill()
    forma(ctx, [(xp - 9, y - 36), (xp + 9, y - 36), (xp, y - 14)], hexc("#FF5A6E"), sombra=False, lw=2, seed=seed + 1, amp=0.1)
    if p >= 0.995:
        texto(ctx, "30,5", 0, sy0 + sh * 0.25, 38, cor=hexc("#FFC21A"), contorno=None, sombra=False)


def _tela_amigo(ctx, st, t, w, h, seed, sx0, sy0, sw, sh):
    ctx.set_source_rgb(*hexc("#0F2A24")); ctx.paint()
    ctx.rectangle(sx0, sy0, sw, 26); ctx.set_source_rgb(*hexc("#1F8A5B")); ctx.fill()
    _CM._rosto(ctx, sx0 + 14, sy0 + 13, 8, "#F2B98E", "#4A2C1A", True, seed + 1, lw=1.5)
    texto(ctx, "AMIGO DA ESCOLA", sx0 + 28, sy0 + 13, 9, cor=BRANCO, contorno=None, sombra=False, ancora="l", max_w=sw - 34)
    _CM._caixa(ctx, -sw / 2 + 6, -8, sw - 12, 60, "#DCF8C6", 8, 2, seed + 4)
    forma(ctx, pts_ret(-sw / 2 + 12, -2, sw - 24, 36, 5), hexc("#2A2342"), sombra=False, lw=2, seed=seed + 5, amp=0.1)
    forma(ctx, [(-8, 6), (10, 16), (-8, 26)], BRANCO, sombra=False, lw=2, seed=seed + 6, amp=0.1)
    env = clamp(st.get("envio", 1.0))
    ctx.rectangle(-sw / 2 + 12, 40, (sw - 24) * env, 5); ctx.set_source_rgb(*hexc("#FFC21A")); ctx.fill()


_tela_orig = _CM.tela


def tela_estendida(ctx, st, t, w, h, seed):
    modo = st.get("tela")
    f = {"retro": _tela_retro, "regua": _tela_regua, "amigo": _tela_amigo}.get(modo)
    if not f:
        return _tela_orig(ctx, st, t, w, h, seed)
    sx0, sy0, sw, sh = -w / 2 + 6, -h / 2 + 9, w - 12, h - 18
    ctx.save(); ctx.rectangle(sx0, sy0, sw, sh); ctx.clip()
    f(ctx, st, t, w, h, seed, sx0, sy0, sw, sh)
    ctx.restore()


def registra(C2):
    C2.CENARIOS["sala_sofa"] = dict(fundo=fundo_sala_sofa, frente=frente_sala_sofa, luz="dia", ancoras=ANCORAS_SALA_SOFA)
    C2.ASSENTOS["sala_sofa"] = {"sofa_assento"}
    C2.HALOS["sala_sofa"] = []
    _CM.tela = tela_estendida
