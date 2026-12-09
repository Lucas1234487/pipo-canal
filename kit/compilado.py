#!/usr/bin/env python3
"""Compilado costurado de domingo (09/12; projeto em docs/sistema/longos/compilado.md).

Uso:
  python3 kit/compilado.py candidatos --tema <slug> [--min 8]   lista os shorts EN publicados do tema, com retenção e se já entraram em compilado
  python3 kit/compilado.py cortes WORK                           calcula `corte` de cada trecho com `bloco_short` (decupagem_capNN.json) e grava
  python3 kit/compilado.py monta WORK [--so-plano]               recorta cada bloco e concatena na ordem da decupagem (WORK/compilado.mp4)

Contrato de arquivos do WORK de compilado (vertical 1080x1920, 30 fps):
  decupagem_capNN.json  trechos {"id","inicio","fim","bloco_short": "<pasta do short na fila>", "corte": [a, b]} (bloco reaproveitado)
                        e trechos SEM bloco_short (abertura, ponte, cartão, payoff) = peça nova
  pecas/<id do trecho>.mp4   a peça nova renderizada (kit2d vertical, como um short): 1080x1920, 30 fps, com áudio
  fila/<pasta>/final_en.mp4  o short de origem (1080x1920); sem ele cai em upload.mp4 (720p, escalado)
Regra do corte (compilado.md, "Decisão" 2): o fim útil de cada short é o INÍCIO da frase-ponte do loop (roteiro.json `loop[0]`, achada
palavra por palavra no timing.json) ou `total - 1,5 s` (o gesto/pedido final), o que vier antes, menos 0,1 s. O começo é 0.
"""
import argparse, glob, json, os, re, subprocess, sys, unicodedata
from datetime import date, datetime

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)

MIN_BLOCOS = 8            # shorts EN do mesmo tema (ELK)
SEMANAS_SEM_REPETIR = 8   # um short entra em no máximo 1 compilado a cada 8 semanas
FOLGA_GESTO = 1.5         # s finais do short (gesto/pedido)
RECUO = 0.1               # s antes do fim útil
FADE = 0.15               # s de fade de áudio nas emendas


def _norm(s):
    s = unicodedata.normalize("NFD", str(s).lower())
    return re.sub(r"[^a-z0-9 ]+", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def _palavras(texto):
    return [w for w in _norm(texto).split() if w]


def fim_util(roteiro, timing):
    """Segundos do short em que o compilado corta (sem loop e sem pedido final). Ver docstring do módulo."""
    total = float(timing.get("total") or 0)
    fim = total - FOLGA_GESTO
    loop = roteiro.get("loop") or []
    alvo = _palavras(loop[0]) if loop else []
    if alvo:
        ach = []   # (palavra normalizada, início s) de todas as palavras do timing, na ordem
        for l in timing.get("lines", []):
            toks = _palavras(l.get("text", ""))
            ws = l.get("words", [])
            for i, w in enumerate(ws):
                ach.append((_palavras(w[0])[0] if _palavras(w[0]) else "", float(w[1])))
            if toks and len(toks) != len(ws):
                pass   # palavras do TTS podem diferir do texto; usamos as do timing
        seq = [a[0] for a in ach]
        n = len(alvo)
        for i in range(len(seq) - n + 1):
            if seq[i:i + n] == alvo:
                fim = min(fim, ach[i][1])
        # frase-ponte pode começar no meio da última fala: acha a 1ª palavra do alvo dentro da última linha como plano B
        if fim == total - FOLGA_GESTO and timing.get("lines"):
            ult = timing["lines"][-1]
            for w in ult.get("words", []):
                if _palavras(w[0]) and _palavras(w[0])[0] == alvo[0]:
                    fim = min(fim, float(w[1])); break
    return round(max(0.5, fim - RECUO), 2)


def corte_do_short(pasta):
    """[0, fim útil] de um short da fila (lê roteiro.json e timing.json da pasta)."""
    R = json.load(open(os.path.join(pasta, "roteiro.json"), encoding="utf-8"))
    T = json.load(open(os.path.join(pasta, "timing.json"), encoding="utf-8"))
    return [0.0, fim_util(R, T)]


# ---------------------------------------------------------------- candidatos
def _jsonl(caminho):
    return [json.loads(l) for l in open(caminho, encoding="utf-8")] if os.path.exists(caminho) else []


def candidatos(tema, hoje=None, raiz=RAIZ):
    """Shorts EN do tema (substring normalizada em tema/titulo/genero), com retenção média de metricas.jsonl e `em_compilado` (data) se entrou
    há menos de 8 semanas. Devolve (lista ordenada por retenção desc, aviso ou None)."""
    hoje = hoje or date.today()
    V = _jsonl(os.path.join(raiz, "dados", "videos.jsonl"))
    M = _jsonl(os.path.join(raiz, "dados", "metricas.jsonl"))
    ret = {}
    for m in M:
        r = (m.get("metricas") or {}).get("retencao_media_pct")
        if r is not None and m.get("rede") in ("youtube", "yt"):
            ret.setdefault(m["video"], []).append(float(r))
    chave = _norm(tema)
    out = []
    for v in V:
        if v.get("lang_audio") != "en" or v.get("formato", "short") != "short":
            continue
        campos = " ".join(str(v.get(k) or "") for k in ("tema", "titulo", "genero"))
        if chave and chave not in _norm(campos):
            continue
        usado = None
        for c in v.get("compilados") or []:
            d = _data(str(c)[:10])
            if d and (hoje - d).days < SEMANAS_SEM_REPETIR * 7:
                usado = str(c)
        rs = ret.get(v["video"])
        out.append({"video": v["video"], "tema": v.get("tema"), "retencao": round(sum(rs) / len(rs), 1) if rs else None, "em_compilado": usado})
    out.sort(key=lambda x: -(x["retencao"] if x["retencao"] is not None else -1))
    livres = [o for o in out if not o["em_compilado"]]
    aviso = None if len(livres) >= MIN_BLOCOS else f"só {len(livres)} short(s) EN livres do tema '{tema}' (mínimo {MIN_BLOCOS}): domingo fica só com shorts"
    return out, aviso


def _data(s):
    try:
        return datetime.strptime(s, "%Y-%m-%d").date()
    except ValueError:
        return None


# ---------------------------------------------------------------- ordem dos blocos
def ordena_blocos(blocos):
    """blocos: [{"id", "forca" (retenção), "situacao" (chave de situação/desfecho)}]. Regras (compilado.md, "Decisão" 4): o 2º mais forte logo depois da
    abertura, o MAIS forte no penúltimo bloco, nunca dois da mesma `situacao` juntos (LC7). Devolve a lista na ordem."""
    if len(blocos) < 3:
        return list(blocos)
    por_forca = sorted(blocos, key=lambda b: -(b.get("forca") or 0))
    topo, segundo, resto = por_forca[0], por_forca[1], list(por_forca[2:])
    ordem = [segundo]
    fim = [topo]
    meio = []
    while resto:
        ant = (ordem + meio)[-1]
        i = next((k for k, b in enumerate(resto) if b.get("situacao") != ant.get("situacao")), 0)
        meio.append(resto.pop(i))
    seq = ordem + meio + fim          # o mais forte vira o penúltimo quando entra o payoff (peça nova) depois dele
    # conserta vizinhos iguais trocando com o próximo diferente
    for i in range(1, len(seq)):
        if seq[i].get("situacao") is not None and seq[i].get("situacao") == seq[i - 1].get("situacao"):
            j = next((k for k in range(i + 1, len(seq) - (1 if i + 1 < len(seq) else 0)) if seq[k].get("situacao") != seq[i - 1].get("situacao")), None)
            if j is not None:
                seq[i], seq[j] = seq[j], seq[i]
    return seq


# ---------------------------------------------------------------- decupagem do WORK
def _decupagens(work):
    """[(caminho, dict)] dos decupagem_capNN.json em ordem."""
    return [(p, json.load(open(p, encoding="utf-8"))) for p in sorted(glob.glob(os.path.join(work, "decupagem_cap*.json")))]


def _pasta_short(work, nome, raiz=RAIZ):
    for base in (os.path.join(raiz, "fila"), os.path.join(os.path.dirname(os.path.abspath(work)), ""), os.path.join(raiz, "fila", "arquivo")):
        p = os.path.join(base, nome)
        if os.path.isdir(p):
            return p
    return os.path.join(raiz, "fila", nome)


def cmd_cortes(work, raiz=RAIZ):
    """Grava `corte` em cada trecho com bloco_short (e acusa o que não bate com a duração do trecho)."""
    n = 0; avisos = []
    for caminho, d in _decupagens(work):
        mudou = False
        for t in d.get("trechos", []):
            b = t.get("bloco_short")
            if not b:
                continue
            c = corte_do_short(_pasta_short(work, b, raiz))
            t["corte"] = c
            dur_t = round(float(t["fim"]) - float(t["inicio"]), 2)
            if abs((c[1] - c[0]) - dur_t) > 0.25:
                avisos.append(f"{t.get('id')}: corte de {b} dura {c[1] - c[0]:.2f} s e o trecho {dur_t:.2f} s (ajuste o trecho na decupagem)")
            mudou = True; n += 1
        if mudou:
            json.dump(d, open(caminho, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return n, avisos


# ---------------------------------------------------------------- montagem
def plano_montagem(work, raiz=RAIZ):
    """Lista ordenada de operações, sem rodar nada: [{"id", "tipo": "bloco"|"peca", "arquivo", "ss", "to"}]. Testável sem ffmpeg."""
    ops = []
    for _, d in _decupagens(work):
        for t in d.get("trechos", []):
            if t.get("bloco_short"):
                pasta = _pasta_short(work, t["bloco_short"], raiz)
                arq = os.path.join(pasta, "final_en.mp4")
                if not os.path.exists(arq):
                    arq = os.path.join(pasta, "upload.mp4")
                a, b = t["corte"]
                ops.append({"id": t["id"], "tipo": "bloco", "arquivo": arq, "ss": float(a), "to": float(b)})
            else:
                ops.append({"id": t["id"], "tipo": "peca", "arquivo": os.path.join(work, "pecas", f"{t['id']}.mp4"), "ss": None, "to": None})
    return ops


def _ff(args):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y"] + args, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("ffmpeg falhou: " + r.stderr[-300:])


def lista_concat(arquivos):
    return "".join("file '%s'\n" % a.replace("'", "'\\''") for a in arquivos)


def monta(work, raiz=RAIZ, saida=None):
    """Recorta cada bloco (1080x1920, 30 fps, AAC 48 kHz, fade de 0,15 s nas emendas, -14 LUFS por peça) e concatena sem reencode."""
    ops = plano_montagem(work, raiz)
    faltam = [o["arquivo"] for o in ops if not os.path.exists(o["arquivo"])]
    if faltam:
        raise SystemExit("faltam arquivos: " + ", ".join(faltam[:5]))
    tmp = os.path.join(work, "segmentos"); os.makedirs(tmp, exist_ok=True)
    segs = []
    for i, o in enumerate(ops):
        dst = os.path.join(tmp, f"s{i:03d}_{o['id']}.mp4")
        ent = (["-ss", f"{o['ss']:.3f}", "-to", f"{o['to']:.3f}"] if o["tipo"] == "bloco" else [])
        dur = (o["to"] - o["ss"]) if o["tipo"] == "bloco" else None
        af = "loudnorm=I=-14:TP=-1.5:LRA=11"
        if dur:
            af = f"afade=t=in:d={FADE},afade=t=out:st={max(0, dur - FADE):.3f}:d={FADE}," + af
        _ff(ent + ["-i", o["arquivo"], "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1",
                   "-af", af, "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", dst])
        segs.append(dst)
    lst = os.path.join(work, "compilado_lista.txt")
    open(lst, "w").write(lista_concat([os.path.abspath(s) for s in segs]))
    saida = saida or os.path.join(work, "compilado.mp4")
    _ff(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", saida])
    return saida


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("candidatos"); a.add_argument("--tema", required=True); a.add_argument("--min", type=int, default=MIN_BLOCOS)
    b = sub.add_parser("cortes"); b.add_argument("work")
    c = sub.add_parser("monta"); c.add_argument("work"); c.add_argument("--so-plano", action="store_true")
    x = ap.parse_args()
    if x.cmd == "candidatos":
        L, aviso = candidatos(x.tema)
        for o in L:
            print(f"{o['video']:<20} retenção={o['retencao']} {'(já em compilado ' + o['em_compilado'] + ')' if o['em_compilado'] else ''}  {str(o['tema'])[:70]}")
        print(aviso or f"{len(L)} candidato(s): ok")
        sys.exit(0 if not aviso else 1)
    elif x.cmd == "cortes":
        n, avisos = cmd_cortes(x.work)
        print(f"{n} corte(s) gravado(s)"); [print("AVISO", a_) for a_ in avisos]
    else:
        if x.so_plano:
            for o in plano_montagem(x.work):
                print(o)
        else:
            print("OK", monta(x.work))


if __name__ == "__main__":
    main()
