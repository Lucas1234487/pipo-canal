"""Roteirista novo (06/12, decisão do Lucas): bloco "contrato" e pedido da Pipo sem verbo de pedido.
Ver docs/sistema/roteiro/ (nucleo.md F3-F5, L1; README.md com a lista de gêneros).

Chamado por kit/gancho.py. checa(roteiro, cenas=None, pilar="") -> (falhas, avisos, oks).
"""
import re

TOP22 = ("identificacao-cotidiano", "familia-brasileira", "tipos-de-pessoa", "mito-x-verdade", "vida-adulta-clt",
         "alerta-de-golpe", "psicologia-cotidiano", "voce-sabia", "regionalismo", "comida-brasileira", "pets-engracados",
         "casal-e-crush", "desafio-quiz", "corpo-humano-teste", "etiqueta-regras-invisiveis", "absurdo-autoral",
         "vida-de-estudante", "historia-real-absurda", "nostalgia-br", "parodia-de-genero", "origem-das-expressoes",
         "voce-prefere")
SO_H = ("mito-folclore", "filosofico-e-se", "mininovela", "sobrevivencia")   # lista narrativa própria do H
GENEROS = TOP22 + SO_H
MODIFICADORES = ("endorfina", "visual")      # só de ritmo, no máximo 1
CAMPOS = ("genero", "modificador", "pra_quem_manda", "pedido_pipo", "detalhe_rever")

# Verbos de pedido proibidos no áudio e no texto da tela (núcleo F4).
# Os ambíguos (marca, salva, manda, vota, curta, segue...) só contam no começo de oração, onde são imperativo.
_INICIO = r"(?:^|[.!?,;:\-–—\"'(]\s*|\b(?:e|então|agora|já|aí|só|vai|corre)\s+)"
_SEMPRE = [
    r"\bcoment(?:a|e|em|ar|ando)\b", r"\bnos coment[áa]rios\b", r"\bcompartilh\w*", r"\bse inscrev\w*", r"\binscreva\w*",
    r"\bdeix[ae] (?:o |seu |teu |um )?like\b", r"\bd[áa] (?:o |um |aquele )?like\b", r"\bmanda (?:pra|pro|para|esse|este|isso|o v[íi]deo)\b",
    r"\bmande (?:pra|pro|para|esse|este|isso|o v[íi]deo)\b", r"\bmarqu(?:e|em)\b", r"\b1 ou 2\b", r"\bum ou dois nos\b",
    r"\b(?:me |a pipo )seg(?:ue|ue a|ui)\b", r"\bsegue a pipo\b", r"\bsiga a pipo\b", r"\bativa o sininho\b",
]
_IMPERATIVO = r"(?:curte|curta|curtam|marca|salva|salve|salvem|manda|mande|vota|vote|votem|segue|siga|sigam)\b"
_EMOJI = r"\b(?:emoji|emoticon)\b"
PROIBIDO = re.compile("|".join(_SEMPRE + [_INICIO + _IMPERATIVO, _EMOJI]), re.I)


def verbo_proibido(texto):
    """Devolve o trecho com verbo de pedido proibido, ou None."""
    m = PROIBIDO.search(texto or "")
    return m.group(0).strip(" .,;:!?\"'") if m else None


def _textos_tela(cena):
    out = []
    for e in cena.get("elementos", []):
        for k in ("texto", "text", "texto_a", "texto_b", "total", "nome"):
            v = e.get(k)
            if isinstance(v, str) and v.strip() and (k != "nome" or e.get("tipo") == "barra"):
                out.append(v)
    return out


def checa(r, cenas=None, pilar=""):
    falhas, avisos, oks = [], [], []
    pilar = (pilar or "").upper()
    c = r.get("contrato")
    if not isinstance(c, dict):
        falhas.append('roteiro.json sem bloco "contrato" {genero, modificador, pra_quem_manda, pedido_pipo, detalhe_rever} '
                      "(roteirista novo, docs/sistema/roteiro/README.md)")
        c = {}
    else:
        falta = [k for k in CAMPOS if k not in c or (k != "modificador" and not str(c.get(k) or "").strip())]
        if falta:
            falhas.append(f"contrato incompleto: falta {', '.join(falta)}")
        g = c.get("genero")
        if g and g not in GENEROS:
            falhas.append(f"contrato.genero '{g}' fora da lista fechada (docs/sistema/roteiro/README.md)")
        elif g in SO_H and pilar and pilar != "H":
            falhas.append(f"contrato.genero '{g}' é da lista narrativa só do H (pilar {pilar})")
        elif g:
            oks.append(f"gênero do contrato: {g}")
        mod = c.get("modificador")
        if isinstance(mod, (list, tuple)):
            (falhas if len(mod) > 1 else avisos).append("contrato.modificador: no máximo 1, e como texto (não lista)")
        elif mod not in (None, "", "nenhum") and mod not in MODIFICADORES:
            falhas.append(f"contrato.modificador '{mod}' não é de ritmo ({', '.join(MODIFICADORES)})")
        v = verbo_proibido(c.get("pedido_pipo"))
        if v:
            falhas.append(f"contrato.pedido_pipo com verbo de pedido proibido ('{v}'): gesto ou pergunta, sem pedir (F4)")
    # fala final (as 2 últimas falas cobrem os últimos ~1,5 s) e fecho_pipo antigo, se vier
    falas = [(l.get("text") or l.get("texto") or "") if isinstance(l, dict) else str(l) for l in r.get("lines", [])]
    for f in falas[-2:] + [str((r.get("fecho_pipo") or {}).get("fala") or "")]:
        v = verbo_proibido(f)
        if v:
            falhas.append(f"fala final com verbo de pedido proibido ('{v}' em '{f[:60]}'): troque por gesto, pergunta de rever ou conselho (F4)")
            break
    # texto de tela final: última cena do cenas.json e o campo opcional "tela_final" do roteiro
    telas = [str(r.get("tela_final") or "")]
    if cenas and cenas.get("cenas"):
        telas += _textos_tela(cenas["cenas"][-1])
    for t in telas:
        v = verbo_proibido(t)
        if v:
            falhas.append(f"texto de tela final com verbo de pedido proibido ('{v}' em '{t[:60]}') (F4)")
            break
    if not r.get("loop"):
        falhas.append('sem "loop": todo vídeo fecha em loop e o pedido da Pipo vai dentro dele (núcleo L1, F3)')
    if not any("verbo" in x for x in falhas):
        oks.append("sem verbo de pedido no final")
    return falhas, avisos, oks
