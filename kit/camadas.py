#!/usr/bin/env python3
"""Confere CAMADAS e física entre o produtor e o QA (22/12, regra do Lucas: REGRAS.md §11).

Vocabulário único (o mesmo da decupagem): CAMADA = ordem de desenho, número inteiro; MAIOR fica NA FRENTE.
"X na frente de Y" quer dizer que, onde os dois se cruzam na tela, aparece X e Y fica escondido.

Arquivos (na pasta WORK do vídeo):
  decupagem.json          o que o roteirista pediu (camada de cada elemento por trecho), se existir
  camadas_produtor.json   o que o PRODUTOR desenhou, escrito por ele ao fim do render:
      {"trechos": {"T1": {"ordem": ["ceu", "casa", "mae", "pipo", "mesa"],      # de trás para a frente
                          "apoio": {"mae": "chao", "prato": "mesa", "pipo": "chao"}}}}
  qa_camadas.json         o que o QA VIU nos quadros, escrito por ele sem abrir o camadas_produtor.json:
      {"trechos": {"T1": {"segundo": 2.1,
                          "na_frente": [["mesa", "mae"], ["pipo", "casa"]],   # [X, Y] = X na frente de Y
                          "atravessa": [], "flutuando": [], "fora_de_escala": [], "ordem_errada": []}}}
      atravessa = dois sólidos ocupando o mesmo lugar (um dentro do outro); flutuando = sem chão nem sombra de contato
      ordem_errada = o QA achou a ordem estranha mesmo batendo com o produtor (ex.: no isométrico, quem está mais
      perto da câmera tem de estar na frente). Cada item: "id" ou "id: o que se vê".

Regras (saída 1 = REPROVA, com a lista):
  - o QA cobre todos os trechos do produtor;
  - todo par "na_frente" do QA bate com a ordem do produtor; se o QA viu diferente, é REPROVA, mesmo que o QA ache
    que o vídeo pode estar certo (o mapa e o vídeo têm de falar a mesma língua);
  - a ordem do produtor bate com a camada da decupagem, quando ela existe;
  - qualquer item em atravessa, flutuando, fora_de_escala ou ordem_errada é REPROVA.
Uso: python3 kit/camadas.py WORK
"""
import json, os, sys


def _le(caminho):
    if not os.path.exists(caminho):
        return None
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def camadas_decupagem(dec):
    out = {}
    for tr in (dec or {}).get("trechos", []):
        tid = tr.get("id")
        els = tr.get("elementos", []) + tr.get("midias", [])
        out[tid] = {e["id"]: e["camada"] for e in els if isinstance(e, dict) and "id" in e and isinstance(e.get("camada"), (int, float))}
    return out


def confere(work):
    prod = _le(os.path.join(work, "camadas_produtor.json"))
    qa = _le(os.path.join(work, "qa_camadas.json"))
    dec = _le(os.path.join(work, "decupagem.json"))
    F = []
    if prod is None:
        return ["falta camadas_produtor.json (o produtor escreve a ordem de desenho de cada trecho)"]
    if qa is None:
        return ["falta qa_camadas.json (o QA escreve o que viu nos quadros, sem olhar o mapa do produtor)"]
    pt, qt, dc = prod.get("trechos", {}), qa.get("trechos", {}), camadas_decupagem(dec)
    for tid in pt:
        if tid not in qt:
            F.append(f"{tid}: o QA não conferiu este trecho")
    for tid, q in qt.items():
        seg = q.get("segundo", "?")
        ordem = pt.get(tid, {}).get("ordem")
        if ordem is None:
            F.append(f"{tid} ({seg} s): trecho visto pelo QA não existe no mapa do produtor")
            continue
        pos = {e: i for i, e in enumerate(ordem)}
        for par in q.get("na_frente", []):
            x, y = par[0], par[1]
            if x not in pos or y not in pos:
                F.append(f"{tid} ({seg} s): '{x}' ou '{y}' não está no mapa do produtor (nomes têm de ser os mesmos)")
            elif pos[x] < pos[y]:
                F.append(f"{tid} ({seg} s): o QA viu '{x}' na frente de '{y}', o produtor diz o contrário")
        for chave in ("atravessa", "flutuando", "fora_de_escala", "ordem_errada"):
            for item in q.get(chave, []):
                F.append(f"{tid} ({seg} s): {chave.replace('_', ' ')}: {item}")
    for tid, cam in dc.items():
        ordem = pt.get(tid, {}).get("ordem")
        if not ordem:
            continue
        pos = {e: i for i, e in enumerate(ordem)}
        ids = [e for e in cam if e in pos]
        for a in ids:
            for b in ids:
                if cam[a] > cam[b] and pos[a] < pos[b]:
                    F.append(f"{tid}: a decupagem põe '{a}' (camada {cam[a]}) na frente de '{b}' (camada {cam[b]}), o produtor desenhou ao contrário")
    return F


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    F = confere(sys.argv[1])
    if F:
        print("REPROVA camadas:")
        for f in F:
            print("  -", f)
        sys.exit(1)
    print("camadas OK: o QA e o produtor batem em todos os trechos")


if __name__ == "__main__":
    main()
