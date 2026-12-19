"""Narracao com tempos por palavra.
Uso: python3 tts.py WORK [lang]   -> le WORK/roteiro.json (ou roteiro_<lang>.json), grava WORK/aud*/ e WORK/timing*.json
Virada para o ingles (07/12): o roteiro.json e o MESTRE em ingles e traz "voz" (narrador en-US) e "voz_pt" (pt-BR),
escolhidas pelo roteirista na lista de kit/idioma.py VOZES (a mais adequada ao tema). A Pipo nao fala.
  python3 tts.py WORK        -> voz = roteiro.json "voz" (ou "voice"); rate/pitch do roteiro ou o padrao da voz
  python3 tts.py WORK pt     -> le roteiro_pt.json (lines = textos ou {"text"}), voz = roteiro_pt "voz"/"voice" ou roteiro.json "voz_pt";
                                "align_to_master": true alinha cada fala ao inicio da fala mestre (timing.json)
  A faixa PT do YouTube e a voz da versao PT saem do kit/faixa_pt.py (encaixa na janela da fala EN, ate 1,3x).
roteiro.json: {"voice": "pt-BR-ThalitaMultilingualNeural", "rate": "+6%", "pitch": "+2Hz", "lead": 0.45,
               "lines": [{"text": "...", "pause": 0.35}, ...]}
               "trim": true corta o silencio do fim de cada frase (recomendado; "trim_tail" = folga em s, padrao 0.12)
Vozes: leve PT = pt-BR-ThalitaMultilingualNeural (+6%,+2Hz) | serio PT = pt-BR-AntonioNeural (+4%,-2Hz)
       alternativas a testar: en-US-AndrewMultilingualNeural / en-US-BrianMultilingualNeural falando PT
       EN leve = en-US-EmmaMultilingualNeural (+10%,+3Hz) | EN serio = en-US-AndrewMultilingualNeural (+5%,-2Hz)

Provedor de voz (19/12, aprovado pelo Lucas: "com esse cocoro pode fazer, mas tem que ser gratuito"):
  PIPO_TTS=auto (padrao): edge-tts primeiro (19/12 13:03: o Lucas prefere as vozes do edge) e, se ele falhar,
  Kokoro-82M (Apache 2.0, roda na CPU). Misturar vozes pode: "tts": "kokoro" no roteiro escolhe o Kokoro no video.
  Todas as vozes saem VELOCIDADE_EXTRA pontos mais rapidas (19/12: "um pouquinho mais rapida"), salvo "sem_acelerar".
  O texto falado passa por kit/pronuncia.py (nomes estrangeiros lidos certo em portugues).
  PIPO_TTS=kokoro: so Kokoro (falha se nao der).   PIPO_TTS=edge: so edge-tts, igual a antes de 19/12.
  Tambem vale o arquivo ~/.pipo/tts.json {"provedor": "auto|kokoro|edge", "voz_pt": "pm_alex", "voz_en": "am_michael"}
  e, no roteiro, "tts": "edge|kokoro" e "voz_kokoro": "pf_dora". A variavel de ambiente vence o arquivo; o roteiro vence os dois.
  Pesos do Kokoro: PIPO_KOKORO_DIR (padrao ~/.pipo/kokoro) com kokoro-v1.0.onnx e voices-v1.0.bin (kit/setup.sh baixa).
  Sem eles, tenta o pacote kokoro (PyTorch, pesos do Hugging Face hexgrad/Kokoro-82M).
  Voz do Kokoro sem "voz_kokoro": mapeada da voz do edge (masculina -> pm_alex/am_michael, feminina -> pf_dora/af_heart).
  O Kokoro em ONNX nao devolve tempo por palavra: os tempos sao estimados pelo tamanho de cada palavra dentro da frase
  (timing.json ganha "tts" e "tempos": "estimado"). A troca de provedor vale para o video inteiro, nunca no meio.
"""
import asyncio, json, os, re, subprocess, sys, time, wave

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import idioma  # noqa: E402
import pronuncia  # noqa: E402

KOKORO_SR = 24000
KOKORO_ARQS = ("kokoro-v1.0.onnx", "voices-v1.0.bin")
# Mapa voz do edge -> voz do Kokoro. pm_santa ficou de fora: e a voz "Papai Noel" do Kokoro (igual a am_santa em ingles).
KOKORO_FEMININAS = ("Thalita", "Francisca", "Emma", "Ava", "Ana", "Jenny", "Aria")
KOKORO_PADRAO = {"pt": {"m": "pm_alex", "f": "pf_dora"}, "en": {"m": "am_michael", "f": "af_heart"}}
KOKORO_LANG = {"pt": "pt-br", "en": "en-us"}


# ---------- configuracao ----------

def config(roteiro=None):
    """Provedor e vozes: roteiro > PIPO_TTS > ~/.pipo/tts.json > auto."""
    cfg = {"provedor": "auto"}
    f = os.path.expanduser("~/.pipo/tts.json")
    if os.path.exists(f):
        try:
            cfg.update(json.load(open(f, encoding="utf-8")))
        except Exception as e:
            print("AVISO: ~/.pipo/tts.json ilegivel:", e)
    if os.environ.get("PIPO_TTS"):
        cfg["provedor"] = os.environ["PIPO_TTS"]
    if roteiro and roteiro.get("tts"):
        cfg["provedor"] = roteiro["tts"]
    cfg["provedor"] = str(cfg["provedor"]).strip().lower()
    if cfg["provedor"] not in ("auto", "kokoro", "edge"):
        print("AVISO: provedor de TTS desconhecido:", cfg["provedor"], "-> auto")
        cfg["provedor"] = "auto"
    return cfg


def voz_kokoro(voz_edge, lg, roteiro=None, cfg=None):
    """Escolhe a voz do Kokoro: roteiro "voz_kokoro" > config "voz_<lg>" > mapa pelo genero da voz do edge."""
    if roteiro and roteiro.get("voz_kokoro"):
        return roteiro["voz_kokoro"]
    if cfg and cfg.get(f"voz_{lg}"):
        return cfg[f"voz_{lg}"]
    gen = "f" if any(n in (voz_edge or "") for n in KOKORO_FEMININAS) else "m"
    return KOKORO_PADRAO.get(lg, KOKORO_PADRAO["en"])[gen]


VELOCIDADE_EXTRA = 8   # pontos percentuais somados ao rate de toda voz (19/12, 13:03)


def acelera(rate, extra=VELOCIDADE_EXTRA):
    """'+6%' -> '+14%' (soma o extra ao rate do edge)."""
    m = re.match(r"\s*([+-]?\d+(?:\.\d+)?)\s*%", str(rate or ""))
    v = (float(m.group(1)) if m else 0.0) + extra
    return f"{'+' if v >= 0 else ''}{int(round(v))}%"


def rate_para_speed(rate):
    """'+6%' do edge -> 1.06 do Kokoro (limitado a 0,5 a 2,0)."""
    m = re.match(r"\s*([+-]?\d+(?:\.\d+)?)\s*%", str(rate or ""))
    v = 1.0 + (float(m.group(1)) / 100 if m else 0.0)
    return max(0.5, min(2.0, v))


# ---------- tempos por palavra ----------

def apara(audio, sr, limiar=0.01, folga=0.03):
    """Tira o silencio do comeco e do fim (lista/array de floats). Devolve o trecho com uma folga pequena."""
    n = len(audio)
    if not n:
        return audio
    pico = max(abs(float(x)) for x in audio) or 1.0
    lim = limiar * pico
    ini = next((i for i in range(n) if abs(float(audio[i])) > lim), 0)
    fim = next((i for i in range(n - 1, -1, -1) if abs(float(audio[i])) > lim), n - 1)
    f = int(folga * sr)
    return audio[max(0, ini - f):min(n, fim + 1 + f)]


def estima_palavras(texto, dur, lead=0.03, cauda=0.03):
    """Distribui as palavras na duracao da frase pelo numero de letras; pontuacao no fim da palavra conta como pausa.
    Devolve [(palavra, inicio, duracao)], no mesmo formato do WordBoundary do edge-tts."""
    pals = texto.split()
    if not pals or dur <= 0:
        return []
    pesos, pausas = [], []
    for p in pals:
        letras = len(re.sub(r"[^\w]", "", p)) or 1
        dig = len(re.sub(r"\D", "", p))
        if dig:                                         # "25" se fala "vinte e cinco": numero pesa mais que as letras
            letras += 5 * dig
        pesos.append(letras + 1.0)                      # +1: ataque de cada palavra
        pausas.append(2.5 if re.search(r"[.!?…]$", p) else 1.2 if re.search(r"[,;:]$", p) else 0.0)
    pausas[-1] = 0.0
    util = max(dur - lead - cauda, dur * 0.5)
    unid = util / (sum(pesos) + sum(pausas))
    out, t = [], lead
    for p, w, pa in zip(pals, pesos, pausas):
        d = w * unid
        out.append((p, round(t, 3), round(d, 3)))
        t += d + pa * unid
    return out


# ---------- provedores ----------

class Kokoro:
    """Kokoro-82M. Primeiro o ONNX (kokoro_onnx + pesos em PIPO_KOKORO_DIR); senao o pacote kokoro (PyTorch)."""

    def __init__(self, lg):
        self.lg = lg
        self.lang = KOKORO_LANG.get(lg, "en-us")
        d = os.path.expanduser(os.environ.get("PIPO_KOKORO_DIR", "~/.pipo/kokoro"))
        arqs = [os.path.join(d, a) for a in KOKORO_ARQS]
        erros = []
        self.onnx = self.pipe = None
        if all(os.path.exists(a) for a in arqs):
            try:
                from kokoro_onnx import Kokoro as _K
                self.onnx = _K(*arqs)
                self.motor = "kokoro-onnx"
                return
            except Exception as e:
                erros.append(f"kokoro_onnx: {e}")
        else:
            erros.append(f"pesos ONNX ausentes em {d}")
        try:
            from kokoro import KPipeline
            self.pipe = KPipeline(lang_code={"pt": "p", "en": "a"}.get(lg, "a"), repo_id="hexgrad/Kokoro-82M")
            self.motor = "kokoro-torch"
        except Exception as e:
            erros.append(f"kokoro (torch): {e}")
            raise RuntimeError("Kokoro indisponivel: " + " | ".join(erros))

    def fala(self, texto, voz, speed):
        """Devolve (amostras float, taxa, palavras ou None)."""
        if self.onnx is not None:
            a, sr = self.onnx.create(texto, voice=voz, speed=speed, lang=self.lang)
            return a, sr, None
        partes, pals, t = [], [], 0.0
        for r in self.pipe(texto, voice=voz, speed=speed):
            a = r.audio.numpy() if hasattr(r.audio, "numpy") else r.audio
            for tk in (getattr(r, "tokens", None) or []):
                if getattr(tk, "start_ts", None) is not None and getattr(tk, "end_ts", None) is not None and tk.text.strip():
                    pals.append((tk.text, round(t + tk.start_ts, 3), round(tk.end_ts - tk.start_ts, 3)))
            partes.extend(list(a)); t += len(a) / KOKORO_SR
        return partes, KOKORO_SR, (pals or None)


def grava_wav(caminho, amostras, sr):
    """Float [-1, 1] -> WAV 16 bits mono, so com a biblioteca padrao."""
    import array
    a = array.array("h", (int(max(-1.0, min(1.0, float(x))) * 32767) for x in amostras))
    with wave.open(caminho, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(a.tobytes())


def dur_wav(caminho):
    with wave.open(caminho, "rb") as w:   # 11/12: igual ao ffprobe, roda tambem no PC sem ffprobe
        return w.getnframes() / float(w.getframerate())


def para_48k(origem, destino, extra=()):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", origem, "-ar", "48000", "-ac", "1"] + list(extra) + [destino], check=True)


def linhas_kokoro(R, AD, voz, speed, lg, motor=None):
    """Gera AD/l{i}.wav (48 kHz) para cada fala. Devolve ([(dur, palavras)], tempos estimados?)."""
    k = motor or Kokoro(lg)
    out = []; estimado = False
    for i, ln in enumerate(R["lines"]):
        a, sr, ws = k.fala(ln.get("fala") or pronuncia.falada(ln["text"], lg), voz, speed)
        if ws is not None:
            ws = pronuncia.volta_palavras(ws, ln["text"])
        if ws is None:
            a = apara(list(a), sr)
            if not len(a):
                raise RuntimeError(f"audio vazio na fala {i}")
            ws = estima_palavras(ln["text"], len(a) / sr); estimado = True
        if not len(a):
            raise RuntimeError(f"audio vazio na fala {i}")
        bruto = f"{AD}/l{i}_k.wav"
        grava_wav(bruto, a, sr)
        para_48k(bruto, f"{AD}/l{i}.wav")
        os.remove(bruto)
        out.append((dur_wav(f"{AD}/l{i}.wav"), ws))
    return out, estimado


async def _edge_um(AD, i, t, voz, rate, pitch):
    import certifi
    if os.path.exists("/root/.ccr/ca-bundle.crt"):
        certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
    import edge_tts
    c = edge_tts.Communicate(t, voz, rate=rate, pitch=pitch, boundary="WordBoundary",
                             proxy=os.environ.get("HTTPS_PROXY") or None)  # nuvem: so sai pelo proxy (07/12)
    ws = []; buf = b""
    async for ch in c.stream():
        if ch["type"] == "audio":
            buf += ch["data"]
        elif ch["type"] == "WordBoundary":
            ws.append((ch["text"], ch["offset"] / 1e7, ch["duration"] / 1e7))
    if not buf:
        raise RuntimeError("audio vazio")
    open(f"{AD}/l{i}.mp3", "wb").write(buf)
    return ws


def linhas_edge(R, AD, voz, rate, pitch, lg="pt"):
    """O caminho de antes de 19/12 (edge-tts), com 4 tentativas por fala."""
    out = []
    for i, ln in enumerate(R["lines"]):
        for k in range(4):
            try:
                ws = asyncio.run(_edge_um(AD, i, ln.get("fala") or pronuncia.falada(ln["text"], lg), voz, rate, pitch))
                ws = pronuncia.volta_palavras(ws, ln["text"]); break
            except Exception as e:
                print("retry", i, e); time.sleep(2 + 3 * k)
        else:
            raise SystemExit("TTS falhou")
        cut = []
        if R.get("trim") and ws:   # corta o silencio que o edge-tts deixa no fim de cada frase
            fim = ws[-1][1] + ws[-1][2] + R.get("trim_tail", 0.12)
            cut = ["-t", f"{fim:.3f}", "-af", "afade=t=out:st=%.3f:d=0.06" % (fim - 0.06)]
        para_48k(f"{AD}/l{i}.mp3", f"{AD}/l{i}.wav", cut)
        out.append((dur_wav(f"{AD}/l{i}.wav"), ws))
    return out


# ---------- montagem ----------

def monta_timing(R, falas, ref=None):
    """[(dur, palavras)] -> dict do timing.json (mesmo formato de antes)."""
    out = []; t0 = R.get("lead", 0.45)
    for i, (ln, (d, ws)) in enumerate(zip(R["lines"], falas)):
        if ref and i < len(ref):
            t0 = max(t0, ref[i]["start"])
        out.append(dict(i=i, text=ln["text"], start=t0, dur=d, words=[(w, t0 + o, du) for w, o, du in ws]))
        t0 += d + ln.get("pause", 0.3)
    return out, t0


def narra(WORK, lang="", motor_kokoro=None):
    suf = "_" + lang if lang else ""
    R = json.load(open(f"{WORK}/roteiro{suf}.json", encoding="utf-8"))
    R["lines"] = [{"text": l} if isinstance(l, str) else l for l in R["lines"]]
    M = {}
    if lang and os.path.exists(f"{WORK}/roteiro.json"):
        M = json.load(open(f"{WORK}/roteiro.json", encoding="utf-8"))
    lg = lang or (R.get("lang") or ("en" if R.get("voz") else "pt"))
    VOICE = R.get("voz") or R.get("voice") or M.get(f"voz_{lang}") or idioma.VOZ_PADRAO.get(lg, "en-US-AndrewMultilingualNeural")
    pad = idioma.VOZES.get(VOICE[:2].lower(), {}).get(VOICE, {})
    RATE = R.get("rate") or M.get(f"rate_{lang}") or pad.get("rate", "+0%")
    if not R.get("sem_acelerar"):
        RATE = acelera(RATE)
    PITCH = R.get("pitch") or M.get(f"pitch_{lang}") or pad.get("pitch", "+0Hz")
    AD = f"{WORK}/aud{suf}"
    os.makedirs(AD, exist_ok=True)
    cfg = config(R)
    prov = cfg["provedor"]
    falas = None; usado = "edge"; voz_usada = VOICE; tempos = "edge"
    def _kokoro():
        vk = voz_kokoro(VOICE, lg[:2], R, cfg)
        f, est = linhas_kokoro(R, AD, vk, rate_para_speed(RATE), lg[:2], motor_kokoro)
        return f, vk, ("estimado" if est else "kokoro")

    def _edge():
        if not idioma.voz_valida(VOICE, VOICE[:2].lower()):
            print("AVISO: voz fora da lista de kit/idioma.py:", VOICE)
        return linhas_edge(R, AD, VOICE, RATE, PITCH, lg[:2])

    if prov == "kokoro":
        try:
            falas, voz_usada, tempos = _kokoro(); usado = "kokoro"
        except Exception as e:
            raise SystemExit(f"TTS Kokoro falhou: {e}")
    elif prov == "edge":
        falas = _edge()
    else:   # auto: edge primeiro (preferencia do Lucas, 19/12), Kokoro de reserva
        try:
            falas = _edge()
        except (Exception, SystemExit) as e:
            print("AVISO: edge-tts falhou, reserva Kokoro:", e)
            falas, voz_usada, tempos = _kokoro(); usado = "kokoro"
    ref = None
    if (R.get("align_to_master") or R.get("align_to_pt")) and suf and os.path.exists(f"{WORK}/timing.json"):
        ref = json.load(open(f"{WORK}/timing.json"))["lines"]   # idioma secundario alinhado frase a frase com o mestre (mesmo video)
    out, total = monta_timing(R, falas, ref)
    T = dict(lines=out, total=total, aud=AD, voz=voz_usada, lang=lg, tts=usado, tempos=tempos)
    if usado == "kokoro":
        T["voz_edge"] = VOICE
    json.dump(T, open(f"{WORK}/timing{suf}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"[{usado}:{voz_usada}] total", round(total, 2), "s ->", int(total * 30) + 25, "quadros sugeridos")
    return T


if __name__ == "__main__":
    narra(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "")
