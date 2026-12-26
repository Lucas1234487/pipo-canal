# prototipo de 6,6 s em laco: texto longo em cima, o menino entra no quarto, esquece, sai, lembra, entra de novo. python3 filme.py folha saida.jpg t t t | video saida.mkv
import os,sys; P0=os.path.dirname(os.path.abspath(__file__)); F0=os.path.dirname(os.path.dirname(P0))+'/fila'; sys.path[:0]=[P0,F0+'/2027-01-09_SA']
from comum import *
FIM=198/30; CH=1130; POR=520                      # porta em x=520; linha do chao
TXT=['eu entrando no quarto decidido a pegar','uma coisa e, no segundo em que passo','pela porta, meu cérebro apaga o que era,','por que eu levantei e, às vezes,','até quem eu sou']
def faixa7(z=51):
    f=mont(800,z); lh=int(z*1.30); h=196+lh*len(TXT)+34; s,c=S(1080,h+8); cor(c,INK); c.rectangle(0,0,1080,h+8); c.fill(); cor(c,(255,255,255)); c.rectangle(0,0,1080,h); c.fill(); a=A(s)
    for k,l in enumerate(TXT): q=letra(l,f,INK); hh,w=q.shape[:2]; e=min(1,1010/w); q=cv2.resize(q,None,fx=e,fy=e,interpolation=cv2.INTER_AREA) if e<1 else q; hh,w=q.shape[:2]; y=186+k*lh; a[y:y+hh,540-w//2:540-w//2+w]=poe_l(a[y:y+hh,540-w//2:540-w//2+w],q)
    return a
FX=faixa7(); TOPO=FX.shape[0]
def fundo():
    s,c=S(); ret(c,-20,0,POR+20,1920,0,(92,104,168),0); ret(c,POR,0,700,1920,0,(255,206,150),0)
    [risco(c,[(x,0),(x,1700)],5,(82,94,156)) for x in range(60,POR,92)]; [elip(c,POR+70+(k%5)*122+(k//5%2)*60,TOPO+60+(k//5)*120,9,9,(246,188,126),0) for k in range(45)]
    ret(c,-20,1690,POR+20,300,0,(66,60,110),0); ret(c,POR,1690,700,300,0,(196,128,86),0); risco(c,[(-20,1690),(POR,1690)],10); risco(c,[(POR,1690),(1100,1690)],10)
    [risco(c,[(POR,1690+y),(1100,1690+y)],5,(170,106,70)) for y in(70,150)]
    # quadro no corredor, janela e cama no quarto
    ret(c,110,TOPO+110,190,230,10,(236,176,92),10); ret(c,134,TOPO+134,142,182,4,(152,196,236),7); elip(c,205,TOPO+250,38,46,(96,178,110),7)
    ret(c,790,TOPO+90,230,290,12,(120,84,64),10); ret(c,808,TOPO+108,194,254,6,(38,46,104),7); elip(c,950,TOPO+168,30,30,(255,236,170),0); risco(c,[(905,TOPO+108),(905,TOPO+362)],8,(120,84,64)); risco(c,[(808,TOPO+235),(1002,TOPO+235)],8,(120,84,64))
    ret(c,820,1500,330,200,18,(128,82,60),11); ret(c,806,1440,340,120,34,(104,150,232),11); ret(c,960,1396,170,84,30,(250,250,255),10); return A(s)
FU=fundo()
def batente():
    s,c=S(); ret(c,POR-34,TOPO-10,68,1722-TOPO,0,(150,96,70),11); risco(c,[(POR-10,TOPO+20),(POR-10,1690)],6,(126,76,54)); ret(c,POR-50,1690,100,26,8,(120,72,52),9); return A(s)
BA=batente()
def tesoura(c,x,y,e,g=0.):
    c.save(); c.translate(x,y); c.rotate(g); c.scale(e,e); [tubo(c,[(0,0),(s*34,-120)],20,(206,216,232),8) for s in(-1,1)]
    for s in(-1,1): c.new_path(); c.arc(s*36,54,30,0,7); c.set_line_width(26); cor(c,INK); c.stroke(); c.new_path(); c.arc(s*36,54,30,0,7); c.set_line_width(12); cor(c,(232,64,84)); c.stroke(); tubo(c,[(0,0),(s*22,28)],16,(232,64,84),7)
    elip(c,0,0,9,9,(255,226,110),6); c.restore()
def balao(c,x,y,e,t,modo,k=0.):   # ideia na cabeca: tesoura, carregando
    if e<.03: return
    c.save(); c.translate(x,y); c.scale(e,e); [elip(c,a,b,r,r,INK,18) for a,b,r in((-70,0,66),(0,-34,84),(74,-2,66),(0,34,74))]; [elip(c,a,b,r,r,(255,255,255),0) for a,b,r in((-70,0,66),(0,-34,84),(74,-2,66),(0,34,74))]; [elip(c,a,b,r,r,(255,255,255),8) for a,b,r in((-52,120,20),(-74,164,12))]
    if modo=='tesoura': tesoura(c,0,18,.80,.35+.10*math.sin(t*6))
    else:
        for q in range(8): u=(q/8-t*1.1)%1; elip(c,54*math.cos(q*math.pi/4),54*math.sin(q*math.pi/4)-4,11,11,(70,76,110),0,1) if u>.55 else elip(c,54*math.cos(q*math.pi/4),54*math.sin(q*math.pi/4)-4,11,11,(206,210,226),0)
    c.restore()
def guri(c,t,fase,amp,olhar,boca,an=False,tomba=0.,pisca=0.):
    y0=-10*abs(math.sin(fase))*amp
    for s in(1,-1):
        a=.52*math.sin(fase+(0 if s>0 else math.pi))*amp; hx=s*34; kx,ky=hx+150*math.sin(a),300+y0+140*math.cos(a); b=a-.55*max(0,math.sin(fase+(0 if s>0 else math.pi)+1.2))*amp; fx,fy=kx+140*math.sin(b),min(ky+136*math.cos(b),574); tubo(c,[(hx,290+y0),(kx,ky),(fx,fy)],76,mc(PJ,INK,.16) if s>0 else PJ); pe(c,fx,fy+4,0 if amp<.1 else b*.6,t,.92,1)
        if s>0: g=-a; tubo(c,[(96,76+y0),(140+60*math.sin(g),170+y0),(120+110*math.sin(g),262+y0)],62,mc(PJ,INK,.16)); mao_punho(c,120+110*math.sin(g),276+y0,32,PN)
    c.save(); c.translate(0,y0); forma(c,[(-74,0),(74,0),(136,42),(150,170),(140,330),(-140,330),(-150,170),(-136,42)],PJ,10,.12,lambda c:(cor(c,(58,98,184)),c.rectangle(80,-20,200,420),c.fill(),[elip(c,a,b,14,14,(255,226,120),0) for a,b in EST])); c.restore()
    g=.52*math.sin(fase)*amp; 
    if amp<.1: tubo(c,[(-104,76),(-176,150),(-150,40)] if tomba else [(-104,76),(-150,170),(-140,264)],62,PJ); mao_punho(c,*((-134,2) if tomba else (-140,278)),32,PN)
    else: tubo(c,[(-104,76+y0),(-140+60*math.sin(g),170+y0),(-120+110*math.sin(g),262+y0)],62,PJ); mao_punho(c,-120+110*math.sin(g),276+y0,32,PN)
    tubo(c,[(0,20+y0),(0,-52+y0)],80,PN,10); forma(c,[(-86,2+y0),(-20,50+y0),(0,30+y0),(20,50+y0),(86,2+y0),(60,-22+y0),(-60,-22+y0)],(238,244,255),8,.1); c.save(); c.translate(0,y0); c.rotate(tomba); cabeca(c,t,olhar,17,boca,an,0.,pisca); c.restore()
XA,XB,E=226,800,.86; TP,TV=.80,5.02      # passa pela porta indo (.80) e voltando (5.02)
def pos(t):
    if t<1.24: u=sm(0,1.24,t)*.65+.35*t/1.24; return mix(XA,XB,u),1.,min(1,t/.12)*min(1,(1.30-t)/.16)
    if t<4.34: return XB,1.,0.
    if t<5.66: u=(t-4.34)/1.32; u=.35*u+.65*sm(0,1,u); return mix(XB,XA,u),-1.,min(1,(t-4.34)/.12)*min(1,(5.72-t)/.16)
    return XA,(-1. if t<6.12 else 1.),0.
def quadro(t):
    im=FU.copy()[...,:3].copy(); x,lado_,amp=pos(t); y=1690-590*E; pas=t*15.5; cruz=lambda T0,d=.12:0<=t-T0<d
    ol,bo,an,tb,pi=(.55,-.1),'sorriso',False,0.,0.
    if TP<=t<TV:
        if t<1.24: ol,bo=(.1,-.2),'o'
        elif t<4.34: k=(t-1.24); ol=((-.8,-.1) if 1.0<k<1.7 else (.8,-.1) if 1.7<=k<2.35 else (0,-.75) if k>=2.35 else (0,0)); bo='reta_' if k<2.3 else 'medo'; tb=.13*sm(2.2,2.5,k); pi=1. if (.42<k<.52 or .72<k<.82 or 1.62<k<1.72) else 0.
        else: ol,bo=(.4,.45),'reta_'
    elif t>=TV: ol,bo=(.3,-.6),'grita' if t<5.95 else 'sorriso'
    s,c=S(); c.save(); c.translate(x,y+(-26*abs(math.sin((t-5.05)*9))*(5.05<t<5.4))); c.scale(E*lado_,E); guri(c,t,pas,amp,ol,'nada' if bo=='reta_' else bo,an,tb,pi)
    if bo=='reta_': risco(c,[(-34,-96),(34,-96)],9)
    c.restore()
    bx,by=x+150*(1 if x<600 else -1)*.55,y-470
    if t<TP: balao(c,bx,by,1.,t,'tesoura')
    elif t<TP+.16: u=(t-TP)/.16; [risco(c,[(bx+math.cos(a)*(60+120*u),by+math.sin(a)*(60+120*u)),(bx+math.cos(a)*(100+170*u),by+math.sin(a)*(100+170*u))],14,(255,255,255)) for a in np.arange(8)*math.pi/4]
    elif 1.5<t<4.5: balao(c,bx,by,min(1.,mola(t,1.5,14,8))*(1-sm(4.36,4.5,t)),t,'carrega')
    elif t>=TV: balao(c,bx,by,mola(t,TV,15,8),t,'tesoura')
    if TV<=t<TV+.5: u=(t-TV)/.5; [risco(c,[(bx+math.cos(a)*(170+30*u),by+math.sin(a)*(140+30*u)),(bx+math.cos(a)*(170+80*u),by+math.sin(a)*(140+80*u))],12*(1-u)+1,(255,226,90)) for a in np.arange(10)*math.pi/5+.3]
    im=poe(im,A(s)); im=poe(im,BA)
    im=com_pipo(im,x=946,y=1470,esc=.40,t=t,boca='sorriso' if 1.24<t<4.34 else 'reta',olhar='esq',pula=0)          # a Pipo esta com a tesoura o tempo todo
    s,c=S(); tesoura(c,868,1330+4*math.sin(t*5),.62,-.5+.08*math.sin(t*9)*(1.24<t<4.34)); im=poe(im,A(s)); im[:TOPO]=poe(im[:TOPO],FX); return im
if __name__=='__main__':
    m,o=sys.argv[1:3]
    if m=='folha': F=[cv2.resize(quadro(float(t)),(360,640),interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]; F+=[F[0]*0]*(-len(F)%5); cv2.imwrite(o,np.vstack([np.hstack(F[i:i+5]) for i in range(0,len(F),5)]),[1,86])
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','13','-pix_fmt','yuv420p','-threads','1',o],stdin=subprocess.PIPE); [p.stdin.write(quadro(i/30).tobytes()) for i in range(198)]; p.stdin.close(); assert p.wait()==0; print('OK')
