"""Estilo teatro_sombras (Lotte Reiniger): tela translucida acesa por tras (laranja quente, luz tremulando), silhuetas pretas recortadas
em planos (os de tras mais claros), cortina de palco nas bordas, tablado de madeira escura na frente. A Pipo e' o modelo de sempre
(colorida, na frente da tela); so ganha a coroa de papelao preto. Lugares (cena["lugar"]): floresta (padrao), castelo, cidade, noite."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, mix
from estilo import INK, pts_elipse, path_suave

PALETA = ["#FFD27A", "#F29B3A", "#C9631E", "#2A1A14", "#0E0A0C", "#7A1F2B", "#4A1018", "#3B2418"]
FONTE = ("Fredoka", 700)
TRILHA = "procedural:ambiente_sombras"
SFX = {"tecido": "procedural:folha", "cortina": "procedural:folha", "vareta": "procedural:click", "luz": "procedural:zumbido",
       "sino": "procedural:ding", "revela": "procedural:whoosh", "vento": "procedural:whoosh", "pop": "procedural:pop",
       "thump": "procedural:thump", "risco": "procedural:riscar", "pagina": "procedural:pagina_pop", "entra": "procedural:pagina_pop"}
ACESSORIO_PIPO = "coroa_papelao"
PREVIA = {"lugar": "floresta", "objeto": {"tipo": "lamparina_sombras", "x": 0.80, "y": 0.80, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["cortina", 0.1, 0.5], ["sino", 1.9, 0.35]]}

TOPO_TELA = 130          # a tela vai de y=TOPO_TELA ate o tablado (CHAO_Y)
ORIGEM_LUZ = (W / 2, CHAO_Y - 380)


def _luz(t):
    """Tremor da chama: oscilacao lenta + cintilacao rapida (0,9 a 1,1)."""
    return 1.0 + 0.045 * math.sin(t * 7.3) + 0.03 * math.sin(t * 13.1 + 1.7) + 0.025 * math.sin(t * 2.1)


def _tela(ctx, t, tipo):
    """Papel translucido aceso por tras: centro claro e amarelado, bordas laranja queimado."""
    l = _luz(t)
    c_ext, c_mid, c_int = ("#8E3A12", "#D9701F", "#FFE3A0") if tipo != "noite" else ("#2A1630", "#7A3A44", "#E8A56A")
    g = cairo.RadialGradient(ORIGEM_LUZ[0] + 20 * math.sin(t * 3.1), ORIGEM_LUZ[1], 40, ORIGEM_LUZ[0], ORIGEM_LUZ[1], 1150 * l)
    g.add_color_stop_rgb(0, *hexc(c_int)); g.add_color_stop_rgb(0.42, *hexc(c_mid)); g.add_color_stop_rgb(1, *hexc(c_ext))
    ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CHAO_Y + MARG); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.rectangle(-MARG, -MARG, W + 2 * MARG, CHAO_Y + MARG); ctx.clip(); K.aplica_grao(ctx, 0.5); ctx.restore()


def _sil(ctx, pts, cor, suave=True):
    ctx.save()
    K._caminho(ctx, pts, suave); ctx.set_source_rgb(*hexc(cor) if isinstance(cor, str) else cor); ctx.fill()
    ctx.restore()


def _arvore(ctx, x, base, h, cor, seed):
    """Pinheiro recortado (camadas de pontas) com tronco."""
    w = h * 0.34
    _sil(ctx, [(x - 7, base), (x - 7, base - h * 0.22), (x + 7, base - h * 0.22), (x + 7, base)], cor, False)
    pts = []
    n = 5
    for i in range(n):
        y = base - h * (0.16 + 0.8 * i / n); ww = w * (1 - i / (n + 0.6))
        pts.append((x - ww, y)); pts.append((x - ww * 0.45, y - 8))
    pts.append((x, base - h))
    for i in reversed(range(n)):
        y = base - h * (0.16 + 0.8 * i / n); ww = w * (1 - i / (n + 0.6))
        pts.append((x + ww * 0.45, y - 8)); pts.append((x + ww, y))
    _sil(ctx, pts, cor, False)


def _torre(ctx, x, base, w, h, cor):
    pts = [(x, base), (x, base - h), (x - 10, base - h), (x - 10, base - h - 36), (x + 6, base - h - 36), (x + 6, base - h - 20),
           (x + w * 0.33, base - h - 20), (x + w * 0.33, base - h - 36), (x + w * 0.66, base - h - 36), (x + w * 0.66, base - h - 20),
           (x + w + 10, base - h - 20), (x + w + 10, base - h), (x + w, base - h), (x + w, base)]
    _sil(ctx, pts, cor, False)
    _sil(ctx, [(x - 16, base - h - 36), (x + w / 2, base - h - 150), (x + w + 16, base - h - 36)], cor, False)   # telhado pontudo


def _janela_luz(ctx, x, y, w, h, t, seed):
    """Abertura recortada na silhueta: a luz da tela passa (retangulo arredondado)."""
    l = 0.85 + 0.15 * math.sin(t * 5 + seed)
    ctx.save(); ctx.translate(x, y)
    ctx.move_to(0, h); ctx.line_to(0, w / 2); ctx.curve_to(0, 0, w, 0, w, w / 2); ctx.line_to(w, h); ctx.close_path()
    ctx.set_source_rgba(1, 0.88, 0.55, l); ctx.fill(); ctx.restore()


def _colinas(ctx, y_base, y_topo, fase, cor):
    _sil(ctx, K.colina(-MARG, W + MARG, y_base, y_topo, fase), cor)


def _fundo_lugar(ctx, t, tipo):
    base = CHAO_Y - 2
    # plano de tras: claro (tela atras, vista por camadas de papel de seda)
    _colinas(ctx, base, base - 420, 0.4, "#7A3A1A" if tipo != "noite" else "#3A2038")
    if tipo == "castelo":
        _torre(ctx, 640, base - 60, 120, 380, "#3A1B0C"); _torre(ctx, 860, base - 60, 90, 260, "#3A1B0C")
        _sil(ctx, [(600, base - 60), (600, base - 300), (960, base - 300), (960, base - 60)], "#3A1B0C", False)
        _janela_luz(ctx, 690, base - 250, 44, 80, t, 1); _janela_luz(ctx, 880, base - 190, 34, 60, t, 2)
    elif tipo == "cidade":
        for i, (x, w, h) in enumerate(((-30, 150, 360), (140, 120, 480), (280, 160, 330), (470, 110, 520), (600, 170, 400), (790, 130, 460), (940, 170, 340))):
            _sil(ctx, [(x, base - 50), (x, base - 50 - h), (x + w, base - 50 - h), (x + w, base - 50)], "#2E1608", False)
            _sil(ctx, [(x - 10, base - 50 - h), (x + w / 2, base - 50 - h - 70), (x + w + 10, base - 50 - h)], "#2E1608", False)
            for j in range(int(h // 110)):
                _janela_luz(ctx, x + 24 + (j % 2) * 44, base - 50 - h + 60 + j * 100, 28, 46, t, i * 7 + j)
    else:   # floresta / noite
        for i, x in enumerate((60, 240, 470, 700, 900, 1040)):
            _arvore(ctx, x, base - 40, 420 + (i * 83) % 160, "#4A210C" if tipo != "noite" else "#2C1830", i)
    # plano da frente: preto puro
    cor_f = "#0E0A0C"
    if tipo == "floresta" or tipo == "noite":
        for i, x in enumerate((-10, 190, 520, 820, 1070)):
            _arvore(ctx, x, base + 6, 560 + (i * 131) % 260, cor_f, i + 9)
    elif tipo == "castelo":
        for k in range(8):   # muralha com ameias na frente
            _sil(ctx, [(k * 150 - 20, base), (k * 150 - 20, base - 120), (k * 150 + 20, base - 120), (k * 150 + 20, base - 150),
                       (k * 150 + 60, base - 150), (k * 150 + 60, base - 120), (k * 150 + 130, base - 120), (k * 150 + 130, base)], cor_f, False)
    else:
        for k in range(6):   # postes e telhados baixos
            x = k * 200 + 30
            _sil(ctx, [(x, base), (x, base - 150), (x + 70, base - 215), (x + 140, base - 150), (x + 140, base)], cor_f, False)
    _sil(ctx, [(-MARG, base - 10), (W + MARG, base - 10), (W + MARG, base + 20), (-MARG, base + 20)], cor_f, False)   # linha do tablado na tela


def _tablado(ctx, t):
    """Tablado de madeira escura na frente da tela, iluminado pela borda da luz."""
    K.gradiente_v(ctx, CHAO_Y, H + MARG, "#4A2A18", "#1E120B")
    ctx.save(); ctx.rectangle(-MARG, CHAO_Y, W + 2 * MARG, H); ctx.clip()
    g = cairo.RadialGradient(W / 2, CHAO_Y, 20, W / 2, CHAO_Y, 760)
    g.add_color_stop_rgba(0, 1, 0.62, 0.22, 0.42 * _luz(t)); g.add_color_stop_rgba(1, 1, 0.62, 0.22, 0)
    ctx.set_source(g); ctx.paint()
    for k in range(1, 7):   # tabuas
        y = CHAO_Y + k * (H - CHAO_Y) / 6.5
        ctx.move_to(-MARG, y); ctx.line_to(W + MARG, y); ctx.set_source_rgba(0.05, 0.02, 0.01, 0.45); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    ctx.rectangle(-MARG, CHAO_Y - 8, W + 2 * MARG, 12); ctx.set_source_rgb(*hexc("#2A1A10")); ctx.fill()   # moldura da tela


def fundo(ctx, t, cena):
    lugar = cena.get("lugar") or "floresta"
    tipo = {"castelo": "castelo", "cidade": "cidade", "rua": "cidade", "noite": "noite", "quarto": "cidade"}.get(lugar, "floresta")
    _tela(ctx, t, tipo)
    _fundo_lugar(ctx, t, tipo)
    _tablado(ctx, t)


def _cortina_lado(ctx, x0, x1, topo, base, lado, t):
    """Cortina de veludo com pregas (listras verticais) e franja; lado=-1 esquerda, 1 direita."""
    w = abs(x1 - x0)
    g = cairo.LinearGradient(x0, 0, x1, 0)
    g.add_color_stop_rgb(0, *hexc("#4A1018")); g.add_color_stop_rgb(0.5, *hexc("#8B2433")); g.add_color_stop_rgb(1, *hexc("#3A0C14"))
    ctx.rectangle(min(x0, x1), topo, w, base - topo); ctx.set_source(g); ctx.fill()
    n = 6
    for i in range(n):
        x = min(x0, x1) + w * (i + 0.5) / n + 4 * math.sin(t * 0.8 + i)
        ctx.move_to(x, topo); ctx.line_to(x - lado * 8, base)
        ctx.set_source_rgba(0.1, 0.0, 0.02, 0.35); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(x + 9, topo); ctx.line_to(x + 9 - lado * 8, base)
        ctx.set_source_rgba(1, 0.5, 0.45, 0.14); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(min(x0, x1), base - 14, w, 14); ctx.set_source_rgb(*hexc("#D9A441")); ctx.fill()   # franja dourada


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.35, (0.06, 0.02, 0.02))
    elif camada == "primeiro_plano":
        # cortinas nas bordas (laterais estreitas) e sanefa no topo; nada cobre a Pipo (x 0,2 a 0,7)
        _cortina_lado(ctx, -MARG, 105, -MARG, CHAO_Y + 10, -1, t)
        _cortina_lado(ctx, W - 105, W + MARG, -MARG, CHAO_Y + 10, 1, t)
        ctx.rectangle(-MARG, -MARG, W + 2 * MARG, TOPO_TELA + MARG - 40); ctx.set_source_rgb(*hexc("#4A1018")); ctx.fill()
        pts = [(-MARG, TOPO_TELA - 40)]
        for i in range(12):
            for a in range(0, 181, 30):
                pts.append((-MARG + (i + 0.5 - 0.5 * math.cos(math.radians(a))) * (W + 2 * MARG) / 12, TOPO_TELA - 40 + math.sin(math.radians(a)) * 46))
        pts.append((W + MARG, TOPO_TELA - 40)); pts.append((W + MARG, -MARG)); pts.append((-MARG, -MARG))
        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); ctx.set_source_rgb(*hexc("#7A1F2B")); ctx.fill()
        ctx.rectangle(-MARG, TOPO_TELA - 52, W + 2 * MARG, 12); ctx.set_source_rgb(*hexc("#D9A441")); ctx.fill()
        ctx.save(); ctx.rectangle(-MARG, CHAO_Y, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.3, (0.04, 0.01, 0.0)); ctx.restore()


# ---------------- objeto da previa: lamparina de oleo (a fonte da luz), apoiada no tablado
def lamparina_sombras(ctx, st, t, pal, seed):
    l = _luz(t)
    ctx.save()
    g = cairo.RadialGradient(0, -150, 4, 0, -150, 220 * l)   # halo da chama
    g.add_color_stop_rgba(0, 1, 0.85, 0.4, 0.55); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    ctx.set_source(g); ctx.arc(0, -150, 230, 0, math.tau); ctx.fill()
    corpo = [(-62, 0), (-78, -60), (-48, -120), (48, -120), (78, -60), (62, 0)]
    ctx.save(); ctx.translate(10, 8); path_suave(ctx, corpo, True); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); ctx.restore()
    path_suave(ctx, corpo, True); ctx.set_source_rgb(*hexc("#B8741F")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(-28, -62, 12, 0, math.tau); ctx.set_source_rgba(1, 0.9, 0.6, 0.45); ctx.fill()   # brilho do metal
    ctx.rectangle(-70, -10, 140, 14); ctx.set_source_rgb(*hexc("#7A4A12")); ctx.fill()        # base
    ctx.rectangle(-18, -138, 36, 20); ctx.set_source_rgb(*hexc("#7A4A12")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()   # bico
    # vidro da chamine (translucido) + chama tremulando
    ctx.rectangle(-30, -230, 60, 96); ctx.set_source_rgba(1, 0.95, 0.8, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    h = 62 * (0.9 + 0.1 * math.sin(t * 9)); x = 5 * math.sin(t * 6)
    ctx.move_to(0, -140); ctx.curve_to(-22, -160, -10, -190, x, -140 - h); ctx.curve_to(10 + x, -190, 22, -160, 0, -140)
    ctx.set_source_rgb(*hexc("#FFB23C")); ctx.fill()
    ctx.move_to(0, -142); ctx.curve_to(-9, -156, -4, -170, x * 0.6, -142 - h * 0.55); ctx.curve_to(5, -170, 9, -156, 0, -142)
    ctx.set_source_rgb(*hexc("#FFF3B0")); ctx.fill()
    ctx.move_to(-30, -230); ctx.curve_to(-30, -250, 30, -250, 30, -230); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    return {"corpo": (-80, -250, 80, 0)}


OBJETOS = {"lamparina_sombras": lamparina_sombras}
BASE_SOMBRA = {"lamparina_sombras": (0, 90)}
