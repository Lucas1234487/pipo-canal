"""Marca d'água ECO v2 (escolha do Lucas, 22/12/2026, 12:52).

A sombra do fundo é a Pipo antes de estourar (a espiga). Os ecos da espiga sobem de baixo,
da camada de trás para a da frente, no "tum"; no "pim" ela estoura no meio e a Pipo pipoca
aparece na frente; depois a marca some. Tempos casados com assets/som/pipo_tum_pim.wav:
tum em 0 ms (decai até ~470 ms), pim em 480 ms, gota invertida subindo até ~980 ms.

Camadas, de trás para a frente: eco 3 (vermelho) < eco 2 < eco 1 < espiga sólida / estouro < Pipo pipoca.
Cada eco é só contorno e é recortado pelo que está na frente dele (nada aparece "um dentro do outro").
"""
import math, os, shutil, subprocess, sys
from base import *

AQUI = os.path.dirname(os.path.abspath(__file__))
ESPIGA = os.path.join(os.path.dirname(AQUI), "imagens", "espiga_recorte.png")
SAIDA = os.path.join(MARCA, "marca_dagua")
os.makedirs(SAIDA, exist_ok=True)
FPS = 30
DUR = 2.6          # a marca some aos 2,4 s
T_PIM = 0.48
T_SAI = 2.0
_ESP = None


def esp_mask(alt):
    global _ESP
    if _ESP is None:
        _ESP = Image.open(ESPIGA).getchannel("A")
    e = alt / _ESP.height
    m = _ESP.resize((max(1, round(_ESP.width * e)), max(1, round(alt))), Image.LANCZOS)
    m = m.point(lambda v: 255 if v > 127 else 0)
    # tira os fios de cabelo finos (ficam ruído no contorno pequeno): abertura morfológica
    r = max(1, int(alt * 0.012)) * 2 + 1
    m = m.filter(ImageFilter.MinFilter(r)).filter(ImageFilter.MaxFilter(r))
    return m.filter(ImageFilter.GaussianBlur(max(0.6, alt / 900)))


def cl(x):
    return min(max(x, 0.0), 1.0)


def ease_out(t):
    return 1 - (1 - cl(t)) ** 3


def ease_in(t):
    return cl(t) ** 3


def pulo(t, pico=1.15):
    t = cl(t)
    if t < 0.55:
        return ease_out(t / 0.55) * pico
    return pico - (pico - 1) * ease_out((t - 0.55) / 0.45)


def quadro(t, s=360, k=3):
    W = s * k
    c = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    esp = 6 * k                       # espessura do contorno
    alt_e = W * 0.46                  # altura da espiga
    larg_p = W * 0.50                 # largura da pipoca
    cx = W / 2
    cy_p = W * 0.28                   # centro da pipoca (frente)
    passo = W * 0.125
    saida = ease_in((t - T_SAI) / 0.4)          # 0 -> 1 na saída

    def lugar(mask, cxx, cyy):
        L = Image.new("L", (W, W), 0)
        L.paste(mask, (int(cxx - mask.width / 2), int(cyy - mask.height / 2)))
        return L

    em = esp_mask(alt_e)
    # posição final de cada eco (1 = mais perto da frente)
    finais = {i: cy_p + W * 0.08 + i * passo for i in (1, 2, 3)}
    # entrada: eco 3 primeiro (camada de trás), depois 2 e 1, todos subindo de baixo durante o "tum"
    inicio = {3: 0.00, 2: 0.08, 1: 0.16}
    ecos = {}
    for i in (3, 2, 1):
        p = ease_out((t - inicio[i]) / 0.26)
        if p <= 0:
            continue
        y = finais[i] + (1 - p) * W * 0.55 + saida * W * 0.5
        ecos[i] = lugar(em, cx, y)

    # frente: espiga sólida (0,24 a 0,48) e depois a pipoca (do pim em diante)
    frente = None
    cor_frente = BRANCO
    if 0.24 <= t < T_PIM:
        p = ease_out((t - 0.24) / 0.18)
        aperto = 1 - 0.10 * ease_in((t - 0.40) / 0.08)       # encolhe um pouco antes de estourar
        m = esp_mask(alt_e * (0.6 + 0.4 * p) * aperto)
        frente = lugar(m, cx, cy_p + W * 0.06 + (1 - p) * passo)
    elif t >= T_PIM:
        e = pulo((t - T_PIM) / 0.30) * (1 - saida)
        # assentar de leve na gota invertida (0,78 a 0,98)
        e *= 1 + 0.03 * math.sin(cl((t - 0.78) / 0.2) * math.pi)
        if e > 0.02:
            m = sil_mask(larg_p * e)
            frente = lugar(m, cx, cy_p + (1 - e) * W * 0.05)

    pad = 5 * k
    oclusao = frente.filter(ImageFilter.MaxFilter(2 * pad + 1)) if frente is not None else Image.new("L", (W, W), 0)

    # ecos (de trás para a frente), cada um recortado pelo que está na frente dele
    for i in (3, 2, 1):
        if i not in ecos:
            continue
        cont = contorno_mask(ecos[i], esp)
        cont = ImageChops.subtract(cont, oclusao)
        for j in range(1, i):
            if j in ecos:
                cont = ImageChops.subtract(cont, ecos[j].filter(ImageFilter.MaxFilter(2 * (3 * k) + 1)))
        sombra = cont.filter(ImageFilter.MaxFilter(2 * (3 * k) + 1))
        c.alpha_composite(massa(sombra, PRETO))
        c.alpha_composite(massa(cont, VERM if i == 3 else BRANCO))

    # estouro no meio: anel de pontos em retícula e raios, do pim até ~0,8 s
    tb = (t - T_PIM) / 0.32
    if 0 <= tb <= 1:
        r = W * (0.12 + 0.34 * ease_out(tb))
        forca = 1 - tb ** 1.5
        yy, xx = np.mgrid[0:W, 0:W].astype(np.float32)
        dd = np.hypot(xx - cx, yy - cy_p) / r
        tinta = np.exp(-((dd - 0.85) / 0.22) ** 2) * forca
        cob = halftone(np.clip(tinta, 0, 1), W / 34)
        c.alpha_composite(massa(Image.fromarray((cob * 255).astype(np.uint8)), BRANCO))
        d = ImageDraw.Draw(c)
        for n in range(10):
            ang = n / 10 * 2 * math.pi + 0.3
            r0, r1 = r * 1.05, r * (1.30 + 0.2 * (n % 2))
            cor = VERM if n % 2 else BRANCO
            d.line([(cx + r0 * math.cos(ang), cy_p + r0 * math.sin(ang)),
                    (cx + r1 * math.cos(ang), cy_p + r1 * math.sin(ang))],
                   fill=cor + (int(255 * forca),), width=int(10 * k))

    if frente is not None:
        c.alpha_composite(massa(ImageChops.subtract(oclusao, frente), PRETO))
        c.alpha_composite(massa(frente, BRANCO))

    if saida > 0:
        c.putalpha(c.getchannel("A").point(lambda v: int(v * (1 - saida))))
    return c.resize((s, s), Image.LANCZOS)


def estatica(s=600):
    return quadro(1.5, s=s, k=3)


def render():
    tmp = "/tmp/anim_B_eco"
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    for i in range(int(FPS * DUR)):
        quadro(i / FPS).save(f"{tmp}/{i:04d}.png")
    base = os.path.join(SAIDA, "marca_animada_B_eco")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
                    "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "30", base + ".webm"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
                    "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", base + ".mov"], check=True)
    return tmp


def previa(tmp, short, extra_som=None):
    """Marca no canto superior direito de um short, com o áudio do short (que já traz o tum-pim no 0 s)."""
    out = os.path.join(MARCA, "previa_animada_B_eco.mp4")
    ent = ["-i", short, "-framerate", str(FPS), "-i", f"{tmp}/%04d.png"]
    filtro = "[1:v]scale=130:130[w];[0:v][w]overlay=W-w-24:120:eof_action=pass[v]"
    mapa = ["-map", "[v]", "-map", "0:a"]
    if extra_som:
        ent += ["-i", extra_som]
        filtro += ";[0:a][2:a]amix=inputs=2:normalize=0[a]"
        mapa = ["-map", "[v]", "-map", "[a]"]
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ent, "-filter_complex", filtro, *mapa, "-t", "6",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "22", "-c:a", "aac", out], check=True)
    return out


if __name__ == "__main__":
    if "estatica" in sys.argv:
        p = os.path.join(SAIDA, "marca_dagua_B_eco_v2_600.png")
        estatica().save(p, optimize=True)
        print(p, os.path.getsize(p) // 1024, "KB")
    if "teste" in sys.argv:
        ts = [0.05, 0.15, 0.3, 0.44, 0.52, 0.62, 0.9, 1.5, 2.2]
        fr = [quadro(t, s=300, k=2) for t in ts]
        f = Image.new("RGB", (300 * len(ts), 330), (60, 60, 64))
        d = ImageDraw.Draw(f)
        for n, (t, q) in enumerate(zip(ts, fr)):
            f.paste(q, (n * 300, 0), q)
            d.text((n * 300 + 10, 305), f"{t:.2f}s", fill=(255, 255, 255))
        f.save("/tmp/v/eco_teste.jpg")
    if "video" in sys.argv:
        tmp = render()
        print(previa(tmp, sys.argv[-1]))
