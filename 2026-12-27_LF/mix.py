# mixagem final: voz + fundo.wav do som.py. python3 mix.py pt|fb|en ; -14 LUFS (fb usa o ganho do pt)
import sys,json,subprocess,re,os,numpy as np
from scipy.signal import butter,sosfilt,oaconvolve
SR=48000;B='/tmp/lf';q=sys.argv[1]
def w(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(b,np.float32).reshape(-1,2).copy()
F=w(B+'/fundo.wav'); L=json.load(open(B+'/work/timing.json'))['lines']; V=np.zeros(len(F),np.float32)
for i,l in enumerate(L):
    x=w(f'{B}/en2/aud_en/l{i}.wav' if q=='en' else f'{B}/work/aud/l_fb.wav' if q=='fb' and i==len(L)-1 else f'{B}/work/aud/l{i}.wav').mean(1)
    x=sosfilt(butter(2,75,'high',fs=SR,output='sos'),x); x=x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.11; x=np.tanh(x*1.5)/1.5*.8; s=int(l['start']*SR); e=min(len(V),s+len(x)); V[s:e]+=x[:e-s]
rng=np.random.default_rng(3); t=np.arange(int(1.6*SR))/SR; ir=sosfilt(butter(2,3200,fs=SR,output='sos'),rng.normal(0,1,(len(t),2)),axis=0)*np.exp(-t*3)[:,None]; ir=ir.astype(np.float32); ir/=np.sqrt((ir**2).sum(0))
V=np.dstack([V+.04*oaconvolve(V,ir[:,k])[:len(V)] for k in(0,1)])[0]
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
X=V+F*.72; G=B+'/ganho.txt'; g=float(open(G).read()) if q=='fb' else 10**((-14-lufs(X))/20)
if q=='pt': open(G,'w').write(str(g))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={g*1.03},alimiter=limit=0.84:attack=4:release=80:level=0','-c:a','pcm_s16le',f'{B}/final_{q}.wav'],input=X.astype(np.float32).tobytes(),check=True)
print(q,'voz',lufs(V),'fundo',lufs(F*.72),'final',lufs(w(f'{B}/final_{q}.wav')))
