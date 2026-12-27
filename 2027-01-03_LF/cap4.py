# vaga 4: farejador de cafe
from cap3 import *
from cap0 import _rua
from cap1 import _preco
C4={k:ini(k) for k in(f'e{i}' for i in range(1,12))}; C4['fim']=ini('f1')
A4=qd(pal('e1','requisito')-.30); F4=qd(fim('d12')+.36)
def anuncio4(t):
    r,n=pal('e1','requisito'),pal('e1','nariz')
    def ex(im,t): k=mola(t,n-.2,12,8) if t>n-.2 else 0; return cena(im,((lambda c:CF.narigao(c,-70,0,1.,t,.5+.5*math.sin(t*9))),1610,400,-1.45*k if k>0 else .001)) if k>0 else im
    return vaga(4,t,A4+.05,[('REQUISITO','ter nariz',n-.05),('SALÁRIO','1/4 de cada multa',n+.25),('RISCO','porta na cara',n+.5)],ex,esc=.60,boca='reta' if t<n else 'o')
def navio(c,t): b=.04*math.sin(t*2.2); c.save(); c.rotate(b); tubo(c,[(-20,60),(-20,-330)],22,(130,84,60),10); forma(c,[(-4,-310),(150,-200),(170,-60),(-4,-30)],(255,250,236),11,.12); elip(c,74,-150,34,46,CAFE_,9,.5); risco(c,[(58,-184),(74,-150),(90,-116)],7,(60,34,30)); forma(c,[(-34,-300),(-160,-150),(-150,-40),(-34,-30)],(240,226,206),11,.10); forma(c,[(-260,40),(260,40),(200,170),(-190,170)],(150,92,62),12,.06,lambda c:[ret(c,-300,x,620,12,0,(120,70,50),0) for x in(80,120)]); [CF.saco(c,x,16,.36) for x in(-150,-60,110)]; c.restore()
CAFE_=(110,66,48)
def _porto():
    s,c=S(); c.set_source(grad(0,0,0,700,(0,(150,206,236)),(1,(250,236,204)))); c.paint(); [elip(c,x+dx,y+dy,r,r*.7,(255,255,255,.75),0) for x,y in((300,120),(1240,150),(1700,90)) for dx,dy,r in((-60,8,44),(0,-10,62),(64,8,46))]; c.rectangle(0,700,W,400); c.set_source(grad(0,700,0,H,(0,(90,160,200)),(1,(48,104,160)))); c.fill(); risco(c,[(-10,700),(W+10,700)],8); [risco(c,[(x,y),(x+50,y-12),(x+100,y)],7,(170,214,236)) for x,y in((1200,800),(1500,880),(1740,780),(1380,980),(1700,1000))]; forma(c,[(-40,760),(1090,760),(1160,820),(1160,1100),(-40,1100)],(186,150,120),12,.04); [risco(c,[(x,772),(x-30,1090)],6,(150,116,92)) for x in range(80,1140,130)]; return A(s)[...,:3].copy()
PORTO=_porto()
def rei_cafe(t):
    T0=C4['e2']; r,g,d,f=pal('e2','frederico'),pal('e2','gastava'),pal('e2','dinheiro'),pal('e2','fora'); im=PORTO.copy(); sx=1560+60*sm(d,f+.5,t); im=cena(im,((lambda c:navio(c,t)),sx,640,1.25)); im=cena(im,*[((lambda c,k=k:pessoa(c,t+k,GENTE9[k+1],(.3,.2),'sorriso',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(200,130),(110,40)])),x,600,.60) for k,x in enumerate((110,330))],mapa=MD,rim=(255,240,200)); im=cena(im,*[((lambda c,k=k:CF.caneca(c,0,0,.62,t+k)),x+66,600-10*math.sin(t*3+k)*0+10,1.) for k,x in enumerate((110,330))])
    im=cena(im,((lambda c:CF.rei(c,t,'ri' if t<g-.1 else 'x',(.9*math.sin(t*4) if t>g-.1 else 0,-.4 if t>g-.1 else .2),'baixo',((-190,310),(190,310) if t<d else (250,-20)))),800,430,.86),mapa=MD,rim=(255,240,200)) 
    if t>g-.1: s,c=S(); [elip(c,mix(330,sx-40,u),mix(560,470,u)-330*math.sin(math.pi*u),24,24,OURO,8) for k in range(9) for u in[((t-g+.1)*.75-k*.13)%1.2] if 0<u<1 and t-g+.1>k*.17]; im=poe(im,A(s))
    im=pop(im,tg('PRÚSSIA, 1781',(110,70,52),50),300,92,t,T0+.3,1.,-2); im=pop(im,tg('FREDERICO, O GRANDE',(52,92,150),46),800,920,t,r-.1,1-sm(g+.4,g+.6,t),-1); im=pop(im,tg('CAFÉ DE FORA',(150,52,62),52),1590,250,t,f-.2,1.,3); return fecha(im)
def _decreto():
    s,c=papel(840,960,(252,240,206),8); ret(c,50,50,740,100,8,(60,60,120),10); a=A(s); centro(a,letra('ORDEM DO REI',fonte(SLAB,64),(255,250,236)),420,98); centro(a,letra('PROIBIDO',fonte(SLAB,130),(196,40,56)),420,250); centro(a,letra('TORRAR CAFÉ EM CASA',mont(900,58),INK),420,370); s,c=S(840,960); elip(c,400,600,140,130,(70,70,90),13); elip(c,400,600,104,94,(110,112,136),8); tubo(c,[(530,640),(700,720)],36,(150,96,60),10); [elip(c,x,y,24,17,CAFE_,7,.6) for x,y in((360,580),(430,600),(390,640),(440,555))]; c.new_path(); c.arc(420,610,210,0,7); cor(c,INK); c.set_line_width(52); c.stroke(); c.arc(420,610,210,0,7); cor(c,(214,46,58)); c.set_line_width(32); c.stroke(); risco(c,[(275,465),(565,755)],52); risco(c,[(275,465),(565,755)],32,(214,46,58)); selo(c,700,860,58); return poe_l(a,A(s))
DEC=_decreto(); RPR=_rua(((214,196,190),(250,232,210)),[(-60,330,520,(244,232,206),(120,72,60)),(280,310,430,(226,206,170),(150,84,66)),(600,340,560,(250,240,220),(96,80,96)),(950,310,460,(236,214,180),(130,76,60)),(1270,340,540,(244,232,206),(110,70,70)),(1620,330,440,(230,206,170),(140,80,64))],((196,170,150),(130,104,100))) if 0 else None
def _prussia(noite=0):
    L=[(-60,330,520,(244,232,206),(120,72,60)),(280,310,430,(226,206,170),(150,84,66)),(600,340,560,(250,240,220),(96,80,96)),(950,310,460,(236,214,180),(130,76,60)),(1270,340,540,(244,232,206),(110,70,70)),(1620,330,440,(230,206,170),(140,80,64))]; im=_rua(((176,206,226),(250,236,214)),L,((196,170,150),(130,104,100))); s,c=S()
    for x,w,h,*_ in L: [risco(c,[(x+8,850-h+y),(x+w-8,850-h+y)],12,(120,80,62)) for y in(26,190)]; [risco(c,[(x+w*k,850-h+30),(x+w*k,850-h+186)],10,(120,80,62)) for k in(.08,.47,.9)]
    return poe(im,A(s))
PRU=_prussia()
def proibiu(t):
    T0=C4['e3']; q,g=pal('e3','quem'),pal('e3','governo'); p=pal('e3','proibiu')
    if t<q-.14: im=PRU.copy(); im=cv2.multiply(im,(190,190,200,0),scale=1/255.); k=p+.05; im=cola(im,DEC,960,500,.98*(1+.9*max(0,1-(t-k+.12)/.12)),-3+4*math.exp(-max(0,t-k)*6)*math.sin(t*30)) if t>k-.12 else im; im=move(im,tremor(t,[(k,26)])); im=solto(im,lambda c:[elip(c,x,86,14,14,(120,126,150),7) for x in(640,1270)]) if t>k else im; return fecha(pp(im,t,1640,1000,.5,'o','esq'))
    im=fundo((60,60,120),.55,960,420); s,c=S(); im=cena(im,((lambda c:pessoa(c,t,FISCAL,(-.5,.2),'sorriso' if t<g else 'ri',0.,[(-126,80),(-220,150),(-250,250)],[(126,80),(220,150),(250,250)])),1000,430,.98),mapa=MD,rim=(255,240,200)); s,c=S(); ret(c,380,690,1240,60,12,(176,116,80),12); ret(c,420,750,1160,360,0,(130,80,62),12); im=poe(im,A(s)); im=cena(im,*[((lambda c:CF.saco(c,0,0,.72)),x,600,1.) for x in(560,1440)]); im=pop(im,tg('CAFÉ DO GOVERNO',(60,60,120),62),1000,850,t,g-.35,1.,0); im=pop(im,_preco_c,1440,430,t,g+.1,1.1,-10+5*math.sin(t*5)); im=cena(im,((lambda c:pessoa(c,t,GENTE9[1],(.8,-.2),'medo',-1.,[(-126,80),(-190,60),(-60,-60)],[(126,80),(190,190),(90,250)],suor=1. if t>g else 0.)),180,560,.72),mapa=MD,rim=(255,240,200)); return fecha(im)
_preco_c=_preco('CARÍSSIMO',(196,40,56)); FISCAL=dict(pele=(240,192,162),cab='peruca',cabq=(238,234,240),roupa=(60,60,120),botoes=OURO,gola='babado',calca=(236,226,206),meia=(246,242,236))
def rua_sabe(t):
    T0=C4['e4']; c_,r,s1=pal('e4','café'),pal('e4','rua'),pal('e4','sabe'); im=PRU.copy(); im=cv2.multiply(im,(214,196,200,0),scale=1/255.); s,c=S(); x0=760
    ret(c,640,190,640,670,4,(250,236,210),13); forma(c,[(600,200),(960,-60),(1320,200)],(110,66,60),13,.02); [risco(c,[(x,210),(x,850)],14,(120,80,62)) for x in(660,1260)]; ret(c,1130,-40,90,150,4,(150,90,80),10); [ret(c,770,300,380,280,8,(110,70,60),12)]; 
    [ret(c,770+k*190,300,190,280,4,(150,100,76),10) for k in(0,1)]; [risco(c,[(784+k*190,y),(946+k*190,y)],7,(116,74,58)) for k in(0,1) for y in range(330,570,36)]; cor(c,(255,190,90)); c.rectangle(952,306,16,268); c.fill(); ret(c,850,640,220,220,10,(110,66,60),11); im=poe(im,A(s))
    v=sm(T0+.5,T0+1.4,t); s,c=S(); L=[[(960,440),(820,360),(560,420),(300,330),(60,420),(-160,360)],[(960,460),(1120,380),(1360,440),(1620,340),(1860,430),(2060,370)],[(1175,-20),(1060,-60),(1240,40),(1500,60),(1720,20),(2000,60)]]; 
    for k,P in enumerate(L): n=max(2,int(2+(len(P)-2)*v+.5)); CF.cheiro(c,P[:n],t+k,40,.95*sm(T0+.4,T0+.9,t))
    im=poe(im,A(s)); G=[]
    for k,(x,y,sg) in enumerate(((190,560,1),(440,600,1),(1480,600,-1),(1740,560,-1))):
        a=r-.35+.12*k; e=mola(t,a,11,8) if t>a else 0; G.append(((lambda c,k=k,e=e:pessoa(c,t+k,GENTE9[k],(.8*sgn_(k),-.3),'ri' if k%2 else 'o',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(230,60),(320,10)])),x,y+950*(1-min(1.04,e)),.66*sg))
    im=cena(im,*G,mapa=MD,rim=(255,240,200)); im=pop(im,tg('CASA SUSPEITA',(214,60,66),52),960,610,t,s1-.3,1.,-3); return fecha(im)
sgn_=lambda k:1
def parada(t):
    T0=C4['e5']; ex_,ch=pal('e5','ex'),pal('e5','cheirando'); im=PRU.copy(); u=t-T0; f=1. if t>ch-.05 else .15*abs(math.sin(t*6)); L=[]
    for k in range(6): x=-1150+k*330+min(1.,lin(T0,ch-.2,t))*1230; L.append(((lambda c,k=k:CF.farejador(c,t+k*0,(.9,.1),'serra',f*(1+.4*math.sin(t*16+k)) if t>ch-.05 else 0.,'baixo')),x,430-20*abs(math.sin(t*8))*(t<ch-.2),.62))
    im=cena(im,*L,mapa=MD,rim=(255,240,200)); 
    if t>ch-.05: s,c=S(); [CF.cheiro(c,[(2000,300+k*90),(1700,240+k*90),(1500,320+k*80),(1330,300+k*70)],t+k,24,.9) for k in range(2)]; im=poe(im,A(s))
    im=pop(im,tg('UNS 400 EX-SOLDADOS',(52,84,160),60),960,110,t,ex_-.1,1.,-2); z=1+.10*sm(ch-.1,ch+.2,t); return fecha(pp(move(im,(0,0),z,960,300),t,1720,1000,.42,'reta' if t<ch else 'o','esq'))
def batida(t):
    T0=C4['e6']; b,a,g,m=pal('e6','bate'),pal('e6','achou'),pal('e6','grão'),pal('e6','multa'); ar=pal('e6','aroma')
    if t<b-.12: im=fundo((214,150,80),.50,1200,480); s,c=S(); CF.cheiro(c,[(1980,300),(1700,220),(1500,380),(1290,560)],t,60,.95); im=poe(im,A(s)); return fecha(cena(im,((lambda c:CF.narigao(c,-90,0,1.,t,.5+.5*math.sin(t*14),.03*math.sin(t*14))),760,520,2.9)))
    if t<a-.12:
        im=np.full((H,W,3),(90,110,150),np.uint8); s,c=S(); tijolos(c,0,0,W,H,(206,170,150),5,150,70); ret(c,560,40,900,1200,20,(236,226,206),14); ret(c,610,90,800,1100,10,(110,66,60),13); [ret(c,690+k*340,170+j*470,300,380,10,(92,52,50),10) for k in(0,1) for j in(0,1)]; elip(c,1330,600,34,34,OURO,10); im=A(s)[...,:3].copy(); H_=[b,b+.2,b+.4]; k=max([math.exp(-abs(t-h)*18) for h in H_]); x=mix(560,700,k); im=cena(im,((lambda c:(tubo(c,[(-760,360),(-300,140),(-70,20)],150,(52,84,160),14),ret(c,-120,-60,70,170,16,BR,11),mao_punho(c,30,10,100,CF.PF,13))),x,420,1.)); 
        for h in H_:
            if 0<=t-h<.2: im=solto(im,lambda c:IG.estrela(c,860,400,150*(.6+.4*mola(t-h,0,26,12)),h))
        im=move(im,tremor(t,[(h,18) for h in H_])); return fecha(im)
    if t<m-.10:
        im=fundo((130,90,70),.45,1100,620); s,c=S(); c.rectangle(0,760,W,330); cor(c,(176,120,90)); c.fill(); risco(c,[(-10,760),(W+10,760)],12); u=sm(g-.25,g,t); forma(c,[(700,800),(1500,800),(1580,940),(620,940)],(150,50,70),11,.03); forma(c,[(1500-20*u,800),(1580,940),(1580-430*u,940-250*u),(1470-370*u,800-210*u)],(196,84,100),11,.05) if u>0 else None; im=poe(im,A(s)); im=cena(im,((lambda c:(elip(c,0,0,56,40,CAFE_,11,.5),risco(c,[(-34,-20),(0,0),(34,20)],8,(60,34,30)),[risco(c,[(math.cos(z)*84,math.sin(z)*70),(math.cos(z)*116,math.sin(z)*98)],10,(255,236,170)) for z in np.arange(8)*math.pi/4+t])),1390,850,1.15*min(1.05,mola(t,g-.12,13,8)))) if t>g-.12 else im
        return fecha(cena(im,((lambda c:CF.farejador(c,t,(.8,.8),'x' if t<g else 'grita',.6,'aponta')),560,330,.86),mapa=MD,rim=(255,240,200)))
    im=fundo((70,96,150),.50,960,480); im=cena(im,((lambda c:CF.dona(c,t,'o',(.6,-.2),True)),560,470,.90),((lambda c:CF.farejador(c,t,(-.8,.1),'grita',.4,'baixo')),1420,430,.80),mapa=MD,rim=(255,240,200)); im=bate_(im,cb('MULTA',(214,40,50),230),960,520,t,m-.02,1.1,-10); return fecha(move(im,tremor(t,[(m+.08,30)])))
def quarto_(t):
    T0=C4['e7']; q,d=pal('e7','quarto'),pal('e7','dono'); im=fundo((196,150,40),.55,700,480); ab=170*sm(q-.05,q+.3,t); s,c=S(); c.translate(720,500); e=min(1.05,mola(t,T0+.02,10,8)); c.scale(e,e); u=sm(d-.2,d+.25,t)
    for k in range(4):
        dx,dy=(ab*.7+u*520,-ab*.7+u*330) if k==3 else (0,0); a0=k*math.pi/2; c.new_path(); c.move_to(dx,dy); c.arc(dx,dy,300,a0,a0+math.pi/2); c.close_path(); cor(c,OURO); c.fill_preserve(); c.set_line_width(14); cor(c,INK); c.stroke(); c.arc(dx,dy,236,a0+.12,a0+math.pi/2-.12); c.set_line_width(12); cor(c,(226,160,40)); c.stroke()
    l=A(s); im=cena(im,((lambda c:CF.farejador(c,t,(-.8,.3),'serra',.4*(t>d),'placa')),1510,400,.96),mapa=ME,rim=(255,240,200)); im=poe(im,l); im=pop(im,tt('1/4',150,(255,255,255),16,True),1120,190,t,q-.02,1-.0*u,5); return fecha(im)
def conta(t):
    T0=C4['e8']; te,sa=pal('e8','teimoso'),pal('e8','salário'); ba=pal('e8','bairro'); im=fundo((90,120,110),.55,960,420); s,c=S(); c.rectangle(0,820,W,270); cor(c,(150,130,120)); c.fill(); risco(c,[(-10,820),(W+10,820)],11); n=1+int(5*lin(te-.6,te+.5,t)); r=np.random.default_rng(1)
    for k in range(6):
        x=60+k*180; CF.casinha(c,x,820,150,190+(k%3)*44,((236,214,180),(200,170,190),(180,206,196))[k%3],t); 
        if k<n: [elip(c,x+110+14*math.sin(t*3+j+k),590-(k%3)*44-j*46-20*((t*1.2)%1),26+j*8,(26+j*8)*.8,(150,96,70,.85-.2*j),6) for j in range(3)]
    im=poe(im,A(s)); k=int(9*lin(te-.5,sa+.35,t)); s,c=S(); [ (elip(c,1500,800-j*30,118,34,OURO,9),elip(c,1500,796-j*30,84,20,None,5)) for j in range(k+1)]; im=poe(im,A(s)); im=cena(im,((lambda c:CF.farejador(c,t,(-.6,.1),'serra',.3,'baixo')),1500,300-0*k+ (-0),.001)) if 0 else im; y=800-(k+1)*30; im=cena(im,((lambda c:CF.farejador(c,t,(-.7,.4),'serra' if t<sa else 'grita',.3,'baixo')),1500,y-770*.42,.42),mapa=MD,rim=(255,240,200)); im=pop(im,tg('BAIRRO TEIMOSO',(110,70,52),58),560,930,t,ba-.1,1.,-1); im=pop(im,tg('SALÁRIO',(40,150,90),58),1500,930,t,sa-.1,1.,1); return fecha(im)
def abre_porta_(t):
    T0=C4['e9']; a,d,n=pal('e9','abrir'),pal('e9','dar'),pal('e9','nariz'); o=pal('e9','odiava')
    if t<pal('e9','imagina')-.14:
        im=PRU.copy(); im=cena(im,((lambda c:CF.farejador(c,t,(.7*math.sin(t*5),.2),'triste',0.,'baixo',True,1.)),960,430,.76),mapa=MD,rim=(255,240,200)); im=cena(im,*[((lambda c,k=k:pessoa(c,t+k,GENTE9[k],(.8 if x<960 else -.8,0),'grita' if k%2 else 'brava',1.,[(-126,80),(-210,20),(-190,-110-30*math.sin(t*12+k))],[(126,80),(210,20),(190,-110-30*math.sin(t*12+k+1))])),x,570,.66) for k,x in enumerate((150,430,1480,1770))],mapa=MD,rim=(255,240,200)); s,c=S(); [forma(c,[(x+math.cos(z+t*8)*20,y+math.sin(z+t*8)*20) for z in np.arange(6)*math.pi/3],(226,70,60),7,.17) for k in range(5) for u in[((t*1.1+k*.21)%1)] for x,y in[((mix(260,900,u) if k%2 else mix(1660,1020,u)),480-240*math.sin(math.pi*u))]]; return fecha(poe(im,A(s)))
    u=sm(a-.05,a+.45,t); im=np.full((H,W,3),(120,150,196),np.uint8); s,c=S(); c.set_source(grad(0,0,0,H,(0,(236,200,150)),(1,(206,150,110)))); c.paint(); [flor(c,60+k*140+(j%2)*70,70+j*130,11,(214,150,110),(236,190,130)) for j in range(8) for k in range(14)]; ret(c,900,60,760,1200,10,(96,58,54),15); ret(c,940,100,680,1100,0,(180,214,240),0); im=A(s)[...,:3].copy()
    k=min(1.04,mola(t,n-.12,12,7)) if t>n-.12 else 0; im=cena(im,((lambda c:CF.farejador(c,t,(-.8,.1),'serra',.2,'baixo')),1290,400,.95),mapa=MN) if u>.1 and k<=0 else im
    s,c=S(); w=mix(680,120,u); ret(c,940+ (680-w),100,w,1100,6,(150,92,70),13); elip(c,940+(680-w)+40,640,24,24,OURO,9); im=poe(im,A(s))
    im=cena(im,((lambda c:CF.dona(c,t,'sorriso' if k<=0 else 'o',(.9,.0),False,0. if k<=0 else 1.)),430-90*k,520,1.02),mapa=MD,rim=(255,240,200))
    if k>0: im=cena(im,((lambda c:CF.narigao(c,-90,0,1.,t,.5+.5*math.sin(t*9),0.)),1500-60*k,520,-3.3*k)); im=move(im,tremor(t,[(n,30)]))
    return fecha(im)
PROC=tag('PROCURO EMPREGO',(250,240,214),44,INK)
def _lei2():
    s,c=papel(700,760,(252,240,206),12); a=A(s); centro(a,letra('PROIBIDO',fonte(SLAB,120),(196,40,56)),350,180); centro(a,letra('TORRAR CAFÉ',mont(900,64),INK),350,300); s,c=S(700,760); [ret(c,90,400+k*70,(520,440,480)[k],18,8,(214,196,160),0) for k in range(3)]; return poe_l(a,A(s))
LEI2=_lei2()
def durou(t):
    T0=C4['e10']; m,r,s1,c1=pal('e10','rei'),pal('e10','regra'),pal('e10','seguinte'),pal('e10','centenas'); ca=pal('e10','caiu'); sem=pal('e10','sem')
    if t<r-.16:
        im=fundo((60,60,110),.35,960,520); y=mix(-200,560,min(1.,lin(m-.35,m+.05,t))**2); g=.9*math.exp(-max(0,t-m-.05)*4)*math.sin((t-m)*16); s,c=S(); forma(c,[(620,640),(1300,640),(1380,760),(540,760)],(150,44,70),12,.12); [elip(c,x,756,22,22,OURO,8) for x in(560,1360)]; ret(c,560,770,800,320,0,(90,70,90),12); im=poe(im,A(s)); im=cena(im,((lambda c:forma(c,[(-122,20),(-134,-104),(-70,-48),(0,-136),(70,-48),(134,-104),(122,20)],OURO,11,.02)),960,y+60,1.5,g)); im=pop(im,tt('1786',170,(255,255,255),16,True),960,240,t,m+.05,1.,-3); return fecha(pp(im,t,1660,1000,.46,'o','esq'))
    if t<c1-.16:
        im=fundo((110,70,52),.55,960,480); u=sm(ca,ca+.4,t); h,w=LEI2.shape[:2]; A1,A2_=LEI2.copy(),LEI2.copy(); zz=np.array([w//2+(18 if (y//34)%2 else -18) for y in range(h)]); mk=np.arange(w)[None]<zz[:,None]; A1[~mk]=0; A2_[mk]=0; im=cola(im,A1,960-240*u,500+120*u*u,1.1,-14*u); im=cola(im,A2_,960+240*u,500+120*u*u,1.1,14*u); im=pop(im,tt('1787',150,(255,255,255),16,True),960,160,t,s1-.25,1.,3); return fecha(im)
    im=PRU.copy(); im=cv2.multiply(im,(220,196,186,0),scale=1/255.); x0=-160*lin(c1,C4['e11'],t); im=cena(im,*[((lambda c,k=k:CF.farejador(c,t+k*.4,(0,.6),'triste',0.,'placa',True,1.)),200+k*390+x0,390+(k%2)*24,.70) for k in range(6)],mapa=MD,rim=(255,240,200))
    for k in range(6): im=cola(im,PROC,200+k*390+x0,390+(k%2)*24+250*.70,.62*mola(t,c1+.10*k,13,8),2*math.sin(t*3+k)) if t>c1+.10*k else im
    return fecha(im)
def escondido(t):
    T0=C4['e11']; o=pal('e11','ou'); to=pal('e11','torrar'); es=pal('e11','escondido')
    if t<o-.16: return aceita(4,t,T0+.06)
    im=np.full((H,W,3),(40,30,36),np.uint8); s,c=S(); c.set_source(rgrad(900,700,900,(0,(150,90,60)),(.5,(80,46,56)),(1,(30,20,40)))); c.paint(); ret(c,560,890,680,40,12,(90,60,60),11); [forma(c,[(x-34,890),(x-20,850-20*math.sin(t*11+k)),(x,800-26*math.sin(t*13+k*2)),(x+22,850-18*math.sin(t*12+k)),(x+34,890)],(255,150,50),9,.14) for k,x in enumerate((800,900,1000))]; elip(c,900,790,170,40,(60,60,80),12); elip(c,900,776,130,24,(40,40,56),0); tubo(c,[(1070,790),(1240,770)],28,(130,84,60),10); [elip(c,900+(k*47%200)-100,770-abs(math.sin(t*7+k))*40,17,12,CAFE_,6,.5+k) for k in range(8)]; im=poe(im,A(s)); im=pp(im,t,560,1000,.62,'sorriso' if t<es-.1 else 'o','dir' if t<es-.1 else 'dir'); s,c=S(); CF.cheiro(c,[(900,740),(980,560),(1160,470),(1400,430),(1600,420)],t,40,.9); im=poe(im,A(s))
    if t>es-.25: im=cena(im,((lambda c:CF.narigao(c,-90,0,1.,t,.5+.5*math.sin(t*14))),1980-300*min(1.05,mola(t,es-.25,10,7)),470,-2.0))
    return fecha(im)
def vaga4(t):
    c=C4
    if t<c['e2']: return anuncio4(t)
    for k,f in enumerate((rei_cafe,proibiu,rua_sabe,parada,batida,quarto_,conta,abre_porta_,durou),2):
        if t<c[f'e{k+1}']: return corta(f(t),t,c[f'e{k}'])
    return corta(escondido(t),t,c['e11'])
def quadro4(t): return passagem(t,F4,A4,4,vaga3,vaga4,'Prússia, 1781',pal('e1','quatro')) if t<A4+.34 else vaga4(t)
if __name__=='__main__': linha(lambda t:legenda(quadro4(t),t))
