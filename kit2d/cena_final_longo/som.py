"""Som da cena: voz + efeitos + trilha, tudo por código ou dos CC0 do canal. Fixos: 'tum, pim' e o estouro. O resto muda por tema."""
import os, re, subprocess
import numpy as np
from scipy.signal import butter, sosfilt, oaconvolve
import voz as V
SR = V.SR; AS = os.environ.get("PIPO_ASSETS", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets"))
F = lambda *p: os.path.join(AS, *p)
def amostra(p, tom=1.0, g=1.0):
    x = V.le_audio(p); x = np.interp(np.arange(0, len(x), tom), np.arange(len(x)), x) if tom != 1 else x; return x / (np.abs(x).max() + 1e-6) * g
def filt(x, tipo, f): return sosfilt(butter(2, f, tipo, fs=SR, output="sos"), x)
def env(n, a, r): t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / r)
class Mesa:
    def __init__(s, dur): s.n = int(dur * SR); s.L = np.zeros((s.n, 2), np.float64)
    def poe(s, x, t, g=1.0, pan=0.0):
        i = int(max(0, t) * SR); x = x[:s.n - i] * g
        if len(x) and i < s.n: s.L[i:i + len(x), 0] += x * np.cos((pan + 1) * np.pi / 4) * 1.414; s.L[i:i + len(x), 1] += x * np.sin((pan + 1) * np.pi / 4) * 1.414
R = np.random.default_rng(6)
def sopro(d, f0, f1, g=1):       # ar: ruído com filtro que anda
    n = int(d * SR); x = R.normal(0, 1, n); o = np.zeros(n); B = 12
    for k in range(B): f = f0 * (f1 / f0) ** (k / (B - 1)); w = np.clip(1 - np.abs(np.linspace(0, B - 1, n) - k), 0, 1); o += filt(x, "band", [f * .6, min(f * 1.6, 20000)]) * w
    return o / np.abs(o).max() * np.sin(np.linspace(0, np.pi, n)) ** 1.2 * g
def nota(f, d, tipo):
    n = int(d * SR); t = np.arange(n) / SR
    if tipo == "marimba": return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 3.93 * f * t) * np.exp(-t / .03)) * env(n, .002, .22)
    if tipo == "sino": return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (1.3 / k)) for k, a in ((1, 1), (2.01, .4), (3.02, .18))) * np.minimum(1, t / .006)
    if tipo == "piano": return sum((.62 ** k) * np.sin(2 * np.pi * f * (k + 1) * (1 + .0004 * k * k) * t + k) * np.exp(-t * (.55 + .5 * k)) for k in range(7)) * np.minimum(1, t / .008)
    if tipo == "pad":
        x = sum(np.sin(2 * np.pi * f * h * (1 + dz) * t + p) * a for h, a in ((1, 1), (2, .35), (3, .12)) for dz, p in ((-.002, 0), (.0023, 2))); return x * np.sin(np.linspace(0, np.pi, n)) ** .6
def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode(); return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])
def queda_letras(s):
    """Instantes em que cada letra bate no chão, tirados da própria animação."""
    b, a = s.b, s.a; n = max(len(a.pal[0]), len(a.pal[1])); q = [(b["pim"] + .20 + .075 * (n - 1 - j) + .02 * a.al[j][0], a.p1[len(a.pal[0]) - 1 - j]) for j in range(len(a.pal[0]))]
    m = len(a.pal[2]); return q, [(b["pouso"] - .10 + .052 * ((i * 3) % m), a.p3[i]) for i in range(m)]
def mixa(s, saida):
    b, g = s.b, s.cfg; som = g["som"]; dur = s.dur; fx, tr, vz = Mesa(dur), Mesa(dur), Mesa(dur); pan = lambda x: float(np.clip((x - 960) / 1300, -.6, .6)); q1, q2 = queda_letras(s)
    # fixos
    fx.poe(amostra(F("som", "pipo_tum_pim.wav")), b["chega"], .34); fx.poe(amostra(F("sfx", "3-pop-sounds", "pop2.ogg")), b["pop"], 1.0 if som != "cinema" else .85, .2)
    madeira = [amostra(F("sfx", "100-cc0-sfx-2", f"sfx100v2_footstep_wood_0{i}.ogg")) for i in (1, 2, 3, 4)]; tum = amostra(F("sfx", "escritorio-cc0", "tum.wav")); folha = amostra(F("sfx", "escritorio-cc0", "folha.wav"))
    peso = {"serio": 1.0, "cinema": .30, "papel": .55}.get(som, .35)
    for j, (t, x) in enumerate(q1 + q2):
        if som == "papel": fx.poe(folha[:int(.16 * SR)] * env(int(.16 * SR), .002, .05)[:len(folha[:int(.16 * SR)])], t, .22, pan(x)); fx.poe(madeira[j % 4], t, .10, pan(x))
        else: fx.poe(np.interp(np.arange(0, len(tum), .8 + .07 * (j % 4)), np.arange(len(tum)), tum), t, .13 * peso, pan(x)); fx.poe(madeira[j % 4], t, .09 * peso, pan(x))
    k = 0; t = b["anda"] + .085
    while t < b["para"] - .03: fx.poe(madeira[k % 4], t, .22 * (1 if som != "cinema" else .7), pan(830 + 650 * (t - b["anda"]))); t += .17; k += 1
    a0, z = b["anda"] + .17, b["para"] + .1                               # coração quica: gotinha de madeira que sobe
    for i in range(4): fx.poe(nota(520 * 2 ** (i * 2 / 12), .15, "marimba"), a0 + (z - a0) * (i + 1) / 4 - .02, .11 if som != "cinema" else .05, 0)
    if g["entrada"] == "cai": fx.poe(sopro(.34, 2600, 500), .08, .16)
    else: fx.poe(amostra(F("sfx", "100-cc0-sfx-2", "sfx100v2_switch_01.ogg")), b["chega"] - .02, .30)
    for i, d in enumerate((0, .24, .46)): fx.poe(sopro(.19, 500 + 160 * i, 1500 + 420 * i), b["balao"] + d - .02, (.20, .22, .25)[i] * (1 if som != "cinema" else .55), .1)
    n = int((b["pop"] - b["forca"]) * SR); u = np.linspace(0, 1, n); ch = np.sin(2 * np.pi * np.cumsum(150 + 330 * u ** 2) / SR) * (.55 + .45 * np.sign(np.sin(2 * np.pi * np.cumsum(17 + 26 * u) / SR))); fx.poe(filt(ch, "low", 1600) * u ** 1.6, b["forca"], .16 if som != "cinema" else .05, .2)      # pressão
    fx.poe(sopro(.42, 3800, 380), b["pop"] + .01, .34 if som != "cinema" else .16, -.2)
    r = np.random.default_rng(3)
    for i in range(16 if som != "cinema" else 9): fx.poe(amostra(F("sfx", "pop-sounds", f"pop{1 + i % 5}.ogg"), 1.2 + r.random()), b["pop"] + .22 + r.random() ** 1.4 * 1.0, .035 + .05 * r.random(), r.uniform(-.6, .7))
    fx.poe(np.interp(np.arange(0, len(tum), .7), np.arange(len(tum)), tum), b["pouso"], .18 * (1 if som != "cinema" else .5), .4); fx.poe(nota(980, .12, "marimba"), b["toc"], .20, .4); fx.poe(madeira[1], b["toc"], .10, .4)
    m = len(s.a.pal[2]); [fx.poe(madeira[i % 4], b["aponta"] + .54 + .05 * i, .07, pan(s.a.p3[i])) for i in range(m)]
    # trilha
    corte = lambda x, t0, t1: x[:int((t1 - t0) * SR)]
    def vazio(M, t0, t1):         # a música para para ouvir a piada
        w = np.ones(M.n); i, j = int(t0 * SR), int(t1 * SR); f = int(.05 * SR); w[i:j] = 0; w[i - f:i] = np.linspace(1, 0, f); M.L *= w[:, None]
    p = b["pop"]; fim = dur - p
    if som == "serio":
        for f, gg in ((73.42, .5), (110.0, .26), (146.8, .12)): tr.poe(nota(f, p + .6, "pad"), 0, gg * .05)
        for i, (t, f) in enumerate(((b["pim"], 587.3), (b["cora"], 440.0), (b["anda"] + .3, 493.9), (b["para"] + .1, 587.3))): tr.poe(nota(f, 2.2, "sino"), t, .040, -.3 + .2 * i)
        vazio(tr, b["ombros"] - .02, p); sub = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-np.arange(int(1.4 * SR)) / SR / .09)) / SR) * env(int(1.4 * SR), .003, .40); tr.poe(sub, p, .22)
        for f, gg, pn in ((73.42, .5, 0), (146.8, .26, -.3), (185.0, .20, .3), (220.0, .20, -.2), (277.2, .12, .4), (329.6, .10, -.4)): tr.poe(nota(f, fim + .9, "pad"), p + .02, gg * .055, pn)
        for i, (d, f) in enumerate(((.75, 740.0), (1.5, 880.0), (2.25, 1108.7), (3.0, 880.0), (3.75, 740.0), (4.5, 1174.7))): tr.poe(nota(f, 2.6, "sino"), p + d, .036, (-1) ** i * .4)
    elif som == "cinema":
        ar = filt(filt(R.normal(0, 1, int(dur * SR)), "low", 420), "high", 60); tr.poe(ar / np.abs(ar).max(), 0, .035)
        for d, f, gg in ((.10, 110.0, .20), (.10, 164.8, .11), (1.9, 220.0, .10), (3.6, 196.0, .09), (3.6, 98.0, .10)): tr.poe(nota(f, 5, "piano"), p + d, gg * .30, 0)
    elif som == "seis_notas":
        import trilha_seis_notas as S6; M6, F6 = S6.toca(b, dur, [(t, .5 + pan(x) * .5) for t, x in q1 + q2], [b["limpo"] + .10 + i * .13 for i in range(3)]); tr.L += M6 * .62; fx.L += F6 * .7
    else:
        bpm = .25; E = [293.7, 370.0, 440.0, 493.9, 587.3]; pad = (0, 2, 4, 2, 1, 3, 4, 3); t = b["pim"]
        i = 0
        while t < b["ombros"] - .05: tr.poe(nota(E[pad[i % 8]], .5, "marimba"), t, .065, -.25 + .5 * (i % 2)); (i % 4 == 0) and tr.poe(nota(146.8 if i % 8 == 0 else 110, .5, "marimba"), t, .10); t += bpm / 1.0; i += 1
        t, i = p + .5, 0
        while t < dur - .4:
            v = .06 * min(1, (dur - t) / 1.6); tr.poe(nota(E[pad[i % 8]] * (2 if i % 16 > 11 else 1), .5, "marimba"), t, v, -.3 + .6 * (i % 2)); (i % 4 == 0) and tr.poe(nota((146.8, 110, 123.5, 98.0)[(i // 4) % 4], .6, "marimba"), t, v * 1.8); (i % 4 == 2) and tr.poe(filt(R.normal(0, 1, 2400), "high", 5000) * env(2400, .001, .012), t, .05, .3); t += bpm; i += 1
    if g.get("trilha"):          # música própria do vídeo no lugar da trilha do tema
        x = V.le_audio(g["trilha"])[:tr.n]; tr = Mesa(dur); tr.poe(x / np.abs(x).max(), 0, g.get("trilha_ganho", .22))
    # voz
    for (t0, _), (_, y, _) in zip(s.ps, s.falas): y = filt(y, "high", 75); y = y / np.sqrt((y[np.abs(y) > .01] ** 2).mean()) * .115; vz.poe(np.tanh(y * 1.5) / 1.5, t0)
    e = np.sqrt(np.convolve(vz.L.mean(1) ** 2, np.ones(4800) / 4800, "same")); abaixa = 1 - .45 * np.clip(e / .05, 0, 1); tr.L *= abaixa[:, None]
    ir = R.normal(0, 1, (int(1.5 * SR), 2)); ir = np.stack([filt(ir[:, i], "low", 3800) for i in (0, 1)], 1) * np.exp(-np.arange(len(ir)) / SR * {"serio": 3.2, "cinema": 2.6, "papel": 9}.get(som, 4.2))[:, None]; ir /= np.sqrt((ir ** 2).sum(0))
    seco = fx.L * .62; molha = np.stack([oaconvolve(seco[:, i] + vz.L[:, i] * .5, ir[:, i])[:fx.n] for i in (0, 1)], 1) * {"serio": .16, "cinema": .16, "papel": .05}.get(som, .08)
    fundo = seco + molha + tr.L * g.get("trilha_volume", 1.0); falando = np.zeros(fx.n, bool); [falando.__setitem__(slice(int(a * SR), int(z * SR)), True) for a, z in s.ps]
    db = lambda x, m=falando: 20 * np.log10(np.sqrt((x[m] ** 2).mean()) + 1e-9); alvo = g.get("folga_voz", 8.8); jan = np.hanning(int(.10 * SR)); jan /= jan.sum()
    for _ in range(3):          # o fundo abaixa só enquanto o narrador fala, até a voz ter a folga pedida em CADA fala
        for a, z in s.ps:
            m = np.zeros(fx.n, bool); m[int(a * SR):int(z * SR)] = True; falta = alvo - (db(vz.L, m) - db(fundo, m))
            if falta > .05: larga = np.convolve(m, np.ones(int(.10 * SR)), "same") > 0; fundo = fundo * (10 ** (-falta * np.convolve(larga.astype(float), jan, "same") / 20))[:, None]
    X = vz.L + fundo; f = int(g.get("sai", .30) * SR); X[-f:] *= np.linspace(1, 0, f)[:, None]
    ganho = 10 ** ((g.get("lufs", -14) - lufs(X)) / 20); base = os.path.splitext(saida)[0]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", "-af", f"volume={ganho},alimiter=limit=0.84:attack=3:release=70:level=0", "-c:a", "pcm_s16le", saida], input=X.astype(np.float32).tobytes(), check=True)
    por_fala = [round(20 * np.log10(np.sqrt((vz.L[int(a * SR):int(z * SR)] ** 2).mean()) / (np.sqrt((fundo[int(a * SR):int(z * SR)] ** 2).mean()) + 1e-9)), 1) for a, z in s.ps]
    s.medidas = dict(voz_sobre_fundo_db=float(db(vz.L) - db(fundo)), final=lufs(X * ganho), voz=lufs(vz.L * ganho), fundo=lufs(fundo * ganho)); print("som", {k: round(v, 1) for k, v in s.medidas.items()}, "por fala", [float(x) for x in por_fala]); return saida
