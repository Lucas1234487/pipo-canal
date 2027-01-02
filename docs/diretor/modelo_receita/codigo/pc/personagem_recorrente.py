"""Elemento proprio recorrente (nome de personagem, bordao) ajuda ou nao? Base publica do TikTok, so partes 0 a 3.

  python personagem_recorrente.py        (usa o que o estouro_base.py ja baixou em pipo_ml/estouro)

Marca propria = palavra que quase so um canal usa e que ele repete. E um substituto FRACO para "personagem":
pode ser erro de digitacao ou nome de lugar (conferir os exemplos), e nao pega personagem que so aparece na imagem.
O grupo "manteve" e puxado para cima: o canal continua usando o que deu certo. Serve de pista, nao de chance real.
Baseline = mediana dos 20 videos anteriores a 1a aparicao. A parte 4 (trancada) nunca e lida nos resultados."""
import json
import math
import os
import pickle
import re
import sys
from collections import Counter, defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from estouro_base import GEN, Base, cam  # noqa: E402

PALAVRA = re.compile(r"[^\W\d_]{4,}")
MAX_CANAIS, EPISODIOS = 3, 12
SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "resultados", "personagem_recorrente.json")


def palavras(desc, tela, tags):
    texto = re.sub(r"https?://\S+|@\S+", " ", f"{tela} {desc} {' '.join(tags)}".lower())
    return {p for p in PALAVRA.findall(texto) if not GEN.match(p)}


def eventos(ini, fold, fin, textos):
    """Por canal, a 1a marca mantida (4+ usos) e a 1a largada (2 ou 3), com pelo menos 10 videos antes.
    Separadas para um erro de digitacao repetido nao esconder o nome que o canal de fato usou."""
    canais = [(a, z) for a, z in zip(ini[:-1], ini[1:]) if fold[a] < 4]
    toks = {a: [palavras(*(t[i] for t in textos)) for i in range(a, z)] for a, z in canais}
    usam = Counter(p for v in toks.values() for p in set().union(*v))
    for a, z in canais:
        onde = defaultdict(list)
        for k, s in enumerate(toks[a]):
            for p in s:
                if usam[p] <= MAX_CANAIS:
                    onde[p].append(k)
        cand = sorted((v[0], -len(v), p) for p, v in onde.items() if v[0] >= 10 and len(v) >= 2)
        for grupo in ([c for c in cand if -c[1] >= 4], [c for c in cand if -c[1] < 4]):
            if grupo:
                yield from evento(a, fin, onde, grupo[0][0], grupo[0][2])


def evento(a, fin, onde, inicio, marca):
    antes = fin[a + max(0, inicio - 20):a + inicio]
    antes = antes[np.isfinite(antes)]
    if len(antes) < 10 or np.median(antes) < 100:
        return
    base = float(np.median(antes))
    com = [a + k for k in onde[marca][:EPISODIOS]]
    sem = [i for i in range(com[0], com[-1] + 1) if i - a not in set(onde[marca])]
    nota = lambda ids: [math.log((fin[i] + 1) / base) for i in ids if np.isfinite(fin[i])]
    y = nota(com)
    if len(y) >= 2:
        yield dict(marca=marca, usos=len(onde[marca]), com=y, sem=nota(sem))


def resume(ev):
    r = {}
    for nome, grupo in (("largou (2 ou 3 usos)", [e for e in ev if e["usos"] < 4]),
                        ("manteve (4 ou mais)", [e for e in ev if e["usos"] >= 4])):
        if not grupo:
            continue
        med = np.array([np.median(e["com"]) for e in grupo])
        par = [np.median(e["com"]) - np.median(e["sem"]) for e in grupo if e["sem"]]
        cedo = [e for e in grupo if len(e["com"]) >= 4 and min(e["com"][:2]) >= math.log(2.7)]
        r[nome] = dict(
            canais=len(grupo),
            pegou_3x=float(np.mean(med >= math.log(3))),
            nao_somou=float(np.mean(med <= 0)),
            contra_sem_a_marca_vezes=float(math.exp(np.median(par))) if par else None,
            desvio_entre_episodios=float(np.median([np.std(e["com"]) for e in grupo])),
            dois_primeiros_fortes=len(cedo),
            destes_o_resto_seguiu_2x=float(np.mean([np.median(e["com"][2:]) >= math.log(2) for e in cedo])) if cedo else None,
            vezes_por_episodio=[round(math.exp(float(np.median([e["com"][k] for e in grupo if len(e["com"]) > k]))), 2)
                                for k in range(EPISODIOS) if any(len(e["com"]) > k for e in grupo)],
        )
    return r


def main():
    B = Base()
    A = np.load(cam("alvo.npz"))
    textos = pickle.load(open(cam("txt.pkl"), "rb"))
    ev = list(eventos(B.ini, A["fold"], A["fin"].astype(np.float64), textos))
    saida = dict(partes="0 a 3", eventos=len(ev), grupos=resume(ev),
                 exemplos=[e["marca"] for e in sorted(ev, key=lambda e: -np.median(e["com"]))[:30]])
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    with open(SAIDA, "w", encoding="utf-8") as f:
        json.dump(saida, f, ensure_ascii=False, indent=1)
    print(json.dumps(saida, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
