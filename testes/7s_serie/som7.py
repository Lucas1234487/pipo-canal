# som dos videos de 7 s: sem fala, choro da casa, pausa na hora da graca, tudo emendando no laco. python3 som7.py geladeira|armario|oculos|celular saida.wav
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,REPO+'/fila/2027-01-09_SA'); from som_comum import CAB,CAU
CENA,SAI=sys.argv[1:3]; B='/tmp/p8'; D=6.6; SEM={'geladeira':11,'armario':12,'oculos':13,'celular':14}[CENA]; ENV=([0,D],[1,1]); GAN={}
exec(CAB)
def seq(t0,s_,i0,i1,v=1.,mel=1):
    for i in range(i0,i1):
        t=t0+(i-i0)*s_; k_=i%16; b_,ac=AC[(i//16)%4]
        if k_ in(0,8): m_(baixo(b_ if k_==0 else b_+7,s_*6,1.*v),t); m_(dum(.62*v),t)
        if k_==12: m_(baixo(b_+4,s_*3,.7*v),t)
        m_(tek((.85 if k_ in(2,6,10,14) else .34)*v),t)
        if k_ in(0,3,6,8,11,14): [m_(corda(q,.52*v,.55,.35),t+.006*j) for j,q in enumerate(ac)]
        if mel and i%2==0: m_(pifano(FLA[(i//2)%32],s_*1.8,.70*v),t)
def nhac(t,v=1.): [f_(est(filt(R(.05),1900,'high')*np.exp(-T(.05)*55)*.42*v+np.sin(2*np.pi*240*T(.05))*np.exp(-T(.05)*50)*.25*v),t+d) for d in(0,.09)]
def miau(t,d=.42,v=1.,f=760): f_(glide(f,f*1.34,d*.35,.10*v),t); f_(glide(f*1.34,f*.72,d*.65,.10*v),t+d*.35)
def zum(a,b,v=1.): d=b-a; t=T(d); f_(est((np.sin(2*np.pi*60*t)+.6*np.sin(2*np.pi*120*t)+.25*np.sin(2*np.pi*240*t))*np.minimum(1,t*20)*np.minimum(1,(d-t)*30)*.035*v),a)
def passos(a,n,p=.203,v=1.): [f_(toc(70+4*(q%2),.75*v),a+q*p) for q in range(n)]
def voa(t,d,v=1.): x=T(d); f_(est(filt(R(d),1500,'high')*np.sin(np.pi*x/d)**2*.10*v),t)
def tchan(t,ms=(60,63,66,69),d=.5,v=1.): m_(sanfona(ms,d,2.1*v),t); m_(tambor(1.1*v,46,8),t)
if CENA=='geladeira':
    f_(poc(1.5),.0); m_(orgao((60,64,67,72,76),3.2,1.6,.06,.12),.03); [m_(sino(q,.9,1.6),.05+j*.06) for j,q in enumerate((84,88,91,96))]; zum(.05,3.30,1.4); miau(.52,.46); [nhac(t,1.2) for t in(.62,1.86,2.24)]
    [f_(glide(520-40*j,430-40*j,.16,.07),t) for j,t in enumerate((1.06,1.72,2.42))]; f_(glide(420,250,.40,.09),2.58)
    f_(bate(.75),3.33); m_(dum(1.1),3.33); [f_(toc(94+q*2,.42),3.36+q*.045) for q in range(6)]; seq(3.44,.1275,0,24); passos(3.50,5); f_(poc(.9),4.62); [m_(sino(q,.8,1.1),4.64+j*.05) for j,q in enumerate((88,91,95))]; passos(5.26,5); f_(toc(80,.8),6.46); [f_(toc(94+q*2,.42),6.50+q*.03) for q in range(3)]
if CENA=='armario':
    f_(poc(1.4),.02); f_(glide(240,420,.22,.06),0.); seq(0,.1275,0,20); [f_(triang(.9,False),.44+q*.175) for q in range(12)]; [f_(poc(.45),t) for t in(1.0,1.72,2.42)]
    voa(2.60,.44,2.); f_(papel(.5),3.02); m_(dum(.6),3.02); tchan(3.0,(62,65,68,71),.34,1.1); f_(glide(300,180,.24,.06),3.36); f_(bate(.6),3.60); f_(glide(500,760,.10,.06),3.62)
    [f_(toc(92 if q%2 else 88,.75),3.85+q*.25) for q in range(9)]; [m_(corda(q,.7,.8,.35),t) for q,t in((55,4.35),(58,4.60),(61,4.85),(64,5.10))]; [m_(sino(q,1.0,1.4),3.90+j*.055) for j,q in enumerate((79,84,88,91,96))]; miau(3.98,.36,.8,900); f_(glide(330,520,.20,.07),5.42); nhac(6.13,1.3); nhac(6.30,.8); [m_(tek(.5+.08*q),5.96+q*.064) for q in range(10)]; m_(corda(67,.6,.5,.35),6.34); m_(corda(71,.6,.5,.35),6.47)
if CENA=='oculos':
    TV=5.02; s_=(D-TV)/12; seq(TV,s_,0,12); seq(0,s_,12,29)
    for k,t0,d in((0,.02,.78),(1,.44,.74),(2,.84,.74),(3,1.24,.74),(4,1.60,.74),(6,5.02,.74),(5,5.44,.80),(2,5.86,.72)):
        f_(glide(340+40*k,820+50*k,.16,.055),t0); t1=(t0+d)%D; f_(toc(64+3*k,.7),t1); f_(papel(.22),t1)
        if k==4: [f_(glide(620,430,.07,.10),t0+.22+q*.12) for q in range(2)]
        if k==5: [m_(sino(q,.6,.9),t0+.1+j*.04) for j,q in enumerate((93,98))]
    tchan(2.60,(57,60,63,66),.62,1.2); miau(2.80,.55,1.2); f_(glide(900,300,.24,.08),3.80); x=T(.74); f_(est(np.sin(2*np.pi*(170+14*np.sin(2*np.pi*3*x))*x)*np.sin(np.pi*x/.74)*.13),3.88); [f_(glide(1500+120*(q%2),1900,.06,.05),4.02+q*.12) for q in range(4)]
    [m_(sino(q,1.2,1.5),4.60+j*.045) for j,q in enumerate((84,91,96,100))]; f_(poc(.6),4.60); f_(toc(84,.6),2.34)
if CENA=='celular':
    PZ=(45,52,57,52,44,52,56,52,43,52,55,52,42,50,54,50); p=.2
    def furtivo(a,i0,i1): [ (m_(corda(PZ[i%16]+12,1.6,.5,.4),a+(i-i0)*p),m_(tek(.6),a+(i-i0)*p+p/2),(m_(pifano(69+(0,3,7,6)[(i//4)%4],.12,1.0),a+(i-i0)*p) if i%4==2 else None)) for i in range(i0,i1)]
    furtivo(5.6,0,5); furtivo(0.,5,17); grilo(0,2.4,1.5); grilo(5.5,6.5,1.5)
    f_(glide(1500,2100,.08,.06),.62); f_(glide(1500,2100,.08,.06),.74); f_(ronco(.42,.55),1.10); f_(glide(420,300,.18,.06),6.20)
    for b in(2.50,2.82):
        [m_(sino(q,2.0,1.1),b+j*.065) for j,q in enumerate((76,79,84,79))]; x=T(.26); f_(est(filt(((150*x)%1-.5)*np.minimum(1,x*80)*np.minimum(1,(.26-x)*60),900)*.42),b)
    voa(3.10,.26,1.4); f_(poc(.8),3.30)
    [f_(sanfona((67+(0,3,-2,5,1,4)[q%6],),.13,7.),3.42+q*.16) for q in range(3)]; [f_(sanfona((55+(0,4,2,7,-1,5,3,6)[q%8],),.12,9.),3.95+q*.142) for q in range(8)]; m_(tambor(.9,46,9),5.02)
    f_(toc(90,.9),5.36); f_(glide(440,430,.10,.06),5.40); voa(5.34,.28,1.4)
CAU_=CAU.split("for k,v in TM.items():")[0]+"X=MUS*.62+FX*.82; X[:len(TT)]+=TT[:n]*.22\n"+CAU[CAU.index('def lufs(x)'):CAU.index("subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le'")]+"subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',SAI],input=y.tobytes(),check=True); db=lambda a,b:round(20*np.log10(np.sqrt((y[int(a*SR):int(b*SR)]**2).mean())+1e-9),1); print(CENA,'LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2),'dB por segundo',[db(k,min(D,k+1)) for k in range(7)])\n"
exec(CAU_)
