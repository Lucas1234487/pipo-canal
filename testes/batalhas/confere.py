"""Confere o vídeo pronto: folha de quadros, clarões, volume e transcrição. Uso: python3 confere.py video.mp4 pasta"""
import os, subprocess, sys
v, p = sys.argv[1:3]; os.makedirs(p, exist_ok=True); n = os.path.basename(v)[:-4]
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-vf", "fps=2,scale=216:-1,tile=10x5", "-frames:v", "1", f"{p}/{n}.jpg"], check=True)
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,duration:format=size", "-of", "default=nw=1", v], capture_output=True, text=True).stdout)
print("\n".join(subprocess.run(["ffmpeg", "-hide_banner", "-i", v, "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"], capture_output=True, text=True).stderr.splitlines()[-14:]))
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "estilo_estampa", "clarao.py"), v])
