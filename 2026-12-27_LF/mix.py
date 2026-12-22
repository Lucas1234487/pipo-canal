# mixagem final: voz (pt ou en) + fundo.wav do som.py. python3 mix.py pt|en ; -14 LUFS, pico -1,5 dB
import sys,json,subprocess,re,numpy as np
from scipy.signal import butter,sosfilt
SR=48000;B='/tmp/lf';q=sys.argv[1]
def w(p):
    b=subprocess.run(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout; return np.frombuffer(b,np.float32).reshape(-1,2).astype(float)
F=w(B+'/fundo.wav')
if q=='pt': V=w(B+'/mix_pt.wav')-F
else:
    L=json.load(open(B+'/work/timing.json'))['lines']; V=np.zeros_like(F)
    for i,l in enumerate(L):
        x=w(f'{B}/en/aud_en/l{i}.wav').mean(1); x=sosfilt(butter(2,75,'high',fs=SR,output='sos'),x); x=x/np.sqrt((x[np.abs(x)>.01]**2).mean())*.11; x=np.tanh(x*1.5)/1.5*.8; s=int(l['start']*SR); e=min(len(V),s+len(x)); V[s:e]+=x[:e-s,None]
def lufs(x):
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1])
print('voz',lufs(V),'fundo',lufs(F*.72)); X=V+F*.72; g=10**((-14-lufs(X))/20)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'volume={g*1.06},alimiter=limit=0.84:attack=4:release=80:level=0','-c:a','pcm_s16le',f'{B}/final_{q}.wav'],input=X.astype(np.float32).tobytes(),check=True)
print('final',lufs(w(f'{B}/final_{q}.wav')))
