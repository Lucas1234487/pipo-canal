"""Escolha às cegas do estilo (pedido do Lucas, 06/12).

O roteirista escolhe 2 estilos que combinam com a história SEM ver as notas do Lucas e roda:
    python3 kit2d/estilos/escolher.py <pasta_do_video> <estilo_a> <estilo_b>
O script fica com o de maior nota do Lucas (kit2d/estilos/notas_lucas.json; empate = o primeiro) e grava no
meta.json "estilo" e "estilos_candidatos". Só imprime o escolhido, nunca as notas.
Estilo com nota abaixo do corte (5) está em polimento: o script recusa e pede outro candidato.
"""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))


def notas():
    d = json.load(open(os.path.join(AQUI, "notas_lucas.json"), encoding="utf-8"))
    return {k: v["nota"] for k, v in d["notas"].items()}, d.get("corte", 5), d.get("sem_nota", 7)


def catalogo():
    d = json.load(open(os.path.join(AQUI, "estilos.json"), encoding="utf-8"))
    return {e["id"]: e for e in d["estilos"]}


def vencedor(a, b):
    """Devolve o estilo vencedor entre os candidatos a e b (ValueError se algum for inválido)."""
    cat = catalogo()
    ns, corte, sem = notas()
    if a == b:
        raise ValueError("escolha 2 estilos diferentes")
    for x in (a, b):
        if x not in cat:
            raise ValueError(f"'{x}' não está no catálogo (kit2d/estilos/estilos.json)")
        if not cat[x].get("implementado"):
            raise ValueError(f"'{x}' ainda não está implementado no motor")
        if ns.get(x, sem) < corte:
            raise ValueError(f"'{x}' está em polimento e não pode ser usado agora: troque por outro candidato")
    return a if ns.get(a, sem) >= ns.get(b, sem) else b


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    pasta, a, b = sys.argv[1], sys.argv[2].strip(), sys.argv[3].strip()
    try:
        v = vencedor(a, b)
    except ValueError as e:
        sys.exit(f"ERRO: {e}")
    mp = os.path.join(pasta, "meta.json")
    m = json.load(open(mp, encoding="utf-8")) if os.path.exists(mp) else {}
    m["estilo"] = v
    m["estilos_candidatos"] = [a, b]
    os.makedirs(pasta, exist_ok=True)
    json.dump(m, open(mp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"estilo escolhido: {v} (gravado em {mp}). Ajuste 'estilo_motivo' e 'acessorio_pipo' para ele.")


if __name__ == "__main__":
    main()
