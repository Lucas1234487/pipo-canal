#!/usr/bin/env python3
"""Base de lições do Órion do PipoPop: o sucessor herda os erros já cometidos sem reler conversas.

Uso (da raiz do repo; no Windows, python):
  python3 orion/plugin/scripts/licoes.py add --tema T --problema P --regra R [--citacao "…"] [--origem O]
  python3 orion/plugin/scripts/licoes.py reincidiu --id L003 [--citacao "…"]
  python3 orion/plugin/scripts/licoes.py garantir --id L003 --guarda "guard.py shell" [--teste "nome do caso"]
  python3 orion/plugin/scripts/licoes.py aposentar --id L003
  python3 orion/plugin/scripts/licoes.py listar [--status ativa|garantida|aposentada|todas]
  python3 orion/plugin/scripts/licoes.py injetar          (o texto que o gancho põe no começo da sessão)

Estados: ativa (entra no contexto), garantida (uma guarda com teste cumpre; sai do contexto), aposentada.
Entram no contexto no máximo N (config licoes_no_contexto), reincidentes primeiro.
Arquivo: orion/estado/licoes.json (vai para o git: é a memória do Órion entre máquinas).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hooks"))
from comum import config, gravar_json, hoje, ler_json, trava  # noqa: E402

ARQ = "licoes.json"


def carregar():
    return ler_json(ARQ, {"licoes": []})


def achar(d, lid):
    for l in d["licoes"]:
        if l["id"].upper() == lid.upper():
            return l
    sys.exit(f"lição {lid} não existe")


def proximo_id(d):
    n = max([int(l["id"][1:]) for l in d["licoes"] if l["id"][1:].isdigit()] or [0]) + 1
    return f"L{n:03d}"


def add(a):
    with trava("licoes.lock"):
        d = carregar()
        for l in d["licoes"]:
            if l["status"] != "aposentada" and l["regra"].strip().lower() == a.regra.strip().lower():
                sys.exit(f"já existe {l['id']} com essa regra: use reincidiu --id {l['id']}")
        l = {"id": proximo_id(d), "tema": a.tema, "problema": a.problema, "regra": a.regra,
             "citacao": a.citacao or "", "origem": a.origem or "conversa", "status": "ativa",
             "reincidencias": 0, "criada": hoje(), "atualizada": hoje()}
        d["licoes"].append(l)
        gravar_json(ARQ, d)
    print(f"{l['id']} ativa: {l['regra']}")


def reincidiu(a):
    with trava("licoes.lock"):
        d = carregar()
        l = achar(d, a.id)
        l["reincidencias"] = int(l.get("reincidencias") or 0) + 1
        l["status"] = "ativa"
        l["atualizada"] = hoje()
        if a.citacao:
            l["citacao"] = a.citacao
        gravar_json(ARQ, d)
    print(f"{l['id']} reincidiu ({l['reincidencias']}x): volta a ativa. Vale virar guarda com teste?")


def mudar_status(a, status):
    with trava("licoes.lock"):
        d = carregar()
        l = achar(d, a.id)
        l["status"] = status
        l["atualizada"] = hoje()
        if status == "garantida":
            l["guarda"] = a.guarda
            if a.teste:
                l["teste"] = a.teste
        gravar_json(ARQ, d)
    print(f"{l['id']} -> {status}")


def ativas():
    ls = [l for l in carregar()["licoes"] if l["status"] == "ativa"]
    ls.sort(key=lambda l: (-int(l.get("reincidencias") or 0), l.get("atualizada", "")), reverse=False)
    return ls[: int(config().get("licoes_no_contexto") or 12)]


def texto_injetar():
    ls = ativas()
    if not ls:
        return ""
    linhas = ["Lições ativas do Órion (erros que já aconteceram; não repita):"]
    for l in ls:
        rein = f" [reincidiu {l['reincidencias']}x]" if l.get("reincidencias") else ""
        linhas.append(f"- {l['id']} ({l['tema']}){rein}: {l['regra']}")
    return "\n".join(linhas)


def listar(a):
    for l in carregar()["licoes"]:
        if a.status in ("todas", l["status"]):
            print(f"{l['id']} [{l['status']}] ({l['tema']}) {l['regra']}" + (f"  · reincidiu {l['reincidencias']}x" if l.get("reincidencias") else ""))


def main(argv=None):
    p = argparse.ArgumentParser(description="Lições do Órion do PipoPop")
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("add")
    x.add_argument("--tema", required=True)
    x.add_argument("--problema", required=True)
    x.add_argument("--regra", required=True)
    x.add_argument("--citacao")
    x.add_argument("--origem")
    x = s.add_parser("reincidiu")
    x.add_argument("--id", required=True)
    x.add_argument("--citacao")
    x = s.add_parser("garantir")
    x.add_argument("--id", required=True)
    x.add_argument("--guarda", required=True)
    x.add_argument("--teste")
    x = s.add_parser("aposentar")
    x.add_argument("--id", required=True)
    x = s.add_parser("listar")
    x.add_argument("--status", default="ativa")
    s.add_parser("injetar")
    a = p.parse_args(argv)
    if a.cmd == "add":
        add(a)
    elif a.cmd == "reincidiu":
        reincidiu(a)
    elif a.cmd == "garantir":
        mudar_status(a, "garantida")
    elif a.cmd == "aposentar":
        mudar_status(a, "aposentada")
    elif a.cmd == "listar":
        listar(a)
    elif a.cmd == "injetar":
        print(texto_injetar())


if __name__ == "__main__":
    main()
