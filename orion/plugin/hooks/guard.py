#!/usr/bin/env python3
"""Guardas de política do Órion do PipoPop (PreToolUse).

Uso: python3 guard.py <modo>   (JSON do gancho no stdin; resposta JSON no stdout; sai sempre 0)
  agente   Agent/Task: Haiku nunca, Fable pergunta, agente pronto sem model nega, teto de agentes do dia pergunta
  shell    Bash/PowerShell: git add amplo, commit -a, push forçado, segredo, buffer.py sem --pasta (também kit\\buffer.py),
           apagar pasta da fila (todo sufixo, cortes e a fila inteira; rm, git rm, shutil, find -delete), commit com
           Co-Authored-By / "Generated with Claude Code" / autor Claude ou com identidade git que não é a do Lucas
  escrita  Write/Edit/MultiEdit: conteúdo com cara de chave fora de ~/.pipo/; e-mail, telefone e CPF em arquivo do repo
  metricool  agendar pelo Metricool (createScheduledPost/updateScheduledPost): pergunta (pula o guardrails.py)
  chrome   Claude in Chrome / navegador: site de trabalho nega; fechar aba pergunta
  envio    Gmail (enviar, responder, encaminhar): pergunta

Regra: segurança falha fechada (erro interno na guarda de segredo ou de vídeo = nega); o resto falha aberto.
Cada decisão vai para orion/estado/guard-log.jsonl.
"""
import os
import re
import shlex
import subprocess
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
# 22/12: qualquer pasta da fila (shorts _M/_H/_C, longos _LH/_LC/_LK/_LD/_LA/_L3/_LF, cortes _K<n>, extras), globs de pasta
# (fila/2026-*, fila/*) e a própria fila. frames/ e temporários dentro da pasta continuam liberados.
VIDEO_FILA = re.compile(r"(^|/)fila(/+(\d{4}[\w*?\[\]-]*|\*|arquivo|social|reserva)"
                        r"(/(upload\.mp4|upload_pt\.mp4|final_pt\.mp4|final_en\.mp4|faixa_en\.mp3|faixa_pt\.mp3|meta\.json|agendado\.json"
                        r"|corte\.json|capitulos\.json|\*))?)?/*$")
APAGA_PY = re.compile(r"(?:shutil\.rmtree|os\.(?:remove|unlink|rmdir|removedirs)|send2trash)\s*\(\s*[rbu]?['\"]([^'\"]+)['\"]"
                      r"|Path\(\s*[rbu]?['\"]([^'\"]+)['\"]\s*\)\.(?:unlink|rmdir)\b")
# G-SEGREDO do orion-vida (scripts/orion.py PADROES_SEGREDO), mais estrito no telefone e no CPF (o repo tem muito número solto)
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
EMAIL_OK = re.compile(r"(?i)@users\.noreply\.github\.com$|@(?:[\w-]+\.)*example\.(?:com|org|net)$|^git@github\.com$|^noreply@")
TELEFONE = re.compile(r"(?<![\w.])(?:\+55\s?)?(?:\(\d{2}\)\s?|\d{2}\s)9?\d{4}[-\s]\d{4}(?![\w])"
                      r"|(?<![\w.])\+55\s?\d{2}\s?9?\d{4}-?\d{4}(?!\d)")
CPF = re.compile(r"(?<![\d.])\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)|(?i:\bcpf\b\D{0,6}\d{11}\b)")
# commit (22/12): só o Lucas é autor; nada de Claude na mensagem
COMMIT_PROIBIDO = re.compile(r"(?i)co-authored-by|generated (?:with|by) \[?claude(?: code)?|claude\s*<[^>]*anthropic")
AUTOR_EMAIL = "Lucas1234487@users.noreply.github.com"
AUTOR_NOME = "Lucas Costa Oliveira"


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
def barras(cmd):
    """Barra invertida de caminho do Windows (kit\\buffer.py, fila\\2026...) vira /, antes do shlex (que a comeria como escape)."""
    return re.sub(r"\\+(?=[\w.*])", "/", cmd)


def partes_comando(cmd):
    """Separa o comando em subcomandos (;, &&, ||, |) e cada um em palavras."""
    for pedaco in re.split(r"\|\||&&|;|\||\n", barras(cmd)):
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


def git_opcoes(palavras):
    """(-C dirs, {chave: valor} de -c) que vêm antes do subcomando do git."""
    dirs, cfg, i = [], {}, 1
    while i < len(palavras) and palavras[i].startswith("-"):
        if palavras[i] in ("-C", "-c") and i + 1 < len(palavras):
            if palavras[i] == "-C":
                dirs.append(palavras[i + 1])
            elif "=" in palavras[i + 1]:
                k, v = palavras[i + 1].split("=", 1)
                cfg[k.lower()] = v
            i += 2
        else:
            i += 1
    return dirs, cfg


def git_config(chave, cwd):
    try:
        r = subprocess.run(["git", "config", "--get", chave], cwd=cwd or None, capture_output=True, timeout=5)
        return r.stdout.decode("utf-8", "replace").strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def valor_opcao(args, curta, longa):
    """Valor de -m/--message, -F/--file, --author nas formas '-m x', '-mx', '--message=x'."""
    out = []
    for i, a in enumerate(args):
        if a in (curta, longa) and i + 1 < len(args):
            out.append(args[i + 1])
        elif longa and a.startswith(longa + "="):
            out.append(a.split("=", 1)[1])
        elif curta and a.startswith(curta) and len(a) > len(curta) and not a.startswith("--"):
            out.append(a[len(curta):])
    return out


def checa_commit(cmd, palavras, args, cwd):
    """git commit (22/12): mensagem sem Co-Authored-By/"Generated with Claude Code"/Claude como autor; autor só o Lucas."""
    dirs, cfg = git_opcoes(palavras)
    for d in dirs:
        cwd = d if os.path.isabs(d) else os.path.join(cwd or os.getcwd(), d)
    textos = [cmd] + valor_opcao(args, "-m", "--message")
    for f in valor_opcao(args, "-F", "--file"):
        if f == "-":
            continue
        try:
            with open(f if os.path.isabs(f) else os.path.join(cwd or os.getcwd(), f), encoding="utf-8", errors="replace") as fh:
                textos.append(fh.read())
        except OSError:
            pass
    if any(COMMIT_PROIBIDO.search(t or "") for t in textos):
        return nega("shell", "Commit com Co-Authored-By, 'Generated with Claude Code' ou Claude como autor: os commits do Lucas têm "
                             "só a autoria dele (Lucas Costa Oliveira, noreply do GitHub). Tire a linha da mensagem.")
    for a in valor_opcao(args, None, "--author"):
        if "claude" in a.lower() or AUTOR_EMAIL.lower() not in a.lower():
            return nega("shell", f"--author '{a}': o autor é só {AUTOR_NOME} <{AUTOR_EMAIL}>.")
    for var, esp in (("EMAIL", AUTOR_EMAIL), ("NAME", AUTOR_NOME)):
        for m in re.finditer(r"GIT_(?:AUTHOR|COMMITTER)_" + var + r"=(\"[^\"]*\"|'[^']*'|\S+)", cmd):
            if m.group(1).strip("'\"") != esp:
                return nega("shell", f"Identidade do commit trocada por variável ({m.group(0)[:60]}): o autor é só {AUTOR_NOME}.")
    email = cfg.get("user.email") or git_config("user.email", cwd)
    nome = cfg.get("user.name") or git_config("user.name", cwd)
    if email.lower() != AUTOR_EMAIL.lower() or nome != AUTOR_NOME:
        return nega("shell", f"Identidade do git errada neste repo (user.email='{email or 'vazio'}', user.name='{nome or 'vazio'}'). "
                             f"Corrija só no repo: git config --local user.name \"{AUTOR_NOME}\" && git config --local user.email "
                             f"{AUTOR_EMAIL} (nunca --global; o global é do trabalho).")
    return None


def shell(e):
    cmd = str((e.get("tool_input") or {}).get("command") or "")
    if SEGREDO.search(cmd):
        return nega("shell", "O comando tem algo com cara de chave ou token. Segredo nunca no comando, no git ou no chat: "
                             "leia de ~/.pipo/ (CLAUDE.md, Segredos).")
    for m in APAGA_PY.finditer(barras(cmd)):
        alvo = m.group(1) or m.group(2)
        if VIDEO_FILA.search(norm(alvo)):
            return nega("shell", f"Apagar pasta da fila ({alvo}) é proibido: vídeo da fila nunca se apaga. Apague só frames/ ou temporários.")
    cwd = str(e.get("cwd") or "") or None
    for p in partes_comando(cmd):
        if p and p[0] in ("cd", "pushd") and len(p) > 1:
            cwd = p[1] if os.path.isabs(p[1]) else os.path.join(cwd or os.getcwd(), p[1])
            continue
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
        if sub == "commit":
            r = checa_commit(cmd, p, args, cwd)
            if r:
                return r
        if sub == "push" and any(a in ("-f", "--force", "--force-with-lease", "--mirror") or a.startswith("--force") or a.startswith("+") for a in args):
            return nega("shell", "Push forçado nunca: o Diretor da nuvem também escreve na main e na fila. Faça "
                                 "git pull --rebase e push normal.")
        nomes = [os.path.basename(x).lower() for x in p[:3]]
        if any(n == "buffer.py" for n in nomes) or any(x.endswith("kit/buffer.py") for x in map(norm, p)):
            if "agendar" in p and "--pasta" not in p:
                return nega("shell", "kit/buffer.py agendar sem --pasta: o agendamento precisa da pasta para rodar o "
                                     "guardrails.py antes (falha fechada).")
        prog = os.path.basename(p[0]).lower() if p else ""
        apagar = prog in ("rm", "rmdir", "del", "remove-item", "rd", "erase", "unlink", "trash") or sub == "rm" \
            or (prog == "find" and "-delete" in p)
        if apagar:
            dirs, _ = git_opcoes(p) if sub == "rm" else ([], {})
            na_fila = any(norm(d).rstrip("/").endswith("fila") for d in dirs)
            for a in (args if sub == "rm" else p[1:]):
                alvo = norm(a)
                if na_fila and not alvo.startswith("/"):
                    alvo = "fila/" + alvo
                if not a.startswith("-") and VIDEO_FILA.search(alvo):
                    return nega("shell", f"Apagar pasta da fila ({a}) é proibido: vídeo da fila nunca se apaga (shorts, longos, "
                                         "cortes e a fila inteira). Para liberar espaço, apague só frames/ ou arquivos temporários.")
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
    if no_repo(caminho):
        for t in textos:
            achado = dado_pessoal(str(t or ""))
            if achado:
                return nega("escrita", f"O texto para {caminho} tem {achado}. E-mail, telefone e CPF nunca no repositório "
                                       "(público) nem no painel (G-SEGREDO). Reescreva sem o dado.")
    return None


def no_repo(caminho):
    """Arquivo do repositório: caminho relativo, dentro de ORION_RAIZ/RAIZ ou de uma pasta pipo-canal."""
    if not caminho:
        return False
    if not (caminho.startswith("/") or caminho.startswith("~") or re.match(r"^[A-Za-z]:/", caminho)):
        return True
    from comum import RAIZ
    raiz = norm(os.path.abspath(RAIZ)).rstrip("/") + "/"
    return caminho.startswith(raiz) or "/pipo-canal/" in caminho


def dado_pessoal(texto):
    """'e-mail', 'telefone' ou 'CPF' se o texto tiver um; senão ''. Ignora noreply do GitHub, @example e git@github.com."""
    for m in EMAIL.finditer(texto):
        if not EMAIL_OK.search(m.group(0)):
            return f"e-mail ({m.group(0)[:3]}...)"
    if TELEFONE.search(texto):
        return "telefone"
    if CPF.search(texto):
        return "CPF"
    return ""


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


def metricool(e):
    return pergunta("metricool", "agendar pelo Metricool pula o guardrails.py; rode python3 kit/guardrails.py <pasta> antes")


MODOS = {"agente": agente, "shell": shell, "escrita": escrita, "chrome": chrome, "envio": envio, "metricool": metricool}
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
