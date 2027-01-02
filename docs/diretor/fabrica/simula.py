"""Quanto cada regra de teste acerta e erra, com personagens inventados no computador.

Nao usa a parte 4 nem dado nenhum de terceiros: so as suposicoes do juiz.py.
  python simula.py
"""
import json
import math
import random
import statistics
from pathlib import Path

import juiz

CORTE = math.log(3000 / 1100)  # regra escrita para 12/01: episodio acima de ~2,7x o normal
ALVO = math.log(3)  # "acerto de verdade" na simulacao: efeito real de 3x ou mais


def nosso_barulho():
    """Desvios reais dos nossos videos (alcance no Instagram e views no YouTube, sem os em ingles)."""
    dados = Path(__file__).resolve().parents[3] / "dados"
    voz = {v["video"]: str(v.get("voz", "")) for v in map(json.loads, open(dados / "videos.jsonl", encoding="utf-8"))}
    ordem, lidos = {"72h": 0, "24h": 1, "7d": 2}, {}
    for m in map(json.loads, open(dados / "metricas.jsonl", encoding="utf-8")):
        campo = {"youtube": "views", "instagram": "alcance"}.get(m["rede"])
        x, j = m["metricas"].get(campo) if campo else None, m.get("janela")
        if x and j in ordem and not voz.get(m["video"], "").startswith("en"):
            chave = (m["video"], m["rede"])
            if chave not in lidos or ordem[j] < lidos[chave][0]:
                lidos[chave] = (ordem[j], x)
    saida = []
    for rede in ("youtube", "instagram"):
        v = [math.log(x) for (_, r), (_, x) in lidos.items() if r == rede]
        meio = statistics.median(v)
        saida += [x - meio for x in v]
    return saida


def nota(rng, efeito, ruido):
    """Um episodio: efeito do personagem mais o barulho (numero = curva normal; lista = sorteio do nosso)."""
    return efeito + (rng.choice(ruido) if isinstance(ruido, list) else rng.gauss(0, ruido))


def dp(ruido):
    return statistics.pstdev(ruido) if isinstance(ruido, list) else ruido


def sigma(ruido):
    """O juiz usa a calibragem do nosso canal quando o barulho e o nosso; senao, o desvio do barulho."""
    return juiz.RUIDO if isinstance(ruido, list) else ruido


def piso(ruido):
    return juiz.PISO if isinstance(ruido, list) else -9


def mundo(rng, n, p):
    return [rng.gauss(*(juiz.ACERTO if rng.random() < p else juiz.COMUM)) for _ in range(n)]


def atual(efeitos, orcamento, rng, ruido, p):
    """Cada personagem faz 4 episodios; vence se 2 passam do corte."""
    return [i for i, e in enumerate(efeitos) if sum(nota(rng, e, ruido) >= CORTE for _ in range(4)) >= 2]


def igual_com_juiz(efeitos, orcamento, rng, ruido, p):
    return [i for i, e in enumerate(efeitos)
            if juiz.chance([nota(rng, e, ruido) for _ in range(4)], sigma(ruido), p, piso(ruido)) >= juiz.DOBRA]


def funil(efeitos, orcamento, rng, ruido, p):
    """Um piloto para cada; o resto do orcamento vai para quem tem mais chance (sorteio de Thompson)."""
    notas = [[nota(rng, e, ruido)] for e in efeitos]
    for _ in range(orcamento - len(efeitos)):
        vivos = [i for i, v in enumerate(notas) if juiz.decide(v, sigma(ruido), p, piso(ruido)) == "mais um" and len(v) < 8]
        if not vivos:
            break
        i = max(vivos, key=lambda i: rng.betavariate(1 + 8 * juiz.chance(notas[i], sigma(ruido), p, piso(ruido)),
                                                      1 + 8 * (1 - juiz.chance(notas[i], sigma(ruido), p, piso(ruido)))))
        notas[i].append(nota(rng, efeitos[i], ruido))
    return [i for i, v in enumerate(notas) if juiz.decide(v, sigma(ruido), p, piso(ruido)) == "dobrar"]


def mede(regra, n, orcamento, ruido=1.0, p=juiz.CHANCE_ACERTO, rodadas=4000, semente=0):
    """(chance de achar um acerto de verdade, chance de eleger um falso) por rodada."""
    rng = random.Random(semente)
    achou = falso = 0
    for _ in range(rodadas):
        efeitos = mundo(rng, n, p)
        eleitos = regra(efeitos, orcamento, rng, ruido, p)
        achou += any(efeitos[i] >= ALVO for i in eleitos)
        falso += any(efeitos[i] < ALVO for i in eleitos)
    return achou / rodadas, falso / rodadas


PLANOS = [
    ("regra de 12/01: 3 personagens x 4", atual, 3, 12),
    ("3 personagens x 4, com juiz", igual_com_juiz, 3, 12),
    ("6 pilotos + juiz, 12 videos", funil, 6, 12),
    ("8 pilotos + juiz, 24 videos", funil, 8, 24),
    ("12 pilotos + juiz, 36 videos", funil, 12, 36),
]

if __name__ == "__main__":
    for ruido in (nosso_barulho(), 1.0):
        nome_ruido = "do nosso canal" if isinstance(ruido, list) else str(ruido)
        for p in (0.05, 0.13, 0.25):
            print(f"\nruido {nome_ruido} (desvio {dp(ruido):.2f}) | chance de um personagem ser acerto {p:.0%}")
            for nome, regra, n, orc in PLANOS:
                a, f = mede(regra, n, orc, ruido, p)
                print(f"  {nome:36s} acha {a:5.0%} | elege falso {f:5.0%}")
