# planos do piloto. NUCLEOS=1 nice python3 cenas.py s1|s2|s3|s4 teste|placa|anim   (saida em /tmp/l3/r)
import sys,os,math,random,json
from papel import *
from PIL import Image,ImageDraw,ImageFont
O=os.environ.get('SAIDA','/tmp/l3/r'); os.makedirs(O,exist_ok=True); FT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fontes','Poppins-Bold.ttf')
def bilhete(cor,arq,fundo,tinta,nums):   # desenho proprio, sem logo nem volante oficial
    p=f'{O}/{arq}.png'
    if os.path.exists(p): return p
    W,H=800,500; im=Image.new('RGB',(W,H),fundo); d=ImageDraw.Draw(im); d.rounded_rectangle((22,22,W-22,H-22),18,outline=tinta,width=6); d.text((52,40),'BILHETE',font=ImageFont.truetype(FT,64),fill=tinta)
    for i in range(9): d.rectangle((560+i*20,62,560+i*20+(6 if i%3 else 12),112),fill=tinta)
    for i,n in enumerate(nums):
        x=100+i*120; d.ellipse((x-50,190,x+50,290),fill=tinta); t=f'{n:02d}'; f=ImageFont.truetype(FT,54); d.text((x-d.textlength(t,f)/2,200),t,font=f,fill=fundo)
    for r in range(4):
        for c in range(30): d.ellipse((60+c*23,335+r*30,70+c*23,345+r*30),fill=tinta)
    im.save(p); return p
def mb(k):
    nm=[(4,11,23,38,42,57),(7,15,26,31,49,60),(2,19,28,33,45,51)]
    if k=='L': return mat('bl',img=bilhete('L','bl',(242,120,40),(74,24,10),(8,17,24,36,41,55)),var=.02)
    return mat(f'b{k}',img=bilhete(k,f'b{k}',[(243,232,208),(236,222,194),(247,238,220)][k],[(40,70,86),(92,44,40),(52,74,58)][k],nm[k]),var=.02)
def pilha(n,x,y,h,k,sx=1,sy=.62,rz=0,soltas=3,z0=0,R=random):
    caixa(n,sx,sy,h,mat('papel',folhas=60),(x,y,z0),rz,topo=mb(k)); z=z0+h
    for i in range(soltas): caixa(f'{n}s{i}',sx,sy,.012,mat('papel'),(x+R.uniform(-.03,.03),y+R.uniform(-.03,.03),z),rz+R.uniform(-.13,.13),topo=mb((k+i)%3)); z+=.012
    return z
# ---------- s1: mar de pilhas, um bilhete laranja cai no alto da pilha do meio
def s1():
    S=nova(fundo=(.40,.55,.62),amb=.7,sol=3.4); R=random.Random(4); placa('mesa',[(-30,-30),(30,-30),(30,30),(-30,30)],-.05,mat('petroleo')); topo={}
    for i in range(-9,10):
        for j in range(-12,13):
            x,y=i*1.24,j*.86; h=1.0+.55*math.sin(i*.9+j*.35)+.45*math.sin(j*.7-i*.4)+R.uniform(-.25,.25); h=max(.25,h)
            if (i,j)==(0,0): h=2.05
            topo[i,j]=pilha(f'p{i}_{j}',x,y,h,R.randrange(3),R=R)
    camera(S,(0,0,1.5),10.5,(1728,972),elev=38)
    quedas=[(0,0,'L',0,1.15,1.7)]+[(i,j,R.randrange(3),t0,1.1,ph) for i,j,t0,ph in[(-2,2,.2,.3),(2,1,.7,2.2),(-1,-3,1.0,4.1),(3,-2,.35,5),(1,4,1.3,1.2),(-3,-1,1.55,3.3),(2,-4,1.8,.8)]]; ob=[]
    for i,j,k,t0,d,ph in quedas: o=caixa(f'q{i}{j}',1,.62,.014,mat('laranja') if k=='L' else mat('papel'),(0,0,0),topo=mb(k)); ob.append((o,i*1.24,j*.86,topo[i,j],t0,d,ph))
    def pose(t):
        for o,x,y,z,t0,d,ph in ob:
            u=(t-t0)/d; o.hide_render=u<0
            if u<0: continue
            v=max(0,1-min(1,u)); alt=5.2*v**1.25; a=.34*v**.6   # balanco de folha caindo, some ao pousar
            o.location=(x+a*1.3*math.sin(ph+u*7),y+a*.8*math.cos(ph+u*6),z+alt+.35*a); o.rotation_euler=(a*math.sin(ph+u*7),a*math.cos(ph+u*8),.10*math.sin(ph)+a*1.1*math.sin(ph+u*4))
    return S,pose,(0,0,1728,972),3.0
# ---------- s2: a pilha cresce entre montanhas de papel em camadas (1 unidade = 1 km de altura)
def relevo(x,y,picos): return max(h*max(0,1-math.hypot((x-a)/r,(y-b)/(r*1.05)))**.9 for a,b,h,r in picos)
def montanha(n,a,b,h,r,R,cores,passo=.13):
    k=int(h/passo); f=[(R.uniform(.05,.16),R.randrange(2,7),R.uniform(0,6.3)) for _ in range(4)]
    for i in range(k):
        rr=r*(1-i/k)**1.12+.03; pts=[]
        for q in range(46):
            t=q/46*2*math.pi; w=1+sum(A*math.sin(m*t+p) for A,m,p in f)*(.55+.45*i/k); pts.append((rr*w*math.cos(t),rr*w*math.sin(t)))
        placa(f'{n}{i}',pts,passo*.86 if i<k-1 else passo,mat(cores[min(len(cores)-1,int(i/k*len(cores)))]),(a,b,i*passo))
        if i<k-1: placa(f'{n}m{i}',[(x*.72,y*.72) for x,y in pts],passo,mat('escuro'),(a,b,i*passo+.0))
def arvore(n,x,y,h,c): caixa(n+'t',.05,.05,h*.3,mat('terra'),(x,y,0)); [caixa(f'{n}{i}',h*(.52-.13*i),h*(.52-.13*i),h*.3,mat(c),(x,y,h*(.25+.22*i)),.4*i,afina=.25) for i in range(3)]
def s2(torre=True):
    S=nova(fundo=(.62,.66,.70),amb=.72,sol=3.3,ang=(50,0,-48),cor=(1,.86,.66)); R=random.Random(11)
    placa('mesa',[(-40,-40),(40,-40),(40,40),(-40,40)],.02,mat('petroleo',(.09,.22,.27)),(0,0,-.57)); caixa('base',9.6,9.6,.5,mat('terra'),(0,0,-.55)); caixa('chao',9.6,9.6,.05,mat('musgo'),(0,0,-.05))
    V=['verde','verde','musgo','areia','creme','papel']
    for a,b,h,r in[(-1.9,2.3,2.99,2.1),(1.6,3.3,1.9,1.35),(.9,-.6,1.55,1.15),(3.7,1.2,1.05,.9)]: montanha(f'm{a}',a,b,h,r,R,V)
    rio=[(-4.8,-3.4),(-3,-2.6),(-1.4,-3.2),(.4,-2.7),(2,-3.4),(4.8,-2.8)]; placa('rio',rio+[(x,y-.55) for x,y in rio[::-1]],.012,mat('azul',(.10,.36,.48)))
    for i in range(70):
        x,y=R.uniform(-4.5,4.5),R.uniform(-4.5,4.5)
        if abs(x+3.1)<.9 and abs(y+.3)<.8 or -4.2<y<-2.2 or any(math.hypot(x-a,y-b)<r*1.35 for a,b,r in[(-1.9,2.3,2.1),(1.6,3.3,1.35),(.9,-.6,1.15),(3.7,1.2,.9)]): continue
        arvore(f'a{i}',x,y,R.uniform(.28,.5),R.choice(['verde','petroleo','musgo']))
    # casinhas para dar escala, no chao
    for i,(x,y) in enumerate([(2.5,-1.2),(3.1,-.7),(2.7,-.3),(3.4,-1.5)]): casa(f'c{i}',x,y,.3,.26,.22,['rosa','creme','areia','papel'][i])
    T=[caixa(f't{i}',.86,.56,.2,mat('papel',folhas=70),(0,0,-50),R.uniform(-.012,.012)) for i in range(25)]; cap=caixa('cap',.86,.56,.014,mat('papel'),(0,0,-50),topo=mb(0))
    camera(S,(0,0,2.1),10.6,(1920,1700),elev=26)
    def pose(t):
        h=.3+4.7*ease(min(1,max(0,t/5.2))); r2=random.Random(5)
        for i,o in enumerate(T):
            z0=i*.2; v=min(.2,h-z0); jx,jy=r2.uniform(-.008,.008),r2.uniform(-.008,.008); o.hide_render=v<=.001
            if v>.001: o.location=(-3.1+jx,-.3+jy,z0); o.scale.z=v/.2; cap.location=(-3.1+jx,-.3+jy,h); cap.rotation_euler[2]=o.rotation_euler[2]
    a=[px(S,p) for p in[(-2.6,-.6,0),(-3.6,.0,5.1),(-2.6,.0,0),(-3.6,-.6,0),(-3.6,-.6,5.1),(-2.6,.0,5.1),(-1.7,1.0,.0),(-1.9,.2,1.5)]]
    xs=[v[0] for v in a]; ys=[v[1] for v in a]
    return S,pose,(max(0,int(min(xs))-10),max(0,int(min(ys))-20),min(1920,int(max(xs))+10),min(1700,int(max(ys))+10)),5.3
def ease(u): return u*u*(3-2*u)
def casa(n,x,y,a,b,h,c,rz=0,telhado='vinho'):
    caixa(n,a,b,h,mat(c),(x,y,0),rz); p=[(-a*.58,h),(a*.58,h),(0,h+a*.42)]
    o=recorte_em_pe(n+'r',p,b*1.14,mat(telhado),(x+math.sin(rz)*b*.57,y-math.cos(rz)*b*.57,0),rz); return o
# ---------- s3: lateral da pilha; uma folha laranja sai do meio
def s3():
    S=nova(fundo=(.45,.52,.60),amb=.62,sol=3.6,ang=(56,0,-50),cor=(1,.84,.62)); R=random.Random(7); z=-1.6
    while z<2.6:
        e=.034; caixa(f'f{z:.3f}',4,2.6,e*.8,mat(R.choice(['papel','papel','creme'])),(R.uniform(-.035,.035),R.uniform(-.035,.035),z),R.uniform(-.008,.008)); z+=e
        if len(bpy.data.objects)==62: alvo=z; z+=e
    L=caixa('minha',4,2.6,.027,mat('laranja'),(0,0,alvo)); caixa('nucleo',3.7,2.3,.02,mat('creme'),(0,0,alvo+.006))
    camera(S,(1.2,-1.0,.42),6.4,(1920,1080),elev=24)
    def pose(t): u=ease(min(1,max(0,(t-1.6)/1.3))); L.location=(0,-.62*u,alvo)
    return S,pose,(80,230,1500,790),3.0
# ---------- s4: rua com a fila
def gente(n,x,y,rz,R,cores,h=1.0):
    e=bpy.data.objects.new(n,None); bpy.context.scene.collection.objects.link(e); pele=R.choice(['pele1','pele2','pele3']); cab=R.choice(['escuro','terra','cinza']); ob=[]
    for s in(-1,1): ob.append(caixa(f'{n}p{s}',.13,.14,.42*h,mat(cores[1]),(s*.085,0,0)))
    ob.append(caixa(n+'c',.36,.22,.46*h,mat(cores[0]),(0,0,.42*h),afina=1.12))
    for s in(-1,1): ob.append(caixa(f'{n}b{s}',.09,.13,.40*h,mat(cores[0]),(s*.245,-.02,.46*h))); ob.append(caixa(f'{n}m{s}',.08,.10,.07,mat(pele),(s*.245,-.02,.40*h)))
    ob.append(caixa(n+'pe',.09,.09,.06,mat(pele),(0,0,.88*h))); ob.append(caixa(n+'cb',.22,.22,.24,mat(pele),(0,0,.93*h),afina=.94)); ob.append(caixa(n+'ca',.25,.25,.08,mat(cab),(0,.005,.93*h+.19),afina=.86)); ob.append(caixa(n+'cn',.25,.09,.17,mat(cab),(0,.085,.93*h+.04)))
    for o in ob: o.parent=e
    e.location=(x,y,0); e.rotation_euler[2]=rz; e['z0']=0; return e
def textura(arq,txt,fundo,tinta,W=900,H=200):
    p=f'{O}/{arq}.png'; im=Image.new('RGB',(W,H),fundo); d=ImageDraw.Draw(im); f=ImageFont.truetype(FT,int(H*.66)); d.text(((W-d.textlength(txt,f))/2,H*.02),txt,font=f,fill=tinta); im.save(p); return p
def predio(n,x,y,a,b,h,c,R,vit=True):
    caixa(n,a,b,h,mat(c),(x,y,0)); caixa(n+'c',a*1.05,b*1.05,.12,mat('papel'),(x,y,h)); fr=y-b/2; k=int(a/.75)
    for lin in range(1,int(h/1.05)):
        for i in range(k): xx=x-a/2+(i+.5)*a/k; caixa(f'{n}j{lin}{i}',.40,.05,.58,mat('papel'),(xx,fr-.02,lin*1.05+.42)); caixa(f'{n}v{lin}{i}',.30,.05,.48,mat('amarelo' if R.random()<.4 else 'azul'),(xx,fr-.035,lin*1.05+.47))
    lx=x+a/2; k=int(b/.8)
    for lin in range(1,int(h/1.05)):
        for i in range(k): yy=y-b/2+(i+.5)*b/k; caixa(f'{n}J{lin}{i}',.05,.40,.58,mat('papel'),(lx+.02,yy,lin*1.05+.42)); caixa(f'{n}V{lin}{i}',.05,.30,.48,mat('amarelo' if R.random()<.3 else 'azul'),(lx+.035,yy,lin*1.05+.47))
def s4():
    S=nova(fundo=(.52,.60,.68),amb=.70,sol=3.2,ang=(50,0,-28),cor=(1,.85,.64)); R=random.Random(21)
    caixa('rua',40,40,.1,mat('cinza',(.20,.23,.27)),(0,0,-.22)); caixa('calc',40,3.0,.12,mat('creme'),(0,-.5,-.12)); caixa('fund',40,14,.12,mat('creme'),(0,8,-.12))
    for i in range(-12,13): caixa(f'fx{i}',.9,.12,.006,mat('papel'),(i*1.7,-3.6,-.12))
    for x,a,h,c in[(-8.1,2.9,4.6,'petroleo'),(-4.9,3.1,3.7,'rosa'),(-1.2,3.9,3.0,'areia'),(2.6,3.3,4.9,'vinho'),(6.1,3.3,3.8,'verde'),(9.6,3.2,5.0,'petroleo')]: predio(f'd{x}',x,2.4,a,2.8,h,c,R)
    # loterica (fachada generica)
    fr=1.0; caixa('vitr',2.3,.06,1.25,mat('amarelo'),(-1.75,fr-.03,.25)); caixa('porta',.8,.07,1.55,mat('azul'),(.05,fr-.03,0)); caixa('placaF',3.5,.16,.62,mat('azul'),(-1.2,fr-.08,1.85))
    t=mat('tplaca',img=textura('placa','LOTERIA',(16,52,84),(250,236,206)),var=.02); obj('placaT',[(-2.7,fr-.165,1.89),(.3,fr-.165,1.89),(.3,fr-.165,2.43),(-2.7,fr-.165,2.43)],[(0,1,2,3)],t,uv=lambda v:((v.x+2.7)/3,(v.z-1.89)/.54))
    for i in range(9): o=caixa(f'to{i}',.42,.95,.04,mat('laranja' if i%2 else 'papel'),(-3.0+i*.42+.15,fr-.45,1.55)); o.rotation_euler[0]=.38; o.location.z=1.62
    for x in(-6.6,-3.7,13.2): caixa(f'vz{x}',.5,.5,.35,mat('terra'),(x,-1.55,0),afina=1.15); [caixa(f'vf{x}{i}',.75-.2*i,.75-.2*i,.45,mat('verde'),(x,-1.55,.35+.33*i),.5*i,afina=.3) for i in range(3)]
    # varal de bandeirolas preso nos predios
    for q in range(2):
        for i in range(27):
            u=i/26; x=-6+u*12.6; z=3.0-.9*4*u*(1-u)*.5+.2*q; y=.93-.02
            recorte_em_pe(f'bd{q}{i}',[(-.13,0),(.13,0),(0,-.27)],.012,mat(['laranja','papel','amarelo','petroleo'][i%4]),(x,y-.02,z)) if q==0 else None
    for i in range(26):
        a,b=[(-6+v/26*12.6,3.0-1.8*(v/26)*(1-v/26)) for v in(i,i+1)]; o=caixa(f'fio{i}',math.hypot(b[0]-a[0],b[1]-a[1])+.01,.014,.014,mat('escuro'),((a[0]+b[0])/2,.915,(a[1]+b[1])/2)); o.rotation_euler[1]=-math.atan2(b[1]-a[1],b[0]-a[0])
    C=[('laranja','azul'),('petroleo','escuro'),('papel','vinho'),('vinho','azul'),('amarelo','petroleo'),('azul','terra'),('rosa','escuro'),('verde','azul'),('creme','escuro'),('petroleo','terra'),('laranja','escuro'),('papel','azul')]
    G=[(gente(f'g{i}',0,0,0,R,C[i],R.uniform(.92,1.1)),i) for i in range(12)]
    camera(S,(1.0,-.3,1.15),12.6,(2016,1134),elev=28,az=28)
    def pose(t):
        for e,i in G:
            u=t*1.0-(i*.16); passo=.78; k=0
            for ini in(1.0,4.2,7.4): k+=ease(min(1,max(0,(t-ini-i*.12)/.55)))
            fr_=k%1; sobe=.10*math.sin(math.pi*fr_)
            x=.2+.95*i-k*passo*.0-(.95*k if i>0 or k>0 else 0); y=-.35
            if x<.2: v=min(1,(.2-x)/.95); x=.05; y=-.35+1.0*v   # o primeiro entra pela porta
            e.hide_render=False; e.location=(x,y,sobe); e.rotation_euler=(0,.05*math.sin(math.pi*2*fr_),(-math.pi/2 if y==-.35 else math.pi)+.08*math.sin(i*2.1)); viva=y<.62
            for c in e.children: c.hide_render=not viva
    a=[px(S,p) for p in[(-.4,.9,0),(-.4,-.9,0),(11.9,-.9,0),(11.9,.9,1.5),(-.4,.9,1.6)]]; xs=[v[0] for v in a]; ys=[v[1] for v in a]
    return S,pose,(max(0,int(min(xs))),max(0,int(min(ys))),min(2016,int(max(xs))),min(1134,int(max(ys))+12)),9.4
def executa(fab,nome,modo,par=None):
    S,pose,cx,dur=fab(**(par or {})); q=nome; W,H=S.render.resolution_x,S.render.resolution_y; print(q,'objetos',len(bpy.data.objects),'regiao',cx)
    if modo=='teste':
        T=float(sys.argv[3]) if len(sys.argv)>3 else dur; S.render.resolution_percentage=50; pose(T); print('s',nome,render(S,f'{O}/{q}_teste.png',am=4))
    else:
        am=int(os.environ.get('AM','5')); D=f'{O}/{q}'; os.makedirs(D,exist_ok=True); ts=[]; json.dump(dict(regiao=cx,res=(W,H),fps=12),open(f'{D}/info.json','w'))
        if not os.path.exists(f'{D}/base.png'): pose(0 if q!='s1' else -1); print('base',round(render(S,f'{D}/base.png',am=am+3),2),flush=True)
        ult=None; mapa=[]; cpu=[]
        for f in range(int(dur*12)+1):
            pose(f/12); bpy.context.view_layer.update(); est=hash(tuple(round(v,4) for o in S.objects if o.type=='MESH' and not o.hide_render for r_ in o.matrix_world for v in r_))
            if est==ult: mapa.append(mapa[-1]); continue   # nada mexeu: repete o quadro
            ult=est; mapa.append(f); a=f'{D}/f{f:03d}.png'
            if os.path.exists(a): continue
            c0=time.process_time(); ts.append(render(S,a,cx,am)); cpu.append(time.process_time()-c0)
            if len(ts)%12==1: print(q,f,round(cpu[-1],2),round(ts[-1],2),flush=True)
        json.dump(dict(regiao=cx,res=(W,H),fps=12,mapa=mapa),open(f'{D}/info.json','w'))
        if ts: print(q,'nucleo-s/quadro',sum(cpu)/len(cpu),'relogio',sum(ts)/len(ts),'renderizados',len(ts),'de',len(mapa)); json.dump(dict(cpu=cpu,relogio=ts),open(f'{D}/tempos_{len(ts)}.json','w'))
if __name__=='__main__': executa(globals()[sys.argv[1]],sys.argv[1],sys.argv[2])
