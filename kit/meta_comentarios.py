#!/usr/bin/env python3
"""Comentários do Instagram e do Facebook pela API da Meta (backlog B6): publicar o comentário da pergunta, listar e responder,
sem depender do Chrome do Lucas. O token (instagram_manage_comments + pages_manage_engagement) fica em ~/.pipo/meta_token
(ou META_TOKEN); nunca é impresso. Graph API v21.0.

Uso:
  python3 kit/meta_comentarios.py comentar --rede instagram|facebook --id <media_id|post_id> --texto "..."
  python3 kit/meta_comentarios.py listar   --rede instagram|facebook --id <media_id|post_id>
  python3 kit/meta_comentarios.py responder --rede instagram|facebook --id <comment_id> --texto "..."
  python3 kit/meta_comentarios.py pendentes [--aplicar]   # lê docs/diretor/redes/comentarios_pendentes.json

LIMITES (conhecimento do autor, NÃO verificado ao vivo: confirmar na documentação da Meta): não existe endpoint para FIXAR comentário no Instagram nem no Facebook;
o fixado de IG/FB continua pelo Chrome (janela). Pela API dá para: comentar, listar, responder e (IG) ocultar. Para `pendentes`,
só entram itens com `media_id`/`post_id` gravados em comentarios_pendentes.json (quem publicou grava o id).
"""
import json, os, sys, urllib.parse, urllib.request

GRAPH = "https://graph.facebook.com/v21.0"
PENDENTES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "diretor", "redes", "comentarios_pendentes.json")


def token():
    p = os.path.expanduser("~/.pipo/meta_token")
    if os.path.exists(p):
        return open(p, encoding="utf-8").read().strip()
    t = os.environ.get("META_TOKEN")
    if not t:
        sys.exit("sem token da Meta: grave ~/.pipo/meta_token (Drive 'PipoPop - segredos')")
    return t


def _http(metodo, caminho, dados=None, tok=None):
    """Devolve (status, json). O token vai no corpo/consulta e NUNCA em mensagem de erro."""
    dados = dict(dados or {}, access_token=tok or token())
    url = GRAPH + caminho
    corpo = None
    if metodo == "GET":
        url += "?" + urllib.parse.urlencode(dados)
    else:
        corpo = urllib.parse.urlencode(dados).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=corpo, method=metodo), timeout=30) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read() or b"{}")
        except Exception:
            return e.code, {}


def _erro(r):
    e = (r or {}).get("error") or {}
    return f"{e.get('code', '?')}: {str(e.get('message', 'erro'))[:100]}"


def comentar(rede, alvo, texto, http=_http):
    """Comenta na mídia (IG: media_id) ou no post (FB: post_id). Devolve (ok, id_ou_erro)."""
    if not texto.strip():
        return False, "texto vazio"
    st, r = http("POST", f"/{alvo}/comments", {"message": texto})
    return (True, r["id"]) if st == 200 and r.get("id") else (False, _erro(r))


def listar(rede, alvo, http=_http):
    campos = "id,text,username,timestamp,like_count" if rede == "instagram" else "id,message,from,created_time,like_count"
    st, r = http("GET", f"/{alvo}/comments", {"fields": campos, "limit": 50})
    return (True, r.get("data", [])) if st == 200 else (False, _erro(r))


def responder(rede, comentario_id, texto, http=_http):
    """IG: POST /{comment-id}/replies; FB: POST /{comment-id}/comments."""
    if not texto.strip():
        return False, "texto vazio"
    sub = "replies" if rede == "instagram" else "comments"
    st, r = http("POST", f"/{comentario_id}/{sub}", {"message": texto})
    return (True, r["id"]) if st == 200 and r.get("id") else (False, _erro(r))


def aplicar_pendentes(lista, http=_http, aplicar=False):
    """Passa por comentarios_pendentes.json: itens `feito` falsos, de IG/FB, com id da mídia/post. Devolve (feitos, sem_id, erros)
    e, com aplicar=True, comenta e marca feito/via='api_meta' na própria lista."""
    feitos, sem_id, erros = [], [], []
    for i, x in enumerate(lista):
        if x.get("feito") or x.get("descartado") or x.get("rede") not in ("instagram", "facebook"):
            continue
        alvo = x.get("media_id") or x.get("post_id")
        if not alvo:
            sem_id.append(i); continue
        if not aplicar:
            feitos.append(i); continue
        ok, r = comentar(x["rede"], alvo, x.get("comentario", ""), http)
        if ok:
            x["feito"] = True; x["via"] = "api_meta"; x["comentario_id"] = r; feitos.append(i)
        else:
            erros.append((i, r))
    return feitos, sem_id, erros


if __name__ == "__main__":
    a = sys.argv[1:]
    def opt(n):
        return a[a.index(n) + 1] if n in a else None
    if not a:
        print(__doc__); sys.exit(2)
    if a[0] == "pendentes":
        L = json.load(open(PENDENTES, encoding="utf-8"))
        f, s, e = aplicar_pendentes(L, aplicar="--aplicar" in a)
        if "--aplicar" in a:
            json.dump(L, open(PENDENTES, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{'publicados' if '--aplicar' in a else 'prontos'}: {len(f)} | sem id da mídia (Chrome): {len(s)} | erros: {e or '-'}")
        sys.exit(1 if e else 0)
    rede, alvo, texto = opt("--rede"), opt("--id"), opt("--texto") or ""
    if a[0] == "comentar":
        ok, r = comentar(rede, alvo, texto)
    elif a[0] == "responder":
        ok, r = responder(rede, alvo, texto)
    elif a[0] == "listar":
        ok, r = listar(rede, alvo)
    else:
        print(__doc__); sys.exit(2)
    print(json.dumps(r, ensure_ascii=False) if ok else "ERRO " + str(r))
    sys.exit(0 if ok else 1)
