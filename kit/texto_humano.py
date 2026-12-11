"""Texto com cara de gente, não de IA (11/12, aprovado pelo Lucas; vem do ig-human do reel de @nicola.om, MIT, kit/antislop/).

Duas camadas, calibradas nos nossos 14 roteiros e 14 descrições de 08 a 12/12:
- TRAVA (FALHA): vocabulário de IA ("delve", "seamless", "stop scrolling", "follow for more"...) e marcas tipográficas
  (travessão, aspas curvas, reticências de 1 caractere, espaço invisível). Todos os nossos textos de 08-12/12 tiraram 100
  nas duas: a trava não quebra nada hoje e protege de recaída (respostas do comentarista, legendas, roteiro).
- AVISO: especificidade (número, nome, lugar, data por 100 palavras) e ritmo (frases de tamanhos diferentes). Roteiros
  curtos tiram nota baixa nelas (36-72): é guia de escrita, não trava.
A abertura A2 ("não é X, é Y") é exceção conhecida: o detector conta como tique de IA, mas é a abertura de melhor
retenção nos nossos dados (G2). Ela vale na 1ª fala; no resto do texto, evite o tique.

Uso: python3 kit/texto_humano.py arquivo.txt [arquivo2.txt ...]   (0 = passa, 1 = trava)
     checa(texto) -> (falhas, avisos, notas)
"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "antislop"))
import detect as _d  # noqa: E402

_LEX = json.load(open(os.path.join(AQUI, "antislop", "slop.json"), encoding="utf-8"))
TRAVA = ("SLOP DENSITY", "FINGERPRINT")
AVISO_MIN = {"SPECIFICITY": 40.0, "BURSTINESS": 40.0}


def checa(texto, rotulo="texto"):
    falhas, avisos = [], []
    if not (texto or "").strip():
        return falhas, avisos, {}
    res, geral, _ = _d.run(texto, _LEX)
    notas = {k: round(v[0], 1) for k, v in res.items()}
    notas["GERAL"] = round(geral, 1)
    for k in TRAVA:
        if res[k][0] < 100.0:
            falhas.append(f"{rotulo}: {k.lower()} {res[k][0]:.0f}/100 ({res[k][1]}); tire as marcas de IA")
    for k, minimo in AVISO_MIN.items():
        if res[k][0] < minimo and "too short" not in res[k][1]:
            dica = ("ponha 2+ detalhes concretos (número, nome, lugar, data)" if k == "SPECIFICITY"
                    else "varie o tamanho das frases (uma curta, uma longa)")
            avisos.append(f"{rotulo}: {k.lower()} {res[k][0]:.0f}/100 ({res[k][1]}); {dica}")
    return falhas, avisos, notas


def main(arqs):
    ruim = 0
    for a in arqs:
        f, w, n = checa(open(a, encoding="utf-8").read(), os.path.basename(a))
        for x in f:
            print("FALHA ", x)
        for x in w:
            print("AVISO ", x)
        print("notas", os.path.basename(a), n)
        ruim += len(f)
    return 1 if ruim else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
