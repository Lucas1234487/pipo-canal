"""Render do longo 2026-12-25_LA. Uso: render.py stills <cena|cena:t> ... | render.py full [parte...] | render.py som"""
import sys, subprocess, gc; import cenas2; from cenas2 import *; from falas import F as FALAS, C as CAPS
T = json.load(open(HERE + "/timing.json")); L = T["lines"]; NF = len(FALAS); B = [0.0] + [L[i]["start"] - .12 for i in range(1, NF)] + [math.ceil(T["total"] * FPS) / FPS]; B = [round(b * FPS) / FPS for b in B]; N = round(B[-1] * FPS); NOME = [x[1] for x in FALAS]; CAP = [x[0] for x in FALAS]; BASE = json.load(open(HERE + "/ritmo_base.json")); RIT = [BASE[n][0] / L[i]["dur"] if n in BASE else 1. for i, n in enumerate(NOME)]
TR = cenas2.TR; FIM = [B[k + 1] - (TR if k + 1 < NF and CAP[k + 1] != CAP[k] else 0) for k in range(NF)]; DUR = [(FIM[k] - B[k]) * RIT[k] for k in range(NF)]      # o relógio da cena acelera junto com a voz
_q = NOME.index("quiz1"); _w = {w[0].strip(",.").lower(): w[1] for w in L[_q]["words"]}; cenas2.QZ[:] = [(_w[k] - B[_q]) * RIT[_q] for k in ("a", "b", "c")]; cenas2.QZF = (L[_q]["start"] + L[_q]["dur"] - B[_q]) * RIT[_q]
SECO = {"arte_luz", "relampago", "placar2", "arte_helio", "nero1", "quiz2", "kirlian", "moeda5", "tremor", "hero2", "colosso2", "barco2", "barco3"}; XF = 9; CON = {"hero2"}
def bruto(k, t): return getattr(cenas2, NOME[k])(t * RIT[k], DUR[k])
# ---------- textos
CH = []
for l in L:
    cur = []; ws = l["words"]; tk = l["text"].split()
    if len(ws) == len(tk) + 1:                                         # Heiligenschein é falado em duas palavras
        j = next((j for j, w in enumerate(ws) if w[0].lower().startswith("rái")), None); ws = ws if j is None else ws[:j] + [[ws[j][0], ws[j][1], ws[j + 1][1] + ws[j + 1][2] - ws[j][1]]] + ws[j + 2:]
    ws = [(tk[i] if len(tk) == len(ws) else w[0], w[1], w[2]) for i, w in enumerate(ws)]
    for i, w in enumerate(ws):
        cur.append(w); s = " ".join(x[0] for x in cur); nx = ws[i + 1][0] if i + 1 < len(ws) else ""
        if i + 1 == len(ws) or w[0][-1] in ".?!:" or len(s) + len(nx) + 1 > 46 or (w[0][-1] == "," and len(s) > 24): CH.append(cur); cur = []
CH = [(c[0][1], min(c[-1][1] + c[-1][2] + .3, CH[i + 1][0][1] if i + 1 < len(CH) else 1e9), c) for i, c in enumerate(CH)]
@functools.lru_cache(40)
def _leg(ci, act):
    ws = [w[0] for w in CH[ci][2]]; ft = ImageFont.truetype(ARCH6, 47); sp = ft.getlength(" ") + 2; tot = sum(ft.getlength(w) for w in ws) + sp * (len(ws) - 1); im = Image.new("L", (int(tot) + 80, 130), 0); hi = Image.new("L", im.size, 0); st = Image.new("L", im.size, 0); x = 40
    for j, w in enumerate(ws): ImageDraw.Draw(hi if j == act else im).text((x, 65), w, font=ft, fill=255, anchor="lm"); ImageDraw.Draw(st).text((x, 65), w, font=ft, fill=255, anchor="lm", stroke_width=3); x += ft.getlength(w) + sp
    A, Hi, S = [np.asarray(q, np.float32) / 255 for q in (im, hi, st)]; S = np.clip(cv2.GaussianBlur(S, (0, 0), 7) * 1.5 + S * .55, 0, .92); a = np.maximum(A, Hi); o = np.zeros(a.shape + (4,), np.float32); o[..., :3] = rgb(A, (.97, .95, .90)) + rgb(Hi, (1, .80, .40)); o[..., 3] = a + S * (1 - a); return o
SEM = {"celular", "placar1", "placar2", "arte_aura", "desvio", "praca2"}; POS = {"quadrado1": (110, 830), "nome": (110, 420), "colosso2": (110, 175), "brisa": (960, 700)}
def bloco(f, k, t):
    _, nome, _, _, tl, sub, _ = FALAS[k]
    if not tl or nome in SEM: return f
    d = FIM[k] - B[k]; t0 = .35; a = ss(t, t0, t0 + .35) * (1 - ss(t, d - .45, d - .15))
    if a <= 0: return f
    x, y = POS.get(nome, (110, 175)); dx = -26 * (1 - eio((t - t0) / .6))
    if nome == "brisa": return put_text(f, sub, PLAY_I, 60, x, y, ss(t, 2.6, 3.) * a, col=(225, 235, 255))
    if nome == "const2": return put_text(f, sub, PLAY_I, 48, 110, 200, a, "lm", col=(255, 224, 170))
    if tl == "O COLOSSO DE RODES": tl, sub = "O COLOSSO", "de Rodes"
    tam = 88 if len(tl) < 16 else 54; w = text(tl, BLACK, tam).shape[1]; q = np.exp(-(np.maximum(0, np.abs(qx - x - w / 2 + 40) - w / 2 + 60) / 130)**2 - ((qy - y - 22) / 120)**2) * .46 * a; f *= 1 - up(q)[..., None]
    put_text(f, tl, BLACK, tam, x + dx, y, a, "lm", col=BR)
    if sub: put_text(f, sub, PLAY_I, 46, x + dx + 3, y + tam * .5 + 40, ss(t, t0 + .25, t0 + .6) * a, "lm", col=AM)
    return f
GR = {"arte_luz", "arte_halo"}
def quadro(i, textos=True):
    t = i / FPS; k = max(j for j in range(NF) if B[j] <= t + 1e-6)
    if t >= FIM[k] - 1e-6 and k + 1 < NF: c = CAP[k + 1]; return out8(film(bloom(transicao(t - FIM[k], c, CAPS[c]), .80, .38, 20), i, .016, .26, (.004, .005, .008)))
    f = bruto(k, t - B[k]); n = NOME[k]; d_ = DUR[k]; cr = n == "arte_luz" or (n in cenas2.FLASH and cenas2.flash(n, (t - B[k]) * RIT[k], d_))
    if k and n not in SECO and CAP[k] == CAP[k - 1] and t - B[k] < XF / FPS: a = ((t - B[k]) * FPS + 1) / (XF + 1); a = a * a * (3 - 2 * a); f = f * a + bruto(k - 1, t - B[k - 1]) * (1 - a)
    f = film(bloom(f, .80, .38, 20), i, .010, .06, (0, 0, 0)) if cr else film(bloom(f, .80, .38, 20), i, .018, .30, (.006, .007, .012))
    if n in SECO - CON and t - B[k] < .1: f = f + (.1 - t + B[k]) * 1.1
    if k and CAP[k] != CAP[k - 1]: f = f * ss(t - B[k], 0, .28)
    if k + 1 < NF and CAP[k + 1] != CAP[k]: f = f * (1 - ss(t, FIM[k] - .25, FIM[k] - .02))
    if t < .5: f = f * ss(t, 0, .5)
    if t > B[-1] - .5: f = f * (1 - ss(t, B[-1] - .5, B[-1]))
    if textos:
        bloco(f, k, t - B[k])
        for ci, (a, b, ws) in enumerate(CH):
            if a <= t < b and not (n == "arte_luz" or cr): act = max([j for j, w in enumerate(ws) if w[1] <= t] or [0]); s = _leg(ci, act); paste(f, s, W / 2 - s.shape[1] / 2, 1002 - 65, min(1, (t - a) / .1 + .4)); break
    return out8(f)
def parte(p):
    a, b = p; out = f"/tmp/la/seg/p{a:05d}.mp4"
    if os.path.exists(out): return out
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-maxrate", "2600k", "-bufsize", "5200k", "-pix_fmt", "yuv420p", "-threads", "1", "-g", "60", out + ".t.mp4"], stdin=subprocess.PIPE)
    for i in range(a, b): e.stdin.write(quadro(i).tobytes())
    e.stdin.close(); assert e.wait() == 0; os.replace(out + ".t.mp4", out); gc.collect(); print(a, b, flush=True); return out
PARTES = [(a, min(N, a + 180)) for a in range(0, N, 180)]
if __name__ == "__main__":
    if sys.argv[1] == "stills":
        ims = []
        for s in sys.argv[2:]:
            n, *q = s.split(":"); k = NOME.index(n)
            for u in (q[0].split(",") if q else (".45", ".9")): i = min(N - 1, int((B[k] + float(u) * (FIM[k] - B[k]) if float(u) <= 1 else FIM[k] + (float(u) - 1) * TR) * FPS) if 1 else 0) if float(u) <= 1 else int((FIM[k] + (float(u) - 1) * TR) * FPS); im = cv2.resize(quadro(i), (640, 360), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{n} {u}", (6, 14), 0, .42, (255, 255, 0), 1); ims.append(im)
        ims += [ims[0] * 0] * (-len(ims) % 4); cv2.imwrite("/tmp/la/st.jpg", np.vstack([np.hstack(ims[k:k + 4]) for k in range(0, len(ims), 4)])[..., ::-1], [1, 86])
    elif sys.argv[1] == "seg": parte(PARTES[int(sys.argv[2])])
    elif sys.argv[1] == "full":
        from multiprocessing import Pool; os.makedirs("/tmp/la/seg", exist_ok=True)
        with Pool(2, maxtasksperchild=6) as p: p.map(parte, PARTES, chunksize=1)
        open("/tmp/la/seg/l.txt", "w").write("".join(f"file 'p{a:05d}.mp4'\n" for a, _ in PARTES)); subprocess.run("cd /tmp/la/seg && ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy ../video.mp4", shell=True, check=True); print("OK", N)
