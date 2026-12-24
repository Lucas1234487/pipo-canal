"""Corpo com esqueleto a partir da malha base do MakeHuman (CC0). Só numpy: forma (targets), pose (ossos, IK, mãos) e pele (dual quaternion).
Eixos: x para a direita de quem olha, y para cima, z para quem olha. Unidade: decímetro."""
import functools, json, os
import numpy as np
MH = os.environ.get("MH", "/tmp/sol/mh/makehuman/makehuman/data"); V = lambda *a: np.array(a, float)
un = lambda v: v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)

@functools.lru_cache(None)
def base():
    v, fs, g = [], {}, None
    for l in open(MH + "/3dobjs/base.obj"):
        if l.startswith("v "): v.append([float(x) for x in l.split()[1:4]])
        elif l.startswith("g "): g = l.split()[1]
        elif l.startswith("f "): fs.setdefault(g, []).append([int(x.split("/")[0]) - 1 for x in l.split()[1:]])
    sk = json.load(open(MH + "/rigs/default.mhskel")); w = json.load(open(MH + "/rigs/default_weights.mhw"))["weights"]; return np.array(v), fs, sk, w

@functools.lru_cache(None)
def alvo(n):
    a = np.array([[float(x) for x in l.split()] for l in open(f"{MH}/targets/{n}.target") if l.strip() and l[0] not in "#\""]).reshape(-1, 4); return a[:, 0].astype(int), a[:, 1:4]

def rot(eixo, ang):
    x, y, z = un(np.asarray(eixo, float)); c, s = np.cos(ang), np.sin(ang); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); return np.eye(3) + s * K + (1 - c) * K @ K
def entre(a, b):
    a, b = un(a), un(b); c = np.cross(a, b); n = np.linalg.norm(c); return np.eye(3) if n < 1e-8 else rot(c, np.arctan2(n, a @ b))
def quadro(f, n):
    f = un(f); n = un(n - f * (n @ f)); return np.stack([f, n, np.cross(f, n)], 1)
def quat(R):
    K = np.array([[R[0, 0] - R[1, 1] - R[2, 2], 0, 0, 0], [R[1, 0] + R[0, 1], R[1, 1] - R[0, 0] - R[2, 2], 0, 0], [R[2, 0] + R[0, 2], R[2, 1] + R[1, 2], R[2, 2] - R[0, 0] - R[1, 1], 0], [R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1], np.trace(R)]]) / 3
    w, v = np.linalg.eigh(K, "L"); q = v[[3, 0, 1, 2], -1]; return q if q[0] >= 0 else -q
def qm(a, b):
    w, x, y, z = np.moveaxis(a, -1, 0); W, X, Y, Z = np.moveaxis(b, -1, 0); return np.stack([w*W-x*X-y*Y-z*Z, w*X+x*W+y*Z-z*Y, w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W], -1)

class Corpo:
    def __init__(s, forma):
        v, s.f, s.sk, w = base(); v = v.copy()
        for n, k in forma.items(): i, d = alvo(n); v[i] += d * k
        s.v = v; B = s.sk["bones"]; J = {n: v[np.array(i)].mean(0) for n, i in s.sk["joints"].items()}; s.h = {b: J[x["head"]] for b, x in B.items()}; s.t = {b: J[x["tail"]] for b, x in B.items()}; s.pai = {b: x["parent"] for b, x in B.items()}
        s.ordem = []; falta = list(B)
        while falta:
            for b in list(falta):
                if s.pai[b] is None or s.pai[b] in s.ordem: s.ordem.append(b); falta.remove(b)
        M = np.zeros((len(v), len(s.ordem)), np.float32)
        for j, b in enumerate(s.ordem):
            if b in w and len(w[b]): a = np.array(w[b]); M[a[:, 0].astype(int), j] = a[:, 1]
        s.M = M / np.maximum(M.sum(1, keepdims=True), 1e-6); s.zera()
    def zera(s): s.R = {}; s.L = {}; s.T0 = V(0, 0, 0); s.R0 = np.eye(3)
    def gl(s, b):
        """rotação global do osso: a fixada (R) ou a do pai com o ajuste local (L, em eixos do corpo)"""
        if b in s.R: return s.R[b]
        p = s.pai[b]; G = s.gl(p) if p else s.R0; return G @ s.L.get(b, np.eye(3))
    def ps(s, b):
        p = s.pai[b]; return s.T0 + s.h[b] if p is None else s.ps(p) + s.gl(p) @ (s.h[b] - s.h[p])
    def gira(s, b, x=0, y=0, z=0): s.L[b] = rot((0, 1, 0), np.radians(y)) @ rot((1, 0, 0), np.radians(x)) @ rot((0, 0, 1), np.radians(z))
    def tronco(s, x=0, y=0, z=0):
        for b in ("spine05", "spine04", "spine03", "spine02", "spine01"): s.gira(b, x / 5, y / 5, z / 5)
    def cabeca(s, olha, cima=V(0, 1, 0), k=.5):
        """rosto virado para a direção dada; o pescoço divide a curva"""
        T = quadro(olha, cima) @ quadro(V(0, 0, 1), V(0, 1, 0)).T; G = s.gl("spine01"); r = quat(G.T @ T); a = 2 * np.arccos(np.clip(r[0], -1, 1)); e = r[1:] if np.linalg.norm(r[1:]) > 1e-6 else V(0, 1, 0)
        for b, f in (("neck01", .2), ("neck02", .4), ("neck03", .6), ("head", 1.)): s.R[b] = G @ rot(e, a * f)
    def poe(s, b, p): s.T0 = s.T0 + p - s.ps(b)
    def braco(s, l, alvo, polo, dedos, palma, curva=(.2,) * 5, abre=1., ombro=.35):
        """l 'L' ou 'R'. alvo = pulso no mundo; polo = para onde o cotovelo aponta; dedos e palma = direções da mão; curva = 0 aberta, 1 punho (polegar primeiro)"""
        n = lambda b: b + "." + l; S = s.ps(n("upperarm01")); d0 = s.gl("spine01") @ (s.t[n("upperarm02")] - s.h[n("upperarm01")]); q = entre(d0, alvo - S); r = quat(q); a = 2 * np.arccos(np.clip(r[0], -1, 1)); e = r[1:] if np.linalg.norm(r[1:]) > 1e-6 else V(0, 1, 0); G = s.gl("spine01")
        s.R[n("clavicle")] = rot(e, a * ombro * .5) @ G; s.R[n("shoulder01")] = rot(e, a * ombro) @ G; S = s.ps(n("upperarm01"))
        a1, a2, a3 = s.h[n("upperarm01")], s.h[n("lowerarm01")], s.h[n("wrist")]; L1, L2 = np.linalg.norm(a2 - a1), np.linalg.norm(a3 - a2); d = alvo - S; D = min(np.linalg.norm(d), (L1 + L2) * .995); d = un(d); c = (L1 ** 2 + D ** 2 - L2 ** 2) / (2 * L1 * D); p = un(polo - d * (polo @ d)); E = S + d * L1 * c + p * L1 * np.sqrt(max(0, 1 - c * c)); W = S + d * D
        # úmero: leva o plano do cotovelo junto; antebraço: metade da torção da mão
        n0 = un(np.cross(a2 - a1, a3 - a2)); n1 = un(np.cross(E - S, W - E)); Ru = quadro(E - S, n1) @ quadro(a2 - a1, n0).T; s.R[n("upperarm01")] = entre(s.R[n("shoulder01")] @ (a2 - a1), E - S) @ s.R[n("shoulder01")]
        qa, qb = quat(s.R[n("upperarm01")]), quat(Ru); qb = qb if qa @ qb > 0 else -qb; m = un(qa + qb); s.R[n("upperarm01")] = qR(m); s.R[n("upperarm02")] = Ru; Rf = quadro(W - E, n1) @ quadro(a3 - a2, n0).T; s.R[n("lowerarm01")] = Rf
        k = [s.h[n(f"finger{i}-1")] for i in range(1, 6)]; f0 = un((k[2] + k[3]) / 2 - a3); lat0 = un(k[1] - k[4]); p0 = un(np.cross(f0, lat0)); p0 = p0 if p0 @ (s.t[n("finger3-3")] - k[2]) > 0 or True else -p0
        pr = np.mean([s.t[n(f"finger{i}-3")] - k[i - 1] for i in (2, 3, 4, 5)], 0); p0 = p0 if (p0 @ pr) > 0 else -p0; Rm = quadro(dedos, palma) @ quadro(f0, p0).T
        qa, qb = quat(Rf), quat(entre(Rm @ f0, W - E) @ Rm); qb = qb if qa @ qb > 0 else -qb; s.R[n("lowerarm02")] = qR(un(qa + qb)); s.R[n("wrist")] = Rm
        f, pl = un(dedos), un(palma - un(dedos) * (palma @ un(dedos))); lat = np.cross(f, pl); lat = lat if lat @ (Rm @ lat0) > 0 else -lat   # lat aponta do mínimo para o indicador
        for i in range(2, 6):
            ab = np.radians((0, 0, 9, 1, -8, -17)[i] * abre); G = rot(np.cross(f, lat), ab) @ Rm; an = 0
            for j in (1, 2, 3): an += np.radians((62, 84, 58)[j - 1]) * curva[i - 1]; s.R[n(f"finger{i}-{j}")] = rot(np.cross(f, pl), an) @ G
        an = 0; e = un(np.cross(Rm @ (s.t[n("finger1-3")] - s.h[n("finger1-1")]), un(pl * .8 - lat * .9)))
        for j in (1, 2, 3): an += np.radians((22, 38, 45)[j - 1]) * curva[0] - np.radians(12 if j == 1 else 0) * abre; s.R[n(f"finger1-{j}")] = rot(e, an) @ Rm
        return W
    def perna(s, l, alvo, polo):
        n = lambda b: b + "." + l; S = s.ps(n("upperleg01")); a1, a2, a3 = s.h[n("upperleg01")], s.h[n("lowerleg01")], s.h[n("foot")]; L1, L2 = np.linalg.norm(a2 - a1), np.linalg.norm(a3 - a2); d = alvo - S; D = min(np.linalg.norm(d), (L1 + L2) * .995); d = un(d); c = (L1 ** 2 + D ** 2 - L2 ** 2) / (2 * L1 * D); p = un(polo - d * (polo @ d)); E = S + d * L1 * c + p * L1 * np.sqrt(max(0, 1 - c * c)); W = S + d * D
        G = s.gl("root"); A = entre(G @ (a2 - a1), E - S) @ G; s.R[n("upperleg01")] = s.R[n("upperleg02")] = A; s.R[n("lowerleg01")] = s.R[n("lowerleg02")] = entre(A @ (a3 - a2), W - E) @ A
    def pele(s, v=None, M=None):
        v = s.v if v is None else v; M = s.M if M is None else M; Q = []; D = []
        for b in s.ordem: R = s.gl(b); t = s.ps(b) - R @ s.h[b]; q = quat(R); Q.append(q); D.append(.5 * qm(np.r_[0, t], q))
        Q, D = np.array(Q), np.array(D); piv = Q[M.argmax(1)]; sg = np.sign(piv @ Q.T); sg[sg == 0] = 1; W = M * sg; q = W @ Q; d = W @ D; n = np.linalg.norm(q, axis=1, keepdims=True); q /= n; d /= n
        r = q[:, 1:]; w = q[:, :1]; o = v + 2 * np.cross(r, np.cross(r, v) + w * v); t = 2 * (w * d[:, 1:] - d[:, :1] * r + np.cross(r, d[:, 1:])); return o + t
def qR(q):
    w, x, y, z = q; return np.array([[1-2*(y*y+z*z), 2*(x*y-w*z), 2*(x*z+w*y)], [2*(x*y+w*z), 1-2*(x*x+z*z), 2*(y*z-w*x)], [2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)]])

def lr(n, k): return {n.replace("*", "l"): k, n.replace("*", "r"): k}
def ex(n, k): return {"expression/units/caucasian/" + n.replace("*", x): k for x in ("left", "right")} if "*" in n else {"expression/units/caucasian/" + n: k}
def raca(g, c, a, o): return {f"macrodetails/{r}-{g}-young": k for r, k in (("caucasian", c), ("african", a), ("asian", o))}
GRAV = {**raca("female", .34, .33, .33), "macrodetails/universal-female-young-averagemuscle-averageweight": .4, "macrodetails/universal-female-young-maxmuscle-minweight": .8, "macrodetails/proportions/female-young-maxmuscle-minweight-idealproportions": 1.,
        "macrodetails/height/female-young-maxmuscle-averageweight-maxheight": .5, "head/head-oval": .5, **lr("cheek/*-cheek-bones-incr", .7), **lr("cheek/*-cheek-volume-decr", .6), "nose/nose-scale-horiz-decr": .35, "neck/neck-scale-vert-incr": .6, "chin/chin-jaw-drop-decr": .2, "mouth/mouth-lowerlip-volume-incr": .3, "mouth/mouth-upperlip-volume-incr": .3, "mouth/mouth-angles-down": .25, **lr("eyes/*-eye-scale-incr", .35), **ex("eyebrows-*-down", .35), **ex("eye-*-slit", .25)}
PRES = {**raca("male", .22, .22, .11), **raca("female", .15, .15, .15), "head/head-oval": .4, "macrodetails/universal-male-young-maxmuscle-averageweight": 1.45, "torso/torso-vshape-incr": .25, "torso/torso-muscle-dorsi-incr": .4, "macrodetails/proportions/male-young-maxmuscle-averageweight-idealproportions": 1., "macrodetails/height/male-young-maxmuscle-averageweight-maxheight": .5, **lr("cheek/*-cheek-bones-incr", .6), "chin/chin-width-incr": .3, "chin/chin-prominent-incr": .4,
        **ex("eyebrows-*-down", .85), **ex("eyebrows-*-extern-up", .7), **ex("mouth-open", .75), **ex("mouth-retraction", .3), **ex("mouth-upward-retraction", .3), **ex("nose-*-elevation", .35), **ex("nose-*-dilatation", .5), **ex("mouth-depression-retraction", .35), **lr("eyes/*-eye-scale-incr", .4), **lr("cheek/*-cheek-volume-decr", .4), "eyebrows/eyebrows-trans-forward": .5}
