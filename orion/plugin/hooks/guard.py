#!/usr/bin/env python3
"""Guardas de política do Órion do PipoPop (PreToolUse).

Uso: python3 guard.py <modo>   (JSON do gancho no stdin; resposta JSON no stdout; sai sempre 0)
  agente   Agent/Task: Haiku nunca, Fable pergunta, agente pronto sem model nega, teto de agentes do dia pergunta
  shell    Bash/PowerShell: git add amplo, commit -a, push forçado, segredo, buffer.py sem --pasta, apagar vídeo da fila
  escrita  Write/Edit/MultiEdit: conteúdo com cara de chave fora de ~/.pipo/
  chrome   Claude in Chrome / navegador: site de trabalho nega; fechar aba pergunta
  envio    Gmail (enviar, responder, encaminhar): pergunta

Regra: segurança falha fechada (erro interno na guarda de segredo ou de vídeo = nega); o resto falha aberto.
Cada decisão vai para orion/estado/guard-log.jsonl.
"""
import os
import re
import shlex
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import config, decisao_pre, entrada, gravar_json, hoje, ler_json, log, norm, saida, trava  # noqa: E402

AGENTES_PRONTOS = {"general-purpose", "explore", "plan", "claude", ""}
SEGREDO = re.compile(
    r"AIza[0-9A-Za-z_\-]{30,}"            # chave Google/Gemini
    r"|sk-(?:ant-)?[A-Za-z0-9_\-]{20,}"    # chaves no formato sk-
    r"|gh[pousr]_[A-Za-z0-9]{30,}"         # token do GitHub
    r"|github_pat_[A-Za-z0-9_]{30,}"
    r"|xox[baprs]-[A-Za-z0-9\-]{10,}"      # Slack
    r"|-----BEGIN [A-Z ]*PRIVATE KEY-----"
)
ARQ_SEGREDO = re.compile(r"(^|/)(\.pipo(/|$)|\.env(\.|$)|[^/]*(gemini_key|segredo|secret|token|credential)[^/]*$|[^/]*\.(key|pem)$)", re.I)
VIDEO_FILA = re.compile(r"(^|/)fila/(\d{4}-\d\d-\d\d_[MHC]|arquivo|social|reserva)"
                        r"(/(upload\.mp4|upload_pt\.mp4|final_pt\.mp4|final_en\.mp4|faixa_en\.mp3|faixa_pt\.mp3|meta\.json|agendado\.json))?/?$")


def nega(guarda, motivo):
    log(guarda, "deny", motivo)
    return decisao_pre("deny", motivo)


def pergunta(guarda, motivo):
    log(guarda, "ask", motivo)
    return decisao_pre("ask", motivo)


# ------------------------------------------------------------------------------------------------ agente
def agente(e):
    ti = e.get("tool_input") or {}
    tipo = str(ti.get("subagent_type") or "").strip()
    modelo = str(ti.get("model") or "").lower()
    if "haiku" in modelo:
        return nega("agente", "Haiku nunca (CLAUDE.md, Modelos). Use model sonnet para tarefa mecânica ou opus para roteiro e decisão.")
    if "fable" in modelo:
        return pergunta("agente", "Fable só com OK do Lucas (CLAUDE.md, Modelos).")
    if tipo.lower() in AGENTES_PRONTOS and not modelo:
        return nega("agente", f"Agente pronto '{tipo or 'general-purpose'}' sem model: passe model 'sonnet' (produção, QA, leitura) "
                              "ou 'opus' (roteiro, decisão). Prefira os agentes orion-pipo:*, que já trazem o modelo.")
    with trava():
        est = ler_json("guardas-estado.json", {})
        dia = est.setdefault("agentes", {})
        n = int(dia.get(hoje()) or 0) + 1
        for k in [k for k in dia if k != hoje()]:
            del dia[k]
        dia[hoje()] = n
        gravar_json("guardas-estado.json", est)
    teto = int(config().get("agentes_por_dia") or 12)
    if n > teto:
        return pergunta("agente", f"Este seria o agente nº {n} de hoje (teto {teto}, orion/config.json). A meta do Lucas é "
                                  "~10-12% do limite semanal por dia: confirme que vale gastar.")
    return None


# ------------------------------------------------------------------------------------------------ shell
def partes_comando(cmd):
    """Separa o comando em subcomandos (;, &&, ||, |) e cada um em palavras."""
    for pedaco in re.split(r"\|\||&&|;|\||\n", cmd):
        pedaco = pedaco.strip()
        if not pedaco:
            continue
        try:
            yield shlex.split(pedaco, posix=True)
        except ValueError:
            yield pedaco.split()


def git_sub(palavras):
    """('add', [args]) para 'git [-C x] [-c k=v] add args'; senão (None, [])."""
    if not palavras or os.path.basename(palavras[0]).lower() not in ("git", "git.exe"):
        return None, []
    i = 1
    while i < len(palavras) and palavras[i].startswith("-"):
        i += 2 if palavras[i] in ("-C", "-c") else 1
    return (palavras[i], palavras[i + 1:]) if i < len(palavras) else (None, [])


def shell(e):
    cmd = str((e.get("tool_input") or {}).get("command") or "")
    if SEGREDO.search(cmd):
        return nega("shell", "O comando tem algo com cara de chave ou token. Segredo nunca no comando, no git ou no chat: "
                             "leia de ~/.pipo/ (CLAUDE.md, Segredos).")
    for p in partes_comando(cmd):
        sub, args = git_sub(p)
        if sub == "add":
            if any(a in ("-A", "--all", ".", "-u", "--update", "*", ":/") or a.endswith("/.") for a in args):
                return nega("shell", "git add amplo é proibido (02/12: a fila travou com 3 GB de frames). Adicione os "
                                     "arquivos ou a pasta do vídeo pelo nome.")
            alvo = [a for a in args if not a.startswith("-") and ARQ_SEGREDO.search(norm(a))]
            if alvo:
                return nega("shell", f"git add de arquivo de segredo ({alvo[0]}). Segredo fica em ~/.pipo/, fora do git.")
        if sub == "commit" and any(a in ("-a", "--all") or re.fullmatch(r"-[a-zA-Z]*a[a-zA-Z]*", a) and not a.startswith("--") for a in args):
            return nega("shell", "git commit -a é proibido: adicione pelo nome e confira o git status antes.")
        if sub == "push" and any(a in ("-f", "--force", "--force-with-lease", "--mirror") or a.startswith("--force") or a.startswith("+") for a in args):
            return nega("shell", "Push forçado nunca: o Diretor da nuvem também escreve na main e na fila. Faça "
                                 "git pull --rebase e push normal.")
        nomes = [os.path.basename(x).lower() for x in p[:3]]
        if any(n == "buffer.py" for n in nomes) or any(x.endswith("kit/buffer.py") for x in map(norm, p)):
            if "agendar" in p and "--pasta" not in p:
                return nega("shell", "kit/buffer.py agendar sem --pasta: o agendamento precisa da pasta para rodar o "
                                     "guardrails.py antes (falha fechada).")
        apagar = (p and os.path.basename(p[0]).lower() in ("rm", "rmdir", "del", "remove-item", "rd")) or sub == "rm"
        if apagar:
            for a in (args if sub == "rm" else p[1:]):
                if not a.startswith("-") and VIDEO_FILA.search(norm(a)):
                    return nega("shell", f"Apagar vídeo da fila ({a}) é proibido: vídeo publicado nunca se apaga. Para "
                                         "liberar espaço, apague só frames/ ou arquivos temporários.")
    return None


# ------------------------------------------------------------------------------------------------ escrita
def escrita(e):
    ti = e.get("tool_input") or {}
    caminho = norm(ti.get("file_path") or ti.get("notebook_path") or "")
    textos = [ti.get("content"), ti.get("new_string"), ti.get("new_source")]
    textos += [x.get("new_string") for x in (ti.get("edits") or []) if isinstance(x, dict)]
    if "/.pipo/" in caminho or caminho.startswith(".pipo/") or caminho.startswith("~/.pipo/"):
        return None
    if any(t and SEGREDO.search(str(t)) for t in textos):
        return nega("escrita", f"O texto para {caminho or 'o arquivo'} tem algo com cara de chave ou token. Segredo só em "
                               "~/.pipo/ (chmod 600), nunca no repositório (público) nem no painel.")
    return None


# ------------------------------------------------------------------------------------------------ chrome
def chrome(e):
    tool = str(e.get("tool_name") or "")
    ti = e.get("tool_input") or {}
    texto = " ".join(str(v) for v in ti.values() if isinstance(v, (str, int, float))).lower()
    for dom in config().get("chrome_bloqueados") or []:
        if dom.lower() in texto:
            return nega("chrome", f"Site de trabalho ({dom}). O Chrome aqui é só para o canal, no Chrome pessoal do Lucas; "
                                  "nada de trabalho e nunca o PC do trabalho (02_GUARDRAILS §1.10).")
    if tool.endswith("tabs_close_mcp") or tool.endswith("close_tab"):
        return pergunta("chrome", "Fechar aba: se for tela de login, ela fica aberta para o Lucas entrar com a conta certa "
                                  "(preferência dele). Confirme que não é login.")
    return None


# ------------------------------------------------------------------------------------------------ envio
def envio(e):
    return pergunta("envio", "E-mail sai em nome do Lucas: só com OK dele nesta conversa.")


MODOS = {"agente": agente, "shell": shell, "escrita": escrita, "chrome": chrome, "envio": envio}
FECHADAS = {"shell", "escrita"}


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else ""
    e = entrada()
    try:
        r = MODOS[modo](e) if modo in MODOS else None
    except Exception as erro:  # noqa: BLE001
        if modo in FECHADAS:
            r = nega(modo, f"Erro interno da guarda ({type(erro).__name__}: {erro}); por segurança, negado. Rode "
                           "orion/plugin/scripts/testes.py.")
        else:
            log(modo, "erro", str(erro))
            r = None
    saida(r)


if __name__ == "__main__":
    main()
