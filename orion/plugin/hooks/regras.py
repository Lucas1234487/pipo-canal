#!/usr/bin/env python3
"""Disciplina do Órion e dos gerentes: aposentar por contexto, lições na sessão, veto e reclamação do Lucas.

Uso: python3 regras.py <modo>   (JSON do gancho no stdin)
  inicio  SessionStart       injeta lições ativas, gerentes ativos e a ordem de posse; marca compactação
  prompt  UserPromptSubmit   contexto >= instruir → ordem de aposentar; "adiar aposentar"; lembrete de veto e de lição
  pre     PreToolUse         contexto >= bloquear (ou compactou) sem handover → nega Agent e edição fora dos handovers
  stop    Stop               contexto >= bloquear sem handover → o turno continua até o handover

Vale só para a sessão principal do Órion (aberta em orion/) e para gerentes registrados (orion.py sessao) ou com
título "Gerente …". Subagentes têm contexto próprio e aposentam no fim da tarefa.

O % de contexto vem do fim do transcript: tokens da última resposta (entrada + cache + saída) ÷ janela (config).
"""
import datetime
import glob
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import (ESTADO, ORION, RAIZ, config, contexto_extra, decisao_pre, entrada, gravar_json, hoje, iso,  # noqa: E402
                   ler_json, log, norm, saida, trava, ts)

PASTAS_HANDOVER = [os.path.join(RAIZ, "docs", "diretor", "handovers"), os.path.join(ESTADO, "handovers")]
TRABALHO = {"Agent", "Task", "Edit", "Write", "MultiEdit", "NotebookEdit"}
VETO = re.compile(r"\b(segura|segure|n[aã]o posta|n[aã]o publica|tira (esse|o v[ií]deo|do ar)|despublica|veto)\b", re.I)
RECLAMACAO = re.compile(r"(j[aá] falei|j[aá] disse|de novo isso|n[aã]o devia ter que|quantas vezes|outra vez isso|"
                        r"eu avisei|n[aã]o era (pra|para) isso|t[aá] errado de novo)", re.I)


def sid_curto(sid):
    return str(sid or "").replace("local_", "")


# ---------------------------------------------------------------------------------------------- contexto
def ler_cauda(caminho, max_bytes=16 * 1024 * 1024, bloco=512 * 1024):
    """Linhas do fim do transcript para o começo, sem ler o arquivo inteiro."""
    with open(caminho, "rb") as f:
        f.seek(0, os.SEEK_END)
        pos, resto, lidos = f.tell(), b"", 0
        while pos > 0 and lidos < max_bytes:
            n = min(bloco, pos)
            pos -= n
            f.seek(pos)
            dados = f.read(n) + resto
            lidos += n
            partes = dados.split(b"\n")
            resto = partes[0]
            for linha in reversed(partes[1:]):
                if linha.strip():
                    yield linha
        if resto.strip() and pos == 0:
            yield resto


def ultimo_uso(caminho):
    if not caminho or not os.path.exists(caminho):
        return None
    for linha in ler_cauda(caminho):
        if b'"usage"' not in linha:
            continue
        try:
            e = json.loads(linha.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            continue
        if e.get("type") != "assistant" or e.get("isSidechain"):
            continue
        u = (e.get("message") or {}).get("usage") or {}
        tokens = sum(int(u.get(k) or 0) for k in ("input_tokens", "cache_creation_input_tokens",
                                                  "cache_read_input_tokens", "output_tokens"))
        if tokens:
            return tokens
    return None


def inicio_sessao(caminho):
    try:
        with open(caminho, "rb") as f:
            for _ in range(200):
                linha = f.readline()
                if not linha:
                    break
                m = re.search(rb'"timestamp"\s*:\s*"([^"]+)"', linha)
                if m:
                    return ts(m.group(1).decode())
    except (OSError, TypeError):
        pass
    return 0.0


def papel(e):
    """('orion', '') | ('gerente', pasta) | None."""
    if e.get("agent_id"):
        return None
    sid = sid_curto(e.get("session_id"))
    for s in (ler_json("sessoes.json", {}).get("sessoes") or []):
        if sid and sid_curto(s.get("id")) == sid and s.get("status") != "aposentado":
            return ("gerente", s.get("pasta") or "")
    est = (ler_json("guardas-estado.json", {}).get("sessoes") or {}).get(sid) or {}
    m = re.match(r"\s*Gerente\s+(\S+)", est.get("titulo") or "", re.I)
    if m:
        return ("gerente", m.group(1))
    cwd = norm(os.path.abspath(e.get("cwd") or "")).rstrip("/")
    if cwd == norm(ORION) or cwd.startswith(norm(ORION) + "/"):
        return ("orion", "")
    return None


def handover_valido(sid, inicio):
    """Handover de hoje, escrito depois do início da sessão, que cita o id dela (ou os 8 primeiros caracteres)."""
    meia_noite = datetime.datetime.combine(datetime.date.today(), datetime.time()).timestamp()
    limite = max(inicio or 0, meia_noite) - 60
    sid = sid_curto(sid)
    if not sid:
        return None
    for pasta in PASTAS_HANDOVER:
        for arq in glob.glob(os.path.join(pasta, "*.md")):
            try:
                if os.path.getmtime(arq) < limite:
                    continue
                with open(arq, encoding="utf-8", errors="replace") as f:
                    texto = f.read()
            except OSError:
                continue
            if sid in texto or sid[:8] in texto:
                return arq
    return None


def situacao(e):
    p = papel(e)
    if not p:
        return None
    cfg = config()["contexto"]
    sid = sid_curto(e.get("session_id"))
    est = (ler_json("guardas-estado.json", {}).get("sessoes") or {}).get(sid) or {}
    inicio = inicio_sessao(e.get("transcript_path"))
    tokens = ultimo_uso(e.get("transcript_path"))
    janela = int(cfg["janela"])
    pct = 100.0 * tokens / janela if tokens else 0.0
    compactou = ts(est.get("compactouEm")) > 0 and ts(est.get("compactouEm")) >= inicio - 1
    r = {"papel": p, "pct": pct, "compactou": compactou, "sid": sid,
         "instruir": cfg["instruir"], "bloquear": cfg["bloquear"]}
    if pct < cfg["instruir"] and not compactou:
        return {**r, "nivel": "ok"}
    h = handover_valido(sid, inicio)
    if h:
        return {**r, "nivel": "feito", "handover": norm(h)}
    if time.time() < ts(est.get("adiadoAte")):
        return {**r, "nivel": "adiado"}
    return {**r, "nivel": "bloquear" if (pct >= cfg["bloquear"] or compactou) else "instruir"}


def motivo(r):
    if r["compactou"] and r["pct"] < r["instruir"]:
        return "esta sessão foi compactada (1ª compactação = hora de aposentar)"
    return f"contexto desta sessão em {r['pct']:.0f}% (gatilho {r['instruir']}%, bloqueio em {r['bloquear']}%)"


def ordem(r):
    quem = "do Órion" if r["papel"][0] == "orion" else f"do gerente {r['papel'][1]}".rstrip()
    onde = ("docs/diretor/handovers/NNNN_<data>_orion-<assunto>.md" if r["papel"][0] == "orion"
            else f"orion/estado/handovers/{r['papel'][1] or '<pasta>'}-{hoje()}.md")
    return (f"Regra de aposentar {quem}: {motivo(r)} e ainda não há handover desta sessão hoje. Termine só o que já está "
            f"no fim (push, agendamento em curso), não comece vídeo, agente ou rodada nova, e rode a skill "
            f"orion-pipo:aposentar: handover em {onde} citando o id desta sessão ({r['sid']}). Só o Lucas adia "
            f"(\"adiar aposentar\").")


def gravar_sessao(sid, **campos):
    with trava():
        est = ler_json("guardas-estado.json", {})
        s = est.setdefault("sessoes", {}).setdefault(sid_curto(sid), {})
        s.update(campos)
        s["visto"] = iso()
        sess = est["sessoes"]
        if len(sess) > 60:
            for k in sorted(sess, key=lambda k: sess[k].get("visto", ""))[: len(sess) - 60]:
                del sess[k]
        gravar_json("guardas-estado.json", est)


# ---------------------------------------------------------------------------------------------- modos
def inicio(e):
    sid = e.get("session_id")
    if str(e.get("source") or "") == "compact":
        gravar_sessao(sid, compactouEm=iso())
    p = papel(e)
    if not p:
        return None
    linhas = []
    if p[0] == "orion":
        linhas.append("Você é o Órion do PipoPop (orion/CLAUDE.md). Posse: `python3 orion/plugin/scripts/orion.py posse` "
                      "a partir da raiz do repo, depois leia só docs/diretor/ESTADO.md.")
    else:
        linhas.append(f"Você é o gerente de vídeo de {p[1] or '(pasta)'}: siga a skill orion-pipo:gerente-video.")
    linhas.append(f"Id desta sessão (cite no handover): {sid_curto(sid)}.")
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
        import licoes  # noqa: E402
        txt = licoes.texto_injetar()
        if txt:
            linhas.append(txt)
    except Exception as erro:  # noqa: BLE001
        log("regras-inicio", "erro", str(erro))
    ativos = [s for s in (ler_json("sessoes.json", {}).get("sessoes") or []) if s.get("status") == "ativo"]
    if ativos and p[0] == "orion":
        linhas.append("Gerentes ativos: " + "; ".join(f"{s.get('pasta')} ({s.get('papel')}, id {s.get('id')})" for s in ativos))
    if str(e.get("source") or "") == "compact":
        linhas.append("Esta sessão foi COMPACTADA: hora de aposentar (skill orion-pipo:aposentar) antes de trabalho novo.")
    return contexto_extra("SessionStart", "\n".join(linhas))


def prompt(e):
    texto = str(e.get("prompt") or "")
    lembretes = []
    if re.search(r"\badiar aposentar\b", texto, re.I):
        minutos = int(config()["contexto"]["adiar_min"])
        gravar_sessao(e.get("session_id"), adiadoAte=iso(datetime.datetime.now() + datetime.timedelta(minutes=minutos)))
        lembretes.append(f"O Lucas adiou a aposentadoria por {minutos} min.")
    else:
        r = situacao(e)
        if r and r["nivel"] in ("instruir", "bloquear"):
            lembretes.append(ordem(r))
    if VETO.search(texto):
        lembretes.append("Possível VETO do Lucas: se ele quer segurar um vídeo, rode a skill orion-pipo:vetar AGORA "
                         "(segurar.json e, se já agendado, tirar do ar/da fila) antes de qualquer outra coisa.")
    if RECLAMACAO.search(texto):
        lembretes.append("O Lucas está reclamando de algo repetido: registre a lição na hora (licoes.py add, ou "
                         "licoes.py reincidiu --id se já existia) e, se for sobre vídeo, no caderno do papel.")
    return contexto_extra("UserPromptSubmit", " ".join(lembretes)) if lembretes else None


def libera_edicao(ti):
    caminho = norm(os.path.abspath(str(ti.get("file_path") or ti.get("notebook_path") or "")))
    return any(caminho.startswith(norm(os.path.abspath(p)) + "/") for p in PASTAS_HANDOVER)


def pre(e):
    tool = str(e.get("tool_name") or "")
    if tool not in TRABALHO:
        return None
    if tool not in ("Agent", "Task") and libera_edicao(e.get("tool_input") or {}):
        return None
    r = situacao(e)
    if r and r["nivel"] == "bloquear":
        log("aposentar", "deny", motivo(r), {"sessao": r["sid"]})
        return decisao_pre("deny", ordem(r) + " Até lá, Agent e edições fora dos handovers ficam bloqueados.")
    return None


def stop(e):
    if e.get("stop_hook_active"):
        return None
    r = situacao(e)
    if r and r["nivel"] == "bloquear":
        log("aposentar", "block-stop", motivo(r), {"sessao": r["sid"]})
        return {"decision": "block", "reason": ordem(r)}
    return None


MODOS = {"inicio": inicio, "prompt": prompt, "pre": pre, "stop": stop}


def main():
    modo = sys.argv[1] if len(sys.argv) > 1 else ""
    e = entrada()
    try:
        r = MODOS[modo](e) if modo in MODOS else None
    except Exception as erro:  # noqa: BLE001  (disciplina falha aberta: nunca trava o canal por erro do gancho)
        log("regras-" + modo, "erro", f"{type(erro).__name__}: {erro}")
        r = None
    saida(r)


if __name__ == "__main__":
    main()
