"""Estilo espaco_3d (3D -> 2D): espaco profundo com estrelas em 3 camadas de parallax, nebulosa, planeta de ANEL (esfera de gradiente, anel em elipse
partido em duas metades: a de tras antes do planeta, a da frente depois) e a Pipo de pe na superficie de uma lua (nada flutua: tem chao, crateras
e sombra de contato). A Pipo e' o modelo de sempre, com capacete de astronauta.
Lugares (cena["lugar"]): lua (padrao, cinza) | marte (ferrugem) | orbita (superficie azulada de gelo)."""
import math
import cairo
from estilos import comum as K
from estilos.comum import W, H, CHAO_Y, MARG, hexc, mix, escurece, clareia, elipse_sombra
from estilo import pts_elipse, path_suave

PALETA = ["#05061A", "#1B1650", "#6C4BD0", "#F2C27A", "#D98A4A", "#8FA3B8", "#E8ECF4", "#3FD0C9"]
FONTE = ("Orbitron", 700)
TRILHA = "procedural:ambiente_espaco"
SFX = {"whoosh": "procedural:whoosh", "riser": "procedural:riser", "ding": "procedural:ding", "pop": "procedural:pop", "click": "procedural:click",
       "zumbido": "procedural:zumbido", "tum": "procedural:tum", "vinheta": "procedural:vinheta"}
ACESSORIO_PIPO = "capacete_astronauta"
PREVIA = {"lugar": "lua", "objeto": {"tipo": "foguete_retro", "x": 0.80, "y": 0.78, "escala": 1.0},
          "pipo": {"x": 0.40, "y": 0.50, "escala": 0.9}, "sfx": [["ding", 0.4, 0.35], ["whoosh", 2.2, 0.3]]}
_SOLO = {"lua": ("#B9BEC9", "#8C93A3", "#5C6376"), "marte": ("#C9714A", "#9C4F32", "#6A3220"), "orbita": ("#A9C4DE", "#7C9CC0", "#4D6A91")}


def _estrelas(ctx, t):
    camadas = ((70, 1.4, 6, 0.55), (36, 2.4, 16, 0.8), (14, 3.6, 36, 1.0))   # (quantidade, raio, velocidade px/s, brilho): 3 camadas de parallax
    for c, (n, r, v, br) in enumerate(camadas):
        for i in range(n):
            x0 = (i * 211 + c * 97 + 31) % W; y = ((i * 137 + c * 53) % int(CHAO_Y - 80)) + 20
            x = (x0 - t * v) % W
            tw = 0.7 + 0.3 * math.sin(t * (1.5 + c) + i * 1.7)
            ctx.arc(x, y, r * (1.2 if c == 2 and i % 3 == 0 else 1), 0, math.tau)
            ctx.set_source_rgba(1, 0.97 if i % 2 else 0.88, 0.85 if i % 3 else 1, br * tw); ctx.fill()
            if c == 2:   # brilho em cruz nas mais proximas
                ctx.set_line_width(1.5); ctx.move_to(x - 9, y); ctx.line_to(x + 9, y); ctx.move_to(x, y - 9); ctx.line_to(x, y + 9); ctx.set_source_rgba(1, 1, 1, 0.35 * tw); ctx.stroke()


def _nebulosa(ctx, t):
    for (x, y, r, c) in ((250, 420, 520, (0.42, 0.25, 0.8)), (900, 950, 480, (0.15, 0.6, 0.7)), (520, 140, 420, (0.7, 0.25, 0.55))):
        g = cairo.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *c, 0.30); g.add_color_stop_rgba(1, *c, 0)
        ctx.set_source(g); ctx.rectangle(x - r, y - r, 2 * r, 2 * r); ctx.fill()


def _anel(ctx, cx, cy, rx, ry, rot, metade, esp=1.0):
    """Anel (aneis concentricos) em elipse inclinada; metade = 'tras' (parte de cima) ou 'frente' (parte de baixo)."""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.rectangle(-rx * 2, -ry * 2 if metade == "tras" else 0, rx * 4, ry * 2); ctx.clip()
    for k, (f, c, w) in enumerate(((1.0, "#E7C58A", 26), (0.9, "#C99A5E", 20), (0.8, "#F2DDB0", 14), (0.7, "#B8864F", 10))):
        ctx.save(); ctx.scale(1, ry / rx); ctx.arc(0, 0, rx * f, 0, math.tau); ctx.restore()
        ctx.set_source_rgba(*hexc(c), 0.92); ctx.set_line_width(w * esp); ctx.stroke()
    ctx.restore()


def _planeta(ctx, t, cx, cy, r):
    rot = math.radians(-16) + 0.01 * math.sin(t * 0.3)
    g = cairo.RadialGradient(cx, cy, r, cx, cy, r * 1.5); g.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.28); g.add_color_stop_rgba(1, 1, 0.7, 0.4, 0)   # halo
    ctx.set_source(g); ctx.arc(cx, cy, r * 1.5, 0, math.tau); ctx.fill()
    _anel(ctx, cx, cy, r * 1.9, r * 0.5, rot, "tras")
    ctx.save(); ctx.arc(cx, cy, r, 0, math.tau); ctx.clip()
    ctx.set_source_rgb(*hexc("#E2A25E")); ctx.paint()
    for k, (dy, h, c) in enumerate(((-0.65, 0.18, "#C9783F"), (-0.3, 0.14, "#F1C58A"), (0.05, 0.22, "#B86A3A"), (0.45, 0.16, "#E9B472"), (0.75, 0.2, "#A85B33"))):
        y = cy + dy * r + 6 * math.sin(t * 0.4 + k)
        ctx.rectangle(cx - r, y, 2 * r, h * r); ctx.set_source_rgba(*hexc(c), 0.75); ctx.fill()
    s = cairo.RadialGradient(cx - r * 0.45, cy - r * 0.5, r * 0.1, cx - r * 0.2, cy - r * 0.2, r * 1.35)       # luz de cima-esquerda; terminador escuro
    s.add_color_stop_rgba(0, 1, 1, 0.9, 0.28); s.add_color_stop_rgba(0.5, 0, 0, 0, 0); s.add_color_stop_rgba(1, 0.05, 0.02, 0.12, 0.82)
    ctx.set_source(s); ctx.paint(); ctx.restore()
    _anel(ctx, cx, cy, r * 1.9, r * 0.5, rot, "frente")
    # sombra do planeta no anel nao e' necessaria: o planeta cobre; lua pequena em orbita
    mx, my = cx - r * 1.9 + 40 * math.cos(t * 0.2), cy + r * 1.05 + 10 * math.sin(t * 0.2)
    g = cairo.RadialGradient(mx - 10, my - 12, 4, mx, my, 44); g.add_color_stop_rgb(0, *hexc("#E8ECF4")); g.add_color_stop_rgb(1, *hexc("#6C7388"))
    ctx.set_source(g); ctx.arc(mx, my, 40, 0, math.tau); ctx.fill()


def _cratera(ctx, x, y, rx, cores):
    ry = rx * 0.32
    ctx.save(); ctx.translate(x, y)
    ctx.save(); ctx.scale(1, ry / rx); ctx.arc(0, 0, rx, 0, math.tau); ctx.restore(); ctx.set_source_rgb(*hexc(cores[2])); ctx.fill()           # interior escuro
    ctx.save(); ctx.scale(1, ry / rx); ctx.arc(0, 0, rx * 0.8, math.radians(10), math.radians(170)); ctx.restore(); ctx.set_source_rgba(*hexc(cores[1]), 0.9); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.scale(1, ry / rx); ctx.arc(0, 0, rx, math.radians(190), math.radians(350)); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(4); ctx.stroke()   # borda iluminada
    ctx.restore()


def fundo(ctx, t, cena):
    lugar = (cena.get("lugar") or "lua")
    if str(lugar).startswith("quarto"):      # C 09/12 (Voyager): quarto a noite com janela de estrelas (estilos/espaco_quarto.py)
        import estilos.espaco_quarto as EQ
        return EQ.fundo_quarto(ctx, t, cena)
    if str(lugar).startswith("espaco"):      # vacuo profundo, sem chao
        import estilos.espaco_quarto as EQ
        return EQ.fundo_espaco(ctx, t, cena)
    solo = _SOLO.get(lugar if lugar in _SOLO else "lua")
    K.gradiente_v(ctx, -MARG, H + MARG, "#04051A", "#1C1450")
    _nebulosa(ctx, t); _estrelas(ctx, t)
    if int(t * 0.5) % 5 == 3:   # estrela cadente de vez em quando
        p = (t * 0.5) % 1.0
        x, y = 900 - p * 700, 200 + p * 300
        ctx.move_to(x, y); ctx.line_to(x + 130, y - 55); ctx.set_source_rgba(1, 1, 1, 0.7 * (1 - p)); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    _planeta(ctx, t, 700, 560, 210)
    # superficie: disco enorme (horizonte curvo) com degrade, crateras e pedras
    R_ = 3200; topo = CHAO_Y - 70
    ctx.save(); ctx.arc(W / 2, topo + R_, R_, 0, math.tau); ctx.clip()
    g = cairo.LinearGradient(0, topo, 0, H + MARG); g.add_color_stop_rgb(0, *hexc(solo[0])); g.add_color_stop_rgb(0.25, *hexc(solo[1])); g.add_color_stop_rgb(1, *hexc(solo[2]))
    ctx.set_source(g); ctx.paint()
    ctx.set_source_rgba(1, 1, 1, 0.0)
    K.aplica_grao(ctx, 0.5)
    for i, (x, y, r) in enumerate(((140, CHAO_Y + 120, 120), (840, CHAO_Y + 230, 150), (430, CHAO_Y + 360, 90), (160, CHAO_Y + 520, 170), (900, CHAO_Y + 640, 110),
                                   (620, CHAO_Y + 90, 60), (450, CHAO_Y + 620, 130))):
        _cratera(ctx, x, y, r, solo)
    for i in range(14):   # pedrinhas
        x = (i * 157 + 70) % W; y = CHAO_Y + 40 + (i * 89) % 560; r = 8 + (i * 7) % 16
        ctx.save(); ctx.translate(x + 5, y + 5); ctx.scale(1, 0.5); ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); ctx.restore()
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.75); ctx.arc(0, 0, r, 0, math.tau); ctx.set_source_rgb(*hexc(solo[1])); ctx.fill(); ctx.restore()
    ctx.restore()
    # brilho da borda da atmosfera do horizonte
    ctx.save(); ctx.arc(W / 2, topo + R_, R_, math.radians(262), math.radians(278)); ctx.set_source_rgba(0.7, 0.8, 1, 0.5); ctx.set_line_width(5); ctx.stroke(); ctx.restore()


def pos_camada(ctx, t, camada, cena=None):
    if camada == "fundo":
        K.vinheta(ctx, 0.45, (0.0, 0.0, 0.08))
    elif camada == "primeiro_plano":
        ctx.save(); ctx.rectangle(-MARG, H * 0.86, W + 2 * MARG, H); ctx.clip(); K.vinheta(ctx, 0.35, (0.0, 0.0, 0.06)); ctx.restore()


# ---------------- objeto da previa: foguete retro de pe sobre 3 pernas, com escotilha, aletas e chama apagada (apoiado na superficie)
def foguete_retro(ctx, st, t, pal, seed):
    ctx.save()
    ctx.save(); ctx.translate(40, 8); ctx.scale(1, 0.25); ctx.arc(0, 0, 120, 0, math.tau); ctx.restore(); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill()
    ctx.restore(); ctx.save()
    for s in (-1, 1):   # pernas
        ctx.move_to(s * 40, -110); ctx.line_to(s * 105, -4); ctx.set_source_rgb(*hexc("#5C6376")); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.save(); ctx.translate(s * 108, -2); ctx.scale(1, 0.4); ctx.arc(0, 0, 22, 0, math.tau); ctx.restore(); ctx.set_source_rgb(*hexc("#3A4054")); ctx.fill()
    for s in (-1, 1):   # aletas
        ctx.move_to(s * 56, -150); ctx.line_to(s * 120, -60); ctx.line_to(s * 120, -170); ctx.line_to(s * 56, -290); ctx.close_path()
        ctx.set_source_rgb(*hexc("#D9433F")); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#7A1F24")); ctx.set_line_width(5); ctx.stroke()
    corpo = [(-62, -90), (-70, -220), (-52, -340), (-22, -430), (0, -460), (22, -430), (52, -340), (70, -220), (62, -90)]
    path_suave(ctx, corpo, True)
    g = cairo.LinearGradient(-70, 0, 70, 0); g.add_color_stop_rgb(0, *hexc("#F4F6FB")); g.add_color_stop_rgb(0.65, *hexc("#D5DAE6")); g.add_color_stop_rgb(1, *hexc("#8E97AD"))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#2B3050")); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-41, -372); ctx.curve_to(-26, -430, -10, -450, 0, -462); ctx.curve_to(10, -450, 26, -430, 41, -372); ctx.close_path()     # nariz vermelho
    ctx.set_source_rgb(*hexc("#D9433F")); ctx.fill()
    ctx.arc(0, -290, 30, 0, math.tau); ctx.set_source_rgb(*hexc("#2B3050")); ctx.fill()                                                       # escotilha
    ctx.arc(0, -290, 22, 0, math.tau); ctx.set_source_rgb(*hexc("#7FD1F0")); ctx.fill(); ctx.arc(-7, -298, 7, 0, math.tau); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
    ctx.rectangle(-66, -180, 132, 14); ctx.set_source_rgb(*hexc("#D9433F")); ctx.fill()
    ctx.move_to(-46, -90); ctx.line_to(-34, -66); ctx.line_to(34, -66); ctx.line_to(46, -90); ctx.close_path(); ctx.set_source_rgb(*hexc("#3A4054")); ctx.fill()   # bocal
    ctx.restore()
    return {"corpo": (-125, -465, 125, 0)}


OBJETOS = {"foguete_retro": foguete_retro}
BASE_SOMBRA = {"foguete_retro": (0, 150)}


# objetos e lugares `quarto`/`espaco` do C 09/12 (Voyager 1 a um dia-luz)
import estilos.espaco_quarto as _EQ
OBJETOS.update(_EQ.OBJETOS)
BASE_SOMBRA.update(_EQ.BASE_SOMBRA)
