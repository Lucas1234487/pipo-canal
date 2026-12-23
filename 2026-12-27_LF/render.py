# Montador do curta: python3 render.py stills [n...] | video. Midia em /tmp/lf/src, tempos em /tmp/lf/work/timing.json
import json,os,sys,subprocess,math
import numpy as np, cv2
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import marca_capitulo as MC, capitulos_marca as KM
from PIL import ImageDraw as _ID
_t=_ID.ImageDraw.text
def _tx(self,*a,**k): k.setdefault('features',['lnum']); return _t(self,*a,**k)   # algarismos alinhados
_ID.ImageDraw.text=_tx
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from multiprocessing import Pool
cv2.setNumThreads(1); Image.MAX_IMAGE_PIXELS=None
WD=os.path.dirname(os.path.abspath(__file__)); B='/tmp/lf'; S=B+'/src'; SEG=B+'/seg'; REPO=os.path.dirname(os.path.dirname(WD))
W,H,FPS=1920,804,30; BAR=138; XF=12
ns={}; exec(open(WD+'/edl.py').read(),ns); EDL=ns['EDL']
T=json.load(open(B+'/work/timing.json')); R=json.load(open(WD+'/roteiro.json')); L=T['lines']; RL=R['lines']; N=len(L)
if os.environ.get('FB'): RL[-1]=dict(RL[-1],text=R['fala_fb']); L[-1]=dict(T['fb'],start=L[-1]['start'],i=N_ if (N_:=N-1) else 0)
CAPS=["A noite de quatro de outubro","O ano que começava em março","Um muro na Hispânia","O ano da confusão","Onze minutos","Devolvam os nossos dias","Meia-noite"]
ROM=['','I','II','III','IV','V','VI']
CARD=3.6; TAIL=5.6; FB=bool(os.environ.get('FB')); EST=1.8
FIM=T['lines_fim']; TOTAL=round((FIM+TAIL)*FPS)/FPS
bounds=[0.0]+[L[i]['start']-.12 for i in range(1,N)]+[TOTAL]
SHOTS=[]; CARDS=[]   # (f0,f1,chave,op,fala)
for i in range(N):
    a,b=bounds[i],bounds[i+1]; card=i+1<N and RL[i+1]['cap']!=RL[i]['cap']
    if card: CARDS.append((b-CARD,b,RL[i+1]['cap'])); e=b-CARD
    else: e=b
    if i==50:   # estampa surpresa em corte seco: entra em "virou" e fica EST segundos
        v=next(q for w,q,d in L[i]['words'] if w.lower().startswith('virou')); c0,c1=EDL[i]
        for (x,y,k,o) in ((a,v,c0[0],c0[2]),(v,v+EST,'ESTAMPA',dict(fi=0)),(v+EST,e,c1[0],dict(c1[2],seco=1))): SHOTS.append((round(x*FPS),round(y*FPS),k,dict(o),i))
        continue
    ws=[x[1] for x in EDL[i]]; tot=sum(ws); t=a
    for j,(k,w,o) in enumerate(EDL[i]):
        o=dict(o); t2=t+(e-a)*w/tot
        if card and j==len(ws)-1: o['fo']=.7
        if i>0 and RL[i-1]['cap']!=RL[i]['cap'] and j==0: o['fi']=.9
        if i==0: o['fi']=.5
        if k=='FIM': o['fi']=0
        if i==N-2: o['fo']=.7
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
FD=B+'/fontes/'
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
TELAS=[]
GRANDE={'304 dias','355 dias','445 dias','11 minutos por ano','10 dias','VII · VIII · IX · X'}
for i,l in enumerate(RL):
    if 'tela' not in l: continue
    t=l['tela']; a=L[i]['start']+.35; b=min(a+5.0,bounds[i+1]-.25)
    if t['pt']=='10 dias': a=L[i]['start']; 
    if t['pt'] in ('William Hogarth',): b=a+3.0
    if t['pt']=='Teresa de Ávila': b=next(q[1] for q in SHOTS if q[2]=='r200117621')/FPS-.05; a=min(b-2.4,next(q for w,q,d in L[i]['words'] if w.startswith('Santa')))   # so sobre o retrato
    if t['pt']=='Jano': a+=.8
    if t['pt'] in('304 dias',): a+=3.2; b=bounds[i+1]-.2
    if t['pt']=='VII · VIII · IX · X': a+=1.6; b=bounds[i+1]-1.2
    if t['pt']=='1º de janeiro': a+=3.4; b=bounds[i+1]-.1
    if t['pt']=='Carlos IX': a+=4.6; b=a+4.8
    if t['pt']=='Júlio César': b=a+3.3
    if t['pt']=='Inter gravissimas': b=a+4
    if t['pt']=='Rússia, 1918': b=a+4
    TELAS.append((a,b,t['pt'],t.get('sub')))
def tela_im(t,sub):
    if t in GRANDE:
        def fn(d):
            sz=170 if len(t)<12 else 118
            d.text((W/2,H/2+50),t,font=corm(sz,500),fill=COR+(255,),anchor='ms')
            if sub: d.text((W/2,H/2+118),sub,font=corm(46,500,True),fill=COR+(225,),anchor='ms')
    else:
        def fn(d):
            y=H-(118 if sub else 70); d.text((112,y),t,font=corm(74,600),fill=COR+(255,),anchor='ls')
            if sub: d.text((115,y+56),sub,font=corm(43,500,True),fill=COR+(228,),anchor='ls')
    return camada(fn)
def cartao(cap):
    def fn(d):
        d.text((W/2,H/2-74),ROM[cap],font=corm(54,500),fill=(201,164,98,255),anchor='ms')
        d.line((W/2-46,H/2-38,W/2+46,H/2-38),fill=(201,164,98,170),width=2)
        d.text((W/2,H/2+50),CAPS[cap],font=corm(92,500),fill=COR+(255,),anchor='ms')
    return camada(fn,sombra=0)
def titulo():
    def fn(d):
        espacado(d,(W/2,H/2-4),'OS 10 DIAS',corm(128,500),16,COR+(255,),'m')
        espacado(d,(W/2,H/2+84),'QUE NUNCA EXISTIRAM',corm(62,500),13,COR+(240,),'m')
    return camada(fn,sombra=.8)
TIT=(L[7]['start']+L[7]['dur']+.7,bounds[8]-CARD-.2)
# legenda na faixa preta de baixo, 1 linha
LEG=[]
def corta(ws,mx=62):   # quebra equilibrada: prefere pontuacao perto do meio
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
    f=LATO(38)
    while f.getlength(t)>W*.9: f=LATO(f.size-1)
    im=Image.new('RGBA',(W,BAR),(0,0,0,0)); ImageDraw.Draw(im).text((W/2,62),t,font=f,fill=(226,220,206,255),anchor='mm'); return im
FECHO=(L[70]['start']-.1,bounds[71])
def fecho_im():
    return camada(lambda d:d.text((W/2,H/2+20),R['tela_final']['pt'],font=corm(80,500),fill=COR+(255,),anchor='ms'),sombra=.7)
def pipo_im(h):
    a=np.array(Image.open(REPO+'/assets/marca/avatar_pipo.png').convert('RGB')); hh,w=a.shape[:2]; m=np.zeros((hh+2,w+2),np.uint8)
    for x in range(0,w,40):
        for p in ((x,0),(x,hh-1),(0,min(x,hh-1)),(w-1,min(x,hh-1))):
            if not m[p[1]+1,p[0]+1]: cv2.floodFill(a.copy(),m,p,0,(4,4,4),(4,4,4),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    al=cv2.GaussianBlur(cv2.erode(255-m[1:-1,1:-1],np.ones((3,3),np.uint8)),(3,3),0); im=Image.fromarray(np.dstack([a,al]),'RGBA'); im=im.crop(im.getbbox())
    im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS); s=np.array(im); s[:,:,:3]=trata(s[:,:,:3].copy(),lut(.72),.8,np.full((im.height,im.width,3),255,np.uint8)); return Image.fromarray(s,'RGBA')
_c={}
def mem(k,fn):
    if k not in _c: _c[k]=fn()
    return _c[k]
def rampa(t,a,b,i=.6,o=.6): return max(0,min(1,(t-a)/i,(b-t)/o))
def textos(f,t):
    for a,b,x,s in TELAS:
        if a<=t<b:
            r=rampa(t,a,b)
            if x in GRANDE: cv2.convertScaleAbs(f,dst=f,alpha=1-.5*r)
            cola(f,mem('t'+x,lambda:tela_im(x,s)),r)
    if TIT[0]<=t<TIT[1]: cola(f,mem('tit',titulo),rampa(t,*TIT,1.0,.7))
    def pipo(al):
        p=mem('pipo',lambda:pipo_im(118)); q=Image.new('RGBA',(p.width+60,p.height+30),(0,0,0,0)); q.paste(p,(30,30))
        q=q.rotate(3.2*math.sin(t*2.6),Image.BICUBIC,center=(q.width/2,q.height)); im=Image.new('RGBA',(W,H),(0,0,0,0)); im.paste(q,(W-q.width-90,H-q.height-46)); cola(f,im,al)
    if t<2.4: pipo(rampa(t,-1,2.4,.1,.6)*.95)
    if t>FECHO[0]: cola(f,mem('fe',fecho_im),rampa(t,FECHO[0],FECHO[1]-.1,.6,.6))
def quadro(f,t):
    o=np.zeros((1080,W,3),np.uint8); o[BAR:BAR+H]=f
    for a,b,x in LEG:
        if a<=t<b: cola(o,mem('l'+x,lambda:leg_im(x)),min(1,(t-a)/.12+.2),BAR+H); break
    return o
def gera(k):
    f0,f1,key,o,i=SHOTS[k]; n=f1-f0
    if key in('CARD','FIM'):
        c=MC.Cartao(KM.FIM if key=='FIM' else dict(KM.CFG[o['cap']],titulo=CAPS[o['cap']]),W,H,corm,250 if key=='FIM' else 230)
        P=None
        if key=='FIM': g=lambda w:next(q for x,q,d in L[-1]['words'] if x.lower().startswith(w))-f0/FPS; P=([] if FB else [(g('curta'),'Curta')])+[(g('siga'),'Siga'),(g('conte'),'Sugira um tema')]
        for j in range(n): yield c.quadro(j/FPS,n/FPS,P)
        return
    if key=='ESTAMPA':
        q=cv2.cvtColor(cv2.imread(WD+'/estampa_cena_1920x1080.png'),cv2.COLOR_BGR2RGB)
        for j in range(n): z=1+.03*max(0,1-j/4); yield cv2.warpAffine(q,np.float32([[z,0,960*(1-z)],[0,z,540*(1-z)]]),(1920,1080))
        return
    p=path(key); art=p.endswith('.jpg'); lt=lut(o.get('g',1.0)*(1.13 if art else 1.03)); m=mascara(o); sat=o.get('sat',.80)
    for j,f in enumerate((foto if art else video)(p,o,n)):
        f=trata(f,lt,sat,m)
        al=1.0
        if 'fi' in o: al=min(al,(j+1)/(o['fi']*FPS))
        if 'fo' in o: al=min(al,(n-j)/(o['fo']*FPS))
        if i==N-1: al=min(al,(n-j)/45)
        yield cv2.convertScaleAbs(f,alpha=al) if al<1 else f
key_=lambda k:SHOTS[k][2]
def parte(a):
    pi,k0,k1=a; out=f'{SEG}/p{pi:02d}{"_fb" if FB else ""}.mkv'
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x1080','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','1',out],stdin=subprocess.PIPE)
    prev=None
    for k in range(k0,k1):
        f0,f1,key,o,i=SHOTS[k]; ult=None; seco=key=='CARD' or 'fi' in o or 'seco' in o
        for j,f in enumerate(gera(k)):
            ult=f
            if prev is not None and j<XF and not seco: f=cv2.addWeighted(f,(j+1)/(XF+1),prev,1-(j+1)/(XF+1),0)
            if key=='ESTAMPA': enc.stdin.write(f.tobytes()); continue
            f=grao(f,f0+j); t=(f0+j)/FPS; textos(f,t); enc.stdin.write(quadro(f,t).tobytes())
        prev=ult; print('plano',k,key,flush=True); [ _c.pop(x) for x in list(_c) if x[0]=='l' and len(_c)>30 ]
    enc.stdin.close(); enc.wait(); return out
if __name__=='__main__':
    if sys.argv[1]=='stills':
        ks=[int(x) for x in sys.argv[2:]] or range(len(SHOTS))
        def um(k):
            f0,f1=SHOTS[k][:2]; alvo={int((f1-f0)*.22):'a',int((f1-f0)*.8):'b'}; g=gera(k)
            for j,f in enumerate(g):
                if j in alvo:
                    f=f if key_(k)=='ESTAMPA' else (textos(g_:=grao(f,f0+j),(f0+j)/FPS),quadro(g_,(f0+j)/FPS))[1]; cv2.imwrite(f'{B}/still/{k:03d}{alvo[j]}.jpg',cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA)[:,:,::-1],[1,88])
        [um(k) for k in ks]
        print(len(SHOTS),TOTAL)
    else:
        # cortes de parte so em cartao ou fade, para nao perder fusao
        ini=[0]+[k+1 for k,s in enumerate(SHOTS) if s[2]=='CARD']+[len(SHOTS)-1,len(SHOTS)]
        P=[(i,a,b) for i,(a,b) in enumerate(zip(ini,ini[1:]))]
        if len(sys.argv)>2: print(parte(P[int(sys.argv[2])]),'OK'); sys.exit()   # refaz um segmento
        if FB: print(parte(P[-1]),'OK'); sys.exit()
        with Pool(2) as p: outs=p.map(parte,sorted(P,key=lambda x:x[1]-x[2]),chunksize=1)
        open(SEG+'/lista.txt','w').write(''.join(f"file '{o}'\n" for o in sorted(outs))); print('OK',TOTAL)
