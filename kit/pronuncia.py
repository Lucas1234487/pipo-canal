"""Checagem de pronúncia por transcrição de volta (11/12, aprovado pelo Lucas).

Por quê: no ep007 o Gemini disse "nenhum problema" de pronúncia e o Lucas ouviu erros (G2, "Voz e pronúncia").
Como: transcreve cada fala gerada (WORK/aud/lN.wav, ou aud_pt/ com "pt") com o faster-whisper e compara com o texto do
roteiro. Palavra do roteiro que não volta na transcrição = risco de pronúncia (a voz trocou a fonética, engoliu ou
inventou). Inspirado no WhisperX da lista de animação do @nikolassfaria (reels de 11/12); usamos o faster-whisper, que
roda na CPU sem GPU.

Uso:
  python3 kit/pronuncia.py WORK            -> inglês: roteiro.json + aud/
  python3 kit/pronuncia.py WORK pt         -> português: roteiro_pt.json + aud_pt/
  [--modelo base.en|small|...]  (padrão: base.en no EN, small no PT)
Saída: WORK/pronuncia[_pt].json e um resumo. Código: 0 = sem risco, 1 = palavras suspeitas (o produtor reescreve a fala
ou troca a palavra; QA confere), 3 = faster-whisper não instalado (siga sem a checagem e anote no bilhete).
"""
import difflib, json, os, re, sys, unicodedata

NUMEROS = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven",
           "8": "eight", "9": "nine", "10": "ten"}


def normaliza(texto):
    t = unicodedata.normalize("NFKD", texto.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = t.replace("’", "'")
    palavras = re.findall(r"[a-z0-9']+", t)
    return [NUMEROS.get(p, p).strip("'") for p in palavras if p.strip("'")]


NUM_PALAVRAS = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
                   "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand "
                   "million billion first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth twentieth thirtieth hundredth and um dois tres quatro cinco seis sete oito nove dez cem mil".split())


def _numero(w):
    return w.isdigit() or w in NUM_PALAVRAS or bool(re.fullmatch(r"[0-9]+(st|nd|rd|th|s)?", w))


def _parecida(a, b):
    return difflib.SequenceMatcher(a=a, b=b).ratio() >= 0.6


def suspeitas(roteiro_txt, ouvido_txt):
    """Palavras do roteiro que não voltam na transcrição (lista de (palavra, ouvido_no_lugar)).
    Ignora números (por extenso x algarismo), palavra quase igual (grafia de nome, plural) e artigo curto."""
    a = [w for w in normaliza(roteiro_txt) if not _numero(w)]
    b = [w for w in normaliza(ouvido_txt) if not _numero(w)]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    out = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op not in ("replace", "delete"):
            continue
        ouvidas = b[j1:j2] if op == "replace" else []
        for k, w in enumerate(a[i1:i2]):
            par = ouvidas[k] if k < len(ouvidas) else ""
            if par and _parecida(w, par):
                continue
            if len(w) <= 2 and par:   # artigo curto trocado não é pronúncia
                continue
            out.append((w, " ".join(ouvidas)))
    return out


def le_audio(caminho):
    """WAV -> float32 mono 16 kHz (sem o PyAV do faster-whisper, que quebra com algumas versões). mp3: deixa o whisper abrir."""
    import wave
    import numpy as np
    if not caminho.lower().endswith(".wav"):
        import shutil, subprocess
        ff = shutil.which("ffmpeg")
        if not ff:
            try:
                import imageio_ffmpeg
                ff = imageio_ffmpeg.get_ffmpeg_exe()
            except ImportError:
                return caminho
        raw = subprocess.run([ff, "-v", "error", "-i", caminho, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                             capture_output=True).stdout
        return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32767.0
    with wave.open(caminho, "rb") as w:
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
        raw = w.readframes(n)
    tipo = {1: np.int8, 2: np.int16, 4: np.int32}[sw]
    x = np.frombuffer(raw, dtype=tipo).astype(np.float32) / float(np.iinfo(tipo).max)
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    if sr != 16000:
        t_novo = np.arange(0, len(x) / sr, 1 / 16000)
        x = np.interp(t_novo, np.arange(len(x)) / sr, x).astype(np.float32)
    return x


def main(argv):
    if not argv:
        print(__doc__); return 2
    work = argv[0]
    lang = "pt" if len(argv) > 1 and argv[1] == "pt" else "en"
    modelo = argv[argv.index("--modelo") + 1] if "--modelo" in argv else ("base.en" if lang == "en" else "small")
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.stderr.write("SEM FASTER-WHISPER: pip install faster-whisper (kit/setup.sh). Siga sem a checagem e anote.\n")
        return 3
    suf = "_pt" if lang == "pt" else ""
    r = json.load(open(os.path.join(work, f"roteiro{suf}.json"), encoding="utf-8"))
    linhas = [l if isinstance(l, str) else l.get("text", "") for l in r["lines"]]
    pasta_aud = os.path.join(work, f"aud{suf}")
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    rel, total = [], 0
    for i, txt in enumerate(linhas):
        wav = os.path.join(pasta_aud, f"l{i}.wav")
        if not os.path.exists(wav):
            wav = os.path.join(pasta_aud, f"l{i}.mp3")
        if not os.path.exists(wav):
            rel.append({"fala": i, "texto": txt, "erro": "sem áudio"}); continue
        segs, _ = m.transcribe(le_audio(wav), language=lang, beam_size=5, initial_prompt=None, vad_filter=False)
        ouvido = " ".join(s.text.strip() for s in segs)
        sus = suspeitas(txt, ouvido)
        total += len(sus)
        rel.append({"fala": i, "texto": txt, "ouvido": ouvido, "suspeitas": [{"palavra": w, "ouvido": o} for w, o in sus]})
        marca = "RISCO" if sus else "ok   "
        print(f"{marca} l{i}: {txt}")
        if sus:
            print(f"        ouvido: {ouvido}")
            print(f"        palavras: {', '.join(w + (' -> ' + o if o else ' (sumiu)') for w, o in sus)}")
    json.dump({"lang": lang, "modelo": modelo, "suspeitas": total, "falas": rel},
              open(os.path.join(work, f"pronuncia{suf}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"PRONÚNCIA ({lang}): {total} palavra(s) suspeita(s) em {len(linhas)} falas -> pronuncia{suf}.json")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
