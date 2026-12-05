"""Base comum das guardas e scripts do Órion do PipoPop (caminhos, config, estado, saída dos ganchos).

Caminhos:
  RAIZ   = raiz do repositório pipo-canal (pode trocar com ORION_RAIZ, usado nos testes)
  ORION  = RAIZ/orion
  ESTADO = ORION/estado (pode trocar com ORION_ESTADO)
"""
import contextlib
import datetime
import json
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.environ.get("ORION_RAIZ") or os.path.join(AQUI, "..", "..", ".."))
ORION = os.path.join(RAIZ, "orion")
ESTADO = os.path.abspath(os.environ.get("ORION_ESTADO") or os.path.join(ORION, "estado"))

PADRAO = {
    "contexto": {"instruir": 60, "bloquear": 70, "janela": 1000000, "adiar_min": 60},
    "agentes_por_dia": 12,
    "chrome_bloqueados": ["atlassian.net", "sharepoint.com", "teams.microsoft.com", "outlook.office", "office.com"],
    "licoes_no_contexto": 12,
}


def config():
    c = json.loads(json.dumps(PADRAO))
    try:
        with open(os.path.join(ORION, "config.json"), encoding="utf-8") as f:
            dados = json.load(f)
        for k, v in dados.items():
            if isinstance(v, dict) and isinstance(c.get(k), dict):
                c[k].update(v)
            else:
                c[k] = v
    except (OSError, ValueError):
        pass
    return c


def agora():
    return datetime.datetime.now()


def hoje():
    return agora().date().isoformat()


def iso(dt=None):
    return (dt or agora()).isoformat(timespec="seconds")


def ts(texto):
    try:
        return datetime.datetime.fromisoformat(str(texto).replace("Z", "+00:00")).timestamp()
    except (TypeError, ValueError):
        return 0.0


def norm(p):
    return str(p or "").replace("\\", "/")


def ler_json(nome, padrao):
    try:
        with open(os.path.join(ESTADO, nome), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return padrao


def gravar_json(nome, dados):
    os.makedirs(ESTADO, exist_ok=True)
    caminho = os.path.join(ESTADO, nome)
    tmp = caminho + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    os.replace(tmp, caminho)


@contextlib.contextmanager
def trava(nome="estado.lock", espera=5.0):
    """Trava simples por arquivo (O_EXCL), entre processos de gancho que rodam juntos."""
    os.makedirs(ESTADO, exist_ok=True)
    caminho = os.path.join(ESTADO, nome)
    fim = time.time() + espera
    fd = None
    while fd is None:
        try:
            fd = os.open(caminho, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(caminho) > 30:
                    os.remove(caminho)  # trava esquecida por processo morto
                    continue
            except OSError:
                pass
            if time.time() > fim:
                break
            time.sleep(0.05)
    try:
        yield
    finally:
        if fd is not None:
            os.close(fd)
            try:
                os.remove(caminho)
            except OSError:
                pass


def log(guarda, decisao, motivo, extra=None):
    try:
        os.makedirs(ESTADO, exist_ok=True)
        linha = {"quando": iso(), "guarda": guarda, "decisao": decisao, "motivo": motivo[:300]}
        if extra:
            linha.update(extra)
        with open(os.path.join(ESTADO, "guard-log.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    except OSError:
        pass


def entrada():
    try:
        bruto = sys.stdin.buffer.read().decode("utf-8", errors="replace")
        return json.loads(bruto) if bruto.strip() else {}
    except ValueError:
        return {}


def saida(obj):
    if obj:
        sys.stdout.write(json.dumps(obj, ensure_ascii=True))  # ASCII puro: o Windows grava stdout em cp1252


def decisao_pre(decisao, motivo):
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decisao,
                                   "permissionDecisionReason": motivo}}


def contexto_extra(evento, texto):
    return {"hookSpecificOutput": {"hookEventName": evento, "additionalContext": texto}}
