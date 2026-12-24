"""Uso: python3 render.py config.json saida.mp4            render completo (1 processo)
      python3 render.py config.json folha.jpg 0.5 1 2.3    só os quadros desses segundos, em folha"""
import json, os, subprocess, sys, time, importlib
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [AQUI, os.path.join(AQUI, "..", "estilo_estampa")]
import cv2, numpy as np
import som, som2

if __name__ == "__main__":
    t0 = time.time(); arq, out = sys.argv[1:3]; cfg = json.load(open(arq, encoding="utf-8")); W = "/tmp/batalha_" + os.path.basename(arq)[:-5]; os.makedirs(W, exist_ok=True); mod, cla = cfg["cena"].split(".")
    if out.endswith(".jpg"):
        l = W + "/legendas.json"; cfg["legendas"] = json.load(open(l)) if os.path.exists(l) else []; s = getattr(importlib.import_module(mod), cla)(cfg); ts = [float(x) for x in sys.argv[3:]]; t1 = time.time(); F = [cv2.resize(s.quadro(round(t * cfg["fps"])), None, fx=(k := .5 if len(ts) < 5 else .25), fy=k, interpolation=cv2.INTER_AREA) for t in ts]; n = 4 if len(ts) < 5 else 8; F += [np.zeros_like(F[0])] * (-len(F) % min(n, len(F)))
        cv2.imwrite(out, np.vstack([np.hstack(F[i:i + n]) for i in range(0, len(F), n)])[..., ::-1]); print(f"{(time.time() - t1) / len(ts):.2f} s por quadro"); sys.exit()
    cfg["legendas"] = som2.mixa(cfg, W, W + "/som.wav"); json.dump(cfg["legendas"], open(W + "/legendas.json", "w"), ensure_ascii=False)
    if out.endswith(".wav"): os.replace(W + "/som.wav", out); sys.exit()
    s = getattr(importlib.import_module(mod), cla)(cfg); N = round(cfg["dur"] * cfg["fps"]); marca = os.path.join(som.RAIZ, "assets/marca/marca_animada_eco.webm")
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(cfg["fps"]), "-i", "-", "-c:v", "libvpx-vp9", "-i", marca, "-i", W + "/som.wav", "-filter_complex", "[1]scale=210:-1[m];[0][m]overlay=W-w-33:177:eof_action=pass,format=yuv420p[v]", "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "fast", "-b:v", "8200k", "-maxrate", "11000k", "-bufsize", "14000k", "-threads", "1", "-c:a", "aac", "-b:a", "192k", "-t", str(cfg["dur"]), "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(s.quadro(i).tobytes())
    p.stdin.close(); assert p.wait() == 0; print(f"{N} quadros, total {time.time() - t0:.0f} s")
