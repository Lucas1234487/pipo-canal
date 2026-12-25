"""Composição do Véu e do Serafim. Uso: python3 veu_comp.py PASTA SAIDA.jpg"""
import sys
from comp import *
from veu import CAM, RS, S as ESC, corpo, dedo, rosto
from serafim import Serafim
SER = V3(0, -2.55, .7)
def dedos():
    """pontas dos dedos no mundo, só as que estão do lado da câmera"""
    c = corpo(); P = np.array([dedo(c, l, i) * ESC for l in "LR" for i in range(1, 6)]); return P[P @ CAM["pos"] > .1 * RS * np.linalg.norm(CAM["pos"])]
class Quadro(Comp):
    def pr(s, p):
        pos, z = CAM["pos"], CAM["alvo"] - CAM["pos"]; z = z / np.linalg.norm(z); x = np.cross(z, V3(0, 1, 0)); x /= np.linalg.norm(x); y = np.cross(x, z); f = 960 / math.tan(math.radians(CAM["vert"] / 2)); d = np.array(p, float) - pos; return 540 + (d @ x) * f / (d @ z), 960 - (d @ y) * f / (d @ z), f / (d @ z)
    def prv(s, P):
        """projeção de muitos pontos: x, y, distância"""
        pos, z = CAM["pos"], CAM["alvo"] - CAM["pos"]; z = z / np.linalg.norm(z); x = np.cross(z, V3(0, 1, 0)); x /= np.linalg.norm(x); y = np.cross(x, z); f = 960 / math.tan(math.radians(CAM["vert"] / 2)); d = P - pos; c = d @ z; return np.stack([540 + d @ x * f / c, 960 - d @ y * f / c, c], 1)
    def aperta(s, im, sx, sy, R, D, forca):
        """a superfície cede sob os dedos e o plasma espremido clareia entre eles"""
        n = int(min(R * 1.7, sx - 1, W - sx - 1, sy - 1, H - sy - 1)); x0, y0 = int(sx) - n, int(sy) - n; b = im[y0:y0 + 2 * n, x0:x0 + 2 * n].copy(); Y, X = np.mgrid[0:2 * n, 0:2 * n].astype(np.float32); X += x0; Y += y0; dx = dy = h = 0
        for a, c in D: u, v = X - a, Y - c; g = np.exp(-(u * u + v * v) / (2 * (R * .13) ** 2)); dx = dx + u * g * .30; dy = dy + v * g * .30; h = h + g
        im[y0:y0 + 2 * n, x0:x0 + 2 * n] = 0; o = leva(b, X - x0 - dx * forca, Y - y0 - dy * forca, cv2.INTER_LINEAR); d = np.hypot(X - sx, Y - sy) / R; an = np.clip(1.05 - d, 0, .12) / .12; h = np.clip(h, 0, 1.2); viz = np.clip(largo(np.float32(h), R * .16) * 2.2 - h * 1.15, 0, 1); return x0, y0, n, o * (1 + (.55 * viz * an)[..., None] * forca - (.62 * h * an)[..., None] * F3([.55, 1., 1.25]) * forca).clip(.05) + (viz * an * forca)[..., None] * F3([1., .60, .34]) * .75
    def faz(s, pasta):
        L = {n: s.camada(f"{pasta}/v_{n}.exr") for n in ("veu", "pedras")}; sx, sy, k = s.pr((0, 0, 0)); R = RS * k; X, Y = s.XX - sx, s.YY - sy; r = np.hypot(X, Y); fx, fy, _ = s.pr(rosto(corpo())[0] * 1.5); im = np.zeros((H, W, 3), np.float32)
        a = s.ru(0, s.XX * .35, s.YY * .35); b = s.ru(1, s.XX * .45 + 200 * a, s.YY * .45 + 150 * a); nev = np.clip(b * 1.5 - .3, 0, 1)
        # fundo: bruma prateada baixa, só para recortar a silhueta; poucas estrelas
        g = np.exp(-(((s.XX - fx + 60) / 560) ** 2 + ((s.YY - fy - 120) / 760) ** 2)) * (.45 + .75 * nev); im += cv2.resize(s.ceu(3., 1.), (W, H)).mean(2, keepdims=True) * .30; im += g[..., None] * F3([.30, .325, .36])
        v = L["veu"]; al = v[..., 3:].clip(0, 1); im = im * (1 - al) + v[..., :3] * F3([1., .97, .94])
        gl = np.exp(-np.clip(r - R, 0, None) / 210); im += (gl * (.12 + .30 * nev))[..., None] * F3([1., .56, .22]) * .42   # o ar em volta do Sol
        p = L["pedras"]; al = p[..., 3:].clip(0, 1); im = im * (1 - al) + p[..., :3]
        D = s.prv(dedos()); y0, y1 = max(0, int(sy - R)), int(sy + R); d_ = np.clip((R - r[y0:y1]) / 2, 0, 1)[..., None]; pre = im.copy(); s.sol(im, 3., sx, sy, R, 1.15, .1); q = im[y0:y1]; l = q.max(2, keepdims=True); q[:] = q * (1 - d_ + d_ * np.clip(l, .02, 9) ** .5)
        base = pre.copy(); luz = im - pre; x0, y0, n, o = s.aperta(luz, sx, sy, R, D[:, :2], 1.); luz[y0:y0 + 2 * n, x0:x0 + 2 * n] = o; im = pre * (1 - np.clip((R * 1.0 - r) / 3, 0, 1))[..., None] + np.maximum(luz, 0)
        mao = (v[..., 3] > .5) & (r > R); im = np.where(mao[..., None], pre + (im - pre) * .05, im); k = v[..., 3:].clip(0, 1) * (r <= R + 2)[..., None]; im = im * (1 - k) + pre * k
        # bruma entre o Véu e o Serafim
        hz = np.clip((s.YY - 1080) / 700, 0, 1) ** 1.2 * (.25 + .9 * nev); im = im * (1 - .55 * hz[..., None]) + hz[..., None] * F3([.085, .070, .058])
        if not hasattr(s, "ser"): s.ser = Serafim(s.ru)
        dsol = np.linalg.norm(CAM["pos"]); solz = lambda zb, x, y: (np.hypot(s.xx[y:y + zb.shape[0], x:x + zb.shape[1]] * 2 - sx, s.yy[y:y + zb.shape[0], x:x + zb.shape[1]] * 2 - sy) < R) & (zb > dsol - .5)
        w, al = s.ser.asas(s.prv, SER, 1., .8, .95, solz=solz); q = largo(cv2.resize(w, (270, 480), interpolation=cv2.INTER_AREA), 14); im += cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) * .55; im = im * (1 - cv2.resize(al, (W, H)))[..., None] + cv2.resize(w, (W, H), interpolation=cv2.INTER_CUBIC).clip(0)
        w, al = s.ser.rodas(s.prv, SER, 1., .7, .16, pos=CAM["pos"]); im = im * (1 - al)[..., None] + w
        # primeiro plano: bruma escura embaixo, e a Pipo, quase um ponto
        hz = np.clip((s.YY - 1560) / 360, 0, 1) ** 1.5 * (.6 + .5 * a); im = im * (1 - hz.clip(0, .93)[..., None]); s.sol_tela = (sx, sy); s.pipo(im, 3., dict(fg=.1, fp=.7, br=1.25, vida=1., ceu=1.), 540, 1812, .058)
        return s.revela(im, dict(bloom=1.05))
if __name__ == "__main__": s = Quadro(); Image.fromarray(s.faz(sys.argv[1])).save(sys.argv[2], quality=95)
