#!/usr/bin/env python3
"""Painel local do Órion do PipoPop: uma página só, gerada dos arquivos do repo (sem rede, sem banco).

Uso (da raiz; no Windows, python):
  python3 orion/plugin/scripts/painel.py [--saida orion/painel/index.html]
Abra o arquivo no navegador. Seções: Agora, Fila da semana, Números (views 24 h por vídeo e rede), Precisa de você
(pendências e decisões abertas), Agentes (ao vivo e gerentes), Lições do Órion.
Nada de segredo entra aqui: só o que já está no git e o estado local do Órion.
"""
import argparse
import html
import json
import os
import re
import sys
from collections import defaultdict

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "hooks"))
sys.path.insert(0, AQUI)
from comum import RAIZ, agora, hoje, ler_json  # noqa: E402
import licoes  # noqa: E402
from orion import ler, linhas_tabela  # noqa: E402

e = html.escape


def secao_md(texto, titulo):
    m = re.search(rf"^## {re.escape(titulo)}.*?$(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return m.group(1).strip() if m else ""


def tabela_md(linhas):
    if not linhas:
        return "<p class=v>nada</p>"
    out = ["<table>"]
    for i, l in enumerate(linhas):
        cel = [c.strip() for c in l.strip().strip("|").split("|")]
        tag = "th" if i == 0 and l.startswith("| pasta") else "td"
        out.append("<tr>" + "".join(f"<{tag}>{e(c)}</{tag}>" for c in cel) + "</tr>")
    return "\n".join(out + ["</table>"])


def numeros():
    por = defaultdict(dict)
    try:
        with open(os.path.join(RAIZ, "dados", "metricas.jsonl"), encoding="utf-8") as f:
            for linha in f:
                try:
                    m = json.loads(linha)
                except ValueError:
                    continue
                if m.get("janela") == "24h":
                    por[m.get("video")][m.get("rede")] = (m.get("metricas") or {}).get("views")
    except OSError:
        return "<p class=v>sem dados/metricas.jsonl</p>"
    vids = sorted(por)[-12:]
    redes = ["youtube", "instagram", "facebook"]
    out = ["<table><tr><th>vídeo</th>" + "".join(f"<th>{r} 24 h</th>" for r in redes) + "</tr>"]
    for v in reversed(vids):
        out.append(f"<tr><td>{e(str(v))}</td>" + "".join(f"<td class=n>{e(str(por[v].get(r, '-')))}</td>" for r in redes) + "</tr>")
    return "\n".join(out + ["</table>"])


def gerar():
    estado = ler("docs/diretor/ESTADO.md")
    agora_txt = secao_md(estado, "Agora")
    fila = [l for l in secao_md(estado, "Fila").splitlines() if l.startswith("| ") and "---" not in l]
    pend = linhas_tabela(ler("docs/diretor/PENDENTE_LUCAS.md"))
    dec = [l for l in linhas_tabela(ler("docs/diretor/DECISOES_LUCAS.md")) if re.search(r"\|\s*aberta\s*\|\s*$", l, re.I)]
    vivo = ler_json("vivo.json", {}).get("agentes", {})
    hoje_ags = sorted((v for v in vivo.values() if str(v.get("inicio", ""))[:10] == hoje()), key=lambda v: v.get("inicio", ""))
    ger = [s for s in ler_json("sessoes.json", {}).get("sessoes", []) if s.get("status") == "ativo"]
    ls = licoes.ativas()

    def lista(itens):
        return "<ul>" + "".join(f"<li>{x}</li>" for x in itens) + "</ul>" if itens else "<p class=v>nada</p>"

    precisa = [e(re.sub(r"\s*\|\s*", " · ", l.strip("| ")))[:400] for l in pend + dec]
    ags = [f"<b>{e(str(v.get('tipo')))}</b> <span class={'r' if v.get('status') == 'rodando' else 'v'}>"
           f"{e(str(v.get('status')))}</span> {e(str(v.get('inicio', ''))[11:16])}" for v in hoje_ags]
    ags += [f"Gerente <b>{e(s['pasta'])}</b> (id {e(str(s['id']))})" for s in ger]
    lic = [f"<b>{e(l['id'])}</b> {e(l['regra'])}" + (f" <span class=r>reincidiu {l['reincidencias']}x</span>" if l.get("reincidencias") else "") for l in ls]
    return f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Órion · PipoPop</title>
<style>
body{{margin:0;font:15px/1.45 system-ui,sans-serif;color:#e8eef7;background:linear-gradient(160deg,#05070d 0%,#0b1630 55%,#13284f 100%);min-height:100vh}}
main{{max-width:980px;margin:0 auto;padding:20px}}
h1{{font-size:22px;margin:0 0 4px}} h2{{font-size:15px;text-transform:uppercase;letter-spacing:.08em;color:#8fb4ff;margin:0 0 8px}}
.card{{background:rgba(255,255,255,.05);border:1px solid rgba(143,180,255,.18);border-radius:14px;padding:14px 16px;margin:14px 0}}
table{{border-collapse:collapse;width:100%;font-size:13px}} td,th{{padding:4px 6px;border-bottom:1px solid rgba(255,255,255,.08);text-align:left;vertical-align:top}}
th{{color:#9fb3d6;font-weight:600}} .n{{text-align:right;font-variant-numeric:tabular-nums}} .v{{color:#7f8ca3}} .r{{color:#ffcf5c}}
ul{{margin:0;padding-left:18px}} li{{margin:3px 0}} .sub{{color:#9fb3d6;font-size:13px}}
</style></head><body><main>
<h1>🌽 Órion · PipoPop</h1><div class=sub>gerado {agora():%d/%m %H:%M} · ESTADO de docs/diretor/ESTADO.md · rode painel.py de novo para atualizar</div>
<div class=card><h2>Agora</h2>{lista([e(l.lstrip('- ')) for l in agora_txt.splitlines() if l.strip()])}</div>
<div class=card><h2>Precisa de você</h2>{lista(precisa)}</div>
<div class=card><h2>Fila da semana</h2>{tabela_md(fila)}</div>
<div class=card><h2>Números (views nas primeiras 24 h)</h2>{numeros()}</div>
<div class=card><h2>Agentes hoje</h2>{lista(ags)}</div>
<div class=card><h2>Lições do Órion</h2>{lista(lic)}</div>
</main></body></html>
"""


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--saida", default=os.path.join(RAIZ, "orion", "painel", "index.html"))
    a = p.parse_args(argv)
    os.makedirs(os.path.dirname(a.saida), exist_ok=True)
    with open(a.saida, "w", encoding="utf-8") as f:
        f.write(gerar())
    print(a.saida)


if __name__ == "__main__":
    main()
