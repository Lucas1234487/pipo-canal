"""Audio dos estilos visuais: sons procedurais por nome e a cama de musica ambiente (compose.py e faixa_en.py usam o mesmo codigo).

- procedural(nome): "ambiente_<clima>" (musica sem bateria, loop de ~32 s) ou o nome de qualquer efeito de kit/sfx_procedural.py
  (pop, whoosh, folha, riscar, tesoura, alfinete, rangido, ondas...). Devolve mono float em 48 kHz.
- No events.json, "music" e os nomes de "sfx" podem ser "procedural:<nome>".
- cama(...): ganho da musica ambiente. SOB A VOZ ~ -28 dB, SEM VOZ ~ -22 dB (events["music_ambiente"] = true). Sem a marca, o ducking antigo (-20/-14 dB) continua igual.
"""
import os, sys
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
SR = 48000
GANHO_VOZ_AMB = 10 ** (-28 / 20)     # musica ambiente com voz
GANHO_LIVRE_AMB = 10 ** (-22 / 20)   # musica ambiente sem voz
GANHO_VOZ_ANTIGO, GANHO_LIVRE_ANTIGO = 0.10, 0.20
_cache = {}


def eh_procedural(nome):
    n = nome if isinstance(nome, str) else nome[0]
    return str(n).startswith("procedural:")


def procedural(nome, dur=None):
    nome = nome.split("procedural:", 1)[-1]
    if nome in _cache:
        x = _cache[nome]
    else:
        if AQUI not in sys.path:
            sys.path.insert(0, AQUI)
        import sfx_procedural as S
        if nome.startswith("trilha_"):   # "trilha_<leve|serio>_<bpm>" (E-MUSICA, 11/12: estilo pelo clima do vídeo)
            _, clima, bpm = (nome.split("_") + ["96"])[:3]
            x = S.trilha(int(bpm), 8, 0 if clima == "leve" else -3, clima)
        elif nome.startswith("batida"):   # "batida" ou "batida_<bpm>" (E-MUSICA, 11/12)
            x = S.batida(int(nome.split("_")[1]) if "_" in nome else 115)
        elif nome.startswith("ambiente"):
            x = S.trilha(96, 8, 0, nome if "_" in nome else "ambiente_leve")
        elif hasattr(S, nome) and callable(getattr(S, nome)):
            x = getattr(S, nome)()
        else:
            raise SystemExit(f"som procedural '{nome}' nao existe em kit/sfx_procedural.py")
        x = np.asarray(x, dtype=float)
        if x.ndim > 1:
            x = x.mean(axis=1)
        _cache[nome] = x
    return x.copy()


def ganhos(ambiente):
    return (GANHO_VOZ_AMB, GANHO_LIVRE_AMB) if ambiente else (GANHO_VOZ_ANTIGO, GANHO_LIVRE_ANTIGO)


def cama(mus, voice, n, E, music_gain=None):
    """Trilha em loop com ducking e silencios. Mesmo calculo do compose.py antigo; so os ganhos mudam com events['music_ambiente']."""
    if E.get("music_offset"):
        mus = mus[int(E["music_offset"] * SR):]
    g = float(E.get("music_gain", 1.0)) if music_gain is None else music_gain
    bed = np.tile(mus, int(np.ceil(n / len(mus))))[:n] * g
    k = int(0.25 * SR)
    env = np.convolve(np.abs(voice), np.ones(k) / k, mode="same")
    g_voz, g_livre = ganhos(E.get("music_ambiente"))
    duck = np.convolve(np.where(env > 0.01, g_voz, g_livre), np.ones(k) / k, mode="same")
    tt = np.arange(n) / SR
    gate = np.ones(n)
    for a, b in (E.get("music_gaps") or ([E["music_gap"]] if E.get("music_gap") else [])):
        gate[(tt > a) & (tt < b)] = 0.0
        r = (tt >= b) & (tt < b + 0.8); gate[r] = (tt[r] - b) / 0.8
    gate = np.convolve(gate, np.ones(480) / 480, mode="same")
    return bed * duck * gate
