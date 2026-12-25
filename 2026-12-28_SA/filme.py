# linha do tempo. python3 filme.py folha saida.jpg t t t | corpo saida.mkv versao(A|B|-) q0 q1
from cenas import *
import json,subprocess
B='/tmp/r28'; TM=json.load(open(B+'/timing.json')); FIM=36.95; N=round(FIM*30); T0=7.42
def boca_por_som(k):
    y=np.load(f'{B}/l_{k}.npy'); r=np.array([np.sqrt((y[i:i+1600]**2).mean()) for i in range(0,len(y),1600)]); return r/r.max()
BV,BN=boca_por_som('vo1'),boca_por_som('ne')
def fala(k,v,t): i=int((t-TM[k]['ini'])*30); return 'serra' if not 0<=i<len(v) else 'grita' if v[i]>.30 else 'meia'
CONG,VOLTA=3.5,32.76   # o tempo para / volta
def arma_(a): return .12+.88*mola(a,1.95,13,6) if a<3.02 else mix(1.,-1.35,sm(3.02,3.14,a))
def chin_pos(a):   # voo do chinelo: x,y,escala,angulo
    u=(a-3.07)/(CONG-3.07); return 985-410*u,(600+40*u-120*math.sin(min(1,max(0,u))*math.pi)) if u<=1 else 640+60*(u-1),.98+.20*min(u,1),40-125*u
def susto(t,L): return tuple(sum(a*math.exp(-(t-g)*9)*math.sin((t-g)*w+f)*(t>=g) for g,a in L) for w,f in((61,1.),(53,0.)))
def cena1(t):
    a=t if t<CONG else CONG if t<VOLTA else CONG+(t-VOLTA); par=CONG<=t<VOLTA; fora=t>30; ar=arma_(a); tre=3.4*math.sin(a*70) if 2.2<a<3.02 else 0; solto=a>=3.07; bv=fala('vo1',BV,a) if a<1.75 else 'serra'
    ol=(.85,-.12) if a<2.5 else (.8,-.62) if not solto else (.55,-.75); ca=36+13*sm(1.70,1.86,a)-9*sm(2.0,2.12,a)+17*sm(2.52,2.64,a)
    f=camada(neto,340,1150,1.06,a,olhar=ol,pr=15 if a<1.95 else 11,copo_ang=ca,nivel=.72 if not fora else .10,suor=1. if a>.3 else 0.,encolhe=sm(3.05,3.2,a))
    p=camada(vo,770,905,.98,a,boca=bv,arma=ar,treme=tre,chin=not solto); q=camada(lentes,770,905+math.sin(a*2.1)*1.5,.98,-142,52,45,1.)
    s,c=S(); gota=[(1.25,),(2.75,)]
    for (g,) in gota:
        d=a-g
        if 0<=d<.42: y=1262+1450*d*d; forma(c,[(236,y-22),(248,y),(236,y+13),(224,y)],(255,204,96),7)
    if solto:
        x,y,e,an=chin_pos(a)
        for k in range(5): v=(k-2)*34; risco(c,[(x+120+30*abs(k-2),y+v-26),(x+300+60*(k%2),y+v*1.25-52)],11 if k%2 else 7,(255,255,255,.85))
        chinelo(c,x,y,e,an)
        if fora and par: C_=[(x+26,y-104),(x-90,y-96),(330,560),(150,640),(104,800),(150,960),(296,1018)]; risco(c,C_,21,INK); risco(c,C_,12,(255,255,255)); c.set_dash([26,30]); c.set_line_cap(cairo.LINE_CAP_BUTT); risco(c,C_,12,(238,58,66)); c.set_dash([])
    ex=A(s); u=sm(CONG,7.4,t) if t<20 else 1+.1*sm(31.6,33,t); cz=.80*sm(CONG,CONG+.07,t)*(1-sm(VOLTA,VOLTA+.05,t)); im=cozinha(a,f,p,(520,930,1+.085*u+.03*mola(t,2.0,9,6)*(t<CONG),.9*math.sin(a*1.3)*(not par)),44*u,ex,cz,lente=q,treme=susto(t,((0,26),(3.05,9))))
    # pipo: congelada de medo; com o tempo parado, e a unica que anda
    x0,y0,_,_=chin_pos(CONG); pk=dict(x=812,y=1650,esc=.30,t=t,boca='o',olhar='esq',dx=3*math.sin(t*50) if t<CONG else 0)
    if CONG<=t<20:
        if t<4.5: pk.update(boca='reta',olhar='camera' if t>3.95 else 'esq',pula=0)
        elif t<6.05: k=(t-4.5)/1.55; pk.update(x=812-240*k,y=1650-10*k,pula=abs(math.sin(k*math.pi*4))*46,ang=6*math.sin(k*math.pi*8),olhar='esq',boca='reta')
        elif t<6.32: pk.update(x=572,y=1640,amassa=.8*sm(6.05,6.28,t),olhar='cima' if 0 else 'camera',boca='reta')
        elif t<6.86: k=(t-6.32)/.54; pk.update(x=mix(572,x0+48,k),y=mix(1640,y0-34,k)-170*math.sin(k*math.pi),esc=.30-.04*k,ang=360*k,boca='sorriso')
        else: pk.update(x=x0+48+6*u,y=y0-34,esc=.26,amassa=.5*math.exp(-(t-6.86)*9)*math.cos((t-6.86)*20),boca='sorriso',olhar='camera')
    if fora:
        x,y,_,_=chin_pos(a); pk=dict(x=x+52,y=y-34,esc=.26,t=t,boca='o',olhar='esq',ang=-20*(t>VOLTA),dx=2*math.sin(t*30))
    p_=im[...,::-1].copy()
    try: pipo(p_,**pk)
    except Exception: pk.update(boca='reta',olhar='camera'); pipo(p_,**pk)
    im=p_[...,::-1].copy()
    if CONG+.04<t<7.4 or (fora and par):
        if int((t-CONG)*2.4)%2==0: [cv2.rectangle(im,(x-e,462-e),(x+24+e,542+e),q,-1) for e,q in((6,INK[::-1]),(0,(255,255,255))) for x in(258,300)]
    if CONG<=t<CONG+.10: im=cv2.addWeighted(im,.55,np.full_like(im,255),.45,0)
    return im
def _pa():
    s,c=S(); [forma(c,[(430+math.cos(q*math.pi/13)*(r if q%2 else r*.66)*k,760+math.sin(q*math.pi/13)*(r if q%2 else r*.66)*k*1.08) for q in range(26)],q_,b,.02) for r,k,q_,b in((520,1.,(238,58,66),14),(520,.80,(255,208,64),0),(520,.58,(255,250,232),0))]; a=A(s); l=letra('PÁ!',mont(900,250),(238,58,66),20); return cola_l(a,l,430,760,-10)
def cola_l(a,l,x,y,g): h,w=l.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),-g,1); M[0,2]+=x-w/2; M[1,2]+=y-h/2; return poe_l(a,cv2.warpAffine(l,M,(W,H)))
PA=_pa(); DIA=etiqueta('No dia seguinte...',INK,(255,226,120),54); BATE,LUZT=33.06,34.66
def cena4(t):
    ac=t>=LUZT; b='grita' if fala('ne',BN,t)=='grita' else 'serra' if t<TM['ne']['ini']-.02 or t>TM['ne']['ini']+TM['ne']['dur'] else 'serra'; g=sm(33.7,34.3,t); cg=38+16*g-(12*sm(LUZT,LUZT+.08,t)); f=camada(vo,345,1120,1.2,t,pose='copo',brilho=0.,olhar=(.85,-.12) if ac else (0,0),boca='copo',copo_ang=cg,nivel=.74-.2*g)
    p=q=None
    if ac: p=camada(neto,748,950,.88,t,pose='chinelo',fantasia=True,boca=b,arma=.12+.5*mola(t,35.1,12,6),treme=2.6*math.sin(t*66) if t>35.2 else 0); q=camada(lentes,748,950,.88,-226,68,60,1.)
    im=cozinha(t,f,p,(520,930,1.02+.03*sm(33.4,36.9,t)+.03*mola(t,LUZT,12,7)*(t>LUZT),.5*math.sin(t*1.3)),0,None,0,lente=q,corredor=1. if ac else 0.,treme=susto(t,((LUZT,14),(35.24,6))))
    p_=im[...,::-1].copy(); pk=dict(x=812,y=1650,esc=.30,t=t,boca='sorriso' if not ac else 'o',olhar='camera' if not ac else 'esq',amassa=.12+.1*math.sin(t*5)); 
    try: pipo(p_,**pk)
    except Exception: pk.update(boca='reta',olhar='camera'); pipo(p_,**pk)
    im=p_[...,::-1].copy()
    if t<34.62: im=cola(im,DIA,540,300,mola(t,33.42,15,9)*(1-sm(34.5,34.62,t)),-3)
    return im
COZ=None
def quadro(t):
    global COZ
    if t<7.4: return cena1(t)
    if t<14.98: return delegacia(t)
    if t<28.95:
        im=cordel(t); u=1-sm(14.98,15.35,t); return cv2.convertScaleAbs(im,alpha=1-u) if u>0 else im
    if t<31.65:
        if COZ is None: k=cena1(31.65); q=np.zeros((1920,1324,3),np.uint8); q[:,122:122+1080]=k; q[:,:122]=k[:,:1]; q[:,1202:]=k[:,-1:]; COZ=np.dstack([cv2.resize(q,(800,1160),interpolation=cv2.INTER_AREA),np.full((1160,800),255,np.uint8)])
        return mergulho(t,COZ)
    if t<33.4:
        im=cena1(t)
        if t>=BATE: im=cola(cv2.convertScaleAbs(im,alpha=.8),PA,540+(540-430)*0,960,1.5-.5*mola(t,BATE,20,9),3*math.sin(t*60)*math.exp(-(t-BATE)*8))
        return im
    return cena4(t)
# ---------- legenda e frase
CH=set('chinelo chegue mal tolera leite culpado manga inventou medo colônia caro sobrava senhores matava escravizados ninguém documento prove origem boato'.split())
def _legs():
    G=[]
    for k,v in TM.items():
        g=[]
        for w in v['palavras']:
            if g and (len(' '.join(x[0] for x in g))+len(w[0])+1>19 or len(g)>=4): G.append(g); g=[]
            g.append(w)
            if w[0][-1] in '.,:?!': G.append(g); g=[]
        if g: G.append(g)
    L=[[g[0][1]-.04,g[-1][1]+g[-1][2]+.16,' '.join(x[0] for x in g).strip('.,:')] for g in G]
    for x,y in zip(L,L[1:]): x[1]=min(x[1],y[0])
    return L
LEG=_legs(); _pl={}
def placa_leg(s):
    if s not in _pl:
        f=mont(900,74); ps=s.split(); D=[letra(p,f,(255,206,66) if p.strip('.,:?!').lower() in CH else (255,255,255),9) for p in ps]; e=-14; w=sum(d.shape[1] for d in D)+e*(len(D)-1); a=np.zeros((D[0].shape[0],w,4),np.uint8); x=0
        for d in D: a[:,x:x+d.shape[1]]=poe_l(a[:,x:x+d.shape[1]],d); x+=d.shape[1]+e
        _pl[s]=a
    return _pl[s]
def _frase(L,z):   # faixa branca de meme: medida contra a base publica (docs/diretor/modelo_receita/PADRAO.md)
    f=mont(800,z); h=424; s,c=S(1080,h+8); cor(c,INK); c.rectangle(0,0,1080,h+8); c.fill(); cor(c,(255,255,255)); c.rectangle(0,0,1080,h); c.fill(); a=A(s); lh=int(z*1.25); top=138+(h-138-lh*len(L))//2
    for k,l in enumerate(L): q=letra(l,f,INK); hh,w=q.shape[:2]; y=top+k*lh+(lh-hh)//2; a[y:y+hh,540-w//2:540-w//2+w]=poe_l(a[y:y+hh,540-w//2:540-w//2+w],q)
    return a
FRASE=dict(A=_frase(['Quando sua vó te pega','tomando leite com manga'],70),B=_frase(['Manga com leite'],84))
def pronto(t,v='A'):
    im=np.ascontiguousarray(quadro(t))
    for a,b,s in LEG:
        if a<=t<b: l=placa_leg(s); im=cola(im,l,510,1392,min(1.,900/l.shape[1])*(1+.12*math.exp(-(t-a)*14))); break
    if v in FRASE and t<7.4: l=FRASE[v]; im[:l.shape[0]]=poe(im[:l.shape[0]],l)
    return im
if __name__=='__main__':
    m,o=sys.argv[1:3]
    if m=='folha':
        import time; ts=[float(x) for x in sys.argv[3:]]; t0=time.time(); F=[cv2.resize(pronto(t),(304,540),interpolation=cv2.INTER_AREA) for t in ts]; print(round((time.time()-t0)/len(ts),3),'s/quadro'); n=6; F+=[F[0]*0]*(-len(F)%n); cv2.imwrite(o,np.vstack([np.hstack(F[i:i+n]) for i in range(0,len(F),n)]),[1,84])
    else:
        v,a,b=sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE)
        for i in range(a,min(b,N)): p.stdin.write(pronto(i/30,v).tobytes())
        p.stdin.close(); assert p.wait()==0; print('OK',o)
