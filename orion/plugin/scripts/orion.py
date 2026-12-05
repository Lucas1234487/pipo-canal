#!/usr/bin/env python3
"""Ferramenta do Órion do PipoPop: posse, pedidos, vetos, avaliações e registro de gerentes.

O "quadro" do Órion é o próprio repositório (fila, dados/, ESTADO, DECISOES_LUCAS, PENDENTE_LUCAS, PAUTAS).
Este script só escreve nos lugares combinados, do jeito que o Diretor da nuvem já lê.

Uso (da raiz do repo; no Windows, python):
  python3 orion/plugin/scripts/orion.py posse                       estado curto + gera docs/diretor/ESTADO.md
  python3 orion/plugin/scripts/orion.py pedido "texto" [--quando 06/12]   vira "Pedidos do Lucas" em PAUTAS.md
  python3 orion/plugin/scripts/orion.py vetar <pasta> "motivo"      grava fila/<pasta>/segurar.json
  python3 orion/plugin/scripts/orion.py liberar <pasta>             tira o segurar.json
  python3 orion/plugin/scripts/orion.py avaliar <pasta> "nota e comentário"   docs/diretor/avaliacoes_lucas/<data>.md
  python3 orion/plugin/scripts/orion.py sessao abrir --pasta P --id ID [--papel gerente-video]
  python3 orion/plugin/scripts/orion.py sessao fechar --id ID [--handover caminho]
  python3 orion/plugin/scripts/orion.py sessao listar
Opção global: --fila <caminho> (padrão: <raiz>/fila, a branch fila clonada ali).
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "hooks"))
from comum import RAIZ, agora, gravar_json, hoje, iso, ler_json  # noqa: E402

PASTA_VIDEO = re.compile(r"^\d{4}-\d\d-\d\d_[MHC]$")
CABECALHO_PEDIDOS = re.compile(r"^## Pedidos do Lucas.*$", re.M)


def ler(rel):
    try:
        with open(os.path.join(RAIZ, rel), encoding="utf-8") as f:
            return f.read()
    except OSError:
        return ""


def linhas_tabela(texto):
    return [l for l in texto.splitlines() if l.startswith("| ") and not re.match(r"^\|\s*(Data|Desde)\s*\|", l)
            and not set(l.replace("|", "").strip()) <= set("-: ")]


def caminho_fila(a):
    return os.path.abspath(a.fila or os.path.join(RAIZ, "fila"))


# ------------------------------------------------------------------------------------------------ posse
def posse(a):
    fila = caminho_fila(a)
    print(f"# Posse do Órion ({agora():%d/%m %H:%M})")
    if os.path.isdir(fila):
        r = subprocess.run([sys.executable, os.path.join(RAIZ, "kit", "estado.py"), fila], cwd=RAIZ,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        print("- ESTADO:", (r.stdout or r.stderr).strip().splitlines()[-1] if (r.stdout or r.stderr).strip() else f"saída {r.returncode}")
        trava = os.path.join(fila, "_trava_producao.json")
        if os.path.exists(trava):
            print(f"- TRAVA DE PRODUÇÃO ATIVA: {open(trava, encoding='utf-8').read().strip()[:200]}")
        segurados = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob(os.path.join(fila, "*", "segurar.json")))
        if segurados:
            print("- Segurados (veto): " + ", ".join(segurados[-6:]))
    else:
        print(f"- Sem a pasta da fila em {fila}. Clone uma vez, da raiz:\n"
              f"  git clone --depth 1 --branch fila https://github.com/Lucas1234487/pipo-canal fila\n"
              f"  (sem ela, o ESTADO.md fica o do último commit, que pode estar velho)")
    pend = linhas_tabela(ler("docs/diretor/PENDENTE_LUCAS.md"))
    dec = [l for l in linhas_tabela(ler("docs/diretor/DECISOES_LUCAS.md")) if re.search(r"\|\s*aberta\s*\|\s*$", l, re.I)]
    print(f"- Pendências só do Lucas: {len(pend)} · decisões abertas para ele: {len(dec)}")
    ativos = [s for s in ler_json("sessoes.json", {}).get("sessoes", []) if s.get("status") == "ativo"]
    print("- Gerentes ativos: " + ("; ".join(f"{s['pasta']} (id {s['id']})" for s in ativos) if ativos else "nenhum"))
    vivo = ler_json("vivo.json", {}).get("agentes", {})
    hoje_ags = [v for v in vivo.values() if str(v.get("inicio", ""))[:10] == hoje()]
    rodando = [v for v in hoje_ags if v.get("status") == "rodando"]
    est = ler_json("guardas-estado.json", {})
    print(f"- Agentes hoje: {int((est.get('agentes') or {}).get(hoje()) or len(hoje_ags))} (rodando agora: {len(rodando)})")
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import licoes
        print(f"- Lições ativas do Órion: {len(licoes.ativas())}")
    except Exception:  # noqa: BLE001
        pass
    hs = sorted(glob.glob(os.path.join(RAIZ, "docs", "diretor", "handovers", "*.md")))
    if hs:
        print(f"- Último handover: docs/diretor/handovers/{os.path.basename(hs[-1])}")
    print("Leia agora: docs/diretor/ESTADO.md (só ele; o resto sob demanda).")


# ------------------------------------------------------------------------------------------------ pedido
def pedido(a):
    caminho = os.path.join(RAIZ, "docs", "sistema", "PAUTAS.md")
    texto = ler("docs/sistema/PAUTAS.md")
    m = CABECALHO_PEDIDOS.search(texto)
    quando = f" para {a.quando}" if a.quando else ""
    linha = f"- {agora():%d/%m} (Lucas, via Órion){quando}: {a.texto.strip()}"
    if m:
        texto = texto[: m.end()] + "\n" + linha + texto[m.end():]
    else:
        texto = texto.rstrip() + "\n\n## Pedidos do Lucas (prioridade sobre a fila)\n" + linha + "\n"
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(texto)
    print(f"Pedido gravado em docs/sistema/PAUTAS.md (a produção da madrugada lê primeiro):\n{linha}\n"
          f"Falta: commit só desse arquivo e push na main (git pull --rebase antes).")


# ------------------------------------------------------------------------------------------------ veto
def pasta_video(a, nome):
    if not PASTA_VIDEO.match(nome) and not nome.startswith("reserva"):
        sys.exit(f"pasta inválida: {nome} (formato AAAA-MM-DD_M|H|C)")
    p = os.path.join(caminho_fila(a), nome)
    if not os.path.isdir(p):
        sys.exit(f"não achei {p}: a fila está clonada e atualizada (git -C fila pull)?")
    return p


def vetar(a):
    p = pasta_video(a, a.pasta)
    with open(os.path.join(p, "segurar.json"), "w", encoding="utf-8") as f:
        json.dump({"motivo": a.motivo, "data": iso(), "por": "Lucas", "via": "Órion"}, f, ensure_ascii=False, indent=1)
    print(f"segurar.json gravado em {a.pasta}: nada com ele é agendado.")
    try:
        ag = json.load(open(os.path.join(p, "agendado.json"), encoding="utf-8"))
        print("JÁ AGENDADO, tirar agora em cada rede (02_GUARDRAILS §5): " + json.dumps(ag, ensure_ascii=False)[:600])
    except (OSError, ValueError):
        print("Ainda não estava agendado.")
    print("Falta: commit de fila/<pasta>/segurar.json e push na fila.")


def liberar(a):
    p = pasta_video(a, a.pasta)
    alvo = os.path.join(p, "segurar.json")
    if os.path.exists(alvo):
        os.remove(alvo)
        print(f"{a.pasta} liberado (segurar.json removido). Falta commit e push na fila.")
    else:
        print(f"{a.pasta} não estava segurado.")


# ------------------------------------------------------------------------------------------------ avaliação
def avaliar(a):
    pasta = os.path.join(RAIZ, "docs", "diretor", "avaliacoes_lucas")
    os.makedirs(pasta, exist_ok=True)
    arq = os.path.join(pasta, f"{hoje()}.md")
    novo = not os.path.exists(arq)
    with open(arq, "a", encoding="utf-8") as f:
        if novo:
            f.write(f"# Avaliação do Lucas, {agora():%d/%m} (via Órion; não mexer nos vídeos, só registrar)\n\n")
        f.write(f"- {agora():%H:%M} {a.pasta}: {a.texto.strip()}\n")
    print(f"Registrado em docs/diretor/avaliacoes_lucas/{hoje()}.md. Agora: o que vira regra vai para o caderno do papel "
          f"responsável e, se for reclamação repetida, licoes.py.")


# ------------------------------------------------------------------------------------------------ sessões
def sessao(a):
    d = ler_json("sessoes.json", {"sessoes": []})
    ss = d.setdefault("sessoes", [])
    if a.acao == "abrir":
        if not a.pasta or not a.id:
            sys.exit("abrir precisa de --pasta e --id")
        dup = [s for s in ss if s.get("pasta") == a.pasta and s.get("status") == "ativo"]
        if dup:
            sys.exit(f"já há gerente ativo para {a.pasta} (id {dup[0]['id']}): mande mensagem a ele em vez de abrir outro")
        ss.append({"pasta": a.pasta, "id": a.id, "papel": a.papel, "status": "ativo", "aberto": iso()})
        print(f"gerente {a.papel} de {a.pasta} registrado (id {a.id})")
    elif a.acao == "fechar":
        achou = False
        for s in ss:
            if s.get("id") == a.id and s.get("status") == "ativo":
                s.update({"status": "aposentado", "fechado": iso(), "handover": a.handover or ""})
                achou = True
        if not achou:
            sys.exit(f"nenhum gerente ativo com id {a.id}")
        print(f"gerente {a.id} aposentado")
    else:
        for s in ss[-20:]:
            print(f"{s.get('status'):10} {s.get('pasta')} {s.get('papel')} id={s.get('id')} {s.get('handover') or ''}")
        return
    d["sessoes"] = ss[-100:]
    gravar_json("sessoes.json", d)


def main(argv=None):
    p = argparse.ArgumentParser(description="Órion do PipoPop")
    p.add_argument("--fila")
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("posse")
    x = s.add_parser("pedido")
    x.add_argument("texto")
    x.add_argument("--quando")
    x = s.add_parser("vetar")
    x.add_argument("pasta")
    x.add_argument("motivo")
    x = s.add_parser("liberar")
    x.add_argument("pasta")
    x = s.add_parser("avaliar")
    x.add_argument("pasta")
    x.add_argument("texto")
    x = s.add_parser("sessao")
    x.add_argument("acao", choices=["abrir", "fechar", "listar"])
    x.add_argument("--pasta")
    x.add_argument("--id")
    x.add_argument("--papel", default="gerente-video")
    x.add_argument("--handover")
    a = p.parse_args(argv)
    {"posse": posse, "pedido": pedido, "vetar": vetar, "liberar": liberar, "avaliar": avaliar, "sessao": sessao}[a.cmd](a)


if __name__ == "__main__":
    main()
