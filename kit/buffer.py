#!/usr/bin/env python3
"""Publicação pelo Buffer (caminho 2 da cadeia do 05_CONTINUIDADE).

Chave: ~/.pipo/buffer_key (vem do Drive "PipoPop - segredos", linha BUFFER_API_KEY=).
Nunca no git.

Uso:
  python3 kit/buffer.py canais
  python3 kit/buffer.py agendar --rede instagram|facebook|youtube --video URL \
      --quando 2026-11-26T18:33:00-03:00 --texto "..." [--titulo "..."] \
      [--comentario "..."] [--tipo reel|short|story] [--imagem URL]
  python3 kit/buffer.py fila            (posts agendados por canal)

E-IDIOMA (B2, 15/12): com --pasta, o arquivo e os textos seguem o idioma do dia (kit/idioma.py arquivo_da_rede e textos_da_rede):
YouTube em dia PT = upload_pt_yt.mp4 (PT com cama) + titulo_pt/descricao_pt; IG/FB sem flag = upload_pt.mp4 (sem cama, E-MUSICA);
`--fallback` = IG/FB com upload_pt_yt.mp4. Desde 18/12 (E-MUSICA parado; FB pelo Buffer, IG de reserva da API) use SEMPRE --fallback no IG/FB. Sem --texto/--titulo/--comentario, saem da meta.json.

Plano grátis: 3 canais, até 10 posts na fila por canal. O script avisa quando a
fila do canal está cheia (aí usa o caminho 3, Chrome).
"""
import json, os, sys, urllib.request, argparse

API = "https://api.buffer.com"
ORG = "6b07b16bbaa038a6accbeb6f"
CANAIS = {  # ids do Buffer (26/11)
    "facebook": "6b07b2f78541f09ecba96694",   # página PipoPop
    "instagram": "6b07b2768541f09ecba9620c",  # @pipo.pop88
    "youtube": "6b07b1d58541f09ecba95bd6",    # PipoPop.
}


def chave():
    p = os.path.expanduser("~/.pipo/buffer_key")
    if os.path.exists(p):
        return open(p).read().strip()
    k = os.environ.get("BUFFER_API_KEY")
    if not k:
        sys.exit("sem chave: grave ~/.pipo/buffer_key a partir do Drive 'PipoPop - segredos'")
    return k


def gql(query, variables=None):
    req = urllib.request.Request(API, data=json.dumps({"query": query, "variables": variables or {}}).encode(),
                                 headers={"Authorization": "Bearer " + chave(), "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        out = json.loads(r.read())
    if out.get("errors"):
        raise RuntimeError(json.dumps(out["errors"], ensure_ascii=False))
    return out["data"]


def agendar(rede, quando, texto, video=None, imagem=None, titulo=None, comentario=None, tipo=None):
    cid = CANAIS[rede]
    # plano grátis não tem "primeiro comentário". 02/12 (ciclo 01): a pergunta vai na 2ª linha
    # da legenda, logo abaixo do título, porque o Instagram corta a legenda depois de ~1 linha
    # e 18 reels seguidos tiveram 1 comentário no total com a pergunta lá no fim.
    if comentario:
        _pendente(rede, quando, comentario)
    if comentario and comentario not in texto:
        partes = texto.split("\n", 1)
        resto = partes[1].lstrip("\n") if len(partes) > 1 else ""
        texto = partes[0].rstrip() + "\n" + comentario + ("\n\n" + resto if resto else "")
    if video:
        assets = [{"video": {"url": video}}]
    elif imagem:
        assets = [{"image": {"url": imagem}}]
    else:
        assets = []
    meta = {}
    if rede == "instagram":
        # Ciclo 04 (02/12): GUARDRAILS §2 manda declarar IA só quando o critério da plataforma pede (2D assumido = Não).
        # Para não contaminar o E1 (views do IG de 03 a 05/12), a troca vale para posts de 06/12 em diante (E5).
        ia = (quando or "") < "2026-12-06"
        meta["instagram"] = {"type": tipo or "reel", "shouldShareToFeed": True, "isAiGenerated": ia}
    elif rede == "facebook":
        meta["facebook"] = {"type": tipo or "reel"}
    elif rede == "youtube":
        meta["youtube"] = {"type": tipo or "short", "title": (titulo or texto)[:100], "privacy": "public",
                           "madeForKids": False, "isAiGenerated": False, "notifySubscribers": True, "categoryId": "24"}
    inp = {"channelId": cid, "schedulingType": "automatic", "mode": "customScheduled", "dueAt": quando,
           "text": texto, "assets": assets, "metadata": meta, "needsApproval": False, "source": "pipopop-diretor"}
    q = """mutation($input: CreatePostInput!){ createPost(input:$input){
        __typename ... on PostActionSuccess { post { id dueAt status } } ... on MutationError { message } } }"""
    return gql(q, {"input": inp})["createPost"]


def _pendente(rede, quando, comentario):
    """Buffer grátis não posta primeiro comentário: registra para o Chrome fazer depois (G7 §5)."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "diretor", "redes", "comentarios_pendentes.json")
    try:
        L = json.load(open(p))
    except Exception:
        L = []
    L.append({"rede": rede, "pasta": os.environ.get("PIPO_PASTA", ""), "publica_em": quando, "via": "buffer",
              "comentario": comentario, "feito": False})
    json.dump(L, open(p, "w"), ensure_ascii=False, indent=1)


def fila():
    q = """query($i: PostsInput!){ posts(input:$i, first: 50){ edges{ node{ id status dueAt channelId text } } } }"""
    return gql(q, {"i": {"organizationId": ORG, "filter": {"status": ["scheduled"]}}})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("acao", choices=["canais", "agendar", "fila"])
    ap.add_argument("--rede"); ap.add_argument("--video"); ap.add_argument("--imagem")
    ap.add_argument("--quando"); ap.add_argument("--texto", default="")
    ap.add_argument("--titulo"); ap.add_argument("--comentario"); ap.add_argument("--tipo")
    ap.add_argument("--fallback", action="store_true", help="IG/FB com a versão PT COM a cama (upload_pt_yt.mp4); padrão desde 18/12 (FB pelo Buffer, IG de reserva da API)")
    ap.add_argument("--pasta", help="pasta do vídeo na fila (obrigatória para --video: guarda de falha fechada)")
    a = ap.parse_args()
    if a.acao == "agendar" and a.video:
        # GUARDA (Órion, 28/11): nenhum vídeo sai sem guardrails.py = 0 (inclui relatório do Gemini e QA)
        if not a.pasta:
            sys.exit(print("RECUSADO: agendar vídeo exige --pasta <pasta do vídeo> (guardrails antes de agendar)", file=sys.stderr) or 2)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import guardrails
        R = guardrails.checa(a.pasta)
        if not R.passou:
            falhas = "; ".join(f"{k}: {m}" for st, k, m in R.itens if st == "FALHA")
            sys.exit(print("RECUSADO pelo guardrails: " + falhas, file=sys.stderr) or 2)
        # Virada para o inglês (07/12): YouTube recebe upload.mp4 (EN, com faixa PT); Instagram/Facebook recebem upload_pt.mp4
        import idioma
        try:
            _meta = json.load(open(os.path.join(a.pasta, "meta.json"), encoding="utf-8"))
        except Exception:
            _meta = {}
        _base = a.video.rstrip("/").split("/")[-1].split("?")[0]
        if idioma.nasce_en(a.pasta, _meta) and _base in ("upload.mp4", "upload_pt.mp4", "upload_pt_yt.mp4"):
            _esp = idioma.arquivo_da_rede(a.rede, a.quando, a.pasta, a.fallback)
            if _base != _esp:
                sys.exit(print(f"RECUSADO: {a.rede} recebe {_esp} (vídeo nasceu em inglês; IG/FB = versão PT sem cama, ou com cama no fallback; YouTube = EN, ou PT com cama nos blocos do E-IDIOMA)", file=sys.stderr) or 2)
            # B2: o idioma do TEXTO acompanha o do arquivo (dia PT = titulo_pt/descricao_pt; sem --texto, sai da meta.json)
            _t, _d, _c = idioma.textos_da_rede(_meta, a.rede, a.quando)
            if not a.texto and _d:
                a.texto = (_t + "\n\n" + _d) if _t and _t not in _d else _d
            if not a.titulo and _t:
                a.titulo = _t
            if not a.comentario and _c:
                a.comentario = _c
            if _base.startswith("upload_pt") and _meta.get("descricao") and _meta.get("descricao_pt") and a.texto.strip() == _meta["descricao"].strip():
                sys.exit(print("RECUSADO: o vídeo é a versão PT mas o texto é o EN (use descricao_pt/titulo_pt; E-IDIOMA)", file=sys.stderr) or 2)
        os.environ.setdefault("PIPO_PASTA", a.pasta)
    if a.acao == "canais":
        print(json.dumps(gql('query($o:OrganizationId!){ channels(input:{organizationId:$o}){ id name service type } }', {"o": ORG}), indent=1, ensure_ascii=False))
    elif a.acao == "fila":
        print(json.dumps(fila(), indent=1, ensure_ascii=False))
    else:
        r = agendar(a.rede, a.quando, a.texto, a.video, a.imagem, a.titulo, a.comentario, a.tipo)
        print(json.dumps(r, ensure_ascii=False))
        if a.pasta and a.video and "post" in json.dumps(r):
            guardrails.marca(a.pasta)   # ciclo 04: trava o upload.mp4 agendado (ver guardrails upload_inalterado)
