# montagem do video inteiro. python3 monta_filme.py segs [i/n] | audio | final     retoma: cada plano vira um arquivo em /tmp/l3/seg
import sys,os,json,subprocess,wave,numpy as np
import filme as F
from roteiro_fonte import CAPS
D=F.D; R=os.environ.get('RENDER','/tmp/l3/film'); SG='/tmp/l3/seg'; W,H,FPS=1920,1080,30; SR=48000; N=round(F.FIM*FPS); FIMV=N/FPS
FF=['ffmpeg','-v','error','-y']; COR=['-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv']
q0=lambda t:int(np.ceil(t*FPS-1e-6))
def segs(fatia='0/1'):
    import cv2,compoe_base as B; from PIL import Image,ImageDraw,ImageFilter
    cv2.setNumThreads(1); os.makedirs(SG,exist_ok=True); k,n=map(int,fatia.split('/')); yy,xx=np.mgrid[0:H,0:W]; vin=np.clip(255*(1-.34*(((xx/W-.5)*1.45)**2+((yy/H-.5)*1.5)**2)),0,255).astype(np.uint8); vin=np.dstack([vin]*3)
    ET=[(B.cartao(a,b),x,y) for a,b,x,y in F.etiquetas()+[list(e) for e in F.EXTRA]]
    def capitulo(t):
        a,_,b=t.partition(': '); peq,gr=(a,b[:1].upper()+b[1:]) if b else ('Por último',a); f,g=B.F('Bold',92),B.F('Medium',42); d=ImageDraw.Draw(Image.new('L',(1,1))); w=int(max(d.textlength(gr,f),d.textlength(peq,g)))+150; h=250; im=Image.new('RGBA',(w+80,h+80),(0,0,0,0)); s=Image.new('L',im.size,0); ImageDraw.Draw(s).rectangle((48,52,w+48,h+52),fill=150); im.putalpha(s.filter(ImageFilter.GaussianBlur(12)))
        d=ImageDraw.Draw(im); d.rectangle((40,40,w+40,h+40),fill=(247,239,221,255)); d.rectangle((40,40,58,h+40),fill=(226,88,28,255)); d.text((116,72),peq,font=g,fill=(200,78,26)); d.text((112,128),gr,font=f,fill=(28,38,52)); return np.array(im.rotate(-1.6,resample=Image.BICUBIC,expand=True))
    CC=[(capitulo(t),a,b) for t,(a,b) in zip(CAPS[1:],F.CARTAO)]; fx={}
    for i,sh in enumerate(F.SH):
        if i%n!=k: continue
        out=f'{SG}/s{i:03d}.mp4'; q=sh['plano']
        if os.path.exists(out): continue
        if not os.path.exists(f'{R}/{q}/ok'): print('falta render',q); continue
        inf=json.load(open(f'{R}/{q}/info.json')); bs=cv2.imread(f'{R}/{q}/base.png')[...,::-1].copy(); IW,IH=inf['nat']; ez=inf['res'][0]/IW; uf=None; a,b=sh['a'],sh['b']; n0,n1=q0(a),(q0(b) if i+1<len(F.SH) else N); fo=sh['foco']; rg=np.random.default_rng(i); vela=1.
        p=subprocess.Popen(FF+['-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-crf','12','-g','30',*COR,'-video_track_timescale','15360',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for m in range(n0,n1):
            t=m/FPS; j=inf['mapa'][str(F.anim(sh,max(t,a+1e-5)))]
            if j!=uf: r=inf['regiao']; g=cv2.imread(f'{R}/{q}/f{j:04d}.png')[...,::-1]; bs[r[1]:r[1]+g.shape[0],r[0]:r[0]+g.shape[1]]=g; uf=j
            u=(t-a)/(b-a); u=u if q in('sozinho','final') else 1-(1-u)**2.2 if q=='multidao' else B.ease(u); cx,cy,w=[x+(y-x)*u for x,y in zip(sh['c0'],sh['c1'])]; w=min(w,IW,IH*16/9); h=w*9/16; cx=min(max(cx,w/2),IW-w/2); cy=min(max(cy,h/2),IH-h/2); z=W/(w*ez); X0,Y0=(cx-w/2)*ez,(cy-h/2)*ez
            fl=cv2.INTER_CUBIC if z>=1 else cv2.INTER_AREA
            if z<1: im=cv2.resize(cv2.getRectSubPix(bs,(int(round(w*ez)),int(round(h*ez))),(X0+w*ez/2-.5,Y0+h*ez/2-.5)),(W,H),interpolation=cv2.INTER_AREA) if z<.75 else cv2.warpAffine(bs,np.float32([[z,0,-X0*z],[0,z,-Y0*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            else: im=cv2.warpAffine(bs,np.float32([[z,0,-X0*z],[0,z,-Y0*z]]),(W,H),flags=fl,borderMode=cv2.BORDER_REPLICATE)
            if fo not in fx: fx[fo]=(255*np.clip((np.abs(np.linspace(0,1,H)-fo[0])-fo[1])/.22,0,1)).astype(np.uint8)
            pq=cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA); br=cv2.resize(cv2.GaussianBlur(pq,(0,0),2.4),(W,H),interpolation=cv2.INTER_LINEAR); mk=fx[fo]
            for y0,y1 in((0,int(H*max(0,fo[0]-fo[1]))+1),(int(H*min(1,fo[0]+fo[1])),H)):
                if y1>y0: mm=mk[y0:y1,None,None].astype(np.uint16); im[y0:y1]=((br[y0:y1].astype(np.uint16)*mm+im[y0:y1].astype(np.uint16)*(255-mm))//255).astype(np.uint8)
            if sh['vela']==1: vela+=.25*(1+rg.normal(0,.05)-vela)
            im=cv2.multiply(im,vin,scale=(vela if sh['vela']==1 else 1.06)/255)
            for c,x,y in CC:
                if x<=t<y:
                    v=B.ease((t-x)/.35)*(1 if y-t>.02 else 0); e=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),5),(W,H)); im=cv2.addWeighted(im,1-v,e,.42*v,0); v2=B.ease((t-x-.05)/.4); B.cola(im,c,(W-c.shape[1])/2,(H-c.shape[0])/2+130*(1-v2),v2)
            for c,x,y in ET:
                if x<=t<y: v=B.ease((t-x)/.3)*B.ease((y-t)/.2); B.cola(im,c,96-30*(1-v),H-c.shape[0]-84,v)
            if FIMV-t<.7: im=cv2.convertScaleAbs(im,alpha=max(0,(FIMV-t-.05)/.65))
            p.stdin.write(im.tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace(out+'.tmp.mp4',out); print('seg',i,q,n1-n0,flush=True)
def le(p,c=1): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac',str(c),'-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,c)
def lufs(x):
    import re; r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128=peak=true','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()[-900:]; return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
def voz_en():
    import hashlib; sys.path.insert(0,'/home/claude/pipo-canal/kit'); import asyncio,time,importlib.util as IU; sp_=IU.spec_from_file_location('voz_l3',D+'/voz.py'); VZ=IU.module_from_spec(sp_); sp_.loader.exec_module(VZ); J=json.load(open(D+'/roteiro_en.json')); C='/tmp/l3/en'; os.makedirs(C,exist_ok=True); out=[]; ap=[]; T=F.T
    FINAL=["If you liked it, hit like.","Follow PipoPop.","And comment:","What should we cover next?"]
    for i,t in enumerate(J['lines']+FINAL):
        k=f'{C}/{hashlib.md5((t+J["rate"]).encode()).hexdigest()}.mp3'
        for n in range(8):
            if os.path.exists(k): break
            try: ws=asyncio.run(VZ.um(t,J['voice'],J['rate'],J['pitch'],'+0%')); os.replace(VZ.C+'/ltmp%d.mp3'%os.getpid(),k); json.dump(ws,open(k+'.json','w'))
            except Exception as e: print('espera',type(e).__name__,flush=True); time.sleep(4*(n+1))
        x=le(k)[:,0]; on=np.where(np.abs(x)>.01)[0]; x=x[max(0,on[0]-900):on[-1]+5000]
        if i<len(T): jan=(T[i+1]['start'] if i+1<len(T) else F.FIM-.6)-T[i]['start']-.10
        else: jan=FJ[i-len(T)]
        v=len(x)/SR/jan
        if v>1:
            v=min(v,1.3); x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'atempo={v:.4f}','-f','f32le','-'],input=x.tobytes(),capture_output=True).stdout,np.float32); ap.append((i,round(v,2),round(len(x)/SR-jan,2)))
        out.append(x)
    print('EN aceleradas:',[a for a in ap if a[1]>1.12],'estouram:',[a for a in ap if a[2]>.02]); return out
FJ=[]
def audio():
    import trilha as TR; from scipy.ndimage import uniform_filter1d as media
    bg=np.load('/tmp/l3/fundo_filme.npy'); n=int(FIMV*SR); bg=bg[:n]; bg=np.pad(bg,((0,n-len(bg)),(0,0)))
    sys.path.insert(0,'/home/claude/cena_final_longo'); import final_longo as FL,som as S; cena=FL.Cena('3d',False,11.0); FJ[:]=[(cena.ps[i+1][0] if i<3 else cena.ps[i][1]+1.2)-cena.ps[i][0]-.05 for i in range(4)]
    en=voz_en(); fin={'pt':'/home/claude/cena_final_longo/final_3d_som.wav','en':'/tmp/l3/final_en.wav'}; fl=cena.falas; cena.falas=[(a,en[len(F.T)+i].astype(float),c) for i,(a,_,c) in enumerate(fl)]; cena.ps=[(cena.ps[i][0],cena.ps[i][0]+len(en[len(F.T)+i])/SR) for i in range(4)]; S.mixa(cena,fin['en'])
    if os.path.exists('/tmp/l3/final_3d_fb.mp4'): fin['fb']='/tmp/l3/final_3d_fb.mp4'
    ambiente=TR.filt(np.random.default_rng(1).normal(0,1,(n,2)),700); ambiente=(ambiente/ambiente.std()*10**(-60/20)).astype(np.float32)
    for lg in('pt','en'):
        V=np.zeros(n)
        for i,l in enumerate(F.T): y=(le(f'/tmp/l3/work/aud/l{i}.wav')[:,0] if lg=='pt' else en[i]).astype(float); y=TR.filt(y,75,'high'); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.115; q=int(l['start']*SR); V[q:q+len(y)]+=y[:n-q]
        V=np.tanh(V*1.4)/1.4; act=media(np.clip(media(np.abs(V),SR//6)/.015,0,1),int(.22*SR)); M=.84*bg*(1-.46*act)[:,None].astype(np.float32)+ambiente; X=(V[:,None]+M).astype(np.float32); g=10**((-14-lufs(X)[0])/20); fa=act>.7; print(lg,'voz sobre o fundo dB',round(10*np.log10((V[fa]**2).mean()/(M[fa]**2).mean()),1))
        if lg=='pt': np.save('/tmp/l3/voz_pt.npy',(V*g).astype(np.float32))
        subprocess.run(FF+['-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={g},alimiter=limit=0.70:attack=2:release=90:level=0','-c:a','pcm_s16le',f'/tmp/l3/corpo_{lg}.wav'],input=X.tobytes(),check=True); C=le(f'/tmp/l3/corpo_{lg}.wav',2)
        for vs in((lg,'fb') if lg=='pt' else (lg,)):
            if vs not in fin: continue
            Y=np.concatenate([C[:n],np.pad(le(fin[vs],2)[:11*SR],((0,0),(0,0)))]); Y=np.pad(Y,((0,max(0,n+11*SR-len(Y))),(0,0))); subprocess.run(FF+['-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','aresample=192000,alimiter=limit=0.66:attack=1.5:release=60:level=0,aresample=48000','-ar',str(SR),'-c:a','pcm_s16le',f'/tmp/l3/mix_{vs}.wav'],input=Y.astype(np.float32).tobytes(),check=True); print(vs,'LUFS e pico',lufs(le(f'/tmp/l3/mix_{vs}.wav',2)),len(Y)/SR,flush=True)
    subprocess.run(FF+['-i','/tmp/l3/mix_en.wav','-b:a','160k',D+'/faixa_en.mp3'],check=True)
def final():
    fal=[i for i in range(len(F.SH)) if not os.path.exists(f'{SG}/s{i:03d}.mp4')]; assert not fal,fal
    for vs,arq,fim in(('pt','upload.mp4','/home/claude/cena_final_longo/final_3d.mp4'),('fb','upload_fb.mp4','/tmp/l3/final_3d_fb.mp4')):
        if not os.path.exists(fim) or not os.path.exists(f'/tmp/l3/mix_{vs}.wav'): print('sem',vs); continue
        z=f'{SG}/fim_{vs}.mp4'; os.path.exists(z) or subprocess.run(FF+['-i',fim,'-an','-r','30','-frames:v','330','-c:v','libx264','-preset','veryfast','-crf','12','-g','30',*COR,'-video_track_timescale','15360',z],check=True)
        open(f'/tmp/l3/l_{vs}.txt','w').write(''.join(f"file '{SG}/s{i:03d}.mp4'\n" for i in range(len(F.SH)))+f"file '{z}'\n"); dur=FIMV+11; kb=int(91.5e6*8/dur/1000)-116
        for ps in(1,2): subprocess.run(FF+['-f','concat','-safe','0','-i',f'/tmp/l3/l_{vs}.txt']+(['-i',f'/tmp/l3/mix_{vs}.wav','-map','0:v','-map','1:a','-c:a','aac','-b:a','128k'] if ps==2 else ['-an'])+['-c:v','libx264','-preset','medium','-b:v',f'{kb}k','-maxrate','3200k','-bufsize','6400k','-g','60','-profile:v','high',*COR,'-pass',str(ps),'-passlogfile',f'/tmp/l3/p_{vs}']+(['-movflags','+faststart','-t',f'{dur:.3f}',D+'/'+arq] if ps==2 else ['-f','null','-']),check=True)
        print(arq,os.path.getsize(D+'/'+arq)/1e6,flush=True)
if __name__=='__main__': {'segs':segs,'audio':audio,'final':final}[sys.argv[1]](*sys.argv[2:])
