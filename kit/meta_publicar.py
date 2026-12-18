#!/usr/bin/env python3
"""Publica o Reel do INSTAGRAM pela API da Meta (backlog D1, 18/12): caminho 1 do IG, com o Chrome (janela) e o Buffer de reserva.
O Facebook continua pelo Chrome, porque só o Business Suite põe música. Roda no PC do Lucas (Órion local), onde está o token
(~/.pipo/meta_token ou META_TOKEN; nunca é impresso). Graph API v21.0, upload resumable (arquivo local, sem URL pública).

Uso:
  python3 kit/meta_publicar.py reel --pasta fila/AAAA-MM-DD_X [--aplicar] [--ja]
  python3 kit/meta_publicar.py pendentes --fila <raiz da fila> [--aplicar]

Sem --aplicar é só simulação: mostra o que faria e não chama a API. É POST PÚBLICO: --aplicar só em pasta que o Lucas já
liberou para publicar (mesma regra da janela e do Buffer); nunca para teste.

LIMITES (documentação da Meta conferida em 18/12): a API do Instagram NÃO agenda; `media_publish` publica na hora. Por isso o
script só publica pasta cujo horário do IG já chegou (até 48 h de atraso); antes disso recusa, a não ser com --ja. Precisa de
token com instagram_content_publish (Login do Facebook) e limite de 50 posts por 24 h pela API. Sem música em alta pela API: vai o
upload_pt_yt.mp4 (PT COM a nossa cama, o mesmo do fallback do Buffer); sem ele, o upload_pt.mp4.

Nunca publica duas vezes: recusa se o agendado.json já tem id do Instagram (API, Buffer ou janela) ou `publicado: true`.
Ao publicar, grava em agendado.json `ig_fb.instagram` (media_id), `instagram_via` e `instagram_em`, no formato que as janelas de
13 a 16/12 já usavam (o FB segue pendente para a janela)
e põe o comentário da pergunta em docs/diretor/redes/comentarios_pendentes.json com o media_id, para o meta_comentarios.py.
"""
import json, os, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import idioma  # noqa: E402
import meta_comentarios as mc  # noqa: E402

ATRASO_MAX = timedelta(hours=48)
IG_ID_ARQ = os.path.expanduser("~/.pipo/ig_user_id")


def _rupload(uri, corpo, tok=None):
    """POST do arquivo inteiro no rupload da Meta. Devolve (status, json). Token só no cabeçalho, nunca em mensagem."""
    req = urllib.request.Request(uri, data=corpo, method="POST", headers={
        "Authorization": "OAuth " + (tok or mc.token()), "offset": "0", "file_size": str(len(corpo))})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read() or b"{}")
        except Exception:
            return e.code, {}


def ig_user_id(http=mc._http):
    """Id da conta do Instagram (@pipo.pop88): PIPO_IG_USER_ID, ~/.pipo/ig_user_id ou descoberto pelo token (e guardado)."""
    v = os.environ.get("PIPO_IG_USER_ID")
    if v:
        return v
    if os.path.exists(IG_ID_ARQ):
        return open(IG_ID_ARQ, encoding="utf-8").read().strip()
    achado = None
    st, r = http("GET", "/me", {"fields": "instagram_business_account"})
    if st == 200 and (r.get("instagram_business_account") or {}).get("id"):
        achado = r["instagram_business_account"]["id"]
    else:
        st, r = http("GET", "/me/accounts", {"fields": "instagram_business_account"})
        for p in (r.get("data") or []) if st == 200 else []:
            if (p.get("instagram_business_account") or {}).get("id"):
                achado = p["instagram_business_account"]["id"]; break
    if not achado:
        return None
    try:
        os.makedirs(os.path.dirname(IG_ID_ARQ), exist_ok=True)
        with open(IG_ID_ARQ, "w", encoding="utf-8") as f:
            f.write(achado)
        os.chmod(IG_ID_ARQ, 0o600)
    except OSError:
        pass
    return achado


def _ler(pasta, nome):
    p = os.path.join(pasta, nome)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}


def horario_ig(ag, meta):
    ig = ag.get("ig_fb") or ag.get("meta_ig_fb") or {}
    h = (ig.get("horario") if isinstance(ig, dict) else None) or meta.get("horario_ig_fb")
    return datetime.fromisoformat(h) if h else None


def ja_tem_instagram(ag):
    """Motivo para NÃO publicar (já existe IG por algum caminho) ou None."""
    ig = ag.get("ig_fb") or ag.get("meta_ig_fb") or {}
    if not isinstance(ig, dict):
        return "ig_fb em formato antigo: conferir à mão"
    if ig.get("publicado") is True:
        return "ig_fb já publicado"
    v = ig.get("instagram") or ig.get("instagram_id")
    if v:   # formato das janelas de 13 a 16/12: id em texto (ou "programado no Business Suite"), com instagram_via
        return f"Instagram já tem registro ({ig.get('instagram_via', 'via ?')}): {str(v)[:30]}"
    if (ig.get("ids") or {}).get("instagram") or ig.get("ig") or ag.get("ig"):
        return f"Instagram já tem id ({ig.get('via', '?')}): Buffer ou janela já cuidou"
    return None


def plano(pasta, agora, ja=False):
    """(ok, dict) com o que seria publicado, ou (False, motivo)."""
    ag, meta = _ler(pasta, "agendado.json"), _ler(pasta, "meta.json")
    if not meta:
        return False, "sem meta.json"
    m = ja_tem_instagram(ag)
    if m:
        return False, m
    h = horario_ig(ag, meta)
    if h is None:
        return False, "sem horário do IG (agendado.json ig_fb.horario ou meta.horario_ig_fb)"
    ag_local = agora if agora.tzinfo else agora.replace(tzinfo=h.tzinfo)
    if h > ag_local and not ja:
        return False, f"horário do IG ainda não chegou ({h.isoformat(timespec='minutes')}); a API não agenda"
    if ag_local - h > ATRASO_MAX:
        return False, f"atrasado mais de 48 h ({h.isoformat(timespec='minutes')}): decidir com o Lucas"
    video = idioma.arquivo_da_rede("instagram", h.isoformat(), pasta, fallback=True)
    if not os.path.exists(os.path.join(pasta, video)):
        return False, f"sem {video}"
    titulo, descricao, comentario = idioma.textos_da_rede(meta, "instagram", h.isoformat())
    legenda = (titulo + "\n\n" + descricao) if titulo and titulo not in descricao else descricao
    if not legenda.strip():
        return False, "legenda vazia"
    return True, {"video": video, "legenda": legenda[:2200], "comentario": comentario, "horario": h.isoformat()}


def publicar(pasta, p, http=mc._http, rup=_rupload, dormir=time.sleep, espera_max=600):
    """Cria o contêiner resumable, sobe o arquivo, espera FINISHED e publica. Devolve (ok, media_id_ou_erro)."""
    ig = ig_user_id(http)
    if not ig:
        return False, "não achei a conta do Instagram pelo token (grave ~/.pipo/ig_user_id)"
    st, r = http("POST", f"/{ig}/media", {"media_type": "REELS", "upload_type": "resumable",
                                          "caption": p["legenda"]})
    if st != 200 or not r.get("id") or not r.get("uri"):
        return False, "contêiner: " + mc._erro(r)
    cont, uri = r["id"], r["uri"]
    corpo = open(os.path.join(pasta, p["video"]), "rb").read()
    st, r = rup(uri, corpo)
    if st != 200 or r.get("success") is False:
        return False, "upload: " + mc._erro(r)
    passou = 0
    while True:
        st, r = http("GET", f"/{cont}", {"fields": "status_code,status"})
        cod = (r or {}).get("status_code")
        if cod == "FINISHED":
            break
        if st != 200 or cod in ("ERROR", "EXPIRED"):
            return False, f"processamento: {cod or mc._erro(r)} {str((r or {}).get('status', ''))[:80]}"
        if passou >= espera_max:
            return False, f"processamento demorou mais de {espera_max // 60} min (contêiner {cont}); tentar media_publish depois"
        dormir(10); passou += 10
    st, r = http("POST", f"/{ig}/media_publish", {"creation_id": cont})
    if st != 200 or not r.get("id"):
        return False, "media_publish: " + mc._erro(r)
    return True, r["id"]


def registrar(pasta, p, media_id, agora, pendentes_arq=mc.PENDENTES):
    arq = os.path.join(pasta, "agendado.json")
    ag = _ler(pasta, "agendado.json")
    ig = ag.setdefault("ig_fb", {})
    ig.setdefault("horario", p["horario"])
    ig["instagram"] = media_id   # mesmo formato das janelas de 13 a 16/12
    ig["instagram_via"] = f"api_meta, sem música (kit/meta_publicar.py, {p['video']})"
    ig["instagram_em"] = agora.isoformat(timespec="minutes")
    json.dump(ag, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    if p.get("comentario") and os.path.exists(pendentes_arq):
        L = json.load(open(pendentes_arq, encoding="utf-8"))
        L.append({"rede": "instagram", "pasta": "fila/" + os.path.basename(os.path.normpath(pasta)), "publica_em": p["horario"],
                  "via": "api_meta", "comentario": p["comentario"], "feito": False, "media_id": media_id})
        json.dump(L, open(pendentes_arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def pendentes(fila, agora):
    """Pastas da fila prontas para o IG pela API, em ordem de horário (parte 1 de série antes da 2)."""
    out = []
    for nome in sorted(os.listdir(fila)):
        pasta = os.path.join(fila, nome)
        if not os.path.isdir(pasta) or nome.startswith(("_", ".")) or not os.path.exists(os.path.join(pasta, "meta.json")):
            continue
        try:
            ok, p = plano(pasta, agora)
        except (ValueError, AttributeError, TypeError) as e:   # agendado/meta antigos ou quebrados: não publica
            ok, p = False, str(e)
        if ok:
            out.append((p["horario"], nome, pasta, p))
    return [x[1:] for x in sorted(out)]


def _agora():
    return datetime.now().astimezone()


if __name__ == "__main__":
    a = sys.argv[1:]
    def opt(n):
        return a[a.index(n) + 1] if n in a else None
    if not a or a[0] not in ("reel", "pendentes"):
        print(__doc__); sys.exit(2)
    aplicar, agora = "--aplicar" in a, _agora()
    if a[0] == "reel":
        ok, p = plano(opt("--pasta"), agora, ja="--ja" in a)
        if not ok:
            print("RECUSADO: " + p); sys.exit(1)
        alvos = [(os.path.basename(os.path.normpath(opt("--pasta"))), opt("--pasta"), p)]
    else:
        alvos = pendentes(opt("--fila") or "fila", agora)
    if not alvos:
        print("nada para o Instagram pela API agora"); sys.exit(0)
    erros = 0
    for nome, pasta, p in alvos:
        if not aplicar:
            print(f"[simulação] {nome}: IG pela API com {p['video']} (horário {p['horario']})"); continue
        ok, r = publicar(pasta, p)
        if ok:
            registrar(pasta, p, r, _agora()); print(f"{nome}: Instagram publicado pela API (media_id {r})")
        else:
            erros += 1; print(f"{nome}: FALHOU ({r}); segue a reserva: janela do Chrome, depois Buffer")
    sys.exit(1 if erros else 0)
