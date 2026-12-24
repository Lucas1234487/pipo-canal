# Boneca 3D da Pipo (tirada de cena_final_longo/mundo3d.py, sem dependencias) + ajudantes de atuacao para ela viver ao fundo das cenas
import math,bpy
import numpy as np
from mathutils import Matrix,Vector
PE_ESPIGA,PE_PIPOCA=284.0,206.0
BASE={'forma': 'espiga', 'mao_l': (-158, 188), 'mao_r': (158, 188), 'fx': 0.0, 'fy': 0.0, 'olhar': (0, 0), 'lid': 0.16, 'pisca': 0.0, 'sob_l': 0.0, 'sob_r': 0.1, 'boca': 'reta', 'abre': 0.0, 'pes': (0, 0, 0, 0), 'seda': 0.0, 'seda_y': 0.0, 'laco': 0.0, 'chiq': (0, 0), 'incha': 0.0, 'rubor': 0.0, 'buraco': False, 'grao_mao': False, 'aponta': None}
def mix(a,b,k): return tuple(x*(1-k)+y*k for x,y in zip(a,b))
CE,SE=1.0,0.0; COSTAS=True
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
    LOB = [(0.0, -110.0, 118.0), (-100.0, -50.0, 96.0), (100.0, -50.0, 96.0), (-80.0, 50.0, 92.0), (80.0, 50.0, 92.0), (0.0, 80.0, 100.0), (0.0, -195.0, 80.0), (-60.0, -170.0, 70.0), (60.0, -170.0, 70.0)]
    def __init__(s):
        s.raiz = vazio(); s.giro = vazio(s.raiz); s.esp, s.pip = [], []; g = s.giro; L = PE_ESPIGA
        s.mcorpo = mat("corpo", PAL["milho"], .04, 14); s.mgrao = mat("graos", PAL["milho_l"], .03, 14); s.CZ, s.RA, s.RB, s.RZ = 291.0, 136.0, 122.0, 267.0
        c = esfera("corpo", s.mcorpo, (s.RA, s.RB, s.RZ), (0, 0, s.CZ), g); s.esp.append(c); s.grao = None; cubo = s._cubo()
        for i, yy in enumerate(range(-150, 0, 30)):            # grãos de verdade, em volta do corpo
            z = 12 - yy * 1.55; rr = math.sqrt(max(.02, 1 - ((z - s.CZ) / s.RZ) ** 2)); n = max(6, int(2 * math.pi * s.RA * rr / 46))
            for k in range(n):
                a = 2 * math.pi * (k + (.5 if i % 2 else 0)) / n; x, y = math.sin(a) * s.RA * rr, -math.cos(a) * s.RB * rr
                if y > 60 and not COSTAS: continue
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
        s.esferas = [(x, 0 if r > 80 else (-14 if (i % 2) else 6), PE_PIPOCA - y, r) for i, (x, y, r) in enumerate(s.LOB)]; atras = [(x * .8, 55, z, r * .9) for x, y, z, r in s.esferas]
        s.pip.append(ob("corpo_p", _funde([junta(s.esferas + atras + [(0, 10, 130, 110)], "pipoca")], 7, 9, "pipoca"), None, g))
        s.chiq = []
        for sx in (-1, 1):
            v = vazio(g); v.location = (sx * 128, 0, PE_PIPOCA + 205); s.pip.append(ob("ch", _funde([junta([(sx * x - sx * 128, 0, -(y + 205), r) for x, y, r in ((170, -230, 52), (205, -175, 42), (205, -270, 40))], "pipoca")], 6, 5, "pipoca"), None, v)); l = s._laco(g, .85); s.pip += l[1:]; s.chiq.append((v, l[0], sx))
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
        p = {**BASE, **p}; pip = p["forma"] == "pipoca"; PE = PE_PIPOCA if pip else PE_ESPIGA; s.raiz.location = (x / 100, 0, h / 100 / CE + .015); s.raiz.rotation_euler = (0, rot - incl, 0); s.raiz.scale = (e * sx / 100, e * sx / 100, e * sy / 100)
        q = 1 + p["incha"]; s.giro.rotation_euler = (0, 0, p["fx"] * .62); s.giro.scale = (q, q, 1); [mostra(o, not pip) for o in s.esp]; [mostra(o, pip) for o in s.pip]; ru = p["rubor"]
        for m, a, b in ((s.mcorpo, PAL["milho"], (.90, .17, .02)), (s.mgrao, PAL["milho_l"], (.98, .27, .04))): m.node_tree.nodes["cor"].outputs[0].default_value = (*mix(a, b, .55 * ru), 1)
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

def _funde(mes, voxel, it, m):
    """Une as bolas numa casca só e amacia as emendas: vira pipoca, não cacho de uva."""
    import bmesh; bm = bmesh.new(); [bm.from_mesh(x) for x in mes]; me = bpy.data.meshes.new("u"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("u", me); bpy.context.scene.collection.objects.link(o); r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = voxel; r.use_smooth_shade = True; q = o.modifiers.new("s", "SMOOTH"); q.factor = .5; q.iterations = it
    bpy.context.view_layer.update(); n = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); n.materials.clear(); n.materials.append(mat(m)); n.polygons.foreach_set("use_smooth", [True] * len(n.polygons)); return n

class Pipa:
    """Pipo no mundo da cena: tam = altura em unidades da cena; giro 0 olha para -y (camera), pi de costas."""
    def __init__(s,pos,tam=1.2,giro=0):
        s.pi=Pipo3D(); s.r=vazio(); s.pi.raiz.parent=s.r; s.r.location=pos; s.r.rotation_euler=(0,0,giro); s.r.scale=(tam/6.4,)*3
        for o in s.pi.pip: pass
    def pose(s,h=0,rot=0,sy=1.0,sx=None,**p): s.pi.pose(p,0,h,1.0,sx or 1/math.sqrt(sy),sy,rot,0)
    def touca(s):   # touca de dormir, ponta caida
        q=bez((0,0,470),(0,0,640),(60,-10,700),(150,-30,560),16); vs=[];n=18
        for i,c in enumerate(q):
            r=118*(1-i/15.)**.8+7; vs+=[(c[0]+r*math.cos(2*math.pi*k/n),c[1]+r*.92*math.sin(2*math.pi*k/n),c[2]) for k in range(n)]
        o=ob("touca",malha(vs,[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(15) for k in range(n)]),mat("la_azul",(.10,.17,.34),.08,40),s.pi.giro)
        esfera("pompom",mat("la_creme",(.8,.74,.6),.08,40),30,(150,-30,545),s.pi.giro)
        bpy.context.view_layer.update(); b=[(128*math.cos(a),118*math.sin(a),470) for a in np.linspace(0,2*math.pi,30)]; ob("barra",malha(*tubo(b,17,10,False)),mat("la_creme"),s.pi.giro); [mostra_fix(o) for o in s.pi.seda]
    def festa(s):   # chapeuzinho de festa
        n=24; vs=[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z) for r,z in((92,505),(4,735)) for k in range(n)]; o=ob("chapeu",malha(vs,[(k,(k+1)%n,n+(k+1)%n,n+k) for k in range(n)]),mat("festa",(.55,.03,.05),.04),s.pi.giro)
        for j,z in enumerate((545,600,655)): r=92-(z-505)*.383; ob("faixa",malha(*tubo([((r+2)*math.cos(a),(r+2)*math.sin(a),z+14*math.sin(a*2)) for a in np.linspace(0,2*math.pi,30)],7,8,False)),mat("ouro_f",(.95,.62,.12)),s.pi.giro)
        esfera("pomp",mat("ouro_f"),30,(0,0,740),s.pi.giro)
    def cachecol(s):
        b=[(150*math.cos(a),140*math.sin(a),205+8*math.sin(a*3)) for a in np.linspace(0,2*math.pi,32)]; ob("cach",malha(*tubo(b,30,12,False)),mat("cachecol",(.50,.05,.05),.10,40),s.pi.giro); ob("cach2",malha(*tubo([(70,-150,200),(82,-172,140),(76,-168,70)],27,12)),mat("cachecol"),s.pi.giro)
def mostra_fix(o): o.scale=(.001,)*3
def passo(f,amp=1.0):   # f em ciclos: pes, pulo (px) e maos
    a,c=math.sin(2*math.pi*f),math.cos(2*math.pi*f); return dict(pes=(max(0,a)*34*amp,max(0,-a)*34*amp,-c*30*amp,c*30*amp),h=abs(math.sin(2*math.pi*f))*26*amp,mao_l=(-150,130+60*c*amp),mao_r=(150,130-60*c*amp),seda=26*math.sin(2*math.pi*f-1)*amp,seda_y=-16*abs(c)*amp)
def pisca(t,ts): return 1.0 if any(abs(t-q)<.06 for q in ts) else 0.0
