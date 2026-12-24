# Etapa 2: os planos que faltavam e a Pipo ao fundo, com a historia dela. Vence cenas.py onde repete o nome.
from cenas import *
import cenas as C1
from cenas import _mesa,_parede,_fogo,_cinza,_corredor,_teclas
from pipo3d import Pipa,passo,pisca
import pipo3d as P3
def ln(a,b,k): return a+(b-a)*k
def livros(x,z,y=-.55,n=4,sem=1,cam=None):
    rg=random.Random(sem); zz=z; cores=[(.16,.03,.03),(.04,.08,.06),(.14,.09,.04),(.05,.06,.12)]
    for k in range(n): h=rg.uniform(.16,.26); w=rg.uniform(.75,1.0); caixa(f'livro{k}',x-w/2+rg.uniform(-.06,.06),x+w/2,y-.35,y+.35,zz,zz+h,solido(f'capa{sem}{k}',tuple(c*.5 for c in cores[k%4]),cores[k%4],6,.6,.2),.03); zz+=h
    return zz
def prateleira(x0,x1,z): m=madeira(); caixa('prat',x0,x1,-1.05,.12,z-.12,z,m,.02); [caixa('mao',x-.06,x+.06,-.7,.12,z-.5,z-.12,m,.02) for x in(x0+.3,x1-.3)]
def _canto(v):   # onde a Pipo dorme no quarto do calendario
    if v: prateleira(-1.75,1.75,5.72); livros(-.05,5.72,-.45,4,2); p=Pipa((.98,-.5,5.72),1.45)
    else: prateleira(-3.75,-1.78,2.02); livros(-3.28,2.02,-.45,5,2); p=Pipa((-2.42,-.5,2.02),1.35)
    p.touca(); p.v=v; return p
def _dorme(p,t,sono=1.0,susto=0.0,**k):
    r=math.sin(t*1.9); d=dict(lid=.97-.75*susto,boca='o' if r>.55 and susto<.2 else 'reta',mao_l=(-120,215),mao_r=(120,215),fy=.55*sono,fx=-.35*sono,seda=0,sob_l=-.2+.6*susto,sob_r=.6*susto); d.update(k); p.pose(rot=-.17*sono+.012*r,sy=1+.018*r,**d)
def mesa4(S):
    ps=C1.mesa4(S); v=S['fmt']=='v'; p=_canto(v); luz('AREA',(-4.5,-5,8.5) if v else (-6,-5,6),130,FRIO,1.5,alvo=p.r.location)
    def pose(t):
        ps(t); s=math.exp(-((t-.95)/.30)**2); _dorme(p,t,1-.5*s,s,olhar=(-.4,.6)) if t<2.1 else _dorme(p,t,1+.35*math.exp(-((t-4.6)/.5)**2))
    return pose
def mesa15(S):
    ps=C1.mesa15(S); v=S['fmt']=='v'; p=_canto(v); f=luz('AREA',(-1,-7,7) if v else (-5,-7,5),0,(1,.80,.58),2.5,alvo=p.r.location)
    def pose(t):
        ps(t); u=t-11.63; f.data.energy=230*suave(0,2.2,u); a=suave(.75,1.15,u); lado=(1 if not v else -.2,-.35 if not v else -1.0)
        olha=suave(1.55,1.8,u)-suave(2.45,2.65,u)+suave(2.95,3.1,u); pul=math.exp(-((u-3.05)/.10)**2)
        if u<.75: _dorme(p,t); return
        es=math.exp(-((u-1.25)/.28)**2); p.pose(h=34*pul,rot=-.17*(1-a),sy=1+.07*es-.05*math.exp(-((u-2.98)/.05)**2),lid=.97-.80*a+.35*es,pisca=pisca(u,(1.62,1.86,2.5,2.62)),olhar=(lado[0]*olha,lado[1]*olha),fx=.9*olha*lado[0],fy=(.5 if v else .15)*olha,sob_l=.9*suave(2.95,3.05,u),sob_r=.35*olha+.6*suave(2.95,3.05,u),boca='o' if es>.4 or u>2.98 else 'torta',mao_l=ln_m((-120,215),(-150,40),es,(-140,170),u),mao_r=ln_m((120,215),(150,40),es,(96,62) if 1.9<u else (140,170),u),seda=0)
    return pose
def ln_m(a,b,es,fim,u): k=suave(1.3,1.9,u); q=(ln(a[0],fim[0],k),ln(a[1],fim[1],k)); return (ln(q[0],b[0],es),ln(q[1],b[1],es))
def vela(S):   # e ela quem sopra
    ps=C1.vela(S); v=S['fmt']=='v'; x=-1.06 if v else -1.42; p=Pipa((x,.75,2.72 if v else 2.84),1.45); p.touca(); livros(x,1.6,.55,5,5); luz('AREA',(x-2.2,-1.5,6),55,FRIO,.9,alvo=(x,.75,3.4))
    def pose(t):
        ps(t); T=t-9.86; enche=suave(-.55,-.30,T)*(1-suave(-.24,.02,T)); so=suave(-.28,-.18,T)*(1-suave(.12,.25,T)); fim=suave(.75,1.25,T)
        p.pose(sy=1+.05*enche-.03*so,rot=.10*so-.05*enche+.07*fim,fx=1.0-.5*fim,olhar=(.9*(1-fim),-.05),lid=.35-.15*enche+.62*fim,incha=.10*enche,boca='o' if so>.3 else ('aperta' if enche>.3 else 'reta'),rubor=.5*enche,mao_l=(-130,200),mao_r=(126,150),sob_l=.45,sob_r=.45,seda=0)
    return pose
# ---- a cidade que apaga
def cidade(S):
    v=S['fmt']=='v'; rg=random.Random(12); fog=(.0085,(.010,.017,.034)); pd=[solido(f'cal{k}',tuple(c*.45 for c in b),b,.8,.95,.35,5,fog=fog) for k,b in enumerate(((.26,.22,.17),(.21,.19,.17),(.29,.23,.16)))]; te=[solido(f'telha{k}',(.05,.022,.016),b,1.2,.9,.6,9,fog=fog,estica=(1,6,1)) for k,b in enumerate(((.15,.065,.04),(.12,.06,.045)))]; ch=solido('terra',(.015,.016,.014),(.05,.05,.04),.2,1,.4,fog=fog)
    alt=lambda x,y: 5.5*math.exp(-((y-62)/26)**2)*(1.0+.35*math.sin(x*.07+1))+11*suave(70,150,y)*(.7+.5*math.sin(x*.035+2)+.12*math.sin(x*.13))
    n=70; vs=[(ln(-130,130,i/n),ln(-12,230,j/n),0) for j in range(n+1) for i in range(n+1)]; vs=[(x,y,alt(x,y)-.05) for x,y,_ in vs]; malha('chao',vs,[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],ch,liso=True)
    W=[]
    def casa(x,y,w,d,h,rz,tm=0):
        z=alt(x,y)-.6; c,s=math.cos(rz),math.sin(rz); R=lambda a,b,q:(x+a*c-b*s,y+a*s+b*c,z+q); a,b=w/2,d/2; hh=h+w*.34; e=.22
        malha('casa',[R(-a,-b,0),R(a,-b,0),R(a,b,0),R(-a,b,0),R(-a,-b,h),R(a,-b,h),R(a,b,h),R(-a,b,h),R(0,-b,hh),R(0,b,hh)],[(0,1,5,8,4),(1,2,6,5),(2,3,7,9,6),(3,0,4,7)],pd[rg.randrange(3)]); k=(w/2+e)/(w/2)
        malha('telhado',[R(-a*k,-b-e,h-.34*e*1.5),R(0,-b-e,hh+.02),R(0,b+e,hh+.02),R(-a*k,b+e,h-.34*e*1.5),R(a*k,-b-e,h-.34*e*1.5),R(a*k,b+e,h-.34*e*1.5)],[(0,1,2,3),(1,4,5,2)],te[rg.randrange(2)])
        if rg.random()<.5: q=rg.uniform(-.3,.3)*w; o=caixa('chamine',-.22,.22,-.22,.22,0,1.1,pd[0]); o.location=R(q,0,hh-.5)
        for fz in range(max(1,int(h/1.9))):
            for wx in ((-.25,.25) if w>2.6 else (0,)):
                if rg.random()<.62: W.append((R(wx*w,-b-.02,1.35+fz*1.75),rz,rg))
    for lin in range(13):
        y=8+lin*5.6; x=-70+rg.uniform(0,4)
        while x<70:
            w=rg.uniform(2.5,4.4)
            if abs(x)<8+y*.95 and not (lin<2 and abs(x)<(3.2 if v else 6.5)): casa(x,y+rg.uniform(-1.2,1.2),w,rg.uniform(3,4.5),rg.uniform(2.2,5.2),rg.uniform(-.22,.22))
            x+=w+rg.uniform(.1,1.6)
    for x,y,r,h in((-9,47,1.5,13),(17,58,1.8,15)) if not v else ((-5,47,1.5,14),(9,60,1.8,15)):
        z=alt(x,y)-1; caixa('torre',x-r,x+r,y-r,y+r,z,z+h,pd[0]); o=torno('cupula',[(r*1.25,0),(r*1.2,.3),(r*.95,1.6),(r*.45,2.6),(.12,3.1),(.05,4.4),(.001,4.5)],te[0],8,False); o.location=(x,y,z+h); W.append(((x,y-r-.03,z+h-2),0,rg))
    jan=[]
    for i,((x,y,z),rz,_) in enumerate(W):
        N=NT(f'jan'); e=N.n('Emission'); e.inputs[0].default_value=(1,rg.uniform(.42,.60),rg.uniform(.13,.25),1); N.l(nevoa(N,e.outputs[0],.004,(.01,.017,.034)),N.o.inputs[0]); a=.27; o=malha('jan',[(-a,0,-.42),(a,0,-.42),(a,0,.42),(-a,0,.42)],[(0,1,2,3)],N.m); o.location=(x,y,z); o.rotation_euler=(0,0,rz); jan.append((e,ln(7.35,9.05,(y/85*.45+(x+50)/100*.55))+rg.uniform(-.35,.35),rg.uniform(5,10),rg.uniform(0,9)))
    mundo((.035,.065,.16),.35); luz('SUN',(-30,40,40),1.0,(.50,.66,1),.01,alvo=(0,20,0)); cam=camera(35)
    est=emite('estrela',(.8,.88,1),2.2); vs=[];fs=[]
    for k in range(420): a,b=rg.uniform(-.75,.75),rg.uniform(.10,.75)**1.2; d=Vector((math.sin(a),math.cos(a),b)).normalized()*900; s=rg.uniform(.35,1.0)**2*1.35; i=len(vs); vs+=[d+Vector((-s,0,0)),d+Vector((0,0,-s)),d+Vector((s,0,0)),d+Vector((0,0,s))]; fs.append((i,i+1,i+2,i+3))
    malha('ceu',vs,fs,est)
    # janela da frente: a Pipo boceja e e a ultima a apagar
    jx,jy,jz=(1.15,-1.0,8.15) if v else (3.05,-1.0,8.9); m=solido('parede_f',(.03,.026,.022),(.12,.10,.08),1.2,.95,.5,6); md=madeira(); w,h=1.0,1.35
    for a in((jx-w/2-6 if False else jx-w/2,)): pass
    x1=jx+9; [caixa('pf',*q,m) for q in((jx-w/2-.55,jx-w/2,jy-.5,jy+.9,0,jz+3.0),(jx+w/2,x1,jy-.5,jy,0,jz+3.0),(jx-w/2,jx+w/2,jy-.5,jy,0,jz-h/2),(jx-w/2,jx+w/2,jy-.5,jy,jz+h/2,jz+3.0))]; caixa('peit',jx-w/2-.12,jx+w/2+.12,jy-.68,jy,jz-h/2-.1,jz-h/2,md,.02)
    NI=NT('dentro'); ei=NI.n('Emission'); ei.inputs[0].default_value=(1,.50,.19,1); NI.l(ei.outputs[0],NI.o.inputs[0]); malha('dentro',[(jx-.9,jy+.7,jz-1.2),(jx+.9,jy+.7,jz-1.2),(jx+.9,jy+.7,jz+1.2),(jx-.9,jy+.7,jz+1.2)],[(0,1,2,3)],NI.m); li=luz('POINT',(jx-.6,jy-1.1,jz+.35),0,QUENTE,.2)
    p=Pipa((jx+.08,jy-.12,jz-h/2+.0),1.05); p.touca()
    def pose(t):
        for e,off,fr,ph in jan: e.inputs[1].default_value=5.5*(1-suave(off,off+.10,t))*(1+.12*math.sin(t*fr+ph))
        g=1-suave(9.12,9.2,t); ei.inputs[1].default_value=.75*g; li.data.energy=34*g+1.2; b=math.exp(-((t-7.6)/.55)**2)
        p.pose(sy=1+.05*b,lid=.45+.5*b+.3*suave(8.4,8.9,t),boca='o' if b>.35 else 'reta',mao_l=(-130,190),mao_r=(ln(130,60,b),ln(190,60,b)),fx=-.7+.3*b,olhar=(-.6,-.1),rot=.03*math.sin(t*1.5),seda=0)
        k=(t-6.13)/3.17
        if v: mira(cam,(-.3+.25*k,-9.6+.8*k,9.6),(.2,20,6.8+.4*k))
        else: mira(cam,(.2+.5*k,-9.0+.8*k,9.9),(.6,20,6.6))
    return pose
# ---- parede e vazio com a Pipo na escada
def _escada(v,z1):
    m=madeira(); x=1.87 if v else 0.0; b=Vector((x,-2.6,-14)); a=Vector((x,-.35,z1+1.0)); d=(a-b); R=[]
    for s in(-.45,.45): o=malha(*(('mont',)+tuple(P3.tubo([(x+s,b.y,b.z),(x+s,a.y,a.z)],.075,8))),m)
    for k in range(int(d.length/.62)): q=b+d*((k+.5)*.62/d.length); malha(*(('deg',)+tuple(P3.tubo([(x-.45,q.y,q.z),(x+.45,q.y,q.z)],.05,8))),m)
    return lambda z:(x,b.y+d.y*(z-b.z)/d.z-.22,z)
def parede(S):
    ps=C1.parede(S); v=S['fmt']=='v'; z0=-.75 if v else -1.35; e=_escada(v,z0+.9); p=Pipa(e(z0),1.9); f=luz('POINT',(e(z0)[0]-1.2,-5,z0+.8),70,(1,.45,.14),.4)
    cz=malha('flor',[(-.10,0,0),(.02,-.03,-.07),(.12,0,.01),(.03,.03,.09)],[(0,1,2,3)],solido('cinza2',(.05,.045,.04),(.30,.28,.26),6))
    def pose(t):
        ps(t); x,y,z=e(z0); q=t-19.55; so=max(0,math.sin((t-18.3)*5))*(18.3<t<19.4); cai=min(1,max(0,(t-18.7)/.85)); r=suave(0,.12,q); esp=math.exp(-((q-.75)/.10)**2)
        lad=math.sin(t*1.6); p.r.location=(x,y,z); p.r.rotation_euler=(0,0,.0)
        p.pose(sy=1+.05*so-.09*math.exp(-((q-.02)/.06)**2)+.08*esp,rot=.05*lad-.10*esp,fx=(.8*math.copysign(1,lad)*(t<18.3)-.8*(18.3<=t<19.5)),olhar=((.8*lad if t<18.3 else -.7)*(1-r),.7*r*(q<.8)),lid=.10+.5*so,pisca=1.0 if .68<q<.84 or abs(q)<.05 else pisca(t,(16.9,20.8)),boca='o' if so>.4 or t<17.6 and t>17.3 or esp>.4 else 'aperta',sob_l=.8,sob_r=.8,mao_l=(-140,60+20*math.sin(t*11)*(t<19.4)),mao_r=(140,60-20*math.sin(t*11)*(t<19.4)),seda=20*lad)
        cz.hide_render=t<18.7 or esp>.6 or q>.8; h=1.9*284*1.0/640; cz.location=(x+.28*math.sin(t*5)*(1-cai),y-.62,ln(z+4.2,z+1.02,cai)); cz.rotation_euler=(t*2*(1-cai),0,t*3*(1-cai))
    return pose
def vazio(S):
    ps=C1.vazio(S); v=S['fmt']=='v'; z0=-.75 if v else -1.35; e=_escada(v,z0+.9); p=Pipa(e(z0),1.9); f=luz('AREA',(e(z0)[0]-3,-8,z0+3),330,(1,.70,.45),1.2,alvo=e(z0))
    def pose(t):
        ps(t); u=t-26.57; o=suave(.25,.5,u)-2*suave(.95,1.2,u); d=suave(1.45,1.65,u); p.pose(rot=.05*d*math.sin(u*3),sy=1+.012*math.sin(u*4),fx=.9*o*(1-d),olhar=(.9*o*(1-d),.15),lid=.12,pisca=pisca(u,(.62,1.35)),sob_l=.7,sob_r=.7,boca='torta' if d>.5 else 'o',mao_l=(ln(-140,-168,d),ln(180,86,d)),mao_r=(ln(140,168,d),ln(180,86,d)),seda=10*math.sin(u*3))
    return pose
# ---- a porta foge e a Pipo corre atras
def porta(S):
    ps=C1.porta(S); v=S['fmt']=='v'; p=Pipa((0,0,0),1.75,math.pi*.93); p.festa(); T0=238.83; fr=luz('POINT',(0,0,0),0,QUENTE,.3)
    pos=lambda t:1.6+1.55*(t-T0)+.9*max(0,t-T0-2.3)**1.6
    def pose(t):
        ps(t); u=t-T0; corre=suave(2.45,2.8,u)*(1-suave(5.75,6.3,u)); d=13.4-3.2*suave(2.4,4.4,u)+.6*suave(4.4,6.5,u); x=(1.15 if v else 1.7)-.55*suave(2.5,3.6,u); y=pos(t)+d; p.r.location=(x,y,0); f=u*2.6; w=passo(f,corre) if corre>.03 else dict(h=0)
        pulo=abs(math.sin(u*5.2))*(1-suave(1.9,2.1,u))*38; h=w.pop('h')*1.5+pulo; susto=math.exp(-((u-2.4)/.12)**2); cansa=suave(6.0,6.4,u); p.r.rotation_euler=(-.20*corre,0,math.pi*(.93-.10*(1-corre)-.20*susto))
        k=dict(mao_l=(-150,60+40*math.sin(u*5.2)),mao_r=(150,60-40*math.sin(u*5.2)),seda=12*math.sin(u*5)); k.update(w)
        if corre>.03: k['mao_r']=(150,-10+30*math.sin(u*16))
        p.pose(h=h,sy=1-.05*max(0,1-pulo/12)*(u<2)+.05*susto-.05*cansa,**k); fr.location=(x-1.4,y-2.4,2.6); fr.data.energy=34
    return pose
# ---- calendario diz uma estacao, janela mostra outra
def janela(S):
    v=S['fmt']=='v'; pd=assado('pedra','pedra',8.4,.88,.8,.14,(.75,.72,.70)); md=madeira(); cx,cz=(0,-1.9) if v else (3.1,3.45); w,h=3.2,3.9; x0,x1,z0,z1=cx-w/2,cx+w/2,cz-h/2,cz+h/2
    for q in((-30,x0,0,1.1,-20,30),(x1,30,0,1.1,-20,30),(x0,x1,0,1.1,-20,z0),(x0,x1,0,1.1,z1,30)): caixa('p',*q,pd)
    caixa('peit',x0-.25,x1+.25,-.55,1.1,z0-.16,z0,md,.03); [caixa('cx',a,b,.5,.72,z0,z1,md,.02) for a,b in((x0,x0+.14),(x1-.14,x1),(cx-.06,cx+.06))]; caixa('cx',x0,x1,.5,.72,z1-.14,z1,md,.02); caixa('cx',x0,x1,.5,.72,cz+.55,cz+.67,md,.02)
    px,pz=(0,5.3) if v else (-2.3,5.05); f=Folha(1,None,mes='JANEIRO',ano='ano romano'); f.o.location=(px,-.05,pz); prego((px,-.12,pz-.12),ferro())
    # la fora: ceu de outono, morros e arvore perdendo as folhas
    N=NT('ceu'); g=N.n('NewGeometry'); s=N.n('SeparateXYZ'); N.l(g.outputs['Position'],s.inputs[0]); zz=N.mat('MULTIPLY',N.mat('SUBTRACT',s.outputs[2],cz-2),.075,clamp=True); e=N.n('Emission'); e.inputs[1].default_value=2.3; N.l(N.rampa(zz,[(0,(1,.50,.20)),(.35,(.95,.62,.36)),(1,(.40,.50,.62))]),e.inputs[0]); N.l(e.outputs[0],N.o.inputs[0]); malha('ceu',[(cx-60,45,cz-30),(cx+60,45,cz-30),(cx+60,45,cz+40),(cx-60,45,cz+40)],[(0,1,2,3)],N.m)
    for k,(y,c,a) in enumerate(((36,(.45,.20,.09),2.6),(24,(.26,.10,.035),1.2),(15,(.13,.05,.02),.1))): mm=emite(f'morro{k}',c,.75); xs=np.linspace(cx-45,cx+45,80); malha('morro',[(x,y,cz-22) for x in xs]+[(x,y,cz-1.9+a*.6+.9*math.sin(x*.23+k*2)+.35*math.sin(x*.7+k)) for x in xs],[(i,i+1,81+i,80+i) for i in range(79)],mm)
    rg=random.Random(3); tr=emite('galho',(.035,.018,.012),1); bx=cx+1.6
    def ramo(a,d,l,r,n):
        b=a+d*l; malha(*(('ramo',)+tuple(P3.tubo([tuple(a),tuple(a+d*l*.5+Vector((rg.uniform(-.1,.1),0,.05))),tuple(b)],r,6))),tr); pts.append(b)
        if n: [ramo(b,(d+Vector((rg.uniform(-.75,.75),rg.uniform(-.2,.2),rg.uniform(-.25,.5)))).normalized(),l*rg.uniform(.66,.85),r*.62,n-1) for _ in range(3)]
    pts=[]; ramo(Vector((bx,7,cz-4.5)),Vector((-.12,0,1)),3.0,.20,4)
    FO=[NT(f'folha_o{k}') for k in range(3)]
    for n_,c in zip(FO,((.95,.36,.05),(.80,.16,.03),(.98,.58,.12))): d=n_.n('BsdfDiffuse'); d.inputs[0].default_value=(*c,1); e=n_.n('Emission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=.55; a=n_.n('AddShader'); n_.l(d.outputs[0],a.inputs[0]); n_.l(e.outputs[0],a.inputs[1]); n_.l(a.outputs[0],n_.o.inputs[0])
    fv=[(0,0,-.5),(.22,.04,-.2),(.30,.06,.12),(0,0,.5),(-.30,.06,.12),(-.22,.04,-.2)]
    vs=[[],[],[]]
    for b in pts[4:]:
        for _ in range(4): k=rg.randrange(3); q=b+Vector((rg.uniform(-.4,.4),rg.uniform(-.4,.4),rg.uniform(-.35,.35))); a=rg.uniform(0,6.3); s_=rg.uniform(.22,.40); vs[k]+=[(q.x+s_*(x*math.cos(a)-z*math.sin(a)),q.y+y,q.z+s_*(x*math.sin(a)+z*math.cos(a))) for x,y,z in fv]
    for k in range(3): malha('copa',vs[k],[tuple(range(i,i+6)) for i in range(0,len(vs[k]),6)],FO[k].m)
    cai=[(malha('fc',[(x*.34,y,z*.34) for x,y,z in fv],[tuple(range(6))],FO[i%3].m),[rg.random() for _ in range(8)]) for i in range(46)]
    mundo(FRIO,.09); luz('AREA',(cx,.95,cz+.2),190,(1,.66,.36),2.8,alvo=(cx-.6,-6,cz-1.2)); luz('POINT',(px+(1.9 if v else -2.6),-3.4,pz-3.6),620,QUENTE,.3); luz('AREA',(cx-2.6,-5.5,cz+1.5),150,(1,.80,.62),1.6,alvo=(cx-.7,0,cz-1.3)); cam=camera(50,3.2); p=Pipa((cx-.72,-.18,z0),1.55,-.05); p.cachecol(); T0=215.5
    fl=malha('fl',[(x*.42,y,z*.42) for x,y,z in fv],[tuple(range(6))],FO[0].m)
    def pose(t):
        u=t-T0; f.parada(t,1); k=suave(.0,1,u/5.97); m=suave(3.2,4.5,u)
        for o,r in cai:
            per=3.2+2.5*r[0]; a=((u+9)/per+r[1])%1; dentro=r[2]>.72; y=ln(5.5,-1.6 if dentro else 2.0,a if dentro else r[3]); xx=cx+ln(3.2,-2.4,(a*.8+r[4]*.6)%1)+.5*math.sin(a*9+r[5]*6)
            if y<1.3: xx=max(x0+.3,min(x1-.3,xx))
            o.location=(xx,y,cz+ln(3.6,-2.6,a)+.25*math.sin(a*13+r[6]*6)); o.rotation_euler=(u*2.2*r[5]+r[6]*6,r[4]*6+math.sin(a*11)*.9,u*1.8*r[7])
            if y<1.2 and o.location.z<z0+.2: o.location.z=z0+.04; o.rotation_euler=(math.pi/2,0,r[4]*6); o.location.y=min(y,.4)
        c=min(1,max(0,(u-3.3)/1.25)); po=u-4.55; topo=z0+1.50; fl.hide_render=u<3.3; fl.location=(ln(cx+.7,cx-.72,suave(0,1,c))+.22*math.sin(c*10)*(1-c),ln(1.0,-.36,min(1,c*1.4)),ln(cz+1.7,topo,c)); fl.rotation_euler=(ln(0,1.25,c),.5*math.sin(c*9)*(1-c),.6)
        r=suave(0,.15,po); fr=1 if u<3 else 0; p.pose(rot=.012*math.sin(t*46)*fr,sy=1-.07*math.exp(-(po/.07)**2),fx=(-1.0 if not v else .1)*(1-suave(2.9,3.2,u))+.5*suave(2.9,3.2,u)*(1-r),fy=(-.0),olhar=(((-.9 if not v else .0),(-.4 if not v else -1)) if u<3 else (.8*(1-r),-.8)),lid=.15,pisca=pisca(u,(1.4,2.95,4.6,5.3)),sob_l=.8*suave(3,3.2,u),sob_r=.8*suave(3,3.2,u),boca='aperta' if u<3 else ('o' if po<.5 else 'torta'),mao_l=(-70,150) if u<3 else (-140,170),mao_r=(70,150) if u<3 else (140,170),seda=8*math.sin(t*2))
        if v: mira(cam,(.1,-15.2+.6*k,ln(3.6,-.4,m)),(0,0,ln(3.0,-1.3,m)),foco=15-.6*k)
        else: mira(cam,(ln(-1.2,2.0,m),-13.4+1.3*k,3.1),(ln(-.9,2.45,m),0,3.0),foco=13.2-1.3*k)
    return pose
# ---- o ano que segue o Sol: a sombra do obelisco gira e a Pipo muda junto com a sombra
def gnomon(S):
    v=S['fmt']=='v'; fog=(.0042,(.40,.215,.10)); N=NT('areia'); g=N.n('NewGeometry'); P=g.outputs['Position']; mp=N.n('Mapping'); mp.inputs['Scale'].default_value=(.9,3.2,1); mp.inputs['Rotation'].default_value=(0,0,.35); N.l(P,mp.inputs[0]); a=N.ruido(.55,3,mp.outputs[0]); b=N.ruido(9,5,P); p_=N.n('BsdfPrincipled'); N.l(N.rampa(N.ruido(.25,4,P),[(.3,(.38,.215,.105)),(.7,(.56,.345,.175))]),p_.inputs['Base Color']); p_.inputs['Roughness'].default_value=.95; p_.inputs['Specular IOR Level'].default_value=.1; bp=N.n('Bump'); bp.inputs['Strength'].default_value=.75; bp.inputs['Distance'].default_value=.22; N.l(N.mat('ADD',a,N.mat('MULTIPLY',b,.10)),bp.inputs['Height']); N.l(bp.outputs[0],p_.inputs['Normal']); N.l(nevoa(N,p_.outputs[0],*fog),N.o.inputs[0])
    duna=lambda x,y:4.0*suave(26,90,y)*(.6+.5*math.sin(x*.05+y*.03))+.0; n=60; vs=[(ln(-160,160,i/n),ln(-22,260,(j/n)**1.5)) for j in range(n+1) for i in range(n+1)]; malha('areia',[(x,y,duna(x,y)) for x,y in vs],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)],N.m,liso=True)
    pd=assado('pedra_ob','reb',7,.8,.55,.08,(1.25,.92,.66),fog=fog); H=11.5; a,b=.85,.58; o=malha('obelisco',[(x*a,y*a,0) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]+[(x*b,y*b,H) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]+[(0,0,H+1.1)],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8)],pd); bb=o.modifiers.new('b','BEVEL'); bb.width=.03
    [caixa('base',-q,q,-q,q,z,z+.32,pd,.05) for q,z in((1.7,0),(1.3,.32))]
    for k in range(13):   # pedras das horas em volta
        an=math.pi*(1.02+.96*k/12); q=caixa('hora',-.42,.42,-.2,.2,-.1,.30 if k%3 else .62,pd,.05); q.location=(9.2*math.cos(an),9.2*math.sin(an)*.92,0); q.rotation_euler=(0,0,an+math.pi/2)
    for x,y,h in((-46,150,30),(-14,185,38),(38,165,26)): r=h*.78; malha('piramide',[(x-r,y-r,0),(x+r,y-r,0),(x+r,y+r,0),(x-r,y+r,0),(x,y,h)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],pd)
    W=S.world.node_tree; b=W.nodes['Background']; tc=W.nodes.new('ShaderNodeTexCoord'); sx=W.nodes.new('ShaderNodeSeparateXYZ'); W.links.new(tc.outputs['Generated'],sx.inputs[0]); rp=W.nodes.new('ShaderNodeValToRGB'); el=rp.color_ramp.elements; el[0].position=0; el[0].color=(.95,.56,.27,1); el[1].position=.55; el[1].color=(.13,.22,.36,1); e2=el.new(.16); e2.color=(.78,.52,.34,1); W.links.new(sx.outputs[2],rp.inputs[0]); W.links.new(rp.outputs[0],b.inputs[0]); b.inputs[1].default_value=.30
    sol=luz('SUN',(0,0,30),5.2,(1,.78,.52),.012); cam=camera(28); T0=221.47; p=Pipa((0,0,0),1.75)
    ang=lambda u:math.pi*(1.10+.78*suave(-.6,8.4,u)); R_=6.3; 
    def pose(t):
        u=t-T0; A=ang(u); el_=math.radians(48+10*math.sin((u/7.93)*math.pi)); d=Vector((math.cos(A)*math.cos(el_),math.sin(A)*math.cos(el_)*.9,-math.sin(el_))); sol.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
        # ela anda aos pulinhos: para, percebe o sol na cara, corre pra sombra
        at=0; q=u; passos=(1.5,3.2,4.9,6.5); ap=0; mov=0
        for s_ in passos: k=suave(s_,s_+.55,u); ap+=k; mov=max(mov,1 if 0<u-s_<.55 else 0)
        tt=[-.0]+[s_+.75 for s_ in passos]; i=min(len(passos),int(ap)); f=ap-i; Aa=ln(ang(tt[i]),ang(tt[min(i+1,len(passos))]),f); q_=Vector((math.cos(Aa),math.sin(Aa)*.9,0)).normalized(); L=min(R_,.86*H/math.tan(math.radians(53))-.8); p.r.location=q_*L; w=passo(u*3.4,1) if mov else dict(h=0); calor=0 if mov else suave(.55,.95,((u-([0]+list(passos))[i])/1.7))
        p.r.rotation_euler=(0,0,.75 if mov else .0); k=dict(mao_l=(-140,175),mao_r=(140,175)); k.update({a_:b_ for a_,b_ in w.items() if a_!='h'}); 
        if calor>.3: k['mao_r']=(70,20)
        p.pose(h=w['h'],lid=.15+.55*calor,fx=0,olhar=(.5,-.6 if calor>.3 else .1),pisca=pisca(u,(.8,2.6,4.3)),boca='aperta' if calor>.3 else 'reta',sy=1-.10*(1-calor)*(not mov),sob_l=-.3*calor,sob_r=-.3*calor,**k)
        kk=u/7.93
        if v: mira(cam,(1.2-2.2*kk,-27+1.5*kk,8.6),(0,0,4.1))
        else: mira(cam,(3.4-6.4*kk,-23.5+1.2*kk,6.6),(.3-.5*kk,0,2.75))
    return pose
# ---- a divida: um dia de pedra cai atras do outro
def laje(S):
    v=S['fmt']=='v'; fog=(.030,(.005,.007,.013)); pd=assado('pedra','pedra',9.7,.85,.7,.12,(.80,.76,.72),fog=fog); ch=assado('chao','pedra',12.6,.42,.5,.07,(.40,.38,.38),fog=fog,ior=.5); malha('piso',[(-60,-30,0),(90,-30,0),(90,60,0),(-60,60,0)],[(0,1,2,3)],ch); fo=bpy.data.fonts.load(f'{AQ}/fontes/Corm-3D.ttf'); ou=solido('ouro',(.50,.30,.10),(.95,.68,.28),5,.28,.2,fog=fog); ou.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8; bs=ou.node_tree.nodes['Principled BSDF']; bs.inputs['Emission Color'].default_value=(1,.55,.18,1); bs.inputs['Emission Strength'].default_value=.12
    DX=2.75; T0=229.4; L=[]; cai=lambda i:.42+.37*(i-3)-.013*max(0,i-3)**1.5 if i>=3 else -9
    for i in range(-6,19):
        o=caixa('laje',-1.2,1.2,-.28,.28,0,3.7,pd,.06); c=bpy.data.curves.new('n','FONT'); c.body=str(353+i); c.font=fo; c.size=1.5; c.extrude=.04; c.bevel_depth=.008; c.align_x='CENTER'; c.materials.append(ou); n=liga(bpy.data.objects.new('n',c)); n.parent=o; n.rotation_euler=(math.pi/2,0,0); n.location=(0,-.30,1.55); L.append((i,o))
    PO=Cinza(120,6); PO2=[PO.obs[i] for i in range(120)]
    mundo(FRIO,.03); caixa('fundo',-60,90,6.5,7,0,30,pd); [luz('POINT',(x,5.4,3.6),330,QUENTE,.25) for x in range(-12,60,7)]; luz('AREA',(-4,4,14),1500,FRIO,5,alvo=(16,0,0)); tq=luz('POINT',(0,-6,5.5),900,QUENTE,.5); luz_f=luz('AREA',(0,-9,9),500,QUENTE,2.0,alvo=(0,0,0)); cam=camera(38,4); p=Pipa((0,-.9,0),1.35)
    def pose(t):
        u=t-T0; ult=3; tremor=0; frente=0
        for i,o in L:
            q=u-cai(i); alt_=11*max(0,1-((q+.30)/.30))**1.0 if q<0 else 0; o.location=(i*DX,0,min(11,11*(-q/.30)**.75) if -.30<q<0 else (0 if q>=0 else 40)); o.hide_render=q<-.30; o.rotation_euler=(0,0,.05*math.sin(i*7.3))
            if q>=0: ult=max(ult,i); tremor=max(tremor,math.exp(-q*11)); 
        cx=u*0; f=sum(suave(cai(i)-.26,cai(i)+.02,u) for i in range(3,19)); px=(2.75+f)*DX+.30; prox=min(range(3,19),key=lambda i:abs(u-cai(i))); mov=abs(u-cai(prox)+.12)<.16; jump=math.sin(max(0,min(1,(u-cai(prox)+.26)/.28))*math.pi)
        p.r.location=(px,-.85,0); w=passo(u*3.5,1); p.r.rotation_euler=(0,0,.55); p.pose(h=95*jump,sy=1+.07*jump-.06*tremor,fx=-1.0+1.2*jump,olhar=(-.8,-.8),lid=.05,sob_l=.9,sob_r=.9,boca='o',mao_l=(-150,40+30*math.sin(u*30)),mao_r=(150,40-30*math.sin(u*30)),pes=(26*jump,26*jump,-14*jump,14*jump),seda=-40*jump)
        for i,o in enumerate(PO2):   # poeira do impacto
            s=PO.p[i]; k=3+i%16; q=u-cai(k); 
            if i%3==0 or not 0<q<.9: o.hide_render=True; continue
            o.hide_render=False; lado=1 if s[0]>.5 else -1; o.location=(k*DX+lado*(1.2+2.2*s[1]*(1-math.exp(-q*5))),-.5-1.8*s[2]*(1-math.exp(-q*5)),.05+1.6*s[3]*q-2.2*q*q*s[3]); o.rotation_euler=(q*9*s[4],q*7*s[5],0); o.scale=((1-q/.9)*1.3,)*3
        X=px-(1.2 if not v else .7); sh=.07*tremor; sz=sh*math.sin(u*71); tq.location=(X+1.5,-6,5); luz_f.location=(X-3,-9,8)
        if v: mira(cam,(X+2.6,-12.4,3.4+sz),(X-1.0,0,2.35+sz))
        else: mira(cam,(X+4.6,-11.6,2.6+sz),(X+.5,0,1.85+sz))
    return pose
def dia7(S): return C1.dia7(S)
