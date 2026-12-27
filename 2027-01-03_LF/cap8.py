# final: a lista, o comentario, o museu do futuro, a ervilha e a contratacao da Pipo
from cap7 import *
FB=bool(os.environ.get('FB')); C8={k:ini(k) for k in(f'i{i}' for i in range(1,8))}
if FB:   # fala sem "curte" para o Facebook
    _f=json.load(open(B+'/work/timing.json'))['fb']; I['i7']=(I['i7'][0],I['i7'][0]+_f['dur'],_f['words']); LEG[:]=[x for x in LEG if x[0]<I['i7'][0]-.1]; g=[]
    for w in _f['words']:
        g.append(w)
        if w[0][-1] in '.,' and len(g)>2 or len(g)>=6: LEG.append([g[0][1]-.05,g[-1][1]+g[-1][2]+.3,g]); g=[]
    if g: LEG.append([g[0][1]-.05,g[-1][1]+g[-1][2]+.3,g])
    for x,y in zip(LEG,LEG[1:]): x[1]=min(x[1],y[0])
FIMV=round((I['i7'][1]+1.75)*30)/30
NUM=('um','dois','três','quatro','cinco','seis','sete'); NOMES=('DESPERTADOR','CUTUCADOR','MÚSICO DE DENTISTA','FAREJADOR','EREMITA','BANHEIRO DO REI','BUMBULUM')
FN8={k:luzes(560,520,mc(q,(255,255,255),.55),q) for k,q in CORES.items() if k<8}
def item(k):
    n=k+1; b=BO[n]; l=tt(NOMES[k],50,(255,255,255),9); h=max(110,l.shape[0]); a=np.zeros((120,l.shape[1]+140,4),np.uint8); b2=cv2.resize(b,(108,108),interpolation=cv2.INTER_AREA); a[6:114,4:112]=b2; y=(120-l.shape[0])//2; a[y:y+l.shape[0],122:122+l.shape[1]]=l; return a
ITEM=[item(k) for k in range(7)]
def lista(im,t,Q,x0=1130):
    for k in range(7):
        if t>Q[k]-.1: e=mola(t,Q[k]-.1,14,8); l=ITEM[k]; im=cola(im,l,x0+l.shape[1]/2*1.+0,130+k*122,e*(1.+.06*math.exp(-abs(t-Q[k]-.15)*7)),0)
    return im
def ator(k,t,q):
    if k==0: return [((lambda c:pessoa(c,t,MARY,(.7,-.3),'sopra' if (t-q)%1.6>.8 else 'sorriso',0.,[(-126,80),(-190,150),(96,-46)],[(126,80),(230,60),(170,-70)])),540,470,.94),((lambda c:canudo(c,(0,0),(230,-34))),544,470-72*.94,.94)]
    if k==1: return [((lambda c:(IG.vara(c,(150,460),(236,-330),24),IG.bola(c,239,-356,40),IG.cutu(c,t,0.,((-150,200),(188,110)),'sorriso',(.4,.2)))),540,480,.92)]
    if k==2: return [((lambda c:PA.musico(c,2,t,1.)),600,560,1.15)]
    if k==3: return [((lambda c:CF.farejador(c,t,(.7,.1),'serra',.5+.5*math.sin(t*12),'aponta')),500,410,.96)]
    if k==4: return [((lambda c:pessoa(c,t,erem(.9),(0,.1),'reta',1.)),540,470,.94)]
    if k==5: return [((lambda c:pessoa(c,t,NOBRE,(0,0),'ri',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(230,90),(260,-10)])),500,460,.94),((lambda c:toalha(c)),500+262*.94,460,.9,.06*math.sin(t*5)),((lambda c:pregador(c)),500,460-118*.94,.76)]
    return [((lambda c:pessoa(c,t,ROLA,(.7,.4),'ri',0.,[(-126,80),(-210,170),(-150,300)],[(126,80),(230,130),(170,220)],gira=0.)),500,460,.94)]
QN=None
def qual(t):
    global QN
    if QN is None: QN=[pal('i1',x,1 if x=='um' and 0 else 0) for x in NUM]
    k=max([i for i in range(7) if t>=QN[i]-.14],default=-1)
    if k<0: im=AG.copy(); im=cena(im,*[]) ; 
    if k<0:
        for j,(x,y,g) in enumerate(POSC): im=cola(im,CT[j+1],x,y-10*abs(math.sin(t*5+j)),.84,g)
        s,c=S(); ret(c,86,276,308,606,6,(170,104,76),10); ret(c,86+55,320,197,220,6,(150,214,226),8); elip(c,351,600,14,14,OURO,7); im=poe(im,A(s)); q=pal('i1','qual'); im=pp(im,t,330,1000,.62,'reta' if t<q else 'sorriso','camera'); im=cena(im,((lambda c:mala(c)),480,946,.90)); return fecha(pop(im,tt('QUAL É A SUA?',130,(255,214,74),17,True),1200,480,t,q-.1,1.,-3))
    im=FN8[k+1].copy(); u=min(1.03,mola(t,QN[k]-.14,11,8)); L=ator(k,t,QN[k]); d=t-pal('i1','bumbulum') if k==6 else -1
    if d>=0: im=cena(im,((lambda c:nuvem_pum(c,1.1,t)),640,790,1.9*mola(d,0,9,6)))
    im=cena(im,*[(f,x-900*(1-u),y,e,*r) for f,x,y,e,*r in L],mapa=MD,rim=(255,250,220)); im=lista(im,t,QN)
    if d>=0: im=move(im,tremor(t,[(t-d,26)]))
    return fecha(im)
def _caixa():
    s,c=S(1100,330); ret(c,14,14,1070,300,34,(255,255,255),12); elip(c,120,120,66,66,(120,190,230),9); ret(c,214,76,810,96,48,(238,240,246),8); ret(c,760,206,264,80,40,(40,110,230),9); a=A(s); centro(a,letra('COMENTAR',mont(900,38),(255,255,255)),892,246); return a
CXA=_caixa()
def comenta(t):
    T0=C8['i2']; n=pal('i2','número'); im=fundo((60,120,170),.55,960,420); im=cola(im,CXA,960,470,1.15*mola(t,T0+.02,11,8),0); k=int((t-T0)*5); d=(5,2,7,1,4,6,3)[min(6,k)%7]
    if t>T0+.25: im=cola(im,tt(str(d),84,INK,0,True,INK),740,418,1.,0) if (t*3)%1<.8 or t>n else im
    im=pp(im,t,960-550*1.15+120*1.15,486,.17,'sorriso','camera'); im=pop(im,tt('SÓ O NÚMERO',150,(255,214,74),18,True),960,170,t,n-.35,1.,-2); im=pp(im,t,1640,1000,.52,'sorriso','esq',30*abs(math.sin(t*7))); return fecha(im)
def _ponto(): s,c=S(420,560); ret(c,20,60,380,480,20,(120,126,150),13); ret(c,60,100,300,190,12,(40,46,70),10); ret(c,120,360,180,26,8,(30,30,46),8); a=A(s); centro(a,letra('06:00',mont(900,72),(140,250,170)),210,196); return a
PTO=_ponto()
def segunda(t):
    T0=C8['i3']; n,s1=pal('i3','normal'),pal('i3','segunda'); im=np.full((H,W,3),(150,170,160),np.uint8); s,c=S(); c.set_source(grad(0,0,0,860,(0,(150,166,176)),(1,(186,196,196)))); c.paint(); [ret(c,x,0,8,860,0,(130,146,158),0) for x in range(0,W,160)]; c.rectangle(0,860,W,230); cor(c,(120,116,130)); c.fill(); risco(c,[(-10,860),(W+10,860)],11); im=A(s)[...,:3].copy(); im=cola(im,PTO,1730,400,.92,0); dx=-190-60*lin(T0,C8['i4'],t)
    G=[((lambda c:pessoa(c,t,MARY,(.6,.2),'reta',0.,pisca=.45)),0,.66,520),((lambda c:IG.cutu(c,t,0.,((-150,200),(150,200)),'reta_',(.4,.4))),1,.62,520),((lambda c:PA.musico(c,2,0.,0.)),2,.66,540),((lambda c:CF.farejador(c,t,(.5,.4),'x',0.,'baixo')),3,.60,490),((lambda c:pessoa(c,t,erem(.8),(.5,.3),'reta',0.,pisca=.45)),4,.66,520),((lambda c:pessoa(c,t,NOBRE,(.5,.3),'reta',0.,pisca=.45)),5,.66,520),((lambda c:pessoa(c,t,ROLA,(.5,.3),'o' if (t*.7)%1>.5 else 'reta',0.,pisca=.45)),6,.66,520)]
    im=cena(im,*[(f,1560-k*250+dx+120,y+6*math.sin(t*2+k),e) for f,k,e,y in G],mapa=MD,rim=(255,255,240)); im=pop(im,tt('SEGUNDA-FEIRA',130,(255,255,255),17,True),900,130,t,s1-.1,1.,-2); im=cena(im,*[((lambda c,k=k:CF.caneca(c,0,0,.42,t+k)),1560-k*250+dx+120+60,700,1.) for k in(0,2,5)]); im=solto(im,lambda c:(ret(c,-40,890,2000,240,0,(92,98,120),12),[forma(c,[(k*120-20,890),(k*120+40,890),(k*120+10,934),(k*120-50,934)],(250,206,70),0,.0) for k in range(18)],risco(c,[(-10,936),(W+10,936)],9),risco(c,[(-10,890),(W+10,890)],12))); return fecha(im)
def _museu():
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(30,34,70)),(1,(70,80,140)))); c.paint(); [ret(c,x,0,16,860,0,(90,220,240,.14),0) for x in range(60,W,240)]; c.rectangle(0,860,W,230); c.set_source(grad(0,860,0,H,(0,(110,120,170)),(1,(60,66,110)))); c.fill(); risco(c,[(-10,860),(W+10,860)],11); risco(c,[(-10,876),(W+10,876)],5,(120,240,250)); return A(s)[...,:3].copy()
MUS_=_museu()
def vitrine(c,q=(120,240,250)): ret(c,-250,-420,500,640,26,(190,230,250,.20),13); ret(c,-280,210,560,110,14,(70,76,120),12); [risco(c,[(-210+k*34,-380),(-236+k*34,-200)],8,(255,255,255,.5)) for k in(0,1)]
def museu(t):
    T0=C8['i4']; p,cc,m,g=pal('i4','passeador'),pal('i4','cem'),pal('i4','testador'),pal('i4','gente'); cx=pal('i4','caixa'); im=MUS_.copy(); Q=[p-.2,m-.2,g-.2]; im=pop(im,tt('MUSEU DE 2126',104,(140,240,250),15,True),960,84,t,T0+.12,1.,0); T_=('PASSEADOR DE CACHORRO','TESTADOR DE COLCHÃO','ABRIDOR DE CAIXA')
    for k,x in enumerate((340,960,1580)):
        if t<Q[k]:
            t0=T0+.38+.2*k; e=mola(t,t0,11,8)
            if e>.01: im=cena(im,((lambda c:(ret(c,-236,-406,472,612,20,(34,38,78),0),vitrine(c))),x,580,.94*e)); im=pop(im,tt('?',250,(255,214,74),18,True),x,500+8*math.sin(t*3+k),t,t0+.12,1.,5*math.sin(t*2.4+k*2))
            continue
        e=mola(t,Q[k],11,8); 
        if k==0: L=[((lambda c:pessoa(c,t,HOJE[0],(0,0),'ri',0.,[(-126,80),(-190,190),(-90,250)],[(126,80),(200,190),(110,250)])),x-70,500,.62*e),((lambda c:cao(c,t,(214,150,84),0.)),x+110,690,.62*e),((lambda c:cao(c,t+1,(240,232,220),0.)),x-20,720,.42*e)]
        elif k==1: L=[((lambda c:(ret(c,-230,40,460,110,30,(240,244,252),11),[risco(c,[(-190+j*76,50),(-190+j*76,140)],5,(206,212,230)) for j in range(6)],c.translate(-120,20),c.rotate(-1.35),c.scale(.62,.62),rosto(c,t,HOJE[2],(0,0),'ronca',0.,pisca=1.))),x+52,580,.74*e),((lambda c:forma(c,[(-150,0),(-60,-70),(120,-60),(210,10),(210,50),(-150,50)],(120,90,200),10,.15)),x+66,591,.74*e)]
        else: ab=t>cx; L=[((lambda c:pessoa(c,t,HOJE[1],(-.2,.4) if not ab else (0,0),'o' if ab else 'sorriso',0.,[(-126,80),(-190,170),(-110,230)],[(126,80),(190,170),(110,230)],so_cima=True)),x-10,480,.66*e),((lambda c:(forma(c,[(-110,-60),(-170,-120),(-60,-90)],(206,160,104),9,.04),forma(c,[(110,-60),(170,-120),(60,-90)],(206,160,104),9,.04),ret(c,-110,-64,220,150,6,(214,168,110),10),ret(c,-14,-64,28,150,0,(240,214,160),0))),x-10,690,.9*e),((lambda c:(ret(c,-50,-34,100,68,12,(50,54,74),9),elip(c,-64,0,26,26,(120,190,230),8),risco(c,[(0,34),(-30,170)],10),risco(c,[(0,34),(30,170)],10))),x+190,560,.8*e)]
        im=cena(im,*L,mapa=MD); im=cena(im,((lambda c:vitrine(c)),x,580,.94*(.9+.1*e))); im=pop(im,tg(T_[k],(70,60,140),30),x,832,t,Q[k]+.1,1.,0)
    xr=mix(-200,1700,lin(T0,C8['i5'],t)); im=cena(im,((lambda c:robo(c,t)),xr,930,.40),((lambda c:robo(c,t+1,(220,160,190))),xr-190,940,.34)); return fecha(im)
def _quarto26():
    s,c=S(); c.set_source(grad(0,0,0,860,(0,(80,96,150)),(1,(120,130,180)))); c.paint(); c.rectangle(0,850,W,240); cor(c,(96,80,110)); c.fill(); risco(c,[(-10,850),(W+10,850)],11); ret(c,300,120,300,220,8,(240,236,226),10); flor(c,450,230,50,(236,120,140),(250,214,120)); return A(s)[...,:3].copy()
Q26=cv2.add(_quarto26(),halo(1530,360,800,(160,190,255),.30))
def janela26(c,ac=0.): ret(c,1330,120,400,460,8,(236,226,206),12); ret(c,1352,142,356,416,2,mc((60,80,150),(250,214,150),ac),8); risco(c,[(1530,146),(1530,554)],12,(236,226,206))
def amanha(t):
    T0=C8['i5']; d,to=pal('i5','despertador'),pal('i5','tocar'); im=Q26.copy(); im=solto(im,lambda c:janela26(c)); toca=t>to-.1; sx=8*math.sin(t*70)*toca; im=cena(im,((lambda c:cama(c,t,HOJE_D,0. if not toca else 0.,0.)),300,640,1.0),mapa=MN); s,c=S(); ret(c,1060,700,200,40,8,(150,110,90),10); ret(c,1080,740,160,200,6,(120,86,76),10); im=poe(im,A(s)); im=cena(im,((lambda c:(ret(c,-56,-100,112,190,18,(40,44,60),10),ret(c,-46,-84,92,156,8,(90,150,230) if not toca else (240,90,90),0))),1160+sx,610,1.,.06*math.sin(t*60)*toca)); im=cola(im,tt('06:00',30,(255,255,255),0),1160+sx,600,.8,0)
    if toca: im=pop(im,tt('TRIIIM!',120,(255,214,74),16,True),1160,380,t,to-.1,1.,6*math.sin(t*46)); im=solto(im,lambda c:[(c.new_path(),c.arc(1160,600,120+k*50+10*math.sin(t*30),-.6,.6),cor(c,(255,250,236)),c.set_line_width(12),c.stroke(),c.new_path(),c.arc(1160,600,120+k*50+10*math.sin(t*30),2.54,3.74),cor(c,(255,250,236)),c.set_line_width(12),c.stroke()) for k in(0,1)])
    return fecha(pp(im,t,1800,1010,.42,'reta','esq'))
HOJE_D=dict(HOJE[0],roupa=(120,190,170))
def ervilha_(t):
    T0=C8['i6']; e,j=pal('i6','ervilha'),pal('i6','janela'); im=Q26.copy(); im=solto(im,lambda c:janela26(c)); s,c=S(); c.save(); c.rectangle(1352,142,356,416); c.clip(); c.translate(1590,560); c.scale(.62,.62); k=min(1.03,mola(t,e-.3,10,7)) if t>e-.3 else 0; c.translate(0,500*(1-k)); pessoa(c,t,MARY,(-.8,0),'sopra' if t<j+.2 else 'ri',0.,so_cima=True); canudo(c,(-4,-72),(-190,-110)); c.restore(); risco(c,[(1530,146),(1530,554)],12,(236,226,206)); im=poe(im,A(s)); H_=[e+.12,e+.42,j+.05]; ac=t>=H_[0]
    im=cena(im,((lambda c:cama(c,t,HOJE_D,1. if ac else 0.,.8*math.exp(-(t-H_[0])*4)*abs(math.sin((t-H_[0])*9+.5)) if ac else 0.,(.9,-.6))),300,640,1.0),mapa=MN); s,c=S(); ret(c,1060,700,200,40,8,(150,110,90),10); ret(c,1080,740,160,200,6,(120,86,76),10); im=poe(im,A(s))
    for i,h in enumerate(H_):
        if t>=h: d=t-h; s,c=S(); ervilha(c,1420-150*d-30*i,300+50*i+60*d+900*d*d,16,t); (IG.estrela(c,1426,300+50*i,70*(.6+.4*mola(d,0,26,12)),i) if d<.2 else None); im=poe(im,A(s)); im=cola(im,tt('TEC!',80,(170,226,110),13,True),(1200,1120,1230)[i],(200,320,120)[i],mola(t,h,17,8),(-8,6,-3)[i])
    return fecha(pp(im,t,1800,1010,.42,'sorriso','esq'))
VPR=cb('CONTRATADA!',(20,130,74),130)
def _sinal(tx,q): l=letra(tx,mont(900,60),(255,255,255)); s,c=S(l.shape[1]+190,150); ret(c,14,14,l.shape[1]+160,120,40,q,11); a=A(s); a[(150-l.shape[0])//2:(150-l.shape[0])//2+l.shape[0],140:140+l.shape[1]]=poe_l(a[(150-l.shape[0])//2:(150-l.shape[0])//2+l.shape[0],140:140+l.shape[1]],l); return a
SG,CU=_sinal('SEGUE',(214,46,58)),_sinal('CURTE',(40,110,220))
def _icones():
    global SG,CU
    s,c=S(SG.shape[1],150); c.translate(84,76); forma(c,[(-26,-30),(30,0),(-26,30)],(255,255,255),0,.02); SG=poe_l(SG,A(s)); s,c=S(CU.shape[1],150); c.translate(84,80); ret(c,-36,-14,18,46,4,(255,255,255),0); forma(c,[(-10,-10),(6,-24),(10,-48),(28,-40),(24,-14),(44,-12),(40,30),(-10,32)],(255,255,255),0,.14); CU=poe_l(CU,A(s))
_icones()
def contratada(t):   # a Pipo faz o numero e e aprovada
    T0=C8['i7']; se,pi,sm_,v=pal('i7','segue'),pal('i7','pipopop'),pal('i7','sempre'),pal('i7','vaga'); cu=pal('i7','curte') if not FB else None; tp=T0+.55; pu=min(1,max(0,(t-tp)/.6)); h=300*math.sin(math.pi*pu); q=v-.02; f=t>=q; d=t-q; im=move(SLN,(0,0),1.10,960,420); im=cena(im,((lambda c:tocha(c,0,0,t)),110,420,1.),((lambda c:tocha(c,0,0,t,2)),1810,420,1.))
    im=cena(im,*[((lambda c,P=P,k=k,x=x:pessoa(c,t+k,P,(.8 if x<960 else -.8,-.3 if h>40 else .2),'ri' if f else 'sorriso' if h<40 else 'o',0.,BE_CIMA if f else None,BD_CIMA if f else None)),x,540-(20*abs(math.sin(t*9+k)) if f else 0),.72) for k,(P,x) in enumerate(((REIM,200),(CORTE[0],440),(ROLA,1480),(AGNES,1720)))],mapa=MN,rim=(255,220,160))
    im=solto(im,lambda c:elip(c,960,985,170-h*.3,22-h*.04,(40,16,40,.42),0)); w=1. if pi-.1<t<sm_-.1 else 0.; im=pp(im,t,960+6*math.sin(t*40)*(v-.35<t<v),990-24*0,.98,'o' if w or f and d<.3 else 'sorriso' if t<v-.35 or f else 'reta','camera' if not f else 'cima',h+(40*abs(math.sin(d*8))*math.exp(-d*1.5) if f else 0))
    if w: im=cena(im,*[((lambda c,k=k:nota(c,((255,206,84),(236,96,128),(90,190,220))[k%3],k)),1120+80*k+110*u,560-60*k-150*u,1.*min(1,u*5)*(1-.6*u)) for k in range(3) for u in[(t-pi-.08*k)%.9/.9] if t>pi+.1*k])
    if f: n=26; s,c=S(); [(c.save(),c.translate(960+math.cos(a)*r_*min(d,1.2),700+math.sin(a)*r_*min(d,1.2)*1.1+760*d*d-120*d),c.rotate(d*6+k),pipoca(c,.62+.3*(k%3)/2),c.restore()) for k in range(n) for a,r_ in[(-math.pi*(k+.5)/n,520+(k*137%5)*120)]]; im=poe(im,A(s)); im=pop(im,tt('POC!',210,(255,250,232),20,True),960,190,t,q,1-sm(q+.42,q+.55,t),-4); im=pop(im,tt('CONTRATADA!',170,(150,250,170),18,True),960,190,t,q+.50,1.,-3); im=move(im,tremor(t,[(q,38),(q+.58,20)]))
    if cu and t<v+9: im=pop(im,CU,380,880,t,cu-.08,1.*(1+.08*math.exp(-abs(t-cu-.2)*8)),3)
    im=pop(im,SG,1540,880,t,se-.08,1.*(1+.08*math.exp(-abs(t-se-.2)*8)),-3); return fecha(im)
def final(t):
    c=C8
    for k,f in enumerate((qual,comenta,segunda,museu,amanha,ervilha_),1):
        if t<c[f'i{k+1}']: return corta(f(t),t,c[f'i{k}'])
    return corta(contratada(t),t,c['i7'])
import cap1 as _c1
def quadro8(t):      # o video inteiro: cada quadroN so vale da vaga N-1 (ja aberta) ate a vaga N
    if t>=C8['i1']: return final(t)
    if t<C1['b9']: return _c1.quadro(t)
    for lim,f in((A2,quadro2),(A3,quadro3),(A4,quadro4),(A5,quadro5),(A6,quadro6)):
        if t<lim+.34: return f(t)
    return quadro7(t)
if __name__=='__main__': linha(quadro8 if os.environ.get('SEM_LEG') else (lambda t:legenda(quadro8(t),t)))      # SEM_LEG=1: sem legenda, para os cortes em pe
