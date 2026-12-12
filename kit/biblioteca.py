"""Biblioteca fixa de lugares (12/12, decisão do Lucas: "biblioteca fixa"; cenário novo só com motivo e no máximo 1 por semana).

Lista os lugares prontos do kit2d e grava docs/sistema/BIBLIOTECA.md. Lê os arquivos como texto (não importa o kit2d,
então roda sem cairo). Uso: python3 kit/biblioteca.py [--gravar]
"""
import ast, glob, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _nomes_do_dict(src, var):
    """Chaves de topo de VAR = {...} ou VAR = (...) num arquivo Python, sem executar."""
    arv = ast.parse(src)
    for no in arv.body:
        if isinstance(no, ast.Assign) and any(getattr(t, "id", None) == var for t in no.targets):
            v = no.value
            if isinstance(v, ast.Dict):
                return [k.value for k in v.keys if isinstance(k, ast.Constant)]
            if isinstance(v, (ast.Tuple, ast.List)):
                return [e.value for e in v.elts if isinstance(e, ast.Constant)]
    return []


def catalogo():
    cat = {}
    for p in sorted(glob.glob(os.path.join(RAIZ, "kit2d", "moldes", "*.py"))):
        nomes = _nomes_do_dict(open(p, encoding="utf-8").read(), "LUGARES")
        if nomes:
            cat[f"kit2d/moldes/{os.path.basename(p)} (molde do pilar)"] = nomes
    for p in sorted(glob.glob(os.path.join(RAIZ, "kit2d", "estilos", "*_lugares.py"))):
        nomes = _nomes_do_dict(open(p, encoding="utf-8").read(), "LUGARES")
        if nomes:
            cat[f"kit2d/estilos/{os.path.basename(p)} (estilo {os.path.basename(p).replace('_lugares.py', '')})"] = nomes
    p = os.path.join(RAIZ, "kit2d", "misto_cen.py")
    if os.path.exists(p):
        nomes = _nomes_do_dict(open(p, encoding="utf-8").read(), "CENAS")
        if nomes:
            cat["kit2d/misto_cen.py (estilo misto, padrão)"] = nomes
    return cat


def markdown(cat):
    total = sum(len(v) for v in cat.values())
    linhas = ["# Biblioteca fixa de lugares (gerado por kit/biblioteca.py; não editar à mão)", "",
              "Decisão do Lucas (12/12): todo vídeo usa um lugar DESTA lista. Lugar novo só com motivo escrito no roteiro "
              "(`\"lugar_novo_motivo\"` na decupagem), no máximo 1 por semana no canal inteiro, e entra no main com teste "
              "no mesmo dia. Objeto pequeno novo (um adereço) pode; cenário inteiro novo é o que custa.", "",
              f"Total: {total} lugares em {len(cat)} arquivos.", ""]
    for fonte, nomes in cat.items():
        linhas.append(f"- **{fonte}**: " + ", ".join(f"`{n}`" for n in nomes))
    return "\n".join(linhas) + "\n"


if __name__ == "__main__":
    md = markdown(catalogo())
    if "--gravar" in sys.argv:
        with open(os.path.join(RAIZ, "docs", "sistema", "BIBLIOTECA.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(md)
    print(md)
