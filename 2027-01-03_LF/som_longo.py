# som do longo das vagas: narrador + trilha por vaga + efeitos na hora da imagem. python3 som_longo.py pt|fb|en [fim em segundos] -> /tmp/pf/som_pt.wav
import os,sys,json,subprocess; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path[:0]=[P0,os.path.dirname(P0)+'/2027-01-09_SA']; from som_comum import CAB,CAU
LG=sys.argv[1] if len(sys.argv)>1 else 'pt'; FIMS=float(sys.argv[2]) if len(sys.argv)>2 else None; sys.argv=['x']
import numpy as np; from tempos import Tempos; K=Tempos(LG=='fb')
B='/tmp/pf'; D=FIMS or round(K.FIMV,3); SEM=27; pal=K.pal
# voz no formato que a mistura comum espera
tm={}; FI='l_fb.wav' if LG=='fb' else None; ORD=K.ORD; NOP=('-f','f32le','-ac','1','-ar','48000','-')
def le1(p,*fx): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,*fx,*NOP],capture_output=True,check=True).stdout,np.float32)
for i,id_ in enumerate(ORD):
    a,b,w=K.I[id_]
    if a>=D: break
    if LG=='en':   # a fala em ingles cabe no tempo da fala em portugues
        x=le1(f'{B}/en/l{i}.mp3'); q=np.where(np.abs(x)>.01)[0]; x=x[max(0,q[0]-900):q[-1]+3600]; prox=K.I[ORD[i+1]][0] if i+1<len(ORD) else D-.5; cabe=prox-a-.10; r=len(x)/48000/cabe
        if r>1:
            if r>1.38: print('AVISO en apertado',id_,round(r,2))
            y=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af',f'atempo={r:.4f}',*NOP],input=x.tobytes(),capture_output=True,check=True).stdout; x=np.frombuffer(y,np.float32)
        b=a+len(x)/48000
    else: x=le1(f"{B}/work/aud/{FI if FI and id_=='i7' else f'l{i}.wav'}")
    np.save(f"{B}/l_{id_}.npy",x); tm[id_]=dict(ini=a,dur=b-a,palavras=w)
json.dump(tm,open(B+'/timing.json','w')); ENV=([0,.9,1.2,D],[1.30,1.12,1.0,1.]); GAN={'a1':1.12,'a3':1.12,'a5':1.25,'a6':1.08,'b3':1.15,'b5':1.2,'i7':1.2,'h6':1.2,'g5':1.2,'h3':1.2,'f10':1.2,'e6':1.15,'i1':1.12}
exec(CAB.replace('np.zeros((n,2))','np.zeros((n,2),np.float32)'))
class Guarda:   # guarda notas repetidas, com teto de memoria
    d={}; tam=0
def guarda(f):
    def g(*a):
        k=(f.__name__,)+a
        if k in Guarda.d: return Guarda.d[k]
        y=f(*a).astype(np.float32)
        if Guarda.tam<450e6: Guarda.d[k]=y; Guarda.tam+=y.nbytes
        return y
    return g
for _n in('corda','baixo','metal','sino','tambor','dum','tek','aro','toc','poc','pifano','palma','cravo'): globals()[_n]=guarda(globals()[_n])
def funga(t,v=1.,d=.17): x=T(d); f_(est(filt(filt(R(d),700,'high'),2600)*np.sin(np.pi*np.minimum(1,x/d))**.6*(x/d)**.7*1.1*v),t)
def vira(t,v=.8): f_(vento(.2,v,300,4500,.6),t-.12)
def carimba(t,v=1.): f_(bate(1.5*v),t); m_(dum(1.6*v),t); f_(tapa_(1.0*v)[:int(.22*SR)],t)
def moedas(t,v=1.,q=5): [f_(sino(k,.42*v,.8),t+i*.055) for i,k in enumerate((93,98,90,102,96,99,88)[:q])]
def pum(t,v=1.,d=.50): x=T(d); u=x/d; f=118*(1-.42*u)+9*np.sin(2*np.pi*7*x); s=((np.cumsum(f)/SR)%1-.5); g=(.35+.65*(np.sin(2*np.pi*np.cumsum(34-13*u)/SR)>-.25)); f_(est(filt(np.tanh((s*2.2+filt(R(d),900)*1.6)*g*2),1150)*np.minimum(1,x*70)*(1-u)**.55*.62*v),t)
def boing(t,v=1.,d=.55,f0=190): x=T(d); f=f0*(1+.55*np.sin(2*np.pi*(13-9*x/d)*x)*np.exp(-x*4)); p=2*np.pi*np.cumsum(f)/SR; f_(est((np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p))*np.exp(-x*6.5)*.30*v),t)
def fiu(t,v=1.,d=.62): x=T(d); u=x/d; f=np.where(u<.52,1350+650*np.sin(np.pi*u/.52*.5),1500+900*np.sin(np.pi*(u-.52)/.48)); e=np.minimum(1,x*60)*np.minimum(1,(d-x)*30)*(1-.9*np.exp(-((u-.52)/.025)**2)); p=2*np.pi*np.cumsum(f)/SR; f_(est((np.sin(p)+filt(R(d),3000,'high')*.05)*e*.115*v),t)
def alarme(t,v=1.,d=1.1): x=T(d); g=.5+.5*np.sign(np.sin(2*np.pi*23*x)); f_(est(sum(a*np.sin(2*np.pi*f*x) for f,a in((2093,1),(2637,.8),(4186,.4),(5270,.25)))*filt(g,240)*np.minimum(1,x*90)*np.minimum(1,(d-x)*16)*.085*v),t)
def vidro(t,v=1.): f_(sino(98,.9*v,.5),t); f_(toc(93,1.25*v),t); f_(toc(74,.75*v),t)
def erra(t,v=1.): [f_(est(filt(((np.cumsum(np.full(int(.13*SR),f))/SR)%1-.5),1400)*np.hanning(int(.13*SR))**.4*.24*v),t+i*.12) for i,f in enumerate((196,147))]
def passo(t,v=1.,m=52): f_(toc(m,.8*v),t); f_(aro(.5*v),t+.01)
def pizz(m,v=1.,d=.5,p=.5): return corda(m,.95*v,.30,d,p)
def tema(t0,t1,v=1.,bpm=112,tom=0,mel=1,cai=1):   # tema da agencia: tuba, cordas curtas e flauta
    s=60/bpm/2; BX=[36,43,40,43, 41,45,43,38]; AC_=[(60,64,67),(60,65,69),(59,62,67),(62,65,69)]; ME=[72,None,76,79,None,77,76,74, 72,None,74,76,None,72,69,None, 71,None,74,77,None,76,74,71, 72,74,76,None,79,None,72,None]; i=0
    while t0+i*s<t1-.05:
        t=t0+i*s; k=i%8; c=AC_[(i//8)%4]
        if k%2==0: m_(baixo(BX[(i//2)%8]+tom,s*1.5,.95*v),t)
        else: [m_(pizz(q+tom,.42*v,.35,.4+.1*j),t) for j,q in enumerate(c)]
        if cai and k in(2,6): m_(tek(.42*v),t)
        if cai and k in(0,): m_(dum(.42*v),t)
        q=ME[i%32]
        if mel and q: m_(pifano(q+tom,s*1.5,.55*v),t); m_(pizz(q+tom,.42*v,.4,.6),t)
        i+=1
def noite(t0,t1,v=1.,tom=0,bpm=84,rit=0):   # caixinha de noite, com grilo e bordao
    s=60/bpm/2; ME=[69,72,76,74, 72,71,69,None, 65,69,72,71, 69,67,64,None]; AC_=[(45,52,57),(41,48,57),(43,50,55),(40,47,56)]; i=0
    while t0+i*s<t1-.1:
        t=t0+i*s; q=ME[i%16]
        if q: m_(sino(q+12+tom,.42*v,1.3),t); m_(pizz(q+tom,.38*v,.7,.6),t)
        if i%8==0: m_(pedal([a+tom for a in AC_[(i//8)%4]],min(s*8+.8,t1-t+.3),.62*v,700),t)
        if rit and i%2==0: m_(pizz(AC_[(i//8)%4][0]+tom+(12 if i%4 else 0),.62*v,.4,.4),t); m_(tek(.24*v),t+s)
        i+=1
    grilo(t0,t1,.45*v)
T0=K.C0
# ---- abertura. 1: igreja
P=K.POKE; [m_(orgao((48,55,60,64),1.0,.55),.0),m_(orgao((53,57,60,65),.7,.45),.86)]; f_(ronco(.62,1.15),.10); f_(ronco(.55,.8),.86); f_(vento(.14,.9,500,5000,.8),P-.13); f_(poc(1.7),P); f_(tapa_(1.0)[:int(.3*SR)],P); m_(dum(1.9),P); [m_(metal(k,.42,.85)*np.exp(-T(.42)*4)[:,None],P+.01) for k in(50,54,57,60)]; boing(P+.06,.75); f_(sino(86,.6,.8),P+.14); [m_(pizz(k,.9),P+.52+i*.14) for i,k in enumerate((60,63,66,69,72))]
# 2: farejador
a=T0['a2']; ch=pal('a2','cheirando'); ca=pal('a2','casa'); vira(a); s=.262; [ (m_(dum(.95 if k%4==0 else .6),a+.05+k*s),m_(tek(.72),a+.05+k*s+s/2),m_(tek(.35),a+.05+k*s+s*.75)) for k in range(int((ca+.3-a)/s))]; [m_(pifano(q,s*.9,.85),a+.05+k*s) for k,q in enumerate((74,78,81,78,79,76,81,None,83,81)) if q and a+k*s<ca+.2]; [passo(a+.12+k*.349,.7) for k in range(6)]; [funga(ch-.02+k*.15,1.1+.12*k,.13) for k in range(4)]; f_(vento(.13,1.1,300,5000,.85),ca+.24); f_(bate(1.3),ca+.36); f_(porta(.8),ca+.36)
# 3: o rei e o pulo
a=T0['a3']; tp,ta,tu=pal('a3','pulo'),pal('a3','assobio'),pal('a3','pum'); tt,ts,tv=pal('a3','terra'),pal('a3','só'),pal('a3','vez'); vira(a); [[m_(metal(k,d,.62),a+.04+x) for k in ks] for x,d,ks in((0,.13,(62,66,69)),(.15,.13,(62,66,69)),(.30,.62,(62,69,74,78)))]; m_(tambor(1.1,50,7),a+.04)
al=[62,65,69,67, 65,64,62,60, 62,65,69,72, 70,69,67,65]; [m_(corda(q,.62,.5,.9),a+1.0+k*.262) for k,q in enumerate(al) if a+1.0+k*.262<tp-.30]; [m_(tambor(.55,60,9),a+1.0+k*.524) for k in range(7) if a+1.0+k*.524<tp-.3]
f_(papel(1.1),tt-.1); f_(poc(1.),tt-.08); f_(poc(1.),ts-.08); f_(poc(.9),tv-.28); vira(tp-.22,.9); [m_(tek(.20+.5*(k/12)**1.4),tp-.20+k*.0) for k in()]; f_(vento(.3,.7,300,2500,.3),tp-.04); boing(tp,1.05,.5,150); f_(bate(1.1),tp+.50); m_(dum(1.5),tp+.50); fiu(ta-.02,1.25); [m_(tek(.18+.46*(k/16)**1.5),tu-.62+k*.036) for k in range(16)]; pum(tu,1.55,.54); m_(dum(1.4),tu); [f_(sino(k,.34,.7),tu+.30+i*.05) for i,k in enumerate((79,83,86))]
# 4: nessa ordem
a=T0['a4']; [f_(poc(1.),a+.02+.2*k) for k in range(3)]; boing(a+.03,.42,.24,210); fiu(a+.24,.42,.26); pum(a+.46,.62,.22); m_(pizz(48,.9),a+.02); m_(pizz(52,.9),a+.22); m_(pizz(55,.9),a+.42); [m_(pizz(k,.9,.8),a+.86) for k in(48,60,64,67)]
# 5: pagamento
a=T0['a5']; q=pal('a5','pagamento'); [(f_(vento(.18,.8,300,4500,.7),a+.10*k),f_(bate(.8),a+.20+.10*k),m_(dum(1.),a+.20+.10*k)) for k in range(3)]; tema(a+.42,q-.05,.62,126,0,0); [(f_(toc(50,1.3),z),f_(bate(.8),z),moedas(z+.02,1.,5),m_(dum(1.1),z)) for z in(q,q+.28,pal('a5','tudo',1))]; f_(sino(96,1.,1.2),pal('a5','tudo',1)+.10); carimba(pal('a5','tudo',1)+.08,.7)
# 6: agencia
a=T0['a6']; tv,te=pal('a6','sete'),pal('a6','existiram'); vira(a); f_(sino(91,.8,1.2),a+.10); f_(sino(96,.6,1.2),a+.22); [passo(a+.22+k*.21,.55,56) for k in range(4)]; f_(porta(.6),a+1.45); tema(a+.12,te-.2,.72); [(f_(papel(.8),z),f_(toc(64+2*k,.95),z+.02)) for k in range(7) for z in[K.mix(a+.42,tv-.35,k/6.)]]; f_(poc(1.2),tv-.04); m_(dum(1.3),tv-.04); [f_(sino(k,.4,.8),tv+i*.05) for i,k in enumerate((84,88,91))]; [(f_(bate(.85),te-.12+.075*k+.07),f_(toc(46,.8),te-.12+.075*k+.07)) for k in range(7)]; [m_(pizz(k,.9,.9),te+.56) for k in(48,60,64,67)]
# 7: a regra
a=T0['a7']; vo,tg,tn,tf=pal('a7','você'),pal('a7','guarda'),pal('a7','número'),pal('a7','fim'); f_(papel(1.),a+.03); tema(a+.02,K.F1-.36,.70,112,2,1); f_(poc(1.),vo-.08); f_(sino(88,.4,.6),vo-.06); f_(poc(1.),vo+.16); erra(vo+.18,.35); vira(tg-.14); [f_(toc(67+[0,2,4,5,7,9,11][k],.95),tg-.08+.05*k) for k in range(7)]; f_(poc(1.2),tn-.08); f_(sino(91,.6,1.),tn+.38); f_(poc(1.),tn+.36); f_(vento(.35,.6,300,3500,.7),tf-.15)
# porta 1
def abre_porta(f,a,num,v=1.): f_(vento(.34,1.1*v,120,2200,.92),f-.32); f_(porta(1.5*v),f-.02); f_(bate(1.3*v),f-.02); m_(dum(1.9*v),f-.02); f_(poc(.9*v),f+.04); f_(sino(74,.7*v,1.6),f+.05); f_(papel(.7*v),f+.17); f_(poc(.7*v),num); f_(est(filt(np.sign(np.sin(2*np.pi*np.cumsum(90+40*np.sin(np.linspace(0,9,int(.26*SR))))/SR))*np.hanning(int(.26*SR)),700)*.10*v),a-.02); f_(vento(.34,.9*v,200,3000,.3),a-.02)
abre_porta(K.F1,K.A1,pal('b1','um'))
# ---- vaga 1
b=K.C1; ce,mu,d1=pal('b1','cedo'),pal('b1','muito'),pal('b2','despertador'); ve,co,se,df=pal('b2','vender'),pal('b2','consertar'),pal('b2','ser'),pal('b2','despertador',1)
f_(papel(1.1),K.A1+.06); relogio(K.A1+.5,ve-.3,.42,.375); m_(pedal((45,52,57,60),d1-K.A1-.1,.7,700),K.A1+.2); f_(toc(72,.9),ce-.04); f_(toc(67,.9),mu-.04); f_(poc(.8),mu-.02); carimba(d1-.05,.85); [m_(pizz(k,.95,1.),d1-.04) for k in(45,57,60,64)]; f_(toc(70,.7),d1+.18); f_(toc(74,.7),d1+.42); m_(pizz(48,.9),ve-.25); f_(poc(.9),ve-.24); erra(ve+.16,.8); m_(pizz(50,.9),co-.25); f_(poc(.9),co-.24); [f_(toc(88,.4),co-.12+k*.07) for k in range(4)]; erra(co+.16,.8); f_(poc(1.),se-.04); boing(se,.4,.3,260); alarme(df,1.15,min(1.,b['b3']-df-.03)); f_(toc(80,1.),df)
# fabrica
a=b['b3']; at,mt=pal('b3','atrasado'),pal('b3','multa'); vira(a); m_(pedal((36,43,48),K.ini_rel-a,1.0,420),a); [(m_(dum(1.0),a+.05+k*.42),f_(aro(1.2),a+.26+k*.42),m_(baixo((36,36,39,34)[k%4],.3,1.),a+.05+k*.42)) for k in range(int((K.ini_rel-a-.1)/.42))]; [m_(pifano(k,.62,.55),a+.10) for k in(79,82,86)]; [passo(a+.18+k*.172,.75,58) for k in range(int((at+.3-a)/.172))]; [m_(metal(k,.4,.7)*np.exp(-T(.4)*5)[:,None],at-.05) for k in(45,51,57)]; f_(bate(1.6),at-.05); f_(porta(1.),at-.05); carimba(mt+.08,1.); moedas(mt+.10,1.1,7)
# relogio caro
a=K.ini_rel; tk,tk2=pal('b3','tocava'),pal('b3','certa'); cr,fa=pal('b3','caro'),pal('b3','falhava'); vira(a); relogio(a+.1,fa-.1,.62,.25); f_(ronco(.7,.55),a+.2); m_(pedal((41,48,57),fa-a+.2,.62,600),a); alarme(tk-.05,.42,max(.3,tk2-tk+.3)); f_(poc(1.),cr-.06); moedas(cr-.02,.9,4); boing(fa-.04,1.3,.62,240); f_(bate(.8),fa-.04); [m_(metal(k,x,.42),fa+.10+y) for k,x,y in((58,.16,0),(57,.16,.17),(56,.34,.34))]
# paga e madrugada
a=b['b4']; pg,ps=pal('b4','pagava'),pal('b4','pessoa'); vira(a); [m_(pizz(q,.85,.7),a+.06+k*.21) for k,q in enumerate((60,64,67,72,71,67,64,62,60)) if a+k*.21<K.ini_mad-.2]; f_(vento(.2,.6,500,5000,.6),pg-.1); f_(sino(93,.9,1.),ps); f_(toc(84,.8),ps)
a=K.ini_mad; vr,ba,jn=pal('b4','comprida'),pal('b4','batia'),pal('b4','janela'); vira(a,.5); noite(a+.05,b['b5']-.05,.95); [passo(a+.10+k*.393,.55,47) for k in range(int((vr-.3-a)/.393)+1)]; f_(glide(260,980,.34,.075),vr-.12); f_(vento(.3,.7,300,3500,.5),vr-.14); [vidro(h,g) for h,g in((ba+.05,.62),(ba+.42,.72),(jn+.02,.8),(jn+.42,.9))]; f_(toc(76,.6),jn+.46); f_(sino(88,.4,.8),jn+.48)
# toc toc toc
[ (vidro(h,1.0+.45*k),f_(bate(.55+.45*k),h),m_(dum(.7+.55*k),h)) for k in range(3) for h in[pal('b5','toc',k)]]; f_(ronco(.4,.8),b['b5']+.02); h=pal('b5','toc',2); [m_(metal(k,.36,.7)*np.exp(-T(.36)*5)[:,None],h+.02) for k in(50,54,57,60)]; boing(h+.08,.6,.4,210); m_(pedal((38,45,50),1.6,.5,500),b['b5'])
# vila, giz, lista
a=b['b6']; q,g,e,p,l=pal('b6','quadrinho'),pal('b6','escrita'),pal('b6','giz'),pal('b6','passar'),pal('b6','lista'); er=pal('b6','era'); vira(a,.5); noite(a+.05,er-.2,.85,3); vira(q-.18,.5); f_(toc(55,.7),q-.12); [f_(rasgo(.10,.75),z) for z in np.arange(g-.04,e+.36,.135)]; [f_(toc(84,.5),z) for z in np.arange(g-.04,e+.36,.135)]; vira(er-.14,.5); noite(er-.1,b['b7']-.05,.95,3,92,1); [passo(er+.05+k*.349,.5,47) for k in range(7)]; [(f_(toc(90,.8),p+.42*k),f_(sino(84+[0,2,4,7][k],.62,.9),p+.42*k+.02)) for k in range(4) if p+.42*k<b['b7']-.05]
# mary smith
a=b['b7']; nm,nv,vv=pal('b7','mary'),pal('b7','não'),pal('b7','vara'); vira(a,.6); tema(a+.03,vv,.60,104,-3,1,0); [passo(a+.10+k*.39,.5,54) for k in range(4)]; f_(poc(1.),nm-.08); [f_(sino(k,.5,1.),nm-.04+i*.06) for i,k in enumerate((79,83,86,91))]; f_(vento(.2,.7,200,3000,.7),nv-.36); f_(toc(52,1.1),nv-.24); erra(vv+.02,1.); f_(tapa_(.7)[:int(.2*SR)],vv+.02); [f_(toc(z,1.0-.12*i),vv+.42+t) for i,(z,t) in enumerate(((58,0),(65,.12),(56,.21),(63,.29))) if vv+.42+t<b['b8']+.3]
# a ervilha
a=b['b8']; cn,sp,ev,vd=pal('b8','canudo'),pal('b8','soprava'),pal('b8','ervilha'),pal('b8','vidro'); TI,TV=ev+.06,vd-.02; vira(a,.6); m_(pedal((45,51,57),TI-a+.1,.75,600),a); [m_(pizz(k,.85),a+.05+i*.21) for i,k in enumerate((57,60,63,66,69,72))]; f_(poc(.9),cn-.22); f_(toc(70,.8),cn-.2); f_(vento(max(.3,TI-sp-.02),1.15,500,3200,.94),sp); f_(poc(2.),TI); f_(vento(.12,1.4,900,8000,.15),TI); f_(glide(700,1750,TV-TI,.055),TI); vidro(TV,1.75); f_(poc(.8),TV); [m_(pizz(k,.95,1.),TV+.04) for k in(57,61,64,69)]; [f_(toc(88,.55*g),TV+t_) for t_,g in((.34,1.),(.50,.6),(.60,.35))]
exec(open(P0+'/som_vagas.py').read())
Guarda.d.clear()
# ---- mistura em blocos, para caber na memoria
from scipy.ndimage import uniform_filter1d
def nivel(y): y=sosfilt(butter(2,75,'high',fs=SR,output='sos'),y); y=y/np.sqrt((y[np.abs(y)>.01]**2).mean())*.11; return np.tanh(y*1.5)/1.5*1.05
V=np.zeros(n,np.float32)
for k,v in tm.items(): y=nivel(np.load(f'{B}/l_{k}.npy').astype(float))*GAN.get(k,1.); a=int(v['ini']*SR); y=y[:n-a]; V[a:a+len(y)]+=y.astype(np.float32)
du=np.clip(uniform_filter1d(np.abs(V),7200)/.03,0,1); sh=butter(2,500,'high',fs=SR,output='sos'); sl=butter(2,4500,'low',fs=SR,output='sos'); BL=SR*8; est_={}
def meio(nome,x):   # faixa da voz, bloco a bloco
    z=est_.get(nome) or (np.zeros((1,2,2)),np.zeros((1,2,2))); y,z1=sosfilt(sh,x,axis=0,zi=z[0]); y,z2=sosfilt(sl,y,axis=0,zi=z[1]); est_[nome]=(z1,z2); return y
TT=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',REPO+'/assets/som/pipo_tum_pim.wav','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
Mx=np.zeros((n,2),np.float32)
for i in range(0,n,BL):
    d=du[i:i+BL,None].astype(float); a,b=MUS[i:i+BL].astype(float),FX[i:i+BL].astype(float); Mx[i:i+BL]=(a-meio('m',a)*d*.65)*(1-.55*d)*.60+(b-meio('f',b)*d*.4)*(1-.50*d)*.80
del MUS,FX
# onde o fundo encosta na voz, ele abaixa so durante aquela fala
r_=lambda q:np.sqrt((q.astype(float)**2).mean())+1e-9; PIADA={'h6','i1','h3','i7','g5','f10','e6','b5'}; baixa=np.ones(n,np.float32)
for k,v in tm.items():
    a,b=int(v['ini']*SR),min(n,int((v['ini']+v['dur'])*SR)); q=20*np.log10(r_(V[a:b]*1.5)/r_(Mx[a:b])); alvo=4. if k in PIADA else 6.
    if q<alvo: baixa[a:b]=10**((q-alvo)/20)
Mx*=uniform_filter1d(baixa,int(.08*SR))[:,None]
env=np.interp(np.arange(0,n,480)/SR,*ENV); env=np.repeat(env,480)[:n].astype(np.float32); kf=int(.30*SR); env[-kf:]*=np.linspace(1,0,kf); X=(Mx+(V*1.5)[:,None]); X[:len(TT)]+=TT*.30; X*=env[:,None]; X.tofile(B+'/x.f32')
def mede(p,af): r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ac','2','-ar',str(SR),'-i',p,'-af',af+'ebur128=peak=true','-f','null','-'],capture_output=True).stderr.decode(); return float(r.rsplit('I:',1)[1].split('LUFS')[0]),float(r.rsplit('Peak:',1)[1].split('dBFS')[0])
g=0.; LIM='aresample=192000,alimiter=limit=.76:level=0:attack=2:release=70,aresample=48000'
for _ in range(4):
    L,pk=mede(B+'/x.f32',f'volume={g:.2f}dB,{LIM},'); g+=-14-L
    if abs(L+14)<.12: break
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i',B+'/x.f32','-af',f'volume={g:.2f}dB,{LIM}','-t',str(D),'-c:a','pcm_s16le',B+f'/som_{LG}.wav'],check=True); os.remove(B+'/x.f32'); print(LG,'LUFS',L,'pico',pk,'ganho',round(g,2)); q=sorted((20*np.log10(r_(V[int(v['ini']*SR):int((v['ini']+v['dur'])*SR)]*1.5)/r_(Mx[int(v['ini']*SR):int((v['ini']+v['dur'])*SR)])),k) for k,v in tm.items()); print('voz sobre o fundo: mediana',round(q[len(q)//2][0],1),'| as mais apertadas:',' '.join(f'{k} {a:.1f}' for a,k in q[:22]))
