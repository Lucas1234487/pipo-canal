# biblioteca do mundo de papel (Blender 5.x, Cycles CPU). Camera ortografica fixa por plano; o movimento de camera e 2D (compoe.py)
import bpy,math,random,os,time
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
THREADS=int(os.environ.get('NUCLEOS','1'))
PAL=dict(papel=(.93,.88,.78),creme=(.86,.77,.62),laranja=(.95,.28,.05),azul=(.05,.14,.30),petroleo=(.04,.25,.30),verde=(.16,.33,.20),musgo=(.30,.40,.20),areia=(.72,.55,.33),terra=(.45,.24,.13),vinho=(.36,.06,.08),rosa=(.85,.45,.36),amarelo=(.95,.62,.12),cinza=(.42,.44,.46),escuro=(.05,.06,.09),pele1=(.72,.44,.28),pele2=(.35,.18,.10),pele3=(.88,.62,.45))
def nova(fundo=(.55,.66,.68),amb=.75,sol=3.2,ang=(48,0,-62),cor=(1,.90,.74),macio=6):
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; r=S.render; c=S.cycles if hasattr(S,'cycles') else None
    r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=5; c.use_adaptive_sampling=False; c.max_bounces=1; c.diffuse_bounces=1; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_quality='FAST'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='FAST'; c.seed=3
    r.threads_mode='FIXED'; r.threads=THREADS; r.use_persistent_data=True; S.view_settings.view_transform='Standard'; r.image_settings.file_format='PNG'; r.image_settings.compression=15
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    if not w.node_tree.nodes.get('World Output'): ou=w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(b.outputs[0],ou.inputs[0])
    b.inputs[0].default_value=(*fundo,1); b.inputs[1].default_value=amb
    d=bpy.data.lights.new('sol','SUN'); d.energy=sol; d.angle=math.radians(macio); d.color=cor; o=bpy.data.objects.new('sol',d); S.collection.objects.link(o); o.rotation_euler=[math.radians(a) for a in ang]
    return S
def mat(nome,cor=None,img=None,folhas=0,var=.05):
    k=str((nome,folhas,img)); m=bpy.data.materials.get(k)
    if m: return m
    m=bpy.data.materials.new(k); m.use_nodes=True; N=m.node_tree; N.nodes.clear(); n=N.nodes.new; l=N.links.new
    o=n('ShaderNodeOutputMaterial'); d=n('ShaderNodeBsdfDiffuse'); l(d.outputs[0],o.inputs[0]); g=n('ShaderNodeNewGeometry')
    if img: t=n('ShaderNodeTexImage'); t.image=bpy.data.images.load(img,check_existing=True); base=t.outputs[0]
    else: rgb=n('ShaderNodeRGB'); rgb.outputs[0].default_value=(*(cor or PAL[nome]),1); base=rgb.outputs[0]
    z=n('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=26; z.inputs['Detail'].default_value=3; l(g.outputs['Position'],z.inputs['Vector'])
    mr=n('ShaderNodeMapRange'); mr.inputs[1].default_value=.3; mr.inputs[2].default_value=.7; mr.inputs[3].default_value=1-var*2; mr.inputs[4].default_value=1+var; l(z.outputs[0],mr.inputs[0]); fator=mr.outputs[0]
    if folhas:  # linhas de folha na lateral da pilha
        s=n('ShaderNodeSeparateXYZ'); l(g.outputs['Position'],s.inputs[0]); q=n('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=folhas; l(s.outputs[2],q.inputs[0]); fl=n('ShaderNodeMath'); fl.operation='FLOOR'; l(q.outputs[0],fl.inputs[0])
        wn=n('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='1D'; l(fl.outputs[0],wn.inputs['W']); mr2=n('ShaderNodeMapRange'); mr2.inputs[3].default_value=.70; mr2.inputs[4].default_value=1.06; l(wn.outputs[0],mr2.inputs[0]); mu=n('ShaderNodeMath'); mu.operation='MULTIPLY'; l(fator,mu.inputs[0]); l(mr2.outputs[0],mu.inputs[1]); fator=mu.outputs[0]
    vm=n('ShaderNodeVectorMath'); vm.operation='SCALE'; l(base,vm.inputs[0]); l(fator,vm.inputs['Scale']); l(vm.outputs[0],d.inputs[0]); return m
def obj(nome,vs,fs,m,loc=(0,0,0),rz=0,uv=None):
    me=bpy.data.meshes.new(nome); me.from_pydata(vs,[],fs); me.update(); o=bpy.data.objects.new(nome,me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler[2]=rz
    for x in (m if isinstance(m,list) else [m]): me.materials.append(x)
    if uv:
        u=me.uv_layers.new()
        for p in me.polygons:
            for li in p.loop_indices: u.data[li].uv=uv(me.vertices[me.loops[li].vertex_index].co)
    return o
def caixa(nome,sx,sy,sz,m,loc=(0,0,0),rz=0,topo=None,afina=1):
    a,b=sx/2,sy/2; c,d=a*afina,b*afina
    vs=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0),(-c,-d,sz),(c,-d,sz),(c,d,sz),(-c,d,sz)]; fs=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    o=obj(nome,vs,fs,[m,topo] if topo else m,loc,rz,uv=lambda v:(v.x/sx+.5,v.y/sy+.5))
    if topo: o.data.polygons[1].material_index=1
    return o
def placa(nome,pts,esp,m,loc=(0,0,0),rz=0):  # recorte deitado: contorno extrudado em z
    n=len(pts); vs=[(x,y,0) for x,y in pts]+[(x,y,esp) for x,y in pts]
    return obj(nome,vs,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,loc,rz)
def recorte_em_pe(nome,pts,esp,m,loc=(0,0,0),rz=0,uv=None):  # contorno (x,z), espessura em y
    n=len(pts); vs=[(x,0,z) for x,z in pts]+[(x,esp,z) for x,z in pts]
    return obj(nome,vs,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[((i+1)%n,i,n+i,n+(i+1)%n) for i in range(n)],m,loc,rz,uv)
def camera(S,alvo,larg,res,elev=30,az=45,dist=60):
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.sensor_fit='HORIZONTAL'; c.ortho_scale=larg; c.clip_end=300; o=bpy.data.objects.new('c',c); S.collection.objects.link(o); S.camera=o
    e,a=math.radians(elev),math.radians(az); d=Vector((math.cos(e)*math.sin(a),-math.cos(e)*math.cos(a),math.sin(e))); o.location=Vector(alvo)+d*dist; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    S.render.resolution_x,S.render.resolution_y=res; bpy.context.view_layer.update(); return o
def px(S,p): v=w2c(S,S.camera,Vector(p)); return v.x*S.render.resolution_x,(1-v.y)*S.render.resolution_y
def render(S,arq,caixa_px=None,am=None):
    r=S.render; W,H=r.resolution_x,r.resolution_y
    if am: S.cycles.samples=am
    r.use_border=r.use_crop_to_border=bool(caixa_px)
    if caixa_px: x0,y0,x1,y1=caixa_px; r.border_min_x=x0/W; r.border_max_x=x1/W; r.border_min_y=1-y1/H; r.border_max_y=1-y0/H
    r.filepath=arq; t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t
