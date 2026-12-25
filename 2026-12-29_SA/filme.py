# linha do tempo do short da escola. python3 filme.py folha saida.jpg t t t | corpo saida.mkv A|B|- q0 q1
from escola import *
import json,subprocess
from PIL import Image,ImageDraw,ImageFont
import importlib.util as _u
_s=_u.spec_from_file_location('cenas28',os.path.dirname(P1)+'/2026-12-28_SA/cenas.py'); C28=_u.module_from_spec(_s); _s.loader.exec_module(C28); mont,letra,cola,etiqueta,FT,FA=C28.mont,C28.letra,C28.cola,C28.etiqueta,C28.FT,C28.FA
B='/tmp/r29'; TM=json.load(open(B+'/timing.json')); FIM=29.95; N=round(FIM*30); T0=9.0; G_=[2.96,4.58,6.33]+[7.25+.205*k for k in range(6)]; SH=[0.]+G_+[1.02]
def camada(f,x,y,e,*a,**k): s,c=S(); c.translate(x,y); c.scale(max(e,.001),max(e,.001)); f(c,*a,**k); return A(s)
def golpe(t):
    for i,s in enumerate(G_):
        r=i>=3; a0,a1,h,v=(.10,.03,.05,.08) if r else (.42,.07,.20,.30)
        if s-a0<=t<s-a1: return -.16*sm(s-a0,s-a1-.04,t)
        if s-a1<=t<s: return mix(-.16,1.,((t-s+a1)/a1)**2)
        if s<=t<s+h: return 1.
        if s+h<=t<s+h+v: return 1-sm(s+h,s+h+v,t)
    return 0.
def tremor(t,L,p=1.): return tuple(p*sum(a*math.exp(-(t-g)*11)*math.sin((t-g)*w+f) for g,a in L if t>=g) for w,f in((63,1.),(55,0.)))
MP=dict(marca=[etiqueta(f'Varadas: {k}',INK,(255,250,232),46) for k in range(10)],sum=etiqueta('Suméria, cerca de 2000 a.C.',(255,255,255),(30,60,136),42),frase=etiqueta('“Por que você está atrasado?”',INK,(255,226,120),46))
def raios(t,q1,q2,cy=900): s,c=S(); cor(c,q1); c.paint(); [(c.new_path(),c.move_to(540,cy),c.line_to(540+1700*math.cos(a),cy+1700*math.sin(a)),c.line_to(540+1700*math.cos(a+.16),cy+1700*math.sin(a+.16)),cor(c,q2),c.fill()) for a in np.arange(0,6.28,.3142)+t*.35]; return A(s)[...,:3]
def sala(t):
    fim=t>28; g=0. if fim else golpe(t); n=sum(t>=s for s in G_); est='medo'; q=0.; dy=0; dx=0; ol=(.8,-.5); pr=16
    if not fim:
        if 1.72<=t<2.88: est='fala'; ol=(-.9,.1)
        elif 3.44<=t<4.58: est='pula'; dy=-150*math.sin(min(1,(t-3.44)/.5)*math.pi*.5)*(1-sm(4.42,4.58,t))
        elif 5.08<=t<6.86: est='feia'; dy=40; q=0 if t<6.33 else mola(t,6.33,14,8)
        if any(s<=t<s+.45 for s in G_[:3]) or t>=1.02 and t<1.6: pr=9; dy+=26
    else: dx=-640*(1-sm(29.0,29.5,t))+26*math.exp(-max(0,t-29.5)*9)*math.sin(max(0,t-29.5)*30); pr=16
    ton=1. if 6.95<t<9 else 0.; sh=tremor(t,[(0,16)]+[(s,24 if i<3 else 13) for i,s in enumerate(G_)]+[(1.02,14)]); z=1.02+.02*math.sin(t*.9)+(.07*mola(t,1.0,9,6)*(1-sm(1.55,1.75,t)) if t<1.8 else 0); M=lambda f:cam(540,960,1+(z-1)*f,0,sh[0]*f,sh[1]*f)
    im=poe(np.zeros((H,W,3),np.uint8),SALA,M(.6)); im=cv2.add(im,LUZS); bo='grita' if (t<.1 or .98<t<1.7 or any(s-.12<t<s+.42 for s in G_)) and not fim else 'serra'
    im=poe(im,ilumina(camada(fiscal,772,905,1.10,t,g,bo),MF_,(255,232,190),(-10,-3),10),M(.95)); s,c=S(); c.translate(292+dx,1062+dy); c.scale(.94,.94); aluno(c,t if est!='pula' else t,est,ol,pr,q,ton); al=A(s); im=poe(im,ilumina(al,MA_,(255,236,190),(11,-2),10),M(1.)); im=poe(im,BANCO,M(1.1))
    if est=='fala': s,c=S(); forma(c,[(60,640),(70,590),(180,574),(236,606),(230,668),(170,690),(150,730),(130,692),(76,684)],(255,255,255),9,.14); [cunha(c,96+k*34,618+(k%2)*22,(0,-1.57,.7)[k%3],1.1,(196,58,48)) for k in range(4)]; im=poe(im,A(s),M(1.))
    for i,s_ in enumerate(G_):
        d=t-s_
        if 0<=d<(.26 if i<3 else .13): s,c=S(); estrela(c,176,1262,(190 if i<3 else 140)*(.6+.4*mola(d,0,26,12)),i*.4); im=poe(im,A(s))
    if t>=1.0 and t<1.62 and not fim: s,c=S(); [risco(c,[(560-a,720+b),(480-a*1.9,720+b*1.8)],13,(255,255,255)) for a,b in((0,-70),(18,-10),(18,56),(0,120))]; im=poe(im,A(s))
    if n and not fim: k=1+.5*math.exp(-(t-G_[n-1])*14); im=cola(im,MP['marca'][n],880,1376,k*.94,3)
    if fim and 29.0<t<29.7: s,c=S(); [elip(c,120+dx+k*70-60,1250-18*k,(34-k*5)*(1-sm(29.3,29.7,t))+1,(34-k*5)*(1-sm(29.3,29.7,t))+1,(255,240,214,.8),0) for k in range(5)]; im=poe(im,A(s))
    return cv2.multiply(im,VIN,scale=1/255.)
_g=lambda a,b:np.broadcast_to((np.array(a)+(np.array(b)-np.array(a))*np.linspace(0,1,W)[:,None])[None],(H,W,3)).astype(np.uint8).copy(); MF_=_g((236,240,255),(176,186,214)); MA_=_g((255,255,255),(196,206,236))
def _placa():
    s,c=S(700,960); P=[(40,60),(340,34),(655,58),(672,480),(650,900),(350,926),(46,902),(28,480)]; forma(c,P,grad(0,0,700,900,(0,(228,164,112)),(1,(176,110,72))),14,.10,lambda c:(escrita(c,86,104,530,760,1.42,9),)); return A(s)
PLACA=_placa(); FUN=np.dstack([np.clip(np.exp(-(((np.arange(W)[None]-540)/620)**2+((np.arange(H)[:,None]-880)/900)**2))*v+b,0,255) for v,b in((120,40),(66,16),(40,10))]).astype(np.uint8)
def texto(t):
    im=FUN.copy(); u=sm(9.0,12.5,t); e=1.0+.10*u; l=PLACA; im=cola(im,np.dstack([l[...,:3]*0,(l[...,3]*.45).astype(np.uint8)]),560,935,e,-3+3*u); im=cola(im,l,540,905,e*(.8+.2*mola(t,9.0,11,8)),-3+3*u)
    if t>10.55: a=sm(10.55,10.9,t); y=905+(-190)*e; s,c=S(); c.set_operator(cairo.OPERATOR_OVER); ret(c,206,y-34,mix(20,668,a),74,14,(255,226,120,.38),0); im=poe(im,A(s))
    if t>9.9: im=cola(im,MP['sum'],540,300,mola(t,9.9,14,9))
    if t>11.0: im=cola(im,MP['frase'],540,1228,mola(t,11.0,14,9),-2)
    return im
def mosaico(t):
    q=math.floor(t*10)/10; dx=int(30+20*math.sin(t*.5)); im=MOS[:,dx:dx+W].copy(); s,c=S(); base=1232; hop=lambda a,p=1.:abs(math.sin(q*a))*10*p
    if t<16.7:   # o aluno convence o pai
        pux=6*math.sin(q*11); pessoa_m(c,770,base-hop(3),-1,1.36,400,False,True,(110,30)); pessoa_m(c,300+pux,base-hop(6,1.4),1,.98,330,True,False,(168,-96) if t>14.1 else (90,-70))
        if 13.5<t: e=mola(t,13.5,14,9)*(1 if t<14.5 else 1-sm(14.5,14.62,t)); c.save(); c.translate(300,610); c.scale(max(e,.001),max(e,.001)); elip(c,0,0,74,74,OUR,9); [risco(c,[(math.cos(a)*88,math.sin(a)*88),(math.cos(a)*(112+8*math.sin(q*20)),math.sin(a)*(112+8*math.sin(q*20)))],10,OUR) for a in np.arange(10)*.628]; forma(c,[(-10,-40),(12,-40),(6,14),(-4,14)],VRM,0,.05); elip(c,1,34,9,9,VRM,0); c.restore()
        if t>14.7: e=mola(t,14.7,14,9); c.save(); c.translate(330,640); c.scale(max(e,.001),max(e,.001)); forma(c,[(-190,-110),(0,-128),(190,-110),(204,30),(60,56),(30,110),(-6,60),(-196,36)],CON,10,.12); perfil_m(c,-96,-30,1,.62,False,True); risco(c,[(-14,-24),(34,-24)],11,VRM); risco(c,[(18,-42),(38,-24),(18,-6)],11,VRM); forma(c,[(60,28),(60,-30),(116,-76),(172,-30),(172,28)],BAR,7,.02); ret(c,100,-14,32,42,3,LI,0); c.restore()
    else:   # o banquete
        up=mola(t,17.7,12,8); man=t>19.6; [ret(c,560-k*0,base-70*up-(0 if k else 0),400,74,6,OUR,9) for k in(0,)] if up>.05 else None; by=base-70*up
        c.save(); c.translate(0,0); ret(c,650,by-190,210,196,8,(150,92,62),9); [ret(c,664+k*48,by-176,34,166,4,OUR if k%2 else VRM,5) for k in range(4)]; ret(c,830,by-430,40,440,8,(150,92,62),9)   # cadeira
        mt=(178,40,60) if man else None; forma(c,[(640,by-190),(800,by-214),(830,by-160),(670,by-110),(640,by),(560,by),(566,by-140)],mt or CON,8,.08); (saia(c,626,by-150,120,146,CON) if not man else [flor(c,a,by-b,14,OUR,(255,246,220)) for a,b in((610,40),(600,100),(660,150),(740,176))]); forma(c,[(676,by-410),(820,by-414),(836,by-180),(670,by-180)],mt or CON,8,.08); man and [flor(c,a,by-b,14,OUR,(255,246,220)) for a,b in((710,370),(790,340),(730,290),(800,240),(700,220))]
        cp=t>18.5; tubo(c,[(720,by-370),(610,by-330),(560,by-396 if cp else by-300)],36,CON,7); elip(c,560,by-396 if cp else by-300,24,24,CON,6); perfil_m(c,742,by-512+(6*math.sin(q*9) if t>18.8 else 0),-1,1.12,False,True)
        if cp: e=mola(t,18.5,15,9); c.save(); c.translate(548,by-440); c.scale(max(e,.001),max(e,.001)); forma(c,[(-46,-50),(46,-50),(30,10),(8,24),(8,44),(-8,44),(-8,24),(-30,10)],OUR,8,.05); elip(c,0,-50,46,12,(140,30,50),7); c.restore()
        if t>21.4: e=mola(t,21.4,18,8); x,y=538,by-392; tubo(c,[(x-22,y+8),(x-18,y+8)],13,OUR,5); c.save(); c.translate(x-24,y); c.scale(max(e,.001),max(e,.001)); c.rotate(q*2); [forma(c,[(math.cos(a+k*1.5708)*(96 if a==0 else 15),math.sin(a+k*1.5708)*(96 if a==0 else 15)) for k in range(4) for a in(0,.7854)],(255,246,190),6,.0)]; c.restore()
        pessoa_m(c,300,base-hop(5),1,1.12,370,False,True,(150,-40 if t>18.4 else 20)); pessoa_m(c,120,base-hop(7,1.3),1,.86,330,True,False,(150,-30))
        if 18.45<t<19.5: c.save(); c.translate(462,by-540); c.rotate(.9); forma(c,[(-34,-60),(34,-60),(52,10),(30,58),(-30,58),(-52,10)],(196,120,80),8,.12); c.restore(); risco(c,[(500,by-520),(536,by-486)],10,(140,30,50))
        if t>20.4: e=mola(t,20.4,14,9); c.save(); c.translate(462,base-330); c.scale(max(e,.001),max(e,.001)); ret(c,-64,-52,128,108,8,VRM,9); c.rectangle(-12,-50,24,104); cor(c,OUR); c.fill(); [elip(c,k*24,-66,24,16,OUR,7) for k in(-1,1)]; c.restore()
        lira(c,972,base-60,.72)
    im=poe(im,cv2.multiply(A(s),(1.,1.,1.,1.))); z=1.0+.05*sm(12.5,16.6,t) if t<16.7 else 1.0+.07*sm(16.7,22.1,t); im=cv2.warpAffine(im,cam(540 if t<16.7 else mix(540,600,sm(20.8,21.6,t)),900,z+(.16*sm(21.2,21.6,t) if t>21 else 0),0,0,-60),(W,H),borderMode=cv2.BORDER_REPLICATE)
    p=im[...,::-1].copy(); pp=(dict(x=560,y=1180,esc=.30) if t<16.7 else dict(x=930,y=1166-(20*sm(21.2,21.6,t)),esc=.34)); 
    try: pipo(p,**pp,t=t,boca='sorriso' if t>16.7 else 'reta',pula=abs(math.sin(t*7))*14 if t>16.7 else 0,ang=5*math.sin(t*7))
    except Exception: pipo(p,**pp,t=t)
    return p[...,::-1].copy()
def promessa(t):
    im=raios(t,(255,196,84),(255,222,130)); k=mola(t,22.12,11,7); f=camada(fiscal,830,1010+0,.92,t,0.,'o',1.,sm(22.9,23.3,t),-.6); im=poe(im,ilumina(f,MF_,(255,232,190),(-10,-3),10)); oy=mix(-760,0,sm(22.95,23.28,t))+ (10*math.exp(-(t-23.28)*9)*math.cos((t-23.28)*30) if t>23.28 else 0); im=poe(im,ilumina(camada(aluno,450,1110+300*(1-k),1.16,t,'feliz',(0,0),20,0,0,oy if t>22.95 else -1400,0.),MA_,(255,240,200),(11,-2),10)); im=poe(im,BANCO)
    if t>23.3: e=mola(t,23.3,14,8); s,c=S(); c.translate(230,700); c.scale(max(e,.001),max(e,.001)); c.rotate(-.2+.06*math.sin(t*6)); forma(c,[(math.cos(i*math.pi/5-1.571)*(110 if i%2==0 else 50),math.sin(i*math.pi/5-1.571)*(110 if i%2==0 else 50)) for i in range(10)],(255,250,232),11,.03); im=poe(im,A(s))
    return im
def _estat():
    s,c=S(900,900); q,q2=(206,140,94),(160,98,66); TR=lambda P,l:tubo(c,P,l,q,9)
    forma(c,[(560,326),(700,276),(830,356),(858,586),(780,712),(600,712),(520,586)],q,11,.17,lambda c:(cor(c,q2),c.rectangle(740,200,200,600),c.fill())); forma(c,[(560,320),(520,268),(560,240),(600,262),(610,310)],q,10,.12); risco(c,[(552,306),(606,300)],9,VRM); TR([(250,520),(200,610),(140,690)],54); TR([(280,530),(330,620),(330,710)],54); forma(c,[(120,676),(170,680),(172,716),(84,716)],q,9,.08); forma(c,[(306,694),(366,694),(370,724),(272,724)],q,9,.08); forma(c,[(196,330),(330,320),(360,540),(216,556)],q,11,.12,lambda c:(cor(c,CRE),c.rectangle(150,440,260,30),c.fill())); TR([(320,360),(430,350),(548,286)],44); TR([(300,380),(420,400),(556,300)],44); elip(c,246,214,104,112,q,11); [elip(c,x,y,30,30,(110,66,50),7) for x,y in((196,120),(246,104),(296,120))]; [(risco(c,[(x-24,206),(x,190),(x+24,206)],10)) for x in(196,268)]; risco(c,[(190,258),(230,280),(274,256)],10); escrita(c,610,400,170,220,1.0,5,(110,66,50)); return A(s)
EST=_estat()
def _ped():
    s,c=S(); ret(c,210,1172,660,60,8,(236,230,220),11); ret(c,250,1232,580,700,6,grad(250,0,830,0,(0,(222,214,204)),(1,(170,160,158))),11); ret(c,292,1268,496,196,12,OUR,10); f=ImageFont.truetype(FA,58); a=A(s)
    for txt,y,z in(('1º PUXA-SACO',1326,54),('DA HISTÓRIA',1400,54)): l=letra(txt,ImageFont.truetype(FA,z),INK); h,w=l.shape[:2]; a[y-h//2:y-h//2+h,540-w//2:540-w//2+w]=C28.poe_l(a[y-h//2:y-h//2+h,540-w//2:540-w//2+w],l)
    return a
PED=_ped()
def museu(t):
    im=FUN.copy(); s,c=S(); c.new_path(); [c.line_to(*p) for p in((430,-20),(650,-20),(980,1240),(100,1240))]; c.close_path(); c.set_source(grad(0,0,0,1240,(0,(255,240,200,.36)),(1,(255,226,170,.10)))); c.fill(); im=cv2.add(im,A(s)[...,:3]); im=poe(im,PED); k=mola(t,24.62,13,8); s,c=S(); elip(c,540,1176,250,16,(20,15,38,.45),0); im=poe(im,A(s)); im=cola(im,EST,540,912-560*(1-min(1,k)) ,.98*(1+.0*k),1.4*math.sin(t*9)*math.exp(-(t-24.9)*2) if t>24.9 else 0); z=1+.10*sm(24.6,28.,t); im=cv2.warpAffine(im,cam(540,mix(960,1010,sm(25.9,27,t)),z),(W,H),borderMode=cv2.BORDER_REPLICATE); p=im[...,::-1].copy(); 
    try: pipo(p,x=905,y=1500,esc=.36,t=t,boca='o',olhar='esq')
    except Exception: pipo(p,x=905,y=1500,esc=.36,t=t)
    return p[...,::-1].copy()
def quadro(t): return sala(t) if t<9.0 else texto(t) if t<12.45 else mosaico(t) if t<22.12 else promessa(t) if t<24.6 else museu(t) if t<28.04 else sala(t)
CH=set('atrasado bronca conversou levantou letra feia vara nove varadas suméria quatro mil ideia professor melhor lugar vinho tâmara roupa presente anel pior promessa puxa-saco chegou'.split())
def _legs():
    G=[]
    for k,v in TM.items():
        g=[]
        for w in v['palavras']:
            if g and (len(' '.join(x[0] for x in g))+len(w[0])+1>19 or len(g)>=4): G.append(g); g=[]
            g.append(w)
            if w[0][-1] in '.,:?!' : G.append(g); g=[]
        if g: G.append(g)
    L=[[g[0][1]-.04,g[-1][1]+g[-1][2]+.16,' '.join(x[0] for x in g).rstrip('.,:')] for g in G]
    for x,y in zip(L,L[1:]): x[1]=min(x[1],y[0])
    return L
LEG=_legs(); _pl={}
def placa_leg(s):
    if s not in _pl:
        f=mont(900,78); D=[letra(p,f,(255,206,66) if p.strip('.,:?!').lower() in CH else (255,255,255),9) for p in s.split()]; e=-14; w=sum(d.shape[1] for d in D)+e*(len(D)-1); a=np.zeros((D[0].shape[0],w,4),np.uint8); x=0
        for d in D: a[:,x:x+d.shape[1]]=C28.poe_l(a[:,x:x+d.shape[1]],d); x+=d.shape[1]+e
        _pl[s]=a
    return _pl[s]
def _frase(L,z):
    f=mont(800,z); h=424; s,c=S(1080,h+8); cor(c,INK); c.rectangle(0,0,1080,h+8); c.fill(); cor(c,(255,255,255)); c.rectangle(0,0,1080,h); c.fill(); a=A(s); lh=int(z*1.25); top=138+(h-138-lh*len(L))//2
    for k,l in enumerate(L): q=letra(l,f,INK); hh,w=q.shape[:2]; y=top+k*lh+(lh-hh)//2; a[y:y+hh,540-w//2:540-w//2+w]=C28.poe_l(a[y:y+hh,540-w//2:540-w//2+w],q)
    return a
FRASE=dict(A=_frase(['POV: você chegou atrasado','na escola há 4 mil anos'],66),B=_frase(['A escola de 4 mil anos'],74))
def pronto(t,v='A'):
    im=np.ascontiguousarray(quadro(t))
    for a,b,s in LEG:
        if a<=t<b: l=placa_leg(s); im=cola(im,l,512,1486 if not 24.6<t<28.04 else 1560,min(1.,900/l.shape[1])*(1+.14*math.exp(-(t-a)*14))); break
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
