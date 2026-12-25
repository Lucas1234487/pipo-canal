# Shorts do longo: python3 curto.py calendarios|samoa|datas [som]. Imagem de /tmp/ld30/cena/*_v.mkv, som de final_pt.wav e final_en.wav.
# upload.mp4 e upload_fb.mp4 = 720x1280 no limite do kit; upload_hd.mp4 e upload_fb_hd.mp4 = 1080x1920, para publicar com qualidade
import os,sys,json,subprocess,shutil
import numpy as np,cv2
LF=os.path.dirname(os.path.abspath(__file__)); FILA=os.path.dirname(LF); REPO=os.path.dirname(FILA); SR=48000; B='/tmp/ld30'; Q=sys.argv[1]; SO='som' in sys.argv; sys.argv=['x']; sys.path[:0]=[LF,REPO+'/kit']
from roteiro_fonte import CENAS,CURTOS; import voz as VZ, render as V
from PIL import Image,ImageDraw,ImageFont
FIMC=dict(calendarios=35.4,samoa=36.85,datas=32.4)[Q]; DEST=dict(calendarios='2019 etiópia calendário jesus sete oito doze trinta treze cinco seis empate',samoa='samoa quinta sábado sexta linha dois dias meia-noite dezembro nunca chegou recebeu nova zelândia',datas='três datas sete oito brasília amanhã ontem hoje kiritimati samoa americana cai')[Q].split()
pasta,fala,fala_fb=CURTOS[Q]; P=f'{FILA}/{pasta}'; W=f'{B}/curto_{Q}'; os.makedirs(W,exist_ok=True); os.makedirs(P,exist_ok=True); a,b=CENAS[Q]; T0=V.bounds[a]; NB=round(FIMC*30); D=NB/30
sh=lambda *c:subprocess.run([str(x) for x in c],check=True)
def ler(p,a=0,d=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
def som():
    env=lambda n,i,o:np.minimum(1,np.minimum(np.arange(n)/(i*SR),(n-np.arange(n))/(o*SR)))[:,None]; n0=round(D*SR); tp=ler(REPO+'/assets/som/pipo_tum_pim.wav')
    for nome,fin,ff in (('pt','final_pt',fala),('fb','final_pt',fala_fb),('en','final_en','en/curto.wav')):
        c=ler(f'{B}/{fin}.wav',T0,D)[:n0]; c=np.pad(c,((0,n0-len(c)),(0,0)))*env(n0,.004,.06)
        if nome=='en': y=ler(f'{B}/{ff}').mean(1)
        else: y,_=VZ.fala(ff,.3)
        y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; y=np.tanh(y*1.5)/1.5*1.6; assert len(y)/SR<2.9,len(y)/SR
        z=ler(f'{B}/fundo.wav',V.CARDS[0][0]-9 if Q!='datas' else V.TOTAL-9,3)[:3*SR]*1.1*env(3*SR,.1,.5); s=int(.08*SR); z[s:s+len(y)]+=y[:3*SR-s,None]; m=np.concatenate([c,z]); m[:len(tp)]+=tp*.5; n=f'{W}/som_{nome}'
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-',n+'_cru.wav'],input=m.astype(np.float32).tobytes(),check=True)
        r=subprocess.run(['ffmpeg','-hide_banner','-i',n+'_cru.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; g=-14-float(r.rsplit('I:',1)[1].split('LUFS')[0]); sh('ffmpeg','-v','error','-y','-i',n+'_cru.wav','-af',f'volume={g:.2f}dB,alimiter=limit=.80:level=false',*(['-b:a','160k',P+'/faixa_en.mp3'] if nome=='en' else [n+'.wav'])); print(nome,round(g,2),round(len(m)/SR,2))
som()
if SO: sys.exit()
# legendas em grupos curtos, com os números em algarismos
NUM=dict(calendarios=[('dois mil e dezenove','2019'),('trezentos e sessenta e cinco','365'),('trinta e um','31'),('vinte e oito','28'),('trinta','30')],samoa=[('dois mil e onze','2011'),('trinta','30')],datas=[])[Q]
def junta(L):
    o=[]; i=0
    while i<len(L):
        for f,n in NUM:
            k=len(f.split())
            if ' '.join(x[0].lower().strip('.,:') for x in L[i:i+k])==f: u=L[i+k-1]; o.append((n+(u[0][-1] if u[0][-1] in '.,:' else ''),L[i][1],u[1]+u[2]-L[i][1])); i+=k; break
        else: o.append(L[i]); i+=1
    return o
G=[]
for i in range(a,b+1):
    g=[]
    toks=V.RL[i]['text'].split(); ws=V.L[i]['words']; toks=toks if len(toks)==len(ws) else [w[0] for w in ws]
    for w,s,d in junta([(w,x[1],x[2]) for w,x in zip(toks,ws)]):
        n=len(' '.join(x[0] for x in g))+len(w)+1
        if g and (n>19 or len(g)>=4): G.append(g); g=[]
        g.append((w,s-T0,d))
        if w[-1] in '.,:?!': G.append(g); g=[]
    if g: G.append(g)
LEG=[[g[0][1]-.04,g[-1][1]+g[-1][2]+.14,' '.join(x[0] for x in g).strip('.,:')] for g in G]
for x,y in zip(LEG,LEG[1:]): x[1]=min(x[1],y[0])
def placa(t):
    f=ImageFont.truetype(REPO+'/testes/estilo_estampa/fontes/Archivo.ttf',72); f.set_variation_by_axes([900,105]); ps=t.upper().split(); sp=f.getlength(' '); w=int(sum(f.getlength(p) for p in ps)+sp*(len(ps)-1))+56; im=Image.new('RGB',(w,114),(16,14,20)); d=ImageDraw.Draw(im); d.rectangle((0,0,w-1,113),outline=(250,240,214),width=5); x=28
    for p in ps: d.text((x,57),p,font=f,fill=(255,208,0) if p.strip('.,:?!').lower() in DEST or p[0].isdigit() else (250,240,214),anchor='lm'); x+=f.getlength(p)+sp
    a=np.array(im); return a if w<=960 else cv2.resize(a,(960,int(114*960/w)),interpolation=cv2.INTER_AREA)
C={}
enc=lambda p:subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','13','-preset','veryfast','-pix_fmt','yuv420p',p],stdin=subprocess.PIPE)
d=subprocess.Popen(['ffmpeg','-v','error','-i',f'{B}/cena/{Q}_v.mkv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); e=enc(W+'/corpo.mkv'); Y=1590
for j in range(NB):
    im=np.frombuffer(d.stdout.read(1080*1920*3),np.uint8).reshape(1920,1080,3).copy(); t=j/30
    for x,y,s in LEG:
        if x<=t<y: q=C.setdefault(s,placa(s)); k=1+.12*np.exp(-(t-x)*14); q=cv2.resize(q,None,fx=k,fy=k) if k>1.01 else q; q=q[:,max(0,(q.shape[1]-1080)//2):][:,:1080]; h,w=q.shape[:2]; im[Y-h//2:Y-h//2+h,540-w//2:540-w//2+w]=q; break
    e.stdin.write(im.tobytes())
d.stdout.close(); d.kill(); d.wait(); e.stdin.close(); assert e.wait()==0
sys.path.insert(0,REPO+'/kit2d'); import cena_final_v2 as F
MARCA=REPO+'/assets/marca/marca_animada_eco.webm'
for fb in(0,1):
    s='_fb' if fb else ''; fr=F.monta2(dict(tema='historia',estilo='charmosa',produto=None,tela='Siga o PipoPop' if fb else 'Curta e siga',fala=fala_fb if fb else fala),3.0); e=enc(f'{W}/final{s}.mkv'); [e.stdin.write(cv2.resize(x,(1080,1920),interpolation=cv2.INTER_CUBIC).tobytes()) for x in fr[:90]]; e.stdin.close(); e.wait()
    open(W+f'/l{s}.txt','w').write(f"file '{W}/corpo.mkv'\nfile '{W}/final{s}.mkv'\n"); au=f'{W}/som_{"fb" if fb else "pt"}.wav'; dur=D+3; col=['-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart']
    base=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+f'/l{s}.txt','-c:v','libvpx-vp9','-i',MARCA,'-i',au]; fc=lambda sc:f'[1]scale=210:-1[m];[0][m]overlay=W-w-33:177:eof_action=pass{sc}[v]'
    sh(*base,'-filter_complex',fc(''),'-map','[v]','-map','2:a','-c:v','libx264','-preset','medium','-b:v','4800k','-maxrate','9000k','-bufsize','14000k','-c:a','aac','-b:a','160k','-t',dur,*col,f'{P}/upload{s}_hd.mp4')
    br=int((3.46e6*8/dur-88e3)/1000)
    for ps in('1','2'): sh('ffmpeg','-v','error','-y','-i',f'{P}/upload{s}_hd.mp4','-vf','scale=720:1280:flags=lanczos','-c:v','libx264','-preset','slow','-b:v',f'{br}k','-maxrate',f'{br*3}k','-bufsize',f'{br*6}k','-pass',ps,'-passlogfile',W+'/2p',*(['-an','-f','null','/dev/null'] if ps=='1' else ['-c:a','aac','-b:a','80k','-t',dur,*col,f'{P}/upload{s}.mp4']))
    if not fb: shutil.copy(f'{W}/final.mkv',W+'/cf.mkv'); sh('ffmpeg','-v','error','-y','-i',W+'/cf.mkv','-vf','scale=720:1280','-c:v','libx264','-crf','23',P+'/cena_final.mp4')
json.dump(dict(em=[0.0],asset='assets/som/pipo_tum_pim.wav',formato='9:16'),open(P+'/som_pipo.json','w')); json.dump(dict(em=0.0,lado_px=140,x=558,y=118,asset='assets/marca/marca_animada_eco.webm',bytes=os.path.getsize(P+'/upload.mp4')),open(P+'/marca_eco.json','w'))
print('OK',P,dur,[os.path.getsize(f'{P}/{x}')//1000 for x in('upload.mp4','upload_fb.mp4','upload_hd.mp4','upload_fb_hd.mp4')])
