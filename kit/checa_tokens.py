#!/usr/bin/env python3
"""Checagem diária barata dos tokens do YouTube e da Meta (backlog B3, auditoria 3 de 14/12: o yt_token em modo teste venceu
em 14/12 e o caminho "pendente_api" sumiu em silêncio). NÃO usa modelo: só testa e imprime; quem roda (a vigia, a produção
ou o Órion local) manda o aviso pelo app do Claude (SendUserMessage curto) quando a saída for 1.

Uso:
  python3 kit/checa_tokens.py [--dir ~/.pipo] [--json]
Arquivos (no --dir, padrão ~/.pipo; ou nas variáveis PIPO_YT_TOKEN / PIPO_META_TOKEN com o caminho do arquivo):
  yt_token.json   OAuth do YouTube (google-auth: refresh_token, client_id, client_secret; opcional yt_oauth.json com "installed")
  meta_token      texto puro com o token da Meta (página/Instagram)
Saída: 0 = tudo certo (silêncio é bom); 1 = algum token falhou/vencido ou vence em < 3 dias (AVISAR o Lucas);
2 = nenhum arquivo de token neste computador (a checagem não se aplica aqui; não é falha).
Nunca imprime o token. OAuth em modo teste vence a cada 7 dias: o aviso vem ANTES (idade do arquivo >= 6 dias).
"""
import json, os, sys, time, urllib.parse, urllib.request

DIAS_AVISO_YT = 6          # refresh_token em modo teste vence em 7 dias
DIAS_AVISO_META = 3
ESCOPO_ANALYTICS = "https://www.googleapis.com/auth/yt-analytics.readonly"   # o guardrail semanal (44) lê retenção e inscritos


def _http(url, dados=None):
    """GET (ou POST com `dados` dict). Devolve (status, json). Injetável nos testes."""
    req = urllib.request.Request(url, data=urllib.parse.urlencode(dados).encode() if dados else None)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read() or b"{}")
        except Exception:
            return e.code, {}
    except Exception as e:
        return 0, {"erro_rede": str(e)[:120]}


def _achar(dirs, env, nome):
    p = os.environ.get(env)
    if p and os.path.exists(p):
        return p
    p = os.path.join(dirs, nome)
    return p if os.path.exists(p) else None


def checa_youtube(caminho, http=_http, agora=None):
    """(estado, mensagem): estado 'ok' | 'falha' | 'aviso'. Renova o access_token com o refresh_token (não grava nada)."""
    agora = agora or time.time()
    try:
        t = json.load(open(caminho, encoding="utf-8"))
    except Exception as e:
        return "falha", f"yt_token.json ilegível ({type(e).__name__})"
    cid, sec = t.get("client_id"), t.get("client_secret")
    if not (cid and sec):
        try:
            ins = json.load(open(os.path.join(os.path.dirname(caminho), "yt_oauth.json"), encoding="utf-8"))
            ins = ins.get("installed") or ins.get("web") or ins
            cid, sec = ins.get("client_id"), ins.get("client_secret")
        except Exception:
            pass
    if not (t.get("refresh_token") and cid and sec):
        return "falha", "yt_token.json sem refresh_token/client_id/client_secret: refazer o login do YouTube"
    st, r = http(t.get("token_uri") or "https://oauth2.googleapis.com/token",
                 {"client_id": cid, "client_secret": sec, "refresh_token": t["refresh_token"], "grant_type": "refresh_token"})
    if st == 0:
        return "aviso", f"sem rede para testar o YouTube ({r.get('erro_rede', '')})"
    if st != 200 or not r.get("access_token"):
        return "falha", f"YouTube: token recusado ({r.get('error', st)}): refazer o login (modo teste vence a cada 7 dias)"
    concedido = r.get("scope")   # o Google devolve o que foi CONCEDIDO (a pessoa pode desmarcar na tela de consentimento)
    if concedido and ESCOPO_ANALYTICS not in concedido.split():
        return "falha", "YouTube: token sem o escopo yt-analytics.readonly (o guardrail semanal não lê a Analytics): refazer o login marcando todas as caixas"
    idade = (agora - os.path.getmtime(caminho)) / 86400
    if idade >= DIAS_AVISO_YT:
        return "aviso", f"YouTube ok, mas yt_token.json tem {idade:.1f} dias (modo teste vence em 7): renove antes"
    return "ok", f"YouTube ok (arquivo de {idade:.1f} dias)"


def checa_meta(caminho, http=_http, agora=None):
    agora = agora or time.time()
    try:
        tok = open(caminho, encoding="utf-8").read().strip()
    except Exception as e:
        return "falha", f"meta_token ilegível ({type(e).__name__})"
    if not tok:
        return "falha", "meta_token vazio"
    q = urllib.parse.urlencode({"input_token": tok, "access_token": tok})
    st, r = http("https://graph.facebook.com/v21.0/debug_token?" + q)
    if st == 0:
        return "aviso", f"sem rede para testar a Meta ({r.get('erro_rede', '')})"
    d = r.get("data") or {}
    if st != 200 or not d.get("is_valid"):
        msg = (d.get("error") or r.get("error") or {}).get("message", st)
        return "falha", f"Meta: token inválido ou vencido ({str(msg)[:80]}): gerar outro"
    exp = d.get("expires_at") or 0
    if exp:
        dias = (exp - agora) / 86400
        if dias < DIAS_AVISO_META:
            return "aviso", f"Meta: token vence em {dias:.1f} dias"
        return "ok", f"Meta ok (vence em {dias:.0f} dias)"
    return "ok", "Meta ok (sem data de vencimento)"


def roda(dirs, http=_http, agora=None):
    """Lista [(nome, estado, msg)] dos tokens que existem neste computador."""
    out = []
    p = _achar(dirs, "PIPO_YT_TOKEN", "yt_token.json")
    if p:
        out.append(("youtube",) + checa_youtube(p, http, agora))
    p = _achar(dirs, "PIPO_META_TOKEN", "meta_token")
    if p:
        out.append(("meta",) + checa_meta(p, http, agora))
    return out


def codigo(res):
    if not res:
        return 2
    return 1 if any(e in ("falha", "aviso") and (e == "falha" or "vence" in m or "dias" in m) for _, e, m in res) else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    d = os.path.expanduser(a[a.index("--dir") + 1]) if "--dir" in a else os.path.expanduser("~/.pipo")
    res = roda(d)
    if "--json" in a:
        print(json.dumps([{"token": n, "estado": e, "msg": m} for n, e, m in res], ensure_ascii=False))
    else:
        for n, e, m in res:
            print(f"{e.upper():6} {n}: {m}")
        if not res:
            print(f"nenhum token em {d} (checagem não se aplica a este computador)")
    sys.exit(codigo(res))
