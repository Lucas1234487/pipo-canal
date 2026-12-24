# 3 quadros parados: as gravuras em camadas dentro do cenário 3D
import json,math,os,bpy
from mathutils import Vector
import cena as C
S=C.S; AQ=os.path.dirname(os.path.abspath(__file__)); I=json.load(open(f'{AQ}/tex/info.json'))
def some(o):
    o.hide_render=True
    for f in o.children: some(f)
for L in (C.G,C.Pr):
    some(L.r)
    for o in L.punhos: some(o)
    for l in L.bracos:
        for o in l: some(o)
def material(png):
    m=bpy.data.materials.new('g'); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); n,l=T.nodes.new,T.links.new
    o=n('ShaderNodeOutputMaterial'); t=n('ShaderNodeTexImage'); t.image=bpy.data.images.load(png); t.extension='CLIP'
    e=n('ShaderNodeEmission'); tr=n('ShaderNodeBsdfTransparent'); mx=n('ShaderNodeMixShader'); l(t.outputs['Color'],e.inputs[0]); l(t.outputs['Alpha'],mx.inputs[0]); l(tr.outputs[0],mx.inputs[1]); l(e.outputs[0],mx.inputs[2]); l(mx.outputs[0],o.inputs[0]); return m
ORDEM={'tronco':0,'cabeca':1,'bracos':2,'braco':2,'clava':3}
class Gravura:
    def __init__(s,nome,alt):
        d=I[nome]; W,H=d['tam']; esc=alt/H; s.r=C.vazio(); s.n={}
        px=lambda x,y:Vector(((x-W/2)*esc,0,(H/2-y)*esc))
        nos={q:C.vazio() for q in d['partes']}
        for q,p in d['partes'].items():
            no=nos[q]; pai=p['pai']; eixo=px(*p['eixo']); prof=Vector((0,-.28*ORDEM[q],0))
            if pai: no.parent=nos[pai]; no.location=eixo-px(*d['partes'][pai]['eixo'])+Vector((0,-.28*(ORDEM[q]-ORDEM[pai]),0))
            else: no.parent=s.r; no.location=eixo+prof
            me=bpy.data.meshes.new(q); w,h=W*esc/2,H*esc/2
            me.from_pydata([(-w,0,-h),(w,0,-h),(w,0,h),(-w,0,h)],[],[(0,1,2,3)])
            uv=me.uv_layers.new()
            for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=c
            o=bpy.data.objects.new(q,me); S.collection.objects.link(o); me.materials.append(material(f'{AQ}/tex/{nome}_{q}.png')); o.parent=no; o.location=-eixo
        s.n=nos
    def pose(s,pos,gz=0,incl=0,**ang):
        s.r.location=pos; s.r.rotation_euler=(0,incl,gz)
        for q,no in s.n.items(): no.rotation_euler=(0,math.radians(ang.get(q,0)),0)
g=Gravura('gravidade',6.0); p=Gravura('pressao',4.6)
# base de cada lutador: redemoinho escuro (gravidade) e labaredas (pressão), cobrindo o corte da gravura
bg=C.vazio()
for i in range(4): C.anel(C.azul if i%2==0 else C.roxo,1.0+i*.42,.14-i*.02,bg,(0,0,-i*.16),(0,0,0),.04)
bp=C.vazio()
for i in range(16):
    a=i*math.tau/16; C.cone(C.amar if i%2 else C.fogo,bp,(math.cos(a)*1.5,math.sin(a)*.8,.1*(i%3)),.45,1.5+.5*(i%3),(math.sin(a)*.35,-math.cos(a)*.35,0))
def camera(az,dist,alt,alvo):
    a=math.radians(az); alvo=Vector(alvo); pos=alvo+Vector((math.sin(a)*dist,-math.cos(a)*dist,alt)); C.co.location=pos; C.co.rotation_euler=(alvo-pos).to_track_quat('-Z','Y').to_euler()
def chao(fundo,cx):
    C.gme.vertices.foreach_set('co',[x for v in C.grade_verts(fundo,cx,0) for x in v]); C.gme.update()
def onda(pt,k):
    a,b=C.ondas[0]
    for o,f in ((a,1),(b,.7)): o.location=pt; o.scale=(k*f,)*3 if k else (0,0,0)
    for i,(o,dr,v,_) in enumerate(C.destrocos):
        o.location=Vector(pt)+dr*(1.2+(i%5)*.45) if k and i<40 else (0,0,-50); o.scale=(.11,)*3
def junta(gp,pp): bg.location=Vector(gp)+Vector((0,0,-2.9)); bp.location=Vector(pp)+Vector((0,.2,-2.4))
cenas=[
 dict(g=dict(pos=(-2.1,.6,.4),gz=.3), p=dict(pos=(2.2,-.2,0),gz=-.35), cam=(-24,17,2.2,(0,0,.2)), chao=(.8,-2), onda=None, pipa=dict(boca='reta',olhar=(-.8,.3))),
 dict(g=dict(pos=(-.7,-.6,.7),gz=.15,incl=.42,bracos=38,clava=30), p=dict(pos=(1.9,.5,-.5),gz=-.3,incl=.3,braco=-35,cabeca=18), cam=(20,13.5,3.2,(.2,0,.1)), chao=(2.6,-.7), onda=((.7,-1.2,.6),2.0), pipa=dict(boca='o',olhar=(-.8,.3),sob_l=.6,sob_r=.6)),
 dict(g=dict(pos=(-2.6,2.4,1.9),gz=.4,incl=-.85,bracos=-20,cabeca=-22), p=dict(pos=(.8,-1.0,.2),gz=-.1,incl=-.3,braco=55), cam=(-14,14,-.6,(-.2,0,.7)), chao=(0,0), onda=((-.8,-1.2,.9),1.8), pipa=dict(boca='o',olhar=(-.8,.6),sob_l=.6,sob_r=.6)),
]
os.makedirs('saida',exist_ok=True)
for i,c in enumerate(cenas):
    g.pose(**c['g']); p.pose(**c['p']); junta(c['g']['pos'],c['p']['pos']); camera(*c['cam']); chao(*c['chao']); onda(*(c['onda'] or ((0,0,-50),0))); C.pipa.pose(**c['pipa']); C.G.orb.hide_render=True
    S.cycles.samples=16; S.render.resolution_x,S.render.resolution_y=1080,1920; S.render.filepath=f'saida/quadro{i+1}.png'; bpy.ops.render.render(write_still=True)
