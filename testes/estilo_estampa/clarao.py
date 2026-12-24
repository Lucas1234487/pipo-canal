"""Contagem aproximada de clarões (não é laudo). Tela em 9x16 blocos de luminância relativa; vira quando muda 10% ou mais com o lado escuro abaixo de 0,8.
Clarão = par de viradas opostas. Reprova se, em 1 s, 25% da tela ou mais passar de 3 clarões. Uso: python3 clarao.py video.mp4"""
import subprocess, sys
import cv2, numpy as np
r = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-vf", "scale=108:192", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
v = np.frombuffer(r, np.uint8).reshape(-1, 192, 108, 3); lin = ((np.arange(256) / 255.) ** 2.2).astype(np.float32)
v = np.array([cv2.resize(lin[f] @ np.float32([.2126, .7152, .0722]), (9, 16), interpolation=cv2.INTER_AREA) for f in v]); ev = np.zeros(v.shape, bool)
for y in range(16):
    for x in range(9):
        s = v[:, y, x]; ext, d = s[0], 0
        lo = hi = s[0]
        for i, c in enumerate(s):
            if d <= 0:
                lo = min(lo, c)
                if c - lo >= .1 and lo < .8: ev[i, y, x] = 1; d = 1; hi = c; continue
            if d >= 0:
                hi = max(hi, c)
                if hi - c >= .1 and c < .8: ev[i, y, x] = 1; d = -1; lo = c
n = np.cumsum(np.vstack([np.zeros((1, 16, 9)), ev]), 0); f = (n[30:] - n[:-30]) / 2
area = np.sort(f.reshape(len(f), -1), 1)[:, -36]; i = area.argmax()   # clarões por segundo no 25º percentil mais agitado
print(f"clarões por segundo em 25% da tela: máx {area[i]:.1f} (em {i / 30:.1f} s), típico {np.median(area):.1f}; tela com mais de 3: máx {(f > 3).mean((1, 2)).max():.0%}")
print(f"emenda do loop: {abs(v[0] - v[-1]).mean():.4f}, quadro a quadro {np.median(abs(np.diff(v, axis=0)).mean((1, 2))):.4f}")
