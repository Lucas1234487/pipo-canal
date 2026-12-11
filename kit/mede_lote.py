"""Mede um lote de vídeos da fila contra uma linha de base (11/12, pedido do Lucas: "faz 3 vídeos pra testar e mede as mudanças").

Uso:
  python3 kit/mede_lote.py --lote 2026-12-12 --base 2026-12-09,2026-12-10,2026-12-11 [--fila fila] [--pronuncia PY]
  --pronuncia PY: python com faster-whisper para rodar kit/pronuncia.py nos que ainda não têm pronuncia.json
Saída: tabela por vídeo e médias lote x base, em texto (e --json arquivo, se pedir).

Medidas por vídeo (só o que está na pasta; nada de rede):
  dur_s, palavras_en      timing.json / roteiro.json
  gancho_falhas/avisos    kit/gancho.py (o mesmo que o Diretor roda)
  story_loop              nº de loops no roteiro.json (0 = sem)
  template_titulo         meta.json
  gemini_nota             média das "Nota: x/10" do avaliacao_gemini.md (plateia do QA-Gemini)
  qa_claude               veredito (APROVA/CORRIGE/REPROVA) e nº de "CORRIGE" citados
  pronuncia               palavras suspeitas (pronuncia.json; roda se --pronuncia)
  earshot                 nº de sons gerados pelo Earshot citados no cenas/events
  novidades               pipo_apresentadora, serie, cartão do contrato, refaz
  views_24h               dados/videos.jsonl, se o G6 já coletou
"""
import glob, json, os, re, statistics, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)


def _j(p, padrao=None):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def _txt(p):
    try:
        return open(p, encoding="utf-8", errors="replace").read()
    except OSError:
        return ""


def views(pasta_nome, janela="24h"):
    """(soma das redes, só YouTube) de views na janela, de dados/metricas.jsonl (coletado pelo G6/analista)."""
    p = os.path.join(RAIZ, "dados", "metricas.jsonl")
    tot = yt = None
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            try:
                d = json.loads(l)
            except ValueError:
                continue
            if d.get("video") != pasta_nome or str(d.get("janela")) != janela:
                continue
            v = (d.get("metricas") or d).get("views")
            if isinstance(v, (int, float)):
                tot = (tot or 0) + v
                if d.get("rede") == "youtube":
                    yt = (yt or 0) + v
    return tot, yt


def mede(pasta, py_pron=None):
    nome = os.path.basename(os.path.normpath(pasta))
    r = _j(os.path.join(pasta, "roteiro.json"), {}) or {}
    meta = _j(os.path.join(pasta, "meta.json"), {}) or {}
    t = _j(os.path.join(pasta, "timing.json"), {}) or {}
    dec = _j(os.path.join(pasta, "decupagem.json"), {}) or {}
    linhas = [l if isinstance(l, str) else l.get("text", "") for l in r.get("lines", [])]
    m = {"video": nome, "pilar": nome[-1:] if nome[-2] == "_" else nome.split("_")[-1]}
    m["dur_s"] = round(t.get("total", 0) or 0, 1) or None
    m["palavras_en"] = sum(len(x.split()) for x in linhas) or None
    try:
        import gancho
        f, w, _ = gancho.checa(pasta)
        m["gancho_falhas"], m["gancho_avisos"] = len(f), len(w)
    except Exception as e:  # noqa: BLE001 (medidor não pode cair por um vídeo)
        m["gancho_falhas"] = m["gancho_avisos"] = None
        m["gancho_erro"] = str(e)[:80]
    sl = r.get("story_loop")
    m["story_loop"] = len(sl) if isinstance(sl, list) else 0
    m["template_titulo"] = meta.get("template_titulo") or "-"
    notas = [float(x.replace(",", ".")) for x in re.findall(r"Nota:?\**\s*\**\s*([0-9]+(?:[.,][0-9])?)\s*/\s*10", _txt(os.path.join(pasta, "avaliacao_gemini.md")))]
    m["gemini_nota"] = round(statistics.mean(notas), 2) if notas else None
    qa = _txt(os.path.join(pasta, "qa_claude.md"))
    v = re.search(r"VEREDITO:?\s*\**\s*(APROVA|CORRIGE|REPROVA)", qa)
    m["qa_claude"] = v.group(1) if v else "-"
    m["qa_corrige_itens"] = len(re.findall(r"\bCORRIGE\b", qa)) - (1 if m["qa_claude"] == "CORRIGE" else 0)
    pj = os.path.join(pasta, "pronuncia.json")
    if not os.path.exists(pj) and py_pron and os.path.isdir(os.path.join(pasta, "aud")):
        subprocess.run([py_pron, "-X", "utf8", os.path.join(AQUI, "pronuncia.py"), pasta], capture_output=True)
    pr = _j(pj)
    m["pronuncia"] = pr.get("suspeitas") if pr else None
    sons = _txt(os.path.join(pasta, "cenas.json")) + _txt(os.path.join(pasta, "events.json"))
    m["earshot"] = len(re.findall(r"earshot", sons, re.I))
    nov = []
    if dec.get("pipo_apresentadora"):
        nov.append("apresentadora")
    if meta.get("serie"):
        nov.append(f"serie:{meta['serie'].get('id', '?')}p{meta['serie'].get('parte', '?')}" if isinstance(meta["serie"], dict) else "serie")
    g = (r.get("contrato") or {}).get("genero")
    if g:
        nov.append(g)
    if meta.get("refaz"):
        nov.append("refaz")
    if meta.get("experimento"):
        nov.append(f"{meta['experimento']}:{meta.get('braco', '?')}")
    m["novidades"] = ",".join(nov) or "-"
    m["views_24h"], m["yt_24h"] = views(nome)
    return m


def media(vs, k):
    xs = [v[k] for v in vs if isinstance(v.get(k), (int, float))]
    return round(statistics.mean(xs), 2) if xs else None


def main(a):
    fila = a[a.index("--fila") + 1] if "--fila" in a else os.path.join(RAIZ, "fila")
    lote = a[a.index("--lote") + 1].split(",")
    base = a[a.index("--base") + 1].split(",") if "--base" in a else []
    py = a[a.index("--pronuncia") + 1] if "--pronuncia" in a else None

    def pastas(dias):
        return sorted(p for d in dias for p in glob.glob(os.path.join(fila, f"{d}_[CHM]")))

    L = [mede(p, py) for p in pastas(lote)]
    B = [mede(p, py) for p in pastas(base)]
    cols = ["video", "dur_s", "palavras_en", "gancho_falhas", "gancho_avisos", "story_loop", "template_titulo",
            "gemini_nota", "qa_claude", "qa_corrige_itens", "pronuncia", "earshot", "views_24h", "yt_24h", "novidades"]
    for titulo, vs in (("LINHA DE BASE", B), ("LOTE NOVO", L)):
        print(f"\n## {titulo}")
        print(" | ".join(cols))
        for v in vs:
            print(" | ".join(str(v.get(c, "")) for c in cols))
    print("\n## MÉDIAS (base -> lote)")
    for k in ("dur_s", "palavras_en", "gancho_falhas", "gancho_avisos", "story_loop", "gemini_nota", "qa_corrige_itens", "pronuncia", "earshot", "views_24h", "yt_24h"):
        print(f"{k}: {media(B, k)} -> {media(L, k)}")
    for titulo, vs in (("base", B), ("lote", L)):
        print(f"QA-Claude {titulo}: " + ", ".join(f"{x}={sum(1 for v in vs if v['qa_claude'] == x)}" for x in ("APROVA", "CORRIGE", "REPROVA")))
    if "--json" in a:
        json.dump({"base": B, "lote": L}, open(a[a.index("--json") + 1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
