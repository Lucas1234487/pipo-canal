"""Story Loop do roteiro (11/12, aprovado pelo Lucas; docs/sistema/roteiro/espinha_60s.md e espinha_20s.md).

roteiro.json: "story_loop": [{"em_jogo", "grande_pergunta", "finta", "novo_gancho", "ate_s"}, ...]
- H: pelo menos 2 loops em cascata (o 1º fecha antes do fim; cada novo_gancho abre o seguinte).
- C/M: opcional; se existir, 1 loop completo basta.
Por ora só AVISO (fase de adoção). Virar FALHA no H depois de 3 dias sem aviso: troque FASE_FALHA para True.
Também confere o "template_titulo" do meta.json (banco dados/templates_titulo.jsonl), só como aviso.

Uso: checa(roteiro, pilar, meta=None) -> (falhas, avisos, oks)
"""
import json, os

CAMPOS = ("em_jogo", "grande_pergunta", "finta", "novo_gancho")
FASE_FALHA = True   # 12/12: ligado (antes só avisava, e o loop sumia dos vídeos)
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANCO = os.path.join(RAIZ, "dados", "templates_titulo.jsonl")


def ids_templates(caminho=BANCO):
    ids = set()
    if os.path.exists(caminho):
        for l in open(caminho, encoding="utf-8"):
            l = l.strip()
            if l:
                try:
                    ids.add(json.loads(l)["id"])
                except (ValueError, KeyError):
                    pass
    return ids


def checa(r, pilar="", meta=None):
    falhas, avisos, oks = [], [], []
    pilar = (pilar or "").upper()
    sl = r.get("story_loop")
    # 12/12 (Lucas: "cadê o looping de retenção?"): FALHA nos 3 pilares; H com 2+ loops, C e M com pelo menos 1.
    grave = falhas if (FASE_FALHA and pilar in ("H", "C", "M")) else avisos
    if not sl:
        if pilar == "H":
            grave.append('H sem "story_loop": 2+ loops em cascata (em_jogo, grande_pergunta, finta, novo_gancho) - espinha_60s.md')
        elif pilar in ("C", "M"):
            grave.append(f'{pilar} sem "story_loop": pelo menos 1 loop (em_jogo, grande_pergunta, finta, novo_gancho) - espinha_20s.md')
    elif not isinstance(sl, list):
        grave.append('"story_loop" precisa ser uma lista de loops')
    else:
        for i, lp in enumerate(sl, 1):
            falta = [c for c in CAMPOS if not str((lp or {}).get(c, "")).strip()]
            if falta:
                grave.append(f"story_loop[{i}] sem {', '.join(falta)}")
        if pilar == "H" and len(sl) < 2:
            grave.append(f"H com {len(sl)} loop: a espinha pede pelo menos 2 em cascata")
        if all(not [c for c in CAMPOS if not str((lp or {}).get(c, "")).strip()] for lp in sl if isinstance(lp, dict)):
            oks.append(f"story_loop: {len(sl)} loop(s)")
    if meta is not None:
        t = meta.get("template_titulo")
        if not t:
            avisos.append('meta.json sem "template_titulo": escolha um modelo em dados/templates_titulo.jsonl (ou "nenhum")')
        elif t != "nenhum":
            ids = ids_templates()
            if ids and t not in ids:
                avisos.append(f'template_titulo "{t}" não está em dados/templates_titulo.jsonl')
            else:
                oks.append(f"template_titulo: {t}")
    return falhas, avisos, oks
