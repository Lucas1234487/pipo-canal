"""Confere a abertura contra o padrão "encrenca" (docs/diretor/modelo_receita/PADRAO.md, v1.2). Só avisa, nunca bloqueia.
Uso: python3 kit/padrao.py fila/<pasta> [...]   |   python3 kit/padrao.py --frase "Quando sua vó te pega..."
Lê "padrao" do meta.json: {"frase": "...", "versao": "A", "itens": [...]}. A fala logo no começo é lida do roteiro.json."""
import json, os, re, sys
ITENS = {"prestes": "mão, vara ou porta com algo prestes a acontecer", "som": "som já alto no quadro 0, que depois baixa",
         "frase": "frase de situação ou fala de alguém", "conflito": "dois personagens em conflito",
         "ironia": "comentário debochado sobre cena comum, ou alguém sério ouvindo um absurdo", "meme": "frase em cima e cena embaixo",
         "para_anda": "parado e, entre 1,5 e 3 s, um arranque", "fala_logo": "alguém falando no 1º meio segundo"}
OPCIONAIS = {"sem_cenario", "mistura", "com_voce", "familia", "troca_cena"}   # ajudam só de carona nos outros
TIPOS = {"POV": r"\bpov\b", "situação": r"\bquando\b|^\W*se\b|\beu (quando|tentando)\b|\baquele (momento|amigo)\b",
         "fala de alguém": r"[\"“”]|^\W*[a-zà-ÿ ]{2,20}:\s*\S", "todo mundo, toda vez, ninguém": r"\btod[ao]s?\b|\bninguém\b",
         "tentando e não conseguindo": r"\btent(a|ando|ei|ou)\b|\bnão consig|\bnão consegu"}

def tipos(t): return [k for k, v in TIPOS.items() if re.search(v, t.lower()) and not (k == "fala de alguém" and re.match(r"\W*pov\b", t.lower()) and '"' not in t)]

def frase(t):
    """-> lista de avisos sobre a frase de abertura"""
    n = len(re.findall(r"\w+", t)); a = []
    if not tipos(t): a.append('não é POV, situação, fala de alguém, "todo mundo" nem tentativa que dá errado')
    if n < 3: a.append("palavra solta não segura")
    if n > 22: a.append(f"{n} palavras: não dá tempo de ler")
    if re.match(r"\W*\d", t): a.append("começa com número")
    return a

def fala_logo(pasta):
    """-> True, False ou None (sem roteiro com tempos)"""
    try:
        f = json.load(open(os.path.join(pasta, "roteiro.json"), encoding="utf-8")).get("falas") or []
        return min(float(x["inicio"]) for x in f) <= .5
    except (OSError, ValueError, KeyError, TypeError, AttributeError): return None

def confere(pasta):
    m = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8")).get("padrao")
    if not m: return None, ['sem "padrao" no meta.json']
    tem = set(m.get("itens", [])) & set(ITENS)
    if fala_logo(pasta): tem.add("fala_logo")
    if m.get("versao") == "B": return len(tem), []   # versão de comparação: a frase é curta de propósito
    return len(tem), frase(m.get("frase", "")) + [f"falta: {v}" for k, v in ITENS.items() if k not in tem]

if __name__ == "__main__":
    if sys.argv[1:2] == ["--frase"]:
        t = " ".join(sys.argv[2:]); print("tipo: " + (", ".join(tipos(t)) or "nenhum")); print("\n".join(frase(t)) or "frase ok"); sys.exit()
    for p in sys.argv[1:]:
        n, a = confere(p); print(f"{os.path.basename(p.rstrip('/'))}: {'?' if n is None else n}/{len(ITENS)}" + "".join(f"\n  - {x}" for x in a))
