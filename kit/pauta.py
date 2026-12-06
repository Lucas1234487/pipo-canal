"""Banco de pautas fortes do H e do C (pedido do Lucas, 02/12). Regras em docs/sistema/09_BANCO_DE_PAUTAS.md.

Duas trilhas, nunca uma no lugar da outra:
- M = atualidade: o G1 pesquisa todo dia o assunto do momento (não passa por aqui).
- H e C = banco: temas que já provaram que prendem (terror, lendas, mitologia, mistério real, "e se", filme x verdade).

Uso:
  python3 kit/pauta.py proximas [--dias 3] [--de AAAA-MM-DD]   # o que H e C fazem nos próximos dias (rotação)
  python3 kit/pauta.py livres                                   # quantas pautas livres por família (< 2 = G1 reabastece)
  python3 kit/pauta.py usar <id> <AAAA-MM-DD>                   # marca a pauta como usada (no dia em que o vídeo entra na fila)
  python3 kit/pauta.py add '<json>'                             # pauta nova no banco (mesmos campos das outras)
  python3 kit/pauta.py checa <pasta> [--pilar H|C]              # roteiro.json tem o bloco "pauta" e passa no filtro
Saída de checa: 0 = passa, 1 = FALHA (o kit/gancho.py também chama isto para H e C).
"""
import json, os, sys
from datetime import date, timedelta

KIT = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(KIT, ".."))
BANCO = os.path.join(RAIZ, "dados", "banco_pautas.jsonl")

# ordem = desempate quando duas famílias estão paradas há o mesmo tempo
FAMILIAS = {
    "H": ["H-REGRAS", "H-MITO", "H-MISTERIO", "H-MUNDO", "H-LENDA", "H-CLASSICO", "H-RELEITURA"],
    "C": ["C-ESE", "C-TELA", "C-MITO", "C-CORPO", "C-MISTERIO", "C-PARADOXO", "C-COTIDIANO"],
}
JANELA = {"H": 3, "C": 2}          # não repetir a família dos últimos N vídeos do pilar
CRITERIOS = ("aposta", "provado", "nome", "bar", "virada")   # 0 a 2 cada; ver 09_BANCO_DE_PAUTAS.md §3
MINIMO = 7
OBRIGATORIOS = ("aposta", "provado")   # zero em qualquer um destes reprova, mesmo com 7


def carregar(caminho=BANCO):
    if not os.path.exists(caminho):
        return []
    return [json.loads(l) for l in open(caminho, encoding="utf-8") if l.strip()]


def salvar(pautas, caminho=BANCO):
    with open(caminho, "w", encoding="utf-8") as f:
        for p in pautas:
            f.write(json.dumps(p, ensure_ascii=False) + "\n")


def historico(pautas, pilar):
    """Famílias usadas no pilar, da mais antiga para a mais recente."""
    us = sorted((p["usada"], p["familia"]) for p in pautas if p.get("pilar") == pilar and p.get("usada"))
    return [f for _, f in us]


def escolher(pautas, pilar, hist):
    livres = {}
    for p in pautas:
        if p.get("pilar") == pilar and not p.get("usada"):
            livres.setdefault(p["familia"], []).append(p)
    recentes = hist[-JANELA[pilar]:]
    # C: o "e se" volta sempre que não apareceu nos 2 últimos C (pedido do Lucas: mundos com regra)
    if pilar == "C" and "C-ESE" not in recentes and livres.get("C-ESE"):
        return livres["C-ESE"][0]
    ordem = FAMILIAS[pilar]

    def parada(f):   # quantos vídeos desde o último uso (nunca usada = infinito)
        return len(hist) - max(i for i, x in enumerate(hist) if x == f) if f in hist else 10 ** 6

    cands = [f for f in ordem if livres.get(f) and f not in recentes] or [f for f in ordem if livres.get(f)]
    if not cands:
        return None
    f = max(cands, key=lambda x: (parada(x), -ordem.index(x)))
    return livres[f][0]


def proximas(pautas, dias=3, de=None):
    de = de or date.today() + timedelta(days=1)
    pautas = [dict(p) for p in pautas]
    out = []
    for d in range(dias):
        dia = (de + timedelta(days=d)).isoformat()
        for pilar in ("H", "C"):
            p = escolher(pautas, pilar, historico(pautas, pilar))
            if p:
                p["usada"] = dia + "~"   # só na simulação
            out.append((dia, pilar, p))
    return out


def livres(pautas):
    cont = {f: 0 for fs in FAMILIAS.values() for f in fs if f != "C-COTIDIANO"}
    for p in pautas:
        if not p.get("usada") and p["familia"] in cont:
            cont[p["familia"]] += 1
    return cont


def checa_roteiro(r, pilar, pautas=None):
    """Bloco "pauta" do roteiro.json: {"id", "familia", "atencao": {aposta, provado, nome, bar, virada}}."""
    falhas, avisos, oks = [], [], []
    pilar = (pilar or "").upper()
    if pilar not in ("H", "C"):
        return falhas, avisos, oks
    b = r.get("pauta")
    if not isinstance(b, dict):
        return ["roteiro.json sem bloco \"pauta\" (id, familia, atencao): H e C saem do banco, ver docs/sistema/09_BANCO_DE_PAUTAS.md"], avisos, oks
    fam = b.get("familia")
    if fam not in FAMILIAS[pilar]:
        falhas.append(f"familia '{fam}' não é do pilar {pilar} ({', '.join(FAMILIAS[pilar])})")
    a = b.get("atencao") or {}
    notas = {k: a.get(k) for k in CRITERIOS}
    if any(not isinstance(v, (int, float)) or not 0 <= v <= 2 for v in notas.values()):
        falhas.append(f"atencao precisa das 5 notas de 0 a 2: {', '.join(CRITERIOS)}")
    else:
        tot = sum(notas.values())
        zeros = [k for k in OBRIGATORIOS if notas[k] == 0]
        if tot < MINIMO or zeros:
            falhas.append(f"pauta MORNA: atenção {tot}/10 (mínimo {MINIMO})" + (f", zero em {zeros}" if zeros else "") +
                          ": troque a pauta (a sopa de pedra daria 2/10, o cão de Gelert 4/10)")
        else:
            oks.append(f"atenção {tot}/10")
    if pilar == "C" and fam == "C-COTIDIANO":
        avisos.append("C-COTIDIANO: no máximo 1 a cada 3 C; o resto vem das famílias fortes do banco")
    if pautas is None:
        pautas = carregar()
    pid = b.get("id", "")
    ids = {p["id"]: p for p in pautas}
    if pid in ids:
        u = ids[pid].get("usada")
        if u and not b.get("repeticao_ok"):
            avisos.append(f"pauta {pid} já marcada como usada em {u}")
        oks.append(f"pauta do banco: {pid}")
    elif str(pid).startswith("nova"):
        avisos.append("pauta nova (fora do banco): registre com `kit/pauta.py add` no dia do vídeo")
    else:
        falhas.append(f"id de pauta '{pid}' não existe no banco (use o id do banco ou 'nova:<slug>')")
    hist = historico(pautas, pilar)
    serie = r.get("serie")   # série com parte 2 (E6, ciclo 07): as partes repetem a família de propósito
    if fam and fam in hist[-JANELA[pilar]:] and not b.get("pedido_lucas") and not serie and not (ids.get(pid, {}).get("usada")):
        falhas.append(f"família {fam} repetida (não repetir nos últimos {JANELA[pilar]} {pilar}); exceção só com \"pedido_lucas\": true ou roteiro de série (\"serie\")")
    return falhas, avisos, oks


def _pilar_da_pasta(pasta):
    try:
        return json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8")).get("pilar")
    except Exception:
        return os.path.basename(os.path.normpath(pasta))[-1:]


def main(a):
    if not a:
        print(__doc__); return 2
    cmd = a[0]
    pautas = carregar()
    if cmd == "proximas":
        dias = int(a[a.index("--dias") + 1]) if "--dias" in a else 3
        de = date.fromisoformat(a[a.index("--de") + 1]) if "--de" in a else None
        for dia, pilar, p in proximas(pautas, dias, de):
            if not p:
                print(f"{dia} {pilar}: BANCO VAZIO para o pilar: G1 reabastece hoje"); continue
            print(f"{dia} {pilar} [{p['familia']}] {p['id']}: {p['premissa']}")
            print(f"    gancho: {p['gancho']}")
            print(f"    virada: {p['virada']}")
        return 0
    if cmd == "livres":
        baixo = 0
        for f, n in livres(pautas).items():
            print(f"{f:14s} {n}" + ("   <- reabastecer" if n < 2 else ""))
            baixo += n < 2
        return 1 if baixo else 0
    if cmd == "usar":
        pid, dia = a[1], a[2]
        for p in pautas:
            if p["id"] == pid:
                p["usada"] = dia
                salvar(pautas); print(f"{pid} usada em {dia}"); return 0
        print(f"id {pid} não existe"); return 1
    if cmd == "add":
        p = json.loads(a[1])
        falta = [k for k in ("id", "familia", "pilar", "premissa", "gancho", "virada", "prova") if not p.get(k)]
        if falta or p["familia"] not in FAMILIAS.get(p["pilar"], []):
            print(f"pauta inválida: falta {falta} ou família fora do pilar"); return 1
        if any(x["id"] == p["id"] for x in pautas):
            print("id repetido"); return 1
        p.setdefault("usada", None)
        pautas.append(p); salvar(pautas); print(f"{p['id']} no banco"); return 0
    if cmd == "checa":
        pasta = a[1]
        pilar = a[a.index("--pilar") + 1] if "--pilar" in a else _pilar_da_pasta(pasta)
        r = json.load(open(os.path.join(pasta, "roteiro.json"), encoding="utf-8"))
        f, w, o = checa_roteiro(r, pilar, pautas)
        for x in o: print("OK    ", x)
        for x in w: print("AVISO ", x)
        for x in f: print("FALHA ", x)
        return 1 if f else 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
