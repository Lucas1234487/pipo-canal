"""Teste da sombra de contato automática e do pernilongo (kit2d, ep020).
Uso (de /home/claude/pipo-canal):  python3 kit2d/testes/sombra_contato/teste_sombra.py
Renderiza 1 quadro de cenas.json COM sombra e o mesmo quadro com "sombra_contato": false, e confere por pixel:
  1. sob os pés de cada personagem apoiado (humano, Pipo, pernilongo pousado) a luminância cai >= 12 % com a sombra ligada;
  2. longe dos personagens o quadro é idêntico (a sombra não vaza);
  3. o elemento com "flutua" (humano no ar) NÃO ganha sombra;
  4. o pernilongo voando (pousado: false) NÃO ganha sombra e o pousado ganha.
Sai com código 0 se tudo passar. Grava a imagem de conferência em kit2d/testes/sombra_contato/quadro_sombra.png."""
import json, os, shutil, subprocess, sys, tempfile
import numpy as np
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(AQUI)))
W, H = 1080, 1920


def render(cfg, destino):
    d = tempfile.mkdtemp(prefix="sombra_")
    json.dump(cfg, open(f"{d}/cenas.json", "w"))
    shutil.copy(f"{AQUI}/timing.json", f"{d}/timing.json")
    subprocess.run([sys.executable, f"{RAIZ}/kit2d/render2d.py", d, "--quadros", "12"], check=True, capture_output=True, cwd=RAIZ)
    img = np.asarray(Image.open(f"{d}/prev/p0012.png").convert("L"), dtype=float)
    shutil.copy(f"{d}/prev/p0012.png", destino)
    shutil.rmtree(d)
    return img


def lum(img, cx, cy, rx=40, ry=8):
    return img[int(cy - ry):int(cy + ry), int(cx - rx):int(cx + rx)].mean()


def main():
    cfg = json.load(open(f"{AQUI}/cenas.json"))
    on = render(cfg, f"{AQUI}/quadro_sombra.png")
    off = render(dict(cfg, sombra_contato=False), f"{AQUI}/quadro_sem_sombra.png")
    ok = True

    def confere(nome, cond, det):
        nonlocal ok
        print(("OK   " if cond else "FALHA"), nome, det)
        ok &= bool(cond)

    # (x, y) = ponto logo abaixo da base de cada personagem, em pixels, calculado do cenas.json (escala e base local)
    # mede-se logo ABAIXO dos pés (y local = base + 18): os sapatos cobrem o centro da elipse
    alvos = {"humano": (0.25, 0.30, 0.55, 362, 0), "pipo": (0.75, 0.30, 0.55, 300, 0), "pernilongo_pousado": (0.50, 0.70, 0.9, 128, 0)}
    for nome, (x, y, esc, base, dxl) in alvos.items():
        px, py = x * W + dxl * esc, y * H + base * esc
        a, b = lum(on, px, py, 40, 3), lum(off, px, py, 40, 3)
        confere(f"sombra sob {nome}", a < b * 0.88, f"on={a:.1f} off={b:.1f} ({100 * (1 - a / b):.0f}% mais escuro)")
    # voando e "flutua": sem sombra
    for nome, (x, y, esc, base) in {"humano_flutua": (0.75, 0.62, 0.55, 338), "pernilongo_voando": (0.25, 0.62, 0.9, 128)}.items():
        px, py = x * W, y * H + base * esc
        a, b = lum(on, px, py), lum(off, px, py)
        confere(f"sem sombra em {nome}", abs(a - b) <= 1.0, f"on={a:.1f} off={b:.1f}")
    # longe de tudo o quadro não muda
    canto = np.abs(on[1500:1900, :] - off[1500:1900, :]).max()
    confere("canto inferior idêntico (a sombra não vaza)", canto <= 1.0, f"dif máx={canto:.1f}")
    print("PASSOU" if ok else "REPROVOU")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
