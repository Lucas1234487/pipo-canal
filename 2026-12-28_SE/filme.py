# linha do tempo do short de terror: duas aberturas (A: o mapa; B: o corredor) e o mesmo corpo. V=A|B python3 filme.py folha|grande saida.jpg t t | corpo saida.mkv A|B|- q0 q1
from sombra import *
import cairo
B='/tmp/cuba3'; VER=(sys.argv[3] if len(sys.argv)>3 and sys.argv[1]=='corpo' else os.environ.get('V','A')); VER='A' if VER=='-' else VER
TM=json.load(open(f'{B}/timing_{VER}.json')); DS=2.6 if VER=='B' else 0.; FIM=44.8-DS; CB=311/30      # DS: a B anda 78 quadros antes
C1,C2,C2b,C2c,C3,C4,C5,C5b,C6,C6b,C7=CB,15.40,19.66,20.80,21.92,25.82,30.72,32.12,36.56,38.76,41.16
def tag(tx,q=VERM_,z=66,qt=(255,255,255)): return lado(tx,q,z,qt)
def pipin(im,t,x=950,y=1850,e=.36,boca='o',olhar='esq',p=0.,luz=1.): return com_pipo(im,x=x,y=y,esc=e,t=t,boca=boca,olhar=olhar,pula=p,luz=luz)
def zum(im,z,cx,cy,sh=(0,0),g=0.): M=cv2.getRotationMatrix2D((cx,cy),g,z); M[:,2]+=sh; return cv2.warpAffine(im,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
def pop(im,l,x,y,t,t0,e=1.,g=0.): return cola(im,l,x,y,e*mola(t,t0,14,9),g) if t>t0 else im
def bate_(im,l,x,y,t,t0,e=1.,g=-6): return cola(im,l,x,y,e*(1+1.5*max(0,1-(t-t0)/.10)),g) if t>=t0 else im
def pisca(im,t,t0,d=.16,q=(255,255,255),f=1.): k=f*max(0,1-(t-t0)/d); return cv2.addWeighted(im,1-k,np.full_like(im,q[::-1]),k,0) if 0<=t-t0<d else im
def corte(im,t,ini,sh=(0,0),z=1.02,f=.30): return zum(pisca(im,t,ini,.10,(255,60,50),f),z,540,960,sh)
def falha(im,t,k,s=3):   # defeito de fita
    if k<=0: return im
    r=np.random.default_rng(int(t*30)*7+s); o=im.copy()
    for _ in range(int(3+10*k)): y=int(r.uniform(0,H-90)); h=int(r.uniform(8,80)); d=int(r.uniform(-150,150)*k); o[y:y+h]=np.roll(im[y:y+h],d,1)
    d=int(16*k); o[...,2]=np.roll(o[...,2],d,1); o[...,0]=np.roll(o[...,0],-d,1); o[::4]=cv2.convertScaleAbs(o[::4],alpha=1-.45*k); return o
def rot(im,*L):   # letreiros por cima do acabamento
    for o in L: im=o[0](im,*o[1:])
    return im
# ---------- placa de alerta
def _alerta(n):
    s,c=S(860,250); ret(c,12,12,836,226,18,(16,12,18),0); c.save(); c.new_path(); c.rectangle(12,12,836,40); c.rectangle(12,198,836,40); c.clip()
    for k in range(-2,20): c.new_path(); c.move_to(k*62,52); c.line_to(k*62+40,12); c.line_to(k*62+71,12); c.line_to(k*62+31,52); c.close_path(); cor(c,(255,206,40)); c.fill(); c.new_path(); c.move_to(k*62,238); c.line_to(k*62+40,198); c.line_to(k*62+71,198); c.line_to(k*62+31,238); c.close_path(); c.fill()
    c.restore(); c.new_path(); c.rectangle(12,12,836,226); cor(c,(0,0,0)); c.set_line_width(12); c.stroke(); a=A(s); l=letra(f'ALERTA {n}',mont(900,124),(255,255,255),0); h,w=l.shape[:2]; y,x=125-h//2,430-w//2; a[y:y+h,x:x+w]=poe_l(a[y:y+h,x:x+w],l); return a
ALE={n:_alerta(n) for n in(1,2,3)}
def alerta(im,n,t,t0,y=300,fim=9e9,e=1.):
    if not t0<=t<fim: return im
    u=t-t0; k=max(0,1-u/1.5); g=u*7; im=soma(im,[(540+700*math.cos(g),300+120*math.sin(g),520,(190,14,14),.75*k)]) if k>0 else im
    return im if u<.62 and int(u*14)%4==3 else bate_(im,ALE[n],540,y,t,t0,e,-2)
# ================= ABERTURA A
def _braco_s():
    s,c=S(); braco_b(c,540,1396); return tinge(ganho(A(s),.10),PRETO_,.6)
BRS=_braco_s(); BRILHO=cv2.GaussianBlur(ILE[...,3],(0,0),9)
def aura(t):
    TOCA=1.42; ap=min(1,max(0,(t-TOCA+.05)/.06)); on=sm(-.06,.02,t); im=SALAS.copy(); im=acende(im,mc((40,30,40),(255,200,200),on),[(540,820,560,(255,90,80),.5*on)]); im=sombra(im,540,930,1.13,t,on*(1.+.10*math.sin(t*31)+.9*math.exp(-abs(t-.10)*12)),.45+.55*sm(0,.5,t),dx=3*math.sin(t*50)*(t<.4))
    m=MESAM; hx,hy=na_mesa(*HAV_); im=poe(im,m); k=.55+.45*math.sin(t*12) if t<.74 or t>1.2 else (.15 if int(t*24)%2 else 1.); q=cv2.warpPerspective(BRILHO[640:1640],PMES,(W,H)); im=cv2.add(im,cv2.merge([cv2.convertScaleAbs(q,alpha=a*(k+.6*ap)) for a in(.10,.12,.62)]))
    y=hy-84*(1-sm(.70,TOCA,t)**2)+(6 if ap else 0); s,c=S()
    if ap: u=t-TOCA; [(c.save(),c.translate(hx,hy),c.scale(1,.42),c.new_path(),c.arc(0,0,20+v*620*u,0,7),c.restore(),cor(c,(255,90,70,max(0,1-u*2.2))),c.set_line_width(9),c.stroke()) for v in(1,.6)]
    im=poe(im,A(s)); im=poe(im,cv2.warpAffine(BRS,np.float32([[.8,0,hx-540*.8],[0,.8,y-1396*.8]]),(W,H))); im=soma(im,[(hx,hy,90,(200,40,30),.35+.9*ap)])
    d=sm(1.50,1.93,t)**2; z=1.+.05*sm(0,1.4,t)+1.9*d; return pelicula(zum(im,z,mix(540,hx,d),mix(900,hy,d),tremor(t,[(.02,26),(TOCA,26)])),t)
_rn=np.random.default_rng(4); _n=cv2.resize(_rn.uniform(0,1,(60,34)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); _n2=cv2.resize(_rn.uniform(0,1,(240,135)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR); DQ=np.hypot(np.arange(W)[None]-HAV_[0],np.arange(H)[:,None]-HAV_[1]).astype(np.float32)+110*(_n-.5)+46*(_n2-.5); BOX=(slice(820,1300),slice(0,W)); VT=540.; BUM=3.20
def ilha_some(im,R):   # a ilha queimada ate o raio R
    if R<=0: return poe(im,ILC)
    l=ILC.copy(); d=DQ[BOX]; a=l[BOX]; v=(d>R); viv=a[...,3]>0; a[~v]=0; b=viv&v&(d<R+34); a[b]=(40,120,255,255); b=viv&v&(d<R+13); a[b]=(190,236,255,255); b=viv&v&(d>=R+34)&(d<R+110); a[b]=(a[b]*np.array([.35,.35,.45,1.])).astype(np.uint8); l[BOX]=a; return poe(im,l)
def mapa_base(t,esc=0.,car=('Cuba','País no Caribe'),pin=None,R=0.,brasas=True,ui=True):
    im=MAPAC.copy(); im=ilha_some(im,R); im=acende(im,mc((255,255,255),(104,46,56),esc),[(HAV_[0]+min(R,700)*.8,HAV_[1]+min(R,700)*.22,300,(255,150,90),.9*(R>0)*max(0,1-R/1300))]) if esc>0 else im; s,c=S()
    if R>0 and brasas:
        for (x,y),(vx,vy,vd,r),d in zip(PART,PV_,PD):
            u=(R-d)/VT
            if 0<u<vd*1.3: k=1-u/(vd*1.3); X,Y=x+vx*u+40*math.sin(u*5+x),y+vy*u; q=(255,250,214) if u<.10 else (255,170,60) if k>.5 else (190,60,40); c.rectangle(X-r*k/2,Y-r*k/2,r*k,r*k); cor(c,q); c.fill()
    if ui: barra_b(c,'Cuba'); cartao(c,*car)
    if pin: c.save(); c.translate(pin[0],pin[1]); c.rotate(pin[2]); pino(c,0,0,1.,pin[3]); c.restore()
    return poe(im,A(s))
def mapa_some(t):
    R=max(0,t-BUM-.05)*VT; u=t-BUM; y=HAV_[1]-(900*(1-min(1,(t-1.96)/.20))**2 if t<2.16 else 40*abs(math.sin((t-2.16)*15))*math.exp(-(t-2.16)*8)); pin=(HAV_[0],y,0.,(234,67,53)) if t<BUM else None; k=sm(BUM,BUM+.25,t); im=mapa_base(t,.92*k,('Cuba','País no Caribe') if t<4.98 else ('Lugar não encontrado','Nenhum resultado para "Cuba"'),pin,R); s,c=S()
    if 0<=u<1.1: [(c.new_path(),c.arc(*HAV_,30+v*u,0,7),cor(c,(255,236,200,max(0,1-u/1.0)*a)),c.set_line_width(l*(1-u*.7)),c.stroke()) for v,l,a in((1150,34,1.),(820,16,.7),(1500,9,.5))]; r_=360*min(1,u*7)*math.exp(-u*3.4); elip(c,*HAV_,r_,r_,(255,140,50,.85),0); elip(c,*HAV_,r_*.72,r_*.72,(255,220,130,.95),0); elip(c,*HAV_,r_*.42,r_*.42,(255,255,245),0)
    im=poe(im,A(s)); im=soma(im,[(*HAV_,420,(255,150,70),1.1*math.exp(-max(0,u)*2.2)*(u>=0))]); im=pisca(im,t,BUM,.22); im=pisca(im,t,1.92,.10,(255,90,70),.6); z=mix(1.25,1.0,sm(1.92,2.12,t))+.10*sm(2.2,3.15,t)*(1-sm(BUM,3.8,t)); return pelicula(falha(zum(im,z,HAV_[0]+120,HAV_[1],tremor(t,[(2.16,8),(BUM,56),(BUM+.36,24),(BUM+.86,16)])),t,.35 if 4.92<t<5.10 else 0),t,1.,k>.3)
def aura2(t):
    u=t-5.42; im=np.full((H,W,3),(10,4,16),np.uint8); im=acende(cv2.add(im,40),(150,20,24),[(540,900,600,(255,60,50),.8)]); im=sombra(im,540,1290,2.05,t,1.+.5*math.exp(-abs(u-.16)*18),1.,(190,24,36)); return pelicula(zum(pisca(im,t,5.42,.10,(255,60,50),.7),1.+.16*u,540,930,tremor(t,[(5.44,26)])),t)
NAO=tag('NÃO ACONTECEU',VERDE_,92)
def volta(t):
    if t<8.52:
        k=sm(6.06,6.86,t); R=(1-k)*1000; esc=.92*(1-sm(6.2,7.0,t)); im=mapa_base(t,esc,pin=(HAV_[0],HAV_[1],0.,(234,67,53)) if t>7.0 else None,R=R); s,c=S()
        if t<6.92: [forma(c,[(700+dx,640),(700+dx+90,586),(700+dx+90,694)],(255,255,255),12,.02) for dx in(0,96)]
        im=poe(im,A(s)); return rot(pelicula(falha(zum(im,1.02,540,960,tremor(t,[(7.52,22)])),t,.9*(1-sm(6.7,6.95,t))),t,1.,t<6.9),(bate_,NAO,690,690,t,7.50,.76,-4))
    u=t-8.52; im=poe(MAPAE.copy(),ILE); b=max(math.exp(-((t-g)*7)**2) for g in(8.72,8.96,9.38,9.62,10.04,10.28)); im=cv2.add(im,cv2.merge([cv2.convertScaleAbs(BRILHO,alpha=a*(.3+b)) for a in(.14,.10,.90)])); im=acende(im,(150,120,140),[(540,1040,430,(255,120,110),.6*b)]); a=sm(9.34,9.52,t)
    if a>0: s,c=S(); [olho_b(c,830+dx,1066,34,a) for dx in(-46,46)]; im=soma(poe(im,A(s)),[(830,1066,110,(160,120,20),.5*a)])
    im=pipin(im,t,x=170,y=1880,e=.34,boca='o',olhar='dir',luz=.62); return pelicula(zum(pisca(im,t,8.52,.12,(0,0,0),1.),1.02+.10*sm(8.6,10.3,t),700,1050,tremor(t,[(8.54,24),(9.38,14)])),t)
def olho_b(c,x,y,r,a,q=(255,214,60)):   # olho de bicho, fenda na vertical
    c.save(); c.translate(x,y); c.scale(1,max(.04,a)); elip(c,0,0,r,r*.78,q,0); elip(c,0,0,r*.72,r*.6,mc(q,(255,120,20),.5),0); elip(c,0,0,r*.20,r*.74,(10,8,10),0); elip(c,-r*.3,-r*.3,r*.14,r*.14,(255,255,240),0); c.restore()
# ================= ABERTURA B
def _cama():
    s,c=S(); forma(c,[(330,1010),(1120,1010),(1120,1420),(330,1420)],(58,36,44),12,.03); [risco(c,[(x,1040),(x,1400)],8,(36,22,32)) for x in(480,640,800,960)]; forma(c,[(560,1180),(980,1160),(1010,1300),(540,1310)],(170,176,206),11,.14); return A(s)
CAMA=_cama()
def _coberta():
    s,c=S(); P=[(250,1420),(300,1320),(430,1290),(600,1330),(800,1296),(980,1330),(1120,1300),(1120,1940),(190,1940),(210,1640)]; forma(c,P,(66,82,132),13,.12); c.save(); suave(c,P,True,.12); c.clip()
    for k in range(9): risco(c,[(180+k*130,1260),(120+k*130,1960)],7,(48,62,108))
    [risco(c,[(160,y),(1140,y-20)],7,(48,62,108)) for y in(1450,1600,1750,1890)]; c.restore(); return A(s)
COB=_coberta()
def porta(c,ab,luz=1.,x=420,y=1360,w=330,h=760,rach=0.):   # porta na parede do fundo; ab 0..1 aberta
    ret(c,x-26,y-h-26,w+52,h+30,6,(14,12,20),0); c.rectangle(x,y-h,w,h); c.set_source(grad(0,y-h,0,y,(0,(230*luz,44*luz,46*luz)),(1,(120*luz,14*luz,24*luz)))); c.fill()
def folha_p(c,ab,x=420,y=1360,w=330,h=760,rach=0.,tr=0.):
    k=w*(1-.80*ab); d=44*ab; c.save(); c.translate(tr,0); P=[(x+w-k,y-h-d),(x+w,y-h),(x+w,y),(x+w-k,y+d)]; forma(c,P,(52,40,54),11,.005); q=(38,28,42)
    for a,b in((.08,.44),(.52,.92)): forma(c,[(x+w-k*.84,y-h+h*a-d*.6),(x+w-k*.16,y-h+h*a),(x+w-k*.16,y-h+h*b),(x+w-k*.84,y-h+h*b+d*.5)],q,8,.01)
    elip(c,x+w-k*.90,y-h*.47,13,13,(200,160,80),6)
    if rach>0:
        cx,cy=x+w*.50,y-h*.66; r=np.random.default_rng(8)
        for i,g in enumerate(np.arange(.2,6.4,.70)):
            L=[(cx,cy)]; [L.append((L[-1][0]+math.cos(g+(.55 if (j+i)%2 else -.55))*r.uniform(34,52)*rach,L[-1][1]+math.sin(g+(.55 if (j+i)%2 else -.55))*r.uniform(46,74)*rach)) for j in range(4)]
            for wd,q in((15,(120,20,20)),(9,(255,96,70)),(4,(255,236,200))): c.new_path(); [c.line_to(*p) for p in L]; cor(c,q); c.set_line_width(wd*rach); c.set_line_join(cairo.LINE_JOIN_MITER); c.stroke()
        forma(c,[(cx+math.cos(g)*r.uniform(20,44)*rach,cy+math.sin(g)*r.uniform(24,54)*rach) for g in np.arange(0,6.28,.6)],(255,150,110),6,.0)
    c.restore()
def cuba_cama(im,t,olhar=(-.6,-.1),boca='medo',y=1250,trem=1.,q=None,e=.92): s,c=S(); c.save(); c.translate(690+4*math.sin(t*52)*trem,y+3*math.sin(t*43)*trem); c.scale(e,e); ilha(c,t,.25*trem,olhar,boca,.8*trem,0.,0.,False,False); c.restore(); return poe(im,A(s))
def silh(im,x,y,e,t,o=1.,a=0.): return sombra(im,x,y,e,t,o,a)
def corredor_(t):
    ab=.30+.34*sm(.5,1.7,t); im=QTB.copy(); s,c=S(); porta(c,ab,1.); im=poe(im,A(s)); g=im.copy(); x=mix(330,560,sm(.12,1.2,t)); g=silh(g,x,900+5*math.sin(t*9),.50,t,sm(.5,.62,t)*(1.+.12*math.sin(t*29))); im[600:1360,420:750]=g[600:1360,420:750]; s,c=S(); folha_p(c,ab); im=poe(im,A(s)); s,c=S()   # facho no chao
    c.new_path(); c.move_to(420,1360); c.line_to(420+330*(.2+.8*ab),1360); c.line_to(760+200*ab,1960); c.line_to(-160,1960); c.close_path(); cor(c,(170,26,30,.55)); c.fill(); im=poe(im,A(s)); im=poe(im,CAMA); im=cuba_cama(im,t,y=1286); im=poe(im,COB); s,c=S(); [elip(c,560+k*230+4*math.sin(t*50+k),1322,30,26,(120,190,104),9) for k in(0,1)]; im=poe(im,A(s))
    im=acende(im,(66,64,96),[(560,980,330,(255,90,80),.85),(720,1250,260,(190,200,255),.75),(300,1700,300,(230,50,50),.45),(190,700,200,(120,170,220),.4)]); im=pipin(im,t,x=170,y=1880,e=.34,boca='o',olhar='dir',luz=.7); return pelicula(zum(im,1.03+.10*sm(0,1.8,t),590,1060,tremor(t,[(.03,14)])),t)
BOMB=tag('32 bombas, segundo Trump',INK,56,AMA)
GB=(2.98,4.64,4.86,5.06)
def bateu0(t):
    G=GB; r_=sum(.27 for g in G if t>g); im=QTB.copy(); s,c=S(); porta(c,0,1.); im=poe(im,A(s)); tr=sum(18*math.exp(-(t-g)*12)*math.cos((t-g)*60) for g in G if t>g); s,c=S(); folha_p(c,0.,rach=r_,tr=tr); im=poe(im,A(s)); fr=.35+.2*math.sin(t*20)+1.4*sum(math.exp(-(t-g)*6) for g in G if t>g); im=soma(im,[(585,1358,200,(220,40,30),.55*fr),(585,950,300,(200,60,40),.40*max(0,fr-.4))]); s,c=S()
    for g in G:
        u=t-g
        if 0<u<.9: rr=np.random.default_rng(int(g*100)); [(c.save(),c.translate(585+rr.uniform(-160,160)+rr.uniform(-500,500)*u,900+rr.uniform(-260,260)+rr.uniform(-300,100)*u+1300*u*u),c.rotate(u*rr.uniform(-12,12)),c.rectangle(-16,-5,32,10),cor(c,(96,66,60)),c.fill(),c.restore()) for _ in range(16)]
    im=poe(im,A(s)); im=poe(im,CAMA); im=cuba_cama(im,t,(-.8,-.2),'medo' if t<2.98 else 'grita',1286-34*sum(math.exp(-(t-g)*7) for g in G if t>g)); im=poe(im,COB); s,c=S(); [elip(c,560+k*230+4*math.sin(t*50+k),1322,30,26,(120,190,104),9) for k in(0,1)]; im=poe(im,A(s))
    im=acende(im,(70,66,100),[(585,960,330,(255,110,84),.30+.5*fr),(720,1250,270,(190,200,255),.75)]); im=pipin(im,t,x=170,y=1880,e=.34,boca='o',olhar='dir',p=50*sum(abs(math.sin((t-g)*9))*math.exp(-(t-g)*4) for g in G if t>g),luz=.75); return pelicula(zum(pisca(im,t,1.82,.10,(0,0,0),1.),1.12+.10*sm(1.8,3.2,t),590,1060,tremor(t,[(g,44) for g in G])),t)
def bateu(t): return rot(bateu0(t),(pop,BOMB,540,1500,t,3.30,1.,-2))
def boca_p(c,k,ab):   # mandibula de bicho projetada na parede
    q=(3,5,9,.94); c.save(); c.translate(1180-120*k,900); c.scale(.62+.62*k,.62+.62*k)
    for s_ in(-1,1):
        c.save(); c.scale(1,s_); c.rotate(-.10-.34*ab); P=[(120,-10),(40,-36),(-560,-30),(-640,-58),(-640,-104),(-560,-140),(-330,-160),(-200,-240),(-90,-262),(0,-230),(120,-250)] if s_>0 else [(120,-10),(40,-30),(-540,-26),(-610,-50),(-600,-84),(-300,-130),(120,-190)]; c.save(); c.scale(1,-1) if s_<0 else None; c.restore(); c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); cor(c,q); c.fill()
        for i in range(9): x=-590+i*66; c.new_path(); c.move_to(x,-40); c.line_to(x+21,6 if i%2 else 22); c.line_to(x+42,-40); c.close_path(); cor(c,q); c.fill()
        c.restore()
    c.restore()
MCAMA=(cv2.max(CAMA[...,3],COB[...,3])>120)[...,None]
def quem(t):   # a sombra na porta ve a sombra maior na parede
    k=sm(5.95,7.0,t); a=sm(6.98,7.10,t); im=QTB.copy(); s,c=S(); porta(c,1.,.9); im=poe(im,A(s)); im=silh(im,585,900,.60,t,1.-.80*sm(6.35,6.5,t)*(1-sm(6.62,6.7,t)),0.); im[:560]=QTB[:560]; s,c=S(); folha_p(c,.92); im=poe(im,A(s)); im=acende(im,(80,76,112),[(585,960,300,(255,90,80),.55),(700,800,460,(236,206,110),.95*k),(190,700,200,(120,170,220),.4)]); im=soma(im,[(720,820,420,(70,58,16),.8*k)])
    if k>0: s,c=S(); boca_p(c,k,.25+.75*k+.10*math.sin(t*5)); im=poe(im,A(s))
    m=poe(np.zeros_like(im),CAMA); al=CAMA[...,3]; im=poe(im,CAMA); s,c=S(); elip(c,690,1262,250,92,(8,7,12),0); im=poe(im,A(s)); im=poe(im,COB); i2=acende(im,(96,92,128),[(690,1240,300,(230,214,130),.7*a+.2)]); im=np.where(MCAMA,i2,im); s,c=S(); [olho_b(c,690+dx,1258,50,a) for dx in(-80,80)]; im=soma(poe(im,A(s)),[(690,1258,150,(150,110,10),.6*a)]) if a>0 else im
    im=pipin(im,t,x=170,y=1880,e=.34,boca='o' if t>6.1 else 'reta',olhar='dir',luz=.7); return pelicula(zum(pisca(im,t,5.22,.10,(0,0,0),1.),1.04+.10*sm(6.9,7.7,t),620,1050,tremor(t,[(7.0,30)])),t)
# ================= CORPO
# 1. o bicho no mar
def _ceu_b(q0=(10,16,30),q1=(34,46,66),lua=(760,560,170),ql=(214,206,186)):
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,200,0,1200,(0,q0),(1,q1))); c.fill(); x,y,r=lua; c.set_source(rgrad(x,y,r*3.2,(0,(*ql,.42)),(1,(*ql,0)))); c.paint(); elip(c,x,y,r,r,ql,0); [elip(c,x+a*r,y+b*r,d*r,d*r*.9,mc(ql,(120,116,110),.35),0) for a,b,d in((-.3,-.2,.2),(.3,.2,.26),(.05,.55,.12),(.4,-.4,.12))]; rr=np.random.default_rng(3)
    for k in range(26): X,Y=rr.uniform(-100,W+100),rr.uniform(360,960); elip(c,X,Y,rr.uniform(120,300),rr.uniform(14,36),mc(q0,q1,rr.uniform(.3,1.))+(.62,),0)
    return A(s)[...,:3].copy()
CEUB=_ceu_b(lua=(860,860,170)); FLOR=tag('FLÓRIDA',INK,40,AMA); FT=tag('EUA',INK,40,AMA)
def _miami_l():
    s,c=S(700,420); r=np.random.default_rng(6); x=0
    while x<620: w,h=r.uniform(34,70),r.uniform(80,330)*(1-abs(x-300)/700); c.rectangle(x,420-h,w,h); cor(c,(10,14,26)); c.fill(); [ (c.rectangle(x+7+a*13,420-h+12+b*18,6,9),cor(c,(255,214,130) if r.random()<.62 else (60,60,70)),c.fill()) for a in range(int((w-10)//13)) for b in range(int((h-16)//18))]; x+=w+r.uniform(0,8)
    return A(s)
MIAL=_miami_l()
def km(n): return letra(f'{n} km',mont(900,170),(255,255,255),18,(150,10,16))
KM={}
CUB_=tag('CUBA',VERM_,50)
def bicho(t):
    up=sm(10.7,12.7,t); a=sm(14.06,14.20,t); im=CEUB.copy(); y0=1190; im=cola(im,MIAL,120,y0-100,.52); Y=y0+250-250*up; s,c=S(); q=(7,11,15)
    P=[(330,10),(352,-60),(420,-104),(520,-120),(566,-176),(640,-190),(700,-168),(740,-190),(812,-200),(860,-164),(960,-196),(1110,-206),(1260,-150),(1300,10)]; forma(c,[(x,Y+y) for x,y in P],q,0,.13); [forma(c,[(x-34,Y+y+30),(x+4,Y+y-h),(x+44,Y+y+34)],q,0,.05) for x,y,h in((900,-170,54),(976,-196,66),(1052,-204,62),(1124,-200,50))]; (forma(c,[(346,Y-66),(520,Y-74),(700,Y-92),(716,Y-70),(690,Y-26),(520,Y-6),(372,Y-10)],(96,12,20),0,.12),[forma(c,[(x,Y-68-(x-372)*.06),(x+17,Y-26-(k%2)*10),(x+34,Y-70-(x-372)*.06)],(222,216,196),0,.01) for k,x in enumerate(range(380,680,44))])
    ex=((632,Y-150),(790,Y-160)); mar_negro(c,t,y0); im=poe(im,A(s))
    if a>0: s,c=S(); [olho_b(c,x,y+8,46,a*(.08 if 14.86<t<14.94 else 1.)) for x,y in ex]; im=soma(poe(im,A(s)),[(710,Y-140,180,(150,110,10),.55*a),(710,y0+90,150,(110,80,10),.5*a)])
    k=sm(12.42,13.46,t)
    n=145 if t>13.46 else int(mix(999,145,k)); n=n if n==145 else n//7*7; KM.setdefault(n,km(n)); bx,by=210,1500+12*math.sin(t*2.6)
    def bote(im): s,c=S(); c.save(); c.translate(bx,by); c.rotate(.05*math.sin(t*2.6+1)); forma(c,[(-150,0),(170,0),(130,80),(-110,80)],(96,60,50),11,.06); c.restore(); risco(c,[(bx-170,by+76),(bx+190,by+76)],10,(60,90,110)); return poe(im,A(s))
    im=bote(pipin(im,t,x=bx,y=by+24,e=.30,boca='o' if t>13.9 else 'reta',olhar='dir',luz=.75))
    return rot(pelicula(corte(im,t,C1,tremor(t,[(10.64,20),(14.10,40)]),1.02+.05*sm(13.9,15.2,t)),t),(pop,CUB_,860,900,t,11.96,1.,3),(pop,FLOR,160,900,t,14.10,1.,-3),*([(cola,KM[n],540,600,.92*mola(t,12.42,14,9)*(1+.10*math.exp(-abs(t-13.50)*12)),0)] if t>12.42 else []),(alerta,1,t,10.62))
# 2. o galpao
SEG=tag('segundo os Estados Unidos',INK,52,AMA); _rg2=np.random.default_rng(21)
DRO=[(540+(k-2.5+.5*(j%2))*(120+46*j),690+j*j*30+j*70,.42+.17*j,18.24+.9*((j*6+k)*37%24)/24) for j in range(4) for k in range(6)]
def _galp():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,300,0,1400,(0,(16,18,26)),(1,(24,24,34)))); c.fill(); c.rectangle(0,1300,W,700); c.set_source(grad(0,1300,0,1920,(0,(34,32,42)),(1,(10,10,16)))); c.fill(); [risco(c,[(540+(x-540)*.45,470),(x,1300)],10,(10,10,16)) for x in range(-300,1400,170)]; [forma(c,[(x,470),(x+30,470),(x+30,1300),(x,1300)],(12,12,20),0,.01) for x in(70,980)]; [risco(c,[(540,1300),(x,1960)],5,(18,18,26)) for x in range(-900,2000,240)]; return A(s)[...,:3].copy()
GALP=_galp()
def galpao(t):
    im=GALP.copy(); s,c=S(); L=[]
    for x,y,e,o in DRO:
        c.save(); c.translate(x,y+4*math.sin(t*3+x)); drone_ar(c,e,t,(54,58,80)); 
        c.restore()
        if t>o: L.append((x,y+4*math.sin(t*3+x)-52*e,30*e+8,(255,40,30),1.)); L.append((x,y,110*e,(120,14,16),.35))
    im=poe(im,A(s)); g=.28*math.sin(t*1.7)-.05; lx,ly=540+520*math.sin(g),900; im=acende(im,(104,104,132),[(lx,ly,250,(250,244,214),1.),(lx,ly-20,120,(255,255,240),.5)]+[(q[0],q[1],q[2],q[3],q[4]*.5) for q in L]); im=soma(im,[(q[0],q[1],q[2]*.62,(255,30,24),.95) for q in L[::2]]); s,c=S(); [elip(c,q[0],q[1],q[2]*.22,q[2]*.22,(255,220,210),0) for q in L[::2]]
    c.new_path(); c.move_to(880,1730); c.line_to(lx-190,ly+60); c.line_to(lx+190,ly-60); c.close_path(); cor(c,(250,244,214,.10)); c.fill(); im=poe(im,A(s)); im=pipin(im,t,x=930,y=1890,e=.36,boca='o' if t>18.3 else 'reta',olhar='esq',luz=.72); s,c=S(); c.save(); c.translate(866,1742); c.rotate(-1.05+g*.4); ret(c,-26,-20,96,40,10,(200,60,54),9); ret(c,60,-30,34,60,8,(230,226,214),9); c.restore(); im=poe(im,A(s)); return rot(pelicula(corte(im,t,C2,tremor(t,[(15.58,20),(18.26,12),(18.7,12),(19.1,12)]),1.02+.05*sm(18.2,19.6,t)),t),(pop,SEG,540,520,t,16.92,1.,-1),(alerta,2,t,15.56))
CEUV=_ceu_b((24,4,10),(170,34,34),(300,620,120),(255,170,120))
def pelo_ar(t):
    u=t-C2b; im=CEUV.copy(); s,c=S(); r=np.random.default_rng(2)
    for i in range(30): p=(r.uniform(0,1)+u*.75)%1.; e=.10+1.5*p**2.4; x=540+(r.uniform(-1,1))*820*(.25+p*1.2); y=1120-820*p**1.2+60*math.sin(i); c.save(); c.translate(x,y); c.rotate((x-540)*.0004); drone_ar(c,e,t+i*.1,(12,6,12)); c.restore()
    [palma(c,x,1960,h,(8,4,8),t) for x,h in((90,700),(330,520),(760,560),(1010,760))]; forma(c,[(-20,1700),(300,1660),(700,1690),(1100,1650),(1100,1960),(-20,1960)],(8,4,8),0,.12); return pelicula(corte(poe(im,A(s)),t,C2b,tremor(t,[(C2b,24)]),1.03+.05*u),t)
def pelo_mar(t):
    u=t-C2c; s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,H,(0,(30,96,112)),(.5,(10,44,62)),(1,(2,8,18)))); c.fill(); [ (c.new_path(),c.move_to(200+k*170,-20),c.line_to(270+k*170,-20),c.line_to(120+k*230+40*math.sin(t+k),1960),c.line_to(-60+k*230,1960),c.close_path(),cor(c,(150,230,230,.07)),c.fill()) for k in range(6)]; forma(c,[(620,330),(960,330),(900,440),(680,440)],(6,20,30),0,.12)
    for k,(y,e,v,d) in enumerate(((760,1.05,760,-.10),(1050,.72,620,.12),(1290,.90,700,.30))):
        x=-420+v*(u-d)*1.25; c.save(); c.translate(x,y+8*math.sin(t*4+k)); c.rotate(-.06); drone_mar(c,e,t,(4,16,26)); c.restore(); r=np.random.default_rng(k); [elip(c,x-300*e-r.uniform(0,260),y+r.uniform(-40,40)-30*u,q,q,(170,230,236,.35),0) for q in r.uniform(3,13,16)]
    im=A(s)[...,:3].copy(); im=soma(im,[(-420+v*(u-d)*1.25+238*e,y,70,(255,50,40),.9) for y,e,v,d in((760,1.05,760,-.10),(1050,.72,620,.12),(1290,.90,700,.30))]); return pelicula(corte(im,t,C2c,(0,0),1.03+.04*u),t)
# 3. a tropa
CEUT=_ceu_b((34,8,12),(206,66,44),(540,900,210),(255,190,130)); N50=letra('50.000',mont(900,230),(255,255,255),20,(150,10,16)); SOL_=tag('soldados na ativa',INK,56,AMA); FIS=tag('conta do instituto IISS',INK,38,BR)
def tropa(t):
    im=CEUT.copy(); s,c=S(); forma(c,[(-20,1180),(300,1150),(700,1176),(1100,1146),(1100,1960),(-20,1960)],(40,12,16),0,.12); im=poe(im,A(s)); p=(t-C3)*2.6; m=abs(math.sin(p*math.pi))
    for j,(y,e,n) in enumerate(((1190,.26,13),(1270,.36,10),(1390,.52,7),(1570,.78,5))):
        for k in range(n): x=540+(k-(n-1)/2)*300*e*1.02+(-1)**j*20; im=cola(im,SOLD,x,y-150*e-16*e*(m if (k+j)%2 else 1-m),e)
        im[1080:]=cv2.addWeighted(im[1080:],.80,np.full_like(im[1080:],(44,50,190)),.20,0) if j<3 else im[1080:]
    s,c=S(); [ (c.save(),c.translate(((x+(t-C3)*300)%1500)-200,y),c.scale(e,e),asa_v(c),c.restore()) for x,y,e in((100,560,.30),(760,640,.22))] if 0 else None; im=poe(im,A(s)); im=pipin(im,t,x=930,y=1900,e=.30,boca='o',olhar='cima',p=14*m,luz=.7); return rot(pelicula(corte(im,t,C3,tremor(t,[(22.08,20),(23.46,22)]),1.02+.05*sm(C3,C4,t)),t),(entra,N50,540,600,t,23.44,1.),(pop,SOL_,540,760,t,24.26,1.,-2),(pop,FIS,540,850,t,24.80),(alerta,3,t,22.06))
def entra(im,l,x,y,t,t0,e=1.,g=0.): return cola(im,l,x,y,e*sm(t0,t0+.13,t)*(1+.06*math.exp(-max(0,t-t0-.13)*14)),g) if t>t0 else im
def asa_v(c,q=(8,8,14)): forma(c,[(0,-70),(46,-26),(360,130),(330,160),(230,112),(150,166),(76,110),(0,160),(-76,110),(-150,166),(-230,112),(-330,160),(-360,130),(-46,-26)],q,0,.01)
# 4. o aviso
def bomba_v(c,q=(66,62,84)):
    forma(c,[(-40,-170),(-120,-270),(-120,-330),(120,-330),(120,-270),(40,-170)],mc(q,INK,.35),12,.03); risco(c,[(0,-326),(0,-200)],12); forma(c,[(0,260),(-74,190),(-96,60),(-84,-90),(-40,-190),(40,-190),(84,-90),(96,60),(74,190)],q,12,.14,lambda c:(cor(c,(206,40,52)),c.rectangle(-120,-20,240,54),c.fill(),cor(c,(0,0,0,.26)),c.rectangle(30,-300,200,700),c.fill(),cor(c,(255,255,255,.20)),c.rectangle(-70,-160,18,320),c.fill()))
HOJ,PRO_=tag('HOJE',INK,46,AMA),tag('O PRÓXIMO',VERM_,70)
def aviso(t):
    im=soma(SALAS,[(560,420,560,(130,22,28),.9)]); s,c=S(); [(c.save(),c.translate(x+(t-C4)*v,y),c.scale(e,e),asa_v(c),c.restore()) for x,y,e,v in((-60,330,.60,170),(330,230,.42,130),(-420,430,.5,210))]; im=poe(im,A(s)); f=math.exp(-abs(t-26.62)*9)+.9*math.exp(-abs(t-30.05)*8); d=sm(27.2,28.5,t); im=sombra(im,540+110*d,1130,1.36,t,1.+.10*math.sin(t*31)+.7*f,.72+.28*sm(29.4,30.1,t)); s,c=S()
    k=mola(t,27.34,10,8) if t>27.34 else 0
    if k>0: c.save(); c.translate(310,1960-440*min(1.04,k)); c.scale(.62,.62); ilha(c,t,0.,(.1,-.9),'medo' if t>28.4 else 'brava',.9*(t>28.4),0.,.05*math.sin(t*50)*(t>28.4)); c.restore()
    g=min(1,max(0,(t-29.30)/.76))**2.2; Y=mix(-760,790,g)
    if t>28.56: c.save(); c.translate(955,mix(-300,560,min(1,(t-28.5)/.35)**2)); c.scale(.42,.42); bomba_v(c,(150,148,166)); c.restore()
    if t>29.3: c.save(); c.translate(285+(3*math.sin(t*70) if g>=1 else 0),Y); c.scale(2.15,2.15); bomba_v(c); c.restore()
    im=poe(im,A(s)); im=pipin(im,t,x=940,y=1890,e=.32,boca='o',olhar='cima',luz=.72); return rot(pelicula(corte(im,t,C4,tremor(t,[(26.62,18),(28.86,10),(30.06,46)]),1.02+.05*sm(C4,28.4,t)),t),(pop,HOJ,950,750,t,28.95),(pop,PRO_,285,600,t,30.08,1.,-4))
# 5. nega; fotos sem confirmacao
FNEG=luzes(540,960,(74,92,110),(12,16,26)); FMES=luzes(540,900,(92,66,54),(20,12,14)); NEGA=balao(['NÃO!'],150); SEMC=tag('SEM CONFIRMAÇÃO',VERM_,84); ONT=tag('fotos divulgadas por Trump',INK,48,AMA)
def _foto(k):
    s,c=S(470,560); ret(c,16,16,438,528,8,(240,236,224),11); c.rectangle(46,46,378,380); c.set_source(grad(0,46,0,426,(0,(120,134,136)),(1,(60,68,76)))); c.fill(); c.save(); c.rectangle(46,46,378,380); c.clip(); c.translate(235,250); [risco(c,[(-200+i*60,-220),(-220+i*66,200)],9,(20,24,30)) for i in range(8)]
    if k==0: c.scale(1.15,1.15); drone_ar(c,1.,0.,(14,16,20))
    elif k==1: c.scale(.58,.58); drone_mar(c,1.,0.,(14,18,24))
    else: [ (c.save(),c.translate(-90+i*90,-60+i*60),drone_ar(c,.55,.3*i,(14,16,20)),c.restore()) for i in range(3)]
    c.restore(); risco(c,[(80,470),(300,470)],8,(150,146,140)); risco(c,[(80,500),(220,500)],8,(170,166,160)); r=np.random.default_rng(k); a=A(s); n=r.integers(0,46,(95,95),np.uint8); n=cv2.resize(n,(378,380),interpolation=cv2.INTER_NEAREST); a[46:426,46:424,:3]=cv2.add(a[46:426,46:424,:3],cv2.merge([n]*3)); return a
FOTOS=[_foto(k) for k in range(3)]
def lupa(c,x,y,e): c.save(); c.translate(x,y); c.scale(e,e); risco(c,[(78,78),(210,214)],62); risco(c,[(78,78),(210,214)],36,(150,90,60)); elip(c,0,0,112,112,(190,226,240,.26),0); c.new_path(); c.arc(0,0,112,0,7); cor(c,INK); c.set_line_width(40); c.stroke_preserve(); cor(c,(214,206,190)); c.set_line_width(18); c.stroke(); risco(c,[(-60,-40),(-30,-70)],12,(255,255,255,.8)); c.restore()
def nega(t):
    im=FNEG.copy(); g=.16*math.sin((t-31.1)*17)*(t>31.1)*(t<32.0); s,c=S(); elip(c,540,1330,420,60,(6,8,14,.6),0); c.save(); c.translate(540+60*math.sin((t-31.1)*17)*(31.1<t<32.),1140); c.rotate(g); c.scale(1.18,1.18); ilha(c,t,0.,(0,0),'brava',0.,0.,0.); c.restore(); im=poe(im,A(s)); im=acende(im,(120,124,150),[(540,1080,430,(255,244,214),.9)]); im=pop(im,NEGA,560,600,t,31.12,1.,-4); return pelicula(corte(pipin(im,t,x=930,y=1880,e=.34,boca='reta',olhar='esq',luz=.9),t,C5,tremor(t,[(31.14,20)]),1.03,.2),t,1.)
def fotos(t):
    im=FMES.copy(); G=(32.56,32.94,33.48)
    for k,(x,y,g) in enumerate(((300,760,-9),(770,800,7),(520,1190,-3))): im=bate_(im,FOTOS[k],x,y,t,G[k],.98,g) if t>=G[k] else im
    u=sm(34.1,34.4,t); w=(t-34.3)*2.5; lx,ly=mix(1300,540+250*math.sin(w),u),mix(1500,930+210*math.sin(w*1.7+.6),u); im=acende(im,mc((190,180,176),(104,100,112),u),[(lx,ly,230,(255,246,220),.9*u)]); s,c=S(); lupa(c,lx,ly,1.25); im=poe(im,A(s)) if t>34.1 else im; return rot(pelicula(corte(pipin(im,t,x=940,y=1890,e=.36,boca='o' if t>35.6 else 'reta',olhar='esq',luz=.9),t,C5b,tremor(t,[(g,14) for g in G]+[(35.68,34)]),1.02+.03*sm(34,36.5,t),.2),t),(pop,ONT,540,420,t,32.62,1.,-1),(bate_,SEMC,540,1010,t,35.66,.98,-8))
# 6. 1962 e a beira do abismo
SEP=luzes(540,1000,(196,164,116),(44,30,22)); A62=letra('1962',mont(900,300),(255,240,206),20,(40,24,18))
def ano62(t):
    im=SEP.copy(); s,c=S(); elip(c,770,700,150,150,(236,206,150,.8),0); forma(c,[(-20,1420),(260,1380),(640,1410),(1100,1370),(1100,1960),(-20,1960)],(34,22,16),0,.12)
    for k,(x,a,e) in enumerate(((330,.0,1.),(620,.20,1.12),(900,.40,.94))): up=sm(37.30+a,37.82+a,t); g=(1-up)*1.35; c.save(); c.translate(x,1420); c.rotate(-g); c.translate(0,-300*e); c.scale(e,e); missil(c,(34,22,16)) if up>.02 else None; c.restore(); forma(c,[(x-120,1440),(x-80,1380),(x+80,1380),(x+120,1440)],(26,16,12),0,.04)
    [palma(c,x,1500,h,(34,22,16),t) for x,h in((90,560),(1010,500),(470,330))]; im=poe(im,A(s)); im=entra(im,A62,540,470,t,37.02,1.); r=np.random.default_rng(int(t*14)); s,c=S(); [risco(c,[(x,-10),(x+r.uniform(-14,14),1930)],r.uniform(1.5,4),(255,240,206,.40)) for x in r.uniform(0,W,3)]; [elip(c,x,y,r.uniform(3,12),r.uniform(3,9),(30,20,14,.7),0) for x,y in zip(r.uniform(0,W,9),r.uniform(0,H,9))]; im=poe(im,A(s)); im=cv2.convertScaleAbs(im,alpha=.92+.10*math.sin(t*41)); return pelicula(corte(im,t,C6,(r.uniform(-3,3),r.uniform(-5,5)),1.02+.04*sm(C6,C6b,t),.2),t)
def terra(c,t,med=1.,g=0.):   # origem no centro; pernas embaixo
    def pn(x,X,Y): tubo(c,[(x,150),((x+X)/2-20,(150+Y)/2),(X,Y)],40,(60,130,190),9); forma(c,[(X-40,Y-14),(X+30,Y-18),(X+64,Y+10),(X+60,Y+30),(X-42,Y+30)],(226,54,66),9,.14)
    pn(-70,-96,330); pn(70,250+10*math.sin(t*9),262+16*math.sin(t*7)); elip(c,0,0,206,206,(58,140,214),13); c.save(); c.new_path(); c.arc(0,0,199,0,7); c.clip(); [forma(c,P,(110,186,104),0,.16) for P in([(-150,-150),(-60,-180),(-30,-110),(-90,-50),(-60,10),(-130,-10),(-190,-70)],[(-70,40),(10,50),(20,120),(-30,200),(-70,130)],[(60,-190),(170,-150),(210,-40),(140,20),(90,-30),(40,-90)],[(110,70),(190,60),(180,150),(120,150)])]; cor(c,(0,0,0,.16)); c.new_path(); c.arc(-60,-50,240,0,7); c.arc_negative(-90,-80,240,7,0); c.new_path(); c.arc(150,120,160,0,7); c.fill(); c.restore()
    for s_ in(-1,1): olho(c,s_*66,-40,48,56,.5,.55,15); risco(c,[(s_*110,-126),(s_*66,-136),(s_*28,-112)],15,(30,60,90))
    forma(c,[(-52,60),(-26,48),(0,58),(26,48),(52,60),(44,96),(20,88),(0,98),(-20,88),(-44,96)],BR,9)
    for s_ in(-1,1): a=.5*math.sin(t*22+s_); tubo(c,[(s_*190,10),(s_*280,-70),(s_*330,-150+60*a)],36,(60,130,190),9); elip(c,s_*330,-156+60*a,28,26,(60,130,190),9)
def trif(c,x,y,r,q,a=1.):
    elip(c,x,y,r*.17,r*.17,(*q,a),0)
    for k in range(3): g=-math.pi/2+k*2.0944; c.new_path(); c.arc(x,y,r,g-.52,g+.52); c.arc_negative(x,y,r*.28,g+.52,g-.52); c.close_path(); cor(c,(*q,a)); c.fill()
ABIS=luzes(760,1500,(70,96,30),(8,12,12)); GUE=tag('13 dias de outubro de 1962',INK,56,(190,255,70))
def abismo(t):
    im=ABIS.copy(); p=.6+.4*math.sin(t*8); s,c=S(); trif(c,800,1560,250,(190,255,60),.30+.30*p); im=poe(im,A(s)); im=soma(im,[(800,1600,420,(90,140,10),.55+.35*p)]); s,c=S(); forma(c,[(-40,1330),(300,1310),(520,1326),(560,1400),(500,1560),(530,1720),(470,1960),(-40,1960)],(46,34,40),13,.05,lambda c:(cor(c,(30,22,30)),c.rectangle(380,1340,300,700),c.fill())); [risco(c,[(x,1330),(x+30,1500)],7,(28,20,28)) for x in(90,230,360)]; r=np.random.default_rng(5)
    for k in range(7): u=(t-C6b-.2*k)%1.3; elip(c,540+r.uniform(-10,60)+30*u,1360+900*u*u,r.uniform(8,20),r.uniform(8,16),(60,46,52),6)
    g=.13*math.sin((t-C6b)*5.2)+.10*sm(40.2,40.7,t); c.save(); c.translate(440+30*sm(39.4,39.8,t),1000); c.rotate(g); terra(c,t); c.restore(); im=poe(im,A(s)); im=acende(im,(140,144,140),[(800,1500,520,(200,255,90),.55*p),(430,960,360,(255,246,226),.6)]); return rot(pelicula(corte(im,t,C6b,tremor(t,[(40.36,34)]),1.02+.07*sm(39,41,t),.2),t),(pop,GUE,540,470,t,39.20,1.,-2))
# 7. blefe ou perigo
BLE,PER=letra('BLEFE',mont(900,176),(150,210,255),18),letra('PERIGO',mont(900,176),(255,72,60),18); COM=tag('comenta: blefe ou perigo?',INK,54,AMA); VOC_=letra('E PRA VOCÊ?',mont(900,120),(255,255,255),16)
RMP=np.linspace(0,1,400,dtype=np.float32)[:,None,None]
def lanterna(t):
    F=44.30; on=(0 if t>F else 1)*(0. if 42.0<t<42.06 or 42.98<t<43.04 else 1.); im=np.full((H,W,3),(12,8,10),np.uint8); v=sm(42.95,43.5,t); r_=t>42.26; im=soma(im,[(300 if not r_ else 780,430,420,(20,60,120) if not r_ else (160,20,16),.8*on*(1-.6*v)),(540,1560,300,(150,130,90),.42*on)]); im=sombra(im,540,1040,1.60,t,.95*v*(1+.15*math.sin(t*31)),.60*v,(110,12,24)) if v>.02 else im; al=v
    if 0<v<1: im=cv2.addWeighted(im,v,soma(np.full((H,W,3),(12,8,10),np.uint8),[(780,430,420,(160,20,16),.8*on),(540,1560,300,(150,130,90),.42*on)]),1-v,0)
    im=pipin(im,t,x=540,y=1790,e=.80,boca=('o' if int(t*8)%2 else 'reta') if t<42.9 else 'reta' if t<43.6 else 'sorriso',olhar='esq' if t<42.2 else 'dir' if t<42.9 else 'camera',luz=1.); i2=acende(im,(40,36,54),[(540,1620,290,(255,240,206),1.05*on),(540,1370,240,(255,226,190),.55*on)]); im[1450:]=i2[1450:]; im[1050:1450]=(im[1050:1450]*(1-RMP)+i2[1050:1450]*RMP).astype(np.uint8); s,c=S(); c.save(); c.translate(540,1768); ret(c,-40,-10,80,150,16,(200,60,54),10); ret(c,-56,-60,112,58,12,(230,226,214),10); elip(c,0,-60,46,13,(255,250,220) if on else (90,84,80),6); c.restore()
    if v>.2: [olho_b(c,x,y,40,min(1,v)*(.06 if 43.86<t<43.94 else 1.)) for x,y in((110,1290),(206,1278))]
    im=poe(im,A(s)); im=soma(im,[(158,1284,90,(150,110,10),.5*v)]); return rot(pelicula(corte(im,t,C7,tremor(t,[(42.30,30),(F,10)]),1.02,.0),t),*([(entra,BLE,310,250,t,41.38,.84,-5),(entra,PER,730,410,t,42.28,.88,4),(pop,COM,540,1850,t,43.10,1.)] if t<F+.02 or int(t*20)%3 else [(pop,COM,540,1850,t,43.10,1.)]))
def quadro(t):
    if VER=='B':
        for a,f in((1.80,corredor_),(5.20,bateu),(CB-DS,quem)):
            if t<a-1e-6: return f(t)
        t+=DS
    else:
        for a,f in((1.92,aura),(5.42,mapa_some),(6.04,aura2),(CB,volta)):
            if t<a-1e-6: return f(t)
    for a,f in((C2,bicho),(C2b,galpao),(C2c,pelo_ar),(C3,pelo_mar),(C4,tropa),(C5,aviso),(C5b,nega),(C6,fotos),(C6b,ano62),(C7,abismo),(99,lanterna)):
        if t<a-1e-6: return f(t)
def YL(t):
    if VER=='B' and t<CB-DS: return 1660
    t+=DS; return 1640 if t<1.92 else 1400 if t<6.04 else 1420 if t<8.5 else 1560 if t<CB else 1690 if t<C2 else 1500 if t<C2b else 1560 if t<C3 else 1700 if t<C4 else 1700 if t<C5 else 1560 if t<C5b else 1600 if t<C6 else 1690 if t<C6b else 1720 if t<C7 else 2600
FR=dict(A=faixa(['E se um país inteiro','sumisse do mapa?'],80),B=faixa(['POV: você é Cuba','e são 2 da manhã'],84))
if __name__=='__main__': roda(quadro,TM,'país sumisse mapa clarão cuba existe calma medo alerta ilha quilômetros unidos americanos escondia drones ar mar mil soldados prontidão trump avisou reagir muito pior nega fotos imprensa confirmar dois mundo passo guerra nuclear corredor madrugada bateu porta quem',FR if sys.argv[1]=='corpo' else dict(A=FR[VER]),1.92 if VER=='A' else 5.2,YL,round(FIM*30))
