"""As duas figuras, feitas por cima do corpo: GRAVIDADE (lâminas de obsidiana, coroa de anéis, manto de malha) e PRESSÃO (crosta rachada, braços de luz, proeminências).
Tudo é gerado no corpo em repouso e levado para a pose pelos mesmos ossos."""
import numpy as np, bpy
from functools import lru_cache
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix, diags
from scipy.ndimage import map_coordinates, gaussian_filter
from corpo import *
vb = lambda v: np.c_[v[:, 0], -v[:, 2], v[:, 1]]
sua = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))

@lru_cache(None)
def _nz(semente): return gaussian_filter(np.random.default_rng(semente).normal(0, 1, (48,) * 3), 1.1, mode="wrap") * 4.2
def nz3(p, esc=1., semente=0): return map_coordinates(_nz(semente), (np.asarray(p) * esc).T % 48, order=1, mode="grid-wrap")
def redemoinho(p, esc, semente=0):
    e = .15 / esc; o = []; f = lambda q, k: nz3(q, esc, semente + k); d = np.eye(3) * e
    g = [[(f(p + d[j], k) - f(p - d[j], k)) / (2 * e) for j in range(3)] for k in range(3)]; return np.stack([g[2][1] - g[1][2], g[0][2] - g[2][0], g[1][0] - g[0][1]], 1) / esc

def compacta(f): u = np.unique([i for q in f for i in q]); mp = np.zeros(u.max() + 1, int); mp[u] = np.arange(len(u)); return u, [[int(mp[i]) for i in dict.fromkeys(q)] for q in f]
def malha(n, v, f, mat, atr={}, liso=True, col=None):
    m = bpy.data.meshes.new(n); m.from_pydata(vb(v), [], f if isinstance(f, list) else f.tolist()); (m.shade_smooth if liso else m.shade_flat)()
    for k, a in atr.items():
        a = np.asarray(a, np.float32); t = "FLOAT" if a.ndim == 1 else "FLOAT_VECTOR"; q = m.attributes.new(k, t, "POINT"); q.data.foreach_set("value" if a.ndim == 1 else "vector", a.ravel())
    m.materials.append(mat); o = bpy.data.objects.new(n, m); (col or bpy.context.scene.collection).objects.link(o); return o
def divide(v, f, n):
    """catmull-clark pelo Blender; a mesma malha em outra pose dá a mesma ordem de pontos"""
    m = bpy.data.meshes.new("t"); m.from_pydata(v, [], f); o = bpy.data.objects.new("t", m); bpy.context.scene.collection.objects.link(o); q = o.modifiers.new("s", "SUBSURF"); q.levels = n; q.boundary_smooth = "PRESERVE_CORNERS"; dg = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(dg).to_mesh(); r = np.zeros(len(e.vertices) * 3, np.float32); e.vertices.foreach_get("co", r); fs = np.zeros(len(e.loops), np.int32); e.loops.foreach_get("vertex_index", fs); bpy.data.objects.remove(o); return r.reshape(-1, 3).astype(float), fs.reshape(-1, 4)
def normais(v, f): f = np.asarray(f); a = np.cross(v[f[:, 2]] - v[f[:, 0]], v[f[:, 3]] - v[f[:, 1]]); n = np.zeros_like(v); [np.add.at(n, f[:, i], a) for i in range(4)]; return un(n)
def fios(n, pts, raio, mat, atr, col=None):
    """fios: pts (n, k, 3), raio (n, k), atr nome -> (n, k). Tubos de 4 lados, baratos"""
    N, K = pts.shape[:2]; T = un(np.gradient(pts, axis=1)); a = un(np.cross(T, V(.31, .22, .92))); b = np.cross(T, a); an = np.arange(4) * np.pi / 2; q = pts[:, :, None] + raio[:, :, None, None] * (np.cos(an)[:, None] * a[:, :, None] + np.sin(an)[:, None] * b[:, :, None]); idx = np.arange(N * K * 4).reshape(N, K, 4); j = np.roll(idx, -1, 2); F = np.stack([idx[:, :-1], j[:, :-1], j[:, 1:], idx[:, 1:]], -1).reshape(-1, 4)
    return malha(n, q.reshape(-1, 3), F, mat, {k: np.repeat(x.reshape(-1), 4) for k, x in atr.items()}, True, col)

# ---------------------------------------------------------------- materiais
def mat(n, faz):
    m = bpy.data.materials.new(n); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); s = t.nodes.new("ShaderNodeOutputMaterial"); N = lambda k, **p: _no(t, k, p); t.links.new(faz(N), s.inputs[0]); return m
def _no(t, k, p):
    n = t.nodes.new("ShaderNode" + k)
    for a, v in p.items():
        if a[0] == "_": setattr(n, a[1:], v); continue
        i = n.inputs[int(a[1:])] if a[0] == "i" and a[1:].isdigit() else n.inputs[a.replace("__", " ")]
        if hasattr(v, "is_output") or isinstance(v, bpy.types.NodeSocket): t.links.new(v, i)
        else: i.default_value = (*v, 1) if isinstance(v, tuple) and len(v) == 3 and i.type == "RGBA" else v
    return n
atrb = lambda N, n: N("Attribute", _attribute_name=n).outputs["Fac"]
mt = lambda N, op, a, b=0.: N("Math", _operation=op, i0=a, i1=b).outputs[0]
def rampa(N, x, cores):
    r = N("ValToRGB", i0=x); e = r.color_ramp.elements
    while len(e) < len(cores): e.new(.5)
    for q, (p, c) in zip(e, cores): q.position = p; q.color = (*c, 1)
    return r.outputs[0]
def m_obsidiana(f):
    def k(N):
        co = N("Attribute", _attribute_name="rep").outputs["Vector"]; a = N("TexNoise", Vector=co, Scale=2.2, Detail=6.).outputs[0]; v = atrb(N, "tom"); r = mt(N, "ADD", mt(N, "MULTIPLY", a, .22), .07); fr = N("LayerWeight", Blend=.35).outputs["Facing"]; e = mt(N, "ADD", mt(N, "MULTIPLY", mt(N, "POWER", fr, 3.), .35 * f), mt(N, "MULTIPLY", atrb(N, "fio"), 1.6 * f)); c = rampa(N, v, [(0, (.006, .008, .014)), (.7, (.016, .02, .034)), (1, (.05, .06, .10))])
        return N("BsdfPrincipled", Base__Color=c, Metallic=.35, Roughness=r, Coat__Weight=1., Coat__Roughness=.06, Emission__Color=(.10, .30, 1.), Emission__Strength=e).outputs[0]
    return mat("obsidiana", k)
def m_pedra(f):
    """corpo sob as lâminas (luz azul) e partes à mostra: rosto e mãos em basalto polido com fissuras finas"""
    def k(N):
        co = N("Attribute", _attribute_name="rep").outputs["Vector"]; nu = atrb(N, "nua"); q = N("TexNoise", Vector=co, Scale=1.6, Detail=5.).outputs[1]; w = N("VectorMath", _operation="MULTIPLY_ADD", i0=q, i1=(.35,) * 3, i2=co).outputs[0]; vo = N("TexVoronoi", _feature="DISTANCE_TO_EDGE", Vector=w, Scale=1.5).outputs[0]; fis = N("MapRange", Value=vo, From__Min=.0, From__Max=.016, To__Min=1., To__Max=0.).outputs[0]; ma = N("MapRange", Value=N("TexNoise", Vector=co, Scale=.9, Detail=2.).outputs[0], From__Min=.50, From__Max=.62).outputs[0]
        e1 = mt(N, "MULTIPLY", mt(N, "MULTIPLY", mt(N, "MULTIPLY", fis, ma), atrb(N, "longe")), 5. * f); e0 = mt(N, "MULTIPLY", mt(N, "POWER", N("TexNoise", Vector=co, Scale=1.1, Detail=3.).outputs[0], 2.), 13. * f); e = N("Mix", i0=nu, i2=e0, i3=e1).outputs[0]; gr = N("TexNoise", Vector=co, Scale=26., Detail=4.).outputs[0]; b = N("Bump", Strength=.10, Distance=.03, Height=gr).outputs[0]
        return N("BsdfPrincipled", Base__Color=(.105, .125, .185), Metallic=.15, Roughness=mt(N, "ADD", mt(N, "MULTIPLY", gr, .22), .28), Coat__Weight=.6, Coat__Roughness=.18, Normal=b, Emission__Color=(.09, .30, 1.), Emission__Strength=e).outputs[0]
    return mat("pedra", k)
def m_luz(n, cor, forca): return mat(n, lambda N: N("Emission", Color=cor, Strength=forca).outputs[0])
def m_anel(f):
    """disco de acreção: riscas finas ao longo do giro, um lado mais claro (o que vem para nós)"""
    def k(N):
        r, a, b = atrb(N, "r"), atrb(N, "ang"), atrb(N, "bri"); co = N("CombineXYZ", X=mt(N, "MULTIPLY", r, 26.), Y=mt(N, "SINE", a), Z=mt(N, "COSINE", a)).outputs[0]; q = N("TexNoise", Vector=co, Scale=1.0, Detail=7., Roughness=.72, Distortion=.4).outputs[0]; d = mt(N, "MULTIPLY", N("MapRange", Value=q, From__Min=.36, From__Max=.74).outputs[0], mt(N, "MULTIPLY", mt(N, "SINE", mt(N, "MULTIPLY", r, 3.1416)), b)); c = rampa(N, r, [(0, (1., .97, .9)), (.25, (.42, .68, 1.)), (.7, (.08, .22, 1.)), (1, (.10, .06, .6))]); al = N("ClampFactor") if False else mt(N, "MINIMUM", mt(N, "MULTIPLY", d, 1.7), 1.)
        return N("MixShader", i0=al, i1=N("BsdfTransparent").outputs[0], i2=N("Emission", Color=c, Strength=mt(N, "MULTIPLY", mt(N, "ADD", d, .15), 9. * f)).outputs[0]).outputs[0]
    return mat("anel", k)
def m_manto(f, base=(.010, .016, .05), pelo=.7):
    """tecido escuro com a malha do espaço-tempo acesa; some na barra"""
    def k(N):
        def linha(x, n, w): z = mt(N, "ABSOLUTE", mt(N, "SUBTRACT", mt(N, "FRACT", mt(N, "MULTIPLY", x, n)), .5)); return N("MapRange", Value=z, From__Min=.5 - w, From__Max=.5).outputs[0]
        u, v, al, on = [atrb(N, n) for n in ("u", "v", "al", "onda")]; g = mt(N, "MAXIMUM", linha(u, 46., .035), linha(v, 40., .04)); g = mt(N, "ADD", mt(N, "POWER", g, 1.4), mt(N, "MULTIPLY", mt(N, "MAXIMUM", linha(u, 46., .16), linha(v, 40., .18)), .07)); e = mt(N, "MULTIPLY", g, mt(N, "ADD", .5 * f, mt(N, "MULTIPLY", on, 3.2 * f)))
        c = N("Mix", _data_type="RGBA", i0=mt(N, "MINIMUM", on, 1.), i6=(.05, .20, 1.), i7=(.55, .80, 1.)).outputs[2]; t = N("BsdfPrincipled", Base__Color=base, Roughness=.42 if pelo > .5 else .75, Specular__IOR__Level=.5 if pelo > .5 else .12, Sheen__Weight=pelo, Sheen__Roughness=.35, Sheen__Tint=(.25, .45, 1.), Emission__Color=c, Emission__Strength=e).outputs[0]
        return N("MixShader", i0=al, i1=N("BsdfTransparent").outputs[0], i2=t).outputs[0]
    return mat("manto", k)
FOGO = [(0, (.42, .04, .003)), (.30, (1., .22, .022)), (.62, (1., .50, .10)), (1, (1., .85, .54))]
def m_crosta(f):
    def k(N):
        co = N("Attribute", _attribute_name="rep").outputs["Vector"]; b, h = atrb(N, "brasa"), atrb(N, "calor"); q = N("TexNoise", Vector=co, Scale=3., Detail=7., Roughness=.6).outputs[0]; x = mt(N, "MULTIPLY", b, mt(N, "ADD", mt(N, "MULTIPLY", q, .9), .45)); c = rampa(N, mt(N, "MINIMUM", x, 1.), FOGO); fc = N("LayerWeight", Blend=.5).outputs["Facing"]; so = mt(N, "SUBTRACT", 1., mt(N, "MULTIPLY", mt(N, "MULTIPLY", mt(N, "MINIMUM", mt(N, "MULTIPLY", fc, 1.5), 1.), h), .72)); e = mt(N, "MULTIPLY", mt(N, "MULTIPLY", mt(N, "POWER", x, 1.8), mt(N, "ADD", 7. * f, mt(N, "MULTIPLY", h, -.4 * f))), so); bp = N("Bump", Strength=.55, Distance=.05, Height=N("TexNoise", Vector=co, Scale=9., Detail=8.).outputs[0]).outputs[0]
        cb = rampa(N, q, [(.3, (.018, .010, .008)), (.6, (.07, .032, .018)), (.8, (.22, .10, .04))]); b_ = N("BsdfPrincipled", Base__Color=N("Mix", _data_type="RGBA", i0=atrb(N, "rosto"), i6=cb, i7=(.30, .15, .07)).outputs[2], Metallic=.2, Roughness=.42, Normal=bp, Emission__Color=c, Emission__Strength=e).outputs[0]; return N("MixShader", i0=atrb(N, "some"), i1=N("BsdfTransparent").outputs[0], i2=b_).outputs[0]
    return mat("crosta", k)
def m_braco_luz(f):
    """carne de luz: fios correndo ao longo do braço, borda acesa, meio quase vazio"""
    def k(N):
        co = N("Attribute", _attribute_name="fl").outputs["Vector"]; al = atrb(N, "al"); fr = N("LayerWeight", Blend=.5).outputs["Facing"]; q = N("TexNoise", Vector=co, Scale=2.2, Detail=6., Roughness=.62, Distortion=.35).outputs[0]; ve = N("MapRange", Value=mt(N, "ABSOLUTE", mt(N, "SUBTRACT", q, .5)), From__Min=0., From__Max=.055, To__Min=1., To__Max=0.).outputs[0]; bo = mt(N, "POWER", fr, 1.7); x = mt(N, "MINIMUM", mt(N, "ADD", mt(N, "ADD", bo, mt(N, "MULTIPLY", mt(N, "POWER", ve, 1.5), .26)), .05), 1.)
        return N("MixShader", i0=mt(N, "MULTIPLY", mt(N, "MINIMUM", mt(N, "ADD", mt(N, "MULTIPLY", x, 1.0), .16), .92), al), i1=N("BsdfTransparent").outputs[0], i2=N("Emission", Color=rampa(N, x, [(0, (1., .30, .04)), (.4, (1., .52, .13)), (1, (1., .86, .58))]), Strength=mt(N, "MULTIPLY", mt(N, "ADD", mt(N, "POWER", x, 1.6), .13), 9. * f)).outputs[0]).outputs[0]
    return mat("luzbraco", k)
def m_fio(n, cores, f):
    """apagando, o fio fica transparente em vez de escuro"""
    return mat(n, lambda N: N("MixShader", i0=mt(N, "MINIMUM", mt(N, "MULTIPLY", mt(N, "POWER", atrb(N, "q"), 1.3), .85), 1.), i1=N("BsdfTransparent").outputs[0], i2=N("Emission", Color=rampa(N, mt(N, "ADD", mt(N, "MULTIPLY", atrb(N, "q"), .62), .20), cores), Strength=mt(N, "ADD", mt(N, "MULTIPLY", atrb(N, "q"), 3.2 * f), .9 * f)).outputs[0]).outputs[0])

# ---------------------------------------------------------------- GRAVIDADE
def lapso(v, f, idx, n):
    """alisa só os pontos de idx"""
    viz = {i: set() for i in idx}
    for q in f:
        for a, b in zip(q, q[1:] + q[:1]):
            if a in viz: viz[a].add(b)
            if b in viz: viz[b].add(a)
    for _ in range(n): v[idx] = np.array([v[list(viz[i])].mean(0) for i in idx]) * .6 + v[idx] * .4

class Gravidade:
    def __init__(s, semente=3):
        s.c = c = Corpo(GRAV); rng = np.random.default_rng(semente); f = c.f["body"]; iw = {b: i for i, b in enumerate(c.ordem)}; W = lambda *n: c.M[:, [i for b, i in iw.items() if b.split(".")[0].rstrip("0123456789-") in n]].sum(1)
        uso = np.unique([i for q in f for i in q]); br = [i for i in uso if W("breast")[i] > .25]; lapso(c.v, f, br, 26); s.u, s.f = compacta(f); v = c.v[s.u]; n = normais(v, np.array([q if len(q) == 4 else q + q[-1:] for q in s.f])); M = c.M[s.u]
        d = np.array([un(c.t[b] - c.h[b]) for b in c.ordem])
        for b, i in iw.items():
            r = b.split(".")[0]
            if r.startswith(("spine", "root", "breast", "pelvis", "neck")): d[i] = V(0, -1, 0)
            elif r.startswith(("clavicle", "shoulder")): d[i] = un(V(.55 * np.sign(c.h[b][0]), -.6, 0))
            elif M[:, i].any() and (r in ("head", "jaw") or r[:4] in ("levator"[:4], "oris", "orbi", "ocul", "riso", "temp", "spec", "tong")): d[i] = un(V(0, .45, -1.))
        fl = M @ d; ey = (c.h["eye.L"] + c.h["eye.R"]) / 2; s.olho = ey; cab = W("head", "jaw", "levator", "oris", "orbicularis", "oculi", "risorius", "temporalis", "special", "tongue", "eye")[s.u]; p = v - ey
        # linha do cabelo e da mandíbula: arco em volta do rosto
        rosto = (cab > .5) & (p[:, 2] > -1.15 + .25 * np.clip(-p[:, 1], 0, 1)) & (p[:, 1] < .72 - .55 * (p[:, 0] / .75) ** 2)
        ore = (cab > .5) & (abs(p[:, 0]) > .62) & (p[:, 2] < -.75); rosto &= ~ore; ded = W("finger", "metacarpal", "wrist")[s.u] > .35; nua = np.maximum(sua(.0, .1, rosto * 1.), ded * 1.); s.nua = nua; T = cKDTree(v)
        ok = ~rosto & (W("finger")[s.u] < .3) & (W("foot", "toe")[s.u] < .5); esp = np.where(cab > .5, .24, np.where(ded, .17, np.where(W("neck")[s.u] > .4, .24, np.where(W("lowerarm", "upperarm")[s.u] > .5, .40, .52)))); ordem = rng.permutation(np.where(ok)[0]); livre = np.ones(len(v), bool); sem = []
        for i in ordem:
            if livre[i]: sem.append(i); livre[T.query_ball_point(v[i], esp[i])] = False
        sem = np.array(sem); K = len(sem); L = esp[sem] * rng.uniform(2.3, 3.0, K); lar = esp[sem] * rng.uniform(.80, 1.05, K); ls = np.where((W("upperarm", "shoulder", "clavicle")[s.u][sem] > .5) & (v[sem, 1] > c.h["upperarm01.L"][1] - .9), 1., 0.); lift = rng.uniform(.06, .12, K) * (esp[sem] / .3) + ls * rng.uniform(.05, .8, K) ** 1.5; L = L * (1 + ls * 1.1); lar = lar * (1 + .25 * ls); topo = (cab[sem] > .5) & (p[sem, 1] > .2); L = np.where(topo, L * rng.uniform(1.3, 2.3, K), L); lift = np.where(topo, lift * 1.3 + .05, lift)
        ns, S = 9, np.linspace(0, 1, 9); cen = v[sem].copy(); P = []; Nn = []; D = []
        for k in range(ns):
            _, j = T.query(cen, 5); w = 1 / (np.linalg.norm(v[j] - cen[:, None], axis=2) + .02); w /= w.sum(1, keepdims=True); nn = un((n[j] * w[..., None]).sum(1)); q = (v[j] * w[..., None]).sum(1); cen = cen - nn * ((cen - q) * nn).sum(1, keepdims=True); dd = (fl[j] * w[..., None]).sum(1); dd = un(dd - nn * (dd * nn).sum(1, keepdims=True)); P.append(cen.copy()); Nn.append(nn); D.append(dd); cen = cen + dd * (L / (ns - 1))[:, None]
        P, Nn, D = [np.stack(x, 1) for x in (P, Nn, D)]; la = np.cross(D, Nn); w = lar[:, None] * np.clip(S / .18 + .35, 0, 1) * (1 - S ** 2.6) ** .9; h = .02 + lift[:, None] * S ** 1.6; cr = (.16 * lar)[:, None] * (1 - S ** 4); js = np.array([-1, -.5, 0, 0, .5, 1]); X = P[:, :, None] + la[:, :, None] * (w[:, :, None] * js)[..., None] + Nn[:, :, None] * (h[:, :, None] + cr[:, :, None] * (1 - abs(js)) * 1.6 - .28 * (w[:, :, None] * js) ** 2 / np.maximum(lar[:, None, None], .1))[..., None]
        idx = np.arange(K * ns * 6).reshape(K, ns, 6); F = [np.stack([idx[:, :-1, a], idx[:, :-1, a + 1], idx[:, 1:, a + 1], idx[:, 1:, a]], -1).reshape(-1, 4) for a in (0, 1, 3, 4)]; s.lf = np.concatenate(F); s.lv = X.reshape(-1, 3); s.lM = np.repeat(M[sem], ns * 6, 0); s.tom = np.repeat(rng.random(K), ns * 6); s.fio = (np.broadcast_to((abs(js) == 1) * 1., (K, ns, 6)) * rng.random((K, 1, 1)) ** 2).reshape(-1)
        s.v = v; print("lâminas", K); per = W('upperleg', 'lowerleg', 'foot', 'toe')[s.u]; s.f = [q for q in s.f if max(per[i] for i in q) < .8]; pl = np.repeat(per[sem] < .6, ns * 6); s.lf = s.lf[pl[s.lf[:, 0]]]
    def monta(s, f=1., olho=1., anel=1., gira=0.):
        c = s.c; o = malha("g_corpo", c.pele(s.v, c.M[s.u]), s.f, m_pedra(f), {"rep": s.v, "nua": s.nua, "longe": sua(.55, .95, np.linalg.norm((s.v - s.olho + V(0, .55, 0)) * V(1, .8, .5), axis=1))}); q = o.modifiers.new("s", "SUBSURF"); q.levels = q.render_levels = 2
        l = malha("g_laminas", c.pele(s.lv, s.lM), s.lf, m_obsidiana(f), {"rep": s.lv, "tom": s.tom, "fio": s.fio}); q = l.modifiers.new("s", "SOLIDIFY"); q.thickness = .035; q.offset = -1; so = c.pele()
        for e in ("helper-l-eye", "helper-r-eye"): u, g = compacta(c.f[e]); malha("g_" + e, so[u], g, m_luz("olho_g", (.45, .75, 1.), 14. * olho))
        # coroa: anéis de acreção inclinados em volta da cabeça, e um arco de luz dobrada por trás
        H = c.gl("head"); C = c.ps("head") + H @ (s.olho - c.h["head"] + V(0, .55, -1.05)); mat_ = m_anel(anel)
        for i, (r0, r1, tx, tz, b, dz) in enumerate(((1.62, 2.75, -13, 15, 1.15, .28), (2.5, 3.9, -17, 9, .6, .3), (1.75, 2.45, -80, 8, .95, -.35), (2.5, 2.62, -80, 8, .9, -.35))):
            nr, na = 6, 180; a = np.linspace(0, 2 * np.pi, na + 1); r = np.linspace(0, 1, nr); A, R = np.meshgrid(a, r); q = (r0 + (r1 - r0) * R); X = np.stack([np.cos(A) * q, 0 * A, np.sin(A) * q], -1).reshape(-1, 3) @ (rot((0, 0, 1), np.radians(tz)) @ rot((1, 0, 0), np.radians(tx))).T + V(0, dz, 0); idx = np.arange(nr * (na + 1)).reshape(nr, na + 1); F = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4)
            malha(f"g_anel{i}", X @ H.T + C, F, mat_, {"r": R.ravel(), "ang": (A + gira * (1 + i * .3)).ravel() + i, "bri": (b * (.75 + .55 * np.cos(A - 2.6))).ravel()})
        return C
    def saia(s, f, comp=9., abre=1., vento=V(0, 0, 0), onda=.3, fase=0.):
        """o manto fecha na cintura e cai em pregas, no lugar das pernas"""
        c = s.c; G = c.gl("root"); C = c.ps("spine05") + G @ V(0, .3, .05); U, N = 300, 200; a = np.linspace(0, 2 * np.pi, U); v = np.linspace(0, 1, N); A, W_ = np.meshgrid(a, v, indexing="ij"); pr = np.sin(11 * A + 1.3 * np.sin(2 * A) + 1.5 * W_) * .6 + np.sin(23 * A + 2.) * .3; r = 1. + (1.1 * W_ ** .55 + 2.6 * W_ ** 1.5) * abre; r = r * (1 + pr * (.03 + .17 * W_ ** .7)); X = np.stack([np.cos(A) * r * 1.28, -W_ * comp + 0 * A, np.sin(A) * r * .98], -1).reshape(-1, 3) @ G.T + C + np.outer(W_.ravel() ** 1.7, vento); X = X + redemoinho(X, .22, 4) * .5 * W_.reshape(-1, 1); idx = np.arange(U * N).reshape(U, N); F = np.stack([idx[:-1, :-1], idx[1:, :-1], idx[1:, 1:], idx[:-1, 1:]], -1).reshape(-1, 4); al = 1 - sua(.45, 1., W_.ravel() + .18 * nz3(X, .7, 8)); return malha("saia", X, F, m_manto(f), {"u": A.ravel() / 6.2832 * .7, "v": W_.ravel() * .8, "al": al, "onda": onda * sua(.1, 1., W_.ravel())})
    def manto(s, f, pontas, sol=V(0, 0, 0), Rs=2.6, onda=0., rasgo=0., amp=1., col=None, fase=0., afunda=1.):
        """superfície que nasce nos ombros e se abre até as pontas (curva de controle no mundo); onda = frentes em volta do Sol; rasgo = buracos"""
        c = s.c; e, d, nu_ = c.ps("upperarm01.R"), c.ps("upperarm01.L"), c.ps("neck01"); G = c.gl("spine01"); tr = G @ V(0, 0, -1); cima = G @ V(0, 1, 0); U, Vv = 420, 300; u = np.linspace(-1, 1, U); v = np.linspace(0, 1, Vv)
        ini = np.where(u[:, None] < 0, nu_ + (e - nu_) * abs(u[:, None]) ** .8, nu_ + (d - nu_) * abs(u[:, None]) ** .8) + tr * (.55 + .5 * (1 - u[:, None] ** 2)) + cima * (.35 + .25 * (1 - u[:, None] ** 2)); pt = np.array(pontas, float); k = np.linspace(-1, 1, len(pt)); from_ = lambda x: np.stack([np.interp(x, k, pt[:, i]) for i in range(3)], 1); fim = gaussian_filter(from_(u), (18, 0), mode="nearest"); X = ini[:, None] + (fim - ini)[:, None] * v[None, :, None] ** 1.15
        U_, V_ = np.meshgrid(u, v, indexing="ij"); X = X + (tr * 1.6 + cima * .9) * (np.sin(np.pi * V_ ** .7) * 1.)[..., None]; lon = np.linalg.norm(fim - ini, axis=1)[:, None]; do = np.zeros_like(U_)
        for q, a, sm in ((7, .55, 1), (13, .32, 2), (29, .12, 3)): do += a * np.sin(q * np.pi * (U_ + .10 * np.sin(3 * V_ + sm + fase)) + 2.2 * np.sin(2.4 * V_ + sm) + sm * 1.7)
        P = X.reshape(-1, 3); do = do * (V_ ** .75) * (.35 + .09 * lon) * amp + nz3(P, .35, 5).reshape(U_.shape) * V_ * .7 * amp; X = X + do[..., None] * (V(0, .15, 1.)); r = np.linalg.norm((X - sol) * V(1, 1, .5), axis=-1); X = X - V(0, 0, 1) * (afunda * 5. / (1 + (r / (Rs * 1.25)) ** 2))[..., None]
        on = np.zeros_like(r)
        if onda: fr = np.sin((r - Rs) * 2.3 - fase * 6.28); on = np.clip(fr, 0, 1) ** 3 * np.exp(-(r - Rs).clip(0) / 9) * onda; X = X + (X - sol) / r[..., None] * (on * .55)[..., None] + V(0, 0, 1) * (on * .8)[..., None]
        al = 1 - sua(.80, 1., V_ + .10 * nz3(P, .6, 7).reshape(U_.shape)); al = al * sua(0, .02, V_ + .01)
        if rasgo: n = nz3(X.reshape(-1, 3) * V(1, .45, .6), .8, 9).reshape(U_.shape); al = al * sua(-.12, .02, n + 1.5 - rasgo * 2.2 * sua(.15, .8, V_)); on = on + np.exp(-(np.clip(n + 1.5 - rasgo * 2.2 * sua(.15, .8, V_), 0, 9) / .12) ** 2) * 1.2 * sua(.15, .3, V_)
        idx = np.arange(U * Vv).reshape(U, Vv); F = np.stack([idx[:-1, :-1], idx[1:, :-1], idx[1:, 1:], idx[:-1, 1:]], -1).reshape(-1, 4); return malha("manto", X.reshape(-1, 3), F, m_manto(f), {"u": U_.ravel(), "v": V_.ravel() ** .8, "al": al.ravel(), "onda": on.ravel()}, True, col)

def poco(f, y0, prof, Rs, raio=16., onda=1., fase=0., centro=V(0, 0, 0)):
    """a malha do espaço-tempo vista de cima: afunda onde está a massa"""
    U, N = 360, 220; a = np.linspace(0, 2 * np.pi, U); q = np.linspace(0, 1, N) ** 1.8 * raio + .02; A, R = np.meshgrid(a, q, indexing="ij"); on = np.clip(np.sin(R * 1.9 - fase * 6.28), 0, 1) ** 4 * np.exp(-R / 9) * onda * sua(Rs, Rs * 2.5, R); y = y0 - prof / np.sqrt(1 + (R / (Rs * 1.1)) ** 2) + .45 * on; X = np.stack([R * np.cos(A), y, R * np.sin(A)], -1).reshape(-1, 3) + centro; idx = np.arange(U * N).reshape(U, N); F = np.stack([idx[:-1, :-1], idx[1:, :-1], idx[1:, 1:], idx[:-1, 1:]], -1).reshape(-1, 4)
    return malha("poco", X, F, m_manto(f, (.002, .004, .014), .12), {"u": A.ravel() / 6.2832 * 1.2, "v": np.log(R.ravel() / Rs + .15) * .62 + 3, "al": 1 - sua(.55, 1., R.ravel() / raio), "onda": (on + .8 * np.exp(-(R / (Rs * 1.6)) ** 2)).ravel()})

# ---------------------------------------------------------------- PRESSÃO
class Pressao:
    def __init__(s, semente=5, niveis=3):
        s.c = c = Corpo(PRES); s.rng = rng = np.random.default_rng(semente); f = c.f["body"]; s.u, s.f = compacta(f); s.niveis = niveis; s.v = c.v[s.u]; r, s.F = divide(s.v, s.f, niveis); s.r = r; iw = {b: i for i, b in enumerate(c.ordem)}; W = lambda *n: c.M[s.u][:, [i for b, i in iw.items() if b.split(".")[0].rstrip("0123456789-") in n]].sum(1); eixo = np.array([un(c.t[b] - c.h[b]) if b.startswith(('upper', 'lower', 'finger', 'meta', 'wrist')) else V(0, 1, 0) * (.6 if not b.startswith('neck') else 0) for b in c.ordem])
        s.eixo = eixo; T = cKDTree(s.v); d, j = T.query(r, 4); w = 1 / (d + .02); w /= w.sum(1, keepdims=True); I = lambda a: (a[j] * w).sum(1); s.pesos_ = (j, w); mao = I(W("finger", "metacarpal", "wrist")); ant = I(W("lowerarm")); cab = I(W("head", "jaw", "levator", "oris", "orbicularis", "oculi", "risorius", "temporalis", "special", "tongue", "eye")); s.cab = cab
        cor = c.ps("spine01") * V(0, 1, 1) + V(0, -.6, 1.2); cl = np.exp(-(np.linalg.norm(r - cor, axis=1) / 1.35) ** 2); ey = (c.h["eye.L"] + c.h["eye.R"]) / 2; s.olho = ey; p = r - ey; rosto = sua(.4, .7, cab) * sua(-1.3, -.8, p[:, 2]) * (1 - sua(.7, 1.1, p[:, 1])); topo = sua(.4, .8, cab) * sua(.5, 1.2, p[:, 1]); s.rosto = rosto; s.calor = calor = np.clip(.26 + .75 * mao + .35 * ant + .48 * cl + .6 * topo, 0, 1); ex_ = c.M[s.u] @ eixo; ex_ = np.stack([I(ex_[:, k]) for k in range(3)], 1); s.fl = r - ex_ * (r * ex_).sum(1, keepdims=True) * .62; wp = s.fl + np.stack([nz3(r, .8, k) for k in (1, 2, 3)], 1) * .20 + np.stack([nz3(r, 2.6, k) for k in (1, 2, 3)], 1) * .05
        def cel(e, sm): g = np.random.default_rng(sm); q = s.fl[g.permutation(len(r))[:int(len(r) * .3)]]; liv = np.ones(len(q), bool); t = cKDTree(q); o = []; [(o.append(i), liv.__setitem__(t.query_ball_point(q[i], e), False)) for i in range(len(q)) if liv[i]]; t = cKDTree(q[o]); d, j = t.query(wp, 2); return d[:, 1] - d[:, 0], g.random(len(o))[j[:, 0]]
        a, ha = cel(.55, 1); b, hb = cel(.20, 2); mq = sua(-.35, .55, nz3(r, .55, 12) + .9 * (calor - .25)); fina = np.clip(rosto + .8 * mao, 0, 1); la = (.045 * (1 - fina) + .010 + .16 * calor * (1 - rosto)) * (.62 + .6 * mq); lb = (.008 + .045 * calor * (1 - rosto)) * (.35 + .8 * mq); pa, pb = sua(la * .35, la * 1.3, a), sua(lb * .3, lb * 1.3, b); some = sua(.55, .9, calor + .45 * (hb - .5) + .25 * nz3(r, 1.4, 13)) * (1 - rosto); lig = sua(.35, .8, ha + calor * .5); placa = (pa * (1 - fina) + fina * (1 - (1 - pa) * .55)) * (1 - lig * (1 - pb) * .75); placa = placa * (1 - some * .85)
        nr = normais(r, s.F); ii = np.concatenate([s.F[:, k] for k in range(4)]); jj = np.concatenate([s.F[:, (k + 1) % 4] for k in range(4)]); A = coo_matrix((np.ones(len(ii) * 2), (np.r_[ii, jj], np.r_[jj, ii])), (len(r),) * 2).tocsr(); A = diags(1 / np.asarray(A.sum(1)).ravel()) @ A; q = r.copy(); cav = 0; e_ = 4 ** (niveis - 2)
        for vz, kk in ((10 * e_, 14.), (50 * e_, 6.)):
            for _ in range(vz): q = A @ q
            cav = cav + kk * ((r - q) * nr).sum(1)
        s.cav = cav
        s.alt = (placa * (.04 + .16 * ha ** 2) * (1 - fina * .82) + .03 * hb * placa * (1 - fina)); s.brasa = np.clip((1 - placa) * (.62 + .30 * mq + .5 * calor) + np.maximum(rosto, .8 * sua(.4, .7, cab)) * np.clip(.24 + .42 * sua(-1.0, .7, p[:, 1]) + 1.5 * cav + .10 * nz3(r, 1.3, 14), .02, 1.), 0, 1.3); boca = (cab > .4) & (abs(p[:, 0]) < .30) & (p[:, 1] < -.40) & (p[:, 1] > -1.15) & (p[:, 2] < -.02) & (p[:, 2] > -1.); s.brasa[boca] = .80; mm = sua(.35, .8, mao); s.brasa = s.brasa * (1 - mm) + mm * np.clip(.92 + .22 * np.clip(cav, -1.5, .6) + .10 * nz3(r, 1.6, 15) + .25 * (1 - pb), .3, 1.); s.alt = s.alt * (1 - mm); s.some = (1 - sua(.4, .7, cab)) + sua(.4, .7, cab) * (1 - sua(.45, .95, p[:, 1] + .55 * np.clip(-1.0 - p[:, 2], 0, 1.2) + .16 * nz3(r, 1.6, 16))); s.couro = np.where((cab > .6) & (p[:, 1] + .55 * np.clip(-1.0 - p[:, 2], 0, 1.2) > .42))[0]; per = W('upperleg', 'lowerleg', 'foot', 'toe'); s.F_ = s.F[I(per)[s.F].max(1) < .7]
    def corpo_(s, f=1.):
        c = s.c; q, _ = divide(c.pele(s.v, c.M[s.u]), s.f, s.niveis); n = normais(q, s.F); s.sup, s.nor = q, n; return malha("p_corpo", q + n * s.alt[:, None], s.F_, m_crosta(f), {"rep": s.r, "brasa": s.brasa, "some": s.some, "rosto": s.rosto, "calor": np.maximum(s.calor, .85 * s.rosto)})
    def olhos(s, f):
        c = s.c; so = c.pele()
        for e, k in (("helper-l-eye", 1), ("helper-r-eye", 1)): u, g = compacta(c.f[e]); malha("p_" + e, so[u], g, m_luz("olho_p", (1., .74, .34) if k == 1 else (1., .45, .10), 22. * f * k))
    def braco_luz(s, l, f, al, **q):
        """um braço a mais, só de luz: a mesma carne, noutra pose"""
        c = s.c; R = dict(c.R); c.braco(l, **q); iw = {b: i for i, b in enumerate(c.ordem)}; w = c.M[s.u][:, [i for b, i in iw.items() if b.endswith("." + l) and b.startswith(("upperarm", "lowerarm", "wrist", "finger", "metacarpal"))]].sum(1); v = c.pele(s.v, c.M[s.u]); c.R = R; fc = [g for g in s.f if min(w[i] for i in g) > .02]; u, g = compacta(fc); o = malha("p_luz", v[u], g, m_braco_luz(f), {"rep": s.v[u], "fl": s.v[u] - (c.M[s.u] @ s.eixo)[u] * (s.v[u] * (c.M[s.u] @ s.eixo)[u]).sum(1, keepdims=True) * .95, "al": sua(.05, .95, w[u]) * al}); m = o.modifiers.new("s", "SUBSURF"); m.levels = m.render_levels = 2; return v[u], w[u]
    def coroa(s, f, tam=1., n=24, semente=11):
        """proeminências: poucos arcos grandes de plasma, cada um um feixe de fios finos, e jatos entre eles, como na borda do Sol"""
        c = s.c; rng = np.random.default_rng(semente); H = c.gl("head"); C = c.ps("head") + H @ (s.olho - c.h["head"] + V(0, .10, -.95)); K = 44; t = np.linspace(0, 1, K); x = np.sin(np.pi * t); P = []; R = []; Q = []
        for i in (8, 11, 15):
            a = np.radians(-100 + 200 * (i + rng.uniform(-.35, .35)) / (n - 1)); d = un(V(np.sin(a), np.cos(a), rng.uniform(-.7, .1))); e = un(np.cross(d, V(0, 0, 1)) + V(0, 0, 1) * rng.uniform(-.8, .8)); n_ = np.cross(d, e); g = (1.9 if i % 3 == 1 else rng.uniform(.6, 1.1)) * tam * (.6 + .6 * np.cos(a / 2) ** 2); ab = g * rng.uniform(.26, .42); to = rng.uniform(-.6, .6); aberto = i % 5 != 2
            if not aberto: g = rng.uniform(1.1, 1.7) * tam; ab = g * rng.uniform(.30, .42)
            else: g *= 1.25
            for j in range(80 if aberto else 90):
                z = rng.normal(0, 1, 5)
                if aberto: h = g * (1.5 - .5 * min(abs(z[1]), 1.6) + .12 * z[0]); w_ = (.35 + 1.3 * t) * (1 - t) ** .8 * .30 * g ** .6; b = d * .84 + d * (t * h)[:, None] + (e * z[1] + n_ * z[2] * .8) * 1.15 * w_[:, None] + e * (np.sin(t * 4.2 + to * 5 + .25 * z[3]) * .20 * g * t)[:, None] + V(0, 1, 0) * (.35 * g * t * t)[:, None]; r = (1 - t) ** .7; q = (1 - t) ** .9
                else: h = g * (1 + .07 * z[0]); l = ab * (1 + .10 * z[1]); b = d * .85 + d * (x ** .75 * h)[:, None] + e * (-np.cos(np.pi * t) * l * (.8 + .35 * x))[:, None] + n_ * (z[2] * .12 * x * g)[:, None]; r = .5 + .5 * x; q = 1 - .30 * x
                P.append(b); R.append(r * (.005 + .010 * rng.random() ** 2)); Q.append(q * rng.uniform(.25, 1.) * (1 if aberto else .8))
        m = 5200; ip = rng.choice(s.couro, m); p0 = (s.r[ip] - s.c.h["head"]) - (s.olho - s.c.h["head"] + V(0, .10, -.95)); d0 = un(p0 * V(1, 1, .8) + V(0, .25, 0)); G_ = 44; ig = rng.choice(m, G_, replace=False); _, dn = cKDTree(p0[ig]).query(p0 + rng.normal(0, .06, p0.shape)); lg = (.45 + 1.9 * rng.random(G_) ** 1.6); fg = rng.uniform(0, 6.28, G_); lon = tam * lg[dn] * rng.uniform(.7, 1.05, m) * (.55 + .6 * np.clip(d0[:, 1], 0, 1)); lon[ig] = tam * lg * (.55 + .6 * np.clip(d0[ig, 1], 0, 1)); fas = fg[dn]; q = p0 * .97; J = [q.copy()]
        for k in range(K - 1): u_ = k / K; vv = d0 * (1.15 - .75 * u_) + V(0, 1, -.15) * (.15 + 1.1 * u_) + redemoinho(q, .8, 6) * .62 * (.1 + u_) + redemoinho(q, 2.0, 7) * .20 * u_ + np.cross(d0, V(0, 0, 1)) * (.95 * np.sin(5.5 * u_ + fas))[:, None] * u_; q = q + vv * (lon / K)[:, None]; J.append(q.copy())
        J = np.stack(J, 1); cl_ = (np.clip(t / .75, 0, 1) ** 1.1 * .90)[None, :, None]; J = J * (1 - cl_) + J[ig][dn] * cl_ + rng.normal(0, .045, (m, 1, 3)) * (np.sin(np.pi * t) ** .8)[None, :, None]; br = rng.uniform(.25, 1., m)
        P = np.concatenate([np.array(P), J]); R = np.concatenate([np.array(R), (.005 + .010 * rng.random(m) ** 2)[:, None] * (1 - t) ** .6]); Q = np.concatenate([np.array(Q), br[:, None] * (1 - t) ** .85])
        P = (P + redemoinho(P.reshape(-1, 3), .9, 2).reshape(P.shape) * .045 * tam * x[None, :, None]) @ H.T + C; return fios("p_coroa", P, np.array(R), m_fio("coroa", FOGO, f), {"q": np.array(Q)})
    def chamas(s, f, n=2600, tam=1., rumo=V(0, .6, 0), semente=1, foge=None):
        """véus de plasma que saem da pele e sobem em redemoinho; tudo nela vai para fora"""
        rng = np.random.default_rng(semente); w = np.where(s.calor > .75, .03, .5) * (1 - .97 * sua(.4, .7, s.cab)); i = rng.choice(len(w), n, p=w / w.sum()); p = s.sup[i].copy(); d = s.nor[i]; K = 30; L = tam * (.12 + 1.5 * rng.random(n) ** 3); P = [p.copy()]
        for k in range(K - 1): u = k / K; v = d * (1 - u) ** 3 * .55 + rumo * (.5 + u) + redemoinho(p, .42, semente) * .34 * (.3 + u) + (0 if foge is None else un(p - foge) * .5); p = p + v * (L / K)[:, None]; P.append(p.copy())
        t = np.linspace(0, 1, K); return fios("p_chamas", np.stack(P, 1), (.004 + .007 * rng.random(n))[:, None] * (1 - t) ** .6 + .001, m_fio("chama", FOGO, f), {"q": (rng.uniform(.3, .85, n))[:, None] * (1 - t) ** 1.2})
