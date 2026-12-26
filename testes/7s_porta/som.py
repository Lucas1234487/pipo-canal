# som do prototipo de 6,6 s: sem fala. Choro para na hora em que ele esquece e volta quando ele lembra; emenda no laco
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); REPO=os.path.dirname(os.path.dirname(P0)); sys.path.insert(0,REPO+'/fila/2027-01-09_SA'); from som_comum import CAB,CAU
B='/tmp/p7'; D=6.6; SEM=7; ENV=([0,D],[1,1]); GAN={}; TP,TV=.80,5.02
exec(CAB)
s_=(D-TV)/12
def seq(t0,i0,i1,v=1.):
    for i in range(i0,i1):
        t=t0+(i-i0)*s_; k_=i%16; b_,ac=AC[(i//16)%4]
        if k_ in(0,8): m_(baixo(b_ if k_==0 else b_+7,s_*6,1.*v),t); m_(dum(.62*v),t)
        if k_==12: m_(baixo(b_+4,s_*3,.7*v),t)
        m_(tek((.85 if k_ in(2,6,10,14) else .34)*v),t)
        if k_ in(0,3,6,8,11,14): [m_(corda(q,.52*v,.55,.35),t+.006*j) for j,q in enumerate(ac)]
        if i%2==0: m_(pifano(FLA[(i//2)%32],s_*1.8,.70*v),t)
seq(TV,0,12); seq(0,12,18)
[f_(toc(70+4*(q%2),.75),.06+q*.203) for q in range(6)]; [f_(toc(70+4*(q%2),.75),4.40+q*.203) for q in range(6)]      # passos descalcos
f_(poc(1.7),TP); f_(glide(900,170,.42,.12),TP+.02); m_(dum(1.1),TP); [f_(papel(.35),TP+.04) for _ in range(1)]                  # a ideia estoura
[f_(toc(92 if q%2 else 88,.34+.02*q),1.40+2.9*(1-(1-q/22)**1.6)) for q in range(22)]                      # relogio que acelera
[(f_(est(filt(R(.05),3200,'high')*np.exp(-T(.05)*50)*.30,.8),t),f_(est(filt(R(.05),4200,'high')*np.exp(-T(.05)*60)*.24,.8),t+.07)) for t in(1.55,1.95,2.35,2.75,4.12,4.46)]      # tesoura da Pipo, para quando ele olha
grilo(1.4,2.9,1.3); [f_(glide(2300+300*(q%2),3100+200*(q%3),.07,.060),3.42+q*.13+(q>2)*.12) for q in range(6)]                                    # grilo de noite, passarinho de manha
f_(glide(300,250,.35,.05),2.30); f_(glide(250,330,.30,.05),4.02)
f_(est(np.sin(2*np.pi*1320*T(.02))*0),0); [f_(sino(q,1.1,1.3),TV+j*.05) for j,q in enumerate((84,88,91,96))]; f_(poc(1.1),TV)
CAU_=CAU.split("for k,v in TM.items():")[0]+"X=MUS*.62+FX*.82; X[:len(TT)]+=TT[:n]*.22\n"+CAU[CAU.index('def lufs(x)'):CAU.index("subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le'")]+"subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le',B+'/som.wav'],input=y.tobytes(),check=True); print('LUFS',lufs(y),'pico',round(float(np.abs(y).max()),2))\n"
exec(CAU_)
