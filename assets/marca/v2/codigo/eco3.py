"""Marca d'água ECO, rodada 3 (22/12/2026, pedidos do Lucas às 13:11).

- O fundo é a Pipo antes de estourar: uma espiguinha de milho reconhecível (grãos, palha, fios, laço).
- Os ecos (espiguinha em traço) sobem de baixo no "tum", de trás para a frente.
- O estouro acontece no FIM do som: o arquivo assets/som/pipo_tum_pim.wav acaba em 990 ms
  (a gota invertida cresce de 780 a 985 ms e corta). O quadro do estouro é o 30 (1,000 s a 30 fps).
- Depois a Pipo pipoca fica na frente, e a marca some (fim em 2,5 s).

Camadas, de trás para a frente: eco 3 (vermelho) < eco 2 < eco 1 < espiguinha sólida | pipoca.
Cada eco é recortado pelo que está na frente dele: nada fica "um dentro do outro".
"""
import math, os, shutil, subprocess, sys
from base import *
from espiguinha import mascaras, linhas

AMARELO = hexrgb("#F2C230")   # pedido do Lucas (13:34): o tom amarelado no lugar do vermelho

SAIDA = os.path.join(MARCA, "marca_dagua")
os.makedirs(SAIDA, exist_ok=True)
FPS = 30
T_FIM_SOM = 0.990
T_POP = 1.0          # quadro 30
T_SAI = 1.85
DUR = 2.3


def cl(x):
    return min(max(x, 0.0), 1.0)


def ease_out(t):
    return 1 - (1 - cl(t)) ** 3


def ease_in(t):
    return cl(t) ** 3


def back_out(t, s=1.7):
    t = cl(t) - 1
    return t * t * ((s + 1) * t + s) + 1


def dil(m, r):
    return m.filter(ImageFilter.MaxFilter(2 * int(r) + 1)) if r >= 1 else m


def colar(W, m, cx, cy):
    L = Image.new("L", (W, W), 0)
    L.paste(m, (int(round(cx - m.width / 2)), int(round(cy - m.height / 2))))
    return L


def quadro(t, s=360, k=2, estatico=False):
    W = s * k
    c = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    cx, cy = W * 0.5, W * 0.37
    alt_e = W * 0.60
    passo = W * 0.09
    esp = max(2, int(4.0 * k))
    saida = ease_in((t - T_SAI) / 0.35)
    enc = 1 - 0.10 * saida
    pre = t < T_POP

    # ---------- ecos da espiguinha
    ecos = []   # (i, mascara_linhas, mascara_cheia_dilatada, opacidade)
    if pre and not estatico:
        s_, _, _ = mascaras(alt_e)
        s_ = s_.point(lambda v: 255 if v > 127 else 0)
        s_ = s_.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))   # fecha os buracos (sem "••")
        # um eco por batida: tum (0,00), pim (0,48), gota (0,58); cada um sobe de baixo e encaixa
        for i, (t0, dur) in enumerate(((0.00, 0.42), (0.40, 0.30), (0.56, 0.36)), start=1):
            u = (t - t0) / dur
            if not (0 <= u <= 1):
                continue
            e = ease_out(u)
            esc = 0.90 + 0.10 * e
            m = s_.resize((max(1, int(s_.width * esc)), max(1, int(s_.height * esc))), Image.LANCZOS)
            cheia = dil(m, esp)
            ln = ImageChops.subtract(cheia, m)
            off = (1 - e) * W * 0.40          # vem na diagonal, de baixo e de trás (canto inferior direito)
            a = (0.45 + 0.50 * e) * (1 - ease_in((u - 0.85) / 0.15))
            ox, oy = cx + off * 0.80, cy + off * 0.80
            ecos.append((i, colar(W, ln, ox, oy), colar(W, cheia, ox, oy), a))

    # ---------- frente
    frente_sil = frente_corpo = frente_laco = None
    pip = None
    if pre and not estatico:
        p = back_out((t - 0.20) / 0.26, 1.4)
        if p > 0:
            esc = 1.0
            dy = (1 - p) * W * 0.5
            # "pim" (0,48) e a gota (0,58): dois pulinhos
            for t0, amp in ((0.48, 0.045), (0.58, 0.025)):
                u = (t - t0) / 0.16
                if 0 <= u <= 1:
                    dy -= W * amp * math.sin(math.pi * u)
            # gota invertida (0,78 a 0,99): treme e incha, pronta para estourar
            u = cl((t - 0.80) / (T_FIM_SOM - 0.80))
            esc *= 1 + 0.16 * u ** 2
            dx = W * 0.016 * u * math.sin(t * 2 * math.pi * 24)
            s_, d_, l_ = mascaras(alt_e * esc)
            if u > 0:   # achata e alarga um pouco (antecipação)
                sx, sy = 1 + 0.10 * u ** 2, 1 - 0.06 * u ** 2
                s_, d_, l_ = [m.resize((int(m.width * sx), int(m.height * sy)), Image.LANCZOS) for m in (s_, d_, l_)]
            frente_sil = colar(W, s_, cx + dx, cy + dy)
            frente_corpo = colar(W, d_, cx + dx, cy + dy)
            frente_laco = colar(W, l_, cx + dx, cy + dy)
    else:
        u = (t - T_POP) / 0.30 if not estatico else 1.0
        tt = t - T_POP
        if estatico:
            e = 1.0
        elif tt < 0.08:
            e = 1.10 + 0.15 * ease_out(tt / 0.08)
        elif tt < 0.20:
            e = 1.25 - 0.25 * ease_out((tt - 0.08) / 0.12)
        else:
            e = 1.0
        e *= enc
        if e > 0.02:
            larg = W * 0.50 * e
            m = sil_mask(larg)
            pip = colar(W, m, cx, cy + W * 0.02)
            frente_sil = pip

    ocl = dil(frente_sil, 4 * k) if frente_sil is not None else Image.new("L", (W, W), 0)

    # ---------- desenha ecos de trás para a frente
    for idx, (i, ln, cheia, a) in enumerate(ecos):
        traco = ImageChops.subtract(ln, ocl)
        for (j, _, cheia_j, _) in ecos[idx + 1:]:
            traco = ImageChops.subtract(traco, cheia_j)
        sombra = dil(traco, 2 * k)
        if a < 1:
            traco = traco.point(lambda v: int(v * a))
            sombra = sombra.point(lambda v: int(v * a))
        c.alpha_composite(massa(sombra, PRETO))
        c.alpha_composite(massa(traco, AMARELO))

    # ---------- estouro: anel em retícula, raios e pipoquinhas voando
    tb = (t - T_POP) / 0.38
    if 0 <= tb <= 1 and not estatico:
        r = W * (0.16 + 0.20 * ease_out(tb))
        forca = 1 - tb ** 1.4
        anel = Image.new("L", (W, W), 0)
        da = ImageDraw.Draw(anel)
        for j, fr_ in enumerate((0.78, 0.92, 1.06, 1.20)):
            rr = r * fr_
            n = int(2 * math.pi * rr / (W * 0.045))
            raio = W * 0.016 * (1.25 - 0.28 * j) * (0.4 + 0.6 * forca)
            for q in range(n):
                ang = q / n * 2 * math.pi + j * 0.35
                x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
                da.ellipse([x - raio, y - raio, x + raio, y + raio], fill=255)
        anel = anel.point(lambda v: int(v * forca))
        c.alpha_composite(massa(dil(anel, k), PRETO))
        c.alpha_composite(massa(anel, BRANCO))
        d = ImageDraw.Draw(c)
        for n in range(12):
            ang = n / 12 * 2 * math.pi + 0.26
            r0, r1 = r * 1.05, min(W * 0.48, r * (1.28 + 0.18 * (n % 2)))
            d.line([(cx + r0 * math.cos(ang), cy + r0 * math.sin(ang)), (cx + r1 * math.cos(ang), cy + r1 * math.sin(ang))],
                   fill=(AMARELO if n % 2 else BRANCO) + (int(255 * forca),), width=int(5 * k))
        mini = sil_mask(W * 0.07)
        for n in range(0):
            ang = n / 6 * 2 * math.pi + 0.7
            rr = W * (0.12 + 0.40 * ease_out(tb))
            px, py = cx + rr * math.cos(ang), cy + rr * math.sin(ang) + W * 0.12 * tb * tb
            mm = colar(W, mini, px, py)
            if forca < 1:
                mm = mm.point(lambda v: int(v * forca))
            c.alpha_composite(massa(dil(mm, 2 * k), PRETO))
            c.alpha_composite(massa(mm, BRANCO))

    # ---------- frente por cima
    if frente_sil is not None:
        borda = ImageChops.subtract(ocl, frente_sil)
        if pip is None:
            c.alpha_composite(massa(borda, PRETO))
            c.alpha_composite(massa(frente_sil, PRETO))         # frestas pretas
            c.alpha_composite(massa(frente_corpo, BRANCO))
            c.alpha_composite(massa(frente_laco, AMARELO))
        else:
            c.alpha_composite(massa(borda, PRETO))
            c.alpha_composite(massa(pip, BRANCO))

    if saida > 0:
        c.putalpha(c.getchannel("A").point(lambda v: int(v * (1 - saida))))
    return c.resize((s, s), Image.LANCZOS)


def _estatica_antiga(s=600):
    """Studio: a pipoca na frente e as espiguinhas em traço atrás, descendo (o 'eco' parado)."""
    return quadro(1.6, s=s, k=2, estatico=True)


def render(tmp="/tmp/anim_eco3"):
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    for i in range(int(FPS * DUR)):
        quadro(i / FPS).save(f"{tmp}/{i:04d}.png")
    base = os.path.join(SAIDA, "marca_animada_eco")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
                    "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "30", base + ".webm"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
                    "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", base + ".mov"], check=True)
    return tmp


def previa(tmp, short, saida_nome="previa_animada_eco.mp4"):
    """No short, o tum-pim já toca no 0 s (kit/compose.py, R80), então a marca começa no 0 s também."""
    out = os.path.join(MARCA, saida_nome)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", short, "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
                    "-filter_complex", "[1:v]scale=140:140[w];[0:v][w]overlay=W-w-22:118:eof_action=pass[v]",
                    "-map", "[v]", "-map", "0:a", "-t", "5", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                    "-c:a", "aac", out], check=True)
    return out


def tira(ts, nome="/tmp/v/eco3.jpg", s=260):
    fr = [quadro(t, s=s) for t in ts]
    f = Image.new("RGB", (s * len(ts), s + 30), (58, 60, 70))
    d = ImageDraw.Draw(f)
    for n, (t, q) in enumerate(zip(ts, fr)):
        f.paste(q, (n * s, 0), q)
        d.text((n * s + 8, s + 8), f"{t:.2f}s", fill=(255, 255, 255))
    f.save(nome)



def estatica_studio(s=600, k=2):
    """Studio (lida a ~70 px): duas formas fortes. Atrás, a espiguinha (antes de estourar) em silhueta
    preta com contorno branco e o laço vermelho, inclinada; na frente, a Pipo pipoca branca com contorno preto."""
    W = s * k
    c = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    sm, dm, lm = mascaras(W * 0.86)
    ang = -20
    sm, dm, lm = [m.rotate(ang, resample=Image.BICUBIC, expand=True) for m in (sm, dm, lm)]
    ex, ey = W * 0.60, W * 0.42
    esp_s, esp_d, laco = colar(W, sm, ex, ey), colar(W, dm, ex, ey), colar(W, lm, ex, ey)
    smb = sm.point(lambda v: 255 if v > 127 else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))
    e_esp = max(3, int(W * 0.010))
    ecos = [colar(W, smb, ex + W * 0.075 * i, ey + W * 0.075 * i) for i in (1, 2)]
    tapa = dil(esp_s, int(W * 0.018))
    pip_pre = dil(colar(W, sil_mask(W * 0.50), W * 0.31, W * 0.60), int(W * 0.034))
    tapa = ImageChops.lighter(tapa, pip_pre)
    for i in (2, 1):
        e = ecos[i - 1]
        cont = ImageChops.subtract(dil(e, e_esp), e)
        cont = ImageChops.subtract(cont, tapa)
        if i == 2:
            cont = ImageChops.subtract(cont, dil(ecos[0], e_esp))
        c.alpha_composite(massa(dil(cont, int(W * 0.006)), PRETO))
        c.alpha_composite(massa(cont, AMARELO))
    c.alpha_composite(massa(dil(esp_s, int(W * 0.018)), PRETO))
    c.alpha_composite(massa(esp_s, PRETO))
    c.alpha_composite(massa(esp_d, BRANCO))
    c.alpha_composite(massa(laco, AMARELO))
    pip = colar(W, sil_mask(W * 0.50), W * 0.31, W * 0.60)
    ocl = dil(pip, int(W * 0.022))
    c.alpha_composite(massa(dil(ocl, int(W * 0.012)), PRETO))
    c.alpha_composite(massa(ocl, BRANCO))
    c.alpha_composite(massa(pip, PRETO))
    bb = c.getchannel("A").getbbox()
    c = c.crop(bb)
    q = int(max(c.size) * 1.03)
    out = Image.new("RGBA", (q, q), (0, 0, 0, 0))
    out.alpha_composite(c, ((q - c.width) // 2, (q - c.height) // 2))
    return out.resize((s, s), Image.LANCZOS)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "tira" in a:
        tira([0.05, 0.14, 0.3, 0.5, 0.85, 0.97, 1.0, 1.07, 1.2, 1.6, 2.05])
    if "estatica" in a:
        p = os.path.join(SAIDA, "marca_dagua_eco_studio_600.png")
        estatica_studio().save(p, optimize=True)
        print(p, os.path.getsize(p) // 1024, "KB")
    if "video" in a:
        print(previa(render(), a[-1]))
