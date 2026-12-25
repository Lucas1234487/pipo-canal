"""Confere a abertura contra o padrão "encrenca" (docs/diretor/modelo_receita/PADRAO.md). Só avisa, nunca bloqueia.
Uso: python3 kit/padrao.py fila/<pasta> [...]   |   python3 kit/padrao.py --frase "Quando sua vó te pega..."
Lê "padrao" do meta.json: {"frase": "...", "versao": "A", "itens": [...]}"""
import json, os, re, sys
ITENS = {"som": "som forte que depois baixa", "meme": "frase em cima e cena embaixo", "conflito": "dois personagens em conflito",
         "para_anda": "movimento que para e anda", "prestes": "algo prestes a acontecer no centro", "frase": "frase de 6 palavras ou mais"}
OPCIONAIS = {"sem_cenario", "mistura", "com_voce", "familia"}   # ajudam só de carona nos outros

def frase(t):
    """-> lista de avisos sobre a frase de abertura"""
    p = re.findall(r"\w+", t.lower()); a = []
    if not 6 <= len(p) <= 13: a.append(f"{len(p)} palavras (o melhor é de 6 a 13)")
    if re.match(r"\W*\d", t): a.append("começa com número")
    if not (re.search(r"\b(quando|se|pov)\b", " ".join(p[:2])) or re.search(r"\b(voc[eê]|seus?|suas?|te)\b", t.lower())):
        a.append('não é situação ("quando", "se", "POV") nem fala com você')
    return a

def confere(pasta):
    m = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8")).get("padrao")
    if not m: return None, ['sem "padrao" no meta.json']
    if m.get("versao") == "B": return len(set(m.get("itens", [])) & set(ITENS)), []   # versão de comparação: a frase é curta de propósito
    falta = [v for k, v in ITENS.items() if k not in m.get("itens", [])]
    return len(ITENS) - len(falta), frase(m.get("frase", "")) + [f"falta: {v}" for v in falta]

if __name__ == "__main__":
    if sys.argv[1:2] == ["--frase"]: print("\n".join(frase(" ".join(sys.argv[2:]))) or "frase ok"); sys.exit()
    for p in sys.argv[1:]:
        n, a = confere(p); print(f"{os.path.basename(p.rstrip('/'))}: {'?' if n is None else n}/{len(ITENS)}" + "".join(f"\n  - {x}" for x in a))
