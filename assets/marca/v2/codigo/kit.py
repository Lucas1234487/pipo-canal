"""Kit de perfil e capa PipoPop (22/12/2026), estilo das estampas: preto, creme e vermelho,
grotesca larga com repetição em contorno, luz em retícula e a Pipo em silhueta de uma cor."""
import os
from base import *

SAIDA = os.path.join(MARCA, "kit")
os.makedirs(SAIDA, exist_ok=True)
FRASE = "“o mundo é mais estranho do que te contaram.”"
RODAPE = "CIÊNCIA  ·  MITO  ·  HISTÓRIA  ·  VÍDEO NOVO TODO DIA"


def fundo(w, h, cor, semente=1):
    c = Image.new("RGB", (w, h), cor)
    return grao(c, 7, semente).convert("RGBA")


def perfil(tam=1080, tema="preto"):
    fundo_cor, tinta = (PRETO, BRANCO) if tema == "preto" else (BRANCO, PRETO)
    k = 2
    W = tam * k
    c = fundo(W, W, fundo_cor)
    c.alpha_composite(luz_halftone(W, W, W / 2, W * 0.47, W * 0.62, pitch=W / 40, cor=tinta, forca=0.9, raios=8))
    m = sil_mask(int(W * 0.56))
    pad = int(W * 0.018)
    mm = Image.new("L", (m.width + 2 * pad, m.height + 2 * pad), 0)
    mm.paste(m, (pad, pad))
    x, y = (W - mm.width) // 2, int(W * 0.53 - mm.height / 2)
    c.alpha_composite(massa(mm.filter(ImageFilter.MaxFilter(2 * pad + 1)), fundo_cor), (x, y))
    c.alpha_composite(massa(mm, tinta), (x, y))
    # ponto vermelho (o REC da marca), dentro do círculo de corte
    r = int(W * 0.035)
    cx, cy = int(W * 0.775), int(W * 0.215)
    d = ImageDraw.Draw(c)
    d.ellipse([cx - r - pad, cy - r - pad, cx + r + pad, cy + r + pad], fill=fundo_cor + (255,))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=VERM + (255,))
    return c.resize((tam, tam), Image.LANCZOS).convert("RGB")


def capa(w, h, seguro=None, semente=2):
    """seguro = (largura, altura) da área que aparece em todo aparelho, centrada."""
    k = 2
    W, H = w * k, h * k
    sw, sh = (seguro or (w, h))
    sw, sh = sw * k, sh * k
    sx0, sy0 = (W - sw) // 2, (H - sh) // 2
    c = fundo(W, H, PRETO, semente)
    # PIPOPOP: sólido em cima, repetições só em contorno embaixo (como AURA e THEIA)
    larg = sw * 0.80
    f, tr = ajustar_largura("PIPOPOP", GROT, larg, tracking_em=0.02)
    alt_max = sh * 0.27
    tm = mascara_texto("PIPOPOP", f, tr)
    if tm.height > alt_max:
        f, tr = ajustar_largura("PIPOPOP", GROT, larg * alt_max / tm.height, tracking_em=0.02)
        tm = mascara_texto("PIPOPOP", f, tr)
    esp = max(2, int(tm.height * 0.02))
    cm = contorno("PIPOPOP", f, esp, tr)
    tx = (W - tm.width) // 2
    ty = int(sy0 + sh * 0.20)
    # luz de cinema atrás da Pipo, em retícula fina
    c.alpha_composite(luz_halftone(W, H, W / 2, ty + tm.height * 0.5, sh * 0.95, pitch=sh / 48, cor=BRANCO,
                                   forca=0.62, raios=10))
    passo = int(tm.height * 0.86)
    ox = tx - (cm.width - tm.width) // 2
    i = 1
    while ty + i * passo < H:
        cor = VERM if i == 1 else BRANCO
        a = 1.0 if i == 1 else max(0.15, 0.85 - 0.25 * (i - 2))
        colar_mascara(c, cm, cor, (ox, ty + i * passo - (cm.height - tm.height) // 2), alpha=a)
        i += 1
    # fora da área segura (TV, telas grandes): repetições também para cima
    i = 1
    while ty - i * passo + tm.height > 0:
        yy = ty - i * passo
        if yy + tm.height < sy0:
            colar_mascara(c, cm, BRANCO, (ox, yy - (cm.height - tm.height) // 2), alpha=max(0.12, 0.6 - 0.15 * i))
        i += 1
    # faixa preta atrás do sólido para ele descolar da luz
    colar_mascara(c, tm.filter(ImageFilter.MaxFilter(2 * esp + 1)), PRETO, (tx - esp, ty - esp))
    colar_mascara(c, tm, BRANCO, (tx, ty))
    # a Pipo entra como o "O" do meio: silhueta branca com borda preta
    alt_p = int(min(sh * 0.55, tm.height * 1.75))
    m = sil_mask(alt_p)
    pad = max(4, int(alt_p * 0.045))
    mm = Image.new("L", (m.width + 2 * pad, m.height + 2 * pad), 0)
    mm.paste(m, (pad, pad))
    px = (W - mm.width) // 2
    py = int(ty + tm.height * 0.70 - mm.height * 0.5)
    py = max(sy0 - pad, min(py, sy0 + sh - mm.height + pad))
    c.alpha_composite(massa(mm.filter(ImageFilter.MaxFilter(2 * pad + 1)), PRETO), (px, py))
    c.alpha_composite(massa(mm, BRANCO), (px, py))
    d = ImageDraw.Draw(c)
    # frase em cima, rodapé em mono embaixo, dentro da área segura
    ff = fonte(GOT, max(14, int(sh * 0.075)))
    fb = d.textbbox((W / 2, sy0 + sh * 0.04), FRASE, font=ff, anchor="ma")
    d.rectangle([fb[0] - 16 * k, fb[1] - 6 * k, fb[2] + 16 * k, fb[3] + 6 * k], fill=PRETO + (255,))
    d.text((W / 2, sy0 + sh * 0.04), FRASE, font=ff, fill=BRANCO + (255,), anchor="ma")
    fr = fonte(MONO_B, max(12, int(sh * 0.052)))
    ybase = sy0 + sh * 0.97
    larg_r = fr.getlength(RODAPE)
    if larg_r > sw * 0.95:
        fr = fonte(MONO_B, max(10, int(sh * 0.052 * sw * 0.95 / larg_r)))
    # tarja preta por baixo do rodapé
    bb = d.textbbox((W / 2, ybase), RODAPE, font=fr, anchor="md")
    d.rectangle([bb[0] - 20 * k, bb[1] - 8 * k, bb[2] + 20 * k, bb[3] + 8 * k], fill=PRETO + (255,))
    d.text((W / 2, ybase), RODAPE, font=fr, fill=BRANCO + (255,), anchor="md")
    r = max(4, int(sh * 0.018))
    d.ellipse([bb[0] - 12 * k - 2 * r, (bb[1] + bb[3]) / 2 - r, bb[0] - 12 * k, (bb[1] + bb[3]) / 2 + r], fill=VERM + (255,))
    return c.resize((w, h), Image.LANCZOS).convert("RGB")


PERFIS = {  # nome: (tamanho, tema)
    "youtube_perfil_800": (800, "preto"),
    "instagram_perfil_1080": (1080, "preto"),
    "facebook_perfil_720": (720, "preto"),
    "lojas_perfil_1000": (1000, "preto"),
    "threadless_logo_500": (500, "preto"),
    "perfil_versao_branca_1080": (1080, "branco"),
}
CAPAS = {  # nome: (w, h, área segura)
    "youtube_capa_2560x1440": (2560, 1440, (1546, 423)),
    "facebook_capa_1640x624": (1640, 624, (1100, 560)),
    "redbubble_capa_2400x600": (2400, 600, None),
    "teepublic_capa_2000x600": (2000, 600, None),
    "threadless_capa_2000x400": (2000, 400, None),
    "threadless_social_1200x603": (1200, 603, None),
    "colab55_capa_2560x640": (2560, 640, None),
    "umapenca_youdraw_capa_2560x640": (2560, 640, None),
}

if __name__ == "__main__":
    import sys
    so = sys.argv[1:]
    for nome, (t, tema) in PERFIS.items():
        if so and nome not in so:
            continue
        perfil(t, tema).save(os.path.join(SAIDA, nome + ".png"), optimize=True)
        print(nome)
    for nome, (w, h, seg) in CAPAS.items():
        if so and nome not in so:
            continue
        p = os.path.join(SAIDA, nome + ".jpg")
        capa(w, h, seg).save(p, quality=92)
        print(nome, os.path.getsize(p) // 1024, "KB")
