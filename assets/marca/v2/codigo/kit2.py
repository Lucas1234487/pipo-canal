"""Kit v2 (pedido do Lucas, 22/12/2026, 12:53): fundo claro amarelado, Pipo toda branca à esquerda,
Pipo toda preta à direita, POP no meio na pegada da estampa AURA (sólido + repetição em contorno).
Perfis na mesma linha. A marca PipoPop não precisa aparecer em todo lugar."""
import os, sys
from base import *

SAIDA = os.path.join(MARCA, "kit_v2")
os.makedirs(SAIDA, exist_ok=True)
PALETAS = {
    "sol": dict(fundo=hexrgb("#F2C230"), luz=hexrgb("#F7D866"), contorno_branca=False),
    "creme": dict(fundo=hexrgb("#F1E2B0"), luz=hexrgb("#E9D394"), contorno_branca=True),
}


def fundo(w, h, pal, semente=1):
    c = Image.new("RGB", (w, h), pal["fundo"])
    c = grao(c, 6, semente).convert("RGBA")
    return c


def pipo_cor(alt, cor, pal, k):
    """Silhueta de uma cor; a branca ganha contorno preto fino no fundo creme."""
    m = sil_mask(alt)
    pad = max(2, int(alt * 0.03))
    mm = Image.new("L", (m.width + 2 * pad, m.height + 2 * pad), 0)
    mm.paste(m, (pad, pad))
    out = Image.new("RGBA", mm.size, (0, 0, 0, 0))
    if cor == BRANCO and pal["contorno_branca"]:
        out.alpha_composite(massa(mm.filter(ImageFilter.MaxFilter(2 * max(2, int(alt * 0.012)) + 1)), PRETO))
    out.alpha_composite(massa(mm, cor))
    return out


def sombra_dura(img, dx, dy, cor):
    """Sombra chapada deslocada (adesivo/streetwear)."""
    s = massa(img.getchannel("A"), cor)
    out = Image.new("RGBA", (img.width + abs(dx), img.height + abs(dy)), (0, 0, 0, 0))
    out.alpha_composite(s, (max(dx, 0), max(dy, 0)))
    out.alpha_composite(img, (max(-dx, 0), max(-dy, 0)))
    return out


def palavra_aura(c, txt, cx, cy, larg, alt_max, cor, n_cima, n_baixo, esp_rel=0.022, alpha_min=0.15):
    f, tr = ajustar_largura(txt, GROT, larg, tracking_em=0.01)
    tm = mascara_texto(txt, f, tr)
    if tm.height > alt_max:
        f, tr = ajustar_largura(txt, GROT, larg * alt_max / tm.height, tracking_em=0.01)
        tm = mascara_texto(txt, f, tr)
    esp = max(2, int(tm.height * esp_rel))
    cm = contorno(txt, f, esp, tr)
    tx, ty = int(cx - tm.width / 2), int(cy - tm.height / 2)
    passo = int(tm.height * 0.82)
    ox, oy = tx - (cm.width - tm.width) // 2, (cm.height - tm.height) // 2
    for i in range(max(n_cima, n_baixo), 0, -1):
        a = max(alpha_min, 1 - 0.27 * i)
        if i <= n_baixo:
            colar_mascara(c, cm, cor, (ox, ty + i * passo - oy), alpha=a)
        if i <= n_cima:
            colar_mascara(c, cm, cor, (ox, ty - i * passo - oy), alpha=a)
    colar_mascara(c, tm, cor, (tx, ty))
    return tm.size


def capa(w, h, seguro=None, pal_nome="sol", semente=3):
    pal = PALETAS[pal_nome]
    k = 2
    W, H = w * k, h * k
    sw, sh = seguro or (w, h)
    sw, sh = sw * k, sh * k
    c = fundo(W, H, pal, semente)
    # luz suave em retícula, cor do próprio fundo um pouco mais clara (aura)
    c.alpha_composite(luz_halftone(W, H, W / 2, H / 2, max(sw * 0.42, sh * 1.2), pitch=sh / 30,
                                   cor=pal["luz"], forca=0.9, raios=12))
    # POP no meio
    larg_pop = sw * 0.40
    tw, th = palavra_aura(c, "POP", W / 2, H / 2, larg_pop, sh * 0.42, PRETO,
                          n_cima=1 + int((H / 2) / (sh * 0.35)), n_baixo=1 + int((H / 2) / (sh * 0.35)))
    # Pipos: branca à esquerda, preta à direita
    alt_p = int(min(sh * 0.80, sw * 0.22))
    sd = max(3, int(alt_p * 0.04))
    branca = sombra_dura(pipo_cor(alt_p, BRANCO, pal, k), sd, sd, PRETO)
    preta = pipo_cor(alt_p, PRETO, pal, k)
    meio_esq = (W / 2 - tw / 2 + (W - sw) / 2) / 2
    meio_dir = W - meio_esq
    c.alpha_composite(branca, (int(meio_esq - branca.width / 2), int(H / 2 - branca.height / 2)))
    c.alpha_composite(preta, (int(meio_dir - preta.width / 2), int(H / 2 - preta.height / 2)))
    # assinatura discreta
    fm = fonte(MONO_B, max(10, int(sh * 0.045)))
    d = ImageDraw.Draw(c)
    d.text((W / 2, (H + sh) / 2 - sh * 0.03), "PIPOPOP  ·  Nº 001", font=fm, fill=PRETO + (255,), anchor="md")
    return c.resize((w, h), Image.LANCZOS).convert("RGB")


def perfil(tam, opcao, pal_nome="sol"):
    pal = PALETAS[pal_nome]
    k = 2
    W = tam * k
    c = fundo(W, W, pal)
    c.alpha_composite(luz_halftone(W, W, W / 2, W / 2, W * 0.62, pitch=W / 42, cor=pal["luz"], forca=0.9, raios=12))
    if opcao == "duo":
        # Pipo branca atrás, Pipo preta na frente, deslocadas como as duas da capa
        alt = int(W * 0.50)
        b = sombra_dura(pipo_cor(alt, BRANCO, pal, k), int(alt * 0.04), int(alt * 0.04), PRETO)
        p = pipo_cor(alt, PRETO, pal, k)
        c.alpha_composite(b, (int(W * 0.40 - b.width / 2), int(W * 0.45 - b.height / 2)))
        borda = massa(p.getchannel("A").filter(ImageFilter.MaxFilter(2 * int(alt * 0.025) + 1)), pal["fundo"])
        c.alpha_composite(borda, (int(W * 0.60 - p.width / 2), int(W * 0.56 - p.height / 2)))
        c.alpha_composite(p, (int(W * 0.60 - p.width / 2), int(W * 0.56 - p.height / 2)))
    elif opcao == "pop":
        # POP com repetição em contorno e a Pipo branca no lugar do O
        palavra_aura(c, "POP", W / 2, W / 2, W * 0.78, W * 0.36, PRETO, n_cima=2, n_baixo=2, esp_rel=0.03)
        alt = int(W * 0.40)
        m = sil_mask(alt)
        pad = int(alt * 0.06)
        mm = Image.new("L", (m.width + 2 * pad, m.height + 2 * pad), 0)
        mm.paste(m, (pad, pad))
        x, y = int(W / 2 - mm.width / 2), int(W / 2 - mm.height / 2)
        c.alpha_composite(massa(mm.filter(ImageFilter.MaxFilter(2 * pad + 1)), pal["fundo"]), (x, y))
        c.alpha_composite(massa(mm.filter(ImageFilter.MaxFilter(2 * int(alt * 0.02) + 1)), PRETO), (x, y))
        c.alpha_composite(massa(mm, BRANCO), (x, y))
    elif opcao == "eco":
        # Pipo preta sólida com a silhueta repetida em contorno descendo (como a marca d'água)
        alt = int(W * 0.46)
        m = sil_mask(alt)
        cx, cy = W / 2, W * 0.36
        passo = int(alt * 0.30)
        esp = max(3, int(alt * 0.022))
        frente = Image.new("L", (W, W), 0)
        frente.paste(m, (int(cx - m.width / 2), int(cy - m.height / 2)))
        ocl = frente.filter(ImageFilter.MaxFilter(2 * esp + 1))
        for i in (2, 1):
            e = Image.new("L", (W, W), 0)
            e.paste(m, (int(cx - m.width / 2), int(cy - m.height / 2 + i * passo)))
            cont = ImageChops.subtract(contorno_mask(e, esp), ocl)
            for j in range(1, i):
                ej = Image.new("L", (W, W), 0)
                ej.paste(m, (int(cx - m.width / 2), int(cy - m.height / 2 + j * passo)))
                cont = ImageChops.subtract(cont, ej.filter(ImageFilter.MaxFilter(2 * esp + 1)))
            c.alpha_composite(massa(cont, BRANCO))
        c.alpha_composite(massa(frente, PRETO))
    return c.resize((tam, tam), Image.LANCZOS).convert("RGB")


CAPAS = {
    "youtube_capa_2560x1440": (2560, 1440, (1546, 423)),
    "facebook_capa_1640x624": (1640, 624, (1100, 560)),
    "redbubble_capa_2400x600": (2400, 600, None),
    "teepublic_capa_2000x600": (2000, 600, None),
    "threadless_capa_2000x400": (2000, 400, None),
    "threadless_social_1200x603": (1200, 603, None),
    "colab55_capa_2560x640": (2560, 640, None),
    "umapenca_youdraw_capa_2560x640": (2560, 640, None),
}
PERFIL_TAMANHOS = {"youtube_800": 800, "instagram_1080": 1080, "facebook_720": 720,
                   "lojas_1000": 1000, "threadless_logo_500": 500}

if __name__ == "__main__":
    arg = sys.argv[1:]
    if "teste" in arg:
        for pal in PALETAS:
            capa(2560, 1440, (1546, 423), pal).save(f"{SAIDA}/teste_youtube_{pal}.jpg", quality=90)
        for op in ("duo", "pop", "eco"):
            perfil(1080, op).save(f"{SAIDA}/teste_perfil_{op}.png")
    if "tudo" in arg:
        pal = arg[arg.index("tudo") + 1] if len(arg) > arg.index("tudo") + 1 else "sol"
        for n, (w, h, seg) in CAPAS.items():
            capa(w, h, seg, pal).save(f"{SAIDA}/{n}.jpg", quality=92)
            print(n)
