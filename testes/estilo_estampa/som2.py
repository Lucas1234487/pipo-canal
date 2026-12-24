"""Trilha marcada (original, feita por código) para as versões exageradas. O config diz:
som: {"raiz": Hz, "graus": [semitons do baixo por compasso], "riff": [[tempo em batidas no ciclo de 4, semitom]], "secoes": [[t, nível 0..3]], "silencios": [[a, b]], "picotes": [[a, b]]}
golpes: [[t, força]] (graves e estrondos), efeitos: [[t, arquivo em assets/sfx, ganho, lado, duração?]], estouro: t do golpe principal"""
import json, os, subprocess, sys
import numpy as np
import som
from som import SR, SFX, RAIZ, le, filtro, seg, pico, voz

def _p(f, d, br=2400, det=(1, 1.006, .994, .5)):
    t = seg(d); return filtro(np.tanh(sum(((f * k * t + i * .27) % 1) - .5 for i, k in enumerate(det)) * 1.6), min(br, 20000), "low")

def mixa(cfg, W, saida):
    T = cfg["dur"]; N = int(T * SR); rng = np.random.default_rng(cfg["semente"]); C = cfg["som"]; b = 60 / cfg["bpm"]; ro = C["raiz"]
    bat, mel, fx, vz = np.zeros((N, 2)), np.zeros((N, 2)), np.zeros((N, 2)), np.zeros(N); st = lambda n: 2 ** (n / 12)
    def poe(buf, x, t, g=1., pan=0.):
        i = (int(t * SR) + np.arange(len(x))) % N
        if buf.ndim == 1: np.add.at(buf, i, x * g)
        else: np.add.at(buf, i, np.c_[x * g * min(1, 1 - pan), x * g * min(1, 1 + pan)])
    rui = lambda d: rng.normal(0, 1, int(d * SR)); nivel = lambda t: [n for a, n in C["secoes"] if a <= t + 1e-6][-1]; mudo = lambda t: any(a - .01 <= t < q - .01 for a, q in C["silencios"])
    t = seg(.42); bumbo = np.tanh(4.5 * np.sin(2 * np.pi * (47 * t + 7.5 * (1 - np.exp(-t * 30)))) * np.exp(-t * 8.5)) + pico(filtro(rui(.42), 3000, "high")) * np.exp(-t * 160) * .5
    t = seg(.32); palma = pico(filtro(filtro(rui(.32), 850, "high"), 6500, "low") * (np.exp(-t * 17) + .7 * np.exp(-np.abs(t - .012) * 400) + .6 * np.exp(-np.abs(t - .026) * 400)) + .5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t * 26))
    def grave(f, d, desl=1.): t = seg(d); q = f * (1 + (desl - 1) * np.exp(-t * 14)); return np.tanh(3.4 * np.sin(2 * np.pi * np.cumsum(q) / SR)) * np.exp(-t * 1.5) * np.minimum(1, (d - t) * 70)
    def sino(f, d=.3): t = seg(d); return pico((np.sign(np.sin(2 * np.pi * f * t)) + .7 * np.sign(np.sin(2 * np.pi * f * 1.483 * t))) * np.exp(-t * 11))   # metal batido
    def golpe(d=.5, f=ro * 2): t = seg(d); return pico(sum(_p(f * k, d, 3400) for k in (1, st(7), 2)) * np.exp(-t * 5))   # acorde de metais, seco
    for k in range(round(T / b * 4)):   # em semicolcheias
        t = k * b / 4; q = k % 16; cp = k // 16; g = C["graus"][cp % len(C["graus"])]; n = nivel(t); f = ro * st(g)
        if mudo(t) or n <= 0: continue
        if q in {1: (0, 8), 2: (0, 6, 8, 14), 3: (0, 3, 6, 8, 11, 14)}[n]: poe(bat, bumbo, t, 1.)
        if q in (4, 12) and n > 1 or q == 12: poe(bat, palma, t, .5 + .12 * n)
        if q in {1: (0,), 2: (0, 6, 10), 3: (0, 3, 6, 10, 14)}[n]: poe(bat, grave(f * (2 if q in (10, 14) else 1), b * (1.9 if q == 0 and n == 1 else .72), 1.5 if q else 1.), t, .78)
        if n > 1 or k % 4 == 2:
            d = seg(.05); poe(bat, filtro(rui(.05), 8000, "high") * np.exp(-d * (45 if q % 4 == 2 else 110)), t, .1 if k % 2 == 0 else .06, .3)
        for tb, sm_ in C["riff"]:
            if n > 1 and abs(tb * 4 - q) < .01: poe(mel, sino(ro * 8 * st(sm_)), t, .30 if n == 2 else .38, -.25); 
            if n == 3 and abs(tb * 4 - q) < .01: poe(mel, golpe(.22, ro * 4 * st(sm_)), t, .2, .3)
        if q == 0: poe(mel, golpe(b * 1.6, ro * 2 * st(g)), t, .3 + .08 * n)
    for a, q in C.get("picotes", []):   # corta a trilha em fatias de semicolcheia
        i0, i1 = int(a * SR), int(q * SR); x = np.arange(i1 - i0) / SR; mel[i0:i1] *= (((x / (b / 4)) % 1) < .55)[:, None]; bat[i0:i1] *= (((x / (b / 4)) % 1) < .8)[:, None]
    # ---- efeitos
    def estalo(d=.5): t = seg(d); p = (rng.random(len(t)) < .004) * rng.normal(0, 9, len(t)); return pico(filtro(rui(d) * np.exp(-t * 13) + filtro(p, 1500, "high") * 3 * np.exp(-t * 5), 700, "high"))
    def queda(d, f0, f1, r): t = seg(d); return np.tanh(2.6 * np.sin(2 * np.pi * np.cumsum(f1 + (f0 - f1) * np.exp(-t * r)) / SR)) * np.exp(-t * 2.2)
    X = cfg.get("estouro")
    for t0, f in cfg["golpes"]:
        if X is not None and abs(t0 - X) < .01: continue
        t = seg(1.2); poe(fx, queda(1.2, 120, 34, 7) * .9 + pico(filtro(rui(1.2), 900, "low") * np.exp(-t * 6)) * .6, t0, .6 * f); poe(fx, estalo(), t0, .3 * f, .2)
    if X is not None:
        t = seg(3.); cr = rui(3.); boom = pico(cr * np.exp(-t * 26)) + pico(filtro(cr, 420, "low") * np.exp(-t * 2.)) + queda(3., 125, 26, 5) * 1.1; poe(fx, np.tanh(boom * 1.6), X, 1.); poe(fx, golpe(1.4, ro * 2), X, .5)
        a = next((s_[0] for s_ in C["silencios"] if s_[1] <= X + .01 and s_[1] > X - 1.2), X); d = 2.4; t = seg(d); u = t / d; poe(fx, (filtro(rui(d), 1800, "high") * u ** 2.6 * .5 + np.sin(2 * np.pi * np.cumsum(70 * 2 ** (u * 3.4)) / SR) * u ** 2 * .5) * np.minimum(1, (d - t) * 200), a - d, .4)
    for q in cfg.get("efeitos", []):
        x = le(SFX + q[1]); x = x[:int(q[4] * SR)] * np.minimum(1, (q[4] - seg(q[4])[:len(x[:int(q[4] * SR)])]) * 8) if len(q) > 4 else x; poe(fx, pico(x), q[0], q[2], q[3])
    poe(fx, pico(le(RAIZ + "/assets/som/pipo_tum_pim.wav")), 0., .26)
    # ---- voz por cima: abaixa a trilha e abre espaço nos médios só enquanto ele fala
    fal, leg = voz(cfg, W)
    for t, x in fal: poe(vz, x, t)
    vz = pico(filtro(vz, 85, "high"), .8); env = np.convolve(np.abs(np.r_[vz, vz, vz]), np.ones(5760) / 5760, "same")[N:2 * N]; f = np.clip(env / .06, 0, 1)[:, None]
    def abre(x, prof): from_ = np.column_stack([filtro(filtro(x[:, c], 500, "high"), 5000, "low") for c in (0, 1)]); return x - from_ * f * prof
    m = abre(bat, .75) * (1 - .45 * f) * .62 + abre(mel, .8) * (1 - .62 * f) * .62 + abre(fx, .7) * (1 - .5 * f) * .72
    cala = np.ones(N)
    for a, q in C["silencios"]: i0, i1 = int(a * SR), int(q * SR); cala[i0:i1] = 0; cala[max(0, i0 - 1200):i0] = np.linspace(1, 0, min(1200, i0))
    m = m * cala[:, None] + vz[:, None] * 1.2; m = np.tanh(np.vstack([m] * 3) * 1.1); raw = W + "/mix.f32"; m.astype(np.float32).tofile(raw); E = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", raw]; g = 0.
    af = lambda g: f"volume={g:.2f}dB,aresample=192000,alimiter=limit=0.79:level=0:attack=2:release=60,aresample={SR},atrim={T}:{2 * T},asetpts=PTS-STARTPTS"
    for _ in range(5): o = subprocess.run(["ffmpeg", "-hide_banner", *E, "-af", af(g) + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; g += -14 - float(o.rsplit("I:", 1)[1].split("LUFS")[0])
    subprocess.run(["ffmpeg", "-y", "-v", "error", *E, "-af", af(g), "-c:a", "pcm_s24le", saida], check=True); os.remove(raw); return leg
