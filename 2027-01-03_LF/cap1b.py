# vaga 1, segunda metade: horario, pao, filha, quem acorda quem, trava-lingua, dia pela noite, Lua
from pecas import *
MOLH=dict(pele=(222,164,124),cab='curto',cabq=(84,54,40),roupa=(240,236,228))
DIAS=('SEG','TER','QUA','QUI','SEX','SÁB','DOM')
def horario(t):
    T0=C1['b9']; a,s1,s2=pal('b9','três'),pal('b9','segunda'),pal('b9','sábado'); im=QT.copy(); im=cv2.add(im,HR); s,c=S(); janela(c,170,120,280,380,0.); c.save(); c.rectangle(170,120,280,380); c.clip(); lua(c,360,220,44); c.restore(); risco(c,[(310,124),(310,496)],10,(236,226,206)); risco(c,[(170,310),(450,310)],12,(236,226,206))
    elip(c,1260,330,236,236,(120,84,70),14); elip(c,1260,330,196,196,(255,250,236),10); [risco(c,[(1260+math.cos(k)*166,330+math.sin(k)*166),(1260+math.cos(k)*182,330+math.sin(k)*182)],10) for k in np.arange(12)*math.pi/6]
    u=sm(T0,a+.05,t); m=-math.pi/2+2*math.pi*3*u; h=-math.pi/2+2*math.pi*(u*3/12); risco(c,[(1260,330),(1260+math.cos(h)*96,330+math.sin(h)*96)],20); risco(c,[(1260,330),(1260+math.cos(m)*150,330+math.sin(m)*150)],12); elip(c,1260,330,15,15,(214,60,66),7); im=poe(im,A(s))
    ac=t>a; im=cena(im,((lambda c:pessoa(c,t,dict(MARY,chapeu='touca',chapq=(150,170,210)),(.7,-.3),'ronca' if not ac else 'grita' if t<a+.9 else 'reta',0 if not ac else -1,[(-126,80),(-190,190),(-90,250)],[(126,80),(220,40),(190,-70)] if ac else None,pisca=0. if ac else 1.)),740,520+(-26*abs(math.sin((t-a)*9))*math.exp(-(t-a)*3) if ac else 0),.94),mapa=MN,rim=(255,214,150))
    im=pop(im,tt('3h',150,(255,214,74),14,True),1700,330,t,a,1.,-6)
    if t>s1-.3:
        for k,d in enumerate(DIAS):
            e=mola(t,s1-.3+.04*k,14,8); x=420+k*180; q=s1+k*(s2-s1)/5.; on=t>q and k<6; im=cola(im,tg(d,(40,150,90) if on else (110,104,140) if k<6 else (150,60,70),46),x,790-(16 if on and t<q+.12 else 0),e,0); im=certo(im,x+48,745,t,q,.52) if k<6 else im
        im=pop(im,tg('FOLGA',(214,60,66),34),420+6*180,860,t,s2+.12,1.,-5)
    return fecha(im)
HR=halo(1260,330,620,(255,210,140),.34)
def paga_pao(t):
    a=pal('b9','cliente'); p,m,q=pal('b9','pagava'),pal('b9','mal'),pal('b9','pão'); im=fundo((90,130,170),.45,960,420); g=.10*math.sin(t*2.1)*(1-sm(p,p+.3,t))-.20*sm(p-.1,p+.15,t)+.23*sm(m-.12,m+.20,t)+.02*math.sin(t*5); s,c=S(); c.translate(960,560); E,D=balanca(c,g); prato(c,*E); prato(c,*D); im=poe(im,A(s))
    n=int(6*lin(p-.15,p+.30,t)); L=[((lambda c:elip(c,0,0,30,30,(206,212,226),9)),960+E[0]-60+(k%3)*60,560+E[1]+128-(k//3)*34,1.) for k in range(n)]; y=mix(-260,0,sm(m-.35,m-.05,t)); im=cena(im,*L,((lambda c:pao(c)),960+D[0],560+D[1]+92+y,.92))
    im=pop(im,tg('6 PENCE POR SEMANA',(52,92,150),52),520,900,t,p-.1,1.,-2); im=pop(im,tg('1 PÃO',(170,96,50),52),1390,900,t,m-.1,1.,2); return fecha(pp(im,t,1760,990,.44,'reta' if t<m else 'o','esq'))
def heranca(t):
    T0=C1['b10']; f,h,k=pal('b10','filha'),pal('b10','herdou'),pal('b10','canudo'); im=fundo((214,140,60),.62,960,430); u=sm(h-.35,h+.15,t); x=mix(-190,190,u); y=-60*math.sin(math.pi*u)
    im=cena(im,((lambda c:pessoa(c,t,MARY,(.9,.2),'sorriso',0.,[(-126,80),(-170,190),(-60,250)],[(126,80),(230,120),(300,60)] if u<1 else [(126,80),(200,190),(110,250)])),560,450,.90),mapa=MD,rim=(255,240,200)); im=cena(im,((lambda c:pessoa(c,t,FILHA,(-.9,.2) if t<k else (0,-.4),'o' if t<k else 'ri',-1 if t<k else 0,[(-126,80),(-230,120),(-300,60)] if u<1 else [(-126,80),(-190,60),(-120,-60)],[(126,80),(200,190),(110,250)] if u<1 else [(126,80),(190,60),(120,-60)])),1360,470,.82),mapa=ME,rim=(255,240,200))
    if u<1: im=cena(im,((lambda c:canudo(c,(-130,0),(130,0))),960+x*.7,470+y,1.,.05*math.sin(t*3)))
    else: im=cena(im,((lambda c:canudo(c,(-150,0),(150,0))),1360,412,1.,-.06+.03*math.sin(t*6))); s,c=S(); [risco(c,[(1360+math.cos(a_)*230,392+math.sin(a_)*150),(1360+math.cos(a_)*(280+16*math.sin(t*9)),392+math.sin(a_)*(196+16*math.sin(t*9)))],13,(255,250,220)) for a_ in np.linspace(-2.7,-.45,7)]; im=poe(im,A(s))
    im=pop(im,tg('HERANÇA',(214,60,66),56),960,860,t,h-.05,1.,-3); return fecha(im)
def _escada():
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(70,86,150)),(1,(170,140,176)))); c.paint(); estrelas(c,50,380,4); c.rectangle(0,900,W,190); c.set_source(grad(0,900,0,H,(0,(92,84,116)),(1,(54,48,80)))); c.fill(); risco(c,[(-10,900),(W+10,900)],11); return A(s)[...,:3].copy()
ESC=_escada(); FILA4=[KNOCK,OPER2,dict(MARY),VARA]
def quem_acorda(t):
    T0=C1['b11']; q=pal('b11','quem'); d=pal('b11','despertador'); im=ESC.copy(); Q=[q-.05+.26*k for k in range(4)]; X=[300,760,1220,1680]
    for k in range(4):
        ac=t>=Q[k]-.0 and k>0 or (k==0 and t>q-.2); h=Q[k] if k else 0; j=math.exp(-max(0,t-h)*5)*abs(math.sin(max(0,t-h)*12))*(k>0 and t>=h); x=X[k]; bate=t>=Q[k]+.13 if k<3 else False; pt=(X[k]+300+(24 if (k<3 and t>=Q[min(3,k+1)]-.03 and t<Q[min(3,k+1)]+.10) else 0),330) if k<3 else None
        im=cena(im,((lambda c:pessoa(c,t+k,FILA4[k],(.8,-.1) if k<3 else ((0,0) if t<d+.2 else (0,0)),'ronca' if not ac else 'reta' if k<3 else 'o',0 if not ac else -1*(k==3),[(-126,80),(-180,190),(-40,200)],[(126,80),(214,150),(190,40)],pisca=0. if ac else 1.,gira=0 if ac else .10*math.sin(t*1.6+k))),x,520-40*j,.66),mapa=MN,rim=(255,214,170))
        if k<3: s,c=S(); IG.vara(c,(x-40,660),pt,18); elip(c,*pt,14,14,(214,206,220),7); mao_punho(c,x+190*.66,520+40*.66,22,FILA4[k]['pele'],8); im=poe(im,A(s))
        if k>0 and 0<=t-Q[k]<.2: im=solto(im,lambda c:IG.estrela(c,x-120,340,64,.4))
    if t>d-.1: im=pop(im,tt('?',330,(255,214,74),18,True),1680,150,t,d-.1,1.,8*math.sin(t*4))
    return fecha(pp(im,t,80,1000,.40,'reta','dir'))
def _espiral():
    s=1500; im=Image.new('RGBA',(s,s),(0,0,0,0)); f=mont(900,64); tx='QUEM ACORDA QUEM ACORDA '*9; a=0.; r=690.
    for ch in tx:
        w=f.getlength(ch)+2; g=Image.new('RGBA',(110,110),(0,0,0,0)); ImageDraw.Draw(g).text((55-w/2,16),ch,font=f,fill=(255,250,236,255),stroke_width=7,stroke_fill=INK+(255,)); g=g.rotate(-math.degrees(a)-0,resample=Image.BICUBIC); x=s/2+math.sin(a)*r; y=s/2-math.cos(a)*r; im.alpha_composite(g,(int(x-55),int(y-55))); a+=w/r; r-=w*(96/(2*math.pi*max(r,60)))
        if r<120: break
    x=np.array(im).astype(np.uint16); x[...,:3]=x[...,:3]*x[...,3:]//255; return x[...,[2,1,0,3]].astype(np.uint8)
ESP=_espiral()
def trava(t):
    n=pal('b12','ninguém'); r=pal('b12','resposta')
    if t<r-.55:   # lingua enrolada
        im=fundo((150,70,130),.40,1230,500); im=cola(im,ESP,1240,480,.62*mola(t,C1['b12'],9,7),-t*46); im=cena(im,((lambda c:pessoa(c,t,OPER,(.8+.2*math.sin(t*9),.4*math.cos(t*9)),'o',-1.,suor=1.)),460,540,1.15),mapa=MD,rim=(255,230,210)); s,c=S(); c.translate(460,540); c.scale(1.15,1.15); P=[(-4,-66),(10,-6),(70,30),(90,-30),(30,-40),(6,20),(60,70),(110,40)]; tubo(c,[(x+4*math.sin(t*12+i),y) for i,(x,y) in enumerate(P)],30,(244,96,116),8); return fecha(poe(im,A(s)))
    im=QT.copy(); im=cena(im,((lambda c:(ret(c,-250,-170,54,420,16,(130,80,60),11),ret(c,640,-20,46,270,14,(130,80,60),10),ret(c,-210,110,870,70,8,(150,96,70),10),ret(c,-206,30,860,100,24,(244,240,232),10),forma(c,[(-200,-46),(-60,-66),(60,-40),(70,30),(-60,48),(-200,40)],(255,255,255),10,.16),forma(c,[(120,20),(260,-10),(500,0),(640,24),(650,120),(400,140),(130,140)],(196,72,84),11,.14))),640,640,1.05)); im=pop(im,tt('QUEM?',150,(255,255,255),15,True),900,260,t,r-.1,1.,-4) if t<n-.08 else im
    im=bate_(im,cb('NINGUÉM',(255,214,74),170),940,330,t,n-.06,1.15,-8); im=move(im,tremor(t,[(n+.04,22)])); return fecha(pp(im,t,1640,1000,.5,'reta','camera'))
def troca(t):
    a=pal('b12','trocavam'); d1,n1=pal('b12','dia'),pal('b12','noite'); so=pal('b12','dormiam'); g=math.pi*sm(d1-.1,n1+.25,t); w=min(1,max(0,.5-.5*math.cos(g))); im=cv2.addWeighted(CEU_N,1-w,CEU_D,w,0)
    s,c=S(); cx,cy,R_=960,900,700; x,y=cx+R_*math.cos(-math.pi/2+g),cy+R_*math.sin(-math.pi/2+g); lua(c,x,y,74) if y<1000 else None; x,y=cx+R_*math.cos(math.pi/2+g),cy+R_*math.sin(math.pi/2+g)
    if y<1000: [risco(c,[(x+math.cos(k+t)*110,y+math.sin(k+t)*110),(x+math.cos(k+t)*146,y+math.sin(k+t)*146)],16,(255,214,80)) for k in np.arange(10)*math.pi/5]; elip(c,x,y,86,86,(255,220,90),11)
    im=poe(im,A(s)); dor=t>so-.12; im=cena(im,((lambda c:cama(c,t,KNOCK,0.)),620,690,1.) if dor else ((lambda c:pessoa(c,t,KNOCK,(.6,0),'sorriso',0,[(-126,80),(-190,190),(-90,250)],[(126,80),(214,120),(190,10)],marcha=t)),mix(420,1100,lin(C1['b12'],so,t)),640-(14*abs(math.sin(t*9))),.62),mapa=None,rim=None)
    if not dor: xk=mix(420,1100,lin(C1['b12'],so,t)); im=solto(im,lambda c:(IG.vara(c,(xk+60,820),(xk+210,250),15),mao_punho(c,xk+190*.62,646,20,KNOCK['pele'],7)))
    if dor: im=pop(im,tg('EXCEÇÃO: UM DELES, EM BOLTON, USAVA DESPERTADOR',(214,60,66),40),960,96,t,so+.35,1.,0); im=pp(im,t,1480,1000,.42,'reta','esq')
    return fecha(im)
def _ceus():
    r=[]
    for q,q2 in(((18,22,52),(66,70,124)),((120,196,240),(214,238,250))): s,c=S(); c.set_source(grad(0,0,0,900,(0,q),(1,q2))); c.paint(); (estrelas(c,60,600,5) if q[0]<50 else [elip(c,x+dx,y+dy,k,k*.8,(255,255,255,.8),0) for x,y in((300,220),(1560,160)) for dx,dy,k in((-60,8,44),(0,-10,62),(64,8,46))]); [(ret(c,x,900-h,w,h+10,0,(50,50,90) if q[0]<50 else (176,200,214),0),forma(c,[(x-14,904-h),(x+w/2,830-h),(x+w+14,904-h)],(40,40,76) if q[0]<50 else (150,176,196),0,.02),[ret(c,x+26+i*60,930-h+j*80,30,42,2,(255,216,120) if (i+j+int(x))%3==0 and q[0]<50 else (36,38,72) if q[0]<50 else (206,226,236),0) for i in range(int((w-30)/60)) for j in(0,1)]) for x,w,h in((-40,200,300),(170,170,230),(360,210,330),(1240,190,260),(1440,220,340),(1690,260,290))]; c.rectangle(0,900,W,190); cor(c,(70,66,100) if q[0]<50 else (150,190,120)); c.fill(); risco(c,[(-10,900),(W+10,900)],11); r.append(A(s)[...,:3].copy())
    return r
CEU_N,CEU_D=_ceus()
def _anos70():   # rua com carro e antena
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(60,54,110)),(1,(196,130,140)))); c.paint(); estrelas(c,40,330,8); [fachada(c,*l) for l in [(-60,360,500,(170,100,90),(100,60,70),(255,226,150),860),(300,340,420,(120,110,140),(80,70,110),(255,226,150),860),(1000,360,520,(190,140,96),(120,76,66),(255,226,150),860),(1370,330,440,(120,140,130),(70,90,96),(255,226,150),860),(1700,340,520,(170,100,96),(100,56,70),(255,226,150),860)]]
    [ (risco(c,[(x,y),(x,y-90)],8),[risco(c,[(x-40+k*6,y-90+k*20),(x+40-k*6,y-90+k*20)],6) for k in range(3)]) for x,y in((120,300),(1180,280),(1860,280))]; c.rectangle(0,860,W,230); c.set_source(grad(0,860,0,H,(0,(96,90,116)),(1,(56,52,80)))); c.fill(); risco(c,[(-10,860),(W+10,860)],11); return A(s)[...,:3].copy()
A70=_anos70()
def carro(c,q=(230,120,60)): forma(c,[(-230,-10),(-210,-60),(-120,-70),(-70,-140),(70,-140),(130,-70),(220,-56),(236,-6),(230,40),(-230,40)],q,11,.10,lambda c:(cor(c,mc(q,INK,.2)),c.rectangle(-300,10,620,60),c.fill())); forma(c,[(-96,-74),(-58,-122),(-6,-122),(-6,-74)],(180,226,244),8,.04); forma(c,[(14,-74),(14,-122),(60,-122),(100,-74)],(180,226,244),8,.04); [ (elip(c,s*130,44,46,46,(40,34,50),9),elip(c,s*130,44,20,20,(200,206,220),6)) for s in(-1,1)]; elip(c,222,-26,13,15,(255,240,170),6)
def seculo(t):   # os anos passam e ele continua andando
    T0=C1['b13']; a=pal('b13','anos'); b=pal('b13','setenta'); im=A70.copy(); ano=int(mix(1850,1970,sm(T0+.2,b-.05,t))); u=lin(T0,b+.7,t); xc=mix(-300,2300,lin(a-.5,b+1.0,t)); im=cena(im,((lambda c:carro(c)),xc,960,1.)) if t>a-.5 else im
    xk=mix(200,1180,u); im=cena(im,((lambda c:pessoa(c,t,KNOCK,(.8,0),'sorriso',0,[(-126,80),(-190,190),(-90,250)],[(126,80),(214,120),(190,10)],marcha=t)),xk,590-(14*abs(math.sin(t*9))),.62),mapa=MN,rim=(255,206,130)); im=solto(im,lambda c:(IG.vara(c,(xk+60,770),(xk+200,200),15),mao_punho(c,xk+190*.62,596,20,KNOCK['pele'],7)))
    im=cola(im,tt(str(ano),190,(255,214,74) if ano>=1970 else (255,255,255),18,True),960,170,1.+.12*math.exp(-max(0,t-b)*8)*(t>=b)); return fecha(pp(im,t,xk-240,1010,.36,'reta','dir'))
def _lua():
    s,c=S(); c.set_source(grad(0,0,0,H,(0,(8,8,24)),(1,(26,24,56)))); c.paint(); estrelas(c,120,800,12); forma(c,[(-60,760),(300,690),(800,730),(1300,680),(1980,740),(1980,1200),(-60,1200)],(206,206,220),12,.14,lambda c:[elip(c,x,y,r,r*.36,(166,166,188),8) for x,y,r in((260,820,110),(760,880,150),(1500,800,120),(1250,960,90),(1740,930,130),(420,980,100))]); return A(s)[...,:3].copy()
LUAF=_lua()
def na_lua(t):
    p,l,g,v=pal('b13','pisando'),pal('b13','lua'),pal('b13','gente',1),pal('b13','vara'); im=LUAF.copy(); im=cena(im,((lambda c:terra_(c,120)),1560,250,1.)); hit=[g+.06,pal('b13','acordada')+.05,v-.02]; h=max([x for x in hit if t>=x],default=None); j=math.exp(-(t-h)*6)*abs(math.sin((t-h)*13)) if h else 0; av=max([math.exp(-abs(t-x)*13) for x in hit])
    x=mix(560,820,sm(l-1.3,l,t)); y=420-(70*abs(math.sin((t-l+1.3)*2.4)) if t<l else 0)-46*j; k=sm(g-.55,g-.08,t); P0_=(1500,300); tip=(x+150+36*(1-av),300) ; P1_=(mix(P0_[0],tip[0],k),mix(P0_[1],tip[1],k))
    if t>g-.55: im=solto(im,lambda c:(IG.vara(c,(1530,262),P1_,20),elip(c,*P1_,18,18,(214,206,220),7)))
    if t>g-.6: im=cena(im,((lambda c:pessoa(c,t,KNOCK,(-.8,-.3),'sorriso',0,[(-126,80),(-200,60),(-190,-40)],[(126,80),(180,190),(90,220)])),1560,96,.20))
    im=cena(im,((lambda c:astronauta(c,t,(0,.2) if not h else (.8,-.1),'sorriso' if not h else 'o')),x,y+20,.86),mapa=MD,rim=(255,255,240)); im=solto(im,lambda c:risco(c,[(300,900),(300,560)],14,(200,206,226))) if 0 else im
    for q in hit:
        if 0<=t-q<.22: im=solto(im,lambda c:IG.estrela(c,x+146,300,86*(.6+.4*mola(t-q,0,26,12)),q)); 
        if t>=q and t<q+.5: im=cola(im,tt('TOC',90,(255,255,255),13,True),x+300,180,mola(t,q,17,9),6)
    im=pop(im,tg('ANOS 1970',(52,92,150),50),260,120,t,p-.4,1.,-3); return fecha(im)
qB=dict(pao=qd(pal('b9','e',0) if 0 else 73.75),tro=qd(pal('b12','eles')-.14),lua=qd(pal('b13','já')-.14))
def vaga1b(t):
    if t<qB['pao']: return corta(horario(t),t,C1['b9'])
    if t<C1['b10']: return corta(paga_pao(t),t,qB['pao'])
    if t<C1['b11']: return corta(heranca(t),t,C1['b10'])
    if t<C1['b12']: return corta(quem_acorda(t),t,C1['b11'])
    if t<qB['tro']: return corta(trava(t),t,C1['b12'])
    if t<C1['b13']: return corta(troca(t),t,qB['tro'])
    if t<qB['lua']: return corta(seculo(t),t,C1['b13'])
    if t<C1['b14']: return corta(na_lua(t),t,qB['lua'])
    return corta(aceita(1,t,C1['b14']+.06),t,C1['b14'])
if __name__=='__main__': linha(lambda t:legenda(vaga1b(t),t))
