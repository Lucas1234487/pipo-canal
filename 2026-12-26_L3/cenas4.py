# cenarios do video inteiro que nao estavam nos trechos. Mesma luz e mesmo papel de cenas3.py
from cenas3 import *
TUDO=(0,0,1920,1080); DIA=dict(sol=2.7,amb=.52,cor=(1,.84,.62)); TARDE=dict(sol=2.0,amb=.36,cor=(1,.66,.38),ang=(62,0,-55))
FM=os.path.join(os.path.dirname(FT),'Poppins-Medium.ttf'); U=lambda t,a,d=.4: ease(min(1,max(0,(t-a)/d)))
def tex(arq,W,H,fn,fundo=(247,238,220)):
    p=f'{O}/tx_{arq}.png'
    if not os.path.exists(p): im=Image.new('RGB',(W,H),fundo); fn(ImageDraw.Draw(im)); im.save(p)
    return mat('tx'+arq,img=p,var=.02)
def rotulo(txt,sx,sy,loc,rz=0,fundo=(247,238,220),tinta=(30,40,54),h=.03):
    W=900; H=int(W*sy/sx); f=ImageFont.truetype(FT,int(H*.56))
    def d(D):
        g=f
        while D.textlength(txt,g)>W*.9: g=ImageFont.truetype(FT,int(g.size*.94))
        D.text(((W-D.textlength(txt,g))/2,H/2-g.size*.72),txt,font=g,fill=tinta)
    k=''.join(c if c.isalnum() else '_' for c in txt)+f'{int(sx*100)}'; return caixa('ro'+k,sx,sy,h,mat('papel'),loc,rz,topo=tex(k,W,H,d,fundo))
def moedas(n,x,y,z=0,r=.12,R=random): 
    o=[]
    for k in range(n): bpy.ops.mesh.primitive_cylinder_add(vertices=18,radius=r,depth=.045,location=(x+R.uniform(-.01,.01),y+R.uniform(-.01,.01),z+.0225+.047*k)); c=bpy.context.object; c.data.materials.append(mat('amarelo')); o.append(c)
    return o
# ---------- caderno: a lista de planos; cada capitulo risca um
def caderno(riscados=0,novo=None,quarto='4.  ?',entra=False,tr=1.2,te=(.4,1.6,2.8)):
    S=nova(); luz(S,1.5,.34,(1,.78,.52),(50,0,-40)); mesa('mad',(.10,.05,.03)).location.z=-.2; foco(S,'fc',(-3,-4,8),(0,0,0),900,48); R=random.Random(3)
    for i in range(9): caixa(f'tb{i}',30,1.35,.02,mat('tabua',(.27,.135,.07)),(0,-6+i*1.4,-.02))
    for i in range(12): caixa(f'pg{i}',4.6,5.2,.016,mat('papel'),(R.uniform(-.02,.02),R.uniform(-.02,.02),.017*i),R.uniform(-.006,.006))
    z=.205; rotulo('COMO GANHAR DA LOTERIA',3.9,.46,(0,2.05,z),fundo=(27,60,78),tinta=(247,238,220)); I=[]; txt=['1.  Escolher bem','2.  Número da sorte','3.  Esperar a vez',quarto]
    for i,t in enumerate(txt):
        def d(D,t=t): D.text((40,34),t,font=ImageFont.truetype(FT,84),fill=(34,44,58))
        k=''.join(c if c.isalnum() else '_' for c in t); I.append(caixa('it'+k,4.0,.72,.03,mat('creme'),(0,1.25-i*.95,z),R.uniform(-.02,.02),topo=tex('it'+k,1000,180,d)))
    X=[caixa(f'ri{i}',3.7,.075,.02,mat('laranja'),(0,1.25-i*.95,z+.032),[.03,-.025,.02,-.03][i]) for i in range(4)]
    caixa('la',.13,1.9,.13,mat('laranja'),(2.95,-.6,0),.35)
    camera(S,(0,-.1,.1),9.6,(1920,1080),elev=58,az=14)
    def pose(t):
        for i,o in enumerate(I):
            if entra and i<3: u=min(1,max(0,(t-te[i])/.5)); o.hide_render=u<=0; o.location.z=z+2.2*(1-u)**2; o.rotation_euler[0]=.5*(1-u)**2
        for i,o in enumerate(X): u=1 if i<riscados else U(t,tr,.35) if i==novo else 0; o.hide_render=u<=.01; o.scale.x=max(.01,u); o.location.x=-1.85*(1-u)
    return S,pose,TUDO,(3.6 if entra else tr+.5)
def tipos():
    S=nova(); luz(S,**DIA); mesa(cor=(.42,.16,.10)); R=random.Random(8); [caixa(f'a{i}',.9,.56,.011,mat('laranja'),(-3.9+R.uniform(-.01,.01),-.4,.0125*i),R.uniform(-.02,.02)) for i in range(55)]; rotulo('55',.9,.42,(-3.9,-1.25,0)); G=[]
    for i in range(11):
        for j in range(10): h=R.uniform(.7,2.1); G.append((caixa(f'g{i}_{j}',.52,.33,h,mat('papel',folhas=70),(-1.6+i*.6,-2.0+j*.45,0),R.uniform(-.05,.05),topo=mb((i+j)%3)),i,h))
    rotulo('milhões',1.9,.46,(1.4,-2.7,0)); camera(S,(-.3,.0,.5),11.6,(1920,1080),elev=34,az=24)
    def pose(t): [setattr(o.scale,'z',max(.02,U(t,.1*i,.6))) for o,i,h in G]
    return S,pose,TUDO,1.9
def fileira():
    S=nova(); luz(S,**NOITE); foco(S,'fc',(-3,-6,10),(0,0,0),3200,46); mesa(cor=(.07,.16,.24)); R=random.Random(9); N=(9,18,27,36,45,54)
    a=mat('bn',img=bilhete('n','bn',(242,120,40),(74,24,10),N),var=.02); b=mat('bz',img=bilhete('z','bz',(176,180,182),(84,90,96),N),var=.02); A=[]
    for i in range(24):
        for j in range(11): x,y=(i-11.5)*.62,(5-j)*.45; r=R.uniform(-.05,.05); A.append((caixa(f'a{i}_{j}',.56,.35,.014,mat('papel'),(x,y,0),r,topo=a),caixa(f'z{i}_{j}',.56,.35,.014,mat('papel'),(x,y,0),r,topo=b),i,j,R.random()))
    camera(S,(0,0,0),11.4,(1920,1080),elev=50,az=16)
    def pose(t):
        for o,q,i,j,r in A: u=U(t,(i+j)*.055,.3); g=t>4.0+r*.7; o.hide_render=u<=0 or g; q.hide_render=not g; o.location.z=.9*(1-u); o.rotation_euler[0]=1.2*(1-u)
    return S,pose,TUDO,5.0
def divide():
    S,p0,_,_=s10(); luz(S,2.2,.42,(1,.80,.55)); recam(S,(.4,-.5,.2),8.6,(1920,1080),elev=32,az=38); M=[o for o in S.objects if o.name.startswith('Cylinder')]; M.sort(key=lambda o:(-round(o.location.z,3),o.location.x)); R=random.Random(4); H=[o for o in S.objects if o.name.startswith('pa')]; bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=.062,depth=.03); m0=bpy.context.object; m0.data.materials.append(mat('amarelo')); C=[]
    for i,h in enumerate(H): c=m0 if i==0 else bpy.data.objects.new(f'mo{i}',m0.data); i and S.collection.objects.link(c); c.location=(h.location.x,h.location.y,.506); C.append((c,R.random()))
    def pose(t):
        p0(9); k=min(1,max(0,(t-.5)/2.6)); [setattr(o,'hide_render',i<k*len(M)) for i,o in enumerate(M)]; [setattr(c,'hide_render',k<=r) for c,r in C]
    return S,pose,TUDO,3.4
def espera():
    S=nova(); mesa(cor=(.10,.12,.18)); R=random.Random(6); quarto('petroleo','areia',5.6); luz(S,1.8,.36,(1,.80,.55),(50,0,-40)); caixa('bco',3.6,.55,.10,mat('terra'),(0,1.9,.42)); [caixa(f'bp{x}',.12,.5,.42,mat('terra'),(x,1.9,0)) for x in(-1.6,0,1.6)]
    G=[]; [G.append(sentado(f'e{i}',x,1.8,0,R,c)) for i,(x,c) in enumerate([(-1.1,('laranja','azul')),(0,('papel','escuro')),(1.1,('verde','terra'))])]; [setattr(o,'hide_render',True) for o in S.objects if o.name.startswith('e') and o.name.endswith('ba')]
    for i,x in enumerate((-1.1,0,1.1)): [caixa(f'co{i}{s}',.14,.42,.13,mat(['azul','escuro','terra'][i]),(x+s*.09,1.62,.52)) for s in(-1,1)]; [caixa(f'pn{i}{s}',.13,.13,.52,mat(['azul','escuro','terra'][i]),(x+s*.09,1.42,0)) for s in(-1,1)]
    bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.52,depth=.08,location=(0,2.70,2.0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(mat('terra')); bpy.ops.mesh.primitive_cylinder_add(vertices=40,radius=.45,depth=.02,location=(0,2.65,2.0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(mat('papel'))
    P=[]
    for n,w,l in(('h',.06,.24),('m',.04,.36)): e=bpy.data.objects.new('ex'+n,None); S.collection.objects.link(e); e.location=(0,2.62 if n=='h' else 2.605,2.0); c=caixa('pt'+n,w,.012,l,mat('escuro'),(0,0,0)); c.parent=e; P.append(e)
    camera(S,(0,1.2,1.15),6.2,(1920,1080),elev=22,az=26)
    def pose(t): P[1].rotation_euler[1]=t*1.6; P[0].rotation_euler[1]=1+t*1.6/12; [setattr(e,'rotation_euler',(0,.03*math.sin(t*1.3+i*2),.12*math.sin(t*.7+i*1.9))) for i,e in enumerate(G)]
    return S,pose,TUDO,8.0
def globo():
    S=nova(); luz(S,**NOITE); mesa(cor=(.07,.18,.24)); foco(S,'fc',(-4,-6,8),(0,0,1.8),2600,40); ex=cam_eixos(18,28); E=bpy.data.objects.new('eixo',None); S.collection.objects.link(E); E.location=(0,0,2.1); Q=[]
    for y in(-.68,.68): bpy.ops.mesh.primitive_torus_add(major_radius=1.62,minor_radius=.055,major_segments=72,minor_segments=10,location=(0,y,0),rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(mat('amarelo')); Q.append(o); [Q.append(o) for o in [caixa(f'rai{y}{k}',3.2,.05,.05,mat('amarelo'),(0,y,-.025)) for k in(0,)]]
    for k in range(24): a=k*math.pi/12+.13; o=caixa(f'rp{k}',.03,1.36,.03,mat('amarelo'),(1.62*math.cos(a),0,1.62*math.sin(a))); Q.append(o)
    k=0
    for r in(-.32,.32):
        for i in range(12): a=i*math.pi/6+(.26 if r>0 else 0); k+=1; Q.append(bola((k*7)%49+1,.30,(1.27*math.cos(a),r,1.27*math.sin(a)),ex))
    for o in Q: o.parent=E
    caixa('eixo_',.09,2.3,.09,mat('escuro'),(0,0,2.055)); [caixa(f'pe{y}',.35,.16,2.2,mat('vinho'),(0,y,0),afina=.6) for y in(-1.02,1.02)]; caixa('bs',2.4,2.5,.12,mat('vinho'),(0,0,0))
    camera(S,(0,0,1.95),7.4,(1920,1080),elev=18,az=28)
    def pose(t): E.rotation_euler[1]=t*4.4
    return S,pose,TUDO,3.4
def peritos():
    S,p0,_,_=s5(n=49,sorteio=(23,4,42,15,35,24)); luz(S,**NOITE); foco(S,'fc',(-3.5,-8,8),(0,-3.4,.3),2000,40); recam(S,(0,-3.0,.9),7.8,(1920,1080),elev=26,az=-24); R=random.Random(2); G=[(gente(f'p{i}',0,0,0,R,(c,'escuro'),1.25),i) for i,c in enumerate(('azul','cinza','petroleo'))]
    def pose(t):
        p0(9)
        for e,i in G: u=U(t,.15+i*.25,1.1); x=-1.7+i*1.6; e.location=(x-1.6*(1-u),-4.35-.5*(1-u),.06*abs(math.sin(u*9))); e.rotation_euler=(.10*U(t,1.6+i*.3,.4),0,math.pi+.3*math.sin(t*1.1+i*2)*u)
    return S,pose,TUDO,5.0
def barras(a='nossa espécie: 300 mil anos',b='a sua vez: 960 mil anos',va=3.0,vb=9.6,ca='laranja',cb='papel',ta=.2,tb=1.4,mes=(.12,.18,.24)):
    S=nova(); luz(S,**TARDE); mesa(cor=mes); k=9.2/max(va,vb); B=[]
    for i,(v,c,y,t0,tx) in enumerate(((va,ca,1.75,ta,a),(vb,cb,-.65,tb,b))): o=caixa(f'ba{i}',v*k,.8,.55,mat(c,folhas=0),(0,y,0)); rotulo(tx,max(3.6,.135*len(tx)),.42,(-4.6+max(3.6,.135*len(tx))/2,y-.85,0)); B.append((o,v*k,t0))
    camera(S,(0,-.1,.2),10.9,(1920,1080),elev=40,az=16)
    def pose(t):
        for o,l,t0 in B: u=U(t,t0,1.3); o.hide_render=u<=.001; o.scale.x=max(.001,u); o.location.x=-4.6+l*u/2
    return S,pose,TUDO,2.9
def livro(tr=1.0):
    S=nova(); luz(S,1.0,.26,(1,.74,.46),(54,0,-40)); mesa('mad',(.20,.10,.055)); foco(S,'fc',(-2.5,-4,7),(.8,.2,0),1100,40); caixa('cp',6.3,4.3,.10,mat('vinho'),(0,0,0)); [caixa(f'mi{s}{i}',2.95,4.0,.03,mat('papel'),(s*(1.5-.004*i),0,.10+.032*i)) for s in(-1,1) for i in range(5)]
    def pag(D,n):
        f=ImageFont.truetype(FT,46); D.text((70,60),'REGULAMENTO' if n else 'Artigo 1',font=f,fill=(40,46,56)); r=random.Random(n)
        for l in range(17):
            x=70; y=165+l*58
            while x<760: w=r.randint(28,110); D.rounded_rectangle((x,y,min(800,x+w),y+15),6,fill=(120,118,112)); x+=w+16
    for s,n in((-1,1),(1,0)): caixa(f'pa{s}',2.9,3.96,.012,mat('papel'),(s*1.48,0,.262),topo=tex(f'pag{n}',870,1188,lambda D,n=n:pag(D,n)))
    m=caixa('mar',2.45,.085,.012,mat('laranja'),(1.47,.42,.276)); camera(S,(0,-.1,.2),8.2,(1920,1080),elev=48,az=14)
    def pose(t): u=U(t,tr,.8); m.hide_render=u<=.001; m.scale.x=max(.001,u); m.location.x=1.47-1.225*(1-u)
    return S,pose,(900,200,1700,900),tr+.9
def titulos():
    S=nova(); luz(S,1.0,.28,(1,.74,.46),(54,0,-42)); mesa('mad',(.19,.09,.05)); foco(S,'fc',(-3,-5,8),(0,0,0),1900,46); R=random.Random(5)
    def tit(D): D.rectangle((24,24,976,676),outline=(120,60,40),width=10); D.rectangle((46,46,954,654),outline=(120,60,40),width=3); f=ImageFont.truetype(FT,92); t='TÍTULO DA DÍVIDA'; D.text(((1000-D.textlength(t,f))/2,110),t,font=f,fill=(96,44,30)); [D.rectangle((140,290+i*56,860-(i%3)*70,304+i*56),fill=(170,140,110)) for i in range(5)]; D.ellipse((770,500,890,620),fill=(150,40,40))
    tm=tex('titulo',1000,700,tit,(240,226,196)); A=[]
    a=caixa('tg',2.3,1.6,.03,mat('creme'),(-2.6,.35,0),.05,topo=tm); b=caixa('tp',.86,.6,.03,mat('creme'),(2.55,.35,0),-.06,topo=tm); mg=[c for i in range(3) for j in range(2) for c in moedas(8,-3.0+i*.3,-1.05+j*.3,R=R)]; mp=moedas(1,2.55,-.55,R=R)
    g=caixa('bg',.72,.45,.03,mat('papel'),(-1.55,-1.0,0),.08,topo=mb(1)); p=caixa('bp',.72,.45,.03,mat('papel'),(3.35,-.6,0),-.05,topo=mb(1)); base=caixa('pd',1.5,1.5,.22,mat('vinho'),(0,1.0,0)); pr=[c for i in range(4) for j in range(4) for c in moedas(6+(i*3+j)%5,-.45+i*.3,.55+j*.3,.22,.135,R)]
    camera(S,(.1,.0,.1),9.0,(1920,1080),elev=40,az=16)
    def pose(t):
        for o,t0 in((a,.1),(b,4.9),(g,3.3),(p,5.9)): u=U(t,t0,.45); o.hide_render=u<=0; o.location.z=1.6*(1-u)
        for i,c in enumerate(mg): c.hide_render=t<1.0+i*.035
        mp[0].hide_render=t<5.4
        for i,c in enumerate(pr): c.hide_render=t<7.4+i*.012
    return S,pose,TUDO,9.0
def tribunal(tm=3.2):
    S=nova(); mesa(cor=(.05,.05,.08)); R=random.Random(12); quarto('vinho','terra',6.6); luz(S,1.5,.34,(1,.76,.48),(52,0,-46)); caixa('est',3.4,1.5,.7,mat('terra'),(0,2.2,0)); caixa('ban',2.8,.6,1.35,mat('terra'),(0,1.35,0)); caixa('bt',3.0,.75,.08,mat('areia'),(0,1.35,1.35)); J=gente('jz',0,2.05,0,R,('escuro','escuro'),1.12); J.location.z=.7; peruca(J,'jz')
    q=gente('gv',-1.9,-.6,math.pi+.25,R,('azul','papel'),1.0); peruca(q,'gv'); pilha('pp',-2.5,-.9,.5,1,.44,.3,R=R); G=[]
    for i,(x,y,c) in enumerate([(1.0,-.5,'vinho'),(1.75,-.2,'petroleo'),(1.6,-1.2,'verde'),(2.4,-.9,'areia'),(2.45,.1,'rosa')]): e=gente(f'gr{i}',x,y,math.pi-.25,R,(c,'escuro'),1.0); peruca(e,f'gr{i}'); G.append(e)
    E=bpy.data.objects.new('mt',None); S.collection.objects.link(E); E.location=(.95,1.2,1.43); c=caixa('mc',.07,.62,.07,mat('areia'),(0,-.32,0)); h=caixa('mh',.36,.2,.2,mat('escuro'),(0,-.62,-.02)); c.parent=h.parent=E
    E.location=(.55,1.60,1.45); camera(S,(0,.5,1.0),7.6,(1920,1080),elev=27,az=26)
    def pose(t):
        u=t-tm; E.rotation_euler[0]=-(.85*U(t,tm-.5,.35) if u<0 else .85*max(0,1-u/.10) if u<.10 else .22*math.sin(min(1,(u-.1)/.25)*math.pi)); w=U(t,tm+.35,.3)
        for i,e in enumerate(G): e.location.z=.24*abs(math.sin(math.pi*min(1,max(0,(t-tm-.4-i*.07)/.4)))); 
        q.rotation_euler=(.16*w,0,math.pi+.25+.10*math.sin(t*2)*(1-w)); J.rotation_euler[2]=.35*math.sin(t*.9)*(1-w)
    return S,pose,TUDO,tm+1.5
def escrita():
    S=nova(); mesa(cor=(.05,.05,.08)); R=random.Random(15); quarto('petroleo','terra',5.0); luz(S,.8,.18,(.62,.72,1),(52,0,-50)); moveis_mesa(0,.1,2.2,1.05,.78,'vinho'); e=sentado('vo',0,1.0,0,R,('vinho','escuro')); peruca(e,'vo'); caixa('cs',.18,.18,.05,mat('amarelo'),(-.8,.3,.86)); caixa('vl',.07,.07,.34,mat('papel'),(-.8,.3,.91)); f=caixa('fg0',.07,.07,.14,mat('laranja'),(-.8,.3,1.25),afina=.2); chama(); l=bpy.data.lights.new('lz','POINT'); l.energy=48; l.color=(1,.62,.28); l.shadow_soft_size=.12; o=bpy.data.objects.new('lz',l); S.collection.objects.link(o); o.location=(-.8,.15,1.7)
    caixa('es',2.2,.4,2.1,mat('terra'),(1.0,2.22,0)); [caixa(f'lv{p}{i}',.12,.12,.36+.06*((i*7+p)%4),mat(['vinho','creme','verde','laranja','areia','azul'][(i*5+p)%6]),(.05+i*.14,2.0,.35+p*.62)) for p in range(3) for i in range(14)]; [caixa(f'pr{p}',2.0,.16,.05,mat('areia'),(1.0,2.0,.30+p*.62)) for p in range(3)]
    caixa('fl',.42,.55,.012,mat('papel'),(0,0,.86)); P=[caixa(f'pp{i}',.42,.55,.02,mat('papel'),(.72,.05,.86+.021*i),R.uniform(-.09,.09)) for i in range(30)]; pe=recorte_em_pe('pn',[(0,0),(.05,.12),(.13,.42),(.06,.5),(-.03,.2)],.012,mat('papel'),(0,0,.875))
    camera(S,(.15,.6,1.0),5.6,(1920,1080),elev=26,az=24)
    def pose(t): [setattr(o,'hide_render',i>3+t*4) for i,o in enumerate(P)]; pe.location=(.02+.13*math.sin(t*5),.02+.06*math.sin(t*1.7),.875); e.rotation_euler=(.05,.02*math.sin(t*2.5),0)
    return S,pose,TUDO,6.0
def impressora():
    S=nova(); luz(S,**DIA); mesa(cor=(.10,.26,.30)); R=random.Random(21); caixa('maq',2.6,2.0,1.7,mat('petroleo'),(-3.0,.2,0)); caixa('mt',2.7,2.1,.14,mat('papel'),(-3.0,.2,1.7)); caixa('bk',.08,1.0,.34,mat('escuro'),(-1.68,.2,.62)); [caixa(f'bo{i}',.16,.05,.16,mat(['laranja','amarelo','verde'][i]),(-3.7+i*.32,-.82,1.2)) for i in range(3)]; caixa('es',4.6,.95,.10,mat('escuro'),(.62,.2,.55)); [caixa(f'pe{x}{y}',.1,.1,.55,mat('cinza'),(x,.2+y,0)) for x in(-1.4,.6,2.7) for y in(-.4,.4)]
    T=[caixa(f'tk{i}',.72,.45,.02,mat('papel'),(0,.2,.65),R.uniform(-.05,.05),topo=mb(i%3)) for i in range(5)]; V=[pilha(f'v{i}{j}',3.7+.95*i,1.6-j*.75,R.uniform(.5,1.5),(i+j)%3,.72,.45,R=R) for i in range(2) for j in range(5) if (i,j)!=(0,2)]; P=[caixa(f'pl{i}',.72,.45,.024,mat('papel'),(3.45,.2,.025*i),R.uniform(-.07,.07),topo=mb(i%3)) for i in range(24)]
    camera(S,(.4,.1,.7),10.8,(1920,1080),elev=30,az=24)
    def pose(t):
        n=t*2.6
        for i,o in enumerate(T): u=(n+i)%5/5; o.location.x=-1.45+4.0*u
        [setattr(o,'hide_render',i>3+n) for i,o in enumerate(P)]
    return S,pose,TUDO,6.0
def falta(tp=4.6,ta=6.4):   # 71 blocos = 7,1 milhoes; 55 comprados
    S=nova(); luz(S,**NOITE); mesa(cor=(.06,.15,.21)); R=random.Random(7); A=[]; vaz=[]
    for q in range(71):
        l,c=divmod(q,12); x,y=(c-5.5)*.78,(2.5-l)*.62
        if q%12>=8 and l>=2: vaz.append((x,y)); continue
        A.append((x,y))
    k=0
    while len(A)>55: vaz.append(A.pop())
    while len(vaz)>16: A.append(vaz.pop(0))
    [caixa(f'vz{i}',.62,.42,.012,mat('escuro',(.03,.07,.10)),(x,y,0)) for i,(x,y) in enumerate(vaz)]; O_=[]
    for i,(x,y) in enumerate(A): h=R.uniform(.5,.85); O_.append((caixa(f'pi{i}',.62,.42,h,mat('papel',folhas=70),(x,y,0),R.uniform(-.03,.03),topo=mb(i%3)),i,h))
    alvo=O_[29]; px_,py_,_z=alvo[0].location; L=caixa('win',.62,.42,.014,mat('laranja'),(px_,py_,alvo[2]+.002),topo=mb('L')); f=foco(S,'fx',(0,-3,9),(0,0,0),2600,17,mole=.35); vx=sum(v[0] for v in vaz)/len(vaz); vy=sum(v[1] for v in vaz)/len(vaz)
    camera(S,(0,-.1,.2),10.6,(1920,1080),elev=42,az=16)
    def pose(t):
        for o,i,h in O_: o.scale.z=max(.01,U(t,.05*i,.35)); 
        u=U(t,tp-1.2,1.0); w=U(t,ta-.25,.4); s=(1-w)*u; x=vx*u*(1-w)+px_*w+.9*math.sin(t*2.6)*s-2.2*(1-u)*math.cos(t*.9); y=vy*u*(1-w)+py_*w+.5*math.sin(t*3.7)*s; f.location=(x,y-3,9); L.hide_render=t<ta+.2; L.location.z=alvo[2]+.002+.55*math.sin(math.pi*min(1,max(0,(t-ta-.2)/.5)))
    return S,pose,TUDO,ta+1.0
def vinte():
    S=nova(); luz(S,**TARDE); mesa(cor=(.30,.09,.10)); R=random.Random(14); g=gente('eu',-4.6,.2,.5,R,('papel','azul'),1.2); M=[]
    for i in range(20): caixa(f'ba{i}',.36,.36,.06,mat('papel'),(-3.5+(i%10)*.82,.55-(i//10)*1.1,0)); M.append((moedas(2,-3.5+(i%10)*.82,.55-(i//10)*1.1,.06,.13,R),i))
    camera(S,(-.3,-.1,.3),10.4,(1920,1080),elev=34,az=16)
    def pose(t): [setattr(c,'hide_render',t<.3+i*.13) for cs,i in M for c in cs]; g.rotation_euler[2]=.5+.12*math.sin(t*1.4)
    return S,pose,TUDO,5.0
# versoes de cinema dos cenarios antigos
def mar(): S,p,cx,d=s1(); luz(S,2.6,.46,(1,.80,.54),(54,0,-60)); return S,p,cx,d
def torre(): S,p,cx,d=s2(); luz(S,2.6,.50,(1,.82,.60)); return S,p,(300,0,1000,1250),d
def fila(): S,p,cx,d=s4(); luz(S,2.5,.46,(1,.80,.55)); return S,p,cx,d
def ilhas(): S,p,cx,d=s9(); luz(S,1.1,.26,(.60,.72,1)); foco(S,'fc',(-4,-7,9),(-1,.6,.3),2600,44); return S,p,cx,d
def quartinho(): S,p,cx,d=s6(); luz(S,.9,.20,(.6,.72,1)); l=bpy.data.lights.new('lz','POINT'); l.energy=60; l.color=(1,.66,.32); l.shadow_soft_size=.15; o=bpy.data.objects.new('lz',l); S.collection.objects.link(o); o.location=(-.55,.0,1.75); return S,p,(500,150,1400,900),d
def paris(): S,p,cx,d=s13(); luz(S,2.1,.36,(1,.62,.34),(64,0,-50)); return S,p,(0,200,1500,1080),d
def mercado(): S,p,cx,d=s15(); luz(S,2.6,.50,(1,.84,.62)); return S,p,(100,150,1650,950),d
def cem(): S,p,cx,d=s16(); luz(S,2.0,.38,(1,.76,.48)); return S,p,TUDO,d
def painel(l=DIA,**k): S,p,cx,d=s8(**k); luz(S,**l); return S,p,(200,0,1800,1080),d
def bandeja(l=DIA,**k): S,p,cx,d=s5(**k); luz(S,**l); l is NOITE and foco(S,'fc',(-4,-8,9),(0,-2,.3),3000,44); return S,p,cx,d
def escada(): S,p,cx,d=s7(); luz(S,2.4,.44,(1,.80,.55)); return S,p,(60,0,1900,1080),d
def esteira(): S,p,cx,d=s12(); luz(S,2.0,.38,(1,.78,.52)); return S,p,(0,0,1920,1080),d
