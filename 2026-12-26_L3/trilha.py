# Trilha original deste video, por codigo: "Seis notas". Cravo, pizzicato, marimba de papel e uma corda grave.
# O tema tem seis notas, uma por bolinha (re fa la sol# mi do#) e para na sensivel: a pergunta fica aberta. No fim, falta a sexta nota.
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
class Mesa:
    def __init__(s,d): s.n=int(d*SR); s.m=np.zeros((s.n,2)); s.f=np.zeros((s.n,2)); s.g=np.ones(s.n)
    def poe(s,D,x,t,g=1.):
        i=int(t*SR)
        if i<0: x=x[-i:]; i=0
        e=min(s.n,i+len(x))
        if e>i: D[i:e]+=x[:e-i]*g
    def mus(s,x,t,g=1.): s.poe(s.m,x,t,g)
    def fx(s,x,t,g=1.): s.poe(s.f,x,t,g)
    def cala(s,a,b,r=.03,volta=.05):   # silencio de proposito: corta tambem a cauda da sala
        T=np.arange(s.n)/SR; s.g=np.minimum(s.g,1-np.clip((T-a)/r+1,0,1)*np.clip((b-T)/volta+1,0,1))
    def fecha(s,sala=.22):
        t=np.arange(int(1.7*SR))/SR; ir=filt(rng.normal(0,1,(len(t),2)),4200)*np.exp(-t*4.2)[:,None]; ir[:int(.012*SR)]=0; ir/=np.sqrt((ir**2).sum(0))
        for D,k in((s.m,sala),(s.f,sala*.6)): D+=k*np.dstack([oaconvolve(D[:,c],ir[:,c])[:s.n] for c in(0,1)])[0]
        return s.m*s.g[:,None],s.f*s.g[:,None]
# ---- os quatro trechos (tempos em s, a partir do inicio do trecho; T0 = inicio no video inteiro)
def filipinas(d,w):   # w: instantes das falas
    M=Mesa(d); cai=w['bolas']; fim=w['olhe']
    t=0.; k=0
    while t<cai[-1]+.1:   # relogio de pizzicato que aperta
        u=t/cai[-1]; M.mus(pizz([38,38,45,38][k%4],.6,.55+.45*u,.42),t); M.mus(pizz(50 if k%2 else 57,.4,.16+.2*u,.6),t+.5*(.62-.24*u)); t+=.62-.24*u; k+=1
    M.mus(arco([38,45,46],cai[-1]+.9,1.5,4.5,.25,9,1100),.1); M.mus(arco([62,63],cai[-1]-2.6,.75,3.6,.2,11,2600),3.4)
    for i,c in enumerate(cai): M.fx(bolinha(1.15,.25+.1*i),c); M.mus(cravo(TEMA[i],1.8,1.0+.07*i,.35+.06*i),c+.03); M.mus(marimba(TEMA[i]+12,.55,.6),c+.03)
    M.cala(cai[-1]+1.35,fim+.9,.35,.1)
    for i in range(6): t=w['tabuada']+i*.26; M.fx(bloco(.8,.6),t); M.fx(papel(.12,.7,.6),t-.05); M.mus(cravo([62,64,65,69,72,74][i],1.0,.8,.4+.04*i),t)
    a=w['chance']; bai=[38,41,43,44,45,41,40,37]
    for i in range(int((w['foram']-a)/.42)): M.mus(pizz(bai[i%8]+(12 if i%8 in(3,) else 0),.7,.85,.45),a+i*.42); (i%4==2) and M.mus(cravo([69,68][i//4%2],.5,.4,.62),a+i*.42+.21)
    M.fx(bloco(.9,.5),w['um']); M.mus(marimba(74,.7),w['um'])
    M.mus(arco([37,38],w['foram']-a+1.45,1.0,3.0,.05,0,900),a+1.0); M.cala(w['foram_fim']+.05,w['q433']-.02,.12,.01)
    q=w['q433']; M.mus(bumbo(1.15),q); M.mus(arco([26,38,45,50,53,57],5,2.0,.02,3.2,0,2200),q); [M.mus(cravo(m,2.2,1.05,.3+.1*i),q+.012*i) for i,m in enumerate([38,50,57,62,65,69])]
    for i in range(150): u=rng.random()**1.4*1.5; M.fx(bloco(.10+.16*rng.random(),rng.random()),q+u); (i%3==0) and M.mus(marimba(TEMA[i//3%6]+12*(i//3%3),.16+.14*rng.random(),rng.random()),q+u)
    for i in range(30): M.fx(moeda(.35,rng.random()),q+.5+rng.random()*1.5)
    return M
def voltaire(d,w):   # minueto de cravo, 3/4; sobe meio degrau a cada "e repetir"
    M=Mesa(d); b=.40; ac=[(38,[62,65,69]),(43,[62,67,70]),(45,[61,64,67]),(38,[62,65,69]),(46,[62,65,70]),(43,[62,67,70]),(45,[61,64,69]),(38,[62,65,69])]; mel=[[74,None,77,76,74,None],[79,None,77,76,74,None],[73,None,74,76,73,69],[74,None,None,69,None,None],[77,None,74,70,None,74],[70,None,74,79,77,74],[76,None,74,73,71,73],[74,None,69,62,None,None]]
    def compasso(t,j,b,tr=0,v=1.,ligeiro=False):
        ba,ch=ac[j%8]; M.mus(cravo(ba+tr,1.6,.9*v,.35),t); M.mus(pizz(ba+tr,.9,.55*v,.45),t); M.mus(cravo(ch[1]-12+tr,.6,.42*v,.42),t+b); M.mus(cravo(ch[2]-12+tr,.6,.42*v,.42),t+2*b)
        for i,m in enumerate(mel[j%8]):
            if m: M.mus(cravo(m+tr,.9,(.85 if i==0 else .62)*v,.62),t+i*b/2); (i==0 and j%2==0 and not ligeiro) and [M.mus(cravo(m+1+tr,.12,.4*v,.62),t+.055),M.mus(cravo(m+tr,.8,.6*v,.62),t+.11)]
    t=.25; j=0
    while t+3*b<w['nome']-.2: compasso(t,j,b,0,.8 if t<w['jantar'] else .62); t+=3*b; j+=1
    M.cala(w['nome']-.35,w['nome']+.0,.2,.02); n=w['nome']; [M.mus(cravo(m,1.7,1.0,.3+.12*i),n+.05+.05*i) for i,m in enumerate([50,57,62,65,69])]
    t=w['picar']; b2=.27; j=0
    M.mus(cravo(74,.5,.7),w['simples']); M.mus(cravo(69,.5,.6),w['simples']+.3)
    while t+3*b2<w['rep'][0]: compasso(t,j,b2,0,.8,True); [M.fx(papel(.07,.8,.3+.4*rng.random(),2500),t+i*b2) for i in range(3)]; t+=3*b2; j+=1
    for i,r in enumerate(w['rep']):   # escalada
        f=(w['rep']+[w['grupo']])[i+1]; q=int(round((f-r)/(.135-.012*i))); s=(f-r)/q
        for k in range(q): M.mus(cravo(TEMA[k%6]+12+i*3-(12 if k%4==0 else 0),.45,.72+.1*i,.4+.2*(k%2)),r+k*s); (k%2==0) and M.fx(papel(.07,.9,rng.random(),2500),r+k*s); (k%4==0) and M.mus(pizz(38+i*3,.5,.9),r+k*s)
    g=w['grupo']; t=g; j=4
    while t+3*.3<w['denovo']-.05: compasso(t,j,.3,0,.95,True); t+=.9; j+=1
    [M.fx(moeda(.55+.4*rng.random(),rng.random()),g+rng.random()*2.6) for _ in range(34)]
    e=w['denovo']; [M.mus(cravo(76 if i%2 else 74,.14,.65,.6),e+i*.075) for i in range(14)]; [M.mus(cravo(m,1.2,1.,.4),e+1.08) for m in(45,57,61,64,73)]; [M.fx(moeda(.7,rng.random()),e+.05+rng.random()*1.2) for _ in range(40)]
    M.cala(w['pipo'],d,.004,.01); return M
def aniversario(d,w):   # valsinha torta de marimba; os pares entram um a um
    M=Mesa(d); b=.31; t=.1; k=0
    while t+3*b<w['perg']-.1:
        ba=[50,45,48,45][k%4]; M.mus(pizz(ba,.7,.9,.4),t); [M.mus(marimba(m,.45,.55),t+i*b) for i in(1,2) for m in((65,69) if k%4<2 else (64,67))]; m=[74,None,73,74,77,76][k%6]; m and M.mus(marimba(m+12,.55,.7),t); t+=3*b; k+=1
    M.mus(arco([57,58],w['perg_fim']-w['perg']+.3,.6,1.6,.08,10,2400),w['perg']); [M.mus(pizz(45,.4,.6,.5),w['perg']+i*.62) for i in range(5)]
    M.cala(w['perg_fim']+.25,w['metade']-.05,.15,.01); q=w['metade']; M.mus(bumbo(.55),q); [M.mus(cravo(m,1.6,.9,.4),q+.01*i) for i,m in enumerate([50,57,62,66,69])]; M.mus(marimba(86,.8),q+.32)
    a,f=w['fios'],w['um']; R=np.sort(rng.random(253))**.72*(f-a-.75)
    for i,r in enumerate(R): u=i/253; M.mus(marimba([50,53,57,60,62,65,69,72,74,77,81,84][int(u*7+rng.integers(0,5))],.13+.10*u,rng.random(),.35),a+r); (i%3==0) and M.fx(papel(.09,.45,rng.random(),2500),a+r)
    M.mus(arco([38,45,50],f-a-.05,1.5,3.8,.04,13,1500),a); M.cala(f-.12,f-.01,.03,.01); M.mus(cravo(74,2.4,1.1,.5),f+.02); M.mus(marimba(62,.9),f+.02); return M
def fim(d,w):   # tema lento; no fim, falta a sexta nota
    M=Mesa(d); M.mus(arco([38,45,50,57],w['puxa']+2.2,1.5,2.6,2.0,0,1200),0); M.mus(arco([34,46,53,58],w['mesa']-w['puxa']-1.2,1.25,1.4,1.2,0,1100),w['puxa']+1.6)
    for i,m in enumerate(TEMA): M.mus(cravo(m,2.4,.62,.4+.03*i),.25+i*.62); M.mus(marimba(m+12,.3,.65),.25+i*.62)
    M.fx(papel(1.25,1.5,.4,700,6000),w['puxa']-.05); M.mus(cravo(50,2.4,.7),w['puxa']+1.2); M.mus(cravo(57,2.4,.5),w['naoe']); M.mus(cravo(56,2.6,.5),w['naoe']+1.6)
    t=w['mesa']-.3; k=0
    while t<w['perg']-1.0: M.mus(pizz([38,45,41,45][k%4],.8,.65,.45),t); M.mus(marimba([65,69,62,69][k%4]+12,.24,.6),t+.32); t+=.64; k+=1
    M.mus(arco([50,57,62,65],3.6,.8,1.8,1.1,0,1300),w['mesa']+.4); M.cala(w['perg']-.55,w['perg_fim']+.15,.35,.02)
    for i,m in enumerate(TEMA[:5]): M.mus(cravo(m,2.6,.85,.5),w['perg_fim']+.15+i*.30)   # a sexta nao vem
    return M
