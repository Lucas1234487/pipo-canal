"""Base das cenas do longo 2026-12-30_LD. FMT=h (1920x1080) ou v (1080x1920). Uso: FMT=v python3 base.py cena folha saida.jpg t t t | video saida.mkv [q0 q1]"""
import math, os, random, subprocess, sys
import cairo, cv2, numpy as np
from PIL import Image, ImageDraw
AQ = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.abspath(AQ + "/../../.."); sys.path[:0] = [AQ, RAIZ + "/testes/estilo_estampa"]
import estampa as E
from estampa import cl, sm, sma, saida, mola, curva, tinge, fundo_px, acaba, fonte, ruido, PIPO
FMT = os.environ.get("FMT", "h"); VERT = FMT == "v"; W, H = (1080, 1920) if VERT else (1920, 1080); FPS = 30; E.W, E.H = W, H
EL = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(r) + 1,) * 2)
CREME, TINTA, AMA = (250, 240, 214), (12, 12, 22), (255, 208, 0)
dots, dots_f = E.reticula(11), E.reticula(17)
_r = np.random.default_rng(3); NZ = ruido(512, 16, _r, 3)
TEX = np.clip(216 + _r.normal(0, 6, (H, W)) + 8 * np.sin(np.arange(W) * math.pi / 2)[None] * np.sin(np.arange(H) * math.pi / 2)[:, None] + (cv2.resize(ruido(512, 4, _r), (W, H)) - .5) * 30, 0, 255).astype(np.uint8)
FALHA = (np.clip((cv2.resize(ruido(1024, 128, _r, 4), (1920, 1920))[:H, :W] - .8) * 9, 0, 1) * 110).astype(np.uint8)

def poli(im, p, cor, borda=0, tinta=TINTA):
    q = np.int32(np.clip(np.array(p, float), -4000, 6000) * 16)
    if borda: cv2.polylines(im, [q], True, tinta, int(borda), cv2.LINE_AA, 4)
    cv2.fillPoly(im, [q], cor, cv2.LINE_AA, 4)
def estrela(im, x, y, r, seed, cores, n=9):
    q = random.Random(seed); a0 = q.uniform(0, 6); R = [q.uniform(.75, 1.25) for _ in range(n)]
    for k, cor in zip((1.16, 1., .55), cores): poli(im, [(x + math.cos(a0 + i * math.pi / n) * r * k * (R[i // 2] if i % 2 == 0 else .46), y + math.sin(a0 + i * math.pi / n) * r * k * (R[i // 2] if i % 2 == 0 else .46)) for i in range(2 * n)], cor)
_let = {}
def texto_px(txt, alt, larg=None, peso=900, largura=125, nome="Archivo.ttf"):
    """máscara da palavra, com margem"""
    k = (txt, alt, larg, peso, nome)
    if k not in _let:
        f = fonte(nome, 300, [peso, largura] if nome == "Archivo.ttf" else None); b = f.getbbox(txt); m = Image.new("L", (b[2] - b[0] + 8, b[3] - b[1] + 8)); ImageDraw.Draw(m).text((4 - b[0], 4 - b[1]), txt, font=f, fill=255); e = alt / m.height; _let[k] = np.array(m.resize((max(2, int(larg or m.width * e)), int(alt)), Image.LANCZOS))
    return _let[k]
def poe_mask(m, x, y, esc=1., ang=0., escx=None):
    """máscara m centrada em (x, y) numa tela inteira"""
    if esc <= .01: return np.zeros((H, W), np.uint8)
    a = math.radians(ang); c, s = math.cos(a), math.sin(a); sx = (escx or 1.) * esc; h, w = m.shape; M = np.float32([[c * sx, -s * esc, x], [s * sx, c * esc, y]]); M[:, 2] -= M[:, :2] @ [w / 2, h / 2]; return cv2.warpAffine(m, M, (W, H))
def escreve(im, txt, x, y, alt, cor, larg=None, esc=1., ang=0., borda=10, tinta=TINTA, eco=None, neco=3, passo=44):
    m = poe_mask(texto_px(txt, alt, larg), x, y, esc, ang)
    if eco:
        c = cv2.subtract(cv2.dilate(m, np.ones((5, 5), np.uint8)), m)
        for i in range(neco, 0, -1):
            for d in (i * passo, -i * passo): tinge(im, cv2.warpAffine(c, np.float32([[1, 0, 0], [0, 1, d]]), (W, H)), eco)
    if borda: tinge(im, cv2.dilate(m, EL(borda)), tinta)
    tinge(im, m, cor); return m
def cola(im, spr, x, y, esc=1., ang=0.):
    """sprite RGBA centrado"""
    h, w = spr.shape[:2]; r = math.hypot(w, h) * esc / 2 + 2; x0, y0, x1, y1 = max(0, int(x - r)), max(0, int(y - r)), min(W, int(x + r)), min(H, int(y + r))
    if x1 - x0 < 2 or y1 - y0 < 2 or esc <= .01: return
    a = math.radians(ang); c, s = math.cos(a) * esc, math.sin(a) * esc; M = np.float32([[c, -s, x - x0], [s, c, y - y0]]); M[:, 2] -= M[:, :2] @ [w / 2, h / 2]; q = cv2.warpAffine(spr, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); A = q[..., 3:].astype(np.uint16); v = im[y0:y1, x0:x1]; v[:] = ((v * (255 - A) + q[..., :3].astype(np.uint16) * A) // 255).astype(np.uint8)
def pipo(im, x, y, esc, t, boca="reta", olhar="camera", dx=0., pula=0., amassa=0., ang=0., chapeu=None, luz=1., bandeira=None, borda=True):
    """Pipo pequena, pés em (x, y). chapeu = cor do cone de festa; bandeira = texto da plaquinha que ela segura"""
    S = int(720 * esc) + 60; sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, S, S); c = cairo.Context(sf); c.translate(S / 2 + dx, S - 20); c.rotate(math.radians(ang)); c.scale(esc * (1 + .2 * amassa), esc * (1 - .25 * amassa)); c.translate(0, -285 - pula / esc)
    PIPO._m_pipo_espiga(c, {"_t": t, "olhar": olhar, "boca": boca, "palpebra": 0.}, t, 7)
    if chapeu:
        c.new_path(); c.move_to(-62, -215); c.line_to(18, -395); c.line_to(74, -205); c.close_path(); c.set_source_rgb(*[v / 255 for v in chapeu]); c.fill_preserve(); c.set_line_width(9); c.set_source_rgb(.05, .05, .09); c.stroke(); c.arc(18, -398, 20, 0, 7); c.set_source_rgb(1, .95, .84); c.fill_preserve(); c.stroke()
    if bandeira:
        c.set_line_width(12); c.set_source_rgb(.05, .05, .09); c.move_to(150, 120); c.line_to(170, -170); c.stroke(); c.rectangle(70, -300, 220, 130); c.set_source_rgb(.98, .94, .84); c.fill_preserve(); c.set_source_rgb(.05, .05, .09); c.stroke(); c.select_font_face("sans-serif", 0, 1); c.set_font_size(78); q = c.text_extents(bandeira); c.move_to(180 - q.width / 2, -208); c.show_text(bandeira)
    b = np.frombuffer(sf.get_data(), np.uint8).reshape(S, S, 4).copy(); A = b[..., 3]; rgb = b[..., 2::-1]
    if borda: D = cv2.dilate(A, EL(4)); k = A[..., None] / 255.; rgb = np.clip(np.array(CREME) * (1 - k) + rgb, 0, 255); A = D
    cola(im, np.dstack([np.clip(np.asarray(rgb) * luz, 0, 255).astype(np.uint8), A]), x, y - S / 2 + 20)
def treme(t, tr):
    u = t * 13; q = int(math.floor(u)); u -= q; a, b = random.Random(q + 1000), random.Random(q + 1001); return [(a.uniform(-1, 1) * (1 - u) + b.uniform(-1, 1) * u) * tr for _ in range(2)]
def confere(cena):
    s = __import__(cena).Cena(); modo, out = sys.argv[2:4]
    if modo == "folha":
        import time; ts = [float(x) for x in sys.argv[4:]]; t0 = time.time(); w = 200 if VERT else 400; F = [cv2.resize(s.quadro(t), (w, w * H // W), interpolation=cv2.INTER_AREA) for t in ts]; print(round((time.time() - t0) / len(ts), 2), "s/quadro"); n = 8 if VERT else 4; F += [F[0] * 0] * (-len(F) % n); cv2.imwrite(out, np.vstack([np.hstack(F[i:i + n]) for i in range(0, len(F), n)])[..., ::-1], [1, 82]); return
    a, b = [int(x) for x in sys.argv[4:6]] if len(sys.argv) > 5 else (0, round(s.T * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", "-threads", "1", out], stdin=subprocess.PIPE)
    for i in range(a, b): p.stdin.write(s.quadro(i / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; print("OK", out)
if __name__ == "__main__": sys.modules["base"] = sys.modules["__main__"]; confere(sys.argv[1])
