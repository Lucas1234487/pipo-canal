# Os planos animados: cada funcao monta o palco e devolve pose(t), t em segundos do filme. fmt 'h' (1920x804) ou 'v' (1080x1920)
from palco import *
FPS=30
QUENTE=(1,.63,.32); FRIO=(.42,.60,1)
PLANOS=dict(mesa4=(0,184),cidade=(184,279),vela=(279,349),mesa15=(349,477),parede=(477,646),dia7=(646,740),dia10=(740,797),vazio=(797,863),janela=(6465,6644),gnomon=(6644,6882),laje=(6882,7031),voo=(7031,7165),porta=(7165,7368))
def reboco(): return assado('tabuas','tabuas',8.8,.62,.75,.09,(.62,.60,.60),ior=.35)
def madeira(): return solido('madeira',(.030,.017,.010),(.13,.075,.04),1.1,.42,.35,7,estica=(.3,3,3))
def ferro(): return solido('ferro',(.02,.018,.016),(.09,.075,.06),6,.45,.4)
def _mesa(S,dia,semana,arr=None):
    v=S['fmt']=='v'; zt=-2.75 if v else -.2; caixa('parede',-30,30,.12,.6,-12,30,reboco()); mm=madeira()
    for k in range(5): caixa(f'tabua{k}',-20,20,-5.2+k*1.05,-5.2+k*1.05+1.03,zt-.3,zt,mm,.03)
    prego((0,-.02,5.2-.12),ferro()); f=Folha(dia,semana); f.o.location=(0,0,5.2)
    if dia==4:
        for j,d in enumerate((.02,.035,.05)): p=Folha(16+j); p.o.location=(.03*(j-1),.07+d,5.19-.02*j); p.parada(0,0); P=p.base(0,0); P[:,1]*=.15; p.poe(P)
    return f,zt,v
def mesa4(S):
    f,zt,v=_mesa(S,4,'quinta-feira'); a=Folha(3,'quarta-feira'); a.o.location=(0,-.10,5.2); vx,vy=(1.85,-2.3) if v else (3.0,-1.75)
    V=Vela(vx,vy,zt,2.55 if v else 2.35,en=560 if v else 470); mundo(FRIO,.02); luz('AREA',(-8,-7,8),900,FRIO,2.5,alvo=(-1,0,3)); cam=camera(50,2.4)
    def pose(t):
        a.arranca(t,min(1,.13+t/1.75*.87)); a.o.hide_render=t>1.8; f.parada(t,1+1.6*math.exp(-((t-1.0)/.45)**2)); V.pose(t,1,.35*math.exp(-((t-.85)/.28)**2)-.18*math.exp(-((t-1.4)/.28)**2)); k=t/6.13; e=.6*k+.4*suave(0,1,k)
        if v: mira(cam,(.5-.3*e,-15.6+2.3*e,2.2+.1*e),(.16,0,1.95+.25*e),foco=15.4-2.3*e)
        else: mira(cam,(1.6-.9*e,-13.4+2.6*e,3.0+.1*e),(.95-.25*e,0,3.12+.05*e),foco=13.3-2.6*e)
    return pose
def mesa15(S):
    f,zt,v=_mesa(S,15,'sexta-feira'); V=Vela(1.35 if v else 3.0,-2.3 if v else -1.75,zt,2.0,en=0); mundo((.55,.70,1),.10); cam=camera(50,2.4)
    sol=luz('SUN',(-10,-10,8),0,(1,.70,.42),.02,alvo=(0,0,2)); mj=emite('nada',(0,0,0),0)
    m=mj   # janela: caixilho que recorta o sol na parede
    J=[]
    for x in(-2.6,-.12,2.36): J.append(caixa('cx',x-.0,x+.24,-7,-6.9,-6,8,m))
    for z in(-4.2,-.6,3.0): J.append(caixa('cx',-2.6,2.6,-7,-6.9,z,z+.2,m))
    J+=[caixa('cx',-60,-2.5,-7,-6.9,-30,40,m),caixa('cx',2.5,60,-7,-6.9,-30,40,m),caixa('cx',-60,60,-7,-6.9,3.1,40,m),caixa('cx',-60,60,-7,-6.9,-30,-4.2,m)]
    for j in J: j.visible_camera=False; j.visible_diffuse=False
    P=np.random.default_rng(5).uniform(0,1,(60,5)); mp=solido('po',(.8,.7,.5),(1,.9,.7)); po=[]
    for i in range(60): q=torno('po',[(.001,-.012),(.012,0),(.001,.012)],mp,5); po.append(q)
    def pose(t):
        k=(t-11.63)/4.27; e=suave(-.05,.75,k); V.pose(t,0); V.brasa(0); sol.data.energy=7.5*e; d=Vector((.62-.10*k,1.0,-.30-.04*k)); sol.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
        for j in J: j.location=(-3.9-.9*(1-e)+.25*k,0,5.0)
        for i,o in enumerate(po): p=P[i]; o.location=(-4+8*((p[0]+.012*t)%1),-1-5*p[1],-1+7*((p[2]+.01*t)%1)+.1*math.sin(t+p[3]*6))
        f.parada(t,1); mundo((.55,.70,1),.05+.16*e)
        if v: mira(cam,(.2+.12*k,-13.4+.7*k,2.3),(.12,0,2.15),foco=13.1-.7*k)
        else: mira(cam,(.7-.4*k,-10.9+.7*k,3.1),(.65-.1*k,0,3.15),foco=10.8-.7*k)
    return pose
# ---- vela que apaga
def vela(S):
    v=S['fmt']=='v'; V=Vela(0,0,0,3.2,.42,en=420,ch=1.35,pratinho=False); mundo(FRIO,.006); caixa('fundo',-40,40,9,9.4,-20,30,reboco()); luz('AREA',(-5,3.5,6),70,FRIO,1.2,alvo=(0,0,3.6)); cam=camera(70,2.0)
    N=NT('fumo'); g=N.n('LayerWeight'); g.inputs[0].default_value=.35; e=N.n('Emission'); e.inputs[0].default_value=(.50,.62,.85,1); fz=N.n('Value'); fz.name='q'; e.inputs[1].default_value=.20; uv=N.n('UVMap'); s=N.n('SeparateXYZ'); N.l(uv.outputs[0],s.inputs[0]); b=N.mat('POWER',N.mat('SINE',N.mat('MULTIPLY',s.outputs[0],math.pi)),1.6); a=N.mat('MULTIPLY',N.mat('MULTIPLY',b,s.outputs[2]),1,clamp=True)
    sx=N.mat('MULTIPLY',N.mat('MULTIPLY',b,N.mat('SUBTRACT',1,s.outputs[1],clamp=True)),fz.outputs[0],clamp=True); t_=N.n('BsdfTransparent'); mx=N.n('MixShader'); N.l(sx,mx.inputs[0]); N.l(t_.outputs[0],mx.inputs[1]); N.l(e.outputs[0],mx.inputs[2]); N.l(mx.outputs[0],N.o.inputs[0])
    nh=90; tiras=[]
    for q in range(4):
        uvv=[(i/6,j/nh) for j in range(nh+1) for i in range(7)]; fs=[(j*7+i,j*7+i+1,j*7+i+8,j*7+i+7) for j in range(nh) for i in range(6)]; o=malha('fumo',np.zeros((len(uvv),3)),fs,N.m,uv=uvv,liso=True); o.visible_shadow=False; tiras.append(o)
    def pose(t):
        T=t-9.86; viv=1-suave(0,.20,T); sop=.12*math.sin(t*3)*(T<-.4)+suave(-.28,.05,T)*1.15+.1*math.sin(t*31)*(T>-.3); V.pose(t,viv if T<.20 else 0,sop); V.brasa(60*math.exp(-max(0,T)*1.7) if T>0 else 0)
        for q,o in enumerate(tiras):
            o.hide_render=T<.05
            if T<.05: continue
            H=2.3*T+.25; P=[]; 
            for j in range(nh+1):
                k=j/nh; z=k*H; id_=T-k*T*.95; tw=q*.9+z*1.7-t*2.2; am=.03+.20*k**1.3*min(1,T); cx=am*math.sin(z*2.3-t*3.1+q*.7)+.35*k*k*(1 if q%2 else .3)*min(1,T); cy=am*math.cos(z*1.9-t*2.3+q); w=.03+.17*k**.8
                for i in range(7): f=(i/6-.5)*2*w; P.append((cx+f*math.cos(tw),cy+f*math.sin(tw),V.top.z+.2+z))
            o.data.vertices.foreach_set('co',np.array(P,np.float32).ravel()); o.data.update()
        fz.outputs[0].default_value=.55*min(1,max(0,T)*6)*(1-suave(.9,1.75,T)); k=(t-9.3)/2.33
        mira(cam,(.0,-9.6+.9*k,3.95) if not v else (0,-12.5+1.0*k,4.0),(0,0,3.85 if not v else 3.6),foco=9.6-.9*k if not v else 12.5-k)
    return pose
# ---- parede dos doze dias
def _parede(S,am=70):
    v=S['fmt']=='v'; caixa('parede',-60,60,.12,.6,-40,40,reboco()); nc,nl=(3,4) if v else (6,2); dx,dz=3.75,4.75; fe=ferro(); F={}
    for i,d in enumerate(range(4,16)):
        c,l=i%nc,i//nc; x=(c-(nc-1)/2)*dx; z=((nl-1)/2-l)*dz+2.0; f=Folha(d,{4:'quinta-feira',15:'sexta-feira'}.get(d),queima=4<d<15); f.o.location=(x,0,z); f.c=(x,z-2.0); prego((x,-.02,z-.12),fe); F[d]=f
        # marca clara que a folha deixa na parede
    mar=assado('marca','tabuas',8.8,.7,.6,.08,(1.25,1.22,1.18),ior=.3)
    for d in range(5,15): x,z=F[d].c; malha('marca',[(x-1.42,.112,z-1.9),(x+1.42,.112,z-1.9),(x+1.42,.112,z+1.9),(x-1.42,.112,z+1.9)],[(0,1,2,3)],mar)
    mundo(FRIO,.05); return F,v,dx,dz
def _fogo(F):
    L={d:luz('POINT',(F[d].c[0],-.75,F[d].c[1]),0,(1,.36,.08),.35) for d in range(5,15)}
    def q(t,ini,dur):
        for d in range(5,15):
            x=(t-ini(d))/dur(d); k=-.42+1.95*x; F[d].parada(t,1.2,k); F[d].o.hide_render=k>1.5; on=suave(0,.15,x)*(1-suave(.75,1.0,x)); L[d].data.energy=95*on*(1+.2*math.sin(t*13+d)+.12*math.sin(t*29+d*2)); L[d].location=(F[d].c[0]+.4*math.sin(t*2+d),-.8,F[d].c[1]-2+4*min(1,max(0,k)))
        F[4].parada(t); F[15].parada(t)
    return q
def _cinza(F,n,ini,dur,sem=3):
    C=Cinza(n,sem)
    def fonte(i,nasc,q):
        d=5+int(q[6]*9.99); x=(nasc-ini(d))/dur(d)
        if not 0<x<1.6: return None
        if x>.92: return F[d].c[0]+(q[0]-.5)*3.4,-.4-2*q[1],F[d].c[1]-2+5.5*q[4],-.9
        k=-.42+1.95*x; return F[d].c[0]+(q[0]-.5)*2.7,-.3,F[d].c[1]-2+4*min(1,max(.02,k+(q[1]-.5)*.3))
    return lambda t: C.pose(t,fonte)
def parede(S):
    F,v,dx,dz=_parede(S); ini=lambda d:17.55+.17*((d*7)%10); dur=lambda d:5.2; fg=_fogo(F); cz=_cinza(F,150,ini,dur); cam=camera(50,4)
    lq=luz('POINT',(-3.2,-5.5,-3.5) if not v else (-1.5,-6,-8),900,QUENTE,.5); luz('AREA',(12,-14,14),2200,FRIO,5,alvo=(0,0,0))
    def pose(t):
        fg(t,ini,dur); cz(t); lq.data.energy=(1500 if v else 1150)*(1+.07*math.sin(t*9)+.05*math.sin(t*14.7)); k=(t-15.9)/5.63; e=.35*k+.65*suave(0,1,k)
        if v: mira(cam,(-.8+.8*e,-20.5-7.0*e,1.6*(1-e)),(-.6*(1-e),0,2.4*(1-e)),foco=20.3+7*e)
        else: mira(cam,(-3.6+3.6*e,-18.5-13.6*e,1.6*(1-e)-.2),(-3.2*(1-e),0,1.0*(1-e)),rol=0,foco=18.4+13.6*e)
    return pose
def _perto(S,D,t0,t1,q0,q1):
    F,v,dx,dz=_parede(S); fg=_fogo(F); dur=lambda d:(t1-t0)/(q1-q0); ini=lambda d:t0-q0*dur(d)+(0 if d==D else .5*math.sin(d*2.1)); cz=_cinza(F,130,ini,dur,D); cam=camera(65,2.2); x,z=F[D].c
    lq=luz('POINT',(x-3.5,-5,z-2.5),420,QUENTE,.5); luz('AREA',(x+8,-10,z+10),900,FRIO,4,alvo=(x,0,z))
    def pose(t):
        fg(t,ini,dur); cz(t); lq.data.energy=420*(1+.07*math.sin(t*9)+.05*math.sin(t*14.7)); k=(t-t0)/(t1-t0); s=1 if D==7 else -1
        if v: mira(cam,(x+.7*s*(1-k),-12.6+1.1*k,z-.3),(x,0,z-.3),foco=12.5-k)
        else: mira(cam,(x+1.7*s*(1-.8*k),-11.4+1.3*k,z+.1),(x+.25*s,0,z+.12),foco=11.3-1.3*k)
    return pose
def dia7(S): return _perto(S,7,21.53,24.67,.20,.66)
def dia10(S): return _perto(S,10,24.67,26.57,.14,.60)
def vazio(S):
    F,v,dx,dz=_parede(S); dur=lambda d:5.2; ini=lambda d:26.35-5.2*(.90+.012*((d*7)%10)); fg=_fogo(F); cz=_cinza(F,150,ini,dur,8); cam=camera(50,5)
    for d in(4,15): x,z=F[d].c; F[d].lz=luz('SPOT',(x*1.05,-9,z+3),900,QUENTE,.4,alvo=(x,0,z),spot_size=.62,spot_blend=.9)
    luz('AREA',(-14,-16,16),3800,FRIO,5,alvo=(2,0,-1))
    def pose(t):
        fg(t,ini,dur); cz(t); k=(t-26.57)/2.2; fl=1+.07*math.sin(t*9)+.05*math.sin(t*14.7)
        for d in(4,15): F[d].lz.data.energy=(2100+900*suave(0,1,k))*fl
        if v: mira(cam,(0,-30.2-1.0*k,-.9),(0,0,-.9),foco=30+k)
        else: mira(cam,(0,-33.2-1.2*k,-.1),(0,0,.0),foco=33.1+k)
    return pose
# ---- o ano que nao acaba: corredor de dias
PASSO=4.2; LARG=2.6; ALT=7.0
def _corredor(S,arcos,fog=(.021,(.004,.006,.012))):
    mundo(FRIO,.05); v=S['fmt']=='v'; pd=assado('pedra','pedra',8.4,.88,.9,.16,(.62,.60,.58),fog=fog); ch=assado('chao','pedra',12.6,.30,.45,.07,(.34,.33,.33),fog=fog,ior=.5)
    N=11; R=LARG; pf=[(-R,0),(-R,ALT-R)]+[(-R*math.cos(math.pi*k/N),ALT-R+R*math.sin(math.pi*k/N)) for k in range(1,N)]+[(R,ALT-R),(R,0)]; e=.95
    vs=[];fs=[]; n=len(pf)
    for y in(0,.8): vs+=[(x,y,z) for x,z in pf]
    out=[(-15,0),(-15,ALT-R)]+[(-15+30*k/N,16) for k in range(1,N)]+[(15,ALT-R),(15,0)]
    for y in(0,.8): vs+=[(x,y,z) for x,z in out]
    for i in range(n-1): fs+=[(i,i+1,n+i+1,n+i),(2*n+i,2*n+i+1,i+1,i),(n+i,n+i+1,3*n+i+1,3*n+i)]
    arco=malha('arco',vs,fs,pd); b=arco.modifiers.new('b','BEVEL'); b.width=.07; b.segments=2; b.limit_method='ANGLE'
    R2=R+.55; pf2=[(-R2,0),(-R2,ALT-R+.2)]+[(-R2*math.cos(math.pi*k/N),ALT-R+.2+R2*math.sin(math.pi*k/N)) for k in range(1,N)]+[(R2,ALT-R+.2),(R2,0)]; vs=[(x,y,z) for y in(.8,PASSO) for x,z in pf2]; nicho=malha('nicho',vs,[(i,i+1,n+i+1,n+i) for i in range(n-1)],pd)
    piso=malha('piso',[(-R2,0,0),(R2,0,0),(R2,PASSO-.05,0),(-R2,PASSO-.05,0)],[(0,1,2,3)],ch); bz=solido('bronze',(.14,.08,.03),(.40,.25,.09),3,.35,.3,fog=fog)
    tj=torno('tigela',[(.02,-.26),(.10,-.2),(.24,.0),(.27,.05),(.22,.03),(.02,-.05)],bz,20); mc,_=mat_chama('chl'); _.outputs[0].default_value=15; fl=torno('fl',[(a*1.15,b*.62) for a,b in PCH],mc,14); fl.visible_shadow=False
    pecas=[(arco,[(0,0,0)]),(nicho,[(0,0,0)]),(piso,[(0,0,0)]),(tj,[(-R2+.38,2.5,2.9),(R2-.38,2.5,2.9)])]
    for o,pos in pecas:
        cols=bpy.data.collections.new(o.name); o.hide_render=True
        for i in arcos:
            for p in pos: c=o.copy(); bpy.context.scene.collection.objects.link(c); c.hide_render=False; c.location=(p[0],p[1]+i*PASSO,p[2])
    ch_=[]; fl.hide_render=True
    for i in arcos:
        for s in(-1,1): c=fl.copy(); bpy.context.scene.collection.objects.link(c); c.hide_render=False; c.location=(s*(R2-.38),2.5+i*PASSO,2.92); ch_.append((i,s,c))
    lz=[(k,s,luz('POINT',(0,0,0),0,QUENTE,.14)) for k in range(16) for s in(-1,1)]
    fo=bpy.data.fonts.load(f'{AQ}/fontes/Corm-3D.ttf'); mt=solido('ouro',(.50,.30,.10),(.95,.68,.28),5,.28,.2,fog=fog); mt.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8; mt.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.55,.18,1); mt.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.16; pool={}
    def num(i,txt=None,tam=1.75,z=None):
        if i in pool: return pool[i]
        c=bpy.data.curves.new('n','FONT'); c.body=txt or str(i); c.font=fo; c.size=tam; c.extrude=.05; c.bevel_depth=0 if txt=='ANO NOVO' else .012; c.align_x='CENTER'; c.materials.append(mt); o=liga(bpy.data.objects.new('n',c)); o.rotation_euler=(math.pi/2,0,0); o.location=(0,i*PASSO-.05,z or ALT+.32); pool[i]=o; return o
    def anda(cy,t,acende=None):
        i0=math.floor(cy/PASSO)-1
        for k,s,o in lz: i=i0+k; f=1 if acende is None else acende(i); o.location=(s*(R2-.62),i*PASSO+2.5,3.32); o.data.energy=(165*f*(1+.10*math.sin(t*9.3+i*2.1+s)+.06*math.sin(t*15.7+i))) if i in arcos_ or i==-1 else 0
        for i,s,o in ch_: o.scale=(1,1,1+.12*math.sin(t*11+i*1.7+s)); o.hide_render=(acende is not None and acende(i)<.05)
    arcos_=set(arcos); return anda,num,v,R2
def _teclas(cam,poses,S,t,des=True):   # desfoque de movimento: pose em t-1/30, t, t+1/30
    cam.animation_data_clear(); S.frame_set(1)
    for f,dt in((0,-1/30),(1,0),(2,1/30)):
        poses(t+dt); cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f)
    act=cam.animation_data.action
    for cu in (act.fcurves if hasattr(act,'fcurves') else [c for ly in act.layers for st in ly.strips for cb in st.channelbags for c in cb.fcurves]):
        for kp in cu.keyframe_points: kp.interpolation='LINEAR'
    S.frame_set(1); S.render.use_motion_blur=des; S.render.motion_blur_shutter=.55
def voo(S):   # dispara do dia 1 e para na porta do 445
    N=445; ex=[1,2,3,4,5,6,7,8]; perto=list(range(0,40)); fim=list(range(N-46,N+1)); anda,num,v,R2=_corredor(S,perto+fim); cam=camera(24 if not v else 26)
    T0,T1=234.37,238.83; Y1=N*PASSO-(8.6 if not v else 12.5); Y0=-10.5
    # atalho: entre os dois trechos o corredor e o mesmo; a camera salta no pico da velocidade
    def y(t):
        k=min(1,max(0,(t-T0)/3.45)); return k
    for i in list(range(1,34))+list(range(N-44,N)): num(i)
    num(N,'445',4.6,3.1); bpy.data.objects['parede_fim'] if 'parede_fim' in bpy.data.objects else None
    pd=bpy.data.materials['pedra']; caixa('parede_fim',-R2,R2,N*PASSO+.02,N*PASSO+.4,0,ALT+1.5,pd); lf=[luz('POINT',(s*1.9,N*PASSO-1.5,.5),260,QUENTE,.25) for s in(-1,1)]; g=luz('AREA',(0,N*PASSO-3.4,ALT-.8),240,(1,.72,.42),1.2,alvo=(0,N*PASSO,4.2))
    caixa('fundo_perto',-R2,R2,40*PASSO,40*PASSO+.1,0,ALT+1.5,emite('preto',(0,0,0),0))
    MEIO=1.62; A=30*PASSO; B=(N-40)*PASSO
    def pos(t):
        u=t-T0
        if u<MEIO: k=max(0,u/MEIO); return Y0+1.2*u+(A-Y0)*k**2.7
        k=min(1,(u-MEIO)/(3.55-MEIO)); return Y1-(Y1-B)*(1-k)**3.1+.10*max(0,u-3.0)
    def cc(t):
        y_=pos(t); u=t-T0; h=2.9; mira(cam,(.25*math.sin(u*1.3)*(1-suave(2.4,3.5,u)),y_,h+.05*math.sin(u*7)*(1-suave(2.6,3.4,u))),(0,y_+20,h+(2.3-1.05*suave(1.2,2.4,u) if not v else 1.6-.6*suave(1.2,2.4,u))+.3*suave(2.4,3.5,u)))
    def pose(t): _teclas(cam,cc,S,t); anda(pos(t),t)
    return pose
def _brilho():   # vao da porta: claro embaixo no meio, ambar nas bordas
    N=NT('luzporta'); g=N.n('TexCoord'); s=N.n('SeparateXYZ'); N.l(g.outputs['Object'],s.inputs[0]); dx=N.mat('MULTIPLY',s.outputs[0],.62); dz=N.mat('MULTIPLY',N.mat('SUBTRACT',s.outputs[2],1.5),.27); r=N.mat('SQRT',N.mat('ADD',N.mat('MULTIPLY',dx,dx),N.mat('MULTIPLY',dz,dz)))
    e=N.n('Emission'); N.l(N.rampa(r,[(0,(1,.86,.62)),(.55,(1,.62,.28)),(1,(.75,.28,.07))]),e.inputs[0]); N.l(N.rampa(r,[(0,(1,)*3),(1,(.22,)*3)]),e.inputs[1]); m=N.mat('MULTIPLY',e.inputs[1].links[0].from_socket,6); N.l(m,e.inputs[1]); N.l(e.outputs[0],N.o.inputs[0]); return N.m
def porta(S):   # anda e a porta do ano novo foge: novos arcos se acendem no caminho
    anda,num,v,R2=_corredor(S,list(range(0,75)),fog=(.0125,(.004,.006,.012))); cam=camera(30); 
    for i in range(1,45): num(i,str(353+i))
    lum=_brilho(); arc=[(-1.5,3.3)]+[(-1.5*math.cos(math.pi*k/16),3.3+1.5*math.sin(math.pi*k/16)) for k in range(1,16)]+[(1.5,3.3)]; dr=malha('porta',[(-1.5,0,0)]+[(x,0,z) for x,z in arc]+[(1.5,0,0)],[tuple(range(19))],lum); LP=luz('AREA',(0,0,2.4),0,(1,.80,.52),3); LP.rotation_euler=(-math.pi/2,0,0); LP.data.shape='RECTANGLE'; LP.data.size_y=4.6
    pd=bpy.data.materials['pedra']; fr=[(-R2,0)]+[(-R2,ALT+1.6),(R2,ALT+1.6),(R2,0),(1.5,0)]+[(x,z) for x,z in arc[::-1]]+[(-1.5,0)]; J=[malha('pf',[(x,0,z) for x,z in fr],[tuple(range(len(fr)))],pd)]; an=num(0,'ANO NOVO',.92,5.12); J.append(an); an.data.space_character=1.12
    T0,T1=238.83,245.6
    def pos(t): u=t-T0; return 1.6+1.55*u+.9*max(0,u-2.3)**1.6
    def pt(t): u=t-T0; return pos(t)+15+3.0*suave(.6,2.4,u)+118*suave(2.6,6.6,u)**1.25
    def cc(t): u=t-T0; y_=pos(t); mira(cam,(.10*math.sin(u*2.6),y_,2.75+.07*math.sin(u*5.2)),(0,y_+20,3.15 if not v else 3.5))
    def pose(t):
        u=t-T0; cam.data.lens=(33 if not v else 31)-(11 if not v else 7)*suave(2.4,5.8,u); _teclas(cam,cc,S,t); yp=round(pt(t)/PASSO*1000)/1000*PASSO; anda(pos(t),t,lambda i:suave(-3.0,-.4,(yp-i*PASSO-2.5)*1.0+0) if i*PASSO<yp else 0)
        dr.location.y=yp+.28; LP.location.y=yp-.1; LP.data.energy=520
        for j in J: j.location.y=yp-(.06 if j is an else 0)
        for o in S.objects:
            if o.name.split('.')[0] in('arco','nicho','piso','tigela') and o.location.y!=0 or o.name.startswith('n.'): o.hide_render=o.location.y>yp+PASSO*1.2
    return pose
