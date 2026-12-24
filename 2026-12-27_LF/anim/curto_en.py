# faixa em ingles dos dois shorts: python3 curto_en.py k1|k4 (depois do curto.py)
import sys,json,asyncio,subprocess,os
import numpy as np
import importlib; Q=sys.argv[1]; _a=sys.argv; src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'curto.py')).read().split("som() if")[0]; exec(compile(src,'curto','exec'))
sys.path.insert(0,REPO+'/kit'); import tts
T=json.load(open(W+'/tempos.json')); a,b=C['corpo']; EN=dict(k1='Ten days once vanished from the calendar.',k4='There was once a year with 445 days.')[Q]
def fala(i,t):
    if not os.path.exists(f'{W}/len{i}.mp3'):
        asyncio.run(tts._edge_um(W,f'en{i}',t,'en-US-AndrewMultilingualNeural','+16%','-2Hz')); 
    y=ler(f'{W}/len{i}.mp3').mean(1); k=np.where(np.abs(y)>.01)[0]; y=y[max(0,k[0]-1000):k[-1]+2500]; return np.tanh(y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11*1.5)/1.5*.8
def bloco(ini,n,g,y,s):
    x=ler('/tmp/lf/fundo.wav',ini,n/SR)[:n]*g; x=np.pad(x,((0,n-len(x)),(0,0))); e=np.minimum(1,np.minimum(np.arange(n)/2000,(n-np.arange(n))/6000)); x*=e[:,None]; assert s+len(y)<=n,(len(y)/SR,n/SR); x[s:s+len(y)]+=y[:,None]; return x
n0=round(T['abre']/30*SR); c=ler(LF+'/faixa_en.mp3',a/30,(b-a)/30)[:round((b-a)/30*SR)]; e=np.minimum(1,np.minimum(np.arange(len(c))/1500,(len(c)-np.arange(len(c)))/2500)); c*=e[:,None]
m=np.concatenate([bloco(C['abre'][1][0]/30,n0,.9,fala(0,EN),4000),c,bloco(b/30+1.2,3*SR,.8,fala(1,'Like and follow PipoPop for more stories like this.'),3000)]); g=ler(REPO+'/assets/som/pipo_tum_pim.wav'); m[:len(g)]+=g*.55
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=11','-ar','48000','-b:a','160k',P+'/faixa_en.mp3'],stdin=subprocess.PIPE); p.communicate(m.astype(np.float32).tobytes()); print(P,len(m)/SR)
