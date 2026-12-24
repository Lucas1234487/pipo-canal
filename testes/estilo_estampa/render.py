"""Uso: python3 render.py config_raio.json saida.mp4 [processos=2]"""
import json, os, subprocess, sys, time
from multiprocessing import Process
import som, som2

def fatia(cfg, a, b, arq):
    import cenas
    s = cenas.cria(cfg); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(cfg["fps"]), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-threads", "1", arq], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(s.quadro(i).tobytes())
    p.stdin.close(); assert p.wait() == 0

if __name__ == "__main__":
    t0 = time.time(); cfg = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]; P = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    W = "/tmp/estampa_" + os.path.basename(sys.argv[1])[:-5]; os.makedirs(W, exist_ok=True)
    cfg["legendas"] = (som2 if "som" in cfg else som).mixa(cfg, W, W + "/som.wav"); N = round(cfg["dur"] * cfg["fps"]); c = [N * i // P for i in range(P + 1)]; t1 = time.time()
    ps = [Process(target=fatia, args=(cfg, c[i], c[i + 1], f"{W}/p{i}.mp4")) for i in range(P)]; [p.start() for p in ps]; [p.join() for p in ps]; assert not any(p.exitcode for p in ps)
    open(W + "/l.txt", "w").write("".join(f"file '{W}/p{i}.mp4'\n" for i in range(P)))
    marca = os.path.join(som.RAIZ, "assets/marca/marca_animada_eco.webm")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", W + "/l.txt", "-c:v", "libvpx-vp9", "-i", marca, "-i", W + "/som.wav", "-filter_complex", "[1]scale=210:-1[m];[0][m]overlay=W-w-33:177:eof_action=pass,format=yuv420p[v]", "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "medium", "-b:v", "8200k", "-maxrate", "11000k", "-bufsize", "14000k", "-c:a", "aac", "-b:a", "192k", "-t", str(cfg["dur"]), "-movflags", "+faststart", out], check=True)
    print(f"som {t1 - t0:.0f} s, quadros {N} em {time.time() - t1:.0f} s, total {time.time() - t0:.0f} s")
