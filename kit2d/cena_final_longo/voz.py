"""Narração da cena final: mesmo gerador do canal (kit/tts.py, edge-tts, AntonioNeural), uma tomada por pedaço, com cache.
Cada pedaço pode ter rate/pitch próprios: é daí que vem a interpretação leve. Sem rede e sem cache, sobe erro."""
import asyncio, hashlib, json, os, subprocess, sys, time
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(AQUI, "cache_voz"); SR = 48000
KIT = os.environ.get("PIPO_KIT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "kit"))
sys.path.insert(0, KIT)

def le_audio(p, sr=SR):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).copy()

def fala(texto, voz="pt-BR-AntonioNeural", rate="+4%", pitch="-3Hz"):
    """(amostras 48 kHz, [[palavra, inicio, dur]]) sem silêncio nas pontas."""
    import tts, pronuncia
    os.makedirs(CACHE, exist_ok=True)
    rate = tts.acelera(rate)          # +8 pontos, regra 9.2
    k = os.path.join(CACHE, hashlib.md5((texto + voz + rate + pitch).encode()).hexdigest())
    if not os.path.exists(k + ".json"):
        for n in range(5):
            try:
                ws = asyncio.run(tts._edge_um(CACHE, "tmp", pronuncia.falada(texto, "pt"), voz, rate, pitch)); break
            except Exception as e:
                print("voz: tentando de novo", type(e).__name__, str(e)[:120], flush=True); time.sleep(3 * (n + 1))
        else:
            raise RuntimeError("edge-tts falhou e não há cache para: " + texto)
        os.replace(os.path.join(CACHE, "ltmp.mp3"), k + ".mp3")
        json.dump(pronuncia.volta_palavras(ws, texto), open(k + ".json", "w"), ensure_ascii=False)
    x = le_audio(k + ".mp3"); ws = json.load(open(k + ".json"))
    e = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, "same")); on = np.where(e > .008)[0]
    a, b = max(0, on[0] - 480), min(len(x), on[-1] + 2400)
    y = x[a:b].copy(); y[-1200:] *= np.linspace(1, 0, 1200)
    return y, [[w, max(0, t - a / SR), d] for w, t, d in ws]
