"""Trilha, efeitos e voz do estilo estampa. Tudo em buffer circular: a cauda do fim cai no começo e o loop não estala."""
import json, os, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt

AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..")); SR = 48000
SFX = RAIZ + "/assets/sfx/"

def le(arq):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()
def filtro(x, f, tipo): return sosfilt(butter(2, f, tipo, fs=SR, output="sos"), x)
def seg(d): return np.arange(int(d * SR)) / SR
def pico(x, v=1.): return x / (np.abs(x).max() + 1e-9) * v

def voz(cfg, W):
    """gera as falas com o kit/tts.py e encaixa nos tempos do config; devolve [(t, onda)] e as legendas de 3 ou 4 palavras"""
    V = cfg["voz"]; os.makedirs(W, exist_ok=True); f = W + "/timing.json"; ch = json.dumps(V, ensure_ascii=False)
    if not (os.path.exists(f) and os.path.exists(W + "/chave") and open(W + "/chave").read() == ch):
        json.dump({"lang": "pt", **{k: V[k] for k in ("voice", "rate", "pitch")}, "lead": 0., "trim": True, "trim_tail": .04, "lines": [{"text": x["text"], "pause": 0.} for x in V["falas"]]}, open(W + "/roteiro.json", "w"), ensure_ascii=False)
        subprocess.run([sys.executable, RAIZ + "/kit/tts.py", W], check=True); open(W + "/chave", "w").write(ch)
    fal, leg = [], []
    for x, l in zip(V["falas"], json.load(open(f))["lines"]):
        fal.append((x["t"], le(f"{W}/aud/l{l['i']}.wav"))); d = x["t"] - l["start"]; g = []
        def fecha():
            if g: leg.append({"txt": " ".join(w[0] for w in g).strip(".,:"), "a": round(g[0][1] + d - .04, 3), "b": round(g[-1][1] + g[-1][2] + d + .16, 3)}); g.clear()
        for w in l["words"]:
            n = len(" ".join(q[0] for q in g)) + len(w[0]); fim = w[0][-1] in ".,:?!…"
            if g and not (fim and len(g) < 4 and n < 21) and (len(g) == 3 or n > 17): fecha()
            g.append(w)
            if fim: fecha()
        fecha()
    for a, b in zip(leg, leg[1:]): a["b"] = min(a["b"], b["a"])
    return fal, leg

def mixa(cfg, W, saida):
    T = cfg["dur"]; N = int(T * SR); rng = np.random.default_rng(cfg["semente"]); at = {a["nome"]: a["t"] for a in cfg["atos"]}; S, X, V = at["silencio"], at["explode"], at["volta"]; b = 60 / cfg["bpm"]
    mus, fx, vz = np.zeros((N, 2)), np.zeros((N, 2)), np.zeros(N)
    def poe(buf, x, t, g=1., pan=0.):
        i = (int(t * SR) + np.arange(len(x))) % N
        if buf.ndim == 1: np.add.at(buf, i, x * g)
        else: np.add.at(buf, i, np.c_[x * g * min(1, 1 - pan), x * g * min(1, 1 + pan)])
    ruido = lambda d: rng.normal(0, 1, int(d * SR))
    # ---- trilha própria (ré menor): bumbo, 808 que escorrega, chimbal, metal grave
    def bumbo(d=.34): t = seg(d); return np.tanh(3 * np.sin(2 * np.pi * (46 * t + 5.2 * (1 - np.exp(-t * 34)))) * np.exp(-t * 11))
    def g808(f0, f1, d): t = seg(d); f = f1 + (f0 - f1) * np.exp(-t * 9); return np.tanh(2.6 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 2.2) * np.minimum(1, (d - t) * 60)
    def metal(f, d, br): t = seg(d); x = sum(np.sign(np.sin(2 * np.pi * f * k * t + p)) * .3 + ((f * k * t + p) % 1 - .5) for k, p in ((1, 0), (1.007, .3), (.5, .6), (1.5, .1))); return pico(filtro(np.tanh(x * 1.5), br, "low") * np.minimum(1, t * 90) * np.exp(-t * 2.4))
    def caixa(): t = seg(.3); return pico(filtro(ruido(.3), 900, "high") * np.exp(-t * 15) + .7 * np.sin(2 * np.pi * 185 * t) * np.exp(-t * 24))
    notas = [73.42, 73.42, 87.31, 65.41]   # ré ré fá dó
    for k in range(round(T / b)):
        t = k * b
        if t >= S - .01 and t < X - .01: continue
        meio = t >= X; q = k % 4; forte = at["ferve"] <= t < at["aperta"]
        if q == 0 or (q == 2 and not meio) or forte: poe(mus, bumbo(), t, .95)
        if q == 3 and not meio: poe(mus, bumbo(), t + b * .5, .6)
        if q == 2: poe(mus, caixa(), t, .42 if t >= at["ferve"] else .22)
        if q in (0, 3): f = notas[k // 4 % 4] / 2; poe(mus, g808(f * (1.5 if q == 3 else 1), f, b * (2.4 if q == 0 else .9)), t, .62)
        for z in range(4 if forte or meio else 2):
            d = seg(.05); poe(mus, filtro(ruido(.05), 7500, "high") * np.exp(-d * 90), t + z * b / (4 if forte or meio else 2), .045 + .03 * (z % 2), .35)
        if q == 0: poe(mus, metal(notas[k // 4 % 4], b * 3.6, 700 + 900 * (forte or meio)), t, .26, -.2)
        if (forte or meio) and k % 2: poe(mus, metal(notas[k // 4 % 4] * 4, .16, 3200), t + b * .5, .1, .3)
    # ---- efeitos
    def estalo(d=.5): t = seg(d); x = ruido(d) * np.exp(-t * 13); p = (rng.random(len(t)) < .004) * rng.normal(0, 9, len(t)); return pico(filtro(x + filtro(p, 1500, "high") * 3 * np.exp(-t * 5), 700, "high"))
    trov, chuva = pico(le(SFX + "100-cc0-sfx-2/sfx100v2_thunder_01.ogg")), None
    for t in (0., 2., 5., 6.5, 8.5): poe(fx, estalo(), t, .3 if t else .26, rng.uniform(-.4, .4)); poe(fx, filtro(trov[:int(1.6 * SR)], 900, "low"), t, .28)
    for n, t in (("stones_01", 3.6), ("stones_02", at["ferve"] + .1), ("stones_03", at["aperta"] + .3)): poe(fx, pico(le(SFX + f"100-cc0-sfx-2/sfx100v2_{n}.ogg")), t, .3, .3)
    w = pico(le(SFX + "air-whoosh/whoosh_1passada.ogg"))
    for t in (at["ferve"], at["aperta"], V): poe(fx, w, t - .18, .32)
    d = S - at["aperta"] - .05; t = seg(d); u = t / d   # subida que é engolida
    sub = filtro(ruido(d), 1800, "high") * u ** 2.6 * .5 + np.sin(2 * np.pi * np.cumsum(70 * 2 ** (u * 3.2)) / SR) * u ** 2 * .5; poe(fx, sub * np.minimum(1, (d - t) * 200), at["aperta"], .34)
    for t0 in (S + .12, S + .27): t = seg(.2); poe(fx, np.sin(2 * np.pi * 48 * t) * np.exp(-t * 18), t0, .22)
    t = seg(3.2); cr = ruido(3.2)   # o estouro: estalo, ar que abre, subgrave que desce, cauda
    bum = pico(cr * np.exp(-t * 26)) * .9 + pico(filtro(cr, 420, "low") * np.exp(-t * 2.1)) * .9 + np.tanh(2.5 * np.sin(2 * np.pi * np.cumsum(27 + 85 * np.exp(-t * 5)) / SR)) * np.exp(-t * 1.5) * .95
    poe(fx, np.tanh(bum * 1.4), X, .95); poe(fx, trov, X + .03, .75, -.15); poe(fx, trov[int(.2 * SR):], X + .5, .35, .3)
    for k in range(5): poe(fx, estalo(.3), X + .06 + k * .13, .28, rng.uniform(-.7, .7))
    poe(fx, pico(le(SFX + "pop-sounds/pop1.ogg")), X + .55, .5, .45)
    poe(fx, pico(le(RAIZ + "/assets/som/pipo_tum_pim.wav")), 0., .3)
    # ---- voz e mistura
    fal, leg = voz(cfg, W)
    for t, x in fal: poe(vz, x, t, 1.)
    vz = pico(filtro(vz, 85, "high"), .8); env = np.convolve(np.abs(np.r_[vz, vz, vz]), np.ones(4800) / 4800, "same")[N:2 * N]; duck = 1 - .78 * np.clip(env / .07, 0, 1)
    cala = np.ones(N); i0, i1 = int((S + .02) * SR), int(X * SR); cala[i0:i1] = 0; cala[i0 - 2400:i0] = np.linspace(1, 0, 2400)
    m = mus * (duck * cala)[:, None] * .62 + fx * (1 - .75 * (1 - duck) / .78)[:, None] * .8; m[i0:i1] = fx[i0:i1] * .5; m += vz[:, None] * 1.2
    m = np.vstack([m] * 3); m = np.tanh(m * 1.15) / 1.0
    raw = W + "/mix.f32"; m.astype(np.float32).tofile(raw); E = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", raw]; g = 0.
    def af(g): return f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.79:level=0:attack=2:release=60,aresample={SR},atrim={T}:{2 * T},asetpts=PTS-STARTPTS"
    for _ in range(4):   # ganho até -14 LUFS com o limitador no caminho
        o = subprocess.run(["ffmpeg", "-hide_banner", *E, "-af", af(g) + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(o.rsplit("I:", 1)[1].split("LUFS")[0]); g += -14 - I
    subprocess.run(["ffmpeg", "-y", "-v", "error", *E, "-af", af(g), "-c:a", "pcm_s24le", saida], check=True); os.remove(raw)
    json.dump(leg, open(W + "/legendas.json", "w"), ensure_ascii=False, indent=1); return leg
