"""Faixa de áudio em inglês para o YouTube (pedido do Lucas, 05/12: "faixas em inglês a partir de hoje").

Uso: python3 kit/faixa_en.py WORK
Precisa de WORK/roteiro_en.json: {"voice": "en-US-AndrewMultilingualNeural", "rate": "+5%", "pitch": "+0Hz",
     "lines": ["fala 0 em inglês", "fala 1", ...]}  -> UMA fala EN para cada fala PT de timing.json, na mesma ordem.
     Localizado, não traduzido palavra por palavra (piada e referência que funcionem em inglês), mesmo fato e fonte.
Grava WORK/faixa_en.mp3 com a duração exata do vídeo: cada fala EN começa no mesmo instante da fala PT
(a animação continua sincronizada) e, se for maior que a janela, é acelerada até 1,3x.

Fundo (trilha, whoosh e efeitos):
- "refeito": se todos os arquivos do events.json existem, remixa igual ao compose.py, trocando só a voz;
- "residuo": senão (sons gerados numa pasta temporária que já sumiu), tira a voz PT do áudio do upload.mp4
  (a voz PT é conhecida: aud/l*.wav + timing.json) e põe a EN no lugar. Pode sobrar um eco fraco da voz PT.
Depois, no Studio: Idiomas > English > Áudio > Adicionar (receita em docs/sistema/specs/G5_publicacao.md).
"""
import certifi, os
if os.path.exists("/root/.ccr/ca-bundle.crt"):
    certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import asyncio, json, subprocess, sys, tempfile
import numpy as np
import edge_tts
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_estilo as AE

KIT = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(KIT)
SR, FPS = 48000, 30


def resolve(name):
    if os.path.isabs(name) or name.startswith("procedural:"):
        return name
    if name.startswith("assets/"):
        p = os.path.join(REPO, name)
        return p if os.path.exists(p) else p.replace("%20", " ")
    return os.path.join(KIT, "sfx", name)


def rd(p):
    if p.startswith("procedural:"):
        return AE.procedural(p)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise RuntimeError("audio ilegivel: %s %s" % (p, r.stderr[-200:]))
    return np.frombuffer(r.stdout, np.int16).astype(float) / 32768


def rd_cut(spec):
    if isinstance(spec, str):
        return rd(resolve(spec))
    name, a, d = spec[0], spec[1], spec[2]
    fd = spec[3] if len(spec) > 3 else 0.05
    x = rd(resolve(name))[int(a * SR):int((a + d) * SR)].copy()
    n = max(1, int(fd * SR))
    if len(x) > 2 * n:
        x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x


def trim(a, thr=0.01, tail=0.1):
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a
    return a[max(0, idx[0] - int(0.02 * SR)):min(len(a), idx[-1] + int(tail * SR))]


async def tts(text, voice, rate, pitch, path):
    c = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch, proxy=os.environ.get("HTTPS_PROXY") or None)
    await c.save(path)


def atempo(a, f):
    with tempfile.TemporaryDirectory() as d:
        i, o = f"{d}/i.wav", f"{d}/o.wav"
        wr(i, a)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", i, "-filter:a", f"atempo={f:.4f}", o], check=True)
        return rd(o)


def wr(p, a):
    import wave
    w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()


def voz(lines, starts, n):
    v = np.zeros(n)
    for a, t in zip(lines, starts):
        a = a / (np.abs(a).max() + 1e-9) * 0.8
        s = int(t * SR); e = min(n, s + len(a))
        v[s:e] += a[:e - s]
    return v


def fundo(E, voice, n):
    """Mesmo mix do compose.py, sem a voz (trilha com ducking + whoosh + sfx)."""
    out = np.zeros(n)
    f2t = lambda fr: (fr - 1) / FPS
    def add(a, t, g=1.0):
        s = max(0, int(t * SR)); e = min(n, s + len(a))
        if e > s:
            out[s:e] += a[:e - s] * g
    mus = rd_cut(E.get("music", "procedural:ambiente_leve"))
    out += AE.cama(mus, voice, n, E)
    pop_t = f2t(E["f_pop"]) if E.get("f_pop") else -9
    SW = E.get("shot_whoosh", "whoosh.wav")
    if SW:
        sw = rd_cut(SW)
        for fr in E["shots"][1:]:
            if abs(f2t(fr) - pop_t) > 0.2:
                add(sw, f2t(fr) - 0.12, E.get("shot_whoosh_gain", 0.25))
    for name, t, g in E.get("sfx", []):
        add(rd_cut(name), t, g)
    return out


def arquivos(E):
    ns = [E.get("music", "procedural:ambiente_leve")] + [s[0] for s in E.get("sfx", [])]
    if E.get("shot_whoosh", "whoosh.wav"):
        ns.append(E.get("shot_whoosh", "whoosh.wav"))
    return [x if isinstance(x, str) else x[0] for x in ns if not AE.eh_procedural(x)]   # procedurais nao sao arquivos


def main(W):
    T = json.load(open(f"{W}/timing.json"))
    E = json.load(open(f"{W}/events.json"))
    R = json.load(open(f"{W}/roteiro_en.json"))
    L = T["lines"]
    assert len(R["lines"]) == len(L), f"roteiro_en tem {len(R['lines'])} falas, o PT tem {len(L)}"
    dur_video = float(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0",
                                      f"{W}/upload.mp4"], capture_output=True, text=True).stdout)
    n = int(round(dur_video * SR))
    os.makedirs(f"{W}/aud_en", exist_ok=True)
    en, starts, rel = [], [], []
    for k, (l, txt) in enumerate(zip(L, R["lines"])):
        mp3 = f"{W}/aud_en/l{k}.mp3"
        vl = (R.get("voz_linhas") or {}).get(str(k), {})      # voz propria por fala (ex.: grito da mae)
        asyncio.run(tts(txt, vl.get("voice", R.get("voice", "en-US-AndrewMultilingualNeural")), vl.get("rate", R.get("rate", "+5%")), vl.get("pitch", R.get("pitch", "+0Hz")), mp3))
        a = trim(rd(mp3))
        fim = L[k + 1]["start"] if k + 1 < len(L) else T["total"]
        jan = max(0.4, fim - l["start"] - 0.06)
        d = len(a) / SR
        f = 1.0
        if d > jan:
            f = min(1.3, d / jan)
            a = atempo(a, f)
        en.append(a); starts.append(l["start"])
        rel.append(f"{k}: {d:.2f}s janela {jan:.2f}s" + (f" acelerada {f:.2f}x" + (" (ESTOURA)" if d / f > jan + 0.05 else "") if f > 1 else ""))
    v_en = voz(en, starts, n)
    falta = [x for x in arquivos(E) if not os.path.exists(resolve(x))]
    if not falta:
        modo = "refeito"
        out = fundo(E, v_en, n) + v_en
    else:
        modo = "residuo"
        mix = rd(f"{W}/upload.mp4")[:n]
        mix = np.pad(mix, (0, n - len(mix)))
        pt = [trim(rd(f"{W}/aud/l{l['i']}.wav"), thr=0.0) for l in L]
        v_pt = voz(pt, [l["start"] for l in L], n)
        # atraso do codificador: procura o deslocamento que melhor alinha a voz PT conhecida com o mix
        best, lag = -1, 0
        for s in range(-3000, 3001, 8):
            c = np.dot(np.roll(v_pt, s), mix)
            if c > best:
                best, lag = c, s
        v_pt = np.roll(v_pt, lag)
        g = np.dot(v_pt, mix) / (np.dot(v_pt, v_pt) + 1e-9)
        out = (mix - g * v_pt) / g + np.roll(v_en, lag)
    out = out / (np.abs(out).max() + 1e-9) * 0.9
    wr(f"{W}/faixa_en.wav", out)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/faixa_en.wav", "-b:a", "192k", f"{W}/faixa_en.mp3"], check=True)
    os.remove(f"{W}/faixa_en.wav")
    print(f"faixa_en.mp3: {dur_video:.2f}s, fundo {modo}" + (f" (faltam {len(falta)} sons)" if falta else ""))
    print("\n".join(rel))


if __name__ == "__main__":
    main(sys.argv[1])
