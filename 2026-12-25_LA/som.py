"""Mixagem PT: mesma conta do kit (kit/faixa_en.py fundo e voz), com a narração da pasta. Grava /tmp/la/mix.wav."""
import sys, json, numpy as np; sys.path.insert(0, "/home/claude/pipo-canal/kit"); import faixa_en as X
T = json.load(open("timing.json")); E = json.load(open("events.json")); n = round(E["N"] / 30 * X.SR); v = X.voz([X.rd(f"aud/l{l['i']}.wav") for l in T["lines"]], [l["start"] for l in T["lines"]], n); o = X.fundo(E, v, n) + v; X.wr("/tmp/la/mix.wav", o / np.abs(o).max() * .9); print(n / X.SR)
