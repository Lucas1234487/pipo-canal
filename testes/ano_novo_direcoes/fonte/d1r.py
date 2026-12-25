import bpy,numpy as np,math,cv2,sys
W,H=1080,1920
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
ht=np.load('ht.npy').astype('float32');nx,ny=720,1280
h=cv2.resize(cv2.GaussianBlur(ht,(0,0),1.2),(nx,ny),interpolation=cv2.INTER_AREA)
u=1/1080. ; x,y=np.meshgrid((np.arange(nx)+.5)/nx,(np.arange(ny)+.5)/ny)
v=np.stack([(x-.5)*1.0,h*u*1.25,(.5-y)*H*u],-1).reshape(-1,3); v[:,1]*=-1
i=np.arange(nx*ny).reshape(ny,nx);q=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4)
me=bpy.data.meshes.new('p');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel().astype('f'))
me.loops.add(q.size);me.loops.foreach_set('vertex_index',q.ravel().astype('i'));me.polygons.add(len(q));me.polygons.foreach_set('loop_start',np.arange(0,q.size,4,dtype='i'))
uv=me.uv_layers.new();uu=np.stack([x,1-y],-1).reshape(-1,2)[q.ravel()];uv.data.foreach_set('uv',uu.ravel().astype('f'));me.update();me.shade_smooth()
o=bpy.data.objects.new('p',me);sc.collection.objects.link(o)
m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF']
def tex(f,raw):
    t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load('/tmp/ano_novo_dir/'+f)
    if raw:t.image.colorspace_settings.name='Non-Color'
    return t
l.new(tex('col.png',0).outputs[0],b.inputs['Base Color']);l.new(tex('rough.png',1).outputs[0],b.inputs['Roughness'])
bu=n.new('ShaderNodeBump');bu.inputs['Distance'].default_value=100/1080*.5;bu.inputs['Strength'].default_value=.55;l.new(tex('ht.png',1).outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
b.inputs['Coat Weight'].default_value=.5;b.inputs['Coat Roughness'].default_value=.12
me.materials.append(m)
def area(loc,tgt,sx,sy,e,c):
    d=bpy.data.lights.new('a','AREA');d.shape='RECTANGLE';d.size=sx;d.size_y=sy;d.energy=e;d.color=c
    a=bpy.data.objects.new('a',d);sc.collection.objects.link(a);a.location=loc
    from mathutils import Vector
    a.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-1.7,-1.0,1.7),(0,0,.1),.3,.3,150,(1,.83,.6))
area((1.6,-1.6,-.2),(0,0,0),.8,1.6,16,(.6,.75,1))
area((0,-2.2,-1.6),(0,0,-.3),1.4,.5,20,(1,.62,.32))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.35,.42,.6,1);w.node_tree.nodes['Background'].inputs[1].default_value=.38
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
from mathutils import Vector
co.location=(-.16,-3.0,-.30);co.rotation_euler=(Vector((0,0,0))-co.location).to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=66.5
c.dof.use_dof=False
sc.render.engine='CYCLES';sc.cycles.samples=int(sys.argv[1]);sc.cycles.use_denoising=True;sc.cycles.max_bounces=4
sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.resolution_percentage=int(sys.argv[2])
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=float(sys.argv[3])
sc.render.image_settings.file_format='PNG';sc.render.filepath='/tmp/ano_novo_dir/r1.png';bpy.ops.render.render(write_still=True)
