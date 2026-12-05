"""Gerador de previa de estilo (reutilizavel pelos 18 estilos).

    import estilos.previa as P; P.gerar_previa("papel_recortado", "kit2d/testes/estilo_papel_recortado")
    python3 kit2d/estilos/previa.py <id> [pasta]

Grava na pasta: previa.jpg (1 quadro 720x1280: fundo + Pipo com acessorio + 1 objeto em primeiro plano), previa.mp4 (4 s, com a trilha
ambiente do estilo, os sons do estilo e uma VOZ DE TESTE para mostrar que a musica nao cobre a fala), audio_relatorio.json.
O estilo pode trazer PREVIA = {"lugar": "...", "objeto": {elemento do cenas.json}, "pipo": {campos extras}, "sfx": [["evento", t, vol]]}.
Devolve dict {"jpg", "mp4", "boxes", "audio"}. Nunca renderiza video inteiro.
"""
import json, os, shutil, subprocess, sys, tempfile, wave
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))
KIT2D = os.path.dirname(AQUI)
RAIZ = os.path.dirname(KIT2D)
for p in (KIT2D, os.path.join(RAIZ, "kit")):
    if p not in sys.path:
        sys.path.insert(0, p)
import numpy as np
from PIL import Image
import render2d as R
import estilos as ES
import audio_estilo as AE

SR, FPS = 48000, 30
FALA = [("Esse", 0.15, 0.30), ("é", 0.50, 0.12), ("o", 0.70, 0.12), ("estilo", 0.90, 0.45), ("da", 1.45, 0.14), ("Pipo", 1.65, 0.40),
        ("e", 2.15, 0.12), ("a", 2.35, 0.12), ("música", 2.55, 0.50), ("fica", 3.1, 0.30), ("baixinha.", 3.45, 0.45)]   # palavras da voz de teste (s)


def _timing(seg):
    return {"total": seg, "lines": [{"i": 0, "text": " ".join(w for w, _, _ in FALA), "start": FALA[0][1], "dur": seg,
                                     "words": [[w, s, d] for w, s, d in FALA]}]}


def voz_teste(n, seg):
    """Voz sintetica de teste (pulso glotal ~130 Hz com formantes de vogal e envelope silabico). Pico 0,8 como a voz real do compose."""
    v = np.zeros(n); tt = np.arange(n) / SR
    for w, s, d in FALA:
        i0, i1 = int(s * SR), min(n, int((s + d) * SR))
        t = tt[i0:i1] - s; f0 = 125 + 18 * np.sin(2 * np.pi * 2.2 * t + s)
        ph = 2 * np.pi * np.cumsum(f0) / SR
        y = sum(np.sin(k * ph) / k ** 0.8 * (1.4 if abs(k * 125 - 700) < 200 or abs(k * 125 - 1500) < 250 else 0.5) for k in range(1, 22))
        e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 0.7
        v[i0:i1] += y * e * (0.8 + 0.2 * np.sin(2 * np.pi * 5 * t))
    return v / (np.abs(v).max() + 1e-9) * 0.8


def _db(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)


def mixar(ev, mod, seg, destino):
    """Mesma cama do compose.py (audio_estilo.cama) + efeitos + voz de teste. Devolve o relatorio de niveis."""
    n = int(seg * SR)
    voz = voz_teste(n, seg)
    mus = AE.procedural(ev["music"]) if AE.eh_procedural(ev["music"]) else R_ler(ev["music"])
    cama = AE.cama(mus, voz, n, ev)
    out = cama + voz
    for nome, t, g in ev.get("sfx", []):
        x = AE.procedural(nome) if AE.eh_procedural(nome) else R_ler(nome)
        s = int(t * SR); e = min(n, s + len(x))
        if e > s:
            out[s:e] += x[:e - s] * g
    out = out / (np.abs(out).max() + 1e-9) * 0.9
    w = wave.open(destino, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()
    fala = np.abs(voz) > 0.02
    sem = ~np.convolve(fala, np.ones(int(0.3 * SR)), "same").astype(bool)
    return {"voz_db": round(_db(voz[fala]), 1), "musica_sob_voz_db": round(_db(cama[fala]), 1),
            "musica_sem_voz_db": round(_db(cama[sem]) if sem.any() else -99, 1),
            "musica_menos_voz_db": round(_db(cama[fala]) - _db(voz[fala]), 1),
            "ambiente": bool(ev.get("music_ambiente"))}


def R_ler(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(RAIZ, p) if not os.path.isabs(p) else p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.int16).astype(float) / 32768


def montar_cena(id, mod, lugar=None):
    prev = getattr(mod, "PREVIA", {})
    pipo = {"id": "pipo", "tipo": "pipo", "x": 0.42, "y": 0.50, "escala": 0.9}
    pipo.update(prev.get("pipo", {}))
    els = [pipo]
    if prev.get("objeto"):
        o = dict(prev["objeto"]); o.setdefault("id", "objeto"); o.setdefault("camada", "topo")   # topo = depois da frente do cenario (primeiro plano)
        els.append(o)
    cena = {"em": 0, "cenario": "chapado", "deriva": 0, "lugar": lugar or prev.get("lugar"), "elementos": els}
    cena.update(prev.get("cena", {}))
    return {"estilo": id, "paleta": "mostarda", "whoosh_nos_cortes": False, "cauda": 0.0, "sfx": prev.get("sfx", []), "cenas": [cena]}


def gerar_previa(id, pasta, segundos=4.0, quadro_jpg=2.4, com_video=True, lugar=None):
    mod = ES.carregar(id)
    if mod is None:
        raise SystemExit("previa: 'pipopop' nao tem modulo de estilo")
    pasta = os.path.abspath(pasta); os.makedirs(pasta, exist_ok=True)
    work = tempfile.mkdtemp(prefix=f"previa_{id}_")
    try:
        json.dump(montar_cena(id, mod, lugar), open(f"{work}/cenas.json", "w"), ensure_ascii=False)
        json.dump(_timing(segundos), open(f"{work}/timing.json", "w"), ensure_ascii=False)
        filme = R.Filme(work)
        N = int(segundos * FPS)
        fr_jpg = int(quadro_jpg * FPS) + 1
        os.makedirs(f"{work}/frames", exist_ok=True)
        frames = list(range(1, N + 1)) if com_video else [fr_jpg]
        with Pool(min(R.os.cpu_count() or 2, 8), R._init, (work,)) as p:
            res = dict(p.map(R._render, [(f, f"{work}/frames/f%04d.png") for f in frames]))
        Image.open(f"{work}/frames/f{fr_jpg:04d}.png").convert("RGB").resize((720, 1280), Image.LANCZOS).save(f"{pasta}/previa.jpg", quality=92)
        ev = R.eventos(filme)
        audio = None
        if com_video:
            audio = mixar(ev, mod, segundos, f"{work}/mix.wav")
            json.dump(audio, open(f"{pasta}/audio_relatorio.json", "w"), indent=1)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{work}/frames/f%04d.png", "-i", f"{work}/mix.wav",
                            "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                            "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", f"{pasta}/previa.mp4"], check=True)
        return {"jpg": f"{pasta}/previa.jpg", "mp4": f"{pasta}/previa.mp4" if com_video else None, "boxes": res.get(fr_jpg, {}), "audio": audio}
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    i = sys.argv[1]
    r = gerar_previa(i, sys.argv[2] if len(sys.argv) > 2 else f"{RAIZ}/kit2d/testes/estilo_{i}")
    print(json.dumps({k: v for k, v in r.items() if k != "boxes"}, ensure_ascii=False, indent=1))
