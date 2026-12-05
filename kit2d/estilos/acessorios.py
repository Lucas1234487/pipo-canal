"""Acessorios da Pipo: UM objeto do estilo/da historia desenhado POR CIMA do mesmo modelo da Pipo.
A Pipo nunca muda de forma, cor ou traco; so ganha o acessorio.

desenhar(ctx, nome, ancora_cabeca, escala): ctx ja esta no sistema local da Pipo (origem no centro do corpo, y negativo = para cima).
ancora_cabeca = (x, y) do TOPO da cabeca (ancora_pipo(st, t) calcula). Cada agente acrescenta os acessorios dos estilos dele em ACESSORIOS.
"""
import math
import cairo
from estilo import INK, hexc, escurece, clareia, path_suave, pts_elipse, forma, traco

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


ACESSORIOS = {"chapeu_papel": chapeu_papel, "chapeu_detetive": chapeu_detetive, "chapeu_pirata": chapeu_pirata}


def desenhar(ctx, nome, ancora_cabeca=TOPO_ESPIGA, escala=1.0):
    if nome in (None, False, "nenhum", "nenhuma"):
        return
    fn = ACESSORIOS.get(nome)
    if fn is None:
        raise SystemExit(f"acessorio '{nome}' nao existe. Use: {', '.join(ACESSORIOS)}")
    ctx.save()
    ctx.translate(*ancora_cabeca); ctx.scale(escala, escala)
    fn(ctx, escala)
    ctx.restore()
