# linha do tempo do short que responde o comentario (47,4 s). python3 filme.py folha|grande saida.jpg t t t | corpo saida.mkv A q0 q1
from papel import *
B='/tmp/cuba4'; TM=json.load(open(B+'/timing.json')); FIM=47.4; w_=lambda k,i:TM[k]['palavras'][i][1]
N0=[w_('n0',i) for i in range(19)]; IDX=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,18,19,20,21,22]; TM['n0']['palavras'][5][0]='#%@!'
AD=1.30; ABRE,T3,T4,T5,T6,T7,T8,T9=6.98,13.34,19.24,25.02,28.86,33.74,39.62,42.98
def zum(im,z,cx,cy,sh=(0,0)): M=cv2.getRotationMatrix2D((cx,cy),0,z); M[:,2]+=sh; return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
sobe=lambda t,a,b=1e9,d=700,f=13,k=8: d*(1-min(1.08,mola(t,a,f,k)))+(d*sm(b,b+.28,t) if t>b else 0)      # deslocamento para baixo: nasce em a, some em b
cai=lambda t,a,b=1e9,d=900,f=13,k=7: -sobe(t,a,b,d,f,k)
pop=lambda t,a,b=1e9: mola(t,a,15,9)*(1-sm(b,b+.14,t)) if t>a else 0.
bal=lambda t,f=0.,a=2.,w=2.4: a*math.sin(t*w+f)
# ---------- cenarios
def _ceu1(c): c.rectangle(0,0,W,H); c.set_source(grad(0,650,0,1300,(0,(126,206,226)),(1,(226,242,226)))); c.fill(); [(c.new_path(),c.move_to(860,800),c.line_to(860+1400*math.cos(a),800+1400*math.sin(a)),c.line_to(860+1400*math.cos(a+.13),800+1400*math.sin(a+.13)),c.close_path(),cor(c,(255,255,255,.20)),c.fill()) for a in np.arange(0,6.28,.262)]
def _ceu2(c): c.rectangle(0,0,W,H); c.set_source(grad(0,650,0,1500,(0,(84,74,150)),(.55,(236,128,130)),(1,(255,206,140)))); c.fill(); elip(c,560,1240,150,150,(255,232,170),0)
def _ceu3(c): c.rectangle(0,0,W,H); c.set_source(grad(0,650,0,1500,(0,(30,40,100)),(1,(96,84,150)))); c.fill(); r=np.random.default_rng(6); [elip(c,r.uniform(80,1000),r.uniform(690,1050),a,a,(255,250,226),0) for a in r.uniform(2,4.6,46)]
CEU1,CEU2,CEU3=fundo(_ceu1),fundo(_ceu2),fundo(_ceu3); NUVP=rec(lambda c:nuvem(c,0,0),330,170,96,90,b=0); SOLP=rec(lambda c:elip(c,0,0,74,74,(255,214,84),0),180,180,90,90)
MOT,TFL,TVE,TNY,T20=placa(['O MOTIVO'],z=58),placa(['FLÓRIDA'],(255,226,120),44,INK,0),placa(['VENEZUELA'],(255,226,120),40,INK,0),placa(['NOVA YORK'],(255,226,120),40,INK,0),placa(['20 HORAS'],(214,34,50),62,BR,0); KM=placa(['145 km'],(214,34,50),62,BR,0); NEG=placa(['CUBA','NEGA'],z=74); CCO,CPI=placa(['COM O','COMENTÁRIO'],(214,222,236),52,INK,520),placa(['COM A','PIPO'],(255,212,70),66,INK,520)
SEL={k:carimbo(k,q,z) for k,q,z in(('ELE DEU UM',(20,124,80),46),('FALTA PROVA',(206,34,50),46),('OPINIÃO',(36,84,190),48),('O PAÍS, SIM',(206,34,50),46),('O POVO, NÃO',(20,124,80),46),('NÃO BASTA',(214,24,38),118),('ACUSADO',(214,24,38),104))}
def bate(im,l,x,y,t,a,g=-6,e=1.): return cola(im,l,x,y,e*(1+1.3*math.exp(-(t-a)*20)),g) if t>=a else im
def ondas(ce,t,i,y,v,f=0.): return gruda(ce,OND[i],540+34*math.sin(t*v+f),y+203+6*math.sin(t*v*1.7+f),1.,0,(0,-10))
def mar2(t,foto=False):
    ce=CEU1.copy(); ce=pende(ce,SOLP,880,690+cai(t,7.1,d=300),1.,bal(t)); ce=pende(ce,NUVP,600+bal(t,1,14,.8),720,.9,bal(t,1)); ce=pende(ce,NUVP,250+bal(t,3,14,.7),1010,.6,bal(t,2)) if 0 else ce
    dy=cai(t,7.15,d=520); [fio(ce,(x,OY),(x,y+dy)) for x,y in((130,700),(330,720))]; ce=gruda(ce,FLO,272,848+dy,.70,bal(t,0,1.2)); ce=ondas(ce,t,0,1222,1.3)
    for k,(x,a) in enumerate(((590,10.17),(742,10.32))): ce=boneco(ce,MIS,x,1500+sobe(t,a,d=560),.72,(-5,6)[k]+bal(t,k,1.5,5)) if t>a else ce
    ce=gruda(ce,CUB,668,1298+sobe(t,7.35,d=420)+5*math.sin(t*2.2),.92,bal(t,1,1.4))
    if t>10.92 and not foto:
        u=sm(10.92,11.86,t); a,b=(452,1036),(560,1232)
        for i in range(8):
            if i/8<u: p,q=i/8,min(u,i/8+.075); cv2.line(ce,(int(mix(a[0],b[0],p)),int(mix(a[1],b[1],p))),(int(mix(a[0],b[0],q)),int(mix(a[1],b[1],q))),(50,34,214),11,cv2.LINE_AA)
        for p in((a,) if u<1 else (a,b)): cv2.circle(ce,p,15,(255,255,255),-1,cv2.LINE_AA); cv2.circle(ce,p,10,(50,34,214),-1,cv2.LINE_AA)
        ce=gruda(ce,KM,742,1100,pop(t,11.88)*(.92+.05*math.sin(t*5)),-4)
    for k,(x,y,a) in enumerate(((560,800,9.37),(740,900,9.55),(912,790,9.73))):
        if t>a: ce=pende(ce,DRO,x+bal(t,k*2,16,1.9),y+cai(t,a,d=420),.60,bal(t,k,7,3.1))
    ce=ondas(ce,t,1,1352,1.6,2.); ce=boneco(ce,TRS if t<10.2 else TRB if t<12.6 else TRS,246,1716+sobe(t,7.75,13.0 if not foto else 0)+8*abs(math.sin(t*6))*(8<t<9.4),.52,bal(t,0,2.4,3)) if t>7.75 else ce
    ce=boneco(ce,MOT,452,1690+sobe(t,8.02,10.72),.80,4+bal(t,1,4,5)) if 8.02<t<11.1 else ce; ce=ondas(ce,t,2,1430,1.9,4.); return gruda(ce,TFL,292,790,pop(t,12.50) if not foto else 0,-5)
def lente(ce,x,y,r=86,z=1.42):
    x,y=int(x),int(y); R=int(r/z); y0,x0=max(OY,y-R),max(OX,x-R); v=ce[y0:y+R,x0:x+R]
    if min(v.shape[:2])<20: return ce
    g=cv2.resize(v,None,fx=z,fy=z); h,w=g.shape[:2]; k=np.zeros((h,w),np.uint8); cv2.circle(k,(int((x-x0)*z),int((y-y0)*z)),r,255,-1); X,Y=x-int((x-x0)*z),y-int((y-y0)*z); X1,Y1=min(W,X+w),min(H,Y+h); d=ce[Y:Y1,X:X1]; d[k[:Y1-Y,:X1-X]>0]=g[:Y1-Y,:X1-X][k[:Y1-Y,:X1-X]>0]; return ce
_mf={}
def fotos(t):
    if 'm' not in _mf: _mf['m']=(mar2(13.33,True)*np.float32([.62,.50,.46])).astype(np.uint8)
    ce=_mf['m'].copy(); s0=18.10
    for k,(x,y,a) in enumerate(((276,850,13.70),(548,800,14.34),(816,862,14.98))):
        d=cai(t,a,d=760)-(900*sm(s0,s0+.3,t)); ce=pende(ce,FOT[k],x,y+d,.80,bal(t,k*1.7,3.4,2.2)) if t>a else ce
    if 15.95<t<17.9: u=sm(16.0,17.42,t); x,y=mix(40,900,u),1040+70*math.sin(u*9); y+=700*sm(17.6,17.9,t); ce=gruda(lente(ce,x,y),LUP,x+70,y+70,1.)
    ce=bate(ce,SEL['NÃO BASTA'],540,1070,t,17.50,-8,.80) if t<s0+.12 else ce
    if t>s0: ce=boneco(ce,OFI[int((t-s0)*4.4)%2],690,1716+sobe(t,s0),.72,5*math.sin((t-s0)*13.8)); ce=boneco(ce,NEG,322,1640+sobe(t,18.52),.84,-5+bal(t,0,4,6)) if t>18.5 else ce
    return clarao(ce,t,15.26,.14,.75)
def trib(c): forma(c,[(-190,-100),(190,-100),(168,260),(-168,260)],(150,92,62),10,.02,lambda c:(cor(c,(120,70,48)),[(c.rectangle(x,-60,96,400),c.fill()) for x in(-150,-48,54)])); ret(c,-216,-132,432,44,8,(196,128,84),10)
TRIB=rec(trib,470,460,235,160)
def venez(t):
    ce=CEU2.copy(); a=T4; ce=pende(ce,NUVP,300+bal(t,0,20,.7)-(t-a)*22,720,.9,bal(t)); ce=pende(ce,NUVP,760-(t-a)*30,840,.62,bal(t,2)); ce=gruda(ce,NYC,790,1176+sobe(t,a+.10,d=900),.80); vx=-520*sm(21.95,22.35,t); ce=gruda(ce,VEN,322+vx,1290+sobe(t,a+.04,d=600),.80); ce=gruda(ce,TVE,310+vx,1430,pop(t,19.75),-4) if vx>-400 else ce
    if 20.5<t<22.4: u=(t-20.55)/1.45; x,y=mix(-240,1240,u*u*(3-2*u) if u<1 else 1),mix(1010,900,u)+10*math.sin(t*9); fio(ce,(OX,1000),(OX+OW,836)); ce=gruda(ce,AVI,x,y,.72,-6+2*math.sin(t*8))
    ce=gruda(ce,TNY,770,1430,pop(t,21.32,22.1),3)
    if t>21.9:
        ce=boneco(ce,MADV,470,1752+sobe(t,21.95),.70,bal(t,0,2.,4) if t<24.05 else 5*math.sin((t-24.05)*15)*math.exp(-(t-24.05)*1.2)); ce=gruda(ce,TRIB,470,1450+sobe(t,21.92,d=520),1.0); ce=gruda(ce,DOS,248,1240+cai(t,22.62,d=800),.80,-8+bal(t,0,2)) if t>22.6 else ce
        h=-46+58*max(0,1-abs(t-22.10)/.10)+58*max(0,1-abs(t-22.46)/.10); ce=gruda(ce,MART,850,1330+sobe(t,21.95),.92,h); ce=bate(ce,SEL['ACUSADO'],470,812,t,22.12,-5,.86) if t<24.06 else ce
    return pop_bal(ce,t)
INOC=balx((255,255,255),'SOU INOCENTE',66)
def pop_bal(ce,t): return gruda(ce,INOC,640,846,pop(t,24.22)*.92,-3) if t>24.2 else ce
def janelas(ce,t,volta=None):
    r=np.random.default_rng(2); O=r.permutation(len(JAN))
    for i,(x,y) in enumerate(JAN):
        a=31.61+O[i]*.045; X,Y=540+(x-560)*.82,1151+(y-425)*.82
        if t<a or (volta and t>volta+O[i]*.03): cv2.rectangle(ce,(int(X-24),int(Y-40)),(int(X+24),int(Y+40)),(110,214,255),-1); cv2.line(ce,(int(X),int(Y-40)),(int(X),int(Y+40)),(60,120,170),5); cv2.line(ce,(int(X-24),int(Y-6)),(int(X+24),int(Y-6)),(60,120,170),5)
    return ce
CALC=rec(lambda c:(cor(c,(70,66,104)),c.rectangle(0,0,1160,150),c.fill()),1160,150,0,0,b=6)
def havana(t,volta=None):
    ce=CEU3.copy(); dy=sobe(t,T6-.1,d=700); ce=gruda(ce,HAV,540,1151+dy,.82); ce=janelas(ce,t,volta) if abs(dy)<2 or t>T6+.6 else ce; ce=gruda(ce,CALC,540,1530,1.)
    if 32.05<t<T7+.3:
        y=742+cai(t,32.08,T7-.1); ce=pende(ce,REL,790,y,.98,bal(t)); g=(PAD+140)*.98-PAD*.98; k=min(20.,20*sm(32.15,32.95,t)); [cv2.line(ce,(790,int(y+g)),(int(790+l*math.sin(a)),int(y+g-l*math.cos(a))),(34,20,24),e,cv2.LINE_AA) for l,a,e in((56,k*math.tau/12,15),(84,k*math.tau*1.0,10))]; ce=gruda(ce,T20,420,850,pop(t,32.60,T7-.1),-5)
    return ce
FILA_=[(540,1420,.62,1,34.22)]+[(x,1424,.60,j,a) for x,j,a in((252,3,35.40),(828,0,35.56))]+[(x,1322,.44,j,a) for x,j,a in((388,5,35.80),(692,2,35.92),(150,6,36.10),(930,4,36.22))]+[(x,1236,.33,j,a) for x,j,a in((540,3,36.44),(290,2,36.52),(790,6,36.60),(130,1,36.70),(410,4,36.78),(670,0,36.86),(950,5,36.94))]
def velas(t): return [(x+112*e,y+147*e-300*e+sobe(t,a,d=300)*0-(26*e*2 if t>38.3 else 0),e,a) for x,y,e,j,a in FILA_ if t>a+.12]
def povo_(ce,t):
    lev=26*sm(38.3,38.6,t)
    for x,y,e,j,a in sorted(FILA_,key=lambda p:p[2]):
        if t<=a: continue
        Y=y-150*e+sobe(t,a,d=360)-lev*e*2; g=bal(t,x,1.6,2.1); ce=gruda(ce,POV[j],x,Y,e,g)
        if t>a+.12: ce=gruda(ce,CHAM[int(t*9+x)%3],x+112*e,Y+147*e-48*e*.9,e*.9*min(1,(t-a-.12)*6),0,(0,0))
    return ce
def rua_(t):
    ce=povo_(havana(t,42.0 if t>41.3 else None),t); L=[(x+112*e,y-150*e+147*e-60*e-26*sm(38.3,38.6,t)*e*2,190*e+90,(255,176,92),.92*treme_v(t+x)*min(1,(t-a-.12)*5)) for x,y,e,j,a in FILA_ if t>a+.12]; d=sm(41.35,41.95,t); q=mc((86,84,150),(255,250,240),d); return acende(ce,q,L)
def _ceu5(c): c.rectangle(0,0,W,H); c.set_source(rgrad(540,1330,900,(0,(255,226,150)),(1,(240,150,90)))); c.fill(); [(c.new_path(),c.move_to(540,1330),c.line_to(540+1500*math.cos(a),1330+1500*math.sin(a)),c.line_to(540+1500*math.cos(a+.13),1330+1500*math.sin(a+.13)),c.close_path(),cor(c,(255,255,255,.24)),c.fill()) for a in np.arange(0,6.28,.262)]
CEU5=fundo(_ceu5)
def _med():
    s,c=S(800,470)
    for a0,a1,q in((math.pi,math.pi*1.5,(60,164,110)),(math.pi*1.5,2*math.pi,(66,132,206))): c.new_path(); c.move_to(400,420); c.arc(400,420,360,a0,a1); c.close_path(); pinta(c,q,11)
    elip(c,400,420,190,190,(255,251,240),11,0,math.pi,2*math.pi); [risco(c,[(400+math.cos(a)*352,420+math.sin(a)*352),(400+math.cos(a)*(318 if k%3 else 300),420+math.sin(a)*(318 if k%3 else 300))],8) for k,a in enumerate(np.linspace(math.pi,2*math.pi,13))]; a=A(s)
    for tx,g,x,y in(('FATO',45,205,224),('OPINIÃO',-45,594,224)): l=letra(tx,mont(900,62 if tx=='FATO' else 52),(255,255,255)); h,w=l.shape[:2]; n=int(math.hypot(w,h))+4; M=cv2.getRotationMatrix2D((w/2,h/2),g,1.); M[:,2]+=((n-w)/2,(n-h)/2); l=cv2.warpAffine(l,M,(n,n)); v=a[y-n//2:y-n//2+n,x-n//2:x-n//2+n]; v[:]=poe_l(v,l[:v.shape[0],:v.shape[1]])
    a[424:]=0; return cut(a,9)
MED=_med(); PONT=rec(lambda c:(forma(c,[(-15,0),(0,-272),(15,0)],(214,34,50),9,.02),elip(c,0,0,34,34,INK,0),elip(c,0,0,14,14,(255,206,84),0)),120,620,60,310,b=6)
def medidor(t):
    ce=CEU5.copy(); y=1300+sobe(t,25.12,d=700); ce=gruda(ce,MED,540,y,1.02); g=26*math.sin((t-25.2)*7.4) if t<26.78 else mix(26*math.sin(1.58*7.4),46,min(1.35,mola(t,26.78,15,7))); return gruda(ce,PONT,540,y+189,1.02,g)
def larg(P,k): return tuple(cv2.resize(p,(max(2,int(p.shape[1]*k)),p.shape[0]),interpolation=cv2.INTER_AREA) for p in P)
_cf=np.random.default_rng(8); PIC=[(_cf.uniform(OX,OX+OW),_cf.uniform(0,1),_cf.uniform(150,330),((84,206,255),(84,72,226),(206,132,66),(255,255,255),(110,164,60))[int(_cf.integers(5))],_cf.uniform(0,6)) for _ in range(70)]
def picado(ce,t,a):
    for x,q,v,co,f in PIC:
        y=OY-60+((q*900+(t-a)*v)%940); 
        if (t-a)*v+q*900<900 and y<OY+(t-a)*700: X=x+26*math.sin(t*2.4+f); p=cv2.boxPoints(((X,y),(20,14*abs(math.cos(t*5+f))+3),math.degrees(t*2+f))); cv2.fillConvexPoly(ce,p.astype(np.int32),co,cv2.LINE_AA)
    return ce
def livre(t):
    ce=rua_(t); y=-900*sm(39.66,39.96,t); ce=gruda(ce,BARR,540,1075+y,1.) if y>-880 else ce
    if t>39.86:
        u=(t-41.28)/.30; dy=cai(t,39.88,d=620,f=9,k=4); g=bal(t,0,7*math.exp(-max(0,t-40)*.6)+1.5,3.2)
        if u<.5: ce=pende(ce,larg(BOM,max(.02,math.cos(math.pi*max(0,u)))),540,722+dy,.86,g)
        else: k=min(1,abs(math.cos(math.pi*min(1,u)))); v=max(0,t-41.6); ce=gruda(ce,larg(POM,max(.02,k)),540+bal(t,0,40,1.8)*min(1,v),985-30*min(1,v)+18*math.sin(t*4.4),.84,-6+4*math.sin(t*4.4))
    ce=gruda(ce,VAR,540,800+cai(t,42.0,d=300),.93,bal(t,0,.8)) if t>42 else ce; return picado(ce,t,41.9) if t>41.9 else ce
def antes(t):   # cortina fechada, bonecos na frente
    ce=cortina(np.zeros((H,W,3),np.uint8),1.); tr=TRC if t<1.34 else TRB if t<2.7 else TRS if t<4.38 else TRB; j=9*math.exp(-(t-AD)*5)*math.sin((t-AD)*30) if t>AD else 0; ce=boneco(ce,tr,306,1922+sobe(t,-1,6.35,d=760)+7*math.sin(t*3),.80,bal(t,0,1.6,2.6)+j)
    return boneco(ce,ILC if t<4.4 else ILM,748,1742+sobe(t,3.10,6.45,d=520),.56,bal(t,1,3,5)) if t>3.1 else ce
def fim_(t): ce=cortina(np.zeros((H,W,3),np.uint8),1.); ce=boneco(ce,CCO,322,1640+sobe(t,44.40),.90,-4+bal(t,0,3,4)) if t>44.4 else ce; return boneco(ce,CPI,748,1640+sobe(t,45.60),.98,4+bal(t,2,3,4)) if t>45.6 else ce
_pc={}
def palco(t):
    k=int(t*15+1e-6)
    if k in _pc: return _pc[k]
    q=k/15
    if q<ABRE: ce=antes(q)
    elif q<T3: ce=mar2(q); ce=cortina(ce,1-sm(ABRE,ABRE+.46,q)) if q<ABRE+.5 else cortina(ce,0.)
    elif q<T4: ce=cortina(fotos(q),0.)
    elif q<T5: ce=cortina(venez(q),0. if q<T5-.24 else sm(T5-.24,T5,q))
    elif q<T6: ce=cortina(medidor(q),1-sm(T5,T5+.36,q) if q<T5+.5 else 0. if q<T6-.22 else sm(T6-.22,T6,q))
    elif q<T7: ce=cortina(havana(q),1-sm(T6,T6+.4,q))
    elif q<T8: ce=rua_(q); ce=gruda(ce,BARR,540,1075+cai(q,37.84,d=960,f=20,k=16),1.) if q>37.84 else ce; ce=cortina(ce,0.)
    elif q<T9: ce=cortina(livre(q),0. if q<T9-.24 else sm(T9-.24,T9,q))
    else: ce=fim_(q)
    _pc.clear(); _pc[k]=ce; return ce
def marcas(t):   # palavras acesas no cartao
    if t<6.0: return tuple(i for i,a in zip(IDX,N0) if t>=a-.02),(255,238,120)
    if 7.95<t<19.2: return (3,4,5,6),(255,214,84)
    if 25.15<t<28.8: return (18,19,20,21,22),(150,206,255)
    if 29.6<t<39.5: return (12,13,14),(255,190,170) if t<34.84 else (170,232,186)
    return (),(255,238,120)
CARIM=((8.94,17.50,'ELE DEU UM'),(17.50,19.2,'FALTA PROVA'),(26.89,28.8,'OPINIÃO'),(30.68,34.84,'O PAÍS, SIM'),(34.84,39.5,'O POVO, NÃO'))
BPOS=((250,740,0,27.66),(822,724,1,27.76),(540,820,2,27.86),(236,900,3,27.96),(836,890,4,28.06),(540,968,5,28.16))
def pipoca(im,t):
    x,y,e,b,o,am,ag=905,1912,.37,'reta','camera',0.,0.
    if t<AD+.02:
        if t<.62: b,o='o','esq'
        elif t<.92: am=sm(.62,.9,t)*.9; b='reta'
        else: u=(t-.92)/(AD-.92); y=mix(1912,640,1-(1-min(1,u))**2.2); b='o'; ag=-8*u
    elif t<2.1: u=(t-AD)/.62; y=mix(640,1912,min(1,u)**1.9); b='sorriso'; am=.7*math.exp(-(t-1.92)*9) if t>1.92 else 0; ag=8*max(0,1-u)
    elif t<6.0: b='reta' if int(t*1.3)%2 else 'sorriso'; o='esq'
    elif t<ABRE: b='o' if int(t*9)%2 else 'sorriso'; p=sm(6.62,6.86,t); y-=90*math.sin(math.pi*min(1,max(0,(t-6.62)/.36)))
    else:
        for a in(ABRE,T3,T4,T5-.22,T6,T7,T8,T9-.22):
            if a-.34<t<a+.02: y-=92*math.sin(math.pi*(t-a+.34)/.36)
        o='esq' if t<T9 else 'camera'; b='sorriso' if any(a<t<c for a,c in((8,9.3),(27.6,28.8),(41.3,47.4))) else 'o' if any(a<t<c for a,c in((13.3,16),(22,22.8),(31.6,33.4),(37.8,38.6))) else 'reta'
    if t>T9: k=sm(43.1,43.7,t); x,e=mix(905,540,k),mix(.37,.54,k); y=1912-34*abs(math.sin((t-43.1)*6))*(t<46.4); o='camera' if t>45.4 else 'esq'
    return com_pipo(im,x=x,y=y,esc=e,t=t,boca=b,olhar=o,amassa=am,ang=ag)
def corda2(im,t):
    p=0.
    for a in(ABRE,T3,T4,T5-.22,T6,T7,T8,T9-.22):
        if t>a-.10: p=max(p,96*sm(a-.10,a,t)*math.exp(-max(0,t-a-.05)*5))
    x=1000; y=1700+p; cv2.line(im,(x,600),(x,int(y)),(36,20,24),13,cv2.LINE_AA); cv2.line(im,(x,600),(x,int(y)),(120,186,226),7,cv2.LINE_AA); cv2.circle(im,(x,int(y+26)),26,(36,20,24),15,cv2.LINE_AA); cv2.circle(im,(x,int(y+26)),26,(60,170,250),8,cv2.LINE_AA); cv2.circle(im,(x,602),17,(36,20,24),-1,cv2.LINE_AA); cv2.circle(im,(x,602),10,(170,200,220),-1,cv2.LINE_AA); return im
def luz_(t):   # luz da sala
    if t<31.6 or t>42.6: return None
    k=sm(31.7,32.5,t)*.40+sm(T7,T7+.3,t)*.24; k*=1-sm(41.35,42.0,t); return mc((255,255,255),(96,92,150),min(1,k*1.35)) if k>.01 else None
def quadro(t):
    im=BASE.copy(); v=im[OY:OY+OH,OX:OX+OW]; v[:]=cv2.multiply(palco(t)[OY:OY+OH,OX:OX+OW],VAO,scale=1/255.); v[:150]=poe(v[:150],BANDO)
    for i,(x,y) in enumerate(LAMP): on=(int(t*3.2)+i)%2; cv2.circle(im,(x,y),12,(40,96,150),-1,cv2.LINE_AA); cv2.circle(im,(x,y),9,(150,236,255) if on else (70,168,226),-1,cv2.LINE_AA)
    ids,q=marcas(t); C=cartao(ids,q,t>=AD); g=1.7*math.exp(-t*1.1)*math.sin(t*6+1.2)+(1.5*math.exp(-(t-AD)*5)*math.sin((t-AD)*26) if t>AD else 0)+.35*math.sin(t*1.3); cy=CARY-34*math.exp(-t*8)*math.cos(t*16); [g:=g+1.2*math.exp(-(t-a)*7)*math.sin((t-a)*30) for a,_,_ in CARIM if a<=t<a+.8]; r=math.radians(g)
    for s in(-1,1): X,Y=540+s*474*math.cos(r)+(CH_/2-8)*math.sin(r),cy+s*474*math.sin(r)-(CH_/2-8)*math.cos(r); fio(im,(540+s*440,-10),(X,Y),4)
    im=gruda(im,C,540,cy,1.,g)
    for s in(-1,1): im=gruda(im,PREG,540+s*474*math.cos(r)+(CH_/2-14)*math.sin(r),cy+s*474*math.sin(r)-(CH_/2-14)*math.cos(r),.9,g,(3,5))
    for a,b,k in CARIM: im=bate(im,SEL[k],716,150+CH_-54,t,a,-2+g) if a<=t<b else im
    l=luz_(t); im=acende(im,l,[(540,1100,430,(120,110,70),.5)]) if l else im
    if t>=T7 and l: v=im[OY:OY+OH,OX:OX+OW]; v[:]=cv2.multiply(palco(t)[OY:OY+OH,OX:OX+OW],VAO,scale=1/255.); v[:150]=poe(v[:150],cv2.multiply(BANDO,np.full_like(BANDO,(150,110,110,255)),scale=1/255.))
    im=corda2(im,t)
    if 27.7<t<T6+.2: 
        for x,y,j,a in BPOS: im=gruda(im,BOL[j],x,y,.86*pop(t,a,28.72),(-5,4,3,-3,-2,5)[j])
    im=pipoca(im,t); sh=tremor(t,[(AD,30),(17.50,16),(22.12,20),(22.46,12),(26.89,10),(30.68,10),(37.98,26)]); z,cx,cy=1.,540,960
    if t<2.4: z,cx,cy=1+.035*(1-sm(.2,2.4,t)),540,500
    elif T5<t<T6: z,cx,cy=1+.03*sm(25.1,26.2,t)*(1-sm(28.5,28.84,t)),540,600
    elif T7-.2<t<41.4: z,cx,cy=1+.10*sm(T7+1.2,38.6,t)*(1-sm(40.9,41.4,t)),540,1180
    elif 13.4<t<19: z,cx,cy=1+.03*sm(13.4,18,t),540,1050
    return zum(im,z,cx,cy,sh) if z>1.0005 or abs(sh[0])+abs(sh[1])>.4 else im
YL=lambda t:1630 if t<T9 else 1470
if __name__=='__main__': roda(quadro,TM,'trump motivo ataque fraco ódio comunismo pipo explica drones mísseis flórida prova fotos basta nega venezuela maduro tráfico cocaína opinião vale país luz vinte povo ditadura preso bomba cuba livre comentário',{},0,YL,round(FIM*30))
