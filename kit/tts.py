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
"""
import certifi, os
if os.path.exists("/root/.ccr/ca-bundle.crt"):
    certifi.where = lambda: "/root/.ccr/ca-bundle.crt"
import asyncio, edge_tts, json, subprocess, sys
WORK = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else ""
suf = "_" + lang if lang else ""
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import idioma  # noqa: E402
R = json.load(open(f"{WORK}/roteiro{suf}.json", encoding="utf-8"))
R["lines"] = [{"text": l} if isinstance(l, str) else l for l in R["lines"]]
_M = {}
if lang and os.path.exists(f"{WORK}/roteiro.json"):
    _M = json.load(open(f"{WORK}/roteiro.json", encoding="utf-8"))
_lg = lang or (R.get("lang") or ("en" if R.get("voz") else "pt"))
VOICE = R.get("voz") or R.get("voice") or _M.get(f"voz_{lang}") or idioma.VOZ_PADRAO.get(_lg, "en-US-AndrewMultilingualNeural")
_pad = idioma.VOZES.get(VOICE[:2].lower(), {}).get(VOICE, {})
RATE = R.get("rate") or _M.get(f"rate_{lang}") or _pad.get("rate", "+0%")
PITCH = R.get("pitch") or _M.get(f"pitch_{lang}") or _pad.get("pitch", "+0Hz")
if not idioma.voz_valida(VOICE, VOICE[:2].lower()):
    print("AVISO: voz fora da lista de kit/idioma.py:", VOICE)
AD = f"{WORK}/aud{suf}"
os.makedirs(AD, exist_ok=True)


async def one(i, t):
    c = edge_tts.Communicate(t, VOICE, rate=RATE, pitch=PITCH, boundary="WordBoundary",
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


async def go():
    out = []; t0 = R.get("lead", 0.45)
    ref = None
    if (R.get("align_to_master") or R.get("align_to_pt")) and suf and os.path.exists(f"{WORK}/timing.json"):
        ref = json.load(open(f"{WORK}/timing.json"))["lines"]   # idioma secundario alinhado frase a frase com o mestre (mesmo video)
    for i, ln in enumerate(R["lines"]):
        if ref and i < len(ref):
            t0 = max(t0, ref[i]["start"])
        for k in range(4):
            try:
                ws = await one(i, ln["text"]); break
            except Exception as e:
                print("retry", i, e); await asyncio.sleep(2 + 3 * k)
        else:
            raise SystemExit("TTS falhou")
        cut = []
        if R.get("trim") and ws:   # corta o silencio que o edge-tts deixa no fim de cada frase
            cut = ["-t", f"{ws[-1][1] + ws[-1][2] + R.get('trim_tail', 0.12):.3f}", "-af", "afade=t=out:st=%.3f:d=0.06" % (ws[-1][1] + ws[-1][2] + R.get('trim_tail', 0.12) - 0.06)]
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{AD}/l{i}.mp3", "-ar", "48000", "-ac", "1"] + cut + [f"{AD}/l{i}.wav"], check=True)
        import wave as _wave   # duração do wav pelo próprio Python (11/12: igual ao ffprobe, roda também no PC sem ffprobe)
        with _wave.open(f"{AD}/l{i}.wav", "rb") as _w:
            d = _w.getnframes() / float(_w.getframerate())
        out.append(dict(i=i, text=ln["text"], start=t0, dur=d, words=[(w, t0 + o, du) for w, o, du in ws]))
        t0 += d + ln.get("pause", 0.3)
    json.dump(dict(lines=out, total=t0, aud=AD, voz=VOICE, lang=_lg), open(f"{WORK}/timing{suf}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("total", round(t0, 2), "s ->", int(t0 * 30) + 25, "quadros sugeridos")


asyncio.run(go())
