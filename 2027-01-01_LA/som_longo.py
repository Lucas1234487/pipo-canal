# Som do longo: voz + trilha original por capitulo + efeitos ligados a imagem. python3 som_longo.py -> /tmp/la01/mix_pt.wav, mix_fb.wav, mix_en.wav (-14 LUFS)
import os,sys,json,subprocess,types
if len(sys.argv)>1: sys.argv_lg=tuple(sys.argv[1].split(','))
os.environ['LONGO16']='1'; P0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,P0)
todo=open(P0+'/som.py').read(); src=todo.split("SIL=[]; F=0")[0]+'\n'+next(l for l in todo.split('\n') if l.startswith('def ler(p)'))+'\n'+'def nivel'+todo.split('def nivel',1)[1].split('FL=K.falas')[0]; sys.argv=['som','tapa']; exec(src,globals()); sys.argv=['x','n']
import longo as G
from scipy.ndimage import uniform_filter1d as media
TOT=G.TOTAL; FIMC=G.FIMC; n=round(FIMC*SR); MUS=np.zeros((n,2)); FX=np.zeros((n,2)); L=G.L; b_=G.bounds; rng=np.random.default_rng(27)
CENA_T={k:(b_[a],b_[b+1]) for k,(a,b) in G.CENAS.items()}
def fundo_cena(k):
    x=np.load(f'{B}/{k}/fundo.npy').astype(float); a,z=CENA_T[k]; m=min(x.shape[1],int((z-a)*SR)); f=np.ones(m); f[-int(.5*SR):]=np.linspace(1,0,int(.5*SR)); i=int(a*SR); MUS[i:i+m]+=x[0,:m]*f[:,None]; FX[i:i+m]+=x[1,:m]*f[:,None]
for k in CENA_T: fundo_cena(k)
# ---- capitulos de acervo: mesma escala (re), cada um com instrumento e pulso proprios
seg=[(1,CENA_T['tapa'][1],G.CART[0][1]),(2,G.CART[0][1],G.CART[1][1]),(3,CENA_T['jano'][1],G.CART[2][1]),(4,G.CART[2][1],G.CART[3][1]),(5,G.CART[3][1],G.CART[4][1]),(7,G.CART[5][1],FIMC)]
def lira(m,v=1.,d=1.6,p=.5): return corda(m,v,.35,d,p)
for c,a,z in seg:
    fecha=next((x[0] for x in G.CART if a<x[0]<z),z); d=fecha-a
    if c==1:   # depois da festa: dedilhado esparso, grave quente
        bt=60/76; AC=[(38,57,62,65),(34,58,62,65),(41,57,60,65),(36,55,60,64)]
        for i in range(int(d/(bt/2))):
            t=a+i*bt/2; s=i%8; ch=AC[i//8%4]
            if s in(0,3,5,6): soma(MUS,corda(ch[1+(s*3+i//8)%3]+12,.5 if s else .62,.45,2.2,.35+.1*(s%4)),t)
            if s==0: soma(MUS,baixo(ch[0],bt*3.4,.75),t); soma(MUS,pedal(ch[1:],bt*4+1.,.8,1100),t)
            if s==4 and i>16: soma(MUS,aro(.35),t)
            if s in(2,6) and t-a>13 and t-a<36: soma(MUS,tambor(.32,64,10),t)
    elif c==2:   # tambor de moldura e lira em modo frigio, mais leve que no tapa
        bt=60/92; es=[50,51,54,55,57,58,60,62]; rf=[0,2,4,3,2,1,2,0]
        for i in range(int(d/(bt/2))):
            t=a+i*bt/2; s=i%8; q=(t-a)/d
            if s in((0,3,6) if .12<q<.62 else (0,)): soma(MUS,tambor(.6 if s==0 else .38),t)
            if s in(2,7) and .2<q<.62: soma(MUS,aro(.4),t)
            if s%2==0 or .12<q<.55: soma(MUS,lira(es[rf[(i+i//8)%8]]+(12 if i%32>23 else 0),.42,1.6,.35+.3*(i%2)),t)
            if s==0: soma(MUS,pedal((38,45,50) if i//8%2==0 else (39,46,51),bt*4+1.,.9),t)
    elif c==3:   # marcha baixa: metais curtos e caixa
        bt=60/88; AC=[(38,50,57,62),(43,50,55,59),(45,52,57,61),(38,50,54,57)]
        for i in range(int(d/(bt/2))):
            t=a+i*bt/2; s=i%8; ch=AC[i//8%4]
            if s in(0,4): soma(MUS,tambor(.6,52,6),t); soma(MUS,baixo(ch[0]+(7 if s==4 else 0),bt*1.5,.75),t)
            if s in(2,6,7): soma(MUS,aro(.5 if s!=7 else .3),t)
            if s in(0,3,4): soma(MUS,metal(ch[1+s%3],bt*.5,.55),t); soma(MUS,metal(ch[2],bt*.45,.35),t)
            soma(MUS,corda(ch[1+[0,1,2,1][s%4]]+12,.26,.5,1.,.6),t)
    elif c==4:   # valsa de caixinha: caderno e vela; depois das 1802 entra o pulso da piada
        bt=60/104; AC=[(38,62,65,69),(43,62,67,70),(36,60,64,67),(41,60,65,69)]; joc=b_[next(i for i,l in enumerate(G.RL) if l['trecho']=='C4T8')]
        for i in range(int(d/bt)):
            t=a+i*bt; s=i%3; ch=AC[i//6%4]
            if s==0: soma(MUS,baixo(ch[0],bt*2.4,.6),t); soma(MUS,pedal(ch[1:],bt*3+.8,.55,1300),t)
            else: soma(MUS,corda(ch[1+s],.30,.6,1.,.6),t)
            if i%2==0: soma(MUS,sino([74,77,81,79,77,74,72,76][i//2%8],.55,1.8),t)
            if t>joc: soma(MUS,corda(ch[1]+(12 if s==2 else 0),.34,.9,.5,.4),t+bt/2); s==0 and soma(MUS,aro(.35),t)
    elif c==5:   # palmas e cordas curtas, claro
        bt=60/108; AC=[(43,59,62,67),(40,59,64,67),(36,60,64,67),(38,57,62,66)]; tq=b_[next(i for i,l in enumerate(G.RL) if l['trecho']=='C5T7')]
        for i in range(int(d/(bt/2))):
            t=a+i*bt/2; s=i%8; ch=AC[i//8%4]; cal=tq-.2<t<tq+3.4
            soma(MUS,corda(ch[[1,3,2,3,1,2,3,2][s]]+(12 if s in(1,6) else 0),.36,.8,.7,.35+.05*s),t)
            if s in(0,5) : soma(MUS,baixo(ch[0],bt*1.3,.7),t)
            if not cal:
                if s in(2,6): soma(MUS,palma(.42),t)
                if s in(0,3,4): soma(MUS,tambor(.34,70,12),t)
    else:   # a porta: junta tudo e abre em re maior
        bt=60/84; AC=[(38,57,62,66),(35,54,59,62),(43,55,59,62),(45,57,61,64)]; mn=b_[next(i for i,l in enumerate(G.RL) if l['trecho']=='C7T5')]
        for i in range(int(d/(bt/2))):
            t=a+i*bt/2; s=i%8; ch=AC[i//8%4]; q=(t-a)/d
            if mn-.55<t<mn+.9: continue
            f=.5+.5*min(1,q*1.4)
            soma(MUS,corda(ch[1+[0,1,2,1,0,2,1,2][s]]+12,.40*f+.1,.6,1.6,.35+.04*s),t)
            if s==0: soma(MUS,baixo(ch[0],bt*3,.8*f),t); soma(MUS,pedal((ch[0]+12,*ch[1:]),bt*4+1.2,1.1*f,1000+900*q),t)
            if q>.35 and s in(0,3,6): soma(MUS,tambor(.45*f),t)
            if q>.6 and s in(0,4): soma(MUS,sino(ch[1+(i//4)%3]+12,.6,2.2),t)
        soma(MUS,pedal((38,45,50,54,57,62),4.2,1.6,1600),z-4.); soma(MUS,sino(74,1.2,4.),z-3.4)
# ---- efeitos: cada copia que cai na mesa, porta que bate, papel
def ruido(d,lo,hi,v=.05,mov=.2): N=int(d*SR); x=filt(filt(rng.normal(0,1,(N,2)),hi),lo,'high'); t=np.arange(N)/SR; k=.6+.4*np.sin(2*np.pi*mov*t+rng.random()*6); e=np.minimum(1,np.minimum(t/.5,(d-t)/.5)); return x/x.std()*(k*e)[:,None]*v
def foguete(v): t=T(1.6); return est(filt(R(1.6),500+400*rng.random())*np.exp(-t*4)*np.minimum(1,t/.003)*v,rng.random())
def fogo(d,v=.03): x=np.zeros((int(d*SR),2)); [x.__setitem__(slice(i,i+240),x[i:i+240]+(rng.normal(0,1,(240,2))*np.exp(-np.arange(240)/40)[:,None]*rng.random()*v*4)) for i in rng.integers(0,len(x)-300,int(d*14))]; return x+ruido(d,80,500,v*.5)
for s in G.SH:
    a,d=s['a'],s['b']-s['a']; soma(FX,vento(.28,.42),a-.14); soma(FX,papel(.62 if s['tp']!='F' else .5),a+.13); soma(FX,toc(43 if s['tp']!='R' else 40,.42),a+.14)
    if s['tp']=='F': soma(FX,vento(1.0,.5,100,1200,.8),a+.5)
    if s['tp']=='R': soma(FX,papel(.6),a+.38); soma(FX,toc(47,.6),a+.39)
    if s['tp']=='C': [(soma(FX,papel(.7),G.palavra_t(s['i'],w)-.1),soma(FX,toc(45+3*k,.7),G.palavra_t(s['i'],w)-.09),soma(FX,sino(74+4*k,.5,1.),G.palavra_t(s['i'],w)+.2)) for k,w in enumerate(('ano','mês','semana'))]
    m=s['m']
    if m in('v134017','v326677'): [soma(FX,foguete(.16+.16*rng.random()),a+rng.random()*d) for _ in range(int(d*2))]
    if m in('v4006','v148597','v217850'): soma(FX,ruido(d+.6,150,1500,.045,.17),a-.2)
    if m in('v107189',): soma(FX,fogo(d+.2),a)
    if m in('v15629','v224421'): [soma(FX,toc(88,.12),a+.2+k*.5) for k in range(int(d/.5))]
    if m in('v63970','v98983','v153991','v6714','v43496'): soma(FX,ruido(d+.6,90,420,.035,.1),a-.2)
    if m in('v11832','v1275'): soma(FX,ruido(d+.6,300,1400,.03,.4),a-.2)
    if m in('rec_moeda','moeda_jano'): soma(FX,sino(93,.9),a+.40)
    if m=='v84005': soma(FX,papel(.5,.4),a+d*.5)
for a,b,p,s_,i in G.TX: soma(FX,papel(.55),a); s_ and soma(FX,papel(.4),a+.25)
for i,t in ((next(i for i,l in enumerate(G.RL) if l['trecho']=='C5T9'),0),): t1,t2=G.palavra_t(i,'quarenta'),G.palavra_t(i,'quatro'); [soma(FX,sino(62+[0,2,4,7,9,12][j],.45,.7),t1+j*.12) for j in range(6)]; soma(FX,toc(45,.8),t2+.1)
i=14; soma(FX,tapa_(.32),G.palavra_t(i,'justo')-.1); soma(FX,tapa_(.42),G.palavra_t(i,'justo')+.32)
for f,a,c in G.CART:
    soma(FX,vento(.4,.8,100,1500,.9),f); soma(FX,porta(1.),f+.36); soma(FX,papel(.8),f+.62); soma(FX,toc(43,.7),f+.63)
    if c not in(3,6): soma(FX,vento(.6,.7,100,1800,.3),a-.05); soma(FX,porta(.35),a+.35)
# reverberacao leve nos capitulos
t=np.arange(int(1.8*SR))/SR; ir=filt(rng.normal(0,1,(len(t),2)),3400)*np.exp(-t*3.2)[:,None]; ir/=np.sqrt((ir**2).sum(0))
MUS+=.20*np.column_stack([oaconvolve(MUS[:,k],ir[:,k])[:n] for k in(0,1)]); FX+=.10*np.column_stack([oaconvolve(FX[:,k],ir[:,k])[:n] for k in(0,1)])
# nivela a trilha entre capitulos e cenas
TTs=np.arange(n)/SR; g=np.ones(n)
for a,z in [(x[1],x[2]) for x in seg]+list(CENA_T.values()): i,j=int(a*SR),int(z*SR); r=np.sqrt((MUS[i:j]**2).mean()); g[i:j]=.075/max(r,1e-4)
MUS*=media(g,int(.15*SR))[:,None]
def silencio(x,a,z):
    e=np.ones(n); i,j=int(a*SR),int(z*SR); e[i:j]=0; return x*media(e,int(.05*SR))[:,None]
mn=b_[next(i for i,l in enumerate(G.RL) if l['trecho']=='C7T5')]; MUS=silencio(MUS,mn-.5,mn+.75)
for k,(x,y) in dict(tapa=(22.14,22.76),palavra=(28.02,28.44),jano=(27.88,28.28)).items(): MUS=silencio(MUS,CENA_T[k][0]+x,CENA_T[k][0]+y); FX=silencio(FX,CENA_T[k][0]+x,CENA_T[k][0]+y)
FX=np.tanh(FX*1.1)/1.1
# ---- encerramento com voz inglesa
sys.path.insert(0,'/home/claude/cena_final_longo')
def fecho_en():
    o=B+'/fecho/fecho_en.wav'
    if os.path.exists(o): return o
    import final_longo as FL,som as SM
    f=[("Se você gostou, curte.","+8%","-1Hz"),("Segue o PipoPop.","+8%","-1Hz"),("E comenta:","+4%","-1Hz"),("Qual palavra você vai trocar?","+4%","-1Hz")]; ce=FL.Cena('papel',False,11.0,falas=f); ps=ce.ps; J=[(ps[i+1][0] if i<3 else ps[i][1]+1.2)-ps[i][0]-.05 for i in range(4)]
    y=[ingles(t,j) for t,j in zip(("If you liked it, hit like.","Follow PipoPop.","And tell us:","Which word will you change?"),J)]; ce.falas=[(a,v.astype(float),c) for (a,_,c),v in zip(ce.falas,y)]; ce.ps=[(ps[i][0],ps[i][0]+len(y[i])/SR) for i in range(4)]; SM.mixa(ce,o); return o
def grava(x,p): subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',p],input=x.astype(np.float32).tobytes(),check=True)
def limita(x,l): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'aresample=192000,alimiter=limit={l}:level=0:attack=2:release=70,aresample={SR}','-f','f32le','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32).reshape(-1,2)
_s=[sys.modules.pop(x,None) for x in('som','voz')]
for lg in(sys.argv_lg if hasattr(sys,'argv_lg') else ('pt','en')):
    V=np.zeros(n); ap=[]
    for i in range(G.NL):
        s=L[i]['start']; prox=(L[i+1]['start'] if i+1<G.NL else FIMC)
        if lg=='pt': y=ler(f'{B}/work/aud/l{i}.wav').mean(1)
        else:
            c=next((x[0] for x in G.CART if s<x[0]<prox),prox); y=ingles(LE['lines'][i],min(prox,c+.6)-s-.10)
        y=nivel(y); a=int(s*SR); e=min(n,a+len(y)); V[a:e]+=y[:e-a]
    V*=1.5; en=media(np.abs(V),7200); du=np.clip(media(np.clip(en/.03,0,1),int(.18*SR)),0,1)[:,None]; med=lambda x:filt(filt(x,500,'high'),4500); M_=(MUS-med(MUS)*du*.6)*(1-.55*du)*.80+(FX-med(FX)*du*.6)*(1-.68*du)*.8; X=V[:,None]+M_
    o=[]; bl=int(.4*SR)
    for i in range(0,n-bl,bl):
        r=np.sqrt((V[i:i+bl]**2).mean()); r>.05 and o.append((20*np.log10(r/(np.sqrt((M_[i:i+bl]**2).mean())+1e-9)),i/SR))
    print(lg,'voz acima do fundo dB: mediana',round(float(np.median([x[0] for x in o])),1),'pior 10%',round(float(np.percentile([x[0] for x in o],10)),1),'piores',[(round(a,1),round(b,1)) for a,b in sorted(o)[:6]])
    gn=1.
    for _ in range(3): Y=limita(X*gn,.76); gn*=10**((-14-lufs(Y))/20)
    Y=limita(X*gn,.76)[:n]; Y=np.pad(Y,((0,n-len(Y)),(0,0))); Y=Y*np.clip((n-np.arange(n))/(.35*SR),0,1)[:,None]
    for v,f in ((('pt',B+'/fecho/fecho_som.wav'),('fb',B+'/fecho/fecho_fb_som.wav')) if lg=='pt' else (('en',fecho_en()),)):
        Z=np.concatenate([Y,ler(f)[:round(11*SR)]]); m=round(TOT*SR); Z=np.pad(Z,((0,max(0,m-len(Z))),(0,0)))[:m]; grava(Z,f'{B}/mix_{v}.wav'); print(v,'LUFS',lufs(Z),'pico',round(float(np.abs(Z).max()),2),'dur',len(Z)/SR,flush=True)
