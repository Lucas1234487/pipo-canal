# Os 3 trechos novos, animados. python3 anim/cenas.py folha <cena> [passo_s] | render <cena>  (retoma em blocos de 150 quadros)
import os,sys,math,subprocess
import numpy as np, cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import planos as P
from planos import R,ARC,OURO,COR,VERDE,VERM,TINTA,PAPEL,N,Image,ImageDraw
W,H,FPS=1920,1080,30; AZUL=(38,66,120); LILAS=(204,184,255); BR=(255,255,255); mem=R.mem
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); ease=lambda x:(lambda u:u*u*(3-2*u))(cl(x)); sai=lambda x:1-(1-cl(x))**3
def quica(x): x=cl(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2   # chega passando um pouco do ponto
mola=lambda t,t0,f=.10:1+f*math.exp(-(t-t0)*7)*math.cos((t-t0)*16) if t>=t0 else 1.
lerp=lambda a,b,u:a+(b-a)*u
# ---- recortes com a sombra embutida, colados so na area que ocupam
def prep(s,dx=8,dy=13,b=16,f=.55):
    p=int(b*2.6+max(dx,dy)); h,w=s.shape[:2]; o=np.zeros((h+2*p,w+2*p,4),np.float32); m=np.zeros((h+2*p,w+2*p),np.float32); m[p+dy:p+dy+h,p+dx:p+dx+w]=s[...,3]/255.
    m=cv2.GaussianBlur(m,(0,0),b)*f if f else m*0; a=np.zeros_like(m); a[p:p+h,p:p+w]=s[...,3]/255.; c=np.zeros(m.shape+(3,),np.float32); c[p:p+h,p:p+w]=s[...,:3]
    o[...,:3]=c*a[...,None]; o[...,3]=(a+m*(1-a))*255; return np.clip(o,0,255).astype(np.uint8)
def cola(f,s,cx,cy,rot=0.,ex=1.,ey=None,al=1.):
    ey=ex if ey is None else ey
    if al<=0 or abs(ex)<.01 or abs(ey)<.01: return
    h,w=s.shape[:2]; r=math.radians(rot); c,q=math.cos(r),math.sin(r); A=np.array([[c*ex,q*ey],[-q*ex,c*ey]]); hw=abs(A[0,0])*w/2+abs(A[0,1])*w*0+abs(A[0,1])*h/2; hh=abs(A[1,0])*w/2+abs(A[1,1])*h/2
    x0,y0=max(0,int(cx-hw)-1),max(0,int(cy-hh)-1); x1,y1=min(W,int(cx+hw)+2),min(H,int(cy+hh)+2)
    if x1<=x0 or y1<=y0: return
    M=np.zeros((2,3),np.float64); M[:,:2]=A; M[:,2]=np.array([cx-x0,cy-y0])-A@np.array([w/2,h/2])
    k=cv2.warpAffine(s,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if min(abs(ex),abs(ey))<.5 else cv2.INTER_LINEAR); a=k[...,3:].astype(np.float32)*(al/255); z=f[y0:y1,x0:x1]
    f[y0:y1,x0:x1]=np.clip(z*(1-a)+k[...,:3]*al,0,255).astype(np.uint8)
def T(t,sz,w=900,l=112,cor=COR):
    def fz():
        ft=ARC(sz,w,l); b=ft.getbbox(t); im=Image.new('RGBA',(b[2]-b[0]+8,b[3]-b[1]+8),tuple(cor)+(0,)); ImageDraw.Draw(im).text((4-b[0],4-b[1]),t,font=ft,fill=tuple(cor)+(255,)); return prep(np.asarray(im),0,3,max(5,sz*.10),.85)
    return mem(('T',t,sz,w,l,cor),fz)
def tx(f,t,x,y,sz,cor=COR,al=1.,e=1.,w=900,l=112,anc='m'):
    s=T(t,sz,w,l,cor); 
    if anc=='l': x+=(s.shape[1]/2-(int(max(5,sz*.10)*2.6+3)+4))*e
    cola(f,s,x,y,0,e,None,al)
def pop(f,t,x,y,sz,cor,tt,t0,**k):
    if tt>=t0: u=(tt-t0)/.28; tx(f,t,x,y,sz,cor,cl(u*2.5),quica(u) if u<1 else 1,**k)
# ---- fundos
def grande(p,lt=.9,sat=.95,modo=None,b=0,w=W,h=H,z=1.,fx=.5,fy=.5,folga=1.14):
    def fz():
        a=P.abre(p,int(w*folga),int(h*folga),z,fx,fy); a=cv2.GaussianBlur(a,(0,0),b) if b else a
        if modo: return P.noite(a,modo)
        g=cv2.cvtColor(cv2.cvtColor(a,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); return cv2.LUT(cv2.addWeighted(a,sat,g,1-sat,0),R.lut(lt))
    return mem(('G',p,lt,sat,modo,b,w,h,z,fx,fy),fz)
def cam(a,z,fx=.5,fy=.5,w=W,h=H):   # z=1: folga inteira; ate 1.14 sem ampliar
    H0,W0=a.shape[:2]; s=max(w/W0,h/H0)*z; x0=(W0-w/s)*fx; y0=(H0-h/s)*fy
    return cv2.warpAffine(a,np.float32([[s,0,-x0*s],[0,s,-y0*s]]),(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def vin(f): return cv2.multiply(f,mem('vin',lambda:np.dstack([(R.VIG*255).astype(np.uint8)]*3)),scale=1/255)
def escd(nome,fn): return mem(('esc',nome),lambda:np.dstack([(np.clip(fn(),0,1)*255).astype(np.uint8)]*3))
def zoomtudo(f,z,x=.5,y=.5):
    return f if z<=1.0005 else cv2.warpAffine(f,np.float32([[z,0,-W*x*(z-1)],[0,z,-H*y*(z-1)]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def vid(k,ss,t,z=1.,g=.97,sat=.9):
    j=int(round(t*FPS)); key=('V',k,ss); d=mem(key,dict)
    if 'p' not in d or d['j']>j:
        if 'p' in d: d['p'].kill()
        d['p']=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',str(ss),'-i',f'{R.S}/{k}.mp4','-an','-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); d['j']=-1; d['u']=None
    while d['j']<j:
        b=d['p'].stdout.read(W*H*3); d['j']+=1
        if len(b)==W*H*3: d['u']=np.frombuffer(b,np.uint8).reshape(H,W,3)
    return zoomtudo(R.trata(d['u'],mem(('lut',g),lambda:R.lut(g)),sat,mem('masc',lambda:R.mascara({}))),z)
def bandeira(f,n,x,y,w,t,al=1.,e=1.):
    h=int(w*(.7 if n=='Brazil' else .5)); j=int(t*FPS)%25; cola(f,mem(('B',n,w,j),lambda:prep(P.bandeira(n,w,h,j/25*2*math.pi),5,9,10,.5)),x,y,0,e,None,al)
def baixo(f,t,t0,t1,a,b=None):   # tarja do longo
    r=R.rampa(t,t0,t1)
    if r>0: R.cola(f,mem(('tj',a,b),lambda:R.tela_im(a,b)),r)
def FO(ano,mes,ini,dias,cor,marca=None,b=22): return mem(('FO',ano,mes),lambda:prep(P.folha(ano,mes,ini,dias,cor,marca),14,22,b,.5))
def FC(ano,mes,ini,dias,cor,marca=None): return mem(('FC',ano,mes),lambda:prep(P.curva(P.folha(ano,mes,ini,dias,cor,marca)),16,28,24,.5))
def arg(f,cx,y,w):
    def fz():
        im=Image.new('RGBA',(w+20,70),(0,0,0,0)); d=ImageDraw.Draw(im)
        for k in range(15):
            x=10+34+k*(w-68)/14; d.ellipse((x-9,40,x+9,58),fill=(26,22,24,255)); d.rounded_rectangle((x-6,2,x+6,52),6,fill=(196,190,180,255)); d.line((x-2,6,x-2,46),fill=(255,252,244,255),width=3)
        return prep(np.asarray(im),2,4,5,.5)
    cola(f,mem(('arg',w),fz),cx,y)
F1,F2,F3,F4=[N+'/f/'+x+'.jpg' for x in('2062954','4117569','4117558','213151')]; F5=N+'/f/213149.jpg'
# ==== ETIOPIA
def e_abre(t,d):
    f=cam(grande(F1,.92,.95,z=1.25,fx=1.,fy=.86),1+.018*t,.35,.5); f=cv2.multiply(vin(f),escd('ab',lambda:1.0-.45*np.clip((R.xx-.48)/.3,0,1)-.35*np.clip((.36-R.yy)/.3,0,1)),scale=1/255)
    bandeira(f,'Ethiopia',290,158,400,t); tx(f,'ETIÓPIA',86,338,118,al=cl(t*5+.3),anc='l')
    cola(f,FO('2019','TAHSAS',4,30,VERDE,21),1310,500,-1); arg(f,1310,74,700)
    u=sai((t+.10)/1.0); v=max(0,t-.75); q=.5*v*v*260   # solta ja no quadro 0, para ao lado e cai
    x=lerp(1310,1735,u)+18*math.sin(t*3); y=lerp(500,650,u)+40*math.sin(min(1,u)*math.pi)*-1+q; cola(f,FC('2026','DEZEMBRO',2,31,AZUL,30),x,y,lerp(-1,-15,u)-10*v,lerp(1.,.5,u)); return f
def _af():
    lo,la,pg=22,2,34; w,h=5000,2700; D=R.mem('dia',lambda:cv2.imread(R.B+'/tx/dia.jpg')[:,:,::-1].copy()); th,tw=D.shape[:2]; sc=pg*360/tw
    f=cv2.warpAffine(D,np.float32([[sc,0,w/2-(lo+180)/360*tw*sc],[0,sc,h/2-(90-la)/180*th*sc]]),(w,h),flags=cv2.INTER_CUBIC).astype(np.float32); mar=np.full((h,w),255,np.uint8); cost=np.zeros((h,w),np.uint8); et=np.zeros((h,w),np.uint8); bd=np.zeros((h,w),np.uint8)
    for nm,p in P.aneis():
        q=np.stack([w/2+(p[:,0]-lo)*pg,h/2-(p[:,1]-la)*pg],1)
        if q[:,0].max()<0 or q[:,0].min()>w or q[:,1].max()<0 or q[:,1].min()>h: continue
        k=[np.int32(q*8)]; cv2.fillPoly(mar,k,0,cv2.LINE_AA,3); cv2.polylines(cost,k,True,255,2,cv2.LINE_AA,3)
        if nm=='Ethiopia': cv2.fillPoly(et,k,255,cv2.LINE_AA,3); cv2.polylines(bd,k,True,255,9,cv2.LINE_AA,3)
    m=mar[...,None]/255.; g=(f*np.array([.35,.75,1.05])+np.array([10,30,62]))*m+np.clip(f*1.05+np.array([26,24,10]),0,255)*(1-m); g+=cost[...,None]*.28; return np.clip(g,0,255).astype(np.uint8),et,bd
def e_mapa(t,d):
    A,et,bd=mem('af',_af); u=ease(t/(d*.92)); z=lerp(math.log(1080/2560),math.log(1.12),u); s=math.exp(z); ex,ey=2500+(40-22)*34,1350-(9-2)*34; k=(1/s-1/1.12)/(2560/1080-1/1.12); cx=lerp(ex,2500,k); cy=lerp(ey+30,1330,k)
    M=np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]]); fl=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR
    a=mem('afm',lambda:[cv2.resize(x,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) for x in(A,et,bd)]) if s<.62 else (A,et,bd)
    if s<.62: M=np.float32([[2*s,0,M[0,2]],[0,2*s,M[1,2]]])
    f,e,b=[cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE) for x in a]; e3=e[...,None]/255.; b3=b[...,None]/255.; q=cl(t/.35)
    g=f*(1-.38*q*(1-e3)); g=g*(1-.30*q*e3)+np.array([250,190,50])*.42*q*e3; f=np.clip(g*(1-b3*q)+np.array([255,226,120])*b3*q,0,255).astype(np.uint8)
    pop(f,'ETIÓPIA',W/2,860,150,COR,t,.45); return f
def e_onibus(t,d): f=vid('v152307',12.5,t,1+.02*t); baixo(f,t,.1,d+1,'Adis Abeba','capital da Etiópia'); return f
def e_cafe(t,d): f=vid('v150827',1,t,1.02+.03*t); return f
def e_padre(t,d): return vin(cam(grande(F3,.95,.95,fy=.15),1.0+.045*t,.45,.35))
def muro(t): return vin(cam(grande(F2,.68,.8,b=7,z=2.4,fx=.62,fy=.02),1+.006*t))
def anofolha(a,cor,mes):
    def fz():
        im=P.papel(560,440); q=ImageDraw.Draw(im); q.rectangle((0,0,560,110),fill=cor+(255,)); P.txt(q,(280,60),mes,ARC(56,850,112),(250,246,236)); P.txt(q,(280,275),str(a),P.cabe(str(a),480,900,116,214),TINTA); return prep(np.asarray(im),12,20,22,.5)
    return mem(('AF',a,mes),fz)
def e_anos(t,d):   # sete folhas caem: 2026 vira 2019. fala em 10.5; "sete ou oito" em 13.35
    f=muro(t); u=quica(t/.45); cola(f,anofolha(2026,AZUL,'NOSSO'),lerp(-400,500,u),470,-1.5+.5*math.sin(t*1.3)); a=t-1.30; k=int(cl(a/.24,0,7)); x=lerp(2320,1420,quica((t-.15)/.45)) if t>.15 else 2400
    r=1.5+.5*math.sin(t*1.1); cola(f,anofolha(2026-k,VERDE,'ETÍOPE'),x,470,r)
    for j in range(7):
        q=a-j*.24
        if 0<q<1.1: cola(f,anofolha(2026-j,VERDE,'ETÍOPE'),x+(-1)**j*260*q,470-120*q+1250*q*q,r+(-1)**j*70*q,1-.12*q)
    pop(f,'7 ou 8 anos a menos',W/2,840,104,OURO,t,3.35); tx(f,'2026',500,490,1,al=0); return f
M12='JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ'.split(); D12=[31,28,31,30,31,30,31,31,30,31,30,31]
def fmes(top,num,cor,w=164,h=214,tn=100): return mem(('fm',top,num),lambda:prep(P.folhinha(top,num,cor,w,h,tn),6,10,10,.55))
def cai(f,s,x,y,rot,t,t0,e=1.):   # folha de papel cai no lugar
    u=(t-t0)/.34
    if u<0: return
    if u<1: k=ease(u); cola(f,s,x+(1-k)*60*math.sin(x),y-(1-k)*420,rot+(1-k)*28*math.cos(x*3),e*(1+.25*(1-k)),e*(1+.25*(1-k))*(1-.35*math.sin(u*3)*(1-k)),cl(u*4))
    else: cola(f,s,x,y+7*math.exp(-(t-t0-.34)*14),rot,e)
def e_meses(t,d):   # t absoluto = t+15.17
    A=t+15.17; f=muro(A); pop(f,'NOSSO',437,118,84,COR,A,15.35)
    for k in range(12):
        n=D12[k]; h={28:166,30:194,31:214}[n]; x,y=158+k%4*186,310+k//4*238-107+h/2; e=mola(A,17.68+.03*k,.13) if n==31 else mola(A,18.52,.30) if n==28 else mola(A,19.17+.02*k,.13); cai(f,fmes(M12[k],str(n),AZUL,h=h),x,y,[-2,1.4,-1,2.2][(k*5)%4],A,15.75+k*.13,e)
    if A>19.95: pop(f,'ETÍOPE',1228,118,84,COR,A,20.05)
    for k in range(12): cai(f,fmes('MÊS %d'%(k+1),'30',VERDE,h=204),955+k%4*182,307+k//4*238,0,A,20.5+k*.13,mola(A,22.6+.03*k,.12))
    if 23.9<A<26.5:
        a=cl((A-23.9)/.3)*(1-cl((A-26.3)/.2)); m=mem('vaga',lambda:_vaga()); cola(f,m,1757,520,4,1+.03*math.sin(A*7),None,a*.9)
    cai(f,fmes('MÊS 13','5',(214,150,20),w=196,h=190,tn=128),1757,520,4,A,26.1,1.15*mola(A,27.85,.18)); pop(f,'às vezes, 6',1757,690,46,OURO,A,29.3,w=850,l=106)
    if A>29.95: tx(f,'às vezes, 6',1757,690,46,OURO,e=mola(A,29.95,.2),w=850,l=106)
    z=1+.012*ease((A-15.2)/8)+.016*ease((A-23.9)/2.2)-.012*ease((A-28.8)/1.8); return zoomtudo(f,z,.5,.47)
def _vaga():
    im=Image.new('RGBA',(230,222),(0,0,0,0)); d=ImageDraw.Draw(im)
    for q in range(0,226,30): [d.line(l,fill=OURO+(255,),width=5) for l in((q,3,min(229,q+17),3),(q,218,min(229,q+17),218),(3,q,3,min(221,q+17)),(226,q,226,min(221,q+17)))]
    return prep(np.asarray(im),0,0,6,.5)
def e_soma(t,d):   # abs = t+30.83
    A=t+30.83; f=muro(A)
    for lado,(x,nm,c,ct,ps) in enumerate([(500,'NOSSO',AZUL,'31 + 28 + 31 + 30…',[(M12[k],str(D12[k]),AZUL) for k in range(12)]),(1420,'ETÍOPE',VERDE,'12 × 30 + 5',[('MÊS %d'%(k+1),'30',VERDE) for k in range(12)]+[('MÊS 13','5',(214,150,20))])]):
        for k,(a,b,cc) in enumerate(ps):
            u=ease((A-30.83-k*.045)/.6); o=(k-len(ps)/2)*1.0; ang=(k*47%13-6)*1.3; x0,y0=(158+k%4*186 if not lado else 955+k%4*182) if k<12 else 1757,310+k//4*238 if k<12 else 520; cola(f,fmes(a,b,cc),lerp(x0,x+o*9,u),lerp(y0,330-abs(o)*1.5,u),ang*u,lerp(1,1.12,u))
        n=int(round(365*ease((A-32.55)/1.45))); e=mola(A,34.0,.12)
        if A>32.3: tx(f,str(n),x,650,250,COR,cl((A-32.3)*5),e)
        pop(f,ct,x,845,62,OURO,A,32.1+.3*lado,w=800,l=106); tx(f,nm,x,120,84,COR,cl((A-31)*4))
    if A>34.3: tx(f,'=',W/2,650,210,OURO,cl((A-34.3)*6),mola(A,34.35,.3))
    if 34.3<A: tx(f,'dias',500,765,1,al=0)
    return zoomtudo(f,1+.012*t)
# ---- globo
def ceu():
    f=np.zeros((H,W,3),np.uint8); f[:]=(5,8,18); q=np.random.default_rng(8)
    for _ in range(420): x,y,b=int(q.uniform(0,W)),int(q.uniform(0,H)),q.random(); cv2.circle(f,(x,y),1 if b<.85 else 2,tuple(int(v*(.25+.6*b)) for v in(215,228,255)),-1,cv2.LINE_AA)
    return f
def globo(f,lon,lat,r,cx,cy,faixas=0.,linha=0.,luz=(-.45,.35,.82),ontem=1.):
    D=mem('dia4',lambda:np.concatenate([(lambda a:np.concatenate([a,a[:,:8]],1))(cv2.resize(R.mem('dia',lambda:cv2.imread(R.B+'/tx/dia.jpg')[:,:,::-1].copy()),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))],0)); th,tw=D.shape[0],D.shape[1]-8
    ri=int(r)+3; x0,x1,y0,y1=max(0,int(cx)-ri),min(W,int(cx)+ri),max(0,int(cy)-ri),min(H,int(cy)+ri); X,Y=np.meshgrid((np.arange(x0,x1,dtype=np.float32)-cx)/r,(cy-np.arange(y0,y1,dtype=np.float32))/r); q=X*X+Y*Y; Z=np.sqrt(np.clip(1-q,0,1)); b=math.radians(lat)
    la=np.arcsin(np.clip(Y*math.cos(b)+Z*math.sin(b),-1,1)); lo=np.arctan2(X,Z*math.cos(b)-Y*math.sin(b)); LO=(np.degrees(lo)+lon+540)%360-180; LA=np.degrees(la)
    g=cv2.remap(D,((LO+180)/360*tw).astype(np.float32),((90-LA)/180*th).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*1.25+np.array([8,16,34],np.float32)
    L=np.clip(X*luz[0]+Y*luz[1]+Z*luz[2],0,1); g*=(.30+.85*L)[...,None]
    if faixas>0:   # 7h as 8h de Brasilia: so UTC+14 ja virou; so UTC-11 ainda nao
        def reg(a,b_,c,e): lx=LO%360; k=1.2; return np.clip((lx-a)*k,0,1)*np.clip((b_-lx)*k,0,1)*np.clip((LA-c)*k,0,1)*np.clip((e-LA)*k,0,1)
        am=reg(199.6,210,-11.4,5)[...,None]*faixas; on=reg(188.6,193.5,-21,-9)[...,None]*faixas*ontem; g=g*(1-.72*am)+np.array([255,190,50],np.float32)*.85*am; g=g*(1-.78*on)+np.array([186,150,255],np.float32)*.95*on
    m=np.clip((1-np.sqrt(q))*r+.5,0,1)[...,None]; hal=mem(('halo',int(r)),lambda:None); z=f[y0:y1,x0:x1]; f[y0:y1,x0:x1]=np.clip(z*(1-m)+g*m+np.array([60,120,220],np.float32)*(np.clip(1-Z*2.2,0,1)[...,None]*m*.5),0,255).astype(np.uint8)
    def pj(lo_,la_):
        a,c=np.radians(np.asarray(lo_,float)-lon),np.radians(np.asarray(la_,float)); return cx+r*np.cos(c)*np.sin(a),cy-r*(np.sin(c)*math.cos(b)-np.cos(c)*np.cos(a)*math.sin(b)),np.sin(c)*math.sin(b)+np.cos(c)*np.cos(a)*math.cos(b)
    if linha>0:
        pt=np.array([p for p in R.IDL],float); pt[:,0]%=360; ps=np.concatenate([np.linspace(a,c,14)[:-1] for a,c in zip(pt,pt[1:])]); x,y,zv=pj(ps[:,0],ps[:,1]); k=zv>.02; pp=np.stack([x,y],1)[k]
        if len(pp)>2: lay=f.copy(); cv2.polylines(lay,[np.int32(pp*8)],False,(255,250,235),4,cv2.LINE_AA,3); cv2.addWeighted(lay,linha,f,1-linha,0,f)
    return pj
def brilho(f,cx,cy,r):
    def fz():
        y,x=np.mgrid[0:H//4,0:W//4].astype(np.float32); d=np.sqrt((x*4-cx)**2+(y*4-cy)**2)/r; a=np.where(d>1,np.exp(-(d-1)*9)*.55,0)[...,None]*np.array([50,110,210],np.float32); return cv2.resize(a,(W,H)).astype(np.uint8)
    return cv2.add(f,mem(('bri',cx,cy,int(r)),fz))
def pino(f,x,y,rot,sub,lx,ly,cor,t,t0,ban=None):
    if t<t0: return
    a=cl((t-t0)*5); x2,y2=lerp(x,lx,sai((t-t0)/.3)),lerp(y,ly,sai((t-t0)/.3)); cv2.line(f,(int(x),int(y)),(int(x2),int(y2)),(250,240,215),4,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),11,cor,-1,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),15,(255,250,235),3,cv2.LINE_AA)
def e_globo(t,d):   # abs = t+35.31
    A=t+35.31; r=lerp(400,430,t/d); f=brilho(mem('ceu',ceu).copy(),W//2,500,415); lon=lerp(-30,2,ease(t/2.6))+t*.5; pj=globo(f,lon,3,r,W/2,500)
    for lo,la,an,lg,s,b,c in((-47.9,-15.8,'2026','Brasil',-1,'Brazil',(120,170,255)),(38.7,9.,'2019','Etiópia',1,'Ethiopia',(90,220,130))):
        x,y,z=pj(lo,la); t0=37.72+(.25 if s>0 else 0); lx=W/2+s*560
        if A>=t0: pino(f,x,y,0,0,lx-s*60,470,c,A,t0); pop(f,an,W/2+s*690,470,150,COR,A,t0); bandeira(f,b,W/2+s*690-110,610,84,A,cl((A-t0)*4)); tx(f,lg,W/2+s*690-50,610,54,COR,cl((A-t0)*4),anc='l',w=800,l=106)
    return f
# ==== SAMOA (abs = s + 281.987)
S0=R.bounds[43]
def dia(sem,n,cor,sub='DEZEMBRO 2011',w=460,h=560,ap=False):
    def fz():
        im=P.papel(w,h); d=ImageDraw.Draw(im); d.rectangle((0,0,w,104),fill=cor+(255,)); P.txt(d,(w/2,56),sub,P.cabe(sub,w-60,850,110,46),(250,246,236)); P.txt(d,(w/2,176),sem,P.cabe(sem,w-50,900,114,92),cor); P.txt(d,(w/2,378),str(n),ARC(270,900,116),TINTA); return prep(np.asarray(im),10,17,18,.55)
    return mem(('D',sem,n,sub),fz)
def argd(f,cx,y,w=460): 
    def fz():
        im=Image.new('RGBA',(w,60),(0,0,0,0)); d=ImageDraw.Draw(im)
        for x in(w*.22,w*.78): d.ellipse((x-10,32,x+10,52),fill=(26,22,24,255)); d.rounded_rectangle((x-7,2,x+7,46),7,fill=(196,190,180,255))
        return prep(np.asarray(im),2,4,5,.5)
    cola(f,mem(('argd',w),fz),cx,y)
def s_dorme(t,d):   # quinta 1.29 ; sabado 2.28
    k=ease((t-1.5)/.7); n=cam(grande(F4,1,1,.75),1+.02*t); f=n if k<=0 else cv2.addWeighted(cam(grande(F4,.95,.95),1+.02*t),k,n,1-k,0); f=vin(f)
    cola(f,dia('SÁBADO',31,VERM),W/2,490,.6*math.sin(t*2)); u=t-1.55
    if u<0: cola(f,dia('QUINTA',29,AZUL),W/2,490,.6*math.sin(t*2)-2*cl((t-1.2)/.35),1,1-.04*cl((t-1.2)/.35))
    else: cola(f,dia('QUINTA',29,AZUL),W/2+420*u,490-160*u+1500*u*u,-2-60*u)
    argd(f,W/2,212); return f
def s_ilha(t,d):
    f=vin(cam(grande(F5,1.0,.95,fy=.55),1.12-.03*t,.4+.08*t,.5)); bandeira(f,'Samoa',300,190,340,t); pop(f,'SAMOA',300,360,110,COR,t,.12); pop(f,'2011',1690,170,130,OURO,t,1.9); return f
def _carta():
    lo,la,pg=180,-27.5,21; o={}
    for k,l in(('a',R.IDL95),('d',R.IDL)): f,Pj=P.carta(lo,la,pg,W,H,l,.92); o[k]=P.risca(f,Pj(np.array(l,np.float32)),esp=8); o['P']=Pj
    o['cru'],_=P.carta(lo,la,pg,W,H,[(170,20),(-179,20)],.92); return o
RL=335; CL=(1555,455); LEN=(-171.55,-13.95,142)
def lente(k):   # k de 0 (linha a oeste) a 1 (a leste)
    def fz(kk):
        lin=[(lerp(a[0]%360,b[0]%360,kk),lerp(a[1],b[1],kk)) for a,b in zip(R.IDL95,R.IDL)]; z,Q=P.carta(*LEN,2*RL,2*RL,lin)
        if kk>0: z=P.risca(z,Q(np.array(R.IDL95,np.float32)),(235,235,240),7,True,0.)
        z=P.risca(z,Q(np.array(lin,np.float32)),esp=13); return z,Q
    z,Q=mem(('len',k),lambda:fz(k)) if k in(0,1) else fz(k); return z.copy(),Q
def mapa_samoa(k,t,A):   # composicao aprovada; k = quanto a linha ja saltou
    o=mem('carta',_carta); f=o['a'].copy() if k<=0 else o['d'].copy() if k>=1 else cv2.addWeighted(o['d'],k,o['a'],1-k,0); Pj=o['P']; al=Pj(np.array([(-171.75,-13.95)],np.float32))[0]
    u=ease((A-S0-5.6)/.6)
    if u>.03:
        c=(lerp(al[0],CL[0],u),lerp(al[1],CL[1],u)); r=RL*u; q=f.copy()
        for s in(-1,1): cv2.line(q,(int(al[0]),int(al[1]+s*16)),(int(c[0]-r*.42),int(c[1]+s*r*.9)),(250,240,215),3,cv2.LINE_AA)
        f=cv2.addWeighted(q,.8,f,.2,0); cv2.circle(f,(int(al[0]),int(al[1])),20,(250,240,215),4,cv2.LINE_AA); z,Q=lente(k)
        if 0<k: x0,x1=Q(np.array([(-173.5,-13.),(-171.1,-13.)],np.float32))[:,0]; xs=lerp(x0+16,x1-18,k); cv2.line(z,(int(x0+16),112),(int(max(x0+17,xs-26)),112),(255,214,92),11); cv2.fillPoly(z,[np.int32([(xs,112),(xs-36,87),(xs-36,137)])],(255,214,92),cv2.LINE_AA)
        m=mem('lm',lambda:cv2.circle(np.zeros((2*RL,2*RL),np.uint8),(RL,RL),RL-4,255,-1,cv2.LINE_AA)); cola(f,mem('lsom',lambda:prep(np.dstack([np.zeros((2*RL,2*RL,3),np.uint8),m]),12,18,30,.6)),*c,0,u); z=z*(m[...,None]/255.); cola(f,np.dstack([z.astype(np.uint8),m]),*c,0,u); cv2.circle(f,(int(c[0]),int(c[1])),int(r-3),(250,240,215),8,cv2.LINE_AA)
        if u>=1: v=cl((A-S0-6.2)*4); bandeira(f,'Samoa',CL[0]-80,CL[1]+180,210,t,v); tx(f,'SAMOA',CL[0]-80,CL[1]+92,58,COR,v,l=110); tx(f,'SAMOA',CL[0]+190,CL[1]+72,31,COR,v,w=850,l=106); tx(f,'AMERICANA',CL[0]+190,CL[1]+106,31,COR,v,w=850,l=106)
    return f
def nomes(f,A):
    Pj=mem('carta',_carta)['P']; az=Pj(np.array([(146,-25)],np.float32))[0]; nz=Pj(np.array([(173.5,-37.6)],np.float32))[0]
    pop(f,'AUSTRÁLIA',az[0]+6,az[1],50,COR,A,291.8,w=850,l=108); pop(f,'NOVA ZELÂNDIA',nz[0]-70,nz[1]-30,50,COR,A,292.2,w=850,l=108)
def s_mapa(t,d):   # abs = t+287.2 ate 297.2
    A=t+287.2; f=mapa_samoa(0,A,A); nomes(f,A); pop(f,'SEXTA',1590,892,104,LILAS,A,294.2,l=114); pop(f,'SÁBADO',690,152,104,BR,A,295.55,l=114)
    if A>296.1: tx(f,'SÁBADO',690,152,104,BR,e=mola(A,296.15,.1),l=114)
    return zoomtudo(f,1.10-.10*ease(t/2.2)+.03*ease((t-2.6)/7),.6,.3)
def s_conta(t,d):   # abs = t+297.2: duas semanas desalinhadas
    A=t+297.2; f=cv2.convertScaleAbs(vin(cam(grande(F5,.60,.75,b=9),1+.01*t)),alpha=.62); S=['QUI','SEX','SÁB','DOM','SEG','TER']
    for lin,(nm,bn,off,y) in enumerate((('SAMOA','Samoa',0,345),('NOVA ZELÂNDIA',None,1,700))):
        t0=297.35+lin*.45; tx(f,nm,250,y-(0 if lin else 60),52 if not lin else 38,COR,cl((A-t0)*5),l=108,w=850)
        if bn: bandeira(f,bn,250,y+40,150,A,cl((A-t0)*5))
        for k in range(5):
            s=S[k+off]; fds=s in('SÁB','DOM'); x=560+k*262
            def fz(s=s,fds=fds):
                im=P.papel(214,246); q=ImageDraw.Draw(im); q.rectangle((0,0,214,52),fill=((128,124,128) if fds else AZUL)+(255,)); P.txt(q,(107,126),s,ARC(78,900,106),(150,146,148) if fds else TINTA); P.txt(q,(107,200),'folga' if fds else 'trabalho',ARC(37,750,102),(150,146,148) if fds else VERDE); return prep(np.asarray(im),7,11,12,.55)
            cai(f,mem(('sm',s),fz),x,y,[-1,1,-.6,.8,-1.2][k],A,t0+k*.09)
    for x,t0,n in((822,299.29,1),(1346,300.81,2)):
        if A>=t0:
            u=sai((A-t0)/.35); cv2.ellipse(f,(x,522),(152,360),0,-90,-90+360*u,(255,86,70),11,cv2.LINE_AA)
    pop(f,'2 dias perdidos por semana',1084,936,54,(255,120,100),A,300.1,w=850,l=108); return zoomtudo(f,1+.008*t)
def s_salto(t,d):   # abs = t+301.92; salta em 303.1
    A=t+301.92; k=ease((A-303.1)/.75); f=mapa_samoa(k,A,A); nomes(f,A); tx(f,'SEXTA',1590,892,104,LILAS,l=114); tx(f,'SÁBADO',690,152,104,BR,e=mola(A,303.85,.12),l=114); z=1.03-.025*ease(t/3.3); return zoomtudo(f,z,.5,.35)
LUG=[(420,'QUINTA',29,AZUL),(960,'SEXTA',30,(214,150,20)),(1500,'SÁBADO',31,VERM)]
def s_cai(t,d):   # abs = t+305.2 ; meia-noite 308.18
    A=t+305.2; ch=cl((A-308.1)*3); f=vin(cam(grande(F4,1,1,.80,b=3),1+.006*t)); P.estrelas(f,0,W,170,60,4); q=ease((A-311.7)/.8)
    for j,(x,s,n,c) in enumerate(LUG):
        cai0=305.25+j*.18; xx=lerp(x,[690,960,1230][j],q)
        if j==1:
            tr=cl((A-306.2)/.6)*(A<308.2); u=A-308.2
            if u<0: cai(f,dia(s,n,c),x+tr*3*math.sin(A*47),480,tr*(-3+1.6*math.sin(A*31)),A,cai0)
            elif u<3.2: sw=math.sin(u*3.1); cola(f,dia(s,n,c),x+150*sw*cl(u*1.5),480+70*u+88*u*u,-3+26*sw-8*u,1-.03*u,(1-.03*u)*(1-.30*abs(math.sin(u*2.4))))
        else: cai(f,dia(s,n,c),xx,480,[-.8,0,.8][j]*(1+.4*math.sin(A*1.7)),A,cai0)
        if A>cai0+.3: cola(f,mem('prg',_prego),xx,188,al=cl((A-cai0-.3)*6) if j!=1 or A<308.2 else 1-q)
    if 308.15<A<311.6: tx(f,'0h',960,470,170,COR,cl((A-309.6)*2)*(1-cl((A-311.3)*4)))
    return f
def _prego():
    im=Image.new('RGBA',(34,34),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((2,2,32,32),fill=(150,144,138,255)); d.ellipse((8,6,20,18),fill=(240,236,226,255)); return prep(np.asarray(im),2,4,4,.6)
def s_pago(t,d):   # abs = t+314.95 ; "recebeu" 316.98
    A=t+314.95; f=vin(cam(grande(N+'/f/213160.jpg',.95,.92,fy=.6),1+.02*t,.5,.6)); f=cv2.convertScaleAbs(f,alpha=.82); u=sai(t/.7); cola(f,dia('SEXTA',30,(214,150,20)),W/2,lerp(-400,480,u),lerp(-40,-5,u)+math.sin(t*1.6),1.12); q=(A-316.98)/.16
    if q>0: cola(f,mem('carimbo',_carimbo),W/2+20,560,12,lerp(2.2,1.15,ease(q))*(1 if q<1 else mola(A,317.14,.05)),None,cl(q*1.5)*.96)
    return zoomtudo(f,1+.012*t)
def _carimbo():
    im=Image.new('RGBA',(520,190),(0,0,0,0)); d=ImageDraw.Draw(im); g=(20,120,60,255); d.rounded_rectangle((6,6,514,184),22,outline=g,width=14); d.rounded_rectangle((13,13,507,177),16,fill=(243,237,224,225)); d.text((260,98),'DIA PAGO',font=ARC(92,900,108),fill=g,anchor='mm'); return prep(np.asarray(im),0,2,4,.25)
# ==== TRES DATAS (abs = s + 361.633)
D0=R.bounds[55]
def d_globo1(t,d):
    f=brilho(mem('ceu',ceu).copy(),W//2,455,365); globo(f,-60-t*26,-4,360,W/2,455,linha=.9); A=t+D0
    for s,x,c,t0 in(('ONTEM',330,LILAS,362.97),('HOJE',W/2,BR,363.29),('AMANHÃ',1570,OURO,363.74)): pop(f,s,x,455 if x!=W/2 else 880,120 if x!=W/2 else 120,c,A,t0)
    return f
def dial(f,x,y,min_,seg,r=138,e=1.):
    cola(f,mem(('dialb',r),lambda:prep(_dial(r),8,14,18,.55)),x,y,0,e)
    for a,l,w,c in((min_/720*2*math.pi,.50,13,TINTA),(min_%60/60*2*math.pi,.74,8,TINTA),(seg/60*2*math.pi,.80,3,VERM)):
        l*=r*e; b=12*e; p=lambda k:(int((x+math.sin(a)*k)*16),int((y-math.cos(a)*k)*16)); cv2.line(f,p(-b),p(l),c,max(2,int(w*e)),cv2.LINE_AA,4)
    cv2.circle(f,(int(x*16),int(y*16)),int(11*e*16),VERM,-1,cv2.LINE_AA,4)
def _dial(r):
    k=3; s=r*2*k; im=Image.new('RGBA',(s,s),(0,0,0,0)); d=ImageDraw.Draw(im); c=s/2; d.ellipse((2,2,s-2,s-2),fill=(30,28,32,255)); d.ellipse((30,30,s-30,s-30),fill=PAPEL+(255,))
    for q in range(12): a=q*math.pi/6; e=(r-20)*k; i=(r-(44 if q%3==0 else 34))*k; d.line((c+math.sin(a)*i,c-math.cos(a)*i,c+math.sin(a)*e,c-math.cos(a)*e),fill=TINTA+(255,),width=(8 if q%3==0 else 4)*k)
    return np.asarray(im.resize((2*r,2*r),Image.LANCZOS))
F113,F599,F166=[N+'/f/'+x+'.jpg' for x in('113759','5991196','1663125')]
def d_brasilia(t,d):   # abs = t+364.73
    A=t+364.73; f=cam(grande(F599,.98,.95),1+.012*t,.5,.5); f=vin(np.clip(f*np.array([1.10,1.,.86],np.float32),0,255).astype(np.uint8)); f=cv2.multiply(f,escd('br',lambda:1-.55*np.clip((R.yy-.60)/.14,0,1)*np.clip((R.xx-.42)/.2,0,1)),scale=1/255); tx(f,'BRASÍLIA',470,130,84,COR,cl(t*5)); bandeira(f,'Brazil',150,130,110,A,cl(t*5)); dial(f,1420,440,420+60*ease((A-365.35)/.75)-60*ease((A-368.1)/1.0),A*6%60,240,quica(t/.35))
    pop(f,'7h às 8h',1420,800,150,COR,A,365.15); pop(f,'da manhã',1420,905,56,OURO,A,365.86,w=800,l=106); return f
def painel(k,t,A,muda=0.):   # 0 ontem, 1 hoje, 2 amanha ; painel de 640
    w=640
    if k==1: a=cam(grande(F599,.98,.95),1+.004*t,.5,.5)[:,560:1200]; f=np.clip(a*np.array([1.10,1.,.86],np.float32),0,255).astype(np.uint8)
    else: a=grande(F113,modo=1.15,w=w,fx=.52) if k==0 else grande(F166,modo=.95,w=w,fx=.68); f=cam(a,1+.008*t,.5,.5,w,H)
    g=mem('pg',lambda:np.repeat(((1-.42*np.clip((np.arange(H)/H-.45)/.4,0,1)-.25*np.clip((.2-np.arange(H)/H)/.2,0,1))*255).astype(np.uint8)[:,None],640,1)); f=cv2.multiply(f,cv2.merge([g]*3),scale=1/255)
    q=np.zeros((H,W,3),np.uint8); q[:,:w]=f
    if k==2:
        r=np.random.default_rng(5)
        for j in range(90): x,y,b=int(r.uniform(0,620)),int(420*r.random()**1.3),r.random(); b*=.75+.25*math.sin(A*3+j); cv2.circle(q,(x,y),1 if b<.8 else 2,tuple(int(v*(.45+.5*max(0,b))) for v in(215,228,255)),-1,cv2.LINE_AA)
    n,hh,dia_,lug,bn,c=[('ONTEM',23,'TERÇA','Samoa Americana','American_Samoa',LILAS),('HOJE',7,'QUARTA','Brasília','Brazil',BR),('AMANHÃ',0,'QUINTA','Kiritimati','Kiribati',OURO)][k]; x=320; v=muda; h2=(hh+1)%24
    if not(k==0 and A>387.75): tx(q,n,x,98,100,c)
    dial(q,x,322,(hh%12)*60+60*v,A*6%60); p={0:379.77,2:374.37}.get(k,1e9); e=mola(A,p,.14) if A<p+1 else 1.; tx(q,f'{hh}h' if v<.97 else f'{h2}h',x,585,200,COR,e=e*(mola(A,386.86,.12) if v>=.97 else 1),l=108)
    if not(k==0 and A>387.75): tx(q,dia_,x,731,96,c)
    else: pop(q,'HOJE',x,98,100,BR,A,388.45); pop(q,'QUARTA',x,731,96,BR,A,388.45)
    ft=ARC(42,800,106); lw=ft.getlength(lug); x0=x-(lw+104)/2; bandeira(q,bn,x0+42,848,84,A); tx(q,lug,x0+104,848,42,COR,anc='l',w=800,l=106); return q[:,:w]
def poep(f,p,x):
    x=int(round(x)); a,b=max(0,x),min(W,x+640)
    if b>a: f[:,a:b]=p[:,a-x:b-x]
    for e in(x,x+640):
        if 3<e<W-3: f[:,max(0,e-3):e+3]=COR
def d_tres(t,d):   # abs = t+369.5
    A=t+369.5; f=np.zeros((H,W,3),np.uint8); u0=ease(t/.45); b=mem('ub',lambda:d_brasilia(4.77,5)); f[:]=cv2.convertScaleAbs(b,alpha=.55*(1-.35*ease(t/.6))); f=cv2.GaussianBlur(cv2.resize(f,(W//4,H//4)),(0,0),4); f=cv2.resize(f,(W,H))
    poep(f,painel(1,t,A),640) if u0>=1 else f.__setitem__((slice(None),slice(640,1280)),cv2.addWeighted(painel(1,t,A),u0,f[:,640:1280],1-u0,0))
    ua=quica((A-369.75)/.5) if A>369.75 else 0; uo=quica((A-375.45)/.5) if A>375.45 else 0
    if ua: poep(f,painel(2,t,A),lerp(1920,1280,min(1,ua)))
    if uo: poep(f,painel(0,t,A),lerp(-640,0,min(1,uo)))
    return f
def etiq(f,x,y,lx,ly,s,c,t,t0,sub=None):
    if t<t0: return
    u=sai((t-t0)/.3); cv2.line(f,(int(x),int(y)),(int(lerp(x,lx,u)),int(lerp(y,ly,u))),(250,240,215),4,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),8,(255,250,235),-1,cv2.LINE_AA)
def d_faixas(t,d,A=None,ont=1.):   # abs = t+380.83
    A=t+380.83 if A is None else A; f=brilho(mem('ceu',ceu).copy(),W//2,500,430); pj=globo(f,lerp(-80,-166,ease(t/1.3))-t*.9,-6,428,W/2,500,faixas=cl((t-.7)*2.5),linha=1.,luz=(-.2,.3,.93),ontem=ont)
    if t>1.2:
        x,y,_=pj(204,-2); etiq(f,x,y,1420,300,'',OURO,t,1.2); pop(f,'AMANHÃ',1625,280,90,OURO,t,1.25); tx(f,'Kiritimati',1625,362,46,COR,cl((t-1.4)*4),w=800,l=106)
        if ont>0: x,y,_=pj(190.5,-15); etiq(f,x,y,500,760,'',LILAS,t,1.5); pop(f,'ONTEM',290,760,104,LILAS,t,1.55); tx(f,'Samoa Americana',290,842,46,COR,cl((t-1.7)*4),w=800,l=106)
        pop(f,'HOJE',300,290,130,BR,t,1.35); tx(f,'quase tudo',300,385,46,COR,cl((t-1.6)*4),w=800,l=106)
    return f
def d_oito(t,d):   # abs = t+385.01 : relogios andam 1 h ate 386.84 ; ONTEM cai em 387.75
    A=t+385.01; v=ease((A-385.2)/1.64); f=np.zeros((H,W,3),np.uint8)
    for k in(1,2,0): poep(f,painel(k,t+16,A,v),k*640)
    u=A-387.75
    if u>0: tx_c(f,'ONTEM',320+30*u,98+30*u+900*u*u,100,LILAS,-55*u); tx_c(f,'TERÇA',320-40*u,731+20*u+1100*u*u,96,LILAS,40*u)
    return f
def tx_c(f,s,x,y,sz,c,rot): cola(f,T(s,sz,900,112,c),x,y,rot)
def d_volta(t,d):   # abs = t+388.88 : globo sem ONTEM, girando um dia inteiro
    A=t+388.88; f=brilho(mem('ceu',ceu).copy(),W//2,455,365); u=t/d; a=u*2*math.pi; globo(f,-60,-4,360,W/2,455,luz=(math.cos(a)*-.95,.25,.30+.55*math.sin(a)+.2)); dial(f,330,455,480+1380*ease(u),0,170); tx(f,'Amanhã, às 7h',330,720,58,OURO,cl((A-389.0)*4),w=850,l=106); return f
def d_troca(t,d):   # abs = t+391.8 : HOJE 392.49 -> ONTEM 393.23
    A=t+391.8; k=ease((A-392.95)/.45); f=vin(cam(grande(F166,modo=.8,b=5),1+.012*t)); f=np.array(f)
    for j,(s,n,mes) in enumerate((('QUARTA',30,'DEZEMBRO'),('QUINTA',31,'DEZEMBRO'),('SEXTA',1,'JANEIRO'))): cai(f,dia(s,n,(AZUL,VERM,VERDE)[j],mes),420+j*540,560,[-1,.6,-.7][j]+.4*math.sin(A*1.8+j),A,391.8+j*.09)
    X=[420,960,1500]; al=cl((A-392.05)*5)
    for s,j,c in(('HOJE',0,BR),('AMANHÃ',1,OURO)): tx(f,s,lerp(X[j],X[j+1],k),150,112,c,al,mola(A,393.4,.08))
    if k>0: pop(f,'ONTEM',420,150,112,LILAS,A,393.12)
    return f
E1=[(0,2.86,e_abre),(2.86,5.0,e_mapa),(5.0,6.62,e_onibus),(6.62,7.69,e_cafe),(7.69,10.41,e_padre),(10.41,15.17,e_anos),(15.17,30.83,e_meses),(30.83,35.31,e_soma),(35.31,99,e_globo)]
E2=[(S0,285.0,s_dorme),(285.0,287.2,s_ilha),(287.2,297.2,s_mapa),(297.2,301.92,s_conta),(301.92,305.2,s_salto),(305.2,314.95,s_cai),(314.95,999,s_pago)]
E3=[(D0,364.73,d_globo1),(364.73,369.5,d_brasilia),(369.5,380.83,d_tres),(380.83,385.01,d_faixas),(385.01,388.88,d_oito),(388.88,391.8,d_volta),(391.8,999,d_troca)]
CE=dict(calendarios=E1,samoa=E2,datas=E3); FIX={('e_meses','e_soma')}
def faixa(c): a,b=R.CENAS[c]; return round(R.bounds[a]*FPS),round(R.bounds[b+1]*FPS)
def quadro(c,fr):
    g0,g1=faixa(c); L=[(round(a*FPS),min(g1,round(b*FPS)),fn) for a,b,fn in CE[c]]; i=next(i for i,(a,b,_) in enumerate(L) if a<=fr<b); a,b,fn=L[i]; f=fn((fr-a)/FPS,(b-a)/FPS)
    if i and fr-a<5 and (L[i-1][2].__name__,fn.__name__) not in FIX: pa,pb,pf=L[i-1]; f=cv2.addWeighted(f,(fr-a+1)/6,pf((fr-pa)/FPS,(pb-pa)/FPS),1-(fr-a+1)/6,0)
    return f
if __name__=='__main__':
    m,c=sys.argv[1:3]; g0,g1=faixa(c)
    if m=='folha':
        ts=[float(x) for x in sys.argv[3].split(',')] if ',' in sys.argv[3] else list(np.arange(g0/FPS+.1,g1/FPS,float(sys.argv[3]))); F=[]; import time; z=time.time()
        for t in ts: f=quadro(c,int(t*FPS)).copy(); P.legenda(f,t); f=cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{t:.2f}',(4,264),0,.5,(255,255,0),1,cv2.LINE_AA); F.append(f)
        F+=[F[0]*0]*(-len(F)%4); cv2.imwrite(f'{N}/{c}.jpg',np.vstack([np.hstack(F[i:i+4]) for i in range(0,len(F),4)])[:,:,::-1],[1,86]); print(len(ts),'quadros',time.time()-z)
    else:
        O=f'{R.B}/cena/bl_{c}'; os.makedirs(O,exist_ok=True); L=[]
        for a in range(g0,g1,150):
            o=f'{O}/{a:05d}.mkv'; L.append(f"file '{o}'")
            if os.path.exists(o): continue
            e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','10','-pix_fmt','yuv420p','-threads','1','-f','matroska',o+'.tmp'],stdin=subprocess.PIPE)
            for fr in range(a,min(g1,a+150)): e.stdin.write(np.ascontiguousarray(R.grao(quadro(c,fr),fr-g0)).tobytes())
            e.stdin.close(); assert e.wait()==0; os.rename(o+'.tmp',o); print(o,flush=True)
        open(O+'/l.txt','w').write('\n'.join(L)); subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'/l.txt','-c','copy',f'{R.B}/cena/novo_{c}.mkv'],check=True); print('OK',c,g1-g0)
