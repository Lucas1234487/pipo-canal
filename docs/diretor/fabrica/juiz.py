"""Juiz de personagens: depois de cada episodio, qual a chance de este personagem ser um acerto?

Nota do episodio = log(views do 1o dia / mediana dos 20 videos anteriores na mesma rede),
media das redes em que ele saiu. Cada personagem tem um efeito escondido:
comum (perto de 0) ou acerto (em torno de 5 vezes o normal). So biblioteca padrao.

  python juiz.py episodios.csv     colunas: personagem,episodio,rede,views,base
"""
import csv
import math
import sys
from collections import defaultdict

CHANCE_ACERTO = 0.13  # 4 acertos em 30+ personagens (BuzzFeed Animation Lab, 2021)
COMUM = (0.0, 0.3)  # media e desvio do efeito, em log
ACERTO = (math.log(5), 0.6)
# Escolhidos depois de testar 4 combinacoes na propria simulacao. Valem so para alcance no Instagram e views
# no YouTube (la quase nada passa de 1,5x o normal); no Facebook 4 de 14 passaram de 2,7x, entao nao usar
# com Facebook ou TikTok. Num perfil que oscila muito para cima: RUIDO 1.0, PISO -9.
RUIDO = 0.7  # desvio entre episodios do mesmo personagem, em log
PISO = -0.7  # nota minima (metade do normal)
DOBRA, MATA = 0.80, 0.05


def _normal(x, media, var):
    return math.exp(-((x - media) ** 2) / (2 * var)) / math.sqrt(2 * math.pi * var)


def chance(notas, ruido=RUIDO, p=CHANCE_ACERTO, piso=PISO):
    """Chance de o personagem ser um acerto, dadas as notas dos episodios dele."""
    if not notas:
        return p
    n, media = len(notas), sum(max(x, piso) for x in notas) / len(notas)
    a = p * _normal(media, ACERTO[0], ACERTO[1] ** 2 + ruido**2 / n)
    c = (1 - p) * _normal(media, COMUM[0], COMUM[1] ** 2 + ruido**2 / n)
    return a / (a + c) if a + c else float(media > ACERTO[0] / 2)


def decide(notas, ruido=RUIDO, p=CHANCE_ACERTO, piso=PISO):
    """'dobrar', 'matar' ou 'mais um'. Nunca decide com um episodio so."""
    if len(notas) < 2:
        return "mais um"
    q = chance(notas, ruido, p, piso)
    if q >= DOBRA:
        return "dobrar"
    return "matar" if q <= MATA else "mais um"


def le(caminho):
    eps = defaultdict(lambda: defaultdict(list))
    with open(caminho, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            views, base = float(r["views"]), float(r["base"])
            if views > 0 and base > 0:
                eps[r["personagem"]][r["episodio"]].append(math.log(views / base))
    return {c: [sum(v) / len(v) for v in e.values()] for c, e in eps.items()}


if __name__ == "__main__":
    for nome, notas in sorted(le(sys.argv[1]).items(), key=lambda x: -chance(x[1])):
        media = math.exp(sum(notas) / len(notas))
        print(f"{nome}: {len(notas)} episodios, {media:.1f}x o normal, "
              f"chance de acerto {chance(notas):.0%} -> {decide(notas)}")
