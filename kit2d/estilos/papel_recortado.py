"""Estilo papel_recortado (exemplo de referencia do contrato, ver kit2d/estilos/__init__.py).
Camadas de papel colorido com grao, cada uma com sombra projetada deslocada (e' a sombra que cria profundidade e tira o "flutuando"),
bordas levemente irregulares, nuvens e sol recortados, balanco de 1 a 2 graus. A Pipo e' o modelo de sempre, so ganha o chapeu de papel.
Lugares (cena["lugar"]): campo (padrao), cidade, quarto, noite."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, papel, festao, colina, hexc, mix, escurece, clareia
from estilo import texto, pts_elipse
from estilos import papel_natal as PN
from estilos import papel_polo as PP
from estilos import papel_elfo as PE

PALETA = ["#8FD3E8", "#F7E8B0", "#6CC070", "#3F9A5A", "#F2994A", "#EB5757", "#F4EBD0", "#5B4B8A"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_papel"
SFX = {"corte": "procedural:tesoura", "papel": "procedural:folha", "dobra": "procedural:folha", "pop": "procedural:pop", "risco": "procedural:riscar",
       "entra": "procedural:pagina_pop", "revela": "procedural:whoosh"}
ACESSORIO_PIPO = "chapeu_papel"
PREVIA = {"lugar": "campo", "objeto": {"tipo": "papel_flor", "x": 0.80, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["corte", 0.2, 0.5], ["papel", 1.7, 0.4]]}


def _cel(ctx, t, tipo, seed):
    """Ceu por lugar."""
    if tipo == "noite":
        K.gradiente_v(ctx, -K.MARG, CHAO_Y, "#2B2F6B", "#4B4F9A")
    elif tipo == "quarto":
        K.gradiente_v(ctx, -K.MARG, CHAO_Y, "#F6D9A8", "#F2C58D")
    elif tipo == "cidade":
        K.gradiente_v(ctx, -K.MARG, CHAO_Y, "#9BD7EF", "#CFEFF7")
    else:
        K.gradiente_v(ctx, -K.MARG, CHAO_Y, "#79C8E6", "#C2EAF2")
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CHAO_Y + MARG); ctx.clip(); K.aplica_grao(ctx, 0.6); ctx.restore()


def _nuvem(ctx, x, y, s, seed, cor="#FFFFFF"):
    pts = [(-110, 20), (-120, -10), (-80, -34), (-62, -66), (-14, -80), (30, -62), (62, -74), (104, -44), (122, -8), (112, 22)]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    papel(ctx, pts, cor, seed, off=(8, 12), alpha=0.22, amp=1.0)
    ctx.restore()


def _sol(ctx, t, x, y, r, cor="#FFD84D"):
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.12)
    raios = []
    for i in range(16):
        a0, a1 = i * math.tau / 16, (i + 0.5) * math.tau / 16
        raios += [(math.cos(a0) * r * 1.5, math.sin(a0) * r * 1.5), (math.cos(a1) * r * 1.12, math.sin(a1) * r * 1.12)]
    papel(ctx, raios, mix(hexc(cor), hexc("#FF9F1C"), 0.35), 3, off=(7, 10), alpha=0.25, amp=0, suave=False)
    papel(ctx, pts_elipse(0, 0, r, r, 26), cor, 4, off=(5, 7), alpha=0.25, amp=0.8)
    ctx.restore()


def _lua(ctx, x, y, r):
    ctx.save(); ctx.translate(x, y)
    papel(ctx, pts_elipse(0, 0, r, r, 28), "#F8F2D0", 5, off=(6, 8), alpha=0.3, amp=0.6)
    for cx, cy, rr in ((-r * 0.3, -r * 0.2, r * 0.18), (r * 0.25, r * 0.25, r * 0.13), (r * 0.2, -r * 0.4, r * 0.09)):
        K.papel(ctx, pts_elipse(cx, cy, rr, rr, 14), "#E3DBB0", 6, off=(1, 2), alpha=0.1, amp=0, borda=False)
    ctx.restore()


def _estrelas(ctx, t):
    for i in range(22):
        x = (i * 211 + 90) % W; y = (i * 137) % int(CHAO_Y * 0.7) + 80
        s = 12 + (i % 3) * 5 + 3 * math.sin(t * 2 + i)
        pts = [(x + math.cos(a * math.pi / 4 - math.pi / 2) * (s if a % 2 == 0 else s * 0.4), y + math.sin(a * math.pi / 4 - math.pi / 2) * (s if a % 2 == 0 else s * 0.4)) for a in range(8)]
        papel(ctx, pts, "#FFF1A8", i, off=(2, 3), alpha=0.25, amp=0, suave=False)


def _predios(ctx, t, seed):
    cores = ["#F2994A", "#EB5757", "#9B7EDE", "#56CCF2", "#F2C94C", "#6FCF97"]
    x = -40; i = 0
    while x < W + 60:
        w = 150 + (i * 53) % 90; h = 330 + (i * 97) % 280
        base = CHAO_Y - 30
        papel(ctx, [(x, base), (x, base - h), (x + w, base - h), (x + w, base)], cores[i % 6], 20 + i, off=(9, 10), alpha=0.28, amp=0, suave=False)
        for jy in range(int(h // 90)):
            for jx in range(int(w // 60)):   # janelas de papel claro (algumas acesas)
                wx, wy = x + 18 + jx * 48, base - h + 24 + jy * 80
                acesa = (i + jx + jy) % 3 == 0
                papel(ctx, [(wx, wy), (wx + 30, wy), (wx + 30, wy + 42), (wx, wy + 42)], "#FFE98A" if acesa else "#D9EEF7", 40 + i + jx, off=(2, 3), alpha=0.2, amp=0, suave=False, borda=False)
        x += w + 18; i += 1


def fundo(ctx, t, cena):
    lugar = (cena.get("lugar") or "campo")
    if PP.tipo(lugar):          # polo | rua (H 08/12, Amundsen): papel_polo.py
        return PP.FUNDOS[PP.tipo(lugar)][0](ctx, t, cena)
    if PN.tipo(lugar):          # sala | loja (M 08/12, picles de Natal): papel_natal.py
        return PN.FUNDOS[PN.tipo(lugar)][0](ctx, t, cena)
    if lugar in ("praia", "mar", "campo", "floresta", "estrada"):
        lugar = "campo"
    tipo = lugar if lugar in ("cidade", "quarto", "noite") else "campo"
    _cel(ctx, t, tipo, 1)
    if tipo == "noite":
        _estrelas(ctx, t); _lua(ctx, 810, 300, 120)
    elif tipo == "campo" or tipo == "cidade":
        ctx.save(); ctx.translate(0, 0); ctx.translate(840, 330); ctx.rotate(K.balanco(t, 1, 1.5, 0.7)); ctx.translate(-840, -330)
        _sol(ctx, t, 840, 330, 105); ctx.restore()
        for i, (x, y, s) in enumerate(((190, 250, 1.1), (560, 430, 0.8), (930, 560, 0.9))):
            _nuvem(ctx, (x + t * (14 + 6 * i)) % (W + 440) - 220, y + 8 * math.sin(t * 0.6 + i), s, 10 + i)
    if tipo == "cidade":
        _predios(ctx, t, 3)
    if tipo == "quarto":   # parede com janela, quadro e rodape: o chao de madeira entra pelo bloco comum abaixo
        papel(ctx, [(-MARG, -MARG), (W + MARG, -MARG), (W + MARG, CHAO_Y), (-MARG, CHAO_Y)], "#F6D9A8", 8, off=(0, 0), alpha=0, amp=0, suave=False, borda=False)
        papel(ctx, [(120, 240), (500, 240), (500, 680), (120, 680)], "#9BD7EF", 9, off=(10, 12), alpha=0.3, amp=0, suave=False)   # janela
        papel(ctx, [(140, 260), (480, 260), (480, 660), (140, 660)], "#CFEFF7", 9, off=(0, 0), alpha=0, amp=0, suave=False, borda=False)
        papel(ctx, [(305, 260), (315, 260), (315, 660), (305, 660)], "#F4EBD0", 9, off=(2, 2), alpha=0.2, amp=0, suave=False, borda=False)   # travessas
        papel(ctx, [(140, 455), (480, 455), (480, 465), (140, 465)], "#F4EBD0", 9, off=(2, 2), alpha=0.2, amp=0, suave=False, borda=False)
        papel(ctx, [(640, 300), (900, 300), (900, 520), (640, 520)], "#EB5757", 11, off=(10, 12), alpha=0.3, amp=0, suave=False)       # quadro na parede
        papel(ctx, pts_elipse(770, 410, 70, 70, 20), "#F2C94C", 12, off=(4, 6), alpha=0.25, amp=0.6)
        papel(ctx, [(-MARG, CHAO_Y - 70), (W + MARG, CHAO_Y - 70), (W + MARG, CHAO_Y), (-MARG, CHAO_Y)], "#C9A06A", 13, off=(0, -4), alpha=0.2, amp=0, suave=False)
    else:
        verde = ("#4C5FA8", "#3A4E96", "#2F3F7E") if tipo == "noite" else ("#9BD99B", "#6CC070", "#3F9A5A")
        papel(ctx, colina(-MARG, W + MARG, CHAO_Y + 40, CHAO_Y - 270, 0.5), verde[0], 14, off=(0, -8), alpha=0.28, amp=2)
        papel(ctx, colina(-MARG, W + MARG, CHAO_Y + 40, CHAO_Y - 150, 2.6), verde[1], 15, off=(0, -9), alpha=0.3, amp=2)
    chao = "#B07A45" if tipo == "quarto" else ("#2A3A6E" if tipo == "noite" else "#4FAF5B")
    papel(ctx, [(-MARG, CHAO_Y), (W + MARG, CHAO_Y - 6), (W + MARG, H + MARG), (-MARG, H + MARG)], chao, 16, off=(0, -10), alpha=0.35, amp=1.2, suave=False)
    if tipo == "quarto":   # tabuas do assoalho
        for k in range(1, 6):
            y = CHAO_Y + k * (H - CHAO_Y) / 5.5
            ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(0.25, 0.12, 0.05, 0.25); ctx.set_line_width(3); ctx.stroke()
    else:
        for i in range(9):   # florzinhas de papel no chao (so no campo / cidade / noite)
            x = (i * 137 + 60) % W; y = CHAO_Y + 40 + (i * 53) % 150
            if tipo == "noite":
                continue
            for a in range(5):
                px, py = x + math.cos(a * 1.2566) * 12, y + math.sin(a * 1.2566) * 9
                papel(ctx, pts_elipse(px, py, 9, 7, 8), ["#FFFFFF", "#F2C94C", "#EB9FD0"][i % 3], 70 + i, off=(2, 3), alpha=0.22, amp=0, borda=False)
            papel(ctx, pts_elipse(x, y, 7, 6, 8), "#F2994A", 80 + i, off=(1, 2), alpha=0.2, amp=0, borda=False)


def pos_camada(ctx, t, camada, cena=None):
    lugar = (cena or {}).get("lugar") or "campo"
    if PP.tipo(lugar):
        return PP.FUNDOS[PP.tipo(lugar)][1](ctx, t, camada, cena)
    if PN.tipo(lugar):
        return PN.FUNDOS[PN.tipo(lugar)][1](ctx, t, camada, cena)
    if camada == "fundo":
        K.vinheta(ctx, 0.22)
    elif camada == "primeiro_plano":   # tira de grama de papel na frente (tapa o pe de quem esta atras e da profundidade)
        topo = H * 0.70
        cor = "#2F8D4B" if lugar != "noite" else "#1E2B5A"
        if lugar == "quarto":
            cor = "#9A6A3A"
        pts = festao(-MARG, W + MARG, topo, 38, n=17, base=H + MARG)
        papel(ctx, pts, cor, 33, off=(0, -12), alpha=0.32, amp=1.2, suave=False)
        ctx.save(); ctx.rectangle(-MARG, topo, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.18); ctx.restore()


# ---------------- objeto de primeiro plano da previa: flor de papel (cartolina) com caule e folhas, apoiada no chao
def papel_flor(ctx, st, t, pal, seed):
    ctx.save(); ctx.rotate(K.balanco(t, seed, 1.6, 1.1) * 0.5)
    caule = [(-9, 0), (-6, -230), (6, -230), (9, 0)]
    papel(ctx, caule, "#2F8D4B", seed, off=(7, 6), alpha=0.28, amp=0.6)
    for s in (-1, 1):
        folha = [(0, -90), (s * 70, -150), (s * 130, -130), (s * 120, -90), (s * 60, -70)]
        papel(ctx, folha, "#43A85A" if s < 0 else "#3A9A50", seed + s, off=(6, 8), alpha=0.25, amp=0.8)
    ctx.translate(0, -250)
    for i in range(8):
        ctx.save(); ctx.rotate(i * math.tau / 8 + t * 0.15)
        papel(ctx, [(0, 0), (-38, -70), (0, -118), (38, -70)], ["#EB5757", "#F2994A"][i % 2], seed + i, off=(5, 7), alpha=0.25, amp=0.5)
        ctx.restore()
    papel(ctx, pts_elipse(0, 0, 42, 42, 20), "#F2C94C", seed + 20, off=(4, 6), alpha=0.28, amp=0.5)
    for k in range(6):
        a = k * 1.047 + 0.3
        K.papel(ctx, pts_elipse(math.cos(a) * 20, math.sin(a) * 20, 5, 5, 8), "#C98B1A", seed + 30 + k, off=(1, 1), alpha=0.1, amp=0, borda=False)
    ctx.restore()
    return {"corpo": (-130, -380, 130, 0)}


OBJETOS = {"papel_flor": papel_flor}
BASE_SOMBRA = {"papel_flor": (0, 70)}
OBJETOS.update(PN.OBJETOS)
BASE_SOMBRA.update(PN.BASE_SOMBRA)
OBJETOS.update(PP.OBJETOS)
BASE_SOMBRA.update(PP.BASE_SOMBRA)
OBJETOS.update(PE.OBJETOS)
BASE_SOMBRA.update(PE.BASE_SOMBRA)
