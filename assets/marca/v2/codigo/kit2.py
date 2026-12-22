"""Kit v2 (pedido do Lucas, 22/12/2026, 12:53): fundo claro amarelado, Pipo toda branca à esquerda,
Pipo toda preta à direita, POP no meio na pegada da estampa AURA (sólido + repetição em contorno).
Perfis na mesma linha. A marca PipoPop não precisa aparecer em todo lugar."""
import os, sys
from base import *

SAIDA = os.path.join(MARCA, "kit_v3")
os.makedirs(SAIDA, exist_ok=True)
PALETAS = {
    "sol": dict(fundo=hexrgb("#F2C230"), luz=hexrgb("#F7D866"), contorno_branca=False),
    "manteiga": dict(fundo=hexrgb("#F6DE86"), luz=hexrgb("#FFEDB0"), contorno_branca=True),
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
        a = max(alpha_min, 0.75 - 0.22 * i)
        if i <= n_baixo:
            colar_mascara(c, cm, cor, (ox, ty + i * passo - oy), alpha=a)
        if i <= n_cima:
            colar_mascara(c, cm, cor, (ox, ty - i * passo - oy), alpha=a)
    colar_mascara(c, tm, cor, (tx, ty))
    return tm.size


def capa(w, h, seguro=None, pal_nome="sol", semente=3, texto="PIPO POP"):
    pal = PALETAS[pal_nome]
    k = 2
    W, H = w * k, h * k
    sw, sh = seguro or (w, h)
    sw, sh = sw * k, sh * k
    c = fundo(W, H, pal, semente)
    # POP no meio
    larg_pop = sw * (0.40 if texto == "POP" else 0.54)
    tw, th = palavra_aura(c, texto, W / 2, H / 2, larg_pop, sh * 0.42, PRETO,
                          n_cima=1 + int((H / 2) / (sh * 0.35)), n_baixo=1 + int((H / 2) / (sh * 0.35)))
    # Pipos: branca à esquerda, preta à direita
    alt_p = int(min(sh * 0.62, H * 0.62, sw * (0.22 if texto == "POP" else 0.15)))
    sd = max(3, int(alt_p * 0.04))
    branca = sombra_dura(pipo_cor(alt_p, BRANCO, pal, k), sd, sd, PRETO)
    preta = sombra_dura(pipo_cor(alt_p, PRETO, pal, k), sd, sd, BRANCO)
    meio_esq = (W / 2 - tw / 2 + (W - sw) / 2) / 2
    meio_dir = W - meio_esq
    c.alpha_composite(branca, (int(meio_esq - branca.width / 2), int(H / 2 - branca.height / 2)))
    c.alpha_composite(preta, (int(meio_dir - preta.width / 2), int(H / 2 - preta.height / 2)))
    # assinatura discreta
    fm = fonte(MONO_B, max(10, int(sh * 0.045)))
    d = ImageDraw.Draw(c)
    if texto != "POP":
        # acabamento de estampa: citação gótica em cima, linha mono embaixo
        fg = fonte(ITAL, max(12, int(th * 0.34)))
        q = "“o mundo é mais estranho do que te contaram.”"
        bq = d.textbbox((W / 2, H / 2 - th * 0.5 - th * 0.30), q, font=fg, anchor="md")
        d.rectangle([bq[0] - th * 0.45, bq[1] - th * 0.14, bq[2] + th * 0.45, bq[3] + th * 0.14], fill=pal["fundo"] + (255,))
        d.text((W / 2, H / 2 - th * 0.5 - th * 0.30), q, font=fg, fill=PRETO + (255,), anchor="md")
        fm2 = fonte(MONO_B, max(10, int(th * 0.24)))
        r_ = "CIÊNCIA  ·  MITO  ·  HISTÓRIA  ·  Nº 001"
        br = d.textbbox((W / 2, H / 2 + th * 0.5 + th * 0.30), r_, font=fm2, anchor="ma")
        d.rectangle([br[0] - th * 0.45, br[1] - th * 0.14, br[2] + th * 0.45, br[3] + th * 0.14], fill=pal["fundo"] + (255,))
        d.rectangle([br[0] - th * 0.12, br[1] - th * 0.06, br[2] + th * 0.12, br[3] + th * 0.06], fill=PRETO + (255,))
        d.text((W / 2, H / 2 + th * 0.5 + th * 0.30), r_, font=fm2, fill=pal["fundo"] + (255,), anchor="ma")
    if texto == "POP":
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
    elif opcao == "estouro":
        # a mesma composição da marca d'água estática: espiguinha atrás, Pipo pipoca preta na frente
        from eco3 import estatica_studio
        art = estatica_studio(s=int(W * 0.70), k=1)
        c.alpha_composite(art, (int((W - art.width) / 2), int((W - art.height) / 2 + W * 0.02)))
    elif opcao == "final":
        # escolha do Lucas (13:34): o Estouro na frente, com o fundo do perfil PIPO POP atrás
        perfil_fundo = perfil(tam, "pipopop_fundo", pal_nome)
        c = perfil_fundo.convert("RGBA").resize((W, W), Image.LANCZOS)
        from eco3 import estatica_studio
        art = estatica_studio(s=int(W * 0.66), k=1)
        c.alpha_composite(art, (int((W - art.width) / 2), int((W - art.height) / 2 + W * 0.02)))
    elif opcao in ("pipopop", "pipopop_fundo"):
        # PIPO em cima, POP embaixo com a Pipo branca no lugar do O, repetição em contorno
        larg = W * 0.74
        f, tr = ajustar_largura("PIPO", GROT, larg, tracking_em=0.01)
        m1 = mascara_texto("PIPO", f, tr)
        m2 = mascara_texto("POP", f, tr)
        esp = max(2, int(m1.height * 0.03))
        c1, c2 = contorno("PIPO", f, esp, tr), contorno("POP", f, esp, tr)
        gap = int(m1.height * 0.16)
        y1 = int(W / 2 - m1.height - gap / 2)
        y2 = int(W / 2 + gap / 2)
        passo = m1.height + gap
        for i in (3, 2, 1):
            a = max(0.18, 1 - 0.3 * i)
            colar_mascara(c, c1, PRETO, ((W - c1.width) // 2, y1 - i * passo - esp), alpha=a)
            colar_mascara(c, c2, PRETO, ((W - c2.width) // 2, y2 + i * passo - esp), alpha=a)
        x2 = (W - m2.width) // 2
        if opcao == "pipopop_fundo":
            # como fundo, o nome fica todo em contorno para a arte da frente respirar
            colar_mascara(c, c1, PRETO, ((W - c1.width) // 2, y1 - esp), alpha=0.85)
            colar_mascara(c, c2, PRETO, ((W - c2.width) // 2, y2 - esp), alpha=0.85)
            return c.resize((tam, tam), Image.LANCZOS).convert("RGB")
        colar_mascara(c, m1, PRETO, ((W - m1.width) // 2, y1))
        colar_mascara(c, m2, PRETO, (x2, y2))
        if opcao == "pipopop_fundo":
            return c.resize((tam, tam), Image.LANCZOS).convert("RGB")
        # Pipo no lugar do O de POP
        f_o = f.getlength("P") + tr
        o_cx = x2 + f_o + f.getlength("O") / 2
        alt = int(m2.height * 1.32)
        mm = sil_mask(alt)
        pad = int(alt * 0.07)
        bx = Image.new("L", (mm.width + 2 * pad, mm.height + 2 * pad), 0)
        bx.paste(mm, (pad, pad))
        x, y = int(o_cx - bx.width / 2), int(y2 + m2.height / 2 - bx.height / 2 + alt * 0.04)
        c.alpha_composite(massa(bx.filter(ImageFilter.MaxFilter(2 * pad + 1)), pal["fundo"]), (x, y))
        c.alpha_composite(massa(bx.filter(ImageFilter.MaxFilter(2 * int(alt * 0.025) + 1)), PRETO), (x, y))
        c.alpha_composite(massa(bx, BRANCO), (x, y))
    elif opcao == "eco":
        # Pipo preta sólida; atrás, a espiguinha (antes de estourar) repetida em contorno, subindo de baixo
        from espiguinha import mascaras as _esp
        alt = int(W * 0.46)
        m = sil_mask(alt)
        cx, cy = W / 2, W * 0.40
        passo = int(alt * 0.30)
        em = _esp(alt * 1.25)[0].point(lambda v: 255 if v > 127 else 0)
        esp = max(3, int(alt * 0.022))
        frente = Image.new("L", (W, W), 0)
        frente.paste(m, (int(cx - m.width / 2), int(cy - m.height / 2)))
        ocl = frente.filter(ImageFilter.MaxFilter(2 * esp + 1))
        for i in (2, 1):
            e = Image.new("L", (W, W), 0)
            e.paste(em, (int(cx - em.width / 2), int(cy - em.height / 2 + i * passo)))
            cont = ImageChops.subtract(contorno_mask(e, esp), ocl)
            for j in range(1, i):
                ej = Image.new("L", (W, W), 0)
                ej.paste(em, (int(cx - em.width / 2), int(cy - em.height / 2 + j * passo)))
                cont = ImageChops.subtract(cont, ej.filter(ImageFilter.MaxFilter(2 * esp + 1)))
            c.alpha_composite(massa(cont.point(lambda v: int(v * (0.95 if i == 1 else 0.6))), BRANCO))
        c.alpha_composite(massa(ImageChops.subtract(ocl, frente), pal["fundo"]))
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
    if "teste4" in arg:
        for pal in ("manteiga", "creme", "sol"):
            capa(2400, 600, None, pal).save(f"{SAIDA}/teste4_redbubble_{pal}.jpg", quality=90)
        perfil(1080, "estouro", "manteiga").save(f"{SAIDA}/teste4_perfil_eco.png")
        perfil(1080, "pipopop", "manteiga").save(f"{SAIDA}/teste4_perfil_pipopop.png")
    if "teste3" in arg:
        capa(2560, 1440, (1546, 423), "sol").save(f"{SAIDA}/teste3_youtube.jpg", quality=90)
        capa(2400, 600, None, "sol").save(f"{SAIDA}/teste3_redbubble.jpg", quality=90)
        perfil(1080, "pipopop").save(f"{SAIDA}/teste3_perfil_pipopop.png")
    if "teste" in arg:
        for pal in PALETAS:
            capa(2560, 1440, (1546, 423), pal).save(f"{SAIDA}/teste_youtube_{pal}.jpg", quality=90)
        for op in ("duo", "pipopop", "eco"):
            perfil(1080, op).save(f"{SAIDA}/teste_perfil_{op}.png")
    if "tudo" in arg:
        pal = arg[arg.index("tudo") + 1] if len(arg) > arg.index("tudo") + 1 else "sol"
        for n, (w, h, seg) in CAPAS.items():
            capa(w, h, seg, pal).save(f"{SAIDA}/{n}.jpg", quality=92)
            print(n)
