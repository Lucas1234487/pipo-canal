# vaga 6: o banheiro do rei
from cap5 import *
C6={k:ini(k) for k in(f'g{i}' for i in range(1,13))}; C6['fim']=ini('h1')
A6=qd(pal('g1','as')-.0+.55); F6=qd(fim('f14')+.36)
def anuncio6(t):
    a,b=pal('g1','seis'),pal('g1','disputada')
    def ex(im,t): k=mola(t,b-.2,12,8) if t>b-.2 else 0; return cena(im,((lambda c:rosto(c,t,HENR,(-.6,.2),'brava',1.)),1600,560,1.06*k)) if k>0 else im
    return vaga(6,t,A6+.05,[('LOCAL','dentro do palácio',pal('g1','palácio')+.1),('CONCORRÊNCIA','a maior da corte',b-.05),('RISCO','perder a cabeça',b+.45)],ex,x=1640 if t<b-.2 else 2300)
def _palacio():
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(110,40,58)),(1,(150,64,74)))); c.paint(); [flor(c,60+k*140+(j%2)*70,60+j*120,13,(170,90,90),(214,150,90)) for j in range(6) for k in range(14)]
    for x in(330,1590): ret(c,x-130,90,260,440,12,(150,96,56),12); ret(c,x-106,114,212,392,6,(150,200,236),8); [risco(c,[(x-106,y),(x+106,y)],7,(150,96,56)) for y in(214,314,414)]; [risco(c,[(x+u,114),(x+u,506)],7,(150,96,56)) for u in(-36,36)]; [forma(c,[(x+s_*190,60),(x+s_*110,60),(x+s_*130,320),(x+s_*190,580),(x+s_*230,580)],(196,150,60),10,.10) for s_ in(-1,1)]
    ret(c,-20,600,W+40,240,0,(120,76,54),0); [ret(c,20+k*200,630,160,180,8,(140,92,64),9) for k in range(10)]; risco(c,[(-10,600),(W+10,600)],12); c.rectangle(0,840,W,250); c.set_source(grad(0,840,0,H,(0,(170,120,90)),(1,(106,70,66)))); c.fill(); risco(c,[(-10,840),(W+10,840)],11); [ret(c,(k%12)*170-20+(k//12)*85,860+(k//12)*110,150,90,4,(186,136,104) if (k+k//12)%2 else (150,104,84),0) for k in range(24)]; return A(s)[...,:3].copy()
PLC=_palacio()
def cortina_(c,x,w,h,q=(60,90,150),t=0.,y=0):   # cortina pesada, borda direita em x
    n=max(2,int(w/60)); [ret(c,x-w+k*w/n-1,y,w/n+2,h,0,(q,mc(q,INK,.18))[k%2],0) for k in range(n)]; risco(c,[(x,y),(x+8*math.sin(t*3),y+h*.6),(x-4,y+h)],12); risco(c,[(x-w,y),(x-w,y+h)],12)
def _alcova():
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(70,96,120)),(1,(110,136,150)))); c.paint(); [ret(c,x,y,118,78,4,(255,255,255,.07),0) for y in range(10,860,90) for x in range(((y//90)%2)*60-60,W,124)]; c.rectangle(0,860,W,230); c.set_source(grad(0,860,0,H,(0,(150,110,96)),(1,(96,70,76)))); c.fill(); risco(c,[(-10,860),(W+10,860)],11); ret(c,1560,150,200,260,100,(40,46,90),12); elip(c,1690,230,26,26,(250,244,214),0); return A(s)[...,:3].copy()
ALC=_alcova()
def henrique(t):
    T0=C6['g2']; r,ca,b=pal('g2','henrique'),pal('g2','cargo'),pal('g2','banheiro'); ac=pal('g2','acompanhar')
    if t<ca-.14: im=move(PLC,(0,0),1.03); im=cena(im,((lambda c:trono(c)),960,560,1.15),((lambda c:pessoa(c,t,HENR,(0,-.05),'brava' if t<r else 'x',1.,[(-126*1.62,90),(-300,210),(-190,290)],[(126*1.62,90),(300,210),(190,290)])),960,440,.96),mapa=MD,rim=(255,226,180)); im=cena(im,*[((lambda c,P=P,k=k:pessoa(c,t+k,P,(.8 if x<960 else -.8,-.1),'sorriso',-1.,gira=.10*(1 if x<960 else -1))),x,540,.70) for k,(P,x) in enumerate(((NOBRE,330),(NOBR2,1590)))],mapa=MN,rim=(255,226,180)); im=pop(im,tt('HENRIQUE 8º',130,(255,214,74),16,True),960,930,t,r-.1,1.,0) if 0 else im; im=pop(im,tg('HENRIQUE OITAVO, ANOS 1500',(120,58,130),54),960,930,t,r-.1,1.,0); return fecha(im)
    im=ALC.copy(); im=cena(im,((lambda c:veludo(c)),900,600,1.0),((lambda c:pessoa(c,t,NOBRE,(-.7,.1) if t<b else (0,0),'sorriso' if t<b+.3 else 'ri',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(220,110),(230,-10)])),1380,480,.82),mapa=MD,rim=(255,240,210)); im=cena(im,((lambda c:toalha(c)),1380+230*.82,480-4,.8,.06*math.sin(t*5))); im=cena(im,((lambda c:penico(c,0,0,1.)),500,880,1.2)) if 0 else im
    u=sm(b-.15,b+.25,t); s,c=S(); cortina_(c,mix(970,150,u),mix(1000,190,u),H,(120,58,130),t); cortina_(c,W+30,mix(990,190,u),H,(120,58,130),t+1); im=poe(im,A(s)); im=pop(im,tt('NO BANHEIRO',150,(255,214,74),17,True),930,190,t,b-.02,1.,-3); return fecha(im)
def castelo(c,q=(150,130,170)): ret(c,-200,-240,400,260,0,q,10); [ (ret(c,x-44,-h,88,h+20,0,mc(q,INK,.08),10),forma(c,[(x-58,-h),(x,-h-110),(x+58,-h)],(120,58,130),9,.02)) for x,h in((-200,330),(200,330),(0,400))]; [ret(c,x,-160,34,56,14,(255,226,150),7) for x in(-120,-60,40,100)]; ret(c,-40,-90,80,110,30,mc(q,INK,.5),9)
def cadeira(t):
    T0=C6['g3']; v,p,vi,j=pal('g3','veludo'),pal('g3','penico'),pal('g3','viajava'),pal('g3','junto')
    if t<vi-.22:
        z=1.+.10*sm(T0,vi,t); im=fundo(CORES[6],.55,960,480); ab=mola(t,p-.35,11,8) if t>p-.35 else 0.; im=cena(im,((lambda c:veludo(c,min(1.08,ab))),960,600,1.28*z),mapa=MD,rim=(255,236,220)); im=pop(im,tg('VELUDO',(196,40,70),56),440,330,t,v-.1,1.,-4); im=pop(im,tg('PENICO',(52,92,150),56),1500,830,t,p-.05,1.,4)
        if t>v-.1: im=solto(im,lambda c:risco(c,[(560,350),(690,400)],9))
        if t>p-.05: im=solto(im,lambda c:risco(c,[(1380,820),(1100,790)],9))
        return fecha(im)
    im=np.full((H,W,3),(200,220,240),np.uint8); s,c=S(); c.set_source(grad(0,0,0,760,(0,(150,206,236)),(1,(244,236,214)))); c.paint(); u=(t-vi)*150
    for k in range(5): x=((k*520-u*.5)%2600)-300; c.save(); c.translate(x,600); c.scale(.8,.8); castelo(c,((150,130,170),(170,150,140),(140,150,170))[k%3]); c.restore()
    forma(c,[(-60,620),(500,560),(1100,610),(1990,550),(1990,1200),(-60,1200)],(130,190,116),11,.16); 
    for k in range(7): x=((k*330-u)%2310)-200; c.save(); c.translate(x,720); arvore(c,((84,160,92),(110,176,96))[k%2],.7); c.restore()
    c.rectangle(0,800,W,300); cor(c,(200,160,116)); c.fill(); risco(c,[(-10,800),(W+10,800)],11); [elip(c,((k*210-u*1.6)%2100)-90,850+(k*67)%190,30,10,(170,130,92),0) for k in range(12)]; im=A(s)[...,:3].copy(); b=8*abs(math.sin(t*9))
    im=cena(im,((lambda c:cavalo(c,t)),1420,770,1.0),((lambda c:veludo(c)),600,584-b,.62),((lambda c:pessoa(c,t,NOBRE,(.6,0) if t<j else (0,0),'reta',-1.,None,[(126,80),(200,60),(120,-40)] if 0 else None)),950,460-b,.52),((lambda c:(ret(c,-420,60,840,60,10,(150,96,60),12),ret(c,-420,-20,30,90,6,(150,96,60),9),ret(c,390,-20,30,90,6,(150,96,60),9),[(elip(c,x,130,84,84,None,30),elip(c,x,130,84,84,None,12,0),cor(c,(214,170,90)),c.new_path(),c.arc(x,130,84,0,7),c.set_line_width(16),c.stroke(),[risco(c,[(x,130),(x+math.cos(a+t*4)*78,130+math.sin(a+t*4)*78)],10,(214,170,90)) for a in np.arange(8)*math.pi/4],elip(c,x,130,18,18,(110,70,54),8)) for x in(-240,240)])),800,690-b,1.))
    im=solto(im,lambda c:risco(c,[(1210,740-b),(1290,730)],12,(90,54,44))); im=pop(im,tg('VOCÊ',(214,60,66),52),950,150,t,j-.3,1.,-3); return fecha(im)
def espera(t):
    T0=C6['g4']; a,to,e=pal('g4','água'),pal('g4','toalha'),pal('g4','esperava'); im=move(PLC,(0,0),1.03); s,c=S(); ret(c,1180,170,420,700,8,(96,60,50),14); ret(c,1212,202,356,680,4,(150,96,60),10); [ret(c,1250+k*150,250+j*300,130,240,6,(126,80,54),9) for k in(0,1) for j in(0,1)]; elip(c,1240,560,20,20,OURO,8); im=poe(im,A(s)); im=pop(im,tg('OCUPADO',(214,60,66),54),1390,400,t,T0+.15,1.,-4+2*math.sin(t*3))
    im=cena(im,((lambda c:pessoa(c,t,NOBRE,(.8,0) if t<e else (.7*math.sin(t*1.5),-.5),'sorriso' if t<e else 'assobia',0.,[(-126,80),(-230,90),(-260,-10)] if t>a-.15 else None,[(126,80),(230,90),(260,-10)] if t>to-.15 else None,marcha=0.)),620,450,.92),mapa=MD,rim=(255,226,180)); L=[]
    if t>a-.15: L.append(((lambda c:jarra(c)),620-275*.92,450-110*.92,.95*mola(t,a-.15,13,8)))
    if t>to-.15: L.append(((lambda c:toalha(c)),620+262*.92,450+0,.95*mola(t,to-.15,13,8),.05*math.sin(t*5)))
    im=cena(im,*L) if L else im
    if t>e-.1: im=cena(im,((lambda c:(elip(c,0,0,110,110,(150,96,56),12),elip(c,0,0,88,88,(255,250,236),8),risco(c,[(0,0),(math.cos(t*9)*70,math.sin(t*9)*70)],9),risco(c,[(0,0),(math.cos(t*.9)*46,math.sin(t*.9)*46)],13))),990,230,1.*mola(t,e-.1,13,8)))
    return fecha(im)
def brigam(t):
    T0=C6['g5']; b=pal('g5','brigavam'); v=pal('g5','vaga'); ca=pal('g5','castigo'); im=move(PLC,(0,0),1.03)
    if t<pal('g5','os')-.12: return fecha(pp(cola(im,tt('CASTIGO?',170,(255,255,255),18,True),960,330,mola(t,ca-.1,13,8),-3) if t>ca-.1 else im,t,960,1000,.74,'reta','camera'))
    r=1.15*min(1.05,mola(t,T0+1.05,9,7)); im=cena(im,*[((lambda c,k=k,P=P:(c.save(),c.rotate(math.sin(t*11+k*2)*.5),rosto(c,t,P,(math.sin(t*13+k),math.cos(t*11)),('grita','brava','medo')[k%3],1.),c.restore())),960+math.cos(k*1.57+t*2.2)*330,480+math.sin(k*1.57+t*2.2)*180,.52) for k,P in enumerate((NOBRE,NOBR2,dict(NOBRE,cabq=(190,120,60),chapq=(90,130,80)),dict(NOBR2,pele=(236,186,156),chapq=(140,110,50))))]); im=cena(im,((lambda c:nuvem_briga(c,t,1.)),960,520,r))
    s,c=S(); [(tubo(c,[(960+math.cos(a)*200,520+math.sin(a)*120),(960+math.cos(a)*(390+40*math.sin(t*15+k)),520+math.sin(a)*(250+30*math.sin(t*13+k)))],52,((60,96,140),(136,60,84),(90,130,80))[k%3],10),mao_punho(c,960+math.cos(a)*(400+40*math.sin(t*15+k)),520+math.sin(a)*(258+30*math.sin(t*13+k)),30,((232,178,146),(170,112,80),(236,186,156))[k%3],9)) for k,a in enumerate(np.arange(7)*.9+.3+.5*math.sin(t*3))]; im=poe(im,A(s)); [None for _ in()]; y=240-40*abs(math.sin(t*7)); im=cena(im,((lambda c:toalha(c)),960,y-90,1.,.3*math.sin(t*9))); s,c=S(); [IG.estrela(c,960+math.cos(k*2.4+int(t*7))*430,500+math.sin(k*2.4+int(t*7))*220,54,k) for k in range(3)]; im=poe(im,A(s)); return fecha(im)
def a_sos(t):
    T0=C6['g6']; s1,sg,f,c1=pal('g6','sozinho'),pal('g6','segredo'),pal('g6','favor'),pal('g6','conselho'); im=ALC.copy(); im=cena(im,((lambda c:veludo(c)),640,560,.92),((lambda c:pessoa(c,t,HENR,(.7,.1),'fala' if sg-.3<t<sg+1. else 'reta',0.,[(-126*1.62,90),(-280,200),(-200,280)],[(126*1.62,90),(280,200),(200,280)],so_cima=True)),640,430,.80),((lambda c:pessoa(c,t,NOBRE,(-.8,.0),'fala' if t>f-.2 else 'o',-.5,[(-126,80),(-230,80),(-240,-30)] if t>f-.2 else [(-126,80),(-200,40),(-140,-120)],[(126,80),(200,190),(110,250)],gira=-.08)),1240,470,.84),mapa=MD,rim=(255,240,210)); s,c=S(); ret(c,230,640,820,360,12,(120,58,130),13); [ret(c,252+k*132,664,112,300,8,mc((120,58,130),(255,255,255),.12),8) for k in range(6)]; ret(c,206,618,868,40,12,(196,150,60),11); im=poe(im,A(s))
    im=pop(im,bl(['psst...','segredo'],54,rabo=-1),930,150,t,sg-.2,1-sm(f-.3,f-.15,t),2); im=pop(im,bl(['um favorzinho?'],54,rabo=1),1230,70+0,t,f-.2,1-sm(c1-.35,c1-.2,t),-2); im=pop(im,bl(['eu, se fosse o senhor...'],50,rabo=1),1190,80,t,c1-.3,1.,2); im=pop(im,tg('SÓ OS DOIS',(214,60,66),54),1600,880,t,s1-.1,1.,-3); return fecha(im)
ASR=letra('Henry R',fonte('PlayfairDisplay-Italic.ttf',150),(120,30,50),3,(120,30,50))
def carimbo_rei(t):
    T0=C6['g7']; k,a=pal('g7','carimbo'),pal('g7','assinatura'); im=fundo(CORES[6],.50,960,520); s,c=S(); c.rectangle(0,760,W,330); cor(c,(150,96,64)); c.fill(); risco(c,[(-10,760),(W+10,760)],12); im=poe(im,A(s)); im=cena(im,((lambda c:pessoa(c,t,NOBR2,(-.6,.4),'sorriso' if t<a else 'ri',0.,[(-126,80),(-230,150),(-330,60)],[(126,80),(200,190),(110,250)],so_cima=True)),1450,500,.92),mapa=MD,rim=(255,230,220)); H_=[k+.05,a-.10,a+.42]; X=[420,760,1010]
    for j in range(3):
        im=cola(im,DOCB,X[j],700-0*j,.84,(-6,3,-2)[j]); im=cola(im,ASR,X[j],760,.52*(1+.3*max(0,1-(t-H_[j])/.1)),(-6,3,-2)[j]) if t>=H_[j] else im
    j=max([i for i in range(3) if t>=H_[i]-.28],default=0); q=t-H_[j]; y=560-230*(1-sm(-.12,0,q)) if q<0 else 560-230*sm(.08,.3,q); x=X[j]; im=cena(im,((lambda c:(ret(c,-24,-170,48,130,16,(120,76,54),10),elip(c,0,-190,46,42,(150,96,60),10),ret(c,-110,-50,220,70,10,(196,150,60),11),ret(c,-100,20,200,22,4,(120,30,50),7))),x,y+150,1.05)); im=move(im,tremor(t,[(h,16) for h in H_])); return fecha(im)
def _docb(): s,c=papel(420,520,PAPEL,3); [ret(c,60,70+k*50,(290,250,280,200)[k],14,6,(214,200,168),0) for k in range(4)]; return A(s)
DOCB=_docb()
def _rel():
    s,c=papel(900,900,PAPEL,17); ret(c,50,50,800,96,8,CORES[6],10); a=A(s); centro(a,letra('RELATÓRIO',fonte(SLAB,72),(255,250,236)),450,96); s,c=S(900,900); [ret(c,90,190+k*52,(700,640)[k],16,8,(214,200,168),0) for k in(0,1)]; [ret(c,90,370+k*190,70,70,10,(255,252,240),9) for k in range(2)]; selo(c,740,790,60); return poe_l(a,A(s))
REL=_rel()
def relatorio(t):
    T0=C6['g8']; m,l,s1=pal('g8','trinta') if 0 else pal('g8','encarregado'),pal('g8','laxante'),pal('g8','sucesso'); r=pal('g8','relatório'); im=fundo(CORES[6],.55,700,500); im=cola(im,REL,640,520,1.0*mola(t,T0+.05,10,8),-3); im=pop(im,tt('1539',130,INK,0,True,INK) if 0 else cb('1539',(20,130,74),90),1000,300,t,pal('g8','trinta')-.1 if any(norm(w[0]).startswith('trinta') for w in I['g8'][2]) else T0+2.,1.,8)
    im=pop(im,tt('TOMOU LAXANTE',62,INK,0),670,436,t,l-.35,1.,-3); im=certo(im,272,446,t,l+.1,.6); im=pop(im,tt('DEU CERTO',62,INK,0),610,632,t,s1-.6,1.,-3); im=certo(im,282,636,t,s1-.05,.6); im=cena(im,((lambda c:pessoa(c,t,NOBRE,(-.7,.2),'reta' if t<l-.2 else 'medo' if t<s1-.5 else 'ri',0. if t>s1-.5 else -1.,[(-126,80),(-220,120),(-290,10)] if t<s1-.2 else BE_CIMA,[(126,80),(200,190),(110,250)] if t<s1-.2 else BD_CIMA)),1460,450,.92),mapa=ME,rim=(255,236,220)); im=cena(im,((lambda c:pena(c)),1460-300*.92,450+6*math.sin(t*24),1.)) if t<s1-.2 else im
    if t>s1-.05: im=bate_(im,cb('SUCESSO',(214,40,50),150),660,790,t,s1-.03,1.,-8); s,c=S(); [ (c.save(),c.translate(1460+(k*89%900)-450,(-60+(t-s1)*(420+k%5*90)+(k*53%300))),c.rotate(t*5+k),ret(c,-12,-7,24,14,2,((255,214,74),(236,96,128),(90,190,220),(120,210,120))[k%4],0),c.restore()) for k in range(26)]; im=poe(im,A(s)); im=move(im,tremor(t,[(s1+.05,20)]))
    return fecha(im)
F3P=[luzes(320,480,mc(q,(255,255,255),.55),q) for q in((120,58,130),(196,120,60),(60,110,140))]
def tres_(t):
    T0=C6['g9']; Q=[T0,pal('g9','alguém',1)-.16,pal('g9','alguém',2)-.16]; im=np.full((H,W,3),(38,15,20),np.uint8)
    for k in range(3):
        if t<Q[k]: continue
        P=np.zeros((H,W,3),np.uint8); P[:,:640]=F3P[k][:,:640]; e=min(1.03,mola(t,Q[k],11,8)); y0=(1-e)*1100
        if k==0: P=cena(P,((lambda c:pessoa(c,t,NOBRE,(-.2,.6),'reta',0.,[(-126,80),(-200,200),(-90,300)],[(126,80),(200,200),(60,280)],so_cima=True)),320,460,.90),mapa=MD); P=solto(P,lambda c:(ret(c,-10,720,660,60,8,(150,96,64),11),cor(c,(120,76,54)),c.rectangle(0,784,640,300),c.fill())); P=cena(P,((lambda c:pena(c)),360+40*math.sin(t*9),730,.9)); P=cola(P,tg('ESCREVEU',(120,58,130),50),320,880,1.,-2)
        elif k==1: P=cena(P,((lambda c:pessoa(c,t,NOBR2,(0,.5) if t<Q[1]+.5 else (0,0),'reta' if t<Q[1]+.5 else 'o',-1.,[(-126,80),(-210,170),(-90,200)],[(126,80),(210,170),(90,200)],so_cima=True)),320,440,.92),mapa=MD); P=cola(P,DOCB,320,690,.72,0); P=cola(P,tg('LEU',(196,120,60),50),320,900,1.,2)
        else: P=solto(P,lambda c:(ret(c,110,230,420,560,14,(220,240,250,.35),14),ret(c,80,790,480,60,8,(110,76,60),12),ret(c,120,850,400,300,0,(90,62,56),11),[risco(c,[(150+j*26,270),(130+j*26,420)],8,(255,255,255,.6)) for j in(0,1)])); P=cola(P,DOCB,320,520,.82,0); P=cola(P,tg('GUARDOU 500 ANOS',(60,110,140),42),320,900,1.,-2)
        M=np.float64([[1,0,k*640],[0,1,-y0 if k%2 else y0]]); w_=cv2.warpAffine(P[:,:640],M,(W,H)); m_=cv2.warpAffine(np.full((H,640),255,np.uint8),M,(W,H)); im=np.where(m_[...,None]>128,w_,im)
    return solto(im,lambda c:[risco(c,[(x,-10),(x,H+10)],20) for x in(640,1280)])
RAIN=dict(pele=(240,196,168),cab='longo',cabq=(60,40,44),roupa=(60,110,90),gola='branca')
def _mold(): s,c=S(620,760); ret(c,20,20,580,720,20,(196,150,60),14); ret(c,64,64,492,632,8,(120,140,170),10); [elip(c,x,y,20,20,OURO,8) for x in(40,580) for y in(40,720)]; return A(s)
MOLD=_mold()
def preco(t):
    T0=C6['g10']; p,ca,r,ce=pal('g10','preço'),pal('g10','caso'),pal('g10','rainha'),pal('g10','cabeça'); um=pal('g10','um'); im=move(PLC,(0,0),1.03); fora=t>=ce-.04; d=t-ce+.04
    def quadro_(P,x,cabe=True,ol=(.7,0)):
        q=S(620,760); c=q[1]; c.rectangle(70,70,480,620); c.clip(); c.translate(310,430); c.scale(.86,.86); (pessoa(c,t,P,ol,'sorriso',0.,so_cima=True) if cabe else (forma(c,[(-62,0),(62,0),(124,34),(146,170),(134,430),(-134,430),(-146,170),(-124,34)],P['roupa'],10,.12),forma(c,[(-70,-8),(0,40),(70,-8),(92,40),(30,76),(0,44),(-30,76),(-92,40)],BR,8,.10))); l=A(q[0]); m=MOLD.copy(); return poe_l(m,l)
    im=cola(im,quadro_(NOR,620,not fora),620,430,.98*mola(t,um-.3,10,8),-1.5) if t>um-.3 else im; im=cola(im,quadro_(RAIN,1300,True,(-.7,0)),1300,430,.98*mola(t,r-.25,10,8)*(1-sm(ce-.3,ce-.1,t)),1.5) if t>r-.25 else im
    if t>ca-.1: im=cena(im,((lambda c:coracao(c,1.7)),960,330,1.*mola(t,ca-.1,13,8)*(1-sm(ce-.35,ce-.2,t))*(1+.06*math.sin(t*9))+.001))
    if t<um-.3: im=pp(im,t,960,960,.70,'reta','camera'); im=pop(im,tt('TEM PREÇO.',150,(255,214,74),16,True),960,240,t,pal('g10','tem')-.12,1.,-2)
    if fora:
        x=620+260*d; y=300-620*d+1500*d*d; im=cena(im,((lambda c:(c.translate(0,170),rosto(c,t,NOR,(0,-.6),'o',-1.))),x,min(y,840),.84,min(d,1.1)*3.2)); im=move(im,tremor(t,[(ce,20)]))
    im=pop(im,tg('HENRY NORRIS, 1536',(120,58,130),50),620,880,t,um+.1,1.,-1); return fecha(im)
NOR=dict(NOBRE,cabq=(130,76,44),roupa=(110,60,120),chapq=(80,44,90),barba='curta')
def pregador(c): c.save(); [ (c.save(),c.rotate(s_*.10),ret(c,s_*4-13,-96,26,150,7,(230,186,120),8),c.restore()) for s_ in(-1,1)]; risco(c,[(-20,-40),(20,-40)],9,(150,160,186)); c.restore()
def vantagens(t):
    T0=C6['g11']; I_=[pal('g11','casa'),pal('g11','roupa'),pal('g11','amizade')]; p=pal('g11','pregador'); n=pal('g11','nariz'); im=fundo(CORES[6],.55,1300,480)
    for k,(q,tx) in enumerate(zip(I_,('CASA NO PALÁCIO','ROUPA BOA','AMIZADE COM O REI'))):
        im=cola(im,tg(tx,(40,150,90),60),500,230+k*170,mola(t,q-.12,13,8),(-2,1,-1)[k]) if t>q-.12 else im; im=certo(im,150,220+k*170,t,q+.1,.62)
    im=pop(im,tg('PREGADOR NO NARIZ',(214,60,66),60),500,760,t,p-.1,1.,-2); im=cena(im,((lambda c:pessoa(c,t,NOBRE,(0,0) if t<n-.1 else (-.25,.35),'ri' if t<n-.1 else 'reta',0. if t<n-.1 else -1.,[(-126,80),(-200,60),(-216,-20)] if t<p else [(-126,80),(-190,190),(-90,250)],[(126,80),(200,60),(216,-20)] if t<p else [(126,80),(190,190),(90,250)])),1350,440,.98),mapa=MD,rim=(255,236,220))
    if t>n-.35: y=mix(-200,440-112*.98,sm(n-.35,n-.05,t)); im=cena(im,((lambda c:pregador(c)),1350,y-6,.80))
    im=pp(im,t,1750,1000,.50,'reta' if t<n else 'o','esq'); im=cena(im,((lambda c:pregador(c)),1750-2,806,.42)) if t>n+.2 else im; return fecha(im)
def vaga6(t):
    c=C6
    if t<c['g2']: return anuncio6(t)
    for k,f in enumerate((henrique,cadeira,espera,brigam,a_sos,carimbo_rei,relatorio,tres_,preco,vantagens),2):
        if t<c[f'g{k+1}']: return corta(f(t),t,c[f'g{k}'])
    return corta(aceita(6,t,c['g12']+.06),t,c['g12'])
def quadro6(t): return passagem(t,F6,A6,6,vaga5,vaga6,'Corte do rei Henrique Oitavo',pal('g1','duas')) if t<A6+.34 else vaga6(t)
if __name__=='__main__': linha(lambda t:legenda(quadro6(t),t))
