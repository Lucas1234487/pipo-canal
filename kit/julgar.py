#!/usr/bin/env python3
"""Julga os experimentos em andamento com um comando (ciclo 06, 02/12).

Uso:
  python3 kit/julgar.py E1 dados/ig_fb_AAAA-MM-DD.csv
  python3 kit/julgar.py E3 dados/yt_studio_AAAA-MM-DD.csv
  python3 kit/julgar.py E4 dados/yt_studio_AAAA-MM-DD.csv
  python3 kit/julgar.py E5 dados/ig_fb_AAAA-MM-DD.csv

CSV do YouTube (lido no Studio, modo avançado, aba Conteúdo, Shorts), uma linha por short:
  data,pilar,titulo,duracao_s,views,pct_visto,stayed_pct,compart,curtidas
  (data = AAAA-MM-DD da postagem; use as views de 7 dias se o short já tiver 7 dias)
CSV do Instagram (Metricool): o formato de dados/ig_fb_2026-12-02.csv (pasta,pilar,horario_local,...,ig_views,...,ig_coment,...).

As regras de cada experimento estão em docs/diretor/EXPERIMENTOS.md; aqui só a conta. O veredito vai para a
coluna "Resultado" à mão, com o número que o script imprimiu. Saída 0 sempre (é leitura).
"""
import csv, statistics as st, sys

REGRAS = {
    # id: (período inclusivo, filtro de pilar, descrição)
    "E1": (("2026-12-03", "2026-12-05"), None, "mediana de views no IG > 800 => grade da noite fica"),
    "E3": (("2026-12-03", "2026-12-07"), None, "stayed mediana >= 63 e >= 3 shorts com >= 70 (base 59,5)"),
    "E4": (("2026-12-03", "2026-12-08"), ("C", "M"), "% visto mediana dos C/M >= 80 e >= 2 C/M > 1.500 views (base 57,0 / 1.170)"),
    "E5": (("2026-12-06", "2026-12-10"), None, "mediana de views no IG sem a marca de IA vs. a do E1 (03 a 05/12)"),
}


def ler(caminho):
    return list(csv.DictReader(open(caminho, encoding="utf-8")))


def data_de(l):
    return (l.get("data") or l.get("horario_local") or l.get("pasta") or "")[:10]


def num(v):
    try:
        return float(str(v).replace(",", "."))
    except (TypeError, ValueError):
        return None


def no_periodo(linhas, ini, fim, pilares):
    return [l for l in linhas if ini <= data_de(l) <= fim and (not pilares or (l.get("pilar") or "").upper() in pilares)]


def med(xs):
    xs = [x for x in xs if x is not None]
    return (st.median(xs), len(xs)) if xs else (None, 0)


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in REGRAS:
        print(__doc__); sys.exit(2)
    eid, arq = sys.argv[1], sys.argv[2]
    (ini, fim), pil, desc = REGRAS[eid]
    L = ler(arq)
    S = no_periodo(L, ini, fim, pil)
    print(f"{eid}: {desc}\nperíodo {ini} a {fim}{' pilares ' + '/'.join(pil) if pil else ''}: {len(S)} linhas")
    if not S:
        print("SEM DADOS no período: anote o que falta e a data, não invente."); return
    if eid in ("E1", "E5"):
        m, n = med([num(l.get("ig_views")) for l in S])
        c = sum(num(l.get("ig_coment")) or 0 for l in S); v = sum(num(l.get("ig_views")) or 0 for l in S)
        print(f"IG views mediana {m} (n={n}); acima de 1.000: {sum(1 for l in S if (num(l.get('ig_views')) or 0) > 1000)}; comentários por 1.000 views {1000 * c / v if v else 0:.2f} (E2)")
        if eid == "E1":
            print("VEREDITO:", "FICA" if m and m > 800 else "VOLTA para 12h07/18h33/21h17")
        else:
            B = no_periodo(L, *REGRAS["E1"][0], None)
            mb, nb = med([num(l.get("ig_views")) for l in B])
            print(f"base E1 (03 a 05/12): mediana {mb} (n={nb}) -> diferença {None if not (m and mb) else round(m - mb)}")
    else:
        if eid == "E3":
            m, n = med([num(l.get("stayed_pct")) for l in S])
            k = sum(1 for l in S if (num(l.get("stayed_pct")) or 0) >= 70)
            print(f"stayed mediana {m} (n={n}); shorts >= 70: {k}")
            print("VEREDITO:", "SUCESSO" if m and m >= 63 and k >= 3 else ("REVERTER/AJUSTAR" if not m or m < 62.5 else "PARCIAL"))
        else:
            m, n = med([num(l.get("pct_visto")) for l in S])
            k = sum(1 for l in S if (num(l.get("views")) or 0) > 1500)
            print(f"% visto mediana {m} (n={n}); C/M acima de 1.500 views: {k}")
            if m is None:
                print("VEREDITO: sem % visto")
            elif m >= 80 and k >= 2:
                print("VEREDITO: SUCESSO (loop fica e destrava 2ª onda)")
            elif m >= 80:
                print("VEREDITO: loop fica, 2ª onda NÃO veio: próximo ciclo ataca compartilhamento")
            elif m < 70:
                print("VEREDITO: REVERTER para 25-40 s")
            else:
                print("VEREDITO: PARCIAL (70-80): ajustar o loop antes de decidir")
        vs = [num(l.get("views")) for l in S]
        print(f"views: mediana {med(vs)[0]}, máximo {max(x for x in vs if x is not None) if any(vs) else None}")


if __name__ == "__main__":
    main()
