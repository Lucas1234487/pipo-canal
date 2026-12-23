import bpy,sys,math,os,time
from mathutils import Vector
OUT='/tmp/la/rb/'; os.makedirs(OUT,exist_ok=True); W=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
def base(glb):
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=glb)
    S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.use_denoising=True; S.render.threads_mode='FIXED'; S.render.threads=2; S.render.film_transparent=True; S.cycles.max_bounces=4
    S.view_settings.view_transform='Standard'; S.render.image_settings.color_mode='RGBA'; S.render.use_persistent_data=True
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0
    return S,[x for x in S.objects if x.type=='MESH']
def area(S,n,loc,sz,e,col,t):
    d=bpy.data.lights.new(n,'AREA'); d.size=sz; d.energy=e; d.color=col; l=bpy.data.objects.new(n,d); S.collection.objects.link(l); l.location=loc; l.rotation_euler=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return l
def mat(n,col,met,rough,em=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Metallic'].default_value=met; b.inputs['Roughness'].default_value=rough
    if em: b.inputs['Emission Color'].default_value=(*em[0],1); b.inputs['Emission Strength'].default_value=em[1]
    return m
def coroa(S,m,n=11,c=(.003,.012,.442),r=(.087,.103),L=.165,tilt=.20):
    P=bpy.data.objects.new('coroa',None); S.collection.objects.link(P); P.location=c; P.rotation_euler=(tilt,0,-.12); obs=[]
    bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.05,major_segments=96,minor_segments=12); t=bpy.context.object; t.scale=(r[0],r[1],.10); obs.append(t)
    for k in range(n):
        a=-math.pi/2+(k-(n-1)/2)*(1.62*math.pi/(n-1)) ; d=Vector((math.cos(a),math.sin(a),0)); f=1-.22*abs((k-(n-1)/2)/((n-1)/2))
        bpy.ops.mesh.primitive_cone_add(vertices=4,radius1=.0125,radius2=.0004,depth=L*f); o=bpy.context.object; dr=Vector((d.x*.62,d.y*.62,1.0)).normalized(); o.rotation_mode='QUATERNION'; o.rotation_quaternion=dr.to_track_quat('Z','Y'); o.location=Vector((d.x*r[0],d.y*r[1],0))+dr*L*f*.5; obs.append(o)
    for o in obs: o.data.materials.clear(); o.data.materials.append(m); o.parent=P
    return obs
def cam(S,ang,dist,z,t,lens=100,res=1000):
    if not S.camera: c=bpy.data.cameras.new('c'); C=bpy.data.objects.new('c',c); S.collection.objects.link(C); S.camera=C
    C=S.camera; C.data.lens=lens; r=math.radians(ang); C.location=(dist*math.sin(r),-dist*math.cos(r),z); C.rotation_euler=(Vector(t)-C.location).to_track_quat('-Z','Y').to_euler(); S.render.resolution_x=S.render.resolution_y=res
def passes(S,Ls,nome,sp):
    S.cycles.samples=sp
    for l in Ls:
        f=f'{OUT}{nome}_{l.name}.png'
        if os.path.exists(f): continue
        for x in Ls: x.hide_render=(x is not l)
        S.render.filepath=f; bpy.ops.render.render(write_still=True)
B='/tmp/la/dl/bust/marble_bust_01_2k.gltf'
def busto(m=None,crown=True,gold=None):
    S,o=base(B)
    if m: 
        for x in o: x.data.materials.clear(); x.data.materials.append(m())
    c=coroa(S,gold() if gold else mat('ouro',(1,.62,.22),1,.22)) if crown else []
    return S,o,c
T=(0,0,.30)
def luzes(S,ang=0):
    r=math.radians(ang); R=lambda x,y,z:(x*math.cos(r)-y*math.sin(r),x*math.sin(r)+y*math.cos(r),z)
    return [area(S,'key',R(-.75,-.75,.85),.25,13,(1,.80,.56),T),area(S,'fill',R(.85,-.6,.35),.5,7,(.5,.66,1),T),area(S,'rim',R(.45,.9,.95),.35,22,(1,.86,.62),T)]
bronze=lambda:mat('bronze',(.36,.19,.075),1,.38)
if 'teste' in W:
    S,o,c=busto(); Ls=luzes(S); cam(S,0,1.75,.36,(0,0,.33),70,600); passes(S,Ls,'t_f',24); cam(S,45,1.75,.36,(0,0,.33),70,600); passes(S,Ls,'t_p',24)
    S,o,c=busto(bronze); Ls=luzes(S); cam(S,12,1.3,.06,(0,0,.33),45,600); passes(S,Ls,'t_b',24)
    S,o=base('/tmp/la/dl/horse/horse_statue_01_2k.gltf'); print([x.dimensions for x in o]); d=max(o,key=lambda x:x.dimensions.z).dimensions; 
    Ls=[area(S,'key',(-1*d.x,-3*d.x,2*d.z),d.x,60*d.x*d.x,(1,.8,.55),(0,0,d.z/2))]; cam(S,0,4.6*max(d),d.z*.5,(0,0,d.z*.5),70,600); passes(S,Ls,'t_h0',24); cam(S,90,4.6*max(d),d.z*.5,(0,0,d.z*.5),70,600); passes(S,Ls,'t_h9',24)
if 'stills' in W:
    for cr in (1,0):
        S,o,c=busto(crown=bool(cr)); Ls=luzes(S); s='c' if cr else 's'
        cam(S,0,1.75,.36,(0,0,.335),102,1300); passes(S,Ls,f'frente_{s}',40)
        cam(S,45,1.75,.36,(0,0,.335),102,1300); passes(S,luzes(S,45) if 0 else Ls,f'perfil_{s}',40)
    S,o,c=busto(bronze,gold=bronze); Ls=luzes(S); cam(S,12,1.3,.06,(0,0,.34),62,1300); passes(S,Ls,'bronze',40)
    # caído
    P=bpy.data.objects.new('P',None); S.collection.objects.link(P)
    for x in list(S.objects):
        if x.type in('MESH','EMPTY') and x is not P and not x.parent: x.parent=P
    P.rotation_euler=(math.radians(8),math.radians(-68),math.radians(18)); P.location=(.22,0,.03); cam(S,0,1.6,.17,(0,0,.17),60,1300); passes(S,Ls,'caido',40)
if 'orb' in W:
    S,o,c=busto(); Ls=luzes(S)[0::2]; N=60
    for i in range(N): cam(S,-24+48*i/(N-1),1.75,.36,(0,0,.335),102,900); passes(S,Ls,f'orb/{i:03d}',9)
if 'orbb' in W:
    S,o,c=busto(bronze,gold=bronze); Ls=luzes(S)[0::2]; N=52
    for i in range(N): cam(S,-14+36*i/(N-1),1.3,.05+.03*i/N,(0,0,.34),62,900); passes(S,Ls,f'orbb/{i:03d}',9)

if 'cavalo' in W:
    S,o=base('/tmp/la/dl/horse/horse_statue_01_2k.gltf'); g=mat('g',(1,.66,.28),1,.33)
    for x in o: x.data.materials.clear(); x.data.materials.append(g)
    dz=.22; Ls=[area(S,'key',(-.5,-.6,.5),.2,5,(1,.8,.55),(0,0,.12)),area(S,'rim',(.3,.6,.5),.3,9,(1,.85,.6),(0,0,.12))]
    for i in range(24):
        a=2*math.pi*i/24
        for x in o: x.rotation_mode='XYZ'; x.rotation_euler=(0,.17*math.sin(a),.10*math.sin(a+1.2))
        cam(S,0,1.1,.12,(0,0,.115),130,520); passes(S,Ls,f'cavalo/{i:02d}',10)
if 'moeda' in W:
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.use_denoising=True; S.render.threads_mode='FIXED'; S.render.threads=2; S.render.film_transparent=True; S.view_settings.view_transform='Standard'; S.render.image_settings.color_mode='RGBA'; S.render.use_persistent_data=True
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=.12; w.node_tree.nodes['Background'].inputs[0].default_value=(1,.8,.55,1)
    P=bpy.data.objects.new('P',None); S.collection.objects.link(P)
    def face(img,z,flip):
        bpy.ops.mesh.primitive_circle_add(vertices=128,radius=1,fill_type='NGON'); o=bpy.context.object; uv=o.data.uv_layers.new(name='u') if not o.data.uv_layers else o.data.uv_layers[0]
        for lp in o.data.loops: v=o.data.vertices[lp.vertex_index].co; uv.data[lp.index].uv=((-v.x if flip else v.x)*.5+.5,v.y*.5+.5)
        o.location.z=z; m=mat('f',(1,.7,.3),.85,.32); nt=m.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); b=nt.nodes['Principled BSDF']; nt.links.new(t.outputs['Color'],b.inputs['Base Color']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Distance'].default_value=.035*(-1 if flip else 1); bp.inputs['Strength'].default_value=.8; nt.links.new(t.outputs['Color'],bp.inputs['Height']); nt.links.new(bp.outputs['Normal'],b.inputs['Normal']); o.data.materials.append(m); o.parent=P
    face('/tmp/la/mus/ptol_0_tex.png',.075,False); face('/tmp/la/mus/ptol_1_tex.png',-.075,True)
    bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=1.0,depth=.15,end_fill_type='NOTHING'); o=bpy.context.object; o.data.materials.append(mat('b',(.85,.55,.18),1,.35)); o.parent=P
    Ls=[area(S,'key',(-3,-4,3),1.2,900,(1,.88,.68),(0,0,0)),area(S,'rim',(3,3,3),1.5,900,(.7,.8,1),(0,0,0))]
    N=66
    for i in range(N):
        u=i/(N-1); e=1-(1-u)**2.4; a=-2.0*math.pi*(1-e)+ .0
        P.rotation_euler=(math.pi/2,0,0); P.rotation_mode='XYZ'; from mathutils import Euler,Matrix
        P.matrix_world=Matrix.Rotation(a+.22*(1-u)-.10,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'); cam(S,0,6,.35,(0,0,0),85,900); passes(S,[Ls[0]] if 0 else Ls,f'moeda/{i:03d}',8)
