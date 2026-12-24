# Luta 3D "gravidade x pressão no Sol", estilo estampa (cor chapada + contorno). python3 cena.py FATIA TOTAL
import sys,os,math,random,bpy
from mathutils import Vector
import pipo3d as P
FPS=24; DUR=8.0; N=int(FPS*DUR)
def s(a,b,t): k=min(1,max(0,(t-a)/(b-a))); return k*k*(3-2*k)
def lerp(a,b,k): return Vector(a)*(1-k)+Vector(b)*k
def trilho(t,ks):
    if t<=ks[0][0]: return Vector(ks[0][1])
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if t<=b: return lerp(p,q,s(a,b,t))
    return Vector(ks[-1][1])
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; r=S.render; r.engine='CYCLES'; c=S.cycles
c.device='CPU'; c.samples=10; c.use_adaptive_sampling=False; c.max_bounces=2; c.diffuse_bounces=1; c.transparent_max_bounces=24
c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; r.use_persistent_data=True; r.resolution_x,r.resolution_y=720,1280
r.image_settings.file_format='PNG'; S.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.012,.008,.03,1); bg.inputs[1].default_value=1
def lin(h): return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def chapado(nome,hexa,sombra=None):
    """Cor chapada em dois tons, sem depender de luz."""
    m=bpy.data.materials.new(nome); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); n,l=T.nodes.new,T.links.new
    o=n('ShaderNodeOutputMaterial'); em=n('ShaderNodeEmission'); l(em.outputs[0],o.inputs[0]); em.inputs[0].default_value=(*lin(hexa),1)
    if sombra:
        g=n('ShaderNodeNewGeometry'); d=n('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; l(g.outputs['Normal'],d.inputs[0]); d.inputs[1].default_value=Vector((-.5,-.6,.62)).normalized()
        gt=n('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.15; l(d.outputs['Value'],gt.inputs[0])
        mx=n('ShaderNodeMix'); mx.data_type='RGBA'; l(gt.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=(*lin(sombra),1); mx.inputs[7].default_value=(*lin(hexa),1); l(mx.outputs[2],em.inputs[0])
    return m
def tinta():
    m=bpy.data.materials.new('contorno'); m.use_nodes=True; T=m.node_tree; T.nodes.clear(); n,l=T.nodes.new,T.links.new
    o=n('ShaderNodeOutputMaterial'); em=n('ShaderNodeEmission'); em.inputs[0].default_value=(*lin('0a080e'),1); tr=n('ShaderNodeBsdfTransparent'); g=n('ShaderNodeNewGeometry'); mx=n('ShaderNodeMixShader')
    l(g.outputs['Backfacing'],mx.inputs[0]); l(em.outputs[0],mx.inputs[1]); l(tr.outputs[0],mx.inputs[2]); l(mx.outputs[0],o.inputs[0]); return m
INK=tinta()
def borda(o,e=.07):
    o.data.materials.append(INK); q=o.modifiers.new('b','SOLIDIFY'); q.thickness=e/max(o.scale); q.offset=1; q.use_flip_normals=True; q.material_offset=1; return o
def novo(nome,me,m,pai=None,loc=(0,0,0),esc=(1,1,1),b=.07):
    o=bpy.data.objects.new(nome,me); S.collection.objects.link(o); o.parent=pai; o.location=loc; o.scale=esc
    me.materials.clear(); me.materials.append(m)
    if b: borda(o,b)
    return o
def bola(m,pai=None,loc=(0,0,0),esc=(1,1,1),b=.07,sub=3):
    import bmesh; bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); me=bpy.data.meshes.new('e'); bm.to_mesh(me); bm.free(); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return novo('e',me,m,pai,loc,esc,b)
def cone(m,pai,loc,raio,alt,rot=(0,0,0),b=.05):
    import bmesh; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=12,radius1=raio,radius2=0,depth=alt); me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free()
    o=novo('c',me,m,pai,loc,b=b); o.rotation_euler=rot; return o
def anel(m,raio,fio,pai=None,loc=(0,0,0),rot=(0,0,0),b=0):
    bpy.ops.mesh.primitive_torus_add(major_radius=raio,minor_radius=fio,major_segments=72,minor_segments=8); o=bpy.context.object; o.data.materials.append(m); o.parent=pai; o.location=loc; o.rotation_euler=rot
    if b: borda(o,b)
    return o
def vazio(loc=(0,0,0),pai=None):
    o=bpy.data.objects.new('v',None); S.collection.objects.link(o); o.parent=pai; o.location=loc; return o

roxo=chapado('roxo','6a4cff','2a1a7a'); azul=chapado('azul','2f2470','140f38'); fogo=chapado('fogo','ff5a1f','a81a0c'); amar=chapado('amar','ffd000','ff8a00')
creme=chapado('creme','faf0d6'); preto=chapado('preto','0a080e'); verm=chapado('verm','e83414','8c0f08')

class Lutador:
    def __init__(s2,corpo,escuro,detalhe,lado,flamas):
        s2.lado=lado; s2.r=vazio(); g=s2.r
        s2.tronco=bola(corpo,g,(0,0,0),(1.05,.8,1.15)); bola(escuro,g,(0,0,-1.15),(.7,.6,.45))
        s2.cab=vazio((0,0,1.55),g); bola(corpo,s2.cab,(0,0,0),(.66,.62,.66))
        for x in (-.25,.25): bola(creme,s2.cab,(x,-.56,.08),(.17,.08,.13),.03,2); bola(preto,s2.cab,(x*.92,-.64,.07),(.07,.04,.08),0,2)
        for x,a in ((-.27,.45),(.27,-.45)):
            o=bola(preto,s2.cab,(x,-.6,.29),(.24,.05,.05),0,2); o.rotation_euler=(0,a,0)
        bola(preto,s2.cab,(0,-.6,-.27),(.22,.05,.07),0,2)
        for x in (-.45,.45): cone(escuro,g,(x,0,-1.85),.38,1.0,(math.pi,0,0))
        if flamas:
            for i in range(9):
                a=(i-4)*.33; cone(detalhe,s2.cab,(math.sin(a)*.72,.1,math.cos(a)*.72),.22,.75-abs(i-4)*.05,(0,a,0))
        else:
            for x in (-.5,.5): cone(detalhe,s2.cab,(x,0,.68),.2,.6,(0,x*.9,0))
            s2.orb=anel(amar,1.75,.05,g,(0,0,0),(1.15,.3,0),.03)
        for x in (-1.05,1.05): bola(detalhe,g,(x,0,.55),(.42,.42,.42))
        s2.punhos=[bola(detalhe,None,(0,0,0),(.56,.56,.56)) for _ in (0,1)]
        s2.bracos=[[bola(corpo,None,(0,0,0),(.27,.27,.27),.05,2) for _ in range(6)] for _ in (0,1)]
    def pose(s2,pos,punhos,incl,squash=1.0,fx=0):
        s2.r.location=pos; s2.r.rotation_euler=(0,incl,fx); s2.r.scale=(1/math.sqrt(squash),)*2+(squash,)
        bpy.context.view_layer.update(); M=s2.r.matrix_world
        for i,x in enumerate((-1.05,1.05)):
            om=M@Vector((x,0,.55)); alvo=Vector(punhos[i]); s2.punhos[i].location=alvo
            meio=(om+alvo)/2+Vector((x*.35,.5,-.35))
            for k,o in enumerate(s2.bracos[i]):
                u=(k+1)/7; o.location=om*(1-u)**2+meio*2*u*(1-u)+alvo*u*u

G=Lutador(roxo,azul,azul,-1,False); Pr=Lutador(fogo,verm,amar,1,True)

# Sol: esfera grande ao fundo, anéis de estampa e chão em grade que afunda
sol=bola(chapado('sol','ff9a00','d93a0a'),None,(0,26,-2),(11,11,11),.35,4)
halos=[anel(amar if i%2==0 else verm,12.2+i*1.5,.16-i*.012,None,(0,26,-2),(math.pi/2,0,0)) for i in range(6)]
NG=25
def grade_verts(fundo,cx,t):
    v=[]
    for j in range(NG):
        for i in range(NG):
            x=-9+18*i/(NG-1); y=-7+18*j/(NG-1); d=math.hypot(x-cx,y)
            v.append((x,y,-2.7-fundo*math.exp(-d*d/7)+.12*math.sin(d*2.4-t*7)))
    return v
gme=bpy.data.meshes.new('g'); gme.from_pydata(grade_verts(0,0,0),[],[(j*NG+i,j*NG+i+1,(j+1)*NG+i+1) for j in range(NG-1) for i in range(NG-1)]+[(j*NG+i,(j+1)*NG+i+1,(j+1)*NG+i) for j in range(NG-1) for i in range(NG-1)])
grade=novo('grade',gme,chapado('linha','ffb000'),b=0); wf=grade.modifiers.new('w','WIREFRAME'); wf.thickness=.035
rnd=random.Random(7)
for _ in range(160): bola(creme,None,(rnd.uniform(-22,22),rnd.uniform(14,24),rnd.uniform(-8,20)),(.035,)*3,0,1)
GOLPES=((2.0,(.55,0,.5)),(3.55,(-.5,0,.7)),(6.6,(0,-.2,.6)))
destrocos=[(bola(rnd.choice((amar,creme,verm,roxo)),None,(0,0,-50),(.1,.1,.1),.04,1),Vector((rnd.uniform(-1,1),rnd.uniform(-1,.6),rnd.uniform(-.5,1))).normalized(),rnd.uniform(3,9),k%3) for k in range(66)]
ondas=[(anel(creme,1,.09,None,(0,0,-50),(math.pi/2,0,0),.03),anel(amar,1,.06,None,(0,0,-50),(math.pi/2,0,0))) for _ in GOLPES]

cam=bpy.data.cameras.new('c'); cam.lens=40; cam.sensor_fit='VERTICAL'; cam.sensor_height=36; co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co
sun=bpy.data.lights.new('s','SUN'); sun.energy=3.2; so=bpy.data.objects.new('s',sun); S.collection.objects.link(so); so.rotation_euler=(math.radians(48),math.radians(-28),0)
P.CE=1.0
pipa=P.Pipa((0,0,0),1.05); pipa.r.parent=co; pipa.r.location=(1.22,-3.25,-8); pipa.r.rotation_euler=(-math.pi/2,0,0)

def estado(t):
    bob=.18*math.sin(t*math.pi*2)
    g=trilho(t,[(0,(-2.3,0,.3)),(1.45,(-2.5,0,.3)),(2.0,(-.55,0,.4)),(2.6,(-1.1,0,.4)),(3.2,(-1.3,0,0)),(3.55,(-1.0,0,0)),(4.1,(-3.0,3.6,2.4)),(4.9,(-2.4,.5,.3)),(5.7,(-2.7,0,.2)),(6.25,(-3.1,0,.2)),(6.6,(-1.35,0,.5)),(7.1,(-1.7,0,.5)),(8,(-2.3,0,.3))])+Vector((0,0,bob))
    p=trilho(t,[(0,(2.3,0,.3)),(1.55,(2.4,0,.3)),(2.0,(1.45,0,.4)),(2.5,(3.0,.8,.9)),(3.1,(2.2,0,0)),(3.55,(.5,0,.2)),(4.1,(1.1,0,.9)),(4.9,(2.4,.3,.3)),(5.7,(2.7,0,.2)),(6.25,(3.1,0,.2)),(6.6,(1.35,0,.5)),(7.1,(1.7,0,.5)),(8,(2.3,0,.3))])-Vector((0,0,bob))
    def guarda(c,l): return [c+Vector((-.95,-.9,.35+.08*math.sin(t*12))),c+Vector((.95,-.9,.35-.08*math.sin(t*12)))]
    gp=guarda(g,-1); pp=guarda(p,1)
    # soco da gravidade (mão direita), gancho da pressão (mão esquerda) e choque final
    gp[1]=trilho(t,[(0,gp[1]),(1.4,gp[1]),(1.7,g+Vector((-.9,.3,.7))),(2.0,(.55,0,.6)),(2.35,(.3,0,.6)),(2.7,gp[1])]) if t<2.7 else gp[1]
    if 3.0<t<4.2: pp[0]=trilho(t,[(3.0,pp[0]),(3.3,p+Vector((-.6,-.3,-1.2))),(3.55,(-.55,-.1,.75)),(3.8,(-1.2,0,2.4)),(4.2,pp[0])])
    if 6.0<t<7.3:
        k=s(6.25,6.6,t)*(1-s(6.95,7.3,t)); gp[1]=lerp(gp[1],(-.55,-.2,.6),k); pp[0]=lerp(pp[0],(.55,-.2,.6),k)
    return g,p,gp,pp

def quadro(f):
    t=f/FPS; g,p,gp,pp=estado(t)
    hit_p=s(2.0,2.1,t)*(1-s(2.3,2.9,t)); hit_g=s(3.55,3.65,t)*(1-s(4.3,4.9,t))
    G.pose(g,gp,.22*s(1.5,2.0,t)*(1-s(2.3,2.8,t))-.9*hit_g,1-.12*hit_g,.45)
    Pr.pose(p,pp,-.22*s(3.1,3.5,t)*(1-s(3.9,4.4,t))+.7*hit_p,1-.12*hit_p,-.45)
    G.orb.rotation_euler=(1.15,.3,t*3)
    esmaga=s(1.0,2.0,t)*(1-s(2.6,3.4,t)); gme.vertices.foreach_set('co',[x for v in grade_verts(2.6*esmaga,g.x,t) for x in v]); gme.update()
    for i,h in enumerate(halos):
        k=1+.04*math.sin(t*math.pi*4-i*.9); h.scale=(k,k,k)
    k=1+.05*s(3.2,3.6,t)*(1-s(4.4,5.0,t))-.06*esmaga; sol.scale=(11*k,)*3
    tremor=Vector((0,0,0))
    for i,(th,pt) in enumerate(GOLPES):
        d=t-th; a,b=ondas[i]
        for j,o in enumerate((a,b)):
            u=d-j*.09
            if 0<=u<.7: o.location=pt; o.scale=(.3+u*(8 if i==2 else 6),)*3
            else: o.location=(0,0,-50)
        if 0<=d<.55: tremor+=Vector((math.sin(d*61),0,math.cos(d*47)))*.28*(1-d/.55)
    for o,dr,v,i in destrocos:
        th,pt=GOLPES[i]; d=t-th
        if 0<=d<.9: o.location=Vector(pt)+dr*v*d*(1-d*.35); o.scale=(.13*(1-d/.9)+.02,)*3
        else: o.location=(0,0,-50)
    az=trilho(t,[(0,(-28,0,0)),(1.5,(6,0,0)),(2.0,(20,0,0)),(3.0,(-6,0,0)),(3.55,(-24,0,0)),(4.9,(10,0,0)),(5.7,(0,0,0)),(6.6,(0,0,0)),(8,(30,0,0))]).x
    dist=trilho(t,[(0,(17,0,0)),(1.5,(15,0,0)),(2.0,(12.5,0,0)),(2.8,(16,0,0)),(3.55,(13,0,0)),(4.3,(18,0,0)),(5.6,(14.5,0,0)),(6.6,(11.8,0,0)),(8,(17,0,0))]).x
    a=math.radians(az); alvo=Vector((0,0,.25)); pos=alvo+Vector((math.sin(a)*dist,-math.cos(a)*dist,1.9))+tremor
    co.location=pos; co.rotation_euler=(alvo+tremor*.4-pos).to_track_quat('-Z','Y').to_euler()
    susto=any(0<=t-th<.6 for th,_ in GOLPES)
    pipa.pose(h=40*abs(math.sin(t*math.pi*2)) if t>6.6 else 0,boca='o' if susto else 'reta',olhar=(-.8,.3),sob_l=.6 if susto else 0,sob_r=.6 if susto else .1,
              mao_l=(-175,330) if t>6.9 else (-158,188),mao_r=(175,330) if t>6.9 else (158,188))

if __name__=='__main__':
    k,n=int(sys.argv[1]),int(sys.argv[2]); saida=os.environ.get('SAIDA','saida'); os.makedirs(saida,exist_ok=True)
    for f in range(k,N,n):
        quadro(f); r.filepath=f'{saida}/q{f:04d}.png'; bpy.ops.render.render(write_still=True); print('quadro',f,flush=True)
