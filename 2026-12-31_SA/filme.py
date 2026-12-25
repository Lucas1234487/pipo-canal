# linha do tempo do short da reclamacao. python3 filme.py folha saida.jpg t t t | corpo saida.mkv A|B|- q0 q1
from loja import *
import json,subprocess
B='/tmp/r31'; TM=json.load(open(B+'/timing.json')); FIM=27.05; N=round(FIM*30); T0=7.12; BAM2=3.50
def camada(f,x,y,e,*a,**k): s,c=S(); c.translate(x,y); c.scale(max(e,.001),max(e,.001)); f(c,*a,**k); return A(s)
def tremor(t,L): return tuple(sum(a*math.exp(-(t-g)*11)*math.sin((t-g)*w+f) for g,a in L if t>=g) for w,f in((63,1.),(55,0.)))
def com_pipo(im,**k):
    p=im[...,::-1].copy()
    try: pipo(p,**k)
    except Exception: k.update(boca='reta',olhar='camera'); pipo(p,**k)
    return p[...,::-1].copy()
def _aviso(tx,q):
    s,c=S(330,190); [risco(c,[(165,6),(x,56)],7) for x in(50,280)]; ret(c,16,52,298,120,14,q,10); a=A(s); l=letra(tx,mont(900,54 if len(tx)<8 else 50),(255,255,255)); h,w=l.shape[:2]; a[112-h//2:112-h//2+h,165-w//2:165-w//2+w]=poe_l(a[112-h//2:112-h//2+h,165-w//2:165-w//2+w],l); return a
AB,FE=_aviso('ABERTO',(40,150,96)),_aviso('FECHADO',(206,50,60)); SENHA=etiqueta('Senha 47',INK,(255,250,232),38)
def balcao(t):
    fim=t>25.3; ta=t if not fim else 0; ra=0. if fim else min(1,.30+.70*sm(1.7,3.4,t)) if t<BAM2+1.2 else .55; b1=math.exp(-t*6) if t<1 else 0; b2=math.exp(-(t-BAM2)*6) if t>=BAM2 else sm(3.2,3.46,t)*1.; sh=tremor(t,[(0,26),(BAM2,30)]) if not fim else tremor(t,[(26.2,12)])
    z=1.02+(.07*sm(1.9,3.3,t)*(t<BAM2)+.05*mola(t,BAM2,14,8)*(1-sm(4.1,4.5,t))*(t>=BAM2) if not fim else .03*sm(25.4,27,t)); M=lambda f:cam(540,930,1+(z-1)*f,0,sh[0]*f,sh[1]*f); im=poe(np.zeros((H,W,3),np.uint8),LOJA,M(.6)); im=cola(im,ATEN,540,530,1.,0) if fim else im; im=cv2.add(im,LUZL)
    vir=sm(2.04,2.24,t)*.5+sm(2.72,2.92,t)*.5; vb='assobia' if t<1.9 or fim else 'sorriso' if t<BAM2 else 'serra' if t<4.3 else 'assobia'; ol=(.1,-.7) if t<1.9 else (.75,-.45) if t<3.3 else (-.8,.2)
    if not fim or t>26.2: im=poe(im,ilumina(camada(vendedor,800,962,.96,t,vb,ol if not fim else (.1,-.7),fim,(1. if BAM2<=t<4.2 else 0.),(-250,-60) if 1.95<t<3.3 else None),MV,(255,214,160),(-10,-3),10),M(.9))
    if not fim:   # plaquinha aberto/fechado
        px,py=560,700; k=vir; e=abs(math.cos(k*math.pi)); a=AB if k<.5 else FE; q=cv2.resize(a,(max(4,int(a.shape[1]*max(.04,e))),a.shape[0]),interpolation=cv2.INTER_AREA); im=cola(im,q,px,py,.78,2.5*math.sin(t*3))
    if BAM2+.3<=t<T0 : im=poe(im,ilumina(camada(cliente,300,1080,1.04,t,ra*.8,'serra' if t<5.8 else 'x',(.0,.35) if t>4.6 else (.8,.1),'tab'),MC,(255,226,180),(11,-2),10),M(1.))
    else: im=poe(im,ilumina(camada(cliente,300,1080,1.04,t,ra if not fim else .2+.6*sm(26.2,26.9,t),'grita' if (t<1.7 or BAM2-.05<=t) and not fim else 'serra' if not fim else 'x',(.85,.05) if not fim else (.2,.7),'mesa',max(b1,b2) if not fim else 0,fim),MC,(255,226,180),(11,-2),10),M(1.))
    im=poe(im,BALC,M(1.08)); s,c=S()
    if not fim: barra(c,650,1262-70*max(b1*.6,(b2*.5 if t>=BAM2 else 0)),.80,1.,-.05+.10*b1,t)
    else:   # hoje: a caixa errada
        o=mola(t,26.2,14,8) if t>26.2 else 0; ret(c,470,1130,260,170,8,(206,152,96),10); risco(c,[(600,1130),(600,1300)],22,(240,214,150)); 
        if o>.02: c.save(); c.translate(600,1130-150*o); barra(c,0,0,.62*max(.05,o),1.,.2*math.sin(t*4),t); c.restore(); forma(c,[(470,1134),(440,1070),(560,1090),(590,1134)],(226,176,120),9,.02); forma(c,[(730,1134),(764,1070),(640,1090),(610,1134)],(226,176,120),9,.02)
    im=poe(im,A(s),M(1.08))
    for g,x,y in((0,470,1240),(BAM2,470,1230)):
        if not fim and 0<=t-g<.30: s,c=S(); estrela(c,x,y,200*(.6+.4*mola(t-g+.02,0,26,12)),g); im=poe(im,A(s))
    if BAM2-.30<t<BAM2+.3: s,c=S(); k=((t-BAM2+.30)/.30)**2 if t<BAM2 else 1; tabuleta(c,440,mix(760,1236,min(1,k)),1.0,-.25+.2*k); im=poe(im,A(s),M(1.))
    im=com_pipo(im,x=934,y=1300,esc=.34,t=t,boca='o' if (t<1 or BAM2<t<4.4) and not fim else 'reta',olhar='esq',pula=36*abs(math.sin((t-BAM2)*9))*math.exp(-(t-BAM2)*3) if t>=BAM2 and not fim else 0)
    if not fim: im=cola(im,SENHA,934,1338,.9,4)
    if 1.9<t<3.4 or t<.0: pass
    if not fim and (t<1.9 or t>4.4): s,c=S(); [nota_m(c,690-60*k+12*math.sin(t*4+k),700-60*k-(t*50%50)+60,.9) for k in range(2)]; im=poe(im,A(s),M(.9))
    if 4.45<t<T0: im=cola(im,ANOS,530,1378,mola(t,4.5,14,9)*1.,-2)
    return cv2.multiply(im,VIN,scale=1/255.)
ANOS=etiqueta('quase 4 mil anos',INK,(255,226,120),50)
ATEN=(lambda l,s,c:(ret(c,12,12,580,120,16,(60,130,210),11),poe_l(A(s),np.pad(l,((72-l.shape[0]//2,144-72+l.shape[0]//2-l.shape[0]),(302-l.shape[1]//2,604-302+l.shape[1]//2-l.shape[1]),(0,0)))))[-1])(letra('ATENDIMENTO',mont(900,64),(255,255,255)),*S(604,144))
def _lado(tx,q): l=letra(tx,mont(900,60),(255,255,255)); h,w=l.shape[:2]; s,c=S(w+70,h+34); ret(c,10,8,w+50,h+18,14,q,9); a=A(s); a[17:17+h,35:35+w]=poe_l(a[17:17+h,35:35+w],l); return a
PED_,CHE=_lado('PEDIU',(40,150,96)),_lado('CHEGOU',(206,50,60)); NAN=etiqueta('Cliente: Nanni',INK,(255,250,232),50)
INTER=letra('?',mont(900,330),(255,226,120),14)
def compara(t):
    s,c=S(); c.rectangle(0,0,W,990); c.set_source(rgrad(540,560,800,(0,(120,206,190)),(1,(44,132,132)))); c.fill(); c.rectangle(0,990,W,930); c.set_source(rgrad(540,1260,800,(0,(150,96,120)),(1,(84,44,78)))); c.fill(); risco(c,[(0,990),(W,990)],20); k1,k2=mola(t,8.9,12,7),mola(t,10.25,12,7)
    if t>8.9: barra(c,540,600+700*0-560*(1-min(1,k1)),1.75*min(1.05,k1),0.,.04*math.sin(t*2),t)
    if t>10.25: barra(c,540,1240,1.75*min(1.05,k2),1.,-.06+.03*math.sin(t*3),t)
    im=A(s)[...,:3]; im=cola(im,NAN,540,250,mola(t,7.75,13,8),-2)
    if t>8.95: im=cola(im,PED_,190,410,mola(t,8.95,14,9),-6)
    if t>10.3: im=cola(im,CHE,206,1070,mola(t,10.3,14,9),-5)
    if 9.0<t<10.25: im=cola(im,INTER,540,1230,mola(t,9.0,12,8)*(1+.05*math.sin(t*14)),6*math.sin(t*7))
    if t<8.9: im=poe(im,ilumina(camada(cliente,540,1330-0,1.5,t,.35,'x' if t<8.2 else 'serra',(0,0),'tab'),MC,(255,226,180),(11,-2),10)); im=cola(im,NAN,540,250,mola(t,7.75,13,8),-2)
    sh=tremor(t,[(10.35,16)]); im=cv2.warpAffine(im,cam(540,960,1.02+.03*sm(7.1,11.6,t),0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE); return im
def expulso(t):
    im=poe(np.zeros((H,W,3),np.uint8),LOJA,cam(700,820,1.25)); im=cv2.convertScaleAbs(im,alpha=.8); sh=tremor(t,[(12.42,22)]); s,c=S(); c.rectangle(0,1330,W,600); c.set_source(grad(0,1330,0,1920,(0,(196,150,108)),(1,(110,74,72)))); c.fill(); risco(c,[(0,1330),(W,1330)],12); ret(c,700,560,340,780,8,(60,34,48),14); im=poe(im,A(s))
    im=poe(im,ilumina(camada(vendedor,880,1010,.80,t,'sorriso' if t>12.4 else 'assobia',(-.8,.2)),MV,(255,214,160),(-10,-3),10)); u=max(0,t-12.42); s,c=S()
    if t<12.42: x,y,g=600,1050,0
    else: x,y,g=600-420*min(1.05,u*1.15),1050-460*u*(1-u*1.05)*1.6 if u<.95 else 1160,-7.5*min(u,.95)
    if u>1.0: g=-math.pi/2*0-6.8; y=1196
    c.save(); c.translate(x,y); c.scale(.92,.92); mensageiro(c,t if u<1 else 0,g); c.restore()
    if 12.30<t<12.75: k=sm(12.30,12.42,t)*(1-sm(12.55,12.75,t)); tubo(c,[(860,1160),(860-190*k,1130-30*k)],62,(150,70,140),10); forma(c,[(700-190*k+140,1070),(740-190*k+140,1066),(752-190*k+140,1150),(640-190*k+140,1160),(640-190*k+140,1126)],(110,70,50),10,.12)
    if 0<=t-12.42<.3: estrela(c,610,1090,190*(.6+.4*mola(t-12.42,0,26,12)),.3)
    if u>1.: [elip(c,x+math.cos(t*6+k*2.09)*110,y-170+math.sin(t*6+k*2.09)*26,14,14,(255,214,90),6) for k in range(3)]
    im=poe(im,A(s)); return cv2.warpAffine(im,cam(540,960,1.03,0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
_r=np.random.default_rng(21); PIL=[(float(_r.uniform(90,990)),float(_r.uniform(0,1)),float(_r.uniform(-.7,.7)),float(_r.uniform(.62,.92))) for _ in range(46)]; PIL.sort(key=lambda q:q[1])
def pilha(t):   # abre o armario e despenca
    im=cv2.convertScaleAbs(LOJA[...,:3],alpha=.62); ab=sm(16.2,16.55,t); sh=tremor(t,[(17.4+k*.12,9) for k in range(9)]+[(16.5,14)]); s,c=S(); ret(c,170,430,740,900,14,(120,70,58),14); ret(c,200,460,680,840,8,(34,20,34),8); n=int(18*sm(16.3,17.2,t)); 
    for k in range(30): x=250+(k%5)*145; y=1220-(k//5)*150; tabuleta(c,x,y,.60,((k*37)%7-3)*.05)
    for q in(0,1):   # portas
        x0=200 if q==0 else 880; w=340*(1-ab*1.0)+20; c.new_path(); P=[(x0,460),(x0+(w if q==0 else -w),460+60*ab),(x0+(w if q==0 else -w),1300-60*ab+90*ab),(x0,1300)]; forma(c,P,(158,98,74),10,.0); elip(c,x0+((w-40) if q==0 else -(w-40)),890,17,17,OUR,7)
    im=poe(im,A(s)); im=cola(im,CASA,540,336,mola(t,16.45,13,8) if t>16.45 else 0,-2); s,c=S(); c.rectangle(0,1330,W,600); c.set_source(grad(0,1330,0,1920,(0,(136,84,72)),(1,(66,36,52)))); c.fill(); risco(c,[(0,1330),(W,1330)],12)
    if t<16.2 : c.save(); c.translate(540,1010); c.restore()
    im=poe(im,A(s)); f=ilumina(camada(vendedor,540 if t<17.3 else 540+330*sm(17.3,17.7,t),1080,.92 if 1 else 1,t,'sorriso' if t<16.2 else 'serra',(0,0) if t<16.2 else (-.7,-.4),False,0. if t<16.4 else 1.),MV,(255,214,160),(-10,-3),10); im=poe(im,f) if t<17.3 or 1 else im; s,c=S()
    for i,(x,_,g,e) in enumerate(PIL):
        t1=17.35+i*.036; d=t-t1
        if d<0: continue
        yf=1500-(i//7)*92+(i%3)*18; y=700+2600*d*d; y=yf-(34*math.exp(-(d)*5)*abs(math.sin(d*16))) if y>yf else y; tabuleta(c,x,min(y,yf),e,g+(1.5-min(1.5,d*3))*.3)
    im=poe(im,A(s)); im=com_pipo(im,x=150,y=1490-(420*sm(17.6,18.2,t)),esc=.36,t=t,boca='o',olhar='camera') if t>16.6 else im
    return cv2.warpAffine(im,cam(540,960,1.03,0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
CASA=etiqueta('casa do vendedor',(255,255,255),(206,50,60),58)
def _podio():
    s,c=S(); ret(c,190,1150,700,64,8,(236,230,220),11); ret(c,230,1214,620,720,6,grad(230,0,850,0,(0,(222,214,204)),(1,(166,156,158))),11); ret(c,266,1250,548,210,12,OUR,10); a=A(s)
    for tx,y,z in(('RECLAMAÇÃO Nº 1',1306,50),('cerca de 1750 a.C.',1396,44)): l=letra(tx,ImageFont.truetype(FA,z) if z==50 else mont(800,z),INK); h,w=l.shape[:2]; a[y-h//2:y-h//2+h,540-w//2:540-w//2+w]=poe_l(a[y-h//2:y-h//2+h,540-w//2:540-w//2+w],l)
    return a
PODIO=_podio()
def recorde(t):
    im=FUN2.copy(); s,c=S(); [(c.new_path(),c.move_to(540,820),c.line_to(540+1500*math.cos(a),820+1500*math.sin(a)),c.line_to(540+1500*math.cos(a+.15),820+1500*math.sin(a+.15)),cor(c,(255,230,170,.10)),c.fill()) for a in np.arange(0,6.28,.314)+t*.3]; im=poe(im,A(s)); im=poe(im,PODIO); s,c=S(); k=mola(t,19.42,12,7); elip(c,540,1152,190,14,(20,15,38,.45),0); tabuleta(c,540,900-560*(1-min(1,k)),1.95,.02*math.sin(t*3))
    if t>20.75: e=mola(t,20.75,14,8); c.save(); c.translate(540,660); c.scale(max(e,.01),max(e,.01)); forma(c,[(-120,30),(-140,-80),(-70,-20),(0,-120),(70,-20),(140,-80),(120,30)],OUR,11,.02); [elip(c,x,y,14,14,q,6) for x,y,q in((-140,-84,(214,60,84)),(0,-126,(60,150,214)),(140,-84,(214,60,84)))]; c.restore()
    if t>21.55: 
        for k_ in range(5): e=mola(t,21.55+.07*k_,16,9); q=(255,208,64) if k_==0 else (90,80,120); c.save(); c.translate(300+k_*120,1560); c.scale(max(e,.01)*.9,max(e,.01)*.9); forma(c,[(math.cos(i*math.pi/5-1.571)*(56 if i%2==0 else 25),math.sin(i*math.pi/5-1.571)*(56 if i%2==0 else 25)) for i in range(10)],q,9,.03); c.restore()
    im=poe(im,A(s)); im=com_pipo(im,x=930,y=1152,esc=.40,t=t,boca='sorriso',olhar='esq',pula=20*abs(math.sin(t*6))); return cv2.warpAffine(im,cam(540,960,1+.06*sm(19.4,22.5,t)),(W,H),borderMode=cv2.BORDER_REPLICATE)
FUN2=np.dstack([np.clip(np.exp(-(((np.arange(W)[None]-540)/620)**2+((np.arange(H)[:,None]-880)/900)**2))*v+b,0,255) for v,b in((130,46),(60,18),(96,30))]).astype(np.uint8)
def espera(t):   # ate hoje na fila
    M=cam(540,930,1.02+.06*sm(22.6,25.4,t)); im=poe(np.zeros((H,W,3),np.uint8),LOJA,cam(540,930,1.02)); im=cv2.convertScaleAbs(im,alpha=.62); os_=t>=24.0; im=poe(im,ilumina(camada(cliente,430,1080,1.10,t,0.,'x',(.6,-.4),'mesa',0,False,os_),MC,(255,226,180),(11,-2),10),M); im=poe(im,BALC,M); s,c=S(); 
    if os_: [risco(c,[(1080,440),(1080-300*math.cos(a),440+300*math.sin(a))],4,(230,230,240,.7)) for a in(.1,.5,.9,1.3)]; [risco(c,[(1080-r*math.cos(a),440+r*math.sin(a)) for a in(.1,.5,.9,1.3)],4,(230,230,240,.7)) for r in(90,170,250)]; risco(c,[(330,740),(560,690),(610,900)],4,(230,230,240,.6))
    im=poe(im,A(s),M); im=cola(im,FE,820,760,.95,3*math.sin(t*2)); im=cola(im,SENHA,700,1256,1.1,-6)
    if 24.0<=t<24.12: im=cv2.addWeighted(im,.4,np.full_like(im,255),.6,0)
    im=com_pipo(im,x=934,y=1300,esc=.34,t=t,boca='reta',olhar='esq'); return cv2.multiply(im,VIN,scale=1/255.)
def quadro(t): return balcao(t) if t<7.12 else compara(t) if t<11.62 else expulso(t) if t<14.06 else pilha(t) if t<19.36 else recorde(t) if t<22.52 else espera(t) if t<25.36 else balcao(t)
CH=set('pagou caro errado bronca quatro mil barro nanni bom ruim destrataram mensageiro melhor tabuleta vendedor reclamações reclamação antiga dinheiro ninguém hoje igual'.split())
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
FRASE=dict(A=_frase(['Quando você paga caro','e o vendedor manda o pior'],70),B=_frase(['A primeira reclamação'],78))
def pronto(t,v='A'):
    im=np.ascontiguousarray(quadro(t))
    for a,b,s in LEG:
        if a<=t<b: l=placa_leg(s); im=cola(im,l,512,1486 if not 19.36<=t<22.52 else 1690 if t>21.5 else 1540,min(1.,900/l.shape[1])*(1+.14*math.exp(-(t-a)*14))); break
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
