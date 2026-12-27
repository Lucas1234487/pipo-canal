"""Mundo 3D da cena final: o mesmo papel e a mesma câmera ortográfica dos longos 3D (fila/2026-12-26_L3/papel.py), em Blender/Cycles.
A atuação continua sendo a de atuacao.py; aqui cada pose vira geometria, luz e sombra. 1 unidade = 100 px do enquadramento final.
Câmera ortográfica: mover e aproximar é uma conta 2D exata, então as poses saem a 15 q/s e a câmera corre a 30 q/s."""
import math, os, time
import numpy as np, cv2
import atuacao as A, letras as T, pipo as P
import bpy
from mathutils import Matrix, Vector
E = math.radians(24); CE, SE = math.cos(E), math.sin(E); UP = Vector((0, SE, CE)); TRAS = Vector((0, -CE, SE)); RW, RH = 1984, 1116; CH = A.CHAO
PAL = dict(papel=(.93, .88, .78), creme=(.86, .77, .62), laranja=(.95, .28, .05), azul=(.05, .14, .30), petroleo=(.04, .25, .30), verde=(.16, .33, .20), musgo=(.30, .40, .20), areia=(.72, .55, .33), terra=(.45, .24, .13), vinho=(.36, .06, .08),
           amarelo=(.95, .62, .12), escuro=(.05, .06, .09), milho=(.93, .50, .035), milho_l=(1.0, .64, .09), folha=(.10, .42, .15), rosa=(1.0, .17, .36), luva=(.96, .92, .84), pe=(.90, .24, .04), branco=(.97, .96, .92), iris=(.025, .05, .16), tinta=(.012, .02, .06), pipoca=(.95, .86, .68), coral=(.80, .035, .03), boca=(.10, .012, .035), lingua=(.80, .13, .20), seda=(.97, .80, .38), mesa=(.085, .235, .25))
_m = {}
def mat(nome, cor=None, var=.05, esc=26, img=None):
    """Papel: difuso puro com uma granulação leve, igual ao vídeo."""
    if nome in _m: return _m[nome]
    m = bpy.data.materials.new(nome); m.use_nodes = True; N = m.node_tree; N.nodes.clear(); n, l = N.nodes.new, N.links.new; o = n("ShaderNodeOutputMaterial"); d = n("ShaderNodeBsdfDiffuse")
    if img:
        t = n("ShaderNodeTexImage"); t.image = bpy.data.images.load(img); tr = n("ShaderNodeBsdfTransparent"); mx = n("ShaderNodeMixShader"); l(t.outputs[0], d.inputs[0]); l(t.outputs[1], mx.inputs[0]); l(tr.outputs[0], mx.inputs[1]); l(d.outputs[0], mx.inputs[2]); l(mx.outputs[0], o.inputs[0]); _m[nome] = m; return m
    l(d.outputs[0], o.inputs[0]); rgb = n("ShaderNodeRGB"); rgb.name = "cor"; rgb.outputs[0].default_value = (*(cor or PAL[nome]), 1); g = n("ShaderNodeNewGeometry"); z = n("ShaderNodeTexNoise"); z.inputs["Scale"].default_value = esc; z.inputs["Detail"].default_value = 3; l(g.outputs["Position"], z.inputs["Vector"])
    r = n("ShaderNodeMapRange"); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7; r.inputs[3].default_value = 1 - var * 2; r.inputs[4].default_value = 1 + var; l(z.outputs[0], r.inputs[0]); v = n("ShaderNodeVectorMath"); v.operation = "SCALE"; l(rgb.outputs[0], v.inputs[0]); l(r.outputs[0], v.inputs["Scale"]); l(v.outputs[0], d.inputs[0]); _m[nome] = m; return m
def ob(nome, me, m, pai=None):
    o = bpy.data.objects.new(nome, me); bpy.context.scene.collection.objects.link(o); o.parent = pai
    if m and me and not me.materials: me.materials.append(mat(m) if isinstance(m, str) else m)
    return o
def malha(vs, fs, liso=True, nome="g"): me = bpy.data.meshes.new(nome); me.from_pydata(vs, [], fs); me.polygons.foreach_set("use_smooth", [liso] * len(me.polygons)); me.update(); return me
def troca(o, vs, fs, liso=True):
    me = o.data; me.clear_geometry(); me.from_pydata(vs, [], fs); me.polygons.foreach_set("use_smooth", [liso] * len(me.polygons)); me.update()
_esf = {}
def dados_esfera(m, seg=32, an=18):
    k = (m if isinstance(m, str) else m.name, seg)
    if k not in _esf:
        vs = [(math.sin(math.pi * i / an) * math.cos(2 * math.pi * j / seg), math.sin(math.pi * i / an) * math.sin(2 * math.pi * j / seg), math.cos(math.pi * i / an)) for i in range(1, an) for j in range(seg)] + [(0, 0, 1), (0, 0, -1)]
        q = len(vs); fs = [(i * seg + j, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg, i * seg + (j + 1) % seg) for i in range(an - 2) for j in range(seg)] + [(q - 2, j, (j + 1) % seg) for j in range(seg)] + [(q - 1, (an - 2) * seg + (j + 1) % seg, (an - 2) * seg + j) for j in range(seg)]
        _esf[k] = malha(vs, fs); _esf[k].materials.append(mat(m) if isinstance(m, str) else m)
    return _esf[k]
def esfera(nome, m, r, loc=(0, 0, 0), pai=None, rot=(0, 0, 0)): o = ob(nome, dados_esfera(m), None, pai); o.scale = r if isinstance(r, tuple) else (r, r, r); o.location = loc; o.rotation_euler = rot; return o
def tubo(pts, r, lados=10, fim=True):
    """Tubo por uma linha de pontos, com pontas arredondadas."""
    p = [Vector(q) for q in pts]; vs, fs = [], []; an = []
    for i, q in enumerate(p):
        d = (p[min(i + 1, len(p) - 1)] - p[max(0, i - 1)]).normalized(); an.append((q, d, 1.0))
    if fim: an = [(an[0][0] - an[0][1] * r * a, an[0][1], b) for a, b in ((.97, .25), (.7, .71))] + an + [(an[-1][0] + an[-1][1] * r * a, an[-1][1], b) for a, b in ((.7, .71), (.97, .25))]
    ref = Vector((0, 1, 0))
    for q, d, k in an:
        u = d.cross(ref); u = u.normalized() if u.length > 1e-3 else Vector((1, 0, 0)); w = d.cross(u); vs += [q + (u * math.cos(2 * math.pi * j / lados) + w * math.sin(2 * math.pi * j / lados)) * r * k for j in range(lados)]
    n = len(an); fs = [(i * lados + j, i * lados + (j + 1) % lados, (i + 1) * lados + (j + 1) % lados, (i + 1) * lados + j) for i in range(n - 1) for j in range(lados)] + [tuple(range(lados))[::-1], tuple(range((n - 1) * lados, n * lados))]; return vs, fs
def bez(p0, p1, p2, p3, n=10): return [tuple((1 - u) ** 3 * a + 3 * u * (1 - u) ** 2 * b + 3 * u * u * (1 - u) * c + u ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3)) for u in np.linspace(0, 1, n)]
def chapa(pts, esp, bis=0.0, y=0.0):
    """Recorte em pé (x, z) com espessura e quina quebrada, de frente para -y."""
    a = np.array(pts, float); ar = .5 * np.sum(a[:, 0] * np.roll(a[:, 1], -1) - np.roll(a[:, 0], -1) * a[:, 1]); a = a if ar > 0 else a[::-1]; e = np.roll(a, -1, 0) - a; e /= np.linalg.norm(e, axis=1)[:, None] + 1e-9; nn = np.stack([e[:, 1], -e[:, 0]], 1); v = nn + np.roll(nn, 1, 0); v /= np.maximum(np.linalg.norm(v, axis=1), .6)[:, None]; n = len(a); an = [(a - v * bis, y - esp / 2), (a, y - esp / 2 + bis), (a, y + esp / 2)]
    vs = [(p[0], yy, p[1]) for r, yy in an for p in r]; fs = [tuple(range(n))] + [(k * n + j, (k + 1) * n + j, (k + 1) * n + (j + 1) % n, k * n + (j + 1) % n) for k in range(2) for j in range(n)] + [tuple(range(2 * n, 3 * n))[::-1]]; return vs, fs
def cruza(p):
    """O contorno se corta em algum lugar?"""
    a = np.array(p, float); b = np.roll(a, -1, 0); n = len(a); lado = lambda u, v, w: (v[..., 0] - u[..., 0]) * (w[..., 1] - u[..., 1]) - (v[..., 1] - u[..., 1]) * (w[..., 0] - u[..., 0]); A_, B_, C_, D_ = a[:, None], b[:, None], a[None], b[None]
    x = (lado(A_, B_, C_) * lado(A_, B_, D_) < 0) & (lado(C_, D_, A_) * lado(C_, D_, B_) < 0); i, j = np.where(x); return bool(np.any((np.abs(i - j) > 1) & (np.abs(i - j) < n - 1)))
def vazio(pai=None): o = bpy.data.objects.new("v", None); bpy.context.scene.collection.objects.link(o); o.parent = pai; return o
def mostra(o, s): o.hide_render = not s

class Pipo3D:
    """Mesmas medidas do desenho (px locais, origem nos pés, z para cima)."""
    LOB = P.B._pipoca_lobos()
    def __init__(s):
        s.raiz = vazio(); s.giro = vazio(s.raiz); s.esp, s.pip = [], []; g = s.giro; L = P.PE_ESPIGA
        s.mcorpo = mat("corpo", PAL["milho"], .04, 14); s.mgrao = mat("graos", PAL["milho_l"], .03, 14); s.CZ, s.RA, s.RB, s.RZ = 291.0, 136.0, 122.0, 267.0
        c = esfera("corpo", s.mcorpo, (s.RA, s.RB, s.RZ), (0, 0, s.CZ), g); s.esp.append(c); s.grao = None; cubo = s._cubo()
        for i, yy in enumerate(range(-150, 0, 30)):            # grãos de verdade, em volta do corpo
            z = 12 - yy * 1.55; rr = math.sqrt(max(.02, 1 - ((z - s.CZ) / s.RZ) ** 2)); n = max(6, int(2 * math.pi * s.RA * rr / 46))
            for k in range(n):
                a = 2 * math.pi * (k + (.5 if i % 2 else 0)) / n; x, y = math.sin(a) * s.RA * rr, -math.cos(a) * s.RB * rr
                if y > 60: continue
                o = ob("grao", cubo, None, g); o.location = (x * .985, y * .985, z); inc = math.asin(max(-.95, min(.95, (z - s.CZ) / s.RZ))) * .55; o.rotation_euler = (inc, 0, a); w = 2 * math.pi * s.RA * rr / n; o.scale = (w * .43, 9, 19); s.esp.append(o)
                if i == 2 and y < -30 and x < -18 and (s.grao is None or abs(x + 46) < abs(s.grao.location.x + 46)): s.grao = o
        s.furo = ob("furo", cubo.copy(), None, g); s.furo.data.materials.clear(); s.furo.data.materials.append(mat("escuro")); s.furo.matrix_local = s.grao.matrix_local.copy(); s.furo.location = s.grao.location * 1.0; s.furo.scale = (s.grao.scale.x * .92, 7, 18); s.esp.append(s.furo)
        for sx in (-1, 1):                                       # palha: lâmina curva abraçando a base
            f = bez((26, -10), (128, -14), (140, -96), (118, -172), 16); d = bez((18, -8), (42, -60), (74, -116), (118, -172), 16); vs, fs = [], []; N = 7
            for off in (0, 12):
                for a, b in zip(f, d):
                    for k in range(N): u = k / (N - 1); x = (a[0] * (1 - u) + b[0] * u) * 1.55; z = 12 - (a[1] * (1 - u) + b[1] * u) * 1.55; y = -150 * math.sqrt(max(.0, 1 - min(1, x / 222) ** 2)) + 26 * (1 - u) + off; vs.append((sx * x, y + 10 * math.sin(u * math.pi) * -1, z))
            M = len(f) * N; I = lambda o, i, k: o * M + i * N + k
            for i in range(len(f) - 1):
                for k in range(N - 1): fs += [(I(0, i, k), I(0, i, k + 1), I(0, i + 1, k + 1), I(0, i + 1, k)), (I(1, i, k), I(1, i + 1, k), I(1, i + 1, k + 1), I(1, i, k + 1))]
                for k in (0, N - 1): fs.append((I(0, i, k), I(0, i + 1, k), I(1, i + 1, k), I(1, i, k)))
            s.esp.append(ob("palha", malha(vs, fs), "folha", s.giro))
        s.seda = [ob("seda", malha([], []), "seda", g) for _ in range(5)]; s.esp += s.seda; s.laco = s._laco(g, 1.3); s.esp += s.laco[1:]
        # rosto comum às duas formas
        s.olhos = []
        for sx in (-1, 1): s.olhos.append(dict(aro=esfera("aro", "tinta", 1, pai=g), bola=esfera("olho", "branco", 1, pai=g), iris=esfera("iris", "iris", 1, pai=g), pup=esfera("pup", "tinta", 1, pai=g), br=esfera("br", mat("brilho", (1, 1, 1), 0), 1, pai=g), br2=esfera("br2", mat("brilho"), 1, pai=g), palp=ob("palp", malha([], []), s.mcorpo, g), palp2=ob("palp2", malha([], []), "pipoca", g), risco=ob("risco", malha([], []), "tinta", g), sob=ob("sob", malha([], []), "tinta", g), boch=esfera("boch", mat("bochecha", (.98, .27, .30), 0), 1, pai=g)))
        s.boca = ob("boca", malha([], []), "tinta", g); s.bocao = esfera("bocao", "boca", 1, pai=g); s.baro = esfera("baro", "tinta", 1, pai=g); s.ling = esfera("ling", "lingua", 1, pai=g)
        # pipoca: cada lóbulo é uma bola, com profundidade
        s.esferas = [(x, 0 if r > 80 else (-14 if (i % 2) else 6), P.PE_PIPOCA - y, r) for i, (x, y, r) in enumerate(s.LOB)]; atras = [(x * .8, 55, z, r * .9) for x, y, z, r in s.esferas]
        s.pip.append(ob("corpo_p", Mundo3D._funde([junta(s.esferas + atras + [(0, 10, 130, 110)], "pipoca")], 7, 9, "pipoca"), None, g))
        s.chiq = []
        for sx in (-1, 1):
            v = vazio(g); v.location = (sx * 128, 0, P.PE_PIPOCA + 205); s.pip.append(ob("ch", Mundo3D._funde([junta([(sx * x - sx * 128, 0, -(y + 205), r) for x, y, r in ((170, -230, 52), (205, -175, 42), (205, -270, 40))], "pipoca")], 6, 5, "pipoca"), None, v)); l = s._laco(g, .85); s.pip += l[1:]; s.chiq.append((v, l[0], sx))
        s.pip += [esfera("casca", s.mgrao, (56, 48, 30), (0, -20, 28), g)]
        s.pes = [esfera("pe", "pe", 1, pai=s.raiz) for _ in (0, 1)]; s.br = [dict(t=ob("braco", malha([], []), s.mcorpo, s.raiz), t2=ob("braco2", malha([], []), "pipoca", s.raiz), m=vazio(s.raiz)) for _ in (0, 1)]
        for b in s.br: b["l"] = [esfera("palma", "luva", (1, .85, .9), pai=b["m"])] + [esfera("dedo", "luva", (.3, .3, .42), (math.cos(math.pi * (.2 + .2 * k)) * .78, 0, math.sin(math.pi * (.2 + .2 * k)) * .78), b["m"]) for k in range(4)]; b["ind"] = esfera("ind", "luva", (.27, .27, .8), (0, 0, 1.4), b["m"])
        s.gmao = ob("gmao", dados_grao(), None, s.raiz)
    def _cubo(s):
        b = .30; pts = [(math.copysign(1 - b, x) + b * x * .7071 * q, math.copysign(1 - b, z) + b * z * .7071 * q) for x, z in ((-1, -1), (1, -1), (1, 1), (-1, 1)) for q in (1,)]
        c = []; 
        for cx, cz, a0 in ((1, -1, -90), (1, 1, 0), (-1, 1, 90), (-1, -1, 180)): c += [((1 - b) * cx + b * math.cos(math.radians(a0 + d)), (1 - b) * cz + b * math.sin(math.radians(a0 + d))) for d in (0, 45, 90)]
        me = malha(*chapa(c, 2, .22), liso=False); me.materials.append(s.mgrao); return me
    def _laco(s, pai, k):
        v = vazio(pai); o = [v]
        for sx in (-1, 1): q = bez((4 * sx, 0), (20 * sx, 34), (56 * sx, 30), (52 * sx, 0), 9) + bez((52 * sx, 0), (56 * sx, -30), (20 * sx, -34), (4 * sx, 0), 9)[1:-1]; o.append(ob("laco", malha(*chapa(q, 24, 7), liso=False), "rosa", v))
        o.append(esfera("no", "rosa", (14, 17, 14), pai=v)); v.scale = (k, k, k); return o
    def fundo(s, x, z, pip):
        """Profundidade da superfície da frente em (x, z)."""
        if not pip: return -s.RB * math.sqrt(max(.02, 1 - (x / s.RA) ** 2 - ((z - s.CZ) / s.RZ) ** 2))
        return min([y - math.sqrt(r * r - (x - a) ** 2 - (z - b) ** 2) for a, y, b, r in s.esferas if (x - a) ** 2 + (z - b) ** 2 < r * r] or [-20]) - 4
    def pose(s, p, x, h, e, sx, sy, rot, incl):
        p = {**P.BASE, **p}; pip = p["forma"] == "pipoca"; PE = P.PE_PIPOCA if pip else P.PE_ESPIGA; s.raiz.location = (x / 100, 0, h / 100 / CE + .015); s.raiz.rotation_euler = (0, rot - incl, 0); s.raiz.scale = (e * sx / 100, e * sx / 100, e * sy / 100)
        q = 1 + p["incha"]; s.giro.rotation_euler = (0, 0, p["fx"] * .62); s.giro.scale = (q, q, 1); [mostra(o, not pip) for o in s.esp]; [mostra(o, pip) for o in s.pip]; ru = p["rubor"]
        for m, a, b in ((s.mcorpo, PAL["milho"], (.90, .17, .02)), (s.mgrao, PAL["milho_l"], (.98, .27, .04))): m.node_tree.nodes["cor"].outputs[0].default_value = (*P.mix(a, b, .55 * ru), 1)
        if not pip:
            mostra(s.grao, not p["buraco"]); mostra(s.furo, p["buraco"])
            for i, (o, a) in enumerate(zip(s.seda, (-1, -.5, 0, .5, 1))):
                w = p["seda"] * (1 + .22 * ((i * 7) % 3 - 1)); v = p["seda_y"] * (1 + .15 * (i % 2)); z = lambda y: 12 - y * 1.55; dy = (-34, 22, -10, 26, -30)[i]; troca(o, *tubo(bez((a * 31, dy * .4, z(-338)), (a * 31, dy * .5, z(-400 - (i % 2) * 14 + v * .4)), ((a * 60 + w * .45) * 1.55, dy, z(-404 - (i % 2) * 14 + v * .4)), ((a * 95 + w) * 1.55, dy * 1.8, z(-392 - (i % 3) * 8 + v + abs(w) * .25)), 12), 7.5))
            s.laco[0].location = (-80, s.fundo(-62, 520, False) - 6, PE + 248); s.laco[0].rotation_euler = (0, -.4 + p["laco"], -.35)
        else:
            for (v, l, lado), a in zip(s.chiq, p["chiq"]): v.rotation_euler = (0, a, 0); l.location = (lado * 128, -62, PE + 215); l.rotation_euler = (0, lado * .3 + a * .6, 0)
        # rosto
        ex, ey, rx, rz, pr, by, bo, boz = (46, -112, 42, 52, 17, -26, 92, -40) if pip else (54, -128, 50, 62, 20, -30, 96, -46); dz = -p["fy"] * 22; lid = max(p["lid"], p["pisca"]); FZ = lambda y: PE - y + dz
        for o, lado, sob in zip(s.olhos, (-1, 1), (p["sob_l"], p["sob_r"])):
            cx, cz = lado * ex, FZ(ey); cy = s.fundo(cx * .9, cz, pip) + 6; ry = 27; o["bola"].location = (cx, cy, cz); o["bola"].scale = (rx, ry, rz); o["aro"].location = (cx, cy + 5, cz); o["aro"].scale = (rx + 5, ry - 3, rz + 5); s_ = lambda dx, d, k=0: cy - ry * math.sqrt(max(.03, 1 - (dx / rx) ** 2 - (d / rz) ** 2)) - k
            dx, d = p["olhar"][0] * .62 * (rx - pr), -p["olhar"][1] * .62 * (rz - pr)
            for n, ax, az, r, k, gr in (("iris", 0, 0, pr, 0, 5), ("pup", 0, 0, pr * .58, 2.5, 5), ("br", -.32, .38, pr * .36, 6, 3), ("br2", .35, -.3, pr * .17, 6, 3)):
                a, b = dx + ax * pr, d + az * pr; o[n].location = (cx + a, s_(a, b, k), cz + b); o[n].scale = (r, gr, r); o[n].rotation_euler = (math.asin(max(-.8, min(.8, b / rz))) * -.5, 0, math.asin(max(-.8, min(.8, a / rx))) * .5); mostra(o[n], lid < .9)
            N, M = 9, 28; te = math.acos(max(-1, min(1, 1 - 2 * min(lid, .985)))); vs = [(cx + (rx + 3) * math.sin(te * i / N) * math.cos(2 * math.pi * j / M), cy + 1 + (ry + 3) * math.sin(te * i / N) * math.sin(2 * math.pi * j / M), cz + (rz + 3) * math.cos(te * i / N)) for i in range(N + 1) for j in range(M)]; fs = [(i * M + j, (i + 1) * M + j, (i + 1) * M + (j + 1) % M, i * M + (j + 1) % M) for i in range(N) for j in range(M)]
            troca(o["palp"], *((vs, fs) if lid > .02 and not pip else ([], []))); troca(o["palp2"], *((vs, fs) if lid > .02 and pip else ([], [])))
            if lid > .9: li = [(cx + a * rx * .85, s_(a * rx * .85, -rz * .22 * (1 - a * a), 5), cz + 2 - rz * .30 * (1 - a * a)) for a in np.linspace(-1, 1, 9)]
            else: li = [(cx + (rx + 3) * math.sin(te) * math.cos(a), cy + 1 + (ry + 4) * math.sin(te) * math.sin(a), cz + (rz + 3) * math.cos(te)) for a in np.linspace(math.pi, 2 * math.pi, 15)]
            troca(o["risco"], *(tubo(li, 2.4, 8) if lid > .02 else ([], [])))
            zb = cz + rz + 13 + 30 * max(0, sob); w = rx * .72; ins, fo = zb - 16 * max(0, -sob), zb + 6 * max(0, -sob); a, b = ((cx - w, fo), (cx + w, ins)) if lado < 0 else ((cx - w, ins), (cx + w, fo)); to = max(a[1], b[1]) + 13
            yy = [s.fundo(q_, min(zb, s.CZ + s.RZ * .93) if not pip else zb, pip) - 9 for q_ in np.linspace(cx - w, cx + w, 9)]; y0 = min(yy); troca(o["sob"], *tubo([(q[0], y, q[1] - (y - y0) * SE / CE) for q, y in zip(bez(a, (cx - w * .3, to), (cx + w * .3, to), b, 9), yy)], 4.6, 8))        # desconta a altura que a profundidade ganha na câmera de cima
            bx, bz = lado * bo, FZ(boz); yb = s.fundo(bx, bz, pip); o["boch"].location = (bx, yb + 1, bz); o["boch"].scale = (25 + 8 * ru, 5, 15 + 8 * ru); o["boch"].rotation_euler = (0, 0, lado * (.75 if not pip else .3))
        bz = FZ(by); fb = lambda x, z: s.fundo(x, z, pip) - 3; k = p["abre"]; ab = p["boca"] in ("abre", "o") and (p["boca"] == "o" or k > .06); kk = .8 if p["boca"] == "o" else k; [mostra(o, ab) for o in (s.bocao, s.baro)]; mostra(s.ling, ab and kk > .4); li = None
        if ab: y = fb(0, bz); s.bocao.location = (0, y - 2, bz); s.bocao.scale = (9 + 17 * kk, 7, 5 + 29 * kk); s.baro.location = (0, y + 1, bz); s.baro.scale = (13 + 17 * kk, 7, 9 + 29 * kk); s.ling.location = (0, y - 5, bz - 20 * kk); s.ling.scale = (13 * kk, 6, 9 * kk)
        elif p["boca"] == "aperta": li = [(-24 + 8 * i, (4 if i % 2 else -4)) for i in range(7)]
        elif p["boca"] == "torta": li = bez((-25, -1), (-6, -7), (14, -5), (27, 9), 10)
        else: li = bez((-17, 0), (-6, -3), (6, -3), (17, 1), 8)
        y0 = fb(0, bz); troca(s.boca, *(tubo([(a, fb(a, bz + b) - 1, bz + b - (fb(a, bz + b) - y0) * SE / CE) for a, b in li], 3.6, 8) if li else ([], [])))
        # pés e braços: na tela, não no giro
        dl, dr, xl, xr = p["pes"]; f = 1.0 if pip else 1.55
        for o, lado, dy, dx in ((s.pes[0], -1, dl, xl), (s.pes[1], 1, dr, xr)): o.location = ((lado * (58 if pip else 56) + dx * f), -34, 16 + dy * f); o.scale = (48, 62, 21); o.rotation_euler = (dy * .02, 0, p["fx"] * .7)
        sh, cor, r = ((172, 10), "pipoca", 28) if pip else ((118 * (1 + .5 * p["incha"]), 52), "corpo", 30)
        for b, lado, mao, n in ((s.br[0], -1, p["mao_l"], "l"), (s.br[1], 1, p["mao_r"], "r")):
            a, m = (lado * sh[0] * (.92 if not pip else .88), sh[1]), mao; L = 78.0; dx, dy = m[0] - a[0], m[1] - a[1]; d = math.hypot(dx, dy) or 1; hh = math.sqrt(max(0, L * L - d * d / 4)) if d < 2 * L else 0; mx, my = (a[0] + m[0]) / 2, (a[1] + m[1]) / 2; el = max(((mx - dy / d * hh, my + dx / d * hh), (mx + dy / d * hh, my - dx / d * hh)), key=lambda v: lado * v[0] + .45 * v[1])
            fr = lambda v, g: min(-24, s.fundo(v[0], PE - v[1], pip) - g) if abs(v[0]) < (190 if pip else 132) else -30; ym = fr(m, 30); pts = bez((a[0], -18, PE - a[1]), (el[0], (-18 + min(ym, fr(el, 16))) / 2, PE - el[1]), (el[0], min(ym, fr(el, 16)), PE - el[1]), (m[0], ym, PE - m[1]), 12); g = tubo(pts, 14.5, 12); troca(b["t"], *(g if not pip else ([], []))); troca(b["t2"], *(g if pip else ([], [])))
            ang = math.atan2(m[0] - el[0], -(m[1] - el[1])); b["m"].location = (m[0], ym, PE - m[1]); b["m"].rotation_euler = (0, ang, 0); b["m"].scale = (r, r, r); mostra(b["ind"], p["aponta"] == n)
            if n == "l": mostra(s.gmao, p["grao_mao"]); s.gmao.location = (m[0], ym - 30, PE - m[1] - 4); s.gmao.scale = (26, 26, 26)
_g = {}
def dados_grao(cor="graos"):
    if cor not in _g:
        q = bez((-.62, .5), (-.6, 1), (.6, 1), (.62, .5), 9) + bez((.62, .5), (.7, -.2), (.3, -.9), (0, -.95), 8)[1:] + bez((0, -.95), (-.3, -.9), (-.7, -.2), (-.62, .5), 8)[1:-1]; _g[cor] = malha(*chapa(q, .75, .20), liso=False); _g[cor].materials.append(mat(cor) if cor in PAL else _m[cor])
    return _g[cor]
def junta(partes, m):
    vs, fs = [], []; base = dados_esfera(m, 18, 11)
    for x, y, z, r in partes: o = len(vs); vs += [(v.co.x * r + x, v.co.y * r + y, v.co.z * r + z) for v in base.vertices]; fs += [tuple(i + o for i in f.vertices) for f in base.polygons]
    me = malha(vs, fs); me.materials.append(mat(m)); return me

class Mundo3D:
    def __init__(s, cena, pasta):
        s.c, s.a, s.b, s.pasta = cena, cena.a, cena.b, pasta; os.makedirs(pasta, exist_ok=True); s.pronto = False; s.fixo = math.ceil((s.b["limpo"] + 1.25) * 15) / 15; s.memo = (None, None)
    # ------------------------------------------------ cenário
    def _prepara(s):
        g = s.c.cfg; bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); _esf.clear(); _g.clear(); S = s.S = bpy.context.scene; r = S.render; r.engine = "CYCLES"; c = S.cycles; c.device = "CPU"; c.samples = int(g.get("amostras", 6)); c.use_adaptive_sampling = False; c.max_bounces = 2; c.diffuse_bounces = 1; c.transparent_max_bounces = 4; c.use_denoising = True; c.denoiser = "OPENIMAGEDENOISE"; c.denoising_quality = "FAST"; c.denoising_input_passes = "RGB_ALBEDO_NORMAL"; c.denoising_prefilter = "FAST"; c.seed = 3
        r.threads_mode = "FIXED"; r.threads = 1; r.use_persistent_data = True; r.resolution_x, r.resolution_y = RW, RH; S.view_settings.view_transform = "Standard"; r.image_settings.file_format = "PNG"; r.image_settings.compression = 15
        w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; b = w.node_tree.nodes.get("Background") or w.node_tree.nodes.new("ShaderNodeBackground")
        if not w.node_tree.nodes.get("World Output"): o = w.node_tree.nodes.new("ShaderNodeOutputWorld"); w.node_tree.links.new(b.outputs[0], o.inputs[0])
        b.inputs[0].default_value = (.62, .68, .74, 1); b.inputs[1].default_value = .72; d = bpy.data.lights.new("sol", "SUN"); d.energy = 3.3; d.angle = math.radians(6); d.color = (1, .87, .67); o = bpy.data.objects.new("sol", d); S.collection.objects.link(o); o.rotation_euler = [math.radians(v) for v in g.get("sol", (46, 0, -38))]
        k = bpy.data.cameras.new("c"); k.type = "ORTHO"; k.sensor_fit = "HORIZONTAL"; k.clip_end = 400; s.cam = bpy.data.objects.new("c", k); S.collection.objects.link(s.cam); S.camera = s.cam; s.cam.rotation_euler = TRAS.to_track_quat("Z", "Y").to_euler()
        for nome, cor in (g.get("cores3d") or {}).items(): PAL[nome] = tuple(cor)
        ob("mesa", malha([(-60, -30, 0), (80, -30, 0), (80, 90, 0), (-60, 90, 0)], [(0, 1, 2, 3)]), mat("mesa", None, .035, 9)); s._decor(); s.pi = Pipo3D(); s.CORES = ["laranja", "amarelo", "papel", "vinho"]; s.letr = {}
        s.cora = vazio(); q = bez((0, 1), (-46, 24), (-74, 58), (-54, 88), 14) + bez((-54, 88), (-38, 112), (-8, 108), (0, 80), 12)[1:]; q = q + [(-x, z) for x, z in q[::-1]][1:-1]; ob("cora0", s._funde([malha(*chapa(q, 46, 15), liso=False), junta([(-30, 0, 76, 26), (30, 0, 76, 26), (-50, 2, 62, 17), (50, 2, 62, 17), (-22, -4, 50, 22), (22, -4, 50, 22), (0, -4, 34, 20)], "coral")], 4, 6, "coral"), None, s.cora); lob = []
        esfera("casq", s.pi.mgrao, (15, 15, 9), (0, -4, 8), s.cora)
        fl = [junta([(-9, 0, 4, 10), (9, -3, 6, 11), (1, 3, -8, 11), (-2, 2, 13, 8)], "pipoca"), junta([(-10, 0, -3, 11), (9, 2, -5, 10), (0, -3, 9, 12), (0, 8, 0, 9)], "pipoca")]; s.part = [ob("p", fl[p["i"] % 2] if p["k"] == "floco" else dados_grao(), None) for p in s.a.part]; s.cai = ob("cai", fl[1], None); s.voa = ob("voa", dados_grao(), None)
        # lugar de repouso de cada pipoca: afasta quem cairia dentro de outra
        fim = {p["i"]: [tr[-1][0], (p["chao"] - CH) / SE, p["r"]] for p, tr in zip(s.a.part, s.a.sim) if len(tr) > 1}; fim["c"] = [s.a.pos[-1][0] + 201, 52 / SE, 28]; orig = {k: v[:] for k, v in fim.items()}
        for _ in range(60):
            for i in fim:
                for j in fim:
                    if i == j: continue
                    A_, B_ = fim[i], fim[j]; dx, dy = A_[0] - B_[0], A_[1] - B_[1]; q = math.hypot(dx, dy) or 1; f = (A_[2] + B_[2]) * 1.12 - q
                    if f > 0 and i != "c": A_[0] += dx / q * f * .5 + .01; A_[1] = max(80, A_[1] + dy / q * f * .5)
        s.afasta = {o.name: (fim[p["i"]][0] - orig[p["i"]][0], (fim[p["i"]][1] - orig[p["i"]][1]) * SE) for o, p in zip(s.part, s.a.part) if p["i"] in fim}
        s.frente = vazio(); s.frente.rotation_euler = (-E, 0, 0)            # plano virado para a câmera: balão, disco e estrela não deformam
        s.bal = ob("balao", malha([], []), "papel", s.frente); s.dig = [ob("d", dados_grao("laranja"), None, s.frente) for _ in range(3)]; s.est = ob("estrela", malha([], []), "amarelo", s.frente); s.ris = [ob("r", malha(*chapa([(0, -.5), (1, -.5), (1, .5), (0, .5)], .05), liso=False), "papel", s.frente) for _ in range(14)]
        x, y, R = g["disco"]; n = 72; circ = lambda q: [(q * math.cos(2 * math.pi * i / n), q * math.sin(2 * math.pi * i / n)) for i in range(n)]; s.disc = vazio(s.frente); s.disc.location = s.fr(x, y, 3.2)
        ob("disco", malha(*chapa(circ(R / 100), .30, .05), liso=False), "laranja", s.disc); a = ob("miolo", malha(*chapa(circ(R * .80 / 100), .14, .03), liso=False), "amarelo", s.disc); a.location = (0, -.20, 0); h = R * .68 / 100; me = malha([(-h, 0, -h), (h, 0, -h), (h, 0, h), (-h, 0, h)], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], "uv", q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; import final_longo as F; s.marca = ob("marca", me, mat("marca", img=F.MARCA), s.disc); s.marca.location = (0, -.285, 0)
        s.pronto = True
    @staticmethod
    def _funde(mes, voxel, it, m):
        """Une as bolas numa casca só e amacia as emendas: vira pipoca, não cacho de uva."""
        import bmesh; bm = bmesh.new(); [bm.from_mesh(x) for x in mes]; me = bpy.data.meshes.new("u"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("u", me); bpy.context.scene.collection.objects.link(o); r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = voxel; r.use_smooth_shade = True; q = o.modifiers.new("s", "SMOOTH"); q.factor = .5; q.iterations = it
        bpy.context.view_layer.update(); n = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); n.materials.clear(); n.materials.append(mat(m)); n.polygons.foreach_set("use_smooth", [True] * len(n.polygons)); return n
    def fr(s, x, y, prof):
        """Ponto da tela (px do quadro final) no plano de frente, a `prof` unidades atrás da linha de ação."""
        return (x / 100, prof, (CH - y) / 100)
    def _decor(s):
        import random; R = random.Random(11); chao = lambda x, y: (x / 100, (CH - y) / 100 / SE)        # px da tela -> ponto no chão
        def placa(pts, z0, esp, m, cx, cy): n = len(pts); vs = [(cx + x, cy + y, z) for z in (z0, z0 + esp) for x, y in pts]; ob("pl", malha(vs, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], False), m)
        def mont(px_, py_, alt, raio, sem):
            q = random.Random(sem); cx, cy = chao(px_, py_); n = int(alt / .17); f = [(q.uniform(.05, .13), q.randrange(2, 7), q.uniform(0, 6.3)) for _ in range(4)]; V = ["verde", "verde", "musgo", "areia", "creme", "papel"]
            praia = [(raio * 1.32 * (1 + .10 * math.sin(3 * t + sem)) * math.cos(t), raio * 1.32 * (1 + .10 * math.sin(3 * t + sem)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 44, endpoint=False)]; placa(praia, 0, .12, "creme", cx, cy)
            for i in range(n):
                rr = raio * (1 - i / n) ** 1.1 + .05; pts = [(rr * (1 + sum(A_ * math.sin(m_ * t + p_) for A_, m_, p_ in f)) * math.cos(t), rr * (1 + sum(A_ * math.sin(m_ * t + p_) for A_, m_, p_ in f)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 46, endpoint=False)]
                placa(pts, .12 + i * .17, .145, V[min(5, int(i / n * 6))], cx, cy)
                if i < n - 1: placa([(a * .72, b * .72) for a, b in pts], .12 + i * .17, .17, "escuro", cx, cy)
        for q in ((-40, 640, 3.2, 1.9, 3), (1965, 640, 3.6, 2.0, 5), (1010, 470, 2.0, 1.4, 7), (470, 350, 1.9, 1.5, 9), (1530, 60, 2.6, 1.7, 12), (-330, 250, 2.6, 1.9, 14)): mont(*q)
        def arv(px_, py_, h):
            x, y = chao(px_, py_); c = lambda a, z0, z1, k, g: ([(math.cos(g + t) * a * q + x, math.sin(g + t) * a * q + y, z) for z, q in ((z0, 1), (z1, k)) for t in (0, math.pi / 2, math.pi, 3 * math.pi / 2)], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
            ob("t", malha(*c(.07, 0, h * .3, 1, .6), False), "terra"); [ob("a", malha(*c(h * (.42 - .1 * i), h * (.25 + .22 * i), h * (.55 + .22 * i), .22, .4 * i + .5), False), "verde" if int(px_) % 2 else "musgo") for i in range(3)]
        for q in ((118, 742, .95), (205, 700, .75), (1777, 770, .85), (1713, 700, .7), (300, 772, .6), (1240, 640, .7), (1155, 700, .85), (822, 640, .7), (705, 600, .8), (1130, 180, .8), (820, 250, .9), (1880, 330, .9)): arv(*q)
        # pilhas de folhas, como as do vídeo
        for px_, py_, h, k in ((560, 700, .9, 0), (633, 668, 1.35, 1), (1410, 600, 1.1, 2)):
            x, y = chao(px_, py_); z = 0; rz = math.radians(45)
            while z < h:
                a = rz + R.uniform(-.05, .05); u, v = .55, .36; dx, dy = R.uniform(-.02, .02), R.uniform(-.02, .02); pts = [(i * u * math.cos(a) - j * v * math.sin(a) + dx, i * u * math.sin(a) + j * v * math.cos(a) + dy) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; placa(pts, z, .042, R.choice(("papel", "papel", "creme")), x, y); z += .048
            placa([(a_ * 1.0, b_) for a_, b_ in pts], z, .02, "laranja" if k % 2 else "papel", x, y)
    # ------------------------------------------------ pose
    def letra(s, ch, i):
        k = (ch, i)
        if k not in s.letr:
            cu = bpy.data.curves.new("t", "FONT"); cu.body = ch; f = s.c.cfg["fonte"]; cu.font = bpy.data.fonts.load(f, check_existing=True); cu.size = 1; cu.extrude = .10; cu.bevel_depth = .018; cu.bevel_resolution = 1; cu.resolution_u = 8; o = bpy.data.objects.new("t", cu); s.S.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
            v = np.array([q.co[:] for q in me.vertices]); alt = s.a.cap / 100 / CE; ref = s.ref if hasattr(s, "ref") else None
            if ref is None: s.ref = ref = T.altura(f, 1.0) * 1.0
            esc = alt / s._cap(f); v[:, 0] -= (v[:, 0].min() + v[:, 0].max()) / 2; base = v[:, 1].min(); me.vertices.foreach_set("co", np.stack([v[:, 0] * esc, -v[:, 2] * esc, (v[:, 1] - base) * esc], 1).ravel()); me.update(); me.materials.clear(); me.materials.append(mat(s.CORES[i % 4])); s.letr[k] = ob("L", me, None)
        return s.letr[k]
    def _cap(s, f):
        if not hasattr(s, "capv"): cu = bpy.data.curves.new("t", "FONT"); cu.body = "E"; cu.font = bpy.data.fonts.load(f, check_existing=True); o = bpy.data.objects.new("t", cu); s.S.collection.objects.link(o); bpy.context.view_layer.update(); s.capv = o.dimensions.y; bpy.data.objects.remove(o)
        return s.capv
    def pose(s, t):
        a, b = s.a, s.b; s.t = t; s.pi.pose(*a.pipo(t)); [mostra(o, False) for o in s.letr.values()]; usa = {}
        for (ch, x, h, rot, fl, i, w), prox in zip(a.letras(t), a.letras(t + .012)):
            o = s.letra(ch, i if t < b["pouso"] - .5 or t < b["pop"] + .02 else i + 4 * (i // 4)); n = usa.get(o.name, 0); usa[o.name] = 1
            if n: continue
            mostra(o, True); vira = math.acos(max(-1, min(1, fl))) * (1 if prox[4] < fl or fl > .9999 else -1) if fl < .999 else 0; bx = w * .42 / 100 * (1 if rot > 0 else -1) if rot else 0; o.matrix_world = Matrix.Translation((x / 100 + bx, 0, h / 100 / CE)) @ Matrix.Rotation(rot, 4, "Y") @ Matrix.Translation((-bx, 0, 0)) @ Matrix.Rotation(vira + .20, 4, "Z")
        q = a.cora(t); mostra_t = lambda v, k: [mostra(o, k) for o in v.children_recursive]; mostra_t(s.cora, bool(q))
        if q: x, h, r, sx, sy, ro = q; s.cora.location = (x / 100, -.05, h / 100 / CE); s.cora.rotation_euler = (0, ro, .15); k = r / 6000; s.cora.scale = (k * sx, k * sx, k * sy)
        q = a.grao(t); mostra(s.voa, bool(q))
        if q: x, y, r, ro = q; s.voa.location = (x / 100, -.6, (CH - y) / 100 / CE); s.voa.rotation_euler = (ro * .4, ro, 0); s.voa.scale = (r / 100,) * 3
        viv = {i: (x, y, r, ro, ch) for k, x, y, r, ro, i, ch in a.particulas(t)[:] if ch != 9999 and ch != CH + 52}
        for o, p in zip(s.part, a.part):
            q = viv.get(p["i"]); mostra(o, bool(q))
            if q: s._solto(o, *q, p["k"])
        ult = [q for q in a.particulas(t) if q[6] in (9999, CH + 52)]; mostra(s.cai, bool(ult))
        if ult: k, x, y, r, ro, i, ch = ult[0]; s._solto(s.cai, x, y, r, ro, CH + 52 if ch != 9999 else CH, "floco"); s.cai.location.y -= .5 if ch == 9999 else 0
        # balão, grãos, disco
        bl = a.balao(min(t, s.fixo))
        if bl and bl["q"] > .03:
            x, y, w, h, (tx, ty) = bl["x"], bl["y"], bl["w"], bl["h"], bl["tip"]; r = h * .36; pts = []; X, Y = w / 2 - r, h / 2 - r; C = lambda cx, cy, a0, a1, n=18: [(cx + r * math.cos(math.radians(v)), cy + r * math.sin(math.radians(v))) for v in np.linspace(a0, a1, n)]
            tx, ty = tx - x, y - ty; p1, p2 = C(X, -Y, -18, -18, 1)[0], C(X, -Y, -66, -66, 1)[0]; mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2; o = lambda g_, k_: (X + r * k_ * math.cos(math.radians(g_)), -Y + r * k_ * math.sin(math.radians(g_)))
            corpo = C(X, Y, 0, 90) + C(-X, Y, 90, 180) + C(-X, -Y, 180, 270) + C(X, -Y, -90, -66, 4); fecha = C(X, -Y, -18, 0, 4)[:-1]
            curvo = bez(p2, o(-58, 1.14), (mx + (tx - mx) * .5, my + (ty - my) * .72), (tx - 3, ty - 4), 10)[1:] + bez((tx + 3, ty + 4), (mx + (tx - mx) * .6, my + (ty - my) * .35), o(-30, 1.12), p1, 10)[:-1]
            reto = [(tx - 3, ty - 4), (tx + 3, ty + 4)]; pts = next((corpo + r_ + fecha for r_ in (curvo, reto) if not cruza(corpo + r_ + fecha)), C(X, Y, 0, 90) + C(-X, Y, 90, 180) + C(-X, -Y, 180, 270) + C(X, -Y, -90, 0)[:-1])       # rabicho que se cruza estraga a malha
            esp = .16 + .16 * bl["k"]; troca(s.bal, *chapa([(u / 100, v / 100) for u, v in pts], esp, min(.045, .10 * bl["q"])), liso=False); prof = .55 + 1.65 * bl["k"]; s.bal.location = s.fr(x, y, prof); mostra(s.bal, True)
        else: mostra(s.bal, False)
        dg = a.graos_digitando(t); dy = a.balao(t)["y"] - bl["y"] if bl and dg else 0; dg = [(x, y - dy, r) for x, y, r in dg]
        for i, o in enumerate(s.dig):
            k = i < len(dg) and dg[i][2] > 1; mostra(o, k)
            if k: x, y, r = dg[i]; o.location = s.fr(x, y, 2.2 - .16 - r / 100 * .36); o.scale = (r / 100,) * 3
        m = A.EASE["b"](A.clamp((t - b["limpo"] - .02) / .34)); mostra(s.marca, m > .02); s.marca.scale = (max(.02, m),) * 3; s.disc.rotation_euler = (0, 0, A.osc(t, b["pop"], .22, 1.6, 2.2)); k = 1 + .05 * A.osc(t, b["pop"], 1, 2.2, 4); s.disc.scale = (k, k, k)
        e = None; d = t - b["pim"]; tr = A.trilha
        if 0 <= d < .22: e = (600, 400, tr(d, [(0, 60, "l"), (.08, 230, "o"), (.12, 230, "l"), (.22, 0, "i")]), 9, .3, .6)
        d = t - b["pop"]
        if 0 <= d < .30: e = (1480, CH - 190, tr(d, [(0, 300, "l"), (.07, 540, "o"), (.10, 500, "l"), (.21, 0, "i")]), 15, .1, 1.35)
        mostra(s.est, bool(e) and e[2] > 3)
        if e and e[2] > 3: x, y, r, n, ph, pf = e; troca(s.est, *chapa([(r / 100 * (1 + .22 * math.sin(i * 2.3) if i % 2 == 0 else .46) * math.cos(ph + i * math.pi / n), r / 100 * (1 + .22 * math.sin(i * 2.3) if i % 2 == 0 else .46) * math.sin(ph + i * math.pi / n)) for i in range(2 * n)], .12, .02), liso=False); s.est.location = s.fr(x, y, pf)
        import random; R = random.Random(4)
        for i, o in enumerate(s.ris):
            an = i / 14 * 6.283 + R.uniform(-.12, .12); v = R.uniform(1700, 3000); l = 190 * (1 - d / .30) * R.uniform(.5, 1); r0 = 210 + v * d; mostra(o, 0 <= d < .28)
            if 0 <= d < .28: o.location = s.fr(1480 + math.cos(an) * r0, CH - 190 - math.sin(an) * r0, .4); o.rotation_euler = (0, -an, 0); o.scale = (max(.02, l / 100), 1, .07 * (1 - d / .32))
    def _solto(s, o, x, y, r, ro, ch, k):
        if ch < 9000 and o.name in s.afasta: ax, ad = s.afasta[o.name]; u = A.EASE["io"](A.clamp((s.t - s.b["pop"] - .25) / .5)); x += ax * u; ch += ad * u; y += ad * u
        d = (ch - CH) / 100 / SE; h = max(0, (ch - r * .62 - y)) / 100 / CE; h += 0 if k == "floco" else r * .16 / 100; e = r / 20 / 100 if k == "floco" else r * .8 / 100; o.location = (x / 100, -d, h + r * .62 / 100)
        if h > .5 and abs(x - 1490) < 210 and ch < 9000: o.location = (x / 100, 1.5, (CH - y) / 100 / CE - 1.5 * SE / CE)       # em voo, passa por trás dela
        o.rotation_euler = (ro * .7, ro, ro * .3) if k == "floco" else (ro + (1.35 if h < .02 else 0), ro * .4, 0); o.scale = (e, e, e)
    # ------------------------------------------------ render e câmera
    def janela(s, n):
        """Janela do mundo (centro e largura em px) que cobre a câmera nos dois quadros desta pose, com folga."""
        if n >= int(round(s.fixo * 30)): return 960.0, 540.0, 1920 * 1.012
        v = [s.a.camera((n + k) / 30) for k in range(s.c.cfg["passo"])]; L = min(c[0] - 960 / c[2] for c in v); Rr = max(c[0] + 960 / c[2] for c in v); To = min(c[1] - 540 / c[2] for c in v); Bo = max(c[1] + 540 / c[2] for c in v); w = max(Rr - L, (Bo - To) * 16 / 9) * 1.006; return (L + Rr) / 2, (To + Bo) / 2, w
    def _render(s, arq, reg=None):
        r = s.S.render; r.use_border = r.use_crop_to_border = bool(reg)
        if reg: x0, y0, x1, y1 = reg; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0 / RW, x1 / RW, 1 - y1 / RH, 1 - y0 / RH
        r.filepath = arq; bpy.ops.render.render(write_still=True)
    def _mira(s, cx, cy, w): s.cam.location = Vector((cx / 100, 0, 0)) + UP * ((CH - cy) / 100) + TRAS * 80; s.cam.data.ortho_scale = w / 100
    def _regioes(s, t):
        """No fim, com a câmera parada, só isto mexe (em px do mundo). O resto vem da placa do instante `fixo`."""
        b = s.b; r = [(1168, 0 if b["toc"] - .75 < t < b["toc"] + .15 else 400, 1925, 1010)]
        if any(abs(p[1] - q[1]) > .3 for p, q in zip(s.a.graos_digitando(t), s.a.graos_digitando(s.fixo))) : r.append((470, 270, 910, 480))
        if b["aponta"] + .28 < t < b["aponta"] + .30 + .05 * len(s.a.pal[2]) + .28: r.append((60, 730, 1190, 945))
        return r
    def imagem(s, n):
        """Pose do quadro n. Fica em disco: dá para parar e continuar."""
        if s.memo[0] == n: return s.memo[1]
        arq = f"{s.pasta}/f{n:04d}.png"; nf = int(round(s.fixo * 30)); t = n / 30; tmp = f"{s.pasta}/_t{os.getpid()}.png"
        if not os.path.exists(arq):
            if n > nf: placa = s.imagem(nf).copy()
            if not s.pronto: s._prepara()
            s.pose(t); jx, jy, w = s.janela(n); s._mira(jx, jy, w)
            if n <= nf: s._render(tmp); os.replace(tmp, arq)
            else:
                e = RW / w; m = 14
                for x0, y0, x1, y1 in s._regioes(t):
                    q = [int(max(0, (x0 - jx) * e + RW / 2)), int(max(0, (y0 - jy) * e + RH / 2)), int(min(RW, (x1 - jx) * e + RW / 2)), int(min(RH, (y1 - jy) * e + RH / 2))]; s._render(tmp, q); im = cv2.imread(tmp).astype(np.float32); h, l = im.shape[:2]; al = np.zeros((h, l), np.float32); al[m:-m, m:-m] = 1; al = cv2.blur(al, (m, m))[..., None]
                    if q[2] >= RW: al[m:-m, -2 * m:] = np.maximum(al[m:-m, -2 * m:], 1)
                    if q[1] <= 0: al[:2 * m, m:-m] = 1
                    d = placa[q[1]:q[1] + h, q[0]:q[0] + l]; d[:] = (d * (1 - al) + im * al + .5).astype(np.uint8)
                cv2.imwrite(arq, placa)
        s.memo = (n, cv2.imread(arq)); return s.memo[1]
    def quadro(s, t):
        p = s.c.cfg["passo"]; q = int(math.floor(t * 30 / p + 1e-6)) * p; im = s.imagem(q); jx, jy, w = s.janela(q); cx, cy, z, _ = s.a.camera(t); e = RW / w; k = z / e
        M = np.float32([[k, 0, 960 + ((jx - RW / 2 / e) - cx) * z + (k - 1) / 2], [0, k, 540 + ((jy - RH / 2 / e) - cy) * z + (k - 1) / 2]]); return cv2.warpAffine(im, M, (1920, 1080), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255
