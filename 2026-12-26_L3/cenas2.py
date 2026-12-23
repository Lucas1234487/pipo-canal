# cenarios dos capitulos 2 a 6 (reaproveitados por parametro). python3 cenas2.py s5|...|s17 teste|anim [t]
import sys
from cenas import *
import cenas
def cam_eixos(elev,az): e,a=math.radians(elev),math.radians(az); return Vector((math.cos(a),math.sin(a),0)),Vector((-math.sin(e)*math.sin(a),math.sin(e)*math.cos(a),math.cos(e)))
def num(n,cor,tinta,redondo=True):
    p=f'{O}/n{n}_{"%02x%02x%02x"%cor}{int(redondo)}.png'
    if not os.path.exists(p):
        im=Image.new('RGB',(200,200),cor); d=ImageDraw.Draw(im); t=str(n); f=ImageFont.truetype(FT,86 if len(t)<3 else 62)
        if redondo: d.ellipse((34,34,166,166),fill=(250,243,226))
        d.text((100-d.textlength(t,f)/2,100-f.size*.72),t,font=f,fill=tinta); im.save(p)
    return p
CORB=[(216,84,36),(28,92,108),(196,142,40),(122,34,44),(64,104,64),(40,58,92)]
def bola(n,r,loc,eixos,cor=None):
    c=cor or CORB[(n-1)//10%6]; bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,radius=r); o=bpy.context.object; o.location=loc; me=o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); u=me.uv_layers.active.data
    for p in me.polygons:
        for li in p.loop_indices: v=me.vertices[me.loops[li].vertex_index].co/r; u[li].uv=(.5+.5*v.dot(eixos[0]),.5+.5*v.dot(eixos[1]))
    me.materials.append(mat(f'bo{n}{c}',img=num(n,c,(28,34,44)),var=.03)); return o
def ficha(n,s,h,loc,cor,tinta): return caixa(f'fi{n}{loc}',s,s,h,mat('creme'),loc,topo=mat(f'fc{n}{cor}',img=num(n,cor,tinta,False),var=.03))
def mesa(c='petroleo',cor=(.09,.22,.27)): return placa('mesa',[(-40,-40),(40,-40),(40,40),(-40,40)],.05,mat(c+'m',cor),(0,0,-.05))
def reg(S,ps,fol=14):
    W,H=S.render.resolution_x,S.render.resolution_y; v=[px(S,p) for p in ps]; xs=[a[0] for a in v]; ys=[a[1] for a in v]; return (max(0,int(min(xs))-fol),max(0,int(min(ys))-fol),min(W,int(max(xs))+fol),min(H,int(max(ys))+fol))
def cubo(a,b,c0,c1): return [(x,y,z) for x in(a[0],b[0]) for y in(a[1],b[1]) for z in(c0,c1)]
def quica(u):   # queda com um quique curto; 1 = no alto, 0 = pousado
    return max(0,1-(u/.62)**2) if u<.62 else (.16*math.sin(math.pi*(u-.62)/.38) if u<1 else 0)
def limpa_apoio(o,xy): return o
# ---------- s5: bandeja de papel com N bolinhas; as sorteadas caem no trilho da frente (ordem do sorteio)
def s5(n=60,sorteio=(9,13,21,32,33,59)):
    S=nova(amb=.7,sol=3.2,ang=(46,0,-50)); mesa(); ex=cam_eixos(34,32); R=random.Random(3); caixa('band',7.6,5.0,.14,mat('terra'),(0,.9,0))
    for x,y,a,b in[(0,3.4,7.6,.16),(0,-1.6,7.6,.16),(-3.74,.9,.16,4.84),(3.74,.9,.16,4.84)]: caixa(f'bo{x}{y}',a,b,.5,mat('areia'),(x,y,0))
    for i in range(n):
        if i+1 in sorteio: continue
        c,l=i%10,i//10; bola(i+1,.33,(-3.24+c*.72,3.0-l*.76,.47),ex)
    caixa('tri',5.4,1.0,.16,mat('vinho'),(0,-3.0,0)); caixa('tr1',5.4,.1,.34,mat('papel'),(0,-3.55,0)); caixa('tr2',5.4,.1,.34,mat('papel'),(0,-2.45,0)); B=[bola(k,.40,(0,0,0),ex) for k in sorteio]
    camera(S,(0,-.1,.4),11.4,(1920,1080),elev=34,az=32)
    def pose(t):
        for i,o in enumerate(B): u=(t-.3-i*.55)/.6; o.hide_render=u<0; o.location=(-2.2+i*.88,-3.0,.56+3.2*quica(max(0,min(1,u))))
    return S,pose,reg(S,cubo((-2.9,-3.7),(3.4,-2.3),0,4.2)),4.0
# ---------- s6: escrivaninha; quem preenche os cartoes e a pilha que sobe
def moveis_mesa(x,y,a,b,h,c='terra'): caixa(f'tp{x}{y}',a,b,.08,mat(c),(x,y,h)); [caixa(f'pe{x}{y}{i}{j}',.1,.1,h,mat(c),(x+i*(a/2-.1),y+j*(b/2-.1),0)) for i in(-1,1) for j in(-1,1)]
def quarto(par='petroleo',piso='areia',L=5.0):
    bpy.data.objects['mesa'].location.z=-.17   # o piso do quarto pousa na mesa, sem faces coladas
    caixa('piso',L-.02,L-.02,.12,mat(piso),(0,0,-.12)); caixa('pf',L,.12,2.7,mat(par),(0,L/2,-.12)); caixa('pl',.12,L,2.7,mat(par),(-L/2,0,-.12))
def sentado(n,x,y,rz,R,cores): e=gente(n,x,y,rz,R,cores,1.0); e.location.z=.12; [setattr(c,'hide_render',True) for c in e.children if c.name.startswith(n+'p') and c.name[len(n)+1:] in('-1','1')]; caixa(n+'ba',.42,.42,.52,mat('terra'),(x,y,0)); return e
def s6():
    S=nova(amb=.5,sol=2.6,ang=(52,0,-58),cor=(1,.78,.5)); mesa(cor=(.06,.09,.14)); R=random.Random(5); quarto(); moveis_mesa(.2,.1,2.2,1.1,.78); sentado('g',.2,1.0,0,R,('laranja','azul'))
    caixa('jan',1.3,.05,1.1,mat('papel'),(.9,2.42,1.0)); caixa('vid',1.1,.05,.9,mat('azul'),(.9,2.39,1.1)); caixa('est',.9,.4,2.0,mat('terra'),(-1.7,2.2,0)); [caixa(f'liv{i}',.09,.3,.3+.05*(i%3),mat(['vinho','creme','verde','laranja'][i%4]),(-2.05+i*.1,2.05,2.0)) for i in range(7)]
    caixa('lb',.22,.22,.04,mat('laranja'),(-.65,.35,.86)); caixa('lh',.04,.04,.5,mat('escuro'),(-.65,.35,.9)); caixa('lc',.36,.36,.24,mat('amarelo'),(-.65,.35,1.36),afina=.55)
    P=[pilha(f'pp{i}',-1.7+.55*(i%4),-1.1-.42*(i//4),R.uniform(.3,1.2),i%3,.44,.3,R=R) for i in range(8)]; F=[caixa(f'ca{i}',.44,.3,.03,mat('papel'),(-.35,-.22,.86+.03*i),R.uniform(-.1,.1),topo=mb(i%3)) for i in range(26)]; at=caixa('at',.44,.3,.012,mat('papel'),(.1,.05,.86),topo=mb(0)); la=caixa('la',.03,.03,.34,mat('laranja'),(.2,.1,.875)); la.rotation_euler=(.5,.4,0)
    camera(S,(0,.1,.75),7.6,(1920,1080),elev=30,az=40)
    def pose(t): [setattr(o,'hide_render',i>t*6.5) for i,o in enumerate(F)]; la.location=(.12+.12*math.sin(t*9),.08+.03*math.sin(t*17),.875)
    return S,pose,reg(S,cubo((-.65,-.45),(.45,.3),.86,1.7)),4.0
# ---------- s7: escadinha 1 a 6 ao lado de um jogo bagunçado; mesma altura de chance
def s7(b=(8,17,24,36,41,55)):
    S=nova(amb=.72,sol=3.2,ang=(48,0,-55)); mesa(cor=(.42,.16,.10)); A=[]
    for i in range(6): A.append((ficha(i+1,.8,.35+.35*i,(-4.3+i*.85,1.1,0),(236,126,48),(60,22,10)),i)); A.append((ficha(b[i],.8,.35+.35*[1,0,2,1,3,2][i],(-1.6+i*1.15,-1.2,0),(240,230,206),(32,58,74)),i+6))
    camera(S,(.0,.1,.6),11.6,(1920,1080),elev=36,az=-28)
    def pose(t):
        for o,i in A: o.scale.z=max(.03,ease(min(1,max(0,(t-.12*i)/.5)))*(1+.06*math.sin(min(1,max(0,(t-.12*i-.5)/.3))*math.pi)))
    return S,pose,reg(S,cubo((-4.8,-1.7),(4.7,1.6),0,2.3)),2.4
# ---------- s8: painel de fichas (60, 55 ou 49); as escolhidas sobem
def s8(n=60,sobe=(9,13,21,32,33,59),col=10,todas=False):
    S=nova(amb=.7,sol=3.3,ang=(50,0,-58)); mesa(cor=(.09,.22,.27)); lin=math.ceil(n/col); caixa('pn',col*.8+.3,lin*.8+.3,.2,mat('azul'),(0,0,0)); F={}
    for i in range(n):
        x,y=(i%col-(col-1)/2)*.8,((lin-1)/2-i//col)*.8; k=i+1 in sobe
        if k: caixa(f'fu{i}',.7,.7,1.0,mat('laranja'),(x,y,.2)).scale.z=.01
        F[i+1]=(ficha(i+1,.7,.2,(x,y,.2),(236,110,44) if k else (240,230,206),(62,20,8) if k else (40,56,72)),bpy.data.objects.get(f'fu{i}') if k else None)
    camera(S,(0,-.1,.3),12.0 if lin<=6 else 12.6,(1920,1080),elev=42,az=28)
    def pose(t):
        for j,k in enumerate(sobe): u=ease(min(1,max(0,(t-.25-(j*.35 if len(sobe)<8 else j*.05))/.45))); o,f=F[k]; h=.75*u; o.location.z=.2+h; f.scale.z=max(.001,h)
    p=[(F[k][0].location.x+a,F[k][0].location.y+b,c) for k in sobe for a in(-.4,.4) for b in(-.4,.4) for c in(.2,1.25)]; return S,pose,reg(S,p),3.0
# ---------- s9: ilhas em camadas no mar de papel, barcos e gente
def s9():
    S=nova(amb=.74,sol=3.3,ang=(50,0,-50),cor=(1,.88,.68)); R=random.Random(9); mesa(cor=(.07,.30,.36))
    for i in range(9): y=-6+i*1.5; pts=[(-14+k*.5,y+.16*math.sin(k*1.1+i)) for k in range(57)]; placa(f'on{i}',pts+[(x,yy-.10) for x,yy in pts[::-1]],.03,mat('ond',(.22,.50,.54)))
    for i,(x,y,h,r) in enumerate([(-2.6,2.2,1.5,1.7),(.3,.1,.8,1.0),(2.4,-1.2,1.1,1.3),(-.4,-2.6,.5,.7),(-3.4,-1.6,.5,.6),(3.4,2.2,.45,.7)]):
        f=[(R.uniform(.06,.2),R.randrange(2,6),R.uniform(0,6)) for _ in range(3)]; placa(f'pr{i}',[(1.14*r*math.cos(q/40*6.283)*(1+sum(A*math.sin(m*q/40*6.283+p) for A,m,p in f)),1.14*r*math.sin(q/40*6.283)*(1+sum(A*math.sin(m*q/40*6.283+p) for A,m,p in f))) for q in range(40)],.1,mat('creme'),(x,y,.035+.012*i)); montanha(f'il{i}',x,y,h,r*.76,R,['verde','verde','musgo','areia'],.13)
    B=[]
    for i,(x,y) in enumerate([(.5,3.0),(1.6,1.2),(.9,-4.0)]): c=placa(f'bc{i}',[(-.4,0),(-.25,-.13),(.25,-.13),(.45,0),(.25,.13),(-.25,.13)],.14,mat('vinho'),(x,y,.03)); v=recorte_em_pe(f'bv{i}',[(-.2,.14),(.25,.14),(-.02,.8)],.02,mat('papel'),(0,0,0)); v.parent=c; B.append((c,x))
    camera(S,(0,-.2,.4),11.2,(1920,1080),elev=34)
    def pose(t): [setattr(c.location,'x',x+.16*t) or setattr(c.rotation_euler,'x',.05*math.sin(t*2+i)) for i,(c,x) in enumerate(B)]
    return S,pose,reg(S,cubo((-.1,-4.2),(3.1,3.2),0,.9)),6.0
# ---------- s10: 433 pessoas-peao em volta do mesmo monte de moedas
def s10(n=433):
    S=nova(amb=.7,sol=3.3,ang=(50,0,-55),cor=(1,.86,.66)); R=random.Random(10); mesa(cor=(.30,.07,.09)); caixa('ped',1.7,1.7,.3,mat('papel'),(0,0,0)); M=[]
    for i in range(5):
        for j in range(5):
            for k in range(4+(i+j)%4): bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=.145,depth=.055,location=(-.62+i*.31,-.62+j*.31,.33+k*.057)); o=bpy.context.object; o.data.materials.append(mat('amarelo')); M.append(o)
    P=[]; k=0; r=1.75
    while k<n:
        q=int(2*math.pi*r/.36)
        for i in range(q):
            if k>=n: break
            a=6.283*i/q+r; x,y=r*math.cos(a),r*math.sin(a); c=R.choice(['petroleo','papel','laranja','azul','verde','rosa','areia']); o=caixa(f'pa{k}',.19,.19,.34,mat(c),(x,y,0),a,afina=.7); h=caixa(f'pc{k}',.15,.15,.15,mat(R.choice(['pele1','pele2','pele3'])),(0,0,.34)); h.parent=o; P.append((o,h,r)); k+=1
        r+=.36
    camera(S,(0,0,.2),13.6,(1920,1080),elev=36)
    def pose(t):
        for o,h,r in P: u=min(1,max(0,(t-(r-1.7)*.42)/.35)); o.hide_render=h.hide_render=u<=0; o.scale=(1,1,max(.02,ease(u)))
    return S,pose,(0,0,1920,1080),2.8
# ---------- s11: sala com 23 pessoas e o bolo; duas de laranja fazem anos no mesmo dia
def s11(n=23):
    S=nova(amb=.66,sol=3.0,ang=(48,0,-52),cor=(1,.85,.62)); mesa(cor=(.06,.12,.18)); R=random.Random(12); quarto('vinho','creme',7.2); moveis_mesa(0,.2,1.7,1.1,.62); [caixa(f'bl{i}',1.0-.28*i,.66-.18*i,.2,mat(['papel','rosa','papel'][i]),(0,.2,.70+.2*i)) for i in range(3)]; caixa('ve',.04,.04,.2,mat('laranja'),(0,.2,1.3)); G=[]
    ps=[(x*1.0-2.8,y*1.02-2.9) for y in range(6) for x in range(7) if not(1<=x<=4 and 2<=y<=3) and not (x in(2,3) and y==1)]; R.shuffle(ps)
    for i in range(n): c=('laranja','azul') if i in(4,15) else (R.choice(['petroleo','papel','verde','amarelo','azul','rosa']),R.choice(['escuro','terra','azul'])); x,y=ps[i]; G.append((gente(f'g{i}',x,y,math.atan2(-x,-(y-.2)*-1) if 0 else math.atan2(y-.2,x)-math.pi/2,R,c,R.uniform(.92,1.08)),i,y))
    camera(S,(0,0,.55),11.0,(1920,1080),elev=34)
    def pose(t):
        for e,i,y in G: e.location.z=.26*abs(math.sin(math.pi*min(1,max(0,(t-1.2)/.45)))) if i in(4,15) else 0
    ps2=[p for e,i,y in G if i in(4,15) for p in cubo((e.location.x-.4,e.location.y-.4),(e.location.x+.4,e.location.y+.4),0,1.6)]; return S,pose,reg(S,ps2),2.4
# ---------- s12: linha do tempo; uma folhinha por sorteio, fileira que faz curva, duas iguais
def s12(n=880):
    S=nova(amb=.7,sol=3.2,ang=(46,0,-52)); mesa(cor=(.40,.42,.36)); R=random.Random(13); T=[]; col=44; vs=[];
    for i in range(n):
        l,c=divmod(i,col); c=c if l%2==0 else col-1-c; k=i in(213,741); T.append((caixa(f'sr{i}',.19,.25,.035 if not k else .42,mat('laranja' if k else ['papel','creme','areia'][R.randrange(3)]),((c-col/2)*.25,(9.5-l)*.36,0)),i))
    camera(S,(0,0,.1),14.2,(1920,1080),elev=44,az=20)
    def pose(t): [setattr(o,'hide_render',i>t*300) for o,i in T]
    return S,pose,(0,60,1920,1080),3.2
# ---------- s13: Paris de papel, 1729
def mansarda(n,x,y,a,b,h,c,R):
    caixa(n,a,b,h,mat(c),(x,y,0)); caixa(n+'fr',a*1.05,b*1.05,.07,mat('papel'),(x,y,h)); caixa(n+'t',a,b,.6,mat('ardosia',(.17,.21,.28)),(x,y,h+.07),afina=.74); caixa(n+'ch',.17,.17,.5,mat('terra'),(x-a*.25,y,h+.55))
    for l in range(int(h/.55)):
        for i in range(max(1,int(a/.42))): k=max(1,int(a/.42)); caixa(f'{n}v{l}{i}',.16,.04,.30,mat('amarelo' if R.random()<.35 else 'azul'),(x-a/2+(i+.5)*a/k,y-b/2-.01,.2+l*.55))
        for i in range(max(1,int(b/.42))): k=max(1,int(b/.42)); caixa(f'{n}w{l}{i}',.04,.16,.30,mat('amarelo' if R.random()<.25 else 'azul'),(x+a/2+.01,y-b/2+(i+.5)*b/k,.2+l*.55))
def s13():
    S=nova(amb=.66,sol=3.2,ang=(54,0,-48),cor=(1,.80,.55)); mesa(cor=(.10,.16,.24)); R=random.Random(17); caixa('chA',11,6,.3,mat('areia'),(0,3.4,-.0-.3+.3)); caixa('rioP',11,1.7,.06,mat('rioc',(.12,.36,.46)),(0,-.45,0)); caixa('chB',11,3,.3,mat('areia'),(0,-2.8,0)); z=.3; X=-4.7
    for lin,y in enumerate((1.35,2.9,4.5)):
        x=-5.1
        while x<4.7:
            a=R.uniform(.95,1.5); n0=len(bpy.data.objects); mansarda(f'h{lin}{x:.1f}',x+a/2,y+.1,a,1.05,R.uniform(1.1,1.9)+.25*lin,R.choice(['creme','papel','areia','rosa']),R); novos=[o for o in bpy.context.scene.objects if o.name.startswith(f'h{lin}{x:.1f}')]; [setattr(o.location,'z',o.location.z+z) for o in novos]; x+=a+.12
    # ponte apoiada nas duas margens, com pilares no rio
    caixa('pt',.95,2.1,.12,mat('papel'),(1.0,-.45,.32)); [caixa(f'pl{k}',.95,.2,.34,mat('creme'),(1.0,-.45+k,0)) for k in(-.45,.45)]; [caixa(f'gc{k}',.06,2.1,.16,mat('creme'),(1.0+k,-.45,.44)) for k in(-.45,.45)]
    [arvore(f'av{i}',-4.6+i*.95,-2.0,.62,'verde') for i in range(10) if abs(-4.6+i*.95-1.0)>.6]; [setattr(o.location,'z',o.location.z+.3) for o in S.objects if o.name.startswith('av')]
    b=placa('bar',[(-.55,0),(-.35,-.17),(.35,-.17),(.6,0),(.35,.17),(-.35,.17)],.17,mat('vinho'),(-3,-.45,.05)); G=[gente(f'g{i}',0,0,0,R,c,.44) for i,c in enumerate([('vinho','papel'),('azul','creme'),('verde','escuro')])]
    camera(S,(0,.4,.9),10.6,(1920,1080),elev=30,az=35)
    def pose(t):
        b.location.x=-3.6+.28*t
        for i,e in enumerate(G): p=t*1.6+i*.4; e.location=(-3.6+i*1.5+.36*t,-1.72-.0,.3+.05*abs(math.sin(math.pi*p))); e.rotation_euler=(0,.04*math.sin(math.pi*p),math.pi/2)
    return S,pose,reg(S,cubo((-4.3,-2.0),(2.6,.1),0,1.1)),6.0
# ---------- s14: o jantar; velas, papeis, dois homens de peruca
def peruca(e,n,h=1.0):
    for c in [c for c in e.children if c.name.startswith((n+'ca',n+'cn'))]: c.hide_render=True; c.name='x'+c.name
    for nm,a in(('t',(.28,.27,.10,0,0,1.12)),('d',(.09,.22,.30,.135,.03,.90)),('l',(.09,.22,.30,-.135,.03,.90)),('b',(.26,.1,.27,0,.12,.88))): o=caixa(n+'w'+nm,*a[:3],mat('papel'),a[3:],afina=.9); o.parent=e
def s14():
    S=nova(amb=.34,sol=1.9,ang=(55,0,-55),cor=(1,.70,.42)); mesa(cor=(.05,.05,.08)); R=random.Random(19); quarto('verde','terra',5.4); moveis_mesa(0,0,2.7,1.2,.78,'vinho'); A=sentado('va',-.75,.95,0,R,('vinho','escuro')); B=sentado('lc',.75,.95,0,R,('azul','escuro')); peruca(A,'va'); peruca(B,'lc')
    for i,x in enumerate((-1.0,0,1.0)):
        caixa(f'cs{i}',.16,.16,.05,mat('amarelo'),(x,.18,.86)); caixa(f'vl{i}',.06,.06,.32,mat('papel'),(x,.18,.91)); f=caixa(f'fg{i}',.06,.06,.13,mat('laranja'),(x,.18,1.23),afina=.2); l=bpy.data.lights.new(f'lz{i}','POINT'); l.energy=14; l.color=(1,.62,.28); l.shadow_soft_size=.12; o=bpy.data.objects.new(f'lz{i}',l); S.collection.objects.link(o); o.location=(x,.18,1.5)
    for i in range(3): caixa(f'pr{i}',.34,.34,.03,mat('papel'),(-1.0+i*1.0,-.3,.86)); 
    q=[(caixa(f'pd{i}',.22,.15,.012,mat('papel'),(0,0,0),R.uniform(-.2,.2)),i) for i in range(16)]; caixa('qd',1.3,.06,.9,mat('amarelo'),(.7,2.66,1.15)); caixa('qe',1.1,.06,.7,mat('petroleo'),(.7,2.63,1.25)); caixa('lar',1.2,.4,1.2,mat('papel'),(-1.3,2.45,0)); caixa('lab',.7,.42,.7,mat('escuro'),(-1.3,2.44,0))
    camera(S,(0,.25,.85),6.9,(1920,1080),elev=30,az=30)
    def pose(t):
        B.rotation_euler=(0,.03*math.sin(t*2.1),.35); A.rotation_euler=(0,0,.30-.06*math.sin(t*1.3))
        for o,i in q: u=ease(min(1,max(0,(t-.5-i*.16)/.4))); o.hide_render=u<=0; o.location=(.75-(.1+.0*i)*u,.35-.72*u,.862+.013*i+.22*math.sin(math.pi*u)*(1 if u<1 else 0))
    return S,pose,reg(S,cubo((-1.1,-.4),(1.1,1.2),.8,1.55)),4.0
# ---------- s15: Virginia, 1992; mercado, caixas de bilhete e a impressora
def s15():
    S=nova(amb=.72,sol=3.2,ang=(50,0,-40),cor=(1,.87,.68)); R=random.Random(23); mesa('cinza',(.20,.23,.27)); caixa('calc',14,3.4,.1,mat('creme'),(0,-.3,0)); caixa('mk',7.4,3.0,2.5,mat('areia'),(-.6,2.9,0)); caixa('tel',7.7,3.3,.22,mat('vinho'),(-.6,2.9,2.5)); fr=1.4
    for i in range(4): caixa(f'vt{i}',1.25,.06,1.25,mat('azul'),(-3.4+i*1.4,fr-.02,.4)); caixa(f'vs{i}',1.05,.06,.3,mat(['laranja','amarelo','verde','rosa'][i]),(-3.4+i*1.4,fr-.05,.5))
    caixa('pt',.95,.08,1.75,mat('escuro'),(2.35,fr-.03,.1)); caixa('lt',4.2,.14,.62,mat('petroleo'),(-1.2,fr-.06,1.83)); t=mat('tmk',img=textura('mercado','MERCADO',(12,82,96),(250,236,206)),var=.02); obj('ltT',[(-2.9,fr-.135,1.87),(.5,fr-.135,1.87),(.5,fr-.135,2.42),(-2.9,fr-.135,2.42)],[(0,1,2,3)],t,uv=lambda v:((v.x+2.9)/3.4,(v.z-1.87)/.55))
    [pilha(f'pq{i}',-4.6+i*.75,-1.1,.35+.22*(i%4),i%3,.6,.4,R=R,z0=.1) for i in range(5)]
    G=[]; C=[('petroleo','escuro'),('papel','azul'),('verde','terra'),('laranja','azul')]
    for i in range(4): e=gente(f'g{i}',0,0,0,R,C[i],1.0); k=caixa(f'cx{i}',.46,.34,.3,mat('terra'),(0,-.32,.50),topo=mb(i%3)); k.parent=e; G.append((e,i))
    camera(S,(-.6,.2,.95),11.4,(1920,1080),elev=30,az=30)
    def pose(t):
        for e,i in G: p=t*1.7+i*.5; e.location=(1.9-i*1.35-.5*t,-.25,.1+.06*abs(math.sin(math.pi*p))); e.rotation_euler=(0,.04*math.sin(math.pi*p),-math.pi/2)
    return S,pose,reg(S,cubo((-5.2,-.8),(2.5,.3),.1,1.45)),5.0
# ---------- s16: cem reais em cem blocos; 44 premio, 17 seguridade, 7 seguranca, 32 resto (arredondado)
def s16():
    S=nova(amb=.72,sol=3.2,ang=(48,0,-55)); mesa(cor=(.09,.22,.27)); caixa('bs',6.9,6.9,.2,mat('azul'),(0,0,0)); B=[]
    for i in range(100): g=0 if i<44 else 1 if i<61 else 2 if i<68 else 3; c,l=divmod(i,10); B.append((caixa(f'b{i}',.56,.56,.55,mat(['laranja','amarelo','rosa','creme'][g]),((c-4.5)*.64,(4.5-l)*.64,.2)),g,c))
    camera(S,(0,0,.5),13.8,(1920,1080),elev=38)
    def pose(t): [setattr(o.scale,'z',.35+[1.9,1.0,.55,.12][g]*ease(min(1,max(0,(t-.3-g*.5-c*.03)/.5)))) for o,g,c in B]
    return S,pose,reg(S,cubo((-3.3,-3.3),(3.3,3.3),.2,1.6)),2.8
# ---------- s17: a mesa da familia, de noite, com o bilhete laranja no centro (fecho)
def s17():
    S=nova(amb=.36,sol=1.5,ang=(52,0,-55),cor=(.75,.82,1)); mesa(cor=(.03,.05,.10)); R=random.Random(29); quarto('petroleo','areia',5.6); moveis_mesa(0,0,2.6,1.7,.78); G=[]
    for i,(x,y,r,c) in enumerate([(-.7,1.25,0,('laranja','azul')),(.7,1.25,0,('papel','escuro')),(-1.75,.1,math.pi/2,('verde','terra')),(1.75,.1,-math.pi/2,('vinho','azul'))]): G.append((sentado(f'f{i}',x,y,r,R,c),i,r))
    caixa('bil',.62,.40,.014,mat('laranja'),(0,0,.86),.12,topo=mb('L')); [caixa(f'co{i}',.12,.12,.2,mat('papel'),(x,y,.86),afina=1.15) for i,(x,y) in enumerate([(-.8,.45),(.75,.5),(-.95,-.3),(.95,-.25)])]
    caixa('jan',1.5,.05,1.2,mat('papel'),(.9,2.72,1.0)); caixa('vid',1.3,.05,1.0,mat('azul'),(.9,2.69,1.1)); caixa('ap',1.2,.42,.8,mat('terra'),(-1.3,2.5,0)); arvore('an',-1.3,2.45,1.5,'verde'); [setattr(o.location,'z',o.location.z+.8) for o in S.objects if o.name.startswith('an')]
    caixa('lu',.5,.5,.3,mat('amarelo'),(0,0,2.75),afina=.4); caixa('fio',.02,.02,3.6,mat('escuro'),(0,0,3.05)); l=bpy.data.lights.new('lz','AREA'); l.shape='DISK'; l.size=.4; l.energy=34; l.color=(1,.74,.42); o=bpy.data.objects.new('lz',l); S.collection.objects.link(o); o.location=(0,0,2.72)
    camera(S,(0,.25,.9),7.2,(1920,1080),elev=32,az=36)
    def pose(t): [setattr(e,'rotation_euler',(0,.025*math.sin(t*1.9+i*1.7),r+.12*math.sin(t*.9+i*2))) for e,i,r in G]
    return S,pose,reg(S,cubo((-2.1,-.3),(2.1,1.6),.5,1.4)),6.0
# versoes: nome -> (cenario, parametros, falas). Ordem das bolinhas: a fonte nao da a ordem; 2025 e o 1o da Bulgaria saem em ordem crescente, a 2a embaralhada e ilustrativa
V={'s5a':(s5,{},'C0T5 C1T1 C1T6 C5T3'),'s5c':(s5,dict(n=55,sorteio=(9,45,36,27,18,54)),'C2T2b C2T4'),'s5d':(s5,dict(n=49,sorteio=(4,15,23,24,35,42)),'C3T3'),'s5e':(s5,dict(n=49,sorteio=(23,4,42,15,35,24)),'C3T4 C3T5'),
 's6':(s6,{},'C1T2'),'s7':(s7,{},'C1T3 C1T4 C1T5 C1T7 C1T8 C1T9 C1T10 C2T12'),
 's8a':(s8,{},'C1T11 C1T12'),'s8e':(s8,dict(sobe=(5,18,27,34,46,53)),'C1T13'),'s8f':(s8,dict(sobe=(8,17,24,36,41,49,55)),'C1T14'),'s8g':(s8,dict(sobe=(2,6,8,13,17,21,24,30,36,39,41,47,52,55,58)),'C1T15'),
 's8b':(s8,dict(n=55,sobe=(9,18,27,36,45,54),col=9),'C2T3 C2T8'),'s8c':(s8,dict(sobe=tuple(range(1,32))),'C2T13'),'s8d':(s8,dict(n=49,sobe=(4,15,23,24,35,42),col=7),'C3T6 C3T7 C3T8'),
 's9':(s9,{},'C2T2a'),'s10':(s10,{},'C2T5 C2T6 C2T9 C2T10 C2T11 C4T15'),'s11':(s11,{},'C3T10'),'s12':(s12,{},'C3T1 C3T2 C3T9 C3T11 C3T12 C3T13 C3T14'),'s13':(s13,{},'C0T7 C0T8 C4T1 C4T2 C4T8 C4T9'),
 's14':(s14,{},'C4T3 C4T4 C4T5 C4T6 C4T7 C5T1'),'s15':(s15,{},'C4T10 C4T11 C4T12 C4T13'),'s16':(s16,{},'C5T4 C5T5'),'s17':(s17,{},'C5T7 C5T8 C5T9')}
REUSO={'s1':'C0T1 C4T14 C5T2','s2':'C0T2 C3T15','s3':'C0T3 C0T6 C5T6','s4':'C0T4 C1T16 C2T1 C2T7'}
if __name__=='__main__': f,p,_=V[sys.argv[1]]; executa(f,sys.argv[1],sys.argv[2],p)
