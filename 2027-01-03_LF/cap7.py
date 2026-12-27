# vaga 7: Roland, e a familia inteira com ele
from cap6 import *
C7={k:ini(k) for k in(f'h{i}' for i in range(1,15))}; C7['fim']=ini('i1')
A7=qd(pal('h1','chegamos')+.62); F7=qd(fim('g12')+.36)
def _mist7():
    q=CORES[7]; s,c=papel(1060,860,PAPEL,27); ret(c,48,46,964,118,10,q,10); risco(c,[(60,372),(1000,372)],8); risco(c,[(60,390),(1000,390)],3); ret(c,90,196,880,148,14,(60,50,60),0); a=A(s); centro(a,letra('PRECISA-SE',fonte(SLAB,84),(255,250,236)),530,105); centro(a,letra('? ? ?',fonte(SLAB,110),(250,240,214)),530,262); return a
AN[97]=_mist7(); FUNDO[97]=FUNDO[7]; BO[97]=BO[7]; CORES[97]=CORES[7]
def pipoca(c,e=1.,t=0.): c.save(); c.scale(e,e); L=[(-40,-10,44),(10,-44,48),(52,-4,42),(20,38,44),(-30,36,38)]; [elip(c,x,y,r,r,INK,18) for x,y,r in L]; [elip(c,x,y,r,r,(255,250,232),0) for x,y,r in L]; [elip(c,x-r*.2,y-r*.3,r*.4,r*.3,(255,255,255),0) for x,y,r in L]; elip(c,4,4,18,16,(250,200,80),0); [risco(c,[(x-8,y+10),(x+2,y+18),(x+14,y+12)],5,(230,206,150)) for x,y in((-34,-6),(46,2),(14,42))]; c.restore()
def anuncio7(t):
    p,h,s1=pal('h1','paga'),pal('h1','história'),pal('h1','segundo')
    return vaga(97,t,A7+.05,[('HORÁRIO','1 dia por ano',p-.1),('SALÁRIO','uma fazenda inteira',h-.1),('RISCO','falhar na hora',s1+.1)],None,boca='reta' if t<h else 'sorriso',pula=30*abs(math.sin((t-h)*9))*math.exp(-(t-h)*2) if t>h else 0)
def _pergam():
    s,c=S(1000,860); ret(c,60,60,880,740,8,(250,234,196),12); [ret(c,20,y,960,54,24,(226,196,140),12) for y in(30,776)]; [ret(c,130,190+k*54,(640,700)[k],14,6,(214,190,150),0) for k in range(2)]; [ret(c,130,600+k*54,(700,560)[k],14,6,(214,190,150),0) for k in range(2)]; return A(s)
PERG=_pergam()
def documento(t):
    T0=C7['h2']; r,s1,p=pal('h2','roland'),pal('h2','sobrenome'),pal('h2','profissão'); im=fundo(CORES[7],.55,760,520); im=cola(im,PERG,680,520,.98*mola(t,T0+.05,10,8),-2); w=letra_g('Roland',170); u=lin(r-.1,r+.45,t); m=w.copy(); m[:,int(w.shape[1]*u):]=0; im=cola(im,m,560,440,1.,-2) if u>0 else im
    if t>s1-.2: k=.5+.5*math.sin(t*8); im=solto(im,lambda c:(c.set_dash([26,20]),risco(c,[(420,600),(900,584)],13,mc((196,40,56),(250,234,196),.4*k)),c.set_dash([]))); im=pop(im,tt('?',150,(196,40,56),0,True),660,560,t,p-.2,1.,6*math.sin(t*5))
    im=cena(im,((lambda c:pessoa(c,t,ROLA,(-.5,.0) if t<p else (0,0),'ri' if t<s1 else 'sorriso',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(220,30),(250,-90-26*math.sin(t*9))] if t<s1 else None)),1510,440,.96),mapa=ME,rim=(255,240,200)); im=cena(im,((lambda c:pena(c)),560-w.shape[1]/2+w.shape[1]*u,470+20*math.sin(t*25),1.2)) if 0<u<1 else im; im=pop(im,tg('INGLATERRA, ANOS 1100',(150,110,30),50),420,70,t,T0+.3,1.,-1); return fecha(im)
_lg={}
def letra_g(tx,z,q=(60,40,40)):
    if (tx,z,q) not in _lg: _lg[tx,z,q]=letra(tx,fonte('PlayfairDisplay-Italic.ttf',z),q,2,q)
    return _lg[tx,z,q]
F_T=luzes(960,520,(255,226,130),(200,130,40))
def titulo(t):
    T0=C7['h3']; p=pal('h3','peidorreiro'); im=F_T.copy(); im=cv2.warpAffine(im,cam(960,520,1.6,(t-T0)*14),(W,H),borderMode=cv2.BORDER_REPLICATE); k=mola(t,p-.05,9,6) if t>p-.05 else 0; s,c=S(); [(c.save(),c.translate(960+s_*330,600),c.scale(s_*1.9*k+.001,1.9*k+.001),nuvem_pum(c,1.1,t+s_),c.restore()) for s_ in(-1,1)] if k>0 else None; im=poe(im,A(s)); im=cena(im,((lambda c:(forma(c,[(-110,20),(110,20),(230+30*math.sin(t*7),330),(200+40*math.sin(t*6),620),(-200+40*math.sin(t*6),620),(-230+30*math.sin(t*7),330)],(180,44,62),11,.14),pessoa(c,t,ROLA,(0,-.1),'ri',1.,[(-126,80),(-230,170),(-130,230)],[(126,80),(230,170),(130,230)]))),960,430,1.0),mapa=MD,rim=(255,250,210)); im=pop(im,tt('ROLAND,',130,(255,255,255),18,True),960,680,t,T0+.05,1.,-2); im=pop(im,tt('O PEIDORREIRO',190,(255,240,150),22,True),960,845,t,p-.05,1.,-2); return move(im,tremor(t,[(p+.05,34)]))
def _ano():
    s,c=papel(1360,800,PAPEL,7); ret(c,50,40,1260,96,8,CORES[7],10); a=A(s); centro(a,letra('O ANO INTEIRO DELE',fonte(SLAB,58),(255,250,236)),680,88); s,c=S(1360,800); [ret(c,110+(k%31)*37,170+(k//31)*48,29,38,4,(226,212,180),0) for k in range(365)]; return poe_l(a,A(s))
ANO_=_ano()
def _natal():   # salao com guirlandas
    s,c=S()
    for k in range(6):
        x0,x1=k*330-20,k*330+310; P=[(mix(x0,x1,u),40+110*math.sin(math.pi*u)) for u in np.linspace(0,1,9)]; risco(c,P,44,INK); risco(c,P,28,(60,140,80)); [elip(c,x,y+4,12,12,((214,50,60),(255,214,90),(240,240,250))[(i+k)%3],6) for i,(x,y) in enumerate(P[1:-1])]
        forma(c,[(x1-60,30),(x1,54),(x1+60,30),(x1+54,90),(x1,66),(x1-54,90)],(214,50,60),9,.12); elip(c,x1,60,16,16,(255,214,90),7)
    return A(s)
GUI=_natal(); SLN=poe(SL,GUI)
def natal(t):
    T0=C7['h4']; d,n,r,c1=pal('h4','dia'),pal('h4','natal'),pal('h4','rei'),pal('h4','corte')
    if t<n-.22: im=fundo(CORES[7],.55,960,520); im=cola(im,ANO_,960,510,1.02*mola(t,T0+.03,10,8),0); s,c=S(); k=mola(t,d-.05,13,8) if t>d-.05 else 0; X,Y=960+(-680+110+24*37+14)*1.02,510+(-400+170+11*48+19)*1.02; (elip(c,X,Y,46*k,46*k,(214,46,58),10) if k>0 else None); im=poe(im,A(s)); im=pop(im,tt('1 DIA',150,(255,214,74),17,True),X-10,Y-190,t,d-.02,1.,-4); im=solto(im,lambda c:risco(c,[(X-4,Y-96),(X,Y-54)],14)) if k>.5 else im; return fecha(im)
    im=move(SLN,(0,0),1.04); im=cena(im,((lambda c:tocha(c,0,0,t)),130,420,1.),((lambda c:tocha(c,0,0,t,2)),1790,420,1.),((lambda c:trono(c)),960,470,.86),((lambda c:pessoa(c,t,REIM,(0,.3),'ri',0.,so_cima=True)),960,420,.80),mapa=MN); G=[((lambda c,k=k,x=x:pessoa(c,t+k,(CORTE+[NOBRE,NOBR2])[k%6],(.7 if x<960 else -.7,.2),'ri',0.,[(-126,80),(-150,150),(-40,150+14*math.sin(t*16+k))],[(126,80),(150,150),(40,150+14*math.sin(t*16+k))])),x,520+(-14*abs(math.sin(t*8+k))),.68) for k,x in enumerate((150,360,560,1360,1560,1770))]; im=cena(im,*G,mapa=MN,rim=(255,220,160)); y=mix(1300,560,min(1.03,mola(t,r-.4,9,7))) if t>r-.4 else 1300; im=cena(im,((lambda c:pessoa(c,t,ROLA,(0,-.2),'ri',0.,BE_CIMA if t>c1-.2 else None,BD_CIMA if t>c1-.2 else None)),960,y,.86),mapa=MD,rim=(255,236,190)); return fecha(im)
def latim(t):
    T0=C7['h5']; l=pal('h5','livro'); W1=[('unum saltum,',pal('h5','unum'),-210,430),('et siffletum,',pal('h5','et'),-210,560),('et unum',pal('h5','et',1),215,430),('bumbulum.',pal('h5','bumbulum'),215,570)]; lt=pal('h5','latim'); im=fundo((110,80,60),.45,960,520); e=1.25*min(1.03,mola(t,T0+.05,9,7)); im=cena(im,((lambda c:livro(c)),960,500,e)); s,c=S(); [ret(c,960+x0*1.25,300+k*0-10,360,12,6,(214,196,160),0) for x0 in(-380,)] if 0 else None
    im=cola(im,letra_g('Liber feodorum',64,(150,40,50)),960-265,260,1.*mola(t,l-.2,12,8),0) if t>l-.2 else im
    for tx,q,x,y in W1:
        if t>q-.05: w=letra_g(tx,80); u=lin(q-.05,q+.42,t); m=w.copy(); m[:,int(w.shape[1]*u):]=0; im=cola(im,m,960+x*1.25,y,1.,0)
    b=pal('h5','bumbulum'); im=solto(im,lambda c:risco(c,[(960+215*1.25-190,640),(960+215*1.25+190,632)],12,(214,46,58))) if t>b+.35 else im; im=pp(im,t,1760,1000,.46,'reta' if t<b else 'o','esq'); im=pop(im,tg('LATIM',(52,92,150),50),300,130,t,lt-.1,1.,-4); return fecha(im)
NOTA10=[(lambda s,c:(ret(c,14,14,150,130,16,(255,250,236),11),A(s))[-1])(*S(180,160))]
def _p10(): a=NOTA10[0].copy(); centro(a,letra('10',fonte(SLAB,92),(196,40,56)),89,76); return a
P10=_p10()
def numero(t):
    T0=C7['h6']; tp,ta,tu=pal('h6','pulo'),pal('h6','assobio'),pal('h6','bumbulum'); pu=min(1,max(0,(t-tp+.05)/.56)); h=300*math.sin(math.pi*pu); des=.40*h; fed=t>=tu; d=t-tu; im=move(SLN,(0,des),1.10,960,420); im=cena(im,((lambda c:tocha(c,0,0,t)),110,420+des,1.),((lambda c:tocha(c,0,0,t,2)),1810,420+des,1.))
    G=[((lambda c,k=k,x=x:pessoa(c,t+k,(CORTE+[REIM,NOBRE])[k],(.8 if x<960 else -.8,-.4 if h>60 else .1),'ri' if fed and k!=1 else 'medo' if fed else 'o' if h>60 else 'sorriso',0.,None,None if not(fed and d>.45) else [(126,80),(170,30),(120,-60)])),x,560+des+(18*math.exp(-d*3)*math.sin(d*30+k) if fed else 0),.74) for k,x in ((4,190),(0,470),(1,1390),(2,1600),(5,1800))]; im=cena(im,*G,mapa=MN)
    im=solto(im,lambda c:elip(c,960,980,190-h*.3,26-h*.045,(40,16,40,.42),0)); g=0. if t<tu-.30 else -.12*sm(tu-.30,tu-.05,t); s,c=S(); c.translate(960,470-h+des); c.rotate(g); c.scale(.86,.86)
    if fed: c.save(); c.translate(130,330); k_=2.3*mola(t,tu,9,6); c.scale(k_,k_); nuvem_pum(c,1.1,t); c.restore()
    if t<ta-.25: B1,B2,bo=(BE_CIMA,BD_CIMA,'grita') if h>16 else (None,None,'sorriso')
    elif t<tu-.30: B1,B2,bo=[(-126,80),(-200,190),(-110,230)],[(126,80),(200,190),(110,230)],'assobia'
    else: B1,B2,bo=([(-126,80),(-210,170),(-150,300)],[(126,80),(230,130),(170,220)],'serra' if not fed else 'ri') if d<.6 else (BE_CIMA,BD_CIMA,'ri')
    pessoa(c,t,ROLA,(0,-.1) if not fed else (.7,.4),bo,1. if tu-.30<t<tu else 0.,B1,B2); im=poe(im,ilumina(A(s),MD,(255,236,190),(8,-2),8))
    if ta-.1<t<tu-.1: im=cena(im,*[((lambda c,k=k:nota(c,((255,206,84),(236,96,128),(90,190,220))[k%3],k)),1120+90*k+140*v,330-60*k-170*v,1.1*min(1,v*5)*(1-.6*v)) for k in range(4) for v in[(t-ta+.1-.06*k)%.9/.9] if t>ta-.1+.10*k])
    if fed: im=cola(im,PUM,1500,190,1.2*mola(t,tu,16,8),-8+5*math.sin(t*40)*math.exp(-d*6)); im=move(im,tremor(t,[(tu,40)]))
    if fed and d>.42:
        for k,(x,y) in enumerate(((190,250),(470,330),(1390,400),(1600,330))): im=cola(im,P10,x+90*(1 if x<960 else 1),y+60,mola(t,tu+.45+.07*k,14,8),(-6,5,-4,6)[k])
    for k,(q,n_) in enumerate(((tp,1),(ta,2),(tu,3))): im=cola(im,NB[k],600+140*k,86,mola(t,q-.05,15,8)*1.0,0) if t>q-.05 else im
    return fecha(im)
def pensou(t):
    T0=C7['h7']; p=pal('h7','pensou'); q=p+.10; im=fundo(CORES[7],.55,960,560); z=mix(.95,1.35,sm(T0,p,t)); f=t>=q; d=t-q; im=pp(im,t,960,1010+330*(z-.95)-30*abs(math.sin(d*10))*math.exp(-d*4)*(d>0),z,'reta' if not f else 'o','camera' if not f else 'dir')
    if f: im=cena(im,((lambda c:nuvem_pum(c,1.1,t)),1330,820,1.1*mola(t,q,12,8)),((lambda c:pipoca(c,1.)),1360+520*d,760-900*d+1500*d*d,1.3,d*9)); im=pop(im,tt('poc!',130,(255,255,255),16,True),1560,420,t,q,1.,8)
    return fecha(im)
def _fazenda():
    s,c=S(); c.set_source(rgrad(960,540,1200,(0,(170,216,130)),(1,(120,180,96)))); c.paint(); r=np.random.default_rng(3); q=((150,200,110),(206,206,120),(180,214,140),(226,196,120),(130,190,110))
    [ret(c,120+i*340,110+j*290,320,270,12,q[(i*2+j)%5],0) for i in range(5) for j in range(3)]; [[risco(c,[(140+i*340,140+j*290+k*30),(420+i*340,140+j*290+k*30)],5,mc(q[(i*2+j)%5],INK,.10)) for k in range(8)] for i in range(5) for j in range(3) if (i+j)%2]; risco(c,[(-20,900),(400,760),(800,820),(1200,640),(1940,700)],64,(90,170,214),.17); risco(c,[(300,-20),(420,300),(700,500),(960,560),(1300,420),(1960,300)],30,(236,210,160),.17); ret(c,900,440,150,110,6,(250,240,220),10); forma(c,[(880,446),(975,350),(1070,446)],(200,80,70),10,.02); [elip(c,r.uniform(100,1820),r.uniform(80,980),r.uniform(26,46),r.uniform(24,40),(80,150,84),8) for _ in range(26)]; ret(c,40,40,1840,1000,26,None,18); ret(c,40,40,1840,1000,26,None,8); return A(s)[...,:3].copy()
FAZ=_fazenda()
def campo(c,w=150,h=96): ret(c,-w/2,-h/2,w,h,4,(76,164,84),6); [ret(c,-w/2+k*w/3,-h/2+2,w/6,h-4,0,(92,182,98),0) for k in range(3)]; ret(c,-w/2+7,-h/2+7,w-14,h-14,0,None,3) if 0 else None; c.new_path(); c.rectangle(-w/2+7,-h/2+7,w-14,h-14); c.move_to(0,-h/2+7); c.line_to(0,h/2-7); c.new_sub_path(); c.arc(0,0,15,0,7); [(c.rectangle(s_*(w/2-7)-(20 if s_>0 else 0),-18,20,36)) for s_ in(-1,1)]; cor(c,(255,255,255)); c.set_line_width(3.4); c.stroke()
def terreno(t):
    T0=C7['h8']; p,s1,u1=pal('h8','propriedade'),pal('h8','sessenta'),pal('h8','futebol'); im=move(FAZ,(0,0),1.12-.12*sm(T0,s1,t)); im=pop(im,tt('PAGAMENTO:',74,(255,255,255),12),960,130,t,T0+.1,1-sm(s1-.5,s1-.3,t),-2); im=pop(im,tt('TUDO ISSO',170,(255,214,74),18,True),960,290,t,p-.1,1-sm(s1-.5,s1-.3,t),-2); n=int(60*lin(s1-.35,u1+.1,t))
    if n: s,c=S(); [(c.save(),c.translate(190+(k%10)*171,170+(k//10)*132),(lambda e:c.scale(e,e))(1.0),campo(c),c.restore()) for k in range(n)]; im=poe(im,A(s)); im=cola(im,tt(str(n),230,(255,214,74),22,True),960,470,1.+.1*(n==60)*math.exp(-max(0,t-u1-.1)*6),-3); im=pop(im,tg('CAMPOS DE FUTEBOL',(40,120,60),58),960,660,t,u1-.35,1.,2)
    return fecha(im)
def conta_(t):
    T0=C7['h9']; p=pal('h9','pum'); im=F_T.copy(); im=cena(im,((lambda c:nuvem_pum(c,1.1,t)),300,450,1.9*mola(t,p-.15,12,8) if t>p-.15 else .001)); im=pop(im,tt('=',240,(255,255,255),20,True),960,450,t,T0+.12,1.,0); m=cv2.resize(FAZ,(640,360),interpolation=cv2.INTER_AREA); l=np.dstack([m,np.full(m.shape[:2],255,np.uint8)]); im=cola(im,l,1440,450,1.05*mola(t,T0+.05,11,8),3); im=pop(im,tt('1 PUM POR ANO',120,(226,240,150),16,True),960,860,t,p-.15,1.,-2); return fecha(im)
FIL=[dict(pele=(222,160,122),cab='curto',cabq=(170,96,50),roupa=(196,110,60),tunica=True,calca=(90,80,110),cinto=(90,60,44)),dict(pele=(222,160,122),cab='pagem',cabq=(150,84,46),roupa=(90,110,170),tunica=True,calca=(80,70,100),cinto=(90,60,44))]
def pai_filho(t):
    T0=C7['h10']; te,p,f,o=pal('h10','terra'),pal('h10','pai'),pal('h10','filho'),pal('h10','obrigação'); im=JAR.copy(); im=leva(im,700,620,1.25); u=sm(p-.1,f+.1,t); V=dict(ROLA,cabq=(200,196,206),barba='curta',barbaq=(214,210,220)); ch=t>=o; d=t-o
    im=cena(im,((lambda c:pessoa(c,t,V,(.8,.1),'ri',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(230,110),(300,60)] if u<1 else None)),540,470,.90),((lambda c:pessoa(c,t,FIL[0],(-.8,.1) if not ch else (0,.7),'ri' if not ch else 'medo',0. if not ch else -1.,[(-126,80),(-220,150),(-130,190)],[(126,80),(220,150),(130,190)],suor=1. if ch else 0.)),1360,470+(16*math.exp(-d*6) if ch else 0),.90),mapa=MD,rim=(255,255,220)); x=mix(830,1360,u); y=mix(500,600,u)-190*math.sin(math.pi*u); im=cena(im,((lambda c:mapa_terra(c,1.)),x,y,.52,.05*math.sin(t*3)))
    if t>o-.22: yy=mix(-260,560,sm(o-.22,o,t)) if not ch else 560+12*math.exp(-d*7)*math.sin(d*30); im=cola(im,OBR,1360,yy+90,.56,-4); im=move(im,tremor(t,[(o,24)]))
    im=pop(im,tg('DE PAI PRA FILHO',(150,110,30),56),960,110,t,p-.1,1.,-2); return fecha(im)
def _obr(): s,c=papel(760,620,(250,234,196),19); ret(c,46,46,668,96,8,(196,40,56),10); a=A(s); centro(a,letra('OBRIGAÇÃO',fonte(SLAB,72),(255,250,236)),380,92); s,c=S(760,620); c.translate(250,390); c.scale(1.35,1.35); nuvem_pum(c,1.1,0.); return poe_l(a,A(s))
OBR=_obr()
def arvore_f(t):
    T0=C7['h11']; Q=[pal('h11','roland'),pal('h11','filho'),pal('h11','neto'),pal('h11','neta')]; im=fundo(CORES[7],.60,960,480); X=[270,730,1190,1650]; P=[ROLA,FIL[0],FIL[1],AGNES]; N=['ROLAND','HUBERT','JEFFREY','AGNES']; s,c=S(); [tubo(c,[(X[k]+190,470),(X[k]+190+80*lin(Q[k+1]-.25,Q[k+1],t),470)],18,(150,96,56),9,.0) for k in range(3) if t>Q[k+1]-.25]; im=poe(im,A(s))
    for k in range(4):
        if t<Q[k]-.12: continue
        def med(c,k=k): elip(c,0,0,196,196,((222,240,190),(255,226,190),(206,222,250),(255,214,226))[k],14); c.save(); c.new_path(); c.arc(0,0,188,0,7); c.clip(); c.translate(0,120); c.scale(.74,.74); pessoa(c,t+k,P[k],(.3,0) if k<3 else (0,0),'ri' if k in(0,3) else 'sorriso',0.,so_cima=True); c.restore()
        im=cena(im,(med,X[k],470,1.0*mola(t,Q[k]-.12,12,8))); im=pop(im,tg(N[k],((60,130,84),(196,110,60),(70,90,160),(196,84,104))[k],56),X[k],720,t,Q[k],1.,(-2,2,-2,2)[k]); im=cena(im,((lambda c:nuvem_pum(c,1.1,t)),X[k]+90,250,.62*mola(t,Q[k]+.05,12,8))) if t>Q[k]+.05 else im
    return fecha(im)
def agnes(t):
    T0=C7['h12']; h,l,c1=pal('h12','herança'),pal('h12','lendo'),pal('h12','contrato'); im=JAR.copy(); im=leva(im,985,560,1.3); tri=t>=l+.05; im=cena(im,((lambda c:pessoa(c,t,AGNES,(0,-.3) if not tri else (.2,.8) if t<c1+.1 else (0,0),'ri' if not tri else 'reta' if t<c1+.1 else 'o',0. if not tri else -1.,BE_CIMA if not tri else [(-126,80),(-200,160),(-130,210)],BD_CIMA if not tri else [(126,80),(200,160),(130,210)])),760,(560-30*abs(math.sin(t*8))) if not tri else 460,.80 if not tri else .92),mapa=MD,rim=(255,255,220))
    if tri: L=mix(120,760,sm(l+.05,c1,t)); s,c=S(); ret(c,640,620,250,L,6,(250,234,196),11); ret(c,618,600,294,40,18,(226,196,140),10); [ret(c,668,670+k*42,(190,150,180)[k%3],12,5,(206,182,140),0) for k in range(int((L-70)/42))]; im=poe(im,A(s)) if 1 else im
    else: im=cena(im,((lambda c:mapa_terra(c,1.)),760,160-(30*abs(math.sin(t*8))),.52)) if t<l+.05 else im
    if t>c1-.15: im=cola(im,OBR,1420,500,1.02*mola(t,c1-.15,11,8),4); s,c=S(); tubo(c,[(890,800),(1060,720)],12,(226,196,140),6) if 0 else None
    im=pop(im,tg('AGNES, 1205',(196,84,104),56),300,120,t,T0+.45,1.,-3); return fecha(im)
def _planta():
    s,c=papel(1500,860,(244,228,190),23); [ret(c,150,y,1200,90,10,(206,170,120),9) for y in(200,560)]; [ret(c,180+k*146,y+(-86 if y==200 else 100),120,72,8,(250,240,216),7) for y in(200,560) for k in range(8)]; ret(c,600,340,300,170,12,(190,90,80),9); a=A(s); centro(a,letra('O REI',fonte(SLAB,60),(255,250,236)),750,425); return a
PLA=_planta()
def malabares(c,t,P,sopro=0.):
    a1,a2=[(-126,80),(-200,130),(-130,40+30*math.sin(t*9))],[(126,80),(200,130),(130,40-30*math.sin(t*9))]; pessoa(c,t,P,(0,-.7),'sorriso' if sopro<=0 else 'medo',0.,a1,a2,so_cima=True); 
    for k in range(4): u=(t*.9+k/4)%1; x=mix(-130,130,u) if k%2 else mix(130,-130,u); y=30-420*math.sin(math.pi*u); elip(c,x+sopro*(300+90*k),y-sopro*80*k,34,34,((214,60,66),(255,206,84),(70,160,210),(90,180,110))[k],9)
JOG=dict(pele=(240,190,160),cab='curto',cabq=(190,90,40),chapeu='capuz',chapq=(196,60,80),roupa=(230,170,60),roupa2=(196,60,80),tunica=True)
def irlanda(t):
    T0=C7['h13']; i,s1,l,m=pal('h13','irlanda'),pal('h13','salão'),pal('h13','lugar'),pal('h13','malabaristas'); tu=pal('h13','turma')
    if t<pal('h13','do',1)-.10 if I['h13'][2] and False else t<m-.62:
        im=fundo((60,130,100),.50,960,520); im=cola(im,PLA,960,520,1.02*mola(t,max(T0+.05,i-.35),10,8),-1) if t>i-.35 else im; im=cena(im,*[((lambda c,k=k,P=P:(c.save(),c.translate(130,330),(lambda e:c.scale(e,e))(1.3*mola(t,T0+.55+.2*k,10,6)+.001),nuvem_pum(c,1.1,t+k),c.restore(),pessoa(c,t+k,P,(0,0) if k else (.8*math.sin(t*6),0),'ri' if k else 'o',0.,BE_CIMA if k else None,BD_CIMA if k else None))),x,560+500*(1-min(1.03,mola(t,T0+.05+.22*k,10,7))),.74) for k,(P,x) in enumerate(((ROLA,960),(dict(ROLA,chapq=(214,120,60),roupa=(214,120,60),roupa2=(60,110,160),pele=(236,186,156)),420),(dict(ROLA,chapq=(90,110,190),roupa=(90,110,190),roupa2=(220,190,70),pele=(160,104,72)),1500)))],mapa=MD,rim=(255,250,220)) if t<i-.35 else im; im=pop(im,tt('NEM O ÚNICO?!',110,(255,214,74),16,True),960,110,t,T0+.4,1-sm(i-.5,i-.35,t),-3) if t<i-.35 else im; im=pop(im,tg('SALÃO DE TARA, IRLANDA',(40,120,80),52),960,90,t,i-.05,1.,0)
        X=960+(180+4*146+60-750)*1.02; Y=520+(560+136-430)*1.02
        if t>tu-.1: s,c=S(); k=.5+.5*math.sin(t*9); ret(c,X-74,Y-50,148,100,12,None,12); c.new_path(); c.rectangle(X-68,Y-44,136,88); cor(c,(214,46,58)); c.set_line_width(12+4*k); c.stroke(); im=poe(im,A(s)); im=cena(im,((lambda c:nuvem_pum(c,1.1,t)),X-34,Y+4,.46*mola(t,tu-.1,12,8))); im=pop(im,tt('RESERVADO',84,(214,46,58),0),X-120,Y-150,t,l-.1,1.,-4)
        return fecha(im)
    im=move(SLN,(0,0),1.05); sp=m+.55; f=t>=sp; d=max(0,t-sp); im=cena(im,((lambda c:malabares(c,t,JOG,min(1.,d*2.2))),640,470,.92),((lambda c:pessoa(c,t,ROLA,(-.7,.2) if not f else (0,0),'sorriso' if not f else 'ri',0.,[(-126,80),(-200,190),(-90,250)],[(126,80),(200,190),(90,250)],so_cima=True)),1300,480,.92),mapa=MD,rim=(255,226,180)); im=cena(im,((lambda c:nuvem_pum(c,1.1,t)),1060,700,-1.7*mola(t,sp,10,7))) if f else im
    im=solto(im,lambda c:(ret(c,-40,770,2000,60,10,(176,116,76),12),cor(c,(124,78,56)),c.rectangle(0,836,W,300),c.fill())); im=pop(im,tg('MALABARISTA',(196,60,80),50),640,890,t,m-.15,1.,-2); im=pop(im,tg('ESSA TURMA',(60,130,84),50),1300,890,t,m-.45,1.,2); return fecha(move(im,tremor(t,[(sp,22)])))
def aceita7(t):
    o=pal('h14','olha')
    if t<o-.14: return aceita(7,t,C7['h14']+.06)
    im=FUNDO[7].copy(); a=pal('h14','ano'); im=cena(im,((lambda c:pessoa(c,t,ROLA,(0,0),'ri',0.,[(-126,80),(-200,190),(-110,230)],[(126,80),(230,30),(190,-90)])),620,470,.96),mapa=MD,rim=(255,250,210)); im=pop(im,tt('SÓ 1 VEZ',150,(255,255,255),18,True),1320,380,t,pal('h14','só')-.1,1.,-3); im=pop(im,tt('POR ANO',150,(255,214,74),18,True),1320,560,t,a-.2,1.,2); return fecha(pp(im,t,1320,1000,.52,'reta','camera'))
def vaga7(t):
    c=C7
    if t<c['h2']: return anuncio7(t)
    for k,f in enumerate((documento,titulo,natal,latim,numero,pensou,terreno,conta_,pai_filho,arvore_f,agnes,irlanda),2):
        if t<c[f'h{k+1}']: return corta(f(t),t,c[f'h{k}'])
    return corta(aceita7(t),t,c['h14'])
def quadro7(t): return passagem(t,F7,A7,7,vaga6,vaga7,'Corte do rei da Inglaterra',pal('h1','última')) if t<A7+.34 else vaga7(t)
if __name__=='__main__': linha(lambda t:legenda(quadro7(t),t))
