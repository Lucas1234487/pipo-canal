"""Faixa de áudio em inglês para o YouTube (pedido do Lucas, 05/12: "faixas em inglês a partir de hoje").
Vale para os vídeos que NASCERAM EM PT (até 07/12). De 08 a 19/12 o mestre foi EN e a faixa adicional era a PT:
kit/faixa_pt.py, que usa este mesmo código com os papéis trocados (main(W, "pt")).
19/12 (Lucas): o vídeo volta a nascer em português. Desde 20/12 esta faixa EN é OBRIGATÓRIA nos LONGOS (guardrails
checa_faixa_en_longo) e também nos shorts e cortes (19/12, 12:57: "vai para os shorts também, com certeza"; guardrails.checa
cobra faixa_en.mp3 no short). Inglês só como faixa de áudio, no longo e nos shorts; o vídeo nasce em PT.

Uso: python3 kit/faixa_en.py WORK        (saída 3 = alguma fala estoura a janela mesmo a 1,3x)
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
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_estilo as AE
import som_pipo as SP
import pronuncia as PR   # 22/12: termos que a voz errada (coelacanth, Latimeria chalumnae)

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
    return trim_off(a, thr, tail)[0]


def trim_off(a, thr=0.01, tail=0.1):
    """Corta silêncio do começo e do fim; devolve (áudio, segundos cortados do começo)."""
    idx = np.where(np.abs(a) > thr)[0]
    if not len(idx):
        return a, 0.0
    i0 = max(0, idx[0] - int(0.02 * SR))
    return a[i0:min(len(a), idx[-1] + int(tail * SR))], i0 / SR


async def tts(text, voice, rate, pitch, path):
    """Grava o mp3 e devolve as palavras [(palavra, início_s, duração_s)] (WordBoundary, para a legenda da versão no idioma)."""
    import edge_tts   # aqui dentro: os testes rodam sem edge-tts instalado
    kw = dict(rate=rate, pitch=pitch, proxy=os.environ.get("HTTPS_PROXY") or None)
    try:
        c = edge_tts.Communicate(text, voice, boundary="WordBoundary", **kw)
    except TypeError:   # edge-tts antigo, sem "boundary"
        c = edge_tts.Communicate(text, voice, **kw)
    buf, ws = b"", []
    async for ch in c.stream():
        if ch["type"] == "audio":
            buf += ch["data"]
        elif ch["type"] == "WordBoundary":
            ws.append((ch["text"], ch["offset"] / 1e7, ch["duration"] / 1e7))
    if not buf:
        raise RuntimeError("audio vazio")
    open(path, "wb").write(buf)
    return ws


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
    _sp = SP.momentos(E, E.get("formato", "9:16"))   # R80: o "tum, pim" também na faixa em inglês
    if _sp:
        _a = rd_cut(SP.ASSET)
        for _t in _sp:
            add(_a, _t, SP.GANHO)
    return out


def arquivos(E):
    ns = [E.get("music", "procedural:ambiente_leve")] + [s[0] for s in E.get("sfx", [])]
    if E.get("shot_whoosh", "whoosh.wav"):
        ns.append(E.get("shot_whoosh", "whoosh.wav"))
    return [x if isinstance(x, str) else x[0] for x in ns if not AE.eh_procedural(x)]   # procedurais nao sao arquivos


def _texto(l):
    return l if isinstance(l, str) else (l.get("text") or l.get("texto") or "")


def main(W, lang="en", teto=1.3):
    """Faixa no idioma `lang` sobre o vídeo do idioma mestre (timing.json).
    Grava WORK/faixa_<lang>.mp3 (faixa do YouTube) e, para a versão do vídeo nesse idioma (compose.py WORK <lang>),
    WORK/aud_<lang>/l<k>.wav + WORK/timing_<lang>.json (palavras já no tempo do vídeo, com a aceleração aplicada).
    Devolve o número de falas que estouram a janela mesmo a `teto`x."""
    sys.path.insert(0, KIT)
    import idioma
    T = json.load(open(f"{W}/timing.json", encoding="utf-8"))
    E = json.load(open(f"{W}/events.json", encoding="utf-8"))
    R = json.load(open(f"{W}/roteiro_{lang}.json", encoding="utf-8"))
    try:
        M = json.load(open(f"{W}/roteiro.json", encoding="utf-8"))
    except Exception:
        M = {}
    L = T["lines"]
    linhas = [_texto(x) for x in R["lines"]]
    assert len(linhas) == len(L), f"roteiro_{lang} tem {len(linhas)} falas, o mestre (timing.json) tem {len(L)}"
    voice = R.get("voz") or R.get("voice") or M.get(f"voz_{lang}") or idioma.VOZ_PADRAO.get(lang, "en-US-AndrewMultilingualNeural")
    pad = idioma.VOZES.get(lang, {}).get(voice, {})
    rate = R.get("rate") or M.get(f"rate_{lang}") or pad.get("rate", "+5%")
    pitch = R.get("pitch") or M.get(f"pitch_{lang}") or pad.get("pitch", "+0Hz")
    up = f"{W}/upload.mp4" if os.path.exists(f"{W}/upload.mp4") else None
    if up:
        dur_video = float(subprocess.run(["ffprobe", "-v", "0", "-show_entries", "format=duration", "-of", "csv=p=0", up],
                                         capture_output=True, text=True).stdout)
    else:   # versão PT feita antes do upload EN: duração dos quadros do events.json
        dur_video = E["N"] / FPS
    n = int(round(dur_video * SR))
    AD = f"{W}/aud_{lang}"
    os.makedirs(AD, exist_ok=True)
    vz, starts, rel, tl = [], [], [], []
    estoura = 0
    for k, (l, txt) in enumerate(zip(L, linhas)):
        mp3 = f"{AD}/l{k}.mp3"
        vl = (R.get("voz_linhas") or {}).get(str(k), {})      # voz propria por fala (ex.: grito da mae)
        ws = asyncio.run(tts(PR.falada(txt, lang), vl.get("voice", voice), vl.get("rate", rate), vl.get("pitch", pitch), mp3))
        a, off = trim_off(rd(mp3))
        fim = L[k + 1]["start"] if k + 1 < len(L) else T["total"]
        jan = max(0.4, fim - l["start"] - 0.06)
        d = len(a) / SR
        f = 1.0
        if d > jan:
            f = min(teto, d / jan)
            a = atempo(a, f)
        est = d / f > jan + 0.05
        estoura += est
        vz.append(a); starts.append(l["start"])
        wr(f"{AD}/l{k}.wav", a)
        tl.append(dict(i=k, text=txt, start=l["start"], dur=len(a) / SR,
                       words=[(w, round(l["start"] + max(0.0, o - off) / f, 3), round(du / f, 3)) for w, o, du in ws]))
        rel.append(f"{k}: {d:.2f}s janela {jan:.2f}s" + (f" acelerada {f:.2f}x" + (" (ESTOURA)" if est else "") if f > 1 else ""))
    json.dump(dict(lines=tl, total=T["total"], aud=AD, voz=voice, lang=lang, mestre="timing.json"),
              open(f"{W}/timing_{lang}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    v_l = voz(vz, starts, n)
    falta = [x for x in arquivos(E) if not os.path.exists(resolve(x))]
    if not falta or not up:
        modo = "refeito"
        out = fundo(E, v_l, n) + v_l
    else:
        modo = "residuo"
        mix = rd(up)[:n]
        mix = np.pad(mix, (0, n - len(mix)))
        mestre = [trim(rd(f"{W}/aud/l{l['i']}.wav"), thr=0.0) for l in L]
        v_m = voz(mestre, [l["start"] for l in L], n)
        # atraso do codificador: procura o deslocamento que melhor alinha a voz mestre conhecida com o mix
        best, lag = -1, 0
        for s in range(-3000, 3001, 8):
            c = np.dot(np.roll(v_m, s), mix)
            if c > best:
                best, lag = c, s
        v_m = np.roll(v_m, lag)
        g = np.dot(v_m, mix) / (np.dot(v_m, v_m) + 1e-9)
        out = (mix - g * v_m) / g + np.roll(v_l, lag)
    out = out / (np.abs(out).max() + 1e-9) * 0.9
    wr(f"{W}/faixa_{lang}.wav", out)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{W}/faixa_{lang}.wav", "-b:a", "192k", f"{W}/faixa_{lang}.mp3"], check=True)
    os.remove(f"{W}/faixa_{lang}.wav")
    print(f"faixa_{lang}.mp3: {dur_video:.2f}s, voz {voice}, fundo {modo}" + (f" (faltam {len(falta)} sons)" if falta else ""))
    print(f"timing_{lang}.json + {AD}/l*.wav (para `python3 kit/compose.py {W} {lang}`)")
    print("\n".join(rel))
    if estoura:
        print(f"ATENÇÃO: {estoura} fala(s) ESTOURA(M) a janela mesmo a {teto}x: encurte essas falas em roteiro_{lang}.json e rode de novo")
    return estoura


if __name__ == "__main__":
    sys.exit(3 if main(sys.argv[1], "en") else 0)
