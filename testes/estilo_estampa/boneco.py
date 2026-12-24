"""Boneco articulado: uma gravura recortada em partes (braço, clava, cabeça, tronco), cada parte com o próprio eixo de giro.
figuras/<nome>_partes.json: {"parte": {"poli": [[x, y]...], "eixo": [x, y], "pai": "outra parte" ou null}}; "tronco" é o que sobra."""
import json, math
import cv2, numpy as np
from estampa import AQUI, W, H, sma
from confronto import Bicho

class Boneco(Bicho):
    def __init__(s, nome, n=22):
        super().__init__(nome, n); s.P = json.load(open(f"{AQUI}/figuras/{nome}_partes.json", encoding="utf-8")); i = s.nv[0]; h, w = i.shape[:2]; resto = i[..., 2].copy(); s.t = {}
        for q, d in s.P.items():
            m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [np.int32((np.array(d["poli"], float) - s.o) * s.k * 16)], 255, cv2.LINE_AA, 4); m = cv2.GaussianBlur(m, (0, 0), 1.2); a = i.copy(); a[..., 2] = cv2.min(i[..., 2], m); s.t[q] = s.piramide(a); tira = cv2.dilate(m, np.ones((5, 5), np.uint8)); lim = d.get("fica")   # "fica": abaixo desta linha o tronco guarda o desenho, para a junta não abrir
            if lim is not None: tira[int(max(0, (lim - s.o[1]) * s.k)):] = 0
            resto = cv2.subtract(resto, tira)
        a = i.copy(); a[..., 2] = resto; s.t["tronco"] = s.piramide(a)
    @staticmethod
    def piramide(a): L = [a]; [L.append(cv2.resize(L[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)) for _ in range(2)]; return L
    def gira(s, q, ang, est, base):
        """deformação da parte q: gira (e estica) em volta do eixo dela, depois segue o pai e o tronco"""
        def f(x, y):
            x, y = np.asarray(x, float), np.asarray(y, float); k = q
            while k:
                d = s.P[k]; (ex, ey), g, e = d["eixo"], math.radians(ang.get(k, 0.)), est.get(k, 1.); dx, dy = x - ex, y - ey
                if e != 1.: vx, vy = d.get("rumo", [0, -1]); n = math.hypot(vx, vy); vx, vy = vx / n, vy / n; l = dx * vx + dy * vy; dx, dy = dx + vx * l * (e - 1), dy + vy * l * (e - 1)
                x, y = ex + dx * math.cos(g) - dy * math.sin(g), ey + dx * math.sin(g) + dy * math.cos(g); k = d.get("pai")
            return base(x, y)
        return f
    def monta(s, p, ang, est, base, ordem):
        """desenha as partes na ordem dada e devolve (textura, máscara juntas)"""
        o = np.zeros((H, W, 3), np.uint8); nv0 = s.nv
        for q in ordem:
            s.nv = s.t[q]; a = s.desenha(p, base if q == "tronco" else s.gira(q, ang, est, base)); m = a[..., 2]
            if q != ordem[0]:   # contorno preto em volta da parte da frente, para o braço se destacar do corpo
                b = cv2.dilate(m, np.ones((7, 7), np.uint8)); c = (b > 127) & (o[..., 2] > 0) & (m < 128); o[c, 0] = 0; o[c, 1] = 0
            k = m > 90; o[k] = a[k]; o[..., 2] = cv2.max(o[..., 2], m)
        s.nv = nv0; return o
    def onde(s, q, x, y, p, ang, est, base): v = s.ponto(x, y, p, base if q == "tronco" else s.gira(q, ang, est, base)); return float(v[0]), float(v[1])
