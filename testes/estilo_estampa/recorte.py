"""Prepara uma figura de domínio público para o estilo estampa.
  python3 recorte.py figuras/hercules.json obra.jpg   -> figuras/<nome>.png (corpo) e <nome>_braco.png
Canais (BGR): B = traço nítido, G = meio-tom borrado, R = máscara."""
import json, sys
import cv2, numpy as np

def recorta(js, obra):
    J = json.load(open(js, encoding="utf-8"))
    g = cv2.imread(obra, 0)
    k = g.shape[1] / J["largura_ref"]
    lo, hi = np.percentile(g, 2), np.percentile(g, 92)
    n = np.clip((g.astype(np.float32) - lo) / (hi - lo), 0, 1)
    def masc(p, r=1.2):
        m = np.zeros(g.shape, np.uint8)
        cv2.fillPoly(m, [np.int32(np.array(p) * k * 16)], 255, cv2.LINE_AA, 4)
        return cv2.GaussianBlur(m, (0, 0), r)
    corpo, braco = masc(J["contorno"]), masc(J["braco"])
    # atrás do braço: remenda com a trama escura da capa, espelhada, para o braço poder girar
    x0, y0, x1, y1 = [int(v * k) for v in J["remendo"]]
    t = n[y0:y1, x0:x1]; t = np.hstack([t, t[:, ::-1]]); t = np.vstack([t, t[::-1]])
    rep = np.tile(t, (g.shape[0] // t.shape[0] + 1, g.shape[1] // t.shape[1] + 1))[:g.shape[0], :g.shape[1]]
    yy = np.mgrid[0:g.shape[0], 0:g.shape[1]][0] / k
    a = cv2.dilate(braco, np.ones((9, 9), np.uint8)) / 255. * np.clip((yy - J["ombro"][1] + 10) / 50, 0, 1)
    c = n * (1 - a) + rep * .8 * a
    base = js.rsplit(".", 1)[0]
    for nome, tom, m in ((base, c, corpo), (base + "_braco", n, braco)):
        mf = m / 255.
        bl = cv2.GaussianBlur(tom * mf, (0, 0), 9 * k / 1.66) / np.maximum(cv2.GaussianBlur(mf, (0, 0), 9 * k / 1.66), .02)
        tr = cv2.addWeighted(tom.astype(np.float32), 1.5, cv2.GaussianBlur(tom.astype(np.float32), (0, 0), 3), -.5, 0)
        f = (cv2.dilate(m, np.ones((9, 9), np.uint8)) > 0)[..., None]
        cv2.imwrite(nome + ".png", (np.dstack([np.clip(tr, 0, 1) * 255, np.clip(bl, 0, 1) * 255, m]) * f).astype(np.uint8))

def recorta_bicho(js, obra, claro=80):
    """figura inteira, sem braço separado. "clones": [[caixa a cobrir, canto de onde copiar a trama]]"""
    J = json.load(open(js, encoding="utf-8")); g = cv2.imread(obra, 0); k = g.shape[1] / J["largura_ref"]
    p = np.array(J["contorno"], float); m = np.zeros(g.shape, np.uint8); cv2.fillPoly(m, [np.int32(p * k * 16)], 255, cv2.LINE_AA, 4); [cv2.fillPoly(m, [np.int32(np.array(f) * k * 16)], 0, cv2.LINE_AA, 4) for f in J.get("furos", [])]; m = cv2.GaussianBlur(m, (0, 0), 1.5)
    x0, y0, x1, y1 = [int(v * k) for v in (p[:, 0].min() - 10, p[:, 1].min() - 10, p[:, 0].max() + 10, p[:, 1].max() + 10)]
    n = g.astype(np.float32); n /= np.maximum(cv2.GaussianBlur(cv2.dilate(g, np.ones((31, 31), np.uint8)), (0, 0), 25).astype(np.float32), 1)   # tira o amarelado do papel
    for (a, b, c, d), (u, v) in J.get("clones", []):
        a, b, c, d, u, v = [int(q * k) for q in (a, b, c, d, u, v)]; w = np.zeros((d - b, c - a), np.float32); w[int(8 * k):-int(8 * k), int(8 * k):-int(8 * k)] = 1; w = cv2.GaussianBlur(w, (0, 0), 5 * k)
        n[b:d, a:c] = n[b:d, a:c] * (1 - w) + n[v:v + d - b, u:u + c - a] * w
    n, m = n[y0:y1, x0:x1], m[y0:y1, x0:x1]; i = np.linspace(0, 1, 2); lo, hi = np.percentile(n[m > 200], 3), np.percentile(n[m > 200], claro); n = np.clip((n - lo) / (hi - lo), 0, 1); mf = m / 255.
    bl = cv2.GaussianBlur(n * mf, (0, 0), 8 * k) / np.maximum(cv2.GaussianBlur(mf, (0, 0), 8 * k), .02); f = (cv2.dilate(m, np.ones((9, 9), np.uint8)) > 0)[..., None]
    if J.get("espelha"): n, m, bl, f = n[:, ::-1], m[:, ::-1], bl[:, ::-1], f[:, ::-1]; x0 = g.shape[1] - x1
    cv2.imwrite(js[:-5] + ".png", (np.dstack([n * 255, np.clip(bl, 0, 1) * 255, m]) * f).astype(np.uint8)); J["origem"] = [x0 / k, y0 / k]; J["k"] = k; json.dump(J, open(js, "w", encoding="utf-8"), ensure_ascii=False)

if __name__ == "__main__":
    J = json.load(open(sys.argv[1], encoding="utf-8")); (recorta if "braco" in J else recorta_bicho)(*sys.argv[1:3])
