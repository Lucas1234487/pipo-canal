#!/usr/bin/env python3
"""Calendário das 4 redes: quantos vídeos saem por dia em cada uma, e onde há buraco ou aperto.
Pedido do Lucas, 27/12: "por que tá com um dia sem vídeo agendado?" (o TikTok tinha ficado de fora de 12 pastas).

  python3 kit/calendario.py [--dias 14] [--json]

Lê fila/*/agendado.json (blocos youtube, facebook, instagram, tiktok, repostagem e reprise). Sai com código 1 se houver buraco.
Metas por dia: 3 em cada rede; piso 2. Aperto: TikTok com menos de 2 h entre dois vídeos; Instagram com menos de 1 h."""
import argparse, glob, json, os, sys
from collections import defaultdict
from datetime import date, datetime, timedelta
FILA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fila")
REDES = ("youtube", "facebook", "instagram", "tiktok"); PISO, META = 2, 3; FOLGA = dict(tiktok=2.0, instagram=1.0)


def le():
    S = defaultdict(list)
    for f in glob.glob(FILA + "/20*/agendado.json"):
        p = os.path.basename(os.path.dirname(f))
        try: d = json.load(open(f, encoding="utf-8"))
        except Exception: print("ilegível:", p); continue
        for onde in (d, d.get("repostagem") or {}, d.get("reprise") or {}):
            for r in REDES:
                x = onde.get(r)
                for y in (x if isinstance(x, list) else [x]):
                    if not isinstance(y, dict) or "não" in (y.get("status") or ""): continue
                    h = y.get("horario") or y.get("em") or ""
                    if len(h) >= 16: S[r].append((datetime.fromisoformat(h[:16]), p))
    return S


def buracos(dias=5):
    """Buracos dos próximos dias (hoje fica de fora), para a vigia avisar. ["28/12 youtube: 1", ...]"""
    S = le(); L = [(date.today() + timedelta(k), r) for k in range(1, dias + 1) for r in REDES]
    return [f"{d:%d/%m} {r}: {n}" for d, r in L for n in [sum(t.date() == d for t, _ in S[r])] if n < PISO]


def main():
    a = argparse.ArgumentParser(); a.add_argument("--dias", type=int, default=14); a.add_argument("--json", action="store_true"); a = a.parse_args(); S = le(); hoje = date.today(); T, falhas = {}, []
    for k in range(a.dias):
        d = hoje + timedelta(k); T[d.isoformat()] = {r: sum(t.date() == d for t, _ in S[r]) for r in REDES}
        falhas += [f"{d:%d/%m} {r}: {n} vídeo(s)" for r, n in T[d.isoformat()].items() if n < PISO]
    for r, h in FOLGA.items():
        L = sorted(x for x in S[r] if x[0].date() >= hoje); falhas += [f"{r}: {p} e {q} com {(u - t).total_seconds() / 60:.0f} min entre um e outro ({t:%d/%m %Hh%M})" for (t, p), (u, q) in zip(L, L[1:]) if (u - t).total_seconds() < h * 3600]
    if a.json: print(json.dumps(dict(dias=T, falhas=falhas), ensure_ascii=False))
    else:
        print("dia     " + "  ".join(f"{r[:9]:>9}" for r in REDES)); [print(d[8:] + "/" + d[5:7] + "   " + "  ".join(f"{v[r]:>9}" for r in REDES)) for d, v in T.items()]; print("\n".join(["BURACOS E APERTOS:"] + falhas) if falhas else "sem buraco")
    return 1 if falhas else 0


if __name__ == "__main__": sys.exit(main())
