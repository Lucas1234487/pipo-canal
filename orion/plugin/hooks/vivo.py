#!/usr/bin/env python3
"""Agentes ao vivo para o painel (SubagentStart / SubagentStop). Nunca bloqueia, nunca imprime decisão.

Uso: python3 vivo.py inicio|fim   (JSON do gancho no stdin)
Grava orion/estado/vivo.json: {"agentes": {<agent_id>: {tipo, sessao, inicio, fim, status}}}; guarda só hoje e ontem.
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import entrada, gravar_json, iso, ler_json, log, trava  # noqa: E402


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else ""
    e = entrada()
    aid = str(e.get("agent_id") or "")
    if not aid or modo not in ("inicio", "fim"):
        return
    try:
        with trava("vivo.lock"):
            d = ler_json("vivo.json", {})
            ags = d.setdefault("agentes", {})
            a = ags.setdefault(aid, {"tipo": e.get("agent_type") or "?", "sessao": e.get("session_id"), "inicio": iso()})
            if modo == "inicio":
                a["status"] = "rodando"
            else:
                a["status"] = "terminou"
                a["fim"] = iso()
            corte = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
            for k in [k for k, v in ags.items() if str(v.get("inicio", ""))[:10] < corte]:
                del ags[k]
            gravar_json("vivo.json", d)
    except Exception as erro:  # noqa: BLE001
        log("vivo", "erro", str(erro))


if __name__ == "__main__":
    main()
