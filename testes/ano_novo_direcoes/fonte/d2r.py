import bpy,numpy as np,math,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;D='/tmp/ano_novo_dir/'
U=1/1080.
def mat(name,img=None,cor=(1,1,1),alpha=False,rough=.85,sss=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.25
    if img:
        t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(D+img);l.new(t.outputs[0],b.inputs['Base Color'])
        if alpha:l.new(t.outputs[1],b.inputs['Alpha'])
    else:b.inputs['Base Color'].default_value=(*[((c/255)/12.92 if c/255<=.04045 else ((c/255+.055)/1.055)**2.4) for c in cor],1)
    nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=170;nz.inputs['Detail'].default_value=6
    tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],nz.inputs['Vector'])
    bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.16;bu.inputs['Distance'].default_value=.004;l.new(nz.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal'])
    return m
def P(x,y,z=0): return Vector(((x-540)*U,-z*U,(960-y)*U)) # pixels da tela; z = para fora da parede
def folha(x,y,w,h,z,m,f=None,rot=0,n=90,esp=1.5):
    g=np.linspace(0,1,n);uu,vv=np.meshgrid(g,g);X=(uu-.5)*w;Y=(vv-.5)*h;Z=np.zeros_like(X)
    if f: X,Y,Z=f(uu,vv,X,Y)
    a=math.radians(rot);xr=X*math.cos(a)-Y*math.sin(a)+x;yr=X*math.sin(a)+Y*math.cos(a)+y
    v=np.stack([(xr-540)*U,-(Z+z)*U,(960-yr)*U],-1).reshape(-1,3)
    i=np.arange(n*n).reshape(n,n);q=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('f');me.from_pydata(v.tolist(),[],q.tolist());uv=me.uv_layers.new();uv.data.foreach_set('uv',np.stack([uu,1-vv],-1).reshape(-1,2)[q.ravel()].ravel().astype('f'));me.shade_smooth()
    o=bpy.data.objects.new('f',me);sc.collection.objects.link(o);me.materials.append(m)
    if esp: s=o.modifiers.new('s','SOLIDIFY');s.thickness=esp*U
    return o
def texto(t,x,y,alt,z,cor,rot=0,ext=7,larg=None,fonte='/home/claude/pipo-canal/kit/Fredoka-700.ttf',al='LEFT',m=None,rx=0):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.font=bpy.data.fonts.load(fonte,check_existing=True);c.size=1;c.extrude=ext*U/1;c.bevel_depth=1.2*U;c.align_x=al
    o=bpy.data.objects.new('t',c);sc.collection.objects.link(o);bpy.context.view_layer.update();s=alt*U/o.dimensions.y
    c.size=s;bpy.context.view_layer.update()
    if larg:
        k=larg*U/o.dimensions.x
        if k<1:c.size=s*k
    o.location=P(x,y,z+ext);o.rotation_euler=(math.radians(90+rx),math.radians(rot),0);c.materials.append(m or mat('c'+t,cor=cor));return o
def caixa(x,y,w,h,z,e,m,bev=3):
    bpy.ops.mesh.primitive_cube_add(size=1,location=P(x,y,z+e/2));o=bpy.context.object;o.scale=(w*U,e*U,h*U);bpy.ops.object.transform_apply(location=False,scale=True)
    b=o.modifiers.new('b','BEVEL');b.width=bev*U;b.segments=3;o.data.materials.append(m);return o
# parede
folha(540,960,2600,3400,0,mat('par',cor=(244,176,74)),n=2,esp=0)
# papelão + bloco de folhas
kr=mat('kraft',cor=(178,128,78));caixa(540,700,964,1190,0,14,kr,6)
bl=mat('bl',cor=(250,244,230));
for k in range(9): caixa(540+(k%3-1)*2.2,612+k*.9,880-k%2*3,1000,14+k*4,3.4,bl,.5)
# folha de cima: 1 de janeiro
folha(540,372,880,520,53,mat('bloco','t_bloco.png'),lambda u,v,X,Y:(X,Y,3+5*np.sin(u*3.1)*v+0*X),n=60)
verm=(214,44,36);verde=(20,146,92);esc=(58,52,70)
texto('1',752,572,256,60,verm,ext=11)
for x in (300,780):
    bpy.ops.mesh.primitive_torus_add(major_radius=26*U,minor_radius=5*U,location=P(x,108,42),rotation=(0,math.radians(90),0));bpy.context.object.data.materials.append(mat('aro',cor=(70,66,80),rough=.3))
# folha nova: COMEÇAR
folha(540,904,880,528,53,mat('sim','t_sim.png'),lambda u,v,X,Y:(X,Y,4+38*np.clip((v-.72)/.28,0,1)**2*np.clip((u-.45)/.55,0,1)**1.5),n=90)
texto('COMEÇAR',150,868,104,58,verde,ext=11,larg=560)
texto('58,9%',704,1000,84,62,verde,ext=9,larg=240)
# folha arrancada: PARAR
R=-8
def curl(u,v,X,Y):
    k=np.clip((.2-v)/.2,0,1);c=np.clip((u-.72)/.28,0,1)*np.clip((v-.45)/.55,0,1)
    return X,Y+k**2*26,95*k**2+105*c**1.6+26*np.sin(u*3.14)+10
cx,cy=478,1452
folha(cx,cy,840,504,46,mat('nao','t_nao.png',alpha=True),curl,rot=R,n=120)
def na(px,py): # posição na folha girada
    a=math.radians(R);X=px-420;Y=py-252;return cx+X*math.cos(a)-Y*math.sin(a),cy+X*math.sin(a)+Y*math.cos(a)
x,y=na(52,226);texto('PARAR',x,y,108,92,verm,rot=R,ext=11)
x,y=na(560,336);texto('47,1%',x,y,80,108,verm,rot=R,ext=9,larg=215)
# prateleira
mad=mat('mad',cor=(120,70,44),rough=.6);caixa(540,1800,1400,56,0,330,mad,5)
# Pipo de papelão, em pé na prateleira
pw=150;ph=pw*float(sys.argv[4]);folha(955,1772-ph/2,pw,ph,268,mat('pipo','t_pipo.png',alpha=True),n=4,esp=5)
caixa(955,1764,100,16,240,60,kr,2)
# lápis deitado na prateleira
def cil(x0,x1,y,z,r,m,r2=None):
    bpy.ops.mesh.primitive_cone_add(vertices=6 if r2 is None else 24,radius1=r*U,radius2=(r if r2 is None else r2)*U,depth=abs(x1-x0)*U,location=P((x0+x1)/2,y,z),rotation=(0,math.radians(90),0));bpy.context.object.data.materials.append(m)
cil(110,560,1754,250,17,mat('lap',cor=(36,110,190),rough=.35));cil(560,610,1754,250,16,mat('pon',cor=(232,196,146)),5);cil(610,622,1754,250,5,mat('gra',cor=(40,36,44)),1)
cil(74,110,1754,250,17,mat('bor',cor=(238,130,140)))
# sol da janela com sombra de folhas e caixilho
def luz(kind,loc,tgt,e,cor,size):
    d=bpy.data.lights.new('l',kind);d.energy=e;d.color=cor
    if kind=='SUN':d.angle=size
    else:d.size=size
    o=bpy.data.objects.new('l',d);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
S=Vector((-1.5,-1.9,1.75));luz('SUN',S,(0,0,0),5.2,(1,.86,.66),math.radians(1.3))
luz('AREA',(1.8,-2.2,.3),(0,0,0),26,(.62,.76,1),1.6)
go=mat('gobo',cor=(20,20,20));dirv=S.normalized()
def gobo(px,py,w,h,rz=0):
    o=folha(0,0,w,h,0,go,n=2,esp=0);me=o.data
    for v in me.vertices:
        X=(v.co.x+540*U);Z=(v.co.z-960*U);c,s=math.cos(rz),math.sin(rz);q=P(px,py,0)+Vector((X*c-Z*s,0,X*s+Z*c))+dirv*1.6;v.co=q
    o.visible_camera=False
gobo(1290,900,560,3200,.32);gobo(60,1660,1500,34,.0);gobo(-120,300,60,3200,.32)
rng=np.random.default_rng(4)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.82,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.42
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
co.location=(.12,-3.0,.16);co.rotation_euler=(Vector((0,0,0))-co.location).to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.sensor_height=36;c.lens=60.5
c.dof.use_dof=True;c.dof.focus_distance=2.93;c.dof.aperture_fstop=1.6
sc.render.engine='CYCLES';sc.cycles.samples=int(sys.argv[1]);sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.transparent_max_bounces=8
sc.render.resolution_x=1080;sc.render.resolution_y=1920;sc.render.resolution_percentage=int(sys.argv[2]);sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=float(sys.argv[3])
sc.render.image_settings.file_format='PNG';sc.render.filepath=D+'r2.png';bpy.ops.render.render(write_still=True)
