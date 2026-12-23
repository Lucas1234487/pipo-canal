# planos de cinema: os mesmos cenarios com luz e camera proprias. python3 cenas3.py <plano> teste|anim [t]
import sys
import cenas2 as c2
from cenas2 import *
def luz(S,sol,amb,cor=None,ang=None,fundo=None):
    o=bpy.data.objects['sol']; o.data.energy=sol; b=S.world.node_tree.nodes['Background']; b.inputs[1].default_value=amb
    if cor: o.data.color=cor
    if ang: o.rotation_euler=[math.radians(a) for a in ang]
    if fundo: b.inputs[0].default_value=(*fundo,1)
def foco(S,n,p,alvo,e,cone=40,cor=(1,.80,.52),mole=.6,tam=.25):
    l=bpy.data.lights.new(n,'SPOT'); l.energy=e; l.spot_size=math.radians(cone); l.spot_blend=mole; l.color=cor; l.shadow_soft_size=tam; o=bpy.data.objects.new(n,l); S.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(p)-Vector(alvo)).to_track_quat('Z','Y').to_euler(); return o
def recam(S,*a,**k): bpy.data.objects.remove(S.camera); return camera(S,*a,**k)
NOITE=dict(sol=.55,amb=.20,cor=(.55,.70,1),fundo=(.30,.42,.62))
def bolas(tempos=(.55,1.75,3.25,4.65,5.95,7.15)):   # cada bolinha pousa no instante da fala
    S,_,_,_=s5(n=55,sorteio=(9,45,36,27,18,54)); luz(S,**NOITE); foco(S,'fc',(-3.5,-7.5,7),(0,-3.0,.3),1500,34); B=[o for o in S.objects if o.type=='MESH' and o.name.startswith('Sphere')][-6:]
    recam(S,(0,-2.6,.55),7.0,(1920,1080),elev=27,az=22)
    def pose(t):
        for i,o in enumerate(B): u=(t-tempos[i]+.34)/.55; o.hide_render=u<0; o.location=(-2.2+i*.88,-3.0,.56+2.9*quica(max(0,min(1,u))))
    return S,pose,reg(S,cubo((-2.7,-3.45),(2.65,-2.5),.1,3.6)),8.6
def tabuada():
    S,p0,_,_=s8(n=55,sobe=(9,18,27,36,45,54),col=9); luz(S,**NOITE); foco(S,'fc',(6.5,-5,8),(2.9,0,.3),2100,42); recam(S,(1.5,.55,.3),10.4,(1920,1080),elev=36,az=-26)
    return S,(lambda t:p0((t-1.75)*1.35+.1)),reg(S,cubo((2.7,-2.9),(3.75,2.9),.2,1.25)),4.0
def _roda(S,n0): return [o for o in S.objects if o.name.startswith(('pa','pc'))]
def sozinho():
    S,_,_,_=s10(); [setattr(o,'hide_render',True) for o in _roda(S,0)]; luz(S,**NOITE); foco(S,'fc',(-2.5,-5,8),(.75,-.65,.2),1700,24); g=caixa('eu',.19,.19,.34,mat('laranja'),(1.35,-.55,0),afina=.7); h=caixa('euc',.15,.15,.15,mat('pele1'),(0,0,.34)); h.parent=g
    recam(S,(.3,-.2,.25),6.2,(1920,1080),elev=30)
    def pose(t): u=min(1,max(0,(t-3.9)/.35)); g.hide_render=h.hide_render=u<=0; g.location.z=1.6*quica(u) if u<1 else 0
    return S,pose,reg(S,cubo((.9,-1.2),(2.9,.9),0,2.2)),4.6
def multidao():
    S,p0,cx,_=s10(); luz(S,2.7,.55,(1,.84,.62)); recam(S,(0,0,.2),12.4,(1920,1080),elev=34); return S,(lambda t:p0(.12+t*2.6)),cx,1.3
def chama():
    m=bpy.data.materials.new('chama'); m.use_nodes=True; N=m.node_tree; N.nodes.clear(); e=N.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.42,.05,1); e.inputs[1].default_value=1.0; o=N.nodes.new('ShaderNodeOutputMaterial'); N.links.new(e.outputs[0],o.inputs[0]); [o_.data.materials.__setitem__(0,m) for o_ in bpy.data.objects if o_.name.startswith('fg')]
def _jantar(cam,az,alvo,larg,elev):
    S,_,_,_=s14(); chama(); recam(S,alvo,larg,(1920,1080),elev=elev,az=az); return S
def jantar():
    S=_jantar(0,28,(0,.35,1.0),5.4,24); A,B=bpy.data.objects['va'],bpy.data.objects['lc']; q=[bpy.data.objects[f'pd{i}'] for i in range(16)]
    def pose(t):
        A.rotation_euler=(0,.02*math.sin(t*1.1),.12+.05*math.sin(t*.8)); k=ease((t-1.2)/1.2 if t>1.2 else 0) if t<2.4 else 1; B.rotation_euler=(0,-.10*k,.45-.75*k+.03*math.sin(t*2.0)*k)
        for i,o in enumerate(q): o.hide_render=False; o.location=(.75,.02,.862+.013*i)
    return S,pose,reg(S,cubo((-1.15,.55),(1.15,1.25),.75,1.6)),4.0
def segredo():   # perto: ele se inclina, a vela entre os dois
    S,p0,_,_=jantar(); recam(S,(.10,.75,1.12),2.9,(1920,1080),elev=14,az=14); A,B=bpy.data.objects['va'],bpy.data.objects['lc']
    def pose(t): k=ease(min(1,max(0,(t-.6)/1.1))); B.location.x=.75-.22*k; B.rotation_euler=(0,-.16*k,.10-.95*k+.03*math.sin(t*2.2)*k); r=ease(min(1,max(0,(t-3.2)/.7))); A.rotation_euler=(0,.05*r,.10+.75*r)
    return S,pose,(0,0,1920,1080),5.4
def montanha_de_bilhetes():   # tampo da mesa: um bilhete vira muitos; depois, moedas
    S,_,_,_=s14(); chama(); [setattr(o,'hide_render',True) for o in S.objects if o.name.startswith(('pd','pr'))]; R=random.Random(31); recam(S,(0,.0,1.0),3.7,(1920,1080),elev=36,az=24); T=[]; M=[]
    for i in range(11):
        for j in range(4):
            x,y=-1.18+i*.235,-.47+j*.24
            if j==3 and any(abs(x-v)<.17 for v in(-1,0,1)) or j==2 and any(abs(x-v)<.13 for v in(-1,0,1)): continue
            T.append((x,y,R.uniform(.12,.42),R.random(),caixa(f'tb{i}{j}',.19,.13,1,mat('papel',folhas=90),(x,y,.86),R.uniform(-.08,.08),topo=mb((i+j)%3))))
    T.sort(key=lambda a:math.hypot(a[0]-.7,a[1]+.1))
    for k,(x,y,h,_,o) in enumerate(T[::2]):
        for m in range(4): bpy.ops.mesh.primitive_cylinder_add(vertices=14,radius=.055,depth=.02,location=(x+R.uniform(-.008,.008),y,.86+h+.01+m*.021)); c=bpy.context.object; c.data.materials.append(mat('amarelo')); M.append((c,k,m))
    # um; picar; comprar; repetir, repetir, repetir
    def pose(t):
        for k,(x,y,h,_,o) in enumerate(T): lim=(0,1.3,3.2,6.1,7.2,8.3)[0 if k<1 else 1 if k<5 else 2 if k<9 else 3 if k<15 else 4 if k<24 else 5]; u=min(1,max(0,(t-lim-(k%9)*.045)/.4)); o.hide_render=u<=0; o.scale.z=max(.012,h*ease(u)) if t>=3.2 else .012+(.05*ease(u))
        for c,k,m in M: c.hide_render=t<9.6+k*.05+m*.06 if m<2 else t<13.1+(k%6)*.05+(m-2)*.06
    return S,pose,reg(S,cubo((-1.32,-.56),(1.32,.4),.86,1.40)),14.5
def festa(fios=True):
    S,_,_,_=s11(); luz(S,1.5,.34,(1,.80,.55)); foco(S,'fc',(0,-1.5,7.5),(0,.2,.5),900,72,mole=.9); recam(S,(0,.1,.6),10.2,(1920,1080),elev=30,az=38); g=[bpy.data.objects[f'g{i}'] for i in range(23)]; pos=[Vector((e.location.x,e.location.y,.80)) for e in g]; F=[]; R=random.Random(2)
    for i in range(23):
        for j in range(i): d=pos[j]-pos[i]; k={i,j}=={4,15}; n=len(F); o=caixa(f'fi{i}_{j}',d.length,.03 if not k else .09,.0015,mat('laranja' if k else 'vinho'),((pos[i].x+pos[j].x)/2,(pos[i].y+pos[j].y)/2,.003+.0002*n if not k else .058)); o.rotation_euler[2]=math.atan2(d.y,d.x); F.append((o,k,R.random()))
    # tiras de papel no chao, uma por par
    def pose(t):   # 0=inicio do trecho; pulam em 8.4; fios de 11 a 15; so um em 17.2
        for i in(4,15): u=min(1,max(0,(t-8.55)/.42)); g[i].location.z=.34*math.sin(math.pi*u)
        for o,k,r in F: o.hide_render=not((11.0+r*4.6<t<17.15) or (k and t>=11.2))
    return S,pose,(0,0,1920,1080),18.0
def crepusculo():
    S,p0,_,_=s2(); luz(S,1.9,.36,(1,.60,.34),(66,0,-60),(.40,.46,.66)); recam(S,(-1.5,.6,2.35),7.6,(1920,1700),elev=20,az=40); return S,(lambda t:p0(5.3)),(0,0,8,8),.05
def folha():
    S,p0,_,_=s3(); luz(S,1.7,.30,(1,.64,.36),(62,0,-46),(.34,.42,.62)); recam(S,(.9,-1.35,.42),6.0,(1920,1080),elev=20,az=40); L=bpy.data.objects['minha']; z=L.location.z
    def pose(t): u=ease(min(1,max(0,(t-3.0)/1.1))); L.location=(0,-.95*u,z)
    return S,pose,(0,150,1720,1010),4.4
def familia():
    S,_,_,_=s17(); luz(S,.55,.17,(.55,.70,1)); bpy.data.objects['lz'].data.energy=60; recam(S,(0,.25,1.0),5.9,(1920,1080),elev=27,az=34); G=[(bpy.data.objects[f'f{i}'],bpy.data.objects[f'f{i}'].rotation_euler[2]) for i in range(4)]
    def pose(t):
        k=1-ease(min(1,max(0,(t-4.6)/.8)))   # na pergunta, todos param
        for i,(e,r) in enumerate(G): e.rotation_euler=(0,.05*math.sin(t*2.3+i*1.7)*k,r+.22*math.sin(t*1.2+i*2.2)*k)
    return S,pose,reg(S,cubo((-2.1,-.3),(2.1,1.6),.5,1.4)),5.5
def bilhete_final():
    S,p0,_,_=familia(); recam(S,(0,.02,.87),2.3,(1920,1080),elev=38,az=24); return S,(lambda t:p0(9)),(0,0,8,8),.05
P3=dict(bolas=bolas,tabuada=tabuada,sozinho=sozinho,multidao=multidao,jantar=jantar,segredo=segredo,montanha=montanha_de_bilhetes,festa=festa,crepusculo=crepusculo,folha=folha,familia=familia,final=bilhete_final)
if __name__=='__main__': executa(P3[sys.argv[1]],sys.argv[1],sys.argv[2])
