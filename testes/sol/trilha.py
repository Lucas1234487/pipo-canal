"""Voz, trilha original (coro sintético, órgão grave, golpes) e legendas do filme do Sol. Uso: python3 trilha.py PASTA (cria som.wav lá e legendas.json aqui)
A emenda do laço é circular: a cauda do fim cai no começo."""
import json, os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, "..", "estilo_estampa"))
import numpy as np
from som import SR, filtro, seg, pico, voz, le, SFX
T = 25.; N = int(T * SR); W = sys.argv[1]; rng = np.random.default_rng(3)
CFG = json.load(open(AQUI + "/falas.json")); fal, _ = voz(CFG, W); m = np.zeros((N, 2)); fx = np.zeros((N, 2)); vz = np.zeros(N)
def poe(b, x, t, g=1., pan=0.):
    i = (int(t * SR) + np.arange(len(x))) % N
    if b.ndim == 1: np.add.at(b, i, x * g)
    else: np.add.at(b, i, np.c_[x * g * min(1, 1 - pan), x * g * min(1, 1 + pan)])
def env(n, a, r): e = np.ones(n); a, r = int(a * SR), int(r * SR); e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2; e[-r:] *= np.cos(np.linspace(0, np.pi / 2, r)) ** 2; return e
def coro(f, d, vogal=((600, 1.), (1000, .5), (2500, .16)), vozes=7):
    """vozes de serra desafinadas por filtros de vogal"""
    t = seg(d); x = 0
    for _ in range(vozes): v = f * (1 + rng.normal(0, .0035)) * (1 + .005 * np.sin(2 * np.pi * rng.uniform(4.4, 5.6) * t + rng.uniform(0, 6))); p = np.cumsum(v) / SR + rng.random(); x = x + ((p % 1) - .5)
    from scipy.signal import butter, sosfilt
    y = sum(g * sosfilt(butter(2, (c * .86, c * 1.16), "band", fs=SR, output="sos"), x) for c, g in vogal) + .35 * filtro(x, 320, "low"); return pico(y + .02 * filtro(rng.normal(0, 1, len(t)), 3000, "high") * abs(y))
def orgao(f, d): t = seg(d); return pico(sum(g * np.sin(2 * np.pi * f * k * t + k) for k, g in ((.5, .8), (1, 1.), (2, .45), (3, .22), (4, .10))) + .25 * filtro(((f * t) % 1) - .5, 260, "low"))
def golpe(d=3.2, f=31.): t = seg(d); return pico(np.tanh(3.5 * np.sin(2 * np.pi * (f * t + 5.5 * (1 - np.exp(-t * 14)))) * np.exp(-t * 1.5)) + .55 * filtro(rng.normal(0, 1, len(t)), 420, "low") * np.exp(-t * 2.6) * 6 + .10 * filtro(rng.normal(0, 1, len(t)), 2500, "high") * np.exp(-t * 22))
def sobe(d): t = seg(d); x = filtro(rng.normal(0, 1, len(t)), 1400, "low") * (t / d) ** 2.6; return pico(x + .5 * np.sin(2 * np.pi * np.cumsum(38 + 70 * (t / d) ** 2) / SR) * (t / d) ** 2)
def pano(d): t = seg(d); return pico(filtro(filtro(rng.normal(0, 1, len(t)), 500, "low"), 90, "high") * (.6 + .4 * np.sin(2 * np.pi * t / d * 2)) * env(len(t), d * .3, d * .5))
n_ = lambda s: 55. * 2 ** (s / 12)   # lá grave
A = [(0., 3.1, (0, 12, 19, 24, 27), .8), (2.6, 3.8, (-4, 12, 20, 24, 27), .72), (6.1, 4.1, (-7, 12, 17, 24, 29), .85), (10., 3.7, (3, 15, 22, 27, 31), 1.05), (13.4, 1.6, (-2, 14, 22, 26, 29), .95), (17.6, 2.7, (0, 12, 19, 24, 28, 31), 1.25), (20., 2.6, (5, 17, 24, 29, 33), .72), (22.4, 2.75, (0, 12, 19, 24, 28), .66)]
for t, d, ns, g in A:
    k = d + .5 if t != 13.4 else d; e = env(int(k * SR), .35 if t not in (10., 17.6, 0.) else .05, .5 if t != 13.4 else .10); x = orgao(n_(ns[0] - 12) * 1., k)[:len(e)]; poe(m, x * e[:len(x)], t, .50 * g)
    for j, s in enumerate(ns[1:]): x = coro(n_(s), k); poe(m, x * e[:len(x)], t, .20 * g, (-.5, .45, -.2, .3, 0)[j])
    if t in (10., 17.6): 
        for s, p in ((ns[-1] + 12, .4), (ns[-2] + 12, -.4)): x = coro(n_(s), k, ((800, 1.), (1200, .7), (2900, .3))); poe(m, x * e[:len(x)], t, .10 * g, p)
for i in range(36):   # pulso lento, como coração, que acelera enquanto a fusão aperta
    t = 6.1 + 3.9 * (i / 36) ** .8; t_ = seg(.25); poe(m, np.sin(2 * np.pi * 52 * t_) * np.exp(-t_ * 16) * np.minimum(1, t_ * 300), t, .16 + .30 * i / 36)
for t, g in ((0., .95), (3.25, .45), (4.35, .5), (5.45, .55), (10.03, 1.), (13.85, 1.1), (17.6, 1.3), (18.55, .7), (19.4, .5)): poe(fx, golpe(), t, .62 * g)
for t, d, g in ((8.4, 1.6, .5), (12.9, .95, .55), (16.9, .7, .35), (24.0, 1., .5)): poe(fx, sobe(d), t, g)
for t, d in ((0.2, 2.6), (2.7, 3.2), (10.3, 3.), (17.9, 2.4), (20, 3.)): poe(fx, pano(d), t, .10, rng.uniform(-.4, .4))
g = rng
for i in range(60): t = 6.4 + 3.5 * (i / 60) ** .75; t_ = seg(.5); f = rng.choice([880, 1046.5, 1318.5, 1760]); poe(fx, np.sin(2 * np.pi * f * t_) * np.exp(-t_ * 11), t, .018 + .03 * i / 60, rng.uniform(-.7, .7))
# sala enorme: cauda por convolução com ruído que decai
from scipy.signal import fftconvolve
t_ = seg(2.8); ir = np.stack([filtro(rng.normal(0, 1, len(t_)), 3200, "low") * np.exp(-t_ * 2.1) for _ in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); mm = m + fx * .35; mo = np.vstack([mm, mm]); rev = np.stack([fftconvolve(mo[:, c], ir[:, c])[N:2 * N] for c in (0, 1)], 1); mus = m + rev * .30
# silêncio: 15,0 a 17,6 s, sobra só um fio grave quase inaudível
t = np.arange(N) / SR; cala = np.interp(t, [14.85, 15.12, 17.56, 17.6], [1, 0, 0, 1]); mus *= cala[:, None]; fx *= np.interp(t, [14.9, 15.3, 16.8, 16.9], [1, 0, 0, 1])[:, None]; mus += (.010 * np.sin(2 * np.pi * 44 * t) * (1 - cala))[:, None]
for a, x in fal: poe(vz, x, a, 1.)
vz = pico(filtro(vz, 85, "high"), .8); e = np.convolve(np.abs(np.r_[vz, vz, vz]), np.ones(7200) / 7200, "same")[N:2 * N]; d = 1 - .66 * np.clip(e / .06, 0, 1); mix = mus / (np.abs(mus).max() + 1e-9) * .72 * d[:, None] + fx * .55 * (1 - .5 * (1 - d) / .66)[:, None] + vz[:, None] * 1.15; mix = np.tanh(np.vstack([mix] * 3) * 1.1)
raw = W + "/mix.f32"; mix.astype(np.float32).tofile(raw); E = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", raw]; g = 0.; af = lambda g: f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.79:level=0:attack=2:release=80,aresample={SR},atrim={T}:{2 * T},asetpts=PTS-STARTPTS"
for _ in range(4): o = subprocess.run(["ffmpeg", "-hide_banner", *E, "-af", af(g) + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(o.rsplit("I:", 1)[1].split("LUFS")[0]); g += -14 - I
subprocess.run(["ffmpeg", "-y", "-v", "error", *E, "-af", af(g), "-c:a", "pcm_s24le", W + "/som.wav"], check=True); os.remove(raw); print("LUFS", I, "pico", o.rsplit("Peak:", 1)[1].split("dBFS")[0])
L = []
for x, l in zip(CFG["voz"]["falas"], json.load(open(W + "/timing.json"))["lines"]):
    w = l["words"]; k = 0; dd = x["t"] - l["start"]; print(x["t"], "a", round(x["t"] + l["end"] - l["start"], 2) if "end" in l else round(w[-1][1] + w[-1][2] + dd, 2), x["text"][:40])
    for b in x["blocos"]: n = len(b.split()); L.append(dict(txt=b, a=round(w[k][1] + dd - .05, 3), b=round(w[min(len(w), k + n) - 1][1] + w[min(len(w), k + n) - 1][2] + dd + .28, 3))); k += n
for a, b in zip(L, L[1:]): a["b"] = b["a"] if b["a"] - a["b"] < .25 else a["b"]
json.dump(L, open(AQUI + "/legendas.json", "w"), ensure_ascii=False, indent=1)
