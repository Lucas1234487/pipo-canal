"""Assinatura sonora da Pipo, o "tum, pim" (R80; escolhida pelo Lucas em 19/12/2026, 14:32: Q110_inv100_x1.5).

Grave de madeira (392 Hz) que segura um pouco, e o "pim" em 1760 Hz: uma gota subindo e a mesma gota invertida
100 ms depois (escala 1,5). Tudo por código, grátis e sem licença de terceiros.

Onde toca (R80): no primeiro segundo de TODO short (cortes dos longos e extras), por cima do vídeo já rolando, e
quando a Pipo aparece no fundo do vídeo (events "pipo_fundo_s"). Nos longos é opcional ("som_pipo_longo": true).
O kit/compose.py e o kit/faixa_en.py aplicam sozinhos; "sem_som_pipo": true no events.json desliga (só com motivo).

  python3 kit/som_pipo.py            -> regrava assets/som/pipo_tum_pim.wav
"""
import os, sys, wave

import numpy as np

SR_GERA = 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(os.path.dirname(AQUI), "assets", "som", "pipo_tum_pim.wav")
GANHO = 0.6          # ganho na mixagem, antes da normalização final do compose
EM_SHORT = 0.0       # segundo em que toca no short


def _env(n, a=0.005, r=0.25):
    t = np.arange(n) / SR_GERA
    return np.minimum(1, t / a) * np.exp(-t / r)


def _tom(f, d, timbre, r):
    n = int(SR_GERA * d); t = np.arange(n) / SR_GERA
    if timbre == "madeira":
        s = np.sin(2 * np.pi * f * t) + 0.6 * np.sin(2 * np.pi * 2.01 * f * t) * np.exp(-t / 0.02)
    elif timbre == "gota":
        fi = f * (1 + 0.6 * np.exp(-t / 0.015)); s = np.sin(2 * np.pi * np.cumsum(fi) / SR_GERA)
    else:
        s = np.sin(2 * np.pi * f * t)
    return s * _env(n, r=r)


def _mix(parts, total):
    out = np.zeros(int(SR_GERA * total))
    for at, s, g in parts:
        i = int(SR_GERA * at); out[i:i + len(s)] += g * s[:len(out) - i]
    return out / (np.max(np.abs(out)) * 1.12)


def gera(ms=100, s=1.5, f=1760):
    """Amostras float (44,1 kHz) do som escolhido. Mesma conta de previas/som/scripts_variacoes/q.py."""
    nz = lambda x: x / np.max(np.abs(x))
    gd = 0.42 * s; gap = 0.32 * s; pd = 0.16 * s
    g = _tom(392, gd + 0.15, "madeira", r=gd * 0.6)
    n = int(SR_GERA * (pd + 0.12)); t = np.arange(n) / SR_GERA
    inv = nz(_tom(f, pd + 0.12, "gota", r=pd * 0.45)[::-1])
    fi = f * (1 - 0.4 * np.exp(-t / (0.015 * s)))
    sub = nz(np.sin(2 * np.pi * np.cumsum(fi) / SR_GERA) * _env(n, r=pd * 0.3))
    parts = [(0, g, 1.0), (gap, sub, 0.85 / 2 * 1.6), (gap + ms * s / 1000, inv, 0.85 / 2 * 1.6)]
    x = _mix(parts, gap + pd + 0.35 * s)
    return np.concatenate([x, np.zeros(int(0.15 * SR_GERA))])


def grava(caminho=ASSET):
    y = (gera() * 32767).astype(np.int16)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with wave.open(caminho, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR_GERA); w.writeframes(y.tobytes())
    return caminho


def momentos(E, formato="9:16"):
    """Segundos em que o som toca: 0 s em todo short (9:16), mais cada "pipo_fundo_s". Longo só com som_pipo_longo."""
    if E.get("sem_som_pipo"):
        return []
    fundo = [float(x) for x in (E.get("pipo_fundo_s") or []) if isinstance(x, (int, float))]
    if formato == "9:16":
        return sorted({EM_SHORT, *fundo})
    return sorted(set(fundo)) if E.get("som_pipo_longo") or fundo else []


if __name__ == "__main__":
    print(grava(sys.argv[1] if len(sys.argv) > 1 else ASSET))
