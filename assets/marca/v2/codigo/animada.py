"""Versão animada da marca d'água (para queimar no canto dos vídeos).

4 s a 30 fps, 360x360 com fundo transparente: entrada de ~1,2 s (luz acende em retícula,
mira fecha, Pipo entra com um pulinho) e depois segura, com o REC piscando.
Saídas: WebM VP9 com alfa, MOV ProRes 4444 com alfa e uma prévia MP4 sobre um short.
"""
import math, os, shutil, subprocess, sys
from base import *
from marca_dagua import holofote, visor

FPS, DUR, S = 30, 4.0, 360
SAIDA = os.path.join(MARCA, "marca_dagua")


def ease_out(t):
    return 1 - (1 - min(max(t, 0), 1)) ** 3


def pulo(t):
    """0 -> 1.12 -> 1 (pop)."""
    t = min(max(t, 0), 1)
    if t < 0.6:
        return ease_out(t / 0.6) * 1.12
    return 1.12 - 0.12 * ease_out((t - 0.6) / 0.4)


def quadro(nome, i):
    t = i / FPS
    luz = ease_out(t / 0.7) * (0.85 + 0.15 * (1 if int(t * 12) % 5 else 0.4)) if t < 1.0 else 1.0
    pe = pulo((t - 0.35) / 0.6)
    rec = (t < 1.2) or (int((t - 1.2) * 2) % 2 == 0)
    if nome == "A_holofote":
        im = holofote(s=S, pipo_esc=0.80 * pe, luz=luz, rec=rec)
        fade = ease_out(t / 0.25)
    else:
        im = visor(s=S, pipo_esc=pe, luz=luz, cantos=ease_out((t - 0.2) / 0.6), rec=rec, texto=t > 0.9)
        fade = ease_out(t / 0.25)
    if fade < 1:
        im.putalpha(im.getchannel("A").point(lambda v: int(v * fade)))
    return im


def render(nome):
    tmp = f"/tmp/anim_{nome}"
    shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(tmp)
    for i in range(int(FPS * DUR)):
        quadro(nome, i).save(f"{tmp}/{i:04d}.png")
    base = os.path.join(SAIDA, f"marca_animada_{nome}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
                    "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "30", base + ".webm"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
                    "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", base + ".mov"], check=True)
    return tmp


def previa(nome, tmp, short):
    """Prévia: a marca no canto superior direito de um short 1080x1920 (fora da zona da interface)."""
    out = os.path.join(MARCA, f"previa_animada_{nome}.mp4")
    subprocess.run([
        "ffmpeg", "-y", "-loglevel", "error", "-ss", "0", "-t", str(DUR), "-i", short,
        "-framerate", str(FPS), "-i", f"{tmp}/%04d.png",
        "-filter_complex", "[1:v]scale=104:104[w];[0:v][w]overlay=W-w-30:150:shortest=1",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23", "-an", out], check=True)
    return out


if __name__ == "__main__":
    short = "/mnt/project-files/pipopop/domingo-20-12/2_peru_da_sono_12h13.mp4"
    for nome in sys.argv[1:] or ["C_visor", "A_holofote"]:
        tmp = render(nome)
        print(previa(nome, tmp, short))
