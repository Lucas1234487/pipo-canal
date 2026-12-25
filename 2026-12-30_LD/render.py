# Montador do longo dark 16:9 cheio. python3 render.py stills [n...] | video [parte] | fb
import json,os,sys,subprocess,math
import numpy as np, cv2
WD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,WD); import marca_capitulo as MC
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from multiprocessing import Pool
cv2.setNumThreads(1); Image.MAX_IMAGE_PIXELS=None
from roteiro_fonte import CENAS,CAPS
B='/tmp/ld30'; S=B+'/mid/src'; SEG=B+'/seg'; CE=B+'/cena'; os.makedirs(SEG,exist_ok=True); W,H,FPS=1920,1080,30; XF=6
ns={}; exec(open(WD+'/edl.py').read(),ns); EDL=ns['EDL']
T=json.load(open(B+'/work/timing.json')); R=json.load(open(WD+'/roteiro.json')); L=T['lines']; RL=R['lines']; N=len(L); FB=bool(os.environ.get('FB'))
if FB: RL[-1]=dict(RL[-1],text=R['fala_fb']); L[-1]=dict(T['fb'],start=L[-1]['start'],i=N-1)
CARD=3.4; TAIL=5.4; FIM=T['lines_fim']; TOTAL=round((FIM+TAIL)*FPS)/FPS
bounds=[0.0]+[L[i]['start']-.12 for i in range(1,N)]+[TOTAL]
SHOTS=[]; CARDS=[]; INI={a:k for k,(a,b) in CENAS.items()}; DENTRO={i for a,b in CENAS.values() for i in range(a,b+1)}
for i in range(N):
    a,b=bounds[i],bounds[i+1]; card=i+1<N and RL[i+1]['cap']!=RL[i]['cap']; e=b-CARD if card else b
    if card: CARDS.append((e,b,RL[i+1]['cap']))
    if i in INI: SHOTS.append((round(a*FPS),round(bounds[CENAS[INI[i]][1]+1]*FPS),'CENA',dict(c=INI[i]),i))
    if i in DENTRO: continue
    ws=[x[1] for x in EDL[i]]; tot=sum(ws); t=a
    for j,(k,w,o) in enumerate(EDL[i]):
        o=dict(o); t2=t+(e-a)*w/tot
        if card and j==len(ws)-1: o['fo']=.6
        if i and RL[i-1]['cap']!=RL[i]['cap'] and j==0: o['fi']=.6
        if i-1 in DENTRO and j==0: o['seco']=1
        if i==N-2: o['fo']=.6
        if k=='FIM': o['fi']=0
        SHOTS.append((round(t*FPS),round(t2*FPS),k,o,i)); t=t2
    if card: SHOTS.append((round(e*FPS),round(b*FPS),'CARD',dict(cap=RL[i+1]['cap']),i))
def path(k):
    for e in ('mp4','jpg'):
        p=f'{S}/{k}.{e}'
        if os.path.exists(p): return p
    raise KeyError(k)
ease=lambda x:x*x*(3-2*x)
def warp(a,z,fx,fy,base,interp=None):
    h,w=a.shape[:2]; sc=base*z; vw,vh=W/sc,H/sc
    x0=min(max(fx*w-vw/2,0),max(0,w-vw)); y0=min(max(fy*h-vh/2,0),max(0,h-vh))
    return cv2.warpAffine(a,np.float32([[sc,0,-x0*sc],[0,sc,-y0*sc]]),(W,H),flags=interp or (cv2.INTER_CUBIC if sc>1.02 else cv2.INTER_LINEAR),borderMode=cv2.BORDER_REPLICATE)
def foto(p,o,n):
    im=Image.open(p).convert('RGB'); z0,z1=o.get('z',(1.0,1.1)); base=max(W/im.width,H/im.height)
    q=base*max(z0,z1)*1.1
    if q<.8: im=im.resize((round(im.width*q),round(im.height*q)),Image.LANCZOS); base/=q
    elif q>1.6: im=im.resize((im.width*2,im.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,90,2)); base/=2
    a=np.asarray(im); fa=o.get('f',(.5,.5)); fb=o.get('f2',fa)
    for i in range(n):
        u=i/max(1,n-1); v=ease(ease(u)) if o.get('ez') else ease(u)*.6+u*.4
        z=z0*(z1/z0)**v
        yield warp(a,z,fa[0]+(fb[0]-fa[0])*v,fa[1]+(fb[1]-fa[1])*v,base)
def video(p,o,n):
    st=o.get('st',1); z0,z1=o.get('z',(1.0,1.04)); y=o.get('y',.5)
    vf=f"scale={W}:1080:force_original_aspect_ratio=increase:flags=bicubic,crop={W}:1080"
    if st>1: vf=f"framestep={st},"+vf
    pr=subprocess.Popen(['ffmpeg','-v','error','-threads','1','-ss',str(o.get('s',0)),'-i',p,'-an','-vf',vf,'-fps_mode','passthrough','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None; falta=0; f=o.get('f')
    try:
        for i in range(n):
            b=pr.stdout.read(W*1080*3)
            if len(b)==W*1080*3: last=np.frombuffer(b,np.uint8).reshape(1080,W,3)
            else: falta+=1
            z=z0+(z1-z0)*i/max(1,n-1)
            fx,fy=f if f else (.5,(H/2+(1080-H)*y)/1080)
            yield warp(last,z,fx,fy,1.0,cv2.INTER_LINEAR)
        if falta: print('AVISO quadros faltando',p,falta,'de',n,flush=True)
    finally: pr.stdout.close(); pr.kill(); pr.wait()
# ---- cor, luz e grao
def lut(g,frio=0):
    x=np.arange(256)/255*g; x=np.clip(x,0,1.35); x=x/(1+np.maximum(0,x-.75)*.42)
    s=x*x*(3-2*np.clip(x,0,1)); x=np.clip(x*.62+s*.38,0,1); sh=(1-x)**2; hi=x**1.5
    r=x*.945+.020-.018*sh+.030*hi; gr=x*.945+.024+.002*sh+.004*hi; b=x*.925+.034+.022*sh-.060*hi
    return np.clip(np.dstack([r,gr,b])*255,0,255).astype(np.uint8)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); xx/=W; yy/=H
VIG=1-.42*np.clip(((xx-.5)**2*2.3+(yy-.5)**2*1.5),0,1)
def mascara(o):
    m=VIG
    if 'l' in o:
        x,y,r=o['l']; d=np.sqrt((xx-x)**2+((yy-y)*H/W)**2)/r; m=m*np.clip(1.06-d**2*1.15,.16,1)
    return np.dstack([(m*255).astype(np.uint8)]*3)
rng=np.random.default_rng(7); GR=[]
for _ in range(8):
    g=cv2.GaussianBlur(rng.normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),.9); g=g/g.std()*2.1
    GR.append((np.clip(g,0,255).astype(np.uint8),np.clip(-g,0,255).astype(np.uint8)))
def trata(f,lt,sat,m):
    g=cv2.cvtColor(cv2.cvtColor(f,cv2.COLOR_RGB2GRAY),cv2.COLOR_GRAY2RGB); f=cv2.addWeighted(f,sat,g,1-sat,0)
    return cv2.multiply(cv2.LUT(f,lt),m,scale=1/255)
def grao(f,fr):
    p,n=GR[(fr//2)%8]; dx,dy=(fr//2*37)%64,(fr//2*23)%64
    p3=cv2.merge([p[dy:dy+H,dx:dx+W]]*3); n3=cv2.merge([n[dy:dy+H,dx:dx+W]]*3)
    return cv2.subtract(cv2.add(f,p3),n3)
# ---- texto
FD='/tmp/lf/fontes/'
def corm(sz,w=500,it=False):
    f=ImageFont.truetype(FD+('CormorantGaramond-Italic%5Bwght%5D.ttf' if it else 'CormorantGaramond%5Bwght%5D.ttf'),sz); f.set_variation_by_axes([w]); return f
LATO=lambda s:ImageFont.truetype(FD+'Lato-Regular.ttf',s)
COR=(242,234,216)
def camada(fn,w=W,h=H,sombra=.55):
    im=Image.new('RGBA',(w,h),COR+(0,)); fn(ImageDraw.Draw(im)); al=im.split()[3]
    if sombra:
        s=al.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(12)).point(lambda v:int(v*sombra)); b=Image.new('RGBA',(w,h),(6,8,12,0)); b.putalpha(s); b.alpha_composite(im); im=b
    return im
def cola(f,im,al,y0=0):
    bb=im.getbbox()
    if not bb or al<=0: return
    s=np.asarray(im.crop(bb)); x,y=bb[0],bb[1]+y0; h,w=s.shape[:2]; a=s[:,:,3:4].astype(np.float32)/255*al
    f[y:y+h,x:x+w]=(f[y:y+h,x:x+w]*(1-a)+s[:,:,:3]*a).astype(np.uint8)
def espacado(d,xy,t,f,esp,fill,anchor='l'):
    w=sum(f.getlength(c)+esp for c in t)-esp; x=xy[0]-(w/2 if anchor=='m' else 0)
    for c in t: d.text((x,xy[1]),c,font=f,fill=fill,anchor='ls'); x+=f.getlength(c)+esp
    return w

ARC=lambda s,w=800,l=112:_arc(s,w,l)
def _arc(s,w,l):
    f=ImageFont.truetype(FD+'Archivo.ttf',s); f.set_variation_by_axes([w,l]); return f
OURO=(255,196,70)
TELAS=[]
GRANDE={'354 dias','Nenhum tratado','4 de julho, duas vezes'}
for i,l in enumerate(RL):
    if 'tela' not in l: continue
    t=l['tela']; a=L[i]['start']+.35; b=min(a+4.6,bounds[i+1]-.2)
    if t['pt']=='5787': a+=4.2; b=bounds[i+1]-.05
    if t['pt']=='11 de setembro de 2026': a+=.3
    if t['pt']=='354 dias': a+=2.6; b=bounds[i+1]-.1
    if t['pt']=='31 de dezembro de 1844': a+=3.0; b=bounds[i+1]-.05
    if t['pt']=='4 de julho, duas vezes': a+=1.6
    if t['pt']=='Nenhum tratado': a+=1.8
    if t['pt']=='25 horas': a+=6.5; b=bounds[i+1]-.1
    b=min([b]+[c-.05 for c,_,_ in CARDS if a<c])
    TELAS.append((a,b,t['pt'],t.get('sub')))
def tela_im(t,sub):
    def fn(d):
        if t in GRANDE: d.text((W/2,H/2+40),t.upper(),font=ARC(130 if len(t)<16 else 92,900,118),fill=COR+(255,),anchor='ms'); return
        y=H-(250 if sub else 200); d.rectangle((112,y-78,120,y+(58 if sub else 8)),fill=OURO+(255,)); d.text((146,y),t,font=ARC(70,850,110),fill=COR+(255,),anchor='ls')
        if sub: d.text((148,y+52),sub,font=ARC(37,500,104),fill=COR+(235,),anchor='ls')
    return camada(fn,sombra=.8)
def cartao(cap):
    def fn(d):
        d.text((W/2,H/2-64),str(cap),font=ARC(150,900,120),fill=OURO+(255,),anchor='ms'); d.line((W/2-60,H/2-26,W/2+60,H/2-26),fill=OURO+(160,),width=4)
        f=ARC(74,850,112); d.text((W/2,H/2+70),CAPS[cap],font=f,fill=COR+(255,),anchor='ms')
    return camada(fn,sombra=0)
def titulo():
    def fn(d): d.text((W/2,H/2+10),'QUEM DECIDE',font=ARC(150,900,122),fill=COR+(255,),anchor='ms'); d.text((W/2,H/2+140),'QUE DIA É HOJE?',font=ARC(112,900,118),fill=OURO+(255,),anchor='ms')
    return camada(fn,sombra=.85)
TIT=(L[10]['start']+.2,CARDS[0][0]-.05)
LEG=[]
def corta(ws,mx=54):   # quebra equilibrada: prefere pontuacao perto do meio
    tx=' '.join(w[0] for w in ws)
    if len(tx)<=mx: return [ws]
    n=0; best=None
    for k,w in enumerate(ws[:-1]):
        n+=len(w[0])+1; d=abs(n-len(tx)/2)
        d-=14 if w[0][-1] in ',:;' else 0; d+=10 if len(w[0])<=3 else 0
        if best is None or d<best[0]: best=(d,k+1)
    return corta(ws[:best[1]],mx)+corta(ws[best[1]:],mx)
for i,l in enumerate(L):
    ws=l['words']; toks=RL[i]['text'].split()
    if len(toks)!=len(ws): print('AVISO palavras',i,len(toks),len(ws)); toks=[w for w,_,_ in ws]
    fr=[]; cur=[]
    for t,(w,a,d) in zip(toks,ws):
        cur.append((t,a,d))
        if t[-1] in '.?!': fr.append(cur); cur=[]
    if cur: fr.append(cur)
    jun=[]
    for f in fr:
        if jun and len(' '.join(x[0] for x in jun[-1]+f))<=46: jun[-1]=jun[-1]+f
        else: jun.append(f)
    for f in jun:
        for c in corta(f): LEG.append([c[0][1]-.05,c[-1][1]+c[-1][2]+.35,' '.join(x[0] for x in c)])
for a,b in zip(LEG,LEG[1:]): a[1]=min(a[1],b[0])

def leg_im(t):
    def fn(d): d.text((W/2,H-62),t,font=LATO(42),fill=(245,240,228,255),anchor='ms')
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((W/2,H-62),t,font=LATO(42),fill=(248,244,234,255),anchor='ms',stroke_width=4,stroke_fill=(6,8,14,235)); return im
_c={}
def mem(k,fn):
    if k not in _c: _c[k]=fn()
    return _c[k]
def rampa(t,a,b,i=.35,o=.35): return max(0,min(1,(t-a)/i,(b-t)/o))
def textos(f,t):
    for a,b,x,s in TELAS:
        if a<=t<b:
            r=rampa(t,a,b)
            if x in GRANDE: cv2.convertScaleAbs(f,dst=f,alpha=1-.5*r)
            cola(f,mem('t'+x,lambda:tela_im(x,s)),r)
    if TIT[0]<=t<TIT[1]: r=rampa(t,*TIT,.4,.4); cv2.convertScaleAbs(f,dst=f,alpha=1-.35*r); cola(f,mem('tit',titulo),r)
    elif L[-2]['start']<=t<L[-2]['start']+L[-2]['dur']+.8: pass
    for a,b,x in LEG:
        if a<=t<b and not TIT[0]<=t<TIT[1]: cola(f,mem('l'+x,lambda:leg_im(x)),min(1,(t-a)/.12+.2)); break
# ---- mapa: textura da NASA com a linha da data (desenho aproximado) e pontos
_N=[(180,75),(180,71),(-169.5,68),(-169,65.5),(172,53),(170,51),(180,48),(180,5),(-160,5),(-150,4),(-150,-11),(-156,-11)]; _S=[(-172.5,-16.4),(-172.5,-45),(180,-51),(180,-75)]
IDL=_N+[(-171.1,-9),(-171.1,-15.6)]+_S       # hoje: passa entre Samoa e Samoa Americana
IDL95=_N+[(-173.5,-9),(-173.5,-15.6)]+_S     # de 1995 a 2011: Samoa ainda do lado leste
IDL94=[(180,75),(180,71),(-169.5,68),(-169,65.5),(172,53),(170,51),(180,48),(180,-5),(-172.5,-15),(-172.5,-45),(180,-51),(180,-75)]
MAPAS=dict(linha=((180,8),(178,4),(1.0,1.12),IDL,[],None),torta=((-178,10),(-166,-2),(1.35,1.9),IDL,[],None),filipinas=((150,14),(132,13),(1.2,2.1),None,[((121,14.6),'Filipinas')],None),
 kiribati0=((-178,-2),(-172,-3),(1.7,2.0),IDL94,[((173,1.4),'Kiribati: hoje'),((-157.4,1.9),'Kiribati: ontem')],None),kiribati1=((-172,-3),(-164,-3),(2.0,1.7),(IDL94,IDL95),[((173,1.4),''),((-157.4,1.9),'Kiritimati')],None),
 samoa=((-172,-14),(-171.5,-14),(3.2,5.0),IDL,[((-172.1,-13.6),'Samoa'),((-170.7,-14.3),'Samoa Americana')],None))
def mapa(nome,n,u0=0.):
    D=mem('dia',lambda:cv2.imread(B+'/tx/dia.jpg')[:,:,::-1].copy()); th,tw=D.shape[:2]; a,b,(z0,z1),lin,pts,_=MAPAS[nome]; D3=mem('dia3',lambda:np.concatenate([D,D],1))
    for j in range(n):
        u=u0+(1-u0)*j/max(1,n-1); v=ease(u); d=(b[0]-a[0]+540)%360-180; lo=(a[0]+d*v)%360; la=a[1]+(b[1]-a[1])*v; z=z0*(z1/z0)**v; pg=W/150*z   # pixels por grau
        cx=((lo+180)%360)/360*tw
        if cx<tw*.3: cx+=tw
        cy=(90-la)/180*th; sc=pg*360/tw; M=np.float32([[sc,0,W/2-cx*sc],[0,sc,H/2-cy*sc]]); f=cv2.warpAffine(D3,M,(W,H),flags=cv2.INTER_LINEAR if sc<1 else cv2.INTER_CUBIC); g=f.astype(np.float32); f=np.clip(g*np.array([.55,.68,.95],np.float32)+8,0,255).astype(np.uint8)
        P=lambda q:(W/2+(((q[0]-lo+540)%360)-180)*pg,H/2-(q[1]-la)*pg)
        if lin:
            if isinstance(lin,tuple):   # a barriga cresce
                k=ease(max(0,min(1,(u-.15)/.45))); A,Bz=lin; f0=np.array([P(q) for q in Bz]); x0=np.interp(-np.array([q[1] for q in Bz]),-np.array([q[1] for q in A]),[P(q)[0] for q in A]); f0[:,0]=x0+(f0[:,0]-x0)*k; p=f0
            else: p=np.array([P(q) for q in lin]); 
            m=np.zeros((H,W),np.uint8); cv2.polylines(m,[np.int32(np.clip(p,-9000,9000))],False,255,7,cv2.LINE_AA); q=cv2.GaussianBlur(cv2.resize(m,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),6); q=cv2.resize(q,(W,H)).astype(np.float32)[...,None]/255; f=np.clip(f+q*np.array([80,210,255])*2.2,0,255).astype(np.uint8); f[m>120]=(228,250,255)
        im=None
        for q,t in pts:
            x,y=P(q); r=9+4*math.sin(j*.2); cv2.circle(f,(int(x),int(y)),int(r+7),OURO,3,cv2.LINE_AA); cv2.circle(f,(int(x),int(y)),6,(255,250,235),-1,cv2.LINE_AA)
            if t:
                s=mem('mp'+t,lambda:(lambda i:i.crop(i.getbbox()))(camada(lambda d:d.text((W/2,H/2),t,font=ARC(44,800,108),fill=COR+(255,),anchor='mm'),sombra=.9))); w,h=s.size; X,Y=int(min(max(x-w/2,30),W-w-30)),int(y-h-16 if t!='Samoa Americana' else y+18)
                if 0<Y<H-h: A=np.asarray(s); al=A[...,3:]/255*min(1,u*5); f[Y:Y+h,X:X+w]=f[Y:Y+h,X:X+w]*(1-al)+A[...,:3]*al
        yield f
def cena(c,n):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'{CE}/novo_{c}.mkv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); u=None
    for j in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: u=np.frombuffer(b,np.uint8).reshape(H,W,3).copy()
        yield u.copy()
    p.stdout.close(); p.kill(); p.wait()
CFIM=dict(num='',titulo='PipoPop',papel=(236,236,240),destaque=(242,196,86),tinta=(6,9,22),fundo=S+'/niss071e439624.jpg',aro='estrelas',luz=.42)
def gera(k):
    f0,f1,key,o,i=SHOTS[k]; n=f1-f0
    if key=='CENA': yield from cena(o['c'],n); return
    if key=='CARD':
        c=mem('c%d'%o['cap'],lambda:cartao(o['cap']))
        for j in range(n): f=np.zeros((H,W,3),np.uint8); f[:]=(7,9,16); cola(f,c,rampa(j/FPS,0,n/FPS,.4,.35)); yield f
        return
    if key=='FIM':
        c=MC.Cartao(CFIM,W,H,corm,300); g=lambda w:next(q for x,q,d in L[-1]['words'] if x.lower().startswith(w))-f0/FPS; P=([] if FB else [(g('curta'),'Curta')])+[(g('siga'),'Siga'),(g('conte'),'Que dia você apagaria?')]
        for j in range(n): yield c.quadro(j/FPS,n/FPS,P)
        return
    if key[0]=='M': it=mapa(key[1:],n,o.get('u',0.)); lt=None
    else: p=path(key); art=p.endswith('.jpg'); lt=lut(o.get('g',1.0)*(1.05 if art else .97)); m=mascara(o); sat=o.get('sat',.86); it=(foto if art else video)(p,o,n)
    for j,f in enumerate(it):
        if lt is not None: f=trata(f,lt,sat,m)
        al=1.0
        if 'fi' in o: al=min(al,(j+1)/(max(.03,o['fi'])*FPS))
        if 'fo' in o: al=min(al,(n-j)/(o['fo']*FPS))
        yield cv2.convertScaleAbs(f,alpha=al) if al<1 else f
def parte(a):
    pi,k0,k1=a; out=f'{SEG}/p{pi:02d}{"_fb" if FB else ""}.mkv'
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-threads','1',out],stdin=subprocess.PIPE); prev=None
    for k in range(k0,k1):
        f0,f1,key,o,i=SHOTS[k]; ult=None; seco=key in('CARD','CENA','FIM') or 'fi' in o or 'seco' in o
        for j,f in enumerate(gera(k)):
            ult=f
            if prev is not None and j<XF and not seco: f=cv2.addWeighted(f,(j+1)/(XF+1),prev,1-(j+1)/(XF+1),0)
            f=grao(f,f0+j) if key not in('CENA','FIM') else f.copy(); textos(f,(f0+j)/FPS); enc.stdin.write(f.tobytes())
        prev=ult; print('plano',k,key,flush=True); [_c.pop(x) for x in list(_c) if x[0]=='l' and len(_c)>40]
    enc.stdin.close(); assert enc.wait()==0; return out
if __name__=='__main__':
    if sys.argv[1]=='lista': [print(k,s[0],s[1],round((s[1]-s[0])/30,2),s[2],s[4]) for k,s in enumerate(SHOTS)]; print(TOTAL); sys.exit()
    if sys.argv[1]=='stills':
        ks=[int(x) for x in sys.argv[2:]] or [k for k,s in enumerate(SHOTS) if s[2]!='CENA']; Fs=[]
        for k in ks:
            f0,f1=SHOTS[k][:2]; al=int((f1-f0)*.62)
            for j,f in enumerate(gera(k)):
                if j==al: f=f.copy(); textos(f,(f0+j)/FPS); f=cv2.resize(f,(256,144),interpolation=cv2.INTER_AREA); cv2.putText(f,f'{k}',(4,14),0,.45,(255,255,0),1); Fs.append(f); break
        n=8; Fs+=[Fs[0]*0]*(-len(Fs)%n); cv2.imwrite(B+'/stills.jpg',np.vstack([np.hstack(Fs[i:i+n]) for i in range(0,len(Fs),n)])[:,:,::-1],[1,85]); print(TOTAL)
    else:
        ini=[0]+[k+1 for k,s in enumerate(SHOTS) if s[2]=='CARD']+[len(SHOTS)-1,len(SHOTS)]; P=[(i,a,b) for i,(a,b) in enumerate(zip(ini,ini[1:])) if b>a]
        if FB: parte(P[-1])
        elif len(sys.argv)>2: parte(P[int(sys.argv[2])])
        else:
            with Pool(2) as p: outs=p.map(parte,sorted(P,key=lambda x:x[1]-x[2]),chunksize=1)
        print('OK',TOTAL)
