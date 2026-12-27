# vaga 5: eremita de jardim
from cap4 import *
C5={k:ini(k) for k in(f'f{i}' for i in range(1,15))}; C5['fim']=ini('g1')
A5=qd(pal('f1','essa')-.30); F5=qd(fim('e11')+.36)
def erem(n=1.,**k): return dict(EREM,cresce=n,**k)
def arvore(c,q=(84,160,92),e=1.): c.save(); c.scale(e,e); tubo(c,[(0,0),(-4,-120)],38,(130,88,64),10); [elip(c,x,y,r,r*.9,INK,20) for x,y,r in COPA]; [elip(c,x,y,r,r*.9,q,0) for x,y,r in COPA]; [elip(c,x-r*.2,y-r*.3,r*.4,r*.28,mc(q,(255,255,220),.3),0) for x,y,r in COPA[:3]]; c.restore()
COPA=[(-70,-190,76),(0,-250,90),(76,-190,78),(0,-160,80)]
def cabana(c,ab=0.):   # cabana de palha, porta em x -70..70
    ret(c,-210,-190,420,300,10,(170,122,80),13); [risco(c,[(x,-180),(x,104)],6,(130,90,60)) for x in range(-170,200,48)]; forma(c,[(-290,-170),(-150,-330),(0,-400),(150,-330),(290,-170)],(226,186,100),13,.08,lambda c:[risco(c,[(x,-390),(x*1.7,-170)],6,(186,144,70)) for x in range(-160,180,36)]); ret(c,-78,-100,156,212,30,(50,34,44),11); (ret(c,-78,-100,156*(1-.75*ab),212,14,(120,80,56),9) if ab<1 else None); ret(c,110,-90,64,64,6,(255,226,150),9); risco(c,[(142,-86),(142,-30)],6)
def _jardim():
    s,c=S(); c.set_source(grad(0,0,0,640,(0,(140,206,240)),(1,(226,244,244)))); c.paint(); [elip(c,x+dx,y+dy,r,r*.7,(255,255,255,.85),0) for x,y in((260,120),(1180,90),(1700,170)) for dx,dy,r in((-60,8,44),(0,-10,62),(64,8,46))]
    forma(c,[(-60,520),(400,400),(900,470),(1500,390),(1990,480),(1990,1200),(-60,1200)],(150,206,130),11,.16); ret(c,820,270,330,170,2,(240,226,206),9); forma(c,[(800,276),(985,190),(1170,276)],(150,130,140),9,.02); [ret(c,846+k*62,300,34,50,2,(140,170,200),6) for k in range(5)]; [ret(c,846+k*62,372,34,50,2,(140,170,200),6) for k in range(5)]
    for x,y,e in((120,470,.62),(300,440,.5),(620,450,.42),(1330,430,.46),(1560,420,.55),(1800,460,.66)): c.save(); c.translate(x,y); arvore(c,((84,160,92),(110,176,96))[int(x)%2],e); c.restore()
    forma(c,[(-60,680),(500,600),(1100,650),(1990,590),(1990,1200),(-60,1200)],(116,184,104),11,.16); r=np.random.default_rng(9); [flor(c,r.uniform(20,1900),r.uniform(720,1060),9,((255,255,255),(255,214,90),(240,150,180))[int(r.integers(0,3))],(250,200,80)) for _ in range(34)]; return A(s)[...,:3].copy()
JAR=_jardim()
def anuncio5(t):
    q,m=pal('f1','sumir'),pal('f1','mato')
    def ex(im,t): k=mola(t,m-.3,12,8) if t>m-.3 else 0; return cena(im,((lambda c:rosto(c,t,erem(.5),(0,0),'reta',1.)),1600,520,1.02*k)) if k>0 else im
    return vaga(5,t,A5+.05,[('PERFIL','quer sumir do mundo',q-.05),('MORADIA','uma cabaninha no mato',m-.05),('FOLGA','nenhuma',m+.3)],ex,x=1640 if t<m-.3 else 2300,esc=.74,boca='reta' if t<q else 'sorriso')
def lago(c): elip(c,0,0,250,76,(90,170,214),11); [risco(c,[(x,y),(x+40,y-8),(x+80,y)],6,(190,228,244)) for x,y in((-130,-16),(20,20),(80,-24))]; elip(c,-60,-28,34,20,(255,255,255),7); elip(c,-88,-58,16,15,(255,255,255),7); forma(c,[(-102,-58),(-124,-52),(-102,-48)],(250,160,60),5,.05); elip(c,-91,-61,3,3,INK,0)
def gruta(c): forma(c,[(-190,90),(-180,-40),(-110,-140),(0,-170),(110,-140),(180,-40),(190,90)],(150,150,166),12,.14,lambda c:[elip(c,x,y,r,r*.7,(176,176,192),0) for x,y,r in((-90,-70,40),(60,-100,46),(120,-10,34))]); forma(c,[(-90,90),(-84,-10),(0,-76),(84,-10),(90,90)],(44,36,56),10,.14); [elip(c,s*20,10,9,11,(255,230,120),0) for s in(-1,1)]
def ruina(c): [ (ret(c,x-26,-h,52,h+90,4,(226,220,206),10),ret(c,x-38,-h-24,76,30,4,(236,230,216),9)) for x,h in((-130,150),(0,190),(130,90))]; ret(c,-170,-216,210,30,4,(236,230,216),9); ret(c,-176,80,352,26,4,(210,202,188),9); risco(c,[(120,-60),(140,-30),(126,0)],6,(160,150,140))
def jardim(t):
    T0=C5['f2']; l,g,r,m,q=pal('f2','lago'),pal('f2','gruta'),pal('f2','ruína'),pal('f2','moda'),pal('f2','coisa'); im=JAR.copy(); L=[]
    if t>l-.1: L.append((lambda c:lago(c),470,800,1.05*mola(t,l-.1,12,8)))
    if t>g-.1: L.append((lambda c:gruta(c),1010,690,1.0*mola(t,g-.1,12,8)))
    if t>r-.1: L.append((lambda c:ruina(c),1500,690,1.0*mola(t,r-.1,12,8)))
    im=cena(im,*L) if L else im
    if t>m-.1: im=cena(im,((lambda c:(ret(c,-120,0,240,110,8,(236,230,216),11),ret(c,-146,-30,292,40,8,(246,240,228),10))),1010,850,1.0*mola(t,m-.1,12,8))); im=pop(im,tt('?',230,(255,214,74),17,True),1010,700,t,q-.25,1.,7*math.sin(t*4))
    im=pop(im,tg('INGLATERRA, SÉCULO 18',(60,130,84),50),390,96,t,T0+.3,1.,-2); im=cena(im,((lambda c:pessoa(c,t,HAMIL,(.8,-.1),'sorriso',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(230,40),(290,-50)] if t>l-.3 else None)),150,560,.72),mapa=MD,rim=(255,255,220)); return fecha(im)
DAMA=dict(pele=(240,196,170),cab='peruca',cabq=(250,236,240),roupa=(206,110,150),saia=True,saiaq=(176,80,124),gola='babado')
def leque(c,t): [forma(c,[(0,0),(math.cos(a)*100,math.sin(a)*100),(math.cos(a+.22)*100,math.sin(a+.22)*100)],((250,214,120),(240,150,170))[k%2],6,.03) for k,a in enumerate(np.arange(-2.6,-.6,.22))]
def eremita(t):
    T0=C5['f3']; d,b,c1,v=pal('f3','verdade'),pal('f3','barbudo'),pal('f3','cabaninha'),pal('f3','visita'); im=JAR.copy(); im=leva(im,900,640,1.25); u=mola(t,T0+.08,9,7); im=cena(im,((lambda c:cabana(c,1.)),760,760,1.55*(1+.03*math.exp(-abs(t-c1)*8)))); y=mix(900,560,min(1.03,u)) ; im=cena(im,((lambda c:pessoa(c,t,erem(.55+.25*sm(b-.1,b+.3,t)),(.6 if t>v-.2 else 0,0),'reta' if t<d else 'o',1.,None if t<b-.1 else [(-126,80),(-190,190),(-50,130)],None,suor=0.)),760,y,.80),mapa=MD,rim=(255,255,220))
    if t>v-.5: k=min(1.03,mola(t,v-.5,9,7)); im=cena(im,((lambda c:pessoa(c,t,DAMA,(-.8,0),'o',-1.,[(-126,80),(-200,60),(-150,-60)],[(126,80),(200,190),(110,250)])),1420+700*(1-k),520,.76),((lambda c:pessoa(c,t+1,HAMIL,(-.8,0),'ri',0.,[(-126,80),(-230,100),(-290,60)],[(126,80),(200,190),(110,250)])),1740+700*(1-k),520,.76),mapa=ME,rim=(255,255,220)); im=cena(im,((lambda c:leque(c,t)),1420-150*.76+700*(1-k),520-40,.8,.15*math.sin(t*9)))
    im=pop(im,tt('DE VERDADE',84,(255,214,74),12),760,110,t,d-.1,1-sm(b-.2,b,t),-3); return fecha(im)
def _contrato():
    s,c=papel(720,960,PAPEL,5); ret(c,50,50,620,100,8,CORES[5],10); a=A(s); centro(a,letra('CONTRATO',fonte(SLAB,78),(255,250,236)),360,98); s,c=S(720,960); [ret(c,90,220+k*54,(540,500,520)[k],16,8,(214,200,168),0) for k in range(3)]; [ret(c,90,650+k*54,(540,460)[k],16,8,(214,200,168),0) for k in range(2)]; risco(c,[(90,850),(420,850)],6,(120,100,96)); selo(c,560,840,60,(60,130,84)); return poe_l(a,A(s))
CONT=_contrato()
def hamilton(t):
    T0=C5['f4']; h,a,s1=pal('f4','hamilton'),pal('f4','anos'),pal('f4','sete'); im=JAR.copy(); im=leva(im,985,420,1.7); im=cv2.convertScaleAbs(im,alpha=.92); im=cena(im,((lambda c:pessoa(c,t,HAMIL,(.7,.1),'sorriso' if t<s1 else 'ri',0.,[(-126*1.12,80),(-200,190),(-110,250)],[(126*1.12,80),(230,60),(300,0)])),560,450,.98),mapa=MD,rim=(255,255,220)); im=cola(im,CONT,1330,520,1.*mola(t,T0+.5,10,8),4+1.5*math.sin(t*1.8)); im=pop(im,tg('CHARLES HAMILTON',(60,130,84),54),470,900,t,h-.2,1.,-2); im=pop(im,tt('7 ANOS',138,(196,40,56),0,True),1335,540,t,s1-.08,1.,4); return fecha(move(im,tremor(t,[(s1,16)])))
def nao_corta(t):
    T0=C5['f5']; ca,ba,un=pal('f5','cabelo'),pal('f5','barba'),pal('f5','unha'); g=sm(T0+.3,C5['f6'],t); im=fundo(CORES[5],.55,760,500); im=cena(im,((lambda c:pessoa(c,t,erem(.15+1.15*g),(.6,-.1),'reta',1.,[(-126,80),(-200,180),(-150,300)],[(126,80),(230,120),(250,10)])),640,500,1.06),mapa=MD,rim=(255,250,220))
    s,c=S(); L=18+90*g; [forma(c,[(640+1.06*(250-22+k*15)-6,500+1.06*-14),(640+1.06*(250-22+k*15)-4+8*math.sin(k+g*3),500-14-L*.6),(640+1.06*(250-22+k*15)+10*math.sin(k*2+g*4),500-14-L),(640+1.06*(250-22+k*15)+7,500+1.06*-14)],(250,240,214),6,.12) for k in range(4)]; im=poe(im,A(s))
    for k,(q,f) in enumerate(((ca,tesoura),(ba,navalha),(un,cortador))):
        if t>q-.35: im=cena(im,((lambda c,f=f:f(c)),1330+(k%2)*300,230+k*270,1.15*mola(t,q-.35,13,8),.1*math.sin(t*4+k))); im=xis(im,1330+(k%2)*300,230+k*270,t,q,.92)
    return fecha(im)
CRIADO=dict(pele=(222,164,124),cab='curto',cabq=(84,54,40),roupa=(70,70,96),botoes=OURO,gola='branca',calca=(60,56,80))
def nao_fala(t):
    T0=C5['f6']; p,tr_,pa,em=pal('f6','propriedade'),pal('f6','troca'),pal('f6','palavra'),pal('f6','empregados'); im=JAR.copy(); im=leva(im,900,680,1.2)
    if t<tr_-.45:
        im=cena(im,((lambda c:cabana(c,1.)),480,760,1.25)); x=mix(620,1080,sm(T0+.2,p-.1,t)); im=cena(im,((lambda c:pessoa(c,t,erem(.8),(.8,0),'reta',0.,marcha=t if t<p-.1 else 0.)),x,560-(14*abs(math.sin(t*9)) if t<p-.1 else 0),.72),mapa=MD,rim=(255,255,220)); s,c=S(); [ret(c,1230+k*92,560,30,380,6,(236,230,216),10) for k in range(8)]; [forma(c,[(1226+k*92,562),(1245+k*92,520),(1264+k*92,562)],(236,230,216),9,.03) for k in range(8)]; [ret(c,1200,y,800,28,4,(236,230,216),9) for y in(640,820)]; im=poe(im,A(s)); im=pop(im,tg('SAÍDA PROIBIDA',(214,60,66),60),1520,440,t,p-.35,1.,-3); return fecha(im)
    im=cena(im,((lambda c:pessoa(c,t,CRIADO,(.8,0),'fala' if t<pa+.3 else 'medo',-1.,[(-126,80),(-200,190),(-110,250)],[(126,80),(220,150),(300,110)])),560,470,.90),((lambda c:pessoa(c,t,erem(.8),(-.7,.0),'reta',1.,[(-126,80),(-200,60),(-30,-80)],[(126,80),(190,190),(90,250)])),1360,470,.90),mapa=MD,rim=(255,255,220)); im=solto(im,lambda c:(ret(c,560+300*.9-90,470+96*.9-8,190,20,8,(200,206,226),9),CF.caneca(c,560+300*.9,470+20*.9,.55,t)))
    im=pop(im,bl(['Bom dia!'],56,rabo=-1),760,130,t,tr_-.4,1-.0,3); im=pop(im,bl(['. . .'],72,rabo=-1),1640,170,t,pa-.1,1.,0) if t>pa-.1 else im; return fecha(im)
def em_troca(t):
    T0=C5['f7']; it=[pal('f7','comida'),pal('f7','bíblia'),pal('f7','par'),pal('f7','ampulheta')]; te=pal('f7','tempo'); ps=pal('f7','pra')
    im=np.full((H,W,3),(60,70,96),np.uint8); s,c=S(); c.set_source(grad(0,0,0,H,(0,(150,112,84)),(1,(100,70,62)))); c.paint(); [risco(c,[(x,0),(x,760)],7,(120,86,66)) for x in range(40,W,120)]; ret(c,-40,760,2000,60,10,(196,146,96),12); ret(c,-40,820,2000,300,0,(140,96,70),0); im=A(s)[...,:3].copy(); im=cv2.add(im,HZ)
    im=cena(im,((lambda c:pessoa(c,t,dict(erem(.9),oculos=t>it[2]),(.7,.2) if t<te-.3 else (.6,.5),'sorriso' if t<it[3] else 'reta',0. if t<it[3] else 1.,so_cima=True)),420,430,.96),mapa=MD,rim=(255,226,170)); im=solto(im,lambda c:(ret(c,-40,760,2000,60,10,(196,146,96),12),cor(c,(140,96,70)),c.rectangle(0,826,W,300),c.fill())); L=[]
    if t>it[0]-.1: L.append(((lambda c:(elip(c,0,20,130,30,(236,236,246),9),pao(c,.62) or None,elip(c,60,-20,30,26,(214,60,60),8))),900,720,1.*mola(t,it[0]-.1,13,8)))
    if t>it[1]-.1: L.append(((lambda c:(ret(c,-80,-110,160,220,10,(96,52,60),11),ret(c,-64,-94,16,188,4,(130,80,84),0),ret(c,-8,-60,18,96,3,OURO,5),ret(c,-32,-36,66,18,3,OURO,5))),1160,650,1.*mola(t,it[1]-.1,13,8)))
    if t>it[3]-.1: e=1.+1.1*sm(ps-.1,ps+.4,t); L.append(((lambda c:ampulheta(c,.06+.10*lin(it[3],C5['f8'],t))),mix(1560,1500,sm(ps-.1,ps+.4,t)),mix(600,400,sm(ps-.1,ps+.4,t)),e*mola(t,it[3]-.1,13,8)))
    im=cena(im,*L) if L else im; im=pop(im,tt('ÓCULOS',60,(255,255,255),10),420,150-90+0,t,it[2]-.05,1-sm(it[3]-.3,it[3]-.1,t),-3); return fecha(im)
HZ=halo(1200,420,900,(255,200,120),.30)
def fortuna(t):
    T0=C5['f8']; f,m,d,n,de=pal('f8','fortuna'),pal('f8','mais'),pal('f8','dólares'),pal('f8','nada'),pal('f8','desistisse'); v=1-sm(de+.2,n-.05,t); im=fundo((60,130,84) if t<de-.2 else (90,90,110),.55,960,560); ab=mola(t,f-.25,10,7) if t>f-.25 else 0; ab=ab if t<n-.02 else 1.
    im=cena(im,((lambda c:bau(c,max(0.,min(1.1,ab)),v if ab>.3 else 0.)),960,720,1.75)); s,c=S()
    if f<t<de: [elip(c,960+(k*173%700)-350,560-((t*260+k*97)%520),16,16,OURO,6) for k in range(12)]
    im=poe(im,A(s)); im=pop(im,tt('700 LIBRAS',150,(255,214,74),17,True),960,170,t,f-.1,1-sm(de-.1,de+.1,t),-2); im=pop(im,tg('MAIS DE 100 MIL DÓLARES HOJE',(40,150,90),54),960,320,t,m-.1,1-sm(de-.1,de+.1,t),1)
    if t>n-.05: x=960+120*math.sin(t*3); y=520-120*(t-n)-30*math.sin(t*7); im=solto(im,lambda c:([forma(c,[(x,y),(x+s_*46,y-34-16*math.sin(t*22)),(x+s_*52,y+14),(x+s_*10,y+18)],(226,214,196),6,.16) for s_ in(-1,1)],elip(c,x,y+4,7,18,(120,100,96),5))); im=pop(im,tt('NADA.',190,(255,255,255),18,True),960,190,t,n-.03,1.,3)
    return fecha(pp(im,t,1660,1000,.5,'sorriso' if t<de else 'o' if t>n else 'reta','esq'))
def _cal7():
    s,c=papel(1300,820,PAPEL,4); ret(c,50,40,1200,90,8,CORES[5],10); a=A(s); centro(a,letra('7 ANOS, SEMANA POR SEMANA',fonte(SLAB,52),(255,250,236)),650,84); s,c=S(1300,820); [ret(c,76+(k%52)*22.2,170+(k//52)*86,17,68,3,(226,212,180),0) for k in range(364)]; return poe_l(a,A(s))
CAL7=_cal7()
def aguentou(t):
    T0=C5['f9']; q=pal('f9','quanto'); a=pal('f9','aceitou'); im=JAR.copy(); im=leva(im,900,640,1.25)
    if t<q-.35: im=cena(im,((lambda c:cabana(c,1-sm(a+.3,a+.6,t)*0)),1180,770,1.55)); x=mix(200,1180,sm(T0,a+.25,t)); e=1-.35*sm(a-.1,a+.3,t); im=cena(im,((lambda c:pessoa(c,t,ERE0,(.8,0),'ri',0.,marcha=t)),x,520-(14*abs(math.sin(t*9))),.80),mapa=MD,rim=(255,255,220)) if t<a+.32 else im; im=cena(im,((lambda c:mala(c)),x+170,760,1.1)) if t<a+.32 else im; return fecha(pop(im,tt('TCHAU, MUNDO!',74,(255,255,255),12),960,110,t,a-.2,1.,-3))
    im=fundo(CORES[5],.55,960,520); im=cola(im,CAL7,960,500,1.02*mola(t,q-.33,9,8),0); im=pop(im,tt('?',300,(255,214,74),20,True),1640,300,t,q-.1,1.,8*math.sin(t*5)); return fecha(im)
ERE0=dict(pele=(206,150,116),cab='curto',cabq=(110,90,80),roupa=(140,112,84),tunica=True,calca=(206,150,116),sapato=(120,80,60))
def tres(t):
    T0=C5['f10']; im=fundo(CORES[5],.55,960,520); im=cola(im,CAL7,960,500,1.02,0); s,c=S(); X0,Y0=960-650*1.02,500-410*1.02
    for k in range(3):
        if t>T0+.10+.14*k: ret(c,X0+(76+k*22.2)*1.02,Y0+170*1.02,17,69,3,(214,46,58),4)
    im=poe(im,A(s)); im=pop(im,tt('3 SEMANAS',210,(255,214,74),20,True),1010,560,t,pal('f10','semanas')-.10,1.,-4); return fecha(move(im,tremor(t,[(pal('f10','semanas')-.04,30)])))
def _bar():
    s,c=S(); c.set_source(grad(0,0,0,H,(0,(130,84,60)),(1,(80,50,48)))); c.paint(); [risco(c,[(x,0),(x,760)],7,(104,66,52)) for x in range(30,W,110)]; [ret(c,900,y,900,28,4,(160,104,70),9) for y in(210,370)]; r=np.random.default_rng(3); [(ret(c,930+k*70,y-90,36,90,8,((90,140,90),(170,90,70),(90,110,160),(200,160,80))[k%4],7),ret(c,942+k*70,y-120,12,34,3,((90,140,90),(170,90,70),(90,110,160),(200,160,80))[k%4],6)) for y in(210,370) for k in range(12)]; ret(c,-40,760,2000,56,10,(190,124,80),12); ret(c,-40,816,2000,300,0,(120,76,60),0); [ret(c,40+k*300,850,240,230,8,(104,64,54),8) for k in range(7)]; return A(s)[...,:3].copy()
BAR=cv2.add(_bar(),halo(960,300,1100,(255,190,110),.30))
def bar(t):
    T0=C5['f11']; b=pal('f11','bar'); im=BAR.copy(); im=cena(im,*[((lambda c,k=k:pessoa(c,t+k,GENTE9[k],(.7 if x<960 else -.7,.1),'ri',0.,[(-126,80),(-210,40),(-190,-60-20*math.sin(t*9+k))],[(126,80),(200,190),(110,240)],so_cima=True)),x,560,.72) for k,x in enumerate((210,520,1420,1730))],mapa=MD,rim=(255,214,150)); im=cena(im,((lambda c:pessoa(c,t,dict(ERE0,barba='curta'),(0,-.1),'ri',0.,[(-126,80),(-210,190),(-150,260)],[(126,80),(230,60),(210,-90-26*abs(math.sin(t*6)))],so_cima=True)),960,500,.94),mapa=MD,rim=(255,214,150)); im=cena(im,((lambda c:cerveja(c,1.,t)),960+262*.94,500-(130+26*abs(math.sin(t*6)))*.94,.92,.1*math.sin(t*6))); im=solto(im,lambda c:(ret(c,-40,760,2000,56,10,(190,124,80),12),cor(c,(120,76,60)),c.rectangle(0,822,W,300),c.fill())); im=pop(im,tg('DIZEM',(214,60,66),70),330,130,t,T0+.1,1.,-4); im=pop(im,tt('SAÚDE!',110,(255,214,74),14,True),960,110,t,b-.1,1.,3); return fecha(im)
def boneco(c,t,mexe=1.):   # eremita de corda
    P=dict(EREM,pele=(222,184,140),cresce=.6); b=mexe*max(0,math.sin(t*9)); c.save(); c.translate(-170,190); c.rotate(t*3*mexe); [elip(c,s*34,0,30,20,(200,170,90),9) for s in(-1,1)]; c.restore(); tubo(c,[(-170,190),(-120,190)],16,(200,170,90),7); pessoa(c,round(t*4)/4,P,(round(math.sin(t*2))*.8,0),'reta',0.,[(-126,80),(-200,150+30*round(math.sin(t*4))),(-190,40-60*round(math.sin(t*4))*mexe)],[(126,80),(190,190),(90,250)])
    [risco(c,[(s*34,-96),(s*34,-20)],7) for s in(-1,1)]; ret(c,-34,-78+16*b,68,34,4,(222,184,140),7); elip(c,0,-62,24,6+8*b,(120,20,48),5); [elip(c,x,y,9,9,(170,176,196),5) for x,y in((-126,84),(126,84),(-60,300),(60,300))]
def trocado(t):
    T0=C5['f12']; co,b,l,m,f=pal('f12','cochilava'),pal('f12','boneco'),pal('f12','lugar'),pal('f12','mexia'),pal('f12','falava'); im=JAR.copy(); im=leva(im,900,680,1.2); im=cena(im,((lambda c:cabana(c,1.)),1330,760,1.35)); u=sm(b-.55,b-.1,t); v=sm(b-.25,b+.25,t); 
    if u<1: x=mix(760,-500,u); im=cena(im,((lambda c:pessoa(c,t,erem(.8),(0,0),'ronca',0.,pisca=1.,gira=.14*math.sin(t*1.6))),x,520+10*math.sin(t*1.6),.82,-.25*u),mapa=MD,rim=(255,255,220)); im=solto(im,lambda c:(tubo(c,[(x-90,620),(-200,560)],20,(150,100,66),9),c.new_path(),c.arc(x-60,600,60,1.6,4.7),cor(c,INK),c.set_line_width(34),c.stroke(),c.new_path(),c.arc(x-60,600,60,1.6,4.7),cor(c,(150,100,66)),c.set_line_width(18),c.stroke())) if t>b-.8 else im
    if co-.2<t<b-.6: im=pop(im,tt('Z z z',80,(210,226,255),12),930,150,t,co-.2,1.,5)
    if v>0: im=cena(im,((lambda c:boneco(c,t,1. if t>m-.15 else 0.)),mix(2300,760,v),520,.82),mapa=MD,rim=(255,255,220))
    im=pop(im,tg('BONECO',(214,60,66),58),760,930,t,l-.1,1-sm(m-.1,m+.1,t),-3); im=pop(im,bl(['Boa tarde,','visita!'],52,rabo=-1),1060,170,t,f-.1,1.,3); im=pop(im,tg('HAWKSTONE PARK',(60,130,84),46),300,96,t,T0+.4,1.,-2); return fecha(im)
def maquina(t):
    T0=C5['f13']; g,m=pal('f13','gente'),pal('f13','máquina'); im=JAR.copy(); im=leva(im,900,680,1.2); im=cena(im,((lambda c:boneco(c,t,1.)),1360,470,.90),mapa=MD,rim=(255,255,220)); im=cena(im,((lambda c:(ret(c,-150,-96,300,190,14,(250,240,214),11),ret(c,-150,-96,300,60,14,CORES[5],10))),1360,820,1.)); im=cola(im,tt('FUNCIONÁRIO',36,(255,255,255),0),1360,754,1.,0); im=cola(im,tt('DO MÊS',62,INK,0),1360,844,1.,0); x=mix(760,420,sm(T0,T0+1.6,t)); im=cena(im,((lambda c:pessoa(c,t,erem(.8),(-.2,.6),'medo' if t>m-.2 else 'reta',-1.,[(-126,80),(-190,190),(-90,250)],[(126,80),(200,200),(170,310)])),x,510,.84),((lambda c:mala(c)),x+160,800,1.05),mapa=MD,rim=(255,255,220)); im=pop(im,tt('DEMITIDO',110,(255,255,255),14,True),x+30,120,t,g-.1,1.,-4); return fecha(pp(im,t,x+400,1000,.46,'reta','esq'))
def unha_(c,x,y,w,L,cu):   # unha que cresce para cima e enrola
    a,px,py=-math.pi/2,x,y; Q=[]; n=26
    for i in range(n+1): Q.append((px,py,a,w*(1-.45*(i/n)**1.5))); a+=cu*(L/420.)*(i/n)*.30; px+=math.cos(a)*L/n; py+=math.sin(a)*L/n
    E=[(p+math.sin(a_)*w_/2,q-math.cos(a_)*w_/2) for p,q,a_,w_ in Q]; D=[(p-math.sin(a_)*w_/2,q+math.cos(a_)*w_/2) for p,q,a_,w_ in Q]; forma(c,E+D[::-1],(250,240,210),9,.12)
def pe_(c,L,t):   # pe de frente
    q=(222,164,124); forma(c,[(-330,60),(-300,-190),(-190,-330),(0,-380),(170,-320),(290,-180),(330,40),(300,190),(-300,200)],q,14,.15,lambda c:(cor(c,mc(q,INK,.14)),c.rectangle(170,-420,260,700),c.fill()))
    D=[(-215,110,128,150),(-40,140,82,104),(98,150,72,90),(212,146,62,78),(306,132,52,64)]
    [elip(c,x,y,rx,ry,q,13) for x,y,rx,ry in D[::-1]]
    for k,(x,y,rx,ry) in list(enumerate(D))[::-1]: unha_(c,x,y-ry*.10,rx*1.05,(46+L*(1.,.62,.8,.5,.7)[k])*(1.2 if k==0 else 1.),(1.,-1.,1.2,-1.3,1.4)[k]*(L/300.))
def aceita5(t):
    p=pal('f14','pensa'); u=pal('f14','unha')
    if t<p-.14: return aceita(5,t,C5['f14']+.06)
    im=FUNDO[5].copy(); L=430*sm(u-.45,u+.75,t); return fecha(pp(cena(im,((lambda c:pe_(c,L,t)),960,660,1.12)),t,330,1000,.50,'o','dir'))
def vaga5(t):
    c=C5
    if t<c['f2']: return anuncio5(t)
    for k,f in enumerate((jardim,eremita,hamilton,nao_corta,nao_fala,em_troca,fortuna,aguentou,tres,bar,trocado,maquina),2):
        if t<c[f'f{k+1}']: return corta(f(t),t,c[f'f{k}'])
    return corta(aceita5(t),t,c['f14'])
def quadro5(t): return passagem(t,F5,A5,5,vaga4,vaga5,'Inglaterra, século 18',pal('f1','cinco')) if t<A5+.34 else vaga5(t)
if __name__=='__main__': linha(lambda t:legenda(quadro5(t),t))
