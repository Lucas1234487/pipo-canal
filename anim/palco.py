# Palco 3D das cenas animadas do longo (Blender 5.x, Cycles CPU): materiais, folhas, vela, chama, fumaça, cinza
import bpy,math,os,random
import numpy as np
from mathutils import Vector
from PIL import Image,ImageDraw,ImageFont,ImageFilter
AQ=os.path.dirname(os.path.abspath(__file__)); TX=os.environ.get('TEX','/tmp/lf_tex'); os.makedirs(TX,exist_ok=True)
FMT=dict(h=(1920,804),v=(1080,1920))
def suave(a,b,x): k=min(1,max(0,(x-a)/(b-a))); return k*k*(3-2*k)
def nova(fmt,am=48,esc=1.0,expo=0.0):
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'
    c.samples=am; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=2; c.transparent_max_bounces=12; c.sample_clamp_indirect=3; c.sample_clamp_direct=12; c.caustics_reflective=c.caustics_refractive=False
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='FAST'
    r.threads_mode='FIXED'; r.threads=int(os.environ.get('NUCLEOS','2')); r.use_persistent_data=True; r.dither_intensity=1.0
    S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=expo
    r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'; r.image_settings.compression=40
    W,H=FMT[fmt]; r.resolution_x,r.resolution_y=round(W*esc),round(H*esc)
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background')
    if not b: b=w.node_tree.nodes.new('ShaderNodeBackground'); o=w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(b.outputs[0],o.inputs[0])
    b.inputs[0].default_value=(.10,.17,.32,1); b.inputs[1].default_value=.02; S['fmt']=fmt; return S
def mundo(cor,f): b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*cor,1); b.inputs[1].default_value=f
def liga(o): bpy.context.scene.collection.objects.link(o); return o
def camera(lente=50,f=None):
    c=bpy.data.cameras.new('c'); c.lens=lente; c.sensor_width=36; c.sensor_fit='HORIZONTAL' if bpy.context.scene['fmt']=='h' else 'VERTICAL'; c.sensor_height=36; c.clip_end=2000; c.clip_start=.02
    if f: c.dof.use_dof=True; c.dof.aperture_fstop=f; c.dof.aperture_blades=7
    o=liga(bpy.data.objects.new('c',c)); bpy.context.scene.camera=o; return o
def mira(o,pos,alvo,rol=0,foco=None):
    o.location=pos; d=Vector(alvo)-Vector(pos); q=d.to_track_quat('-Z','Y'); e=q.to_euler(); o.rotation_euler=e
    if rol: o.rotation_euler.rotate_axis('Z',rol)
    if foco is not None: o.data.dof.focus_distance=foco
def luz(tipo,pos,en,cor,raio=.2,alvo=None,**k):
    d=bpy.data.lights.new('l',tipo); d.energy=en; d.color=cor
    if tipo=='SUN': d.angle=raio
    elif tipo=='AREA': d.size=raio
    else: d.shadow_soft_size=raio
    for a,b in k.items(): setattr(d,a,b)
    o=liga(bpy.data.objects.new('l',d)); o.location=pos
    if alvo is not None: o.rotation_euler=(Vector(alvo)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    return o
# ---- materiais
class NT:
    def __init__(s,nome): s.m=bpy.data.materials.new(nome); s.m.use_nodes=True; s.t=s.m.node_tree; s.t.nodes.clear(); s.o=s.n('OutputMaterial')
    def n(s,k,**p):
        x=s.t.nodes.new('ShaderNode'+k)
        for a,b in p.items():
            if a.startswith('i_'): x.inputs[a[2:].replace('_',' ')].default_value=b
            else: setattr(x,a,b)
        return x
    def l(s,a,b): s.t.links.new(a,b)
    def mat(s,op,a,b=None,c=None,clamp=False):
        x=s.n('Math',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if hasattr(v,'links') or hasattr(v,'node'): s.l(v,x.inputs[i])
            else: x.inputs[i].default_value=v
        return x.outputs[0]
    def rampa(s,f,pts,interp='LINEAR'):
        x=s.n('ValToRGB'); r=x.color_ramp; r.interpolation=interp
        while len(r.elements)<len(pts): r.elements.new(.5)
        for e,(p,c) in zip(r.elements,pts): e.position=p; e.color=(*c,1) if len(c)==3 else c
        s.l(f,x.inputs[0]); return x.outputs[0]
    def ruido(s,esc,det=4,vec=None,dim='3D',rug=.55):
        x=s.n('TexNoise',noise_dimensions=dim); x.inputs['Scale'].default_value=esc; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=rug
        if vec: s.l(vec,x.inputs['Vector'])
        return x.outputs[0]
def nevoa(N,sai,dens,cor):   # some no escuro com a distancia (barato, sem volume)
    cd=N.n('CameraData'); f=N.mat('SUBTRACT',1,N.mat('EXPONENT',N.mat('MULTIPLY',cd.outputs['View Distance'],-dens)),clamp=True)
    lp=N.n('LightPath'); f=N.mat('MULTIPLY',f,lp.outputs['Is Camera Ray']); e=N.n('Emission'); e.inputs[0].default_value=(*cor,1); mx=N.n('MixShader'); N.l(f,mx.inputs[0]); N.l(sai,mx.inputs[1]); N.l(e.outputs[0],mx.inputs[2]); return mx.outputs[0]
def solido(nome,c0,c1,esc=3,rug=.85,relevo=.3,esc2=None,fog=None,estica=None,grade=None):
    N=NT(nome); g=N.n('TexCoord'); v=g.outputs['Object']
    if grade: g=N.n('NewGeometry'); v=g.outputs['Position']
    if estica: mp=N.n('Mapping'); mp.inputs['Scale'].default_value=estica; N.l(v,mp.inputs[0]); v=mp.outputs[0]
    a=N.ruido(esc,8,v,rug=.62); b=N.ruido(esc2 or esc*7,6,v,rug=.7); mm=N.mat('ADD',N.mat('MULTIPLY',a,.65),N.mat('MULTIPLY',b,.35)); col=N.rampa(mm,[(.34,c0),(.66,c1)])
    p=N.n('BsdfPrincipled'); N.l(col,p.inputs['Base Color']); p.inputs['Roughness'].default_value=rug; p.inputs['Specular IOR Level'].default_value=.25
    bp=N.n('Bump'); bp.inputs['Strength'].default_value=relevo; bp.inputs['Distance'].default_value=.12; N.l(mm,bp.inputs['Height']); N.l(bp.outputs[0],p.inputs['Normal'])
    s=p.outputs[0]
    if fog: s=nevoa(N,s,*fog)
    N.l(s,N.o.inputs[0]); return N.m
def _fft(n,a,sem,ax=1.,ay=1.,corte=0):
    rg=np.random.default_rng(sem); F=np.fft.rfft2(rg.normal(0,1,(n,n)).astype(np.float32)); fy=np.fft.fftfreq(n)[:,None]*n*ay; fx=np.fft.rfftfreq(n)[None]*n*ax; r=np.sqrt(fx*fx+fy*fy); r[0,0]=1; g=r**-a; g[r<corte]=0; x=np.fft.irfft2(F*g,s=(n,n)); return ((x-x.mean())/x.std()).astype(np.float32)
def _salva(nome,c,h):
    Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(f'{TX}/{nome}_c.png'); h=(h-h.min())/(h.max()-h.min()); Image.fromarray((h*65535).astype(np.uint16)).save(f'{TX}/{nome}_h.png')
def assa(nome):   # cor (sRGB) e relevo, repetiveis, feitos uma vez
    if os.path.exists(f'{TX}/{nome}_h.png'): return
    n=2048; yy,xx=np.mgrid[0:n,0:n].astype(np.float32)/n; fino=_fft(n,1.1,1,corte=30); med=_fft(n,1.6,2,corte=3); poro=np.clip(_fft(n,.8,3,corte=60)-1.6,0,3)
    if nome=='tabuas':
        nb=4; b=np.floor(xx*nb).astype(int); u=xx*nb-b; veio=np.zeros((n,n),np.float32); rg=np.random.default_rng(8)
        lin=_fft(n,1.25,5,ax=.55,ay=9.,corte=6); on=_fft(n,1.9,6,ax=1.2,ay=3.5,corte=1.5)
        for k in range(nb): m=b==k; veio[m]=(np.roll(lin,(rg.integers(n),rg.integers(n)),(0,1))+.7*np.sin(np.roll(on,rg.integers(n),0)*5.5+u*9))[m]
        d=np.minimum(u,1-u)*n/nb; fr=np.clip(d/5,0,1); bis=np.clip(d/22,0,1); tom=np.array([.92,.78,1.06,.86],np.float32)[b]; t=np.clip(.52+.13*veio+.05*fino,0,1)*tom; c=(np.array([.16,.095,.055],np.float32)+t[:,:,None]*np.array([.40,.27,.175],np.float32))*(.12+.88*fr[:,:,None]); h=.35*veio+.12*fino+5*bis+4*fr
    elif nome=='pedra':   # 8x8 unidades, fiadas de 1
        nf=8; f=np.floor(yy*nf).astype(int); des=np.where(f%2,.25,0)+np.array([0,.03,.08,-.04,.05,0,.1,-.06],np.float32)[f]*.5; X=(xx+des)%1*4; bx=np.floor(X).astype(int); u=X-bx; w=yy*nf-f; ond=.006*med
        d=np.minimum(np.minimum(u,1-u)*2,np.minimum(w,1-w))+ond*2.2; rg=np.random.default_rng(9); tom=rg.uniform(.74,1.08,(nf,4)).astype(np.float32)[f,bx]; inc=rg.uniform(-1,1,(nf,4,2)).astype(np.float32); arr=np.clip((d-.018)/.075,0,1); arr=arr*arr*(3-2*arr)
        t=np.clip(.55+.13*med+.09*fino-.22*poro,0,1)*tom; c=(np.array([.14,.125,.105],np.float32)+t[:,:,None]*np.array([.50,.44,.36],np.float32))*(.35+.65*arr[:,:,None]); h=6*arr+.55*med+.42*fino-1.3*poro+1.1*(inc[f,bx,0]*(u-.5)+inc[f,bx,1]*(w-.5))
    else:
        t=np.clip(.5+.13*med+.09*fino-.2*poro,0,1); c=np.array([.15,.13,.11],np.float32)+t[:,:,None]*np.array([.42,.36,.29],np.float32); h=.8*med+.4*fino-poro
    _salva(nome,c,h)
def assado(nome,tex,tam,rug=.85,relevo=.6,dist=.10,mult=(1,1,1),fog=None,mundo_=True,ior=.3):
    assa(tex); N=NT(nome); v=(N.n('NewGeometry').outputs['Position'] if mundo_ else N.n('TexCoord').outputs['Object']); mp=N.n('Mapping'); mp.inputs['Scale'].default_value=(1/tam,)*3; N.l(v,mp.inputs[0]); T=[]
    for s in('c','h'):
        t=N.n('TexImage'); t.image=bpy.data.images.load(f'{TX}/{tex}_{s}.png',check_existing=True); t.projection='BOX'; t.projection_blend=.15; N.l(mp.outputs[0],t.inputs[0]); T.append(t)
    T[1].image.colorspace_settings.name='Non-Color'; mc=N.n('Mix',data_type='RGBA',blend_type='MULTIPLY'); mc.inputs[0].default_value=1; N.l(T[0].outputs[0],mc.inputs[6]); mc.inputs[7].default_value=(*mult,1)
    p=N.n('BsdfPrincipled'); N.l(mc.outputs[2],p.inputs['Base Color']); p.inputs['Roughness'].default_value=rug; p.inputs['Specular IOR Level'].default_value=ior; bp=N.n('Bump'); bp.inputs['Strength'].default_value=relevo; bp.inputs['Distance'].default_value=dist; N.l(T[1].outputs[0],bp.inputs['Height']); N.l(bp.outputs[0],p.inputs['Normal']); s=p.outputs[0]
    if fog: s=nevoa(N,s,*fog)
    N.l(s,N.o.inputs[0]); return N.m
def emite(nome,cor,f,fog=None):
    N=NT(nome); e=N.n('Emission'); e.inputs[0].default_value=(*cor,1); e.inputs[1].default_value=f; s=e.outputs[0]
    if fog: s=nevoa(N,s,*fog)
    N.l(s,N.o.inputs[0]); return N.m
def malha(nome,vs,fs,m=None,uv=None,liso=False):
    me=bpy.data.meshes.new(nome); me.from_pydata([tuple(v) for v in vs],[],fs); me.update()
    if m: me.materials.append(m)
    if uv is not None:
        u=me.uv_layers.new(name='uv'); lv=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',lv); u.data.foreach_set('uv',np.asarray(uv,np.float32)[lv].ravel())
    if liso: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return liga(bpy.data.objects.new(nome,me))
def caixa(nome,x0,x1,y0,y1,z0,z1,m,chanfro=0):
    vs=[(x,y,z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; o=malha(nome,vs,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    if chanfro: b=o.modifiers.new('b','BEVEL'); b.width=chanfro; b.segments=2
    return o
def torno(nome,perfil,m,n=40,liso=True):   # perfil [(r,z)]
    vs=[(r*math.cos(2*math.pi*k/n),r*math.sin(2*math.pi*k/n),z) for r,z in perfil for k in range(n)]
    fs=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(perfil)-1) for k in range(n)]; return malha(nome,vs,fs,m,liso=liso)
# ---- folha de calendario
FW,FH=3.0,4.0
def fonte(n,s): return ImageFont.truetype(f'{AQ}/fontes/{n}.ttf',s)
def textura(dia,semana=None,mes='OUTUBRO',ano='1582'):
    p=f'{TX}/f_{dia}_{mes}_{bool(semana)}.png'
    if os.path.exists(p): return p
    W,H=1050,1400; rg=np.random.default_rng(dia+91); base=np.zeros((H,W),np.float32)
    for s,a in((160,.5),(50,.28),(14,.14),(3,.10),(1,.07)):
        q=Image.fromarray(rg.normal(0,1,(H//max(1,s//3)+3,W//max(1,s//3)+3)).astype(np.float32)).resize((W,H),Image.BICUBIC); q=np.asarray(q); base+=a*q/q.std()
    yy,xx=np.mgrid[0:H,0:W]; d=np.minimum(np.minimum(xx,W-xx),np.minimum(yy,H-yy))/120.; bor=np.exp(-d*1.2)
    k=np.clip(.94+.035*base-.30*bor,0,1)[:,:,None]; a=np.array([240,216,176],np.float32)*k; a-=bor[:,:,None]*np.array([6,26,34],np.float32)
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)); t=Image.new('L',(W,H),0); v=Image.new('L',(W,H),0); dt,dv=ImageDraw.Draw(t),ImageDraw.Draw(v)
    f=fonte('Corm-Bold',118); esp=16; w=sum(f.getlength(c)+esp for c in mes)-esp; x=W/2-w/2
    for c in mes: dv.text((x,235),c,font=f,fill=255,anchor='ls'); x+=f.getlength(c)+esp
    dv.line((150,290,W-150,290),fill=230,width=5); dv.line((150,304,W-150,304),fill=170,width=2)
    f=fonte('Corm-Bold',880 if dia<10 else 760); bb=f.getbbox(str(dia),anchor='ls',features=['lnum']); cy=745; dt.text((W/2-(bb[0]+bb[2])/2,cy-(bb[1]+bb[3])/2),str(dia),font=f,fill=255,anchor='ls',features=['lnum'])
    if semana: dt.text((W/2,1228),semana,font=fonte('Corm-Italic',122),fill=235,anchor='ms')
    dv.text((W/2,1330 if semana else 1250),ano,font=fonte('Corm-Bold',66),fill=200,anchor='ms',features=['lnum'])
    gasto=np.clip(.90+.16*np.asarray(Image.fromarray(rg.normal(0,1,(H//4,W//4)).astype(np.float32)).resize((W,H),Image.BICUBIC)),.45,1)
    r=np.asarray(im).astype(np.float32)
    for q,c in((t,(30,21,16)),(v,(138,28,20))):
        m=(np.asarray(q.filter(ImageFilter.GaussianBlur(.9))).astype(np.float32)/255*gasto*.93)[:,:,None]; r=r*(1-m)+np.array(c,np.float32)*m
    Image.fromarray(r.astype(np.uint8)).save(p); return p
def mat_folha(nome,img,queima=False,sem=0.):
    N=NT(nome); uv=N.n('UVMap'); t=N.n('TexImage'); t.image=bpy.data.images.load(img,check_existing=True); t.extension='EXTEND'; N.l(uv.outputs[0],t.inputs[0]); cor=t.outputs[0]
    d=N.n('BsdfDiffuse'); tr=N.n('BsdfTranslucent'); mx=N.n('MixShader'); mx.inputs[0].default_value=.22
    bp=N.n('Bump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.03; mp=N.n('Mapping'); mp.inputs['Scale'].default_value=(3,4,1); mp.inputs['Location'].default_value=(sem,sem*1.7,0); N.l(uv.outputs[0],mp.inputs[0]); N.l(N.ruido(2.2,7,mp.outputs[0]),bp.inputs['Height'])
    N.l(bp.outputs[0],d.inputs['Normal']); sai=mx.outputs[0]; val=None
    if queima:   # campo cresce do pe da folha pra cima; q sobe de -.3 a 1.5
        val=N.n('Value'); val.name='q'; val.outputs[0].default_value=-1; s=N.n('SeparateXYZ'); N.l(uv.outputs[0],s.inputs[0]); rg=random.Random(sem); cx=rg.uniform(.15,.85)
        dx=N.mat('MULTIPLY',N.mat('SUBTRACT',s.outputs[0],cx),.55); g=N.mat('ADD',s.outputs[1],N.mat('MULTIPLY',dx,dx)); 
        nn=N.mat('ADD',N.mat('MULTIPLY',N.mat('SUBTRACT',N.ruido(1.1,3,mp.outputs[0]),.5),.95),N.mat('MULTIPLY',N.mat('SUBTRACT',N.ruido(7,6,mp.outputs[0],rug=.7),.5),.22)); k=N.mat('SUBTRACT',N.mat('ADD',g,nn),val.outputs[0])  # k<0 ja queimou
        tom=N.rampa(N.mat('MULTIPLY',k,3.0),[(0,(.012,.010,.010)),(.16,(.03,.018,.012)),(.36,(.34,.19,.09)),(.8,(1,1,1))]); mc=N.n('Mix',data_type='RGBA',blend_type='MULTIPLY'); mc.inputs[0].default_value=1; N.l(cor,mc.inputs[6]); N.l(tom,mc.inputs[7]); cor=mc.outputs[2]
        bras=N.rampa(N.mat('MULTIPLY',k,18.0),[(0,(1,.62,.20)),(.22,(1,.20,.02)),(.55,(.40,.03,.0)),(1,(0,0,0))]); vv=N.ruido(12,3,mp.outputs[0]); em=N.n('Emission'); N.l(bras,em.inputs[0]); N.l(N.mat('MULTIPLY',N.mat('POWER',N.mat('MULTIPLY',vv,1.9),3),3.0),em.inputs[1])
        ad=N.n('AddShader'); N.l(sai,ad.inputs[0]); N.l(em.outputs[0],ad.inputs[1]); tp=N.n('BsdfTransparent'); m2=N.n('MixShader'); N.l(N.mat('LESS_THAN',k,0),m2.inputs[0]); N.l(ad.outputs[0],m2.inputs[1]); N.l(tp.outputs[0],m2.inputs[2]); sai=m2.outputs[0]
    N.l(cor,d.inputs[0]); N.l(cor,tr.inputs[0]); N.l(d.outputs[0],mx.inputs[1]); N.l(tr.outputs[0],mx.inputs[2]); N.l(sai,N.o.inputs[0]); return N.m,val
NU,NV=36,48
_u,_v=np.meshgrid(np.linspace(0,1,NU+1),np.linspace(0,1,NV+1)); GU=np.dstack([_u,_v]).reshape(-1,2)
GF=[(j*(NU+1)+i,j*(NU+1)+i+1,(j+1)*(NU+1)+i+1,(j+1)*(NU+1)+i) for j in range(NV) for i in range(NU)]
class Folha:   # origem no prego (alto, centro); plano xz virado pra -y
    def __init__(s,dia,semana=None,queima=False,**k):
        s.dia=dia; rg=np.random.default_rng(dia*7+1); s.f=np.random.default_rng(dia*7+1 if dia!=3 else 29).uniform(0,6.28,6); s.mt,s.val=mat_folha(f'folha{dia}',textura(dia,semana,**k),queima,dia*3.7)
        s.o=malha(f'folha{dia}',np.zeros((len(GU),3)),GF,s.mt,uv=GU,liso=True); s.dente=rg.normal(0,.012,(len(GU),2)); b=(GU[:,0]%1==0)|(GU[:,1]%1==0); s.dente[~b]=0; s.parada(0)
    def base(s,t=0,vento=1.0):
        u,v=GU[:,0],GU[:,1]; x=(u-.5)*FW+s.dente[:,0]; z=(v-1)*FH+s.dente[:,1]; h=1-v; f=s.f
        y=-.05-.10*h**1.5*(1+.5*np.sin(f[0]+u*3))-.16*np.abs(u-.5)**2*4*h*(.7+.3*np.sin(f[1])) -.05*np.sin(u*5+f[2])*h
        y=y-vento*h**2*(.07*np.sin(t*1.7+f[3]+u*2)+.04*np.sin(t*3.1+f[4]-v*4)+.05); return np.dstack([x,y,z])[0]
    def poe(s,P): s.o.data.vertices.foreach_set('co',np.asarray(P,np.float32).ravel()); s.o.data.update()
    def parada(s,t,vento=1.0,q=None):
        P=s.base(t,vento)
        if q is not None: s.val.outputs[0].default_value=q; k=GU[:,1]-q; e=np.exp(-np.clip(k,0,9)*5)*np.clip((q+.3)*2,0,1); P[:,1]-=.55*e; P[:,2]+=.12*e
        s.poe(P)
    def arranca(s,t,tau,lado=-1):   # tau 0..1: enrola do canto, solta e voa pra perto da camera
        P=s.base(t); u,v=GU[:,0],GU[:,1]; a=suave(0,.55,tau); w=(1-v)*.8+(u if lado<0 else 1-u)*.45; ini=1.25*(1-a)-.05; d=np.clip(w-ini,0,None)*FH; R=.75-.25*a; th=d/R
        nx,nz=(.45*-lado*-1,.89); ex=-lado*.0; 
        P[:,1]-=R*(1-np.cos(th)); q=d-R*np.sin(th); P[:,2]+=q*.89; P[:,0]+=q*.45*lado
        b=max(0,(tau-.38)/.62)
        if b>0:
            c=np.array([0,-.6,-1.8]); Q=P-c; ax,az=-1.5*b*b-.7*b,1.3*lado*b; ca,sa=math.cos(ax),math.sin(ax); Q=Q@np.array([[1,0,0],[0,ca,sa],[0,-sa,ca]]); ca,sa=math.cos(az),math.sin(az); Q=Q@np.array([[ca,sa,0],[-sa,ca,0],[0,0,1]])
            P=Q+c+np.array([lado*(2.2*b+4.6*b*b),-(5.5*b+3*b*b),1.3*math.sin(b*2.6)-3.0*b*b])
        s.poe(P)
def prego(pos,m,r=.075):
    o=torno('prego',[(0.001,-.30),(.03,-.30),(.03,-.02),(r,.0),(r*.95,.04),(r*.5,.065),(.001,.07)],m,16); o.rotation_euler=(math.pi/2,0,0); o.location=pos; return o
# ---- vela
def cera(nome,cor,z0,z1,brilho=1.6):
    N=NT(nome); g=N.n('TexCoord'); s=N.n('SeparateXYZ'); N.l(g.outputs['Object'],s.inputs[0]); k=N.mat('POWER',N.mat('DIVIDE',N.mat('SUBTRACT',s.outputs[2],z0),z1-z0,clamp=True),2.6)
    p=N.n('BsdfPrincipled'); p.inputs['Base Color'].default_value=(*cor,1); p.inputs['Roughness'].default_value=.42; p.inputs['Subsurface Weight'].default_value=.25; p.inputs['Subsurface Radius'].default_value=(.4,.16,.06); p.inputs['Subsurface Scale'].default_value=.4
    bp=N.n('Bump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.05; N.l(N.ruido(2.5,4,g.outputs['Object']),bp.inputs['Height']); N.l(bp.outputs[0],p.inputs['Normal'])
    p.inputs['Emission Color'].default_value=(1,.36,.07,1); v=N.n('Value'); v.name='brilho'; v.outputs[0].default_value=brilho; N.l(N.mat('MULTIPLY',k,v.outputs[0]),p.inputs['Emission Strength']); N.l(p.outputs[0],N.o.inputs[0]); return N.m,v
def mat_chama(nome):
    N=NT(nome); g=N.n('TexCoord'); s=N.n('SeparateXYZ'); N.l(g.outputs['Generated'],s.inputs[0]); lw=N.n('LayerWeight'); lw.inputs[0].default_value=.5; fc=N.mat('SUBTRACT',1,lw.outputs['Facing'])
    cor=N.rampa(s.outputs[2],[(0,(.05,.12,1)),(.08,(.25,.16,.35)),(.17,(1,.42,.10)),(.6,(1,.62,.24)),(1,(1,.36,.06))]); f=N.rampa(s.outputs[2],[(0,(.10,)*3),(.18,(.22,)*3),(.42,(1,)*3),(.75,(.8,)*3),(1,(.25,)*3)])
    e=N.n('Emission'); N.l(cor,e.inputs[0]); v=N.n('Value'); v.name='forca'; v.outputs[0].default_value=22; N.l(N.mat('MULTIPLY',f,v.outputs[0]),e.inputs[1]); t=N.n('BsdfTransparent'); mx=N.n('MixShader'); N.l(N.mat('POWER',fc,1.5,clamp=True),mx.inputs[0]); N.l(t.outputs[0],mx.inputs[1]); N.l(e.outputs[0],mx.inputs[2]); N.l(mx.outputs[0],N.o.inputs[0]); return N.m,v
PCH=[(0,0),(.065,.03),(.105,.10),(.125,.20),(.122,.32),(.100,.48),(.068,.66),(.036,.83),(.014,.94),(.002,1.0)]
class Vela:
    def __init__(s,x,y,z,alt=2.4,r=.36,cor=(.80,.62,.36),pratinho=True,en=330,ch=1.0):
        rg=random.Random(4); s.top=Vector((x,y,z+alt)); s.en=en; s.ch=ch; m,s.br=cera('cera',cor,alt*.25,alt)
        n=48; pf=[(1.03,0),(1.0,.1),(1.0,alt-.18),(1.04,alt-.07),(1.0,alt),(.86,alt-.02),(.6,alt-.13),(.2,alt-.16),(.002,alt-.16)]; vs=[]
        lobos=[(rg.uniform(0,6.28),rg.uniform(.3,.9)*alt,rg.uniform(.10,.17)) for _ in range(7)]
        zz=[p for p in pf[:2]]+[(1.0,.1+(alt-.28)*k/22) for k in range(1,22)]+pf[2:]
        for rr,h in zz:
            for k in range(n):
                a=2*math.pi*k/n; q=rr*r*(1+.02*math.sin(3*a+h*2))
                if rr>.95:
                    for la,lc,lw in lobos:
                        da=(a-la+math.pi)%(2*math.pi)-math.pi; ex=.055*math.exp(-(da/lw)**2)
                        q+=ex*(1/(1+math.exp((alt-lc-h)*14)))+(.035*math.exp(-(da/lw/1.1)**2-((h-(alt-lc))/.09)**2))
                vs.append((q*math.cos(a),q*math.sin(a),h+(.03*math.sin(2*a+1) if h>alt-.1 else 0)))
        L=len(zz); fs=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(L-1) for k in range(n)]; o=malha('vela',vs,fs,m,liso=True); o.location=(x,y,z); s.corpo=o
        s.pv=torno('pavio',[(.022,-.18),(.022,.10),(.018,.17),(.001,.18)],solido('pavio',(.01,.008,.007),(.03,.02,.015),20),10); s.pv.location=s.top
        s.mb=emite('brasa_pavio',(1,.2,.03),0); s.pb=torno('ponta',[(.02,.15),(.022,.17),(.001,.19)],s.mb,8); s.pb.location=s.top
        if pratinho: p=torno('prato',[(.02,0),(.75,0),(.95,.10),(1.0,.16),(.94,.15),(.72,.05),(.02,.05)],solido('latao',(.16,.09,.03),(.42,.27,.10),4,rug=.38),48); p.location=(x,y,z-.05)
        mc,s.vf=mat_chama('chama'); s.fl=torno('chama',[(a*1.05,b) for a,b in PCH],mc,24); s.P0=np.array([v.co[:] for v in s.fl.data.vertices]); s.fl.location=s.top+Vector((0,0,.03)); s.fl.visible_shadow=False
        s.lz=luz('POINT',s.top+Vector((0,-.05,.55)),en,(1,.63,.32),.16); s.pose(0)
    def pose(s,t,vivo=1.0,sopro=0.0):   # vivo 0..1 tamanho; sopro inclina
        tr=.5*math.sin(t*9.1)+.3*math.sin(t*14.7+1)+.2*math.sin(t*23.3+2); len_=math.sin(t*2.3)*.6+math.sin(t*3.7+1)*.4; h=s.ch*(1.02+.05*tr+.05*len_)*max(.02,vivo); P=s.P0.copy(); k=P[:,2]
        P[:,0]=P[:,0]*s.ch*(1-.05*tr)*max(.05,vivo)**.6+k**2*(.05*len_+.03*math.sin(t*7+0))+sopro*k**1.4*.75; P[:,1]=P[:,1]*s.ch*max(.05,vivo)**.6; P[:,2]=k*h*(1-.45*abs(sopro)); s.fl.data.vertices.foreach_set('co',P.astype(np.float32).ravel()); s.fl.data.update()
        s.fl.hide_render=vivo<=.02; s.lz.data.energy=s.en*vivo*(1+.09*tr+.06*len_); s.lz.location=s.top+Vector((.04*len_+sopro*.35,-.05,.5*max(.3,vivo))); s.br.outputs[0].default_value=1.7*vivo*(1+.08*tr)
    def brasa(s,f): s.mb.node_tree.nodes['Emission'].inputs[1].default_value=f
# ---- cinza e fagulhas
class Cinza:
    def __init__(s,n,sem=3):
        rg=np.random.default_rng(sem); s.rg=rg; s.n=n; mc=solido('cinza',(.012,.011,.011),(.09,.08,.075),6); mf=emite('fagulha',(1,.30,.05),26); s.obs=[]
        for i in range(n):
            fg=i%3==0; k=5 if not fg else 4; a=np.sort(rg.uniform(0,6.28,k)); r=(rg.uniform(.03,.11,k) if not fg else np.full(k,rg.uniform(.010,.022))); vs=[(q*math.cos(b),rg.uniform(-.02,.02),q*math.sin(b)) for q,b in zip(r,a)]
            s.obs.append(malha('c',vs,[tuple(range(k))],mf if fg else mc))
        s.p=rg.uniform(0,1,(n,8))
    def pose(s,t,fonte,vida=2.6,sobe=1.0):   # fonte(i,nasc)->(x,y,z) ou None
        for i,o in enumerate(s.obs):
            p=s.p[i]; per=vida*(.7+.7*p[0]); c=(t+p[1]*per)/per; k=math.floor(c); a=c-k; nasc=t-a*per; q=np.modf(p*[1,1,7.3,9.1,5.7,3.3,1,1]*(k+2.37))[0]; f=fonte(i,nasc,q); fg=i%3==0
            if f is None: o.hide_render=True; continue
            if len(f)>3: sobe_=f[3]
            else: sobe_=1
            o.hide_render=False; T=a*per; up=(1.5 if fg else .55)*sobe*(1+q[5]); w=1.2+2*q[4]
            o.location=(f[0]+.35*math.sin(T*w+q[2]*6)*T**.7+.25*T*(q[3]-.3),f[1]-.45*T*(.4+q[4])-.1,f[2]+up*T*sobe_-(.0 if fg else .45*max(0,T-.9)**2)); o.rotation_euler=(T*3*q[2]+q[3]*6,T*2.2*q[4],T*4*q[5]); e=(1-a)**.4*min(1,a*12)*(.25+.75*abs(math.sin(T*9+q[2]*9)) if fg else 1); o.scale=(e,)*3
