"""Camadas 3D do filme, uma imagem por item. Uso: python3 filme3d.py INICIO PASSO ESCALA AMOSTRAS PASTA [so=nome]
As luzes vão separadas nos canais: R = Sol, G = ouro (rosto e asas), B = prata. A composição dá cor e força a cada uma, quadro a quadro."""
import sys, os, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import veu
from veu import *
CAMS = dict(aberta=dict(CAM), perto=dict(pos=V(1.5, -2.7, 4.9), alvo=V(0, .32, 0), vert=52.))
NL = 90   # quadros do ciclo do pano (6 s a 15 q/s)
RAIOS = np.linspace(.74, 1.30, 40)
ITENS = [("pano", "aberta", i) for i in range(NL)] + [("mao", "aberta", i) for i in range(40)] + [("solta", "aberta", i) for i in range(18)] + [("pano", "perto", i) for i in range(0, 56)] + [("mao", "perto", i) for i in range(0, 24)]
def tecido(fase):
    """véu na fase dada: as dobras correm para o vazio do rosto; o ciclo fecha"""
    c = corpo(); d = np.load(CACHE); v0 = d["v"].astype(float); F = d["f"]; C, n = rosto(c); q = v0 - C; dist = np.linalg.norm(q, axis=1); N = normais(v0, F); th = np.arctan2(q[:, 0], q[:, 2] - .3 * q[:, 1]); a = nz3(v0, .35, 21); onda = np.sin(2.3 * dist + fase + 3 * a + 2 * np.sin(3 * th)) * .5 + np.sin(4.1 * dist + 2 * fase + 5 * a + 4 * np.sin(2 * th + 1)) * .28; pes = sua(.6, 2.2, dist) * (1 - sua(7.5, 9.5, dist)) * sua(1.75, 2.8, np.linalg.norm(v0, axis=1)); v = v0 + N * (onda * .13 * pes)[:, None]
    v, viv = suga(v, c, fase=fase); M_ = [i for i in range(len(c.v)) if c.M[i, [j for j, b in enumerate(c.ordem) if b.startswith(("finger", "metacarpal", "wrist"))]].sum() > .6]; dm = cKDTree(c.pele()[M_]).query(v0)[0]; vb_, _ = suga(v0, c); fora = (dm < .40) | ((np.linalg.norm(vb_, axis=1) < 1.75) & (vb_[:, 2] > -.35)); F = F[~fora[F].any(1)]; u = np.unique(F); mp = np.zeros(len(v), int); mp[u] = np.arange(len(u)); return barra(v[u], mp[F]) * S, mp[F], viv[u]
def cena(tipo, i, cam):
    m = m_marmore(); fase = 2 * math.pi * (i / NL if tipo == "pano" else 0); v, F, viv = tecido(fase); o = malha("veu", v, F, m, {"rep": v / 1., "vivo": viv}); q = o.modifiers.new("a", "SMOOTH"); q.factor = .5; q.iterations = 5; q = o.modifiers.new("s", "SUBSURF"); q.levels = q.render_levels = 1; q = o.modifiers.new("t", "SOLIDIFY"); q.thickness = .05
    if tipo == "pano": return RS
    o.is_holdout = True; R = 1.12 if tipo == "solta" else float(RAIOS[i]); c = corpo(R, .012 * i if tipo == "solta" else 0.); u, f = compacta(c.f["body"]); w = c.M[u][:, [k for k, b in enumerate(c.ordem) if b.startswith(("lowerarm", "wrist", "finger", "metacarpal", "upperarm"))]].sum(1); f = [g for g in f if min(w[k] for k in g) > .5]; p = c.pele()[u] * S; o = malha("maos", p, f, m, {"rep": c.v[u] * S, "vivo": np.ones(len(p))}); q = o.modifiers.new("s", "SUBSURF"); q.levels = q.render_levels = 2; return R
def item(tipo, cam, i, esc, am, pasta):
    t = time.time(); s = abre(); veu.CAM.update(CAMS["aberta"]); R = cena(tipo, i, cam); veu.CAM.update(CAMS[cam]); camera(s); veu.CAM.update(CAMS["aberta"]); r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, int(100 * esc); s.cycles.samples = am; r.image_settings.exr_codec = "DWAA"
    esfera(s, "luz_sol", R, m_luz("sol", (1., 0., 0.), 26. * (RS / R) ** 2), visible_camera=False); esfera(s, "recorte", R * .998, m_luz("n", (0, 0, 0), 0.), is_holdout=True, visible_diffuse=False, visible_glossy=False, visible_shadow=False)
    luz_rosto(s); [area(s, *l) for l in LUZES]; area(s, V(0, -2.75, .7) + V(0, .3, 1.), V(0, 1.5, 0), 420, (1., .72, .42), 3.)
    for o in s.objects:
        if o.type == "LIGHT": o.data.color = (0, 1, 0) if o.data.color[2] < .6 else (0, 0, 1)
    w = s.world.node_tree.nodes["Background"].inputs; w[0].default_value = (0, 0, 1, 1); w[1].default_value = .004
    if tipo != "pano" and cam == "aberta": r.use_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = .2, .8, .28, .62
    r.filepath = f"{pasta}/{tipo}_{cam}_{i:03d}.exr"; bpy.ops.render.render(write_still=True); print("item", tipo, cam, i, round(time.time() - t), "s", flush=True)
if __name__ == "__main__":
    a, p, esc, am, pasta = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]; os.makedirs(pasta, exist_ok=True)
    for t, c, i in ITENS[a::p]:
        if not os.path.exists(f"{pasta}/{t}_{c}_{i:03d}.exr"): item(t, c, i, esc, am, pasta)
