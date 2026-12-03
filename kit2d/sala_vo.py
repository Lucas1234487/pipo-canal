"""Sala de vó (ep022, 01/12/2026): cenário `sala_vo` + objetos desenhados (forma + 2 tons + brilho), nunca blocos com texto.
Cenário: parede com papel florido, porta aberta à esquerda, chão de tábuas em perspectiva, tapete de crochê; FRENTE = mesa de centro com toalhinha de crochê
(primeiro plano que tapa o chão). Opções da cena: `sepia` (0 a 1, tinge tudo de lembrança), `frente` (false tira a mesa), `luz`.
Objetos (origem no centro; BASE = y local do apoio no chão, usado pela sombra de contato): poltrona (`parte`: tudo/fundo/frente), trico (agulhas + peça),
novelo, bolo (toalhinha de crochê), estante (livros velhos; `solta` 0 a 1 puxa um livro), armario (porta aberta; `naftalina` 1 a 0 encolhe), relogio_parede
(`giro` voltas/s, negativo = para trás), fitas_cheiro (`vetor`, `icones`, `u`), medidor_nariz (`valor` 0 a 100), balao_cerebro (`sino` 0 a 1, `mute`), guiche,
sentido (olho/ouvido/mao, `senha`), fava_baunilha, bolinha_naftalina, pantufa, plaquinha (`texto`), onda_vento.
Cada desenho recebe (ctx, st, t, pal, seed) e devolve {"corpo": caixa}."""
import math
import cairo
from estilo import (MISTO, W, H, INK, BRANCO, AMARELO, VERMELHO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret, clamp, ease_in_out)
from escrivaninha import _poly, _brilho

# y local do apoio no chão e meia-largura da sombra de contato (registrado em render2d.BASE_SOMBRA)
BASE_SOMBRA = {"poltrona": (232, 250), "estante": (392, 190), "armario": (402, 215), "novelo": (62, 70), "bolo": (46, 150), "pantufa": (36, 90),
               "plaquinha": (96, 50), "sentido": (126, 80), "guiche": (150, 300), "bolinha_naftalina": (30, 36)}
CHAO_Y = 1330            # onde a parede encontra o chão
MAD, MAD_E, MAD_C = hexc("#B8743F"), hexc("#8A4B2A"), hexc("#D9A066")
if MISTO:   # misto: móveis em teal chapado (estante, armário, relógio), fundo da estante marinho, livros nas cores da paleta
    MAD, MAD_E, MAD_C = hexc("#2A9D8F"), hexc("#238579"), hexc("#9ED8CE")
FUNDO_ESTANTE = hexc("#26355C") if MISTO else hexc("#5A3320")
# misto: poltrona coral, armário marinho (interior mais escuro, porta em marinho claro)
POLTRONA_COR = "#F05D4E" if MISTO else "#B5523B"
ARM, ARM_DENTRO, ARM_PORTA, ARM_PAINEL = ((hexc("#26355C"), hexc("#1E2A4A"), hexc("#31426F"), hexc("#3B4D80")) if MISTO
                                         else (hexc("#8A4B2A"), hexc("#2C1B16"), hexc("#A8693B"), hexc("#B97C42")))
CRU = hexc("#FFF3DC")    # crochê


def _ell(ctx, cx, cy, rx, ry, cor, lw=6, seed=1, sombra=False):
    forma(ctx, pts_elipse(cx, cy, rx, ry, 22), cor, sombra=sombra, lw=lw, seed=seed, amp=0.5)


def _bola(ctx, cx, cy, r, cor, lw=5, seed=1, brilho=0.55):
    forma(ctx, pts_elipse(cx, cy, r, r, 16), cor, sombra=False, lw=lw, seed=seed, amp=0.4, sombreado=0.12)
    if brilho:
        _brilho(ctx, cx - r * 0.3, cy - r * 0.35, r * 0.28, r * 0.14, brilho, -0.6)


def _crochet(ctx, cx, cy, rx, ry, seed=1, cor=CRU, lw=5, lobos=18):
    """Toalhinha de crochê: elipse de bordas em ondinhas, miolo com anéis e furinhos."""
    pts = []
    for i in range(lobos * 6):
        a = 2 * math.pi * i / (lobos * 6)
        k = 1 + 0.07 * abs(math.sin(a * lobos / 2))
        pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
    forma(ctx, pts, cor, sombra=False, lw=lw, seed=seed, amp=0.3, sombreado=0.06)
    for f, al in ((0.72, 0.45), (0.45, 0.45)):
        ctx.save(); ctx.translate(cx, cy); ctx.scale(rx * f, ry * f); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*escurece(cor, 0.35), al); ctx.set_line_width(3); ctx.stroke()
    for i in range(10):
        a = 2 * math.pi * i / 10
        ctx.save(); ctx.translate(cx + rx * 0.58 * math.cos(a), cy + ry * 0.58 * math.sin(a)); ctx.scale(rx * 0.07, ry * 0.07)
        ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgba(*escurece(cor, 0.4), 0.55); ctx.fill()


# ============================================================ cenário
def _papel_florido(ctx, S, bg, bg2):
    ctx.set_source_rgb(*bg); ctx.paint()
    for k in range(-1, 12):                      # listras suaves
        ctx.rectangle(k * 110 + 20, 0, 54, CHAO_Y)
    ctx.set_source_rgba(*bg2, 0.5); ctx.fill()
    fl = [hexc("#E8452C"), hexc("#FFF3DC")]
    for r in range(7):                           # florzinhas em xadrez
        for c in range(11):
            x = c * 110 + 75 + (55 if r % 2 else 0); y = 90 + r * 175
            if y > CHAO_Y - 70:
                continue
            for p in range(5):
                a = 2 * math.pi * p / 5
                ctx.arc(x + 9 * math.cos(a), y + 9 * math.sin(a), 6.5, 0, 2 * math.pi)
            ctx.set_source_rgba(*fl[(r + c) % 2], 0.38); ctx.fill()
            ctx.arc(x, y, 4, 0, 2 * math.pi); ctx.set_source_rgba(*AMARELO, 0.55); ctx.fill()


def fundo_sala_vo(ctx, S):
    import cenarios2 as C2
    bg, bg2, a1, a2, a3 = S.pal
    _papel_florido(ctx, S, bg, bg2)
    C2._rodape(ctx, S, CHAO_Y, bg)
    C2._chao_perspectiva(ctx, S, CHAO_Y, MAD_E)
    # tapete de crochê (apoiado no chão, em perspectiva)
    _ell(ctx, 500, 1560, 470, 120, hexc("#C9503A"), seed=S.seed + 5)
    _ell(ctx, 500, 1560, 390, 94, hexc("#F4D9A0"), lw=4, seed=S.seed + 6)
    _ell(ctx, 500, 1560, 300, 68, hexc("#2F7F9E"), lw=4, seed=S.seed + 7)
    _ell(ctx, 500, 1560, 200, 40, hexc("#F4D9A0"), lw=3, seed=S.seed + 8)
    # porta aberta à esquerda (luz do corredor)
    C2._porta_desenho(ctx, 150, CHAO_Y - C2.DH / 2, C2.DW, C2.DH, 0.0, MAD, hexc("#FFE7B0"), S.seed + 140)
    # quadros de família acima da porta
    for k, (x, y, w, h) in enumerate(((100, 330, 110, 140), (230, 360, 90, 110))):
        for dd, al in ((12, 0.14), (7, 0.12)):                                   # sombra leve de parede
            ctx.rectangle(x - w / 2 - 10 + dd, y - h / 2 - 10 + dd, w + 20, h + 20); ctx.set_source_rgba(0.2, 0.08, 0.0, al); ctx.fill()
        forma(ctx, pts_ret(x - w / 2 - 10, y - h / 2 - 10, w + 20, h + 20, 6), hexc("#8A4B2A"), seed=S.seed + 50 + k)
        forma(ctx, pts_ret(x - w / 2, y - h / 2, w, h, 4), hexc("#FFF0D0"), sombra=False, lw=3, seed=S.seed + 52 + k)
        _ell(ctx, x, y - h * 0.12, w * 0.2, w * 0.2, hexc("#E7B58B"), lw=3, seed=S.seed + 54 + k)
        forma(ctx, [(x - w * 0.34, y + h / 2 - 6), (x - w * 0.25, y + h * 0.1), (x + w * 0.25, y + h * 0.1), (x + w * 0.34, y + h / 2 - 6)],
              [hexc("#3C7D5A"), hexc("#B5523B")][k], sombra=False, lw=3, seed=S.seed + 56 + k)
    # sanca de luz do chão
    g = cairo.LinearGradient(0, CHAO_Y, 0, CHAO_Y + 160)
    g.add_color_stop_rgba(0, 0, 0, 0.1, 0.28); g.add_color_stop_rgba(1, 0, 0, 0.1, 0.0)
    ctx.rectangle(0, CHAO_Y, W, 160); ctx.set_source(g); ctx.fill()


def frente_sala_vo(ctx, S):
    """Primeiro plano: mesa de centro com toalhinha de crochê, tampo em perspectiva (tapa o chão e os pés de quem estiver atrás)."""
    tc = S.tc
    x0b, x1b, yb = 300, 900, 1625
    x0f, x1f, yf = 190, 1010, 1790
    esp = 54
    for xa in (x0f + 30, x1f - 30):                       # pernas torneadas
        _poly(ctx, [(xa - 34, yf + esp - 8), (xa + 34, yf + esp - 8), (xa + 22, H + 30), (xa - 22, H + 30)], tc(MAD_E), 6, (8, 6))
        _poly(ctx, [(xa - 34, yf + esp - 8), (xa - 14, yf + esp - 8), (xa - 8, H + 30), (xa - 22, H + 30)], tc(hexc("#A8683D")), 0)
    _poly(ctx, [(x0f, yf), (x1f, yf), (x1f, yf + esp), (x0f, yf + esp)], tc(hexc("#9C5A30")), 6, (0, 10))
    _poly(ctx, [(x0f, yf + esp - 14), (x1f, yf + esp - 14), (x1f, yf + esp), (x0f, yf + esp)], tc(hexc("#7C4424")), 0)
    _poly(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], tc(hexc("#C98A4B")), 6)
    ctx.save(); ctx.move_to(x0b, yb); ctx.line_to(x1b, yb); ctx.line_to(x1f, yf); ctx.line_to(x0f, yf); ctx.close_path(); ctx.clip()
    g = cairo.LinearGradient(0, yb, 0, yf)
    g.add_color_stop_rgba(0, 0.4, 0.2, 0.05, 0.30); g.add_color_stop_rgba(1, 1, 1, 0.9, 0.14)
    ctx.set_source(g); ctx.paint()
    ctx.restore()
    traco(ctx, [(x0f + 10, yf - 5), (x1f - 10, yf - 5)], lw=8, cor=(1, 1, 1), alpha=0.5, seed=S.seed + 13, amp=0.3)
    _crochet(ctx, 600, 1706, 270, 52, seed=S.seed + 60)   # toalhinha de crochê em cima do tampo
    if S.opts.get("sepia"):
        k = clamp(S.opts["sepia"])
        ctx.save(); ctx.set_operator(cairo.OPERATOR_MULTIPLY); ctx.set_source_rgba(1.0, 0.82, 0.55, 0.55 * k); ctx.paint(); ctx.restore()


ANCORAS_SALA_VO = {
    "porta": {"x": 150, "chao": CHAO_Y + 60, "escala": 0.8},
    "poltrona": {"x": 720, "assento": 1275, "escala": 0.8},
    "tapete": {"x": 440, "chao": 1500, "escala": 0.8},
    "mesa_centro": {"x": 600, "y": 1690},
}


# ============================================================ poltrona
def desenha_poltrona(ctx, st, t, pal, seed):
    """Poltrona de vó (terracota, pés de madeira). `parte`: tudo, fundo (encosto, atrás da vó) ou frente (assento e braços, na frente das pernas). Base em y +232."""
    cor = hexc(st.get("cor", POLTRONA_COR)); parte = st.get("parte", "tudo")
    esc, cl = escurece(cor, 0.22), clareia(cor, 0.22)
    if parte in ("tudo", "fundo"):
        forma(ctx, pts_ret(-176, -300, 352, 340, 80), esc, seed=seed + 1, sombreado=0.06)               # encosto
        forma(ctx, pts_ret(-148, -268, 296, 290, 66), cor, sombra=False, lw=5, seed=seed + 2, sombreado=0.1)
        if not MISTO:
            _brilho(ctx, -96, -200, 14, 70, 0.3, 0.1)
        _crochet(ctx, 0, -190, 70, 46, seed=seed + 3)                                                    # paninho de crochê no encosto
    if parte in ("tudo", "frente"):
        for sx in (-1, 1):                                                                               # pés
            forma(ctx, pts_ret(sx * 150 - 15, 150, 30, 82, 8), MAD_E, sombra=False, lw=5, seed=seed + 4 + sx, amp=0.4)
        forma(ctx, pts_ret(-190, 10, 380, 150, 46), cor, seed=seed + 6, sombreado=0.08)                  # assento
        forma(ctx, pts_ret(-160, 0, 320, 70, 32), cl, sombra=False, lw=5, seed=seed + 7, amp=0.4)       # almofada
        for sx in (-1, 1):                                                                               # braços
            forma(ctx, pts_ret(sx * 205 - 44, -96, 88, 250, 40), esc, seed=seed + 8 + sx, sombreado=0.06)
            forma(ctx, pts_ret(sx * 205 - 30, -88, 60, 60, 26), cl, sombra=False, lw=0, seed=seed + 10 + sx, amp=0.3)
        if not MISTO:
            _brilho(ctx, -205, -70, 12, 6, 0.5, 0.0)
    return {"corpo": (-250, -300, 250, 232)}


# ============================================================ tricô
def desenha_trico(ctx, st, t, pal, seed):
    """Agulhas de tricô clicando com uma peça listrada pendurada e o fio. Origem = ponto onde as agulhas se cruzam (colo). `ritmo` (cliques/s)."""
    r = st.get("ritmo", 2.2)
    sw = math.sin(t * r * 2 * math.pi) * 7
    cor = hexc(st.get("cor", "#E85A8F"))
    forma(ctx, [(-60, 6), (60, 6), (70, 120), (-70, 126)], cor, sombra=False, lw=5, seed=seed + 1, amp=0.8, sombreado=0.1)   # peça tricotada
    for k in range(5):
        traco(ctx, [(-56 + k * 28, 12), (-62 + k * 30, 118)], lw=4, cor=clareia(cor, 0.45), alpha=0.8, seed=seed + 5 + k, amp=0.5)
    for sg in (-1, 1):
        traco(ctx, [(sg * 150, -92 + sg * sw), (sg * 8, 6)], lw=8, cor=hexc("#6B4A32"), seed=seed + 20 + sg, amp=0.2)
        ctx.arc(sg * 150, -92 + sg * sw, 9, 0, 2 * math.pi); ctx.set_source_rgb(*AMARELO); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgb(*INK); ctx.stroke()
    traco(ctx, [(10, 8), (-40, 70), (-90, 100)], lw=4, cor=clareia(cor, 0.1), seed=seed + 30, amp=0.4)
    return {"corpo": (-160, -110, 160, 126)}


# ============================================================ novelo
def desenha_novelo(ctx, st, t, pal, seed):
    """Novelo de lã (`cor`, `rola`: ângulo em graus; `fio`: comprimento do fio solto, px). Base em y +62."""
    cor = hexc(st.get("cor", "#E85A8F")); rola = math.radians(st.get("rola", 0))
    fio = st.get("fio", 90)
    if fio > 5:
        traco(ctx, [(-50, 40), (-50 - fio * 0.35, 58), (-50 - fio * 0.7, 46), (-50 - fio, 60)], lw=5, cor=cor, seed=seed + 1, amp=0.5)
    _bola(ctx, 0, 0, 62, cor, seed=seed + 2)
    ctx.save(); ctx.rotate(rola)
    for k in range(-2, 3):
        ctx.arc(0, 0, 62, 0, 2 * math.pi); ctx.save(); ctx.clip()
        ctx.move_to(-70, k * 22 - 18); ctx.curve_to(-20, k * 22 + 10, 20, k * 22 - 30, 70, k * 22 + 4)
        ctx.set_line_width(4); ctx.set_source_rgba(*escurece(cor, 0.3), 0.7); ctx.stroke(); ctx.restore()
    ctx.restore()
    _bola(ctx, 0, 0, 62, cor, seed=seed + 3, brilho=0.5) if False else None
    _brilho(ctx, -22, -26, 16, 8, 0.5, -0.6)
    return {"corpo": (-62 - max(fio, 0), -62, 62, 66)}


# ============================================================ bolo de fubá na toalhinha
def desenha_bolo(ctx, st, t, pal, seed):
    """Bolo de fubá (pó de açúcar) num prato sobre toalhinha de crochê. `fatia` (true: uma fatia cortada saindo), `vapor`. Base em y +46."""
    _crochet(ctx, 0, 30, 170, 34, seed=seed + 1)
    forma(ctx, pts_elipse(0, 24, 128, 28, 20), hexc("#EFEFF5"), sombra=False, lw=5, seed=seed + 2, amp=0.4)                       # prato
    forma(ctx, [(-96, -52), (96, -52), (100, 14), (-100, 14)], hexc("#E8B63A"), sombra=False, lw=6, seed=seed + 3, amp=0.5, sombreado=0.16)  # corpo
    forma(ctx, pts_elipse(0, 14, 100, 22, 20), hexc("#D99C24"), sombra=False, lw=0, seed=seed + 4, amp=0.3)
    forma(ctx, pts_elipse(0, -52, 96, 24, 20), hexc("#F7DC7A"), sombra=False, lw=6, seed=seed + 5, amp=0.4)                     # topo
    for k in range(16):                                                                                                          # pó de açúcar
        a = k * 2.399
        ctx.arc(math.cos(a) * 70 * ((k % 5 + 1) / 5.5), -52 + math.sin(a) * 15 * ((k % 4 + 1) / 4.5), 3.2, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
    if st.get("fatia", True):
        forma(ctx, [(70, -50), (110, -58), (118, 6), (74, 16)], hexc("#F0C24A"), sombra=False, lw=5, seed=seed + 6, amp=0.4)
        forma(ctx, [(70, -50), (110, -58), (96, -66), (60, -58)], hexc("#F9E38C"), sombra=False, lw=4, seed=seed + 7, amp=0.3)
    _brilho(ctx, -56, -56, 24, 5, 0.55, -0.1)
    if st.get("vapor", True):
        for k in range(2):
            pts = [(-30 + k * 56 + math.sin(t * 2 + k + u * 4) * 8, -86 - u * 70) for u in (0, 0.33, 0.66, 1)]
            traco(ctx, pts, lw=6, cor=(1, 1, 1), alpha=0.5, seed=seed + 9 + k, amp=0.3)
    return {"corpo": (-176, -160, 176, 60)}


# ============================================================ estante de livros velhos
LIVROS = ["#C9A66B", "#A8693B", "#D8BE8A", "#8C5A3C", "#BFA15F", "#9A7B4F", "#CDB07A", "#B07D4A"]
if MISTO:
    LIVROS = ["#F5C033", "#F4EBDC", "#F05D4E", "#E3D6C0", "#DDA21F", "#F4EBDC", "#CF4638", "#FFD663"]


def desenha_estante(ctx, st, t, pal, seed):
    """Estante de madeira com livros velhos amarelados (lombada gasta). `solta` 0 a 1: um livro desliza para fora e abre. Base em y +392."""
    w, h = 320, 780
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 12), MAD_E, seed=seed + 1)
    forma(ctx, pts_ret(-w / 2 + 16, -h / 2 + 16, w - 32, h - 32, 6), FUNDO_ESTANTE, sombra=False, lw=5, seed=seed + 2, amp=0.3)
    for k in range(5):
        y0 = -h / 2 + 16 + k * (h - 32) / 5
        if k:
            forma(ctx, pts_ret(-w / 2 + 10, y0 - 7, w - 20, 16, 4), MAD, sombra=False, lw=5, seed=seed + 20 + k, amp=0.3)
        if k < 4 or True:
            x = -w / 2 + 24
            r = seed + k * 17
            bi = 0
            while x < w / 2 - 40:
                bw = 22 + (r * 7 + bi * 13) % 20
                bh = 108 + (r * 5 + bi * 11) % 38 - (0 if k % 2 else 12)
                if x + bw > w / 2 - 20:
                    break
                tomb = ((r + bi) % 7 == 3) and k % 2 == 0
                cor = hexc(LIVROS[(r + bi * 3) % len(LIVROS)])
                yb = y0 + (h - 32) / 5 - 14
                if not (st.get("solta", 0) > 0.02 and k == 2 and bi == 3):
                    if tomb:
                        forma(ctx, [(x, yb), (x + bw * 0.9, yb - bh * 0.18), (x + bw * 1.6, yb - bh * 0.22), (x + bw * 0.1, yb)], cor, sombra=False, lw=4, seed=seed + k * 9 + bi, amp=0.3)
                    else:
                        forma(ctx, pts_ret(x, yb - bh, bw, bh, 3), cor, sombra=False, lw=4, seed=seed + k * 9 + bi, amp=0.3, sombreado=0.12)
                        traco(ctx, [(x + 4, yb - bh * 0.8), (x + bw - 4, yb - bh * 0.8)], lw=3, cor=escurece(cor, 0.45), seed=seed + k + bi, amp=0.2)
                        traco(ctx, [(x + 4, yb - bh * 0.25), (x + bw - 4, yb - bh * 0.25)], lw=3, cor=escurece(cor, 0.45), seed=seed + k + bi + 1, amp=0.2)
                x += bw * (1.7 if tomb else 1.0) + 2; bi += 1
    s = clamp(st.get("solta", 0))
    if s > 0.02:   # livro puxado: apoiado na tábua, inclinado para fora, aberto, com sombra e farelo de papel caindo
        e = ease_in_out(s)
        ctx.save(); ctx.translate(-40, 76); ctx.scale(70, 9); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0.03, 0, 0.08, 0.38 * e); ctx.fill()
        ctx.save(); ctx.translate(-40 + 10 * e, 76); ctx.rotate(-0.30 * e); ctx.translate(0, -56)
        forma(ctx, pts_ret(-46, -56, 92, 112, 4), hexc("#9A7B4F"), sombra=False, lw=5, seed=seed + 70, amp=0.3)
        forma(ctx, [(-40, -50), (0, -44), (0, 50), (-40, 56)], hexc("#F0DDA8"), sombra=False, lw=3, seed=seed + 71, amp=0.3)
        forma(ctx, [(0, -44), (40, -50), (40, 56), (0, 50)], hexc("#E6CF92"), sombra=False, lw=3, seed=seed + 72, amp=0.3)
        for k in range(4):
            traco(ctx, [(-32, -30 + k * 22), (-8, -26 + k * 22)], lw=2.5, cor=hexc("#8A6B3A"), alpha=0.7, seed=seed + 73 + k, amp=0.3)
            traco(ctx, [(8, -26 + k * 22), (32, -30 + k * 22)], lw=2.5, cor=hexc("#8A6B3A"), alpha=0.7, seed=seed + 77 + k, amp=0.3)
        ctx.restore()
        for k in range(5):   # farelo de papel velho caindo do livro
            u = (t * 0.5 + k * 0.2) % 1.0
            fx = -30 + k * 18 + math.sin(u * 6 + k) * 10; fy = 40 + u * 34
            ctx.arc(fx, fy, 3.2, 0, 2 * math.pi); ctx.set_source_rgba(0.94, 0.86, 0.66, 0.9 * e * (1 - u)); ctx.fill()
    forma(ctx, pts_ret(-w / 2 - 8, -h / 2 - 12, w + 16, 22, 8), MAD, sombra=False, lw=6, seed=seed + 90, amp=0.3)   # tampo
    _brilho(ctx, -w / 2 + 30, -h / 2 - 2, 60, 4, 0.5, 0.0)
    return {"corpo": (-w / 2, -h / 2 - 12, w / 2, h / 2)}


# ============================================================ armário com naftalina
def desenha_armario(ctx, st, t, pal, seed):
    """Guarda-roupa de madeira com a porta ABERTA: roupas penduradas e bolinhas de naftalina na prateleira. `naftalina` 1 a 0 (encolhem virando fumaça direto). Base em y +402."""
    w, h = 360, 800
    nf = clamp(st.get("naftalina", 1.0))
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 14), ARM, seed=seed + 1)
    forma(ctx, pts_ret(-w / 2 + 22, -h / 2 + 22, w - 44, h - 44, 8), ARM_DENTRO, sombra=False, lw=5, seed=seed + 2, amp=0.3)   # interior escuro
    sh = -h / 2 + 22 + 190
    forma(ctx, pts_ret(-w / 2 + 22, sh, w - 44, 16, 4), MAD, sombra=False, lw=5, seed=seed + 3, amp=0.3)                               # prateleira
    traco(ctx, [(-w / 2 + 26, sh + 150), (w / 2 - 26, sh + 150)], lw=7, cor=hexc("#C8CDD8"), seed=seed + 4, amp=0.2)                    # cabideiro
    cores = ["#2F6FE4", "#E8452C", "#3DAA3A", "#2B3A67", "#8E4FD6"]
    for k in range(5):                                                                                                                  # roupas em cabides, balançando
        x = -w / 2 + 52 + k * 62 + math.sin(t * 1.5 + k) * 2.5
        y1 = sh + 164; cc = hexc(cores[k]); cd = escurece(cc, 0.3)
        traco(ctx, [(x, sh + 150), (x, y1 - 4), (x + 7, y1 - 10), (x + 4, y1 - 18)], lw=4, seed=seed + 40 + k, amp=0.1)                  # gancho
        traco(ctx, [(x - 28, y1 + 22), (x, y1 + 2), (x + 28, y1 + 22)], lw=5, cor=hexc("#C8CDD8"), seed=seed + 45 + k, amp=0.1)       # cabide
        if k in (0, 4):     # camisa de manga curta com gola e botões
            forma(ctx, [(x - 9, y1 + 8), (x + 9, y1 + 8), (x + 29, y1 + 20), (x + 36, y1 + 50), (x + 24, y1 + 56), (x + 20, y1 + 40), (x + 20, y1 + 140),
                        (x - 20, y1 + 140), (x - 20, y1 + 40), (x - 24, y1 + 56), (x - 36, y1 + 50), (x - 29, y1 + 20)], cc, sombra=False, lw=4, seed=seed + 10 + k, amp=0.4, sombreado=0.14)
            forma(ctx, [(x - 11, y1 + 8), (x, y1 + 26), (x + 11, y1 + 8), (x + 5, y1 + 4), (x, y1 + 12), (x - 5, y1 + 4)], hexc("#FFF3DC"), sombra=False, lw=3, seed=seed + 20 + k, amp=0.2)
            for b in range(4):
                ctx.arc(x, y1 + 40 + b * 24, 3, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFF3DC")); ctx.fill()
        elif k in (1, 3):   # vestido (k=1) e casaco comprido (k=3)
            if k == 1:
                forma(ctx, [(x - 9, y1 + 8), (x + 9, y1 + 8), (x + 22, y1 + 22), (x + 16, y1 + 60), (x + 34, y1 + 175), (x - 34, y1 + 175), (x - 16, y1 + 60), (x - 22, y1 + 22)],
                      cc, sombra=False, lw=4, seed=seed + 10 + k, amp=0.4, sombreado=0.14)
                traco(ctx, [(x - 16, y1 + 60), (x + 16, y1 + 60)], lw=5, cor=cd, seed=seed + 30 + k, amp=0.2)
                for b in range(3):
                    traco(ctx, [(x - 20 + b * 20, y1 + 70), (x - 24 + b * 24, y1 + 170)], lw=3, cor=cd, alpha=0.7, seed=seed + 33 + b, amp=0.3)
            else:
                forma(ctx, [(x - 10, y1 + 8), (x + 10, y1 + 8), (x + 30, y1 + 20), (x + 36, y1 + 120), (x + 24, y1 + 124), (x + 24, y1 + 205),
                            (x - 24, y1 + 205), (x - 24, y1 + 124), (x - 36, y1 + 120), (x - 30, y1 + 20)], cc, sombra=False, lw=4, seed=seed + 10 + k, amp=0.4, sombreado=0.14)
                traco(ctx, [(x - 10, y1 + 8), (x, y1 + 60), (x + 10, y1 + 8)], lw=4, cor=cd, seed=seed + 31, amp=0.2)
                traco(ctx, [(x, y1 + 60), (x, y1 + 205)], lw=3, cor=cd, seed=seed + 32, amp=0.2)
                for b in range(3):
                    ctx.arc(x + 8, y1 + 80 + b * 32, 3.5, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#FFC21A")); ctx.fill()
        else:               # camisa de manga comprida pendurada de lado
            forma(ctx, [(x - 9, y1 + 8), (x + 9, y1 + 8), (x + 29, y1 + 20), (x + 34, y1 + 120), (x + 24, y1 + 124), (x + 20, y1 + 50), (x + 20, y1 + 150),
                        (x - 20, y1 + 150), (x - 20, y1 + 50), (x - 24, y1 + 124), (x - 34, y1 + 120), (x - 29, y1 + 20)], cc, sombra=False, lw=4, seed=seed + 10 + k, amp=0.4, sombreado=0.14)
            forma(ctx, [(x - 11, y1 + 8), (x, y1 + 26), (x + 11, y1 + 8), (x + 5, y1 + 4), (x, y1 + 12), (x - 5, y1 + 4)], hexc("#FFF3DC"), sombra=False, lw=3, seed=seed + 20 + k, amp=0.2)
    # naftalina: pratinho sobre a prateleira, com sombra de contato (prato e bolinhas)
    ctx.save(); ctx.translate(-28, sh + 2); ctx.scale(112, 9)
    ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgba(0.03, 0, 0.08, 0.40); ctx.fill()
    forma(ctx, pts_elipse(-28, sh - 6, 100, 10, 16), hexc("#BFD9F2"), sombra=False, lw=4, seed=seed + 58, amp=0.3)
    for k, bx in enumerate((-80, -40, 0, 36)):
        r = 20 * (0.15 + 0.85 * nf)
        if r > 3:
            ctx.save(); ctx.translate(bx, sh - 6); ctx.scale(r * 1.05, r * 0.28); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(0.03, 0, 0.08, 0.35); ctx.fill()
            _bola(ctx, bx, sh - 6 - r, r, hexc("#F4F6FA"), lw=4, seed=seed + 60 + k, brilho=0.7)
    if nf < 0.97:   # fumaça subindo direto das bolinhas (sem poça)
        for k, bx in enumerate((-80, -40, 0, 36)):
            for j in range(3):
                u = ((t * 0.6 + k * 0.23 + j * 0.33) % 1.0)
                ctx.arc(bx + math.sin(u * 7 + k) * 14, sh - 30 - u * 120, 9 + u * 18, 0, 2 * math.pi)
                ctx.set_source_rgba(0.93, 0.95, 1.0, 0.5 * (1 - u) * (1 - nf)); ctx.fill()
    # porta aberta (painel em perspectiva, dobradiça à esquerda)
    pts = [(-w / 2 - 6, -h / 2 + 4), (-w / 2 - 128, -h / 2 + 52), (-w / 2 - 128, h / 2 - 40), (-w / 2 - 6, h / 2 - 4)]
    _poly(ctx, pts, ARM_PORTA, 7, (10, 8))
    _poly(ctx, [(-w / 2 - 28, -h / 2 + 100), (-w / 2 - 104, -h / 2 + 130), (-w / 2 - 104, -h / 2 + 330), (-w / 2 - 28, -h / 2 + 330)], ARM_PAINEL, 4)
    ctx.arc(-w / 2 - 112, 0, 9, 0, 2 * math.pi); ctx.set_source_rgb(*AMARELO); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgb(*INK); ctx.stroke()
    forma(ctx, pts_ret(-w / 2 - 12, h / 2 - 8, w + 24, 14, 4), MAD_E, sombra=False, lw=5, seed=seed + 80, amp=0.3)
    return {"corpo": (-w / 2 - 130, -h / 2, w / 2, h / 2)}


# ============================================================ relógio de parede
def desenha_relogio_parede(ctx, st, t, pal, seed):
    """Relógio de parede de caixa de madeira com pêndulo. `giro` (voltas/s do ponteiro grande; negativo anda para trás), `hora0` (graus iniciais). Pendurado na parede."""
    r = 92
    forma(ctx, [(-70, 100), (70, 100), (70, 200), (-70, 200)], MAD_E, sombra=False, lw=6, seed=seed + 1, amp=0.4)                      # caixa do pêndulo
    ang = math.sin(t * 3.2) * 0.3
    ctx.save(); ctx.translate(0, 110); ctx.rotate(ang)
    traco(ctx, [(0, 0), (0, 70)], lw=5, cor=hexc("#C8CDD8"), amp=0.1)
    forma(ctx, pts_elipse(0, 76, 20, 20, 12), AMARELO, sombra=False, lw=5, seed=seed + 2, amp=0.3)
    ctx.restore()
    for sx_, sy_, al in (() if MISTO else ((14, 12, 0.16), (9, 8, 0.12))):                                                                   # sombra leve na parede
        ctx.move_to(-96 + sx_, -70 + sy_); ctx.line_to(sx_, -150 + sy_); ctx.line_to(96 + sx_, -70 + sy_); ctx.line_to(96 + sx_, 200 + sy_); ctx.line_to(-96 + sx_, 200 + sy_); ctx.close_path()
        ctx.set_source_rgba(0.2, 0.08, 0.0, al); ctx.fill()
    forma(ctx, [(-96, -70), (0, -150), (96, -70), (96, 100), (-96, 100)], MAD, seed=seed + 3, sombreado=0.08)                              # casinha
    _bola(ctx, 0, -10, r * 0.82, hexc("#FFF3DC"), lw=6, seed=seed + 4, brilho=0)
    for k in range(12):
        a = k * math.pi / 6
        traco(ctx, [(math.cos(a) * r * 0.62, -10 + math.sin(a) * r * 0.62), (math.cos(a) * r * 0.72, -10 + math.sin(a) * r * 0.72)], lw=4, seed=seed + 10 + k, amp=0.1)
    g = st.get("giro", 0.0); h0 = math.radians(st.get("hora0", -60))
    am = h0 + t * g * 2 * math.pi; ah = h0 / 1.0 + t * g * 2 * math.pi / 12
    for a, ln, lw in ((ah, 0.42, 8), (am, 0.62, 5)):
        traco(ctx, [(0, -10), (math.cos(a - math.pi / 2) * r * ln, -10 + math.sin(a - math.pi / 2) * r * ln)], lw=lw, seed=seed + 30, amp=0.1)
    ctx.arc(0, -10, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    _brilho(ctx, -30, -50, 16, 7, 0.5, -0.6)
    forma(ctx, pts_elipse(0, -150, 16, 12, 10), AMARELO, sombra=False, lw=4, seed=seed + 40, amp=0.2)
    return {"corpo": (-96, -160, 96, 200)}


# ============================================================ ícones e fitas de cheiro
def _icone(ctx, nome, x, y, s, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    forma(ctx, pts_elipse(0, 0, 46, 46, 18), BRANCO, sombra=False, lw=5, seed=7, amp=0.3)
    if nome == "livro":
        forma(ctx, [(-28, -22), (0, -16), (0, 26), (-28, 22)], hexc("#C9A66B"), sombra=False, lw=4, seed=1, amp=0.2)
        forma(ctx, [(0, -16), (28, -22), (28, 22), (0, 26)], hexc("#E6CF92"), sombra=False, lw=4, seed=2, amp=0.2)
    elif nome == "naftalina":
        _bola(ctx, 0, 0, 22, hexc("#F4F6FA"), lw=4, seed=3, brilho=0.8)
    elif nome == "bolo":
        forma(ctx, [(-26, -2), (26, -2), (26, 22), (-26, 22)], hexc("#E8B63A"), sombra=False, lw=4, seed=4, amp=0.2)
        forma(ctx, pts_elipse(0, -4, 26, 11, 12), hexc("#F7DC7A"), sombra=False, lw=4, seed=5, amp=0.2)
        ctx.arc(0, -22, 5, 0, 2 * math.pi); ctx.set_source_rgb(*VERMELHO); ctx.fill()
    elif nome == "baunilha":
        forma(ctx, [(-30, 22), (-4, -10), (26, -26), (28, -18), (2, 4), (-26, 28)], hexc("#5A3320"), sombra=False, lw=4, seed=6, amp=0.2)
        for k in range(5):
            ctx.arc(-4, 0, 1, 0, 0)
        ctx.arc(20, -22, 7, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_line_width(3); ctx.set_source_rgb(*INK); ctx.stroke()
    elif nome == "cafe":
        forma(ctx, [(-22, -10), (18, -10), (14, 22), (-18, 22)], hexc("#FFC21A"), sombra=False, lw=4, seed=8, amp=0.2)
        ctx.arc(24, 4, 9, -1.4, 1.4); ctx.set_line_width(5); ctx.set_source_rgb(*INK); ctx.stroke()
        traco(ctx, [(-8, -16), (-4, -28), (-10, -36)], lw=4, cor=(0.6, 0.6, 0.65), amp=0.2)
    elif nome == "coracao":
        ctx.move_to(0, 22); ctx.curve_to(-40, -6, -22, -34, 0, -12); ctx.curve_to(22, -34, 40, -6, 0, 22)
        ctx.set_source_rgb(*hexc("#E8352A")); ctx.fill_preserve(); ctx.set_line_width(4); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.restore()


FITA_CORES = ["#FF6B6B", "#FFC21A", "#38D1C6", "#8E4FD6", "#FF8A2A"]


def desenha_fitas_cheiro(ctx, st, t, pal, seed):
    """Onda de cheiro DESENHADA: fitas coloridas ondulando de (0,0) até `vetor` [dx, dy] (px), com `icones` pegando carona. `u` 0 a 1: quanto da fita já foi.
    `vento`: linhas de velocidade. `largura` (22)."""
    dx, dy = st.get("vetor", [-600, 0]); u = clamp(st.get("u", 1.0)); n = st.get("n", 4)
    L = math.hypot(dx, dy); ux, uy = dx / (L or 1), dy / (L or 1); nx, ny = -uy, ux
    ic = st.get("icones", ["livro", "naftalina", "bolo"])
    lw = st.get("largura", 22)
    for k in range(n):
        off = (k - (n - 1) / 2) * lw * 1.5
        pts = []
        for i in range(0, 25):
            s = i / 24 * u
            amp = 36 * math.sin(s * 9 - t * 7 + k * 1.3) * (0.4 + 0.6 * s)
            pts.append((dx * s + nx * (off + amp), dy * s + ny * (off + amp)))
        traco(ctx, pts, lw=lw + 8, cor=INK, alpha=1.0, seed=seed + k, amp=0.3)
        traco(ctx, pts, lw=lw, cor=hexc(FITA_CORES[k % 5]), seed=seed + 10 + k, amp=0.3)
        traco(ctx, [(p[0] + nx * -4, p[1] + ny * -4) for p in pts], lw=5, cor=(1, 1, 1), alpha=0.5, seed=seed + 20 + k, amp=0.3)
    for j, nome in enumerate(ic):                            # ícones viajando na onda
        s = ((t * 0.35 + j / max(1, len(ic))) % 1.0) * u
        amp = 36 * math.sin(s * 9 - t * 7) * (0.4 + 0.6 * s)
        _icone(ctx, nome, dx * s + nx * amp, dy * s + ny * amp, 0.62 + 0.18 * s, t)
    if st.get("vento", False):
        for k in range(5):
            sy = (k - 2) * 70
            traco(ctx, [(60 + nx * sy * 0.2, sy), (200 + nx * sy * 0.2, sy)], lw=6, cor=(1, 1, 1), alpha=0.65, seed=seed + 50 + k, amp=0.3)
    return {"corpo": (min(0, dx) - 40, min(0, dy) - 80, max(0, dx) + 40, max(0, dy) + 80)}


# ============================================================ medidor no nariz
def desenha_medidor_nariz(ctx, st, t, pal, seed):
    """Medidor de cheiro (meia-lua com ponteiro) com o percentual embaixo. `valor` 0 a 100 (anime com `muda`), `tam` (1 = ~190 px), `rabo` (true: ponta apontando para o nariz, embaixo)."""
    v = clamp(st.get("valor", 0) / 100.0)
    forma(ctx, pts_ret(-100, -84, 200, 170, 40), BRANCO, sombra=True, lw=6, seed=seed + 1, amp=0.5)
    if st.get("rabo", True):   # ponta apontando para o nariz; `rabo_ang` gira (graus, 0 = para baixo, 90 = para a esquerda, -90 = para a direita)
        ctx.save(); ctx.rotate(math.radians(st.get("rabo_ang", 0)))
        forma(ctx, [(-14, 80), (14, 80), (0, 124)], BRANCO, sombra=False, lw=6, seed=seed + 2, amp=0.2)
        traco(ctx, [(-8, 82), (8, 82)], lw=8, cor=BRANCO, amp=0)
        ctx.restore()
    cores = ["#3DAA3A", "#FFC21A", "#E8452C"]
    for i in range(3):
        a0 = math.pi + i * math.pi / 3; a1 = a0 + math.pi / 3
        ctx.new_path(); ctx.arc(0, 28, 62, a0, a1); ctx.set_line_width(20); ctx.set_source_rgb(*hexc(cores[i])); ctx.stroke()
    ctx.arc(0, 28, 72, math.pi, 2 * math.pi); ctx.set_line_width(5); ctx.set_source_rgb(*INK); ctx.stroke()
    a = math.pi + v * math.pi
    tr = 1 if v > 0.02 else 0
    jit = math.sin(t * 40) * 0.04 * (v > 0.6) * tr
    traco(ctx, [(0, 28), (math.cos(a + jit) * 58, 28 + math.sin(a + jit) * 58)], lw=7, seed=seed + 3, amp=0.1)
    ctx.arc(0, 28, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    texto(ctx, f"{int(round(v * 100))}%", 0, 62, 44, cor=BRANCO, max_w=150)
    return {"corpo": (-100, -84, 100, 120)}


# ============================================================ cérebro, guichê, sentidos
def _cerebro(ctx, cx, cy, s, seed, cor="#FF9EB5"):
    forma(ctx, pts_elipse(cx, cy, 150 * s, 110 * s, 22), hexc(cor), sombra=False, lw=6, seed=seed, amp=1.2, sombreado=0.1)
    ctx.save(); ctx.translate(cx, cy)
    for sg in (-1, 1):
        traco(ctx, [(sg * 20 * s, -96 * s), (sg * 60 * s, -50 * s), (sg * 30 * s, -10 * s), (sg * 80 * s, 30 * s)], lw=5, cor=escurece(hexc(cor), 0.35), seed=seed + 3 + sg, amp=0.6)
        traco(ctx, [(sg * 100 * s, -70 * s), (sg * 120 * s, -20 * s), (sg * 96 * s, 14 * s)], lw=5, cor=escurece(hexc(cor), 0.35), seed=seed + 5 + sg, amp=0.6)
    traco(ctx, [(0, -105 * s), (0, 100 * s)], lw=6, cor=escurece(hexc(cor), 0.4), seed=seed + 9, amp=0.4)
    ctx.restore()
    _brilho(ctx, cx - 70 * s, cy - 60 * s, 26 * s, 9 * s, 0.5, -0.5)


def desenha_balao_cerebro(ctx, st, t, pal, seed):
    """Balão de pensamento com um cérebro. `sino` 1 = sininho do cheiro balançando; `mute` 0 a 1: ele cai e apaga (o cérebro para de avisar). `fundo_balao`: só o balão (sem cérebro)."""
    w, h = st.get("largura", 560), st.get("altura", 460)
    forma(ctx, pts_elipse(0, 0, w / 2, h / 2, 26), BRANCO, seed=seed + 1)
    for k, (bx, by, br) in enumerate(((-w * 0.22, h * 0.56, 30), (-w * 0.3, h * 0.72, 20), (-w * 0.35, h * 0.84, 12))):
        forma(ctx, pts_elipse(bx, by, br, br, 12), BRANCO, sombra=False, lw=5, seed=seed + 2 + k, amp=0.2)
    if not st.get("fundo_balao"):
        _cerebro(ctx, 0, -10, 1.0 * min(w / 560, h / 460), seed + 10)
    m = clamp(st.get("mute", 0)); sino = st.get("sino", 0)
    if sino:
        cx = w * 0.2; cy = -h * 0.12 + ease_in_out(m) * h * 0.55
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.sin(t * 14) * 0.25 * (1 - m) + m * 0.6)
        cor = mix(hexc("#FFC21A"), hexc("#9AA3B5"), m)
        forma(ctx, [(-34, 30), (-26, -14), (0, -34), (26, -14), (34, 30)], cor, sombra=False, lw=5, seed=seed + 20, amp=0.4, sombreado=0.12)
        ctx.arc(0, 36, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        _brilho(ctx, -12, -8, 6, 12, 0.6, 0.2)
        ctx.restore()
        tx, ty = cx, -h * 0.12 + 62
        forma(ctx, pts_ret(tx - 56, ty + (ease_in_out(m) * h * 0.55) - 12, 112, 28, 10), hexc("#FFF0D0"), sombra=False, lw=3, seed=seed + 21, amp=0.2)
        texto(ctx, "CHEIRO", tx, ty + ease_in_out(m) * h * 0.55 + 2, 20, cor=INK, contorno=None, sombra=False, max_w=100)
        if m > 0.3:
            xx, yy = cx + 8, -h * 0.12 - 4
            traco(ctx, [(xx - 22, yy - 22), (xx + 22, yy + 22)], lw=9, cor=hexc("#E8352A"), amp=0.2)
            traco(ctx, [(xx + 22, yy - 22), (xx - 22, yy + 22)], lw=9, cor=hexc("#E8352A"), amp=0.2)
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2 + 100)}


def desenha_sentido(ctx, st, t, pal, seed):
    """Sentido de pé na fila: `qual` olho, ouvido ou mao (bonequinho com cara de indignado). `senha` (true: segura papelzinho de senha). Base em y +126."""
    q = st.get("qual", "olho")
    cor = hexc({"olho": "#FFFFFF", "ouvido": "#F6C9A0", "mao": "#F6C9A0"}[q])
    forma(ctx, pts_ret(-44, -70, 88, 190, 34), hexc({"olho": "#2A7DE1", "ouvido": "#16A57A", "mao": "#E8452C"}[q]), sombra=False, lw=5, seed=seed + 1, amp=0.4, sombreado=0.1)  # corpo
    for sx in (-1, 1):
        forma(ctx, pts_ret(sx * 22 - 9, 108, 18, 28, 6), INK, sombra=False, lw=0, seed=seed + 2 + sx, amp=0.1)
    if q == "olho":
        forma(ctx, pts_elipse(0, -90, 54, 44, 18), cor, sombra=False, lw=6, seed=seed + 4, amp=0.4)
        _bola(ctx, 4, -88, 22, hexc("#2A7DE1"), lw=3, seed=seed + 5, brilho=0.6); ctx.arc(4, -88, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    elif q == "ouvido":
        forma(ctx, [(-34, -70), (-40, -112), (-10, -138), (30, -118), (38, -74), (20, -64)], cor, sombra=False, lw=6, seed=seed + 4, amp=0.5)
        traco(ctx, [(-12, -110), (14, -104), (12, -84)], lw=5, cor=escurece(cor, 0.4), seed=seed + 5, amp=0.3)
    else:
        for k in range(4):
            forma(ctx, pts_ret(-32 + k * 17, -134 + (k in (1, 2)) * -10, 14, 60, 7), cor, sombra=False, lw=4, seed=seed + 4 + k, amp=0.3)
        forma(ctx, pts_elipse(0, -80, 40, 30, 14), cor, sombra=False, lw=5, seed=seed + 9, amp=0.4)
    ctx.arc(-14, -4, 5, 0, 2 * math.pi); ctx.arc(14, -4, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()   # olhinhos
    traco(ctx, [(-24, -22), (-6, -14)], lw=4, amp=0.1); traco(ctx, [(24, -22), (6, -14)], lw=4, amp=0.1)             # sobrancelhas bravas
    traco(ctx, [(-10, 22), (10, 22)], lw=4, amp=0.1)
    if st.get("senha", True):
        forma(ctx, pts_ret(36, 20, 40, 52, 4), hexc("#FFF0D0"), sombra=False, lw=4, seed=seed + 12, amp=0.2)
        traco(ctx, [(44, 34), (68, 34)], lw=3, amp=0.1); traco(ctx, [(44, 46), (68, 46)], lw=3, amp=0.1)
    return {"corpo": (-70, -160, 80, 136)}


def desenha_guiche(ctx, st, t, pal, seed):
    """Guichê de RECEPÇÃO (balcão com o atendente-tálamo) e, à direita, a porta EMOÇÃO E MEMÓRIA (`porta` 0 a 1 abre). A fila (sentidos) fica à esquerda do balcão.
    Origem = ponta direita do balcão; base em y +150."""
    forma(ctx, pts_ret(-250, 20, 290, 130, 14), hexc("#8A4B2A"), seed=seed + 1, sombreado=0.08)
    forma(ctx, pts_ret(-266, 6, 322, 26, 8), hexc("#C98A4B"), sombra=False, lw=5, seed=seed + 2, amp=0.3)
    forma(ctx, pts_ret(-250, -140, 290, 74, 12), hexc("#FFC21A"), seed=seed + 3)
    texto(ctx, "RECEPÇÃO", -105, -103, 46, cor=INK, contorno=None, sombra=False, max_w=270)
    forma(ctx, pts_elipse(-105, -22, 40, 38, 12), hexc("#FF9EB5"), sombra=False, lw=5, seed=seed + 4, amp=0.5)   # atendente
    ctx.arc(-120, -28, 5, 0, 2 * math.pi); ctx.arc(-90, -28, 5, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ab = clamp(st.get("porta", 0))
    forma(ctx, pts_ret(90, -130, 230, 280, 14), hexc("#2C1B16"), seed=seed + 5)
    if ab > 0.05:
        g = cairo.RadialGradient(205, 10, 10, 205, 10, 190); g.add_color_stop_rgba(0, 1, 0.8, 0.3, 0.95); g.add_color_stop_rgba(1, 1, 0.5, 0.2, 0.0)
        ctx.save(); ctx.rectangle(98, -122, 214, 264); ctx.clip(); ctx.set_source(g); ctx.paint(); ctx.restore()
    _poly(ctx, [(96, -124), (96 + 150 * (1 - ab * 0.8), -124 + 18 * ab), (96 + 150 * (1 - ab * 0.8), 144 - 18 * ab), (96, 144)], hexc("#B97C42"), 6)
    forma(ctx, pts_ret(80, -236, 250, 90, 12), hexc("#E8352A"), seed=seed + 6)
    texto(ctx, "EMOÇÃO E", 205, -208, 36, cor=BRANCO, contorno=None, sombra=False, max_w=224)
    texto(ctx, "MEMÓRIA", 205, -170, 36, cor=BRANCO, contorno=None, sombra=False, max_w=224)
    return {"corpo": (-266, -236, 330, 150)}


# ============================================================ outros objetos
def desenha_fava_baunilha(ctx, st, t, pal, seed):
    """Fava de baunilha (vagem marrom comprida, curva) com flor branca. Pousada no ar ou na fita: use `flutua`."""
    ctx.save(); ctx.rotate(math.radians(-18))
    forma(ctx, [(-110, 14), (-40, -14), (50, -20), (116, -6), (118, 10), (50, 4), (-40, 8), (-108, 30)], hexc("#5A3320"), sombra=False, lw=6, seed=seed + 1, amp=0.6, sombreado=0.15)
    traco(ctx, [(-90, 12), (0, -6), (100, -2)], lw=4, cor=hexc("#8A5A3A"), alpha=0.8, seed=seed + 2, amp=0.5)
    ctx.restore()
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3
        forma(ctx, pts_elipse(70 + math.cos(a) * 26, -52 + math.sin(a) * 26, 20, 14, 10), BRANCO, sombra=False, lw=4, seed=seed + 5 + k, amp=0.2)
    _bola(ctx, 70, -52, 11, AMARELO, lw=3, seed=seed + 12, brilho=0.4)
    return {"corpo": (-120, -100, 130, 40)}


def desenha_bolinha_naftalina(ctx, st, t, pal, seed):
    """Bolinha de naftalina no chão/mesa. `tam` (px de raio), `encolhe` 0 a 1 (some virando fumaça direto). Base em y +30."""
    e = clamp(1 - st.get("encolhe", 0)); r = 30 * (0.15 + 0.85 * e)
    _bola(ctx, 0, 30 - r, r, hexc("#F4F6FA"), lw=5, seed=seed + 1, brilho=0.8)
    return {"corpo": (-34, -10, 34, 34)}


def desenha_pantufa(ctx, st, t, pal, seed):
    """Pantufa/chinelo felpudo da vó (rosa), de lado olhando para a esquerda. Base em y +36."""
    cor = hexc(st.get("cor", "#F28AB0"))
    forma(ctx, pts_ret(-96, 6, 190, 30, 14), hexc("#FFF3DC"), sombra=False, lw=5, seed=seed + 1, amp=0.3)
    forma(ctx, [(-92, 12), (-84, -22), (-30, -40), (30, -34), (80, 4), (94, 22), (90, 28), (-90, 26)], cor, sombra=False, lw=6, seed=seed + 2, amp=0.6, sombreado=0.14)
    for k in range(7):
        ctx.arc(-70 + k * 22, -14 + (k % 2) * 8, 7, 0, 2 * math.pi); ctx.set_source_rgba(*clareia(cor, 0.4), 0.9); ctx.fill()
    _brilho(ctx, -40, -22, 18, 6, 0.5, -0.2)
    return {"corpo": (-98, -42, 98, 38)}


def desenha_plaquinha(ctx, st, t, pal, seed):
    """Plaquinha de espeto (haste + tabuleta com `texto`) para apontar uma opção. Base em y +96."""
    cor = hexc(st.get("cor", "#FFF0D0"))
    forma(ctx, pts_ret(-6, -10, 12, 106, 3), MAD_E, sombra=False, lw=4, seed=seed + 1, amp=0.2)
    forma(ctx, pts_ret(-96, -76, 192, 70, 14), cor, seed=seed + 2, sombreado=0.08)
    texto(ctx, st.get("texto", "?"), 0, -41, st.get("tam", 34), cor=INK, contorno=None, sombra=False, max_w=170)
    return {"corpo": (-100, -80, 100, 96)}


def desenha_onda_vento(ctx, st, t, pal, seed):
    """Linhas de velocidade (cabelo/roupa indo para trás) saindo para a direita: `n`, `comp` (px), `cor`."""
    n = st.get("n", 5); comp = st.get("comp", 220)
    for k in range(n):
        y = (k - (n - 1) / 2) * 52; ph = (t * 3 + k * 0.4) % 1.0
        x0 = ph * 80
        traco(ctx, [(x0, y), (x0 + comp * 0.5, y + math.sin(t * 8 + k) * 6), (x0 + comp, y)], lw=8, cor=hexc(st.get("cor", "#FFFFFF")), alpha=0.75, seed=seed + k, amp=0.4)
    return {"corpo": (0, -n * 28, comp + 80, n * 28)}


DESENHOS_SALA_VO = {
    "poltrona": desenha_poltrona, "trico": desenha_trico, "novelo": desenha_novelo, "bolo": desenha_bolo, "estante": desenha_estante,
    "armario": desenha_armario, "relogio_parede": desenha_relogio_parede, "fitas_cheiro": desenha_fitas_cheiro, "medidor_nariz": desenha_medidor_nariz,
    "balao_cerebro": desenha_balao_cerebro, "sentido": desenha_sentido, "guiche": desenha_guiche, "fava_baunilha": desenha_fava_baunilha,
    "bolinha_naftalina": desenha_bolinha_naftalina, "pantufa": desenha_pantufa, "plaquinha": desenha_plaquinha, "onda_vento": desenha_onda_vento,
}


def registra(C2):
    C2.CENARIOS["sala_vo"] = dict(fundo=fundo_sala_vo, frente=frente_sala_vo, ancoras=ANCORAS_SALA_VO)
    C2.ASSENTOS["sala_vo"] = {"poltrona"}
    C2.HALOS["sala_vo"] = []
