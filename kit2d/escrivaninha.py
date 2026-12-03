"""Escrivaninha em primeiro plano + objetos desenhados do home office de dia (ep021, 30/11/2026).
Cenário `escrivaninha`: parede de dia com janela, prateleira, planta e cadeira ATRÁS de quem senta; a FRENTE (desenhada depois dos personagens)
é a escrivaninha: tampo em perspectiva (2 tons + brilho na borda), espessura, gaveta com puxador e dois pés. Quem senta na âncora `cadeira`
fica com a cintura tapada pelo tampo. Objetos e a Pipo em cima da mesa usam `"camada": "topo"` (ficam por cima do tampo, com sombra de contato).
Objetos: calendario_parede (folha vira de mês), tenis (empoeirado), prato_salada, livro, caderno, caneca, celular_amigos, prancheta, controle, mao_escreve.
Cada desenho recebe (ctx, st, t, pal, seed) no centro do elemento e devolve {"corpo": caixa}. Propriedades em kit2d/CENAS.md (seção 4.8)."""
import math
import calendar as _cal
import cairo
from estilo import (MISTO, W, H, INK, BRANCO, AMARELO, VERDE, VERMELHO, hexc, mix, escurece, clareia, forma, traco, texto, pts_elipse, pts_ret,
                    clamp, ease_in_out)

# base (y local dos pés/apoio) e meia-largura da sombra de contato automática: registrado em render2d.BASE_SOMBRA
BASE_SOMBRA = {"tenis": (104, 175), "prato_salada": (66, 160), "livro": (88, 140), "caneca": (78, 70), "controle": (24, 60), "prancheta": (258, 190), "caderno": (214, 300), "celular_amigos": (236, 125), "caneta": (14, 120)}

PELE = "#F6C9A0"


def _brilho(ctx, cx, cy, rx, ry, a=0.5, rot=-0.5):
    if MISTO:   # misto: chapado, sem reflexo
        return
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, a); ctx.fill()


# ============================================================ calendário de parede
MESES = [("NOVEMBRO", 2026, 11, "#E8452C"), ("DEZEMBRO", 2026, 12, "#16A57A"), ("JANEIRO", 2027, 1, "#2A7DE1"), ("FEVEREIRO", 2027, 2, "#FF8A2A"),
         ("MARÇO", 2027, 3, "#8E4FD6"), ("ABRIL", 2027, 4, "#E83E7C"), ("MAIO", 2027, 5, "#0E8A8F"), ("JUNHO", 2027, 6, "#E8452C"),
         ("JULHO", 2027, 7, "#2A7DE1"), ("AGOSTO", 2027, 8, "#16A57A"), ("SETEMBRO", 2027, 9, "#FF8A2A")]
CW, CH = 440, 560


def _folha(ctx, idx, st, seed, sombra=True):
    """Uma folha do calendário (origem no centro do calendário)."""
    idx = int(clamp(idx, 0, len(MESES) - 1))
    nome, ano, mes, cor = MESES[idx]
    cor = hexc(cor)
    forma(ctx, pts_ret(-CW / 2, -CH / 2, CW, CH, 20), BRANCO, sombra=sombra, sombreado=0.03, seed=seed + idx * 7, lw=7, amp=0.8, sombra_off=(8, 10))
    forma(ctx, pts_ret(-CW / 2, -CH / 2, CW, 128, 20), cor, sombra=False, lw=7, seed=seed + idx * 7 + 1, amp=0.6)
    texto(ctx, nome, 0, -CH / 2 + 54, 70, cor=BRANCO, max_w=CW - 40)
    texto(ctx, str(ano), 0, -CH / 2 + 102, 34, cor=hexc("#FFF3E0"), lw=3, sombra=False)
    g0 = -CH / 2 + 142
    col, lin = (CW - 30) / 7, 62
    for k, s in enumerate("DSTQQSS"):
        texto(ctx, s, -CW / 2 + 15 + col * (k + 0.5), g0 + 16, 26, cor=hexc("#6A6784"), contorno=None, sombra=False)
    pri, nd = _cal.monthrange(ano, mes)
    ini = (pri + 1) % 7   # calendar: segunda=0; queremos domingo=0
    marca = st.get("marca")
    riscado = int(st.get("riscado", 0)) if idx == 0 else 0
    for d in range(1, nd + 1):
        p = ini + d - 1
        cx = -CW / 2 + 15 + col * (p % 7 + 0.5); cy = g0 + 48 + lin * (p // 7) + 14
        dom = (p % 7 == 0)
        texto(ctx, str(d), cx, cy, 34, cor=hexc("#C8342A") if dom else INK, contorno=None, sombra=False)
        if d <= riscado:   # dia já passou: X vermelho
            traco(ctx, [(cx - 20, cy - 18), (cx + 20, cy + 18)], lw=7, cor=hexc("#E8352A"), seed=seed + d, amp=0.8)
            traco(ctx, [(cx + 20, cy - 18), (cx - 20, cy + 18)], lw=7, cor=hexc("#E8352A"), seed=seed + d + 50, amp=0.8)
        if marca and int(marca[0]) == idx and int(marca[1]) == d:   # dia circulado
            ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.86); ctx.arc(0, 0, 33, 0, 2 * math.pi); ctx.restore()
            ctx.set_source_rgba(1, 0.76, 0.1, 0.5); ctx.fill_preserve(); ctx.set_source_rgb(*hexc("#E8352A")); ctx.set_line_width(8); ctx.stroke()


def desenha_calendario_parede(ctx, st, t, pal, seed):
    """Calendário de parede com folhas que viram de cima para baixo. `mes` (float): 0 = NOVEMBRO, 1 = DEZEMBRO, 2 = JANEIRO...
    A parte decimal é a virada da folha (anime com `muda` + `dur`). `riscado` (nov: quantos dias já têm X), `marca` [folha, dia] circula um dia."""
    mes = float(st.get("mes", 0))
    i = int(math.floor(mes + 1e-6)); f = mes - i
    f = ease_in_out(clamp(f)) if 0 < f < 1 else 0.0
    # prego e fita
    forma(ctx, pts_elipse(0, -CH / 2 - 58, 15, 15, 12), hexc("#9AA3B5"), sombra=False, lw=5, seed=seed + 3)
    traco(ctx, [(-70, -CH / 2 + 14), (0, -CH / 2 - 56), (70, -CH / 2 + 14)], lw=6, seed=seed + 4, amp=0.4)
    if f <= 0.0:
        _folha(ctx, i, st, seed)
    else:
        if i + 1 < len(MESES):
            _folha(ctx, i + 1, st, seed, sombra=False)       # a de baixo, já parada
        sy = math.cos(math.pi * f)           # 1 -> -1 em volta da dobradiça (borda de cima)
        ctx.save(); ctx.translate(0, -CH / 2); ctx.scale(1, max(abs(sy), 0.02) * (1 if sy >= 0 else -1))
        ctx.translate(0, CH / 2)
        if sy >= 0:
            _folha(ctx, i, st, seed)
        else:   # verso da folha: papel liso, sombreado
            al = 1.0 - (f - 0.5) * 1.1
            ctx.push_group()
            forma(ctx, pts_ret(-CW / 2, -CH / 2, CW, CH, 20), hexc("#E9E4D6"), sombra=False, sombreado=0.1, seed=seed + 9, lw=7, amp=0.8)
            traco(ctx, [(-CW / 2 + 30, -CH / 2 + 60), (CW / 2 - 30, -CH / 2 + 60)], lw=4, alpha=0.25, seed=seed + 10)
            ctx.pop_group_to_source(); ctx.paint_with_alpha(clamp(al))
        ctx.restore()
    return {"corpo": (-CW / 2, -CH / 2 - 70, CW / 2, CH / 2)}


# ============================================================ tênis de academia empoeirado
def desenha_tenis(ctx, st, t, pal, seed):
    """Tênis de lado olhando para a direita (`espelha` vira). `cor`, `poeira` 0 a 1 (camada cinza, tufos, teia e grãos soltando). Base em y +104."""
    cor = hexc(st.get("cor", "#2F6FE4")); p = clamp(st.get("poeira", 1.0))
    cima = [(-170, 58), (-176, -14), (-156, -62), (-104, -74), (-62, -50), (-14, -66), (46, -30), (112, -6), (166, 26), (176, 58)]
    forma(ctx, pts_ret(-182, 54, 366, 50, 24), hexc("#F3EFE4"), sombra=False, lw=7, seed=seed + 1, amp=0.7, sombreado=0.12)   # sola
    for k in range(7):
        traco(ctx, [(-150 + k * 50, 92), (-136 + k * 50, 92)], lw=5, alpha=0.45, seed=seed + 20 + k, amp=0.3)
    forma(ctx, cima, cor, sombra=False, lw=7, seed=seed + 2, amp=0.8, sombreado=0.1)
    forma(ctx, [(-172, 40), (-150, 8), (-40, 14), (60, 24), (172, 46), (170, 58), (-170, 58)], escurece(cor, 0.2), sombra=False, lw=0, seed=seed + 3, amp=0.3)
    forma(ctx, [(-14, -66), (-4, -96), (30, -82), (44, -34), (20, -38)], clareia(cor, 0.25), sombra=False, lw=6, seed=seed + 4, amp=0.6)   # lingueta
    traco(ctx, [(-130, 10), (-40, -8), (60, 6), (140, 28)], lw=14, cor=hexc("#FFD21F"), seed=seed + 5, amp=0.6)                       # faixa
    for k in range(4):
        x0 = -18 + k * 32
        traco(ctx, [(x0 - 12, -30 + k * 11), (x0 + 14, -12 + k * 12)], lw=7, cor=BRANCO, seed=seed + 30 + k, amp=0.4)
    forma(ctx, pts_elipse(-136, -20, 22, 14, 10), hexc("#1F3CB0"), sombra=False, lw=5, seed=seed + 6, amp=0.4)
    _brilho(ctx, 100, -2, 34, 8, 0.4, -0.3)
    if p > 0.02:
        ctx.save()
        ctx.new_path()
        from estilo import path_suave
        path_suave(ctx, cima); ctx.clip()
        ctx.set_source_rgba(0.78, 0.74, 0.66, 0.50 * p); ctx.paint()
        import random
        r = random.Random(seed)
        for k in range(14):   # tufos de poeira
            ctx.arc(r.uniform(-160, 170), r.uniform(-60, 56), r.uniform(10, 28) * (0.5 + p), 0, 2 * math.pi)
            ctx.set_source_rgba(0.85, 0.82, 0.74, 0.38 * p); ctx.fill()
        ctx.restore()
        ctx.save()
        ctx.rectangle(-182, 54, 366, 50); ctx.clip()
        ctx.set_source_rgba(0.7, 0.66, 0.58, 0.35 * p); ctx.paint(); ctx.restore()
        # teia no cano
        ox, oy = -62, -52
        for a in (0.2, 0.9, 1.6, 2.3):
            traco(ctx, [(ox, oy), (ox + math.cos(a) * 62, oy - math.sin(a) * 52)], lw=3, cor=(0.95, 0.95, 0.95), alpha=0.8 * p, seed=seed + 40, amp=0.3)
        for rr in (22, 42):
            pts = [(ox + math.cos(a) * rr, oy - math.sin(a) * rr * 0.85) for a in (0.2, 0.9, 1.6, 2.3)]
            traco(ctx, pts, lw=2.5, cor=(0.95, 0.95, 0.95), alpha=0.75 * p, seed=seed + 41, amp=0.3)
        for k in range(7):   # grãos soltando
            u = ((t * 0.5 + k * 0.17) % 1.0)
            ctx.arc(-120 + k * 44 + math.sin(t * 2 + k) * 8, -70 - u * 90, 4 * (1 - u) + 1, 0, 2 * math.pi)
            ctx.set_source_rgba(0.88, 0.84, 0.76, 0.7 * (1 - u) * p); ctx.fill()
    return {"corpo": (-182, -100, 182, 104)}


# ============================================================ prato de salada
def desenha_prato_salada(ctx, st, t, pal, seed):
    """Prato fundo com alface, tomate, pepino e cenoura (vista de cima inclinada). Base em y +66."""
    forma(ctx, pts_elipse(0, 4, 158, 66, 26), hexc("#F7F3EA"), sombra=False, lw=7, seed=seed + 1, amp=0.6, sombreado=0.1)
    forma(ctx, pts_elipse(0, 0, 124, 48, 26), hexc("#E4DED0"), sombra=False, lw=5, seed=seed + 2, amp=0.5)
    for k, (x, y, rx, ry) in enumerate(((-60, -4, 52, 26), (40, -6, 56, 28), (-8, -16, 46, 24), (6, 8, 60, 24))):
        forma(ctx, pts_elipse(x, y, rx, ry, 14), hexc("#56B94A") if k % 2 else hexc("#7BCF58"), sombra=False, lw=5, seed=seed + 10 + k, amp=1.0)
    for k, (x, y) in enumerate(((-70, -6), (24, 4), (78, -4))):
        forma(ctx, pts_elipse(x, y, 24, 14, 12), hexc("#E8352A"), sombra=False, lw=5, seed=seed + 20 + k, amp=0.5)
        forma(ctx, pts_elipse(x - 3, y - 2, 10, 5, 8), hexc("#FF8A7A"), sombra=False, lw=0, seed=seed + 25 + k)
    for k, (x, y) in enumerate(((-24, -12), (56, -18), (-90, 8))):
        forma(ctx, pts_elipse(x, y, 20, 12, 12), hexc("#BFE8A0"), sombra=False, lw=5, seed=seed + 30 + k, amp=0.5)
        forma(ctx, pts_elipse(x, y, 11, 6, 10), hexc("#8CCB6E"), sombra=False, lw=0, seed=seed + 35 + k)
    forma(ctx, [(-10, 14), (30, 10), (36, 20), (-4, 24)], hexc("#FF8A2A"), sombra=False, lw=5, seed=seed + 40, amp=0.4)
    _brilho(ctx, -96, 14, 26, 6, 0.45, -0.2)
    return {"corpo": (-166, -50, 166, 70)}


# ============================================================ livro
def desenha_livro(ctx, st, t, pal, seed):
    """Livro fechado deitado, visto de cima inclinada: capa, lombada e folhas. `cor`. Base em y +88."""
    cor = hexc(st.get("cor", "#E8452C"))
    forma(ctx, [(-130, 28), (130, 28), (150, 84), (-110, 84)], hexc("#FFF6DC"), sombra=False, lw=6, seed=seed + 1, amp=0.5)       # folhas
    for k in range(4):
        traco(ctx, [(-100 + k * 8, 46 + k * 10), (136 + k * 4, 40 + k * 10)], lw=3, alpha=0.4, seed=seed + 4 + k, amp=0.2)
    forma(ctx, [(-150, -70), (110, -70), (150, 28), (-110, 28)], cor, sombra=False, lw=7, seed=seed + 2, amp=0.7, sombreado=0.12)     # capa
    forma(ctx, [(-150, -70), (-130, -52), (-90, 46), (-110, 28)], escurece(cor, 0.3), sombra=False, lw=0, seed=seed + 3)             # lombada
    forma(ctx, pts_ret(-70, -42, 150, 44, 8), hexc("#FFE08A"), sombra=False, lw=5, seed=seed + 5, amp=0.5)
    traco(ctx, [(-50, -28), (60, -28)], lw=7, seed=seed + 6, amp=0.3); traco(ctx, [(-40, -12), (30, -12)], lw=6, seed=seed + 7, amp=0.3)
    ctx.save(); ctx.translate(-4, -18); ctx.move_to(0, 0); ctx.restore()
    _brilho(ctx, 70, -58, 36, 6, 0.35, -0.4)
    return {"corpo": (-150, -70, 150, 90)}


# ============================================================ caneca
def desenha_caneca(ctx, st, t, pal, seed):
    """Caneca com café e vapor. `cor`. Base em y +78."""
    cor = hexc(st.get("cor", "#FFC21A"))
    forma(ctx, pts_elipse(78, 4, 32, 36, 14), None or cor, sombra=False, lw=7, seed=seed + 1, amp=0.4)
    forma(ctx, pts_elipse(78, 4, 15, 20, 12), hexc("#F7F3EA"), sombra=False, lw=5, seed=seed + 2, amp=0.3)
    forma(ctx, [(-66, -66), (66, -66), (58, 70), (-58, 70)], cor, sombra=False, lw=7, seed=seed + 3, amp=0.5, sombreado=0.14)
    forma(ctx, pts_elipse(0, -66, 66, 20, 20), hexc("#5A3320"), sombra=False, lw=6, seed=seed + 4, amp=0.4)
    forma(ctx, pts_ret(-30, -12, 60, 30, 8), BRANCO, sombra=False, lw=0, seed=seed + 5)
    ctx.arc(-1, 3, 9, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#E8352A")); ctx.fill()   # coraçãozinho-bolinha
    _brilho(ctx, -38, -10, 8, 34, 0.45, 0.1)
    for k in range(3):   # vapor
        pts = [(-24 + k * 24 + math.sin(t * 2.2 + k + u * 4) * 10, -90 - u * 110) for u in (0, 0.33, 0.66, 1)]
        traco(ctx, pts, lw=7, cor=(1, 1, 1), alpha=0.55, seed=seed + 9 + k, amp=0.3)
    return {"corpo": (-70, -210, 112, 80)}


# ============================================================ caderno
def desenha_caderno(ctx, st, t, pal, seed):
    """Caderno aberto de cima. `modo`: "lista" (promessas do ano passado, `riscos` 0 a 4 = quantas estão riscadas) ou "promessa" ("MINHA PROMESSA:" + linha em branco,
    `escrita` 0 a 1 revela o traço da caneta na linha). `itens` (lista de textos curtos), `titulo`."""
    w, h = 640, 420
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 16), hexc("#3A6FD8"), sombra=True, lw=7, seed=seed + 1, amp=0.6, sombra_off=(8, 12))        # capa azul
    forma(ctx, pts_ret(-w / 2 + 14, -h / 2 + 12, w / 2 - 14, h - 28, 8), hexc("#FFF6DC"), sombra=False, lw=5, seed=seed + 2, amp=0.5)
    forma(ctx, pts_ret(0, -h / 2 + 12, w / 2 - 14, h - 28, 8), hexc("#FFFBEA"), sombra=False, lw=5, seed=seed + 3, amp=0.5)
    traco(ctx, [(0, -h / 2 + 12), (0, h / 2 - 16)], lw=6, alpha=0.7, seed=seed + 4, amp=0.3)
    for sx in (-1, 1):   # linhas pautadas
        for k in range(8):
            y = -h / 2 + 96 + k * 38
            traco(ctx, [(sx * 24, y), (sx * (w / 2 - 36), y)], lw=2.5, cor=hexc("#7FA6E8"), alpha=0.8, seed=seed + 10 + k + (3 if sx > 0 else 0), amp=0.2)
    ink = hexc("#2B2B5E")
    modo = st.get("modo", "lista")
    if modo == "lista":
        texto(ctx, st.get("titulo", "PROMESSAS"), -w / 4 - 4, -h / 2 + 50, 42, cor=hexc("#E8352A"), contorno=None, sombra=False, max_w=w / 2 - 70)
        itens = st.get("itens", ["ACADEMIA", "DIETA", "CURSO", "LER MAIS"])
        riscos = st.get("riscos", 0)
        for k, s in enumerate(itens[:4]):
            y = -h / 2 + 96 + k * 38 - 8 + 38 * 0.0
            ctx.rectangle(-w / 2 + 44, y - 16, 22, 22); ctx.set_source_rgb(*ink); ctx.set_line_width(4); ctx.stroke()
            texto(ctx, s, -w / 2 + 84, y - 4, 32, cor=ink, contorno=None, sombra=False, ancora="l")
            u = clamp(riscos - k)
            if u > 0:
                x1 = -w / 2 + 44 + (w / 2 - 70) * u
                traco(ctx, [(-w / 2 + 40, y - 3), (x1, y - 5)], lw=8, cor=hexc("#E8352A"), seed=seed + 60 + k, amp=0.8)
    else:
        texto(ctx, "MINHA", -w / 4 - 4, -h / 2 + 70, 54, cor=hexc("#E8352A"), contorno=None, sombra=False, max_w=w / 2 - 60)
        texto(ctx, "PROMESSA:", -w / 4 - 4, -h / 2 + 128, 54, cor=hexc("#E8352A"), contorno=None, sombra=False, max_w=w / 2 - 60)
        traco(ctx, [(-w / 2 + 44, -h / 2 + 230), (-24, -h / 2 + 230)], lw=6, cor=ink, seed=seed + 50, amp=0.3)
        esc = clamp(st.get("escrita", 0))
        if esc > 0.01:   # rabisco de "escrevendo" sobre a linha
            n = int(8 + 14 * esc)
            pts = [(-w / 2 + 52 + (w / 2 - 100) * esc * k / n, -h / 2 + 214 + (10 if k % 2 else -8) * (1 if k % 3 else 0.5)) for k in range(n + 1)]
            traco(ctx, pts, lw=5, cor=ink, seed=seed + 51, amp=1.0)
        for k in range(3):   # lado direito: rabiscos de passos
            ctx.arc(60, -h / 2 + 70 + k * 76, 9, 0, 2 * math.pi); ctx.set_source_rgb(*ink); ctx.fill()
            traco(ctx, [(90, -h / 2 + 72 + k * 76), (230 - k * 30, -h / 2 + 72 + k * 76)], lw=5, cor=ink, alpha=0.5, seed=seed + 70 + k, amp=0.6)
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


# ============================================================ mão escrevendo (antebraço + caneta)
def desenha_mao_escreve(ctx, st, t, pal, seed):
    """Antebraço com manga + mão segurando caneta; a origem é a PONTA da caneta. Sobe e vai para a direita. `manga` (#hex), `pele`, `escreve` (true: rabisca), `ang` (graus de inclinação do braço)."""
    manga = hexc(st.get("manga", "#2F6FE4")); pele = hexc(st.get("pele", PELE))
    esc = st.get("escreve", True)
    ox = math.sin(t * 15) * 9 if esc else 0.0
    oy = math.sin(t * 22) * 3 if esc else 0.0
    ang = math.radians(st.get("ang", 12))
    L = st.get("comp", 400)
    ctx.save(); ctx.translate(ox, oy)
    # braço (manga): do ombro (se `ombro` [dx, dy] relativo à ponta) até o punho; senão reto para cima
    if st.get("ombro"):
        ex, ey = st["ombro"][0], st["ombro"][1]
    else:
        ex, ey = 70 + math.sin(ang) * L, -110 - math.cos(ang) * L
    wx, wy = 78, -120
    traco(ctx, [(ex, ey), (wx, wy)], lw=76, cor=INK, seed=seed + 1, amp=0.2)
    traco(ctx, [(ex, ey), (wx, wy)], lw=62, cor=manga, seed=seed + 1, amp=0.2)
    forma(ctx, pts_elipse(ex, ey, 40, 34, 12), manga, sombra=False, lw=0, seed=seed + 11)      # ombro arredondado (parte do corpo)
    traco(ctx, [(ex + 14, ey + 30), (wx - 6, wy - 30)], lw=10, cor=clareia(manga, 0.35), alpha=0.5, seed=seed + 2, amp=0.2)
    # caneta
    traco(ctx, [(0, 0), (66, -140)], lw=24, cor=INK, seed=seed + 3, amp=0.1)
    traco(ctx, [(2, -6), (62, -134)], lw=14, cor=hexc("#FF4F8B"), seed=seed + 3, amp=0.1)
    traco(ctx, [(0, 0), (6, -14)], lw=9, cor=INK, seed=seed + 4, amp=0.1)
    # mão
    forma(ctx, pts_elipse(88, -118, 58, 46, 14), pele, sombra=False, lw=7, seed=seed + 5, amp=0.5, sombreado=0.1)
    forma(ctx, pts_elipse(46, -100, 24, 18, 10), pele, sombra=False, lw=6, seed=seed + 6, amp=0.4)   # dedos na caneta
    forma(ctx, pts_elipse(70, -56, 14, 26, 10), pele, sombra=False, lw=6, seed=seed + 7, amp=0.4)
    forma(ctx, pts_elipse(112, -140, 30, 20, 10), pele, sombra=False, lw=6, seed=seed + 8, amp=0.4)   # polegar
    ctx.restore()
    return {"corpo": (-20, min(-200, st.get("ombro", [0, -520])[1]), 220, 10)}


# ============================================================ celular com o grupo AMIGOS
def desenha_celular_amigos(ctx, st, t, pal, seed):
    """Celular genérico deitado/em pé com um grupo de conversa chamado AMIGOS (sem números de curtidas). `bolhas` 0 a 4 (mensagens aparecendo), `vibra` (true treme),
    `nome` ("AMIGOS"). Origem no centro, 250 x 470."""
    w, h = 250, 470
    v = (math.sin(t * 60) * 5) if st.get("vibra") else 0.0
    ctx.save(); ctx.translate(v, 0)
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 36), hexc("#1B1B2E"), sombra=True, lw=7, seed=seed + 1, amp=0.6, sombra_off=(8, 12))
    forma(ctx, pts_ret(-w / 2 + 12, -h / 2 + 14, w - 24, h - 28, 26), hexc("#EAF4FF"), sombra=False, lw=0, seed=seed + 2, amp=0.2)
    forma(ctx, pts_ret(-w / 2 + 12, -h / 2 + 14, w - 24, 76, 26), hexc("#16A57A"), sombra=False, lw=0, seed=seed + 3, amp=0.2)
    for k in range(3):   # avatares
        forma(ctx, pts_elipse(-70 + k * 24, -h / 2 + 52, 16, 16, 10), [hexc("#FFC21A"), hexc("#FF5A8A"), hexc("#7BCF58")][k], sombra=False, lw=4, seed=seed + 5 + k, amp=0.3)
    texto(ctx, st.get("nome", "AMIGOS"), 38, -h / 2 + 52, 32, cor=BRANCO, contorno=None, sombra=False, max_w=120)
    bol = st.get("bolhas", 3)
    esp = [(-1, 90, "#FFFFFF", 130), (1, 160, "#BFF0C8", 150), (-1, 230, "#FFFFFF", 110), (1, 300, "#BFF0C8", 130)]
    for k, (lado, yy, c, bw) in enumerate(esp):
        u = clamp(bol - k)
        if u <= 0:
            continue
        y = -h / 2 + yy
        ctx.save(); ctx.translate(lado * (w / 2 - 36 - bw / 2), y); ctx.scale(0.6 + 0.4 * u, 0.6 + 0.4 * u)
        forma(ctx, pts_ret(-bw / 2, -26, bw, 52, 22), hexc(c), sombra=False, lw=4, seed=seed + 20 + k, amp=0.3)
        traco(ctx, [(-bw / 2 + 18, -6), (bw / 2 - 24, -6)], lw=5, cor=hexc("#6A6784"), alpha=0.6, seed=seed + 30 + k, amp=0.3)
        traco(ctx, [(-bw / 2 + 18, 10), (bw / 2 - 52, 10)], lw=5, cor=hexc("#6A6784"), alpha=0.6, seed=seed + 40 + k, amp=0.3)
        ctx.restore()
    ctx.restore()
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


# ============================================================ prancheta de pesquisa
def desenha_prancheta(ctx, st, t, pal, seed):
    """Prancheta com folha, título ESTUDO e gráfico de 2 linhas (uma sobe e fica no alto, a outra cai). `progresso` 0 a 1 desenha as linhas; `titulo`. Base em y +258."""
    w, h = 400, 520
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 20), hexc("#B8743F"), sombra=False, lw=7, seed=seed + 1, amp=0.7, sombreado=0.1)
    forma(ctx, pts_ret(-w / 2 + 26, -h / 2 + 50, w - 52, h - 76, 8), BRANCO, sombra=False, lw=5, seed=seed + 2, amp=0.5)
    forma(ctx, pts_ret(-70, -h / 2 - 14, 140, 62, 14), hexc("#C9CEDB"), sombra=False, lw=6, seed=seed + 3, amp=0.5, sombreado=0.15)      # presilha
    forma(ctx, pts_elipse(0, -h / 2 + 12, 22, 12, 10), hexc("#8B91A5"), sombra=False, lw=4, seed=seed + 4, amp=0.3)
    texto(ctx, st.get("titulo", "ESTUDO"), 0, -h / 2 + 96, 54, cor=INK, contorno=None, sombra=False, max_w=w - 100)
    gx0, gx1, gy0, gy1 = -w / 2 + 62, w / 2 - 46, h / 2 - 70, -h / 2 + 150
    traco(ctx, [(gx0, gy1), (gx0, gy0), (gx1, gy0)], lw=6, seed=seed + 5, amp=0.4)
    for k in range(1, 6):
        traco(ctx, [(gx0 + (gx1 - gx0) * k / 6, gy0), (gx0 + (gx1 - gx0) * k / 6, gy0 + 12)], lw=4, seed=seed + 6 + k, amp=0.2)
    pr = clamp(st.get("progresso", 1.0))
    def linha(pts, cor, id):
        n = max(2, int(len(pts) * pr) + 1) if pr < 1 else len(pts)
        if pr <= 0:
            return
        sub = []
        for i in range(len(pts) - 1):
            a0, a1 = i / (len(pts) - 1), (i + 1) / (len(pts) - 1)
            if pr >= a1:
                sub.append(pts[i]) if not sub else None
                sub.append(pts[i + 1])
            elif pr > a0:
                u = (pr - a0) / (a1 - a0)
                if not sub: sub.append(pts[i])
                sub.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * u, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * u))
        if len(sub) >= 2:
            traco(ctx, sub, lw=12, cor=cor, seed=seed + id, amp=0.5)
    gh = gy0 - gy1
    xs = [gx0 + (gx1 - gx0) * k / 5 for k in range(6)]
    alta = [(xs[k], gy0 - gh * v) for k, v in enumerate((0.2, 0.55, 0.62, 0.7, 0.76, 0.8))]
    baixa = [(xs[k], gy0 - gh * v) for k, v in enumerate((0.2, 0.3, 0.16, 0.1, 0.07, 0.05))]
    linha(alta, hexc("#16A57A"), 20); linha(baixa, hexc("#E8352A"), 30)
    return {"corpo": (-w / 2, -h / 2 - 20, w / 2, h / 2)}


# ============================================================ quadro na parede com as 2 barras
def desenha_quadro_barras(ctx, st, t, pal, seed):
    """Quadro branco na parede (moldura, 2 barras 46% e 4% com números dentro do quadro). `c1`, `c2` 0 a 1 (quanto cada barra cresceu). Origem no centro, 560 x 600."""
    w, h = 560, 600
    forma(ctx, pts_ret(-w / 2, -h / 2, w, h, 18), hexc("#8A4B2A"), sombra=True, lw=7, seed=seed + 1, amp=0.6, sombra_off=(8, 10))
    forma(ctx, pts_ret(-w / 2 + 22, -h / 2 + 22, w - 44, h - 44, 10), BRANCO, sombra=False, lw=5, seed=seed + 2, amp=0.4)
    texto(ctx, "6 MESES DEPOIS", 0, -h / 2 + 62, 40, cor=INK, contorno=None, sombra=False, max_w=w - 90)
    base = h / 2 - 90; mx = 340
    traco(ctx, [(-w / 2 + 50, base), (w / 2 - 50, base)], lw=6, seed=seed + 3, amp=0.3)
    for k, (x, v, c, cor, nome) in enumerate(((-120, 46, st.get("c1", 1.0), "#16A57A", "PROMETERAM"), (120, 4, st.get("c2", 1.0), "#E8352A", "SÓ QUERIAM"))):
        hh = max(6.0, mx * v / 100 * clamp(c) * (100 / 46) * 0.62) if c > 0 else 0
        if hh:
            forma(ctx, pts_ret(x - 62, base - hh, 124, hh, 10 if hh > 24 else hh / 2), hexc(cor), sombra=False, lw=6, seed=seed + 10 + k, amp=0.6, sombreado=0.1)
            if clamp(c) > 0.85:
                texto(ctx, f"{v}%", x, base - hh - 40, 70, cor=hexc(cor), contorno=INK)
        texto(ctx, nome, x, base + 34, 28, cor=INK, contorno=None, sombra=False, max_w=200)
    return {"corpo": (-w / 2, -h / 2, w / 2, h / 2)}


# ============================================================ caneta deitada
def desenha_caneta(ctx, st, t, pal, seed):
    """Caneta deitada (corpo, clip, ponta e tampa). `cor`. Comprimento ~260 px."""
    cor = hexc(st.get("cor", "#FF4F8B"))
    forma(ctx, pts_ret(-130, -11, 250, 22, 10), cor, sombra=True, lw=5, seed=seed + 1, amp=0.3, sombra_off=(4, 6))
    forma(ctx, [(120, -11), (150, 0), (120, 11)], hexc("#F3EFE4"), sombra=False, lw=4, seed=seed + 2, amp=0.2)
    forma(ctx, pts_ret(-130, -12, 64, 24, 8), escurece(cor, 0.25), sombra=False, lw=5, seed=seed + 3, amp=0.2)
    traco(ctx, [(-120, -16), (-70, -16)], lw=5, cor=hexc("#C9CEDB"), seed=seed + 4, amp=0.2)
    traco(ctx, [(-40, -4), (90, -4)], lw=4, cor=(1, 1, 1), alpha=0.5, seed=seed + 5, amp=0.2)
    return {"corpo": (-132, -18, 152, 14)}


# ============================================================ controle remoto
def desenha_controle(ctx, st, t, pal, seed):
    """Controle remoto de TV genérico, na vertical. Base em y +24."""
    forma(ctx, pts_ret(-34, -118, 68, 236, 22), hexc("#2B2B3A"), sombra=False, lw=6, seed=seed + 1, amp=0.4, sombreado=0.1)
    ctx.arc(0, -86, 12, 0, 2 * math.pi); ctx.set_source_rgb(*hexc("#E8352A")); ctx.fill()
    for r in range(4):
        for c in range(2):
            forma(ctx, pts_elipse(-13 + c * 26, -44 + r * 30, 9, 9, 8), hexc(["#7C8AA8", "#9AA8C4"][(r + c) % 2]), sombra=False, lw=3, seed=seed + 5 + r * 2 + c, amp=0.2)
    forma(ctx, pts_ret(-22, 84, 44, 16, 6), hexc("#7C8AA8"), sombra=False, lw=3, seed=seed + 20, amp=0.2)
    _brilho(ctx, -20, -40, 5, 56, 0.25, 0.0)
    return {"corpo": (-34, -118, 34, 118)}


# ============================================================ cenário
def _cadeira(ctx, S, x):
    """Encosto da cadeira atrás de quem senta (x = centro)."""
    c = S.pal[3]
    forma(ctx, pts_ret(x - 175, 590, 350, 560, 100), escurece(c, 0.25), seed=S.seed + 8)
    forma(ctx, pts_ret(x - 145, 622, 290, 490, 80), c, sombra=False, lw=5, seed=S.seed + 9, sombreado=0.1)
    _brilho(ctx, x - 86, 700, 16, 90, 0.3, 0.1)


def fundo_escrivaninha(ctx, S):
    import cenarios2 as C2
    bg, bg2, a1, a2, a3 = S.pal
    ctx.set_source_rgb(*bg); ctx.paint()
    for k in range(-1, 8):   # papel de parede: faixas largas
        ctx.rectangle(k * 190 + 40, 0, 95, 1230)
    ctx.set_source_rgba(*bg2, 0.55); ctx.fill()
    # piso de madeira clara atrás/abaixo da mesa
    C2._ret(ctx, 0, 1150, W, H - 1150, hexc("#D9A066"))
    for k in range(0, 14):
        traco(ctx, [(k * 90 - 30, 1150), (k * 90 - 120 + (k - 7) * 22, H)], lw=3, alpha=0.25, seed=S.seed + 30 + k, amp=0.4)
    C2._rodape(ctx, S, 1150, bg)
    C2._janela(ctx, S, 90, 190, 300, 380, cortina=False, seed=2)
    C2._quadro(ctx, S, 440, 170, 120, 100)
    _cadeira(ctx, S, S.opts.get("cadeira_x", 400))
    # sombra suave da luz da janela no piso
    g = cairo.LinearGradient(0, 1150, 0, 1300)
    g.add_color_stop_rgba(0, 0, 0, 0.1, 0.25); g.add_color_stop_rgba(1, 0, 0, 0.1, 0.0)
    ctx.rectangle(0, 1150, W, 150); ctx.set_source(g); ctx.fill()


MADEIRA_ST = hexc("#B8743F")


def _poly(ctx, pts, cor, lw=7, sombra=None):
    """Polígono de quinas vivas (a mesa não pode virar elipse como o `forma` suavizado). Misto: sem sombra deslocada."""
    if sombra and not MISTO:
        ctx.save(); ctx.translate(*sombra); ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path(); ctx.set_source_rgba(*INK, 0.3); ctx.fill(); ctx.restore()
    ctx.move_to(*pts[0])
    for q in pts[1:]:
        ctx.line_to(*q)
    ctx.close_path(); ctx.set_source_rgb(*cor); ctx.fill_preserve()
    if lw:
        ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_source_rgb(*INK); ctx.stroke()
    else:
        ctx.new_path()


def frente_escrivaninha(ctx, S):
    tc = S.tc
    topo, lado = hexc("#EBB878"), hexc("#C98A4B")
    x0b, x1b, yb = 24, W - 24, 1170         # borda de trás do tampo
    x0f, x1f, yf = -60, W + 60, 1790        # borda da frente (perspectiva: mais larga)
    esp = 56
    # pés atrás do avental: dois, um em cada ponta
    for xa in (50, W - 50):
        _poly(ctx, [(xa - 46, yf + esp - 10), (xa + 46, yf + esp - 10), (xa + 34, H + 40), (xa - 34, H + 40)], tc(hexc("#8A4B2A")), 7, (8, 6))
        _poly(ctx, [(xa - 46, yf + esp - 10), (xa - 20, yf + esp - 10), (xa - 12, H + 40), (xa - 34, H + 40)], tc(hexc("#A8683D")), 0)
    # espessura do tampo + gaveta
    _poly(ctx, [(x0f, yf), (x1f, yf), (x1f, yf + esp), (x0f, yf + esp)], tc(lado), 7, (0, 12))
    _poly(ctx, [(x0f, yf + esp - 14), (x1f, yf + esp - 14), (x1f, yf + esp), (x0f, yf + esp)], tc(hexc("#A8683D")), 0)
    _poly(ctx, [(200, yf + esp + 4), (W - 200, yf + esp + 4), (W - 200, yf + esp + 130), (200, yf + esp + 130)], tc(hexc("#B97C42")), 7, (8, 8))
    forma(ctx, pts_ret(W / 2 - 70, yf + esp + 40, 140, 30, 14), tc(hexc("#E8E4F0")), sombra=False, lw=5, seed=S.seed + 18, amp=0.3)   # puxador
    # tampo em perspectiva (2 tons)
    _poly(ctx, [(x0b, yb), (x1b, yb), (x1f, yf), (x0f, yf)], tc(topo), 7)
    ctx.save(); ctx.move_to(x0b, yb); ctx.line_to(x1b, yb); ctx.line_to(x1f, yf); ctx.line_to(x0f, yf); ctx.close_path(); ctx.clip()
    g = cairo.LinearGradient(0, yb, 0, yf)
    g.add_color_stop_rgba(0, 0.55, 0.3, 0.1, 0.34); g.add_color_stop_rgba(0.45, 0.55, 0.3, 0.1, 0.06); g.add_color_stop_rgba(1, 1, 1, 0.9, 0.14)
    ctx.set_source(g); ctx.paint()
    for k in range(9):   # veios da madeira
        yy = yb + 50 + k * 58
        traco(ctx, [(x0f + 60, yy), (W * 0.35, yy + 6), (W * 0.7, yy - 4), (x1f - 60, yy + 3)], lw=3, cor=hexc("#A86D36"), alpha=0.3, seed=S.seed + 70 + k, amp=1.5)
    ctx.restore()
    traco(ctx, [(x0f + 10, yf - 6), (x1f - 10, yf - 6)], lw=9, cor=(1, 1, 1), alpha=0.6, seed=S.seed + 13, amp=0.3)   # brilho da borda da frente
    traco(ctx, [(x0b + 8, yb + 8), (x1b - 8, yb + 8)], lw=5, cor=(1, 1, 1), alpha=0.35, seed=S.seed + 14, amp=0.3)


ANCORAS_ESCRIVANINHA = {
    "cadeira": {"x": 400, "assento": 1300, "escala": 1.2},
    "mesa_esq": {"x": 230, "y": 1560}, "mesa_centro": {"x": 540, "y": 1560}, "mesa_dir": {"x": 840, "y": 1560},
    "calendario": {"x": 800, "y": 560}, "janela": {"x": 240, "y": 380}}

DESENHOS_ESCRIVANINHA = {
    "calendario_parede": desenha_calendario_parede, "tenis": desenha_tenis, "prato_salada": desenha_prato_salada, "livro": desenha_livro,
    "caneca": desenha_caneca, "caderno": desenha_caderno, "mao_escreve": desenha_mao_escreve, "celular_amigos": desenha_celular_amigos,
    "prancheta": desenha_prancheta, "controle": desenha_controle, "caneta": desenha_caneta, "quadro_barras": desenha_quadro_barras,
}


def registra(C2):
    C2.CENARIOS["escrivaninha"] = dict(fundo=fundo_escrivaninha, frente=frente_escrivaninha, ancoras=ANCORAS_ESCRIVANINHA)
    C2.ASSENTOS["escrivaninha"] = {"cadeira"}
