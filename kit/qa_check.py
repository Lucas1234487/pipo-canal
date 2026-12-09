"""Revisao automatica de um episodio. Uso: python3 qa_check.py WORK [pt|en]
Le WORK/qa_scene.json (3D: PIPO_WORK=WORK python3 WORK/ep.py qa; 2D: gravado pelo kit2d/render2d.py junto com os quadros), WORK/layout_<lang>.json (gerado pelo compose)
e o MP4 final. Gera WORK/qa_report_<lang>.md e WORK/qa_sheet_<lang>.jpg (folha de contato para revisao visual).
Sai com codigo 1 se houver reprovacao."""
import json, sys, os, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import legenda as LEG  # noqa: E402  zona dos botões dos Shorts (07/12)

WORK = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else "pt"
MP4 = f"{WORK}/final_{lang}.mp4"
FAIL, WARN = [], []
try:   # formato (09/12): o render2d grava "formato"/"tela" no events.json só no 16:9; sem eles é o vertical de sempre
    _ev = json.load(open(f"{WORK}/events.json"))
except (OSError, ValueError):
    _ev = {}
FORMATO = _ev.get("formato", "9:16"); TELA = tuple(_ev.get("tela", (1080, 1920)))
H16 = FORMATO == "16:9"


def inter(a, b):
    ix = max(0, min(a[2], b[2]) - max(a[0], b[0])); iy = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    return ix * iy


def runs(items):
    """agrupa ocorrencias por (tipo, alvo) em faixas de quadros"""
    g = {}
    if isinstance(items, dict):  # QA por mundo (ep com varias cenas): {"A": [...], "B": [...]}
        items = [it for v in items.values() for it in v]
    for it in items:
        g.setdefault((it["tipo"], it["alvo"]), []).append(it["frame"])
    out = []
    for (tp, al), frs in g.items():
        frs.sort()
        out.append((tp, al, frs[0], frs[-1], len(frs)))
    return out


# 1) cena 3D
scene = json.load(open(f"{WORK}/qa_scene.json")) if os.path.exists(f"{WORK}/qa_scene.json") else None
if scene is None:
    FAIL.append("qa_scene.json ausente: rode `ep.py qa` (3D) ou `kit2d/render2d.py WORK` (2D) antes")
else:
    if scene.get("motor") == "kit2d" and "rosto_pixel" not in scene:
        WARN.append("checagem de rosto coberto por pixel ausente no qa_scene.json (render antigo): rode kit2d/render2d.py de novo")
    for it in scene["issues"] if isinstance(scene["issues"], list) else []:   # rosto coberto (02/12): 30% ou mais reprova; mensagem pronta
        if it["tipo"] == "rosto_coberto":   # 03/12: reprova a partir de 30% do rosto; de 15% a 30% é aviso
            (FAIL if it.get("grave", True) else WARN).append(it.get("msg") or f"rosto_coberto: {it['alvo']}")
    for tp, al, a, b, n in runs(scene["issues"]):
        if tp == "rosto_coberto":
            continue
        msg = f"{tp}: {al} (quadros {a}-{b}, {n} amostras)"
        if tp in ("objetos_atravessando",) or (tp == "imagens_sobrepostas" and n >= 3) or tp.startswith("texto3d_na_faixa") and n >= 2 \
                or (tp == "texto_na_faixa_legenda" and n >= 2) or (tp == "fora_zona_segura" and n >= 3):   # 2D (kit2d)
            FAIL.append(msg)
        else:
            WARN.append(msg)

# 2) camada 2D (legendas e pilulas)
lay = json.load(open(f"{WORK}/layout_{lang}.json")) if os.path.exists(f"{WORK}/layout_{lang}.json") else {}
if not lay:
    FAIL.append(f"layout_{lang}.json ausente: rode o compose antes")
bad_overlap, bad_safe, bad_multi, bad_3d = [], [], [], []
bad_pipo_leg, bad_pipo_borda = [], []
bad_rosto_leg, bad_botoes = [], []   # 07/12 (legenda por trecho): a caixa REAL da legenda (layout do compose) contra rostos e botões
boxes3d = scene.get("boxes", {}) if scene else {}  # ep multi-cena: o foco fora da faixa de legenda vem em scene["foco"]
for fr, L in lay.items():
    cap = L.get("legenda"); pills = L.get("pilulas", [])
    if len(pills) > 1:
        bad_multi.append(int(fr))
    for p in pills:
        if cap and inter(cap, p) > 0:
            bad_overlap.append(int(fr))
    for bx in ([cap] + pills) if not H16 else pills:   # 16:9: a legenda mora na faixa 0,80-0,93 (não é "zona segura de texto"); só as pílulas
        if bx and (bx[0] < 0.05 or bx[2] > 0.95 or bx[1] < (0.05 if H16 else 0.10) or bx[3] > (0.78 if H16 else 0.80)):
            bad_safe.append(int(fr))
    if H16 and cap and (cap[1] < 0.78 or cap[3] > 0.95 or cap[0] < 0.10 or cap[2] > 0.90):
        bad_safe.append(int(fr))
    # legenda na coluna de botões dos Shorts (curtir/comentar/compartilhar): o compose desloca o bloco; se cair lá, reprova
    if cap and not H16 and cap[3] > LEG.BOTOES_Y and cap[2] > LEG.BOTOES_X:
        bad_botoes.append(int(fr))
    # legenda em cima do rosto da Pipo (pega o quadro QA mais proximo)
    if cap and boxes3d:
        k = min(boxes3d, key=lambda q: abs(int(q) - int(fr)))
        for name, b in boxes3d[k].items():
            if name.startswith("rosto_") and b:   # rosto de gente (render2d grava a caixa esticada: os 55% de cima = rosto)
                face = [b[0], b[1], b[2], b[1] + (b[3] - b[1]) * 0.55]
                fa = (face[2] - face[0]) * (face[3] - face[1])
                if fa > 0 and inter(cap, face) / fa > 0.3:
                    bad_rosto_leg.append(int(fr))
            if name.startswith("pipo") and b:
                face = [b[0], b[1], b[2], b[1] + (b[3] - b[1]) * 0.55]   # metade de cima = rosto
                fa = (face[2] - face[0]) * (face[3] - face[1])
                if fa > 0 and inter(cap, face) / fa > 0.3:
                    bad_3d.append(int(fr))
                ba = (b[2] - b[0]) * (b[3] - b[1])   # QA-Claude 2x (ep015 borda, ep016 legenda): corpo da Pipo sob a legenda
                if ba > 0 and inter(cap, b) / ba > 0.35:
                    bad_pipo_leg.append(int(fr))
# Pipo cortada na borda do quadro (QA-Claude ep015 28/11)
for k, bx in boxes3d.items():
    for name, b in bx.items():
        if name.startswith("pipo") and b and (b[0] < -0.02 or b[2] > 1.02):
            bad_pipo_borda.append(int(k))
# Pipo encostando em texto/botao da cena (QA-Claude 2x em 29/11: ep018 barra/botoes, ep019 botoes finais)
bad_pipo_txt, forte_pipo_txt = [], []
for k, bx in boxes3d.items():
    for name, b in bx.items():
        if name.startswith("pipo") and not name.startswith("pipo_") and b:
            ba = (b[2] - b[0]) * (b[3] - b[1])
            if ba <= 0:
                continue
            m = max([inter(b, tb) / ba for t, tb in bx.items() if t.startswith("texto_") and tb] or [0])
            if m > 0.10:
                bad_pipo_txt.append(int(k))
            if m > 0.20:
                forte_pipo_txt.append(int(k))
bad_pipo_txt, forte_pipo_txt = sorted(set(bad_pipo_txt)), sorted(set(forte_pipo_txt))
if len(forte_pipo_txt) > 15:   # mais de ~0,5 s com mais de 20% do corpo sobre texto/botao
    FAIL.append(f"Pipo em cima de texto/botao da cena (>20% do corpo): {len(forte_pipo_txt)} quadros (ex.: {forte_pipo_txt[:6]})")
elif len(bad_pipo_txt) > 2:
    WARN.append(f"Pipo encostando em texto/botao da cena (>10% do corpo): {len(bad_pipo_txt)} quadros (ex.: {bad_pipo_txt[:6]})")
for lst, msg, hard in ((bad_overlap, "legenda sobreposta a pilula de texto", True), (bad_multi, "duas pilulas ao mesmo tempo", True),
                       (bad_safe, "texto fora da zona segura", True), (bad_3d, "legenda cobrindo o rosto da Pipo", False),
                       (sorted(set(bad_pipo_leg)), "legenda cobrindo o corpo da Pipo (>35%)", True), (sorted(set(bad_pipo_borda)), "Pipo cortada na borda do quadro", True),
                       (sorted(set(bad_rosto_leg)), "legenda cobrindo o rosto de uma pessoa (>30%): mude a legenda do trecho na decupagem", True),
                       (sorted(set(bad_botoes)), "legenda na coluna de botões dos Shorts", True)):
    if lst:
        lst.sort()
        (FAIL if hard and len(lst) > 2 else WARN).append(f"{msg}: {len(lst)} quadros (ex.: {lst[:6]})")

# 3) arquivo final
if os.path.exists(MP4):
    pr = subprocess.run(["ffprobe", "-v", "0", "-show_entries", "stream=codec_type,width,height", "-show_entries", "format=duration", "-of", "json", MP4], capture_output=True, text=True)
    info = json.loads(pr.stdout)
    vs = [s for s in info["streams"] if s["codec_type"] == "video"]
    if not vs or (vs[0]["width"], vs[0]["height"]) != TELA:
        FAIL.append(f"resolucao diferente de {TELA[0]}x{TELA[1]}")
    if not any(s["codec_type"] == "audio" for s in info["streams"]):
        FAIL.append("sem audio")
    dur = float(info["format"]["duration"])
    lu = subprocess.run(["ffmpeg", "-i", MP4, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = [l for l in lu.splitlines() if l.strip().startswith("I:")]
    if I:
        v = float(I[-1].split()[1])
        if not -16.5 <= v <= -12.5:
            WARN.append(f"loudness {v} LUFS (alvo -14)")
    bl = subprocess.run(["ffmpeg", "-i", MP4, "-vf", "blackdetect=d=0.3:pix_th=0.08", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    if "black_start" in bl:
        FAIL.append("trecho preto detectado")
    # folha de contato: 1 quadro a cada 1,5 s
    passo = max(1.5, dur / 100)      # longo (10 min): no máximo ~100 miniaturas
    tw, th = (216, 384) if not H16 else (384, 216)
    n = max(1, int(dur / passo))
    thumbs = []
    for i in range(n):
        t = 0.2 + i * passo
        out = f"/tmp/qa_{i}.jpg"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", MP4, "-frames:v", "1", "-vf", f"scale={tw}:{th}", out])
        if os.path.exists(out):
            im = Image.open(out); ImageDraw.Draw(im).text((6, 6), f"{t:.1f}s", fill=(255, 255, 0)); thumbs.append(im)
    cols = 8 if not H16 else 5
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (0, 0, 0))
    for i, im in enumerate(thumbs):
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
    sheet.save(f"{WORK}/qa_sheet_{lang}.jpg", quality=85)
else:
    FAIL.append(f"{MP4} nao existe")

rep = [f"# Revisao automatica ({lang})", "", "RESULTADO: " + ("REPROVADO" if FAIL else "APROVADO na parte automatica"), ""]
rep += ["## Reprovacoes"] + [f"- {x}" for x in FAIL] + ["", "## Alertas"] + [f"- {x}" for x in WARN]
rep += ["", f"Folha de contato para a revisao visual: {WORK}/qa_sheet_{lang}.jpg"]
open(f"{WORK}/qa_report_{lang}.md", "w").write("\n".join(rep))
print("\n".join(rep))
sys.exit(1 if FAIL else 0)
