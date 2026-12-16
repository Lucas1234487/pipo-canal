"""Pauta do vídeo (filtro de atenção). Regras em docs/sistema/09_BANCO_DE_PAUTAS.md §3 e §5.

07/12 (Lucas): o BANCO DE PAUTAS BRASILEIRO FOI APAGADO (dados/banco_pautas.jsonl não existe mais). O tema agora vem
de um PESQUISADOR DE TENDÊNCIAS (G1) dentro do gênero que o Diretor indica (contrato.genero, cartoes/INDICE.md),
para o público dos EUA. Nada aqui lê banco, família ou rotação; fica só o filtro "chama atenção" (5 notas, >= 7).

Bloco no roteiro.json (o kit/gancho.py cobra: FALHA no H e no C, AVISO no M):
  "pauta": {"tema": "why dogs stare at the door",            # o tema, em 1 linha
            "genero": "pet-humor",                             # opcional; padrão = contrato.genero (o do Diretor)
            "tendencia": {"fonte": "Google Trends US / YouTube / Reddit (BR no M brasileiro)", "sinal": "o que mostra que está em alta"},
            "opcoes": ["tema A", "tema B", "tema C"],          # sabatina 07/12: o pesquisador traz 3, o roteirista escolhe
            "atencao": {"aposta": 2, "provado": 2, "nome": 1, "bar": 2, "virada": 2},
            "prova_crenca": {"tipo": "busca", "numero": "...", "fonte": "..."}}   # A5: obrigatória em mito->verdade e polêmica

Uso:
  python3 kit/pauta.py checa <pasta> [--pilar H|C|M]     # 0 = passa, 1 = FALHA
"""
import json, os, sys

CRITERIOS = ("aposta", "provado", "nome", "bar", "virada")   # 0 a 2 cada; ver 09_BANCO_DE_PAUTAS.md §3
MINIMO = 7
OBRIGATORIOS = ("aposta", "provado")   # zero em qualquer um destes reprova, mesmo com 7
APOSENTADO = ("o banco de pautas brasileiro foi aposentado em 07/12 (decisão do Lucas): o tema vem do pesquisador de "
              "tendências (G1) dentro do gênero do Diretor; use `kit/pauta.py checa <pasta>`")


def eh_mito_ou_polemica(r):
    """Roteiro de mito -> verdade ou de polêmica (A5, auditoria 1212 AN2): formato mito_verdade/polemica, bloco "mito",
    gênero myth-busting ou bloco/flag "polemica"."""
    c = r.get("contrato") or {}
    return (r.get("formato") in ("mito_verdade", "polemica") or bool(r.get("mito")) or bool(r.get("polemica"))
            or c.get("genero") == "myth-busting" or bool((r.get("pauta") or {}).get("polemica")))


def checa_prova_crenca(r, b, duro=True):
    """A5 (backlog 15/12): mito->verdade e polêmica exigem pauta.prova_crenca {tipo, numero|fonte|link}: o número ou o link
    que prova que a crença existe (busca, views, ditado, comentário). FALHA no H/C, AVISO no M."""
    if not eh_mito_ou_polemica(r):
        return [], [], []
    alvo = []
    pc = b.get("prova_crenca")
    if not isinstance(pc, dict) or not str(pc.get("tipo") or "").strip() or not any(str(pc.get(k) or "").strip() for k in ("numero", "fonte", "link")):
        alvo.append("mito->verdade/polêmica sem pauta.prova_crenca {tipo, numero|fonte|link} (busca, views, ditado: prova de que a crença existe, auditoria 12/12 AN2)")
    return (alvo, [], []) if duro else ([], alvo, [])


def checa_roteiro(r, pilar, pautas=None):
    """Bloco "pauta" do roteiro.json. `pautas` é ignorado (era o banco; fica no parâmetro por compatibilidade)."""
    falhas, avisos, oks = [], [], []
    pilar = (pilar or "").upper()
    duro = pilar in ("H", "C")
    b = r.get("pauta")
    if not isinstance(b, dict):
        (falhas if duro else avisos).append(
            'roteiro.json sem bloco "pauta" {tema, tendencia: {fonte, sinal}, atencao}: o tema vem do pesquisador de tendências '
            "dentro do gênero do Diretor (kit/pauta.py, docs/sistema/09_BANCO_DE_PAUTAS.md)")
        return falhas, avisos, oks
    if not str(b.get("tema") or b.get("id") or "").strip():
        (falhas if duro else avisos).append("pauta sem 'tema'")
    t = b.get("tendencia")
    fonte = (t.get("fonte") if isinstance(t, dict) else t) or b.get("fonte_tendencia")
    if not str(fonte or "").strip():
        (falhas if duro else avisos).append("pauta sem 'tendencia' (fonte e sinal de que o tema está em alta nos EUA): o pesquisador de tendências entrega")
    else:
        oks.append(f"tendência: {str(fonte)[:60]}")
    g, gc = b.get("genero"), (r.get("contrato") or {}).get("genero")
    if g and gc and g != gc:
        avisos.append(f"pauta.genero '{g}' diferente do contrato.genero '{gc}': o tema tem que caber no gênero do Diretor")
    f2, w2, o2 = checa_prova_crenca(r, b, duro)
    falhas += f2; avisos += w2; oks += o2
    a = b.get("atencao") or {}
    notas = {k: a.get(k) for k in CRITERIOS}
    if any(not isinstance(v, (int, float)) or not 0 <= v <= 2 for v in notas.values()):
        (falhas if duro else avisos).append(f"atencao precisa das 5 notas de 0 a 2: {', '.join(CRITERIOS)}")
    else:
        tot = sum(notas.values())
        zeros = [k for k in OBRIGATORIOS if notas[k] == 0]
        if tot < MINIMO or zeros:
            (falhas if duro else avisos).append(
                f"pauta MORNA: atenção {tot}/10 (mínimo {MINIMO})" + (f", zero em {zeros}" if zeros else "") +
                ": troque o tema (a sopa de pedra daria 2/10, o cão de Gelert 4/10)")
        else:
            oks.append(f"atenção {tot}/10")
    return falhas, avisos, oks


# compatibilidade com quem ainda chama o banco (kit/estado.py antigo): nada no banco
def carregar(caminho=None):
    return []


def proximas(pautas=None, dias=3, de=None):
    return []


def livres(pautas=None):
    return {}


def _pilar_da_pasta(pasta):
    try:
        return json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8")).get("pilar")
    except Exception:
        return os.path.basename(os.path.normpath(pasta))[-1:]


def main(a):
    if not a:
        print(__doc__); return 2
    cmd = a[0]
    if cmd == "checa":
        pasta = a[1]
        pilar = a[a.index("--pilar") + 1] if "--pilar" in a else _pilar_da_pasta(pasta)
        r = json.load(open(os.path.join(pasta, "roteiro.json"), encoding="utf-8"))
        f, w, o = checa_roteiro(r, pilar)
        for x in o: print("OK    ", x)
        for x in w: print("AVISO ", x)
        for x in f: print("FALHA ", x)
        return 1 if f else 0
    if cmd in ("proximas", "livres", "usar", "add"):
        print(APOSENTADO); return 0
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
