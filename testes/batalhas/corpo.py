"""Personagem articulado com traço de gravura, feito por código (desenho próprio).
Cada músculo é uma cápsula 3D (ponta A, ponta B, raios). O traço corre em volta do músculo e engrossa na sombra, como no buril.
Prim: x0 y0 z0 r0  x1 y1 z1 r1  barriga  calor  faceta(0 redondo, 1 cristal)  passo_do_traço  grupo"""
import math
import numpy as np
from numba import njit

NC = 13

@njit(cache=True, fastmath=True)
def rasteriza(P, w, h, nz, luz):
    """-> traço (255 = tinta), tom (255 = claro), máscara, calor (0..255), fenda (0..255), z"""
    Z = np.full((h, w), -1e9, np.float32); K = np.full((h, w), -1, np.int16); NX = np.zeros((h, w), np.float32); NY = np.zeros((h, w), np.float32); T = np.zeros((h, w), np.float32); V = np.zeros((h, w), np.float32); U = np.zeros((h, w), np.float32); F = np.zeros((h, w), np.int16); Q = np.zeros((h, w), np.uint8); G = np.zeros((h, w), np.uint8); lz = nz.shape[0]
    for k in range(P.shape[0]):
        x0, y0, z0, r0, x1, y1, z1, r1, bu, ca, fa, ps, gr = P[k]
        R = max(r0, r1) + max(bu, 0.) + 1; dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy; L = math.sqrt(L2) + 1e-6; ux, uy = dx / L, dy / L
        if L < .5: ux, uy = 0., 1.
        xa, xb = max(0, int(min(x0, x1) - R)), min(w - 1, int(max(x0, x1) + R) + 1); ya, yb = max(0, int(min(y0, y1) - R)), min(h - 1, int(max(y0, y1) + R) + 1)
        for y in range(ya, yb + 1):
            for x in range(xa, xb + 1):
                px, py = x - x0, y - y0; tl = px * ux + py * uy; s = tl / L; s = 0. if s < 0 else 1. if s > 1 else s
                qx, qy = px - dx * s, py - dy * s; r = r0 + (r1 - r0) * s + bu * math.sin(math.pi * s); d2 = qx * qx + qy * qy
                if r <= .3 or d2 >= r * r: continue
                hh = math.sqrt(r * r - d2); z = z0 + (z1 - z0) * s + hh
                if z <= Z[y, x]: continue
                Z[y, x] = z; K[y, x] = k; c = (-uy * qx + ux * qy) / r; nx, ny, nzz = qx / r, qy / r, hh / r; f = 0
                th = math.asin(max(-.999, min(.999, c)))
                if fa > 0:   # cristal: chapa a normal em faces
                    q = math.floor(th / .72 + .5); f = int(q) + 8; a = q * .72; e = (tl / L - s) ; nx, ny = -uy * math.sin(a) + ux * e, ux * math.sin(a) + uy * e; nzz = math.cos(a)
                    b = math.floor(tl / (r * 1.7 + 30) + k * .37); nx += .16 * math.sin(b * 2.3 + k); ny += .2 * math.cos(b * 1.7 + k * 3); f += 20 * (int(b) % 7 + 7)
                NX[y, x] = nx; NY[y, x] = ny; F[y, x] = f
                l = nx * luz[0] + ny * luz[1] + nzz * luz[2]; T[y, x] = .5 + .5 * l
                V[y, x] = (tl + .75 * hh) / ps if fa == 0 else (tl * .35 + (c * r) * .94) / ps; U[y, x] = (th * r * 1.2 - .2 * tl) / ps
                n = nz[int(tl * .9 + k * 53) % lz, int(th * r * .9 + k * 97) % lz]; a = abs(n - .5); lar = .012 + .05 * ca
                G[y, x] = 255 if a < lar and ca >= 0 else 0; Q[y, x] = 1 if ca < 0 else int(255 * max(0., min(1., ca)))   # 1 = casca fria
    tr = np.zeros((h, w), np.uint8); tom = np.zeros((h, w), np.uint8); mk = np.zeros((h, w), np.uint8)
    for y in range(h):
        for x in range(w):
            k = K[y, x]
            if k < 0: continue
            mk[y, x] = 255; t = T[y, x]; ps = P[k, 11]; fa = P[k, 10] > 0; a = 0.
            tt = (t - .28) / .62; tt = 0. if tt < 0 else 1. if tt > 1 else tt
            wd = ps * (.86 * (1 - tt) ** 1.25) - .5 if not fa else ps * .5 * (1 - tt) ** 1.5 - .4
            v = V[y, x]; q = abs(v - math.floor(v) - .5) * ps; a = max(a, min(1., max(0., wd * .5 - q + .5)))
            if t < .46:
                v = U[y, x]; q = abs(v - math.floor(v) - .5) * ps; a = max(a, min(1., max(0., (.46 - t) * ps * 1.5 - q + .5)))
            for dd in (1, 2, 3):   # contorno onde um músculo passa na frente do outro
                for oy, ox in ((0, dd), (dd, 0), (0, -dd), (-dd, 0)):
                    yy, xx = y + oy, x + ox
                    if yy < 0 or xx < 0 or yy >= h or xx >= w: continue
                    k2 = K[yy, xx]
                    if k2 < 0: continue
                    if k2 != k:
                        dz = Z[yy, xx] - Z[y, x]
                        if dz > 9: a = 1.
                        elif dd < 3 and dz > -2 and NX[y, x] * NX[yy, xx] + NY[y, x] * NY[yy, xx] < .35 * (NX[y, x] ** 2 + NY[y, x] ** 2) + .02: a = 1.
                    elif dd == 1 and fa and F[yy, xx] != F[y, x]: a = max(a, .9)
            tr[y, x] = int(255 * a); tom[y, x] = int(255 * min(1., max(0., tt)))
    return tr, tom, mk, Q, G, Z


@njit(cache=True)
def pinta(im, tr, tom, mk, Q, G, dots, base, meio, tinta, quente0, quente1, modo, casca, esc):
    """modo 0: papel claro com traço escuro (gelo, soldado). modo 1: corpo escuro com luz riscada (vulcão, vírus). calor acende por cima."""
    h, w = mk.shape
    for y in range(h):
        for x in range(w):
            if mk[y, x] == 0: continue
            a = int(tr[y, x]); t = int(tom[y, x]); c = int(Q[y, x]); d = int(dots[y, x]); q = im[y, x]
            for i in range(3):
                if modo == 0:
                    p = meio[i] if d < (200 - t) * 1.25 else base[i]; v = (p * (255 - a) + tinta[i] * a) // 255
                else:
                    p = meio[i] if d < (t - 70) * 1.5 else base[i]; v = (p * (255 - a) + tinta[i] * a) // 255
                if c == 1:
                    p = casca[1][i] if d < (t - 40) * 1.4 else casca[0][i]; v = (p * (255 - a) + casca[2][i] * a) // 255
                elif c > 0:
                    if d < c * 1.2 - 40 + (t - 128) * .3: v = ((quente1[i] if t > 120 else quente0[i]) * (255 - a // 2) + quente0[i] * (a // 2)) // 255 if a < 200 else (quente0[i] * 2 // 3)
                    if G[y, x] and c > 20: v = quente1[i]
                q[i] = int(v * esc)


# ---------------------------------------------------------------- esqueleto
def V3(*a): return np.array(a, float)

def ik(o, t, l1, l2, dobra):
    """dois ossos de o até t; dobra = para que lado vai o cotovelo. Longe demais: estica (exagero)."""
    o, t = np.asarray(o, float), np.asarray(t, float); d = t - o; D = np.linalg.norm(d) + 1e-6; n = d / D
    if D > (l1 + l2) * .985: k = D / ((l1 + l2) * .985); l1, l2 = l1 * k, l2 * k
    D = max(D, abs(l1 - l2) + 1.); a = (l1 * l1 - l2 * l2 + D * D) / (2 * D); h = math.sqrt(max(0., l1 * l1 - a * a)); b = np.asarray(dobra, float); b = b - n * (b @ n); b /= np.linalg.norm(b) + 1e-6
    return o + n * a + b * h, o + n * D

class Tronco:
    """referencial do peito: a = direita da tela, b = para cima, c = para a frente. S = escala, inc = inclinação (graus), gi = giro"""
    def __init__(s, C, S=1., inc=0., gi=0., passo=8., faceta=0., grupo=0):
        s.C, s.S = np.asarray(C, float), S; i, g = math.radians(inc), math.radians(gi); s.r = V3(math.cos(g) * math.cos(i), math.cos(g) * math.sin(i), -math.sin(g)); s.u = V3(math.sin(i), -math.cos(i), 0); s.f = V3(math.sin(g), 0, math.cos(g)); s.ps, s.fa, s.gr = passo, faceta, grupo; s.P = []
    def p(s, a, b, c=0.): return s.C + s.S * (a * s.r + b * s.u + c * s.f)
    def cap(s, A, B, r0, r1, bu=0., ca=0., fa=None, mundo=False, ps=None):
        if not mundo: A, B = s.p(*A), s.p(*B)
        s.P.append([*A, r0 * s.S, *B, r1 * s.S, bu * s.S, ca, s.fa if fa is None else fa, ps or s.ps, s.gr]); return s

def musculos(q, ca=0.):
    c = q.cap; c((-45, 20, 0), (45, 20, 0), 96, 96, 0, ca); c((0, -50, 0), (0, -150, 0), 80, 62, 0, ca)
    for l in (-1, 1):
        c((l * 46, 30, 58), (l * 92, 62, 40), 50, 38, 4, ca); c((l * 96, 5, -12), (l * 60, -110, 0), 46, 24, 8, ca); c((l * 76, -62, 30), (l * 52, -150, 28), 32, 22, 4, ca); c((l * 24, 118, -5), (l * 108, 90, 0), 36, 32, 0, ca)
        for i, b in enumerate((-40, -84, -128)): c((l * 22, b, 46 - i * 7), (l * 40, b - 4, 34 - i * 7), 30 - i * 2, 27 - i * 2, 0, ca)
    c((0, 92, 0), (0, 142, 12), 44, 38, 0, ca)

def braco(q, lado, mao, dobra=(0, 1, 0), ca=0., cm=0., punho=1., ang=0., aberto=0., l1=165, l2=160, grosso=1.):
    """lado -1 = esquerda da tela. ca/cm = calor do braço e da mão. aberto > 0: mão espalmada virada para ang (graus)"""
    S = q.S; o = q.p(lado * 130, 66, 0); e, m = ik(o, mao, l1 * S, l2 * S, dobra); c = lambda A, B, *a, **k: q.cap(A, B, *a, mundo=True, **k); g = grosso; fr = q.f * S
    c(o, o + (e - o) * .12, 60 * g, 52 * g, 0, ca); c(o, e, 38 * g, 32 * g, 4, ca); c(o + (e - o) * .28 + fr * 14, o + (e - o) * .75 + fr * 12, 32 * g, 24 * g, 12 * g, ca); c(e, m, 38 * g, 26 * g, 10 * g, (ca + cm) / 2)
    d = (m - e) / (np.linalg.norm(m - e) + 1e-6); n = V3(-d[1], d[0], 0); n /= np.linalg.norm(n) + 1e-6
    if aberto:
        a = math.radians(ang); d = V3(math.cos(a), math.sin(a), 0); n = V3(-d[1], d[0], 0); c(m, m + d * 44 * S, 34 * g, 36 * g, 0, cm)
        for i in range(4): b = m + d * 58 * S + n * (i - 1.5) * 19 * S * aberto + V3(0, 0, i * 3); f = b + (d + n * (i - 1.5) * .16 * aberto) * 40 * S; h = f + (d * .75 - n * .5 * aberto) * 28 * S; c(b, f, 13 * g, 12 * g, 0, cm); c(f, h, 12 * g, 7 * g, 0, cm)
        c(m + n * 30 * S, m + n * 58 * S + d * 26 * S, 14 * g, 9 * g, 0, cm)
    else:
        k = punho * g; f = m + d * 34 * S * punho; c(m, f, 44 * k, 50 * k, 0, cm)
        for i in range(4): b = f + n * (i - 1.5) * 25 * S * k + d * 26 * S * k + V3(0, 0, 30 * S * k); c(b, b - d * 26 * S * k + V3(0, 0, 14 * S), 16 * k, 14 * k, 0, cm)
        c(f - n * 40 * S * k + V3(0, 0, 24 * S), f + n * 6 * S * k + V3(0, 0, 46 * S), 15 * k, 13 * k, 0, cm)
    return o, e, m

def camera(P, cam):
    z, fx, fy, jx, jy = cam; P = np.array(P, float)
    for i in (0, 4): pz = 1 + np.clip(P[:, i + 2], -300, 500) / 2200; P[:, i] = 540 + z * (P[:, i] - fx) + jx; P[:, i + 1] = 900 + z * (P[:, i + 1] - fy) + jy; P[:, i + 2] *= z; P[:, i + 3] *= z * pz
    P[:, 8] *= z; P[:, 11] *= max(.85, z ** .75); return P
