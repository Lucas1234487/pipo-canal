# vaga 3: musico do dentista de rua
from cap2 import *
C3={k:ini(k) for k in(f'd{i}' for i in range(1,13))}; C3['fim']=ini('e1')
A3=qd(pal('d1','precisa')-.30); F3=qd(fim('c12')+.36)
def cavalo(c,t,q=(150,96,64),corre=1.):   # de lado, para a direita; origem = barriga
    f=t*12*corre; tubo(c,[(-150,-60),(-200,-20+10*math.sin(t*6)),(-196,70)],34,mc(q,INK,.45),10)
    for k,(x,s) in enumerate(((-108,1),(-78,-1),(96,1),(126,-1))): a=44*math.sin(f+(0 if s>0 else math.pi)+(k>1)*1.1)*(corre>0); tubo(c,[(x,40),(x+a*.5+(8 if k<2 else 0),120),(x+a,196-14*max(0,math.sin(f+(0 if s>0 else math.pi)))*(corre>0))],36,mc(q,INK,.14 if s<0 else 0),10); elip(c,x+a+6,200-14*max(0,math.sin(f+(0 if s>0 else math.pi)))*(corre>0),26,15,(50,36,40),8)
    forma(c,[(-160,-70),(-60,-96),(80,-92),(160,-70),(166,30),(80,76),(-80,76),(-166,34)],q,11,.16); forma(c,[(80,-80),(150,-220),(200,-250),(226,-200),(176,-60),(150,20)],q,11,.14); b=6*math.sin(f); c.save(); c.translate(206,-236+b); c.rotate(.5); forma(c,[(-60,-50),(20,-56),(120,-30),(150,4),(136,36),(60,40),(-40,40)],q,11,.17,lambda c:(cor(c,mc(q,(255,240,220),.55)),c.new_path(),c.arc(136,8,52,0,7),c.fill())); elip(c,134,0,7,9,INK,0); olho(c,30,-16,18,22,.3,.1,8); forma(c,[(-30,-46),(-24,-96),(2,-52)],q,9,.08); c.restore()
    forma(c,[(196,-290+b),(150,-250),(96,-130),(70,-80),(110,-90),(160,-190),(214,-250+b)],mc(q,INK,.5),9,.17); risco(c,[(262,-196+b),(170,-120),(40,-70)],7,(90,54,44))
def carroca(c,t,placa=None,q=(206,60,62),roda=1.):
    ret(c,-300,-250,600,300,16,q,13); [ret(c,-280+k*96,-230,76,150,6,mc(q,INK,.14),7) for k in range(6)]; forma(c,[(-330,-250),(-300,-330),(300,-330),(330,-250)],(255,226,150),12,.05); [risco(c,[(-300+k*75,-326),(-316+k*79,-254)],6,(214,170,90)) for k in range(1,8)]; ret(c,-320,40,640,34,8,(120,74,56),10)
    for x in(-190,190): elip(c,x,90,92,92,None,34); elip(c,x,90,92,92,None,14,0); cor(c,(236,190,90)); c.new_path(); c.arc(x,90,92,0,7); c.set_line_width(18); c.stroke(); [risco(c,[(x,90),(x+math.cos(a+t*4*roda)*86,90+math.sin(a+t*4*roda)*86)],11,(236,190,90)) for a in np.arange(8)*math.pi/4]; elip(c,x,90,20,20,(120,74,56),8)
def _oeste():
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(120,190,230)),(1,(250,226,180)))); c.paint(); [elip(c,x+dx,y+dy,r,r*.7,(255,255,255,.7),0) for x,y in((420,130),(1440,170)) for dx,dy,r in((-60,8,44),(0,-10,62),(64,8,46))]
    for x,w,h,q,tx in((-60,330,430,(196,130,90),None),(290,300,360,(230,190,130),None),(610,340,460,(150,110,120),None),(970,310,380,(210,150,100),None),(1300,330,440,(130,140,130),None),(1650,340,400,(200,120,90),None)):
        ret(c,x,850-h,w,h+10,2,q,10); ret(c,x-14,850-h-34,w+28,46,4,mc(q,INK,.25),10); [risco(c,[(x+8,y),(x+w-8,y)],4,mc(q,INK,.14)) for y in range(int(880-h),840,34)]; [ret(c,x+w*(.14+.42*i),850-h+50,w*.28,96,4,(255,236,180),8) for i in(0,1)]; ret(c,x+w*.34,850-170,w*.32,170,4,mc(q,INK,.4),9)
    c.rectangle(0,850,W,240); c.set_source(grad(0,850,0,H,(0,(222,178,120)),(1,(170,124,84)))); c.fill(); risco(c,[(-10,850),(W+10,850)],11); r=np.random.default_rng(6); [elip(c,r.uniform(0,W),r.uniform(880,1070),r.uniform(5,16),r.uniform(3,7),(180,134,92),0) for _ in range(60)]; return A(s)[...,:3].copy()
OES=_oeste(); PARK=tag('DENTISTA PARKER',(255,226,150),54,INK)
def _palco():   # palco em cima da carroca
    s,c=S(); ret(c,110,60,1700,760,20,(120,50,70),14); c.rectangle(140,90,1640,700); c.set_source(rgrad(960,420,1000,(0,(170,80,110)),(1,(70,30,70)))); c.fill()
    for s_ in(-1,1):
        for k in range(5): x=960+s_*(820-k*42); ret(c,min(x,x-s_*42)-1,90,46,690,0,((206,48,62),(164,32,52))[k%2],0)
        x=960+s_*610; risco(c,[(x,92),(x-s_*8,440),(x+s_*4,782)],12)
    [forma(c,[(140+k*149,86),(140+k*149+149,86),(140+k*149+130,150),(140+k*149+74,176),(140+k*149+18,150)],((206,48,62),(255,226,150))[k%2],9,.10) for k in range(11)]
    ret(c,70,782,1780,64,8,(196,130,84),13); ret(c,90,846,1740,300,0,(130,76,60),12); [risco(c,[(90+k*158,850),(90+k*158,1090)],7,(100,54,48)) for k in range(1,11)]; [elip(c,150+k*180,814,16,16,(255,236,150),8) for k in range(10)]; return A(s)
PAL=_palco(); PALB=poe(cv2.multiply(OES,(170,170,180,0),scale=1/255.),PAL)
def multidao(c,t,n=9,pula=1.,y=1010,mao=0):   # nucas na frente
    for k in range(n): x=70+k*(1790/(n-1)); q=((70,46,38),(196,140,72),(44,34,40),(150,84,50),(120,112,120))[k%5]; yy=y-22*pula*abs(math.sin(t*6+k*1.3)); R=((90,120,170),(170,90,90),(100,140,100),(150,120,70),(120,90,140))[k%5]; forma(c,[(x-120,yy+150),(x-86,yy+70),(x+86,yy+70),(x+120,yy+150)],R,10,.12); (tubo(c,[(x+90,yy+100),(x+120,yy+10),(x+104,yy-80)],38,R,9),elip(c,x+104,yy-96,24,24,((236,186,156),(150,98,70),(214,154,118))[k%3],8)) if mao and k%2 else None; elip(c,x,yy,78,84,q,10); (ret(c,x-60,yy-150,120,90,10,(60,50,64),9),ret(c,x-96,yy-74,192,20,8,(60,50,64),9)) if k%4==1 else (forma(c,[(x-124,yy-40),(x,yy-76),(x+124,yy-40),(x,yy-16)],(236,206,130),9,.14),forma(c,[(x-60,yy-48),(x-50,yy-110),(x+50,yy-110),(x+60,yy-48)],(236,206,130),9,.14)) if k%4==3 else None
def banda(im,t,xs=(1290,1470,1650),y=560,e=.60,alto=1.,mapa=None): return cena(im,*[((lambda c,k=k:PA.musico(c,(2,1,0)[k],t,alto)),x,y,e) for k,x in enumerate(xs)],mapa=mapa,rim=(255,230,190) if mapa is not None else None)
def corneta(c): tubo(c,[(-150,0),(60,0)],26,OURO,10); tubo(c,[(-100,0),(-104,46),(10,46),(6,0)],16,OURO,8); forma(c,[(50,-16),(150,-76),(172,0),(150,76),(50,16)],OURO,11,.12); [ret(c,-70+k*32,-40,16,36,5,(255,240,180),6) for k in range(3)]; elip(c,-156,0,10,18,OURO,7)
def notas(im,t,x,y,n=5,dx=260,dy=360,e=.9,v=1.): return cena(im,*[((lambda c,k=k:PA.nota_m(c,0,0,1.,.2*math.sin(t*5+k),((255,226,90),(236,96,128),(120,210,236),(150,220,120))[k%4])),x+dx*((k*.37)%1-.5)*1.6+40*math.sin(t*2+k),y-dy*u,e*min(1,u*6)*(1-sm(.75,1,u))+.001) for k in range(n) for u in[(t*.55*v+k/n)%1]])
def anuncio3(t):
    a,b=pal('d1','corneta'),pal('d1','alto')
    def ex(im,t):
        k=mola(t,a-.2,12,8) if t>a-.2 else 0; tr_=6*math.sin(t*60)*(t>b-.1); im=cena(im,((lambda c:corneta(c)),1600+tr_,430,1.35*k,-.28)) if k>0 else im
        if t>b-.15: im=solto(im,lambda c:[(c.new_path(),c.arc(1830,360,90+k_*70+10*math.sin(t*30),-1.0,.45),cor(c,(255,250,236)),c.set_line_width(16),c.stroke()) for k_ in range(3)]); im=notas(im,t,1600,420,4)
        return im
    return vaga(3,t,A3+.05,[('INSTRUMENTO','corneta',a-.05),('VOLUME','o máximo que der',b-.3),('RISCO','alguém ouvir o grito',b+.15)],ex,esc=.60,boca='reta' if t<b else 'o',pula=20*abs(math.sin(t*9)) if t>b else 0)
def chega(t):   # a carroca roda as cidades; o palco abre
    T0=C3['d2']; cr,pa,pl,ba=pal('d2','carroça'),pal('d2','palco'),pal('d2','plateia'),pal('d2','banda')
    if t<pa-.22:
        x=mix(-700,1010,lin(T0,pa,t)); im=move(OES,(-(t-T0)*16,0),1.12,960,900); b=7*abs(math.sin(t*9)); im=cena(im,((lambda c:cavalo(c,t)),x+640,770,1.05),((lambda c:carroca(c,t)),x,790-b,1.06),((lambda c:(PA.dentista(c,t,'ri',(.6,.1)))),x+30,790-b-620,.001)); im=cola(im,PARK,x,640-b,.98,0); im=cena(im,((lambda c:PA.dentista(c,t,'ri',(.7,.1),(190,-20-20*math.sin(t*8)))),x+150,410-b,.44)) if 0 else im
        im=pop(im,tg('ESTADOS UNIDOS, POR VOLTA DE 1900',(226,120,44),46),960,90,t,T0+.35,1.,-1); return fecha(pp(im,t,x-480,1000-14*abs(math.sin(t*10)),.38,'sorriso','dir'))
    ab=sm(pa-.2,pa+.25,t); im=PALB.copy(); s,c=S()
    for s_ in(-1,1): w=mix(610,0,ab); [ret(c,(960+s_*k*w/7-(w/7 if s_<0 else 0))-1,150,w/7+2,632,0,((206,48,62),(164,32,52))[k%2],0) for k in range(7)] if w>8 else None
    l=A(s); im=cena(im,((lambda c:PA.dentista(c,t,'ri',(0,.2),(230,-60-20*math.sin(t*8)))),700,430,.46),mapa=MD,rim=(255,230,190)); im=poe(im,l)
    if t>ba-.3: k=min(1.04,mola(t,ba-.3,10,7)); im=banda(im,t,y=560+500*(1-k)); im=poe_corta(im,PAL,782)
    if t>pl-.15: im=solto(im,lambda c:multidao(c,t,9,1.,1010+300*(1-min(1.03,mola(t,pl-.15,10,7)))))
    if t>ba: im=notas(im,t,1480,420,5)
    return fecha(im)
def poe_corta(im,l,y): im=im.copy(); im[y:]=poe(np.ascontiguousarray(im[y:]),np.ascontiguousarray(l[y:])); return im      # a frente do palco cobre os pes
def _semdor():
    s,c=papel(900,980,(255,236,190),6); ret(c,50,50,800,150,8,(196,44,60),11); a=A(s); centro(a,letra('PARKER',fonte(SLAB,110),(255,250,236)),450,122); centro(a,letra('ARRANCA O SEU DENTE',mont(900,58),INK),450,262); centro(a,letra('SEM DOR',fonte(SLAB,190),(196,44,60)),450,440); centro(a,letra('NENHUMA!',fonte(SLAB,100),INK),450,600); s,c=S(900,980); PA.dente(c,450,790,1.5,0,2); return poe_l(a,A(s))
SDOR=_semdor()
def jura(t):
    T0=C3['d3']; m=pal('d3','meio')
    if t<m-.2: im=fundo((226,120,44),.62,700,520); d=pal('d3','dor'); im=cola(im,SDOR,640,540,.98*mola(t,T0+.02,9,7),-3+1.5*math.sin(t*1.7)); im=cena(im,((lambda c:PA.dentista(c,t,'ri',(-.5,.2),(200,40),(-330,60))),1420,430,.95),mapa=MD,rim=(255,240,200)); return fecha(im) if t<d-.05 else fecha(move(im,(0,0),1+.06*mola(t,d-.05,12,8),640,480))
    im=PALB.copy(); im=cena(im,((lambda c:PA.paciente(c,t,.25,(.7,-.1),1.)),680,500,.62),((lambda c:PA.dentista(c,t,'ri',(-.7,.3),(200,60),(-240,40))),1000,380,.60),mapa=MD,rim=(255,230,190)); im=cena(im,((lambda c:PA.alicate(c,1000-240*.60,380+60*.60,2.2,.25,.42)),0,0,1.)); im=banda(im,t,(1360,1500,1640),570,.50,.0); im=poe_corta(im,PAL,782); im=solto(im,lambda c:multidao(c,t,9,.5)); return fecha(im)
def entra(t):
    T0=C3['d4']; v,d=pal('d4','você'),pal('d4','doía')
    if t<pal('d4','porque')-.14:
        im=PALB.copy(); im=leva(im,1250,480,1.5); im=banda(im,t,(520,1440),620,1.05,0.) if 0 else im; im=cena(im,((lambda c:PA.musico(c,1,t*.3,0.)),400,600,1.05),((lambda c:PA.musico(c,0,t*.3,0.)),1540,600,1.05),mapa=MD,rim=(255,230,190)); s,c=S(); k=mola(t,v-.3,11,7); [c.set_dash([34,26])]; ret(c,790,300,360,560,30,None,0); c.new_path(); c.rectangle(800,300,340,560); cor(c,(255,214,74)); c.set_line_width(14); c.stroke(); c.set_dash([]); im=poe(im,A(s)); im=cena(im,((lambda c:corneta(c)),970,520+12*math.sin(t*4),1.0,-.2)); im=pop(im,tg('SUA VAGA',(214,60,66),64),970,230,t,v-.3,1.,-3); im=pp(im,t,970,880,.46,'sorriso','cima'); return fecha(im)
    im=fundo((150,40,70),.30,960,480); z=sm(d-.12,d+.02,t); im=cena(im,((lambda c:PA.paciente(c,t,.2+.8*z,(0,-.4),1.)),960,mix(640,700,z),mix(1.25,1.65,z)),mapa=MD,rim=(255,220,200)); s,c=S(); [elip(c,960+s_*(250+180*u),420+120*u-160*math.sin(math.pi*u),16,24,(150,226,255),7) for s_ in(-1,1) for u in[(t*1.1+(.4 if s_>0 else 0))%1]] if t>d else None; im=poe(im,A(s)); im=move(im,tremor(t,[(d,24)])); return fecha(pop(im,tt('DOÍA.',170,(255,255,255),18,True),1560,220,t,d,1.,5))
def pisa(t):
    T0=C3['d5']; p,s_,b=pal('d5','pé'),pal('d5','sinal'),pal('d5','banda'); den=pal('d5','dentista'); g=pal('d5','gritar')
    if t<den-.12:
        u=sm(T0+.3,g+.4,t); im=fundo((96,60,120),.30,960,480); im=cena(im,((lambda c:PA.paciente(c,t,u,(0,-.6),1.)),760,660,1.42),mapa=MD,rim=(255,220,200)); s,c=S(); ret(c,1450,170,120,680,30,(44,34,70),12); ret(c,1462,182+656*(1-u),96,656*u,20,mc((250,200,80),(230,50,60),u),0); [risco(c,[(1450,170+k*136),(1490,170+k*136)],8) for k in range(1,5)]; im=poe(im,A(s)); return fecha(cola(im,tt('GRITO',76,(255,255,255),12),1510,104,1.,0))
    if t<b-.25:   # o sapato
        im=PALB.copy(); im=leva(im,960,800,1.7); lev=sm(den,p-.12,t)*(1-sm(p-.06,p,t)); s,c=S(); c.rectangle(0,700,W,400); c.set_source(grad(0,700,0,H,(0,(206,140,92)),(1,(140,84,64)))); c.fill(); risco(c,[(-10,700),(W+10,700)],13); [risco(c,[(k*300-60,706),(k*380-240,1090)],7,(160,100,72)) for k in range(8)]; elip(c,900,740,300-120*lev,26,(60,30,50,.4),0); c.save(); c.translate(860,700-230*lev); c.rotate(-.16*lev); tubo(c,[(-66,-1100),(-50,-120)],190,(60,50,84),14); forma(c,[(-170,-150),(60,-150),(120,-90),(300,-60),(350,0),(340,34),(-170,34)],(44,30,44),14,.14,lambda c:(cor(c,(250,246,236)),c.new_path(),c.arc(20,-160,90,0,7),c.fill())); ret(c,-176,24,530,26,6,(100,60,50),9); c.restore(); im=poe(im,A(s))
        if t>=p: d=t-p; im=solto(im,lambda c:[risco(c,[(1000+x*(260+300*min(1,d*4)),730-abs(y)*0-y*60*min(1,d*4)),(1000+x*(330+360*min(1,d*4)),730-y*90*min(1,d*4))],15,(255,236,170)) for x,y in((-1,0),(-.9,1.6),(1,0),(.9,1.6))]) if d<.35 else im; im=pop(im,tt('TUM!',210,(255,214,74),18,True),1450,300,t,p,1.,-7); im=move(im,tremor(t,[(p,34)]))
        return fecha(im)
    im=fundo((214,140,40),.45,960,560); k=1.+.5*sm(b,pal('d5','alto')+.2,t); im=banda(im,t*k,(420,960,1500),640,1.10,1.,MD); im=cola(im,tt('AAAAAI',74,(255,255,255),10),960,130,.55+.05*math.sin(t*30),0) if t>b else im; im=notas(im,t,500,620,5,500,560,1.6); im=notas(im,t+.4,1400,620,5,500,560,1.6); a_=pal('d5','alto'); im=move(im,(7*math.sin(t*50),6*math.cos(t*47))) if t>a_-.1 else im; return fecha(im)
GENTE9=[dict(pele=(236,186,156),cab='curto',cabq=(150,84,50),chapeu='palha',roupa=(120,150,190),colete=(90,80,90),calca=(84,76,96)),dict(pele=(150,98,70),cab='coque',cabq=(46,34,40),roupa=(200,110,90),saia=True,saiaq=(150,70,70)),dict(pele=(214,154,118),cab='curto',cabq=(70,46,38),chapeu='cartola',chapq=(60,50,64),roupa=(96,84,110),barba='bigode',calca=(70,60,80)),dict(pele=(240,194,166),cab='tranca',cabq=(200,140,70),roupa=(110,160,120),saia=True,saiaq=(80,120,90)),dict(pele=(196,136,100),cab='curto',cabq=(120,80,50),chapeu='boina',chapq=(150,110,80),roupa=(230,200,150),calca=(110,80,70))]
def festa(t):
    T0=C3['d6']; f,e=pal('d6','festa'),pal('d6','entrava'); fi=pal('d6','fila')
    if t<e-.15:
        im=move(OES,(0,0),1.10,960,800); dan=t>pal('d6','ouvia',1)-.3 if 0 else True; im=cena(im,*[((lambda c,k=k:pessoa(c,t+k*.4,GENTE9[k],(.5*math.sin(t*3+k),-.5),'ri' if t>f-.4 else 'sorriso',0.,[(-126,80),(-210,20-30*math.sin(t*9+k)),(-190,-110-40*math.sin(t*9+k))],[(126,80),(210,20+30*math.sin(t*9+k)),(190,-110+40*math.sin(t*9+k))],marcha=t+k,gira=.10*math.sin(t*9+k))),x,520-34*abs(math.sin(t*9+k)),.74) for k,x in enumerate((230,590,960,1330,1690))],mapa=MD,rim=(255,240,200))
        im=notas(im,t,960,520,8,1500,460,1.4); im=pop(im,tt('AAI!',70,(255,255,255),10),1700,120,t,T0+.4,1-sm(f-.5,f-.2,t),6); im=xis(im,1700,120,t,pal('d6','grito')-.1,.62*(1-sm(f-.5,f-.2,t))) if t<f-.2 else im; im=pop(im,tt('FESTA!',150,(255,214,74),16,True),960,120,t,f-.08,1.,-3); return fecha(im)
    im=OES.copy(); u=t-e; im=cena(im,*[((lambda c,k=k:pessoa(c,t+k,GENTE9[k%5],(.9,0),'ri' if k%2 else 'sorriso',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(190,190),(90,250)],marcha=t if u<.7 else 0.)),180+k*250+mix(-500,0,sm(0,.7,u)),540-(12*abs(math.sin(t*9+k)) if u<.7 else 0),.66) for k in range(6)],mapa=MD,rim=(255,240,200)); im=cena(im,((lambda c:(ret(c,-14,0,28,460,6,(150,100,66),9))),1740,440,1.)); im=pop(im,tg('FILA',(214,60,66),92),1740,400,t,fi-.25,1.,3); return fecha(im)
def colar(t):
    T0=C3['d7']; d,a,s_=pal('d7','dizia'),pal('d7','arrancado'),pal('d7','só'); im=fundo((112,62,150),.45,760,480); z=1.+.12*sm(T0,d,t); im=cena(im,((lambda c:PA.dentista(c,t,'ri',(0,.3),(200,200),(-200,200),0.,True)),700,470,1.30*z),mapa=MD,rim=(255,240,200)); n=int(357*sm(d-.1,a+.5,t))
    if t>d-.15: im=cola(im,tt(str(n),250,(255,214,74),20,True),1420,400,1.+.1*math.exp(-max(0,t-a-.5)*7)*(t>a+.5),-3); im=pop(im,tt('DENTES NUM DIA',64,(255,255,255),11),1420,590,t,d,1.,-3); im=pop(im,tg('DIZIA ELE',(214,60,66),54),1420,720,t,s_-.1,1.,3)
    s,c=S(); [PA.dente(c,1080+(k*137%800),(-80+((t*340+k*171)%1240)),.62,t*3+k) for k in range(8)] if t>a-.3 else None; im=poe(im,A(s)); return fecha(im)
JUIZ=dict(pele=(226,170,140),cab='peruca',cabq=(240,238,244),roupa=(50,44,66),gola='branca',larg=1.2,oculos=True)
def martelo(c): ret(c,-10,-10,20,190,8,(150,100,66),9); ret(c,-74,-70,148,76,14,(170,112,70),10); [ret(c,x,-74,16,84,4,OURO,6) for x in(-62,46)]
def juiz(t):
    T0=C3['d8']; a,p,n=pal('d8','acusaram'),pal('d8','propaganda'),pal('d8','podia'); en=pal('d8','enganosa'); im=fundo((90,80,130),.35,960,430); im=cola(im,SDOR,470,470,.74,-4); im=cena(im,((lambda c:pessoa(c,t,JUIZ,(-.7,.3),'fala' if t<n+.4 else 'brava',1.,[(-126*1.2,80),(-250,60),(-280,-60)],[(126*1.2,80),(230,150),(200,40-120*max(0,math.sin((t-T0)*4)))],so_cima=True)),1360,470,1.0),mapa=MD,rim=(255,236,210)); hit=[en,n-.02]; k=max([x for x in hit if t>=x-.25],default=None); g=0.
    if k: g=1.1*(1-sm(k-.12,k,t)) if t<k else .0
    s,c=S(); ret(c,980,840,900,300,10,(130,80,60),13); ret(c,950,820,960,44,12,(170,112,76),11); c.save(); c.translate(1640,800); c.rotate(.9*(1-g)-1.5 if k else -.9); c.translate(0,-170); martelo(c); c.restore(); im=poe(im,A(s))
    im=bate_(im,cb('ENGANOSA',(214,40,50),120),480,380,t,en,1.,-12); im=bate_(im,cb('PROIBIDO',(214,40,50),120),470,690,t,n,1.,6); im=move(im,tremor(t,[(h,20) for h in hit])); return fecha(im)
def _reg():
    s,c=papel(1180,860,PAPEL,14); ret(c,60,60,1060,110,8,(70,90,120),10); [ret(c,90,560+k*70,(980,860,700)[k],18,8,(214,200,168),0) for k in range(3)]; risco(c,[(90,470),(1090,470)],6,(150,130,110)); a=A(s); centro(a,letra('REGISTRO CIVIL',fonte(SLAB,66),(255,250,236)),590,112); esq(a,letra('NOME:',mont(900,44),(70,90,120)),90,250); return a
REGI=_reg()
def nome(t):
    T0=C3['d9']; m,s_,d=pal('d9','mudou'),pal('d9','sem'),pal('d9','parker'); im=fundo((60,120,140),.50,760,520); im=cola(im,REGI,740,520,1.*mola(t,T0+.02,10,8),-2)
    if t>T0+.25: im=pop(im,tt('EDGAR PARKER',96,INK,0),640,470,t,T0+.25,1.,-2) if t<s_-.12 else im
    if m<=t<s_-.12: u=lin(m,m+.3,t); im=solto(im,lambda c:(risco(c,[(250,484),(250+790*u,484-28*u)],30,INK),risco(c,[(250,484),(250+790*u,484-28*u)],16,(214,50,60))))
    if t>=s_-.12: im=pop(im,tt('SEM DOR PARKER',94,(196,40,56),0),680,466,t,s_-.12,1.,-2)
    im=bate_(im,cb('1915',(20,130,74),120),1050,800,t,d+.1,1.,-10); im=cena(im,((lambda c:PA.dentista(c,t,'ri' if t>s_-.2 else 'o',(-.8,.1),(200,-10 if t>s_ else 150),(-150,316))),1600,430,.86),mapa=ME,rim=(255,240,200)); return fecha(move(im,tremor(t,[(d+.18,18)])))
ASS=letra('Sem Dor Parker',fonte('PlayfairDisplay-Italic.ttf',130),(40,72,196),3,0,) if 0 else letra('Sem Dor Parker',fonte('PlayfairDisplay-Italic.ttf',130),(40,72,196),2,(40,72,196))
def assina(t):
    T0=C3['d10']; a,m=pal('d10','assinatura'),pal('d10','mais'); im=fundo((226,120,44),.55,560,520); im=cola(im,SDOR,560,520,.92,-3); u=lin(a-.1,a+.6,t); im=cola(im,tt('PARKER',10,(0,0,0),0),0,0,.01) if 0 else im
    if t>a-.1:
        m_=ASS.copy(); w_=int(m_.shape[1]*u); m_[:,w_:]=0; im=cola(im,m_,560,880,.86,-5); im=cena(im,((lambda c:pena(c)),560+(w_-ASS.shape[1]/2)*.86,880+30*math.sin(t*24)-(w_-ASS.shape[1]/2)*.075,1.2)) if u<1 else im
    im=cena(im,((lambda c:pessoa(c,t,JUIZ,(-.8,.1),'brava' if t<a else 'o',1. if t<a else -1.,[(-150,80),(-200,60),(-120,-60)] if t>a+.1 else None,[(150,80),(200,60),(120,-60)] if t>a+.1 else None)),1440,430,1.0),mapa=ME,rim=(255,240,200)); im=pop(im,tg('É A ASSINATURA DELE',(40,150,90),54),1420,900,t,a+.15,1.,-2); return fecha(im)
def regra_banda(t):
    T0=C3['d11']; r,o,cu,su=pal('d11','regra'),pal('d11','ouvir'),pal('d11','culpa'),pal('d11','sua'); g=pal('d11','grito')
    if t<g-.12: im=PALB.copy(); im=leva(im,960,470,1.12); im=banda(im,t,(470,960,1450),560,.92,1.,MD); im=notas(im,t,960,460,7,1300,360,1.3); im=pop(im,tg('EMPREGO GARANTIDO',(40,150,90),60),960,110,t,pal('d11','garantido')-.2,1-sm(r-.3,r-.15,t),-2); im=pop(im,tg('REGRA ÚNICA: NINGUÉM OUVE O GRITO',(214,60,66),52),960,110,t,r-.1,1.,1); return fecha(im)
    im=PALB.copy(); im=leva(im,960,470,1.12); im=cena(im,((lambda c:PA.musico(c,1,0.,0.)),340,600,.86),((lambda c:PA.musico(c,0,0.,0.)),1580,600,.86),mapa=MN); im=pop(im,tt('AAAAAAI!',170,(255,255,255),18,True),960,190,t,g-.05,1.,3*math.sin(t*30)*math.exp(-(t-g)*3)); s,c=S(); c.set_source(rgrad(960,640,900,(0,(255,240,190,.45)),(.4,(255,240,190,.12)),(1,(10,6,30,.55)))); c.paint(); im=poe(im,A(s)); z=1+.25*sm(cu-.2,su+.2,t); im=pp(im,t,960,940+60*(z-1),.74*z,'o','camera'); im=cena(im,((lambda c:corneta(c)),1130,760,.80,.9)); return fecha(im)
def vaga3(t):
    c=C3
    for k,f in zip(('d2','d3','d4','d5','d6','d7','d8','d9','d10','d11','d12'),(anuncio3,chega,jura,entra,pisa,festa,colar,juiz,nome,assina,regra_banda)):
        if t<c[k]: return f(t) if f is anuncio3 else corta(f(t),t,c['d'+str(int(k[1:])-1)])
    return corta(aceita(3,t,c['d12']+.06),t,c['d12'])
def quadro3(t): return passagem(t,F3,A3,3,vaga2,vaga3,'Estados Unidos, 1900',pal('d1','três')) if t<A3+.34 else vaga3(t)
if __name__=='__main__': linha(lambda t:legenda(quadro3(t),t))
