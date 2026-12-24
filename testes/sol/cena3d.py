"""Monta uma cena e rende no Cycles, em luz linear (EXR com transparência). Uso: python3 cena3d.py CENA CAMADA ESCALA AMOSTRAS SAIDA
Camadas: 'g' e 'p' (cada figura, com o Sol recortado na frente do que está atrás dele) e 'manto'. O Sol ilumina, mas quem o desenha é a composição."""
import math, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from mathutils import Vector
from figuras import *
from quadros_sol import CENAS
P_ = lambda v: Vector((v[0], -v[2], v[1]))

def abre():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = "CYCLES"; c = s.cycles; c.device = "CPU"; c.use_denoising = True; c.max_bounces = 5; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transparent_max_bounces = 28; c.sample_clamp_indirect = 6; c.caustics_reflective = c.caustics_refractive = False
    s.render.film_transparent = True; s.view_settings.view_transform = "Raw"; r = s.render.image_settings; r.file_format = "OPEN_EXR"; r.color_mode = "RGBA"; r.color_depth = "16"; w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.012, .02, .05, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .5; return s
def area(s, p, alvo, e, cor, t):
    l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.color = cor; l.size = t; o = bpy.data.objects.new("l", l); o.location = P_(p); o.rotation_euler = (P_(alvo) - o.location).to_track_quat("-Z", "Y").to_euler(); s.collection.objects.link(o); return o
def camera(s, pos, alvo, larg, lente=50, rola=0.):
    """larg = largura do quadro, em dm, na distância do alvo"""
    c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", c); s.collection.objects.link(o); s.camera = o; o.location = P_(pos); d = P_(alvo) - o.location; q = d.to_track_quat("-Z", "Y"); o.rotation_euler = q.to_euler(); o.rotation_euler.rotate_axis("Z", math.radians(rola)); c.sensor_fit = "HORIZONTAL"; c.angle_x = 2 * math.atan(larg / 2 / d.length); return o
def esfera(s, n, r, m, **vis):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=r); o = bpy.context.object; o.name = n; bpy.ops.object.shade_smooth(); o.data.materials.append(m)
    for k, v in vis.items(): setattr(o, k, v)
    return o

def rende(nome, camada, esc, am, saida):
    t0 = time.time(); C = CENAS[nome]; s = abre(); r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, int(100 * esc); s.cycles.samples = am; cam = camera(s, **C["cam"]); Rs = C["Rs"]
    if Rs > 0:
        esfera(s, "luz_sol", Rs, m_luz("sol", C.get("cor_sol", (1., .62, .26)), C["luz_sol"]), visible_camera=False); esfera(s, "recorte", Rs * .998, m_luz("nada", (0, 0, 0), 0.), is_holdout=True, visible_diffuse=False, visible_glossy=False, visible_shadow=False, visible_transmission=False)
    for l in C["luzes"]: area(s, *l)
    if camada in ("g", "manto") and C.get("g"):
        g = Gravidade(); C["g"](g)
        if camada == "g": g.monta(**C["monta_g"])
        else: g.manto(sol=V(0, 0, 0), **C["manto"]); [poco(**C["poco"]) for _ in (1,) if "poco" in C]
    if camada == "p" and C.get("p"): p = Pressao(niveis=C.get("niveis", 2)); C["p"](p)
    print("montado", round(time.time() - t0)); r.filepath = saida; bpy.ops.render.render(write_still=True); print(nome, camada, round(time.time() - t0), "s")
if __name__ == "__main__": n, c, e, a, o = sys.argv[1:6]; rende(n, c, float(e), int(a), o)
