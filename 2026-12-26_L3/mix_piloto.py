import subprocess,json,numpy as np,wave
from scipy.signal import butter,sosfilt
SR=48000; N=int(26.4*SR); r=lambda p,ss=0:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
rms=lambda x:np.sqrt((x[np.abs(x)>.004]**2).mean()); V=np.zeros(N)
for l in json.load(open('/tmp/l3/work/timing.json'))['lines'][:4]: x=r(f"/tmp/l3/work/aud/l{l['i']}.wav"); s=int(l['start']*SR); V[s:s+len(x)]+=x[:N-s]
V*=.12/rms(V); m=r('/home/claude/pipo-canal/assets/musica/a-mystery-travel/mystery_travel.mp3',2)[:N]; m=np.pad(m,(0,N-len(m))); m*=.016/rms(m); g=np.random.default_rng(2)
def papel(t,d,v,lo=1500,hi=7000):   # folha: ruido filtrado curto
    n=int(d*SR); e=np.sin(np.linspace(0,np.pi,n))**.6*np.exp(-np.linspace(0,3,n)); x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),g.normal(0,1,n))*e; s=int(t*SR); m[s:s+n]+=(x*v)[:max(0,N-s)]
for t in(.7,1.25,1.7,2.15,2.4): papel(t,.16,.05)
t=4.1
while t<11.8: papel(t,.09,.028); t+=.16
papel(14.9,.9,.05); 
for k in(18.3,21.5,24.7):
    for i in range(6): papel(k+.12*i+.5,.05,.03,300,1500)
f=np.ones(N); f[-int(.2*SR):]=np.linspace(1,0,int(.2*SR)); y=(V+m)*f
subprocess.run(['ffmpeg','-v','error','-y','-f','f64le','-ac','1','-ar',str(SR),'-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000','-ac','2','/tmp/l3/mix.wav'],input=y.astype(np.float64).tobytes(),check=True)
