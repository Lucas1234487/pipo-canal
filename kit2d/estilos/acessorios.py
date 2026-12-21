"""Acessorios da Pipo: UM objeto do estilo/da historia desenhado POR CIMA do mesmo modelo da Pipo.
A Pipo nunca muda de forma, cor ou traco; so ganha o acessorio.

desenhar(ctx, nome, ancora_cabeca, escala): ctx ja esta no sistema local da Pipo (origem no centro do corpo, y negativo = para cima).
ancora_cabeca = (x, y) do TOPO da cabeca (ancora_pipo(st, t) calcula). Cada agente acrescenta os acessorios dos estilos dele em ACESSORIOS.
"""
import math
import cairo
from estilo import INK, hexc, escurece, clareia, path_suave, pts_elipse, forma, traco

_ULT = [None, -258]
TOPO_ESPIGA = (0, -258)   # onde assenta um chapeu na espiga (acima dos olhos, sobre o cabelo de milho)
TOPO_PIPOCA = (0, -262)


def ancora_pipo(st, t=0.0):
    """Topo da cabeca no sistema local da Pipo (espiga ou pipoca estourada)."""
    if st.get("forma") == "pipoca" or (st.get("_estouro") is not None and t >= st["_estouro"]):
        return TOPO_PIPOCA
    return TOPO_ESPIGA


def _sombra_chapeu(ctx, x, y, rx, ry, a=0.28):
    """Sombra do chapeu na cabeca (faixa escura suave logo abaixo da aba)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, *INK, a); g.add_color_stop_rgba(1, *INK, 0)
    ctx.set_source(g); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.fill(); ctx.restore()


def chapeu_papel(ctx, escala):
    """Chapeu de jornal dobrado (picos e aba virada): a cara do papel_recortado. Origem = topo da cabeca."""
    papel, vinco, sombra = hexc("#F4EBD0"), hexc("#D9CBA4"), hexc("#E4D6AE")
    _sombra_chapeu(ctx, 0, 10, 135, 24)
    pico = [(-132, -22), (0, -132), (132, -22)]
    ctx.save(); ctx.translate(10, 12); path_suave(ctx, pico + [(146, 6), (-146, 6)], True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, pico, papel, sombra=False, lw=5, seed=71, amp=0.5)
    forma(ctx, [(0, -132), (132, -22), (44, -22)], sombra, sombra=False, lw=4, seed=72, amp=0.4)   # lado em sombra da dobra
    forma(ctx, [(-146, 6), (146, 6), (132, -26), (-132, -26)], clareia(papel, 0.15), sombra=False, lw=5, seed=73, amp=0.4)   # aba virada
    traco(ctx, [(-142, -10), (142, -10)], lw=3, cor=vinco, seed=74, amp=0.2)
    traco(ctx, [(0, -124), (-40, -26)], lw=3, cor=vinco, seed=75, amp=0.2)                          # vinco do jornal


def chapeu_detetive(ctx, escala):
    """Chapeu de detetive (fedora cinza com fita vermelha). Origem = topo da cabeca."""
    feltro, aba = hexc("#6E6A72"), hexc("#55515A")
    _sombra_chapeu(ctx, 0, 6, 135, 28, 0.32)
    ctx.save(); ctx.translate(8, 10); path_suave(ctx, pts_elipse(0, -6, 150, 28, 22)); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, pts_elipse(0, -6, 150, 28, 22), aba, sombra=False, lw=5, seed=75, amp=0.5)                    # aba larga
    copa = [(-86, -10), (-80, -92), (-40, -118), (0, -108), (40, -118), (80, -92), (86, -10)]
    forma(ctx, copa, feltro, sombra=False, lw=5, seed=76, amp=0.5)
    traco(ctx, [(-34, -112), (0, -90), (34, -112)], lw=4, cor=escurece(feltro, 0.2), seed=77, amp=0.2)       # vinco da copa
    forma(ctx, [(-86, -22), (86, -22), (84, -48), (-84, -48)], hexc("#B2362B"), sombra=False, lw=4, seed=78, amp=0.4)   # fita


def chapeu_pirata(ctx, escala):
    """Tricornio de pirata (preto com debrum dourado e pena). Origem = topo da cabeca."""
    preto, ouro = hexc("#2A2430"), hexc("#E2B13C")
    _sombra_chapeu(ctx, 0, 6, 135, 26, 0.34)
    tri = [(-150, -8), (-96, -64), (-50, -78), (0, -112), (50, -78), (96, -64), (150, -8), (96, -30), (0, -22), (-96, -30)]
    ctx.save(); ctx.translate(8, 10); path_suave(ctx, tri, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, tri, preto, sombra=False, lw=5, seed=79, amp=0.5)
    traco(ctx, [(-150, -8), (-96, -30), (0, -22), (96, -30), (150, -8)], lw=7, cor=ouro, seed=80, amp=0.3)   # debrum dourado
    ctx.save(); ctx.translate(0, -58)                                                                        # caveira simples
    forma(ctx, pts_elipse(0, -6, 17, 15, 12), hexc("#F4EBD0"), sombra=False, lw=3, seed=81, amp=0.2)
    for sx in (-6, 6):
        forma(ctx, pts_elipse(sx, -8, 4, 4.5, 8), preto, sombra=False, lw=1, seed=82, amp=0)
    ctx.restore()
    traco(ctx, [(84, -60), (122, -108), (150, -96)], lw=7, cor=hexc("#C8362A"), seed=83, amp=0.5)            # pena


def lanterna_cabeca(ctx, escala):
    """Capacete de lanterna de cabeca (cinza com lampada e feixe fraco): VHS / lenda urbana. Cobre as pontas do cabelo de milho."""
    ferro, aba = hexc("#5A6468"), hexc("#3F484C")
    ctx.translate(0, 18)
    _sombra_chapeu(ctx, 0, 8, 175, 28, 0.32)
    cupula = [(-172, 6), (-166, -70), (-120, -140), (-50, -176), (50, -176), (120, -140), (166, -70), (172, 6)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, cupula, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, cupula, ferro, sombra=False, lw=5, seed=91, amp=0.4)
    forma(ctx, [(-182, 14), (182, 14), (178, -14), (-178, -14)], aba, sombra=False, lw=5, seed=92, amp=0.3)          # aba
    traco(ctx, [(-110, -130), (0, -160), (110, -130)], lw=4, cor=clareia(ferro, 0.25), seed=93, amp=0.2)              # brilho
    forma(ctx, [(-168, -34), (168, -34), (166, -58), (-166, -58)], hexc("#2A3033"), sombra=False, lw=3, seed=94, amp=0.2)   # elastico
    ctx.save(); ctx.translate(0, -74)                                                                               # lanterna na frente
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 120); g.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.45); g.add_color_stop_rgba(1, 1, 0.97, 0.7, 0)
    ctx.set_source(g); ctx.arc(0, 0, 120, 0, 6.2832); ctx.fill()
    forma(ctx, pts_elipse(0, 0, 38, 30, 16), hexc("#2A3033"), sombra=False, lw=4, seed=95, amp=0.2)
    forma(ctx, pts_elipse(0, 0, 25, 20, 14), hexc("#FFF4B0"), sombra=False, lw=3, seed=96, amp=0.1)
    ctx.restore()


def capelo(ctx, escala):
    """Capelo de formatura (quadrado preto, botao e borla dourada) sobre uma calota que cobre as pontas do cabelo: giz_lousa / explicacao."""
    azul, topo = hexc("#2B3552"), hexc("#222B44")
    ctx.translate(0, 16)
    _sombra_chapeu(ctx, 0, 8, 170, 26, 0.32)
    calota = [(-150, 8), (-146, -48), (-100, -82), (0, -92), (100, -82), (146, -48), (150, 8)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, calota, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, calota, azul, sombra=False, lw=5, seed=101, amp=0.3)
    losango = [(-215, -78), (0, -130), (215, -78), (0, -26)]
    ctx.save(); ctx.translate(8, 12); ctx.move_to(*losango[0]); [ctx.line_to(*q) for q in losango[1:]]; ctx.close_path(); ctx.set_source_rgba(*INK, 0.28); ctx.fill(); ctx.restore()
    forma(ctx, losango, topo, sombra=False, lw=5, seed=102, amp=0.2)
    forma(ctx, [(-215, -78), (0, -26), (0, -14), (-215, -64)], escurece(topo, 0.3), sombra=False, lw=4, seed=103, amp=0.2)   # espessura
    forma(ctx, [(0, -26), (215, -78), (215, -64), (0, -14)], escurece(topo, 0.4), sombra=False, lw=4, seed=104, amp=0.2)
    traco(ctx, [(0, -78), (110, -112 + 22), (150, -70), (160, -20)], lw=5, cor=hexc("#E2B13C"), seed=105, amp=0.3)   # cordao da borla
    forma(ctx, [(150, -22), (174, -22), (180, 20), (144, 20)], hexc("#E2B13C"), sombra=False, lw=4, seed=106, amp=0.3)   # borla
    forma(ctx, pts_elipse(0, -78, 13, 9, 10), hexc("#E2B13C"), sombra=False, lw=3, seed=107, amp=0.1)                  # botao


def chapeu_conto(ctx, escala):
    """Chapeu pontudo de conto de fadas (azul com estrelas e aba larga, ponta caida): cobre as pontas do cabelo de milho."""
    azul, aba = hexc("#4A5FB0"), hexc("#3A4C94")
    ctx.translate(0, 14)
    _sombra_chapeu(ctx, 0, 8, 185, 28, 0.32)
    cone = [(-120, 0), (-90, -90), (-40, -200), (10, -290), (50, -330), (86, -300), (60, -230), (70, -130), (120, 0)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, [(-190, 8), (0, -22), (190, 8), (0, 30)], True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, pts_elipse(0, 6, 190, 30, 24), aba, sombra=False, lw=5, seed=111, amp=0.4)
    forma(ctx, cone, azul, sombra=False, lw=5, seed=112, amp=0.4)
    forma(ctx, [(-116, -12), (116, -12), (112, -40), (-112, -40)], hexc("#E2B13C"), sombra=False, lw=4, seed=113, amp=0.3)   # fita dourada
    for x, y, r in ((-40, -110, 13), (40, -160, 11), (-10, -220, 10), (62, -70, 9)):
        p = [(x + (r if i % 2 == 0 else r * 0.42) * math.sin(math.pi * i / 5), y - (r if i % 2 == 0 else r * 0.42) * math.cos(math.pi * i / 5)) for i in range(10)]
        forma(ctx, p, hexc("#FFE98A"), sombra=False, lw=2, seed=114, amp=0)


def coroa_papelao(ctx, escala):
    """Coroa de papelao preto recortado (teatro de sombras): picos e bolinhas vazadas por onde passa a luz. Cobre o cabelo de milho."""
    preto, luz = hexc("#14100F"), hexc("#FFB23C")
    ctx.translate(0, 34); ctx.scale(1.3, 1.0)
    _sombra_chapeu(ctx, 0, 8, 150, 24, 0.3)
    base = [(-130, 6), (-132, -50), (-96, -112), (-62, -62), (-32, -150), (0, -70), (32, -150), (62, -62), (96, -112), (132, -50), (130, 6)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, base, False); ctx.close_path(); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    ctx.move_to(*base[0]); [ctx.line_to(*p) for p in base[1:]]; ctx.close_path()
    ctx.set_source_rgb(*preto); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    for x in (-80, -40, 0, 40, 80):   # furos redondos recortados: a luz passa
        ctx.arc(x, -22, 9, 0, 2 * math.pi); ctx.set_source_rgb(*luz); ctx.fill()
    ctx.rectangle(-130, -4, 260, 10); ctx.set_source_rgb(*hexc("#2A2220")); ctx.fill()
    for x, y in ((-96, -112), (96, -112), (-32, -150), (32, -150)):   # bolinhas nas pontas
        ctx.arc(x, y, 6, 0, 2 * math.pi); ctx.set_source_rgb(*luz); ctx.fill()


def capuz_heroi(ctx, escala):
    """Capuz de heroi de HQ (vermelho com orelhas pontudas e raio amarelo): cobre o cabelo de milho. Origem = topo da cabeca."""
    verm, ouro = hexc("#D62839"), hexc("#FFD43B")
    ctx.translate(0, 40); ctx.scale(1.25, 1.0)
    _sombra_chapeu(ctx, 0, 8, 150, 24, 0.3)
    capuz = [(-128, 8), (-136, -46), (-120, -112), (-100, -170), (-70, -112), (-30, -128), (30, -128), (70, -112), (100, -170), (120, -112), (136, -46), (128, 8)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, capuz, False); ctx.close_path(); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    ctx.move_to(*capuz[0]); [ctx.line_to(*p) for p in capuz[1:]]; ctx.close_path()
    ctx.set_source_rgb(*verm); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    ctx.move_to(-128, 8); ctx.curve_to(-60, 30, 60, 30, 128, 8); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()   # borda de baixo do capuz
    raio = [(10, -112), (-26, -58), (-4, -58), (-18, -12), (28, -72), (4, -72), (24, -112)]
    ctx.move_to(*raio[0]); [ctx.line_to(*p) for p in raio[1:]]; ctx.close_path()
    ctx.set_source_rgb(*ouro); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()


def boina_pintor(ctx, escala):
    """Boina de pintor (vinho, com cabinho e manchas de tinta): disco achatado e inclinado que cobre o cabelo de milho."""
    vinho = hexc("#8E2F4A")
    ctx.translate(0, 38); ctx.rotate(math.radians(-6))
    _sombra_chapeu(ctx, 0, 10, 160, 22, 0.3)
    boina = [(-170, 6), (-176, -30), (-140, -84), (-70, -118), (20, -124), (110, -104), (166, -56), (176, -14), (150, 12), (60, 22), (-60, 22)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, boina, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, boina, vinho, sombra=False, lw=5, seed=131, amp=0.4)
    forma(ctx, [(-120, 6), (-120, -4), (120, -4), (120, 6), (60, 22), (-60, 22)], escurece(vinho, 0.25), sombra=False, lw=4, seed=132, amp=0.3)   # barra
    forma(ctx, [(16, -124), (24, -148), (40, -148), (42, -124)], escurece(vinho, 0.3), sombra=False, lw=4, seed=133, amp=0.2)                      # cabinho
    for x, y, r, c in ((-80, -62, 16, "#F7D56A"), (-30, -86, 11, "#7FB8E0"), (70, -70, 14, "#F2A7B8")):   # respingos de tinta
        forma(ctx, pts_elipse(x, y, r, r * 0.8, 10), hexc(c), sombra=False, lw=0, seed=134, amp=0.5)


def elmo_grego(ctx, escala):
    """Elmo de hoplita (bronze com cimeira vermelha e protetores de bochecha): cobre o cabelo de milho. Origem = topo da cabeca."""
    bronze, verm = hexc("#C98A3A"), hexc("#B3262E")
    ctx.translate(0, 44); ctx.scale(1.2, 1.04)
    _sombra_chapeu(ctx, 0, 10, 150, 24, 0.3)
    cimeira = [(-70, -150), (-40, -205), (0, -222), (40, -205), (70, -150), (40, -140), (0, -146), (-40, -140)]
    ctx.save(); ctx.translate(8, 10); path_suave(ctx, cimeira, True); ctx.set_source_rgba(*INK, 0.2); ctx.fill(); ctx.restore()
    forma(ctx, cimeira, verm, sombra=False, lw=5, seed=141, amp=0.4)
    cupula = [(-150, 14), (-158, -60), (-136, -140), (-70, -178), (0, -186), (70, -178), (136, -140), (158, -60), (150, 14), (100, 40), (-100, 40)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, cupula, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, cupula, bronze, sombra=False, lw=6, seed=142, amp=0.4)
    forma(ctx, [(-150, -6), (150, -6), (148, 14), (-148, 14)], escurece(bronze, 0.25), sombra=False, lw=4, seed=143, amp=0.2)   # aro
    traco(ctx, [(-100, -92), (-40, -128), (30, -136)], lw=6, cor=clareia(bronze, 0.4), seed=144, amp=0.2)                       # brilho


def gorro_lofi(ctx, escala):
    """Gorro de la lofi (lilas com barra canelada creme e pompom): cobre o cabelo de milho. Origem = topo da cabeca."""
    la, creme = hexc("#8C6BB1"), hexc("#F1E3C8")
    ctx.translate(0, 44); ctx.scale(1.2, 1.04)
    _sombra_chapeu(ctx, 0, 10, 150, 24, 0.3)
    cupula = [(-150, 14), (-158, -60), (-136, -140), (-70, -178), (0, -190), (70, -178), (136, -140), (158, -60), (150, 14), (100, 30), (-100, 30)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, cupula, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, cupula, la, sombra=False, lw=6, seed=151, amp=0.4)
    for x in range(-100, 101, 40):   # carreiras de trico
        traco(ctx, [(x * 0.9, -150), (x, -70), (x * 1.05, -30)], lw=3, cor=escurece(la, 0.18), seed=152 + x, amp=0.2)
    forma(ctx, [(-156, -34), (156, -34), (162, 24), (-162, 24)], creme, sombra=False, lw=6, seed=153, amp=0.3)   # barra
    for x in range(-132, 133, 22):
        traco(ctx, [(x, -28), (x, 18)], lw=3, cor=escurece(creme, 0.22), seed=154 + x, amp=0.1)
    forma(ctx, pts_elipse(0, -204, 30, 28, 14), creme, sombra=False, lw=5, seed=155, amp=0.8)                       # pompom


def capacete_astronauta(ctx, escala):
    """Capacete de astronauta: bolha de vidro translucida (a Pipo aparece inteira dentro), colar branco com faixa azul e antena. Origem = topo da cabeca."""
    ctx.save()
    ctx.translate(0, 96)
    g = cairo.RadialGradient(-50, -90, 10, 0, 0, 200); g.add_color_stop_rgba(0, 0.85, 0.95, 1, 0.34); g.add_color_stop_rgba(1, 0.55, 0.75, 1, 0.12)
    ctx.save(); ctx.scale(1, 1.1); ctx.arc(0, 0, 190, 0, math.tau); ctx.restore()
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(0.92, 0.97, 1, 0.9); ctx.set_line_width(7); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.set_line_width(9)      # reflexos
    ctx.arc(0, 0, 160, math.radians(205), math.radians(250)); ctx.stroke()
    ctx.set_line_width(6); ctx.arc(0, 0, 160, math.radians(262), math.radians(274)); ctx.stroke()
    ctx.restore()
    ctx.move_to(130, -90); ctx.line_to(150, -170); ctx.set_source_rgb(*hexc("#D9DEE8")); ctx.set_line_width(6); ctx.stroke()    # antena
    ctx.arc(150, -174, 10, 0, math.tau); ctx.set_source_rgb(*hexc("#E8433F")); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    forma(ctx, [(-170, 196), (170, 196), (176, 238), (0, 252), (-176, 238)], hexc("#E8ECF4"), sombra=False, lw=5, seed=161, amp=0.3)   # colar
    forma(ctx, [(-172, 214), (172, 214), (174, 226), (0, 238), (-174, 226)], hexc("#3F7FD9"), sombra=False, lw=2, seed=162, amp=0.1)


def capacete_obra(ctx, escala):
    """Capacete de obra (laranja com crista e aba): maquete / cidade. Cobre as pontas do cabelo de milho. Origem = topo da cabeca."""
    la, cl = hexc("#F28A1E"), hexc("#FFC66B")
    ctx.translate(0, 40); ctx.scale(1.2, 1.04)
    _sombra_chapeu(ctx, 0, 10, 160, 24, 0.3)
    cupula = [(-150, 14), (-156, -50), (-128, -130), (-60, -176), (0, -184), (60, -176), (128, -130), (156, -50), (150, 14), (100, 26), (-100, 26)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, cupula, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, cupula, la, sombra=False, lw=6, seed=171, amp=0.4)
    forma(ctx, [(-26, -182), (26, -182), (24, -100), (-24, -100)], cl, sombra=False, lw=4, seed=172, amp=0.2)          # crista central
    traco(ctx, [(-110, -118), (-60, -156)], lw=6, cor=clareia(la, 0.35), seed=173, amp=0.2)                            # brilho
    forma(ctx, [(-176, 12), (176, 12), (170, 34), (-170, 34)], escurece(la, 0.2), sombra=False, lw=5, seed=174, amp=0.3)   # aba
    forma(ctx, [(-150, -8), (150, -8), (152, 10), (-152, 10)], hexc("#2A2F36"), sombra=False, lw=3, seed=175, amp=0.1)    # faixa preta


def cartola_neon(ctx, escala):
    """Cartola preta com faixa de neon magenta e contorno ciano: neon_cinema. Aba larga cobre as pontas do cabelo de milho. Origem = topo da cabeca."""
    pr, mg, ci = hexc("#16081F"), hexc("#FF2BD6"), hexc("#00E5FF")
    ctx.translate(0, 36)
    _sombra_chapeu(ctx, 0, 10, 175, 26, 0.35)
    forma(ctx, [(-182, 14), (-176, -6), (176, -6), (182, 14), (120, 30), (-120, 30)], pr, sombra=False, lw=5, seed=181, amp=0.3)       # aba
    copa = [(-152, -2), (-150, -110), (-120, -196), (-80, -214), (80, -214), (120, -196), (150, -110), (152, -2)]
    ctx.save(); ctx.translate(8, 10); path_suave(ctx, copa, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, copa, pr, sombra=False, lw=5, seed=182, amp=0.3)
    forma(ctx, [(-151, -30), (151, -30), (150, -74), (-150, -74)], mg, sombra=False, lw=3, seed=183, amp=0.2)                          # faixa neon
    traco(ctx, [(-76, -206), (76, -206)], lw=5, cor=ci, seed=184, amp=0.2)                                                           # luz de contorno
    traco(ctx, [(-176, 22), (176, 22)], lw=4, cor=ci, seed=185, amp=0.2, alpha=0.8)


def bone_estudante(ctx, escala):
    """Bone vermelho de estudante com aba e selo de check: caderno_checklist. A copa larga cobre as pontas do cabelo de milho. Origem = topo da cabeca."""
    ver, br = hexc("#E8505B"), hexc("#FBF7EA")
    ctx.translate(0, 40)
    _sombra_chapeu(ctx, 0, 10, 170, 24, 0.3)
    copa = [(-156, 14), (-158, -60), (-128, -140), (-60, -184), (0, -192), (60, -184), (128, -140), (158, -60), (156, 14), (100, 26), (-100, 26)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, copa, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, copa, ver, sombra=False, lw=6, seed=191, amp=0.4)
    for x in (-70, 70):
        traco(ctx, [(x * 0.3, -186), (x, -100), (x * 1.1, -10)], lw=3, cor=escurece(ver, 0.2), seed=192 + x, amp=0.2)
    forma(ctx, [(-190, 22), (190, 22), (170, 48), (-170, 48)], escurece(ver, 0.18), sombra=False, lw=5, seed=193, amp=0.4)          # aba larga
    ctx.save(); ctx.translate(0, -80)
    forma(ctx, pts_elipse(0, 0, 52, 52, 18), br, sombra=False, lw=4, seed=194, amp=0.2)                                           # selo
    traco(ctx, [(-24, 2), (-6, 22), (28, -22)], lw=9, cor=hexc("#2C8F5A"), seed=195, amp=0.2)
    ctx.restore()
    forma(ctx, pts_elipse(0, -196, 16, 14, 10), escurece(ver, 0.25), sombra=False, lw=3, seed=196, amp=0.2)                       # botao


def canotier(ctx, escala):
    """Canotier (chapeu de palha de aba reta) com fita vermelha e azul: infografico_vintage. A aba larga cobre as pontas do cabelo de milho. Origem = topo da cabeca."""
    palha, fita = hexc("#E8D49A"), hexc("#C8553D")
    ctx.translate(0, 38); ctx.scale(1.2, 1.0)
    _sombra_chapeu(ctx, 0, 10, 170, 24, 0.3)
    ctx.save(); ctx.translate(8, 11); path_suave(ctx, pts_elipse(0, 8, 170, 30, 24)); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, pts_elipse(0, 8, 170, 30, 24), clareia(palha, 0.1), sombra=False, lw=5, seed=201, amp=0.4)                    # aba reta
    copa = [(-112, 6), (-114, -96), (-96, -128), (96, -128), (114, -96), (112, 6)]
    forma(ctx, copa, palha, sombra=False, lw=5, seed=202, amp=0.4)
    for y in (-100, -66, -32):
        traco(ctx, [(-108, y), (108, y)], lw=2, cor=escurece(palha, 0.18), seed=203 + y, amp=0.2)                              # trama da palha
    forma(ctx, [(-113, -52), (113, -52), (112, -12), (-112, -12)], fita, sombra=False, lw=4, seed=204, amp=0.3)               # fita larga
    forma(ctx, [(-113, -38), (113, -38), (113, -30), (-113, -30)], hexc("#2F5D7C"), sombra=False, lw=2, seed=205, amp=0.1)
    forma(ctx, pts_elipse(0, -128, 96, 14, 18), clareia(palha, 0.12), sombra=False, lw=4, seed=206, amp=0.2)                  # topo da copa


def bone_arcade(ctx, escala):
    """Bone arcade em blocos de pixel (vermelho com emblema branco): fliperama_8bit. Copa larga e escalonada cobre as pontas do cabelo de milho. Origem = topo da cabeca."""
    ver, br, esc = hexc("#E8352E"), hexc("#F4F0FF"), hexc("#A8201B")
    ctx.translate(0, 40)
    _sombra_chapeu(ctx, 0, 10, 170, 24, 0.3)
    copa = [(-156, 14), (-156, -50), (-132, -50), (-132, -110), (-100, -110), (-100, -160), (-60, -160), (-60, -184), (60, -184), (60, -160), (100, -160), (100, -110), (132, -110), (132, -50), (156, -50), (156, 14)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, copa, False); ctx.close_path(); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    ctx.move_to(*copa[0]); [ctx.line_to(*p) for p in copa[1:]]; ctx.close_path()
    ctx.set_source_rgb(*ver); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_line_join(cairo.LINE_JOIN_MITER); ctx.stroke()
    aba = [(-180, 14), (-180, 40), (180, 40), (180, 14)]
    ctx.move_to(*aba[0]); [ctx.line_to(*p) for p in aba[1:]]; ctx.close_path()
    ctx.set_source_rgb(*esc); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for x, y, w, h in ((-24, -142, 48, 12), (-36, -130, 12, 48), (24, -130, 12, 30), (-24, -98, 48, 12), (-24, -116, 48, 12)):   # emblema "P" em pixels
        ctx.rectangle(x, y, w, h); ctx.set_source_rgb(*br); ctx.fill()


def chapeu_massinha(ctx, escala):
    """Chapeu de festa de massinha (cone azul com tira amarela, bolota rosa no topo, marcas de dedo): massinha. A base larga e achatada cobre as pontas do cabelo de milho. Origem = topo da cabeca."""
    az, am, ro = hexc("#4A9BD9"), hexc("#F7C948"), hexc("#F28DB2")
    ctx.translate(0, 40)
    _sombra_chapeu(ctx, 0, 10, 150, 24, 0.3)
    cone = [(-156, 16), (-154, -24), (-134, -104), (-98, -156), (-44, -196), (0, -216), (44, -196), (98, -156), (134, -104), (154, -24), (156, 16), (80, 30), (-80, 30)]
    ctx.save(); ctx.translate(9, 11); path_suave(ctx, cone, True); ctx.set_source_rgba(*INK, 0.25); ctx.fill(); ctx.restore()
    forma(ctx, cone, az, sombra=False, lw=5, seed=211, amp=0.8)
    g = cairo.RadialGradient(-50, -110, 6, 0, -80, 190); g.add_color_stop_rgba(0, 1, 1, 1, 0.3); g.add_color_stop_rgba(0.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, 0.1, 0.3)
    path_suave(ctx, cone, True); ctx.set_source(g); ctx.fill()
    for y, x in ((-20, 128), (-70, 82)):      # tira de massa amarela enrolada
        traco(ctx, [(-x, y), (-x * 0.4, y + 14), (x * 0.4, y - 8), (x, y + 6)], lw=16, cor=am, seed=212 + y, amp=0.6)
    for fx, fy in ((-50, -50), (40, -110), (-14, -140)):       # marcas de dedo
        for k in range(3):
            ctx.arc(fx, fy, 6 + k * 5, 0.5, 3.0); ctx.set_source_rgba(0.1, 0.2, 0.4, 0.35); ctx.set_line_width(2); ctx.stroke()
    forma(ctx, pts_elipse(0, -216, 28, 26, 14), ro, sombra=False, lw=4, seed=213, amp=0.8)         # bolota no topo
    traco(ctx, [(-12, -226), (-4, -230)], lw=7, cor=clareia(ro, 0.5), seed=214, amp=0.1)


ACESSORIOS = {"chapeu_papel": chapeu_papel, "chapeu_detetive": chapeu_detetive, "chapeu_pirata": chapeu_pirata,
              "lanterna_cabeca": lanterna_cabeca, "capelo": capelo, "chapeu_conto": chapeu_conto,
              "coroa_papelao": coroa_papelao, "capuz_heroi": capuz_heroi,
              "boina_pintor": boina_pintor, "elmo_grego": elmo_grego, "gorro_lofi": gorro_lofi, "capacete_astronauta": capacete_astronauta,
              "capacete_obra": capacete_obra,
              "cartola_neon": cartola_neon,
              "bone_estudante": bone_estudante, "canotier": canotier, "bone_arcade": bone_arcade, "chapeu_massinha": chapeu_massinha}


def oculos_3d(ctx, escala):
    """Oculos 3D de cinema (armacao de papel branco, lente vermelha e lente ciano) sobre os olhos: neon_cinema. Origem = topo da cabeca; olhos a +108 (espiga) ou +152 (pipoca)."""
    dy = 152 if _ULT[1] <= -261 else 108
    papel = hexc("#F4EFE6")
    ctx.translate(0, dy)
    for sx, cor in ((-1, "#E8283C"), (1, "#18C8E8")):
        cx = sx * 50
        forma(ctx, [(cx - 48, -34), (cx + 48, -34), (cx + 48, 36), (cx - 48, 36)], papel, sombra=False, lw=5, seed=211 + sx, amp=0.3)          # moldura de papel
        ctx.save(); ctx.rectangle(cx - 38, -26, 76, 54); ctx.set_source_rgba(*hexc(cor), 0.62); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.8); ctx.set_line_width(3); ctx.stroke(); ctx.restore()
        traco(ctx, [(cx - 28, -18), (cx - 6, -22)], lw=5, cor=(1, 1, 1), seed=213 + sx, amp=0.1, alpha=0.7)
    traco(ctx, [(-4, -8), (4, -8)], lw=8, cor=papel, seed=215, amp=0.1)                                                                          # ponte
    traco(ctx, [(-98, -10), (-132, -14)], lw=7, cor=papel, seed=216, amp=0.2); traco(ctx, [(98, -10), (132, -14)], lw=7, cor=papel, seed=217, amp=0.2)   # hastes


ACESSORIOS["oculos_3d"] = oculos_3d


def rolhas_espuma(ctx, escala):
    """Duas rolhas de espuma laranja (cilindros curtos com ponta arredondada) nos ouvidos da Pipo (M 22/12). Origem = topo da cabeca; ouvidos a +180 (pipoca) ou +150 (espiga)."""
    dy = 190 if _ULT[1] <= -261 else 150
    lar, esc = hexc("#FF8A2B"), hexc("#D9631A")
    for sx in (-1, 1):
        cx = sx * 124
        forma(ctx, [(cx - sx * 14, dy - 22), (cx + sx * 26, dy - 18), (cx + sx * 32, dy), (cx + sx * 26, dy + 18), (cx - sx * 14, dy + 22)], lar, sombra=False, lw=5, seed=231 + sx, amp=0.3)
        traco(ctx, [(cx + sx * 4, dy - 14), (cx + sx * 4, dy + 14)], lw=3, cor=esc, seed=233 + sx, amp=0.2)
        traco(ctx, [(cx - sx * 4, dy - 14), (cx - sx * 2, dy - 2)], lw=4, cor=clareia(lar, 0.5), seed=235 + sx, amp=0.1, alpha=0.8)


ACESSORIOS["rolhas_espuma"] = rolhas_espuma


def desenhar(ctx, nome, ancora_cabeca=TOPO_ESPIGA, escala=1.0):
    if nome in (None, False, "nenhum", "nenhuma"):
        return
    fn = ACESSORIOS.get(nome)
    if fn is None:
        raise SystemExit(f"acessorio '{nome}' nao existe. Use: {', '.join(ACESSORIOS)}")
    _ULT[1] = ancora_cabeca[1]
    ctx.save()
    ctx.translate(*ancora_cabeca); ctx.scale(escala, escala)
    fn(ctx, escala)
    ctx.restore()
