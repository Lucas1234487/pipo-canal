"""A Pipo antes de estourar: espiguinha de milho em uma cor, desenhada por código.

Grãos em grade (frestas), palha dos dois lados, fios no topo e o laço da Pipo (vermelho na versão
detalhada). Devolve a silhueta cheia (para contorno/eco/oclusão) e a versão com detalhe (para a frente).
"""
import math
from PIL import Image, ImageDraw, ImageFilter

BASE = 1600  # altura de referência; tudo é desenhado nela e reduzido
_CACHE = {}


def _bez(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]


def _desenha():
    H = BASE
    W = int(H * 0.78)
    cx = W / 2
    sil = Image.new("L", (W, H), 0)
    det = Image.new("L", (W, H), 0)          # corpo com frestas
    laco = Image.new("L", (W, H), 0)
    ds, dd, dl = ImageDraw.Draw(sil), ImageDraw.Draw(det), ImageDraw.Draw(laco)

    # sabugo: perfil que afina em cima e embaixo
    y0, y1 = H * 0.17, H * 0.90
    hw = H * 0.175
    esq, dir_ = [], []
    for i in range(81):
        v = i / 80
        w = hw * math.sin(math.pi * (0.04 + 0.92 * v)) ** 0.62 * (0.86 + 0.14 * v)
        y = y0 + (y1 - y0) * v
        esq.append((cx - w, y))
        dir_.append((cx + w, y))
    corpo = esq + dir_[::-1]
    for d in (ds, dd):
        d.polygon(corpo, fill=255)
    # grãos: frestas horizontais (levemente curvas) e verticais (seguem a largura)
    fr = max(3, int(H * 0.017))
    linhas = 10
    for r in range(1, linhas):
        v = r / linhas
        y = y0 + (y1 - y0) * v
        w = hw * math.sin(math.pi * (0.04 + 0.92 * v)) ** 0.62 * (0.86 + 0.14 * v)
        pts = [(cx + u * w, y + H * 0.010 * (1 - u * u)) for u in [k / 10 - 1 for k in range(21)]]
        dd.line(pts, fill=0, width=fr)
    for col in (-0.55, 0.0, 0.55):
        pts = []
        for i in range(41):
            v = 0.03 + 0.94 * i / 40
            w = hw * math.sin(math.pi * (0.04 + 0.92 * v)) ** 0.62 * (0.86 + 0.14 * v)
            pts.append((cx + col * w * 1.05, y0 + (y1 - y0) * v))
        dd.line(pts, fill=0, width=fr)

    # palha: duas folhas que nascem embaixo e sobem pelos lados
    def folha(lado, topo_y, topo_x):
        base_e = (cx - lado * H * 0.02, H * 0.985)
        base_d = (cx + lado * H * 0.10, H * 0.965)
        ponta = (cx + lado * topo_x, topo_y)
        ext = _bez(base_d, (cx + lado * H * 0.30, H * 0.80), ponta)
        inte = _bez(ponta, (cx + lado * H * 0.10, H * 0.70), base_e)
        return ext + inte

    for lado, ty, tx in ((-1, H * 0.44, H * 0.255), (1, H * 0.50, H * 0.245)):
        f = folha(lado, ty, tx)
        ds.polygon(f, fill=255)
        dd.polygon(f, fill=255)
        dd.line(f + [f[0]], fill=0, width=fr)          # fresta separa folha do sabugo
        # nervura
        nerv = _bez((cx + lado * H * 0.06, H * 0.95), (cx + lado * H * 0.17, H * 0.76), (cx + lado * (tx - H * 0.02), ty + H * 0.05))
        dd.line(nerv, fill=0, width=max(2, fr // 2))

    # fecha o vão entre as folhas embaixo
    ds.polygon([(cx - H * 0.06, H * 0.97), (cx + H * 0.08, H * 0.96), (cx, H * 0.90)], fill=255)

    # fios (cabelo) no topo
    for ang, comp in ((-0.55, 0.15), (-0.2, 0.17), (0.15, 0.16), (0.5, 0.13)):
        p0 = (cx + H * 0.03 * ang, y0 + H * 0.02)
        p2 = (cx + H * 0.16 * math.sin(ang), y0 - H * comp)
        p1 = ((p0[0] + p2[0]) / 2 + H * 0.03 * ang, (p0[1] + p2[1]) / 2)
        pts = _bez(p0, p1, p2, 20)
        for d in (ds, dd):
            d.line(pts, fill=255, width=int(H * 0.026), joint="curve")
            d.ellipse([p2[0] - H * 0.016, p2[1] - H * 0.016, p2[0] + H * 0.016, p2[1] + H * 0.016], fill=255)

    # laço da Pipo (à esquerda do topo)
    lx, ly, s = cx - H * 0.10, y0 + H * 0.05, H * 0.062
    asa_e = [(lx, ly), (lx - s * 1.25, ly - s * 0.75), (lx - s * 1.15, ly + s * 0.75)]
    asa_d = [(lx, ly), (lx + s * 1.25, ly - s * 0.85), (lx + s * 1.10, ly + s * 0.65)]
    for d in (ds, dl):
        d.polygon(asa_e, fill=255)
        d.polygon(asa_d, fill=255)
        d.ellipse([lx - s * 0.34, ly - s * 0.34, lx + s * 0.34, ly + s * 0.34], fill=255)
    # o laço também entra na versão detalhada com uma fresta em volta (fica separado)
    dd.polygon(asa_e, fill=0)
    dd.polygon(asa_d, fill=0)
    dd.ellipse([lx - s * 0.34, ly - s * 0.34, lx + s * 0.34, ly + s * 0.34], fill=0)
    folga = laco.filter(ImageFilter.MaxFilter(2 * fr + 1))
    det.paste(0, mask=folga)

    bb = sil.getbbox()
    p = int(H * 0.04)
    bb = (bb[0] - p, bb[1] - p, bb[2] + p, bb[3] + p)
    return sil.crop(bb), det.crop(bb), laco.crop(bb)


def mascaras(alt):
    """(silhueta, corpo com frestas, laço) com altura alt, suavizadas."""
    if "orig" not in _CACHE:
        _CACHE["orig"] = _desenha()
    s, d, l = _CACHE["orig"]
    e = alt / s.height
    tam = (max(1, round(s.width * e)), max(1, round(alt)))
    out = []
    for m in (s, d, l):
        r = m.resize(tam, Image.LANCZOS)
        out.append(r)
    return out


def linhas(alt, esp):
    """Espiguinha em traço: contorno da silhueta + as frestas dos grãos e da palha (para os ecos)."""
    from PIL import ImageChops
    s, d, l = mascaras(alt)
    s = s.point(lambda v: 255 if v > 127 else 0)
    gross = s.filter(ImageFilter.MaxFilter(2 * esp + 1))
    cont = ImageChops.subtract(gross, s)
    frestas = ImageChops.subtract(s, d.point(lambda v: 255 if v > 127 else 0))
    frestas = ImageChops.subtract(frestas, l.point(lambda v: 255 if v > 60 else 0))
    if esp > 2:
        frestas = frestas.filter(ImageFilter.MaxFilter(3))
    return ImageChops.lighter(cont, frestas).filter(ImageFilter.GaussianBlur(0.6)), gross
