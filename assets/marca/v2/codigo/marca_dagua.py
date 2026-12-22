"""Marca d'água PipoPop: 3 opções quadradas (PNG transparente, 600x600, < 1 MB)."""
import os
from base import *

S = 600
SAIDA = os.path.join(MARCA, "marca_dagua")
os.makedirs(SAIDA, exist_ok=True)


def holofote(t=1.0, s=S, pipo_esc=0.80, luz=1.0, rec=True):
    """A · HOLOFOTE: disco preto, luz de cinema em retícula, Pipo branca, aro fino, ponto vermelho."""
    k = 4  # supersample
    W = s * k
    c = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    disco = Image.new("L", (W, W), 0)
    ImageDraw.Draw(disco).ellipse([6 * k, 6 * k, W - 6 * k, W - 6 * k], fill=255)
    c.alpha_composite(massa(disco, PRETO))
    l = luz_halftone(W, W, W / 2, W * 0.40, W * 0.55, pitch=W / 34, cor=BRANCO, forca=0.85 * luz, raios=8)
    la = ImageChops.multiply(l.getchannel("A"), disco.filter(ImageFilter.MinFilter(41)))
    c.alpha_composite(massa(la, BRANCO))
    # Pipo com borda preta (descola da luz)
    tam = int(W * 0.58 * pipo_esc)
    if tam > 8:
        m = sil_mask(tam)
        borda = m.filter(ImageFilter.MaxFilter(2 * (5 * k) + 1))
        x, y = (W - m.width) // 2, int(W * 0.53 - m.height / 2)
        c.alpha_composite(massa(borda, PRETO), (x - 0, y - 0)) if False else None
        pad = (borda.width - m.width) // 2
        bm = Image.new("L", (m.width + 2 * pad, m.height + 2 * pad), 0); bm.paste(borda, (0, 0))
        mm = Image.new("L", bm.size, 0); mm.paste(m, (pad, pad))
        bm = mm.filter(ImageFilter.MaxFilter(2 * (5 * k) + 1))
        c.alpha_composite(massa(bm, PRETO), (x - pad, y - pad))
        c.alpha_composite(massa(mm, BRANCO), (x - pad, y - pad))
    aro = Image.new("L", (W, W), 0)
    ImageDraw.Draw(aro).ellipse([26 * k, 26 * k, W - 26 * k, W - 26 * k], outline=255, width=5 * k)
    c.alpha_composite(massa(aro, BRANCO))
    if rec:
        r = 30 * k
        cx, cy = int(W * 0.79), int(W * 0.21)
        d = ImageDraw.Draw(c)
        d.ellipse([cx - r - 7 * k, cy - r - 7 * k, cx + r + 7 * k, cy + r + 7 * k], fill=PRETO + (255,))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERM + (255,))
    return c.resize((s, s), Image.LANCZOS)


def eco(n_ecos=2, s=S, desloc=1.3, pipo_esc=1.0):
    """B · ECO: Pipo branca sólida e a silhueta repetida só em contorno atrás, descendo
    na diagonal, como as palavras repetidas das estampas. O último eco é vermelho."""
    k = 3
    W = s * k
    tam = int(W * 0.60 * pipo_esc)
    m = sil_mask(tam)
    passo = int(W * 0.085 * desloc)
    c = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    x0 = int(W * 0.10)
    y0 = int(W * 0.06)
    esp = 7 * k
    def lugar(mask, dx, dy):
        L = Image.new("L", (W, W), 0); L.paste(mask, (x0 + dx, y0 + dy)); return L
    solido = lugar(m, 0, 0)
    oclusao = solido.filter(ImageFilter.MaxFilter(2 * (5 * k) + 1))
    for i in range(n_ecos, 0, -1):
        e = lugar(m, i * passo, i * passo)
        cont = contorno_mask(e, esp)
        cont = ImageChops.subtract(cont, oclusao)
        # recorta pelos ecos da frente (mais perto do sólido)
        for j in range(1, i):
            frente = lugar(m, j * passo, j * passo).filter(ImageFilter.MaxFilter(2 * (3 * k) + 1))
            cont = ImageChops.subtract(cont, frente)
        sombra = cont.filter(ImageFilter.MaxFilter(2 * (3 * k) + 1))
        c.alpha_composite(massa(sombra, PRETO))
        c.alpha_composite(massa(cont, VERM if i == n_ecos else BRANCO))
    c.alpha_composite(massa(ImageChops.subtract(oclusao, solido), PRETO))
    c.alpha_composite(massa(solido, BRANCO))
    bb = c.getchannel("A").getbbox()
    c = c.crop(bb)
    q = int(max(c.size) * 1.04)
    out = Image.new("RGBA", (q, q), (0, 0, 0, 0))
    out.alpha_composite(c, ((q - c.width) // 2, (q - c.height) // 2))
    return out.resize((s, s), Image.LANCZOS)


def visor(s=S, t=1.0, pipo_esc=1.0, luz=1.0, cantos=1.0, rec=True, texto=True):
    """C · VISOR: quadro de cinema com barras, luz em retícula, Pipo branca, mira vermelha e PIPOPOP."""
    k = 4
    W = s * k
    c = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    m_quadro = Image.new("L", (W, W), 0)
    ImageDraw.Draw(m_quadro).rounded_rectangle([0, 0, W - 1, W - 1], radius=34 * k, fill=255)
    c.alpha_composite(massa(m_quadro, PRETO))
    barra = int(W * 0.17)
    l = luz_halftone(W, W, W / 2, W * 0.5, W * 0.52, pitch=W / 30, cor=BRANCO, forca=0.95 * luz)
    janela = Image.new("L", (W, W), 0)
    ImageDraw.Draw(janela).rectangle([0, barra, W, W - barra], fill=255)
    c.alpha_composite(massa(ImageChops.multiply(l.getchannel("A"), janela), BRANCO))
    tam = int(W * 0.52 * pipo_esc)
    if tam > 8:
        m = sil_mask(tam)
        pad = 6 * k
        mm = Image.new("L", (m.width + 2 * pad, m.height + 2 * pad), 0); mm.paste(m, (pad, pad))
        x, y = (W - mm.width) // 2, int(W * 0.50 - mm.height / 2)
        c.alpha_composite(massa(mm.filter(ImageFilter.MaxFilter(2 * pad + 1)), PRETO), (x, y))
        c.alpha_composite(massa(mm, BRANCO), (x, y))
    d = ImageDraw.Draw(c)
    if cantos > 0:
        mg = int(W * (0.07 + 0.10 * (1 - cantos)))
        cantos_mira(d, mg, barra - int(W * 0.035), W - mg, W - barra + int(W * 0.035), int(W * 0.11), 9 * k, VERM + (255,))
    if texto:
        f, tr = ajustar_largura("PIPOPOP", GROT, W * 0.62, tracking_em=0.04)
        tm = mascara_texto("PIPOPOP", f, tr)
        colar_mascara(c, tm, BRANCO, ((W - tm.width) // 2, W - barra + (barra - tm.height) // 2 - 2 * k))
    if rec:
        r = 15 * k
        cx, cy = int(W * 0.12), barra // 2
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERM + (255,))
        fm = fonte(MONO_B, int(W * 0.06))
        d.text((cx + r + 14 * k, cy), "REC", font=fm, fill=BRANCO + (255,), anchor="lm")
        fm2 = fonte(MONO, int(W * 0.05))
        d.text((W - int(W * 0.08), cy), "Nº 001", font=fm2, fill=BRANCO + (255,), anchor="rm")
    return c.resize((s, s), Image.LANCZOS)


OPCOES = {"A_holofote": holofote, "B_eco": eco, "C_visor": visor}

if __name__ == "__main__":
    for nome, fn in OPCOES.items():
        im = fn()
        p = os.path.join(SAIDA, f"marca_dagua_{nome}_600.png")
        im.save(p, optimize=True)
        print(nome, os.path.getsize(p) // 1024, "KB")
