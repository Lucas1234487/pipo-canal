import json,os,sys,subprocess,math,gc
import numpy as np, cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from multiprocessing import Pool
cv2.setNumThreads(1); Image.MAX_IMAGE_PIXELS=None
Wd='/home/claude/pipo-canal/fila/2026-12-23_LD'; S='/tmp/ld/src'; SEG='/tmp/ld/seg'; REPO='/home/claude/pipo-canal'
W,H,FPS=1920,1080,30
ns={}; exec(open('/tmp/ld/edl.py').read(),ns); EDL=ns['EDL']
T=json.load(open('/tmp/ld/work/timing.json')); R=json.load(open(Wd+'/roteiro.json'))
L=T['lines']; N=len(L)
TOTAL=round(T['total']*FPS)/FPS
bounds=[0.0]+[L[i]['start']-0.1 for i in range(1,N)]+[TOTAL]
SHOTS=[]  # (f0,f1,key,opts,line)
for i in range(N):
    a,b=bounds[i],bounds[i+1]; sh=EDL[i]; k=len(sh)
    for j,(key,o) in enumerate(sh):
        SHOTS.append((round((a+(b-a)*j/k)*FPS),round((a+(b-a)*(j+1)/k)*FPS),key,o,i))
def path(key):
    if key=='lro': return S+'/lro.png'
    for e in ('mp4','jpg'):
        p=f'{S}/{key}.{e}'
        if os.path.exists(p): return p
    raise KeyError(key)
def ease(x): return x*x*(3-2*x)

def photo_frames(p,o,n,idx):
    im=Image.open(p).convert('RGB')
    if o['m']=='contain':
        k=o.get('k',1.0); s=min(W/im.width,H/im.height)*k
        r=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
        can=Image.new('RGB',(W,H),(0,0,0)); can.paste(r,((W-r.width)//2,(H-r.height)//2)); im=can
    zz=o.get('z') or ((1.0,1.09) if idx%2==0 else (1.09,1.0))
    fa=o.get('f',(.5,.5)); fb=o.get('f2',fa)
    base=max(W/im.width,H/im.height)
    need=base*max(zz)
    if need<0.75:   # reduz antes para nao serrilhar
        q=need*1.25; im=im.resize((round(im.width*q),round(im.height*q)),Image.LANCZOS); base/=q
    a=np.asarray(im); h,w=a.shape[:2]
    for i in range(n):
        u=i/max(1,n-1)
        z=zz[0]+(zz[1]-zz[0])*u; sc=base*z
        fx=fa[0]+(fb[0]-fa[0])*ease(u); fy=fa[1]+(fb[1]-fa[1])*ease(u)
        vw,vh=W/sc,H/sc
        x0=min(max(fx*w-vw/2,0),max(0,w-vw)); y0=min(max(fy*h-vh/2,0),max(0,h-vh))
        M=np.float32([[sc,0,-x0*sc],[0,sc,-y0*sc]])
        yield cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_CUBIC if sc>1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)

def video_frames(p,o,n,idx):
    pr=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True)
    dur=float(pr.stdout); need=n/FPS
    s=max(0,min(o.get('s',0),dur-need-0.1))
    slow=1.0
    if dur<need+0.05: slow=min(1.6,(need+0.05)/dur); s=0
    vf=[]
    if 'crop' in o:
        x,y,cw,ch=o['crop']; vf.append(f'crop=iw*{cw}:ih*{ch}:iw*{x}:ih*{y}')
    if slow!=1.0: vf.append(f'setpts={slow:.4f}*PTS')
    vf.append(f'fps={FPS}')
    if 'tilt' in o:
        y0,y1=o['tilt']
        vf.append(f"scale={W}:-2:flags=bicubic,crop={W}:{H}:0:'ih*({y0}+({y1-y0})*n/{max(1,n-1)})',setsar=1")
    else: vf.append(f'scale={W}:{H}:force_original_aspect_ratio=increase:flags=bicubic,crop={W}:{H},setsar=1')
    pipe=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{s:.3f}','-i',p,'-vf',','.join(vf),'-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None; zz=o.get('zz')
    try:
     for i in range(n):
        b=pipe.stdout.read(W*H*3)
        if len(b)==W*H*3: last=np.frombuffer(b,np.uint8).reshape(H,W,3)
        f=last
        z=1.0+0.035*i/max(1,n-1)
        if zz: z=zz+0.05*i/max(1,n-1)
        M=np.float32([[z,0,(1-z)*W/2],[0,z,(1-z)*H/2]])
        yield cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    finally:
        pipe.stdout.close(); pipe.kill(); pipe.wait()

# ---- textos
FC=REPO+'/kit/Fredoka-700.ttf'
FT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def sprite(draw_fn,size):
    im=Image.new('RGBA',size,(0,0,0,0)); draw_fn(ImageDraw.Draw(im)); return im
CHUNKS=[]
for i,l in enumerate(L):
    cur=[]
    ws=l['words']
    for k,(w,s,d) in enumerate(ws):
        cur.append((w,s,d))
        txt=' '.join(x[0] for x in cur)
        nxt=ws[k+1][0] if k+1<len(ws) else ''
        if k+1==len(ws) or w[-1] in '.?!:' or len(txt)+len(nxt)+1>40 or (w[-1]==',' and len(txt)>24):
            CHUNKS.append(cur); cur=[]
for k,c in enumerate(CHUNKS):
    end=c[-1][1]+c[-1][2]+0.25
    if k+1<len(CHUNKS): end=min(end,CHUNKS[k+1][0][1])
    CHUNKS[k]=(c[0][1],end,c)
CY=int(H*0.875); _cc={}
def caption(ci,act):
    key=(ci,act)
    if key not in _cc:
        _cc.clear() if len(_cc)>60 else None
        toks=[w for w,_,_ in CHUNKS[ci][2]]; size=60
        while True:
            f=ImageFont.truetype(FC,size); sp=size*0.28
            ws=[f.getlength(t) for t in toks]; tot=sum(ws)+sp*(len(toks)-1)
            if tot<W*0.86: break
            size-=2
        def dr(d):
            x=(W-tot)/2
            for j,t in enumerate(toks):
                d.text((x,60),t,font=f,anchor='lm',stroke_width=7,stroke_fill='#101018',fill='#FFD23F' if j==act else '#FFFFFF'); x+=ws[j]+sp
        _cc[key]=sprite(dr,(W,120))
    return _cc[key]
TELAS=[]
for i,l in enumerate(R['lines']):
    if 'tela' not in l: continue
    t=l['tela']; a=L[i]['start']+0.3
    b=min(a+4.5,bounds[i+1]-0.15)
    if i==N-1: b=TOTAL
    TELAS.append((a,b,t['pt'],t.get('sub')))
def tela_sprite(txt,sub):
    size=92
    lines=[txt]
    if txt.startswith('A SEGUIR:'): lines=['A SEGUIR','POR QUE SEMPRE A MESMA CARA?']; size=72
    while max(ImageFont.truetype(FT,size).getlength(x) for x in lines)>W*0.88: size-=2
    f=ImageFont.truetype(FT,size); fs=ImageFont.truetype(FT,42)
    hh=int(size*1.3*len(lines))+(70 if sub else 0)+60
    def paint(d,fill,fill2,dy=0):
        y=20+size*0.6
        for x in lines: d.text((W/2,y+dy),x,font=f,anchor='mm',fill=fill); y+=size*1.25
        if sub: d.text((W/2,y-size*0.2+dy),sub,font=fs,anchor='mm',fill=fill2)
    sh=sprite(lambda d:paint(d,(0,0,0,255),(0,0,0,255),3),(W,hh))
    al=sh.split()[3].filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*0.8))
    base=Image.new('RGBA',(W,hh),(0,0,0,0)); base.putalpha(al)
    base.alpha_composite(sprite(lambda d:paint(d,(255,255,255,255),(235,235,235,255)),(W,hh)))
    return base
_tc={}
def blend(frame,spr,x,y,alpha=1.0):
    bb=spr.getbbox()
    if not bb or alpha<=0: return
    s=np.asarray(spr.crop(bb)); X,Y=x+bb[0],y+bb[1]; h,w=s.shape[:2]
    h=min(h,H-Y); w=min(w,W-X)
    if h<=0 or w<=0: return
    s=s[:h,:w]; a=(s[:,:,3:4].astype(np.float32)/255)*alpha
    roi=frame[Y:Y+h,X:X+w]
    frame[Y:Y+h,X:X+w]=(roi*(1-a)+s[:,:,:3]*a).astype(np.uint8)
def pipo_sprite():
    a=np.array(Image.open(REPO+'/assets/marca/avatar_pipo.png').convert('RGB'))
    h,w=a.shape[:2]; mask=np.zeros((h+2,w+2),np.uint8)
    for x in range(0,w,40):
        for p in ((x,0),(x,h-1),(0,min(x,h-1)),(w-1,min(x,h-1))):
            if not mask[p[1]+1,p[0]+1]:
                cv2.floodFill(a.copy(),mask,p,0,(4,4,4),(4,4,4),4|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    al=255-mask[1:-1,1:-1]
    al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(3,3),0)
    im=Image.fromarray(np.dstack([a,al]),'RGBA'); im=im.crop(im.getbbox())
    hh=210; return im.resize((round(im.width*hh/im.height),hh),Image.LANCZOS)

def overlay(f,t,pipo):
    for a,b,txt,sub in TELAS:
        if a<=t<b:
            if txt not in _tc: _tc[txt]=tela_sprite(txt,sub)
            al=min(1,(t-a)/0.25,(b-t)/0.25 if b<TOTAL else 1)
            blend(f,_tc[txt],0,{'NASCER DA TERRA':600,'1968 · 2026':600}.get(txt,70),al)
    for ci,(a,b,ws) in enumerate(CHUNKS):
        if a<=t<b:
            act=max([j for j,(_,s,_) in enumerate(ws) if s<=t] or [0])
            blend(f,caption(ci,act),0,CY-60); break
    if t<1.6:
        al=min(1,(1.6-t)/0.4); blend(f,pipo,W-pipo.width-60,690,al)
    if t>TOTAL-3.6:
        u=ease(min(1,(t-(TOTAL-3.6))/0.6))
        blend(f,pipo,int(W-(pipo.width+60)*u),690)

XF=8
def shot_gen(k):
    f0,f1,key,o,line=SHOTS[k]; p=path(key); n=f1-f0
    return (video_frames if p.endswith('.mp4') else photo_frames)(p,o,n,k)
def render_part(args):
    pi,k0,k1=args
    out=f'{SEG}/p{pi:02d}.mp4'
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-preset','medium','-crf','22','-maxrate','1320k','-bufsize','3000k','-pix_fmt','yuv420p','-threads','2','-g','90',out],stdin=subprocess.PIPE)
    pipo=pipo_sprite(); prev=None
    for k in range(k0,k1):
        f0=SHOTS[k][0]
        for i,fr in enumerate(shot_gen(k)):
            f=fr.copy()
            if prev is not None and i<XF:
                a=(i+1)/(XF+1); f=cv2.addWeighted(f,a,prev,1-a,0)
            clean=f.copy() if i==SHOTS[k][1]-f0-1 else None
            overlay(f,(f0+i)/FPS,pipo)
            enc.stdin.write(f.tobytes())
        prev=clean
        print('shot',k,SHOTS[k][2],flush=True)
    enc.stdin.close(); enc.wait()
    return out
if __name__=='__main__':
    if sys.argv[1]=='stills':
        os.makedirs('/tmp/ld/still',exist_ok=True); pipo=pipo_sprite()
        sel=[int(x) for x in sys.argv[2:]] or range(len(SHOTS))
        for k in sel:
            f0,f1=SHOTS[k][:2]; mid=(f1-f0)//2
            if os.path.exists(f'/tmp/ld/still/{k:03d}.jpg') and len(sys.argv)==2: continue
            g=shot_gen(k)
            for i,fr in enumerate(g):
                if i==mid:
                    f=fr.copy(); overlay(f,(f0+i)/FPS,pipo)
                    cv2.imwrite(f'/tmp/ld/still/{k:03d}.jpg',cv2.resize(f,(384,216),interpolation=cv2.INTER_AREA)[:,:,::-1]); break
            g.close()
            gc.collect()
        print(len(SHOTS))
    else:
        NP=10; per=math.ceil(len(SHOTS)/NP)
        parts=[(i,i*per,min((i+1)*per,len(SHOTS))) for i in range(NP) if i*per<len(SHOTS)]
        with Pool(2) as pool: outs=pool.map(render_part,parts,chunksize=1)
        open(SEG+'/list.txt','w').write(''.join(f"file '{o}'\n" for o in outs))
        print('OK')
