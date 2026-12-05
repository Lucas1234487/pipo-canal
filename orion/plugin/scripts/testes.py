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


def shell(cmd, env):
    return decisao(rodar("guard.py", "shell", {"tool_name": "Bash", "tool_input": {"command": cmd}}, env))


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
    esperar("commit -am", shell('git commit -am "x"', env), "deny")
    esperar("commit -m", shell('git commit -m "handover 0030: órion"', env), "allow")
    esperar("commit --amend", shell("git commit --amend --no-edit", env), "allow")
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


@caso("apagar_video_da_fila_nega")
def _(env, raiz):
    for c in ["rm -rf fila/2026-12-05_H", "rm fila/2026-12-05_H/upload.mp4", "git -C . rm -r fila/arquivo"]:
        esperar(c, shell(c, env), "deny")
    esperar("frames", shell("rm -rf fila/2026-12-05_H/frames", env), "allow")
    esperar("tmp", shell("rm -rf /tmp/claude-0/heavy", env), "allow")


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
