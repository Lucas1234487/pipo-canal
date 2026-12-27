# Trilha do tema 3d: os instrumentos e as seis notas da trilha original do longo 3D (cópia de fila/2026-12-26_L3/trilha.py, 23/12).
# No vídeo a sexta nota não vem. Aqui ela chega: é o estouro.
import numpy as np
from scipy.signal import butter,sosfilt,lfilter,oaconvolve
SR=48000; rng=np.random.default_rng(26); TEMA=[62,65,69,68,64,61]; hz=lambda m:440*2**((m-69)/12)
def filt(x,f,t='low',o=2): return sosfilt(butter(o,f,t,fs=SR,output='sos'),x,axis=0)
def pan(x,p): return np.dstack([x*np.cos(p*np.pi/2),x*np.sin(p*np.pi/2)])[0]
def corda(m,d,brilho=.5,decai=.996,ponto=.2,s=None):   # corda dedilhada (Karplus-Strong), afinada com filtro de fase
    f=hz(m); P=SR/f-.5; N=int(P); fr=P-N; a=(1-fr)/(1+fr); n=int(d*SR); e=rng.uniform(-1,1,N); e=filt(np.tile(e,3),min(20000,300+brilho*11000))[N:2*N]; k=max(1,int(N*ponto)); e=e-np.roll(e,k)
    x=np.zeros(n); x[:N]=e[:n]; g=decai**(1) ; b=np.array([.5,.5])*g; ap=np.convolve(b,[a,1]); den=np.zeros(N+3); den[0]=1; den[1]+=a; den[N:N+3]-=ap; y=lfilter([1,a],den,x); return y/(np.abs(y).max()+1e-9)*np.minimum(1,(n-np.arange(n))/(SR*.05))
def cravo(m,d=1.4,v=1.,p=.45):
    x=corda(m,d,1.,.9965,.12)+.45*corda(m+12,d,1.,.995,.17); c=np.zeros(len(x)); k=int(.004*SR); c[:k]=rng.normal(0,1,k)*.5; x=filt(x+filt(c,2500,'high'),180,'high'); return pan(x*.20*v,p)
def pizz(m,d=.8,v=1.,p=.5):
    x=corda(m,d,.16,.985,.3); t=np.arange(len(x))/SR; return pan(filt(x,1700)*np.exp(-t*3.2)*.42*v,p)
def marimba(m,v=1.,p=.5,d=.7):
    t=np.arange(int(d*SR))/SR; f=hz(m); x=np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*50); return pan(x*np.minimum(1,t/.002)*.22*v,p)
def arco(ms,d,v=1.,a=1.5,r=1.5,trem=0,f0=1400):   # cordas graves com arco; trem = tremolo em Hz
    n=int(d*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for m in ms:
        for k in range(3):
            f=hz(m)*2**(rng.uniform(-7,7)/1200); ph=2*np.pi*f*t+.004*f/5*np.sin(2*np.pi*(4.8+k*.3)*t+k); x=sum(np.sin(h*ph+rng.random()*6)/h**1.25 for h in range(1,12) if f*h<6000); o+=pan(x,.3+.2*k)
    o=filt(o,f0); e=np.minimum(1,t/a)**1.5*np.minimum(1,(d-t)/r).clip(0)
    if trem: e=e*(.62+.38*np.abs(np.sin(np.pi*trem*t)))
    return o*e[:,None]*.055*v/np.sqrt(len(ms))
def bumbo(v=1.): t=np.arange(int(2.4*SR))/SR; return pan((np.sin(2*np.pi*(42*t+10*(1-np.exp(-t*18))))*np.exp(-t*2.6)+filt(rng.normal(0,1,len(t)),220)*np.exp(-t*14))*.62*v,.5)
# ---- efeitos de material
def bolinha(v=1.,p=.5):   # bate na madeira, quica, rola um pouco
    t=np.arange(int(.9*SR))/SR; b=lambda t0,g:np.where(t>=t0,sum(a*np.sin(2*np.pi*f*(t-t0))*np.exp(-(t-t0).clip(0)*k) for f,a,k in((310,1,38),(870,.7,55),(1930,.35,90),(3300,.15,140))),0)*g
    x=b(.0,1)+b(.17,.35)+b(.25,.16); r=filt(filt(rng.normal(0,1,len(t)),900),200,'high')*np.exp(-((t-.42)/.13)**2)*.5*(.6+.4*np.sin(2*np.pi*23*t)); return pan((x+r)*.33*v,p)
def papel(d=.2,v=1.,p=.5,lo=1200,hi=8000):
    n=int(d*SR); t=np.linspace(0,1,n); x=filt(filt(rng.normal(0,1,n),hi),lo,'high'); g=np.interp(np.arange(n),np.arange(0,n+400,400),rng.uniform(.25,1,n//400+2)[:len(np.arange(0,n+400,400))]); return pan(x*g*np.sin(np.pi*t**.6)**1.2*.16*v,p)
def moeda(v=1.,p=.5):
    t=np.arange(int(.5*SR))/SR; f=rng.uniform(2900,3700); return pan(sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in((1,1,16),(1.51,.7,20),(2.33,.5,28),(2.9,.3,36)))*np.minimum(1,t/.0008)*.075*v,p)
def bloco(v=1.,p=.5): t=np.arange(int(.12*SR))/SR; return pan((np.sin(2*np.pi*240*t)*np.exp(-t*60)+filt(rng.normal(0,1,len(t)),2600)*np.exp(-t*110)*.8)*.3*v,p)

def toca(b, dur, pisa, digita):
    """Devolve (música, efeitos), estéreo, na duração da cena. pisa = [(t, pan)] das letras; digita = instantes dos três milhos."""
    n = int(dur * SR); M, F = np.zeros((n, 2)), np.zeros((n, 2)); T = np.arange(n) / SR
    def poe(D, x, t, g=1.):
        i = max(0, int(t * SR)); e = min(n, i + len(x))
        if e > i: D[i:e] += x[:e - i] * g
    t, k = b["chega"], 0
    while t < b["ombros"] - .1: poe(M, pizz([38, 45, 41, 45][k % 4], .7, .75, .42), t); (k % 2) and poe(M, marimba([65, 69, 62, 69][k // 2 % 4] + 12, .22, .62), t + .16); t += .32; k += 1
    for i, q in enumerate((b["pim"], b["cora"], b["anda"] + .42, b["para"] + .05, b["balao"] + .24)): poe(M, cravo(TEMA[i], 1.8, .85 + .05 * i, .35 + .06 * i), q); poe(M, marimba(TEMA[i] + 12, .4, .6), q)
    g = np.clip((b["ombros"] - T) / .05, 0, 1) + np.clip((T - b["forca"]) / .01, 0, 1); M *= np.minimum(1, g)[:, None]          # silêncio para a piada
    poe(M, arco([44, 45], b["pop"] - b["forca"], .8, .45, .02, 13, 1500), b["forca"])
    p = b["pop"]; M *= np.where((T > p - .03) & (T < p), 0, 1)[:, None]; poe(M, bumbo(.8), p); [poe(M, cravo(m, 2.4, 1.0, .3 + .1 * i), p + .012 * i) for i, m in enumerate((38, 50, 57, 62, 66, 69))]; poe(M, cravo(TEMA[5], .3, .7, .6), p - .001); poe(M, arco([38, 50, 57, 62], dur - p - .5, .55, .8, 2.2, 0, 1200), p + .3)
    for i, q in enumerate(digita): poe(M, marimba((74, 78, 81)[i], .7, .4 + .1 * i), q)
    t, k = b["pouso"] + .28, 0
    while t < dur - .9: v = min(1, (dur - t) / 2.5); poe(M, pizz([38, 45, 43, 45][k % 4], .8, .6 * v, .45), t); poe(M, marimba([66, 69, 62, 69, 67, 71, 69, 66][k % 8] + 12, .24 * v, .6), t + .32); t += .64; k += 1
    [poe(M, cravo(m, 1.6, .5, .5), dur - 1.35 + .05 * i) for i, m in enumerate((50, 62, 66, 74))]
    for t, q in pisa: poe(F, bloco(.85, q), t); poe(F, papel(.08, .5, q, 2500), t)
    return M, F
