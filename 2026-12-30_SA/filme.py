# linha do tempo do short do cutucador. python3 filme.py folha saida.jpg t t t | corpo saida.mkv A|B|- q0 q1
from igreja import *
import json,subprocess
B='/tmp/r30'; TM=json.load(open(B+'/timing.json')); FIM=29.45; N=round(FIM*30); T0=7.4; POC,POC2=3.22,6.74; TOC,ATC=19.34,22.86
def camada(f,x,y,e,*a,**k): s,c=S(); c.translate(x,y); c.scale(max(e,.001),max(e,.001)); f(c,*a,**k); return A(s)
def tremor(t,L): return tuple(sum(a*math.exp(-(t-g)*11)*math.sin((t-g)*w+f) for g,a in L if t>=g) for w,f in((63,1.),(55,0.)))
_g=lambda a,b:np.broadcast_to((np.array(a)+(np.array(b)-np.array(a))*np.linspace(0,1,W)[:,None])[None],(H,W,3)).astype(np.uint8).copy(); MF=_g((255,250,250),(214,196,206)); MT=_g((226,206,206),(236,214,206)); MP_=_g((190,168,172),(190,168,172))
def com_pipo(im,**k):
    p=im[...,::-1].copy()
    try: pipo(p,**k)
    except Exception: k.update(boca='reta',olhar='camera'); pipo(p,**k)
    return p[...,::-1].copy()
def _bla():
    s,c=S(360,190); forma(c,[(20,20),(340,16),(344,120),(150,128),(96,176),(104,126),(16,122)],(255,255,255),9,.08); a=A(s); l=letra('blá blá blá',mont(800,50),INK); h,w=l.shape[:2]; a[70-h//2:70-h//2+h,180-w//2:180-w//2+w]=poe_l(a[70-h//2:70-h//2+h,180-w//2:180-w//2+w],l); return a
BLA=_bla()
def padre(c,t): forma(c,[(-70,0),(70,0),(110,60),(120,300),(-120,300),(-110,60)],(250,248,252),9,.12); risco(c,[(-20,10),(-20,120)],14,PRE); risco(c,[(20,10),(20,120)],14,PRE); cachos(c,[(-70,-90,30),(-74,-40,28),(70,-90,30),(74,-40,28)]); forma(c,[(-60,-110),(0,-130),(60,-110),(68,-40),(30,14),(-30,14),(-68,-40)],PL,9,.17); [risco(c,[(s*26-16,-64),(s*26+16,-64)],8) for s in(-1,1)]; elip(c,0,-14,13,6+8*abs(math.sin(t*9)),(120,20,48),6); ret(c,-170,120,340,260,14,(150,92,62),11); ret(c,-190,104,380,44,10,(178,112,74),10)
def ponta(t):   # a vara chega aos poucos, para, chega mais
    x=664-74*sm(1.42,1.62,t)-70*sm(2.02,2.20,t)-46*sm(2.62,2.78,t)
    if t>=3.08: x=mix(474,560,sm(3.08,3.16,t)) if t<3.16 else mix(560,424,sm(3.16,POC,t)) if t<POC else 424+ (190*sm(POC+.12,3.75,t))
    if t>6.3: x=mix(614,650,sm(6.3,6.5,t)) if t<6.6 else mix(650,430,sm(6.6,POC2,t)) if t<POC2 else 430+170*sm(POC2+.1,7.2,t)
    return x
def pew(t):
    ac=t>=POC; d=t-POC; sh=tremor(t,[(0,20),(POC,26),(POC2,20)]); z=1.02+.05*sm(1.3,3.1,t)*(t<POC)+.05*mola(t,POC,14,8)*(1-sm(3.9,4.4,t))*(t>=POC); M=lambda f:cam(470,930,1+(z-1)*f,0,sh[0]*f-70*(z-1)*f,sh[1]*f-30*(z-1)*f)
    im=poe(np.zeros((H,W,3),np.uint8),NAVE,M(.5)); im=poe(im,ilumina(camada(padre,168,720,.74,t),MP_),M(.6)); im=cv2.add(im,LUZN)
    if t<POC: im=cola(im,BLA,392+4*math.sin(t*5),560,.86*(1+.04*math.sin(t*11)),-3)
    ol=(-.1,.5) if not ac else (.0 ,.6); s,c=S(); [cabeca(c,x,y,.70,k,t,((.75,.5) if x<350 else (-.8,.5)) if ac or t>1.4 else (0,.3)) for k,(x,y) in enumerate(((116,1050),(610,1010),(1010,1060)))]; im=poe(im,ilumina(A(s),MP_),M(.75)); px=ponta(t); py=892; q=lambda X:py+(X-px-34)*(1236-py)/(1120-px-34); hm=((-150,(q(725)-952)/.98),(96,(q(966)-952)/.98))
    im=poe(im,ilumina(camada(cutu,872,952,.98,t,0.,hm),MT,(255,236,200),(-10,-3),10),M(.9)); im=poe(im,ilumina(camada(dorm,330,1090,.98,t,1. if ac else 0.,min(1.2,mola(d,.05,14,7)) if ac else 0.,max(0,1-d*1.3) if ac else 0.,(.85,-.3)),MF,(255,240,214),(11,-2),10),M(1.))
    s,c=S(); vara(c,(px+34,py),(1120,1236)); bola(c,px,py-2,38); [tubo(c,[(X-20+k*16,q(X)-20),(X-16+k*16,q(X)+16)],17,PM,6) for X in(725,966) for k in range(3)]; im=poe(im,A(s),M(1.)); im=poe(im,BANCO,M(1.08))
    for g in(POC,POC2):
        if 0<=t-g<.30: s,c=S(); estrela(c,410,870,190*(.6+.4*mola(t-g,0,26,12)),g); im=poe(im,A(s))
    im=com_pipo(im,x=700,y=1352,esc=.30,t=t,boca='reta' if not ac else 'o',olhar='esq' if t>1.4 else 'camera',pula=30*abs(math.sin(d*9))*math.exp(-d*3) if ac else 0)
    return cv2.multiply(im,VIN,scale=1/255.)
def _porta():
    s,c=S(); c.set_source(grad(0,0,W,0,(0,(122,74,56)),(.5,(156,98,70)),(1,(104,60,52)))); c.paint(); [risco(c,[(k*180,-10),(k*180,H)],9,(70,38,40)) for k in range(7)]; [ret(c,-20,y,1120,64,10,(60,56,80),10) for y in(250,1610)]; [elip(c,60+k*192,y+32,15,15,(120,116,144),6) for k in range(6) for y in(250,1610)]; return A(s)[...,:3]
PORTA=_porta()
def _cartaz():
    s,c=S(860,1180); forma(c,[(26,30),(430,16),(836,34),(846,590),(832,1152),(430,1166),(30,1148),(16,590)],(248,232,190),13,.06,lambda c:(c.set_source(rgrad(430,590,820,(0,(0,0,0,0)),(1,(150,100,40,.34)))),c.paint())); a=A(s)
    for tx,y,z in(('PROCURA-SE',150,104),('ACORDADOR',800,86),('DE PREGUIÇOSO',898,70)): l=letra(tx,ImageFont.truetype(FA,z),INK); h,w=l.shape[:2]; a[y-h//2:y-h//2+h,430-w//2:430-w//2+w]=poe_l(a[y-h//2:y-h//2+h,430-w//2:430-w//2+w],l)
    return a
CAR=_cartaz(); XEL=etiqueta('20 xelins por ano',INK,(255,226,120),74); PREGO=(lambda s,c:(elip(c,24,24,17,17,(150,146,176),8),A(s))[-1])(*S(48,48))
def vaga(t):
    z=1+.05*sm(7.4,15.6,t); sh=tremor(t,[(7.62,14),(11.62,12)]); im=PORTA.copy(); k=mola(t,7.42,12,8); y0=900-1500*(1-min(1,k)) ; g=-2.2*math.exp(-(t-7.6)*1.4)*math.cos((t-7.6)*8) if t>7.6 else 5; im=cola(im,np.dstack([CAR[...,:3]*0,CAR[...,3]//3]),560,y0+22,1.,g); im=cola(im,CAR,540,y0,1.,g); im=cola(im,PREGO,540,y0-556,1.,0)
    s,c=S(); c.translate(540,y0); c.rotate(math.radians(g)); c.rectangle(-392,-372,784,520); c.clip(); w=t-13.0
    if t<12.9: c.save(); c.translate(0,40); c.scale(.80,.80); dorm_=0; c.save(); c.translate(150,-190); c.scale(.62,.62); cutu(c,t,0.,((-150,96),(96,186))); c.restore(); c.restore(); vara(c,(-296,-150),(222,26),17); bola(c,-312,-156,28)
    else:   # anda pelo corredor acordando gente
        x=-330+660*min(1,max(0,w/2.3)); [ (lambda X,ac:(c.save(),c.translate(X,20+(-34*abs(math.sin((x-X)/40)) if 0<x-X<120 else 0)),c.scale(.34,.34),(dorm(c,t+k,1. if ac else 0.,0.,.6 if ac else 0.)),c.restore()))(-300+k*150,x>-300+k*150) for k in range(5)]; ret(c,-372,84,744,80,8,(150,92,62),9); c.save(); c.translate(x+34,-120-8*abs(math.sin(t*13))); c.scale(.36,.36); cutu(c,t,0.,((-150,124),(96,166))); c.restore(); vara(c,(x-20,-84),(x-10,20+16*math.sin(t*13)),11); bola(c,x-9,24+16*math.sin(t*13),15)
    im=poe(im,cv2.warpAffine(A(s),np.float32([[1,0,0],[0,1,0]]),(W,H)))
    if t>11.60: im=cola(im,XEL,540,1336,mola(t,11.60,14,8),-4)
    return cv2.warpAffine(im,cam(540,930,z,0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
def _veludo():
    x=np.arange(W+1300)[None]; f=.62+.38*np.abs(np.sin(x/62.))**1.4+.05*np.sin(x/17.); b=np.array([46,18,112],float)[None,None]*np.broadcast_to(f[...,None],(H,W+1300,1)); g=np.exp(-((np.arange(H)[:,None]-900)/900.)**2)[...,None]; return np.clip(b*(.45+.75*g),0,255).astype(np.uint8)
VEL=_veludo()
def pontas(t):   # a vara inteira, duas pontas
    X=mix(560,0,sm(16.9,17.55,t)); X=mix(X,1180,sm(19.95,20.5,t)); im=VEL[:,int(X*.55):int(X*.55)+W].copy(); s,c=S(); c.set_source(rgrad(540,900,760,(0,(255,230,180,.26)),(1,(255,200,120,0)))); c.paint(); im=cv2.add(im,A(s)[...,:3]); sh=tremor(t,[(TOC,24),(ATC,26)])
    dp=0; yr=690
    if t<19.9: dp=mix(0,-70,sm(18.85,19.15,t)) if t<19.2 else mix(-70,196,sm(19.2,TOC,t)) if t<TOC else 196-230*sm(TOC+.1,19.85,t)
    y=690; an=0 if t<18.7 or t>19.9 else dp/900; s,c=S()
    if X<900: ac=t>=TOC; d=t-TOC; im=poe(im,ilumina(camada(dorm,372-X,1330,.94,t,1. if ac else 0.,min(1.2,mola(d,.05,14,7)) if ac else 0.,max(0,1-d*1.3) if ac else 0.,(0,-.6)),MF,(255,226,190),(11,-2),10))
    if X>300: est='dorme' if t<21.0 else 'coca' if t<ATC-.10 else 'espirra' if t<23.25 else 'dorme' if 0 else 'espirra'; im=poe(im,ilumina(camada(moca,372+1180-X,1330,.98,t,est,1. if est=='coca' else 0.),MF,(255,226,190),(11,-2),10))
    yr=y+110*sm(19.95,20.5,t); vara(c,(330-X,y+dp),(1484-X,yr),30); bola(c,320-X,y+dp,62)
    if X>200: rabo(c,1480-X,yr,1.0,t,math.pi*.5+.10-.16*sm(20.8,21.1,t)+.17*math.sin(t*15)*sm(20.9,21.2,t)*(t<ATC)+1.75*mola(t,ATC,9,5)*(t>=ATC))
    im=poe(im,A(s))
    if 0<=t-TOC<.32: s,c=S(); estrela(c,372-X,944,210*(.6+.4*mola(t-TOC,0,26,12)),.4); im=poe(im,A(s))
    if t>=ATC: e=mola(t,ATC,18,8); im=cola(im,ATCH,560,560,e*1.,-7+2*math.sin(t*40)*math.exp(-(t-ATC)*5)); s,c=S(); [elip(c,470+(k*83%240)-120+(t-ATC)*(520+k*90)*math.cos(k*.7-1.2),1290+(t-ATC)*(420+k*50)*math.sin(k*.9-2.2)+500*(t-ATC)**2,9+k%3*4,9+k%3*4,(200,236,255),5) for k in range(12)]; im=poe(im,A(s))
    return cv2.warpAffine(im,cam(540,960,1.02,0,*sh),(W,H),borderMode=cv2.BORDER_REPLICATE)
ATCH=(lambda s,c:(forma(c,[(500+math.cos(i*math.pi/14)*(480 if i%2 else 360),190+math.sin(i*math.pi/14)*(176 if i%2 else 126)) for i in range(28)],(255,250,232),12,.02),poe_l(A(s),np.pad(letra('ATCHIM!',mont(900,136),(214,52,70),12),((0,0),(0,0),(0,0)))[:1] if 0 else A(s)))[-1])(*S(1000,380)); _l=letra('ATCHIM!',mont(900,130),(214,52,70),10); ATCH[190-_l.shape[0]//2:190-_l.shape[0]//2+_l.shape[0],500-_l.shape[1]//2:500-_l.shape[1]//2+_l.shape[1]]=poe_l(ATCH[190-_l.shape[0]//2:190-_l.shape[0]//2+_l.shape[0],500-_l.shape[1]//2:500-_l.shape[1]//2+_l.shape[1]],_l)
def quem(t):
    z=1.02+.12*sm(23.4,29.4,t); M=lambda f:cam(560,900,1+(z-1)*f,0,0,0); im=poe(np.zeros((H,W,3),np.uint8),NAVE,M(.5)); im=cv2.add(im,LUZN); s,c=S(); [cabeca(c,x,y,.74,k,t,(.8,.2) if x<540 else (-.8,.2)) for k,(x,y) in enumerate(((130,1040),(960,1050)))]; im=poe(im,ilumina(A(s),MP_),M(.75))
    im=poe(im,ilumina(camada(cutu,560,1040+3*math.sin(t*2),1.22,t,1.,((-96,150),(-60,236)),'x'),MF,(255,240,214),(11,-2),10),M(.95)); s,c=S(); vara(c,(452,640),(478,1420),26); bola(c,450,622,46); mao_punho(c,462,1222+0,44,PM); mao_punho(c,470,1326,44,PM); im=poe(im,A(s),M(.95)); im=poe(im,BANCO,M(1.08))
    if t>26.75:   # a pipo vem com uma varinha
        k=mola(t,26.8,11,8); a=150*sm(27.55,27.75,t)+120*sm(28.15,28.33,t)+70*sm(28.8,28.95,t); x=1010-a*.62; y=1352-0; ps=(x-60,1190); pt=(x-330,1030-a*.16); im=com_pipo(im,x=x,y=y+260*(1-min(1,k)),esc=.46,t=t,boca='sorriso',olhar='esq',ang=-4); s,c=S(); vara(c,pt,(ps[0]+120,ps[1]+70+260*(1-min(1,k))),14); bola(c,pt[0],pt[1]+0*(1-min(1,k)),22); im=poe(im,A(s))
    return cv2.multiply(im,VIN,scale=1/255.)
def quadro(t): return pew(t) if t<7.4 else vaga(t) if t<15.62 else pontas(t) if t<23.42 else quem(t)
CH=set('dormiu igreja inglaterra 1700 paga cutucar emprego acordador preguiçoso vinte xelins sermão dormir pontas bolinha metal homens rabo raposa mulheres coisa cutuca cutucador'.split())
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
FRASE=dict(A=_frase(['Quando você dorme na igreja','e o cutucador vem vindo'],64),B=_frase(['O cutucador da igreja'],78))
def pronto(t,v='A'):
    im=np.ascontiguousarray(quadro(t))
    for a,b,s in LEG:
        if a<=t<b: l=placa_leg(s); im=cola(im,l,512,1486,min(1.,900/l.shape[1])*(1+.14*math.exp(-(t-a)*14))); break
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
