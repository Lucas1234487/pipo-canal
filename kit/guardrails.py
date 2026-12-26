#!/usr/bin/env python3
"""Portão determinístico de qualidade do PipoPop (pedido do Lucas, 26/11).

Uso:
  python3 kit/guardrails.py <pasta_da_fila> [--pilar M|H|C] [--json]
  python3 kit/guardrails.py --todas <raiz_da_fila>

Saída: lista de checagens com OK/FALHA/AVISO. Código de saída 0 = pode agendar,
1 = bloqueado (alguma FALHA). AVISO não bloqueia, mas vai para o handover.
Nenhum vídeo é agendado em rede nenhuma sem passar aqui (G5, G7, 03_CICLO).
Os limites ficam em LIMITES; mudar um limite é decisão do Diretor registrada
em EXPERIMENTOS.md ou BASE_CONHECIMENTO.md.
"""
import json, os, re, subprocess, sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glob  # noqa: E402
import idioma  # noqa: E402  virada para o inglês (07/12)

LIMITES = {
    "tamanho_max_mb": 3.8,
    "largura": 720, "altura": 1280,
    # 02/12 (ciclo 03, E4): C e M curtos em loop. No Studio, duração x % visto = -0,69 (n=23);
    # o único C/M de 22 s teve 76,8% visto contra mediana de 57% dos de 28-43 s. H segue 45-75.
    "duracao": {"M": (15, 30), "H": (45, 75), "C": (15, 30), "_": (15, 95), "S7": (5, 8)},
    "titulo_max": 60,          # YouTube corta perto de 50 no celular; >60 é falha
    "titulo_ideal": 50,
    "hashtags": (3, 5),
    "nota_gemini_min": 7.0,    # média dos perfis; Gemini é leniente (~-2)
    "lufs_alvo": -14.0, "lufs_tol": 2.5,
    "pico_max_db": -0.5,
}
# HORÁRIOS (08/12, Lucas, repetindo: "segue o script original"): grade ORIGINAL de 26/11 (commit 539c820), Brasília,
# todos os pilares e TODAS as redes (YouTube, IG, FB). A grade dos EUA de 07/12 (20/21/22h + braço TARDE) foi CANCELADA.
# Não trocar esta grade sem o Lucas pedir com as palavras dele. Ordem das listas: PILARES (M, C, H).
PILARES = "MCH"
ORIGINAL = {  # seg-qui: C 12h07, M 18h33, H 21h17; sex: C 11h37, M 17h04, H 20h43; sáb: C 10h41, M 15h52, H 19h06; dom: C 11h13, M 15h38, H 19h09
    0: ["18:33", "12:07", "21:17"], 1: ["18:33", "12:07", "21:17"],
    2: ["18:33", "12:07", "21:17"], 3: ["18:33", "12:07", "21:17"],
    4: ["17:04", "11:37", "20:43"], 5: ["15:52", "10:41", "19:06"],
    6: ["15:38", "11:13", "19:09"],
}
# 12/12 (Lucas: "com certeza devemos postar em horários mais cedo"; aprovou "7h30, 12h e 18h"): grade CEDO a partir de 13/12.
# seg-sex: C 07h33, M 12h07, H 18h03; sáb-dom: C 08h37, M 12h13, H 18h06. Vale para todas as redes. A ORIGINAL fica de histórico.
CEDO_DESDE = "2026-12-13"
CEDO = {d: (["12:07", "07:33", "18:03"] if d < 5 else ["12:13", "08:37", "18:06"]) for d in range(7)}
SLOTS = {d: list(v) for d, v in CEDO.items()}
NOITE = TARDE = None      # teste de horário de 07/12 cancelado em 08/12
TESTE_HORARIO = ("2026-12-08", 0)
# Longos (16:9; não entram no teste): terça 11:00 (original vindo do C), sexta 13:00 (original vindo do H), domingo 11:00 (compilado)
# 12/12 (Lucas, diagnóstico): 1 longo por semana enquanto o fluxo novo é validado; terça 11:00, alternando L-LISTA e L-ENSAIO.
# Fica como LONGOS_ANTES para as pastas antigas (até GRADE4_DESDE).
LONGOS_ANTES = {1: ("11:00", "original_C")}
# 19/12 (Lucas, 04:03 e 09:46): 4 longos por semana. "um vídeo longo feito se seja lançado de quarta, sexta, sábado e domingo"
# e "Eu acho que o quarto tem que ser um curta cinematográfico". Quarta dark (imagens e vídeos da internet, narrador sem rosto),
# sexta animação séria, sábado 3D, domingo curta cinematográfico. 11:00 é o horário que os longos já usavam.
# Começa na 1ª quarta depois da decisão (23/12), para a semana nascer inteira. Sem ajuste de horário de verão dos EUA: o vídeo
# volta a nascer em português (o público principal é o Brasil).
GRADE4_DESDE = "2026-12-23"
LONGOS = {2: ("11:00", "dark"), 4: ("11:00", "animacao"), 5: ("11:00", "3d"), 6: ("11:00", "curta")}
# sufixo da pasta de cada formato novo (AAAA-MM-DD_<sufixo>); os antigos LH, LC e LK continuam reconhecidos
SUFIXO_LONGO = {"dark": "LD", "animacao": "LA", "3d": "L3", "curta": "LF"}
ESTILO_DO_SUFIXO = {v: k for k, v in SUFIXO_LONGO.items()}
MAX_LONGOS_SEMANA = 4
# Horário de verão dos EUA (Brasília = ET+1 em vez de ET+2): tudo 1 h mais cedo em Brasília nesse intervalo
VERAO_EUA = (("2027-03-14", "2027-11-07"), ("2028-03-12", "2028-11-05"))


def _menos_1h(hm):
    h, m = map(int, hm.split(":"))
    return f"{(h - 1) % 24:02d}:{m:02d}"


def _data(d):
    from datetime import date as _date
    if isinstance(d, str):
        return _date.fromisoformat(d[:10])
    return d.date() if isinstance(d, datetime) else d


def braco_horario(d):
    """'noite' ou 'tarde' dentro do teste de horário; None fora dele."""
    from datetime import date as _date, timedelta as _td
    d = _data(d)
    ini = _date.fromisoformat(TESTE_HORARIO[0])
    if not ini <= d < ini + _td(days=TESTE_HORARIO[1]):
        return None
    return "noite" if d.day % 2 == 0 else "tarde"


# 12/12 (Lucas: "os H só tiveram rendimento pior pelo horário; alterar a ordem de H, C, M ao longo dos dias"):
# RODÍZIO dos pilares pelos 3 horários a partir de 15/12 (13 e 14/12 já estavam agendados). Dia k (desde 15/12) % 3:
#   0: C manhã, M meio-dia, H noite · 1: M manhã, H meio-dia, C noite · 2: H manhã, C meio-dia, M noite.
# Os horários do dia continuam os da grade CEDO; só muda qual pilar ocupa cada um. Separa o efeito do horário do efeito do pilar.
ROTACAO_DESDE = "2026-12-15"
ORDEM_BASE = "CMH"   # ordem dos pilares pelos horários do dia (manhã, meio-dia, noite) no dia 0 do rodízio


def rodizio(d):
    """Pilares na ordem manhã, meio-dia, noite para o dia d (ex.: 'CMH'); sem rodízio antes de ROTACAO_DESDE."""
    d = _data(d)
    ini = _data(ROTACAO_DESDE)
    if d < ini:
        return ORDEM_BASE
    k = (d - ini).days % 3
    return ORDEM_BASE[k:] + ORDEM_BASE[:k]


def slots_do_dia(d):
    """Horários dos Shorts no dia, na ordem M, C, H (Brasília), já com o rodízio de pilares (desde 15/12)."""
    d = _data(d)
    grade = SLOTS if d >= _data(CEDO_DESDE) else ORIGINAL
    base = list(grade[d.weekday()])    # ordem M, C, H
    if d < _data(ROTACAO_DESDE):
        return base
    horas = sorted(base)                # manhã, meio-dia, noite
    ordem = rodizio(d)
    return [horas[ordem.index(p)] for p in PILARES]


def slot_pilar(d, pilar):
    return slots_do_dia(d)[PILARES.index(pilar)] if pilar in PILARES else None


def slot_ig_fb(d, pilar):
    """IG/FB no MESMO horário do YouTube (grade original)."""
    return slot_pilar(d, pilar) if pilar in PILARES and len(pilar) == 1 else None


def slot_longo(d):
    """(horário, estilo) do longo do dia, ou None. Desde GRADE4_DESDE: quarta dark, sexta animacao, sábado 3d, domingo curta,
    todos 11:00. Antes: a grade de 12/12 (só terça, com o ajuste do horário de verão dos EUA)."""
    d = _data(d)
    if d >= _data(GRADE4_DESDE):
        return LONGOS.get(d.weekday())
    x = LONGOS_ANTES.get(d.weekday())
    if not x:
        return None
    hm = _menos_1h(x[0]) if any(a <= d.isoformat() < b for a, b in VERAO_EUA) else x[0]
    return hm, x[1]


# GUARDRAILS §1: temas proibidos. 19/12 (Lucas, 04:03): "Libera as 3 regras." Caem as proibições de política, religião e
# futebol (eram as únicas da lista, desde 21/11). Posição do canal: à direita, anarcocapitalista; futebol de todos, a Pipo torce
# pelo Manchester City; a Pipo é agnóstica. Tema político só se viralizar, sem fomentar pauta de esquerda ou woke (04:10): isso
# é escolha de pauta do Diretor, não trava de palavra. A lista fica vazia, mas continua aqui para um veto novo do Lucas.
PROIBIDAS = []

# 19/12: liberar futebol não libera marca de clube nem pessoa real em produto. Escudo, logo ou nome com o visual do clube e rosto
# ou nome de jogador em estampa ou miniatura dão AVISO (43_ecossistema_loja.md §4.3: marca registrada e direito de imagem).
CLUBES = (r"manchester city|man city|city(?:zens)?|flamengo|corinthians|palmeiras|s[aã]o paulo|santos|vasco|botafogo|fluminense|"
          r"gr[eê]mio|internacional|cruzeiro|atl[eé]tico|real madrid|barcelona|bar[cç]a|liverpool|arsenal|chelsea|"
          r"manchester united|psg|juventus|milan|bayern|premier league|sele[cç][aã]o")
_MARCA_ARTE = re.compile(r"\b(?:escudo|logo\w*|emblema|bras[aã]o|crest|badge|uniforme oficial|camisa oficial)\b[^.;\n]{0,40}?\b(?:" + CLUBES + r")\b"
                         r"|\b(?:" + CLUBES + r")\b[^.;\n]{0,20}?\b(?:escudo|logo\w*|emblema|crest|badge)\b"
                         r"|\b(?:rosto|foto|cara|retrato|nome)\s+d[oae]s?\s+(?:jogador\w*|craque|rodrygo|neymar|vin[ií]cius|messi|cristiano|"
                         r"haaland|mbapp[eé]|endrick|raphinha|pel[eé])\b", re.I)
CAMPOS_ARTE = ("miniatura", "thumbnail", "thumb", "estampa", "arte", "arte_estampa")


def _texto_arte(v):
    if isinstance(v, dict):
        return " ".join(_texto_arte(x) for x in v.values())
    if isinstance(v, (list, tuple)):
        return " ".join(_texto_arte(x) for x in v)
    return str(v or "")


def checa_marca_clube(R, meta):
    """AVISO (não trava) para escudo/logo de clube ou rosto/nome de jogador descrito na miniatura ou na arte de estampa."""
    if not isinstance(meta, dict):
        return
    for k in CAMPOS_ARTE:
        m = _MARCA_ARTE.search(_texto_arte(meta.get(k)))
        if m:
            R.aviso("marca_clube", f"{k}: '{m.group(0)[:60]}': escudo, logo de clube ou rosto/nome de jogador não vão em estampa nem "
                                   "miniatura (marca registrada e direito de imagem; 43 §4.3). Use cor e símbolo genérico")
            return


GENERICOS = ["deixa o like", "se inscreve", "se inscreva", "comenta aí", "ativa o sininho",
             "smash that like", "like and subscribe", "hit the bell", "comment below", "don't forget to subscribe"]


class Res:
    def __init__(s): s.itens = []
    def ok(s, k, m=""): s.itens.append(("OK", k, m))
    def falha(s, k, m): s.itens.append(("FALHA", k, m))
    def aviso(s, k, m): s.itens.append(("AVISO", k, m))
    @property
    def passou(s): return not any(i[0] == "FALHA" for i in s.itens)


_MARCA_IA = re.compile(
    r"(voz|narra\w+|v[íi]deo|imagens?|anima\w+|arte|trilha|feit[oa]s?|gerad[oa]s?|criad[oa]s?|produzid[oa]s?)[^.\n]{0,30}\b(de|com|por|em|via)\s+(uma\s+)?(voz\s+de\s+)?(IA|intelig[êe]ncia artificial)\b"
    r"|voz (sint[ée]tica|artificial)|\bAI[- ](voice|generated|made|narrat\w+)|(made|generated|created|narrated) (with|by) (an? )?AI\b"
    r"|#(IA|AI|AIart|feitocomIA)\b|\b(Claude|Gemini|ElevenLabs|ChatGPT)\b", re.I)


def checa_sem_mencao_ia(R, meta):
    """Descrição, título e comentário nunca dizem que o vídeo foi feito com IA (Lucas, 25/12 07:55)."""
    ruins = []

    def anda(v, k):
        if isinstance(v, dict):
            for a, b in v.items():
                anda(b, a)
        elif isinstance(v, list):
            for b in v:
                anda(b, k)
        elif isinstance(v, str) and re.match(r"(titulo|descricao|legenda|comentario|hashtags|tags)", k or ""):
            a = _MARCA_IA.search(v)
            if a:
                ruins.append(f"{k}: '{a.group(0)}'")
    anda(meta, "")
    if ruins:
        R.falha("mencao_ia", "texto público diz que foi feito com IA: " + "; ".join(ruins[:4]))
    else:
        R.ok("mencao_ia", "nenhum texto público fala em IA")


def ffprobe(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration:stream=codec_type,width,height", "-of", "json", p],
                         capture_output=True, text=True).stdout
    return json.loads(out or "{}")


def loudness(p):
    r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", r)
    pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)
    return (float(i[-1]) if i else None, float(pk[-1]) if pk else None)


NOTA_DISPENSA_QA = 7.5   # nota Gemini mínima para dispensar o QA-Claude (modo enxuto, 28/11)


def notas_gemini(pasta):
    gp = os.path.join(pasta, "avaliacao_gemini.md")
    if not os.path.exists(gp):
        return [], ""
    g = open(gp, encoding="utf-8").read()
    n = [float(x.replace(",", ".")) for x in re.findall(r"Nota[^:\n]*:?\**\s*\**\s*(\d+(?:[.,]\d+)?)\s*/\s*10", g)]
    if not n:
        n = [float(x.replace(",", ".")) for x in re.findall(r"Nota de 0 a 10\**\s*:\s*\**\s*(\d+(?:[.,]\d+)?)", g, re.I)]
    return n, g


def gatilhos_qa(pasta):
    """Gatilhos que tornam o QA-Claude obrigatório (03_CICLO, modo enxuto). Lista vazia = pode dispensar."""
    g = []
    n, txt = notas_gemini(pasta)
    if not n:
        g.append("sem nota do Gemini")
    elif sum(n) / len(n) < NOTA_DISPENSA_QA:
        g.append(f"nota Gemini {sum(n)/len(n):.1f} < {NOTA_DISPENSA_QA}")
    if re.search(r"erro grave|fato errado|ofensiv", txt, re.I) and not re.search(r"sem erro grave|nenhum erro grave|falso positivo", txt, re.I):
        g.append("Gemini citou erro grave")
    try:
        m = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8"))
    except Exception:
        m = {}
    if str(m.get("aposta", "")).lower().startswith("ousad"):
        g.append("aposta ousado")
    if m.get("formato_novo") or m.get("elemento_novo"):
        g.append("formato/elemento novo")
    if m.get("tema_sensivel"):
        g.append("tema sensível")
    if m.get("qa_check_avisos"):
        g.append("aviso do qa_check")
    return g


def sha256(caminho):
    import hashlib
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def marca(pasta):
    """Grava o sha256 do upload.mp4 em agendado.json (rodar logo depois de agendar)."""
    ag = os.path.join(pasta, "agendado.json")
    d = json.load(open(ag, encoding="utf-8")) if os.path.exists(ag) else {}
    d["upload_sha256"] = sha256(os.path.join(pasta, "upload.mp4"))
    if os.path.exists(os.path.join(pasta, "upload_pt.mp4")):   # versão PT do IG/FB (07/12)
        d["upload_pt_sha256"] = sha256(os.path.join(pasta, "upload_pt.mp4"))
    json.dump(d, open(ag, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("upload_sha256" + (" e upload_pt_sha256" if "upload_pt_sha256" in d else "") + " gravado(s) em", ag)


def _tags(s):
    return {t.lower() for t in re.findall(r"#(\w+)", str(s or ""))} - {"pipopop", "shorts"}


def checa_idioma_en(R, pasta, m):
    """Vídeo que nasceu em inglês (08/12+): título/descrição EN, versão PT para IG/FB, faixa PT para o YouTube."""
    tit, desc = m.get("titulo", ""), m.get("descricao", "")
    if tit and idioma.parece_portugues(tit):
        R.falha("titulo_en", f"título parece português ('{tit[:50]}'): o vídeo nasce em inglês; o PT vai em 'titulo_pt' (IG/FB)")
    elif tit:
        R.ok("titulo_en", "título em inglês")
    if desc and idioma.parece_portugues(re.sub(r"#\w+", "", desc)):
        R.falha("descricao_en", "descrição parece português: a do YouTube é em inglês; o PT vai em 'descricao_pt' (IG/FB)")
    elif desc:
        R.ok("descricao_en", "descrição em inglês")
    falta = [k for k in ("titulo_pt", "descricao_pt") if not str(m.get(k) or "").strip()]
    if falta:
        R.falha("textos_pt", f"meta.json sem {', '.join(falta)}: o Instagram/Facebook recebem a versão PT com texto PT (G5)")
    else:
        R.ok("textos_pt", "titulo_pt e descricao_pt (IG/FB)")
        dpt = m.get("descricao_pt", "")
        iguais = sorted(_tags(desc) & _tags(dpt))
        (R.aviso if iguais else R.ok)("hashtags_pt", f"iguais às do EN (traduza, se não for nome próprio): {iguais}" if iguais else "traduzidas")
        if "#pipopop" not in dpt.lower():
            R.falha("hashtags_pt", "descricao_pt sem #PipoPop")
    tags = [t.lower() for t in re.findall(r"#\w+", desc)]
    if desc and "#shorts" not in tags and str(m.get("formato", "short")) == "short":
        R.falha("hashtag_shorts", "descrição EN sem #shorts (sabatina 07/12: 3 a 5 hashtags com #shorts e #PipoPop)")
    elif desc:
        R.ok("hashtag_shorts", "#shorts")
    hig = m.get("horario_ig_fb")
    _dia = os.path.basename(os.path.normpath(pasta))[:10]   # a grade original depende do dia da semana (bug 09/12: slot_ig_fb(None, ...) quebrava)
    pil = (m.get("pilar") or os.path.basename(os.path.normpath(pasta))[-1:]).upper()
    if hig and slot_ig_fb(_dia, pil):
        try:
            hm = datetime.fromisoformat(str(hig).replace("Z", "+00:00")).strftime("%H:%M")
            (R.ok if hm == slot_ig_fb(_dia, pil) else R.aviso)("horario_ig_fb", f"{hm}" + ("" if hm == slot_ig_fb(_dia, pil) else f" (IG/FB PT: noite do Brasil, {slot_ig_fb(_dia, pil)} para o {pil})"))
        except Exception:
            R.aviso("horario_ig_fb", f"não entendi '{hig}'")
    else:
        R.aviso("horario_ig_fb", f"meta.json sem 'horario_ig_fb' (versão PT: noite do Brasil, {slot_ig_fb(_dia, pil) or '20:00/21:00/22:00'})")
    lg = str(m.get("lang_audio") or "").lower()
    (R.ok if lg == "en" else R.aviso)("lang_audio", "en" if lg == "en" else "meta.json sem 'lang_audio': \"en\" (dados.py separa as métricas por idioma)")
    for arq, chave, motivo, como in (
            ("faixa_pt.mp3", "faixa_pt", "faixa_pt_motivo", "python3 kit/faixa_pt.py <pasta> (G3)"),
            ("upload_pt.mp4", "upload_pt", "upload_pt_motivo", "render duplo: faixa_pt + render2d --lang + compose pt (G3)")):
        mot = str(m.get(motivo, "")).strip()
        if os.path.exists(os.path.join(pasta, arq)):
            R.ok(chave, f"{arq} presente")
        elif mot:
            R.aviso(chave, f"sem {arq}, motivo: {mot[:90]} (próxima sessão refaz; IG/FB esperam a versão PT)")
        else:
            R.falha(chave, f"sem {arq}: {como}, ou grave '{motivo}' no meta.json")
    up, upt = os.path.join(pasta, "upload.mp4"), os.path.join(pasta, "upload_pt.mp4")
    if os.path.exists(up) and os.path.exists(upt) and str(m.get("formato", "short")) == "short":    # longo: checa_longo
        try:
            i1, i2 = ffprobe(up), ffprobe(upt)
            d1, d2 = float(i1.get("format", {}).get("duration", 0)), float(i2.get("format", {}).get("duration", 0))
            v2 = [x for x in i2.get("streams", []) if x.get("codec_type") == "video"]
            mb = os.path.getsize(upt) / 1e6
            erros = []
            if abs(d1 - d2) > 0.5:
                erros.append(f"duração {d2:.1f}s x {d1:.1f}s do EN")
            if v2 and (v2[0].get("width"), v2[0].get("height")) != (LIMITES["largura"], LIMITES["altura"]):
                erros.append(f"{v2[0].get('width')}x{v2[0].get('height')}")
            if mb > LIMITES["tamanho_max_mb"]:
                erros.append(f"{mb:.2f} MB")
            (R.falha if erros else R.ok)("upload_pt_tecnico", "; ".join(erros) if erros else "mesma duração, 720x1280, até 3,8 MB")
        except Exception as e:
            R.aviso("upload_pt_tecnico", f"não conferi: {e}")


# ---------------------------------------------------------------- LONGO (09/12; docs/sistema/longos/README.md)
# 19/12 (Lucas, 09:46): "Eu quero no mínimo 8 minutos a todos, né? Então de 8 a 10 e meio, tá certo." Vale para os 4 formatos.
# (12/12 era 6 a 9 min enquanto não monetiza.) 8 min é o mínimo para o YouTube aceitar anúncio no meio do vídeo.
LIMITES_LONGO = {"duracao": (480.0, 630.0),
                 "tamanho_max_mb": 95.0,        # GitHub recusa arquivo > 100 MB
                 "tela": {"LH": (1920, 1080), "LC": (1920, 1080), "LK": (1080, 1920),
                          "LD": (1920, 1080), "LA": (1920, 1080), "L3": (1920, 1080), "LF": (1920, 1080)},
                 "titulo_max": 100, "titulo_ideal": 70, "capitulos": (4, 6),
                 # 22/12 (Lucas, resposta 10a): 3 fontes por ponto na PAUTA; no roteiro, 2 por fato quando o fatos.md é numerado; senão 4 no total
                 "fontes_por_fato": 2, "fontes_min": 4}
_SUF = r"L(?:[HCK]|D|A|3|F)"
ROTATIVIDADES = ("alta", "normal")   # 19/12 (R27, R28): alta = cortes em até 3 dias; normal = até +6 (kit/cortes.py PRAZO)


def eh_longo(pasta):
    """Pasta de longo: AAAA-MM-DD_LH / _LC / _LK (grade antiga), _LD / _LA / _L3 / _LF (grade de 19/12), ou com capitulos.json."""
    return bool(re.search(r"_" + _SUF + r"$", os.path.basename(os.path.normpath(pasta)))) or os.path.exists(os.path.join(pasta, "capitulos.json"))


def _tipo_longo(pasta):
    m = re.search(r"_(" + _SUF + r")$", os.path.basename(os.path.normpath(pasta)))
    return m.group(1) if m else "LH"


def checa_longo_semana(R, pasta):
    """Quantos longos na semana ISO e em que dia.
    Antes de GRADE4_DESDE (E3, backlog 17/12; Lucas 12/12): no máximo 1 por semana.
    Desde GRADE4_DESDE (Lucas 19/12): até 4 por semana, um por dia da grade, cada um no estilo do dia
    (quarta _LD dark, sexta _LA animação séria, sábado _L3 3D, domingo _LF curta)."""
    nome = os.path.basename(os.path.normpath(pasta))
    m = re.match(r"(\d{4}-\d{2}-\d{2})_(" + _SUF + r")$", nome)
    if not m:
        return
    dia = datetime.fromisoformat(m.group(1))
    sem = dia.isocalendar()[:2]
    pai = os.path.dirname(os.path.abspath(pasta))
    outros = []
    for irmao in sorted(os.listdir(pai)) if os.path.isdir(pai) else []:
        mm = re.match(r"(\d{4}-\d{2}-\d{2})_" + _SUF + r"$", irmao)
        if mm and irmao != nome and datetime.fromisoformat(mm.group(1)).isocalendar()[:2] == sem:
            outros.append(irmao)
    if m.group(1) < GRADE4_DESDE:
        if outros:
            R.falha("longo_semana", f"já existe longo na mesma semana ({', '.join(outros)}): máx. 1 por semana (Lucas 12/12)")
        else:
            R.ok("longo_semana", "1º longo da semana")
        return
    erros = []
    slot = LONGOS.get(dia.weekday())
    if not slot:
        erros.append(f"{m.group(1)} não é dia de longo (quarta, sexta, sábado e domingo; Lucas 19/12)")
    elif SUFIXO_LONGO[slot[1]] != m.group(2):
        erros.append(f"{m.group(1)} é dia de longo {slot[1]} (pasta _{SUFIXO_LONGO[slot[1]]}), não _{m.group(2)}")
    mesmo_dia = [o for o in outros if o[:10] == m.group(1)]
    if mesmo_dia:
        erros.append(f"outro longo no mesmo dia ({', '.join(mesmo_dia)})")
    if len(outros) + 1 > MAX_LONGOS_SEMANA:
        erros.append(f"{len(outros) + 1} longos na semana (máx. {MAX_LONGOS_SEMANA})")
    for e in erros:
        R.falha("longo_semana", e)
    if not erros:
        R.ok("longo_semana", f"longo {slot[1]} no dia certo; {len(outros) + 1} de {MAX_LONGOS_SEMANA} na semana")


_LINK = r"https?://[^\s)>\]]+"


def fontes_por_fato(texto):
    """[(rótulo do fato, nº de links distintos)] de um fatos.md numerado ("1." / "2)" no começo da linha, ou "## " por fato).
    Lista vazia quando não dá para contar por fato (texto corrido ou lista solta)."""
    blocos, atual = [], None
    for l in texto.splitlines():
        m = re.match(r"\s*(?:(\d+)[.)]\s|#{2,4}\s+(.+))", l)
        if m:
            atual = [(m.group(1) or m.group(2) or "").strip()[:40], set()]
            blocos.append(atual)
        if atual is not None:
            atual[1].update(re.findall(_LINK, l))
    return [(r, len(ls)) for r, ls in blocos] if len(blocos) >= 2 else []


def checa_fontes_longo(R, texto, por_fato=2, minimo=4):
    fatos = fontes_por_fato(texto)
    if fatos:
        poucos = [f"{r} ({n})" for r, n in fatos if n < por_fato]
        (R.falha if poucos else R.ok)("fontes", f"fatos com menos de {por_fato} links: {', '.join(poucos[:6])}" if poucos
                                      else f"{len(fatos)} fatos, todos com {por_fato}+ links")
        return
    n = len(set(re.findall(_LINK, texto)))
    (R.ok if n >= minimo else R.falha)("fontes", f"{n} links em fatos.md (mín {minimo} no longo; numere os fatos para contar {por_fato} por fato)")


def checa_rotatividade(R, pasta, meta):
    """19/12 (R27, R28): todo longo da grade nova grava meta.rotatividade = "alta" | "normal"; define o prazo dos cortes."""
    rot = str((meta or {}).get("rotatividade") or "").strip().lower()
    if rot in ROTATIVIDADES:
        R.ok("rotatividade", rot)
        return
    nome = os.path.basename(os.path.normpath(pasta))
    novo = nome[:10] >= GRADE4_DESDE or not re.match(r"\d{4}-\d{2}-\d{2}", nome)
    (R.falha if novo else R.aviso)("rotatividade", f"meta.json sem 'rotatividade' válida ({rot or 'vazia'}): use alta ou normal "
                                                    "(alta: cortes em até +3 dias; normal: até +6)")


def arquivos_longo(pasta, meta):
    """Arquivos obrigatórios do longo. Nascido em inglês (08 a 19/12): upload.mp4 EN + upload_pt.mp4. Nascido em português
    (desde 20/12): só upload.mp4 PT; o inglês vai como faixa de áudio (faixa_en.mp3, checa_faixa_en_longo)."""
    base = ["upload.mp4", "meta.json", "fatos.md", "qa_claude.md", "capitulos.json"]
    return base[:1] + ["upload_pt.mp4"] + base[1:] if idioma.nasce_en(pasta, meta) else base


def checa_faixa_en_longo(R, pasta, meta):
    """19/12 (Lucas, 09:46): "o vídeo feito em português e a gente tem áudio em inglês, faixa de áudio em inglês". Longo nascido
    em PT precisa de faixa_en.mp3 (python3 kit/faixa_en.py WORK). Sem ela: FALHA, ou AVISO se meta.faixa_en_motivo explicar."""
    if idioma.nasce_en(pasta, meta):
        return
    mot = str((meta or {}).get("faixa_en_motivo") or "").strip()
    if os.path.exists(os.path.join(pasta, "faixa_en.mp3")):
        R.ok("faixa_en", "faixa_en.mp3 presente (faixa de áudio EN do YouTube)")
    elif mot:
        R.aviso("faixa_en", f"sem faixa_en.mp3, motivo: {mot[:90]} (a próxima sessão refaz)")
    else:
        R.falha("faixa_en", "longo sem faixa_en.mp3: rode python3 kit/faixa_en.py <pasta> ou grave 'faixa_en_motivo' no meta.json")


def checa_cenas_grandiosas(R, m, dur_s=None):
    """19/12 (Lucas, 13:01): cenas grandiosas e bonitas, efeitos no nível mais alto sem gastar, uma no começo e uma no
    meio, para segurar a pessoa; podem virar short. meta.cenas_grandiosas_s = [segundos]. AVISO, não trava."""
    c = [x for x in (m.get("cenas_grandiosas_s") or []) if isinstance(x, (int, float))]
    if not c:
        R.aviso("cenas_grandiosas", "meta sem cenas_grandiosas_s: marque ao menos uma cena grandiosa no começo e uma no meio")
        return
    d = dur_s or m.get("duracao_s")
    if isinstance(d, (int, float)) and d > 0:
        comeco = any(x <= 0.25 * d for x in c)
        meio = any(0.35 * d <= x <= 0.65 * d for x in c)
        if not (comeco and meio):
            R.aviso("cenas_grandiosas", "falta cena grandiosa " + ("no começo" if not comeco else "no meio"))
            return
    R.ok("cenas_grandiosas", f"{len(c)} cena(s) marcadas")


def checa_som_pipo(R, pasta):
    """R80 (19/12): o "tum, pim" da Pipo toca no 1º segundo de todo short. O kit/compose.py grava WORK/som_pipo.json."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})_", os.path.basename(os.path.normpath(pasta)))
    if not m or m.group(1) < "2026-12-20":
        return
    f = os.path.join(pasta, "som_pipo.json")
    try:
        em = json.load(open(f, encoding="utf-8")).get("em") or []
    except Exception:
        em = None
    if em and min(em) <= 1.0:
        R.ok("som_pipo", f"tum, pim em {em} s")
    else:
        R.aviso("som_pipo", "sem o tum, pim da Pipo no 1º segundo: renderize com kit/compose.py (sem 'sem_som_pipo')")


def checa_marca_eco(R, pasta):
    """REGRAS §6.6 (22/12): marca d'água animada Eco no começo de todo short, aplicada por kit/marca_eco.py (grava marca_eco.json)."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})_([A-Z0-9]+)", os.path.basename(os.path.normpath(pasta)))
    if not m or m.group(1) < "2026-12-24" or m.group(2).startswith("L"):
        return
    f = os.path.join(pasta, "marca_eco.json")
    if os.path.exists(f):
        R.ok("marca_eco", "marca d'água Eco no começo do vídeo")
    else:
        R.aviso("marca_eco", "sem a marca d'água Eco: rode python3 kit/marca_eco.py <pasta> depois da cena final")


def checa_idioma_pt(R, pasta, meta):
    """19/12: desde idioma.VOLTA_PT o vídeo nasce em português em todas as redes; inglês só como faixa de áudio (longo e shorts)."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})_", os.path.basename(os.path.normpath(pasta)))
    if not m or m.group(1) < idioma.VOLTA_PT:
        return
    lg = str((meta or {}).get("lang_audio") or "").lower()
    if lg.startswith("en"):
        R.falha("idioma", "lang_audio = en: desde 20/12 o vídeo nasce em português em todas as redes; inglês só como faixa de áudio, no longo e nos shorts (Lucas 19/12)")
    elif lg == "pt":
        R.ok("idioma", "português")
    else:
        R.aviso("idioma", "meta.json sem 'lang_audio': \"pt\" (dados.py separa as métricas por idioma)")


def checa_longo(pasta, R=None):
    """Portão do longo. Mesmo espírito do `checa` dos shorts (veto, arquivos, vídeo, meta, fontes, idioma), com os números do longo:
    16:9 1920x1080 (compilado 1080x1920), 8 a 10,5 min (480 a 630 s), <= 95 MB, 4 a 6 capítulos, licenças da mídia pronta validadas, decupagem de longo válida."""
    R = R or Res()
    tipo = _tipo_longo(pasta); L = LIMITES_LONGO
    checa_longo_semana(R, pasta)
    if os.path.exists(os.path.join(pasta, "segurar.json")):
        R.falha("veto", "segurar.json presente: o Lucas vetou, não agendar")
    try:
        _m0 = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8"))
    except Exception:
        _m0 = {}
    checa_estampa_em_cena(R, _m0)
    checa_cenas_grandiosas(R, _m0)
    for f in arquivos_longo(pasta, _m0):
        ok = os.path.exists(os.path.join(pasta, f))
        (R.ok if ok else R.falha)(f"arquivo:{f}", "" if ok else "faltando")
    (R.ok if os.path.exists(os.path.join(pasta, "avaliacao_gemini.md")) else R.aviso)(
        "arquivo:avaliacao_gemini.md", "" if os.path.exists(os.path.join(pasta, "avaliacao_gemini.md")) else "sem relatório do Gemini (cota/429?): vale só o QA-Claude, registre no handover")
    tw, th = L["tela"].get(tipo, (1920, 1080))
    durs = {}
    for arq in ("upload.mp4", "upload_pt.mp4"):
        pa = os.path.join(pasta, arq)
        if not os.path.exists(pa):
            continue
        mb = os.path.getsize(pa) / 1e6
        (R.ok if mb <= L["tamanho_max_mb"] else R.falha)(f"tamanho:{arq}", f"{mb:.1f} MB (máx {L['tamanho_max_mb']}: o GitHub recusa > 100 MB)")
        info = ffprobe(pa)
        v = [x for x in info.get("streams", []) if x.get("codec_type") == "video"]
        a = [x for x in info.get("streams", []) if x.get("codec_type") == "audio"]
        got = (v[0].get("width"), v[0].get("height")) if v else None
        (R.ok if got == (tw, th) else R.falha)(f"resolucao:{arq}", f"{got} (esperado {tw}x{th})" if got != (tw, th) else f"{tw}x{th}")
        (R.ok if a else R.falha)(f"audio:{arq}", "tem trilha" if a else "sem áudio")
        dur = float(info.get("format", {}).get("duration", 0)); durs[arq] = dur
        lo, hi = L["duracao"]
        (R.ok if lo <= dur <= hi else R.falha)(f"duracao:{arq}", f"{dur:.0f} s ({dur / 60:.1f} min; longo = {lo / 60:g} a {hi / 60:g} min)")
        if arq == "upload.mp4" and a:
            lufs, pk = loudness(pa)
            if lufs is not None:
                (R.ok if abs(lufs - LIMITES["lufs_alvo"]) <= LIMITES["lufs_tol"] else R.aviso)("lufs", f"{lufs:.1f} LUFS (alvo {LIMITES['lufs_alvo']})")
    if len(durs) == 2 and abs(durs["upload.mp4"] - durs["upload_pt.mp4"]) > 2.0:
        R.falha("duracao_pt", f"EN {durs['upload.mp4']:.1f} s x PT {durs['upload_pt.mp4']:.1f} s: a versão PT tem que ter a mesma duração (±2 s)")
    # inalterado depois de agendado (mesma regra dos shorts)
    ag, up = os.path.join(pasta, "agendado.json"), os.path.join(pasta, "upload.mp4")
    if os.path.exists(ag) and os.path.exists(up):
        try:
            h0 = json.load(open(ag, encoding="utf-8")).get("upload_sha256")
        except Exception:
            h0 = None
        if h0:
            (R.ok if h0 == sha256(up) else R.falha)("upload_inalterado", "igual ao agendado" if h0 == sha256(up) else "upload.mp4 mudou depois de agendado")
    # meta
    meta = {}
    try:
        meta = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8"))
    except Exception as e:
        R.falha("meta.json", f"ilegível: {e}")
    checa_sem_mencao_ia(R, meta)
    tit, desc, com = meta.get("titulo", ""), meta.get("descricao", ""), meta.get("comentario_fixado", "")
    if not tit:
        R.falha("titulo", "vazio")
    elif len(tit) > L["titulo_max"]:
        R.falha("titulo", f"{len(tit)} caracteres (máx {L['titulo_max']})")
    else:
        (R.ok if len(tit) <= L["titulo_ideal"] else R.aviso)("titulo", f"{len(tit)} caracteres")
    (R.ok if com else R.falha)("comentario_fixado", com or "vazio")
    tags = [t if t.startswith("#") else "#" + t for t in (meta.get("hashtags") or re.findall(r"#\w+", desc))]
    if not any(t.lower() == "#pipopop" for t in tags):
        R.falha("hashtags", "sem #PipoPop")
    elif not (3 <= len(tags) <= 5):
        R.aviso("hashtags", f"{len(tags)} hashtags (use 3-5)")
    else:
        R.ok("hashtags", " ".join(tags))
    texto = " ".join([tit, desc, com]).lower()
    for g in GENERICOS:
        if g in texto:
            R.aviso("interacao", f"pedido genérico '{g}' (GUARDRAILS §3.5)")
    for pat in PROIBIDAS:
        if re.search(pat, texto):
            R.falha("tema_proibido", f"bate em '{pat}' (GUARDRAILS §1)")
    (R.ok if str(meta.get("melhoria_aplicada", "")).strip() else R.falha)("melhoria_aplicada", "ok" if str(meta.get("melhoria_aplicada", "")).strip() else "meta.json sem 'melhoria_aplicada'")
    if str(meta.get("formato", "")) not in ("longo", "long"):
        R.falha("formato", "meta.json sem \"formato\": \"longo\" (separa as métricas de longo e de short)")
    checa_marca_clube(R, meta)
    checa_rotatividade(R, pasta, meta)
    if idioma.nasce_en(pasta, meta):
        checa_idioma_en(R, pasta, meta)
    else:
        checa_faixa_en_longo(R, pasta, meta)
        checa_idioma_pt(R, pasta, meta)
    # horário: slot do longo da grade (19/12: quarta dark, sexta animação, sábado 3D, domingo curta, 11:00;
    # antes: terça 11:00 LC com o ajuste do horário de verão dos EUA)
    h = meta.get("horario_sugerido") or meta.get("horario")
    if h:
        try:
            dt = datetime.fromisoformat(str(h).replace("Z", "+00:00"))
            lg = slot_longo(dt)
            hm = dt.strftime("%H:%M")
            _suf = {"original_C": "LC", "original_H": "LH", "compilado": "LK", **SUFIXO_LONGO}
            ok_h = bool(lg and lg[0] == hm and _suf.get(lg[1]) == tipo)
            (R.ok if ok_h else R.falha)("horario", f"{hm} ({'slot do longo ' + tipo if ok_h else 'fora da grade dos longos (guardrails.LONGOS): ' + str(lg)})")
        except Exception:
            R.aviso("horario", f"não entendi '{h}'")
    else:
        R.falha("horario", "sem horário no meta.json (o longo tem slot fixo)")
    # fontes (22/12, Lucas 10a): 2 links por fato no roteiro quando der para contar por fato; senão 4 no total
    fp = os.path.join(pasta, "fatos.md")
    if os.path.exists(fp):
        checa_fontes_longo(R, open(fp, encoding="utf-8").read(), L["fontes_por_fato"], L["fontes_min"])
    # decupagem de longo (capítulos 4 a 6, colados, 8 a 10,5 min, cast, Pipo com arco, cortes marcados; 22/12: LD/LA/L3/LF com 6 cortes candidatos)
    try:
        import decupagem as _dc
        df, dw, do = _dc.valida_longo(pasta)
        for x in df:
            R.falha("decupagem_longo", x[:200])
        for x in dw:
            R.aviso("decupagem_longo", x[:200])
        if not df:
            R.ok("decupagem_longo", f"{len(do)} checagem(ns) ok")
    except Exception as e:
        R.falha("decupagem_longo", f"não consegui validar: {type(e).__name__}: {e}")
    # licenças da mídia pronta (09/12: validar ligado ao portão): decupagem com `midia` exige licencas.json válido
    try:
        import licencas as _lic
        usa_midia = False
        for dj in sorted(glob.glob(os.path.join(pasta, "decupagem_cap*.json"))):
            if '"midia"' in open(dj, encoding="utf-8").read() or '"licenca_id"' in open(dj, encoding="utf-8").read():
                usa_midia = True
        existe = os.path.exists(os.path.join(pasta, "licencas.json"))
        if existe:
            erros = _lic.valida(_lic.carrega(pasta))
            for e in erros:
                R.falha("licencas", e)
            if not erros:
                R.ok("licencas", f"{len(_lic.carrega(pasta))} item(ns) com licença permitida")
                cred = _lic.bloco_creditos(_lic.carrega(pasta))
                if any(_lic.exige_credito(i) for i in _lic.carrega(pasta)) and "Credits:" not in desc:
                    R.falha("licencas_credito", "há item CC BY ou foto de notícia mas a descrição do meta.json não tem o bloco 'Credits:' (python3 kit/licencas.py creditos <pasta>)")
                for w in _lic.avisos(_lic.carrega(pasta)):
                    R.aviso("licencas", w)
        elif usa_midia:
            R.falha("licencas", "a decupagem usa `midia` mas não há licencas.json (kit/licencas.py adicionar)")
        else:
            R.ok("licencas", "sem mídia pronta (só animação do kit)")
    except Exception as e:
        R.falha("licencas", f"não consegui validar: {type(e).__name__}: {e}")
    # roteiro: contrato_longo (gênero, narrador, sem loop, sem verbo de pedido)
    rp = os.path.join(pasta, "roteiro.json")
    if os.path.exists(rp):
        try:
            import contrato_roteiro as _cr
            R_ = json.load(open(rp, encoding="utf-8"))
            cf, cw, co = _cr.checa(R_, None, tipo[-1] if tipo in ("LH", "LC") else "", "en" if idioma.nasce_en(pasta, meta) else "pt")
            for x in cf:
                R.falha("contrato_longo", x[:200])
            for x in cw:
                R.aviso("contrato_longo", x[:200])
            if not cf:
                R.ok("contrato_longo", "ok")
        except Exception as e:
            R.aviso("contrato_longo", f"não consegui validar: {type(e).__name__}: {e}")
    return R


RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def le_aval(dia, pilar, raiz=None):
    """Linha do pilar no aval do dia (docs/diretor/aval/AAAA-MM-DD.md): {'status','charme','tema'} ou None (sem arquivo/linha)."""
    p = os.path.join(raiz or RAIZ, "docs", "diretor", "aval", f"{dia}.md")
    if not os.path.exists(p):
        return None
    cab = None
    for l in open(p, encoding="utf-8").read().splitlines():
        if not l.strip().startswith("|"):
            continue
        cel = [c.strip() for c in l.strip().strip("|").split("|")]
        if cab is None:
            if cel and cel[0].lower() == "pilar":
                cab = [c.lower() for c in cel]
            continue
        if set("".join(cel)) <= set("-: "):
            continue
        if cel[0].upper() == pilar.upper() and len(cel) == len(cab):
            d = dict(zip(cab, cel))
            return {"status": d.get("status", "").lower(), "charme": d.get("charme", "").lower(), "tema": d.get("tema", "")}
    return None


def checa_fixado_por_rede(R, meta):
    """E4 (AN6, backlog 17/12): a chamada final é uma gaveta por rede; comentario_fixado (EN, YouTube) e comentario_fixado_pt
    iguais é cópia sem adaptar o idioma: FALHA."""
    a, b = (meta.get("comentario_fixado") or "").strip(), (meta.get("comentario_fixado_pt") or "").strip()
    if a and b:
        if a.lower() == b.lower():
            R.falha("fixado_por_rede", "comentario_fixado e comentario_fixado_pt são iguais: escreva cada um no idioma da rede (AN6)")
        else:
            R.ok("fixado_por_rede", "EN e PT diferentes")


def checa_corte_apos_longo(R, pasta, meta):
    """19/12 (42 §1.3 regra 5): pasta de corte (AAAA-MM-DD_K<n>, com corte.json) só publica depois do longo de origem público.
    FALHA se o horário do corte não for depois do horário do longo (meta.json do longo na mesma fila)."""
    cj = os.path.join(pasta, "corte.json")
    if not re.search(r"_K\d+$", os.path.basename(os.path.normpath(pasta))) or not os.path.exists(cj):
        return
    try:
        import cortes as _ct
        longo = json.load(open(cj, encoding="utf-8")).get("longo")
        ml = json.load(open(os.path.join(os.path.dirname(os.path.abspath(pasta)), longo, "meta.json"), encoding="utf-8"))
    except Exception as e:
        R.aviso("corte_apos_longo", f"não achei o meta.json do longo de origem: {type(e).__name__}")
        return
    hc, hl = (meta or {}).get("horario_sugerido") or (meta or {}).get("horario"), ml.get("horario_sugerido") or ml.get("horario")
    if not hc or not hl:
        R.aviso("corte_apos_longo", "sem horário no meta do corte ou do longo")
    elif _ct.antes_do_longo(hc, hl):
        R.falha("corte_apos_longo", f"o corte ({hc}) sai antes do longo {longo} ({hl}): o 1º corte só depois do longo público")
    else:
        R.ok("corte_apos_longo", f"depois do longo {longo}")


def checa_aval(R, pasta, pilar, meta, raiz=None):
    """A6 + A7 (backlog 15/12; docs/diretor/aval/README.md; PAUTAS.md 12/12).
    A6: tema com status `troca` no aval do dia não pode ser produzido (FALHA), a menos que meta.aval_troca_atendida = true
        (o tema foi refeito com o pedido do Lucas). Sem aval do dia: AVISO (o aval começou em 14/12).
    A7: meta.pipo_charme exige "ok" na coluna charme do aval do dia e no máximo 1 por semana (pastas irmãs a até 6 dias)."""
    nome = os.path.basename(os.path.normpath(pasta))
    m = re.match(r"(\d{4}-\d{2}-\d{2})_([MHC])$", nome)
    charme = bool(meta.get("pipo_charme")) if isinstance(meta, dict) else False
    if not m:
        if charme:
            R.falha("pipo_charme", "pasta sem data/pilar no nome: não dá para conferir o aval")
        return
    dia, pil = m.group(1), m.group(2)
    av = le_aval(dia, pil, raiz)
    if av is None:
        if charme:
            R.falha("pipo_charme", f"pipo_charme sem aval do dia (docs/diretor/aval/{dia}.md): só entra com o ok do Lucas")
        elif dia >= "2026-12-14":
            R.aviso("aval", f"sem linha do pilar {pil} em docs/diretor/aval/{dia}.md")
        return
    if av["status"].startswith("troca"):
        if isinstance(meta, dict) and meta.get("aval_troca_atendida") is True:
            R.ok("aval", f"troca atendida ({av['status'][:50]})")
        else:
            R.falha("aval", f"aval do dia pede {av['status'][:80]!r}: tema com troca não pode ser produzido (refaça com o pedido e marque meta.aval_troca_atendida)")
    else:
        R.ok("aval", av["status"] or "sem status")
    if charme:
        c = av["charme"]
        if not re.search(r"\bok\b", c):
            R.falha("pipo_charme", f"pipo_charme sem 'ok' do Lucas na coluna charme do aval de {dia} (está '{c or 'vazio'}')")
        pai = os.path.dirname(os.path.abspath(pasta))
        d0 = datetime.fromisoformat(dia)
        outros = []
        for irmao in sorted(os.listdir(pai)) if os.path.isdir(pai) else []:
            mm = re.match(r"(\d{4}-\d{2}-\d{2})_", irmao)
            if not mm or irmao == nome:
                continue
            if abs((datetime.fromisoformat(mm.group(1)) - d0).days) > 6:
                continue
            try:
                if json.load(open(os.path.join(pai, irmao, "meta.json"), encoding="utf-8")).get("pipo_charme"):
                    outros.append(irmao)
            except Exception:
                pass
        if outros:
            R.falha("pipo_charme", f"já houve pipo_charme na semana ({', '.join(outros)}): máx. 1 por semana")
        elif re.search(r"\bok\b", c):
            R.ok("pipo_charme", "ok do Lucas no aval; 1º da semana")


def checa_bloco_idioma(R, pasta, meta):
    """E2 (backlog 17/12; auditoria 12/12 item 5): pasta de um dia de bloco PT do E-IDIOMA (idioma.bloco_idioma) tem de gravar
    meta.experimento_idioma == "pt"; sem isso o vídeo entra sujo na comparação PT x EN. Vale a partir de 2026-12-18
    (as pastas anteriores já estão publicadas)."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})_", os.path.basename(os.path.normpath(pasta)))
    if not m or m.group(1) < "2026-12-18" or idioma.bloco_idioma(m.group(1)) != "pt":
        return
    v = meta.get("experimento_idioma") if isinstance(meta, dict) else None
    if v == "pt":
        R.ok("experimento_idioma", "dia de bloco PT marcado")
    else:
        R.falha("experimento_idioma", f'{m.group(1)} é dia de bloco PT do E-IDIOMA: grave meta.experimento_idioma = "pt" (está {v!r})')


FONTES_SHORT = 2   # 22/12 (Lucas 10a): 2 por fato no roteiro; 3 por ponto fica na pauta


def checa_proveniencia_short(R, pasta):
    """Foto em short (22/12): aceita o mesmo que o longo, pelo kit/licencas.py. Fonte: WORK/licencas.json (formato do longo) ou
    WORK/img/proveniencia.tsv (arquivo, título, autor, licença, url[, chave=valor ...]). Na TSV valem: PD/CC0/NASA (o de sempre),
    banco grátis (Pexels, Pixabay, Unsplash, Coverr, Mixkit; com data=AAAA-MM-DD e licenca_url= ou licenca_texto=) e
    foto de notícia com crédito (licença noticia_credito; com fonte= e autor ou veiculo=; AVISO de risco). Giphy, Tenor, busca do
    Google e ESA continuam proibidos."""
    import licencas as _lic
    imgd = os.path.join(pasta, "img")
    tem_foto = os.path.isdir(imgd) and any(f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) for f in os.listdir(imgd))
    lj = os.path.join(pasta, "licencas.json")
    if os.path.exists(lj):
        try:
            itens = _lic.carrega(pasta)
        except Exception as e:
            R.falha("proveniencia", f"licencas.json ilegível: {e}")
            return
        erros = _lic.valida(itens)
        for e in erros:
            R.falha("proveniencia", e)
        for w in _lic.avisos(itens):
            R.aviso("proveniencia", w)
        if not erros:
            R.ok("proveniencia", f"{len(itens)} item(ns) em licencas.json")
        return
    if not tem_foto:
        return
    pv = os.path.join(imgd, "proveniencia.tsv")
    if not os.path.exists(pv):
        R.falha("proveniencia", "foto sem img/proveniencia.tsv (ou licencas.json) com licença")
        return
    erros, avisos, n = [], [], 0
    for l in open(pv, encoding="utf-8").read().splitlines():
        if not l.strip() or l.lstrip().startswith("#"):
            continue
        n += 1
        e, w = _lic.valida_linha_tsv(l)
        erros += e; avisos += w
    for e in erros:
        R.falha("proveniencia", e)
    for w in avisos:
        R.aviso("proveniencia", w)
    if not n:
        R.falha("proveniencia", "img/proveniencia.tsv vazio")
    elif not erros:
        R.ok("proveniencia", f"{n} foto(s) com licença registrada")


def checa_grade_dia(R, pasta, meta, arq=None):
    """22/12: piso de 2 shorts por dia (kit/cortes.py checa_grade). Ao checar um corte ou short extra, confere o dia dele na base
    dados/cortes.jsonl. AVISO (não FALHA): o portão roda vídeo a vídeo e o dia ainda pode encher."""
    nome = os.path.basename(os.path.normpath(pasta))
    m = re.match(r"(\d{4}-\d{2}-\d{2})_", nome)
    corte = bool(re.search(r"_K\d+$", nome)) or (meta or {}).get("origem") == "corte" or bool((meta or {}).get("longo_pai"))
    extra = (meta or {}).get("origem") == "extra" or not re.search(r"_[MHC]$", nome)
    if not m or not (corte or extra):
        return
    try:
        import cortes as _ct
        from datetime import date as _date, timedelta as _td
        dia = _date.fromisoformat(m.group(1))
        f, _ = _ct.checa_grade(_ct.ler(arq or _ct.ARQ), dia - _td(days=dia.weekday()))
    except Exception as e:
        R.aviso("grade_dia", f"não consegui ler a grade de cortes: {type(e).__name__}: {e}")
        return
    do_dia = [x for x in f if x.startswith(m.group(1))]
    if do_dia:
        R.aviso("grade_dia", f"{do_dia[0]}: o dia ainda está abaixo do piso de shorts (kit/cortes.py checa_grade)")
    else:
        R.ok("grade_dia", f"{m.group(1)}: piso de 2 shorts no dia")


def checa_estampa_em_cena(R, m):
    """19/12 (Lucas, chamada): "a estampa da camisa tem que sair diretamente no vídeo... só pra gente reaproveitar frame".
    Longo com estampa (meta.estampa) precisa dizer em que segundo a arte aparece em cena (meta.cena_estampa_s).
    A Pipo na estampa é detalhe minúsculo (meta.pipo_na_estampa: "detalhe"); estampa focada nela só na linha própria (meta.linha_pipo)."""
    if not m.get("estampa"):
        return
    ok = isinstance(m.get("cena_estampa_s"), (int, float))
    (R.ok if ok else R.falha)("estampa_em_cena", "" if ok else "meta.estampa sem meta.cena_estampa_s: a arte da estampa tem de aparecer no vídeo (reaproveitar frame)")
    pipo = m.get("pipo_na_estampa", "detalhe")
    if pipo not in ("detalhe", "nenhuma") and not m.get("linha_pipo"):
        R.aviso("pipo_na_estampa", f"Pipo {pipo!r} na estampa: fora da linha própria da Pipo ela é só um detalhe minúsculo no canto")


def checa(pasta, pilar=None):
    R = Res()
    # Guardrail semanal (kit/guardrail.py, 19/12): com dados/trava_semanal.json (N3), segura só NOVIDADE (meta.novidade).
    # Cortes, extras e longo do calendário sem novidade nunca são travados: a publicação diária não para (R26).
    try:
        import guardrail as _semanal
        _mp = os.path.join(pasta, "meta.json")
        _meta_trava = json.load(open(_mp, encoding="utf-8")) if os.path.exists(_mp) else {}
        _trava, _motivo = _semanal.checa_trava(_meta_trava, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    except Exception as _e:
        _trava, _motivo = False, ""
        R.aviso("semanal_trava", f"não consegui ler a trava semanal: {_e}")
    if _trava:
        R.falha("semanal_reprovado", _motivo)
    nome = os.path.basename(os.path.normpath(pasta))
    if eh_longo(pasta):
        return checa_longo(pasta, R)       # portão do longo (09/12): 16:9, 8 a 10,5 min, licenças, capítulos
    if pilar is None:
        m = re.search(r"_([MHC])$", nome)
        pilar = m.group(1) if m else "_"
    if os.path.exists(os.path.join(pasta, "segurar.json")):
        R.falha("veto", "segurar.json presente: o Lucas vetou, não agendar")

    # arquivos obrigatórios
    for f in ["upload.mp4", "meta.json", "fatos.md", "avaliacao_gemini.md", "qa_claude.md"]:
        (R.ok if os.path.exists(os.path.join(pasta, f)) else R.falha)(f"arquivo:{f}", "" if os.path.exists(os.path.join(pasta, f)) else "faltando")
    # 04/12: personagem flutuando/sem pernas repetiu no QA (M e H); o produtor do H não chamou o valida() do molde
    gen = os.path.join(pasta, "gen_cenas.py")
    if os.path.exists(gen):
        (R.ok if "valida(" in open(gen, encoding="utf-8").read() else R.aviso)("molde_valida", "gen_cenas.py sem valida() do molde (flutuando/rosto/legenda não checados)" if "valida(" not in open(gen, encoding="utf-8").read() else "")
    up = os.path.join(pasta, "upload.mp4")
    if os.path.exists(up):
        mb = os.path.getsize(up) / 1e6
        (R.ok if mb <= LIMITES["tamanho_max_mb"] else R.falha)("tamanho", f"{mb:.2f} MB (máx {LIMITES['tamanho_max_mb']})")
        info = ffprobe(up)
        v = [s for s in info.get("streams", []) if s.get("codec_type") == "video"]
        a = [s for s in info.get("streams", []) if s.get("codec_type") == "audio"]
        if v and (v[0].get("width"), v[0].get("height")) == (LIMITES["largura"], LIMITES["altura"]):
            R.ok("resolucao", "720x1280")
        else:
            R.falha("resolucao", f"{v[0].get('width') if v else '?'}x{v[0].get('height') if v else '?'} (esperado 720x1280)")
        (R.ok if a else R.falha)("audio", "tem trilha" if a else "sem áudio")
        dur = float(info.get("format", {}).get("duration", 0))
        # 26/12: pasta "_S7" = formato de 7 s com texto longo (docs/diretor/modelo_receita/PADROES.md, V1 a V3)
        pd = "S7" if os.path.basename(os.path.normpath(pasta)).endswith("_S7") else pilar
        lo, hi = LIMITES["duracao"].get(pd, LIMITES["duracao"]["_"])
        (R.ok if lo <= dur <= hi else R.falha)("duracao", f"{dur:.1f}s (pilar {pd}: {lo}-{hi}s)")
        # Ciclo 04 (02/12): o FB recusou o C da vó em 01/12 ("unable to process the media") porque o upload.mp4
        # foi regravado depois de agendado. Quem agenda grava o sha256 em agendado.json ("upload_sha256",
        # `python3 kit/guardrails.py --marca <pasta>`); se o arquivo mudar depois, é FALHA: reagendar, nunca trocar por baixo.
        _ag = os.path.join(pasta, "agendado.json"); _up = os.path.join(pasta, "upload.mp4")
        if os.path.exists(_ag) and os.path.exists(_up):
            try:
                _h0 = json.load(open(_ag, encoding="utf-8")).get("upload_sha256")
            except Exception:
                _h0 = None
            if _h0:
                (R.ok if _h0 == sha256(_up) else R.falha)("upload_inalterado",
                    "igual ao agendado" if _h0 == sha256(_up) else "upload.mp4 mudou depois de agendado: reagende as 3 redes com o arquivo novo (falha do FB de 01/12)")
                try:
                    _h1 = json.load(open(_ag, encoding="utf-8")).get("upload_pt_sha256")
                except Exception:
                    _h1 = None
                _upt = os.path.join(pasta, "upload_pt.mp4")
                if _h1 and os.path.exists(_upt) and _h1 != sha256(_upt):
                    R.falha("upload_pt_inalterado", "upload_pt.mp4 mudou depois de agendado: reagende Instagram/Facebook com o arquivo novo")
            else:
                R.aviso("upload_inalterado", "agendado.json sem upload_sha256: rode `python3 kit/guardrails.py --marca <pasta>` logo depois de agendar")
        if a:
            lufs, pk = loudness(up)
            if lufs is not None:
                d = abs(lufs - LIMITES["lufs_alvo"])
                (R.ok if d <= LIMITES["lufs_tol"] else R.aviso)("lufs", f"{lufs:.1f} LUFS (alvo {LIMITES['lufs_alvo']})")
            if pk is not None:
                (R.ok if pk <= LIMITES["pico_max_db"] else R.aviso)("pico", f"{pk:.1f} dBFS")

    # meta
    meta = {}
    mp = os.path.join(pasta, "meta.json")
    if os.path.exists(mp):
        try:
            meta = json.load(open(mp, encoding="utf-8"))
        except Exception as e:
            R.falha("meta.json", f"JSON inválido: {e}")
    checa_aval(R, pasta, pilar, meta)
    checa_bloco_idioma(R, pasta, meta)
    tit = meta.get("titulo", "")
    checa_sem_mencao_ia(R, meta)
    desc = meta.get("descricao", "")
    if not tit:
        R.falha("titulo", "vazio")
    elif len(tit) > LIMITES["titulo_max"]:
        R.falha("titulo", f"{len(tit)} caracteres (máx {LIMITES['titulo_max']})")
    elif len(tit) > LIMITES["titulo_ideal"]:
        R.aviso("titulo", f"{len(tit)} caracteres (ideal até {LIMITES['titulo_ideal']})")
    else:
        R.ok("titulo", f"{len(tit)} caracteres")
    tags = meta.get("hashtags") or re.findall(r"#\w+", desc)
    tags = [t if t.startswith("#") else "#" + t for t in tags]
    lo, hi = LIMITES["hashtags"]
    if not tags:
        R.falha("hashtags", "nenhuma hashtag (pedido do Lucas: obrigatório)")
    else:
        msgs = []
        if not any(t.lower() == "#pipopop" for t in tags): msgs.append("sem #PipoPop")
        if not (lo <= len(tags) <= hi): msgs.append(f"{len(tags)} hashtags (use {lo}-{hi})")
        if not all(t.lower() in desc.lower() for t in tags): msgs.append("nem todas estão no fim da descrição")
        (R.falha if "sem #PipoPop" in msgs or "nem todas" in " ".join(msgs) else (R.aviso if msgs else R.ok))("hashtags", "; ".join(msgs) or " ".join(tags))
    com = meta.get("comentario_fixado", "")
    (R.ok if com else R.falha)("comentario_fixado", com or "vazio")
    checa_fixado_por_rede(R, meta)
    checa_marca_clube(R, meta)          # 19/12: futebol liberado, escudo e rosto de jogador em arte não
    checa_idioma_pt(R, pasta, meta)     # 19/12: vídeo em português em todas as redes
    checa_corte_apos_longo(R, pasta, meta)
    checa_grade_dia(R, pasta, meta)     # 22/12: piso de 2 shorts por dia (AVISO)
    checa_som_pipo(R, pasta)            # R80: tum, pim no 1º segundo de todo short
    checa_marca_eco(R, pasta)           # REGRAS §6.6: marca d'água Eco no começo de todo short
    texto = " ".join([tit, desc, com]).lower()
    for g in GENERICOS:
        if g in texto:
            R.aviso("interacao", f"pedido genérico '{g}' (GUARDRAILS §3.5)")
    for pat in PROIBIDAS:
        if re.search(pat, texto):
            R.falha("tema_proibido", f"bate em '{pat}' (GUARDRAILS §1). Exceção Neymaro só como caricatura, sem nome real")
    h = meta.get("horario_sugerido") or meta.get("horario")
    if h:
        try:
            dt = datetime.fromisoformat(str(h).replace("Z", "+00:00"))
            hm = dt.strftime("%H:%M")
            sl = slots_do_dia(dt)
            lg = slot_longo(dt)
            if pilar in PILARES and len(pilar) == 1:
                esp = slot_pilar(dt, pilar)
                (R.ok if hm == esp else R.falha)("horario", f"{hm} ({'slot do pilar ' + pilar if hm == esp else f'o slot do {pilar} neste dia é {esp}'}; FALHA desde 14/12, auditoria 3)")
            else:
                ok_h = hm in sl or (lg and hm == lg[0])
                (R.ok if ok_h else R.aviso)("horario", f"{hm} ({'slot da tabela' if ok_h else 'fora da tabela (guardrails.SLOTS/LONGOS)'})")
            br = braco_horario(dt)
            if br:
                mb = str(meta.get("braco_horario") or "").lower()
                (R.ok if mb == br else R.aviso)("braco_horario", f"teste de horário: braço {br}" if mb == br else
                                               f"meta.json 'braco_horario' = '{mb or 'vazio'}', o dia {dt:%d/%m} é do braço {br.upper()} (teste de horário)")
        except Exception:
            R.aviso("horario", f"não entendi '{h}'")
    else:
        R.aviso("horario", "sem horário no meta.json (usar o próximo slot)")

    # quadro 1 (achado do QA-Claude 2x: ep012 26/11 e ep015 28/11): texto do conflito tem que estar na tela no 1º meio segundo
    cp = os.path.join(pasta, "cenas.json")
    if os.path.exists(cp):
        try:
            c0 = json.load(open(cp, encoding="utf-8"))["cenas"][0]
            ok1 = False
            for e in c0.get("elementos", []):
                _tx0 = e.get("texto", "")
                _tx0 = (_tx0.get("en") or "") if isinstance(_tx0, dict) else str(_tx0)   # texto por idioma (07/12): o mestre
                if e.get("tipo") != "texto" or len(_tx0.split()) < 3:
                    continue
                ents = [a.get("em", 0) for a in e.get("acoes", []) if a.get("faz") == "entra"]
                if not ents or min(ents) <= 0.3:
                    ok1 = True
            (R.ok if ok1 else R.falha)("quadro1", "texto de conflito (3+ palavras) na tela até 0,3 s" if ok1 else "quadro 1 sem texto de conflito (3+ palavras) até 0,3 s: ver docs/diretor/cadernos/QA_claude.md")
        except Exception as ex:
            R.aviso("quadro1", f"não li o cenas.json: {ex}")
    else:
        R.aviso("quadro1", "sem cenas.json na pasta (copie para checar o quadro 1)")

    # fatos (22/12, Lucas: 3 fontes em tudo; era 2): pelo menos 3 links distintos em fatos.md, em todo short (corte e extra também)
    fp = os.path.join(pasta, "fatos.md")
    if os.path.exists(fp):
        n = len(set(re.findall(_LINK, open(fp, encoding="utf-8").read())))
        (R.ok if n >= FONTES_SHORT else R.falha)("fontes", f"{n} links em fatos.md (mín {FONTES_SHORT})")

    # escada de melhoria (30/11): todo vídeo declara a melhoria sobre o anterior
    try:
        _m = json.load(open(os.path.join(pasta, "meta.json"), encoding="utf-8"))
    except Exception:
        _m = {}
    (R.ok if str(_m.get("melhoria_aplicada", "")).strip() else R.falha)(
        "melhoria_aplicada", "ok" if str(_m.get("melhoria_aplicada", "")).strip() else "meta.json sem 'melhoria_aplicada' (docs/diretor/ESCADA_DE_MELHORIA.md)")

    # 08 §2.2 (30/11, achado repetido do QA em ep020 e ep021): toda cena declara "lugar" e "liga_com"
    try:
        _c = json.load(open(os.path.join(pasta, "cenas.json"), encoding="utf-8"))
        _sem = [i for i, sc in enumerate(_c.get("cenas", [])) if not (sc.get("lugar") and sc.get("liga_com"))]
        if _sem:
            _dura = os.path.basename(pasta.rstrip("/"))[:10] >= "2026-12-01"
            (R.falha if _dura else R.aviso)("lugar_liga_com", f"cenas sem 'lugar'/'liga_com': {_sem[:8]} (08 §2.2)")
        else:
            R.ok("lugar_liga_com", "todas as cenas ligadas à fala")
    except FileNotFoundError:
        pass
    except Exception as e:
        R.aviso("lugar_liga_com", f"cenas.json ilegível: {e}")

    # estilo visual (05/12): todo vídeo escolhe um estilo do catálogo (docs/sistema/10_ESTILOS_VISUAIS.md)
    try:
        _cat = {e["id"] for e in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit2d", "estilos", "estilos.json"), encoding="utf-8"))["estilos"]}
    except Exception:
        _cat = {"pipopop"}
    _est = str(_m.get("estilo", "")).strip()
    (R.ok if _est in _cat else R.falha)("estilo", _est if _est in _cat else f"meta.json sem 'estilo' válido ({_est or 'vazio'}); veja 10_ESTILOS_VISUAIS.md")
    # escolha às cegas (06/12): com "estilos_candidatos", o estilo tem que ser o que kit2d/estilos/escolher.py devolve
    _cand = _m.get("estilos_candidatos")
    if isinstance(_cand, list) and len(_cand) == 2:
        try:
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit2d", "estilos"))
            import escolher as _esc
            _v = _esc.vencedor(str(_cand[0]), str(_cand[1]))
            (R.ok if _v == _est else R.falha)("estilo_escolha", f"candidatos {_cand} -> {_v}" if _v == _est else f"estilo '{_est}' não é o escolhido entre {_cand}: rode kit2d/estilos/escolher.py")
        except ValueError as e:
            R.falha("estilo_escolha", f"candidatos {_cand}: {e}")
        except Exception as e:
            R.aviso("estilo_escolha", f"não deu para conferir: {e}")
    elif _est:
        R.aviso("estilo_escolha", "meta.json sem 'estilos_candidatos' (2 estilos): rode kit2d/estilos/escolher.py (10_ESTILOS)")

    # VIRADA PARA O INGLÊS (07/12, decisão do Lucas): de 08/12 em diante o vídeo nasce em EN; o YouTube recebe a faixa PT
    # (faixa_pt.mp3) e o Instagram/Facebook a versão PT (upload_pt.mp4, com titulo_pt/descricao_pt).
    _dm = re.match(r"(\d{4}-\d{2}-\d{2})_", nome)
    _en = idioma.nasce_en(pasta, _m)
    if _en:
        checa_idioma_en(R, pasta, _m)
    # faixa em inglês (Lucas, 05/12: obrigatória; vale para vídeos de 06/12 em diante QUE NASCERAM EM PT).
    # 19/12 (Lucas, 12:57): a faixa de áudio em inglês "vai para os shorts também, com certeza": segue cobrada nos shorts.
    if _dm and "2026-12-06" <= _dm.group(1) and not _en:
        _mot = str(_m.get("faixa_en_motivo", "")).strip()
        if os.path.exists(os.path.join(pasta, "faixa_en.mp3")):
            R.ok("faixa_en", "faixa_en.mp3 presente")
        elif _mot:
            R.aviso("faixa_en", f"sem faixa_en.mp3, motivo: {_mot[:90]} (próxima sessão refaz)")
        else:
            R.falha("faixa_en", "sem faixa_en.mp3: rode python3 kit/faixa_en.py <pasta> (G3) ou grave 'faixa_en_motivo' no meta.json")
        # hashtags EN traduzidas (Lucas, 06/12): tag igual à da descrição PT, fora #PipoPop/#shorts, é suspeita
        _tag = lambda s: {t.lower() for t in re.findall(r"#(\w+)", str(s or ""))} - {"pipopop", "shorts"}
        _iguais = sorted(_tag(_m.get("descricao_en")) & _tag(_m.get("descricao")))
        (R.aviso if _iguais else R.ok)("hashtags_en", f"iguais às do PT (traduza, se não for nome próprio): {_iguais}" if _iguais else "traduzidas")

    # QA-Claude
    qp = os.path.join(pasta, "qa_claude.md")
    if os.path.exists(qp):
        q = open(qp, encoding="utf-8").read()
        # vale o ÚLTIMO veredito do arquivo (reconferência depois da correção), sem diferenciar maiúsculas (26/11)
        vs = re.findall(r"VEREDITO[^:\n]*:\s*\**\s*(APROVA|CORRIGE|REPROVA)", q, re.I) or re.findall(r"^#.*?:\s*(APROVA|CORRIGE|REPROVA)\b", q, re.M)
        ver = vs[-1].upper() if vs else ""
        disp = re.search(r"QA-Claude dispensado\s*:\s*(\S.*)", q, re.I)
        if not vs and disp:
            # modo enxuto (28/11): QA-Claude só por gatilho. Dispensa vale se NENHUM gatilho está presente.
            gat = gatilhos_qa(pasta)
            if gat:
                R.falha("qa_claude", "dispensado, mas há gatilho: " + "; ".join(gat) + " -> rodar QA-Claude")
            else:
                R.ok("qa_claude", "dispensado (sem gatilho): " + disp.group(1).strip()[:80])
        elif ver == "APROVA" or ("CORRIGE" in ver and re.search(r"Rodada de corre[cç][aã]o|corrigid|Liberado para a fila", q, re.I)):
            R.ok("qa_claude", ver)
        elif ver == "REPROVA":
            # 30/11 (Lucas): reprova de gosto não trava, publica marcada; regra dura trava
            if re.search(r"REGRA DURA", q, re.I):
                R.falha("qa_claude", "REPROVA por regra dura: " + (re.findall(r"REGRA DURA\s*:?\s*([^\n]{0,90})", q, re.I) or [""])[-1])
            else:
                R.aviso("abaixo_do_qa", "QA-Claude REPROVA (gosto): publica marcado abaixo_do_qa (08 §4)")
        else:
            R.falha("qa_claude", f"veredito não encontrado ou pendente ('{ver}')")

    # QA-Gemini: média das notas X / 10 e termos de erro grave
    gp = os.path.join(pasta, "avaliacao_gemini.md")
    if os.path.exists(gp):
        g = open(gp, encoding="utf-8").read()
        notas = [float(x.replace(",", ".")) for x in re.findall(r"Nota[^:\n]*:?\**\s*\**\s*(\d+(?:[.,]\d+)?)\s*/\s*10", g)]
        if not notas:  # formato "Nota de 0 a 10: 9" (26/11)
            notas = [float(x.replace(",", ".")) for x in re.findall(r"Nota de 0 a 10\**\s*:\s*\**\s*(\d+(?:[.,]\d+)?)", g, re.I)]
        if notas:
            med = sum(notas) / len(notas)
            (R.ok if med >= LIMITES["nota_gemini_min"] else R.aviso)("nota_gemini" if med >= LIMITES["nota_gemini_min"] else "abaixo_do_qa", f"média {med:.1f} ({len(notas)} perfis, mín {LIMITES['nota_gemini_min']})")
        else:
            R.aviso("nota_gemini", "não achei notas no formato 'Nota: X / 10'")
        if re.search(r"erro grave|fato errado|ofensiv", g, re.I) and not re.search(r"sem erro grave|nenhum erro grave|falso positivo", g, re.I):
            R.aviso("gemini_grave", "o Gemini citou erro grave: confirmar no qa_claude.md")

    # foto real: proveniência (22/12: os mesmos bancos do longo e foto de notícia com crédito, pelo kit/licencas.py)
    checa_proveniencia_short(R, pasta)
    return R


def imprime(nome, R, js=False):
    if js:
        print(json.dumps({"pasta": nome, "passou": R.passou, "itens": R.itens}, ensure_ascii=False))
        return
    print(f"== {nome}: {'PODE AGENDAR' if R.passou else 'BLOQUEADO'}")
    for st, k, m in R.itens:
        if st != "OK" or "-v" in sys.argv:
            print(f"  [{st}] {k}: {m}")


def uso():
    print(__doc__.strip())
    sys.exit(2)


if __name__ == "__main__":
    if len(sys.argv) < 2 or "-h" in sys.argv or "--help" in sys.argv:
        uso()
    a = [x for x in sys.argv[1:] if not x.startswith("-")]
    js = "--json" in sys.argv
    pil = None
    if "--pilar" in sys.argv:
        pil = sys.argv[sys.argv.index("--pilar") + 1]
        a = [x for x in a if x != pil]
    if not a:
        uso()
    if "--marca" in sys.argv:
        marca(a[0]); sys.exit(0)
    if "--todas" in sys.argv:
        raiz = a[0]
        ruim = 0
        for d in sorted(os.listdir(raiz)):
            p = os.path.join(raiz, d)
            if re.match(r"\d{4}-\d{2}-\d{2}_[MHC]$", d) and not os.path.exists(os.path.join(p, "agendado.json")):
                R = checa(p); imprime(d, R, js); ruim += not R.passou
        sys.exit(1 if ruim else 0)
    R = checa(a[0], pil)
    imprime(os.path.basename(os.path.normpath(a[0])), R, js)
    sys.exit(0 if R.passou else 1)
