"""E-MUSICA (11/12, decisão do Lucas): YouTube com cama ORIGINAL na batida; Instagram/Facebook com o áudio em alta posto no
próprio app (Meta Business Suite pelo Chrome do Lucas), então a versão PT sai SEM cama (voz + efeitos).

  python3 kit/batida.py WORK [--bpm 115]
    - grava no cenas.json: "musica": "procedural:batida_<bpm>" e "musica_inicio" = deslocamento que faz as batidas
      caírem nos cortes (início de cada cena), e no meta.json: "e_musica": {"yt": "batida_<bpm>", "ig": "em_alta"}
    - imprime o erro médio cortes x batida antes/depois (ms)
  Rode ANTES do render2d (o render copia musica/musica_inicio para o events.json que o compose lê).
  O compose, com LANG pt e meta e_musica.ig == "em_alta", não põe cama (kit/compose.py).
A trilha é kit/sfx_procedural.py batida(): 100% gerada por código, sem amostra de terceiros.
"""
import json, os, sys


def erro_medio(cortes, bpm, offset):
    """Distância média (s) de cada corte até a batida mais próxima, com a música deslocada em 'offset' s."""
    beat = 60.0 / bpm
    if not cortes:
        return 0.0
    ds = []
    for c in cortes:
        fase = (c + offset) % beat
        ds.append(min(fase, beat - fase))
    return sum(ds) / len(ds)


def melhor_offset(cortes, bpm, passo=0.005):
    """Deslocamento em [0, 1 batida) que minimiza o erro médio dos cortes até a batida."""
    beat = 60.0 / bpm
    melhor = (erro_medio(cortes, bpm, 0.0), 0.0)
    k = passo
    while k < beat:
        melhor = min(melhor, (erro_medio(cortes, bpm, k), round(k, 3)))
        k += passo
    return melhor[1], melhor[0]


def aplica(work, bpm=115):
    cp = os.path.join(work, "cenas.json")
    c = json.load(open(cp, encoding="utf-8"))
    cortes = [float(cn.get("em", 0)) for cn in c.get("cenas", [])][1:]   # o 1º corte é o 0, não conta
    antes = erro_medio(cortes, bpm, float(c.get("musica_inicio") or 0))
    off, depois = melhor_offset(cortes, bpm)
    c["musica"] = f"procedural:batida_{bpm}"
    c["musica_inicio"] = off
    json.dump(c, open(cp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    mp = os.path.join(work, "meta.json")
    meta = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {}
    meta["e_musica"] = {"yt": f"batida_{bpm}", "ig": "em_alta"}
    json.dump(meta, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return len(cortes), antes, off, depois


def main(a):
    if not a:
        print(__doc__); return 2
    bpm = int(a[a.index("--bpm") + 1]) if "--bpm" in a else 115
    n, antes, off, depois = aplica(a[0], bpm)
    print(f"{n} cortes; erro médio até a batida: {antes*1000:.0f} ms -> {depois*1000:.0f} ms (musica_inicio {off} s, {bpm} BPM)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
