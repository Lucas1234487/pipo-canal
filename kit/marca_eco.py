#!/usr/bin/env python3
"""Marca d'água animada "Eco" (aprovada pelo Lucas em 22/12: "ficou legal").

A espiguinha da Pipo aparece atrás, os ecos sobem da camada de trás para a da frente a cada batida do "tum, pim",
ela estoura no FIM do som e a Pipo pipoca entra na frente; a marca some sozinha (o arquivo dura 2,3 s).
Só no comecinho de cada short (corte do longo e extra), alinhada com o som: começa no mesmo segundo em que o
tum-pim toca (WORK/som_pipo.json, "em"[0], que é 0 s em todo short). Canto superior direito, como na prévia
aprovada (140 px num vídeo de 720 de largura, 22 px da borda, 118 px do topo; escala com a resolução).

Ordem na produção: compose.py -> cena_final_v2.py --troca (cortes) -> marca_eco.py -> guardrails -> agendar.
Por último porque a troca da cena final refaz o upload.mp4 a partir do original.

  python3 kit/marca_eco.py PASTA      aplica no PASTA/upload.mp4 (guarda upload_sem_marca.mp4 e grava marca_eco.json)
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(os.path.dirname(AQUI), "assets", "marca", "marca_animada_eco.webm")
TETO = 3.55e6          # mesmo teto de tamanho do troca_no_upload (guardrails: 3,8 MB)


def _probe(arq, campo):
    return subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", campo,
                                    "-of", "csv=p=0", arq]).decode().strip().split(",")


def aplica(pasta):
    up = os.path.join(pasta, "upload.mp4")
    sem = os.path.join(pasta, "upload_sem_marca.mp4")
    sp = os.path.join(pasta, "som_pipo.json")
    em = 0.0
    if os.path.exists(sp):
        lst = json.load(open(sp)).get("em") or [0.0]
        em = float(lst[0])
    if os.path.exists(os.path.join(pasta, "marca_eco.json")) and os.path.exists(sem):
        src = sem                      # reaplicar parte do vídeo sem marca (nunca duas marcas)
    else:
        os.replace(up, sem); src = sem
    w, h = (int(x) for x in _probe(src, "stream=width,height"))
    tot = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]).decode().strip())
    lado = round(140 / 720 * w / 2) * 2
    x, y = round(w - lado - 22 / 720 * w), round(118 / 1280 * h)
    vb = int((TETO * 8 / tot) - 100e3)
    tmp = os.path.join(pasta, "_m.mp4")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "libvpx-vp9", "-itsoffset", f"{em:.3f}", "-i", ASSET,
           "-filter_complex", f"[1:v]scale={lado}:{lado}[m];[0:v][m]overlay={x}:{y}:eof_action=pass:format=auto[v]",
           "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "slow", "-b:v", str(vb), "-maxrate", str(int(vb * 1.35)),
           "-bufsize", str(int(vb * 2.4)), "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", tmp]
    subprocess.check_call(cmd)
    os.replace(tmp, up)
    info = {"em": em, "lado_px": lado, "x": x, "y": y, "asset": "assets/marca/marca_animada_eco.webm", "bytes": os.path.getsize(up)}
    json.dump(info, open(os.path.join(pasta, "marca_eco.json"), "w"))
    return info


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    print(aplica(sys.argv[1]))
