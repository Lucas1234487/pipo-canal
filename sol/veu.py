"""O VÉU (Gravidade) e o SERAFIM (Pressão): uma imagem só. Uso: python3 veu.py pano | python3 veu.py CAMADA ESCALA AMOSTRAS SAIDA.exr
Camadas: veu, serafim, pedras. O véu é tecido simulado sobre a malha; depois o rosto é sugado para dentro de um buraco."""
import math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from figuras import *
from cena3d import abre, area, esfera, P_
from quadros_sol import pega, rq
CACHE = os.environ.get("PANO", "/tmp/sol/pano.npz"); RS = .93; S = 1.5; RM = .60   # RM: raio (no corpo) em que as mãos fecham; menor que o Sol, para os dedos afundarem
CAM = dict(pos=V(.35, -4.6, 6.4), alvo=V(0, 1.45, 0), vert=82.)
def camera(s):
    c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", c); s.collection.objects.link(o); s.camera = o; o.location = P_(CAM["pos"]); o.rotation_euler = (P_(CAM["alvo"]) - o.location).to_track_quat("-Z", "Y").to_euler(); c.sensor_fit = "VERTICAL"; c.angle_y = math.radians(CAM["vert"])
def segura(b, l, Rs, c, dedos, polo, curva, folga, recuo, inc=0., **k):
    """palma encostada no ponto c da esfera; inc inclina a mão para a superfície"""
    c, dedos = un(V(*c)), V(*dedos); f = un(dedos - c * (dedos @ c)); inc = MAO[7]; return dict(l=l, alvo=c * (Rs + folga + .20) - f * recuo * .55 + c * inc * recuo * .5, polo=V(*polo), dedos=un(f - c * inc), palma=un(-c - f * inc), curva=curva, **k)
def dedo(c, l, i, k=.75): n = f"finger{i}-3.{l}"; return c.ps(n) + c.gl(n) @ (c.t[n] - c.h[n]) * k
def corpo(raio=None, folga=0.):
    """mãos fechadas em torno do Sol: cada dedo dobra até a ponta afundar um pouco na superfície. raio = raio do Sol no mundo; folga afasta as mãos"""
    raio = (RS if raio is None else raio) / S; c = Corpo(GRAV); c.R0 = rq(20, 0, 0); c.tronco(34, 0, 0); c.poe("spine01", V(0, 2.75, -2.3)); c.cabeca(V(.05, -.62, .78), V(-.06, 1, .4))
    for l, x in (("R", -1), ("L", 1)):
        k = lambda cv: segura(c, l, raio, (x * MAO[0], MAO[1], MAO[2]), (-x * MAO[3], MAO[4], 1), (x, -.75, -.2), cv, MAO[5] + folga, MAO[6], abre=.55); vs = np.linspace(0, 1.15, 24); D = []
        for v in vs: c.braco(**k((v,) * 5)); D.append([np.linalg.norm(dedo(c, l, i)) for i in range(1, 6)])
        D = np.array(D); alvo = raio * .97 + folga; cv = tuple(float(vs[np.argmin(np.where(np.arange(24) <= np.argmax(D[:, i] < alvo) if (D[:, i] < alvo).any() else True, abs(D[:, i] - alvo), 9))]) for i in range(5)); c.braco(**k(cv)); c.curva = getattr(c, "curva", []) + [(cv, [round(float(np.linalg.norm(dedo(c, l, i)) / raio), 2) for i in range(1, 6)], [round(float(un(dedo(c, l, i)) @ un(CAM["pos"])), 2) for i in range(1, 6)])]
    return c
MAO = (0.95, 0.0, -0.5, 0.1, -0.3, 0.05, 1.3, 0.3)
def pano():
    """solta um lençol pesado sobre a cabeça, os ombros e os braços"""
    s = abre(); c = corpo(); u, f = compacta(c.f["body"]); v = c.pele()[u]; b = malha("corpo", v, f, m_luz("x", (1, 1, 1), 1.)); q = b.modifiers.new("c", "COLLISION"); b.collision.thickness_outer = .05; b.collision.cloth_friction = 12
    H = c.ps("head") + c.gl("head") @ V(0, 1.2, 0); print("cabeça", H); d = .08; x = np.arange(-11.4, 11.4, d); z = np.arange(-7., 4.6, d); X, Z = np.meshgrid(x, z, indexing="ij"); Y = np.full_like(X, H[1] + .95) + .10 * nz3(np.stack([X, 0 * X, Z], -1).reshape(-1, 3), .5, 3).reshape(X.shape); idx = np.arange(X.size).reshape(X.shape); F = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); w = malha("pano", np.stack([X + H[0], Y, Z + H[2]], -1).reshape(-1, 3), F, m_luz("y", (1, 1, 1), 1.)); m = w.modifiers.new("p", "CLOTH"); k = m.settings; k.quality = 7; k.mass = .5; k.air_damping = 1.; k.tension_stiffness = k.compression_stiffness = 25; k.shear_stiffness = 8; k.bending_stiffness = .06; k.tension_damping = k.compression_damping = 8; m.collision_settings.collision_quality = 3; m.collision_settings.distance_min = .03; m.collision_settings.use_self_collision = False; k.effector_weights.gravity = 2.2; N = 85; s.frame_end = N; m.point_cache.frame_end = N; t = time.time()
    for i in range(1, N + 1): s.frame_set(i)
    e = w.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); r = np.zeros(len(e.vertices) * 3, np.float32); e.vertices.foreach_get("co", r); r = r.reshape(-1, 3); r = np.c_[r[:, 0], r[:, 2], -r[:, 1]]; np.savez(CACHE, v=r, f=F, forma=X.shape); print("pano", round(time.time() - t), "s", r.min(0), r.max(0))

def m_marmore(luz=0.):
    """mármore negro: quase preto, veio fino e raro, polido"""
    def k(N):
        co = N("Attribute", _attribute_name="rep").outputs["Vector"]; q = N("TexNoise", Vector=co, Scale=.35, Detail=9., Roughness=.62, Distortion=1.2).outputs[0]; ve = N("MapRange", Value=mt(N, "ABSOLUTE", mt(N, "SUBTRACT", q, .5)), From__Min=0., From__Max=.010, To__Min=1., To__Max=0.).outputs[0]; ma = N("MapRange", Value=N("TexNoise", Vector=co, Scale=.5, Detail=3.).outputs[0], From__Min=.5, From__Max=.68).outputs[0]; x = mt(N, "MULTIPLY", ve, ma); gr = N("TexNoise", Vector=co, Scale=9., Detail=6.).outputs[0]
        b = N("BsdfPrincipled", Base__Color=rampa(N, x, [(0, (.030, .030, .033)), (1, (.30, .29, .27))]), Roughness=mt(N, "ADD", mt(N, "MULTIPLY", gr, .20), .22), Specular__IOR__Level=.6, Normal=N("Bump", Strength=.05, Distance=.02, Height=gr).outputs[0]).outputs[0]; return N("MixShader", i0=atrb(N, "vivo"), i1=N("Emission", Color=(0, 0, 0), Strength=0.).outputs[0], i2=b).outputs[0]
    return mat("marmore", k)
def rosto(c): H = c.gl("head"); return c.ps("head") + H @ V(0, .62, .95), un(H @ V(0, 0, 1) * .55 + V(.03, -.80, .52))
def suga(v, c, r0=.74, alc=2.0, fundo=3.2, fase=0.):
    """o tecido corre para o vazio do rosto: aproxima, gira de leve, afunda e franze em pregas que convergem"""
    C, n = rosto(c); e1 = un(np.cross(V(0, 1, 0), n)); e2 = np.cross(n, e1); p = v - C; a, b, h = p @ e1, p @ e2, p @ n; r = np.hypot(a, b * .86) + 1e-6; th = np.arctan2(b, a); fr = np.exp(-(np.clip(h + .2, None, 0) / .8) ** 2); k = np.exp(-(r / alc) ** 2) * fr
    pr = np.sin(17 * th + fase + 2.2 * np.sin(2 * th + 1) + .8 * r) * .55 + np.sin(31 * th - fase + 3 * np.sin(3 * th)) * .25; giro = .55 * np.exp(-r / 1.1) * fr; rn = r * (1 - .10 * np.exp(-(r / 1.5) ** 2) * fr); hn = h * (1 - k) + k * (.25 - fundo * np.exp(-(r / .72) ** 2)) + pr * k * .15 * np.clip(r / .5, 0, 1); th = th + giro
    q = C + np.outer(rn * np.cos(th), e1) + np.outer(rn * np.sin(th) / .86 * .95, e2) + np.outer(hn, n); return q * fr[:, None] + v * (1 - fr[:, None]), 1 - np.exp(-(r / r0) ** 7) * (h > -2.4)
def luz_rosto(s): C, n = rosto(corpo()); C = C * S; area(s, C + n * 5.5 + V(-1.2, -2.6, 0), C, 900, (1., .74, .42), .8); area(s, C + n * 1.0 + V(-3.4, 2.2, .5), C + n * .3, 500, (.85, .92, 1.), .5)
def barra(v, f, n=160):
    """a borda cortada em degraus vira curva: alisa ao longo dela e acomoda a vizinhança"""
    e = np.sort(np.concatenate([f[:, [i, (i + 1) % 4]] for i in range(4)]), 1); u, k = np.unique(e, axis=0, return_counts=True); b = u[k == 1]; m = len(v); L = lambda q: (lambda A: diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A)(coo_matrix((np.ones(len(q) * 2), (np.r_[q[:, 0], q[:, 1]], np.r_[q[:, 1], q[:, 0]])), (m, m)).tocsr()); B, A = L(b), L(u); ib = np.unique(b); perto = np.zeros(m); perto[ib] = 1
    for _ in range(n): w = B @ v; v = v.copy(); v[ib] = .5 * v[ib] + .5 * w[ib]
    for _ in range(6): perto = np.maximum(perto, .85 * (A @ perto) * 1.6).clip(0, 1)
    g = perto.copy(); g[ib] = 0
    for _ in range(14): v = v + g[:, None] * .7 * (A @ v - v)
    return v
def cena_veu():
    c = corpo(); d = np.load(CACHE); v, viv = suga(d["v"].astype(float), c); m = m_marmore(); C_, n_ = rosto(c); mao_ = np.concatenate([c.pele()[[i for i in range(len(c.v)) if c.M[i, [j for j, b in enumerate(c.ordem) if b.startswith(("finger", "metacarpal", "wrist"))]].sum() > .6]]]); dm = cKDTree(mao_).query(v)[0]; fora = (dm < .40) | ((np.linalg.norm(v, axis=1) < 1.75) & (v[:, 2] > -.35)); d = dict(f=d["f"][~fora[d["f"]].any(1)]); usa = np.unique(d["f"]); mp = np.zeros(len(v), int); mp[usa] = np.arange(len(usa)); v = v[usa]; viv = viv[usa]; d["f"] = mp[d["f"]]; v = barra(v, d["f"]) * S; o = malha("veu", v, d["f"], m, {"rep": v, "vivo": viv}); q = o.modifiers.new("a", "SMOOTH"); q.factor = .5; q.iterations = 5; q = o.modifiers.new("s", "SUBSURF"); q.levels = q.render_levels = 1; q = o.modifiers.new("t", "SOLIDIFY"); q.thickness = .05
    u, f = compacta(c.f["body"]); w = c.M[u][:, [i for i, b in enumerate(c.ordem) if b.startswith(("lowerarm", "wrist", "finger", "metacarpal", "upperarm"))]].sum(1); f = [g for g in f if min(w[i] for i in g) > .5]; p = c.pele()[u] * S; o = malha("maos", p, f, m, {"rep": p, "vivo": np.ones(len(p))}); q = o.modifiers.new("s", "SUBSURF"); q.levels = q.render_levels = 2; return c
def ha_(N, u): return N("MapRange", Value=mt(N, "ABSOLUTE", u), From__Min=0., From__Max=.07, To__Min=1., To__Max=0.).outputs[0]
def m_pena(f):
    """plasma em faixa: riscas que correm no comprimento, haste clara, borda desfiada"""
    def k(N):
        u, t, q = atrb(N, "u"), atrb(N, "t"), atrb(N, "sem"); co = N("CombineXYZ", X=mt(N, "ADD", mt(N, "MULTIPLY", u, 1.1), q), Y=mt(N, "MULTIPLY", t, .9), Z=q).outputs[0]; n = N("TexNoise", Vector=co, Scale=2.2, Detail=5., Roughness=.6, Distortion=.35).outputs[0]; bd = mt(N, "SUBTRACT", 1., mt(N, "POWER", mt(N, "ABSOLUTE", u), 2.)); pt = mt(N, "MULTIPLY", mt(N, "POWER", mt(N, "SUBTRACT", 1., t), .55), 1.); au = mt(N, "ABSOLUTE", u); fim = N("MapRange", Value=t, From__Min=.55, From__Max=1., To__Min=1., To__Max=.35).outputs[0]; ri = N("MapRange", Value=n, From__Min=.35, From__Max=.70).outputs[0]; bo = mt(N, "MULTIPLY", mt(N, "POWER", au, 9.), .62); so = N("MapRange", Value=au, From__Min=.88, From__Max=1., To__Min=1., To__Max=0.).outputs[0]
        x = mt(N, "ADD", mt(N, "ADD", .075, mt(N, "MULTIPLY", mt(N, "POWER", ri, 1.5), .30)), mt(N, "ADD", bo, mt(N, "MULTIPLY", ha_(N, u), .40))); x = mt(N, "MINIMUM", mt(N, "MULTIPLY", mt(N, "MULTIPLY", mt(N, "MULTIPLY", x, fim), so), atrb(N, "bri")), 1.)
        return N("MixShader", i0=mt(N, "MINIMUM", mt(N, "MULTIPLY", x, 2.2), .95), i1=N("BsdfTransparent").outputs[0], i2=N("Emission", Color=rampa(N, x, [(0, (1., .66, .38)), (.25, (1., .84, .62)), (.55, (1., .90, .70)), (1, (1., .97, .90))]), Strength=mt(N, "ADD", mt(N, "MULTIPLY", mt(N, "POWER", x, 1.35), 15. * f), .10)).outputs[0]).outputs[0]
    return mat("pena", k)
def bez(p, t): p = np.array(p, float); t = np.asarray(t)[:, None]; n = len(p) - 1; return sum(math.comb(n, i) * (1 - t) ** (n - i) * t ** i * p[i] for i in range(n + 1))
def asa(n, eixo, d0, d1, comp, mat_, bri=1., lar=.20, frente=V(0, 0, 1), sem=0, curva=.35):
    """eixo = osso da asa (bezier); as penas abrem de d0 (raiz) a d1 (ponta), em três camadas"""
    g = np.random.default_rng(sem); A = []; K, U = 40, 9; t = np.linspace(0, 1, K); u = np.linspace(-1, 1, U); Fs = []; at = dict(u=[], t=[], sem=[], bri=[]); o = 0; pts = []; ra = []; qs = []
    for cam_, (Np, lc, z) in enumerate(((19, 1., 0.), (16, .58, .10), (14, .32, .20))):
        for i in range(Np):
            s_ = ((i + .5) / Np) ** .85; b = bez(eixo, [s_])[0]; d = un(un(V(*d0)) * (1 - s_ ** 1.5) + un(V(*d1)) * s_ ** 1.5); L = lc * comp * (.45 + .75 * math.sin(math.pi * (.18 + .62 * s_))) * g.uniform(.88, 1.1); lat = un(np.cross(frente, d)); tg = un(bez(eixo, [min(1, s_ + .02)])[0] - bez(eixo, [max(0, s_ - .02)])[0]); lat = lat * (1 if lat @ tg > 0 else -1); c = b + np.outer(t * L, d) + np.outer(t ** 2 * L * curva * g.uniform(.7, 1.3), un(tg + d * .4)) + np.outer(np.sin(np.pi * t) * L * .10 + z, frente); w = lar * (.75 + .45 * lc) * (.30 + t) ** .5 * np.sqrt(np.clip(1 - np.clip((t - .62) / .38, 0, 1) ** 2, 0, 1))
            X = c[:, None] + (w[:, None] * u)[..., None] * lat + ((1 - u ** 2) * .05)[None, :, None] * frente + g.normal(0, .015, 3) + frente * .02 * (i % 2); A.append(X.reshape(-1, 3)); idx = np.arange(K * U).reshape(K, U) + o; o += K * U; Fs.append(np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4)); at["u"].append(np.tile(u, K)); at["t"].append(np.repeat(t, U)); at["sem"].append(np.full(K * U, g.uniform(0, 40))); at["bri"].append(np.full(K * U, bri * g.uniform(.65, 1.1) * (1, .95, 1.05)[cam_]))
            for _ in range(6): e = g.uniform(-1, 1); q = c + np.outer(w * e * (1 + t * .8), lat) + np.outer(t ** 3 * L * g.normal(.10, .16), d) ; pts.append(q); ra.append((.003 + .006 * g.random()) * (1 - t) ** .5); qs.append(bri * g.uniform(.1, .55) * (1 - t) ** .6)
    malha(n, np.concatenate(A), np.concatenate(Fs), mat_, {k: np.concatenate(v) for k, v in at.items()}); P = np.array(pts); P = P + redemoinho(P.reshape(-1, 3), .8, 3).reshape(P.shape) * (.05 * t ** 1.5)[None, :, None]; fios(n + "f", P, np.array(ra), bpy.data.materials["fiolux"], {"q": np.array(qs)})
OURO = [(0, (1., .55, .26)), (.4, (1., .80, .54)), (1, (1., .93, .78))]
def m_aro():
    def k(N):
        q = N("TexNoise", Vector=N("CombineXYZ", X=mt(N, "MULTIPLY", atrb(N, "r"), 9.), Y=mt(N, "SINE", atrb(N, "ang")), Z=mt(N, "COSINE", atrb(N, "ang"))).outputs[0], Scale=2., Detail=6., Roughness=.7).outputs[0]; x = N("MapRange", Value=q, From__Min=.40, From__Max=.75).outputs[0]; return N("MixShader", i0=mt(N, "MINIMUM", mt(N, "ADD", x, .55), 1.), i1=N("BsdfTransparent").outputs[0], i2=N("Emission", Color=rampa(N, x, [(0, (.05, .02, .006)), (.5, (1., .72, .42)), (1, (1., .92, .76))]), Strength=mt(N, "ADD", mt(N, "MULTIPLY", x, 1.5), .15)).outputs[0]).outputs[0]
    return mat("aro", k)
def m_olho():
    def k(N):
        x, y = atrb(N, "ex"), atrb(N, "ey"); d = mt(N, "SQRT", mt(N, "ADD", mt(N, "MULTIPLY", x, x), mt(N, "MULTIPLY", y, y))); a = mt(N, "ARCTAN2", y, x); st = N("TexNoise", Vector=N("CombineXYZ", X=mt(N, "COSINE", a), Y=mt(N, "SINE", a), Z=mt(N, "ADD", mt(N, "MULTIPLY", d, .25), atrb(N, "sem"))).outputs[0], Scale=7., Detail=4.).outputs[0]; ir = rampa(N, mt(N, "DIVIDE", d, 2.), [(0, (0, 0, 0)), (.15, (0, 0, 0)), (.18, (1., .86, .62)), (.34, (.72, .60, .44)), (.42, (.02, .012, .006)), (.47, (.62, .52, .40)), (1, (.05, .03, .02))]); bo = atrb(N, "borda"); e = mt(N, "ADD", mt(N, "MULTIPLY", mt(N, "ADD", st, .15), 1.9), mt(N, "MULTIPLY", bo, 3.)); c = N("Mix", _data_type="RGBA", i0=bo, i6=ir, i7=(1., .82, .52)).outputs[2]
        return N("AddShader", i0=N("Emission", Color=c, Strength=e).outputs[0], i1=N("BsdfGlossy", Color=(.25, .25, .25), Roughness=.08).outputs[0]).outputs[0]
    return mat("olho", k)
SER = V(0, -2.75, .7)
def cena_serafim():
    f = 1.; mp = m_pena(f); m_fio("fiolux", OURO, 1.1); C = SER; e = lambda x, *p: [C + V(x * a, b, c) for a, b, c in p]
    for x in (-1, 1):
        asa(f"abre{x}", e(x, (.3, .0, -.7), (1.8, 1.5, -1.0), (3.4, 1.9, -.9), (5.2, 1.0, -.5)), (x * .25, -1, 0), (x * 1., -.35, .1), 2.5, mp, .8, .34, sem=3 + x)
        asa(f"sobe{x}", e(x, (.2, .3, -.3), (1.6, .5, -.3), (2.2, 1.5, -.5), (1.35, 2.35, -.7)), (x * .8, .35, 0), (-x * .30, 1., .0), 1.25, mp, 1., .21, sem=13 + x, curva=.2)
        asa(f"cobre{x}", e(x, (.5, .5, .9), (1.6, .7, 1.0), (1.9, -.6, 1.1), (1.0, -1.9, 1.1)), (x * .5, -.8, .1), (-x * .55, -.85, .1), 1.45, mp, .8, .24, sem=23 + x, curva=.15)
    mo = m_olho(); ma = m_aro(); g = np.random.default_rng(4); pos = CAM["pos"]
    for i, (R, tx, ty, no, th) in enumerate(((1.30, 10, 10, 30, .115), (.98, -30, 38, 24, .095), (.70, 30, -48, 18, .08), (.42, 0, 0, 11, .07))):
        M = rot((0, 1, 0), np.radians(ty)) @ rot((1, 0, 0), np.radians(tx) - .55); na, nr = 240, 7; a = np.linspace(0, 2 * np.pi, na + 1); rr = np.linspace(0, 1, nr); A, Q = np.meshgrid(a, rr)
        for w in (0, 1):   # aro largo e fio de luz
            q = R + (Q - .5) * th * (2.0 if w == 0 else .05) + (0 if w == 0 else th * 1.05); X = np.stack([np.cos(A) * q, np.sin(A) * q, 0 * A], -1).reshape(-1, 3) @ M.T + C; idx = np.arange(nr * (na + 1)).reshape(nr, na + 1); F = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); malha(f"aro{i}{w}", X, F, ma if w == 0 else m_luz(f"fl{i}", (1., .84, .56), 3.), {"r": Q.ravel(), "ang": A.ravel() + i, "bri": np.full(A.size, .55)})
        for j in range(no):
            an = 2 * np.pi * (j + .3 * i + g.uniform(-.16, .16)) / no; c = V(np.cos(an) * R, np.sin(an) * R, .03) @ M.T + C; tg = V(-np.sin(an), np.cos(an), 0) @ M.T; z = un(pos - c); tg = un(tg - z * (tg @ z)); up = np.cross(z, tg); S_ = th * g.uniform(.8, 1.5); x = np.linspace(-1, 1, 41); y = np.linspace(-1, 1, 21); X, Y = np.meshgrid(x, y, indexing="ij"); ab = g.uniform(.75, 1.05); hh = .52 * ab * (1 - abs(X) ** 2.2) ** .85; px, py = X * 1.05, Y * hh; pz = .22 * (1 - X ** 2) * (1 - Y ** 2) ** .5 + .05; P = c + S_ * (px[..., None] * tg + py[..., None] * up + pz[..., None] * z); idx = np.arange(X.size).reshape(X.shape); F = np.stack([idx[:-1, :-1], idx[1:, :-1], idx[1:, 1:], idx[:-1, 1:]], -1).reshape(-1, 4); malha("olho", P.reshape(-1, 3), F, mo, {"ex": (px / .5).ravel(), "ey": (py / .5).ravel(), "borda": sua(.90, 1., np.maximum(abs(Y), abs(X) ** 3)).ravel(), "sem": np.full(X.size, g.uniform(0, 30))})
def cena_pedras():
    """blocos e poeira caindo em espiral para o vazio do rosto"""
    c = corpo(); C, n = rosto(c); C = C * S; g = np.random.default_rng(8); e1 = un(np.cross(V(0, 1, 0), n)); e2 = np.cross(n, e1); m = m_marmore(); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); b = bpy.context.object; bv = np.array([x.co[:] for x in b.data.vertices]); bf = [list(x.vertices) for x in b.data.polygons]; bpy.data.objects.remove(b); V_ = []; F_ = []; o = 0
    def onde(r, a, w): a = a + 2.4 * np.log(np.maximum(r, .1)); return C + np.multiply.outer(r * np.cos(a), e1) + np.multiply.outer(r * np.sin(a), e2) + np.multiply.outer(.35 + .42 * r + w * r, n)
    for i in range(240):
        r = .8 + 5.6 * g.random() ** 1.3; p = onde(r, g.uniform(0, 6.28), g.normal(0, .16)); t = .018 + .15 * g.random() ** 7 * (r / 2.5) + .02 * r * g.random() ** 2; q = bv * g.uniform(.5, 1.3, 3); k = un(g.normal(0, 1, (7, 3))); 
        for d in k: q = q - np.outer(np.clip(q @ d - .55, 0, None), d)   # faces talhadas
        q = q @ rot(g.normal(0, 1, 3), g.uniform(0, 6)).T * t + p; V_.append(q); F_ += [[z + o for z in h] for h in bf]; o += len(q)
    P = np.concatenate(V_); malha("pedras", P, F_, m, {"rep": P, "vivo": np.ones(len(P))}, liso=False)
    K = 40; N = 420; r0 = .6 + 5.0 * g.random(N) ** 1.6; a0 = g.uniform(0, 6.28, N); w = g.normal(0, .14, N); t = np.linspace(0, 1, K); L = g.uniform(.08, .35, N); pts = np.stack([np.stack([onde(np.array([r0[i] * (1 - L[i] * x)]), a0[i], w[i])[0] for x in t]) for i in range(N)]); fios("poeira", pts, (.0025 + .005 * g.random(N) ** 2)[:, None] * np.sin(np.pi * (t * .9 + .05)), m_fio("prata", [(0, (.5, .55, .65)), (1, (1., .97, .92))], .25), {"q": g.uniform(.1, .7, N)[:, None] * np.sin(np.pi * t)})
LUZES = [((-14, 12, -5), (0, 4, -2), 15000, (.84, .90, 1.), 2.5), ((13, 9, -3), (0, 3, -2), 5000, (.80, .88, 1.), 2.)]
def main(camada, esc, am, saida):
    t = time.time(); s = abre(); r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, int(100 * esc); s.cycles.samples = am; camera(s); s.world.node_tree.nodes["Background"].inputs[1].default_value = .12
    esfera(s, "luz_sol", RS, m_luz("sol", (1., .60, .24), 26.), visible_camera=False); esfera(s, "recorte", RS * .998, m_luz("n", (0, 0, 0), 0.), is_holdout=True, visible_diffuse=False, visible_glossy=False, visible_shadow=False)
    if camada == "veu": cena_veu(); luz_rosto(s); area(s, SER + V(0, .3, 1.), V(0, 1.5, 0), 420, (1., .72, .42), 3.); [area(s, *l) for l in LUZES]
    if camada == "serafim": cena_serafim()
    if camada == "pedras": cena_pedras(); [area(s, *l) for l in LUZES]
    r.filepath = saida; bpy.ops.render.render(write_still=True); print(camada, round(time.time() - t), "s")
if __name__ == "__main__": pano() if sys.argv[1] == "pano" else main(sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
