# linha do tempo do short do pe no chao. python3 filme.py folha saida.jpg t t t | corpo saida.mkv A|B|- q0 q1
from casa import *
import json,subprocess
B='/tmp/r06'; TM=json.load(open(B+'/timing.json')); FIM=29.2; N=round(FIM*30); T0,T2,T3,T4,T5,T6=4.30,7.17,12.55,16.42,20.99,25.27; JOG,BAM2=1.58,1.88
def tremor(t,L): return tuple(sum(a*math.exp(-(t-g)*11)*math.sin((t-g)*w+f) for g,a in L if t>=g) for w,f in((63,1.),(55,0.)))
def com_pipo(im,**k):
    p=im[...,::-1].copy()
    try: pipo(p,**k)
    except Exception: k.update(boca='reta',olhar='camera'); pipo(p,**k)
    return p[...,::-1].copy()
def cara_piso(c,x,y,e,t,ol=(0,-.8)):
    c.save(); c.translate(x,y); c.scale(max(e,.01),max(e,.01)); [olho(c,s*52,0,36,30,*ol,12,0,8) for s in(-1,1)]; [risco(c,[(s*84,-46),(s*24,-52)],10,(60,110,160)) for s in(-1,1)]; elip(c,0,52,15,12,(60,110,160),7); c.restore()
def corredor(t,fim=False):
    sh=tremor(t,[(0,28),(BAM2,26)]) if not fim else (0,0); b1=math.exp(-t*6) if not fim else 0; z=1.02+.03*b1+(.045*sm(2.1,4.2,t) if not fim else .10*sm(25.3,26.6,t)*(1-sm(28.7,29.18,t))); M=lambda f:cam(mix(540,600,min(1,(z-1.02)*9)),mix(960,1120,min(1,(z-1.02)*9)),1+(z-1)*f,0,sh[0]*f,sh[1]*f); im=poe(np.zeros((H,W,3),np.uint8),CORR,M(.75)); s,c=S(); gelo=not fim and t>=BAM2
    fx,fy=790-262*.86,918+498*.86+66; k=.5+.5*math.sin(t*7) if (not gelo and not(fim and t>27.4)) else .25; elip(c,fx-60,fy+52,120-20*k,20,(40,70,120,.34),0); [risco(c,[(fx-190+u*66,fy+70+6*math.sin(t*6+u)),(fx-176+u*66,fy+44),(fx-194+u*66,fy+20+6*math.sin(t*6+u))],6,(255,255,255,.75)) for u in range(5)]
    e=mola(t,3.66,13,8) if not fim else 0
    if e>.02: cara_piso(c,fx+12,fy+84,1.02*e,t)
    if fim: 
        q=1+.10*mola(t,26.44,16,6)*(1-sm(26.9,27.3,t)) if t>26.44 else 1; [ (c.save(),c.translate(450+s_*96,1730),c.scale(.62*q,.40*q),chinelo(c,0,0,1.,8*s_),c.restore()) for s_ in(-.5,.5)]
        if 26.44<t<27.3: [risco(c,[(450+math.cos(a)*120,1730+math.sin(a)*92),(450+math.cos(a)*(160+20*math.sin(t*20)),1730+math.sin(a)*(124+16*math.sin(t*20)))],10,(255,240,150)) for a in np.arange(.2,6.4,.78)]
    im=poe(im,A(s),M(1.))
    if fim and t>27.2:   # sombra da mae chegando
        u=sm(27.2,29.0,t); a=camada(mae,mix(-250,250,u),mix(1180,1060,u),1.16,t,.2+.8*sm(28.0,28.8,t),'serra'); l=np.zeros_like(a); l[...,3]=cv2.convertScaleAbs(cv2.GaussianBlur(a[...,3],(0,0),5),alpha=.62); l[...,:3]=cv2.merge([cv2.convertScaleAbs(l[...,3],alpha=v) for v in(.24,.08,.12)]); im=poe(im,l,M(.9))
    d=k if not gelo else .15; ol=(-.9,.25) if not fim and t<JOG else (-.75,.95) if not fim else (0,-.1) if t<26.3 else (-.8,1.) if t<27.2 else (-1.,.2); bo='medo' if not fim and t<BAM2 else 'o' if not fim else 'sorriso' if t<27.35 else 'medo'
    im=poe(im,camada(menino,790,918,.86,t if not gelo else BAM2,d,ol,bo,1. if (not fim or t>27.4) else 0,False,17 if not gelo else 11,3*math.sin(t*50)*(gelo or (fim and t>27.6))),M(1.))
    if not fim:
        ent=mola(t+.16,0,11,7); ar=.15+.10*math.sin(t*9)*(t<1.2)+.95*sm(1.14,1.48,t); solta=t>=JOG; ar=ar if not solta else mix(1.05,-.75,sm(JOG,JOG+.10,t))
        if 0<=t<.30: s,c=S(); estrela(c,120,640,300*(.6+.4*mola(t+.03,0,26,12)),0); im=poe(im,A(s),M(1.))
        im=poe(im,camada(mae,235-320*(1-ent),1010,.98,t if not gelo else BAM2,ar,'grita' if t<JOG+.1 else 'serra',(.85,.25) if not solta else (.8,.55),not solta),M(1.))
        if solta:
            u=min(1,(t-JOG)/(BAM2-JOG)); x,y,g=mix(420,598,u),mix(640,1150,u)-150*math.sin(math.pi*u)*(1-u*.4),mix(20,452,u)+(3.2*math.sin((t-BAM2)*34)*math.exp(-(t-BAM2)*2) if gelo else 0); s,c=S()
            if gelo: r=t-BAM2; [ (c.new_path(),c.arc(x,y,110+r*q*560,0,7),cor(c,(255,255,255,max(0,.8-r*1.7))),c.set_line_width(12),c.stroke()) for q in(1.,1.6)]; [risco(c,[(x-104-w*22+u_*30,y-176-w*30-u_*20),(x-50+u_*30,y-120-u_*20)],8,(255,255,255,.75)) for u_,w in((0,3),(1,4),(2,3))]
            chinelo(c,x,y,1.0,g); im=poe(im,A(s),M(1.))
        v=mola(t,2.84,13,8)
        if v>.02: s,c=S(); virus(c,520,770-60*abs(math.sin((t-2.84)*7))*math.exp(-(t-2.84)*2.4),82*v,t,(0,0)); im=poe(im,A(s),M(1.))
    px=960-260*sm(.3,1.9,t)+230*sm(2.6,4.1,t) if not fim else 960; im=com_pipo(im,x=px,y=1888,esc=.33,t=t,boca='sorriso' if not fim else 'o' if t>27.4 else 'reta',olhar='esq',pula=0)
    return cv2.multiply(im,VIN,scale=1/255.)
def _dois(l,seed=3):   # rasga uma placa em duas partes
    h,w=l.shape[:2]; r=np.random.default_rng(seed); zx=np.interp(np.arange(h),np.linspace(0,h,8),w*.56+r.uniform(-20,20,8)).astype(int); X=np.arange(w)[None]; m=X<zx[:,None]; return np.where(m[...,None],l,0).astype(np.uint8),np.where(m[...,None],0,l).astype(np.uint8)
AVI=etiqueta('EU AVISEI',(255,255,255),(214,40,62),112); AV1,AV2=_dois(AVI); TST=etiqueta('um teste de 2005',INK,(255,250,232),54)
def razao(t):
    cai=t>=6.36; im=luzes(540,1060,(255,220,96),(240,120,48),t*.18) if not cai else luzes(540,1060,(196,186,206),(104,92,128),6.36*.18); k=mola(t,T0-.05,12,7); sh=tremor(t,[(T0,16),(6.36,20)]); im=poe(im,camada(mae,540,1020+300*(1-min(1,k)),1.46*(.7+.3*k),t,.0+.12*math.sin(t*8)*(not cai),'sorriso' if not cai else 'reta',(0,0) if not cai else (.1,1.),True,True,.1 if not cai else 0.),None)
    if t>4.86: im=cola(im,TST,540,236,mola(t,4.86,13,8),-2)
    e=mola(t,5.32,14,8)
    if e>.02 and not cai: im=cola(im,AVI,540,1330,1.12*e*(1+.03*math.sin(t*9)),-4)
    if cai: d=t-6.36; im=cola(im,AV1,540,1330,1.12,-4-5*(1-math.exp(-d*9))); im=cola(im,AV2,540+170*d,1330+1500*d*d-120*d,1.12,-4+150*d)
    im=com_pipo(im,x=960,y=1846,esc=.34,t=t,boca='o' if cai else 'sorriso',olhar='esq' if cai else 'camera',pula=26*abs(math.sin(t*8))*(not cai)); im=cv2.warpAffine(im,cam(540,960,1.02+.03*sm(T0,T2,t),0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(im,1-.8*max(0,1-(t-T0)/.12),np.full_like(im,255),.8*max(0,1-(t-T0)/.12),0) if t-T0<.12 else im
def _lado(tx,q,z=62): l=letra(tx,mont(900,z),(255,255,255)); h,w=l.shape[:2]; s,c=S(w+70,h+34); ret(c,10,8,w+50,h+18,14,q,9); a=A(s); a[17:17+h,35:35+w]=poe_l(a[17:17+h,35:35+w],l); return a
AGU,BAC=_lado('ÁGUA GELADA',(44,110,214)),_lado('BACIA VAZIA',(222,112,44)); CARD=etiqueta('Cardiff, 180 pessoas',INK,(255,250,232),46)
FRIA=np.dstack([np.linspace(a,b,H)[:,None].repeat(W,1) for a,b in((246,206),(226,150),(178,84))]).astype(np.uint8); QUEN=np.dstack([np.linspace(a,b,H)[:,None].repeat(W,1) for a,b in((150,96),(206,160),(250,224))]).astype(np.uint8)
FLK=[(float(a),float(b),float(d)) for a,b,d in np.random.default_rng(8).uniform((0,0,.5),(W,1200,1.4),(34,3))]
def teste(t):
    u=sm(10.02,10.34,t); lim=int(mix(H,962,u)); im=FRIA.copy(); s,c=S(); [ (elip(c,(x+30*math.sin(t+x))%W,(y+t*170*d)%1240,7*d,7*d,(255,255,255,.85),0)) for x,y,d in FLK]; yc,e=mix(880,430,u),mix(1.22,.88,u); c.rectangle(0,yc+520*e,W,1200); cor(c,(120,178,222)); c.fill(); risco(c,[(0,yc+520*e),(W,yc+520*e)],9)
    for k in range(3): en=mola(t,T2+.05+k*.12,13,8); c.save(); c.translate(540+(k-1)*mix(345,340,u),yc+60*(1-en)); c.scale(max(.01,e*en),max(.01,e*en)); pessoa(c,k,t,True); c.restore()
    im=poe(im,A(s))
    if u>.01:
        im[lim:]=QUEN[lim:]; s,c=S(); y0=mix(2440,1392,u); c.save(); c.rectangle(0,lim,W,H); c.clip(); c.rectangle(0,y0+520*.88,W,900); cor(c,(214,160,110)); c.fill(); risco(c,[(0,y0+520*.88),(W,y0+520*.88)],9)
        for k in range(3): c.save(); c.translate(540+(k-1)*340,y0); c.scale(.88,.88); pessoa(c,(k+1)%3,t,False); c.restore()
        c.restore(); c.rectangle(0,lim-10,W,20); cor(c,INK); c.fill(); im=poe(im,A(s))
    if t>7.75: im=cola(im,CARD,540,mix(210,92,u),mola(t,7.75,13,8)*mix(1.1,.86,u),-1.5)
    if t>9.24: im=cola(im,AGU,mix(540,250,u),mix(1330,880,u) if u<1 else 880,mola(t,9.24,14,9)*mix(1.15,.84,u),-4)
    if t>11.40: im=cola(im,BAC,816,1838,mola(t,11.40,14,9)*.84,-4)
    if t<T2+.10: im=cv2.addWeighted(im,.6,np.full_like(im,255),.4,0)
    return im
_g=np.random.default_rng(17); SK=[sorted(_g.permutation(90)[:13].tolist(),key=lambda _:_g.random()),sorted(_g.permutation(90)[:5].tolist(),key=lambda _:_g.random())]; TS=[[13.80+k*.125 for k in range(13)],[13.95+k*.30 for k in range(5)]]
LB=[_lado('PÉS NA ÁGUA GELADA',(44,110,214),50),_lado('BACIA VAZIA',(222,112,44),50)]; NUM={(a,k):letra(f'{k} de 90',mont(900,128),((255,86,92),(255,206,96))[a],12) for a,n in((0,13),(1,5)) for k in range(n+1)}
BAIXO=letra('disseram ter pegado resfriado',mont(800,40),(214,222,246))
CBA=[cv2.convertScaleAbs(q,alpha=.42) for q in CBN]
for q,v in zip(CBA,CBN): q[...,3]=v[...,3]
def placar90(t):
    im=np.dstack([np.linspace(a,b,H)[:,None].repeat(W,1) for a,b in((96,60),(48,24),(36,28))]).astype(np.uint8); sh=tremor(t,[(x,5) for x in TS[0]+TS[1]]+[(15.52,14)])
    for g,y0 in((0,262),(1,952)):
        im=cola(im,LB[g],540,y0-78,mola(t,T3+.02+g*.10,13,8),0); n=sum(t>=x for x in TS[g])
        for k in range(90):
            x,y=540+(k%15-7)*66,y0+(k//15)*66; en=min(1.08,mola(t,T3+.05+.010*(k%15)+.03*(k//15)+g*.10,16,10))
            if en<.05: continue
            if k in SK[g] and t>=TS[g][SK[g].index(k)]: d=t-TS[g][SK[g].index(k)]; im=cola(im,CBD[(k*7)%20],x,y,1.16+.8*math.exp(-d*9),8*math.sin(d*30)*math.exp(-d*5))
            else: im=cola(im,CBN[(k*7)%20] if t<13.72 else CBA[(k*7)%20],x,y,en*.86)
        if t>13.75: im=cola(im,NUM[(g,n)],540,y0+66*6+42,mola(t,13.75,13,8)*(1+.10*math.exp(-min([t-x for x in TS[g] if t>=x] or [9])*10)),0)
    if t>14.6: im=cola(im,BAIXO,540,1662,mola(t,14.6,13,8))
    return cv2.warpAffine(im,cam(540,960,1.01+.02*sm(T3,T4,t),0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
def _nariz():
    s,c=S(); c.rectangle(0,0,W,H); c.set_source(rgrad(540,900,1200,(0,(240,176,132)),(1,(186,112,86)))); c.fill(); forma(c,[(410,-60),(670,-60),(690,420),(760,800),(880,1010),(860,1170),(700,1216),(540,1250),(380,1216),(220,1170),(200,1010),(320,800),(390,420)],grad(200,0,880,0,(0,(238,170,126)),(.5,(252,196,152)),(1,(196,120,90))),13,.16)
    [risco(c,P,10,(150,84,70)) for P in([(236,1000),(300,960),(350,1000)],[(844,1000),(780,960),(730,1000)])]; [elip(c,540+s_*160,1120,128,72,(70,24,44),12) for s_ in(-1,1)]; [elip(c,540+s_*160,1106,100,46,(38,12,30),0) for s_ in(-1,1)]
    risco(c,[(500,1300),(470,1400)],10,(150,84,70)); risco(c,[(580,1300),(610,1400)],10,(150,84,70)); forma(c,[(170,1560),(360,1470),(540,1510),(720,1470),(910,1560),(720,1700),(540,1730),(360,1700)],(206,84,96),12,.16); risco(c,[(190,1562),(400,1590),(540,1574),(680,1590),(890,1562)],10); return A(s)
NAR=_nariz(); PORT=etiqueta('defesa do nariz',INK,(255,255,255),40)
VAS=[[(60,120),(190,430),(270,760),(300,1010)],[(190,430),(330,520),(400,700)],[(270,760),(390,840),(430,960)],[(1020,120),(890,430),(810,760),(780,1010)],[(890,430),(750,520),(680,700)],[(810,760),(690,840),(650,960)]]
def nariz(t):
    f=sm(17.35,18.7,t); im=poe(np.zeros((H,W,3),np.uint8),NAR); s,c=S(); pul=1+.10*math.sin(t*9)*(1-f)
    for k,P in enumerate(VAS): w=(46 if k%3==0 else 28); tubo(c,P,mix(w,w*.20,f)*pul,mc((232,44,64),(110,120,214),f),mix(9,6,f))
    c.rectangle(0,0,W,H); cor(c,(90,160,240,.26*f)); c.fill(); [elip(c,(x+40*math.sin(t*1.4+x))%W,(y*1.5+t*230*d)%H,9*d,9*d,(255,255,255,.9*sm(16.9,17.6,t)),0) for x,y,d in FLK]
    entr=t>=20.15
    for k_ in range(2 if t>19.08 else 0):   # olhos no escuro: ja estava la
        x=540-160+(k_*320); pis=1 if (t*1.6+k_*.4)%1>.9 else 0
        if not entr and (k_==0 or t>19.5): [olho(c,x+s_*32,1112,22,24,.2 if k_==0 else -.2,.1,8,pis,6) for s_ in(-1,1)]
    im=poe(im,A(s)); s,c=S(); c.save(); c.translate(850,1396); c.scale(.98,.98); guarda(c,t,f); c.restore()
    if entr:
        for k_,(x1,y1,r) in enumerate(((250,1330,96),(520,1330,120),(120,1010,72),(420,980,60),(690,1010,66),(940,1010,70))):
            d=t-20.15-k_*.05
            if d<0: continue
            u=min(1,d/.30); x0=380 if k_%2==0 else 700; virus(c,mix(x0,x1,u),mix(1110,y1,u)-160*math.sin(math.pi*u)-14*abs(math.sin(t*11+k_)),r*(.4+.6*u),t+k_,(0,0),'ri',k_==1,((120,206,92),(120,206,92),(236,176,70),(120,190,226),(226,120,190),(236,176,70))[k_])
    im=poe(im,A(s))
    if t>16.75: im=cola(im,PORT,850,1580,mola(t,16.75,13,8),3)
    sh=tremor(t,[(20.15,20)]); return cv2.warpAffine(im,cam(540,1100,1.03+.05*sm(T4,T5,t),0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
def _placar(t):
    s,c=S(980,470); ret(c,20,60,940,390,26,(30,34,60),14); ret(c,48,88,884,334,16,(18,20,38),6); [risco(c,[(x,8),(x,60)],16,(90,96,130)) for x in(240,740)]; v=t>=24.44
    for x,tx in((262,'MÃE'),(718,'VÍRUS')): l=letra(tx,mont(900,74),(255,255,255)); a_=1
    a=A(s)
    for x,tx,q,z,y in((262,'MÃE',(255,150,190),78,150),(718,'VÍRUS',(150,230,120),78,150),(262,'1',(255,220,90),200,300),(718,'1' if v else '0',(255,220,90),200,300),(490,'x',(200,206,230),96,300)): l=letra(tx,mont(900,z),q); h,w=l.shape[:2]; y0=y-h//2; a[y0:y0+h,x-w//2:x-w//2+w]=poe_l(a[y0:y0+h,x-w//2:x-w//2+w],l)
    return a
PL0,PL1=_placar(0),_placar(30); SINT=etiqueta('contaram só os sintomas',INK,(255,250,232),46)
def lupa(c,x,y,e,g): c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); tubo(c,[(0,96),(0,236)],30,(150,96,70)); elip(c,0,0,96,96,(200,236,255,.55),0); elip(c,0,0,96,96,None,30); cor(c,(255,206,80)); c.new_path(); c.arc(0,0,96,0,7); c.set_line_width(14); c.stroke(); risco(c,[(-50,-20),(-20,-54)],12,(255,255,255,.9)); c.restore()
def empate(t):
    im=luzes(540,900,(120,170,240),(48,60,140),t*.12); d=sm(22.95,23.2,t); s,c=S(); lx=mix(250,250,d); c.save(); c.translate(360,1130+40*0); c.scale(1.16,1.16); mae(c,t,0.,'reta',(-.95,.3) if t<22.3 else (-.6,-.6),False,True,.1,0.,False); tubo(c,[(108,72),(150,190),(20,250)],66,(246,248,255)); tubo(c,[(120,214),(10,250)],46,PM); c.restore(); lupa(c,196+26*math.sin(t*2.6),1310,1.3,.5+.1*math.sin(t*2.6))
    y=1240-54*abs(math.sin(t*6.4)); virus(c,800,y,164*min(1.06,mola(t,21.45,12,7)),t,(-.5,-.2) if t<22.9 else (0,-.8),'ri')
    if 21.62<t<23.3: [risco(c,[(800+a*150,y-190),(800+a*196,y-262)],14,(255,255,255)) for a in(-1,0,1)]
    im=poe(im,A(s))
    if 22.25<t<23.45: im=cola(im,SINT,540,300,mola(t,22.25,13,8),-2)
    if t>23.5: k=mola(t,23.6,9,5); im=cola(im,PL1 if t>=24.44 else PL0,540,mix(-300,390,min(1.08,k)),1.06+(.10*math.exp(-(t-24.44)*8) if t>=24.44 else 0),1.2*math.sin(t*3))
    im=com_pipo(im,x=960,y=1846,esc=.34,t=t,boca='reta' if t<24.44 else 'o',olhar='esq'); sh=tremor(t,[(T5,8),(24.44,24)]); return cv2.warpAffine(im,cam(540,960,1.02+.03*sm(T5,T6,t),0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
def quadro(t): return corredor(t) if t<T0 else razao(t) if t<T2 else teste(t) if t<T3 else placar90(t) if t<T4 else nariz(t) if t<T5 else empate(t) if t<T6 else corredor(t,True)
CH=set('descalço chão gelado gelada resfriado vírus piso teste razão parte metade água bacia vazia pé frio vasinhos nariz ninguém empate dúvida chinelo vindo'.split())
def _legs():
    G=[]
    for k,v in TM.items():
        g=[]
        for w in v['palavras']:
            if g and (len(' '.join(x[0] for x in g))+len(w[0])+1>19 or len(g)>=4): G.append(g); g=[]
            g.append(w)
            if w[0][-1] in '.,:?!': G.append(g); g=[]
        if g: G.append(g)
    L=[[g[0][1]-.04,g[-1][1]+g[-1][2]+.16,' '.join(x[0] for x in g).rstrip('.,:')] for g in G]
    for x,y in zip(L,L[1:]): x[1]=min(x[1],y[0])
    return L
LEG=_legs(); _pl={}
def placa_leg(s):
    if s not in _pl:
        f=mont(900,78); D=[letra(p,f,(255,206,66) if p.strip('.,:?!').lower() in CH else (255,255,255),9) for p in s.split()]; e=-14; w=sum(d.shape[1] for d in D)+e*(len(D)-1); a=np.zeros((D[0].shape[0],w,4),np.uint8); x=0
        for d in D: a[:,x:x+d.shape[1]]=poe_l(a[:,x:x+d.shape[1]],d); x+=d.shape[1]+e
        _pl[s]=a
    return _pl[s]
def _frase(L,z):
    f=mont(800,z); h=424; s,c=S(1080,h+8); cor(c,INK); c.rectangle(0,0,1080,h+8); c.fill(); cor(c,(255,255,255)); c.rectangle(0,0,1080,h); c.fill(); a=A(s); lh=int(z*1.25); top=138+(h-138-lh*len(L))//2
    for k,l in enumerate(L): q=letra(l,f,INK); hh,w=q.shape[:2]; y=top+k*lh+(lh-hh)//2; a[y:y+hh,540-w//2:540-w//2+w]=poe_l(a[y:y+hh,540-w//2:540-w//2+w],q)
    return a
FRASE=dict(A=_frase(['Se sua mãe te pega','descalço no chão gelado'],72),B=_frase(['Pé no chão gelado'],82)); YL=lambda t:1592 if t<T0 else 1560 if t<T2 else mix(1560,962,sm(10.02,10.34,t)) if t<T3 else 1540 if t<T4 else 1640 if t<T5 else 1560 if t<T6 else 1500
def pronto(t,v='A'):
    im=np.ascontiguousarray(quadro(t))
    for a,b,s in LEG:
        if a<=t<b: l=placa_leg(s); im=cola(im,l,540,YL(t),min(1.,900/l.shape[1])*(1+.14*math.exp(-(t-a)*14))); break
    if v in FRASE and t<T0: l=FRASE[v]; im[:l.shape[0]]=poe(im[:l.shape[0]],l)
    return im
if __name__=='__main__':
    m,o=sys.argv[1:3]
    if m=='folha':
        import time; ts=[float(x) for x in sys.argv[3:]]; t0=time.time(); F=[cv2.resize(pronto(t),(304,540),interpolation=cv2.INTER_AREA) for t in ts]; print(round((time.time()-t0)/len(ts),3),'s/quadro'); n=6; F+=[F[0]*0]*(-len(F)%n); cv2.imwrite(o,np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]),[1,84])
    else:
        v,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        for i in range(a,min(b,N)): p.stdin.write(pronto(i/30,v).tobytes())
        p.stdin.close(); assert p.wait()==0; print('OK',o)
