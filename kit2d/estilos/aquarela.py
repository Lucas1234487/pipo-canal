"""Estilo aquarela: papel prensado a frio com grao, manchas umidas que se espalham (bordas plumosas + borda escurecida onde o pigmento
junta), cores suaves e traco de nanquim solto e interrompido por cima. A Pipo e' o modelo de sempre, so ganha a boina de pintor.
Lugares (cena["lugar"]): campo (padrao), cidade, quarto, noite."""
import math, random
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, mix, escurece
from estilo import INK, pts_elipse, path_suave, jitter

PALETA = ["#9CCBE8", "#F4C7A1", "#A9D49B", "#F2A7B8", "#E9D58A", "#8E9CCB", "#FBF7EE", "#3B3A4A"]
FONTE = ("Fredoka", 600)
TRILHA = "procedural:ambiente_aquarela"
SFX = {"pincel": "procedural:riscar", "gota": "procedural:pop", "agua": "procedural:ondas", "papel": "procedural:folha",
       "ding": "procedural:ding", "revela": "procedural:whoosh", "pop": "procedural:pop", "pagina": "procedural:pagina_pop", "toque": "procedural:click"}
ACESSORIO_PIPO = "boina_pintor"
PREVIA = {"lugar": "campo", "objeto": {"tipo": "vaso_aquarela", "x": 0.80, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["pincel", 0.1, 0.5], ["gota", 1.8, 0.4]]}

NANQUIM = (0.17, 0.16, 0.22)


def _espalha(t, atraso=0.0, dur=1.4):
    """0->1 (ease-out): a mancha se espalha no papel molhado ate o tamanho final."""
    k = max(0.0, min(1.0, (t - atraso) / dur))
    return 1 - (1 - k) ** 3


def mancha(ctx, cx, cy, rx, ry, cor, seed, alpha=0.55, k=1.0, grao=True):
    """Mancha de aquarela: halo umido (varias camadas translucidas que se alargam e perdem forca), miolo com pigmento irregular
    e borda escurecida (o pigmento junta na beira ao secar). k = quanto ja se espalhou."""
    if k <= 0.01:
        return
    cor = hexc(cor) if isinstance(cor, str) else cor
    rnd = random.Random(seed)
    n = 18
    fases = [rnd.uniform(0.92, 1.08) for _ in range(n)]
    def contorno(s):
        return [(cx + rx * k * s * fases[i] * math.cos(i * math.tau / n), cy + ry * k * s * fases[i] * math.sin(i * math.tau / n)) for i in range(n)]
    for s, a in ((1.22, 0.07), (1.14, 0.09), (1.07, 0.12)):          # bordas plumosas (umido sobre umido)
        path_suave(ctx, contorno(s), True); ctx.set_source_rgba(*cor, a * alpha * 2); ctx.fill()
    p = contorno(1.0)
    path_suave(ctx, p, True); ctx.set_source_rgba(*cor, alpha); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    # pigmento mais denso numa lateral (deriva) e tons que se misturam
    g = cairo.RadialGradient(cx - rx * 0.3 * k, cy - ry * 0.3 * k, 4, cx, cy, max(rx, ry) * k * 1.1)
    g.add_color_stop_rgba(0, *mix(cor, (1, 1, 1), 0.45), 0.35); g.add_color_stop_rgba(1, *escurece(cor, 0.12), 0.25)
    ctx.set_source(g); ctx.paint()
    if grao:
        K.aplica_grao(ctx, 0.45)       # granulacao do pigmento
    ctx.restore()
    path_suave(ctx, p, True); ctx.set_source_rgba(*escurece(cor, 0.22), alpha * 0.8); ctx.set_line_width(3.2); ctx.stroke()   # borda escurecida


def nanquim(ctx, pts, lw=4.5, seed=1, alpha=0.9, lacunas=True):
    """Traco de nanquim solto: contorno tremido, espessura que varia e interrompido (parece parte da pintura)."""
    rnd = random.Random(seed)
    p = jitter(pts, 2.2, seed)
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    i = 0
    while i < len(p) - 1:
        n = rnd.randint(3, 6) if lacunas else len(p)
        seg = p[i:i + n + 1]
        if len(seg) >= 2:
            path_suave(ctx, seg, False) if len(seg) > 2 else (ctx.move_to(*seg[0]), ctx.line_to(*seg[1]))
            ctx.set_source_rgba(*NANQUIM, alpha); ctx.set_line_width(lw * rnd.uniform(0.75, 1.15)); ctx.stroke()
        i += n + (1 if (lacunas and rnd.random() < 0.35) else 0)
    ctx.restore()


def _papel(ctx):
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.set_source_rgb(*hexc("#FBF7EE")); ctx.fill()


def _tipo(lugar):
    return {"cidade": "cidade", "rua": "cidade", "quarto": "quarto", "noite": "noite", "praia": "campo", "floresta": "campo"}.get(lugar, "campo")


def _arvore(ctx, x, base, h, cor, seed, k):
    mancha(ctx, x, base - h * 0.72, h * 0.26, h * 0.3, cor, seed, 0.55, k)
    nanquim(ctx, [(x - 5, base), (x - 7, base - h * 0.35), (x - 3, base - h * 0.5)], 4, seed)
    nanquim(ctx, [(x + 6, base), (x + 8, base - h * 0.35), (x + 4, base - h * 0.5)], 4, seed + 1)


def fundo(ctx, t, cena):
    tag = LA.tipo(cena.get("lugar"))
    if tag in LA.FUNDOS:          # cozinha_* | rua_* | apto (H 06/12): aquarela_lugares.py
        return LA.FUNDOS[tag](ctx, t, cena)
    tipo = _tipo(cena.get("lugar") or "campo")
    _papel(ctx)
    k1, k2, k3 = _espalha(t, 0.0, 1.6), _espalha(t, 0.25, 1.4), _espalha(t, 0.5, 1.2)
    ceu = {"campo": ("#9CCBE8", "#F4D9B0"), "cidade": ("#A9C4E8", "#F2C7B0"), "noite": ("#6E78B8", "#B79CD0"), "quarto": ("#F6D7A0", "#F2B8C0")}[tipo]
    # lavagem do ceu (grande, nao vai ate a borda do papel) + segunda lavagem quente perto do horizonte
    mancha(ctx, W / 2, 470, 540, 520, ceu[0], 1, 0.5, k1)
    mancha(ctx, W / 2 + 60, 900, 520, 240, ceu[1], 2, 0.45, k2)
    if tipo == "campo":
        mancha(ctx, 800, 330, 110, 110, "#F7D56A", 3, 0.7, k2)                     # sol
        mancha(ctx, 280, 400, 190, 70, "#FFFFFF", 4, 0.6, k2)                      # nuvem (papel quase branco)
        mancha(ctx, 270, 1000, 330, 120, "#9CCB8C", 5, 0.55, k2)                   # colinas ao fundo
        mancha(ctx, 800, 1010, 300, 100, "#86BE8A", 6, 0.55, k2)
        nanquim(ctx, [(-20, 1010), (180, 960), (380, 980), (560, 1040)], 4, 7)
        nanquim(ctx, [(560, 1040), (760, 940), (960, 970), (1100, 1010)], 4, 8)
        for i, (x, h) in enumerate(((120, 330), (930, 380), (990, 280))):
            _arvore(ctx, x, 1050, h, ["#6FAE72", "#80B97A", "#5E9E6A"][i], 10 + i, k3)
    elif tipo == "cidade":
        for i, (x, w, h, c) in enumerate(((80, 200, 520, "#E3A58E"), (300, 170, 640, "#9DB4DB"), (500, 220, 470, "#E9CF8C"), (740, 190, 600, "#C6A6D6"), (940, 180, 430, "#9ECDBB"))):
            mancha(ctx, x + w / 2, 1050 - h / 2, w * 0.52, h * 0.52, c, 20 + i, 0.55, k2)
            nanquim(ctx, [(x, 1050), (x - 2, 1050 - h), (x + w, 1050 - h + 6), (x + w + 2, 1050)], 4.5, 30 + i)
            for j in range(int(h // 130)):
                for q in range(2):
                    nanquim(ctx, [(x + 30 + q * 80, 1050 - h + 50 + j * 120), (x + 66 + q * 80, 1050 - h + 50 + j * 120), (x + 66 + q * 80, 1050 - h + 100 + j * 120)], 3.2, 40 + i * 5 + j * 2 + q, 0.7)
    elif tipo == "noite":
        mancha(ctx, 820, 300, 100, 100, "#F7EAB0", 3, 0.8, k2)
        for i in range(14):
            x = (i * 227 + 70) % 1000 + 40; y = (i * 131) % 560 + 120
            nanquim(ctx, [(x - 10, y), (x + 10, y)], 3, i, 0.7, False); nanquim(ctx, [(x, y - 10), (x, y + 10)], 3, i + 50, 0.7, False)
        mancha(ctx, 300, 1000, 380, 130, "#5A6AA8", 5, 0.6, k2); mancha(ctx, 820, 1010, 320, 110, "#4C5A98", 6, 0.6, k2)
    else:   # quarto: parede quente + janela + quadro
        mancha(ctx, 270, 560, 190, 210, "#BFE0F0", 21, 0.7, k2)
        nanquim(ctx, [(100, 360), (440, 350), (445, 770), (95, 765), (100, 360)], 5, 22)
        nanquim(ctx, [(270, 355), (272, 768)], 4, 23); nanquim(ctx, [(98, 560), (444, 556)], 4, 24)
        mancha(ctx, 780, 520, 130, 110, "#F2A7B8", 25, 0.65, k2); nanquim(ctx, [(650, 420), (910, 415), (912, 625), (652, 630), (650, 420)], 4.5, 26)
    # chao: lavagem de cor sob a Pipo (o motor desenha a sombra de contato por cima)
    chao = {"campo": "#A9D49B", "cidade": "#C9C3BA", "noite": "#7B83B8", "quarto": "#E5BE8C"}[tipo]
    mancha(ctx, W / 2, CHAO_Y + 330, 600, 330, chao, 30, 0.6, k3)
    mancha(ctx, W / 2 - 60, CHAO_Y + 120, 560, 120, mix(hexc(chao), (1, 1, 1), 0.2), 31, 0.5, k3)
    nanquim(ctx, [(60, CHAO_Y + 8), (360, CHAO_Y - 4), (700, CHAO_Y + 6), (1020, CHAO_Y)], 4, 32)


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        # textura do papel prensado a frio sobre o fundo inteiro (a Pipo e' desenhada depois, sem textura)
        ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, H + 2 * MARG); ctx.clip(); K.aplica_grao(ctx, 0.3); ctx.restore()
        K.vinheta(ctx, 0.07, (0.3, 0.2, 0.1))
    elif camada == "primeiro_plano":
        if LA.frente(ctx, t, cena):
            return
        # pinceladas de capim/folhas soltas na frente, so no piso (abaixo dos pes), pintadas e com nanquim
        k = _espalha(t, 0.6, 1.0)
        tipo = _tipo((cena or {}).get("lugar") or "campo")
        cor = "#8FC283" if tipo == "campo" else "#B9B2A6"
        mancha(ctx, 200, H * 0.93, 300, 70, cor, 40, 0.5, k, grao=False)
        mancha(ctx, 880, H * 0.95, 260, 60, cor, 41, 0.5, k, grao=False)
        if tipo == "campo":
            for i, x in enumerate((90, 150, 210, 260, 820, 880, 940)):
                nanquim(ctx, [(x, H * 0.955), (x - 8 + (i % 3) * 6, H * 0.935), (x - 4 + (i % 4) * 5, H * 0.915)], 3.5, 50 + i, 0.8, False)


# ---------------- objeto da previa: vaso de barro com flores (mancha + nanquim), apoiado no chao
def vaso_aquarela(ctx, st, t, pal, seed):
    k = _espalha(t, 0.2, 1.0)
    ctx.save()
    ctx.save(); ctx.scale(1, 0.2); ctx.translate(18, 0)   # sombra de contato (mancha cinza-azulada achatada)
    mancha(ctx, 0, 0, 120, 110, "#6B6A86", seed + 1, 0.4, 1.0, grao=False); ctx.restore()
    vaso = [(-70, -150), (-84, -130), (-60, -20), (-48, 0), (48, 0), (60, -20), (84, -130), (70, -150)]
    ctx.save(); path_suave(ctx, vaso, True); ctx.clip()
    ctx.rectangle(-100, -160, 200, 170); ctx.set_source_rgb(*hexc("#D98C5F")); ctx.fill()
    mancha(ctx, 20, -70, 70, 90, "#B8603A", seed + 2, 0.5, 1.0)
    mancha(ctx, -34, -100, 22, 30, "#F4C7A1", seed + 3, 0.7, 1.0, grao=False)
    K.aplica_grao(ctx, 0.45)
    ctx.restore()
    nanquim(ctx, [(-72, -150), (-86, -128), (-62, -20), (-50, 0), (48, 0), (62, -20), (86, -128), (72, -150), (-72, -150)], 5, seed + 4)
    nanquim(ctx, [(-90, -150), (90, -150)], 6, seed + 5, 0.95, False)
    for i, (x, h, c) in enumerate(((-60, 250, "#F2A7B8"), (0, 330, "#F7D56A"), (62, 270, "#C9A6E0"))):
        nanquim(ctx, [(x * 0.3, -150), (x * 0.7, -150 - h * 0.5), (x, -150 - h)], 4, seed + 10 + i, 0.9, False)
        mancha(ctx, x, -150 - h - 10, 46, 46, c, seed + 20 + i, 0.75, k)
        for a in range(5):
            ang = a * 1.2566 + i
            nanquim(ctx, [(x, -150 - h - 10), (x + 40 * math.cos(ang), -150 - h - 10 + 40 * math.sin(ang))], 3, seed + 30 + a + i * 5, 0.6, False)
        ctx.arc(x, -150 - h - 10, 9, 0, math.tau); ctx.set_source_rgba(0.95, 0.75, 0.2, 0.95); ctx.fill()
    for s in (-1, 1):   # folhas
        mancha(ctx, s * 50, -230, 40, 16, "#7FB77A", seed + 40 + s, 0.65, k, grao=False)
    ctx.restore()
    return {"corpo": (-100, -430, 100, 0)}


OBJETOS = {"vaso_aquarela": vaso_aquarela}
BASE_SOMBRA = {"vaso_aquarela": (0, 70)}
from estilos import aquarela_lugares as LA      # noqa: E402 (depois das funcoes que ele importa)
OBJETOS.update(LA.OBJETOS)
BASE_SOMBRA.update(LA.BASE_SOMBRA)
# curral de renas e corte do olho (C 08/12, olho de rena): aquarela_artico.py
from estilos import aquarela_artico as AR      # noqa: E402
LA.LUGARES = LA.LUGARES + AR.LUGARES
LA.FUNDOS.update(AR.FUNDOS)
OBJETOS.update(AR.OBJETOS)
BASE_SOMBRA.update(AR.BASE_SOMBRA)
# cocegas (C 08/12): robo, mesinha e balao com cerebro: aquarela_cocegas.py (usa o lugar apto)
from estilos import aquarela_cocegas as CG     # noqa: E402
OBJETOS.update(CG.OBJETOS)
BASE_SOMBRA.update(CG.BASE_SOMBRA)
_frente_orig = LA.frente


def _frente_ar(ctx, t, cena):
    return AR.frente(ctx, t, cena) or _frente_orig(ctx, t, cena)


LA.frente = _frente_ar
# bico-de-papagaio (M 11/12, Poinsettia Day): aquarela_poinsettia.py (usa o lugar apto)
from estilos import aquarela_poinsettia as PO   # noqa: E402
OBJETOS.update(PO.OBJETOS)
BASE_SOMBRA.update(PO.BASE_SOMBRA)
# solsticio (C 13/12): saida do escritorio, skyline de NY e quarto as 7h: aquarela_solsticio.py
from estilos import aquarela_solsticio as SO   # noqa: E402
LA.LUGARES = LA.LUGARES + SO.LUGARES
LA.FUNDOS.update(SO.FUNDOS)
OBJETOS.update(SO.OBJETOS)
BASE_SOMBRA.update(SO.BASE_SOMBRA)
# lista de Natal 'delulu' (M 15/12): geladeira, lista, 4 caixinhas e guardanapo: aquarela_lista.py (usa a cozinha_inverno)
from estilos import aquarela_lista as LI   # noqa: E402
OBJETOS.update(LI.OBJETOS)
BASE_SOMBRA.update(LI.BASE_SOMBRA)
_frente_ar2 = LA.frente


def _frente_so(ctx, t, cena):
    return SO.frente(ctx, t, cena) or _frente_ar2(ctx, t, cena)


LA.frente = _frente_so
