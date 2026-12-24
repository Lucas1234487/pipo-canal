"""Composição do Véu e do Serafim. Uso: python3 veu_comp.py PASTA SAIDA.jpg"""
import sys
from comp import *
from veu import CAM, RS, SER, corpo, rosto
class Quadro(Comp):
    def pr(s, p):
        pos, z = CAM["pos"], CAM["alvo"] - CAM["pos"]; z = z / np.linalg.norm(z); x = np.cross(z, V3(0, 1, 0)); x /= np.linalg.norm(x); y = np.cross(x, z); f = 960 / math.tan(math.radians(CAM["vert"] / 2)); d = np.array(p, float) - pos; return 540 + (d @ x) * f / (d @ z), 960 - (d @ y) * f / (d @ z), f / (d @ z)
    def faz(s, pasta):
        L = {n: s.camada(f"{pasta}/v_{n}.exr") for n in ("veu", "pedras", "serafim")}; sx, sy, k = s.pr((0, 0, 0)); R = RS * k; X, Y = s.XX - sx, s.YY - sy; r = np.hypot(X, Y); fx, fy, _ = s.pr(rosto(corpo())[0] * 1.5); im = np.zeros((H, W, 3), np.float32)
        a = s.ru(0, s.XX * .35, s.YY * .35); b = s.ru(1, s.XX * .45 + 200 * a, s.YY * .45 + 150 * a); nev = np.clip(b * 1.5 - .3, 0, 1)
        # fundo: bruma prateada baixa, só para recortar a silhueta; poucas estrelas
        g = np.exp(-(((s.XX - fx + 60) / 560) ** 2 + ((s.YY - fy - 120) / 760) ** 2)) * (.45 + .75 * nev); im += cv2.resize(s.ceu(3., 1.), (W, H)).mean(2, keepdims=True) * .30; im += g[..., None] * F3([.30, .325, .36])
        v = L["veu"]; al = v[..., 3:].clip(0, 1); im = im * (1 - al) + v[..., :3] * F3([1., .97, .94])
        gl = np.exp(-np.clip(r - R, 0, None) / 210); im += (gl * (.12 + .30 * nev))[..., None] * F3([1., .56, .22]) * .42   # o ar em volta do Sol
        p = L["pedras"]; al = p[..., 3:].clip(0, 1); im = im * (1 - al) + p[..., :3]
        y0, y1 = max(0, int(sy - R)), int(sy + R); d_ = np.clip((R - r[y0:y1]) / 2, 0, 1)[..., None]; pre = im.copy(); s.sol(im, 3., sx, sy, R, 1.15, .1); q = im[y0:y1]; l = q.max(2, keepdims=True); q[:] = q * (1 - d_ + d_ * np.clip(l, .02, 9) ** .5)
        mao = (v[..., 3] > .5) & (r > R); im = np.where(mao[..., None], pre + (im - pre) * .35, im)
        # bruma entre o Véu e o Serafim
        hz = np.clip((s.YY - 1080) / 700, 0, 1) ** 1.2 * (.25 + .9 * nev); im = im * (1 - .55 * hz[..., None]) + hz[..., None] * F3([.085, .070, .058])
        w = L["serafim"]; w[..., :3] *= (.16 + .95 * np.exp(-(np.hypot(X * .85, (Y - 330) * .8) / 520) ** 2))[..., None] * F3([.98, .98, 1.06]); al = w[..., 3:].clip(0, 1); q = largo(cv2.resize(w[..., :3], (270, 480), interpolation=cv2.INTER_AREA).clip(0, 4), 16); im += cv2.resize(q, (W, H), interpolation=cv2.INTER_CUBIC) * .30; im = im * (1 - al) + w[..., :3]
        # primeiro plano: bruma escura embaixo, e a Pipo, quase um ponto
        hz = np.clip((s.YY - 1560) / 360, 0, 1) ** 1.5 * (.6 + .5 * a); im = im * (1 - hz.clip(0, .93)[..., None]); s.sol_tela = (sx, sy); s.pipo(im, 3., dict(fg=.1, fp=.7, br=1.25, vida=1., ceu=1.), 270, 1775, .10)
        return s.revela(im, dict(bloom=1.05))
if __name__ == "__main__": s = Quadro(); Image.fromarray(s.faz(sys.argv[1])).save(sys.argv[2], quality=95)
