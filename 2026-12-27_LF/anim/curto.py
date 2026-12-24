# Shorts verticais do longo: python3 curto.py k1|k4 [som|tudo]. Quadros em $ANIM; saida nas pastas de corte da fila
import os,sys,json,subprocess,shutil,wave
import numpy as np,cv2
AQ=os.path.dirname(os.path.abspath(__file__)); LF=os.path.dirname(AQ); FILA=os.path.dirname(LF); REPO=os.path.dirname(FILA); SR=48000
Q=sys.argv[1]
C=dict(k1=dict(pasta='2026-12-27_K1',abre=('Dez dias já sumiram do calendário.',(740,797)),corpo=(0,863),fala='Curta e siga o PipoPop pra mais histórias assim.',fala_fb='Siga o PipoPop pra mais histórias assim.'),
       k4=dict(pasta='2026-12-29_K1',abre=('Já existiu um ano com 445 dias.',(7046,7165)),corpo=(6465,7368),fala='Curta e siga o PipoPop pra mais histórias assim.',fala_fb='Siga o PipoPop pra mais histórias assim.'))[Q]
W=f'/tmp/lf/curto_{Q}'; P=f'{FILA}/{C["pasta"]}'; os.makedirs(W,exist_ok=True); os.makedirs(P,exist_ok=True)
def ler(p,a=0,d=None):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout; return np.frombuffer(b,np.float32).reshape(-1,2).copy()
def voz(t):
    _a=sys.argv; sys.argv=['x']; sys.path.insert(0,LF); import voz as V; sys.argv=_a; y,ws=V.fala(t,.4); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; return np.tanh(y*1.5)/1.5*.8,ws
def som():
    ya,wa=voz(C['abre'][0]); ini=.10; na=round((ini+len(ya)/SR+.22)*30); a,b=C['corpo']; T=dict(abre=na,corpo=b-a,final=90,palavras=[[w,ini+x,d] for w,x,d in wa])
    env=lambda n,i=.02,o=.05:np.minimum(1,np.minimum(np.arange(n)/(i*SR),(n-np.arange(n))/(o*SR)))[:,None]
    v=[]; f0=C['abre'][1][0]/30
    for fb in(0,1):
        x=ler('/tmp/lf/fundo.wav',f0,na/30)*.9; x=x[:round(na/30*SR)]; x=np.pad(x,((0,round(na/30*SR)-len(x)),(0,0)))*env(round(na/30*SR),.03,.12); s=int(ini*SR); x[s:s+len(ya)]+=ya[:len(x)-s,None]
        c=ler('/tmp/lf/final_pt.wav',a/30,(b-a)/30)[:round((b-a)/30*SR)]; c*=env(len(c),.03,.05)
        yf,_=voz(C['fala_fb' if fb else 'fala']); assert len(yf)/SR<2.95,len(yf)/SR; z=ler('/tmp/lf/fundo.wav',b/30+1.2,3)[:3*SR]*.8*env(3*SR,.10,.5); z[int(.08*SR):int(.08*SR)+len(yf)]+=yf[:3*SR-int(.08*SR),None]
        m=np.concatenate([x,c,z]); g=ler(REPO+'/assets/som/pipo_tum_pim.wav'); m[:len(g)]+=g*.55; n=f'{W}/som{"_fb" if fb else ""}'
        cru=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-',n+'_cru.wav'],stdin=subprocess.PIPE); cru.communicate(m.astype(np.float32).tobytes())
        r=subprocess.run(['ffmpeg','-hide_banner','-i',n+'_cru.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(r[r.rindex('{'):r.rindex('}')+1]); gan=min(-14-float(j['input_i']),12)
        subprocess.run(['ffmpeg','-v','error','-y','-i',n+'_cru.wav','-af',f'volume={gan}dB,alimiter=limit=.87:level=false','-ar','48000',n+'.wav'],check=True); v.append(gan)
    json.dump(T,open(W+'/tempos.json','w')); print('som',T['abre'],[(w,round(x,2)) for w,x,_ in T['palavras']],v)
def abre445(A,j,n):   # o 445 ja enorme no quadro 0: plano assentado do corredor (7139 a 7164, ida e volta), aproximado no 2D e recuando
    k=j%50; f=7139+(k if k<=25 else 50-k); im=A.quadro(f,'v'); u=j/(n-1); z=1.62-.30*(1-(1-u)**2.2)+.10*max(0,1-j/5); M=np.float32([[z,0,540-540*z],[0,z,880-CY*z]]); return A.grao_v(cv2.warpAffine(im,M,(1080,1920),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT),j)
CY=960
def video():
    import filme_anim as A; T=json.load(open(W+'/tempos.json')); a,b=C['corpo']; fa,fb_=C['abre'][1]; n=T['abre']
    ent=lambda p:subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','12','-preset','fast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',p],stdin=subprocess.PIPE)
    if not os.path.exists(W+'/corpo.ok'):
        e=ent(W+'/corpo.mp4'); red=lambda im:cv2.resize(im,(720,1280),interpolation=cv2.INTER_AREA).tobytes(); L0=A.R.LEG[:]
        for j in range(n):   # abertura: trecho mais forte, com legenda propria
            f=min(fb_-1,fa+j); im=A.grao_v(A.quadro(f,'v'),f+j) if Q=='k1' else abre445(A,j,n); A.R.cola(im,A.R.mem('ab',lambda:A.leg_v(C['abre'][0],C.get('y_abre',1450))),1 if Q=='k4' else min(1,(j+1)/4)); e.stdin.write(red(im))
        for f in range(a,b): e.stdin.write(red(A.pronto_v(f)))
        e.stdin.close(); assert e.wait()==0; open(W+'/corpo.ok','w').close()
    sys.path.insert(0,REPO+'/kit2d'); import cena_final_v2 as F
    for fb in(0,1):
        s='_fb' if fb else ''; fr=F.monta2(dict(tema='historia',estilo='charmosa',produto=None,tela='Siga o PipoPop' if fb else 'Curta e siga',fala=C['fala_fb' if fb else 'fala']),3.0); assert len(fr)==90; e=ent(f'{W}/final{s}.mp4'); [e.stdin.write(cv2.resize(x,(720,1280)).tobytes()) for x in fr]; e.stdin.close(); e.wait()
        D=P if not fb else W+'/fb'; os.makedirs(D,exist_ok=True); open(W+'/l.txt','w').write(f"file '{W}/corpo.mp4'\nfile '{W}/final{s}.mp4'\n")
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/l.txt','-i',f'{W}/som{s}.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','112k','-shortest','-movflags','+faststart',D+'/upload.mp4'],check=True)
        json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(D+'/som_pipo.json','w')); subprocess.run([sys.executable,REPO+'/kit/marca_eco.py',D],check=True)
        for x in('upload_sem_marca.mp4','upload_antes_cena_final.mp4'):
            if os.path.exists(D+'/'+x): os.remove(D+'/'+x)
        if not fb: shutil.copy(f'{W}/final.mp4',P+'/cena_final.mp4')
    shutil.copy(W+'/fb/upload.mp4',P+'/upload_fb.mp4'); print('OK',P,T)
som() if 'video' not in sys.argv else None
if 'som' not in sys.argv: video()
