# Letreiros, retícula, pausa escura, trilha e golpes; junta em estampa3d.mp4
import glob,os,math,wave,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
AQ=os.path.dirname(os.path.abspath(__file__)); FPS=24; DUR=8.0; W,H=720,1280
def fonte(t,w=900,wd=100):
    f=ImageFont.truetype(f'{AQ}/Archivo.ttf',t)
    try: f.set_variation_by_axes([w,wd])
    except Exception: pass
    return f
def texto(d,txt,y,tam,cor,larg=660):
    f=fonte(tam)
    while d.textlength(txt,font=f)>larg: tam-=4; f=fonte(tam)
    d.text((W/2,y),txt,font=f,fill=cor,anchor='mm',stroke_width=max(4,tam//12),stroke_fill=(10,8,14))
AM=(255,208,0); CR=(250,240,214); VM=(255,90,31); RX=(150,125,255)
PALAVRAS=[(0,.75,'GRAVIDADE',RX),(.75,1.5,'PRESSÃO',VM),(2.0,2.9,'ESMAGA',RX),(3.55,4.5,'EMPURRA',VM),(6.6,8,'EMPATE',AM)]
LEGENDAS=[(0,1.5,'dentro do Sol, a luta não para'),(1.5,3.0,'a gravidade puxa pra dentro'),(3.0,5.0,'o gás quente empurra pra fora'),(5.0,6.3,'e se um dos dois vencer?'),(6.6,8,'é o empate que segura o Sol')]
reticula=Image.new('L',(W,H),0); rd=ImageDraw.Draw(reticula)
for y in range(0,H,7):
    for x in range((y//7%2)*3,W,7): rd.ellipse((x,y,x+2,y+2),fill=34)
os.makedirs('final',exist_ok=True)
N=int(FPS*DUR); assert len(glob.glob('quadros/q*.png'))==N,'faltam quadros'
for f in range(N):
    t=f/FPS; im=Image.open(f'quadros/q{f:04d}.png').convert('RGB'); im.paste((10,8,14),(0,0),reticula)
    if 5.0<=t<5.8: im=ImageEnhance.Brightness(im).enhance(.16 if t<5.65 else .16+.84*(t-5.65)/.15)
    d=ImageDraw.Draw(im)
    for a,b,p,c in PALAVRAS:
        if a<=t<b: texto(d,p,170,int(150*(1+.35*max(0,1-(t-a)*7))),c)
    for a,b,l in LEGENDAS:
        if a<=t<b: texto(d,l,1010,46,CR)
    d.text((26,H-30),'PIPOPOP  /  TESTE 3D',font=fonte(20,600),fill=CR,anchor='lm')
    im.save(f'final/q{f:04d}.png')
SR=44100; T=np.arange(int(SR*DUR))/SR; som=np.zeros_like(T); g=np.random.default_rng(3)
def poe(t0,x):
    i=int(t0*SR); n=min(len(x),len(som)-i); som[i:i+n]+=x[:n]
def bumbo(v=.6): t=np.arange(int(.22*SR))/SR; return v*np.sin(2*np.pi*(95*t-160*t*t))*np.exp(-t*16)
def chiado(v=.16): t=np.arange(int(.07*SR))/SR; return v*g.standard_normal(len(t))*np.exp(-t*70)
def baixo(fr,v=.22): t=np.arange(int(.23*SR))/SR; return v*np.sign(np.sin(2*np.pi*fr*t))*np.exp(-t*7)
def soco(v=.9):
    t=np.arange(int(.8*SR))/SR; r=np.convolve(g.standard_normal(len(t)),np.ones(24)/24,'same'); return v*(np.sin(2*np.pi*(70*t-25*t*t))*np.exp(-t*6)+2.2*r*np.exp(-t*7))
for i in range(int(DUR*4)):
    t0=i*.25
    if 5.0<=t0<5.75: continue
    if i%2==0: poe(t0,bumbo())
    poe(t0,chiado()); poe(t0,baixo([55,55,65.4,49][(i//8)%4]*(2 if i%4==3 else 1)))
for th,v in ((2.0,.85),(3.55,.9),(6.6,1.1)): poe(th,soco(v))
for th in (1.6,3.2,6.2):
    t=np.arange(int(.38*SR))/SR; poe(th,.28*g.standard_normal(len(t))*(t/.38)**3)
som=np.tanh(som*1.1)*.8
with wave.open('trilha.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((som*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i','final/q%04d.png','-i','trilha.wav','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','estampa3d.mp4'],check=True)
