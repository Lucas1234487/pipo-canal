"""Monta o MP4 final: quadros 3D (WORK/frames) + legenda karaoke + pilulas de texto + narracao + trilha + efeitos.
Uso: python3 compose.py WORK [lang] [saida.mp4]
Precisa de WORK/timing[_lang].json, WORK/events.json e quadros WORK/frames/fNNNN.png.
Som (22/11/2026): events sfx/music aceitam 'assets/sfx/...' (CC0, ver assets/LICENCAS.md) em qualquer formato,
e recortes [arquivo, inicio_s, dur_s, fade_s]. 'shot_whoosh': arquivo ou null. Os .wav de kit/sfx/ (procedurais) foram reprovados pelo Lucas.
Pilulas por idioma: events["pills"] (idioma mestre) e events["pills_<lang>"] (secundario), se existir; o texto da pilula
pode ser {"en": ..., "pt": ...} (kit/idioma.py). Pilula: [a, b, texto, bg, fg] ou [a, b, texto, bg, fg, sub] ou
{"a", "b", "texto", "bg", "fg", "sub"}; "sub" = unidade convertida (ex.: "9 m" ao lado de "30 FT"), menor e apagada.

Virada para o ingles (07/12): RENDER DUPLO. O mestre e o idioma do timing.json ("lang"; sem o campo = PT, videos antigos).
  python3 kit/compose.py WORK                 -> final_<mestre>.mp4 (EN desde 08/12; vira o upload.mp4 do YouTube)
  python3 kit/compose.py WORK pt              -> final_pt.mp4 com timing_pt.json + aud_pt/ (do kit/faixa_pt.py), pills_pt
                                                 e os quadros de WORK/frames_pt/ quando existem (cenas com texto desenhado,
                                                 PIPO_LANG=pt kit2d/render2d.py WORK --lang); o resto vem de WORK/frames/.
  Legenda (07/12, kit/legenda.py): 60 px, posição por trecho e cores por vídeo lidas do WORK/decupagem.json; sem ela, "baixo" (y 0,76).
  Depois: upload.mp4 (EN, YouTube) e upload_pt.mp4 (PT, Instagram/Facebook), os dois em 720x1280 ate 3,8 MB.
"""
import json, subprocess, wave, sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_estilo as AE
import som_pipo as SP
import idioma
import legenda as LEG
from PIL import Image, ImageDraw, ImageFont

KIT = os.path.dirname(os.path.abspath(__file__))
WORK = sys.argv[1]
MESTRE = json.load(open(f"{WORK}/timing.json", encoding="utf-8")).get("lang") or "pt"   # sem "lang" = video antigo, PT
LANG = (sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else MESTRE).lower()
lang = "" if LANG == MESTRE else LANG
suf = "_" + lang if lang else ""
OUT = sys.argv[3] if len(sys.argv) > 3 else f"{WORK}/final_{LANG}.mp4"
FPS = 30
T = json.load(open(f"{WORK}/timing{suf}.json", encoding="utf-8"))
FRAMES_LANG = f"{WORK}/frames_{lang}" if lang and os.path.isdir(f"{WORK}/frames_{lang}") else None
E = json.load(open(f"{WORK}/events.json"))
N = E["N"]
# Formato (09/12): o render2d grava "formato" e "tela" no events.json só no 16:9; sem eles tudo é 1080x1920 como sempre.
FORMATO = E.get("formato", "9:16")
OW, OH = E.get("tela", [1080, 1920])
if FORMATO == "16:9":   # zonas do motor_16x9.md: legenda y 0,80-0,93 (centro 0,865), fonte 64, largura máx 0,70; pílula em y 0,10
    TAM, LARG, YF16, PIL_Y = 64, 0.70, 0.865, 0.10
else:
    TAM, LARG, YF16, PIL_Y = LEG.TAM, LEG.LARG_MAX, None, 0.155
FONT = KIT + "/Fredoka-700.ttf"
fcap = ImageFont.truetype(FONT, TAM)   # 60 px desde 07/12 (era 84; o Lucas achou grande demais)
DARK = (26, 8, 36)
YEL = (255, 214, 30)
# Legenda dinâmica (07/12, kit/legenda.py): posição POR TRECHO e cores POR VÍDEO vêm do WORK/decupagem.json (sem ele: "baixo",
# y 0,76, amarelo/branco/escuro). A versão PT usa a mesma posição pelo tempo: os tempos PT são alinhados às janelas do mestre.
DECUP = LEG.carrega(WORK)
CORES = LEG.cores(DECUP)   # bloco legenda_cores inválido ou sem contraste: ValueError (corrija a decupagem)
f2t = lambda fr: (fr - 1) / FPS

words = []
for l in T["lines"]:
    toks = l["text"].replace("...", "…").split()
    for i, (w, s, du) in enumerate(l["words"]):
        disp = toks[i] if i < len(toks) and len(toks) == len(l["words"]) else w
        words.append(dict(w=disp, s=s, e=s + du, end_line=(i == len(l["words"]) - 1)))
chunks, cur = [], []
_larg = lambda ws: sum(fcap.getlength(w["w"].upper()) + 4 * len(w["w"]) * TAM / 84 for w in ws) + 20 * (len(ws) - 1)
for w in words:
    if cur and _larg(cur + [w]) > OW * LARG:   # bloco largo demais: quebra em vez de encolher a legenda
        chunks.append(cur); cur = []
    cur.append(w)
    if len(cur) == 3 or w["w"][-1] in ".,!?:…" or w["end_line"]:
        chunks.append(cur); cur = []
if cur:
    chunks.append(cur)
for i, c in enumerate(chunks):
    nxt = chunks[i + 1][0]["s"] if i + 1 < len(chunks) else c[-1]["e"] + 0.4
    c[0]["cs"], c[0]["ce"] = c[0]["s"], min(nxt, c[-1]["e"] + 0.45)


def clean(t):
    t = t.upper()
    return t if t.endswith("…") or t.endswith("?") or t.endswith("!") else t.rstrip(".,:;")


LAYOUT = {}


def draw_caption(img, t, fr=None):
    c = next((ch for ch in chunks if ch[0]["cs"] <= t < ch[0]["ce"]), None)
    if not c:
        return
    d = ImageDraw.Draw(img)
    toks = [clean(w["w"]) for w in c]
    active = max([i for i, w in enumerate(c) if w["s"] <= t] or [0])
    sp = 20
    TR = 4 * TAM / 84   # tracking: o "I" fino colava no T e no V ("TIVESSE" saia "TVESSE", ep019)
    tl = lambda x, f: sum(f.getlength(ch) + TR * f.size / TAM for ch in x) - TR * f.size / TAM
    widths = [tl(x, fcap) for x in toks]
    total = sum(widths) + sp * (len(toks) - 1)
    font = fcap
    if total > OW * LARG:   # encolhe se nao couber na zona segura
        k = OW * LARG / total
        font = ImageFont.truetype(FONT, int(TAM * k)); widths = [w * k for w in widths]; total *= k; sp *= k
    if YF16 is not None:               # 16:9: faixa fixa embaixo, centrada (a pílula fica em cima, sem colisão)
        yf = YF16; cx = OW * 0.5
    else:
        yf = LEG.y_em(DECUP, c[0]["cs"])   # posição do trecho em que o BLOCO começa (o bloco não pula no meio)
        if yf - LEG.MEIA < LEG.PILULA_FIM and any(a <= t < b for a, b, *_ in pills):
            yf = LEG.TOPO                   # pílula no ar: a legenda desce para logo abaixo dela
        cx = OW * LEG.x_centro(yf)
    x = cx - total / 2
    y = int(OH * yf)
    ST = LEG.CONTORNO
    letras = []
    for i, tk in enumerate(toks):
        xx = x
        for ch in tk:
            letras.append((xx, ch, CORES["ativa"] if i == active else CORES["base"]))
            xx += font.getlength(ch) + TR * font.size / TAM
        x += widths[i] + sp
    for xx, ch, _ in letras:      # todo o contorno antes do preenchimento (o contorno da letra seguinte riscava a anterior)
        d.text((xx, y), ch, font=font, fill=CORES["contorno"], stroke_width=ST, stroke_fill=CORES["contorno"], anchor="lm")
    for xx, ch, cor in letras:
        d.text((xx, y), ch, font=font, fill=cor, anchor="lm")
    if fr is not None:
        hh = font.size * 0.75 + ST
        LAYOUT.setdefault(fr, {})["legenda"] = [(cx - total / 2 - ST) / OW, (y - hh) / OH, (cx + total / 2 + ST) / OW, (y + hh) / OH]


def _pilula(p):
    if isinstance(p, dict):
        return p["a"], p["b"], p.get("texto") or p.get("text", ""), p.get("bg", YEL), p.get("fg", DARK), p.get("sub")
    p = list(p) + [None] * (6 - len(p))
    return tuple(p[:6])


pills = [_pilula(p) for p in idioma.resolve_textos(E.get("pills_" + lang, E.get("pills", [])) if lang else E.get("pills", []),
                                                    LANG, idioma.carregar_textos(WORK))]


def draw_pill(img, t, fr=None):
    for a, b, txt, bg, fg, sub in pills:
        if a <= t < b:
            sc = min(1.0, 0.7 + (t - a) * 3)
            fnt = ImageFont.truetype(FONT, int(58 * sc))
            d = ImageDraw.Draw(img)
            w = d.textlength(txt, font=fnt)
            fsub = ImageFont.truetype(FONT, int(34 * sc)) if sub else None
            ws = d.textlength(sub, font=fsub) + 16 * sc if sub else 0   # unidade convertida: menor, ao lado, apagada
            h = int(92 * sc)
            cx, cy = OW // 2, int(OH * PIL_Y)
            box = (cx - (w + ws) / 2 - 36 * sc, cy - h / 2, cx + (w + ws) / 2 + 36 * sc, cy + h / 2)
            d.rounded_rectangle((box[0] + 7, box[1] + 9, box[2] + 7, box[3] + 9), radius=h // 2, fill=DARK)
            d.rounded_rectangle(box, radius=h // 2, fill=tuple(bg), outline=DARK, width=6)
            d.text((cx - ws / 2, cy + 2), txt, font=fnt, fill=tuple(fg), anchor="mm")
            if sub:
                apagada = tuple(int(0.45 * c + 0.55 * b) for c, b in zip(tuple(fg)[:3], tuple(bg)[:3]))
                d.text((cx - ws / 2 + w / 2 + 16 * sc, cy + 6), sub, font=fsub, fill=apagada, anchor="lm")
            if fr is not None:
                LAYOUT.setdefault(fr, {}).setdefault("pilulas", []).append([box[0] / OW, box[1] / OH, (box[2] + 7) / OW, (box[3] + 9) / OH])


# ---------- audio
SR = 48000
TT = N / FPS
out = np.zeros(int(TT * SR) + SR)


REPO = os.path.dirname(KIT)


SFX = KIT + "/sfx/"


def resolve(name):
    """'assets/...' = relativo ao repositorio; caminho absoluto = como esta; senao = kit/sfx/ (procedural antigo)."""
    if os.path.isabs(name) or name.startswith("procedural:"):
        return name
    if name.startswith("assets/"):
        return os.path.join(REPO, name)
    return SFX + name


def rd(p):
    """Le qualquer audio (wav 16/24/32 bit, ogg, mp3, flac) como mono float no SR do projeto, via ffmpeg. 'procedural:<nome>' = kit/sfx_procedural.py."""
    if p.startswith("procedural:"):
        return AE.procedural(p)
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True)
    if r.returncode != 0 or not r.stdout:
        raise RuntimeError("audio ilegivel: %s %s" % (p, r.stderr[-200:]))
    return np.frombuffer(r.stdout, np.int16).astype(float) / 32768


def rd_cut(spec):
    """spec = nome | [nome, inicio_s, dur_s, fade_s]: recorta um trecho de um arquivo longo (ex.: rugido dentro de um pacote)."""
    if isinstance(spec, str):
        return rd(resolve(spec))
    name, a, d = spec[0], spec[1], spec[2]
    fd = spec[3] if len(spec) > 3 else 0.05
    x = rd(resolve(name))[int(a * SR):int((a + d) * SR)].copy()
    n = max(1, int(fd * SR))
    if len(x) > 2 * n:
        x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x


def add(a, t, g=1.0):
    s = max(0, int(t * SR)); e = min(len(out), s + len(a))
    out[s:e] += a[:e - s] * g


voice = np.zeros_like(out)
for l in T["lines"]:
    a = rd(f"{T['aud']}/l{l['i']}.wav")
    a = a / (np.abs(a).max() + 1e-9) * 0.8
    s = int(l["start"] * SR)
    voice[s:s + len(a)] += a[:len(voice) - s]
mus = rd_cut(E.get("music", "procedural:ambiente_leve"))   # sem "music": ambiente leve (sem bateria) em vez de nada
_em = {}
if os.path.exists(f"{WORK}/meta.json"):
    _em = (json.load(open(f"{WORK}/meta.json", encoding="utf-8")).get("e_musica") or {})
if lang and _em.get("ig") == "em_alta":   # E-MUSICA (11/12): IG/FB recebe o áudio em alta no app; a versão PT sai sem cama
    out += voice
else:
    out += AE.cama(mus, voice, len(out), E) + voice   # events["music_ambiente"]: -28 dB sob a voz, -22 dB sem voz; musica_gain/offset/gaps como antes
pop_t = f2t(E["f_pop"]) if E.get("f_pop") else -9
SW = E.get("shot_whoosh", "whoosh.wav")      # null = sem whoosh automatico nos cortes
if SW:
    sw = rd_cut(SW)
    for fr in E["shots"][1:]:
        if abs(f2t(fr) - pop_t) > 0.2:
            add(sw, f2t(fr) - 0.12, E.get("shot_whoosh_gain", 0.25))
for name, t, g in E.get("sfx", []):
    add(rd_cut(name), t, g)
_sp = SP.momentos(E, FORMATO)   # R80 (19/12): "tum, pim" da Pipo no 1º segundo de todo short e quando ela aparece no fundo
if _sp:
    _a = rd(SP.ASSET)
    for _t in _sp:
        add(_a, _t, SP.GANHO)
json.dump({"em": _sp, "asset": "assets/som/pipo_tum_pim.wav", "formato": FORMATO}, open(f"{WORK}/som_pipo.json", "w"))
out = out[:int(TT * SR)]
out = out / (np.abs(out).max() + 1e-9) * 0.9
mixp = f"{WORK}/mix{suf}.wav"
w = wave.open(mixp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((out * 32767).astype(np.int16).tobytes()); w.close()

# ---------- video (blocos em paralelo + concatenacao sem reencode)
J = int(os.environ.get("PIPO_JOBS", str(max(1, os.cpu_count() or 1))))
size = (N + J - 1) // J
ranges = [(1 + i * size, min(N, (i + 1) * size)) for i in range(J) if 1 + i * size <= N]
PARTES = "--partes" in sys.argv   # longo (09/12): um bloco por CAPÍTULO (WORK/capitulos.json), guardado como parte_capNN.mp4; áudio = uma mixagem só
if PARTES:
    caps = json.load(open(f"{WORK}/capitulos.json", encoding="utf-8"))
    caps = caps["capitulos"] if isinstance(caps, dict) else caps
    ini = [max(1, int(round(float(c["inicio"]) * FPS)) + 1) for c in caps]
    ranges = [(a, (ini[i + 1] - 1) if i + 1 < len(ini) else N) for i, a in enumerate(ini)]
    ranges = [(a, b) for a, b in ranges if a <= b]


def encode_chunk(rg):
    a, b = rg
    part = f"{WORK}/part{suf}_{a:04d}.mp4" if not PARTES else f"{WORK}/parte{suf}_cap{[x[0] for x in ranges].index(a):02d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-threads", "1", part], stdin=subprocess.PIPE)
    lay = {}
    for fr in range(a, b + 1):
        fp = f"{FRAMES_LANG}/f{fr:04d}.png" if FRAMES_LANG and os.path.exists(f"{FRAMES_LANG}/f{fr:04d}.png") else f"{WORK}/frames/f{fr:04d}.png"
        im = Image.open(fp).convert("RGB").resize((OW, OH), Image.LANCZOS)
        t = f2t(fr)
        LAYOUT.clear()
        draw_pill(im, t, fr)
        draw_caption(im, t, fr)
        lay.update(LAYOUT)
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError("ffmpeg falhou no bloco %s" % (rg,))
    return part, {str(k): v for k, v in lay.items()}


if J <= 1 or len(ranges) <= 1:   # 11/12: sem Pool com 1 job (no Windows o Pool sem __main__ reexecuta o script e trava)
    res = [encode_chunk(rg) for rg in ranges]
else:
    from multiprocessing import Pool
    with Pool(min(J, len(ranges))) as pool:
        res = pool.map(encode_chunk, ranges)
layout = {}
lst = f"{WORK}/parts{suf}.txt"
with open(lst, "w") as fh:
    for part, lay in res:
        fh.write(f"file '{os.path.basename(part)}'\n")
        layout.update(lay)
json.dump(layout, open(f"{WORK}/layout_{LANG}.json", "w"))
vid = f"{WORK}/video{suf}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
tmp = OUT + ".tmp.mp4"
r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", mixp, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", tmp])
if r.returncode == 0:
    os.replace(tmp, OUT)
    if not PARTES:      # com --partes os parte_capNN.mp4 ficam (retomada e corte por capítulo)
        for part, _ in res:
            os.remove(part)
    print("OK", OUT)
else:
    raise SystemExit("ffmpeg falhou na mixagem final")
