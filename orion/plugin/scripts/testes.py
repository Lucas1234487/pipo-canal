#!/usr/bin/env python3
"""Testes do Órion do PipoPop: guardas, aposentadoria, lições, pedido, veto e painel.

Uso (da raiz; no Windows, python): python3 orion/plugin/scripts/testes.py
Roda tudo numa cópia temporária (ORION_RAIZ/ORION_ESTADO): não mexe no repo nem no estado real.
Cada caso tem nome; as lições "garantidas" citam o nome do caso que as cobre.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
HOOKS = os.path.normpath(os.path.join(AQUI, "..", "hooks"))
RAIZ_REAL = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))
CASOS, FALHAS = [], []


def caso(nome):
    def dec(f):
        CASOS.append((nome, f))
        return f
    return dec


def rodar(script, modo, evento, env):
    r = subprocess.run([sys.executable, os.path.join(HOOKS, script), modo], input=json.dumps(evento).encode(),
                       capture_output=True, env=env, timeout=30)
    out = r.stdout.decode("utf-8", "replace").strip()
    return json.loads(out) if out else {}


def decisao(r):
    return ((r or {}).get("hookSpecificOutput") or {}).get("permissionDecision") or "allow"


def shell(cmd, env, cwd=None):
    ev = {"tool_name": "Bash", "tool_input": {"command": cmd}}
    if cwd:
        ev["cwd"] = cwd
    return decisao(rodar("guard.py", "shell", ev, env))


def repo_git(pasta, email="Lucas1234487@users.noreply.github.com", nome="Lucas Costa Oliveira"):
    """Repositório git de teste com identidade LOCAL (o gancho de commit lê git config user.email/user.name)."""
    os.makedirs(pasta, exist_ok=True)
    subprocess.run(["git", "init", "-q", pasta], check=True, capture_output=True)
    if email is not None:
        subprocess.run(["git", "-C", pasta, "config", "--local", "user.email", email], check=True)
    if nome is not None:
        subprocess.run(["git", "-C", pasta, "config", "--local", "user.name", nome], check=True)
    return pasta


def esperar(nome, obtido, esperado):
    if obtido != esperado:
        raise AssertionError(f"{nome}: esperado {esperado!r}, veio {obtido!r}")


# ------------------------------------------------------------------------------------------------ guard.py
@caso("git_add_amplo_nega")
def _(env, raiz):
    for c in ["git add -A", "git add .", "git -C fila add --all", "git add -u", "cd fila && git add ."]:
        esperar(c, shell(c, env), "deny")
    esperar("add pelo nome", shell("git -C fila add 2026-12-06_C/meta.json 2026-12-06_C/upload.mp4", env), "allow")


@caso("git_commit_a_e_push_forcado_negam")
def _(env, raiz):
    repo = repo_git(os.path.join(raiz, "repo_ok"))
    esperar("commit -am", shell('git commit -am "x"', env, repo), "deny")
    esperar("commit -m", shell('git commit -m "handover 0030: órion"', env, repo), "allow")
    esperar("commit --amend", shell("git commit --amend --no-edit", env, repo), "allow")
    for c in ["git push -f origin main", "git push --force-with-lease origin fila", "git push origin +main"]:
        esperar(c, shell(c, env), "deny")
    esperar("push normal", shell("git pull --rebase && git push origin main", env), "allow")


@caso("segredo_no_comando_e_no_arquivo_nega")
def _(env, raiz):
    chave = "AIza" + "Sy" + "A" * 33
    esperar("echo chave", shell(f"echo {chave} > /tmp/x", env), "deny")
    esperar("add gemini_key", shell("git add kit/gemini_key", env), "deny")
    esperar("add .env", shell("git add .env", env), "deny")
    w = {"tool_name": "Write", "tool_input": {"file_path": "/repo/docs/x.md", "content": f"chave {chave}"}}
    esperar("write no repo", decisao(rodar("guard.py", "escrita", w, env)), "deny")
    w["tool_input"]["file_path"] = "/home/lucas/.pipo/gemini_key"
    esperar("write em ~/.pipo", decisao(rodar("guard.py", "escrita", w, env)), "allow")
    w = {"tool_name": "Edit", "tool_input": {"file_path": "/repo/a.md", "old_string": "a", "new_string": "texto normal"}}
    esperar("edit normal", decisao(rodar("guard.py", "escrita", w, env)), "allow")


@caso("buffer_sem_pasta_nega")
def _(env, raiz):
    esperar("sem pasta", shell("python3 kit/buffer.py agendar --video fila/2026-12-06_C/upload.mp4", env), "deny")
    esperar("com pasta", shell("python3 kit/buffer.py agendar --pasta fila/2026-12-06_C --video x.mp4", env), "allow")
    esperar("windows sem pasta", shell(r"python kit\buffer.py agendar --video fila\2026-12-06_C\upload.mp4", env), "deny")
    esperar("windows sem pasta 2", shell(r"py .\kit\buffer.py agendar", env), "deny")
    esperar("windows com pasta", shell(r"python kit\buffer.py agendar --pasta fila\2026-12-06_C", env), "allow")


@caso("apagar_video_da_fila_nega")
def _(env, raiz):
    for c in ["rm -rf fila/2026-12-05_H", "rm fila/2026-12-05_H/upload.mp4", "git -C . rm -r fila/arquivo"]:
        esperar(c, shell(c, env), "deny")
    esperar("frames", shell("rm -rf fila/2026-12-05_H/frames", env), "allow")
    esperar("tmp", shell("rm -rf /tmp/claude-0/heavy", env), "allow")


@caso("apagar_qualquer_pasta_da_fila_nega")
def _(env, raiz):
    for c in ["rm -rf fila/2026-12-23_LD", "rm -rf fila/2026-12-25_LA", "rm -rf ./fila/2026-12-26_L3/", "rm -rf fila/2026-12-27_LF",
              "rm -rf fila/2026-12-09_LC", "rm -rf fila/2026-12-11_LH", "rm -rf fila/2026-12-14_LK", "rm -rf fila/2026-12-23_K3",
              "rm -rf fila/2026-12-22_X", "rm -rf fila", "rm -rf fila/", "rm -rf fila/*", "rm -rf fila/2026-*",
              "git rm -r fila/2026-12-23_LD", "git -C fila rm -r 2026-12-23_K1", r"Remove-Item -Recurse fila\2026-12-23_LD",
              "rm fila/2026-12-23_K1/corte.json", "find fila -name x -delete",
              "python3 -c \"import shutil; shutil.rmtree('fila/2026-12-23_LD')\"",
              "python -c \"import os; os.remove('fila/2026-12-23_LA/upload.mp4')\""]:
        esperar(c, shell(c, env), "deny")
    for c in ["rm -rf fila/2026-12-23_LD/frames", "rm -rf fila/2026-12-23_K1/tmp", "python3 -c \"import shutil; shutil.rmtree('/tmp/x')\"",
              "rm -rf episodios/ep020/frames"]:
        esperar(c, shell(c, env), "allow")


@caso("commit_autoria_so_do_lucas")
def _(env, raiz):
    ok = repo_git(os.path.join(raiz, "repo_ok"))
    esperar("normal", shell('git commit -m "fila: 2026-12-23_LD"', env, ok), "allow")
    esperar("co-authored", shell('git commit -m "x\n\nCo-Authored-By: Claude <noreply@anthropic.com>"', env, ok), "deny")
    esperar("generated", shell('git commit -m "x" -m "Generated with [Claude Code](https://claude.com/claude-code)"', env, ok), "deny")
    esperar("heredoc", shell("git commit -m \"$(cat <<'EOF'\nx\n\nCo-authored-by: Claude <noreply@anthropic.com>\nEOF\n)\"", env, ok), "deny")
    msg = os.path.join(ok, "msg.txt")
    with open(msg, "w", encoding="utf-8") as f:
        f.write("x\n\nCo-Authored-By: alguém\n")
    esperar("-F arquivo", shell("git commit -F msg.txt", env, ok), "deny")
    esperar("--author claude", shell('git commit --author="Claude <noreply@anthropic.com>" -m x', env, ok), "deny")
    esperar("-c user.email", shell('git -c user.email=outra@empresa.example.com commit -m x', env, ok), "deny")
    errado = repo_git(os.path.join(raiz, "repo_errado"), email="lucas@empresa.example.com")
    esperar("email local errado", shell('git commit -m "x"', env, errado), "deny")
    esperar("cd + email errado", shell(f'cd {errado} && git commit -m "x"', env, ok), "deny")
    nome = repo_git(os.path.join(raiz, "repo_nome"), nome="Claude")
    esperar("nome errado", shell('git commit -m "x"', env, nome), "deny")


@caso("email_telefone_cpf_no_repo_nega")
def _(env, raiz):
    def w(caminho, texto):
        ev = {"tool_name": "Write", "tool_input": {"file_path": caminho, "content": texto}}
        return decisao(rodar("guard.py", "escrita", ev, env))
    arq = os.path.join(raiz, "docs", "x.md")
    arroba = "@"
    esperar("email", w(arq, "fale com lucas" + arroba + "gmail.com"), "deny")
    esperar("email relativo", w("docs/y.md", "contato" + arroba + "pipopop.com.br"), "deny")
    esperar("telefone", w(arq, "zap (14) 9" + "9123-4567"), "deny")
    esperar("telefone +55", w(arq, "+55 14 9" + "91234567"), "deny")
    esperar("cpf", w(arq, "cpf 123.456" + ".789-09"), "deny")
    esperar("noreply github", w(arq, "Lucas1234487" + arroba + "users.noreply.github.com"), "allow")
    esperar("example", w(arq, "fulano" + arroba + "example.com"), "allow")
    esperar("git remote", w(arq, "git" + arroba + "github.com:Lucas1234487/pipo-canal.git"), "allow")
    esperar("número comum", w(arq, "sha 2026121912 e 3655 linhas, 20261219, @PipoPop, R$ 5.000,00"), "allow")
    esperar("fora do repo", w("/tmp/notas.md", "lucas" + arroba + "gmail.com"), "allow")
    ev = {"tool_name": "Edit", "tool_input": {"file_path": arq, "old_string": "a", "new_string": "ligue 14 9" + "9123-4567"}}
    esperar("edit telefone", decisao(rodar("guard.py", "escrita", ev, env)), "deny")


@caso("metricool_agendar_pergunta")
def _(env, raiz):
    for t in ("mcp__Metricool_Social_Media_Management__createScheduledPost", "mcp__Metricool_Social_Media_Management__updateScheduledPost"):
        r = rodar("guard.py", "metricool", {"tool_name": t, "tool_input": {}}, env)
        esperar(t, decisao(r), "ask")
        assert "guardrails.py" in json.dumps(r, ensure_ascii=False), "a mensagem cita o guardrails.py"
    hooks = json.load(open(os.path.join(HOOKS, "hooks.json"), encoding="utf-8"))
    import re as _re
    pats = [h["matcher"] for h in hooks["hooks"]["PreToolUse"] if "metricool" in json.dumps(h)]
    assert pats and _re.fullmatch(pats[0], "mcp__Metricool_Social_Media_Management__createScheduledPost"), pats
    assert not _re.fullmatch(pats[0], "mcp__Metricool_Social_Media_Management__getScheduledPosts")


@caso("modelos_e_teto_de_agentes")
def _(env, raiz):
    def ag(ti):
        return decisao(rodar("guard.py", "agente", {"tool_name": "Agent", "tool_input": ti}, env))
    esperar("haiku", ag({"subagent_type": "orion-pipo:produtor", "model": "haiku"}), "deny")
    esperar("fable", ag({"subagent_type": "orion-pipo:roteirista", "model": "fable"}), "ask")
    esperar("pronto sem model", ag({"subagent_type": "general-purpose"}), "deny")
    esperar("pronto com model", ag({"subagent_type": "general-purpose", "model": "sonnet"}), "allow")
    for _ in range(10):  # 1 (com model) + 10 = 11 contados
        ag({"subagent_type": "orion-pipo:produtor"})
    esperar("12º", ag({"subagent_type": "orion-pipo:produtor"}), "allow")
    esperar("13º", ag({"subagent_type": "orion-pipo:produtor"}), "ask")


@caso("chrome_site_trabalho_nega")
def _(env, raiz):
    ev = {"tool_name": "mcp__claude-in-chrome__navigate", "tool_input": {"url": "https://empresa.atlassian.net/browse/X-1"}}
    esperar("atlassian", decisao(rodar("guard.py", "chrome", ev, env)), "deny")
    ev["tool_input"]["url"] = "https://studio.youtube.com/channel/x/videos"
    esperar("studio", decisao(rodar("guard.py", "chrome", ev, env)), "allow")


@caso("chrome_fechar_aba_pergunta")
def _(env, raiz):
    ev = {"tool_name": "mcp__claude-in-chrome__tabs_close_mcp", "tool_input": {"tabId": 3}}
    esperar("fechar", decisao(rodar("guard.py", "chrome", ev, env)), "ask")


@caso("email_pergunta")
def _(env, raiz):
    ev = {"tool_name": "mcp__Gmail__send_message", "tool_input": {"to": "x"}}
    esperar("gmail", decisao(rodar("guard.py", "envio", ev, env)), "ask")


# ------------------------------------------------------------------------------------------------ regras.py
def transcript(pasta, tokens):
    caminho = os.path.join(pasta, f"t{tokens}.jsonl")
    agora = time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(time.time() - 120))
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(json.dumps({"type": "user", "timestamp": agora, "message": {"content": "oi"}}) + "\n")
        f.write(json.dumps({"type": "assistant", "timestamp": agora, "message": {
            "model": "x", "usage": {"input_tokens": 10, "cache_read_input_tokens": tokens - 10, "output_tokens": 0}}}) + "\n")
    return caminho


@caso("aposentar_60_instrui_70_bloqueia_handover_libera")
def _(env, raiz):
    cwd = os.path.join(raiz, "orion")
    sid = "abcd1234-0000-0000-0000-000000000000"
    base = {"session_id": sid, "cwd": cwd}
    ev = dict(base, prompt="como tá o canal?", transcript_path=transcript(raiz, 300000))
    esperar("30% sem ordem", rodar("regras.py", "prompt", ev, env), {})
    ev["transcript_path"] = transcript(raiz, 650000)
    r = rodar("regras.py", "prompt", ev, env)
    assert "aposentar" in json.dumps(r, ensure_ascii=False).lower(), "65% devia instruir"
    pre = dict(base, tool_name="Agent", tool_input={"subagent_type": "orion-pipo:produtor"}, transcript_path=ev["transcript_path"])
    esperar("65% ainda deixa agente", decisao(rodar("regras.py", "pre", pre, env)), "allow")
    pre["transcript_path"] = transcript(raiz, 750000)
    esperar("75% nega agente", decisao(rodar("regras.py", "pre", pre, env)), "deny")
    st = rodar("regras.py", "stop", dict(base, transcript_path=pre["transcript_path"]), env)
    esperar("75% segura o fim do turno", st.get("decision"), "block")
    hv = os.path.join(raiz, "docs", "diretor", "handovers")
    ed = dict(base, tool_name="Write", tool_input={"file_path": os.path.join(hv, "0030_x_orion.md")}, transcript_path=pre["transcript_path"])
    esperar("75% deixa escrever handover", decisao(rodar("regras.py", "pre", ed, env)), "allow")
    with open(os.path.join(hv, "0030_x_orion.md"), "w", encoding="utf-8") as f:
        f.write(f"# Handover 0030\nSessão {sid[:8]}\n")
    esperar("com handover libera", decisao(rodar("regras.py", "pre", pre, env)), "allow")
    fora = dict(pre, cwd=raiz, session_id="outra")
    esperar("sessão fora do orion não é cobrada", decisao(rodar("regras.py", "pre", fora, env)), "allow")
    sub = dict(pre, session_id="outra2", agent_id="ag1")
    esperar("subagente não é cobrado", decisao(rodar("regras.py", "pre", sub, env)), "allow")


@caso("adiar_aposentar_e_lembretes")
def _(env, raiz):
    cwd = os.path.join(raiz, "orion")
    ev = {"session_id": "ffff0000-1", "cwd": cwd, "transcript_path": transcript(raiz, 800000), "prompt": "adiar aposentar"}
    assert "adiou" in json.dumps(rodar("regras.py", "prompt", ev, env), ensure_ascii=False)
    pre = dict(ev, tool_name="Agent", tool_input={})
    esperar("adiado libera", decisao(rodar("regras.py", "pre", pre, env)), "allow")
    ev2 = {"session_id": "eeee", "cwd": cwd, "prompt": "segura o H de amanhã, não posta"}
    assert "vetar" in json.dumps(rodar("regras.py", "prompt", ev2, env), ensure_ascii=False)
    ev2["prompt"] = "já falei que a Pipo tem que estourar"
    assert "licoes.py" in json.dumps(rodar("regras.py", "prompt", ev2, env), ensure_ascii=False)


@caso("inicio_injeta_licoes")
def _(env, raiz):
    r = rodar("regras.py", "inicio", {"session_id": "x1", "cwd": os.path.join(raiz, "orion"), "source": "startup"}, env)
    txt = json.dumps(r, ensure_ascii=False)
    assert "posse" in txt and "Lições ativas" in txt, txt[:300]
    r = rodar("regras.py", "inicio", {"session_id": "x2", "cwd": raiz, "source": "startup"}, env)
    esperar("fora do orion não injeta", r, {})


# ------------------------------------------------------------------------------------------------ scripts
def script(nome, args, env):
    r = subprocess.run([sys.executable, os.path.join(AQUI, nome)] + args, capture_output=True, env=env, timeout=60)
    return r.returncode, r.stdout.decode("utf-8", "replace") + r.stderr.decode("utf-8", "replace")


@caso("licoes_add_reincidiu_garantir")
def _(env, raiz):
    rc, out = script("licoes.py", ["add", "--tema", "t", "--problema", "p", "--regra", "Regra de teste única"], env)
    assert rc == 0 and "ativa" in out, out
    lid = out.split()[0]
    rc, out = script("licoes.py", ["add", "--tema", "t", "--problema", "p", "--regra", "regra de teste única"], env)
    assert rc != 0 and "reincidiu" in out, "duplicada devia recusar"
    rc, out = script("licoes.py", ["reincidiu", "--id", lid], env)
    assert "1x" in out, out
    rc, out = script("licoes.py", ["injetar"], env)
    assert out.splitlines()[1].startswith(f"- {lid}"), "reincidente vem primeiro"
    script("licoes.py", ["garantir", "--id", lid, "--guarda", "g"], env)
    rc, out = script("licoes.py", ["injetar"], env)
    assert lid not in out, "garantida sai do contexto"


@caso("pedido_vetar_avaliar_sessao")
def _(env, raiz):
    rc, out = script("orion.py", ["pedido", "H de terror com a Loira do Banheiro", "--quando", "06/12"], env)
    assert rc == 0, out
    pautas = open(os.path.join(raiz, "docs", "sistema", "PAUTAS.md"), encoding="utf-8").read()
    i = pautas.index("## Pedidos do Lucas")
    assert "(Lucas, via Órion) para 06/12: H de terror" in pautas[i:i + 300], pautas[i:i + 300]
    fila = os.path.join(raiz, "fila")
    os.makedirs(os.path.join(fila, "2026-12-06_H"))
    with open(os.path.join(fila, "2026-12-06_H", "agendado.json"), "w") as f:
        json.dump({"youtube": {"id": "abc"}}, f)
    rc, out = script("orion.py", ["vetar", "2026-12-06_H", "Lucas não gostou do gancho"], env)
    assert rc == 0 and "JÁ AGENDADO" in out, out
    assert os.path.exists(os.path.join(fila, "2026-12-06_H", "segurar.json"))
    rc, out = script("orion.py", ["vetar", "../../etc", "x"], env)
    assert rc != 0, "pasta inválida devia recusar"
    script("orion.py", ["liberar", "2026-12-06_H"], env)
    assert not os.path.exists(os.path.join(fila, "2026-12-06_H", "segurar.json"))
    rc, out = script("orion.py", ["avaliar", "2026-12-05_H", "nota 8, pulseiras lindas"], env)
    assert rc == 0, out
    rc, out = script("orion.py", ["sessao", "abrir", "--pasta", "2026-12-06_H", "--id", "s1"], env)
    assert rc == 0, out
    rc, out = script("orion.py", ["sessao", "abrir", "--pasta", "2026-12-06_H", "--id", "s2"], env)
    assert rc != 0, "gerente duplicado devia recusar"
    rc, out = script("orion.py", ["posse"], env)
    assert rc == 0 and "2026-12-06_H" in out, out


@caso("painel_gera")
def _(env, raiz):
    rc, out = script("painel.py", [], env)
    assert rc == 0, out
    t = open(os.path.join(raiz, "orion", "painel", "index.html"), encoding="utf-8").read()
    assert "Precisa de você" in t and "Lições do Órion" in t


def montar():
    tmp = tempfile.mkdtemp(prefix="orion-teste-")
    for rel in ["docs/sistema/PAUTAS.md", "docs/diretor/PENDENTE_LUCAS.md", "docs/diretor/DECISOES_LUCAS.md",
                "docs/diretor/ESTADO.md", "dados/metricas.jsonl"]:
        src = os.path.join(RAIZ_REAL, rel)
        dst = os.path.join(tmp, rel)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(src):
            shutil.copy(src, dst)
    os.makedirs(os.path.join(tmp, "docs", "diretor", "handovers"), exist_ok=True)
    os.makedirs(os.path.join(tmp, "orion", "estado"), exist_ok=True)
    shutil.copy(os.path.join(RAIZ_REAL, "orion", "config.json"), os.path.join(tmp, "orion", "config.json"))
    env = dict(os.environ, ORION_RAIZ=tmp, ORION_ESTADO=os.path.join(tmp, "orion", "estado"), PYTHONIOENCODING="utf-8")
    with open(os.path.join(tmp, "orion", "estado", "licoes.json"), "w", encoding="utf-8") as f:
        json.dump({"licoes": [{"id": "L001", "tema": "x", "problema": "p", "regra": "lição semente", "status": "ativa",
                               "reincidencias": 0, "criada": "2026-12-05", "atualizada": "2026-12-05"}]}, f)
    return tmp, env


def main():
    ok = 0
    for nome, f in CASOS:
        tmp, env = montar()
        try:
            f(env, tmp)
            ok += 1
            print(f"ok    {nome}")
        except Exception as erro:  # noqa: BLE001
            FALHAS.append(nome)
            print(f"FALHA {nome}: {erro}")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{ok}/{len(CASOS)} ok")
    sys.exit(1 if FALHAS else 0)


if __name__ == "__main__":
    main()
