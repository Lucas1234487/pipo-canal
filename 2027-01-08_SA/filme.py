# linha do tempo do short do dentista sem dor
import os,sys; F3=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0]=[F3+'/2027-01-08_SA',F3+'/2027-01-09_SA']
from comum import *
from quintal import velho,guri
from palco import *
B='/tmp/r08'; TM=json.load(open(B+'/timing.json')); FIM=24.9; T0,T2,T3,T4,T5=4.27,7.83,11.96,16.62,23.30; BAM2=1.95
PLAT=[(70,1840,1.),(250,1880,1.1),(450,1850,.95),(640,1885,1.1),(830,1850,1.),(1010,1880,1.08)]
def plateia(c,t,k0):   # cabecas de costas
    for i,(x,y,e) in enumerate(PLAT):
        k=mola(t,k0+i*.06,11,7)
        if k<.03: continue
        q=((70,40,52),(40,30,48),(150,90,50),(92,54,44))[i%4]; yy=y+220*(1-min(1,k))-12*abs(math.sin(t*8+i)); elip(c,x,yy,66*e,74*e,q,10); (ret(c,x-92*e,yy-40*e,184*e,22,10,(56,44,70),8),ret(c,x-56*e,yy-130*e,112*e,96*e,14,(56,44,70),8)) if i%3==1 else elip(c,x+10*e,yy-78*e,30*e,26*e,q,9) if i%3==2 else None; forma(c,[(x-100*e,yy+200),(x-80*e,yy+82*e),(x,yy+66*e),(x+80*e,yy+82*e),(x+100*e,yy+200)],((206,96,96),(96,150,200),(120,170,120))[i%3],9,.14)
        [ (tubo(c,[(x+s*70*e,yy+100*e),(x+s*(92-26*abs(math.sin(t*13+i)))*e,yy-50*e)],24,((206,96,96),(96,150,200),(120,170,120))[i%3],8),mao_punho(c,x+s*(92-30*abs(math.sin(t*13+i)))*e,yy-66*e,20,PD,7)) for s in(-1,1)] if i%2==0 else None
LETR=lado('DENTISTA SEM DOR',(112,62,150),84,(255,226,120)); PAIN=etiqueta('em inglês: Painless',INK,(255,250,232),46)
def palco(t,fim=False):
    sh=tremor(t,[(0,22),(BAM2,30)]) if not fim else (0,0); z=1.02+(.05*sm(.9,1.9,t)*(t<BAM2)+.03*(1-sm(2.4,3.4,t))*(t>=BAM2) if not fim else .04*sm(T5,24.6,t)); M=lambda f:cam(640,1120,1+(z-1)*f,0,sh[0]*f+100,sh[1]*f+160); ab=0 if (t<BAM2 and not fim) else min(1.04,mola(t,BAM2,10,6)) if not fim else 1; im=poe(zero(),RUA,M(.7)); im=poe(im,FUNDO,M(.9))
    if ab>.05: 
        for k,x,y,e in((0,930,806,.70),(2,130,770,.60),(1,556,846,.70)): im=poe(im,camada(musico,x,y+(120*(1-min(1,ab))),e,k,t,1.),M(.9))
    im=poe(im,cortina(ab,t),M(.95)); im=poe(im,CARR,M(1.)); s,c=S(); q=sm(.25,1.25,t) if not fim else 0; tr=4*math.sin(t*46)*(1.2<t<BAM2)
    if not fim: im=poe(im,camada(paciente,800,1230,.98,t,.86 if t<BAM2 else 1.,(-.8,.1) if t<BAM2 else (0,-.9),.35+.65*q),M(1.))
    else: im=poe(im,camada(lambda c:(ret(c,-190,-330,380,760,60,(150,70,60),12),ret(c,-160,-300,320,300,40,(196,96,80),7),ret(c,-210,70,420,70,20,(170,80,66),11)),800,1230,.98),M(1.)); im=com_pipo(im,x=800,y=1330,esc=.78,t=t,boca='o',olhar='esq')
    if not fim: dente(c,766,1112,.66,.06*math.sin(t*20)*q,1,t,1); tx,ty=mix(560,746,q)+tr,mix(1240,1150,q)+(26 if t>=BAM2 else 0)*0; hx,hy=tx-268,ty-116; alicate(c,tx,ty,-1.16,.24 if t<BAM2 else .08,.72)
    else: hx,hy=560,980+10*math.sin(t*9); alicate(c,700,900,-2.2+.1*math.sin(t*9),.2+.12*math.sin(t*10),.8)
    im=poe(im,camada(dentista,250,1090-(10*abs(math.sin(t*9)) if t>BAM2 or fim else 0),.92,t,'ri' if not fim else 'o' if t<24.15 else 'ri',(.8,.3) if not fim else (.1,0),((hx-250)/.92,(hy-1090)/.92)),M(1.)); im=poe(im,A(s),M(1.)); s,c=S()
    if not fim and 0<=t<.28: estrela(c,540,1330,170*(.6+.4*mola(t+.03,0,26,12)),0)
    if t>=BAM2 and not fim: d=t-BAM2; [nota_m(c,540+math.cos(a)*(120+(d*330*v)%560),900-(60+(d*300*v+i*70)%560),.9+.2*math.sin(t*8+i),.3*math.sin(t*6+i),((255,226,90),(255,150,150),(150,230,255))[i%3]) for i,(a,v) in enumerate(((.2,1.),(.9,.8),(1.7,1.1),(2.4,.9),(3.0,1.),(1.2,.7),(2.0,.95)))]
    if (t>3.0 and not fim) or fim: plateia(c,t,3.0 if not fim else 0)
    im=poe(im,A(s),M(1.05) if not fim else M(1.)); im=com_pipo(im,x=985,y=1885,esc=.30,t=t,boca='o',olhar='esq',pula=0) if (not fim and t<3.) else im; return cola(im,LETR,540,250,mola(t,T5-.02,11,7)*.97,-1.5) if fim else im
QUE=luzes(540,980,(255,190,110),(214,70,60)); AAA=letra('AAAAI!',mont(900,250),(255,255,255),18); ROSA=luzes(540,900,(255,214,226),(226,120,160))
def coracao(c,x,y,e,q=(236,70,96)): forma(c,[(x,y+44*e),(x-52*e,y-6*e),(x-44*e,y-44*e),(x-16*e,y-44*e),(x,y-22*e),(x+16*e,y-44*e),(x+44*e,y-44*e),(x+52*e,y-6*e)],q,8,.16)
def motivo(t):
    if t<6.17:
        im=QUE.copy(); u=sm(4.80,5.30,t); im=poe(im,camada(paciente,540,1240,1.5,t,1.,(0,-.9),1.)); im=cola(im,AAA,540-1300*sm(5.02,5.5,t),430+8*math.sin(t*50),(1.02+.05*math.sin(t*40))*min(1,mola(t,T0-.05,12,7)),-6)
        if t>4.72: a=mola(t,4.74,10,6); im=poe(im,camada(musico,mix(1500,760,min(1.05,a)),1180,1.75,0,t,1.6)); b=mola(t,5.02,10,6); im=poe(im,camada(lambda c,k,t,al:(c.scale(-1,1),musico(c,k,t,al)),mix(-500,250,min(1.05,b)),1270,1.45,2,t,1.6)) if t>5.0 else im; s,c=S(); [nota_m(c,(140+i*190+60*math.sin(t*3+i))%W,760-((t*420+i*130)%760),1.2,.2*math.sin(t*7+i),((255,226,90),(255,150,150),(150,230,255))[i%3]) for i in range(6)]; im=poe(im,A(s))
        return move(clarao(im,t,T0,.12,.7),tremor(t,[(T0,14),(4.86,16),(5.12,10)]),1.02)
    im=ROSA.copy(); im=poe(im,camada(velho,230,1200-10*abs(math.sin(t*8)),.86,t,'ri',1.)); im=poe(im,camada(mae,560,1130-10*abs(math.sin(t*8+1)),1.0,t,0.,'sorriso',(.3,-.5),False,False,0.,0.,False)); im=poe(im,camada(guri,880,1290-10*abs(math.sin(t*8+2)),.80,t,(0,-.5),'sorriso',0,0,False,.8)); s,c=S(); [coracao(c,(120+i*170+40*math.sin(t*3+i)),900-((t*330+i*140)%800),.9+.2*math.sin(t*6+i)) for i in range(6)]; [nota_m(c,(60+i*230+30*math.sin(t*4+i)),760-((t*300+i*170)%700),.9,.2,(255,226,90)) for i in range(4)]; return move(clarao(poe(im,A(s)),t,6.17,.1,.6),(0,0),1.02)
GRI,BAN=lado('GRITO',(214,60,70),64),lado('BANDA',(60,130,200),64); VERM=luzes(540,1000,(255,140,120),(150,40,70)); AZU=luzes(540,900,(140,200,240),(50,80,160))
def medidor(c,x,y,v,t,q):   # barra de volume
    ret(c,x-60,y-420,120,840,24,(30,34,60),12); n=int(round(v*12)); [ret(c,x-38,y+360-k*64,76,50,8,((90,210,120) if k<6 else (255,206,84) if k<9 else (236,70,80)) if k<n else (62,68,100),5) for k in range(12)]
def bate_pe(t):
    if t<9.22:
        im=VERM.copy(); v=min(1,.25+.75*sm(8.0,9.0,t))+.05*math.sin(t*30); im=poe(im,camada(paciente,440,1210,1.22,t,min(1,.3+.7*sm(8.3,8.66,t)),(0,-.9),1.)); s,c=S(); medidor(c,930,950,v*.75,t,0); im=cola(poe(im,A(s)),GRI,880,470,mola(t,8.0,13,8),3); im=cola(im,AAA,360,560,.60*mola(t,8.62,12,7)*(1+.05*math.sin(t*40)),-6) if t>8.62 else im; return move(clarao(im,t,T2,.1,.5),tremor(t,[(8.68,12)]),1.02)
    if t<10.27:
        s,c=S(); c.rectangle(0,0,W,H); c.set_source(grad(0,0,0,H,(0,(255,214,150)),(1,(236,150,96)))); c.fill(); c.rectangle(0,1330,W,700); cor(c,(150,92,66)); c.fill(); [risco(c,[(k*200-20,1330),(k*260-140,1930)],8,(110,62,50)) for k in range(8)]; risco(c,[(0,1330),(W,1330)],12)
        h=430*(1-((t-9.52)/.30)**2) if 9.52<=t<9.82 else 430*sm(9.20,9.46,t) if t<9.52 else 0; y=1330-h; tubo(c,[(470,-60),(480,y-330)],230,(60,50,84),13); forma(c,[(330,y-340),(620,y-340),(640,y-170),(860,y-110),(900,y),(330,y)],(44,30,44),14,.12); ret(c,320,y-26,600,40,10,(90,60,60),11); risco(c,[(400,y-250),(600,y-250)],14,(120,96,120)); im=A(s)[...,:3].copy()
        if t>=9.82: s,c=S(); d=t-9.82; [risco(c,[(620+math.cos(a)*(330+260*d),1340+math.sin(a)*(60+90*d)),(620+math.cos(a)*(430+420*d),1340+math.sin(a)*(90+150*d))],16,(255,255,255,max(0,1-d*2.2))) for a in np.arange(3.3,6.2,.36)]; im=poe(im,A(s)); im=cola(im,TUM,760,640,mola(t,9.82,13,7),-8)
        return move(clarao(im,t,9.22,.08,.4),tremor(t,[(9.82,40)]),1.02)
    im=AZU.copy(); 
    for k,x,y,e in((2,170,1090,1.02),(0,850,1080,1.06),(1,500,1180,1.18)): im=poe(im,camada(musico,x-40*0,y,e,k,t*1.35,2.2))
    s,c=S(); [nota_m(c,(80+i*150+50*math.sin(t*5+i)),700-((t*620+i*130)%720),1.3,.3*math.sin(t*9+i),((255,226,90),(255,150,150),(150,230,255))[i%3]) for i in range(7)]; im=poe(im,A(s)); im=cola(im,MAX,540,330,mola(t,11.17,13,7)*(1+.04*math.sin(t*34)),-3) if t>11.15 else im
    return move(clarao(im,t,10.27,.08,.5),(9*math.sin(t*60),7*math.sin(t*53)),1.04)
TUM=letra('TUM!',mont(900,190),(255,226,90),18); MAX=lado('NO MÁXIMO',(214,50,70),92); COLAR=etiqueta('357 dentes, dizia ele',INK,(255,250,232),52); ROXF=luzes(540,900,(214,180,240),(92,60,150))
def colar(t):
    im=ROXF.copy(); b=sm(14.68,15.05,t); im=poe(im,camada(dentista,mix(540,360,b),1130,mix(1.42,1.16,b),t,'ri',(.1,.6) if t<14.75 else (.8,.6),(230,330) if b<.5 else (250,200),None,0,True)); s,c=S()
    if 12.4<t<14.7: [ (lambda x,y,e:(risco(c,[(x-26*e,y),(x+26*e,y)],9,(255,255,255)),risco(c,[(x,y-26*e),(x,y+26*e)],9,(255,255,255))))(540+dx,1130+dy,max(0,math.sin((t-12.4-i*.28)*4))) for i,(dx,dy) in enumerate(((-120,150),(10,250),(130,140),(-60,220),(80,215)))]
    if t>15.42:
        k=mola(t,15.44,10,7); x,y=800,1500-900*(1-min(1,k)); forma(c,[(x-170,y-200),(x+170,y-200),(x+134,y+130),(x-134,y+130)],(176,190,214),13,.04,lambda c:(cor(c,(130,146,180)),c.rectangle(x+60,y-240,200,420),c.fill())); elip(c,x,y-200,170,44,(96,106,140),12); r=np.random.default_rng(5)
        for i in range(26): dente(c,x+r.uniform(-140,140),y-205-abs(r.normal(0,46)),.62,r.uniform(-1.4,1.4),0)
        forma(c,[(x-166,y-176),(x-60,y-150),(x+60,y-150),(x+166,y-176),(x+158,y-116),(x-158,y-116)],(196,208,230),0,.1); [dente(c,x+dx,y+min(0,-300+1500*max(0,t-15.95-i*.1)**2) if t<16.55 else y+100,.5,dx*.01+t,0) for i,dx in enumerate((-190,196))] if t>15.95 else None
    im=poe(im,A(s)); im=cola(im,COLAR,540,300,mola(t,13.45,13,8),-2) if t>13.43 else im; return move(clarao(im,t,T3,.1,.6),tremor(t,[(15.58,14)]),1.02+.02*sm(T3,T4,t))
def _cartaz():
    s,c=S(760,1000); ret(c,20,20,720,960,8,(250,232,190),12); ret(c,50,50,660,900,4,None,6); dente(c,380,520,2.5,0,3,0); a=A(s)
    for tx,z,y in(('DENTISTA',104,150),('SEM DOR',128,800),('ou seu dinheiro de volta',44,905)): l=letra(tx,ImageFont.truetype(FA,z) if z>60 else mont(700,z),(150,40,56) if z>60 else INK); h,w=l.shape[:2]; e=min(1,640/w); l=cv2.resize(l,(int(w*e),int(h*e)),interpolation=cv2.INTER_AREA); h,w=l.shape[:2]; a[y-h//2:y-h//2+h,380-w//2:380-w//2+w]=poe_l(a[y-h//2:y-h//2+h,380-w//2:380-w//2+w],l)
    return a
CART=_cartaz(); ENG=carimbo('ENGANOSA',(206,34,44),118); MAR=luzes(540,900,(226,196,150),(140,90,70)); ANO=etiqueta('1915',(255,255,255),(60,90,160),64)
def _doc():
    s,c=S(900,620); ret(c,16,16,868,588,26,(244,248,255),13); ret(c,16,16,868,110,26,(60,90,160),10); ret(c,56,170,230,280,12,(214,226,244),9); a=A(s); q=camada(dentista,540,960,.72,0,'ri',(0,0)); v=q[620:900,425:655]; a[170:450,56:286]=poe_l(a[170:450,56:286],cv2.resize(v,(230,280)))
    for tx,z,x,y,co in(('REGISTRO DE NOME',50,450,72,(255,255,255)),('Nome:',46,400,200,(120,130,160)),('Edgar',88,480,290,INK),('Parker',88,494,520,INK)): l=letra(tx,mont(800,z),co); h,w=l.shape[:2]; a[y-h//2:y-h//2+h,x-w//2:x-w//2+w]=poe_l(a[y-h//2:y-h//2+h,x-w//2:x-w//2+w],l)
    return a
DOC=_doc(); SDOR=letra('SEM DOR',mont(900,104),(206,34,44),0)
def nome(t):
    im=MAR.copy()
    if t<20.30:
        im=cola(im,CART,540,820,1.02*mola(t,T4,10,6),-2+1.2*math.sin(t*2)); 
        if t>18.90: im=cola(im,ENG,540,800,1.12*(1+1.4*max(0,1-(t-18.90)/.10)),-14)
        im=com_pipo(im,x=940,y=1800,esc=.42,t=t,boca='o' if t>18.95 else 'reta',olhar='esq'); return move(clarao(im,t,T4,.1,.5),tremor(t,[(19.0,24)]),1.02)
    im=luzes(540,900,(190,214,250),(70,90,170)) if 0 else AZU.copy(); im=cola(im,DOC,540,900,1.08*mola(t,20.32,11,7),-1.5); s,c=S()
    if t>21.2: u=min(1,(t-21.2)/.2); risco(c,[(500,888),(500+260*u,878-4*u)],18,(206,34,44)); (risco(c,[(500,908),(500+260*min(1,(t-21.4)/.18),900)],18,(206,34,44)) if t>21.4 else None)
    if t>20.7: g=-.23+.56*(sm(20.9,21.2,t) if t<21.4 else math.sqrt(max(0,(21.62-t)/.22)) if t<21.62 else math.sin((t-21.62)/.42*math.pi) if t<22.04 else 1-(1-sm(22.04,22.5,t)) if t<22.86 else max(0,(23.06-t)/.20) if t<23.06 else 0); c.save(); c.translate(880,1690); c.rotate(g); tubo(c,[(0,0),(-260,-40)],36,(150,92,66),10); ret(c,-350,-120,110,170,18,(176,110,76),12); c.restore(); ret(c,420,1790,320,56,14,(120,70,56),11)
    im=poe(im,A(s)); im=cola(im,SDOR,655,1010,mola(t,22.42,14,8)*1.05,-3) if t>22.4 else im; im=cola(im,ANO,250,400,mola(t,20.8,13,8),-5) if t>20.8 else im; im=cola(im,PAIN,720,1290,mola(t,22.70,13,8),2) if t>22.68 else im; return move(clarao(im,t,20.30,.1,.6),tremor(t,[(21.62,10),(22.04,10),(22.45,8),(23.06,20)]),1.02)
def quadro(t): return palco(t) if t<T0 else motivo(t) if t<T2 else bate_pe(t) if t<T3 else colar(t) if t<T4 else nome(t) if t<T5 else palco(t,True)
if __name__=='__main__': roda(quadro,TM,'doer nada dentista jurava rua banda motivo ninguém ouvir grito berrava pé alto pescoço colar dentes arrancados balde cheio acusaram propaganda enganosa nome justiça sem dor próximo',dict(A=faixa(['Quando o dentista jura','que não vai doer'],78),B=faixa(['O dentista sem dor'],82)),T0,lambda t:1640 if t<T0 else 1600 if t<9.22 else 1560 if t<T3 else 1640 if t<T4 else 1560 if t<20.3 else 1400 if t<T5 else 1640,round(FIM*30))
